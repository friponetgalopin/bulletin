import html

from app import redaction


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


def test_hier_trois_recits():
    h = redaction.hier(
        "2026-12-19",
        [ligne("BTC", 96, 102, False), ligne("ETH", 104, 101, False)],
        r(0, 2),
        1.0,
        -3,
    )
    assert h["titre"] == "Trois soirs, trois revers"
    assert "Le bitcoin est parti dans l'autre sens" in h["recit"]
    assert "L'ether a pris le bon chemin mais s'est arrêté en route" in h["recit"]
    g = redaction.hier("2026-12-19", [ligne("BTC", 101, 101.5, True), ligne("ETH", 100, 103, None)], r(1, 1), 1.0, 0)
    assert g["titre"] == "Un gagné, un nul" and g["sous_titre"] == "Un gagné, un nul."
    assert "plus près que « rien ne bouge »" in g["recit"] and "n'était pas parié" in g["recit"]


def test_avis_par_priorite():
    v = {"BTC": [-1] * 6, "ETH": [-1] * 6}
    assert redaction.avis(-3, v, None, None)["titre"] == "Ne touchez pas au conseil"
    assert (
        redaction.avis(0, {"BTC": [1, 1, 1, -1, -1, -1], "ETH": [-1] * 6}, None, None)["titre"] == "Le conseil se tait"
    )
    place = {"valeur": 993, "garde": 812}
    assert "993" in redaction.avis(0, v, {"niveau": 3, "semaine": 0.02}, place)["paras"][0]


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
        {"BTC": [-1] * 6, "ETH": [1, 1, 1, -1, -1, -1]}, {"BTC": 95, "ETH": 50}, {"BTC": 100, "ETH": 50}, 110, -2
    )
    texte = html.unescape(" ".join(paras))
    assert "trois voix contre trois pour l'ether" in texte and "faute de majorité" in texte
    assert "Deux soirs de suite" in texte
