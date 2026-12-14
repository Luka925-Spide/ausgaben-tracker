# Ausgaben-Tracker

Ein Kommandozeilen-Programm in Python, mit dem man Ausgaben einträgt, nach Kategorien auswertet, mit einem Budget vergleicht und als Diagramm anzeigt.

![Ausgaben nach Kategorie](docs/beispiel_kategorien.png)

## Funktionen

- Ausgaben mit einem Befehl eintragen, die **Kategorie wird automatisch erkannt** ("Rewe" wird zu Lebensmittel, "Spotify" zu Abos)
- **Monatsbericht** mit Summe pro Kategorie, Anteil in Prozent und Vergleich zum Vormonat
- **Budget-Warnungen**, sobald eine Kategorie 80 % oder mehr verbraucht hat
- **Diagramme** als PNG: Ausgaben pro Kategorie und pro Monat
- Daten als CSV mit Semikolon, lässt sich direkt in Excel öffnen

## Installation

```bash
pip install -r requirements.txt
```

## Benutzung

```bash
# Ausgabe eintragen (Datum ist automatisch heute)
python -m ausgaben neu 12,50 "Rewe Einkauf"

# Alle Ausgaben eines Monats
python -m ausgaben liste --monat 2026-11

# Monatsbericht mit Budget-Check
python -m ausgaben bericht --monat 2026-11

# Diagramme speichern
python -m ausgaben diagramme
```

Mit den mitgelieferten Beispieldaten ausprobieren:

```bash
python -m ausgaben --datei beispiel_ausgaben.csv bericht --monat 2026-11
```

```
Bericht 2026-11  (32 Ausgaben)

  Lebensmittel       245,22 €   47,8 %
  Essen gehen         74,65 €   14,6 %
  Mobilität           58,00 €   11,3 %
  ...
  GESAMT             512,93 €

Im Vergleich zum Vormonat: 24,0 % mehr
WARNUNG Lebensmittel: Budget um 45,22 € überzogen (123 %)
```

**Hinweis:** `beispiel_ausgaben.csv` enthält erfundene Beispieldaten, die mit `beispieldaten_erzeugen.py` erzeugt wurden. Es sind keine echten Ausgaben.

## Budgets

In `budgets.json` steht, wie viel pro Monat und Kategorie ausgegeben werden soll:

```json
{ "Lebensmittel": 200, "Essen gehen": 60, "Freizeit": 50, "Kleidung": 50 }
```

## Kategorien anpassen

Die Stichworte für die automatische Erkennung stehen in `ausgaben/kategorien.py` und lassen sich beliebig erweitern.

## Tests

```bash
python -m pytest
```

## Aufbau

```
ausgaben/
  daten.py        CSV lesen und schreiben, Beträge prüfen
  kategorien.py   Kategorie an der Notiz erkennen
  auswertung.py   Summen, Budget, Vormonat
  diagramme.py    Diagramme mit matplotlib
  __main__.py     Befehle für die Kommandozeile
tests/            18 automatische Tests
```

## Entwicklung

Entwickelt von Luka Neumann als eigenes Lernprojekt. Bei der Umsetzung hat mich KI (Claude) unterstützt, die ich auch zum Programmierenlernen nutze.
