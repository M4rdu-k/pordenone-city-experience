// Test statici sul Worker compilato: sintassi, firma e assenza di segreti.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const file = join(root, "worker", "worker.patched.mjs");
const src = readFileSync(file, "utf8");

test("il Worker ha una sintassi JavaScript valida", () => {
  const r = spawnSync(process.execPath, ["--check", file], { encoding: "utf8" });
  assert.equal(r.status, 0, r.stderr);
});

test("contiene la firma Realised by MNC Software Development", () => {
  assert.match(src, /Realised by MNC Software Development/);
});

test("esporta un gestore fetch", () => {
  assert.match(src, /export\s*\{[^}]*default|export\s+default/);
});

test("nessun segreto nel codice (token Cloudflare, GitHub, chiavi private)", () => {
  const patterns = [
    /cfut_[A-Za-z0-9]{20,}/,
    /ghp_[A-Za-z0-9]{30,}/,
    /github_pat_[A-Za-z0-9_]{30,}/,
    /-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----/,
    /AKIA[0-9A-Z]{16}/,
  ];
  for (const p of patterns) assert.doesNotMatch(src, p, `trovato segreto: ${p}`);
});

test("le impostazioni di deploy sono JSON valido", () => {
  const s = JSON.parse(readFileSync(join(root, "worker", "settings.json"), "utf8"));
  assert.ok(Array.isArray(s.bindings));
});
