"""All persistent state (SQLite) and the learning logic on top of it.

The HTTP layer (server.py) only parses requests and calls these methods, so the
tests can exercise everything here directly, including with a fake `now`.
"""
import csv
import io
import json
import pathlib
import sqlite3
import threading
from datetime import datetime, timedelta, date

import fsrs

SCHEMA = """
CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS lesson_progress (
    lesson_key TEXT PRIMARY KEY, watched INTEGER NOT NULL DEFAULT 0, watched_at TEXT,
    status TEXT NOT NULL DEFAULT 'not_started', explanation TEXT NOT NULL DEFAULT '',
    notes TEXT NOT NULL DEFAULT '', updated_at TEXT);
CREATE TABLE IF NOT EXISTS exercise_progress (
    exercise_id TEXT PRIMARY KEY, lesson_key TEXT NOT NULL, level TEXT,
    attempts INTEGER NOT NULL DEFAULT 0, passed INTEGER NOT NULL DEFAULT 0,
    passed_clean INTEGER NOT NULL DEFAULT 0, first_passed_at TEXT,
    hints_used INTEGER NOT NULL DEFAULT 0, solution_viewed INTEGER NOT NULL DEFAULT 0,
    last_code TEXT, updated_at TEXT);
CREATE TABLE IF NOT EXISTS cards (
    id TEXT PRIMARY KEY, lesson_key TEXT, kind TEXT NOT NULL, front TEXT NOT NULL,
    back TEXT NOT NULL, code TEXT, source TEXT NOT NULL DEFAULT 'builtin', ord INTEGER NOT NULL DEFAULT 0,
    suspended INTEGER NOT NULL DEFAULT 0, created_at TEXT,
    state INTEGER NOT NULL DEFAULT 0, due TEXT, stability REAL NOT NULL DEFAULT 0,
    difficulty REAL NOT NULL DEFAULT 0, reps INTEGER NOT NULL DEFAULT 0,
    lapses INTEGER NOT NULL DEFAULT 0, last_review TEXT);
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT, card_id TEXT NOT NULL, ts TEXT NOT NULL, day TEXT NOT NULL,
    rating INTEGER NOT NULL, state_before INTEGER NOT NULL, elapsed_days REAL, scheduled_seconds INTEGER,
    stability REAL, difficulty REAL, duration_ms INTEGER);
CREATE TABLE IF NOT EXISTS journal (
    day TEXT PRIMARY KEY, learned TEXT NOT NULL DEFAULT '', understood TEXT NOT NULL DEFAULT '',
    struggled TEXT NOT NULL DEFAULT '', questions TEXT NOT NULL DEFAULT '', revisit TEXT NOT NULL DEFAULT '',
    projects TEXT NOT NULL DEFAULT '', minutes INTEGER NOT NULL DEFAULT 0, updated_at TEXT);
CREATE TABLE IF NOT EXISTS activity (
    id INTEGER PRIMARY KEY AUTOINCREMENT, ts TEXT NOT NULL, day TEXT NOT NULL, kind TEXT NOT NULL,
    ref TEXT, value REAL);
CREATE TABLE IF NOT EXISTS roadmap_items (item_id TEXT PRIMARY KEY, done INTEGER NOT NULL DEFAULT 0, done_at TEXT, note TEXT NOT NULL DEFAULT '');
CREATE TABLE IF NOT EXISTS custom_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT, kind TEXT NOT NULL, title TEXT NOT NULL, url TEXT NOT NULL DEFAULT '',
    track TEXT NOT NULL DEFAULT 'python', description TEXT NOT NULL DEFAULT '', created_at TEXT);
CREATE INDEX IF NOT EXISTS idx_reviews_day ON reviews(day);
CREATE INDEX IF NOT EXISTS idx_activity_day ON activity(day);
CREATE INDEX IF NOT EXISTS idx_cards_due ON cards(due);
"""
TABLES = ["settings", "lesson_progress", "exercise_progress", "cards", "reviews", "journal", "activity",
          "roadmap_items", "custom_items"]
DEFAULT_SETTINGS = {"daily_video_goal": 10, "new_cards_per_day": 20, "desired_retention": 0.9,
                    "theme": "auto", "unlocked_phases": [], "engine": "pyodide"}
STATUSES = ("not_started", "in_progress", "completed", "needs_revision")
JOURNAL_FIELDS = ("learned", "understood", "struggled", "questions", "revisit", "projects")
CARD_KINDS = ("concept", "syntax", "predict", "debug", "explain", "apply")
MASTERED_DAYS = 21
RETAINED_DAYS = 7
STREAK_KINDS = ("watch", "exercise_pass", "review", "journal")


class NotFound(Exception):
    pass


class BadRequest(Exception):
    pass


def iso(dt):
    return dt.isoformat(timespec="seconds")


def lkey(n):
    return f"py{int(n):03d}"


