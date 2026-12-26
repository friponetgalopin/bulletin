"""Règle de Bulletin, version 2 : un vote de 6 voix, à poids égal, pour chaque crypto (MODELE.md §7).

Chaque voix dit hausse (+1) ou baisse (−1). Le pari décale la dernière clôture de (moyenne des votes) × σ, où σ
est l'écart type des variations quotidiennes des 30 derniers jours ; à 3 contre 3, le pari est la dernière clôture
(« ça ne bougera pas »). La consigne place dans chaque crypto la part
de sa moitié du budget égale à la part des voix pour la hausse. Rien n'a été réglé sur le passé.

Version 3 (26 décembre 2026) : le pari ne change pas ; la consigne n'agit que si la part placée s'écarte de sa
cible d'au moins une demi-voix (1/12 de la moitié), au lieu de tout écart d'au moins 1 €.
"""

from statistics import fmean, stdev

VERSION = "3"  # « 1 » : 5 voix, N° 1 du 16 décembre 2026 ; « 2 » : ordres dès 1 €, jusqu'au 26 décembre
GELEE_LE = "2026-12-16"
BUDGET_DEPART = 1000.0  # euros, en caisse au départ
ORDRE_MIN = 1.0  # euro : en dessous, même une sortie complète ne passe pas d'ordre
HISTORIQUE_MIN = 366  # la voix la plus longue compare au prix d'il y a 365 jours


def _signe(x: float) -> int:
    return 1 if x > 0 else -1  # une voix ne s'abstient pas : 0 compte comme baisse (cas quasi impossible)


def _variation(c: list[float], jours: int) -> float:
    return c[-1] / c[-1 - jours] - 1


def volatilite(c: list[float]) -> float:
    """σ : écart type des 30 dernières variations quotidiennes (31 clôtures)."""
    return stdev(b / a - 1 for a, b in zip(c[-31:-1], c[-30:], strict=True))


def voix(closes: dict[str, list[float]], symbole: str) -> list[int]:
    """Les 6 votes, dans l'ordre : semaine (celle du BTC, aussi pour l'ETH), 30 jours, 90 jours, moyenne 50 j,
    moyenne 200 j, 365 jours."""
    c = closes[symbole]
    if min(len(closes["BTC"]), len(c)) < HISTORIQUE_MIN:
        raise ValueError(f"il faut au moins {HISTORIQUE_MIN} clôtures")
    return [
        _signe(_variation(closes["BTC"], 7)),  # momentum à la semaine : fort sur BTC, faible sur ETH (Liu-Tsyvinski)
        _signe(_variation(c, 30)),
        _signe(_variation(c, 90)),  # tendance de 1 à 12 mois (Moskowitz, Ooi et Pedersen)
        _signe(c[-1] - fmean(c[-50:])),
        _signe(c[-1] - fmean(c[-200:])),
        _signe(_variation(c, 365)),
    ]


def parier(closes: dict[str, list[float]]) -> dict[str, float]:
    """Clôtures des jours terminés, de la plus ancienne à la plus récente → valeur pariée pour la prochaine clôture."""
    return {s: closes[s][-1] * (1 + fmean(voix(closes, s)) * volatilite(closes[s])) for s in ("BTC", "ETH")}


def consigne(closes: dict[str, list[float]], avoirs: dict[str, float], taux: float = 1.0) -> list[dict]:
    """avoirs = {"caisse": euros, "BTC": quantité, "ETH": quantité} ; taux = euros pour un dollar le jour de la
    dernière clôture (le vote reste calculé en dollars). Renvoie les ordres du jour, ventes d'abord, au plus un par
    crypto : [{"action": "acheter" | "vendre", "crypto": "BTC", "montant": 42.1}] (en euros) ; [] = rien.
    Pas d'ordre sous une demi-voix d'écart, sauf pour sortir entièrement quand toutes les voix disent baisse."""
    prix = {s: closes[s][-1] * taux for s in ("BTC", "ETH")}
    moitie = (avoirs["caisse"] + sum(avoirs[s] * prix[s] for s in prix)) / 2
    ordres = []
    for s in prix:
        detenu = avoirs[s] * prix[s]
        cible = moitie * (sum(voix(closes, s)) + 6) / 12  # voix pour la hausse ÷ 6
        ecart = round(cible - detenu, 2)
        seuil = ORDRE_MIN if cible == 0 else moitie / 12  # une demi-voix : les prix seuls ne font plus d'ordre
        if ecart >= seuil:
            ordres.append({"action": "acheter", "crypto": s, "montant": ecart})
        elif ecart <= -seuil:
            ordres.append({"action": "vendre", "crypto": s, "montant": min(-ecart, round(detenu, 2))})
    return sorted(ordres, key=lambda o: o["action"] == "acheter")


def appliquer(avoirs: dict[str, float], ordres: list[dict], prix: dict[str, float], frais: float = 0.0) -> dict:
    """Avoirs après les ordres, aux prix donnés en euros. frais : part prise sur ce qu'on reçoit (0.0099 SwissBorg)."""
    a = dict(avoirs)
    for o in ordres:
        s = o["crypto"]
        if o["action"] == "vendre":
            quantite = min(o["montant"] / prix[s], a[s])  # jamais plus que ce qu'on a
            a[s] -= quantite
            a["caisse"] += quantite * prix[s] * (1 - frais)
        else:
            montant = min(o["montant"], a["caisse"])
            a["caisse"] -= montant
            a[s] += montant / prix[s] * (1 - frais)
    return a
