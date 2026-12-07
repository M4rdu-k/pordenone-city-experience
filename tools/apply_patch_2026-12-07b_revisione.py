#!/usr/bin/env python3
"""Revisione estetica/funzionale/accessibilità della home (2026-12-07).

Aggiunge, tramite l'HTMLRewriter centrale del Worker (__litInjectTts):
  - CSS: cifre lining nei titoli (Cormorant usa numeri old-style: "10" si legge "IO"), contrasto AA per oro scuro e
    grigio ardesia, titoli animati senza tagli alle discendenti, area di tocco 44px per "Fonti", elenco fonti più compatto,
    contenuto visibile anche senza JavaScript.
  - JS: semantica del menu (role=dialog, aria-modal, focus trap, resto della pagina inert), alt descrittivi al posto dei
    nomi file, contatori leggibili dagli screen reader, etichetta "Luoghi in mappa", aria-label delle statistiche nella lingua.
  - Head: web app manifest + icone, hero con srcset più leggero (960/1280/1920).
  - Home: JSON-LD Event per i 6 eventi in evidenza (da data/home-events-ld.json).
  - Testi: blocco "Itinerari consigliati" non più segnaposto (it/en/de/sl), eyebrow italiano "Percorsi".
"""
import base64, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
assert "__REV_CSS" not in s, "patch già applicata"


def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old))
    s = s.replace(old, new)


def jsesc(text):
    """Stringa per sorgente JS: non-ASCII -> \\xNN / \\uNNNN (come il resto del Worker)."""
    out = []
    for ch in text:
        o = ord(ch)
        if o < 128:
            out.append(ch)
        elif o < 256:
            out.append("\\x%02X" % o)
        else:
            out.append("\\u%04x" % o)
    return "".join(out)


def jsonesc(text):
    """Stringa per JSON dentro il sorgente (come json.dumps ensure_ascii, senza virgolette)."""
    return json.dumps(text)[1:-1]


# ---------------------------------------------------------------- 1. testi: itinerari
ITIN = {
    "it": "Tre percorsi culturali tra arte, storia, natura e sapori, con soste gastronomiche lungo il tragitto: scegli quello adatto al tempo che hai.",
    "en": "Three cultural routes through art, history, nature and flavours, with food stops along the way: pick the one that fits your time.",
    "de": "Drei Kulturrouten durch Kunst, Geschichte, Natur und Genuss, mit gastronomischen Stopps unterwegs: Wählen Sie die, die zu Ihrer Zeit passt.",
    "sl": "Tri kulturne poti skozi umetnost, zgodovino, naravo in okuse, z gastronomskimi postanki ob poti: izberite tisto, ki ustreza vašemu času.",
}
rep('"empty":"Gli itinerari saranno costruiti su dati geografici reali: durata e distanza verranno calcolate, mai stimate a mano."',
    '"empty":"%s"' % jsesc(ITIN["it"]), "itin-it")
rep('"explore":{"eyebrow":"Explore","title":"Itinerari consigliati"', '"explore":{"eyebrow":"Percorsi","title":"Itinerari consigliati"', "eyebrow-it")
rep('"empty":"Itineraries will be built on real geographic data: duration and distance will be calculated, never estimated by hand."',
    '"empty":"%s"' % jsesc(ITIN["en"]), "itin-en")
# de / sl: JSON con \" e \uXXXX letterali dentro una stringa del Worker
de_old = re.search(r'\\"empty\\": \\"Die Routen werden auf Grundlage echter geografischer Daten erstellt:.*?\\"', s)
sl_old = re.search(r'\\"empty\\": \\"Poti bodo zgrajene na podlagi dejanskih geografskih podatkov:.*?\\"', s)
assert de_old and sl_old
rep(de_old.group(0), '\\"empty\\": \\"%s\\"' % jsonesc(ITIN["de"]), "itin-de")
rep(sl_old.group(0), '\\"empty\\": \\"%s\\"' % jsonesc(ITIN["sl"]), "itin-sl")

# ---------------------------------------------------------------- 2. CSS
REV_CSS = (
    # contrasto AA: oro scuro 4.32:1 -> 5.5:1 su avorio; ardesia 4.22:1 -> >=4.5:1
    ":root{--color-gold-deep:#7a5c1c;--color-slate:#55627a}"
    # cifre lining: Cormorant Garamond ha numeri old-style ("10" = "IO", "13" = "I3")
    'body,body *{font-feature-settings:"lnum" 1}'
    # titoli con reveal: la maschera tagliava discendenti e accenti
    '[data-gsap="split"] span:has(>.gsap-word){padding-block:.14em!important;margin-block:-.14em!important}'
    # "Fonti (n)": area di tocco >= 44px
    "article.card summary{display:list-item;min-height:2.75rem;padding-block:.7rem;cursor:pointer}"
    ".pce-tba{font-style:italic}"
    ".pce-sr{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}"
    # elenco fonti: tre colonne su desktop, righe più basse
    ".pce-chips a{min-height:3rem!important;padding-block:.5rem!important}"
    "@media(min-width:1024px){.pce-chips{grid-template-columns:repeat(3,minmax(0,1fr))!important}}"
)
rep('const __BUILD_ID = "1796279895";', 'const __REV_CSS = %s;\nconst __BUILD_ID = "1796279895";' % json.dumps(REV_CSS), "css")

