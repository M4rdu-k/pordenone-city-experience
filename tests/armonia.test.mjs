import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
const read = (p) => readFileSync(new URL("../" + p, import.meta.url), "utf8");
const w = read("worker/worker.patched.mjs"), foot = JSON.parse(read("tools/data/footer.json"));

test("palette: niente verdi scuri, quasi neri o verde fuori marchio", () => {
  for (const c of ["#10261f", "#10202e", "#13263a", "#1d3a34", "#16324a", "#16a34a"]) assert.ok(!w.includes(c), c);
});
test("schede: niente fasce spesse dorate ne' angoli asimmetrici", () => {
  assert.doesNotMatch(w, /border-(?:left|top):[34]px solid (?:var\(--color-gold,)?#e3b45f/);
  assert.doesNotMatch(w, /border-radius:2px [\d.]+rem 2px 2px/);
});
test("firma: una sola per pagina, nel pie' di pagina", () => {
  assert.doesNotMatch(w, /(?:sc|ml|np)-sign/);
  for (const l of ["it", "en", "de", "sl"]) assert.equal(foot[l].split("Realised by MNC Software Development").length, 2, l);
});
test("pie' di pagina completo: stesse voci del menu React, in 4 lingue", () => {
  const a = w.indexOf("const __FN_GROUPS"), groups = new Function(w.slice(a, w.indexOf("];", a) + 2) + "return __FN_GROUPS")();
  const slugs = new Set(groups.flatMap(([h, kids]) => (h ? [h, ...kids] : kids)));
  const count = (l) => new Set([...foot[l].matchAll(/href="\/(?:it|en|de|sl)\/([^"#]+)"/g)].map((m) => m[1])).size;
  for (const l of ["it", "en", "de", "sl"]) assert.equal(count(l), slugs.size + 5, l + ": rigenera tools/data/footer.json");
  assert.match(w, /!body\.includes\("pce-fnav"\)\) body = body\.replace/);
});
test("poster: solo i colori del tondo, niente tinte della vecchia palette", () => {
  const dir = new URL("../assets/site/download/", import.meta.url), old = /#(?:0c1f3d|c8101c|e0ac33|2f7d5b|003a9e|8d3a22|b85c38|4a0f17|7a1020|b3162a)\b/i;
  const svgs = readdirSync(dir).filter((f) => f.endsWith(".svg"));
  assert.equal(svgs.length, 10);
  for (const f of svgs) assert.doesNotMatch(readFileSync(new URL(f, dir), "utf8"), old, f);
});
test("immagini di /download: cache KV breve, dopo un rilascio si vedono subito quelle nuove", () => assert.match(w, /EVENTS\.get\("dl:" \+ m\[1\], \{ type: "stream", cacheTtl: 60 \}\)/));
test("sfondi: blu spento e scuro; il blu acceso resta solo in logo e poster", () => {
  assert.doesNotMatch(w.replace(/^const __DL_SVG = .*$/m, ""), /(?:#|%23)(?:071b51|05143d|0e275f|122d6b|1d4288)\b|rgba\(07, ?27, ?81/i);
  assert.ok(w.includes("--color-navy:#0f213d"));
});
