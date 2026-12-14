"""Ausgaben zusammenrechnen und mit dem Budget vergleichen."""

from collections import defaultdict
from decimal import Decimal

from .daten import Ausgabe


def im_monat(ausgaben: list[Ausgabe], monat: str) -> list[Ausgabe]:
    return [a for a in ausgaben if a.monat == monat]


def summen_nach_kategorie(ausgaben: list[Ausgabe]) -> dict[str, Decimal]:
    """Summe pro Kategorie, die teuerste zuerst."""
    summen = defaultdict(Decimal)
    for a in ausgaben:
        summen[a.kategorie] += a.betrag
    return dict(sorted(summen.items(), key=lambda paar: paar[1], reverse=True))


def summen_nach_monat(ausgaben: list[Ausgabe]) -> dict[str, Decimal]:
    """Summe pro Monat, zeitlich sortiert."""
    summen = defaultdict(Decimal)
    for a in ausgaben:
        summen[a.monat] += a.betrag
    return dict(sorted(summen.items()))


def budget_status(summen: dict[str, Decimal], budgets: dict[str, float]) -> list[tuple[str, Decimal, Decimal, float]]:
    """Für jede Kategorie mit Budget: (Kategorie, ausgegeben, Budget, Prozent vom Budget)."""
    ergebnis = []
    for kategorie, budget in budgets.items():
        budget = Decimal(str(budget))
        ausgegeben = summen.get(kategorie, Decimal("0"))
        prozent = float(ausgegeben / budget * 100) if budget else 0.0
        ergebnis.append((kategorie, ausgegeben, budget, prozent))
    return ergebnis


def warnungen(summen: dict[str, Decimal], budgets: dict[str, float], ab_prozent: float = 80) -> list[str]:
    """Warnt, wenn eine Kategorie ihr Budget fast oder ganz aufgebraucht hat."""
    texte = []
    for kategorie, ausgegeben, budget, prozent in budget_status(summen, budgets):
        if prozent > 100:
            texte.append(f"{kategorie}: Budget um {str(ausgegeben - budget).replace('.', ',')} € überzogen ({prozent:.0f} %)")
        elif prozent >= ab_prozent:
            texte.append(f"{kategorie}: schon {prozent:.0f} % vom Budget verbraucht")
    return texte


def vormonat(monat: str) -> str:
    jahr, mon = map(int, monat.split("-"))
    return f"{jahr - 1}-12" if mon == 1 else f"{jahr}-{mon - 1:02d}"
