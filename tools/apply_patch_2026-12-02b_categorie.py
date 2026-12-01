#!/usr/bin/env python3
"""Categorie unificate e codificate a colori: eventi (SSR + chunk client), mappa, elenco luoghi, Locali storici."""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import cat_model as M
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    if s.count(old) != n: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}/{n}): {label}")
    s = s.replace(old, new)
def rx(pat, cb, label, n=1):
    global s
    found = len(re.findall(pat, s))
    if found != n: sys.exit(f"REGEX ({found}/{n}): {label}")
    s = re.sub(pat, cb, s)

PAL = M.palette()
# ---------- 1. mappa id evento -> nuova categoria ----------
STR = r'(?:"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\')'
start = re.compile(r'id:\s*"([a-z0-9-]+)",\s*title:\s*(' + STR + r'),\s*topic:\s*"([a-z]+)"')
EV = {}
starts = list(start.finditer(s))
for i, m in enumerate(starts):
    seg = s[m.end(): (starts[i+1].start() if i + 1 < len(starts) else m.end() + 4000)][:4000]
    rec = bool(re.match(r'\s*,\s*recurring:\s*(?:true|!0)', seg))
    v = re.search(r'venueId:\s*"([\w-]+)"', seg)
    title = m.group(2)[1:-1]
    nt = M.new_topic(m.group(3), title, v.group(1) if v else None, rec)
    if EV.setdefault(m.group(1), nt) != nt: sys.exit("mappatura incoerente " + m.group(1))
hel = re.compile(r'\b[A-Za-z_$][\w$]*\(\s*"(verdi-[a-z0-9-]+)",\s*(' + STR + r'),\s*"([a-z]+)"')
for m in hel.finditer(s):
    title = m.group(2)[1:-1]
    nt = M.new_topic(m.group(3), title, "teatro-verdi", False)
    if EV.setdefault(m.group(1), nt) != nt: sys.exit("mappatura incoerente " + m.group(1))
if not set(EV.values()) <= set(M.EV_TOPICS): sys.exit("categorie non previste: %s" % (set(EV.values()) - set(M.EV_TOPICS)))
print("eventi mappati:", len(EV), {k: list(EV.values()).count(k) for k in M.EV_TOPICS})

def remap_events(text, minified=False):
    def cb1(m):
        return m.group(1) + '"' + EV[m.group(2)] + '"'
    t = re.sub(r'(id:\s*"([a-z0-9-]+)",\s*title:\s*' + STR + r',\s*topic:\s*)"[a-z]+"', cb1, text)
    def cb2(m): return m.group(1) + '"' + EV[m.group(2)] + '"'
    t = re.sub(r'(\b[A-Za-z_$][\w$]*\(\s*"(verdi-[a-z0-9-]+)",\s*' + STR + r',\s*)"[a-z]+"', cb2, t)
    return t
s = remap_events(s)

# ---------- 2. liste condivise (modulo "g") ----------
OLD_G = '["exhibitions", "music", "literature", "cinema", "theatre", "sport", "fairs", "city"], "N", 0, ["museums", "theatres", "palaces", "libraries", "bookshops", "culturalCentres", "associations", "fairs", "restaurants", "pastry", "landmarks", "schools", "parkingFree", "parkingPaid", "transport"]'
NEW_G = json.dumps(M.EV_TOPICS).replace('", "', '", "') + ', "N", 0, ' + json.dumps(M.PL_IDS)
rep(OLD_G, NEW_G, "modulo g", 4)

# ---------- 3. messaggi (it / en) ----------
def topics_dict(i): return "{" + ",".join('"%s":"%s"' % (k, PAL[k]["l"][("it","en")[i]]) for k in M.EV_TOPICS) + "}"
def place_add(i): return ",".join('"%s":"%s"' % (k, PAL[k]["l"][("it","en")[i]]) for k in M.PL_IDS)
blocks = list(re.finditer(r'"topics":\{[^}]*\}', s))
if len(blocks) != 2 or "Exhibitions" not in blocks[0].group(0) or "Mostre" not in blocks[1].group(0): sys.exit("topics messaggi")
s = s[:blocks[0].start()] + '"topics":' + topics_dict(1) + s[blocks[0].end():blocks[1].start()] + '"topics":' + topics_dict(0) + s[blocks[1].end():]
pcs = list(re.finditer(r'"placeCats":\{', s))
if len(pcs) != 2: sys.exit("placeCats messaggi")
s = s[:pcs[0].end()] + place_add(1) + "," + s[pcs[0].end():pcs[1].start()] + '"placeCats":{' + place_add(0) + "," + s[pcs[1].end():]

