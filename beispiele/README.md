# Beispiele / Examples / أمثلة

| Beispiel | Inhalt | Tests |
|---|---|---|
| [biegespannung.py](biegespannung.py) | Biegespannung und Sicherheit gegen Fließen für einen Flachstahl | `python3 -m unittest test_biegespannung` |
| [inventur_excel/](inventur_excel/) | Excel-Inventurbericht mit Unterbestand-Markierung und Formeln (braucht openpyxl) | `python3 -m unittest test_inventur_report` |
| [stueckliste/](stueckliste/) | Stückliste aus einer Teileliste mit Positionsnummern | `python3 -m unittest test_stueckliste` |

Die Tests laufen automatisch bei jedem Push über GitHub Actions (`.github/workflows/tests.yml`).
