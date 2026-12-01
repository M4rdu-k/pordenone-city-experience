#!/usr/bin/env python3
"""Eventi: /api/eventi legge anche il feed RSS della Pro Loco Pordenone (https://www.prolocopordenone.it/news-eventi/)
e la include tra le fonti ufficiali. Nessun token richiesto."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)

rep('''    const feed = await __ptFeed();
    if (feed.length) {
      const ids = new Set(items.map((x) => x && x.id));
      items = items.concat(feed.filter((x) => !ids.has(x.id)));
      updated = new Date().toISOString();
    }''', '''    const feeds = await Promise.all([__ptFeed().catch(() => []), __plFeed().catch(() => [])]);
    for (const feed of feeds) {
      if (!feed.length) continue;
      const ids = new Set(items.map((x) => x && x.id));
      items = items.concat(feed.filter((x) => !ids.has(x.id)));
      updated = new Date().toISOString();
    }''', "merge feeds")

NEW_CODE = r'''
// ---- Pro Loco Pordenone (RSS https://www.prolocopordenone.it/feed/): le date stanno nel titolo del post ----
const __PL_URL = "https://www.prolocopordenone.it/feed/";
function __plDates(title, pubYear, today) {
  const R = /((?:\d{1,2}\s*(?:[-–\/,e]|&#8211;)\s*)*\d{1,2})\s+(gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|novembre|dicembre)(?:\s+(\d{4}))?/gi;
  const parts = []; let x, cut = -1;
  while ((x = R.exec(title)) && parts.length < 2) {
    const nums = x[1].match(/\d{1,2}/g).map(Number);
    if (cut < 0) cut = x.index;
    parts.push({ d1: nums[0], d2: nums[nums.length - 1], m: __PT_MONTHS[x[2].toLowerCase()], y: x[3] ? +x[3] : null });
  }
  if (!parts.length) return null;
  const a = parts[0], z = parts[parts.length - 1], zy = z.y || pubYear;
  const ay = a.y || (parts.length === 2 && a.m > z.m ? zy - 1 : zy);
  const iso = (d, m, y) => `${y}-${String(m).padStart(2, "0")}-${String(d).padStart(2, "0")}`;
  const r = { start: iso(a.d1, a.m, ay), end: iso(z.d2, z.m, zy), cut };
  if (r.end < r.start) return null;
  if (today && r.end < today) return { ...r, past: true };
  return r;
}
function __plParse(xml, today) {
  const dec = (v) => v.replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, "$1").replace(/&#8211;|&ndash;/g, "–").replace(/&#8217;|&#0?39;|&apos;/g, "'").replace(/&quot;|&#8220;|&#8221;/g, '"').replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&#(\d+);/g, (m, n) => String.fromCharCode(+n)).replace(/\s+/g, " ").trim();
  const out = [], seen = new Set();
  for (const it of xml.match(/<item>[\s\S]*?<\/item>/g) || []) {
    const t = it.match(/<title>([\s\S]*?)<\/title>/), l = it.match(/<link>([\s\S]*?)<\/link>/), p = it.match(/<pubDate>([\s\S]*?)<\/pubDate>/);
    if (!t || !l) continue;
    const raw = dec(t[1]), link = dec(l[1]); if (!/^https:\/\/www\.prolocopordenone\.it\//.test(link)) continue;
    const pd = p ? new Date(dec(p[1])) : null, py = pd && !isNaN(pd) ? pd.getUTCFullYear() : new Date().getUTCFullYear();
    const dt = __plDates(raw, py, today); if (!dt || dt.past) continue;
    let title = raw.slice(0, dt.cut).replace(/[\s(\[–—-]+$/, "").trim() || raw;
    if (title === title.toUpperCase()) title = title.charAt(0) + title.slice(1).toLowerCase();
    const id = "pl-" + (title + "-" + dt.start).replace(/[^a-z0-9]+/gi, "-").toLowerCase().replace(/^-|-$/g, "").slice(0, 56);
    if (seen.has(id)) continue; seen.add(id);
    out.push({ id, title, start: dt.start, end: dt.end, where: "Pordenone", cat: { it: "Manifestazioni", en: "Events", de: "Veranstaltungen", sl: "Prireditve" }, sourceUrl: link,
      what: { it: "Segnalato da Pro Loco Pordenone (news ed eventi): verifica orari e condizioni alla fonte.", en: "Listed by Pro Loco Pordenone (news and events): check times and conditions at the source.", de: "Gemeldet von der Pro Loco Pordenone (News und Veranstaltungen): Zeiten und Bedingungen bei der Quelle prüfen.", sl: "Objavila Pro Loco Pordenone (novice in dogodki): čas in pogoje preverite pri viru." } });
  }
  return out;
}
async function __plFeed() {
  const cache = caches.default, ck = new Request("https://ev.pce.invalid/prolocopordenone");
  const hit = await cache.match(ck); if (hit) return await hit.json();
  let items = [];
  try {
    const r = await fetch(__PL_URL, { headers: { "user-agent": "PordenoneCityExperience/1.0 (+https://pordenonecityexperience.com)", accept: "application/rss+xml, text/xml" }, cf: { cacheTtl: 1800 } });
    if (r.ok) items = __plParse(await r.text(), new Date().toISOString().slice(0, 10));
  } catch (e) { items = []; }
  await cache.put(ck, new Response(JSON.stringify(items), { headers: { "content-type": "application/json", "cache-control": "public, max-age=" + (items.length ? 3600 : 300) } }));
  return items;
}
'''
rep("\n// ==== Pagina \"Luoghi di interesse\": vedute satellitari con coordinate ====", NEW_CODE + "\n// ==== Pagina \"Luoghi di interesse\": vedute satellitari con coordinate ====", "insert code")

rep('{ name: "Pordenone with love \\u2014 turismo ed eventi", url: "https://www.pordenonewithlove.it/it", kind: "official" },',
    '{ name: "Pordenone with love \\u2014 turismo ed eventi", url: "https://www.pordenonewithlove.it/it", kind: "official" }, { name: "Pro Loco Pordenone \\u2014 news ed eventi", url: "https://www.prolocopordenone.it/news-eventi/", kind: "official" },', "official source")
rep('const __BUILD_ID = "1796186425";', 'const __BUILD_ID = "1796190001";', "build id")
SRC.write_text(s, encoding="utf8")
print("ok")
