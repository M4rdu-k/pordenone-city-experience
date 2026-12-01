#!/usr/bin/env python3
"""Personaggi: Armando Pizzinato nel gruppo Artisti (fonti: Wikipedia, Ca' Foscari, Artribune, Comune di Pordenone)."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
e = {"id": "pizzinato", "name": "Armando Pizzinato", "group": "artists", "years": "1910 – 2004",
 "bio": {
  "it": "Pittore nato a Maniago nel 1910 e legato a Pordenone, dove si trasferì la sua famiglia. Studiò all'Accademia di Belle Arti di Venezia e nel 1946 fu tra i promotori del Fronte Nuovo delle Arti, con cui espose alla Biennale di Venezia del 1948. Morì a Venezia nel 2004. A Pordenone porta il suo nome la Galleria d'arte moderna e contemporanea di viale Dante, che nel 2013 gli ha dedicato la mostra antologica «Casa e bottega».",
  "en": "Painter born in Maniago in 1910 and tied to Pordenone, where his family moved. He studied at the Academy of Fine Arts in Venice and in 1946 was among the promoters of the Fronte Nuovo delle Arti, with which he exhibited at the 1948 Venice Biennale. He died in Venice in 2004. In Pordenone the Gallery of Modern and Contemporary Art on viale Dante bears his name and in 2013 devoted the retrospective “Casa e bottega” to him.",
  "de": "Maler, 1910 in Maniago geboren und mit Pordenone verbunden, wohin seine Familie zog. Er studierte an der Kunstakademie Venedig und gehörte 1946 zu den Initiatoren der Fronte Nuovo delle Arti, mit der er 1948 auf der Biennale von Venedig ausstellte. Er starb 2004 in Venedig. In Pordenone trägt die Galerie für moderne und zeitgenössische Kunst am Viale Dante seinen Namen und widmete ihm 2013 die Retrospektive „Casa e bottega“.",
  "sl": "Slikar, rojen leta 1910 v Maniagu in povezan s Pordenonom, kamor se je preselila njegova družina. Študiral je na likovni akademiji v Benetkah, leta 1946 pa je bil med pobudniki skupine Fronte Nuovo delle Arti, s katero je razstavljal na beneškem bienalu 1948. Umrl je leta 2004 v Benetkah. V Pordenonu njegovo ime nosi Galerija moderne in sodobne umetnosti na Viale Dante, ki mu je leta 2013 posvetila retrospektivo »Casa e bottega«."},
 "sources": [
  {"name": "Wikipedia — Armando Pizzinato", "url": "https://en.wikipedia.org/wiki/Armando_Pizzinato"},
  {"name": "Università Ca' Foscari Venezia — profilo biografico di Armando Pizzinato", "url": "https://www.unive.it/pag/fileadmin/user_upload/dipartimenti/DSU/doc/Laboratori_Centri/FEBBR19_Pizzinato.pdf"},
  {"name": "Artribune — Armando Pizzinato. Casa e bottega", "url": "https://www.artribune.com/?p=128600"},
  {"name": "Comune di Pordenone — Spazi Cultura Pordenone", "url": "https://biblioteca.comune.pordenone.it/citta/eventi/musei/spazi-cultura-pordenone"}]}
rep(', { id: "odorico", name:', ", " + json.dumps(e, ensure_ascii=True) + ', { id: "odorico", name:', "entry")
rep('const __BUILD_ID = "1796208019";', 'const __BUILD_ID = "1796209020";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
