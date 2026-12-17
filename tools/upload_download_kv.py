#!/usr/bin/env python3
"""Carica le immagini di /download nel KV "EVENTS" (chiavi dl:<nome>): così non occupano memoria nel Worker.
Uso (da tools/deploy.sh): CLOUDFLARE_API_TOKEN=... python3 tools/upload_download_kv.py <account_id>"""
import base64, hashlib, json, os, pathlib, sys, urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent

def entries(folder=ROOT / "assets/site/download"):
    return [{"key": "dl:" + p.stem, "value": base64.b64encode(p.read_bytes()).decode(), "base64": True}
            for p in sorted([*folder.glob("*.jpg"), *folder.glob("*.mp4")])]

MANIFEST = "dl:__manifest"

def changed(all_entries, stored):
    """Solo le chiavi nuove o con contenuto diverso: il KV gratuito ha un tetto di scritture al giorno."""
    h = lambda e: hashlib.sha256(e["value"].encode()).hexdigest()
    return [e for e in all_entries if stored.get(e["key"]) != h(e)], {e["key"]: h(e) for e in all_entries}

def main(account):
    ns = next(b["namespace_id"] for b in json.loads((ROOT / "worker/settings.json").read_text())["bindings"] if b["name"] == "EVENTS")
    base = f"https://api.cloudflare.com/client/v4/accounts/{account}/storage/kv/namespaces/{ns}"
    hdr = {"Authorization": "Bearer " + os.environ["CLOUDFLARE_API_TOKEN"], "Content-Type": "application/json"}
    try:
        with urllib.request.urlopen(urllib.request.Request(base + "/values/" + MANIFEST, headers=hdr), timeout=60) as r:
            stored = json.load(r)
    except urllib.error.HTTPError as e:
        if e.code != 404: raise
        stored = {}
    todo, manifest = changed(entries(), stored)
    if not todo:
        print("KV invariato, nessuna scrittura"); return
    todo.append({"key": MANIFEST, "value": json.dumps(manifest)})
    req = urllib.request.Request(base + "/bulk", data=json.dumps(todo).encode(), method="PUT", headers=hdr)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            res = json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 429:  # tetto giornaliero del piano gratuito: i file già presenti restano, il Worker si rilascia comunque
            print("KV: limite scritture raggiunto (429), salto il caricamento"); return
        raise
    assert res.get("success") and not (res.get("result") or {}).get("unsuccessful_keys"), res.get("errors")
    print(len(todo) - 1, "file caricati nel KV")

if __name__ == "__main__":
    main(sys.argv[1])
