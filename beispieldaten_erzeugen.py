"""Erzeugt erfundene Beispieldaten für drei Monate (keine echten Ausgaben).

    python beispieldaten_erzeugen.py
"""

import random
from datetime import date, timedelta
from decimal import Decimal

from ausgaben.daten import Ausgabe, speichere
from ausgaben.kategorien import erkenne_kategorie

VORLAGEN = [
    ("Rewe Wocheneinkauf", 15, 40, 6),
    ("Lidl Snacks", 4, 12, 5),
    ("Bäcker", 2, 6, 8),
    ("Döner mit Freunden", 7, 12, 4),
    ("Lieferando Pizza", 12, 22, 2),
    ("Deutschlandticket", 58, 58, 1),
    ("Spotify Abo", 10.99, 10.99, 1),
    ("Netflix Abo", 13.99, 13.99, 1),
    ("Kino", 11, 15, 1),
    ("Steam Spiel", 5, 30, 1),
    ("Zalando Hoodie", 30, 60, 1),
    ("Geschenk Geburtstag", 10, 25, 1),
]


def erzeuge(start: date, monate: int = 3, seed: int = 7) -> list[Ausgabe]:
    zufall = random.Random(seed)  # fester Seed: jedes Mal dieselben Daten
    ausgaben = []
    for m in range(monate):
        anfang = date(start.year + (start.month - 1 + m) // 12, (start.month - 1 + m) % 12 + 1, 1)
        for notiz, minimum, maximum, wie_oft in VORLAGEN:
            for _ in range(wie_oft):
                if wie_oft == 1 and zufall.random() < 0.25 and "Abo" not in notiz and "ticket" not in notiz:
                    continue  # manches gibt es nicht jeden Monat
                tag = anfang + timedelta(days=zufall.randint(0, 27))
                betrag = Decimal(str(round(zufall.uniform(minimum, maximum), 2)))
                ausgaben.append(Ausgabe(tag, betrag, erkenne_kategorie(notiz), notiz))
    return ausgaben


if __name__ == "__main__":
    speichere("beispiel_ausgaben.csv", erzeuge(date(2026, 9, 1)))
    print("beispiel_ausgaben.csv erzeugt")
