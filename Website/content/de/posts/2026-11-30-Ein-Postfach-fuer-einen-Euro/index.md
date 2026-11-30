---
# commonMetadata
'@context': https://schema.org/
creativeWorkStatus: Draft
name: 'Ein Postfach für einen Euro – und 25 Behörden'
description: >-
  Ein europäischer Ein-Personen-Hoster baut ein datensparsames Mailpostfach für einen Euro im Monat. Die Technik läuft, Interessent:innen gibt es, verkaufen darf er es trotzdem nicht: Die EU-Richtlinie NIS2 würde ihn zum Telekommunikationsanbieter in 25 Staaten machen. Was der kleine Fall über digitale Souveränität verrät und was er für offene, interoperable Bildungsdatenräume wie edufeed bedeutet.
license: https://creativecommons.org/licenses/by/4.0/deed.de
id: https://oer.community/ein-postfach-fuer-einen-euro-und-25-behoerden
creator:
  - givenName: Jörg
    familyName: Lohrer
    id: https://orcid.org/0000-0002-9282-0406
    type: Person
    affiliation:
      name: Comenius-Institut
      id: https://ror.org/025e8aw85
      type: Organization
inLanguage:
  - de
image: https://oer.community/ein-postfach-fuer-einen-euro-und-25-behoerden/ein-postfach-fuer-einen-euro.jpg
learningResourceType:
  - https://w3id.org/kim/hcrt/text
  - https://w3id.org/kim/hcrt/web_page
educationalLevel:
  - https://w3id.org/kim/educationalLevel/level_A
datePublished: '2026-11-30'
keywords:
  - Digitalisierung
  - dezentral
  - interoperabel
  - Nostr
  - Open Source
  - Rechtsfragen
  - Community

# staticSiteGenerator
author:
  - Jörg Lohrer
title: 'Ein Postfach für einen Euro – und 25 Behörden'
cover:
  relative: true
  image: ein-postfach-fuer-einen-euro.jpg
  alt: 'Ein kleiner Briefkasten mit einer Ein-Euro-Münze im Schlitz, umringt von einem Kreis aus 25 Behördenstempeln'
  hiddenInSingle: true
summary: >-
  Ein europäischer Ein-Personen-Hoster baut ein datensparsames Mailpostfach für einen Euro im Monat. Die Technik läuft, Interessent:innen gibt es, verkaufen darf er es trotzdem nicht: Die EU-Richtlinie NIS2 würde ihn zum Telekommunikationsanbieter in 25 Staaten machen. Was der kleine Fall über digitale Souveränität verrät und was er für offene, interoperable Bildungsdatenräume wie edufeed bedeutet.
url: ein-postfach-fuer-einen-euro-und-25-behoerden
tags:
  - Digitalisierung
  - dezentral
  - interoperabel
  - Nostr
  - Open Source
  - Rechtsfragen
  - Community
# bilder  (Konvention: bildattribution.md · Schlüssel = Dateiname oder Hash-URL)
# Lizenz nach Footer von oer.community: CC BY FOERBICO, soweit nicht anders angegeben.
# TODO Titelbild: noch zu erzeugen (Bildprompt siehe PR/Chat); Werkzeug in title/modification nachtragen.
bilder:
  ein-postfach-fuer-einen-euro.jpg:
    alt: 'Ein kleiner Briefkasten mit einer Ein-Euro-Münze im Schlitz, umringt von einem Kreis aus 25 Behördenstempeln'
    title: Ein Postfach für einen Euro – und 25 Behörden (KI-generiert, Werkzeug noch eintragen)
    licence: CC0
    licenceUrl: https://creativecommons.org/publicdomain/zero/1.0/
    ai: generated
    keywords: ['briefkasten', 'euro', 'stempel', 'behörden', 'e-mail', 'regulierung', 'digitale souveränität', 'mailbox', 'regulation']
---

## Ein Euro, zehn Punkte, null Kund:innen

Es gibt Geschichten über digitale Souveränität, die mit Milliarden beginnen: mit Gaia-X, mit Cloud-Strategien, mit Ministerkonferenzen. Und es gibt die Geschichte von Jannis Fedoruk-Betschki. Sie beginnt mit einem Euro.

