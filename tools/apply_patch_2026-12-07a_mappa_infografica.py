#!/usr/bin/env python3
"""Mappa 3D: infografica "Pordenone e la spirale di Fibonacci" in fondo alla pagina, sotto la mappa."""
import pathlib, re, base64, json
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old)); s = s.replace(old, new)
rep("const __LIT_IMG = {", 'const __LIT_IMG = {"pordenone-fibonacci": "%s", ' % base64.b64encode((ROOT / "assets/site/pordenone-fibonacci.webp").read_bytes()).decode(), "img")
T = {
 "it": ["Infografica: Pordenone e la spirale di Fibonacci, con spirali dorate sovrapposte alla mappa 3D della città e i dati sul numero aureo.",
        "Infografica: la forma della città letta con la spirale di Fibonacci. Interpretazione grafica a scopo divulgativo: i rapporti indicati sono suggestioni, non misure ufficiali. Tocca l'immagine per ingrandirla.", "si apre in una nuova scheda"],
 "en": ["Infographic: Pordenone and the Fibonacci spiral, with golden spirals laid over the 3D map of the city and data on the golden ratio.",
        "Infographic: the shape of the city seen through the Fibonacci spiral (text in Italian). A graphic interpretation for general interest: the ratios shown are suggestions, not official measurements. Tap the image to enlarge it.", "opens in a new tab"],
 "de": ["Infografik: Pordenone und die Fibonacci-Spirale, mit goldenen Spiralen auf der 3D-Karte der Stadt und Daten zum Goldenen Schnitt.",
        "Infografik: die Form der Stadt im Licht der Fibonacci-Spirale (Text auf Italienisch). Eine grafische Deutung zur Veranschaulichung: Die gezeigten Verhältnisse sind Anregungen, keine amtlichen Messwerte. Tippen Sie auf das Bild, um es zu vergrößern.", "öffnet in neuem Tab"],
 "sl": ["Infografika: Pordenone in Fibonaccijeva spirala, z zlatimi spiralami na 3D-zemljevidu mesta in podatki o zlatem rezu.",
        "Infografika: oblika mesta skozi Fibonaccijevo spiralo (besedilo v italijanščini). Grafična interpretacija za popularizacijo: prikazana razmerja so zamisli, ne uradne meritve. Dotaknite se slike, da jo povečate.", "se odpre v novem zavihku"],
}
tj = json.dumps(T, ensure_ascii=True)
old = '(0, b.jsx)(g.CityMap, {}) }) })] });'
new = ('(0, b.jsx)(g.CityMap, {}) }) }), (() => { const t = ' + tj + '[h2] || ' + tj + '.en; '
       'return (0, b.jsx)("div", { className: "container-page", style: { paddingBottom: "4rem" }, children: (0, b.jsxs)("figure", { id: "infografica-fibonacci", style: { maxWidth: "46rem", margin: "0 auto" }, children: ['
       '(0, b.jsx)("a", { href: "/letterati/pordenone-fibonacci.webp?v=" + __LIT_VER, target: "_blank", rel: "noopener noreferrer", "aria-label": t[0] + " (" + t[2] + ")", style: { display: "block" }, children: '
       '(0, b.jsx)("img", { src: "/letterati/pordenone-fibonacci.webp?v=" + __LIT_VER, width: 1400, height: 1875, alt: t[0], loading: "lazy", decoding: "async", style: { display: "block", width: "100%", height: "auto" } }) }), '
       '(0, b.jsx)("figcaption", { style: { marginTop: ".75rem", fontSize: ".9rem", lineHeight: 1.5 }, children: t[1] })] }) }); })()] });')
rep(old, new, "page")
m = re.search(r'__LIT_VER = "(\d+)"', s); rep(m.group(0), '__LIT_VER = "%d"' % (int(m.group(1)) + 1), "lit-ver")
m = re.search(r'__BUILD_ID = "(\d+)"', s); rep(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), "build")
SRC.write_text(s, encoding="utf8"); print("ok")
