"""Titre et chapeau de la une : une banque écrite à la main, choisie selon la situation du jour.

Pas de génération automatique de texte : le ton reste celui qu'on a écrit ici. Ajouter des titres = ajouter des
lignes. Dans une situation, on reprend toujours le titre utilisé il y a le plus longtemps. Les situations rares
(premier numéro, seuil franchi, série…) passent avant le prono ; certaines seulement un jour sur deux ou trois,
pour que la une ne parle pas toujours de la même chose.
"""

import hashlib
from datetime import date

TITRES = {
    # ——— le prono du jour (toujours possible, en dernier recours) ———
    "forte_baisse": [
        "Ça dégringole",
        "Gros coup de froid",
        "Attention à la marche",
        "Ça va piquer",
        "Sale journée",
        "Ça sent le sapin",
        "Accrochez-vous",
        "La chute libre",
        "Ça tombe comme à Gravelotte",
        "Journée noire en vue",
        "Le grand plongeon",
        "Bulletin sort le parapluie",
        "Ça va saigner",
        "Douche froide",
        "Tout le monde descend",
    ],
    "baisse": [
        "Ça glisse encore",
        "Toujours dans le dur",
        "Pas de miracle en vue",
        "Petit repli",
        "Ça descend",
        "Ça s'effrite",
        "Un peu de casse",
        "Petite pente",
        "Le moral en berne",
        "Ça coince",
        "On recule d'un pas",
        "Rien de bien gai",
        "Légère gueule de bois",
        "Ça tire vers le bas",
        "Le bitcoin baisse les bras",
    ],
    "stable": [
        "Rien à signaler",
        "Calme plat",
        "On ne bouge plus",
        "Journée tranquille",
        "Statu quo",
        "Encéphalogramme plat",
        "Personne ne bouge",
        "Pas un pli",
        "Le calme avant la tempête ?",
        "Morne plaine",
        "Pas de vagues",
        "Bulletin joue la prudence",
        "Match nul en vue",
        "Circulez, y'a rien à voir",
        "Ça somnole",
    ],
    "hausse": [
        "Ça repart",
        "Le rebond, enfin ?",
        "On y croit",
        "Un peu de soleil",
        "Ça remonte",
        "Ça frémit",
        "Petite éclaircie",
        "Ça relève la tête",
        "On reprend des couleurs",
        "Un pas en avant",
        "Le bitcoin se réveille",
        "Ça grimpe doucement",
        "Ça sent bon",
        "Bulletin voit la vie en vert",
        "Un peu d'air",
    ],
    "forte_hausse": [
        "Ça s'envole",
        "Plein gaz",
        "Grosse journée en vue",
        "Ça décolle",
        "Feu d'artifice",
        "Grand bond en avant",
        "Bulletin sort le champagne",
        "Ça va chauffer",
        "Tout schuss vers le haut",
        "Le bitcoin met les gaz",
        "Sortez les lunettes de soleil",
        "Coup de chaud",
        "Ça va faire des jaloux",
        "Grand soleil",
        "Pied au plancher",
    ],
    "divergent": [
        "Chacun sa route",
        "Le bitcoin et l'ether se séparent",
        "Pas d'accord entre les deux",
        "Divorce à l'amiable",
        "Les frères ennemis",
        "L'un monte, l'autre pas",
        "Chacun pour soi",
        "Le bitcoin et l'ether ne se parlent plus",
        "Grand écart",
        "Ça tire à hue et à dia",
        "Pas sur la même longueur d'onde",
        "Désaccord parfait",
    ],
    # ——— les situations rares ———
    "premier": [
        "Premier numéro",
        "Bulletin se lance",
        "C'est parti",
        "Il faut bien commencer",
        "Bulletin, numéro un",
        "Le conseil entre en séance",
    ],
    "numero_rond": [
        "Déjà {n} numéros",
        "{n} numéros, et toujours là",
        "Joyeux {n}e numéro",
        "{n}e, qui dit mieux ?",
        "{n} numéros au compteur",
        "{n} soirs de paris",
    ],
    "seuil_baisse": [
        "Sous la barre des {seuil}",
        "Adieu les {seuil}",
        "Les {seuil}, c'est fini ?",
        "Le bitcoin lâche les {seuil}",
        "Les {seuil} cèdent",
        "Le conseil voit le bitcoin sous les {seuil}",
    ],
    "seuil_hausse": [
        "Cap sur les {seuil}",
        "Au-dessus des {seuil}",
        "Les {seuil} en ligne de mire",
        "Bonjour les {seuil}",
        "Le conseil vise les {seuil}",
        "Les {seuil} à portée",
    ],
    "serie_gagnante": [
        "{serie} sans faute",
        "Bulletin est en feu",
        "Rien ne l'arrête",
        "Qui l'arrêtera ?",
        "Insolent",
        "Encore un sans-faute ?",
    ],
    "serie_perdante": [
        "{serie} jours sans",
        "Le trou noir",
        "Bulletin cherche la sortie",
        "Ça ne veut pas",
        "Passage à vide",
        "Toujours rien",
        "Le conseil sèche",
    ],
    "record_haut": [
        "Le plus haut du mois",
        "Jamais aussi haut depuis un mois",
        "Le sommet, et après ?",
        "Tout là-haut",
        "Sommet du mois",
        "Le mois culmine",
    ],
    "record_bas": [
        "Le plus bas du mois",
        "Au fond du trou",
        "Plus bas, ça existe ?",
        "Le creux de la vague",
        "Au plus bas du mois",
        "Le mois touche le fond",
    ],
    "score_egal": [
        "Tout est à refaire",
        "Égalité parfaite",
        "Rien n'est joué",
        "Au coude à coude",
        "À égalité au classement",
        "Ni vainqueur ni vaincu",
    ],
    "apres_sans_faute": [
        "Bulletin en veine",
        "Deux sur deux, on continue ?",
        "Ça lui monte à la tête",
        "Sur sa lancée",
        "Le carton plein d'hier",
        "Bulletin ne doute de rien",
    ],
    "apres_zero": [
        "Bulletin ne lâche rien",
        "Après la claque d'hier",
        "Même pas peur",
        "Revanche ?",
        "On efface tout",
        "La leçon d'hier",
    ],
    "tempete": [
        "Avis de tempête",
        "Ça tangue",
        "Gilets de sauvetage obligatoires",
        "Mer agitée",
        "Gros temps sur le bitcoin",
        "Coup de vent",
    ],
    "tres_calme": [
        "Mer d'huile",
        "Le marché fait la sieste",
        "Pas un souffle",
        "Ennui mortel",
        "Calme plat sur le bitcoin",
        "Le marché retient son souffle",
    ],
    "dimanche": [
        "Dimanche tranquille ?",
        "Pas de repos pour le bitcoin",
        "Le bitcoin ne fait pas relâche",
        "Petit dimanche",
        "Le bitcoin travaille le dimanche",
        "Même le dimanche",
    ],
}
STABLE = 0.003  # moins de 0,3 % : le prono ne bouge pas vraiment
FORT = 0.03  # 3 % ou plus : grosse journée
SEUIL = 10_000  # les seuils ronds du bitcoin, en euros : 30 000, 40 000… (5 000 sortait un numéro sur trois)
SERIE = 3  # à partir de 3 numéros d'affilée à 2/2 (ou à 0/2)
# situation rare → elle fait la une un jour sur combien (1 = toujours), par ordre de priorité
RARES = [
    ("premier", 1),
    ("numero_rond", 1),
    ("seuil_baisse", 1),
    ("seuil_hausse", 1),
    ("serie_gagnante", 1),
    ("serie_perdante", 1),
    ("record_haut", 1),
    ("record_bas", 1),
    ("score_egal", 2),
    ("apres_sans_faute", 3),
    ("apres_zero", 3),
    ("tempete", 3),
    ("tres_calme", 3),
    ("dimanche", 3),
]


