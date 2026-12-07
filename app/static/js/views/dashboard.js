import { api, esc, pct, bar } from "../deps.js";

function ring(value, goal) {
  const r = 50, c = 2 * Math.PI * r, frac = goal ? Math.min(1, value / goal) : 0;
  return `<svg class="ring ${value >= goal && goal ? "done" : ""}" viewBox="0 0 120 120" role="img" aria-label="${value} of ${goal} videos today">
    <circle class="bg" cx="60" cy="60" r="${r}"/>
    <circle class="fg" cx="60" cy="60" r="${r}" stroke-dasharray="${c}" stroke-dashoffset="${c * (1 - frac)}" transform="rotate(-90 60 60)"/>
    <text x="60" y="62" text-anchor="middle">${value}/${goal}</text>
    <text class="sub" x="60" y="80" text-anchor="middle">videos today</text></svg>`;
}

function weekChart(week) {
  const max = Math.max(1, ...week.map(d => d.videos + d.exercises + d.reviews / 5));
  const days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  return `<div class="week">${week.map(d => {
    const h = v => `${(v / max) * 100}%`;
    const dow = days[new Date(d.day + "T12:00").getDay()];
    return `<div><div class="col" title="${d.day}: ${d.videos} videos, ${d.exercises} exercises, ${d.reviews} reviews">
      <div class="seg c-rev" style="height:${h(d.reviews / 5)}"></div>
      <div class="seg c-ex" style="height:${h(d.exercises)}"></div>
      <div class="seg c-video" style="height:${h(d.videos)}"></div></div>
      <div class="lbl">${dow}</div></div>`;
  }).join("")}</div>
  <div class="legend" style="margin-top:.5rem"><span><i class="c-video"></i>Videos</span><span><i class="c-ex"></i>Exercises passed</span><span><i class="c-rev"></i>Card reviews (÷5)</span></div>`;
}

export async function dashboardView(el) {
  const d = await api("/api/dashboard");
  const t = d.totals, today = d.today;
  const due = d.review_queue.learning + d.review_queue.review + d.review_queue.new;
  const next = d.next_lesson;
  el.innerHTML = `
  <div class="page-head"><div><h1>Dashboard</h1><div class="muted">${new Date().toLocaleDateString(undefined, { weekday: "long", month: "long", day: "numeric" })}</div></div>
    <a class="btn" href="#/journal">✎ Today's journal${today.journal_written ? " ✓" : ""}</a></div>

  <div class="grid g3">
    <div class="card row" style="gap:1rem;flex-wrap:nowrap">${ring(today.videos, today.goal)}
      <div><b>Daily goal</b><div class="small muted">${today.videos >= today.goal ? "Goal reached, great work!" : `${today.goal - today.videos} more video${today.goal - today.videos === 1 ? "" : "s"} to go`}</div>
      <div class="small" style="margin-top:.4rem">Exercises passed today: <b>${today.exercises}</b><br>Cards reviewed today: <b>${today.reviews}</b></div></div></div>
    <div class="card"><b>Streak</b>
      <div class="tile"><div class="num">🔥 ${d.streak.current} day${d.streak.current === 1 ? "" : "s"}</div>
      <div class="lbl">Longest: ${d.streak.longest} · ${d.streak.active_today ? "today counted ✓" : "do something today to keep it"}</div></div>
      <div class="small muted" style="margin-top:.4rem">A day counts when you watch a video, pass an exercise, review cards or write in your journal.</div></div>
    <div class="card stack"><b>Up next</b>
      ${next ? `<a class="btn primary" href="#/lesson/${next.key}">▶ Lesson ${next.number}: ${esc(next.title)}</a>` : '<span class="muted">All playlist videos watched!</span>'}
      <a class="btn" href="#/review">↻ Review ${due} card${due === 1 ? "" : "s"}</a>
      <a class="btn" href="#/practice?mode=mixed">⌨ Mixed practice</a></div>
  </div>

  <div class="grid g4" style="margin-top:1rem">
    <div class="card tile"><div class="num">${t.watched}<span class="muted small"> / ${t.videos}</span></div><div class="lbl">Videos watched</div></div>
    <div class="card tile"><div class="num">${t.lessons_completed}</div><div class="lbl">Lessons marked completed</div></div>
    <div class="card tile"><div class="num">${t.exercises_passed}<span class="muted small"> / ${t.exercises_total}</span></div><div class="lbl">Exercises passed (${t.exercises_clean} without viewing the solution)</div></div>
    <div class="card tile"><div class="num">${t.cards_mastered}<span class="muted small"> mastered</span></div><div class="lbl">${t.cards_due} due now · ${t.cards_unlocked} of ${t.cards_total} cards unlocked · retention ${t.retention_30d == null ? "–" : pct(t.retention_30d)}</div></div>
  </div>

  <div class="grid g2" style="margin-top:1rem">
    <div class="card"><h2>Watched ≠ practised ≠ mastered</h2>
      <div class="levels">
        <div><div class="num">${d.levels.watched}</div><div class="small">Watched</div></div>
        <div><div class="num">${d.levels.practised}</div><div class="small">Practised</div></div>
        <div><div class="num">${d.levels.retained}</div><div class="small">Retained</div></div>
        <div><div class="num">${d.levels.mastered}</div><div class="small">Mastered</div></div>
      </div>
      <p class="small muted">Practised = all 4 exercises pass their tests. Retained = 80% of the lesson's cards are stable for 7+ days.
      Mastered = clean passes (no solution peeking) + retained + your own explanation written.</p></div>
    <div class="card"><h2>This week</h2>${weekChart(d.week)}
      <div class="small muted" style="margin-top:.5rem">Last 7 days: ${d.week_totals.videos} videos · ${d.week_totals.exercises} exercises · ${d.week_totals.reviews} reviews</div></div>
  </div>

  <div class="card" style="margin-top:1rem"><div class="row spread"><h2 style="margin:0">Progress by subject</h2><span class="muted">Overall ${pct(d.overall)}</span></div>
    ${d.phases.map(p => `<div class="phase-row"><a href="#/roadmap">Phase ${p.number}: ${esc(p.title)}${p.unlocked ? "" : " 🔒"}</a>${bar(p.progress, p.progress >= 1 ? "good" : "")}<span class="small">${pct(p.progress)}</span></div>`).join("")}
    <div class="phase-row"><span class="muted">↳ Interview DSA track (CIU)</span>${bar(d.dsa.progress)}<span class="small">${d.dsa.done}/${d.dsa.total}</span></div>
  </div>

  ${d.needs_revision.length ? `<div class="card"><h2>Marked “needs revision”</h2><ul>${d.needs_revision.map(l => `<li><a href="#/lesson/${l.key}">${l.number ? l.number + ". " : ""}${esc(l.title)}</a></li>`).join("")}</ul></div>` : ""}

  ${t.content_ready < t.videos ? `<div class="notice small"><b>Content status:</b> ${t.content_ready} of ${t.videos} playlist lessons have full lesson content (from the video transcripts).
    The other ${t.videos - t.content_ready} are listed with title and link, but their notes, exercises and cards haven't been written yet because their transcripts couldn't be downloaded.
    You can still watch them, take notes and track them. See <a href="#/library?content=pending">the pending lessons</a>.</div>` : ""}
  `;
}
