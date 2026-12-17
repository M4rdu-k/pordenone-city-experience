#!/usr/bin/env python3
"""Meno 5xx a freddo (piano gratuito, 10 ms di CPU): (1) la cache di bordo vive 7 giorni (s-maxage 604800, in linea con __EC_STALE)
invece di 1 giorno; (2) i prefetch di Next (next-router-prefetch / segment-prefetch) NON fanno render a freddo: se la pagina non e' in cache
rispondono 204 senza cache, cosi' il precaricamento del desktop non scatena raffiche di render. La navigazione vera resta invariata. Idempotente."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")

a = 'h.set("cache-control", "public, max-age=600, s-maxage=86400");'
b = 'h.set("cache-control", "public, max-age=600, s-maxage=604800");'
if b not in s:
    assert s.count(a) == 1
    s = s.replace(a, b)

a = "  const r = await __ecRebuild(cache, key, produce, ctx);\n  if (r && r.passthrough) return r.passthrough;"
b = ("  // prefetch a freddo: niente render (costoso in CPU); la visita reale della pagina la genera e la mette in cache\n"
     "  if (request.headers.get(\"next-router-prefetch\") || request.headers.get(\"next-router-segment-prefetch\")) return new Response(null, { status: 204, headers: { \"cache-control\": \"no-store\", \"x-pce-cache\": \"SKIP\" } });\n"
     + a)
if "x-pce-cache\": \"SKIP\"" not in s:
    assert s.count(a) == 1
    s = s.replace(a, b)
W.write_text(s, encoding="utf-8")
print("ok")
