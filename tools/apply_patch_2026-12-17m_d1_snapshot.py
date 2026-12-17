#!/usr/bin/env python3
"""Pagine "statiche" gratis: ogni pagina generata dal Worker (HTML e RSC) viene salvata anche in D1 (binding SNAP, piano gratuito).
A cache di bordo fredda (nuovo datacenter, dopo un deploy, pagina scaduta) il Worker legge la copia da D1 (poche ms di CPU)
invece di rifare il render (oltre i 10 ms del piano gratuito, causa dei 503). Senza binding SNAP o con D1 in errore tutto
funziona come prima. Le righe di build vecchie si cancellano da sole. Aggiorna la build (chiavi nuove). Idempotente."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")

# 1) __ecStore restituisce le intestazioni salvate
a = '  await cache.put(key, new Response(res.body, { status: 200, headers: h }));\n}'
b = '  await cache.put(key, new Response(res.body, { status: 200, headers: h }));\n  return h;\n}'
if b not in s:
    assert s.count(a) == 1
    s = s.replace(a, b)

# 2) funzioni D1
D1 = r'''// ==== copie delle pagine in D1 (binding SNAP) ====
let __snapEnv = null;
async function __snapGet(k) {
  try {
    const db = __snapEnv && __snapEnv.SNAP; if (!db) return null;
    const r = await db.prepare("SELECT t,h,b FROM pages WHERE k=?").bind(k).first();
    return r ? { t: Number(r.t), h: JSON.parse(r.h), b: String(r.b) } : null;
  } catch (e) { return null; }
}
async function __snapPut(k, headers, body) {
  try {
    const db = __snapEnv && __snapEnv.SNAP; if (!db || body.length > 900000) return;
    await db.prepare("INSERT OR REPLACE INTO pages(k,t,h,b) VALUES(?,?,?,?)").bind(k, Number(headers.get("x-pce-cached-at")), JSON.stringify([...headers]), body).run();
    // le righe di build vecchie non servono piu': pulizia occasionale (D1 gratis ha 5 GB)
    if (Math.random() < 0.02) await db.prepare("DELETE FROM pages WHERE k NOT LIKE ?").bind("https://pce-cache.internal/page/" + __BUILD_ID + "/%").run();
  } catch (e) { }
}
'''
if "let __snapEnv" not in s:
    anchor = "const __ecInflight = new Map();\n"
    assert s.count(anchor) == 1
    s = s.replace(anchor, anchor + D1)

# 3) __ecRebuild salva anche in D1
a = ('        await __ecStore(cache, key, new Response(buf, { status: 200, headers }));\n'
     '        return { status: 200, headers, buf };')
b = ('        const sh = await __ecStore(cache, key, new Response(buf, { status: 200, headers }));\n'
     '        if (ctx && ctx.waitUntil) ctx.waitUntil(__snapPut(key.url, sh, new TextDecoder().decode(buf)));\n'
     '        return { status: 200, headers, buf };')
if b not in s:
    assert s.count(a) == 1
    s = s.replace(a, b)

# 4) __edgeCached: dopo la cache locale, prova D1 prima di fare il render
a = "  // prefetch a freddo: niente render"
b = ('  const sn = await __snapGet(key.url);\n'
     '  if (sn && Date.now() - sn.t < __EC_STALE) {\n'
     '    const hs = new Headers(sn.h); hs.delete("content-length"); hs.delete("content-encoding");\n'
     '    const age = Date.now() - sn.t;\n'
     '    if (ctx && ctx.waitUntil) ctx.waitUntil(cache.put(key, new Response(sn.b, { status: 200, headers: hs })));\n'
     '    if (age > __EC_FRESH) __ecRebuild(cache, key, produce, ctx);\n'
     '    const out = new Response(sn.b, { status: 200, headers: hs }); out.headers.set("x-pce-cache", "D1");\n'
     '    return out;\n'
     '  }\n')
if "x-pce-cache\", \"D1\"" not in s:
    assert s.count(a) == 1
    s = s.replace(a, b + a)

# 5) env nel modulo
a = "var worker_default = { async fetch(request, env, ctx) { const __g = __edgeGuard(request);"
b = "var worker_default = { async fetch(request, env, ctx) { __snapEnv = env; const __g = __edgeGuard(request);"
if b not in s:
    assert s.count(a) == 1
    s = s.replace(a, b)

# 6) nuova build: le chiavi cambiano, cache e D1 si riempiono con l'HTML aggiornato (una volta sola per patch)
if "/*snap-d1*/" not in s:
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
    s = s.replace("// ==== copie delle pagine in D1", "/*snap-d1*/\n// ==== copie delle pagine in D1", 1)
W.write_text(s, encoding="utf-8")
print("ok")
