#!/usr/bin/env python3
"""Patch 2026-12-01 del Worker compilato.

1. Sezione Scienza (/it/ricerca-scienza, /en/...): nuova sezione "Esplorazione polare"
   con Michele Pontrandolfo (foto, testo it/en, libri, fonti, audio).
2. Pagina "Storia, volti e luoghi" (/{it,en,de,sl}/discover#people): scheda in evidenza
   "I Gabelli" nel gruppo "Famiglie storiche", con infografica corretta (date verificate).
3. Cache di bordo: __BUILD_ID cambiato, cosi' le vecchie pagine non vengono piu' servite.

Uso: python3 -I tools/apply_patch_2026-12-01.py worker/worker.patched.mjs
Ogni sostituzione deve trovare l'ancora ESATTAMENTE una volta, altrimenti si ferma.
"""
import base64, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")


def rep(old, new, label):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit(f"ANCORA NON UNIVOCA ({n}) per: {label}")
    s = s.replace(old, new)


def js(o):
    """Letterale JS/JSON solo ASCII (accenti come \\uXXXX)."""
    return json.dumps(o, ensure_ascii=True)


def esc_nested(text):
    """Come js() ma per stringhe dentro JSON annidato: nel file compare \\uXXXX (un solo backslash)."""
    return "".join(c if ord(c) < 128 else "\\u%04x" % ord(c) for c in text)


# ------------------------------------------------------------------ immagini
def b64(p):
    return base64.b64encode((ROOT / "assets" / "site" / p).read_bytes()).decode()

rep("const __LIT_IMG = {",
    'const __LIT_IMG = {"gabelli-infografica": "%s", "pontrandolfo-spedizione": "%s", '
    % (b64("gabelli-infografica.webp"), b64("pontrandolfo-spedizione.webp")),
    "LIT_IMG")

# ------------------------------------------------------------------ Scienza: testi
rep('  it: { title: "Ricerca e scienza a Pordenone", ',
    '  it: { polT: "Esplorazione polare", polSub: "Spedizioni tra Groenlandia, Islanda, Artide e Antartide.", '
    'title: "Ricerca e scienza a Pordenone", ', "SC_TXT it")
rep('  en: { title: "Research and science in Pordenone", ',
    '  en: { polT: "Polar exploration", polSub: "Expeditions across Greenland, Iceland, the Arctic and Antarctica.", '
    'title: "Research and science in Pordenone", ', "SC_TXT en")

