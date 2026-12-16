#!/usr/bin/env python3
"""Alleggerisce il Worker: le immagini incorporate come base64 (~18 MB: /letterati, /img/sat, /img/park, stemma, icone PWA)
vanno nel KV "EVENTS" (chiavi img:<gruppo>:<nome>), come gia' le immagini di /download. Le URL pubbliche non cambiano.
I file sorgente restano in assets/kv/ e li carica tools/upload_download_kv.py.
Uso una tantum, dalla radice: python3 tools/apply_patch_2026-12-16b_immagini_kv.py"""
import base64, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
if "const __LIT_IMG = " not in s:
    sys.exit("gia' applicata")

def const_value(name):
    global s
    key = "const %s = " % name
    a = s.index(key)
    val, end = json.JSONDecoder().raw_decode(s, a + len(key))
    assert s[end:end + 2] == ";\n", name
    s = s[:a] + s[end + 2:]
    return val

def drop_function(name):
    global s
    a = s.index("function %s(" % name)
    line_end = s.index("\n", a)
    b = line_end + 1 if s[a:line_end].rstrip().endswith("}") and s[a:line_end].count("{") == s[a:line_end].count("}") else s.index("\n}\n", a) + 3
    s = s[:a] + s[b:]

def ext(b):
    return "webp" if b[:2] == b"RI" else "png" if b[0] == 0x89 else "jpg"

types, files = {}, []
def save(group, name, b64, forced=None):
    b = base64.b64decode(b64)
    e = forced or ext(b)
    d = ROOT / "assets/kv" / group; d.mkdir(parents=True, exist_ok=True)
    (d / (name + "." + e)).write_bytes(b)
    types.setdefault(group, {})[name] = {"webp": "image/webp", "png": "image/png", "jpg": "image/jpeg"}[e]

for k, v in const_value("__LIT_IMG").items(): save("lit", k, v)
for k, v in const_value("__SAT_IMG").items(): save("sat", k, v)
save("park", "guida", const_value("__PARK_IMG"))
save("stemma", "stemma", const_value("__STEMMA_B64"))
for k, v in const_value("__REV_ICONS").items(): save("icon", k.strip("/").rsplit(".", 1)[0], v)
for f in ["__litB64", "__litImageResponse", "__satImage", "__stemmaResponse", "__parkImage"]: drop_function(f)

# icone: __revAsset serve solo il manifest
old = re.search(r'  if \(__REV_ICONS\[p\]\) \{\n.*?\n  \}\n  return null;', s, re.S)
assert old
s = s.replace(old.group(0), "  return null;")

KV = '''const __KV_IMG_TYPES = %s;
async function __kvImage(request, env) {
  const p = new URL(request.url).pathname;
  let g = null, n = null, m;
  if ((m = /^\\/letterati\\/([a-z-]+)\\.(?:jpg|webp|png)$/.exec(p))) { g = "lit"; n = m[1]; }
  else if ((m = /^\\/img\\/sat\\/([a-q])\\.webp$/.exec(p))) { g = "sat"; n = m[1]; }
  else if (p === "/img/park/guida.webp") { g = "park"; n = "guida"; }
  else if (p === "/media/stemma-pordenone.png") { g = "stemma"; n = "stemma"; }
  else if ((m = /^\\/(pce-icon-192|pce-icon-512|pce-icon-maskable-512)\\.png$/.exec(p))) { g = "icon"; n = m[1]; }
  const ct = g && Object.hasOwn(__KV_IMG_TYPES[g], n) ? __KV_IMG_TYPES[g][n] : null;
  if (!ct || (request.method !== "GET" && request.method !== "HEAD")) return null;
  const body = await env.EVENTS.get("img:" + g + ":" + n, { type: "stream", cacheTtl: 86400 });
  if (!body) return null;
  return new Response(request.method === "HEAD" ? null : body, { headers: { "content-type": ct, "cache-control": g === "icon" ? "public, max-age=86400, s-maxage=86400" : "public, max-age=31536000, immutable", "x-content-type-options": "nosniff" } });
}
''' % json.dumps(types, sort_keys=True)
anchor = "function __revAsset(request) {"
assert s.count(anchor) == 1
s = s.replace(anchor, KV + anchor)

calls = ('    if (new URL(request.url).pathname === "/img/park/guida.webp") { const __pk = __parkImage("/img/park/guida.webp"); if (__pk) return __pk; }\n'
         '    if (new URL(request.url).pathname.startsWith("/img/sat/")) { const __sat = __satImage(new URL(request.url).pathname); if (__sat) return __sat; }\n'
         '    const __lp = __litImageResponse(new URL(request.url).pathname);\n    if (__lp) return __lp;\n'
         '    const __sp = __stemmaResponse(new URL(request.url).pathname);\n    if (__sp) return __sp;\n')
assert s.count(calls) == 1
s = s.replace(calls, '    { const __ki = await __kvImage(request, env); if (__ki) return __ki; }\n')
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8")
print("ok", len(types), "immagini ->", "assets/kv", "peso worker", len(s))
