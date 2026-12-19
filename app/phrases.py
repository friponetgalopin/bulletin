"""Les phrases de la une et de la rubrique « Hier », par situation, écrites à la main (règles dans REDACTION.md).

app/redaction.py prend la situation du jour puis la phrase à tour de rôle selon la date : une même phrase ne
revient pas avant que toutes celles de sa situation soient passées. Les champs entre accolades sont remplis par
app/redaction.py.
"""

# ——— la une ———

# L'ouverture de l'article, après « Paris, 2 h 30. — », selon la configuration du vote.
# {sens} hausse/baisse commun, {nb}/{ne} voix de la majorité en lettres, {qui} cryptos partagées, {sb}/{se} sens.
OUVERTURES = {
    "unanime": [
        "La séance n'a pas duré. Le conseil de classe a voté la {sens} à l'unanimité, pour le bitcoin comme pour "
        "l'ether.",
        "Pas une voix ne manque. Les six membres du conseil de classe voient la {sens}, sur le bitcoin comme sur "
        "l'ether.",
        "Douze bulletins dans l'urne, douze fois la {sens}. Le conseil de classe parle d'une seule voix.",
        "Unanimité au conseil de classe : de la Pressée à la Sage, tous voient la {sens} pour les deux cryptos.",
    ],
    "partage": [
        "Séance serrée au conseil de classe : trois voix contre trois pour {qui}.",
        "Le conseil de classe s'est coupé en deux cette nuit. Pour {qui}, trois voix d'un côté, trois de l'autre.",
        "Pas de majorité pour {qui}. Les six membres du conseil de classe se sont partagés à parts égales.",
    ],
    "meme": [
        "Le conseil de classe penche pour la {sens} : {nb} voix sur six pour le bitcoin, {ne} pour l'ether.",
        "La {sens} l'emporte au conseil de classe, sans unanimité. Elle réunit {nb} voix sur six pour le bitcoin et "
        "{ne} pour l'ether.",
        "Majorité nette, mais pas totale. Le conseil de classe voit la {sens}, par {nb} voix sur six pour le "
        "bitcoin et {ne} pour l'ether.",
    ],
    "divergent": [
        "Le conseil de classe s'est divisé cette nuit : il voit le bitcoin à la {sb} et l'ether à la {se}.",
        "Deux cryptos, deux verdicts. Le conseil de classe voit le bitcoin à la {sb}, l'ether à la {se}.",
        "Le conseil de classe sépare le bitcoin et l'ether cette nuit : {sb} pour le premier, {se} pour le second.",
    ],
}

# Le deuxième paragraphe : le bitcoin il y a trente jours. {mois} le cours, {verbe} gagné/cédé, {ecart} en %.
CONTEXTE = [
    "Il y a trente jours, le bitcoin cotait {mois} ; il a {verbe} {ecart} depuis. Aucun des six membres ne regarde "
    "la seule séance d'hier : la Pressée compare à la semaine passée, la Sage à l'an dernier, les autres entre les "
    "deux.",
    "Sur un mois, le bitcoin a {verbe} {ecart}. Il cotait {mois} il y a trente jours. C'est ce chemin que le conseil "
    "pèse, bien plus que la séance d'hier.",
    "Le bitcoin cotait {mois} il y a trente jours. Il a {verbe} {ecart} depuis, et c'est cette pente que la "
    "Déléguée et ses collègues ont sous les yeux, chacun à son horizon.",
]

# Le dernier paragraphe, quand une série est en cours. {n} en lettres, {N} avec majuscule.
SERIE = {
    "defaites": [
        "Reste que le marché, lui, ne vote pas. {N} soirs de suite, il a démenti le conseil.",
        "Le conseil sort de {n} soirées sans un pari gagné. La règle, gelée, ne change pas pour autant.",
        "{N} revers d'affilée n'ont pas fait trembler le vote. Le conseil ne regarde pas ses notes, seulement les "
        "cours.",
    ],
    "victoires": [
        "Le conseil reste sur {n} soirées sans faute. Il ne s'en vante pas.",
        "{N} soirs sans faute : la série est belle, elle ne prouve rien.",
        "Le conseil aborde la séance avec {n} sans-faute d'affilée. Le marché n'en tient aucun compte.",
    ],
}

# ——— hier ———

