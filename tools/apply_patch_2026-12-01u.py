#!/usr/bin/env python3
"""Dove dormire: censimento completo delle strutture ricettive del comune di Pordenone
(hotel con stelle, B&B, affittacamere, residence/appartamenti, agriturismo, ospitalita sociale)
+ collegamento dalla guida alla citta."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)

BLOCK = r'''// ==== Censimento strutture ricettive di Pordenone (MNC Software Development) ====
// Fonti: registro regionale FVG (copie pubbliche open-dormire / blia.it, consultate il 01/12/2026), Comune di Pordenone
// (Ufficio statistica, tab. 4.18), portale Pordenone With Love, portali di prenotazione. Dati: [tipo, nome, valutazione, indirizzo, tel, sito, email, origine]
// origine: "r" = registro regionale, "p" = segnalata da portali/da verificare
const __OC_DATA = [
 ["hotel","Best Western Plus Park Hotel Pordenone",4,"Via Giuseppe Mazzini 43","+39 0434 27901","http://www.parkhotelpordenone.it","info@parkhotelpordenone.it","r"],
 ["hotel","Hotel Minerva",4,"Piazza XX Settembre 5","+39 0434 26066","http://www.hotelminerva.it","mail@hotelminerva.it","r"],
 ["hotel","Hotel Villa Ottoboni",4,"Piazzetta Ottoboni 2","","https://www.villaottoboni.com/hotel/index.php","","r"],
 ["hotel","Palace Hotel Moderno",4,"Viale Martelli 1","+39 0434 28215","http://www.palacehotelmoderno.it","info@palacehotelmoderno.it","r"],
 ["hotel","Hotel Damodoro",3,"Via Montereale 20","+39 0434 361803","http://www.hoteldamodoro.it","info@hoteldamodoro.it","r"],
 ["hotel","Hotel Montereale",3,"Via Montereale 18/B","+39 0434 551011","http://www.hotelmontereale.com","info@hotelmontereale.com","r"],
 ["hotel","Hotel Santin",3,"Viale delle Grazie 9","+39 0434 520443","http://www.hotelsantin.it","info@hotelsantin.it","r"],
 ["hotel","Albergo Residence Italia",3,"Piazzetta Costantini 6","+39 0434 27821","http://www.hotelresidenceitalia.com","info@hotelresidenceitalia.com","r"],
 ["hotel","Albergo Montereale (dipendenza)",2,"Via Montereale 16/B","+39 0434 551011","http://www.hotelmontereale.com","info@hotelmontereale.com","r"],
 ["hotel","Hotel Garnì (Residence Hotel)",2,"Via Montereale 27/A","+39 0434 081255","https://www.hotelresidencegarni.com","","r"],
 ["hotel","Locanda Al Sole",1,"Piazza Don Bosco 22","+39 0434 365240","","","p"],
 ["bnb","B&B Airis","Comfort","","","","","r"],
 ["bnb","B&B Bella Luna","Comfort","Via Revedole 58","","","","r"],
 ["bnb","B&B Camera doppia","","Montebelluna 16","","","","r"],
 ["bnb","B&B Casa ai Gelsomini","Comfort","Via Molinari 14","","","","r"],
 ["bnb","B&B Casa di Mary","Superior","Via Adamello 7/B","","","","r"],
 ["bnb","B&B Civico 22","","Via Eraclea 17","+39 335 6791330","http://www.bbcivico22.it","info@bbcivico22.it","r"],
 ["bnb","B&B Donna Prassede","Comfort","Via IV Genova Cavalleria 19","","","","r"],
 ["bnb","B&B E.B. Camere in Villa","","Via San Quirino 60","","","","r"],
 ["bnb","B&B Giardino in Città","Comfort","Via Montereale 45","+39 0434 366288","http://www.giardinoincitta.it","info@giardinoincitta.it","r"],
 ["bnb","B&B Girasole","Comfort","Via della Resistenza 10","","","","r"],
 ["bnb","Il Vicolo Camere in Villa","","Via Roggiuzzole 5","+39 345 6089089","","","r"],
 ["bnb","B&B La Gila","Comfort","Via Montereale 22","","","","r"],
 ["bnb","La Valada Bed & Breakfast","Standard","Via Nuova di Corva 87","+39 388 7888628","http://www.lavalada.it/","info@lavalada.it","r"],
 ["bnb","B&B Nella Natura","Superior","","","","","r"],
 ["bnb","BBnaon","Standard","Via Brugnera 15","+39 334 3323156","https://www.bbnaon.it/it-it","bbnaon@bbnaon.it","r"],
 ["bnb","Bed & Breakfast non fumatori (No smoking)","Standard","","","","","r"],
 ["bnb","Roggiuzzole 5 Camere in Villa","","Via Roggiuzzole 5","","","","r"],
 ["bnb","B&B Xenia","Superior","","","","","r"],
 ["bnb","Il Campanile B&B","","Vicolo del Campanile","+39 350 5269002","http://www.ilcampanile.eu","","p"],
 ["bnb","B&B Casa Livia","","","+39 348 253 5803","","casalivia.pn@gmail.com","p"],
 ["bnb","Casa di Anna Pordenone","","Via Fontanazze 16","+39 334 1714211","","annabristot7@gmail.com","p"],
 ["bnb","Piccadilly B&B","","Via Cadore 3","","","","p"],
 ["bnb","B&B Dante","","","","","","p"],
 ["bnb","B&B Da Jana","","","","","","p"],
 ["bnb","B&B Diana","","","","","","p"],
 ["bnb","B&B Delta Majestic","","","","","","p"],
 ["bnb","Kalé B&B","","","","","","p"],
 ["bnb","B&B La Brombela","","","","","","p"],
 ["bnb","Casa VikToria","","","","","","p"],
 ["aff","BAS","","","","","","r"],
 ["aff","Home Zanulli 1","","","","","","r"],
 ["aff","Home Zanulli 2","","","","","","r"],
 ["aff","Luxury Apartment","","","","","","r"],
 ["aff","Mar (Presotto Raffaelo & C. snc)","","","","","","r"],
 ["aff","One Man Holding","","","","","","r"],
 ["aff","Piccadilly Rooms","","","","","","r"],
 ["aff","Piccadilly Rooms Two","","","","","","r"],
 ["aff","Poli Opposti","","","","","","r"],
 ["aff","Presotto Raffaelo","","","","","","r"],
 ["aff","Residence La Torre","","","","","","r"],
 ["aff","Affittacamere Cossetti","","","","","","p"],
 ["res","Residence \"Le Casette\"","","Via San Francesco 5","","","","p"],
 ["res","Residenza JOY (appartamenti)","","","","","","p"],
 ["res","Casa Feletto (casa vacanze)","","Via Vallenoncello 22/A","","","","p"],
 ["res","Home Zanulli Rovereto (appartamento)","","Via Rovereto 11","","","","p"],
 ["res","K2 Guest house","","","","","","p"],
 ["res","Casa Conte (appartamento)","","","","","","p"],
 ["res","Villa Cattaneo – Polo del futuro musicale","","Via Villanova di Sotto 16","","","","p"],
 ["agri","Agriturismo Al Cavaliere","3 margherite","Viale Treviso 41","+39 333 8677657","https://alcavaliere.jimdo.com/","alcavalierepn@gmail.com","r"],
 ["soc","Asilo notturno «La Locanda»","","","","","","r"],
 ["soc","Casa per ferie Villaggio del Fanciullo","","","","","","r"],
 ["soc","Casa religiosa Collegio Don Bosco","","","","","","r"],
 ["soc","Casa San Giuseppe","","","","","","r"],
 ["soc","Fondazione Buon Samaritano – Casa Madonna Pellegrina","","","","","","r"],
 ["soc","Residenza universitaria","","","","","","r"]
];
const __OC_TXT = {
  it: { id: "censimento", h: "Censimento completo delle strutture ricettive", sub: "Comune di Pordenone · aggiornato al 1 dicembre 2026",
    intro: "Elenco di tutte le strutture ricettive censite nel comune di Pordenone, per tipologia: alberghi con numero di stelle, bed & breakfast, affittacamere, residence e appartamenti, agriturismo e ospitalità sociale. La base è il registro regionale delle strutture ricettive (copie pubbliche consultate il 1 dicembre 2026), integrato dal portale ufficiale Pordenone With Love e dai portali di prenotazione.",
    stat: "Il Comune di Pordenone (Ufficio statistica, tabella 4.18) registrava nel 2020: 10 alberghi, 18 bed & breakfast, 13 affittacamere, 1 agriturismo e 6 strutture a carattere sociale.",
    filt: "Filtra per tipologia", all: "Tutte", n: "strutture mostrate",
    types: { hotel: "Hotel", bnb: "Bed & breakfast", aff: "Affittacamere", res: "Residence e appartamenti", agri: "Agriturismo", soc: "Ospitalità sociale" },
    star: ["stella", "stelle"], cat: "categoria", chk: "da verificare", chkT: "Segnalata dai portali o assente dall'elenco regionale più recente: verifica classificazione e disponibilità con la struttura.",
    map: "Mappa", reg: "Cerca sul portale regionale",
    note: "Dove mancano telefono o sito non è stato trovato un recapito pubblico verificabile: usa «Mappa» o il portale regionale. Le locazioni turistiche di singoli appartamenti sono molto numerose e non sono elencate una per una. Fonti: registro regionale delle strutture ricettive FVG (copie pubbliche open-dormire e blia.it), Comune di Pordenone – Ufficio di statistica, Pordenone With Love, Booking.com, Tripadvisor, bedandbreakfast.eu." },
  en: { id: "census", h: "Full census of accommodation", sub: "Municipality of Pordenone · updated 1 December 2026",
    intro: "A list of every accommodation facility recorded in the municipality of Pordenone, by type: hotels with star rating, bed & breakfasts, guest rooms (affittacamere), residences and apartments, farm stays and social or religious hospitality. The base is the regional register of accommodation facilities (public copies consulted on 1 December 2026), supplemented by the official portal Pordenone With Love and booking portals.",
    stat: "The Municipality of Pordenone (Statistics Office, table 4.18) recorded in 2020: 10 hotels, 18 bed & breakfasts, 13 guest-room rentals, 1 farm stay and 6 social-purpose facilities.",
    filt: "Filter by type", all: "All", n: "facilities shown",
    types: { hotel: "Hotels", bnb: "Bed & breakfast", aff: "Guest rooms (affittacamere)", res: "Residences and apartments", agri: "Farm stay", soc: "Social hospitality" },
    star: ["star", "stars"], daisy: "daisies (regional farm-stay rating)", cat: "category", chk: "to be checked", chkT: "Reported only by portals or missing from the latest regional list: check classification and availability with the property.",
    map: "Map", reg: "Search the regional portal",
    note: "Where no phone or website is shown, no verifiable public contact was found: use \"Map\" or the regional portal. Short-term rentals of single apartments are very numerous and are not listed one by one. Sources: FVG regional register of accommodation facilities (public copies open-dormire and blia.it), Municipality of Pordenone – Statistics Office, Pordenone With Love, Booking.com, Tripadvisor, bedandbreakfast.eu." }
};
const __OC_STYLE = `
.oc-intro{max-width:52rem;line-height:1.7;margin:0 0 .8rem}
.oc-stat{max-width:52rem;line-height:1.6;font-size:.92rem;color:var(--color-slate-deep,#475569);border-left:3px solid var(--color-gold,#e3b45f);padding:.2rem 0 .2rem .9rem;margin:0 0 1.4rem}
.oc-chips{display:flex;flex-wrap:wrap;gap:.5rem;margin:0 0 .6rem}
.oc-chip{min-height:2.75rem;padding:.55rem 1rem;border:1px solid var(--atl-line);background:#fff;font:inherit;font-size:.8rem;letter-spacing:.08em;text-transform:uppercase;cursor:pointer;color:var(--color-navy,#0c1621)}
.oc-chip[hidden]{display:none}
.oc-chip[aria-pressed="true"]{background:var(--color-navy,#0c1621);color:var(--color-ivory,#f4f1ea);border-color:var(--color-navy,#0c1621)}
.oc-chip:focus-visible{outline:3px solid var(--color-gold-deep,#8f6612);outline-offset:2px}
.oc-chip b{font-weight:700;margin-left:.35rem}
.oc-status{font-size:.85rem;color:var(--color-slate-deep,#475569);margin:.2rem 0 1.1rem}
.oc-list>li[hidden]{display:none}
.oc-list>li.oc-p{border-left-style:dashed}
.oc-flag{display:inline-block;justify-self:start;font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;border:1px solid var(--color-gold-deep,#8f6612);color:var(--color-gold-deep,#8f6612);padding:.12rem .45rem}
.oc-src{font-size:.82rem;line-height:1.6;color:var(--color-slate-deep,#475569);max-width:52rem;margin:1.6rem 0 0}
`;
const __OC_JS = "(function(){var b=document.querySelectorAll('.oc-chip');var li=document.querySelectorAll('.oc-list>li');var st=document.getElementById('oc-status');if(!b.length)return;function f(t){var n=0;for(var i=0;i<li.length;i++){var s=(t==='all'||li[i].getAttribute('data-t')===t);li[i].hidden=!s;if(s)n++;}for(var j=0;j<b.length;j++){b[j].setAttribute('aria-pressed',b[j].getAttribute('data-f')===t?'true':'false');}if(st)st.textContent=n+' '+st.getAttribute('data-l');}for(var k=0;k<b.length;k++){b[k].hidden=false;b[k].addEventListener('click',function(){f(this.getAttribute('data-f'));});}var h=location.hash.replace('#oc-','');if(h&&document.querySelector('.oc-chip[data-f=\"'+h+'\"]'))f(h);})();";
function __ocRating(r, T) {
  if (typeof r === "number") return `${r} ${r === 1 ? T.star[0] : T.star[1]}`;
  if (/margherit/.test(r)) return T.daisy ? r.replace("margherite", T.daisy) : r;
  return r ? `${T.cat} ${r}` : "";
}
function __ocCard(h, T) {
  const [type, name, rate, addr, phone, web, mail, org] = h;
  const rt = __ocRating(rate, T), k = T.types[type] + (rt ? " · " + rt : "");
  const q = encodeURIComponent((name + " " + (addr || "") + " Pordenone").replace(/\s+/g, " "));
  const ext = (href, t) => `<a href="${href}" target="_blank" rel="noopener noreferrer">${t}<span class="sr-only"> (${T.ext})</span></a>`;
  const acts = (phone ? `<a href="tel:${phone.replace(/[^\d+]/g, "")}" aria-label="${T.call} ${__atlEsc(name)}">${T.call} ${__atlEsc(phone)}</a>` : "") + (mail ? `<a href="mailto:${__atlEsc(mail)}">${T.mail}</a>` : "") + (web ? ext(__atlEsc(web), T.site) : "") + ext(`https://www.google.com/maps/search/?api=1&query=${q}`, T.map);
  return `<li data-t="${type}"${org === "p" ? ' class="oc-p"' : ""}><span class="k">${__atlEsc(k)}</span>${org === "p" ? `<span class="oc-flag" title="${__atlEsc(T.chkT)}">${T.chk}</span>` : ""}<h4>${__atlEsc(name)}</h4>${addr ? `<address>${__atlEsc(addr)}, Pordenone</address>` : ""}<div class="os-act">${acts}</div></li>`;
}
function __ocSection(loc, T) {
  const C = __OC_TXT[loc], T2 = Object.assign({}, T, C), order = ["hotel", "bnb", "aff", "res", "agri", "soc"];
  const cnt = {}; order.forEach((t) => { cnt[t] = __OC_DATA.filter((h) => h[0] === t).length; });
  const sorted = order.flatMap((t) => __OC_DATA.filter((h) => h[0] === t));
  const chips = `<button type="button" class="oc-chip" data-f="all" aria-pressed="true" hidden>${C.all}<b>${__OC_DATA.length}</b></button>` + order.map((t) => `<button type="button" class="oc-chip" data-f="${t}" aria-pressed="false" hidden>${C.types[t]}<b>${cnt[t]}</b></button>`).join("");
  const reg = `https://www.turismofvg.it/TFVGB/Booking/SearchDMS_QS?ArrayLocalita=093033&lan=${loc === "it" ? "it" : "en"}`;
  return `<section id="${C.id}" class="atl-sec" aria-labelledby="oc-h"><div class="container-page"><div class="atl-head"><div><h2 id="oc-h" class="atl-h2">${__atlEsc(C.h)}</h2><p class="atl-p" style="margin:.4rem 0 0">${__atlEsc(C.sub)}</p></div>${__atlBtn(T, "oc-body")}</div><div id="oc-body"><p class="oc-intro">${__atlEsc(C.intro)}</p><p class="oc-stat">${__atlEsc(C.stat)}</p><div class="oc-chips" role="group" aria-label="${__atlEsc(C.filt)}">${chips}</div><p id="oc-status" class="oc-status" role="status" aria-live="polite" data-l="${__atlEsc(C.n)}">${__OC_DATA.length} ${__atlEsc(C.n)}</p><ul class="os-grid oc-list">${sorted.map((h) => __ocCard(h, T2)).join("")}</ul><p class="oc-src">${__atlEsc(C.note)} <a href="${reg}" target="_blank" rel="noopener noreferrer">${C.reg}<span class="sr-only"> (${T.ext})</span></a></p></div></div></section><script>${__OC_JS}</script>`;
}
'''
rep('// ==== fine ospitalità ====', BLOCK + '// ==== fine ospitalità ====', "blocco censimento")
# stile
rep('${__OS_STYLE}${__NAV_FIT_CSS}</style></head><body class="flex min-h-svh flex-col"><a href="#main" class="label fixed left-4 top-4 z-50 -translate-y-24 bg-gold px-4 py-3 text-navy focus:translate-y-0">${T.skip}</a>${__atlHeader(loc, T, __OS_SLUG)}',
    '${__OS_STYLE}${__OC_STYLE}${__NAV_FIT_CSS}</style></head><body class="flex min-h-svh flex-col"><a href="#main" class="label fixed left-4 top-4 z-50 -translate-y-24 bg-gold px-4 py-3 text-navy focus:translate-y-0">${T.skip}</a>${__atlHeader(loc, T, __OS_SLUG)}', "stile")
# sezione nella pagina
rep('<h3 class="os-h3">${T.bnb}</h3><ul class="os-grid">${oth.map(card).join("")}</ul>`)}<section class="atl-sec" style="border-bottom:0">',
    '<h3 class="os-h3">${T.bnb}</h3><ul class="os-grid">${oth.map(card).join("")}</ul>`)}${__ocSection(loc, T)}<section class="atl-sec" style="border-bottom:0">', "sezione")
# link nel hero
rep('<a href="https://www.pordenonewithlove.it/${loc}/dove-dormire" target="_blank" rel="noopener noreferrer">${T.other}',
    '<a href="#${__OC_TXT[loc].id}">${__OC_TXT[loc].h}</a><a href="https://www.pordenonewithlove.it/${loc}/dove-dormire" target="_blank" rel="noopener noreferrer">${T.other}', "hero")
# guida: il link "Dove dormire" porta al censimento interno
rep("  function go() { if (ready()) { apply(); pvLink(); } }\\n",
    "  function slLink() { var l = document.querySelectorAll('a[href*=ArrayLocalita]'); if (!l.length) return; var lg = document.documentElement.lang; var P = { it: '/it/ospitalita#censimento', en: '/en/hospitality#census', de: '/de/hospitality#census', sl: '/sl/hospitality#census' }; if (!P[lg]) lg = 'it'; for (var i = 0; i < l.length; i++) { if (l[i].getAttribute('href') === P[lg]) continue; l[i].setAttribute('href', P[lg]); l[i].removeAttribute('target'); l[i].removeAttribute('rel'); var v = l[i].querySelector('svg'); if (v) v.style.display = 'none'; } }\\n  function go() { if (ready()) { apply(); pvLink(); slLink(); } }\\n", "guida")
rep('const __BUILD_ID = "1796181420";', 'const __BUILD_ID = "1796182421";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
