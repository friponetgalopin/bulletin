"""Les brèves « En bref » : de courtes phrases tirées des seuls prix, toujours vraies, sans source extérieure.

Chaque fonction regarde les clôtures jusqu'à la veille du numéro et renvoie une phrase, ou None quand elle n'a
rien à dire (historique trop court, taux euro inconnu, rien de notable). Le numéro en montre trois, tirées selon
le jour parmi celles qui ont quelque chose à dire.
"""

import hashlib
from datetime import date, timedelta

from app.web import MOIS_LONGS, euros, pct_fr

NOMBRES = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix"]


def _le(jour: str) -> str:
    d = date.fromisoformat(jour)
    return f"le {'1ᵉʳ' if d.day == 1 else d.day} {MOIS_LONGS[d.month - 1]}"


def un_an(jours, btc, eth, eur):
    il_y_a = (date.fromisoformat(jours[-1]) - timedelta(days=365)).isoformat()
    if il_y_a not in jours or il_y_a not in eur:
        return None
    avant, maintenant = btc[jours.index(il_y_a)] / eur[il_y_a], btc[-1] / eur[jours[-1]]
    sens = "pris" if maintenant >= avant else "perdu"
    return (
        f"Il y a un an jour pour jour, le bitcoin valait {euros(avant)}. "
        f"Il a {sens} {pct_fr(maintenant / avant - 1)} depuis."
    )


def _extreme_du_mois(jours, btc, plus_forte: bool):
    variations = [(btc[i] / btc[i - 1] - 1, jours[i]) for i in range(max(1, len(btc) - 30), len(btc))]
    if not variations:
        return None
    v, jour = max(variations) if plus_forte else min(variations)
    if (v > 0) != plus_forte:
        return None
    mot = "hausse" if plus_forte else "baisse"
    return f"Plus forte {mot} du mois pour le bitcoin : {pct_fr(v, True)} {_le(jour)}."


def hausse_du_mois(jours, btc, eth, eur):
    return _extreme_du_mois(jours, btc, True)


def baisse_du_mois(jours, btc, eth, eur):
    return _extreme_du_mois(jours, btc, False)


def moyenne_200(jours, btc, eth, eur):
    """Depuis combien de jours le bitcoin reste du même côté de sa moyenne des 200 derniers jours."""
    if len(btc) < 230:
        return None
    dessous = [btc[i] < sum(btc[i - 199 : i + 1]) / 200 for i in range(len(btc) - 30, len(btc))]
    n = next((k for k, d in enumerate(reversed(dessous)) if d != dessous[-1]), len(dessous))
    if n < 3:
        return None
    cote = "sous" if dessous[-1] else "au-dessus de"
    duree = f"{n} jours" if n < 30 else "plus d'un mois"
    return f"Le bitcoin reste {cote} sa moyenne des 200 derniers jours depuis {duree}."


def ether_en_bitcoin(jours, btc, eth, eur):
    if len(btc) < 31:
        return None
    r, avant = (f"{x:.4f}".replace(".", ",") for x in (eth[-1] / btc[-1], eth[-31] / btc[-31]))
    return f"Un ether vaut {r} bitcoin, contre {avant} il y a un mois."


def plus_haut_annee(jours, btc, eth, eur):
    an = [(btc[i] / eur[j], j) for i, j in enumerate(jours[-365:], start=len(jours) - min(365, len(jours))) if j in eur]
    if len(an) < 300 or jours[-1] not in eur:
        return None
    haut, jour = max(an)
    ecart = btc[-1] / eur[jours[-1]] / haut - 1
    if ecart > -0.01:
        return None
    return f"Plus haut de l'année pour le bitcoin : {euros(haut)} {_le(jour)}. Il en est à {pct_fr(ecart, True)}."


def plus_bas_annee(jours, btc, eth, eur):
    an = [(btc[i] / eur[j], j) for i, j in enumerate(jours[-365:], start=len(jours) - min(365, len(jours))) if j in eur]
    if len(an) < 300 or jours[-1] not in eur:
        return None
    bas, jour = min(an)
    ecart = btc[-1] / eur[jours[-1]] / bas - 1
    if ecart < 0.01:
        return None
    return f"Plus bas de l'année pour le bitcoin : {euros(bas)} {_le(jour)}. Il est {pct_fr(ecart)} au-dessus."


def seances_de_suite(jours, btc, eth, eur):
    """Le bitcoin a fini dans le même sens au moins trois séances d'affilée."""
    sens = [btc[i] > btc[i - 1] for i in range(max(1, len(btc) - 30), len(btc))]
    if not sens:
        return None
    n = next((k for k, x in enumerate(reversed(sens)) if x != sens[-1]), len(sens))
    if n < 3:
        return None
    mot = NOMBRES[n] if n < len(NOMBRES) else str(n)
    return f"Le bitcoin a fini en {'hausse' if sens[-1] else 'baisse'} {mot} séances de suite."


def duel_du_mois(jours, btc, eth, eur):
    if len(btc) < 31:
        return None
    b, e = btc[-1] / btc[-31] - 1, eth[-1] / eth[-31] - 1
    devant = "le bitcoin" if b > e else "l'ether"
    return f"Sur trente jours, le bitcoin affiche {pct_fr(b, True)} et l'ether {pct_fr(e, True)}. Avantage à {devant}."


BREVES = [
    un_an,
    hausse_du_mois,
    baisse_du_mois,
    moyenne_200,
    ether_en_bitcoin,
    plus_haut_annee,
    plus_bas_annee,
    seances_de_suite,
    duel_du_mois,
]


def du_jour(jour: str, jours: list[str], closes: dict[str, list[float]], eur: dict[str, float], n: int = 3) -> list:
    """Trois brèves pour le numéro de `jour`, à partir des clôtures (en dollars) jusqu'à la veille.
    eur : {jour: dollars pour un euro}."""
    veille = (date.fromisoformat(jour) - timedelta(days=1)).isoformat()
    if veille not in jours:
        return []
    fin = jours.index(veille) + 1
    args = (jours[:fin], closes["BTC"][:fin], closes["ETH"][:fin], eur)
    ordre = sorted(BREVES, key=lambda f: hashlib.md5((jour + f.__name__).encode()).hexdigest())
    return [t for t in (f(*args) for f in ordre) if t][:n]
