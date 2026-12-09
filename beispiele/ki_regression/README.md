# Drift-Regression mit scikit-learn

Lineare Regression über eine Messreihe (Zeit, Messwert). Die Steigung zeigt, wie stark der Messwert driftet.

## Voraussetzungen
Python 3.8 oder neuer, dann:

    pip install -r requirements.txt

## Verwendung
    python drift_regression.py beispiel_drift.csv

Beispielausgabe:

    Steigung: 0.2564 pro Zeiteinheit
    Achsenabschnitt: 9.9964
    R²: 0.9921

## Tests
    python -m unittest -v test_drift_regression

## Hinweis
Die Beispieldaten sind künstlich erzeugt und dienen nur zum Testen.
