# Messdatenauswertung

Ein kleines Python-Skript, das Messreihen auswertet:

- **Kennwerte**: Anzahl, Mittelwert, Median, Standardabweichung (Stichprobe), Minimum und Maximum
- **Histogramm**: absolute und relative Häufigkeit sowie relative Häufigkeitsdichte je Klasse
- **Zuverlässigkeit** (optional): exponentielles Ausfallmodell mit R(t) = exp(-λ·t) und MTTF = 1/λ

## Voraussetzungen

- Python 3.8 oder neuer
- Keine externen Pakete nötig

## Eingabe

Eine CSV-Datei mit einer Spalte `wert`, eine Messung pro Zeile:

```csv
wert
1.2
1.5
2.1
```

Eine Beispieldatei liegt als `beispiel_messdaten.csv` bei.

## Verwendung

Nur Kennwerte und Histogramm:

```bash
python analyse.py beispiel_messdaten.csv --klassen 4
```

Mit Zuverlässigkeit (λ in 1/h, t in h):

```bash
python analyse.py beispiel_messdaten.csv --klassen 4 --lambda-rate 0.001 --t 500
```

Beispielausgabe für diesen Aufruf:

```
R(500.0 h) = 0.6065
MTTF = 1000.0 h
```

## Hinweise

- Die Standardabweichung ist die Stichprobenstandardabweichung (Division durch n−1).
- Die relative Häufigkeitsdichte ist relative Häufigkeit geteilt durch Klassenbreite.
- Die Beispieldaten sind künstlich erzeugt und dienen nur zum Testen.
