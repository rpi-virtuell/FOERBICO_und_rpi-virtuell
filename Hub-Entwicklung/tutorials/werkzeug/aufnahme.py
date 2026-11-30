# /// script
# requires-python = ">=3.10"
# dependencies = ["playwright>=1.48"]
# ///
"""Nimmt ein Tutorial im echten Hub auf: Chrome wird ferngesteuert, jeder Schritt aus der
Handlungsregie (`> aktion:` im Sprechtext) passiert genau dann, wenn das Ankerwort fällt.

Voraussetzung: build/timeline.json und build/stimme.wav aus align.py.

Ablauf:
1. Chrome (ohne Fenster) öffnet die Startadresse aus dem Sprechtext (Zeile `Start: …`).
2. Eine Einblendungsebene kommt in die Seite: Mauszeiger, Klick-Welle, Rahmen, Titelkarte,
   Kapitelzeile, Infokasten. Sie fängt keine Klicks ab.
3. Chrome liefert per Screencast jedes neu gezeichnete Bild (1920×1080) mit Zeitstempel.
4. Die Schritte laufen nach der Uhr ab; Klicks und Eingaben sind echte Maus- und Tastaturereignisse.
5. ffmpeg setzt die Bilder zu 30 fps zusammen und legt die Tonspur darunter.

Ausgabe: build/tutorial.mp4 (und build/aufnahme.log mit allen Schritten und Verspätungen)

Aufruf (im Tutorial-Ordner): uv run ../werkzeug/aufnahme.py [--vorlauf 6]
"""
import argparse
import asyncio
import base64
import json
import re
import shutil
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

from playwright.async_api import async_playwright

HIER = Path.cwd()
BUILD = HIER / "build"
BREITE, HOEHE, DPR = 1280, 720, 1.5     # CSS-Pixel; der Screencast liefert 1920×1080
VORLAUF_ZEIGER = 0.7                    # Sekunden, die der Zeiger vor dem Ankerwort losfährt
FPS = 30

