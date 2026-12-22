// Pubblica dist-static come asset di un Worker di prova (piano gratuito). Il token arriva solo da CLOUDFLARE_API_TOKEN.
import { readdirSync, readFileSync, statSync } from "node:fs";
import { join, extname } from "node:path";
import { blake3 } from "@noble/hashes/blake3.js";

const TOKEN = process.env.CLOUDFLARE_API_TOKEN;
if (!TOKEN) throw new Error("imposta CLOUDFLARE_API_TOKEN");
const NAME = process.env.WORKER_NAME || "pce-static";
const DIR = process.env.OUT || "dist-static";
const KV_EVENTS = "a7f7c426464e4b71a605cd4a19201679";
const D1_SNAP = "55ef9bd1-8a97-47ed-8649-c3e50aea308b";
const API = "https://api.cloudflare.com/client/v4";
const call = async (path, init = {}, token = TOKEN) => {
  const r = await fetch(API + path, { ...init, headers: { Authorization: `Bearer ${token}`, ...(init.headers || {}) } });
  const j = await r.json().catch(() => ({}));
  if (!j.success) throw new Error(`${init.method || "GET"} ${path} -> ${r.status} ${JSON.stringify(j.errors || j).slice(0, 400)}`);
  return j.result;
};

const acc = (await call("/accounts"))[0].id;
const files = [];
const headersTxt = readFileSync(join(DIR, "_headers"), "utf8"); // va nella config degli asset, non nel manifest
(function walk(d, rel = "") {
  for (const e of readdirSync(d, { withFileTypes: true })) {
    const p = join(d, e.name), r = rel + "/" + e.name;
    if (e.isDirectory()) walk(p, r); else if (e.name !== "_mirror.json" && !(rel === "" && e.name === "_headers")) files.push({ path: r, abs: p, size: statSync(p).size });
  }
})(DIR);
for (const f of files) {
  const b64 = readFileSync(f.abs).toString("base64");
  f.b64 = b64;
  f.hash = Buffer.from(blake3(new TextEncoder().encode(b64 + extname(f.path).slice(1)))).toString("hex").slice(0, 32);
}
if (files.length > 20000) throw new Error("oltre 20.000 file: limite piano gratuito");
const mime = { ".html": "text/html", ".js": "application/javascript", ".mjs": "application/javascript", ".css": "text/css", ".json": "application/json", ".woff2": "font/woff2", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".svg": "image/svg+xml", ".ico": "image/x-icon", ".txt": "text/plain", ".xml": "application/xml" };
const manifest = Object.fromEntries(files.map((f) => [f.path, { hash: f.hash, size: f.size }]));
const session = await call(`/accounts/${acc}/workers/scripts/${NAME}/assets-upload-session`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ manifest }) });
let jwt = session.jwt;
const byHash = new Map(files.map((f) => [f.hash, f]));
console.log(`file ${files.length}, da caricare in ${session.buckets.length} lotti`);
for (const bucket of session.buckets) {
  const fd = new FormData();
  for (const h of bucket) { const f = byHash.get(h); fd.append(h, new Blob([f.b64], { type: mime[extname(f.path)] || "application/octet-stream" }), h); }
  const r = await fetch(`${API}/accounts/${acc}/workers/assets/upload?base64=true`, { method: "POST", headers: { Authorization: `Bearer ${session.jwt}` }, body: fd });
  const j = await r.json();
  if (!j.success) throw new Error("upload asset: " + JSON.stringify(j.errors));
  if (j.result && j.result.jwt) jwt = j.result.jwt;
}

// Worker = lo stesso codice del sito vero; gli asset statici hanno la precedenza, il Worker risponde a /api, /img ecc.
const code = readFileSync("worker/worker.patched.mjs", "utf8").replace(/const __SM_LASTMOD = "\d{4}-\d{2}-\d{2}"/, `const __SM_LASTMOD = "${new Date().toISOString().slice(0, 10)}"`);
const meta = {
  main_module: "worker.patched.mjs", compatibility_date: "2026-11-01", compatibility_flags: ["nodejs_compat", "global_fetch_strictly_public"],
  assets: { jwt, config: { html_handling: "auto-trailing-slash", not_found_handling: "none", _headers: headersTxt } },
  bindings: [{ type: "assets", name: "ASSETS" }, { type: "kv_namespace", name: "EVENTS", namespace_id: KV_EVENTS }, { type: "d1", name: "SNAP", id: D1_SNAP }],
  observability: { enabled: true, head_sampling_rate: 1 },
};
const fd = new FormData();
fd.append("metadata", new Blob([JSON.stringify(meta)], { type: "application/json" }));
fd.append("worker.patched.mjs", new Blob([code], { type: "application/javascript+module" }), "worker.patched.mjs");
await call(`/accounts/${acc}/workers/scripts/${NAME}`, { method: "PUT", body: fd });
await call(`/accounts/${acc}/workers/scripts/${NAME}/subdomain`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ enabled: true, previews_enabled: false }) });
const sub = (await call(`/accounts/${acc}/workers/subdomain`)).subdomain;
console.log(`pubblicato: https://${NAME}.${sub}.workers.dev`);
