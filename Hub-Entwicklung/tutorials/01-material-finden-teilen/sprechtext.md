# Tutorial 1: Material finden und teilen

Bildschirm-Tutorial zum ReliHub, aufgenommen auf https://hub.rpi-virtuell.net (Stand 30.11.2026).
Zeigt nur, was ohne Anmeldung echt funktioniert: Material finden, öffnen und den Link weitergeben.
Das Teilen in Communities ist im Hub noch nicht fertig und wird darum nur angekündigt.

Start: https://hub.rpi-virtuell.net/
Beispielmaterial: „Lass ab vom Bösen, tue Gutes, suche Frieden …“ (ALPIKA Grundschule, CC BY 4.0)

Format: wie beim Erklärvideo, dazu Handlungsregie. Jede Zeile `> aktion:` ist ein Schritt im Browser,
verankert an einem gesprochenen Wort (`@Wort`, `@Wort+0.4`, `@1.5s` ab Beginn der Einheit, `@ende`).
`> pause: 2` verlängert die Pause nach der Einheit, wenn die Seite Zeit zum Laden braucht.
Die Schritte sind in [../README.md](../README.md) beschrieben.

---

## Szene 1 · Material finden

### E01 · start

> bild: Titelkarte, dann die Startseite.
> aktion: titel „Material finden und teilen“ „ReliHub · Tutorial 1“ @0s
> aktion: titel aus @zeige

In diesem kurzen Tutorial zeige ich dir, wie du im ReliHub Material findest und mit anderen teilst.

### E02 · bluete

> bild: Der Zeiger fährt über das Blatt „Material“, rechts erscheint, was neu ist.
> aktion: schwebe punkt 640,330 @Fährst

Die Blüte auf der Startseite zeigt, was es im ReliHub gibt. Fährst du über ein Blatt, siehst du, was dazu neu ist.

### E03 · material

> bild: Klick auf „Material“, die Materialseite öffnet sich.
> aktion: klick punkt 640,330 @klicke
> pause: 1.5

Ich klicke auf Material. Dafür brauchst du keine Anmeldung.

### E04 · feed

> bild: Der Hinweis „Materialfeed“ wird umrahmt.
> aktion: ring p.mt-feed @zusammen
> aktion: ring aus @ende

Hier läuft zusammen, was in Instituten und Communities als Material geteilt wird, das Neueste zuerst.

### E05 · suchen

> bild: „Frieden“ wird ins Suchfeld getippt, die Liste filtert mit.
> aktion: tippe #mtFilter „Frieden“ @suche

Ich suche nach Frieden. Die Liste filtert schon beim Tippen.

### E06 · lizenz

> bild: Das Lizenzzeichen einer Karte wird umrahmt.
> aktion: scrolle a.mt-karte:has-text("Lass ab vom Bösen") @Karte
> aktion: ring a.mt-karte:has-text("Lass ab vom Bösen") .mt-lic @Lizenz
> aktion: ring aus @ende

Auf jeder Karte steht die Lizenz. Sie sagt dir, was du mit dem Material tun darfst.

### E07 · oeffnen

> bild: Klick auf die Karte, die Detailseite öffnet sich.
> aktion: klick a.mt-karte:has-text("Lass ab vom Bösen") .mt-bild @öffne
> pause: 1.2

Ich öffne eine Unterrichtseinheit zur Friedensbildung für die Grundschule.

## Szene 2 · Material teilen

### E08 · detail

> bild: Beschreibung, Fach und Art; „Zur Ressource“ und die Lizenz werden gezeigt.
> aktion: scrolle role=link[name="Zur Ressource ›"] @Beschreibung
> aktion: zeige role=link[name="Zur Ressource ›"] @Ressource
> aktion: ring role=link[name="CC BY 4.0"] @offen
> aktion: ring aus @ende

Hier siehst du Beschreibung, Fach und Art. Über „Zur Ressource“ kommst du zum Material selbst. Es ist offen lizenziert, du darfst es also anpassen und weitergeben.

### E09 · link

> bild: Klick auf „Link kopieren“, die Bestätigung erscheint.
> aktion: klick role=button[name="Link kopieren"] @kopiere

Zum Teilen kopiere ich den Link.

### E10 · weitergeben

> bild: Der kopierte Link wird eingeblendet.
> aktion: einblenden zwischenablage @schicken
> aktion: einblenden aus @ende

Den kannst du deinem Kollegium schicken oder in einen Chat stellen. Wer ihn öffnet, landet genau hier.

### E11 · empfehlen

> bild: Klick auf „Empfehlen“, der Hinweis erscheint; „Gefällt mir“ wird umrahmt.
> aktion: klick role=button[name="Empfehlen"] @Empfehlen
> aktion: ring role=button[name="Gefällt mir"] @Gefällt
> aktion: ring aus @ende

Mit „Empfehlen“ wirst du Material bald auch direkt in deine Communities teilen können. „Gefällt mir“ geht nach der Anmeldung.

### E12 · ende

> bild: Abschlusskarte mit der Adresse.
> aktion: titel „hub.rpi-virtuell.net“ „Material finden und teilen“ @So

So findest du Material im ReliHub und gibst es weiter. Probier es gleich aus.

---
