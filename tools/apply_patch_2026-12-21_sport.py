#!/usr/bin/env python3
"""Pagina /xx/sport-asd (menu n. 26) e scheda del maestro Andrea Stoppa in Scopri > Volti e storie.
Rilanciabile: se gia' applicata aggiorna solo pagina e dati. NON rilanciare apply_patch_2026-12-09a_gap.py: cancella ritocchi successivi del Worker."""
import base64, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = original = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old)); s = s.replace(old, new)

data = json.dumps(json.loads((ROOT / "data" / "sport.json").read_text(encoding="utf8")), ensure_ascii=False, separators=(",", ":")).replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
block = "const __SPT_DATA = " + data + ";\n" + (ROOT / "tools" / "sport-page.js").read_text(encoding="utf8")
SLUG, END = "sport-asd", "// ==== fine Sport e ASD ====\n"

if "__sptPage" in s:
    a = s.index("const __SPT_DATA = ")
    s = s[:a] + block + s[s.index(END, a) + len(END):]
else:
    NAMES = {"en": "Sport and clubs", "it": "Sport e ASD", "de": "Sport und Vereine", "sl": "\\u0160port in dru\\u0161tva"}
    s, n = re.subn(r'("download",\s*"scuole-circoli")\]', lambda m: m[1] + ', "%s"]' % SLUG, s)
    assert n == 3, ("chiavi menu", n)
    order = iter(["en", "it", "de", "sl"])
    s, n = re.subn(r'(\\?")scuole-circoli\\?":( ?)\\?"(?:Schools and clubs|Scuole e circoli|Schulen und Klubs|(?:\\u0160|Š)ole in klubi)\\?"',
                   lambda m: m[0] + "," + m[2] + m[1] + SLUG + m[1] + ":" + m[2] + m[1] + NAMES[next(order)] + m[1], s)
    assert n == 4, ("etichette menu", n)
    chunk = re.search(r'__NAV_CHUNK_NEW = "/_next/static/chunks/3qon-egcubcce-p(\d+)\.js"', s)
    rep(chunk[0], chunk[0].replace("-p%s.js" % chunk[1], "-p%d.js" % (int(chunk[1]) + 1)), "chunk")
    for ui, name in (("it", "Sport e ASD"), ("en", "Sport and clubs"), ("de", "Sport und Vereine"), ("sl", "Šport in društva")):
        s, n = re.subn(r'(\{"href": "/%s/scuole-circoli", "n": "25", "t": "[^"]*"\})' % ui,
                       lambda m: m[1] + ', {"href": "/%s/%s", "n": "26", "t": "%s"}' % (ui, SLUG, name), s)
        assert n == 1, ("atl nav", ui, n)
    rep('["transport", "giunta", "scuole-circoli",', '["transport", "giunta", "scuole-circoli", "sport-asd",', "footer")
    rep('"download", "scuole-circoli", "",', '"download", "scuole-circoli", "%s", "",' % SLUG, "sitemap")
    rep("\\n- [Download](https://pordenonecityexperience.com/it/download)",
        "\\n- [Sport e ASD](https://pordenonecityexperience.com/it/sport-asd): associazioni sportive, palestre e impianti di Pordenone\\n- [Download](https://pordenonecityexperience.com/it/download)", "llms")
    rep("var __worker_inner = {", block + "var __worker_inner = {", "block")
    rep("    { const __dm = /^\\/(it|en|de|sl)\\/download",
        '    { const __sp = /^\\/(it|en|de|sl)\\/sport-asd\\/?$/.exec(new URL(request.url).pathname); if (__sp && (request.method === "GET" || request.method === "HEAD")) { const __pr = await __sptPage(request, __sp[1]); if (__pr) return __pr; } }\n'
        "    { const __dm = /^\\/(it|en|de|sl)\\/download", "route")

