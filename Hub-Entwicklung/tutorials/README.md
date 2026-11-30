# ReliHub-Tutorials

Kurze Bildschirm-Tutorials zur Oberfläche des ReliHub, gebaut wie das Erklärvideo
[„Auf dem Weg zum Community-Hub“](../../Events/workshops/2026-11-14-CollaborAID-Panel/): Ein Drehbuch in
Sinneinheiten wird in einem Stück eingesprochen und automatisch geschnitten. Statt gezeichneter
Szenen steuert ein Skript den echten Hub im Browser, und jeder Klick passiert genau dann, wenn das
passende Wort fällt.

Weil das Bild aus dem laufenden Hub kommt, rendert man ein Tutorial nach einer Änderung an der
Oberfläche einfach neu. Die Stimme bleibt, solange der Text gleich bleibt.

| Ordner | Inhalt |
|---|---|
| [werkzeug/](werkzeug/) | Die Werkzeugkette (Python, läuft mit `uv`) |
| [01-material-finden-teilen/](01-material-finden-teilen/) | Pilot: Material finden, öffnen, Link weitergeben |

Lizenz: Drehbücher, Werkzeuge und Videos stehen unter CC BY 4.0, FOERBICO / Comenius-Institut.

## Ablauf

Voraussetzungen: `python3`, [`uv`](https://docs.astral.sh/uv/), `ffmpeg`, Google Chrome. Alle Befehle
laufen im Ordner des Tutorials, zum Beispiel `01-material-finden-teilen/`.

1. **Drehbuch** in `sprechtext.md` schreiben (Format unten), dann zerlegen:
   `python3 ../werkzeug/parse.py` → `build/beats.json` und die Lesevorlage `build/lesetext.html`.
2. **Probeton** ohne eigene Aufnahme: `python3 ../werkzeug/testaufnahme.py` (macOS-Stimme Anna),
   damit Drehbuch und Klickwege getestet werden können, bevor jemand einspricht.
3. **Einsprechen** in einem Stück, Datei nach `aufnahme/` legen.
4. **Schneiden:** `uv run ../werkzeug/align.py aufnahme/meine.wav --modell medium`
   → `build/stimme.wav` und `build/timeline.json` mit der Zeit jedes Wortes.
5. **Aufnehmen:** `uv run ../werkzeug/aufnahme.py` → `build/tutorial.mp4` (1920×1080, 30 fps).
   `build/aufnahme.log` listet jeden Schritt; verspätete Schritte stehen am Ende der Ausgabe.
6. **Prüfen:** `python3 ../werkzeug/kontakt.py` → `build/kontaktbogen.jpg`, ein Standbild je Einheit.
7. **Veröffentlichen:** `python3 ../werkzeug/untertitel.py` → Untertitel (WebVTT, SRT) und Kapitel
   in `veroeffentlichung/`.

Nach einer Änderung im Hub reichen die Schritte 5 und 6. Nach einer Änderung am Text werden die
betroffenen Absätze nachgesprochen und mit `align.py … --nach aufnahme/nachaufnahme.wav` eingesetzt.

## Drehbuch-Format

Wie beim Erklärvideo, dazu zwei Arten von Regiezeilen:

```markdown
Start: https://hub.rpi-virtuell.net/

---

## Szene 1 · Material finden

### E05 · suchen

> bild: „Frieden“ wird ins Suchfeld getippt, die Liste filtert mit.
> aktion: tippe #mtFilter „Frieden“ @suche
> pause: 1.5

Ich suche nach Frieden. Die Liste filtert schon beim Tippen.
```

- `Start:` im Kopf ist die Adresse, mit der die Aufnahme beginnt.
- `> aktion:` ist ein Schritt im Browser. Mehrere Zeilen je Einheit sind möglich.
- `> pause:` verlängert die Pause nach der Einheit (Grundwert 1,2 Sekunden), wenn eine Seite Zeit
  zum Laden braucht.

### Aktionen

| Aktion | Wirkung |
|---|---|
| `titel „Titel“ „Unterzeile“` · `titel aus` | Titelkarte im Stil des Erklärvideos ein- und ausblenden |
| `zeige ZIEL` | Der eingeblendete Zeiger gleitet zum Ziel |
| `schwebe ZIEL` | wie `zeige`, die echte Maus folgt; für Hover-Effekte wie die Blüte |
| `klick ZIEL` | Zeiger gleitet hin, beim Ankerwort ein echter Klick mit Klick-Welle |
| `tippe ZIEL „Text“` | Klick ins Feld, dann wird der Text getippt |
| `scrolle ZIEL` | Seite scrollt sanft, bis das Ziel in der Mitte steht |
| `ring ZIEL` · `ring aus` | Orangefarbener Rahmen um das Ziel, der Rest wird leicht abgedunkelt |
| `einblenden zwischenablage` · `einblenden „Kopf“ „Text“` · `einblenden aus` | Infokasten unten, etwa mit dem kopierten Link |
| `warte ZIEL` | wartet, bis das Ziel sichtbar ist |

Die Kapitelzeile unten links setzt das Werkzeug selbst aus den Szenen-Überschriften.

**Ziele** sind [Playwright-Selektoren](https://playwright.dev/docs/other-locators):
`#mtFilter`, `role=button[name="Link kopieren"]`, `a.mt-karte:has-text("Lass ab vom Bösen") .mt-lic`.
Am stabilsten sind Rollen mit sichtbarem Namen, weil sie Layoutänderungen überstehen.
Für Elemente ohne Namen, etwa die Blätter der Blüte, gibt es `punkt X,Y` in CSS-Pixeln bei 1280×720.

**Anker** bestimmen den Zeitpunkt: `@Wort` (erstes gesprochenes Wort, das so beginnt oder es
enthält), `@Wort#2` (zweites Vorkommen), `@Wort+0.4` oder `@Wort-0.3` (verschoben),
`@1.5s` (Sekunden ab Beginn der Einheit), `@ende` (Ende des Gesprochenen). Bei `zeige`, `schwebe`,
`klick` und `tippe` fährt der Zeiger 0,7 Sekunden vorher los.

## Spielregeln für Tutorials

- **Nur, was echt funktioniert.** Nachbauten, Attrappen und Beispieldaten im Hub kommen nicht ins
  Bild. Was noch nicht fertig ist, wird angekündigt, nicht vorgeführt.
- **Echte, offen lizenzierte Beispiele.** Materialien mit CC-Lizenz aus den Communities wählen.
- **Keine Personenprofile ohne Einwilligung.** Profile und Namen von Menschen nur zeigen, wenn sie
  für diese Verwendung zugestimmt haben.
- **Ohne Anmeldung, solange es geht.** Für Tutorials mit Anmeldung braucht es einen eigenen
  Testschlüssel; dabei darf nichts veröffentlicht werden, was nicht veröffentlicht werden soll.

## Was man wissen sollte

- **Live-Daten laden unterschiedlich schnell.** `aufnahme.py --vorlauf 6` gibt der Startseite
  sechs Sekunden, bevor die Uhr läuft. Wo eine neue Ansicht lädt, hilft `> pause:` oder `warte`.
- **Bilder kommen nur, wenn sich etwas ändert.** Chrome liefert per Screencast jedes neu
  gezeichnete Bild mit Zeitstempel; ffmpeg füllt die Lücken zu gleichmäßigen 30 fps auf.
- **Ein Selektor findet nichts mehr?** Dann bricht die Aufnahme mit dem Namen der Einheit ab.
  Der Kontaktbogen zeigt, ob alle Schritte noch auf dem Richtigen landen.
- **Pausen:** Das übernommene `align.py` hat Pausen versehentlich verdoppelt (ein 16-Bit-Puffer
  wurde mit einzelnen Bytes aufgefüllt). In dieser Kopie ist das behoben.