Jannis betreibt [Magic Pages](https://www.magicpages.co), einen kleinen europäischen Hoster für die Blog- und Newsletter-Software Ghost. Seine Kund:innen sind oft kleine Publisher, Lokaljournalist:innen und Leute, die über Pressefreiheit oder Datenschutz schreiben. Ghost kann Newsletter verschicken, aber keine Mails empfangen. Die Antwortmails landen also meist doch wieder bei Gmail oder Outlook.

Also baute Jannis die naheliegende Lösung: ein Postfach mit eigener Domain, gehostet in Europa, für einen Euro im Monat. Technisch ging das erstaunlich glatt. Ein Open-Source-Mailserver ([Stalwart](https://stalw.art)), ein Server bei Hetzner in Falkenstein, ein Test beim Mail-Tester: 10 von 10 Punkten. 23 Kund:innen hoben in einer Umfrage die Hand.

Verkauft hat er bis heute kein einziges Postfach. Warum, beschreibt er in seinem lesenswerten Beitrag [„Why I can't sell you a €1 email inbox“](https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/). Spoiler: Es liegt nicht an der Technik.

## Das erste Postfach macht dich zur Telekom

Der Haken heißt [NIS2](https://eur-lex.europa.eu/eli/dir/2022/2555/oj), die EU-Richtlinie für Cybersicherheit. Eigentlich gilt sie erst ab 50 Beschäftigten oder 10 Millionen Euro Umsatz. Eigentlich. Denn Artikel 2(2) kennt Ausnahmen, die unabhängig von der Größe greifen. Eine davon betrifft Anbieter öffentlich zugänglicher elektronischer Kommunikationsdienste. Und dazu zählt seit 2020 auch E-Mail.

Das heißt: Das erste verkaufte Postfach macht aus einem Ein-Personen-Hoster rechtlich einen Telekommunikationsanbieter. Und zwar nicht nur für das Mailangebot, sondern für das ganze Unternehmen.

Die Pflichten selbst schrecken Jannis kaum: Risikoanalyse, Backups, Zwei-Faktor-Anmeldung, Meldewege für Sicherheitsvorfälle. Vieles davon macht er ohnehin, den Rest schätzt er auf einen Arbeitstag. Das Problem steckt in Artikel 26. Ein gewöhnlicher Hoster untersteht nur dem Land, in dem er sitzt. Ein Telekommunikationsanbieter untersteht jedem Land, in dem er Kund:innen hat.

Jannis hat Kund:innen in 25 EU-Staaten. Das macht 25 Registrierungen, 25 Behörden und im Zweifel 25 leicht verschiedene Auslegungen. Wer will, kann das als europäische Vielfalt feiern. Bei einem Euro Umsatz pro Postfach und Monat ist es vor allem eine Rechnung, die nicht aufgeht.

## Souveränität entscheidet sich im Kleingedruckten

Das Pikante an der Geschichte: Niemand wollte das so. Jannis fand keine Spur von Lobbyarbeit. Die Kommission hatte 2020 sogar vorgeschlagen, grenzüberschreitende Anbieter nur im Land ihres Hauptsitzes zu beaufsichtigen. Der Rat drehte das 2021 um, und die Sonderregel für Telekommunikation blieb einfach stehen. Auch der Vereinfachungsvorschlag vom Januar 2026 ändert daran nichts.

Das Ergebnis ist eine Regel, die Große kaum spüren und Kleine aus dem Markt hält. Google und Microsoft haben Rechtsabteilungen, die 25 Registrierungen vor dem Frühstück erledigen. Ein Ein-Personen-Hoster in Europa hat einen Arbeitstag.

Genau hier wird digitale Souveränität konkret. Sie scheitert selten an der Technik: Offene Software gibt es, europäische Rechenzentren auch. Sie scheitert an den Kosten, die entstehen, bevor die erste Nutzerin den ersten Euro bezahlt hat. Jede Regel, die für Kleine teurer ist als für Große, wirkt wie ein Zuschuss für die Platzhirsche. Egal, wie gut sie gemeint ist.

Und die Platzhirsche sind nicht neutral. Jannis erinnert an den Fall des Chefanklägers des Internationalen Strafgerichtshofs, dem Microsoft nach US-Sanktionen das Mailkonto gesperrt haben soll. Souveränität heißt auch: Mein Postfach hängt nicht an der Außenpolitik eines anderen Landes.

## E-Mail ist der älteste Datenraum Europas

Man vergisst es leicht: E-Mail ist das erfolgreichste föderierte System, das wir haben. Ein offenes Protokoll, unzählige Server, und jede:r kann jedem schreiben. Kein Konzern hat das erfunden, keiner besitzt es. Technisch ist E-Mail genau das, wovon Strategiepapiere zu Datenräumen träumen: interoperabel, dezentral, anbieterunabhängig.

Und trotzdem landen fast alle bei drei, vier großen Anbietern. Jannis' Fall zeigt einen Grund dafür. Ein offenes Protokoll garantiert nur, dass viele mitmachen *können*. Ob sie es auch *tun*, entscheidet sich daran, was der Betrieb eines Knotens kostet. Technisch, organisatorisch und rechtlich.

Das ist die Lektion für alle, die gerade an offenen Bildungsdatenräumen bauen. Wir im Projekt [FOERBICO](https://oer.community) arbeiten mit [edufeed](https://edufeed.org) an genau so einer Infrastruktur: Bildungsmaterialien und Termine werden über das offene Protokoll [Nostr](https://nostr.com) verteilt, beschrieben mit dem gemeinsamen Metadatenprofil AMB. Die Idee ist die gleiche wie bei E-Mail. Viele kleine Akteure betreiben Relays, veröffentlichen Materialien und lesen sie gegenseitig aus. Eine Landeskirche, ein Institut, eine Fortbildungsreihe, eine Community.

Das funktioniert nur, wenn der Betrieb eines Relays so banal bleibt wie das Aufsetzen eines Blogs. Sobald ein Knoten eine Rechtsabteilung braucht, betreiben ihn nur noch die, die eine haben. Dann haben wir am Ende einen offenen Standard und drei große Plattformen, also das, was wir bei E-Mail schon haben.

Nostr hat dabei einen Vorteil, den E-Mail nicht hat: Die Identität hängt am Schlüssel der Nutzer:in, nicht am Anbieter. Fällt ein Relay weg, ziehen die Inhalte einfach um. Das macht das Netz robuster gegen einzelne Ausfälle, ob technisch, wirtschaftlich oder regulatorisch. Es macht die Frage aber nicht überflüssig, unter welche Regeln ein Relay eigentlich fällt. Ist es Hosting? Ist es ein Kommunikationsdienst, sobald jemand Direktnachrichten darüber schickt? Ehrlich gesagt: Das hat bisher kaum jemand geprüft.

## Vier Lehren aus einem Euro

Was folgt aus dem kleinen Fall für offene Bildungsdatenräume? Vier Punkte, die wir mitnehmen:

1. **Interoperabilität ist notwendig, aber nicht hinreichend.** Ein offener Standard öffnet die Tür. Ob jemand hindurchgeht, hängt an den Einstiegskosten. Datenräume sollten deshalb nicht nur an Schnittstellen gemessen werden, sondern auch daran, wie leicht ein neuer Knoten dazukommt.
2. **Rechtliche Einordnung gehört zur Architektur.** Bei E-Mail hat eine Detailregel entschieden, wer mitspielen kann. Für Bildungsinfrastrukturen sollten wir früh klären, als was ein Relay oder ein Metadaten-Knoten rechtlich gilt. Lieber jetzt eine Frage an die Jurist:innen als später 25 Formulare.
3. **Öffentliche Träger sind die natürlichen Knotenbetreiber.** Was für einen Ein-Personen-Hoster zu teuer ist, können Landesinstitute, Kirchen, Hochschulen und Bibliotheken gemeinsam tragen. Sie haben Rechtsabteilungen, Rechenzentren und einen Bildungsauftrag. Souveränität entsteht, wenn sie diese Infrastruktur auch tatsächlich betreiben.
4. **Regulierung braucht einen Kleine-Leute-Test.** Wer Regeln für digitale Dienste macht, sollte fragen: Kann ein Verein, eine Schule oder ein Ein-Personen-Betrieb das auch? Wenn nicht, fördert die Regel ungewollt die großen Plattformen. Eine naheliegende Lösung hat der Branchenverband DIGITALEUROPE schon 2021 gefordert: Aufsicht im Land des Hauptsitzes, auch für grenzüberschreitende Kommunikationsdienste.

## Souverän wird man gemeinsam

Jannis' Server läuft übrigens weiter. Er hat seine Industrie- und Handelskammer um eine Einschätzung gebeten und will den Beitrag aktualisieren, sobald er mehr weiß. Bis dahin gibt es ein fertiges, europäisches, datensparsames Mailangebot, das niemand nutzen darf.

Für uns in der OER-Community steckt darin eine ermutigende und eine unbequeme Botschaft. Die ermutigende: Die Technik für souveräne Infrastruktur ist da, offen und bezahlbar. Ein Mensch mit einem Server in Falkenstein kann sie aufbauen. Die unbequeme: Allein schafft es niemand. Ein Datenraum lebt davon, dass viele Knoten betrieben werden, und das gelingt nur, wenn wir uns die Hürden teilen. Rechtliche Fragen, Betrieb, Moderation, Dokumentation.

Genau dafür ist eine Community da. Wer heute ein Relay betreibt, Materialien mit AMB-Metadaten beschreibt oder einfach von seinen Erfahrungen berichtet, macht den nächsten Knoten ein bisschen billiger. Und vielleicht reicht das irgendwann für ein Postfach für einen Euro.
