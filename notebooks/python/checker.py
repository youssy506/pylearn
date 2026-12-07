"""PyLearn exercise checker.

One implementation used in three places:
  * the browser runner (Pyodide, inside a Web Worker)
  * the Jupyter notebooks (run as a subprocess so infinite loops can time out)
  * tools/build.py, which proves every exercise's solution passes its own tests

A test is a dict:
  stdin  : list[str]  -- answers fed to input(), one per call
  expect : list[str]  -- substrings that must appear in printed output, in order
  absent : list[str]  -- substrings that must NOT appear in printed output
  check  : str|None   -- expression evaluated after the program ran; must be truthy
  name   : str|None
  rand   : dict|None  -- pin random functions: {"randint": [42], "choice": ["rock"]}
                         returns those values in order (cycling); {"shuffle": "reverse"}

Notes:
  * input() prompts are NOT part of the checked output (only print() output is).
  * time.sleep() is skipped while testing so timers finish instantly.
  * In the browser (Pyodide) real threads can't be started, so threading.Thread.start() runs the
    thread's target right away instead (see _SyncThreads). On a normal Python install threads are real.
"""
import ast
import io
import json
import sys
import time
import traceback
from contextlib import redirect_stdout


class NeedMoreInput(Exception):
    pass


def _browser_threads():
    """Pyodide can't start OS threads. Swap in a Thread whose start() runs the target immediately,
    so threading lessons still work in the browser (finish order may differ from a real computer).
    Returns an undo function. Does nothing outside the browser unless forced (for tests)."""
    if sys.platform != "emscripten" and not _browser_threads.force:
        return lambda: None
    import threading
    real = threading.Thread
    if _browser_threads.cls is None or _browser_threads.cls.__bases__[0] is not real:
        class SyncThread(real):
            def start(self):
                if getattr(self, "_pl_started", False):
                    raise RuntimeError("threads can only be started once")
                self._pl_started = True
                self.run()

            def join(self, timeout=None):
                if not getattr(self, "_pl_started", False):
                    raise RuntimeError("cannot join thread before it is started")

            def is_alive(self):
                return False

        _browser_threads.cls = SyncThread   # reuse one class so isinstance() checks keep working
    SyncThread = _browser_threads.cls

    threading.Thread = SyncThread

    def undo():
        threading.Thread = real
    return undo


_browser_threads.force = False
_browser_threads.cls = None


def _pin_random(spec):
    """Temporarily replace functions of the random module. Returns an undo function."""
    import random
    saved = {}
    for name, values in (spec or {}).items():
        saved[name] = getattr(random, name)
        if name == "shuffle":
            def fake_shuffle(seq, *_a, _mode=values):
                if _mode == "reverse":
                    seq.reverse()
            setattr(random, name, fake_shuffle)
        else:
            state = {"i": 0, "values": list(values)}
            def fake(*_a, _s=state, **_k):
                v = _s["values"][_s["i"] % len(_s["values"])]
                _s["i"] += 1
                return v
            setattr(random, name, fake)

    def undo():
        for name, fn in saved.items():
            setattr(random, name, fn)
    return undo


def run_program(code, stdin_lines=(), echo_prompts=False, rand=None):
    """Execute `code` as a fresh program. Returns (namespace, stdout_text, error_text|None)."""
    feed = list(stdin_lines)
    out = io.StringIO()

    def fake_input(prompt=""):
        if echo_prompts:
            out.write(str(prompt))
        if not feed:
            raise NeedMoreInput(
                "Your program called input() more times than this test provides answers for.")
        value = feed.pop(0)
        if echo_prompts:
            out.write(value + "\n")
        return value

    ns = {"__name__": "__main__", "input": fake_input}
    real_sleep = time.sleep
    time.sleep = lambda *_a, **_k: None
    undo_random = _pin_random(rand)
    undo_threads = _browser_threads()
    err = None
    try:
        with redirect_stdout(out):
            exec(compile(code, "<your code>", "exec"), ns)
    except NeedMoreInput as e:
        err = str(e)
    except SystemExit:
        pass
    except BaseException:  # report the learner's error, trimmed to their own code
        etype, evalue, tb = sys.exc_info()
        frames = [f for f in traceback.extract_tb(tb) if f.filename == "<your code>"]
        where = f" (line {frames[-1].lineno})" if frames else ""
        err = f"{etype.__name__}{where}: {evalue}"
    finally:
        time.sleep = real_sleep
        undo_random()
        undo_threads()
    return ns, out.getvalue(), err


