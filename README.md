# PyLearn: a personal Python → CS → Security → AI learning platform

A local web app plus Jupyter notebooks built around the
[Bro Code Python playlist](https://www.youtube.com/playlist?list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT)
(93 videos), with a five-phase roadmap that continues into CS fundamentals, interview DSA,
cybersecurity and AI/LLMs. The study method is adapted from
[Coding Interview University](https://github.com/jwasham/coding-interview-university).

## Content status (read this first)

| | |
|---|---|
| Playlist videos in the library | **93 / 93** (title, link, duration, module) |
| Lessons with full content written from the real transcript | **93 / 93** (basics, functions, projects, OOP, lambda/sorting/zip, recursion, exceptions, files, dates & times, iterators, generators, data classes, threading, APIs with requests, PyQt5 GUIs, and the weather app, QR code and music player projects) |
| Exercises (4 levels per lesson, auto-tested) | 372 |
| Flashcards | 542 |
| Jupyter notebooks (validated by executing them) | 93 |

All 93 transcripts are in `content/transcripts/`. To fetch captions again later, run
`python tools/fetch_transcripts.py` (needs `pip install youtube-transcript-api`); it skips the ones
you already have. After editing a lesson in `content/src/`, run `python tools/quickcheck.py`, then
`python tools/build.py`.

### Desktop-only code (lessons 79–93)

Some videos build programs that can't run inside a browser or a test: PyQt5 windows, network
requests, and audio with pygame. In those lessons:

* The video's full program is shown as a **🖥 Desktop-only example**, with a Copy button, the
  `pip install` line, and how to run it as `main.py`. It's syntax-checked at build time but not run.
* The exercises use **`qtsim`** (`app/py/qtsim.py`), a small stand-in with the same names as the
  PyQt5 widgets, signals, `QTimer` and `QTime` used in the videos, so clicks, timers and text
  boxes can be tested automatically. On your computer, swap `from qtsim import …` for the PyQt5
  imports given in each lesson. Requests, qrcode and pygame exercises use small fakes defined in
  the starter code instead.
* In the browser, Pyodide can't start OS threads, so `threading.Thread.start()` runs the target
  straight away there (lesson 78 explains this). Notebooks and the local engine use real threads.

[content/MANIFEST.md](content/MANIFEST.md) lists every video with its transcript, content and notebook status.

## Install & launch

Requirements: **Python 3.10+** (no other packages needed for the app) and a modern browser.

```powershell
python app/server.py
```

The server opens <http://127.0.0.1:8765/> in your browser. Your progress is stored in
`data/learning.db`. Options: `--port 9000`, `--data path/to/other.db`, `--no-browser`.
On Windows you can also double-click `start.bat`.

The first time you run code, the browser downloads Pyodide (about 10 MB, cached afterwards).
Offline, or if the CDN is blocked, switch **Settings → Code execution** to *Local Python*.

### Notebooks

```powershell
pip install jupyterlab
jupyter lab notebooks/python
```

(VS Code with the Jupyter extension works too.) Each notebook has these sections:
introduction, key concepts and syntax, runnable examples, common mistakes, guided practice,
four exercises with automatic checks, a knowledge check, a summary and a Feynman reflection.
Exercises use `%%writefile my_work/…` followed by a `check_file(...)` cell. Your code runs in a
separate Python process with a 10-second limit.

## Using it day to day

1. **Dashboard**: today's goal (10 videos, configurable), streak, exercises passed, cards due,
   per-phase progress, last-7-days chart, and what to do next.
2. **Lesson Library**: search and filter all 93 videos. Open a lesson to watch (embedded or on
   YouTube), read concepts, syntax and mistakes, run examples, do guided practice and the
   knowledge check, download the notebook, view the transcript, and set a status:
   *Not started / In progress / Completed / Needs revision*.
3. **Coding Practice**: each lesson has four levels (Beginner, Intermediate, Problem-solving,
   Challenge). Each exercise has an objective, example I/O, progressive hints, automatic tests and
   a solution with an explanation. The solution stays locked until you've tried: 3 attempts, or
   1 attempt plus all hints. A pass after viewing the solution is recorded as *assisted*.
   **Mixed practice** interleaves unsolved exercises from different lessons you've started.
4. **Review**: spaced-repetition flashcards. Rate Again/Hard/Good/Easy (keys 1–4, Space reveals);
   each button shows when you'd see the card again. Card types: concept, syntax,
   predict-the-output, debugging, explain-why, and apply. A lesson's cards join the queue once
   you mark it watched or start it, with a daily cap on new cards.
5. **Flashcards**: totals, due, mastered, 30-day retention, a 7-day forecast, frequently-wrong
   cards, review history, a card browser (suspend/reset), adding your own cards, and CSV export.
6. **Journal**: daily log with fields for learned, understood, struggled, questions, revisit and
   projects, plus history and a combined revisit list.
7. **Roadmap**: five phases with prerequisites, objectives, modules (with vetted resources),
   milestones (some measured automatically) and projects. Later phases unlock once the previous
   phase's milestones are done; you can preview them, or unlock early after a confirmation.
8. **Settings & Data**: daily goal, new cards per day, desired retention, theme, execution engine,
   full JSON backup/restore, CSV export, and your own lessons and resources.

### Watched ≠ practised ≠ mastered

Each lesson tracks four separate levels (the W P R M badges):

* **Watched**: you marked the video watched.
* **Practised**: all four exercises pass their automatic tests.
* **Retained**: at least 80% of the lesson's flashcards have FSRS stability ≥ 7 days.
* **Mastered**: practised *without* viewing solutions, retained, and you've written your own
  explanation (Feynman tab, ≥ 80 characters).

## Architecture & stack choices

```
app/
  server.py        stdlib http.server: static files + JSON API, localhost-only
  store.py         SQLite persistence and learning logic (progress, mastery, queue, stats, roadmap)
  fsrs.py          FSRS-4.5 scheduler (default weights)
  py/checker.py    the ONE exercise checker, used by the browser, notebooks and build
  static/          vanilla-JS single-page app (no build step), CodeMirror 5 from CDN
  content/         generated: manifest.json, lessons/NNN.json, roadmap.json
content/
  playlist_raw.txt the 93 videos (number|id|seconds|title)
  transcripts/     downloaded captions (source material)
  src/             lesson sources (Python DSL) + roadmap.py
notebooks/python/  generated notebooks + checker helpers
tools/             build.py, validate_notebooks.py, fetch_transcripts.py, quickcheck.py
tests/             unittest suite
```

* **Python standard library only** for the server (`http.server`, `sqlite3`). Nothing to install,
  nothing to break, and it runs anywhere Python does. SQLite in WAL mode keeps your data safe in
  one file that's easy to back up.
* **Vanilla JS, no build step.** Fewer moving parts for a personal tool. Hash routing, one ES
  module per page.
* **Code execution is isolated in the browser** by Pyodide (CPython in WebAssembly) inside a Web
  Worker. It can't touch your files, and a 10-second watchdog terminates and restarts the worker
  on infinite loops. The optional local engine runs code with `python -I` in a temporary
  directory, in a separate process with a timeout.
* **One checker everywhere.** The same `checker.py` grades exercises in the browser, in the
  notebooks and at build time. It feeds `input()`, checks ordered output, can evaluate
  expressions, pins `random` for games, and skips `time.sleep`. The build proves that every
  reference solution passes and every starter fails.
* **FSRS-4.5** instead of SM-2. It models memory stability and difficulty directly, which gives
  real "mastered" and "retention" numbers. Again/Hard/Good/Easy, learning steps, lapses →
  relearning, and Hard ≤ Good < Easy intervals.
* **Security.** The server listens on 127.0.0.1 only, rejects non-localhost `Host` headers (DNS
  rebinding), and requires an `X-PyLearn` header on every write (other websites can't send it
  without a CORS preflight, which is always refused). Static paths are confined to their folders.

## How Coding Interview University was adapted

Not copied. The methods were taken over:

* *The daily plan* (learn a topic, then implement it yourself) → four exercise levels per lesson;
  the top two have no walkthrough.
* *Use flashcards, but not trivia* → about 5 cards per lesson that test prediction, debugging,
  reasoning and application, scheduled by FSRS.
* *Answer a card correctly several times before you know it* → a card is "mastered" only at
  21+ days of stability.
* *Do problems while learning, and revisit them* → mixed practice plus the review queue.
* *Fundamentals first* → Big-O, data structures and algorithms come in Phase 3, as a separate
  **interview DSA track** next to general CS (architecture, OS, networking, databases,
  interpreters).

## Development

```powershell
python tools/build.py                    # regenerate manifest, lesson JSON, roadmap, notebooks (+ checks)
python -m unittest discover -s tests     # 48 tests: FSRS, persistence, API, content integrity
pip install nbformat nbclient ipykernel
python tools/validate_notebooks.py       # executes every notebook twice (as shipped / with solutions)
```

## Ethics note

Phase 4 (penetration testing, vulnerability analysis) is for systems you own or are explicitly
authorised to test: intentionally vulnerable labs and CTF/training platforms only.
