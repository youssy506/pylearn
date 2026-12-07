"""Notebook helper: test a file you wrote with %%writefile.

    from pylearn_check import check_file
    check_file("my_work/l001_e1.py", TESTS)

Your code runs in a separate Python process (so an infinite loop can't freeze
the notebook) with a time limit. Only print() output is checked; the text of
input() prompts is not.
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKER = os.path.join(HERE, "checker.py")


def _show(text, limit=600):
    text = text if len(text) <= limit else text[:limit] + " …(truncated)"
    return "\n".join("      | " + line for line in text.rstrip("\n").split("\n")) if text else "      | (nothing printed)"


def check_file(path, tests, timeout=10):
    if isinstance(tests, str):
        tests = json.loads(tests)
    if not os.path.exists(path):
        print(f"❌ {path} doesn't exist yet. Run the %%writefile cell above first.")
        return
    fd, tests_path = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(tests, f)
    try:
        proc = subprocess.run([sys.executable, "-I", CHECKER, "--file", path, "--tests", tests_path],
                              capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        print(f"⏱ Your program was still running after {timeout} s, so it was stopped.\n"
              "   Common causes: a while-loop whose condition never becomes False, or a loop\n"
              "   that keeps asking for input() after the test has run out of answers.")
        return
    finally:
        os.remove(tests_path)
    try:
        results = json.loads(proc.stdout)
    except json.JSONDecodeError:
        print("❌ The checker crashed:\n" + proc.stderr[-2000:])
        return
    passed = 0
    for r in results:
        if r["passed"]:
            passed += 1
            print(f"✅ {r['name']}")
        else:
            print(f"❌ {r['name']}: {r['message']}")
            if r.get("stdin"):
                print(f"      input given: {r['stdin']}")
            print("      your output:")
            print(_show(r.get("stdout", "")))
    if passed == len(results):
        print(f"\n✅ All {len(results)} tests passed — nice work!")
    else:
        print(f"\n{len(results) - passed} of {len(results)} tests failed. Read the first failure, change your code, "
              "re-run the %%writefile cell, then this one.")
