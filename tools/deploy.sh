#!/usr/bin/env bash
# Deploy del Worker su Cloudflare. Il token si passa SOLO come variabile d'ambiente CLOUDFLARE_API_TOKEN.
set -euo pipefail
: "${CLOUDFLARE_API_TOKEN:?imposta CLOUDFLARE_API_TOKEN}"
NAME="${WORKER_NAME:-pordenone-city-experience}"
API=https://api.cloudflare.com/client/v4
ACC=$(curl -sS -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" "$API/accounts" | python3 -I -c 'import sys,json;d=json.load(sys.stdin);print(d["result"][0]["id"])')
# prima le immagini di /download nel KV, poi il Worker che le legge
python3 tools/upload_download_kv.py "$ACC"
# lastmod della sitemap = data del rilascio (copia temporanea, il sorgente non cambia)
TMP=$(mktemp -d)
sed -E "s/const __SM_LASTMOD = \"[0-9]{4}-[0-9]{2}-[0-9]{2}\"/const __SM_LASTMOD = \"$(date -u +%F)\"/" worker/worker.patched.mjs > "$TMP/worker.patched.mjs"
grep -q "__SM_LASTMOD = \"$(date -u +%F)\"" "$TMP/worker.patched.mjs"
META='{"main_module":"worker.patched.mjs","compatibility_date":"2026-11-01","compatibility_flags":["nodejs_compat","global_fetch_strictly_public"],"keep_assets":true,"keep_bindings":["assets","kv_namespace"],"bindings":[{"type":"d1","name":"SNAP","id":"55ef9bd1-8a97-47ed-8649-c3e50aea308b"}],"observability":{"enabled":true,"head_sampling_rate":1}}'
curl -sS -X PUT -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  -F "metadata=$META;type=application/json" \
  -F "worker.patched.mjs=@$TMP/worker.patched.mjs;type=application/javascript+module;filename=worker.patched.mjs" \
  "$API/accounts/$ACC/workers/scripts/$NAME" | python3 -I -c 'import sys,json;d=json.load(sys.stdin);print("success:",d.get("success"),d.get("errors"));print("etag:",(d.get("result") or {}).get("etag"));sys.exit(0 if d.get("success") else 1)'
curl -sS -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" "$API/accounts/$ACC/workers/scripts/$NAME/settings" | python3 -I -c 'import sys,json;d=json.load(sys.stdin)["result"];print("bindings:",[(b["name"],b["type"]) for b in d.get("bindings",[])])'
