#!/usr/bin/env python3
"""Pagine Atlante-family: traduzione completa in tedesco e sloveno tramite dizionario (data/i18n/atlas-de-sl.json)."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
tr = json.loads((ROOT / "data/i18n/atlas-de-sl.json").read_text(encoding="utf8"))
JS = r'''
const __TR = %s;
const __TR_MON = {
  de: { January: "Januar", February: "Februar", March: "März", April: "April", May: "Mai", June: "Juni", July: "Juli", August: "August", September: "September", October: "Oktober", November: "November", December: "Dezember" },
  sl: { January: "januarja", February: "februarja", March: "marca", April: "aprila", May: "maja", June: "junija", July: "julija", August: "avgusta", September: "septembra", October: "oktobra", November: "novembra", December: "decembra" }
};
const __TR_MON_NOM = { sl: { January: "januar", February: "februar", March: "marec", April: "april", May: "maj", June: "junij", July: "julij", August: "avgust", September: "september", October: "oktober", November: "november", December: "december" } };
const __TR_CALL = { de: "Anrufen", sl: "Pokličite" };
const __TR_ENT = { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " ", rarr: "\u2192", larr: "\u2190", mdash: "\u2014", ndash: "\u2013", middot: "\u00b7", hellip: "\u2026", laquo: "\u00ab", raquo: "\u00bb", copy: "\u00a9", rsquo: "\u2019", lsquo: "\u2018", ldquo: "\u201c", rdquo: "\u201d", times: "\u00d7", eacute: "\u00e9" };
function __trUnesc(t) { return t.replace(/&(#x[0-9a-f]+|#\d+|[a-z]+);/gi, (m, e) => e[0] === "#" ? String.fromCodePoint(e[1] === "x" || e[1] === "X" ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10)) : (e in __TR_ENT ? __TR_ENT[e] : m)); }
function __trEsc(t, attr) { t = t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); return attr ? t.replace(/"/g, "&quot;") : t; }
function __trLookup(raw, ui) {
  const k = __trUnesc(raw).replace(/\s+/g, " ").trim();
  if (!k) return null;
  const hit = __TR[k];
  if (hit) return hit[ui === "de" ? 0 : 1];
  let m = /^Call (.+)$/.exec(k);
  if (m) return __TR_CALL[ui] + " " + m[1];
  const M = Object.keys(__TR_MON.de).join("|");
  const dm = new RegExp("^(?:(\\d{1,2})(?:[\\u2013-](\\d{1,2}))? )?(" + M + ") (\\d{4})$").exec(k);
  if (dm) {
    if (!dm[1]) return ui === "sl" ? __TR_MON_NOM.sl[dm[3]] + " " + dm[4] : __TR_MON.de[dm[3]] + " " + dm[4];
    return (dm[2] ? dm[1] + ".–" + dm[2] + "." : dm[1] + ".") + " " + __TR_MON[ui][dm[3]] + " " + dm[4];
  }
  return null;
}
function __uiTranslate(html, ui) {
  return html.split(/(<script\b[\s\S]*?<\/script>|<style\b[\s\S]*?<\/style>)/g).map((part, i) => {
    if (i %% 2) return part;
    part = part.replace(/>([^<>]+)</g, (m, t) => {
      const v = __trLookup(t, ui);
      if (v == null) return m;
      const lead = /^\s*/.exec(t)[0], trail = /\s*$/.exec(t)[0];
      return ">" + lead + __trEsc(v, false) + trail + "<";
    });
    return part.replace(/\b(alt|aria-label|title|content|placeholder|data-l-start|data-l-stop)="([^"]*)"/g, (m, a, t) => {
      const v = __trLookup(t, ui);
      return v == null ? m : a + '="' + __trEsc(v, true) + '"';
    });
  }).join("");
}
''' % json.dumps(tr, ensure_ascii=True)
rep('function __uiLocalize(html, ui) {', JS + 'function __uiLocalize(html, ui) {', "fn")
old = '''  return html.replace('<main id="main" class="flex-1">', `<main id="main" lang="en" class="flex-1"><p role="note" lang="${ui}" style="margin:0;padding:.75rem 1.25rem;background:#15263a;color:#e3b45f;font-size:.8125rem;text-align:center;border-bottom:1px solid rgba(227,180,95,.3)">${U.notice}</p>`);'''
assert s.count(old) == 1
rep(old, '  return __uiTranslate(html, ui);', "ret")
import re
cur = re.search(r'__BUILD_ID = "(\d+)"', s).group(1)
rep('__BUILD_ID = "%s"' % cur, '__BUILD_ID = "%d"' % (int(cur) + 1001), "build")
SRC.write_text(s, encoding="utf8"); print("ok")
