#!/usr/bin/env python3
"""Pagina Note legali (it/en/de/sl) + link in footer sotto Accessibilità."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    if s.count(old) != n: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}/{n}): {label}")
    s = s.replace(old, new)
IT_P1 = "Pordenone City Experience nasce come aggregatore di eventi culturali per cittadini e visitatori e come omaggio a tutte le persone che hanno reso unica Pordenone: artisti, dotti, docenti, sportivi, musicisti, imprenditori, artigiani, commercianti e comuni cittadini."
IT_P2 = "In applicazione del principio open by default ai sensi dell’articolo 52 del decreto legislativo 7 marzo 2005, n. 82 (CAD) e salvo dove diversamente specificato (compresi i contenuti incorporati di terzi), i dati, i documenti e le informazioni pubblicati sul sito sono rilasciati con licenza CC-BY 4.0. Gli utenti sono quindi liberi di condividere (riprodurre, distribuire, comunicare al pubblico, esporre in pubblico), rappresentare, eseguire e recitare questo materiale con qualsiasi mezzo e formato e modificare (trasformare il materiale e utilizzarlo per opere derivate) per qualsiasi fine, anche commerciale con il solo onere di attribuzione, senza apporre restrizioni aggiuntive."
EN_P1 = "Pordenone City Experience was created as an aggregator of cultural events for residents and visitors, and as a tribute to everyone who has made Pordenone unique: artists, scholars, teachers, athletes, musicians, entrepreneurs, craftspeople, shopkeepers and ordinary citizens."
EN_P2 = "In application of the open-by-default principle under Article 52 of Italian Legislative Decree No. 82 of 7 March 2005 (CAD), and unless otherwise specified (including embedded third-party content), the data, documents and information published on this site are released under the CC-BY 4.0 licence. Users are therefore free to share (reproduce, distribute, communicate to the public, display in public), represent, perform and recite this material by any means and in any format, and to modify it (transform the material and use it for derivative works) for any purpose, including commercial, with the sole obligation of attribution and without adding further restrictions."
TXT = {
 "it": {"l": "it-IT", "title": "Note legali", "desc": "Note legali di Pordenone City Experience: finalità del sito e licenza dei contenuti (CC-BY 4.0).", "eyebrow": "Informazioni", "h1": "Note legali",
        "lead": "Finalità del sito e condizioni di riutilizzo dei contenuti.", "upd": "Ultimo aggiornamento: 1 dicembre 2026", "back": "Torna alla home",
        "listenBody": "Ascolta le note legali", "mailL": "E-mail:", "webL": "Sito web:",
        "sec": [{"h": "Il progetto", "b": [["p", IT_P1]]}, {"h": "Licenza dei contenuti", "b": [["p", IT_P2]]}]},
 "en": {"l": "en-GB", "title": "Legal notes", "desc": "Legal notes of Pordenone City Experience: purpose of the site and content licence (CC-BY 4.0).", "eyebrow": "Information", "h1": "Legal notes",
        "lead": "Purpose of the site and conditions for reusing its content.", "upd": "Last updated: 1 December 2026", "back": "Back to home",
        "listenBody": "Listen to the legal notes", "mailL": "E-mail:", "webL": "Website:",
        "sec": [{"h": "The project", "b": [["p", EN_P1]]}, {"h": "Content licence", "b": [["p", EN_P2]]}]},
}
# 1. pagina: parametrizza il generatore dell'accessibilità
rep("function __acPageHtml(loc, css) {\n  const T = { ...__YC_TXT[loc], ...__AC_TXT[loc] }, url = `__ATL_ORIGIN__/${loc}/${__AC_SLUG[loc]}`, E = __atlEsc;",
    "function __acPageHtml(loc, css, TX = __AC_TXT, SL = __AC_SLUG) {\n  const T = { ...__YC_TXT[loc], ...TX[loc] }, url = `__ATL_ORIGIN__/${loc}/${SL[loc]}`, E = __atlEsc;", "firma")
rep('href="__ATL_ORIGIN__/${l}/${__AC_SLUG[l]}"/>`).join("");', 'href="__ATL_ORIGIN__/${l}/${SL[l]}"/>`).join("");', "alt")
rep("${__atlHeader(loc, T, __AC_SLUG)}<main id=\"main\" class=\"flex-1\"><div class=\"atl-hero\"><div class=\"container-page\"><div class=\"inner\">${__atlContours()}<p class=\"atl-eyebrow label\">${E(T.eyebrow)}</p><div id=\"ac-lead\">",
    "${__atlHeader(loc, T, SL)}<main id=\"main\" class=\"flex-1\"><div class=\"atl-hero\"><div class=\"container-page\"><div class=\"inner\">${__atlContours()}<p class=\"atl-eyebrow label\">${E(T.eyebrow)}</p><div id=\"ac-lead\">", "header")
rep("// ==== Pagina Privacy e cookie policy (GDPR)", "const __LG_SLUG = { it: \"note-legali\", en: \"legal-notes\" };\nconst __LG_TXT = %s;\n// ==== Pagina Privacy e cookie policy (GDPR)" % json.dumps(TXT, ensure_ascii=True), "dati")
# 2. rotte
rep('"/it/accessibilita": ["it", "accessibilita"], "/en/accessibility": ["en", "accessibilita"] };', '"/it/accessibilita": ["it", "accessibilita"], "/en/accessibility": ["en", "accessibilita"], "/it/note-legali": ["it", "legali"], "/en/legal-notes": ["en", "legali"] };', "rotte")
rep('kind === "accessibilita" ? __AC_SLUG : kind === "luoghi"', 'kind === "accessibilita" ? __AC_SLUG : kind === "legali" ? __LG_SLUG : kind === "luoghi"', "slug")
rep('kind === "accessibilita" ? __acPageHtml(loc, css) : kind === "origini"', 'kind === "accessibilita" ? __acPageHtml(loc, css) : kind === "legali" ? __acPageHtml(loc, css, __LG_TXT, __LG_SLUG) : kind === "origini"', "builder")
rep('["accessibilita", "accessibility"]];', '["accessibilita", "accessibility"], ["note-legali", "legal-notes"]];', "sitemap")
# 3. footer pagine atlante: privacy · accessibilità + riga con Note legali
rep('const __PVL = { it: "Privacy e cookie", en: "Privacy and cookies", de: "Datenschutz und Cookies", sl: "Zasebnost in piškotki" };',
    'const __PVL = { it: "Privacy e cookie", en: "Privacy and cookies", de: "Datenschutz und Cookies", sl: "Zasebnost in piškotki" };\n  const __ACL = { it: ["accessibilita", "Accessibilità"], en: ["accessibility", "Accessibility"], de: ["accessibility", "Barrierefreiheit"], sl: ["accessibility", "Dostopnost"] };\n  const __LNL = { it: ["note-legali", "Note legali"], en: ["legal-notes", "Legal notes"], de: ["legal-notes", "Rechtliche Hinweise"], sl: ["legal-notes", "Pravna obvestila"] };', "etichette")
rep('${__PVL[ui] || __PVL.en}</a></p>`)', '${__PVL[ui] || __PVL.en}</a> · <a href="/${ui}/${(__ACL[ui] || __ACL.en)[0]}" style="text-decoration:underline;text-underline-offset:3px">${(__ACL[ui] || __ACL.en)[1]}</a><br><a href="/${ui}/${(__LNL[ui] || __LNL.en)[0]}" style="text-decoration:underline;text-underline-offset:3px">${(__LNL[ui] || __LNL.en)[1]}</a></p>`)', "footer atlante")
# 4. footer pagine Next (script dopo idratazione)
rep("p.appendChild(a2); f.parentNode.insertBefore(p, f.nextSibling);",
    "p.appendChild(a2); var LN = { it: ['note-legali', 'Note legali'], en: ['legal-notes', 'Legal notes'], de: ['legal-notes', 'Rechtliche Hinweise'], sl: ['legal-notes', 'Pravna obvestila'] }; var p2 = document.createElement('p'); p2.className = p.className; p2.style.cssText = p.style.cssText; var a3 = document.createElement('a'); a3.href = '/' + lg + '/' + LN[lg][0]; a3.textContent = LN[lg][1]; a3.style.cssText = a.style.cssText; p2.appendChild(a3); f.parentNode.insertBefore(p, f.nextSibling); f.parentNode.insertBefore(p2, p.nextSibling);", "footer next")
rep('const __BUILD_ID = "1796231042";', 'const __BUILD_ID = "1796232043";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
