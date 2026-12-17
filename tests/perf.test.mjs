import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const a = w.indexOf("// ==== Script per pagina"), z = w.indexOf("function __litInjectTts");
const NAMES = ["C3D", "POP", "METEO", "WEBCAM", "UNESCO", "BUSLINES", "FVGLINK", "FI_BLOCK", "SAT", "PARK", "EV"];
const consts = NAMES.map((n) => `const __${n}_JS = "/*${n}*/";`).join("\n");
const lz = new Function(`const __BUILD_ID = "42";\n${consts}\n${w.slice(a, z)}\nreturn { heavy: __lzHeavy, files: __lz, loader: __lzLoader, MAP: __LZ_MAP };`)();

test("pagine che usano gli script pesanti restano invariate (inline); le altre no", () => {
  for (const p of ["/it/map", "/en/map", "/de/events", "/sl/transport", "/it/gallery", "/it/luoghi-di-interesse", "/en/places-of-interest", "/it/discover", ""]) assert.ok(lz.heavy(p), p);
  for (const p of ["/it", "/en", "/it/about", "/it/scrittori", "/it/download", "/it/itineraries", "/it/privacy", "/it/events/miro"]) assert.ok(!lz.heavy(p), p);
});
test("ogni nome della mappa ha un file servibile e viceversa", () => {
  const used = new Set(lz.MAP.flatMap((m) => m[1]));
  assert.deepEqual([...used].sort(), Object.keys(lz.files()).sort());
});
test("loader: carica solo gli script della rotta, anche dopo navigazione interna, senza duplicati", async () => {
  const added = []; let pathname = "/it";
  const hist = { pushState() {}, replaceState() {} }, listeners = {};
  const doc = { body: { appendChild: (s) => added.push(s.src) }, createElement: () => ({}) };
  new Function("location", "document", "history", "addEventListener", "setTimeout", lz.loader())({ get pathname() { return pathname; } }, doc, hist, (e, f) => { listeners[e] = f; }, (f) => f());
  assert.deepEqual(added, []);
  pathname = "/it/map"; hist.pushState();
  assert.deepEqual(added, ["/pce-js/c3d.js?v=42", "/pce-js/pop.js?v=42", "/pce-js/meteo.js?v=42", "/pce-js/webcam.js?v=42", "/pce-js/unesco.js?v=42"]);
  pathname = "/it/events"; hist.replaceState();
  assert.deepEqual(added.slice(5), ["/pce-js/ev.js?v=42", "/pce-js/fiblock.js?v=42", "/pce-js/fvglink.js?v=42"]);
  hist.pushState(); listeners.popstate(); assert.equal(added.length, 8);
});
test("worker: loader solo sulle pagine non pesanti, file su richiesta, cache immutabile per /_next/static", () => {
  assert.ok(w.includes("(__hv ? S(__METEO_JS)") && w.includes(": S(__lzLoader())"));
  assert.ok(w.includes("/^\\/pce-js\\/([a-z0-9]+)\\.js$/") && w.includes('"cache-control": "public, max-age=31536000, immutable"'));
  assert.ok(w.includes('startsWith("/_next/static/")) out.headers.set("cache-control", "public, max-age=31536000, immutable")'));
  assert.ok(w.includes("}, new URL(request.url).pathname));") || w.includes("new URL(request.url).pathname));"));
});
test("home: spazio riservato alla fascia Oggi (nessuno scatto di layout) e rimosso alla costruzione", () => {
  assert.ok(w.includes("html.pce-oggi-wait main::before") && w.includes("--pce-oggi-h"));
  assert.ok(w.includes('h.classList.add(\\"pce-oggi-wait\\")') || w.includes("h.classList.add(\"pce-oggi-wait\")"));
  const i = w.indexOf("const __OGGI_JS"), t = w.slice(i, w.indexOf("\n", i));
  assert.ok((t.match(/pce-oggi-wait/g) || []).length >= 2, "client rimuove la classe");
  assert.ok(t.includes("min-height:var(--pce-oggi-h,0)"));
});
import { statSync } from "node:fs";
test("logo e icone alleggeriti (stesso aspetto, meno byte)", () => {
  const size = (p) => statSync(new URL("../assets/site/" + p, import.meta.url)).size;
  assert.ok(size("logo/full.webp") < 80000 && size("logo/icon.png") < 20000 && size("pwa-192.png") < 20000 && size("logo/apple.png") < 30000);
});
test("script di testa per lo scheletro Oggi: sintassi valida dopo l'escape della stringa", async () => {
  const m = w.match(/const __REV_HEAD = ('(?:[^'\\\n]|\\.)*');/);
  assert.ok(m, "__REV_HEAD");
  const head = eval(m[1]);
  const js = head.match(/<script>(if\(\/\^[^]*?)<\/script>/)[1];
  assert.doesNotThrow(() => new Function(js));
  assert.match(js, /\^\\\/\(it\|en\|de\|sl\)\\\/\?\$/);
});
test("cache di bordo: 7 giorni e nessun render a freddo sui prefetch di Next", () => {
  assert.ok(w.includes('h.set("cache-control", "public, max-age=600, s-maxage=604800")'));
  assert.ok(w.includes('request.headers.get("next-router-prefetch")') && w.includes('x-pce-cache": "SKIP"'));
  const i = w.indexOf("async function __edgeCached("), j = w.indexOf("// ==== fine cache di bordo");
  const f = w.slice(i, j);
  assert.ok(f.indexOf("cache.match(key)") < f.indexOf("next-router-prefetch"), "il prefetch deve poter leggere la cache prima di essere saltato");
  assert.ok(f.indexOf("next-router-prefetch") < f.indexOf("await __ecRebuild(cache, key, produce, ctx)"), "salto prima del render");
});
