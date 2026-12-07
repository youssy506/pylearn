import { api, esc, codeBlock, toast, pct, fmtDuration } from "../deps.js";

const KIND = { concept: "Concept", syntax: "Syntax", predict: "Predict", debug: "Debug", explain: "Explain why", apply: "Apply" };

export async function cardsView(el) {
  const [stats, { cards }, { lessons }] = await Promise.all([api("/api/cards/stats"), api("/api/cards"), api("/api/lessons")]);
  const maxF = Math.max(1, ...stats.forecast.map(f => f.due));
  const totalRatings = Object.values(stats.ratings).reduce((a, b) => a + b, 0) || 1;
  const lessonOpts = lessons.filter(l => l.content_status === "complete" || l.content_status === "custom")
    .map(l => `<option value="${l.key}">${l.number ? l.number + ". " : "★ "}${esc(l.title)}</option>`).join("");

  el.innerHTML = `
  <div class="page-head"><div><h1>Flashcards</h1><div class="muted">Spaced repetition with FSRS · ${stats.total} cards (${stats.unlocked} unlocked)</div></div>
    <div class="row"><a class="btn primary" href="#/review">↻ Review now (${stats.due + stats.learning} due)</a><a class="btn" href="/api/export/cards.csv">⬇ CSV</a></div></div>
  <div class="grid g4">
    <div class="card tile"><div class="num">${stats.due}</div><div class="lbl">Due now (+${stats.learning} in learning steps)</div></div>
    <div class="card tile"><div class="num">${stats.mastered}</div><div class="lbl">Mastered (stability ≥ 21 days)</div></div>
    <div class="card tile"><div class="num">${stats.retention_30d == null ? "–" : pct(stats.retention_30d)}</div><div class="lbl">Retention, last 30 days (${stats.retention_reviews_30d} mature reviews)</div></div>
    <div class="card tile"><div class="num">${stats.reviews_total}</div><div class="lbl">Reviews done · ${stats.new} unlocked cards not yet seen</div></div>
  </div>
  <div class="grid g2" style="margin-top:1rem">
    <div class="card"><h3>Due in the next 7 days</h3><div class="week" style="height:110px">${stats.forecast.map(f =>
      `<div><div class="col" title="${f.day}: ${f.due}"><div class="seg c-video" style="height:${(f.due / maxF) * 100}%"></div></div><div class="lbl">${f.due}<br>${f.day.slice(5)}</div></div>`).join("")}</div></div>
    <div class="card"><h3>Your ratings</h3>${[["1", "Again", "bad"], ["2", "Hard", "warn"], ["3", "Good", "good"], ["4", "Easy", ""]].map(([k, l, c]) =>
      `<div class="phase-row" style="grid-template-columns:4rem 1fr 3rem"><span class="small">${l}</span><div class="bar ${c === "good" ? "good" : ""}"><span style="width:${(stats.ratings[k] / totalRatings) * 100}%"></span></div><span class="small">${stats.ratings[k]}</span></div>`).join("")}
      <p class="small muted">Lots of “Again”? Re-read the lesson section or write your own simpler card for that idea.</p></div>
  </div>
  <div class="grid g2" style="margin-top:1rem">
    <div class="card"><h3>Frequently wrong</h3>${stats.frequently_wrong.length ? `<ul class="clean">${stats.frequently_wrong.map(w =>
      `<li class="row spread" style="padding:.25rem 0"><span class="small">${esc(w.front.split("\n")[0])}</span><span class="pill bad">${w.again}× again</span></li>`).join("")}</ul>` :
      '<p class="small muted">Cards you rate “Again” twice or more will show up here.</p>'}</div>
    <div class="card"><h3>Recent reviews</h3>${stats.history.length ? `<div style="max-height:260px;overflow:auto"><table>${stats.history.map(h =>
      `<tr><td class="small nowrap">${h.ts.replace("T", " ").slice(5, 16)}</td><td class="small">${esc((h.front || h.card_id).split("\n")[0])}</td><td>${["", "Again", "Hard", "Good", "Easy"][h.rating]}</td></tr>`).join("")}</table></div>` :
      '<p class="small muted">No reviews yet.</p>'}</div>
  </div>

  <h2>Add a card</h2>
  <div class="card"><p class="small muted">Good cards test one idea, ask you to <i>produce</i> something (output, code, a reason), and are phrased in your own words.</p>
    <div class="grid g2"><div><label class="field">Type</label><select id="n-kind">${Object.entries(KIND).map(([k, v]) => `<option value="${k}">${v}</option>`).join("")}</select></div>
    <div><label class="field">Lesson <span class="muted">(optional)</span></label><select id="n-lesson"><option value="">No lesson (always active)</option>${lessonOpts}</select></div></div>
    <label class="field">Front</label><textarea id="n-front" rows="2"></textarea>
    <label class="field">Code <span class="muted">(optional)</span></label><textarea id="n-code" rows="3" style="font-family:var(--mono)"></textarea>
    <label class="field">Back</label><textarea id="n-back" rows="2"></textarea>
    <button class="btn primary" id="n-save" style="margin-top:.5rem">Add card</button></div>

  <h2>Browse cards</h2>
  <div class="card row"><input type="search" id="b-q" placeholder="Search cards…" style="flex:1;min-width:200px">
    <select id="b-state"><option value="">Any state</option><option value="locked">Locked (lesson not started)</option><option value="new">New</option><option value="learning">Learning</option><option value="review">Review</option><option value="mastered">Mastered</option><option value="suspended">Suspended</option><option value="wrong">Got wrong 2+×</option></select>
    <select id="b-kind"><option value="">Any type</option>${Object.entries(KIND).map(([k, v]) => `<option value="${k}">${v}</option>`).join("")}</select></div>
  <div id="browse"></div>`;

  const $ = s => el.querySelector(s);
  let all = cards;
  const draw = () => {
    const q = $("#b-q").value.toLowerCase(), st = $("#b-state").value, kd = $("#b-kind").value;
    const rows = all.filter(c => {
      if (kd && c.kind !== kd) return false;
      if (st === "locked" && c.unlocked) return false;
      if (st === "suspended" && !c.suspended) return false;
      if (st === "mastered" && !c.mastered) return false;
      if (st === "wrong" && c.again_count < 2) return false;
      if (["new", "learning", "review"].includes(st) && (c.state !== st && !(st === "learning" && c.state === "relearning"))) return false;
      if (q && !`${c.front} ${c.back} ${c.code || ""} ${c.lesson_title || ""}`.toLowerCase().includes(q)) return false;
      return true;
    });
    $("#browse").innerHTML = `<p class="small muted">${rows.length} card${rows.length === 1 ? "" : "s"}${rows.length > 200 ? " (showing first 200; refine the search)" : ""}</p>` +
      rows.slice(0, 200).map(c => `<details class="card" style="padding:.55rem .9rem"><summary>
        <span class="small muted">${KIND[c.kind]} · ${esc(c.lesson_title || "no lesson")}</span><br>${esc(c.front.split("\n")[0])}
        ${!c.unlocked ? '<span class="pill">locked</span>' : c.suspended ? '<span class="pill">suspended</span>' : c.mastered ? '<span class="pill good">mastered</span>' : `<span class="pill">${c.state}</span>`}</summary>
        ${c.code ? codeBlock(c.code) : ""}<div class="notice info" style="white-space:pre-wrap">${esc(c.back)}</div>
        <div class="small muted">Stability ${c.stability} d · difficulty ${c.difficulty} · reviews ${c.reps} · lapses ${c.lapses}${c.due && c.state !== "new" ? ` · due ${c.due.replace("T", " ").slice(0, 16)}` : ""}${c.retrievability != null ? ` · recall now ≈ ${pct(c.retrievability)}` : ""}</div>
        <div class="row" style="margin-top:.4rem"><button class="btn small" data-act="suspend" data-id="${c.id}">${c.suspended ? "Unsuspend" : "Suspend"}</button>
        <button class="btn small" data-act="reset" data-id="${c.id}">Reset progress</button>
        ${c.source === "custom" ? `<button class="btn small danger" data-act="delete" data-id="${c.id}">Delete</button>` : ""}</div></details>`).join("");
  };
  ["#b-q", "#b-state", "#b-kind"].forEach(s => $(s).addEventListener("input", draw));
  draw();
  const reload = async () => { all = (await api("/api/cards")).cards; draw(); };
  $("#browse").onclick = async e => {
    const b = e.target.closest("button[data-act]");
    if (!b) return;
    const c = all.find(x => x.id === b.dataset.id);
    try {
      if (b.dataset.act === "suspend") await api(`/api/cards/${c.id}`, { method: "PATCH", body: { suspended: !c.suspended } });
      if (b.dataset.act === "reset") { if (!confirm("Reset this card's review history? It becomes a new card again.")) return; await api(`/api/cards/${c.id}`, { method: "PATCH", body: { reset: true } }); }
      if (b.dataset.act === "delete") { if (!confirm("Delete this card and its review history permanently?")) return; await api(`/api/cards/${c.id}`, { method: "DELETE" }); }
      await reload();
      toast("Done.");
    } catch (err) { toast(err.message, "bad"); }
  };
  $("#n-save").onclick = async () => {
    try {
      await api("/api/cards", { method: "POST", body: { kind: $("#n-kind").value, lesson_key: $("#n-lesson").value || null,
        front: $("#n-front").value, back: $("#n-back").value, code: $("#n-code").value } });
      ["#n-front", "#n-back", "#n-code"].forEach(s => { $(s).value = ""; });
      await reload();
      toast("Card added.", "good");
    } catch (err) { toast(err.message, "bad"); }
  };
}
