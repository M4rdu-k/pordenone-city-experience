/* Linee urbane di Pordenone con i colori della mappa ufficiale ATAP / TPL FVG (Pordenone Bus Map, aggiornamento 30.05.2023), nella sezione Autobus di Muoversi. */
(function () {
  if (!/^\/(it|en|de|sl)\/transport\/?$/.test(location.pathname)) return;
  var lg = (document.documentElement.lang || "it").slice(0, 2);
  var UI = {
    it: { h: "Linee urbane di Pordenone", line: "Linea", note: "Colori delle linee come nella mappa ufficiale ATAP / TPL FVG (Pordenone Bus Map, aggiornamento del 30.05.2023). Percorsi e linee possono cambiare: fanno fede la pagina ufficiale TPL FVG e gli orari in PDF.", st: "Stazione FS", ho: "Ospedale Civile", at: "Linee ATVO per Pordenone", atn: "Collegamenti dal Veneto: capolinea all'Autostazione di Pordenone (via Oberdan, accanto alla stazione ferroviaria), con fermata anche in viale Dante. Colore delle linee come sul sito ATVO (nero).", stopsl: "Fermate", some: "solo in alcune corse", pdf: "Orario PDF", tix: "Biglietti ATVO", all: "Tutte le linee ATVO", pdfn: "Le fermate in corsivo sono servite solo da alcune corse: controlla l'orario PDF in vigore." },
    en: { h: "Pordenone urban bus lines", line: "Line", note: "Line colours as on the official ATAP / TPL FVG map (Pordenone Bus Map, updated 30.05.2023). Routes and lines may change: the official TPL FVG page and the PDF timetables prevail.", st: "Railway station", ho: "Civil Hospital", at: "ATVO lines to Pordenone", atn: "Connections from the Veneto: terminus at Pordenone bus station (via Oberdan, next to the railway station), with a stop on viale Dante too. Line colour as on the ATVO website (black).", stopsl: "Stops", some: "some trips only", pdf: "PDF timetable", tix: "ATVO tickets", all: "All ATVO lines", pdfn: "Stops in italics are served by some trips only: check the current PDF timetable." },
    de: { h: "Stadtbuslinien von Pordenone", line: "Linie", note: "Linienfarben wie auf dem offiziellen Plan von ATAP / TPL FVG (Pordenone Bus Map, Stand 30.05.2023). Linien und Routen können sich ändern: maßgeblich sind die offizielle TPL-FVG-Seite und die PDF-Fahrpläne.", st: "Bahnhof", ho: "Krankenhaus", at: "ATVO-Linien nach Pordenone", atn: "Verbindungen aus Venetien: Endhaltestelle am Busbahnhof Pordenone (via Oberdan, neben dem Bahnhof), mit Halt auch am Viale Dante. Linienfarbe wie auf der ATVO-Website (schwarz).", stopsl: "Haltestellen", some: "nur bei einzelnen Fahrten", pdf: "Fahrplan als PDF", tix: "ATVO-Tickets", all: "Alle ATVO-Linien", pdfn: "Kursiv gesetzte Haltestellen werden nur von einzelnen Fahrten bedient: siehe den gültigen PDF-Fahrplan." },
    sl: { h: "Mestne avtobusne linije v Pordenonu", line: "Linija", note: "Barve linij kot na uradnem zemljevidu ATAP / TPL FVG (Pordenone Bus Map, posodobljen 30. 5. 2023). Linije in poti se lahko spremenijo: veljata uradna stran TPL FVG in vozni redi v PDF.", st: "Železniška postaja", ho: "Civilna bolnišnica", at: "Linije ATVO do Pordenona", atn: "Povezave iz Benečije: končna postaja na avtobusni postaji v Pordenonu (via Oberdan, poleg železniške postaje), postanek tudi na Viale Dante. Barva linije kot na spletni strani ATVO (črna).", stopsl: "Postaje", some: "samo pri nekaterih vožnjah", pdf: "Vozni red v PDF", tix: "Vozovnice ATVO", all: "Vse linije ATVO", pdfn: "Postaje v ležečem tisku obsluži le del voženj: preverite veljavni vozni red v PDF." }
  };
  var T = UI[lg] || UI.it;
  var L = [
    ["R", "#e3051b", ["CC Meduna", "via Udine", "@ho", "@st", "Villanova"]],
    ["R/", "#a21925", ["viale Venezia (Cadoro)", "@st"]],
    ["2", "#65b32e", ["CC Meduna", "Pasch", "Torre", "via Revedole", "@st"]],
    ["3", "#e0d400", ["Roveredo", "via San Quirino", "@st"]],
    ["4", "#66c1be", ["Cordenons", "via Maestra", "via Interna", "@st"]],
    ["4/", "#5bc5f2", ["Sant'Antonio", "Porcia", "@st"]],
    ["5", "#ed6ea7", ["Cordenons", "via Sclavons", "@st"]],
    ["5/", "#954b97", ["Sant'Antonio", "viale Venezia", "via del Troi", "@st"]],
    ["6", "#ebc372", ["Porcia (via Vietti)", "Rorai Grande", "@st"]],
    ["7", "#2581c4", ["Vallenoncello", "San Gregorio", "via Mestre", "@st"]],
    ["8", "#f59c00", ["Torre", "viale Libertà", "@st", "piazzale Cervignano"]],
    ["9", "#f4aacc", ["Cordenons (via Montello)", "Cittadella della Salute"]],
    ["U", "#9d9e9f", ["CC Meduna", "Università", "@st"]]
  ];

  var A = [
    ["14", "#000000", "Oderzo – Mansuè – Prata – Pordenone", "https://www.atvo.it/assets/bus_routes/014_31.08.26-13.06.27_2.pdf",
      ["Oderzo", "Mansuè", "Fossabiuba", "*Basalghelle", "*Portobuffolè", "Ghirano", "Villanova", "Puja", "Prata", "Vallenoncello", "*Rondover", "*Porcia", "Pordenone (viale Dante)", "Pordenone (Autostazione)"]],
    ["15", "#000000", "Lido di Jesolo – San Donà di Piave – Motta di Livenza – Prata – Pordenone", "https://www.atvo.it/assets/bus_routes/015_10.09.26-13.06.27.pdf",
      ["Lido di Jesolo", "Eraclea", "San Donà di Piave", "Calvecchia", "Ceggia", "*S. Stino di Livenza", "Cessalto", "*Campagna", "Chiarano", "*Motta Ospedale", "Motta di Livenza", "Meduna", "Brische", "Pasiano", "*Cecchini", "*Visinale", "Prata", "*Rondover", "*Porcia", "Vallenoncello", "Pordenone (viale Dante)", "Pordenone (Autostazione)"]]
  ];
  function esc(x) { return String(x).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;"); }
  function ink(hex) {
    var r = parseInt(hex.substr(1, 2), 16) / 255, g = parseInt(hex.substr(3, 2), 16) / 255, b = parseInt(hex.substr(5, 2), 16) / 255;
    function f(c) { return c <= .03928 ? c / 12.92 : Math.pow((c + .055) / 1.055, 2.4); }
    var lum = .2126 * f(r) + .7152 * f(g) + .0722 * f(b);
    return (1.05 / (lum + .05)) > ((lum + .05) / .058) ? "#ffffff" : "#0c1621";
  }
  function stops(a) { return a.map(function (s) { return s === "@st" ? T.st : s === "@ho" ? T.ho : s; }).join(" – "); }
  function build() {
    if (document.getElementById("pce-buslines")) return;
    var sec = document.querySelector('section[aria-labelledby="bus-title"]'); if (!sec) return;
    var head = sec.querySelector(".mb-10"); if (!head) return;
    var w = document.createElement("div"); w.id = "pce-buslines"; w.className = "mb-10";
    var items = L.map(function (x) {
      var bg = x[1], fg = ink(bg);
      return '<li style="display:flex;align-items:center;gap:12px;padding:6px 0;border-bottom:1px solid rgba(12,22,33,.1)">' +
        '<span style="flex:none;min-width:48px;height:36px;padding:0 10px;border-radius:10px;background:' + bg + ';color:' + fg + ';font:700 19px/36px system-ui,sans-serif;text-align:center;box-shadow:inset 0 0 0 1px rgba(0,0,0,.25)"><span class="sr-only">' + T.line + ' </span>' + esc(x[0]) + '</span>' +
        '<span style="font-size:15px;line-height:1.35">' + esc(stops(x[2])) + '</span></li>';
    }).join("");
    w.innerHTML = '<h3 class="text-[1.75rem] leading-tight" style="margin:0 0 10px">' + T.h + '</h3>' +
      '<ul style="list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));column-gap:28px">' + items + '</ul>' +
      '<p class="text-slate-deep" style="margin:12px 0 0;font-size:13px">' + T.note + '</p>';
    var lk = 'style="color:inherit;text-decoration:underline;text-underline-offset:3px;display:inline-block;padding:.6rem 0;margin-right:16px"';
    function ex(u, lab) { return '<a href="' + esc(u) + '" target="_blank" rel="noopener noreferrer" ' + lk + '>' + lab + '<span class="sr-only"> (' + ({ it: "si apre in una nuova scheda", en: "opens in a new tab", de: "öffnet in neuem Tab", sl: "odpre se v novem zavihku" }[lg] || "") + ')</span></a>'; }
    var at = A.map(function (x) {
      var st = x[4].map(function (n) { return n.charAt(0) === "*" ? '<li style="font-style:italic">' + esc(n.slice(1)) + ' <span class="sr-only">(' + T.some + ')</span></li>' : '<li>' + esc(n) + '</li>'; }).join("");
      return '<li style="padding:10px 0;border-bottom:1px solid rgba(12,22,33,.1)"><div style="display:flex;align-items:center;gap:12px"><span style="flex:none;min-width:48px;height:36px;padding:0 10px;border-radius:10px;background:' + x[1] + ';color:' + ink(x[1]) + ';font:700 19px/36px system-ui,sans-serif;text-align:center"><span class="sr-only">' + T.line + ' </span>' + x[0] + '</span><span style="font-size:15px;line-height:1.35">' + esc(x[2]) + '</span></div>' +
        '<details style="margin-top:6px"><summary style="cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:600">' + T.stopsl + '</summary><ol style="margin:4px 0 0 1.2rem;padding:0;columns:2 180px;column-gap:24px;font-size:14px;line-height:1.6">' + st + '</ol><p style="margin:6px 0 0;font-size:12.5px">' + T.pdfn + '</p></details>' +
        '<div style="margin-top:2px;font-size:14px">' + ex(x[3], T.pdf + " " + x[0]) + '</div></li>';
    }).join("");
    w.innerHTML += '<h3 class="text-[1.75rem] leading-tight" style="margin:28px 0 6px">' + T.at + '</h3><p class="text-slate-deep" style="margin:0 0 8px;font-size:14px">' + T.atn + '</p>' +
      '<ul style="list-style:none;margin:0;padding:0">' + at + '</ul><p style="margin:6px 0 0;font-size:14px">' + ex("https://www.atvo.it/linee-e-orari", T.all) + ex("https://webticketing.atvo.it/app/#/home", T.tix) + '</p>';
    head.insertAdjacentElement("afterend", w);
  }
  var n = 0;
  var t = setInterval(function () { n++; build(); if (n > 40 || document.getElementById("pce-buslines")) clearInterval(t); }, 500);
  setInterval(build, 3000);
})();
