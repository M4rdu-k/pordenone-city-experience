import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");
const w = read("../worker/worker.patched.mjs");
const src = read("../tools/media-page.js");
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const { main, TXT, PAPERS, SOCIAL } = new Function("__atlEsc", "__LIT_VER", src + "\nreturn { main: __mlMain, TXT: __ML_TXT, PAPERS: __ML_PAPERS, SOCIAL: __ML_SOCIAL };")(esc, "1");

test("pagina: 4 lingue, un h1, tre sezioni, audio, link alle testate, radio verso pagina esistente", () => {
  for (const l of ["it", "en", "de", "sl"]) {
    const h = main(l);
    assert.equal((h.match(/<h1[\s>]/g) || []).length, 1, l);
    for (const id of ["testate", "radio", "tv"]) assert.ok(h.includes(`id="${id}"`), l + id);
    assert.ok(h.includes(`href="/${l}/radio"`), l);
    assert.ok(h.includes("data-tts="), l);
    for (const p of PAPERS) assert.ok(h.includes(`href="${p[2]}"`), p[1]);
    assert.equal(TXT[l].pd.length, PAPERS.length, l);
    assert.ok(h.includes(`href="/${l}/discover#person-di-meo"`), l);
    assert.ok(!h.includes("Realised by"), "la firma sta solo nel pie' di pagina");
    for (const m of h.matchAll(/target="_blank"([^>]*)>/g)) assert.match(m[1], /noopener/);
  }
});

test("Telefriuli: canale, sito, diretta, contatti e social nelle 4 lingue", () => {
  for (const l of ["it", "en", "de", "sl"]) {
    const h = main(l);
    assert.doesNotMatch(h, /\bundefined\b/, l);
    for (const s of ['id="telefriuli"', 'href="#telefriuli"', "<dd>11</dd>", "https://www.telefriuli.it/streaming/", "mailto:redazione@telefriuli.it", "tel:+3904341881790", "https://www.facebook.com/Telefriuli", "https://www.instagram.com/telefriuli", "https://www.youtube.com/@telefriuli11", "https://x.com/Telefriuli1", "https://t.me/telefriuli_it"])
      assert.ok(h.includes(s), l + " " + s);
  }
  assert.ok(w.includes("Il13, Telefriuli, TV12 e Telequattro"), "llms.txt");
});

test("testate: solo le cinque richieste, link https", () => {
  assert.deepEqual(PAPERS.map((p) => p[1]), ["PordenoneToday", "PordenoneOggi", "Il Gazzettino", "Messaggero Veneto", "Diario FVG"]);
  for (const p of PAPERS) assert.match(p[2], /^https:\/\//);
  for (const s of SOCIAL) assert.match(s[2], /^https:\/\//);
});

test("Worker: sorgente incorporato, rotta, menu n. 23, sitemap, gruppo menu, scheda Di Meo in 4 lingue", () => {
  assert.ok(w.includes(src.trim()), "rigenerare la patch");
  assert.match(w, /__mediaPage\(request, __mm\[1\]\)/);
  for (const ui of ["it", "en", "de", "sl"]) assert.ok(w.includes(`{"href": "/${ui}/media-locali", "n": "23"`), ui);
  assert.match(w, /__SM_CORE = \["natura-parchi", "media-locali"/);
  assert.equal((w.match(/"transport", "natura-parchi", "media-locali", "download", "scuole-circoli", "sport-asd", "carburanti-energia-bandi"\]/g) || []).length, 3);
  assert.ok(w.includes(String.raw`[\"Media locali\", [\"media-locali\", \"radio\"]]`));
  assert.ok(w.includes('"id": "di-meo", "name": "Gigi Di Meo", "group": "media"'));
  assert.ok(w.includes('"media":"Journalists and media"') && w.includes('"media":"Giornalisti e media"'));
  assert.ok(w.includes('\\"media\\": \\"Journalisten und Medien\\"') && w.includes('\\"media\\": \\"Novinarji in mediji\\"'));
  assert.ok(w.includes('"media-di-meo": "'));
  const names = new Set(w.match(/3qon-egcubcce-p\d+\.js/g));
  assert.equal(names.size, 1);
});

test("TV12 e Telequattro nelle 4 lingue, niente TrueStory", () => {
  for (const l of ["it", "en", "de", "sl"]) {
    const h = main(l);
    for (const s of ["https://tv12.medianordest.it/", "https://telequattro.medianordest.it/", "<b>12</b>", "<b>10</b>"]) assert.ok(h.includes(s), l + " " + s);
    assert.doesNotMatch(h, /truestory/i, l);
  }
});

test("logo Diario FVG servito dal Worker", () => assert.ok(w.includes('"news-diario-fvg": "UklGR')));

test("TrueStory rimossa da tutto il Worker", () => assert.doesNotMatch(w, /truestory/i));
