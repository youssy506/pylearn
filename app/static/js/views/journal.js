import { api, esc, toast, todayISO, debounce } from "../deps.js";

const FIELDS = [
  ["learned", "What I learned today", "New ideas, syntax, tools…"],
  ["understood", "What I understood well", "Things I could explain to someone else"],
  ["struggled", "What I struggled with", "Errors, confusing ideas, exercises that took long"],
  ["questions", "Questions I have", "Things to look up or ask"],
  ["revisit", "Concepts to revisit", "One per line; they also show in the revisit list"],
  ["projects", "Projects & ideas", "Things I want to build, progress on projects"],
];

export async function journalView(el, params) {
  let day = params.get("day") || todayISO();
  const [{ entries }, { lessons }] = await Promise.all([api("/api/journal"), api("/api/lessons")]);
  let entry = await api(`/api/journal/${day}`);
  const revisitLessons = lessons.filter(l => l.progress.status === "needs_revision");
  const revisitLines = entries.flatMap(e => e.revisit.split("\n").map(s => s.trim()).filter(Boolean).map(s => ({ day: e.day, text: s })));

  el.innerHTML = `
  <div class="page-head"><div><h1>Learning Journal</h1><div class="muted">A few honest lines a day: writing is retrieval practice too.</div></div>
    <div class="row"><input type="date" id="day" value="${day}" max="${todayISO()}"><button class="btn" id="today">Today</button></div></div>
  <div class="split">
    <div class="card"><div class="row spread"><h2 style="margin:0" id="day-title"></h2><span class="small muted" id="state"></span></div>
      ${FIELDS.map(([k, label, ph]) => `<label class="field" for="j-${k}">${label}</label><textarea id="j-${k}" rows="3" placeholder="${ph}"></textarea>`).join("")}
      <label class="field" for="j-minutes">Minutes studied</label><input type="number" id="j-minutes" min="0" max="1440" style="width:7rem">
      <div class="row" style="margin-top:.7rem"><button class="btn primary" id="save">Save</button><span class="small muted">Also saves automatically · <kbd>Ctrl</kbd>+<kbd>S</kbd></span></div></div>
    <div>
      <div class="card"><h3>Revisit list</h3>
        ${revisitLessons.length ? `<b class="small">Lessons marked “needs revision”</b><ul>${revisitLessons.map(l => `<li><a href="#/lesson/${l.key}">${l.number ? l.number + ". " : ""}${esc(l.title)}</a></li>`).join("")}</ul>` : ""}
        ${revisitLines.length ? `<b class="small">From your journal</b><ul>${revisitLines.slice(0, 30).map(r => `<li>${esc(r.text)} <a class="small muted" href="#/journal?day=${r.day}">${r.day}</a></li>`).join("")}</ul>` : ""}
        ${!revisitLessons.length && !revisitLines.length ? '<p class="small muted">Nothing to revisit yet. Mark lessons “needs revision” or add lines to “Concepts to revisit”.</p>' : ""}</div>
      <div class="card"><h3>History</h3>${entries.length ? `<ul class="clean">${entries.map(e => `<li style="padding:.3rem 0;border-bottom:1px solid var(--line)">
        <a href="#/journal?day=${e.day}"><b>${e.day}</b></a> ${e.minutes ? `<span class="pill">${e.minutes} min</span>` : ""}
        <div class="small muted">${esc((e.learned || e.understood || e.struggled || e.questions || e.projects || "").slice(0, 140))}</div></li>`).join("")}</ul>`
        : '<p class="small muted">Your past entries will appear here.</p>'}</div>
    </div>
  </div>`;
  const $ = s => el.querySelector(s);
  const fill = () => {
    FIELDS.forEach(([k]) => { $(`#j-${k}`).value = entry[k] || ""; });
    $("#j-minutes").value = entry.minutes || "";
    $("#day-title").textContent = day === todayISO() ? "Today" : new Date(day + "T12:00").toLocaleDateString(undefined, { weekday: "long", year: "numeric", month: "long", day: "numeric" });
    $("#state").textContent = entry.updated_at ? `Last saved ${entry.updated_at.replace("T", " ").slice(0, 16)}` : "Not written yet";
  };
  fill();
  let dirty = false;
  const save = async (quiet) => {
    const body = { minutes: +$("#j-minutes").value || 0 };
    FIELDS.forEach(([k]) => { body[k] = $(`#j-${k}`).value; });
    try {
      entry = await api(`/api/journal/${day}`, { method: "PUT", body });
      dirty = false;
      $("#state").textContent = "Saved ✓";
      if (!quiet) toast("Journal saved.", "good");
    } catch (e) { toast(e.message, "bad"); }
  };
  const auto = debounce(() => save(true), 1200);
  el.querySelectorAll("textarea, #j-minutes").forEach(t => t.addEventListener("input", () => { dirty = true; $("#state").textContent = "Saving…"; auto(); }));
  $("#save").onclick = () => save(false);
  const go = d => { location.hash = `#/journal?day=${d}`; };
  $("#day").onchange = e => e.target.value && go(e.target.value);
  $("#today").onclick = () => go(todayISO());
  const onKey = e => { if (e.key === "s" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); save(false); } };
  document.addEventListener("keydown", onKey);
  return () => { document.removeEventListener("keydown", onKey); if (dirty) save(true); };
}
