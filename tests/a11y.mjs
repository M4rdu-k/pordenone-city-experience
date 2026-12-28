// Accessibilità (WCAG 2.1/2.2 A/AA) con axe-core su pagine chiave, 4 lingue, desktop e mobile (390 px).
// Verifica anche: lang del documento, assenza di scorrimento orizzontale e focus visibile da tastiera.
// Richiede: npm i --no-save puppeteer-core axe-core
// Uso: CHROME=/usr/bin/google-chrome node tests/a11y.mjs   (SITE=https://... per un altro host; CONC=4 parallelismo)
import puppeteer from "puppeteer-core";
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
const BASE = process.env.SITE || "https://pordenonecityexperience.com";
const CONC = Number(process.env.CONC || 4);
const axeSrc = readFileSync(createRequire(import.meta.url).resolve("axe-core/axe.min.js"), "utf8");
const pages = ["", "/natura-parchi", "/media-locali", "/download", "/scuole-circoli", "/events", "/discover", "/map", "/guide", "/places", "/itineraries", "/gallery", "/transport", "/privacy", "/accessibility", "/legal-notes", "/gdpr-notice", "/terms-and-conditions", "/music", "/cinema-photography", "/poetry-atlas"];
const it = { "/accessibility": "/accessibilita", "/legal-notes": "/note-legali", "/gdpr-notice": "/informativa-gdpr", "/terms-and-conditions": "/termini-e-condizioni", "/music": "/musica", "/cinema-photography": "/cinema-fotografia", "/poetry-atlas": "/atlante-poesia" };
const VIEWS = [[1280, 900, "desktop"], [390, 844, "mobile"]];
const jobs = [];
for (const [vw, vh, vn] of VIEWS) for (const lang of ["it", "en", "de", "sl"]) for (const p of pages) jobs.push({ vw, vh, vn, lang, path: lang === "it" ? (it[p] || p) : p });
const b = await puppeteer.launch({ executablePath: process.env.CHROME || "/usr/bin/google-chrome", args: ["--no-sandbox"] });
let fail = 0;
async function run(j) {
  let v = [], extra = [];
  for (let tent = 0; tent < 3; tent++) {
    const pg = await b.newPage(); await pg.setViewport({ width: j.vw, height: j.vh });
    // senza animazioni axe misura sempre i colori finali, non i testi a meta' dissolvenza
    await pg.emulateMediaFeatures([{ name: "prefers-reduced-motion", value: "reduce" }]);
    try {
      await pg.goto(`${BASE}/${j.lang}${j.path}`, { waitUntil: "load", timeout: 60000 });
      // mappe, radio e iframe tengono la rete occupata: la quiete si aspetta, ma non blocca il test
      await pg.waitForNetworkIdle({ idleTime: 500, concurrency: 2, timeout: 10000 }).catch(() => {});
      // si misura solo dopo gli script post-idratazione (etichette delle lingue, comparse)
      await pg.waitForFunction(() => !window.__pceReady || window.__pceReady(), { timeout: 20000 }).catch(() => {});
      await new Promise((r) => setTimeout(r, 2500));
      // scorre la pagina per completare le animazioni di comparsa (evita falsi contrasti a opacita parziale)
      await pg.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo(0, y); await new Promise((r) => setTimeout(r, 60)); } scrollTo(0, 0); });
      await new Promise((r) => setTimeout(r, 1200));
      // le comparse GSAP lente finiscono qui, senza misurare testi a meta' dissolvenza
      await pg.waitForFunction(() => [...document.querySelectorAll("[data-gsap], [data-gsap] *")].every((e) => +getComputedStyle(e).opacity > 0.99 || e.closest("[aria-hidden=true]")), { timeout: 5000 }).catch(() => {});
      await pg.evaluate(axeSrc);
      const res = await pg.evaluate(() => axe.run(document, { runOnly: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"] }));
      v = res.violations.filter((x) => x.impact === "serious" || x.impact === "critical");
      extra = await pg.evaluate((lang) => {
        const o = [];
        if ((document.documentElement.lang || "").slice(0, 2) !== lang) o.push("lang-documento");
        if (document.documentElement.scrollWidth - innerWidth > 1) o.push("scorrimento-orizzontale");
        return o;
      }, j.lang);
      // focus visibile: il primo elemento raggiungibile con Tab deve avere un contorno o un'ombra
      await pg.keyboard.press("Tab");
      const fv = await pg.evaluate(() => { const e = document.activeElement; if (!e || e === document.body) return false; const c = getComputedStyle(e); return (c.outlineStyle !== "none" && parseFloat(c.outlineWidth) >= 2) || c.boxShadow !== "none"; });
      if (!fv) extra.push("focus-non-visibile");
      await pg.close();
      if (!v.length && !extra.length) break;
      // pagina di errore del server (limite CPU gratuito a freddo): si riprova dopo una pausa
      if (tent < 2) await new Promise((r) => setTimeout(r, 8000 * (tent + 1)));
    } catch (e) { v = []; extra = []; await pg.close().catch(() => {}); if (tent === 2) throw e; continue; }
  }
  const bad = v.length + extra.length;
  const out = [`${bad ? "FAIL" : "OK  "} ${j.vn} /${j.lang}${j.path} ${v.map((x) => `${x.id}(${x.nodes.length})`).join(" ")} ${extra.join(" ")}`];
  for (const x of v) for (const n of x.nodes.slice(0, 3)) out.push(`      ${x.id} ${n.target.join(" ")} ${n.html.slice(0, 140)}`);
  console.log(out.join("\n"));
  fail += bad;
}
const q = [...jobs];
await Promise.all(Array.from({ length: CONC }, async () => { while (q.length) await run(q.shift()); }));
await b.close();
console.log(fail ? `\n${fail} problemi di accessibilità` : "\nAccessibilità: nessun problema serio o critico");
process.exit(fail ? 1 : 0);
