// Code editor: CodeMirror 5 when the CDN loaded, otherwise a plain textarea with Tab support.
import { esc, runProgram, TIMEOUT_MSG } from "./deps.js";

export function createEditor(host, value, { onChange, minLines = 10 } = {}) {
  host.classList.add("editor-box");
  if (window.CodeMirror) {
    const cm = window.CodeMirror(host, {
      value, mode: "python", lineNumbers: true, indentUnit: 4, tabSize: 4, indentWithTabs: false,
      matchBrackets: true, autoCloseBrackets: true, viewportMargin: Infinity,
      extraKeys: {
        Tab: c => c.somethingSelected() ? c.indentSelection("add") : c.replaceSelection("    ", "end"),
        "Shift-Tab": c => c.indentSelection("subtract"),
      },
    });
    if (onChange) cm.on("change", () => onChange(cm.getValue()));
    setTimeout(() => cm.refresh(), 0);
    return { get: () => cm.getValue(), set: v => cm.setValue(v), focus: () => cm.focus(), cm };
  }
  const ta = document.createElement("textarea");
  ta.className = "fallback";
  ta.spellcheck = false;
  ta.value = value;
  ta.rows = Math.max(minLines, value.split("\n").length + 2);
  ta.addEventListener("keydown", e => {
    if (e.key === "Tab") {
      e.preventDefault();
      const s = ta.selectionStart;
      ta.setRangeText("    ", s, ta.selectionEnd, "end");
      onChange && onChange(ta.value);
    }
  });
  if (onChange) ta.addEventListener("input", () => onChange(ta.value));
  host.appendChild(ta);
  return { get: () => ta.value, set: v => { ta.value = v; }, focus: () => ta.focus() };
}

// A small "code + input box + Run + output" widget used for examples and guided practice.
export function mountRunBox(host, { code, stdin = [], label = "Run" }) {
  host.innerHTML = `
    <div class="ed"></div>
    <div class="row" style="margin-top:.5rem">
      <button class="btn primary run">▶ ${esc(label)}</button>
      <label class="small muted">Input lines (one per input() call):</label>
    </div>
    <textarea class="stdin" rows="2" placeholder="Type answers for input(), one per line" style="min-height:2.4rem;margin-top:.3rem">${esc(stdin.join("\n"))}</textarea>
    <div class="output" hidden></div>`;
  const ed = createEditor(host.querySelector(".ed"), code, { minLines: 4 });
  const out = host.querySelector(".output");
  host.querySelector(".run").onclick = async () => {
    out.hidden = false;
    out.textContent = "Running… (the first run loads Python, which can take a few seconds)";
    const lines = host.querySelector(".stdin").value.split("\n").filter((l, i, a) => i < a.length - 1 || l !== "");
    try {
      const r = await runProgram(ed.get(), lines);
      if (r.timeout) out.innerHTML = `<span class="err">${esc(TIMEOUT_MSG)}</span>`;
      else if (r.crash) out.innerHTML = `<span class="err">${esc(r.crash)}</span>`;
      else out.innerHTML = esc(r.result.stdout || "") + (r.result.error ? `<span class="err">${esc(r.result.error)}</span>` : "") +
        (!r.result.stdout && !r.result.error ? '<span class="muted">(no output)</span>' : "");
    } catch (e) {
      out.innerHTML = `<span class="err">${esc(e.message)}</span>`;
    }
  };
  return ed;
}
