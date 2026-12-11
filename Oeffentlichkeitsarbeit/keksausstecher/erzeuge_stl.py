#!/usr/bin/env python3
"""ReliHub-Keksausstecher: erzeugt die STL-Dateien für den 3D-Druck.

Alle Teile sind gleich aufgebaut: senkrechte Wände ohne Boden, unten (auf dem
Druckbett) ein breiterer Rand zum Anfassen, oben eine dünnere Schneide. Dadurch
sind alle Hohlräume durchgängig und lassen sich von beiden Seiten säubern.

Teile (alle Maße in Millimetern):
  ausstecher-blume.stl            Umriss der ReliHub-Blume
  stempel-ringe.stl               die fünf FOERBICO-Ringe, passt in den Ausstecher
  ausstecher-blume-mit-ringen.stl beides in einem: außen schneiden, innen 4 mm zurückgesetzt prägen
  stempel-schriftzug-flaeche.stl  „ReliHub“ als volle Buchstaben, gespiegelt
  stempel-schriftzug-kontur.stl   „ReliHub“ nur als Umrisslinie, gespiegelt

Beim Schriftzug hält ein Rahmen in der Ebene des Griffrands die Buchstaben
zusammen; er liegt zurückgesetzt und berührt den Teig nicht.

Die Geometrie der Blume stammt aus reli-hub/logo/relihub-blume.svg:
fünf Kreise mit Radius 100, Mittelpunkte auf einem Kreis mit Radius 98.

Aufruf:  python erzeuge_stl.py [--breite 80] [--schrift /pfad/zur/schrift.ttf]
Braucht: shapely, trimesh, mapbox-earcut, manifold3d, scipy, matplotlib, numpy
"""
import argparse
import math
from pathlib import Path

import trimesh
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

HIER = Path(__file__).parent
STANDARD_SCHRIFT = HIER / "BarlowCondensed-SemiBold.ttf"  # SIL Open Font License, Quelle: github.com/google/fonts

# ---- Maße -----------------------------------------------------------------
LOGO_R, LOGO_D = 100.0, 98.0   # Kreisradius und Mittelpunktsabstand im Logo

RAND_HOEHE = 2.5         # Griffrand (liegt beim Druck auf dem Bett)
WAND_STARK = 1.2         # Wand unterhalb der Schneide
WAND_SCHNEIDE = 0.8      # Schneide (zwei Bahnen bei 0,4-mm-Düse)
HOEHE_SCHNEIDE = 4.0

AUSSTECHER_HOEHE = 16.0
AUSSTECHER_RAND = 5.0    # Griffrand nach außen

STEMPEL_HOEHE = 12.0     # niedriger als der Ausstecher: prägt, schneidet nicht durch
KOMBI_VERSATZ = 4.0      # Kombi-Teil: so weit liegen die Ringe hinter der Schneide zurück
SPIEL = 0.6              # Luft zwischen Ringe-Stempel und Ausstecherwand
RING_RAND = 2.5          # Griffrand der Ringe, je Seite

SCHRIFT_RAND = 0.5       # Verstärkung der Buchstaben in der Ebene des Griffrands
RAHMEN_EINGRIFF = 0.8    # so weit greift der Rahmen oben und unten in die Buchstaben
STEG = 1.4               # Stege, die die Innenformen (R, e, b) am Buchstaben halten
RAHMEN_BREITE = 4.0      # Rahmen, der die Buchstaben zusammenhält
FLAECHE_ANTEIL = 0.62    # Breite des Flächen-Schriftzugs im Verhältnis zur Keksbreite
KONTUR_ANTEIL = 0.85     # Kontur größer, damit zwischen den Linien Platz zum Säubern bleibt


def koerper(flaeche, hoehe, z=0.0):
    """Extrudiert eine (Multi-)Polygonfläche zu einer Liste von Körpern."""
    netze = []
    for p in getattr(flaeche.buffer(0), "geoms", [flaeche]):
        if p.area > 1e-6:
            netz = trimesh.creation.extrude_polygon(p, hoehe)
            netz.apply_translation([0, 0, z])
            netze.append(netz)
    return netze


