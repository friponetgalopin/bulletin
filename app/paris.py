"""Pari quotidien : le jour J, la règle parie la clôture de J en ne voyant que les jours terminés."""

import logging
import sqlite3
from datetime import date, timedelta

from app import db, prix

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
    log.info("paris : %d paris ajoutés pour le %s", cur.rowcount, jour)
    return cur.rowcount
