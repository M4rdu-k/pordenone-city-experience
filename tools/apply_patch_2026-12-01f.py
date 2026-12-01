#!/usr/bin/env python3
"""Dichiarazione di accessibilità: pagina /it/accessibilita e /en/accessibility, link nel piè di pagina, sitemap."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)

IT = {
 "l": "it-IT", "title": "Dichiarazione di accessibilità",
 "desc": "Dichiarazione di accessibilità di Pordenone City Experience: impegno, obiettivi, misure previste, stato di conformità e come segnalare un problema.",
 "eyebrow": "Accessibilità", "h1": "Dichiarazione di accessibilità",
 "lead": "Pordenone City Experience · Ultimo aggiornamento: 1 dicembre 2026",
 "upd": "Ultimo aggiornamento: 1 dicembre 2026", "back": "Torna alla home",
 "listenBody": "Ascolta la dichiarazione", "mailL": "Email:", "webL": "Sito web:",
 "sec": [
  {"h": "Il nostro impegno", "b": [
   ["p", "Pordenone City Experience considera l’accessibilità digitale un elemento fondamentale per garantire a tutte le persone la possibilità di conoscere, esplorare e vivere il patrimonio culturale, artistico, storico, naturalistico e turistico della città di Pordenone."],
   ["p", "Il nostro obiettivo è rendere il sito web https://pordenonecityexperience.com fruibile dal maggior numero possibile di persone, indipendentemente dalle capacità individuali, dall’età, dalle condizioni fisiche o dagli strumenti tecnologici utilizzati."],
   ["p", "Crediamo che la cultura, il turismo e la conoscenza del territorio debbano essere accessibili a tutti."]]},
  {"h": "Obiettivi di accessibilità", "b": [
   ["p", "Ci impegniamo progressivamente a migliorare l’esperienza di navigazione attraverso i seguenti principi:"],
   ["ul", ["Percepibilità: contenuti testuali, immagini e informazioni presentati in modo comprensibile e riconoscibile.",
           "Utilizzabilità: navigazione semplice, intuitiva e possibilmente accessibile anche tramite tastiera.",
           "Comprensibilità: linguaggio chiaro, organizzazione coerente delle informazioni e struttura facilmente consultabile.",
           "Robustezza: compatibilità con i principali browser, dispositivi mobili e tecnologie assistive."]],
   ["p", "Il nostro riferimento tecnico è rappresentato dalle Web Content Accessibility Guidelines (WCAG), con particolare attenzione al livello AA, e dalle pertinenti disposizioni europee e italiane in materia di accessibilità digitale."]]},
  {"h": "Misure previste", "b": [
   ["p", "Pordenone City Experience intende adottare e migliorare progressivamente le seguenti soluzioni:"],
   ["ol", ["Struttura responsive per smartphone, tablet e computer.",
           "Contrasto cromatico adeguato tra testi e sfondi.",
           "Testi alternativi descrittivi per le immagini informative.",
           "Titoli e sezioni organizzati secondo una gerarchia logica.",
           "Navigazione chiara e coerente.",
           "Contenuti testuali leggibili e comprensibili.",
           "Attenzione all’accessibilità di mappe, itinerari, schede dei luoghi e materiali informativi.",
           "Compatibilità, ove possibile, con screen reader e tecnologie assistive.",
           "Miglioramento progressivo dell’accessibilità dei documenti scaricabili."]]]},
  {"h": "Stato di conformità", "b": [
   ["p", "Il sito è oggetto di un percorso di attenzione e miglioramento dell’accessibilità digitale."],
   ["p", "Alla data di aggiornamento di questa dichiarazione non è stata ancora completata una verifica tecnica indipendente e documentata dell’intero sito."],
   ["p", "Pertanto, non viene dichiarata una conformità certificata agli standard WCAG 2.2 livello AA."],
   ["p", "Eventuali problemi di accessibilità saranno valutati e affrontati progressivamente, secondo le priorità tecniche e le risorse disponibili."]]},
  {"h": "Segnalazioni e assistenza", "b": [
   ["p", "Chiunque riscontri difficoltà nella consultazione del sito, nell’accesso alle informazioni o nell’utilizzo delle sue funzionalità può segnalarlo al gestore di Pordenone City Experience."],
   ["p", "Le segnalazioni potranno riguardare:"],
   ["ul", ["Difficoltà di navigazione.", "Problemi di leggibilità.", "Immagini prive di descrizioni adeguate.", "Documenti non accessibili.", "Problemi di utilizzo da dispositivi mobili.", "Incompatibilità con tecnologie assistive."]],
   ["p", "Ci impegniamo a valutare le segnalazioni e a individuare, ove possibile, soluzioni adeguate."],
   ["p", "Contatto per le segnalazioni di accessibilità:"],
   ["contact"]]},
  {"h": "Il nostro principio", "b": [
   ["p", "Pordenone è una città da scoprire, conoscere e vivere."],
   ["p", "La sua storia, i suoi monumenti, i suoi artisti, i suoi eventi, i suoi itinerari e le sue bellezze naturali appartengono a tutti."],
   ["p", "Per questo motivo, Pordenone City Experience intende promuovere un’esperienza digitale inclusiva, senza barriere e aperta a ogni visitatore."],
   ["motto", "Pordenone City Experience – Discover. Experience. Belong."],
   ["motto", "La cultura non deve avere barriere."]]},
 ]}
EN = {
 "l": "en-GB", "title": "Accessibility statement",
 "desc": "Accessibility statement of Pordenone City Experience: our commitment, goals, planned measures, conformance status and how to report a problem.",
 "eyebrow": "Accessibility", "h1": "Accessibility statement",
 "lead": "Pordenone City Experience · Last updated: 1 December 2026",
 "upd": "Last updated: 1 December 2026", "back": "Back to home",
 "listenBody": "Listen to the statement", "mailL": "Email:", "webL": "Website:",
 "sec": [
  {"h": "Our commitment", "b": [
   ["p", "Pordenone City Experience regards digital accessibility as essential to ensuring that everyone can get to know, explore and enjoy the cultural, artistic, historical, natural and tourist heritage of the city of Pordenone."],
   ["p", "Our aim is to make the website https://pordenonecityexperience.com usable by as many people as possible, regardless of individual abilities, age, physical conditions or the technology they use."],
   ["p", "We believe that culture, tourism and knowledge of the territory should be accessible to everyone."]]},
  {"h": "Accessibility goals", "b": [
   ["p", "We are committed to progressively improving the browsing experience through the following principles:"],
   ["ul", ["Perceivable: text, images and information presented in a clear and recognisable way.",
           "Operable: simple, intuitive navigation, where possible also usable with a keyboard.",
           "Understandable: clear language, consistent organisation of information and a structure that is easy to consult.",
           "Robust: compatibility with the main browsers, mobile devices and assistive technologies."]],
   ["p", "Our technical reference is the Web Content Accessibility Guidelines (WCAG), with particular attention to level AA, together with the relevant European and Italian provisions on digital accessibility."]]},
  {"h": "Planned measures", "b": [
   ["p", "Pordenone City Experience intends to adopt and progressively improve the following solutions:"],
   ["ol", ["A responsive layout for smartphones, tablets and computers.",
           "Adequate colour contrast between text and backgrounds.",
           "Descriptive alternative text for informative images.",
           "Headings and sections organised in a logical hierarchy.",
           "Clear and consistent navigation.",
           "Readable and understandable text content.",
           "Attention to the accessibility of maps, itineraries, place profiles and information materials.",
           "Compatibility, where possible, with screen readers and assistive technologies.",
           "Progressive improvement of the accessibility of downloadable documents."]]]},
  {"h": "Conformance status", "b": [
   ["p", "The website is undergoing a process of attention to, and improvement of, digital accessibility."],
   ["p", "As of the date of this statement, an independent and documented technical evaluation of the whole website has not yet been completed."],
   ["p", "Therefore, no certified conformance with the WCAG 2.2 level AA standards is declared."],
   ["p", "Any accessibility problems will be assessed and addressed progressively, according to technical priorities and available resources."]]},
  {"h": "Feedback and support", "b": [
   ["p", "Anyone who has difficulty using the website, reaching the information or using its features can report it to the manager of Pordenone City Experience."],
   ["p", "Reports may concern:"],
   ["ul", ["Navigation difficulties.", "Readability problems.", "Images without adequate descriptions.", "Inaccessible documents.", "Problems using the site on mobile devices.", "Incompatibility with assistive technologies."]],
   ["p", "We are committed to assessing reports and finding suitable solutions where possible."],
   ["p", "Contact for accessibility reports:"],
   ["contact"]]},
  {"h": "Our principle", "b": [
   ["p", "Pordenone is a city to discover, to know and to live in."],
   ["p", "Its history, monuments, artists, events, itineraries and natural beauty belong to everyone."],
   ["p", "For this reason, Pordenone City Experience aims to promote an inclusive digital experience, without barriers and open to every visitor."],
   ["motto", "Pordenone City Experience – Discover. Experience. Belong."],
   ["motto", "Culture should have no barriers."]]},
 ]}
TXT = {"it": IT, "en": EN}

CODE = r'''// ==== Dichiarazione di accessibilità — MNC Software Development ====
const __AC_SLUG = { it: "accessibilita", en: "accessibility" };
const __AC_MAIL = "mnc3l1t3@gmail.com";
const __AC_TXT = @@TXT@@;
const __AC_STYLE = `
.pv ul,.pv ol{margin:0 0 1rem;padding-left:1.4rem}.pv li{line-height:1.7;margin:.4rem 0;font-size:1.04rem;color:rgba(244,241,234,.9)}.pv li::marker{color:#e3b45f}
.pv .ac-motto{font-family:var(--font-display,Georgia,serif);font-style:italic;font-size:clamp(1.25rem,2.6vw,1.7rem);color:#e3b45f;margin:1.4rem 0 0;line-height:1.35}
.pv a:focus-visible{outline:3px solid #f6d27a;outline-offset:3px}
`;
function __acPageHtml(loc, css) {
  const T = { ...__YC_TXT[loc], ...__AC_TXT[loc] }, url = `__ATL_ORIGIN__/${loc}/${__AC_SLUG[loc]}`, E = __atlEsc;
  const blk = (b) => b[0] === "p" ? `<p>${E(b[1])}</p>`
    : b[0] === "ul" || b[0] === "ol" ? `<${b[0]}>${b[1].map((x) => `<li>${E(x)}</li>`).join("")}</${b[0]}>`
    : b[0] === "contact" ? `<p>${E(T.mailL)} <a href="mailto:${E(__AC_MAIL)}" style="color:#e3b45f">${E(__AC_MAIL)}</a></p><p>${E(T.webL)} <a href="https://pordenonecityexperience.com" style="color:#e3b45f">https://pordenonecityexperience.com</a></p>`
    : `<p class="ac-motto">${E(b[1])}</p>`;
  const sec = T.sec.map((x, i) => `<h2 id="ac-${i + 1}">${E(x.h)}</h2>${x.b.map(blk).join("")}`).join("");
  const alt = ["it", "en"].map((l) => `<link rel="alternate" hreflang="${l}" href="__ATL_ORIGIN__/${l}/${__AC_SLUG[l]}"/>`).join("");
  return `<!DOCTYPE html><html lang="${loc}"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/><title>${E(T.title)} | Pordenone City Experience</title><meta name="description" content="${E(T.desc)}"/><meta name="theme-color" content="#0c1621"/><link rel="icon" type="image/png" sizes="192x192" href="/letterati/logo-icon.png?v=9"/><link rel="apple-touch-icon" href="/letterati/logo-apple.png?v=9"/><link rel="canonical" href="${url}"/>${alt}<meta property="og:title" content="${E(T.title)}"/><meta property="og:description" content="${E(T.desc)}"/><meta property="og:type" content="website"/><meta property="og:url" content="${url}"/><link rel="stylesheet" href="${css}"/><style>${__ATL_STYLE}${__YC_STYLE}${__MM_STYLE}${__PV_STYLE}${__AC_STYLE}${__NAV_FIT_CSS}</style></head><body class="flex min-h-svh flex-col"><a href="#main" class="label fixed left-4 top-4 z-50 -translate-y-24 bg-gold px-4 py-3 text-navy focus:translate-y-0">${T.skip}</a>${__atlHeader(loc, T, __AC_SLUG)}<main id="main" class="flex-1"><div class="atl-hero"><div class="container-page"><div class="inner">${__atlContours()}<p class="atl-eyebrow label">${E(T.eyebrow)}</p><div id="ac-lead"><h1 class="atl-h1" style="max-width:16ch">${E(T.h1)}</h1><p class="atl-lead">${E(T.lead)}</p></div><div style="margin-top:1.4rem">${__atlBtn(T, "ac-body")}</div></div></div></div><section class="mm-sec" aria-labelledby="ac-1"><div class="container-page"><div class="pv" id="ac-body">${sec}<p class="pv-up">${E(T.upd)}</p></div></div></section><section class="atl-sec" style="border-bottom:0"><div class="container-page"><a class="wr-more" href="/${loc}">${E(T.back)} &rarr;</a></div></section></main>${__ATL_FOOTER[loc]}<script>${__LIT_TTS}</script></body></html>`;
}
'''.replace("@@TXT@@", json.dumps(TXT, ensure_ascii=True))

rep("// ==== Pagina Privacy e cookie policy (GDPR) — MNC Software Development ====", CODE + "\n// ==== Pagina Privacy e cookie policy (GDPR) — MNC Software Development ====", "code")
rep('"/en/youtube-channel": ["en", "canale"] };', '"/en/youtube-channel": ["en", "canale"], "/it/accessibilita": ["it", "accessibilita"], "/en/accessibility": ["en", "accessibilita"] };', "routes")
rep('kind === "privacy" ? __PV_SLUG :', 'kind === "privacy" ? __PV_SLUG : kind === "accessibilita" ? __AC_SLUG :', "slugs")
rep('kind === "privacy" ? __pvPageHtml(loc, css) :', 'kind === "privacy" ? __pvPageHtml(loc, css) : kind === "accessibilita" ? __acPageHtml(loc, css) :', "html")
rep('["privacy", "privacy"]];', '["privacy", "privacy"], ["accessibilita", "accessibility"]];', "sitemap")
# link nel piè di pagina (script client: dentro una stringa JS tra doppi apici, \u = escape JS)
rep("p.appendChild(a); f.parentNode.insertBefore(p, f.nextSibling);",
    r"p.appendChild(a); var AL = { it: ['accessibilita', 'Accessibilità'], en: ['accessibility', 'Accessibility'], de: ['accessibility', 'Barrierefreiheit'], sl: ['accessibility', 'Dostopnost'] }; var sp = document.createElement('span'); sp.setAttribute('aria-hidden', 'true'); sp.textContent = ' · '; p.appendChild(sp); var a2 = document.createElement('a'); a2.href = '/' + lg + '/' + AL[lg][0]; a2.textContent = AL[lg][1]; a2.style.cssText = a.style.cssText; p.appendChild(a2); f.parentNode.insertBefore(p, f.nextSibling);",
    "footer link")
rep('const __BUILD_ID = "1796166405";', 'const __BUILD_ID = "1796167406";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