# ---------------------------------------------------------------- 3. JS
REV_JS = r"""(function(){
if(window.__rev)return;window.__rev=1;
var d=document,lang=(d.documentElement.lang||'it').slice(0,2);
function pick(o){return o[lang]||o.it}
var L={
 menu:{it:'Menu di navigazione',en:'Navigation menu',de:'Navigationsmenü',sl:'Navigacijski meni'},
 nums:{it:'Pordenone City Experience in numeri',en:'Pordenone City Experience in numbers',de:'Pordenone City Experience in Zahlen',sl:'Pordenone City Experience v številkah'},
 mapOld:{it:'Mappa',en:'Map',de:'Karte',sl:'Zemljevid'},
 mapNew:{it:'Luoghi in mappa',en:'Places on the map',de:'Orte auf der Karte',sl:'Kraji na zemljevidu'},
 tba:{it:'Sede da annunciare',en:'Venue to be announced',de:'Veranstaltungsort folgt',sl:'Kraj bo objavljen'},
 prog:{it:'Programmi e orari del giorno',en:"Today's programmes and times",de:'Tagesprogramm und Zeiten',sl:'Dnevni programi in urniki'}
};
function menuEl(){return d.getElementById('mobile-menu')}
function toggle(){return d.querySelector('header button[aria-controls="mobile-menu"]')}
function sync(){
 var m=menuEl(),open=!!m;
 if(m&&!m.__rev){m.__rev=1;m.setAttribute('role','dialog');m.setAttribute('aria-modal','true');if(!m.getAttribute('aria-label'))m.setAttribute('aria-label',pick(L.menu))}
 ['main','footer'].forEach(function(t){var e=d.querySelector(t);if(e&&('inert' in e))e.inert=open});
}
d.addEventListener('keydown',function(e){
 if(e.key!=='Tab')return;var m=menuEl();if(!m)return;
 var f=[].slice.call(m.querySelectorAll('a[href],button:not([disabled]),input:not([disabled]),[tabindex]:not([tabindex="-1"])')).filter(function(x){return x.offsetParent!==null||x===d.activeElement});
 var b=toggle();if(b&&f.indexOf(b)<0)f.unshift(b);
 if(!f.length)return;var first=f[0],last=f[f.length-1];
 if(e.shiftKey&&d.activeElement===first){e.preventDefault();last.focus()}
 else if(!e.shiftKey&&d.activeElement===last){e.preventDefault();first.focus()}
 else if(!m.contains(d.activeElement)&&d.activeElement!==b){e.preventDefault();first.focus()}
},true);
function ready(){return d.readyState==='complete'}
function decorate(){
 // alt descrittivi: sostituisce i nomi file con il titolo della scheda
 [].forEach.call(d.querySelectorAll('main img[alt]'),function(img){
  var a=img.getAttribute('alt');if(!/^[A-Za-z0-9_.-]{4,}$/.test(a)&&!/\d{4}-\d{2}-\d{2}/.test(a))return;
  var c=img.closest('article,li');var h=c&&c.querySelector('h2,h3,h4');var t=h&&h.textContent.trim();if(t)img.setAttribute('alt',t);
 });
 // contatori animati: gli screen reader leggono il valore finale, non il conteggio in corso
 [].forEach.call(d.querySelectorAll('[data-gsap="count"][data-value]'),function(n){
  if(n.__rev)return;n.__rev=1;n.setAttribute('aria-hidden','true');
  var s=d.createElement('span');s.className='pce-sr';s.textContent=n.getAttribute('data-value');n.parentNode.insertBefore(s,n.nextSibling);
 });
 // statistiche: etichetta chiara e aria-label nella lingua della pagina
 var sec=d.querySelector('section[aria-label$="in numeri"]');
 if(sec){sec.setAttribute('aria-label',pick(L.nums));
  [].forEach.call(sec.querySelectorAll('.label'),function(l){if(l.textContent.trim()===pick(L.mapOld))l.textContent=pick(L.mapNew)});}
 // sede da annunciare: resa discreta
 [].forEach.call(d.querySelectorAll('article.card p span'),function(sp){if(sp.children.length===0&&sp.textContent.trim()===pick(L.tba))sp.classList.add('pce-tba')});
 // elenco fonti del giorno: più compatto
 [].forEach.call(d.querySelectorAll('h3.label'),function(h){if(h.textContent.trim()===pick(L.prog)){var u=h.parentNode.querySelector('ul');if(u)u.classList.add('pce-chips')}});
}
var n=0;(function tick(){n++;sync();decorate();if(n<40)setTimeout(tick,n<10?300:1000)})();
new MutationObserver(sync).observe(d.body,{childList:true,subtree:true});
})();"""
assert "`" not in REV_JS and "${" not in REV_JS
rep("const __REV_CSS =", "const __REV_JS = %s;\nconst __REV_CSS =" % json.dumps(REV_JS), "js")

