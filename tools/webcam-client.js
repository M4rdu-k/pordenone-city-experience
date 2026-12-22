/* Webcam Pordenone centro (fonte: Comune di Pordenone) incorporata nella pagina Mappa, con aggiornamento automatico. */
(function () {
  if (!/^\/(it|en|de|sl)\/map\/?$/.test(location.pathname)) return;
  var lg = (document.documentElement.lang || "it").slice(0, 2);
  var L = {
    it: { h: "Webcam: Pordenone centro", alt: "Immagine in diretta del centro di Pordenone dalla webcam del Comune", src: "Fonte: Comune di Pordenone", more: "Apri su WebcamFVG", now: "Aggiorna ora", pause: "Pausa aggiornamento automatico", play: "Riprendi aggiornamento automatico", upd: "Aggiornata alle", every: "si aggiorna ogni minuto", err: "Immagine non disponibile al momento." },
    en: { h: "Webcam: central Pordenone", alt: "Live image of central Pordenone from the municipal webcam", src: "Source: Comune di Pordenone", more: "Open on WebcamFVG", now: "Refresh now", pause: "Pause automatic refresh", play: "Resume automatic refresh", upd: "Updated at", every: "refreshes every minute", err: "Image not available right now." },
    de: { h: "Webcam: Pordenone Zentrum", alt: "Live-Bild des Zentrums von Pordenone von der Webcam der Stadt", src: "Quelle: Comune di Pordenone", more: "Auf WebcamFVG öffnen", now: "Jetzt aktualisieren", pause: "Automatische Aktualisierung pausieren", play: "Automatische Aktualisierung fortsetzen", upd: "Aktualisiert um", every: "aktualisiert sich jede Minute", err: "Bild derzeit nicht verfügbar." },
    sl: { h: "Spletna kamera: središče Pordenona", alt: "Posnetek središča Pordenona v živo s kamere občine", src: "Vir: Comune di Pordenone", more: "Odpri na WebcamFVG", now: "Osveži zdaj", pause: "Ustavi samodejno osveževanje", play: "Nadaljuj samodejno osveževanje", upd: "Posodobljeno ob", every: "osvežuje se vsako minuto", err: "Slika trenutno ni na voljo." }
  };
  var T = L[lg] || L.it, timer = null, paused = false;
  try { paused = matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}
  function build() {
    if (document.getElementById("pce-webcam-wrap")) return;
    var anchor = document.getElementById("pce-meteo-wrap") || (n++ > 12 ? document.querySelector("main > header") : null);
    if (!anchor) return;
    var w = document.createElement("section"); w.id = "pce-webcam-wrap"; w.className = "container-page"; w.style.cssText = "padding-top:1.5rem"; w.setAttribute("aria-labelledby", "pce-wc-h");
    w.innerHTML = '<div style="max-width:640px;background:linear-gradient(155deg,#123070,#071b51 70%);border:1px solid rgba(227,180,95,.45);border-radius:18px;padding:14px 16px;color:#f4f1ea;font:400 14px/1.4 system-ui,sans-serif">' +
      '<h2 id="pce-wc-h" style="margin:0 0 8px;font:600 15px/1.3 system-ui,sans-serif;color:#f6d27a">' + T.h + '</h2>' +
      '<div id="pce-wc-box" style="background:#0a121b;border-radius:12px;min-height:120px;overflow:hidden"><img id="pce-wc-img" alt="' + T.alt + '" style="display:block;width:100%;height:auto" decoding="async"></div>' +
      '<p id="pce-wc-err" hidden style="margin:8px 0 0">' + T.err + '</p>' +
      '<p style="margin:8px 0 0;font-size:12.5px;color:#c9d0db"><span id="pce-wc-t"></span> · ' + T.every + '</p>' +
      '<div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:8px"><button type="button" id="pce-wc-now" style="min-height:44px;padding:0 14px;border-radius:12px;border:1.5px solid #e3b45f;background:#e3b45f;color:#071b51;font:600 14px system-ui,sans-serif;cursor:pointer">' + T.now + '</button>' +
      '<button type="button" id="pce-wc-pause" aria-pressed="false" style="min-height:44px;padding:0 14px;border-radius:12px;border:1.5px solid #8a93a3;background:#16253a;color:#f4f1ea;font:600 14px system-ui,sans-serif;cursor:pointer"></button></div>' +
      '<p style="margin:8px 0 0;font-size:12.5px"><span style="color:#c9d0db">' + T.src + '</span> · <a href="https://www.webcamfvg.it/_it/vedi-webcam/pordeone-centro/144" target="_blank" rel="noopener noreferrer" style="color:#f6d27a;text-decoration:underline;text-underline-offset:3px;display:inline-block;padding:.5rem 0">' + T.more + '<span class="sr-only"> (' + ({ it: "si apre in una nuova scheda", en: "opens in a new tab", de: "öffnet in neuem Tab", sl: "odpre se v novem zavihku" }[lg] || "") + ')</span></a></p></div>';
    anchor.insertAdjacentElement("afterend", w);
    var img = w.querySelector("#pce-wc-img"), err = w.querySelector("#pce-wc-err"), tt = w.querySelector("#pce-wc-t"), pb = w.querySelector("#pce-wc-pause");
    function stamp() { var d = new Date(); tt.textContent = T.upd + " " + ("0" + d.getHours()).slice(-2) + ":" + ("0" + d.getMinutes()).slice(-2); }
    function load() { err.hidden = true; img.src = "/api/webcam/pordenone.jpg?t=" + Date.now(); }
    img.addEventListener("load", function () { stamp(); err.hidden = true; });
    img.addEventListener("error", function () { err.hidden = false; });
    function sync() { pb.textContent = paused ? T.play : T.pause; pb.setAttribute("aria-pressed", paused ? "true" : "false"); clearInterval(timer); if (!paused) timer = setInterval(function () { if (!document.hidden) load(); }, 60000); }
    pb.addEventListener("click", function () { paused = !paused; sync(); });
    w.querySelector("#pce-wc-now").addEventListener("click", load);
    document.addEventListener("visibilitychange", function () { if (!document.hidden && !paused) load(); });
    sync(); load();
  }
  var n = 0;
  var t = setInterval(function () { n++; build(); if (n > 40 || document.getElementById("pce-webcam-wrap")) clearInterval(t); }, 500);
  setInterval(build, 3000);
})();
