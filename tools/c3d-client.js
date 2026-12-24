/* Mappa 3D dei luoghi con CesiumJS — Pordenone City Experience (MNC Software Development).
   Questo file è il sorgente del client: tools/apply_patch_*c3d.py lo incorpora nel Worker.
   I segnaposto __C3D_DATA__, __CESIUM_VER__, __CESIUM_JS_SRI__, __CESIUM_CSS_SRI__ vengono sostituiti dal patch. */
(function () {
  if (window.__c3d) return; window.__c3d = 1;
  var D = __C3D_DATA__;
  var VER = "__CESIUM_VER__", BASE = "https://cdn.jsdelivr.net/npm/cesium@" + VER + "/Build/Cesium/";
  var SRI_JS = "__CESIUM_JS_SRI__", SRI_CSS = "__CESIUM_CSS_SRI__";
  var PATH = /^\/(it|en|de|sl)\/map\/?$/;
  var CENTER = { lon: 12.6605, lat: 45.9565 };
  var BBOX = "45.9475,12.6420,45.9650,12.6760";
  var OVERPASS = ["https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter", "https://maps.mail.ru/osm/tools/overpass/api/interpreter"];
  var PILLAR = 70;
  var FS = { it: "Schermo intero", en: "Full screen", de: "Vollbild", sl: "Celoten zaslon" };
  var st = { loc: null, viewer: null, C: null, sel: null, ents: {}, filter: null, orbit: false, top: false, bld: true, bldPrims: [], bldState: "idle", started: false, speak: false };

  function T() { return D.t[st.loc]; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function reduced() { try { return matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) { return false; } }
  function $(id) { return document.getElementById(id); }
  function catLabel(k) { return (D.cats[k] && D.cats[k][st.loc]) || k; }
  function color(k) { return D.col[k] || "#8F6612"; }
  function pdesc(p) { return p.d ? (p.d[st.loc] || p.d.en || p.d.it || "") : ""; }

  var CSS = ".c3d{background:#F4F1EA;color:#0f213d;border-top:1px solid rgba(15,33,61,.15)}" +
    ".c3d *{box-sizing:border-box}.c3d-in{max-width:80rem;margin:0 auto;padding:4rem 1.25rem}" +
    ".c3d-eb{display:flex;align-items:center;gap:1rem;font:600 .75rem/1 var(--font-sans,system-ui);letter-spacing:.18em;text-transform:uppercase;color:#8F6612}" +
    ".c3d-eb:before{content:'';width:2.5rem;height:1px;background:#D8BB83}" +
    ".c3d h2{font-size:clamp(2rem,5vw,3.4rem);line-height:1.04;margin:1rem 0 0;max-width:46rem}" +
    ".c3d-lead{max-width:44rem;margin:1rem 0 0;font-size:1.05rem;line-height:1.65;color:#2f3b4d}" +
    ".c3d-grid{display:grid;gap:1.5rem;margin-top:2rem}@media(min-width:1024px){.c3d-grid{grid-template-columns:20rem 1fr}}" +
    ".c3d-side{display:flex;flex-direction:column;gap:1rem;min-width:0}" +
    ".c3d-lab{font:600 .6875rem/1 var(--font-sans,system-ui);letter-spacing:.16em;text-transform:uppercase;color:#475569;margin:0 0 .6rem}" +
    ".c3d-chips{display:flex;flex-wrap:wrap;gap:.5rem}" +
    ".c3d-chip{min-height:2.75rem;display:inline-flex;align-items:center;gap:.5rem;padding:0 .8rem;border:1px solid rgba(15,33,61,.3);background:#fff;color:#0f213d;font:600 .75rem/1.1 var(--font-sans,system-ui);cursor:pointer}" +
    ".c3d-chip[aria-pressed=true]{background:#0f213d;color:#F4F1EA;border-color:#0f213d}" +
    ".c3d-dot{flex:none;width:.8rem;height:.8rem;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px rgba(15,33,61,.4)}" +
    ".c3d-list{list-style:none;margin:0;padding:0;max-height:34rem;overflow-y:auto;border:1px solid rgba(15,33,61,.15);background:#fff}" +
    ".c3d-item{width:100%;min-height:3rem;display:flex;align-items:center;gap:.7rem;padding:.5rem .8rem;text-align:left;border:0;border-bottom:1px solid rgba(15,33,61,.08);background:transparent;color:#0f213d;cursor:pointer;font:500 .9rem/1.25 var(--font-sans,system-ui)}" +
    ".c3d-item small{display:block;color:#475569;font-size:.72rem}.c3d-item[aria-current=true]{background:#0f213d;color:#F4F1EA}.c3d-item[aria-current=true] small{color:#D8BB83}" +
    ".c3d-item:hover{background:rgba(216,187,131,.25)}.c3d-item[aria-current=true]:hover{background:#0f213d}" +
    ".c3d-stage{position:relative;height:68svh;min-height:440px;background:#0f213d;overflow:hidden;border:1px solid rgba(15,33,61,.2)}" +
    ".c3d-cv{position:absolute;inset:0}.c3d-cv .cesium-viewer,.c3d-cv .cesium-viewer-cesiumWidgetContainer,.c3d-cv .cesium-widget,.c3d-cv canvas{width:100%;height:100%}" +
    ".c3d-poster{position:absolute;inset:0;display:grid;place-items:center;padding:1.5rem;text-align:center;color:#F4F1EA;background:radial-gradient(120% 90% at 50% 100%,#1d3350 0,#0f213d 60%)}" +
    ".c3d-poster svg{position:absolute;inset:auto 0 0 0;width:100%;height:55%;opacity:.55}.c3d-poster>div{position:relative;max-width:26rem}" +
    ".c3d-poster p{margin:.8rem 0 0;font-size:.95rem;line-height:1.55;color:rgba(244,241,234,.85)}" +
    ".c3d-btn{min-height:2.75rem;display:inline-flex;align-items:center;justify-content:center;gap:.5rem;padding:0 1.1rem;border:0;background:#D8BB83;color:#0f213d;font:700 .78rem/1 var(--font-sans,system-ui);letter-spacing:.14em;text-transform:uppercase;cursor:pointer;text-decoration:none}" +
    ".c3d-btn.alt{background:#fff;color:#0f213d;border:1px solid rgba(15,33,61,.3)}.c3d-btn.nv{background:#0f213d;color:#F4F1EA}" +
    ".c3d-btn[aria-pressed=true]{background:#0f213d;color:#F4F1EA;outline:2px solid #D8BB83;outline-offset:-4px}" +
    ".c3d :focus-visible{outline:3px solid #D8BB83;outline-offset:2px}" +
    ".c3d-tools{position:absolute;left:.6rem;top:.6rem;display:flex;flex-wrap:wrap;gap:.5rem;max-width:calc(100% - 4.5rem);z-index:3}" +
    ".c3d-tools .c3d-btn{box-shadow:0 6px 18px -6px rgba(0,0,0,.5);padding:0 .8rem}" +
    ".c3d-hint{position:absolute;left:.6rem;bottom:.6rem;z-index:2;max-width:60%;padding:.4rem .6rem;background:rgba(15,33,61,.82);color:#F4F1EA;font-size:.72rem;line-height:1.35;pointer-events:none}" +
    ".c3d-info{position:absolute;z-index:4;left:0;right:0;bottom:0;max-height:62%;overflow-y:auto;background:#fff;padding:1.1rem 1.2rem;box-shadow:0 -12px 32px -12px rgba(15,33,61,.4)}" +
    "@media(min-width:640px){.c3d-info{left:auto;right:.7rem;top:3.8rem;bottom:auto;width:21rem;max-height:calc(100% - 4.5rem)}}" +
    ".c3d-info h3{margin:.4rem 0 0;font-size:1.6rem;line-height:1.1}.c3d-info p{margin:.7rem 0 0;font-size:.92rem;line-height:1.6;color:#2f3b4d}" +
    ".c3d-info .c3d-kicker{margin:0;font:600 .68rem/1.2 var(--font-sans,system-ui);letter-spacing:.14em;text-transform:uppercase;color:#8F6612}" +
    ".c3d-act{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1rem}.c3d-x{position:absolute;right:.5rem;top:.5rem;width:2.75rem;height:2.75rem;border:1px solid rgba(15,33,61,.25);background:#fff;color:#0f213d;font-size:1.1rem;cursor:pointer}" +
    ".c3d-st{margin:.6rem 0 0;font-size:.8rem;color:#475569}.c3d-attr{margin:.8rem 0 0;font-size:.75rem;color:#475569}" +
    ".c3d .cesium-widget-credits{font-size:10px}.c3d .cesium-viewer-bottom{z-index:1}.c3d .cesium-button{border-radius:0}" +
    ".c3d-err{position:absolute;inset:0;display:grid;place-items:center;padding:1.5rem;text-align:center;color:#F4F1EA;background:#0f213d;z-index:5}" +
    ".c3d-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}" +
    "@media(max-width:639px){.c3d-tools .c3d-btn{padding:0 .55rem;font-size:.62rem;letter-spacing:.06em}.c3d-hint{display:none}.c3d-in{padding:3rem 1rem}}" +
    "@media(prefers-reduced-motion:reduce){.c3d *{scroll-behavior:auto!important}}";

  function posterSvg() {
    var b = "", i, x = 0, hs = [38, 60, 30, 76, 48, 90, 34, 64, 52, 80, 40, 58];
    for (i = 0; i < hs.length; i++) { b += '<rect x="' + (x + 6) + '" y="' + (200 - hs[i] * 1.9) + '" width="46" height="' + (hs[i] * 1.9) + '" fill="#D8BB83" fill-opacity="' + (0.12 + (i % 4) * 0.07) + '"/>'; x += 58; }
    return '<svg aria-hidden="true" viewBox="0 0 700 200" preserveAspectRatio="xMidYMax slice">' + b + '<path d="M0 199H700" stroke="#D8BB83" stroke-opacity=".5"/></svg>';
  }

  function build() {
    var t = T(), cats = [], seen = {};
    D.p.forEach(function (p) { var k = p.c[0]; if (!seen[k]) { seen[k] = 1; cats.push(k); } });
    var sec = document.createElement("section");
    sec.id = "c3d"; sec.className = "c3d"; sec.setAttribute("aria-labelledby", "c3d-h");
    sec.innerHTML = '<style>' + CSS + '</style><div class="c3d-in">' +
      '<p class="c3d-eb">' + esc(t.eb) + '</p><h2 id="c3d-h">' + esc(t.h) + '</h2><p class="c3d-lead">' + esc(t.lead) + '</p>' +
      '<div class="c3d-grid"><div class="c3d-side">' +
      '<div><p class="c3d-lab" id="c3d-fl">' + esc(t.cat) + '</p><div class="c3d-chips" role="group" aria-labelledby="c3d-fl" id="c3d-chips"></div></div>' +
      '<div><p class="c3d-lab" id="c3d-ll"></p><ul class="c3d-list" id="c3d-list" aria-labelledby="c3d-ll"></ul></div></div>' +
      '<div class="c3d-wrap"><div class="c3d-stage" id="c3d-stage">' +
      '<div class="c3d-cv" id="c3d-cv" role="region" aria-label="' + esc(t.h) + '"></div>' +
      '<div class="c3d-poster" id="c3d-poster">' + posterSvg() + '<div><p class="c3d-eb" style="justify-content:center;color:#D8BB83">CesiumJS</p><p style="font-size:1.35rem;color:#F4F1EA;font-family:var(--font-display,serif)">' + esc(t.h) + '</p><p>' + esc(t.poster) + '</p><p><button type="button" class="c3d-btn" id="c3d-go">' + esc(t.start) + '</button></p></div></div>' +
      '</div><p class="c3d-st" id="c3d-st" role="status" aria-live="polite"></p><p class="c3d-attr">' + esc(t.attr) + '</p></div></div></div>';
    var chips = sec.querySelector("#c3d-chips");
    var all = document.createElement("button"); all.type = "button"; all.className = "c3d-chip"; all.setAttribute("aria-pressed", "true"); all.textContent = t.all; all.dataset.k = ""; chips.appendChild(all);
    cats.forEach(function (k) {
      var b = document.createElement("button"); b.type = "button"; b.className = "c3d-chip"; b.setAttribute("aria-pressed", "false"); b.dataset.k = k;
      b.innerHTML = '<span class="c3d-dot" style="background:' + color(k) + '"></span>' + esc(catLabel(k)); chips.appendChild(b);
    });
    chips.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      st.filter = b.dataset.k || null;
      chips.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", String((x.dataset.k || null) === st.filter || (!x.dataset.k && !st.filter))); });
      applyFilter();
    });
    sec.querySelector("#c3d-list").addEventListener("click", function (e) { var b = e.target.closest("button[data-id]"); if (b) select(b.dataset.id, true); });
    sec.querySelector("#c3d-go").addEventListener("click", start);
    renderList();
    return sec;
  }

  function visible(p) { return !st.filter || p.c[0] === st.filter; }
  function renderList() {
    var ul = $("c3d-list"), n = 0; if (!ul) return; ul.innerHTML = "";
    D.p.forEach(function (p) {
      if (!visible(p)) return; n++;
      var li = document.createElement("li"), b = document.createElement("button");
      b.type = "button"; b.className = "c3d-item"; b.dataset.id = p.id; if (st.sel === p.id) b.setAttribute("aria-current", "true");
      b.innerHTML = '<span class="c3d-dot" style="background:' + color(p.c[0]) + '"></span><span>' + esc(p.n) + '<small>' + esc(catLabel(p.c[0])) + '</small></span>';
      li.appendChild(b); ul.appendChild(li);
    });
    $("c3d-ll").textContent = T().list.replace("{n}", n);
  }
  function applyFilter() {
    renderList();
    if (!st.viewer) return;
    D.p.forEach(function (p) { var e = st.ents[p.id]; if (!e) return; var v = visible(p); e.forEach(function (x) { x.show = v; }); });
    if (st.sel) { var cur = D.p.filter(function (p) { return p.id === st.sel; })[0]; if (cur && !visible(cur)) closeInfo(); }
  }

  function status(m) { var s = $("c3d-st"); if (s) s.textContent = m || ""; }

  function loadCesium() {
    return new Promise(function (res, rej) {
      if (window.Cesium) return res(window.Cesium);
      window.CESIUM_BASE_URL = BASE;
      var l = document.createElement("link"); l.rel = "stylesheet"; l.href = BASE + "Widgets/widgets.css"; l.integrity = SRI_CSS; l.crossOrigin = "anonymous"; document.head.appendChild(l);
      // La CSP vieta eval; al caricamento Knockout (dentro Cesium) lo usa una volta sola, (0,eval)("this"), per avere window.
      var ev = window.eval; window.eval = function (x) { return x === "this" ? window : ev(x); };
      var s = document.createElement("script"); s.src = BASE + "Cesium.js"; s.integrity = SRI_JS; s.crossOrigin = "anonymous"; s.async = true;
      s.onload = function () { window.eval = ev; window.Cesium ? res(window.Cesium) : rej(new Error("no Cesium")); }; s.onerror = function () { window.eval = ev; rej(new Error("load")); };
      document.head.appendChild(s);
    });
  }
  function webgl() { try { var c = document.createElement("canvas"); return !!(c.getContext("webgl2") || c.getContext("webgl")); } catch (e) { return false; } }

  function fail(msg) {
    var stg = $("c3d-stage"); if (!stg) return;
    var po = $("c3d-poster"); if (po) po.remove();
    var d = document.createElement("div"); d.className = "c3d-err"; d.setAttribute("role", "alert"); d.innerHTML = "<p>" + esc(msg) + "</p>"; stg.appendChild(d);
  }

  function start() {
    if (st.started) return; st.started = true;
    var t = T(), go = $("c3d-go"); if (go) { go.disabled = true; go.textContent = t.loading; }
    if (!webgl()) { fail(t.nogl); return; }
    loadCesium().then(init).catch(function () { st.started = false; fail(t.errload); });
  }

  function init(C) {
    st.C = C; var t = T();
    var cv = $("c3d-cv"); if (!cv) return;
    var v;
    try {
      v = new C.Viewer(cv, {
        baseLayer: false, baseLayerPicker: false, geocoder: false, homeButton: false, sceneModePicker: false, navigationHelpButton: false,
        animation: false, timeline: false, fullscreenButton: false, infoBox: false, selectionIndicator: false,
        scene3DOnly: true, shouldAnimate: true, msaaSamples: 4
      });
    } catch (e) { fail(t.nogl); return; }
    st.viewer = v;
    var po = $("c3d-poster"); if (po) po.remove();
    v.imageryLayers.addImageryProvider(new C.UrlTemplateImageryProvider({ url: "https://tile.openstreetmap.org/{z}/{x}/{y}.png", maximumLevel: 19, credit: "© OpenStreetMap contributors" }));
    var sc = v.scene; sc.globe.baseColor = C.Color.fromCssColorString("#d9d4c4"); sc.globe.enableLighting = false; sc.globe.showGroundAtmosphere = false;
    sc.skyAtmosphere.show = true; sc.fog.enabled = true; sc.fog.density = 0.00018; sc.highDynamicRange = false;
    v.clock.currentTime = C.JulianDate.fromIso8601("2027-06-21T10:00:00Z"); v.clock.shouldAnimate = false;
    sc.screenSpaceCameraController.minimumZoomDistance = 40; sc.screenSpaceCameraController.maximumZoomDistance = 30000;
    sc.screenSpaceCameraController.enableCollisionDetection = true;

    // luoghi: asta luminosa + anello a terra + punto + etichetta
    D.p.forEach(function (p) {
      var col = C.Color.fromCssColorString(color(p.c[0]));
      var top = C.Cartesian3.fromDegrees(p.lo, p.la, PILLAR);
      var ring = v.entities.add({ id: "r" + p.id, position: C.Cartesian3.fromDegrees(p.lo, p.la, 0), ellipse: { semiMajorAxis: 22, semiMinorAxis: 22, material: col.withAlpha(0.35), outline: true, outlineColor: C.Color.WHITE.withAlpha(0.9), height: 0 } });
      var pole = v.entities.add({ id: "s" + p.id, polyline: { positions: C.Cartesian3.fromDegreesArrayHeights([p.lo, p.la, 0, p.lo, p.la, PILLAR]), width: 4, material: new C.PolylineGlowMaterialProperty({ glowPower: 0.25, color: col }) } });
      var pt = v.entities.add({
        id: "p" + p.id, position: top, name: p.n,
        point: { pixelSize: 16, color: col, outlineColor: C.Color.WHITE, outlineWidth: 3, disableDepthTestDistance: Number.POSITIVE_INFINITY },
        label: {
          text: p.n.replace(/ — .*$/, ""), font: '600 13px system-ui,sans-serif', fillColor: C.Color.fromCssColorString("#F4F1EA"), showBackground: true, backgroundColor: C.Color.fromCssColorString("#0f213d").withAlpha(0.85),
          backgroundPadding: new C.Cartesian2(7, 4), pixelOffset: new C.Cartesian2(0, -24), verticalOrigin: C.VerticalOrigin.BOTTOM,
          distanceDisplayCondition: new C.DistanceDisplayCondition(0, 1500), disableDepthTestDistance: Number.POSITIVE_INFINITY
        }
      });
      st.ents[p.id] = [ring, pole, pt];
    });

    var h = new C.ScreenSpaceEventHandler(sc.canvas);
    h.setInputAction(function (m) { var o = sc.pick(m.position); if (o && o.id && o.id.id) { var id = String(o.id.id).slice(1); if (st.ents[id]) { select(id, false); return; } } }, C.ScreenSpaceEventType.LEFT_CLICK);
    h.setInputAction(function (m) { var o = sc.pick(m.endPosition); var hit = o && o.id && o.id.id && st.ents[String(o.id.id).slice(1)]; sc.canvas.style.cursor = hit ? "pointer" : ""; }, C.ScreenSpaceEventType.MOUSE_MOVE);
    ["LEFT_DOWN", "RIGHT_DOWN", "MIDDLE_DOWN", "PINCH_START"].forEach(function (k) { h.setInputAction(function () { stopOrbit(); }, C.ScreenSpaceEventType[k]); });
    sc.canvas.addEventListener("wheel", stopOrbit, { passive: true });
    st.handler = h;

    tools(); resetView(true); applyFilter();
    if (st.bld) loadBuildings();
    status(t.hint);
    if (st.pending) select(st.pending, true); else if (st.sel) select(st.sel, false);
  }

  function tools() {
    var t = T(), stg = $("c3d-stage"), bar = document.createElement("div"); bar.className = "c3d-tools"; bar.setAttribute("role", "toolbar"); bar.setAttribute("aria-label", t.tools);
    function mk(id, label, pressed) { var b = document.createElement("button"); b.type = "button"; b.id = id; b.className = "c3d-btn nv"; b.textContent = label; if (pressed != null) b.setAttribute("aria-pressed", String(pressed)); bar.appendChild(b); return b; }
    mk("c3d-orbit", t.orbit, false).onclick = function () { st.orbit ? stopOrbit() : startOrbit(); };
    mk("c3d-tilt", t.top, false).onclick = function () { toggleTop(); };
    mk("c3d-bld", t.bld, st.bld).onclick = function () { toggleBuildings(); };
    var r = mk("c3d-reset", t.reset); r.className = "c3d-btn alt"; r.onclick = function () { resetView(false); };
    // il pulsante di Cesium compila codice da stringhe, vietato dalla CSP
    if (document.fullscreenEnabled) {
      var fs = mk("c3d-fs", FS[st.loc], false);
      fs.onclick = function () { (document.fullscreenElement ? document.exitFullscreen() : stg.requestFullscreen()).catch(function () {}); };
      stg.addEventListener("fullscreenchange", function () { fs.setAttribute("aria-pressed", String(document.fullscreenElement === stg)); });
    }
    stg.appendChild(bar);
    var hint = document.createElement("p"); hint.className = "c3d-hint"; hint.textContent = t.hint; stg.appendChild(hint);
  }

  function look(lon, lat, h, hd, pitchDeg, range, dur) {
    var C = st.C, v = st.viewer; if (!v) return;
    stopOrbit();
    v.camera.flyToBoundingSphere(new C.BoundingSphere(C.Cartesian3.fromDegrees(lon, lat, h), 1), {
      offset: new C.HeadingPitchRange(hd, C.Math.toRadians(pitchDeg), range), duration: reduced() ? 0 : dur
    });
  }
  function resetView(first) { st.top = false; var b = $("c3d-tilt"); if (b) b.setAttribute("aria-pressed", "false"); look(CENTER.lon, CENTER.lat, 0, st.C.Math.toRadians(-20), -45, 2400, first ? 0 : 1.6); }

  function target() {
    var C = st.C, v = st.viewer, cv = v.scene.canvas, p = v.camera.pickEllipsoid(new C.Cartesian2(cv.clientWidth / 2, cv.clientHeight / 2));
    if (!p) return null; var g = C.Cartographic.fromCartesian(p); return { lon: C.Math.toDegrees(g.longitude), lat: C.Math.toDegrees(g.latitude), pos: p };
  }
  function toggleTop() {
    var C = st.C, v = st.viewer, tg = target() || { lon: CENTER.lon, lat: CENTER.lat, pos: C.Cartesian3.fromDegrees(CENTER.lon, CENTER.lat, 0) };
    var range = Math.max(300, Math.min(9000, C.Cartesian3.distance(v.camera.positionWC, tg.pos)));
    st.top = !st.top; $("c3d-tilt").setAttribute("aria-pressed", String(st.top)); $("c3d-tilt").textContent = st.top ? T().tilted : T().top;
    look(tg.lon, tg.lat, 0, v.camera.heading, st.top ? -90 : -45, range, 1.1);
  }

  function startOrbit() {
    if (reduced()) { status(T().noMotion); return; }
    var C = st.C, v = st.viewer, tg = target() || { pos: C.Cartesian3.fromDegrees(CENTER.lon, CENTER.lat, 0) };
    var range = Math.max(300, Math.min(9000, C.Cartesian3.distance(v.camera.positionWC, tg.pos)));
    var pitch = Math.min(C.Math.toRadians(-20), v.camera.pitch), hd = v.camera.heading, tf = C.Transforms.eastNorthUpToFixedFrame(tg.pos);
    v.camera.lookAtTransform(tf, new C.HeadingPitchRange(hd, pitch, range));
    st.orbit = true; $("c3d-orbit").setAttribute("aria-pressed", "true"); $("c3d-orbit").textContent = T().stopOrbit;
    var last = performance.now();
    st.orbitFn = function () { var n = performance.now(), dt = (n - last) / 1000; last = n; hd += dt * 0.12; v.camera.lookAtTransform(tf, new C.HeadingPitchRange(hd, pitch, range)); };
    v.scene.preRender.addEventListener(st.orbitFn);
  }
  function stopOrbit() {
    if (!st.orbit || !st.viewer) return; var C = st.C;
    st.orbit = false; try { st.viewer.scene.preRender.removeEventListener(st.orbitFn); st.viewer.camera.lookAtTransform(C.Matrix4.IDENTITY); } catch (e) {}
    var b = $("c3d-orbit"); if (b) { b.setAttribute("aria-pressed", "false"); b.textContent = T().orbit; }
  }

  function select(id, fromList) {
    var p = D.p.filter(function (x) { return x.id === id; })[0]; if (!p) return;
    if (!st.viewer) { st.sel = id; renderList(); start(); st.pending = id; return; }
    st.sel = id; st.pending = null; renderList(); highlight(id);
    look(p.lo, p.la, 25, st.viewer.camera.heading, -36, 460, 1.8);
    showInfo(p);
    if (fromList) { var s = $("c3d-stage"); if (s && s.getBoundingClientRect().top < 0) s.scrollIntoView({ behavior: reduced() ? "auto" : "smooth", block: "center" }); }
  }
  function highlight(id) {
    var C = st.C;
    D.p.forEach(function (p) { var e = st.ents[p.id]; if (!e) return; var on = p.id === id; e[2].point.pixelSize = on ? 26 : 16; e[0].ellipse.semiMajorAxis = e[0].ellipse.semiMinorAxis = on ? 44 : 22; });
  }
  function closeInfo() {
    var i = $("c3d-info"); if (i) i.remove(); try { speechSynthesis.cancel(); } catch (e) {}
    st.sel = null; if (st.viewer) highlight(null); renderList();
  }
  function showInfo(p) {
    var t = T(), stg = $("c3d-stage"), old = $("c3d-info"); if (old) old.remove();
    var d = pdesc(p), i = document.createElement("section"); i.id = "c3d-info"; i.className = "c3d-info"; i.setAttribute("aria-labelledby", "c3d-it");
    var cats = p.c.map(catLabel).join(" · ");
    var acts = '<a class="c3d-btn nv" target="_blank" rel="noopener noreferrer" href="https://www.google.com/maps/dir/?api=1&destination=' + p.la + "," + p.lo + '">' + esc(t.dir) + "</a>" +
      '<a class="c3d-btn alt" href="/' + st.loc + '/map?venue=' + encodeURIComponent(p.id) + '">' + esc(t.on2d) + "</a>" +
      (p.w ? '<a class="c3d-btn alt" target="_blank" rel="noopener noreferrer" href="' + esc(p.w) + '">' + esc(t.web) + "</a>" : "") +
      ((d && "speechSynthesis" in window) ? '<button type="button" class="c3d-btn alt" id="c3d-say" aria-pressed="false">' + esc(t.listen) + "</button>" : "");
    i.innerHTML = '<button type="button" class="c3d-x" aria-label="' + esc(t.close) + '">×</button><p class="c3d-kicker">' + esc(cats) + '</p><h3 id="c3d-it">' + esc(p.n) + "</h3>" +
      (p.a ? "<p>" + esc(p.a) + ", Pordenone</p>" : "") + (d ? "<p>" + esc(d) + "</p>" : "") + '<div class="c3d-act">' + acts + "</div>";
    stg.appendChild(i);
    i.querySelector(".c3d-x").onclick = closeInfo;
    var say = i.querySelector("#c3d-say");
    if (say) say.onclick = function () {
      try {
        if (speechSynthesis.speaking) { speechSynthesis.cancel(); say.setAttribute("aria-pressed", "false"); say.textContent = t.listen; return; }
        var u = new SpeechSynthesisUtterance(p.n + ". " + d); u.lang = t.tts; u.onend = u.onerror = function () { say.setAttribute("aria-pressed", "false"); say.textContent = t.listen; };
        speechSynthesis.speak(u); say.setAttribute("aria-pressed", "true"); say.textContent = t.stopSay;
      } catch (e) {}
    };
  }

  function toggleBuildings() {
    st.bld = !st.bld; var b = $("c3d-bld"); if (b) b.setAttribute("aria-pressed", String(st.bld));
    if (st.bld) { if (st.bldState === "idle" || st.bldState === "fail") loadBuildings(); else st.bldPrims.forEach(function (p) { p.show = true; }); }
    else st.bldPrims.forEach(function (p) { p.show = false; });
  }
  function loadBuildings() {
    if (st.bldState === "loading" || st.bldState === "ready") return; st.bldState = "loading"; status(T().bldLoading);
    var q = "[out:json][timeout:25];way[\"building\"](" + BBOX + ");out tags geom;";
    var i = 0;
    (function next() {
      if (i >= OVERPASS.length) { st.bldState = "fail"; status(T().bldFail); return; }
      var ctl = new AbortController(), to = setTimeout(function () { ctl.abort(); }, 30000);
      fetch(OVERPASS[i++], { method: "POST", body: "data=" + encodeURIComponent(q), headers: { "content-type": "application/x-www-form-urlencoded" }, signal: ctl.signal })
        .then(function (r) { clearTimeout(to); if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function (j) { if (!st.viewer) return; drawBuildings(j.elements || []); })
        .catch(function () { clearTimeout(to); next(); });
    })();
  }
  function drawBuildings(els) {
    var C = st.C, v = st.viewer, chunk = [], n = 0, pal = ["#EAE3D2", "#E3D9C3", "#DCCFB4", "#EFE9DA", "#D5C7A8"];
    function flush() {
      if (!chunk.length) return;
      var pr = new C.Primitive({ geometryInstances: chunk, appearance: new C.PerInstanceColorAppearance({ translucent: false, closed: true }), asynchronous: true, show: st.bld });
      v.scene.primitives.add(pr); st.bldPrims.push(pr); chunk = [];
    }
    els.forEach(function (w) {
      if (!w.geometry || w.geometry.length < 4) return;
      var g = w.geometry.slice(0, -1), flat = [], k;
      for (k = 0; k < g.length; k++) { if (g[k] && typeof g[k].lon === "number") flat.push(g[k].lon, g[k].lat); }
      if (flat.length < 6) return;
      var tg = w.tags || {}, h = parseFloat(tg.height) || (parseFloat(tg["building:levels"]) ? parseFloat(tg["building:levels"]) * 3.2 : 0) || 8 + (w.id % 5);
      h = Math.max(3, Math.min(h, 90));
      try {
        chunk.push(new C.GeometryInstance({
          geometry: new C.PolygonGeometry({ polygonHierarchy: new C.PolygonHierarchy(C.Cartesian3.fromDegreesArray(flat)), height: 0, extrudedHeight: h, vertexFormat: C.PerInstanceColorAppearance.VERTEX_FORMAT }),
          attributes: { color: C.ColorGeometryInstanceAttribute.fromColor(C.Color.fromCssColorString(pal[w.id % pal.length])) }
        })); n++;
      } catch (e) {}
      if (chunk.length >= 400) flush();
    });
    flush(); st.bldState = n ? "ready" : "fail"; status(n ? T().bldOk.replace("{n}", n) : T().bldFail);
  }

  function destroy() {
    stopOrbit(); try { speechSynthesis.cancel(); } catch (e) {}
    if (st.handler) { try { st.handler.destroy(); } catch (e) {} st.handler = null; }
    if (st.viewer) { try { st.viewer.destroy(); } catch (e) {} st.viewer = null; }
    st.ents = {}; st.bldPrims = []; st.bldState = "idle"; st.started = false; st.sel = null; st.filter = null;
    var s = $("c3d"); if (s) s.remove();
  }

  function go() {
    try {
      var m = PATH.exec(location.pathname);
      if (!m) { if ($("c3d")) destroy(); return; }
      if (self.__next_f) { var rt = document.querySelector("main"), hy = false; if (rt) for (var kk in rt) { if (kk.indexOf("__reactFiber") === 0 || kk.indexOf("__reactProps") === 0) { hy = true; break; } } if (!hy) return; }
      if ($("c3d")) { if (st.loc === m[1]) return; destroy(); }
      var main = document.querySelector("main"); if (!main || !main.parentNode) return;
      st.loc = m[1]; var sec = build(); main.parentNode.insertBefore(sec, main.nextSibling); renderList();
      var q = /[?&]venue=([\w-]+)/.exec(location.search); if (q && D.p.some(function (p) { return p.id === q[1]; })) st.sel = q[1];
      if (/#(mappa-3d|map-3d)$/.test(location.hash)) { sec.scrollIntoView(); }
    } catch (e) {}
  }
  if (document.readyState === "complete") setTimeout(go, 300); else addEventListener("load", function () { setTimeout(go, 300); });
  setInterval(go, 500);
})();