EBENE_JS = r"""
(() => {
  if (window.__tut) return;
  const css = `
    #tut-ebene, #tut-ebene * { box-sizing: border-box; }
    #tut-ebene { position: fixed; inset: 0; pointer-events: none; z-index: 2147483647; }
    #tut-zeiger { position: fixed; left: 0; top: 0; width: 30px; height: 30px; transform: translate(900px, 520px);
      filter: drop-shadow(0 2px 3px rgba(0,0,0,.35)); }
    #tut-welle { position: fixed; width: 56px; height: 56px; margin: -28px 0 0 -28px; border-radius: 50%;
      border: 4px solid #FFA500; opacity: 0; transform: scale(.3); }
    #tut-welle.an { animation: tut-welle .6s ease-out; }
    @keyframes tut-welle { 0% { opacity: .95; transform: scale(.3); } 100% { opacity: 0; transform: scale(1.4); } }
    #tut-ring { position: fixed; border: 4px solid #FFA500; border-radius: 14px; opacity: 0;
      box-shadow: 0 0 0 9999px rgba(31,29,26,.16); transition: opacity .35s ease, left .35s ease, top .35s ease, width .35s ease, height .35s ease; }
    #tut-ring.an { opacity: 1; }
    #tut-titel { position: fixed; inset: 0; background: #f4efe4; display: flex; flex-direction: column;
      align-items: center; justify-content: center; gap: 18px; opacity: 0; transition: opacity .6s ease; }
    #tut-titel.an { opacity: 1; }
    #tut-titel .t1 { font: 400 64px/1.15 Georgia, serif; color: #1f1d1a; text-align: center; max-width: 80%; }
    #tut-titel .t2 { font: italic 400 28px Georgia, serif; color: #203A8F; }
    #tut-titel .strich { width: 90px; height: 5px; background: #FFA500; margin-top: 6px; }
    #tut-kapitel { position: fixed; left: 24px; bottom: 22px; padding: 8px 16px; border-radius: 10px;
      background: rgba(244,239,228,.94); color: #1f1d1a; font: 400 17px Georgia, serif;
      border-left: 4px solid #203A8F; opacity: 0; transition: opacity .5s ease; }
    #tut-kapitel.an { opacity: 1; }
    #tut-kasten { position: fixed; left: 50%; bottom: 90px; transform: translateX(-50%); max-width: 80%;
      padding: 14px 22px; border-radius: 12px; background: #fff; color: #1f1d1a; border: 2px solid #203A8F;
      box-shadow: 0 8px 24px rgba(0,0,0,.18); font: 16px/1.4 system-ui, sans-serif; opacity: 0; transition: opacity .4s ease; }
    #tut-kasten.an { opacity: 1; }
    #tut-kasten b { display: block; color: #203A8F; margin-bottom: 4px; }
    #tut-titel.an ~ #tut-kapitel, #tut-titel.an ~ #tut-zeiger { opacity: 0; }
    #tut-zeiger { transition-property: transform, opacity; }
    #tut-kasten span { font-family: ui-monospace, Menlo, monospace; font-size: 14px; word-break: break-all; }
  `;
  const ZEIGER = '<svg viewBox="0 0 24 24" width="30" height="30"><path d="M3 2 L3 19 L7.6 14.8 L10.6 21.6 L13.6 20.3 L10.7 13.6 L17 13.6 Z" fill="#1f1d1a" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>';
  const $ = id => document.getElementById(id);
  function bau() {
    if ($('tut-ebene')) return;
    const st = document.createElement('style'); st.textContent = css; document.documentElement.appendChild(st);
    const eb = document.createElement('div'); eb.id = 'tut-ebene';
    eb.innerHTML = '<div id="tut-ring"></div><div id="tut-welle"></div><div id="tut-titel"><div class="t1"></div><div class="t2"></div><div class="strich"></div></div><div id="tut-kapitel"></div><div id="tut-kasten"></div><div id="tut-zeiger">' + ZEIGER + '</div>';
    document.documentElement.appendChild(eb);
  }
  window.__tut = {
    bau,
    zeiger(x, y, d) { bau(); const z = $('tut-zeiger'); z.style.transition = d ? `transform ${d}s cubic-bezier(.45,0,.2,1), opacity .4s ease` : 'opacity .4s ease'; z.style.transform = `translate(${x - 4}px, ${y - 3}px)`; },
    welle(x, y) { const w = $('tut-welle'); w.style.left = x + 'px'; w.style.top = y + 'px'; w.classList.remove('an'); void w.offsetWidth; w.classList.add('an'); },
    ring(r) { const g = $('tut-ring'), p = 8; Object.assign(g.style, { left: (r.x - p) + 'px', top: (r.y - p) + 'px', width: (r.width + 2 * p) + 'px', height: (r.height + 2 * p) + 'px' }); g.classList.add('an'); },
    ringAus() { $('tut-ring').classList.remove('an'); },
    titel(a, b) { bau(); const t = $('tut-titel'); t.querySelector('.t1').textContent = a || ''; t.querySelector('.t2').textContent = b || ''; t.classList.add('an'); },
    titelAus() { $('tut-titel').classList.remove('an'); },
    kapitel(text) { const k = $('tut-kapitel'); k.textContent = text; k.classList.add('an'); },
    kasten(kopf, text) { const k = $('tut-kasten'); k.innerHTML = '<b></b><span></span>'; k.querySelector('b').textContent = kopf; k.querySelector('span').textContent = text; k.classList.add('an'); },
    kastenAus() { $('tut-kasten').classList.remove('an'); },
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bau); else bau();
})();
"""


def norm(wort: str) -> str:
    w = unicodedata.normalize("NFC", wort.lower()).replace("ß", "ss")
    return re.sub(r"[^\w]", "", w)


