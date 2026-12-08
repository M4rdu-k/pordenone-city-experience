#!/usr/bin/env python3
"""Errore React #418 sulle pagine Next (DOM modificato prima dell'idratazione, voce Almanacco mancante
nel payload) e tre violazioni axe: telefoni, anteprime satellitari, galleria FVG."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")

def rep(text, old, new, label):
    assert text.count(old) == 1, (label, text.count(old))
    return text.replace(old, new)

# 1. il livello globale aspetta l'idratazione prima di toccare il DOM (max 10 s)
head = "const __MO_JS = "
i = s.index(head) + len(head)
js, end = json.JSONDecoder().raw_decode(s, i)
new_js = rep(js, "function tick() { repair(); setup(); counters(); catLabels(); }",
    """var tries = 0;
  function hydrated() {
    if (!self.__next_f) return true; // pagine senza React
    var f = document.querySelector("footer"); return !!f && Object.keys(f).some(function (k) { return k.indexOf("__reactFiber") === 0; });
  }
  function tick() {
    if (!hydrated() && ++tries < 40) { clearTimeout(timer); timer = setTimeout(tick, 250); return; }
    repair(); setup(); counters(); catLabels();
  }""", "tick")
s = s[:i] + json.dumps(new_js) + s[end:]
(ROOT / "tools" / "mo-client.js").write_text(new_js, encoding="utf8")

# 2. nome "Almanacco" anche nel payload RSC (\u0026 e link nel piè di pagina)
s = rep(s, """  for (const old of Object.values(__AL_OLD)) {
    const esc""", r"""  t = t.replace(/(\\"href\\":\\"\/(?:it|en|de|sl)\/)culture(\\"(?:(?!\\"children\\")[\s\S]){0,300}?\\"children\\":\\")(?:Cultura e Arti|Culture (?:&|\\u0026) Arts|Kultur (?:&|\\u0026) Kunst|Kultura in umetnost)(?=\\")/g, "$1almanacco$2" + __AL_NAME);
  for (const old of Object.values(__AL_OLD).flatMap((o) => o.includes("&") ? [o, o.replace("&", "\\u0026")] : [o])) {
    const esc""", "almanacco")

# 3. nome accessibile che contiene il testo visibile (WCAG 2.5.3) e galleria con soli elementi di lista
s = rep(s, 'aria-label="${T.call} ${__atlEsc(name)}">', 'aria-label="${T.call} ${__atlEsc(phone)} – ${__atlEsc(name)}">', "tel")
s = rep(s, r'b.setAttribute(\"aria-label\", u.view + \": \" + nm(key, l));',
    r'b.setAttribute(\"aria-label\", u[s.view] + \" \" + dms(D.places[key].lat, \"N\", \"S\") + \"  \" + dms(D.places[key].lon, \"E\", \"W\") + \" \u2014 \" + u.view + \": \" + nm(key, l));', "shot")
s, n = re.subn(r'(<li class="fv-gi") role="group" aria-roledescription="slide" aria-label="[^"]*">', r'\1>', s)
assert n == 1, n

# anche la scheda FVG (Scopri ed Eventi) aspetta React
head = "const __FVGLINK_JS = "
i = s.index(head) + len(head)
js, end = json.JSONDecoder().raw_decode(s, i)
js = rep(js, "  function build() {\n", """  function hydrated() {
    var f = document.querySelector("footer");
    return !self.__next_f || performance.now() > 10000 || (!!f && Object.keys(f).some(function (k) { return k.indexOf("__reactFiber") === 0; }));
  }
  function build() {
    if (!hydrated()) return false;
""", "fvg build")
js = rep(js, "if (!main || !main.children.length) return;", "if (!main || !main.children.length || !hydrated()) return;", "fvg eventi")
s = s[:i] + json.dumps(js) + s[end:]
(ROOT / "tools" / "fvg-link-client.js").write_text(js, encoding="utf8")

m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
