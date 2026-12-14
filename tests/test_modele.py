"""Règles et simulation : frais, absence de regard vers le futur, comptage des ordres."""

import pytest

from app import modele, prix
from app.modele import Regle


def _closes(btc, eth=None):
    return {"BTC": list(btc), "ETH": list(eth if eth is not None else btc)}


def test_reference_paie_un_seul_achat():
    cl = _closes([100, 110, 121])
    res = modele.simuler(Regle("R0", "R0"), cl, 0, 2)
    assert res.changements == 1
    assert res.frais == pytest.approx(0.0099)
    assert res.final == pytest.approx((1 - 0.0099) * 1.21)


def test_tendance_suit_la_moyenne_avec_bande():
    regle = Regle("R1", "R1", n=3, bande=0.05)
    etats = modele.haussier(regle, [10, 10, 10, 11, 10.2, 9])
    # MM3 : -, -, 10, 10.33, 10.4, 10.07 ; 10.2 est dans la bande de 10.4 : on garde l'état de la veille
    assert etats == [None, None, False, True, True, False]


def test_momentum_ne_regarde_pas_le_futur():
    regle = Regle("R2", "R2", semaines=1)
    cl = [1.0] * 7 + [2.0, 0.5]
    etats = modele.haussier(regle, cl)
    assert etats[:7] == [None] * 7 and etats[7] is True and etats[8] is False
    # changer le dernier prix ne change aucun état passé
    assert modele.haussier(regle, cl[:-1] + [9.0])[:8] == etats[:8]


def test_echange_compte_un_seul_ordre():
    # R3 sur 1 semaine : BTC meilleur au jour 7, ETH meilleur au jour 8 → un échange, frais sur le montant échangé
    btc = [1.0] * 7 + [2.0, 2.0]
    eth = [1.0] * 7 + [1.5, 4.0]
    res = modele.simuler(Regle("R3", "R3", semaines=1), _closes(btc, eth), 7, 8)
    assert res.changements == 2
    assert res.final == pytest.approx((1 - 0.0099) ** 2)


def test_pire_chute():
    res = modele.Resultat([1.0, 2.0, 1.0, 1.5], 0, 0.0)
    assert res.pire_chute == pytest.approx(-0.5)


def test_score_intervalle():
    assert modele.score_intervalle(-0.02, 0.02, 0.0) == pytest.approx(0.04)
    assert modele.score_intervalle(-0.02, 0.02, 0.03) == pytest.approx(0.04 + 10 * 0.01)


def test_seuls_les_jours_termines_sont_gardes():
    bougies = [
        [1502928000000, "0", "0", "0", "4285.08", "0", 1503014399999],
        [1503014400000, "0", "0", "0", "1", "0", 9e15],
    ]
    assert prix.jours_termines(bougies, 1503100000000) == [("2017-08-17", 4285.08)]
