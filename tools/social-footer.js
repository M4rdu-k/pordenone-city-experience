// ==== Social: Instagram e YouTube nel piede di pagina, in 4 lingue (tools/social-footer.js) ====
const __SOC = { instagram: "https://www.instagram.com/pordenonecityexperience/", youtube: "https://www.youtube.com/@pordenonecityexperience" };
const __SOC_H = { it: "Seguici", en: "Follow us", de: "Folgen Sie uns", sl: "Sledite nam" };
function __gpSocial(html) {
  const lang = (/<html[^>]*\blang="(it|en|de|sl)"/.exec(html) || [])[1], tail = '</div></div><div class="border-t border-ivory/10">', at = html.indexOf(tail);
  if (!lang) return html;
  if (!html.includes("pce-social.js")) html = html.replace("</body>", '<script defer src="/pce-social.js"></script></body>');
  if (at < 0 || html.includes("data-social")) return html;
  const li = (n, u) => `<li><a class="inline-flex min-h-11 items-center hover:text-gold" href="${u}" rel="me noopener noreferrer" aria-label="${n}: Pordenone City Experience">${n}</a></li>`;
  return html.slice(0, at) + `<div data-social style="margin-top:2rem"><h2 class="label mb-3 text-gold">${__SOC_H[lang]}</h2><ul class="flex flex-wrap gap-x-6">${li("Instagram", __SOC.instagram)}${li("YouTube", __SOC.youtube)}</ul></div></div></div><div class="border-t border-ivory/10">` + html.slice(at + tail.length);
}
// ==== fine Social ====
