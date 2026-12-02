import json,re
P='worker/worker.patched.mjs'
s=open(P,encoding='utf8').read()
def rep(old,new,label,n=1):
    global s
    assert s.count(old)==n,(label,s.count(old))
    s=s.replace(old,new)
# 1. pannello
js=open('tools/a11y-panel.js',encoding='utf8').read()
a=s.index('const __MO_JS = ');b=s.index('";\n',a)+3
rep(s[a:a+16],'const __A11Y_JS = '+json.dumps(js)+';\nconst __MO_JS = ','mo-start')
a=s.index('const __MO_JS = ');b=s.index('";\n',a)
s=s[:b]+'" + __A11Y_JS;\n'+s[b+3:]
# 2. lingua de/sl: corpo inglese, TTS inglese
rep(""".replaceAll('data-lang="en-GB"', `data-lang="${U.tts}"`)""","","tts-lang")
rep("""return html.replace('<main id="main" class="flex-1">', `<main id="main" class="flex-1"><p role="note" style=""","""return html.replace('<main id="main" class="flex-1">', `<main id="main" lang="en" class="flex-1"><p role="note" lang="${ui}" style=""","main-lang")
# 3. dichiarazione
j=s.index('const __AC_TXT = ');e=s.index('};\n',j)+1
obj=json.loads(s[j+len('const __AC_TXT = '):e])
D={'it':'2 dicembre 2026','en':'2 December 2026'}
N={'it':{'h':'Strumenti di accessibilità sul sito','b':[['p','In ogni pagina è disponibile il pulsante «Accessibilità» (in basso a sinistra) che apre un pannello con queste funzioni:'],['ul',['Dimensione del testo regolabile fino al 175%.','Modalità ad alto contrasto (si attiva da sola se il dispositivo richiede un contrasto maggiore).','Spaziatura di righe, lettere e parole secondo i parametri WCAG 1.4.12.','Font di lettura più semplice e link sempre sottolineati.','Riduzione delle animazioni (rispetta anche le impostazioni del dispositivo).','Lettura ad alta voce della pagina in italiano, inglese, tedesco e sloveno, con le voci installate sul dispositivo.']],['p','Le preferenze restano solo sul dispositivo dell’utente e non vengono inviate a nessun server.']],
 'st':'Il sito è stato progettato con riferimento alle WCAG 2.2 livello AA e alla norma europea EN 301 549. Controlli automatici (axe-core) sono eseguiti a ogni rilascio sulle pagine principali nelle quattro lingue. I controlli automatici non sostituiscono la verifica manuale: non viene dichiarata una conformità certificata e una verifica indipendente con screen reader (ad esempio NVDA, JAWS, VoiceOver) non è ancora stata completata.',
 'old':'Pertanto, non viene dichiarata una conformità certificata agli standard WCAG 2.2 livello AA.'},
 'en':{'h':'Accessibility tools on the site','b':[['p','Every page has an “Accessibility” button (bottom left) that opens a panel with these features:'],['ul',['Text size adjustable up to 175%.','High-contrast mode (turns on automatically if the device asks for more contrast).','Line, letter and word spacing following WCAG 1.4.12.','A simpler reading font and always-underlined links.','Reduced animations (the device setting is also respected).','Read-aloud of the page in Italian, English, German and Slovenian, using the voices installed on the device.']],['p','Preferences stay on the user’s device only and are not sent to any server.']],
 'st':'The site is designed with reference to WCAG 2.2 level AA and the European standard EN 301 549. Automated checks (axe-core) run at every release on the main pages in all four languages. Automated checks do not replace manual testing: no certified conformance is claimed and an independent test with screen readers (for example NVDA, JAWS, VoiceOver) has not yet been completed.',
 'old':'Therefore, no certified conformance to WCAG 2.2 level AA is declared.'}}
for l in ('it','en'):
    o=obj[l]
    o['lead']=o['lead'].replace('1 dicembre 2026',D[l]).replace('1 December 2026',D[l]); o['upd']=o['upd'].replace('1 dicembre 2026',D[l]).replace('1 December 2026',D[l])
    secs=o['sec']; k=[i for i,x in enumerate(secs) if x['h'] in('Misure previste','Planned measures')][0]
    secs.insert(k+1,{'h':N[l]['h'],'b':N[l]['b']})
    ci=[i for i,x in enumerate(secs) if x['h'] in('Stato di conformità','Conformance status')][0]
    bl=secs[ci]['b']; n=0
    for i,b in enumerate(bl):
        if b[0]=='p' and ('non viene dichiarata' in b[1] or 'no certified conformance' in b[1].lower()): bl[i]=['p',N[l]['st']]; n+=1
    assert n==1,(l,n,[b[1][:40] for b in bl])
s=s[:j]+'const __AC_TXT = '+json.dumps(obj)+s[e:]
# 4. build id
rep('__BUILD_ID = "1796245056"','__BUILD_ID = "1796248059"','build')
open(P,'w',encoding='utf8').write(s)
print('ok')
s=open(P,encoding='utf8').read()
rep('<div class="pv-tw"><table>','<div class="pv-tw" tabindex="0" role="region" aria-label="Cookie"><table>','pvtw')
open(P,'w',encoding='utf8').write(s)
# 5. GDPR: preferenze di accessibilità salvate in locale
s=open(P,encoding='utf8').read()
rep('Non usiamo cookie di profilazione, di marketing o pubblicitari."]]}, {"h": "Funzioni del sito','Non usiamo cookie di profilazione, di marketing o pubblicitari."], ["p", "Le preferenze del pannello Accessibilit\\u00e0 (dimensione del testo, contrasto, ecc.) sono salvate solo nel browser del tuo dispositivo (localStorage) per ricordarle nelle visite successive: non sono inviate a nessun server e puoi cancellarle ripristinando il pannello o i dati del sito."]]}, {"h": "Funzioni del sito','gdpr-it')
rep('We do not use profiling, marketing or advertising cookies."]]}, {"h": "Site features','We do not use profiling, marketing or advertising cookies."], ["p", "The settings of the Accessibility panel (text size, contrast, etc.) are saved only in your device\\u2019s browser (localStorage) so they are remembered on later visits: they are not sent to any server and you can clear them by resetting the panel or the site data."]]}, {"h": "Site features','gdpr-en')
open(P,'w',encoding='utf8').write(s)
print('gdpr ok')
