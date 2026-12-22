// ==== Rifinitura SEO/link delle pagine HTML (audit 2026-12-08). Sorgente: tools/seo-fix.js ====
const __SF_LANGS = ["it", "en", "de", "sl"];
const __SF_HTTPS = ["www.bbcivico22.it", "www.giardinoincitta.it", "www.hotelmontereale.com", "www.hotelresidenceitalia.com", "www.hotelsantin.it", "www.palacehotelmoderno.it", "www.parkhotelpordenone.it", "www.voceneldeserto.org", "www.wcnradio.it"];
const __SF_DESC = {
  discover: {"it": "Storia, volti e luoghi di Pordenone: il pittore Il Pordenone, il beato Odorico, i cotonifici, la Zanussi e l'ingegner Pitter, che portò l'elettricità a Venezia.", "en": "History, people and places of Pordenone: the painter Il Pordenone, Blessed Odoric, Zanussi and engineer Antonio Pitter, who sent electricity to Venice.", "de": "Geschichte, Gesichter und Orte Pordenones: Il Pordenone, der selige Odorico, Zanussi und Ingenieur Antonio Pitter, der Venedig mit Strom versorgte.", "sl": "Zgodovina, obrazi in kraji Pordenona: slikar Il Pordenone, blaženi Odorik, Zanussi in inženir Antonio Pitter, ki je v Benetke pripeljal elektriko."},
  guide: { it: "Guida pratica di Pordenone: musei, teatri, palazzi, biblioteche, librerie, ristoranti, pasticcerie, centri culturali e associazioni.", en: "Practical guide to Pordenone: museums, theatres, palaces, libraries, bookshops, restaurants, pastry shops, cultural centres and associations.", de: "Praktischer Führer für Pordenone: Museen, Theater, Paläste, Bibliotheken, Buchhandlungen, Restaurants, Konditoreien und Kulturzentren.", sl: "Praktični vodnik po Pordenonu: muzeji, gledališča, palače, knjižnice, knjigarne, restavracije, slaščičarne in kulturna središča." },
  about: { it: "Il progetto Pordenone City Experience: chi lo realizza, fonti, crediti delle immagini e indipendenza dalle istituzioni.", en: "About Pordenone City Experience: who makes it, sources, image credits and its independence from public institutions." }
};
const __SF_PITTER = { it: "Ingegnere elettrotecnico", en: "Electrical engineer", de: "Elektroingenieur", sl: "Elektrotehnični inženir" };
const __SF_LIST = { it: "Elenco delle strutture", en: "List of places to stay", de: "Verzeichnis der Unterkünfte", sl: "Seznam nastanitev" };
const __SF_TITLE = {
  "de/": "Pordenone City Experience — Reiseführer: Menschen, Orte, Events",
  "en/artists": "Artists of Pordenone: painters, sculptors, comics artists",
  "de/artists": "Künstler aus Pordenone: Maler, Bildhauer, Comiczeichner"
};
// Toglie dai dati strutturati gli eventi finiti prima di oggi (data di Roma).
function __sfLd(html, today) {
  return html.replace(/(<script type="application\/ld\+json"[^>]*>)([\s\S]*?)<\/script>/g, (all, open, json) => {
    let data;
    try { data = JSON.parse(json); } catch (e) { return all; }
    const live = (e) => !(e && e["@type"] === "Event" && (e.endDate || e.startDate) && String(e.endDate || e.startDate).slice(0, 10) < today);
    const list = Array.isArray(data) ? data : data["@graph"] || [data];
    const kept = list.filter(live);
    if (kept.length === list.length) return all;
    if (!kept.length) return "";
    const out = Array.isArray(data) ? kept : { ...data, "@graph": kept };
    return open + JSON.stringify(out).replace(/</g, "\\u003c") + "</script>";
  });
}
function __sfPages() {
  const map = new Map();
  const items = [...__SM_CORE.map((s) => [s, s]), ...__SM_PAGES];
  for (const [it, en] of items) {
    const langs = __SF_LANGS;
    const path = (l) => { const s = l === "it" ? it : en; return "/" + l + (s ? "/" + s : ""); };
    const alts = langs.map((l) => [l, __SM_BASE + path(l)]).concat([["x-default", __SM_BASE + path("en")]]);
    for (const l of langs) map.set(path(l), { lang: l, key: en, alts });
  }
  return map;
}
const __sfPlain = (s) => s.replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
function __sfHead(head, page, url) {
  const meta = (k) => new RegExp('<meta (?:name|property)="' + k + '" content="([^"]*)"\\s*/?>');
  const get = (k) => (meta(k).exec(head) || [])[1];
  const set = (attr, k, v) => {
    const tag = "<meta " + attr + '="' + k + '" content="' + v + '"/>';
    if (meta(k).test(head)) head = head.replace(meta(k), () => tag); else head += tag;
  };
  let title = (/<title>([^<]*)<\/title>/.exec(head) || [])[1] || "";
  const fixed = __SF_TITLE[page.lang + "/" + page.key];
  if (fixed) {
    head = head.replace("<title>" + title + "</title>", () => "<title>" + fixed + "</title>"); title = fixed;
    set("property", "og:title", fixed);
  }
  if (__sfPlain(title).length > 70) {
    const short = title.replace(/\s*[|·]\s*Pordenone City Experience\s*$/, "");
    head = head.replace("<title>" + title + "</title>", () => "<title>" + short + "</title>"); title = short;
  }
  const own = __SF_DESC[page.key] && __SF_DESC[page.key][page.lang];
  let desc = own || get("description") || "";
  if (__sfPlain(desc).length > 170) desc = desc.slice(0, 165).replace(/\s+\S*$/, "").replace(/[,;:.]+$/, "") + "…";
  if (desc && desc !== get("description")) { set("name", "description", desc); set("property", "og:description", desc); }
  head = head.replace(/<link\b[^>]*\brel="(?:canonical|alternate)"[^>]*>/g, (t) => (/rel="canonical"|hreflang=/i.test(t) ? "" : t));
  head += '<link rel="canonical" href="' + url + '"/>' + page.alts.map(([l, u]) => '<link rel="alternate" hreflang="' + l + '" href="' + u + '"/>').join("");
  set("property", "og:url", url);
  if (!get("og:title")) set("property", "og:title", title.replace(/"/g, "&quot;"));
  if (!get("og:description") && desc) set("property", "og:description", desc);
  if (!get("og:image")) set("property", "og:image", __LOGO_OG);
  if (!get("twitter:card")) set("name", "twitter:card", "summary_large_image");
  if (!head.includes("application/ld+json")) {
    const ld = { "@context": "https://schema.org", "@type": "WebPage", url, name: __sfPlain(title), description: __sfPlain(desc), inLanguage: page.lang, isPartOf: { "@type": "WebSite", name: "Pordenone City Experience", url: __SM_BASE } };
    head += '<script type="application/ld+json">' + JSON.stringify(ld).replace(/</g, "\\u003c") + "</script>";
  }
  if (page.key === "discover") {
    const who = { "@context": "https://schema.org", "@type": "Person", "@id": url + "#antonio-pitter", name: "Antonio Pitter", jobTitle: __SF_PITTER[page.lang], birthDate: "1867-04-14", birthPlace: { "@type": "Place", name: "Rorai Grande, Pordenone" }, deathDate: "1936", deathPlace: { "@type": "Place", name: "Venezia" }, alumniOf: { "@type": "CollegeOrUniversity", name: "Politecnico di Milano" }, image: __SM_BASE + "/letterati/pitter-antonio.webp?v=10", url: url + "#person-pitter", mainEntityOfPage: url };
    head += '<script type="application/ld+json">' + JSON.stringify(who).replace(/</g, "\\u003c") + "</script>";
  }
  return head;
}
function __sfHtml(html, pathname) {
  const path = pathname.replace(/\/$/, "");
  const page = __sfPages().get(path);
  const lang = page ? page.lang : (/^\/(it|en|de|sl)(\/|$)/.exec(path) || [])[1];
  if (!lang) return html;
  const cut = html.indexOf("</head>");
  if (cut < 0) return html;
  const head = page ? __sfHead(html.slice(0, cut), page, __SM_BASE + path) : html.slice(0, cut);
  let body = html.slice(cut)
    .replace(/href="http:\/\/([^/"]+)/g, (m, host) => (__SF_HTTPS.includes(host) ? 'href="https://' + host : m));
  for (const [it, en] of __SM_PAGES) if (it !== en) body = body.replace(new RegExp('href="/(en|de|sl)/' + it + '(?=["#?])', "g"), 'href="/$1/' + en);
  if (page && page.key === "weather-information") body = body.split('href="#eventi"').join('href="/' + lang + "/" + (lang === "it" ? "scopri-il-friuli-venezia-giulia" : "discover-friuli-venezia-giulia") + '#eventi"');
  if (page && page.key === "hospitality") body = body.replace('<ul class="os-grid oc-list">', () => '<h3 class="sr-only">' + __SF_LIST[lang] + '</h3><ul class="os-grid oc-list">');
  if (typeof __FOOT === "object" && body.includes("<footer") && !body.includes("pce-fnav")) body = body.replace(/<footer[\s\S]*?<\/footer>/, () => __FOOT[lang]);
  const skin = typeof __PCE_SKIN === "string" ? '<style id="pce-skin">' + __PCE_SKIN + "</style>" : "";
  const today = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Rome" }).format(new Date());
  return __sfLd(head + skin + body, today);
}
async function __seoFix(request, response, extra) {
  if (request.method !== "GET" || response.status !== 200 || !(response.headers.get("content-type") || "").includes("text/html")) return response;
  const headers = new Headers(response.headers); headers.delete("content-length");
  const p = new URL(request.url).pathname, h = __sfHtml(await response.text(), p);
  return new Response(extra ? await extra(h, p) : h, { status: 200, headers });
}
// ==== fine rifinitura SEO ====
