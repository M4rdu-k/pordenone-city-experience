#!/usr/bin/env python3
"""La legenda PCE deve comparire anche in en/de/sl (__gpHtml esce prima per le pagine non /it). Idempotente."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
def rep(a, b, n=1):
    global s
    if b in s and a not in s: return
    assert s.count(a) == n, (a[:80], s.count(a))
    s = s.replace(a, b)

if "function __gpAddLegenda" not in s: rep('''// Ritocchi alle pagine HTML gia' esistenti.
function __gpHtml(''', '''// Legenda dell'abbreviazione PCE, in fondo alla pagina (solo dove il titolo e' stato abbreviato).
function __gpAddLegenda(html) {
  const end = html.lastIndexOf("</body>");
  const p = '<p class="pce-legenda" style="margin:0;padding:.75rem 1rem;text-align:center;font-size:.8rem;background:#fff;color:#1a2a4a"><abbr title="Pordenone City Experience">PCE</abbr> = Pordenone City Experience</p>';
  return end > 0 ? html.slice(0, end) + p + html.slice(end) : html;
}
// Ritocchi alle pagine HTML gia' esistenti.
function __gpHtml(''')
rep('''  if (!/^\\/it(\\/|$)/.test(path)) return html;
  const byId''', '''  if (!/^\\/it(\\/|$)/.test(path)) return pceShort ? __gpAddLegenda(html) : html;
  const byId''')
rep('''  const legenda = pceShort ? '<p class="pce-legenda" style="margin:0;padding:.75rem 1rem;text-align:center;font-size:.8rem;background:#fff;color:#1a2a4a"><abbr title="Pordenone City Experience">PCE</abbr> = Pordenone City Experience</p>' : "";
  if (end > 0) html = html.slice(0, end) + legenda + '<script defer''', '''  if (end > 0) html = html.slice(0, end) + '<script defer''')
rep('''  return html;
}''' if False else '''<script defer src="/pce-gap.js?v=' + build + '"></script>' + html.slice(end);
  return html;
}''', '''<script defer src="/pce-gap.js?v=' + build + '"></script>' + html.slice(end);
  return pceShort ? __gpAddLegenda(html) : html;
}''')
rep('const __BUILD_ID = "1796280971"', 'const __BUILD_ID = "1796280972"')
W.write_text(s, encoding="utf-8")
print("ok")
