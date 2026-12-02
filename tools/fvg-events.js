/* Eventi in Friuli Venezia Giulia: lettura settimanale di Turismo FVG (pagine per categoria) ed ERT FVG (calendario). */
const __FVGEV_TF = ["mostre", "musica", "manifestazioni-sportive", "manifestazioni-veliche", "feste-tradizionali", "fiere-e-mercatini", "enogastronomia", "strada-del-vino-e-dei-sapori", "rievocazioni", "spettacoli-teatrali", "cinema", "danza", "storia", "convegni", "festival", "interesse-locale"];
const __FVGEV_UA = "Mozilla/5.0 (compatible; PordenoneCityExperience/1.0; +https://pordenonecityexperience.com)";
const __FVGEV_MON = { GEN: 1, FEB: 2, MAR: 3, APR: 4, MAG: 5, GIU: 6, LUG: 7, AGO: 8, SET: 9, OTT: 10, NOV: 11, DIC: 12 };
function __fvgEvDec(s) { return String(s || "").replace(/&#(\d+);/g, (m, n) => String.fromCharCode(+n)).replace(/&#x([0-9a-f]+);/gi, (m, n) => String.fromCharCode(parseInt(n, 16))).replace(/&mdash;/g, "-").replace(/&ndash;/g, "-").replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&apos;/g, "'").replace(/&nbsp;/g, " ").replace(/<[^>]+>/g, "").replace(/\s+/g, " ").trim(); }
function __fvgEvIso(day, mon, now) {
  let y = now.getUTCFullYear(); let d = Date.UTC(y, mon - 1, day);
  if (d < now.getTime() - 45 * 864e5) d = Date.UTC(++y, mon - 1, day);
  return new Date(d).toISOString().slice(0, 10);
}
function __fvgEvParseTf(html, slug, now) {
  const out = [], re = /<a href="(\/eventi\/[^"]+)" class="c-eventsResults__item (?:big|small)"([\s\S]*?)<\/a>/g; let m;
  while ((m = re.exec(html))) {
    const b = m[2], t = /class="title"><strong>([\s\S]*?)<\/strong>/.exec(b), d = /<strong>(\d+)<\/strong>\s*<p>([A-Za-z]+)<\/p>/.exec(b);
    if (!t || !d || !__FVGEV_MON[d[2].toUpperCase()]) continue;
    const l = /info_location[\s\S]*?<strong class="col2">([\s\S]*?)<\/strong>/.exec(b) || /<div class="col2">\s*<strong>([\s\S]*?)<\/strong>/.exec(b);
    out.push({ t: __fvgEvDec(t[1]), d: __fvgEvIso(+d[1], __FVGEV_MON[d[2].toUpperCase()], now), p: l ? __fvgEvDec(l[1]) : "", u: "https://www.turismofvg.it" + m[1], s: "tf", g: slug });
  }
  return out;
}
function __fvgEvParseErt(html, now) {
  const out = [], re = /<article class="item--wrapper[\s\S]*?data-categoria="([a-z-]*)"[\s\S]*?<h2[^>]*>([\s\S]*?)<\/h2>([\s\S]*?)<\/article>/g; let m;
  while ((m = re.exec(html))) {
    const u = /class="item--cta[^"]*"\s+href="([^"]+)"/.exec(m[3]); if (!u) continue;
    const li = /<li>\s*(\d{2})\/(\d{2})\s*(?:&mdash;|—|-)\s*([\s\S]*?)<\/li>/g; let x;
    while ((x = li.exec(m[3]))) out.push({ t: __fvgEvDec(m[2]), d: __fvgEvIso(+x[1], +x[2], now), p: __fvgEvDec(x[3]), u: u[1], s: "ert", g: m[1] });
  }
  return out;
}
function __fvgEvCats(e) {
  const c = new Set(), t = e.t, g = e.g;
  if (g === "mostre") c.add("mostra");
  if (g === "musica" || g === "musica-ert") c.add("musica");
  if (/manifestazioni-(sportive|veliche)/.test(g)) c.add("sport");
  if (/^(feste-tradizionali|fiere-e-mercatini|enogastronomia|strada-del-vino-e-dei-sapori|rievocazioni)$/.test(g)) c.add("sagre");
  if (/^(spettacoli-teatrali|cinema|danza|storia|convegni|teatro)$/.test(g)) c.add("cultura");
  if (e.s === "ert" && g === "musica") c.add("musica");
  if (/concert/i.test(t)) { c.add("concerto"); c.add("musica"); }
  if (/\bsagr[ae]\b|\bfesta (d|de|del|della)\b/i.test(t)) c.add("sagre");
  if (/\b\d{1,2}\s?[°ª]|edizione|natale|carnevale|capodanno|epifania|befana|presepi|krampus/i.test(t)) c.add("annuale");
  if (/stagione|rassegna|ogni |settimanal|mercatin|mercato|laboratori|\bgiro\b|\bcicl[oi]\b|\bcorso\b/i.test(t)) c.add("ricorrente");
  if (![...c].some((k) => k !== "annuale" && k !== "ricorrente")) c.add("evento");
  return [...c];
}
function __fvgEvMerge(list) {
  const by = new Map();
  for (const e of list) { const k = e.u + "|" + e.d; const o = by.get(k); if (o) o.g2.add(e.g); else by.set(k, { ...e, g2: new Set([e.g]) }); }
  return [...by.values()].map((e) => { const cs = new Set(); for (const g of e.g2) for (const c of __fvgEvCats({ ...e, g })) cs.add(c); if (cs.size > 1) cs.delete("evento"); return { t: e.t, d: e.d, p: e.p, u: e.u, s: e.s, c: [...cs] }; }).sort((a, b) => a.d.localeCompare(b.d) || a.t.localeCompare(b.t));
}
async function __fvgEvGet(url) { const r = await fetch(url, { headers: { accept: "text/html", "user-agent": __FVGEV_UA }, signal: AbortSignal.timeout(9000) }); if (!r.ok) throw new Error(String(r.status)); return r.text(); }
async function __fvgEvLive() {
  const now = new Date(), jobs = [];
  for (const g of __FVGEV_TF) for (const pg of [0, 1]) jobs.push(__fvgEvGet(`https://www.turismofvg.it/eventi/${g}${pg ? "?page=" + pg : ""}`).then((h) => __fvgEvParseTf(h, g, now)));
  jobs.push(__fvgEvGet("https://ertfvg.it/calendario/").then((h) => __fvgEvParseErt(h, now)));
  const res = await Promise.allSettled(jobs), all = [];
  for (const r of res) if (r.status === "fulfilled") all.push(...r.value);
  return __fvgEvMerge(all);
}
let __fvgEvMem = null, __fvgEvFail = 0;
async function __fvgEvents() {
  const now = Date.now(), W = 7 * 864e5;
  if (__fvgEvMem && now - __fvgEvMem.t < W) return __fvgEvMem;
  const key = new Request("https://pce.internal/fvg-events-v1");
  try { const hit = await caches.default.match(key); if (hit) { const j = await hit.json(); if (now - j.t < W && j.ev && j.ev.length) return (__fvgEvMem = j); } } catch (e) { }
  if (now - __fvgEvFail > 3600e3) {
    try {
      const ev = await __fvgEvLive();
      if (ev.length >= 20) { const j = { t: now, live: true, updated: new Date(now).toISOString(), ev }; try { await caches.default.put(key, new Response(JSON.stringify(j), { headers: { "cache-control": "public, max-age=604800" } })); } catch (e) { } return (__fvgEvMem = j); }
    } catch (e) { }
    __fvgEvFail = now;
  }
  return __fvgEvMem || { t: now - W, live: false, updated: __FVGEV_SNAP.updated, ev: __FVGEV_SNAP.ev };
}
