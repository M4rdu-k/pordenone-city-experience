#!/usr/bin/env python3
"""Pagina Regione, sezione Giunta regionale: scheda grafica con la dichiarazione di Fedriga sull'occupazione."""
import base64, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")

def rep(old, new):
    global s
    assert s.count(old) == 1, (old, s.count(old))
    s = s.replace(old, new)

assert "__FVG_OCC" not in s, "gia' applicata"
img = base64.b64encode((ROOT / "assets/site/fvg-fedriga-occupazione.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"fvg-fedriga-occupazione": "%s", ' % img)

alt = ["Massimiliano Fedriga sorridente, in abito blu, accanto alla sua dichiarazione",
       "Massimiliano Fedriga smiling, in a blue suit, next to his statement",
       "Massimiliano Fedriga lächelnd im blauen Anzug neben seiner Aussage",
       "Nasmejani Massimiliano Fedriga v modri obleki ob svoji izjavi"]
# testo reale della scritta nell'immagine (WCAG 1.4.5)
quote = ["«Il Friuli Venezia Giulia registra la maggiore crescita relativa dell'occupazione tra le regioni italiane nei primi nove mesi del 2026»",
         "“Friuli Venezia Giulia records the highest relative employment growth among Italian regions in the first nine months of 2026”",
         "„Friaul-Julisch Venetien verzeichnet in den ersten neun Monaten 2026 das höchste relative Beschäftigungswachstum unter den italienischen Regionen“",
         "»Furlanija - Julijska krajina je v prvih devetih mesecih leta 2026 med italijanskimi deželami zabeležila največjo relativno rast zaposlenosti«"]
j = lambda v: json.dumps(v, ensure_ascii=False)
rep('const __FVG_PH = 225;', 'const __FVG_OCC = { alt: %s, quote: %s };\nconst __FVG_PH = 225;' % (j(alt), j(quote)))
rep('<ul class="fv-gj">${gj}</ul>',
    '<ul class="fv-gj">${gj}</ul><figure class="fv-occ"><img src="/letterati/fvg-fedriga-occupazione.webp?v=${__LIT_VER}" width="800" height="1205" alt="${E(__FVG_OCC.alt[ix])}" loading="lazy" decoding="async"/><figcaption><blockquote>${E(__FVG_OCC.quote[ix])}</blockquote><cite>Massimiliano Fedriga</cite></figcaption></figure>')
rep('.fv-res{list-style:none;margin:1rem 0 0', '.fv-occ{max-width:22rem;margin:1.6rem 0}.fv-occ img{display:block;width:100%;height:auto;border-radius:6px}.fv-occ figcaption{margin-top:.8rem;line-height:1.55}.fv-occ blockquote{margin:0}.fv-occ cite{display:block;margin-top:.4rem;font-style:normal;color:#e3b45f}\n.fv-res{list-style:none;margin:1rem 0 0')
m = re.search(r'__BUILD_ID = "(\d+)"', s)
rep(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1))
SRC.write_text(s, encoding="utf8"); print("ok")
