import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");

test("Scienza: sezione Esplorazione polare con Pontrandolfo (grafia corretta)", () => {
  assert.ok(w.includes('sec("esplorazione"'));
  assert.ok(w.includes("Michele Pontrandolfo"));
  assert.ok(!w.includes("Potrandolfo"), "la grafia sbagliata non deve comparire");
  assert.ok(w.includes("Stella in capo al mondo") && w.includes("Viaggio dentro al ghiaccio"));
});

test("Famiglie: scheda Gabelli con date verificate", () => {
  assert.ok(w.includes('id: "gabelli"') === false && w.includes('{"id": "gabelli"'));
  for (const d of ["Porcia, 11 ottobre 1801", "Padova, 1880", "Belluno, 1830", "Padova, 1891", "Pordenone, 1832", "Napoli, 1889"])
    assert.ok(w.includes(d), "manca: " + d);
});

test("Immagini nuove registrate e servibili", () => {
  assert.ok(w.includes('"gabelli-infografica": "UklGR'));
  assert.ok(w.includes('"pontrandolfo-spedizione": "UklGR'));
});

test("Cache di bordo invalidata (BUILD_ID nuovo)", () => {
  assert.ok(!w.includes('__BUILD_ID = "1796075327"'));
});

test("Accessibilità: alt, zoom e audio nella scheda in evidenza", () => {
  assert.ok(w.includes("pf-fig") && w.includes('"aria-label": (0, h.O)(a2.photo.zoom'));
  assert.ok(w.includes("ReadAloud, { targetId: n2 }"));
});

test("Dichiarazione di accessibilità: pagina, rotte, sitemap e link nel piè di pagina", () => {
  assert.ok(w.includes('"/it/accessibilita": ["it", "accessibilita"]'));
  assert.ok(w.includes('"/en/accessibility": ["en", "accessibilita"]'));
  assert.ok(w.includes("La cultura non deve avere barriere."));
  assert.ok(w.includes('["accessibilita", "accessibility"]'));
  assert.ok(w.includes("Barrierefreiheit"));
  assert.ok(w.includes("non viene dichiarata una conformit\\u00e0 certificata"));
});

// ---- Censimento strutture ricettive (Dove dormire) ----
function ocData() {
  const i = w.indexOf("const __OC_DATA = [");
  const j = w.indexOf("];", i) + 1;
  return new Function(w.slice(i, j).replace("const __OC_DATA =", "return") )();
}

test("Censimento: tipologie, stelle e conteggi coerenti con registro regionale e Comune", () => {
  const d = ocData();
  const by = (t) => d.filter((r) => r[0] === t);
  assert.ok(d.every((r) => r.length === 8), "ogni riga ha 8 campi");
  assert.deepEqual(new Set(d.map((r) => r[0])), new Set(["hotel", "bnb", "aff", "res", "agri", "soc"]));
  const reg = (t) => by(t).filter((r) => r[7] === "r");
  assert.equal(reg("hotel").filter((r) => r[2] === 4).length, 4);
  assert.equal(reg("hotel").filter((r) => r[2] === 3).length, 4);
  assert.equal(reg("hotel").filter((r) => r[2] === 2).length, 2);
  assert.equal(reg("bnb").length, 18);
  assert.equal(reg("aff").length, 11);
  assert.equal(reg("soc").length, 6);
  assert.equal(by("agri").length, 1);
});

