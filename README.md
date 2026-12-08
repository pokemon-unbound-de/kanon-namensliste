# Kanon-Namensliste (offizielle DE/EN-Namen, Gen 1–9)

> **English:** Official German and English names of Pokémon, moves, abilities and items (generations 1–9) in one CSV with a source URL per row. Names are not game text, so the list is public.
>
> Pokémon names and terms are trademarks of their respective owners; this list only maps them for translators.

Offizielle deutsche und englische Namen für **Pokémon, Attacken,
Fähigkeiten und Items** der Hauptspiel-Generationen 1–9 inkl. aktueller
Zusätze (Stand 2026-10-27). Auftrag: [pokemon-unbound-de#39](https://github.com/pokemon-unbound-de/pokemon-unbound-de/issues/39).

Die Liste enthält Namen und Quellenverweise, keine Dialogtexte.
Die Quellen- und Lizenzhinweise für die Daten stehen unten.

## Format

`kanon_namen.csv`, getrennt durch `;`, sortiert nach `typ`, dann `de`:

| Spalte | Bedeutung |
|---|---|
| `typ` | Zeilentyp: `pokémon` \| `attacke` \| `fähigkeit` \| `item` (kein Pokémon-Typ) |
| `en` | offizieller englischer Name |
| `de` | offizieller deutscher Name |
| `quelle` | Artikel-URL der Quelle für diese Zeile |

## Umfang (3.273 Zeilen)

Zwei gezielt belegte Generationswechsel stehen in `generation_names.json`:
Choice Specs heißt ab Generation VIII **Wahlbrille** (zuvor Wahlglas), Glare
**Schlangenblick** (zuvor Giftblick). Die Hauptliste liefert die aktuellen
Namen; `kanon_aliases.csv` erhält die zwei alten Fassungen mit ihrem
Generationsbereich und gepinnter Quellenrevision. Der Parser wendet diese
Ergänzungen bei jedem Neulauf auf die exakte Kombination aus `typ` und `en`
an. Andere Namensänderungen sind damit nicht erschöpfend untersucht.
Alte Namen sind historische Aliasse, keine automatische Freigabe für einen
aktuellen ROM-Slot. Bytegrenze und Projektentscheidung bleiben separat.

Prüfung: `python3 -m unittest test_generation_names -v` (fünf Gegenproben).

| typ | Anzahl | Quelle |
|---|---|---|
| `pokémon` | 1.025 | PokéWiki „Pokémon-Liste" (Nationaler Pokédex bis #1025; „Braubel" ohne Nummer ausgelassen) |
| `attacke` | 930 | Bulbapedia „List of moves in other languages" (862 Main-Attacken, Indizes 1–920) + 35 Z-Moves + 33 G-Max-Moves; DE der Main-Liste cross-checked gegen PokéWiki „Attacken-Liste" (Quelle dort dann PokéWiki-Artikel) |
| `fähigkeit` | 313 | PokéWiki „Fähigkeiten-Liste" (self-contained, DE + EN; Nummerierung mit Lücken, bis Index 319) |
| `item` | 1.005 | Bulbapedia „List of items in other languages" (alle Hauptspiel-Items, inkl. neuerer Generationen) |

**Nicht enthalten:** Spin-off-Attacken (Mystery-Dungeon-/Shadow-Moves) —
die Basis sind die Hauptspiele. Z-Moves und G-Max-Moves sind enthalten,
da sie in Hauptspielen vorkommen.

## Quellen (Snapshot 2026-10-27)

