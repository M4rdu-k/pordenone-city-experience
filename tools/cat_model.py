"""Modello delle categorie unificate (eventi + luoghi): colori AA, etichette in 4 lingue, mappature dalle vecchie categorie."""
import colorsys
def _hex(h, s, l):
    r, g, b = colorsys.hls_to_rgb(h / 360, l, s); return "#%02X%02X%02X" % (round(r*255), round(g*255), round(b*255))
def _lum(x):
    c = [int(x[i:i+2], 16)/255 for i in (1, 3, 5)]; c = [v/12.92 if v <= .03928 else ((v+.055)/1.055)**2.4 for v in c]
    return .2126*c[0] + .7152*c[1] + .0722*c[2]
def contrast(a, b):
    x, y = sorted([_lum(a), _lum(b)], reverse=True); return (x+.05)/(y+.05)
# id: (tipo, tonalità, [it,en,de,sl])
CATS = {
 "arte": ("e", 330, ["Arte", "Art", "Kunst", "Umetnost"]),
 "musica": ("e", 265, ["Musica", "Music", "Musik", "Glasba"]),
 "teatro": ("e", 5, ["Teatro", "Theatre", "Theater", "Gledališče"]),
 "cinema": ("e", 215, ["Cinema", "Cinema", "Kino", "Kino"]),
 "auditorium": ("e", 185, ["Auditorium", "Auditorium", "Auditorium", "Avditorij"]),
 "cultura": ("e", 140, ["Cultura", "Culture", "Kultur", "Kultura"]),
 "letteratura": ("e", 45, ["Letteratura", "Literature", "Literatur", "Književnost"]),
 "mostra": ("e", 25, ["Mostra", "Exhibition", "Ausstellung", "Razstava"]),
 "rassegna": ("e", 295, ["Rassegna", "Series", "Reihe", "Cikel"]),
 "annuale": ("e", 95, ["Evento annuale ricorrente", "Annual recurring event", "Jährlich wiederkehrende Veranstaltung", "Vsakoletni ponavljajoči se dogodek"]),
 "fiera": ("e", 168, ["Fiera", "Trade fair", "Messe", "Sejem"]),
 "bar": ("p", 30, ["Bar", "Bar", "Bar", "Bar"]),
 "pub": ("p", 75, ["Pub", "Pub", "Pub", "Pub"]),
 "enoteca": ("p", 350, ["Enoteche e wine bar", "Wine shops and wine bars", "Weinbars und Enotheken", "Vinoteke in vinski bari"]),
 "pasticceria": ("p", 336, ["Pasticceria", "Pastry shop", "Konditorei", "Slaščičarna"]),
 "ristorante": ("p", 0, ["Ristorante", "Restaurant", "Restaurant", "Restavracija"]),
 "locale-storico": ("p", 50, ["Locale storico", "Historic venue", "Historisches Lokal", "Zgodovinski lokal"]),
 "artigianato": ("p", 80, ["Artigianato", "Crafts", "Handwerk", "Obrt"]),
 "associazione": ("p", 272, ["Associazione", "Association", "Verein", "Društvo"]),
 "ente": ("p", 208, ["Ente", "Institution", "Einrichtung", "Ustanova"]),
 "formazione": ("p", 190, ["Ente di formazione", "Training institution", "Bildungseinrichtung", "Izobraževalna ustanova"]),
 "trasporti": ("p", 222, ["Trasporti pubblici", "Public transport", "Öffentlicher Verkehr", "Javni prevoz"]),
 "ritrovo": ("p", 155, ["Luoghi di ritrovo", "Meeting places", "Treffpunkte", "Zbirališča"]),
 "alloggio": ("p", 120, ["Alberghi e strutture ricettive", "Hotels and accommodation", "Hotels und Unterkünfte", "Hoteli in nastanitve"]),
 "parcheggi": ("p", 240, ["Parcheggi", "Parking", "Parkplätze", "Parkirišča"]),
}
def palette():
    out = {}
    for k, (t, h, lab) in CATS.items():
        sat = .18 if k in ("trasporti", "parcheggi") else .62
        solid = _hex(h, sat if sat < .3 else .55, .36); tint = _hex(h, .55, .93); ink = _hex(h, .7 if sat > .3 else .25, .2)
        assert contrast(ink, tint) >= 7, (k, contrast(ink, tint))
        assert contrast(solid, "#FFFFFF") >= 3, (k, contrast(solid, "#FFFFFF"))
        out[k] = {"k": t, "c": solid, "b": tint, "t": ink, "l": dict(zip(["it", "en", "de", "sl"], lab))}
    return out
EV_TOPICS = ["arte", "musica", "teatro", "cinema", "cultura", "letteratura", "mostra", "rassegna", "annuale", "fiera"]  # auditorium: nessun evento al momento
PL_IDS = ["bar", "pasticceria", "ristorante", "locale-storico", "artigianato", "associazione", "ente", "formazione", "trasporti", "ritrovo", "parcheggi"]
PL_MAP = {"museums": "ritrovo", "libraries": "ritrovo", "theatres": "ritrovo", "palaces": "ritrovo", "bookshops": "ritrovo", "culturalCentres": "ritrovo", "landmarks": "ritrovo", "fairs": "ritrovo",
          "associations": "associazione", "schools": "formazione", "restaurants": "ristorante", "pastry": "pasticceria", "transport": "trasporti", "parkingFree": "parcheggi", "parkingPaid": "parcheggi"}
LEGACY_TOPIC = {"exhibitions": "mostra", "music": "musica", "literature": "letteratura", "cinema": "cinema", "theatre": "teatro", "sport": "annuale", "fairs": "fiera", "city": "cultura"}
ART_VENUES = {"galleria-bertoia", "palazzo-ricchieri", "museo-diocesano"}
def new_topic(old, title, venue, rec):
    if old == "fairs": return "fiera"
    if rec: return "annuale"
    if old == "exhibitions": return "arte" if venue in ART_VENUES else "mostra"
    if old == "theatre": return "rassegna" if title.startswith("Happy Kids") else "teatro"
    return LEGACY_TOPIC[old]