test("Censimento: nessun duplicato e contatti ben formati", () => {
  const d = ocData();
  const names = d.map((r) => r[1].toLowerCase());
  assert.equal(new Set(names).size, names.length, "nomi duplicati");
  for (const r of d) {
    if (r[4]) assert.match(r[4], /^\+39 [\d ]{8,}$/, "telefono: " + r[1]);
    if (r[5]) assert.match(r[5], /^https?:\/\//, "sito: " + r[1]);
    if (r[6]) assert.match(r[6], /^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i, "email: " + r[1]);
  }
});

test("Censimento: sezione accessibile con filtri, stato annunciato e audio", () => {
  assert.ok(w.includes('id="oc-status" class="oc-status" role="status" aria-live="polite"'));
  assert.ok(w.includes('class="oc-chips" role="group"'));
  assert.ok(w.includes("__atlBtn(T, \"oc-body\")"));
  assert.ok(w.includes("Villa Ottoboni") && w.includes("Garnì") && w.includes("Affittacamere Cossetti"));
  assert.ok(w.includes("Censimento completo delle strutture ricettive") && w.includes("Full census of accommodation"));
});

test("Guida: il pulsante Dove dormire porta al censimento interno", () => {
  assert.ok(w.includes("/it/ospitalita#censimento") && w.includes("/en/hospitality#census"));
  assert.ok(!w.includes('__BUILD_ID = "1796181420"'));
});

test("Guida: censimento inserito sotto i Ristoranti (frammento + script dopo idratazione)", () => {
  assert.ok(w.includes('startsWith("/api/censimento/")'));
  assert.ok(w.includes("cat-restaurants") && w.includes("data-oc-g"));
  assert.ok(w.includes("sec.parentNode.insertBefore(fr,sec.nextSibling)"));
  assert.ok(!w.includes('__BUILD_ID = "1796182421"'));
});

test("Eventi: calendario PordenoneToday letto dal Worker, con date ISO e fonte", () => {
  assert.ok(w.includes("https://www.pordenonetoday.it/eventi/") && w.includes("async function __ptFeed"));
  const i = w.indexOf("const __PT_MONTHS"), j = w.indexOf("function __ptParse");
  const f = new Function(w.slice(i, j) + "; return __ptDates;")();
  assert.deepEqual(f("5 dicembre 2026"), { start: "2026-12-05", end: "2026-12-05" });
  assert.deepEqual(f("dal 29 novembre 2026 al 31 gennaio 2027"), { start: "2026-11-29", end: "2027-01-31" });
  assert.deepEqual(f("dal 11 ottobre al 16 dicembre 2026"), { start: "2026-10-11", end: "2026-12-16" });
  assert.equal(f("data da definire"), null);
  assert.ok(!w.includes('__BUILD_ID = "1796185424"'));
});

test("Eventi: feed Pro Loco Pordenone e fonte ufficiale", () => {
  assert.ok(w.includes("https://www.prolocopordenone.it/feed/") && w.includes("async function __plFeed"));
  assert.ok(w.includes('url: "https://www.prolocopordenone.it/news-eventi/", kind: "official"'));
  const a = w.indexOf("const __PT_MONTHS"), a2 = w.indexOf("\n", a), i = w.indexOf("const __PL_URL"), j = w.indexOf("async function __plFeed");
  const parse = new Function(w.slice(a, a2) + "\n" + w.slice(i, j) + "; return [__plDates, __plParse];")();
  const [dates, plParse] = parse;
  assert.deepEqual({ ...dates("MOSTRA PRESEPI (5 dicembre – 6 gennaio 2027)", 2026), cut: 0 }, { start: "2026-12-05", end: "2027-01-06", cut: 0 });
  assert.equal(dates("ESTATE DI SAN MARTINO 13-14-15 NOVEMBRE 2026", 2026).start, "2026-11-13");
  assert.equal(dates("ESTATE DI SAN MARTINO 13-14-15 NOVEMBRE 2026", 2026).end, "2026-11-15");
  assert.equal(dates("MERCATINO DI NATALE 15 NOVEMBRE", 2026).start, "2026-11-15");
  assert.equal(dates("BOOKCROSSING", 2026), null);
  const xml = "<item><title>CONCERTO NATALIZIO (7 dicembre 2026)</title><link>https://www.prolocopordenone.it/news/x/</link><pubDate>Tue, 17 Nov 2026 10:00:00 +0000</pubDate></item><item><title>BOOKCROSSING</title><link>https://www.prolocopordenone.it/news/b/</link></item><item><title>LA SOFFITTA 25 OTTOBRE 2026</title><link>https://www.prolocopordenone.it/news/s/</link></item><item><title>EVIL 9 dicembre 2026</title><link>https://evil.example/x</link></item>";
  const r = plParse(xml, "2026-12-01");
  assert.equal(r.length, 1);
  assert.equal(r[0].title, "Concerto natalizio");
  assert.equal(r[0].sourceUrl, "https://www.prolocopordenone.it/news/x/");
});

test("Personaggi: gruppo Sport con Ottavio Bottecchia, traguardi e velodromo", () => {
  assert.ok(w.includes('"id": "bottecchia"') && w.includes('"group": "sport"'));
  assert.ok(w.includes('"music", "sport", "artisans", "politics"'));
  assert.ok(w.includes('"sport":"Sportivi","artisans":"Maestri artigiani","politics":"Politica"') && w.includes('"sport":"Athletes","artisans":"Master artisans","politics":"Politics"'));
  assert.ok(w.includes('\\"sport\\": \\"Sportler\\"') && w.includes('\\"sport\\": \\"Športniki\\"'));
  const i = w.indexOf('"id": "bottecchia"'), seg = w.slice(i, i + 9000);
  for (const t of ["1924", "1925", "maglia gialla", "velodromo", "Gemona del Friuli"]) assert.ok(seg.includes(t), t);
  assert.ok(seg.includes("it.wikipedia.org/wiki/Ottavio_Bottecchia"));
  assert.ok(w.includes('"ottavio-bottecchia": "UklGR'));
});

test("Scienza: Riccardo Brunetta con foto", () => {
  assert.ok(w.includes('{ g: "gio", img: "sci-brunetta", n: "Riccardo Brunetta"'));
  assert.ok(w.includes('"sci-brunetta": "UklGR'));
});

test("Scienza: Pasquale Gabelli con ritratto", () => {
  assert.ok(w.includes('{ g: "mat", img: "sci-gabelli", n: "Pasquale Gabelli"'));
  assert.ok(w.includes('"sci-gabelli": "UklGR'));
});

test("Cinema e fotografia: sezione sale di Pordenone e dintorni", () => {
  assert.ok(w.includes("const __CF_SALE = ["));
  for (const n of ["Cinemazero", "Nuovo Cinema Don Bosco", "Arena Chiostro di San Francesco", "Capitol", "Notorious Cinemas", "Auditorium Aldo Moro"]) assert.ok(w.includes(`{ n: "${n}", k: { it:`), n);
  for (const a of ["Piazza Maestri del Lavoro 3", "Viale Michelangelo Grigoletti 5", "Piazza della Motta", "Via G. Mazzini 60", "Via Traversagna 4"]) assert.ok(w.includes(`a: "${a}`), a);
  assert.ok(w.includes('sec("sale", T.saleT, T.saleSub'));
  assert.ok(w.includes("I cinema di Pordenone e immediate vicinanze"));
});

test("Personaggi: sportivi pordenonesi (Molmenti, Zanni, Rossi, Moro, Trost) con foto e fonti", () => {
  for (const id of ["molmenti", "zanni", "giada-rossi", "moro", "trost"]) {
    const i = w.indexOf(`{"id": "${id}", "name"`); assert.ok(i > 0, id);
    const seg = w.slice(i, i + 12000);
    assert.ok(seg.includes('"group": "sport"') && seg.includes('"photo": {"src": "/letterati/sport-'), id);
    assert.ok((seg.match(/"url": "https:\/\//g) || []).length >= 3, id + " fonti");
    assert.ok(w.includes(`"sport-${id === "giada-rossi" ? "rossi" : id}": "UklGR`), id + " img");
  }
  assert.ok(w.includes("De Gennaro") && w.includes("322 kg") && w.includes("Liu Jing"));
});

test("Scopri: sezione imprese, associazioni, territorio e inclusione (4 lingue, fonti)", () => {
  for (const k of ["const __ECO = ", 'id: "economy"', 'href: "#economy"', "Giovanni Da Pozzo", "Silvano Pascolo", "Michelangelo Agrusti", "Paolo Schira", "Fondazione Opera Sacra Famiglia (OSF)", "Colora il tuo tempo", "Unternehmen mit Sitz in Pordenone", "Podjetja s sede\\u017eem v Pordenonu", "Business, associations, territory and inclusion"]) assert.ok(w.includes(k), k);
  assert.ok(w.includes("https://registroaziende.it/azienda/bioenerys-agri-srl-pordenone"));
  for (const k of ["Ricardo Bristotti", "361,7", "Jens Breu", "Fabio Pillon"]) assert.ok(w.includes(k), k);
});

test("Club service: presidenti 2026/2027", () => {
  for (const k of ["Mario Fadalti", "Mariagrazia Formentini", "Tullio Frau", "Sonja Pin"]) assert.ok(w.includes(k), k);
});

test("Club service: Inner Wheel e Soroptimist con presidenti e sedi", () => {
  for (const k of ["Anna Donada", "Lucia Taormina", "Via Damiani 12", "Villa Baschiera Tallon, via Oberdan 19"]) assert.ok(w.includes(k), k);
});

test("Mappa 3D CesiumJS: motore fissato con SRI, 34 luoghi, 4 lingue, iniezione nelle pagine", () => {
  const client = readFileSync(new URL("../tools/c3d-client.js", import.meta.url), "utf8");
  const pois = JSON.parse(readFileSync(new URL("../tools/c3d-pois.json", import.meta.url), "utf8"));
  assert.equal(pois.length, 34);
  for (const p of pois) {
    assert.ok(p.la > 45.9 && p.la < 46.0 && p.lo > 12.6 && p.lo < 12.75, `coordinate fuori Pordenone: ${p.id}`);
    assert.ok(p.n && p.c.length, p.id);
  }
  assert.ok(w.includes("const __C3D_JS = "));
  assert.ok(w.includes("S(__C3D_JS)"));
  assert.ok(w.includes("cdn.jsdelivr.net/npm/cesium@") && w.includes('VER = \\"1.147.0\\"'), "versione Cesium fissata");
  assert.equal((w.match(/sha384-[A-Za-z0-9+/]{64}={0,2}/g) || []).length >= 2, true, "SRI per JS e CSS");
  for (const t of ["Pordenone sul globo 3D", "Pordenone on the 3D globe", "Pordenone auf dem 3D-Globus", "Pordenone na 3D globusu"]) assert.ok(w.includes(t), t);
  assert.ok(!/\beval\(|document\.write|new Function/.test(client), "nessun eval nel client");
  assert.ok(!client.includes("Ion.defaultAccessToken"), "nessun token Ion nel client");
  assert.ok(client.includes("baseLayer: false"), "nessuna chiamata a Cesium ion");
  assert.ok(client.includes("fullscreenButton: false"), "il pulsante di Cesium usa new Function, vietato dalla CSP");
  assert.equal(client.match(/window\.eval = ev;/g).length, 2, "eval ripristinato sia al caricamento sia in errore");
  assert.ok(w.includes('return x === \\"this\\" ? window : ev(x)'), "correzione CSP incorporata nel Worker");
  assert.ok(!w.includes("__CESIUM_") && !w.includes("__C3D_DATA__"), "segnaposto sostituiti");
});

test("Volti e storie: gruppo Maestri artigiani con Giuseppe Faggiotto (4 lingue, fonti)", () => {
  for (const k of ['"id": "faggiotto"', '"group": "artisans"', "maestri-faggiotto.webp", "Maestri artigiani", "Master artisans", "Handwerksmeister", "Obrtniški mojstri", "Palazzo Concordia", "ilgazzettino.it/schede/peratoner", '"families", "artists", "writers", "scientists", "music", "sport", "artisans", "politics"']) assert.ok(w.includes(k), k);
});

test("Sportivi: foto aggiornata di Giada Rossi (cache-bust e alt in 4 lingue)", () => {
  for (const k of ["sport-rossi.webp?v=10", "logo FITET", "FITET logo"]) assert.ok(w.includes(k), k);
  assert.ok(!w.includes("sciarpa tricolore"));
});

test("Sportivi: foto aggiornata di Manlio Moro (cache-bust e alt in 4 lingue)", () => {
  for (const k of ["sport-moro.webp?v=10", "mirrored visor", "Spiegelvisier"]) assert.ok(w.includes(k), k);
  assert.ok(!w.includes("gazebo rosso"));
});

test("Sportivi: foto aggiornata di Alessia Trost (cache-bust e alt in 4 lingue)", () => {
  for (const k of ["sport-trost.webp?v=10", "against a grey background", "vor grauem Hintergrund"]) assert.ok(w.includes(k), k);
  assert.ok(!w.includes("pista verde al coperto"));
});

test("Sportivi: foto aggiornata di Mirko Zanni (cache-bust e alt in 4 lingue)", () => {
  for (const k of ["sport-zanni.webp?v=10", "bouquet of sunflowers", "Sonnenblumenstrau"]) assert.ok(w.includes(k), k);
  assert.ok(!w.includes("canotta azzurra ITA"));
});

test("Sportivi: foto aggiornata di Daniele Molmenti (cache-bust e alt in 4 lingue)", () => {
  for (const k of ["sport-molmenti.webp?v=10", "in an Italia Team cap", "Italia-Team-Kappe"]) assert.ok(w.includes(k), k);
  assert.ok(!w.includes("canale di canoa slalom"));
});

test("Davide Toffolo: nuova foto in Volti e storie e Musica (alt in 4 lingue)", () => {
  for (const k of ["/letterati/music-toffolo.webp?v=10", "in front of snow", "vor Schnee", "pred snegom", "davanti alla neve"]) assert.ok(w.includes(k), k);
  assert.ok(!w.includes("/images/music/toffolo.webp"));
});

test("Volti e storie: Armando Pizzinato nel gruppo Artisti (4 lingue, fonti)", () => {
  for (const k of ['"id": "pizzinato"', '"group": "artists"', "Fronte Nuovo delle Arti", "Casa e bottega", "Armando_Pizzinato", "FEBBR19_Pizzinato.pdf", "Kunstakademie Venedig", "likovni akademiji v Benetkah"]) assert.ok(w.includes(k), k);
});

test("Armando Pizzinato: foto con alt in 4 lingue", () => {
  for (const k of ["/letterati/artists-pizzinato.webp?v=10", "holding a bunch of brushes", "Bündel Pinsel".replace("ü", "\\u00fc"), "mazzo di pennelli"]) assert.ok(w.includes(k), k);
});

test("Volti e storie: Ado Furlan con foto e link alla Fondazione", () => {
  for (const k of ['"id": "ado-furlan"', '"group": "artists"', "Fontana del Cinghiale", "https://www.fondazioneadofurlan.org", '"label": "Fondazione Ado Furlan"', "/letterati/artists-furlan-b.webp?v=10", "Bildhauerbock", "kiparskem stojalu"]) assert.ok(w.includes(k.replace("ö", "\\u00f6")) || w.includes(k), k);
});

test("Volti e storie: Pierino Sam con foto", () => {
  for (const k of ['"id": "pierino-sam"', '"group": "artists"', "/letterati/artists-sam.webp?v=10", "Tiezzo", "bronasti avtoportret"]) assert.ok(w.includes(k), k);
});

test("Volti e storie: Luigi Zuccheri con foto", () => {
  for (const k of ['"id": "zuccheri"', '"group": "artists"', "/letterati/artists-zuccheri.webp?v=10", "small tortoise", "majhno \\u017eelvo"]) assert.ok(w.includes(k), k);
});

test("Volti e storie: Nane Zavagno con foto", () => {
  for (const k of ['"id": "zavagno"', '"group": "artists"', "/letterati/artists-zavagno.webp?v=10", "ink drawings hanging on the wall", "Tuschezeichnungen"]) assert.ok(w.includes(k), k);
});

test("Artisti: Mario Moretti con autoritratto", () => {
  for (const k of ['name: "Mario Moretti", img: "artists-moretti"', "/letterati/${p.img}.webp?v=11", "Autoritratto di Mario Moretti", "Selbstportr\\u00e4t von Mario Moretti"]) assert.ok(w.includes(k), k);
});

test("Artisti: Anzil con foto e date", () => {
  for (const k of ['name: "Giovanni Toffolo, detto Anzil", img: "artists-anzil"', 'years: "1911–2000"', "bringing a cigarette to his mouth"]) assert.ok(w.includes(k), k);
});

test("Artisti: Loris Cordenos con foto", () => {
  for (const k of ['name: "Loris Cordenos", img: "artists-cordenos"', "Portrait of Loris Cordenos, in profile"]) assert.ok(w.includes(k), k);
});

test("Artisti: Mirko Basaldella con foto", () => {
  for (const k of ['name: "Mirko Basaldella", img: "artists-basaldella"', "Black-and-white portrait of Mirko Basaldella"]) assert.ok(w.includes(k), k);
});

test("Mappa: sezione Popolazione di Pordenone con i dati forniti", () => {
  for (const k of ["__POP_JS", "52896", "52744", "25718", "27026", "8270", "1384", "Popolazione di Pordenone", "Bev\\u00f6lkerung von Pordenone", "Prebivalstvo Pordenona"]) assert.ok(w.includes(k), k);
  assert.ok(w.includes("S(__POP_JS)"));
});

test("Artisti: foto anche per Pizzinato, Furlan, Sam, Zuccheri, Zavagno", () => {
  for (const n of ["pizzinato", "furlan-b", "sam", "zuccheri", "zavagno"]) assert.ok(w.includes(`img: "artists-${n}"`), n);
});

test("Artisti: Davide Toffolo fra i fumettisti", () => {
  for (const k of ['name: "Davide Toffolo", img: "artists-toffolo-fumetto"', "Tre Allegri Ragazzi Morti", "Il re bianco", "Davide_Toffolo"]) assert.ok(w.includes(k), k);
});

test("Movimento e accessibilità: livello globale con riduci movimento e riparazioni WCAG 2.2", () => {
  for (const k of ["__MO_JS", "prefers-reduced-motion:no-preference", "mo-rise", "scroll-padding-top:7rem", "forced-colors:active", "span[aria-label]:not([role])", "min-height:24px"]) assert.ok(w.includes(k), k);
  assert.ok(w.includes("S(__MO_JS)"));
});

test("Pagine atlante: includono __MO_JS", () => {
  assert.ok((w.match(/<script>\$\{__LIT_TTS\}<\/script><script>\$\{__MO_JS\}<\/script>/g) || []).length >= 10);
});

test("Home: conteggi animati e campo data contenuto", () => {
  for (const k of ["data-mo-c", "mo-cnt", "input[type=date]{display:block", "min-width:0", "date-and-time-value"]) assert.ok(w.includes(k), k);
});

test("Atlante poesia: ritratti Pasolini/Naldini e immagine dei due insieme", () => {
  for (const k of ['"poeti-pasolini": "', '"poeti-naldini": "', '"poeti-pasolini-naldini": "', 'img: "poeti-pasolini"', 'img: "poeti-naldini"', "atl-ph-img", "atl-fig", "/letterati/poeti-pasolini-naldini.webp"]) assert.ok(w.includes(k), k);
});

test("Categorie unificate: tassonomia, colori, chunk client e Locali storici", () => {
  for (const k of ["__CAT", "__UC_MAP", "__EV_NT", "__catChunk", /__CATCH_SUF = "(-c\d+)"/.exec(w)[1] + ".js", "cat-chip", "data-cat", '"annuale"', '"locale-storico"', "__VN_ORDER", "__catChip", "catLabels"]) assert.ok(w.includes(k), k);
  for (const old of ['"topics":{"exhibitions"', 'topic: "exhibitions"', 'topic: "theatre"']) assert.ok(!w.includes(old), "vecchia categoria: " + old);
  assert.ok(w.includes('"topics":{"arte":"Arte","musica":"Musica"'));
  assert.ok(w.includes('"topics":{"arte":"Art","musica":"Music"'));
  assert.ok((w.match(/k: "(bar|pasticceria|ristorante|artigianato)"/g) || []).length === 15);
});

test("Categorie unificate: traduzioni de/sl", () => {
  assert.ok(w.includes('\\"arte\\": \\"Kunst\\"') && w.includes('\\"arte\\": \\"Umetnost\\"'));
  assert.ok(w.includes("Treffpunkte") && w.includes("Zbirali\\u0161\\u010da"));
});

test("Note legali: pagina, licenza CC-BY 4.0, link nel footer", () => {
  for (const k of ["__LG_SLUG", "note-legali", "legal-notes", "licenza CC-BY 4.0", "articolo 52 del decreto legislativo 7 marzo 2005", "aggregatore di eventi culturali", "Note legali", "Rechtliche Hinweise", "kind === \"legali\""]) assert.ok(w.includes(k), k);
});

test("Cordenos: rimossa la frase sul catalogo", () => {
  assert.ok(!w.includes("pubblicazioni espositive") && !w.includes("exhibition publications"));
  assert.ok(w.includes("dove sono registrate opere di pittura e grafica."));
});

test("mappa: bar, ristoranti, alloggi da OpenStreetMap con categorie unificate", () => {
  const poi = JSON.parse(readFileSync(new URL("../tools/poi_data.json", import.meta.url), "utf8"));
  const cats = new Set(poi.map((p) => p.category));
  for (const c of ["bar", "ristorante", "alloggio"]) assert.ok(cats.has(c), c);
  assert.ok(poi.length > 100);
  for (const p of poi) {
    assert.ok(p.name && p.id && Number.isFinite(p.lat) && Number.isFinite(p.lon), p.id);
    assert.ok(p.lat > 45.8 && p.lat < 46.1 && p.lon > 12.5 && p.lon < 12.8, "coordinate fuori Pordenone: " + p.name);
  }
  assert.equal(new Set(poi.map((p) => p.id)).size, poi.length, "id duplicati");
  for (const k of ["__UCM", "__POI", '"alloggio"', "Alberghi e strutture ricettive", "Hotels and accommodation", "Hotels und Unterkünfte", "Hoteli in nastanitve"]) assert.ok(w.includes(k), k);
});

test("cinema: sezione maestri storici con foto", () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["__CF_MAESTRI", "Damiano Damiani", "Dante Spinotti", "I maestri storici legati a Pordenone", '"cinema-spinotti": "', '"cinema-damiani": "', '"cinema-pasolini": "']) assert.ok(w.includes(k), k);
});

test("cinema e foto: maestri e autori della fotografia", () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["Italo Zannier", "Guido Cecere", "Gianni Pignat", "Elio Ciol", "Giulia Iacolutti", "Danilo De Marco", '"foto-iacolutti": "', '"foto-demarco": "', "Autori contemporanei e fotogiornalismo"]) assert.ok(w.includes(k), k);
});

test("musica: scheda Bobby Solo", () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["Bobby Solo", '"music-bobby-solo": "', "Una lacrima sul viso", "Tracy Quade"]) assert.ok(w.includes(k), k);
});