# ---- scheda Andrea Stoppa (Scopri, gruppo Sport)
if '"id": "stoppa"' not in s:
    BIO = {
     "it": ["Andrea Stoppa è un maestro di arti marziali di Pordenone. È l'insegnante responsabile della ASD Centro Studi Arti Marziali, conosciuta come Shinbudokai, dove si praticano karate Kyokushin a contatto pieno e Jiu-Jitsu brasiliano.",
            "Secondo il sito della scuola è stato campione italiano assoluto di karate Kyokushinkai nel 1999, 2000, 2002 e 2003. Nel 1999 a Tokyo si è classificato ai Campionati del Mondo Open. Insegna difesa personale nelle scuole dal 1997.",
            "Nel 2000 è stato a Tokyo nella sede centrale del Daido Juku, poi si è avvicinato al Kyokushin della scuola Kenbukai, diretta dal Maestro Masahiro Kaneko.",
            "Nel 2021 Kaicho Kaneko gli ha conferito il quinto dan di karate Kyokushin Kenbukai, grado che comporta il titolo di Shihan. Il sito indica inoltre gradi in judo, Jiu-Jitsu brasiliano, jujitsu e Kudo."],
     "en": ["Andrea Stoppa is a martial arts teacher from Pordenone. He is the head instructor of ASD Centro Studi Arti Marziali, known as Shinbudokai, where students practise full-contact Kyokushin karate and Brazilian Jiu-Jitsu.",
            "According to the school's website he was Italian open champion in Kyokushinkai karate in 1999, 2000, 2002 and 2003. In 1999 he placed at the Open World Championships in Tokyo. He has taught self-defence in schools since 1997.",
            "In 2000 he went to the Daido Juku headquarters in Tokyo, and later moved to the Kenbukai school of Kyokushin, led by Master Masahiro Kaneko.",
            "In 2021 Kaicho Kaneko awarded him the fifth dan in Kyokushin Kenbukai karate, a rank that carries the title of Shihan. The website also lists ranks in judo, Brazilian Jiu-Jitsu, jujitsu and Kudo."],
     "de": ["Andrea Stoppa ist Kampfsportlehrer aus Pordenone. Er ist verantwortlicher Lehrer der ASD Centro Studi Arti Marziali, bekannt als Shinbudokai, wo Vollkontakt-Karate im Kyokushin-Stil und Brazilian Jiu-Jitsu trainiert werden.",
            "Laut der Website der Schule war er 1999, 2000, 2002 und 2003 italienischer Gesamtmeister im Kyokushinkai-Karate. 1999 platzierte er sich bei der offenen Weltmeisterschaft in Tokio. Seit 1997 unterrichtet er Selbstverteidigung an Schulen.",
            "Im Jahr 2000 war er in der Zentrale des Daido Juku in Tokio und wandte sich später der Kenbukai-Schule des Kyokushin unter Meister Masahiro Kaneko zu.",
            "2021 verlieh ihm Kaicho Kaneko den fünften Dan im Kyokushin-Kenbukai-Karate, mit dem der Titel Shihan verbunden ist. Die Website nennt außerdem Grade in Judo, Brazilian Jiu-Jitsu, Jujitsu und Kudo."],
     "sl": ["Andrea Stoppa je učitelj borilnih veščin iz Pordenona. Je odgovorni inštruktor društva ASD Centro Studi Arti Marziali, znanega kot Shinbudokai, kjer vadijo karate Kyokushin s polnim kontaktom in brazilski jiu-jitsu.",
            "Po navedbah spletne strani šole je bil v letih 1999, 2000, 2002 in 2003 italijanski absolutni prvak v karateju Kyokushinkai. Leta 1999 se je uvrstil na odprtem svetovnem prvenstvu v Tokiu. Od leta 1997 poučuje samoobrambo v šolah.",
            "Leta 2000 je bil na sedežu organizacije Daido Juku v Tokiu, pozneje pa se je posvetil šoli Kenbukai sloga Kyokushin, ki jo vodi mojster Masahiro Kaneko.",
            "Leta 2021 mu je Kaicho Kaneko podelil peti dan karateja Kyokushin Kenbukai, s katerim je povezan naziv Shihan. Spletna stran navaja tudi stopnje v judu, brazilskem jiu-jitsuju, jujitsuju in kudu."]}
    person = {"id": "stoppa", "name": "Andrea Stoppa", "group": "sport", "featured": True, "bio": {k: "\n\n".join(v) for k, v in BIO.items()},
        "photo": {"src": "/letterati/sport-stoppa.webp?v=1", "w": 210, "h": 300,
                  "alt": {"it": "Andrea Stoppa in karategi bianco davanti ai pannelli Kyokushin Kenbukai", "en": "Andrea Stoppa in a white karate gi in front of Kyokushin Kenbukai banners", "de": "Andrea Stoppa im weißen Karate-Gi vor Bannern von Kyokushin Kenbukai", "sl": "Andrea Stoppa v belem kimonu pred panoji Kyokushin Kenbukai"},
                  "zoom": {"it": "Apri la foto a grandezza intera (si apre in una nuova scheda)", "en": "Open the photo full size (opens in a new tab)", "de": "Foto in voller Größe öffnen (öffnet in neuem Tab)", "sl": "Odpri fotografijo v polni velikosti (odpre se v novem zavihku)"},
                  "credit": {"it": "Foto fornita al sito", "en": "Photo supplied to the site", "de": "Foto für die Website bereitgestellt", "sl": "Fotografija, posredovana spletnemu mestu"}},
        "video": {"id": "KP1Sm-WRhIY", "title": "Kyokushin Karate - Intervista al Maestro Andrea Stoppa", "channel": {"label": {k: "Bunbu - Mente e Corpo" for k in BIO}, "url": "https://www.youtube.com/@bunbu-menteecorpo"}},
        "link": {"url": "/sport-asd#sp-shinbudokai", "label": "Shinbudokai"},
        "sources": [{"name": "Shinbudokai – Il maestro", "url": "https://www.shinbudokai.it/il-maestro/"}, {"name": "Shinbudokai – Quinto dan per Stoppa (2021)", "url": "https://www.shinbudokai.it/karate-quinto-dan-per-stoppa/"},
                    {"name": "Shinbudokai – Intervista (2020)", "url": "https://www.shinbudokai.it/un-intervista-a-sensei-andrea-stoppa/"}]}
    b = base64.b64encode((ROOT / "assets/site/sport-stoppa.webp").read_bytes()).decode()
    person["photo"]["w"], person["photo"]["h"] = __import__("PIL.Image", fromlist=["x"]).open(ROOT / "assets/site/sport-stoppa.webp").size
    rep("const __LIT_IMG = {", 'const __LIT_IMG = {"sport-stoppa": "%s", ' % b, "foto")
    rep('{"id": "pitter"', json.dumps(person, ensure_ascii=True) + ', {"id": "pitter"', "scheda")
    # le schede estese mostrano anche video e collegamento, come quelle brevi
    rep('className: "mt-3 text-slate-deep", children: t2 }, i2))] })',
        'className: "mt-3 text-slate-deep", children: t2 }, i2)), a2.link ? (0, b.jsxs)(j.f, { href: a2.link.url, className: "mt-4 inline-flex min-h-11 items-center font-medium text-navy underline decoration-gold underline-offset-4", children: [e2("common.more"), ": ", a2.link.label] }) : null, a2.video ? (0, b.jsx)(k.YouTubeEmbed, { id: a2.video.id, title: a2.video.title, channel: { label: (0, h.O)(a2.video.channel.label, m2), url: a2.video.channel.url } }) : null] })', "scheda estesa")

# sottomenu "Sport e ASD" nel menu a gruppi (stessa riga aggiunta in tools/gap-client.js)
m = re.search(r'^const __GP_JS = ("(?:[^"\\]|\\.)*");', s, re.M)
js = json.loads(m[1])
if '["Sport e ASD"' not in js:
    assert js.count('    ["Guida pratica",') == 1
    js = js.replace('    ["Guida pratica",', '    ["Sport e ASD", ["sport-asd"]],\n    ["Guida pratica",')
    s = s[:m.start(1)] + json.dumps(js) + s[m.end(1):]

if s != original:
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    SRC.write_text(s, encoding="utf8")
print("ok", len(s) - len(original), "byte")
