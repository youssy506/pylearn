"""Tiny authoring DSL for lesson content.

Lesson source files (content/src/python_*.py) call `lesson(...)` with the helpers
below. tools/build.py imports them, validates everything, and writes JSON for the
app plus one Jupyter notebook per lesson.

Code strings are written in triple quotes and dedented automatically.
"""
import textwrap

LESSONS = {}


def _d(s):
    if s is None:
        return None
    return textwrap.dedent(s).strip("\n")


def C(term, text):
    """A concept: a term plus a beginner-friendly explanation."""
    return {"term": term, "text": _d(text)}


def X(title, code, explain, stdin=None, desktop=None):
    """A runnable code example. `stdin` = sample answers to any input() calls.

    desktop -- pip package(s) this example needs on a real computer (e.g. "PyQt5"). Such examples
               open windows / use the network or audio, so they are shown as code to copy and run
               locally, and are only syntax-checked (never executed) by the build and tests.
    """
    return {"title": title, "code": _d(code), "explain": _d(explain), "stdin": list(stdin or []),
            "desktop": desktop}


def S(code, meaning):
    """A syntax entry for the quick-reference table."""
    return {"code": code, "meaning": meaning}


def M(mistake, fix, code=None):
    """A common mistake: what goes wrong, how to fix it, optional buggy code."""
    return {"mistake": _d(mistake), "fix": _d(fix), "code": _d(code)}


def G(prompt, starter, solution, hint, stdin=None):
    """Guided practice: partially completed code with ___ blanks."""
    return {"prompt": _d(prompt), "starter": _d(starter), "solution": _d(solution), "hint": _d(hint),
            "stdin": list(stdin or [])}


def Q(kind, question, answer, code=None):
    """Knowledge-check question. kind: predict | concept | debug."""
    return {"kind": kind, "question": _d(question), "answer": _d(answer), "code": _d(code)}


def Card(kind, front, back, code=None):
    """Flashcard. kind: concept | syntax | predict | debug | explain | apply."""
    return {"kind": kind, "front": _d(front), "back": _d(back), "code": _d(code)}


def T(stdin=(), expect=(), check=None, name=None, absent=(), rand=None):
    """Exercise test.

    stdin  -- lines fed to input(), in order
    expect -- substrings that must appear in printed output, in this order
    absent -- substrings that must NOT appear in printed output
    check  -- Python expression evaluated after the program ran; must be truthy
    rand   -- pin the random module, e.g. {"randint": [42, 7], "choice": ["rock"]}
              (values are returned in order, cycling); {"shuffle": "reverse"} reverses
    """
    return {"stdin": [str(s) for s in stdin], "expect": [str(e) for e in expect],
            "absent": [str(a) for a in absent], "check": check, "name": name, "rand": rand}


def E(level, title, *, objective, prompt, example_in, example_out, starter, hints, tests, solution, explain):
    """Exercise. level: beginner | intermediate | problem | challenge."""
    assert level in ("beginner", "intermediate", "problem", "challenge"), level
    return {"level": level, "title": title, "objective": _d(objective), "prompt": _d(prompt),
            "example_in": _d(example_in), "example_out": _d(example_out), "starter": _d(starter),
            "hints": [_d(h) for h in hints], "tests": list(tests), "solution": _d(solution),
            "explain": _d(explain)}


def lesson(n, *, summary, objectives, why, concepts, examples, syntax, mistakes, guided,
           check, takeaways, cards, exercises, accuracy=(), terms=()):
    assert n not in LESSONS, f"lesson {n} defined twice"
    LESSONS[n] = {
        "number": n,
        "summary": _d(summary),
        "objectives": list(objectives),
        "why": _d(why),
        "terms": list(terms),
        "concepts": list(concepts),
        "examples": list(examples),
        "syntax": list(syntax),
        "mistakes": list(mistakes),
        "accuracy": [_d(a) for a in accuracy],
        "guided": list(guided),
        "check": list(check),
        "takeaways": list(takeaways),
        "cards": list(cards),
        "exercises": list(exercises),
    }
