#!/usr/bin/env python3
"""Home: i quattro numeri (Eventi, Luoghi in mappa, Personaggi, Itinerari) diventano link alle pagine corrispondenti.
Footer: menu a gruppi con sottosezioni (nav con aria-label, h3 + ul, nessun contenuto nascosto).
Eseguire dalla radice: python3 tools/apply_patch_2026-12-17a_stat_link_footer.py (idempotente)."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")

def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old))
    s = s.replace(old, new)

if "/*pce-nav*/" in s:
    print("gia' applicato"); raise SystemExit

# 1) numeri della home -> link
rep('c2 = [{ n: _.f.length, label: a2("nav.events") }, { n: new Set(ad.f.filter((a3) => a3.lat != null).map((a3) => a3.venueId ?? a3.id)).size, label: a2("nav.map") }, { n: aa.f.length, label: a2("people.eyebrow") }, { n: ae.o.length, label: a2("nav.itineraries") }];',
    'c2 = [{ n: _.f.length, label: a2("nav.events"), href: "/events" }, { n: new Set(ad.f.filter((a3) => a3.lat != null).map((a3) => a3.venueId ?? a3.id)).size, label: a2("nav.map"), href: "/map" }, { n: aa.f.length, label: a2("people.eyebrow"), href: "/discover" }, { n: ae.o.length, label: a2("nav.itineraries"), href: "/itineraries" }];',
    "stat-data")
rep('(0, b.jsxs)("li", { className: "bg-ivory p-8", children: [(0, b.jsx)("p", { className: "font-display text-[clamp(3.5rem,8vw,6.5rem)] leading-none text-navy", children: (0, b.jsx)("span", { "data-gsap": "count", "data-value": a3.n, children: a3.n }) }), (0, b.jsx)("div", { className: "rule-gold mt-4 w-16", "aria-hidden": true }), (0, b.jsx)("p", { className: "label mt-4 text-slate-deep", children: a3.label })] }, a3.label)',
    '(0, b.jsx)("li", { className: "bg-ivory", children: (0, b.jsxs)(e.f, { href: a3.href, className: "pce-stat p-8", children: [(0, b.jsx)("p", { className: "font-display text-[clamp(3.5rem,8vw,6.5rem)] leading-none text-navy", children: (0, b.jsx)("span", { "data-gsap": "count", "data-value": a3.n, children: a3.n }) }), (0, b.jsx)("div", { className: "rule-gold mt-4 w-16", "aria-hidden": true }), (0, b.jsx)("p", { className: "label mt-4 text-slate-deep", children: a3.label })] }) }, a3.label)',
    "stat-li")

# 2) footer: nav a gruppi (sposta il nav dopo il blocco fonti, a tutta larghezza; "Il progetto" assorbe about)
nav_old = '(0, b.jsxs)("nav", { "aria-label": a2("footer.explore"), className: "md:col-span-3", children: [(0, b.jsx)("h2", { className: "label mb-5 text-gold", children: a2("footer.explore") }), (0, b.jsx)("ul", { className: "space-y-1", children: s.x.map((c2) => (0, b.jsx)("li", { children: (0, b.jsx)(v.f, { href: `/${c2}`, className: "inline-flex min-h-11 items-center hover:text-gold", children: a2(`nav.${c2}`) }) }, c2)) })] }), '
rep(nav_old, "", "footer-nav-old")
about_old = ', (0, b.jsx)("ul", { className: "flex flex-wrap gap-x-6", children: (0, b.jsx)("li", { children: (0, b.jsx)(v.f, { href: "/about", className: "inline-flex min-h-11 items-center hover:text-gold", children: a2("nav.about") }) }) })'
rep(about_old, "", "footer-about-old")
rep('className: "space-y-8 md:col-span-4", children: [(0, b.jsxs)("div", { children: [(0, b.jsx)("h2", { className: "label mb-3 text-gold", children: a2("footer.sources") })',
    'className: "pce-fsrc space-y-8", children: [(0, b.jsxs)("div", { children: [(0, b.jsx)("h2", { className: "label mb-3 text-gold", children: a2("footer.sources") })', "footer-src")
rep('children: a2("footer.credits") }), (0, b.jsx)("p", { className: "text-sm", children: a2("footer.creditsText") })] })] })] }), (0, b.jsx)("div", { className: "border-t border-ivory/10"',
    'children: a2("footer.credits") }), (0, b.jsx)("p", { className: "text-sm", children: a2("footer.creditsText") })] })] }), __footNav(b.jsx, b.jsxs, v.f, a2)] }), (0, b.jsx)("div", { className: "border-t border-ivory/10"', "footer-ins")

helper = '''/*pce-nav*/
const __FN_GROUPS = [
  ["discover", ["origini-della-citta", "ricerca-scienza", "natura-parchi", "locali-storici", "gallery"]],
  ["culture", ["musei-mostre", "atlante-poesia", "scrittori", "artisti", "cinema-fotografia", "musica"]],
  ["events", ["map", "itineraries", "fiere", "meteo-informazioni"]],
  ["guide", ["transport", "giunta", "scuole-circoli", "media-locali", "radio"]],
  [null, ["about", "download"]]
];
function __footNav(jsx, jsxs, A, t) {
  const cls = "inline-flex min-h-11 items-center hover:text-gold";
  const li = (k) => jsx("li", { children: jsx(A, { href: "/" + k, className: cls, children: t("nav." + k) }) }, k);
  const groups = __FN_GROUPS.map(([head, kids]) => jsxs("div", { children: [
    jsx("h3", { className: "pce-fh font-display", children: head ? jsx(A, { href: "/" + head, className: cls + " hover:text-gold", children: t("nav." + head) }) : t("footer.project") }),
    jsx("ul", { className: "pce-fl", children: kids.map(li) })
  ] }, head || "project"));
  return jsxs("nav", { "aria-label": t("footer.explore"), className: "pce-fnav", children: [
    jsx("h2", { className: "label mb-5 text-gold", children: t("footer.explore") }),
    jsx("div", { className: "pce-fgrid", children: groups })
  ] });
}
// ==== fine nav footer ====
'''
rep('const __BUILD_ID = "', helper + 'const __BUILD_ID = "', "helper")

# 3) CSS (accodato alla costante __REV_CSS, una sola riga JSON)
css = ('.pce-stat{display:block;height:100%;color:inherit;text-decoration:none;transition:background-color .2s}'
       '.pce-stat:hover{background:#fff}.pce-stat .label::after{content:"\\2192" / "";margin-left:.6em;display:inline-block;transition:transform .2s}'
       '.pce-stat:hover .label::after{transform:translateX(.25em)}'
       '.pce-fnav{grid-column:1/-1}.pce-fgrid{display:grid;gap:2rem 1.5rem;grid-template-columns:repeat(auto-fit,minmax(11.5rem,1fr))}'
       '.pce-fh{font-size:1.25rem;line-height:1.2;margin:0 0 .5rem}.pce-fl{list-style:none;margin:0;padding:0}'
       '@media(min-width:768px){.pce-fsrc{grid-column:span 7/span 7}}'
       '@media(prefers-reduced-motion:reduce){.pce-stat,.pce-stat .label::after{transition:none}.pce-stat:hover .label::after{transform:none}}')
i = s.index("const __REV_CSS = ")
j = s.index("\n", i)
cur = json.loads(s[i + len("const __REV_CSS = "):j].rstrip().rstrip(";"))
s = s[:i] + "const __REV_CSS = %s;" % json.dumps(cur + css) + s[j:]

# 4) invalida la cache di bordo
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8")
print("ok build", int(m.group(1)) + 1)
