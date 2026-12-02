/* Linee urbane di Pordenone con i colori della mappa ufficiale ATAP / TPL FVG (Pordenone Bus Map, aggiornamento 30.05.2023), nella sezione Autobus di Muoversi. */
(function () {
  if (!/^\/(it|en|de|sl)\/transport\/?$/.test(location.pathname)) return;
  var lg = (document.documentElement.lang || "it").slice(0, 2);
  var UI = {
    it: { h: "Linee urbane di Pordenone", line: "Linea", note: "Colori delle linee come nella mappa ufficiale ATAP / TPL FVG (Pordenone Bus Map, aggiornamento del 30.05.2023). Percorsi e linee possono cambiare: fanno fede la pagina ufficiale TPL FVG e gli orari in PDF.", st: "Stazione FS", ho: "Ospedale Civile" },
    en: { h: "Pordenone urban bus lines", line: "Line", note: "Line colours as on the official ATAP / TPL FVG map (Pordenone Bus Map, updated 30.05.2023). Routes and lines may change: the official TPL FVG page and the PDF timetables prevail.", st: "Railway station", ho: "Civil Hospital" },
    de: { h: "Stadtbuslinien von Pordenone", line: "Linie", note: "Linienfarben wie auf dem offiziellen Plan von ATAP / TPL FVG (Pordenone Bus Map, Stand 30.05.2023). Linien und Routen können sich ändern: maßgeblich sind die offizielle TPL-FVG-Seite und die PDF-Fahrpläne.", st: "Bahnhof", ho: "Krankenhaus" },
    sl: { h: "Mestne avtobusne linije v Pordenonu", line: "Linija", note: "Barve linij kot na uradnem zemljevidu ATAP / TPL FVG (Pordenone Bus Map, posodobljen 30. 5. 2023). Linije in poti se lahko spremenijo: veljata uradna stran TPL FVG in vozni redi v PDF.", st: "Železniška postaja", ho: "Civilna bolnišnica" }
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
    head.insertAdjacentElement("afterend", w);
  }
  var n = 0;
  var t = setInterval(function () { n++; build(); if (n > 40 || document.getElementById("pce-buslines")) clearInterval(t); }, 500);
  setInterval(build, 3000);
})();