test("menu: Eventi, Origini, Scopri in testa", () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  assert.ok(w.includes('["events", "origini-della-citta", "discover", "map",'));
  assert.ok(w.includes('{"href": "/it/events", "n": "01", "t": "Eventi"}, {"href": "/it/origini-della-citta", "n": "02", "t": "Origini"}, {"href": "/it/discover", "n": "03", "t": "Scopri"}'));
});

test("home: Eventi, Origini, Scopri in apertura", () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  assert.ok(w.includes("(0, b.jsx)(ar, {}), (0, b.jsx)(am, {}), __homeOrigini(d2), (0, b.jsx)(ao, {})"));
  assert.ok(w.includes("Pordenone nasce dall'acqua"));
});

test("poeti: tolto il blocco Diritti e accuratezza editoriale", () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  assert.ok(!w.includes("<h3>${__atlEsc(T.rightsT)}</h3>"));
});

test("GDPR: pagina, footer, sitemap", () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["__GD_TXT", '"/it/informativa-gdpr"', '"/en/gdpr-notice"', '["informativa-gdpr", "gdpr-notice"]', "Informativa GDPR", "DSGVO-Hinweis", "Obvestilo GDPR", ]) assert.ok(w.includes(k), k);
  assert.match(w, /const __SM_LASTMOD = "\d{4}-\d{2}-\d{2}"/);
});

