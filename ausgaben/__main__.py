"""Startpunkt: python -m ausgaben <befehl>

Befehle:
    neu 12,50 "Rewe Einkauf"      Ausgabe eintragen (Kategorie wird erkannt)
    liste --monat 2026-11          Alle Ausgaben eines Monats zeigen
    bericht --monat 2026-11        Summen, Budget und Vergleich zum Vormonat
    diagramme                      Diagramme als PNG speichern
"""

import argparse
import json
from datetime import date
from pathlib import Path

from . import auswertung as aw
from .daten import Ausgabe, lade, lies_betrag, speichere
from .diagramme import kategorien_diagramm, monats_diagramm
from .kategorien import erkenne_kategorie


def euro(betrag) -> str:
    return f"{betrag:>9.2f} €".replace(".", ",")


def befehl_neu(args):
    ausgaben = lade(args.datei)
    kategorie = args.kategorie or erkenne_kategorie(args.notiz)
    neu = Ausgabe(date.fromisoformat(args.datum) if args.datum else date.today(),
                  lies_betrag(args.betrag), kategorie, args.notiz)
    ausgaben.append(neu)
    speichere(args.datei, ausgaben)
    print(f"Gespeichert: {neu.datum} {euro(neu.betrag)} {kategorie} ({neu.notiz})")


def befehl_liste(args):
    for a in aw.im_monat(lade(args.datei), args.monat):
        print(f"{a.datum}  {euro(a.betrag)}  {a.kategorie:<16} {a.notiz}")


def befehl_bericht(args):
    alle = lade(args.datei)
    diesen = aw.im_monat(alle, args.monat)
    summen = aw.summen_nach_kategorie(diesen)
    gesamt = sum(summen.values())
    vorher = sum(a.betrag for a in aw.im_monat(alle, aw.vormonat(args.monat)))

    print(f"Bericht {args.monat}  ({len(diesen)} Ausgaben)\n")
    for kategorie, betrag in summen.items():
        anteil = float(betrag / gesamt * 100) if gesamt else 0
        print(f"  {kategorie:<16}{euro(betrag)}  {anteil:5.1f} %".replace(".", ","))
    print(f"  {'GESAMT':<16}{euro(gesamt)}")

    if vorher:
        diff = float((gesamt - vorher) / vorher * 100)
        richtung = "mehr" if diff > 0 else "weniger"
        print(f"\nIm Vergleich zum Vormonat: {abs(diff):.1f} % {richtung}".replace(".", ","))

    budgets = json.loads(Path(args.budgets).read_text("utf-8")) if Path(args.budgets).exists() else {}
    for text in aw.warnungen(summen, budgets):
        print(f"WARNUNG {text}")


def befehl_diagramme(args):
    alle = lade(args.datei)
    ordner = Path(args.ordner)
    ordner.mkdir(exist_ok=True)
    monats_diagramm(aw.summen_nach_monat(alle), ordner / "pro_monat.png")
    for monat in aw.summen_nach_monat(alle):
        kategorien_diagramm(aw.summen_nach_kategorie(aw.im_monat(alle, monat)),
                            f"Ausgaben {monat}", ordner / f"kategorien_{monat}.png")
    print(f"Diagramme gespeichert in {ordner}/")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Ausgaben-Tracker")
    parser.add_argument("--datei", default="ausgaben.csv")
    unter = parser.add_subparsers(dest="befehl", required=True)

    neu = unter.add_parser("neu", help="Ausgabe eintragen")
    neu.add_argument("betrag")
    neu.add_argument("notiz")
    neu.add_argument("--kategorie")
    neu.add_argument("--datum", help="JJJJ-MM-TT, Standard: heute")
    neu.set_defaults(los=befehl_neu)

    heute = date.today().strftime("%Y-%m")
    liste = unter.add_parser("liste", help="Ausgaben eines Monats zeigen")
    liste.add_argument("--monat", default=heute)
    liste.set_defaults(los=befehl_liste)

    bericht = unter.add_parser("bericht", help="Monatsbericht")
    bericht.add_argument("--monat", default=heute)
    bericht.add_argument("--budgets", default="budgets.json")
    bericht.set_defaults(los=befehl_bericht)

    diagramme = unter.add_parser("diagramme", help="Diagramme speichern")
    diagramme.add_argument("--ordner", default="diagramme")
    diagramme.set_defaults(los=befehl_diagramme)

    args = parser.parse_args(argv)
    args.los(args)


if __name__ == "__main__":
    main()
