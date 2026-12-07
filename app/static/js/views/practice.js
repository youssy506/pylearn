import { api, esc, md, codeBlock, toast, lessonContent, debounce, LEVEL_LABEL, runTests, runProgram, TIMEOUT_MSG, warmUp } from "../deps.js";
import { createEditor } from "../editor.js";

const LEVELS = ["beginner", "intermediate", "problem", "challenge"];

async function pickMixed(exclude) {
  const [{ exercises }, { lessons }] = await Promise.all([api("/api/exercises"), api("/api/lessons")]);
  const open = new Set(lessons.filter(l => l.progress.watched || l.progress.status !== "not_started").map(l => l.number));
  const pool = exercises.filter(x => open.has(x.lesson) && x.id !== exclude);
  const lastLesson = exclude ? +exclude.slice(2, 5) : null;
  const unsolved = pool.filter(x => !x.passed);
  // interleaving: prefer a different lesson than the one you just did
  let candidates = unsolved.filter(x => x.lesson !== lastLesson);
  if (!candidates.length) candidates = unsolved;
  if (!candidates.length) candidates = pool.filter(x => x.lesson !== lastLesson);  // everything solved: re-solve from memory
  if (!candidates.length) return null;
  return candidates[Math.floor(Math.random() * candidates.length)];
}

export async function practiceView(el, params) {
  if (params.get("mode") === "mixed") {
    const x = await pickMixed(params.get("after"));
    if (x) { location.replace(`#/practice/${x.id}?mixed=1`); return; }
    el.innerHTML = `<div class="card"><h2>Nothing to mix yet</h2><p>Mixed practice draws exercises from lessons you've watched or started.
      Mark a lesson watched first. <a href="#/library">Go to the library</a>.</p></div>`;
    return;
  }
  const { exercises } = await api("/api/exercises");
  const passed = exercises.filter(x => x.passed).length;
  el.innerHTML = `
  <div class="page-head"><div><h1>Coding Practice</h1><div class="muted">${passed} of ${exercises.length} exercises passed · four levels per lesson</div></div>
    <a class="btn primary" href="#/practice?mode=mixed">🔀 Mixed practice</a></div>
  <div class="notice info small"><b>Mixed practice</b> picks an unsolved exercise from a <i>different</i> lesson each time (interleaving), only from lessons you've watched or started.
    Once everything is solved it serves old exercises to re-solve from memory.</div>
  <div class="card row"><select id="lvl"><option value="">All levels</option>${LEVELS.map(l => `<option value="${l}">${LEVEL_LABEL[l]}</option>`).join("")}</select>
    <select id="st"><option value="">Any state</option><option value="todo">Not passed</option><option value="passed">Passed</option><option value="assisted">Passed with solution viewed</option></select></div>
  <div id="ex-list"></div>`;
  const draw = () => {
    const lvl = el.querySelector("#lvl").value, st = el.querySelector("#st").value;
    const rows = exercises.filter(x => (!lvl || x.level === lvl) && (!st || (st === "todo" ? !x.passed : st === "passed" ? x.passed : x.passed && !x.passed_clean)));
    const byLesson = new Map();
    rows.forEach(x => { if (!byLesson.has(x.lesson)) byLesson.set(x.lesson, []); byLesson.get(x.lesson).push(x); });
    el.querySelector("#ex-list").innerHTML = rows.length ? [...byLesson].map(([n, xs]) => `<div class="card" style="padding:.6rem .9rem">
      <div class="row spread"><a href="#/lesson/py${String(n).padStart(3, "0")}"><b>${n}. ${esc(xs[0].lesson_title)}</b></a></div>
      <div class="grid g4" style="margin-top:.4rem">${xs.map(x => `<a href="#/practice/${x.id}" class="btn" style="justify-content:space-between;white-space:normal;text-align:left">
        <span><span class="level-tag lvl-${x.level}">${LEVEL_LABEL[x.level]}</span><br><span class="small">${esc(x.title)}</span></span>
        <span>${x.passed ? (x.passed_clean ? "✅" : "☑️") : x.attempts ? "…" : ""}</span></a>`).join("")}</div></div>`).join("")
      : '<div class="empty">No exercises match.</div>';
  };
  el.querySelectorAll("select").forEach(s => s.oninput = draw);
  draw();
}

