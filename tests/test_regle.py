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


def test_tout_monte_six_voix_pour_la_hausse(regle):
    closes = {"BTC": _serie(400), "ETH": _serie(400, 10.0)}
    assert regle.voix(closes, "BTC") == [1, 1, 1, 1, 1, 1]
    paris = regle.parier(closes)
    assert paris["BTC"] == pytest.approx(closes["BTC"][-1] * (1 + regle.volatilite(closes["BTC"])))


def test_l_eth_suit_la_semaine_du_btc(regle):
    btc = _serie(400)
    eth = list(reversed(_serie(400, 10.0)))  # l'ETH ne fait que baisser
    btc[-8] = btc[-1] * 2  # le BTC a baissé sur la semaine
    assert regle.voix({"BTC": btc, "ETH": eth}, "ETH") == [-1, -1, -1, -1, -1, -1]
    btc[-8] = btc[-1] / 2  # le BTC a monté sur la semaine
    assert regle.voix({"BTC": btc, "ETH": eth}, "ETH") == [1, -1, -1, -1, -1, -1]


def test_vote_partage_pari_plus_prudent(regle):
    c = _serie(400)
    c[-31] = c[-1] * 2  # baisse sur 30 jours
    c[-366] = c[-1] * 2  # baisse sur un an
    closes = {"BTC": c, "ETH": _serie(400, 10.0)}
    assert sum(regle.voix(closes, "BTC")) == 2  # 4 contre 2
    assert regle.parier(closes)["BTC"] == pytest.approx(c[-1] * (1 + regle.volatilite(c) / 3))


def test_ne_regarde_pas_le_futur(regle):
    c = _serie(500)
    passe = {"BTC": c[:400], "ETH": c[:400]}
    avant = regle.parier(passe)
    c[400:] = [x * 10 for x in c[400:]]
    assert regle.parier({"BTC": c[:400], "ETH": c[:400]}) == avant


def test_trois_contre_trois_ca_ne_bougera_pas(regle):
    c = _serie(400)
    c[-31] = c[-91] = c[-366] = c[-1] * 2  # baisse sur 30 jours, 90 jours et un an
    closes = {"BTC": c, "ETH": _serie(400, 10.0)}
    assert sum(regle.voix(closes, "BTC")) == 0
    assert regle.parier(closes)["BTC"] == c[-1]


def test_historique_trop_court(regle):
    with pytest.raises(ValueError):
        regle.parier({"BTC": _serie(365), "ETH": _serie(365)})


def _depart():
    return {"caisse": 1000.0, "BTC": 0.0, "ETH": 0.0}


def test_consigne_premier_jour_tout_monte(regle):
    closes = {"BTC": _serie(400), "ETH": _serie(400, 10.0)}
    ordres = regle.consigne(closes, _depart())
    assert ordres == [
        {"action": "acheter", "crypto": "BTC", "montant": 500.0},
        {"action": "acheter", "crypto": "ETH", "montant": 500.0},
    ]


def test_consigne_trois_contre_trois_cible_50_pct(regle):
    c = _serie(400)
    c[-31] = c[-91] = c[-366] = c[-1] * 2  # BTC : 3 voix contre 3
    closes = {"BTC": c, "ETH": _serie(400, 10.0)}
    btc = [o for o in regle.consigne(closes, _depart()) if o["crypto"] == "BTC"]
    assert btc == [{"action": "acheter", "crypto": "BTC", "montant": 250.0}]


def test_consigne_vend_d_abord_et_jamais_plus_que_les_avoirs(regle):
    baisse = list(reversed(_serie(400)))  # tout baisse : cible 0 %
    closes = {"BTC": baisse, "ETH": _serie(400, 10.0)}
    avoirs = {"caisse": 0.0, "BTC": 1000.0 / baisse[-1], "ETH": 0.0}
    ordres = regle.consigne(closes, avoirs)
    assert ordres[0]["action"] == "vendre"
    assert ordres[0]["montant"] == pytest.approx(1000.0)
    apres = regle.appliquer(avoirs, ordres, {"BTC": baisse[-1], "ETH": closes["ETH"][-1]})
    assert apres["BTC"] == pytest.approx(0.0) and apres["BTC"] >= 0 and apres["caisse"] >= 0


def test_consigne_rien_sous_une_demi_voix(regle):
    closes = {"BTC": _serie(400), "ETH": _serie(400, 10.0)}  # tout monte : cible 500 € chacune
    p = {s: c[-1] for s, c in closes.items()}
    avoirs = {"caisse": 80.0, "BTC": 460.0 / p["BTC"], "ETH": 460.0 / p["ETH"]}  # 40 € d'écart < 1 000 / 24
    assert regle.consigne(closes, avoirs) == []
    avoirs = {"caisse": 90.0, "BTC": 455.0 / p["BTC"], "ETH": 455.0 / p["ETH"]}  # 45 € d'écart ≥ 41,67 €
    assert [o["montant"] for o in regle.consigne(closes, avoirs)] == [45.0, 45.0]


def test_consigne_sortie_complete_meme_petite(regle):
    baisse = list(reversed(_serie(400)))  # tout baisse : cible 0 %
    closes = {"BTC": baisse, "ETH": baisse}
    avoirs = {"caisse": 980.0, "BTC": 20.0 / baisse[-1], "ETH": 0.5 / baisse[-1]}
    assert regle.consigne(closes, avoirs) == [{"action": "vendre", "crypto": "BTC", "montant": 20.0}]


def test_appliquer_avec_et_sans_frais(regle):
    ordres = [{"action": "acheter", "crypto": "BTC", "montant": 100.0}]
    assert regle.appliquer(_depart(), ordres, {"BTC": 50.0})["BTC"] == pytest.approx(2.0)
    avec = regle.appliquer(_depart(), ordres, {"BTC": 50.0}, frais=0.0099)
    assert avec == {"caisse": 900.0, "BTC": pytest.approx(2.0 * 0.9901), "ETH": 0.0}
    trop = [{"action": "vendre", "crypto": "BTC", "montant": 500.0}]
    assert regle.appliquer({"caisse": 0.0, "BTC": 1.0, "ETH": 0.0}, trop, {"BTC": 50.0}) == {
        "caisse": 50.0,
        "BTC": 0.0,
        "ETH": 0.0,
    }


def test_consigne_convertit_en_euros(regle):
    closes = {"BTC": _serie(400), "ETH": _serie(400, 10.0)}
    p = {s: c[-1] for s, c in closes.items()}
    avoirs = {"caisse": 0.0, "BTC": 500 / p["BTC"], "ETH": 500 / p["ETH"]}  # 1 000 $, tout investi
    assert regle.consigne(closes, avoirs) == []
    assert regle.consigne(closes, avoirs, taux=0.5) == []  # 500 € : toujours tout investi, rien à faire
    assert regle.consigne(closes, {**avoirs, "caisse": 100.0}, taux=0.5) == [
        {"action": "acheter", "crypto": "BTC", "montant": 50.0},
        {"action": "acheter", "crypto": "ETH", "montant": 50.0},
    ]
