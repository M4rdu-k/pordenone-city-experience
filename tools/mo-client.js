/* Livello globale movimento + accessibilità — Pordenone City Experience (MNC Software Development).
   Animazioni sobrie solo con prefers-reduced-motion: no-preference; riparazioni WCAG 2.2 AA a runtime. */
(function () {
  if (window.__mo) return; window.__mo = 1;
  var L = (location.pathname.split("/")[1] || "it"); if (!/^(it|en|de|sl)$/.test(L)) L = "it";
  var CSS =
    /* focus visibile con doppio anello (contrasto ≥3:1 su sfondi chiari e scuri) — WCAG 2.4.7 / 2.4.11 / 2.4.13 */
    "a:focus-visible,button:focus-visible,[role=button]:focus-visible,summary:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,[tabindex]:focus-visible{outline:3px solid #E3B45F;outline-offset:3px;box-shadow:0 0 0 6px #13294b;border-radius:2px}" +
    "html{scroll-padding-top:7rem}" +
    /* dimensione minima dei bersagli — WCAG 2.5.8 */
    "button,[role=button],select,input:not([type=checkbox]):not([type=radio]),summary{min-height:24px}" +
    "@media (forced-colors:active){a:focus-visible,button:focus-visible,[tabindex]:focus-visible{outline:3px solid Highlight;box-shadow:none}}" +
    ".mo-wm::before{content:attr(data-wm)}" +
    /* campo data: su iOS/Safari l'input date sporge dal contenitore */
    "input[type=date]{display:block;box-sizing:border-box;width:100%;max-width:100%;min-width:0;min-height:3rem;-webkit-appearance:none;appearance:none;text-align:left}" +
    "input[type=date]::-webkit-date-and-time-value{text-align:left;min-height:1.5em}" +
    ".mo-hide{display:none!important}.mo-cnt{font-variant-numeric:tabular-nums}" +
    "@media (prefers-reduced-motion:no-preference){" +
    ".mo-pre{opacity:0;transform:translate3d(0,22px,0)}" +
    ".mo-pre.mo-in{opacity:1;transform:none;transition:opacity .75s cubic-bezier(.2,.7,.2,1) var(--mo-d,0ms),transform .75s cubic-bezier(.2,.7,.2,1) var(--mo-d,0ms)}" +
    ".mo-pre.mo-in.mo-done{transition:none}" +
    "}" +
    "@media (prefers-reduced-motion:reduce){.mo-pre{opacity:1!important;transform:none!important;transition:none!important}}";
  /*CATS*/var CATS = {"arte": {"k": "e", "c": "#8E295C", "b": "#F7E3ED", "t": "#570F33", "l": {"it": "Arte", "en": "Art", "de": "Kunst", "sl": "Umetnost"}, "d": "#E56CA8"}, "musica": {"k": "e", "c": "#53298E", "b": "#ECE3F7", "t": "#2D0F57", "l": {"it": "Musica", "en": "Music", "de": "Musik", "sl": "Glasba"}, "d": "#9E6CE5"}, "teatro": {"k": "e", "c": "#8E3229", "b": "#F7E5E3", "t": "#57150F", "l": {"it": "Teatro", "en": "Theatre", "de": "Theater", "sl": "Gledali\u0161\u010de"}, "d": "#E5766C"}, "cinema": {"k": "e", "c": "#29538E", "b": "#E3ECF7", "t": "#0F2D57", "l": {"it": "Cinema", "en": "Cinema", "de": "Kino", "sl": "Kino"}, "d": "#6C9EE5"}, "auditorium": {"k": "e", "c": "#29868E", "b": "#E3F5F7", "t": "#0F5157", "l": {"it": "Auditorium", "en": "Auditorium", "de": "Auditorium", "sl": "Avditorij"}, "d": "#6CDBE5"}, "cultura": {"k": "e", "c": "#298E4B", "b": "#E3F7EA", "t": "#0F5727", "l": {"it": "Cultura", "en": "Culture", "de": "Kultur", "sl": "Kultura"}, "d": "#6CE594"}, "letteratura": {"k": "e", "c": "#8E7529", "b": "#F7F2E3", "t": "#57450F", "l": {"it": "Letteratura", "en": "Literature", "de": "Literatur", "sl": "Knji\u017eevnost"}, "d": "#E5C76C"}, "mostra": {"k": "e", "c": "#8E5329", "b": "#F7ECE3", "t": "#572D0F", "l": {"it": "Mostra", "en": "Exhibition", "de": "Ausstellung", "sl": "Razstava"}, "d": "#E59E6C"}, "rassegna": {"k": "e", "c": "#86298E", "b": "#F5E3F7", "t": "#510F57", "l": {"it": "Rassegna", "en": "Series", "de": "Reihe", "sl": "Cikel"}, "d": "#DB6CE5"}, "annuale": {"k": "e", "c": "#538E29", "b": "#ECF7E3", "t": "#2D570F", "l": {"it": "Evento annuale ricorrente", "en": "Annual recurring event", "de": "J\u00e4hrlich wiederkehrende Veranstaltung", "sl": "Vsakoletni ponavljajo\u010di se dogodek"}, "d": "#9EE56C"}, "fiera": {"k": "e", "c": "#298E7A", "b": "#E3F7F3", "t": "#0F5748", "l": {"it": "Fiera", "en": "Trade fair", "de": "Messe", "sl": "Sejem"}, "d": "#6CE5CD"}, "bar": {"k": "p", "c": "#8E5C29", "b": "#F7EDE3", "t": "#57330F", "l": {"it": "Bar", "en": "Bar", "de": "Bar", "sl": "Bar"}, "d": "#E5A86C"}, "pasticceria": {"k": "p", "c": "#8E2952", "b": "#F7E3EB", "t": "#570F2C", "l": {"it": "Pasticceria", "en": "Pastry shop", "de": "Konditorei", "sl": "Sla\u0161\u010di\u010darna"}, "d": "#E56C9C"}, "ristorante": {"k": "p", "c": "#8E2929", "b": "#F7E3E3", "t": "#570F0F", "l": {"it": "Ristorante", "en": "Restaurant", "de": "Restaurant", "sl": "Restavracija"}, "d": "#E56C6C"}, "locale-storico": {"k": "p", "c": "#8E7D29", "b": "#F7F4E3", "t": "#574B0F", "l": {"it": "Locale storico", "en": "Historic venue", "de": "Historisches Lokal", "sl": "Zgodovinski lokal"}, "d": "#E5D16C"}, "artigianato": {"k": "p", "c": "#6D8E29", "b": "#F0F7E3", "t": "#3F570F", "l": {"it": "Artigianato", "en": "Crafts", "de": "Handwerk", "sl": "Obrt"}, "d": "#BDE56C"}, "associazione": {"k": "p", "c": "#5F298E", "b": "#EEE3F7", "t": "#350F57", "l": {"it": "Associazione", "en": "Association", "de": "Verein", "sl": "Dru\u0161tvo"}, "d": "#AC6CE5"}, "ente": {"k": "p", "c": "#295F8E", "b": "#E3EEF7", "t": "#0F3557", "l": {"it": "Ente", "en": "Institution", "de": "Einrichtung", "sl": "Ustanova"}, "d": "#6CACE5"}, "formazione": {"k": "p", "c": "#297D8E", "b": "#E3F4F7", "t": "#0F4B57", "l": {"it": "Ente di formazione", "en": "Training institution", "de": "Bildungseinrichtung", "sl": "Izobra\u017eevalna ustanova"}, "d": "#6CD1E5"}, "trasporti": {"k": "p", "c": "#4B556C", "b": "#E3E9F7", "t": "#262E40", "l": {"it": "Trasporti pubblici", "en": "Public transport", "de": "\u00d6ffentlicher Verkehr", "sl": "Javni prevoz"}, "d": "#97A1BA"}, "ritrovo": {"k": "p", "c": "#298E64", "b": "#E3F7EF", "t": "#0F5739", "l": {"it": "Luoghi di ritrovo", "en": "Meeting places", "de": "Treffpunkte", "sl": "Zbirali\u0161\u010da"}, "d": "#6CE5B2"}, "parcheggi": {"k": "p", "c": "#4B4B6C", "b": "#E3E3F7", "t": "#262640", "l": {"it": "Parcheggi", "en": "Parking", "de": "Parkpl\u00e4tze", "sl": "Parkiri\u0161\u010da"}, "d": "#9797BA"}};/*ENDCATS*/
  CSS += "[data-cat=\"arte\"]{--cc:#8E295C;--cb:#F7E3ED;--ct:#570F33}[data-cat=\"musica\"]{--cc:#53298E;--cb:#ECE3F7;--ct:#2D0F57}[data-cat=\"teatro\"]{--cc:#8E3229;--cb:#F7E5E3;--ct:#57150F}[data-cat=\"cinema\"]{--cc:#29538E;--cb:#E3ECF7;--ct:#0F2D57}[data-cat=\"auditorium\"]{--cc:#29868E;--cb:#E3F5F7;--ct:#0F5157}[data-cat=\"cultura\"]{--cc:#298E4B;--cb:#E3F7EA;--ct:#0F5727}[data-cat=\"letteratura\"]{--cc:#8E7529;--cb:#F7F2E3;--ct:#57450F}[data-cat=\"mostra\"]{--cc:#8E5329;--cb:#F7ECE3;--ct:#572D0F}[data-cat=\"rassegna\"]{--cc:#86298E;--cb:#F5E3F7;--ct:#510F57}[data-cat=\"annuale\"]{--cc:#538E29;--cb:#ECF7E3;--ct:#2D570F}[data-cat=\"fiera\"]{--cc:#298E7A;--cb:#E3F7F3;--ct:#0F5748}[data-cat=\"bar\"]{--cc:#8E5C29;--cb:#F7EDE3;--ct:#57330F}[data-cat=\"pasticceria\"]{--cc:#8E2952;--cb:#F7E3EB;--ct:#570F2C}[data-cat=\"ristorante\"]{--cc:#8E2929;--cb:#F7E3E3;--ct:#570F0F}[data-cat=\"locale-storico\"]{--cc:#8E7D29;--cb:#F7F4E3;--ct:#574B0F}[data-cat=\"artigianato\"]{--cc:#6D8E29;--cb:#F0F7E3;--ct:#3F570F}[data-cat=\"associazione\"]{--cc:#5F298E;--cb:#EEE3F7;--ct:#350F57}[data-cat=\"ente\"]{--cc:#295F8E;--cb:#E3EEF7;--ct:#0F3557}[data-cat=\"formazione\"]{--cc:#297D8E;--cb:#E3F4F7;--ct:#0F4B57}[data-cat=\"trasporti\"]{--cc:#4B556C;--cb:#E3E9F7;--ct:#262E40}[data-cat=\"ritrovo\"]{--cc:#298E64;--cb:#E3F7EF;--ct:#0F5739}[data-cat=\"parcheggi\"]{--cc:#4B4B6C;--cb:#E3E3F7;--ct:#262640}.cat-chip{display:inline-flex;align-items:center;gap:.45rem;padding:.2rem .6rem;border:1px solid var(--cc);background:var(--cb);color:var(--ct);font-weight:600;line-height:1.25;text-decoration:none}.cat-chip::before{content:'';flex:none;width:.5rem;height:.5rem;background:var(--cc);transform:rotate(45deg)}.cat-chip .text-gold-deep{color:var(--ct)}h2[data-cat]{border-left:.4rem solid var(--cc);padding-left:.8rem}@media (forced-colors:active){.cat-chip{border-color:CanvasText}}";
  CSS += '.text-\\[0\\.625rem\\],.pce-pc,.pce-pc a,.pce-ev p.cat,.pce-ev dt,.oc-flag,.atl-panel nav a>span,.fv-tag,.fv-ed>span,.fv-ec>span,thead.label th,article.card>p.label,.border-t a[style*=".85em"]{font-size:.6875rem!important}';
  var st = document.createElement("style"); st.id = "mo-css"; st.textContent = CSS; document.head.appendChild(st);

  var RM = false; try { RM = matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}

  /* ---------- riparazioni di accessibilità ---------- */
  var SUFFIX = { it: "mappa interattiva", en: "interactive map", de: "interaktive Karte", sl: "interaktivni zemljevid" };
  function repair() {
    try {
      // aria-label non ammesso su <span> senza ruolo → role="img"
      document.querySelectorAll("span[aria-label]:not([role])").forEach(function (e) { e.setAttribute("role", "img"); });
      // etichetta del logo: il testo visibile deve far parte del nome accessibile (WCAG 2.5.3)
      document.querySelectorAll('a[aria-label="Pordenone City Experience"]').forEach(function (a) {
        var col = a.querySelector("span.inline-flex.flex-col"); if (!col || col.dataset.moSp) return;
        col.dataset.moSp = "1"; var kids = col.children; if (kids.length > 1) col.insertBefore(document.createTextNode(" "), kids[1]);
      });
      // numero decorativo gigante: spostato in un pseudo-elemento (testo puramente decorativo)
      document.querySelectorAll('[aria-hidden="true"] > span[class*="text-[10rem]"]:not(.mo-wm)').forEach(function (e) {
        e.dataset.wm = e.textContent; e.textContent = ""; e.classList.add("mo-wm");
      });
      // landmark con nome duplicato → il secondo perde l'etichetta superflua
      var seen = {};
      document.querySelectorAll("section[aria-labelledby],section[aria-label],[role=region][aria-label]").forEach(function (e) {
        var n = e.getAttribute("aria-label"); if (!n) { var id = e.getAttribute("aria-labelledby"), h = id && document.getElementById(id); n = h ? h.textContent.trim() : ""; }
        if (!n) return;
        if (seen[n] && seen[n] !== e && !e.hasAttribute("aria-label") && seen[n].tagName === "SECTION" && seen[n].hasAttribute("aria-label")) { seen[n].removeAttribute("aria-label"); seen[n] = e; }
        else if (seen[n] && seen[n] !== e) {
          if (e.id === "c3d-cv") e.setAttribute("aria-label", n + " (" + SUFFIX[L] + ")");
          else if (e.hasAttribute("aria-label") && e.tagName === "SECTION") e.removeAttribute("aria-label");
          else if (e.id === "c3d") { var cv = document.getElementById("c3d-cv"); if (cv) cv.setAttribute("aria-label", n + " (" + SUFFIX[L] + ")"); }
        } else seen[n] = e;
      });
      var c3 = document.getElementById("c3d"), cv2 = document.getElementById("c3d-cv");
      if (c3 && cv2) { var hh = document.getElementById("c3d-h"); if (hh && cv2.getAttribute("aria-label") === hh.textContent.trim()) cv2.setAttribute("aria-label", hh.textContent.trim() + " (" + SUFFIX[L] + ")"); }
    } catch (e) {}
  }

  /* ---------- rivelazione allo scroll (solo pagine senza GSAP del sito) ---------- */
  var SEL = ".atl-sec .atl-head, .atl-sec .wr-cards > li, .atl-sec .ar-places > li, .atl-close, .pop-card, .atl-sec > .container-page > p";
  var io = null;
  function setup() {
    if (RM || !("IntersectionObserver" in window)) return;
    if (document.querySelector("[data-gsap]")) return; // pagine Next: già animate dal sito
    if (!io) io = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return; var t = en.target; io.unobserve(t); t.classList.add("mo-in");
        setTimeout(function () { t.classList.add("mo-done"); }, 1200);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    var vh = innerHeight, rows = {};
    document.querySelectorAll(SEL).forEach(function (el) {
      if (el.dataset.mo) return; el.dataset.mo = "1";
      var r = el.getBoundingClientRect(); if (r.top < vh * 0.92) return; // già visibile: nessun nascondimento (niente flash)
      var key = Math.round(r.top / 40), n = rows[key] = (rows[key] || 0) + 1;
      el.style.setProperty("--mo-d", Math.min((n - 1) * 80, 320) + "ms");
      el.classList.add("mo-pre"); io.observe(el);
    });
  }
  /* ---------- conteggi animati (Eventi, Mappa, Personaggi, Itinerari…) ---------- */
  var cio = null;
  function ease(x) { return x >= 1 ? 1 : 1 - Math.pow(1 - x, 3); }
  function counters() {
    if (RM || !("IntersectionObserver" in window)) return;
    var els = document.querySelectorAll('[data-gsap="count"][data-value]:not([data-mo-c])'); if (!els.length) return;
    if (!cio) cio = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return; cio.unobserve(en.target);
        var o = en.target.__mo, t0 = null; o.span.textContent = "0";
        (function step(ts) {
          if (t0 === null) t0 = ts + o.delay; var k = (ts - t0) / o.dur;
          if (k < 0) { requestAnimationFrame(step); return; }
          o.span.textContent = Math.round(o.to * ease(k)).toLocaleString(o.loc);
          if (k < 1) requestAnimationFrame(step); else o.span.textContent = o.to.toLocaleString(o.loc);
        })(performance.now());
      });
    }, { threshold: 0.6 });
    var LOC = { it: "it-IT", en: "en-GB", de: "de-DE", sl: "sl-SI" };
    Array.prototype.forEach.call(els, function (el, i) {
      var to = parseInt(el.getAttribute("data-value"), 10); if (isNaN(to)) return;
      el.setAttribute("data-mo-c", "1");
      var sp = document.createElement("span"); sp.className = "mo-cnt"; sp.setAttribute("role", "img"); sp.setAttribute("aria-label", String(to)); sp.textContent = to.toLocaleString(LOC[L]);
      el.classList.add("mo-hide"); el.parentNode.insertBefore(sp, el.nextSibling);
      var host = el.parentNode; host.__mo = { span: sp, to: to, dur: 2200, delay: (i % 4) * 140, loc: LOC[L] };
      cio.observe(host);
    });
  }
  function catLabels() {
    if (L !== "de" && L !== "sl") return;
    var els = document.querySelectorAll("[data-cat]");
    for (var i = 0; i < els.length; i++) {
      var c = CATS[els[i].getAttribute("data-cat")]; if (!c || !c.l[L]) continue;
      for (var n = els[i].firstChild; n; n = n.nextSibling) {
        if (n.nodeType !== 3 || !n.nodeValue.trim()) continue;
        var tx = n.nodeValue.trim(); if (tx === c.l.it || tx === c.l.en) n.nodeValue = n.nodeValue.replace(tx, c.l[L]); break;
      }
    }
  }
  var tries = 0;
  function hydrated() {
    if (!self.__next_f) return true; // pagine senza React
    var f = document.querySelector("footer"); return !!f && Object.keys(f).some(function (k) { return k.indexOf("__reactFiber") === 0; });
  }
  window.__pceReady = function () { return performance.now() > 10000 || hydrated(); };
  function tick() {
    if (!hydrated() && ++tries < 40) { clearTimeout(timer); timer = setTimeout(tick, 250); return; }
    repair(); setup(); counters(); catLabels();
  }
  if (document.readyState === "complete") setTimeout(tick, 300); else addEventListener("load", function () { setTimeout(tick, 300); });
  var timer = null;
  try { new MutationObserver(function () { clearTimeout(timer); timer = setTimeout(tick, 250); }).observe(document.body, { childList: true, subtree: true }); } catch (e) {}
})();
