"""Parametrische Bauteile: Welle, Flansch, Stirnrad (Geradverzahnung).

Die Maße werden aus Parametern berechnet und vor dem Erzeugen geprüft.
CadQuery wird nur für die 3D-Modelle gebraucht; die Berechnungen laufen
auch ohne CadQuery.
"""

import math


# ---------- Zahnrad (Formeln nach DIN 3960, Geradverzahnung) ----------

def zahnrad_masse(modul, zaehnezahl, breite):
    """Gibt die Hauptmaße eines Stirnrads zurück."""
    if modul <= 0 or breite <= 0:
        raise ValueError("Modul und Breite müssen positiv sein.")
    if zaehnezahl < 17:
        raise ValueError("Unter 17 Zähnen droht Unterschnitt (20°-Verzahnung).")
    teilkreis = modul * zaehnezahl
    return {
        "teilkreis_d": teilkreis,
        "kopfkreis_da": teilkreis + 2 * modul,
        "fusskreis_df": teilkreis - 2.5 * modul,
        "teilung_p": math.pi * modul,
        "breite_b": breite,
    }


# ---------- Flansch ----------

def flansch_pruefen(aussen_d, bohrung_d, lochkreis_d, anzahl_loecher, loch_d):
    """Prüft die Abmessungen eines Lochflansches."""
    if not (0 < bohrung_d < lochkreis_d < aussen_d):
        raise ValueError("Es muss 0 < Bohrung < Lochkreis < Außendurchmesser gelten.")
    if anzahl_loecher < 3:
        raise ValueError("Mindestens 3 Löcher.")
    if lochkreis_d - loch_d <= bohrung_d or lochkreis_d + loch_d >= aussen_d:
        raise ValueError("Die Löcher passen nicht zwischen Bohrung und Außenkante.")
    teilung = math.pi * lochkreis_d / anzahl_loecher
    if loch_d >= teilung:
        raise ValueError("Die Löcher berühren sich auf dem Lochkreis.")
    return True


# ---------- Welle (abgesetzt, rotationssymmetrisch) ----------

def welle_pruefen(abschnitte):
    """abschnitte: Liste von (durchmesser, laenge) von links nach rechts."""
    if not abschnitte:
        raise ValueError("Mindestens ein Abschnitt nötig.")
    for d, l in abschnitte:
        if d <= 0 or l <= 0:
            raise ValueError("Durchmesser und Länge müssen positiv sein.")
    return sum(l for _, l in abschnitte)


# ---------- 3D-Modelle (CadQuery) ----------

def erzeuge_zahnrad(modul, zaehnezahl, breite, bohrung_d):
    """Einfaches Zahnrad-Modell: Grundkörper mit Kopfkreis und Bohrung.
    Die Zahnform ist vereinfacht (Zylinder auf Teilkreis-Basis)."""
    import cadquery as cq
    m = zahnrad_masse(modul, zaehnezahl, breite)
    koerper = cq.Workplane("XY").circle(m["fusskreis_df"] / 2).extrude(breite)
    return koerper.faces(">Z").workplane().hole(bohrung_d)


def erzeuge_flansch(aussen_d, bohrung_d, lochkreis_d, anzahl_loecher, loch_d, dicke):
    import cadquery as cq
    flansch_pruefen(aussen_d, bohrung_d, lochkreis_d, anzahl_loecher, loch_d)
    koerper = cq.Workplane("XY").circle(aussen_d / 2).extrude(dicke)
    koerper = koerper.faces(">Z").workplane().hole(bohrung_d)
    punkte = [
        (lochkreis_d / 2 * math.cos(2 * math.pi * i / anzahl_loecher),
         lochkreis_d / 2 * math.sin(2 * math.pi * i / anzahl_loecher))
        for i in range(anzahl_loecher)
    ]
    return koerper.faces(">Z").workplane().pushPoints(punkte).hole(loch_d)


def erzeuge_welle(abschnitte, datei_stp=None):
    """Dreht die Welle aus den Abschnitten (Radius, Länge) um die X-Achse."""
    import cadquery as cq
    welle_pruefen(abschnitte)
    profil = [(0, 0)]
    x = 0.0
    for d, l in abschnitte:
        profil.append((x, d / 2))
        x += l
        profil.append((x, d / 2))
    profil.append((x, 0))
    modell = cq.Workplane("XY").polyline(profil).close().revolve(360, (0, 0, 0), (1, 0, 0))
    if datei_stp:
        cq.exporters.export(modell, datei_stp)
    return modell
