#!/usr/bin/env python3
"""Giunta: foto di gruppo senza scritta social e migliorata; riquadro "Comune di Pordenone" spostato qui da Guida e Oggi."""
import pathlib, re, base64, json
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old)); s = s.replace(old, new)

# 1) foto di gruppo (JPEG 1920x880, creato con tools/enhance_giunta_foto.py)
jpg = (ROOT / "assets/site/giunta-gruppo.jpg").read_bytes()
m = re.search(r'"giunta-gruppo": "[A-Za-z0-9+/=]+"', s); assert m and len(re.findall(r'"giunta-gruppo": "', s)) == 1
s = s[:m.start()] + '"giunta-gruppo": "' + base64.b64encode(jpg).decode() + '"' + s[m.end():]
rep('width="960" height="531" decoding="async"', 'width="1920" height="880" decoding="async"', "img-size")
m = re.search(r'__LIT_VER = "(\d+)"', s); rep(m.group(0), '__LIT_VER = "%d"' % (int(m.group(1)) + 1), "lit-ver")

# 2) riquadro contatti del Comune dentro la pagina Giunta
ICON = lambda p: '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + p + '</svg>'
ic = {
  "addr": ICON('<path d="M3 21h18"/><path d="M5 21V7l8-4v18"/><path d="M19 21V11l-6-4"/><path d="M9 9v.01M9 12v.01M9 15v.01M9 18v.01"/>'),
  "tel": ICON('<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.8 19.8 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>'),
  "mail": ICON('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>'),
  "clock": ICON('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
  "ext": ICON('<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>'),
  "in": ICON('<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>'),
  "yt": ICON('<circle cx="12" cy="12" r="10"/><path d="m10 8 6 4-6 4z"/>'),
}
module = r'''
// ==== Giunta: contatti del Comune (spostati qui da Guida e Oggi) ====
const __GI_CO = {
  site: "https://www.comune.pordenone.it/it", address: "Corso Vittorio Emanuele II, 64 — 33170 Pordenone", phone: "0434 392111",
  pec: "comune.pordenone@certgov.fvg.it", email: "urp@comune.pordenone.it",
  urp: "https://www.comune.pordenone.it/it/amministrazione/aree-amministrative/settore-1-democrazia/comunicazione/ufficio-relazioni-con-il-pubblico-urp",
  linkedin: "https://it.linkedin.com/company/comunedipordenone", youtube: "https://youtube.com/playlist?list=PL0-4-_KQm2vBPYUFjTZGidCHHFkPsf3-c"
};
const __GI_CO_TXT = {
  it: { h: "Dove trovare il Comune", t: "Comune di Pordenone", addr: "Indirizzo", tel: "Centralino", mail: "Email URP", pec: "PEC", urp: "Orari dell'Ufficio relazioni con il pubblico", site: "Sito del Comune", note: "Il Comune è presente anche su Facebook, Instagram, WhatsApp e Telegram: i link aggiornati sono sul sito ufficiale.", ext: "si apre in una nuova scheda" },
  en: { h: "Reaching the City", t: "City of Pordenone", addr: "Address", tel: "Switchboard", mail: "Public office email", pec: "Certified email", urp: "Public relations office opening hours", site: "City website", note: "The City is also on Facebook, Instagram, WhatsApp and Telegram: current links are on the official website.", ext: "opens in a new tab" }
};
const __GI_CO_IC = __IC_JSON__;
function __giComune(loc) {
  const X = __GI_CO_TXT[loc] || __GI_CO_TXT.en, C = __GI_CO, E = __atlEsc, I = __GI_CO_IC;
  const T = Object.assign({}, __ATL_TXT[loc], __GI_TXT[loc]);
  const ex = (u, c, ico, txt) => `<a class="${c}" href="${E(u)}" target="_blank" rel="noopener noreferrer">${ico ? ico + " " : ""}<span>${E(txt)}</span><span class="gi-sr"> (${E(X.ext)})</span></a>`;
  const row = (ico, k, v) => `<li>${ico}<span class="gi-co-b"><span class="gi-co-k">${E(k)}</span>${v}</span></li>`;
  return `<section id="contatti-comune" class="atl-sec" aria-labelledby="gi-c-h"><div class="container-page"><div class="atl-head"><h2 id="gi-c-h" class="atl-h2">${E(X.h)}</h2>${__atlBtn(T, "gi-co")}</div><div id="gi-co" class="gi-co"><p class="gi-co-l">${E(X.t)}</p><ul class="gi-co-ul">${row(I.addr, X.addr, `<address>${E(C.address)}</address>`)}${row(I.tel, X.tel, `<a href="tel:+390434392111">${E(C.phone)}</a>`)}${row(I.mail, X.mail, `<a href="mailto:${E(C.email)}">${E(C.email)}</a>`)}${row(I.mail, X.pec, `<span>${E(C.pec)}</span>`)}<li>${I.clock}<span class="gi-co-b">${ex(C.urp, "gi-co-a", "", X.urp)}</span></li></ul><div class="gi-co-btns">${ex(C.site, "gi-co-btn gi-co-gold", "", X.site).replace("</a>", " " + I.ext + "</a>")}${ex(C.linkedin, "gi-co-btn", I.in, "LinkedIn")}${ex(C.youtube, "gi-co-btn", I.yt, "YouTube")}</div><p class="gi-co-n">${E(X.note)}</p></div></div></section>`;
}
const __GI_CO_STYLE = `
.gi-co{background:#0c1621;color:#f4f1ea;border-top:3px solid #e3b45f;padding:1.75rem 1.5rem 1.9rem;max-width:46rem}
@media(min-width:640px){.gi-co{padding:2.25rem 2.5rem 2.4rem}}
.gi-co-l{margin:0;font-size:.78rem;letter-spacing:.22em;text-transform:uppercase;color:#e3b45f}
.gi-co-ul{list-style:none;margin:1.1rem 0 0;padding:0}
.gi-co-ul>li{display:flex;gap:.9rem;align-items:flex-start;padding:.95rem 0;border-top:1px solid rgba(244,241,234,.12)}
.gi-co-ul>li:first-child{border-top:0}
.gi-co-ul>li>svg{flex:none;margin-top:.2rem;color:#e3b45f}
.gi-co-b{display:flex;flex-direction:column;gap:.2rem;min-width:0;overflow-wrap:anywhere;font-size:1.02rem;line-height:1.45}
.gi-co-k{font-size:.85rem;color:rgba(244,241,234,.68)}
.gi-co address{font-style:normal}
.gi-co a{color:#f4f1ea;text-decoration:underline;text-decoration-color:#e3b45f;text-underline-offset:.3em;text-decoration-thickness:1.5px}
.gi-co a:hover{color:#e3b45f}
.gi-co a:focus-visible{outline:3px solid #e3b45f;outline-offset:3px}
.gi-co-ul a{display:inline-flex;align-items:center;min-height:1.75rem}
.gi-co-btns{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1.4rem}
.gi-co .gi-co-btn{display:inline-flex;align-items:center;gap:.55rem;min-height:2.75rem;padding:.6rem 1.1rem;border:1px solid rgba(244,241,234,.45);text-decoration:none;font-size:.78rem;letter-spacing:.18em;text-transform:uppercase;color:#f4f1ea}
.gi-co .gi-co-btn:hover{border-color:#e3b45f;color:#e3b45f}
.gi-co .gi-co-gold{background:#e3b45f;border-color:#e3b45f;color:#0c1621}
.gi-co .gi-co-gold:hover{background:#f0c67c;color:#0c1621}
.gi-co-n{margin:1.2rem 0 0;font-size:.85rem;line-height:1.5;color:rgba(244,241,234,.72)}
.gi-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
`;
// ==== fine contatti Giunta ====
'''.replace("__IC_JSON__", json.dumps(ic, ensure_ascii=False))
rep('\nfunction __giuntaPage(loc, css) {', '\n' + module + 'function __giuntaPage(loc, css) {', "module")
rep('${__GI_STYLE}${__NAV_FIT_CSS}</style>', '${__GI_STYLE}${__GI_CO_STYLE}${__NAV_FIT_CSS}</style>', "style")
rep('<ul id="gi-others" class="wr-cards">${rest}</ul></div></section>${__giSubSection(loc)}', '<ul id="gi-others" class="wr-cards">${rest}</ul></div></section>${__giComune(loc)}${__giSubSection(loc)}', "section")

# traduzioni de/sl (la pagina si genera in inglese e si traduce con __TR); non si toccano le voci gia' presenti
tr = {
  "Reaching the City": ["So erreichen Sie die Stadtverwaltung", "Kako doseči občino"],
  "City of Pordenone": ["Stadt Pordenone", "Občina Pordenone"],
  "Address": ["Adresse", "Naslov"],
  "Switchboard": ["Zentrale", "Centrala"],
  "Public office email": ["E-Mail des Bürgerbüros (URP)", "E-naslov urada za odnose z javnostjo (URP)"],
  "Certified email": ["Zertifizierte E-Mail (PEC)", "Overjena e-pošta (PEC)"],
  "Public relations office opening hours": ["Öffnungszeiten des Bürgerbüros (URP)", "Uradne ure urada za odnose z javnostjo (URP)"],
  "City website": ["Website der Stadt", "Spletna stran občine"],
  "The City is also on Facebook, Instagram, WhatsApp and Telegram: current links are on the official website.": ["Die Stadt ist auch auf Facebook, Instagram, WhatsApp und Telegram vertreten: Die aktuellen Links finden Sie auf der offiziellen Website.", "Občina je prisotna tudi na Facebooku, Instagramu, WhatsAppu in Telegramu: aktualne povezave so na uradni spletni strani."],
  "opens in a new tab": ["öffnet in neuem Tab", "se odpre v novem zavihku"],
}
add = "\n__AUTOGEN_TR__"
add = ("\n;(() => { const __o = " + json.dumps(tr, ensure_ascii=True) + "; for (const k in __o) if (!(k in __TR)) __TR[k] = __o[k]; })();")
i = s.find("const __TR = {"); e = s.find("\n", i)
assert i > 0 and s.count("const __TR = {") == 1
s = s[:e] + add + s[e:]

# 3) il riquadro esce da Guida e Oggi (si sposta, non si duplica)
rep('children: [(0, b.jsxs)("div", { className: "space-y-10", children: [(0, b.jsx)(g.U, {}), (0, b.jsx)(g.o, {})] }), (0, b.jsx)(g.A, {})] })',
    'children: [(0, b.jsxs)("div", { className: "space-y-10", children: [(0, b.jsx)(g.U, {}), (0, b.jsx)(g.o, {})] })] })', "guide")
rep('"container-page grid gap-10 py-14 lg:grid-cols-[1.4fr_1fr]", children: [(0, b.jsxs)("div", { className: "space-y-10"', '"container-page grid gap-10 py-14", children: [(0, b.jsxs)("div", { className: "space-y-10"', "guide-grid")
rep('className: "mt-16 grid gap-10 lg:grid-cols-[1.4fr_1fr]", children: [(0, b.jsx)(af.U, {}), (0, b.jsx)(af.A, {})] })', 'className: "mt-16 grid gap-10", children: [(0, b.jsx)(af.U, {})] })', "today")

m = re.search(r'__BUILD_ID = "(\d+)"', s); rep(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), "build")
SRC.write_text(s, encoding="utf8"); print("ok")
