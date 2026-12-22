import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");
const w = read("../worker/worker.patched.mjs");
const src = read("../tools/natura-page.js");
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const { events, main, TXT, ANIMALS } = new Function("__atlEsc", src + "\nreturn { events: __npEvents, main: __npMain, TXT: __NP_TXT, ANIMALS: __NP_ANIMALS };")(esc);

const zen = { title: { it: "Mostra", en: "Show" }, what: { it: "x" }, where: { it: "Museo di Storia Naturale Silvia Zenari" }, start: "2026-12-12", sourceUrl: "https://example.org/a" };

test("eventi: solo del museo, non scaduti, link https, senza doppioni", () => {
  const out = events(
    [zen, { ...zen, start: "2026-01-01" }, { ...zen, sourceUrl: "javascript:alert(1)", start: "2026-12-13" }, { title: { it: "Altro" }, start: "2026-12-12", sourceUrl: "https://example.org/b" }],
    [{ title: "Mostra “Mostra”", venue: "Museo Civico di Storia Naturale ‘Silvia Zenari’", start: "2026-12-12", url: "https://example.org/c" }],
    "it", "2026-12-08");
  assert.deepEqual(out.map((e) => e.url), ["https://example.org/a"]);
  assert.equal(events([zen], [], "en", "2026-12-08")[0].title, "Show");
  assert.deepEqual(events(null, undefined, "it", "2026-12-08"), []);
});

test("pagina: 4 lingue, un h1, audio, foto con credito e licenza, testo esterno protetto", () => {
  for (const l of ["it", "en", "de", "sl"]) {
    const h = main(l, [{ title: "<img onerror=x>", start: "2026-12-12", url: "https://example.org/" }]);
    assert.equal((h.match(/<h1[\s>]/g) || []).length, 1, l);
    assert.ok(!h.includes("<img onerror"), l);
    assert.ok(h.includes("data-tts="), l);
    for (const a of ANIMALS) { assert.ok(TXT[l].animals[a[0]], l + a[0]); assert.ok(h.includes(esc(a[4])), a[0]); }
    assert.equal((h.match(/creativecommons\.org/g) || []).length, ANIMALS.length);
    assert.ok(!h.includes("Realised by"), "la firma sta solo nel pie' di pagina");
  }
});

test("Worker: sorgente incorporato, rotta, menu n. 22, sitemap, voce Radio intatta", () => {
  assert.ok(w.includes(src.trim()), "rigenerare la patch");
  assert.match(w, /__naturaPage\(request, __nm\[1\], env\)/);
  for (const ui of ["it", "en", "de", "sl"]) assert.ok(w.includes(`{"href": "/${ui}/natura-parchi", "n": "22"`), ui);
  assert.match(w, /__SM_CORE = \["natura-parchi"/);
  assert.ok(!w.includes(`'/$1/almanacco"');`));
});

// regressione: l'HTML deve puntare allo stesso chunk menu che il worker serve
{
  const w = (await import("node:fs")).readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  const names = new Set(w.match(/3qon-egcubcce-p\d+\.js/g));
  if (names.size !== 1) throw new Error("nome chunk menu incoerente: " + [...names].join(", "));
}
