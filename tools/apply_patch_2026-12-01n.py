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
b = base64.b64encode((ROOT / "assets/site/great-complotto-band.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"great-complotto-band": "%s", ' % b, "img")
alt = {"it": "Fotografia in bianco e nero di quattro giovani musicisti con chitarre e basso, seduti su una panca davanti a un muro coperto di scritte",
       "en": "Black-and-white photograph of four young musicians with guitars and a bass, sitting on a bench in front of a wall covered in graffiti",
       "de": "Schwarz-Weiß-Foto von vier jungen Musikern mit Gitarren und Bass, die auf einer Bank vor einer mit Graffiti bedeckten Wand sitzen",
       "sl": "Črno-bela fotografija štirih mladih glasbenikov s kitarami in basom, ki sedijo na klopi pred steno, prekrito z napisi"}
photo = {"src": "/letterati/great-complotto-band.webp?v=9", "alt": alt}
ANCH = "name: \"The Great Complotto\", group: \"music\", "
rep(ANCH, ANCH + "photo: %s, " % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796174413";', 'const __BUILD_ID = "1796175414";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")

