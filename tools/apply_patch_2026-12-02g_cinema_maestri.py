#!/usr/bin/env python3
"""Pagina Cinema e foto: sezione "I maestri storici legati a Pordenone" (Damiani, Pasolini, Spinotti) con foto."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
keys = ["cinema-damiani", "cinema-pasolini", "cinema-spinotti"]
add = "".join('"%s": "%s", ' % (k, base64.b64encode((ROOT / f"assets/site/{k}.webp").read_bytes()).decode()) for k in keys)
rep('const __LIT_IMG = {', 'const __LIT_IMG = {' + add, "img")
P = [
 dict(img="cinema-damiani", n="Damiano Damiani", tag=dict(it="Pasiano di Pordenone · Regia e sceneggiatura", en="Pasiano di Pordenone · Director and screenwriter"),
  d=dict(it="Nato a Pasiano di Pordenone, è stato uno dei registi e sceneggiatori più importanti del cinema civile italiano. Ha firmato capolavori come Il giorno della civetta (tratto dal romanzo di Sciascia) e ha diretto la prima storica stagione dello sceneggiato La piovra.",
         en="Born in Pasiano di Pordenone, he was one of the most important directors and screenwriters of Italian civic cinema. His masterpieces include Il giorno della civetta (The Day of the Owl, from Sciascia's novel), and he directed the first historic season of the TV drama La piovra (The Octopus).")),
 dict(img="cinema-pasolini", n="Pier Paolo Pasolini", tag=dict(it="Casarsa della Delizia · Letteratura e cinema", en="Casarsa della Delizia · Literature and cinema"),
  d=dict(it="Sebbene nato a Bologna, ha trascorso a Casarsa della Delizia (in provincia di Pordenone) gli anni fondamentali della sua formazione, dedicando alla terra friulana le prime opere letterarie e tornando a girare nel territorio film come Il Vangelo secondo Matteo e Porcile.",
         en="Although born in Bologna, he spent the formative years of his life in Casarsa della Delizia (province of Pordenone), dedicating his first literary works to the Friulian land and returning to shoot films in the area such as The Gospel According to St. Matthew and Pigsty.")),
 dict(img="cinema-spinotti", n="Dante Spinotti", tag=dict(it="Tolmezzo · Direzione della fotografia", en="Tolmezzo · Cinematographer"),
  d=dict(it="Nato a Tolmezzo (Udine) ma formatosi e cresciuto artisticamente nel pordenonese, è uno dei direttori della fotografia più premiati al mondo. Ha lavorato a Hollywood con registi come Michael Mann (Heat - La sfida, L'ultimo dei Mohicani) e Curtis Hanson (L.A. Confidential), ricevendo due candidature all'Oscar.",
         en="Born in Tolmezzo (Udine) but trained and grown as an artist in the Pordenone area, he is one of the most awarded cinematographers in the world. He has worked in Hollywood with directors such as Michael Mann (Heat, The Last of the Mohicans) and Curtis Hanson (L.A. Confidential), receiving two Oscar nominations.")),
]
rep('const __CF_TXT = {\n', 'const __CF_MAESTRI = %s;\nconst __CF_TXT = {\n' % json.dumps(P, ensure_ascii=False, indent=1), "dati")
rep('it: { title: "Cinema e fotografia a Pordenone",', 'it: { maesT: "I maestri storici legati a Pordenone", maesSub: "Registi e direttori della fotografia nati o formati tra Pordenone e il Friuli.", title: "Cinema e fotografia a Pordenone",', "it")
rep('en: { title: "Cinema and photography in Pordenone",', 'en: { maesT: "The historic masters linked to Pordenone", maesSub: "Directors and cinematographers born or trained between Pordenone and Friuli.", title: "Cinema and photography in Pordenone",', "en")
rep('    : sec("sale", T.saleT, T.saleSub,', '    : sec("maestri", T.maesT, T.maesSub, `<ul class="sc-p">${__CF_MAESTRI.map(pcard).join("")}</ul>`) + sec("sale", T.saleT, T.saleSub,', "sezione")
rep('const __BUILD_ID = "1796236047"', 'const __BUILD_ID = "1796237048"', "build")
SRC.write_text(s, encoding="utf8"); print("ok")