test("accessibilità: pannello globale, lingua de/sl, dichiarazione", () => {
  const src = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["const __A11Y_JS", "a11y-fab", "Impostazioni zur Barrierefreiheit".slice(0, 0) + "Einstellungen zur Barrierefreiheit", "Nastavitve dostopnosti", "Preferenze di accessibilit", "2 dicembre 2026", "WCAG 2.2 livello AA e alla norma europea EN 301 549", "localStorage", "ck-b", "pce-ck-info", "nulla da accettare"]) assert.ok(src.includes(k), k);
  assert.ok(src.includes('" + __A11Y_JS;'));
  assert.ok(!src.includes('.replaceAll(\'data-lang="en-GB"\', `data-lang="${U.tts}"`)'));
});

test("licenza immagini CC BY 4.0 nelle note legali", () => {
  const src = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["Licenza delle immagini", "Image licence", "CC BY 4.0", "docs/crediti-immagini.csv"]) assert.ok(src.includes(k), k);
});

test("SEO: JSON-LD, x-default, og:locale, twitter per pagina", () => {
  const src = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["function __seoTail", 'hreflang="x-default"', "__SEO_LOC", "BreadcrumbList", '"@type": "WebSite"', "__SEO_HOME"]) assert.ok(src.includes(k), k);
});

