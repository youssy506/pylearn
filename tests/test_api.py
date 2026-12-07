"""HTTP-level tests: routing, security checks, static files, the local runner."""
import http.client
import json
import os
import pathlib
import shutil
import sys
import tempfile
import threading
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "app"))
os.environ["PYLEARN_QUIET"] = "1"
import server  # noqa: E402


class ApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.srv = server.make_server(0, pathlib.Path(cls.tmp) / "api.db")
        cls.port = cls.srv.server_address[1]
        cls.thread = threading.Thread(target=cls.srv.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()
        server.Handler.store.db.close()
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def req(self, method, path, body=None, headers=None, host=None):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=30)
        h = {"Host": host or f"127.0.0.1:{self.port}"}
        if method != "GET":
            h["X-PyLearn"] = "1"
        h.update(headers or {})
        data = None
        if body is not None:
            data = json.dumps(body).encode()
            h["Content-Type"] = "application/json"
        c.request(method, path, body=data, headers=h)
        r = c.getresponse()
        raw = r.read()
        c.close()
        try:
            return r.status, json.loads(raw), r
        except json.JSONDecodeError:
            return r.status, raw.decode("utf-8", "replace"), r

    def test_static_files(self):
        st, body, r = self.req("GET", "/")
        self.assertEqual(st, 200)
        self.assertIn("PyLearn", body)
        st, body, r = self.req("GET", "/js/app.js")
        self.assertEqual(st, 200)
        self.assertTrue(r.getheader("Content-Type").startswith("text/javascript"))
        st, body, r = self.req("GET", "/py/checker.py")
        self.assertEqual(st, 200)
        st, body, r = self.req("GET", "/content/lessons/001.json")
        self.assertEqual(body["number"], 1)

    def test_path_traversal_blocked(self):
        for p in ("/../server.py", "/..%2f..%2fapp/server.py", "/content/../store.py"):
            st, _, _ = self.req("GET", p)
            self.assertIn(st, (403, 404), p)

    def test_notebook_download(self):
        st, body, r = self.req("GET", "/notebooks/python/001_start-coding-with-python.ipynb")
        self.assertEqual(st, 200)
        self.assertIn("attachment", r.getheader("Content-Disposition"))
        self.assertEqual(body["nbformat"], 4)

    def test_security_checks(self):
        st, _, _ = self.req("GET", "/api/health", host="evil.example.com")
        self.assertEqual(st, 403)                                     # DNS rebinding
        c = http.client.HTTPConnection("127.0.0.1", self.port)
        c.request("PUT", "/api/settings", body=b'{"theme":"dark"}', headers={"Content-Type": "application/json"})
        self.assertEqual(c.getresponse().status, 403)                 # no X-PyLearn header
        c.close()
        st, _, _ = self.req("OPTIONS", "/api/settings")
        self.assertEqual(st, 403)                                     # never approve CORS preflight

    def test_lesson_flow_over_http(self):
        st, d, _ = self.req("GET", "/api/lessons")
        self.assertEqual(st, 200)
        self.assertEqual(len([l for l in d["lessons"] if l["kind"] == "playlist"]), 93)
        st, d, _ = self.req("PUT", "/api/lesson/py010/progress", {"watched": True})
        self.assertEqual(st, 200)
        self.assertTrue(d["watched"])
        st, d, _ = self.req("POST", "/api/exercise/py010-e1/attempt", {"passed": True, "code": "x"})
        self.assertTrue(d["passed"])
        st, q, _ = self.req("GET", "/api/review/queue")
        self.assertGreater(len(q["cards"]), 0)
        st, c, _ = self.req("POST", "/api/review", {"card_id": q["cards"][0]["id"], "rating": 3})
        self.assertEqual(st, 200)
        self.assertEqual(c["reps"], 1)
        st, d, _ = self.req("GET", "/api/dashboard")
        self.assertGreaterEqual(d["today"]["videos"], 1)

    def test_errors_are_json(self):
        st, d, _ = self.req("GET", "/api/lesson/py999")
        self.assertEqual(st, 404)
        self.assertIn("error", d)
        st, d, _ = self.req("POST", "/api/review", {"card_id": "py001-c1", "rating": 9})
        self.assertEqual(st, 400)
        st, d, _ = self.req("GET", "/api/nope")
        self.assertEqual(st, 404)

    def test_export_endpoints(self):
        st, d, r = self.req("GET", "/api/export")
        self.assertEqual(d["app"], "pylearn")
        self.assertIn("attachment", r.getheader("Content-Disposition"))
        st, text, r = self.req("GET", "/api/export/cards.csv")
        self.assertTrue(text.startswith("id,lesson"))

    def test_transcript_endpoint(self):
        st, text, _ = self.req("GET", "/api/transcript/1")
        self.assertEqual(st, 200)
        self.assertIn("Sg4GMVMdOPo", text)

    def test_local_runner(self):
        st, d, _ = self.req("POST", "/api/run", {"mode": "run", "code": "n = input('Name: ')\nprint('Hi', n)", "stdin": ["Ann"]})
        self.assertEqual(d["result"]["stdout"], "Name: Ann\nHi Ann\n")
        tests = [{"stdin": ["2"], "expect": ["4"], "absent": [], "check": None, "name": None, "rand": None}]
        st, d, _ = self.req("POST", "/api/run", {"mode": "tests", "code": "x = int(input())\nprint(x * 2)", "tests": tests})
        self.assertTrue(d["result"][0]["passed"])
        st, d, _ = self.req("POST", "/api/run", {"mode": "run", "code": "while True: pass", "stdin": [], "timeout": 2})
        self.assertTrue(d.get("timeout"))


if __name__ == "__main__":
    unittest.main()
