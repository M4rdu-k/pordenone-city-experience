// Genera una copia statica del sito pubblicato: pagine HTML della sitemap + tutti gli asset che le pagine richiamano.
// Uso: SITE=https://... OUT=dist-static node tools/static/mirror.mjs
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { dirname, join } from "node:path";
const CANON = "https://pordenonecityexperience.com";
const BASE = (process.env.SITE || "https://pordenonecityexperience.com").replace(/\/$/, "");
const OUT = process.env.OUT || "dist-static";
const POOL = Number(process.env.POOL || 4);
// il corpo si legge qui dentro: una connessione caduta a meta' scaricamento fa ripartire il tentativo
const get = async (u, n = 8) => {
  let r;
  for (let t = 0; t < n; t++) {
    try { r = await fetch(u, { redirect: "manual", headers: { "user-agent": "pce-static-mirror/1" } }); if (r.status < 500) return new Response(await r.arrayBuffer(), r); } catch (e) { r = null; }
    await new Promise((ok) => setTimeout(ok, 1500 * (t + 1)));
  }
  return r;
};
const save = async (rel, data) => { const f = join(OUT, rel); await mkdir(dirname(f), { recursive: true }); await writeFile(f, data); };
const pool = async (items, fn) => { let i = 0; await Promise.all(Array.from({ length: POOL }, async () => { while (i < items.length) await fn(items[i++]); })); };

const xml = await (await get(BASE + "/sitemap.xml")).text();
const pages = [...new Set([...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => new URL(m[1]).pathname.replace(/\/$/, "") || "/"))].filter((p) => p !== "/");
console.log("pagine in sitemap:", pages.length);

const assets = new Set(), seen = new Set(), skipped = [], failed = [];
const ASSET_RE = /(?<![\w.\-/])(?:\/_next\/static\/[\w@.\-/%]+\.[a-z0-9]+|\/(?:images|letterati|media|fonts|icons|favicon|vendor)[\w@.\-/%]*\.(?:webp|png|jpe?g|svg|gif|avif|ico|woff2?|ttf|mp4|webm|json|css|m?js))/gi;
const chunkRe = /static\/(?:chunks|media)\/[\w@.\-/%]+\.(?:js|css|woff2?|png|webp|svg|json)/g;
const collect = (text, from) => {
  if (from && from.endsWith(".css")) for (const m of text.matchAll(/url\(\s*["']?([^"')\s]+)["']?\s*\)/g)) { if (!/^(data:|https?:)/.test(m[1])) { try { const u = new URL(m[1], BASE + from); assets.add(u.pathname); } catch {} } }
  for (const m of text.matchAll(ASSET_RE)) assets.add(m[0].replace(/\\u002F/g, "/"));
  for (const m of text.matchAll(chunkRe)) assets.add("/_next/" + m[0]);
};

let ok = 0;
await pool(pages, async (p) => {
  const r = await get(BASE + p);
  let html = r && r.status === 200 ? await r.text() : "";
  if (!html.includes("<html") || /noindex/.test(r.headers.get("x-robots-tag") || "")) { skipped.push([p, r && r.status]); return; }
  html = html.replaceAll(BASE, CANON); await save((p.slice(1) || "index") + ".html", html); ok++; collect(html);
});
console.log("pagine salvate:", ok, "saltate:", skipped.length);
if (skipped.length) console.log(JSON.stringify(skipped.slice(0, 20)));

// chiusura transitiva: JS/CSS richiamano altri chunk, font e immagini
const queue = [...assets];
while (queue.length) {
  const batch = queue.splice(0, queue.length).filter((a) => !seen.has(a));
  await pool(batch, async (a) => {
    seen.add(a);
    let u; try { u = new URL(a, BASE); } catch { return; }
    const r = await get(u.href.replace(/%25/g, "%"));
    if (!r || r.status !== 200) { failed.push([a, r && r.status]); return; }
    const buf = Buffer.from(await r.arrayBuffer());
    await save(decodeURIComponent(u.pathname).slice(1), buf);
    if (/\.(js|css)$/.test(u.pathname)) { const before = new Set(assets); collect(buf.toString("utf8"), u.pathname); for (const x of assets) if (!before.has(x) && !seen.has(x)) queue.push(x); }
  });
}
console.log("asset:", seen.size, "non scaricati:", failed.length);
if (failed.length) console.log(JSON.stringify(failed.slice(0, 30)));

// intestazioni di sicurezza copiate dalla home pubblicata (stesse del Worker)
const h = (await get((process.env.HEADERS_FROM || BASE).replace(/\/$/, "") + "/it")).headers;
const keep = ["strict-transport-security", "x-content-type-options", "referrer-policy", "permissions-policy", "x-frame-options", "content-security-policy", "content-security-policy-report-only"];
if (keep.filter((k) => h.get(k)).length < 5) { console.error("header di sicurezza mancanti: mirror annullato"); process.exit(1); }
// La CSP si legge dal Worker nel repo: l'apex serve questa stessa copia, quindi prenderla da li' la congelerebbe per sempre
const csp = (await readFile(new URL("../../worker/worker.patched.mjs", import.meta.url), "utf8")).match(/set\("content-security-policy", "(default-src [^"]+)"\)/)?.[1];
if (!csp) { console.error("CSP non trovata nel Worker: mirror annullato"); process.exit(1); }
const lines = ["/*", ...keep.filter((k) => h.get(k) && k !== "content-security-policy-report-only" && k !== "content-security-policy").map((k) => `  ${k}: ${h.get(k)}`), `  content-security-policy: ${csp}`, "/_next/static/*", "  cache-control: public, max-age=31536000, immutable", "/images/*", "  cache-control: public, max-age=31536000, immutable", "/vendor/*.mjs", "  content-type: text/javascript"];
await save("_headers", lines.join("\n") + "\n");
await save("_mirror.json", JSON.stringify({ at: new Date().toISOString(), pages: ok, assets: seen.size - failed.length }));
if (ok < pages.length * 0.95 || failed.length > seen.size * 0.02) { console.error("mirror incompleto"); process.exit(1); }
