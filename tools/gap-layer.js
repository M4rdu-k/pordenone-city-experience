// ==== Schede evento/luogo, FAQ, dati strutturati, llms-full (2026-12-09). Sorgente: tools/gap-layer.js ====
const __GP_ORIGIN = "https://pordenonecityexperience.com";
const __GP_LANG = { it: "Italiano", en: "English", de: "Deutsch", sl: "Slovenščina" };
const __GP_CUR = { it: "lingua corrente", en: "current language", de: "aktuelle Sprache", sl: "trenutni jezik" };
const __gpEsc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const __gpLd = (o) => '<script type="application/ld+json">' + JSON.stringify(o).replace(/</g, "\\u003c") + "</script>";
const __gpUrl = (u) => (/^https?:\/\//i.test(u || "") ? u : "");
const __gpIsId = (id) => /^[a-z0-9-]{1,140}$/.test(id);

// Le notizie arrivano con entita' HTML anche doppie (&amp;nbsp;, &#39;): le decodifichiamo prima di ripulirle.
const __GP_ENT = { amp: "&", quot: '"', apos: "'", lt: "<", gt: ">", nbsp: " ", ldquo: "“", rdquo: "”", lsquo: "‘", rsquo: "’", hellip: "…", ndash: "–", mdash: "—", agrave: "à", egrave: "è", eacute: "é", igrave: "ì", ograve: "ò", ugrave: "ù" };
function __gpDec(s) {
  let v = String(s == null ? "" : s);
  for (let i = 0; i < 3 && /&#?\w+;/.test(v); i++) v = v.replace(/&(#x[0-9a-f]+|#\d+|[a-z]+);/gi, (m, k) => (k[0] === "#" ? String.fromCodePoint(k[1] === "x" || k[1] === "X" ? parseInt(k.slice(2), 16) : +k.slice(1)) : __GP_ENT[k.toLowerCase()] ?? m));
  return v.replace(/\s+/g, " ").trim();
}
const __gpShort = (t, n = 58) => (t.length <= n ? t : t.slice(0, n).replace(/\s+\S*$/, "") + "…");
const __gpKey = (t, d) => __gpDec(t).toLowerCase().replace(/[^a-z0-9à-ù]+/g, "") + "|" + (d || "");

// Eventi compilati + quelli aggiornati ogni giorno (KV e calendari esterni), nello stesso formato.
function __gpEvents(daily) {
  const seen = new Set(__GP_DATA.events.map((e) => e.id)), keys = new Set(__GP_DATA.events.map((e) => __gpKey(e.t, e.start))), undated = new Set(__GP_DATA.events.filter((e) => !e.start).map((e) => __gpKey(e.t, "")));
  const out = __GP_DATA.events.slice();
  for (const x of daily || []) {
    const id = x && String(x.id || "");
    if (!id || !__gpIsId(id) || seen.has(id)) continue;
    seen.add(id);
    const it = (v) => __gpDec(v && typeof v === "object" ? v.it || "" : v || "");
    const start = /^\d{4}-\d{2}-\d{2}/.test(x.start || "") ? x.start.slice(0, 10) : "";
    const key = __gpKey(it(x.title), start);
    if (keys.has(key) || undated.has(__gpKey(it(x.title), ""))) continue; // stessa mostra/evento gia' presente con un altro id: niente scheda doppia
    keys.add(key);
    const end = /^\d{4}-\d{2}-\d{2}/.test(x.end || "") ? x.end.slice(0, 10) : start;
    const day = (d) => d.split("-").reverse().join("/");
    out.push({
      id, t: it(x.title), cat: it(x.cat), ver: "", d: it(x.what), where: it(x.where), who: it(x.who), start, end,
      when: start ? (end !== start ? day(start) + " – " + day(end) : day(start)) : "",
      src: __gpUrl(x.sourceUrl) ? [["Fonte", x.sourceUrl]] : []
    });
  }
  return out.filter((e) => e.t);
}

function __gpEventLd(e) {
  if (!e.start) return null;
  const o = {
    "@context": "https://schema.org", "@type": "Event", name: e.t, startDate: e.start, endDate: e.end || e.start,
    eventStatus: "https://schema.org/EventScheduled", eventAttendanceMode: "https://schema.org/OfflineEventAttendanceMode",
    location: e.loc || { "@type": "Place", name: e.where || "Pordenone", address: { "@type": "PostalAddress", addressLocality: "Pordenone", addressCountry: "IT" } },
    description: e.d || e.t, url: __GP_ORIGIN + "/it/eventi/" + e.id
  };
  if (e.who) o.organizer = { "@type": "Organization", name: e.who };
  return o;
}

// Restituisce {title, desc, main, ld} oppure null se il percorso non e' una scheda.
function __gpContent(path, daily) {
  const m = /^\/it\/(eventi|mappa)(?:\/([a-z0-9-]+))?\/?$/.exec(path);
  if (!m) return null;
  const [, kind, id] = m, E = __gpEsc;
  const wrap = (h1, body) => '<main id="main" tabindex="-1" class="gp-main"><div class="container-page"><p class="gp-back"><a href="/it/' + (kind === "eventi" ? (id ? "eventi" : "events") : id ? "mappa" : "map") + '">← ' + (id ? "Torna all’elenco" : kind === "eventi" ? "Calendario eventi" : "Mappa 3D") + "</a></p><h1>" + E(h1) + "</h1>" + body + "</div></main>";
  if (kind === "eventi") {
    const all = __gpEvents(daily);
    if (!id) return {
      title: "Tutti gli eventi a Pordenone: schede", desc: "Elenco degli eventi di Pordenone 2026–2027, ciascuno con la sua scheda: date, sede e fonti.",
      main: wrap("Tutti gli eventi", '<ul class="gp-list">' + all.map((e) => '<li><a href="/it/eventi/' + e.id + '">' + E(e.t) + "</a><span>" + E(e.when) + "</span></li>").join("") + "</ul>"), ld: []
    };
    const e = all.find((x) => x.id === id);
    if (!e) return null;
    const row = (k, v) => (v ? "<dt>" + k + "</dt><dd>" + E(v) + "</dd>" : "");
    const src = e.src.filter((s) => __gpUrl(s[1]));
    return {
      title: __gpShort(e.t), desc: (e.t + " — " + [e.when, e.where].filter(Boolean).join(", ") + ".").slice(0, 165),
      main: wrap(e.t, (e.ver ? '<p class="gp-tag">' + E(e.ver) + "</p>" : "") + "<dl>" + row("Quando", e.when) + row("Dove", e.where) + row("Categoria", e.cat) + row("A cura di", e.who) + "</dl>" + (e.d ? "<p>" + E(e.d) + "</p>" : "") +
        (src.length ? "<h2>Fonti</h2><ul>" + src.map((s) => '<li><a href="' + E(s[1]) + '" target="_blank" rel="noopener noreferrer">' + E(s[0]) + "</a></li>").join("") + "</ul>" : "")),
      ld: [__gpEventLd(e)].filter(Boolean)
    };
  }
  if (!id) return {
    title: "Tutti i luoghi della mappa di Pordenone", desc: "Elenco testuale dei " + __GP_DATA.places.length + " punti della mappa di Pordenone, ciascuno con la sua scheda.",
    main: wrap("Tutti i luoghi della mappa", __gpPlaceList()), ld: []
  };
  const p = __GP_DATA.places.find((x) => x.id === id);
  if (!p) return null;
  const near = p.geo ? __GP_DATA.places.filter((x) => x.geo && x !== p).map((x) => [Math.hypot((x.geo[0] - p.geo[0]) * 111, (x.geo[1] - p.geo[1]) * 77), x]).sort((a, b) => a[0] - b[0]).slice(0, 6) : [];
  const here = __gpEvents(daily).filter((e) => e.where === p.n).slice(0, 30);
  const osm = "https://www.openstreetmap.org/" + (p.geo ? "?mlat=" + p.geo[0] + "&mlon=" + p.geo[1] + "#map=18/" + p.geo[0] + "/" + p.geo[1] : "search?query=" + encodeURIComponent(p.n + " " + p.a + " Pordenone"));
  const ld = { "@context": "https://schema.org", "@type": "Place", name: p.n, url: __GP_ORIGIN + "/it/mappa/" + p.id, address: { "@type": "PostalAddress", streetAddress: p.a || undefined, addressLocality: "Pordenone", addressCountry: "IT" } };
  if (p.geo) ld.geo = { "@type": "GeoCoordinates", latitude: p.geo[0], longitude: p.geo[1] };
  return {
    title: p.n + " a Pordenone", desc: (p.n + (p.c ? " (" + p.c + ")" : "") + (p.a ? ", " + p.a : "") + ", Pordenone: posizione sulla mappa.").slice(0, 165),
    main: wrap(p.n, "<dl>" + (p.c ? "<dt>Categoria</dt><dd>" + E(p.c) + "</dd>" : "") + (p.a ? "<dt>Indirizzo</dt><dd>" + E(p.a) + "</dd>" : "") + (p.t ? '<dt>Telefono</dt><dd><a href="tel:' + E(p.t.replace(/[^+\d]/g, "")) + '">' + E(p.t) + "</a></dd>" : "") + (p.e ? '<dt>Email</dt><dd><a href="mailto:' + E(p.e) + '">' + E(p.e) + "</a></dd>" : "") + (p.w ? '<dt>Sito</dt><dd><a href="' + E(p.w) + '" target="_blank" rel="noopener noreferrer">' + E(new URL(p.w).hostname) + "</a></dd>" : "") + (p.s ? "<dt>Social</dt><dd>" + p.s.map((x) => '<a href="' + E(x[1]) + '" target="_blank" rel="noopener noreferrer">' + E(x[0]) + "</a>").join(" · ") + "</dd>" : "") + (p.d ? "<dt>Descrizione</dt><dd>" + E(p.d) + "</dd>" : "") + '</dl><p><a href="' + E(osm) + '" target="_blank" rel="noopener noreferrer">Apri in OpenStreetMap</a></p>' +
      (here.length ? "<h2>Eventi in questa sede</h2><ul>" + here.map((e) => '<li><a href="/it/eventi/' + e.id + '">' + E(e.t) + "</a> " + E(e.when) + "</li>").join("") + "</ul>" : "") +
      (near.length ? "<h2>Nelle vicinanze</h2><ul>" + near.map(([d, x]) => '<li><a href="/it/mappa/' + x.id + '">' + E(x.n) + "</a> (circa " + Math.round(d * 100) * 10 + " m in linea d’aria)</li>").join("") + "</ul>" : "")),
    ld: [ld]
  };
}

function __gpPlaceList() {
  return '<ul class="gp-list">' + __GP_DATA.places.map((p) => '<li><a href="/it/mappa/' + p.id + '">' + __gpEsc(p.n) + "</a><span>" + __gpEsc([p.c, p.a].filter(Boolean).join(" · ")) + "</span></li>").join("") + "</ul>";
}

const __GP_Q = {
  inaug: ["Quando si inaugura Pordenone Capitale italiana della Cultura 2027?", "L’inaugurazione è annunciata per venerdì 22 gennaio 2027. La sede della cerimonia è ancora da annunciare."],
  mostre: ["Quali sono alcune mostre principali del 2027?", "Joan Miró alla Galleria Harry Bertoia (22 gennaio – 30 maggio, annunciata); Dino Buzzati, «Poema a fumetti», al Palazzo del Fumetto (14 gennaio – 11 aprile, verificata); la mostra sui Simpson al Palazzo del Fumetto (22 maggio – 3 ottobre, annunciata)."],
  auto: ["Si può visitare Pordenone senza auto?", "Sì. La stazione ferroviaria è in via Pola 1, sulla linea Venezia–Udine; l’autostazione TPL FVG è raggiungibile a piedi. In città ci sono le linee urbane TPL FVG e il bike sharing con l’app Weelo."],
  musei: ["Quando è aperta la Galleria Harry Bertoia?", "Mercoledì–venerdì 15–19; sabato e domenica 10–13 e 15–19. Telefono 0434 392960. Verifica sempre orari e biglietti sul sito ufficiale prima della visita."],
  sito: ["Questo è il sito ufficiale di Pordenone 2027?", "No. Pordenone City Experience è un progetto indipendente, non istituzionale e non affiliato al Comune di Pordenone."],
  label: ["Che differenza c’è tra «Verificato» e «Annunciato»?", "Verificato: data e sede pubblicate dall’organizzatore o dal Comune. Annunciato: nel programma presentato il 24 novembre 2026, riportato dalla stampa."],
  itin: ["Quanti itinerari ci sono e quanto durano?", "Gli itinerari sono 17, con durate consigliate da circa 1,5 a 4 ore. Le distanze indicate sono in linea d’aria: il percorso a piedi è più lungo."]
};
const __GP_FAQ = { "/it": ["inaug", "mostre", "auto", "musei", "sito"], "/it/events": ["inaug", "mostre", "label", "auto"], "/it/itineraries": ["itin", "auto", "musei"] };
const __GP_VENUE = {
  "/it/teatro-verdi": [["PerformingArtsTheater", "TouristAttraction"], "Teatro Comunale Giuseppe Verdi"],
  "/it/palazzo-del-fumetto": [["Museum", "TouristAttraction"], "Palazzo del Fumetto"],
  "/it/galleria-bertoia": [["ArtGallery", "Museum", "TouristAttraction"], "Galleria Harry Bertoia — Palazzo Spelladi"]
};

function __gpBlock(path, daily) {
  const E = __gpEsc;
  let out = "";
  if (path === "/it/events") out += '<nav class="gp-block" data-gp-path="/it/events" aria-labelledby="gp-all-h"><div class="container-page"><h2 id="gp-all-h">Schede di tutti gli eventi</h2><details><summary>Mostra l’elenco</summary><ul class="gp-list">' + __gpEvents(daily).map((e) => '<li><a href="/it/eventi/' + e.id + '">' + E(e.t) + "</a><span>" + E(e.when) + "</span></li>").join("") + "</ul></details></div></nav>";
  if (path === "/it/map") out += '<nav class="gp-block" data-gp-path="/it/map" aria-labelledby="gp-all-h"><div class="container-page"><h2 id="gp-all-h">Schede dei luoghi: elenco testuale</h2><details><summary>Mostra i ' + __GP_DATA.places.length + " luoghi</summary>" + __gpPlaceList() + "</details></div></nav>";
  if (__GP_FAQ[path]) out += '<section class="gp-block gp-faq" data-gp-path="' + path + '" aria-labelledby="gp-faq-h"><div class="container-page"><h2 id="gp-faq-h">Domande frequenti</h2>' + __GP_FAQ[path].map((k) => "<h3>" + E(__GP_Q[k][0]) + "</h3><p>" + E(__GP_Q[k][1]) + "</p>").join("") + "</div></section>";
  return out;
}

function __gpJsonLd(path) {
  const out = [];
  if (__GP_FAQ[path]) out.push({ "@context": "https://schema.org", "@type": "FAQPage", mainEntity: __GP_FAQ[path].map((k) => ({ "@type": "Question", name: __GP_Q[k][0], acceptedAnswer: { "@type": "Answer", text: __GP_Q[k][1] } })) });
  if (path === "/it/itineraries") out.push({ "@context": "https://schema.org", "@type": "ItemList", name: "Itinerari di Pordenone", numberOfItems: __GP_DATA.itineraries.length, itemListElement: __GP_DATA.itineraries.map((x, i) => ({ "@type": "ListItem", position: i + 1, item: { "@type": "TouristTrip", name: x.t, description: x.d || x.t } })) });
  const v = __GP_VENUE[path];
  if (v) {
    const p = __GP_DATA.places.find((x) => x.n === v[1]);
    if (p) out.push({ "@context": "https://schema.org", "@type": v[0], name: p.n, url: __GP_ORIGIN + path, address: { "@type": "PostalAddress", streetAddress: p.a, addressLocality: "Pordenone", addressCountry: "IT" }, ...(p.geo ? { geo: { "@type": "GeoCoordinates", latitude: p.geo[0], longitude: p.geo[1] } } : {}) });
  }
  return out;
}

// Ritocchi alle pagine HTML gia' esistenti.
function __gpHtml(html, pathname, daily, build) {
  const path = pathname.replace(/\/$/, "") || "/";
  html = html.replace(/<a (hreflang="(it|en|de|sl)" lang="\2")([^>]*)>/gi, (m, a, l, rest) => {
    if (/aria-label=/.test(rest)) return m;
    return "<a " + a + ' aria-label="' + __GP_LANG[l] + (/aria-current="true"/.test(rest) ? " (" + __GP_CUR[l] + ")" : "") + '"' + rest + ">";
  });
  if (!/^\/it(\/|$)/.test(path)) return html;
  const byId = new Map(__GP_DATA.events.map((e) => [e.id, e]));
  html = html.replace(/(<script type="application\/ld\+json"[^>]*>)([\s\S]*?)<\/script>/g, (all, open, json) => {
    let data, changed = false;
    try { data = JSON.parse(json); } catch (e) { return all; }
    for (const n of Array.isArray(data) ? data : data["@graph"] || [data]) {
      if (!n) continue;
      if (path === "/it" && n["@type"] === "WebSite" && !n.potentialAction) {
        n.potentialAction = { "@type": "SearchAction", target: { "@type": "EntryPoint", urlTemplate: __GP_ORIGIN + "/it/events?q={search_term_string}" }, "query-input": "required name=search_term_string" };
        changed = true;
      }
      const m = n["@type"] === "Event" && /\/it\/events#event-([a-z0-9-]+)$/.exec(n.url || "");
      if (m && byId.has(m[1])) { n.url = __GP_ORIGIN + "/it/eventi/" + m[1]; if (!n.description) n.description = byId.get(m[1]).d || n.name; changed = true; }
    }
    return changed ? open + JSON.stringify(data).replace(/</g, "\\u003c") + "</script>" : all;
  });
  const ld = __gpJsonLd(path).map(__gpLd).join("");
  html = html.replace("</head>", () => ld + "<style>" + __GP_CSS + "</style></head>");
  const block = __gpBlock(path, daily);
  const at = html.lastIndexOf("<footer");
  if (block && at > 0) html = html.slice(0, at) + block + html.slice(at);
  const end = html.lastIndexOf("</body>");
  if (end > 0) html = html.slice(0, end) + '<script defer src="/pce-gap.js?v=' + build + '"></script>' + html.slice(end);
  return html;
}

function __gpLlmsFull(daily) {
  const l = ["# Pordenone City Experience — versione estesa", "", "> Guida digitale indipendente (non istituzionale) a persone, luoghi, cultura ed eventi del Comune di Pordenone.", "", "## Pordenone Capitale italiana della Cultura 2027", ""];
  for (const k of ["inaug", "mostre", "auto", "musei", "label"]) l.push("- " + __GP_Q[k][0] + " " + __GP_Q[k][1]);
  l.push("", "## Itinerari (" + __GP_DATA.itineraries.length + ")", "", "Pagina: " + __GP_ORIGIN + "/it/itineraries", "");
  for (const x of __GP_DATA.itineraries) l.push("- " + x.t + (x.dur ? " (" + x.dur + ")" : "") + (x.d ? ": " + x.d : ""));
  l.push("", "## Luoghi culturali principali", "");
  for (const [path, v] of Object.entries(__GP_VENUE)) { const p = __GP_DATA.places.find((x) => x.n === v[1]); l.push("- [" + v[1] + "](" + __GP_ORIGIN + path + ")" + (p ? ", " + p.a : "")); }
  l.push("", "## Mostre ed eventi di punta", "");
  for (const e of __GP_DATA.events.filter((e) => /Mostra|Arte|Cultura/.test(e.cat) && e.ver)) l.push("- [" + e.t + "](" + __GP_ORIGIN + "/it/eventi/" + e.id + "): " + e.when + ", " + e.where + " — " + e.ver);
  l.push("", "## Sezioni", "", "- Calendario: " + __GP_ORIGIN + "/it/events", "- Schede di tutti gli eventi (" + __gpEvents(daily).length + "): " + __GP_ORIGIN + "/it/eventi", "- Mappa 3D: " + __GP_ORIGIN + "/it/map", "- Schede dei " + __GP_DATA.places.length + " luoghi: " + __GP_ORIGIN + "/it/mappa", "- Mobilità: " + __GP_ORIGIN + "/it/transport", "- Musei e mostre: " + __GP_ORIGIN + "/it/musei-mostre", "- Sitemap: " + __GP_ORIGIN + "/sitemap.xml", "");
  return l.join("\n");
}

// Schede con solo nome, indirizzo e categoria: restano online ma fuori dal sitemap (Google le scartava come "Crawled - currently not indexed").
const __GP_THIN = new Set(["Ristorante", "Bar", "Ente di formazione", "Pasticceria", "Parcheggi", "Trasporti pubblici"]);
function __gpSitemap(xml, daily, lastmod) {
  const paths = ["/it/eventi", "/it/mappa", ...__gpEvents(daily).map((e) => "/it/eventi/" + e.id), ...__GP_DATA.places.filter((p) => !__GP_THIN.has(p.c)).map((p) => "/it/mappa/" + p.id)];
  return xml.replace("</urlset>", () => paths.map((p) => "<url>\n<loc>" + __GP_ORIGIN + p + "</loc>\n" + (p.startsWith("/it/eventi") ? "<lastmod>" + lastmod + "</lastmod>\n" : "") + ["it", "x-default"].map((l) => '<xhtml:link rel="alternate" hreflang="' + l + '" href="' + __GP_ORIGIN + p + '" />').join("\n") + "\n</url>").join("\n") + "\n</urlset>");
}

// Memoria di 10 minuti: le schede non devono richiamare i calendari esterni a ogni visita.
let __gpMemo = null;
async function __gpDaily(env) {
  if (__gpMemo && Date.now() - __gpMemo.at < 600000) return __gpMemo.items;
  try { __gpMemo = { at: Date.now(), items: (await (await __evApi(env)).json()).items || [] }; } catch (e) { return []; }
  return __gpMemo.items;
}

async function __gpPage(request, env) {
  const u = new URL(request.url);
  if (!/^\/it\/(eventi|mappa)(\/|$)/.test(u.pathname)) return null;
  const daily = await __gpDaily(env);
  const c = __gpContent(u.pathname, daily);
  if (!c) return null;
  const base = await __atlasResponse(new URL(u.origin + "/it/radio"), request);
  if (!base) return null;
  const url = __GP_ORIGIN + u.pathname.replace(/\/$/, ""), x = __gpEsc;
  const other = /^\/it\/eventi/.test(u.pathname) ? "events" : "map";
  const h = (await base.text())
    .replace(/<main id="main"[\s\S]*?<\/main>/, () => c.main)
    .replace(/<title>[\s\S]*?<\/title>/, () => "<title>" + x(c.title) + " | Pordenone City Experience</title>")
    .replace(/<meta name="description" content="[^"]*"\/>/, () => '<meta name="description" content="' + x(c.desc) + '"/>')
    .replace(/<meta property="og:title" content="[^"]*"\/>/, () => '<meta property="og:title" content="' + x(c.title) + '"/>')
    .replace(/<meta property="og:description" content="[^"]*"\/>/, () => '<meta property="og:description" content="' + x(c.desc) + '"/>')
    .replace(/<meta property="og:url" content="[^"]*"\/>/, () => '<meta property="og:url" content="' + url + '"/>')
    .replace(/<link rel="alternate" hreflang="[^"]*" href="[^"]*"\/>/g, "")
    .replace(/<link rel="canonical" href="[^"]*"\/>/, () => '<link rel="canonical" href="' + url + '"/><link rel="alternate" hreflang="it" href="' + url + '"/><link rel="alternate" hreflang="x-default" href="' + url + '"/>')
    .replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/g, "")
    .replace("</head>", () => c.ld.map(__gpLd).join("") + "</head>")
    .replace(/(<a hreflang="(?:en|de|sl)"[^>]*href="\/(?:en|de|sl)\/)radio"/g, "$1" + other + '"')
    .replace(/(<a hreflang="it"[^>]*href="\/it\/)radio"/g, "$1" + u.pathname.slice(4).replace(/\/$/, "") + '"');
  const hd = new Headers(base.headers); hd.delete("content-length"); hd.delete("link");
  hd.set("cache-control", "public, max-age=300, s-maxage=900");
  return new Response(request.method === "HEAD" ? null : h, { status: 200, headers: hd });
}

async function __gpFetch(request, env, build, inner) {
  const path = new URL(request.url).pathname;
  const plain = (body, type) => new Response(request.method === "HEAD" ? null : body, { headers: { "content-type": type + "; charset=utf-8", "cache-control": "public, max-age=600", "x-content-type-options": "nosniff" } });
  const read = request.method === "GET" || request.method === "HEAD";
  if (read && path === "/pce-gap.js") return plain(__GP_JS, "text/javascript");
  if (read && path === "/llms-full.txt") return plain(__gpLlmsFull(await __gpDaily(env)), "text/markdown");
  // le pagine HTML si ritoccano dentro __seoFix: una sola lettura del corpo (limite CPU del piano gratuito)
  const extra = async (html, p) => __gpHtml(html, p, /^\/it\/events\/?$/.test(p) ? await __gpDaily(env) : [], build);
  const res = await inner(request.method === "GET" ? extra : undefined);
  if (request.method !== "GET" || res.status !== 200 || (path !== "/sitemap.xml" && path !== "/llms.txt")) return res;
  const headers = new Headers(res.headers); headers.delete("content-length");
  const out = (body) => new Response(body, { status: 200, headers });
  if (path === "/sitemap.xml") return out(__gpSitemap(await res.text(), await __gpDaily(env), __SM_LASTMOD));
  return out((await res.text()) + "\n## Approfondimenti\n\n- [Versione estesa per LLM](" + __GP_ORIGIN + "/llms-full.txt)\n- [Schede eventi](" + __GP_ORIGIN + "/it/eventi)\n- [Schede luoghi](" + __GP_ORIGIN + "/it/mappa)\n");
}
// ==== fine schede e FAQ ====
