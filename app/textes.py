"""Les textes fixes du journal, écrits à la main : le conseil de classe, la méthode, les sources, le saviez-vous et
le carnet. Rien n'est généré : app/redaction.py choisit et remplit. Règles d'écriture dans REDACTION.md ; chaque
fait daté porte sa source en commentaire."""

# Les six membres du conseil, dans l'ordre des voix de regle.voix : (nom, pronom, horizon, portraits).
# Le portrait du jour tourne : un membre par numéro, et chaque membre a deux portraits qui alternent.
MEMBRES = [
    (
        "la Pressée",
        "elle",
        "la semaine du bitcoin",
        [
            "Elle ne regarde que les sept derniers jours, et seulement ceux du bitcoin. Si le bitcoin a monté depuis "
            "une semaine, elle vote la hausse, pour lui comme pour l'ether. On lui reproche de changer d'avis toutes les "
            "semaines ; elle répond qu'elle, au moins, en a un. Sa méthode vient de Yukun Liu et Aleh Tsyvinski, qui "
            "ont montré en 2021 qu'une bonne semaine du bitcoin en annonce plus souvent une autre.",
            "Sept jours, c'est l'horizon le plus court du conseil. La Pressée relève où était le bitcoin une semaine "
            "plus tôt et vote dans le même sens, pour les deux cryptos : elle tient l'aîné pour le baromètre des "
            "deux. C'est la plus prompte à changer d'avis. Liu et Tsyvinski l'ont mesuré en 2021 dans la Review of "
            "Financial Studies : sur le bitcoin, une semaine tend à prolonger la précédente.",
        ],
    ),
    (
        "la Déléguée",
        "elle",
        "le mois",
        [
            "Elle compare le cours du jour à celui d'il y a trente jours et vote dans le sens de l'écart, sans rien "
            "regarder d'autre. Au conseil, c'est elle qu'on écoute quand la Pressée et la Doyenne se disputent. Elle "
            "se tient entre les deux, assez près pour sentir le marché, assez loin pour ne pas s'affoler d'une "
            "séance.",
            "Trente jours, ni plus ni moins. La Déléguée compare la clôture d'hier à celle d'il y a un mois et vote "
            "dans le sens de l'écart. Elle tient le milieu du conseil, moins nerveuse que la Pressée, plus vive que "
            "la Sage. Son horizon est le plus court de ceux qu'ont étudiés Moskowitz, Ooi et Pedersen en 2012.",
        ],
    ),
    (
        "le Saisonnier",
        "il",
        "le trimestre",
        [
            "Arrivé le 16 décembre 2026, c'est le benjamin du conseil, et il compare le cours à celui d'il y a "
            "quatre-vingt-dix jours. On l'a fait entrer pour une raison simple. À six, le conseil peut se partager "
            "à trois contre trois, et Bulletin peut alors parier que rien ne bougera. Son horizon vient des travaux "
            "de Moskowitz, Ooi et Pedersen sur la tendance, qui court de un à douze mois.",
            "Il compte en trimestres : quatre-vingt-dix jours en arrière, le Saisonnier relève la clôture et la "
            "compare à celle d'hier. Plus haut, hausse ; plus bas, baisse. Il a l'âge du N° 1 : la règle l'a fait "
            "entrer le 16 décembre, pour que le conseil compte six voix et puisse se partager. Il siège entre les "
            "rapides et les lents.",
        ],
    ),
    (
        "le Surveillant",
        "il",
        "la moyenne des 50 jours",
        [
            "Il ne regarde pas une date mais une moyenne, celle des cinquante dernières clôtures. Le cours passe "
            "au-dessus, il vote la hausse ; en dessous, la baisse. Les chartistes appellent ça une moyenne mobile et "
            "s'en servent depuis des décennies. Andrew Detzel et ses coauteurs l'ont testée sur le bitcoin en 2021, où "
            "elle aide à prévoir les rendements au jour le jour.",
            "Le Surveillant ne garde pas en mémoire un jour précis, mais cinquante. Il en fait la moyenne et regarde "
            "si le cours d'hier passe au-dessus ou au-dessous. Les chartistes tracent cette ligne sur leurs graphiques "
            "depuis des décennies. Detzel et ses coauteurs ont montré en 2021 que, sur le bitcoin, l'écart entre le "
            "cours et ces moyennes aide à prévoir les rendements des jours suivants.",
        ],
    ),
    (
        "la Doyenne",
        "elle",
        "la moyenne des 200 jours",
        [
            "Elle compare le cours à la moyenne de ses deux cents dernières clôtures, la plus citée des salles de "
            "marché. Au-dessus, elle vote la hausse ; au-dessous, la baisse. Elle bouge lentement et a la mémoire "
            "longue : quand elle change d'avis, la tendance a changé depuis des mois. La méthode a été mise à "
            "l'épreuve en 1992 par Brock, Lakonishok et LeBaron, sur près d'un siècle de Dow Jones.",
            "Deux cents clôtures, presque sept mois de cours : la Doyenne a la moyenne la plus longue du conseil. "
            "Quand le bitcoin passe au-dessus, elle vote la hausse et ne s'en dédit pas de sitôt. Brock, Lakonishok "
            "et LeBaron ont testé sa méthode sur le Dow Jones de 1897 à 1986, avec succès. Les études suivantes, "
            "sur des années plus récentes, ont été moins tendres.",
        ],
    ),
    (
        "la Sage",
        "elle",
        "l'année",
        [
            "Elle compare au même jour de l'an dernier, et à rien d'autre. Les krachs d'une semaine ne la touchent "
            "pas, les envolées d'un mois non plus. C'est la voix la plus lente du conseil, et la plus têtue. "
            "Moskowitz, Ooi et Pedersen ont montré en 2012, sur cinquante-huit marchés, que le sens des douze derniers "
            "mois tend à se prolonger ; elle en a fait sa règle.",
            "Un an, c'est sa seule mesure. La Sage compare la clôture d'hier à celle du même jour l'an passé. Il faut "
            "des mois pour la faire changer d'avis, et il lui arrive de voter seule contre les cinq autres. Moskowitz, "
            "Ooi et Pedersen ont fait des douze derniers mois leur mesure de référence, dans le Journal of Financial "
            "Economics, en 2012.",
        ],
    ),
]
# Sources des portraits et des articles ci-dessous :
# Liu et Tsyvinski, « Risks and Returns of Cryptocurrency », Review of Financial Studies 34(6), 2021 :
#   https://nber.org/papers/w24877
# Moskowitz, Ooi et Pedersen, « Time Series Momentum », Journal of Financial Economics 104(2), 2012, 58 marchés :
#   https://papers.ssrn.com/abstract=2089463
# Detzel, Liu, Strauss, Zhou et Zhu, Financial Management 50(1), 2021, rendements quotidiens du bitcoin :
#   https://ideas.repec.org/a/bla/finmgt/v50y2021i1p107-137.html
# Brock, Lakonishok et LeBaron, Journal of Finance 47(5), 1992, Dow Jones 1897-1986 :
#   https://ideas.repec.org/a/bla/jfinan/v47y1992i5p1731-64.html
# Sullivan, Timmermann et White, Journal of Finance 54(5), 1999 : résultats plus faibles sur 1987-1996.
# Makridakis et al., « The M4 Competition », International Journal of Forecasting 34(4), 2018 :
#   https://econpapers.repec.org/RePEc:eee:intfor:v:34:y:2018:i:4:p:802-808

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
    "nombre de voix pour la hausse sur six. La règle est gelée depuis le 16 décembre 2026, et rien n'y a été réglé "
    "pour coller au passé. C'est ce qui permet de la juger honnêtement.",
]

