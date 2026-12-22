#!/usr/bin/env python3
"""Armonia grafica: un solo tipo di pulsante, etichetta, scheda, angolo e pie' di pagina; blu del marchio al posto di verdi scuri e quasi neri.
Le stesse regole valgono per i sorgenti in tools/ e per il Worker, cosi' restano uguali. Rilanciabile."""
import json, pathlib, re, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
W, T = ROOT / "worker/worker.patched.mjs", ROOT / "tools"
GOLD = r"(?:var\(--color-gold,#e3b45f\)|#e3b45f)"

def common(s):
    """Schede e note: filo sottile al posto delle fasce spesse, uguali ovunque."""
    s = re.sub(r"(border:1px solid [^;{}]+;)border-(?:left|top):3px solid %s;" % GOLD, r"\1", s)
    s = re.sub(r"border-(left|top):[34]px solid (%s)" % GOLD, r"border-\1:1px solid \2", s)
    s = s.replace(".pce-ev article.is-live{border-top-color:#16a34a}", ".pce-ev article.is-live{border-color:#357a3c}")
    s = s.replace(".fl-aq{border-left:4px solid #3fa37a}.fl-q2{border-left-color:#d6b43c}.fl-q3{border-left-color:#e08a2e}.fl-q4,.fl-q5{border-left-color:#d0141b}", ".fl-aq{border-color:#3fa37a}.fl-q2{border-color:#d6b43c}.fl-q3{border-color:#e08a2e}.fl-q4,.fl-q5{border-color:#d0141b}")
    s = s.replace("#16a34a", "#357a3c").replace("rgba(22,163,74", "rgba(53,122,60")
    return s

INK = {"#0c1a28": "#05143d", "#0c1523": "#05143d", "#0e1a2b": "#071b51", "#16253b": "#122d6b", "#16253a": "#0e275f"}
def near_black(s):
    for a, b in INK.items(): s = s.replace(a, b)
    return s

def dark_pages(s):
    """Sport, media, natura: blu del marchio, angoli del sito, una firma sola (quella del pie' di pagina)."""
    s = re.sub(r"(?<!place-items:center;)border-radius:(?:2px [\d.]+rem 2px 2px|99px)", "border-radius:2px", s)
    s = re.sub(r"#(?:10202e|13263a|10261f)\b", "#0e275f", s)
    s = re.sub(r"(\.(?:ml|np)-hero\{[^}]*?);background:radial-gradient\([^}]*\}", r"\1}", s)
    s = s.replace("border-left:.4rem solid #e3b45f;padding-left:1rem;margin-bottom:1.25rem", "margin-bottom:1.25rem")
    s = re.sub(r"\n?\.(sc|ml|np)-sign\{[^}]*\}\.\1-sign::before,\.\1-sign::after\{[^}]*\}", "", s)
    return re.sub(r'<div class="(?:sc|ml|np)-w (?:sc|ml|np)-sign">Realised by MNC Software Development</div>', "", s)

def rounded(s):
    """Riquadri meteo e regione: niente angoli tondi (il tasto play resta un cerchio)."""
    s = re.sub(r"border-radius:(?:\d{2}px|6px|0 14px 14px 0)", "border-radius:2px", s)
    return re.sub(r"(?<!height:4\.5rem;)border-radius:999px", "border-radius:2px", s)

def ink(s):
    return re.sub(r"rgba\(16,28,45", "rgba(07,27,81", re.sub("#101c2d", "#071b51", s, flags=re.I))

def widget(s):
    s = re.sub(r"border-radius:(?:999|2\d|1\d|8)px", "border-radius:2px", s)
    s = re.sub(r"font:600 (2\dpx/[\d.]+) Georgia,serif", r"font:400 \1 var(--font-display,Georgia,serif)", s)
    return s.replace("#0a121b", "#05143d").replace("#1a2c44", "#122d6b").replace("#f6d27a", "#e3b45f")

def panel(s):
    """Avviso cookie, pulsante e pannello accessibilita': stessi angoli e stesso filo del resto."""
    s = re.sub(r"border-radius:\.(?:4|55|9)rem", "border-radius:2px", s)
    return s.replace("border:2px solid #e3b45f", "border:1px solid #e3b45f")

HOOK = '  if (typeof __FOOT === "object" && body.includes("<footer") && !body.includes("pce-fnav")) body = body.replace(/<footer[\\s\\S]*?<\\/footer>/, () => __FOOT[lang]);\n'
SKIN = '  const skin = typeof __PCE_SKIN === "string"'
def full_footer(s):
    """Stesso pie' di pagina completo su tutte le pagine (quelle statiche ne avevano uno ridotto)."""
    assert s.count(SKIN) == 1
    return s if HOOK in s else s.replace(SKIN, HOOK + SKIN)

EXTRA = {"sport-page.js": (dark_pages,), "download-page.js": (dark_pages,), "media-page.js": (dark_pages,), "natura-page.js": (dark_pages,), "scuole-page.js": (dark_pages,), "fvg-page.js": (rounded,),
         "pop-client.js": (ink,), "c3d-client.js": (ink,), "a11y-panel.js": (panel,), "webcam-client.js": (widget,), "unesco-client.js": (widget,), "bus-lines-client.js": (widget,), "seo-fix.js": (full_footer,)}
for p in [*T.glob("*.js"), T / "gap.css"]:
    t = p.read_text(encoding="utf8"); new = near_black(common(t))
    for f in EXTRA.get(p.name, ()): new = f(new)
    if new != t: p.write_text(new, encoding="utf8")
p = ROOT / "widgets/meteo-widget.html"; p.write_text(widget(p.read_text(encoding="utf8")), encoding="utf8")

