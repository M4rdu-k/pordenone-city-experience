#!/usr/bin/env python3
"""Itinerari: foto CC con autore/licenza, 17esimo itinerario (acque, alba/tramonto) e guide/associazioni.

- Galleria di foto sopra il Planner (/itineraries) e nella home (sezione "Percorsi"), renderizzata dal server:
  il Planner e' un componente client compilato altrove, non si tocca il suo HTML (errore #418).
- Registro foto (3 copie del modulo 50349): nuove foto con licenza, autore e pagina Commons.
- Itinerario 17 in it/en/de/sl: quattro soste in citta' (Planner) + sezione "Fuori citta'" con
  Risorgive del Vinchiaruzzo, Gorgazzo e Lago di Barcis, e l'elenco di guide e associazioni.
- Testo "Tre percorsi culturali..." corretto in tutte le lingue.
Eseguire dalla radice del repo."""
import hashlib, json, pathlib, re, subprocess, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")


def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old))
    s = s.replace(old, new)


def T(it, en, de, sl):
    return {"it": it, "en": en, "de": de, "sl": sl}


# ------------------------------------------------------------------ foto (metadati verificati su Commons il 2026-12-07)
CC = {
    "by-sa4": "https://creativecommons.org/licenses/by-sa/4.0",
    "by-sa3": "https://creativecommons.org/licenses/by-sa/3.0",
    "by-sa2": "https://creativecommons.org/licenses/by-sa/2.0",
    "by4": "https://creativecommons.org/licenses/by/4.0",
    "pd": "",
}
# id registro: (file Commons, larghezza, altezza, licenza, chiave licenza, autore)
NEW = {
    "paff-interno": ("Interno del PAFF!.jpg", 3968, 1984, "CC BY-SA 4.0", "by-sa4", "Giuliodevita"),
    "villa-romana-torre": ("Rovine Villa Romana di Torre 01.jpg", 6000, 4000, "CC BY-SA 4.0", "by-sa4", "Ilariafilippin"),
    "palazzo-ricchieri": ("4321PordenonePalRicchieri.JPG", 1280, 960, "CC BY-SA 4.0", "by-sa4", "Geobia"),
    "biblioteca-seminario": ("Biblioteca del Seminario di Pordenone.jpg", 5616, 3744, "CC BY-SA 4.0", "by-sa4", "Rakolnikov"),
    "palazzo-fumetto": ("Palazzo Arti Fumetto Friuli di Pordenone.jpg", 3769, 1346, "CC BY-SA 4.0", "by-sa4", "Giuliodevita"),
    "casa-balilla": ("Pordenone - Casa dei Balilla.jpg", 2576, 1932, "CC BY-SA 3.0", "by-sa3", "Pasquin Simone"),
    "lago-burida": ("4347-Pordenone, Lago Burida.jpg", 4198, 2797, "CC BY-SA 4.0", "by-sa4", "C. Wladi"),
    "trinita": ("Pordenone - Chiesa della Santissima Trinità da Via San Marco.JPG", 2816, 2112, "Public domain", "pd", "Godromil"),
    "storia-naturale": ("Pordenone - Museo Civico di Storia Naturale.JPG", 2816, 2112, "Public domain", "pd", "Godromil"),
    "frico": ("Fricoafriulidoc.jpg", 2503, 1589, "CC BY-SA 3.0", "by-sa3", "Dorothy61n1"),
    "cotonificio-1996": ("Pordenone, 14 marzo 1996 03.jpg", 4320, 2880, "CC BY-SA 4.0", "by-sa4", "L'Ospite Inatteso"),
    "concerto-2011": ("Pordenone 2011 Maud Nelissen and trio.jpg", 4000, 3000, "CC BY-SA 2.0", "by-sa2", "Luke McKernan"),
    "gorgazzo": ("Sorgente del Gorgazzo 02.jpg", 2560, 1440, "CC BY-SA 4.0", "by-sa4", "Holapaco77"),
    "vinchiaruzzo": ("Risorgive del Vinchiaruzzo (Cordenons) - Corso d'acqua 1A.jpg", 6000, 4000, "CC BY 4.0", "by4", "Stefano Travasci"),
    "barcis": ("Lago di Barcis 02.jpg", 2329, 1601, "CC BY-SA 4.0", "by-sa4", "Marchetto da Trieste"),
}
ENC_SAFE = "_.,()'-"


def wc(name):
    n = name.replace(" ", "_")
    h = hashlib.md5(n.encode()).hexdigest()
    q = urllib.parse.quote(n, safe=ENC_SAFE)
    return h[0], h[:2], q


def srcset(name, w):
    a, b, q = wc(name)
    sset = {960: f"/img/wc/thumb/{a}/{a}{b[1]}/{q}/960px-{q}"}
    if w >= 1920:
        sset[1920] = f"/img/wc/thumb/{a}/{a}{b[1]}/{q}/1920px-{q}"
        sset[1280] = f"/img/wc/thumb/{a}/{a}{b[1]}/{q}/1280px-{q}"
        sset[w] = f"/img/wc/{a}/{a}{b[1]}/{q}"
    else:
        sset[w] = f"/img/wc/{a}/{a}{b[1]}/{q}"
    return dict(sorted(sset.items()))


def page(name):
    return "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(name.replace(" ", "_"), safe="_.,()'-:!")


