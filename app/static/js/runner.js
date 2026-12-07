// Runs Python code either in the Pyodide worker (default, sandboxed in the browser)
// or through the local server's subprocess runner (Settings → engine: local).
import { api } from "./util.js";

let worker = null, ready = null, seq = 0;
const pending = new Map();
let engine = "pyodide";
const listeners = new Set();
let status = "idle";  // idle | loading | ready | error

export const setEngine = e => { engine = e; };
export const getEngine = () => engine;
export const onStatus = fn => { listeners.add(fn); fn(status); return () => listeners.delete(fn); };
const setStatus = s => { status = s; listeners.forEach(fn => fn(s)); };

function startWorker() {
  worker = new Worker("/js/pyworker.js");
  setStatus("loading");
  ready = new Promise((resolve, reject) => {
    const t = setTimeout(() => reject(new Error("Python took too long to load (check your internet connection, or switch to the local engine in Settings).")), 120000);
    worker.addEventListener("message", e => {
      if (e.data.type === "ready") { clearTimeout(t); setStatus("ready"); resolve(); }
      if (e.data.type === "init-error") { clearTimeout(t); setStatus("error"); reject(new Error("Could not load Python in the browser: " + e.data.error)); }
    });
  });
  worker.onmessage = e => {
    if (e.data.type !== "result") return;
    const p = pending.get(e.data.id);
    if (!p) return;
    pending.delete(e.data.id);
    clearTimeout(p.timer);
    p.resolve(e.data);
  };
  worker.onerror = () => setStatus("error");
  ready.catch(() => { worker && worker.terminate(); worker = null; });
}

function killWorker() {
  if (worker) worker.terminate();
  worker = null;
  for (const p of pending.values()) { clearTimeout(p.timer); p.resolve({ timeout: true }); }
  pending.clear();
  setStatus("idle");
}

export function warmUp() {
  if (engine === "pyodide" && !worker) startWorker();
}

async function viaWorker(msg, timeoutMs) {
  if (!worker) startWorker();
  await ready;
  const id = ++seq;
  return new Promise(resolve => {
    const timer = setTimeout(() => { pending.delete(id); killWorker(); resolve({ timeout: true }); }, timeoutMs);
    pending.set(id, { resolve, timer });
    worker.postMessage({ id, ...msg });
  });
}

// Returns {result} | {timeout:true} | {crash:"..."}
export async function runTests(code, tests, timeoutMs = 10000) {
  if (engine === "local") return api("/api/run", { method: "POST", body: { mode: "tests", code, tests, timeout: Math.ceil(timeoutMs / 1000) } });
  return viaWorker({ mode: "tests", code, tests }, timeoutMs);
}

export async function runProgram(code, stdin, timeoutMs = 10000) {
  if (engine === "local") return api("/api/run", { method: "POST", body: { mode: "run", code, stdin, timeout: Math.ceil(timeoutMs / 1000) } });
  return viaWorker({ mode: "run", code, stdin }, timeoutMs);
}

export const TIMEOUT_MSG = "Your program was still running after 10 seconds, so it was stopped. Common causes: a while-loop whose condition never becomes False, or a loop that keeps asking for input() after all the provided input lines were used.";
