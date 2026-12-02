P='worker/worker.patched.mjs'
s=open(P,encoding='utf8').read()
def rep(old,new,l):
    global s
    assert s.count(old)==1,(l,s.count(old)); s=s.replace(old,new)
rep('''<p>${__atlEsc(x.bio[loc])}</p>${x.link && x.link.url.startsWith("/") && x.id === "davide-toffolo" ? `<a href="/${loc}${x.link.url}">${T.profile} →</a>` : ""}</div></li>`''',
'''<p>${__atlEsc(x.bio[loc])}</p>${x.link && x.link.url.startsWith("/") && x.id === "davide-toffolo" ? `<a href="/${loc}${x.link.url}">${T.profile} →</a>` : ""}${__MU_YT[x.id] ? `<div class="os-act">${ext("https://www.youtube.com/results?search_query=" + encodeURIComponent(__MU_YT[x.id]), loc === "it" ? "Cerca su YouTube" : "Search on YouTube")}</div>` : ""}</div></li>`''','tpl')
rep('function __muPage(loc, css) {','const __MU_YT = { "great-complotto": "The Great Complotto Pordenone", "davide-toffolo": "Davide Toffolo", "remo-anzovino": "Remo Anzovino", "tarm": "Tre Allegri Ragazzi Morti", "mellow-mood": "Mellow Mood reggae", "prozac": "Prozac+ band", "sick-tamburo": "Sick Tamburo", "california": "Coma_Cose", "bobby-solo": "Bobby Solo" };\nfunction __muPage(loc, css) {','def')
rep('__BUILD_ID = "1796254065"','__BUILD_ID = "1796255066"','build')
open(P,'w',encoding='utf8').write(s);print('ok')
