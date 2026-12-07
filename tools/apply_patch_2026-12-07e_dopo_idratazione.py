#!/usr/bin/env python3
"""Il JS di revisione (REV_JS) modificava il DOM durante l'idratazione React -> errore #418 -> React
ricostruiva la pagina cancellando pulsante Accessibilita' e banner cookie. Ora parte solo a idratazione finita
(nodo del footer con chiave __reactFiber) o dopo 8 s. Eseguire dalla radice del repo."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")

def patch_const(name, edits):
    global s
    m = re.search(r'const %s = ("(?:[^"\\]|\\.)*");' % name, s)
    js = json.loads(m.group(1))
    for old, new in edits:
        assert js.count(old) == 1, (name, old[:40], js.count(old))
        js = js.replace(old, new)
    s = s.replace(m.group(0), "const %s = %s;" % (name, json.dumps(js)), 1)

patch_const("__REV_JS", [(
    "var n=0;(function tick(){n++;sync();decorate();if(n<40)setTimeout(tick,n<10?300:1000)})();\nnew MutationObserver(sync).observe(d.body,{childList:true,subtree:true});",
    "function hyd(){var f=d.querySelector('footer');if(!f)return false;for(var k in f){if(k.indexOf('__reactFiber')===0)return true}return false}\n"
    "function go(){var n=0;(function tick(){n++;sync();decorate();if(n<40)setTimeout(tick,n<10?300:1000)})();\n"
    "new MutationObserver(sync).observe(d.body,{childList:true,subtree:true});}\n"
    "var t0=Date.now();(function wait(){if(d.readyState==='complete'&&(hyd()||Date.now()-t0>8000))setTimeout(go,1500);else setTimeout(wait,200)})();",
)])
patch_const("__REV_JS2", [
    ("  try{\n", "  if(d.readyState!=='complete')return;\n  try{\n"),
    ("fix();\nd.addEventListener('DOMContentLoaded',soon);\n", ""),
])
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8")
print("ok build", int(m.group(1)) + 1)
