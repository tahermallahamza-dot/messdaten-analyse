# Beispiel: Biegespannung eines Flachstahls / Bending stress of a flat bar / مثال: إجهاد الانحناء لشريط مسطح

**Deutsch:** Vorabprüfung eines einseitig eingespannten Flachstahls mit Endlast: Biegemoment, Widerstandsmoment, Biegespannung und Sicherheit gegen Fließen. Mit Unit-Tests.
**English:** Pre-check of a cantilevered flat bar under an end load: bending moment, section modulus, bending stress and safety factor against yield. Includes unit tests.
**العربية:** فحص أولي لشريط مسطح مثبت من طرف واحد وعليه حمل في النهاية: عزم الانحناء، عزم المقاومة، إجهاد الانحناء، ومعامل الأمان ضد الخضوع. مع اختبارات وحدة.

```bash
python3 biegespannung.py --kraft 500 --laenge 200 --breite 20 --hoehe 10 --streckgrenze 355
python3 -m unittest -v test_biegespannung
```

Ausgabe / Output / المخرجات:
```
Biegespannung sigma_b = 300.00 MPa
Sicherheit gegen Fließen S = 1.18
```

Formeln / Formulas / المعادلات: M = F·L, W = b·h²/6, σ = M/W, S = R_p/σ.
