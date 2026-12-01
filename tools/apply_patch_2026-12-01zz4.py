#!/usr/bin/env python3
"""Pagina Artisti: foto per Pizzinato, Ado Furlan, Pierino Sam, Luigi Zuccheri, Nane Zavagno (immagini già presenti)."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
P = {
 "Armando Pizzinato": ("artists-pizzinato", {
  "it": "Armando Pizzinato in età avanzata, con barba bianca, mentre osserva un foglio dipinto e tiene in mano un mazzo di pennelli",
  "en": "Armando Pizzinato in his later years, with a white beard, looking at a painted sheet and holding a bunch of brushes",
  "de": "Armando Pizzinato im höheren Alter, mit weißem Bart, beim Betrachten eines bemalten Blattes, mit einem Bündel Pinsel in der Hand",
  "sl": "Armando Pizzinato v poznih letih, z belo brado, ko opazuje poslikan list in v roki drži šopek čopičev"}),
 "Ado Furlan": ("artists-furlan", {
  "it": "Ado Furlan da giovane accanto a un busto maschile in creta sul cavalletto da scultore, fotografia d'epoca",
  "en": "Ado Furlan as a young man beside a male clay bust on a sculptor's stand, period photograph",
  "de": "Ado Furlan als junger Mann neben einer männlichen Tonbüste auf dem Bildhauerbock, historische Fotografie",
  "sl": "Mladi Ado Furlan ob moškem glinenem doprsnem kipu na kiparskem stojalu, zgodovinska fotografija"}),
 "Pierino Sam": ("artists-sam", {
  "it": "Pierino Sam, anziano, con occhiali e giacca grigia, appoggiato a un cancello di ferro davanti a una villa",
  "en": "Pierino Sam, in later years, wearing glasses and a grey jacket, leaning on an iron gate in front of a villa",
  "de": "Pierino Sam im höheren Alter, mit Brille und grauem Sakko, an ein Eisentor vor einer Villa gelehnt",
  "sl": "Pierino Sam v poznih letih, z očali in sivo jakno, naslonjen na železna vrata pred vilo"}),
 "Luigi Zuccheri": ("artists-zuccheri", {
  "it": "Luigi Zuccheri, con baffi e giacca, mentre osserva una piccola tartaruga che tiene in mano, fotografia in bianco e nero",
  "en": "Luigi Zuccheri, with a moustache and jacket, looking at a small tortoise held in his hand, black-and-white photograph",
  "de": "Luigi Zuccheri, mit Schnurrbart und Jackett, betrachtet eine kleine Schildkröte in seiner Hand, Schwarz-Weiß-Fotografie",
  "sl": "Luigi Zuccheri, z brki in v jopiču, opazuje majhno želvo v roki, črno-bela fotografija"}),
 "Nane Zavagno": ("artists-zavagno", {
  "it": "Nane Zavagno nel suo studio, in camice da lavoro, accanto a disegni a inchiostro appesi alla parete",
  "en": "Nane Zavagno in his studio, wearing a work smock, beside ink drawings hanging on the wall",
  "de": "Nane Zavagno in seinem Atelier, im Arbeitskittel, neben Tuschezeichnungen an der Wand",
  "sl": "Nane Zavagno v svojem ateljeju, v delovni halji, ob risbah s tušem na steni"}),
}
for n, (img, alt) in P.items():
    old = '{ g: 2, name: "%s", years:' % n
    rep(old, '{ g: 2, name: "%s", img: "%s", alt: %s, years:' % (n, img, json.dumps(alt, ensure_ascii=True)), n)
rep('const __BUILD_ID = "1796220031";', 'const __BUILD_ID = "1796221032";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
