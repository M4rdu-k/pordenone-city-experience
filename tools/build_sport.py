#!/usr/bin/env python3
"""Genera data/sport.json (sezione Sport e ASD). Solo dati scritti nelle pagine lette il 2026-12-21 (Battirame e Canoa Club Naonis: 2026-12-23); campo non scritto = None."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
L = ("it", "en", "de", "sl")
def t(*v): assert len(v) == 4; return dict(zip(L, v))
LIB = "https://www.libertasfvg.it/pn-pordenone?page=%d"
DIA = "https://www.diariofvg.it/2026/10/01/pordenone-otto-impianti-sportivi-restano-agli-attuali-gestori-accordi-fino-al-2031/"
FB, IG, YT = "https://www.facebook.com/", "https://www.instagram.com/", "https://www.youtube.com/"
def so(fb=None, ig=None, yt=None):
    return [{"name": n, "url": u} for n, u in (("Facebook", fb and FB + fb), ("Instagram", ig and IG + ig), ("YouTube", yt and YT + yt)) if u]
R = []
def e(i, group, name, address, disc, what, src, web=None, tel=None, mail=None, hours=None, social=None, related=None):
    R.append({"id": i, "group": group, "name": name, "address": address, "disciplines": disc, "what": what, "hours": hours,
              "website": web, "phone": tel, "email": mail, "social": social or [], "sourceUrl": src, **({"related": related} if related else {})})
def days(it, en, de, sl): return t(it, en, de, sl)
def lib(i, name, address, disc, page, **k):
    e(i, "asd", name, address, disc, t("Associazione sportiva elencata da Libertas Pordenone.", "Sports club listed by Libertas Pordenone.",
      "Sportverein, gelistet bei Libertas Pordenone.", "Športno društvo s seznama Libertas Pordenone."), LIB % page, **k)

e("shinbudokai", "asd", "ASD Centro Studi Arti Marziali (Shinbudokai)", "Via Agostino Gemelli 9",
  t("Karate Kyokushin Kenbukai, Jiu-Jitsu brasiliano, Tai Ki Ken", "Kyokushin Kenbukai karate, Brazilian Jiu-Jitsu, Tai Ki Ken", "Kyokushin-Kenbukai-Karate, Brazilian Jiu-Jitsu, Tai Ki Ken", "Karate Kyokushin Kenbukai, brazilski jiu-jitsu, Tai Ki Ken"),
  t("Scuola di karate a contatto pieno e Jiu-Jitsu brasiliano; insegnante responsabile il maestro Andrea Stoppa.", "Full-contact karate and Brazilian Jiu-Jitsu school led by sensei Andrea Stoppa.",
    "Schule für Vollkontakt-Karate und Brazilian Jiu-Jitsu unter der Leitung von Sensei Andrea Stoppa.", "Šola karateja s polnim kontaktom in brazilskega jiu-jitsuja pod vodstvom mojstra Andree Stoppe."),
  "https://www.shinbudokai.it/contattaci/", "https://www.shinbudokai.it/", "+39 347 874 5605", "segreteria@shinbudokai.it",
  days("Karate dai 14 anni: lun e ven 19:30-21:00. Jiu-Jitsu: mar e gio 19:00-21:00.", "Karate 14+: Mon and Fri 19:30-21:00. Jiu-Jitsu: Tue and Thu 19:00-21:00.",
       "Karate ab 14: Mo und Fr 19:30-21:00. Jiu-Jitsu: Di und Do 19:00-21:00.", "Karate od 14 let: pon in pet 19.30-21.00. Jiu-jitsu: tor in čet 19.00-21.00."),
  so("shinbudokai1998", "andrea.stoppa/", "@andreastoppa72"))
e("rugby-pordenone", "asd", "Pordenone Rugby ASD", "Via Mantegna 15", t("Rugby: minirugby, giovanile, seniores, femminile, old, inclusivo", "Rugby: mini, youth, senior, women's, veterans, inclusive", "Rugby: Mini, Jugend, Senioren, Frauen, Oldies, Inklusion", "Ragbi: mini, mladinski, članski, ženski, veteranski, inkluzivni"),
  t("Club di rugby con campi, club house e palestra.", "Rugby club with pitches, clubhouse and gym.", "Rugbyklub mit Plätzen, Clubhaus und Kraftraum.", "Ragbi klub z igrišči, klubsko hišo in telovadnico."),
  "https://rugbypordenone.it/contatti/", "https://rugbypordenone.it/", "0434 247044", "info@rugbypordenone.it", social=so("rugbypordenone/", "pordenonerugby/", "@pordenonerugby8045"))
e("scherma-vittoria", "asd", "ASD Scherma Vittoria Pordenone", "Viale Trieste 2", t("Fioretto, spada, sciabola, ginnastica posturale", "Foil, épée, sabre, posture training", "Florett, Degen, Säbel, Haltungsgymnastik", "Floret, meč, sablja, posturalna vadba"),
  t("Sala d'armi per le tre armi della scherma.", "Fencing hall for all three weapons.", "Fechtsaal für alle drei Waffen.", "Sabljaška dvorana za vse tri zvrsti."),
  "https://schermavittoria.it/contatti/", "https://www.schermavittoria.it/", "+39 366 2584519", None,
  days("Lun, mer, ven 17:00-20:00; sab 15:00-18:00.", "Mon, Wed, Fri 17:00-20:00; Sat 15:00-18:00.", "Mo, Mi, Fr 17:00-20:00; Sa 15:00-18:00.", "Pon, sre, pet 17.00-20.00; sob 15.00-18.00."),
  so("schermavittoria", "scherma.vittoria.pordenone/", "@asdschermapordenonevittori2787"))
e("club-scherma", "asd", "ASD Club Scherma Pordenone", "Via Villanova di Sotto 9/A (Centro De Marchi, sede temporanea)", t("Fioretto e spada", "Foil and épée", "Florett und Degen", "Floret in meč"),
  t("Club di scherma, temporaneamente ospitato durante i lavori in ex Fiera.", "Fencing club, temporarily relocated during works at the former fairground.", "Fechtklub, während der Arbeiten am ehemaligen Messegelände vorübergehend verlegt.", "Sabljaški klub, med deli na nekdanjem sejmišču začasno preseljen."),
  "https://www.schermapn.it/", "https://www.schermapn.it/", None, "schermapordenone@gmail.com", social=so("ClubSchermaPordenone/", "clubschermapordenone/"))
e("asd-torre", "asd", "ASD Torre", "Via Peruzza 8", t("Calcio, ginnastica, danza", "Football, gymnastics, dance", "Fußball, Gymnastik, Tanz", "Nogomet, gimnastika, ples"),
  t("Polisportiva con scuola calcio, settore giovanile e prime squadre.", "Multi-sport club with football school, youth sector and senior teams.", "Sportverein mit Fußballschule, Jugendabteilung und Herrenteams.", "Športno društvo z nogometno šolo, mladinskim pogonom in članskimi ekipami."),
  "https://www.asdtorre.it/", "https://www.asdtorre.it/", "0434 45275", "info@asdtorre.it",
  days("Segreteria: mar e gio 18:00-19:00.", "Office: Tue and Thu 18:00-19:00.", "Büro: Di und Do 18:00-19:00.", "Tajništvo: tor in čet 18.00-19.00."), so("asdtorre", "asdtorre/"))
e("palazen", "asd", "ASD Polisportiva Villanova - PalaZen", "Via Pirandello 35", t("Judo, karate, aikido, difesa personale, ginnastica dolce, yoga", "Judo, karate, aikido, self-defence, gentle gymnastics, yoga", "Judo, Karate, Aikido, Selbstverteidigung, sanfte Gymnastik, Yoga", "Judo, karate, aikido, samoobramba, nežna gimnastika, joga"),
  t("Polisportiva di arti marziali e benessere.", "Martial arts and wellbeing sports club.", "Verein für Kampfsport und Wohlbefinden.", "Društvo za borilne veščine in dobro počutje."),
  "http://www.palazen.org/", "http://www.palazen.org/", "0434 570869", "polisportiva.villanova@palazen.org",
  days("Lun-gio 9:00-10:00; mar e ven 17:30-18:30.", "Mon-Thu 9:00-10:00; Tue and Fri 17:30-18:30.", "Mo-Do 9:00-10:00; Di und Fr 17:30-18:30.", "Pon-čet 9.00-10.00; tor in pet 17.30-18.30."), so("PolVillanova", "polvillanova/", "@PalazenPN"))
lib("skorpion", "ASD Skorpion Club Libertas", "Via Interna (Palazzetto dello Sport)", t("Judo, yoga, arti marziali, fitness", "Judo, yoga, martial arts, fitness", "Judo, Yoga, Kampfsport, Fitness", "Judo, joga, borilne veščine, fitnes"), 2, tel="0434 360056", mail="info@skorpionpn.org", web="http://www.skorpionpn.org/")
lib("weisong", "ASD Weisong", "Via Prasecco 11/A", t("Sanda, tai chi chuan, kung fu, qi gong", "Sanda, tai chi chuan, kung fu, qi gong", "Sanda, Tai Chi Chuan, Kung Fu, Qi Gong", "Sanda, tai chi chuan, kung fu, qi gong"), 3, tel="0434 28492", mail="info@weisongschool.com")
lib("portus-naonis", "ASD Portus Naonis", "Via Villanova di Sotto 9/A", t("Calcio, danza classica, fitness, basket", "Football, ballet, fitness, basketball", "Fußball, Ballett, Fitness, Basketball", "Nogomet, balet, fitnes, košarka"), 1, tel="0434 573829", mail="asdportusnaonis@gmail.com")
lib("nuoto-blu", "Nuoto Blu Libertas ASD", "Via Levade 28/A", t("Nuoto, tuffi, nuoto sincronizzato, triathlon", "Swimming, diving, artistic swimming, triathlon", "Schwimmen, Wasserspringen, Synchronschwimmen, Triathlon", "Plavanje, skoki v vodo, sinhrono plavanje, triatlon"), 2)
lib("codancing", "CO.DANCING Studios SSD", "Via Castelfranco Veneto 77/6", t("Danza accademica, moderna, contemporanea, urban", "Ballet, modern, contemporary, urban dance", "Ballett, Modern, Contemporary, Urban Dance", "Balet, moderni, sodobni in urbani ples"), 1, tel="0434 080225", mail="info@codancingstudios.it")
lib("im-danza", "I & M ASD", "Via Udine 110/A1", t("Danza moderna e contemporanea, pilates, hip hop", "Modern and contemporary dance, pilates, hip hop", "Moderner und zeitgenössischer Tanz, Pilates, Hip-Hop", "Moderni in sodobni ples, pilates, hip hop"), 1, tel="0434 21386")
e("canoa-naonis", "asd", "Canoa Club Naonis ASD", "Via della Colonna 28 (c/o Battirame); uffici: Viale Marconi 15",
  t("Canoa, kayak, SUP, sicurezza fluviale", "Canoeing, kayaking, SUP, river safety", "Kanu, Kajak, SUP, Flusssicherheit", "Kanu, kajak, SUP, varnost na rekah"),
  t("Club di canoa presieduto dal campione olimpico Daniele Molmenti: corsi e uscite guidate in laguna, fiume, torrente e lago. Gestisce l'Officina dello Sport.",
    "Canoe club chaired by Olympic champion Daniele Molmenti: courses and guided outings on lagoon, river, stream and lake. It runs the Officina dello Sport.",
    "Kanuklub unter dem Vorsitz von Olympiasieger Daniele Molmenti: Kurse und geführte Touren auf Lagune, Fluss, Wildbach und See. Er betreibt die Officina dello Sport.",
    "Kanu klub, ki mu predseduje olimpijski prvak Daniele Molmenti: tečaji in vodeni izleti po laguni, rekah, potokih in jezerih. Upravlja Officina dello Sport."),
  "https://www.canoaclubnaonis.com/", "https://www.canoaclubnaonis.com/", "+39 338 9108620", "canoanaonis@gmail.com", social=so("canoaclubnaonis/", "canoaclubnaonis/"), related="battirame")

e("pesistica", "palestre", "SSD Pesistica Pordenone", "Via Fratelli Rosselli (Palazzetto dello Sport)", t("Pesistica olimpica, sala attrezzi, ginnastica posturale", "Olympic weightlifting, weights room, posture training", "Olympisches Gewichtheben, Kraftraum, Haltungsgymnastik", "Olimpijsko dvigovanje uteži, fitnes, posturalna vadba"),
  t("Società di pesistica con area fitness aperta anche ai non agonisti.", "Weightlifting club with a fitness area also open to non-competitors.", "Gewichtheberverein mit Fitnessbereich auch für Nicht-Wettkämpfer.", "Dvigalski klub s fitnesom tudi za netekmovalce."),
  "https://pesisticapordenone.it/area-fitness/", "https://pesisticapordenone.it/", "0434 363182", "info@asd-pesipn.it",
  days("Lun-ven 6:00-22:00; sab 6:00-20:00.", "Mon-Fri 6:00-22:00; Sat 6:00-20:00.", "Mo-Fr 6:00-22:00; Sa 6:00-20:00.", "Pon-pet 6.00-22.00; sob 6.00-20.00."), so("pesisticapn/", "pesistica_pordenone/"))
e("naonisgym", "palestre", "NaonisGym", "Via A. Canaletto 4/B", t("Sala attrezzi, cardio, personal training", "Weights, cardio, personal training", "Krafttraining, Cardio, Personal Training", "Fitnes, kardio, osebni trener"),
  t("Palestra con programmi personalizzati e convenzioni per studenti.", "Gym with tailored programmes and student discounts.", "Studio mit individuellen Programmen und Studentenkonditionen.", "Telovadnica z osebnimi programi in ugodnostmi za študente."),
  "https://www.naonisgym.it/", "https://www.naonisgym.it/", None, "palestra.naonisgym@gmail.com",
  days("Inverno: lun-ven 9:00-13:00 e 16:00-21:00; sab 9:00-13:00.", "Winter: Mon-Fri 9:00-13:00 and 16:00-21:00; Sat 9:00-13:00.", "Winter: Mo-Fr 9:00-13:00 und 16:00-21:00; Sa 9:00-13:00.", "Pozimi: pon-pet 9.00-13.00 in 16.00-21.00; sob 9.00-13.00."))
e("mareuno", "palestre", "Mareuno", "Viale Aquileia 40", t("Sala attrezzi, pilates, ginnastica posturale, corsi di gruppo", "Weights room, pilates, posture training, group classes", "Kraftraum, Pilates, Haltungsgymnastik, Gruppenkurse", "Fitnes, pilates, posturalna vadba, skupinske vadbe"),
  t("Fitness center attivo dal 1983, con centro estetico.", "Fitness centre open since 1983, with a beauty salon.", "Fitnesscenter seit 1983, mit Kosmetikstudio.", "Fitnes center od leta 1983 s kozmetičnim salonom."),
  "https://www.mareuno.com/contatti/", "https://www.mareuno.com/", "0434 520318", "info@mareuno.com",
  days("Lun, mer, ven 8:30-22:00; mar e gio 6:30-22:00; sabato da verificare.", "Mon, Wed, Fri 8:30-22:00; Tue and Thu 6:30-22:00; check Saturday.", "Mo, Mi, Fr 8:30-22:00; Di und Do 6:30-22:00; Samstag bitte erfragen.", "Pon, sre, pet 8.30-22.00; tor in čet 6.30-22.00; soboto preverite."), so("mareuno/", "mareunostiledivita/", "@Mareuno1983"))
e("urban-fitness", "palestre", "Urban Fitness Pordenone", "Piazzale XX Settembre 4/A", t("Allenamento EMS", "EMS training", "EMS-Training", "EMS vadba"),
  t("Centro di allenamento con elettrostimolazione.", "Electrical muscle stimulation training centre.", "Studio für Elektromuskelstimulation.", "Center za vadbo z elektrostimulacijo."),
  "https://www.urbanfitness.it/centri/urban-fitness-pordenone/", "https://www.urbanfitness.it/centri/urban-fitness-pordenone/", "0434 046262", "pordenone@urbanfitness.it", social=so("urbanfitness.it/", "urbanfitness_italia/"))

e("battirame", "impianti", "Officina dello Sport - Ex Battirame", "Via della Colonna 28 (parco San Carlo)",
  t("Canoa, SUP, yoga, pilates, fitness, break dance, corsa", "Canoeing, SUP, yoga, pilates, fitness, break dance, running", "Kanu, SUP, Yoga, Pilates, Fitness, Breakdance, Laufen", "Kanu, SUP, joga, pilates, fitnes, breakdance, tek"),
  t("Polo sportivo sul laghetto di San Carlo, aperto nel 2026 in un edificio storico recuperato, con foresteria, docce e spogliatoi per runner e ciclisti.",
    "Sports hub on the San Carlo lake, opened in 2026 in a restored historic building, with guest rooms, showers and changing rooms for runners and cyclists.",
    "Sportzentrum am See von San Carlo, 2026 in einem restaurierten historischen Gebäude eröffnet, mit Gästezimmern, Duschen und Umkleiden für Läufer und Radfahrer.",
    "Športno središče ob jezercu San Carlo, odprto leta 2026 v obnovljeni zgodovinski stavbi, s prenočišči, tuši in garderobami za tekače in kolesarje."),
  "https://www.ilfriuli.it/cronaca/a-pordenone-rinasce-lex-battirame-come-officina-dello-sport/", "https://www.battirame.it/", None, "canoanaonis@gmail.com",
  t("Variano per corso: vedi il calendario sul sito.", "Vary by course: see the calendar on the website.", "Je nach Kurs: siehe Kalender auf der Website.", "Odvisno od tečaja: glejte koledar na spletni strani."),
  so("battirame", "battirame/"), related="canoa-naonis")
e("tc-pordenone", "impianti", "Tennis Club Pordenone", "Via dello Stadio 28", t("Tennis, padel", "Tennis, padel", "Tennis, Padel", "Tenis, padel"),
  t("Circolo con scuola tennis, corsi per adulti e campi da padel.", "Club with tennis school, adult courses and padel courts.", "Klub mit Tennisschule, Erwachsenenkursen und Padelplätzen.", "Klub s teniško šolo, tečaji za odrasle in padel igrišči."),
  "https://www.tennisclubpordenone.it/contatti", "https://www.tennisclubpordenone.it/", "0434 522400", "tennispn@libero.it",
  days("Campi: lun-ven 8:00-22:00; sab 8:00-20:00; dom 8:00-19:00.", "Courts: Mon-Fri 8:00-22:00; Sat 8:00-20:00; Sun 8:00-19:00.", "Plätze: Mo-Fr 8:00-22:00; Sa 8:00-20:00; So 8:00-19:00.", "Igrišča: pon-pet 8.00-22.00; sob 8.00-20.00; ned 8.00-19.00."))
e("padel-plus", "impianti", "Pordenone Padel Plus Center", "Via de la Comina 31/a", t("Padel", "Padel", "Padel", "Padel"),
  t("Centro padel con campi, lezioni e tornei; prenotazione tramite app.", "Padel centre with courts, lessons and tournaments; booking by app.", "Padelzentrum mit Plätzen, Unterricht und Turnieren; Buchung per App.", "Padel center z igrišči, urami in turnirji; rezervacija prek aplikacije."),
  "https://www.pordenonepadel.it/prenota-ora/", "https://www.pordenonepadel.it/", "+39 0434 1790780", "info@pordenonepadel.it", social=so("pordenonepadel", "pordenonepadelplus/"))
e("boulder-cai", "impianti", "Arrampicata indoor CAI Pordenone", "Via Molinari 37 (ex Fiera)", t("Arrampicata, boulder", "Climbing, bouldering", "Klettern, Bouldern", "Plezanje, balvani"),
  t("Sala boulder e parete con corda gestite dalla sezione CAI.", "Bouldering room and rope wall run by the Italian Alpine Club section.", "Boulderraum und Seilwand der CAI-Sektion.", "Balvanska dvorana in stena z vrvjo pod okriljem sekcije CAI."),
  "https://caipordenone.it/strutture/boulder-2/", "https://caipordenone.it/", "0434 522823", "info@cai.pordenone.it",
  days("Orari serali: verificare i giorni con il CAI.", "Evening hours: check the days with the club.", "Abends: Öffnungstage beim CAI erfragen.", "Večerni termini: dneve preverite pri CAI."), so("CAI-Pordenone-224152154585121/", "cai_pordenone/"))
def imp(i, name, address, disc, gestore):
    e(i, "impianti", name, address, disc, t(f"Impianto comunale gestito da {gestore} (convenzione confermata fino al 2031).", f"Municipal facility run by {gestore} (agreement confirmed until 2031).",
      f"Städtische Anlage, betrieben von {gestore} (Vereinbarung bis 2031 bestätigt).", f"Občinski objekt, ki ga upravlja {gestore} (dogovor potrjen do 2031)."), DIA)
imp("stadio-agosti", "Stadio Mario Agosti e pista indoor", "Via San Vito (pista indoor)", t("Atletica leggera", "Athletics", "Leichtathletik", "Atletika"), "FIDAL")
imp("polisportivo-vallenoncello", "Polisportivo di via Valle", "Via Valle, Vallenoncello", None, "ASD G.S. Vallenoncello")
imp("polisportivo-rorai", "Polisportivo di Rorai Grande", "Via del Pedron", None, "ASD San Lorenzo")
imp("palestra-borgomeduna", "Palestra di Borgomeduna", "Via Prasecco", None, "ASD Insieme per Pordenone")

assert len({x["id"] for x in R}) == len(R)
(ROOT / "data" / "sport.json").write_text(json.dumps({"updated": "2026-12-23", "items": R}, ensure_ascii=False, indent=1), encoding="utf8")
print(len(R), "schede")
