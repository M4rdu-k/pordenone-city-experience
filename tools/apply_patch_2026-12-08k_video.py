import re
P='worker/worker.patched.mjs'
s=open(P,encoding='utf8').read()
def rep(old,new,label):
    global s
    assert s.count(old)==1,(label,s.count(old)); s=s.replace(old,new)
# Search Console (Video): mancava description e uploadDate era senza ora/fuso.
rep('''p = /<published>([^<]+)<\\/published>/.exec(e);
''','''p = /<published>([^<]+)<\\/published>/.exec(e), d = /<media:description>([\\s\\S]*?)<\\/media:description>/.exec(e);
''','regex')
rep('published: p ? p[1].slice(0, 10) : null });','published: p ? p[1].slice(0, 10) : null, at: p ? p[1] : null, desc: d ? __ytDecode(d[1]).replace(/\\s+/g, " ").trim().slice(0, 300) : "" });','campi')
rep('function __ytMonth(d) {','''// description e uploadDate (con fuso) richiesti dai dati strutturati; le copie vecchie hanno solo il giorno.
function __ytLd(v, source) {
  const at = v.at || (v.published ? v.published + "T00:00:00+00:00" : "");
  return { description: v.desc || v.title + " \\u2014 " + source, ...(at ? { uploadDate: at } : {}) };
}
function __ytMonth(d) {''','helper')
rep('...(v.published ? { uploadDate: v.published } : {}) } }))','...__ytLd(v, T.title) } }))','ld')
# nuova chiave di cache: la copia mensile precedente non ha i campi nuovi; resta come riserva.
rep('new Request("https://pce-cache.internal/youtube/" + m);','new Request("https://pce-cache.internal/youtube/v2/" + m);\n  const oldKey = (m) => new Request("https://pce-cache.internal/youtube/" + m);','chiave')
rep('if (cache) { try { const old = await cache.match(key(prev)); if (old) { const o = await old.json(); return { ...o, live: false }; } } catch (e) { } }',
    'if (cache) { for (const k of [key(prev), oldKey(month), oldKey(prev)]) { try { const old = await cache.match(k); if (old) { const o = await old.json(); return { ...o, live: false }; } } catch (e) { } } }','riserva')
s,n=re.subn(r'__BUILD_ID = "(\d+)"',lambda m:'__BUILD_ID = "%d"'%(int(m[1])+1),s); assert n==1
open(P,'w',encoding='utf8').write(s);print('ok')
