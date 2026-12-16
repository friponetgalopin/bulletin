from app import journal, titres


def test_situation_suit_le_bitcoin_sauf_desaccord():
    assert titres.situation({"BTC": -0.014, "ETH": -0.01}) == "baisse"
    assert titres.situation({"BTC": 0.05, "ETH": 0.0}) == "forte_hausse"
    assert titres.situation({"BTC": 0.001, "ETH": 0.02}) == "stable"
    assert titres.situation({"BTC": 0.01, "ETH": -0.01}) == "divergent"


def test_le_titre_utilise_il_y_a_le_plus_longtemps():
    b = titres.TITRES["baisse"]
    baisse = {"BTC": -0.01, "ETH": -0.01}
    assert titres.choisir("2026-12-16", baisse, b[:-1]) == b[-1]  # jamais utilisé
    assert titres.choisir("2026-12-16", baisse, [b[1], b[2], b[3], b[4], b[0]]) == b[0]


def test_chapeau():
    assert titres.chapeau(44306, 43705) == "Bulletin voit le bitcoin perdre 600\u00a0$ d'ici minuit."
    assert titres.chapeau(100, 100.2).startswith("Bulletin voit le bitcoin finir")


def test_meteo():
    calme = [100.0 * (1.02 if i % 2 else 1 / 1.02) ** 1 for i in range(400)]
    agite = calme[:-7] + [100.0 * (1.08 if i % 2 else 1 / 1.08) for i in range(7)]
    assert journal.meteo(calme)["niveau"] == 3
    assert journal.meteo(agite)["niveau"] == 5
    assert journal.meteo(calme[:30]) is None