# ---------------------------------------------------------------- 4. manifest + icone
ICONS = {
    "192": (ROOT / "assets/site/pwa-192.png").read_bytes(),
    "512": (ROOT / "assets/site/pwa-512.png").read_bytes(),
    "m512": (ROOT / "assets/site/pwa-maskable-512.png").read_bytes(),
}
MANIFEST = {
    "name": "Pordenone City Experience",
    "short_name": "PN City",
    "description": "Guida digitale indipendente a persone, luoghi, cultura ed eventi di Pordenone.",
    "lang": "it",
    "start_url": "/it",
    "scope": "/",
    "display": "standalone",
    "background_color": "#0c1621",
    "theme_color": "#0c1621",
    "icons": [
        {"src": "/pce-icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/pce-icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/pce-icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}
fn = (
    "const __REV_ICONS = { \"/pce-icon-192.png\": \"%s\", \"/pce-icon-512.png\": \"%s\", \"/pce-icon-maskable-512.png\": \"%s\" };\n"
    "const __REV_MANIFEST = %s;\n"
    "function __revAsset(request) {\n"
    "  const p = new URL(request.url).pathname;\n"
    "  const h = { \"cache-control\": \"public, max-age=86400, s-maxage=86400\", \"x-content-type-options\": \"nosniff\" };\n"
    "  if (p === \"/manifest.webmanifest\") return new Response(request.method === \"HEAD\" ? null : JSON.stringify(__REV_MANIFEST), { headers: { ...h, \"content-type\": \"application/manifest+json; charset=utf-8\" } });\n"
    "  if (__REV_ICONS[p]) {\n"
    "    const bin = atob(__REV_ICONS[p]), u8 = new Uint8Array(bin.length);\n"
    "    for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);\n"
    "    return new Response(request.method === \"HEAD\" ? null : u8, { headers: { ...h, \"content-type\": \"image/png\" } });\n"
    "  }\n"
    "  return null;\n"
    "}\n"
) % (
    base64.b64encode(ICONS["192"]).decode(),
    base64.b64encode(ICONS["512"]).decode(),
    base64.b64encode(ICONS["m512"]).decode(),
    json.dumps(MANIFEST),
)
rep("// ==== fine sitemap ====", fn + "// ==== fine sitemap ====", "manifest-fn")
rep('    if (new URL(request.url).pathname === "/llms.txt") return __llmsResponse(request);\n',
    '    if (new URL(request.url).pathname === "/llms.txt") return __llmsResponse(request);\n'
    '    { const __ra = __revAsset(request); if (__ra) return __ra; }\n', "manifest-route")

# ---------------------------------------------------------------- 5. JSON-LD Event (home)
ld = json.loads((ROOT / "data/home-events-ld.json").read_text(encoding="utf8"))
for lang, evs in ld.items():
    for e in evs:
        assert e["@type"] == "Event" and e["startDate"] <= e.get("endDate", e["startDate"]), e["name"]
rep("const __BUILD_ID", "const __REV_EV = %s;\nconst __BUILD_ID" % json.dumps(ld, ensure_ascii=True, separators=(",", ":")), "ev-const")
rep("    if (!home) graph.push({ \"@type\": \"BreadcrumbList\"",
    "    if (home) for (const ev of (__REV_EV[st.lang] || [])) graph.push(ev);\n"
    "    if (!home) graph.push({ \"@type\": \"BreadcrumbList\"", "ev-graph")

# ---------------------------------------------------------------- 6. rewriter: head, body, hero
rep('el.append("<style>" + __NAV_FIT_CSS + __PF_CSS + "</style>" + __LOGO_HEAD, { html: true });',
    'el.append("<style>" + __NAV_FIT_CSS + __PF_CSS + __REV_CSS + "</style>" + __LOGO_HEAD + __REV_HEAD, { html: true });', "head")
rep('+ __FVGLINK_JS + "</script>", { html: true }); } }).transform(response);',
    '+ __FVGLINK_JS + "</script><script>" + __REV_JS + "</script>", { html: true }); } }).on("img[fetchpriority=high]", { element(el) {\n'
    '    const src = el.getAttribute("src") || "";\n'
    '    if (/^\\/img\\/wc\\/thumb\\/.+\\/1920px-[^/]+$/.test(src)) {\n'
    '      const at = (w) => src.replace("/1920px-", "/" + w + "px-");\n'
    '      el.setAttribute("srcset", at(960) + " 960w, " + at(1280) + " 1280w, " + src + " 1920w");\n'
    '      el.setAttribute("sizes", "min(100vw, 1280px)");\n'
    '    }\n'
    '  } }).transform(response);', "body+hero")
rep("const __REV_CSS =",
    "const __REV_HEAD = '<link rel=\"manifest\" href=\"/manifest.webmanifest\"/><noscript><style>[style*=\"opacity:0\"]{opacity:1!important;transform:none!important}</style></noscript>';\n"
    "const __REV_CSS =", "head-const")

# ---------------------------------------------------------------- 7. build id (invalida la cache di bordo)
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8")
print("ok")