# alt (descrizione dell'immagine) e didascalia breve in 4 lingue
ALT = {
    "palazzo-comunale": T("La Loggia del Palazzo Comunale di Pordenone", "The Loggia of Pordenone town hall", "Die Loggia des Rathauses von Pordenone", "Loža mestne hiše v Pordenonu"),
    "noncello": T("Il fiume Noncello a Pordenone, con il ponte", "The Noncello river in Pordenone, with the bridge", "Der Fluss Noncello in Pordenone mit der Brücke", "Reka Noncello v Pordenonu z mostom"),
    "paff-interno": T("Visitatori davanti a una grande immagine nelle sale del PAFF!, il Palazzo Arti Fumetto Friuli", "Visitors in front of a large image inside PAFF!, the Palazzo Arti Fumetto Friuli", "Besucher vor einem großformatigen Bild im PAFF!, dem Palazzo Arti Fumetto Friuli", "Obiskovalci pred veliko sliko v PAFF!, Palazzo Arti Fumetto Friuli"),
    "villa-romana-torre": T("I resti della villa romana di Torre, a Pordenone", "The remains of the Roman villa of Torre, in Pordenone", "Die Überreste der römischen Villa von Torre in Pordenone", "Ostanki rimske vile v Torreju v Pordenonu"),
    "palazzo-ricchieri": T("Il porticato di Palazzo Ricchieri sul Corso, con il campanile alle spalle", "The arcade of Palazzo Ricchieri on the Corso, with the bell tower behind", "Die Arkaden des Palazzo Ricchieri am Corso, dahinter der Glockenturm", "Arkade Palazzo Ricchieri na Corsu z zvonikom v ozadju"),
    "biblioteca-seminario": T("L'edificio del Seminario diocesano di Pordenone, che ospita la biblioteca", "The Diocesan Seminary building in Pordenone, home of the library", "Das Gebäude des Diözesanseminars in Pordenone, Sitz der Bibliothek", "Stavba škofijskega semenišča v Pordenonu, kjer je knjižnica"),
    "palazzo-fumetto": T("Il Palazzo Arti Fumetto Friuli (PAFF!) con il suo parco", "The Palazzo Arti Fumetto Friuli (PAFF!) and its park", "Der Palazzo Arti Fumetto Friuli (PAFF!) mit seinem Park", "Palazzo Arti Fumetto Friuli (PAFF!) in njegov park"),
    "casa-balilla": T("L'ex Casa dei Balilla a Pordenone", "The former Casa dei Balilla in Pordenone", "Die ehemalige Casa dei Balilla in Pordenone", "Nekdanja Casa dei Balilla v Pordenonu"),
    "lago-burida": T("Il Lago della Burida con i riflessi sull'acqua e le montagne in lontananza", "Lake Burida with reflections on the water and mountains in the distance", "Der Burida-See mit Spiegelungen im Wasser und Bergen in der Ferne", "Jezero Burida z odsevi v vodi in gorami v daljavi"),
    "trinita": T("Via San Marco a Pordenone con la chiesa della Santissima Trinità in fondo", "Via San Marco in Pordenone with the church of the Santissima Trinità at the end", "Die Via San Marco in Pordenone mit der Kirche Santissima Trinità am Ende", "Via San Marco v Pordenonu s cerkvijo Santissima Trinità na koncu"),
    "storia-naturale": T("Il mammut ricostruito nel Museo Civico di Storia Naturale", "The reconstructed mammoth in the Civic Museum of Natural History", "Das rekonstruierte Mammut im Städtischen Naturkundemuseum", "Rekonstruirani mamut v Mestnem naravoslovnem muzeju"),
    "frico": T("Frico, piatto tradizionale friulano", "Frico, a traditional dish of Friuli", "Frico, ein traditionelles Gericht aus dem Friaul", "Frico, tradicionalna furlanska jed"),
    "duomo": T("Il Duomo di San Marco e il campanile", "The Cathedral of San Marco and its bell tower", "Der Dom San Marco mit dem Glockenturm", "Stolnica sv. Marka z zvonikom"),
    "cotonificio-1996": T("L'interno dismesso di un ex cotonificio, con pilastri e volte a fungo (foto in bianco e nero, 1996)", "The disused interior of a former cotton mill, with mushroom columns and vaults (black-and-white photo, 1996)", "Das stillgelegte Innere einer ehemaligen Baumwollspinnerei mit Pilzstützen und Gewölben (Schwarzweißfoto, 1996)", "Opuščena notranjost nekdanje tekstilne tovarne z gobastimi stebri in oboki (črno-bela fotografija, 1996)"),
    "concerto-2011": T("Un percussionista e una pianista durante un concerto a Pordenone, 2011", "A percussionist and a pianist during a concert in Pordenone, 2011", "Ein Schlagzeuger und eine Pianistin bei einem Konzert in Pordenone, 2011", "Tolkalec in pianistka med koncertom v Pordenonu, 2011"),
    "gorgazzo": T("L'acqua turchese della sorgente del Gorgazzo, ai piedi di una parete rocciosa, a Polcenigo", "The turquoise water of the Gorgazzo spring at the foot of a rock wall, in Polcenigo", "Das türkisfarbene Wasser der Gorgazzo-Quelle am Fuß einer Felswand in Polcenigo", "Turkizna voda izvira Gorgazzo ob vznožju skalne stene v Polcenigu"),
    "vinchiaruzzo": T("Un corso d'acqua di risorgiva alle Risorgive del Vinchiaruzzo, a Cordenons", "A spring-fed stream in the Risorgive del Vinchiaruzzo wetlands, Cordenons", "Ein Quellbach in den Risorgive del Vinchiaruzzo bei Cordenons", "Izvirski potok v mokriščih Risorgive del Vinchiaruzzo, Cordenons"),
    "barcis": T("Il Lago di Barcis circondato dalle montagne", "Lake Barcis surrounded by mountains", "Der Barcis-See, umgeben von Bergen", "Jezero Barcis, obdano z gorami"),
}

