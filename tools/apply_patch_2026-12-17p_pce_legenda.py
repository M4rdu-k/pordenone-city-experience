#!/usr/bin/env python3
"""Legenda PCE: sulle pagine il cui titolo e' stato abbreviato (brand -> PCE) compare in fondo la riga 'PCE = Pordenone City Experience';
WebSite JSON-LD con alternateName PCE. Idempotente."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
def rep(a, b, n=1):
    global s
    if b in s and a not in s: return
    assert s.count(a) == n, (a[:80], s.count(a))
    s = s.replace(a, b)

rep('''  html = html.replace(/<title>([^<]*)<\\/title>/, (m, t) => "<title>" + __gpShortTitle(t) + "</title>");''',
    '''  let pceShort = false;
  html = html.replace(/<title>([^<]*)<\\/title>/, (m, t) => { const u = __gpShortTitle(t); pceShort = u !== t; return "<title>" + u + "</title>"; });''')
rep('''  if (end > 0) html = html.slice(0, end) + '<script defer src="/pce-gap.js?v=' + build + '"></script>' + html.slice(end);''',
    '''  const legenda = pceShort ? '<p class="pce-legenda" style="margin:0;padding:.75rem 1rem;text-align:center;font-size:.8rem;background:#fff;color:#1a2a4a"><abbr title="Pordenone City Experience">PCE</abbr> = Pordenone City Experience</p>' : "";
  if (end > 0) html = html.slice(0, end) + legenda + '<script defer src="/pce-gap.js?v=' + build + '"></script>' + html.slice(end);''')
rep('''name: "Pordenone City Experience", inLanguage: ["it", "en", "de", "sl"],''', '''name: "Pordenone City Experience", alternateName: "PCE", inLanguage: ["it", "en", "de", "sl"],''')
rep('const __BUILD_ID = "1796280970"', 'const __BUILD_ID = "1796280971"')
W.write_text(s, encoding="utf-8")
print("ok")
