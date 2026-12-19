/* Instagram e YouTube nel piede anche dove il browser lo ridisegna (home). MNC Software Development */
(function () {
  if (window.__pceSocial) return; window.__pceSocial = 1;
  var D = document, H = { it: "Seguici", en: "Follow us", de: "Folgen Sie uns", sl: "Sledite nam" },
    L = [["Instagram", "https://www.instagram.com/pordenonecityexperience/"], ["YouTube", "https://www.youtube.com/@pordenonecityexperience"]];
  function el(tag, attrs, text) { var e = D.createElement(tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (text) e.textContent = text; return e; }
  function run() {
    var f = D.querySelector("footer"), lang = (D.documentElement.lang || "it").slice(0, 2);
    if (!f || !H[lang] || f.querySelector("[data-social]")) return;
    var ul = el("ul", { class: "flex flex-wrap gap-x-6" });
    L.forEach(function (x) {
      var li = el("li", {}), a = el("a", { class: "inline-flex min-h-11 items-center hover:text-gold", href: x[1], rel: "me noopener noreferrer", "aria-label": x[0] + ": Pordenone City Experience" }, x[0]);
      li.appendChild(a); ul.appendChild(li);
    });
    var box = el("div", { "data-social": "", style: "margin-top:2rem" });
    box.appendChild(el("h2", { class: "label mb-3 text-gold" }, H[lang])); box.appendChild(ul);
    var priv = f.querySelector('nav a[href$="/privacy"]'), legal = priv && priv.closest("nav");
    if (legal && legal.parentNode) legal.parentNode.insertBefore(box, legal); else (f.firstElementChild || f).appendChild(box);
  }
  var queued = false;
  function later() { if (queued) return; queued = true; setTimeout(function () { queued = false; run(); }, 120); }
  new MutationObserver(later).observe(D.documentElement, { childList: true, subtree: true });
  addEventListener("load", later); later(); setTimeout(later, 1500);
})();
