import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const a = w.indexOf("const __FN_GROUPS"), z = w.indexOf("// ==== fine nav footer ====");
const jsx = (type, props, key) => ({ type, props, key });
const footNav = new Function("__socInner", w.slice(a, z) + "; return __footNav;")((t) => t);
const tree = footNav(jsx, jsx, "A", (k) => k);
const hrefs = [];
const walk = (n) => { if (!n || typeof n !== "object") return; if (n.type === "A") hrefs.push(n.props.href); [].concat(n.props?.children ?? []).forEach(walk); };
walk(tree);
const SLUGS = ["sport-asd","carburanti-energia-bandi","events","origini-della-citta","discover","map","culture","musei-mostre","itineraries","atlante-poesia","scrittori","artisti","cinema-fotografia","musica","radio","ricerca-scienza","locali-storici","meteo-informazioni","giunta","fiere","gallery","guide","transport","natura-parchi","media-locali","download","scuole-circoli","about"];
const navs = tree.props.children.filter((n) => n.type === "nav");
test("footer: due nav con aria-label (esplora e legale)", () => { assert.deepEqual(navs.map((n) => [n.type, n.props["aria-label"]]), [["nav", "footer.explore"], ["nav", "footer.legal.title"]]); });
test("footer: privacy, accessibilita', GDPR, termini e note legali sempre presenti", () => {
  for (const c of ["p", "a", "g", "t", "n"]) assert.ok(hrefs.includes("/footer.legal." + c + ".u"), c);
});
test("messaggi legali in tutte e 4 le lingue", () => { assert.equal((w.match(/legal\\?": ?\{/g) || []).length, 4); });
test("footer: ogni pagina compare una sola volta", () => assert.deepEqual(hrefs.filter((h) => !h.startsWith("/footer.legal.")).sort(), SLUGS.map((s) => "/" + s).sort()));
test("home: i quattro numeri sono link alle pagine giuste", () => {
  for (const h of ['href: "/events"', 'href: "/map"', 'href: "/discover"', 'href: "/itineraries"']) assert.ok(w.includes(h), h);
  assert.match(w, /className: "pce-stat p-8"/);
});
test("CSS aggiunto senza origini esterne", () => { const i = w.indexOf(".pce-stat{"); assert.doesNotMatch(w.slice(i, w.indexOf("\n", i)), /https?:|@import|url\(/); });
test("tema chiaro dichiarato in ogni pagina (niente scurimento automatico)", () => {
  const vp = w.split('<meta name="viewport" content="width=device-width, initial-scale=1"/>').length - 1;
  assert.equal(w.split('<meta name="color-scheme" content="light"/>').length - 1, vp + 1); // + __REV_HEAD
  assert.match(w, /\/\*pce-light\*\/:root\{color-scheme:light\}/);
});
test("le etichette legali esistono davvero nei messaggi it/en (percorso footer.legal)", () => {
  for (const intro of ['"footer":{"legal":{"title":"Informazioni legali"', '"footer":{"legal":{"title":"Legal information"']) assert.ok(w.includes(intro), intro);
  for (const l of ["Rechtliche Informationen", "Pravne informacije"]) assert.ok(w.includes('\\"footer\\": {\\"legal\\": {\\"title\\": \\"' + l), l);
  assert.doesNotMatch(w, /t\("legal\./);
});
test("pagina Il progetto: testo it/en, route /about, nessun segnaposto", () => {
  const i = w.indexOf("const __AB_TXT"), t = w.slice(i, w.indexOf("\n", i));
  for (const f of ["sviluppatore, appassionato di cultura, musica e fotografia e residente a Pordenone", "luoghi e agli eventi della sua amata citt", "developer who lives in Pordenone"]) assert.ok(t.replace(/\\u00e0/g, "à").includes(f) || t.includes(f), f);
  assert.ok(w.includes('"/it/about": ["it", "about"]') && w.includes('"/en/about": ["en", "about"]'));
  assert.ok(w.includes('kind === "about" ? __acPageHtml(loc, css, '));
});
test("__atlCss non legge una pagina intercettata dal worker (evita ricorsione infinita)", () => {
  const i = w.indexOf("async function __atlCss"), body = w.slice(i, w.indexOf("\n}\n", i));
  const m = /fetch\(origin \+ "([^"]+)"/.exec(body);
  assert.ok(m, "fetch non trovato");
  const routes = w.slice(w.indexOf("const __ATL_ROUTES"), w.indexOf("\n", w.indexOf("const __ATL_ROUTES")));
  assert.ok(!routes.includes('"' + m[1] + '"'), m[1] + " e' una route del worker");
});
test("Il progetto: de/sl con testo proprio, nessun redirect /de|sl/about", () => {
  const i = w.indexOf("const __AB_TXT"), t = JSON.parse(w.slice(i + 17, w.indexOf("\n", i)).replace(/;$/, ""));
  for (const l of ["it", "en", "de", "sl"]) assert.equal(t[l].sec.length, 5, l);
  assert.ok(t.de.sec[0].b[0][1].includes("Pordenone lebt") && t.sl.sec[0].b[0][1].includes("živi v Pordenonu"));
  assert.ok(w.includes('ui === "de" || ui === "sl" ? { en: __AB_TXT[ui] } : __AB_TXT'));
  assert.ok(!w.includes('u.pathname === "/de/about"'));
});
test("meteo: la scheda Mangiare e dormire parla di locali, non di pasticcerie, in 4 lingue", () => {
  const i = w.indexOf("const __MT_TXT"), t = w.slice(i, w.indexOf("\n", i));
  for (const x of ["Ristoranti, locali e alloggi in città.", "Restaurants, bars and places to stay in the city.", "Restaurants, Lokale und Unterkünfte in der Stadt.", "Restavracije, lokali in nastanitve v mestu."]) assert.ok(t.includes(x), x);
  assert.ok(!/pasticcer|pastry|Konditorei|slaščičarn/i.test(t));
});
test("Musei e mostre: sito ufficiale e Instagram di Pordenone Musei", () => {
  assert.equal(w.split('<a class="mm-btn" href="https://www.instagram.com/pordenonemusei/" target="_blank" rel="noopener noreferrer">').length, 2);
  assert.ok(w.includes('<a class="mm-btn p" href="${__MM_BASE}'));
});
