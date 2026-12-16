// Test unitari della revisione 2026-12-07 (CSS, JS, manifest, JSON-LD, testi). Nessuna rete, nessuna dipendenza.
// Uso: node --test tests/revisione.test.mjs
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const worker = readFileSync(join(root, "worker/worker.patched.mjs"), "utf8");

/** Legge il letterale (stringa o oggetto JSON) assegnato a `const NAME = ...;` nel Worker. */
function literal(name) {
  const key = `const ${name} = `;
  const at = worker.indexOf(key);
  assert.ok(at >= 0, `${name} mancante nel Worker`);
  const start = at + key.length;
  if (worker[start] === '"') {
    let i = start + 1;
    while (worker[i] !== '"') i += worker[i] === "\\" ? 2 : 1;
    return JSON.parse(worker.slice(start, i + 1));
  }
  const open = worker[start], close = open === "{" ? "}" : "]";
  let depth = 0, inStr = false;
  for (let i = start; i < worker.length; i++) {
    const c = worker[i];
    if (inStr) { if (c === "\\") i++; else if (c === '"') inStr = false; continue; }
    if (c === '"') inStr = true;
    else if (c === open) depth++;
    else if (c === close && --depth === 0) return JSON.parse(worker.slice(start, i + 1));
  }
  throw new Error(`${name}: letterale non chiuso`);
}

const lum = (hex) => {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255).map((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};
const contrast = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };

