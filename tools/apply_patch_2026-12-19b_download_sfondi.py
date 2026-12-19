#!/usr/bin/env python3
"""Download: 11 nuove foto 9:16 (Peratoner interno rosso e altre) e il video «Una passeggiata a Pordenone». Tocca tools/download-page.js e la copia nel worker. Idempotente."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"; D = ROOT / "tools/download-page.js"
PHOTOS = [
 ["peratoner-interno-rosso", "Pasticceria Peratoner, l’interno rosso", "Pasticceria Peratoner, the red interior", "Pasticceria Peratoner, der rote Innenraum", "Slaščičarna Peratoner, rdeča notranjost"],
 ["leone-ghirlande", "Il leone e le ghirlande", "The lion and the garlands", "Der Löwe und die Girlanden", "Lev in girlande"],
 ["cassa-di-risparmio", "Cassa di Risparmio, l’angolo curvo", "Cassa di Risparmio, the curved corner", "Cassa di Risparmio, die gerundete Ecke", "Cassa di Risparmio, zaobljeni vogal"],
 ["portici-panchina", "La panchina sotto i portici", "The bench under the arcades", "Die Bank unter den Lauben", "Klop pod arkadami"],
 ["campanile-mattoni", "Campanile in mattoni", "Brick bell tower", "Backstein-Glockenturm", "Opečni zvonik"],
 ["san-marco-cielo-uno", "San Marco: campanile e facciata (1)", "St Mark’s: bell tower and façade (1)", "San Marco: Campanile und Fassade (1)", "Sv. Marko: zvonik in pročelje (1)"],
 ["san-marco-cielo-due", "San Marco: campanile e facciata (2)", "St Mark’s: bell tower and façade (2)", "San Marco: Campanile und Fassade (2)", "Sv. Marko: zvonik in pročelje (2)"],
 ["fiume-inverno", "Il fiume in inverno", "The river in winter", "Der Fluss im Winter", "Reka pozimi"],
 ["ponte-bagnato", "Il ponte dopo la pioggia", "The bridge after the rain", "Die Brücke nach dem Regen", "Most po dežju"],
 ["viole-acqua", "Viole del pensiero sull’acqua", "Pansies by the water", "Stiefmütterchen am Wasser", "Mačehe ob vodi"],
 ["gabbiano-riviera", "Il gabbiano sulla Riviera", "The gull on the Riviera", "Die Möwe an der Riviera", "Galeb na Rivieri"],
]
VID = ["video-passeggiata", "pordenone-passeggiata", "Una passeggiata a Pordenone", {
 "it": ["Video verticale 9:16 di 5 secondi, a colori e senza audio: alberi sul fiume, viole del pensiero, il campanile di San Marco e un viale alberato.", "Scarica il video (MP4)", "Una passeggiata a Pordenone: video, alberi sul fiume, viole del pensiero, il campanile di San Marco e un viale alberato"],
 "en": ["Vertical 9:16 video, 5 seconds, in colour, no sound: trees by the river, pansies, St Mark’s bell tower and a tree-lined avenue.", "Download the video (MP4)", "A walk in Pordenone: video of trees by the river, pansies, St Mark’s bell tower and a tree-lined avenue"],
 "de": ["Vertikales 9:16-Video, 5 Sekunden, in Farbe, ohne Ton: Bäume am Fluss, Stiefmütterchen, der Campanile von San Marco und eine Allee.", "Video herunterladen (MP4)", "Ein Spaziergang durch Pordenone: Video mit Bäumen am Fluss, Stiefmütterchen, dem Campanile von San Marco und einer Allee"],
 "sl": ["Navpičen videoposnetek 9:16, 5 sekund, barven, brez zvoka: drevesa ob reki, mačehe, zvonik sv. Marka in drevored.", "Prenesi videoposnetek (MP4)", "Sprehod po Pordenonu: videoposnetek dreves ob reki, mačeh, zvonika sv. Marka in drevoreda"]}]
J = lambda v: json.dumps(v, ensure_ascii=False)
def apply(t):
    if '"peratoner-interno-rosso"' in t: return t
    def rep(old, new):
        nonlocal t
        assert t.count(old) == 1, old
        t = t.replace(old, new, 1)
    last = '["strada-tramonto", "Il viale al tramonto", "The avenue at sunset", "Die Allee bei Sonnenuntergang", "Drevored ob sončnem zahodu"]\n];'
    rep(last, last[:-3] + ",\n" + ",\n".join("  " + J(p) for p in PHOTOS) + "\n];")
    rep('božičnimi lučkami"]}]];', 'božičnimi lučkami"]}], ' + J(VID) + '];')
    return t
D.write_text(apply(D.read_text(encoding="utf8")), encoding="utf8")
s = apply(W.read_text(encoding="utf8"))
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(m.group(1)) + 1)
