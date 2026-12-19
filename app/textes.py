"""Les textes écrits à la main du journal : le conseil de classe, la méthode, les sources, l'éditorial, le saviez-vous
et le carnet. Rien n'est généré : app/redaction.py choisit et remplit. Les faits datés ont été vérifiés un par un."""

# Les six membres du conseil, dans l'ordre des voix de regle.voix : (nom, pronom, horizon, portrait).
MEMBRES = [
    (
        "la Pressée",
        "elle",
        "la semaine",
        "Elle ne regarde que les sept derniers jours, et seulement ceux du bitcoin. Le bitcoin a monté depuis une "
        "semaine ? Elle vote la hausse, pour lui comme pour l'ether. On lui reproche de changer d'avis toutes les "
        "semaines ; elle répond qu'elle, au moins, en a un. Sa méthode vient de Yukun Liu et Aleh Tsyvinski, qui "
        "ont montré en 2021 qu'une bonne semaine du bitcoin en annonce plus souvent une autre. L'effet est bien plus "
        "faible sur l'ether, d'où son habitude de regarder son aîné.",
    ),
    (
        "la Déléguée",
        "elle",
        "le mois",
        "Elle compare le cours du jour à celui d'il y a trente jours. Plus haut : hausse. Plus bas : baisse. Rien "
        "d'autre. Au conseil, c'est elle qu'on écoute quand la Pressée et la Doyenne se disputent, parce qu'elle "
        "se tient entre les deux : assez près pour sentir le marché, assez loin pour ne pas s'affoler d'une séance.",
    ),
    (
        "le Saisonnier",
        "il",
        "le trimestre",
        "Arrivé le 16 décembre 2026, c'est le benjamin du conseil. Il compare le cours à celui d'il y a "
        "quatre-vingt-dix "
        "jours. On l'a fait entrer pour une raison simple : à six, le conseil peut se partager à trois contre trois, "
        "et Bulletin peut alors parier que rien ne bougera. Son horizon vient des travaux de Moskowitz, Ooi et "
        "Pedersen sur la tendance, qui court de un à douze mois.",
    ),
    (
        "le Surveillant",
        "il",
        "la moyenne des 50 jours",
        "Il ne regarde pas une date mais une moyenne : celle des cinquante dernières clôtures. Le cours passe "
        "au-dessus, il vote la hausse ; en dessous, la baisse. Les chartistes appellent ça une moyenne mobile et "
        "s'en servent depuis des décennies. Andrew Detzel et ses coauteurs l'ont testée sur le bitcoin en 2021 : "
        "elle y aide à prévoir les rendements des semaines suivantes.",
    ),
    (
        "la Doyenne",
        "elle",
        "la moyenne des 200 jours",
        "Elle compare le cours à la moyenne de ses deux cents dernières clôtures, la plus citée des salles de "
        "marché. Au-dessus, elle vote la hausse ; au-dessous, la baisse. Elle bouge lentement et a la mémoire longue : "
        "quand elle change d'avis, la tendance a changé depuis des mois. La méthode a été mise à l'épreuve en 1992 "
        "par Brock, Lakonishok et LeBaron, sur près d'un siècle de Dow Jones.",
    ),
    (
        "la Sage",
        "elle",
        "l'année",
        "Elle compare au même jour de l'an dernier, et à rien d'autre. Les krachs d'une semaine ne la touchent pas, "
        "les envolées d'un mois non plus. C'est la voix la plus lente du conseil, et la plus têtue. Moskowitz, Ooi "
        "et Pedersen ont montré en 2012, sur cinquante-huit marchés, que le sens des douze derniers mois tend à se "
        "prolonger. Elle en a fait sa règle.",
    ),
]

METHODE = [
    "Chaque nuit à 2 h 30, Bulletin relève les clôtures de la veille, arrêtées à minuit UTC. Puis le conseil de "
    "classe vote. Ses six membres regardent le cours chacun à son horizon, de la semaine à l'année, et ne disent "
    "qu'une chose : hausse ou baisse. Aucune voix ne compte plus qu'une autre.",
    "Le pari part de la dernière clôture et la décale dans le sens de la majorité. De combien ? De l'ampleur "
    "habituelle des mouvements du mois écoulé quand le vote est unanime, des deux tiers à cinq contre un, d'un tiers "
    "à quatre contre deux. À trois contre trois, il ne décale rien : Bulletin parie que rien ne bougera.",
    "Le lendemain, on compare. Face à Bulletin, un adversaire qui ne se fatigue jamais : « rien ne bouge », qui "
    "parie chaque soir le prix de la veille. Le plus proche de la vraie clôture gagne. Pour l'emporter, le cours "
    "doit partir dans le bon sens et parcourir plus de la moitié du chemin parié.",
    "Le budget suit le même vote. Mille euros fictifs, une moitié par crypto ; chaque matin, la part placée vaut le "
    "nombre de voix pour la hausse sur six. La règle est gelée depuis le 16 décembre 2026 : rien n'y a été réglé "
    "pour coller au passé. C'est ce qui permet de la juger honnêtement.",
]

