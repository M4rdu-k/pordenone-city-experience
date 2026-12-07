#!/usr/bin/env python3
"""Rimette manifest e srcset dell'hero dopo l'idratazione React (che li azzera lato client).
Eseguire dalla radice del repo: python3 tools/apply_patch_2026-12-07c_idratazione.py"""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")

def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old))
    s = s.replace(old, new)

JS2 = r"""(function(){
if(window.__rev2)return;window.__rev2=1;
var d=document;
function fix(){
  try{
    if(!d.querySelector('link[rel="manifest"]')){var l=d.createElement('link');l.rel='manifest';l.href='/manifest.webmanifest';d.head.appendChild(l);}
    var i=d.querySelector('img[fetchpriority=high]');
    if(i&&i.getAttribute('sizes')!=='min(100vw, 1280px)'){
      var m=/^(.*\/)1920px-([^\/]+)$/.exec(i.getAttribute('src')||'');
      if(m){i.setAttribute('srcset',m[1]+'960px-'+m[2]+' 960w, '+m[1]+'1280px-'+m[2]+' 1280w, '+m[1]+'1920px-'+m[2]+' 1920w');i.setAttribute('sizes','min(100vw, 1280px)');}
    }
  }catch(e){}
}
var t;function soon(){clearTimeout(t);t=setTimeout(fix,150);}
fix();
d.addEventListener('DOMContentLoaded',soon);
window.addEventListener('load',function(){soon();setTimeout(fix,1500);setTimeout(fix,4000);});
try{var mo=new MutationObserver(soon);mo.observe(d.documentElement,{childList:true,subtree:true});setTimeout(function(){mo.disconnect();},15000);}catch(e){}
})();"""

rep('const __REV_CSS =', 'const __REV_JS2 = %s;\nconst __REV_CSS =' % json.dumps(JS2), "js2")
rep('+ __REV_JS + "</script>"', '+ __REV_JS + __REV_JS2 + "</script>"', "wire")
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8")
print("ok build", int(m.group(1)) + 1)
