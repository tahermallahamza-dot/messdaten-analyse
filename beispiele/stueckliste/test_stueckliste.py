import unittest
from stueckliste import erzeuge_stueckliste


class TestStueckliste(unittest.TestCase):
    def test_gleiche_teile_werden_addiert(self):
        zeilen = [
            {"sachnummer": "S-1", "bezeichnung": "Schraube", "menge": "8"},
            {"sachnummer": "S-1", "bezeichnung": "Schraube", "menge": "4"},
        ]
        self.assertEqual(erzeuge_stueckliste(zeilen), [(10, "S-1", "Schraube", 12)])

    def test_positionsnummern_in_zehnerschritten(self):
        zeilen = [
            {"sachnummer": "B", "bezeichnung": "b", "menge": "1"},
            {"sachnummer": "A", "bezeichnung": "a", "menge": "1"},
        ]
        self.assertEqual(erzeuge_stueckliste(zeilen), [(10, "A", "a", 1), (20, "B", "b", 1)])

    def test_menge_null_wird_abgelehnt(self):
        with self.assertRaises(ValueError):
            erzeuge_stueckliste([{"sachnummer": "A", "bezeichnung": "a", "menge": "0"}])


if __name__ == "__main__":
    unittest.main()
