import os
import tempfile
import unittest

from drift_regression import fitte_trend, lese_messreihe


class TestDriftRegression(unittest.TestCase):
    def test_exakte_gerade_wird_erkannt(self):
        zeiten = [[0.0], [1.0], [2.0], [3.0]]
        werte = [1.0, 3.0, 5.0, 7.0]  # y = 2x + 1
        steigung, achse, r2 = fitte_trend(zeiten, werte)
        self.assertAlmostEqual(steigung, 2.0, places=9)
        self.assertAlmostEqual(achse, 1.0, places=9)
        self.assertAlmostEqual(r2, 1.0, places=9)

    def test_csv_wird_gelesen(self):
        inhalt = "zeit,wert\n0,1.5\n1,2.5\n"
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write(inhalt)
            pfad = f.name
        try:
            zeiten, werte = lese_messreihe(pfad)
        finally:
            os.remove(pfad)
        self.assertEqual(zeiten, [[0.0], [1.0]])
        self.assertEqual(werte, [1.5, 2.5])

    def test_beispieldatei_hat_positive_drift(self):
        zeiten, werte = lese_messreihe(os.path.join(os.path.dirname(__file__), "beispiel_drift.csv"))
        steigung, _, r2 = fitte_trend(zeiten, werte)
        self.assertGreater(steigung, 0)
        self.assertGreater(r2, 0.9)


if __name__ == "__main__":
    unittest.main()
