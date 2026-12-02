import json
P='worker/worker.patched.mjs'
s=open(P,encoding='utf8').read()
j=s.index('const __LG_TXT = ');e=s.index(';\n',j)
o=json.loads(s[j+17:e])
T={'it':('Licenza delle immagini',[['p','Le fotografie e le immagini pubblicate su Pordenone City Experience sono rilasciate con licenza Creative Commons Attribuzione 4.0 Internazionale (CC BY 4.0): puoi copiarle, ridistribuirle e adattarle, anche per scopi commerciali, citando «Pordenone City Experience / MNC Software Development» e indicando le eventuali modifiche.'],['p','Fanno eccezione le immagini tratte da Wikimedia Commons o da altre fonti che riportano una licenza propria, che resta quella indicata alla fonte. Il catalogo completo è nel repository del sito (docs/crediti-immagini.csv).'],['p','Se sei titolare dei diritti su un’immagine e vuoi chiederne la rettifica o la rimozione, scrivi al contatto indicato in questa pagina.']]),
 'en':('Image licence',[['p','The photographs and images published on Pordenone City Experience are released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0): you may copy, redistribute and adapt them, including for commercial purposes, crediting “Pordenone City Experience / MNC Software Development” and indicating any changes.'],['p','Images taken from Wikimedia Commons or other sources that carry their own licence are the exception and keep the licence stated at the source. The full catalogue is in the site repository (docs/crediti-immagini.csv).'],['p','If you hold the rights to an image and wish to request a correction or removal, write to the contact given on this page.']])}
D={'it':'2 dicembre 2026','en':'2 December 2026'}
for l in ('it','en'):
    x=o[l]; x['sec'].append({'h':T[l][0],'b':T[l][1]})
    for k in ('lead','upd'):
        if k in x: x[k]=x[k].replace('1 dicembre 2026',D[l]).replace('1 December 2026',D[l])
s=s[:j+17]+json.dumps(o)+s[e:]
assert s.count('__BUILD_ID = "1796248059"')==1
s=s.replace('__BUILD_ID = "1796248059"','__BUILD_ID = "1796249060"')
open(P,'w',encoding='utf8').write(s);print('ok')
