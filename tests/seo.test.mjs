import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const src = readFileSync(new URL("../tools/seo-fix.js", import.meta.url), "utf8");
const worker = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const sfHtml = new Function("__SM_CORE", "__SM_PAGES", "__SM_BASE", "__LOGO_OG", src + "; return __sfHtml;")(
  ["", "about", "guide"], [["scrittori", "writers"], ["ospitalita", "hospitality"], ["meteo-informazioni", "weather-information"]], "https://x.test", "https://x.test/og.jpg");
const doc = (head, body = "") => `<html><head>${head}</head><body>${body}</body></html>`;

test("canonical, hreflang, og e JSON-LD completi e senza doppioni", () => {
  const out = sfHtml(doc('<title>Writers</title><meta name="description" content="d"/><link rel="canonical" href="https://x.test/en/writers"/><link rel="alternate" hreflang="it" href="https://x.test/it/scrittori"/><meta property="og:url" content="https://x.test/en/writers"/>'), "/de/writers");
  assert.equal(out.match(/rel="canonical"/g).length, 1);
  assert.ok(out.includes('rel="canonical" href="https://x.test/de/writers"'));
  assert.equal(out.match(/hreflang=/g).length, 5);
  assert.ok(out.includes('property="og:url" content="https://x.test/de/writers"'));
  assert.ok(out.includes("twitter:card") && out.includes("application/ld+json"));
});
test("titolo e descrizione lunghi accorciati, JSON-LD a prova di </script>", () => {
  const out = sfHtml(doc(`<title>${"A".repeat(60)} | Pordenone City Experience</title><meta name="description" content="&lt;/script&gt; ${"parola ".repeat(40)}"/>`), "/it/scrittori");
  assert.ok(out.includes(`<title>${"A".repeat(60)}</title>`));
  assert.ok(/name="description" content="[^"]{1,175}…"/.test(out));
  assert.equal(out.split("</script>").length, 2);
});
test("link corretti nel corpo", () => {
  const out = sfHtml(doc("", '<a href="/de/about">a</a><a href="/de/scrittori#x">b</a><a href="http://www.hotelsantin.it">c</a><a href="http://evil.test">d</a><a href="#eventi">e</a>'), "/de/weather-information");
  assert.ok(out.includes('href="/en/about"') && out.includes('href="/de/writers#x"') && out.includes('href="https://www.hotelsantin.it"'));
  assert.ok(out.includes('href="http://evil.test"') && out.includes('href="/de/discover-friuli-venezia-giulia#eventi"'));
});
test("percorsi senza lingua restano invariati", () => assert.equal(sfHtml(doc("<title>x</title>"), "/api/x"), doc("<title>x</title>")));
test("il worker incorpora la rifinitura e non ha link morti diretti", () => {
  assert.ok(worker.includes(src) && worker.includes("await __seoFix(request"));
  assert.ok(!/"https:\/\/(biblioteca|farmacie|puntoeuropa)\.comune\.pordenone\.it\/citta\//.test(worker));
});

test("Almanacco: nome e link sostituiti anche nel payload RSC", async () => {
  const code = worker.slice(worker.indexOf("async function __almanaccoNavFix"), worker.indexOf("// ==== fine Almanacco"));
  const fix = new Function("__AL_OLD", "__AL_NAME", code + "; return __almanaccoNavFix;")(
    { it: "Cultura e Arti", en: "Culture & Arts", de: "Kultur & Kunst", sl: "Kultura in umetnost" }, "Almanacco di Pordenone");
  const html = String.raw`<a href="/en/culture">Culture &amp; Arts</a> culture\":\"Culture \u0026 Arts\" {\"href\":\"/de/culture\",\"className\":\"x\",\"children\":\"Kultur \u0026 Kunst\"}`;
  const out = await (await fix(new Response(html, { headers: { "content-type": "text/html" } }))).text();
  assert.ok(!/Arts|Kunst|\/culture/.test(out), out);
});
test("idratazione e nomi accessibili", () => {
  assert.ok(worker.includes("if (!hydrated() && ++tries < 40)") && worker.includes("!main.children.length || !hydrated()"));
  assert.ok(worker.includes('aria-label="${T.call} ${__atlEsc(phone)} – ${__atlEsc(name)}">'));
  assert.ok(!worker.includes('aria-roledescription="slide"'));
});
test("rifiniture: testo minimo, pausa della striscia, titoli eventi", () => {
  for (const k of ['{font-size:.6875rem!important}', "b.className='pce-mq-b'", 'el(\\"h2\\", \\"\\", u.h)']) assert.ok(worker.includes(k), k);
});
test("i riquadri aggiunti dal browser aspettano React", () => {
  assert.ok(worker.includes("window.__pceReady = function"));
  assert.equal(worker.split("!window.__pceReady()) return;").length - 1, 5);
});
test("telefoni hotel e anteprime satellitari: nome accessibile coerente", () => {
  assert.ok(!worker.includes('aria-label="${T.call} ${__atlEsc(h.name)}">'));
  assert.ok(worker.includes('im.alt = u.view + \\": \\" + nm(key, l)'));
});
test("pelle grafica: incorporata, allineata al sorgente e rispettosa delle preferenze", () => {
  const css = readFileSync(new URL("../tools/pce-skin.css", import.meta.url), "utf8");
  assert.ok(worker.includes("const __PCE_SKIN = ") && worker.includes('<style id="pce-skin">'));
  const line = worker.slice(worker.indexOf("const __PCE_SKIN = ") + 19).split("\n")[0].replace(/;$/, "");
  assert.equal(JSON.parse(line), css, "rilanciare apply_patch_2026-12-08i_pelle.py");
  for (const k of ["prefers-reduced-motion", "forced-colors", "a11y-hc", "max-width:640px"]) assert.ok(css.includes(k), k);
  assert.ok(!/https?:\/\/(?!www\.w3\.org)/.test(css), "nessuna risorsa esterna (CSP)");
});
test("eventi conclusi fuori dai dati strutturati, gli altri restano", () => {
  const ld = new Function("__SM_CORE", "__SM_PAGES", "__SM_BASE", "__LOGO_OG", src + "; return __sfLd;")([], [], "", "");
  const tag = (o) => `<script type="application/ld+json">${JSON.stringify(o).replace(/</g, "\\u003c")}</script>`;
  const ev = (name, startDate, endDate) => ({ "@type": "Event", name, startDate, endDate });
  const out = ld(tag([ev("finito", "2026-12-03", "2026-12-04"), ev("oggi", "2026-12-08"), ev("</script>", "2027-01-01")]), "2026-12-08");
  assert.ok(!out.includes("finito") && out.includes("oggi") && out.split("</script>").length === 2);
  assert.equal(ld(tag([ev("finito", "2020-01-01")]), "2026-12-08"), "");
  assert.equal(ld(tag({ "@type": "WebPage" }), "2026-12-08"), tag({ "@type": "WebPage" }));
});
test("titoli accorciati e llms.txt con l'eccezione di licenza", () => {
  const head = sfHtml(doc("<title>x</title>"), "/de");
  assert.ok(head.includes("<title>Pordenone City Experience — Reiseführer: Menschen, Orte, Events</title>"));
  assert.ok(worker.includes("mantengono la licenza indicata alla fonte"));
});
test("senza lingua preferita il passaggio a /it è permanente, per i browser no", () => {
  const code = worker.slice(worker.indexOf("function __permLang"), worker.indexOf("// ==== fine reindirizzamento stabile"));
  const fix = new Function(code + "; return __permLang;")();
  const run = (path, location, headers = {}) => fix(new Request("https://x.test" + path, { headers }), new Response(null, { status: 307, headers: { location } })).status;
  assert.equal(run("/", "/it"), 308);
  assert.equal(run("/transport", "https://x.test/it/transport"), 308);
  assert.equal(run("/", "/de", { "accept-language": "de" }), 307);
  assert.equal(run("/", "/it", { "accept-language": "it" }), 307);
  assert.equal(run("/", "/de"), 307);
  assert.equal(run("/", "https://altro.test/it"), 307);
  assert.ok(worker.includes("return __permLang(request, await __edgeCached("));
});
test("tasto accessibilità: verticale, con la scritta visibile", () => {
  const css = readFileSync(new URL("../tools/pce-skin.css", import.meta.url), "utf8");
  assert.ok(css.includes("html #a11y-fab{writing-mode:vertical-rl;text-orientation:upright"));
  assert.ok(css.includes("width:1.5rem;min-width:1.5rem")); // 24px: minimo WCAG 2.5.8
  assert.ok(css.includes("width:1.125rem!important"));
  assert.ok(!/#a11y-fab[^{]*\{[^}]*font-size:0/.test(css));
});
test("video: descrizione sempre presente e uploadDate con fuso orario", () => {
  const code = worker.slice(worker.indexOf("function __ytDecode"), worker.indexOf("function __ytMonth"));
  const { parse, ld } = new Function(code + "; return { parse: __ytParse, ld: __ytLd };")();
  const [v] = parse("<entry><yt:videoId>abcdefghijk</yt:videoId><title>T</title><published>2026-12-05T14:47:34+00:00</published><media:description>Uno\n\n&amp; due</media:description></entry>");
  assert.equal(v.published, "2026-12-05");
  assert.deepEqual(ld(v, "S"), { description: "Uno & due", uploadDate: "2026-12-05T14:47:34+00:00" });
  assert.deepEqual(ld({ title: "T", published: "2026-12-05" }, "S"), { description: "T — S", uploadDate: "2026-12-05T00:00:00+00:00" });
  assert.deepEqual(ld({ title: "T", published: null }, "S"), { description: "T — S" });
  assert.ok(worker.includes("...__ytLd(v, T.title)"));
});