test("CSS: colori con contrasto WCAG AA (>= 4.5:1) su avorio e bianco", () => {
  const css = literal("__REV_CSS");
  const gold = /--color-gold-deep:(#[0-9a-f]{6})/i.exec(css)?.[1];
  const slate = /--color-slate:(#[0-9a-f]{6})/i.exec(css)?.[1];
  assert.ok(gold && slate, "variabili colore mancanti");
  for (const bg of ["#f4f1ea", "#ffffff"]) {
    assert.ok(contrast(gold, bg) >= 4.5, `oro scuro ${gold} su ${bg}: ${contrast(gold, bg).toFixed(2)}`);
    assert.ok(contrast(slate, bg) >= 4.5, `ardesia ${slate} su ${bg}: ${contrast(slate, bg).toFixed(2)}`);
  }
});

test("CSS: cifre lining, maschera titoli senza tagli, area di tocco 44px", () => {
  const css = literal("__REV_CSS");
  assert.match(css, /font-feature-settings:"lnum" 1/);
  assert.match(css, /\[data-gsap="split"\] span:has\(>\.gsap-word\)\{padding-block:\.14em!important/);
  assert.match(css, /article\.card summary\{[^}]*min-height:2\.75rem/);
});

test("JS: compila, niente backtick né ${} (sta dentro una stringa del Worker), idempotente", () => {
  const js = literal("__REV_JS");
  assert.doesNotThrow(() => new Function(js));
  assert.ok(!js.includes("`") && !js.includes("${"));
  assert.match(js, /window\.__rev/);
  for (const lang of ["it", "en", "de", "sl"]) assert.match(js, new RegExp(`${lang}:'`), `testi ${lang} mancanti`);
});

test("JS idratazione: ripristina il manifest dopo React", () => {
  const js = literal("__REV_JS2");
  assert.doesNotThrow(() => new Function(js));
  assert.ok(!js.includes("`") && !js.includes("${"));
  assert.match(js, /link\[rel="manifest"\]/);
  assert.match(js, /MutationObserver/);
  const added = [];
  const doc = { readyState: "complete", querySelector: () => null, createElement: () => ({}), head: { appendChild: (n) => added.push(n) }, addEventListener() {}, documentElement: {} };
  new Function("document", "window", "MutationObserver", "setTimeout", "clearTimeout", js)(doc, { addEventListener: (t, f) => { if (t === "load") f(); } }, class { observe() {} disconnect() {} }, (f) => { f(); return 0; }, () => {});
  assert.ok(added.length >= 1); assert.equal(added[0].href, "/manifest.webmanifest");
});

test("JS revisione: parte solo a idratazione finita (evita errore React #418)", () => {
  const js = literal("__REV_JS");
  assert.match(js, /__reactFiber/);
  assert.match(js, /readyState==='complete'/);
  assert.match(js, /function go\(\)/);
  assert.match(js, /setTimeout\(go,1500\)/);
});

test("JS: menu con role=dialog, aria-modal, focus trap e inert", () => {
  const js = literal("__REV_JS");
  assert.match(js, /setAttribute\('role','dialog'\)/);
  assert.match(js, /setAttribute\('aria-modal','true'\)/);
  assert.match(js, /e\.key!=='Tab'/);
  assert.match(js, /\.inert=open/);
});

test("Manifest: campi richiesti, icone raggiungibili e PNG validi", () => {
  const m = literal("__REV_MANIFEST");
  const icons = Object.fromEntries(["pce-icon-192", "pce-icon-512", "pce-icon-maskable-512"].map((n) => ["/" + n + ".png", readFileSync(join(root, "assets/kv/icon", n + ".png")).toString("base64")]));
  assert.ok(worker.includes("__kvImage") && worker.includes('"icon": {'));
  for (const k of ["name", "short_name", "start_url", "scope", "display", "theme_color", "background_color", "icons"]) assert.ok(m[k], k);
  assert.equal(m.display, "standalone");
  assert.ok(m.icons.some((i) => i.sizes === "192x192") && m.icons.some((i) => i.sizes === "512x512"));
  assert.ok(m.icons.some((i) => i.purpose === "maskable"));
  for (const i of m.icons) {
    assert.ok(icons[i.src], `icona ${i.src} non servita`);
    const bytes = Buffer.from(icons[i.src], "base64");
    assert.deepEqual([...bytes.subarray(0, 4)], [0x89, 0x50, 0x4e, 0x47], `${i.src} non è un PNG`);
    assert.equal(bytes.readUInt32BE(16), parseInt(i.sizes, 10), `${i.src}: larghezza diversa da ${i.sizes}`);
  }
  assert.match(worker, /rel=\\"manifest\\" href=\\"\/manifest\.webmanifest\\"|rel="manifest" href="\/manifest\.webmanifest"/);
});

test("JSON-LD Event: 6 eventi x 4 lingue, date ISO coerenti, coincide con data/home-events-ld.json", () => {
  const ev = literal("__REV_EV");
  const file = JSON.parse(readFileSync(join(root, "data/home-events-ld.json"), "utf8"));
  assert.deepEqual(ev, file);
  for (const lang of ["it", "en", "de", "sl"]) {
    assert.equal(ev[lang].length, 6, lang);
    for (const e of ev[lang]) {
      assert.equal(e["@type"], "Event");
      assert.match(e.startDate, /^\d{4}-\d{2}-\d{2}$/);
      assert.ok(e.endDate >= e.startDate, e.name);
      assert.ok(e.name && e.description && e.location?.name && e.url.includes(`/${lang}#event-`), e.name);
      assert.ok(!Number.isNaN(Date.parse(e.startDate)));
    }
  }
});

test("Testi: itinerari non più segnaposto in it/en/de/sl", () => {
  assert.ok(!worker.includes("Gli itinerari saranno costruiti"));
  assert.ok(!worker.includes("Die Routen werden auf Grundlage"));
  assert.ok(!worker.includes("Poti bodo zgrajene"));
  assert.ok(!worker.includes("Itineraries will be built"));
  assert.ok(worker.includes("Diciassette percorsi"));
  assert.ok(worker.includes("Seventeen routes"));
  assert.ok(worker.includes("Siebzehn Routen"));
  assert.ok(worker.includes("Sedemnajst poti"));
});

test("Hero: srcset 960/1280/1920 e sizes limitato a 1280px", () => {
  // generato dal componente React (server e client coerenti): niente rewrite HTMLRewriter, che causava l'errore #418
  assert.equal((worker.match(/\/1920px-", "\/1280px-"/g) || []).length, 3);
  assert.equal((worker.match(/e && c2 === "100vw" \? "min\(100vw, 1280px\)" : c2/g) || []).length, 3);
  assert.ok(!worker.includes('.on("img[fetchpriority=high]"'), "rewrite server dell'hero reintrodotto: rompe l'idratazione");
});

test("Pulsante Accessibilita': nell'intestazione dopo l'idratazione, pannello sotto l'intestazione", () => {
  const js = readFileSync(new URL("../tools/a11y-panel.js", import.meta.url), "utf8");
  assert.equal(JSON.parse(worker.match(/^const __A11Y_JS = (.*);$/m)[1]), js);
  assert.match(js, /__pceReady/);
  assert.match(js, /g\.insertBefore\(fab, g\.lastElementChild\)/);
  assert.match(js, /#a11y-fab\{flex:none;min-width:2\.75rem;min-height:2\.75rem/);
  assert.match(js, /#a11y-p\{position:fixed;right:max\(\.75rem[^}]*top:5\.25rem/);
});

test("Cache di bordo: BUILD_ID presente e numerico", () => {
  assert.match(worker, /const __BUILD_ID = "\d{10}";/);
});
test("deploy: se Cloudflare rifiuta il caricamento la pipeline fallisce", () => {
  assert.ok(readFileSync(join(root, "tools/deploy.sh"), "utf8").includes('sys.exit(0 if d.get("success") else 1)'));
});
test("deploy: la cache si scalda prima dell'audit", () => {
  const y = readFileSync(join(root, ".github/workflows/deploy.yml"), "utf8");
  assert.ok(y.indexOf("tools/warm.mjs") > 0 && y.indexOf("tools/warm.mjs") < y.indexOf("tests/site-audit.mjs"));
});
test("link lingua: il nome accessibile inizia col testo visibile (WCAG 2.5.3)", () => {
  assert.match(readFileSync(join(root, "tools/a11y-panel.js"), "utf8"), /a\[hreflang\]\[aria-label\][\s\S]{0,400}v \+ " - " \+ l/);
});
