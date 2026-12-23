// ==== Pagina "Sport e ASD" (MNC Software Development) ====
// Sorgente: tools/sport-page.js; dati: data/sport.json (tools/build_sport.py). Usa __SCL_STYLE della pagina Scuole.
const __SPT_SLUG = "sport-asd";
const __SPT_TXT = {
  it: { title: "Sport e ASD", desc: "Associazioni sportive, palestre e impianti a Pordenone: discipline, indirizzi, contatti, orari, siti e social.",
    lead: "Associazioni sportive, palestre e centri sportivi della città. Le schede riassumono pagine pubbliche: verifica sempre orari e iscrizioni con la struttura.",
    nav: "Sezioni", g: { asd: "Associazioni sportive", palestre: "Palestre", impianti: "Centri e impianti sportivi" }, note: "Elenco non esaustivo, in aggiornamento.", upd: "Ultimo aggiornamento",
    disc: "Discipline", hours: "Orari", site: "Sito", tel: "Telefono", mail: "Email", social: "Social", src: "Fonte", see: "Vedi anche", cnt: "schede" },
  en: { title: "Sport and clubs", desc: "Sports clubs, gyms and facilities in Pordenone: disciplines, addresses, contacts, hours, websites and social channels.",
    lead: "Sports clubs, gyms and sports centres in the city. Entries summarise public pages: always check hours and enrolment with the venue.",
    nav: "Sections", g: { asd: "Sports clubs", palestre: "Gyms", impianti: "Sports centres and facilities" }, note: "Not an exhaustive list, and still growing.", upd: "Last updated",
    disc: "Disciplines", hours: "Hours", site: "Website", tel: "Phone", mail: "Email", social: "Social", src: "Source", see: "See also", cnt: "entries" },
  de: { title: "Sport und Vereine", desc: "Sportvereine, Fitnessstudios und Anlagen in Pordenone: Disziplinen, Adressen, Kontakte, Zeiten, Websites und soziale Medien.",
    lead: "Sportvereine, Studios und Sportzentren der Stadt. Die Einträge fassen öffentliche Seiten zusammen: Zeiten und Anmeldung bitte direkt erfragen.",
    nav: "Bereiche", g: { asd: "Sportvereine", palestre: "Fitnessstudios", impianti: "Sportzentren und Anlagen" }, note: "Keine vollständige Liste, wird laufend erweitert.", upd: "Zuletzt aktualisiert",
    disc: "Disziplinen", hours: "Zeiten", site: "Website", tel: "Telefon", mail: "E-Mail", social: "Soziale Medien", src: "Quelle", see: "Siehe auch", cnt: "Einträge" },
  sl: { title: "Šport in društva", desc: "Športna društva, telovadnice in objekti v Pordenonu: panoge, naslovi, kontakti, urniki, spletne strani in družbena omrežja.",
    lead: "Športna društva, telovadnice in športni centri v mestu. Vnosi povzemajo javne strani: urnik in vpis vedno preverite pri ustanovi.",
    nav: "Razdelki", g: { asd: "Športna društva", palestre: "Telovadnice", impianti: "Športni centri in objekti" }, note: "Seznam ni popoln in se dopolnjuje.", upd: "Zadnja posodobitev",
    disc: "Panoge", hours: "Urnik", site: "Spletna stran", tel: "Telefon", mail: "E-pošta", social: "Omrežja", src: "Vir", see: "Glejte tudi", cnt: "vnosov" }
};
function __sptMain(lang, db) {
  const T = __SPT_TXT[lang] || __SPT_TXT.en, x = __atlEsc, items = (db && db.items) || [];
  const web = (u) => /^https?:\/\//.test(u || "");
  const lk = (u, t) => `<a href="${x(u)}" rel="noopener noreferrer" target="_blank">${x(t)}</a>`;
  const tr = (o) => o && (o[lang] || o.it);
  const card = (e) => {
    const dl = [], add = (k, v) => dl.push(`<dt>${x(k)}</dt><dd>${v}</dd>`);
    if (e.disciplines) add(T.disc, x(tr(e.disciplines)));
    if (e.hours) add(T.hours, x(tr(e.hours)));
    if (web(e.website)) add(T.site, lk(e.website, e.website.replace(/^https?:\/\/(www\.)?/, "").split("/")[0]));
    if (e.phone) add(T.tel, `<a href="tel:${x(String(e.phone).replace(/[^+\d]/g, ""))}">${x(e.phone)}</a>`);
    if (e.email && /^[^\s@<>"]+@[^\s@<>"]+$/.test(e.email)) add(T.mail, `<a href="mailto:${x(e.email)}">${x(e.email)}</a>`);
    const so = (e.social || []).filter((s) => web(s.url));
    if (so.length) add(T.social, so.map((s) => `<a href="${x(s.url)}" rel="noopener noreferrer" target="_blank" aria-label="${x(s.name + " " + e.name)}">${x(s.name)}</a>`).join(" · "));
    const rel = items.find((i) => e.related && i.id === e.related);
    if (rel) add(T.see, `<a href="#sp-${x(rel.id)}">${x(rel.name)}</a>`);
    if (web(e.sourceUrl)) add(T.src, lk(e.sourceUrl, new URL(e.sourceUrl).hostname.replace(/^www\./, "")));
    return `<li><article class="sc-card" id="sp-${x(e.id)}" aria-labelledby="sp-${x(e.id)}-h"><h3 id="sp-${x(e.id)}-h">${x(e.name)}</h3><p class="sc-where">${x(e.address || "Pordenone")}</p><p>${x(tr(e.what))}</p><dl>${dl.join("")}</dl></article></li>`;
  };
  const groups = ["asd", "palestre", "impianti"];
  const section = (g) => {
    const l = items.filter((e) => e.group === g);
    return `<section class="sc-sec" id="spg-${g}" aria-labelledby="spg-${g}-h"><div class="sc-w"><h2 id="spg-${g}-h">${x(T.g[g])}</h2><p class="sc-cnt">${l.length} ${x(T.cnt)}</p><ul class="sc-grid">${l.map(card).join("")}</ul></div></section>`;
  };
  const upd = db && db.updated ? String(db.updated).slice(0, 10) : "";
  return `<main id="main" class="flex-1 sc"><style>${__SCL_STYLE}.sc-card h3{font-size:1.25rem;margin:0 0 .35rem}.sc-card{scroll-margin-top:6rem}</style><header class="sc-hero"><div class="sc-w"><h1>${x(T.title)}</h1><p>${x(T.lead)}</p><nav class="sc-nav" aria-label="${x(T.nav)}"><ul>${groups.map((g) => `<li><a href="#spg-${g}">${x(T.g[g])}</a></li>`).join("")}</ul></nav></div></header>`
    + groups.map(section).join("")
    + `<div class="sc-w"><p class="sc-note">${x(T.note)}${upd ? ` ${x(T.upd)}: <time datetime="${x(upd)}">${x(upd)}</time>.` : ""}</p></div></main>`;
}
async function __sptPage(request, ui) {
  const u = new URL(request.url);
  const base = await __atlasResponse(new URL(u.origin + "/" + ui + "/radio"), request);
  if (!base) return null;
  const T = __SPT_TXT[ui], url = u.origin + "/" + ui + "/" + __SPT_SLUG, x = __atlEsc;
  const main = __sptMain(ui, __SPT_DATA);
  let h = await base.text();
  h = h.replace(/<main id="main"[\s\S]*?<\/main>/, () => main)
    .replace(/<title>[\s\S]*?<\/title>/, () => "<title>" + x(T.title) + " | Pordenone City Experience</title>")
    .replace(/<meta name="description" content="[^"]*"\/>/, () => '<meta name="description" content="' + x(T.desc) + '"/>')
    .replace(/<meta property="og:title" content="[^"]*"\/>/, () => '<meta property="og:title" content="' + x(T.title) + '"/>')
    .replace(/<meta property="og:description" content="[^"]*"\/>/, () => '<meta property="og:description" content="' + x(T.desc) + '"/>')
    .replace(/<meta property="og:url" content="[^"]*"\/>/, () => '<meta property="og:url" content="' + url + '"/>')
    .replace(/<link rel="canonical" href="[^"]*"\/>/, () => '<link rel="canonical" href="' + url + '"/>')
    .replace(/<link rel="alternate" hreflang="[^"]*" href="[^"]*"\/>/g, "")
    .replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/g, "")
    .replace(/(<a hreflang="[^>]*href="\/(?:it|en|de|sl)\/)radio"/g, "$1" + __SPT_SLUG + '"');
  const hd = new Headers(base.headers); hd.delete("content-length");
  hd.set("cache-control", "public, max-age=300, s-maxage=900");
  return new Response(request.method === "HEAD" ? null : h, { status: 200, headers: hd });
}
// ==== fine Sport e ASD ====
