#!/usr/bin/env python3
"""WCAG 2.5.3: i link lingua mostrano "IT" ma il nome accessibile e' "Italiano": ora "IT - Italiano"."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W, P = ROOT / "worker" / "worker.patched.mjs", ROOT / "tools" / "a11y-panel.js"
s, js = W.read_text(encoding="utf8"), P.read_text(encoding="utf8")
m = re.search(r'^const __A11Y_JS = ("(?:[^"\\]|\\.)*");', s, re.M)
assert json.loads(m.group(1)) == js
old = '    if (g && g.tagName === "DIV") g.insertBefore(fab, g.lastElementChild); else D.body.appendChild(fab);\n'
assert js.count(old) == 1
new = old + '''    D.querySelectorAll("a[hreflang][aria-label]").forEach(function (a) {
      var v = (a.textContent || "").trim(), l = a.getAttribute("aria-label");
      if (v && !new RegExp("^" + v.replace(/[^\\wÀ-ÿ]/g, "") + "(?![A-Za-zÀ-ÿ])", "i").test(l)) a.setAttribute("aria-label", v + " - " + l);
    });
'''
js = js.replace(old, new)
s = s.replace(m.group(0), "const __A11Y_JS = " + json.dumps(js) + ";", 1)
b = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(b.group(0), '__BUILD_ID = "%d"' % (int(b.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); P.write_text(js, encoding="utf8"); print("ok")
