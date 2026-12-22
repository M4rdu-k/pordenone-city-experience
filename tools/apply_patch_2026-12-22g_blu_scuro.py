#!/usr/bin/env python3
"""Sfondi del sito: torna la tinta blu di prima (piu' spenta), un gradino piu' scura. Anche il disco del logo in testata, home e footer. Icone, poster e file da scaricare restano nel blu del tondo. Rilanciabile."""
import base64, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W, T = ROOT / "worker/worker.patched.mjs", ROOT / "tools"
BLU = {"071b51": "0f213d", "05143d": "0a1729", "0e275f": "13294b", "122d6b": "183257", "123070": "1a3762", "1d4288": "23467a",
       "1b3669": "182e50", "213e73": "1d3659", "183060": "152a49", "27457c": "233f66"}

def scuro(s):
    s = re.sub(r"(#|%%23)(%s)\b" % "|".join(BLU), lambda m: m[1] + BLU[m[2].lower()], s, flags=re.I)
    # stessa lunghezza: i dati di pagina di React contano i byte
    return re.sub(r"(rgba?\()07(, ?)27(, ?)81\b", r"\g<1>15\g<2>33\g<3>61", s)

SRC = ["download-page.js", "fvg-link-client.js", "aut-page.js", "pop-client.js", "natura-page.js", "oggi-client.js", "media-page.js", "webcam-client.js", "bus-lines-client.js", "mo-client.js",
       "pce-skin.css", "unesco-client.js", "a11y-panel.js", "fvg-page.js", "make_porfido.py", "c3d-client.js", "scuole-page.js", "sport-page.js", "../widgets/meteo-widget.html"]
for n in SRC:
    p = T / n; t = p.read_text(encoding="utf8"); new = scuro(t)
    if new != t: p.write_text(new, encoding="utf8")

L = W.read_text(encoding="utf8").split("\n")
s = "\n".join(l if l.startswith("const __DL_SVG = ") else scuro(l) for l in L)
for k, f in {"logo-stemma": "stemma.webp", "logo-full": "full.webp"}.items():
    data = base64.b64encode((ROOT / "assets/site/logo" / f).read_bytes()).decode()
    s, n = re.subn(r'"%s": "[A-Za-z0-9+/=]+"' % k, lambda m: '"%s": "%s"' % (k, data), s); assert n == 1, k
# indirizzi nuovi, altrimenti nei browser resta in cache il logo di prima
V13 = lambda t: re.sub(r"(logo-(?:stemma|full)\.webp\?v=)12\b", r"\g<1>13", t)
s = V13(s).replace("3qon-egcubcce-p21.js", "3qon-egcubcce-p22.js")
for F in (T / "data/footer.json", T / "pce-skin.css"): F.write_text(V13(F.read_text(encoding="utf8")), encoding="utf8")
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(m.group(1)) + 1)
