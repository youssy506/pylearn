import { api, esc, codeBlock, fmtDuration, toast } from "../deps.js";
import { refreshBadge } from "../app.js";

const PROMPT = {
  concept: "Answer in your own words before revealing.",
  syntax: "Write or say the code before revealing.",
  predict: "Predict the exact output before revealing.",
  debug: "Find the bug and say how to fix it.",
  explain: "Explain the reason, not just the fact.",
  apply: "Work out how you'd use it, then reveal.",
};
const KIND = { concept: "Concept", syntax: "Syntax", predict: "Predict the output", debug: "Debugging", explain: "Explain why", apply: "Apply it" };

export async function reviewView(el) {
  let queue = await api("/api/review/queue");
  let i = 0, revealed = false, shownAt = 0, done = 0, alive = true;

  const draw = () => {
    if (!alive) return;  // the user navigated away while a request was in flight
    const c = queue.cards[i];
    const counts = queue.counts;
    if (!c) {
      const nxt = queue.next_learning_due ? new Date(queue.next_learning_due) : null;
      el.innerHTML = `<div class="page-head"><h1>Review</h1></div><div class="card flash empty">
        <h2>${done ? `Done for now: ${done} card${done === 1 ? "" : "s"} reviewed 🎉` : "Nothing due right now"}</h2>
        ${nxt ? `<p>Next card from your learning steps is due in about ${fmtDuration(Math.max(60, (nxt - new Date()) / 1000))}.</p><button class="btn" id="again">Check again</button>` : ""}
        ${counts.new_available > 0 && counts.new_left_today === 0 ? `<p class="small muted">You've reached today's limit of new cards (${counts.new_available} more waiting). Change it in Settings.</p>` : ""}
        ${counts.new_available === 0 && !nxt ? `<p class="small muted">New cards appear when you mark a lesson watched or start it. <a href="#/library">Open the library</a>.</p>` : ""}
        <p><a href="#/cards">Flashcard stats & browser →</a></p></div>`;
      const a = el.querySelector("#again");
      if (a) a.onclick = async () => { queue = await api("/api/review/queue"); i = 0; draw(); };
      refreshBadge();
      return;
    }
    revealed = false;
    shownAt = Date.now();
    const remaining = queue.cards.length - i;
    el.innerHTML = `
    <div class="page-head"><div><h1>Review</h1><div class="muted small">${remaining} in this session · ${counts.learning} learning · ${counts.review} due · ${counts.new} new</div></div>
      <a class="btn small" href="#/cards">Stats & browser</a></div>
    <div class="flash card">
      <div class="row spread"><span class="kind">${KIND[c.kind] || c.kind}${c.state === "new" ? " · new card" : c.lapses ? ` · forgotten ${c.lapses}×` : ""}</span>
        <span class="small muted">${esc(c.lesson_title || "")}</span></div>
      <div class="face">
        <div class="front">${esc(c.front)}</div>${c.code ? codeBlock(c.code) : ""}
        <p class="small muted">${PROMPT[c.kind] || ""}</p>
        <textarea id="attempt" rows="2" placeholder="Type your answer (optional): writing it out is stronger recall than just thinking it" style="min-height:2.6rem"></textarea>
        <div id="back" hidden><div class="back">${esc(c.back)}</div></div>
      </div>
      <div id="reveal-row" style="margin-top:1rem"><button class="btn primary" id="reveal" style="width:100%">Show answer <kbd>Space</kbd></button></div>
      <div class="rate" id="rate" hidden>
        ${[[1, "Again", "forgot"], [2, "Hard", "struggled"], [3, "Good", "recalled"], [4, "Easy", "instant"]].map(([r, label, sub]) =>
          `<button class="r${r}" data-r="${r}"><b>${label}</b><small>${sub} · ${fmtDuration(c.preview[r])}</small><br><kbd>${r}</kbd></button>`).join("")}
      </div>
    </div>
    <p class="small muted" style="text-align:center">Be honest: <b>Again</b> if you got it wrong. The schedule is only as good as your ratings.</p>`;
    el.querySelector("#reveal").onclick = reveal;
    el.querySelectorAll("#rate button").forEach(b => b.onclick = () => rate(+b.dataset.r));
  };
  const reveal = () => {
    if (revealed) return;
    revealed = true;
    el.querySelector("#back").hidden = false;
    el.querySelector("#rate").hidden = false;
    el.querySelector("#reveal-row").hidden = true;
  };
  let busy = false;
  const rate = async r => {
    if (!revealed || busy) return;
    busy = true;
    const c = queue.cards[i];
    try {
      await api("/api/review", { method: "POST", body: { card_id: c.id, rating: r, duration_ms: Date.now() - shownAt } });
      done++;
      i++;
      if (i >= queue.cards.length) { queue = await api("/api/review/queue"); i = 0; }
      draw();
    } catch (e) { toast(e.message, "bad"); }
    busy = false;
  };
  const onKey = e => {
    if (e.target.tagName === "TEXTAREA" || e.target.tagName === "INPUT") {
      if (e.key === "Enter" && e.ctrlKey) { e.preventDefault(); reveal(); }
      return;
    }
    if (e.key === " " || e.key === "Enter") { e.preventDefault(); reveal(); }
    if (["1", "2", "3", "4"].includes(e.key)) rate(+e.key);
  };
  document.addEventListener("keydown", onKey);
  draw();
  return () => { alive = false; document.removeEventListener("keydown", onKey); };
}
