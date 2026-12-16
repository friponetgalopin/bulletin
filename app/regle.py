"""Règle du pari de Bulletin, version 1 : un vote de 5 voix, à poids égal, pour chaque crypto (MODELE.md §7).

Chaque voix dit hausse (+1) ou baisse (−1). Le pari décale la dernière clôture de (moyenne des votes) × σ, où σ
est l'écart type des variations quotidiennes des 30 derniers jours. Rien n'a été réglé sur le passé.
"""

from statistics import fmean, stdev

VERSION = "1"
GELEE_LE = "2026-12-16"
HISTORIQUE_MIN = 366  # la voix la plus longue compare au prix d'il y a 365 jours


def _signe(x: float) -> int:
    return 1 if x > 0 else -1  # une voix ne s'abstient pas : 0 compte comme baisse (cas quasi impossible)


def _variation(c: list[float], jours: int) -> float:
    return c[-1] / c[-1 - jours] - 1


def volatilite(c: list[float]) -> float:
    """σ : écart type des 30 dernières variations quotidiennes (31 clôtures)."""
    return stdev(b / a - 1 for a, b in zip(c[-31:-1], c[-30:], strict=True))


def voix(closes: dict[str, list[float]], symbole: str) -> list[int]:
    """Les 5 votes, dans l'ordre : semaine (celle du BTC, aussi pour l'ETH), 30 jours, moyenne 50 j, moyenne 200 j,
    365 jours."""
    c = closes[symbole]
    if min(len(closes["BTC"]), len(c)) < HISTORIQUE_MIN:
        raise ValueError(f"il faut au moins {HISTORIQUE_MIN} clôtures")
    return [
        _signe(_variation(closes["BTC"], 7)),  # momentum à la semaine : fort sur BTC, faible sur ETH (Liu-Tsyvinski)
        _signe(_variation(c, 30)),
        _signe(c[-1] - fmean(c[-50:])),
        _signe(c[-1] - fmean(c[-200:])),
        _signe(_variation(c, 365)),
    ]


def parier(closes: dict[str, list[float]]) -> dict[str, float]:
    """Clôtures des jours terminés, de la plus ancienne à la plus récente → valeur pariée pour la prochaine clôture."""
    return {s: closes[s][-1] * (1 + fmean(voix(closes, s)) * volatilite(closes[s])) for s in ("BTC", "ETH")}
