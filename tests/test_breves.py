from app import breves


def _jours(n, debut="2025-01-01"):
    from datetime import date, timedelta

    d = date.fromisoformat(debut)
    return [(d + timedelta(days=i)).isoformat() for i in range(n)]


def test_moyenne_200_compte_les_jours_du_meme_cote():
    jours = _jours(260)
    btc = [100.0] * 250 + [90.0] * 10  # dix derniers jours sous la moyenne
    assert (
        breves.moyenne_200(jours, btc, btc, {})
        == "Le bitcoin reste sous sa moyenne des 200 derniers jours depuis 10 jours."
    )


def test_plus_forte_baisse_du_mois_et_rien_si_aucune_baisse():
    jours = _jours(40)
    btc = [100.0 + i for i in range(40)]
    assert breves.baisse_du_mois(jours, btc, btc, {}) is None
    btc[35] = 80.0
    assert breves.baisse_du_mois(jours, btc, btc, {}).startswith("Plus forte baisse du mois pour le bitcoin : −")


def test_trois_breves_au_plus_et_rien_sans_la_veille():
    jours = _jours(400)
    closes = {"BTC": [100.0 + (i % 7) for i in range(400)], "ETH": [5.0 + (i % 3) for i in range(400)]}
    eur = dict.fromkeys(jours, 1.25)
    assert len(breves.du_jour(jours[-1], jours, closes, eur)) <= 3
    assert breves.du_jour("2030-01-01", jours, closes, eur) == []