PO = {
    "it": {
        "alt": "Michele Pontrandolfo in spedizione sul ghiaccio polare, con la slitta, un berretto nero e una giacca rossa con gli sponsor",
        "cap": "Foto fornita al progetto.",
        "tag": "Esploratore polare",
        "p": [
            "Dal 2000 ha iniziato la sua attività come esploratore polare, portando a termine 19 spedizioni polari. Ha raggiunto in solitaria il Polo Nord geomagnetico nel 2006. Ha attraversato la Groenlandia nel 2000 da est a ovest, nel 2012 da sud a nord accompagnato dall'amico Marco Martinuzzi, ha effettuato quattro spedizioni nel ghiacciaio islandese Vatnajökull, compiendo 4 traversate partendo da 4 punti differenti del ghiacciaio. Nel 2009 partendo da Resolute, villaggio situato nell'arcipelago artico canadese, raggiunge il Polo Nord magnetico (riferimento coordinate 1996). Inoltre ha compiuto altre spedizioni in luoghi polari senza aiuti esterni, come la spedizione allo Hielos Continentales, alle isole Svalbard, all'isola Ellesmere.",
            "Nell'anno 2015 e 2016 ha organizzato due traversate in Antartide partendo dalla stazione scientifica russa Novolazarevskaja, nel versante orientale. Il tentativo era di attraversare il continente per intero. Per cause climatiche si dovette arrendere.",
            "Nel 2018 ritorna in Groenlandia assieme a 12 persone tra ricercatori e scienziati di varie nazioni. Utilizza una sonda GPR per registrare la fluenza dell'acqua e la profondità dei crepacci vicino alla zona di Kangerlussuaq, nella costa occidentale dell'isola.",
        ],
        "bi": "Ha scritto due libri riguardanti le sue imprese:",
        "bh": "Libri di Michele Pontrandolfo",
        "books": [
            {"t": "Stella in capo al mondo", "d": "con Andrea Valente · Editoriale Scienza (Giunti Editore), 2008"},
            {"t": "Viaggio dentro al ghiaccio", "d": "Biblioteca dell'Immagine, 2010"},
        ],
    },
    "en": {
        "alt": "Michele Pontrandolfo on an expedition over polar ice, with his sled, a black beanie and a red jacket covered in sponsor logos",
        "cap": "Photo supplied to the project.",
        "tag": "Polar explorer",
        "p": [
            "Since 2000 he has worked as a polar explorer, completing 19 polar expeditions. In 2006 he reached the geomagnetic North Pole on his own. He crossed Greenland from east to west in 2000 and from south to north in 2012, together with his friend Marco Martinuzzi, and he made four expeditions to Iceland's Vatnajökull glacier, with four crossings starting from four different points on the ice cap. In 2009, setting out from Resolute, a village in the Canadian Arctic archipelago, he reached the magnetic North Pole (using 1996 coordinates as the reference). He has also carried out other polar expeditions without outside support, such as those to the Hielos Continentales, the Svalbard islands and Ellesmere Island.",
            "In 2015 and 2016 he organised two crossings of Antarctica, setting out from the Russian scientific station Novolazarevskaya on the eastern side. The aim was to cross the whole continent, but because of the weather he had to give up.",
            "In 2018 he returned to Greenland with 12 researchers and scientists from several countries. They used a GPR probe to record the flow of water and the depth of crevasses near Kangerlussuaq, on the island's west coast.",
        ],
        "bi": "He has written two books about his expeditions:",
        "bh": "Books by Michele Pontrandolfo",
        "books": [
            {"t": "Stella in capo al mondo", "d": "with Andrea Valente · Editoriale Scienza (Giunti Editore), 2008"},
            {"t": "Viaggio dentro al ghiaccio", "d": "Biblioteca dell'Immagine, 2010"},
        ],
    },
}
PO_LINKS = [
    ["https://it.wikipedia.org/wiki/Michele_Pontrandolfo", "Wikipedia (it)"],
    ["https://en.wikipedia.org/wiki/Michele_Pontrandolfo", "Wikipedia (en)"],
]

rep("const __SC_STYLE = `",
    "const __PO = %s;\nconst __PO_LINKS = %s;\nconst __SC_STYLE = `" % (js(PO), js(PO_LINKS)), "PO data")

rep("@media (max-width:640px){.sc-rows li{grid-template-columns:1fr}}\n`;",
    """@media (max-width:640px){.sc-rows li{grid-template-columns:1fr}}
.sc-feat{display:grid;gap:1.5rem;grid-template-columns:minmax(0,1fr);background:#fff;border:1px solid var(--atl-line);border-bottom:3px solid var(--color-gold,#e3b45f)}
.sc-feat figure{margin:0;background:var(--color-navy,#0c1621)}
.sc-feat img{display:block;width:100%;height:auto;aspect-ratio:1/1;object-fit:cover}
.sc-feat figcaption{padding:.55rem 1rem;font-size:.72rem;color:rgba(255,255,255,.88)}
.sc-feat .b{padding:0 1.4rem 1.7rem;min-width:0}
.sc-feat .tg{margin:0;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--color-gold-deep,#8f6612)}
.sc-feat h3{font-family:var(--font-display);font-size:2.1rem;line-height:1.1;font-weight:400;margin:.35rem 0 .2rem}
.sc-feat .b>p:not(.tg){margin:.85rem 0 0;line-height:1.65;color:var(--color-slate-deep,#475569);max-width:46rem}
.sc-bk{list-style:none;margin:.7rem 0 0;padding:0;display:grid;gap:.7rem}
.sc-bk li{border-left:3px solid var(--color-gold,#e3b45f);padding:.1rem 0 .1rem .85rem;display:block}
.sc-bk b{display:block;font-family:var(--font-display);font-size:1.25rem;font-weight:400;font-style:italic;color:var(--color-navy,#0c1621)}
.sc-bk span{color:var(--color-slate-deep,#475569);font-size:.92rem}
.sc-feat .os-act{margin-top:1.2rem}
@media (min-width:52rem){.sc-feat{grid-template-columns:minmax(0,22rem) minmax(0,1fr);gap:2rem;align-items:start}.sc-feat .b{padding:1.7rem 1.8rem 1.8rem 0}}
`;""", "SC_STYLE")

