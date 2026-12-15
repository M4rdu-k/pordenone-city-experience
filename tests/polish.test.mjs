import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const css = w.slice(w.indexOf("/*hm-polish*/"), w.indexOf("/*hm-polish*/") + 700);
test("ritocco Hallmark presente una sola volta", () => assert.equal(w.split("/*hm-polish*/").length, 2));
test("focus dei campi: navy, mai oro (contrasto >= 3:1)", () => {
  assert.match(css, /body input:focus-visible[^{]*\{outline:3px solid #0c1621!important/);
  assert.doesNotMatch(css, /outline:[^;}]*#e3b45f/);
});
test("bordo dei campi piu' scuro del 25% navy", () => assert.match(css, /border-color:#5f6b7a/));
test("target tattile minimo 44px", () => assert.match(css, /\.min-h-11\{min-height:2\.75rem\}/));
test("nessuno script o origine esterna aggiunti", () => assert.doesNotMatch(css, /https?:|<script|@import|url\(/));
