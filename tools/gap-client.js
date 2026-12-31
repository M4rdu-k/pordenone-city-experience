/* Menu a macro-categorie, annuncio dei risultati e blocchi di pagina. MNC Software Development */
(function () {
  if (window.__pceGap) return; window.__pceGap = 1;
  var D = document;
  if ((D.documentElement.lang || "it").slice(0, 2) !== "it") return;
  var GROUPS = [
    ["Scopri la città", ["discover", "origini-della-citta", "almanacco", "culture", "locali-storici", "natura-parchi"]],
    ["Eventi e fiere", ["events", "fiere"]],
    ["Cultura e musei", ["musei-mostre", "atlante-poesia", "scrittori", "artisti", "cinema-fotografia", "musica", "ricerca-scienza"]],
    ["Media locali", ["media-locali", "radio"]],
    ["Itinerari e mappa", ["itineraries", "map", "gallery"]],
    ["Sport e ASD", ["sport-asd"]],
    ["Guida pratica", ["guide", "carburanti-energia-bandi", "transport", "meteo-informazioni", "giunta", "download"]]
  ];
  function el(tag, attrs, text) { var e = D.createElement(tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (text) e.textContent = text; return e; }
  // Le voci vengono lette dal menu esistente: nessun elenco duplicato da mantenere.
  function collect(nav) {
    var lists = GROUPS.map(function () { return []; }), seen = {};
    [].forEach.call(nav.querySelectorAll("a[href^='/it/']:not([hreflang])"), function (a) {
      var slug = a.getAttribute("href").split("/")[2].split(/[?#]/)[0];
      if (seen[slug]) return; seen[slug] = 1;
      var i = 0; while (i < GROUPS.length && GROUPS[i][1].indexOf(slug) < 0) i++;
      var label = [].filter.call(a.childNodes, function (n) { return !(n.nodeType === 1 && /^\d+$/.test(n.textContent)); }).map(function (n) { return n.textContent; }).join("").trim();
      lists[i < GROUPS.length ? i : GROUPS.length - 1].push([slug === "culture" ? "/it/almanacco" : a.getAttribute("href"), label]);
    });
    // «Media locali»: sotto-voci Testate, Radio (pagina esistente), TV
    var mi = GROUPS.length, k; for (k = 0; k < GROUPS.length; k++) if (GROUPS[k][0] === "Media locali") mi = k;
    var med = lists[mi].filter(function (x) { return /\/media-locali$/.test(x[0]); })[0], rad = lists[mi].filter(function (x) { return /\/radio$/.test(x[0]); })[0];
    if (med) lists[mi] = [[med[0] + "#testate", "Testate editoriali locali"], rad ? [rad[0], "Radio locali"] : null, [med[0] + "#tv", "TV locale"]].filter(Boolean);
    return lists;
  }
  function build(lists) {
    var box = el("div", { class: "gp-nav" });
    lists.forEach(function (items, i) {
      if (!items.length) return;
      var wrap = el("div", { class: "gp-g" }), lid = "gp-menu-" + i;
      var btn = el("button", { type: "button", "aria-expanded": "false", "aria-controls": lid }, GROUPS[i][0]);
      var ul = el("ul", { id: lid }); ul.hidden = true;
      items.forEach(function (it) {
        var li = el("li", {}), a = el("a", { href: it[0] }, it[1]);
        if (location.pathname === it[0]) a.setAttribute("aria-current", "page");
        li.appendChild(a); ul.appendChild(li);
      });
      function set(open) { ul.hidden = !open; btn.setAttribute("aria-expanded", String(open)); }
      function close() { set(false); }
      btn.addEventListener("click", function () {
        var open = ul.hidden;
        [].forEach.call(box.querySelectorAll("button[aria-expanded=true]"), function (b) { if (b !== btn) b.click(); });
        set(open);
      });
      wrap.addEventListener("keydown", function (e) {
        var links = [].slice.call(ul.querySelectorAll("a")), at = links.indexOf(D.activeElement);
        if (e.key === "Escape" && !ul.hidden) { e.preventDefault(); e.stopPropagation(); close(); btn.focus(); }
        else if (e.key === "ArrowDown" || e.key === "ArrowUp") {
          e.preventDefault(); set(true);
          var next = at < 0 ? (e.key === "ArrowDown" ? 0 : links.length - 1) : (at + (e.key === "ArrowDown" ? 1 : links.length - 1)) % links.length;
          links[next].focus();
        }
      });
      wrap.appendChild(btn); wrap.appendChild(ul); box.appendChild(wrap);
    });
    return box;
  }
  function regroup(nav) {
    if (!nav || nav.classList.contains("gp-done")) return;
    var lists = collect(nav);
    if (!lists.some(function (l) { return l.length; })) return;
    nav.classList.add("gp-done", "gp-host"); // le voci originali restano nel DOM, nascoste via CSS
    nav.insertBefore(build(lists), nav.firstChild);
  }
  function run() {
    var ready = window.__pceReady ? window.__pceReady() : !self.__next_f;
    if (!ready) return;
    regroup(D.querySelector("#mobile-menu>nav") || D.querySelector("header .atl-panel>nav"));
    [].forEach.call(D.querySelectorAll("[data-gp-path]"), function (s) { s.hidden = s.getAttribute("data-gp-path") !== location.pathname.replace(/\/$/, ""); });
    var count = D.querySelector("main p[aria-live]:not([aria-atomic])");
    if (count) count.setAttribute("aria-atomic", "true");
  }
  var queued = false;
  function later() { if (queued) return; queued = true; setTimeout(function () { queued = false; run(); }, 120); }
  new MutationObserver(later).observe(D.documentElement, { childList: true, subtree: true });
  addEventListener("load", later); later(); setTimeout(later, 1500); setTimeout(later, 4000);
})();
