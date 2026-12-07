"""Build all generated content from the sources in content/.

    python tools/build.py            # manifest, lesson JSON, roadmap, notebooks + content checks
    python tools/build.py --quick    # skip the (slower) exercise re-verification

Outputs
  content/MANIFEST.md                 human-readable manifest of every playlist video
  app/content/manifest.json           the same, for the app
  app/content/lessons/NNN.json        one file per authored lesson
  app/content/roadmap.json            phases, modules, milestones, method
  notebooks/python/NNN_slug.ipynb     one notebook per authored lesson
  notebooks/python/{checker,pylearn_check,qtsim}.py

Notebook execution is validated separately by tools/validate_notebooks.py.
"""
import datetime
import importlib
import json
import os
import pathlib
import re
import shutil
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "content" / "src"), str(ROOT / "app" / "py")]

import dsl  # noqa: E402
import checker  # noqa: E402
import roadmap  # noqa: E402

PLAYLIST_URL = "https://www.youtube.com/playlist?list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT"
OUT = ROOT / "app" / "content"
NB_DIR = ROOT / "notebooks" / "python"
LEVEL_NAMES = {"beginner": "Beginner", "intermediate": "Intermediate", "problem": "Problem-solving", "challenge": "Challenge"}


# ----------------------------------------------------------------------------- sources
def load_videos():
    videos = []
    for line in (ROOT / "content" / "playlist_raw.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        num, vid, dur, title = line.split("|", 3)
        videos.append({"number": int(num), "id": vid, "duration": int(dur), "title": title.strip(),
                       "url": f"https://www.youtube.com/watch?v={vid}&list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT"})
    nums = [v["number"] for v in videos]
    assert nums == list(range(1, len(videos) + 1)), "playlist numbering has gaps or duplicates"
    assert len({v["id"] for v in videos}) == len(videos), "duplicate video ids in playlist"
    return videos


def slugify(title):
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    s = re.sub(r"-?(in-)?\d+-(minutes?|mins?|hours?)$", "", s)  # drop "in 10 minutes"
    s = re.sub(r"^learn-(python-)?", "", s)
    return s[:48].strip("-") or "lesson"


def transcript_path(v):
    return ROOT / "content" / "transcripts" / f"{v['number']:03d}_{v['id']}.txt"


def load_lessons():
    for f in sorted((ROOT / "content" / "src").glob("python_*.py")):
        importlib.import_module(f.stem)
    return dsl.LESSONS


def module_for(n):
    for ph in roadmap.PHASES:
        for m in ph["modules"]:
            if n in m["lessons"]:
                return ph["id"], m["id"], m["title"]
    return None, None, None


# ----------------------------------------------------------------------------- checks
def verify_lesson(n, L, deep=True):
    problems = []
    for key in ("summary", "objectives", "why", "concepts", "examples", "syntax", "mistakes", "guided", "check",
                "takeaways", "cards", "exercises"):
        if not L[key]:
            problems.append(f"L{n}: empty section {key}")
    levels = [e["level"] for e in L["exercises"]]
    if levels != ["beginner", "intermediate", "problem", "challenge"]:
        problems.append(f"L{n}: exercise levels are {levels}")
    for e in L["exercises"]:
        if len(e["hints"]) < 2:
            problems.append(f"L{n} {e['title']}: needs progressive hints")
        if not e["tests"]:
            problems.append(f"L{n} {e['title']}: no tests")
        if "'''" in json.dumps(e["tests"]):
            problems.append(f"L{n} {e['title']}: tests contain ''' (breaks notebook cell)")
        if deep:
            # File-handling exercises create files: run them in a throwaway folder.
            here = os.getcwd()
            os.chdir(tempfile.mkdtemp(prefix="pylearn_build_"))
            try:
                for r in checker.run_tests(e["solution"], e["tests"]):
                    if not r["passed"]:
                        problems.append(f"L{n} {e['title']}: solution fails {r['name']}: {r['message']}")
                if all(r["passed"] for r in checker.run_tests(e["starter"], e["tests"])):
                    problems.append(f"L{n} {e['title']}: starter already passes")
            finally:
                os.chdir(here)
    kinds = {c["kind"] for c in L["cards"]}
    if len(kinds) < 3:
        problems.append(f"L{n}: flashcards use only {kinds}")
    return problems


# ----------------------------------------------------------------------------- notebooks
def md(text, **meta):
    return {"cell_type": "markdown", "metadata": meta, "source": text.strip("\n")}


def code(text, tags=(), **pylearn):
    meta = {}
    if tags:
        meta["tags"] = list(tags)
    if pylearn:
        meta["pylearn"] = pylearn
    return {"cell_type": "code", "metadata": meta, "source": text.strip("\n"), "outputs": [], "execution_count": None}


def desktop_note(pkgs):
    return (f"*Desktop-only example: it needs `{pkgs}` and opens a window, uses the network or plays audio, so it "
            f"isn't run inside this notebook. Install with `pip install {pkgs}`, save the code as `main.py` "
            f"and run `python main.py` on your computer.*")


def fence(src, lang="python"):
    return f"```{lang}\n{src}\n```"


def details(summary, body):
    return f"<details>\n<summary>{summary}</summary>\n\n{body}\n\n</details>"


def indent_block(text):
    return "\n".join("    " + l if l else "" for l in text.split("\n"))


def lesson_notebook(v, L):
    n = v["number"]
    cells = []
    mins = f"{v['duration'] // 60}:{v['duration'] % 60:02d}"
    cells.append(md(f"""
# Lesson {n}: {v['title']}

**Video:** [{v['title']}]({v['url']}) ({mins}) · Bro Code Python playlist, video {n} of 93

**How to use this notebook**

1. Watch the video (or re-watch the parts you need).
2. Run each code cell with **Shift+Enter**. Change things and run again: experiments are how you learn.
3. For each exercise: edit the `%%writefile` cell, run it (this saves your code to `my_work/`), then run the **check** cell below it.
4. Try before you open a hint, and open hints one at a time. Solutions are hidden at the bottom of each exercise.
5. Finish with the reflection at the end. Explaining it in your own words is the real test.
"""))
    cells.append(code("""
# Setup: run this cell first.
import os
os.makedirs("my_work", exist_ok=True)
from pylearn_check import check_file
print("Ready. Your exercise files are saved in:", os.path.abspath("my_work"))
""", tags=["setup"], role="setup"))

    # 1. introduction
    obj = "\n".join(f"- {o}" for o in L["objectives"])
    cells.append(md(f"""
## 1. Introduction

**What the video covers:** {L['summary']}

**By the end you should be able to:**

{obj}

**Why it matters**

{L['why']}
"""))

    # 2. key concepts
    concepts = "\n".join(f"- **{c['term']}**: {c['text']}" for c in L["concepts"])
    syntax = "\n".join(f"| `{s['code'].replace('|', '&#124;')}` | {s['meaning'].replace('|', '&#124;')} |" for s in L["syntax"])
    terms = ""
    if L["terms"]:
        terms = "\n\n**Vocabulary:** " + ", ".join(f"*{t}*" for t in L["terms"])
    cells.append(md(f"""
## 2. Key concepts

{concepts}{terms}

### Syntax reference

| Syntax | Meaning |
|---|---|
{syntax}
"""))

    # 3. code examples
    cells.append(md("## 3. Code examples\n\nRun each one, then change something and predict the effect before re-running."))
    for i, x in enumerate(L["examples"]):
        note = ""
        if x["stdin"]:
            note = "\n\n*This example asks for input. Try typing:* " + ", ".join(f"`{s}`" for s in x["stdin"])
        if x.get("desktop"):
            cells.append(md(f"### Example {i + 1}: {x['title']}\n\n" + desktop_note(x["desktop"]) + "\n\n" + fence(x["code"])))
            cells.append(md(x["explain"]))
            continue
        cells.append(md(f"### Example {i + 1}: {x['title']}{note}"))
        meta = {"role": "example"}
        if x["stdin"]:
            meta["stdin"] = x["stdin"]
        cells.append(code(x["code"], **meta))
        cells.append(md(x["explain"]))

    mistakes = []
    for m in L["mistakes"]:
        block = f"\n\n{fence(m['code'])}" if m["code"] else ""
        mistakes.append(f"**{m['mistake']}**{block}\n\n*Fix:* {m['fix']}")
    cells.append(md("### Common mistakes\n\n" + "\n\n---\n\n".join(mistakes)))
    if L["accuracy"]:
        cells.append(md("### Notes beyond the video\n\n" + "\n".join(f"- {a}" for a in L["accuracy"])))

    # 4. guided practice
    cells.append(md("## 4. Guided practice\n\nReplace every `___` so the program works. The cell raises an error until you do."))
    for i, g in enumerate(L["guided"]):
        stdin_note = ""
        if g["stdin"]:
            stdin_note = "\n\n*When it asks for input, try:* " + ", ".join(f"`{s}`" for s in g["stdin"])
        cells.append(md(f"**Guided {i + 1}.** {g['prompt']}{stdin_note}\n\n" + details("Hint", g["hint"])))
        meta = {"role": "guided", "index": i}
        if g["stdin"]:
            meta["stdin"] = g["stdin"]
        cells.append(code(g["starter"], tags=["raises-exception"], **meta))
        cells.append(md(details("Show a solution (after you've tried)", fence(g["solution"]))))

    # 5. independent exercises
    cells.append(md("""
## 5. Independent exercises

Four levels: **Beginner → Intermediate → Problem-solving → Challenge**.
Write your code in the `%%writefile` cell, run it, then run the check cell.
To try your program yourself (with real input), run `%run my_work/<file>.py` in a new cell.
"""))
    for i, e in enumerate(L["exercises"]):
        eid = f"py{n:03d}-e{i + 1}"
        fname = f"my_work/l{n:03d}_e{i + 1}.py"
        hints = "\n\n".join(details(f"Hint {k + 1}", h) for k, h in enumerate(e["hints"]))
        cells.append(md(f"""
### Exercise {i + 1} · {LEVEL_NAMES[e['level']]}: {e['title']}

**Objective:** {e['objective']}

{e['prompt']}

**Example input:**

{indent_block(e['example_in'])}

**Example output:**

{indent_block(e['example_out'])}

{hints}
"""))
        cells.append(code(f"%%writefile {fname}\n{e['starter']}", role="exercise", exercise=eid, file=fname))
        tests_json = json.dumps(e["tests"], ensure_ascii=False)
        cells.append(code(f"# Run me after saving your code above\ncheck_file({fname!r}, r'''{tests_json}''')",
                          role="check", exercise=eid, n_tests=len(e["tests"])))
        cells.append(md(details("Show solution and explanation (try first!)",
                                fence(e["solution"]) + "\n\n" + e["explain"])))

    # 6. knowledge check
    cells.append(md("## 6. Knowledge check\n\nAnswer in your head (or on paper) **before** opening each answer."))
    for i, q in enumerate(L["check"]):
        block = f"\n\n{fence(q['code'])}" if q["code"] else ""
        cells.append(md(f"**Q{i + 1} ({q['kind']}).** {q['question']}{block}\n\n" + details("Answer", q["answer"])))
        if q["kind"] == "predict" and q["code"] and "input(" not in q["code"]:
            cells.append(code("# Run to check your prediction\n" + q["code"], role="predict"))

    # 7. summary
    cells.append(md("## 7. Summary\n\n" + "\n".join(f"- {t}" for t in L["takeaways"]) +
                    f"\n\nThis lesson's {len(L['cards'])} flashcards are in the app's **Review** deck; spaced repetition will bring them back right before you'd forget them."))

    # 8. reflection
    cells.append(md("""
## 8. Reflection (Feynman technique)

Double-click this cell to edit it. Answer in plain words, as if teaching a friend who has never coded:

1. **Explain the main idea of this lesson in 2–3 sentences.**
   *…*
2. **What confused you, or what would you get wrong without the notes?**
   *…*
3. **Where could you use this in a program of your own?**
   *…*

If you can't explain it simply, mark the lesson *Needs revision* in the app and revisit it tomorrow.
""", pylearn={"role": "reflection"}))

    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "pygments_lexer": "ipython3"},
            "pylearn": {"lesson": n, "video_id": v["id"]},
        },
        "nbformat": 4, "nbformat_minor": 5,
    }


