#!/usr/bin/env python3
"""Prestazioni: (1) gli script pesanti delle pagine mappa/eventi/trasporti/gallery/luoghi/scopri non sono piu' incorporati in ogni pagina
(home -37% di HTML): restano inline sulle pagine che li usano, altrove li carica un piccolo loader quando la rotta coincide (anche dopo
navigazione interna); (2) file /_next/static con cache immutabile. Idempotente."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
if "const __LZ_MAP" in s: print("gia' applicato"); raise SystemExit
def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (old[:80], s.count(old))
    s = s.replace(old, new)
LZ = r'''// ==== Script per pagina: caricamento su richiesta (prestazioni) ====
const __LZ_MAP = [[/^\/(it|en|de|sl)\/map\/?$/, ["c3d", "pop", "meteo", "webcam", "unesco"]], [/^\/(it|en|de|sl)\/events\/?$/, ["ev", "meteo", "fiblock", "fvglink"]],
  [/^\/(it|en|de|sl)\/transport\/?$/, ["park", "buslines"]], [/^\/(it|en|de|sl)\/discover\/?$/, ["fvglink"]],
  [/^\/(it|en|de|sl)\/gallery\/?$/, ["sat"]], [/^\/(it\/luoghi-di-interesse|(en|de|sl)\/places-of-interest)\/?$/, ["sat"]]];
const __lzHeavy = (path) => !path || __LZ_MAP.some((m) => m[0].test(path));
const __lz = () => ({ c3d: __C3D_JS, pop: __POP_JS, meteo: __METEO_JS, webcam: __WEBCAM_JS, unesco: __UNESCO_JS, buslines: __BUSLINES_JS, fvglink: __FVGLINK_JS, fiblock: __FI_BLOCK_JS, sat: __SAT_JS, park: __PARK_JS, ev: __EV_JS });
const __lzLoader = () => "(function(){var B=" + JSON.stringify(__BUILD_ID) + ",M=" + "[" + __LZ_MAP.map((m) => "[" + m[0].toString() + "," + JSON.stringify(m[1]) + "]").join(",") + "]" +
  ",L={};function go(){var p=location.pathname;M.forEach(function(m){if(!m[0].test(p))return;m[1].forEach(function(n){if(L[n])return;L[n]=1;var s=document.createElement('script');s.src='/pce-js/'+n+'.js?v='+B;s.async=false;(document.body||document.documentElement).appendChild(s)})})}" +
  "go();['pushState','replaceState'].forEach(function(f){var o=history[f];history[f]=function(){var r=o.apply(this,arguments);setTimeout(go,0);return r}});addEventListener('popstate',go)})();";
'''
rep("function __litInjectTts(response) {", LZ + "function __litInjectTts(response, path = \"\") {")
old_start = s.index('.on("body", { element(el) { el.append("<script>" + __LIT_TTS')
old_end = s.index('{ html: true }); } })', old_start)
new = '''.on("body", { element(el) { const __hv = __lzHeavy(path), S = (j) => "<script>" + j + "</script>"; el.append(S(__LIT_TTS) + S(__STEMMA_JS) + S(__MARQUEE_JS) + S(__VIDEO_JS) + (__hv ? S(__FI_BLOCK_JS) : "") + S(__HDR_FIT_JS) + S(__PIMG_JS) + (__hv ? S(__SAT_JS) + S(__PARK_JS) + S(__EV_JS) : "") + S(__LOGO_JS) + (__hv ? S(__C3D_JS) + S(__POP_JS) : "") + S(__MO_JS) + S(__OCG_JS) + S(__ACB_JS) + S(__HLK_JS) + S(__LBL_JS) + (__hv ? S(__METEO_JS) + S(__WEBCAM_JS) + S(__UNESCO_JS) + S(__BUSLINES_JS) + S(__FVGLINK_JS) : S(__lzLoader())) + S(__REV_JS + __REV_JS2 + __OGGI_JS), '''
s = s[:old_start] + new + s[old_end:]
# chiamata: aggiunge il percorso
c = s.index("__litInjectTts(__chunkRename(")
i = c + len("__litInjectTts("); depth = 1; j = i
while depth:
    ch = s[j]; depth += (ch == "(") - (ch == ")"); j += 1
s = s[:j - 1] + ", new URL(request.url).pathname" + s[j - 1:]
# file su richiesta
rep('  if (read && path === "/pce-gap.js") return plain(__GP_JS, "text/javascript");',
    '  if (read && path === "/pce-gap.js") return plain(__GP_JS, "text/javascript");\n  { const m = /^\\/pce-js\\/([a-z0-9]+)\\.js$/.exec(path), lz = m && __lz(); if (lz && Object.hasOwn(lz, m[1])) return new Response(request.method === "HEAD" ? null : lz[m[1]], { headers: { "content-type": "text/javascript; charset=utf-8", "cache-control": "public, max-age=31536000, immutable", "x-content-type-options": "nosniff" } }); }')
# cache immutabile per i file hashati
rep('  const out = new Response(res.body, res);\n  const set = (k, v) => { if (!out.headers.has(k)) out.headers.set(k, v); };',
    '  const out = new Response(res.body, res);\n  if (res.status === 200 && new URL(request.url).pathname.startsWith("/_next/static/")) out.headers.set("cache-control", "public, max-age=31536000, immutable");\n  const set = (k, v) => { if (!out.headers.has(k)) out.headers.set(k, v); };')
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8"); print("ok build", int(m.group(1)) + 1)
