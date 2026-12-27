#!/usr/bin/env python3
"""mentelocale Pordenone (info e biglietti) nella pagina Eventi e nella sezione eventi FVG. Rilanciabile."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker" / "worker.patched.mjs"
U = "https://www.mentelocale.it/pordenone/"
w = original = W.read_text(encoding="utf8")

# 1) pagina Eventi: script iniettato, incorporato come stringa JSON
C = ROOT / "tools" / "fvg-link-client.js"
js = C.read_text(encoding="utf8")
if U not in js:
    old = "</span></a>';\n      }"
    assert js.count(old) == 1
    new = js.replace(old, "</span></a>'\n          + '<p style=\"margin:.8rem 0 0;line-height:1.5\">' + {it: \"Informazioni e biglietti sugli eventi in regione\", en: \"Information and tickets for events in the region\", de: \"Infos und Tickets zu Veranstaltungen in der Region\", sl: \"Informacije in vstopnice za dogodke v deželi\"}[lg] + ': <a href=\"" + U + "\" target=\"_blank\" rel=\"noopener noreferrer\" style=\"color:inherit;text-decoration:underline\">mentelocale Pordenone</a></p>';\n      }")
    hits = [(a, json.dumps(new, ensure_ascii=a)[1:-1]) for a in (True, False) if w.count(json.dumps(js, ensure_ascii=a)[1:-1]) == 1]
    assert hits, "fvg-link-client non trovato nel Worker"
    a, enc = hits[0]
    w = w.replace(json.dumps(js, ensure_ascii=a)[1:-1], enc)
    C.write_text(new, encoding="utf8")

# 2) sezione eventi della pagina Friuli Venezia Giulia
P = ROOT / "tools" / "fvg-page.js"
old = '${ev.live ? "" : ` · ${E(X.snap)}`}</p>'
new = '${ev.live ? "" : ` · ${E(X.snap)}`}</p><p class="mm-note" style="margin:0 0 1.2rem">${E({ it: "Informazioni e biglietti sugli eventi in regione", en: "Information and tickets for events in the region", de: "Infos und Tickets zu Veranstaltungen in der Region", sl: "Informacije in vstopnice za dogodke v deželi" }[loc])}: <a class="wr-more" href="' + U + '" target="_blank" rel="noopener noreferrer">mentelocale Pordenone<span class="sr-only"> (${E(__FVG_TXT[loc].ext)})</span></a></p>'
for path in (P, None):
    s = P.read_text(encoding="utf8") if path else w
    if new not in s:
        assert s.count(old) == 1, (path, s.count(old))
        s = s.replace(old, new)
        if path: P.write_text(s, encoding="utf8")
        else: w = s

if w != original:
    m = re.search(r'__BUILD_ID = "(\d+)"', w)
    w = w.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    W.write_text(w, encoding="utf8")
print("ok", len(w) - len(original), "caratteri")
