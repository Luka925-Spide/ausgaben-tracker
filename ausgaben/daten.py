"""Ausgaben einlesen und speichern.

Die Ausgaben stehen in einer CSV-Datei mit Semikolon als Trenner und
Komma bei den Cent-Beträgen. So kann man sie direkt in Excel öffnen.

    datum;betrag;kategorie;notiz
    2026-11-03;23,45;Lebensmittel;Rewe Wocheneinkauf
"""

import csv
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

FELDER = ["datum", "betrag", "kategorie", "notiz"]


@dataclass
class Ausgabe:
    datum: date
    betrag: Decimal
    kategorie: str
    notiz: str = ""

    @property
    def monat(self) -> str:
        """Monat als Text, zum Beispiel "2026-11"."""
        return self.datum.strftime("%Y-%m")


def lies_betrag(text: str) -> Decimal:
    """ "12,50" oder "12.50" -> Decimal("12.50"). Negative Beträge sind nicht erlaubt."""
    try:
        betrag = Decimal(text.strip().replace("€", "").replace(",", ".")).quantize(Decimal("0.01"))
    except InvalidOperation as fehler:
        raise ValueError(f"Ungültiger Betrag: {text!r}") from fehler
    if betrag <= 0:
        raise ValueError("Der Betrag muss größer als 0 sein")
    return betrag


def lade(pfad: str | Path) -> list[Ausgabe]:
    pfad = Path(pfad)
    if not pfad.exists():
        return []
    with pfad.open(encoding="utf-8", newline="") as datei:
        return [
            Ausgabe(
                datum=date.fromisoformat(zeile["datum"]),
                betrag=lies_betrag(zeile["betrag"]),
                kategorie=zeile["kategorie"],
                notiz=zeile.get("notiz", ""),
            )
            for zeile in csv.DictReader(datei, delimiter=";")
        ]


def speichere(pfad: str | Path, ausgaben: list[Ausgabe]):
    with Path(pfad).open("w", encoding="utf-8", newline="") as datei:
        schreiber = csv.DictWriter(datei, fieldnames=FELDER, delimiter=";")
        schreiber.writeheader()
        for a in sorted(ausgaben, key=lambda a: a.datum):
            schreiber.writerow({
                "datum": a.datum.isoformat(),
                "betrag": str(a.betrag).replace(".", ","),
                "kategorie": a.kategorie,
                "notiz": a.notiz,
            })
