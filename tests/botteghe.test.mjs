import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");
const w = read("../worker/worker.patched.mjs");
const data = JSON.parse(read("../data/botteghe.json"));
const L = ["it", "en", "de", "sl"];

test("dati: id univoci, categoria valida, telefoni, link https e 4 lingue", () => {
  assert.equal(new Set(data.items.map((e) => e.id)).size, data.items.length);
  for (const e of data.items) {
    assert.ok(data.cats[e.category], e.id);
    assert.match(e.address, /, Pordenone$/, e.id);
    assert.match(e.phone, /^$|^0434 \d{5,6}$|^3\d\d \d{6,7}$/, e.id);
    assert.match(e.website, /^$|^https:\/\//, e.id);
    if (e.description) for (const l of L) assert.ok(e.description[l] && !/[<>{}]/.test(e.description[l]), e.id + l);
  }
  for (const [k, c] of Object.entries(data.cats)) {
    for (const l of L) assert.ok(c.l[l] && c.note[l], k + l);
    for (const [, u] of c.src) assert.match(u, /^https:\/\//);
  }
});

test("farmacie: tutte e 15, ognuna con telefono", () => {
  const f = data.items.filter((e) => e.category === "farmacia");
  assert.equal(f.length, 15);
  assert.ok(f.every((e) => e.phone));
});

test("negozi con chiusura documentata non pubblicati", () => {
  for (const n of ["Toffolon", "Tagliariol", "Giovanetti"]) assert.ok(!data.items.some((e) => e.name.includes(n)), n);
});

test("Worker allineato ai dati e categorie nella guida", () => {
  const m = /^const __BTG_DATA = (.*);$/m.exec(w);
  assert.deepEqual(JSON.parse(m[1]), data);
  assert.ok(w.includes('"pastry", "panetteria", "negozio-storico", "tabaccheria", "farmacia", "parkingFree"'));
});
