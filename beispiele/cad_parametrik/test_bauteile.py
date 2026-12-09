import unittest

from bauteile import flansch_pruefen, welle_pruefen, zahnrad_masse


class TestZahnrad(unittest.TestCase):
    def test_masse_m2_z20(self):
        m = zahnrad_masse(2, 20, 10)
        self.assertAlmostEqual(m["teilkreis_d"], 40)
        self.assertAlmostEqual(m["kopfkreis_da"], 44)
        self.assertAlmostEqual(m["fusskreis_df"], 35)

    def test_zu_wenige_zaehne(self):
        with self.assertRaises(ValueError):
            zahnrad_masse(2, 12, 10)


class TestFlansch(unittest.TestCase):
    def test_gueltig(self):
        self.assertTrue(flansch_pruefen(100, 20, 70, 4, 8))

    def test_loch_zu_gross(self):
        with self.assertRaises(ValueError):
            flansch_pruefen(100, 20, 70, 12, 20)

    def test_reihenfolge_falsch(self):
        with self.assertRaises(ValueError):
            flansch_pruefen(100, 80, 70, 4, 8)


class TestWelle(unittest.TestCase):
    def test_laenge_summiert(self):
        self.assertEqual(welle_pruefen([(20, 30), (30, 50), (20, 20)]), 100)

    def test_negativer_durchmesser(self):
        with self.assertRaises(ValueError):
            welle_pruefen([(-20, 30)])


if __name__ == "__main__":
    unittest.main()


class TestZahnprofil(unittest.TestCase):
    def test_radien_fuss_und_kopf(self):
        import math
        from bauteile import zahnprofil_punkte
        pts = zahnprofil_punkte(2, 20)
        rs = [math.hypot(x, y) for x, y in pts]
        self.assertAlmostEqual(min(rs), 17.5, places=6)   # Fußkreis = d - 2.5m, halbiert
        self.assertAlmostEqual(max(rs), 22.0, places=6)   # Kopfkreis = d + 2m, halbiert

    def test_anzahl_punkte(self):
        from bauteile import zahnprofil_punkte
        self.assertEqual(len(zahnprofil_punkte(2, 20, schritte=8)), 20 * 2 * (8 + 2))
