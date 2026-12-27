// ==== Pagina "Media locali" (MNC Software Development) ====
// Sorgente: tools/media-page.js (incorporato nel Worker da tools/apply_patch_2026-12-09c_media.py; aggiornamenti: tools/apply_patch_2026-12-23a_telefriuli.py).
const __ML_SLUG = "media-locali";
// [chiave logo in /letterati/, nome, url sezione Pordenone]
const __ML_PAPERS = [
  ["news-pordenone-today", "PordenoneToday", "https://www.pordenonetoday.it/"],
  ["news-pordenone-oggi", "PordenoneOggi", "https://www.pordenoneoggi.it/"],
  ["news-il-gazzettino", "Il Gazzettino", "https://www.ilgazzettino.it/nordest/pordenone/"],
  ["news-messaggero-veneto", "Messaggero Veneto", "https://www.messaggeroveneto.it/pordenone/"],
  ["news-diario-fvg", "Diario FVG", "https://www.diariofvg.it/pordenone/"]
];
// Profili ufficiali di Il13: [chiave, nome, url]. Si mostrano solo quelli con indirizzo verificato.
const __ML_SOCIAL = [];
const __ML_SRC_LCN = "https://www.mimit.gov.it/images/stories/documenti/AT06_-_FRIULI_VENEZIA_GIULIA_-_AGGIORNAMENTO_NUMERAZIONI_LCN_2.pdf";
const __ML_SRC_TG = "http://www.udine20.it/il13tv-news-21-agosto-2018/";
const __ML_TXT = {
  it: { l: "it-IT", title: "Media locali", desc: "Testate editoriali, radio e televisione che raccontano Pordenone: dove leggere, ascoltare e guardare le notizie del territorio.", lead: "Giornali, radio e televisione che raccontano Pordenone: dove leggere, ascoltare e guardare le notizie della città.", listen: "Ascolta", stop: "Ferma", nav: "Sezioni di questa pagina", ext: "si apre in una nuova scheda",
    pt: "Testate editoriali locali", pl: "Le testate con una sezione dedicata a Pordenone. L’elenco non è esaustivo.", go: "Sezione Pordenone",
    pd: ["Notizie, cronaca ed eventi di Pordenone e dintorni, online.", "Giornale online con le notizie del Pordenonese.", "Quotidiano del Nord Est: la sezione dedicata a Pordenone.", "Quotidiano del Friuli, fondato a Udine nel 1946, con l’edizione di Pordenone.", "Giornale online del Friuli Venezia Giulia: la sezione dedicata a Pordenone."],
    rt: "Radio locali", rd: "Le emittenti radio di Pordenone sono nella pagina Radio.", rg: "Vai alla pagina Radio",
    tt: "TV locale", tn: "Il13", tl: "Il13 è la televisione locale di Pordenone, in onda dal 2018 con telegiornale, interviste e approfondimenti su attualità, economia e territorio del Friuli Venezia Giulia.",
    ch: "Canale", chd: "sul telecomando in Friuli Venezia Giulia (non più il 13)", ed: "Editore", edd: "Il Tredici S.r.l.", ad: "Sede", add: "Via della Motta 13, 33170 Pordenone", tel: "Telefono",
    dm: "Direttore e volto del telegiornale: Gigi Di Meo", dml: "Scheda di Gigi Di Meo in «Volti e storie di Pordenone»", soc: "Profili ufficiali di Il13", src: "Fonti", srcLcn: "Ministero delle Imprese: numerazione LCN in Friuli Venezia Giulia", srcTg: "Il13, il telegiornale di Pordenone (archivio, 2018)",
    checked: "Dati letti il 9 dicembre 2026: verificali prima di contare su un canale o un recapito." },
  en: { l: "en-GB", title: "Local media", desc: "Local newspapers, radio and television covering Pordenone: where to read, listen to and watch the news of the area.", lead: "Newspapers, radio and television that cover Pordenone: where to read, listen to and watch the city’s news.", listen: "Listen", stop: "Stop", nav: "Sections on this page", ext: "opens in a new tab",
    pt: "Local newspapers", pl: "Titles with a section dedicated to Pordenone. The list is not exhaustive.", go: "Pordenone section",
    pd: ["News, crime reports and events from Pordenone and around, online.", "Online paper with news from the Pordenone area.", "North-East daily: its section dedicated to Pordenone.", "Daily of Friuli, founded in Udine in 1946, with a Pordenone edition.", "Online paper of Friuli Venezia Giulia: its section dedicated to Pordenone."],
    rt: "Local radio", rd: "Pordenone’s radio stations are on the Radio page.", rg: "Go to the Radio page",
    tt: "Local TV", tn: "Il13", tl: "Il13 is Pordenone’s local television channel, on air since 2018 with a news bulletin, interviews and in-depth reports on current affairs, the economy and the territory of Friuli Venezia Giulia.",
    ch: "Channel", chd: "on the remote in Friuli Venezia Giulia (no longer 13)", ed: "Publisher", edd: "Il Tredici S.r.l.", ad: "Office", add: "Via della Motta 13, 33170 Pordenone", tel: "Phone",
    dm: "Director and face of the news: Gigi Di Meo", dml: "Gigi Di Meo’s profile in “Faces and stories of Pordenone”", soc: "Il13 official profiles", src: "Sources", srcLcn: "Ministry of Enterprises: LCN numbering in Friuli Venezia Giulia", srcTg: "Il13, Pordenone’s news bulletin (archive, 2018)",
    checked: "Data read on 9 December 2026: please check before relying on a channel number or a contact." },
  de: { l: "de-DE", title: "Lokale Medien", desc: "Lokalzeitungen, Radio und Fernsehen, die über Pordenone berichten: wo man die Nachrichten der Stadt lesen, hören und sehen kann.", lead: "Zeitungen, Radio und Fernsehen, die über Pordenone berichten: wo man die Nachrichten der Stadt lesen, hören und sehen kann.", listen: "Anhören", stop: "Stoppen", nav: "Abschnitte dieser Seite", ext: "öffnet in neuem Tab",
    pt: "Lokale Zeitungen", pl: "Titel mit einem eigenen Bereich für Pordenone. Die Liste ist nicht vollständig.", go: "Bereich Pordenone",
    pd: ["Nachrichten, Lokales und Veranstaltungen aus Pordenone und Umgebung, online.", "Online-Zeitung mit Nachrichten aus dem Raum Pordenone.", "Tageszeitung des Nordostens: ihr Bereich für Pordenone.", "Tageszeitung Friauls, 1946 in Udine gegründet, mit Ausgabe Pordenone.", "Online-Zeitung aus Friaul-Julisch Venetien: ihr Bereich für Pordenone."],
    rt: "Lokale Radiosender", rd: "Die Radiosender von Pordenone finden Sie auf der Seite Radio.", rg: "Zur Seite Radio",
    tt: "Lokales Fernsehen", tn: "Il13", tl: "Il13 ist der lokale Fernsehsender von Pordenone, seit 2018 auf Sendung mit Nachrichten, Interviews und Hintergrundberichten zu Zeitgeschehen, Wirtschaft und Region Friaul-Julisch Venetien.",
    ch: "Kanal", chd: "auf der Fernbedienung in Friaul-Julisch Venetien (nicht mehr die 13)", ed: "Herausgeber", edd: "Il Tredici S.r.l.", ad: "Sitz", add: "Via della Motta 13, 33170 Pordenone", tel: "Telefon",
    dm: "Direktor und Gesicht der Nachrichten: Gigi Di Meo", dml: "Porträt von Gigi Di Meo in „Gesichter und Geschichten aus Pordenone“", soc: "Offizielle Profile von Il13", src: "Quellen", srcLcn: "Unternehmensministerium: LCN-Nummerierung in Friaul-Julisch Venetien", srcTg: "Il13, die Nachrichten aus Pordenone (Archiv, 2018)",
    checked: "Daten am 9. Dezember 2026 gelesen: bitte vor Verwendung von Kanalnummer oder Kontakt prüfen." },
  sl: { l: "sl-SI", title: "Lokalni mediji", desc: "Lokalni časopisi, radio in televizija, ki poročajo o Pordenonu: kje brati, poslušati in gledati novice s tega območja.", lead: "Časopisi, radio in televizija, ki poročajo o Pordenonu: kje brati, poslušati in gledati novice iz mesta.", listen: "Poslušaj", stop: "Ustavi", nav: "Razdelki na tej strani", ext: "odpre se v novem zavihku",
    pt: "Lokalni časopisi", pl: "Naslovi z razdelkom o Pordenonu. Seznam ni popoln.", go: "Razdelek Pordenone",
    pd: ["Novice, črna kronika in dogodki iz Pordenona in okolice, na spletu.", "Spletni časopis z novicami iz pordenonskega območja.", "Dnevnik severovzhoda: razdelek o Pordenonu.", "Furlanski dnevnik, ustanovljen v Vidmu leta 1946, s pordenonsko izdajo.", "Spletni časopis Furlanije - Julijske krajine: razdelek o Pordenonu."],
    rt: "Lokalni radio", rd: "Radijske postaje Pordenona so na strani Radio.", rg: "Na stran Radio",
    tt: "Lokalna televizija", tn: "Il13", tl: "Il13 je lokalna televizija Pordenona, v eteru od leta 2018 z dnevnikom, intervjuji in poglobljenimi prispevki o aktualnem dogajanju, gospodarstvu in območju Furlanije - Julijske krajine.",
    ch: "Kanal", chd: "na daljincu v Furlaniji - Julijski krajini (ne več 13)", ed: "Izdajatelj", edd: "Il Tredici S.r.l.", ad: "Sedež", add: "Via della Motta 13, 33170 Pordenone", tel: "Telefon",
    dm: "Direktor in obraz dnevnika: Gigi Di Meo", dml: "Predstavitev Gigija Di Mea v »Obrazi in zgodbe Pordenona«", soc: "Uradni profili Il13", src: "Viri", srcLcn: "Ministrstvo za podjetja: številčenje LCN v Furlaniji - Julijski krajini", srcTg: "Il13, pordenonski dnevnik (arhiv, 2018)",
    checked: "Podatki prebrani 9. decembra 2026: pred uporabo številke kanala ali stika jih preverite." }
};
// Telefriuli: contatti e profili letti il 23 dicembre 2026 da telefriuli.it (contatti e home) e dal canale YouTube ufficiale.
const __ML_TF = {
  social: [["Facebook", "https://www.facebook.com/Telefriuli"], ["Instagram", "https://www.instagram.com/telefriuli"], ["YouTube", "https://www.youtube.com/@telefriuli11"], ["X", "https://x.com/Telefriuli1"], ["Telegram", "https://t.me/telefriuli_it"]],
  it: { t: "Telefriuli è una televisione privata del Friuli Venezia Giulia, in onda dal 1978, con una sede a Pordenone. Trasmette il Telegiornale FVG, notizie in friulano, sport e approfondimenti sul territorio.", chd: "sul telecomando in Friuli Venezia Giulia", sky: "Sky Q", site: "Sito", live: "Diretta", liveT: "Guarda Telefriuli in streaming", pn: "Sede di Pordenone", hq: "Sede legale", mail: "Email", wa: "WhatsApp", soc: "Profili ufficiali di Telefriuli", src: "Telefriuli: contatti", yt: "Telefriuli: canale YouTube ufficiale", checked: "Dati letti il 23 dicembre 2026: verificali prima di contare su un canale o un recapito." },
  en: { t: "Telefriuli is a private television channel of Friuli Venezia Giulia, on air since 1978, with an office in Pordenone. It broadcasts the Telegiornale FVG news, bulletins in Friulian, sport and in-depth reports on the area.", chd: "on the remote in Friuli Venezia Giulia", sky: "Sky Q", site: "Website", live: "Live", liveT: "Watch Telefriuli online", pn: "Pordenone office", hq: "Registered office", mail: "Email", wa: "WhatsApp", soc: "Telefriuli official profiles", src: "Telefriuli: contacts", yt: "Telefriuli: official YouTube channel", checked: "Data read on 23 December 2026: please check before relying on a channel number or a contact." },
  de: { t: "Telefriuli ist ein privater Fernsehsender aus Friaul-Julisch Venetien, seit 1978 auf Sendung und mit einem Büro in Pordenone. Er zeigt die Nachrichten Telegiornale FVG, Meldungen auf Furlanisch, Sport und Hintergrundberichte aus der Region.", chd: "auf der Fernbedienung in Friaul-Julisch Venetien", sky: "Sky Q", site: "Website", live: "Livestream", liveT: "Telefriuli online ansehen", pn: "Büro Pordenone", hq: "Firmensitz", mail: "E-Mail", wa: "WhatsApp", soc: "Offizielle Profile von Telefriuli", src: "Telefriuli: Kontakt", yt: "Telefriuli: offizieller YouTube-Kanal", checked: "Daten am 23. Dezember 2026 gelesen: bitte vor Verwendung von Kanalnummer oder Kontakt prüfen." },
  sl: { t: "Telefriuli je zasebna televizija Furlanije - Julijske krajine, v etru od leta 1978, s pisarno v Pordenonu. Predvaja dnevnik Telegiornale FVG, novice v furlanščini, šport in poglobljene prispevke o območju.", chd: "na daljincu v Furlaniji - Julijski krajini", sky: "Sky Q", site: "Spletna stran", live: "V živo", liveT: "Glejte Telefriuli na spletu", pn: "Pisarna v Pordenonu", hq: "Sedež podjetja", mail: "E-pošta", wa: "WhatsApp", soc: "Uradni profili Telefriuli", src: "Telefriuli: stiki", yt: "Telefriuli: uradni kanal YouTube", checked: "Podatki prebrani 23. decembra 2026: pred uporabo številke kanala ali stika jih preverite." }
};
// TV12, Telequattro (siti ufficiali letti il 27 dicembre 2026) e TrueStory (pagina del Comune).
const __ML_TS = "https://www.comune.pordenone.it/it/amministrazione/attivita-e-progetti/truestory";
const __ML_TV2 = [["tv12", "TV12", 12, "https://tv12.medianordest.it/"], ["telequattro", "Telequattro", 10, "https://telequattro.medianordest.it/"]];
const __ML_MORE = {
  it: { h: "Altre TV in Friuli Venezia Giulia", d: ["Emittente del network Medianordest, sul digitale terrestre in Friuli Venezia Giulia.", "Televisione regionale con sede a Trieste, in onda dal 1977."], site: "Sito ufficiale", ts: "TrueStory, la web radio dei giovani di Pordenone.", tsGo: "TrueStory sul sito del Comune", ck: "Canali letti il 27 dicembre 2026 dai siti delle emittenti." },
  en: { h: "More TV in Friuli Venezia Giulia", d: ["Channel of the Medianordest network, on digital terrestrial television in Friuli Venezia Giulia.", "Regional television based in Trieste, on air since 1977."], site: "Official website", ts: "TrueStory, the web radio run by young people in Pordenone.", tsGo: "TrueStory on the City Council website", ck: "Channel numbers read on 27 December 2026 from the broadcasters’ websites." },
  de: { h: "Weitere Sender in Friaul-Julisch Venetien", d: ["Sender des Netzwerks Medianordest, über Digitalantenne in Friaul-Julisch Venetien.", "Regionalfernsehen mit Sitz in Triest, seit 1977 auf Sendung."], site: "Offizielle Website", ts: "TrueStory, das Webradio der Jugendlichen von Pordenone.", tsGo: "TrueStory auf der Website der Stadt", ck: "Kanalnummern am 27. Dezember 2026 von den Websites der Sender gelesen." },
  sl: { h: "Druge televizije v Furlaniji - Julijski krajini", d: ["Postaja mreže Medianordest, na prizemni digitalni televiziji v Furlaniji - Julijski krajini.", "Deželna televizija s sedežem v Trstu, v eteru od leta 1977."], site: "Uradna spletna stran", ts: "TrueStory, spletni radio mladih iz Pordenona.", tsGo: "TrueStory na spletni strani občine", ck: "Številke kanalov prebrane 27. decembra 2026 s spletnih strani postaj." }
};
const __ML_STYLE = `
.ml{background:#0f213d;color:#f4f1ea}.ml a{color:#e3b45f;text-decoration:underline;text-underline-offset:3px}.ml a:focus-visible,.ml button:focus-visible{outline:3px solid #e3b45f;outline-offset:3px}
.ml h1,.ml h2,.ml h3{font-family:var(--font-display,Georgia,serif);font-weight:400;line-height:1.08;margin:0}.ml p{line-height:1.65;margin:0}
.ml-w{width:min(100% - 2.5rem,76rem);margin-inline:auto}
.ml-hero{padding:clamp(3rem,9vw,7rem) 0 clamp(2.25rem,5vw,4rem)}
.ml-hero h1{font-size:clamp(2.6rem,8vw,6rem);max-width:11ch}.ml-hero p{max-width:38rem;margin-top:1.2rem;font-size:1.15rem}
.ml-nav{display:flex;flex-wrap:wrap;gap:.75rem;list-style:none;margin:2rem 0 0;padding:0}.ml-nav a{display:inline-flex;align-items:center;min-height:2.75rem;padding:0 1.1rem;border:1px solid #e3b45f;border-radius:2px;text-decoration:none;color:#f4f1ea}.ml-nav a:hover{background:#e3b45f;color:#0f213d}
.ml-sec{padding:clamp(2.75rem,6vw,5rem) 0;border-top:1px solid rgba(227,180,95,.25);scroll-margin-top:5rem}.ml-sec h2{font-size:clamp(2rem,4.5vw,3rem);margin-bottom:1rem}.ml-sub{max-width:44rem;color:#d7dbe2}
.ml-grid{list-style:none;margin:2rem 0 0;padding:0;display:grid;gap:1.25rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,16.5rem),1fr))}
.ml-card{display:flex;flex-direction:column;height:100%;background:#13294b;border:1px solid rgba(227,180,95,.3);border-radius:2px;overflow:hidden}
.ml-logo{background:#fff;aspect-ratio:2/1}.ml-logo img{display:block;width:100%;height:100%;object-fit:contain}
.ml-body{display:flex;flex-direction:column;gap:.6rem;padding:1.25rem;flex:1}.ml-body h3{font-size:1.5rem}.ml-body .ml-go{margin-top:auto;padding-top:.5rem}
.ml-radio{padding:1.5rem;border:1px solid rgba(227,180,95,.3);display:flex;flex-wrap:wrap;gap:1rem;align-items:center;justify-content:space-between}
.ml-tv{background:#13294b}.ml-tvgrid{display:grid;gap:2.5rem;align-items:start}@media(min-width:52rem){.ml-tvgrid{grid-template-columns:5fr 7fr}}
.ml-ch{display:flex;align-items:baseline;gap:1rem;margin-bottom:1.25rem}.ml-ch b{font-family:var(--font-display,Georgia,serif);font-weight:400;font-size:clamp(5rem,16vw,9rem);line-height:.9;color:#e3b45f}.ml-ch span{max-width:11rem}
.ml dl{margin:1.4rem 0 1rem;display:grid;grid-template-columns:auto 1fr;gap:.4rem 1.4rem}.ml dt{color:#b9c1cc}.ml dd{margin:0;font-weight:600;overflow-wrap:anywhere}
.ml-fig{margin:0}.ml-fig img{display:block;width:100%;max-width:26rem;aspect-ratio:1;object-fit:cover;object-position:50% 20%;border:1px solid #e3b45f;padding:.5rem}
.ml-soc{display:flex;flex-wrap:wrap;gap:.6rem;list-style:none;margin:1rem 0 0;padding:0}
.ml-tts{margin-top:1rem;min-height:2.75rem;padding:0 1.1rem;border:1px solid #e3b45f;border-radius:2px;background:transparent;color:#f4f1ea;cursor:pointer;font:inherit}.ml-tts[aria-pressed=true]{background:#e3b45f;color:#0f213d}
.ml-more{margin-top:.8rem!important;font-size:.85rem;color:#b9c1cc}.ml-src{margin:.6rem 0 0;padding-left:1.1rem;font-size:.85rem}
@media(prefers-reduced-motion:reduce){.ml *{transition:none!important}}
`;
function __mlMain(lang) {
  const T = __ML_TXT[lang] || __ML_TXT.en, F = __ML_TF[lang] || __ML_TF.en, M = __ML_MORE[lang] || __ML_MORE.en, x = __atlEsc;
  const ext = (u, t) => `<a href="${x(u)}" target="_blank" rel="noopener noreferrer">${x(t)}<span class="sr-only"> (${x(T.ext)})</span></a>`;
  const tts = (id, what) => `<button type="button" class="ml-tts" data-tts="${id}" data-lang="${T.l}" data-l-start="${x(T.listen)}" data-l-stop="${x(T.stop)}" aria-pressed="false" aria-label="${x(T.listen + ": " + what)}"><span aria-hidden="true">▶ </span><span data-tts-label>${x(T.listen)}</span></button>`;
  const papers = __ML_PAPERS.map(([k, n, u], i) => `<li><article class="ml-card" aria-labelledby="ml-p${i}"><div class="ml-logo"><img src="/letterati/${k}.webp?v=${__LIT_VER}" alt="" width="480" height="240" loading="lazy" decoding="async"></div><div class="ml-body"><h3 id="ml-p${i}">${x(n)}</h3><p>${x(T.pd[i])}</p><p class="ml-go">${ext(u, T.go + ": " + n)}</p></div></article></li>`).join("");
  const social = __ML_SOCIAL.length ? `<h3 style="margin-top:1.5rem;font-size:1.4rem">${x(T.soc)}</h3><ul class="ml-soc">${__ML_SOCIAL.map(([, n, u]) => `<li>${ext(u, n)}</li>`).join("")}</ul>` : "";
  return `<main id="main" class="flex-1 ml"><style>${__ML_STYLE}</style>`
    + `<header class="ml-hero"><div class="ml-w"><div id="ml-intro"><h1>${x(T.title)}</h1><p>${x(T.lead)}</p></div>${tts("ml-intro", T.title)}<nav aria-label="${x(T.nav)}"><ul class="ml-nav"><li><a href="#testate">${x(T.pt)}</a></li><li><a href="/${lang}/radio">${x(T.rt)}</a></li><li><a href="#tv">${x(T.tt)}: ${x(T.tn)}</a></li><li><a href="#telefriuli">${x(T.tt)}: Telefriuli</a></li></ul></nav></div></header>`
    + `<section id="testate" class="ml-sec" aria-labelledby="testate-h"><div class="ml-w"><div id="testate-t"><h2 id="testate-h">${x(T.pt)}</h2><p class="ml-sub">${x(T.pl)}</p></div>${tts("testate-t", T.pt)}<ul class="ml-grid">${papers}</ul></div></section>`
    + `<section id="radio" class="ml-sec" aria-labelledby="radio-h"><div class="ml-w"><h2 id="radio-h">${x(T.rt)}</h2><div class="ml-radio"><p>${x(T.rd)}</p><a href="/${lang}/radio">${x(T.rg)}</a></div><div class="ml-radio" style="margin-top:1rem"><p>${x(M.ts)}</p>${ext(__ML_TS, M.tsGo)}</div></div></section>`
    + `<section id="tv" class="ml-sec ml-tv" aria-labelledby="tv-h"><div class="ml-w ml-tvgrid"><div><div class="ml-ch"><b aria-hidden="true">14</b><span>${x(T.ch)} 14 ${x(T.chd)}</span></div><figure class="ml-fig"><img src="/letterati/media-di-meo.webp?v=${__LIT_VER}" alt="${x(T.dm)}" width="399" height="399" loading="lazy" decoding="async"></figure></div>`
    + `<div><div id="tv-t"><h2 id="tv-h">${x(T.tt)}: ${x(T.tn)}</h2><p>${x(T.tl)}</p></div>${tts("tv-t", T.tt)}<dl><dt>${x(T.ch)}</dt><dd>14</dd><dt>${x(T.ed)}</dt><dd>${x(T.edd)}</dd><dt>${x(T.ad)}</dt><dd><address style="font-style:normal">${x(T.add)}</address></dd><dt>${x(T.tel)}</dt><dd><a href="tel:+390434185533">+39 0434 185 5533</a></dd></dl>`
    + `<p>${x(T.dm)}. <a href="/${lang}/discover#person-di-meo">${x(T.dml)}</a></p>${social}`
    + `<h3 style="margin-top:1.75rem;font-size:1.2rem">${x(T.src)}</h3><ul class="ml-src"><li>${ext(__ML_SRC_LCN, T.srcLcn)}</li><li>${ext(__ML_SRC_TG, T.srcTg)}</li></ul><p class="ml-more">${x(T.checked)}</p></div></div></section>`
    + `<section id="telefriuli" class="ml-sec ml-tv" aria-labelledby="tf-h"><div class="ml-w ml-tvgrid"><div class="ml-ch"><b aria-hidden="true">11</b><span>${x(T.ch)} 11 ${x(F.chd)}</span></div>`
    + `<div><div id="tf-t"><h2 id="tf-h">${x(T.tt)}: Telefriuli</h2><p>${x(F.t)}</p></div>${tts("tf-t", "Telefriuli")}<dl><dt>${x(T.ch)}</dt><dd>11</dd><dt>${x(F.sky)}</dt><dd>5011</dd><dt>${x(F.site)}</dt><dd>${ext("https://www.telefriuli.it/", "telefriuli.it")}</dd><dt>${x(F.live)}</dt><dd>${ext("https://www.telefriuli.it/streaming/", F.liveT)}</dd>`
    + `<dt>${x(F.pn)}</dt><dd><address style="font-style:normal">Via Cavalleria 8/A, 33170 Pordenone<br><a href="tel:+3904341881790">+39 0434 188 1790</a></address></dd><dt>${x(F.hq)}</dt><dd><address style="font-style:normal">Via IV Novembre 72, 33010 Feletto Umberto (UD)<br><a href="tel:+390432573539">+39 0432 573539</a></address></dd>`
    + `<dt>${x(F.mail)}</dt><dd><a href="mailto:redazione@telefriuli.it">redazione@telefriuli.it</a></dd><dt>${x(F.wa)}</dt><dd>${ext("https://wa.me/393388655950", "+39 338 865 5950")}</dd></dl>`
    + `<h3 style="margin-top:1.5rem;font-size:1.4rem">${x(F.soc)}</h3><ul class="ml-soc">${__ML_TF.social.map(([n, u]) => `<li>${ext(u, n)}</li>`).join("")}</ul>`
    + `<h3 style="margin-top:1.75rem;font-size:1.2rem">${x(T.src)}</h3><ul class="ml-src"><li>${ext("https://www.telefriuli.it/contatti/", F.src)}</li><li>${ext("https://www.youtube.com/@telefriuli11", F.yt)}</li></ul><p class="ml-more">${x(F.checked)}</p></div></div></section>`
    + `<section id="altre-tv" class="ml-sec" aria-labelledby="altre-tv-h"><div class="ml-w"><div id="altre-tv-t"><h2 id="altre-tv-h">${x(M.h)}</h2></div>${tts("altre-tv-t", M.h)}<ul class="ml-grid">`
    + __ML_TV2.map(([k, n, c, u], i) => `<li><article class="ml-card" aria-labelledby="ml-${k}"><div class="ml-body"><h3 id="ml-${k}">${x(n)}</h3><p>${x(T.ch)} <b>${c}</b></p><p>${x(M.d[i])}</p><p class="ml-go">${ext(u, M.site + " " + n)}</p></div></article></li>`).join("")
    + `</ul><p class="ml-more">${x(M.ck)}</p></div></section>`
    + `</main>`;
}
async function __mediaPage(request, ui) {
  const u = new URL(request.url);
  const base = await __atlasResponse(new URL(u.origin + "/" + ui + "/radio"), request);
  if (!base) return null;
  const T = __ML_TXT[ui], url = u.origin + "/" + ui + "/" + __ML_SLUG, x = __atlEsc;
  let h = await base.text();
  h = h.replace(/<main id="main"[\s\S]*?<\/main>/, () => __mlMain(ui))
    .replace(/<title>[\s\S]*?<\/title>/, () => "<title>" + x(T.title) + " | Pordenone City Experience</title>")
    .replace(/<meta name="description" content="[^"]*"\/>/, () => '<meta name="description" content="' + x(T.desc) + '"/>')
    .replace(/<meta property="og:title" content="[^"]*"\/>/, () => '<meta property="og:title" content="' + x(T.title) + '"/>')
    .replace(/<meta property="og:description" content="[^"]*"\/>/, () => '<meta property="og:description" content="' + x(T.desc) + '"/>')
    .replace(/<meta property="og:url" content="[^"]*"\/>/, () => '<meta property="og:url" content="' + url + '"/>')
    .replace(/<link rel="canonical" href="[^"]*"\/>/, () => '<link rel="canonical" href="' + url + '"/>')
    .replace(/<link rel="alternate" hreflang="[^"]*" href="[^"]*"\/>/g, "")
    .replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/g, "")
    // solo il selettore lingua punta a questa pagina; la voce di menu «Radio» resta invariata
    .replace(/(<a hreflang="[^>]*href="\/(?:it|en|de|sl)\/)radio"/g, "$1" + __ML_SLUG + '"');
  const hd = new Headers(base.headers); hd.delete("content-length");
  hd.set("cache-control", "public, max-age=300, s-maxage=900");
  return new Response(request.method === "HEAD" ? null : h, { status: 200, headers: hd });
}
// ==== fine Media locali ====
