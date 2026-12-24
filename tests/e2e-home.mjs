// E2E della home (4 lingue): skip link, menu accessibile, cifre lining, manifest, JSON-LD Event, hero, contatori, mobile.
// Richiede: npm i --no-save puppeteer-core
// Uso: CHROME=/usr/bin/google-chrome node tests/e2e-home.mjs   (SITE=https://... per un altro host)
import { readFileSync } from "node:fs";
import puppeteer from "puppeteer-core";

const BASE = process.env.SITE || "https://pordenonecityexperience.com";
const LANGS = ["it", "en", "de", "sl"];
const b = await puppeteer.launch({ executablePath: process.env.CHROME || "/usr/bin/google-chrome", args: ["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"] });
let fail = 0;
const check = (ok, msg) => { if (!ok) fail++; console.log(`${ok ? "OK  " : "FAIL"} ${msg}`); };
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

async function open(lang, w = 1280, h = 900) {
  const pg = await b.newPage();
  pg.errors = [];
  pg.on("pageerror", (e) => pg.errors.push(String(e.message).slice(0, 80)));
  await pg.setViewport({ width: w, height: h });
  await pg.goto(`${BASE}/${lang}`, { waitUntil: "networkidle2", timeout: 90000 });
  await wait(2500);
  return pg;
}

for (const lang of LANGS) {
  const pg = await open(lang);
  const tag = `/${lang}`;
  check(!pg.errors.length, `${tag} nessun errore JavaScript o di idratazione ${pg.errors.join(" | ")}`);

  // skip link: primo Tab, poi Invio porta a #main
  await pg.keyboard.press("Tab");
  const skip = await pg.evaluate(() => { const a = document.activeElement; return { href: a.getAttribute("href"), visible: a.getBoundingClientRect().top >= 0 }; });
  check(skip.href === "#main" && skip.visible, `${tag} skip link raggiungibile con Tab e visibile`);

  // cifre lining sui titoli e nelle date
  const lnum = await pg.evaluate(() => getComputedStyle(document.querySelector("h2")).fontFeatureSettings);
  check(/lnum/.test(lnum), `${tag} cifre lining attive (${lnum})`);

  // manifest + icone
  const man = await pg.evaluate(async () => {
    const l = document.querySelector('link[rel="manifest"]'); if (!l) return null;
    const r = await fetch(l.href); const j = await r.json();
    const ic = await Promise.all(j.icons.map(async (i) => (await fetch(i.src)).status));
    return { status: r.status, name: j.name, icons: ic };
  });
  check(man && man.status === 200 && man.icons.every((s) => s === 200), `${tag} manifest e icone servite`);

  // JSON-LD
  const ld = await pg.evaluate(() => [...document.querySelectorAll('script[type="application/ld+json"]')].flatMap((s) => JSON.parse(s.textContent)["@graph"] || []).filter((n) => n["@type"] === "Event").length);
  check(ld === 6, `${tag} JSON-LD con 6 Event (trovati ${ld})`);

  // hero
  const hero = await pg.evaluate(() => { const i = document.querySelector("img[fetchpriority=high]"); return i && { srcset: i.getAttribute("srcset"), sizes: i.getAttribute("sizes") }; });
  check(hero && /1280w/.test(hero.srcset) && hero.sizes === "min(100vw, 1280px)", `${tag} hero con srcset 960/1280/1920`);

  // contatori: valore finale per screen reader
  const cnt = await pg.evaluate(() => [...document.querySelectorAll('[data-gsap="count"]')].every((n) => n.getAttribute("aria-hidden") === "true" && n.nextElementSibling?.textContent === n.getAttribute("data-value")));
  check(cnt, `${tag} contatori con valore finale accessibile`);

  // menu: dialog, trap, Esc
  await pg.click('header button[aria-controls="mobile-menu"]');
  await wait(1200);
  const menu = await pg.evaluate(() => { const m = document.getElementById("mobile-menu"); return m && { role: m.getAttribute("role"), modal: m.getAttribute("aria-modal"), label: m.getAttribute("aria-label"), main: document.querySelector("main").inert }; });
  check(menu && menu.role === "dialog" && menu.modal === "true" && menu.label && menu.main, `${tag} menu: role=dialog, aria-modal, etichetta, main inert`);
  let leaked = 0;
  for (let i = 0; i < 30; i++) {
    await pg.keyboard.press("Tab");
    if (!(await pg.evaluate(() => { const m = document.getElementById("mobile-menu"); const t = document.querySelector('header button[aria-controls="mobile-menu"]'); return !!m && (m.contains(document.activeElement) || document.activeElement === t); }))) leaked++;
  }
  check(leaked === 0, `${tag} focus trap: nessuna fuga dal menu in 30 Tab`);
  await pg.keyboard.press("Escape");
  await wait(800);
  const closed = await pg.evaluate(() => ({ open: !!document.getElementById("mobile-menu"), inert: document.querySelector("main").inert, focus: document.activeElement.getAttribute("aria-controls") }));
  check(!closed.open && !closed.inert && closed.focus === "mobile-menu", `${tag} Esc chiude il menu e restituisce il focus al pulsante`);
  await pg.close();
}

