"""Pari quotidien : le jour J, la règle parie la clôture de J en ne voyant que les jours terminés."""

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
    valeurs = regle.parier(connus)
    with db.transaction(conn):
        cur = conn.executemany(
            "INSERT OR IGNORE INTO paris(symbole, jour, valeur, veille, version) VALUES (?, ?, ?, ?, ?)",
            [(s, jour.isoformat(), float(valeurs[s]), connus[s][-1], regle.VERSION) for s in prix.SYMBOLES],
        )
        recents = [r["titre"] for r in conn.execute("SELECT titre FROM editions ORDER BY jour DESC LIMIT 60")]
        variations = {s: float(valeurs[s]) / connus[s][-1] - 1 for s in prix.SYMBOLES}
        conn.execute(
            "INSERT OR IGNORE INTO editions(jour, titre) VALUES (?, ?)",
            (jour.isoformat(), titres.choisir(jour.isoformat(), variations, recents)),
        )
    log.info("paris : %d paris ajoutés pour le %s", cur.rowcount, jour)
    return cur.rowcount


def bulletins(conn: sqlite3.Connection, jours: int = 30) -> list[dict]:
    """Les `jours` derniers bulletins, du plus récent au plus ancien, notés quand la clôture réelle est connue.

    Chaque bulletin : {"jour", "lignes": [{"symbole", "valeur", "veille", "reel", "note"}], "resultat"}
    où "note" vient de note.noter() et "resultat" de note.bilan() sur les paris notés du jour (None sinon).
    """
    rows = conn.execute(
        "SELECT p.jour, p.symbole, p.valeur, p.veille, x.cloture AS reel FROM paris p"
        " LEFT JOIN prix x ON x.symbole = p.symbole AND x.jour = p.jour"
        " WHERE p.jour IN (SELECT DISTINCT jour FROM paris ORDER BY jour DESC LIMIT ?)"
        " ORDER BY p.jour DESC, p.symbole",
        (jours,),
    ).fetchall()
    if any(r["reel"] is not None for r in rows):
        from app import note  # écrite par l'agent de la règle, contrat dans BRIEF-REGLE.md
    par_jour: dict[str, dict] = {}
    for r in rows:
        b = par_jour.setdefault(r["jour"], {"jour": r["jour"], "lignes": []})
        n = None if r["reel"] is None else note.noter(r["valeur"], r["veille"], r["reel"])
        b["lignes"].append({**dict(r), "note": n})
    for b in par_jour.values():
        notes = [ligne["note"] for ligne in b["lignes"] if ligne["note"]]
        b["resultat"] = note.bilan(notes) if notes else None
    return list(par_jour.values())
