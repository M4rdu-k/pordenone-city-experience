#!/usr/bin/env python3
"""Sportivi: nuova foto di Giada Rossi (fornita dall'utente) con testo alternativo aggiornato."""
import base64, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
b64 = base64.b64encode((ROOT / "assets/site/sport-rossi.webp").read_bytes()).decode()
m = re.search(r'"sport-rossi": "[A-Za-z0-9+/=]+"', s); assert m
s = s[:m.start()] + '"sport-rossi": "%s"' % b64 + s[m.end():]
rep('"src": "/letterati/sport-rossi.webp?v=9"', '"src": "/letterati/sport-rossi.webp?v=10"', "src")
rep('Fotografia di Giada Rossi, capelli biondi raccolti, con una sciarpa tricolore sulla giacca scura', 'Fotografia di Giada Rossi, sorridente, con capelli biondi e maglia blu della nazionale con il logo FITET, in una palestra', "it")
rep('Photograph of Giada Rossi, blonde hair tied back, wearing a tricolour scarf over a dark jacket', 'Photograph of Giada Rossi, smiling, with blonde hair and a blue national-team shirt with the FITET logo, in a gym', "en")
rep('Foto von Giada Rossi mit zur\\u00fcckgebundenen blonden Haaren und einem Trikolore-Schal \\u00fcber einer dunklen Jacke', 'Foto von Giada Rossi, l\\u00e4chelnd, mit blonden Haaren und blauem Nationalmannschaftstrikot mit FITET-Logo, in einer Turnhalle', "de")
rep('Fotografija Giade Rossi z zvezanimi blond lasmi in trobojnico okoli vratu \\u010dez temno jakno', 'Fotografija nasmejane Giade Rossi z blond lasmi in modro reprezentan\\u010dno majico z logotipom FITET v telovadnici', "sl")
rep('const __BUILD_ID = "1796202013";', 'const __BUILD_ID = "1796203014";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
