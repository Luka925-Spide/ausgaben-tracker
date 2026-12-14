"""Diagramme als PNG-Bilder speichern."""

from decimal import Decimal
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # ohne Bildschirm zeichnen, nur in Dateien
import matplotlib.pyplot as plt  # noqa: E402


def kategorien_diagramm(summen: dict[str, Decimal], titel: str, pfad: str | Path):
    """Waagrechte Balken: wofür ging das Geld drauf?"""
    namen = list(summen)[::-1]          # teuerste Kategorie oben
    werte = [float(summen[n]) for n in namen]

    fig, ax = plt.subplots(figsize=(8, 0.5 * len(namen) + 1.5))
    balken = ax.barh(namen, werte, color="#3b6ea5")
    ax.bar_label(balken, labels=[f"{w:.2f} €".replace(".", ",") for w in werte], padding=4)
    ax.set_title(titel)
    ax.set_xlabel("Euro")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_xlim(0, max(werte) * 1.25 if werte else 1)
    fig.tight_layout()
    fig.savefig(pfad, dpi=150)
    plt.close(fig)


def monats_diagramm(summen: dict[str, Decimal], pfad: str | Path):
    """Säulen: wie viel pro Monat?"""
    monate = list(summen)
    werte = [float(summen[m]) for m in monate]

    fig, ax = plt.subplots(figsize=(8, 4))
    saeulen = ax.bar(monate, werte, color="#3b6ea5")
    ax.bar_label(saeulen, labels=[f"{w:.0f} €" for w in werte], padding=3)
    ax.set_title("Ausgaben pro Monat")
    ax.set_ylabel("Euro")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(pfad, dpi=150)
    plt.close(fig)
