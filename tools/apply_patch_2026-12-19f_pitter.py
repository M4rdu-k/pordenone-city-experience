#!/usr/bin/env python3
"""Scopri > Volti e storie: scheda di Antonio Pitter (ingegnere, centrale di Malnisio), con foto,
testo in 4 lingue, descrizione SEO della pagina /discover e dati strutturati Person.
Idempotente: se la scheda c'e' gia', non fa nulla."""
import base64, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
SEO = ROOT / "tools" / "seo-fix.js"
s = SRC.read_text(encoding="utf8")
seo = SEO.read_text(encoding="utf8")
if '"id": "pitter"' in s and "__SF_PITTER" in seo:
    print("GIA' APPLICATO"); sys.exit(0)


def rep(old, new, label, both=False):
    """Sostituisce un'ancora unica nel Worker (e, se both, anche in tools/seo-fix.js)."""
    global s, seo
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA nel Worker ({s.count(old)}): {label}")
    s = s.replace(old, new)
    if both:
        if seo.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA in seo-fix.js ({seo.count(old)}): {label}")
        seo = seo.replace(old, new)


# ---------------------------------------------------------------- testi (it, en, de, sl)
STORY = {
    "it": [
        "Ingegnere elettrotecnico di Rorai Grande, Antonio Pitter ebbe un ruolo da protagonista nell'industria idroelettrica del Nord-Est. Con i suoi colleghi trasformò la forza dei fiumi friulani e veneti in energia per le città e le industrie. Tra le opere principali ci sono gli impianti del Cellina e il complesso Piave-Santa Croce.",
        "Nacque a Rorai Grande il 14 aprile 1867. Il padre, direttore tecnico della Tessitura di Rorai, morì presto e Antonio continuò a studiare grazie alle borse di studio. Frequentò l'Istituto tecnico di Venezia, poi il Politecnico di Milano, dove si laureò in ingegneria elettrotecnica nel 1889.",
        "Cominciò alle Strade Ferrate Meridionali, sulla linea Barletta-Spinazzola. A riportarlo in Friuli fu l'elettricità. Nel 1900 entrò nel progetto per sfruttare le acque del Cellina, voluto da imprenditori pordenonesi e finanziatori veneziani, da cui nacque la Società Cellina. Pitter ne ebbe la direzione tecnica ed elettrotecnica e lavorò con l'ingegnere Aristide Zenari, suo cognato, responsabile delle opere idrauliche.",
        "Insieme contribuirono alla centrale di Malnisio, in funzione dal 1905. La linea portava la corrente fino a Venezia, per circa 87 chilometri. Nel settembre di quell'anno l'elettricità prodotta a Malnisio arrivò in città, piazza San Marco compresa. Per l'epoca fu un risultato straordinario, e permise di usare meno le centrali termiche.",
        "Nel 1906 Pitter diventò direttore generale della Società Cellina e lavorò con imprenditori come Nicolò Papadopoli e Giuseppe Volpi di Misurata, tra i protagonisti della nascita della SADE. Poi venne il progetto Piave-Santa Croce. Pitter capì che il lago di Santa Croce poteva fare da serbatoio e regolare l'acqua disponibile durante l'anno. Il sistema univa la produzione industriale di energia alle esigenze dell'agricoltura e dell'irrigazione. La guerra fermò i lavori, finiti poco alla volta negli anni Venti.",
        "Ebbe incarichi importanti nel settore elettrico e scientifico: amministratore delegato della Società Idroelettrica Veneta, membro del CNR e presidente della sezione veneziana dell'Associazione Elettrotecnica Italiana. Morì a Venezia nel 1936. Due anni dopo la SADE intitolò a lui la centrale di Malnisio. Pordenone gli ha dedicato una strada nel 1991.",
    ],
    "en": [
        "Antonio Pitter, an electrical engineer from Rorai Grande, was one of the leading figures of the hydroelectric industry in north-eastern Italy. With his colleagues he turned the force of Friulian and Venetian rivers into power for cities and factories. His main works include the Cellina plants and the Piave-Santa Croce scheme.",
        "He was born in Rorai Grande on 14 April 1867. His father, technical director of the Rorai weaving mill, died young, and Antonio kept studying thanks to scholarships. He attended the technical institute in Venice, then the Politecnico di Milano, where he graduated in electrical engineering in 1889.",
        "He started out at the Strade Ferrate Meridionali railway company, on the Barletta-Spinazzola line. Electricity brought him back to Friuli. In 1900 he joined the project to harness the waters of the Cellina, backed by Pordenone entrepreneurs and Venetian financiers, which gave rise to the Società Cellina. Pitter took charge of its technical and electrical side and worked with the engineer Aristide Zenari, his brother-in-law, who handled the hydraulic works.",
        "Together they helped build the Malnisio power station, in service from 1905. Its line carried current to Venice over about 87 kilometres. In September of that year the electricity generated at Malnisio reached the city, St Mark's Square included. For the time it was a remarkable achievement, and it meant less reliance on thermal power stations.",
        "In 1906 Pitter became general manager of the Società Cellina and worked with entrepreneurs such as Nicolò Papadopoli and Giuseppe Volpi di Misurata, one of the key figures in the birth of SADE. Next came the Piave-Santa Croce project. Pitter saw that Lake Santa Croce could act as a reservoir and even out the water available through the year. The system tied industrial power generation to the needs of farming and irrigation. The war halted the works, which were finished gradually in the 1920s.",
        "He held important posts in the electrical and scientific world: managing director of the Società Idroelettrica Veneta, member of the CNR and president of the Venice section of the Associazione Elettrotecnica Italiana. He died in Venice in 1936. Two years later SADE named the Malnisio power station after him. Pordenone gave him a street in 1991.",
    ],
    "de": [
        "Antonio Pitter, Elektroingenieur aus Rorai Grande, war eine der prägenden Figuren der Wasserkraftindustrie im Nordosten Italiens. Mit seinen Kollegen machte er die Kraft der friaulischen und venetischen Flüsse zu Strom für Städte und Fabriken. Zu seinen wichtigsten Werken zählen die Anlagen am Cellina und der Komplex Piave-Santa Croce.",
        "Er wurde am 14. April 1867 in Rorai Grande geboren. Sein Vater, technischer Leiter der Weberei von Rorai, starb früh, und Antonio konnte mit Stipendien weiterstudieren. Er besuchte das Technische Institut in Venedig und danach das Politecnico di Milano, wo er 1889 sein Diplom in Elektrotechnik machte.",
        "Seine Laufbahn begann bei den Strade Ferrate Meridionali, an der Bahnstrecke Barletta-Spinazzola. Die Elektrizität holte ihn nach Friaul zurück. 1900 stieg er in das Projekt ein, die Wasser des Cellina zu nutzen, getragen von Unternehmern aus Pordenone und venezianischen Geldgebern, aus dem die Società Cellina hervorging. Pitter übernahm die technische und elektrotechnische Leitung und arbeitete mit dem Ingenieur Aristide Zenari zusammen, seinem Schwager, der für die Wasserbauten zuständig war.",
        "Gemeinsam wirkten sie am Kraftwerk Malnisio mit, das 1905 in Betrieb ging. Seine Leitung brachte den Strom über rund 87 Kilometer nach Venedig. Im September desselben Jahres erreichte der in Malnisio erzeugte Strom die Stadt, auch den Markusplatz. Für die damalige Zeit war das eine außergewöhnliche Leistung, und es ermöglichte, weniger auf Wärmekraftwerke zurückzugreifen.",
        "1906 wurde Pitter Generaldirektor der Società Cellina und arbeitete mit Unternehmern wie Nicolò Papadopoli und Giuseppe Volpi di Misurata zusammen, einer Schlüsselfigur bei der Gründung der SADE. Es folgte das Projekt Piave-Santa Croce. Pitter erkannte, dass der Santa-Croce-See als Speicher dienen und das Wasserangebot über das Jahr ausgleichen konnte. Das System verband die industrielle Stromerzeugung mit den Bedürfnissen von Landwirtschaft und Bewässerung. Der Krieg unterbrach die Arbeiten, die in den zwanziger Jahren nach und nach fertiggestellt wurden.",
        "Er hatte wichtige Ämter in der Elektrizitätswirtschaft und in der Wissenschaft: Geschäftsführer der Società Idroelettrica Veneta, Mitglied des CNR und Präsident der Sektion Venedig der Associazione Elettrotecnica Italiana. Er starb 1936 in Venedig. Zwei Jahre später benannte die SADE das Kraftwerk Malnisio nach ihm. Pordenone widmete ihm 1991 eine Straße.",
    ],
    "sl": [
        "Antonio Pitter, elektrotehnični inženir iz Rorai Grande, je bil eden od protagonistov hidroelektrične industrije v severovzhodni Italiji. S sodelavci je moč furlanskih in beneških rek spremenil v energijo za mesta in tovarne. Med njegovimi najpomembnejšimi deli so objekti na reki Cellina in kompleks Piave-Santa Croce.",
        "Rodil se je 14. aprila 1867 v Rorai Grande. Oče, tehnični direktor tkalnice v Rorai, je zgodaj umrl, Antonio pa je študij nadaljeval s štipendijami. Obiskoval je tehnični zavod v Benetkah, nato Politecnico di Milano, kjer je leta 1889 diplomiral iz elektrotehnike.",
        "Kariero je začel pri družbi Strade Ferrate Meridionali, na železniški progi Barletta-Spinazzola. V Furlanijo ga je vrnila elektrika. Leta 1900 se je vključil v projekt izkoriščanja voda reke Cellina, ki so ga podprli podjetniki iz Pordenona in beneški financerji in iz katerega je nastala Società Cellina. Pitter je prevzel tehnično in elektrotehnično vodenje ter sodeloval z inženirjem Aristidom Zenarijem, svojim svakom, ki je skrbel za hidravlična dela.",
        "Skupaj sta sodelovala pri hidroelektrarni Malnisio, ki je začela delovati leta 1905. Njen daljnovod je elektriko prenašal do Benetk na razdalji okoli 87 kilometrov. Septembra tistega leta je v Malnisiu proizvedena elektrika dosegla mesto, tudi Markov trg. Za tisti čas je bil to izjemen dosežek, ki je omogočil manjšo uporabo termoelektrarn.",
        "Leta 1906 je Pitter postal generalni direktor družbe Società Cellina in sodeloval s podjetniki, kot sta Nicolò Papadopoli in Giuseppe Volpi di Misurata, ključna osebnost ob nastanku družbe SADE. Sledil je projekt Piave-Santa Croce. Pitter je spoznal, da lahko jezero Santa Croce služi kot zbiralnik in čez leto izravna razpoložljivo vodo. Sistem je povezal industrijsko proizvodnjo energije s potrebami kmetijstva in namakanja. Vojna je dela prekinila, dokončana pa so bila postopoma v dvajsetih letih prejšnjega stoletja.",
        "Opravljal je pomembne naloge v elektroenergetiki in znanosti: bil je izvršni direktor družbe Società Idroelettrica Veneta, član CNR in predsednik beneške sekcije združenja Associazione Elettrotecnica Italiana. Umrl je leta 1936 v Benetkah. Dve leti pozneje je SADE po njem poimenovala hidroelektrarno Malnisio. Pordenone mu je leta 1991 posvetil ulico.",
    ],
}
ALT = {
    "it": "Fotografia d'epoca in bianco e nero di Antonio Pitter in piedi, con cappello, barba e baffi grigi e un lungo cappotto scuro a doppiopetto, una mano guantata sul petto",
    "en": "Black-and-white period photograph of Antonio Pitter standing in a hat and a long dark double-breasted coat, with a grey beard and moustache and a gloved hand on his chest",
    "de": "Historisches Schwarz-Weiß-Foto von Antonio Pitter, stehend, mit Hut, grauem Bart und Schnurrbart und langem dunklem zweireihigem Mantel, eine behandschuhte Hand auf der Brust",
    "sl": "Starinska črno-bela fotografija Antonia Pitterja, ki stoji s klobukom, sivo brado in brki ter v dolgem temnem dvovrstnem plašču, z rokavico na prsih",
}
ZOOM = {
    "it": "Apri la foto a grandezza intera (si apre in una nuova scheda)",
    "en": "Open the photo full size (opens in a new tab)",
    "de": "Foto in voller Größe öffnen (öffnet in neuem Tab)",
    "sl": "Odpri fotografijo v polni velikosti (odpre se v novem zavihku)",
}
SOURCES = [
    {"name": "Comune di Pordenone – Villa Pitter (scheda)",
     "url": "https://www.comune.pordenone.it/api/it/citta/scopri/architetture-del-900/02/1925_1934_ing-antonio-pitter_arch-domenico-rupolo_villa-pitter.pdf"},
    {"name": "Bertolazzi et al. – Friuli powerplants, TEMA 7(2), 2021",
     "url": "https://research.unipd.it/retrieve/e14fb26f-88ce-3de1-e053-1705fe0ac030/2021_Bertolazzi%20et%20al_Friuli%20powerplants_TEMA.pdf"},
]
person = {
    "id": "pitter", "name": "Antonio Pitter", "group": "scientists", "featured": True,
    "bio": {k: "\n\n".join(v) for k, v in STORY.items()},
    "photo": {"src": "/letterati/pitter-antonio.webp?v=10", "w": 620, "h": 1180, "alt": ALT, "zoom": ZOOM},
    "sources": SOURCES,
}

