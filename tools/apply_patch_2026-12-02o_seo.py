P='worker/worker.patched.mjs'
s=open(P,encoding='utf8').read()
def rep(old,new,label):
    global s
    assert s.count(old)==1,(label,s.count(old)); s=s.replace(old,new)
rep('''  return new HTMLRewriter().on('link[rel~="icon"], link[rel="apple-touch-icon"], link[rel="shortcut icon"]', { element(el) { el.remove(); } })''',
'''  const st = { ogi: 0, tw: 0, title: "", alts: {} };
  return new HTMLRewriter().on("html", { element(el) { st.lang = el.getAttribute("lang") || "it"; } })
    .on("title", { text(t) { st.title += t.text; if (!t.lastInTextNode) { t.remove(); return; } const b = st.title.trim() === "Pordenone City Experience" && __SEO_HOME[st.lang]; t.replace(b || st.title, { html: true }); if (b) st.title = b; } })
    .on('meta[name="description"]', { element(el) { st.desc = el.getAttribute("content") || ""; } })
    .on('link[rel="canonical"]', { element(el) { st.url = el.getAttribute("href") || ""; } })
    .on('link[rel="alternate"]', { element(el) { const h = el.getAttribute("hreflang"); if (h) st.alts[h] = el.getAttribute("href"); } })
    .on('meta[property="og:title"]', { element(el) { st.og = el.getAttribute("content") || ""; if (st.og === "Pordenone City Experience" && __SEO_HOME[st.lang]) { st.og = __SEO_HOME[st.lang]; el.setAttribute("content", st.og); } } })
    .on('meta[property="og:description"]', { element(el) { st.ogd = el.getAttribute("content") || ""; } })
    .on('meta[property="og:locale"]', { element(el) { el.setAttribute("content", __SEO_LOC[st.lang] || "it_IT"); } })
    .on('meta[name="twitter:title"]', { element(el) { if (st.og) el.setAttribute("content", st.og); } })
    .on('meta[name="twitter:description"]', { element(el) { if (st.ogd) el.setAttribute("content", st.ogd); } })
    .on('meta[name="twitter:image"]', { element(el) { st.tw = 1; } })
    .on('link[rel~="icon"], link[rel="apple-touch-icon"], link[rel="shortcut icon"]', { element(el) { el.remove(); } })''','head')
rep('''.on('meta[property="og:image"], meta[name="twitter:image"]', { element(el) { el.setAttribute("content", __LOGO_OG); } })''',
'''.on('meta[property="og:image"], meta[name="twitter:image"]', { element(el) { st.ogi = 1; el.setAttribute("content", __LOGO_OG); } })''','ogi')
rep('''.on("head", { element(el) { el.append("<style>" + __NAV_FIT_CSS + __PF_CSS + "</style>" + __LOGO_HEAD, { html: true }); } })''',
'''.on("head", { element(el) { el.append("<style>" + __NAV_FIT_CSS + __PF_CSS + "</style>" + __LOGO_HEAD, { html: true }); el.onEndTag((end) => end.before(__seoTail(st), { html: true })); } })''','tail')
rep('function __litInjectTts(response) {','''const __SEO_HOME = { it: "Pordenone City Experience \\u2014 guida a persone, luoghi ed eventi", en: "Pordenone City Experience \\u2014 a guide to people, places and events", de: "Pordenone City Experience \\u2014 Reisef\\u00fchrer zu Menschen, Orten und Veranstaltungen", sl: "Pordenone City Experience \\u2014 vodnik po ljudeh, krajih in dogodkih" };
const __SEO_LOC = { it: "it_IT", en: "en_GB", de: "de_DE", sl: "sl_SI" };
function __seoTail(st) {
  const j = (o) => JSON.stringify(o).replace(/</g, "\\\\u003c");
  let h = "";
  if (!st.ogi) h += '<meta property="og:image" content="' + __LOGO_OG + '"/>';
  if (!st.tw) h += '<meta name="twitter:image" content="' + __LOGO_OG + '"/>';
  if (st.alts.en && !st.alts["x-default"]) h += '<link rel="alternate" hreflang="x-default" href="' + st.alts.en + '"/>';
  if (st.url) {
    const site = "https://pordenonecityexperience.com", home = /^https:\\/\\/pordenonecityexperience\\.com\\/(it|en|de|sl)\\/?$/.test(st.url);
    const org = { "@type": "Organization", "@id": site + "/#org", name: "Pordenone City Experience", url: site, logo: __LOGO_OG, founder: { "@type": "Organization", name: "MNC Software Development" } };
    const graph = [org, { "@type": "WebSite", "@id": site + "/#site", url: site, name: "Pordenone City Experience", inLanguage: ["it", "en", "de", "sl"], publisher: { "@id": site + "/#org" } },
      { "@type": "WebPage", "@id": st.url + "#page", url: st.url, name: st.og || st.title, description: st.desc || st.ogd || "", inLanguage: st.lang, isPartOf: { "@id": site + "/#site" }, publisher: { "@id": site + "/#org" }, primaryImageOfPage: __LOGO_OG }];
    if (!home) graph.push({ "@type": "BreadcrumbList", itemListElement: [{ "@type": "ListItem", position: 1, name: "Pordenone City Experience", item: site + "/" + st.lang }, { "@type": "ListItem", position: 2, name: st.og || st.title, item: st.url }] });
    h += '<script type="application/ld+json">' + j({ "@context": "https://schema.org", "@graph": graph }) + "</script>";
  }
  return h;
}
function __litInjectTts(response) {''','defs')
rep('__BUILD_ID = "1796251062"','__BUILD_ID = "1796252063"','build')
open(P,'w',encoding='utf8').write(s);print('ok')