def aufbau(rand, wand, schneide, hoehe):
    """Gemeinsame Bauweise: Griffrand unten, Wand, oben die Schneide."""
    h_wand = hoehe - HOEHE_SCHNEIDE
    # Splitterlöcher und Haarspalten im Rand schließen, sonst wird der Körper nicht dicht.
    rand = rand.buffer(0.15).buffer(-0.3).buffer(0.15)
    return trimesh.boolean.union(
        koerper(rand, RAND_HOEHE)
        + koerper(wand, h_wand)
        + koerper(schneide, HOEHE_SCHNEIDE + 0.2, h_wand - 0.2),
        engine="manifold",
    )


def kreise(massstab, radius):
    """Die fünf Kreise der Blume; Spitze oben, im Uhrzeigersinn."""
    aus = []
    for i in range(5):
        w = math.radians(90 - 72 * i)
        mx, my = LOGO_D * massstab * math.cos(w), LOGO_D * massstab * math.sin(w)
        aus.append(Point(mx, my).buffer(radius, quad_segs=64))
    return aus


def ohne_kleine_loecher(flaeche, mindestflaeche=4.0):
    """Schließt winzige Löcher, in denen sich nur Teig festsetzen würde."""
    teile = [
        Polygon(p.exterior, [h for h in p.interiors if Polygon(h).area >= mindestflaeche])
        for p in getattr(flaeche, "geoms", [flaeche])
    ]
    return unary_union(teile)


def ausstecher(umriss):
    def ring(breite):
        return umriss.buffer(breite, quad_segs=32).difference(umriss)

    return aufbau(ring(AUSSTECHER_RAND), ring(WAND_STARK), ring(WAND_SCHNEIDE), AUSSTECHER_HOEHE)


def ringstempel(umriss, massstab):
    r_aussen = LOGO_R * massstab - SPIEL
    grenze = umriss.buffer(-SPIEL)  # damit der Stempel in den Ausstecher passt
    wand = unary_union([
        a.difference(i) for a, i in zip(kreise(massstab, r_aussen), kreise(massstab, r_aussen - WAND_STARK))
    ])
    schneide = ohne_kleine_loecher(wand.buffer(-(WAND_STARK - WAND_SCHNEIDE) / 2))
    wand = ohne_kleine_loecher(wand)
    rand = wand.buffer(RING_RAND, quad_segs=16).intersection(grenze)
    return aufbau(rand, wand, schneide, STEMPEL_HOEHE)


def kombi(umriss, massstab):
    """Ausstecher und Ringe in einem Teil: außen schneidet die Wand durch,
    die innen liegenden Ringbögen sind zurückgesetzt und prägen nur."""
    r = LOGO_R * massstab
    scheiben = kreise(massstab, r + 0.5)   # 0,5 mm Überstand: Bögen greifen in die Außenwand
    boegen = unary_union([
        a.difference(i).intersection(unary_union(scheiben[:k] + scheiben[k + 1:]))
        for k, (a, i) in enumerate(zip(kreise(massstab, r), kreise(massstab, r - WAND_STARK)))
    ])
    schneide = ohne_kleine_loecher(boegen.buffer(-(WAND_STARK - WAND_SCHNEIDE) / 2))
    rand = boegen.buffer(RING_RAND, quad_segs=16).intersection(umriss.buffer(0.5))
    innen = aufbau(rand, ohne_kleine_loecher(boegen), schneide, AUSSTECHER_HOEHE - KOMBI_VERSATZ)
    return trimesh.boolean.union([ausstecher(umriss), innen], engine="manifold")


