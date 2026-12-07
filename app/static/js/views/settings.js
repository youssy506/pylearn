import { api, esc, toast, applyTheme, setEngine } from "../deps.js";

export async function settingsView(el) {
  const s = await api("/api/settings");
  const { items } = await api("/api/custom");
  el.innerHTML = `
  <div class="page-head"><h1>Settings & Data</h1></div>
  <div class="grid g2">
    <div class="card"><h2>Learning</h2>
      <label class="field" for="goal">Daily video goal</label><input type="number" id="goal" min="0" max="500" value="${s.daily_video_goal}" style="width:7rem">
      <label class="field" for="newc">New flashcards per day <span class="muted">(reviews of older cards are never limited)</span></label><input type="number" id="newc" min="0" max="500" value="${s.new_cards_per_day}" style="width:7rem">
      <label class="field" for="ret">Desired retention <span class="muted">(0.70–0.97; higher means more frequent reviews)</span></label><input type="number" id="ret" min="0.7" max="0.97" step="0.01" value="${s.desired_retention}" style="width:7rem">
      <label class="field" for="theme">Theme</label><select id="theme">${["auto", "light", "dark"].map(t => `<option ${s.theme === t ? "selected" : ""}>${t}</option>`).join("")}</select>
      <label class="field" for="engine">Code execution</label>
      <select id="engine"><option value="pyodide" ${s.engine === "pyodide" ? "selected" : ""}>In the browser (Pyodide, sandboxed): recommended</option>
        <option value="local" ${s.engine === "local" ? "selected" : ""}>Local Python via the server (works offline)</option></select>
      <p class="small muted">The browser engine runs your code in WebAssembly inside a Web Worker: no access to your files, and it's stopped after 10 seconds.
        The local engine runs it with your installed Python in a separate process with a 10-second limit; use it if the Pyodide download is blocked or you're offline.</p>
      <button class="btn primary" id="save">Save settings</button></div>
    <div>
      <div class="card"><h2>Export & backup</h2>
        <p class="small">Everything you do is saved in <code>data/learning.db</code> next to the app. Export a full backup regularly.</p>
        <div class="row"><a class="btn" href="/api/export">⬇ Full backup (JSON)</a><a class="btn" href="/api/export/cards.csv">⬇ Flashcards (CSV)</a></div>
        <h3>Restore from backup</h3>
        <p class="small muted">Replaces ALL current progress with the backup's contents.</p>
        <input type="file" id="imp" accept=".json,application/json"></div>
      <div class="card"><h2>Notebooks</h2>
        <p class="small">Each lesson with content has a Jupyter notebook in <code>notebooks/python/</code> (also downloadable from the lesson page).
        Open the folder in VS Code (Jupyter extension) or run <code>jupyter lab notebooks/python</code>. Exercise checks run your file in a separate Python process with a time limit.</p></div>
      <div class="card"><h2>My lessons & resources</h2>${items.length ? `<ul>${items.map(i => `<li><a href="#/lesson/c${i.id}">${esc(i.title)}</a> <span class="small muted">${i.kind} · ${i.track}</span></li>`).join("")}</ul>` : '<p class="small muted">None yet.</p>'}
        <a class="btn small" href="#/library">Add one in the library</a></div>
    </div>
  </div>`;
  const $ = q => el.querySelector(q);
  $("#theme").onchange = e => applyTheme(e.target.value);
  $("#save").onclick = async () => {
    try {
      const r = await api("/api/settings", { method: "PUT", body: { daily_video_goal: +$("#goal").value, new_cards_per_day: +$("#newc").value,
        desired_retention: +$("#ret").value, theme: $("#theme").value, engine: $("#engine").value } });
      applyTheme(r.theme); setEngine(r.engine);
      toast("Settings saved.", "good");
    } catch (e) { toast(e.message, "bad"); }
  };
  $("#imp").onchange = async e => {
    const f = e.target.files[0];
    if (!f) return;
    let data;
    try { data = JSON.parse(await f.text()); } catch { toast("That file isn't valid JSON.", "bad"); return; }
    const when = data.exported_at ? ` exported ${data.exported_at.replace("T", " ")}` : "";
    if (!confirm(`Replace all current progress with “${f.name}”${when}? Your current data will be overwritten.`)) { e.target.value = ""; return; }
    try {
      const r = await api("/api/import", { method: "POST", body: data });
      toast(`Restored: ${r.imported.reviews} reviews, ${r.imported.lesson_progress} lessons, ${r.imported.journal} journal entries.`, "good");
    } catch (err) { toast(err.message, "bad"); }
    e.target.value = "";
  };
}
