// ==== Pagina "Download": foto 9:16 per cellulare (MNC Software Development) ====
// Sorgente: tools/download-page.js; immagini da assets/site/download (tools/make_download_images.py, make_posters.py, make_logo.py), servite dal KV.
const __DL_SLUG = "download";
const __DL_PHOTOS = [
  // [file, it, en, de, sl]
  ["natale-arco", "Natale: l’arco di luci", "Christmas: the arch of lights", "Weihnachten: der Lichterbogen", "Božič: lok luči"],
  ["portici-luci", "I portici illuminati", "The arcades lit up", "Die beleuchteten Lauben", "Osvetljene arkade"],
  ["galleria-biciclette", "La galleria delle biciclette", "The bicycle arcade", "Die Fahrradpassage", "Kolesarska pasaža"],
  ["palazzo-orologio", "Il Palazzo Comunale e l’orologio", "The Town Hall and its clock", "Das Rathaus und seine Uhr", "Mestna hiša z uro"],
  ["san-marco-noncello", "San Marco oltre il Noncello", "St Mark’s beyond the Noncello", "San Marco jenseits des Noncello", "Sv. Marko onkraj Noncella"],
  ["borgo-meduna", "Pordenone, Borgo Meduna", "Pordenone, Borgo Meduna", "Pordenone, Borgo Meduna", "Pordenone, Borgo Meduna"],
  ["santissima", "La chiesa della Santissima", "The church of the Santissima", "Die Kirche Santissima", "Cerkev Santissima"],
  ["murale-re-bianco", "Il Re Bianco, murale di Davide Toffolo", "The White King, mural by Davide Toffolo", "Der Weiße König, Wandbild von Davide Toffolo", "Beli kralj, poslikava Davida Toffola"],
  ["piazzetta-colore", "Piazzetta di Contrada Maggiore", "Little square in Contrada Maggiore", "Kleiner Platz an der Contrada Maggiore", "Trg v Contradi Maggiore"],
  ["piazzetta-bn", "La casa rossa, in bianco e nero", "The red house, black and white", "Das rote Haus in Schwarzweiß", "Rdeča hiša v črno-beli"],
  ["portici-affrescati", "Portici e facciate affrescate", "Arcades and frescoed façades", "Lauben und bemalte Fassaden", "Arkade in poslikane fasade"],
  ["palazzo-comunale-colore", "Verso il Palazzo Comunale", "Towards the Town Hall", "Blick zum Rathaus", "Proti mestni hiši"],
  ["palazzo-comunale-bn", "Palazzo Comunale in bianco e nero", "Town Hall, black and white", "Rathaus in Schwarzweiß", "Mestna hiša v črno-beli"],
  ["campanile-municipio", "Le torri del Palazzo Comunale", "The Town Hall turrets", "Die Türme des Rathauses", "Stolpiči mestne hiše"],
  ["concattedrale-san-marco", "Concattedrale di San Marco", "St Mark’s Co-cathedral", "Konkathedrale San Marco", "Konkatedrala sv. Marka"],
  ["campanile-san-marco", "Campanile di San Marco", "St Mark’s bell tower", "Campanile von San Marco", "Zvonik sv. Marka"],
  ["duomo-campanile", "Duomo e campanile: manifesto", "Cathedral and bell tower poster", "Plakat mit Dom und Campanile", "Plakat s stolnico in zvonikom"],
  ["contrada-maggiore", "Contrada Maggiore: manifesto", "Contrada Maggiore poster", "Plakat Contrada Maggiore", "Plakat Contrada Maggiore"],
  ["fontana-leoni", "La fontana dei leoni", "The lion fountain", "Der Löwenbrunnen", "Levji vodnjak"],
  ["auto-epoca-miro", "Auto d’epoca e la mostra di Miró", "Classic car and the Miró exhibition", "Oldtimer und Miró-Ausstellung", "Starodobnik in Mirójeva razstava"],
  ["stemma-affrescato", "Lo stemma della città affrescato", "The city’s frescoed coat of arms", "Das gemalte Stadtwappen", "Poslikani mestni grb"],
  ["stemma-dettaglio", "Stemma, il dettaglio", "Coat of arms, detail", "Stadtwappen, Detail", "Grb, podrobnost"],
  ["casa-rossa-busetto", "La casa della Porta Trevigiana", "The house of the Trevigiana Gate", "Das Haus am Trevisaner Tor", "Hiša pri Trevisanskih vratih"],
  ["targa-porta-trevigiana", "La targa per Ettore Busetto", "The plaque to Ettore Busetto", "Gedenktafel für Ettore Busetto", "Plošča Ettoreju Busettu"],
  ["palazzo-1911", "Il palazzo del 1911", "The 1911 building", "Das Haus von 1911", "Palača iz leta 1911"],
  ["selciato", "Il selciato in porfido", "Porphyry cobblestones", "Porphyrpflaster", "Tlak iz porfirja"],
  ["cantieri", "Gru e cantieri", "Cranes and building sites", "Kräne und Baustellen", "Žerjavi in gradbišča"],
  ["piazza-luna-notte", "Piazza di notte con la luna", "Square at night under the moon", "Platz bei Nacht mit Mond", "Trg ponoči z luno"],
  ["murale-gru", "Murale con le gru", "Mural with cranes", "Wandbild mit Kranichen", "Poslikava z žerjavi"],
  ["palazzo-travertino", "Palazzo in travertino", "Travertine building", "Travertin-Gebäude", "Zgradba iz travertina"],
  ["teatro-verdi-notte", "Il Teatro Verdi di notte", "Teatro Verdi at night", "Teatro Verdi bei Nacht", "Teatro Verdi ponoči"],
  ["hotel-moderno-notte", "L’Hotel Moderno di notte", "Hotel Moderno at night", "Hotel Moderno bei Nacht", "Hotel Moderno ponoči"],
  ["portale-ferro-battuto", "Il portale in ferro battuto", "The wrought-iron gateway", "Das schmiedeeiserne Tor", "Portal iz kovanega železa"],
  ["pomodori-mercato", "Pomodori e verdure", "Tomatoes and vegetables", "Tomaten und Gemüse", "Paradižniki in zelenjava"],
  ["palazzo-comunale-sera", "Palazzo Comunale al crepuscolo", "Town Hall at dusk", "Rathaus in der Dämmerung", "Mestna hiša ob mraku"],
  ["palazzo-san-gregorio", "Palazzo San Gregorio a Natale", "Palazzo San Gregorio at Christmas", "Palazzo San Gregorio zu Weihnachten", "Palazzo San Gregorio ob božiču"],
  ["museo-civico", "Museo Civico d’Arte, Palazzo Ricchieri", "Civic Art Museum, Palazzo Ricchieri", "Städtisches Kunstmuseum, Palazzo Ricchieri", "Mestni umetnostni muzej, Palazzo Ricchieri"],
  ["archi-mattone-uno", "Archi in mattoni (1)", "Brick arches (1)", "Backsteinbögen (1)", "Opečni loki (1)"],
  ["archi-mattone-due", "Archi in mattoni (2)", "Brick arches (2)", "Backsteinbögen (2)", "Opečni loki (2)"],
  ["san-marco-luci", "San Marco e le luci di Natale", "St Mark’s and the Christmas lights", "San Marco und die Weihnachtslichter", "Sv. Marko in božične lučke"],
  ["fontana-getto", "Il getto della fontana", "The fountain’s spout", "Der Wasserstrahl des Brunnens", "Curek vodnjaka"],
  ["statua-pilastro", "Statua sul pilastro", "Statue on the pillar", "Statue auf dem Pfeiler", "Kip na stebru"],
  ["statua-tramonto", "Statua al tramonto", "Statue at sunset", "Statue bei Sonnenuntergang", "Kip ob sončnem zahodu"],
  ["torre-tramonto", "La torre al tramonto", "The tower at sunset", "Der Turm bei Sonnenuntergang", "Stolp ob sončnem zahodu"],
  ["strada-tramonto", "Il viale al tramonto", "The avenue at sunset", "Die Allee bei Sonnenuntergang", "Drevored ob sončnem zahodu"],
  ["peratoner-interno-rosso", "Pasticceria Peratoner, l’interno rosso", "Pasticceria Peratoner, the red interior", "Pasticceria Peratoner, der rote Innenraum", "Slaščičarna Peratoner, rdeča notranjost"],
  ["leone-ghirlande", "Il leone e le ghirlande", "The lion and the garlands", "Der Löwe und die Girlanden", "Lev in girlande"],
  ["cassa-di-risparmio", "Cassa di Risparmio, l’angolo curvo", "Cassa di Risparmio, the curved corner", "Cassa di Risparmio, die gerundete Ecke", "Cassa di Risparmio, zaobljeni vogal"],
  ["portici-panchina", "La panchina sotto i portici", "The bench under the arcades", "Die Bank unter den Lauben", "Klop pod arkadami"],
  ["campanile-mattoni", "Campanile in mattoni", "Brick bell tower", "Backstein-Glockenturm", "Opečni zvonik"],
  ["san-marco-cielo-uno", "San Marco: campanile e facciata (1)", "St Mark’s: bell tower and façade (1)", "San Marco: Campanile und Fassade (1)", "Sv. Marko: zvonik in pročelje (1)"],
  ["san-marco-cielo-due", "San Marco: campanile e facciata (2)", "St Mark’s: bell tower and façade (2)", "San Marco: Campanile und Fassade (2)", "Sv. Marko: zvonik in pročelje (2)"],
  ["fiume-inverno", "Il fiume in inverno", "The river in winter", "Der Fluss im Winter", "Reka pozimi"],
  ["ponte-bagnato", "Il ponte dopo la pioggia", "The bridge after the rain", "Die Brücke nach dem Regen", "Most po dežju"],
  ["viole-acqua", "Viole del pensiero sull’acqua", "Pansies by the water", "Stiefmütterchen am Wasser", "Mačehe ob vodi"],
  ["gabbiano-riviera", "Il gabbiano sulla Riviera", "The gull on the Riviera", "Die Möwe an der Riviera", "Galeb na Rivieri"]
];
const __DL_TXT = {
  it: { title: "Foto, poster e canzone da scaricare", desc: "Foto e poster tipografici di Pordenone e il testo della canzone Pordenone Nostra, in formato 9:16 da scaricare gratis.", lead: "Pordenone sullo schermo del tuo telefono: immagini in formato 9:16.", hint: "Tocca «Scarica». Su iPhone, per salvare in Foto: apri l’immagine, tienila premuta e scegli «Salva in Foto».", get: "Scarica", open: "Apri l’immagine", lic: "Per uso personale." },
  en: { title: "Photos, posters and song to download", desc: "Photos and typographic posters of Pordenone and the lyrics of the song Pordenone Nostra, in 9:16 format, free to download.", lead: "Pordenone on your phone screen: 9:16 images.", hint: "Tap “Download”. On iPhone, to save to Photos: open the image, press and hold it and choose “Save to Photos”.", get: "Download", open: "Open the image", lic: "For personal use." },
  de: { title: "Fotos, Poster und Lied zum Herunterladen", desc: "Fotos und typografische Poster von Pordenone und der Text des Liedes Pordenone Nostra im Format 9:16, kostenlos.", lead: "Pordenone auf dem Handybildschirm: Bilder im Format 9:16.", hint: "Tippen Sie auf „Herunterladen“. Auf dem iPhone: Bild öffnen, gedrückt halten und „Zu Fotos hinzufügen“ wählen.", get: "Herunterladen", open: "Bild öffnen", lic: "Zur persönlichen Nutzung." },
  sl: { title: "Fotografije, plakati in pesem za prenos", desc: "Fotografije in tipografski plakati Pordenona ter besedilo pesmi Pordenone Nostra v formatu 9:16, brezplačno.", lead: "Pordenone na zaslonu vašega telefona: slike v formatu 9:16.", hint: "Tapnite »Prenesi«. Na iPhonu za shranjevanje med fotografije: odprite sliko, jo pridržite in izberite »Shrani med fotografije«.", get: "Prenesi", open: "Odpri sliko", lic: "Za osebno uporabo." }
};
// Poster tipografici vettoriali (tools/make_posters.py): [file, titolo, testo nel poster, per l'alternativa testuale]
const __DL_POSTERS = [
  ["portus-naonis", "Portus Naonis", "PORTUS NAONIS, il porto sul Noncello"],
  ["noncello", "Noncello", "NONCELLO, il fiume di Pordenone"],
  ["sillabe", "Por·de·no·ne", "PORDENONE scomposta in sillabe, Friuli Venezia Giulia"],
  ["portici", "Sotto i portici", "Sotto i PORTICI di Corso Vittorio Emanuele II: passeggiare, guardare, sostare"],
  ["citta-dipinta", "La città dipinta", "La città DIPINTA: facciate affrescate nel centro storico di Pordenone"],
  ["campanile", "Campanile di parole", "Il campanile di San Marco composto con le parole della città"],
  ["pordenone-2027", "Pordenone 2027", "PORDENONE 2027, Capitale italiana della cultura"],
  ["il-pordenone", "Il Pordenone", "Il Pordenone, pittore: Giovanni Antonio de’ Sacchis, 1483/1484–1539"],
  ["mandi", "Mandi", "MANDI, ciao e arrivederci in friulano, da Pordenone"],
  ["teatro-verdi", "Teatro Verdi", "Teatro VERDI: sipario su Pordenone"]
];
const __DL_PTXT = {
  it: ["Poster tipografici", "Grafiche vettoriali su Pordenone in formato 9:16: JPG per il telefono, SVG per stampare a qualsiasi misura.", "SVG vettoriale"],
  en: ["Typographic posters", "Vector artwork about Pordenone in 9:16 format: JPG for your phone, SVG to print at any size. Text in Italian.", "Vector SVG"],
  de: ["Typografische Poster", "Vektorgrafiken über Pordenone im Format 9:16: JPG für das Handy, SVG zum Drucken in jeder Größe. Text auf Italienisch.", "Vektor-SVG"],
  sl: ["Tipografski plakati", "Vektorske grafike o Pordenonu v formatu 9:16: JPG za telefon, SVG za tisk v poljubni velikosti. Besedilo je v italijanščini.", "Vektorski SVG"]
};
function __dlPosters(lang) {
  const P = __DL_PTXT[lang] || __DL_PTXT.en, T = __DL_TXT[lang] || __DL_TXT.en, x = __atlEsc;
  const items = __DL_POSTERS.map(([slug, name, alt]) => {
    const base = "/download/poster-" + slug, n = x(name);
    return `<li><a href="${base}.jpg" aria-label="${x(T.open)}: ${n}"><img src="${base}.thumb.jpg" alt="${x(alt)}" width="360" height="640" loading="lazy" decoding="async"></a><h3 lang="it">${n}</h3><a class="dl-get" href="${base}.jpg" download="pordenone-poster-${slug}.jpg" aria-label="${x(T.get)}: ${n} (JPG)">${x(T.get)}</a><a class="dl-get" href="${base}.svg" download="pordenone-poster-${slug}.svg" aria-label="${x(P[2])}: ${n}">${x(P[2])}</a></li>`;
  }).join("");
  return `<h2 class="dl-photos">${x(P[0])}</h2><p>${x(P[1])}</p><ul class="dl-grid">${items}</ul>`;
}
// Poster tipografici, ASCII e pixel art in 9:16 e A4 (tools/make_wallpapers_2026.py): [file, titolo, alternativa testuale]
const __DL_ART = [
  ["peratoner", "Peratoner", "La pasticceria Peratoner di Pordenone: vetrina sotto i portici, croissant con sigillo rosso e vetrina di Natale"],
  ["sillabario", "Sillabario", "La parola PORDENONE ripetuta sette volte: Portus Naonis, il porto sul Noncello"],
  ["quadrante", "Quadrante", "I nomi della città disposti come il quadrante di un orologio"],
  ["ascii-san-marco", "ASCII · San Marco", "Il campanile di San Marco composto con le lettere di Pordenone"],
  ["ascii-palazzo", "ASCII · Il Palazzo", "Il Palazzo Comunale composto con le lettere di Pordenone"],
  ["pixel-santissima", "Pixel art · La Santissima", "La chiesa della Santissima in pixel art"],
  ["pixel-natale", "Pixel art · Natale 2026", "L’arco di luci di Natale in pixel art"]
];
const __DL_ATXT = {
  it: ["Poster da stampare", "Tipografici, fotografici, ASCII e pixel art, in formato telefono (9:16) e A4."],
  en: ["Posters to print", "Typographic, photo, ASCII and pixel art, in phone (9:16) and A4 size."],
  de: ["Poster zum Drucken", "Typografie, Foto, ASCII und Pixel-Art im Handyformat (9:16) und in A4."],
  sl: ["Plakati za tisk", "Tipografija, fotografije, ASCII in pikselska umetnost v formatu za telefon (9:16) in A4."]
};
function __dlArt(lang) {
  const A = __DL_ATXT[lang] || __DL_ATXT.en, T = __DL_TXT[lang] || __DL_TXT.en, x = __atlEsc;
  const items = __DL_ART.map(([slug, name, alt]) => {
    const base = "/download/art-" + slug, n = x(name);
    const get = (s, label) => `<a class="dl-get" href="${base}${s}.jpg" download="pordenone-${slug}${s}.jpg" aria-label="${x(T.get)} ${label}: ${n}">${x(T.get)} ${label}</a>`;
    return `<li><a href="${base}.jpg" aria-label="${x(T.open)}: ${n}"><img src="${base}.thumb.jpg" alt="${x(alt)}" width="360" height="640" loading="lazy" decoding="async"></a><h3 lang="it">${n}</h3>${get("", "9:16")}${get("-a4", "A4")}</li>`;
  }).join("");
  return `<h2 class="dl-photos">${x(A[0])}</h2><p>${x(A[1])}</p><ul class="dl-grid">${items}</ul>`;
}
// Logo PCE in verticale (tools/make_logo.py): [file, altezza, formato, colore it/en/de/sl]
const __DL_LOGOS = [
  ["storia-blu", 1920, "9:16", "blu notte", "midnight blue", "Nachtblau", "nočno modra"],
  ["storia-avorio", 1920, "9:16", "avorio", "ivory", "Elfenbein", "slonokoščena"],
  ["storia-olivo", 1920, "9:16", "olivo", "olive", "Oliv", "olivna"],
  ["post-blu", 1350, "4:5", "blu notte", "midnight blue", "Nachtblau", "nočno modra"],
  ["post-avorio", 1350, "4:5", "avorio", "ivory", "Elfenbein", "slonokoščena"],
  ["post-olivo", 1350, "4:5", "olivo", "olive", "Oliv", "olivna"]
];
const __DL_LTXT = {
  it: ["Il logo PCE in verticale", "Il campanile di San Marco e il porfido della piazza diventano la P di PCE: sfondi 9:16 per telefono e storie, 4:5 per i post.", "Logo PCE", "Logo PCE con il campanile di San Marco, Pordenone City Experience e indirizzo del sito, fondo"],
  en: ["The PCE logo, vertical", "St Mark’s bell tower and the porphyry paving of the square form the P of PCE: 9:16 for phone wallpapers and stories, 4:5 for posts.", "PCE logo", "PCE logo with St Mark’s bell tower, Pordenone City Experience and the web address, background"],
  de: ["Das PCE-Logo im Hochformat", "Der Campanile von San Marco und das Porphyrpflaster des Platzes bilden das P von PCE: 9:16 für Handy und Storys, 4:5 für Beiträge.", "PCE-Logo", "PCE-Logo mit dem Campanile von San Marco, Pordenone City Experience und Webadresse, Hintergrund"],
  sl: ["Logotip PCE v pokončni obliki", "Zvonik sv. Marka in porfirni tlak trga tvorita črko P v PCE: 9:16 za telefon in zgodbe, 4:5 za objave.", "Logotip PCE", "Logotip PCE z zvonikom sv. Marka, napisom Pordenone City Experience in spletnim naslovom, ozadje"]
};
function __dlLogos(lang) {
  const L = __DL_LTXT[lang] || __DL_LTXT.en, T = __DL_TXT[lang] || __DL_TXT.en, i = Math.max(1, ["it", "en", "de", "sl"].indexOf(lang) + 1) + 2, x = __atlEsc;
  const items = __DL_LOGOS.map((p) => {
    const base = "/download/logo-" + p[0], n = x(`${L[2]} ${p[2]}, ${p[i]}`);
    return `<li><a href="${base}.jpg" aria-label="${x(T.open)}: ${n}"><img${p[1] === 1350 ? ' class="dl-45"' : ""} src="${base}.thumb.jpg" alt="${x(L[3] + ": " + p[i])}" width="360" height="${p[1] / 3}" loading="lazy" decoding="async"></a><h3>${n}</h3><a class="dl-get" href="${base}.jpg" download="pordenone-logo-${p[0]}.jpg" aria-label="${x(T.get)} ${p[2]}: ${n}">${x(T.get)} ${p[2]}</a></li>`;
  }).join("");
  return `<section aria-labelledby="dl-logo"><h2 id="dl-logo" class="dl-photos">${x(L[0])}</h2><p>${x(L[1])}</p><ul class="dl-grid">${items}</ul></section>`;
}
const __DL_VIDEO = "_OgSNy7hdZs";
const __DL_LYRICS = [["Sotto l’arco il Noncello scorre lento", "Col Meduna che abbraccia la città", "La corona pedemontana veglia", "Su una terra che non si fermerà", "Rosso, giallo dorato, bianco e azzurro", "Nei colori che brillano quassù", "La corona turrita d’oro splende", "Tra la quercia e l’alloro di virtù"], ["I suoi palazzi iconici e gli scorci storici", "E la porta è sempre aperta a chi verrà", "Un approdo sicuro e accogliente", "Per chi cerca futuro e dignità"], ["Canta forte la nostra Pordenone", "Nel retaggio friulano che ci dà", "Tra altruismo, coraggio e passione", "E una grande generosità", "Vivi a pieno la nostra Pordenone", "Tra territorio, lavoro e cultura", "Sulla strada dell’innovazione", "Per costruire una casa sicura"], ["Dalla terra con l’anima contadina", "Alle mani operaie del mattin", "Spinge forte lo slancio industriale", "Con lo studio accademico vicin", "Imprenditori e commercianti uniti", "Fanno vivo il respiro della via", "Tutti insieme a costruire il domani", "Nella forza di questa armonia"], ["Voci unite tra il fiume e la montagna", "Da ogni piazza risuona un solo sì", "Una mano che accoglie e accompagna", "Dal passato al più luminoso dì"], ["Canta forte la nostra Pordenone", "Nel retaggio friulano che ci dà", "Tra altruismo, coraggio e passione", "E una grande generosità", "Vivi a pieno la nostra Pordenone", "Tra territorio, lavoro e cultura", "Sulla strada dell’innovazione", "Per costruire una casa sicura"]];
const __DL_SONG = {"it": {"sh": "La canzone", "sp": "Il testo in formato 9:16, da leggere e scaricare; sotto, il video da ascoltare.", "sa": "Pergamena con il testo della canzone Pordenone Nostra; il testo completo è qui sotto", "sg": "Scarica il testo", "play": "Riproduci il video", "yt": "Guarda su YouTube", "ly": "Testo della canzone", "ph": "Le foto"}, "en": {"sh": "The song", "sp": "The lyrics in 9:16 format, to read and download; below, the video to listen to. Lyrics in Italian.", "sa": "Parchment with the lyrics of the song Pordenone Nostra; full text below", "sg": "Download the lyrics", "play": "Play the video", "yt": "Watch on YouTube", "ly": "Song lyrics (Italian)", "ph": "The photos"}, "de": {"sh": "Das Lied", "sp": "Der Text im Format 9:16 zum Lesen und Herunterladen; darunter das Video zum Anhören. Liedtext auf Italienisch.", "sa": "Pergament mit dem Text des Liedes Pordenone Nostra; vollständiger Text darunter", "sg": "Liedtext herunterladen", "play": "Video abspielen", "yt": "Auf YouTube ansehen", "ly": "Liedtext (Italienisch)", "ph": "Die Fotos"}, "sl": {"sh": "Pesem", "sp": "Besedilo v formatu 9:16 za branje in prenos; spodaj videoposnetek za poslušanje. Besedilo je v italijanščini.", "sa": "Pergament z besedilom pesmi Pordenone Nostra; celotno besedilo je spodaj", "sg": "Prenesi besedilo", "play": "Predvajaj video", "yt": "Poglej na YouTubu", "ly": "Besedilo pesmi (italijanščina)", "ph": "Fotografije"}};
// Player "al clic": nessuna connessione a YouTube finché non si preme il tasto.
const __DL_PLAY = `<script>document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest(".dl-play");if(!b)return;var f=document.createElement("iframe");f.src="https://www.youtube-nocookie.com/embed/"+encodeURIComponent(b.dataset.video)+"?autoplay=1&rel=0";f.title=b.dataset.title;f.allow="autoplay; encrypted-media; picture-in-picture; fullscreen";f.referrerPolicy="strict-origin-when-cross-origin";b.replaceWith(f);f.focus()})</script>`;
function __dlSong(lang) {
  const S = __DL_SONG[lang] || __DL_SONG.en, x = __atlEsc, src = "/download/pordenone-nostra.jpg", id = __DL_VIDEO;
  const text = __DL_LYRICS.map((v) => "<p>" + v.map(x).join("<br>") + "</p>").join("");
  return `<section class="dl-song" aria-labelledby="dl-song"><h2 id="dl-song">${x(S.sh)}: <span lang="it">Pordenone Nostra</span></h2><p>${x(S.sp)}</p><a class="dl-poster" href="${src}"><img src="${src}" alt="${x(S.sa)}" width="756" height="1344" decoding="async"></a><a class="dl-get" href="${src}" download="pordenone-nostra-testo.jpg">${x(S.sg)}</a><div class="dl-player"><button type="button" class="dl-play" data-video="${id}" data-title="Pordenone Nostra" aria-label="${x(S.play)}: Pordenone Nostra"><img src="/img/yt/${id}.jpg" alt="" width="480" height="360" loading="lazy" decoding="async"><span aria-hidden="true">▶</span></button></div><p><a class="dl-link" href="https://youtu.be/${id}" rel="noopener noreferrer">${x(S.yt)}: <span lang="it">Pordenone Nostra</span></a></p><details><summary>${x(S.ly)}</summary><div lang="it">${text}</div></details></section>`;
}
const __DL_VIDS = [["video-bianco-nero", "pordenone-bianco-e-nero", "Pordenone in bianco e nero", {"it": ["Video verticale 9:16 di 4 secondi, in bianco e nero e senza audio: una fontana a testa di leone e la facciata del Duomo.", "Scarica il video (MP4)", "Pordenone in bianco e nero: video, una fontana a testa di leone e la facciata del Duomo"], "en": ["Vertical 9:16 video, 4 seconds, black and white, no sound: a lion-head fountain and the façade of the cathedral.", "Download the video (MP4)", "Pordenone in black and white: video of a lion-head fountain and the cathedral façade"], "de": ["Vertikales 9:16-Video, 4 Sekunden, Schwarzweiß, ohne Ton: ein Brunnen mit Löwenkopf und die Fassade des Doms.", "Video herunterladen (MP4)", "Pordenone in Schwarzweiß: Video eines Brunnens mit Löwenkopf und der Domfassade"], "sl": ["Navpičen videoposnetek 9:16, 4 sekunde, črno-bel, brez zvoka: vodnjak z levjo glavo in pročelje stolnice.", "Prenesi videoposnetek (MP4)", "Pordenone v črno-beli tehniki: videoposnetek vodnjaka z levjo glavo in pročelja stolnice"]}], ["video-fontana-colore", "pordenone-a-colori", "Pordenone a colori", {"it": ["Video verticale 9:16 di 7 secondi, a colori e senza audio: una fontana a testa di leone e i portici illuminati dalle luminarie natalizie.", "Scarica il video (MP4)", "Pordenone a colori: video, una fontana a testa di leone e i portici con le luminarie natalizie"], "en": ["Vertical 9:16 video, 7 seconds, in colour, no sound: a lion-head fountain and the arcades lit by Christmas lights.", "Download the video (MP4)", "Pordenone in colour: video of a lion-head fountain and the arcades with Christmas lights"], "de": ["Vertikales 9:16-Video, 7 Sekunden, in Farbe, ohne Ton: ein Brunnen mit Löwenkopf und die Arkaden im Schein der Weihnachtsbeleuchtung.", "Video herunterladen (MP4)", "Pordenone in Farbe: Video eines Brunnens mit Löwenkopf und der Arkaden mit Weihnachtsbeleuchtung"], "sl": ["Navpičen videoposnetek 9:16, 7 sekund, barven, brez zvoka: vodnjak z levjo glavo in arkade, osvetljene z božičnimi lučkami.", "Prenesi videoposnetek (MP4)", "Pordenone v barvah: videoposnetek vodnjaka z levjo glavo in arkad z božičnimi lučkami"]}], ["video-passeggiata", "pordenone-passeggiata", "Una passeggiata a Pordenone", {"it": ["Video verticale 9:16 di 5 secondi, a colori e senza audio: alberi sul fiume, viole del pensiero, il campanile di San Marco e un viale alberato.", "Scarica il video (MP4)", "Una passeggiata a Pordenone: video, alberi sul fiume, viole del pensiero, il campanile di San Marco e un viale alberato"], "en": ["Vertical 9:16 video, 5 seconds, in colour, no sound: trees by the river, pansies, St Mark’s bell tower and a tree-lined avenue.", "Download the video (MP4)", "A walk in Pordenone: video of trees by the river, pansies, St Mark’s bell tower and a tree-lined avenue"], "de": ["Vertikales 9:16-Video, 5 Sekunden, in Farbe, ohne Ton: Bäume am Fluss, Stiefmütterchen, der Campanile von San Marco und eine Allee.", "Video herunterladen (MP4)", "Ein Spaziergang durch Pordenone: Video mit Bäumen am Fluss, Stiefmütterchen, dem Campanile von San Marco und einer Allee"], "sl": ["Navpičen videoposnetek 9:16, 5 sekund, barven, brez zvoka: drevesa ob reki, mačehe, zvonik sv. Marka in drevored.", "Prenesi videoposnetek (MP4)", "Sprehod po Pordenonu: videoposnetek dreves ob reki, mačeh, zvonika sv. Marka in drevoreda"]}]];
const __DL_VH = {"it": "I video", "en": "The videos", "de": "Die Videos", "sl": "Videoposnetki"};
function __dlVid(lang) {
  const x = __atlEsc;
  const items = __DL_VIDS.map(([key, file, title, tx], i) => {
    const V = tx[lang] || tx.en, src = `/download/${file}.mp4`;
    return `<li><h3 lang="it">${x(title)}</h3><video controls playsinline preload="none" poster="/download/${key}-poster.jpg" width="540" height="960" aria-label="${x(V[2])}" aria-describedby="dl-vid-d${i}"><source src="${src}" type="video/mp4"></video><p id="dl-vid-d${i}">${x(V[0])}</p><a class="dl-get" href="${src}" download="${file}.mp4">${x(V[1])}</a></li>`;
  }).join("");
  return `<section class="dl-vid" aria-labelledby="dl-vid"><h2 id="dl-vid">${x(__DL_VH[lang] || __DL_VH.en)}</h2><ul class="dl-grid dl-vgrid">${items}</ul></section>`;
}
// MP4 dal KV (chiave dl:<nome>); Range obbligatorio per Safari/iOS.
async function __dlVideo(request, env) {
  const path = new URL(request.url).pathname, f = __DL_VIDS.find((v) => path === `/download/${v[1]}.mp4`);
  if (!f || (request.method !== "GET" && request.method !== "HEAD")) return null;
  const buf = await env.EVENTS.get("dl:" + f[0], { type: "arrayBuffer", cacheTtl: 3600 });
  if (!buf) return null;
  const n = buf.byteLength, head = request.method === "HEAD", h = { "content-type": "video/mp4", "accept-ranges": "bytes", "cache-control": "public, max-age=86400", "x-content-type-options": "nosniff" };
  const r = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get("range") || "");
  if (r && (r[1] || r[2])) {
    const a = r[1] === "" ? Math.max(0, n - +r[2]) : +r[1], b = r[1] === "" || r[2] === "" ? n - 1 : Math.min(+r[2], n - 1);
    if (a > b || a >= n) return new Response(null, { status: 416, headers: { ...h, "content-range": `bytes */${n}` } });
    return new Response(head ? null : buf.slice(a, b + 1), { status: 206, headers: { ...h, "content-range": `bytes ${a}-${b}/${n}`, "content-length": String(b - a + 1) } });
  }
  return new Response(head ? null : buf, { headers: { ...h, "content-length": String(n) } });
}
// Libro consultabile da Internet Archive: iframe lazy dentro <details> chiuso, nessuna connessione ad archive.org finché non si apre.
const __DL_BOOK = {
  it: ["Il libro", "La storia della città scritta da Andrea Benedetti, digitalizzata dalla Biblioteca del Seminario di Pordenone e consultabile su Internet Archive.", "Sfoglia il libro", "Apri su Internet Archive"],
  en: ["The book", "The history of the city by Andrea Benedetti, digitised by the Pordenone Seminary Library and available on Internet Archive. Text in Italian.", "Browse the book", "Open on Internet Archive"],
  de: ["Das Buch", "Die Stadtgeschichte von Andrea Benedetti, digitalisiert von der Seminarbibliothek Pordenone und im Internet Archive einsehbar. Text auf Italienisch.", "Im Buch blättern", "Im Internet Archive öffnen"],
  sl: ["Knjiga", "Zgodovina mesta avtorja Andree Benedettija, ki jo je digitalizirala semeniška knjižnica v Pordenonu in je na voljo v Internet Archive. Besedilo je v italijanščini.", "Prelistajte knjigo", "Odpri v Internet Archive"]
};
function __dlBook(lang) {
  const B = __DL_BOOK[lang] || __DL_BOOK.en, x = __atlEsc;
  return `<section class="dl-book" aria-labelledby="dl-book"><h2 id="dl-book">${x(B[0])}: <span lang="it">Storia di Pordenone</span></h2><p>${x(B[1])}</p><details><summary>${x(B[2])}</summary><iframe src="https://archive.org/embed/261455" title="Andrea Benedetti, Storia di Pordenone (Internet Archive)" loading="lazy" allowfullscreen></iframe></details><p><a class="dl-link" href="https://archive.org/details/261455" target="_blank" rel="noopener noreferrer">${x(B[3])}: <span lang="it">Storia di Pordenone</span></a></p></section>`;
}
const __DL_STYLE = `
.dl-book{margin-top:3.5rem}.dl-book iframe{display:block;width:100%;height:min(80vh,40rem);border:1px solid rgba(227,180,95,.4);margin-top:.75rem;background:#fff}
.dl-song{max-width:26rem;margin-top:2.5rem}.dl-poster img{display:block;width:100%;height:auto;margin:1.25rem 0 .75rem;border:1px solid rgba(227,180,95,.4)}
.dl-player{margin-top:1.25rem;aspect-ratio:16/9;background:#000}.dl-player iframe,.dl-play{width:100%;height:100%;border:0;padding:0}.dl-play{position:relative;cursor:pointer;background:#000}.dl-play img{width:100%;height:100%;object-fit:cover}
.dl-play span{position:absolute;inset:0;margin:auto;width:3.5rem;height:3.5rem;display:grid;place-items:center;border-radius:99px;background:#0f213d;color:#f4f1ea;border:2px solid #e3b45f;font-size:1.25rem}
.dl-vid{margin-top:2.5rem}.dl-vid .dl-vgrid{grid-template-columns:repeat(auto-fill,minmax(min(100%,16rem),1fr))}.dl-vid li{min-width:0}.dl-vid h3,.dl-vid p,.dl-vid .dl-get{overflow-wrap:anywhere}.dl-vid video{display:block;width:100%;height:auto;aspect-ratio:9/16;background:#000;border:1px solid rgba(227,180,95,.4);margin:1.25rem 0 .75rem}.dl-link{color:#e3b45f}.dl details{margin-top:1.25rem}.dl summary{cursor:pointer;min-height:2.75rem}.dl .dl-photos{margin-top:3.5rem}
.dl h3{font-family:var(--font-display,Georgia,serif);font-weight:400;font-size:1.05rem;line-height:1.1;margin:0;flex:1}
.dl{background:#0f213d;color:#f4f1ea}.dl a:focus-visible,.dl button:focus-visible,.dl summary:focus-visible{outline:3px solid #e3b45f;outline-offset:3px}
.dl-w{width:min(100% - 2rem,76rem);margin-inline:auto;padding:clamp(2.5rem,7vw,5rem) 0}
.dl h1,.dl h2{font-family:var(--font-display,Georgia,serif);font-weight:400;line-height:1.1;margin:0}.dl h1{font-size:clamp(2.4rem,7vw,4.5rem)}.dl h2{font-size:clamp(1.6rem,4vw,2.25rem)}
.dl p{line-height:1.6;margin:1rem 0 0;max-width:40rem}.dl-hint{color:#d7dbe2;font-size:.95rem}
.dl-grid{list-style:none;margin:2.5rem 0 0;padding:0;display:grid;gap:1.25rem;grid-template-columns:repeat(auto-fill,minmax(min(100%,10rem),1fr))}
.dl-grid li{display:flex;flex-direction:column;gap:.6rem}
.dl-grid img{display:block;width:100%;height:auto;aspect-ratio:9/16;border:1px solid rgba(227,180,95,.4)}
.dl-grid img.dl-45{aspect-ratio:4/5}
.dl-get{display:flex;align-items:center;justify-content:center;min-height:2.75rem;border:1px solid #e3b45f;border-radius:2px;color:#f4f1ea;text-decoration:none}.dl-get:hover{background:#e3b45f;color:#0f213d}
`;
function __dlMain(lang) {
  const T = __DL_TXT[lang] || __DL_TXT.en, i = Math.max(1, ["it", "en", "de", "sl"].indexOf(lang) + 1), x = __atlEsc;
  const items = __DL_PHOTOS.map((p) => {
    const src = "/download/" + p[0] + ".jpg", name = x(p[i]);
    return `<li><a href="${src}" aria-label="${x(T.open)}: ${name}"><img src="/download/${p[0]}.thumb.jpg" alt="${name}" width="360" height="640" loading="lazy" decoding="async"></a><h3>${name}</h3><a class="dl-get" href="${src}" download="pordenone-${p[0]}.jpg" aria-label="${x(T.get)}: ${name}">${x(T.get)}</a></li>`;
  }).join("");
  return `<main id="main" class="flex-1 dl"><style>${__DL_STYLE}</style><div class="dl-w"><h1>${x(T.title)}</h1><p>${x(T.lead)}</p><p class="dl-hint">${x(T.hint)} ${x(T.lic)}</p>${__dlSong(lang)}${__dlBook(lang)}${__dlLogos(lang)}${__dlVid(lang)}${__dlPosters(lang)}${__dlArt(lang)}<h2 class="dl-photos">${x((__DL_SONG[lang] || __DL_SONG.en).ph)}</h2><ul class="dl-grid">${items}</ul></div>${__DL_PLAY}</main>`;
}
// Le immagini stanno nel KV (chiavi dl:<nome>, tools/upload_download_kv.py); si leggono solo nomi noti.
const __DL_NAMES = new Set(["pordenone-nostra", ...__DL_VIDS.map((v) => v[0] + "-poster"), ...__DL_PHOTOS.map((p) => p[0]), ...__DL_LOGOS.map((p) => "logo-" + p[0]), ...__DL_POSTERS.map((p) => "poster-" + p[0]), ...__DL_ART.flatMap((p) => ["art-" + p[0], "art-" + p[0] + "-a4"])].flatMap((n) => [n, n + ".thumb"]));
async function __dlImage(pathname, env) {
  const v = /^\/download\/([a-z0-9-]+)\.svg$/.exec(pathname);
  if (v) return Object.hasOwn(__DL_SVG, v[1]) ? new Response(__DL_SVG[v[1]], { headers: { "content-type": "image/svg+xml; charset=utf-8", "content-disposition": "attachment", "content-security-policy": "default-src 'none'; sandbox", "cache-control": "public, max-age=86400", "x-content-type-options": "nosniff" } }) : null;
  const m = /^\/download\/([a-z0-9-]+(?:\.thumb)?)\.jpg$/.exec(pathname);
  if (!m || !__DL_NAMES.has(m[1])) return null;
  const body = await env.EVENTS.get("dl:" + m[1], { type: "stream", cacheTtl: 60 });
  return body && new Response(body, { headers: { "content-type": "image/jpeg", "cache-control": "public, max-age=86400", "x-content-type-options": "nosniff" } });
}
function __dlJsonLd(lang, origin) {
  const T = __DL_TXT[lang] || __DL_TXT.en;
  const li = Math.max(1, ["it", "en", "de", "sl"].indexOf(lang) + 1) + 2, L = __DL_LTXT[lang] || __DL_LTXT.en;
  const img = (file, name, h) => ({ "@type": "ImageObject", name, contentUrl: origin + "/download/" + file + ".jpg", thumbnailUrl: origin + "/download/" + file + ".thumb.jpg", width: file === "pordenone-nostra" ? 756 : 1080, height: h || (file === "pordenone-nostra" ? 1344 : 1920), creditText: "MNC" });
  const list = [img("pordenone-nostra", "Pordenone Nostra"), ...__DL_LOGOS.map((p) => img("logo-" + p[0], L[3] + ": " + p[li], p[1])), ...__DL_POSTERS.map((p) => img("poster-" + p[0], p[2])), ...__DL_ART.map((p) => img("art-" + p[0], p[2])), ...__DL_PHOTOS.map((p) => img(p[0], p[Math.max(1, ["it", "en", "de", "sl"].indexOf(lang) + 1)]))];
  return '<script data-dl type="application/ld+json">' + JSON.stringify({ "@context": "https://schema.org", "@type": "ImageGallery", name: T.title, description: T.desc, inLanguage: lang, url: origin + "/" + lang + "/" + __DL_SLUG, associatedMedia: list }).replace(/</g, "\\u003c") + "</script>";
}
async function __downloadPage(request, ui) {
  const u = new URL(request.url);
  const base = await __atlasResponse(new URL(u.origin + "/" + ui + "/radio"), request);
  if (!base) return null;
  const T = __DL_TXT[ui], url = u.origin + "/" + ui + "/" + __DL_SLUG, x = __atlEsc;
  let h = await base.text();
  h = h.replace(/<main id="main"[\s\S]*?<\/main>/, () => __dlMain(ui))
    .replace(/<title>[\s\S]*?<\/title>/, () => "<title>" + x(T.title) + " | Pordenone City Experience</title>")
    .replace(/<meta name="description" content="[^"]*"\/>/, () => '<meta name="description" content="' + x(T.desc) + '"/>')
    .replace(/<meta property="og:title" content="[^"]*"\/>/, () => '<meta property="og:title" content="' + x(T.title) + '"/>')
    .replace(/<meta property="og:description" content="[^"]*"\/>/, () => '<meta property="og:description" content="' + x(T.desc) + '"/>')
    .replace(/<meta property="og:url" content="[^"]*"\/>/, () => '<meta property="og:url" content="' + url + '"/>')
    .replace(/<link rel="canonical" href="[^"]*"\/>/, () => '<link rel="canonical" href="' + url + '"/>')
    .replace(/<link rel="alternate" hreflang="[^"]*" href="[^"]*"\/>/g, "")
    .replace("</head>", () => ["it", "en", "de", "sl", "x-default"].map((l) => '<link rel="alternate" hreflang="' + l + '" href="' + u.origin + "/" + (l === "x-default" ? "it" : l) + "/" + __DL_SLUG + '"/>').join("") + __dlJsonLd(ui, u.origin) + "</head>")
    .replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/g, "")
    .replace(/(<a hreflang="[^>]*href="\/(?:it|en|de|sl)\/)radio"/g, "$1" + __DL_SLUG + '"');
  const hd = new Headers(base.headers); hd.delete("content-length");
  hd.set("cache-control", "public, max-age=300, s-maxage=900");
  return new Response(request.method === "HEAD" ? null : h, { status: 200, headers: hd });
}
// ==== fine Download ====