# ---------- 4. SSR: etichette colorate ----------
rx(r'className: "label text-gold-deep", children: (\w+)\(`topics\.\$\{a2\.topic\}`\)', lambda m: 'className: "label cat-chip", "data-cat": a2.topic, children: %s(`topics.${a2.topic}`)' % m.group(1), "span", 2)
rx(r'className: "label inline-flex min-h-11 items-center gap-2 border border-navy/20 bg-white px-3 hover:border-gold-deep", children: \[(\w+)\(`topics\.\$\{a3\.topic\}`\)', lambda m: 'className: "label cat-chip inline-flex min-h-11 items-center gap-2 border border-navy/20 bg-white px-3 hover:border-gold-deep", "data-cat": a3.topic, children: [%s(`topics.${a3.topic}`)' % m.group(1), "anchor")
rep('(0, b.jsx)("h2", { id: `topic-${a3.topic}`, className: "text-4xl",', '(0, b.jsx)("h2", { id: `topic-${a3.topic}`, "data-cat": a3.topic, className: "text-4xl",', "h2")
rx(r'"option", \{ value: (\w+), children: (\w+)\(`topics\.\$\{\1\}`\) \}', lambda m: '"option", { value: %s, "data-cat": %s, children: %s(`topics.${%s}`) }' % (m.group(1), m.group(1), m.group(2), m.group(1)), "option", 2)
rep('(a2 = o2.get("topic")) && j.g.includes(a2) ? o2.get("topic") : ""', '(a2 = __UT(o2.get("topic"))) && j.g.includes(a2) ? a2 : ""', "param")
rep('evHref = `/${loc}/events?topic=fairs`', 'evHref = `/${loc}/events?topic=fiera`', "evfair")
s = s.replace('evHref: "/it/events?topic=music"', 'evHref: "/it/events?topic=musica"').replace('evHref: "/en/events?topic=music"', 'evHref: "/en/events?topic=musica"')

# ---------- 5. SSR: elenco luoghi (DirectoryList) ----------
rep('l = a2.map((a3) => ({ c: a3, items: a3 === "schools" ? h.f.filter((b2) => b2.category === a3) : h.f.filter((b2) => b2.category === a3).sort((a4, b2) => a4.name.localeCompare(b2.name)) })).filter((a3) => a3.items.length);',
    'l = [...new Set(a2.map(__UC))].map((a3) => { let ok = (b2) => a2.includes(b2.category) && __UC(b2.category) === a3; return { c: a3, items: a3 === "formazione" ? h.f.filter(ok) : h.f.filter(ok).sort((a4, b2) => a4.name.localeCompare(b2.name)) }; }).filter((a3) => a3.items.length);', "directory")
rep('className: "label inline-flex min-h-11 items-center gap-2 border border-navy/20 bg-white px-3 hover:border-gold-deep", children: [j(`placeCats.${a3.c}`)', 'className: "label cat-chip inline-flex min-h-11 items-center gap-2 border border-navy/20 bg-white px-3 hover:border-gold-deep", "data-cat": a3.c, children: [j(`placeCats.${a3.c}`)', "dir anchor")
rep('(0, b.jsx)("h2", { id: `cat-${a3.c}`, className: "text-4xl"', '(0, b.jsx)("h2", { id: `cat-${a3.c}`, "data-cat": a3.c, className: "text-4xl"', "dir h2")

# ---------- 6. SSR: mappa ----------
OLD_I = re.search(r'let I = \{ events: "#D8BB83"[^}]*\}', s).group(0)
COL = {k: PAL[k]["c"] for k in M.PL_IDS}
NEW_I = 'let I = ' + json.dumps({"events": "#D8BB83", **COL, **{o: COL[n] for o, n in M.PL_MAP.items()}})
rep(OLD_I, NEW_I, "colori mappa")
rep('d2.categories.includes(b2.category) || d2.categories.push(b2.category) : a2.set(c2, { id: c2, name: b2.name, lat: b2.lat, lon: b2.lon, address: b2.address, categories: [b2.category],',
    'd2.categories.includes(__UC(b2.category)) || d2.categories.push(__UC(b2.category)) : a2.set(c2, { id: c2, name: b2.name, lat: b2.lat, lon: b2.lon, address: b2.address, categories: [__UC(b2.category)],', "aggregazione")

