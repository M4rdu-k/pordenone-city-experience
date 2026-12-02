import json
P='worker/worker.patched.mjs'
s=open(P,encoding='utf8').read()
js=open('tools/bus-lines-client.js',encoding='utf8').read()
def rep(old,new,l):
    global s
    assert s.count(old)==1,(l,s.count(old)); s=s.replace(old,new)
rep('const __WEBCAM_JS = ','const __BUSLINES_JS = %s;\nconst __WEBCAM_JS = ' % json.dumps(js),'def')
rep('+ __UNESCO_JS + "</script>"','+ __UNESCO_JS + "</script><script>" + __BUSLINES_JS + "</script>"','inject')
rep('__BUILD_ID = "1796263074"','__BUILD_ID = "1796264075"','build')
open(P,'w',encoding='utf8').write(s);print('ok')
