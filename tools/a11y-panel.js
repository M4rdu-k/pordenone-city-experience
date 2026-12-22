/* Pannello "Accessibilità" (WCAG 2.2 AA / EN 301 549): dimensione e spaziatura del testo, alto contrasto,
   font leggibile, link sottolineati, riduzione animazioni, lettura ad alta voce nelle 4 lingue.
   Le preferenze restano solo sul dispositivo (localStorage). MNC Software Development */
(function () {
  if (window.__pceA11y) return; window.__pceA11y = 1;
  var D = document, H = D.documentElement, KEY = "pce-a11y";
  var L = {
    it: { btn: "Accessibilità", title: "Preferenze di accessibilità", close: "Chiudi", size: "Dimensione del testo", sm: "Riduci testo", rs: "Testo standard", lg: "Ingrandisci testo",
      hc: "Alto contrasto", sp: "Spaziatura del testo", ft: "Font leggibile", ul: "Sottolinea i link", rm: "Riduci le animazioni", read: "Ascolta la pagina", stop: "Ferma la lettura", reset: "Ripristina", more: "Dichiarazione di accessibilità",
      ck: "Questo sito usa solo cookie tecnici necessari alla navigazione e a ricordare la lingua scelta. Non usiamo cookie di profilazione né di marketing: non c’è nulla da accettare o rifiutare.", ckOk: "Ho capito", ckMore: "Informativa privacy e cookie", ckT: "Informativa sui cookie", on: "attivo", off: "non attivo", nov: "Nessuna voce vocale per questa lingua sul dispositivo: userò quella predefinita.", nos: "Lettura vocale non disponibile su questo browser.", slug: "accessibilita", lang: "it-IT" },
    en: { btn: "Accessibility", title: "Accessibility preferences", close: "Close", size: "Text size", sm: "Smaller text", rs: "Standard text", lg: "Larger text",
      hc: "High contrast", sp: "Text spacing", ft: "Readable font", ul: "Underline links", rm: "Reduce motion", read: "Listen to this page", stop: "Stop reading", reset: "Reset", more: "Accessibility statement",
      ck: "This site uses only technical cookies needed for browsing and to remember your chosen language. We do not use profiling or marketing cookies: there is nothing to accept or refuse.", ckOk: "Got it", ckMore: "Privacy and cookie notice", ckT: "Cookie notice", on: "on", off: "off", nov: "No speech voice for this language on your device: the default voice will be used.", nos: "Read aloud is not available in this browser.", slug: "accessibility", lang: "en-GB" },
    de: { btn: "Barrierefreiheit", title: "Einstellungen zur Barrierefreiheit", close: "Schließen", size: "Textgröße", sm: "Text verkleinern", rs: "Standardtext", lg: "Text vergrößern",
      hc: "Hoher Kontrast", sp: "Textabstände", ft: "Gut lesbare Schrift", ul: "Links unterstreichen", rm: "Bewegung reduzieren", read: "Seite vorlesen", stop: "Vorlesen beenden", reset: "Zurücksetzen", more: "Erklärung zur Barrierefreiheit",
      ck: "Diese Website verwendet nur technische Cookies, die für die Navigation und zum Speichern der gewählten Sprache nötig sind. Wir verwenden keine Profiling- oder Marketing-Cookies: Es gibt nichts zu akzeptieren oder abzulehnen.", ckOk: "Verstanden", ckMore: "Datenschutz- und Cookie-Hinweis", ckT: "Cookie-Hinweis", on: "an", off: "aus", nov: "Für diese Sprache ist keine Sprachausgabe auf dem Gerät vorhanden: Es wird die Standardstimme verwendet.", nos: "Vorlesen ist in diesem Browser nicht verfügbar.", slug: "accessibility", lang: "de-DE" },
    sl: { btn: "Dostopnost", title: "Nastavitve dostopnosti", close: "Zapri", size: "Velikost besedila", sm: "Manjše besedilo", rs: "Standardno besedilo", lg: "Večje besedilo",
      hc: "Visok kontrast", sp: "Razmik besedila", ft: "Berljiva pisava", ul: "Podčrtaj povezave", rm: "Zmanjšaj animacije", read: "Poslušaj stran", stop: "Ustavi branje", reset: "Ponastavi", more: "Izjava o dostopnosti",
      ck: "Ta spletna stran uporablja samo tehnične piškotke, potrebne za brskanje in za pomnjenje izbranega jezika. Ne uporabljamo piškotkov za profiliranje ali trženje: ničesar ni treba sprejeti ali zavrniti.", ckOk: "Razumem", ckMore: "Obvestilo o zasebnosti in piškotkih", ckT: "Obvestilo o piškotkih", on: "vklopljeno", off: "izklopljeno", nov: "Za ta jezik na napravi ni glasu za branje: uporabljen bo privzeti glas.", nos: "Branje na glas v tem brskalniku ni na voljo.", slug: "accessibility", lang: "sl-SI" }
  };
  var lg = (H.lang || "it").slice(0, 2); if (!L[lg]) lg = "it"; var T = L[lg];
  var S = { t: 0, hc: 0, sp: 0, ft: 0, ul: 0, rm: 0 };
  try { var st = JSON.parse(localStorage.getItem(KEY) || "null"); if (st) for (var k in S) if (typeof st[k] === "number") S[k] = st[k]; else if (st[k] === true) S[k] = 1; } catch (e) {}
  var stored = false; try { stored = !!localStorage.getItem(KEY); } catch (e) {}
  if (!stored) { try { if (matchMedia("(prefers-contrast: more)").matches) S.hc = 1; if (matchMedia("(prefers-reduced-motion: reduce)").matches) S.rm = 1; } catch (e) {} }
  var SIZES = [100, 115, 130, 150, 175];
  var css = D.createElement("style");
  css.textContent =
    "html.ck-on body>footer{padding-bottom:var(--ckh,6rem)}footer a{display:inline-block;padding:.35rem 0;min-height:1.5rem}.pv-tw{max-width:100%}" +
    "html.a11y-hc legend,html.a11y-hc fieldset{color:#fff!important;background:#000!important}html.a11y-hc a{background-color:#000!important;border:2px solid #fff!important;padding:.15em .4em}html.a11y-hc footer a{border-width:0;padding:.35rem 0}" +
    "#ck-b{position:fixed;left:0;right:0;bottom:0;z-index:69;background:#071b51;color:#f4f1ea;border-top:2px solid #e3b45f;padding:.9rem max(1rem,env(safe-area-inset-left)) .9rem;display:flex;flex-wrap:wrap;gap:.6rem 1rem;align-items:center;font:400 .9rem/1.45 Inter,system-ui,sans-serif}#ck-b p{margin:0;flex:1 1 20rem}#ck-b a{color:#f6d27a;text-decoration:underline;text-underline-offset:3px;display:inline-block;padding:.5rem 0;min-height:2.75rem}#ck-b button{min-height:2.75rem;padding:.45rem 1.2rem;border-radius:.55rem;border:2px solid #e3b45f;background:#e3b45f;color:#071b51;font:700 .9rem/1.2 Inter,system-ui,sans-serif;cursor:pointer}#ck-b button:focus-visible,#ck-b a:focus-visible{outline:3px solid #fff;outline-offset:2px}" +
    "html.ck-on body>#a11y-fab{bottom:calc(var(--ckh,6rem) + .75rem)}html.ck-on #a11y-p{max-height:calc(100svh - var(--ckh,6rem) - 6rem)}html.ck-on{scroll-padding-bottom:9rem}html.a11y-hc #ck-b{background:#000!important;border-color:#fff!important}html.a11y-hc #ck-b button{background:#ffeb3b!important;color:#000!important;border-color:#ffeb3b!important}" +
    "html.a11y-hc,html.a11y-hc body{background:#000!important;color:#fff!important}" +
    "html.a11y-hc *:not(svg):not(svg *):not(canvas):not(img):not(video){background-image:none!important;text-shadow:none!important;box-shadow:none!important;border-color:#fff!important}" +
    "html.a11y-hc :where(div,section,header,footer,main,nav,article,aside,li,ul,ol,p,span,h1,h2,h3,h4,h5,h6,td,th,tr,table,form,details,summary,dialog,label,figure,figcaption,blockquote,dl,dt,dd,small,strong,em,time):not([aria-hidden=true]){background-color:#000!important;color:#fff!important}" +
    "html.a11y-hc [aria-hidden=true]:not(svg):not(svg *){background:transparent!important}" +
    "html.a11y-hc a{color:#ffeb3b!important;text-decoration:underline!important}html.a11y-hc a:visited{color:#e1bee7!important}" +
    "html.a11y-hc button,html.a11y-hc input,html.a11y-hc select,html.a11y-hc textarea,html.a11y-hc [role=button]{background:#000!important;color:#fff!important;border:2px solid #fff!important}" +
    "html.a11y-hc a:focus-visible,html.a11y-hc button:focus-visible,html.a11y-hc [tabindex]:focus-visible,html.a11y-hc summary:focus-visible{outline:3px solid #00e5ff!important;outline-offset:3px!important}" +
    "html.a11y-hc img{filter:contrast(1.1)}" +
    "html.a11y-sp body *{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}html.a11y-sp p{margin-bottom:2em!important}" +
    "html.a11y-ft body *:not(svg):not(svg *){font-family:Verdana,Tahoma,'Trebuchet MS',Arial,sans-serif!important;font-style:normal!important}" +
    "html.a11y-ul a{text-decoration:underline!important;text-underline-offset:3px!important}" +
    "html.a11y-rm *,html.a11y-rm *::before,html.a11y-rm *::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}html.a11y-rm .mo-pre{opacity:1!important;transform:none!important}" +
    "#a11y-fab{flex:none;min-width:2.75rem;min-height:2.75rem;display:inline-flex;align-items:center;justify-content:center;gap:.45rem;padding:.25rem .5rem;border-radius:.4rem;border:1px solid #e3b45f;background:#071b51;color:#f4f1ea;font:600 .8rem/1 Inter,system-ui,sans-serif;cursor:pointer}body>#a11y-fab{position:fixed;right:max(.75rem,env(safe-area-inset-right));bottom:max(.75rem,env(safe-area-inset-bottom));z-index:70}" +
    "#a11y-fab:hover{background:#e3b45f;color:#071b51}#a11y-fab svg{flex:none}@media (max-width:899px){#a11y-fab{padding:.25rem}#a11y-fab>span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}}header a[aria-label='Pordenone City Experience']{min-width:0;overflow:hidden}@media (max-width:639px){header .container-page.h-20{gap:.5rem}header a[aria-label='Pordenone City Experience']{gap:.5rem}header a[aria-label='Pordenone City Experience'] .font-display{font-size:19px;letter-spacing:.11em}header a[aria-label='Pordenone City Experience'] .label{white-space:nowrap;letter-spacing:.02em}}@media (max-width:379px){header .container-page button[aria-controls='mobile-menu']::after,header .container-page .atl-menu summary::after{display:none}header .container-page button[aria-controls='mobile-menu'],header .container-page .atl-menu summary{min-width:3rem;padding-inline:.5rem!important;gap:0}}@media (max-width:339px){header a[aria-label='Pordenone City Experience'] .font-display{font-size:17px;letter-spacing:.07em}header a[aria-label='Pordenone City Experience'] span[aria-hidden=true]{display:none}}" +
    "#a11y-p{position:fixed;right:max(.75rem,env(safe-area-inset-right));top:5.25rem;z-index:71;width:min(22rem,calc(100vw - 1.5rem));max-height:calc(100svh - 6rem);overflow:auto;background:#071b51;color:#f4f1ea;border:2px solid #e3b45f;border-radius:.9rem;padding:1rem;font:400 .95rem/1.45 Inter,system-ui,sans-serif;box-shadow:0 10px 40px rgba(0,0,0,.5)}" +
    "@media (max-width:639px){html.a11y-big header a[aria-label='Pordenone City Experience']>span{display:none}}#ck-b{max-height:60svh;overflow:auto}#a11y-p[hidden]{display:none}#a11y-p h2{margin:0 0 .6rem;font:600 1.05rem/1.25 Inter,system-ui,sans-serif;color:#f6d27a}" +
    "#a11y-p .a-row{display:flex;gap:.5rem;margin:.4rem 0 .8rem}#a11y-p button{min-height:2.75rem;min-width:2.75rem;padding:.45rem .8rem;border-radius:.55rem;border:2px solid #8a93a3;background:#16253a;color:#f4f1ea;font:600 .9rem/1.2 Inter,system-ui,sans-serif;cursor:pointer;text-align:left}" +
    "#a11y-p .a-row button{flex:1;text-align:center}#a11y-p button[aria-pressed=true]{background:#e3b45f;color:#071b51;border-color:#e3b45f}#a11y-p .a-grid{display:grid;gap:.5rem}" +
    "#a11y-p button:focus-visible,#a11y-fab:focus-visible,#a11y-p a:focus-visible{outline:3px solid #fff;outline-offset:2px;box-shadow:0 0 0 6px #071b51}" +
    "#a11y-p a{color:#f6d27a;text-decoration:underline;text-underline-offset:3px;display:inline-block;padding:.6rem 0;min-height:2.75rem}#a11y-p .a-sub{margin:.2rem 0 0;font-weight:600}#a11y-p .a-x{position:absolute;right:.6rem;top:.6rem;min-width:2.75rem;text-align:center}" +
    "html.a11y-hc #a11y-fab,html.a11y-hc #a11y-p{background:#000!important;border-color:#fff!important}html.a11y-hc #a11y-p button[aria-pressed=true]{background:#ffeb3b!important;color:#000!important;border-color:#ffeb3b!important}" +
    "html.a11y-sp #a11y-p *,html.a11y-sp #a11y-fab{letter-spacing:normal!important;word-spacing:normal!important}" +
    "@media print{#a11y-fab,#a11y-p{display:none!important}}";
  D.head.appendChild(css);
  function apply(save) {
    var c = H.classList;
    c.toggle("a11y-hc", !!S.hc); c.toggle("a11y-sp", !!S.sp); c.toggle("a11y-ft", !!S.ft); c.toggle("a11y-ul", !!S.ul); c.toggle("a11y-rm", !!S.rm);
    H.style.fontSize = S.t ? SIZES[S.t] + "%" : ""; c.toggle("a11y-big", S.t > 1);
    if (save) { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
    refresh();
  }
  var fab, panel, live, btns = {};
  function say(m) { if (live) { live.textContent = ""; setTimeout(function () { live.textContent = m; }, 40); } }
  function mk(tag, attrs, txt) { var e = D.createElement(tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (txt) e.textContent = txt; return e; }
  function refresh() { if (!panel) return; ["hc", "sp", "ft", "ul", "rm"].forEach(function (k) { btns[k].setAttribute("aria-pressed", S[k] ? "true" : "false"); }); btns.sm.disabled = S.t <= 0; btns.lg.disabled = S.t >= SIZES.length - 1; btns.sm.style.opacity = btns.sm.disabled ? ".5" : ""; btns.lg.style.opacity = btns.lg.disabled ? ".5" : ""; }
  /* lettura ad alta voce a frasi (evita l'interruzione dei testi lunghi) */
  var reading = false;
  function chunks(txt) { var out = [], parts = txt.replace(/\s+/g, " ").match(/[^.!?;:]+[.!?;:]*\s*/g) || [txt], cur = ""; parts.forEach(function (p) { if ((cur + p).length > 200 && cur) { out.push(cur); cur = p; } else cur += p; }); if (cur) out.push(cur); return out; }
  function stopRead() { reading = false; try { speechSynthesis.cancel(); } catch (e) {} if (btns.read) { btns.read.setAttribute("aria-pressed", "false"); btns.read.lastChild.textContent = T.read; } }
  function startRead() {
    if (!("speechSynthesis" in window)) { say(T.nos); return; }
    var m = D.getElementById("main") || D.querySelector("main") || D.body; var pl = (m.getAttribute("lang") || H.lang || T.lang); var tag = pl.length === 2 ? (L[pl] ? L[pl].lang : pl) : pl;
    var q = chunks(m.innerText || ""); if (!q.length) return;
    var vs = speechSynthesis.getVoices(), v = null; for (var i = 0; i < vs.length; i++) if (vs[i].lang && vs[i].lang.toLowerCase().indexOf(tag.slice(0, 2).toLowerCase()) === 0) { v = vs[i]; if (vs[i].lang.toLowerCase() === tag.toLowerCase()) break; }
    if (!v && vs.length) say(T.nov);
    speechSynthesis.cancel(); reading = true; btns.read.setAttribute("aria-pressed", "true"); btns.read.lastChild.textContent = T.stop; var idx = 0;
    (function next() { if (!reading || idx >= q.length) { stopRead(); return; } var u = new SpeechSynthesisUtterance(q[idx++]); u.lang = tag; u.rate = .95; if (v) u.voice = v; u.onend = next; u.onerror = function () { stopRead(); }; speechSynthesis.speak(u); })();
  }
  function open(o) { panel.hidden = !o; fab.setAttribute("aria-expanded", o ? "true" : "false"); if (o) { panel.querySelector("button").focus(); } else { fab.focus(); } }
  function build() {
    var svg = '<svg viewBox="0 0 1000 1000" aria-hidden="true" focusable="false" style="width:1.75rem;height:1.75rem;flex:none;background:#fff;border-radius:50%"><g fill="none" stroke="#000" stroke-miterlimit="10" stroke-width="32.8947"><path d="M105.7,408.6c0,0,393.3,238.2,786.6,0"/><line x1="739.6" y1="876.6" x2="500" y2="520.2"/><line x1="260.2" y1="876.6" x2="500" y2="520.2"/></g><g fill="#53C2EE" stroke="#000" stroke-miterlimit="10" stroke-width="32.8947"><circle cx="500" cy="284.3" r="114.9"/><circle cx="932.2" cy="374.1" r="51.3"/><circle cx="67.6" cy="374.1" r="51.3"/><circle cx="739.6" cy="876.6" r="51.3"/><circle cx="260.2" cy="876.6" r="51.3"/></g><path fill="#000" d="M807.6,802.4c8.2,7.5,15.1,16.3,20.5,26.1c87.3-87,136.2-205.3,135.9-328.6c0-10.1-0.4-20.1-1-30.1c-9.9,3.2-20.3,4.8-30.8,4.8c-0.6,0-1.3,0-1.9,0c0.5,8.4,0.8,16.8,0.8,25.3C931.3,613.1,887,721.8,807.6,802.4z"/><path fill="#000" d="M498.6,932.4c-48.7,0.1-97-8.1-143-24.1c-3.5,10.6-8.8,20.5-15.5,29.4c103.1,37,216,36.8,319-0.7c-6.7-8.9-11.8-18.9-15.2-29.5C597.2,924,548.1,932.4,498.6,932.4z"/><path fill="#000" d="M67,474.7c-11.1-0.1-22.1-2-32.6-5.6c-0.7,10.2-1,20.5-1,30.9C33,623.5,82.1,741.9,169.6,829c0.4,0.4,0.8,0.8,1.2,1.2c5.2-9.9,11.9-18.9,20-26.5C110.8,723,66,613.7,66.3,500C66.3,491.5,66.5,483.1,67,474.7z"/><path fill="#000" d="M827.6,171c-181.7-181.7-476.3-181.7-658,0c0,0,0,0,0,0c-31.2,31.1-57.8,66.5-79.1,105.2c10.8,2.5,21.1,6.8,30.5,12.7c19.5-34.7,43.7-66.5,71.8-94.6c168.9-168.9,442.6-168.9,611.5,0c0,0,0,0,0,0c28.5,28.4,52.9,60.7,72.5,95.8c9.2-6.1,19.4-10.6,30.2-13.4C885.7,237.9,859,202.3,827.6,171z"/></svg>';
    fab = mk("button", { id: "a11y-fab", type: "button", "aria-expanded": "false", "aria-controls": "a11y-p", "aria-haspopup": "dialog" }); fab.innerHTML = svg; fab.appendChild(mk("span", {}, T.btn)); fab.setAttribute("title", T.btn);
    panel = mk("div", { id: "a11y-p", role: "dialog", "aria-labelledby": "a11y-t", hidden: "" });
    var x = mk("button", { type: "button", class: "a-x", "aria-label": T.close }, "×"); panel.appendChild(x);
    panel.appendChild(mk("h2", { id: "a11y-t" }, T.title));
    panel.appendChild(mk("p", { class: "a-sub", id: "a11y-sz" }, T.size));
    var row = mk("div", { class: "a-row", role: "group", "aria-labelledby": "a11y-sz" });
    btns.sm = mk("button", { type: "button", "aria-label": T.sm }, "A−"); btns.rs = mk("button", { type: "button", "aria-label": T.rs }, "A"); btns.lg = mk("button", { type: "button", "aria-label": T.lg }, "A+");
    row.appendChild(btns.sm); row.appendChild(btns.rs); row.appendChild(btns.lg); panel.appendChild(row);
    var g = mk("div", { class: "a-grid" });
    [["hc", T.hc], ["sp", T.sp], ["ft", T.ft], ["ul", T.ul], ["rm", T.rm]].forEach(function (a) { btns[a[0]] = mk("button", { type: "button", "aria-pressed": "false" }, a[1]); g.appendChild(btns[a[0]]); });
    btns.read = mk("button", { type: "button", "aria-pressed": "false" }); btns.read.appendChild(mk("span", { "aria-hidden": "true" }, "🔊 ")); btns.read.appendChild(mk("span", {}, T.read)); g.appendChild(btns.read);
    btns.reset = mk("button", { type: "button" }, T.reset); g.appendChild(btns.reset); panel.appendChild(g);
    var a = mk("a", { href: "/" + lg + "/" + T.slug }, T.more); panel.appendChild(a);
    live = mk("div", { role: "status", "aria-live": "polite", style: "position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap" }); panel.appendChild(live);
    D.body.appendChild(panel);
    place(0);
    fab.addEventListener("click", function () { open(panel.hidden); });
    x.addEventListener("click", function () { open(false); });
    btns.sm.addEventListener("click", function () { if (S.t > 0) { S.t--; apply(true); say(T.size + " " + SIZES[S.t] + "%"); } });
    btns.lg.addEventListener("click", function () { if (S.t < SIZES.length - 1) { S.t++; apply(true); say(T.size + " " + SIZES[S.t] + "%"); } });
    btns.rs.addEventListener("click", function () { S.t = 0; apply(true); say(T.size + " 100%"); });
    ["hc", "sp", "ft", "ul", "rm"].forEach(function (k, i) { btns[k].addEventListener("click", function () { S[k] = S[k] ? 0 : 1; apply(true); say(btns[k].textContent + ": " + (S[k] ? T.on : T.off)); }); });
    btns.read.addEventListener("click", function () { if (reading) stopRead(); else startRead(); });
    btns.reset.addEventListener("click", function () { S = { t: 0, hc: 0, sp: 0, ft: 0, ul: 0, rm: 0 }; stopRead(); apply(true); });
    D.addEventListener("keydown", function (e) { if (e.key === "Escape" && !panel.hidden) { e.preventDefault(); open(false); } });
    addEventListener("pagehide", stopRead);
    apply(false);
    banner();
  }
  /* nell'intestazione, prima di Menu; mai prima che React abbia idratato la pagina */
  function place(tries) {
    var ready = window.__pceReady ? window.__pceReady() : !self.__next_f;
    if (!ready && tries < 100) { setTimeout(function () { place(tries + 1); }, 100); return; }
    var c = D.querySelector("body header .container-page"), g = c && c.lastElementChild;
    if (g && g.tagName === "DIV") g.insertBefore(fab, g.lastElementChild); else D.body.appendChild(fab);
    D.querySelectorAll("a[hreflang][aria-label]").forEach(function (a) {
      var v = (a.textContent || "").trim(), l = a.getAttribute("aria-label");
      if (v && !new RegExp("^" + v.replace(/[^\wÀ-ÿ]/g, "") + "(?![A-Za-zÀ-ÿ])", "i").test(l)) a.setAttribute("aria-label", v + " - " + l);
    });
    if (!place.o) { place.o = new MutationObserver(function () { if (!fab.isConnected) place(0); }); place.o.observe(D.body, { childList: true, subtree: true }); }
  }
  function banner() {
    var seen = false; try { seen = localStorage.getItem("pce-ck-info") === "1"; } catch (e) {}
    if (seen || D.getElementById("ck-b")) return;
    var b = mk("div", { id: "ck-b", role: "region", "aria-label": T.ckT });
    b.appendChild(mk("p", {}, T.ck));
    b.appendChild(mk("a", { href: "/" + lg + "/privacy" }, T.ckMore));
    var ok = mk("button", { type: "button" }, T.ckOk); b.appendChild(ok); D.body.appendChild(b);
    function fit() { H.style.setProperty("--ckh", b.offsetHeight + "px"); }
    H.classList.add("ck-on"); fit(); addEventListener("resize", fit);
    ok.addEventListener("click", function () { try { localStorage.setItem("pce-ck-info", "1"); } catch (e) {} b.remove(); H.classList.remove("ck-on"); fab.focus(); });
  }
  H.classList.toggle("a11y-hc", !!S.hc); H.classList.toggle("a11y-sp", !!S.sp); H.classList.toggle("a11y-ft", !!S.ft); H.classList.toggle("a11y-ul", !!S.ul); H.classList.toggle("a11y-rm", !!S.rm); if (S.t) H.style.fontSize = SIZES[S.t] + "%"; H.classList.toggle("a11y-big", S.t > 1);
  if (D.body) build(); else addEventListener("DOMContentLoaded", build);
})();
