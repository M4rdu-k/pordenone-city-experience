#!/usr/bin/env python3
"""Pagina Cinema e foto: maestri della fotografia e autori contemporanei."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
keys = ["foto-iacolutti", "foto-demarco"]
rep('const __LIT_IMG = {', 'const __LIT_IMG = {' + "".join('"%s": "%s", ' % (k, base64.b64encode((ROOT / f"assets/site/{k}.webp").read_bytes()).decode()) for k in keys), "img")
def P(n, ti, te, di, de, img=None):
    o = dict(n=n, tag=dict(it=ti, en=te), d=dict(it=di, en=de))
    if img: o["img"] = img
    return o
MAE = [
 P("Italo Zannier", "Spilimbergo · Storia della fotografia", "Spilimbergo · History of photography",
   "Nato a Spilimbergo (in provincia di Pordenone), è considerato il padre della storiografia fotografica italiana. Primo titolare in Italia di una cattedra universitaria di Storia della fotografia, è stato anche un raffinato fotografo neorealista, curatore e collezionista.",
   "Born in Spilimbergo (province of Pordenone), he is considered the father of Italian photographic historiography. The first holder in Italy of a university chair in the History of Photography, he was also a refined neorealist photographer, curator and collector."),
 P("Guido Cecere", "Pordenone · Fotografia e design", "Pordenone · Photography and design",
   "Fotografo, visual designer e docente pordenonese di fama internazionale. È celebre per la sua ricerca visiva che unisce fotografia, grafica e design, e per i suoi iconici progetti editoriali e calendari d'autore.",
   "Internationally renowned photographer, visual designer and teacher from Pordenone. He is famous for a visual research that unites photography, graphic art and design, and for his iconic editorial projects and author calendars."),
 P("Gianni Pignat", "Pordenone · Fotografia di viaggio", "Pordenone · Travel photography",
   "Fotografo e architetto pordenonese, noto per i suoi reportage di viaggio e le indagini antropologiche. Ha documentato popolazioni indigene e realtà remote tra Sudamerica, Asia e Africa, pubblicando numerosi libri fotografici.",
   "Photographer and architect from Pordenone, known for his travel reportage and anthropological investigations. He has documented indigenous peoples and remote realities across South America, Asia and Africa, publishing numerous photography books."),
 P("Elio Ciol", "Casarsa della Delizia · Paesaggio in bianco e nero", "Casarsa della Delizia · Black-and-white landscape",
   "Nato a Casarsa della Delizia (in provincia di Pordenone), è uno dei più grandi maestri italiani della fotografia di paesaggio in bianco e nero. Celebri i suoi scatti sul Friuli e sull'Umbria, presenti nelle collezioni dei maggiori musei internazionali come il Metropolitan Museum di New York e il Victoria and Albert Museum di Londra.",
   "Born in Casarsa della Delizia (province of Pordenone), he is one of the greatest Italian masters of black-and-white landscape photography. His celebrated images of Friuli and Umbria are in the collections of major international museums such as the Metropolitan Museum of Art in New York and the Victoria and Albert Museum in London."),
]
CON = [
 P("Giulia Iacolutti", "Pordenone · Fotografia documentaria", "Pordenone · Documentary photography",
   "Fotografa e artista visiva nata a Pordenone, si occupa di progetti documentari a lungo termine su temi socio-politici e identitari tra l'Italia e l'America Latina. Ha pubblicato su testate come National Geographic, Al Jazeera e L'Espresso, esponendo in tutto il mondo.",
   "Photographer and visual artist born in Pordenone, she works on long-term documentary projects on socio-political and identity themes between Italy and Latin America. She has been published in outlets such as National Geographic, Al Jazeera and L'Espresso, and has exhibited worldwide.", "foto-iacolutti"),
 P("Danilo De Marco", "Friuli · Ritratto e reportage", "Friuli · Portrait and reportage",
   "Fotografo friulano molto attivo anche sulla scena culturale pordenonese, celebre per i suoi intensi ritratti in bianco e nero realizzati in oltre trent'anni di reportage intorno al mondo.",
   "Friulian photographer, also very active on the Pordenone cultural scene, famous for his intense black-and-white portraits made over more than thirty years of reportage around the world.", "foto-demarco"),
]
rep('const __CF_TXT = {\n', 'const __CF_FOTOM = %s;\nconst __CF_FOTOC = %s;\nconst __CF_TXT = {\n' % (json.dumps(MAE, ensure_ascii=False), json.dumps(CON, ensure_ascii=False)), "dati")
rep('it: { maesT:', 'it: { fmT: "I maestri storici e affermati di Pordenone e provincia", fmSub: "Storici, autori e maestri della fotografia nati o attivi nel territorio.", fcT: "Autori contemporanei e fotogiornalismo", fcSub: "Voci di oggi tra documentario, ritratto e reportage.", maesT:', "it")
rep('en: { maesT:', 'en: { fmT: "Historic and established masters of Pordenone and its province", fmSub: "Historians, authors and masters of photography born or active in the area.", fcT: "Contemporary authors and photojournalism", fcSub: "Today\'s voices in documentary, portrait and reportage.", maesT:', "en")
rep('+ sec("fotografia", T.phT, T.phSub, cards(__CF_PHOTO))', '+ sec("fotografia", T.phT, T.phSub, cards(__CF_PHOTO)) + sec("maestri-foto", T.fmT, T.fmSub, `<ul class="sc-p">${__CF_FOTOM.map(pcard).join("")}</ul>`) + sec("autori-foto", T.fcT, T.fcSub, `<ul class="sc-p">${__CF_FOTOC.map(pcard).join("")}</ul>`)', "sezioni")
rep('const __BUILD_ID = "1796237048"', 'const __BUILD_ID = "1796238049"', "build")
SRC.write_text(s, encoding="utf8"); print("ok")