rep('  const scBody = sec("fisica"',
    '''  const po = __PO[loc] || __PO.en;
  const poBlock = () => `<article class="sc-feat"><figure><img src="/letterati/pontrandolfo-spedizione.webp?v=${__LIT_VER}" alt="${__atlEsc(po.alt)}" width="636" height="636" loading="lazy" decoding="async"><figcaption>${__atlEsc(po.cap)}</figcaption></figure><div class="b"><p class="tg">${__atlEsc(po.tag)}</p><h3>Michele Pontrandolfo</h3>${po.p.map((x) => `<p>${__atlEsc(x)}</p>`).join("")}<p>${__atlEsc(po.bi)}</p><ul class="sc-bk" aria-label="${__atlEsc(po.bh)}">${po.books.map((x) => `<li><b>${__atlEsc(x.t)}</b><span>${__atlEsc(x.d)}</span></li>`).join("")}</ul><div class="os-act">${__PO_LINKS.map((x) => ext(x[0], __atlEsc(x[1]))).join("")}</div></div></article>`;
  const scBody = sec("fisica"''', "scBody prefix")
rep('sec("matematica", T.matT, T.matSub, grp("mat")) + ',
    'sec("matematica", T.matT, T.matSub, grp("mat")) + sec("esplorazione", T.polT, T.polSub, poBlock()) + ', "scBody sec")