function renderResults(results) {
  const passed = results.filter(r => r.passed).length;
  return `<div class="${passed === results.length ? "notice good" : "notice"}"><b>${passed === results.length ? `All ${results.length} tests passed!` : `${passed} of ${results.length} tests passed`}</b></div>
  <ul class="clean results">${results.map(r => `<li class="${r.passed ? "pass" : "fail"}"><b>${r.passed ? "✓" : "✗"} ${esc(r.name)}</b>${r.passed ? "" : ` · ${esc(r.message)}`}
    ${!r.passed ? `${r.stdin && r.stdin.length ? `<div class="small">Input given: <code>${esc(r.stdin.join(" ⏎ "))}</code></div>` : ""}
    <div class="small">Your output:</div><pre>${esc(r.stdout || "(nothing printed)")}</pre>` : ""}</li>`).join("")}</ul>`;
}

export async function exerciseView(el, eid, params) {
  const n = +eid.slice(2, 5), idx = +eid.split("-e")[1] - 1;
  const [L, state] = await Promise.all([lessonContent(n), api(`/api/lesson/py${String(n).padStart(3, "0")}`)]);
  const x = L.exercises[idx];
  if (!x) throw new Error("Exercise not found");
  let s = state.exercises[eid];
  const mixed = params.get("mixed") === "1";
  const prevId = idx > 0 ? L.exercises[idx - 1].id : null, nextId = idx < 3 ? L.exercises[idx + 1].id : null;
  warmUp();

  el.innerHTML = `
  <div class="small muted"><a href="#/practice">Practice</a> › <a href="#/lesson/${L.slug ? "py" + String(n).padStart(3, "0") : ""}">${n}. ${esc(L.video.title)}</a>${mixed ? " · 🔀 mixed practice" : ""}</div>
  <div class="page-head" style="margin-top:.3rem"><div><span class="level-tag lvl-${x.level}">${LEVEL_LABEL[x.level]} · exercise ${idx + 1} of 4</span><h1>${esc(x.title)}</h1></div>
    <div class="row">${prevId && !mixed ? `<a class="btn small" href="#/practice/${prevId}">← Prev</a>` : ""}${nextId && !mixed ? `<a class="btn small" href="#/practice/${nextId}">Next →</a>` : ""}
    ${mixed ? `<a class="btn small" href="#/practice?mode=mixed&after=${eid}">Skip ↷</a>` : ""}</div></div>
  <div class="split">
    <div>
      <div class="card"><p><b>Objective:</b> ${md(x.objective).replace(/^<p>|<\/p>$/g, "")}</p>${md(x.prompt)}
        <div class="grid g2"><div><div class="small muted">Example input</div><pre>${esc(x.example_in)}</pre></div>
        <div><div class="small muted">Example output</div><pre>${esc(x.example_out)}</pre></div></div>
        <p class="small muted">${x.tests.length} automatic test${x.tests.length === 1 ? "" : "s"}. Only what you print() is checked; input() prompt text isn't.</p></div>
      <div class="card"><h3>Hints</h3><div id="hints"></div><button class="btn small" id="hint-btn"></button></div>
      <div class="card"><h3>Solution</h3><div id="sol"></div></div>
    </div>
    <div>
      <div class="card">
        <div id="ed"></div>
        <div class="row" style="margin-top:.6rem">
          <button class="btn good" id="check">✔ Check (run tests)</button>
          <button class="btn" id="run">▶ Run</button>
          <button class="btn ghost small" id="reset" title="Replace your code with the starter code">Reset</button>
          <span class="small muted" id="saved"></span>
        </div>
        <label class="field">Input for Run <span class="muted">(one line per input() call)</span></label>
        <textarea id="stdin" rows="2" style="min-height:2.4rem" placeholder="e.g.&#10;Alice&#10;25"></textarea>
        <div class="output" id="out" hidden></div>
        <div id="results" style="margin-top:.6rem"></div>
      </div>
    </div>
  </div>`;

  const $ = q => el.querySelector(q);
  const ed = createEditor($("#ed"), s.last_code ?? x.starter, {
    onChange: debounce(code => api(`/api/exercise/${eid}/event`, { method: "POST", body: { type: "save", code } }).then(() => { $("#saved").textContent = "draft saved"; }).catch(() => {}), 1500),
  });
  const exampleStdin = x.tests.find(t => t.stdin && t.stdin.length);
  if (exampleStdin) $("#stdin").value = exampleStdin.stdin.join("\n");

  const drawHints = () => {
    $("#hints").innerHTML = x.hints.slice(0, s.hints_used).map((h, i) => `<div class="hint"><b>Hint ${i + 1}.</b> ${md(h)}</div>`).join("") ||
      '<p class="small muted">Try first. Hints get more specific each time.</p>';
    const b = $("#hint-btn");
    b.hidden = s.hints_used >= x.hints.length;
    b.textContent = `Show hint ${s.hints_used + 1} of ${x.hints.length}`;
  };
  const solUnlocked = () => s.passed || s.attempts >= 3 || (s.attempts >= 1 && s.hints_used >= x.hints.length);
  const drawSolution = () => {
    const box = $("#sol");
    if (s.solution_viewed || s.passed && box.dataset.open) {
      box.innerHTML = codeBlock(x.solution) + `<h3>Why it works</h3>${md(x.explain)}`;
      return;
    }
    if (s.passed) {
      box.innerHTML = `<p class="small">You solved it! Compare with the reference solution:</p><button class="btn small" id="sol-btn">Show reference solution</button>`;
    } else if (solUnlocked()) {
      box.innerHTML = `<p class="small muted">Unlocked. Viewing it before you pass means a later pass counts as <i>assisted</i> (weaker evidence than solving it yourself).</p>
        <button class="btn small" id="sol-btn">Reveal solution</button>`;
    } else {
      const need = s.attempts === 0 ? "Check your code at least once and use all hints, or make 3 attempts" :
        `${3 - s.attempts} more attempt${3 - s.attempts === 1 ? "" : "s"}, or use all hints`;
      box.innerHTML = `<p class="small muted">🔒 Locked: ${need}. Struggling a bit first is how you learn.</p>`;
      return;
    }
    $("#sol-btn").onclick = async () => {
      if (!s.passed) s = await api(`/api/exercise/${eid}/event`, { method: "POST", body: { type: "solution" } });
      box.dataset.open = 1;
      s.solution_viewed = s.solution_viewed || !s.passed;
      box.innerHTML = codeBlock(x.solution) + `<h3>Why it works</h3>${md(x.explain)}`;
    };
  };
  drawHints(); drawSolution();
  if (s.passed) $("#results").innerHTML = `<div class="notice good">You've passed this exercise${s.passed_clean ? "" : " (after viewing the solution)"}. Re-solving from scratch is great practice: try Reset.</div>`;

  $("#hint-btn").onclick = async () => {
    s = await api(`/api/exercise/${eid}/event`, { method: "POST", body: { type: "hint", count: s.hints_used + 1 } });
    drawHints(); drawSolution();
  };
  $("#reset").onclick = () => { if (confirm("Replace your code with the starter code?")) ed.set(x.starter); };
  $("#run").onclick = async () => {
    const out = $("#out");
    out.hidden = false;
    out.textContent = "Running… (the first run loads Python in your browser, which can take a few seconds)";
    const lines = $("#stdin").value.split("\n");
    if (lines.length && lines[lines.length - 1] === "") lines.pop();
    try {
      const r = await runProgram(ed.get(), lines);
      out.innerHTML = r.timeout ? `<span class="err">${esc(TIMEOUT_MSG)}</span>` : r.crash ? `<span class="err">${esc(r.crash)}</span>` :
        esc(r.result.stdout) + (r.result.error ? `<span class="err">${esc(r.result.error)}</span>` : "") + (!r.result.stdout && !r.result.error ? '<span class="muted">(no output)</span>' : "");
    } catch (e) { out.innerHTML = `<span class="err">${esc(e.message)}</span>`; }
  };
  $("#check").onclick = async () => {
    const btn = $("#check");
    btn.disabled = true;
    $("#results").innerHTML = '<p class="muted">Running tests…</p>';
    try {
      const code = ed.get();
      const r = await runTests(code, x.tests);
      if (r.timeout) { $("#results").innerHTML = `<div class="notice">${esc(TIMEOUT_MSG)}</div>`; }
      else if (r.crash) { $("#results").innerHTML = `<div class="notice">${esc(r.crash)}</div>`; }
      else {
        const allPass = r.result.every(t => t.passed);
        const wasPassed = s.passed;
        s = await api(`/api/exercise/${eid}/attempt`, { method: "POST", body: { passed: allPass, code } });
        $("#results").innerHTML = renderResults(r.result) + (allPass ? `<div class="row" style="margin-top:.6rem">
          ${mixed ? `<a class="btn primary" href="#/practice?mode=mixed&after=${eid}">Next mixed exercise →</a>` :
            nextId ? `<a class="btn primary" href="#/practice/${nextId}">Next level →</a>` : `<a class="btn primary" href="#/lesson/py${String(n).padStart(3, "0")}">Back to the lesson</a>`}</div>` : "");
        if (allPass && !wasPassed) toast(s.passed_clean ? "Passed! Nice work." : "Passed (assisted).", "good");
        if (allPass) { $("#sol").dataset.open = 1; }
        drawSolution();
      }
    } catch (e) { $("#results").innerHTML = `<div class="notice">${esc(e.message)}</div>`; }
    btn.disabled = false;
  };
}
