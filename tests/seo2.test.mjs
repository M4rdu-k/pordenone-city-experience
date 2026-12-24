import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const cut = (a, z) => w.slice(w.indexOf(a), w.indexOf(z));
const f = new Function(`const __GP_ORIGIN = "https://x.test";\n${cut("function __gpShortTitle", "const __gpLd")}\n${cut("const __GP_MESI", "const __GP_MESI") || ""}` +
  `${w.slice(w.indexOf("const __GP_MESI"), w.indexOf("function __gpEventLd"))}\n${w.slice(w.indexOf("function __gpEventLd"), w.indexOf("\n}\n", w.indexOf("function __gpEventLd")) + 3)}\nreturn { short: __gpShortTitle, parse: __gpParseWhen, ld: __gpEventLd };`)();

test("titoli: oltre 65 caratteri il brand diventa PCE, sotto restano invariati", () => {
  assert.equal(f.short("Pagina breve | Pordenone City Experience"), "Pagina breve | Pordenone City Experience");
  const lungo = "Forschung und Wissenschaft in Pordenone und dintorni | Pordenone City Experience";
  assert.equal(f.short(lungo), "Forschung und Wissenschaft in Pordenone und dintorni | PCE");
  assert.equal(f.short("Titolo molto molto molto molto molto lungo senza suffisso del brand ok"), "Titolo molto molto molto molto molto lungo senza suffisso del brand ok");
  assert.match(f.short("Una scheda con un titolo piuttosto lungo per il sito · Pordenone City Experience"), / · PCE$/);
});

test("date esatte lette dal testo; periodi indicativi e mesi senza giorno scartati", () => {
  assert.deepEqual(f.parse("29 giugno 2027"), ["2027-06-29", "2027-06-29"]);
  assert.deepEqual(f.parse("6 – 13 marzo 2027"), ["2027-03-06", "2027-03-13"]);
  assert.deepEqual(f.parse("31 agosto – 12 settembre 2027"), ["2027-08-31", "2027-09-12"]);
  assert.deepEqual(f.parse("15 e 16 gennaio 2027"), ["2027-01-15", "2027-01-16"]);
  for (const x of ["Luglio 2027 (giorni da annunciare) · periodo indicativo", "Nel corso del 2027 · periodo indicativo", "Dal 30 ottobre 2027 a gennaio 2028", "", null]) assert.equal(f.parse(x), null, String(x));
});

test("Event: usa start ISO se c'e', altrimenti la data del testo; senza date nessun Event", () => {
  const a = f.ld({ id: "x", t: "Prova", when: "29 giugno 2027", where: "Teatro" });
  assert.equal(a["@type"], "Event"); assert.equal(a.startDate, "2027-06-29"); assert.equal(a.url, "https://x.test/it/eventi/x");
  assert.equal(f.ld({ id: "y", t: "Y", when: "Luglio 2027 · periodo indicativo" }), null);
  assert.equal(f.ld({ id: "z", t: "Z", start: "2027-01-01", end: "2027-01-02", when: "" }).endDate, "2027-01-02");
});

test("CSP: policy completa applicata dal Worker, niente piu' report-only; mirror la rende vera", () => {
  assert.ok(w.includes(`set("content-security-policy", "default-src 'self'; script-src 'self' 'unsafe-inline' https:;`));
  assert.ok(!w.includes('set("content-security-policy-report-only"'));
  assert.ok(/object-src 'none'; form-action 'self'; upgrade-insecure-requests"\);/.test(w));
  const m = readFileSync(new URL("../tools/static/mirror.mjs", import.meta.url), "utf8");
  assert.ok(m.includes('content-security-policy: ${csp}') && m.includes("worker/worker.patched.mjs"));
  assert.ok(w.includes("worker-src 'self' blob: https://cdn.jsdelivr.net/npm/cesium@1.147.0/Build/Cesium/Workers/;"), "worker di Cesium ammessi, stessa versione del client");
  assert.ok(!/set\("content-security-policy", "default-src[^"]*'unsafe-eval'/.test(w), "niente unsafe-eval");
  assert.match(w, /const __BUILD_ID = "\d{10}"/);
});

test("legenda PCE: riga visibile solo se il titolo e' abbreviato; alternateName nel WebSite", () => {
  assert.ok(w.includes("pceShort = u !== t"));
  assert.ok(w.includes('<abbr title="Pordenone City Experience">PCE</abbr> = Pordenone City Experience'));
  assert.ok(w.includes("function __gpAddLegenda") && w.includes("return pceShort ? __gpAddLegenda(html) : html;"));
  const add = new Function(w.slice(w.indexOf("function __gpAddLegenda"), w.indexOf("// Ritocchi alle pagine HTML")) + "return __gpAddLegenda;")();
  assert.equal(add("<body>x</body>").endsWith("Pordenone City Experience</p></body>"), true);
  assert.ok(w.includes('alternateName: "PCE"'));
});
