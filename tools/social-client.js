/* Instagram e YouTube nel piede anche dove il browser lo ridisegna (home). MNC Software Development */
(function () {
  if (window.__pceSocial) return; window.__pceSocial = 1;
  var D = document, I = {"Instagram": "<svg class=\"text-gold\" style=\"margin-right:.5rem\" width=\"20\" height=\"20\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\" focusable=\"false\"><rect x=\"3\" y=\"3\" width=\"18\" height=\"18\" rx=\"5\"/><circle cx=\"12\" cy=\"12\" r=\"4\"/><circle cx=\"17.5\" cy=\"6.5\" r=\".6\" fill=\"currentColor\"/></svg>", "YouTube": "<svg class=\"text-gold\" style=\"margin-right:.5rem\" width=\"20\" height=\"20\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\" focusable=\"false\"><rect x=\"2\" y=\"5\" width=\"20\" height=\"14\" rx=\"4\"/><path d=\"M10 9l5 3-5 3z\"/></svg>"}, H = { it: "Seguici", en: "Follow us", de: "Folgen Sie uns", sl: "Sledite nam" },
    L = [["Instagram", "https://www.instagram.com/pordenonecityexperience/"], ["YouTube", "https://www.youtube.com/@pordenonecityexperience"]];
  function el(tag, attrs, text) { var e = D.createElement(tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (text) e.textContent = text; return e; }
  function run() {
    var f = D.querySelector("footer"), lang = (D.documentElement.lang || "it").slice(0, 2);
    if (!f || !H[lang] || f.querySelector("[data-social]")) return;
    var ul = el("ul", { class: "flex flex-wrap gap-x-6" });
    L.forEach(function (x) {
      var li = el("li", {}), a = el("a", { class: "inline-flex min-h-11 items-center hover:text-gold", style: "display:inline-flex;align-items:center", href: x[1], rel: "me noopener noreferrer", "aria-label": x[0] + ": Pordenone City Experience" });
      a.insertAdjacentHTML("beforeend", I[x[0]]); a.appendChild(D.createTextNode(x[0]));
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
