import { api, esc, toast, pct, bar } from "../deps.js";

export async function roadmapView(el) {
  const [rm, settings] = await Promise.all([api("/api/roadmap"), api("/api/settings")]);
  const kindIcon = { course: "🎓", video: "▶", reading: "📖", practice: "🛠", repo: "⌥", paper: "📄" };
  el.innerHTML = `
  <div class="page-head"><div><h1>Roadmap</h1><div class="muted">Five phases from Python beginner to CS, cybersecurity and AI/LLM foundations · overall ${pct(rm.overall)}</div></div></div>
  <details class="card"><summary>How this plan works (method adapted from Coding Interview University)</summary>
    <p class="small">The study method borrows ideas from <a href="${esc(rm.ciu_url)}" target="_blank" rel="noopener">Coding Interview University</a>.
    It adapts them rather than copying the list: Python first, then CS fundamentals and interview DSA as separate tracks, then security and AI.</p>
    <div class="grid g2">${rm.method.map(m => `<div><b>${esc(m.title)}</b><p class="small">${esc(m.text)}</p><p class="small muted">${esc(m.source)}</p></div>`).join("")}</div></details>
  ${rm.phases.map(ph => `
  <details class="card phase ${ph.unlocked ? "" : "locked"}" ${ph.unlocked && ph.progress < 1 ? "open" : ""}>
    <summary><span style="font-size:1.4rem">${ph.unlocked ? (ph.progress >= 1 ? "✅" : "📘") : "🔒"}</span>
      <span style="flex:1"><b>Phase ${ph.number}: ${esc(ph.title)}</b><div style="max-width:420px;margin-top:.3rem">${bar(ph.progress, ph.progress >= 1 ? "good" : "")}</div></span>
      <span class="small muted">${pct(ph.progress)}</span></summary>
    <p>${esc(ph.summary)}</p>
    ${!ph.unlocked ? `<div class="notice small">Locked: complete the previous phase's milestones first. You can preview everything here.
      <button class="btn small" data-unlock="${ph.id}" style="margin-left:.5rem">Unlock early</button></div>` : ""}
    ${ph.unlocked_by_override ? `<div class="notice info small">Unlocked early by you. <button class="btn small" data-relock="${ph.id}">Re-lock</button></div>` : ""}
    <div class="grid g2"><div><h3>Prerequisites</h3><ul>${ph.prerequisites.map(p => `<li>${esc(p)}</li>`).join("")}</ul></div>
      <div><h3>Objectives</h3><ul>${ph.objectives.map(o => `<li>${esc(o)}</li>`).join("")}</ul></div></div>
    <h3>Modules</h3>
    ${ph.modules.map(m => `<div class="check-row ${m.auto ? "auto" : ""}">
      <input type="checkbox" ${m.done ? "checked" : ""} ${m.auto || !ph.unlocked ? "disabled" : ""} data-item="${m.id}" title="${m.auto ? "Tracked automatically from your lesson progress" : "Tick when you've finished this module"}">
      <div style="flex:1"><b>${esc(m.title)}</b>${m.track === "dsa" ? ' <span class="pill accent">Interview DSA track</span>' : m.track === "cs" ? ' <span class="pill">General CS track</span>' : ""}
        ${m.auto ? `<div class="row small"><span class="muted">${m.lessons_watched}/${m.lessons_total} videos watched · ${pct(m.progress)}</span>
          <a href="#/library?module=${m.id}">open lessons ${m.lessons[0]}–${m.lessons[m.lessons.length - 1]} →</a></div>` : ""}
        <div class="small muted">${m.topics.map(esc).join(" · ")}</div>
        ${m.exercises.length ? `<div class="small">Practice: ${m.exercises.map(esc).join("; ")}</div>` : ""}
        ${m.resources.length ? `<div class="small">${m.resources.map(r => `${kindIcon[r.kind] || "•"} <a href="${esc(r.url)}" target="_blank" rel="noopener">${esc(r.title)}</a>`).join(" &nbsp; ")}</div>` : ""}
      </div></div>`).join("")}
    <h3>Milestones</h3>
    ${ph.milestones.map(ms => `<div class="check-row ${ms.auto ? "auto" : ""}"><input type="checkbox" ${ms.done ? "checked" : ""} ${ms.auto || !ph.unlocked ? "disabled" : ""} data-item="${ms.id}">
      <div><span>${esc(ms.text)}</span>${ms.auto ? `<div class="small muted">Measured automatically: ${esc(ms.detail || "")}</div>` : ""}</div></div>`).join("")}
    <h3>Projects</h3>
    ${ph.projects.map(pj => `<div class="check-row"><input type="checkbox" ${pj.done ? "checked" : ""} ${!ph.unlocked ? "disabled" : ""} data-item="${pj.id}">
      <div><b>${esc(pj.title)}</b> <span class="small muted">${pj.skills.map(esc).join(", ")}</span><div class="small">${esc(pj.description)}</div></div></div>`).join("")}
    ${ph.id === "p4" ? `<div class="notice small"><b>Ethics & law:</b> only test systems you own or have explicit written permission to test, such as intentionally vulnerable labs and CTF platforms. Unauthorised scanning or exploitation is illegal in most countries.</div>` : ""}
  </details>`).join("")}`;

  el.querySelectorAll("input[data-item]").forEach(cb => cb.onchange = async () => {
    try { await api(`/api/roadmap/item/${cb.dataset.item}`, { method: "PUT", body: { done: cb.checked } }); toast(cb.checked ? "Ticked ✓" : "Unticked"); roadmapView(el); }
    catch (e) { toast(e.message, "bad"); cb.checked = !cb.checked; }
  });
  el.querySelectorAll("[data-unlock]").forEach(b => b.onclick = async e => {
    e.preventDefault();
    if (!confirm("Unlock this phase before finishing the previous milestones? Fundamentals first is recommended, but it's your call.")) return;
    await api("/api/settings", { method: "PUT", body: { unlocked_phases: [...new Set([...settings.unlocked_phases, b.dataset.unlock])] } });
    roadmapView(el);
  });
  el.querySelectorAll("[data-relock]").forEach(b => b.onclick = async e => {
    e.preventDefault();
    await api("/api/settings", { method: "PUT", body: { unlocked_phases: settings.unlocked_phases.filter(x => x !== b.dataset.relock) } });
    roadmapView(el);
  });
}
