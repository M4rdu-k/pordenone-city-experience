// Dopo il deploy la cache di bordo è vuota: i render a freddo in parallelo possono dare 5xx.
// Scalda tutte le pagine della sitemap una alla volta, con attese crescenti, prima degli audit.
const BASE = process.env.SITE || "https://pordenonecityexperience.com";
const xml = await (await fetch(BASE + "/sitemap.xml")).text();
let n = 0; // schede evento/luogo: una ogni 40, come l'audit
const urls = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]).filter((u) => !/\/it\/(eventi|mappa)(\/|$)/.test(u) || n++ % 40 === 0);
let failed = 0;
for (const u of urls) {
  let ok = false;
  for (let t = 0; t < 3 && !ok; t++) {
    try {
      const r = await fetch(u); ok = r.status === 200;
      if (!ok && t === 0) console.log("ERRORE", r.status, u, r.headers.get("cf-ray"), (await r.text()).slice(0, 400).replace(/\s+/g, " "));
    } catch (e) { console.log("RETE", u, String(e)); }
    if (!ok) await new Promise((r) => setTimeout(r, 2000 * (t + 1)));
  }
  if (!ok) { failed++; console.log("NON SCALDATA", u); }
}
console.log(`scaldate ${urls.length - failed}/${urls.length}`);
