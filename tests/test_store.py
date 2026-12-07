"""Persistence and learning-logic tests against a temporary database."""
import pathlib
import shutil
import sys
import tempfile
import unittest
from datetime import datetime, timedelta

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "app"))
from store import Store, BadRequest, NotFound  # noqa: E402

CONTENT = ROOT / "app" / "content"
T0 = datetime(2026, 3, 2, 9, 0, 0)


class StoreTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.db = pathlib.Path(self.tmp) / "t.db"
        self.s = Store(self.db, CONTENT)

    def tearDown(self):
        self.s.db.close()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def reopen(self):
        self.s.db.close()
        self.s = Store(self.db, CONTENT)

    # ------------------------------------------------------------------ content & manifest
    def test_manifest_covers_whole_playlist_without_duplicates(self):
        nums = [v["number"] for v in self.s.manifest["videos"]]
        self.assertEqual(nums, list(range(1, 94)))
        self.assertEqual(len({v["id"] for v in self.s.manifest["videos"]}), 93)
        for v in self.s.manifest["videos"]:
            if v["status"] == "complete":
                self.assertTrue(v["transcript"], f"lesson {v['number']} marked complete without a transcript")
                self.assertTrue((ROOT / v["notebook"]).exists())

    def test_builtin_cards_synced_once(self):
        n = self.s.db.execute("SELECT COUNT(*) FROM cards").fetchone()[0]
        self.assertEqual(n, sum(len(L["cards"]) for L in self.s.lessons.values()))
        self.s.sync_cards()
        self.assertEqual(self.s.db.execute("SELECT COUNT(*) FROM cards").fetchone()[0], n)

    # ------------------------------------------------------------------ progress persistence
    def test_progress_persists_across_restart(self):
        self.s.set_progress("py003", {"watched": True, "explanation": "x" * 90, "notes": "hello"}, now=T0)
        self.s.exercise_attempt("py003-e1", {"passed": False, "code": "print(1)"}, now=T0)
        self.s.exercise_attempt("py003-e1", {"passed": True, "code": "print(2)"}, now=T0)
        self.s.journal_put("2026-03-02", {"learned": "casting"}, now=T0)
        self.reopen()
        st = self.s.lesson_state("py003")
        self.assertTrue(st["watched"])
        self.assertEqual(st["status"], "in_progress")
        self.assertEqual(st["notes"], "hello")
        self.assertTrue(st["explained"])
        ex = st["exercises"]["py003-e1"]
        self.assertEqual(ex["attempts"], 2)
        self.assertTrue(ex["passed"] and ex["passed_clean"])
        self.assertEqual(ex["last_code"], "print(2)")
        self.assertEqual(self.s.journal_get("2026-03-02")["learned"], "casting")

    def test_unwatching_removes_todays_watch_record(self):
        self.s.set_progress("py001", {"watched": True}, now=T0)
        self.assertEqual(self.s.dashboard(T0)["today"]["videos"], 1)
        self.s.set_progress("py001", {"watched": False}, now=T0)
        self.assertEqual(self.s.dashboard(T0)["today"]["videos"], 0)

    def test_bad_inputs_rejected(self):
        with self.assertRaises(BadRequest):
            self.s.set_progress("py001", {"status": "done"})
        with self.assertRaises(NotFound):
            self.s.set_progress("py999", {"watched": True})
        with self.assertRaises(NotFound):
            self.s.exercise_attempt("py001-e9", {"passed": True})
        with self.assertRaises(BadRequest):
            self.s.update_settings({"desired_retention": 2})
        with self.assertRaises(BadRequest):
            self.s.journal_put("2026-13-45", {})

    # ------------------------------------------------------------------ exercises & mastery
    def test_viewing_solution_makes_pass_assisted(self):
        self.s.exercise_event("py002-e4", {"type": "solution"}, now=T0)
        r = self.s.exercise_attempt("py002-e4", {"passed": True, "code": ""}, now=T0)
        self.assertTrue(r["passed"])
        self.assertFalse(r["passed_clean"])

    def test_hint_count_is_capped(self):
        r = self.s.exercise_event("py002-e1", {"type": "hint", "count": 99})
        n = len(self.s.exercise_index["py002-e1"][1]["hints"])
        self.assertEqual(r["hints_used"], n)

    def test_mastery_requires_practice_retention_and_explanation(self):
        key = "py005"
        self.s.set_progress(key, {"watched": True, "explanation": "Python math: operators, math module and rounding explained simply." * 2}, now=T0)
        for i in range(1, 5):
            self.s.exercise_attempt(f"py005-e{i}", {"passed": True, "code": ""}, now=T0)
        st = self.s.lesson_state(key)
        self.assertTrue(st["practised"])
        self.assertFalse(st["retained"])
        self.assertFalse(st["mastered"])
        self.s.db.execute("UPDATE cards SET stability=30, state=2 WHERE lesson_key=?", (key,))
        self.s.db.commit()
        st = self.s.lesson_state(key)
        self.assertTrue(st["retained"] and st["mastered"])
        self.assertEqual(st["level"], 4)

    # ------------------------------------------------------------------ flashcards & scheduling
    def test_cards_locked_until_lesson_started(self):
        self.assertEqual(self.s.review_queue(T0)["cards"], [])
        self.s.set_progress("py001", {"watched": True}, now=T0)
        q = self.s.review_queue(T0)
        self.assertEqual({c["lesson_key"] for c in q["cards"]}, {"py001"})

    def test_daily_new_card_limit(self):
        self.s.update_settings({"new_cards_per_day": 5})
        for n in range(1, 6):
            self.s.set_progress(f"py{n:03d}", {"watched": True}, now=T0)
        q = self.s.review_queue(T0)
        self.assertEqual(q["counts"]["new"], 5)
        for c in q["cards"]:
            self.s.review(c["id"], 3, now=T0)
        q2 = self.s.review_queue(T0)
        self.assertEqual(q2["counts"]["new"], 0)        # limit reached for today
        self.assertEqual(q2["counts"]["new_left_today"], 0)
        q3 = self.s.review_queue(T0 + timedelta(days=1))
        self.assertEqual(q3["counts"]["new"], 5)         # fresh allowance tomorrow

    def test_review_schedules_and_records_history(self):
        self.s.set_progress("py001", {"watched": True}, now=T0)
        cid = self.s.review_queue(T0)["cards"][0]["id"]
        c = self.s.review(cid, 3, now=T0)
        self.assertEqual(c["state"], "learning")
        self.assertEqual(datetime.fromisoformat(c["due"]), T0 + timedelta(minutes=10))
        # not due yet -> not in queue; due later -> back in queue
        ids_now = [x["id"] for x in self.s.review_queue(T0 + timedelta(minutes=1))["cards"]]
        self.assertNotIn(cid, ids_now)
        ids_later = [x["id"] for x in self.s.review_queue(T0 + timedelta(minutes=11))["cards"]]
        self.assertEqual(ids_later[0], cid)  # learning cards come first
        c = self.s.review(cid, 3, now=T0 + timedelta(minutes=11))
        self.assertEqual(c["state"], "review")
        self.reopen()
        hist = self.s.db.execute("SELECT rating, state_before FROM reviews WHERE card_id=? ORDER BY id", (cid,)).fetchall()
        self.assertEqual([tuple(h) for h in hist], [(3, 0), (3, 1)])

    def test_stats_retention_and_frequently_wrong(self):
        self.s.set_progress("py001", {"watched": True}, now=T0)
        cid = self.s.review_queue(T0)["cards"][0]["id"]
        self.s.review(cid, 4, now=T0)                       # straight to review
        due = datetime.fromisoformat(self.s.cards_list(T0)[0]["due"]) if False else None
        row = self.s.db.execute("SELECT due FROM cards WHERE id=?", (cid,)).fetchone()
        t = datetime.fromisoformat(row["due"])
        self.s.review(cid, 1, now=t)                        # lapse
        self.s.review(cid, 1, now=t + timedelta(minutes=5))
        st = self.s.cards_stats(t + timedelta(minutes=6))
        self.assertEqual(st["retention_reviews_30d"], 1)
        self.assertEqual(st["retention_30d"], 0.0)
        self.assertEqual(st["frequently_wrong"][0]["card_id"], cid)
        self.assertEqual(st["ratings"]["1"], 2)

    def test_custom_cards_crud(self):
        c = self.s.add_card({"kind": "apply", "front": "Q", "back": "A", "code": "print(1)"}, now=T0)
        self.assertEqual(c["source"], "custom")
        self.assertIn(c["id"], [x["id"] for x in self.s.review_queue(T0)["cards"]])  # no lesson -> always active
        self.s.update_card(c["id"], {"front": "Q2", "suspended": True})
        got = [x for x in self.s.cards_list() if x["id"] == c["id"]][0]
        self.assertEqual(got["front"], "Q2")
        self.assertTrue(got["suspended"])
        self.assertNotIn(c["id"], [x["id"] for x in self.s.review_queue(T0)["cards"]])
        with self.assertRaises(BadRequest):
            self.s.update_card("py001-c1", {"front": "hack"})
        with self.assertRaises(BadRequest):
            self.s.delete_card("py001-c1")
        self.s.delete_card(c["id"])
        self.assertFalse([x for x in self.s.cards_list() if x["id"] == c["id"]])

    # ------------------------------------------------------------------ dashboard
    def test_streaks(self):
        for d in (0, 1, 2, 4, 5):
            self.s.journal_put((T0 + timedelta(days=d)).date().isoformat(), {"learned": "x"}, now=T0 + timedelta(days=d))
        st = self.s.streaks(T0 + timedelta(days=5))
        self.assertEqual(st["current"], 2)
        self.assertEqual(st["longest"], 3)
        st = self.s.streaks(T0 + timedelta(days=6))      # today not done yet: yesterday's streak still alive
        self.assertEqual(st["current"], 2)
        self.assertFalse(st["active_today"])
        self.assertEqual(self.s.streaks(T0 + timedelta(days=8))["current"], 0)

    def test_dashboard_counts(self):
        for n in range(1, 4):
            self.s.set_progress(f"py{n:03d}", {"watched": True}, now=T0)
        self.s.exercise_attempt("py001-e1", {"passed": True}, now=T0)
        self.s.set_progress("py002", {"status": "completed"}, now=T0)
        d = self.s.dashboard(T0)
        self.assertEqual(d["today"]["videos"], 3)
        self.assertEqual(d["today"]["goal"], 10)
        self.assertEqual(d["today"]["exercises"], 1)
        self.assertEqual(d["totals"]["watched"], 3)
        self.assertEqual(d["totals"]["lessons_completed"], 1)
        self.assertEqual(d["next_lesson"]["number"], 4)
        self.assertEqual(d["streak"]["current"], 1)
        self.assertEqual(len(d["week"]), 7)
        self.assertGreater(d["phases"][0]["progress"], 0)

    # ------------------------------------------------------------------ roadmap
    def test_roadmap_unlocking(self):
        rm = self.s.roadmap(T0)
        self.assertTrue(rm["phases"][0]["unlocked"])
        self.assertFalse(rm["phases"][1]["unlocked"])
        self.s.update_settings({"unlocked_phases": ["p2"]})
        rm = self.s.roadmap(T0)
        self.assertTrue(rm["phases"][1]["unlocked"] and rm["phases"][1]["unlocked_by_override"])
        self.assertFalse(rm["phases"][2]["unlocked"])

    def test_roadmap_manual_items(self):
        self.s.roadmap_item("p2m1", {"done": True}, now=T0)
        m = [m for m in self.s.roadmap(T0)["phases"][1]["modules"] if m["id"] == "p2m1"][0]
        self.assertTrue(m["done"])
        with self.assertRaises(BadRequest):
            self.s.roadmap_item("p1m1", {"done": True})  # playlist modules are automatic
        with self.assertRaises(BadRequest):
            self.s.roadmap_item("p1-practice", {"done": True})  # auto milestone

    # ------------------------------------------------------------------ custom lessons, export/import
    def test_custom_lesson_lifecycle(self):
        item = self.s.custom_add({"title": "Big-O notes", "url": "https://example.com", "track": "dsa"}, now=T0)
        key = f"c{item['id']}"
        self.s.set_progress(key, {"watched": True, "notes": "n"}, now=T0)
        self.assertIn(key, [l["key"] for l in self.s.lessons_list()])
        with self.assertRaises(BadRequest):
            self.s.custom_add({"title": "x", "url": "javascript:alert(1)"})
        self.s.custom_delete(item["id"])
        self.assertNotIn(key, [l["key"] for l in self.s.lessons_list()])

    def test_export_import_roundtrip(self):
        self.s.set_progress("py001", {"watched": True, "notes": "keep me"}, now=T0)
        cid = self.s.review_queue(T0)["cards"][0]["id"]
        self.s.review(cid, 3, now=T0)
        self.s.journal_put("2026-03-02", {"learned": "abc"}, now=T0)
        dump = self.s.export_all(T0)
        # wipe by importing an empty backup, then restore
        empty = {"app": "pylearn", "version": 1, "tables": {}}
        self.s.import_all(empty)
        self.assertEqual(self.s.lesson_state("py001")["notes"], "")
        self.s.import_all(dump)
        self.assertEqual(self.s.lesson_state("py001")["notes"], "keep me")
        self.assertEqual(self.s.journal_get("2026-03-02")["learned"], "abc")
        self.assertEqual(self.s.db.execute("SELECT COUNT(*) FROM reviews").fetchone()[0], 1)
        with self.assertRaises(BadRequest):
            self.s.import_all({"hello": 1})

    def test_cards_csv(self):
        text = self.s.cards_csv()
        self.assertTrue(text.startswith("id,lesson,kind,front,back"))
        self.assertEqual(text.count("\npy001-c1,"), 1)


if __name__ == "__main__":
    unittest.main()
