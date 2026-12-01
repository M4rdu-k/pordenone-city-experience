#!/usr/bin/env python3
"""Personaggi: Luigi Zuccheri (pittore e scultore) nel gruppo Artisti, con foto fornita dall'utente."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
img = "artists-zuccheri"
b64 = base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"%s": "%s", ' % (img, b64), "img")
e = {"id": "zuccheri", "name": "Luigi Zuccheri", "group": "artists",
 "photo": {"src": f"/letterati/{img}.webp?v=10", "pos": "50% 20%", "alt": {
  "it": "Luigi Zuccheri, con baffi e giacca, mentre osserva una piccola tartaruga che tiene in mano, fotografia in bianco e nero",
  "en": "Luigi Zuccheri, with a moustache and jacket, looking at a small tortoise held in his hand, black-and-white photograph",
  "de": "Luigi Zuccheri, mit Schnurrbart und Jackett, betrachtet eine kleine Schildkröte in seiner Hand, Schwarz-Weiß-Fotografie",
  "sl": "Luigi Zuccheri, z brki in v jopiču, opazuje majhno želvo v roki, črno-bela fotografija"}},
 "years": "1904 – 1974",
 "bio": {
  "it": "Nato a Gemona, si trasferì a San Vito al Tagliamento, dove sviluppò una ricerca pittorica fortemente legata al mondo animale e al paesaggio rurale. Fu anche scultore, in particolare in bronzo. Il catalogo regionale registra disegni conservati al Museo Civico d'Arte di Pordenone.",
  "en": "Born in Gemona, he moved to San Vito al Tagliamento, where he developed a painting practice closely tied to the animal world and the rural landscape. He was also a sculptor, especially in bronze. The regional catalogue lists drawings held at the Civic Art Museum of Pordenone.",
  "de": "In Gemona geboren, zog er nach San Vito al Tagliamento, wo er eine Malerei entwickelte, die eng mit der Tierwelt und der ländlichen Landschaft verbunden ist. Er war auch Bildhauer, vor allem in Bronze. Der regionale Katalog verzeichnet Zeichnungen im Städtischen Kunstmuseum von Pordenone.",
  "sl": "Rojen v Gemoni, se je preselil v San Vito al Tagliamento, kjer je razvil slikarstvo, močno povezano z živalskim svetom in podeželsko pokrajino. Bil je tudi kipar, zlasti v bronu. Deželni katalog navaja risbe, ki jih hrani Mestni umetnostni muzej v Pordenonu."},
 "sources": [
  {"name": "Hyperallergic — Luigi Zuccheri", "url": "https://www.hyperallergic.com/a-mid-century-painter-luigi-zuccheri-showed-a-world-out-of-kilter/"}]}
rep(', { id: "odorico", name:', ", " + json.dumps(e, ensure_ascii=True) + ', { id: "odorico", name:', "entry")
rep('const __BUILD_ID = "1796212023";', 'const __BUILD_ID = "1796213024";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
