import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");
const w = read("../worker/worker.patched.mjs");
const src = read("../tools/social-footer.js");
const { social, SOC, H } = new Function(src + "\nreturn { social: __gpSocial, SOC: __SOC, H: __SOC_H };")();
const page = (l) => `<html lang="${l}"><body><footer><ul class="flex flex-wrap gap-x-6"><li><a href="/${l}/about">x</a></li></ul></div></div><div class="border-t border-ivory/10"><p>©</p></div></footer></body></html>`;

test("social: Instagram e YouTube nel piede in 4 lingue, link sicuri e accessibili", () => {
  for (const l of ["it", "en", "de", "sl"]) {
    const h = social(page(l));
    assert.ok(h.includes(`<h2 class="label mb-3 text-gold">${H[l]}</h2>`), l);
    for (const [n, u] of [["Instagram", SOC.instagram], ["YouTube", SOC.youtube]])
      assert.ok(h.includes(`href="${u}" rel="me noopener noreferrer" aria-label="${n}: Pordenone City Experience"><svg class="text-gold"`) && h.includes(`</svg>${n}</a>`), l + n);
    assert.equal(social(h), h, "idempotente");
    assert.ok(h.includes('</li></ul></div></div></div><div class="border-t border-ivory/10"><p>©'), "struttura del piede intatta");
  }
  assert.equal(SOC.instagram, "https://www.instagram.com/pordenonecityexperience/");
  assert.equal(SOC.youtube, "https://www.youtube.com/@pordenonecityexperience");
  assert.doesNotMatch(JSON.stringify(SOC), /utm_|si=|knvt/);
});

test("social: pagine senza piede standard restano invariate; Worker lo incorpora e dichiara sameAs", () => {
  const nofoot = '<html lang="it"><body>ciao</body></html>';
  assert.equal(social(nofoot), nofoot);
  assert.ok(!social(nofoot).includes("data-social"));
  assert.equal(social("<html><body></body></html>"), "<html><body></body></html>");
  assert.ok(w.includes(src.trim()), "rigenerare la patch");
  assert.match(w, /return __gpSocial\(__gpHtml0\(html, pathname, daily, build\)\)/);
  assert.match(w, /sameAs: \[__SOC\.instagram, __SOC\.youtube\]/);
});

test("social: anche nel piede delle pagine principali (nav con note legali)", () => {
  const home = '<html lang="en"><body><footer><nav><ul><li><a href="/en/legal-notes">Legal notes</a></li></ul></nav></div></div><div class="border-t border-ivory/10"><p>©</p></div></footer></body></html>';
  const h = social(home);
  assert.ok(h.includes("</nav><div data-social") && h.includes(`href="${SOC.youtube}"`) && h.includes(">Follow us</h2>"));
  assert.ok(h.includes('</li></ul></div></div></div><div class="border-t border-ivory/10"><p>©'));
});

test("social: nessuno script client, che si infilava anche nel piede dell'app Almanacco", () => {
  assert.ok(!w.includes("pce-social.js") && !w.includes("__SOC_JS"));
});

test("social: il piede di React contiene lo stesso blocco (niente errore di idratazione #418)", () => {
  assert.match(w, /jsx\("div", \{ "data-social": "", style: \{ marginTop: "2rem" \}, dangerouslySetInnerHTML: \{ __html: __socInner\(t\("footer\.legal\.follow"\)\) \} \}\)/);
  for (const l of ["it", "en"]) assert.ok(w.includes(`","follow":"${H[l]}","p":{"l":`), l);
  for (const l of ["de", "sl"]) assert.ok(w.includes(`\\", \\"follow\\": \\"${H[l]}\\", \\"p\\": {`), l);
  const h = '<html lang="it"><body><footer><div data-social=""></div></div></div><div class="border-t border-ivory/10"></div></footer></body></html>';
  assert.equal(social(h).split("data-social").length, 2, "nessun doppione");
});

test("social: Instagram e YouTube anche nei piedi pronti (__FOOT)", () => {
  const foot = JSON.parse(w.match(/^const __FOOT = (.*);$/m)[1]);
  assert.deepEqual(foot, JSON.parse(read("../tools/data/footer.json")));
  for (const l of ["it", "en", "de", "sl"])
    for (const [n, u] of [["Instagram", SOC.instagram], ["YouTube", SOC.youtube]])
      assert.ok(foot[l].includes(`href="${u}" rel="me noopener noreferrer" aria-label="${n}: Pordenone City Experience"><svg`) && foot[l].includes(`</svg>${n}</a>`), l + n);
});
