#!/usr/bin/env python3
"""Mappa 3D dei luoghi con CesiumJS, in aggiunta alla mappa esistente (/{loc}/map)."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")

VER = "1.147.0"
SRI_JS = "sha384-MsL9BLNAnIOaKqfaH6xNODs0FmBa4Ol8wwzL5MJ+w3w+63xjOHH0MD8x1uZoKlZg"
SRI_CSS = "sha384-ghEeMdcWWzRv/BPeUcX835vcKDGrxvROXisl/Btpv3GeekBUXTSPVcFJpI1Tcrgp"

pois = json.loads((ROOT / "tools" / "c3d-pois.json").read_text(encoding="utf8"))
data = {
  "p": [{"id": p["id"], "n": p["n"], "c": p["c"], "la": p["la"], "lo": p["lo"], "a": p["a"], "w": p["w"], "d": p["d"]} for p in pois],
  "cats": {
    "museums": {"it": "Musei", "en": "Museums", "de": "Museen", "sl": "Muzeji"},
    "palaces": {"it": "Palazzi storici", "en": "Historic palaces", "de": "Historische Paläste", "sl": "Zgodovinske palače"},
    "landmarks": {"it": "Piazze, chiese e parchi", "en": "Squares, churches & parks", "de": "Plätze, Kirchen und Parks", "sl": "Trgi, cerkve in parki"},
    "theatres": {"it": "Teatri e cinema", "en": "Theatres & cinemas", "de": "Theater und Kinos", "sl": "Gledališča in kinematografi"},
    "associations": {"it": "Associazioni", "en": "Associations", "de": "Vereine", "sl": "Društva"},
    "libraries": {"it": "Biblioteche", "en": "Libraries", "de": "Bibliotheken", "sl": "Knjižnice"},
    "culturalCentres": {"it": "Centri culturali", "en": "Cultural centres", "de": "Kulturzentren", "sl": "Kulturni centri"},
    "fairs": {"it": "Fiere", "en": "Trade fairs", "de": "Messen", "sl": "Sejmi"},
    "transport": {"it": "Stazione e trasporti", "en": "Station and transport", "de": "Bahnhof und Verkehr", "sl": "Postaja in promet"},
    "pastry": {"it": "Pasticcerie", "en": "Pastry shops", "de": "Konditoreien", "sl": "Slaščičarne"},
  },
  "col": {"museums": "#C8553D", "palaces": "#8F6612", "landmarks": "#2F7D6B", "theatres": "#7A3E7A", "associations": "#4A6FA5",
          "libraries": "#2B6CB0", "culturalCentres": "#B7791F", "fairs": "#5F6B7A", "transport": "#0F766E", "pastry": "#D6336C"},
  "t": {
    "it": {"eb": "Mappa 3D · CesiumJS", "h": "Pordenone sul globo 3D",
      "lead": "Una seconda mappa, costruita con CesiumJS: i luoghi da non perdere diventano aste luminose sulla città. Ruota, inclina e avvicinati; tocca un'asta o scegli dall'elenco per scheda e indicazioni.",
      "cat": "Categorie", "all": "Tutte", "list": "Luoghi ({n})", "start": "Avvia la mappa 3D", "loading": "Caricamento…",
      "poster": "Il motore 3D (circa 6 MB) si scarica solo quando lo avvii.", "tools": "Controlli della mappa 3D",
      "orbit": "Giro panoramico", "stopOrbit": "Ferma il giro", "top": "Vista dall'alto", "tilted": "Vista inclinata", "bld": "Edifici 3D", "reset": "Ricentra",
      "hint": "Trascina per ruotare · Ctrl + trascina o due dita per inclinare · rotellina o pizzica per lo zoom",
      "bldLoading": "Edifici 3D: caricamento in corso…", "bldOk": "Edifici 3D caricati ({n}).", "bldFail": "Edifici 3D non disponibili al momento: i luoghi restano visibili.",
      "dir": "Indicazioni", "on2d": "Vedi nella mappa 2D", "web": "Sito web", "close": "Chiudi", "listen": "Ascolta", "stopSay": "Ferma",
      "nogl": "Il tuo dispositivo non supporta WebGL: usa la mappa qui sopra o l'elenco dei luoghi.", "errload": "Impossibile caricare il motore 3D. Riprova più tardi.",
      "noMotion": "Il giro panoramico è disattivato perché hai chiesto di ridurre le animazioni.", "tts": "it-IT",
      "attr": "Mappa © OpenStreetMap contributors · edifici © OpenStreetMap contributors (via Overpass) · motore 3D CesiumJS."},
    "en": {"eb": "3D map · CesiumJS", "h": "Pordenone on the 3D globe",
      "lead": "A second map, built with CesiumJS: the must-see places become glowing poles over the city. Rotate, tilt and zoom in; tap a pole or pick from the list for details and directions.",
      "cat": "Categories", "all": "All", "list": "Places ({n})", "start": "Start the 3D map", "loading": "Loading…",
      "poster": "The 3D engine (about 6 MB) is downloaded only when you start it.", "tools": "3D map controls",
      "orbit": "Panoramic spin", "stopOrbit": "Stop spinning", "top": "Top-down view", "tilted": "Tilted view", "bld": "3D buildings", "reset": "Recentre",
      "hint": "Drag to rotate · Ctrl + drag or two fingers to tilt · wheel or pinch to zoom",
      "bldLoading": "3D buildings: loading…", "bldOk": "3D buildings loaded ({n}).", "bldFail": "3D buildings are unavailable right now: the places stay visible.",
      "dir": "Directions", "on2d": "See on the 2D map", "web": "Website", "close": "Close", "listen": "Listen", "stopSay": "Stop",
      "nogl": "Your device does not support WebGL: use the map above or the list of places.", "errload": "The 3D engine could not be loaded. Please try again later.",
      "noMotion": "The panoramic spin is off because you asked to reduce motion.", "tts": "en-GB",
      "attr": "Map © OpenStreetMap contributors · buildings © OpenStreetMap contributors (via Overpass) · 3D engine CesiumJS."},
    "de": {"eb": "3D-Karte · CesiumJS", "h": "Pordenone auf dem 3D-Globus",
      "lead": "Eine zweite Karte, gebaut mit CesiumJS: Die sehenswerten Orte werden zu leuchtenden Masten über der Stadt. Drehen, neigen und hineinzoomen; Mast antippen oder aus der Liste wählen für Details und Wegbeschreibung.",
      "cat": "Kategorien", "all": "Alle", "list": "Orte ({n})", "start": "3D-Karte starten", "loading": "Wird geladen…",
      "poster": "Die 3D-Engine (rund 6 MB) wird erst beim Start geladen.", "tools": "Steuerung der 3D-Karte",
      "orbit": "Rundflug", "stopOrbit": "Rundflug beenden", "top": "Ansicht von oben", "tilted": "Geneigte Ansicht", "bld": "3D-Gebäude", "reset": "Zentrieren",
      "hint": "Ziehen zum Drehen · Strg + Ziehen oder zwei Finger zum Neigen · Mausrad oder Pinch zum Zoomen",
      "bldLoading": "3D-Gebäude: wird geladen…", "bldOk": "3D-Gebäude geladen ({n}).", "bldFail": "3D-Gebäude sind derzeit nicht verfügbar: die Orte bleiben sichtbar.",
      "dir": "Route", "on2d": "In der 2D-Karte ansehen", "web": "Website", "close": "Schließen", "listen": "Anhören", "stopSay": "Stopp",
      "nogl": "Dein Gerät unterstützt kein WebGL: nutze die Karte oben oder die Liste der Orte.", "errload": "Die 3D-Engine konnte nicht geladen werden. Bitte später erneut versuchen.",
      "noMotion": "Der Rundflug ist aus, weil du weniger Bewegung angefordert hast.", "tts": "de-DE",
      "attr": "Karte © OpenStreetMap-Mitwirkende · Gebäude © OpenStreetMap-Mitwirkende (über Overpass) · 3D-Engine CesiumJS."},
    "sl": {"eb": "3D zemljevid · CesiumJS", "h": "Pordenone na 3D globusu",
      "lead": "Drugi zemljevid, zgrajen s CesiumJS: znamenitosti postanejo svetlobni stebri nad mestom. Zavrtite, nagnite in približajte; tapnite steber ali izberite s seznama za podrobnosti in navodila za pot.",
      "cat": "Kategorije", "all": "Vse", "list": "Kraji ({n})", "start": "Zaženi 3D zemljevid", "loading": "Nalaganje…",
      "poster": "3D pogon (približno 6 MB) se prenese šele ob zagonu.", "tools": "Upravljanje 3D zemljevida",
      "orbit": "Panoramski krog", "stopOrbit": "Ustavi krog", "top": "Pogled od zgoraj", "tilted": "Nagnjen pogled", "bld": "3D stavbe", "reset": "Središče",
      "hint": "Povlecite za vrtenje · Ctrl + vlek ali dva prsta za nagib · kolešček ali ščip za povečavo",
      "bldLoading": "3D stavbe: nalaganje…", "bldOk": "3D stavbe naložene ({n}).", "bldFail": "3D stavbe trenutno niso na voljo: kraji ostanejo vidni.",
      "dir": "Navodila za pot", "on2d": "Poglej na 2D zemljevidu", "web": "Spletna stran", "close": "Zapri", "listen": "Poslušaj", "stopSay": "Ustavi",
      "nogl": "Vaša naprava ne podpira WebGL: uporabite zemljevid zgoraj ali seznam krajev.", "errload": "3D pogona ni bilo mogoče naložiti. Poskusite pozneje.",
      "noMotion": "Panoramski krog je izklopljen, ker ste zahtevali manj animacij.", "tts": "sl-SI",
      "attr": "Zemljevid © prispevkarji OpenStreetMap · stavbe © prispevkarji OpenStreetMap (prek Overpass) · 3D pogon CesiumJS."},
  },
}
js = (ROOT / "tools" / "c3d-client.js").read_text(encoding="utf8")
for k, v in {"__C3D_DATA__": json.dumps(data, ensure_ascii=False, separators=(",", ":")), "__CESIUM_VER__": VER, "__CESIUM_JS_SRI__": SRI_JS, "__CESIUM_CSS_SRI__": SRI_CSS}.items():
    assert k in js, k
    js = js.replace(k, v)
assert "__C3D" not in js.replace("__C3D_JS", "")
lit = json.dumps(js, ensure_ascii=True)

def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old))
    s = s.replace(old, new)

rep('// ==== Pagina "Atlante della poesia pordenonese" (MNC Software Development) ====\n',
    '// ==== Mappa 3D CesiumJS (MNC Software Development) ====\nconst __C3D_JS = ' + lit + ';\n// ==== fine mappa 3D ====\n\n// ==== Pagina "Atlante della poesia pordenonese" (MNC Software Development) ====\n', "def")
rep('<script>" + __LOGO_JS + "</script>', '<script>" + __LOGO_JS + "</script><script>" + __C3D_JS + "</script>', "inject")
rep('const __BUILD_ID = "1796200011";', 'const __BUILD_ID = "1796201012";', "build")
SRC.write_text(s, encoding="utf8"); print("OK", len(js))
