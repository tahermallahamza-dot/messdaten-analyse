"""Parametrische Bauteile: Welle, Flansch, Stirnrad (Geradverzahnung).

Die Maße werden aus Parametern berechnet und vor dem Erzeugen geprüft.
CadQuery wird nur für die 3D-Modelle gebraucht; die Berechnungen laufen
auch ohne CadQuery.
"""

import math

EINGRIFFSWINKEL = math.radians(20)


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

def zahnprofil_punkte(modul, zaehnezahl, schritte=8):
    """Umrisspunkte (x, y) eines Stirnrads mit Evolventenflanken.

    Vereinfachung: Unter dem Grundkreis verläuft die Flanke radial
    bis zum Fußkreis (kein Trochoiden-Fuß).
    """
    zahnrad_masse(modul, zaehnezahl, 1.0)  # prüft die Eingaben
    z = zaehnezahl
    d = modul * z
    rb = d / 2 * math.cos(EINGRIFFSWINKEL)
    ra = d / 2 + modul
    rf = d / 2 - 1.25 * modul
    rs = max(rb, rf)

    def t_von_r(r):
        return math.sqrt((r / rb) ** 2 - 1)

    def winkel_inv(r):
        """Polarwinkel der Evolvente auf Radius r."""
        t = t_von_r(r)
        x = rb * (math.cos(t) + t * math.sin(t))
        y = rb * (math.sin(t) - t * math.cos(t))
        return math.atan2(y, x)

    r_p = d / 2
    winkel_p = winkel_inv(r_p)

    def halber_winkel(r):
        return math.pi / (2 * z) + winkel_p - winkel_inv(r)

    radien = [rs + (ra - rs) * i / schritte for i in range(schritte + 1)]
    if rf < rs:
        radien = [rf] + radien  # radiales Stück unter dem Grundkreis
    punkte = []
    for k in range(z):
        basis = 2 * math.pi * k / z
        halb = [halber_winkel(max(r, rs)) for r in radien]
        # rechte Flanke von Fuß zu Kopf
        for r, h in zip(radien, halb):
            a = basis - h
            punkte.append((r * math.cos(a), r * math.sin(a)))
        # linke Flanke von Kopf zu Fuß
        for r, h in reversed(list(zip(radien, halb))):
            a = basis + h
            punkte.append((r * math.cos(a), r * math.sin(a)))
    return punkte


def erzeuge_zahnrad(modul, zaehnezahl, breite, bohrung_d):
    """Stirnrad mit Evolventenprofil, Bohrung in der Mitte."""
    import cadquery as cq
    punkte = zahnprofil_punkte(modul, zaehnezahl)
    koerper = cq.Workplane("XY").polyline(punkte).close().extrude(breite)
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
