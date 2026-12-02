#!/usr/bin/env python3
"""Pagina Musica: nuova foto Mellow Mood (i due gemelli, sfondo grigio)."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"music-mellow-mood": "%s", ' % base64.b64encode((ROOT / "assets/site/music-mellow-mood.webp").read_bytes()).decode(), "img")
a = s.index('const __MU_ARTISTS'); i = s.index('"id": "mellow-mood"', a); e = s.index('\n  },', i)
blk = s[i:e]
old_photo = '"photo": "/images/music/mellow-mood.webp"'
assert blk.count(old_photo) == 1
alt = {"it": "I due gemelli dei Mellow Mood, con lunghi dreadlock, in camicia di jeans e giacca mimetica gialla, su sfondo grigio",
       "en": "The Mellow Mood twins with long dreadlocks, one in a denim shirt, the other in a yellow camouflage jacket, against a grey background",
       "de": "Die Mellow-Mood-Zwillinge mit langen Dreadlocks, einer im Jeanshemd, der andere in gelber Tarnjacke, vor grauem Hintergrund",
       "sl": "Dvojčka skupine Mellow Mood z dolgimi dredi, eden v jeans srajci, drugi v rumeni maskirni jakni, na sivem ozadju"}
a0 = blk.index('"alt": {'); a1 = blk.index('}', a0) + 1
nb = blk.replace(old_photo, '"photo": "/letterati/music-mellow-mood.webp?v=1"')
a0 = nb.index('"alt": {'); a1 = nb.index('}', a0) + 1
nb = nb[:a0] + '"alt": ' + json.dumps(alt, ensure_ascii=False) + nb[a1:]
s = s[:i] + nb + s[e:]
rep('__BUILD_ID = "1796257068"', '__BUILD_ID = "1796258069"', "build")
SRC.write_text(s, encoding="utf8"); print("ok")
