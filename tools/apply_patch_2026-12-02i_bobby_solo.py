#!/usr/bin/env python3
"""Pagina Musica: scheda Bobby Solo con foto."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"music-bobby-solo": "%s", ' % base64.b64encode((ROOT / "assets/site/music-bobby-solo.webp").read_bytes()).decode(), "img")
E_ = {
 "id": "bobby-solo", "name": "Bobby Solo", "years": "dagli anni Sessanta", "kind": "artist",
 "bio": {
  "it": "Nato a Roma, da tempo vive ad Aviano (anche nella frazione di Marsure) con la moglie Tracy Quade; in zona lo chiamano affettuosamente «zio Bobby». Ha esordito negli anni Sessanta portando in Italia il rock and roll e il rhythm and blues e ha vinto due volte il Festival di Sanremo: con «Se piangi, se ridi» nel 1965 e con «Zingara» nel 1969, in coppia con Iva Zanicchi. Il suo nome è legato a classici come «Una lacrima sul viso». Oltre alla musica (album come «Good in Blues, Vol. 1» e «Got my mojo working») ha preso parte a film e progetti televisivi.",
  "en": "Born in Rome, he has long lived in Aviano (including the hamlet of Marsure) with his wife Tracy Quade; locally he is affectionately known as \"zio Bobby\" (Uncle Bobby). He debuted in the 1960s bringing rock and roll and rhythm and blues to Italy and won the Sanremo Festival twice: with \"Se piangi, se ridi\" in 1965 and with \"Zingara\" in 1969, paired with Iva Zanicchi. His name is tied to evergreen classics such as \"Una lacrima sul viso\". Besides music (albums such as \"Good in Blues, Vol. 1\" and \"Got my mojo working\") he has taken part in films and television projects."},
 "photo": "/letterati/music-bobby-solo.webp?v=1",
 "alt": {"it": "Ritratto di Bobby Solo con occhiali azzurri e giacca nera ricamata, su sfondo blu", "en": "Portrait of Bobby Solo wearing blue-tinted glasses and an embroidered black jacket, on a blue background",
         "de": "Porträt von Bobby Solo mit blau getönter Brille und bestickter schwarzer Jacke vor blauem Hintergrund", "sl": "Portret Bobbyja Sola z modrimi stekli in vezeno črno jakno na modrem ozadju"},
 "link": None}
a = s.index("const __MU_ARTISTS"); end = s.index("\n];", a)
s = s[:end].rstrip() + ",\n  " + json.dumps(E_, ensure_ascii=False) + s[end:]
rep('const __BUILD_ID = "1796239050"', 'const __BUILD_ID = "1796240051"', "build")
SRC.write_text(s, encoding="utf8"); print("ok")
