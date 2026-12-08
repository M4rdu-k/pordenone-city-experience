#!/usr/bin/env python3
"""llms.txt: eccezione di licenza; tre titoli troppo lunghi; eventi conclusi esclusi dai dati strutturati."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
JS = ROOT / "tools" / "seo-fix.js"
old = JS.read_text(encoding="utf8")

def rep(text, a, b, label):
    assert text.count(a) == 1, (label, text.count(a))
    return text.replace(a, b)

new = rep(old, "function __sfPages() {", '''const __SF_TITLE = {
  "de/": "Pordenone City Experience — Reiseführer: Menschen, Orte, Events",
  "en/artists": "Artists of Pordenone: painters, sculptors, comics artists",
  "de/artists": "Künstler aus Pordenone: Maler, Bildhauer, Comiczeichner"
};
// Toglie dai dati strutturati gli eventi finiti prima di oggi (data di Roma).
function __sfLd(html, today) {
  return html.replace(/(<script type="application\\/ld\\+json"[^>]*>)([\\s\\S]*?)<\\/script>/g, (all, open, json) => {
    let data;
    try { data = JSON.parse(json); } catch (e) { return all; }
    const live = (e) => !(e && e["@type"] === "Event" && (e.endDate || e.startDate) && String(e.endDate || e.startDate).slice(0, 10) < today);
    const list = Array.isArray(data) ? data : data["@graph"] || [data];
    const kept = list.filter(live);
    if (kept.length === list.length) return all;
    if (!kept.length) return "";
    const out = Array.isArray(data) ? kept : { ...data, "@graph": kept };
    return open + JSON.stringify(out).replace(/</g, "\\\\u003c") + "</script>";
  });
}
function __sfPages() {''', "titoli")
new = rep(new, '''  let title = (/<title>([^<]*)<\\/title>/.exec(head) || [])[1] || "";
''', '''  let title = (/<title>([^<]*)<\\/title>/.exec(head) || [])[1] || "";
  const fixed = __SF_TITLE[page.lang + "/" + page.key];
  if (fixed) {
    head = head.replace("<title>" + title + "</title>", () => "<title>" + fixed + "</title>"); title = fixed;
    set("property", "og:title", fixed);
  }
''', "titolo")
new = rep(new, "  return head + skin + body;\n", '''  const today = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Rome" }).format(new Date());
  return __sfLd(head + skin + body, today);
''', "ld")
s = rep(s, old.strip(), new.strip(), "blocco")
JS.write_text(new, encoding="utf8")
s = rep(s, "- Immagini: licenza CC BY 4.0, crediti in /it/about",
        "- Immagini del progetto: licenza CC BY 4.0; le immagini di Wikimedia Commons o di altre fonti mantengono la licenza indicata alla fonte. Dettagli in /it/note-legali", "llms")
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
