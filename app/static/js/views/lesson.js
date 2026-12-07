import { api, esc, md, codeBlock, toast, modal, lessonContent, debounce, fmtMin, fmtDuration, levelBadges,
  STATUS_LABEL, LEVEL_LABEL, warmUp } from "../deps.js";
import { mountRunBox } from "../editor.js";

const KIND_LABEL = { concept: "Concept", syntax: "Syntax", predict: "Predict the output", debug: "Debugging", explain: "Explain why", apply: "Apply it" };

function cardStateText(c) {
  if (c.suspended) return '<span class="pill">suspended</span>';
  if (c.state === "new") return '<span class="pill">new</span>';
  const due = new Date(c.due), now = new Date();
  const when = due <= now ? "due now" : `due in ${fmtDuration((due - now) / 1000)}`;
  return `<span class="pill ${c.mastered ? "good" : c.state === "review" ? "accent" : "warn"}">${c.mastered ? "mastered" : c.state}</span> <span class="small muted">stability ${c.stability}d · ${when}</span>`;
}

export async function lessonView(el, key) {
  const [list, state] = await Promise.all([api("/api/lessons"), api(`/api/lesson/${key}`)]);
  const idx = list.lessons.findIndex(l => l.key === key);
  const meta = list.lessons[idx];
  if (!meta) throw new Error("Lesson not found");
  const L = meta.content_status === "complete" ? await lessonContent(meta.number) : null;
  const prev = list.lessons[idx - 1], next = list.lessons[idx + 1];
  const isCustom = meta.content_status === "custom";
  const p = state;
  const embedId = meta.id && !isCustom ? meta.id : null;

  const tabs = L ? [["overview", "Overview"], ["concepts", "Concepts & syntax"], ["examples", "Examples"], ["mistakes", "Mistakes"],
    ["guided", "Guided practice"], ["exercises", "Exercises"], ["check", "Knowledge check"], ["cards", "Flashcards"], ["explain", "Explain & notes"]]
    : [["overview", "Overview"], ["cards", "Flashcards"], ["explain", "Explain & notes"]];

  el.innerHTML = `
  <div class="small muted"><a href="#/library">Library</a> › ${esc(meta.module_title || (isCustom ? "My lessons & resources" : ""))}</div>
  <div class="page-head" style="margin-top:.3rem"><div>
    <h1>${meta.number ? `Lesson ${meta.number}: ` : ""}${esc(meta.title)}</h1>
    <div class="row small muted">${meta.duration ? `<span>${fmtMin(meta.duration)} video</span>` : ""}
      ${meta.url ? `<a href="${esc(meta.url)}" target="_blank" rel="noopener">${isCustom ? "Open link" : "Watch on YouTube"} ↗</a>` : ""}
      ${meta.notebook ? `<a href="/${esc(meta.notebook)}" download>⬇ Jupyter notebook</a>` : ""}
      ${meta.transcript ? `<a href="#" id="show-transcript">Transcript</a>` : ""}
      <span>${levelBadges(p)}</span></div></div>
    <div class="row">
      <label class="row small" style="gap:.35rem"><input type="checkbox" id="watched" ${p.watched ? "checked" : ""}> Watched</label>
      <select id="status">${Object.entries(STATUS_LABEL).map(([k, v]) => `<option value="${k}" ${p.status === k ? "selected" : ""}>${v}</option>`).join("")}</select>
    </div></div>
  ${!L && !isCustom ? `<div class="notice"><b>Lesson content pending.</b> The transcript for this video couldn't be downloaded yet (YouTube was rate-limiting requests),
    so its notes, exercises, flashcards and notebook haven't been written; nothing is invented in their place.
    You can still watch it, mark it watched, and write your own notes and explanation below. The content will appear here once it's built from the transcript.</div>` : ""}
  <div class="tabs" id="tabs">${tabs.map(([k, v], i) => `<button data-tab="${k}" class="${i ? "" : "active"}">${v}</button>`).join("")}</div>
  <div id="panes"></div>
  <div class="lesson-nav">
    ${prev ? `<a class="btn" href="#/lesson/${prev.key}">← ${prev.number ? prev.number + ". " : ""}${esc(prev.title)}</a>` : "<span></span>"}
    ${next ? `<a class="btn" href="#/lesson/${next.key}">${next.number ? next.number + ". " : ""}${esc(next.title)} →</a>` : ""}
  </div>`;

  const panes = el.querySelector("#panes");
  const sections = {};
  const add = (k, html) => { const d = document.createElement("section"); d.dataset.pane = k; d.innerHTML = html; d.hidden = k !== "overview"; panes.appendChild(d); sections[k] = d; return d; };

  // ---------------------------------------------------------------- overview
  add("overview", `
    <div class="grid g2">
      <div class="card">
        ${L ? `<h3>What the video covers</h3>${md(L.summary)}<h3>Objectives</h3><ul>${L.objectives.map(o => `<li>${esc(o)}</li>`).join("")}</ul>
          <h3>Why it matters</h3>${md(L.why)}` : isCustom ? `<h3>Description</h3>${md(meta.summary) || '<p class="muted">No description.</p>'}
          <p class="small muted">Type: ${esc(meta.kind)} · track: ${esc(meta.track)}</p><button class="btn danger small" id="del-custom">Delete this item</button>` :
          `<p>Video ${meta.number} of the playlist. Watch it, then write what you learned in <b>Explain & notes</b>.</p>`}
      </div>
      <div class="card">
        ${embedId ? `<div id="video-slot"><button class="btn" id="load-video">▶ Load video here</button>
          <p class="small muted">Loads the YouTube player (youtube-nocookie.com) only when you click.</p></div>` : ""}
        <h3>Your progress</h3>
        <ul class="clean small stack">
          <li>${p.watched ? "✅" : "⬜"} Watched</li>
          ${p.exercises_total ? `<li>${p.practised ? "✅" : "⬜"} Practised: ${p.exercises_passed}/${p.exercises_total} exercises passed (${p.exercises_clean} without viewing the solution)</li>` : ""}
          ${p.cards_total ? `<li>${p.retained ? "✅" : "⬜"} Retained: ${p.cards_retained}/${p.cards_total} cards stable ≥ 7 days (need 80%)</li>` : ""}
          <li>${p.explained ? "✅" : "⬜"} Explained in your own words (Explain & notes tab)</li>
          ${p.exercises_total && p.cards_total ? `<li>${p.mastered ? "🏆 Mastered" : "⬜ Mastered = all of the above with clean passes"}</li>` : ""}
        </ul>
        ${L ? `<h3>Key takeaways</h3><ul>${L.takeaways.map(t => `<li>${md(t).replace(/^<p>|<\/p>$/g, "")}</li>`).join("")}</ul>` : ""}
        ${meta.notebook ? `<p class="small muted">Notebook: <code>${esc(meta.notebook)}</code>. Open it in Jupyter or VS Code (see README).</p>` : ""}
      </div>
    </div>`);

  if (L) {
    // ---------------------------------------------------------------- concepts
    add("concepts", `<div class="card"><h3>Key concepts</h3><dl class="concept">${L.concepts.map(c => `<dt>${esc(c.term)}</dt><dd>${md(c.text)}</dd>`).join("")}</dl>
      ${L.terms.length ? `<p class="small"><b>Vocabulary:</b> ${L.terms.map(esc).join(", ")}</p>` : ""}</div>
      <div class="card"><h3>Syntax reference</h3><table><tr><th>Syntax</th><th>Meaning</th></tr>
      ${L.syntax.map(s => `<tr><td><code>${esc(s.code)}</code></td><td>${md(s.meaning).replace(/^<p>|<\/p>$/g, "")}</td></tr>`).join("")}</table></div>
      ${L.accuracy.length ? `<div class="card"><h3>Notes beyond the video</h3><ul>${L.accuracy.map(a => `<li>${md(a).replace(/^<p>|<\/p>$/g, "")}</li>`).join("")}</ul></div>` : ""}`);

    // ---------------------------------------------------------------- examples
    const ex = add("examples", `<p class="muted">Run each example, then change something and <b>predict</b> what will happen before running again.</p>` +
      L.examples.map((x, i) => `<div class="card"><h3>${i + 1}. ${esc(x.title)}</h3>${x.desktop ? `
        <p class="small muted">🖥 Desktop-only: this program opens a window, uses the network or plays audio, so it can't run in the browser.
        Install <code>pip install ${esc(x.desktop)}</code>, save it as <code>main.py</code> and run <code>python main.py</code>.</p>
        ${codeBlock(x.code)}<div class="row" style="margin-top:.5rem"><button class="btn copy-ex" data-i="${i}">📋 Copy code</button></div>`
        : `<div class="runbox" data-i="${i}"></div>`}<div style="margin-top:.5rem">${md(x.explain)}</div></div>`).join(""));
    ex.querySelectorAll(".runbox").forEach(b => { const x = L.examples[+b.dataset.i]; mountRunBox(b, { code: x.code, stdin: x.stdin }); });
    ex.querySelectorAll(".copy-ex").forEach(b => b.onclick = async () => {
      try { await navigator.clipboard.writeText(L.examples[+b.dataset.i].code); toast("Code copied", "good"); }
      catch { toast("Couldn't access the clipboard: select the code and copy it manually", "bad"); }
    });

    // ---------------------------------------------------------------- mistakes
    add("mistakes", L.mistakes.map(m => `<div class="card"><b>${md(m.mistake).replace(/^<p>|<\/p>$/g, "")}</b>${m.code ? codeBlock(m.code) : ""}<p><b>Fix:</b> ${md(m.fix).replace(/^<p>|<\/p>$/g, "")}</p></div>`).join(""));

    // ---------------------------------------------------------------- guided
    const gd = add("guided", `<p class="muted">Fill in every <code>___</code>, then run. Use the hint if you're stuck; the solution unlocks after you've run your attempt.</p>` +
      L.guided.map((g, i) => `<div class="card"><h3>Guided ${i + 1}</h3>${md(g.prompt)}
        <div class="runbox" data-i="${i}"></div>
        <details><summary>Hint</summary>${md(g.hint)}</details>
        <button class="btn small show-sol" data-i="${i}" disabled title="Run your attempt first">Show solution</button>
        <div class="sol" data-i="${i}" hidden>${codeBlock(g.solution)}</div></div>`).join(""));
    gd.querySelectorAll(".runbox").forEach(b => {
      const g = L.guided[+b.dataset.i];
      mountRunBox(b, { code: g.starter, stdin: g.stdin });
      b.querySelector(".run").addEventListener("click", () => { gd.querySelector(`.show-sol[data-i="${b.dataset.i}"]`).disabled = false; });
    });
    gd.querySelectorAll(".show-sol").forEach(btn => btn.onclick = () => { gd.querySelector(`.sol[data-i="${btn.dataset.i}"]`).hidden = false; btn.hidden = true; });

    // ---------------------------------------------------------------- exercises
    add("exercises", `<p class="muted">Each exercise has automatic tests. Hints unlock one at a time; the solution stays hidden until you've really tried.</p>
      <div class="grid g2">${L.exercises.map(x => { const s = p.exercises[x.id]; return `<a class="card" style="text-decoration:none;color:inherit;display:block" href="#/practice/${x.id}">
        <div class="row spread"><span class="level-tag lvl-${x.level}">${LEVEL_LABEL[x.level]}</span>
        ${s.passed ? `<span class="pill good">passed${s.passed_clean ? "" : " (with solution)"}</span>` : s.attempts ? `<span class="pill warn">${s.attempts} attempt${s.attempts === 1 ? "" : "s"}</span>` : '<span class="pill">not tried</span>'}</div>
        <h3>${esc(x.title)}</h3><p class="small">${md(x.objective).replace(/^<p>|<\/p>$/g, "")}</p></a>`; }).join("")}</div>`);

    // ---------------------------------------------------------------- knowledge check
    const ck = add("check", `<p class="muted">Answer first (in your head, on paper or in the box), then reveal. Retrieval is what makes it stick.</p>` +
      L.check.map((q, i) => `<div class="card"><div class="small muted">${q.kind === "predict" ? "Predict the output" : q.kind === "debug" ? "Find the bug" : "Concept"}</div>
        <b>${md(q.question).replace(/^<p>|<\/p>$/g, "")}</b>${q.code ? codeBlock(q.code) : ""}
        <textarea rows="2" placeholder="Your answer (optional, not saved)" style="min-height:2.6rem"></textarea>
        <button class="btn small reveal" data-i="${i}">Reveal answer</button><div class="ans" data-i="${i}" hidden><div class="notice info">${md(q.answer)}</div>
        ${q.kind === "predict" && q.code && !q.code.includes("input(") ? `<div class="runbox" data-i="${i}"></div>` : ""}</div></div>`).join(""));
    ck.querySelectorAll(".reveal").forEach(b => b.onclick = () => {
      const a = ck.querySelector(`.ans[data-i="${b.dataset.i}"]`);
      a.hidden = false; b.hidden = true;
      const rb = a.querySelector(".runbox");
      if (rb && !rb.dataset.mounted) { rb.dataset.mounted = 1; mountRunBox(rb, { code: L.check[+b.dataset.i].code, label: "Run it to confirm" }); }
    });
  }

  // ---------------------------------------------------------------- cards
  const cardsPane = add("cards", `<div class="notice info small">Cards join your review queue once this lesson is marked watched or in progress.
      The scheduler (FSRS) then shows each card just before you'd forget it. A card counts as <b>mastered</b> once its memory stability reaches 21 days.</div>
    <div id="card-list"></div>
    <div class="card"><h3>Add your own card for this lesson</h3>
      <div class="grid g2"><div><label class="field">Type</label><select id="nc-kind">${Object.entries(KIND_LABEL).map(([k, v]) => `<option value="${k}">${v}</option>`).join("")}</select></div></div>
      <label class="field">Front (question)</label><textarea id="nc-front" rows="2"></textarea>
      <label class="field">Code <span class="muted">(optional)</span></label><textarea id="nc-code" rows="3" style="font-family:var(--mono)"></textarea>
      <label class="field">Back (answer)</label><textarea id="nc-back" rows="2"></textarea>
      <button class="btn primary" id="nc-save" style="margin-top:.5rem">Add card</button></div>`);
  const drawCards = cards => {
    cardsPane.querySelector("#card-list").innerHTML = cards.length ? cards.map(c => `<details class="card" style="padding:.6rem .9rem">
      <summary><span class="small muted">${KIND_LABEL[c.kind] || c.kind}${c.source === "custom" ? " · yours" : ""}</span> ${esc(c.front.split("\n")[0])}</summary>
      ${c.code ? codeBlock(c.code) : ""}<div class="notice info" style="white-space:pre-wrap">${esc(c.back)}</div><div>${cardStateText(c)}</div></details>`).join("")
      : '<div class="empty">No cards for this lesson yet.</div>';
  };
  drawCards(p.cards);
  cardsPane.querySelector("#nc-save").onclick = async () => {
    try {
      await api("/api/cards", { method: "POST", body: { lesson_key: key, kind: cardsPane.querySelector("#nc-kind").value,
        front: cardsPane.querySelector("#nc-front").value, back: cardsPane.querySelector("#nc-back").value, code: cardsPane.querySelector("#nc-code").value } });
      ["#nc-front", "#nc-back", "#nc-code"].forEach(s => { cardsPane.querySelector(s).value = ""; });
      drawCards((await api(`/api/lesson/${key}`)).cards);
      toast("Card added.", "good");
    } catch (e) { toast(e.message, "bad"); }
  };

  // ---------------------------------------------------------------- explain & notes
  const exPane = add("explain", `<div class="card"><h3>Explain it in your own words (Feynman technique)</h3>
      <p class="small muted">Explain the main idea as if teaching a friend who has never coded. Use simple words and an example.
      If you get stuck, that's exactly the part to revisit. At least 80 characters counts towards mastery.</p>
      <textarea id="explanation" rows="7">${esc(p.explanation)}</textarea><div class="small muted" id="exp-count"></div></div>
    <div class="card"><h3>Notes</h3><textarea id="notes" rows="8" placeholder="Anything worth remembering: questions, examples, links…">${esc(p.notes)}</textarea>
      <div class="small muted" id="save-state">Saved automatically.</div></div>`);
  const saveState = exPane.querySelector("#save-state");
  const countEl = exPane.querySelector("#exp-count");
  const updCount = () => { const n = exPane.querySelector("#explanation").value.trim().length; countEl.textContent = `${n} characters${n >= 80 ? " ✓ counts towards mastery" : ` (${80 - n} more to count towards mastery)`}`; };
  updCount();
  const saveText = debounce(async () => {
    try {
      await api(`/api/lesson/${key}/progress`, { method: "PUT", body: { explanation: exPane.querySelector("#explanation").value, notes: exPane.querySelector("#notes").value } });
      saveState.textContent = "Saved ✓";
    } catch (e) { saveState.textContent = "Not saved: " + e.message; }
  }, 700);
  ["#explanation", "#notes"].forEach(s => exPane.querySelector(s).addEventListener("input", () => { saveState.textContent = "Saving…"; updCount(); saveText(); }));

  // ---------------------------------------------------------------- header controls
  el.querySelector("#tabs").onclick = e => {
    const b = e.target.closest("button[data-tab]");
    if (!b) return;
    el.querySelectorAll("#tabs button").forEach(x => x.classList.toggle("active", x === b));
    Object.entries(sections).forEach(([k, s]) => { s.hidden = k !== b.dataset.tab; });
    if (["examples", "guided", "check"].includes(b.dataset.tab)) warmUp();
    panes.querySelectorAll(".CodeMirror").forEach(c => c.CodeMirror && c.CodeMirror.refresh());
  };
  el.querySelector("#watched").onchange = async e => {
    try {
      const r = await api(`/api/lesson/${key}/progress`, { method: "PUT", body: { watched: e.target.checked } });
      el.querySelector("#status").value = r.status;
      drawCards(r.cards);
      toast(e.target.checked ? "Marked watched. This lesson's flashcards are now in your review queue." : "Unmarked.", "good");
    } catch (err) { toast(err.message, "bad"); e.target.checked = !e.target.checked; }
  };
  el.querySelector("#status").onchange = async e => {
    try { await api(`/api/lesson/${key}/progress`, { method: "PUT", body: { status: e.target.value } }); toast(`Status: ${STATUS_LABEL[e.target.value]}`); }
    catch (err) { toast(err.message, "bad"); }
  };
  const lv = el.querySelector("#load-video");
  if (lv) lv.onclick = () => {
    el.querySelector("#video-slot").innerHTML = `<div class="video-wrap"><iframe src="https://www.youtube-nocookie.com/embed/${encodeURIComponent(embedId)}?rel=0" title="${esc(meta.title)}"
      allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>`;
  };
  const tr = el.querySelector("#show-transcript");
  if (tr) tr.onclick = async e => {
    e.preventDefault();
    const text = await fetch(`/api/transcript/${meta.number}`).then(r => r.text());
    modal(`<h2>Transcript: ${esc(meta.title)}</h2><p class="small muted">Auto-generated YouTube captions; the lesson content was written from this.</p><div class="transcript">${esc(text)}</div>`);
  };
  const del = el.querySelector("#del-custom");
  if (del) del.onclick = async () => {
    if (!confirm(`Delete “${meta.title}”? Its notes and progress are removed; your cards for it are kept but detached.`)) return;
    await api(`/api/custom/${meta.custom_id}`, { method: "DELETE" });
    toast("Deleted.");
    location.hash = "#/library";
  };
}
