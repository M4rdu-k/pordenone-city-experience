#!/usr/bin/env python3
"""Personaggi: Pierino Sam (scultore e pittore) nel gruppo Artisti, con foto fornita dall'utente."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
img = "artists-sam"
b64 = base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"%s": "%s", ' % (img, b64), "img")
e = {"id": "pierino-sam", "name": "Pierino Sam", "group": "artists",
 "photo": {"src": f"/letterati/{img}.webp?v=10", "pos": "50% 15%", "alt": {
  "it": "Pierino Sam, anziano, con occhiali e giacca grigia, appoggiato a un cancello di ferro davanti a una villa",
  "en": "Pierino Sam, in later years, wearing glasses and a grey jacket, leaning on an iron gate in front of a villa",
  "de": "Pierino Sam im höheren Alter, mit Brille und grauem Sakko, an ein Eisentor vor einer Villa gelehnt",
  "sl": "Pierino Sam v poznih letih, z očali in sivo jakno, naslonjen na železna vrata pred vilo"}},
 "years": "1921 – 2010",
 "bio": {
  "it": "Nato a Tiezzo, nel comune di Azzano Decimo, fu scultore e pittore. La sua produzione comprende opere pubbliche e religiose, rilievi e ritratti. Il catalogo regionale documenta, tra gli altri esempi, un rilievo bronzeo del 1964 legato all'Aula Magna del Municipio di Pordenone e un autoritratto bronzeo del 1989.",
  "en": "Born in Tiezzo, in the municipality of Azzano Decimo, he was a sculptor and painter. His output includes public and religious works, reliefs and portraits. The regional catalogue documents, among other examples, a bronze relief from 1964 linked to the Council Chamber of Pordenone's Town Hall and a bronze self-portrait from 1989.",
  "de": "In Tiezzo, Gemeinde Azzano Decimo, geboren, war er Bildhauer und Maler. Sein Schaffen umfasst öffentliche und religiöse Werke, Reliefs und Porträts. Der regionale Katalog dokumentiert unter anderem ein Bronzerelief von 1964 für den Sitzungssaal des Rathauses von Pordenone und ein Bronze-Selbstporträt von 1989.",
  "sl": "Rojen v Tiezzu v občini Azzano Decimo, je bil kipar in slikar. Njegovo ustvarjanje obsega javna in verska dela, reliefe in portrete. Deželni katalog med drugim navaja bronasti relief iz leta 1964 za sejno dvorano mestne hiše v Pordenonu in bronasti avtoportret iz leta 1989."},
 "sources": [
  {"name": "Comune di Pordenone — donazione di opere e materiali di Pietro (Pierino) Sam", "url": "https://www.comune.pordenone.it/it/comune/comunicazione/comune-informa/stampa/area-stampa/donate-al-comune-opere-e-materiali-di-pietro-sam-pierino"}]}
rep(', { id: "odorico", name:', ", " + json.dumps(e, ensure_ascii=True) + ', { id: "odorico", name:', "entry")
rep('const __BUILD_ID = "1796211022";', 'const __BUILD_ID = "1796212023";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
