# Prüfpilot

Prototyp einer Web-App, die ehrenamtliche Kassenprüfer Schritt für Schritt durch die jährliche Kassenprüfung im Verein führt und am Ende einen Prüfbericht mit Entlastungsempfehlung erzeugt.

## Funktionen

1. **Vorbereiten** – Vereinsdaten, Satzungs-Check (Prüfungsumfang, Wertgrenze, Vorstandsvergütung, Vier-Augen-Prinzip, Anzahl der Prüfer), Warnung bei nur einem Prüfer mit Handlungsoptionen, Ablauf der Prüfung, Unabhängigkeits-Warnung, Rechte/Pflichten/Haftung, Status der Unterlagen, Anforderungstext an den Kassierer
2. **Importieren** – Kontoumsätze und Kassenbuch als CSV oder Excel (.xlsx, .xls, .ods; Spalten und Überschriftenzeile werden automatisch erkannt), Papier-Modus, Unterlagenpaket des Kassierers übernehmen, Zählprotokoll der Barkasse
3. **Abstimmen** – 11 automatische Abgleiche zwischen Vorjahr, Buchungen, Kassenbericht und gezählter Kasse, Plausibilität der Mitgliedsbeiträge
4. **Soll-Ist** – Einnahmen und Ausgaben je Position (automatische Zuordnung per Stichwort, manuell korrigierbar) gegen Haushaltsplan oder Vorjahr; Schwellen für Auffälligkeiten; auffällige Positionen per Klick in die Stichprobe oder als Feststellung
5. **Stichprobe** – risikoorientierte Auswahl (hohe/runde Ausgaben, Ausgaben über/knapp unter der Wertgrenze, Barabhebungen, Zahlungen und Vergütungen an Vorstand, ohne Verwendungszweck) plus Zufallsauswahl mit Startwert; Ausweitung nach Mängeln; Übersicht der Zahlungen je Vorstandsmitglied; **Auffälligkeits-Scan** (mögliche Doppelzahlungen, Lücken in der Belegnummerierung, Zahlungen an den Kassierer selbst, Ausgaben an Wochenenden/Feiertagen); **Pauschalen-Check** je Person gegen Übungsleiter- und Ehrenamtspauschale (bis 2025: 3.000/840 €, ab 2026: 3.300/960 €)
6. **Checkliste** – 24 Fragen mit Erklärungen in Alltagssprache (inkl. Mitgliedsbeiträge, Wirtschaftlichkeit, Forderungen/Verbindlichkeiten, Vermögen, Zahlungsfähigkeit, Kassenbericht)
7. **Feststellungen** – mit Gewicht, Empfehlung und Belegfoto; Nachverfolgung der Vorjahres-Feststellungen (aus der Vorjahresdatei laden, bei »Neue Prüfung« automatisch übernommen)
8. **Bericht** – Aufbau nach dem üblichen Muster eines Kassenprüfungsberichts, Empfehlung inkl. Teilentlastung, PDF mit Unterschriftsfeldern und Zählprotokoll (jsPDF), Sprechzettel für die Mitgliederversammlung

Fachliche Grundlage u. a.: [Vereinswelt – Kassenprüfer im Verein: Rechte, Pflichten und Haftung](https://www.vereinswelt.de/finanzen/kassenpruefung/kassenpruefer/) (Stand 20.02.2026); Pauschalen 2026: [IWW](https://www.iww.de/sb/stiftung-und-steuern/ehrenamt-uebungsleiter-und-ehrenamtspauschale-das-sind-die-regeln-seit-01012026-f171042).

## Kassierer-Ansicht

Über den Link `index.html#kassierer` (wird im Schritt „Vorbereiten“ angezeigt und in den Anforderungstext eingefügt) bereitet der Kassierer die Prüfung vor:

1. **Angaben** – Verein, Geschäftsjahr, Name
2. **Daten hochladen** – Kontoumsätze, Kassenbuch, Bestände, Vorjahr, Kassenbericht
3. **Selbstcheck** – dieselben Abgleiche wie bei den Prüfern, vor der Übergabe
4. **An Prüfer senden** – Papierunterlagen als bereit markieren, Hinweise, Paketdatei (`Unterlagenpaket-….json`) speichern und per E-Mail schicken

Die Prüfer öffnen das Paket über „Datei öffnen“ oder im Schritt „Importieren“. Die Daten verlassen den Rechner des Kassierers nur über die Datei, die er selbst verschickt.

## Datenschutz

Local-first: Alle Daten werden nur im Browser verarbeitet und im `localStorage` gehalten. Über „Prüfungsdatei speichern/öffnen“ (JSON) wird der Stand mit dem zweiten Prüfer geteilt.

## Starten

Eine einzelne Datei ohne Build-Schritt: `index.html` im Browser öffnen oder lokal ausliefern, z. B. mit `npx serve .`.

Speichern von PDF und Prüfungsdatei nutzt auf claude.ai die Download-Funktion von Artifacts, sonst einen normalen Browser-Download.

## Status

Prototyp. Es fehlen: Login und Bezahlung, ein echter Server-Upload (bewusst nicht, wegen local-first), Belege als Dateien im Paket, die übrigen Ausbaustufen aus dem Konzept.

## Weitere Prototypen

- [`berufsrecht-quiz/`](berufsrecht-quiz/) – Quiz zum Berufsrecht der Steuerberater (Prüfungsvorbereitung StB-Examen)
