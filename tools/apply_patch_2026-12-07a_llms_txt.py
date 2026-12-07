#!/usr/bin/env python3
"""GEO: aggiunge /llms.txt (guida in Markdown per i motori di risposta basati su IA), servito dal Worker come /sitemap.xml."""
import pathlib, re, json
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old)); s = s.replace(old, new)

BASE = "https://pordenonecityexperience.com"
SECTIONS = [
  ("events", "Eventi", "calendario degli eventi a Pordenone"),
  ("origini-della-citta", "Origini", "storia e origini della città"),
  ("discover", "Scopri", "luoghi e percorsi da scoprire"),
  ("map", "Mappa", "mappa interattiva con punti di interesse, filtri e indicazioni"),
  ("culture", "Cultura e Arti", "panoramica culturale"),
  ("musei-mostre", "Musei e mostre", "musei, gallerie e mostre"),
  ("itineraries", "Itinerari", "itinerari tematici"),
  ("atlante-poesia", "Poeti", "atlante della poesia"),
  ("scrittori", "Scrittori", "scrittori legati al territorio"),
  ("artisti", "Artisti", "artisti legati al territorio"),
  ("cinema-fotografia", "Cinema e Fotografia", "cinema e fotografia"),
  ("musica", "Musica", "musicisti e musica"),
  ("radio", "Radio", "radio"),
  ("ricerca-scienza", "Scienza", "ricerca e scienza"),
  ("locali-storici", "Locali", "locali storici"),
  ("meteo-informazioni", "Meteo e notizie", "meteo e informazioni"),
  ("giunta", "Giunta", "giunta e amministrazione"),
  ("fiere", "Fiere", "Pordenone Fiere"),
  ("gallery", "Gallery", "galleria fotografica"),
  ("guide", "Guida alla città", "guida pratica"),
  ("transport", "Mobilità e trasporti", "mobilità e trasporti"),
  ("ospitalita", "Dove dormire", "ospitalità"),
  ("luoghi-di-interesse", "Luoghi di interesse", "luoghi di interesse"),
  ("about", "Il progetto", "chi siamo, fonti e crediti"),
]
lines = [
  "# Pordenone City Experience",
  "",
  "> Guida digitale indipendente a persone, luoghi, cultura ed eventi di Pordenone (solo Comune di Pordenone), con una programmazione speciale per il 2027. Non è un sito istituzionale.",
  "",
  "- Lingue: italiano (/it), inglese (/en), tedesco (/de), sloveno (/sl)",
  "- Immagini: licenza CC BY 4.0, crediti in /it/about",
  "- Mappa: dati OpenStreetMap",
  "- Sitemap: %s/sitemap.xml" % BASE,
  "",
  "## Sezioni",
  "",
]
for slug, name, desc in SECTIONS:
    lines.append("- [%s](%s/it/%s): %s" % (name, BASE, slug, desc))
lines += ["", "## Note legali", "",
  "- [Privacy e cookie](%s/it/privacy)" % BASE,
  "- [Accessibilità](%s/it/accessibilita)" % BASE,
  "- [Note legali](%s/it/note-legali)" % BASE,
  "- [Termini e condizioni](%s/it/termini-e-condizioni)" % BASE, ""]
TXT = "\n".join(lines)
assert "`" not in TXT and "${" not in TXT and "\\" not in TXT

fn = ("function __llmsResponse(request) {\n"
      "  return new Response(request.method === \"HEAD\" ? null : " + json.dumps(TXT, ensure_ascii=False) + ", { headers: { \"content-type\": \"text/plain; charset=utf-8\", \"cache-control\": \"public, max-age=3600, s-maxage=3600\", \"x-content-type-options\": \"nosniff\" } });\n"
      "}\n")
rep("// ==== fine sitemap ====", fn + "// ==== fine sitemap ====", "fn")
rep('    if (new URL(request.url).pathname === "/sitemap.xml") return __sitemapResponse(request);\n',
    '    if (new URL(request.url).pathname === "/sitemap.xml") return __sitemapResponse(request);\n'
    '    if (new URL(request.url).pathname === "/llms.txt") return __llmsResponse(request);\n', "route")
m = re.search(r'__BUILD_ID = "(\d+)"', s)
if m: s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
