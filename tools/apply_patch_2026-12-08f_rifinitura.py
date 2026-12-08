#!/usr/bin/env python3
"""Rifiniture (impeccable/unslop, modalita' polish): testo minimo 11px, pausa per la striscia
scorrevole della home (WCAG 2.2.2), gerarchia h1 > h2 > h3 negli eventi del giorno."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")

def rep(text, old, new, label, n=1):
    assert text.count(old) == n, (label, text.count(old))
    return text.replace(old, new)

# 1. testo minimo 11px: solo i selettori misurati sotto soglia
head = "const __MO_JS = "
i = s.index(head) + len(head)
js, end = json.JSONDecoder().raw_decode(s, i)
js = rep(js, '  var st = document.createElement("style"); st.id = "mo-css";',
    """  CSS += '.text-\\\\[0\\\\.625rem\\\\],.pce-pc,.pce-pc a,.pce-ev p.cat,.pce-ev dt,.oc-flag,.atl-panel nav a>span,.fv-tag,.fv-ed>span,.fv-ec>span,thead.label th,article.card>p.label,.border-t a[style*=".85em"]{font-size:.6875rem!important}';
  var st = document.createElement("style"); st.id = "mo-css";""", "css")
s = s[:i] + json.dumps(js) + s[end:]
(ROOT / "tools" / "mo-client.js").write_text(js, encoding="utf8")

# 2. pulsante di pausa sulla striscia scorrevole
s = rep(s, "@media (prefers-reduced-motion:reduce){.pce-mq-t{animation:none;",
    ".pce-mq.is-paused .pce-mq-t{animation-play-state:paused}.pce-mq-b{display:block;margin:.75rem 1rem 0 auto;min-height:2.75rem;padding:0 1rem;background:transparent;border:1px solid rgba(227,180,95,.5);color:#e3b45f;font:600 .75rem/1 system-ui;cursor:pointer}.pce-mq-b:focus-visible{outline:2px solid #e3b45f;outline-offset:2px}@media (prefers-reduced-motion:reduce){.pce-mq-b{display:none}.pce-mq-t{animation:none;", "mq css")
s = rep(s, "nav.appendChild(t);return nav}",
    "nav.appendChild(t);var P={it:['Pausa','Riprendi'],en:['Pause','Play'],de:['Anhalten','Fortsetzen'],sl:['Premor','Nadaljuj']}[loc];var b=document.createElement('button');b.type='button';b.className='pce-mq-b';b.textContent=P[0];b.onclick=function(){b.textContent=P[nav.classList.toggle('is-paused')?1:0]};nav.appendChild(b);return nav}", "mq btn")

# 3. titoli della sezione "Nuovi eventi": h2 per la sezione, h3 per le schede
j = s.index("window.__pceEv")
k = j + 20000
seg = s[j:k]
seg = rep(seg, ".pce-ev h3{", ".pce-ev h2{", "css h2")
seg = rep(seg, ".pce-ev h4{", ".pce-ev h3{", "css h3")
seg = rep(seg, r'el(\"h3\", \"\", u.h)', r'el(\"h2\", \"\", u.h)', "titolo")
seg = rep(seg, r'el(\"h4\", \"\", tx(it.title, l)', r'el(\"h3\", \"\", tx(it.title, l)', "scheda")
s = s[:j] + seg + s[k:]

m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
