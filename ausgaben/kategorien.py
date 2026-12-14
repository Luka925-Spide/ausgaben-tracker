"""Kategorie automatisch an der Notiz erkennen.

Steht in der Notiz zum Beispiel "Rewe", landet die Ausgabe bei
Lebensmittel. Die Liste kann man beliebig erweitern.
"""

STICHWORTE = {
    "Lebensmittel": ["rewe", "edeka", "aldi", "lidl", "penny", "netto", "kaufland", "bäcker", "supermarkt"],
    "Essen gehen": ["restaurant", "döner", "pizza", "mcdonald", "burger", "café", "cafe", "lieferando"],
    "Mobilität": ["mvg", "mvv", "db ", "bahn", "deutschlandticket", "tankstelle", "tanken", "uber", "taxi"],
    "Abos": ["netflix", "spotify", "disney", "prime", "youtube premium", "abo"],
    "Handy & Technik": ["handy", "vertrag", "media markt", "saturn", "apple", "amazon"],
    "Freizeit": ["kino", "skipass", "ski", "fitness", "gym", "konzert", "steam", "playstation", "roblox"],
    "Kleidung": ["zalando", "h&m", "zara", "nike", "adidas", "snipes"],
}

SONSTIGES = "Sonstiges"


def erkenne_kategorie(notiz: str) -> str:
    text = f" {notiz.lower()} "
    for kategorie, woerter in STICHWORTE.items():
        if any(wort in text for wort in woerter):
            return kategorie
    return SONSTIGES
