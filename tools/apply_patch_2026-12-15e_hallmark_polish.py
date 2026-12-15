#!/usr/bin/env python3
"""Ritocco Hallmark (polish, solo accessibilita' e finitura, nessun cambio di layout o contenuto):
- (focus lasciato com'e': anello oro su alone navy da 6px = 9,5:1, il 1,92:1 del linter misura l'oro sul bianco)
- bordo dei campi form >= 3:1 (WCAG 1.4.11; era navy al 25%)
- pulsanti .min-h-11 davvero alti 44px (la utility non era nel CSS compilato: 38px)
- selezione testo oro/navy, titoli bilanciati, paragrafi senza vedove
Rilanciabile: se il blocco c'e' gia', non fa nulla."""
import pathlib, re
SRC = pathlib.Path(__file__).resolve().parent.parent / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
ANCHOR = "header.sticky>.container-page.h-20{height:6.5rem}}"
BLOCK = (
    "/*hm-polish*/"
    'input[class*="border-navy"],select[class*="border-navy"],textarea[class*="border-navy"]{border-color:#5f6b7a}'
    ".min-h-11{min-height:2.75rem}"
    "::selection{background:#e3b45f;color:#0c1621}"
    "h1,h2,h3{text-wrap:balance}main p,.gp-main p{text-wrap:pretty}"
)
OLDF = re.compile(r"(body )?input:focus-visible,[^{]*\{outline:3px solid #0c1621!important;outline-offset:2px!important;box-shadow:0 0 0 2px #fff\}")
if OLDF.search(s):  # versioni precedenti del blocco: tolta la regola focus
    s = OLDF.sub("", s)
    b = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(b.group(0), '__BUILD_ID = "%d"' % (int(b.group(1)) + 1), 1)
    SRC.write_text(s, encoding="utf8"); print("aggiornato")
elif "/*hm-polish*/" not in s:
    assert s.count(ANCHOR) == 1, s.count(ANCHOR)
    s = s.replace(ANCHOR, ANCHOR + BLOCK)
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
    SRC.write_text(s, encoding="utf8")
    print("ok")
else:
    print("gia' applicato")
