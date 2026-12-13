import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";

const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");
const w = read("../worker/worker.patched.mjs");
const src = read("../tools/download-page.js");
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const b64 = (s) => Uint8Array.from(Buffer.from(s, "base64"));
const { main, image, PHOTOS, TXT, POSTERS, jsonLd } = new Function("__atlEsc", "__litB64", "__DL_IMG", "__DL_SVG",
  src + "\nreturn { main: __dlMain, image: __dlImage, PHOTOS: __DL_PHOTOS, TXT: __DL_TXT, POSTERS: __DL_POSTERS, jsonLd: __dlJsonLd };")(esc, b64, { a: "/9j/" }, { p: "<svg/>" });

test("pagina: 4 lingue, un h1, 19 foto con alt e link di download", () => {
  assert.equal(PHOTOS.length, 19);
  for (const l of ["it", "en", "de", "sl"]) {
    const h = main(l);
    assert.equal((h.match(/<h1[\s>]/g) || []).length, 1, l);
    assert.equal((h.match(/ download="pordenone-/g) || []).length, 36, l);
    assert.equal((h.match(/<img [^>]*alt="[^"]+"/g) || []).length, 28, l);
    assert.ok(h.includes(esc(TXT[l].hint)) && h.includes("MNC"), l);
  }
  assert.ok(main("sl").includes("Levji vodnjak"));
});

test("canzone: poster 9:16 scaricabile, player al clic, testo accessibile", () => {
  for (const l of ["it", "en", "de", "sl"]) {
    const h = main(l);
    assert.ok(h.includes('download="pordenone-nostra-testo.jpg"'), l);
    assert.ok(h.includes('data-video="_OgSNy7hdZs"') && h.includes("https://youtu.be/_OgSNy7hdZs"), l);
    assert.ok(!/<iframe/.test(h), "nessun iframe prima del clic");
    assert.match(h, /<div lang="it"><p>Sotto/);
  }
  assert.ok(existsSync(new URL("../assets/site/download/pordenone-nostra.jpg", import.meta.url)));
});

test("poster: 8 grafiche vettoriali 9:16 con logo, JPG e SVG scaricabili e sicuri", () => {
  assert.equal(POSTERS.length, 8);
  for (const [slug] of POSTERS) {
    const file = (f) => new URL("../assets/site/download/poster-" + slug + f, import.meta.url);
    for (const f of [".jpg", ".thumb.jpg", ".svg"]) assert.ok(existsSync(file(f)), slug + f);
    const svg = readFileSync(file(".svg"), "utf8");
    assert.match(svg, /viewBox="0 0 1080 1920"/);
    assert.match(svg, /<title>[^<]+<\/title>/);
    assert.doesNotMatch(svg, /<script|<text|<image|<foreignObject| on\w+=|href=/i, slug);
    assert.ok(w.includes(`"poster-${slug}": "`), "rigenerare la patch: " + slug);
  }
  const r = image("/download/p.svg");
  assert.equal(r.headers.get("content-type"), "image/svg+xml; charset=utf-8");
  assert.equal(r.headers.get("content-disposition"), "attachment");
  for (const bad of ["/download/x.svg", "/download/constructor.svg"]) assert.equal(image(bad), null, bad);
});

test("SEO e GEO: JSON-LD ImageGallery per lingua e riga in llms.txt", () => {
  for (const l of ["it", "en", "de", "sl"]) {
    const d = JSON.parse(jsonLd(l, "https://x.test").replace(/^<script[^>]*>|<\/script>$/g, ""));
    assert.equal(d["@type"], "ImageGallery");
    assert.equal(d.inLanguage, l);
    assert.equal(d.associatedMedia.length, 28);
    assert.ok(d.associatedMedia.every((m) => m.name && m.contentUrl.startsWith("https://x.test/download/")), l);
  }
  assert.match(w, /poster tipografici \(JPG e SVG\)/);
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
