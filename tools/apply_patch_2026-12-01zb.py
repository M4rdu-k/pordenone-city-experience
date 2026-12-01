#!/usr/bin/env python3
"""Cinema e fotografia: sezione "I cinema di Pordenone e immediate vicinanze" con testo introduttivo e sei schede."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)

SALE = '''const __CF_SALE = [
  { n: "Cinemazero", k: { it: "Pordenone · centro", en: "Pordenone · city centre" }, a: "Piazza Maestri del Lavoro 3", w: "https://cinemazero.it", d: { it: "Il punto di riferimento principale in città, in centro: prime visioni, cinema d'essai, rassegne e festival internazionali.", en: "The city's main reference point, in the centre: first-run films, arthouse cinema, film series and international festivals." } },
  { n: "Nuovo Cinema Don Bosco", k: { it: "Pordenone · quartiere", en: "Pordenone · neighbourhood" }, a: "Viale Michelangelo Grigoletti 5", d: { it: "Una programmazione di quartiere attenta anche a famiglie e bambini.", en: "A neighbourhood programme that also looks after families and children." } },
  { n: "Arena Chiostro di San Francesco", k: { it: "Pordenone · estate, all'aperto", en: "Pordenone · summer, open air" }, a: "Piazza della Motta", d: { it: "In estate ospita le proiezioni all'aperto, a completare l'offerta delle sale cittadine.", en: "In summer it hosts open-air screenings, completing the city's indoor offer." } },
  { n: "Capitol", k: { it: "Pordenone · storico, ora eventi", en: "Pordenone · historic, now events" }, a: "Via G. Mazzini 60", d: { it: "Lo storico cinema è oggi riconvertito a spazio per concerti ed eventi.", en: "The historic cinema has been converted into a venue for concerts and events." } },
  { n: "Notorious Cinemas", k: { it: "Fiume Veneto · multisala", en: "Fiume Veneto · multiplex" }, a: "Via Maestri del Lavoro 51 · area commerciale Gran Fiume", d: { it: "La più grande offerta multisala appena fuori città: 9 sale con poltrone reclinabili per le grandi uscite commerciali.", en: "The largest multiplex offer just outside the city: 9 screens with reclining seats for the big commercial releases." } },
  { n: "Auditorium Aldo Moro", k: { it: "Cordenons · auditorium", en: "Cordenons · auditorium" }, a: "Via Traversagna 4", d: { it: "Nel comune confinante di Cordenons, ospita periodicamente rassegne cinematografiche ed eventi culturali.", en: "In the neighbouring municipality of Cordenons, it periodically hosts film series and cultural events." } }
];
const __CF_FESTS = ['''
rep("const __CF_FESTS = [", SALE, "sale array")

IT = ('saleT: "I cinema di Pordenone e immediate vicinanze", saleSub: "Dove vedere un film in città e appena fuori.", '
      'saleP1: "A Pordenone città il punto di riferimento principale è Cinemazero (Piazza Maestri del Lavoro, 3), situato in centro e dedicato a prime visioni, cinema d\'essai, rassegne e festival internazionali. Per una programmazione di quartiere attenta anche a famiglie e bambini c\'è il Nuovo Cinema Don Bosco (Viale Michelangelo Grigoletti, 5). A questi si affiancano in estate le proiezioni all\'aperto presso l\'Arena Chiostro di San Francesco (Piazza della Motta), mentre lo storico Capitol (Via G. Mazzini, 60) è oggi riconvertito a spazio per concerti ed eventi.", '
      'saleP2: "Spostandosi appena fuori città, l\'offerta multisala più grande si trova a Fiume Veneto con il Notorious Cinemas (Via Maestri del Lavoro, 51, presso l\'area commerciale Gran Fiume), dotato di 9 sale e poltrone reclinabili per le grandi uscite commerciali. Infine, nel comune confinante di Cordenons, l\'Auditorium Aldo Moro (Via Traversagna, 4) ospita periodicamente rassegne cinematografiche ed eventi culturali.", ')
EN = ('saleT: "Cinemas in Pordenone and nearby", saleSub: "Where to watch a film in the city and just outside it.", '
      'saleP1: "In Pordenone itself the main reference point is Cinemazero (Piazza Maestri del Lavoro 3), in the centre, devoted to first-run films, arthouse cinema, film series and international festivals. For a neighbourhood programme that also looks after families and children there is the Nuovo Cinema Don Bosco (Viale Michelangelo Grigoletti 5). In summer they are joined by open-air screenings at the Arena Chiostro di San Francesco (Piazza della Motta), while the historic Capitol (Via G. Mazzini 60) has now been converted into a venue for concerts and events.", '
      'saleP2: "Just outside the city, the largest multiplex offer is in Fiume Veneto with Notorious Cinemas (Via Maestri del Lavoro 51, in the Gran Fiume shopping area), with 9 screens and reclining seats for the big commercial releases. Finally, in the neighbouring municipality of Cordenons, the Auditorium Aldo Moro (Via Traversagna 4) periodically hosts film series and cultural events.", ')
rep('cinT: "Le sale e gli archivi", ', IT + 'cinT: "Le sale e gli archivi", ', "it txt")
rep('cinT: "Cinemas and archives", ', EN + 'cinT: "Cinemas and archives", ', "en txt")
rep('    : sec("cinema", T.cinT, T.cinSub, cards(__CF_CINEMA))',
    '    : sec("sale", T.saleT, T.saleSub, `<p class="atl-p" style="max-width:46rem">${__atlEsc(T.saleP1)}</p><p class="atl-p" style="max-width:46rem">${__atlEsc(T.saleP2)}</p>` + cards(__CF_SALE)) + sec("cinema", T.cinT, T.cinSub, cards(__CF_CINEMA))', "body")
rep('const __BUILD_ID = "1796193004";', 'const __BUILD_ID = "1796194005";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
