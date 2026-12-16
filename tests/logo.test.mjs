import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const b64 = (p) => readFileSync(new URL("../assets/site/" + p, import.meta.url)).toString("base64");

import { readdirSync } from "node:fs";
const kv = (rel) => { const [g, n] = rel.split("/"); const f = readdirSync(new URL("../assets/kv/" + g, import.meta.url)).find((x) => x.replace(/\.[a-z]+$/, "") === n); return readFileSync(new URL("../assets/kv/" + g + "/" + f, import.meta.url)).toString("base64"); };
test("sigillo: icone del sito e della PWA incorporate, nessun riferimento alla vecchia versione", () => {
  // le immagini stanno in assets/kv (caricate nel KV al deploy) e devono coincidere con i file sorgente
  for (const [key, f] of [["logo-apple", "apple.png"], ["logo-full", "full.webp"], ["logo-icon", "icon.png"], ["logo-stemma", "stemma.webp"], ["logo-og", "og.jpg"]]) {
    assert.ok(w.includes(`"${key}": "image/`), key);
    assert.equal(kv("lit/" + key), b64("logo/" + f), key);
  }
  for (const [f, k] of [["pwa-192.png", "pce-icon-192"], ["pwa-512.png", "pce-icon-512"], ["pwa-maskable-512.png", "pce-icon-maskable-512"]]) assert.equal(kv("icon/" + k), b64(f), f);
  assert.doesNotMatch(w, /letterati\/logo-[a-z]+\.(png|jpg|webp)\?v=9/);
  assert.doesNotMatch(w, /width(: ?|=\\?")40(, ?|\\?" )height(: ?|=\\?")49/);
});

test("logo ingrandito in testata, pie' di pagina e home", () => {
  assert.ok(w.includes('a.group>img[src^="/letterati/logo-stemma.webp"]{width:4rem;height:4rem'));
  assert.ok(w.includes(".pce-logo-band img{display:block;width:min(22rem,82%)"));
});
