import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");
const w = read("../worker/worker.patched.mjs"), src = read("../tools/bandi-page.js"), db = JSON.parse(read("../data/bandi.json"));
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const { main, status, ld, TXT } = new Function("__atlEsc", "__SCL_STYLE", "__SM_BASE", src + "\nreturn { main: __bndMain, status: __bndStatus, ld: __bndLd, TXT: __BND_TXT };")(esc, "", "https://pordenonecityexperience.com");
const L = ["it", "en", "de", "sl"], ISO = /^\d{4}-\d{2}-\d{2}$/;

test("dati: id univoci, 4 lingue, link https, date valide, contatti ben formati", () => {
  assert.equal(new Set(db.items.map((e) => e.id)).size, db.items.length);
  assert.match(db.updated, ISO); assert.match(db.fuel.validTo, ISO);
  for (const l of db.fuel.links) assert.match(l.u, /^https:\/\/[a-z]+\.regione\.fvg\.it\//, l.n);
  for (const e of db.items) {
    assert.match(e.url, /^https:\/\//, e.id);
    assert.ok(["famiglie", "casa", "sicurezza", "imprese", "nuove"].includes(e.group) && ["comune", "regione", "stato", "altri"].includes(e.by), e.id);
    assert.ok(e.closes || ["open", "soon", "info"].includes(e.status), e.id + ": serve una scadenza o uno stato");
    for (const k of ["opens", "closes"]) if (e[k]) { assert.match(e[k], ISO, e.id); assert.ok(!isNaN(Date.parse(e[k])), e.id); }
    if (e.opens && e.closes) assert.ok(e.opens <= e.closes, e.id);
    for (const k of ["email", "pec"]) if (e[k]) assert.match(e[k], /^[^\s@]+@[^\s@]+\.[a-z]+$/, e.id);
    for (const l of L) assert.ok(e.name[l] && e.what[l] && !/[<>]/.test(e.what[l]), e.id + l);
  }
});
test("stato calcolato dalle date: il giorno della scadenza e' ancora aperto", () => {
  const e = { opens: "2027-02-01", closes: "2027-04-15" };
  assert.deepEqual(["2027-01-31", "2027-02-01", "2027-04-15", "2027-04-16"].map((d) => status(e, d)), ["soon", "open", "open", "closed"]);
  assert.equal(status({ status: "info" }, "2027-01-01"), "info");
});
test("pagina: un h1, una scheda per voce, nessun segnaposto, FAQ visibili uguali ai dati strutturati", () => {
  for (const l of L) {
    const h = main(l, db, "2027-01-02");
    assert.equal((h.match(/<h1[\s>]/g) || []).length, 1, l);
    assert.equal((h.match(/<article /g) || []).length, db.items.length, l);
    assert.doesNotMatch(h, /\b(undefined|null|NaN)\b|\{h\}/, l);
    const g = JSON.parse(ld(l, db, "https://x/").replace(/^<script[^>]*>|<\/script>$/g, ""))["@graph"];
    for (const q of g[1].mainEntity) assert.ok(h.includes(esc(q.name)) && h.includes(esc(q.acceptedAnswer.text)), l);
    assert.ok(TXT[l].title.length <= 37, l + " titolo"); assert.ok(TXT[l].desc.length <= 170, l + " desc " + TXT[l].desc.length);
  }
});
test("importi carburante scaduti: compare l'avviso", () => {
  assert.ok(!main("it", db, db.fuel.validTo).includes('class="bn-old"'));
  assert.ok(main("it", db, "2099-01-01").includes('class="bn-old"'));
});
test("sicurezza: testo ostile escapato, solo link https", () => {
  const h = main("it", { ...db, items: [{ id: 'x"><script>', group: "casa", by: "comune", status: "open", office: "<b>", name: { it: "<img onerror=1>" }, what: { it: "<script>" }, email: 'a"@b', url: "javascript:alert(1)" }] }, "2027-01-02");
  assert.doesNotMatch(h, /<script>|<img onerror|href="javascript:|<b>/);
});
test("Worker: sorgente e dati allineati, rotta, menu n. 27, sitemap, rimando dalla pagina FVG", () => {
  assert.ok(w.includes(src), "rilanciare apply_patch_2026-12-31b_bandi.py");
  assert.ok(w.includes("const __BND_DATA = " + JSON.stringify(db) + ";"), "dati non allineati");
  for (const l of L) assert.ok(w.includes(`{"href": "/${l}/carburanti-energia-bandi", "n": "27"`), l);
  assert.match(w, /"sport-asd", "carburanti-energia-bandi", "",/);
  assert.ok(w.includes('href="/${loc}/${__BND_SLUG}"'));
  assert.ok(w.includes(String.raw`[\"Guida pratica\", [\"guide\", \"carburanti-energia-bandi\"`));
});
