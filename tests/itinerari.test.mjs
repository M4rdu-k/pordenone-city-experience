// Test unitari: itinerari con foto CC (credits), itinerario 17, guide, sicurezza e idratazione. Nessuna rete.
// Uso: node --test tests/itinerari.test.mjs
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const worker = readFileSync(join(dirname(fileURLToPath(import.meta.url)), "..", "worker/worker.patched.mjs"), "utf8");
const LOCS = ["it", "en", "de", "sl"];

function ig() {
  const key = "const __IG = ";
  const start = worker.indexOf(key) + key.length;
  let depth = 0, inStr = false;
  for (let i = start; i < worker.length; i++) {
    const c = worker[i];
    if (inStr) { if (c === "\\") i++; else if (c === '"') inStr = false; continue; }
    if (c === '"') inStr = true;
    else if (c === "{") depth++;
    else if (c === "}" && --depth === 0) return JSON.parse(worker.slice(start, i + 1));
  }
  throw new Error("__IG non chiuso");
}
const D = ig();
const allPhotos = () => [...Object.values(D.items), ...Object.values(D.extra)];

test("17 itinerari in galleria, 16 con foto (street-art senza foto verificata)", () => {
  assert.equal(D.order.length, 16);
  assert.ok(D.order.includes("acque-alba-tramonto"));
  assert.ok(D.home.every((id) => D.items[id]));
});

test("ogni foto: autore, licenza, link licenza o pagina Commons https, alt in 4 lingue", () => {
  for (const e of allPhotos()) {
    assert.ok(e.p.a && e.p.l, "autore e licenza");
    assert.match(e.p.pg, /^https:\/\/commons\.wikimedia\.org\/wiki\/File:/);
    if (e.p.lu) assert.match(e.p.lu, /^https:\/\/creativecommons\.org\//);
    for (const l of LOCS) assert.ok(e.alt[l] && e.alt[l].length > 10, "alt " + l);
    assert.ok(e.p.w >= 960 && e.p.h > 0);
  }
});

test("URL immagini: solo proxy /img/wc, niente '..', caratteri ammessi, larghezze 960/1280/1920 o originale", () => {
  for (const e of allPhotos()) {
    for (const [w, u] of Object.entries(e.p.s)) {
      assert.match(u, /^\/img\/wc\/(thumb\/)?[0-9a-f]\/[0-9a-f]{2}\/[A-Za-z0-9_.,()%'-]+(\/\d+px-[A-Za-z0-9_.,()%'-]+)?$/);
      assert.ok(!u.includes(".."));
      const m = u.match(/\/(\d+)px-/);
      if (m) assert.ok([960, 1280, 1920].includes(+m[1]) && +m[1] <= e.p.w, u);
    }
  }
});

test("link esterni: https, nessuno schema pericoloso, tutti rel noopener nel codice", () => {
  for (const g of D.guides) assert.match(g.u, /^https:\/\//);
  for (const f of D.far) assert.match(f.info, /^https:\/\//);
  assert.ok(!/javascript:/i.test(JSON.stringify(D)));
  assert.ok(!worker.includes("dangerouslySetInnerHTML: { __html: __ig"));
  const code = worker.slice(worker.indexOf("// ==== Itinerari: foto CC"), worker.indexOf("// ==== fine itinerari foto"));
  assert.ok(!code.includes("innerHTML") && !code.includes("document."), "nessun DOM lato client");
  assert.equal((code.match(/target: "_blank"/g) || []).length, (code.match(/rel: "noopener noreferrer"/g) || []).length);
});

test("guide e sezione 'fuori citta': 7 riferimenti, 3 uscite con coordinate, 4 lingue, avviso neutro", () => {
  assert.equal(D.guides.length, 7);
  assert.equal(D.far.length, 3);
  for (const f of D.far) { assert.ok(f.lat > 45.5 && f.lat < 46.5 && f.lon > 12 && f.lon < 13.2); for (const l of LOCS) assert.ok(f.text[l]); }
  for (const g of D.guides) for (const l of LOCS) assert.ok(g.r[l]);
  for (const k of ["guidesLead", "farLead", "title", "lead"]) for (const l of LOCS) assert.ok(D.ui[k][l]);
});

test("itinerario 17 presente nei dati con 4 tappe e 4 lingue", () => {
  const at = worker.indexOf('"id": "acque-alba-tramonto", "number": "17"');
  assert.ok(at > 0);
  const seg = worker.slice(at, at + 6000);
  for (const l of LOCS) assert.ok(seg.includes(`"${l}": `));
  for (const ref of ["lago-burida", "ponte-adamo-eva", "parco-querini", "parco-san-valentino"]) assert.ok(seg.includes(`"ref": "${ref}"`));
});

test("testo 'Tre percorsi' sostituito in it/en/de/sl", () => {
  assert.ok(!/Tre percorsi culturali|Three cultural routes|Drei Kulturrouten|Tri kulturne poti/.test(worker));
  assert.ok(worker.includes("Diciassette percorsi") && worker.includes("Seventeen routes"));
});

test("idratazione sicura: galleria/far/guide fuori dal Planner client", () => {
  assert.match(worker, /__igPage\(b\.jsx, b\.jsxs, h2\), \(0, b\.jsxs\)\("div", \{ className: "container-page py-14", children: \[\(0, b\.jsx\)\(f\.Planner/);
  assert.ok(worker.includes("__igFar(b.jsx, b.jsxs, h2)"));
});
