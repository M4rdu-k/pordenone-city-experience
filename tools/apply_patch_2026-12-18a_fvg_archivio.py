#!/usr/bin/env python3
"""Sezione eventi FVG: legge prima l'archivio KV 'fvg-events' (aggiornato ogni giorno), poi Turismo FVG/ERT. Idempotente."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
def rep(a, b):
    global s
    if b in s: return
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)
rep('''async function __fvgEvents() {
  const now = Date.now(), W = 7 * 864e5;
''', '''let __fvgKvMem = null;
async function __fvgKv() {
  const now = Date.now();
  if (__fvgKvMem && now - __fvgKvMem.at < 3e5) return __fvgKvMem.v;
  let v = null;
  try {
    const d = __snapEnv && __snapEnv.EVENTS ? await __snapEnv.EVENTS.get("fvg-events", "json") : null;
    const today = new Date().toISOString().slice(0, 10);
    const ev = d && Array.isArray(d.ev) ? d.ev.filter((e) => e && e.t && e.u && /^https:\\/\\//.test(e.u) && /^\\d{4}-\\d{2}-\\d{2}$/.test(e.d) && e.d >= today) : [];
    if (ev.length) v = { t: now, live: true, updated: d.updated || new Date(now).toISOString(), ev };
  } catch (e) { }
  __fvgKvMem = { at: now, v };
  return v;
}
async function __fvgEvents() {
  const kv = await __fvgKv();
  if (kv) return kv;
  const now = Date.now(), W = 7 * 864e5;
''')
rep('const __BUILD_ID = "1796280972"', 'const __BUILD_ID = "1796280973"')
W.write_text(s, encoding="utf-8")
print("ok")
