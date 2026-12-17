#!/usr/bin/env python3
"""Carica le immagini di /download nel KV "EVENTS" (chiavi dl:<nome>): così non occupano memoria nel Worker.
Uso (da tools/deploy.sh): CLOUDFLARE_API_TOKEN=... python3 tools/upload_download_kv.py <account_id>"""
import base64, json, os, pathlib, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent

def entries(folder=ROOT / "assets/site/download"):
    return [{"key": "dl:" + p.stem, "value": base64.b64encode(p.read_bytes()).decode(), "base64": True}
            for p in sorted([*folder.glob("*.jpg"), *folder.glob("*.mp4")])]

def main(account):
    ns = next(b["namespace_id"] for b in json.loads((ROOT / "worker/settings.json").read_text())["bindings"] if b["name"] == "EVENTS")
    req = urllib.request.Request(
        f"https://api.cloudflare.com/client/v4/accounts/{account}/storage/kv/namespaces/{ns}/bulk",
        data=json.dumps(entries()).encode(), method="PUT",
        headers={"Authorization": "Bearer " + os.environ["CLOUDFLARE_API_TOKEN"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        res = json.load(r)
    assert res.get("success") and not (res.get("result") or {}).get("unsuccessful_keys"), res.get("errors")
    print(len(entries()), "immagini caricate nel KV")

if __name__ == "__main__":
    main(sys.argv[1])
