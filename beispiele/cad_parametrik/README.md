# Parametrische Bauteile: Welle, Flansch, Stirnrad

Maße werden aus Parametern berechnet und vor dem Erzeugen geprüft. Die Formeln für das Stirnrad folgen der Geradverzahnung (DIN 3960).

## Tests (ohne CAD)
    python -m unittest -v test_bauteile

## 3D-Modelle (CadQuery)
    pip install cadquery
    python -c "import bauteile as b; b.erzeuge_welle([(20,30),(30,50),(20,20)], 'welle.step')"

Das Zahnrad hat ein Evolventenprofil (20° Eingriffswinkel). Unter dem Grundkreis verläuft die Flanke radial bis zum Fußkreis, ein echter Trochoiden-Fuß fehlt noch.

## Beispielmaße
| Bauteil | Parameter | Volumen (CadQuery) |
|---|---|---|
| Welle | 3 Abschnitte (Ø20/30/20 mm, Länge 30/50/20 mm) | ca. 51 050 mm³ |
| Flansch | Ø100, Bohrung Ø20, Lochkreis Ø70, 4 Löcher Ø8, Dicke 10 mm | ca. 73 388 mm³ |
| Zahnrad | Modul 2, 20 Zähne, Breite 10 mm, Bohrung Ø10 | ca. 11 460 mm³ |

## Hinweis
Die Modelle sind für Lernzwecke und Entwürfe gedacht. Vor dem Fertigen müssen Maße, Werkstoff und Toleranzen geprüft werden.
