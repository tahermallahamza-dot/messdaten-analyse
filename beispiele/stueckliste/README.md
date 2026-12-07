# Beispiel: Stückliste erzeugen / Bill of materials / مثال: إنشاء قائمة المواد

**Deutsch:** Eine Teileliste mit doppelten Sachnummern wird zu einer Stückliste zusammengefasst: gleiche Teile werden addiert, Positionsnummern in Zehnerschritten vergeben. Mit Unit-Tests.
**English:** A parts list with duplicate part numbers is consolidated into a bill of materials: identical parts are summed and item numbers are assigned in steps of 10. Includes unit tests.
**العربية:** تحويل قائمة قطع فيها أرقام متكررة إلى قائمة مواد: القطع المتطابقة تُجمع، وتُعطى أرقام البنود بخطوات من 10. مع اختبارات وحدة.

```bash
python3 stueckliste.py teileliste.csv stueckliste_ausgabe.csv
python3 -m unittest -v test_stueckliste
```

Eingabe / Input / الإدخال: `sachnummer;bezeichnung;menge` (Semikolon). Die Beispieldatei enthält die Schraube S-2050 zweimal, das Ergebnis zeigt 12 Stück.
