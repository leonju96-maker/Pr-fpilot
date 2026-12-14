#!/usr/bin/env python3
"""Lädt Gesetze als XML von gesetze-im-internet.de und schreibt sie paragrafenweise
nach normen.json.

Aufruf:
    python3 tools/import_gesetze.py                 # lädt StBerG, AO, DVStB
    python3 tools/import_gesetze.py --nur-zitiert   # nur Paragrafen, die fragen.json zitiert
    python3 tools/import_gesetze.py --zip stberg.zip  # lokale ZIP-Dateien statt Download

Ausgabe (normen.json):
    {"stand": "2026-12-14", "normen": {"StBerG § 57": {"gesetz": "StBerG", "nr": "§ 57",
      "titel": "Allgemeine Berufspflichten", "text": ["(1) ...", "(2) ..."],
      "url": "https://www.gesetze-im-internet.de/stberg/__57.html", "stand": "..."}}}
"""
import argparse
import datetime
import io
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Kürzel auf gesetze-im-internet.de -> Abkürzung, wie sie in fragen.json steht
GESETZE = {"stberg": "StBerG", "ao_1977": "AO", "dvstb": "DVStB"}


def lade_zip(slug: str) -> bytes:
    url = f"https://www.gesetze-im-internet.de/{slug}/xml.zip"
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read()


def text_von(el) -> str:
    """Fließtext eines Elements; Zeilenumbrüche und Leerraum glätten."""
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


def absaetze(content) -> list[str]:
    """Ein Absatz pro <P>; Aufzählungen (<DL>) werden als eigene Zeilen angehängt."""
    out = []
    for p in content.findall("P"):
        teile = []
        if p.text and p.text.strip():
            teile.append(p.text.strip())
        for kind in p:
            if kind.tag == "DL":
                for dt, dd in zip(kind.findall("DT"), kind.findall("DD")):
                    teile.append(f"\n{text_von(dt)} {text_von(dd)}")
            else:
                teile.append(text_von(kind))
            if kind.tail and kind.tail.strip():
                teile.append(kind.tail.strip())
        absatz = re.sub(r"[ \t]+", " ", " ".join(teile)).replace(" \n", "\n").strip()
        if absatz:
            out.append(absatz)
    return out


def parse(xml_bytes: bytes, slug: str) -> dict:
    root = ET.fromstring(xml_bytes)
    kurz = GESETZE.get(slug, slug)
    stand = ""
    normen = {}
    for norm in root.iter("norm"):
        meta = norm.find("metadaten")
        if meta is None:
            continue
        if not stand:
            stand = " ".join(text_von(s) for s in meta.iter("standkommentar"))
        enbez = meta.findtext("enbez")
        if not enbez or not enbez.startswith("§"):
            continue  # Überschriften, Inhaltsübersicht, Anlagen
        content = norm.find("textdaten/text/Content")
        if content is None:
            continue
        nr = re.sub(r"\s+", " ", enbez).strip()
        anker = nr.replace("§", "").strip().replace(" ", "")
        normen[f"{kurz} {nr}"] = {
            "gesetz": kurz,
            "nr": nr,
            "titel": text_von(meta.find("titel")) if meta.find("titel") is not None else "",
            "text": absaetze(content),
            "url": f"https://www.gesetze-im-internet.de/{slug}/__{anker}.html",
        }
    for n in normen.values():
        n["stand"] = stand
    return normen


def xml_aus_zip(data: bytes) -> bytes:
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        name = next(n for n in z.namelist() if n.endswith(".xml"))
        return z.read(name)


def zitierte_normen() -> set[str]:
    fragen = json.loads((ROOT / "fragen.json").read_text(encoding="utf-8"))
    return {q["norm"] for q in fragen["fragen"]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--zip", nargs="*", help="lokale ZIP-Dateien (Dateiname = Kürzel, z. B. stberg.zip)")
    ap.add_argument("--nur-zitiert", action="store_true", help="nur von fragen.json zitierte Paragrafen behalten")
    ap.add_argument("--aus", default=str(ROOT / "normen.json"), help="Zieldatei")
    args = ap.parse_args()

    quellen = {Path(p).stem: Path(p).read_bytes() for p in args.zip} if args.zip else None
    alle = {}
    for slug in GESETZE:
        data = quellen.get(slug) if quellen else lade_zip(slug)
        if data is None:
            print(f"übersprungen: {slug}", file=sys.stderr)
            continue
        normen = parse(xml_aus_zip(data), slug)
        print(f"{GESETZE[slug]}: {len(normen)} Paragrafen", file=sys.stderr)
        alle.update(normen)

    if args.nur_zitiert:
        wunsch = zitierte_normen()
        fehlt = sorted(wunsch - alle.keys())
        if fehlt:
            print("Nicht gefunden: " + ", ".join(fehlt), file=sys.stderr)
        alle = {k: v for k, v in alle.items() if k in wunsch}

    out = {"stand": datetime.date.today().isoformat(), "normen": alle}
    Path(args.aus).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(alle)} Paragrafen -> {args.aus}", file=sys.stderr)


if __name__ == "__main__":
    main()
