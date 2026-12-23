import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");
const w = read("../worker/worker.patched.mjs");
const src = read("../tools/sport-page.js");
const data = JSON.parse(read("../data/sport.json"));
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const { main } = new Function("__atlEsc", "__SCL_STYLE", src + "\nreturn { main: __sptMain };")(esc, "");
const L = ["it", "en", "de", "sl"];

test("dati: id univoci, 4 lingue, fonte https, gruppi validi", () => {
  assert.equal(new Set(data.items.map((e) => e.id)).size, data.items.length);
  for (const e of data.items) {
    assert.match(e.sourceUrl, /^https?:\/\//, e.id);
    assert.ok(["asd", "palestre", "impianti"].includes(e.group), e.id);
    for (const l of L) assert.ok(e.what[l] && !/[<>]/.test(e.what[l]), e.id + l);
  }
});

test("pagina: 4 lingue, un h1, una scheda per voce", () => {
  for (const l of L) {
    const h = main(l, data);
    assert.equal((h.match(/<h1[\s>]/g) || []).length, 1, l);
    assert.equal((h.match(/<article /g) || []).length, data.items.length, l);
    assert.doesNotMatch(h, /\b(undefined|null)\b/, l);
  }
});

test("Battirame e Canoa Club Naonis: contatti, social e rimando reciproco", () => {
  for (const l of L) {
    const h = main(l, data);
    for (const s of ["https://www.battirame.it/", "https://www.instagram.com/battirame/", "https://www.facebook.com/battirame", "https://www.canoaclubnaonis.com/", "https://www.instagram.com/canoaclubnaonis/", "mailto:canoanaonis@gmail.com", 'href="#sp-battirame"', 'href="#sp-canoa-naonis"'])
      assert.ok(h.includes(s), l + " " + s);
  }
});

test("sicurezza: testo ostile escapato, niente href javascript:", () => {
  const h = main("it", { items: [{ id: 'x"><script>', group: "asd", name: "<img onerror=1>", what: { it: "<script>" }, website: "javascript:alert(1)", social: [{ name: "x", url: "javascript:1" }], sourceUrl: "https://example.org" }] });
  assert.doesNotMatch(h, /<script>|<img onerror|href="javascript:/);
});

test("Worker: route, menu n. 26, dati e scheda Stoppa collegata", () => {
  assert.ok(w.includes(src), "Worker allineato a sport-page.js");
  assert.ok(w.includes('"n": "26"') && w.includes('"sport-asd"'));
  assert.ok(w.includes(String.raw`[\"Sport e ASD\", [\"sport-asd\"]]`));
  assert.equal(w.split('{"id": "stoppa"').length, 2);
  assert.ok(w.includes('"url": "/sport-asd#sp-shinbudokai"'));
  assert.ok(data.items.some((e) => e.id === "shinbudokai"));
});
