#!/usr/bin/env python3
"""Fix chiave immagine Furlan (le chiavi ammettono solo lettere e trattini) + Davide Toffolo tra gli Artisti (fumettisti)."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
if s.count("artists-furlan2") != 3: sys.exit("furlan2: attese 3 occorrenze, trovate %d" % s.count("artists-furlan2"))
s = s.replace("artists-furlan2", "artists-furlan-b")
img = "artists-toffolo-fumetto"
b64 = base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"%s": "%s", ' % (img, b64), "img")
alt = {"it": "Davide Toffolo con una maschera bianca, accovacciato su fondo turchese accanto a un disegno a linea bianca di un suo personaggio a fumetti",
  "en": "Davide Toffolo wearing a white mask, crouching against a turquoise backdrop beside a white line drawing of one of his comic characters",
  "de": "Davide Toffolo mit weißer Maske, hockend vor türkisem Hintergrund neben einer weißen Strichzeichnung einer seiner Comicfiguren",
  "sl": "Davide Toffolo z belo masko, počepnjen pred turkiznim ozadjem ob beli linijski risbi enega svojih stripovskih likov"}
card = ('{ g: 2, name: "Davide Toffolo", img: "%s", alt: %s, years: "1965", role: { it: "Fumetto e musica", en: "Comics and music" }, rel: { it: "Origine · Pordenone", en: "Origin · Pordenone" },\n'
 '    it: "Nato a Pordenone nel 1965, è tra le principali firme del fumetto italiano ed è il cantante del noto gruppo art rock Tre Allegri Ragazzi Morti. *Pasolini*, *Carnera* e *Il re bianco* sono tra i titoli più rappresentativi della sua vasta produzione.",\n'
 '    en: "Born in Pordenone in 1965, he is one of the leading names in Italian comics and the singer of the well-known art-rock band Tre Allegri Ragazzi Morti. *Pasolini*, *Carnera* and *Il re bianco* are among the most representative titles of his vast output.",\n'
 '    url: "https://it.wikipedia.org/wiki/Davide_Toffolo", srcName: "Wikipedia" },\n  ') % (img, json.dumps(alt, ensure_ascii=True))
rep('{ g: 2, name: "Loris Cordenos",', card + '{ g: 2, name: "Loris Cordenos",', "toffolo")
rep('const __BUILD_ID = "1796222033";', 'const __BUILD_ID = "1796223034";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
