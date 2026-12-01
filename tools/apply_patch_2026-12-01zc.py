#!/usr/bin/env python3
"""Personaggi: gruppo "Sportivi" con Molmenti, Zanni, Rossi, Moro, Trost (dati verificati su fonti sportive/ufficiali)."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)

def src(n, u): return {"name": n, "url": u}
A = [
 ("molmenti", "Daniele Molmenti", "1984", "sport-molmenti",
  {"it": "Fotografia di Daniele Molmenti con cappellino azzurro, barba e sorriso, davanti a un canale di canoa slalom", "en": "Photograph of Daniele Molmenti in a blue cap, bearded and smiling, in front of a canoe slalom channel", "de": "Foto von Daniele Molmenti mit blauer Kappe, Bart und Lächeln vor einem Kanuslalom-Kanal", "sl": "Fotografija Daniela Molmentija z modro kapo, z brado in nasmehom pred kanalom za kajakaški slalom"},
  {"it": "Nato a Pordenone nel 1984, campione del mondo nel 2010 e campione olimpico nel K1 slalom a Londra 2012. Oggi è direttore tecnico della nazionale italiana di canoa slalom e allenatore di Giovanni De Gennaro, oro nel K1 a Parigi 2024, dodici anni dopo il suo.",
   "en": "Born in Pordenone in 1984, world champion in 2010 and Olympic K1 slalom champion at London 2012. Today he is technical director of Italy's canoe slalom team and coach of Giovanni De Gennaro, who won K1 gold at Paris 2024, twelve years after him.",
   "de": "1984 in Pordenone geboren, Weltmeister 2010 und Olympiasieger im K1-Slalom bei den Spielen in London 2012. Heute ist er Technischer Direktor der italienischen Kanuslalom-Nationalmannschaft und Trainer von Giovanni De Gennaro, der in Paris 2024 – zwölf Jahre nach ihm – Gold im K1 gewann.",
   "sl": "Rojen v Pordenonu leta 1984, svetovni prvak 2010 in olimpijski prvak v slalomu K1 v Londonu 2012. Danes je tehnični direktor italijanske reprezentance v kajakaškem slalomu in trener Giovannija De Gennara, ki je v Parizu 2024 – dvanajst let za njim – osvojil zlato v K1."},
  [("Olympedia \u2014 Daniele Molmenti", "https://www.olympedia.org/athletes/116495"), ("Sky Sport \u2014 De Gennaro oro nel K1 a Parigi 2024", "https://sport.sky.it/olimpiadi/2024/08/01/de-gennaro-oro-canoa-slalom-olimpiadi-2024"), ("ICF \u2014 Collare d'Oro a De Gennaro, Palma d'Oro a Molmenti", "https://www.canoeicf.com/node/93897")]),
 ("zanni", "Mirko Zanni", "1997", "sport-zanni",
  {"it": "Fotografia di Mirko Zanni in canotta azzurra ITA, sorridente, davanti ai cerchi olimpici su fondo rosso", "en": "Photograph of Mirko Zanni in a blue ITA singlet, smiling, in front of the Olympic rings on a red background", "de": "Foto von Mirko Zanni im blauen ITA-Trikot, lächelnd, vor den olympischen Ringen auf rotem Grund", "sl": "Fotografija Mirka Zannija v modri majici ITA, nasmejanega, pred olimpijskimi krogi na rdečem ozadju"},
  {"it": "Nato a Pordenone nel 1997, ha cominciato con la Pesistica Pordenone. Ai Giochi di Tokyo 2020, disputati nel 2021, ha vinto il bronzo nei 67 kg con 322 kg totali, nuovo record italiano: il sollevamento pesi azzurro non saliva su un podio olimpico da 37 anni.",
   "en": "Born in Pordenone in 1997, he started out at Pesistica Pordenone. At the Tokyo 2020 Games, held in 2021, he won bronze in the 67 kg class with a 322 kg total, a new Italian record: Italian weightlifting had not stood on an Olympic podium for 37 years.",
   "de": "1997 in Pordenone geboren, begann er bei der Pesistica Pordenone. Bei den Spielen von Tokio 2020, die 2021 stattfanden, gewann er Bronze in der Klasse bis 67 kg mit 322 kg im Zweikampf, neuer italienischer Rekord: Italiens Gewichtheben stand seit 37 Jahren nicht mehr auf einem olympischen Podium.",
   "sl": "Rojen v Pordenonu leta 1997, začel je pri klubu Pesistica Pordenone. Na igrah v Tokiu 2020, ki so potekale leta 2021, je v kategoriji do 67 kg osvojil bron s 322 kg skupno, kar je nov italijanski rekord: italijansko dviganje uteži ni stalo na olimpijskem odru 37 let."},
  [("Comitato Olimpico \u2014 scheda Mirko Zanni, Tokyo 2020", "https://tokyo2020.coni.it/en/italia-team/scheda_atleta/1987-MIRKO_ZANNI.html"), ("CONI \u2014 Zanni bronzo nei 67 kg", "https://www.coni.it/en/news/three-bronze-medals-for-italia-team-mirko-zanni-is-3rd-in-the-67-kg-category.html"), ("Italpress \u2014 Zanni, bronzo e record italiano", "https://www.italpress.com/?p=229757")]),
 ("giada-rossi", "Giada Rossi", "1994", "sport-rossi",
  {"it": "Fotografia di Giada Rossi, capelli biondi raccolti, con una sciarpa tricolore sulla giacca scura", "en": "Photograph of Giada Rossi, blonde hair tied back, wearing a tricolour scarf over a dark jacket", "de": "Foto von Giada Rossi mit zurückgebundenen blonden Haaren und einem Trikolore-Schal über einer dunklen Jacke", "sl": "Fotografija Giade Rossi z zvezanimi blond lasmi in trobojnico okoli vratu čez temno jakno"},
  {"it": "Atleta pordenonese di tennistavolo paralimpico, classe 1-2. Ha vinto il bronzo nel singolare a Rio 2016 e il bronzo a squadre a Tokyo 2020; a Parigi 2024 ha conquistato l'oro nel singolare, battendo in finale la cinese Liu Jing, che aveva vinto le quattro edizioni precedenti.",
   "en": "Para table tennis player from the Pordenone area, class 1-2. She won bronze in the singles at Rio 2016 and in the team event at Tokyo 2020; at Paris 2024 she took singles gold, beating China's Liu Jing, who had won the previous four editions, in the final.",
   "de": "Para-Tischtennisspielerin aus der Region Pordenone, Klasse 1-2. Sie gewann Bronze im Einzel in Rio 2016 und im Team in Tokio 2020; in Paris 2024 holte sie Gold im Einzel und schlug im Finale die Chinesin Liu Jing, die die vier vorherigen Ausgaben gewonnen hatte.",
   "sl": "Paranamiznoteniška igralka iz pordenonskega območja, razred 1-2. V Riu 2016 je osvojila bron posamezno, v Tokiu 2020 pa ekipno; v Parizu 2024 je zmagala posamezno in v finalu premagala Kitajko Liu Jing, ki je zmagala na prejšnjih štirih igrah."},
  [("Open \u2014 Paralimpiadi di Parigi, oro per Giada Rossi", "https://www.open.online/2024/09/06/paralimpiadi-2024-parigi-oro-giada-rossi-simone-barlaam/"), ("OA Sport \u2014 Giada Rossi oro a Parigi 2024", "https://www.oasport.it/2024/09/tennistavolo-giada-rossi-compie-limpresa-alle-paralimpiadi-conquistato-loro-detronizzando-liu-jing/"), ("Wikipedia \u2014 Giada Rossi", "https://en.wikipedia.org/wiki/Giada_Rossi")]),
 ("moro", "Manlio Moro", "2002", "sport-moro",
  {"it": "Fotografia di Manlio Moro, giovane sorridente con maglia azzurra e medaglia al collo davanti a un gazebo rosso", "en": "Photograph of Manlio Moro, a smiling young man in a blue jersey with a medal around his neck in front of a red gazebo", "de": "Foto von Manlio Moro, einem lächelnden jungen Mann im blauen Trikot mit Medaille um den Hals vor einem roten Pavillon", "sl": "Fotografija Manlia Mora, nasmejanega mladeniča v modrem dresu z medaljo okoli vratu pred rdečim šotorom"},
  {"it": "Ciclista su pista nato a Pordenone nel 2002 e originario di Azzano Decimo. Nel 2022 è stato campione europeo nell'inseguimento a squadre e campione italiano nell'inseguimento individuale; nel 2023 ha vinto l'argento mondiale a Glasgow nell'inseguimento a squadre. Era tra i convocati azzurri per Parigi 2024 come riserva. Dal 2024 corre su strada con la Movistar Team.",
   "en": "Track cyclist born in Pordenone in 2002 and from Azzano Decimo. In 2022 he was European champion in the team pursuit and Italian champion in the individual pursuit; in 2023 he won world silver in the team pursuit in Glasgow. He was among the Italian squad for Paris 2024 as a reserve. Since 2024 he has also raced on the road for Movistar Team.",
   "de": "Bahnradfahrer, 2002 in Pordenone geboren und aus Azzano Decimo stammend. 2022 wurde er Europameister in der Mannschaftsverfolgung und Italienmeister in der Einzelverfolgung; 2023 gewann er in Glasgow WM-Silber in der Mannschaftsverfolgung. Für Paris 2024 gehörte er als Ersatzfahrer zum italienischen Aufgebot. Seit 2024 fährt er auch auf der Straße für das Movistar Team.",
   "sl": "Kolesar na stezi, rojen v Pordenonu leta 2002, doma iz kraja Azzano Decimo. Leta 2022 je postal evropski prvak v ekipnem zasledovanju in italijanski prvak v posamičnem zasledovanju; leta 2023 je v Glasgowu osvojil svetovno srebro v ekipnem zasledovanju. Za Pariz 2024 je bil med italijanskimi povabljenci kot rezerva. Od leta 2024 vozi tudi na cesti za Movistar Team."},
  [("Comitato Olimpico \u2014 scheda Manlio Moro, Parigi 2024", "https://parigi2024.coni.it/en/italia-team/athletes/scheda_atleta/2111:MANLIO_MORO.html"), ("Sky Sport \u2014 Mondiali pista, argento a Glasgow 2023", "https://sport.sky.it/ciclismo/2023/08/05/ciclismo-su-pista-mondiale-italia-inseguimento-squadre"), ("Ciclismoweb \u2014 Moro campione italiano dell'inseguimento", "https://ciclismoweb.net/?p=116281")]),
 ("trost", "Alessia Trost", "1993", "sport-trost",
  {"it": "Fotografia di Alessia Trost in maglia azzurra della nazionale di atletica, su una pista verde al coperto", "en": "Photograph of Alessia Trost in the blue Italian athletics team vest on a green indoor track", "de": "Foto von Alessia Trost im blauen Trikot der italienischen Leichtathletik-Nationalmannschaft auf einer grünen Hallenbahn", "sl": "Fotografija Alessie Trost v modrem dresu italijanske atletske reprezentance na zeleni dvoranski stezi"},
  {"it": "Saltatrice in alto nata a Pordenone nel 1993, ha cominciato con la Libertas Porcia. Argento ai Giochi olimpici giovanili 2010, a Rio 2016 ha raggiunto la finale olimpica chiudendo quinta; ha partecipato anche a Tokyo 2020, dove si è fermata in qualificazione.",
   "en": "High jumper born in Pordenone in 1993, she started with Libertas Porcia. Silver at the 2010 Youth Olympic Games, at Rio 2016 she reached the Olympic final and finished fifth; she also competed at Tokyo 2020, where she went out in qualification.",
   "de": "Hochspringerin, 1993 in Pordenone geboren, begann bei der Libertas Porcia. Silber bei den Olympischen Jugendspielen 2010; in Rio 2016 erreichte sie das olympische Finale und wurde Fünfte; sie nahm auch an Tokio 2020 teil und schied in der Qualifikation aus.",
   "sl": "Skakalka v višino, rojena v Pordenonu leta 1993, začela je pri klubu Libertas Porcia. Srebro na olimpijskih mladinskih igrah 2010; v Riu 2016 se je uvrstila v olimpijski finale in bila peta; nastopila je tudi v Tokiu 2020, kjer je izpadla v kvalifikacijah."},
  [("Olympedia \u2014 Alessia Trost", "https://www.olympedia.org/athletes/130632"), ("Comitato Olimpico \u2014 scheda Alessia Trost, Tokyo 2020", "https://tokyo2020.coni.it/en/italia-team/scheda_atleta/1056-ALESSIA_TROST.html"), ("OA Sport \u2014 Trost e Tokyo 2020", "https://www.oasport.it/2023/03/atletica-alessia-trost-mi-ero-ritirata-ora-penso-a-parigi-2024-tamberi-separato-dal-padre-non-mi-stupisco/")]),
]
entries = []
imgs = ""
for id_, name, years, img, alt, bio, srcs in A:
    imgs += '"%s": "%s", ' % (img, base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode())
    entries.append({"id": id_, "name": name, "group": "sport", "photo": {"src": f"/letterati/{img}.webp?v=9", "pos": "50% 25%", "alt": alt}, "years": years, "bio": bio, "sources": [src(n, u) for n, u in srcs]})
rep('const __LIT_IMG = {', 'const __LIT_IMG = {' + imgs, "imgs")
rep(', { id: "il-pordenone", name:', ", " + ", ".join(json.dumps(e, ensure_ascii=True) for e in entries) + ', { id: "il-pordenone", name:', "entries")
rep('"sport":"Sport","politics":"Politica"', '"sport":"Sportivi","politics":"Politica"', "it label")
rep('"sport":"Sport","politics":"Politics"', '"sport":"Athletes","politics":"Politics"', "en label")
rep('\\"sport\\": \\"Sport\\", \\"politics\\": \\"Politik\\"', '\\"sport\\": \\"Sportler\\", \\"politics\\": \\"Politik\\"', "de label")
rep('\\"sport\\": \\"\u0161port\\", \\"politics\\": \\"Politika\\"', '\\"sport\\": \\"\u0160portniki\\", \\"politics\\": \\"Politika\\"', "sl label")
rep('const __BUILD_ID = "1796194005";', 'const __BUILD_ID = "1796195006";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
