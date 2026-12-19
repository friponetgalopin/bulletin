import html

from app import editos, phrases, redaction


def r(g, j):
    return {"gagnes": g, "joues": j}


def test_serie():
    assert redaction.serie([r(0, 2), r(0, 2), r(0, 2), r(1, 2)]) == -3
    assert redaction.serie([r(2, 2), r(0, 0), r(1, 1), r(0, 2)]) == 2  # deux nuls ne cassent pas la série
    assert redaction.serie([r(1, 2), r(0, 2)]) == 0
    assert redaction.serie([]) == 0


def test_proces_verbal_nomme_la_minorite():
    pv = redaction.proces_verbal({"BTC": [-1] * 6, "ETH": [1, -1, -1, -1, -1, 1]})
    assert pv["decisions"][0] == "Bitcoin : baisse à l'unanimité."
    assert pv["decisions"][1] == "Ether : baisse, quatre voix contre deux ; la Pressée et la Sage en minorité."
    assert redaction.proces_verbal({"BTC": [1, 1, 1, -1, -1, -1], "ETH": [1] * 6})["decisions"][0].startswith(
        "Bitcoin : trois voix partout"
    )


def ligne(sym, valeur, reel, gagne):
    return {"symbole": sym, "veille": 100, "valeur": valeur, "reel": reel, "note": {"gagne": gagne}}


def _formes(cas, nom, rv, pv, reel):
    return [t.format(Nom=nom[0].upper() + nom[1:], nom=nom, rv=rv, pv=pv, reel=reel) for t in phrases.RECITS[cas]]


def test_hier_trois_recits():
    for jour in ("2026-12-19", "2026-12-20", "2026-12-21"):
        h = redaction.hier(jour, [ligne("BTC", 96, 102, False), ligne("ETH", 104, 101, False)], r(0, 2), 1.0, -3)
        assert h["titre"] in [t.format(n="trois", N="Trois") for t in phrases.TITRES_SERIE["defaites"]]
        assert any(f in h["recit"] for f in _formes("autre_sens", "le bitcoin", "+2,0\u00a0%", "−4,0\u00a0%", ""))
        assert any(f in h["recit"] for f in _formes("trop_court", "l'ether", "+1,0\u00a0%", "+4,0\u00a0%", ""))
        g = redaction.hier(jour, [ligne("BTC", 101, 101.5, True), ligne("ETH", 100, 103, None)], r(1, 1), 1.0, 0)
        assert g["titre"] in phrases.TITRES_HIER["1/1"] and g["sous_titre"] in phrases.SOUS_TITRES["1/1"]
        assert "+1,5\u00a0%" in g["recit"] and "+3,0\u00a0%" in g["recit"]


def test_avis_par_priorite():
    v = {"BTC": [-1] * 6, "ETH": [-1] * 6}
    titres = lambda cle: [a[0] for a in editos.AVIS[cle]]  # noqa: E731
    assert redaction.avis("2026-12-19", -3, v, None, None)["titre"] in titres("serie_defaites")
    partage = {"BTC": [1, 1, 1, -1, -1, -1], "ETH": [-1] * 6}
    assert redaction.avis("2026-12-19", 0, partage, None, None)["titre"] in titres("partage")
    place = {"valeur": 993, "garde": 812}
    for jour in ("2026-12-19", "2026-12-20", "2026-12-21"):
        assert "993" in " ".join(redaction.avis(jour, 0, v, {"niveau": 3, "semaine": 0.02}, place)["paras"])


def test_rotation_sans_repetition():
    vus = {
        redaction.avis(f"2027-01-{j:02d}", 0, {"BTC": [-1] * 6, "ETH": [-1] * 6}, None, None)["titre"]
        for j in (1, 2, 3)
    }
    assert len(vus) == 3


def test_toutes_les_phrases_se_remplissent():
    configs = [
        {"BTC": [-1] * 6, "ETH": [-1] * 6},
        {"BTC": [1] * 6, "ETH": [1, 1, 1, 1, -1, -1]},
        {"BTC": [1, 1, 1, -1, -1, -1], "ETH": [1, 1, 1, -1, -1, -1]},
        {"BTC": [1, 1, 1, 1, 1, -1], "ETH": [-1, -1, -1, -1, 1, 1]},
    ]
    for j in range(1, 13):
        jour = f"2027-01-{j:02d}"
        for v in configs:
            for s in (-4, 0, 3):
                paras = redaction.une(jour, v, {"BTC": 95, "ETH": 51}, {"BTC": 100, "ETH": 50}, 110, s)
                texte = html.unescape(" ".join(paras))
                assert "{" not in texte and "}" not in texte
                a = redaction.avis(jour, s, v, {"niveau": 5, "semaine": 0.04}, {"valeur": 900, "garde": 1000})
                assert "{" not in " ".join(a["paras"])


def test_carnet_prochain_anniversaire():
    assert (
        redaction.carnet("2026-12-19")
        == "Dans 15 jours, le 3 janvier, un anniversaire : en 2009, le premier bloc du bitcoin était miné."
    )
    assert redaction.carnet("2027-01-03") == "Il y a 18 ans jour pour jour, le premier bloc du bitcoin était miné."
    assert redaction.carnet("2026-12-16").startswith("Dans 18 jours")  # le N° 1 ne s'annonce pas le jour même


def test_chapo_et_une():
    assert redaction.chapo([-1] * 6, "Bulletin voit…").startswith("Six voix sur six pour la baisse.")
    paras = redaction.une(
        "2026-12-19",
        {"BTC": [-1] * 6, "ETH": [1, 1, 1, -1, -1, -1]},
        {"BTC": 95, "ETH": 50},
        {"BTC": 100, "ETH": 50},
        110,
        -2,
    )
    texte = html.unescape(" ".join(paras))
    assert "l'ether" in texte and "faute de majorité" in texte and "Paris, 2 h 30." in texte
    assert any(t.format(n="deux", N="Deux") in texte for t in phrases.SERIE["defaites"])
