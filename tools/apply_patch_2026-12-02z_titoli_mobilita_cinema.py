#!/usr/bin/env python3
"""Titoli: "Muoversi" -> "Mobilità e trasporti"; "Cinema e foto" -> "Cinema e Fotografia" (it/en/de/sl); contrasto badge linee bus."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    if s.count(old) != n: sys.exit(f"ANCORA ({s.count(old)} != {n}): {label}")
    s = s.replace(old, new)
MT = {"it": "Mobilità e trasporti", "en": "Mobility and transport", "de": "Mobilität und Verkehr", "sl": "Mobilnost in prevoz"}
CF = {"it": "Cinema e Fotografia", "en": "Cinema and photography", "de": "Kino und Fotografie", "sl": "Film in fotografija"}
# IT
rep('"transport":"Muoversi","toffolo"', f'"transport":"{MT["it"]}","toffolo"', "it nav")
rep('"move":{"title":"Muoversi"', f'"move":{{"title":"{MT["it"]}"', "it move")
rep('"transport":{"eyebrow":"Muoversi"', f'"transport":{{"eyebrow":"{MT["it"]}"', "it eyebrow")
rep('href=\\"/it/transport\\">Muoversi</a>', f'href=\\"/it/transport\\">{MT["it"]}</a>', "it footer")
# EN
rep('"transport":"Getting around","toffolo"', f'"transport":"{MT["en"]}","toffolo"', "en nav")
rep('"move":{"title":"Get around"', f'"move":{{"title":"{MT["en"]}"', "en move")
rep('"transport":{"eyebrow":"Getting around"', f'"transport":{{"eyebrow":"{MT["en"]}"', "en eyebrow")
rep('href=\\"/en/transport\\">Getting around</a>', f'href=\\"/en/transport\\">{MT["en"]}</a>', "en footer")
rep('{"href": "/en/transport", "n": "20", "t": "Getting around"}', f'{{"href": "/en/transport", "n": "20", "t": "{MT["en"]}"}}', "en atl")
rep('"Getting around": ["Unterwegs", "Prevoz"]', f'"{MT["en"]}": ["{MT["de"]}", "{MT["sl"]}"]', "tr")
# DE
rep('href=\\"/de/transport\\">Unterwegs</a>', f'href=\\"/de/transport\\">{MT["de"]}</a>', "de footer")
rep('{"href": "/de/transport", "n": "20", "t": "Unterwegs"}', f'{{"href": "/de/transport", "n": "20", "t": "{MT["de"]}"}}', "de atl")
rep('\\"transport\\": \\"Unterwegs\\", \\"toffolo\\"', f'\\"transport\\": \\"{MT["de"]}\\", \\"toffolo\\"', "de nav")
rep('\\"move\\": {\\"title\\": \\"Unterwegs\\"', f'\\"move\\": {{\\"title\\": \\"{MT["de"]}\\"', "de move")
rep('\\"transport\\": {\\"eyebrow\\": \\"Unterwegs\\"', f'\\"transport\\": {{\\"eyebrow\\": \\"{MT["de"]}\\"', "de eyebrow")
# SL
rep('href=\\"/sl/transport\\">Prevoz</a>', f'href=\\"/sl/transport\\">{MT["sl"]}</a>', "sl footer")
rep('{"href": "/sl/transport", "n": "20", "t": "Prevoz"}', f'{{"href": "/sl/transport", "n": "20", "t": "{MT["sl"]}"}}', "sl atl")
rep('\\"transport\\": \\"Prevoz\\", \\"toffolo\\"', f'\\"transport\\": \\"{MT["sl"]}\\", \\"toffolo\\"', "sl nav")
rep('\\"move\\": {\\"title\\": \\"Prevoz\\"', f'\\"move\\": {{\\"title\\": \\"{MT["sl"]}\\"', "sl move")
rep('\\"transport\\": {\\"eyebrow\\": \\"Prevoz\\"', f'\\"transport\\": {{\\"eyebrow\\": \\"{MT["sl"]}\\"', "sl eyebrow")
# CINEMA
rep('"cinema-fotografia":"Cinema e foto"', f'"cinema-fotografia":"{CF["it"]}"', "it c")
rep('{"href": "/it/cinema-fotografia", "n": "11", "t": "Cinema e foto"}', f'{{"href": "/it/cinema-fotografia", "n": "11", "t": "{CF["it"]}"}}', "it c atl")
rep('"cinema-fotografia":"Cinema & photo"', f'"cinema-fotografia":"{CF["en"]}"', "en c")
rep('{"href": "/en/cinema-photography", "n": "11", "t": "Cinema & photo"}', f'{{"href": "/en/cinema-photography", "n": "11", "t": "{CF["en"]}"}}', "en c atl")
rep('"Cinema & photo": ["Kino & Foto", "Film in foto"], ', '', "tr c")
rep('\\"cinema-fotografia\\": \\"Kino & Foto\\"', f'\\"cinema-fotografia\\": \\"{CF["de"]}\\"', "de c")
rep('{"href": "/de/cinema-photography", "n": "11", "t": "Kino & Foto"}', f'{{"href": "/de/cinema-photography", "n": "11", "t": "{CF["de"]}"}}', "de c atl")
rep('\\"cinema-fotografia\\": \\"Film in foto\\"', f'\\"cinema-fotografia\\": \\"{CF["sl"]}\\"', "sl c")
rep('{"href": "/sl/cinema-photography", "n": "11", "t": "Film in foto"}', f'{{"href": "/sl/cinema-photography", "n": "11", "t": "{CF["sl"]}"}}', "sl c atl")
# badge linee bus: contrasto
js = (ROOT / "tools/bus-lines-client.js").read_text(encoding="utf8")
a = s.index("const __BUSLINES_JS = "); b = s.index("\nconst __WEBCAM_JS = ")
s = s[:a] + "const __BUSLINES_JS = " + json.dumps(js) + ";" + s[b:]
rep('__BUILD_ID = "1796264075"', '__BUILD_ID = "1796265076"', "build")
SRC.write_text(s, encoding="utf8"); print("ok")
