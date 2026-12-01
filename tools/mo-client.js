/* Livello globale movimento + accessibilità — Pordenone City Experience (MNC Software Development).
   Animazioni sobrie solo con prefers-reduced-motion: no-preference; riparazioni WCAG 2.2 AA a runtime. */
(function () {
  if (window.__mo) return; window.__mo = 1;
  var L = (location.pathname.split("/")[1] || "it"); if (!/^(it|en|de|sl)$/.test(L)) L = "it";
  var CSS =
    /* focus visibile con doppio anello (contrasto ≥3:1 su sfondi chiari e scuri) — WCAG 2.4.7 / 2.4.11 / 2.4.13 */
    "a:focus-visible,button:focus-visible,[role=button]:focus-visible,summary:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,[tabindex]:focus-visible{outline:3px solid #E3B45F;outline-offset:3px;box-shadow:0 0 0 6px #0C1621;border-radius:2px}" +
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
        var o = en.target.__mo, t0 = null;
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
      var sp = document.createElement("span"); sp.className = "mo-cnt"; sp.setAttribute("role", "img"); sp.setAttribute("aria-label", String(to)); sp.textContent = "0";
      el.classList.add("mo-hide"); el.parentNode.insertBefore(sp, el.nextSibling);
      var host = el.parentNode; host.__mo = { span: sp, to: to, dur: 2200, delay: (i % 4) * 140, loc: LOC[L] };
      cio.observe(host);
    });
  }
  function tick() { repair(); setup(); counters(); }
  if (document.readyState === "complete") setTimeout(tick, 300); else addEventListener("load", function () { setTimeout(tick, 300); });
  var timer = null;
  try { new MutationObserver(function () { clearTimeout(timer); timer = setTimeout(tick, 250); }).observe(document.body, { childList: true, subtree: true }); } catch (e) {}
})();
