import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");
const a = w.indexOf("const __FN_GROUPS"), z = w.indexOf("// ==== fine nav footer ====");
const jsx = (type, props, key) => ({ type, props, key });
const footNav = new Function(w.slice(a, z) + "; return __footNav;")();
const tree = footNav(jsx, jsx, "A", (k) => k);
const hrefs = [];
const walk = (n) => { if (!n || typeof n !== "object") return; if (n.type === "A") hrefs.push(n.props.href); [].concat(n.props?.children ?? []).forEach(walk); };
walk(tree);
const SLUGS = ["events","origini-della-citta","discover","map","culture","musei-mostre","itineraries","atlante-poesia","scrittori","artisti","cinema-fotografia","musica","radio","ricerca-scienza","locali-storici","meteo-informazioni","giunta","fiere","gallery","guide","transport","natura-parchi","media-locali","download","scuole-circoli","about"];
test("footer: nav con aria-label", () => { assert.equal(tree.type, "nav"); assert.equal(tree.props["aria-label"], "footer.explore"); });
test("footer: ogni pagina compare una sola volta", () => assert.deepEqual([...hrefs].sort(), SLUGS.map((s) => "/" + s).sort()));
test("home: i quattro numeri sono link alle pagine giuste", () => {
  for (const h of ['href: "/events"', 'href: "/map"', 'href: "/discover"', 'href: "/itineraries"']) assert.ok(w.includes(h), h);
  assert.match(w, /className: "pce-stat p-8"/);
});
test("CSS aggiunto senza origini esterne", () => { const i = w.indexOf(".pce-stat{"); assert.doesNotMatch(w.slice(i, w.indexOf("\n", i)), /https?:|@import|url\(/); });
