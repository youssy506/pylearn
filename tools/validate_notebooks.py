"""Execute every lesson notebook twice and check the results.

  1. As shipped (what you see when you open it): every cell must run without error,
     except guided-practice cells (they contain ___ blanks on purpose). Check cells
     must run and report failures (the starter code shouldn't pass).
  2. With the solutions substituted in: every cell must run without error and every
     check cell must print "All N tests passed".

Cells that call input() get their sample answers from the cell metadata, because a
headless kernel can't type.

Needs: pip install nbformat nbclient ipykernel
Usage: python tools/validate_notebooks.py [lesson numbers...]
"""
import concurrent.futures as cf
import copy
import json
import pathlib
import shutil
import sys
import tempfile

import nbformat

ROOT = pathlib.Path(__file__).resolve().parents[1]
NB_DIR = ROOT / "notebooks" / "python"


def src(cell):
    s = cell["source"]
    return "".join(s) if isinstance(s, list) else s


def patch_input(source, answers):
    pre = (f"__pl_feed = iter({answers!r})\n"
           "def input(prompt=''):\n"
           "    v = next(__pl_feed)\n"
           "    print(str(prompt) + v)\n"
           "    return v\n")
    return pre + source + "\ndel input\n"


def prepare(nb, lesson, solutions):
    nb = copy.deepcopy(nb)
    ex = {e["id"]: e for e in lesson["exercises"]}
    for cell in nb.cells:
        pl = cell.get("metadata", {}).get("pylearn", {})
        role = pl.get("role")
        if cell.cell_type != "code":
            continue
        if solutions and role == "guided":
            cell.source = lesson["guided"][pl["index"]]["solution"]
        if solutions and role == "exercise":
            cell.source = f"%%writefile {pl['file']}\n{ex[pl['exercise']]['solution']}"
        if pl.get("stdin"):
            cell.source = patch_input(cell.source, pl["stdin"])
    # Headless run: skip real waiting in countdown/timer examples.
    nb.cells.insert(0, nbformat.v4.new_code_cell("import time; time.sleep = lambda *a, **k: None"))
    return nb


def errors_in(cell):
    return [o for o in cell.get("outputs", []) if o.get("output_type") == "error"]


def text_of(cell):
    return "".join(o.get("text", "") for o in cell.get("outputs", []) if o.get("output_type") == "stream")


def validate(path):
    from nbclient import NotebookClient
    n = int(path.name[:3])
    lesson = json.loads((ROOT / "app" / "content" / "lessons" / f"{n:03d}.json").read_text(encoding="utf-8"))
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    problems = []
    n_code = sum(c.cell_type == "code" for c in nb.cells)
    if n_code < 8:
        problems.append(f"only {n_code} code cells")
    for solutions in (False, True):
        work = pathlib.Path(tempfile.mkdtemp(prefix="nbval_"))
        try:
            shutil.copy(NB_DIR / "checker.py", work)
            shutil.copy(NB_DIR / "pylearn_check.py", work)
            shutil.copy(NB_DIR / "qtsim.py", work)
            run = prepare(nb, lesson, solutions)
            try:
                NotebookClient(run, timeout=60, kernel_name="python3", allow_errors=True,
                               resources={"metadata": {"path": str(work)}}).execute()
            except Exception as e:  # timeouts, dead kernels
                problems.append(f"execution aborted: {type(e).__name__}: {str(e)[:300]}")
                continue
            label = "solutions" if solutions else "as-shipped"
            for i, cell in enumerate(run.cells):
                if cell.cell_type != "code":
                    continue
                role = cell.metadata.get("pylearn", {}).get("role")
                errs = errors_in(cell)
                if errs and not (role == "guided" and not solutions):
                    problems.append(f"[{label}] cell {i} ({role}) raised {errs[0]['ename']}: {errs[0]['evalue']}")
                if role == "check":
                    out = text_of(cell)
                    want = f"All {cell.metadata['pylearn']['n_tests']} tests passed"
                    if solutions and want not in out:
                        problems.append(f"[{label}] {cell.metadata['pylearn']['exercise']} check did not pass:\n{out}")
                    if not solutions and want in out:
                        problems.append(f"[{label}] {cell.metadata['pylearn']['exercise']} starter passes its check")
                    if not solutions and "tests failed" not in out and "doesn't exist" not in out:
                        problems.append(f"[{label}] {cell.metadata['pylearn']['exercise']} check gave no result:\n{out}")
                if role == "guided" and not solutions and not errs and "___" in src(cell):
                    pass  # a blank that happens to be valid syntax is fine
        finally:
            shutil.rmtree(work, ignore_errors=True)
    return path.name, n_code, problems


def main(argv):
    wanted = {int(a) for a in argv}
    paths = sorted(p for p in NB_DIR.glob("*.ipynb") if not wanted or int(p.name[:3]) in wanted)
    total = 0
    with cf.ProcessPoolExecutor(max_workers=4) as pool:
        for name, n_code, problems in pool.map(validate, paths):
            total += len(problems)
            print(f"{'OK  ' if not problems else 'FAIL'} {name} ({n_code} code cells)")
            for p in problems:
                print("     ", p.replace("\n", "\n      "))
    print(f"\n{len(paths)} notebooks validated, {total} problems")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
