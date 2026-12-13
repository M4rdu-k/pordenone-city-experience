// ==== Pagina "Download": foto 9:16 per cellulare (MNC Software Development) ====
// Sorgente: tools/download-page.js; immagini da assets/site/download (tools/make_download_images.py).
const __DL_SLUG = "download";
const __DL_PHOTOS = [
  // [file, it, en, de, sl]
  ["piazzetta-colore", "Piazzetta di Contrada Maggiore", "Little square in Contrada Maggiore", "Kleiner Platz an der Contrada Maggiore", "Trg v Contradi Maggiore"],
  ["piazzetta-bn", "La casa rossa, in bianco e nero", "The red house, black and white", "Das rote Haus in Schwarzweiß", "Rdeča hiša v črno-beli"],
  ["portici-affrescati", "Portici e facciate affrescate", "Arcades and frescoed façades", "Lauben und bemalte Fassaden", "Arkade in poslikane fasade"],
  ["palazzo-comunale-colore", "Verso il Palazzo Comunale", "Towards the Town Hall", "Blick zum Rathaus", "Proti mestni hiši"],
  ["palazzo-comunale-bn", "Palazzo Comunale in bianco e nero", "Town Hall, black and white", "Rathaus in Schwarzweiß", "Mestna hiša v črno-beli"],
  ["campanile-municipio", "Le torri del Palazzo Comunale", "The Town Hall turrets", "Die Türme des Rathauses", "Stolpiči mestne hiše"],
  ["concattedrale-san-marco", "Concattedrale di San Marco", "St Mark’s Co-cathedral", "Konkathedrale San Marco", "Konkatedrala sv. Marka"],
  ["campanile-san-marco", "Campanile di San Marco", "St Mark’s bell tower", "Campanile von San Marco", "Zvonik sv. Marka"],
  ["duomo-campanile", "Duomo e campanile: manifesto", "Cathedral and bell tower poster", "Plakat mit Dom und Campanile", "Plakat s stolnico in zvonikom"],
  ["contrada-maggiore", "Contrada Maggiore: manifesto", "Contrada Maggiore poster", "Plakat Contrada Maggiore", "Plakat Contrada Maggiore"],
  ["fontana-leoni", "La fontana dei leoni", "The lion fountain", "Der Löwenbrunnen", "Levji vodnjak"],
  ["auto-epoca-miro", "Auto d’epoca e la mostra di Miró", "Classic car and the Miró exhibition", "Oldtimer und Miró-Ausstellung", "Starodobnik in Mirójeva razstava"],
  ["stemma-affrescato", "Lo stemma della città affrescato", "The city’s frescoed coat of arms", "Das gemalte Stadtwappen", "Poslikani mestni grb"],
  ["stemma-dettaglio", "Stemma, il dettaglio", "Coat of arms, detail", "Stadtwappen, Detail", "Grb, podrobnost"],
  ["casa-rossa-busetto", "La casa della Porta Trevigiana", "The house of the Trevigiana Gate", "Das Haus am Trevisaner Tor", "Hiša pri Trevisanskih vratih"],
  ["targa-porta-trevigiana", "La targa per Ettore Busetto", "The plaque to Ettore Busetto", "Gedenktafel für Ettore Busetto", "Plošča Ettoreju Busettu"],
  ["palazzo-1911", "Il palazzo del 1911", "The 1911 building", "Das Haus von 1911", "Palača iz leta 1911"],
  ["selciato", "Il selciato in porfido", "Porphyry cobblestones", "Porphyrpflaster", "Tlak iz porfirja"],
  ["cantieri", "Gru e cantieri", "Cranes and building sites", "Kräne und Baustellen", "Žerjavi in gradbišča"]
];
const __DL_TXT = {
  it: { title: "Foto da scaricare", desc: "Le foto di Pordenone in formato 9:16 per il cellulare, da scaricare gratis. Grafica di MNC, curatore del sito.", lead: "Pordenone sullo schermo del tuo telefono: immagini in formato 9:16 realizzate da MNC, curatore del sito.", hint: "Tocca «Scarica». Su iPhone, per salvare in Foto: apri l’immagine, tienila premuta e scegli «Salva in Foto».", get: "Scarica", open: "Apri l’immagine", lic: "Per uso personale." },
  en: { title: "Photos to download", desc: "Photos of Pordenone in 9:16 format for your phone, free to download. Design by MNC, curator of the site.", lead: "Pordenone on your phone screen: 9:16 images made by MNC, curator of the site.", hint: "Tap “Download”. On iPhone, to save to Photos: open the image, press and hold it and choose “Save to Photos”.", get: "Download", open: "Open the image", lic: "For personal use." },
  de: { title: "Fotos zum Herunterladen", desc: "Fotos von Pordenone im Format 9:16 für das Handy, kostenlos zum Herunterladen. Gestaltung: MNC, Kurator der Website.", lead: "Pordenone auf dem Handybildschirm: Bilder im Format 9:16, gestaltet von MNC, Kurator der Website.", hint: "Tippen Sie auf „Herunterladen“. Auf dem iPhone: Bild öffnen, gedrückt halten und „Zu Fotos hinzufügen“ wählen.", get: "Herunterladen", open: "Bild öffnen", lic: "Zur persönlichen Nutzung." },
  sl: { title: "Fotografije za prenos", desc: "Fotografije Pordenona v formatu 9:16 za telefon, za brezplačen prenos. Oblikovanje: MNC, skrbnik spletne strani.", lead: "Pordenone na zaslonu vašega telefona: slike v formatu 9:16, ki jih je pripravil MNC, skrbnik spletne strani.", hint: "Tapnite »Prenesi«. Na iPhonu za shranjevanje med fotografije: odprite sliko, jo pridržite in izberite »Shrani med fotografije«.", get: "Prenesi", open: "Odpri sliko", lic: "Za osebno uporabo." }
};
const __DL_STYLE = `
.dl{background:#0c1621;color:#f4f1ea}.dl a:focus-visible{outline:3px solid #e3b45f;outline-offset:3px}
.dl-w{width:min(100% - 2rem,76rem);margin-inline:auto;padding:clamp(2.5rem,7vw,5rem) 0}
.dl h1,.dl h2{font-family:var(--font-display,Georgia,serif);font-weight:400;line-height:1.1;margin:0}.dl h1{font-size:clamp(2.4rem,7vw,4.5rem)}.dl h2{font-size:1.05rem}
.dl p{line-height:1.6;margin:1rem 0 0;max-width:40rem}.dl-hint{color:#d7dbe2;font-size:.95rem}
.dl-grid{list-style:none;margin:2.5rem 0 0;padding:0;display:grid;gap:1.25rem;grid-template-columns:repeat(auto-fill,minmax(min(100%,10rem),1fr))}
.dl-grid li{display:flex;flex-direction:column;gap:.6rem}.dl-grid h2{flex:1}
.dl-grid img{display:block;width:100%;height:auto;aspect-ratio:9/16;border:1px solid rgba(227,180,95,.4)}
.dl-get{display:flex;align-items:center;justify-content:center;min-height:2.75rem;border:1px solid #e3b45f;border-radius:99px;color:#f4f1ea;text-decoration:none}.dl-get:hover{background:#e3b45f;color:#0c1621}
`;
function __dlMain(lang) {
  const T = __DL_TXT[lang] || __DL_TXT.en, i = Math.max(1, ["it", "en", "de", "sl"].indexOf(lang) + 1 || 2), x = __atlEsc;
  const items = __DL_PHOTOS.map((p) => {
    const src = "/download/" + p[0] + ".jpg", name = x(p[i]);
    return `<li><a href="${src}" aria-label="${x(T.open)}: ${name}"><img src="/download/${p[0]}.thumb.jpg" alt="${name}" width="360" height="640" loading="lazy" decoding="async"></a><h2>${name}</h2><a class="dl-get" href="${src}" download="pordenone-${p[0]}.jpg" aria-label="${x(T.get)}: ${name}">${x(T.get)}</a></li>`;
  }).join("");
  return `<main id="main" class="flex-1 dl"><style>${__DL_STYLE}</style><div class="dl-w"><h1>${x(T.title)}</h1><p>${x(T.lead)}</p><p class="dl-hint">${x(T.hint)} ${x(T.lic)}</p><ul class="dl-grid">${items}</ul></div></main>`;
}
function __dlImage(pathname) {
  const m = /^\/download\/([a-z0-9-]+(?:\.thumb)?)\.jpg$/.exec(pathname);
  if (!m || !Object.hasOwn(__DL_IMG, m[1])) return null;
  return new Response(__litB64(__DL_IMG[m[1]]), { headers: { "content-type": "image/jpeg", "cache-control": "public, max-age=86400", "x-content-type-options": "nosniff" } });
}
async function __downloadPage(request, ui) {
  const u = new URL(request.url);
  const base = await __atlasResponse(new URL(u.origin + "/" + ui + "/radio"), request);
  if (!base) return null;
  const T = __DL_TXT[ui], url = u.origin + "/" + ui + "/" + __DL_SLUG, x = __atlEsc;
  let h = await base.text();
  h = h.replace(/<main id="main"[\s\S]*?<\/main>/, () => __dlMain(ui))
    .replace(/<title>[\s\S]*?<\/title>/, () => "<title>" + x(T.title) + " | Pordenone City Experience</title>")
    .replace(/<meta name="description" content="[^"]*"\/>/, () => '<meta name="description" content="' + x(T.desc) + '"/>')
    .replace(/<meta property="og:title" content="[^"]*"\/>/, () => '<meta property="og:title" content="' + x(T.title) + '"/>')
    .replace(/<meta property="og:description" content="[^"]*"\/>/, () => '<meta property="og:description" content="' + x(T.desc) + '"/>')
    .replace(/<meta property="og:url" content="[^"]*"\/>/, () => '<meta property="og:url" content="' + url + '"/>')
    .replace(/<link rel="canonical" href="[^"]*"\/>/, () => '<link rel="canonical" href="' + url + '"/>')
    .replace(/<link rel="alternate" hreflang="[^"]*" href="[^"]*"\/>/g, "")
    .replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/g, "")
    .replace(/(<a hreflang="[^>]*href="\/(?:it|en|de|sl)\/)radio"/g, "$1" + __DL_SLUG + '"');
  const hd = new Headers(base.headers); hd.delete("content-length");
  hd.set("cache-control", "public, max-age=300, s-maxage=900");
  return new Response(request.method === "HEAD" ? null : h, { status: 200, headers: hd });
}
// ==== fine Download ====
