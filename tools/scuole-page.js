// ==== Pagina "Scuole, circoli e locali" (MNC Software Development) ====
// Sorgente: tools/scuole-page.js; dati: data/scuole.json (tools/build_scuole.py). Incorporata nel Worker da tools/apply_patch_2026-12-15_scuole.py.
const __SCL_SLUG = "scuole-circoli";
const __SCL_TXT = {
  it: { l: "it-IT", title: "Scuole, circoli e locali", desc: "Scuole di teatro, musica, arte, fotografia, cinema e mosaico, club del libro, circoli culturali, bar, enoteche e pub a Pordenone e provincia.",
    lead: "Un elenco di scuole e corsi, club del libro e circoli culturali, bar, enoteche e pub a Pordenone e in provincia. Le schede riassumono pagine pubbliche lette dalla redazione: verifica sempre orari, iscrizioni e prezzi con la struttura.",
    nav: "Sezioni", g: { formazione: "Scuole e corsi", club: "Club del libro e circoli culturali", locali: "Bar, enoteche e pub" },
    note: "Elenco non esaustivo, in aggiornamento. Mancano ancora molte realtà della provincia: se ne conosci una, segnalacela.", upd: "Ultimo aggiornamento", site: "Sito", tel: "Telefono", mail: "Email", src: "Fonte", cnt: "schede" },
  en: { l: "en-GB", title: "Schools, clubs and venues", desc: "Theatre, music, art, photography, film and mosaic schools, book clubs, cultural circles, cafés, wine bars and pubs in Pordenone and its province.",
    lead: "A directory of schools and courses, book clubs and cultural circles, cafés, wine bars and pubs in Pordenone and its province. Each entry summarises public pages read by the editors: always check hours, enrolment and prices with the venue.",
    nav: "Sections", g: { formazione: "Schools and courses", club: "Book clubs and cultural circles", locali: "Cafés, wine bars and pubs" },
    note: "Not an exhaustive list, and still growing. Many places in the province are missing: if you know one, let us know.", upd: "Last updated", site: "Website", tel: "Phone", mail: "Email", src: "Source", cnt: "entries" },
  de: { l: "de-DE", title: "Schulen, Klubs und Lokale", desc: "Schulen für Theater, Musik, Kunst, Fotografie, Film und Mosaik, Buchclubs, Kulturvereine, Cafés, Weinbars und Pubs in Pordenone und Umgebung.",
    lead: "Ein Verzeichnis von Schulen und Kursen, Buchclubs und Kulturvereinen, Cafés, Weinbars und Pubs in Pordenone und der Provinz. Die Einträge fassen öffentliche Seiten zusammen, die die Redaktion gelesen hat: Öffnungszeiten, Anmeldung und Preise bitte immer direkt erfragen.",
    nav: "Bereiche", g: { formazione: "Schulen und Kurse", club: "Buchclubs und Kulturvereine", locali: "Cafés, Weinbars und Pubs" },
    note: "Keine vollständige Liste, wird laufend erweitert. Viele Orte der Provinz fehlen noch: Kennen Sie einen, sagen Sie es uns.", upd: "Zuletzt aktualisiert", site: "Website", tel: "Telefon", mail: "E-Mail", src: "Quelle", cnt: "Einträge" },
  sl: { l: "sl-SI", title: "Šole, klubi in lokali", desc: "Šole gledališča, glasbe, umetnosti, fotografije, filma in mozaika, bralni klubi, kulturna društva, kavarne, vinoteke in pubi v Pordenonu in pokrajini.",
    lead: "Seznam šol in tečajev, bralnih klubov in kulturnih društev, kavarn, vinotek in pubov v Pordenonu in pokrajini. Vnosi povzemajo javne strani, ki jih je prebrala uredništvo: urnik, vpis in cene vedno preverite pri ustanovi.",
    nav: "Razdelki", g: { formazione: "Šole in tečaji", club: "Bralni klubi in kulturna društva", locali: "Kavarne, vinoteke in pubi" },
    note: "Seznam ni popoln in se dopolnjuje. Manjka še veliko ustanov iz pokrajine: če kakšno poznate, nam jo sporočite.", upd: "Zadnja posodobitev", site: "Spletna stran", tel: "Telefon", mail: "E-pošta", src: "Vir", cnt: "vnosov" }
};
const __SCL_STYLE = `
.sc{background:#13294b;color:#f4f1ea}.sc a{color:#e3b45f;text-decoration:underline;text-underline-offset:3px}.sc a:focus-visible{outline:3px solid #e3b45f;outline-offset:3px}
.sc h1,.sc h2,.sc h3,.sc h4{font-family:var(--font-display,Georgia,serif);font-weight:400;line-height:1.1;margin:0}.sc p{line-height:1.6;margin:0}
.sc-w{width:min(100% - 2.5rem,76rem);margin-inline:auto}
.sc-hero{padding:clamp(3rem,8vw,6rem) 0 2rem}.sc-hero h1{font-size:clamp(2.4rem,7vw,5rem);max-width:16ch}.sc-hero p{max-width:44rem;margin-top:1.1rem;font-size:1.1rem}
.sc-nav ul{list-style:none;margin:1.5rem 0 0;padding:0;display:flex;flex-wrap:wrap;gap:.75rem}.sc-nav a{display:inline-block;min-height:2.75rem;padding:.6rem 1.1rem;border:1px solid #e3b45f;border-radius:99px;text-decoration:none;color:#f4f1ea}
.sc-sec{padding:clamp(2.2rem,5vw,4rem) 0;border-top:1px solid rgba(227,180,95,.25)}.sc-sec>.sc-w>h2{font-size:clamp(1.8rem,4vw,2.8rem);margin-bottom:.4rem}.sc-cnt{color:#b9c1cc;font-size:.9rem;margin-bottom:1.5rem!important}
.sc-sec h3.sc-cat{font-size:1.3rem;color:#e3b45f;margin:2rem 0 1rem}
.sc-grid{list-style:none;margin:0;padding:0;display:grid;gap:1.1rem;grid-template-columns:repeat(auto-fill,minmax(min(100%,19rem),1fr))}
.sc-card{height:100%;box-sizing:border-box;padding:1.2rem;border:1px solid rgba(227,180,95,.35);border-radius:2px 1.6rem 2px 2px;background:#10202e}
.sc-card h4{font-size:1.25rem;margin:0 0 .35rem}.sc-where{color:#b9c1cc;font-size:.9rem;margin-bottom:.6rem!important}
.sc-card dl{margin:.8rem 0 0;display:grid;grid-template-columns:auto 1fr;gap:.25rem .9rem;font-size:.92rem}.sc-card dt{color:#b9c1cc}.sc-card dd{margin:0;overflow-wrap:anywhere}
.sc-note{padding:1.5rem 0 2.5rem;color:#b9c1cc;font-size:.95rem}.sc-sign{display:flex;align-items:center;gap:1rem;padding:2rem 0;font-size:.7rem;letter-spacing:.22em;text-transform:uppercase;color:#e3b45f}.sc-sign::before,.sc-sign::after{content:"";flex:1;height:1px;background:currentColor;opacity:.5}
`;
function __sclMain(lang, db) {
  const T = __SCL_TXT[lang] || __SCL_TXT.en, x = __atlEsc, items = (db && db.items) || [];
  const web = (u) => /^https?:\/\//.test(u || "");
  const lk = (u, t) => `<a href="${x(u)}" rel="noopener noreferrer" target="_blank">${x(t)}</a>`;
  const card = (e) => {
    const dl = [];
    if (web(e.website)) dl.push(`<dt>${x(T.site)}</dt><dd>${lk(e.website, e.website.replace(/^https?:\/\/(www\.)?/, "").replace(/\/$/, ""))}</dd>`);
    if (e.phone) dl.push(`<dt>${x(T.tel)}</dt><dd><a href="tel:${x(String(e.phone).replace(/[^+\d]/g, ""))}">${x(e.phone)}</a></dd>`);
    if (e.email && /^[^\s@<>"]+@[^\s@<>"]+$/.test(e.email)) dl.push(`<dt>${x(T.mail)}</dt><dd><a href="mailto:${x(e.email)}">${x(e.email)}</a></dd>`);
    if (web(e.sourceUrl)) dl.push(`<dt>${x(T.src)}</dt><dd>${lk(e.sourceUrl, new URL(e.sourceUrl).hostname.replace(/^www\./, ""))}</dd>`);
    return `<li><article class="sc-card" aria-labelledby="sc-${x(e.id)}"><h4 id="sc-${x(e.id)}">${x(e.name)}</h4><p class="sc-where">${x(e.municipality)}${e.address ? " · " + x(e.address) : ""}</p><p>${x(e.what[lang] || e.what.it)}</p><dl>${dl.join("")}</dl></article></li>`;
  };
  const section = (g) => {
    const list = items.filter((e) => e.group === g);
    const cats = [...new Set(list.map((e) => e.catKey))];
    const body = cats.map((c) => { const l = list.filter((e) => e.catKey === c); return `<h3 class="sc-cat">${x(l[0].cat[lang] || l[0].cat.it)}</h3><ul class="sc-grid">${l.map(card).join("")}</ul>`; }).join("");
    return `<section class="sc-sec" id="sc-${g}" aria-labelledby="sc-${g}-h"><div class="sc-w"><h2 id="sc-${g}-h">${x(T.g[g])}</h2><p class="sc-cnt">${list.length} ${x(T.cnt)}</p>${body}</div></section>`;
  };
  const groups = ["formazione", "club", "locali"];
  const upd = db && db.updated ? String(db.updated).slice(0, 10) : "";
  return `<main id="main" class="flex-1 sc"><style>${__SCL_STYLE}</style><header class="sc-hero"><div class="sc-w"><h1>${x(T.title)}</h1><p>${x(T.lead)}</p><nav class="sc-nav" aria-label="${x(T.nav)}"><ul>${groups.map((g) => `<li><a href="#sc-${g}">${x(T.g[g])}</a></li>`).join("")}</ul></nav></div></header>`
    + groups.map(section).join("")
    + `<div class="sc-w"><p class="sc-note">${x(T.note)}${upd ? ` ${x(T.upd)}: <time datetime="${x(upd)}">${x(upd)}</time>.` : ""}</p></div><div class="sc-w sc-sign">Realised by MNC Software Development</div></main>`;
}
async function __sclPage(request, ui) {
  const u = new URL(request.url);
  const base = await __atlasResponse(new URL(u.origin + "/" + ui + "/radio"), request);
  if (!base) return null;
  const T = __SCL_TXT[ui], url = u.origin + "/" + ui + "/" + __SCL_SLUG, x = __atlEsc;
  const main = __sclMain(ui, __SCL_DATA);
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
    .replace(/(<a hreflang="[^>]*href="\/(?:it|en|de|sl)\/)radio"/g, "$1" + __SCL_SLUG + '"');
  const hd = new Headers(base.headers); hd.delete("content-length");
  hd.set("cache-control", "public, max-age=300, s-maxage=900");
  return new Response(request.method === "HEAD" ? null : h, { status: 200, headers: hd });
}
// ==== fine Scuole, circoli e locali ====
