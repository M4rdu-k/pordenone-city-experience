#!/usr/bin/env python3
"""Muoversi > Autobus: link e descrizione per scaricare gli orari in PDF (pagina ufficiale TPL FVG, servizio urbano di Pordenone)."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
rep('inquadrando il QR code a bordo."', 'inquadrando il QR code a bordo. Gli orari e i percorsi del servizio urbano di Pordenone (linee R, 2, 3, 4, 5, 6, 7, 8) si scaricano in PDF, linea per linea, dalla pagina ufficiale TPL FVG: controlla la data di validità riportata su ogni file."', "it")
rep('scanning the QR code on board."', 'scanning the QR code on board. Timetables and routes of the Pordenone urban service (lines R, 2, 3, 4, 5, 6, 7, 8) can be downloaded as PDF, line by line, from the official TPL FVG page: check the validity date shown on each file."', "en")
rep('Scannen des QR-Codes an Bord."', 'Scannen des QR-Codes an Bord. Fahrpläne und Linienwege des Stadtverkehrs Pordenone (Linien R, 2, 3, 4, 5, 6, 7, 8) können auf der offiziellen TPL-FVG-Seite Linie für Linie als PDF heruntergeladen werden; das Gültigkeitsdatum steht auf jeder Datei."', "de")
rep('s skeniranjem kode QR na vozilu."', 's skeniranjem kode QR na vozilu. Vozni redi in poti mestnega prevoza v Pordenonu (linije R, 2, 3, 4, 5, 6, 7, 8) so na uradni strani TPL FVG na voljo za prenos v PDF, linijo za linijo; datum veljavnosti je naveden na vsaki datoteki."', "sl")
rep('links: [{ label: "tplfvg.it", url: "https://tplfvg.it/it/" },', 'links: [{ label: "tplfvg.it", url: "https://tplfvg.it/it/" }, { label: "Orari PDF \\u2013 Pordenone urbano", url: "https://tplfvg.it/it/servizi/urbani/urbano-pordenone/" },', "link")
rep('__BUILD_ID = "1796262073"', '__BUILD_ID = "1796263074"', "build")
SRC.write_text(s, encoding="utf8")
