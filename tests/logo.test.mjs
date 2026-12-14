import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const b64 = (p) => readFileSync(new URL("../assets/site/" + p, import.meta.url)).toString("base64");

test("sigillo: icone del sito e della PWA incorporate, nessun riferimento alla vecchia versione", () => {
  for (const [key, f] of [["logo-apple", "apple.png"], ["logo-full", "full.webp"], ["logo-icon", "icon.png"], ["logo-stemma", "stemma.webp"], ["logo-og", "og.jpg"]])
    assert.ok(w.includes(`"${key}": "${b64("logo/" + f)}"`), key);
  for (const f of ["pwa-192.png", "pwa-512.png", "pwa-maskable-512.png"]) assert.ok(w.includes(b64(f)), f);
  assert.doesNotMatch(w, /letterati\/logo-[a-z]+\.(png|jpg|webp)\?v=9/);
  assert.doesNotMatch(w, /width(: ?|=\\?")40(, ?|\\?" )height(: ?|=\\?")49/);
});

test("logo ingrandito in testata, pie' di pagina e home", () => {
  assert.ok(w.includes('a.group>img[src^="/letterati/logo-stemma.webp"]{width:3.5rem;height:3.5rem'));
  assert.ok(w.includes(".pce-logo-band img{display:block;width:min(22rem,82%)"));
});
