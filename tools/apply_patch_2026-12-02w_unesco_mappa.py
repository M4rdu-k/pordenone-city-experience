import json
P='worker/worker.patched.mjs'
s=open(P,encoding='utf8').read()
js=open('tools/unesco-client.js',encoding='utf8').read()
def rep(old,new,l):
    global s
    assert s.count(old)==1,(l,s.count(old)); s=s.replace(old,new)
rep('const __WEBCAM_JS = ','const __UNESCO_JS = %s;\nconst __WEBCAM_JS = ' % json.dumps(js),'def')
rep('+ __WEBCAM_JS + "</script>"','+ __WEBCAM_JS + "</script><script>" + __UNESCO_JS + "</script>"','inject')
rep('__BUILD_ID = "1796260071"','__BUILD_ID = "1796261072"','build')
open(P,'w',encoding='utf8').write(s);print('ok')
