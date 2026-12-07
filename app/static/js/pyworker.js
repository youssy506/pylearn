// Web Worker that runs learner code with Pyodide (CPython compiled to WebAssembly).
// The code is sandboxed by the browser: no access to your files, and the page
// terminates this worker if it runs too long.
importScripts("https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js");

const init = (async () => {
  const py = await loadPyodide();
  for (const name of ["checker.py", "qtsim.py"]) {   // qtsim: PyQt5 stand-in for GUI lessons
    const src = await (await fetch(`/py/${name}`)).text();
    py.FS.writeFile(`/home/pyodide/${name}`, src);
  }
  py.runPython("import sys\nsys.path.insert(0, '/home/pyodide')\nimport checker");
  return py;
})();

init.then(() => postMessage({ type: "ready" }), e => postMessage({ type: "init-error", error: String(e) }));

onmessage = async e => {
  const { id, mode, code, tests, stdin } = e.data;
  try {
    const py = await init;
    py.globals.set("__pl_code", code);
    py.globals.set("__pl_arg", JSON.stringify(mode === "run" ? stdin : tests));
    const out = py.runPython(mode === "run"
      ? "checker.run_json(__pl_code, __pl_arg)"
      : "checker.run_tests_json(__pl_code, __pl_arg)");
    postMessage({ type: "result", id, result: JSON.parse(out) });
  } catch (err) {
    postMessage({ type: "result", id, crash: String(err) });
  }
};
