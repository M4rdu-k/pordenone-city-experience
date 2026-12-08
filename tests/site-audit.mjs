// Verifica del sito pubblicato (solo lettura): sitemap, lingue, hreflang, intestazioni di sicurezza.
// Uso: node tests/site-audit.mjs   (SITE=https://... per un altro indirizzo)
const BASE = process.env.SITE || "https://pordenonecityexperience.com";
const LANGS = ["it", "en", "de", "sl"];
const CARD = /\/it\/(eventi|mappa)(\/|$)/;
let fail = 0;
const bad = (m) => { console.log("FAIL", m); fail++; };
const xml = await (await fetch(BASE + "/sitemap.xml")).text();
const locs = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
console.log("sitemap:", locs.length, "URL");
if (locs.length < 100) bad("sitemap troppo corta");
if (new Set(locs).size !== locs.length) bad("URL duplicati in sitemap");
const set = new Set(locs);
// ogni voce ha le alternative hreflang in tutte le lingue e queste sono a loro volta in sitemap
for (const block of xml.split("<url>").slice(1)) {
  const loc = block.match(/<loc>([^<]+)/)[1];
  const alts = [...block.matchAll(/hreflang="([^"]+)" href="([^"]+)"/g)];
  // /about esiste solo in it/en (de e sl rimandano a /en/about)
  // le schede evento/luogo esistono solo in italiano
  const need = CARD.test(loc) ? ["it"] : /\/(it|en)\/about$/.test(loc) ? ["it", "en"] : LANGS;
  for (const l of need) if (!alts.some((a) => a[1] === l)) bad(`${loc}: manca hreflang ${l}`);
  for (const a of alts) if (!set.has(a[2])) bad(`${loc}: alternativa ${a[1]} non in sitemap (${a[2]})`);
}
// ogni URL risponde 200, con lang coerente, titolo e un solo h1 (delle schede, tutte dallo stesso modello, una ogni 40)
let n40 = 0;
const todo = locs.filter((u) => !CARD.test(u) || n40++ % 40 === 0);
const pool = 3; let i = 0;
// i render a freddo (query unica) possono dare 5xx transitori: fino a 4 tentativi con attesa crescente
async function get(u) {
  let r;
  for (let t = 0; t < 4; t++) {
    r = await fetch(u + "?audit=" + Date.now() + t);
    if (r.status < 500) return r;
    await new Promise((ok) => setTimeout(ok, 1500 * (t + 1)));
  }
  return r;
}
await Promise.all(Array.from({ length: pool }, async () => {
  while (i < todo.length) {
    const u = todo[i++];
    const r = await get(u);
    if (r.status !== 200) { bad(`${r.status} ${u}`); continue; }
    const h = await r.text();
    const lang = u.replace(BASE, "").split("/")[1];
    if (!new RegExp(`<html[^>]*lang="${lang}`).test(h)) bad(`lang errato ${u}`);
    if (!/<title>[^<]{5,}/.test(h)) bad(`titolo mancante ${u}`);
    const n = (h.match(/<h1[\s>]/g) || []).length;
    if (n !== 1) bad(`${n} h1 in ${u}`);
  }
}));
const r = await fetch(BASE + "/it");
for (const k of ["strict-transport-security", "x-content-type-options", "x-frame-options", "referrer-policy", "content-security-policy", "permissions-policy"]) {
  if (!r.headers.get(k)) bad("intestazione assente: " + k);
}
const rb = await (await fetch(BASE + "/robots.txt")).text();
if (!rb.includes("Sitemap:")) bad("robots.txt senza Sitemap");
console.log(fail ? `${fail} problemi` : "audit OK");
process.exit(fail ? 1 : 0);
