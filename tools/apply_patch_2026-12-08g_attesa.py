#!/usr/bin/env python3
"""I riquadri aggiunti dal browser (meteo, webcam, UNESCO, linee bus, popolazione) aspettano
l'idratazione di React: inserirli prima causava ridisegni saltuari su Mappa ed Eventi."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
GUARD = "    if (window.__pceReady && !window.__pceReady()) return;\n"
TARGETS = {  # segno che identifica lo script: (funzione che inserisce, sorgente in tools/)
    'd.id = "pce-meteo-wrap"': ("go", None),
    'Webcam Pordenone centro': ("build", None),
    'al posto della scheda UNESCO': ("build", None),
    'Linee urbane di Pordenone con i colori': ("build", "bus-lines-client.js"),
    'Dati sulla popolazione di Pordenone': ("go", "pop-client.js"),
}
done = set()
for m in reversed(list(re.finditer(r'^const (__\w+) = (?=")', s, re.M))):
    js, end = json.JSONDecoder().raw_decode(s, m.end())
    for mark, (fn, src) in TARGETS.items():
        if mark not in js or not re.search(r"function %s\(\) \{" % fn, js):
            continue
        new, n = re.subn(r"(function %s\(\) \{[ \t]*\n?)" % fn, lambda x: x[1].rstrip(" \t\n") + "\n" + GUARD, js)
        assert n == 1 and mark not in done, (mark, n)
        s = s[:m.end()] + json.dumps(new) + s[end:]
        if src:
            (ROOT / "tools" / src).write_text(new, encoding="utf8")
        done.add(mark)
assert done == set(TARGETS), set(TARGETS) - done

head = "const __MO_JS = "
i = s.index(head) + len(head)
js, end = json.JSONDecoder().raw_decode(s, i)
old = "  function tick() {\n    if (!hydrated()"
assert js.count(old) == 1
js = js.replace(old, "  window.__pceReady = function () { return performance.now() > 10000 || hydrated(); };\n" + old)
s = s[:i] + json.dumps(js) + s[end:]
(ROOT / "tools" / "mo-client.js").write_text(js, encoding="utf8")

m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
