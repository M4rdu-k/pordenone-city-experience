#!/usr/bin/env python3
"""Imprese: classifica per fatturato e vertici; Confcommercio: presidente (dati forniti dall'editore)."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
a = s.index("const __ECO = ") + len("const __ECO = "); b = s.index(";\nconst __ECO_CSS", a)
E = json.loads(s[a:b])
def mln(v, l): return ("€ %s mln" % v.replace(",", ".") if l == "en" else "€ %s mln" % v)
CEO = {"it": "CEO", "en": "CEO", "de": "CEO", "sl": "CEO"}
PRS = {"it": "Presidente", "en": "President", "de": "Präsident", "sl": "Predsednik"}
CHR = {"it": "CEO / Pres.", "en": "CEO / Chair", "de": "CEO / Vors.", "sl": "CEO / pred."}
MD = {"it": "AD", "en": "MDs", "de": "Geschäftsführer", "sl": "direktorja"}
PDG = {"it": "Pres. / DG", "en": "Chair / GM", "de": "Vors. / GF", "sl": "pred. / GD"}
DIR = {"it": "Direzione: Famiglia Conti", "en": "Management: the Conti family", "de": "Leitung: Familie Conti", "sl": "Vodstvo: družina Conti"}
GRP = {"it": "Gruppo Nidec GA (Pres. R. Bristotti)", "en": "Nidec GA group (Chair R. Bristotti)", "de": "Gruppe Nidec GA (Vors. R. Bristotti)", "sl": "Skupina Nidec GA (pred. R. Bristotti)"}
CG = {"it": "CEO Gruppo", "en": "Group CEO", "de": "Konzern-CEO", "sl": "CEO skupine"}
rows = [("361,7", lambda l: f"{CHR[l]}: Ricardo Bristotti"), ("337,8", lambda l: f"{CEO[l]}: Paolo Schira"), ("142,7", lambda l: GRP[l]),
        ("120,0", lambda l: f"{MD[l]}: A. Sgorbini / F. Piersanti"), ("79,0", lambda l: f"{PRS[l]}: Duilio Sina"), ("58,3", lambda l: f"{CEO[l]}: Mauro Moro"),
        ("58,2", lambda l: f"{PRS[l]}: Paolo Castagna"), ("43,4", lambda l: f"{PDG[l]}: Maurizio Sist"), ("42,8", lambda l: DIR[l]), ("41,1", lambda l: f"{CG[l]}: Jens Breu")]
INTRO = {"it": "Classifica delle imprese con sede legale nel Comune di Pordenone per fatturato, dagli ultimi bilanci depositati.",
         "en": "Ranking of companies with a registered office in the municipality of Pordenone by revenue, from the latest filed accounts.",
         "de": "Rangliste der Unternehmen mit Rechtssitz in der Gemeinde Pordenone nach Umsatz, laut den zuletzt hinterlegten Bilanzen.",
         "sl": "Lestvica podjetij s sedežem v občini Pordenon po prihodkih, po zadnjih deponiranih bilancah."}
NOTE = {"it": "Fatturati e vertici dai bilanci depositati e dagli organi sociali. Vertici e recapiti cambiano: verifica sempre presso i singoli enti.",
        "en": "Revenue and leadership from filed accounts and governing bodies. Leaders and contact details change: always check with each organisation.",
        "de": "Umsätze und Führungspersonen laut hinterlegten Bilanzen und Gesellschaftsorganen. Führungspersonen und Kontaktdaten ändern sich: bitte immer bei der jeweiligen Einrichtung prüfen.",
        "sl": "Prihodki in vodstva po deponiranih bilancah in organih družb. Vodstva in kontakti se spreminjajo: vedno preverite pri posamezni ustanovi."}
PIL = {"it": "Presidente: Fabio Pillon", "en": "President: Fabio Pillon", "de": "Präsident: Fabio Pillon", "sl": "Predsednik: Fabio Pillon"}
for l, d in E.items():
    d["note"] = NOTE[l]
    for sec in d["secs"]:
        if sec["id"] == "imprese":
            sec["i"] = INTRO[l]; assert len(sec["items"]) == 10
            for k, (it, (v, f)) in enumerate(zip(sec["items"], rows), 1):
                it["n"] = f"{k}. {it['n']}"; it["r"] = f"{mln(v, l)} · {f(l)}"
        if sec["id"] == "associazioni":
            for it in sec["items"]:
                if it["n"] == "Confcommercio Ascom Pordenone": it["r"] = PIL[l]
s = s[:a] + json.dumps(E, ensure_ascii=True) + s[b:]
old = 'const __BUILD_ID = "1796197008";'; assert s.count(old) == 1
s = s.replace(old, 'const __BUILD_ID = "1796198009";')
SRC.write_text(s, encoding="utf8"); print("OK")