# ------------------------------------------------------------------ Gabelli: dati persona
GAB = {
    "it": [
        "I Gabelli sono una delle famiglie più illustri di Pordenone, protagoniste della vita culturale, scientifica e politica tra Ottocento e Novecento. Di questa stimata famiglia di Rorai Piccolo ricordiamo i tre componenti più importanti: Pasquale e i suoi figli Aristide e Federico. In epoca precedente è accertata la presenza di un esponente della famiglia, Gian Maria, a Padova nel lontano 1552 con l'incarico di rettore dei giuristi.",
        "Pasquale Gabelli (Porcia, 11 ottobre 1801 – Padova, 1880), matematico, fisico e inventore, ebbe una formazione diversificata nella quale l'agricoltura occupò il posto più importante.",
        "Aristide Gabelli (Belluno, 1830 – Padova, 1891), dopo gli studi non terminati in Giurisprudenza, fece diverse esperienze in campo storico e filosofico. Dopo un periodo di praticantato come avvocato si stabilì a Milano dedicandosi al giornalismo. Poi i suoi interessi si rivolsero alla scuola e all'educazione, assumendo la carica di provveditore a Firenze e Milano. Soggiornò 12 anni a Roma, dove ricoprì altri prestigiosi incarichi, vivendo anche una breve esperienza politica.",
        "Federico Gabelli (Pordenone, 1832 – Napoli, 1889), valente ingegnere, progettò la costruzione di diverse tratte ferroviarie. Oratore franco e diretto, divenne deputato al Parlamento per il collegio di Pordenone.",
    ],
    "en": [
        "The Gabelli are one of Pordenone's most illustrious families, leading figures in the city's cultural, scientific and political life between the 19th and 20th centuries. Of this esteemed family from Rorai Piccolo, three members stand out: Pasquale and his sons Aristide and Federico. Much earlier, the presence of a family member, Gian Maria, is documented in Padua in 1552 as rector of the jurists.",
        "Pasquale Gabelli (Porcia, 11 October 1801 – Padua, 1880), a mathematician, physicist and inventor, had a wide-ranging education in which agriculture held the most important place.",
        "Aristide Gabelli (Belluno, 1830 – Padua, 1891) left his law studies unfinished and explored history and philosophy. After a period as a trainee lawyer he settled in Milan and took up journalism. His interests then turned to schools and education, and he served as school superintendent in Florence and Milan. He spent twelve years in Rome, where he held other prestigious posts and had a brief political career.",
        "Federico Gabelli (Pordenone, 1832 – Naples, 1889), a skilled engineer, designed the construction of several railway lines. A frank, direct speaker, he became a member of Parliament for the Pordenone constituency.",
    ],
    "de": [
        "Die Gabelli gehören zu den angesehensten Familien Pordenones und prägten im 19. und 20. Jahrhundert das kulturelle, wissenschaftliche und politische Leben der Stadt. Aus dieser geschätzten Familie aus Rorai Piccolo sind drei Mitglieder besonders wichtig: Pasquale und seine Söhne Aristide und Federico. Schon viel früher ist ein Familienmitglied, Gian Maria, 1552 in Padua als Rektor der Juristen belegt.",
        "Pasquale Gabelli (Porcia, 11. Oktober 1801 – Padua, 1880), Mathematiker, Physiker und Erfinder, erhielt eine breit gefächerte Ausbildung, in der die Landwirtschaft den wichtigsten Platz einnahm.",
        "Aristide Gabelli (Belluno, 1830 – Padua, 1891) brach sein Jurastudium ab und beschäftigte sich mit Geschichte und Philosophie. Nach einer Zeit als Rechtsanwaltsanwärter ließ er sich in Mailand nieder und widmete sich dem Journalismus. Dann galt sein Interesse der Schule und der Bildung; er wurde Schulaufsichtsbeamter (provveditore) in Florenz und Mailand. Zwölf Jahre lebte er in Rom, wo er weitere angesehene Ämter bekleidete und auch kurz politisch aktiv war.",
        "Federico Gabelli (Pordenone, 1832 – Neapel, 1889), ein tüchtiger Ingenieur, plante den Bau mehrerer Eisenbahnstrecken. Als offener, direkter Redner wurde er Parlamentsabgeordneter für den Wahlkreis Pordenone.",
    ],
    "sl": [
        "Gabelli so ena najuglednejših pordenonskih družin in so bili v 19. in 20. stoletju med vodilnimi osebnostmi kulturnega, znanstvenega in političnega življenja mesta. Iz te cenjene družine iz kraja Rorai Piccolo izpostavljamo tri najpomembnejše člane: Pasquala ter njegova sinova Aristida in Federica. Že veliko prej je dokazana navzočnost člana družine z imenom Gian Maria, ki je bil leta 1552 v Padovi rektor pravnikov.",
        "Pasquale Gabelli (Porcia, 11. oktober 1801 – Padova, 1880), matematik, fizik in izumitelj, je imel vsestransko izobrazbo, v kateri je imelo najpomembnejše mesto kmetijstvo.",
        "Aristide Gabelli (Belluno, 1830 – Padova, 1891) ni dokončal pravnih študij in se je ukvarjal z zgodovino in filozofijo. Po obdobju pripravništva pri odvetniku se je naselil v Milanu in se posvetil novinarstvu. Nato so se njegovi interesi obrnili k šoli in izobraževanju, zato je bil šolski nadzornik (provveditore) v Firencah in Milanu. Dvanajst let je živel v Rimu, kjer je opravljal druge ugledne funkcije in kratek čas deloval tudi v politiki.",
        "Federico Gabelli (Pordenone, 1832 – Neapelj, 1889), sposoben inženir, je načrtoval gradnjo več železniških prog. Kot odkrit in neposreden govornik je postal poslanec v parlamentu za volilni okraj Pordenone.",
    ],
}
ALT = {
    "it": "Infografica «I Gabelli – Una famiglia, una storia, una città»: i ritratti ovali di Aristide, Pasquale e Federico Gabelli, con date e profilo di ciascuno e il titolo «Un'eredità che continua».",
    "en": "Infographic “I Gabelli – A family, a story, a city”: oval portraits of Aristide, Pasquale and Federico Gabelli, with dates and a short profile of each and the heading “A legacy that lives on”.",
    "de": "Infografik „I Gabelli – Eine Familie, eine Geschichte, eine Stadt“: ovale Porträts von Aristide, Pasquale und Federico Gabelli mit Lebensdaten und Kurzprofil sowie der Überschrift „Ein Erbe, das weiterlebt“.",
    "sl": "Infografika »I Gabelli – Družina, zgodba, mesto«: ovalni portreti Aristida, Pasquala in Federica Gabellija z letnicami in kratkim profilom ter naslovom »Dediščina, ki živi naprej«.",
}
CREDIT = {
    "it": "Infografica realizzata per il progetto",
    "en": "Infographic created for the project",
    "de": "Für das Projekt erstellte Infografik",
    "sl": "Infografika, izdelana za projekt",
}
ZOOM = {
    "it": "Apri l'infografica a grandezza intera (si apre in una nuova scheda)",
    "en": "Open the infographic full size (opens in a new tab)",
    "de": "Infografik in voller Größe öffnen (öffnet in neuem Tab)",
    "sl": "Odpri infografiko v polni velikosti (odpre se v novem zavihku)",
}
person = {
    "id": "gabelli", "name": "I Gabelli", "group": "families", "featured": True,
    "bio": {k: "\n\n".join(v) for k, v in GAB.items()},
    "photo": {"src": "/letterati/gabelli-infografica.webp?v=9", "w": 1024, "h": 1536,
              "alt": ALT, "credit": CREDIT, "zoom": ZOOM},
}
sources = [
    ("Wikipedia – Aristide Gabelli", "https://it.wikipedia.org/wiki/Aristide_Gabelli"),
    ("Wikipedia – Federico Gabelli", "https://it.wikipedia.org/wiki/Federico_Gabelli"),
    ("MUSIL – Pasquale Gabelli", "https://www.musilbrescia.it/minisiti/energia-solare/pionieri_dettaglio.asp?id=54"),
]
person_js = js(person)[:-1] + ", \"sources\": " + js([{"name": n, "url": u} for n, u in sources]) + "}"
rep('{ id: "ricchieri", name: "Famiglia Ricchieri"', person_js + ', { id: "ricchieri", name: "Famiglia Ricchieri"', "people entry")