# itinerario -> (id foto, numero, titolo breve)
ITEMS = [
    ("rinascimentale", "01", "palazzo-comunale", T("Pordenone rinascimentale", "Renaissance Pordenone", "Pordenone der Renaissance", "Renesančni Pordenone")),
    ("noncello", "02", "noncello", T("Pordenone e il Noncello", "Pordenone and the Noncello", "Pordenone und der Noncello", "Pordenone in Noncello")),
    ("contemporanea", "03", "paff-interno", T("Pordenone contemporanea", "Contemporary Pordenone", "Zeitgenössisches Pordenone", "Sodobni Pordenone")),
    ("torre", "04", "villa-romana-torre", T("Il quartiere di Torre", "The Torre district", "Das Viertel Torre", "Četrt Torre")),
    ("romana-medievale", "05", "palazzo-ricchieri", T("Romana e medievale", "Roman and medieval", "Römisch und mittelalterlich", "Rimski in srednjeveški")),
    ("letteraria", "06", "biblioteca-seminario", T("Pordenone letteraria", "Literary Pordenone", "Literarisches Pordenone", "Literarni Pordenone")),
    ("fumetto", "07", "palazzo-fumetto", T("Pordenone del fumetto", "Comics Pordenone", "Pordenone und der Comic", "Pordenone stripa")),
    ("architettura-moderna", "08", "casa-balilla", T("Architettura moderna", "Modern architecture", "Moderne Architektur", "Moderna arhitektura")),
    ("parchi-giardini", "10", "lago-burida", T("Parchi e giardini", "Parks and gardens", "Parks und Gärten", "Parki in vrtovi")),
    ("chiese", "11", "trinita", T("Chiese e arte sacra", "Churches and sacred art", "Kirchen und sakrale Kunst", "Cerkve in sakralna umetnost")),
    ("famiglie", "12", "storia-naturale", T("Pordenone per famiglie", "Pordenone for families", "Pordenone für Familien", "Pordenone za družine")),
    ("gastronomica", "13", "frico", T("Caffè, dolci e osterie", "Coffee, sweets and osterie", "Kaffee, Süßes und Osterien", "Kava, sladice in gostilne")),
    ("fotografica", "14", "duomo", T("Luce, riflessi e facciate", "Light, reflections and façades", "Licht, Spiegelungen und Fassaden", "Svetloba, odsevi in fasade")),
    ("industriale", "15", "cotonificio-1996", T("Industria e lavoro", "Industry and work", "Industrie und Arbeit", "Industrija in delo")),
    ("by-night", "16", "concerto-2011", T("Pordenone by night", "Pordenone by night", "Pordenone by night", "Pordenone by night")),
    ("acque-alba-tramonto", "17", "gorgazzo", T("Acque all'alba e al tramonto", "Waters at dawn and dusk", "Gewässer bei Sonnenauf- und -untergang", "Vode ob zori in ob sončnem zahodu")),
]
# nessuna foto CC adatta trovata per "09 street-art": resta senza foto (niente immagini non verificate)

# ------------------------------------------------------------------ foto esistenti nel registro (stessi dati, letti dal Worker)
raw = subprocess.run(
    ["node", "-e", r"""
const L=require('fs').readFileSync(process.argv[1],'utf8').split('\n');
const l=L.find(x=>x.includes('b.exports = { hero: { id: "hero"'));
const i=l.indexOf('{'); const o=eval('('+l.slice(i).replace(/;\s*$/,'')+')');
console.log(JSON.stringify(o));""", str(W)], capture_output=True, text=True, check=True).stdout
EXIST = json.loads(raw)


def photo_obj(pid):
    """oggetto compatto per la galleria: s=srcset 960/1280, w,h, l=licenza, lu=url licenza, a=autore, pg=pagina"""
    if pid in EXIST:
        e = EXIST[pid]
        ss = {k: v for k, v in e["srcset"].items() if int(k) in (960, 1280, 1920)}
        if len(ss) < 2:  # solo 960 e originale piccolo: usa originale come seconda
            ss = dict(e["srcset"])
        if "1280" not in ss and "1920" in ss:
            ss["1280"] = ss["1920"].replace("/1920px-", "/1280px-")
            ss.pop("1920", None)
        return {"s": {int(k): v for k, v in ss.items()}, "w": e["width"], "h": e["height"], "l": e["license"],
                "lu": e["licenseUrl"], "a": e["artist"].replace("_", " "), "pg": e["page"]}
    f, w, h, lic, lk, art = NEW[pid]
    ss = srcset(f, w)
    ss = {k: v for k, v in ss.items() if k in (960, 1280) or k == w}
    if w >= 1920:
        ss = {k: v for k, v in ss.items() if k in (960, 1280)}
    return {"s": ss, "w": w, "h": h, "l": lic, "lu": CC[lk], "a": art, "pg": page(f)}


items = {}
for iid, num, pid, title in ITEMS:
    items[iid] = {"n": num, "t": title, "alt": ALT[pid], "p": photo_obj(pid)}
extra = {pid: {"alt": ALT[pid], "p": photo_obj(pid)} for pid in ("vinchiaruzzo", "barcis")}

