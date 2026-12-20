"""Ce qu'affiche un numéro du journal : lu dans `editions`, `paris`, `budget` et `prix`, rien n'est écrit."""

import json
import math
import sqlite3
from datetime import date, timedelta

from app import breves, courbes, note, paris, prix, redaction, regle, textes, titres

METEO = [  # (rapport agitation de la semaine / agitation habituelle sous lequel on reste, mot)
    (0.6, "Temps très calme"),
    (0.85, "Temps calme"),
    (1.15, "Temps de saison"),
    (1.5, "Vent fort"),
    (math.inf, "Gros temps"),
]


def meteo(closes: list[float]) -> dict | None:
    """Agitation du bitcoin : variation moyenne (en valeur absolue) des 7 derniers jours face à l'année."""
    if len(closes) < 60:
        return None
    r = [abs(math.log(closes[i] / closes[i - 1])) for i in range(max(1, len(closes) - 365), len(closes))]
    semaine, an = sum(r[-7:]) / 7, sum(r) / len(r)
    niveau = next(i for i, (seuil, _) in enumerate(METEO) if semaine / an < seuil)
    return {"niveau": niveau + 1, "mot": METEO[niveau][1], "semaine": semaine, "an": an}


def placement(conn: sqlite3.Connection, jour: str, depart: float) -> dict | None:
    """Le budget fictif jusqu'à `jour`, en euros, chaque jour aux clôtures de la veille : ordres du jour, valeur,
    répartition, dernière opération, et ce que vaudrait le même départ acheté moitié-moitié au premier jour puis
    gardé. Toute l'histoire sert à la courbe du budget."""
    rows = conn.execute(
        "SELECT b.*, e.taux, pb.veille AS vb, pe.veille AS ve FROM budget b JOIN editions e USING (jour)"
        " JOIN paris pb ON pb.jour = b.jour AND pb.symbole = 'BTC' JOIN paris pe ON pe.jour = b.jour"
        " AND pe.symbole = 'ETH' WHERE b.jour <= ? ORDER BY b.jour",
        (jour,),
    ).fetchall()
    if not rows or rows[-1]["jour"] != jour:
        return None
    q = {"BTC": depart / 2 / (rows[0]["vb"] * rows[0]["taux"]), "ETH": depart / 2 / (rows[0]["ve"] * rows[0]["taux"])}
    valeurs = [r["caisse"] + (r["btc"] * r["vb"] + r["eth"] * r["ve"]) * r["taux"] for r in rows]
    garde = [(q["BTC"] * r["vb"] + q["ETH"] * r["ve"]) * r["taux"] for r in rows]
    b = rows[-1]
    derniere = next((r for r in reversed(rows[:-1]) if r["ordres"] != "[]"), None)
    return {
        "ordres": json.loads(b["ordres"]),
        "valeur": valeurs[-1],
        "places": {"BTC": b["btc"] * b["vb"] * b["taux"], "ETH": b["eth"] * b["ve"] * b["taux"]},
        "caisse": b["caisse"],
        "garde": garde[-1],
        "depart": depart,
        "debut": rows[0]["jour"],
        "derniere": {"jour": derniere["jour"], "ordres": json.loads(derniere["ordres"])} if derniere else None,
        "courbe": courbes.budget(valeurs, garde),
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
    eur = {r["jour"]: r["cloture"] for r in conn.execute("SELECT jour, cloture FROM prix WHERE symbole = 'EUR'")}
    veille = (date.fromisoformat(jour) - timedelta(days=1)).isoformat()
    fin = jours.index(veille) + 1 if veille in jours else 0
    connus = {s: c[:fin] for s, c in closes.items()}
    n = {
        "jour": jour,
        "numero": rang + 1,
        "titre": editions[rang]["titre"],
        "taux": editions[rang]["taux"],
        "chapeau": titres.chapeau(pari_btc["veille"] * du_jour["taux"], pari_btc["valeur"] * du_jour["taux"], jour)
        if pari_btc
        else "",
        "placement": placement(conn, jour, regle.BUDGET_DEPART),
        "votes": {s: regle.voix(connus, s) for s in prix.SYMBOLES}
        if len(connus["BTC"]) >= regle.HISTORIQUE_MIN
        else None,
        "courbes": {
            s: _courbe_prix(tous, jours[max(0, fin - 30) : fin], connus[s][-30:], s, du_jour) for s in prix.SYMBOLES
        }
        if du_jour
        else None,
        "breves": breves.du_jour(jour, jours, closes, eur),
        "du_jour": du_jour,
        "hier": hier,
        "barres": {
            ligne["symbole"]: courbes.hier(ligne["valeur"] / ligne["veille"] - 1, ligne["reel"] / ligne["veille"] - 1)
            for ligne in hier["lignes"]
            if ligne["note"]
        }
        if hier
        else None,
        "notes": notes,
        "depuis": editions[0]["jour"],
        "meteo": meteo(btc),
        "forme": [tous[e["jour"]]["resultat"] for e in reversed(precedents[-14:]) if tous[e["jour"]]["resultat"]],
        "anciens": [{**e, "resultat": tous[e["jour"]]["resultat"]} for e in reversed(precedents[-4:])],
        "suivant": editions[rang + 1]["jour"] if rang + 1 < len(editions) else None,
    }
    n["redac"] = _redaction(n, connus) if du_jour and n["votes"] else None
    return n


def _redaction(n: dict, connus: dict[str, list[float]]) -> dict:
    """Les textes du numéro, choisis et remplis par app/redaction.py à partir des chiffres ci-dessus."""
    taux, votes, lignes = n["du_jour"]["taux"], n["votes"], {lg["symbole"]: lg for lg in n["du_jour"]["lignes"]}
    s = redaction.serie(n["forme"])
    mois = {k: c[-1] / c[-31] - 1 if len(c) > 31 else None for k, c in connus.items() if k in prix.SYMBOLES}
    hier = n["hier"]
    return {
        "serie": s,
        "chapo": redaction.chapo(votes["BTC"], n["chapeau"]),
        "une": redaction.une(
            n["jour"],
            votes,
            {k: lg["valeur"] * taux for k, lg in lignes.items()},
            {k: lg["veille"] * taux for k, lg in lignes.items()},
            connus["BTC"][-31] * taux if len(connus["BTC"]) > 31 else None,
            s,
        ),
        "pv": redaction.proces_verbal(votes),
        "hier": redaction.hier(hier["jour"], hier["lignes"], hier["resultat"], hier["taux"], s) if hier else None,
        "avis": redaction.avis(n["jour"], s, votes, n["meteo"], n["placement"]),
        "portrait": redaction.portrait(n["numero"], votes),
        "chiffre": redaction.chiffre(
            n["numero"], mois["BTC"], mois["ETH"], note.bilan(n["notes"]) if n["notes"] else None, n["depuis"]
        ),
        "saviez": redaction.saviez(n["jour"]),
        "carnet": redaction.carnet(n["jour"]),
        "methode": textes.METHODE,
        "sources": textes.SOURCES,
    }


def _courbe_prix(tous: dict, jours: list[str], closes: list[float], symbole: str, du_jour: dict) -> dict | None:
    """Trente jours de clôtures d'une crypto, les paris passés sur ces jours et celui du numéro."""
    paris_passes = {
        j: ligne["valeur"] for j in jours if j in tous for ligne in tous[j]["lignes"] if ligne["symbole"] == symbole
    }
    pari = next(ligne["valeur"] for ligne in du_jour["lignes"] if ligne["symbole"] == symbole)
    return courbes.prix(jours, closes, paris_passes, pari, du_jour["taux"])
