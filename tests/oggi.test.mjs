import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const js = readFileSync(new URL("../tools/oggi-client.js", import.meta.url), "utf8");
const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
test("fascia Oggi: sintassi valida, solo home, Open-Meteo senza chiave", () => {
  new Function(js);
  assert.ok(js.includes("api.open-meteo.com/v1/forecast") && js.includes("latitude=45.9568"));
  assert.ok(!/api[_-]?key|appid/i.test(js));
  assert.ok(js.includes("^\\/(it|en|de|sl)\\/?$"));
});
test("fascia Oggi: niente innerHTML (XSS), link solo https, ARIA e 4 lingue", () => {
  assert.ok(!/innerHTML/.test(js));
  assert.ok(js.includes("^https:"));
  assert.ok(js.includes("lnum"));
  for (const k of ["aria-labelledby", "aria-label", "it:", "en:", "de:", "sl:"]) assert.ok(js.includes(k), k);
});
test("fascia Oggi: inclusa nel Worker", () => {
  assert.equal((w.match(/const __OGGI_JS = /g) || []).length, 1);
  assert.ok(w.includes("__REV_JS2 + __OGGI_JS"));
});
test("fascia Oggi: eventi in regione (5, Vedi tutti, API FVG)", () => {
  assert.ok(js.includes("/api/fvg-eventi") && js.includes("slice(0, 5)") && js.includes("regAll"));
  assert.ok(js.includes("#eventi"));
  assert.ok(w.includes("__fvgEventiApi") && w.includes('"/api/fvg-eventi"'));
  assert.equal((w.match(/\/\*pce-reg\*\//g) || []).length, 1);
});

test("riquadro Oggi: «Programmati oggi» in 4 lingue, mai «In corso adesso»", () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const t of ["Programmati oggi", "Scheduled today", "Heute im Programm", "Danes na sporedu"]) assert.ok(js.includes(t) && w.includes(t), t);
  for (const t of ["In corso adesso", "Happening now", "Jetzt aktuell", "Trenutno poteka"]) assert.ok(!js.includes(t) && !w.includes(t), t);
});

test("riquadro Oggi: spazio riservato alle due liste (niente scatto di layout)", () => {
  for (const c of ["pce-oggi__now", "pce-oggi__next"]) assert.ok(js.includes(`.${c}{min-height:`) && w.includes(c), c);
});
