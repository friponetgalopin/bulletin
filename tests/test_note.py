import pytest

from app.note import bilan, noter


def test_plus_pres_que_la_veille_gagne():
    n = noter(pari=102.0, veille=100.0, reel=101.5)
    assert n["gagne"] is True
    assert n["ecart_pct"] == pytest.approx(0.5 / 101.5)
    assert n["ecart_naif_pct"] == pytest.approx(1.5 / 101.5)


def test_mauvais_sens_perd():
    assert noter(pari=102.0, veille=100.0, reel=99.0)["gagne"] is False


def test_bon_sens_mais_trop_peu_bouge_perd():
    assert noter(pari=104.0, veille=100.0, reel=101.0)["gagne"] is False


def test_egalite_au_centime():
    assert noter(pari=102.0, veille=100.0, reel=101.0)["gagne"] is None
    assert noter(pari=102.004, veille=100.0, reel=101.0)["gagne"] is None
    assert noter(pari=102.02, veille=100.0, reel=101.0)["gagne"] is False


def test_bilan_ne_compte_pas_les_egalites():
    notes = [{"gagne": True}, {"gagne": False}, {"gagne": None}, {"gagne": True}]
    assert bilan(notes) == {"gagnes": 2, "joues": 3}
    assert bilan([]) == {"gagnes": 0, "joues": 0}
