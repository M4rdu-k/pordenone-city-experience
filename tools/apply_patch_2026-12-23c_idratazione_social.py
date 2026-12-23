#!/usr/bin/env python3
"""Errore React #418 su tutte le pagine Next: il blocco «Seguici» era solo nell'HTML del piede e non in quello di React,
che quindi scartava e ridisegnava la pagina. Ora lo disegna anche __footNav e lo script /pce-social.js, che lo rimetteva
dopo (e lo sovrapponeva al piede dell'app Almanacco), non serve piu'. Rilanciabile."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = s0 = W.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old)); s = s.replace(old, new)

src = (ROOT / "tools/social-footer.js").read_text(encoding="utf8").strip()
END = "// ==== fine Social ===="
a = s.index("// ==== Social: "); b = s.index(END, a) + len(END)
s = s[:a] + src + s[b:]
s = re.sub(r"^const __SOC_JS = .*;\n", "", s, flags=re.M)
s = s.replace('  if (read && path === "/pce-social.js") return plain(__SOC_JS, "text/javascript");\n', "")

if "__socInner(t(" not in s:
    rep('className: "pce-flegal", children: jsx("ul", { className: "pce-flegal-l", children: legal }) })\n',
        'className: "pce-flegal", children: jsx("ul", { className: "pce-flegal-l", children: legal }) }),\n'
        '    jsx("div", { "data-social": "", style: { marginTop: "2rem" }, dangerouslySetInnerHTML: { __html: __socInner(t("footer.legal.follow")) } })\n', "piede React")
    for title, h in (("Informazioni legali", "Seguici"), ("Legal information", "Follow us")):
        rep('"legal":{"title":"%s"' % title, '"legal":{"title":"%s","follow":"%s"' % (title, h), title)
    for title, h in (("Rechtliche Informationen", "Folgen Sie uns"), ("Pravne informacije", "Sledite nam")):
        rep('\\"legal\\": {\\"title\\": \\"%s\\"' % title, '\\"legal\\": {\\"title\\": \\"%s\\", \\"follow\\": \\"%s\\"' % (title, h), title)
if s != s0:
    v = int(re.search(r'__BUILD_ID = "(\d+)"', s)[1]); s = s.replace(f'__BUILD_ID = "{v}"', f'__BUILD_ID = "{v + 1}"', 1)
    W.write_text(s, encoding="utf8")
print("ok", len(s) - len(s0))