SOURCES = [
    "Le conseil ne sort pas de nulle part : chaque voix s'appuie sur un travail publié. La Pressée vient de Yukun "
    "Liu et Aleh Tsyvinski (Review of Financial Studies, 2021). Sur le bitcoin, une semaine de hausse en annonce "
    "plus souvent une autre.",
    "La Déléguée, le Saisonnier et la Sage appliquent la tendance de Tobias Moskowitz, Yao Hua Ooi et Lasse "
    "Pedersen (Journal of Financial Economics, 2012). Le Surveillant suit Andrew Detzel et ses coauteurs "
    "(Financial Management, 2021). La Doyenne remonte à William Brock, Josef Lakonishok et Blake LeBaron (Journal "
    "of Finance, 1992).",
    "Pourquoi leur donner le même poids ? Parce que les concours de prévision, comme la compétition M4 de 2018, "
    "placent les combinaisons de méthodes simples parmi les plus précises. Ces travaux disent aussi que les effets "
    "sont faibles, et que les frais les mangent souvent. Bulletin n'en paie pas : il joue.",
]

# Le saviez-vous ? : un fait par numéro, à tour de rôle. Source en commentaire au-dessus de chaque fait daté.
SAVIEZ = [
    # https://bitcoinmagazine.com/culture/ten-years-later-reflection-bitcoins-genesis-and-satoshis-timing
    "Le premier bloc du bitcoin, miné le 3 janvier 2009, contient le titre du Times de ce jour-là : le chancelier "
    "britannique au bord d'un second sauvetage des banques.",
    "Il n'y aura jamais plus de 21 millions de bitcoins. Le protocole l'a fixé dès le départ.",
    # https://www.theblock.co/post/289875/bitcoin-ushers-in-fourth-halving
    "Tous les 210 000 blocs, soit environ tous les quatre ans, la récompense des mineurs du bitcoin est divisée par "
    "deux. Le dernier « halving », le 20 avril 2024, l'a ramenée à 3,125 bitcoins par bloc.",
    "Un satoshi, la plus petite unité du bitcoin, vaut un cent-millionième de bitcoin.",
    # https://fortune.com/article/pizza-bitcoin-day-story-laszlo-hanyecz-papa-johns-pizzas-value/
    "Le 22 mai 2010, un programmeur de Floride a payé deux pizzas 10 000 bitcoins. C'est le premier achat connu "
    "d'un bien réel en bitcoins.",
    # https://www.history.com/this-day-in-history/October-31/satoshi-nakamoto-publishes-a-paper-introducing-bitcoin
    "Le livre blanc du bitcoin, signé Satoshi Nakamoto, a été publié le 31 octobre 2008. Il tient en neuf pages.",
    # https://blockworks.co/news/ethereum-switches-to-proof-of-stake-after-7-years-of-work
    "Le réseau Ethereum a été lancé le 30 juillet 2015.",
    # https://blockworks.co/news/ethereum-switches-to-proof-of-stake-after-7-years-of-work
    "Depuis « la Fusion », le 15 septembre 2022, Ethereum n'est plus miné : il est validé par des détenteurs qui "
    "bloquent leurs ethers. Sa consommation d'électricité a chuté de plus de 99 %.",
    "Un bloc de bitcoin est ajouté en moyenne toutes les dix minutes ; un bloc d'Ethereum toutes les douze secondes.",
    "La plus petite unité de l'ether s'appelle le wei. Il en faut un milliard de milliards pour faire un ether.",
    # https://guinnessworldrecords.com/world-records/696243-first-bitcoin-transaction
    "La première transaction en bitcoins date du 12 janvier 2009. Satoshi Nakamoto a envoyé 10 bitcoins au "
    "programmeur Hal Finney.",
    # https://blog.ethereum.org/2016/07/20/hard-fork-completed
    "En 2016, le piratage de « The DAO » a coupé Ethereum en deux. La chaîne qui a refusé d'effacer le vol "
    "s'appelle depuis Ethereum Classic.",
    # https://www.axios.com/2024/01/10/sec-approves-spot-bitcoin-etfs-after-much-hype
    "Le 10 janvier 2024, le gendarme boursier américain a autorisé onze fonds indiciels adossés à du bitcoin au "
    "comptant.",
    # https://www.theblock.co/post/306812/spot-ethereum-etfs-begin-trading-today-heres-what-you-need-to-know
    "Les fonds indiciels adossés à de l'ether au comptant cotent à New York depuis le 23 juillet 2024. Neuf fonds "
    "ont ouvert le même jour.",
    # https://www.coingecko.com/explain/bitcoin_halving
    "Le premier « halving » du bitcoin, en novembre 2012, a fait passer la récompense des mineurs de 50 à 25 "
    "bitcoins par bloc.",
    # https://www.coingecko.com/explain/bitcoin_halving
    "Si le rythme des blocs se maintient, le prochain « halving » du bitcoin tombera en 2028. La récompense passera "
    "alors à 1,5625 bitcoin par bloc.",
    # https://help.coinbase.com/en/coinbase/getting-started/crypto-education/eip-1559
    "Depuis le 5 août 2021, une partie des frais payés sur Ethereum est détruite à chaque transaction. Ces ethers "
    "disparaissent pour de bon.",
    # https://www.coindesk.com/policy/2021/09/07/bitcoin-now-legal-tender-in-el-salvador-marking-world-first/
    "Le 7 septembre 2021, le Salvador est devenu le premier pays à donner cours légal au bitcoin, aux côtés du "
    "dollar américain.",
    # https://techcrunch.com/2014/02/28/mt-gox-files-for-bankruptcy
    "Le 28 février 2014, la plateforme japonaise Mt. Gox s'est déclarée en faillite. Elle disait avoir perdu "
    "850 000 bitcoins.",
    # https://blockworks.co/news/satoshi-nakamoto-last-online
    "Le dernier message public de Satoshi Nakamoto sur le forum du bitcoin date du 12 décembre 2010. Personne ne "
    "sait qui se cachait derrière ce nom.",
    "Ethereum est le réseau, l'ether sa monnaie. Bulletin parie sur la seconde.",
    "Le bitcoin s'échange jour et nuit, week-ends et jours fériés compris. Aucune séance n'y ferme jamais.",
    "Bulletin retient la clôture de minuit UTC, soit 1 heure du matin à Paris en hiver et 2 heures en été.",
]