# ------------------------------------------------------------------ testi interfaccia
UI = {
    "eyebrow": T("Fotografie", "Photographs", "Fotografien", "Fotografije"),
    "title": T("Gli itinerari a colpo d'occhio", "The routes at a glance", "Die Routen auf einen Blick", "Poti na prvi pogled"),
    "lead": T(
        "Fotografie di Pordenone con licenza Creative Commons o di pubblico dominio, da Wikimedia Commons. Autore e licenza sono sempre indicati sotto l'immagine.",
        "Photographs of Pordenone under a Creative Commons licence or in the public domain, from Wikimedia Commons. Author and licence are always shown under the picture.",
        "Fotos von Pordenone unter Creative-Commons-Lizenz oder gemeinfrei, von Wikimedia Commons. Urheber und Lizenz stehen immer unter dem Bild.",
        "Fotografije Pordenona s Creative Commons licenco ali v javni lasti, z Wikimedia Commons. Avtor in licenca sta vedno navedena pod sliko."),
    "photo": T("Foto", "Photo", "Foto", "Foto"),
    "newTab": T("(si apre in una nuova scheda)", "(opens in a new tab)", "(öffnet in neuem Tab)", "(odpre se v novem zavihku)"),
    "goTo": T("Vai all'itinerario", "Go to the itinerary", "Zur Route", "Na pot"),
    "farEyebrow": T("Itinerario 17", "Itinerary 17", "Route 17", "Pot 17"),
    "farTitle": T("Fuori città: sorgenti, risorgive e laghi della provincia", "Beyond the city: springs, wetlands and lakes of the province", "Vor den Toren der Stadt: Quellen, Feuchtgebiete und Seen der Provinz", "Zunaj mesta: izviri, mokrišča in jezera pokrajine"),
    "farLead": T(
        "Tre uscite in auto o in bici dal centro di Pordenone, tutte con acqua e riflessi. Alba e tramonto cambiano ogni giorno: controlla gli orari della data scelta e arriva con mezz'ora di anticipo. In valle e nella forra la luce diretta può arrivare più tardi e finire prima.",
        "Three trips from central Pordenone, by car or bike, all with water and reflections. Sunrise and sunset change every day: check the times for your date and arrive half an hour early. In valleys and gorges direct light can arrive later and fade earlier.",
        "Drei Ausflüge ab dem Zentrum von Pordenone, mit Auto oder Rad, alle mit Wasser und Spiegelungen. Sonnenauf- und -untergang ändern sich täglich: Prüfen Sie die Zeiten für Ihr Datum und planen Sie eine halbe Stunde Vorlauf ein. In Tälern und Schluchten kann das direkte Licht später kommen und früher enden.",
        "Trije izleti iz središča Pordenona, z avtom ali kolesom, vsi z vodo in odsevi. Sončni vzhod in zahod se spreminjata vsak dan: preverite čas za svoj datum in pridite pol ure prej. V dolinah in soteskah se lahko neposredna svetloba pojavi pozneje in izgine prej."),
    "map": T("Apri su OpenStreetMap", "Open on OpenStreetMap", "In OpenStreetMap öffnen", "Odpri v OpenStreetMap"),
    "info": T("Scheda informativa", "Information page", "Informationsseite", "Informacijska stran"),
    "tipsTitle": T("Consigli per scattare", "Tips for shooting", "Tipps zum Fotografieren", "Nasveti za fotografiranje"),
    "tips": [
        T("Arriva in anticipo: la luce migliore dura pochi minuti.", "Arrive early: the best light lasts only a few minutes.", "Kommen Sie früh: das beste Licht dauert nur wenige Minuten.", "Pridite zgodaj: najlepša svetloba traja le nekaj minut."),
        T("Metti l'obiettivo vicino alla superficie dell'acqua per valorizzare i riflessi.", "Keep the lens close to the water surface to make the most of reflections.", "Halten Sie das Objektiv nah an der Wasseroberfläche, um Spiegelungen zu betonen.", "Objektiv držite blizu vodne gladine, da poudarite odseve."),
        T("Rispetta le aree protette e i sentieri, non entrare nei corsi d'acqua e verifica meteo e accessi prima di partire.", "Respect protected areas and trails, do not wade into streams, and check weather and access before leaving.", "Respektieren Sie Schutzgebiete und Wege, steigen Sie nicht in Gewässer und prüfen Sie Wetter und Zugänge vor der Abfahrt.", "Spoštujte zavarovana območja in poti, ne vstopajte v vodotoke ter pred odhodom preverite vreme in dostope."),
    ],
    "guidesTitle": T("Guide e associazioni di riferimento", "Guides and associations", "Führer und Vereine", "Vodniki in društva"),
    "guidesLead": T(
        "Per uscite accompagnate e informazioni aggiornate rivolgiti direttamente a questi enti. Elenco indicativo, non esaustivo e non commerciale: contatti, prezzi e disponibilità vanno verificati con ciascuna organizzazione.",
        "For guided outings and up-to-date information, contact these bodies directly. The list is indicative, not exhaustive and not commercial: contacts, prices and availability must be checked with each organisation.",
        "Für geführte Ausflüge und aktuelle Informationen wenden Sie sich direkt an diese Stellen. Die Liste ist unverbindlich, nicht vollständig und nicht kommerziell: Kontakte, Preise und Verfügbarkeit bitte bei jeder Organisation prüfen.",
        "Za vodene izlete in aktualne informacije se obrnite neposredno na te organizacije. Seznam je okviren, ni izčrpen in ni komercialen: stike, cene in razpoložljivost preverite pri posamezni organizaciji."),
    "visit": T("Sito web", "Website", "Webseite", "Spletna stran"),
}

FAR = [
    {
        "id": "vinchiaruzzo", "name": T("Risorgive del Vinchiaruzzo", "Risorgive del Vinchiaruzzo", "Risorgive del Vinchiaruzzo", "Risorgive del Vinchiaruzzo"),
        "where": T("Cordenons", "Cordenons", "Cordenons", "Cordenons"),
        "text": T(
            "Zona umida di risorgiva tra i boschi, con canali e pozze d'acqua bassa; è area Natura 2000 e vi si osservano aironi e picchi. Con la luce bassa i canali e la vegetazione palustre danno riflessi e contrasti.",
            "A spring-fed wetland among woods, with channels and shallow pools; it is a Natura 2000 area where herons and woodpeckers can be seen. In low light the channels and marsh vegetation give reflections and contrast.",
            "Ein Quellfeuchtgebiet zwischen Wäldern mit Kanälen und flachen Tümpeln; es ist ein Natura-2000-Gebiet, in dem Reiher und Spechte zu beobachten sind. Im tiefen Licht ergeben Kanäle und Sumpfvegetation Spiegelungen und Kontraste.",
            "Izvirsko mokrišče med gozdovi s kanali in plitvimi tolmuni; je območje Natura 2000, kjer opazujemo čaplje in žolne. Pri nizki svetlobi kanali in močvirna vegetacija ponujajo odseve in kontraste."),
        "lat": 45.9853, "lon": 12.7342,
        "info": "https://pordenonewithlove.it/en/cosa-fare/nature/waters/risorgive-del-vinchiaruzzo",
    },
    {
        "id": "gorgazzo", "name": T("Sorgente del Gorgazzo", "Gorgazzo spring", "Gorgazzo-Quelle", "Izvir Gorgazzo"),
        "where": T("Polcenigo", "Polcenigo", "Polcenigo", "Polcenigo"),
        "text": T(
            "Piccolo lago turchese a ridosso di una parete rocciosa, alimentato da un profondo sifone carsico: da qui nasce il torrente Gorgazzo. Si arriva a piedi dal parcheggio nella frazione di Gorgazzo, a circa un chilometro da Polcenigo.",
            "A small turquoise lake against a rock wall, fed by a deep karst siphon: the Gorgazzo stream rises here. You walk in from the car park in the village of Gorgazzo, about a kilometre from Polcenigo.",
            "Ein kleiner türkisfarbener See an einer Felswand, gespeist von einem tiefen Karstsiphon: Hier entspringt der Bach Gorgazzo. Man geht vom Parkplatz im Ort Gorgazzo zu Fuß, etwa einen Kilometer von Polcenigo entfernt.",
            "Majhno turkizno jezero ob skalni steni, ki ga napaja globok kraški sifon: tu izvira potok Gorgazzo. Do njega pridete peš s parkirišča v vasi Gorgazzo, približno kilometer od Polcenigo."),
        "lat": 46.040165, "lon": 12.496618,
        "info": "https://www.turismofvg.it/en/2018/08/31/the-enchanting-waters-of-the-gorgazzo-spring",
    },
    {
        "id": "barcis", "name": T("Lago di Barcis e Forra del Cellina", "Lake Barcis and the Cellina Gorge", "Barcis-See und Cellina-Schlucht", "Jezero Barcis in soteska Cellina"),
        "where": T("Barcis", "Barcis", "Barcis", "Barcis"),
        "text": T(
            "Lago ai piedi delle Dolomiti Friulane, nel Parco Naturale. Poco oltre c'è la Riserva Forra del Cellina (304 ettari), con centro visite a Ponte Antoi e un anello facile intorno al lago. La Vecchia Strada della Valcellina è ad accesso ciclo-pedonale controllato e può essere chiusa: verifica con il Parco prima di partire.",
            "A lake at the foot of the Friulian Dolomites, in the Nature Park. Just beyond lies the Cellina Gorge Reserve (304 hectares), with a visitor centre at Ponte Antoi and an easy loop round the lake. The Old Valcellina Road has controlled foot-and-bike access and may be closed: check with the Park before you go.",
            "Ein See am Fuß der Friulaner Dolomiten im Naturpark. Gleich dahinter liegt das Reservat Cellina-Schlucht (304 Hektar) mit Besucherzentrum bei Ponte Antoi und einem leichten Rundweg um den See. Die Alte Valcellina-Straße hat kontrollierten Fuß- und Radzugang und kann gesperrt sein: Fragen Sie vor der Abfahrt beim Park nach.",
            "Jezero ob vznožju Furlanskih Dolomitov v naravnem parku. Malo naprej je rezervat Soteska Cellina (304 hektarov) z obiskovalnim središčem pri Ponte Antoi in lahkim krogom okoli jezera. Stara cesta Valcellina ima nadzorovan dostop za pešce in kolesarje in je lahko zaprta: pred odhodom preverite pri parku."),
        "lat": 46.188506, "lon": 12.565269,
        "info": "https://www.parcodolomitifriulane.it/en/riserva-naturale-forra-del-cellina",
    },
]

