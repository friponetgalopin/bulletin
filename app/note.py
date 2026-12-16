"""Barème de Bulletin (MODELE.md §7) : chaque pari est comparé à « rien ne bouge » (la clôture de la veille)."""


def noter(pari: float, veille: float, reel: float) -> dict:
    """Écarts en fraction du vrai prix (0.0124 = 1,24 %, ce qu'attend le filtre pct_fr de l'écran).
    gagne : True si le pari est plus près, False s'il est plus loin, None si égalité au centime."""
    ecart, naif = round(abs(pari - reel), 2), round(abs(veille - reel), 2)
    return {
        "ecart_pct": abs(pari - reel) / reel,
        "ecart_naif_pct": abs(veille - reel) / reel,
        "gagne": None if ecart == naif else ecart < naif,
    }


def bilan(notes: list[dict]) -> dict:
    """Paris gagnés sur paris joués ; une égalité n'est ni gagnée ni perdue, elle ne compte pas."""
    return {"gagnes": sum(n["gagne"] is True for n in notes), "joues": sum(n["gagne"] is not None for n in notes)}
