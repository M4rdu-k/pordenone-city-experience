#!/usr/bin/env python3
"""Pagina «Il progetto» (/it/about, /en/about; de/sl via /en): sostituisce il segnaposto «In costruzione». Idempotente."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
if "const __AB_TXT" in s:
    print("gia' applicato"); raise SystemExit
TX = {
 "it": {"l": "it-IT", "title": "Il progetto", "desc": "Perché nasce Pordenone City Experience: il portale di uno sviluppatore di Pordenone appassionato di cultura, musica e fotografia per dare visibilità a luoghi ed eventi della sua città.",
        "eyebrow": "Informazioni", "h1": "Il progetto", "lead": "Un portale nato dall’amore per la propria città.",
        "upd": "Ultimo aggiornamento: 17 dicembre 2026", "back": "Torna alla home", "listenBody": "Ascolta la presentazione del progetto", "mailL": "E-mail:", "webL": "Sito web:",
        "sec": [
          {"h": "Perché nasce", "b": [["p", "Pordenone City Experience nasce dalla voglia di uno sviluppatore, appassionato di cultura, musica e fotografia e residente a Pordenone, di portare visibilità ai luoghi e agli eventi della sua amata città."],
                                     ["p", "Il portale riunisce in un unico posto eventi, luoghi, personaggi e itinerari, perché chi vive Pordenone e chi la visita possa scoprirla con facilità."]]},
          {"h": "Cosa trovi", "b": [["ul", ["Eventi: il calendario di ciò che accade in città.", "Luoghi in mappa: dove si trovano musei, teatri, locali storici e punti di interesse.", "Personaggi: le persone che hanno reso unica Pordenone.", "Itinerari: percorsi per scoprire la città a piedi."]]]},
          {"h": "Fonti e indipendenza", "b": [["p", "Il progetto è indipendente e non è un sito istituzionale. Ogni contenuto pubblicato è riconducibile a una fonte editoriale; le informazioni non verificate sono indicate come tali."]]},
          {"h": "Immagini e licenza", "b": [["p", "Le fotografie sono pubblicate solo con licenza o autorizzazione verificata. Salvo diversa indicazione, i contenuti del sito sono rilasciati con licenza CC-BY 4.0: i dettagli sono nelle note legali."]]},
          {"h": "Contatti", "b": [["contact"]]}]},
 "en": {"l": "en-GB", "title": "About the project", "desc": "Why Pordenone City Experience exists: a portal by a Pordenone-based developer who loves culture, music and photography, to give visibility to the places and events of his city.",
        "eyebrow": "Information", "h1": "About the project", "lead": "A portal born from love for one’s own city.",
        "upd": "Last updated: 17 December 2026", "back": "Back to home", "listenBody": "Listen to the project introduction", "mailL": "Email:", "webL": "Website:",
        "sec": [
          {"h": "Why it exists", "b": [["p", "Pordenone City Experience was born from the wish of a developer who lives in Pordenone and is passionate about culture, music and photography to bring visibility to the places and events of his beloved city."],
                                      ["p", "The portal gathers events, places, notable people and itineraries in one place, so that residents and visitors can discover Pordenone with ease."]]},
          {"h": "What you will find", "b": [["ul", ["Events: the calendar of what is happening in the city.", "Places on the map: where to find museums, theatres, historic venues and points of interest.", "People: the people who made Pordenone unique.", "Itineraries: walking routes to discover the city."]]]},
          {"h": "Sources and independence", "b": [["p", "The project is independent and is not an institutional website. Every published item can be traced to an editorial source; unverified information is labelled as such."]]},
          {"h": "Images and licence", "b": [["p", "Photographs are published only with a verified licence or permission. Unless otherwise stated, the site’s content is released under a CC-BY 4.0 licence: details are in the legal notes."]]},
          {"h": "Contact", "b": [["contact"]]}]}}
defs = 'const __AB_SLUG = { it: "about", en: "about" };\nconst __AB_TXT = %s;\n' % json.dumps(TX, ensure_ascii=True)
def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)
rep("const __LG_SLUG = ", defs + "const __LG_SLUG = ")
rep('"/en/terms-and-conditions": ["en", "terms"] };', '"/en/terms-and-conditions": ["en", "terms"], "/it/about": ["it", "about"], "/en/about": ["en", "about"] };')
rep('kind === "terms" ? __TC_SLUG :', 'kind === "terms" ? __TC_SLUG : kind === "about" ? __AB_SLUG :')
rep('kind === "terms" ? __acPageHtml(loc, css, __TC_TXT, __TC_SLUG) :', 'kind === "terms" ? __acPageHtml(loc, css, __TC_TXT, __TC_SLUG) : kind === "about" ? __acPageHtml(loc, css, __AB_TXT, __AB_SLUG) :')
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8"); print("ok build", int(m.group(1)) + 1)