test("widget meteo integrato in eventi e mappa", () => {
  const src = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["const __METEO_JS", "pce-meteo-wrap", "events|map", "air-quality-api.open-meteo.com", 'S(__METEO_JS)']) assert.ok(src.includes(k), k);
});

test("musica: link YouTube nelle schede", () => {
  const src = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["const __MU_YT", "youtube.com/results?search_query=", '"bobby-solo": "Bobby Solo"', "Cerca su YouTube"]) assert.ok(src.includes(k), k);
});

test("termini e condizioni: pagina, link ufficiali, footer, sitemap", () => {
  const src = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["__TC_TXT", '"/it/termini-e-condizioni"', '"/en/terms-and-conditions"', '["termini-e-condizioni", "terms-and-conditions"]', "https://www.comune.pordenone.it/", "https://cinemazero.it/", "https://www.pordenonelegge.it/", "https://teatroverdipordenone.it/", "Allgemeine Bedingungen", "Pogoji uporabe"]) assert.ok(src.includes(k), k);
});

test("webcam Pordenone nella mappa: proxy immagine e client", () => {
  const src = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["__webcamImage", "/api/webcam/pordenone.jpg", "webcam.comune.pordenone.it/pordenone.jpg", "const __WEBCAM_JS", "pce-webcam-wrap", "aria-pressed"]) assert.ok(src.includes(k), k);
});

test("Mellow Mood: foto nella scheda musica", () => {
  const src = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  assert.ok(src.includes('"music-mellow-mood":'));
  assert.ok(src.includes("/letterati/music-mellow-mood.webp?v=1"));
});

test("Traduzioni de/sl: dizionario __TR e traduzione al render, niente avviso inglese", () => {
  assert.ok(w.includes("const __TR = {") && w.includes("function __uiTranslate(html, ui)"));
  assert.ok(w.includes("return __uiTranslate(html, ui);"));
  assert.ok(w.includes("Historische Lokale") && w.includes("Zgodovinski lokali"));
  assert.ok(w.includes("Anrufen") && w.includes("Pokličite"));
});

test("Famiglia Benedetti: link Storia di Pordenone (PDF) tra le fonti", () => {
  assert.ok(w.includes('name: "Storia di Pordenone di Andrea Benedetti (PDF)", url: "https://archive.org/details/261455/page/n5/mode/1up"'));
});

test("Mappa: niente scheda UNESCO, solo un link alla pagina del Friuli Venezia Giulia", () => {
  assert.ok(w.includes("const __UNESCO_JS = ") && w.includes("S(__WEBCAM_JS) + S(__UNESCO_JS)"));
  assert.ok(w.includes('pce-fvg-link') && w.includes('"scopri-il-friuli-venezia-giulia"') && w.includes('"discover-friuli-venezia-giulia"'));
  assert.ok(!w.includes('pce-unesco-wrap') && !w.includes("whc.unesco.org/en/list/1363/"));
});

test("Home: inno del Friuli accanto al video del drone (click per caricare, nocookie, 4 lingue)", () => {
  assert.ok(w.includes("AID='25Khs8ajEKY'"));
  assert.ok(w.includes("pce-vid-r") && w.includes("pce-an-b"));
  assert.ok(w.includes("youtube-nocookie.com/embed/'+AID+'?autoplay=1"));
    for (const t of ["inno del Friuli", "The anthem of Friuli", "Die Hymne des Friaul", "Himna Furlanije"]) assert.ok(w.includes(t), t);
});

test("Muoversi > Autobus: link agli orari PDF del servizio urbano di Pordenone", () => {
  assert.ok(w.includes('url: "https://tplfvg.it/it/servizi/urbani/urbano-pordenone/"'));
  assert.ok(w.includes("si scaricano in PDF") && w.includes("downloaded as PDF") && w.includes("als PDF heruntergeladen") && w.includes("za prenos v PDF"));
});

test("Autobus: linee urbane di Pordenone con i colori della mappa ufficiale", () => {
  assert.ok(w.includes("const __BUSLINES_JS = ") && w.includes("S(__UNESCO_JS) + S(__BUSLINES_JS)"));
  for (const c of ["#e3051b", "#a21925", "#65b32e", "#e0d400", "#66c1be", "#5bc5f2", "#ed6ea7", "#954b97", "#ebc372", "#2581c4", "#f59c00", "#f4aacc", "#9d9e9f"])
    assert.ok(w.includes(c), c);
});

test("Titoli menu: Mobilità e trasporti, Cinema e Fotografia (4 lingue)", () => {
  for (const k of ["Mobilità e trasporti", "Mobility and transport", "Mobilität und Verkehr", "Mobilnost in prevoz", "Cinema e Fotografia", "Cinema and photography", "Kino und Fotografie", "Film in fotografija"]) assert.ok(w.includes(k), k);
  assert.ok(!w.includes('"transport":"Muoversi"') && !w.includes('"cinema-fotografia":"Cinema e foto"'));
});

test("Autobus: linee ATVO 14 e 15 con fermate e orari PDF", () => {
  for (const k of ["Linee ATVO per Pordenone", "ATVO-Linien nach Pordenone", "bus_routes/014_31.08.26-13.06.27_2.pdf", "bus_routes/015_10.09.26-13.06.27.pdf", "Pordenone (Autostazione)", "Fossabiuba", "San Don"]) assert.ok(w.includes(k), k);
});

test("Sezione ATVO: mappa della rete ingrandibile con credito", () => {
  assert.ok(w.includes('"atvo-mappa-rete": "') && w.includes("/letterati/atvo-mappa-rete.webp"));
  for (const k of ["pce-atvomap-open", "showModal", "ATVO S.p.A.", "Ingrandisci la mappa", "Plan vergr", "Pove"]) assert.ok(w.includes(k), k);
});

test("Scopri il Friuli Venezia Giulia: sottopagina in 4 lingue, rotte, sitemap, link da Scopri", () => {
  for (const k of ["scopri-il-friuli-venezia-giulia", "discover-friuli-venezia-giulia", '"/it/scopri-il-friuli-venezia-giulia": ["it", "fvg"]', "__fvgPageHtml", "__FVGLINK_JS", "fvg-card", '"fvg-logo-regione": "', "Aerial_image_of_Grado", "CC BY-SA 4.0", "/letterati/fvg-logo-regione.webp", "www.regione.fvg.it", "www.turismofvg.it", "Massimiliano Fedriga", "una terra da scoprire", "ein Land zum Entdecken", "za odkrivanje", "a land to discover", "Palmanova", "Anzil", "Zilli"]) assert.ok(w.includes(k), k);
  assert.ok(w.includes('rt[1] !== "fvg"'), "de/sl devono usare la propria lingua");
});

