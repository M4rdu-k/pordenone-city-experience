#!/usr/bin/env python3
"""Segnaposto: stemma al posto del monogramma nella scheda Harry Bertoia."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
b = base64.b64encode((ROOT / "assets/site/bertoia-foto.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"bertoia-foto": "%s", ' % b, "img")
alt = {"it": "Fotografia in bianco e nero di Harry Bertoia visto attraverso un foro circolare di una scultura, con la mano tesa in avanti",
       "en": "Black-and-white photograph of Harry Bertoia seen through a circular opening in a sculpture, his hand stretched forward",
       "de": "Schwarz-Weiß-Foto von Harry Bertoia, durch eine kreisrunde Öffnung einer Skulptur gesehen, die Hand nach vorn gestreckt",
       "sl": "Črno-bela fotografija Harryja Bertoie, posneta skozi krožno odprtino skulpture, z roko iztegnjeno naprej"}
photo = {"src": "/letterati/bertoia-foto.webp?v=9", "alt": alt}
rep('name: "Harry Bertoia", group: "artists", ', 'name: "Harry Bertoia", group: "artists", photo: %s, ' % json.dumps(photo, ensure_ascii=True), "entry")
def esc_nested(text):
    return "".join(c if ord(c) < 128 else "\\u%04x" % ord(c) for c in text)
rep("Le schede usano ritratti per i musicisti e per i Gabelli, con foto e immagini fornite o realizzate per il progetto; per gli altri personaggi c'\\xE8 un monogramma.",
    "Dove disponibili, le schede mostrano foto, stemmi o immagini fornite o realizzate per il progetto; per gli altri personaggi c'\\xE8 un monogramma.", "pn it")
rep("Portraits appear for musicians and for the Gabelli family, using photos and images supplied or created for the project; other figures get a monogram.",
    "Where available, profiles show photos, coats of arms or images supplied or created for the project; other figures get a monogram.", "pn en")
rep(esc_nested("Porträts gibt es für Musiker und für die Familie Gabelli, mit Bildern, die dem Projekt zur Verfügung gestellt oder für es erstellt wurden; andere Persönlichkeiten erhalten ein Monogramm."),
    esc_nested("Wo vorhanden, zeigen die Profile Fotos, Wappen oder Bilder, die dem Projekt zur Verfügung gestellt oder für es erstellt wurden; andere Persönlichkeiten erhalten ein Monogramm."), "pn de")
rep(esc_nested("Portreti so prikazani za glasbenike in za družino Gabelli, s fotografijami in slikami, posredovanimi ali izdelanimi za projekt; druge osebnosti imajo monogram."),
    esc_nested("Kjer so na voljo, profili prikazujejo fotografije, grbe ali slike, posredovane ali izdelane za projekt; druge osebnosti imajo monogram."), "pn sl")
rep('const __BUILD_ID = "1796167406";', 'const __BUILD_ID = "1796168407";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