# ---------------------------------------------------------------- foto + scheda (dopo Silvia Zenari)
b = base64.b64encode((ROOT / "assets/site/pitter-antonio.webp").read_bytes()).decode()
rep("const __LIT_IMG = {", 'const __LIT_IMG = {"pitter-antonio": "%s", ' % b, "foto")
rep('{ id: "great-complotto", name: "The Great Complotto"',
    json.dumps(person, ensure_ascii=True) + ', { id: "great-complotto", name: "The Great Complotto"', "scheda")

# ---------------------------------------------------------------- SEO: descrizione e dati strutturati
DESC = {
    "it": "Storia, volti e luoghi di Pordenone: il pittore Il Pordenone, il beato Odorico, i cotonifici, la Zanussi e l'ingegner Pitter, che portò l'elettricità a Venezia.",
    "en": "History, people and places of Pordenone: the painter Il Pordenone, Blessed Odoric, Zanussi and engineer Antonio Pitter, who sent electricity to Venice.",
    "de": "Geschichte, Gesichter und Orte Pordenones: Il Pordenone, der selige Odorico, Zanussi und Ingenieur Antonio Pitter, der Venedig mit Strom versorgte.",
    "sl": "Zgodovina, obrazi in kraji Pordenona: slikar Il Pordenone, blaženi Odorik, Zanussi in inženir Antonio Pitter, ki je v Benetke pripeljal elektriko.",
}
rep("const __SF_DESC = {\n", "const __SF_DESC = {\n  discover: %s,\n" % json.dumps(DESC, ensure_ascii=False), "desc discover", both=True)
rep("const __SF_LIST = {",
    'const __SF_PITTER = { it: "Ingegnere elettrotecnico", en: "Electrical engineer", de: "Elektroingenieur", sl: "Elektrotehnični inženir" };\nconst __SF_LIST = {',
    "job title", both=True)
