import unittest
from biegespannung import biegespannung, sicherheit


class TestBiegespannung(unittest.TestCase):
    def test_beispiel(self):
        # F=500 N, L=200 mm, b=20 mm, h=10 mm: M=100000 Nmm, W=333.33 mm^3 -> 300 MPa
        self.assertAlmostEqual(biegespannung(500, 200, 20, 10), 300.0, places=6)

    def test_sicherheit(self):
        self.assertAlmostEqual(sicherheit(355, 300), 355 / 300, places=6)

    def test_ungueltige_eingabe(self):
        with self.assertRaises(ValueError):
            biegespannung(0, 200, 20, 10)


if __name__ == "__main__":
    unittest.main()
