"""SQLite sans ORM : une connexion par requête, requêtes paramétrées, migrations additives."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from app import config

SCHEMA = """
CREATE TABLE IF NOT EXISTS settings (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

-- Clôture journalière (00:00 UTC, en USDT) d'un jour terminé ; source : archives publiques Binance.
CREATE TABLE IF NOT EXISTS prix (
    symbole TEXT NOT NULL,          -- BTC ou ETH
    jour    TEXT NOT NULL,          -- AAAA-MM-JJ (UTC)
    cloture REAL NOT NULL,
    PRIMARY KEY (symbole, jour)
);

-- Pari du site sur la clôture d'un jour, fait ce jour-là à partir des seuls jours terminés.
-- La note se calcule à l'affichage, avec la clôture réelle de `prix` (app/note.py).
CREATE TABLE IF NOT EXISTS paris (
    symbole    TEXT NOT NULL,       -- BTC ou ETH
    jour       TEXT NOT NULL,       -- AAAA-MM-JJ (UTC) dont la clôture est pariée
    valeur     REAL NOT NULL,       -- clôture pariée, en USDT
    veille     REAL NOT NULL,       -- clôture de la veille : le pari « rien ne bouge »
    version    TEXT NOT NULL,       -- version de la règle (app/regle.py)
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    PRIMARY KEY (symbole, jour)
);

-- Un numéro du journal par jour de pari : son titre est choisi une fois, le jour même (app/titres.py).
CREATE TABLE IF NOT EXISTS editions (
    jour  TEXT PRIMARY KEY,         -- AAAA-MM-JJ (UTC), le même que dans `paris`
    titre TEXT NOT NULL,
    taux  REAL NOT NULL             -- euros pour un dollar à la clôture de la veille : tous les montants du numéro
);

-- Budget fictif (règle de consigne, app/regle.py) : avoirs après les ordres du jour, passés à la clôture de la veille.
CREATE TABLE IF NOT EXISTS budget (
    jour   TEXT PRIMARY KEY,        -- AAAA-MM-JJ (UTC), le même que dans `paris`
    caisse REAL NOT NULL,           -- euros
    btc    REAL NOT NULL,           -- quantité de bitcoin
    eth    REAL NOT NULL,           -- quantité d'ether
    ordres TEXT NOT NULL            -- JSON : [{"action", "crypto", "montant" (euros)}], [] = rien
);
"""


def connect(chemin: Path | None = None) -> sqlite3.Connection:
    config.DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(chemin or config.DB_PATH, timeout=10, isolation_level=None)  # transactions explicites
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    conn.execute("PRAGMA busy_timeout=5000")
    conn.execute("PRAGMA synchronous=NORMAL")
    return conn


def get_db() -> Iterator[sqlite3.Connection]:
    """Dépendance FastAPI : conn=Depends(db.get_db)."""
    conn = connect()
    try:
        yield conn
    finally:
        conn.close()


@contextmanager
def transaction(conn: sqlite3.Connection) -> Iterator[sqlite3.Connection]:
    """Plusieurs écritures liées : with db.transaction(conn): ..."""
    conn.execute("BEGIN IMMEDIATE")
    try:
        yield conn
    except BaseException:
        conn.execute("ROLLBACK")
        raise
    conn.execute("COMMIT")


def columns(conn: sqlite3.Connection, table: str) -> set[str]:
    return {row["name"] for row in conn.execute(f"PRAGMA table_info({table})")}


def _migrate(conn: sqlite3.Connection) -> None:
    """Évolutions du schéma : uniquement ajouter (colonne absente, ligne absente). Jamais DROP ni RENAME.

    Exemple :
        if "photo" not in columns(conn, "item"):
            conn.execute("ALTER TABLE item ADD COLUMN photo TEXT")
    Chaque migration a son test dans tests/test_migration.py.
    """


def init() -> None:
    """Crée ou met à jour la base. Idempotent : lancé à chaque déploiement."""
    conn = connect()
    try:
        conn.executescript(SCHEMA)
        _migrate(conn)
    finally:
        conn.close()


def setting(conn: sqlite3.Connection, key: str, default: str | None = None) -> str | None:
    row = conn.execute("SELECT value FROM settings WHERE key = ?", (key,)).fetchone()
    return row["value"] if row else default


def set_setting(conn: sqlite3.Connection, key: str, value: str) -> None:
    conn.execute(
        "INSERT INTO settings(key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (key, value),
    )
