#!/usr/bin/env python3
"""Informativa GDPR (sintesi) sotto Note legali nel footer + sitemap aggiornata."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
TXT = {
 "it": {"l": "it-IT", "title": "Informativa GDPR", "desc": "Sintesi dell'informativa sul trattamento dei dati personali (Regolamento UE 2016/679) di Pordenone City Experience.", "eyebrow": "Informazioni", "h1": "Informativa GDPR",
  "lead": "Sintesi su come il sito tratta i dati personali, in linea con le sue funzioni.", "upd": "Ultimo aggiornamento: 2 dicembre 2026", "back": "Torna alla home", "listenBody": "Ascolta l'informativa GDPR", "mailL": "E-mail:", "webL": "Sito web:",
  "sec": [
   {"h": "Titolare e contatto", "b": [["p", "Il titolare del trattamento è MNC Software Development, che realizza e gestisce il progetto indipendente Pordenone City Experience. Il sito non è un sito istituzionale del Comune di Pordenone."], ["contact"]]},
   {"h": "Quali dati e perché", "b": [["p", "Il sito non ha account, moduli di iscrizione né commenti e non raccoglie nome, e-mail o altri dati che ti identificano. I server di Cloudflare, che ospitano le pagine, registrano per breve tempo dati tecnici di connessione (indirizzo IP, browser, pagina richiesta, data e ora) per erogare il servizio e garantirne la sicurezza. Base giuridica: legittimo interesse (art. 6, par. 1, lett. f GDPR). Nessuna profilazione né decisione automatizzata."]]},
   {"h": "Cookie e statistiche", "b": [["p", "Usiamo solo un cookie tecnico (NEXT_LOCALE) che ricorda la lingua scelta e le statistiche aggregate di Cloudflare Web Analytics, senza cookie e senza identificare le persone. Per questo non è mostrato alcun banner di consenso. Non usiamo cookie di profilazione, di marketing o pubblicitari."]]},
   {"h": "Funzioni del sito e servizi di terze parti", "b": [["ul", ["Mappa: i riquadri sono caricati da OpenFreeMap; aprendo la mappa il tuo indirizzo IP è visibile a quel servizio.", "Posizione: se la consenti nel browser per trovare i luoghi vicini, è usata solo sul tuo dispositivo e non è inviata né conservata da noi.", "Video: i video sono caricati da YouTube in modalità a privacy avanzata solo dopo che premi play.", "Lettura vocale: usa le voci di sintesi del tuo dispositivo; i testi non sono inviati a noi.", "Link esterni: valgono le informative dei siti che apri."]]]},
   {"h": "Informazioni su luoghi, attività e persone", "b": [["p", "I contenuti su attività, associazioni, luoghi e personalità del territorio provengono da fonti pubbliche e da OpenStreetMap (licenza ODbL). Se vuoi chiedere una rettifica o la rimozione di un'informazione che ti riguarda, scrivi all'indirizzo qui sopra."]]},
   {"h": "I tuoi diritti", "b": [["p", "Puoi chiedere accesso, rettifica, cancellazione, limitazione, opposizione e portabilità (artt. 15–22 GDPR) e proporre reclamo al Garante per la protezione dei dati personali (www.garanteprivacy.it). Poiché non conserviamo dati che ti identificano direttamente, in molti casi non possiamo collegare una richiesta a un visitatore."]]},
   {"h": "Informativa completa", "b": [["priv", "Leggi l'informativa completa su privacy e cookie"]]}]},
 "en": {"l": "en-GB", "title": "GDPR notice", "desc": "Summary of the personal data notice (EU Regulation 2016/679) of Pordenone City Experience.", "eyebrow": "Information", "h1": "GDPR notice",
  "lead": "A summary of how the site handles personal data, in line with its features.", "upd": "Last updated: 2 December 2026", "back": "Back to home", "listenBody": "Listen to the GDPR notice", "mailL": "E-mail:", "webL": "Website:",
  "sec": [
   {"h": "Controller and contact", "b": [["p", "The data controller is MNC Software Development, which builds and runs the independent project Pordenone City Experience. The site is not an official site of the Municipality of Pordenone."], ["contact"]]},
   {"h": "What data and why", "b": [["p", "The site has no accounts, sign-up forms or comments and does not collect your name, e-mail or other data that identifies you. Cloudflare's servers, which host the pages, briefly log technical connection data (IP address, browser, requested page, date and time) to deliver the service and keep it secure. Legal basis: legitimate interest (Art. 6(1)(f) GDPR). No profiling or automated decision-making."]]},
   {"h": "Cookies and statistics", "b": [["p", "We use only one technical cookie (NEXT_LOCALE), which remembers your chosen language, and Cloudflare Web Analytics aggregate statistics, without cookies and without identifying people. For this reason no consent banner is shown. We do not use profiling, marketing or advertising cookies."]]},
   {"h": "Site features and third-party services", "b": [["ul", ["Map: tiles are loaded from OpenFreeMap; when you open the map, your IP address is visible to that service.", "Location: if you allow it in your browser to find nearby places, it is used only on your device and is neither sent to nor stored by us.", "Video: videos are loaded from YouTube in privacy-enhanced mode only after you press play.", "Read aloud: it uses your device's speech voices; the texts are not sent to us.", "External links: the privacy notices of the sites you open apply."]]]},
   {"h": "Information about places, businesses and people", "b": [["p", "Content on businesses, associations, places and personalities of the area comes from public sources and from OpenStreetMap (ODbL licence). To request a correction or the removal of information about you, write to the address above."]]},
   {"h": "Your rights", "b": [["p", "You may request access, rectification, erasure, restriction, objection and portability (Arts. 15–22 GDPR) and lodge a complaint with the Italian data protection authority, the Garante (www.garanteprivacy.it). Since we do not keep data that directly identifies you, in many cases we cannot link a request to a visitor."]]},
   {"h": "Full notice", "b": [["priv", "Read the full privacy and cookie notice"]]}]},
}
rep('    : b[0] === "contact" ?', '    : b[0] === "priv" ? `<p><a href="/${loc}/privacy" style="color:#e3b45f">${E(b[1])}</a></p>`\n    : b[0] === "contact" ?', "blocco priv")
rep("// ==== Pagina Privacy e cookie policy (GDPR)", "const __GD_SLUG = { it: \"informativa-gdpr\", en: \"gdpr-notice\" };\nconst __GD_TXT = %s;\n// ==== Pagina Privacy e cookie policy (GDPR)" % json.dumps(TXT, ensure_ascii=True), "dati")
rep('"/it/note-legali": ["it", "legali"], "/en/legal-notes": ["en", "legali"]', '"/it/note-legali": ["it", "legali"], "/en/legal-notes": ["en", "legali"], "/it/informativa-gdpr": ["it", "gdpr"], "/en/gdpr-notice": ["en", "gdpr"]', "rotte")
rep('kind === "legali" ? __LG_SLUG :', 'kind === "legali" ? __LG_SLUG : kind === "gdpr" ? __GD_SLUG :', "slug")
rep('kind === "legali" ? __acPageHtml(loc, css, __LG_TXT, __LG_SLUG) :', 'kind === "legali" ? __acPageHtml(loc, css, __LG_TXT, __LG_SLUG) : kind === "gdpr" ? __acPageHtml(loc, css, __GD_TXT, __GD_SLUG) :', "builder")
rep('["note-legali", "legal-notes"]];', '["note-legali", "legal-notes"], ["informativa-gdpr", "gdpr-notice"]];', "sitemap")
rep('const __SM_LASTMOD = "2026-11-30";', 'const __SM_LASTMOD = "2026-12-02";', "lastmod")
# footer atlante
rep('const __LNL = {', 'const __GDL = { it: ["informativa-gdpr", "Informativa GDPR"], en: ["gdpr-notice", "GDPR notice"], de: ["gdpr-notice", "DSGVO-Hinweis"], sl: ["gdpr-notice", "Obvestilo GDPR"] };\n  const __LNL = {', "gdl")
rep('${(__LNL[ui] || __LNL.en)[1]}</a></p>`)', '${(__LNL[ui] || __LNL.en)[1]}</a><br><a href="/${ui}/${(__GDL[ui] || __GDL.en)[0]}" style="text-decoration:underline;text-underline-offset:3px;font-size:.85em">${(__GDL[ui] || __GDL.en)[1]}</a></p>`)', "footer atlante")
# footer pagine Next
rep("p2.appendChild(a3); f.parentNode.insertBefore(p, f.nextSibling); f.parentNode.insertBefore(p2, p.nextSibling);",
    "p2.appendChild(a3); var GD = { it: ['informativa-gdpr', 'Informativa GDPR'], en: ['gdpr-notice', 'GDPR notice'], de: ['gdpr-notice', 'DSGVO-Hinweis'], sl: ['gdpr-notice', 'Obvestilo GDPR'] }; var p3 = document.createElement('p'); p3.className = p.className; p3.style.cssText = p.style.cssText; var a4 = document.createElement('a'); a4.href = '/' + lg + '/' + GD[lg][0]; a4.textContent = GD[lg][1]; a4.style.cssText = a.style.cssText + ';font-size:.85em'; p3.appendChild(a4); f.parentNode.insertBefore(p, f.nextSibling); f.parentNode.insertBefore(p2, p.nextSibling); f.parentNode.insertBefore(p3, p2.nextSibling);", "footer next")
rep('const __BUILD_ID = "1796243054"', 'const __BUILD_ID = "1796244055"', "build")
SRC.write_text(s, encoding="utf8"); print("ok")
