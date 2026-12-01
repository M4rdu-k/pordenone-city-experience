#!/usr/bin/env python3
"""Personaggi: nuovo gruppo "Sport" con Ottavio Bottecchia (traguardi e velodromo intitolato)."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)

b = base64.b64encode((ROOT / "assets/site/ottavio-bottecchia.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"ottavio-bottecchia": "%s", ' % b, "img")

alt = {"it": "Fotografia d'epoca in bianco e nero: un ciclista in maglia Automoto, in piedi accanto alla sua bicicletta da corsa in un cortile",
       "en": "Black-and-white period photograph: a cyclist in an Automoto jersey standing beside his racing bicycle in a courtyard",
       "de": "Historische Schwarz-Weiß-Fotografie: ein Radfahrer im Automoto-Trikot steht neben seinem Rennrad in einem Hof",
       "sl": "Zgodovinska črno-bela fotografija: kolesar v dresu Automoto stoji ob svojem dirkalnem kolesu na dvorišču"}
bio = {
 "it": "Nato a San Martino di Colle Umberto nel 1894, il «Muratore del Friuli» corse da dilettante con l'Unione Sportiva Pordenonese (1920–21) e nel 1922 passò professionista. Nel 1923 fu quinto al Giro d'Italia e secondo al Tour de France; nel 1924 fu il primo italiano a vincere il Tour, con quattro tappe e la maglia gialla indossata dalla prima all'ultima tappa; nel 1925 vinse il secondo Tour consecutivo, ancora con quattro tappe. Morì a Gemona del Friuli il 15 giugno 1927, dopo essere stato trovato ferito a Peonis: le circostanze non sono mai state chiarite del tutto. A Pordenone portano il suo nome lo stadio e il velodromo, costruito nel 1925 da imprenditori locali e poi donato al Comune, sede della Pordenone Sei Giorni.",
 "en": "Born in San Martino di Colle Umberto in 1894, the \"Mason of Friuli\" raced as an amateur for the Unione Sportiva Pordenonese (1920–21) and turned professional in 1922. In 1923 he was fifth in the Giro d'Italia and second in the Tour de France; in 1924 he became the first Italian to win the Tour, with four stage wins and the yellow jersey worn from the first stage to the last; in 1925 he won a second consecutive Tour, again with four stages. He died in Gemona del Friuli on 15 June 1927 after being found injured at Peonis; the circumstances have never been fully clarified. In Pordenone the stadium and the velodrome bear his name; the velodrome was built in 1925 by local businessmen, later donated to the Comune, and hosts the Pordenone Six Days.",
 "de": "1894 in San Martino di Colle Umberto geboren, fuhr der „Maurer aus Friaul“ als Amateur für die Unione Sportiva Pordenonese (1920–21) und wurde 1922 Profi. 1923 wurde er Fünfter beim Giro d'Italia und Zweiter bei der Tour de France; 1924 gewann er als erster Italiener die Tour, mit vier Etappensiegen und dem Gelben Trikot von der ersten bis zur letzten Etappe; 1925 folgte der zweite Tour-Sieg in Folge, wieder mit vier Etappen. Er starb am 15. Juni 1927 in Gemona del Friuli, nachdem man ihn verletzt bei Peonis gefunden hatte; die Umstände wurden nie vollständig geklärt. In Pordenone tragen das Stadion und das Velodrom seinen Namen; das Velodrom wurde 1925 von örtlichen Unternehmern gebaut, später der Stadt geschenkt und ist Austragungsort der Pordenone Six Days.",
 "sl": "Rojen leta 1894 v kraju San Martino di Colle Umberto, »furlanski zidar« je dirkal kot amater za Unione Sportiva Pordenonese (1920–21), leta 1922 pa postal poklicni kolesar. Leta 1923 je bil peti na Giru d'Italia in drugi na Tour de France; leta 1924 je kot prvi Italijan zmagal na Touru, s štirimi etapnimi zmagami in rumeno majico od prve do zadnje etape; leta 1925 je osvojil drugi zaporedni Tour, spet s štirimi etapami. Umrl je 15. junija 1927 v Gemoni del Friuli, potem ko so ga našli ranjenega pri Peonisu; okoliščine niso bile nikoli povsem pojasnjene. V Pordenonu njegovo ime nosita stadion in velodrom, ki so ga leta 1925 zgradili domači podjetniki, nato pa podarili občini; v njem poteka Pordenone Six Days."}
entry = {"id": "bottecchia", "name": "Ottavio Bottecchia", "group": "sport",
         "photo": {"src": "/letterati/ottavio-bottecchia.webp?v=9", "pos": "50% 25%", "alt": alt},
         "years": "1894 – 1927", "bio": bio,
         "sources": [{"name": "Wikipedia \u2014 Ottavio Bottecchia", "url": "https://it.wikipedia.org/wiki/Ottavio_Bottecchia"},
                     {"name": "Mapei \u2014 Ottavio Bottecchia Velodrome, Pordenone", "url": "https://cdnmedia.mapei.com/it/en/realta-mapei/detail/pordenone-ottavio-bottecchia-velodrome"},
                     {"name": "TuttoBiciWeb \u2014 Pordenone, calendario 2025 al Velodromo Bottecchia", "url": "https://www.tuttobiciweb.it/article/2025/02/27/1740584698/cycling-velodrome-pordenone-6-days?lang=en"}]}
rep('let c = [{ id: "il-pordenone",', 'let c = [' + json.dumps(entry, ensure_ascii=True) + ', { id: "il-pordenone",', "entry")
rep('let u = ["families", "artists", "writers", "scientists", "music", "politics"];', 'let u = ["families", "artists", "writers", "scientists", "music", "sport", "politics"];', "order")
rep('"music":"Musica","politics":"Politica"', '"music":"Musica","sport":"Sport","politics":"Politica"', "it label")
rep('"music":"Music","politics":"Politics"', '"music":"Music","sport":"Sport","politics":"Politics"', "en label")
rep('\\"music\\": \\"Musik\\", \\"politics\\": \\"Politik\\"', '\\"music\\": \\"Musik\\", \\"sport\\": \\"Sport\\", \\"politics\\": \\"Politik\\"', "de label")
rep('\\"music\\": \\"Glasba\\", \\"politics\\": \\"Politika\\"', '\\"music\\": \\"Glasba\\", \\"sport\\": \\"\u0161port\\", \\"politics\\": \\"Politika\\"', "sl label")
rep('const __BUILD_ID = "1796190001";', 'const __BUILD_ID = "1796191002";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
