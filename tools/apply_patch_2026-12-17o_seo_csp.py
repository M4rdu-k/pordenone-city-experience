#!/usr/bin/env python3
"""SEO e sicurezza: (1) titoli > 65 caratteri: suffisso del brand abbreviato in PCE; (2) schede /it/eventi con data esatta ma senza start ISO
ricevono l'Event JSON-LD (data letta dal testo, solo formati esatti, mai 'periodo indicativo'); (3) CSP completa applicata (non piu' solo report-only). Idempotente."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
def rep(a, b, n=1):
    global s
    if b in s and a not in s: return
    assert s.count(a) == n, (a[:80], s.count(a))
    s = s.replace(a, b)

# (1) titoli corti
anchor = 'const __gpLd = (o) =>'
assert s.count(anchor) == 1
if "function __gpShortTitle" not in s:
    s = s.replace(anchor, r'''function __gpShortTitle(t) {
  const n = t.replace(/&#?\w+;/g, "x").length;
  return n > 65 ? t.replace(/ (\||·) Pordenone City Experience$/, " $1 PCE") : t;
}
''' + anchor)
rep('''  const path = pathname.replace(/\\/$/, "") || "/";
  html = html.replace(/<a (hreflang=''', '''  const path = pathname.replace(/\\/$/, "") || "/";
  html = html.replace(/<title>([^<]*)<\\/title>/, (m, t) => "<title>" + __gpShortTitle(t) + "</title>");
  html = html.replace(/<a (hreflang=''')

# (2) data esatta dal testo quando manca start ISO
if "function __gpParseWhen" not in s:
    old = "function __gpEventLd(e) {\n  if (!e.start) return null;\n"
    assert s.count(old) == 1
    s = s.replace(old, r'''const __GP_MESI = { gennaio: 1, febbraio: 2, marzo: 3, aprile: 4, maggio: 5, giugno: 6, luglio: 7, agosto: 8, settembre: 9, ottobre: 10, novembre: 11, dicembre: 12 };
// Solo formati con giorno esatto ("29 giugno 2027", "6 – 13 marzo 2027", "31 agosto – 12 settembre 2027"); il resto resta senza Event.
function __gpParseWhen(w) {
  if (!w || /indicativ|annunciare/i.test(w)) return null;
  const M = "(gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|novembre|dicembre)";
  const iso = (y, m, d) => y + "-" + String(__GP_MESI[m.toLowerCase()]).padStart(2, "0") + "-" + String(d).padStart(2, "0");
  const t = w.trim();
  let r = new RegExp("^(\\d{1,2}) " + M + " [–-] (\\d{1,2}) " + M + " (20\\d\\d)$", "i").exec(t);
  if (r) return [iso(r[5], r[2], r[1]), iso(r[5], r[4], r[3])];
  r = new RegExp("^(\\d{1,2}) (?:[–-]|e) (\\d{1,2}) " + M + " (20\\d\\d)$", "i").exec(t);
  if (r) return [iso(r[4], r[3], r[1]), iso(r[4], r[3], r[2])];
  r = new RegExp("^(\\d{1,2}) " + M + " (20\\d\\d)$", "i").exec(t);
  if (r) return [iso(r[3], r[2], r[1]), iso(r[3], r[2], r[1])];
  return null;
}
function __gpEventLd(e) {
  if (!e.start) { const r = __gpParseWhen(e.when); if (!r) return null; e = { ...e, start: r[0], end: r[1] }; }
''')

# (3) CSP completa applicata
old = '''  set("content-security-policy", "frame-ancestors 'self'; base-uri 'self'; object-src 'none'; form-action 'self'; upgrade-insecure-requests");
  set("content-security-policy-report-only", "default-src 'self'; script-src 'self' 'unsafe-inline' https:; style-src 'self' 'unsafe-inline' https:; img-src 'self' data: blob: https:; font-src 'self' data: https:; connect-src 'self' https:; media-src 'self' blob: https:; frame-src https:; worker-src 'self' blob:; frame-ancestors 'self'; base-uri 'self'; object-src 'none'; form-action 'self'");'''
new = '''  set("content-security-policy", "default-src 'self'; script-src 'self' 'unsafe-inline' https:; style-src 'self' 'unsafe-inline' https:; img-src 'self' data: blob: https:; font-src 'self' data: https:; connect-src 'self' https:; media-src 'self' blob: https:; frame-src https:; worker-src 'self' blob:; frame-ancestors 'self'; base-uri 'self'; object-src 'none'; form-action 'self'; upgrade-insecure-requests");'''
rep(old, new)
rep('const __BUILD_ID = "1796280969"', 'const __BUILD_ID = "1796280970"')
W.write_text(s, encoding="utf-8")
print("ok")