# ---------- 7. Locali storici ----------
VK = {"municipio": "bar", "portorico": "bar", "nuovo": "bar", "peratoner": "pasticceria", "zampolli": "pasticceria", "grosmi": "artigianato", "ferronato": "artigianato", "senigaglia": "artigianato"}
a = s.index("const __VN_DATA"); b = s.index("];", a)
blk = s[a:b]
def addk(m):
    return '{ id: "%s", c: %s, k: "%s",' % (m.group(1), m.group(2), VK.get(m.group(1), "ristorante"))
blk2, n = re.subn(r'\{ id: "([a-z0-9-]+)", c: (\d),', addk, blk)
if n != 15: sys.exit("VN_DATA %d" % n)
s = s[:a] + blk2 + s[b:]
rep('<circle class="vn-dot-${v.c}" cx=', '<circle style="fill:${__CAT[v.k].d}" cx=', "vn dot")
rep('return `<li><article class="vn-card" id="${v.id}"><span class="vn-since"', 'return `<li><article class="vn-card" id="${v.id}"><p class="vn-chips">${__catChip(v.k, loc)}${__catChip("locale-storico", loc)}</p><span class="vn-since"', "vn card")
rep('__VN_DATA.filter((v) => v.c === c).map(', '__VN_DATA.filter((v) => v.k === c).map(', "vn filtro")
rx(r'const leg = \[\[1, T\.c1\], \[2, T\.c2\], \[3, T\.c3\]\]\.map\(\(\[c, t\]\) => `<li><i class="vn-dot-\$\{c\}" style="background:\$\{\["", "#e3b45f", "#e7e0cf", "#9fb7cf"\]\[c\]\}"></i>\$\{__atlEsc\(t\)\}</li>`\)\.join\(""\);',
   lambda m: 'const leg = __VN_ORDER.map((k) => `<li>${__catChip(k, loc)}</li>`).join("");', "vn legenda")
rep('${cat(1, T.c1)}${cat(2, T.c2)}${cat(3, T.c3)}', '${__VN_ORDER.map((k) => cat(k, __CAT[k].l[loc] || __CAT[k].l.en)).join("")}', "vn sezioni")
rep('${__VN_STYLE}${__NAV_FIT_CSS}</style>', '${__VN_STYLE}${__CAT_CSS}${__NAV_FIT_CSS}</style>', "vn css")
rep('.vn-since{', '.vn-chips{display:flex;flex-wrap:wrap;gap:.4rem;margin:0 0 .35rem}.vn-since{', "vn chips css")

# ---------- 8. costanti, funzioni e patch dei chunk client ----------
PALJ = {k: {**v, "d": None} for k, v in PAL.items()}
import colorsys
def lighten(k):
    h = M.CATS[k][1]; sat = .2 if k in ("trasporti", "parcheggi") else .7
    r, g, bb = colorsys.hls_to_rgb(h/360, .66, sat); x = "#%02X%02X%02X" % (round(r*255), round(g*255), round(bb*255))
    assert M.contrast(x, "#0E1A2B") >= 3, k
    return x
for k in PALJ: PALJ[k]["d"] = lighten(k)
def css_rules():
    r = "".join('[data-cat="%s"]{--cc:%s;--cb:%s;--ct:%s}' % (k, v["c"], v["b"], v["t"]) for k, v in PALJ.items())
    r += ".cat-chip{display:inline-flex;align-items:center;gap:.45rem;padding:.2rem .6rem;border:1px solid var(--cc);background:var(--cb);color:var(--ct);font-weight:600;line-height:1.25;text-decoration:none}.cat-chip::before{content:'';flex:none;width:.5rem;height:.5rem;background:var(--cc);transform:rotate(45deg)}.cat-chip .text-gold-deep{color:var(--ct)}h2[data-cat]{border-left:.4rem solid var(--cc);padding-left:.8rem}@media (forced-colors:active){.cat-chip{border-color:CanvasText}}"
    return r
