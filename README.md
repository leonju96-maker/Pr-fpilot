# Prüfpilot

Prototyp einer Web-App, die ehrenamtliche Kassenprüfer Schritt für Schritt durch die jährliche Kassenprüfung im Verein führt und am Ende einen Prüfbericht mit Entlastungsempfehlung erzeugt.

## Funktionen

1. **Vorbereiten** – Vereinsdaten, Status der Unterlagen, Anforderungstext an den Kassierer
2. **Importieren** – Kontoumsätze und Kassenbuch als CSV oder Excel (.xlsx, .xls, .ods; Spalten und Überschriftenzeile werden automatisch erkannt), Papier-Modus, Unterlagenpaket des Kassierers übernehmen
3. **Abstimmen** – 11 automatische Abgleiche zwischen Vorjahr, Buchungen, Kassenbericht und gezählter Kasse
4. **Stichprobe** – risikoorientierte Auswahl (hohe/runde Ausgaben, Barabhebungen, Zahlungen an Vorstand, ohne Verwendungszweck) plus Zufallsauswahl mit Startwert
5. **Checkliste** – 14 Fragen mit Erklärungen in Alltagssprache
6. **Feststellungen** – mit Gewicht, Empfehlung und Belegfoto
7. **Bericht** – PDF mit Unterschriftsfeldern (jsPDF)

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
