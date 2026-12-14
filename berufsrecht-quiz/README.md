# Berufsrecht-Quiz

Erster Prototyp aus dem Konzept „KI-Prüfungstrainer für StB- und WP-Examen“: ein Quiz zum Berufsrecht der Steuerberater, bei dem jede Antwort auf eine Vorschrift verweist.

## Was der Prototyp kann

- **Quiz:** Multiple-Choice-Fragen und Kurzfälle, Antworten in zufälliger Reihenfolge, Tasten 1–4 und Enter
- **Erklärung mit Quelle:** Nach jeder Antwort die Begründung und die Fundstelle; ein Klick zeigt den Wortlaut der Norm aus `normen.json` und markiert die tragende Stelle (`beleg`)
- **Lernstand:** je Thema „sicher“ und „begonnen“, Wiederholung nach Karteikasten-Prinzip (Abstände 0, 1, 3, 7, 14, 30 Tage), Runde „Fällig zur Wiederholung“, falsche Fragen gezielt wiederholen
- **Speicherung:** Der Lernstand bleibt nur im Browser (`localStorage`)

## Dateien

| Datei | Inhalt |
| --- | --- |
| `index.html` | die App, eine Datei ohne Build-Schritt |
| `fragen.json` | Fragenbestand (23 Fragen, 9 Themen) |
| `normen.json` | Gesetzestexte je Paragraf, erzeugt von `tools/import_gesetze.py` (noch nicht enthalten) |
| `tools/import_gesetze.py` | lädt StBerG, AO und DVStB als XML von gesetze-im-internet.de und zerlegt sie in Paragrafen |
| `tools/fragen_generieren.py` | lässt Claude neue Fragen aus dem importierten Wortlaut entwerfen; Entwürfe ohne wörtlichen Beleg werden verworfen |

## Starten

```bash
cd berufsrecht-quiz
npx serve .        # oder: python3 -m http.server
```

Die App lädt `fragen.json` per `fetch`, deshalb funktioniert ein Doppelklick auf `index.html` (file://) nicht.

## Gesetzestexte importieren

```bash
python3 tools/import_gesetze.py --nur-zitiert   # nur die Paragrafen, die fragen.json zitiert
python3 tools/import_gesetze.py                 # alle Paragrafen (für den Fragen-Generator)
```

## Neue Fragen mit KI entwerfen

```bash
pip install anthropic pydantic
ant auth login                 # oder ANTHROPIC_API_KEY setzen
python3 tools/fragen_generieren.py "StBerG § 57" "StBerG § 57a" --anzahl 3
```

Claude bekommt nur den Wortlaut der gewählten Paragrafen und muss jede Antwort mit einem wörtlichen Zitat belegen. Das Skript prüft das Zitat gegen den Normtext und schreibt die Entwürfe nach `fragen-entwuerfe.json`. Ein Fachautor prüft sie und übernimmt sie in `fragen.json`.

## Status und offene Punkte

- **Fachliche Prüfung offen:** Die 23 Fragen sind ohne Zugriff auf den aktuellen Gesetzestext geschrieben, weil gesetze-im-internet.de beim Erstellen nicht erreichbar war. Sie stehen deshalb auf `"geprueft": false` und tragen in der App den Hinweis „Entwurf, ungeprüft“. Vor dem Einsatz: Normen importieren, jede Frage gegen den Wortlaut prüfen, das Feld `beleg` mit dem wörtlichen Zitat füllen und `geprueft` auf `true` setzen.
- Bewusst ausgelassen, bis der Wortlaut vorliegt: Fragen mit Zahlen (Aufbewahrungsfrist der Handakten, Mindestversicherungssumme, Haftungsbegrenzung, Höhe der Geldbuße, Voraussetzungen nach § 6 Nr. 4 StBerG im Detail).
- Noch nicht enthalten: BOStB, WPO und Berufssatzung WP/vBP, Freitext-Antworten mit KI-Bewertung, Login.
- Lernhilfe, keine Rechtsberatung.
