# Prüfpilot

Prototyp einer Web-App, die ehrenamtliche Kassenprüfer Schritt für Schritt durch die jährliche Kassenprüfung im Verein führt und am Ende einen Prüfbericht mit Entlastungsempfehlung erzeugt.

## Funktionen

1. **Vorbereiten** – Vereinsdaten, Status der Unterlagen, Anforderungstext an den Kassierer
2. **Importieren** – Kontoumsätze und Kassenbuch als CSV (Spalten werden automatisch erkannt), Papier-Modus
3. **Abstimmen** – 11 automatische Abgleiche zwischen Vorjahr, Buchungen, Kassenbericht und gezählter Kasse
4. **Stichprobe** – risikoorientierte Auswahl (hohe/runde Ausgaben, Barabhebungen, Zahlungen an Vorstand, ohne Verwendungszweck) plus Zufallsauswahl mit Startwert
5. **Checkliste** – 14 Fragen mit Erklärungen in Alltagssprache
6. **Feststellungen** – mit Gewicht, Empfehlung und Belegfoto
7. **Bericht** – PDF mit Unterschriftsfeldern (jsPDF)

## Datenschutz

Local-first: Alle Daten werden nur im Browser verarbeitet und im `localStorage` gehalten. Über „Prüfungsdatei speichern/öffnen“ (JSON) wird der Stand mit dem zweiten Prüfer geteilt.

## Starten

Eine einzelne Datei ohne Build-Schritt: `index.html` im Browser öffnen oder lokal ausliefern, z. B. mit `npx serve .`.

Hinweis: Speichern von PDF und Prüfungsdatei nutzt im Prototyp die Download-Funktion von claude.ai-Artifacts (`window.claude.use("downloads")`). Außerhalb davon muss sie durch einen normalen Browser-Download ersetzt werden.

## Status

Prototyp. Es fehlen: Login und Bezahlung, Upload-Link für den Kassierer, Excel-Import, die späteren Ausbaustufen aus dem Konzept.
