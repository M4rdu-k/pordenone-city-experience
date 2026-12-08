#!/usr/bin/env python3
"""Fotografa dal sito online eventi, punti mappa e itinerari (cio' che il browser mostra) in data/pages.json.
Da rilanciare quando cambiano i dati compilati; poi: python3 tools/apply_patch_2026-12-09a_gap.py"""
import json, pathlib, re, unicodedata
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://pordenonecityexperience.com/it/"

def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:70] or "luogo"

EVENTS = """() => [...document.querySelectorAll('main article[id^="event-"]')].map(a => {
  const ps = [...a.querySelectorAll(':scope > p')].map(p => p.textContent.trim());
  return { id: a.id.slice(6), t: a.querySelector('h3').textContent.trim(),
    cat: a.querySelector('.cat-chip')?.textContent.trim() || '', ver: a.querySelector('.cat-chip + span')?.textContent.trim() || '',
    when: ps[0] || '', where: ps[1] || '', d: ps.slice(2).join(' '),
    src: [...a.querySelectorAll('details a')].map(x => [x.textContent.trim(), x.href]) }; })"""
PLACES = """() => { const col = e => e && e.style.background;
  const cat = {}; document.querySelectorAll('main li label').forEach(l => { cat[col(l.querySelector('span'))] = l.textContent.trim(); });
  return [...document.querySelectorAll('main details ul li > button')].map(b => { const s = b.querySelectorAll(':scope > span > span');
    return { n: s[0].textContent.trim(), a: s[1]?.textContent.trim() || '', c: cat[col(b.querySelector('span'))] || '' }; }); }"""
ITIN = """() => [...document.querySelectorAll('main article')].map(a => ({ t: a.querySelector('h2')?.textContent.trim(),
  d: a.querySelector('header h2 + p')?.textContent.trim() || '', dur: a.querySelector('dl dd')?.textContent.trim() || '' })).filter(x => x.t)"""

with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = br.new_page()
    out = {}
    for path, key, js in (("events", "events", EVENTS), ("map", "places", PLACES), ("itineraries", "itineraries", ITIN)):
        pg.goto(BASE + path, wait_until="load", timeout=90000)
        pg.wait_for_timeout(6000)
        out[key] = pg.evaluate(js)
    ld = {}
    pg.goto(BASE + "events", wait_until="load", timeout=90000)
    for raw in pg.eval_on_selector_all('script[type="application/ld+json"]', "e => e.map(x => x.textContent)"):
        data = json.loads(raw)
        for e in data if isinstance(data, list) else [data]:
            if e.get("@type") == "Event" and "#event-" in e.get("url", ""):
                ld[e["url"].split("#event-")[1]] = e
    br.close()

worker = (ROOT / "worker/worker.patched.mjs").read_text(encoding="utf8")
poi = json.loads(re.search(r"^const __POI = (.*);$", worker, re.M).group(1))
poi += json.loads((ROOT / "tools/c3d-pois.json").read_text(encoding="utf8"))
geo = {slug(x.get("name") or x.get("n")): (x.get("lat", x.get("la")), x.get("lon", x.get("lo"))) for x in poi}
for e in ld.values():
    g = e["location"].get("geo")
    if g: geo.setdefault(slug(e["location"]["name"]), (g["latitude"], g["longitude"]))
seen = {}
for x in out["places"]:
    s = slug(x["n"]); seen[s] = seen.get(s, 0) + 1
    x["id"] = s if seen[s] == 1 else f"{s}-{seen[s]}"
    if s in geo and geo[s][0]: x["geo"] = geo[s]
for e in out["events"]:
    l = ld.get(e["id"])
    if l: e.update(start=l["startDate"], end=l.get("endDate") or l["startDate"], loc=l["location"])
(ROOT / "data/pages.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf8")
print({k: len(v) for k, v in out.items()}, "con date", sum("start" in e for e in out["events"]), "con coordinate", sum("geo" in x for x in out["places"]))
