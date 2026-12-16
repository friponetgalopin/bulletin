from app import journal, titres

BAISSE = {"variations": {"BTC": -0.01, "ETH": -0.01}, "numero": 7}


def test_prono_suit_le_bitcoin_sauf_desaccord():
    assert titres.prono({"BTC": -0.014, "ETH": -0.01}) == "baisse"
    assert titres.prono({"BTC": 0.05, "ETH": 0.0}) == "forte_hausse"
    assert titres.prono({"BTC": 0.001, "ETH": 0.02}) == "stable"
    assert titres.prono({"BTC": 0.01, "ETH": -0.01}) == "divergent"


def test_seuil_rond():
    assert titres.seuil(40200, 39800) == ("seuil_baisse", 40000)
    assert titres.seuil(49900, 50100) == ("seuil_hausse", 50000)
    assert titres.seuil(45200, 44800) is None


def test_les_situations_rares_passent_avant_le_prono():
    assert titres.situation("2026-12-16", {**BAISSE, "numero": 1}) == "premier"
    assert titres.situation("2026-12-16", {**BAISSE, "seuil": ("seuil_baisse", 40000)}) == "seuil_baisse"
    assert titres.situation("2026-12-16", {**BAISSE, "serie": -3}) == "serie_perdante"
    assert titres.situation("2026-12-16", {**BAISSE, "serie": 2}) == "baisse"
    # un jour sur trois seulement : sur 60 jours, ni toujours ni jamais
    jours = [f"2027-01-{d:02d}" for d in range(1, 31)] + [f"2027-03-{d:02d}" for d in range(1, 31)]
    vus = [titres.situation(j, {**BAISSE, "dimanche": True}) for j in jours]
    assert 0 < vus.count("dimanche") < 60


def test_titre_avec_chiffres():
    c = {**BAISSE, "seuil": ("seuil_baisse", 40000)}
    assert "40 000" in titres.choisir("2026-12-16", c, [])
    assert titres.choisir("2026-12-16", {**BAISSE, "numero": 100}, []).count("100") == 1


def test_le_titre_utilise_il_y_a_le_plus_longtemps():
    b = titres.TITRES["baisse"]
    assert titres.choisir("2026-12-16", BAISSE, b[:-1]) == b[-1]  # jamais utilisé
    assert titres.choisir("2026-12-16", BAISSE, b[1:] + b[:1]) == b[0]


def test_chapeau():
    assert titres.chapeau(44306, 43705) == "Bulletin voit le bitcoin perdre 600 € d'ici minuit."
    assert titres.chapeau(100, 100.2).startswith("Bulletin voit le bitcoin finir")


def test_meteo():
    calme = [100.0 * (1.02 if i % 2 else 1 / 1.02) ** 1 for i in range(400)]
    agite = calme[:-7] + [100.0 * (1.08 if i % 2 else 1 / 1.08) for i in range(7)]
    assert journal.meteo(calme)["niveau"] == 3
    assert journal.meteo(agite)["niveau"] == 5
    assert journal.meteo(calme[:30]) is None
