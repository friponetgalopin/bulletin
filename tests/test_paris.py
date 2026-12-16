import sys
from datetime import date
from types import SimpleNamespace

import pytest

import app
from app import paris


@pytest.fixture
def regle(monkeypatch):
    """Règle factice : elle note ce qu'elle a vu et parie +1 %."""
    vu = []

    def parier(closes):
        vu.append({s: list(c) for s, c in closes.items()})
        return {s: c[-1] * 1.01 for s, c in closes.items()}

    def consigne(closes, avoirs, taux):
        return [{"action": "acheter", "crypto": "BTC", "montant": 100.0}] if avoirs["caisse"] >= 100 else []

    def appliquer(avoirs, ordres, prix):
        a = dict(avoirs)
        for o in ordres:
            a["caisse"] -= o["montant"]
            a[o["crypto"]] += o["montant"] / prix[o["crypto"]]
        return a

    fausse = SimpleNamespace(
        VERSION="test", BUDGET_DEPART=1000.0, parier=parier, consigne=consigne, appliquer=appliquer, vu=vu
    )
    # sys.modules pour `from app import regle` quand le module n'est pas encore chargé, l'attribut sinon
    monkeypatch.setitem(sys.modules, "app.regle", fausse)
    monkeypatch.setattr(app, "regle", fausse, raising=False)
    return fausse


def _prix(conn, jours):
    for i, jour in enumerate(jours):
        conn.execute("INSERT INTO prix VALUES ('BTC', ?, ?)", (jour, 100.0 + i))
        conn.execute("INSERT INTO prix VALUES ('ETH', ?, ?)", (jour, 10.0 + i))
        conn.execute("INSERT INTO prix VALUES ('EUR', ?, 1.25)", (jour,))  # 1 € = 1,25 $ : 0,8 € le dollar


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


def test_budget_en_euros_au_taux_de_la_veille(conn, regle):
    _prix(conn, ["2026-12-14", "2026-12-15", "2026-12-16"])
    paris.parier_du_jour(conn, date(2026, 12, 16))
    paris.parier_du_jour(conn, date(2026, 12, 17))
    assert conn.execute("SELECT taux FROM editions WHERE jour = '2026-12-16'").fetchone()["taux"] == 0.8
    b = [dict(r) for r in conn.execute("SELECT jour, caisse, btc FROM budget ORDER BY jour")]
    # 100 € de bitcoin à 101 $ × 0,8, puis encore 100 € à 102 $ × 0,8, les avoirs de la veille reportés
    assert (b[0]["jour"], b[0]["caisse"], b[0]["btc"]) == ("2026-12-16", 900.0, pytest.approx(100 / 80.8))
    assert (b[1]["caisse"], b[1]["btc"]) == (800.0, pytest.approx(100 / 80.8 + 100 / 81.6))


def test_pas_de_pari_sans_taux(conn, regle):
    _prix(conn, ["2026-12-14", "2026-12-15"])
    conn.execute("DELETE FROM prix WHERE symbole = 'EUR'")
    assert paris.parier_du_jour(conn, date(2026, 12, 16)) == 0
