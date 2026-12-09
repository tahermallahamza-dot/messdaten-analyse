"""Lineare Regression für Drift-Kontrolle einer Messreihe.

Beispiel für den Einsatz von scikit-learn: Aus einer Messreihe
(Zeit, Messwert) wird ein linearer Trend geschätzt. Die Steigung zeigt,
wie schnell der Messwert driftet.

Aufruf:
    python drift_regression.py messreihe.csv
"""

import argparse
import csv

from sklearn.linear_model import LinearRegression


def lese_messreihe(pfad):
    """Liest eine CSV mit den Spalten zeit und wert."""
    zeiten, werte = [], []
    with open(pfad, newline="", encoding="utf-8") as datei:
        for zeile in csv.DictReader(datei):
            zeiten.append([float(zeile["zeit"])])
            werte.append(float(zeile["wert"]))
    return zeiten, werte


def fitte_trend(zeiten, werte):
    """Passt eine Gerade an und gibt (steigung, achsenabschnitt, R²) zurück."""
    modell = LinearRegression()
    modell.fit(zeiten, werte)
    r2 = modell.score(zeiten, werte)
    return float(modell.coef_[0]), float(modell.intercept_), r2


def main():
    parser = argparse.ArgumentParser(description="Lineare Drift-Regression")
    parser.add_argument("datei", help="CSV mit Spalten zeit und wert")
    args = parser.parse_args()

    zeiten, werte = lese_messreihe(args.datei)
    steigung, achse, r2 = fitte_trend(zeiten, werte)

    print(f"Steigung: {steigung:.4f} pro Zeiteinheit")
    print(f"Achsenabschnitt: {achse:.4f}")
    print(f"R²: {r2:.4f}")


if __name__ == "__main__":
    main()