# ------------------------------------------------------------------ Gabelli: componente
FEATURED = r'''
          if (a2.featured) {
            let pf = (0, h.O)(a2.bio, m2).split("\n\n");
            return (0, b.jsxs)("article", { className: "card pf-card", "data-gsap": "reveal", children: [(0, b.jsxs)("figure", { className: "pf-fig", children: [(0, b.jsx)("a", { href: a2.photo.src, target: "_blank", rel: "noopener noreferrer", "aria-label": (0, h.O)(a2.photo.zoom, m2), children: (0, b.jsx)("img", { src: a2.photo.src, alt: (0, h.O)(a2.photo.alt, m2), width: a2.photo.w, height: a2.photo.h, loading: "lazy", decoding: "async" }) }), (0, b.jsx)("figcaption", { children: a2.photo.credit ? (0, h.O)(a2.photo.credit, m2) : e2("people.photoCredit") })] }), (0, b.jsxs)("div", { className: "pf-main", children: [(0, b.jsxs)("div", { id: n2, className: "pf-body", children: [(0, b.jsx)("p", { className: "label text-gold-deep", children: e2(`people.groups.${a2.group}`) }), (0, b.jsx)("h3", { className: "mt-3 text-[1.75rem] leading-tight", children: a2.name }), pf.map((t2, i2) => (0, b.jsx)("p", { className: "mt-3 text-slate-deep", children: t2 }, i2))] }), (0, b.jsxs)("div", { className: "pf-foot", children: [(0, b.jsx)(i.ReadAloud, { targetId: n2 }), a2.sources.length ? (0, b.jsxs)("details", { className: "text-xs text-slate-deep", children: [(0, b.jsx)("summary", { className: "cursor-pointer py-2 font-medium", children: e2("common.sources") }), (0, b.jsx)("ul", { className: "space-y-1", children: a2.sources.map((s2) => (0, b.jsx)("li", { children: (0, b.jsx)("a", { href: s2.url, target: "_blank", rel: "noopener noreferrer", className: "underline underline-offset-2", children: s2.name }) }, s2.url)) })] }) : null] })] })] });
          }'''
