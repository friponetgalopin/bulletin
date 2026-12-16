"""Pari quotidien : le jour J, la règle parie la clôture de J en ne voyant que les jours terminés, et passe les
ordres du budget fictif à la clôture de la veille."""

import json
import logging
import sqlite3
from datetime import date, timedelta

from app import db, prix, titres

log = logging.getLogger(__name__)


def parier_du_jour(conn: sqlite3.Connection, jour: date) -> int:
    """Enregistre le pari de `jour` pour BTC et ETH s'il manque. Idempotent. Renvoie le nombre de paris ajoutés."""
    from app import regle  # écrite par l'agent de la règle, contrat dans BRIEF-REGLE.md

    veille = (jour - timedelta(days=1)).isoformat()
    jours, closes = prix.series(conn)
    if veille not in jours:
        log.warning("paris : clôture du %s absente, pas de pari pour le %s", veille, jour)
        return 0
    fin = jours.index(veille) + 1  # rien après la veille : la règle ne doit pas voir le futur
    connus = {s: c[:fin] for s, c in closes.items()}
    deja = {r["symbole"] for r in conn.execute("SELECT symbole FROM paris WHERE jour = ?", (jour.isoformat(),))}
    if deja >= set(prix.SYMBOLES):
        return 0
    taux = prix.taux(conn, veille)
    if taux is None:
        log.warning("paris : aucun taux euro-dollar connu au %s, pas de pari pour le %s", veille, jour)
        return 0
    valeurs = regle.parier(connus)
    contexte = _contexte(conn, jour, connus, valeurs, taux)
    avoirs = _avoirs(conn, jour, regle.BUDGET_DEPART)
    ordres = regle.consigne(connus, avoirs, taux)
    apres = regle.appliquer(avoirs, ordres, {s: connus[s][-1] * taux for s in prix.SYMBOLES})
    with db.transaction(conn):
        cur = conn.executemany(
            "INSERT OR IGNORE INTO paris(symbole, jour, valeur, veille, version) VALUES (?, ?, ?, ?, ?)",
            [(s, jour.isoformat(), float(valeurs[s]), connus[s][-1], regle.VERSION) for s in prix.SYMBOLES],
        )
        recents = [r["titre"] for r in conn.execute("SELECT titre FROM editions ORDER BY jour DESC LIMIT 60")]
        conn.execute(
            "INSERT OR IGNORE INTO editions(jour, titre, taux) VALUES (?, ?, ?)",
            (jour.isoformat(), titres.choisir(jour.isoformat(), contexte, recents), taux),
        )
        conn.execute(
            "INSERT OR IGNORE INTO budget(jour, caisse, btc, eth, ordres) VALUES (?, ?, ?, ?, ?)",
            (jour.isoformat(), apres["caisse"], apres["BTC"], apres["ETH"], json.dumps(ordres)),
        )
    log.info("paris : %d paris ajoutés pour le %s", cur.rowcount, jour)
    return cur.rowcount


def _avoirs(conn: sqlite3.Connection, jour: date, depart: float) -> dict:
    """Avoirs du budget avant les ordres de `jour` : ceux du dernier jour enregistré, ou tout en caisse au départ."""
    r = conn.execute("SELECT * FROM budget WHERE jour < ? ORDER BY jour DESC", (jour.isoformat(),)).fetchone()
    return (
        {"caisse": r["caisse"], "BTC": r["btc"], "ETH": r["eth"]} if r else {"caisse": depart, "BTC": 0.0, "ETH": 0.0}
    )


def _contexte(conn: sqlite3.Connection, jour: date, connus: dict, valeurs: dict, taux: float) -> dict:
    """Ce que la banque de titres regarde pour choisir la une (voir titres.rares)."""
    from app import journal  # journal importe ce module

    btc = connus["BTC"]
    numero = conn.execute("SELECT COUNT(*) FROM editions WHERE jour < ?", (jour.isoformat(),)).fetchone()[0] + 1
    notes = [b for b in bulletins(conn, 100_000) if b["jour"] < jour.isoformat() and b["resultat"]]
    passes = [b["resultat"] for b in notes]
    serie = 0  # > 0 : numéros d'affilée à 2/2 ; < 0 : à 0/2
    for r in passes:
        sens = {2: 1, 0: -1}.get(r["gagnes"]) if r["joues"] == 2 else None
        if sens is None or (serie and (serie > 0) != (sens > 0)):
            break
        serie += sens
    gagnes, joues = sum(r["gagnes"] for r in passes), sum(r["joues"] for r in passes)
    mois = btc[-30:]
    m = journal.meteo(btc)
    return {
        "variations": {s: float(valeurs[s]) / connus[s][-1] - 1 for s in prix.SYMBOLES},
        "numero": numero,
        "seuil": titres.seuil(btc[-1] * taux, float(valeurs["BTC"]) * taux),
        "serie": serie,
        "record": ("haut" if btc[-1] >= max(mois) else "bas" if btc[-1] <= min(mois) else None)
        if len(btc) >= 30
        else None,
        "score_egal": joues > 0 and gagnes * 2 == joues,
        "veille": passes[0] if notes and notes[0]["jour"] == (jour - timedelta(days=1)).isoformat() else None,
        "meteo": m["niveau"] if m else None,
        "dimanche": jour.weekday() == 6,
    }


def bulletins(conn: sqlite3.Connection, jours: int = 30) -> list[dict]:
    """Les `jours` derniers bulletins, du plus récent au plus ancien, notés quand la clôture réelle est connue.

    Chaque bulletin : {"jour", "taux" (euros pour un dollar), "lignes": [{"symbole", "valeur", "veille", "reel",
    "note"}], "resultat"}
    où "note" vient de note.noter() et "resultat" de note.bilan() sur les paris notés du jour (None sinon).
    """
    rows = conn.execute(
        "SELECT p.jour, p.symbole, p.valeur, p.veille, x.cloture AS reel, e.taux FROM paris p"
        " LEFT JOIN prix x ON x.symbole = p.symbole AND x.jour = p.jour"
        " LEFT JOIN editions e ON e.jour = p.jour"
        " WHERE p.jour IN (SELECT DISTINCT jour FROM paris ORDER BY jour DESC LIMIT ?)"
        " ORDER BY p.jour DESC, p.symbole",
        (jours,),
    ).fetchall()
    if any(r["reel"] is not None for r in rows):
        from app import note  # écrite par l'agent de la règle, contrat dans BRIEF-REGLE.md
    par_jour: dict[str, dict] = {}
    for r in rows:
        b = par_jour.setdefault(r["jour"], {"jour": r["jour"], "taux": r["taux"], "lignes": []})
        n = None if r["reel"] is None else note.noter(r["valeur"], r["veille"], r["reel"])
        b["lignes"].append({**dict(r), "note": n})
    for b in par_jour.values():
        notes = [ligne["note"] for ligne in b["lignes"] if ligne["note"]]
        b["resultat"] = note.bilan(notes) if notes else None
    return list(par_jour.values())
