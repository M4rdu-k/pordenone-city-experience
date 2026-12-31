# Pordenone City Experience

Guida digitale indipendente a Pordenone (non istituzionale), online su
**https://pordenonecityexperience.com** (Cloudflare Workers).

*Realised by MNC Software Development*

## Cosa c'è in questo repository

| Percorso | Contenuto |
|---|---|
| `worker/worker.patched.mjs` | Il Worker compilato e **pubblicato**, scaricato da Cloudflare il 30/11/2026. È l'unica copia completa del codice del sito. |
| `worker/settings.json` | Impostazioni del Worker (compatibilità, binding `ASSETS` e `EVENTS`). |
| `assets/incoming/` | Immagini fornite e ancora da inserire nel sito (vedi sotto). |
| `tools/gabelli_fix_dates.py` | Script che ha corretto le date nell'infografica dei Gabelli. |
| `tests/` | Test statici del Worker e controllo del sito online. |
| `.github/workflows/ci.yml` | Pipeline: test, scansione segreti, controllo settimanale del sito. |

## Da fare (richieste aperte)

- **Scienza** (`/it/ricerca-scienza`): aggiungere la figura di **Michele Potrandolfo**, esploratore polare.
  Foto: `assets/incoming/potrandolfo-foto-spedizione.jpg`.
- **Famiglie / Storia Volti Luoghi**: sostituire il riquadro Gabelli con
  `assets/incoming/gabelli-infografica-corretta.png`.
  Date verificate: Aristide 1830–1891, Pasquale 1801–1880, Federico 1832–1889.

## Test e CI

```bash
node --test tests/worker.test.mjs   # sintassi, firma, nessun segreto
node tests/live-smoke.mjs           # controllo del sito pubblicato
```

La pipeline gira a ogni push e ogni lunedì. Non ci sono dipendenze npm, quindi
niente audit dei pacchetti; la scansione dei segreti (gitleaks) blocca token
finiti per errore nel codice. Per le vulnerabilità note delle dipendenze del
Worker compilato serve rigenerarlo dal sorgente originale, che non esiste più.

## Pubblicazione

Il deploy avviene con l'API di Cloudflare (script del Worker + impostazioni),
usando un token con permesso *Workers Scripts: Edit*. **Non salvare mai il token
nel repository**: va tenuto nei *Secrets* di GitHub o incollato solo per la
sessione. Un workflow di deploy automatico verrà aggiunto dopo il primo
deploy verificato da questo repository.

## Nota storica

Il sorgente Next.js originale è andato perso con la sessione che lo aveva creato.
Le modifiche successive sono state fatte patchando il Worker compilato, ed è questo
che il repository conserva.

## Schede, FAQ e menu a categorie (dicembre 2026)

- Sorgenti: `tools/gap-layer.js` (server), `tools/gap-client.js`, `tools/gap.css`; dati in `data/pages.json`.
- Dopo una modifica: `python3 tools/apply_patch_2026-12-09a_gap.py && npm test`.
- Se cambiano eventi compilati, punti mappa o itinerari: `python3 tools/snapshot_pages.py` (serve Playwright), poi come sopra.
- Le risposte FAQ sono scritte a mano in `__GP_Q`: vanno aggiornate quando cambiano date o orari.

## Carburanti, energia e bandi (dicembre 2026)

- Pagina `/xx/carburanti-energia-bandi`: dati in `data/bandi.json`, codice in `tools/bandi-page.js`.
- Aggiornamento settimanale: modificare `data/bandi.json` (anche `updated`), poi `python3 tools/apply_patch_2026-12-31b_bandi.py && npm test` e push su `main`.
- Lo stato aperto/chiuso segue `opens` e `closes`; senza date vale `status` (`open`, `soon`, `info`).
