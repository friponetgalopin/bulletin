"""Ce qu'affiche un numéro du journal : lu dans `editions`, `paris` et `prix`, rien n'est écrit."""

import math
import sqlite3

from app import paris, prix, titres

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


def numero(conn: sqlite3.Connection, jour: str | None = None) -> dict | None:
    """Le numéro du `jour` (le dernier si None), ou None s'il n'existe pas."""
    editions = [dict(r) for r in conn.execute("SELECT jour, titre FROM editions ORDER BY jour")]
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
        "chapeau": titres.chapeau(pari_btc["veille"], pari_btc["valeur"]) if pari_btc else "",
        "du_jour": du_jour,
        "hier": hier,
        "courbe": courbe(jours, closes["BTC"], hier) if hier else None,
        "notes": notes,
        "depuis": editions[0]["jour"],
        "meteo": meteo(btc),
        "anciens": [{**e, "resultat": tous[e["jour"]]["resultat"]} for e in reversed(precedents[-4:])],
        "suivant": editions[rang + 1]["jour"] if rang + 1 < len(editions) else None,
    }
