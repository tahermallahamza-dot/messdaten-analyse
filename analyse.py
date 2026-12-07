"""Auswertung von Messdaten: Kennwerte, Histogramm und Zuverlässigkeit.

Aufruf:
    python analyse.py messdaten.csv --klassen 4 --lambda-rate 0.001 --t 500

Die CSV-Datei enthält eine Spalte "wert" mit Zahlen (eine Zeile pro Messung).
"""

import argparse
import csv
import math
import statistics
from collections import Counter


def lese_werte(pfad):
    werte = []
    with open(pfad, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for zeile in reader:
            werte.append(float(zeile["wert"]))
    if not werte:
        raise ValueError("Keine Messwerte in der Datei gefunden.")
    return werte


def kennwerte(werte):
    return {
        "Anzahl n": len(werte),
        "Mittelwert": statistics.mean(werte),
        "Median": statistics.median(werte),
        "Standardabweichung (Stichprobe)": statistics.stdev(werte) if len(werte) > 1 else 0.0,
        "Minimum": min(werte),
        "Maximum": max(werte),
    }


def histogramm(werte, anzahl_klassen):
    """Gibt Klassen mit absoluter und relativer Häufigkeit sowie relativer Häufigkeitsdichte aus."""
    x_min, x_max = min(werte), max(werte)
    breite = (x_max - x_min) / anzahl_klassen
    grenzen = [x_min + i * breite for i in range(anzahl_klassen + 1)]
    zaehler = Counter()
    for w in werte:
        index = min(int((w - x_min) / breite), anzahl_klassen - 1) if breite > 0 else 0
        zaehler[index] += 1
    n = len(werte)
    ergebnis = []
    for i in range(anzahl_klassen):
        absolut = zaehler[i]
        relativ = absolut / n
        dichte = relativ / breite if breite > 0 else float("nan")
        ergebnis.append((grenzen[i], grenzen[i + 1], absolut, relativ, dichte))
    return ergebnis


def zuverlaessigkeit(lambda_rate, t):
    """Exponentielles Ausfallmodell: R(t) = exp(-lambda * t), MTTF = 1 / lambda."""
    return {
        "R(t)": math.exp(-lambda_rate * t),
        "MTTF": 1.0 / lambda_rate if lambda_rate > 0 else float("inf"),
    }


def main():
    parser = argparse.ArgumentParser(description="Messdatenauswertung")
    parser.add_argument("datei", help="CSV-Datei mit Spalte 'wert'")
    parser.add_argument("--klassen", type=int, default=5, help="Anzahl der Histogramm-Klassen")
    parser.add_argument("--lambda-rate", type=float, help="Ausfallrate λ in 1/h (optional)")
    parser.add_argument("--t", type=float, help="Zeit t in h für R(t) (optional)")
    args = parser.parse_args()

    werte = lese_werte(args.datei)

    print("== Kennwerte ==")
    for name, wert in kennwerte(werte).items():
        print(f"{name}: {wert:.4f}" if isinstance(wert, float) else f"{name}: {wert}")

    print("\n== Histogramm ==")
    print(f"{'Klasse':>22} {'absolut':>8} {'relativ':>8} {'Dichte':>10}")
    for unten, oben, absolut, relativ, dichte in histogramm(werte, args.klassen):
        bereich = f"[{unten:.3f}; {oben:.3f})"
        print(f"{bereich:>22} {absolut:>8} {relativ:>8.4f} {dichte:>10.4f}")

    if args.lambda_rate is not None and args.t is not None:
        print("\n== Zuverlässigkeit (exponentiell) ==")
        ergebnis = zuverlaessigkeit(args.lambda_rate, args.t)
        print(f"R({args.t} h) = {ergebnis['R(t)']:.4f}")
        print(f"MTTF = {ergebnis['MTTF']:.1f} h")


if __name__ == "__main__":
    main()
