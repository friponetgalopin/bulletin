"""Ce qu'affiche un numéro du journal : lu dans `editions`, `paris`, `budget` et `prix`, rien n'est écrit."""

import json
import math
import sqlite3

from app import paris, prix, regle, titres

METEO = [  # (rapport agitation de la semaine / agitation habituelle sous lequel on reste, mot)
    (0.6, "C'est très calme"),
    (0.85, "C'est calme"),
    (1.15, "Ça bouge comme d'habitude"),
    (1.5, "Ça secoue"),
    (math.inf, "Tempête"),
]


def meteo(closes: list[float]) -> dict | None:
    """Agitation du bitcoin : variation moyenne (en valeur absolue) des 7 derniers jours face à l'année."""
    if len(closes) < 60:
        return None
    r = [abs(math.log(closes[i] / closes[i - 1])) for i in range(max(1, len(closes) - 365), len(closes))]
    semaine, an = sum(r[-7:]) / 7, sum(r) / len(r)
    niveau = next(i for i, (seuil, _) in enumerate(METEO) if semaine / an < seuil)
    return {"niveau": niveau + 1, "mot": METEO[niveau][1], "semaine": semaine, "an": an}


def courbe(jours: list[str], closes: list[float], hier: dict, n: int = 15) -> dict | None:
    """Points SVG du bitcoin sur `n` jours jusqu'à la clôture d'hier, et la position du pari d'hier."""
    if hier["jour"] not in jours:
        return None
    fin = jours.index(hier["jour"]) + 1
    serie = closes[max(0, fin - n) : fin]
    pari = next(ligne["valeur"] for ligne in hier["lignes"] if ligne["symbole"] == "BTC")
    lo, hi = min([*serie, pari]), max([*serie, pari])
    largeur, hauteur, marge = 350, 120, 8
    x = lambda i: marge + i * (largeur - 2 * marge) / max(1, len(serie) - 1)  # noqa: E731
    y = lambda v: hauteur - marge - (v - lo) / ((hi - lo) or 1) * (hauteur - 2 * marge)  # noqa: E731
    return {
        "largeur": largeur,
        "hauteur": hauteur,
        "points": " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(serie)),
        "pari": (round(x(len(serie) - 1), 1), round(y(pari), 1)),
        "reel": (round(x(len(serie) - 1), 1), round(y(serie[-1]), 1)),
    }


def placement(conn: sqlite3.Connection, du_jour: dict, depart: float) -> dict | None:
    """Le budget fictif ce jour-là, en euros, aux clôtures de la veille : ordres, valeur, répartition, et ce que
    vaudrait le même départ acheté moitié-moitié au premier jour puis gardé."""
    b = conn.execute("SELECT * FROM budget WHERE jour = ?", (du_jour["jour"],)).fetchone()
    premier = conn.execute(
        "SELECT p.symbole, p.veille, e.taux FROM paris p JOIN editions e USING (jour)"
        " WHERE p.jour = (SELECT MIN(jour) FROM budget)"
    ).fetchall()
    if not b or not premier:
        return None
    prix_eur = {ligne["symbole"]: ligne["veille"] * du_jour["taux"] for ligne in du_jour["lignes"]}
    places = {"BTC": b["btc"] * prix_eur["BTC"], "ETH": b["eth"] * prix_eur["ETH"]}
    garde = sum(depart / 2 / (r["veille"] * r["taux"]) * prix_eur[r["symbole"]] for r in premier)
    return {
        "ordres": json.loads(b["ordres"]),
        "valeur": b["caisse"] + sum(places.values()),
        "places": places,
        "caisse": b["caisse"],
        "garde": garde,
        "depart": depart,
    }


def numero(conn: sqlite3.Connection, jour: str | None = None) -> dict | None:
    """Le numéro du `jour` (le dernier si None), ou None s'il n'existe pas."""
    editions = [dict(r) for r in conn.execute("SELECT jour, titre, taux FROM editions ORDER BY jour")]
    if jour is None and editions:
        jour = editions[-1]["jour"]
    rang = next((i for i, e in enumerate(editions) if e["jour"] == jour), None)
    if rang is None:
        return None
    tous = {b["jour"]: b for b in paris.bulletins(conn, jours=100_000) if b["jour"] <= jour}
    du_jour = tous.get(jour)
    precedents = [e for e in editions[:rang] if e["jour"] in tous]
    hier = tous[precedents[-1]["jour"]] if precedents and tous[precedents[-1]["jour"]]["resultat"] else None
    notes = [ligne["note"] for b in tous.values() if b["jour"] < jour for ligne in b["lignes"] if ligne["note"]]
    jours, closes = prix.series(conn)
    btc = closes["BTC"][: jours.index(hier["jour"]) + 1] if hier and hier["jour"] in jours else closes["BTC"]
    pari_btc = next((ligne for ligne in du_jour["lignes"] if ligne["symbole"] == "BTC"), None) if du_jour else None
    return {
        "jour": jour,
        "numero": rang + 1,
        "titre": editions[rang]["titre"],
        "taux": editions[rang]["taux"],
        "chapeau": titres.chapeau(pari_btc["veille"] * du_jour["taux"], pari_btc["valeur"] * du_jour["taux"])
        if pari_btc
        else "",
        "placement": placement(conn, du_jour, regle.BUDGET_DEPART) if du_jour else None,
        "du_jour": du_jour,
        "hier": hier,
        "courbe": courbe(jours, closes["BTC"], hier) if hier else None,
        "notes": notes,
        "depuis": editions[0]["jour"],
        "meteo": meteo(btc),
        "anciens": [{**e, "resultat": tous[e["jour"]]["resultat"]} for e in reversed(precedents[-4:])],
        "suivant": editions[rang + 1]["jour"] if rang + 1 < len(editions) else None,
    }
