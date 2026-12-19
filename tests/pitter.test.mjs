import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const seoSrc = readFileSync(new URL("../tools/seo-fix.js", import.meta.url), "utf8");
const LANGS = ["it", "en", "de", "sl"];

// Estrae l'oggetto JSON della scheda dal Worker (stesso formato usato per i Gabelli).
const start = w.indexOf('{"id": "pitter"');
const end = w.indexOf(', { id: "great-complotto"', start);
const pitter = JSON.parse(w.slice(start, end));

test("la scheda esiste una sola volta, nel gruppo Scienziati, in formato esteso", () => {
  assert.equal(w.split('{"id": "pitter"').length, 2);
  assert.equal(pitter.group, "scientists");
  assert.equal(pitter.featured, true);
  assert.equal(pitter.name, "Antonio Pitter");
});

test("testo in 4 lingue, 6 paragrafi ciascuna, con i fatti chiave", () => {
  for (const l of LANGS) {
    assert.equal(pitter.bio[l].split("\n\n").length, 6, l);
    assert.match(pitter.bio[l], /1867/, l);
    assert.match(pitter.bio[l], /1936/, l);
    assert.match(pitter.bio[l], /Malnisio/, l);
    assert.match(pitter.bio[l], /87/, l);
    assert.match(pitter.bio[l], /Zenari/, l);
  }
});

test("nessun trattino lungo né parentesi nel testo riscritto", () => {
  for (const l of LANGS) assert.doesNotMatch(pitter.bio[l], /[\u2014\u2013()]/, l);
});

test("foto: alt e zoom in 4 lingue, file servito dal Worker ed e' un WebP valido", () => {
  for (const l of LANGS) {
    assert.ok(pitter.photo.alt[l].length > 40, l);
    assert.ok(pitter.photo.zoom[l].length > 10, l);
  }
  assert.equal(pitter.photo.src, "/letterati/pitter-antonio.webp?v=10");
  const m = /const __LIT_IMG = \{[^]*?"pitter-antonio": "([A-Za-z0-9+/=]+)"/.exec(w);
  assert.ok(m, "immagine incorporata");
  const bin = Buffer.from(m[1], "base64");
  assert.equal(bin.subarray(0, 4).toString(), "RIFF");
  assert.equal(bin.subarray(8, 12).toString(), "WEBP");
});

test("fonti con URL https, senza dominio del Worker o di prova", () => {
  assert.ok(pitter.sources.length >= 2);
  for (const s of pitter.sources) assert.match(s.url, /^https:\/\//);
});

test("SEO: descrizione dedicata a /discover, 4 lingue, entro 160 caratteri", () => {
  const sf = new Function("__SM_CORE", "__SM_PAGES", "__SM_BASE", "__LOGO_OG", seoSrc + "; return [__SF_DESC, __sfHtml];")(
    ["", "discover"], [], "https://x.test", "https://x.test/og.jpg");
  const [desc, sfHtml] = sf;
  for (const l of LANGS) {
    assert.ok(desc.discover[l].length <= 160, l + " " + desc.discover[l].length);
    assert.match(desc.discover[l], /Pitter/, l);
    const out = sfHtml(`<html><head><title>t</title><meta name="description" content="x"/></head><body></body></html>`, `/${l}/discover`);
    assert.ok(out.includes(`name="description" content="${desc.discover[l]}"`), l);
  }
});

test("SEO: dati strutturati Person validi, uno per pagina, a prova di </script>", () => {
  const sfHtml = new Function("__SM_CORE", "__SM_PAGES", "__SM_BASE", "__LOGO_OG", seoSrc + "; return __sfHtml;")(
    ["", "discover"], [], "https://x.test", "https://x.test/og.jpg");
  for (const l of LANGS) {
    const out = sfHtml(`<html><head><title>t</title></head><body></body></html>`, `/${l}/discover`);
    const blocks = [...out.matchAll(/<script type="application\/ld\+json">([^]*?)<\/script>/g)].map((m) => JSON.parse(m[1]));
    const person = blocks.filter((b) => b["@type"] === "Person");
    assert.equal(person.length, 1, l);
    assert.equal(person[0].name, "Antonio Pitter");
    assert.equal(person[0].birthDate, "1867-04-14");
    assert.equal(person[0].url, `https://x.test/${l}/discover#person-pitter`);
  }
  // Le altre pagine non ricevono il Person.
  const other = sfHtml(`<html><head><title>t</title></head><body></body></html>`, "/it/about");
  assert.ok(!other.includes('"Person"'));
});

test("il Worker incorpora esattamente la versione corrente di seo-fix.js", () => assert.ok(w.includes(seoSrc)));
