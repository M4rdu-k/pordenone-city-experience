#!/usr/bin/env python3
"""Carica le immagini di /download nel KV "EVENTS" (chiavi dl:<nome>): così non occupano memoria nel Worker.
Uso (da tools/deploy.sh): CLOUDFLARE_API_TOKEN=... python3 tools/upload_download_kv.py <account_id>"""
import base64, json, os, pathlib, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent

def entries(folder=ROOT / "assets/site/download"):
    return [{"key": "dl:" + p.stem, "value": base64.b64encode(p.read_bytes()).decode(), "base64": True}
            for p in sorted(folder.glob("*.jpg"))]

def img_entries(folder=ROOT / "assets/kv"):
    """Immagini un tempo incorporate nel Worker: assets/kv/<gruppo>/<nome>.<ext> -> chiave img:<gruppo>:<nome>."""
    return [{"key": "img:%s:%s" % (p.parent.name, p.stem), "value": base64.b64encode(p.read_bytes()).decode(), "base64": True}
            for p in sorted(folder.glob("*/*")) if p.suffix in (".webp", ".png", ".jpg")]

def put(account, ns, items):
    req = urllib.request.Request(
        f"https://api.cloudflare.com/client/v4/accounts/{account}/storage/kv/namespaces/{ns}/bulk",
        data=json.dumps(items).encode(), method="PUT",
        headers={"Authorization": "Bearer " + os.environ["CLOUDFLARE_API_TOKEN"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        res = json.load(r)
    assert res.get("success") and not (res.get("result") or {}).get("unsuccessful_keys"), res.get("errors")
    return len(items)

def main(account):
    ns = next(b["namespace_id"] for b in json.loads((ROOT / "worker/settings.json").read_text())["bindings"] if b["name"] == "EVENTS")
    print(put(account, ns, entries()), "immagini download caricate nel KV")
    print(put(account, ns, img_entries()), "immagini del sito caricate nel KV")

if __name__ == "__main__":
    main(sys.argv[1])
