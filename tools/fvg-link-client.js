/* Scheda "Scopri il Friuli Venezia Giulia" in fondo alla pagina Scopri (/discover): collega alla sottopagina dedicata. */
(function () {
  if (!/^\/(it|en|de|sl)\/discover\/?$/.test(location.pathname)) return;
  var lg = (document.documentElement.lang || "it").slice(0, 2);
  var T = {
    it: ["Territorio e cultura", "Scopri il Friuli Venezia Giulia", "Sette aree, patrimonio UNESCO, lingue, sapori e riferimenti istituzionali della regione, con Pordenone come porta d'accesso.", "Entra nella sezione", "/it/scopri-il-friuli-venezia-giulia"],
    en: ["Land and culture", "Discover Friuli Venezia Giulia", "Seven areas, UNESCO heritage, languages, food and institutional references of the region, with Pordenone as the gateway.", "Open the section", "/en/discover-friuli-venezia-giulia"],
    de: ["Land und Kultur", "Friaul-Julisch Venetien entdecken", "Sieben Gebiete, UNESCO-Erbe, Sprachen, Küche und offizielle Anlaufstellen der Region, mit Pordenone als Tor.", "Bereich öffnen", "/de/discover-friuli-venezia-giulia"],
    sl: ["Dežela in kultura", "Odkrijte Furlanijo - Julijsko krajino", "Sedem območij, Unescova dediščina, jeziki, kulinarika in uradne reference dežele, s Pordenonom kot vstopnimi vrati.", "Odprite razdelek", "/sl/discover-friuli-venezia-giulia"]
  }[lg] || null;
  if (!T) return;
  var tries = 0;
  function build() {
    if (document.getElementById("fvg-card")) return true;
    var main = document.querySelector("main");
    if (!main) return false;
    var s = document.createElement("section");
    s.id = "fvg-card"; s.setAttribute("aria-labelledby", "fvg-card-h");
    s.style.cssText = "background:#10202f;color:#f4f1ea;padding:clamp(2.5rem,6vw,4rem) 0;border-top:1px solid rgba(227,180,95,.25)";
    s.innerHTML = '<div class="container-page"><a href="' + T[4] + '" style="display:block;max-width:56rem;padding:clamp(1.4rem,4vw,2.2rem);border:1px solid rgba(227,180,95,.5);background:linear-gradient(135deg,rgba(47,111,181,.28),rgba(12,22,33,.6));color:#f4f1ea;text-decoration:none"><span style="display:block;font:600 .72rem/1.2 system-ui;letter-spacing:.16em;text-transform:uppercase;color:#e3b45f">' + T[0] + '</span><span id="fvg-card-h" role="heading" aria-level="2" style="display:block;margin:.5rem 0 .6rem;font-family:var(--font-display,Georgia,serif);font-size:clamp(1.7rem,4vw,2.4rem);line-height:1.1">' + T[1] + '</span><span style="display:block;line-height:1.65;max-width:42rem;color:rgba(244,241,234,.9)">' + T[2] + '</span><span style="display:inline-block;margin-top:1rem;padding:.8rem 1.2rem;background:#e3b45f;color:#0c1621;font:600 .72rem/1 system-ui;letter-spacing:.14em;text-transform:uppercase">' + T[3] + ' &rarr;</span></a></div>';
    main.appendChild(s); return true;
  }
  var iv = setInterval(function () { if (build() || ++tries > 40) clearInterval(iv); }, 250);
  build();
})();
