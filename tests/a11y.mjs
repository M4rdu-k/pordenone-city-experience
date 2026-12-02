// Accessibilità (WCAG 2.1 A/AA) con axe-core su pagine chiave in 4 lingue. Richiede: npm i --no-save puppeteer-core axe-core
// Uso: CHROME=/usr/bin/google-chrome node tests/a11y.mjs
import puppeteer from "puppeteer-core";
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
const BASE = process.env.SITE || "https://pordenonecityexperience.com";
const axeSrc = readFileSync(createRequire(import.meta.url).resolve("axe-core/axe.min.js"), "utf8");
const pages = ["", "/events", "/discover", "/map", "/privacy", "/accessibility", "/legal-notes", "/gdpr-notice", "/terms-and-conditions", "/music", "/cinema-photography", "/poetry-atlas"];
const it = { "/accessibility": "/accessibilita", "/legal-notes": "/note-legali", "/gdpr-notice": "/informativa-gdpr", "/terms-and-conditions": "/termini-e-condizioni", "/music": "/musica", "/cinema-photography": "/cinema-fotografia", "/poetry-atlas": "/atlante-poesia" };
const b = await puppeteer.launch({ executablePath: process.env.CHROME || "/usr/bin/google-chrome", args: ["--no-sandbox"] });
let fail = 0;
for (const lang of ["it", "en", "de", "sl"]) for (const p of pages) {
  const path = lang === "it" ? (it[p] || p) : p;
  const pg = await b.newPage(); await pg.setViewport({ width: 1280, height: 900 });
  await pg.goto(`${BASE}/${lang}${path}`, { waitUntil: "networkidle2", timeout: 60000 });
  await pg.evaluate(axeSrc);
  const res = await pg.evaluate(() => axe.run(document, { runOnly: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"] }));
  const v = res.violations.filter((x) => x.impact === "serious" || x.impact === "critical");
  console.log(v.length ? "FAIL" : "OK  ", `/${lang}${path}`, v.map((x) => `${x.id}(${x.nodes.length})`).join(" "));
  fail += v.length; await pg.close();
}
await b.close(); process.exit(fail ? 1 : 0);
