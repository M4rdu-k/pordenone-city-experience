// ==== Pagina "Carburanti, energia e bandi" (MNC Software Development) ====
// Sorgente: tools/bandi-page.js; dati: data/bandi.json (aggiornati ogni settimana). Usa __SCL_STYLE della pagina Scuole.
const __BND_SLUG = "carburanti-energia-bandi";
const __BND_TXT = {
  it: { loc: "it-IT", title: "Carburanti, energia e bandi FVG", h1: "Carburanti agevolati, energia e bandi a Pordenone",
    desc: "Tessera carburanti FVG digitale con QR code, bonus bollette e aiuti alle famiglie, contributi per energia, casa e imprese a Pordenone: importi e scadenze.",
    lead: "Lo sconto regionale sui carburanti con il QR code, i bonus per le famiglie, i contributi per casa e imprese e gli uffici a cui rivolgersi. Ogni scheda porta alla pagina ufficiale: fa fede quella.",
    nav: "Sezioni", g: { carburanti: "Carburanti", famiglie: "Bonus e aiuti alle famiglie", sicurezza: "Sicurezza in casa", casa: "Energia per casa e condomini", imprese: "Contributi per aziende", nuove: "Aprire un'attività" },
    st: { open: "Aperto", soon: "In arrivo", closed: "Chiuso", info: "Informazioni" }, by: { comune: "Comune di Pordenone", regione: "Friuli Venezia Giulia", stato: "Stato", altri: "Associazioni" },
    from: "Apertura", to: "Scadenza", office: "Ufficio", tel: "Telefono", mail: "Email", pec: "PEC", src: "Pagina ufficiale", ext: "si apre in una nuova scheda",
    fNew: "Dal 1° gennaio 2027 vale solo il QR code", fNewP: "La tessera di plastica si usa fino al 31 dicembre 2026 (art. 18 della legge regionale 1/2026). Dal giorno dopo lo sconto si ottiene solo con la tessera digitale, cioè un codice QR legato alla targa. Si mostra dal telefono o si stampa su carta: valgono allo stesso modo.",
    fHow: "Come attivare la tessera digitale", fSteps: ["Entra nel portale o nell'app QRfvg Carburanti con SPID o carta d'identità elettronica.", "Apri «Le tue tessere» e scegli il veicolo.", "Premi «Attiva la tessera digitale», poi visualizza il QR code o stampalo.", "Se compare «non attivabile», non risultano rifornimenti agevolati da almeno due anni: usa la voce «Riattivazione».", "Ogni codice vale per una sola targa: con due auto servono due codici. Se cambi auto fai una nuova domanda."],
    fHelp: "Senza SPID o computer", fHelpP: "Lo sportello regionale di Pordenone è in via Oberdan 18, di norma dal lunedì al venerdì 10-12 e lunedì e mercoledì anche 15-16. Prenota al numero verde 800 936 367: dal lunedì al venerdì 9-10, martedì e giovedì anche 14-16. Può andarci anche una persona delegata. Per il rilascio possono servire fino a 30 giorni.",
    fRate: "Sconto al litro", fValid: "Importi validi fino al", fOld: "Questi importi sono scaduti: controlla quelli in vigore sul sito della Regione.", zone: "Zona", petrol: "Benzina", diesel: "Gasolio", ex: "Comuni di esempio",
    fNote: "Conta il Comune di residenza, non quello del distributore. Pordenone è in zona 2. Per le auto ibride si aggiungono {h} al litro. Lo sconto scatta se supera 1 euro a rifornimento.", links: "Fonti ufficiali e moduli",
    faqT: "Domande frequenti", faq: [["La vecchia tessera carburanti FVG vale ancora nel 2027?", "No. La tessera di plastica vale fino al 31 dicembre 2026. Dal 1° gennaio 2027 serve il QR code, sul telefono o stampato."], ["Dove chiedo aiuto a Pordenone per il QR code?", "Allo sportello regionale di via Oberdan 18, su appuntamento al numero verde 800 936 367."], ["Il Comune di Pordenone dà contributi per allarmi e porte blindate?", "Sì, il 60% della spesa, da 600 a 1.800 euro. Il bando 2026 accetta domande fino al 29 gennaio 2027 e riguarda anche i condomini."], ["Come si ottiene il bonus sociale sulle bollette?", "È automatico. Con un ISEE fino a 9.796 euro, o 20.000 con almeno quattro figli a carico, basta presentare la DSU ogni anno: lo sconto arriva in bolletta."], ["A chi mi rivolgo per aprire un'attività a Pordenone?", "Al SUAP del Comune, in Municipio con ingresso da piazzetta Calderari 1. Per formazione e consulenza gratuite c'è NuovaImpresa FVG."]],
    fam: "Se non riesci a pagare affitto o bollette, chiama prima lo Sportello Sociale del Comune: 0434 392681. Quasi tutti gli aiuti chiedono l'ISEE: quello del 2026 scade il 31 dicembre, per il 2027 va rifatto all'INPS o in un CAF.",
    noCom: "Non risulta un bando comunale di Pordenone dedicato all'efficienza energetica dei privati: i contributi per la casa sono regionali. Per orientarti chiama lo Sportello Energia FVG, 9-13 e 14-17.",
    note: "Pagina informativa indipendente, non istituzionale. Prima di firmare contratti o pagare acconti leggi il testo ufficiale del bando.", upd: "Ultimo aggiornamento", back: "Scopri il Friuli Venezia Giulia" },
  en: { loc: "en-GB", title: "Fuel discount, energy and grants", h1: "Fuel discount, energy and grants in Pordenone",
    desc: "FVG's digital fuel card with QR code, bill bonuses and help for households, grants for energy, homes and businesses in Pordenone: amounts and deadlines.",
    lead: "The regional fuel discount by QR code, bonuses for households, grants for homes and businesses, and the offices to contact. Every entry links to the official page, which always prevails.",
    nav: "Sections", g: { carburanti: "Fuel", famiglie: "Bonuses and help for households", sicurezza: "Home security", casa: "Energy for homes and apartment blocks", imprese: "Grants for companies", nuove: "Starting a business" },
    st: { open: "Open", soon: "Coming", closed: "Closed", info: "Information" }, by: { comune: "City of Pordenone", regione: "Friuli Venezia Giulia", stato: "Italian State", altri: "Charities" },
    from: "Opens", to: "Deadline", office: "Office", tel: "Phone", mail: "Email", pec: "Certified email", src: "Official page", ext: "opens in a new tab",
    fNew: "From 1 January 2027 only the QR code works", fNewP: "The plastic card can be used until 31 December 2026 (art. 18 of regional law 1/2026). From the next day the discount requires the digital card, a QR code tied to your number plate. Show it on your phone or print it: both are equally valid.",
    fHow: "How to activate the digital card", fSteps: ["Log in to the QRfvg Carburanti portal or app with SPID or an electronic identity card.", "Open “Le tue tessere” (your cards) and choose the vehicle.", "Select “Attiva la tessera digitale”, then view or print the QR code.", "If you see “non attivabile”, no discounted refuelling has been recorded for at least two years: use “Riattivazione”.", "Each code covers one number plate: two cars need two codes. If you change car, submit a new application."],
    fHelp: "Without SPID or a computer", fHelpP: "The regional desk in Pordenone is at via Oberdan 18, normally open Monday to Friday 10 am to 12 noon, and also Monday and Wednesday 3 to 4 pm. Book on the freephone number 800 936 367: Monday to Friday 9 to 10 am, also Tuesday and Thursday 2 to 4 pm. Someone you authorise can go for you. Issue can take up to 30 days.",
    fRate: "Discount per litre", fValid: "Amounts valid until", fOld: "These amounts have expired: check the current ones on the Region's website.", zone: "Zone", petrol: "Petrol", diesel: "Diesel", ex: "Example towns",
    fNote: "What counts is where you live, not where you refuel. Pordenone is in zone 2. Hybrid cars get an extra {h} per litre. The discount applies only above €1 per refuelling.", links: "Official sources and forms",
    faqT: "Frequently asked questions", faq: [["Is the old FVG fuel card still valid in 2027?", "No. The plastic card is valid until 31 December 2026. From 1 January 2027 you need the QR code, on your phone or printed."], ["Where can I get help with the QR code in Pordenone?", "At the regional desk in via Oberdan 18, by appointment on freephone 800 936 367."], ["Does Pordenone give grants for alarms and security doors?", "Yes, 60% of costs, from €600 to €1,800. The 2026 call accepts applications until 29 January 2027 and also covers apartment blocks."], ["How do I get the social bonus on bills?", "It is automatic. With an ISEE up to €9,796, or €20,000 with at least four dependent children, just file the DSU form every year: the discount appears on your bill."], ["Who do I contact to open a business in Pordenone?", "The city's SUAP desk in the Town Hall, entrance at piazzetta Calderari 1. NuovaImpresa FVG offers free training and advice."]],
    fam: "If you cannot pay rent or bills, first call the city's social help desk: 0434 392681. Almost all support requires an ISEE means test: the 2026 one expires on 31 December, so file a new one for 2027 with INPS or a CAF office.",
    noCom: "We found no City of Pordenone call for private energy efficiency: home energy grants are regional. For guidance call Sportello Energia FVG, 9 am to 1 pm and 2 to 5 pm.",
    note: "Independent information page, not an official one. Read the official text of the call before signing contracts or paying deposits.", upd: "Last updated", back: "Discover Friuli Venezia Giulia" },
  de: { loc: "de-DE", title: "Kraftstoffrabatt, Energie, Zuschüsse", h1: "Kraftstoffrabatt, Energie und Zuschüsse in Pordenone",
    desc: "Digitale Tankkarte FVG mit QR-Code, Energieboni und Hilfen für Familien, Zuschüsse für Wohnung und Betriebe in Pordenone: Beträge und Fristen.",
    lead: "Der regionale Kraftstoffrabatt per QR-Code, Boni für Familien, Zuschüsse für Wohnungen und Betriebe und die zuständigen Ämter. Jeder Eintrag führt zur offiziellen Seite, die allein maßgeblich ist.",
    nav: "Bereiche", g: { carburanti: "Kraftstoff", famiglie: "Boni und Hilfen für Haushalte", sicurezza: "Sicherheit zu Hause", casa: "Energie für Wohnung und Wohnanlage", imprese: "Zuschüsse für Betriebe", nuove: "Betrieb eröffnen" },
    st: { open: "Offen", soon: "In Vorbereitung", closed: "Geschlossen", info: "Information" }, by: { comune: "Gemeinde Pordenone", regione: "Friaul-Julisch Venetien", stato: "Italienischer Staat", altri: "Hilfsorganisationen" },
    from: "Beginn", to: "Frist", office: "Amt", tel: "Telefon", mail: "E-Mail", pec: "Zertifizierte E-Mail", src: "Offizielle Seite", ext: "öffnet in neuem Tab",
    fNew: "Ab 1. Januar 2027 gilt nur noch der QR-Code", fNewP: "Die Plastikkarte gilt bis 31. Dezember 2026 (Art. 18 des Regionalgesetzes 1/2026). Danach gibt es den Rabatt nur mit der digitalen Karte, einem an das Kennzeichen gebundenen QR-Code. Auf dem Handy oder ausgedruckt: beides ist gleich gültig.",
    fHow: "So aktivieren Sie die digitale Karte", fSteps: ["Im Portal oder in der App QRfvg Carburanti mit SPID oder elektronischem Personalausweis anmelden.", "„Le tue tessere“ (Ihre Karten) öffnen und das Fahrzeug wählen.", "„Attiva la tessera digitale“ wählen und den QR-Code anzeigen oder drucken.", "Bei „non attivabile“ wurde seit mindestens zwei Jahren nicht vergünstigt getankt: „Riattivazione“ verwenden.", "Jeder Code gilt für ein Kennzeichen: zwei Autos brauchen zwei Codes. Bei Fahrzeugwechsel ist ein neuer Antrag nötig."],
    fHelp: "Ohne SPID oder Computer", fHelpP: "Der regionale Schalter in Pordenone ist in der Via Oberdan 18, in der Regel Montag bis Freitag 10 bis 12 Uhr, Montag und Mittwoch auch 15 bis 16 Uhr. Termin unter der kostenlosen Nummer 800 936 367: Montag bis Freitag 9 bis 10 Uhr, Dienstag und Donnerstag auch 14 bis 16 Uhr. Auch eine bevollmächtigte Person kann hingehen. Die Ausstellung kann bis zu 30 Tage dauern.",
    fRate: "Rabatt pro Liter", fValid: "Beträge gültig bis", fOld: "Diese Beträge sind abgelaufen: Bitte die aktuellen auf der Website der Region prüfen.", zone: "Zone", petrol: "Benzin", diesel: "Diesel", ex: "Beispielgemeinden",
    fNote: "Entscheidend ist der Wohnort, nicht die Tankstelle. Pordenone liegt in Zone 2. Hybridautos erhalten zusätzlich {h} pro Liter. Der Rabatt gilt erst ab mehr als 1 Euro pro Tankvorgang.", links: "Offizielle Quellen und Formulare",
    faqT: "Häufige Fragen", faq: [["Gilt die alte Tankkarte 2027 noch?", "Nein. Die Plastikkarte gilt bis 31. Dezember 2026. Ab 1. Januar 2027 brauchen Sie den QR-Code, auf dem Handy oder ausgedruckt."], ["Wo bekomme ich in Pordenone Hilfe zum QR-Code?", "Am regionalen Schalter in der Via Oberdan 18, mit Termin unter 800 936 367."], ["Fördert Pordenone Alarmanlagen und Sicherheitstüren?", "Ja, mit 60 % der Kosten, 600 bis 1.800 Euro. Anträge zur Ausschreibung 2026 sind bis 29. Januar 2027 möglich, auch für Wohnanlagen."], ["Wie bekomme ich den Sozialbonus auf Rechnungen?", "Automatisch. Mit einem ISEE bis 9.796 Euro, oder 20.000 bei mindestens vier Kindern, genügt die jährliche DSU: Der Nachlass erscheint auf der Rechnung."], ["An wen wende ich mich für eine Betriebseröffnung in Pordenone?", "An das SUAP der Gemeinde im Rathaus, Eingang Piazzetta Calderari 1. Kostenlose Schulung und Beratung bietet NuovaImpresa FVG."]],
    fam: "Wenn Sie Miete oder Rechnungen nicht bezahlen können, rufen Sie zuerst den Sozialschalter der Gemeinde an: 0434 392681. Fast alle Hilfen verlangen den ISEE: Jener für 2026 läuft am 31. Dezember ab und muss für 2027 beim INPS oder einem CAF neu beantragt werden.",
    noCom: "Eine eigene Ausschreibung der Gemeinde Pordenone für private Energieeffizienz haben wir nicht gefunden: Die Zuschüsse sind regional. Auskunft gibt der Sportello Energia FVG, 9 bis 13 und 14 bis 17 Uhr.",
    note: "Unabhängige Informationsseite, keine amtliche. Lesen Sie den offiziellen Text, bevor Sie Verträge unterschreiben oder Anzahlungen leisten.", upd: "Zuletzt aktualisiert", back: "Friaul-Julisch Venetien entdecken" },
  sl: { loc: "sl-SI", title: "Popust na gorivo, energija, razpisi", h1: "Popust na gorivo, energija in razpisi v Pordenonu",
    desc: "Digitalna kartica za gorivo FJK s kodo QR, bonusi za račune in pomoč družinam, prispevki za dom in podjetja v Pordenonu: zneski in roki.",
    lead: "Deželni popust na gorivo s kodo QR, bonusi za družine, prispevki za dom in podjetja ter pristojni uradi. Vsak vnos vodi na uradno stran, ki je edina zavezujoča.",
    nav: "Razdelki", g: { carburanti: "Gorivo", famiglie: "Bonusi in pomoč družinam", sicurezza: "Varnost doma", casa: "Energija za dom in stavbe", imprese: "Prispevki za podjetja", nuove: "Odprtje dejavnosti" },
    st: { open: "Odprto", soon: "V pripravi", closed: "Zaprto", info: "Informacije" }, by: { comune: "Občina Pordenone", regione: "Furlanija - Julijska krajina", stato: "Država Italija", altri: "Humanitarne organizacije" },
    from: "Začetek", to: "Rok", office: "Urad", tel: "Telefon", mail: "E-pošta", pec: "Overjena e-pošta", src: "Uradna stran", ext: "odpre se v novem zavihku",
    fNew: "Od 1. januarja 2027 velja samo koda QR", fNewP: "Plastična kartica velja do 31. decembra 2026 (18. člen deželnega zakona 1/2026). Od naslednjega dne je za popust potrebna digitalna kartica, koda QR, vezana na registrsko tablico. Pokažete jo na telefonu ali natisnjeno: oboje je enako veljavno.",
    fHow: "Kako aktivirati digitalno kartico", fSteps: ["Prijavite se v portal ali aplikacijo QRfvg Carburanti s SPID ali elektronsko osebno izkaznico.", "Odprite »Le tue tessere« (vaše kartice) in izberite vozilo.", "Izberite »Attiva la tessera digitale« ter kodo QR prikažite ali natisnite.", "Če se izpiše »non attivabile«, vsaj dve leti ni bilo točenja s popustom: uporabite »Riattivazione«.", "Vsaka koda velja za eno tablico: dva avtomobila potrebujeta dve kodi. Ob menjavi avtomobila oddajte novo vlogo."],
    fHelp: "Brez SPID ali računalnika", fHelpP: "Deželno okence v Pordenonu je v ulici via Oberdan 18, praviloma od ponedeljka do petka 10–12, ob ponedeljkih in sredah tudi 15–16. Naročite se na brezplačni številki 800 936 367: od ponedeljka do petka 9–10, ob torkih in četrtkih tudi 14–16. Gre lahko tudi pooblaščena oseba. Izdaja lahko traja do 30 dni.",
    fRate: "Popust na liter", fValid: "Zneski veljajo do", fOld: "Ti zneski so potekli: veljavne preverite na spletni strani dežele.", zone: "Območje", petrol: "Bencin", diesel: "Dizel", ex: "Primeri občin",
    fNote: "Šteje občina prebivališča, ne lokacija črpalke. Pordenone je v območju 2. Za hibridna vozila se prišteje {h} na liter. Popust velja, če presega 1 evro na točenje.", links: "Uradni viri in obrazci",
    faqT: "Pogosta vprašanja", faq: [["Ali stara kartica za gorivo velja tudi leta 2027?", "Ne. Plastična kartica velja do 31. decembra 2026. Od 1. januarja 2027 potrebujete kodo QR, na telefonu ali natisnjeno."], ["Kje v Pordenonu dobim pomoč za kodo QR?", "Pri deželnem okencu v ulici via Oberdan 18, po naročilu na številki 800 936 367."], ["Ali občina Pordenone sofinancira alarme in protivlomna vrata?", "Da, 60 % stroškov, od 600 do 1.800 evrov. Vloge za razpis 2026 sprejemajo do 29. januarja 2027, tudi za večstanovanjske stavbe."], ["Kako dobim socialni bonus za račune?", "Samodejno. Z ISEE do 9.796 evrov ali 20.000 z vsaj štirimi otroki je dovolj vsakoletna DSU: popust se upošteva na računu."], ["Na koga se obrnem za odprtje dejavnosti v Pordenonu?", "Na občinski urad SUAP v mestni hiši, vhod s Piazzette Calderari 1. Brezplačno usposabljanje in svetovanje ponuja NuovaImpresa FVG."]],
    fam: "Če ne zmorete plačati najemnine ali računov, najprej pokličite občinsko socialno okence: 0434 392681. Skoraj vsa pomoč zahteva ISEE: tisti za 2026 poteče 31. decembra, za 2027 ga je treba znova urediti pri INPS ali CAF.",
    noCom: "Občinskega razpisa Pordenona za energetsko učinkovitost zasebnih stanovanj nismo našli: prispevki so deželni. Za nasvet pokličite Sportello Energia FVG, 9–13 in 14–17.",
    note: "Neodvisna informativna stran, ne uradna. Pred podpisom pogodbe ali plačilom are preberite uradno besedilo razpisa.", upd: "Zadnja posodobitev", back: "Odkrijte Furlanijo - Julijsko krajino" }
};
// Lo stato segue le date: un bando scaduto risulta chiuso anche se i dati non sono stati ancora ritoccati.
function __bndStatus(e, today) {
  if (e.closes && e.closes < today) return "closed";
  if (e.opens && e.opens > today) return "soon";
  return e.status || "open";
}
const __BND_STYLE = `.sc .bn-h{font-size:1.4rem;margin:2rem 0 .7rem}.sc-card h3{font-size:1.25rem;margin:0 0 .5rem}.sc-card,.sc-sec{scroll-margin-top:6rem}.sc-hero h1{max-width:20ch;font-size:clamp(2.1rem,6vw,4.2rem)}.sc a{overflow-wrap:anywhere}
.bn-st{display:inline-block;margin:0 .6rem .6rem 0;padding:.15rem .6rem;border:1px solid #b9c1cc;border-radius:2px;font-size:.85rem;color:#f4f1ea}.bn-open .bn-st{background:#e3b45f;border-color:#e3b45f;color:#0f213d;font-weight:600}.bn-soon .bn-st{border-color:#e3b45f;border-style:dashed}.bn-by{color:#b9c1cc;font-size:.88rem}
.bn-p{max-width:46rem}.bn-ol{max-width:46rem;margin:0;padding-left:1.3rem;list-style:decimal;line-height:1.6}.bn-ol li{margin-bottom:.5rem}.bn-t{border-collapse:collapse;width:100%;max-width:46rem;font-variant-numeric:tabular-nums}.bn-t caption{text-align:left;color:#b9c1cc;padding-bottom:.6rem}.bn-t th,.bn-t td{text-align:left;padding:.6rem .7rem .6rem 0;border-bottom:1px solid rgba(227,180,95,.3);vertical-align:top}.bn-t td{white-space:nowrap}.bn-t td:last-child{white-space:normal}.bn-old{border:1px solid #e3b45f;padding:.7rem 1rem;max-width:46rem;margin-bottom:1rem!important}
.bn-l{list-style:none;margin:0;padding:0}.bn-l a{display:inline-flex;align-items:center;min-height:2.75rem}.bn-q dt{font-weight:600;margin-top:1.3rem}.bn-q dd{margin:.3rem 0 0;max-width:46rem;line-height:1.6}`;
function __bndMain(lang, db, today) {
  const T = __BND_TXT[lang] || __BND_TXT.en, x = __atlEsc, f = db.fuel, tr = (o) => o[lang] || o.it;
  const web = (u) => /^https:\/\//.test(u || "");
  const day = (d) => `<time datetime="${x(d)}">${x(new Intl.DateTimeFormat(T.loc, { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(new Date(d + "T00:00:00Z")))}</time>`;
  const eur = (n) => x(new Intl.NumberFormat(T.loc, { style: "currency", currency: "EUR" }).format(n));
  const lk = (u, t) => `<a href="${x(u)}" rel="noopener noreferrer" target="_blank">${x(t)}<span class="sr-only"> (${x(T.ext)})</span></a>`;
  const mail = (m) => (/^[^\s@<>"]+@[^\s@<>"]+$/.test(m || "") ? `<a href="mailto:${x(m)}">${x(m).replace("@", "@<wbr>")}</a>` : "");
  const card = (e) => {
    const st = __bndStatus(e, today), dl = [], add = (k, v) => v && dl.push(`<dt>${x(k)}</dt><dd>${v}</dd>`);
    if (e.opens && st === "soon") add(T.from, day(e.opens));
    if (e.closes) add(T.to, day(e.closes));
    add(T.office, x(e.office));
    if (e.phone) add(T.tel, `<a href="tel:${x(e.phone.replace(/[^+\d]/g, ""))}">${x(e.phone)}</a>`);
    add(T.mail, mail(e.email)); add(T.pec, mail(e.pec));
    if (web(e.url)) add(T.src, lk(e.url, new URL(e.url).hostname.replace(/^www\./, "")));
    return `<li><article class="sc-card bn-${st}" id="bn-${x(e.id)}" aria-labelledby="bn-${x(e.id)}-h"><h3 id="bn-${x(e.id)}-h">${x(tr(e.name))}</h3><p><span class="bn-st">${x(T.st[st])}</span><span class="bn-by">${x(T.by[e.by])}</span></p><p>${x(tr(e.what))}</p><dl>${dl.join("")}</dl></article></li>`;
  };
  const rank = ["open", "soon", "info", "closed"], ord = (e) => rank.indexOf(__bndStatus(e, today));
  const section = (g) => `<section class="sc-sec" id="bng-${g}" aria-labelledby="bng-${g}-h"><div class="sc-w"><h2 id="bng-${g}-h">${x(T.g[g])}</h2>${{ casa: T.noCom, famiglie: T.fam }[g] ? `<p class="bn-p" style="margin:.6rem 0 1.5rem">${x({ casa: T.noCom, famiglie: T.fam }[g])}</p>` : '<div style="height:1rem"></div>'}<ul class="sc-grid">${db.items.filter((e) => e.group === g).sort((a, b) => ord(a) - ord(b)).map(card).join("")}</ul></div></section>`;
  const fuel = `<section class="sc-sec" id="bng-carburanti" aria-labelledby="bng-carburanti-h"><div class="sc-w"><h2 id="bng-carburanti-h">${x(T.g.carburanti)}</h2><h3 class="bn-h">${x(T.fNew)}</h3><p class="bn-p">${x(T.fNewP)}</p>`
    + `<h3 class="bn-h">${x(T.fRate)}</h3>${f.validTo < today ? `<p class="bn-old">${x(T.fOld)}</p>` : ""}<table class="bn-t"><caption>${x(T.fValid)} ${day(f.validTo)}. ${x(f.act)}.</caption><thead><tr><th scope="col">${x(T.zone)}</th><th scope="col">${x(T.petrol)}</th><th scope="col">${x(T.diesel)}</th><th scope="col">${x(T.ex)}</th></tr></thead><tbody>${f.rates.map((r) => `<tr><th scope="row">${x(r.zone)}</th><td>${eur(r.petrol)}</td><td>${eur(r.diesel)}</td><td>${x(r.ex)}</td></tr>`).join("")}</tbody></table><p class="bn-p" style="margin-top:1rem">${x(T.fNote).replace("{h}", eur(f.hybrid))}</p>`
    + `<h3 class="bn-h">${x(T.fHow)}</h3><ol class="bn-ol">${T.fSteps.map((s) => `<li>${x(s)}</li>`).join("")}</ol><h3 class="bn-h">${x(T.fHelp)}</h3><p class="bn-p">${x(T.fHelpP)}</p><p><a href="tel:800936367" style="display:inline-flex;align-items:center;min-height:2.75rem">800 936 367</a></p><h3 class="bn-h">${x(T.links)}</h3><ul class="bn-l">${f.links.filter((l) => web(l.u)).map((l) => `<li>${lk(l.u, l.n)}</li>`).join("")}</ul></div></section>`;
  const groups = ["famiglie", "sicurezza", "casa", "imprese", "nuove"];
  return `<main id="main" class="flex-1 sc"><style>${__SCL_STYLE}${__BND_STYLE}</style><header class="sc-hero"><div class="sc-w"><h1>${x(T.h1)}</h1><p>${x(T.lead)}</p><p class="bn-by">${x(T.upd)}: ${day(db.updated)}</p><nav class="sc-nav" aria-label="${x(T.nav)}"><ul>${["carburanti", ...groups].map((g) => `<li><a href="#bng-${g}">${x(T.g[g])}</a></li>`).join("")}</ul></nav></div></header>`
    + fuel + groups.map(section).join("")
    + `<section class="sc-sec" aria-labelledby="bn-faq-h"><div class="sc-w"><h2 id="bn-faq-h">${x(T.faqT)}</h2><dl class="bn-q">${T.faq.map((q) => `<dt>${x(q[0])}</dt><dd>${x(q[1])}</dd>`).join("")}</dl></div></section>`
    + `<div class="sc-w"><p class="sc-note">${x(T.note)} <a href="/${lang}/${lang === "it" ? "scopri-il-friuli-venezia-giulia" : "discover-friuli-venezia-giulia"}">${x(T.back)}</a></p></div></main>`;
}
function __bndLd(lang, db, url) {
  const T = __BND_TXT[lang];
  return '<script type="application/ld+json">' + JSON.stringify({ "@context": "https://schema.org", "@graph": [
    { "@type": "WebPage", "@id": url, url, name: T.h1, description: T.desc, inLanguage: lang, dateModified: db.updated, about: [{ "@type": "City", name: "Pordenone" }, { "@type": "AdministrativeArea", name: "Friuli Venezia Giulia" }], isPartOf: { "@type": "WebSite", name: "Pordenone City Experience", url: __SM_BASE } },
    { "@type": "FAQPage", inLanguage: lang, mainEntity: T.faq.map((q) => ({ "@type": "Question", name: q[0], acceptedAnswer: { "@type": "Answer", text: q[1] } })) }
  ] }).replace(/</g, "\\u003c") + "</script>";
}
async function __bndPage(request, ui) {
  const u = new URL(request.url);
  const base = await __atlasResponse(new URL(u.origin + "/" + ui + "/radio"), request);
  if (!base) return null;
  const T = __BND_TXT[ui], url = __SM_BASE + "/" + ui + "/" + __BND_SLUG, x = __atlEsc;
  const today = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Rome" }).format(new Date());
  const main = __bndMain(ui, __BND_DATA, today);
  let h = await base.text();
  h = h.replace(/<main id="main"[\s\S]*?<\/main>/, () => main)
    .replace(/<title>[\s\S]*?<\/title>/, () => "<title>" + x(T.title) + " | Pordenone City Experience</title>")
    .replace(/<meta name="description" content="[^"]*"\/>/, () => '<meta name="description" content="' + x(T.desc) + '"/>')
    .replace(/<meta property="og:title" content="[^"]*"\/>/, () => '<meta property="og:title" content="' + x(T.h1) + '"/>')
    .replace(/<meta property="og:description" content="[^"]*"\/>/, () => '<meta property="og:description" content="' + x(T.desc) + '"/>')
    .replace(/<meta property="og:url" content="[^"]*"\/>/, () => '<meta property="og:url" content="' + url + '"/>')
    .replace(/<link rel="canonical" href="[^"]*"\/>/, () => '<link rel="canonical" href="' + url + '"/>')
    .replace(/<link rel="alternate" hreflang="[^"]*" href="[^"]*"\/>/g, "")
    .replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/g, "")
    .replace("</head>", () => __bndLd(ui, __BND_DATA, url) + "</head>")
    .replace(/(<a hreflang="[^>]*href="\/(?:it|en|de|sl)\/)radio"/g, "$1" + __BND_SLUG + '"');
  const hd = new Headers(base.headers); hd.delete("content-length");
  hd.set("cache-control", "public, max-age=300, s-maxage=900");
  return new Response(request.method === "HEAD" ? null : h, { status: 200, headers: hd });
}
// ==== fine Carburanti energia bandi ====