s = W.read_text(encoding="utf8")
s = dark_pages(near_black(common(s)))
# scheda Friuli Venezia Giulia sulla mappa
FVG = {'background:linear-gradient(155deg,#123070,#071b51 70%);border:1px solid rgba(227,180,95,.45);border-radius:20px;padding:22px;': 'background:#071b51;border:1px solid rgba(227,180,95,.45);border-radius:2px;padding:clamp(1.4rem,4vw,2.2rem);',
       'font:600 22px/1.25 Georgia,serif;color:#f6d27a': 'font:400 1.9rem/1.12 var(--font-display,Georgia,serif);color:#f4f1ea',
       'min-height:44px;padding:0 18px;border:1px solid #e3b45f;border-radius:999px;color:#f3d9a0;font-weight:600;text-decoration:none': 'min-height:44px;padding:0 1.1rem;border:1px solid #e3b45f;border-radius:2px;color:#f4f1ea;font:600 .75rem/1.2 var(--font-sans,system-ui);letter-spacing:.11em;text-transform:uppercase;text-decoration:none'}
for a, b in FVG.items():
    assert s.count(a) == 1 or s.count(b) == 1, a[:60]; s = s.replace(a, b)
L = s.split("\n")
def line(start, fn):
    hit = [i for i, l in enumerate(L) if l.startswith(start)]; assert len(hit) == 1, (start, hit); L[hit[0]] = fn(L[hit[0]])
line("const __C3D_JS = ", ink); line("const __POP_JS = ", ink); line("const __METEO_JS = ", widget); line("const __WEBCAM_JS = ", widget); line("const __UNESCO_JS = ", widget); line("const __BUSLINES_JS = ", widget)
line('        }, "viewport", 0, { themeColor: ', ink)
for i, l in enumerate(L):
    if re.search(r"\.(?:fv|fl)-[a-z0-9]+[^{}]*\{", l) and "border-radius" in l and len(l) < 60000 and "fv-gal" in l or l.count(".fv-q{") : L[i] = rounded(l)
s = "\n".join(L)

i = next(i for i, l in enumerate(L) if "#ck-b{position:fixed" in l); s = s.replace(L[i], panel(L[i]))

s = s.replace("border:1px solid rgba(07,27,81,.2);border-radius:14px", "border:1px solid rgba(07,27,81,.2);border-radius:2px").replace("border:1px solid rgba(227,180,95,.3);border-radius:14px", "border:1px solid rgba(227,180,95,.3);border-radius:2px")

# etichette: piatte, con un punto del colore della categoria (prima: bolle lucide color pastello)
TAG = (".cat-chip,span.label.inline-flex.items-center.border.px-2,.badge,.pce-ev .st{border-radius:2px!important}"
       ".cat-chip{background:#fff;color:#071b51;border-color:rgba(07,27,81,.24)}.cat-chip .text-gold-deep{color:#6f4f0c}.cat-chip::before{border-radius:50%!important;transform:none!important}"
       ".pce-ev .st{display:inline-flex;align-items:center;gap:.45rem;padding:.3rem .7rem;border:1px solid rgba(07,27,81,.24);background-color:#fff;color:#334155}"
       ".pce-ev .st.live{border-color:#357a3c;color:#24592a}.pce-ev .st.soon{border-color:#b8862f;color:#6b4300}")
tag = re.compile(r"\.cat-chip,span\.label\.inline-flex\.items-center\.border\.px-2,\.badge,\.pce-ev \.st\{border-radius:999px!important.*?\.pce-ev \.st\{background-image:none;box-shadow:none\}\}")
n = len(tag.findall(s)); assert n == 2 or s.count(TAG) == 2, n
s = tag.sub(lambda m: TAG, s)
s = s.replace("h2[data-cat]{border-left:.4rem solid var(--cc);padding-left:.8rem}", "")

F = T / "data/footer.json"
if not F.exists():
    out = {}
    for lg in ("it", "en", "de", "sl"):
        r = urllib.request.Request("https://pordenonecityexperience.com/" + lg, headers={"User-Agent": "Mozilla/5.0"})
        out[lg] = re.search(r"<footer.*?</footer>", urllib.request.urlopen(r, timeout=60).read().decode(), re.S)[0]
    F.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
foot = json.loads(F.read_text(encoding="utf8"))
decl = "const __FOOT = " + json.dumps(foot, ensure_ascii=False) + ";\n"
s = re.sub(r"^const __FOOT = .*\n", "", s, flags=re.M)
at = (T / "seo-fix.js").read_text(encoding="utf8").split("\n")[0] + "\n"; assert s.count(at) == 1
s = s.replace(at, decl + at)
s = full_footer(s)

# poster ricolorati (tools/armonizza_download.py)
# con un'ora di cache nel KV, dopo un rilascio restavano online le immagini vecchie
s = s.replace('env.EVENTS.get("dl:" + m[1], { type: "stream", cacheTtl: 3600 })', 'env.EVENTS.get("dl:" + m[1], { type: "stream", cacheTtl: 60 })')
svgs = {p.stem: p.read_text(encoding="utf8") for p in sorted((ROOT / "assets/site/download").glob("*.svg"))}
s, n = re.subn(r"^const __DL_SVG = .*;$", lambda m: "const __DL_SVG = " + json.dumps(svgs, ensure_ascii=False) + ";", s, flags=re.M); assert n == 1

css = (T / "pce-skin.css").read_text(encoding="utf8"); assert "</style" not in css
s, n = re.subn(r"^const __PCE_SKIN = .*\n", lambda m: "const __PCE_SKIN = " + json.dumps(css, ensure_ascii=False) + ";\n", s, flags=re.M); assert n == 1
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(m.group(1)) + 1)
