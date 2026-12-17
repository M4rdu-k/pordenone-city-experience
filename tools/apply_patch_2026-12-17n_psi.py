#!/usr/bin/env python3
"""PageSpeed: (1) la fascia 'Oggi a Pordenone' (iniettata prima dell'h1) non usa piu' h2/h3 ma <p>: l'ordine dei titoli parte dall'h1;
(2) /pce-gap.js (URL con ?v=<build>) cache 1 anno immutabile. Idempotente."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
def rep(a, b, n=1):
    global s
    if b in s and a not in s: return
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b)
rep('var h = el(\\"h2\\", null, L.h); h.id = \\"pce-oggi-h\\";', 'var h = el(\\"p\\", \\"oh2\\", L.h); h.id = \\"pce-oggi-h\\";')
rep('var h3 = el(\\"h3\\", null, L.now);', 'var h3 = el(\\"p\\", \\"oh3\\", L.now);')
rep('.pce-oggi h2{', '.pce-oggi .oh2{')
rep('.pce-oggi h3{', '.pce-oggi .oh3{')
a = 'if (read && path === "/pce-gap.js") return plain(__GP_JS, "text/javascript");'
b = 'if (read && path === "/pce-gap.js") { const r = plain(__GP_JS, "text/javascript"); r.headers.set("cache-control", "public, max-age=31536000, immutable"); return r; }'
rep(a, b)

# (3) hero della home in WebP (-55% a parita' di larghezza): le 3 larghezze sono incorporate nel Worker (base64, nessun asset da caricare)
import base64
if "__HERO_WEBP" not in s:
    D = {w: base64.b64encode((ROOT / f"tools/hero/corso-{w}.webp").read_bytes()).decode() for w in (960, 1280, 1920)}
    block = ("// ==== hero home in WebP ====\nconst __HERO_WEBP = " + repr(D).replace("'", '"') + ";\nconst __HERO_BIN = {};\n"
      "function __heroImage(path) {\n  const m = /^\\/img\\/hero\\/corso-(960|1280|1920)\\.webp$/.exec(path);\n  if (!m) return null;\n"
      "  let b = __HERO_BIN[m[1]];\n  if (!b) { const t = atob(__HERO_WEBP[m[1]]); b = new Uint8Array(t.length); for (let i = 0; i < t.length; i++) b[i] = t.charCodeAt(i); __HERO_BIN[m[1]] = b; }\n"
      "  return new Response(b, { headers: { \"content-type\": \"image/webp\", \"cache-control\": \"public, max-age=31536000, immutable\", \"x-content-type-options\": \"nosniff\", \"cross-origin-resource-policy\": \"same-site\" } });\n}\n// ==== fine hero ====\n")
    mark = "// ==== fine proxy immagini ===="
    assert s.count(mark) == 1
    s = s.replace(mark, mark + "\n" + block)
    a = '    if (/^\\/img\\/(wc|yt)\\//.test(new URL(request.url).pathname)) {'
    assert s.count(a) == 1
    s = s.replace(a, '    { const __hi = __heroImage(new URL(request.url).pathname); if (__hi) return __hi; }\n' + a)
    old = 'srcset: { 960: "/img/wc/thumb/4/46/Corso_Vittorio_Emanuele_II_Pordenone.JPG/960px-Corso_Vittorio_Emanuele_II_Pordenone.JPG", 1920: "/img/wc/thumb/4/46/Corso_Vittorio_Emanuele_II_Pordenone.JPG/1920px-Corso_Vittorio_Emanuele_II_Pordenone.JPG", 3648:'
    new = 'srcset: { 960: "/img/hero/corso-960.webp", 1280: "/img/hero/corso-1280.webp", 1920: "/img/hero/corso-1920.webp", 3648:'
    assert s.count(old) == 3
    s = s.replace(old, new)
# (4) nuova build: cache di bordo e snapshot D1 si rigenerano
if 'const __BUILD_ID = "1796280969"' not in s:
    assert s.count('const __BUILD_ID = "1796280968"') == 1
    s = s.replace('const __BUILD_ID = "1796280968"', 'const __BUILD_ID = "1796280969"')
W.write_text(s, encoding="utf-8")
print("ok")
