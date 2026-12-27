/* Scheda "Scopri il Friuli Venezia Giulia" in fondo alla pagina Scopri (/discover): collega alla sottopagina dedicata. */
(function () {
  var isEv = /^\/(it|en|de|sl)\/events\/?$/.test(location.pathname);
  if (!isEv && !/^\/(it|en|de|sl)\/discover\/?$/.test(location.pathname)) return;
  var lg = (document.documentElement.lang || "it").slice(0, 2);
  var T = {
    it: ["Territorio e cultura", "Scopri il Friuli Venezia Giulia", "Sette aree, patrimonio UNESCO, lingue, sapori e riferimenti istituzionali della regione, con Pordenone come porta d'accesso.", "Entra nella sezione", "/it/scopri-il-friuli-venezia-giulia"],
    en: ["Land and culture", "Discover Friuli Venezia Giulia", "Seven areas, UNESCO heritage, languages, food and institutional references of the region, with Pordenone as the gateway.", "Open the section", "/en/discover-friuli-venezia-giulia"],
    de: ["Land und Kultur", "Friaul-Julisch Venetien entdecken", "Sieben Gebiete, UNESCO-Erbe, Sprachen, Küche und offizielle Anlaufstellen der Region, mit Pordenone als Tor.", "Bereich öffnen", "/de/discover-friuli-venezia-giulia"],
    sl: ["Dežela in kultura", "Odkrijte Furlanijo - Julijsko krajino", "Sedem območij, Unescova dediščina, jeziki, kulinarika in uradne reference dežele, s Pordenonom kot vstopnimi vrati.", "Odprite razdelek", "/sl/discover-friuli-venezia-giulia"]
  }[lg] || null;
  if (!T) return;
  var tries = 0;
  if (isEv) tries = 999;
  function hydrated() {
    var f = document.querySelector("footer");
    return !self.__next_f || performance.now() > 10000 || (!!f && Object.keys(f).some(function (k) { return k.indexOf("__reactFiber") === 0; }));
  }
  function build() {
    if (!hydrated()) return false;
    if (document.getElementById("fvg-card")) return true;
    var main = document.querySelector("main");
    if (!main) return false;
    var s = document.createElement("section");
    s.id = "fvg-card"; s.setAttribute("aria-labelledby", "fvg-card-h");
    s.style.cssText = "background:#13294b;color:#f4f1ea;padding:clamp(2.5rem,6vw,4rem) 0;border-top:1px solid rgba(227,180,95,.25)";
    s.innerHTML = '<div class="container-page"><a href="' + T[4] + '" style="display:block;max-width:56rem;padding:clamp(1.4rem,4vw,2.2rem);border:1px solid rgba(227,180,95,.5);background:linear-gradient(135deg,rgba(47,111,181,.28),rgba(15,33,61,.6));color:#f4f1ea;text-decoration:none"><span style="display:block;font:600 .72rem/1.2 system-ui;letter-spacing:.16em;text-transform:uppercase;color:#e3b45f">' + T[0] + '</span><span id="fvg-card-h" role="heading" aria-level="2" style="display:block;margin:.5rem 0 .6rem;font-family:var(--font-display,Georgia,serif);font-size:clamp(1.7rem,4vw,2.4rem);line-height:1.1">' + T[1] + '</span><span style="display:block;line-height:1.65;max-width:42rem;color:rgba(244,241,234,.9)">' + T[2] + '</span><span style="display:inline-block;margin-top:1rem;padding:.8rem 1.2rem;background:#e3b45f;color:#0f213d;font:600 .72rem/1 system-ui;letter-spacing:.14em;text-transform:uppercase">' + T[3] + ' &rarr;</span></a></div>';
    main.appendChild(s); return true;
  }
  if (!isEv) {
    var iv = setInterval(function () { if (build() || ++tries > 40) clearInterval(iv); }, 250);
    build();
  }

  if (isEv) {
    var E = {
      it: ["Eventi in Regione", "Gli eventi in Friuli Venezia Giulia: cultura, mostre, musica, sport e sagre, aggiornati ogni settimana.", "/it/scopri-il-friuli-venezia-giulia#eventi"],
      en: ["Events in the Region", "Events across Friuli Venezia Giulia: culture, exhibitions, music, sport and local festivals, updated weekly.", "/en/discover-friuli-venezia-giulia#eventi"],
      de: ["Veranstaltungen in der Region", "Veranstaltungen in Friaul-Julisch Venetien: Kultur, Ausstellungen, Musik, Sport und Volksfeste, wöchentlich aktualisiert.", "/de/discover-friuli-venezia-giulia#eventi"],
      sl: ["Dogodki v deželi", "Dogodki v Furlaniji - Julijski krajini: kultura, razstave, glasba, šport in ljudske veselice, tedensko posodobljeni.", "/sl/discover-friuli-venezia-giulia#eventi"]
    }[lg];
    var n2 = 0;
    var iv2 = setInterval(function () {
      if (++n2 > 60) { clearInterval(iv2); return; }
      var main = document.querySelector("main");
      if (!main || !main.children.length || !hydrated()) return;
      /* Ordine voluto: intestazione, meteo, link Eventi in Regione, riquadro di ricerca eventi. */
      var anchor = document.getElementById("pce-meteo-wrap") || main.querySelector(":scope > header") || main.children[0];
      var d = document.getElementById("fvg-ev-link");
      if (!d) {
        d = document.createElement("div");
        d.id = "fvg-ev-link"; d.className = "container-page"; d.style.cssText = "padding-top:1rem;padding-bottom:1.5rem";
        d.innerHTML = '<a href="' + E[2] + '" style="display:flex;flex-wrap:wrap;align-items:center;gap:.6rem 1.2rem;padding:1rem 1.3rem;border:1px solid rgba(227,180,95,.6);background:#0f213d;text-decoration:none;color:#f4f1ea"><span style="display:inline-block;padding:.75rem 1.1rem;background:#e3b45f;color:#0f213d;font:600 .72rem/1 system-ui;letter-spacing:.14em;text-transform:uppercase">' + E[0] + ' &rarr;</span><span style="flex:1 1 16rem;line-height:1.5">' + E[1] + '</span></a>'
          + '<p style="margin:.8rem 0 0;line-height:1.5">' + {it: "Informazioni e biglietti sugli eventi in regione", en: "Information and tickets for events in the region", de: "Infos und Tickets zu Veranstaltungen in der Region", sl: "Informacije in vstopnice za dogodke v deželi"}[lg] + ': <a href="https://www.mentelocale.it/pordenone/" target="_blank" rel="noopener noreferrer" style="color:inherit;text-decoration:underline">mentelocale Pordenone</a></p>';
      }
      if (anchor !== d && d.previousElementSibling !== anchor) anchor.insertAdjacentElement("afterend", d);
    }, 500);
  }
})();
