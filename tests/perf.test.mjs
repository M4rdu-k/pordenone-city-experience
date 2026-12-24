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
test("copie delle pagine in D1: lettura prima del render, scrittura dopo, build nuova, binding in deploy", async () => {
  assert.ok(w.includes("let __snapEnv = null;") && w.includes("__snapEnv = env;"));
  const i = w.indexOf("async function __edgeCached("), j = w.indexOf("// ==== fine cache di bordo");
  const f = w.slice(i, j);
  assert.ok(f.indexOf("cache.match(key)") < f.indexOf("__snapGet(key.url)"), "prima la cache locale");
  assert.ok(f.indexOf("__snapGet(key.url)") < f.indexOf("next-router-prefetch"), "D1 prima del salto prefetch");
  assert.ok(f.indexOf("__snapGet(key.url)") < f.indexOf("await __ecRebuild(cache, key, produce, ctx)"), "D1 prima del render");
  assert.ok(w.includes("__snapPut(key.url, sh, new TextDecoder().decode(buf))"));
  assert.ok(Number(w.match(/__BUILD_ID = "(\d+)"/)[1]) > 1796280967, "build aggiornata");
  const { readFileSync } = await import("node:fs");
  assert.ok(readFileSync(new URL("../tools/deploy.sh", import.meta.url), "utf8").includes('"type":"d1","name":"SNAP"'));
});
test("D1: senza binding SNAP o con errore, __snapGet/__snapPut non rompono nulla", async () => {
  const src = w.slice(w.indexOf("let __snapEnv = null;"), w.indexOf("// ==== fine cache di bordo"));
  const fns = src.slice(0, src.indexOf("const __ecInflight") > 0 ? src.indexOf("const __ecInflight") : src.length);
  const body = w.slice(w.indexOf("let __snapEnv = null;"), w.indexOf("function __ecStorable"));
  const mk = new Function("__BUILD_ID", body + "; return { get: __snapGet, put: __snapPut, set: (e) => { __snapEnv = e; } };");
  const m = mk("1");
  assert.equal(await m.get("k"), null);
  await m.put("k", new Headers({ "x-pce-cached-at": "1" }), "x");
  const rows = new Map();
  const db = { prepare: (q) => ({ bind: (...a) => ({
    first: async () => rows.get(a[0]) || null,
    run: async () => { if (/INSERT/.test(q)) rows.set(a[0], { t: a[1], h: a[2], b: a[3] }); } }) }) };
  m.set({ SNAP: db });
  await m.put("k2", new Headers({ "x-pce-cached-at": "5", "content-type": "text/html" }), "<p>è</p>");
  const g = await m.get("k2");
  assert.equal(g.t, 5); assert.equal(g.b, "<p>è</p>"); assert.equal(new Headers(g.h).get("content-type"), "text/html");
  m.set({ SNAP: { prepare: () => { throw new Error("boom"); } } });
  assert.equal(await m.get("k2"), null);
  await m.put("k3", new Headers({ "x-pce-cached-at": "1" }), "x");
});

test("PSI: hero WebP incorporato, titoli fascia Oggi non h2/h3, chunk e gap.js immutabili", () => {
  assert.ok(w.includes("__HERO_WEBP") && w.includes("/img/hero/corso-960.webp") && w.includes("/img/hero/corso-1280.webp"));
  assert.ok(!w.includes('srcset: { 960: "/img/wc/thumb/4/46/Corso_Vittorio_Emanuele_II_Pordenone.JPG/960px-'));
  assert.ok(w.includes('el(\\"p\\", \\"oh2\\", L.h)') && !w.includes('el(\\"h2\\", null, L.h)'));
  assert.ok(w.includes('"/pce-gap.js") { const r = plain(__GP_JS, "text/javascript"); r.headers.set("cache-control", "public, max-age=31536000, immutable")'));
  assert.match(w, /const __BUILD_ID = "\d{10}"/);
});
test("meteo e webcam: niente new Function/eval (la CSP li blocca) e il riquadro si avvia", () => {
  const l = w.split("\n").find((x) => x.startsWith("const __METEO_JS = "));
  const js = JSON.parse(l.slice("const __METEO_JS = ".length, -1));
  assert.ok(!/new Function|\beval\(/.test(js));
  assert.doesNotThrow(() => new Function(js));
  let shadow = 0, tick;
  const host = { shadowRoot: null, attachShadow() { shadow++; throw new Error("stop"); } };
  const document = { getElementById: (id) => (id === "pce-meteo" ? host : null), querySelector: () => ({ insertAdjacentElement() {} }), createElement: () => ({ style: {} }) };
  new Function("location", "document", "window", "setInterval", "clearInterval", "console", js)({ pathname: "/it/map" }, document, {}, (f) => { tick ??= f; }, () => {}, { error() {} });
  tick();
  assert.equal(shadow, 1);
});
test("mappa: da 1024px sta nella stessa riga di webcam e qualita' dell'aria", () => {
  const css = JSON.parse(w.match(/^const __REV_CSS = (.*);$/m)[1]).split("/*pce-mappa-affiancata*/");
  assert.equal(css.length, 2);
  assert.ok(css[1].startsWith("@media(min-width:1024px){"));
  assert.equal(css[1].match(/grid-area:2\/1/g).length, 2);
  assert.equal(css[1].split("{").length, css[1].split("}").length);
});