GUIDES = [
    {"n": "Associazione Guide Turistiche del Friuli Venezia Giulia", "u": "https://www.turismofvg.it/en/249098/associazione-guide-turistiche-del-friuli-venezia-giulia",
     "r": T("Guide turistiche abilitate della regione: una delle associazioni più antiche d'Italia, fondata nel 1955 (sede a Trieste).",
            "Licensed tourist guides of the region: one of the oldest associations in Italy, founded in 1955 (based in Trieste).",
            "Staatlich geprüfte Fremdenführer der Region: einer der ältesten Vereine Italiens, 1955 gegründet (Sitz in Triest).",
            "Usposobljeni turistični vodniki regije: eno najstarejših društev v Italiji, ustanovljeno leta 1955 (sedež v Trstu).")},
    {"n": "AIGAE — Guide Ambientali Escursionistiche", "u": "https://www.aigae.org",
     "r": T("Associazione nazionale delle guide ambientali escursionistiche professioniste, attiva anche in Friuli Venezia Giulia.",
            "National association of professional environmental hiking guides, active in Friuli Venezia Giulia too.",
            "Nationaler Verband der beruflichen Natur- und Wanderführer, auch in Friaul-Julisch Venetien aktiv.",
            "Državno združenje poklicnih naravoslovnih vodnikov, dejavno tudi v Furlaniji - Julijski krajini.")},
    {"n": "Parco Naturale Dolomiti Friulane", "u": "https://www.parcodolomitifriulane.it",
     "r": T("Visite guidate ai centri visite e alla Riserva Forra del Cellina (centro visite a Ponte Antoi, Barcis).",
            "Guided visits to the visitor centres and the Cellina Gorge Reserve (visitor centre at Ponte Antoi, Barcis).",
            "Geführte Besuche in den Besucherzentren und im Reservat Cellina-Schlucht (Besucherzentrum bei Ponte Antoi, Barcis).",
            "Vodeni ogledi obiskovalnih središč in rezervata Soteska Cellina (središče pri Ponte Antoi, Barcis).")},
    {"n": "Collegio Regionale Guide Alpine del Friuli Venezia Giulia", "u": "https://www.guidealpinefriuliveneziagiulia.it",
     "r": T("Albo regionale di guide alpine, maestri di alpinismo e accompagnatori di media montagna.",
            "Regional register of mountain guides, mountaineering masters and mid-mountain escorts.",
            "Regionales Verzeichnis der Berg- und Skiführer und der Begleiter für mittlere Höhen.",
            "Regijski register gorskih vodnikov, mojstrov alpinizma in spremljevalcev v srednjem gorovju.")},
    {"n": "FIAB Pordenone Aruotalibera", "u": "https://www.aruotaliberapn.it",
     "r": T("Associazione ciclo-escursionistica di Pordenone (Via Udine 1/e): uscite in bici, anche serali, alcune aperte anche ai non soci.",
            "Pordenone cycling association (Via Udine 1/e): bike outings, some in the evening, some open to non-members too.",
            "Radwanderverein Pordenone (Via Udine 1/e): Radausflüge, teils abends, einige auch für Nichtmitglieder offen.",
            "Kolesarsko društvo Pordenone (Via Udine 1/e): izleti s kolesom, tudi zvečer, nekateri odprti tudi za nečlane.")},
    {"n": "FIAF Friuli — circoli fotografici", "u": "https://fiaf.net/friuli",
     "r": T("Federazione dei circoli fotografici del Friuli; in zona operano il Circolo Fotografico L'Obiettivo di Pordenone e il Circolo Fotografico La Finestra di Porcia.",
            "Federation of photo clubs in Friuli; locally active are the Circolo Fotografico L'Obiettivo in Pordenone and the Circolo Fotografico La Finestra in Porcia.",
            "Verband der Fotoclubs im Friaul; vor Ort aktiv sind der Circolo Fotografico L'Obiettivo in Pordenone und der Circolo Fotografico La Finestra in Porcia.",
            "Zveza fotografskih klubov v Furlaniji; v okolici delujeta Circolo Fotografico L'Obiettivo v Pordenonu in Circolo Fotografico La Finestra v Porciji.")},
    {"n": "Pordenone with love", "u": "https://pordenonewithlove.it",
     "r": T("Portale turistico del territorio pordenonese, con schede su Risorgive del Vinchiaruzzo, Gorgazzo e altre acque.",
            "Tourist portal of the Pordenone area, with pages on the Risorgive del Vinchiaruzzo, Gorgazzo and other waters.",
            "Tourismusportal der Region Pordenone mit Seiten zu Risorgive del Vinchiaruzzo, Gorgazzo und weiteren Gewässern.",
            "Turistični portal območja Pordenone s stranmi o Risorgive del Vinchiaruzzo, Gorgazzo in drugih vodah.")},
]

