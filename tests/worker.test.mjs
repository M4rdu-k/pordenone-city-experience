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

test("serve /llms.txt con titolo, lingue e link alla sitemap", () => {
  assert.match(src, /pathname === "\/llms\.txt"\) return __llmsResponse/);
  const m = src.match(/function __llmsResponse\(request\) \{\s*return new Response\(request\.method === "HEAD" \? null : ("(?:[^"\\]|\\.)*")/);
  assert.ok(m, "funzione __llmsResponse non trovata");
  const txt = JSON.parse(m[1]);
  assert.match(txt, /^# Pordenone City Experience/);
  assert.match(txt, /\/sitemap\.xml/);
  for (const l of ["/it", "/en", "/de", "/sl"]) assert.ok(txt.includes(l), `lingua mancante: ${l}`);
  const urls = [...txt.matchAll(/\]\((https:\/\/pordenonecityexperience\.com\/it\/[a-z-]+)\)/g)];
  assert.ok(urls.length >= 20, "attesi almeno 20 link a sezioni");
});