def schriftflaeche(text, schriftdatei, breite):
    pfad = TextPath((0, 0), text, size=100, prop=FontProperties(fname=str(schriftdatei)))
    flaeche = Polygon()
    for punkte in pfad.to_polygons():
        if len(punkte) >= 4:
            # Gegenläufige Konturen (Punzen) heben sich per XOR auf.
            flaeche = flaeche.symmetric_difference(Polygon(punkte).buffer(0))
    x0, y0, x1, y1 = flaeche.bounds
    f = breite / (x1 - x0)
    flaeche = affinity.translate(flaeche, -(x0 + x1) / 2, -(y0 + y1) / 2)
    flaeche = affinity.scale(flaeche, f, f, origin=(0, 0))
    return affinity.scale(flaeche, -1, 1, origin=(0, 0))  # gespiegelt für den Abdruck


def rahmen(schrift):
    """Rechteckrahmen um den Schriftzug; greift oben und unten ein Stück in die Buchstaben."""
    x0, y0, x1, y1 = schrift.bounds
    innen = box(x0 - 1.0, y0 + RAHMEN_EINGRIFF, x1 + 1.0, y1 - RAHMEN_EINGRIFF)
    aussen = box(x0 - 1.0, y0, x1 + 1.0, y1).buffer(RAHMEN_BREITE, quad_segs=16)
    return aussen.difference(innen)


def stege(schrift):
    """Waagrechte Stege durch die Innenformen, nur innerhalb des jeweiligen Buchstabens."""
    aus = []
    for buchstabe in getattr(schrift, "geoms", [schrift]):
        for loch in buchstabe.interiors:
            x0, _, x1, _ = buchstabe.bounds
            my = Polygon(loch).centroid.y
            aus.append(box(x0, my - STEG / 2, x1, my + STEG / 2).intersection(Polygon(buchstabe.exterior)))
    return unary_union(aus)


def schriftstempel(schrift, nur_kontur):
    rand = schrift.buffer(SCHRIFT_RAND, quad_segs=8)
    if nur_kontur:
        kern = schrift.buffer(-WAND_SCHNEIDE)   # bleibt offen
        wand = schneide = schrift.difference(kern)
        rand = unary_union([rand.difference(kern), stege(schrift)])
    else:
        wand = schneide = schrift
    return aufbau(unary_union([rand, rahmen(schrift)]), wand, schneide, STEMPEL_HOEHE)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--breite", type=float, default=80.0, help="Breite des Kekses in mm")
    ap.add_argument("--schrift", type=Path, default=STANDARD_SCHRIFT, help="TTF/OTF für den Schriftzug")
    ap.add_argument("--text", default="ReliHub")
    args = ap.parse_args()

    # Breite der Blume im Logo: 2 · (98·cos 18° + 100)
    logo_breite = 2 * (LOGO_D * math.cos(math.radians(18)) + LOGO_R)
    massstab = args.breite / logo_breite
    umriss = unary_union(kreise(massstab, LOGO_R * massstab))

    flaeche = schriftflaeche(args.text, args.schrift, args.breite * FLAECHE_ANTEIL)
    kontur = schriftflaeche(args.text, args.schrift, args.breite * KONTUR_ANTEIL)
    teile = {
        "ausstecher-blume": ausstecher(umriss),
        "stempel-ringe": ringstempel(umriss, massstab),
        "ausstecher-blume-mit-ringen": kombi(umriss, massstab),
        "stempel-schriftzug-flaeche": schriftstempel(flaeche, nur_kontur=False),
        "stempel-schriftzug-kontur": schriftstempel(kontur, nur_kontur=True),
    }
    for name, netz in teile.items():
        netz.export(HIER / f"{name}.stl")
        mass = " × ".join(f"{m:.1f}" for m in netz.extents)
        print(f"{name}.stl  {mass} mm  wasserdicht={netz.is_watertight}  Körper={netz.body_count}")
    for name, s in (("Fläche", flaeche), ("Kontur", kontur)):
        x0, y0, x1, y1 = s.bounds
        print(f"Schriftzug {name}: {x1 - x0:.1f} × {y1 - y0:.1f} mm")


if __name__ == "__main__":
    main()