CSS = css_rules()
EVNT = json.dumps(EV, separators=(",", ":"))
JS = r'''// ==== categorie unificate (MNC Software Development) ====
const __CAT = __CATJSON__;
const __CAT_CSS = __CATCSS__;
const __UC_MAP = __UCMAP__;
const __UT_MAP = __UTMAP__;
const __EV_NT = __EVNT__;
function __UC(c) { return __UC_MAP[c] || c; }
function __UT(t) { return t == null ? t : (__UT_MAP[t] || t); }
function __catChip(id, loc) { const c = __CAT[id]; return `<span class="cat-chip" data-cat="${id}">${__atlEsc(c.l[loc] || c.l.en)}</span>`; }
const __VN_ORDER = ["bar", "pasticceria", "ristorante", "artigianato"];
const __CATCH = { "23yk88nqaf3lv": 1, "31hpjp8vdsb62": 1, "338za-4bfe5xt": 1 };
const __CATCH_SUF = "-c1";
const __CAT_PRE = "globalThis.__UC=" + __UC.toString() + ";globalThis.__UT=" + __UT.toString().replace("__UT_MAP", JSON.stringify(__UT_MAP)) + ";globalThis.__UC_MAP=" + JSON.stringify(__UC_MAP) + ";";
function __catPatchText(base, t) {
  const Q = '"(?:[^"\\\\]|\\\\.)*"';
  const must = (cond, w) => { if (!cond) throw new Error("catpatch " + base + " " + w); };
  let n;
  n = t; t = t.replace(new RegExp('(id:"([a-z0-9-]+)",title:' + Q + ',topic:)"[a-z]+"', "g"), (m, a, id) => a + '"' + (__EV_NT[id] || "cultura") + '"');
  t = t.replace(new RegExp('(\\b[A-Za-z_$][\\w$]*\\("(verdi-[a-z0-9-]+)",' + Q + ',)"[a-z]+"', "g"), (m, a, id) => a + '"' + (__EV_NT[id] || "teatro") + '"');
  if (base !== "23yk88nqaf3lv") {
    const OLDG = '["exhibitions","music","literature","cinema","theatre","sport","fairs","city"],"N",0,["museums","theatres","palaces","libraries","bookshops","culturalCentres","associations","fairs","restaurants","pastry","landmarks","schools","parkingFree","parkingPaid","transport"]';
    must(t.includes(OLDG), "g"); t = t.replace(OLDG, JSON.stringify(__EV_TOPICS) + ',"N",0,' + JSON.stringify(__PL_IDS));
  }
  if (base === "31hpjp8vdsb62") {
    let c = 0;
    t = t.replace(/className:"label text-gold-deep",children:(\w+)\(`topics\.\$\{(\w+)\.topic\}`\)/g, (m, f, v) => (c++, 'className:"label cat-chip","data-cat":' + v + '.topic,children:' + f + '(`topics.${' + v + '.topic}`)')); must(c === 1, "span");
    c = 0; t = t.replace(/className:"label inline-flex min-h-11 items-center gap-2 border border-navy\/20 bg-white px-3 hover:border-gold-deep",children:\[(\w+)\(`topics\.\$\{(\w+)\.topic\}`\)/g, (m, f, v) => (c++, 'className:"label cat-chip inline-flex min-h-11 items-center gap-2 border border-navy/20 bg-white px-3 hover:border-gold-deep","data-cat":' + v + '.topic,children:[' + f + '(`topics.${' + v + '.topic}`)')); must(c === 1, "anchor");
    c = 0; t = t.replace(/\{id:`topic-\$\{(\w+)\.topic\}`,className:"text-4xl"/g, (m, v) => (c++, '{id:`topic-${' + v + '.topic}`,"data-cat":' + v + '.topic,className:"text-4xl"')); must(c === 1, "h2");
    c = 0; t = t.replace(/\{value:(\w+),children:(\w+)\(`topics\.\$\{\1\}`\)\}/g, (m, v, f) => (c++, '{value:' + v + ',"data-cat":' + v + ',children:' + f + '(`topics.${' + v + '}`)}')); must(c === 1, "option");
    c = 0; t = t.replace(/\((\w)=(\w)\.get\("topic"\)\)&&(\w)\.g\.includes\(\1\)\?\2\.get\("topic"\):""/g, (m, e, b, d) => (c++, '(' + e + '=__UT(' + b + '.get("topic")))&&' + d + '.g.includes(' + e + ')?' + e + ':""')); must(c === 1, "param");
  }
  if (base === "338za-4bfe5xt") {
    const mI = t.match(/let T=\{events:"#D8BB83"[^}]*\}/); must(mI, "T");
    const col = {}; for (const k in __CAT) if (__CAT[k].k === "p") col[k] = __CAT[k].c;
    const all = Object.assign({ events: "#D8BB83" }, col); for (const o in __UC_MAP) all[o] = col[__UC_MAP[o]];
    t = t.replace(mI[0], "let T=" + JSON.stringify(all));
    const A = 't.categories.includes(a.category)||t.categories.push(a.category):e.set(i,{id:i,name:a.name,lat:a.lat,lon:a.lon,address:a.address,categories:[a.category],';
    must(t.includes(A), "agg"); t = t.replace(A, 't.categories.includes(__UC(a.category))||t.categories.push(__UC(a.category)):e.set(i,{id:i,name:a.name,lat:a.lat,lon:a.lon,address:a.address,categories:[__UC(a.category)],');
  }
  return t;
}
async function __catChunk(request, env, base) {
  const r = await env.ASSETS.fetch(new Request(new URL("/_next/static/chunks/" + base + ".js", request.url)));
  if (!r.ok) return r;
  const t = __CAT_PRE + __catPatchText(base, await r.text());
  return new Response(request.method === "HEAD" ? null : t, { headers: { "content-type": "text/javascript; charset=utf-8", "cache-control": "public, max-age=31536000, immutable" } });
}
// ==== fine categorie unificate ====
'''
JS = (JS.replace("__CATJSON__", json.dumps(PALJ, ensure_ascii=True)).replace("__CATCSS__", json.dumps(CSS))
        .replace("__UCMAP__", json.dumps(M.PL_MAP)).replace("__UTMAP__", json.dumps(M.LEGACY_TOPIC)).replace("__EVNT__", EVNT))
