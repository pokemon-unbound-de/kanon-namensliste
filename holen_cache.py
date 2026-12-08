#!/usr/bin/env python3
"""Lädt die Quellseiten für parse_kanon.py neu in den lokalen Ordner cache/.

Die Seiten selbst liegen nicht im Repository: Sie gehören PokéWiki
(CC BY-SA 3.0 DE) und Bulbapedia (CC BY-NC-SA 2.5). Dieses Skript holt sie
bei Bedarf und schreibt cache/QUELLEN.json mit Quell-URL und Abrufdatum.
cache/ ist in .gitignore eingetragen.

Aufruf:  python3 holen_cache.py            (fehlende Dateien holen)
         python3 holen_cache.py --neu      (alle Dateien neu holen)
Danach:  python3 parse_kanon.py

Ohne Zusatzpakete, Python 3.9+. Zwischen zwei Abrufen liegen 2 Sekunden.
Liefert eine Seite einen Fehler (z. B. HTTP 403), die Seite im Browser
öffnen, als HTML speichern und unter dem genannten Dateinamen in cache/
ablegen.
"""
import json
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / "cache"
AGENT = "kanon-namensliste/1.0 (+https://github.com/pokemon-unbound-de/kanon-namensliste)"

PW_API = "https://www.pokewiki.de/api.php?action=parse&format=json&prop=wikitext&redirects=1&page="
BP_WIKI = "https://bulbapedia.bulbagarden.net/wiki/"

# Dateiname -> (Quelle, Seitentitel)
SEITEN = {
    "pokedex.json": ("pokewiki", "Pokémon-Liste"),
    "page_Attacken-Liste.json": ("pokewiki", "Attacken-Liste"),
    "page_Fähigkeiten-Liste.json": ("pokewiki", "Fähigkeiten-Liste"),
    "bp_moves.html": ("bulbapedia", "List_of_moves_in_other_languages"),
    "bp_items.html": ("bulbapedia", "List_of_items_in_other_languages"),
}

LIZENZ = {
    "pokewiki": ("CC BY-SA 3.0 DE", "https://www.pokewiki.de/Pok%C3%A9Wiki:Urheberrecht"),
    "bulbapedia": ("CC BY-NC-SA 2.5", "https://bulbapedia.bulbagarden.net/wiki/Bulbapedia:Copyrights"),
}


def abruf_url(quelle: str, titel: str) -> str:
    if quelle == "pokewiki":
        return PW_API + quote(titel)
    return BP_WIKI + quote(titel)


def artikel_url(quelle: str, titel: str) -> str:
    if quelle == "pokewiki":
        return "https://www.pokewiki.de/" + quote(titel)
    return BP_WIKI + quote(titel)


def holen(url: str) -> bytes:
    anfrage = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(anfrage, timeout=60) as antwort:
        return antwort.read()


def pruefen(name: str, daten: bytes) -> None:
    """Grobe Formprüfung, damit keine Fehlerseite als Snapshot landet."""
    if name.endswith(".json"):
        inhalt = json.loads(daten.decode("utf-8"))
        if "parse" not in inhalt or "*" not in inhalt["parse"].get("wikitext", {}):
            raise ValueError("Antwort enthält kein parse.wikitext")
    elif b"<table" not in daten:
        raise ValueError("Antwort enthält keine Tabelle")


def main() -> int:
    neu = "--neu" in sys.argv[1:]
    CACHE.mkdir(exist_ok=True)
    protokoll_pfad = CACHE / "QUELLEN.json"
    protokoll = {}
    if protokoll_pfad.exists():
        protokoll = json.loads(protokoll_pfad.read_text(encoding="utf-8"))
    fehler = 0
    erster = True
    for name, (quelle, titel) in SEITEN.items():
        ziel = CACHE / name
        if ziel.exists() and not neu:
            print(f"vorhanden  {name}")
            continue
        if not erster:
            time.sleep(2)
        erster = False
        url = abruf_url(quelle, titel)
        try:
            daten = holen(url)
            pruefen(name, daten)
        except (urllib.error.URLError, ValueError, json.JSONDecodeError) as fehler_text:
            print(f"FEHLER     {name}: {fehler_text}  ({artikel_url(quelle, titel)})")
            fehler += 1
            continue
        ziel.write_bytes(daten)
        lizenz, lizenz_url = LIZENZ[quelle]
        protokoll[name] = {
            "quelle": quelle,
            "artikel": artikel_url(quelle, titel),
            "abruf_url": url,
            "abgerufen": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "lizenz": lizenz,
            "lizenz_url": lizenz_url,
        }
        print(f"geholt     {name}  {len(daten)} Byte")
    protokoll_pfad.write_text(json.dumps(protokoll, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if fehler:
        print(f"{fehler} Seite(n) fehlen, siehe oben.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
