import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";

const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");
const w = read("../worker/worker.patched.mjs");
const src = read("../tools/download-page.js");
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const b64 = (s) => Uint8Array.from(Buffer.from(s, "base64"));
const { main, image, PHOTOS, TXT } = new Function("__atlEsc", "__litB64", "__DL_IMG",
  src + "\nreturn { main: __dlMain, image: __dlImage, PHOTOS: __DL_PHOTOS, TXT: __DL_TXT };")(esc, b64, { a: "/9j/" });

test("pagina: 4 lingue, un h1, 19 foto con alt e link di download", () => {
  assert.equal(PHOTOS.length, 19);
  for (const l of ["it", "en", "de", "sl"]) {
    const h = main(l);
    assert.equal((h.match(/<h1[\s>]/g) || []).length, 1, l);
    assert.equal((h.match(/ download="pordenone-/g) || []).length, 19, l);
    assert.equal((h.match(/<img [^>]*alt="[^"]+"/g) || []).length, 19, l);
    assert.ok(h.includes(esc(TXT[l].hint)) && h.includes("MNC"), l);
  }
  assert.ok(main("sl").includes("Levji vodnjak"));
});

test("immagini: file presenti, solo nomi noti", () => {
  for (const p of PHOTOS) for (const f of [p[0] + ".jpg", p[0] + ".thumb.jpg"]) {
    assert.ok(existsSync(new URL("../assets/site/download/" + f, import.meta.url)), f);
    assert.ok(w.includes(`"${f.slice(0, -4)}": "`), "rigenerare la patch: " + f);
  }
  assert.equal(image("/download/a.jpg").headers.get("content-type"), "image/jpeg");
  for (const bad of ["/download/x.jpg", "/download/constructor.jpg", "/download/../a.jpg", "/it/download"]) assert.equal(image(bad), null, bad);
});

test("Worker: sorgente incorporato, rotta, menu n. 24, sitemap; sotto il limite di 64 MiB", () => {
  assert.ok(w.includes(src.trim()), "rigenerare la patch");
  assert.match(w, /__downloadPage\(request, __dm\[1\]\)/);
  for (const ui of ["it", "en", "de", "sl"]) assert.ok(w.includes(`{"href": "/${ui}/download", "n": "24"`), ui);
  assert.match(w, /__SM_CORE = \["natura-parchi", "media-locali", "download"/);
  assert.ok(Buffer.byteLength(w) < 64 * 1024 * 1024);
});
