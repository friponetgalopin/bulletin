"""Points SVG des courbes du journal, dessinées « à la gravure » : calculés ici, dessinés par le gabarit."""

LARGEUR, HAUTEUR, MARGE = 360, 160, 10


def _echelle(valeurs: list[float], n: int, largeur: int = LARGEUR):
    """Fonctions x(i) pour i de 0 à n et y(v) qui cadrent `valeurs` dans le dessin."""
    lo, hi = min(valeurs), max(valeurs)
    x = lambda i: round(MARGE + i * (largeur - 2 * MARGE) / max(1, n), 1)  # noqa: E731
    y = lambda v: round(HAUTEUR - MARGE - (v - lo) / ((hi - lo) or 1) * (HAUTEUR - 2 * MARGE), 1)  # noqa: E731
    return x, y


def _aire(points: str, x0: float, x1: float) -> str:
    """La surface sous une courbe, fermée sur le bas du dessin : elle reçoit les hachures."""
    return f"{x0},{HAUTEUR - MARGE} {points} {x1},{HAUTEUR - MARGE}"


def prix(jours: list[str], closes: list[float], paris: dict[str, float], pari: float, taux: float) -> dict | None:
    """Les clôtures des `jours` (jusqu'à la veille), les paris passés sur ces jours et le pari du jour, en euros.

    paris : {jour: valeur pariée en dollars}. Le pari du jour est placé un cran à droite de la dernière clôture.
    """
    if len(closes) < 2:
        return None
    eur = [c * taux for c in closes]
    passes = [(i, paris[j] * taux) for i, j in enumerate(jours) if j in paris]
    x, y = _echelle([*eur, pari * taux, *(v for _, v in passes)], len(eur))
    points = " ".join(f"{x(i)},{y(v)}" for i, v in enumerate(eur))
    return {
        "largeur": LARGEUR,
        "hauteur": HAUTEUR,
        "points": points,
        "aire": _aire(points, x(0), x(len(eur) - 1)),
        "sol": HAUTEUR - MARGE,
        "derniere": eur[-1],
        "ce_soir": pari * taux,
        "paris": [(x(i), y(v)) for i, v in passes],
        "dernier": (x(len(eur) - 1), y(eur[-1])),
        "pari": (x(len(eur)), y(pari * taux)),
        "haut": max(eur),
        "bas": min(eur),
        "y_haut": y(max(eur)),
        "y_bas": y(min(eur)),
    }


def budget(valeurs: list[float], garde: list[float]) -> dict | None:
    """Deux courbes sur la même échelle : le budget de Bulletin et le même départ acheté puis gardé."""
    if len(valeurs) < 2:
        return None
    x, y = _echelle([*valeurs, *garde], len(valeurs) - 1)
    return {
        "largeur": LARGEUR,
        "hauteur": HAUTEUR,
        "bulletin": (points := " ".join(f"{x(i)},{y(v)}" for i, v in enumerate(valeurs))),
        "aire": _aire(points, x(0), x(len(valeurs) - 1)),
        "sol": HAUTEUR - MARGE,
        "garde": " ".join(f"{x(i)},{y(v)}" for i, v in enumerate(garde)),
        "fin_bulletin": (x(len(valeurs) - 1), y(valeurs[-1])),
        "fin_garde": (x(len(garde) - 1), y(garde[-1])),
        "y_depart": y(valeurs[0]),
    }


def hier(pari: float, reel: float) -> dict:
    """Barres « pari » et « réel » de la rubrique « Hier » : variations depuis la veille (0.012 = +1,2 %).

    L'axe horizontal est la veille ; chaque barre monte ou descend selon le signe, à la même échelle.
    """
    k = 70 / (max(abs(pari), abs(reel), 0.01) * 1.25)  # au moins ±1 % : un mouvement minuscule reste petit
    axe = round(26 + max(0, pari, reel) * k, 1)

    def barre(v: float) -> dict:
        bout = axe - v * k  # extrémité de la barre
        return {
            "y": round(min(axe, bout), 1),
            "h": round(max(abs(v) * k, 2), 1),
            "texte": round(bout - 6 if v > 0 else bout + 16, 1),  # valeur au bout de la barre
            "nom": round(axe + 18 if v > 0 else axe - 8, 1),  # « pari » ou « réel » de l'autre côté de l'axe
        }

    return {
        "axe": axe,
        "hauteur": round(axe + max(0, -pari, -reel) * k + 26, 1),
        "pari": barre(pari),
        "reel": barre(reel),
    }
