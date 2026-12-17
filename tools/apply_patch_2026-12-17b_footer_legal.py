#!/usr/bin/env python3
"""Footer: riga legale sempre visibile e renderizzata dal server (Privacy, Accessibilita', GDPR, Termini, Note legali), 4 lingue.
Prima i link erano inseriti solo via JS dopo l'idratazione. Eseguire dalla radice (idempotente)."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
if "/*pce-legal*/" in s:
    print("gia' applicato"); raise SystemExit

def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old))
    s = s.replace(old, new)

L = {
 "it": ("Informazioni legali", [("p","Privacy e cookie","privacy"),("a","Accessibilità","accessibilita"),("g","Informativa GDPR","informativa-gdpr"),("t","Termini e condizioni","termini-e-condizioni"),("n","Note legali","note-legali")]),
 "en": ("Legal information", [("p","Privacy and cookies","privacy"),("a","Accessibility","accessibility"),("g","GDPR notice","gdpr-notice"),("t","Terms and conditions","terms-and-conditions"),("n","Legal notes","legal-notes")]),
 "de": ("Rechtliche Informationen", [("p","Datenschutz und Cookies","privacy"),("a","Barrierefreiheit","accessibility"),("g","DSGVO-Hinweis","gdpr-notice"),("t","Allgemeine Bedingungen","terms-and-conditions"),("n","Rechtliche Hinweise","legal-notes")]),
 "sl": ("Pravne informacije", [("p","Zasebnost in piškotki","privacy"),("a","Dostopnost","accessibility"),("g","Obvestilo GDPR","gdpr-notice"),("t","Pogoji uporabe","terms-and-conditions"),("n","Pravna obvestila","legal-notes")]),
}
# messages: ogni lingua ha una stringa JSON con "meta":{"title":"Pordenone City Experience","description":"<lingua>"...
lines = s.split("\n")
done = set()
for i, ln in enumerate(lines):
    if '"footer":{"about":"' not in ln or "JSON.parse(`" not in ln: continue
    m = re.search(r'"description":"([^"]{12,40})', ln)
    key = next((k for k, d in {"it": "Guida digitale indipendente", "en": "An independent digital guide", "de": "Unabh", "sl": "Neodvisen"}.items() if d in ln[:900]), None)
    if not key or key in done: continue
    title, items = L[key]
    obj = {"title": title, **{c: {"l": lab, "u": u} for c, lab, u in items}}
    ins = '"legal":' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + ","
    assert ln.count('"footer":{"about":"') == 1
    lines[i] = ln.replace('"footer":{"about":"', '"footer":{' + ins + '"about":"', 1)
    done.add(key)
s = "\n".join(lines)
# de/sl: tabella messaggi in una stringa JS (virgolette escapate come \\" e lettere come \\uXXXX)
for key, head in (("de", '\\"footer\\": {\\"about\\": \\"Ein unabh'), ("sl", '\\"footer\\": {\\"about\\": \\"Neodvisen')):
    title, items = L[key]
    obj = {"title": title, **{c: {"l": lab, "u": u} for c, lab, u in items}}
    txt = json.dumps(obj, ensure_ascii=True).replace('"', '\\"')
    rep(head, head.replace('\\"about\\"', '\\"legal\\": ' + txt + ', \\"about\\"', 1), "msg-" + key)
    done.add(key)
assert done == set(L), done

rep('''  return jsxs("nav", { "aria-label": t("footer.explore"), className: "pce-fnav", children: [
    jsx("h2", { className: "label mb-5 text-gold", children: t("footer.explore") }),
    jsx("div", { className: "pce-fgrid", children: groups })
  ] });''',
'''  /*pce-legal*/
  const legal = ["p", "a", "g", "t", "n"].map((c) => jsx("li", { children: jsx(A, { href: "/" + t("footer.legal." + c + ".u"), prefetch: false, className: cls + " underline underline-offset-4", children: t("footer.legal." + c + ".l") }) }, c));
  return jsxs("div", { className: "pce-fnav", children: [
    jsxs("nav", { "aria-label": t("footer.explore"), children: [
      jsx("h2", { className: "label mb-5 text-gold", children: t("footer.explore") }),
      jsx("div", { className: "pce-fgrid", children: groups })
    ] }),
    jsx("nav", { "aria-label": t("footer.legal.title"), className: "pce-flegal", children: jsx("ul", { className: "pce-flegal-l", children: legal }) })
  ] });''', "helper")
css = '.pce-flegal{margin-top:2rem;padding-top:1rem;border-top:1px solid rgba(255,255,255,.1)}.pce-flegal-l{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:0 1.5rem;font-size:.875rem}'
i = s.index("const __REV_CSS = "); j = s.index("\n", i)
cur = json.loads(s[i + len("const __REV_CSS = "):j].rstrip().rstrip(";"))
s = s[:i] + "const __REV_CSS = %s;" % json.dumps(cur + css) + s[j:]
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8"); print("ok build", int(m.group(1)) + 1)