rep("  return head;\n}\nfunction __sfHtml(",
    '  if (page.key === "discover") {\n'
    '    const who = { "@context": "https://schema.org", "@type": "Person", "@id": url + "#antonio-pitter", name: "Antonio Pitter", jobTitle: __SF_PITTER[page.lang], birthDate: "1867-04-14", birthPlace: { "@type": "Place", name: "Rorai Grande, Pordenone" }, deathDate: "1936", deathPlace: { "@type": "Place", name: "Venezia" }, alumniOf: { "@type": "CollegeOrUniversity", name: "Politecnico di Milano" }, image: __SM_BASE + "/letterati/pitter-antonio.webp?v=10", url: url + "#person-pitter", mainEntityOfPage: url };\n'
    '    head += \'<script type="application/ld+json">\' + JSON.stringify(who).replace(/</g, "\\\\u003c") + "</script>";\n'
    "  }\n"
    "  return head;\n}\nfunction __sfHtml(",
    "person ld", both=True)

# ---------------------------------------------------------------- build id
import re
m = re.search(r'const __BUILD_ID = "(\d+)";', s)
if not m: sys.exit("BUILD_ID non trovato")
rep(m.group(0), 'const __BUILD_ID = "%d";' % (int(m.group(1)) + 1), "build id")

SRC.write_text(s, encoding="utf8"); SEO.write_text(seo, encoding="utf8"); print("OK")
