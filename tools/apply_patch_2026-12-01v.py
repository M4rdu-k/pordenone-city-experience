#!/usr/bin/env python3
"""Guida alla citta: il censimento delle strutture ricettive compare sotto la sezione Ristoranti.
Frammento servito da /api/censimento/{it|en}, inserito dopo l'idratazione (nessun nodo React toccato)."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)

BLOCK = r'''// ==== Guida: censimento ricettivo sotto i ristoranti (MNC Software Development) ====
function __ocFragment(request) {
  const m = new URL(request.url).pathname.match(/^\/api\/censimento\/(it|en)$/);
  if (!m) return null;
  const loc = m[1], T = Object.assign({}, __ATL_TXT[loc], __OS_TXT[loc]);
  const css = __ATL_STYLE.split("\n").filter((l) => /^(:root|\.atl-listen|\.atl-head|\.atl-h2|\.atl-p\{)/.test(l)).join("\n");
  let h = __ocSection(loc, T).replace('<section id=', '<section data-oc-g="1" id=').replace('class="atl-sec"', 'class="mt-14 scroll-mt-28"').replace('<div class="container-page">', "<div>").replace('<script>' + __OC_JS + '</script>', "");
  const body = `<style>${css}${__OS_STYLE}${__OC_STYLE}</style>${h}<script>${__OC_JS}</script>`;
  return new Response(body, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "public, max-age=300" } });
}
const __OCG_JS = "(function(){if(window.__ocGuide)return;window.__ocGuide=1;function hyd(e){for(var k in e){if(k.indexOf('__reactFiber')===0||k.indexOf('__reactProps')===0)return true}return false}var n=0;function go(){var r=document.getElementById('cat-restaurants');if(!r||!hyd(r)||document.querySelector('[data-oc-g]'))return;var sec=r.closest('section');if(!sec||!sec.parentNode)return;if(window.__ocBusy)return;window.__ocBusy=1;var lg=document.documentElement.lang==='it'?'it':'en';fetch('/api/censimento/'+lg).then(function(x){return x.text()}).then(function(h){if(document.querySelector('[data-oc-g]'))return;var d=document.createElement('div');d.innerHTML=h;var fr=document.createDocumentFragment();var sc=[];while(d.firstChild){var c=d.firstChild;if(c.nodeName==='SCRIPT'){sc.push(c.textContent);d.removeChild(c)}else fr.appendChild(c)}sec.parentNode.insertBefore(fr,sec.nextSibling);sc.forEach(function(t){var e=document.createElement('script');e.textContent=t;document.body.appendChild(e)})}).catch(function(){window.__ocBusy=0})}setInterval(go,900);setTimeout(go,600);addEventListener('load',go)})();";
'''
rep('// ==== fine ospitalità ====', '// ==== fine ospitalità ====\n' + BLOCK, "blocco guida")
rep('    if (new URL(request.url).pathname.startsWith("/img/wm/")) {',
    '    if (new URL(request.url).pathname.startsWith("/api/censimento/")) { const __ocf = __ocFragment(request); if (__ocf) return __ocf; }\n    if (new URL(request.url).pathname.startsWith("/img/wm/")) {', "route")
rep('__LOGO_JS + "</script>", { html: true }); } }).transform(response);',
    '__LOGO_JS + "</script><script>" + __OCG_JS + "</script>", { html: true }); } }).transform(response);', "body script")
rep('const __BUILD_ID = "1796182421";', 'const __BUILD_ID = "1796183422";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