def _hash(texte: str) -> int:
    return int(hashlib.md5(texte.encode()).hexdigest(), 16)


def prono(variations: dict[str, float]) -> str:
    """Variations pariées (fractions, BTC et ETH) → situation du prono. La une suit le bitcoin, sauf désaccord net."""
    b, e = variations["BTC"], variations["ETH"]
    if abs(b) >= STABLE and abs(e) >= STABLE and (b > 0) != (e > 0):
        return "divergent"
    if abs(b) < STABLE:
        return "stable"
    sens = "hausse" if b > 0 else "baisse"
    return f"forte_{sens}" if abs(b) >= FORT else sens


def seuil(veille: float, pari: float) -> tuple[str, int] | None:
    """Le pari du bitcoin (en euros) franchit-il un seuil rond ? → ("seuil_baisse", 40000) ou None."""
    bas, haut = sorted((veille, pari))
    franchi = (int(haut) // SEUIL) * SEUIL
    if franchi <= bas:
        return None
    return ("seuil_hausse" if pari > veille else "seuil_baisse"), franchi


def rares(c: dict) -> set[str]:
    """Les situations rares vraies ce jour-là, d'après le contexte calculé par la tâche (app/paris.py)."""
    vraies = set()
    if c["numero"] == 1:
        vraies.add("premier")
    if c["numero"] % 50 == 0:
        vraies.add("numero_rond")
    if c.get("seuil"):
        vraies.add(c["seuil"][0])
    if c.get("serie", 0) >= SERIE:
        vraies.add("serie_gagnante")
    if c.get("serie", 0) <= -SERIE:
        vraies.add("serie_perdante")
    if c.get("record"):
        vraies.add(f"record_{c['record']}")
    if c.get("score_egal"):
        vraies.add("score_egal")
    veille = c.get("veille")  # bilan du numéro d'hier
    if veille and veille["joues"] == 2:
        vraies.add({2: "apres_sans_faute", 0: "apres_zero"}.get(veille["gagnes"], ""))
    if c.get("meteo") == 5:
        vraies.add("tempete")
    if c.get("meteo") == 1:
        vraies.add("tres_calme")
    if c.get("dimanche"):
        vraies.add("dimanche")
    return vraies - {""}


def situation(jour: str, c: dict) -> str:
    vraies = rares(c)
    for cle, un_sur in RARES:
        if cle in vraies and _hash(jour + cle) % un_sur == 0:
            return cle
    return prono(c["variations"])


def choisir(jour: str, c: dict, recents: list[str]) -> str:
    """recents : titres des derniers numéros, du plus récent au plus ancien. On prend le titre de la situation
    utilisé il y a le plus longtemps (ou jamais) ; à égalité, le jour départage."""
    cle = situation(jour, c)
    valeurs = {
        "n": c["numero"],
        "serie": abs(c.get("serie", 0)),
        "seuil": f"{c['seuil'][1]:,}".replace(",", " ") if c.get("seuil") else "",
    }
    banque = [t.format(**valeurs) for t in TITRES[cle]]
    anciennete = {t: recents.index(t) if t in recents else len(recents) for t in banque}
    plus_vieux = max(anciennete.values())
    libres = [t for t in banque if anciennete[t] == plus_vieux]
    return libres[_hash(jour) % len(libres)]


CHAPEAUX = {
    "plat": [
        "Bulletin voit le bitcoin finir la journée là où il l'a commencée.",
        "Pour le bitcoin, Bulletin parie sur une journée immobile.",
        "Bulletin attend le bitcoin à minuit au prix de la veille.",
    ],
    "bouge": [
        "Bulletin voit le bitcoin {verbe} {montant} d'ici minuit.",
        "Le conseil attend le bitcoin {montant} plus {sens} à minuit.",
        "Pour le bitcoin, l'écart parié d'ici minuit est de {montant}, à la {mot}.",
    ],
}


def chapeau(veille: float, pari: float, jour: str | None = None) -> str:
    """En euros : « Bulletin voit le bitcoin perdre 600 € d'ici minuit. » Arrondi à la centaine. Sans `jour`, la
    première tournure ; avec, à tour de rôle selon la date."""
    ecart = pari - veille
    pas = 100 if abs(ecart) >= 100 else 10
    montant = round(abs(ecart) / pas) * pas
    banque = CHAPEAUX["bouge" if montant else "plat"]
    i = date.fromisoformat(jour).toordinal() % len(banque) if jour else 0
    return banque[i].format(
        verbe="gagner" if ecart > 0 else "perdre",
        sens="haut" if ecart > 0 else "bas",
        mot="hausse" if ecart > 0 else "baisse",
        montant=f"{montant:,}\u00a0€".replace(",", "\u202f"),
    )
