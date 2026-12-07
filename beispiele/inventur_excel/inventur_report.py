#!/usr/bin/env python3
"""Excel-Inventurbericht: Bestandsliste einlesen, Unterbestand markieren, Nachbestellungen auf eigenem Blatt.

Eingabe: CSV mit artikel, bestand, mindestbestand, preis (optional), Komma oder Punkt als Dezimaltrenner
Ausgabe: .xlsx mit Blatt "Bestand" (Unterbestand rot markiert, Lagerwert als Formel) und "Nachbestellung".
Benötigt: openpyxl
"""

import argparse
import csv
import sys
from typing import List, Optional

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

ROT = PatternFill(start_color="F4CCCC", end_color="F4CCCC", fill_type="solid")
FETT = Font(bold=True)


def _zahl(text: str) -> float:
    return float(text.strip().replace(",", "."))


def lese_zeilen(pfad: str) -> List[dict]:
    with open(pfad, newline="", encoding="utf-8") as datei:
        reader = csv.DictReader(datei)
        pflicht = {"artikel", "bestand", "mindestbestand"}
        if reader.fieldnames is None or not pflicht.issubset(reader.fieldnames):
            raise ValueError(f"Pflichtspalten fehlen: {sorted(pflicht)}")
        zeilen = []
        for zeile, eintrag in enumerate(reader, start=2):
            try:
                preis_text = (eintrag.get("preis") or "").strip()
                zeilen.append({
                    "artikel": eintrag["artikel"].strip(),
                    "bestand": _zahl(eintrag["bestand"]),
                    "mindestbestand": _zahl(eintrag["mindestbestand"]),
                    "preis": _zahl(preis_text) if preis_text else None,
                })
            except ValueError as exc:
                raise ValueError(f"Zeile {zeile}: ungültige Zahl") from exc
    if not zeilen:
        raise ValueError("Die Datei enthält keine Artikel.")
    return zeilen


def erstelle_bericht(zeilen: List[dict], ausgabe: str) -> None:
    wb = Workbook()
    blatt = wb.active
    blatt.title = "Bestand"
    kopf = ["Artikel", "Bestand", "Mindestbestand", "Preis", "Lagerwert", "Status"]
    blatt.append(kopf)
    for c in blatt[1]:
        c.font = FETT

    for i, z in enumerate(zeilen, start=2):
        blatt.append([z["artikel"], z["bestand"], z["mindestbestand"], z["preis"], None, None])
        blatt[f"E{i}"] = f'=IF(D{i}="","",B{i}*D{i})'
        blatt[f"F{i}"] = f'=IF(B{i}<C{i},"Nachbestellen","OK")'
        if z["bestand"] < z["mindestbestand"]:
            for spalte in "ABCDEF":
                blatt[f"{spalte}{i}"].fill = ROT

    letzte = len(zeilen) + 1
    blatt.append([])
    blatt.append(["Summe Lagerwert", None, None, None, f"=SUM(E2:E{letzte})"])
    blatt[f"A{letzte + 2}"].font = FETT

    for spalte, breite in zip("ABCDEF", [30, 12, 16, 12, 14, 16]):
        blatt.column_dimensions[spalte].width = breite

    nb = wb.create_sheet("Nachbestellung")
    nb.append(["Artikel", "Bestand", "Mindestbestand", "Menge"])
    for c in nb[1]:
        c.font = FETT
    for z in sorted(zeilen, key=lambda x: x["mindestbestand"] - x["bestand"], reverse=True):
        if z["bestand"] < z["mindestbestand"]:
            nb.append([z["artikel"], z["bestand"], z["mindestbestand"], z["mindestbestand"] - z["bestand"]])

    wb.save(ausgabe)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Excel-Inventurbericht")
    parser.add_argument("eingabe", help="Bestandsliste (CSV)")
    parser.add_argument("ausgabe", help="Ausgabedatei (.xlsx)")
    args = parser.parse_args(argv)
    try:
        erstelle_bericht(lese_zeilen(args.eingabe), args.ausgabe)
    except (OSError, ValueError) as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return 1
    print(f"Bericht geschrieben: {args.ausgabe}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
