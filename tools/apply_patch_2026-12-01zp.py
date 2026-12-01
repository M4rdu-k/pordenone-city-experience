#!/usr/bin/env python3
"""Davide Toffolo: nuova foto (fornita dall'utente) in Volti e storie e nella pagina Musica, con testo alternativo aggiornato."""
import base64, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, n, label):
    global s
    if s.count(old) != n: sys.exit(f"OCCORRENZE ATTESE {n}, TROVATE {s.count(old)}: {label}")
    s = s.replace(old, new)
img = "music-toffolo"
b64 = base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"%s": "%s", ' % (img, b64), 1, "img")
rep('/images/music/toffolo.webp', f'/letterati/{img}.webp?v=10', 2, "src")
rep('Davide Toffolo con la maschera bianca a teschio', 'Davide Toffolo con la maschera bianca a teschio, giacca nera e maglietta, davanti alla neve', 2, "it")
rep('Davide Toffolo wearing his white skull mask', 'Davide Toffolo wearing his white skull mask, a black jacket and a t-shirt, in front of snow', 2, "en")
rep('Davide Toffolo mit seiner wei\\u00dfen Totenkopfmaske', 'Davide Toffolo mit seiner wei\\u00dfen Totenkopfmaske, schwarzem Sakko und T-Shirt vor Schnee', 1, "de")
rep('Davide Toffolo s svojo belo masko z lobanjo', 'Davide Toffolo s svojo belo masko z lobanjo, v \\u010drni jakni in majici pred snegom', 1, "sl")
rep('const __BUILD_ID = "1796207018";', 'const __BUILD_ID = "1796208019";', 1, "build")
SRC.write_text(s, encoding="utf8"); print("OK")
