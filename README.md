# Messdatenauswertung / Measurement Data Analysis / Auswertung von Messdaten

Ein kleines Python-Werkzeug für die Auswertung von Messreihen: Kennwerte, Histogramm und exponentielle Zuverlässigkeitsanalyse, aus einer CSV-Datei per Kommandozeile.
A small Python command-line tool for evaluating measurement series: descriptive statistics, histogram and exponential reliability analysis from a CSV file.
Ein kleines Python-Kommandozeilenwerkzeug zur Auswertung von Messreihen: Kennwerte, Histogramm und exponentielle Zuverlässigkeitsanalyse aus einer CSV-Datei.

## Warum dieses Werkzeug? / Why this tool? / ليش هالأداة؟

**Deutsch:** Messreihen und Bestandslisten werden oft von Hand in Excel ausgewertet. Die Skripte rechnen dieselben Kennwerte jedes Mal gleich, sind ohne externe Pakete lauffähig und lassen sich in Prüf- oder Wartungsabläufe einbauen.

**English:** Measurement series and stock lists are often evaluated by hand in Excel. These scripts compute the same figures every time, run without external packages, and can be built into test or maintenance workflows.

**العربية:** غالباً بنحسب سلاسل القياسات وقوائم المخزون يدوياً في Excel. هالسكربتات بتحسب نفس القيم بنفس الطريقة كل مرة، وبتشتغل بدون حزم خارجية، وبتتركب بسهولة بسير عمل الفحص أو الصيانة.

---

## Deutsch

### Funktionen
- **Kennwerte**: Anzahl, Mittelwert, Median, Standardabweichung (Stichprobe), Minimum und Maximum
- **Histogramm**: absolute und relative Häufigkeit sowie relative Häufigkeitsdichte je Klasse
- **Zuverlässigkeit** (optional): exponentielles Ausfallmodell mit R(t) = exp(−λ·t) und MTTF = 1/λ

### Voraussetzungen
- Python 3.8 oder neuer
- Keine externen Pakete nötig

### Eingabe
Eine CSV-Datei mit einer Spalte `wert`, eine Messung pro Zeile:

```csv
wert
1.2
1.5
2.1
```

Eine Beispieldatei liegt als `beispiel_messdaten.csv` bei.

### Verwendung
```bash
python analyse.py beispiel_messdaten.csv --klassen 4
python analyse.py beispiel_messdaten.csv --klassen 4 --lambda-rate 0.001 --t 500
```

Beispielausgabe für den zweiten Aufruf (Auszug):
```
R(500.0 h) = 0.6065
MTTF = 1000.0 h
```

### Hinweise
- Die Standardabweichung ist die Stichprobenstandardabweichung (Division durch n−1).
- Die relative Häufigkeitsdichte ist relative Häufigkeit geteilt durch Klassenbreite.
- Die Beispieldaten sind künstlich erzeugt und dienen nur zum Testen.

---

## English

### Features
- **Descriptive statistics**: count, mean, median, sample standard deviation, minimum and maximum
- **Histogram**: absolute and relative frequency, plus relative frequency density per class
- **Reliability** (optional): exponential failure model with R(t) = exp(−λ·t) and MTTF = 1/λ

### Requirements
- Python 3.8 or newer
- No external packages required

### Input
A CSV file with one column named `wert` (German for "value"), one measurement per row:

```csv
wert
1.2
1.5
2.1
```

A sample file, `beispiel_messdaten.csv`, is included.

### Usage
```bash
python analyse.py beispiel_messdaten.csv --klassen 4
python analyse.py beispiel_messdaten.csv --klassen 4 --lambda-rate 0.001 --t 500
```

Example output for the second call (excerpt):
```
R(500.0 h) = 0.6065
MTTF = 1000.0 h
```

### Notes
- The standard deviation is the sample standard deviation (division by n−1).
- Relative frequency density is relative frequency divided by class width.
- The sample data is synthetic and only meant for testing.

---

## العربية

### الميزات
- **الإحصاءات الوصفية (Kennwerte)**: العدد، المتوسط، الوسيط، الانحراف المعياري للعينة، الحد الأدنى والحد الأقصى
- **المدرج التكراري (Histogramm)**: التكرار المطلق والنسبي، وكثافة التكرار النسبي لكل فئة
- **الموثوقية (اختياري)**: نموذج أعطال أسي مع R(t) = exp(−λ·t) وMTTF = 1/λ

### المتطلبات
- Python 3.8 أو أحدث
- لا تحتاج أي حزم خارجية

### الإدخال
ملف CSV فيه عمود واحد اسمه `wert`، وكل قياس في سطر:

```csv
wert
1.2
1.5
2.1
```

ملف الأمثلة `beispiel_messdaten.csv` مرفق مع المشروع.

### الاستخدام
```bash
python analyse.py beispiel_messdaten.csv --klassen 4
python analyse.py beispiel_messdaten.csv --klassen 4 --lambda-rate 0.001 --t 500
```

مثال على المخرجات للأمر الثاني (مقتطف):
```
R(500.0 h) = 0.6065
MTTF = 1000.0 h
```

### ملاحظات
- الانحراف المعياري هو انحراف معياري للعينة (القسمة على n−1).
- كثافة التكرار النسبي = التكرار النسبي ÷ عرض الفئة.
- بيانات الأمثلة مولّدة صناعياً وللاختبار فقط.

---

## Zusatz: Inventur-Auswertung / Inventory check / فحص المخزون

**Deutsch:** `inventur_auswertung.py` prüft eine Bestandsliste, findet Artikel unter dem Mindestbestand, berechnet den Lagerwert und schreibt optional eine Nachbestellliste.
**English:** `inventur_auswertung.py` checks a stock list, finds items below minimum stock, calculates the inventory value and optionally writes a reorder list.
**العربية:** السكربت `inventur_auswertung.py` يفحص قائمة المخزون، ويجد الأصناف تحت الحد الأدنى، ويحسب قيمة المخزون، ويكتب قائمة إعادة الطلب إذا طلبت.

```bash
python inventur_auswertung.py beispiel_inventur.csv --nachbestellliste nachbestellung.csv
```

Spalten / Columns / الأعمدة: `artikel`, `bestand`, `mindestbestand`, `preis` (optional / optional / اختياري).

---

## Beispiele und Kompetenzen / Examples and skills / الأمثلة والمهارات

| Bereich / Area / المجال | Beispiel / Example / المثال |
|---|---|
| Messdaten / Measurement data / بيانات القياس | `analyse.py` (Kennwerte, Histogramm, Zuverlässigkeit) |
| Inventur / Stock check / جرد المخزون | `inventur_auswertung.py`, `beispiele/inventur_excel/` (Excel-Bericht) |
| Konstruktion / Design / التصميم الهندسي | `beispiele/biegespannung.py`, `beispiele/stueckliste/` (Stückliste) |

**Deutsch:** Python (pandas-frei, Standardbibliothek und openpyxl), Unit-Tests mit unittest, GitHub Actions für automatische Tests. Vollständige Übersicht: [beispiele/README.md](beispiele/README.md).
**English:** Python (standard library and openpyxl), unit tests with unittest, GitHub Actions for automated testing. Full overview: [beispiele/README.md](beispiele/README.md).
**العربية:** Python (المكتبة القياسية وopenpyxl)، واختبارات وحدة باستخدام unittest، وGitHub Actions للاختبار التلقائي. التفاصيل الكاملة: [beispiele/README.md](beispiele/README.md).


Änderungen / Changes / التغييرات: [CHANGELOG.md](CHANGELOG.md)
