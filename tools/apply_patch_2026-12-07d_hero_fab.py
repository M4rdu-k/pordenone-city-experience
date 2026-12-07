#!/usr/bin/env python3
"""1) Hero: srcset 960/1280/1920 e sizes generati dal componente React (niente rewrite server: causava
   l'errore di idratazione #418 che cancellava pulsante Accessibilita' e banner cookie).
2) Pulsante/pannello Accessibilita' spostati in basso a destra: non coprono piu' i CTA dell'hero.
Eseguire dalla radice del repo."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
P = ROOT / "tools/a11y-panel.js"
s = W.read_text(encoding="utf-8")

def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old))
    s = s.replace(old, new)

# --- 1a. via il rewrite server dell'hero
rep('''.on("img[fetchpriority=high]", { element(el) {
    const src = el.getAttribute("src") || "";
    if (/^\\/img\\/wc\\/thumb\\/.+\\/1920px-[^/]+$/.test(src)) {
      const at = (w) => src.replace("/1920px-", "/" + w + "px-");
      el.setAttribute("srcset", at(960) + " 960w, " + at(1280) + " 1280w, " + src + " 1920w");
      el.setAttribute("sizes", "min(100vw, 1280px)");
    }
  } }).transform(response);''', '.transform(response);', "hero-rewrite")

# --- 1b. componente immagine (3 copie): 1280w aggiunto e sizes ridotto solo per l'immagine prioritaria
OLD = 'let g = Object.entries(a2.srcset).sort('
NEW = 'let g = Object.entries(e && a2.srcset[1920] && !a2.srcset[1280] ? { ...a2.srcset, 1280: a2.srcset[1920].replace("/1920px-", "/1280px-") } : a2.srcset).sort('
rep(OLD, NEW, "img-srcset", 3)
rep('sizes: c2, alt: f, width: a2.width', 'sizes: e && c2 === "100vw" ? "min(100vw, 1280px)" : c2, alt: f, width: a2.width', "img-sizes", 3)

# --- 1c. JS idratazione: solo manifest (l'hero ora e' coerente lato React)
m = re.search(r'const __REV_JS2 = ("(?:[^"\\]|\\.)*");', s)
import json
js = json.loads(m.group(1))
a = js.index("    var i=d.querySelector('img[fetchpriority=high]');")
b = js.index("  }catch(e){}")
js = js[:a] + js[b:]
s = s.replace(m.group(0), "const __REV_JS2 = %s;" % json.dumps(js), 1)

# --- 2. FAB e pannello a destra
for f in ("#a11y-fab{position:fixed;", "#a11y-p{position:fixed;"):
    rep(f + "left:max(.75rem,env(safe-area-inset-left))", f + "right:max(.75rem,env(safe-area-inset-right))", f)
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8")

p = P.read_text(encoding="utf-8")
for f in ("#a11y-fab{position:fixed;", "#a11y-p{position:fixed;"):
    o = f + "left:max(.75rem,env(safe-area-inset-left))"
    assert p.count(o) == 1, f
    p = p.replace(o, f + "right:max(.75rem,env(safe-area-inset-right))")
P.write_text(p, encoding="utf-8")
print("ok build", int(m.group(1)) + 1)
