"""Clôtures journalières BTC, ETH et du taux euro-dollar : archives publiques de Binance, rangées dans `prix`."""

import json
import logging
import sqlite3
import urllib.request
from datetime import UTC, datetime

log = logging.getLogger(__name__)

SYMBOLES = ("BTC", "ETH")
API = "https://data-api.binance.vision/api/v3/klines"
DEBUT_MS = 1502928000000  # 17 août 2017, premier jour de BTCUSDT et ETHUSDT chez Binance
JOUR_MS = 86_400_000


def _telecharger(symbole: str, depuis_ms: int) -> list[list]:
    url = f"{API}?symbol={symbole}USDT&interval=1d&startTime={depuis_ms}&limit=1000"
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.loads(r.read())


def jours_termines(bougies: list[list], maintenant_ms: int) -> list[tuple[str, float]]:
    """(jour, clôture) des bougies dont la journée est finie : celle du jour en cours bouge encore."""
    return [
        (datetime.fromtimestamp(b[0] / 1000, UTC).date().isoformat(), float(b[4]))
        for b in bougies
        if b[6] < maintenant_ms  # b[6] = heure de fermeture de la bougie
    ]


def mettre_a_jour(conn: sqlite3.Connection) -> int:
    """Ajoute les jours manquants depuis le dernier jour connu. Idempotent. Renvoie le nombre de lignes ajoutées."""
    ajoutes = 0
    maintenant = int(datetime.now(UTC).timestamp() * 1000)
    for symbole in (*SYMBOLES, "EUR"):  # EUR : dollars pour un euro (paire EURUSDT, depuis janvier 2020)
        dernier = conn.execute("SELECT MAX(jour) FROM prix WHERE symbole = ?", (symbole,)).fetchone()[0]
        depuis = (
            DEBUT_MS
            if dernier is None
            else int(datetime.fromisoformat(dernier + "T00:00:00+00:00").timestamp() * 1000) + JOUR_MS
        )
        while depuis < maintenant:
            lignes = jours_termines(_telecharger(symbole, depuis), maintenant)
            if not lignes:
                break
            conn.executemany(
                "INSERT OR IGNORE INTO prix(symbole, jour, cloture) VALUES (?, ?, ?)",
                [(symbole, jour, cloture) for jour, cloture in lignes],
            )
            ajoutes += len(lignes)
            depuis = int(datetime.fromisoformat(lignes[-1][0] + "T00:00:00+00:00").timestamp() * 1000) + JOUR_MS
    log.info("prix : %d jours ajoutés", ajoutes)
    return ajoutes


def series(conn: sqlite3.Connection) -> tuple[list[str], dict[str, list[float]]]:
    """Jours communs aux deux cryptos, dans l'ordre, et leurs clôtures alignées."""
    rows = conn.execute(
        "SELECT a.jour, a.cloture AS btc, b.cloture AS eth FROM prix a JOIN prix b ON a.jour = b.jour "
        "AND b.symbole = 'ETH' WHERE a.symbole = 'BTC' ORDER BY a.jour"
    ).fetchall()
    return [r["jour"] for r in rows], {"BTC": [r["btc"] for r in rows], "ETH": [r["eth"] for r in rows]}


def taux(conn: sqlite3.Connection, jour: str) -> float | None:
    """Euros pour un dollar à la clôture de `jour` (ou du dernier jour connu avant), None si aucun taux."""
    r = conn.execute("SELECT cloture FROM prix WHERE symbole = 'EUR' AND jour <= ? ORDER BY jour DESC", (jour,))
    row = r.fetchone()
    return 1 / row["cloture"] if row else None