SOURCES = [
    "Le conseil ne sort pas de nulle part : chaque voix s'appuie sur un travail publié. La Pressée vient de Yukun "
    "Liu et Aleh Tsyvinski (Review of Financial Studies, 2021) : sur le bitcoin, une semaine de hausse en annonce "
    "plus souvent une autre.",
    "La Déléguée, le Saisonnier et la Sage appliquent la tendance de Tobias Moskowitz, Yao Hua Ooi et Lasse "
    "Pedersen (Journal of Financial Economics, 2012). Le Surveillant suit Andrew Detzel et ses coauteurs "
    "(Financial Management, 2021). La Doyenne remonte à William Brock, Josef Lakonishok et Blake LeBaron (Journal "
    "of Finance, 1992).",
    "Pourquoi leur donner le même poids ? Parce que les concours de prévision, comme la compétition M4 de 2018, "
    "montrent que des méthodes simples combinées à parts égales font souvent mieux que des méthodes savantes. Ces "
    "travaux disent aussi que ces effets sont faibles, et que les frais les mangent souvent. Bulletin n'en paie pas : "
    "il joue.",
]

# L'avis de la rédaction, par situation : (titre, paragraphes). {v} budget, {g} gardé, {crypto}, {agitation}.
AVIS = {
    "serie_defaites": (
        "Ne touchez pas au conseil",
        [
            "{serie} soirées perdues, et déjà les mêmes questions : faut-il changer les règles, écarter la Pressée, "
            "donner plus de poids à la Sage ? Non. La règle a été gelée le 16 décembre, avant le premier numéro, et "
            "c'est tout son intérêt.",
            "Une méthode qu'on retouche après chaque défaite finit toujours par coller au passé, et par rater "
            "l'avenir. Le conseil suit la tendance : il perd quand le marché se retourne, il se rattrape quand elle "
            "dure. On jugera sur la saison.",
        ],
    ),
    "serie_victoires": (
        "Gardons la tête froide",
        [
            "{serie} soirs de suite, le conseil a vu juste. La tentation est grande d'y voir du talent. Prudence : sur "
            "une poignée de soirées, le hasard suffit à expliquer une série, dans un sens comme dans l'autre.",
            "Ce qui compte, c'est le classement sur la saison face à « rien ne bouge ». Il dira, dans quelques "
            "mois, si "
            "la tendance paie. Pas avant.",
        ],
    ),
    "partage": (
        "Le conseil se tait",
        [
            "Trois voix contre trois : pour {crypto}, le conseil n'a pas de majorité, et Bulletin parie que le prix "
            "ne bougera pas. Ce n'est pas une dérobade.",
            "Un vote partagé dit que les horizons se contredisent : la semaine voit monter ce que l'année voit "
            "baisser, ou l'inverse. Le plus honnête est alors de ne rien prédire. Le pari finira à égalité et ne "
            "comptera pas.",
        ],
    ),
    "tempete": (
        "Gros temps",
        [
            "Le bitcoin bouge de {agitation} par jour cette semaine, bien plus qu'à l'ordinaire. Par gros temps, le "
            "conseil vise plus loin : son pari suit l'agitation du marché.",
            "C'est un pari plus risqué. Pour gagner, le cours doit partir dans le bon sens et parcourir plus de la "
            "moitié du chemin. Quand tout s'agite, le bon sens ne suffit pas toujours.",
        ],
    ),
    "calme": (
        "Mer d'huile",
        [
            "Le bitcoin ne bouge que de {agitation} par jour cette semaine. Le marché somnole, et le conseil vise "
            "court : quand rien ne bouge, son pari reste près de la veille.",
            "Ces soirées-là se jouent à quelques dizaines d'euros. Un rien suffit à donner raison à l'adversaire.",
        ],
    ),
    "budget_devant": (
        "Sortir à temps",
        [
            "Le budget de Bulletin vaut {v} ; celui qui aurait tout acheté au départ et attendu, {g}. L'écart ne doit "
            "rien au flair : quand le conseil vote la baisse, le budget sort du marché.",
            "L'inverse arrivera. Un marché qui repart sans prévenir laisse le budget en caisse pendant que le cours "
            "monte. C'est le prix de la prudence.",
        ],
    ),
    "budget_derriere": (
        "Le prix de la prudence",
        [
            "{v} pour Bulletin, {g} pour qui aurait tout acheté au départ et attendu. Le conseil est sorti trop tôt, "
            "ou revenu trop tard : c'est le risque de qui suit la tendance.",
            "La tendance se paie au retournement et se rattrape quand elle dure. "
            "Le budget n'a pas dit son dernier mot.",
        ],
    ),
    "defaut": (
        "Battre « rien ne bouge »",
        [
            "Battre « rien ne bouge » est plus difficile qu'il n'y paraît. Parier que demain ressemblera à "
            "aujourd'hui est une stratégie redoutable : le cours bouge rarement de beaucoup en une nuit.",
            "Le conseil, lui, prend un risque à chaque séance, et le paie souvent. L'enjeu n'est pas de gagner tous "
            "les soirs, mais plus souvent que son adversaire sur la saison.",
        ],
    ),
}

