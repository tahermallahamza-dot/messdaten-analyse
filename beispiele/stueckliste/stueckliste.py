#!/usr/bin/env python3
"""Stückliste aus einer Teileliste erzeugen: gleiche Teile zusammenfassen, Positionsnummern vergeben.

Eingabe (CSV, Semikolon): sachnummer;bezeichnung;menge
Ausgabe: CSV mit pos;sachnummer;bezeichnung;menge, sortiert nach Sachnummer.
Gleiche Sachnummer = gleiches Teil, die Mengen werden addiert.
Nur Standardbibliothek.
"""

import argparse
import csv
import sys
from typing import Dict, List, Tuple


def lese_teile(pfad: str) -> List[Dict[str, str]]:
    with open(pfad, newline="", encoding="utf-8") as datei:
        reader = csv.DictReader(datei, delimiter=";")
        pflicht = {"sachnummer", "bezeichnung", "menge"}
        if reader.fieldnames is None or not pflicht.issubset(reader.fieldnames):
            raise ValueError(f"Pflichtspalten fehlen: {sorted(pflicht)}")
        return list(reader)


def erzeuge_stueckliste(zeilen: List[Dict[str, str]]) -> List[Tuple[int, str, str, int]]:
    summen: Dict[str, Tuple[str, int]] = {}
    for zeile, eintrag in enumerate(zeilen, start=2):
        sachnummer = eintrag["sachnummer"].strip()
        if not sachnummer:
            raise ValueError(f"Zeile {zeile}: Sachnummer fehlt")
        try:
            menge = int(eintrag["menge"])
        except ValueError as exc:
            raise ValueError(f"Zeile {zeile}: Menge ist keine ganze Zahl") from exc
        if menge <= 0:
            raise ValueError(f"Zeile {zeile}: Menge muss größer als 0 sein")
        bezeichnung, bisher = summen.get(sachnummer, (eintrag["bezeichnung"].strip(), 0))
        summen[sachnummer] = (bezeichnung, bisher + menge)

    liste = []
    for pos, sachnummer in enumerate(sorted(summen), start=1):
        bezeichnung, menge = summen[sachnummer]
        liste.append((pos * 10, sachnummer, bezeichnung, menge))
    return liste


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Stückliste erzeugen")
    parser.add_argument("eingabe", help="Teileliste (CSV mit Semikolon)")
    parser.add_argument("ausgabe", help="Ausgabedatei für die Stückliste (CSV)")
    args = parser.parse_args(argv)
    try:
        stueckliste = erzeuge_stueckliste(lese_teile(args.eingabe))
    except (OSError, ValueError) as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return 1
    with open(args.ausgabe, "w", newline="", encoding="utf-8") as datei:
        writer = csv.writer(datei, delimiter=";")
        writer.writerow(["pos", "sachnummer", "bezeichnung", "menge"])
        writer.writerows(stueckliste)
    print(f"{len(stueckliste)} Positionen geschrieben nach {args.ausgabe}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
