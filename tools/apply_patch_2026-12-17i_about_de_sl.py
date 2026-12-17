#!/usr/bin/env python3
"""Il progetto in tedesco e sloveno: testi, niente piu' redirect /de|sl/about -> /en/about, sitemap e hreflang a 4 lingue. Idempotente."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
if '"title": "O projektu"' in s: print("gia' applicato"); raise SystemExit
TX = {
 "de": {"l": "de-DE", "title": "Das Projekt", "desc": "Warum Pordenone City Experience entstanden ist: das Portal eines in Pordenone lebenden Entwicklers, der sich für Kultur, Musik und Fotografie begeistert, um die Orte und Veranstaltungen seiner Stadt sichtbar zu machen.",
        "eyebrow": "Information", "h1": "Das Projekt", "lead": "Ein Portal, das aus der Liebe zur eigenen Stadt entstanden ist.",
        "upd": "Zuletzt aktualisiert: 17. Dezember 2026", "back": "Zurück zur Startseite", "listenBody": "Die Projektvorstellung anhören", "mailL": "E-Mail:", "webL": "Website:",
        "sec": [
          {"h": "Warum es entstanden ist", "b": [["p", "Pordenone City Experience ist aus dem Wunsch eines Entwicklers entstanden, der in Pordenone lebt und sich für Kultur, Musik und Fotografie begeistert: Er möchte den Orten und Veranstaltungen seiner geliebten Stadt mehr Sichtbarkeit geben."],
                                          ["p", "Das Portal vereint Veranstaltungen, Orte, Persönlichkeiten und Routen an einem Ort, damit Einheimische und Gäste Pordenone mühelos entdecken können."]]},
          {"h": "Was du findest", "b": [["ul", ["Veranstaltungen: der Kalender dessen, was in der Stadt geschieht.", "Orte auf der Karte: wo sich Museen, Theater, historische Lokale und Sehenswürdigkeiten befinden.", "Persönlichkeiten: die Menschen, die Pordenone einzigartig gemacht haben.", "Routen: Spaziergänge, um die Stadt zu entdecken."]]]},
          {"h": "Quellen und Unabhängigkeit", "b": [["p", "Das Projekt ist unabhängig und keine offizielle Website einer Institution. Jeder veröffentlichte Inhalt lässt sich auf eine redaktionelle Quelle zurückführen; nicht überprüfte Informationen sind als solche gekennzeichnet."]]},
          {"h": "Bilder und Lizenz", "b": [["p", "Fotos werden nur mit überprüfter Lizenz oder Genehmigung veröffentlicht. Sofern nicht anders angegeben, stehen die Inhalte der Website unter der Lizenz CC-BY 4.0; Einzelheiten stehen in den rechtlichen Hinweisen."]]},
          {"h": "Kontakt", "b": [["contact"]]}]},
 "sl": {"l": "sl-SI", "title": "O projektu", "desc": "Zakaj obstaja Pordenone City Experience: portal razvijalca iz Pordenona, ki ga navdušujejo kultura, glasba in fotografija, da bi mestu omogočil večjo prepoznavnost krajev in dogodkov.",
        "eyebrow": "Informacije", "h1": "O projektu", "lead": "Portal, nastal iz ljubezni do lastnega mesta.",
        "upd": "Zadnja posodobitev: 17. december 2026", "back": "Nazaj na začetno stran", "listenBody": "Poslušaj predstavitev projekta", "mailL": "E-pošta:", "webL": "Spletno mesto:",
        "sec": [
          {"h": "Zakaj je nastal", "b": [["p", "Pordenone City Experience je nastal iz želje razvijalca, ki živi v Pordenonu in ga navdušujejo kultura, glasba in fotografija, da bi krajem in dogodkom svojega ljubljenega mesta prinesel večjo prepoznavnost."],
                                        ["p", "Portal na enem mestu združuje dogodke, kraje, znane osebnosti in poti, da lahko domačini in obiskovalci Pordenone odkrijejo brez težav."]]},
          {"h": "Kaj boš našel", "b": [["ul", ["Dogodki: koledar dogajanja v mestu.", "Kraji na zemljevidu: kje so muzeji, gledališča, zgodovinski lokali in znamenitosti.", "Osebnosti: ljudje, ki so Pordenone naredili edinstven.", "Poti: sprehodi za odkrivanje mesta."]]]},
          {"h": "Viri in neodvisnost", "b": [["p", "Projekt je neodvisen in ni uradno spletno mesto kakšne ustanove. Vsako objavljeno vsebino je mogoče povezati z uredniškim virom; nepreverjene informacije so kot take označene."]]},
          {"h": "Slike in licenca", "b": [["p", "Fotografije so objavljene le s preverjeno licenco ali dovoljenjem. Če ni drugače navedeno, so vsebine spletnega mesta objavljene z licenco CC-BY 4.0; podrobnosti so v pravnih obvestilih."]]},
          {"h": "Stik", "b": [["contact"]]}]}}
def edit_const(name, fn):
    global s
    i = s.index("const %s = " % name); j = s.index("\n", i)
    o = json.loads(s[i + len(name) + 9:j].rstrip().rstrip(";")) if name == "__AB_TXT" else None
    fn(o)
    s = s[:i] + "const %s = %s;" % (name, json.dumps(o, ensure_ascii=True)) + s[j:]
edit_const("__AB_TXT", lambda o: o.update(TX))
def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)
rep('const __AB_SLUG = { it: "about", en: "about" };', 'const __AB_SLUG = { it: "about", en: "about", de: "about", sl: "about" };')
rep('__acPageHtml(loc, css, __AB_TXT, __AB_SLUG)', '__acPageHtml(loc, css, ui === "de" || ui === "sl" ? { en: __AB_TXT[ui] } : __AB_TXT, __AB_SLUG)')
rep('''  if (h === __CANON && (u.pathname === "/de/about" || u.pathname === "/sl/about")) {
    return new Response(null, { status: 302, headers: { location: "https://" + __CANON + "/en/about", "cache-control": "no-store" } });
  }
''', "")
rep('(p.en === "about" ? ["it", "en"] : ["it", "en", "de", "sl"]); // /de|sl/about reindirizzano a /en/about', '["it", "en", "de", "sl"];')
rep('const langs = en === "about" ? ["it", "en"] : __SF_LANGS;', "const langs = __SF_LANGS;")
rep('''    .replace(/href="\\/(?:de|sl)\\/about"/g, 'href="/en/about"')\n''', "")
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8"); print("ok build", int(m.group(1)) + 1)