SAVIEZ = [
    "Le premier bloc du bitcoin, miné le 3 janvier 2009, contient le titre du Times de ce jour-là : le chancelier "
    "britannique au bord d'un second sauvetage des banques.",
    "Il n'y aura jamais plus de 21 millions de bitcoins. Le protocole l'a fixé dès le départ.",
    "Tous les 210 000 blocs, soit environ tous les quatre ans, la récompense des mineurs du bitcoin est divisée par "
    "deux. Le dernier « halving », en avril 2024, l'a ramenée à 3,125 bitcoins par bloc.",
    "Un satoshi, la plus petite unité du bitcoin, vaut un cent-millionième de bitcoin.",
    "Le 22 mai 2010, un programmeur de Floride a payé deux pizzas 10 000 bitcoins. C'est le premier achat connu "
    "d'un bien réel en bitcoins.",
    "Le livre blanc du bitcoin, signé Satoshi Nakamoto, a été publié le 31 octobre 2008. Il tient en neuf pages.",
    "Le réseau Ethereum a été lancé le 30 juillet 2015.",
    "Depuis « la Fusion », le 15 septembre 2022, Ethereum n'est plus miné : il est validé par des détenteurs qui "
    "bloquent leurs ethers. Sa consommation d'électricité a chuté de plus de 99 %.",
    "Un bloc de bitcoin est ajouté en moyenne toutes les dix minutes ; un bloc d'Ethereum toutes les douze secondes.",
    "La plus petite unité de l'ether s'appelle le wei : il en faut un milliard de milliards pour faire un ether.",
    "La première transaction en bitcoins date du 12 janvier 2009 : Satoshi Nakamoto a envoyé 10 bitcoins à Hal Finney.",
    "En 2016, le piratage de « The DAO » a coupé Ethereum en deux : la chaîne qui a refusé d'effacer le vol "
    "s'appelle depuis Ethereum Classic.",
    "Le 10 janvier 2024, le gendarme boursier américain a autorisé les premiers fonds indiciels adossés à du "
    "bitcoin au comptant.",
]

# Le carnet : (mois-jour, année, ce qui s'est passé).
CARNET = [
    ("01-03", 2009, "le premier bloc du bitcoin était miné"),
    ("01-10", 2024, "les premiers fonds indiciels au comptant sur le bitcoin étaient autorisés aux États-Unis"),
    ("01-12", 2009, "Satoshi Nakamoto envoyait 10 bitcoins à Hal Finney : la première transaction"),
    ("04-20", 2024, "la récompense des mineurs du bitcoin passait à 3,125 bitcoins par bloc"),
    ("05-22", 2010, "deux pizzas étaient payées 10 000 bitcoins en Floride"),
    ("07-30", 2015, "le réseau Ethereum était lancé"),
    ("09-15", 2022, "Ethereum abandonnait le minage : c'était « la Fusion »"),
    ("10-31", 2008, "Satoshi Nakamoto publiait le livre blanc du bitcoin"),
    ("12-16", 2026, "paraissait le N° 1 de Bulletin"),
]
