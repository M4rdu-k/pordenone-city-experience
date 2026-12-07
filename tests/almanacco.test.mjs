import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");

test("menu: «Cultura e Arti» sostituita da «Almanacco di Pordenone» in tutte le lingue", () => {
  for (const ui of ["it", "en", "de", "sl"]) {
    assert.ok(w.includes(`{"href": "/${ui}/almanacco", "n": "05", "t": "Almanacco di Pordenone"}`), ui);
    assert.ok(!w.includes(`{"href": "/${ui}/culture", "n": "05"`), ui);
  }
});
test("proxy dell'Almanacco: origine fissa, solo GET/HEAD, incorniciabile solo dal sito", () => {
  assert.match(w, /const __AL_ORIGIN = "https:\/\/pordenone-oggi\.mnc3l1t3\.workers\.dev"/);
  assert.match(w, /target\.origin !== __AL_ORIGIN/);
  assert.match(w, /frame-ancestors 'none'", "frame-ancestors 'self'"/);
  assert.match(w, /status: 405/);
});
test("rotte: /xx/almanacco servita, /xx/culture reindirizzata, Next incapsulato", () => {
  assert.match(w, /__almanaccoRoute\(request\)/);
  assert.match(w, /location: "\/" \+ c\[1\] \+ "\/almanacco"/);
  assert.match(w, /__almanaccoNavFix\(__litInjectTts/);
});
test("nessun segreto nel Worker", () => {
  assert.ok(!/cfut_[A-Za-z0-9]{20,}/.test(w));
});
