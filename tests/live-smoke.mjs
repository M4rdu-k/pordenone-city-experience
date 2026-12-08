// Controllo del sito pubblicato (solo lettura). Uso: node tests/live-smoke.mjs
const BASE = process.env.SITE || "https://pordenonecityexperience.com";
const ok = ["/it", "/en", "/it/gallery", "/it/ricerca-scienza", "/it/scrittori", "/robots.txt", "/llms.txt", "/sitemap.xml",
  "/llms-full.txt", "/it/eventi", "/it/eventi/miro", "/it/mappa", "/it/mappa/palazzo-del-fumetto", "/pce-gap.js"];
let fail = 0;
for (const p of ok) {
  const r = await fetch(BASE + p, { redirect: "follow" });
  const good = r.status === 200;
  console.log(good ? "OK  " : "FAIL", r.status, p);
  if (!good) fail++;
}
const nf = await fetch(BASE + "/it/pagina-che-non-esiste");
console.log(nf.status === 404 ? "OK  " : "FAIL", nf.status, "/it/pagina-che-non-esiste (atteso 404)");
if (nf.status !== 404) fail++;
const h = await fetch(BASE + "/it");
for (const k of ["strict-transport-security", "x-content-type-options"]) {
  const v = h.headers.get(k);
  console.log(v ? "OK  " : "WARN", "header", k, v ?? "assente");
}
// ogni script richiamato dalla home deve esistere (un 404 blocca menu e interazioni)
for (const src of new Set((await h.text()).match(/\/_next\/static\/[^"'\\ ]+\.js/g))) {
  const s = (await fetch(BASE + src)).status;
  if (s !== 200) { console.log("FAIL", s, src); fail++; }
}
// indicizzazione: senza lingua preferita / porta a /it in modo permanente, con la lingua resta temporaneo
for (const [al, want] of [["", 308], ["de", 307]]) {
  const r = await fetch(BASE + "/", { redirect: "manual", headers: { "accept-language": al } });
  console.log(r.status === want ? "OK  " : "FAIL", r.status, `/ accept-language="${al}" (atteso ${want})`);
  if (r.status !== want) fail++;
}
process.exit(fail ? 1 : 0);
