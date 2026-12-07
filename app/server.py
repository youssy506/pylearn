"""PyLearn local server: static files + JSON API on top of store.Store.

    python app/server.py                 # http://127.0.0.1:8765
    python app/server.py --port 9000 --data data/learning.db --no-browser

Only listens on 127.0.0.1. Requests must carry a localhost Host header (blocks DNS
rebinding) and state-changing requests must send the `X-PyLearn: 1` header (a
custom header forces a CORS preflight, which this server never approves, so other
websites can't make your browser write to it or run code through it).
"""
import argparse
import json
import mimetypes
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import threading
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

APP = pathlib.Path(__file__).resolve().parent
ROOT = APP.parent
sys.path.insert(0, str(APP))
from store import Store, NotFound, BadRequest  # noqa: E402

STATIC = {"/": APP / "static", "/py/": APP / "py", "/content/": APP / "content", "/notebooks/": ROOT / "notebooks"}
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8",
         ".json": "application/json; charset=utf-8", ".py": "text/plain; charset=utf-8", ".svg": "image/svg+xml",
         ".ipynb": "application/x-ipynb+json", ".png": "image/png", ".ico": "image/x-icon", ".txt": "text/plain; charset=utf-8"}
MAX_BODY = 20 * 1024 * 1024


def run_local(code, mode, payload, timeout=10):
    """Fallback runner (Settings → engine: local). Runs in a separate Python process with a time limit."""
    with tempfile.TemporaryDirectory(prefix="pylearn_") as tmp:
        src = pathlib.Path(tmp, "main.py")
        src.write_text(code, encoding="utf-8")
        arg = pathlib.Path(tmp, "arg.json")
        arg.write_text(json.dumps(payload), encoding="utf-8")
        cmd = [sys.executable, "-I", str(APP / "py" / "checker.py"), "--file", str(src),
               "--run" if mode == "run" else "--tests", str(arg)]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=tmp)
        except subprocess.TimeoutExpired:
            return {"timeout": True}
        try:
            return {"result": json.loads(p.stdout)}
        except json.JSONDecodeError:
            return {"crash": p.stderr[-3000:]}


