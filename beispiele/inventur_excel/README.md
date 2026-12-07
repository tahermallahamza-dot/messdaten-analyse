# Beispiel: Excel-Inventurbericht / Excel inventory report / مثال: تقرير جرد في Excel

**Deutsch:** Eine Bestandsliste wird als Excel-Datei aufbereitet: Unterbestand rot markiert, Lagerwert mit Formeln, eigenes Blatt für Nachbestellungen. Mit Unit-Tests.
**English:** A stock list is turned into an Excel workbook: items below minimum highlighted in red, stock value calculated with formulas, and a separate sheet for reorders. Includes unit tests.
**العربية:** تحويل قائمة المخزون إلى ملف Excel: الأصناف تحت الحد الأدنى بلون أحمر، وقيمة المخزون بمعادلات، وورقة منفصلة لطلبات إعادة التوريد. مع اختبارات وحدة.

```bash
pip install -r requirements.txt
python3 inventur_report.py beispiel_inventur.csv inventur_bericht.xlsx
python3 -m unittest -v test_inventur_report
```
