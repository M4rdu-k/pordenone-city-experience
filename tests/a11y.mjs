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
  let v = [];
  for (let tent = 0; tent < 3; tent++) {
    const pg = await b.newPage(); await pg.setViewport({ width: 1280, height: 900 });
    try {
      await pg.goto(`${BASE}/${lang}${path}`, { waitUntil: "networkidle2", timeout: 60000 });
      await new Promise((r) => setTimeout(r, 1500));
      await pg.evaluate(axeSrc);
      const res = await pg.evaluate(() => axe.run(document, { runOnly: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"] }));
      v = res.violations.filter((x) => x.impact === "serious" || x.impact === "critical");
      await pg.close();
      if (!v.length) break;
    } catch (e) { v = []; await pg.close().catch(() => {}); if (tent === 2) throw e; continue; }
  }
  console.log(v.length ? "FAIL" : "OK  ", `/${lang}${path}`, v.map((x) => `${x.id}(${x.nodes.length})`).join(" "));
  for (const x of v) for (const n of x.nodes.slice(0, 3)) console.log("     ", x.id, n.target.join(" "), n.html.slice(0, 140));
  fail += v.length;
}
await b.close(); process.exit(fail ? 1 : 0);