def zerlege(zeile: str) -> dict:
    """`klick role=button[name="X"] @Wort+0.3` → Verb, Ziel, Texte in „…“, Anker"""
    m = re.search(r"\s@(\S+)\s*$", zeile)
    anker = m.group(1) if m else "0s"
    rest = (zeile[:m.start()] if m else zeile).strip()
    verb, _, rest = rest.partition(" ")
    texte = re.findall(r"„([^“]*)“", rest)
    ziel = re.sub(r"„[^“]*“", "", rest).strip()
    return {"verb": verb.lower(), "ziel": ziel, "texte": texte, "anker": anker, "zeile": zeile}


def ankerzeit(e: dict, anker: str) -> float:
    m = re.fullmatch(r"(.+?)([+-]\d+(?:[.,]\d+)?)?", anker)
    basis, versatz = m.group(1), float((m.group(2) or "0").replace(",", "."))
    if re.fullmatch(r"\d+(?:[.,]\d+)?s", basis):
        return e["start"] + float(basis[:-1].replace(",", ".")) + versatz
    if basis == "ende":
        return e["sprechende"] + versatz
    nr = 1
    if "#" in basis:
        basis, n = basis.split("#", 1)
        nr = int(n)
    such, gefunden = norm(basis), 0
    for w in e["woerter"]:
        if such and such in norm(w["w"]):
            gefunden += 1
            if gefunden == nr:
                return w["start"] + versatz
    sys.exit(f"{e['id']}: Ankerwort „{basis}“ ({nr}.) kommt im Text nicht vor")


def startadresse() -> str:
    for zeile in (HIER / "sprechtext.md").read_text(encoding="utf-8").splitlines():
        if m := re.match(r"Start:\s*(\S+)", zeile):
            return m.group(1)
    sys.exit("Im Kopf des Sprechtexts fehlt die Zeile „Start: https://…“")


def schritte_aus(tl: dict) -> list[dict]:
    schritte = []
    erste = {}
    for e in tl["einheiten"]:
        erste.setdefault(e["szene"], e)
        for zeile in e.get("aktionen") or []:
            s = zerlege(zeile)
            s["t"] = ankerzeit(e, s["anker"])
            s["einheit"] = e["id"]
            schritte.append(s)
    titel = {sz["nr"]: sz["titel"] for sz in tl["szenen"]}
    for nr, e in erste.items():
        schritte.append({"verb": "kapitel", "ziel": "", "texte": [f"{nr} · {titel[nr]}"], "anker": "start",
                         "zeile": "(Kapitel)", "t": e["start"] + 0.2, "einheit": e["id"]})
    for s in schritte:  # Zeigerbewegungen beginnen vor dem Ankerwort
        s["beginn"] = s["t"] - (VORLAUF_ZEIGER if s["verb"] in ("zeige", "schwebe", "klick", "tippe") else 0)
    return sorted(schritte, key=lambda s: s["beginn"])


