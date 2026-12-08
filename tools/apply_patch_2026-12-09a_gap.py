#!/usr/bin/env python3
"""Incorpora tools/gap-layer.js (+ gap-client.js, gap.css, data/pages.json) nel Worker e ritocca il nastro scorrevole.
Rilanciabile: sostituisce il blocco esistente. Ogni esecuzione che cambia qualcosa aumenta __BUILD_ID."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker" / "worker.patched.mjs"
s = original = W.read_text(encoding="utf8")
read = lambda p: (ROOT / p).read_text(encoding="utf8")

def once(old, new, label):
    global s
    if new in s:
        return
    assert s.count(old) == 1, (label, s.count(old))
    s = s.replace(old, new)

data = json.dumps(json.loads(read("data/pages.json")), ensure_ascii=False, separators=(",", ":")).replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
block = ("// ==== inizio dati schede ====\nconst __GP_DATA = " + data + ";\nconst __GP_JS = " + json.dumps(read("tools/gap-client.js")) +
         ";\nconst __GP_CSS = " + json.dumps(read("tools/gap.css")) + ";\n" + read("tools/gap-layer.js"))
if "// ==== inizio dati schede ====" in s:
    a, b = s.index("// ==== inizio dati schede ===="), s.index("// ==== fine schede e FAQ ====\n") + len("// ==== fine schede e FAQ ====\n")
    s = s[:a] + block + s[b:]
else:
    once("var __worker_inner = {", block + "var __worker_inner = {", "blocco")
once("{ const __nm = /^\\/(it|en|de|sl)\\/natura-parchi", "{ const __gpr = await __gpPage(request, env); if (__gpr) return __gpr; }\n    { const __nm = /^\\/(it|en|de|sl)\\/natura-parchi", "route")
# pipeline: __gpFetch passa il suo ritocco HTML a __seoFix
once("async function __seoFix(request, response) {", "async function __seoFix(request, response, extra) {", "seofix-firma")
once("return new Response(__sfHtml(await response.text(), new URL(request.url).pathname), { status: 200, headers });",
     "const p = new URL(request.url).pathname, h = __sfHtml(await response.text(), p);\n  return new Response(extra ? await extra(h, p) : h, { status: 200, headers });", "seofix-corpo")
final = "await __gpFetch(request, env, __BUILD_ID, async (extra) => await __seoFix(request, await __worker_inner.fetch(request, env, ctx), extra))"
if final not in s:
    plain = "await __seoFix(request, await __worker_inner.fetch(request, env, ctx))"
    wrapped = "await __gpFetch(request, env, __BUILD_ID, async () => " + plain + ")"
    once(wrapped if wrapped in s else plain, final, "pipeline")
once(r"const __EC_PATH = /^\/(it|en|de|sl)(\/[a-z0-9-]+)?\/?$/;", r"const __EC_PATH = /^\/(it|en|de|sl)(\/[a-z0-9-]+|\/(eventi|mappa)\/[a-z0-9-]+)?\/?$/;", "cache schede")
# nastro: una sola copia nel render del server
once('"data-gsap": "marquee", children: [e2, e2] })', '"data-gsap": "marquee", children: [e2] })', "marquee-ssr")

# nastro lato browser: cloni = span inerti, pulsante con aria-pressed ed etichette esplicite
m = re.search(r'^const __MARQUEE_JS = ("(?:[^"\\]|\\.)*");', s, re.M)
js = json.loads(m.group(1))
def jrep(old, new, label):
    global js
    if new in js:
        return
    assert js.count(old) == 1, (label, js.count(old))
    js = js.replace(old, new)
jrep("if(g>0)ul.setAttribute('aria-hidden','true');", "if(g>0){ul.setAttribute('aria-hidden','true');ul.inert=true}", "inert")
jrep("var a=document.createElement('a');a.href=", "var a=document.createElement(g>0?'span':'a');if(g==0)a.href=", "span")
jrep("if(g>0)a.tabIndex=-1;else a.setAttribute", "if(g==0)a.setAttribute", "tabindex")
jrep("it:['Pausa','Riprendi']", "it:['Pausa animazione','Riprendi animazione']", "etichette")
jrep("b.textContent=P[0];b.onclick=function(){b.textContent=P[nav.classList.toggle('is-paused')?1:0]}",
     "b.textContent=P[0];b.setAttribute('aria-pressed','false');b.onclick=function(){var on=nav.classList.toggle('is-paused');b.textContent=P[on?1:0];b.setAttribute('aria-pressed',String(on))}", "pressed")
# i cloni sono span: stesso stile dei link
js = js.replace(".pce-mq-g a{display:block;", ".pce-mq-g a,.pce-mq-g span{display:block;").replace(".pce-mq-g li:nth-child(even) a{font-style", ".pce-mq-g li:nth-child(even) a,.pce-mq-g li:nth-child(even) span{font-style")
s = s[:m.start()] + "const __MARQUEE_JS = " + json.dumps(js) + ";" + s[m.end():]

if s != original:
    b = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(b.group(0), '__BUILD_ID = "%d"' % (int(b.group(1)) + 1), 1)
    W.write_text(s, encoding="utf8")
print("ok", len(s) - len(original), "byte")
