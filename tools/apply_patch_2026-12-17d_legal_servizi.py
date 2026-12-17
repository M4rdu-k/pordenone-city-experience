#!/usr/bin/env python3
"""Pagine legali: aggiunge i servizi realmente usati dal sito e non ancora dichiarati (Open-Meteo, RFI, video Download, Almanacco).
Privacy in 4 lingue, GDPR in it/en. Aggiorna le date al 17 dicembre 2026. Idempotente."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
ADD = {
 "it": ["Meteo: nella fascia «Oggi a Pordenone» della home la temperatura è caricata dal tuo browser da Open-Meteo (open-meteo.com, dati CC BY 4.0); il servizio vede il tuo indirizzo IP, senza cookie.",
        "Treni: le partenze in tempo reale della stazione sono lette dai nostri server dal tabellone RFI; nessun dato del visitatore è inviato a RFI.",
        "Sezione Download: i video si caricano da YouTube (youtube-nocookie.com) solo dopo che premi play.",
        "Almanacco di Pordenone: è un’app del titolare servita dallo stesso dominio, senza servizi di terze parti."],
 "en": ["Weather: in the “Today in Pordenone” strip on the home page, the temperature is loaded by your browser from Open-Meteo (open-meteo.com, CC BY 4.0 data); the service sees your IP address, with no cookies.",
        "Trains: real-time departures are read by our servers from the RFI station board; no visitor data is sent to RFI.",
        "Download section: videos load from YouTube (youtube-nocookie.com) only after you press play.",
        "Almanacco di Pordenone: an app by the site owner served from the same domain, with no third-party services."],
 "de": ["Wetter: Im Bereich „Heute in Pordenone“ der Startseite lädt dein Browser die Temperatur von Open-Meteo (open-meteo.com, Daten CC BY 4.0); der Dienst sieht deine IP-Adresse, ohne Cookies.",
        "Züge: Die Echtzeit-Abfahrten werden von unseren Servern von der RFI-Bahnhofstafel gelesen; es werden keine Besucherdaten an RFI gesendet.",
        "Bereich Download: Videos werden erst nach dem Klick auf Play von YouTube (youtube-nocookie.com) geladen.",
        "Almanacco di Pordenone: eine App des Betreibers von derselben Domain, ohne Dienste Dritter."],
 "sl": ["Vreme: v pasu »Danes v Pordenonu« na začetni strani brskalnik naloži temperaturo iz Open-Meteo (open-meteo.com, podatki CC BY 4.0); storitev vidi tvoj naslov IP, brez piškotkov.",
        "Vlaki: odhode v živo preberejo naši strežniki z RFI-jeve postajne table; podatki obiskovalca se RFI ne pošiljajo.",
        "Razdelek Download: videoposnetki se naložijo z YouTuba (youtube-nocookie.com) šele, ko pritisneš predvajanje.",
        "Almanacco di Pordenone: aplikacija lastnika spletišča z iste domene, brez storitev tretjih oseb."],
}
UPD = {"it": "Ultimo aggiornamento: 17 dicembre 2026", "en": "Last updated: 17 December 2026",
       "de": "Zuletzt aktualisiert: 17. Dezember 2026", "sl": "Zadnja posodobitev: 17. december 2026"}
def edit(name, fn):
    global s
    i = s.index("const %s = " % name); j = s.index("\n", i)
    o = json.loads(s[i + len(name) + 9:j].rstrip().rstrip(";"))
    fn(o)
    s = s[:i] + "const %s = %s;" % (name, json.dumps(o, ensure_ascii=True)) + s[j:]
def pv(o):
    for l, t in o.items():
        sec = next(x for x in t["sec"] if re.search(r"terz|third|Dritt|tretj", x["h"], re.I))
        assert ADD[l][0] not in sec["p"], "gia' applicato"
        k = next(i for i, p in enumerate(sec["p"]) if re.match(r"(Link esterni|External links|Externe Links|Zunanje povezave)", p))
        sec["p"][k:k] = ADD[l]; t["upd"] = UPD[l]
def gd(o):
    for l, t in o.items():
        sec = next(x for x in t["sec"] if re.search(r"terz|third", x["h"], re.I))
        ul = sec["b"][0][1]; assert ADD[l][0] not in ul, "gia' applicato"
        k = len(ul) - 1; ul[k:k] = ADD[l]; t["upd"] = UPD[l]
def tc(o):
    for l, t in o.items(): t["upd"] = UPD[l]
edit("__PV_TXT", pv); edit("__GD_TXT", gd)
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8"); print("ok build", int(m.group(1)) + 1)
