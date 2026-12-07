#!/usr/bin/env python3
"""Biegespannung eines Rechteckquerschnitts (Flachstahl) als Vorabprüfung.

Formeln (Balkentheorie, einseitig eingespannter Träger mit Endlast F):
    M_b = F * L            Biegemoment an der Einspannung
    W_b = b * h^2 / 6      Widerstandsmoment eines Rechteckquerschnitts
    sigma_b = M_b / W_b    Biegespannung
    sicherheit = R_p / sigma_b

Einheiten: F in N, L und b, h in mm, R_p in N/mm^2 (= MPa). Ergebnis in MPa.
"""

import argparse
import sys


def biegespannung(kraft_n: float, laenge_mm: float, breite_mm: float, hoehe_mm: float) -> float:
    if min(kraft_n, laenge_mm, breite_mm, hoehe_mm) <= 0:
        raise ValueError("Alle Eingaben müssen größer als 0 sein.")
    moment_nmm = kraft_n * laenge_mm
    widerstandsmoment_mm3 = breite_mm * hoehe_mm ** 2 / 6
    return moment_nmm / widerstandsmoment_mm3


def sicherheit(streckgrenze_mpa: float, spannung_mpa: float) -> float:
    return streckgrenze_mpa / spannung_mpa


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Biegespannung eines Flachstahls")
    parser.add_argument("--kraft", type=float, required=True, help="Endlast F in N")
    parser.add_argument("--laenge", type=float, required=True, help="Hebelarm L in mm")
    parser.add_argument("--breite", type=float, required=True, help="Breite b in mm")
    parser.add_argument("--hoehe", type=float, required=True, help="Höhe h in mm")
    parser.add_argument("--streckgrenze", type=float, help="R_p in MPa (optional)")
    args = parser.parse_args(argv)

    try:
        sigma = biegespannung(args.kraft, args.laenge, args.breite, args.hoehe)
    except ValueError as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return 1

    print(f"Biegespannung sigma_b = {sigma:.2f} MPa")
    if args.streckgrenze:
        s = sicherheit(args.streckgrenze, sigma)
        print(f"Sicherheit gegen Fließen S = {s:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
