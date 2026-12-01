#!/usr/bin/env python3
"""Eventi: /api/eventi unisce l'archivio KV con il calendario di PordenoneToday (https://www.pordenonetoday.it/eventi/),
letto dal Worker ogni ora (cache di bordo). Nessun token richiesto."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)

OLD = '''  if (!data || !Array.isArray(data.items)) data = { updated: null, items: [] };
  return new Response(JSON.stringify({ updated: data.updated || null, items: data.items.slice(0, 200) }), { status: 200, headers: H });
}'''
NEW = '''  if (!data || !Array.isArray(data.items)) data = { updated: null, items: [] };
  let items = data.items, updated = data.updated || null;
  try {
    const feed = await __ptFeed();
    if (feed.length) {
      const ids = new Set(items.map((x) => x && x.id));
      items = items.concat(feed.filter((x) => !ids.has(x.id)));
      updated = new Date().toISOString();
    }
  } catch (e) { /* il calendario esterno e' facoltativo */ }
  items.sort((a, b) => String((a && a.start) || "9999").localeCompare(String((b && b.start) || "9999")));
  return new Response(JSON.stringify({ updated, items: items.slice(0, 200) }), { status: 200, headers: H });
}
// ---- Calendario eventi di PordenoneToday: solo fatti essenziali (titolo, categoria, date, luogo, link alla fonte) ----
const __PT_URL = "https://www.pordenonetoday.it/eventi/";
const __PT_MONTHS = { gennaio: 1, febbraio: 2, marzo: 3, aprile: 4, maggio: 5, giugno: 6, luglio: 7, agosto: 8, settembre: 9, ottobre: 10, novembre: 11, dicembre: 12 };
const __PT_CATS = { concerti: ["Concerti", "Concerts", "Konzerte", "Koncerti"], cinema: ["Cinema", "Cinema", "Kino", "Kino"], manifestazioni: ["Manifestazioni", "Events", "Veranstaltungen", "Prireditve"], incontri: ["Incontri", "Meetings and talks", "Treffen und Vorträge", "Srečanja in predavanja"], mostre: ["Mostre", "Exhibitions", "Ausstellungen", "Razstave"], teatri: ["Teatro", "Theatre", "Theater", "Gledališče"], sagre: ["Sagre", "Festivals and fairs", "Dorffeste", "Praznovanja"], turismo: ["Turismo", "Tourism", "Tourismus", "Turizem"], "cibo e vino": ["Cibo e vino", "Food and wine", "Essen und Wein", "Hrana in vino"], corsi: ["Corsi", "Courses", "Kurse", "Tečaji"], fiere: ["Fiere", "Trade fairs", "Messen", "Sejmi"], fitness: ["Fitness", "Fitness", "Fitness", "Fitnes"] };
function __ptDates(t) {
  const iso = (d, m, y) => `${y}-${String(m).padStart(2, "0")}-${String(d).padStart(2, "0")}`;
  const R = /(\\d{1,2})\\s+([a-zà]+)(?:\\s+(\\d{4}))?/gi, parts = [];
  let x; while ((x = R.exec(t)) && parts.length < 2) { const mo = __PT_MONTHS[x[2].toLowerCase()]; if (mo) parts.push({ d: +x[1], m: mo, y: x[3] ? +x[3] : null }); }
  if (!parts.length) return null;
  const last = parts[parts.length - 1]; if (!last.y) return null;
  const a = parts[0]; let ay = a.y || last.y; if (!a.y && parts.length === 2 && a.m > last.m) ay = last.y - 1;
  return { start: iso(a.d, a.m, ay), end: iso(last.d, last.m, last.y) };
}
function __ptParse(htmlText) {
  const dec = (v) => v.replace(/&#0?39;|&apos;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&#(\\d+);/g, (m, n) => String.fromCharCode(+n)).replace(/\\s+/g, " ").trim();
  const out = [], seen = new Set();
  for (const a of htmlText.match(/<article class="c-card[\\s\\S]*?<\\/article>/g) || []) {
    const h = a.match(/<h2 class="c-card__heading[^>]*>([\\s\\S]*?)<\\/h2>/), hr = a.match(/href="(\\/eventi\\/[^"#?]+\\.html)"/);
    if (!h || !hr) continue;
    const det = (a.match(/<li class="c-card__item-details[\\s\\S]*?<\\/li>/g) || []).map((d) => dec(d.replace(/<[^>]+>/g, " ")));
    const dt = det[0] ? __ptDates(det[0]) : null; if (!dt) continue;
    const title = dec(h[1].replace(/<[^>]+>/g, "")), kk = a.match(/c-card__kicker[^>]*>([^<]+)</), key = kk ? dec(kk[1]).toLowerCase() : "";
    const id = "pt-" + hr[1].replace(/^\\/eventi\\//, "").replace(/\\.html$/, "").replace(/[^a-z0-9]+/gi, "-").toLowerCase().slice(0, 56);
    if (seen.has(id)) continue; seen.add(id);
    const c = __PT_CATS[key], free = /\\bGratis\\b/.test(a.replace(/<[^>]+>/g, " "));
    const o = { id, title, start: dt.start, end: dt.end, sourceUrl: "https://www.pordenonetoday.it" + hr[1], what: { it: "Segnalato dal calendario eventi di PordenoneToday: verifica orari e condizioni alla fonte.", en: "Listed in the PordenoneToday events calendar: check times and conditions at the source.", de: "Aus dem Veranstaltungskalender von PordenoneToday: Zeiten und Bedingungen bitte bei der Quelle prüfen.", sl: "Iz koledarja dogodkov PordenoneToday: ure in pogoje preverite pri viru." } };
    if (c) o.cat = { it: c[0], en: c[1], de: c[2], sl: c[3] };
    if (det[1]) o.where = det[1];
    if (free) o.free = true;
    out.push(o);
  }
  return out;
}
async function __ptFeed() {
  const cache = caches.default, ck = new Request("https://ev.pce.invalid/pordenonetoday");
  const hit = await cache.match(ck); if (hit) return await hit.json();
  let items = [];
  try {
    const r = await fetch(__PT_URL, { headers: { "user-agent": "PordenoneCityExperience/1.0 (+https://pordenonecityexperience.com)", accept: "text/html" }, cf: { cacheTtl: 1800 } });
    if (r.ok) items = __ptParse(await r.text());
  } catch (e) { items = []; }
  await cache.put(ck, new Response(JSON.stringify(items), { headers: { "content-type": "application/json", "cache-control": "public, max-age=" + (items.length ? 3600 : 300) } }));
  return items;
}'''
rep(OLD, NEW, "evApi")
rep('const __BUILD_ID = "1796185424";', 'const __BUILD_ID = "1796186425";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