// mobile 390: niente scorrimento orizzontale, etichetta statistiche corretta (it)
{
  const pg = await open("it", 390, 844);
  await pg.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo(0, y); await new Promise((r) => setTimeout(r, 60)); } });
  await wait(1500);
  const r = await pg.evaluate(() => ({ over: document.documentElement.scrollWidth - innerWidth, labels: [...document.querySelectorAll('section[aria-label$="in numeri"] .label')].map((l) => l.textContent.trim()) }));
  check(r.over <= 1, `/it mobile: nessuno scorrimento orizzontale (${r.over}px)`);
  check(r.labels[1] === "Luoghi in mappa", `/it statistiche: etichetta "${r.labels[1]}"`);
  await pg.close();
}

// download: poster scaricabili, player del brano solo al clic, 4 lingue
for (const lang of ["it", "en", "de", "sl"]) {
  const pg = await b.newPage();
  await pg.setViewport({ width: 390, height: 844 });
  await pg.goto(`${BASE}/${lang}/download`, { waitUntil: "networkidle2", timeout: 90000 });
  const d = await pg.evaluate(async () => {
    const links = [...document.querySelectorAll("a[download]")];
    const svg = await fetch(document.querySelector('a[download$=".svg"]').href);
    const jpg = await Promise.all([...document.querySelectorAll(".dl img[src^='/download/'], a[download$='.jpg']")].map((e) => fetch(e.src || e.href).then((r) => r.status)));
    return { jpg: jpg.filter((s) => s !== 200).length, links: links.length, iframe: !!document.querySelector(".dl-player iframe"), svg: svg.status + " " + svg.headers.get("content-type"), over: document.documentElement.scrollWidth - innerWidth };
  });
  check(d.links === 100 && d.over <= 1, `/${lang}/download: ${d.links} download, scorrimento ${d.over}px`);
  check(d.svg.startsWith("200 image/svg+xml"), `/${lang}/download: SVG servito (${d.svg})`);
  check(d.jpg === 0, `/${lang}/download: immagini JPG servite (${d.jpg} mancanti)`);
  check(!d.iframe, `/${lang}/download: nessun iframe prima del clic`);
  await pg.focus(".dl-play");
  await pg.keyboard.press("Enter");
  const src = await pg.evaluate(() => document.querySelector(".dl-player iframe")?.src || "");
  check(src.startsWith("https://www.youtube-nocookie.com/embed/"), `/${lang}/download: player avviato da tastiera`);
  await pg.close();
}

// mappa 3D: il motore Cesium parte davvero con la CSP del Worker (origin non la invia, quindi si aggiunge qui)
{
  const pg = await b.newPage();
  const csp = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8").match(/set\("content-security-policy", "(default-src [^"]+)"\)/)[1];
  await pg.setRequestInterception(true);
  pg.on("request", async (q) => {
    if (!(q.isNavigationRequest() && q.frame() === pg.mainFrame())) return q.continue();
    const r = await fetch(q.url());
    q.respond({ status: r.status, contentType: "text/html; charset=utf-8", headers: { "content-security-policy": csp }, body: await r.text() });
  });
  await pg.goto(`${BASE}/it/map`, { waitUntil: "networkidle2", timeout: 90000 });
  await pg.waitForSelector("#c3d-go", { timeout: 30000 });
  await pg.evaluate(() => document.getElementById("c3d-go").click());
  await pg.waitForSelector(".c3d-tools, .c3d-err", { timeout: 90000 }).catch(() => {});
  const m = await pg.evaluate(() => ({ err: document.querySelector(".c3d-err")?.textContent || "", cv: !!document.querySelector("#c3d-cv canvas"), tools: !!document.querySelector(".c3d-tools") }));
  check(m.cv && m.tools && !m.err, `/it/map: mappa 3D Cesium avviata ${m.err}`);
  const wk = await pg.evaluate(() => new Promise((ok) => {
    const x = new Worker(URL.createObjectURL(new Blob([`import "${window.CESIUM_BASE_URL}Workers/createGeometry.js"; postMessage(1)`], { type: "text/javascript" })), { type: "module" });
    x.onmessage = () => ok(true); x.onerror = () => ok(false); setTimeout(() => ok(false), 20000);
  }));
  check(wk, "/it/map: worker di Cesium (terreno ed edifici) ammessi dalla CSP");
  await pg.close();
}

await b.close();
console.log(fail ? `\n${fail} controlli falliti` : "\nE2E home: tutti i controlli superati");
process.exit(fail ? 1 : 0);
