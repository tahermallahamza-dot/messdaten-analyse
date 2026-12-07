# Messdatenauswertung / Measurement Data Analysis / Auswertung von Messdaten

Ein kleines Python-Werkzeug für die Auswertung von Messreihen: Kennwerte, Histogramm und exponentielle Zuverlässigkeitsanalyse, aus einer CSV-Datei per Kommandozeile.
A small Python command-line tool for evaluating measurement series: descriptive statistics, histogram and exponential reliability analysis from a CSV file.
Ein kleines Python-Kommandozeilenwerkzeug zur Auswertung von Messreihen: Kennwerte, Histogramm und exponentielle Zuverlässigkeitsanalyse aus einer CSV-Datei.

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
