"""Content integrity: every exercise is solvable and actually tests something,
predict-the-output answers match real output, and generated files are in sync."""
import importlib
import json
import os
import tempfile
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "content" / "src"), str(ROOT / "app" / "py")]
import dsl  # noqa: E402
import checker  # noqa: E402

for f in sorted((ROOT / "content" / "src").glob("python_*.py")):
    importlib.import_module(f.stem)
LESSONS = dsl.LESSONS


_OLD_CWD = os.getcwd()


def setUpModule():
    # File-handling exercises create files: keep them out of the project folder.
    os.chdir(tempfile.mkdtemp(prefix="content_test_"))


def tearDownModule():
    os.chdir(_OLD_CWD)


def norm(t):
    return " ".join(t.split())


class ContentTest(unittest.TestCase):
    def test_every_lesson_has_all_sections(self):
        for n, L in LESSONS.items():
            with self.subTest(lesson=n):
                self.assertEqual([e["level"] for e in L["exercises"]], ["beginner", "intermediate", "problem", "challenge"])
                self.assertGreaterEqual(len(L["cards"]), 4)
                self.assertGreaterEqual(len({c["kind"] for c in L["cards"]}), 3)
                for k in ("summary", "objectives", "concepts", "examples", "syntax", "mistakes", "guided", "check", "takeaways"):
                    self.assertTrue(L[k], k)

    def test_lessons_only_exist_where_transcripts_exist(self):
        rows = [l.split("|") for l in (ROOT / "content" / "playlist_raw.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
        for n in LESSONS:
            num, vid = rows[n - 1][0], rows[n - 1][1]
            self.assertTrue((ROOT / "content" / "transcripts" / f"{int(num):03d}_{vid}.txt").exists(), n)

    def test_solutions_pass_and_starters_fail(self):
        for n, L in LESSONS.items():
            for e in L["exercises"]:
                with self.subTest(lesson=n, exercise=e["title"]):
                    res = checker.run_tests(e["solution"], e["tests"])
                    self.assertTrue(all(r["passed"] for r in res), [r["message"] for r in res if not r["passed"]])
                    self.assertFalse(all(r["passed"] for r in checker.run_tests(e["starter"], e["tests"])))
                    self.assertGreaterEqual(len(e["hints"]), 2)

    def test_examples_and_guided_solutions_run(self):
        for n, L in LESSONS.items():
            for x in L["examples"]:
                if x.get("desktop"):
                    compile(x["code"], f"L{n} {x['title']}", "exec")   # desktop-only: syntax check
                    continue
                _, _, err = checker.run_program(x["code"], x["stdin"])
                self.assertIsNone(err, f"L{n} example {x['title']}: {err}")
            for g in L["guided"]:
                _, _, err = checker.run_program(g["solution"], g["stdin"])
                self.assertIsNone(err, f"L{n} guided: {err}")

    def test_predict_answers_match_real_output(self):
        for n, L in LESSONS.items():
            for it in L["cards"] + L["check"]:
                if it.get("kind") != "predict" or not it.get("code") or "input(" in it["code"]:
                    continue
                _, out, err = checker.run_program(it["code"], [])
                with self.subTest(lesson=n, item=(it.get("front") or it.get("question"))[:40]):
                    if not err and out.strip():
                        self.assertIn(norm(out), norm(it.get("back") or it.get("answer")))

    def test_generated_files_in_sync(self):
        manifest = json.loads((ROOT / "app" / "content" / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["counts"]["complete"], len(LESSONS), "run python tools/build.py")
        for n, L in LESSONS.items():
            built = json.loads((ROOT / "app" / "content" / "lessons" / f"{n:03d}.json").read_text(encoding="utf-8"))
            self.assertEqual([c["front"] for c in built["cards"]], [c["front"] for c in L["cards"]], f"lesson {n}: run tools/build.py")
            nb = ROOT / built["notebook"]
            self.assertTrue(nb.exists())
            cells = json.loads(nb.read_text(encoding="utf-8"))["cells"]
            self.assertGreaterEqual(sum(c["cell_type"] == "code" for c in cells), 8)

    def test_checker_features(self):
        r = checker.run_tests("import random\nprint(random.randint(1, 6))", [{"rand": {"randint": [4]}, "expect": ["4"]}])
        self.assertTrue(r[0]["passed"])
        r = checker.run_tests("x = input()\ny = input()", [{"stdin": ["1"]}])
        self.assertFalse(r[0]["passed"])
        self.assertIn("more times", r[0]["message"])
        r = checker.run_tests("total = 3", [{"check": "total == 4"}])
        self.assertIn("gave 3", r[0]["message"])
        r = checker.run_tests("def f(x):\n    raise ValueError", [{"check": "raises(ValueError, f, 1)"}])
        self.assertTrue(r[0]["passed"])


if __name__ == "__main__":
    unittest.main()
