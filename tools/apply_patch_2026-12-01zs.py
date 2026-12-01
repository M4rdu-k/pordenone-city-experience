#!/usr/bin/env python3
"""Personaggi: Ado Furlan (scultore) nel gruppo Artisti, con foto e link alla Fondazione."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
img = "artists-furlan"
b64 = base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"%s": "%s", ' % (img, b64), "img")
e = {"id": "ado-furlan", "name": "Ado Furlan", "group": "artists",
 "photo": {"src": f"/letterati/{img}.webp?v=10", "pos": "50% 30%", "alt": {
  "it": "Ado Furlan da giovane accanto a un busto maschile in creta sul cavalletto da scultore, fotografia d'epoca",
  "en": "Ado Furlan as a young man beside a male clay bust on a sculptor's stand, period photograph",
  "de": "Ado Furlan als junger Mann neben einer männlichen Tonbüste auf dem Bildhauerbock, historische Fotografie",
  "sl": "Mladi Ado Furlan ob moškem glinenem doprsnem kipu na kiparskem stojalu, zgodovinska fotografija"}},
 "years": "1905 – 1971",
 "bio": {
  "it": "Scultore nato a Pordenone il 3 dicembre 1905, morto a Udine nel 1971. Tra le sue opere la «Fontana del Cinghiale» (Roma, Foro Italico, 1942). Il Comune di Pordenone ha promosso le celebrazioni del centenario della nascita, nel 2005. Oggi ne custodisce e promuove l'opera la Fondazione Ado Furlan, con sede legale nel castello di Spilimbergo e spazi espositivi a Pordenone, in Casa Furlan, in via Mazzini.",
  "en": "Sculptor born in Pordenone on 3 December 1905, died in Udine in 1971. His works include the “Fontana del Cinghiale” (Rome, Foro Italico, 1942). The Municipality of Pordenone promoted the celebrations for the centenary of his birth in 2005. His work is now kept and promoted by the Ado Furlan Foundation, legally based in Spilimbergo Castle, with exhibition spaces in Pordenone at Casa Furlan on via Mazzini.",
  "de": "Bildhauer, am 3. Dezember 1905 in Pordenone geboren, 1971 in Udine gestorben. Zu seinen Werken zählt der „Fontana del Cinghiale“ (Rom, Foro Italico, 1942). Die Stadt Pordenone förderte 2005 die Feierlichkeiten zu seinem 100. Geburtstag. Sein Werk wird heute von der Fondazione Ado Furlan bewahrt und gefördert, mit Rechtssitz im Schloss von Spilimbergo und Ausstellungsräumen in Pordenone im Casa Furlan an der Via Mazzini.",
  "sl": "Kipar, rojen 3. decembra 1905 v Pordenonu, umrl leta 1971 v Vidmu. Med njegovimi deli je »Fontana del Cinghiale« (Rim, Foro Italico, 1942). Občina Pordenone je leta 2005 podprla praznovanja stoletnice njegovega rojstva. Njegovo delo danes hrani in promovira Fundacija Ado Furlan s pravnim sedežem v gradu v Spilimberku in razstavnimi prostori v Pordenonu v Casa Furlan na ulici Via Mazzini."},
 "link": {"label": "Fondazione Ado Furlan", "url": "https://www.fondazioneadofurlan.org"},
 "sources": [
  {"name": "Fondazione Ado Furlan", "url": "https://www.fondazioneadofurlan.org"},
  {"name": "Fondazione Ado Furlan — Ado Furlan scultore (pieghevole, Università di Udine)", "url": "https://dium.uniud.it/documents/3291/1._ADO_FURLAN_SCULTORE_pieghevole.pdf"},
  {"name": "Artribune — Percorsi nella scultura italiana", "url": "https://www.artribune.com/?p=334709"}]}
rep(', { id: "odorico", name:', ", " + json.dumps(e, ensure_ascii=True) + ', { id: "odorico", name:', "entry")
rep('const __BUILD_ID = "1796210021";', 'const __BUILD_ID = "1796211022";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
