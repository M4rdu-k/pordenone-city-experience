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
b = base64.b64encode((ROOT / "assets/site/il-pordenone-ritratto.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"il-pordenone-ritratto": "%s", ' % b, "img")
alt = {"it": "Ritratto xilografico di Giovanni Antonio de' Sacchis, detto il Pordenone, in una cornice architettonica con figura allegorica della pittura e la scritta «Gio. Ant. Licinio da Pordenone pittore»",
       "en": "Woodcut portrait of Giovanni Antonio de' Sacchis, known as Il Pordenone, in an architectural frame with an allegorical figure of painting and the caption “Gio. Ant. Licinio da Pordenone pittore”",
       "de": "Holzschnitt-Porträt von Giovanni Antonio de' Sacchis, genannt Il Pordenone, in einem architektonischen Rahmen mit allegorischer Figur der Malerei und der Inschrift „Gio. Ant. Licinio da Pordenone pittore“",
       "sl": "Lesorezni portret Giovannija Antonia Pordenoneja, imenovanega Il Pordenone, v arhitekturnem okvirju z alegorično podobo slikarstva in napisom »Gio. Ant. Licinio da Pordenone pittore«"}
photo = {"src": "/letterati/il-pordenone-ritratto.webp?v=9", "contain": True, "alt": alt}
rep('name: "Giovanni Antonio de' Sacchis, detto il Pordenone", group: "artists", ', 'name: "Giovanni Antonio de' Sacchis, detto il Pordenone", group: "artists", photo: %s, ' % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796168407";', 'const __BUILD_ID = "1796169408";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
