#!/usr/bin/env python3
"""Segnaposto: stemma al posto del monogramma nella scheda Il Pordenone."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
def b64(n): return base64.b64encode((ROOT / "assets/site" / n).read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"zanussi-antonio": "%s", "zanussi-lino": "%s", ' % (b64("zanussi-antonio.webp"), b64("zanussi-lino.webp")), "img")
def add(name, key, alt):
    anch = 'name: "%s", group: "entrepreneurs", ' % name
    photo = {"src": "/letterati/%s.webp?v=9" % key, "alt": alt}
    rep(anch, anch + "photo: %s, " % json.dumps(photo, ensure_ascii=True), name)
add("Antonio Zanussi", "zanussi-antonio", {
 "it": "Fotografia d'epoca di Antonio Zanussi in piedi, in abito scuro, accanto a una cucina economica in ghisa con decorazioni liberty",
 "en": "Period photograph of Antonio Zanussi standing in a dark suit beside a cast-iron cooking range with Art Nouveau decorations",
 "de": "Historisches Foto von Antonio Zanussi im dunklen Anzug neben einem gusseisernen Herd mit Jugendstil-Verzierungen",
 "sl": "Starinska fotografija Antonia Zanussija, ki stoji v temni obleki ob litoželeznem štedilniku z secesijskimi okraski"})
add("Lino Zanussi", "zanussi-lino", {
 "it": "Fotografia in bianco e nero di Lino Zanussi sorridente, in giacca e cravatta, seduto a una scrivania con gli occhiali davanti a sé",
 "en": "Black-and-white photograph of Lino Zanussi smiling, in jacket and tie, seated at a desk with his glasses in front of him",
 "de": "Schwarz-Weiß-Foto von Lino Zanussi, lächelnd, in Jackett und Krawatte, an einem Schreibtisch sitzend, die Brille vor sich",
 "sl": "Črno-bela fotografija nasmejanega Lina Zanussija v suknjiču in kravati, ki sedi za pisalno mizo z očali pred seboj"})
rep('const __BUILD_ID = "1796175414";', 'const __BUILD_ID = "1796176415";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
