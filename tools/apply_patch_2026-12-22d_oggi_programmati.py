#!/usr/bin/env python3
"""Riquadro Oggi in home: «Programmati oggi» al posto di «In corso adesso» (4 lingue). Tocca tools/oggi-client.js e la copia nel worker. Idempotente."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W, C = ROOT / "worker/worker.patched.mjs", ROOT / "tools/oggi-client.js"
TESTI = [("In corso adesso", "Programmati oggi"), ("Happening now", "Scheduled today"), ("Jetzt aktuell", "Heute im Programm"), ("Trenutno poteka", "Danes na sporedu"),
         ("Nessun evento in archivio in corso oggi.", "Nessun evento in archivio programmato oggi."), ("No archived event is on today.", "No archived event is scheduled today.")]
c, s = C.read_text(encoding="utf8"), W.read_text(encoding="utf8")
if TESTI[0][0] in c:
    for a, b in TESTI:
        assert c.count(a) == 1 and s.count(a) == 1, (a, c.count(a), s.count(a))
        c, s = c.replace(a, b), s.replace(a, b)
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
    C.write_text(c, encoding="utf8"); W.write_text(s, encoding="utf8")
print("ok")
