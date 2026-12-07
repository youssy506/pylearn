import { api, esc, toast, bar, fmtMin, levelBadges, STATUS_LABEL, STATUS_CLASS } from "../deps.js";

const TRACKS = { python: "Python", software: "Software dev", cs: "Computer science", dsa: "DSA / interviews", security: "Cybersecurity", ai: "AI & LLMs", other: "Other" };

function row(l) {
  const p = l.progress;
  const contentPill = l.content_status === "complete" ? "" :
    l.content_status === "custom" ? `<span class="pill accent">${l.kind === "resource" ? "resource" : "my lesson"}</span>` :
      `<span class="pill warn" title="Transcript not available yet, so lesson content hasn't been written">content pending</span>`;
  return `<a class="lesson-row" href="#/lesson/${l.key}">
    <span class="n">${l.number ?? "★"}</span>
    <span><span class="t">${esc(l.title)}</span> ${contentPill}
      <div class="small muted">${l.duration ? fmtMin(l.duration) + " · " : ""}${l.objectives ? esc(l.objectives.slice(0, 2).join(" · ")) : esc((l.summary || "").slice(0, 120))}</div>
      <div style="max-width:320px;margin-top:.3rem">${bar(p.progress, p.progress >= 1 ? "good" : "")}</div></span>
    <span class="row" style="justify-content:flex-end"><span class="pill ${STATUS_CLASS[p.status]}">${STATUS_LABEL[p.status]}</span>${levelBadges(p)}</span>
  </a>`;
}

export async function libraryView(el, params) {
  const data = await api("/api/lessons");
  const all = data.lessons;
  const modules = [];
  for (const l of all) if (l.module && !modules.find(m => m.id === l.module)) modules.push({ id: l.module, title: l.module_title });
  el.innerHTML = `
  <div class="page-head"><div><h1>Lesson Library</h1>
    <div class="muted">${data.counts.videos} playlist videos · ${data.counts.complete} with full content · <a href="${esc(data.playlist)}" target="_blank" rel="noopener">open playlist on YouTube</a></div></div>
    <button class="btn" id="add-btn">＋ Add lesson or resource</button></div>
  <div class="card row" style="gap:.5rem">
    <input type="search" id="q" placeholder="Search titles, concepts, syntax…" style="flex:1;min-width:220px" value="${esc(params.get("q") || "")}">
    <select id="f-status"><option value="">Any status</option>${Object.entries(STATUS_LABEL).map(([k, v]) => `<option value="${k}">${v}</option>`).join("")}</select>
    <select id="f-content"><option value="">All content</option><option value="complete">Content ready</option><option value="pending">Content pending</option><option value="custom">My lessons & resources</option></select>
    <select id="f-module"><option value="">All modules</option>${modules.map(m => `<option value="${m.id}">${esc(m.title)}</option>`).join("")}</select>
  </div>
  <div id="add-form" class="card" hidden>
    <h3>Add your own lesson or resource</h3>
    <p class="small muted">Use this for videos, articles, courses or books outside the playlist. You can track it, take notes, explain it in your own words and attach your own flashcards.</p>
    <div class="grid g2">
      <div><label class="field">Title</label><input type="text" id="c-title" style="width:100%" maxlength="300"></div>
      <div><label class="field">Link <span class="muted">(optional)</span></label><input type="url" id="c-url" style="width:100%" placeholder="https://…"></div>
      <div><label class="field">Type</label><select id="c-kind"><option value="lesson">Lesson (something to learn)</option><option value="resource">Resource (reference)</option></select></div>
      <div><label class="field">Track</label><select id="c-track">${Object.entries(TRACKS).map(([k, v]) => `<option value="${k}">${v}</option>`).join("")}</select></div>
    </div>
    <label class="field">Description / what you want to learn</label><textarea id="c-desc"></textarea>
    <div class="row" style="margin-top:.6rem"><button class="btn primary" id="c-save">Add</button><button class="btn ghost" id="c-cancel">Cancel</button></div>
  </div>
  <div id="list"></div>`;

  const $ = s => el.querySelector(s);
  if (params.get("content")) $("#f-content").value = params.get("content");
  if (params.get("module")) $("#f-module").value = params.get("module");
  if (params.get("status")) $("#f-status").value = params.get("status");

  const draw = () => {
    const q = $("#q").value.trim().toLowerCase();
    const st = $("#f-status").value, ct = $("#f-content").value, mod = $("#f-module").value;
    const words = q.split(/\s+/).filter(Boolean);
    const shown = all.filter(l => {
      if (st && l.progress.status !== st) return false;
      if (ct === "complete" && l.content_status !== "complete") return false;
      if (ct === "pending" && !["pending", "transcript-only"].includes(l.content_status)) return false;
      if (ct === "custom" && l.content_status !== "custom") return false;
      if (mod && l.module !== mod) return false;
      if (words.length) {
        const hay = `${l.number ?? ""} ${l.title} ${l.search || ""}`.toLowerCase();
        return words.every(w => hay.includes(w));
      }
      return true;
    });
    if (!shown.length) { $("#list").innerHTML = '<div class="empty">No lessons match these filters.</div>'; return; }
    let html = "", cur = null;
    for (const l of shown) {
      const group = l.module_title || (l.content_status === "custom" ? "My lessons & resources" : "Other");
      if (group !== cur) {
        const inGroup = shown.filter(x => (x.module_title || (x.content_status === "custom" ? "My lessons & resources" : "Other")) === group);
        const watched = inGroup.filter(x => x.progress.watched).length;
        html += `${cur ? "</div>" : ""}<div class="module-head"><h2>${esc(group)}</h2><span class="small muted">${watched}/${inGroup.length} watched</span></div><div class="card" style="padding:.2rem .6rem">`;
        cur = group;
      }
      html += row(l);
    }
    $("#list").innerHTML = html + "</div>";
  };
  ["#q", "#f-status", "#f-content", "#f-module"].forEach(s => $(s).addEventListener("input", draw));
  draw();

  $("#add-btn").onclick = () => { $("#add-form").hidden = false; $("#c-title").focus(); };
  $("#c-cancel").onclick = () => { $("#add-form").hidden = true; };
  $("#c-save").onclick = async () => {
    try {
      const item = await api("/api/custom", { method: "POST", body: {
        title: $("#c-title").value, url: $("#c-url").value, kind: $("#c-kind").value,
        track: $("#c-track").value, description: $("#c-desc").value } });
      toast("Added.", "good");
      location.hash = `#/lesson/c${item.id}`;
    } catch (e) { toast(e.message, "bad"); }
  };
}
