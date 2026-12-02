import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const w = readFileSync(new URL("../widgets/meteo-widget.html", import.meta.url), "utf8");
test("widget meteo: API Open-Meteo, default Pordenone, AQI europeo", () => {
  for (const k of ["api.open-meteo.com/v1/forecast", "air-quality-api.open-meteo.com", "geocoding-api.open-meteo.com", "european_aqi", 'data-lat="45.9568"', 'data-lon="12.6612"', "relative_humidity_2m", "aria-live"]) assert.ok(w.includes(k), k);
});
test("widget meteo: nessuna chiave API né script esterni", () => {
  assert.ok(!/<script[^>]+src=/i.test(w));
  assert.ok(!/api[_-]?key|appid/i.test(w));
});