class Aufnahme:
    def __init__(self, page, log):
        self.page, self.log, self.t0 = page, log, None
        self.zeiger = (BREITE * 0.7, HOEHE * 0.72)

    def jetzt(self) -> float:
        return time.time() - self.t0

    async def warte_bis(self, t: float):
        if self.t0 is None:
            return
        rest = t - self.jetzt()
        if rest > 0:
            await asyncio.sleep(rest)

    async def element(self, ziel: str, scrollen: bool = True):
        """Liefert (x, y, Rechteck) in CSS-Pixeln; scrollt sanft, wenn das Ziel nicht ganz zu sehen ist."""
        if m := re.fullmatch(r"punkt\s+(\d+)\s*,\s*(\d+)", ziel):
            x, y = int(m.group(1)), int(m.group(2))
            return x, y, {"x": x - 20, "y": y - 20, "width": 40, "height": 40}
        loc = self.page.locator(ziel).first
        await loc.wait_for(state="visible", timeout=10000)
        box = await loc.bounding_box()
        if scrollen and (box["y"] < 70 or box["y"] + box["height"] > HOEHE - 60):
            await loc.evaluate("e => e.scrollIntoView({ behavior: 'smooth', block: 'center' })")
            await asyncio.sleep(0.7)
            box = await loc.bounding_box()
        return box["x"] + box["width"] / 2, box["y"] + box["height"] / 2, box

    async def fahre(self, x: float, y: float, dauer: float, echt: bool):
        """Eingeblendeter Zeiger gleitet zum Ziel; die echte Maus folgt nur, wenn `echt` (Hover-Effekte)."""
        await self.page.evaluate("([x, y, d]) => __tut.zeiger(x, y, d)", [x, y, dauer])
        if echt:
            await self.page.mouse.move(x, y, steps=12)
        self.zeiger = (x, y)

    async def schritt(self, s: dict):
        v, p = s["verb"], self.page
        if v == "titel":
            if s["ziel"] == "aus":
                await p.evaluate("__tut.titelAus()")
            else:
                await p.evaluate("([a, b]) => __tut.titel(a, b)", (s["texte"] + ["", ""])[:2])
        elif v == "kapitel":
            await p.evaluate("t => __tut.kapitel(t)", s["texte"][0])
        elif v == "ring":
            if s["ziel"] == "aus":
                await p.evaluate("__tut.ringAus()")
            else:
                _, _, box = await self.element(s["ziel"])
                await p.evaluate("r => __tut.ring(r)", box)
        elif v == "scrolle":
            loc = p.locator(s["ziel"]).first
            await loc.wait_for(state="visible", timeout=10000)
            await loc.evaluate("e => e.scrollIntoView({ behavior: 'smooth', block: 'center' })")
        elif v in ("zeige", "schwebe", "klick", "tippe"):
            x, y, _ = await self.element(s["ziel"])
            await self.fahre(x, y, VORLAUF_ZEIGER, echt=(v == "schwebe"))
            if v in ("zeige", "schwebe"):
                return
            await self.warte_bis(s["t"])
            await p.evaluate("([x, y]) => __tut.welle(x, y)", [x, y])
            await p.mouse.click(x, y)
            if v == "tippe":
                await asyncio.sleep(0.25)
                await p.keyboard.type(s["texte"][0], delay=120)
        elif v == "einblenden":
            if s["ziel"] == "aus":
                await p.evaluate("__tut.kastenAus()")
            elif s["ziel"] == "zwischenablage":
                try:
                    text = await p.evaluate("navigator.clipboard.readText()")
                except Exception:
                    text = ""
                text = text or p.url   # „Link kopieren“ im Hub kopiert die Adresse der Seite
                kurz = text if len(text) <= 70 else text[:67] + "…"
                await p.evaluate("([a, b]) => __tut.kasten(a, b)", ["Link kopiert", kurz])
            else:
                await p.evaluate("([a, b]) => __tut.kasten(a, b)", (s["texte"] + ["", ""])[:2])
        elif v == "warte":
            await p.locator(s["ziel"]).first.wait_for(state="visible", timeout=15000)
        else:
            sys.exit(f"{s['einheit']}: unbekannte Aktion „{v}“ in: {s['zeile']}")


