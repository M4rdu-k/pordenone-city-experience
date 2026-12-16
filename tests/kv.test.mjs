import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync, statSync } from "node:fs";
const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const kvDir = new URL("../assets/kv/", import.meta.url);
const files = readdirSync(kvDir).flatMap((g) => readdirSync(new URL(g + "/", kvDir)).map((f) => [g, f.replace(/\.[a-z]+$/, ""), f]));
const types = (() => { const i = w.indexOf("const __KV_IMG_TYPES = ") + 23; return JSON.parse(w.slice(i, w.indexOf(";\n", i))); })();

test("Worker leggero: nessuna immagine base64 incorporata, sotto 14 MB", () => {
  assert.ok(statSync(new URL("../worker/worker.patched.mjs", import.meta.url)).size < 14e6);
  assert.ok(!/const __(LIT|SAT|PARK)_IMG|const __STEMMA_B64|const __REV_ICONS/.test(w));
});
test("Ogni file di assets/kv e' nella mappa tipi con il content-type giusto (e viceversa)", () => {
  const mime = { webp: "image/webp", png: "image/png", jpg: "image/jpeg" };
  for (const [g, n, f] of files) assert.equal(types[g]?.[n], mime[f.split(".").pop()], g + "/" + f);
  assert.equal(Object.values(types).reduce((a, g) => a + Object.keys(g).length, 0), files.length);
});
test("__kvImage: legge dal KV, tipi e cache corretti, 404 per sconosciute, nessun KV per altre rotte", async () => {
  const i = w.indexOf("async function __kvImage"), src = w.slice(i, w.indexOf("\n}\n", i) + 3);
  const kvImage = new Function("__KV_IMG_TYPES", src + "; return __kvImage;")(types);
  const calls = [];
  const env = { EVENTS: { get: async (k) => (calls.push(k), new Blob(["x"]).stream()) } };
  const req = (p, method = "GET") => ({ url: "https://x.test" + p, method });
  const a = await kvImage(req("/img/sat/a.webp"), env);
  assert.equal(a.headers.get("content-type"), "image/webp");
  assert.match(a.headers.get("cache-control"), /immutable/);
  assert.deepEqual(calls, ["img:sat:a"]);
  const ic = await kvImage(req("/pce-icon-192.png"), env);
  assert.equal(ic.headers.get("content-type"), "image/png");
  assert.ok(!/immutable/.test(ic.headers.get("cache-control")));
  assert.equal(await kvImage(req("/letterati/non-esiste.webp"), env), null);
  assert.equal(await kvImage(req("/img/sat/z.webp"), env), null);
  assert.equal(await kvImage(req("/img/sat/a.webp", "POST"), env), null);
  assert.equal(await kvImage(req("/it"), env), null);
  assert.equal(await kvImage(req("/letterati/__proto__.webp"), env), null);
  assert.equal(calls.length, 2);
  assert.equal((await kvImage(req("/media/stemma-pordenone.png", "HEAD"), env)).body, null);
});
test("Upload KV: una chiave img:<gruppo>:<nome> per ogni file", async () => {
  const up = readFileSync(new URL("../tools/upload_download_kv.py", import.meta.url), "utf8");
  assert.ok(up.includes('"img:%s:%s"') && up.includes('"assets/kv"'));
});