def finalize_notebook(nb):
    """Add cell ids and split sources into lines (nbformat on-disk style)."""
    for i, c in enumerate(nb["cells"]):
        c["id"] = f"c{i:03d}"
        lines = c["source"].split("\n")
        c["source"] = [l + "\n" for l in lines[:-1]] + [lines[-1]]
    return nb


# ----------------------------------------------------------------------------- main
def main(argv):
    deep = "--quick" not in argv
    videos = load_videos()
    lessons = load_lessons()
    problems = []
    for n, L in sorted(lessons.items()):
        assert 1 <= n <= len(videos), f"lesson {n} is not in the playlist"
        if not transcript_path(videos[n - 1]).exists():
            problems.append(f"L{n}: authored but no transcript on disk (content must come from the transcript)")
        problems += verify_lesson(n, L, deep=deep)
    if problems:
        print("\n".join(problems))
        raise SystemExit(f"{len(problems)} content problems; nothing written.")

    (OUT / "lessons").mkdir(parents=True, exist_ok=True)
    NB_DIR.mkdir(parents=True, exist_ok=True)
    for old in (OUT / "lessons").glob("*.json"):
        old.unlink()
    for old in NB_DIR.glob("*.ipynb"):
        old.unlink()
    shutil.copy(ROOT / "app" / "py" / "checker.py", NB_DIR / "checker.py")
    shutil.copy(ROOT / "app" / "py" / "pylearn_check.py", NB_DIR / "pylearn_check.py")
    shutil.copy(ROOT / "app" / "py" / "qtsim.py", NB_DIR / "qtsim.py")

    entries = []
    for v in videos:
        n = v["number"]
        has_t = transcript_path(v).exists()
        L = lessons.get(n)
        phase, module, module_title = module_for(n)
        slug = f"{n:03d}_{slugify(v['title'])}"
        e = dict(v, slug=slug, transcript=has_t, phase=phase, module=module, module_title=module_title,
                 status="complete" if L else ("transcript-only" if has_t else "pending"),
                 notebook=None, exercises=0, cards=0)
        if L:
            nb_rel = f"notebooks/python/{slug}.ipynb"
            e.update(notebook=nb_rel, exercises=len(L["exercises"]), cards=len(L["cards"]))
            data = dict(L, video=v, slug=slug, notebook=nb_rel, phase=phase, module=module, module_title=module_title)
            data["cards"] = [dict(c, id=f"py{n:03d}-c{i + 1}") for i, c in enumerate(L["cards"])]
            data["exercises"] = [dict(x, id=f"py{n:03d}-e{i + 1}") for i, x in enumerate(L["exercises"])]
            (OUT / "lessons" / f"{n:03d}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            nb = finalize_notebook(lesson_notebook(v, L))
            (ROOT / nb_rel).write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
        entries.append(e)

    counts = {
        "videos": len(videos),
        "transcripts": sum(e["transcript"] for e in entries),
        "complete": sum(e["status"] == "complete" for e in entries),
        "pending": sum(e["status"] != "complete" for e in entries),
        "exercises": sum(e["exercises"] for e in entries),
        "cards": sum(e["cards"] for e in entries),
    }
    manifest = {"generated": datetime.datetime.now().isoformat(timespec="seconds"), "playlist": PLAYLIST_URL,
                "counts": counts, "videos": entries}
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")

    phases = json.loads(json.dumps(roadmap.PHASES, default=list))
    titles = {v["number"]: v["title"] for v in videos}
    for ph in phases:
        for m in ph["modules"]:
            m["lesson_titles"] = {str(k): titles[k] for k in m["lessons"]}
    (OUT / "roadmap.json").write_text(json.dumps({"ciu_url": roadmap.CIU_URL, "method": roadmap.METHOD, "phases": phases},
                                                 ensure_ascii=False, indent=1), encoding="utf-8")

    rows = ["| # | Title | Video | Transcript | Content | Notebook | Ex. | Cards |", "|---|---|---|---|---|---|---|---|"]
    for e in entries:
        nb = f"[{pathlib.Path(e['notebook']).name}](../{e['notebook']})" if e["notebook"] else "—"
        rows.append(f"| {e['number']} | {e['title']} | [{e['id']}]({e['url']}) | {'yes' if e['transcript'] else '**missing**'} "
                    f"| {e['status']} | {nb} | {e['exercises']} | {e['cards']} |")
    (ROOT / "content" / "MANIFEST.md").write_text(
        f"# Content manifest\n\nPlaylist: {PLAYLIST_URL}\n\nGenerated {manifest['generated']} by `tools/build.py`.\n\n"
        f"**{counts['complete']} of {counts['videos']} lessons complete**, {counts['transcripts']} transcripts on disk, "
        f"{counts['exercises']} exercises, {counts['cards']} flashcards.\n\n"
        "Status: `complete` = lesson, exercises, cards and notebook authored from the transcript; "
        "`transcript-only` = transcript downloaded, lesson not yet written; "
        "`pending` = transcript could not be downloaded yet (no content is invented for these).\n\n"
        + "\n".join(rows) + "\n", encoding="utf-8")
    print(f"Built: {counts}")


if __name__ == "__main__":
    main(sys.argv[1:])
