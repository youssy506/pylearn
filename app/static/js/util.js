// Shared helpers: API calls, escaping, a small Markdown renderer, Python highlighting, toasts, modal.

export async function api(path, { method = "GET", body } = {}) {
  const opts = { method, headers: {} };
  if (method !== "GET") opts.headers["X-PyLearn"] = "1";
  if (body !== undefined) {
    opts.headers["Content-Type"] = "application/json";
    opts.body = JSON.stringify(body);
  }
  const res = await fetch(path, opts);
  const text = await res.text();
  let data;
  try { data = text ? JSON.parse(text) : null; } catch { data = text; }
  if (!res.ok) throw new Error((data && data.error) || `${res.status} ${res.statusText}`);
  return data;
}

const contentCache = new Map();
export async function lessonContent(n) {
  const key = String(n).padStart(3, "0");
  if (!contentCache.has(key)) {
    contentCache.set(key, fetch(`/content/lessons/${key}.json`).then(r => {
      if (!r.ok) throw new Error("lesson content not found");
      return r.json();
    }));
  }
  return contentCache.get(key);
}

export const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

// ---------------------------------------------------------------- Python highlighting
const KW = new Set("False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield match case".split(" "));
const BUILTINS = new Set("print input int float str bool len range list dict set tuple type round abs min max sum sorted enumerate zip open isinstance super map filter any all reversed format chr ord id help".split(" "));
const TOKEN = /(#[^\n]*)|("""[\s\S]*?"""|'''[\s\S]*?'''|[rRbBfF]{0,2}"(?:\\.|[^"\\\n])*"|[rRbBfF]{0,2}'(?:\\.|[^'\\\n])*')|(\b\d+(?:\.\d+)?(?:e[+-]?\d+)?\b)|([A-Za-z_]\w*)/g;
export function highlight(code) {
  let out = "", last = 0, m;
  TOKEN.lastIndex = 0;
  while ((m = TOKEN.exec(code))) {
    out += esc(code.slice(last, m.index));
    const [t, com, str, num, word] = m;
    if (com) out += `<span class="tok-com">${esc(t)}</span>`;
    else if (str) out += `<span class="tok-str">${esc(t)}</span>`;
    else if (num) out += `<span class="tok-num">${esc(t)}</span>`;
    else if (KW.has(word)) out += `<span class="tok-kw">${esc(t)}</span>`;
    else if (BUILTINS.has(word)) out += `<span class="tok-fn">${esc(t)}</span>`;
    else out += esc(t);
    last = m.index + t.length;
  }
  return out + esc(code.slice(last));
}
export const codeBlock = (code, lang = "python") =>
  `<pre><code>${lang === "python" ? highlight(code) : esc(code)}</code></pre>`;

// ---------------------------------------------------------------- Markdown (the subset our content uses)
function inline(s) {
  return s.split(/(`[^`]+`)/).map(part => {
    if (part.startsWith("`") && part.endsWith("`") && part.length > 1) return `<code>${esc(part.slice(1, -1))}</code>`;
    let t = esc(part);
    t = t.replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
    t = t.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
    t = t.replace(/(^|[\s(])\*([^*\s][^*]*?)\*(?=[\s).,:;!?]|$)/g, "$1<em>$2</em>");
    return t;
  }).join("");
}
export function md(src) {
  if (!src) return "";
  const lines = String(src).replace(/\r/g, "").split("\n");
  const out = [];
  let i = 0;
  while (i < lines.length) {
    const line = lines[i];
    if (/^```/.test(line)) {
      const buf = []; i++;
      while (i < lines.length && !/^```/.test(lines[i])) buf.push(lines[i++]);
      i++; out.push(codeBlock(buf.join("\n"))); continue;
    }
    if (/^( {4}|\t)/.test(line)) {
      const buf = [];
      while (i < lines.length && (/^( {4}|\t)/.test(lines[i]) || (lines[i].trim() === "" && /^( {4}|\t)/.test(lines[i + 1] || "")))) {
        buf.push(lines[i].replace(/^( {4}|\t)/, "")); i++;
      }
      out.push(`<pre><code>${esc(buf.join("\n"))}</code></pre>`); continue;
    }
    if (/^#{1,4} /.test(line)) {
      const lvl = line.match(/^#+/)[0].length + 2;
      out.push(`<h${lvl}>${inline(line.replace(/^#+ /, ""))}</h${lvl}>`); i++; continue;
    }
    if (/^\s*([-*]|\d+\.) /.test(line)) {
      const ordered = /^\s*\d+\./.test(line);
      const items = [];
      while (i < lines.length && /^\s*([-*]|\d+\.) /.test(lines[i])) {
        let item = lines[i].replace(/^\s*([-*]|\d+\.) /, ""); i++;
        while (i < lines.length && /^ {2,3}\S/.test(lines[i])) item += " " + lines[i++].trim();
        items.push(`<li>${inline(item)}</li>`);
      }
      out.push(ordered ? `<ol>${items.join("")}</ol>` : `<ul>${items.join("")}</ul>`); continue;
    }
    if (line.trim() === "") { i++; continue; }
    const buf = [];
    while (i < lines.length && lines[i].trim() !== "" && !/^(```|#{1,4} |\s*([-*]|\d+\.) | {4}|\t)/.test(lines[i])) buf.push(lines[i++]);
    out.push(`<p>${inline(buf.join("\n")).replace(/\n/g, " ")}</p>`);
  }
  return out.join("\n");
}

// ---------------------------------------------------------------- UI helpers
export function toast(msg, kind = "") {
  const el = document.createElement("div");
  el.className = `toast ${kind}`;
  el.textContent = msg;
  document.getElementById("toasts").appendChild(el);
  setTimeout(() => el.remove(), kind === "bad" ? 6000 : 3200);
}

export function modal(html) {
  const m = document.getElementById("modal");
  m.querySelector(".modal-body").innerHTML = html;
  m.hidden = false;
  const close = () => { m.hidden = true; document.removeEventListener("keydown", onKey); };
  const onKey = e => { if (e.key === "Escape") close(); };
  m.querySelector(".modal-close").onclick = close;
  m.onclick = e => { if (e.target === m) close(); };
  document.addEventListener("keydown", onKey);
  return { el: m.querySelector(".modal-body"), close };
}

export const pct = x => `${Math.round((x || 0) * 100)}%`;
export const bar = (x, cls = "") => `<div class="bar ${cls}"><span style="width:${Math.min(100, Math.max(0, (x || 0) * 100)).toFixed(1)}%"></span></div>`;
export const todayISO = () => { const d = new Date(); d.setMinutes(d.getMinutes() - d.getTimezoneOffset()); return d.toISOString().slice(0, 10); };
export function fmtDuration(sec) {
  if (sec < 3600) return `${Math.max(1, Math.round(sec / 60))}m`;
  if (sec < 86400) return `${Math.round(sec / 3600)}h`;
  const d = sec / 86400;
  if (d < 31) return `${Math.round(d)}d`;
  if (d < 365) return `${(d / 30).toFixed(1).replace(/\.0$/, "")}mo`;
  return `${(d / 365).toFixed(1).replace(/\.0$/, "")}y`;
}
export const fmtMin = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
export const STATUS_LABEL = { not_started: "Not started", in_progress: "In progress", completed: "Completed", needs_revision: "Needs revision" };
export const STATUS_CLASS = { not_started: "", in_progress: "accent", completed: "good", needs_revision: "warn" };
export const LEVEL_LABEL = { beginner: "Beginner", intermediate: "Intermediate", problem: "Problem-solving", challenge: "Challenge" };
export function levelBadges(p) {
  const on = (b, letter, title) => `<span class="${b ? "on" : ""}" title="${title}: ${b ? "yes" : "not yet"}">${letter}</span>`;
  return `<span class="lv">${on(p.watched, "W", "Watched")}${on(p.practised, "P", "Practised: all exercises passed")}${on(p.retained, "R", "Retained: 80% of cards stable ≥ 7 days")}${on(p.mastered, "M", "Mastered: clean passes + retention + own explanation")}</span>`;
}
export function debounce(fn, ms) { let t; return (...a) => { clearTimeout(t); t = setTimeout(() => fn(...a), ms); }; }

export function applyTheme(theme) {
  const dark = theme === "dark" || (theme === "auto" && matchMedia("(prefers-color-scheme: dark)").matches);
  document.documentElement.dataset.theme = dark ? "dark" : "light";
}
