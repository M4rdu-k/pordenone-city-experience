#!/usr/bin/env python3
"""Icone infografiche (SVG inline, currentColor) per le categorie dei luoghi: elenco /guide e chip categoria."""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    if s.count(old) != n: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}/{n}): {label}")
    s = s.replace(old, new)
ICO = {
 "alloggio": "<path d='M2 9.5 12 3l10 6.5'/><path d='M4 21v-8h16v8M4 17h16M7 13v-2h4v2'/>",
 "ristorante": "<path d='M3 3v6M5 3v6M7 3v6M3 9a2 2 0 0 0 4 0M5 11v10'/><circle cx='12' cy='12' r='4'/><path d='M20 21V3c-2.5 1.2-4 4-4 8h4'/>",
 "bar": "<path d='M7 3h10v5a5 5 0 0 1-10 0zM12 13v8M8 21h8M7 7.5h10'/>",
 "pub": "<path d='M5 7h11v13H5zM16 10h2.5a1.5 1.5 0 0 1 1.5 1.5v3a1.5 1.5 0 0 1-1.5 1.5H16M8 11v5M11 11v5'/><path d='M5 7c0-2 2-3 3.5-3 1 0 1.5.5 2.5.5s2-.5 3-.5c1 0 2 .8 2 3'/>",
 "enoteca": "<path d='M10 2h4v4c0 1.5 2 2.5 2 5v10a1 1 0 0 1-1 1H9a1 1 0 0 1-1-1V11c0-2.5 2-3.5 2-5zM8 14h8v4H8z'/>",
 "pasticceria": "<path d='M3 16c0-5.5 4-10 9-10s9 4.500 9 10l-3 1c-.5-3-2.500-5.500-6-5.500S8.500 14 8 17z'/><path d='M12 6v5.500M7.500 8l2 3.500M16.500 8l-2 3.500'/>",
 "parcheggi": "<rect x='4' y='3' width='16' height='18' rx='3'/><path d='M9.500 17V7H13a3 3 0 0 1 0 6H9.500'/>",
 "trasporti": "<rect x='4' y='3' width='16' height='15' rx='2.500'/><path d='M4 11h16M7 7h10M8 18v2.500M16 18v2.500'/><circle cx='8' cy='14.500' r='.8'/><circle cx='16' cy='14.500' r='.8'/>",
 "formazione": "<path d='m2 9 10-5 10 5-10 5zM6 11.500V16c0 1.500 2.700 3 6 3s6-1.500 6-3v-4.500M22 9v6'/>",
 "ritrovo": "<circle cx='12' cy='7' r='2.600'/><path d='M7.500 19v-3.500a4.500 4.500 0 0 1 9 0V19z'/><circle cx='4.500' cy='9.500' r='1.800'/><path d='M1.500 18v-2.500a3 3 0 0 1 3-3'/><circle cx='19.500' cy='9.500' r='1.800'/><path d='M22.500 18v-2.500a3 3 0 0 0-3-3'/>",
}
ICO = {k: re.sub(r"(\d)\.(\d)00", r"\1.\2", v) for k, v in ICO.items()}
HEAD = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' width='1em' height='1em' fill='none' stroke='currentColor' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round' focusable='false' aria-hidden='true'>"
js = "const __CAT_ICO = " + json.dumps({k: HEAD + v + "</svg>" for k, v in ICO.items()}, ensure_ascii=True, separators=(",", ":")) + ";\nfunction __catIco(id) { return __CAT_ICO[id] || \"\"; }"
rep('function __UCN(a) { return [...new Set(a.map(__UC))]; }', 'function __UCN(a) { return [...new Set(a.map(__UC))]; }\n' + js, "icone")
rep('const __CAT_CSS = "', 'const __CAT_CSS = ".cat-ico{display:inline-flex;width:1.25em;height:1.25em;flex:none;color:var(--cc);vertical-align:-.2em}.cat-ico svg{width:100%;height:100%}', "css")
rep('children: [j(`placeCats.${a3.c}`), " ", (0, b.jsx)("span", { className: "text-gold-deep"',
    'children: [(0, b.jsx)("span", { className: "cat-ico", "aria-hidden": true, dangerouslySetInnerHTML: { __html: __catIco(a3.c) } }), j(`placeCats.${a3.c}`), " ", (0, b.jsx)("span", { className: "text-gold-deep"', "chip")
rep('className: "text-4xl", children: j(`placeCats.${a3.c}`) })',
    'className: "text-4xl", children: [(0, b.jsx)("span", { className: "cat-ico", "aria-hidden": true, dangerouslySetInnerHTML: { __html: __catIco(a3.c) } }), " ", j(`placeCats.${a3.c}`)] })', "h2")
rep('`<span class="cat-chip" data-cat="${id}">${__atlEsc(c.l[loc] || c.l.en)}</span>`',
    '`<span class="cat-chip" data-cat="${id}">${__catIco(id) ? `<span class="cat-ico" aria-hidden="true">${__catIco(id)}</span>` : ""}${__atlEsc(c.l[loc] || c.l.en)}</span>`', "catChip")
bid = re.search(r'const __BUILD_ID = "(\d+)"', s).group(1)
rep(f'const __BUILD_ID = "{bid}"', f'const __BUILD_ID = "{int(bid)+1}"', "build id")
SRC.write_text(s, encoding="utf8"); print("ok")
