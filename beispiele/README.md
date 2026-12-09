# Beispiele / Examples / أمثلة

| Beispiel | Inhalt | Tests |
|---|---|---|
| [biegespannung.py](biegespannung.py) | Biegespannung und Sicherheit gegen Fließen für einen Flachstahl | `python3 -m unittest test_biegespannung` |
| [inventur_excel/](inventur_excel/) | Excel-Inventurbericht mit Unterbestand-Markierung und Formeln (braucht openpyxl) | `python3 -m unittest test_inventur_report` |
| [stueckliste/](stueckliste/) | Stückliste aus einer Teileliste mit Positionsnummern | `python3 -m unittest test_stueckliste` |
| [cad_parametrik/](cad_parametrik/) | Parametrische Welle, Flansch und Stirnrad (Maßberechnung, CadQuery) | `python -m unittest test_bauteile` |
| [ki_regression/](ki_regression/) | Lineare Drift-Regression mit scikit-learn | `python -m unittest test_drift_regression` |

Die Tests laufen automatisch bei jedem Push über GitHub Actions (`.github/workflows/tests.yml`).

## Biegespannung im Detail / Bending stress in detail / إجهاد الانحناء بالتفصيل

```bash
python3 biegespannung.py --kraft 500 --laenge 200 --breite 20 --hoehe 10 --streckgrenze 355
```

Ausgabe / Output / المخرجات: `Biegespannung sigma_b = 300.00 MPa`, `Sicherheit gegen Fließen S = 1.18`

Formeln / Formulas / المعادلات: M = F·L, W = b·h²/6, σ = M/W, S = R_p/σ.
