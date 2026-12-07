#!/usr/bin/env python3
"""Almanacco di Pordenone nel sito: voce di menu al posto di «Cultura e Arti», pagina /xx/almanacco con l'app
servita da /almanacco-app/ (proxy verso il Worker pordenone-oggi, così resta sempre aggiornata)."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old)); s = s.replace(old, new)

NAME = "Almanacco di Pordenone"
# 1) menu delle pagine Atlante (header e menu mobile derivano da __ATL_NAV)
for ui, old in [("it", "Cultura e Arti"), ("en", "Culture & Arts"), ("de", "Kultur & Kunst"), ("sl", "Kultura in umetnost")]:
    rep('{"href": "/%s/culture", "n": "05", "t": "%s"}' % (ui, old), '{"href": "/%s/almanacco", "n": "05", "t": "%s"}' % (ui, NAME), "nav " + ui)
rep("[Cultura e Arti](https://pordenonecityexperience.com/it/culture): panoramica culturale",
    "[Almanacco di Pordenone](https://pordenonecityexperience.com/it/almanacco): almanacco quotidiano con meteo, detti, santo, ricetta, notizie e mappa dei quartieri", "llms")

BLOCK = r'''// ==== Almanacco di Pordenone (MNC Software Development) ====
const __AL_ORIGIN = "https://pordenone-oggi.mnc3l1t3.workers.dev";
const __AL_NAME = "Almanacco di Pordenone";
const __AL_TXT = {
  it: { desc: "Almanacco quotidiano di Pordenone: meteo in tempo reale con Beato Odorico, detti nelle lingue del territorio, santo del giorno, ricetta friulana, notizie e mappa 3D dei quartieri.", full: "Apri a schermo intero" },
  en: { desc: "Daily almanac of Pordenone: live weather with Blessed Odoric, sayings, saint of the day, a Friulian recipe, news and a 3D map of the districts.", full: "Open full screen" },
  de: { desc: "Tagesalmanach von Pordenone: Live-Wetter mit dem seligen Odorico, Sprüche, Tagesheiliger, friaulisches Rezept, Nachrichten und 3D-Karte der Stadtviertel.", full: "Im Vollbild öffnen" },
  sl: { desc: "Dnevni almanah Pordenona: vreme v živo z blaženim Odorikom, rek, svetnik dneva, furlanski recept, novice in 3D zemljevid četrti.", full: "Odpri čez cel zaslon" }
};
// Il proxy serve solo l'app dell'Almanacco (origine fissa) e la rende incorniciabile dalle sole pagine del sito.
async function __almanaccoProxy(request) {
  const u = new URL(request.url);
  if (request.method !== "GET" && request.method !== "HEAD") return new Response("Method Not Allowed", { status: 405, headers: { allow: "GET, HEAD" } });
  if (u.pathname === "/almanacco-app") return new Response(null, { status: 301, headers: { location: "/almanacco-app/" } });
  const rest = u.pathname.slice("/almanacco-app".length) || "/";
  const target = new URL(rest + u.search, __AL_ORIGIN);
  if (target.origin !== __AL_ORIGIN || rest.includes("..") || rest.startsWith("//")) return new Response("Not Found", { status: 404 });
  let r;
  try { r = await fetch(target.toString(), { method: request.method, headers: { accept: request.headers.get("accept") || "*/*" }, redirect: "manual" }); }
  catch (e) { return new Response("Almanacco non raggiungibile", { status: 502, headers: { "cache-control": "no-store" } }); }
  const out = new Response(r.body, { status: r.status, headers: r.headers });
  out.headers.delete("x-frame-options");
  const csp = out.headers.get("content-security-policy");
  if (csp) out.headers.set("content-security-policy", csp.replace("frame-ancestors 'none'", "frame-ancestors 'self'"));
  out.headers.delete("content-security-policy-report-only");
  return out;
}
async function __almanaccoPage(request, ui) {
  const u = new URL(request.url);
  const base = await __atlasResponse(new URL(u.origin + "/" + ui + "/radio"), request);
  if (!base) return null;
  const T = __AL_TXT[ui] || __AL_TXT.en, url = u.origin + "/" + ui + "/almanacco";
  let h = await base.text();
  const main = '<main id="main" class="flex-1"><h1 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap">' + __AL_NAME + '</h1>'
    + '<iframe id="almanacco" src="/almanacco-app/" title="' + __AL_NAME + '" loading="eager" referrerpolicy="same-origin" style="display:block;width:100%;height:calc(100vh - 4.5rem);height:calc(100svh - 4.5rem);min-height:620px;border:0;background:#14110e"></iframe>'
    + '<p style="margin:0;padding:.75rem 1rem;background:#0c1621;text-align:center;font-size:.8rem"><a href="/almanacco-app/" style="color:#e3b45f;text-decoration:underline;text-underline-offset:.3em">' + T.full + '</a></p></main>';
  h = h.replace(/<main id="main"[\s\S]*?<\/main>/, () => main)
    .replace(/<title>[\s\S]*?<\/title>/, () => "<title>" + __AL_NAME + " | Pordenone City Experience</title>")
    .replace(/<meta name="description" content="[^"]*"\/>/, () => '<meta name="description" content="' + __atlEsc(T.desc) + '"/>')
    .replace(/<meta property="og:title" content="[^"]*"\/>/, () => '<meta property="og:title" content="' + __AL_NAME + '"/>')
    .replace(/<meta property="og:description" content="[^"]*"\/>/, () => '<meta property="og:description" content="' + __atlEsc(T.desc) + '"/>')
    .replace(/<meta property="og:url" content="[^"]*"\/>/, () => '<meta property="og:url" content="' + url + '"/>')
    .replace(/<link rel="canonical" href="[^"]*"\/>/, () => '<link rel="canonical" href="' + url + '"/>')
    .replace(/<link rel="alternate" hreflang="[^"]*" href="[^"]*"\/>/g, "")
    .replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/g, "")
    .replace(/\/(it|en|de|sl)\/radio"/g, '/$1/almanacco"');
  const hd = new Headers(base.headers); hd.delete("content-length"); hd.delete("x-frame-options");
  hd.set("cache-control", "public, max-age=300, s-maxage=300");
  return new Response(request.method === "HEAD" ? null : h, { status: 200, headers: hd });
}
function __almanaccoRoute(request) {
  const p = new URL(request.url).pathname;
  if (p === "/almanacco-app" || p.startsWith("/almanacco-app/")) return __almanaccoProxy(request);
  const c = /^\/(it|en|de|sl)\/culture\/?$/.exec(p);
  if (c) return new Response(null, { status: 302, headers: { location: "/" + c[1] + "/almanacco", "cache-control": "no-store" } });
  const m = /^\/(it|en|de|sl)\/almanacco\/?$/.exec(p);
  if (m && (request.method === "GET" || request.method === "HEAD")) return __almanaccoPage(request, m[1]);
  return null;
}
// Le pagine Next mostrano «Almanacco di Pordenone» nel menu al posto di «Cultura e Arti»: testo (HTML + payload RSC) e link coerenti.
const __AL_OLD = { it: "Cultura e Arti", en: "Culture & Arts", de: "Kultur & Kunst", sl: "Kultura in umetnost" };
async function __almanaccoNavFix(response) {
  const ct = response.headers.get("content-type") || "";
  if (!ct.includes("text/html")) return response;
  let t = await response.text();
  for (const old of Object.values(__AL_OLD)) {
    const esc = old.replace(/&/g, "&amp;");
    t = t.split('"culture":"' + old + '"').join('"culture":"' + __AL_NAME + '"').split('culture\\":\\"' + old + '\\"').join('culture\\":\\"' + __AL_NAME + '\\"').split(">" + esc + "</a>").join(">" + __AL_NAME + "</a>");
  }
  t = t.replace(/href="\/(it|en|de|sl)\/culture"/g, 'href="/$1/almanacco"');
  const hd = new Headers(response.headers); hd.delete("content-length");
  return new Response(t, { status: response.status, headers: hd });
}
// ==== fine Almanacco ====

'''
rep('const __SM_CORE = ["", "discover", "map", "events", "culture"', 'const __SM_CORE = ["", "discover", "map", "events", "almanacco"', "sitemap")
rep("var __worker_inner = {", BLOCK + "var __worker_inner = {", "block")
rep('    if (new URL(request.url).pathname === "/llms.txt") return __llmsResponse(request);\n',
    '    if (new URL(request.url).pathname === "/llms.txt") return __llmsResponse(request);\n'
    '    { const __alr = __almanaccoRoute(request); if (__alr) { const __alx = await __alr; if (__alx) return __alx; } }\n', "route")
rep("return __litInjectTts(__chunkRename(await runWithCloudflareRequestContext(", "return __almanaccoNavFix(__litInjectTts(__chunkRename(await runWithCloudflareRequestContext(", "wrap1")
rep("      return handler4(reqOrResp, env, ctx, request.signal);\n    })));", "      return handler4(reqOrResp, env, ctx, request.signal);\n    }))));", "wrap2")
m = re.search(r'__BUILD_ID = "(\d+)"', s)
if m: s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
