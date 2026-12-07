import os
import tempfile
import unittest

from openpyxl import load_workbook

from inventur_report import erstelle_bericht, lese_zeilen


class TestInventurReport(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.pfad = os.path.join(self.tmp.name, "bericht.xlsx")
        self.zeilen = lese_zeilen(os.path.join(os.path.dirname(__file__), "beispiel_inventur.csv"))
        erstelle_bericht(self.zeilen, self.pfad)

    def tearDown(self):
        self.tmp.cleanup()

    def test_blaetter_vorhanden(self):
        wb = load_workbook(self.pfad)
        self.assertEqual(wb.sheetnames, ["Bestand", "Nachbestellung"])

    def test_nachbestellung_anzahl(self):
        nb = load_workbook(self.pfad)["Nachbestellung"]
        self.assertEqual(nb.max_row - 1, 3)  # Kopfzeile abziehen

    def test_status_formel(self):
        blatt = load_workbook(self.pfad)["Bestand"]
        self.assertEqual(blatt["F2"].value, '=IF(B2<C2,"Nachbestellen","OK")')

    def test_leerer_preis_bleibt_leer(self):
        blatt = load_workbook(self.pfad)["Bestand"]
        self.assertIsNone(blatt["D7"].value)  # Passfeder hat keinen Preis


if __name__ == "__main__":
    unittest.main()