rep("n2 = `person-${a2.id}`;", "n2 = `person-${a2.id}`;" + FEATURED, "component l featured")
rep('(0, b.jsx)("li", { children: (0, b.jsx)(l, { person: a4, index: c3 }) }, a4.id)',
    '(0, b.jsx)("li", { className: a4.featured ? "pf-li" : void 0, children: (0, b.jsx)(l, { person: a4, index: c3 }) }, a4.id)', "li class")

PF_CSS = (
    ".pf-li{grid-column:1/-1}"
    ".pf-card{display:grid;grid-template-columns:minmax(0,1fr);background:#fff}"
    ".pf-fig{margin:0;background:#0c1621;align-self:start}"
    ".pf-fig a{display:block;cursor:zoom-in}"
    ".pf-fig a:focus-visible{outline:3px solid #e3b45f;outline-offset:-3px}"
    ".pf-fig img{display:block;width:100%;height:auto}"
    ".pf-fig figcaption{padding:.55rem 1.25rem;font-size:.72rem;color:rgba(255,255,255,.88)}"
    ".pf-main{display:flex;flex-direction:column;min-width:0}"
    ".pf-body{flex:1;padding:1.5rem}"
    ".pf-body p:not(.label){line-height:1.7;max-width:46rem}"
    ".pf-foot{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.75rem;border-top:1px solid rgba(12,22,33,.1);padding:1rem 1.5rem}"
    "@media (min-width:48rem){.pf-card{grid-template-columns:minmax(0,24rem) minmax(0,1fr)}.pf-body{padding:2rem 2rem 1rem}.pf-foot{padding:1rem 2rem}}"
)
rep("function __rcPage(kind, loc, css) {", "const __PF_CSS = %s;\nfunction __rcPage(kind, loc, css) {" % js(PF_CSS), "PF_CSS def")
rep('el.append("<style>" + __NAV_FIT_CSS + "</style>" + __LOGO_HEAD, { html: true })',
    'el.append("<style>" + __NAV_FIT_CSS + __PF_CSS + "</style>" + __LOGO_HEAD, { html: true })', "head css")

# ------------------------------------------------------------------ photoNote (it/en/de/sl)
rep("Le schede usano ritratti solo per i musicisti, con foto fornite al progetto; per gli altri personaggi c'\\xE8 un monogramma.",
    "Le schede usano ritratti per i musicisti e per i Gabelli, con foto e immagini fornite o realizzate per il progetto; per gli altri personaggi c'\\xE8 un monogramma.", "photoNote it")
rep("Portraits appear only for musicians, using photos supplied to the project; other figures get a monogram.",
    "Portraits appear for musicians and for the Gabelli family, using photos and images supplied or created for the project; other figures get a monogram.", "photoNote en")
rep(esc_nested("Porträtfotos gibt es nur für Musiker, mit dem Projekt zur Verfügung gestellten Bildern; andere Persönlichkeiten erhalten ein Monogramm."),
    esc_nested("Porträts gibt es für Musiker und für die Familie Gabelli, mit Bildern, die dem Projekt zur Verfügung gestellt oder für es erstellt wurden; andere Persönlichkeiten erhalten ein Monogramm."), "photoNote de")
rep("Portreti so prikazani samo za glasbenike, z fotografijami, posredovanimi projektu; druge osebnosti imajo monogram.",
    esc_nested("Portreti so prikazani za glasbenike in za družino Gabelli, s fotografijami in slikami, posredovanimi ali izdelanimi za projekt; druge osebnosti imajo monogram."), "photoNote sl")

# ------------------------------------------------------------------ cache di bordo
rep('const __BUILD_ID = "1796075327";', 'const __BUILD_ID = "1796162401";', "BUILD_ID")

SRC.write_text(s, encoding="utf8")
print("OK patch applicata:", SRC, len(s))