class Handler(BaseHTTPRequestHandler):
    server_version = "PyLearn/1.0"
    store: Store = None
    routes = []

    def log_message(self, fmt, *args):
        if os.environ.get("PYLEARN_QUIET"):
            return
        sys.stderr.write("%s %s\n" % (self.command, fmt % args))

    # -------------------------------------------------------------- helpers
    def _send(self, status, body, ctype="application/json; charset=utf-8", headers=None):
        data = body if isinstance(body, bytes) else (json.dumps(body, ensure_ascii=False).encode("utf-8")
                                                     if ctype.startswith("application/json") else body.encode("utf-8"))
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    def _error(self, status, msg):
        self._send(status, {"error": msg})

    def _host_ok(self):
        host = (self.headers.get("Host") or "").rsplit(":", 1)[0].strip("[]")
        return host in ("127.0.0.1", "localhost", "::1")

    def _read_raw(self):
        """Read the whole request body up front, so error replies never leave unread data
        on the socket (Windows resets such connections)."""
        n = int(self.headers.get("Content-Length") or 0)
        self._too_large = n > MAX_BODY
        self._raw = b"" if self._too_large or n <= 0 else self.rfile.read(n)

    def _body(self):
        if self._too_large:
            raise BadRequest("request too large")
        raw = self._raw
        if not raw:
            return {}
        try:
            return json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise BadRequest("body must be JSON")

    # -------------------------------------------------------------- dispatch
    def do_GET(self):
        self._dispatch("GET")

    def do_HEAD(self):
        self._dispatch("GET")

    def do_POST(self):
        self._dispatch("POST")

    def do_PUT(self):
        self._dispatch("PUT")

    def do_PATCH(self):
        self._dispatch("PATCH")

    def do_DELETE(self):
        self._dispatch("DELETE")

    def do_OPTIONS(self):
        # Never approve cross-origin preflights.
        self._send(HTTPStatus.FORBIDDEN, {"error": "cross-origin requests are not allowed"})

    def _dispatch(self, method):
        self._read_raw()
        if self._too_large:
            self.close_connection = True
        if not self._host_ok():
            return self._error(HTTPStatus.FORBIDDEN, "bad Host header")
        url = urlparse(self.path)
        path = url.path
        if path.startswith("/api/"):
            if method != "GET" and self.headers.get("X-PyLearn") != "1":
                return self._error(HTTPStatus.FORBIDDEN, "missing X-PyLearn header")
            for m, rx, fn in self.routes:
                if m == method:
                    match = rx.fullmatch(path)
                    if match:
                        try:
                            return fn(self, *match.groups(), query=parse_qs(url.query))
                        except NotFound as e:
                            return self._error(HTTPStatus.NOT_FOUND, str(e))
                        except BadRequest as e:
                            return self._error(HTTPStatus.BAD_REQUEST, str(e))
                        except (ValueError, TypeError, KeyError) as e:
                            return self._error(HTTPStatus.BAD_REQUEST, f"{type(e).__name__}: {e}")
            return self._error(HTTPStatus.NOT_FOUND, "no such API route")
        if method != "GET":
            return self._error(HTTPStatus.METHOD_NOT_ALLOWED, "method not allowed")
        self._static(path)

    def _static(self, path):
        if path in ("/", ""):
            path = "/index.html"
        base, rel = None, None
        for prefix in ("/py/", "/content/", "/notebooks/"):
            if path.startswith(prefix):
                base, rel = STATIC[prefix], path[len(prefix):]
                break
        if base is None:
            base, rel = STATIC["/"], path.lstrip("/")
        target = (base / rel).resolve()
        if base.resolve() not in target.parents and target != base.resolve():
            return self._error(HTTPStatus.FORBIDDEN, "forbidden")
        if not target.is_file():
            return self._error(HTTPStatus.NOT_FOUND, "not found")
        ctype = TYPES.get(target.suffix.lower()) or mimetypes.guess_type(target.name)[0] or "application/octet-stream"
        headers = {}
        if target.suffix == ".ipynb":
            headers["Content-Disposition"] = f'attachment; filename="{target.name}"'
        self._send(HTTPStatus.OK, target.read_bytes(), ctype, headers)


def route(method, pattern):
    def deco(fn):
        Handler.routes.append((method, re.compile(pattern), fn))
        return fn
    return deco


S = lambda h: h.store  # noqa: E731


@route("GET", r"/api/health")
def _health(h, query):
    h._send(200, {"ok": True})


@route("GET", r"/api/dashboard")
def _dashboard(h, query):
    h._send(200, S(h).dashboard())


@route("GET", r"/api/lessons")
def _lessons(h, query):
    h._send(200, {"lessons": S(h).lessons_list(), "counts": S(h).manifest["counts"], "playlist": S(h).manifest["playlist"]})


@route("GET", r"/api/lesson/([\w-]+)")
def _lesson(h, key, query):
    S(h)._check_lesson_key(key)
    h._send(200, S(h).lesson_state(key))


@route("PUT", r"/api/lesson/([\w-]+)/progress")
def _lesson_progress(h, key, query):
    h._send(200, S(h).set_progress(key, h._body()))


@route("GET", r"/api/transcript/(\d+)")
def _transcript(h, n, query):
    h._send(200, S(h).transcript(int(n)), "text/plain; charset=utf-8")


@route("GET", r"/api/exercises")
def _exercises(h, query):
    h._send(200, {"exercises": S(h).exercises_overview()})


@route("POST", r"/api/exercise/([\w-]+)/attempt")
def _attempt(h, eid, query):
    h._send(200, S(h).exercise_attempt(eid, h._body()))


@route("POST", r"/api/exercise/([\w-]+)/event")
def _event(h, eid, query):
    h._send(200, S(h).exercise_event(eid, h._body()))


@route("GET", r"/api/review/queue")
def _queue(h, query):
    h._send(200, S(h).review_queue())


