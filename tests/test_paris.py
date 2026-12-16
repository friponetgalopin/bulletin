from datetime import date
from types import SimpleNamespace

import pytest

from app import paris


@pytest.fixture
def regle(monkeypatch):
    """Règle factice : elle note ce qu'elle a vu et parie +1 %."""
    vu = []

    def parier(closes):
        vu.append({s: list(c) for s, c in closes.items()})
        return {s: c[-1] * 1.01 for s, c in closes.items()}

    fausse = SimpleNamespace(VERSION="test", parier=parier, vu=vu)
    monkeypatch.setitem(__import__("sys").modules, "app.regle", fausse)
    return fausse


def _prix(conn, jours):
    for i, jour in enumerate(jours):
        conn.execute("INSERT INTO prix VALUES ('BTC', ?, ?)", (jour, 100.0 + i))
        conn.execute("INSERT INTO prix VALUES ('ETH', ?, ?)", (jour, 10.0 + i))


def test_pari_du_jour_puis_rien_au_second_passage(conn, regle):
    _prix(conn, ["2026-12-14", "2026-12-15"])
    assert paris.parier_du_jour(conn, date(2026, 12, 16)) == 2
    assert paris.parier_du_jour(conn, date(2026, 12, 16)) == 0
    btc = conn.execute("SELECT * FROM paris WHERE symbole = 'BTC'").fetchone()
    assert (btc["jour"], btc["veille"], btc["valeur"], btc["version"]) == ("2026-12-16", 101.0, 101.0 * 1.01, "test")
    assert conn.execute("SELECT titre FROM editions WHERE jour = '2026-12-16'").fetchone()["titre"]


def test_la_regle_ne_voit_pas_le_futur(conn, regle):
    _prix(conn, ["2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17"])
    paris.parier_du_jour(conn, date(2026, 12, 16))
    assert regle.vu == [{"BTC": [100.0, 101.0], "ETH": [10.0, 11.0]}]


def test_pas_de_pari_sans_la_cloture_de_la_veille(conn, regle):
    _prix(conn, ["2026-12-13", "2026-12-14"])
    assert paris.parier_du_jour(conn, date(2026, 12, 16)) == 0
    assert regle.vu == []