async def aufnehmen(vorlauf: float):
    tl = json.loads((BUILD / "timeline.json").read_text(encoding="utf-8"))
    schritte = schritte_aus(tl)
    bilder = BUILD / "bilder"
    shutil.rmtree(bilder, ignore_errors=True)
    bilder.mkdir(parents=True)
    zeiten: list[float] = []
    log = open(BUILD / "aufnahme.log", "w", encoding="utf-8")

    async with async_playwright() as pw:
        browser = await pw.chromium.launch(channel="chrome", headless=True)
        kontext = await browser.new_context(viewport={"width": BREITE, "height": HOEHE}, device_scale_factor=DPR,
                                            permissions=["clipboard-read", "clipboard-write"], locale="de-DE")
        await kontext.add_init_script(EBENE_JS)
        page = await kontext.new_page()
        a = Aufnahme(page, log)
        await page.goto(startadresse())
        await page.evaluate("__tut.bau()")
        await page.mouse.move(*a.zeiger)
        await page.evaluate("([x, y]) => __tut.zeiger(x, y, 0)", list(a.zeiger))
        # Schritte vor dem ersten Wort (z. B. Titelkarte) laufen schon im Vorlauf
        erstes = tl["einheiten"][0]["start"]
        frueh = [s for s in schritte if s["beginn"] <= erstes + 0.05 and s["verb"] == "titel"]
        for s in frueh:
            await a.schritt(s)
            schritte.remove(s)
        await asyncio.sleep(vorlauf)   # Live-Daten laden lassen

        cdp = await kontext.new_cdp_session(page)

        def bild(ev):
            zeiten.append(ev["metadata"]["timestamp"])
            (bilder / f"{len(zeiten):06d}.jpg").write_bytes(base64.b64decode(ev["data"]))
            asyncio.ensure_future(cdp.send("Page.screencastFrameAck", {"sessionId": ev["sessionId"]}))

        cdp.on("Page.screencastFrame", bild)
        await cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 92, "maxWidth": BREITE * DPR,
                                                 "maxHeight": HOEHE * DPR, "everyNthFrame": 1})
        a.t0 = time.time()
        for s in schritte:
            await a.warte_bis(s["beginn"])
            spaet = a.jetzt() - s["beginn"]
            print(f"{a.jetzt():7.2f}  {s['einheit']}  {s['zeile']}" + (f"   (+{spaet:.2f} s)" if spaet > 0.15 else ""),
                  file=log, flush=True)
            await a.schritt(s)
        await a.warte_bis(tl["dauer"] + 0.2)
        await cdp.send("Page.stopScreencast")
        await asyncio.sleep(0.3)
        t0 = a.t0
        await browser.close()
    log.close()
    return tl["dauer"], t0, zeiten, bilder


def zusammensetzen(dauer: float, t0: float, zeiten: list[float], bilder: Path):
    rel = [z - t0 for z in zeiten]
    # letztes Bild vor dem Start als Anfang, danach alle Bilder bis zum Ende
    anfang = max([i for i, r in enumerate(rel) if r <= 0] or [0])
    folge = [(max(0.0, rel[i]), bilder / f"{i + 1:06d}.jpg") for i in range(anfang, len(rel)) if rel[i] < dauer]
    zeilen = []
    for k, (t, datei) in enumerate(folge):
        bis = folge[k + 1][0] if k + 1 < len(folge) else dauer
        zeilen += [f"file '{datei}'", f"duration {max(bis - t, 0.001):.4f}"]
    zeilen.append(f"file '{folge[-1][1]}'")
    liste = BUILD / "bilder.txt"
    liste.write_text("\n".join(zeilen) + "\n", encoding="utf-8")
    ziel = BUILD / "tutorial.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(liste),
                    "-i", str(BUILD / "stimme.wav"),
                    "-vf", f"scale=1920:1080:flags=lanczos,fps={FPS},format=yuv420p",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a", "160k",
                    "-t", f"{dauer:.3f}", "-movflags", "+faststart", str(ziel)], check=True)
    print(f"{ziel.relative_to(HIER)}: {len(folge)} Bilder aus dem Screencast, {dauer:.1f} s")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vorlauf", type=float, default=6.0, help="Sekunden zum Laden vor dem ersten Wort")
    args = ap.parse_args()
    dauer, t0, zeiten, bilder = asyncio.run(aufnehmen(args.vorlauf))
    if not zeiten:
        sys.exit("Keine Bilder aus dem Screencast erhalten.")
    zusammensetzen(dauer, t0, zeiten, bilder)
    spaet = [z for z in (BUILD / "aufnahme.log").read_text(encoding="utf-8").splitlines() if "(+" in z]
    if spaet:
        print("Verspätete Schritte (siehe build/aufnahme.log):")
        print("\n".join("  " + z for z in spaet))


if __name__ == "__main__":
    main()
