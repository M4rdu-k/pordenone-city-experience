(function () {
  /* Home: fascia "Oggi a Pordenone" sopra la piega, con meteo (Open-Meteo) ed eventi in corso (/api/eventi). */
  if (window.__pceOggi) return;
  if (!/^\/(it|en|de|sl)\/?$/.test(location.pathname)) return;
  window.__pceOggi = 1;
  var lang = (document.documentElement.lang || "it").slice(0, 2);
  if (!/^(it|en|de|sl)$/.test(lang)) lang = "it";
  var L = {
    it: { h: "Oggi a Pordenone", now: "Programmati oggi", all: "Tutti gli eventi di oggi", more: "altri", none: "Nessun evento in archivio programmato oggi.", load: "Caricamento…", werr: "Meteo non disponibile", wlab: "Meteo a Pordenone", src: "Dati Open-Meteo", max: "max", min: "min", deg: "gradi", until: "fino al", on: "il", reg: "Eventi in regione oggi", regSoon: "Eventi in regione: oggi e prossimi giorni", regAll: "Vedi tutti gli eventi in regione", regNone: "Nessun evento in regione in archivio.", regUrl: "/it/scopri-il-friuli-venezia-giulia#eventi", loc: "it-IT" },
    en: { h: "Today in Pordenone", now: "Scheduled today", all: "All of today’s events", more: "more", none: "No archived event is scheduled today.", load: "Loading…", werr: "Weather unavailable", wlab: "Weather in Pordenone", src: "Data: Open-Meteo", max: "high", min: "low", deg: "degrees", until: "until", on: "on", reg: "Events in the region today", regSoon: "Events in the region: today and coming days", regAll: "See all regional events", regNone: "No regional events in the archive.", regUrl: "/en/discover-friuli-venezia-giulia#eventi", loc: "en-GB" },
    de: { h: "Heute in Pordenone", now: "Heute im Programm", all: "Alle Veranstaltungen heute", more: "weitere", none: "Heute läuft keine archivierte Veranstaltung.", load: "Wird geladen…", werr: "Wetter nicht verfügbar", wlab: "Wetter in Pordenone", src: "Daten: Open-Meteo", max: "max", min: "min", deg: "Grad", until: "bis", on: "am", reg: "Veranstaltungen in der Region heute", regSoon: "Veranstaltungen in der Region: heute und die nächsten Tage", regAll: "Alle regionalen Veranstaltungen ansehen", regNone: "Keine regionalen Veranstaltungen im Archiv.", regUrl: "/de/discover-friuli-venezia-giulia#eventi", loc: "de-DE" },
    sl: { h: "Danes v Pordenonu", now: "Danes na sporedu", all: "Vsi današnji dogodki", more: "še", none: "Danes ni arhiviranih dogodkov.", load: "Nalaganje …", werr: "Vreme ni na voljo", wlab: "Vreme v Pordenonu", src: "Podatki: Open-Meteo", max: "najv.", min: "najn.", deg: "stopinj", until: "do", on: "ob", reg: "Dogodki v deželi danes", regSoon: "Dogodki v deželi: danes in v prihodnjih dneh", regAll: "Poglej vse dogodke v deželi", regNone: "V arhivu ni deželnih dogodkov.", regUrl: "/sl/discover-friuli-venezia-giulia#eventi", loc: "sl-SI" }
  }[lang];
  var WMO = {
    it: [[0, "Sereno"], [2, "Poco nuvoloso"], [3, "Coperto"], [48, "Nebbia"], [57, "Pioviggine"], [67, "Pioggia"], [77, "Neve"], [82, "Rovesci"], [86, "Rovesci di neve"], [99, "Temporale"]],
    en: [[0, "Clear"], [2, "Partly cloudy"], [3, "Overcast"], [48, "Fog"], [57, "Drizzle"], [67, "Rain"], [77, "Snow"], [82, "Showers"], [86, "Snow showers"], [99, "Thunderstorm"]],
    de: [[0, "Klar"], [2, "Teils bewölkt"], [3, "Bedeckt"], [48, "Nebel"], [57, "Nieselregen"], [67, "Regen"], [77, "Schnee"], [82, "Schauer"], [86, "Schneeschauer"], [99, "Gewitter"]],
    sl: [[0, "Jasno"], [2, "Delno oblačno"], [3, "Oblačno"], [48, "Megla"], [57, "Rosenje"], [67, "Dež"], [77, "Sneg"], [82, "Plohe"], [86, "Snežne plohe"], [99, "Nevihta"]]
  }[lang];
  function wmo(c) { for (var i = 0; i < WMO.length; i++) if (c <= WMO[i][0]) return WMO[i][1]; return ""; }
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function rome() { try { return new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Rome" }).format(new Date()); } catch (e) { return new Date().toISOString().slice(0, 10); } }
  function getJSON(u) {
    var c = typeof AbortController === "function" ? new AbortController() : null;
    var t = setTimeout(function () { if (c) c.abort(); }, 6000);
    return fetch(u, c ? { signal: c.signal } : {}).then(function (r) { clearTimeout(t); if (!r.ok) throw new Error(r.status); return r.json(); });
  }
  var CSS = ".pce-oggi,.pce-oggi *{font-feature-settings:'lnum' !important}.pce-oggi{min-height:var(--pce-oggi-h,0);background:#0f213d;color:#f6f1e7;border-bottom:2px solid #d9a441}.pce-oggi__in{max-width:80rem;margin:0 auto;padding:1rem 1rem;display:grid;gap:.9rem 2rem;grid-template-columns:1fr}" +
    "@media(min-width:900px){.pce-oggi__in{grid-template-columns:minmax(15rem,20rem) 1fr;align-items:start;padding:1.1rem 2rem}}" +
    ".pce-oggi .oh2{margin:0;font:600 .75rem/1.2 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#f6d27a}" +
    ".pce-oggi__date{margin:.15rem 0 0;font:500 .95rem/1.3 Inter,system-ui,sans-serif;}.pce-oggi__date::first-letter{text-transform:uppercase}" +
    ".pce-oggi__wx{display:flex;align-items:baseline;gap:.6rem;margin-top:.7rem;flex-wrap:wrap}.pce-oggi__t{font:600 2.4rem/1.15 Inter,system-ui,sans-serif}.pce-oggi__t sup{font-size:1rem;line-height:0;position:relative;top:-.9rem;margin-left:.1rem}" +
    ".pce-oggi__c{font:500 .95rem/1.3 Inter,system-ui,sans-serif}.pce-oggi__mm{font:400 .8rem/1.3 Inter,system-ui,sans-serif;color:#d9d3c5}" +
    ".pce-oggi__src{display:inline-block;margin-top:.35rem;font:400 .72rem/1.3 Inter,system-ui,sans-serif;color:#d9d3c5;text-decoration:underline}" +
    ".pce-oggi .oh3{margin:0 0 .4rem;font:600 .75rem/1.2 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#d9d3c5}" +
    ".pce-oggi ul{list-style:none;margin:0;padding:0;display:grid;gap:.35rem;grid-template-columns:1fr}@media(min-width:900px){.pce-oggi ul{grid-template-columns:1fr 1fr}}" +
    ".pce-oggi li{margin:0}.pce-oggi li a,.pce-oggi li span.pce-oggi__ev{display:flex;flex-direction:column;justify-content:center;min-height:44px;padding:.35rem .7rem;border:1px solid rgba(246,241,231,.3);color:#f6f1e7;text-decoration:none;font:500 .92rem/1.25 Inter,system-ui,sans-serif}" +
    ".pce-oggi li a:hover{border-color:#f6d27a}.pce-oggi small{font:400 .75rem/1.3 Inter,system-ui,sans-serif;color:#d9d3c5}" +
    ".pce-oggi a:focus-visible{outline:3px solid #f6d27a;outline-offset:2px}" +
    ".pce-oggi__all{display:inline-flex;align-items:center;min-height:44px;margin-top:.4rem;color:#f6d27a;font:600 .9rem/1.2 Inter,system-ui,sans-serif}" +
    ".pce-oggi__now{min-height:18rem}.pce-oggi__next{min-height:19rem}@media(min-width:900px){.pce-oggi__now{min-height:11rem}.pce-oggi__next{min-height:11rem}}" +
    ".pce-oggi__msg{margin:0;font:400 .9rem/1.4 Inter,system-ui,sans-serif;color:#d9d3c5}" +
    ".pce-oggi__reg{grid-column:1/-1;min-height:var(--pce-reg-h,0);border-top:1px solid rgba(246,241,231,.25);padding-top:.8rem}";
  function safeUrl(u) { return typeof u === "string" && /^https:\/\//i.test(u) ? u : null; }
  function build() {
    if (document.getElementById("pce-oggi")) return true;
    var m = document.querySelector("main"); if (!m) return false;
    if (!document.getElementById("pce-oggi-css")) { var st = el("style", null, CSS); st.id = "pce-oggi-css"; document.head.appendChild(st); }
    var root = el("section", "pce-oggi"); root.id = "pce-oggi"; root.setAttribute("aria-labelledby", "pce-oggi-h");
    var inn = el("div", "pce-oggi__in"); root.appendChild(inn);
    var a = el("div"); var h = el("p", "oh2", L.h); h.id = "pce-oggi-h"; a.appendChild(h);
    var dd = el("p", "pce-oggi__date");
    try { dd.textContent = new Intl.DateTimeFormat(L.loc, { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "Europe/Rome" }).format(new Date()); } catch (e) { dd.textContent = rome(); }
    a.appendChild(dd);
    var wx = el("div", "pce-oggi__wx"); wx.setAttribute("role", "group"); wx.setAttribute("aria-label", L.wlab);
    wx.appendChild(el("span", "pce-oggi__c", L.load)); a.appendChild(wx);
    var src = el("a", "pce-oggi__src", L.src); src.href = "https://open-meteo.com/"; src.target = "_blank"; src.rel = "noopener noreferrer"; a.appendChild(src);
    var b = el("div"); var h3 = el("p", "oh3", L.now); b.appendChild(h3);
    var ul = el("ul"); ul.setAttribute("aria-label", L.now); var bx = el("div", "pce-oggi__now"); bx.appendChild(ul); b.appendChild(bx);
    var st2 = el("p", "pce-oggi__msg", L.load); bx.insertBefore(st2, ul);
    var all = el("a", "pce-oggi__all", L.all + " →"); all.href = "#today-title"; b.appendChild(all);
    var rg = el("div", "pce-oggi__reg"); var rh = el("p", "oh3", L.reg); rg.appendChild(rh);
    var ul2 = el("ul"); ul2.setAttribute("aria-label", L.reg); var st3 = el("p", "pce-oggi__msg", L.load); var bx2 = el("div", "pce-oggi__next"); bx2.appendChild(st3); bx2.appendChild(ul2); rg.appendChild(bx2);
    var all2 = el("a", "pce-oggi__all", L.regAll + " →"); all2.href = L.regUrl; rg.appendChild(all2);
    inn.appendChild(a); inn.appendChild(b); inn.appendChild(rg);
    m.insertBefore(root, m.firstChild);
    document.documentElement.classList.remove("pce-oggi-wait"); /* lo spazio riservato (CSS) lascia il posto alla fascia: nessuno scatto di layout */
    // Meteo
    getJSON("https://api.open-meteo.com/v1/forecast?latitude=45.9568&longitude=12.6612&current=temperature_2m,weather_code&daily=temperature_2m_max,temperature_2m_min&forecast_days=1&timezone=Europe%2FRome").then(function (d) {
      var c = d.current; if (!c || typeof c.temperature_2m !== "number") throw new Error("x");
      var t = Math.round(c.temperature_2m); wx.textContent = "";
      var tt = el("span", "pce-oggi__t", String(t)); var sup = el("sup", null, "°C"); sup.setAttribute("aria-hidden", "true"); tt.appendChild(sup);
      tt.setAttribute("aria-label", t + " " + L.deg); wx.appendChild(tt);
      wx.appendChild(el("span", "pce-oggi__c", wmo(c.weather_code)));
      var dl = d.daily; if (dl && dl.temperature_2m_max && dl.temperature_2m_min) wx.appendChild(el("span", "pce-oggi__mm", L.max + " " + Math.round(dl.temperature_2m_max[0]) + "° · " + L.min + " " + Math.round(dl.temperature_2m_min[0]) + "°"));
    }).catch(function () { wx.textContent = ""; wx.appendChild(el("span", "pce-oggi__c", L.werr)); });
    // Eventi in corso
    getJSON("/api/eventi?o=" + Date.now()).then(function (d) {
      var today = rome(), items = (d && d.items || []).filter(function (e) { return e && e.start && e.start <= today && (e.end || e.start) >= today; });
      items.sort(function (x, y) { var sx = (x.end || x.start) > x.start ? 1 : 0, sy = (y.end || y.start) > y.start ? 1 : 0; return sx - sy || (x.start < y.start ? -1 : x.start > y.start ? 1 : 0); });
      st2.remove();
      if (!items.length) { bx.insertBefore(el("p", "pce-oggi__msg", L.none), ul); return; }
      items.slice(0, 4).forEach(function (e) {
        var ti = (e.title && (e.title[lang] || e.title.it)) || ""; if (!ti) return;
        var wh = (e.where && (e.where[lang] || e.where.it)) || "";
        var li = el("li"), u = safeUrl(e.sourceUrl), n;
        if (u) { n = el("a"); n.href = u; n.target = "_blank"; n.rel = "noopener noreferrer"; } else n = el("span", "pce-oggi__ev");
        n.appendChild(el("span", null, ti)); if (wh) n.appendChild(el("small", null, wh.slice(0, 90)));
        li.appendChild(n); ul.appendChild(li);
      });
      if (items.length > 4) { var more = el("li"); more.appendChild(el("span", "pce-oggi__msg", "+ " + (items.length - 4) + " " + L.more)); ul.appendChild(more); }
    }).catch(function () { st2.textContent = L.none; });
    // Eventi in regione (FVG): primi 5 di oggi, altrimenti i prossimi
    getJSON("/api/fvg-eventi?o=" + Date.now()).then(function (d) {
      var today = rome(), ev = (d && d.ev || []).filter(function (e) { return e && e.t && e.d && e.d >= today; });
      ev.sort(function (x, y) { return x.d < y.d ? -1 : x.d > y.d ? 1 : 0; });
      var nt = ev.filter(function (e) { return e.d === today; }).length;
      st3.remove(); rh.textContent = nt >= 5 ? L.reg : L.regSoon;
      if (!ev.length) { bx2.insertBefore(el("p", "pce-oggi__msg", L.regNone), ul2); return; }
      ev.slice(0, 5).forEach(function (e) {
        var li = el("li"), u = safeUrl(e.u), n2;
        if (u) { n2 = el("a"); n2.href = u; n2.target = "_blank"; n2.rel = "noopener noreferrer"; } else n2 = el("span", "pce-oggi__ev");
        n2.appendChild(el("span", null, String(e.t).slice(0, 120)));
        var sm = (e.p ? String(e.p).slice(0, 60) : "") + (e.d !== today ? (e.p ? " · " : "") + e.d.slice(8) + "/" + e.d.slice(5, 7) : "");
        if (sm) n2.appendChild(el("small", null, sm));
        li.appendChild(n2); ul2.appendChild(li);
      });
    }).catch(function () { st3.textContent = L.regNone; });
    return true;
  }
  var n = 0, t = setInterval(function () {
    if (window.__pceReady && !window.__pceReady()) return;
    if (build() || ++n > 60) { clearInterval(t); document.documentElement.classList.remove("pce-oggi-wait"); }
  }, 300);
})();
