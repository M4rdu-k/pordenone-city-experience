import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";

const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");
const w = read("../worker/worker.patched.mjs");
const src = read("../tools/download-page.js");
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const kv = { EVENTS: { get: async (k) => (k === "dl:selciato" ? "jpg" : null) } };
const { vid, main, image, PHOTOS, TXT, POSTERS, jsonLd } = new Function("__atlEsc", "__DL_SVG",
  src + "\nreturn { vid: __dlVideo, main: __dlMain, image: __dlImage, PHOTOS: __DL_PHOTOS, TXT: __DL_TXT, POSTERS: __DL_POSTERS, jsonLd: __dlJsonLd };")(esc, { p: "<svg/>" });

test("pagina: 4 lingue, un h1, 56 foto con alt e link di download", () => {
  assert.equal(PHOTOS.length, 56);
  for (const l of ["it", "en", "de", "sl"]) {
    const h = main(l);
    assert.equal((h.match(/<h1[\s>]/g) || []).length, 1, l);
    assert.equal((h.match(/ download="pordenone-/g) || []).length, 100, l); // +3 video, +6 logo
    assert.equal((h.match(/<img [^>]*alt="[^"]+"/g) || []).length, 80, l);
    assert.ok(h.includes(esc(TXT[l].hint)), l);
    assert.doesNotMatch(h, /MNC, (curator|Kurator|skrbnik)/, l);
  }
  assert.ok(main("sl").includes("Levji vodnjak"));
});

test("canzone: poster 9:16 scaricabile, player al clic, testo accessibile", () => {
  for (const l of ["it", "en", "de", "sl"]) {
    const h = main(l);
    assert.ok(h.includes('download="pordenone-nostra-testo.jpg"'), l);
    assert.ok(h.includes('data-video="_OgSNy7hdZs"') && h.includes("https://youtu.be/_OgSNy7hdZs"), l);
    assert.ok(!/<iframe/.test(h.replace(/<details><summary>[^<]*<\/summary><iframe [^>]*loading="lazy"[^>]*><\/iframe><\/details>/, "")), "nessun iframe prima del clic");
    assert.match(h, /<div lang="it"><p>Sotto/);
  }
  assert.ok(existsSync(new URL("../assets/site/download/pordenone-nostra.jpg", import.meta.url)));
});

test("libro Storia di Pordenone: chiuso e lazy, in Download e nella scheda Benedetti, dichiarato nella privacy", () => {
  for (const l of ["it", "en", "de", "sl"]) {
    const h = main(l);
    assert.equal(h.split('<iframe src="https://archive.org/embed/261455"').length, 2, l);
    assert.ok(h.includes('href="https://archive.org/details/261455"'), l);
  }
  assert.equal(w.split("a2.book ? (0, b.jsxs)").length, 3, "entrambe le schede");
  assert.match(w, /id: "benedetti", name: "Famiglia Benedetti", group: "families", book: \{/);
  assert.ok(w.split("(archive.org)").length >= 7, "privacy");
});

test("poster: 10 grafiche vettoriali 9:16 con logo, JPG e SVG scaricabili e sicuri", async () => {
  assert.equal(POSTERS.length, 10);
  for (const [slug] of POSTERS) {
    const file = (f) => new URL("../assets/site/download/poster-" + slug + f, import.meta.url);
    for (const f of [".jpg", ".thumb.jpg", ".svg"]) assert.ok(existsSync(file(f)), slug + f);
    const svg = readFileSync(file(".svg"), "utf8");
    assert.match(svg, /viewBox="0 0 1080 1920"/);
    assert.match(svg, /<title>[^<]+<\/title>/);
    assert.doesNotMatch(svg, /<script|<text|<image|<foreignObject| on\w+=|href=/i, slug);
    assert.ok(w.includes(`"poster-${slug}": "<svg`), "rigenerare la patch: " + slug);
  }
  const r = await image("/download/p.svg", kv);
  assert.equal(r.headers.get("content-type"), "image/svg+xml; charset=utf-8");
  assert.equal(r.headers.get("content-disposition"), "attachment");
  for (const bad of ["/download/x.svg", "/download/constructor.svg"]) assert.equal(await image(bad, kv), null, bad);
});

test("SEO e GEO: JSON-LD ImageGallery per lingua e riga in llms.txt", () => {
  for (const l of ["it", "en", "de", "sl"]) {
    const d = JSON.parse(jsonLd(l, "https://x.test").replace(/^<script[^>]*>|<\/script>$/g, ""));
    assert.equal(d["@type"], "ImageGallery");
    assert.equal(d.inLanguage, l);
    assert.equal(d.associatedMedia.length, 80);
    assert.ok(d.associatedMedia.every((m) => m.name && m.contentUrl.startsWith("https://x.test/download/")), l);
  }
  assert.match(w, /poster tipografici \(JPG e SVG\)/);
});

test("immagini: file presenti, caricate nel KV, solo nomi noti e fuori dal Worker", async () => {
  for (const p of PHOTOS) for (const f of [p[0] + ".jpg", p[0] + ".thumb.jpg"]) assert.ok(existsSync(new URL("../assets/site/download/" + f, import.meta.url)), f);
  assert.doesNotMatch(w, /const __DL_IMG = /);
  assert.equal((await image("/download/selciato.jpg", kv)).headers.get("content-type"), "image/jpeg");
  for (const bad of ["/download/x.jpg", "/download/constructor.jpg", "/download/../a.jpg", "/it/download", "/download/cantieri.jpg"]) assert.equal(await image(bad, kv), null, bad);
  assert.match(w, /await __dlImage\(new URL\(request\.url\)\.pathname, env\)/);
  assert.match(readFileSync(new URL("../tools/deploy.sh", import.meta.url), "utf8"), /upload_download_kv\.py "\$ACC"[\s\S]*workers\/scripts/);
});

test("Worker: sorgente incorporato, rotta, menu n. 24, sitemap; sotto il limite di 64 MiB", () => {
  assert.ok(w.includes(src.trim()), "rigenerare la patch");
  assert.match(w, /__downloadPage\(request, __dm\[1\]\)/);
  for (const ui of ["it", "en", "de", "sl"]) assert.ok(w.includes(`{"href": "/${ui}/download", "n": "24"`), ui);
  assert.match(w, /__SM_CORE = \["natura-parchi", "media-locali", "download"/);
  assert.ok(Buffer.byteLength(w) < 64 * 1024 * 1024);
});

test("poster 9:16 e A4: file presenti e nomi serviti", async () => {
  const env = { EVENTS: { get: async () => "jpg" } };
  for (const s of ["peratoner", "sillabario", "quadrante", "ascii-san-marco", "ascii-palazzo", "pixel-santissima", "pixel-natale"]) {
    for (const f of [".jpg", "-a4.jpg", ".thumb.jpg"]) assert.ok(existsSync(new URL("../assets/site/download/art-" + s + f, import.meta.url)), s + f);
    assert.ok(await image("/download/art-" + s + "-a4.jpg", env), s);
    assert.ok(main("it").includes('download="pordenone-' + s + '-a4.jpg"'), s);
  }
});

test("nome accessibile: contiene il testo visibile (WCAG 2.5.3)", () => {
  for (const l of ["it", "en", "de", "sl"])
    for (const [, name, text] of main(l).matchAll(/<a class="dl-get"[^>]*aria-label="([^"]*)">([^<]*)<\/a>/g))
      if (/9:16|A4/.test(text)) assert.ok(name.startsWith(text), name + " / " + text);
});

test("video: sezione in 4 lingue con descrizione, poster e download; MP4 con Range", async () => {
  for (const l of ["it", "en", "de", "sl"]) {
    const h = main(l);
    for (const [f, k, d] of [["pordenone-bianco-e-nero", "video-bianco-nero", 0], ["pordenone-a-colori", "video-fontana-colore", 1]]) {
      assert.ok(h.includes(`<source src="/download/${f}.mp4" type="video/mp4">`) && h.includes(`download="${f}.mp4"`), l + f);
      assert.ok(h.includes(`aria-describedby="dl-vid-d${d}"`) && h.includes(`poster="/download/${k}-poster.jpg"`), l + f);
    }
  }
  const bytes = new Uint8Array(100).map((_, i) => i);
  const env = { EVENTS: { get: async (k) => (k === "dl:video-bianco-nero" ? bytes.buffer : null) } };
  const rq = (range, method = "GET") => new Request("https://x.test/download/pordenone-bianco-e-nero.mp4", { method, headers: range ? { range } : {} });
  let r = await vid(rq(), env);
  assert.equal(r.status, 200); assert.equal(r.headers.get("accept-ranges"), "bytes"); assert.equal((await r.arrayBuffer()).byteLength, 100);
  r = await vid(rq("bytes=10-19"), env);
  assert.equal(r.status, 206); assert.equal(r.headers.get("content-range"), "bytes 10-19/100"); assert.equal((await r.arrayBuffer()).byteLength, 10);
  r = await vid(rq("bytes=90-"), env); assert.equal(r.headers.get("content-range"), "bytes 90-99/100");
  r = await vid(rq("bytes=-5"), env); assert.equal(r.headers.get("content-range"), "bytes 95-99/100");
  assert.equal((await vid(rq("bytes=500-600"), env)).status, 416);
  assert.equal(await vid(new Request("https://x.test/download/altro.mp4"), env), null);
  for (const f of ["video-bianco-nero", "video-fontana-colore"]) for (const e of [".mp4", "-poster.jpg"]) assert.ok(existsSync(new URL(`../assets/site/download/${f}${e}`, import.meta.url)), f + e);
  assert.equal((await vid(new Request("https://x.test/download/pordenone-a-colori.mp4"), { EVENTS: { get: async (k) => (k === "dl:video-fontana-colore" ? bytes.buffer : null) } })).status, 200);
  assert.ok(w.includes("const __dv = await __dlVideo(request, env)"));
});

test("video: la regola della griglia video ha priorita' su .dl-grid", () => {
  assert.match(src, /\.dl-vid \.dl-vgrid\{grid-template-columns/);
  assert.match(src, /\.dl-vid h3,\.dl-vid p,\.dl-vid \.dl-get\{overflow-wrap:anywhere\}/);
});

test("sfondi 19/12: foto Peratoner e altre, video «Una passeggiata a Pordenone» in 4 lingue", async () => {
  const novita = ["peratoner-interno-rosso", "leone-ghirlande", "cassa-di-risparmio", "portici-panchina", "campanile-mattoni", "san-marco-cielo-uno", "san-marco-cielo-due", "fiume-inverno", "ponte-bagnato", "viole-acqua", "gabbiano-riviera"];
  const env = { EVENTS: { get: async () => "jpg" } };
  for (const n of novita) {
    for (const f of [".jpg", ".thumb.jpg"]) assert.ok(existsSync(new URL("../assets/site/download/" + n + f, import.meta.url)), n + f);
    assert.ok(await image("/download/" + n + ".jpg", env), n);
    for (const l of ["it", "en", "de", "sl"]) assert.ok(main(l).includes(`download="pordenone-${n}.jpg"`), l + n);
  }
  for (const e of [".mp4", "-poster.jpg"]) assert.ok(existsSync(new URL("../assets/site/download/video-passeggiata" + e, import.meta.url)), e);
  for (const l of ["it", "en", "de", "sl"]) {
    const h = main(l);
    assert.ok(h.includes('<source src="/download/pordenone-passeggiata.mp4" type="video/mp4">') && h.includes('download="pordenone-passeggiata.mp4"') && h.includes('poster="/download/video-passeggiata-poster.jpg"'), l);
    assert.ok(h.includes('aria-describedby="dl-vid-d2"'), l);
  }
  const r = await vid(new Request("https://x.test/download/pordenone-passeggiata.mp4"), { EVENTS: { get: async (k) => (k === "dl:video-passeggiata" ? new Uint8Array(10).buffer : null) } });
  assert.equal(r.status, 200);
});

test("logo PCE in verticale: 3 storie 9:16 e 3 post 4:5, file presenti, misure dichiarate esatte, 4 lingue", async () => {
  const env = { EVENTS: { get: async () => "jpg" } };
  const size = (b) => { for (let i = 2; i < b.length;) { const m = b[i + 1]; if (m >= 0xc0 && m <= 0xc2) return [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)]; i += 2 + b.readUInt16BE(i + 2); } };
  for (const [k, h] of [["storia", 1920], ["post", 1350]]) for (const t of ["blu", "avorio", "olivo"]) {
    const n = `logo-${k}-${t}`, file = (f) => readFileSync(new URL(`../assets/site/download/${n}${f}`, import.meta.url));
    assert.deepEqual(size(file(".jpg")), [1080, h], n); assert.deepEqual(size(file(".thumb.jpg")), [360, h / 3], n);
    assert.ok(await image(`/download/${n}.jpg`, env), n);
    for (const l of ["it", "en", "de", "sl"]) assert.ok(main(l).includes(`download="pordenone-${n}.jpg"`), l + n);
    assert.ok(jsonLd("it", "https://x.test").includes(`/download/${n}.jpg","thumbnailUrl":"https://x.test/download/${n}.thumb.jpg","width":1080,"height":${h}`), n);
  }
});
