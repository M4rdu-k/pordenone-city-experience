import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const w = readFileSync(new URL("../worker/worker.patched.mjs", import.meta.url), "utf8");

test("Scienza: sezione Esplorazione polare con Pontrandolfo (grafia corretta)", () => {
  assert.ok(w.includes('sec("esplorazione"'));
  assert.ok(w.includes("Michele Pontrandolfo"));
  assert.ok(!w.includes("Potrandolfo"), "la grafia sbagliata non deve comparire");
  assert.ok(w.includes("Stella in capo al mondo") && w.includes("Viaggio dentro al ghiaccio"));
});

test("Famiglie: scheda Gabelli con date verificate", () => {
  assert.ok(w.includes('id: "gabelli"') === false && w.includes('{"id": "gabelli"'));
  for (const d of ["Porcia, 11 ottobre 1801", "Padova, 1880", "Belluno, 1830", "Padova, 1891", "Pordenone, 1832", "Napoli, 1889"])
    assert.ok(w.includes(d), "manca: " + d);
});

test("Immagini nuove registrate e servibili", () => {
  assert.ok(w.includes('"gabelli-infografica": "UklGR'));
  assert.ok(w.includes('"pontrandolfo-spedizione": "UklGR'));
});

test("Cache di bordo invalidata (BUILD_ID nuovo)", () => {
  assert.ok(!w.includes('__BUILD_ID = "1796075327"'));
});

test("Accessibilità: alt, zoom e audio nella scheda in evidenza", () => {
  assert.ok(w.includes("pf-fig") && w.includes('"aria-label": (0, h.O)(a2.photo.zoom'));
  assert.ok(w.includes("ReadAloud, { targetId: n2 }"));
});

test("Dichiarazione di accessibilità: pagina, rotte, sitemap e link nel piè di pagina", () => {
  assert.ok(w.includes('"/it/accessibilita": ["it", "accessibilita"]'));
  assert.ok(w.includes('"/en/accessibility": ["en", "accessibilita"]'));
  assert.ok(w.includes("La cultura non deve avere barriere."));
  assert.ok(w.includes('["accessibilita", "accessibility"]'));
  assert.ok(w.includes("Barrierefreiheit"));
  assert.ok(w.includes("non viene dichiarata una conformit\\u00e0 certificata"));
});
