#!/usr/bin/env python3
"""Personaggi: nuovo gruppo "Maestri artigiani" con Giuseppe Faggiotto (fonti: Il Gazzettino, La Città Nord Est, Pordenone with Love, Discover Trieste, Italia.it, In Trieste)."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)

img = "maestri-faggiotto"
e = {"id": "faggiotto", "name": "Giuseppe Faggiotto", "group": "artisans",
 "photo": {"src": f"/letterati/{img}.webp?v=9", "pos": "50% 25%", "alt": {
  "it": "Fotografia di Giuseppe Faggiotto, con occhiali scuri, barba grigia e giacca blu, davanti a un negozio decorato per Natale",
  "en": "Photograph of Giuseppe Faggiotto, with dark-rimmed glasses, a grey beard and a blue jacket, in front of a shop decorated for Christmas",
  "de": "Foto von Giuseppe Faggiotto mit dunkler Brille, grauem Bart und blauem Sakko vor einem weihnachtlich geschmückten Geschäft",
  "sl": "Fotografija Giuseppeja Faggiotta s temnimi očali, sivo brado in modro jakno pred novoletno okrašeno trgovino"}},
 "bio": {
  "it": "Maestro cioccolatiere e imprenditore, nato a San Donà di Piave e noto a Pordenone come titolare della storica Pasticceria Cioccolateria Peratoner, che ha rilevato a metà degli anni Novanta. Nel 1974 si avvicinò ai segreti dei grandi maestri cioccolatieri. A dicembre 2025 Il Gazzettino ha dato notizia del nuovo atelier del cioccolato da 800 metri quadri al primo piano di Palazzo Concordia, in Corso Vittorio Emanuele II, sopra il locale storico. Con la famiglia è legato anche a storici locali di Trieste: il Caffè degli Specchi, l'Antico Ristorante Tommaseo e la Pasticceria La Bomboniera.",
  "en": "Master chocolatier and entrepreneur, born in San Donà di Piave and known in Pordenone as the owner of the historic Peratoner pastry and chocolate shop, which he took over in the mid-1990s. In 1974 he began learning the secrets of the great master chocolatiers. In December 2025 Il Gazzettino reported on the new 800 square metre chocolate atelier on the first floor of Palazzo Concordia, on Corso Vittorio Emanuele II, above the historic shop. With his family he is also tied to historic venues in Trieste: Caffè degli Specchi, Antico Ristorante Tommaseo and Pasticceria La Bomboniera.",
  "de": "Maître Chocolatier und Unternehmer, geboren in San Donà di Piave und in Pordenone als Inhaber der historischen Konditorei und Chocolaterie Peratoner bekannt, die er Mitte der 1990er-Jahre übernahm. 1974 lernte er die Geheimnisse der großen Maîtres Chocolatiers kennen. Im Dezember 2025 berichtete Il Gazzettino über das neue Schokoladenatelier mit 800 Quadratmetern im ersten Stock des Palazzo Concordia am Corso Vittorio Emanuele II, über dem historischen Lokal. Mit seiner Familie ist er auch mit historischen Lokalen in Triest verbunden: Caffè degli Specchi, Antico Ristorante Tommaseo und Pasticceria La Bomboniera.",
  "sl": "Mojster čokoladnik in podjetnik, rojen v kraju San Donà di Piave, v Pordenonu znan kot lastnik zgodovinske slaščičarne in čokoladnice Peratoner, ki jo je prevzel sredi devetdesetih let. Leta 1974 je spoznal skrivnosti velikih mojstrov čokoladnikov. Decembra 2025 je Il Gazzettino poročal o novem čokoladnem ateljeju s 800 kvadratnimi metri v prvem nadstropju palače Concordia na Corso Vittorio Emanuele II, nad zgodovinskim lokalom. Z družino je povezan tudi z zgodovinskimi lokali v Trstu: Caffè degli Specchi, Antico Ristorante Tommaseo in slaščičarna La Bomboniera."},
 "sources": [
  {"name": "Il Gazzettino \u2014 Peratoner, il laboratorio da 800 mq a Palazzo Concordia", "url": "https://www.ilgazzettino.it/schede/peratoner_giuseppe_faggiotto_nuovo_laboratorio_cioccolato_pasticceria_palazzo_concordia_ricetta-9233856.html"},
  {"name": "La Citt\u00e0 Nord Est \u2014 Peratoner, l'arte del cioccolato e della gentilezza", "url": "https://lacittanordest.it/peratoner-larte-del-cioccolato-e-della-gentilezza/"},
  {"name": "Pordenone with Love \u2014 Peratoner", "url": "https://www.pordenonewithlove.it/it/dove-mangiare/peratoner"},
  {"name": "In Trieste \u2014 Faggiotto rileva Caff\u00e8 Tommaseo", "url": "https://intrieste.com/2021/07/22/specchi-owner-faggioto-takes-over-caffe-tommaseo/"},
  {"name": "Italia.it \u2014 Caff\u00e8 degli Specchi", "url": "https://www.italia.it/it/friuli-venezia-giulia/trieste/caffe-degli-specchi"},
  {"name": "Discover Trieste \u2014 Pasticceria La Bomboniera", "url": "https://www.discover-trieste.it/discover/the-city-of-coffee/historical-cafes/pasticceria-la-bomboniera"}]}
b64 = base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"%s": "%s", ' % (img, b64), "img")
rep(', { id: "il-pordenone", name:', ", " + json.dumps(e, ensure_ascii=True) + ', { id: "il-pordenone", name:', "entry")
rep('let u = ["families", "artists", "writers", "scientists", "music", "sport", "politics"];', 'let u = ["families", "artists", "writers", "scientists", "music", "sport", "artisans", "politics"];', "order")
rep('"sport":"Sportivi","politics":"Politica"', '"sport":"Sportivi","artisans":"Maestri artigiani","politics":"Politica"', "it")
rep('"sport":"Athletes","politics":"Politics"', '"sport":"Athletes","artisans":"Master artisans","politics":"Politics"', "en")
rep('\\"sport\\": \\"Sportler\\", \\"politics\\": \\"Politik\\"', '\\"sport\\": \\"Sportler\\", \\"artisans\\": \\"Handwerksmeister\\", \\"politics\\": \\"Politik\\"', "de")
rep('\\"sport\\": \\"\u0160portniki\\", \\"politics\\": \\"Politika\\"', '\\"sport\\": \\"\u0160portniki\\", \\"artisans\\": \\"Obrtni\u0161ki mojstri\\", \\"politics\\": \\"Politika\\"', "sl")
rep('const __BUILD_ID = "1796201012";', 'const __BUILD_ID = "1796202013";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
