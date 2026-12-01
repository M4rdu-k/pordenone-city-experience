#!/usr/bin/env python3
"""Pagina Artisti: Mario Moretti con il suo autoritratto (immagine fornita dall'utente)."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
img = "artists-moretti"
b64 = base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"%s": "%s", ' % (img, b64), "img")
# renderer: nuova variante con immagine webp (p.img)
rep('  const visual = p.portrait\n    ?', '  const visual = p.img\n    ? `<div class="wr-photo"><img src="/letterati/${p.img}.webp?v=10" alt="${__atlEsc(p.alt[loc])}" width="480" height="480" loading="lazy" decoding="async" style="object-position:50% 20%"></div>`\n    : p.portrait\n    ?', "render")
rep('const cap = p.portrait ? "" :', 'const cap = (p.portrait || p.img) ? "" :', "cap")
alt = {"it": "Autoritratto di Mario Moretti: dipinto a olio con il volto di un uomo con baffi, capelli scuri e fondo grigio-azzurro",
  "en": "Self-portrait of Mario Moretti: oil painting of a man's face with a moustache, dark hair and a grey-blue background",
  "de": "Selbstporträt von Mario Moretti: Ölgemälde mit dem Gesicht eines Mannes mit Schnurrbart, dunklem Haar und graublauem Hintergrund",
  "sl": "Avtoportret Maria Morettija: oljna slika moškega obraza z brkami, temnimi lasmi in sivomodrim ozadjem"}
rep('{ g: 2, name: "Mario Moretti", years: "1917–2000",', '{ g: 2, name: "Mario Moretti", img: "%s", alt: %s, years: "1917–2000",' % (img, json.dumps(alt, ensure_ascii=True)), "moretti")
rep('const __BUILD_ID = "1796214025";', 'const __BUILD_ID = "1796215026";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
