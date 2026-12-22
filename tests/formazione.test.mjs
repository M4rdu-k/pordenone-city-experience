import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");
const w = read("../worker/worker.patched.mjs");
const data = JSON.parse(read("../data/formazione.json"));

test("33 enti: indirizzo, telefono e sito https sempre presenti, email valida", () => {
  assert.equal(Object.keys(data).length, 33);
  for (const [id, e] of Object.entries(data)) {
    assert.ok(e.address, id);
    assert.match(e.phone, /^0434 \d{5,7}$/, id);
    assert.match(e.website, /^https:\/\//, id);
    if (e.email) assert.match(e.email, /^[\w.-]+@[\w-]+(\.[\w-]+)+$/, id);
  }
});

test("Worker: stessi dati in elenco, mappa (server e client) e schede", () => {
  assert.deepEqual(JSON.parse(w.match(/^const __SCH = (.*);$/m)[1]), data);
  assert.equal(w.split(", ...__SCHX(a2.osm)").length - 1, 2);
  assert.ok(w.includes(",...__SCHX(e.osm)") && w.includes('"globalThis.__SCH="'));
  const gp = JSON.parse(w.match(/^const __GP_DATA = (.*);$/m)[1]).places.filter((p) => p.c === "Ente di formazione");
  assert.equal(gp.length, 33);
  for (const p of gp) assert.deepEqual([p.a, p.t, p.w], [data[p.o].address, data[p.o].phone, data[p.o].website], p.id);
});

test("Scuole e circoli: il Worker contiene i dati correnti", () => {
  assert.deepEqual(JSON.parse(w.match(/^const __SCL_DATA = (.*);$/m)[1]), JSON.parse(read("../data/scuole.json")));
});
