#!/usr/bin/env python3
"""Kontaktbogen aus build/tutorial.mp4: ein Standbild je Sinneinheit, kurz vor ihrem Sprechende,
mit Einheit und Zeit beschriftet. Zum schnellen Prüfen, ob jeder Schritt sitzt.

Ausgabe: build/kontaktbogen.jpg
Aufruf (im Tutorial-Ordner): python3 ../werkzeug/kontakt.py [--spalten 3]
"""
import argparse
import json
import subprocess
import tempfile
from pathlib import Path

HIER = Path.cwd()
BUILD = HIER / "build"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spalten", type=int, default=3)
    args = ap.parse_args()
    tl = json.loads((BUILD / "timeline.json").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as tmp:
        for i, e in enumerate(tl["einheiten"], 1):
            t = max(e["start"], e["sprechende"] - 0.3)
            beschriftung = f"{e['id']}  {t:.1f} s".replace(":", r"\:")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(BUILD / "tutorial.mp4"),
                            "-frames:v", "1", "-vf",
                            f"scale=640:-1,drawtext=text='{beschriftung}':x=8:y=8:fontsize=22:fontcolor=white:"
                            "box=1:boxcolor=black@0.65:boxborderw=6",
                            f"{tmp}/{i:03d}.jpg"], check=True)
        n = len(tl["einheiten"])
        zeilen = -(-n // args.spalten)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/%03d.jpg", "-vf",
                        f"tile={args.spalten}x{zeilen}:padding=6:color=white", "-frames:v", "1",
                        str(BUILD / "kontaktbogen.jpg")], check=True)
    print(f"build/kontaktbogen.jpg: {n} Standbilder")


if __name__ == "__main__":
    main()
