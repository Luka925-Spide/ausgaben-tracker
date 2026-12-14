from datetime import date
from decimal import Decimal

import pytest

from ausgaben import auswertung as aw
from ausgaben.__main__ import main
from ausgaben.daten import Ausgabe, lade, lies_betrag, speichere
from ausgaben.kategorien import SONSTIGES, erkenne_kategorie

D = Decimal


def beispiel():
    return [
        Ausgabe(date(2026, 11, 2), D("30.00"), "Lebensmittel", "Rewe"),
        Ausgabe(date(2026, 11, 9), D("20.00"), "Lebensmittel", "Lidl"),
        Ausgabe(date(2026, 11, 10), D("15.00"), "Essen gehen", "Döner"),
        Ausgabe(date(2026, 10, 5), D("40.00"), "Freizeit", "Kino"),
    ]


@pytest.mark.parametrize("notiz, kategorie", [
    ("Rewe Wocheneinkauf", "Lebensmittel"),
    ("Döner mit Freunden", "Essen gehen"),
    ("Spotify Abo", "Abos"),
    ("Deutschlandticket", "Mobilität"),
    ("Irgendwas Komisches", SONSTIGES),
])
def test_kategorie_erkennen(notiz, kategorie):
    assert erkenne_kategorie(notiz) == kategorie


@pytest.mark.parametrize("text, wert", [("12,50", "12.50"), ("12.5", "12.50"), ("7 €", "7.00")])
def test_betrag_lesen(text, wert):
    assert lies_betrag(text) == D(wert)


@pytest.mark.parametrize("text", ["abc", "-5", "0"])
def test_ungueltiger_betrag(text):
    with pytest.raises(ValueError):
        lies_betrag(text)


def test_summen_nach_kategorie_sortiert():
    summen = aw.summen_nach_kategorie(aw.im_monat(beispiel(), "2026-11"))
    assert summen == {"Lebensmittel": D("50.00"), "Essen gehen": D("15.00")}
    assert list(summen)[0] == "Lebensmittel"


def test_summen_nach_monat():
    assert aw.summen_nach_monat(beispiel()) == {"2026-10": D("40.00"), "2026-11": D("65.00")}


def test_budget_warnungen():
    summen = {"Lebensmittel": D("90"), "Freizeit": D("60"), "Kleidung": D("10")}
    texte = aw.warnungen(summen, {"Lebensmittel": 100, "Freizeit": 50, "Kleidung": 50})
    assert any("Lebensmittel" in t and "90 %" in t for t in texte)
    assert any("Freizeit" in t and "überzogen" in t for t in texte)
    assert not any("Kleidung" in t for t in texte)


def test_vormonat():
    assert aw.vormonat("2026-01") == "2025-12"
    assert aw.vormonat("2026-11") == "2026-10"


def test_csv_hin_und_zurueck(tmp_path):
    pfad = tmp_path / "a.csv"
    speichere(pfad, beispiel())
    assert "30,00" in pfad.read_text(encoding="utf-8")
    assert lade(pfad) == sorted(beispiel(), key=lambda a: a.datum)


def test_befehl_neu_erkennt_kategorie(tmp_path):
    pfad = tmp_path / "a.csv"
    main(["--datei", str(pfad), "neu", "4,20", "Bäcker Brezen", "--datum", "2026-12-01"])
    gespeichert = lade(pfad)
    assert gespeichert[0].kategorie == "Lebensmittel"
    assert gespeichert[0].betrag == D("4.20")


def test_diagramme_werden_gespeichert(tmp_path):
    pfad = tmp_path / "a.csv"
    speichere(pfad, beispiel())
    main(["--datei", str(pfad), "diagramme", "--ordner", str(tmp_path / "bilder")])
    assert (tmp_path / "bilder" / "pro_monat.png").exists()
    assert (tmp_path / "bilder" / "kategorien_2026-11.png").exists()
