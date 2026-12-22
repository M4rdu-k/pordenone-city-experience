import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");
const w = read("../worker/worker.patched.mjs");
const data = JSON.parse(read("../data/formazione.json"));

test("43 enti: indirizzo, telefono e sito https sempre presenti, email valida", () => {
  assert.equal(Object.keys(data).length, 43);
  for (const [id, e] of Object.entries(data)) {
    assert.ok(e.address, id);
    assert.match(e.phone, /^(0434 \d{5,7}|3\d\d \d{7})$/, id);
    assert.match(e.website, /^https?:\/\//, id);
    if (e.level) for (const l of ["it", "en", "de", "sl"]) assert.ok(e.description[l] && e.lat && e.name, id + l);
    for (const [t, u] of e.social || []) assert.ok(t && /^https:\/\/www\.(facebook|instagram|youtube)\.com\//.test(u), id);
    if (e.email) assert.match(e.email, /^[\w.-]+@[\w-]+(\.[\w-]+)+$/, id);
  }
});

test("Worker: stessi dati in elenco, mappa (server e client) e schede", () => {
  assert.deepEqual(JSON.parse(w.match(/^const __SCH = (.*);$/m)[1]), data);
  assert.equal(w.split(", ...__SCHX(a2.osm)").length - 1, 2);
  assert.equal(w.split(".default.concat(__SCHN()).sort(").length - 1, 3);
  assert.ok(w.includes(",...__SCHX(e.osm)") && w.includes('"globalThis.__SCH="'));
  const gp = JSON.parse(w.match(/^const __GP_DATA = (.*);$/m)[1]).places.filter((p) => p.c === "Ente di formazione");
  assert.equal(gp.length, 43);
  for (const p of gp) assert.deepEqual([p.a, p.t, p.w], [data[p.o].address, data[p.o].phone, data[p.o].website], p.id);
});

test("Scuole e circoli: il Worker contiene i dati correnti", () => {
  assert.deepEqual(JSON.parse(w.match(/^const __SCL_DATA = (.*);$/m)[1]), JSON.parse(read("../data/scuole.json")));
});

test("scheda di una scuola: contatti, social e descrizione", () => {
  const gp = new Function("__GP_DATA", "__GP_CSS", read("../tools/gap-layer.js") + "; return __gpContent;")(JSON.parse(read("../data/pages.json")), "");
  const h = gp("/it/mappa/isis-zanussi", []).main;
  for (const k of ["Via Molinari 46/A", 'href="tel:0434365447"', "mailto:pnis00900p@istruzione.it", "instagram.com/itimodazanussi", "sistema moda"]) assert.ok(h.includes(k), k);
});

test("copia statica: include il motore della mappa in /vendor", () => {
  const re = new RegExp(read("../tools/static/mirror.mjs").match(/const ASSET_RE = \/(.*)\/gi;/)[1], "gi");
  assert.deepEqual('setWorkerUrl("/vendor/maplibre-gl-worker.mjs")'.match(re), ["/vendor/maplibre-gl-worker.mjs"]);
  assert.ok(read("../tools/static/mirror.mjs").includes('"/vendor/*.mjs", "  content-type: text/javascript"'));
});