test("FVG: foto del Presidente con testo alternativo e nota sui diritti", () => {
  for (const k of ['"fvg-fedriga": "', "/letterati/fvg-fedriga.webp", "Portrait of Massimiliano Fedriga", "Portret Massimiliana Fedrige"]) assert.ok(w.includes(k), k);
});

test("FVG: Giunta regionale con foto e incarichi completi", () => {
  for (const k of ['"fvg-g-zilli": "', '"fvg-g-anzil": "', "/letterati/fvg-g-", "Sebastiano", "Scoccimarro", "Protezione civile", "Civil Protection", "Zivilschutz", "civilno za"]) assert.ok(w.includes(k), k);
});

test("FVG: eventi in regione da Turismo FVG ed ERT FVG, filtri e aggiornamento settimanale", () => {
  for (const k of ["__fvgEvents", "__fvgEvLive", "turismofvg.it/eventi", "ertfvg.it/calendario", "7 * 864e5", "__FVGEV_SNAP", "Eventi in Friuli Venezia Giulia", "Events in Friuli Venezia Giulia", "Veranstaltungen in Friaul", "Dogodki v Furlaniji", "ricorrente", "annuale", "concerto", "sagre", "mostra", "cultura"]) assert.ok(w.includes(k), k);
  assert.ok(w.includes("await __fvgEvents()"));
});

test("Eventi: collegamento «Eventi in Regione» verso gli eventi FVG", () => {
  for (const k of ["fvg-ev-link", "Eventi in Regione", "Events in the Region", "Veranstaltungen in der Region", "Dogodki v de", "#eventi"]) assert.ok(w.includes(k), k);
});

test("Eventi: il link regionale sta sotto il meteo, prima della ricerca eventi", () => {
  const i = w.indexOf("const __FVGLINK_JS");
  const js = w.slice(i, w.indexOf("\n", i));
  assert.ok(js.includes('getElementById(\\"pce-meteo-wrap\\") || main.querySelector'), "ancora = meteo, poi intestazione");
  assert.ok(!js.includes("main.children[0].insertAdjacentElement"), "non deve piu inserire subito sotto l'intestazione");
});

test("sicurezza: security.txt, cookie Secure e CSP report-only", async () => {
  const src = (await import("node:fs")).readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  assert.ok(src.includes("/.well-known/security.txt"));
  assert.ok(src.includes("Contact: mailto:"));
  assert.ok(src.includes("content-security-policy-report-only"));
  assert.ok(/c \+ "; Secure"/.test(src));
});

test("sottopagina Autorita di Pordenone e riquadri nella pagina Giunta", () => {
  for (const k of ["autorita-di-pordenone", "pordenone-authorities", "Michele Lastella", "Graziella Colasanto", "Emanuele Spiller", "Ludovico Mellina Bares", "__giSubSection", "__autPageHtml", 'emBig: "112"', 'id="giunta"', "sottopagine"])
    assert.ok(w.includes(k), k);
  assert.ok(w.includes('"/it/autorita-di-pordenone": ["it", "aut"]'));
  assert.ok(w.includes('["autorita-di-pordenone", "pordenone-authorities"]'));
  for (const l of ["Oblasti v Pordenoneju", "Beh\\u00f6rden in Pordenone", "Pordenone Authorities", "Autorit\\u00e0 di Pordenone"]) assert.ok(w.includes(l) || w.includes(l.replace("\\u00f6", "ö").replace("\\u00e0", "à")), l);
});

test("giunta: foto in cerchio dorato e sezione sottopagine dopo gli assessori", () => {
  assert.ok(w.includes(".gi-big .ph{background:#f1ece0;width:min(14rem,70%);aspect-ratio:1"));
  assert.ok(w.includes(".gi-small .wr-photo{background:#f1ece0;width:10rem"));
  const i = w.indexOf('id="assessori"'), j = w.indexOf("${__giSubSection(loc)}", i);
  assert.ok(i > 0 && j > i);
});

test("autorita: comandante Vigili del Fuoco dopo i Carabinieri e sito caserme", () => {
  const i = w.indexOf("Col. Emanuele Spiller"), j = w.indexOf("Ing. Giorgio Basile", i);
  assert.ok(i > 0 && j > i);
  assert.ok(!w.includes("mappa-sedi-della-provincia-di-pordenone"));
});

test("autorita: vertici sanità (ASFO e Pronto Soccorso)", () => {
  for (const n of ["Giuseppe Tonutti", "Michele Chittaro", "Laura De Santi"]) assert.ok(w.includes(n), n);
});

test("guida: intestazione categoria senza overflow orizzontale (de)", () => {
  assert.ok(w.includes('mb-5 flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1'));
  assert.ok(w.includes('style: { minWidth: 0, overflowWrap: "anywhere", hyphens: "auto" }'));
});

test("widget meteo: webcam Pordenone centro integrata e fonti AQI citate (it/en/de/sl)", () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["camalt:", "camsrc:", "class='cam'", "/api/webcam/pordenone.jpg?t=", "CAMS Europe", "air-quality-api", "Webcam non aggiornata"]) assert.ok(w.includes(k), k);
  assert.equal((w.match(/camsrc:/g) || []).length, 4);
  assert.equal((w.match(/qa: \\*"/g) || []).length, 4);
});

test("widget meteo: AQI da centralina ARPA FVG via marconi con dati aperti e fonte citata", () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["__arpaAria", "/api/arpa-aria", "dati.friuliveneziagiulia.it", "Pordenone - via Marconi", "IODL 2.0", "qp5k-6pvm", "d63p-pqpr", "ke9b-p6z2"]) assert.ok(w.includes(k), k);
  assert.equal((w.match(/arsrc:/g) || []).length, 4);
});

test("eventi: intestazione categoria senza overflow orizzontale (CSS globale)", () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  assert.ok(w.includes('div:has(>h2[id^="topic-"]){flex-wrap:wrap'));
});