DATA = {
    "ui": UI, "items": items, "order": [i[0] for i in ITEMS],
    "home": ["rinascimentale", "noncello", "torre", "fumetto", "parchi-giardini", "by-night", "acque-alba-tramonto", "chiese"],
    "extra": extra, "far": FAR, "guides": GUIDES,
}

# ------------------------------------------------------------------ codice del Worker (funzioni lato server)
JS = r'''
// ==== Itinerari: foto CC, itinerario 17 (fuori citta') e guide/associazioni ====
const __IG = __DATA__;
const __IG_SIZES = "(min-width:1024px) 22vw, (min-width:640px) 45vw, 92vw";
function __igT(o, loc) { return o[loc] || o.en || o.it; }
function __igImg(jsx, e, loc, sizes) {
  const p = e.p, set = Object.entries(p.s).sort((a, b) => a[0] - b[0]);
  return jsx("img", { className: "ig-img", src: set[0][1], srcSet: set.map(([w, u]) => u + " " + w + "w").join(", "), sizes, alt: __igT(e.alt, loc), width: p.w, height: p.h, loading: "lazy", decoding: "async" });
}
function __igCred(jsx, jsxs, p, loc) {
  const u = __IG.ui, nt = " " + __igT(u.newTab, loc);
  return jsxs("figcaption", { className: "ig-cred", children: [__igT(u.photo, loc) + ": " + p.a + " · ", jsxs("a", { href: p.lu || p.pg, target: "_blank", rel: "noopener noreferrer", children: [p.l, jsx("span", { className: "pce-sr", children: nt })] }), " · ", jsxs("a", { href: p.pg, target: "_blank", rel: "noopener noreferrer", children: ["Wikimedia Commons", jsx("span", { className: "pce-sr", children: nt })] })] });
}
function __igGrid(jsx, jsxs, loc, ids, A, hrefOf) {
  return jsx("ul", { className: "ig-grid", children: ids.map((id) => {
    const e = __IG.items[id];
    return jsxs("li", { className: "ig-card", children: [
      jsxs("figure", { className: "ig-fig", children: [__igImg(jsx, e, loc, __IG_SIZES), jsx("span", { className: "ig-no font-display", "aria-hidden": true, children: e.n }), __igCred(jsx, jsxs, e.p, loc)] }),
      jsx("h3", { className: "ig-t font-display", children: jsxs(A, { href: hrefOf(id), children: [__igT(e.t, loc), jsx("span", { className: "pce-sr", children: " — " + __igT(__IG.ui.goTo, loc) })] }) })
    ] }, id);
  }) });
}
function __igPage(jsx, jsxs, loc) {
  const u = __IG.ui;
  return jsxs("section", { "aria-labelledby": "ig-title", className: "container-page ig", children: [
    jsxs("header", { className: "ig-head", children: [jsx("p", { className: "label text-gold-deep", children: __igT(u.eyebrow, loc) }), jsx("h2", { id: "ig-title", className: "font-display", children: __igT(u.title, loc) }), jsx("p", { className: "ig-lead", children: __igT(u.lead, loc) })] }),
    __igGrid(jsx, jsxs, loc, __IG.order, "a", (id) => "#itin-" + id)] });
}
function __igHome(jsx, jsxs, loc, A, lead, cta) {
  return jsxs("div", { className: "ig ig-home", children: [jsx("p", { className: "ig-lead", children: lead }), __igGrid(jsx, jsxs, loc, __IG.home, A, (id) => "/itineraries#itin-" + id), jsx("div", { className: "ig-cta", children: jsx(A, { href: "/itineraries", className: "btn btn-navy", children: cta }) })] });
}
function __igFar(jsx, jsxs, loc) {
  const u = __IG.ui, nt = " " + __igT(u.newTab, loc);
  const ext = (href, label) => jsxs("a", { href, target: "_blank", rel: "noopener noreferrer", children: [label, jsx("span", { className: "pce-sr", children: nt })] });
  return jsxs("section", { id: "acque-provincia", "aria-labelledby": "ig-far-title", className: "container-page ig ig-far", children: [
    jsxs("header", { className: "ig-head", children: [jsx("p", { className: "label text-gold-deep", children: __igT(u.farEyebrow, loc) }), jsx("h2", { id: "ig-far-title", className: "font-display", children: __igT(u.farTitle, loc) }), jsx("p", { className: "ig-lead", children: __igT(u.farLead, loc) })] }),
    jsx("ul", { className: "ig-grid", children: __IG.far.map((f) => {
      const e = f.id === "gorgazzo" ? __IG.items["acque-alba-tramonto"] : __IG.extra[f.id];
      return jsxs("li", { className: "ig-card", children: [
        jsxs("figure", { className: "ig-fig", children: [__igImg(jsx, e, loc, __IG_SIZES), __igCred(jsx, jsxs, e.p, loc)] }),
        jsxs("div", { className: "ig-body", children: [
          jsx("h3", { className: "ig-t font-display", children: __igT(f.name, loc) }),
          jsx("p", { className: "label text-gold-deep", children: __igT(f.where, loc) }),
          jsx("p", { children: __igT(f.text, loc) }),
          jsxs("p", { className: "ig-links", children: [ext(f.info, __igT(u.info, loc)), " · ", ext("https://www.openstreetmap.org/?mlat=" + f.lat + "&mlon=" + f.lon + "#map=15/" + f.lat + "/" + f.lon, __igT(u.map, loc))] })
        ] })
      ] }, f.id);
    }) }),
    jsxs("div", { className: "ig-cols", children: [
      jsxs("div", { children: [jsx("h3", { className: "ig-h3 font-display", children: __igT(u.tipsTitle, loc) }), jsx("ul", { className: "ig-list", children: u.tips.map((t, i) => jsx("li", { children: __igT(t, loc) }, i)) })] }),
      jsxs("div", { children: [jsx("h3", { className: "ig-h3 font-display", id: "ig-guides-title", children: __igT(u.guidesTitle, loc) }), jsx("p", { className: "ig-note", children: __igT(u.guidesLead, loc) }), jsx("ul", { className: "ig-list ig-guides", "aria-labelledby": "ig-guides-title", children: __IG.guides.map((g) => jsxs("li", { children: [ext(g.u, g.n), jsx("span", { className: "ig-role", children: __igT(g.r, loc) })] }, g.n)) })] })
    ] })
  ] });
}
// ==== fine itinerari foto ====
'''