# Le carnet : (mois-jour, année, ce qui s'est passé). Sources : celles des faits du saviez-vous ci-dessus, et
# https://www.kraken.com/learn/bitcoin-halving-history pour les halvings de 2012, 2016 et 2020.
CARNET = [
    ("01-03", 2009, "le premier bloc du bitcoin était miné"),
    ("01-10", 2024, "les premiers fonds indiciels au comptant sur le bitcoin étaient autorisés aux États-Unis"),
    ("01-12", 2009, "Satoshi Nakamoto envoyait 10 bitcoins à Hal Finney, la première transaction"),
    ("02-28", 2014, "la plateforme Mt. Gox se déclarait en faillite"),
    ("04-20", 2024, "la récompense des mineurs du bitcoin passait à 3,125 bitcoins par bloc"),
    ("05-11", 2020, "la récompense des mineurs du bitcoin passait de 12,5 à 6,25 bitcoins par bloc"),
    ("05-22", 2010, "deux pizzas étaient payées 10 000 bitcoins en Floride"),
    ("07-09", 2016, "la récompense des mineurs du bitcoin passait de 25 à 12,5 bitcoins par bloc"),
    ("07-20", 2016, "Ethereum se coupait en deux après le piratage de « The DAO »"),
    ("07-23", 2024, "les premiers fonds indiciels sur l'ether au comptant cotaient à New York"),
    ("07-30", 2015, "le réseau Ethereum était lancé"),
    ("08-05", 2021, "Ethereum commençait à détruire une partie de ses frais"),
    ("09-07", 2021, "le Salvador donnait cours légal au bitcoin"),
    ("09-15", 2022, "Ethereum abandonnait le minage : c'était « la Fusion »"),
    ("10-31", 2008, "Satoshi Nakamoto publiait le livre blanc du bitcoin"),
    ("11-28", 2012, "la récompense des mineurs du bitcoin passait pour la première fois de 50 à 25 bitcoins"),
    ("12-12", 2010, "Satoshi Nakamoto laissait son dernier message public sur le forum du bitcoin"),
    ("12-16", 2026, "paraissait le N° 1 de Bulletin"),
]
