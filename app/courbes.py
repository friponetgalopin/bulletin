"""Points SVG des courbes du journal (rubrique « Les courbes ») : calculés ici, dessinés par le gabarit."""

LARGEUR, HAUTEUR, MARGE = 360, 160, 10


def _echelle(valeurs: list[float], n: int):
    """Fonctions x(i) pour i de 0 à n et y(v) qui cadrent `valeurs` dans le dessin."""
    lo, hi = min(valeurs), max(valeurs)
    x = lambda i: round(MARGE + i * (LARGEUR - 2 * MARGE) / max(1, n), 1)  # noqa: E731
    y = lambda v: round(HAUTEUR - MARGE - (v - lo) / ((hi - lo) or 1) * (HAUTEUR - 2 * MARGE), 1)  # noqa: E731
    return x, y


def prix(jours: list[str], closes: list[float], paris: dict[str, float], pari: float, taux: float) -> dict | None:
    """Les clôtures des `jours` (jusqu'à la veille), les paris passés sur ces jours et le pari du jour, en euros.

    paris : {jour: valeur pariée en dollars}. Le pari du jour est placé un cran à droite de la dernière clôture.
    """
    if len(closes) < 2:
        return None
    eur = [c * taux for c in closes]
    passes = [(i, paris[j] * taux) for i, j in enumerate(jours) if j in paris]
    x, y = _echelle([*eur, pari * taux, *(v for _, v in passes)], len(eur))
    return {
        "largeur": LARGEUR,
        "hauteur": HAUTEUR,
        "points": " ".join(f"{x(i)},{y(v)}" for i, v in enumerate(eur)),
        "paris": [(x(i), y(v)) for i, v in passes],
        "dernier": (x(len(eur) - 1), y(eur[-1])),
        "pari": (x(len(eur)), y(pari * taux)),
        "haut": max(eur),
        "bas": min(eur),
    }


def budget(valeurs: list[float], garde: list[float]) -> dict | None:
    """Deux courbes sur la même échelle : le budget de Bulletin et le même départ acheté puis gardé."""
    if len(valeurs) < 2:
        return None
    x, y = _echelle([*valeurs, *garde], len(valeurs) - 1)
    return {
        "largeur": LARGEUR,
        "hauteur": HAUTEUR,
        "bulletin": " ".join(f"{x(i)},{y(v)}" for i, v in enumerate(valeurs)),
        "garde": " ".join(f"{x(i)},{y(v)}" for i, v in enumerate(garde)),
        "fin_bulletin": (x(len(valeurs) - 1), y(valeurs[-1])),
        "fin_garde": (x(len(garde) - 1), y(garde[-1])),
    }
