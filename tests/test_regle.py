import importlib
import sys

import pytest

import app


@pytest.fixture
def regle():
    # import au moment du test puis retiré : test_paris remplace app.regle par une règle factice
    yield importlib.import_module("app.regle")
    sys.modules.pop("app.regle", None)
    vars(app).pop("regle", None)


def _serie(n, depart=100.0, pas=0.01):
    """Clôtures en zigzag montant : +2 %, −1 %, +2 %… (σ non nulle)."""
    c = [depart]
    for i in range(n - 1):
        c.append(c[-1] * (1 + (2 * pas if i % 2 == 0 else -pas)))
    return c


def test_tout_monte_cinq_voix_pour_la_hausse(regle):
    closes = {"BTC": _serie(400), "ETH": _serie(400, 10.0)}
    assert regle.voix(closes, "BTC") == [1, 1, 1, 1, 1]
    paris = regle.parier(closes)
    assert paris["BTC"] == pytest.approx(closes["BTC"][-1] * (1 + regle.volatilite(closes["BTC"])))


def test_l_eth_suit_la_semaine_du_btc(regle):
    btc = _serie(400)
    eth = list(reversed(_serie(400, 10.0)))  # l'ETH ne fait que baisser
    btc[-8] = btc[-1] * 2  # le BTC a baissé sur la semaine
    assert regle.voix({"BTC": btc, "ETH": eth}, "ETH") == [-1, -1, -1, -1, -1]
    btc[-8] = btc[-1] / 2  # le BTC a monté sur la semaine
    assert regle.voix({"BTC": btc, "ETH": eth}, "ETH") == [1, -1, -1, -1, -1]


def test_vote_partage_pari_plus_prudent(regle):
    c = _serie(400)
    c[-31] = c[-1] * 2  # baisse sur 30 jours
    c[-366] = c[-1] * 2  # baisse sur un an
    closes = {"BTC": c, "ETH": _serie(400, 10.0)}
    assert sum(regle.voix(closes, "BTC")) == 1  # 3 contre 2
    assert regle.parier(closes)["BTC"] == pytest.approx(c[-1] * (1 + 0.2 * regle.volatilite(c)))


def test_ne_regarde_pas_le_futur(regle):
    c = _serie(500)
    passe = {"BTC": c[:400], "ETH": c[:400]}
    avant = regle.parier(passe)
    c[400:] = [x * 10 for x in c[400:]]
    assert regle.parier({"BTC": c[:400], "ETH": c[:400]}) == avant


def test_jamais_rien_ne_bouge(regle):
    c = _serie(400)
    assert regle.parier({"BTC": c, "ETH": c})["BTC"] != c[-1]


def test_historique_trop_court(regle):
    with pytest.raises(ValueError):
        regle.parier({"BTC": _serie(365), "ETH": _serie(365)})
