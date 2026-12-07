// App shell: hash router, theme, due-card badge.
import { api, esc, toast, setEngine, onStatus, applyTheme } from "./deps.js";
import { dashboardView } from "./views/dashboard.js";
import { libraryView } from "./views/library.js";
import { lessonView } from "./views/lesson.js";
import { practiceView, exerciseView } from "./views/practice.js";
import { reviewView } from "./views/review.js";
import { cardsView } from "./views/cards.js";
import { journalView } from "./views/journal.js";
import { roadmapView } from "./views/roadmap.js";
import { settingsView } from "./views/settings.js";

const routes = [
  [/^\/?$/, dashboardView, "dashboard"],
  [/^\/library$/, libraryView, "library"],
  [/^\/lesson\/([\w-]+)$/, lessonView, "library"],
  [/^\/practice$/, practiceView, "practice"],
  [/^\/practice\/([\w-]+)$/, exerciseView, "practice"],
  [/^\/review$/, reviewView, "review"],
  [/^\/cards$/, cardsView, "cards"],
  [/^\/journal$/, journalView, "journal"],
  [/^\/roadmap$/, roadmapView, "roadmap"],
  [/^\/settings$/, settingsView, "settings"],
];

const view = document.getElementById("view");
let cleanup = null;
let renderId = 0;

export async function refreshBadge() {
  try {
    const q = await api("/api/review/queue");
    const n = q.counts.learning + q.counts.review + q.counts.new;
    const b = document.getElementById("due-badge");
    b.hidden = n === 0;
    b.textContent = n;
  } catch { /* server offline: ignore */ }
}

async function render() {
  const id = ++renderId;
  const [path, qs] = (location.hash.slice(1) || "/").split("?");
  const params = new URLSearchParams(qs || "");
  if (cleanup) { try { cleanup(); } catch { } cleanup = null; }
  document.getElementById("sidebar").classList.remove("open");
  for (const [rx, fn, nav] of routes) {
    const m = path.match(rx);
    if (!m) continue;
    document.querySelectorAll("[data-nav]").forEach(a => a.classList.toggle("active", a.dataset.nav === nav));
    view.innerHTML = '<p class="muted">Loading…</p>';
    try {
      const r = await fn(view, ...m.slice(1), params);
      if (id !== renderId) { if (typeof r === "function") r(); return; }
      cleanup = typeof r === "function" ? r : null;
    } catch (e) {
      console.error(e);
      if (id === renderId) view.innerHTML = `<div class="card"><h2>Something went wrong</h2><p>${esc(e.message)}</p><p class="muted">Is the PyLearn server still running?</p></div>`;
    }
    view.focus({ preventScroll: true });
    window.scrollTo(0, 0);
    refreshBadge();
    return;
  }
  view.innerHTML = `<div class="card"><h2>Page not found</h2><p><a href="#/">Go to the dashboard</a></p></div>`;
}

document.getElementById("menu-btn").onclick = () => document.getElementById("sidebar").classList.toggle("open");
window.addEventListener("hashchange", render);

(async () => {
  try {
    const s = await api("/api/settings");
    applyTheme(s.theme);
    setEngine(s.engine);
    matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => applyTheme(s.theme));
  } catch (e) {
    toast("Can't reach the PyLearn server: " + e.message, "bad");
  }
  onStatus(st => {
    const f = document.getElementById("side-foot");
    f.textContent = { idle: "", loading: "Loading Python…", ready: "Python ready ✓", error: "Python failed to load" }[st] || "";
  });
  render();
})();