JS = JS.replace("const __CATCH = {", "const __EV_TOPICS = %s;\nconst __PL_IDS = %s;\nconst __CATCH = {" % (json.dumps(M.EV_TOPICS), json.dumps(M.PL_IDS)))
rep('const __NAV_CHUNK = "/_next/static/chunks/3qon-egcubcce.js";', JS + 'const __NAV_CHUNK = "/_next/static/chunks/3qon-egcubcce.js";', "blocco categorie")
# instradamento richieste dei chunk
rep('    if (new URL(request.url).pathname === __PLANNER_CHUNK_NEW) return __plannerChunk(request, env);',
    '    if (new URL(request.url).pathname === __PLANNER_CHUNK_NEW) return __plannerChunk(request, env);\n    { const __cm = new URL(request.url).pathname.match(/^\\/_next\\/static\\/chunks\\/([A-Za-z0-9_-]+)-c1\\.js$/); if (__cm && __CATCH[__cm[1]]) return __catChunk(request, env, __cm[1]); }', "route chunk")
# rinomina riferimenti nell'HTML / RSC
rep('const FROM = "3qon-egcubcce.js", TO = "3qon-egcubcce-p13.js", KEEP = FROM.length - 1;', 'const FROM = "3qon-egcubcce.js", TO = "3qon-egcubcce-p13.js", KEEP = 40;', "keep")
rep('const rep = (x) => x.split(FROM).join(TO).split(PF).join(PT);', 'const rep = (x) => x.split(FROM).join(TO).split(PF).join(PT).split("23yk88nqaf3lv.js").join("23yk88nqaf3lv-c1.js").split("31hpjp8vdsb62.js").join("31hpjp8vdsb62-c1.js").split("338za-4bfe5xt.js").join("338za-4bfe5xt-c1.js");', "rename")
# ---------- 9. client globale (mo-client): CSS, etichette de/sl ----------
mo = (ROOT / "tools" / "mo-client.js").read_text(encoding="utf8")
mo = re.sub(r'  /\*CATS\*/.*?/\*ENDCATS\*/\n', '', mo, flags=re.S)
hook = '  var st = document.createElement("style"); st.id = "mo-css"; st.textContent = CSS;'
block = '  /*CATS*/var CATS = %s;/*ENDCATS*/\n  CSS += %s;\n' % (json.dumps(PALJ, ensure_ascii=True), json.dumps(CSS))
if "/*CATS*/" not in mo: mo = mo.replace(hook, block + hook)
fn = '''  function catLabels() {
    if (L !== "de" && L !== "sl") return;
    var els = document.querySelectorAll("[data-cat]");
    for (var i = 0; i < els.length; i++) {
      var c = CATS[els[i].getAttribute("data-cat")]; if (!c || !c.l[L]) continue;
      for (var n = els[i].firstChild; n; n = n.nextSibling) {
        if (n.nodeType !== 3 || !n.nodeValue.trim()) continue;
        var tx = n.nodeValue.trim(); if (tx === c.l.it || tx === c.l.en) n.nodeValue = n.nodeValue.replace(tx, c.l[L]); break;
      }
    }
  }
  function tick() { repair(); setup(); counters(); catLabels(); }'''
if "function catLabels" not in mo: mo = mo.replace("  function tick() { repair(); setup(); counters(); }", fn)
(ROOT / "tools" / "mo-client.js").write_text(mo, encoding="utf8")
a = s.index("const __MO_JS = "); b = s.index(";\n// ==== fine movimento ====", a)
s = s[:a] + "const __MO_JS = " + json.dumps(mo, ensure_ascii=True) + s[b:]
rep('const __BUILD_ID = "1796228039";', 'const __BUILD_ID = "1796229040";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