@route("POST", r"/api/review")
def _review(h, query):
    b = h._body()
    h._send(200, S(h).review(b["card_id"], b["rating"], duration_ms=b.get("duration_ms")))


@route("GET", r"/api/cards")
def _cards(h, query):
    h._send(200, {"cards": S(h).cards_list()})


@route("GET", r"/api/cards/stats")
def _cards_stats(h, query):
    h._send(200, S(h).cards_stats())


@route("POST", r"/api/cards")
def _card_add(h, query):
    h._send(201, S(h).add_card(h._body()))


@route("PATCH", r"/api/cards/([\w.-]+)")
def _card_update(h, cid, query):
    h._send(200, S(h).update_card(cid, h._body()))


@route("DELETE", r"/api/cards/([\w.-]+)")
def _card_delete(h, cid, query):
    h._send(200, S(h).delete_card(cid))


@route("GET", r"/api/journal")
def _journal_list(h, query):
    h._send(200, {"entries": S(h).journal_list()})


@route("GET", r"/api/journal/(\d{4}-\d{2}-\d{2})")
def _journal_get(h, day, query):
    h._send(200, S(h).journal_get(day))


@route("PUT", r"/api/journal/(\d{4}-\d{2}-\d{2})")
def _journal_put(h, day, query):
    h._send(200, S(h).journal_put(day, h._body()))


@route("GET", r"/api/roadmap")
def _roadmap(h, query):
    h._send(200, S(h).roadmap())


@route("PUT", r"/api/roadmap/item/([\w-]+)")
def _roadmap_item(h, item, query):
    h._send(200, S(h).roadmap_item(item, h._body()))


@route("GET", r"/api/custom")
def _custom_list(h, query):
    h._send(200, {"items": S(h).custom_list()})


@route("POST", r"/api/custom")
def _custom_add(h, query):
    h._send(201, S(h).custom_add(h._body()))


@route("DELETE", r"/api/custom/(\d+)")
def _custom_delete(h, cid, query):
    h._send(200, S(h).custom_delete(int(cid)))


@route("GET", r"/api/settings")
def _settings(h, query):
    h._send(200, S(h).settings())


@route("PUT", r"/api/settings")
def _settings_put(h, query):
    h._send(200, S(h).update_settings(h._body()))


@route("GET", r"/api/export")
def _export(h, query):
    data = S(h).export_all()
    name = f"pylearn-backup-{data['exported_at'][:10]}.json"
    h._send(200, data, headers={"Content-Disposition": f'attachment; filename="{name}"'})


@route("GET", r"/api/export/cards\.csv")
def _export_csv(h, query):
    h._send(200, S(h).cards_csv(), "text/csv; charset=utf-8",
            headers={"Content-Disposition": 'attachment; filename="pylearn-cards.csv"'})


@route("POST", r"/api/import")
def _import(h, query):
    h._send(200, S(h).import_all(h._body()))


@route("POST", r"/api/run")
def _run(h, query):
    b = h._body()
    mode = b.get("mode", "tests")
    payload = b.get("stdin", []) if mode == "run" else b.get("tests", [])
    h._send(200, run_local(str(b.get("code", "")), mode, payload, timeout=min(int(b.get("timeout", 10)), 30)))


def make_server(port, db_path, content_dir=APP / "content"):
    Handler.store = Store(db_path, content_dir)
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def main(argv=None):
    ap = argparse.ArgumentParser(description="PyLearn local learning platform")
    ap.add_argument("--port", type=int, default=int(os.environ.get("PYLEARN_PORT", 8765)))
    ap.add_argument("--data", default=os.environ.get("PYLEARN_DB", str(ROOT / "data" / "learning.db")))
    ap.add_argument("--no-browser", action="store_true")
    a = ap.parse_args(argv)
    srv = make_server(a.port, a.data)
    url = f"http://127.0.0.1:{a.port}/"
    print(f"PyLearn running at {url}  (data: {a.data})  Ctrl+C to stop.")
    if not a.no_browser:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
