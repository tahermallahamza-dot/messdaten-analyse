#!/usr/bin/env python3
"""Inventur-Auswertung: Bestandsliste prüfen, Nachbestellungen finden, Lagerwert berechnen.

Eingabe: CSV mit Spalten
    artikel, bestand, mindestbestand, preis   (preis optional, Komma oder Punkt als Dezimaltrenner)

Ausgabe: Übersicht auf der Konsole und optional eine CSV mit den Nachbestellungen.
Nur Standardbibliothek, keine externen Pakete.
"""

import argparse
import csv
import sys
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Artikel:
    name: str
    bestand: float
    mindestbestand: float
    preis: Optional[float]

    @property
    def nachbestellen(self) -> bool:
        return self.bestand < self.mindestbestand

    @property
    def fehlmenge(self) -> float:
        return max(0.0, self.mindestbestand - self.bestand)

    @property
    def lagerwert(self) -> Optional[float]:
        return None if self.preis is None else self.bestand * self.preis


def _zahl(text: str, feld: str, zeile: int) -> float:
    try:
        return float(text.strip().replace(",", "."))
    except ValueError as exc:
        raise ValueError(f"Zeile {zeile}: '{feld}' ist keine Zahl: {text!r}") from exc


def lese_artikel(pfad: str) -> List[Artikel]:
    artikel = []
    with open(pfad, newline="", encoding="utf-8") as datei:
        reader = csv.DictReader(datei)
        pflicht = {"artikel", "bestand", "mindestbestand"}
        if reader.fieldnames is None or not pflicht.issubset(reader.fieldnames):
            raise ValueError(f"Pflichtspalten fehlen: {sorted(pflicht)}")
        for zeile, eintrag in enumerate(reader, start=2):
            preis_text = (eintrag.get("preis") or "").strip()
            artikel.append(
                Artikel(
                    name=eintrag["artikel"].strip(),
                    bestand=_zahl(eintrag["bestand"], "bestand", zeile),
                    mindestbestand=_zahl(eintrag["mindestbestand"], "mindestbestand", zeile),
                    preis=_zahl(preis_text, "preis", zeile) if preis_text else None,
                )
            )
    if not artikel:
        raise ValueError("Die Datei enthält keine Artikel.")
    return artikel


def schreibe_nachbestellliste(artikel: List[Artikel], pfad: str) -> None:
    with open(pfad, "w", newline="", encoding="utf-8") as datei:
        writer = csv.writer(datei, delimiter=";")
        writer.writerow(["artikel", "bestand", "mindestbestand", "nachbestellen_menge"])
        for a in artikel:
            if a.nachbestellen:
                writer.writerow([a.name, a.bestand, a.mindestbestand, a.fehlmenge])


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Inventur-Auswertung")
    parser.add_argument("datei", help="CSV-Datei mit Bestandsliste")
    parser.add_argument("--nachbestellliste", help="Ausgabedatei für Nachbestellungen (CSV, Semikolon)")
    args = parser.parse_args(argv)

    try:
        artikel = lese_artikel(args.datei)
    except (OSError, ValueError) as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return 1

    nachbestellen = [a for a in artikel if a.nachbestellen]
    werte = [a.lagerwert for a in artikel if a.lagerwert is not None]

    print("== Übersicht ==")
    print(f"Artikel gesamt:        {len(artikel)}")
    print(f"Nachzubestellen:       {len(nachbestellen)}")
    if werte:
        print(f"Lagerwert (Summe):     {sum(werte):,.2f}")

    print("\n== Nachbestellen ==")
    if not nachbestellen:
        print("Keine Artikel unter dem Mindestbestand.")
    else:
        print(f"{'Artikel':<30}{'Bestand':>10}{'Min.':>10}{'Menge':>10}")
        for a in sorted(nachbestellen, key=lambda x: x.fehlmenge, reverse=True):
            print(f"{a.name:<30}{a.bestand:>10g}{a.mindestbestand:>10g}{a.fehlmenge:>10g}")

    if args.nachbestellliste:
        schreibe_nachbestellliste(artikel, args.nachbestellliste)
        print(f"\nNachbestellliste geschrieben: {args.nachbestellliste}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