test("widget meteo: spiegazione AQI Open-Meteo e ARPA letto dalle pagine ufficiali", () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  for (const k of ["__arpaWeb", "arpa.fvg.it/temi/temi/aria", "biossido-di-azoto", "class='aqx'", "aqlv:"]) assert.ok(w.includes(k), k);
  assert.equal((w.match(/aqx: \\*"/g) || []).length, 4);
});

test("eventi: oggi prima dei futuri, pallino verde In corso in base all'orario", async () => {
  const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
  const m = w.match(/const __EV_JS = (".*?");\n/s);
  assert.ok(m, "__EV_JS");
  const js = JSON.parse(m[1]);
  for (const k of ["In corso", "Ongoing", "Laufend", "V teku", "pceLive", "prefers-reduced-motion"]) assert.ok(js.includes(k), k);
  const grab = (n) => js.match(new RegExp("  function " + n + "\\([^]*?\\n  }\\n"))[0];
  const src = "function dec(t) { return t; }\n" + ["mins", "tx", "span", "status"].map(grab).join("\n") + "\nreturn { status };";
  const { status } = new Function(src)();
  const td = "2026-12-03", at = (h, m) => h * 60 + m;
  assert.equal(status({ start: "2026-12-05", end: "2026-12-05", hours: "20:30" }, td, at(10, 0)).k, "future");
  assert.equal(status({ start: td, end: td, hours: "17:00-18:30" }, td, at(17, 30)).k, "live");
  assert.equal(status({ start: td, end: td, hours: "17:00-18:30" }, td, at(10, 0)).k, "soon");
  assert.equal(status({ start: td, end: td, hours: "17:00-18:30" }, td, at(19, 0)).k, "done");
  assert.equal(status({ start: td, end: td, hours: "dalle 18:00" }, td, at(23, 0)).k, "live");
  assert.equal(status({ start: "2026-09-05", end: "2027-01-31", hours: "" }, td, at(3, 0)).k, "live");
  assert.equal(status({ start: "2026-09-05", end: "2027-01-31", hours: "2 dic 18:30; 8 dic 18:00-20:00" }, td, at(3, 0)).k, "live");
  assert.ok(status({ start: td, end: td, hours: "17:00" }, td, at(9, 0)).o < status({ start: "2026-12-04", end: "2026-12-04" }, td, 0).o);
});

test("censimento: link Booking/Trivago/Airbnb per B&B, affittacamere e case vacanza senza recapiti", () => {
  const src = w;
  assert.match(src, /const noC = !phone && !web && !mail && \(type === "bnb" \|\| type === "aff" \|\| type === "res"\)/);
  assert.match(src, /booking\.com\/searchresults\.it\.html\?ss=/);
  assert.match(src, /trivago\.com\/en-US\/srl\?search=/);
  assert.match(src, /airbnb\.com\/s\/Pordenone--Italy\/homes\?query=/);
  assert.match(src, /rel="noopener noreferrer" aria-label="\$\{T\.bk\} \$\{n\}/);
  assert.match(src, /bk: "Cerca su"/);
  assert.match(src, /bk: "Search on"/);
});

test("guida Dormire: script link prenotazione (4 lingue) iniettato", () => {
  assert.match(w, /const __ACB_JS = /);
  assert.match(w, /S\(__OCG_JS\) \+ S\(__ACB_JS\)/);
  for (const k of ["Cerca su", "Search on", "Suchen auf", "Išči na"]) assert.ok(w.includes(`on:'${k}'`), k);
  assert.match(w, /rel='noopener noreferrer'|a\.rel='noopener noreferrer'/);
  assert.match(w, /min-h-11/);
});

test("home: blocchi infografici collegati e footer bilanciato", () => {
  assert.match(w, /const __HLK_JS = /);
  assert.match(w, /S\(__ACB_JS\) \+ S\(__HLK_JS\)/);
  assert.match(w, /footer nav\[class\*="col-span-3"\] ul\{columns:2/);
  assert.match(w, /\.pce-ov:focus-visible\{outline:3px solid #8f6612/);
  assert.match(w, /prefers-reduced-motion:reduce\)\{\.pce-has-ov,\.pce-go,\.pce-go:after\{transition:none/);
  for (const t of ["'events','map','discover','itineraries'", "B+'transport'", "discover#industry", "origins-title"]) assert.ok(w.includes(t), t);
});

test("home: 'Oggi a Pordenone' (eventi di oggi/in corso) prima degli eventi in evidenza", () => {
  assert.ok(w.includes("(0, b.jsx)(o, {}), (0, b.jsx)(ar, {}), (0, b.jsx)(am, {}), __homeOrigini(d2)"));
});

test("etichette eventi: piatte, squadrate, senza riflessi", () => {
  assert.equal(w.split(".badge,.pce-ev .st{border-radius:2px!important}").length, 3);
  assert.ok(!w.includes("pceShine"));
});

test("etichette: stile iniettato globalmente via __LBL_JS", () => {
  assert.match(w, /const __LBL_JS = /);
  assert.match(w, /S\(__HLK_JS\) \+ S\(__LBL_JS\)/);
});

test("accessibilita: tabella tariffe scorrevole focalizzabile, numeri decorativi a contrasto sufficiente", () => {
  assert.ok(w.includes('tw.tabIndex = 0; tw.setAttribute(\\"role\\", \\"region\\")'));
  assert.ok(w.includes('.pce-park .tw:focus-visible{outline:3px solid #8f6612'));
  assert.ok(w.includes('p[class*="6rem"][aria-hidden="true"]{color:#a8761a!important}'));
});

test("pagina eventi: blocco 'nuovi eventi dal web' subito dopo l'intestazione", () => {
  assert.ok(w.includes('main.insertBefore(sec, hd.nextSibling)'));
  assert.ok(w.includes('main.querySelector(\\":scope > header\\")'));
});

test("eventi dal web: entita HTML decodificate nei testi", () => {
  assert.ok(w.includes('function dec(t) { if (typeof t !== \\"string\\"'));
});

test('home: card City Guide collegate alle sezioni pertinenti con indicatore visibile', () => {
  assert.match(w, /var tg=\[B\+'guide#cat-ristorante',B\+'guide#cat-alloggio',B\+'transport',B\+'guide'\]/);
  assert.match(w, /classList\.add\('pce-go'\)/);
  assert.match(w, /\.pce-go:after\{content:"→"/);
  assert.match(w, /\.pce-go,\.pce-go:after\{transition:none/);
});

test('FVG: bandiera con immagine, testi storici e box "Lo sapevate" in 4 lingue', () => {
  assert.match(w, /class="fv-flag" src="\/letterati\/fvg-bandiera\.webp"/);
  assert.match(w, /"fvg-bandiera": "UklGR/);
  assert.equal((w.match(/ flagQ: "/g) || []).length, 4);
  assert.equal((w.match(/ flagAlt: "/g) || []).length, 4);
  assert.ok(w.includes('settimo vessillo più antico d’Europa'));
  assert.ok(w.includes('seventh oldest banner in Europe'));
  assert.ok(w.includes('siebtälteste Banner Europas'));
  assert.ok(w.includes('sedmi najstarejši prapor v Evropi'));
});

test('FVG: calcari oolitici con foto e PDF consultabili in 4 lingue', () => {
  assert.match(w, /class="fv-ooid" src="\/letterati\/fvg-oolitici\.webp"/);
  assert.match(w, /"fvg-oolitici": "UklGR/);
  assert.equal((w.match(/ ooD: \[\[/g) || []).length, 4);
  assert.ok(w.includes('Note_illustrative_Carta_geologica_FVG.pdf'));
  assert.ok(w.includes('/allegati/Geofvg.pdf'));
  assert.match(w, /<a href="\$\{d\[1\]\}" target="_blank" rel="noopener noreferrer">/);
});

test('FVG: mappa 3D delle province in Identità e paesaggio, 4 lingue', () => {
  assert.match(w, /<figure class="fv-map"><img src="\/letterati\/fvg-province\.webp"/);
  assert.match(w, /"fvg-province": "UklGR/);
  assert.equal((w.match(/ mapCap: "/g) || []).length, 4);
  assert.equal((w.match(/ mapTxt: "/g) || []).length, 4);
});

test('FVG: galleria scorrevole nel patrimonio UNESCO (CC 4.0, a11y, 4 lingue)', () => {
  assert.match(w, /\$\{__fvgGal\(loc\)\}<\/div><\/section>/);
  assert.match(w, /<script>\$\{__FVGAL_JS\}<\/script>/);
  assert.equal((w.match(/"fvg-gal-[a-z-]+": "UklGR/g) || []).length, 29);
  for (const t of ["Immagini dal Friuli Venezia Giulia · CC 4.0", "Images from Friuli Venezia Giulia · CC 4.0", "Bilder aus Friaul-Julisch Venetien · CC 4.0", "Podobe iz Furlanije - Julijske krajine · CC 4.0"]) assert.ok(w.includes(t), t);
  assert.match(w, /aria-roledescription="carousel"/);
  assert.match(w, /\.fv-galb button\{width:44px;height:44px/);
  assert.match(w, /scroll-snap-type:x mandatory/);
});

test('FVG Live nativo: niente iframe, niente viabilità, 4 lingue, dati Open-Meteo, a11y', () => {
  assert.match(w, /<ul class="fv-facts">\$\{facts\}<\/ul>\$\{__fvgLive\(loc, T, ev\)\}/);
  assert.ok(!w.includes('friuli-venezia-giulia-live-t61xd4'));
  assert.ok(!w.includes('__FVGLV_JS'));
  assert.ok(w.includes('<script>${__FVGL_JS}</script>'));
  assert.ok(w.includes('https://api.open-meteo.com/v1/forecast'));
  assert.ok(w.includes('https://air-quality-api.open-meteo.com/v1/air-quality'));
  for (const t of ["FVG Live: meteo e qualità dell'aria", "FVG Live: weather and air quality", "FVG Live: Wetter und Luftqualität", "FVG Live: vreme in kakovost zraka"]) assert.ok(w.includes(t), t);
  assert.match(w, /aria-pressed/);
  assert.match(w, /\.fl-c\{[^}]*min-height:44px/);
  assert.match(w, /\.fl-h:focus-visible/);
  assert.ok(!/viabilit|traffic/i.test(w.slice(w.indexOf('const __FVGL_TXT'), w.indexOf('function __fvgPageHtml'))));
});

test('Meteo e Informazioni: pagina 4 lingue, menu, sitemap, iframe sicuro e a11y', () => {
  assert.match(w, /"\/it\/meteo-informazioni": \["it", "meteo"\]/);
  assert.match(w, /"\/en\/weather-information": \["en", "meteo"\]/);
  assert.ok(w.includes('["meteo-informazioni", "weather-information"]'));
  assert.equal((w.match(/"locali-storici", ?"meteo-informazioni", ?"giunta"/g) || []).length, 3);
  for (const l of ["Meteo e notizie", "Weather and news", "Wetter und Nachrichten", "Vreme in novice"]) assert.ok(w.includes(l), l);
  assert.ok(!w.includes('<iframe src="${__MT_URL}"'));
  assert.ok(!w.includes('__MTW_JS'));
  assert.ok(w.includes('<section class="fl-dk"><div class="container-page">${__fvgLive(loc, T, ev, { t: T.wT, p: T.wP })}'));
  assert.ok(w.includes('src="/letterati/pn-stemma.webp"'));
  assert.match(w, /"pn-stemma": "UklGR/);
  assert.match(w, /rt\[1\] !== "meteo"/);
  assert.match(w, /\.mt-c a\{display:inline-flex;align-items:center;min-height:44px/);
});

test('FVG: inno del Friuli con player YouTube a caricamento al clic (nocookie, a11y, 4 lingue)', () => {
  assert.ok(w.includes('data-id="25Khs8ajEKY"'));
  assert.ok(w.includes("https://www.youtube-nocookie.com/embed/'+w.getAttribute('data-id')"));
  assert.match(w, /<script>\$\{__FVGAN_JS\}<\/script>/);
  assert.equal((w.match(/ anT: "/g) || []).length, 4);
  assert.match(w, /<button type="button" class="fv-anb" aria-label=/);
  assert.ok(!/<iframe[^>]*youtube[^>]*>/.test(w.split("const __FVGAN_JS")[0].split("fv-an-h")[1] || ""));
});

test('FVG: galleria, didascalia del Lago di Cornino', () => {
  assert.ok(w.includes("Lago di Cornino (Forgaria nel Friuli, UD)"));
  assert.ok(!w.includes("Lago turchese a forma di cuore visto dall'alto"));
});

test('FVG: galleria, didascalie Lago di Barcis e Lago di Cavazzo', () => {
  for (const t of ['"Lago di Barcis"', '"Lago di Cavazzo"', '"Lake Barcis"', '"Cavazzo-See"', '"Jezero Barcis"']) assert.ok(w.includes(t), t);
  assert.ok(!w.includes("Lago artificiale con diga"));
});

test('FVG: galleria, didascalie Lago di Sauris e Lago di Doberdò', () => {
  for (const t of ['"Lago di Sauris"', '"Lago di Doberdò"', '"Sauris-See"', '"Doberdò-See"', '"Doberdobsko jezero"']) assert.ok(w.includes(t), t);
  assert.ok(!w.includes("Specchio d'acqua alpino") && !w.includes("Lago carsico"));
});

test('FVG Live: icone meteo giorno/notte, 5 notizie e 5 eventi per provincia, fonti e link sicuri', () => {
  assert.ok(w.includes('"/api/fvg-news"') && w.includes('ansa.it/friuliveneziagiulia/notizie/friuliveneziagiulia_rss.xml'));
  assert.ok(w.includes('out[pv] = list.slice(0, 5)'));
  for (const k of ['night:', 'partn:', 'hail:', 'snow:', 'rain:']) assert.ok(w.includes(k), k);
  assert.ok(w.includes('c===96||c===99'));
  assert.ok(w.includes('current=is_day,'));
  assert.match(w, /@keyframes fl-fall/);
  assert.match(w, /prefers-reduced-motion:reduce\)\{\.fl-k-clear/);
  assert.ok(w.includes('function __fvgProv(p)'));
  assert.ok(w.includes('class="fl-ls fl-evl" data-p="${pv}"'));
  assert.ok(w.includes('rel="noopener noreferrer">${E(e.t)}'));
  assert.ok(w.includes('__NW_OK = /^https:'));
  for (const t of ['Cinque notizie', 'Five news stories', 'Fünf Nachrichten', 'Pet novic', 'Cinque eventi in arrivo', 'Five upcoming events', 'Fünf bevorstehende Veranstaltungen', 'Pet prihajajočih prireditev', 'Grandine', 'Hail', 'Hagel', 'Toča']) assert.ok(w.includes(t), t);
});

test('Scheda Comune: link LinkedIn ufficiale della pagina aziendale', () => {
  assert.ok(w.includes('https://it.linkedin.com/company/comunedipordenone'));
  assert.ok(!w.includes('comune.pordenone.it/it/comune/comunicazione/social/linkedin'));
});

test("giunta regionale: scheda occupazione con immagine e testo alternativo", () => {
  for (const k of ['"fvg-fedriga-occupazione": "', "/letterati/fvg-fedriga-occupazione.webp", "__FVG_OCC.alt[ix]", "<blockquote>${E(__FVG_OCC.quote[ix])}</blockquote>"]) assert.ok(w.includes(k), k);
});

test("Marchio Io sono FVG rimosso", () => {
  assert.ok(!w.includes("fvg-io-sono"));
});

test("mentelocale: pagina Eventi e sezione eventi FVG", async () => {
  const { readFileSync } = await import("node:fs");
  const u = "https://www.mentelocale.it/pordenone/";
  for (const f of ["../worker/worker.patched.mjs", "../tools/fvg-link-client.js", "../tools/fvg-page.js"])
    assert.ok(readFileSync(new URL(f, import.meta.url), "utf8").includes(u), f);
});