- [PokéWiki: Pokémon-Liste](https://www.pokewiki.de/Pok%C3%A9mon-Liste) (wikitext via API)
- [PokéWiki: Attacken-Liste](https://www.pokewiki.de/Attacken-Liste) (wikitext via API)
- [PokéWiki: Fähigkeiten-Liste](https://www.pokewiki.de/F%C3%A4higkeiten-Liste) (wikitext via API)
- [Bulbapedia: List of moves in other languages](https://bulbapedia.bulbagarden.net/wiki/List_of_moves_in_other_languages) (HTML)
- [Bulbapedia: List of items in other languages](https://bulbapedia.bulbagarden.net/wiki/List_of_items_in_other_languages) (HTML)

Die Seiten selbst liegen nicht im Repository. `holen_cache.py` lädt sie bei
Bedarf in einen lokalen Ordner `cache/` (`*.json` = PokéWiki-wikitext,
`bp_*.html` = Bulbapedia-HTML), siehe „Reproduktion“.

## Bekannte Besonderheiten

- **3 DE-Namen mit zwei EN-Items** (offiziell identisch benannt, beide
  Zeilen behalten): `angel` (Fishing Rod, Old Rod), `fundsache`
  (Dropped Item, Lost Item), `steintafel` (Small Tablet, Stone Plate).
- **2 DE-Abweichungen Bulbapedia vs. PokéWiki** (Attacken 738/745):
  „Sprießomben" vs. „Sprießbomben", „Präzisionsschuss" vs.
  „Präisionsschuss" (Tippfehler). Geliefert wird der PokéWiki-Name
  (deutsche Enzyklopädie, maßgeblich für DE).
- 4 Items stehen auf der Bulbapedia-Seite doppelt (z. B. Card Key in
  zwei Sektionen) → dedupliziert. 1 Platzhalter-Zeile (`???`/`—`)
  ausgelassen.
- Renaming-Marker (`*` für alte Namen) werden gestrichen; es gilt der
  aktuelle offizielle Name.
- **Offizielle Namens-Kollisionen Attacke/Fähigkeit** (gleicher
  DE-Name für zwei offizielle Namen, `typ` unterscheidet):
  `Kraftkoloss` (Superpower / Huge Power), `Sandsturm` (Sandstorm /
  Sand Stream), `Schnüffler` (Odor Sleuth / Frisk). Die
  PokéWiki-Artikel der Fähigkeiten tragen den Titel-Suffix
  „(Fähigkeit)" (Disambiguierung) — dieser wurde aus der `de`-Spalte
  gestrichen, die `quelle`-URL verlinkt weiterhin den Artikel.
  Insgesamt betraf die Suffixkorrektur vier Fähigkeiten: Familienbande,
  Kraftkoloss, Sandsturm und Schnüffler. Die Artikel-URLs behalten den Zusatz.

## Lizenz

**Daten** (`kanon_namen.csv`, `kanon_aliases.csv` und die JSON-Dateien mit
Namensregeln): Jede Zeile behält die Lizenz ihrer Quelle, die in der Spalte
`quelle` verlinkt ist. Es gibt keine gemeinsame Lizenz für die Daten.

| Quelle | Lizenz der verwendeten Quellenbestände | Hinweis |
|---|---|---|
| PokéWiki | CC BY-SA 3.0 DE (Artikeltexte) | [Quellenhinweis](https://www.pokewiki.de/Pok%C3%A9Wiki:Urheberrecht) |
| Bulbapedia | CC BY-NC-SA 2.5 | [Offizielle Copyrights-Seite](https://bulbapedia.bulbagarden.net/wiki/Bulbapedia:Copyrights); die dort erläuterten Sonderfälle bleiben zu beachten |

Bearbeitungen dieser Liste: Tabellen zusammengeführt, Namen normalisiert,
Mehrfachzeilen nach den oben beschriebenen Regeln behandelt und die vier
Fähigkeits-Artikelsuffixe aus dem Anzeigenamen entfernt. Quellen-URLs bleiben
erhalten. Bei Weitergabe die jeweilige Quellenangabe und Lizenz mitführen.

**Code** (`parse_kanon.py`, `holen_cache.py`, Tests): MIT, siehe [LICENSE](LICENSE).

## Reproduktion

```
python3 holen_cache.py
python3 parse_kanon.py
```

`holen_cache.py` lädt die fünf Quellseiten in den lokalen Ordner `cache/`
(in `.gitignore`) und schreibt `cache/QUELLEN.json` mit Quell-URL,
Abrufdatum und Lizenz je Datei. `--neu` holt alle Seiten erneut.
`parse_kanon.py` arbeitet danach deterministisch und offline, Python 3.9+
ohne Zusatzpakete. Es erstellt `kanon_namen.csv` neu und gibt Count-Report,
DE-Duplikate und Quell-Abweichungen aus. Neu geholte Seiten können neuere
Einträge enthalten als der Stand 2026-10-27 der Liste.


## CX076: elf angefragte Namen und Generationsgrenzen

Vier weitere aktuelle Itemnamen korrigiert, vier Gen-IX-Fähigkeitsnamen
bewusst erhalten, drei Namen unverändert bestätigt. Die vollständige
Einzelprüfung samt Quellenkonflikt bei Symbiosis und HTTP403-Grenze steht
in [CX076_KANONPRUEFUNG.md](CX076_KANONPRUEFUNG.md).
Neun historische Aliase stehen getrennt in kanon_aliases.csv; Tippfehler
werden nicht zu offiziellen Altformen erklärt. Zwei strikte Quellkorrekturen
in name_corrections.json und die bestehenden Generationsregeln werden bei
jedem Offlinegeneratorlauf angewandt. Neu kuratierte Metadaten zitieren
Bulbapedia-Einzelseiten und für Symbiosis die Gen-IX-Umbenennungsliste von
Bisafans, zusätzlich zum vorhandenen PokéWiki-Listensnapshot. Kein neu
gescrapter Textbestand oder pauschaler Lizenzwechsel der Quellen.

Die Liste ist kein Beweis, dass ein Name in einen konkreten ROM-Slot passt.
Aktuelle Namen und alte offizielle Alternativen bleiben für I1 getrennt.
