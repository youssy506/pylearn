"""Fast content check: every exercise solution must pass its tests; starters must not."""
import importlib, os, pathlib, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "content" / "src"), str(ROOT / "app" / "py")]
import dsl, checker
for f in sorted((ROOT / "content" / "src").glob("python_*.py")):
    importlib.import_module(f.stem)
# File-handling exercises create files: run them in a throwaway folder.
os.chdir(tempfile.mkdtemp(prefix="quickcheck_"))
bad = 0
for n, L in sorted(dsl.LESSONS.items()):
    for i, ex in enumerate(L["exercises"]):
        res = checker.run_tests(ex["solution"], ex["tests"])
        for r in res:
            if not r["passed"]:
                bad += 1
                print(f"L{n} ex{i+1} {ex['title']}: SOLUTION FAILS {r['name']}: {r['message']}\n   stdout={r['stdout']!r}")
        sres = checker.run_tests(ex["starter"], ex["tests"])
        if all(r["passed"] for r in sres):
            bad += 1
            print(f"L{n} ex{i+1} {ex['title']}: starter already passes all tests")
    for g in L["guided"]:
        ns, out, err = checker.run_program(g["solution"], g["stdin"])
        if err: bad += 1; print(f"L{n} guided solution error: {err}")
    for x in L["examples"]:
        if x.get("desktop"):
            compile(x["code"], f"L{n} {x['title']}", "exec")   # desktop-only: syntax check, don't run
            continue
        ns, out, err = checker.run_program(x["code"], x["stdin"])
        if err: bad += 1; print(f"L{n} example '{x['title']}' error: {err}")
print(f"{len(dsl.LESSONS)} lessons checked, {bad} problems")

# Verify "predict the output" items: the real output must appear in the stated answer.
def norm(t):
    return " ".join(t.split())
mism = 0
for n, L in sorted(dsl.LESSONS.items()):
    items = [("card", c) for c in L["cards"]] + [("check", q) for q in L["check"]]
    for kind, it in items:
        if it.get("kind") != "predict" or not it.get("code") or "input(" in it["code"]:
            continue
        ns, out, err = checker.run_program(it["code"], [])
        ans = it.get("back") or it.get("answer")
        got = norm(out) if not err else f"ERROR {err}"
        if got and got not in norm(ans):
            mism += 1
            print(f"L{n} {kind} predict mismatch:\n  code={it['code']!r}\n  real={got!r}\n  answer={ans!r}")
print(f"predict mismatches: {mism}")