# Le titre de la rubrique quand aucune série n'est en cours, par résultat d'hier.
TITRES_HIER = {
    "2/2": ["Carton plein", "Deux sur deux", "Le conseil a vu juste", "Sans bavure"],
    "0/2": ["Le marché dit non", "Soirée à oublier", "Double revers", "« Rien ne bouge » rafle tout"],
    "1/2": ["Un partout", "Moitié-moitié", "Une copie sur deux", "Un sur deux"],
    "1/1": ["Un gagné, un nul", "Une victoire, un nul"],
    "0/1": ["Un perdu, un nul", "Un revers, un nul"],
    "nul": ["Rien à juger", "Copie blanche"],
}
# Quand une série est en cours (deux soirs ou plus) : {N} en lettres avec majuscule, {n} sans.
TITRES_SERIE = {
    "defaites": ["{N} soirs, {n} revers", "{N} revers d'affilée", "La série noire continue"],
    "victoires": ["{N} soirs sans faute", "{N} sans-faute d'affilée", "La série continue"],
}

SOUS_TITRES = {
    "2/2": [
        "Carton plein.",
        "Deux sur deux.",
        "Sans faute.",
        "Le conseil a vu juste sur toute la ligne.",
        "Les deux paris sont tombés juste.",
        "Mention très bien.",
    ],
    "0/2": [
        "Zéro pointé.",
        "Soirée blanche.",
        "« Rien ne bouge » l'emporte deux fois.",
        "Le conseil repassera.",
        "Copie à revoir.",
        "Deux paris, deux échecs.",
    ],
    "1/2BTC": [
        "Le bitcoin sauve la soirée.",
        "Un partout, grâce au bitcoin.",
        "Le bitcoin passe, l'ether cale.",
        "Juste sur le bitcoin, à côté sur l'ether.",
    ],
    "1/2ETH": [
        "L'ether sauve la soirée.",
        "Un partout, grâce à l'ether.",
        "L'ether passe, le bitcoin cale.",
        "Juste sur l'ether, à côté sur le bitcoin.",
    ],
    "1/1": [
        "Un gagné, un nul.",
        "Le seul pari joué est gagné.",
        "Un pari gagné, l'autre sans majorité.",
        "Un sur un.",
    ],
    "0/1": [
        "Un perdu, un nul.",
        "Le seul pari joué est perdu.",
        "Un pari perdu, l'autre sans majorité.",
        "Zéro sur un.",
    ],
    "nul": [
        "Deux nuls : le conseil n'avait rien parié.",
        "Pas de majorité hier, pas de note aujourd'hui.",
        "Copie blanche, faute de majorité.",
        "Rien à noter.",
    ],
}

# Une phrase par crypto. {Nom}/{nom} : « Le bitcoin » ou « le bitcoin » ; {reel} la clôture en euros ;
# {rv} la variation réelle et {pv} la variation pariée, signées.
RECITS = {
    "egalite": [
        "{Nom} n'était pas parié, le conseil s'étant partagé ; il a fini à {rv}.",
        "Pas de pari sur {nom}, faute de majorité. Il a fini à {rv}.",
    ],
    "gagne": [
        "{Nom} a fini à {reel}, {rv}, pour un pari à {pv} : plus près que « rien ne bouge ».",
        "{Nom} a clôturé à {reel}, soit {rv}. Le pari visait {pv}, assez près pour l'emporter.",
        "Le conseil attendait {nom} à {pv}. Il a fini à {rv}, à {reel}. Gagné.",
    ],
    "autre_sens": [
        "{Nom} est parti dans l'autre sens : {rv} quand le conseil l'attendait à {pv}.",
        "Le conseil voyait {nom} à {pv}. Il a fini à {rv}, à contre-sens.",
        "Raté pour {nom}, qui a pris le chemin inverse : {rv}, pour un pari à {pv}.",
    ],
    "trop_court": [
        "{Nom} a pris le bon chemin mais s'est arrêté en route : {rv} pour un pari à {pv}. « Rien ne bouge » était "
        "plus près.",
        "{Nom} est allé dans le sens du pari, mais pas assez loin : {rv}, quand il fallait dépasser la moitié des "
        "{pv} pariés.",
        "Bonne direction, distance trop courte pour {nom} : {rv}, quand le pari visait {pv}. « Rien ne bouge » "
        "était plus près.",
    ],
}
