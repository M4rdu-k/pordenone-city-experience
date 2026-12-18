import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const d = JSON.parse(readFileSync(new URL("../data/fvg-events.json", import.meta.url), "utf8"));
test("archivio FVG: voci valide, https, date ISO", () => {
  assert.ok(d.ev.length > 0 && d.ev.length <= 600);
  for (const e of d.ev) { assert.ok(e.t); assert.match(e.u, /^https:\/\//); assert.match(e.d, /^\d{4}-\d{2}-\d{2}$/); }
});
test("worker legge l'archivio KV fvg-events prima delle fonti live", () => {
  assert.match(w, /EVENTS\.get\("fvg-events", "json"\)/);
  assert.ok(w.indexOf("const kv = await __fvgKv();") > 0);
});
