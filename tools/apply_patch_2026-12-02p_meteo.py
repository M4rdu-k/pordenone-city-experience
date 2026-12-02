import json,re
P='worker/worker.patched.mjs'
s=open(P,encoding='utf8').read()
w=open('widgets/meteo-widget.html',encoding='utf8').read()
code=re.search(r'<script>(.*)</script>',w,re.S).group(1)
loader='''(function () {
  if (!/^\\/(it|en|de|sl)\\/(events|map)\\/?$/.test(location.pathname)) return;
  var W = %s, n = 0;
  function go() {
    if (document.getElementById("pce-meteo-wrap")) return;
    var h = document.querySelector("main > header"); if (!h) return;
    var d = document.createElement("div"); d.id = "pce-meteo-wrap"; d.className = "container-page"; d.style.cssText = "padding-top:1.5rem";
    d.innerHTML = '<div id="pce-meteo" data-lat="45.9568" data-lon="12.6612" data-city="Pordenone"></div>';
    h.insertAdjacentElement("afterend", d);
    try { (new Function(W))(); } catch (e) {}
  }
  var t = setInterval(function () { go(); if (++n > 40) clearInterval(t); }, 500);
  setInterval(go, 3000);
})();''' % json.dumps(code)
def rep(old,new,label):
    global s
    assert s.count(old)==1,(label,s.count(old)); s=s.replace(old,new)
rep('function __litInjectTts(response) {','const __METEO_JS = %s;\nfunction __litInjectTts(response) {' % json.dumps(loader),'def')
rep('+ __MO_JS + "</script><script>" + __OCG_JS + "</script>"','+ __MO_JS + "</script><script>" + __OCG_JS + "</script><script>" + __METEO_JS + "</script>"','inject')
rep('__BUILD_ID = "1796252063"','__BUILD_ID = "1796253064"','build')
open(P,'w',encoding='utf8').write(s);print('ok')
