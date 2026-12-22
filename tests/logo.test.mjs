import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const b64 = (p) => readFileSync(new URL("../assets/site/" + p, import.meta.url)).toString("base64");

test("logo PCE: icone del sito e della PWA incorporate, nessun riferimento alla vecchia versione", () => {
  for (const [key, f] of [["logo-apple", "apple.png"], ["logo-full", "full.webp"], ["logo-icon", "icon.png"], ["logo-stemma", "stemma.webp"], ["logo-og", "og.jpg"]])
    assert.ok(w.includes(`"${key}": "${b64("logo/" + f)}"`), key);
  for (const f of ["pwa-192.png", "pwa-512.png", "pwa-maskable-512.png"]) assert.ok(w.includes(b64(f)), f);
  assert.doesNotMatch(w, /letterati\/logo-[a-z]+\.(png|jpg|webp)\?v=(9|1[01])\b|logo-(stemma|full)\.webp\?v=12/);
  assert.doesNotMatch(w, /width(: ?|=\\?")40(, ?|\\?" )height(: ?|=\\?")49/);
});

test("logo ingrandito in testata, pie' di pagina e home", () => {
  assert.ok(w.includes('a.group>img[src^="/letterati/logo-stemma.webp"]{width:4rem;height:4rem'));
  assert.ok(w.includes(".pce-logo-band img{display:block;width:min(22rem,82%)"));
});

test("logo PCE: testo alternativo in 4 lingue, script di testata con nome nuovo, greca e ventaglio nella pelle", () => {
  assert.equal((w.match(/pordenonecityexperience\.com: (la P è|the P is|Das P ist|črka P je)/g) || []).length, 4);
  assert.doesNotMatch(w, /coat of arms and wordmark|egcubcce-p(19|20|21)/);
  assert.ok(w.includes('width="800" height="800"'));
  const css = readFileSync(new URL("../tools/pce-skin.css", import.meta.url), "utf8");
  assert.ok(w.includes("const __PCE_SKIN = " + JSON.stringify(css)), "rilanciare la patch");
  assert.match(css, /forced-colors:active\)\{html footer\.on-dark::before/);
  assert.match(css, /a11y-hc footer\.on-dark::before\{display:none\}/);
});

test("testi leggibili sul cubetto di porfido piu' chiaro (WCAG 4,5:1)", () => {
  assert.doesNotMatch(w, /#0c1621|rgba\((12, ?22, ?33|19, ?41, ?75)/i);
  const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  const lum = (c) => { const [r, g, b] = c.map((v) => (v /= 255) <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const over = (f, b, a) => f.map((v, i) => v * a + b[i] * (1 - a));
  const cr = (a, b) => (Math.max(lum(a), lum(b)) + 0.05) / (Math.min(lum(a), lum(b)) + 0.05);
  const ivory = rgb("#f4f1ea");
  for (const bg of ["#0f213d", "#233f66"].map(rgb)) { assert.ok(cr(over(ivory, bg, 0.78), bg) >= 4.5); assert.ok(cr(rgb("#e3b45f"), bg) >= 4.5); }
});

test("vecchio sigillo tolto dai poster: bollo PCE negli SVG pubblicati e nel worker", () => {
  const m = JSON.parse(/^const __DL_SVG = (.*);$/m.exec(w)[1]);
  assert.equal(Object.keys(m).length, 10);
  for (const [k, v] of Object.entries(m)) {
    assert.equal(v, readFileSync(new URL(`../assets/site/download/${k}.svg`, import.meta.url), "utf8"), k);
    assert.ok(v.includes('fill="#071b51"') && !v.includes('id="sc"'), k);
  }
});