class Store:
    def __init__(self, db_path, content_dir):
        self.content_dir = pathlib.Path(content_dir)
        pathlib.Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(db_path), check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA journal_mode=WAL")
        self.lock = threading.RLock()
        with self.lock, self.db:
            self.db.executescript(SCHEMA)
        self.load_content()

    # ------------------------------------------------------------------ content
    def load_content(self):
        self.manifest = json.loads((self.content_dir / "manifest.json").read_text(encoding="utf-8"))
        self.roadmap_data = json.loads((self.content_dir / "roadmap.json").read_text(encoding="utf-8"))
        self.videos = {v["number"]: v for v in self.manifest["videos"]}
        self.lessons = {}
        for f in sorted((self.content_dir / "lessons").glob("*.json")):
            L = json.loads(f.read_text(encoding="utf-8"))
            self.lessons[L["number"]] = L
        self.exercise_index = {}
        for n, L in self.lessons.items():
            for x in L["exercises"]:
                self.exercise_index[x["id"]] = (n, x)
        self.sync_cards()

    def sync_cards(self):
        """Insert new built-in cards and refresh their text; scheduling state is kept."""
        now = iso(datetime.now())
        with self.lock, self.db:
            for n, L in self.lessons.items():
                for i, c in enumerate(L["cards"]):
                    self.db.execute(
                        """INSERT INTO cards (id, lesson_key, kind, front, back, code, source, ord, created_at)
                           VALUES (?,?,?,?,?,?, 'builtin', ?, ?)
                           ON CONFLICT(id) DO UPDATE SET kind=excluded.kind, front=excluded.front,
                           back=excluded.back, code=excluded.code, ord=excluded.ord""",
                        (c["id"], lkey(n), c["kind"], c["front"], c["back"], c["code"], n * 100 + i, now))

    def transcript(self, n):
        v = self.videos.get(n)
        if not v:
            raise NotFound("no such video")
        p = self.content_dir.parent.parent / "content" / "transcripts" / f"{n:03d}_{v['id']}.txt"
        if not p.exists():
            raise NotFound("transcript not downloaded yet")
        return p.read_text(encoding="utf-8")

    # ------------------------------------------------------------------ settings
    def settings(self):
        s = dict(DEFAULT_SETTINGS)
        for r in self.db.execute("SELECT key, value FROM settings"):
            s[r["key"]] = json.loads(r["value"])
        return s

    def update_settings(self, data):
        allowed = {"daily_video_goal": int, "new_cards_per_day": int, "desired_retention": float,
                   "theme": str, "unlocked_phases": list, "engine": str}
        with self.lock, self.db:
            for k, v in data.items():
                if k not in allowed:
                    raise BadRequest(f"unknown setting {k}")
                v = allowed[k](v)
                if k == "desired_retention" and not 0.7 <= v <= 0.97:
                    raise BadRequest("desired_retention must be between 0.70 and 0.97")
                if k in ("daily_video_goal", "new_cards_per_day") and not 0 <= v <= 500:
                    raise BadRequest(f"{k} out of range")
                if k == "theme" and v not in ("auto", "light", "dark"):
                    raise BadRequest("theme must be auto, light or dark")
                if k == "engine" and v not in ("pyodide", "local"):
                    raise BadRequest("engine must be pyodide or local")
                self.db.execute("INSERT INTO settings VALUES (?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                                (k, json.dumps(v)))
        return self.settings()

    # ------------------------------------------------------------------ activity
    def log(self, kind, ref=None, value=None, now=None):
        now = now or datetime.now()
        self.db.execute("INSERT INTO activity (ts, day, kind, ref, value) VALUES (?,?,?,?,?)",
                        (iso(now), now.date().isoformat(), kind, ref, value))

    # ------------------------------------------------------------------ lessons
    def _progress_rows(self):
        return {r["lesson_key"]: dict(r) for r in self.db.execute("SELECT * FROM lesson_progress")}

    def _exercise_rows(self):
        return {r["exercise_id"]: dict(r) for r in self.db.execute("SELECT * FROM exercise_progress")}

    def _card_rows(self):
        return [dict(r) for r in self.db.execute("SELECT * FROM cards")]

    def _lesson_summary(self, key, prog, ex_rows, cards_by_lesson, n_exercises, exercise_ids):
        p = prog.get(key) or {"watched": 0, "status": "not_started", "explanation": "", "notes": "", "watched_at": None}
        ex = [ex_rows[e] for e in exercise_ids if e in ex_rows]
        passed = sum(1 for e in ex if e["passed"])
        clean = sum(1 for e in ex if e["passed_clean"])
        cards = cards_by_lesson.get(key, [])
        retained = sum(1 for c in cards if c["stability"] >= RETAINED_DAYS)
        mastered_cards = sum(1 for c in cards if c["stability"] >= MASTERED_DAYS)
        practised = n_exercises > 0 and passed == n_exercises
        retention = bool(cards) and retained / len(cards) >= 0.8
        explained = len((p["explanation"] or "").strip()) >= 80
        mastered = practised and clean == n_exercises and retention and explained
        parts = [bool(p["watched"])]
        if n_exercises:
            parts.append(practised)
        if cards:
            parts.append(retention)
        if n_exercises and cards:
            parts.append(mastered)
        score = sum(parts) / len(parts)
        # partial credit inside a lesson so progress bars move as you work
        partial = [1.0 if p["watched"] else 0.0]
        if n_exercises:
            partial.append(passed / n_exercises)
        if cards:
            partial.append(retained / len(cards))
        if n_exercises and cards:
            partial.append(1.0 if mastered else 0.0)
        return {
            "watched": bool(p["watched"]), "watched_at": p["watched_at"], "status": p["status"],
            "explanation": p["explanation"], "notes": p["notes"],
            "exercises_total": n_exercises, "exercises_passed": passed, "exercises_clean": clean,
            "cards_total": len(cards), "cards_retained": retained, "cards_mastered": mastered_cards,
            "practised": practised, "retained": retention, "explained": explained, "mastered": mastered,
            "level": 4 if mastered else 3 if (practised and retention) else 2 if practised else 1 if p["watched"] else 0,
            "score": score, "progress": sum(partial) / len(partial),
        }

    def _cards_by_lesson(self):
        out = {}
        for c in self._card_rows():
            out.setdefault(c["lesson_key"], []).append(c)
        return out

    def lessons_list(self):
        with self.lock:
            prog, ex_rows, cbl = self._progress_rows(), self._exercise_rows(), self._cards_by_lesson()
            out = []
            for n, v in sorted(self.videos.items()):
                L = self.lessons.get(n)
                ids = [x["id"] for x in L["exercises"]] if L else []
                item = {k: v[k] for k in ("number", "id", "title", "url", "duration", "slug", "transcript", "status",
                                          "notebook", "phase", "module", "module_title")}
                item["key"] = lkey(n)
                item["content_status"] = item.pop("status")
                item["kind"] = "playlist"
                if L:
                    item["summary"] = L["summary"]
                    item["objectives"] = L["objectives"]
                    item["search"] = " ".join([L["summary"], " ".join(L["objectives"]),
                                               " ".join(c["term"] for c in L["concepts"]),
                                               " ".join(s["code"] for s in L["syntax"]), " ".join(L["terms"])])
                item["progress"] = self._lesson_summary(item["key"], prog, ex_rows, cbl, len(ids), ids)
                out.append(item)
            for c in self.db.execute("SELECT * FROM custom_items ORDER BY id"):
                key = f"c{c['id']}"
                out.append({"key": key, "number": None, "title": c["title"], "url": c["url"], "kind": c["kind"],
                            "track": c["track"], "summary": c["description"], "content_status": "custom",
                            "custom_id": c["id"], "search": c["description"],
                            "progress": self._lesson_summary(key, prog, ex_rows, cbl, 0, [])})
            return out

    def lesson_state(self, key):
        """Progress + per-exercise state for one lesson page."""
        with self.lock:
            prog, ex_rows, cbl = self._progress_rows(), self._exercise_rows(), self._cards_by_lesson()
            ids = []
            if key.startswith("py"):
                L = self.lessons.get(int(key[2:]))
                ids = [x["id"] for x in L["exercises"]] if L else []
            summary = self._lesson_summary(key, prog, ex_rows, cbl, len(ids), ids)
            summary["exercises"] = {e: self._exercise_public(ex_rows.get(e)) for e in ids}
            summary["cards"] = [self._card_public(c) for c in cbl.get(key, [])]
            return summary

    def set_progress(self, key, data, now=None):
        now = now or datetime.now()
        self._check_lesson_key(key)
        with self.lock, self.db:
            row = self.db.execute("SELECT * FROM lesson_progress WHERE lesson_key=?", (key,)).fetchone()
            cur = dict(row) if row else {"watched": 0, "watched_at": None, "status": "not_started", "explanation": "", "notes": ""}
            if "watched" in data:
                w = 1 if data["watched"] else 0
                if w and not cur["watched"]:
                    cur["watched_at"] = iso(now)
                    self.log("watch", key, now=now)
                    if cur["status"] == "not_started":
                        cur["status"] = "in_progress"
                if not w and cur["watched"]:
                    # undo today's watch record so stats stay honest
                    self.db.execute("DELETE FROM activity WHERE kind='watch' AND ref=? AND day=?",
                                    (key, now.date().isoformat()))
                    cur["watched_at"] = None
                cur["watched"] = w
            if "status" in data:
                if data["status"] not in STATUSES:
                    raise BadRequest("bad status")
                if data["status"] == "completed" and cur["status"] != "completed":
                    self.log("lesson_complete", key, now=now)
                cur["status"] = data["status"]
            for f in ("explanation", "notes"):
                if f in data:
                    cur[f] = str(data[f])[:20000]
            self.db.execute(
                """INSERT INTO lesson_progress (lesson_key, watched, watched_at, status, explanation, notes, updated_at)
                   VALUES (?,?,?,?,?,?,?) ON CONFLICT(lesson_key) DO UPDATE SET watched=excluded.watched,
                   watched_at=excluded.watched_at, status=excluded.status, explanation=excluded.explanation,
                   notes=excluded.notes, updated_at=excluded.updated_at""",
                (key, cur["watched"], cur["watched_at"], cur["status"], cur["explanation"], cur["notes"], iso(now)))
        return self.lesson_state(key)

    def _check_lesson_key(self, key):
        if key.startswith("py") and key[2:].isdigit() and int(key[2:]) in self.videos:
            return
        if key.startswith("c") and key[1:].isdigit() and self.db.execute(
                "SELECT 1 FROM custom_items WHERE id=?", (int(key[1:]),)).fetchone():
            return
        raise NotFound(f"no lesson {key}")

    # ------------------------------------------------------------------ exercises
    @staticmethod
    def _exercise_public(r):
        if not r:
            return {"attempts": 0, "passed": False, "passed_clean": False, "hints_used": 0,
                    "solution_viewed": False, "last_code": None, "first_passed_at": None}
        return {"attempts": r["attempts"], "passed": bool(r["passed"]), "passed_clean": bool(r["passed_clean"]),
                "hints_used": r["hints_used"], "solution_viewed": bool(r["solution_viewed"]),
                "last_code": r["last_code"], "first_passed_at": r["first_passed_at"]}

    def _exercise_row(self, eid):
        if eid not in self.exercise_index:
            raise NotFound(f"no exercise {eid}")
        n, x = self.exercise_index[eid]
        row = self.db.execute("SELECT * FROM exercise_progress WHERE exercise_id=?", (eid,)).fetchone()
        if row:
            return dict(row)
        return {"exercise_id": eid, "lesson_key": lkey(n), "level": x["level"], "attempts": 0, "passed": 0,
                "passed_clean": 0, "first_passed_at": None, "hints_used": 0, "solution_viewed": 0,
                "last_code": None, "updated_at": None}

    def _save_exercise(self, r):
        cols = list(r.keys())
        self.db.execute(f"INSERT OR REPLACE INTO exercise_progress ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})",
                        [r[c] for c in cols])

    def exercise_attempt(self, eid, data, now=None):
        now = now or datetime.now()
        with self.lock, self.db:
            r = self._exercise_row(eid)
            r["attempts"] += 1
            r["last_code"] = str(data.get("code", ""))[:50000]
            r["updated_at"] = iso(now)
            passed = bool(data.get("passed"))
            self.log("exercise_attempt", eid, 1 if passed else 0, now=now)
            if passed and not r["passed"]:
                r["passed"] = 1
                r["first_passed_at"] = iso(now)
                r["passed_clean"] = 0 if r["solution_viewed"] else 1
                self.log("exercise_pass", eid, now=now)
            self._save_exercise(r)
            # working on a lesson's exercises means it is in progress
            self.db.execute("""INSERT INTO lesson_progress (lesson_key, status, updated_at) VALUES (?, 'in_progress', ?)
                               ON CONFLICT(lesson_key) DO UPDATE SET status=CASE WHEN status='not_started'
                               THEN 'in_progress' ELSE status END""", (r["lesson_key"], iso(now)))
        return self._exercise_public(r)

    def exercise_event(self, eid, data, now=None):
        now = now or datetime.now()
        with self.lock, self.db:
            r = self._exercise_row(eid)
            t = data.get("type")
            if t == "hint":
                n_hints = len(self.exercise_index[eid][1]["hints"])
                r["hints_used"] = max(r["hints_used"], min(int(data.get("count", 1)), n_hints))
            elif t == "solution":
                r["solution_viewed"] = 1
            elif t == "save":
                r["last_code"] = str(data.get("code", ""))[:50000]
            else:
                raise BadRequest("event type must be hint, solution or save")
            r["updated_at"] = iso(now)
            self._save_exercise(r)
        return self._exercise_public(r)

    def exercises_overview(self):
        with self.lock:
            ex_rows = self._exercise_rows()
            out = []
            for eid, (n, x) in sorted(self.exercise_index.items()):
                out.append({"id": eid, "lesson": n, "lesson_title": self.videos[n]["title"], "level": x["level"],
                            "title": x["title"], **self._exercise_public(ex_rows.get(eid))})
            return out

    # ------------------------------------------------------------------ flashcards
    def _unlocked_keys(self):
        keys = {r["lesson_key"] for r in self.db.execute(
            "SELECT lesson_key FROM lesson_progress WHERE watched=1 OR status!='not_started'")}
        return keys

    @staticmethod
    def _card_public(c, now=None):
        st = fsrs.CardState(c["state"], c["stability"], c["difficulty"], c["reps"], c["lapses"], c["last_review"], c["due"])
        r = fsrs.current_retrievability(st, now or datetime.now())
        return {"id": c["id"], "lesson_key": c["lesson_key"], "kind": c["kind"], "front": c["front"], "back": c["back"],
                "code": c["code"], "source": c["source"], "suspended": bool(c["suspended"]),
                "state": fsrs.STATE_NAMES[c["state"]], "due": c["due"], "stability": round(c["stability"], 2),
                "difficulty": round(c["difficulty"], 2), "reps": c["reps"], "lapses": c["lapses"],
                "last_review": c["last_review"], "retrievability": None if r is None else round(r, 3),
                "mastered": c["stability"] >= MASTERED_DAYS}

    def _card_available(self, c, unlocked):
        if c["suspended"]:
            return False
        return c["source"] == "custom" or c["lesson_key"] in unlocked

    def review_queue(self, now=None, limit=50):
        now = now or datetime.now()
        s = self.settings()
        with self.lock:
            unlocked = self._unlocked_keys()
            cards = [c for c in self._card_rows() if self._card_available(c, unlocked)]
            today = now.date().isoformat()
            new_today = self.db.execute("SELECT COUNT(DISTINCT card_id) FROM reviews WHERE day=? AND state_before=0",
                                        (today,)).fetchone()[0]
            new_left = max(0, int(s["new_cards_per_day"]) - new_today)
            now_s = iso(now)
            learning = sorted([c for c in cards if c["state"] in (1, 3) and c["due"] <= now_s], key=lambda c: c["due"])
            review = sorted([c for c in cards if c["state"] == 2 and c["due"] <= now_s], key=lambda c: c["due"])
            new = sorted([c for c in cards if c["state"] == 0], key=lambda c: (c["ord"], c["id"]))
            new_pick = new[:new_left]
            # interleave: one new card after every two reviews
            mixed, ri, ni = [], 0, 0
            while ri < len(review) or ni < len(new_pick):
                for _ in range(2):
                    if ri < len(review):
                        mixed.append(review[ri]); ri += 1
                if ni < len(new_pick):
                    mixed.append(new_pick[ni]); ni += 1
            queue = learning + mixed
            upcoming = [c["due"] for c in cards if c["state"] in (1, 3) and c["due"] > now_s]
            retention = float(s["desired_retention"])
            items = []
            for c in queue[:limit]:
                st = fsrs.CardState(c["state"], c["stability"], c["difficulty"], c["reps"], c["lapses"], c["last_review"], c["due"])
                d = self._card_public(c, now)
                d["preview"] = fsrs.preview(st, now, retention)
                d["lesson_title"] = self._lesson_title(c["lesson_key"])
                items.append(d)
            return {"cards": items,
                    "counts": {"learning": len(learning), "review": len(review), "new": len(new_pick),
                               "new_available": len(new), "new_left_today": new_left},
                    "next_learning_due": min(upcoming) if upcoming else None}

    def _lesson_title(self, key):
        if key and key.startswith("py"):
            n = int(key[2:])
            return f"{n}. {self.videos[n]['title']}"
        if key and key.startswith("c"):
            r = self.db.execute("SELECT title FROM custom_items WHERE id=?", (int(key[1:]),)).fetchone()
            return r["title"] if r else None
        return None

    def review(self, card_id, rating, now=None, duration_ms=None):
        now = now or datetime.now()
        rating = int(rating)
        if rating not in (1, 2, 3, 4):
            raise BadRequest("rating must be 1-4")
        s = self.settings()
        with self.lock, self.db:
            c = self.db.execute("SELECT * FROM cards WHERE id=?", (card_id,)).fetchone()
            if not c:
                raise NotFound("no such card")
            st = fsrs.CardState(c["state"], c["stability"], c["difficulty"], c["reps"], c["lapses"], c["last_review"], c["due"])
            new, info = fsrs.schedule(st, rating, now, float(s["desired_retention"]))
            self.db.execute("""UPDATE cards SET state=?, stability=?, difficulty=?, reps=?, lapses=?, last_review=?, due=?
                               WHERE id=?""", (new.state, new.stability, new.difficulty, new.reps, new.lapses,
                                              new.last_review, new.due, card_id))
            self.db.execute("""INSERT INTO reviews (card_id, ts, day, rating, state_before, elapsed_days, scheduled_seconds,
                               stability, difficulty, duration_ms) VALUES (?,?,?,?,?,?,?,?,?,?)""",
                            (card_id, iso(now), now.date().isoformat(), rating, c["state"], info["elapsed_days"],
                             info["scheduled_seconds"], new.stability, new.difficulty, duration_ms))
            self.log("review", card_id, rating, now=now)
            row = self.db.execute("SELECT * FROM cards WHERE id=?", (card_id,)).fetchone()
        return self._card_public(dict(row), now)

    def cards_list(self, now=None):
        now = now or datetime.now()
        with self.lock:
            unlocked = self._unlocked_keys()
            wrong = {r["card_id"]: r["n"] for r in self.db.execute(
                "SELECT card_id, COUNT(*) n FROM reviews WHERE rating=1 GROUP BY card_id")}
            out = []
            for c in sorted(self._card_rows(), key=lambda c: (c["ord"], c["id"])):
                d = self._card_public(c, now)
                d["unlocked"] = c["source"] == "custom" or c["lesson_key"] in unlocked
                d["again_count"] = wrong.get(c["id"], 0)
                d["lesson_title"] = self._lesson_title(c["lesson_key"])
                out.append(d)
            return out

    def cards_stats(self, now=None):
        now = now or datetime.now()
        with self.lock:
            unlocked = self._unlocked_keys()
            cards = self._card_rows()
            avail = [c for c in cards if self._card_available(c, unlocked)]
            now_s = iso(now)
            due = sum(1 for c in avail if c["state"] != 0 and c["due"] <= now_s)
            since = (now - timedelta(days=30)).date().isoformat()
            rv = self.db.execute("""SELECT COUNT(*) n, SUM(rating>1) ok FROM reviews
                                    WHERE state_before=2 AND day>=?""", (since,)).fetchone()
            retention = (rv["ok"] / rv["n"]) if rv["n"] else None
            ratings = {str(k): 0 for k in (1, 2, 3, 4)}
            for r in self.db.execute("SELECT rating, COUNT(*) n FROM reviews GROUP BY rating"):
                ratings[str(r["rating"])] = r["n"]
            per_day = {}
            for r in self.db.execute("SELECT day, COUNT(*) n, SUM(rating=1) again FROM reviews WHERE day>=? GROUP BY day",
                                     (since,)):
                per_day[r["day"]] = {"reviews": r["n"], "again": r["again"]}
            forecast = []
            for i in range(7):
                d = (now.date() + timedelta(days=i)).isoformat()
                end = d + "T23:59:59"
                forecast.append({"day": d, "due": sum(1 for c in avail if c["state"] != 0 and c["due"] <= end and
                                                      (i == 0 or c["due"] > (now.date() + timedelta(days=i - 1)).isoformat() + "T23:59:59"))})
            wrong = [dict(r) for r in self.db.execute(
                """SELECT r.card_id, COUNT(*) again, c.front, c.lesson_key, c.lapses FROM reviews r JOIN cards c ON c.id=r.card_id
                   WHERE r.rating=1 GROUP BY r.card_id HAVING again>=2 ORDER BY again DESC, c.lapses DESC LIMIT 15""")]
            history = [dict(r) for r in self.db.execute(
                """SELECT r.ts, r.rating, r.card_id, c.front FROM reviews r LEFT JOIN cards c ON c.id=r.card_id
                   ORDER BY r.id DESC LIMIT 50""")]
            return {
                "total": len(cards), "unlocked": len(avail), "new": sum(1 for c in avail if c["state"] == 0),
                "learning": sum(1 for c in avail if c["state"] in (1, 3)), "due": due,
                "mastered": sum(1 for c in cards if c["stability"] >= MASTERED_DAYS),
                "retained": sum(1 for c in cards if c["stability"] >= RETAINED_DAYS),
                "reviews_total": self.db.execute("SELECT COUNT(*) FROM reviews").fetchone()[0],
                "retention_30d": retention, "retention_reviews_30d": rv["n"], "ratings": ratings,
                "per_day": per_day, "forecast": forecast, "frequently_wrong": wrong, "history": history,
            }

    def add_card(self, data, now=None):
        now = now or datetime.now()
        kind = data.get("kind", "concept")
        front, back = str(data.get("front", "")).strip(), str(data.get("back", "")).strip()
        if kind not in CARD_KINDS:
            raise BadRequest(f"kind must be one of {CARD_KINDS}")
        if not front or not back:
            raise BadRequest("front and back are required")
        key = data.get("lesson_key") or None
        if key:
            self._check_lesson_key(key)
        with self.lock, self.db:
            n = self.db.execute("SELECT COUNT(*) FROM cards WHERE source='custom'").fetchone()[0]
            cid = f"u{int(now.timestamp() * 1000)}-{n + 1}"
            self.db.execute("""INSERT INTO cards (id, lesson_key, kind, front, back, code, source, ord, created_at)
                               VALUES (?,?,?,?,?,?, 'custom', ?, ?)""",
                            (cid, key, kind, front, back, data.get("code") or None, 10 ** 6 + n, iso(now)))
            row = self.db.execute("SELECT * FROM cards WHERE id=?", (cid,)).fetchone()
        return self._card_public(dict(row), now)

    def update_card(self, cid, data):
        with self.lock, self.db:
            c = self.db.execute("SELECT * FROM cards WHERE id=?", (cid,)).fetchone()
            if not c:
                raise NotFound("no such card")
            if "suspended" in data:
                self.db.execute("UPDATE cards SET suspended=? WHERE id=?", (1 if data["suspended"] else 0, cid))
            if data.get("reset"):
                self.db.execute("""UPDATE cards SET state=0, stability=0, difficulty=0, reps=0, lapses=0,
                                   last_review=NULL, due=NULL WHERE id=?""", (cid,))
            edits = {k: data[k] for k in ("front", "back", "code", "kind") if k in data}
            if edits:
                if c["source"] != "custom":
                    raise BadRequest("built-in cards can't be edited (suspend it and add your own version)")
                if "kind" in edits and edits["kind"] not in CARD_KINDS:
                    raise BadRequest("bad kind")
                for k, v in edits.items():
                    self.db.execute(f"UPDATE cards SET {k}=? WHERE id=?", (v, cid))
            row = self.db.execute("SELECT * FROM cards WHERE id=?", (cid,)).fetchone()
        return self._card_public(dict(row))

    def delete_card(self, cid):
        with self.lock, self.db:
            c = self.db.execute("SELECT source FROM cards WHERE id=?", (cid,)).fetchone()
            if not c:
                raise NotFound("no such card")
            if c["source"] != "custom":
                raise BadRequest("built-in cards can be suspended, not deleted")
            self.db.execute("DELETE FROM cards WHERE id=?", (cid,))
            self.db.execute("DELETE FROM reviews WHERE card_id=?", (cid,))
        return {"deleted": cid}

    # ------------------------------------------------------------------ journal
    def journal_list(self, limit=365):
        with self.lock:
            return [dict(r) for r in self.db.execute("SELECT * FROM journal ORDER BY day DESC LIMIT ?", (limit,))]

    def journal_get(self, day):
        self._check_day(day)
        r = self.db.execute("SELECT * FROM journal WHERE day=?", (day,)).fetchone()
        if r:
            return dict(r)
        return {"day": day, **{f: "" for f in JOURNAL_FIELDS}, "minutes": 0, "updated_at": None}

    @staticmethod
    def _check_day(day):
        try:
            date.fromisoformat(day)
        except (TypeError, ValueError):
            raise BadRequest("day must be YYYY-MM-DD")

    def journal_put(self, day, data, now=None):
        now = now or datetime.now()
        self._check_day(day)
        cur = self.journal_get(day)
        for f in JOURNAL_FIELDS:
            if f in data:
                cur[f] = str(data[f])[:20000]
        if "minutes" in data:
            cur["minutes"] = max(0, min(1440, int(data["minutes"] or 0)))
        nonempty = any(cur[f].strip() for f in JOURNAL_FIELDS)
        with self.lock, self.db:
            existed = self.db.execute("SELECT 1 FROM activity WHERE kind='journal' AND ref=?", (day,)).fetchone()
            self.db.execute(f"""INSERT OR REPLACE INTO journal (day, {','.join(JOURNAL_FIELDS)}, minutes, updated_at)
                                VALUES (?, {','.join('?' * len(JOURNAL_FIELDS))}, ?, ?)""",
                            [day] + [cur[f] for f in JOURNAL_FIELDS] + [cur["minutes"], iso(now)])
            if nonempty and not existed and day == now.date().isoformat():
                self.log("journal", day, now=now)
        return self.journal_get(day)

    # ------------------------------------------------------------------ custom items
    def custom_add(self, data, now=None):
        now = now or datetime.now()
        title = str(data.get("title", "")).strip()
        kind = data.get("kind", "lesson")
        if not title:
            raise BadRequest("title is required")
        if kind not in ("lesson", "resource"):
            raise BadRequest("kind must be lesson or resource")
        url = str(data.get("url", "")).strip()
        if url and not url.startswith(("http://", "https://")):
            raise BadRequest("url must start with http:// or https://")
        track = data.get("track", "python")
        if track not in ("python", "software", "cs", "dsa", "security", "ai", "other"):
            raise BadRequest("unknown track")
        with self.lock, self.db:
            cur = self.db.execute("INSERT INTO custom_items (kind, title, url, track, description, created_at) VALUES (?,?,?,?,?,?)",
                                  (kind, title[:300], url[:2000], track, str(data.get("description", ""))[:20000], iso(now)))
            return dict(self.db.execute("SELECT * FROM custom_items WHERE id=?", (cur.lastrowid,)).fetchone())

    def custom_list(self):
        return [dict(r) for r in self.db.execute("SELECT * FROM custom_items ORDER BY id")]

    def custom_delete(self, cid):
        with self.lock, self.db:
            if not self.db.execute("SELECT 1 FROM custom_items WHERE id=?", (cid,)).fetchone():
                raise NotFound("no such item")
            self.db.execute("DELETE FROM custom_items WHERE id=?", (cid,))
            self.db.execute("DELETE FROM lesson_progress WHERE lesson_key=?", (f"c{cid}",))
            self.db.execute("UPDATE cards SET lesson_key=NULL WHERE lesson_key=?", (f"c{cid}",))
        return {"deleted": cid}

    # ------------------------------------------------------------------ roadmap
    def roadmap(self, now=None):
        with self.lock:
            lessons = {l["number"]: l for l in self.lessons_list() if l.get("number")}
            items = {r["item_id"]: dict(r) for r in self.db.execute("SELECT * FROM roadmap_items")}
            cards = self._card_rows()
            settings = self.settings()
        phases = json.loads(json.dumps(self.roadmap_data["phases"]))
        prev_complete = True
        for i, ph in enumerate(phases):
            parts = []
            for m in ph["modules"]:
                if m["lessons"]:
                    ls = [lessons[n] for n in m["lessons"] if n in lessons]
                    m["progress"] = sum(l["progress"]["progress"] for l in ls) / len(ls) if ls else 0
                    m["lessons_watched"] = sum(l["progress"]["watched"] for l in ls)
                    m["lessons_total"] = len(ls)
                    m["done"] = m["progress"] >= 0.999
                    m["auto"] = True
                else:
                    it = items.get(m["id"], {})
                    m["done"] = bool(it.get("done"))
                    m["note"] = it.get("note", "")
                    m["progress"] = 1.0 if m["done"] else 0.0
                    m["auto"] = False
                parts.append(m["progress"])
            for ms in ph["milestones"]:
                if ms.get("auto"):
                    ms.update(self._auto_milestone(ms, lessons, cards))
                else:
                    it = items.get(ms["id"], {})
                    ms["done"] = bool(it.get("done"))
                    ms["note"] = it.get("note", "")
                parts.append(1.0 if ms["done"] else 0.0)
            for pj in ph["projects"]:
                it = items.get(pj["id"], {})
                pj["done"] = bool(it.get("done"))
                pj["note"] = it.get("note", "")
                parts.append(1.0 if pj["done"] else 0.0)
            ph["progress"] = sum(parts) / len(parts) if parts else 0
            ph["milestones_done"] = all(ms["done"] for ms in ph["milestones"])
            ph["unlocked"] = i == 0 or prev_complete or ph["id"] in settings["unlocked_phases"]
            ph["unlocked_by_override"] = i > 0 and not prev_complete and ph["id"] in settings["unlocked_phases"]
            prev_complete = ph["milestones_done"]
        return {"phases": phases, "method": self.roadmap_data["method"], "ciu_url": self.roadmap_data["ciu_url"],
                "overall": sum(p["progress"] for p in phases) / len(phases)}

    def _auto_milestone(self, ms, lessons, cards):
        lo, hi = ms["lessons"]
        if ms["auto"] == "practice_ratio":
            pool = [l for n, l in lessons.items() if lo <= n <= hi and l["progress"]["exercises_total"]]
            passed = {r[0] for r in self.db.execute("SELECT exercise_id FROM exercise_progress WHERE passed=1")}
            ok = sum(1 for l in pool if {f"py{l['number']:03d}-e3", f"py{l['number']:03d}-e4"} <= passed)
            total_needed = sum(1 for n, v in self.videos.items() if lo <= n <= hi)
            ratio = ok / total_needed if total_needed else 0
            return {"done": ratio >= ms["threshold"], "value": ratio,
                    "detail": f"{ok} of {total_needed} lessons ({len(pool)} have exercises so far)"}
        if ms["auto"] == "retention_ratio":
            keys = {lkey(n) for n in range(lo, hi + 1)}
            studied = [c for c in cards if c["lesson_key"] in keys and c["state"] != 0]
            good = sum(1 for c in studied if c["stability"] >= RETAINED_DAYS)
            ratio = good / len(studied) if studied else 0
            enough = len(studied) >= 100
            return {"done": enough and ratio >= ms["threshold"], "value": ratio,
                    "detail": f"{good} of {len(studied)} studied cards at ≥{RETAINED_DAYS} days"
                              + ("" if enough else " (needs at least 100 studied cards)")}
        return {"done": False}

    def roadmap_item(self, item_id, data, now=None):
        now = now or datetime.now()
        valid = set()
        for ph in self.roadmap_data["phases"]:
            valid |= {m["id"] for m in ph["modules"] if not m["lessons"]}
            valid |= {ms["id"] for ms in ph["milestones"] if not ms.get("auto")}
            valid |= {p["id"] for p in ph["projects"]}
        if item_id not in valid:
            raise BadRequest(f"{item_id} is not a manually tracked roadmap item")
        with self.lock, self.db:
            cur = self.db.execute("SELECT * FROM roadmap_items WHERE item_id=?", (item_id,)).fetchone()
            done = int(bool(data.get("done", cur["done"] if cur else 0)))
            note = str(data.get("note", cur["note"] if cur else ""))[:5000]
            done_at = iso(now) if done and not (cur and cur["done"]) else (cur["done_at"] if cur and done else None)
            self.db.execute("INSERT OR REPLACE INTO roadmap_items VALUES (?,?,?,?)", (item_id, done, done_at, note))
            if done and not (cur and cur["done"]):
                self.log("roadmap", item_id, now=now)
        return {"item_id": item_id, "done": bool(done), "done_at": done_at, "note": note}

    # ------------------------------------------------------------------ dashboard
    def streaks(self, now=None):
        now = now or datetime.now()
        days = {r["day"] for r in self.db.execute(
            f"SELECT DISTINCT day FROM activity WHERE kind IN ({','.join('?' * len(STREAK_KINDS))})", STREAK_KINDS)}
        today = now.date()
        start = today if today.isoformat() in days else today - timedelta(days=1)
        cur = 0
        d = start
        while d.isoformat() in days:
            cur += 1
            d -= timedelta(days=1)
        longest, run, prev = 0, 0, None
        for ds in sorted(days):
            dd = date.fromisoformat(ds)
            run = run + 1 if prev and (dd - prev).days == 1 else 1
            longest = max(longest, run)
            prev = dd
        return {"current": cur, "longest": longest, "active_today": today.isoformat() in days}

    def _count(self, kind, day_from, day_to=None):
        day_to = day_to or day_from
        return self.db.execute("SELECT COUNT(*) FROM activity WHERE kind=? AND day BETWEEN ? AND ?",
                               (kind, day_from, day_to)).fetchone()[0]

    def dashboard(self, now=None):
        now = now or datetime.now()
        s = self.settings()
        lessons = self.lessons_list()
        playlist = [l for l in lessons if l["kind"] == "playlist"]
        rm = self.roadmap(now)
        stats = self.cards_stats(now)
        q = self.review_queue(now, limit=0)
        with self.lock:
            today = now.date().isoformat()
            week = []
            for i in range(6, -1, -1):
                d = (now.date() - timedelta(days=i)).isoformat()
                week.append({"day": d, "videos": self._count("watch", d), "exercises": self._count("exercise_pass", d),
                             "reviews": self._count("review", d),
                             "journal": self._count("journal", d)})
            week_from = (now.date() - timedelta(days=6)).isoformat()
            ex_total = len(self.exercise_index)
            ex_passed = self.db.execute("SELECT COUNT(*) FROM exercise_progress WHERE passed=1").fetchone()[0]
            ex_clean = self.db.execute("SELECT COUNT(*) FROM exercise_progress WHERE passed_clean=1").fetchone()[0]
            streak = self.streaks(now)
        next_lesson = next((l for l in playlist if not l["progress"]["watched"]), None)
        revise = [{"key": l["key"], "number": l["number"], "title": l["title"]} for l in lessons
                  if l["progress"]["status"] == "needs_revision"]
        levels = {"watched": sum(l["progress"]["watched"] for l in playlist),
                  "practised": sum(l["progress"]["practised"] for l in playlist),
                  "retained": sum(l["progress"]["retained"] for l in playlist),
                  "mastered": sum(l["progress"]["mastered"] for l in playlist)}
        return {
            "today": {"day": today, "videos": self._count("watch", today), "goal": int(s["daily_video_goal"]),
                      "exercises": self._count("exercise_pass", today), "reviews": self._count("review", today),
                      "journal_written": self._count("journal", today) > 0},
            "week": week,
            "week_totals": {"videos": self._count("watch", week_from, today),
                            "exercises": self._count("exercise_pass", week_from, today),
                            "reviews": self._count("review", week_from, today)},
            "streak": streak,
            "totals": {"videos": len(playlist), "watched": levels["watched"],
                       "lessons_completed": sum(l["progress"]["status"] == "completed" for l in lessons),
                       "content_ready": sum(l["content_status"] == "complete" for l in playlist),
                       "exercises_total": ex_total, "exercises_passed": ex_passed, "exercises_clean": ex_clean,
                       "cards_total": stats["total"], "cards_unlocked": stats["unlocked"], "cards_due": stats["due"],
                       "cards_new_today": q["counts"]["new"], "cards_mastered": stats["mastered"],
                       "retention_30d": stats["retention_30d"]},
            "levels": levels,
            "phases": [{"id": p["id"], "number": p["number"], "title": p["title"], "progress": p["progress"],
                        "unlocked": p["unlocked"], "track": p["track"]} for p in rm["phases"]],
            "dsa": self._dsa_progress(rm),
            "overall": rm["overall"],
            "next_lesson": next_lesson and {"key": next_lesson["key"], "number": next_lesson["number"],
                                            "title": next_lesson["title"], "content_status": next_lesson["content_status"]},
            "needs_revision": revise,
            "review_queue": q["counts"],
        }

    @staticmethod
    def _dsa_progress(rm):
        mods = [m for p in rm["phases"] for m in p["modules"] if m.get("track") == "dsa"]
        return {"done": sum(m["done"] for m in mods), "total": len(mods),
                "progress": sum(m["progress"] for m in mods) / len(mods) if mods else 0}

    # ------------------------------------------------------------------ export / import
    def export_all(self, now=None):
        now = now or datetime.now()
        with self.lock:
            return {"app": "pylearn", "version": 1, "exported_at": iso(now),
                    "tables": {t: [dict(r) for r in self.db.execute(f"SELECT * FROM {t}")] for t in TABLES}}

    def import_all(self, data):
        if not isinstance(data, dict) or data.get("app") != "pylearn" or not isinstance(data.get("tables"), dict):
            raise BadRequest("not a PyLearn export file")
        with self.lock:
            cols = {t: [r[1] for r in self.db.execute(f"PRAGMA table_info({t})")] for t in TABLES}
            try:
                self.db.execute("BEGIN")
                for t in TABLES:
                    rows = data["tables"].get(t, [])
                    self.db.execute(f"DELETE FROM {t}")
                    for r in rows:
                        keys = [k for k in r if k in cols[t]]
                        self.db.execute(f"INSERT INTO {t} ({','.join(keys)}) VALUES ({','.join('?' * len(keys))})",
                                        [r[k] for k in keys])
                self.db.execute("COMMIT")
            except Exception as e:
                self.db.execute("ROLLBACK")
                raise BadRequest(f"import failed, nothing changed: {e}")
        self.sync_cards()
        return {"imported": {t: len(data["tables"].get(t, [])) for t in TABLES}}

    def cards_csv(self):
        buf = io.StringIO()
        w = csv.writer(buf)
        w.writerow(["id", "lesson", "kind", "front", "back", "code", "source", "state", "due", "stability_days",
                    "difficulty", "reps", "lapses", "suspended"])
        for c in self.cards_list():
            w.writerow([c["id"], c["lesson_key"] or "", c["kind"], c["front"], c["back"], c["code"] or "", c["source"],
                        c["state"], c["due"] or "", c["stability"], c["difficulty"], c["reps"], c["lapses"],
                        int(c["suspended"])])
        return buf.getvalue()
