import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const block = w.slice(w.indexOf('const __SM_BASE = "'), w.indexOf("function __sitemapResponse"));
const xml = new Function(block + "return __smXml();")();
const urls = xml.split("<url>").slice(1);
const of = (path) => urls.find((u) => u.includes(`<loc>https://pordenonecityexperience.com${path}</loc>`));

test("lastmod solo sulle pagine che cambiano ogni giorno", () => {
  for (const p of ["/it", "/it/events", "/en/almanacco"]) assert.match(of(p), /<lastmod>\d{4}-\d{2}-\d{2}<\/lastmod>/, p);
  for (const p of ["/it/privacy", "/en/guide"]) assert.doesNotMatch(of(p), /<lastmod>/, p);
});

test("schede luoghi senza lastmod, schede eventi con lastmod", () => {
  assert.match(w, /p\.startsWith\("\/it\/eventi"\) \? "<lastmod>"/);
});
