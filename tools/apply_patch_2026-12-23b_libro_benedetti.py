#!/usr/bin/env python3
"""Libro «Storia di Pordenone» di Andrea Benedetti (Internet Archive) nella pagina Download e nella scheda Benedetti di Scopri,
con riga nell'informativa privacy (archive.org imposta cookie, quindi si carica solo all'apertura). Rilanciabile."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = original = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old)); s = s.replace(old, new)

# 1) pagina Download
page = (ROOT / "tools" / "download-page.js").read_text(encoding="utf8").strip()
START, END = page.split("\n", 1)[0], page.rsplit("\n", 1)[-1]
assert START.startswith("// ====") and END.startswith("// ==== fine") and s.count(START) == s.count(END) == 1
s = s[:s.index(START)] + page + s[s.index(END) + len(END):]

if "a2.book ?" not in s:
    # 2) scheda in Scopri: componente server, il lettore parte solo aprendo <details>
    book = {"id": "261455", "title": "Andrea Benedetti, Storia di Pordenone (Internet Archive)",
            "label": {"it": "Sfoglia «Storia di Pordenone» di Andrea Benedetti", "en": "Browse “Storia di Pordenone” by Andrea Benedetti (in Italian)",
                      "de": "„Storia di Pordenone“ von Andrea Benedetti lesen (Italienisch)", "sl": "Prelistajte »Storia di Pordenone« Andree Benedettija (v italijanščini)"}}
    rep('id: "benedetti", name: "Famiglia Benedetti", group: "families", ', 'id: "benedetti", name: "Famiglia Benedetti", group: "families", book: ' + json.dumps(book) + ", ", "scheda")
    VID = "a2.video ? (0, b.jsx)(k.YouTubeEmbed, {"
    rep(VID, 'a2.book ? (0, b.jsxs)("details", { className: "mt-5", children: [(0, b.jsx)("summary", { className: "cursor-pointer py-3 font-medium text-navy underline decoration-gold underline-offset-4", children: (0, h.O)(a2.book.label, m2) }), '
        '(0, b.jsx)("iframe", { src: `https://archive.org/embed/${a2.book.id}`, title: a2.book.title, loading: "lazy", allowFullScreen: true, className: "w-full bg-white", style: { height: "min(80vh, 32rem)", border: 0 } })] }) : null, ' + VID, "lettore", 2)
    # 3) privacy
    for old, new in (
        ("Sezione Download: i video si caricano da YouTube (youtube-nocookie.com) solo dopo che premi play.", "Libro «Storia di Pordenone»: il lettore si carica da Internet Archive (archive.org) solo quando lo apri; da quel momento Internet Archive riceve il tuo indirizzo IP e può impostare propri cookie."),
        ("Download section: videos load from YouTube (youtube-nocookie.com) only after you press play.", "Book “Storia di Pordenone”: the reader loads from Internet Archive (archive.org) only when you open it; from then on Internet Archive receives your IP address and may set its own cookies."),
        ("Bereich Download: Videos werden erst nach dem Klick auf Play von YouTube (youtube-nocookie.com) geladen.", "Buch „Storia di Pordenone“: Der Reader wird erst beim Öffnen vom Internet Archive (archive.org) geladen; ab dann erhält das Internet Archive Ihre IP-Adresse und kann eigene Cookies setzen."),
        ("Razdelek Download: videoposnetki se naložijo z YouTuba (youtube-nocookie.com) šele, ko pritisneš predvajanje.", "Knjiga »Storia di Pordenone«: bralnik se naloži z Internet Archive (archive.org) šele, ko ga odprete; od takrat Internet Archive prejme vaš naslov IP in lahko nastavi svoje piškotke.")):
        a, b = json.dumps(old), json.dumps(new)
        assert s.count(a) >= 1, old
        s = s.replace(a, a + ", " + b)
    rep("testo con video della canzone Pordenone Nostra, in formato 9:16", "testo con video della canzone Pordenone Nostra, in formato 9:16; lettore del libro Storia di Pordenone di Andrea Benedetti (Internet Archive)", "llms")

if s != original:
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    SRC.write_text(s, encoding="utf8")
print("ok", len(s) - len(original), "caratteri")
