#!/usr/bin/env python3
"""Lässt Claude aus dem importierten Gesetzestext neue Quizfragen entwerfen.

Die KI bekommt ausschließlich den Wortlaut der gewählten Paragrafen aus normen.json
und muss jede Antwort mit einem wörtlichen Beleg aus diesem Text stützen. Das Skript
prüft den Beleg und schreibt die Entwürfe nach fragen-entwuerfe.json. Ein Fachautor
prüft sie und übernimmt sie von Hand in fragen.json (Feld "geprueft").

Voraussetzungen:
    pip install anthropic pydantic
    ant auth login            # oder ANTHROPIC_API_KEY setzen
    python3 tools/import_gesetze.py   # normen.json mit allen Paragrafen

Aufruf:
    python3 tools/fragen_generieren.py "StBerG § 57" "StBerG § 57a" --anzahl 3
"""
import argparse
import json
import re
import sys
from pathlib import Path
from typing import Literal

import anthropic
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent.parent
MODEL = "claude-opus-5-5"

THEMEN = Literal[
    "Befugnis zur Hilfeleistung", "Zugang und Prüfung", "Bestellung und Erlöschen",
    "Berufspflichten", "Verschwiegenheit", "Werbung", "Vereinbare Tätigkeiten",
    "Haftung und Versicherung", "Handakten und Mandat", "Kammer und Berufsgerichtsbarkeit",
]


class Frage(BaseModel):
    thema: THEMEN
    frage: str = Field(description="Prüfungsnahe Frage, gern als kurzer Fall aus der Kanzleipraxis")
    optionen: list[str] = Field(description="Genau vier Antwortmöglichkeiten, eine davon richtig")
    richtig: int = Field(description="Index der richtigen Option, 0 bis 3")
    erklaerung: str = Field(description="2-4 Sätze: warum richtig, warum die anderen falsch")
    norm: str = Field(description="Paragraf, auf den sich die Antwort stützt, z. B. 'StBerG § 57'")
    beleg: str = Field(description="Wörtliches Zitat aus dem mitgegebenen Normtext, das die Antwort trägt")


class Entwuerfe(BaseModel):
    fragen: list[Frage]


SYSTEM = """Du erstellst Prüfungsfragen zum Berufsrecht der Steuerberater für die Vorbereitung
auf das Steuerberaterexamen. Regeln:
- Stütze jede Frage und jede Antwort ausschließlich auf den mitgegebenen Normtext.
  Kein Wissen von außerhalb, keine Kommentarmeinungen, keine Zahlen, die nicht im Text stehen.
- Das Feld "beleg" ist ein wörtliches, zusammenhängendes Zitat aus dem Normtext.
- Falsche Optionen sind plausibel (typische Prüfungsfehler), aber eindeutig falsch nach dem Text.
- Schreibe klares, sachliches Deutsch auf Examensniveau."""


def norm_block(n: dict) -> str:
    return f'<norm id="{n["gesetz"]} {n["nr"]}" titel="{n["titel"]}">\n' + "\n".join(n["text"]) + "\n</norm>"


def glatt(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("normen", nargs="+", help='z. B. "StBerG § 57"')
    ap.add_argument("--anzahl", type=int, default=3, help="Fragen je Paragraf")
    args = ap.parse_args()

    bestand = json.loads((ROOT / "normen.json").read_text(encoding="utf-8"))["normen"]
    fehlt = [k for k in args.normen if k not in bestand]
    if fehlt:
        sys.exit("Nicht in normen.json: " + ", ".join(fehlt) + " (erst import_gesetze.py ohne --nur-zitiert ausführen)")
    gewaehlt = [bestand[k] for k in args.normen]

    client = anthropic.Anthropic()
    response = client.beta.messages.parse(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_config={"effort": "high"},
        system=SYSTEM,
        messages=[{
            "role": "user",
            "content": "\n\n".join(norm_block(n) for n in gewaehlt)
            + f"\n\nErstelle {args.anzahl} Fragen je Paragraf.",
        }],
        output_format=Entwuerfe,
    )
    if response.stop_reason == "refusal":
        sys.exit("Die Anfrage wurde abgelehnt; nichts geschrieben.")
    if response.stop_reason == "max_tokens":
        sys.exit("Antwort abgeschnitten (max_tokens); bitte weniger Paragrafen auf einmal.")

    texte = {f'{n["gesetz"]} {n["nr"]}': glatt(" ".join(n["text"])) for n in gewaehlt}
    ok, verworfen = [], []
    for f in response.parsed_output.fragen:
        gruende = []
        if len(f.optionen) != 4 or not 0 <= f.richtig < len(f.optionen):
            gruende.append("nicht genau vier Optionen oder falscher Index")
        if f.norm not in texte:
            gruende.append(f"zitiert {f.norm}, nicht mitgegeben")
        elif glatt(f.beleg) not in texte[f.norm]:
            gruende.append("Beleg steht nicht wörtlich im Normtext")
        (verworfen if gruende else ok).append((f, gruende))

    ziel = ROOT / "fragen-entwuerfe.json"
    alt = json.loads(ziel.read_text(encoding="utf-8"))["fragen"] if ziel.exists() else []
    neu = [{**f.model_dump(), "geprueft": False} for f, _ in ok]
    ziel.write_text(json.dumps({"fragen": alt + neu}, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"{len(neu)} Entwürfe -> {ziel.name}")
    for f, gruende in verworfen:
        print(f"verworfen: {f.frage[:70]}… ({'; '.join(gruende)})")


if __name__ == "__main__":
    main()