CSS = (
    ".ig{padding-block:4rem}.ig-home{padding-block:0}"
    ".ig-head{max-width:46rem;margin-bottom:2rem}.ig-head h2{font-size:clamp(2rem,4vw,3rem);line-height:1.05;margin-top:.5rem}"
    ".ig-lead{margin-top:.75rem;max-width:46rem;color:var(--color-slate)}"
    ".ig-grid{display:grid;gap:1.25rem;grid-template-columns:repeat(auto-fill,minmax(min(100%,17rem),1fr));list-style:none;padding:0;margin:1.5rem 0 0}"
    ".ig-card{display:flex;flex-direction:column;background:#fff;border:1px solid rgba(12,22,33,.14)}"
    ".ig-fig{position:relative;margin:0}.ig-img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;background:#e9e2d3}"
    ".ig-no{position:absolute;left:.7rem;top:.35rem;font-style:italic;font-size:3.25rem;line-height:1;color:#fff;text-shadow:0 1px 16px rgba(12,22,33,.8)}"
    ".ig-cred{padding:.55rem .8rem;font-size:.75rem;line-height:1.45;color:var(--color-slate);border-bottom:1px solid rgba(12,22,33,.1)}"
    ".ig-cred a,.ig-links a,.ig-guides a{color:inherit;text-decoration:underline;text-underline-offset:3px}"
    ".ig-t{padding:.8rem .8rem 1rem;font-size:1.5rem;line-height:1.1}.ig-body .ig-t{padding:0 0 .25rem}.ig-t a{color:var(--color-navy);text-decoration:none}"
    ".ig-t a:hover{text-decoration:underline;text-underline-offset:4px}"
    ".ig a:focus-visible{outline:3px solid var(--color-azure);outline-offset:2px}"
    ".ig-body{display:flex;flex-direction:column;gap:.5rem;padding:1rem .8rem 1.1rem}"
    ".ig-links{font-size:.875rem}.ig-cta{margin-top:2rem}"
    ".ig-cols{display:grid;gap:2.5rem;margin-top:3rem}@media(min-width:900px){.ig-cols{grid-template-columns:minmax(0,5fr) minmax(0,7fr)}}"
    ".ig-h3{font-size:1.75rem;line-height:1.1}.ig-note{margin-top:.5rem;font-size:.875rem;color:var(--color-slate)}"
    ".ig-list{margin:1rem 0 0;padding:0;list-style:none;border-top:1px solid rgba(12,22,33,.15)}.ig-list>li{padding:.75rem 0;border-bottom:1px solid rgba(12,22,33,.15)}"
    ".ig-guides a{font-weight:600;display:inline-block;padding-block:.2rem}.ig-role{display:block;font-size:.875rem;color:var(--color-slate)}"
)

# ------------------------------------------------------------------ 1. dati: codice, registro foto, CSS
rep("const __BUILD_ID = ", JS.replace("__DATA__", json.dumps(DATA, ensure_ascii=True)) + "\nconst __BUILD_ID = ", "js")

m = re.search(r'const __REV_CSS = "((?:[^"\\]|\\.)*)";', s)
assert m
s = s.replace(m.group(0), 'const __REV_CSS = "%s";' % (m.group(1) + CSS.replace('"', '\\"')), 1)

# registro foto (3 copie): nuove voci con licenza/autore/pagina
REG = {}
for pid, (f, w, h, lic, lk, art) in NEW.items():
    REG[pid] = {"id": pid, "title": f.rsplit(".", 1)[0], "width": w, "height": h, "ratio": round(w / h, 4),
                "srcset": srcset(f, w), "license": lic, "licenseUrl": CC[lk], "artist": art, "page": page(f),
                "desc": ALT[pid]["it"]}
reg_js = json.dumps(REG, ensure_ascii=True)[1:-1]
rep('desc: "Il fiume Noncello a Pordenone, con il ponte" } };', 'desc: "Il fiume Noncello a Pordenone, con il ponte" }, %s };' % reg_js, "registro", 3)

# ------------------------------------------------------------------ 2. itinerario 17 (nel Planner: tappe in citta')
IT17 = {
    "id": "acque-alba-tramonto", "number": "17", "level": "discovery",
    "title": T("Acque all'alba e al tramonto — Percorso fotografico tra laghi, fiumi e rogge",
               "Waters at dawn and dusk — A photo route among lakes, rivers and mill-streams",
               "Gewässer bei Sonnenauf- und -untergang — Fotoroute zwischen Seen, Flüssen und Mühlkanälen",
               "Vode ob zori in ob sončnem zahodu — Fotografska pot med jezeri, rekami in mlinščicami"),
    "theme": T("Fotografia e natura", "Photography and nature", "Fotografie und Natur", "Fotografija in narava"),
    "recommended": T("Da fare all'alba o al tramonto", "Best at sunrise or sunset", "Am besten bei Sonnenauf- oder -untergang", "Najlepše ob sončnem vzhodu ali zahodu"),
    "suggested": T("2–3 ore", "2–3 hours", "2–3 Std.", "2–3 ure"),
    "intro": T("Il percorso fotografico dell'acqua a Pordenone: laghetti, fiume Noncello e verde ripario, da fare con la luce bassa. Tre uscite in provincia (sorgenti, risorgive, lago di Barcis) sono descritte più sotto, con guide e associazioni di riferimento.",
               "The photographic water route in Pordenone: small lakes, the Noncello river and riverside greenery, best in low light. Three trips in the province (springs, wetlands, Lake Barcis) are described further down, with guides and associations.",
               "Die fotografische Wasserroute in Pordenone: kleine Seen, der Fluss Noncello und das Ufergrün, am besten bei tiefem Licht. Drei Ausflüge in die Provinz (Quellen, Feuchtgebiete, Barcis-See) werden weiter unten beschrieben, mit Führern und Vereinen.",
               "Fotografska pot ob vodi v Pordenonu: jezerca, reka Noncello in obrežno zelenje, najlepša pri nizki svetlobi. Trije izleti v pokrajini (izviri, mokrišča, jezero Barcis) so opisani spodaj, skupaj z vodniki in društvi."),
    "stops": [
        {"ref": "lago-burida", "note": T("Parti da qui: specchio d'acqua e lungofiume, con le montagne sullo sfondo nelle giornate limpide.", "Start here: lake and riverside, with the mountains behind on clear days.", "Start hier: See und Flussufer, an klaren Tagen mit den Bergen im Hintergrund.", "Začnite tukaj: jezero in rečni breg, ob jasnih dneh z gorami v ozadju.")},
        {"ref": "ponte-adamo-eva", "note": T("Il Noncello dal ponte: acqua calma, riflessi e linee del fiume.", "The Noncello from the bridge: calm water, reflections and the lines of the river.", "Der Noncello von der Brücke: ruhiges Wasser, Spiegelungen und Flusslinien.", "Noncello z mostu: mirna voda, odsevi in linije reke.")},
        {"ref": "parco-querini", "note": T("Parco del Seminario: una pausa nel verde, vicino al centro.", "Seminary park: a green pause close to the centre.", "Seminarpark: eine grüne Pause nahe dem Zentrum.", "Semeniški park: zelen odmor blizu središča.")},
        {"ref": "parco-san-valentino", "note": T("Il lago e l'ex cartiera: la centrale elettrica produsse energia fino al 1962.", "The lake and the former paper mill: the power plant produced energy until 1962.", "Der See und die ehemalige Papierfabrik: Das Kraftwerk erzeugte bis 1962 Strom.", "Jezero in nekdanja papirnica: elektrarna je proizvajala energijo do leta 1962.")},
    ],
    "food": [{"ref": "tomadini", "note": T("Colazione o caffè caldo dopo l'alba.", "Breakfast or a hot coffee after sunrise.", "Frühstück oder ein heißer Kaffee nach Sonnenaufgang.", "Zajtrk ali topla kava po sončnem vzhodu.")}],
}
rep('], "N", 0, [], "f", 0, function(a2) {', ', %s], "N", 0, [], "f", 0, function(a2) {' % json.dumps(IT17, ensure_ascii=True), "itin17")

