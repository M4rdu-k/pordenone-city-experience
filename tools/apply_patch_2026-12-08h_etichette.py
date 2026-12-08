#!/usr/bin/env python3
"""WCAG 2.5.3, due casi residui: telefoni delle schede hotel in evidenza e anteprime satellitari."""
import pathlib, re
SRC = pathlib.Path(__file__).resolve().parent.parent / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")

def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old))
    s = s.replace(old, new)

rep('aria-label="${T.call} ${__atlEsc(h.name)}">', 'aria-label="${T.call} ${__atlEsc(h.phone.split(/\\s*[/|]\\s*/)[0])} – ${__atlEsc(h.name)}">', "tel")
# il nome del pulsante nasce dal contenuto: l'azione sta nel testo alternativo dell'immagine
i = s.index(r'b.setAttribute(\"aria-label\", u[s.view]')
s = s[:i] + s[s.index(r'\n', i):]
U = chr(92) + "u2014"
rep(r'im.alt = nm(key, l) + \" ' + U + r' \" + u[s.view]; im.loading', r'im.alt = u.view + \": \" + nm(key, l); im.loading', "alt")
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
