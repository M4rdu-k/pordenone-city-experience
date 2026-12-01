#!/usr/bin/env python3
"""Livello globale: animazioni sobrie (solo con movimento consentito), focus WCAG 2.2, riparazioni a11y a runtime."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
CSS = r"""
@media (prefers-reduced-motion:no-preference){
@keyframes mo-rise{from{opacity:0;transform:translate3d(0,18px,0)}to{opacity:1;transform:none}}
.atl-hero .inner>*:not(svg){animation:mo-rise .9s cubic-bezier(.2,.7,.2,1) both}
.atl-hero .inner>*:not(svg):nth-child(3){animation-delay:.08s}
.atl-hero .inner>*:not(svg):nth-child(4){animation-delay:.16s}
.atl-hero .inner>*:not(svg):nth-child(5){animation-delay:.24s}
.atl-hero .inner>*:not(svg):nth-child(n+6){animation-delay:.32s}
.wr-card{transition:transform .45s cubic-bezier(.2,.7,.2,1),box-shadow .45s cubic-bezier(.2,.7,.2,1)}
.wr-photo{overflow:hidden}
.wr-photo img{transition:transform 1.1s cubic-bezier(.2,.7,.2,1)}
.wr-card:focus-within{box-shadow:0 18px 40px -24px rgba(12,22,33,.5)}
}
@media (prefers-reduced-motion:no-preference) and (hover:hover){
.wr-card:hover{transform:translateY(-4px);box-shadow:0 18px 40px -22px rgba(12,22,33,.55)}
.wr-card:hover .wr-photo img{transform:scale(1.045)}
}
"""
rep("\n`;\nfunction __atlAuthors(loc, ", CSS + "`;\nfunction __atlAuthors(loc, ", "css")
lit = json.dumps((ROOT / "tools" / "mo-client.js").read_text(encoding="utf8"), ensure_ascii=True)
rep('// ==== fine popolazione ====\n', '// ==== fine popolazione ====\n\n// ==== Movimento e accessibilita (MNC Software Development) ====\nconst __MO_JS = ' + lit + ';\n// ==== fine movimento ====\n', "def")
rep('<script>" + __POP_JS + "</script>', '<script>" + __POP_JS + "</script><script>" + __MO_JS + "</script>', "inject")
rep('const __BUILD_ID = "1796223034";', 'const __BUILD_ID = "1796224035";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
