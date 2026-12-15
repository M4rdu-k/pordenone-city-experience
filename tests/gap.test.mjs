import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const read = (p) => readFileSync(new URL("../" + p, import.meta.url), "utf8");
const data = JSON.parse(read("data/pages.json"));
const worker = read("worker/worker.patched.mjs");
const gp = new Function("__GP_DATA", "__GP_CSS", read("tools/gap-layer.js") + "; return { __gpDec, __gpShort, __gpContent, __gpEvents, __gpHtml, __gpSitemap, __gpLlmsFull };")(data, "");

test("dati: 17 itinerari, 220 luoghi, indirizzi univoci", () => {
  assert.equal(data.itineraries.length, 17);
  assert.equal(data.places.length, 220);
  for (const list of [data.places, data.events]) {
    assert.equal(new Set(list.map((x) => x.id)).size, list.length);
    assert.ok(list.every((x) => /^[a-z0-9-]+$/.test(x.id)));
  }
});
test("ogni evento e luogo ha la sua scheda; id sconosciuti no", () => {
  for (const e of data.events) assert.ok(gp.__gpContent("/it/eventi/" + e.id, []));
  for (const p of data.places) assert.ok(gp.__gpContent("/it/mappa/" + p.id, []));
  for (const bad of ["/it/eventi/non-esiste", "/it/mappa/<script>", "/it/mappa/..", "/en/eventi"]) assert.equal(gp.__gpContent(bad, []), null);
});
test("eventi giornalieri: testo ostile neutralizzato, link non http scartati, organizzatore solo se noto", () => {
  const evil = [{ id: "x-test", title: { it: "<img src=x onerror=alert(1)>" }, what: { it: "</script>" }, who: { it: "Ente" }, start: "2027-02-01", sourceUrl: "javascript:alert(1)" }, { id: "../no", title: { it: "no" } }];
  const c = gp.__gpContent("/it/eventi/x-test", evil);
  assert.ok(!c.main.includes("<img") && !c.main.includes("javascript:"));
  assert.equal(c.ld[0].organizer.name, "Ente");
  assert.equal(gp.__gpEvents(evil).length, data.events.length + 1);
});
test("FAQ, dati strutturati, etichette lingua e SearchAction", () => {
  const page = '<html><head><script type="application/ld+json">{"@type":"WebSite"}</script></head><body><a hrefLang="it" lang="it" aria-current="true" href="/it">IT</a><main></main><footer></footer></body></html>';
  const home = gp.__gpHtml(page, "/it", [], "1");
  assert.ok(home.includes('"FAQPage"') && home.includes('"SearchAction"') && home.includes('aria-label="Italiano (lingua corrente)"'));
  assert.ok(home.indexOf("Domande frequenti") < home.indexOf("<footer"));
  const it = gp.__gpHtml(page, "/it/itineraries", [], "1");
  assert.ok(it.includes('"ItemList"') && it.includes('"numberOfItems":17'));
  assert.ok(gp.__gpHtml(page, "/it/galleria-bertoia", [], "1").includes('"ArtGallery"'));
  assert.ok(!gp.__gpHtml(page, "/en", [], "1").includes("Domande frequenti"));
});
test("sitemap, llms-full e nastro scorrevole", () => {
  const xml = gp.__gpSitemap("<urlset></urlset>", [], "2026-12-09");
  const thin = new Set(["Ristorante", "Bar", "Ente di formazione", "Pasticceria", "Parcheggi", "Trasporti pubblici"]);
  assert.equal(xml.match(/<loc>/g).length, 2 + data.events.length + data.places.filter((p) => !thin.has(p.c)).length);
  assert.ok(!xml.includes("/it/mappa/micco-s-bar"));
  assert.ok(gp.__gpLlmsFull([]).includes("22 gennaio 2027"));
  assert.ok(worker.includes('"data-gsap": "marquee", children: [e2] })') && worker.includes("ul.inert=true") && worker.includes("Pausa animazione"));
  assert.ok(worker.includes("await __gpFetch(request, env, __BUILD_ID"));
});

test("museo di storia naturale: foto nuova con autore e licenza, vecchia rimossa", () => {
  assert.ok(!worker.includes("Museo_Civico_di_Storia_Naturale.JPG"));
  assert.ok(worker.includes("/img/wc/a/ad/4384PordenoneMuseoStoriaNaturale.JPG"));
  assert.ok(worker.includes('"artist": "Geobia", "page": "https://commons.wikimedia.org/wiki/File:4384PordenoneMuseoStoriaNaturale.JPG"'));
});

test("eventi dal feed: entita' doppie decodificate, titolo breve, niente doppioni", () => {
  assert.equal(gp.__gpDec("All&#39;ex Convento &amp;nbsp;in &amp;ldquo;scena&amp;rdquo; &amp;amp; &amp;agrave;"), "All'ex Convento in “scena” & à");
  assert.ok(gp.__gpShort("parola ".repeat(30)).length <= 59 && gp.__gpShort("parola ".repeat(30)).endsWith("…"));
  const c = data.events.find((e) => e.start);
  const ev = gp.__gpEvents([{ id: "dup-" + c.id, title: c.t, start: c.start }, { id: "new-1", title: "Concerto &amp;nbsp;di prova", start: "2027-01-02" }]);
  assert.ok(!ev.some((e) => e.id === "dup-" + c.id));
  assert.equal(ev.find((e) => e.id === "new-1").t, "Concerto di prova");
});
test("evento curato senza data: la copia dal feed non crea una seconda scheda", () => {
  const c = data.events.find((e) => !e.start);
  assert.ok(!gp.__gpEvents([{ id: "dup-nodate", title: c.t, start: "2027-06-29" }]).some((e) => e.id === "dup-nodate"));
});