# ------------------------------------------------------------------ 3. pagina /itineraries: galleria sopra, "fuori citta'" e guide sotto
rep('''return (0, b.jsxs)(b.Fragment, { children: [(0, b.jsx)(e.f, { eyebrow: i2("eyebrow"), title: i2("title"), lead: i2("lead") }), (0, b.jsxs)("div", { className: "container-page py-14", children: [(0, b.jsx)(f.Planner, { items: j2 }), null] })] });''',
    '''return (0, b.jsxs)(b.Fragment, { children: [(0, b.jsx)(e.f, { eyebrow: i2("eyebrow"), title: i2("title"), lead: i2("lead") }), __igPage(b.jsx, b.jsxs, h2), (0, b.jsxs)("div", { className: "container-page py-14", children: [(0, b.jsx)(f.Planner, { items: j2 }), null] }), __igFar(b.jsx, b.jsxs, h2)] });''', "pagina")

# ------------------------------------------------------------------ 4. home: galleria al posto del riquadro "vuoto"
rep('''let a2 = (0, d.f)("explore");
          return (0, b.jsxs)("section", { "aria-labelledby": "explore-title", className: "container-page py-24", children: [(0, b.jsx)(ah.f, { id: "explore-title", eyebrow: a2("eyebrow"), title: a2("title") }), (0, b.jsx)(Z, { action: (0, b.jsx)(e.f, { href: "/itineraries", className: "btn btn-navy", children: a2("cta") }), children: a2("empty") })] });''',
    '''let a2 = (0, d.f)("explore"), igLoc = (0, k.f)();
          return (0, b.jsxs)("section", { "aria-labelledby": "explore-title", className: "container-page py-24", children: [(0, b.jsx)(ah.f, { id: "explore-title", eyebrow: a2("eyebrow"), title: a2("title") }), __igHome(b.jsx, b.jsxs, igLoc, e.f, a2("empty"), a2("cta"))] });''', "home")

# ------------------------------------------------------------------ 5. testo "Tre percorsi..." (it/en/de/sl)
EMPTY = {
    "it": ("Tre percorsi culturali tra arte, storia, natura e sapori, con soste gastronomiche lungo il tragitto: scegli quello adatto al tempo che hai.",
           "Diciassette percorsi tra arte, storia, natura e sapori, dal fumetto alle acque all'alba, con soste gastronomiche lungo il tragitto: scegli quello adatto al tempo che hai."),
    "en": ("Three cultural routes through art, history, nature and flavours, with food stops along the way: pick the one that fits your time.",
           "Seventeen routes through art, history, nature and flavours, from comics to waters at dawn, with food stops along the way: pick the one that fits your time."),
    "de": ("Drei Kulturrouten durch Kunst, Geschichte, Natur und Genuss, mit gastronomischen Stopps unterwegs: Wählen Sie die, die zu Ihrer Zeit passt.",
           "Siebzehn Routen durch Kunst, Geschichte, Natur und Genuss, vom Comic bis zu den Gewässern bei Sonnenaufgang, mit gastronomischen Stopps unterwegs: Wählen Sie die, die zu Ihrer Zeit passt."),
    "sl": ("Tri kulturne poti skozi umetnost, zgodovino, naravo in okuse, z gastronomskimi postanki ob poti: izberite tisto, ki ustreza vašemu času.",
           "Sedemnajst poti skozi umetnost, zgodovino, naravo in okuse, od stripa do voda ob zori, z gastronomskimi postanki ob poti: izberite tisto, ki ustreza vašemu času."),
}


def jsesc(t):  # per il template-literal JSON.parse(`...`) di it/en: \u e \x come nel resto del file
    return "".join(c if ord(c) < 128 else ("\\x%02X" % ord(c) if ord(c) < 256 else "\\u%04x" % ord(c)) for c in t).replace("'", "'")


def jsonesc(t):  # per de/sl: JSON dentro stringa del Worker, con \" e \uXXXX letterali
    return "".join(c if ord(c) < 128 else "\\\\u%04x" % ord(c) for c in t)


def uni(t):
    return "".join(c if ord(c) < 128 else "\\u%04x" % ord(c) for c in t)


for lang in ("it", "en"):
    old, new = EMPTY[lang]
    rep('"empty":"%s"' % jsesc(old), '"empty":"%s"' % jsesc(new), "empty-" + lang)
for lang in ("de", "sl"):
    old, new = EMPTY[lang]
    rep('\\"empty\\": \\"%s\\"' % uni(old), '\\"empty\\": \\"%s\\"' % uni(new), "empty-" + lang)

# ------------------------------------------------------------------ 6. build id
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8")
print("ok build", int(m.group(1)) + 1, "foto", len(items), "+", len(extra))