def _left_side(expr):
    """For `a == b` style checks, return source of `a` so we can show the actual value."""
    try:
        node = ast.parse(expr, mode="eval").body
        # Showing the left side only helps for value comparisons (== < is ...).
        # For `x in container` the left side is usually a literal, so it tells you nothing.
        if (isinstance(node, ast.Compare) and len(node.ops) == 1
                and not isinstance(node.ops[0], (ast.In, ast.NotIn))
                and not isinstance(node.left, ast.Constant)):
            return ast.unparse(node.left)
    except SyntaxError:
        pass
    return None


def raises(exc_type, func, *args, **kwargs):
    """Helper available inside `check` expressions: True if func(*args) raises exc_type."""
    try:
        func(*args, **kwargs)
    except exc_type:
        return True
    except BaseException:
        return False
    return False


def _imported_output(code):
    """Helper for `check` expressions: what the program prints when it is IMPORTED
    (run with __name__ != "__main__"). input() during import counts as an error."""
    out = io.StringIO()

    def no_input(prompt=""):
        raise NeedMoreInput("input() was called while importing")

    ns = {"__name__": "learner_module", "input": no_input}
    try:
        with redirect_stdout(out):
            exec(compile(code, "<your code>", "exec"), ns)
    except BaseException as e:  # noqa: BLE001
        out.write(f"<{type(e).__name__} while importing>")
    return out.getvalue()


def run_test(code, test, index=0):
    name = test.get("name") or f"Test {index + 1}"
    ns, out, err = run_program(code, test.get("stdin", []), rand=test.get("rand"))
    result = {"name": name, "passed": False, "stdout": out, "stdin": test.get("stdin", []), "message": ""}
    if err:
        result["message"] = err
        return result
    pos = 0
    for want in test.get("expect", []):
        found = out.find(want, pos)
        if found == -1:
            if want in out:
                result["message"] = f"Found {want!r} but not in the expected order."
            else:
                result["message"] = f"Expected your output to contain {want!r}."
            return result
        pos = found + len(want)
    for bad in test.get("absent", []):
        if bad in out:
            result["message"] = f"Your output should not contain {bad!r}."
            return result
    expr = test.get("check")
    if expr:
        ns.setdefault("raises", raises)
        ns.setdefault("imported_output", lambda: _imported_output(code))
        real_sleep = time.sleep
        time.sleep = lambda *_a, **_k: None
        undo_random = _pin_random(test.get("rand"))
        undo_threads = _browser_threads()
        try:
            with redirect_stdout(io.StringIO()):
                ok = eval(expr, ns)
        except BaseException as e:
            result["message"] = f"Check `{expr}` raised {type(e).__name__}: {e}"
            return result
        finally:
            time.sleep = real_sleep
            undo_random()
            undo_threads()
        if not ok:
            msg = f"Check failed: `{expr}`"
            left = _left_side(expr)
            if left:
                try:
                    with redirect_stdout(io.StringIO()):
                        actual = eval(left, ns)
                    msg += f" -- `{left}` gave {actual!r}"
                except BaseException:
                    pass
            result["message"] = msg
            return result
    result["passed"] = True
    result["message"] = "Passed"
    return result


def run_tests(code, tests):
    return [run_test(code, t, i) for i, t in enumerate(tests)]


def run_tests_json(code, tests_json):
    """Entry point for the browser (Pyodide) runner."""
    return json.dumps(run_tests(code, json.loads(tests_json)))


def run_json(code, stdin_json):
    """Entry point for the browser 'Run' button: echo prompts like a real console."""
    _, out, err = run_program(code, json.loads(stdin_json), echo_prompts=True)
    return json.dumps({"stdout": out, "error": err})


def _register_qtsim():
    # The CLI runs under `python -I`, so this folder isn't on sys.path (that keeps a student's file
    # named e.g. random.py from shadowing the standard library). Register only qtsim.py by path.
    import importlib.util
    import os
    qt_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qtsim.py")
    if "qtsim" in sys.modules or not os.path.exists(qt_path):
        return
    spec = importlib.util.spec_from_file_location("qtsim", qt_path)
    module = importlib.util.module_from_spec(spec)
    sys.modules["qtsim"] = module
    spec.loader.exec_module(module)


def main(argv):
    # CLI: python checker.py --file path.py --tests tests.json  -> prints JSON results
    #      python checker.py --file path.py --run stdin.json    -> prints {"stdout", "error"}
    _register_qtsim()
    path = argv[argv.index("--file") + 1]
    with open(path, encoding="utf-8") as f:
        code = f.read()
    if "--run" in argv:
        with open(argv[argv.index("--run") + 1], encoding="utf-8") as f:
            sys.stdout.write(run_json(code, f.read()))
        return
    tests_path = argv[argv.index("--tests") + 1]
    with open(tests_path, encoding="utf-8") as f:
        tests = json.load(f)
    sys.stdout.write(json.dumps(run_tests(code, tests)))


if __name__ == "__main__":
    main(sys.argv)
