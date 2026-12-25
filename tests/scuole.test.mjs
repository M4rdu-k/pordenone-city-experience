import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");
const w = read("../worker/worker.patched.mjs");
const src = read("../tools/scuole-page.js");
const data = JSON.parse(read("../data/scuole.json"));
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const { main, TXT } = new Function("__atlEsc", src + "\nreturn { main: __sclMain, TXT: __SCL_TXT };")(esc);
const L = ["it", "en", "de", "sl"];

test("dati: id univoci, 4 lingue, fonte http(s), gruppi validi, nessun HTML", () => {
  assert.ok(data.items.length >= 40);
  assert.equal(new Set(data.items.map((e) => e.id)).size, data.items.length);
  for (const e of data.items) {
    assert.match(e.sourceUrl, /^https?:\/\//, e.id);
    assert.ok(["formazione", "club", "locali"].includes(e.group), e.id);
    for (const l of L) { assert.ok(e.what[l] && e.cat[l], e.id + l); assert.doesNotMatch(e.what[l], /[<>]/, e.id); }
    if (e.email) assert.match(e.email, /^[^\s@<>"]+@[^\s@<>"]+$/, e.id);
  }
});

test("pagina: 4 lingue, un h1, una scheda per voce, nav con aria-label", () => {
  for (const l of L) {
    const h = main(l, data);
    assert.equal((h.match(/<h1[\s>]/g) || []).length, 1, l);
    assert.equal((h.match(/<article /g) || []).length, data.items.length, l);
    assert.ok(h.includes(`<nav class="sc-nav" aria-label="${esc(TXT[l].nav)}"`), l);
    assert.equal((h.match(/<section /g) || []).length, 3, l);
    assert.doesNotMatch(h, /\b(undefined|null)\b/, l);
  }
});

test("sicurezza: testo ostile escapato, link esterni con rel", () => {
  const evil = { updated: "2026-12-15", items: [{ id: 'x"><script>', group: "club", catKey: "bar", cat: { it: "<b>", en: "<b>", de: "<b>", sl: "<b>" }, name: "<img onerror=1>", municipality: "A&B", address: null,
    what: { it: "<script>alert(1)</script>", en: "x", de: "x", sl: "x" }, website: "javascript:alert(1)", phone: "12<3", email: "a@b.it\"onmouseover=\"x", sourceUrl: "https://example.org/a" }] };
  const h = main("it", evil);
  assert.doesNotMatch(h, /<script>|<img onerror|href="javascript:/);
  assert.ok(h.includes('rel="noopener noreferrer"'));
});

test("Worker: route, menu, sitemap e dati incorporati", () => {
  assert.ok(w.includes("const __SCL_DATA = "));
  assert.ok(w.includes("/scuole-circoli"));
  assert.ok(w.includes('"scuole-circoli"'));
  assert.ok(w.includes('"n": "25"'));
});

test("mappa/elenco: categorie Bar, Pub, Enoteca separate e popolate", async () => {
  const w = (await import("node:fs")).readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ['"pub":"Pub"', '"enoteca":"Enoteche e wine bar"', '"enoteca":"Wine shops and wine bars"', "const __BPE = [", '"bar", "pub", "enoteca", "alloggio"', 'categories: ["alloggio", "bar", "pub", "enoteca"']) assert.ok(w.includes(k), k);
  const m = w.match(/^const __BPE = (.*);$/m); const bpe = JSON.parse(m[1]);
  for (const c of ["bar", "pub", "enoteca"]) assert.ok(bpe.filter((x) => x.category === c).length >= 3, c);
  assert.ok(bpe.some((x) => x.category === "pub" && /King's Arm/i.test(x.name)));
  assert.equal(new Set(bpe.map((x) => x.id)).size, bpe.length);
});

test("icone categorie: SVG inline decorative per alloggio, ristorante, bar, pasticceria, parcheggi, trasporti, formazione, ritrovo", async () => {
  const w = (await import("node:fs")).readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  const m = w.match(/^const __CAT_ICO = (.*);$/m); const ico = JSON.parse(m[1]);
  for (const k of ["alloggio", "ristorante", "bar", "pub", "enoteca", "pasticceria", "parcheggi", "trasporti", "formazione", "ritrovo"]) {
    assert.match(ico[k] || "", /^<svg [^>]*aria-hidden='true'.*<\/svg>$/, k);
    assert.ok(!/<script|on\w+=/i.test(ico[k]), k);
  }
  assert.ok(w.includes("__catIco(a3.c)") && w.includes(".cat-ico{"));
});

test("BEFeD: ristorante in mappa, elenco e scheda, non piu' tra i bar", () => {
  for (const k of ["__POI", "__BPE"]) {
    const x = JSON.parse(w.match(new RegExp("^const " + k + " = (.*);$", "m"))[1]).filter((p) => p.name === "BEFeD");
    assert.deepEqual(x.map((p) => p.category), ["ristorante"], k);
  }
  assert.equal(JSON.parse(readFileSync(new URL("../data/pages.json", import.meta.url), "utf8")).places.find((p) => p.id === "befed").c, "Ristorante");
});

test("elenco Ristorante: comprende i ristoranti della mappa, senza doppioni col catalogo", () => {
  assert.ok(w.includes('concat(a3 === "ristorante" ? __POI.filter((x) => x.category === a3) : [])'));
  const names = JSON.parse(w.match(/^const __POI = (.*);$/m)[1]).filter((p) => p.category === "ristorante").map((p) => p.name);
  for (const n of ["BEFeD", "Barrique", "Peperino", "Gambrinus"]) assert.ok(names.includes(n), n);
  const cat = w.slice(w.indexOf("b.exports = { restaurants: [{"));
  const old = [...cat.slice(0, cat.indexOf("],")).matchAll(/name: "((?:[^"\\]|\\.)*)"/g)].map((m) => m[1]);
  assert.ok(old.length > 15);
  assert.equal(new Set([...old, ...names]).size, old.length + names.length);
});

test("indirizzi: ogni bar e ristorante della mappa ha un indirizzo, contatti validi", () => {
  for (const k of ["__POI", "__BPE"]) for (const p of JSON.parse(w.match(new RegExp("^const " + k + " = (.*);$", "m"))[1])) {
    assert.match(p.address, /[A-Za-z]{3}/, k + " " + p.name);
    assert.match(p.phone || "", /^$|^(\+39 ?)?[\d ]{8,13}$/, p.name);
    assert.match(p.website || "", /^$|^https?:\/\//, p.name);
  }
  assert.match(w, /"W538714447":\{"address":"Via Musile 29"/); // nido trasferito a novembre 2025: non tornare a via Cantore
});

test("indirizzi dei luoghi: applicati anche al chunk della mappa nel browser", () => {
  const adr = JSON.parse(w.match(/^const __ADR = (.*);$/m)[1]);
  const line = w.split("\n").find((l) => l.includes("for (const o in __ADR)"));
  const run = new Function("t", "__ADR", line + "\nreturn t;");
  const src = 'cinemazero:{lat:45.96337,lon:12.657116,osm:"W538462047",osmName:"CinemaZero",street:"Via Giacomo Matteotti",housenumber:null},"parco-galvani":{osm:"W37943167",osmName:"Parco Galvani",street:null,housenumber:null}},[{osm:"N1675124020",name:"Libreria al Segno",lat:45.956426,lon:12.66047,street:"Vicolo del Forno",housenumber:null}]';
  const out = run(src, adr);
  for (const a of ["Piazza Maestri del Lavoro 3", "Viale Dante 33", "Vicolo del Forno 2"]) assert.ok(out.includes('street:"' + a + '",housenumber:null'), a);
});
