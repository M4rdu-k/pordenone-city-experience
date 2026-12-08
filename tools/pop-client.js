/* Dati sulla popolazione di Pordenone nella pagina Mappa — Pordenone City Experience (MNC Software Development).
   Sorgente del client: tools/apply_patch_*zz2.py lo incorpora nel Worker. Dati forniti dalla redazione. */
(function () {
  if (window.__pop) return; window.__pop = 1;
  var PATH = /^\/(it|en|de|sl)\/map\/?$/;
  var N = { latest: 52896, dens: 1384, jan: 52744, men: 25718, women: 27026, foreign: 8270 };
  var TX = {
    it: { l: "it-IT", eb: "Dati", h: "Popolazione di Pordenone", lead: "Comune di Pordenone (città): gli ultimi dati demografici disponibili.",
      c1: "Ultimo rilevamento mensile", d1: "31 maggio 2026", u1: "abitanti", dn: "Densità di circa", du: "ab./km²",
      c2: "Bilancio ufficiale a inizio anno", d2: "1° gennaio 2026", men: "Uomini", women: "Donne", gb: "Suddivisione per genere",
      fo: "Cittadini di origine straniera", fa: "circa", of: "della popolazione", note: "Dati forniti dalla redazione del sito. Le percentuali sono calcolate sui dati indicati.",
      listen: "Ascolta", stop: "Ferma", say: function (n) { return "Popolazione di Pordenone. Ultimo rilevamento mensile, 31 maggio 2026: " + n(N.latest) + " abitanti, densità di circa " + n(N.dens) + " abitanti per chilometro quadrato. Bilancio ufficiale al primo gennaio 2026: " + n(N.jan) + " abitanti, " + n(N.men) + " uomini e " + n(N.women) + " donne. I cittadini di origine straniera sono circa " + n(N.foreign) + "."; } },
    en: { l: "en-GB", eb: "Data", h: "Population of Pordenone", lead: "Municipality of Pordenone (the city): the latest available demographic data.",
      c1: "Latest monthly count", d1: "31 May 2026", u1: "inhabitants", dn: "Density of about", du: "inh./km²",
      c2: "Official year-start figure", d2: "1 January 2026", men: "Men", women: "Women", gb: "Breakdown by gender",
      fo: "Citizens of foreign origin", fa: "about", of: "of the population", note: "Data supplied by the site's editors. Percentages are calculated from the figures shown.",
      listen: "Listen", stop: "Stop", say: function (n) { return "Population of Pordenone. Latest monthly count, 31 May 2026: " + n(N.latest) + " inhabitants, a density of about " + n(N.dens) + " inhabitants per square kilometre. Official figure at 1 January 2026: " + n(N.jan) + " inhabitants, " + n(N.men) + " men and " + n(N.women) + " women. Citizens of foreign origin number about " + n(N.foreign) + "."; } },
    de: { l: "de-DE", eb: "Daten", h: "Bevölkerung von Pordenone", lead: "Gemeinde Pordenone (die Stadt): die neuesten verfügbaren demografischen Daten.",
      c1: "Letzte monatliche Erhebung", d1: "31. Mai 2026", u1: "Einwohner", dn: "Dichte von etwa", du: "Einw./km²",
      c2: "Offizielle Bilanz zu Jahresbeginn", d2: "1. Januar 2026", men: "Männer", women: "Frauen", gb: "Aufteilung nach Geschlecht",
      fo: "Bürger ausländischer Herkunft", fa: "etwa", of: "der Bevölkerung", note: "Daten von der Redaktion der Website. Die Prozentwerte sind aus den angegebenen Zahlen berechnet.",
      listen: "Anhören", stop: "Stopp", say: function (n) { return "Bevölkerung von Pordenone. Letzte monatliche Erhebung, 31. Mai 2026: " + n(N.latest) + " Einwohner, eine Dichte von etwa " + n(N.dens) + " Einwohnern pro Quadratkilometer. Offizielle Bilanz zum 1. Januar 2026: " + n(N.jan) + " Einwohner, davon " + n(N.men) + " Männer und " + n(N.women) + " Frauen. Bürger ausländischer Herkunft: etwa " + n(N.foreign) + "."; } },
    sl: { l: "sl-SI", eb: "Podatki", h: "Prebivalstvo Pordenona", lead: "Občina Pordenone (mesto): najnovejši razpoložljivi demografski podatki.",
      c1: "Zadnja mesečna ugotovitev", d1: "31. maj 2026", u1: "prebivalcev", dn: "Gostota približno", du: "preb./km²",
      c2: "Uradna bilanca ob začetku leta", d2: "1. januar 2026", men: "Moški", women: "Ženske", gb: "Razčlenitev po spolu",
      fo: "Državljani tujega porekla", fa: "približno", of: "prebivalstva", note: "Podatke je posredovala uredništvo spletnega mesta. Odstotki so izračunani iz navedenih podatkov.",
      listen: "Poslušaj", stop: "Ustavi", say: function (n) { return "Prebivalstvo Pordenona. Zadnja mesečna ugotovitev, 31. maj 2026: " + n(N.latest) + " prebivalcev, gostota približno " + n(N.dens) + " prebivalcev na kvadratni kilometer. Uradna bilanca 1. januarja 2026: " + n(N.jan) + " prebivalcev, " + n(N.men) + " moških in " + n(N.women) + " žensk. Državljanov tujega porekla je približno " + n(N.foreign) + "."; } }
  };
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  var CSS = ".pop{background:#101C2D;color:#F4F1EA}.pop *{box-sizing:border-box}.pop-in{max-width:80rem;margin:0 auto;padding:4rem 1.25rem}" +
    ".pop-eb{display:flex;align-items:center;gap:1rem;font:600 .75rem/1 var(--font-sans,system-ui);letter-spacing:.18em;text-transform:uppercase;color:#D8BB83}.pop-eb:before{content:'';width:2.5rem;height:1px;background:#D8BB83}" +
    ".pop h2{font-size:clamp(2rem,5vw,3.2rem);line-height:1.05;margin:1rem 0 0;color:#F4F1EA}.pop-lead{max-width:42rem;margin:.9rem 0 0;font-size:1.02rem;line-height:1.6;color:#cfd6e0}" +
    ".pop-grid{display:grid;gap:1.25rem;margin-top:2rem}@media(min-width:900px){.pop-grid{grid-template-columns:1fr 1fr}}" +
    ".pop-card{border:1px solid rgba(216,187,131,.45);padding:1.5rem;background:rgba(244,241,234,.04)}" +
    ".pop-k{margin:0;font:600 .72rem/1.3 var(--font-sans,system-ui);letter-spacing:.14em;text-transform:uppercase;color:#D8BB83}.pop-d{margin:.25rem 0 0;font-size:.95rem;color:#cfd6e0}" +
    ".pop-big{margin:.9rem 0 0;font-family:var(--font-display,Georgia,serif);font-size:clamp(2.6rem,7vw,4rem);line-height:1;color:#F4F1EA}.pop-big small{font-size:1rem;color:#cfd6e0;font-family:var(--font-sans,system-ui);margin-left:.4rem}" +
    ".pop-sub{margin:.8rem 0 0;font-size:1rem;color:#F4F1EA}.pop-sub b{color:#D8BB83;font-weight:600}" +
    ".pop-bar{display:flex;height:1.1rem;margin:1.1rem 0 .5rem;border:1px solid rgba(244,241,234,.5);overflow:hidden}.pop-bar i{display:block;height:100%}.pop-m{background:#D8BB83}.pop-w{background:#F4F1EA}" +
    ".pop-leg{display:flex;flex-wrap:wrap;gap:.4rem 1.4rem;margin:0;padding:0;list-style:none;font-size:.95rem}.pop-leg li{display:flex;align-items:center;gap:.5rem}.pop-leg span{width:.8rem;height:.8rem;border:1px solid #F4F1EA;display:inline-block}" +
    ".pop-fo{margin:1.1rem 0 0;padding-top:1rem;border-top:1px solid rgba(244,241,234,.2);font-size:1rem}.pop-fo b{font-size:1.4rem;color:#D8BB83;font-weight:600}" +
    ".pop-note{margin:1.5rem 0 0;font-size:.8rem;color:#aab4c2}.pop-btn{min-height:2.75rem;margin-top:1.25rem;padding:0 1rem;border:1px solid #D8BB83;background:transparent;color:#F4F1EA;font:600 .75rem/1 var(--font-sans,system-ui);letter-spacing:.1em;text-transform:uppercase;cursor:pointer}.pop-btn:hover,.pop-btn[aria-pressed=true]{background:#D8BB83;color:#101C2D}.pop-btn:focus-visible{outline:3px solid #F4F1EA;outline-offset:2px}";
  function build(loc) {
    var t = TX[loc], nf = function (v) { return String(v).replace(/\B(?=(\d{3})+(?!\d))/g, loc === "en" ? "," : "."); };
    var pc = function (v) { try { return (v / N.jan * 100).toLocaleString(t.l, { minimumFractionDigits: 1, maximumFractionDigits: 1 }) + "%"; } catch (e) { return ""; } };
    var sec = document.createElement("section"); sec.id = "popolazione"; sec.className = "pop"; sec.setAttribute("aria-labelledby", "pop-h");
    var mw = (N.men / N.jan * 100).toFixed(2), ww = (N.women / N.jan * 100).toFixed(2);
    var canSay = "speechSynthesis" in window;
    sec.innerHTML = "<style>" + CSS + '</style><div class="pop-in"><p class="pop-eb">' + esc(t.eb) + '</p><h2 id="pop-h">' + esc(t.h) + '</h2><p class="pop-lead">' + esc(t.lead) + "</p>" +
      '<div class="pop-grid"><article class="pop-card"><p class="pop-k">' + esc(t.c1) + '</p><p class="pop-d">' + esc(t.d1) + '</p><p class="pop-big">' + nf(N.latest) + "<small>" + esc(t.u1) + '</small></p><p class="pop-sub">' + esc(t.dn) + " <b>" + nf(N.dens) + "</b> " + esc(t.du) + "</p></article>" +
      '<article class="pop-card"><p class="pop-k">' + esc(t.c2) + '</p><p class="pop-d">' + esc(t.d2) + '</p><p class="pop-big">' + nf(N.jan) + "<small>" + esc(t.u1) + "</small></p>" +
      '<div class="pop-bar" role="img" aria-label="' + esc(t.gb + ": " + t.men + " " + nf(N.men) + " (" + pc(N.men) + "), " + t.women + " " + nf(N.women) + " (" + pc(N.women) + ")") + '"><i class="pop-m" style="width:' + mw + '%"></i><i class="pop-w" style="width:' + ww + '%"></i></div>' +
      '<ul class="pop-leg"><li><span style="background:#D8BB83"></span>' + esc(t.men) + " <b>" + nf(N.men) + "</b> (" + pc(N.men) + ')</li><li><span style="background:#F4F1EA"></span>' + esc(t.women) + " <b>" + nf(N.women) + "</b> (" + pc(N.women) + ")</li></ul>" +
      '<p class="pop-fo">' + esc(t.fo) + ": " + esc(t.fa) + " <b>" + nf(N.foreign) + "</b> (" + pc(N.foreign) + " " + esc(t.of) + ")</p></article></div>" +
      '<p class="pop-note">' + esc(t.note) + "</p>" + (canSay ? '<button type="button" class="pop-btn" id="pop-say" aria-pressed="false">' + esc(t.listen) + "</button>" : "") + "</div>";
    var b = sec.querySelector("#pop-say");
    if (b) b.addEventListener("click", function () {
      try {
        if (speechSynthesis.speaking) { speechSynthesis.cancel(); b.setAttribute("aria-pressed", "false"); b.textContent = t.listen; return; }
        var u = new SpeechSynthesisUtterance(t.say(nf)); u.lang = t.l; u.onend = u.onerror = function () { b.setAttribute("aria-pressed", "false"); b.textContent = t.listen; };
        speechSynthesis.speak(u); b.setAttribute("aria-pressed", "true"); b.textContent = t.stop;
      } catch (e) {}
    });
    return sec;
  }
  function go() {
    if (window.__pceReady && !window.__pceReady()) return;
    try {
      var m = PATH.exec(location.pathname), cur = document.getElementById("popolazione");
      if (!m) { if (cur) { try { speechSynthesis.cancel(); } catch (e) {} cur.remove(); } return; }
      if (cur && cur.dataset.loc === m[1]) return;
      if (cur) cur.remove();
      var anchor = document.getElementById("c3d"); if (!anchor || !anchor.parentNode) return;
      var sec = build(m[1]); sec.dataset.loc = m[1]; anchor.parentNode.insertBefore(sec, anchor.nextSibling);
    } catch (e) {}
  }
  if (document.readyState === "complete") setTimeout(go, 400); else addEventListener("load", function () { setTimeout(go, 400); });
  setInterval(go, 600);
})();
