"""Titre et chapeau de la une : une banque écrite à la main, choisie selon le prono du jour.

Pas de génération automatique de texte : le ton reste celui qu'on a écrit ici. Ajouter des titres = ajouter des
lignes ; on reprend toujours le titre de la situation utilisé il y a le plus longtemps.
"""

import hashlib

TITRES = {
    "forte_baisse": ["Ça dégringole", "Gros coup de froid", "Attention à la marche", "Ça va piquer", "Sale journée"],
    "baisse": ["Ça glisse encore", "Toujours dans le dur", "Pas de miracle en vue", "Petit repli", "Ça descend"],
    "stable": ["Rien à signaler", "Calme plat", "On ne bouge plus", "Journée tranquille", "Statu quo"],
    "hausse": ["Ça repart", "Le rebond, enfin ?", "On y croit", "Un peu de soleil", "Ça remonte"],
    "forte_hausse": ["Ça s'envole", "Plein gaz", "Grosse journée en vue", "Ça décolle", "Feu d'artifice"],
    "divergent": ["Chacun sa route", "Le bitcoin et l'ether se séparent", "Pas d'accord entre les deux"],
}
STABLE = 0.003  # moins de 0,3 % : le prono ne bouge pas vraiment
FORT = 0.03  # 3 % ou plus : grosse journée


def situation(variations: dict[str, float]) -> str:
    """Variations pariées (fractions, BTC et ETH) → clé de TITRES. La une suit le bitcoin, sauf désaccord net."""
    b, e = variations["BTC"], variations["ETH"]
    if abs(b) >= STABLE and abs(e) >= STABLE and (b > 0) != (e > 0):
        return "divergent"
    if abs(b) < STABLE:
        return "stable"
    sens = "hausse" if b > 0 else "baisse"
    return f"forte_{sens}" if abs(b) >= FORT else sens


def choisir(jour: str, variations: dict[str, float], recents: list[str]) -> str:
    """recents : titres des derniers numéros, du plus récent au plus ancien. On prend le titre de la bonne
    situation utilisé il y a le plus longtemps (ou jamais) ; à égalité, le jour départage."""
    banque = TITRES[situation(variations)]
    anciennete = {t: recents.index(t) if t in recents else len(recents) for t in banque}
    plus_vieux = max(anciennete.values())
    libres = [t for t in banque if anciennete[t] == plus_vieux]
    return libres[int(hashlib.md5(jour.encode()).hexdigest(), 16) % len(libres)]


def chapeau(veille: float, pari: float) -> str:
    """« Bulletin voit le bitcoin perdre 600 $ d'ici minuit. » Montant arrondi à la centaine (à la dizaine sous 100)."""
    ecart = pari - veille
    pas = 100 if abs(ecart) >= 100 else 10
    montant = round(abs(ecart) / pas) * pas
    if montant == 0:
        return "Bulletin voit le bitcoin finir la journée là où il l'a commencée."
    verbe = "gagner" if ecart > 0 else "perdre"
    return f"Bulletin voit le bitcoin {verbe} {montant:,} $ d'ici minuit.".replace(",", " ").replace(" $", " $")
