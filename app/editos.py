"""L'avis de la rédaction : trois éditoriaux par situation, écrits à la main (règles dans REDACTION.md).

app/redaction.py choisit la situation du jour, puis l'éditorial à tour de rôle. Champs à remplir : {serie} (en
lettres, majuscule), {crypto}, {agitation}, {v} (le budget) et {g} (le même départ acheté puis gardé).
"""

AVIS = {
    "serie_defaites": [
        (
            "Ne touchez pas au conseil",
            "{serie} soirées perdues, et déjà les mêmes questions : faut-il changer les règles, écarter la Pressée, "
            "donner plus de poids à la Sage ? Non. La règle a été gelée le 16 décembre, avant le premier numéro, et "
            "c'est tout son intérêt.",
            "Une méthode qu'on retouche après chaque défaite finit toujours par coller au passé, et par rater "
            "l'avenir. Le conseil suit la tendance. Il perd quand le marché se retourne, il se rattrape quand elle "
            "dure. On jugera sur la saison.",
        ),
        (
            "Une série ne prouve rien",
            "{serie} soirs sans un pari gagné. Le lecteur s'impatiente, et on le comprend. Mais sur une poignée de "
            "soirées, le hasard suffit à expliquer une série noire, comme il expliquerait une série faste.",
            "Les études sur la tendance la mesurent sur des années et des centaines de paris. C'est à cette échelle "
            "que le conseil sera jugé, et c'est pour cela que sa règle ne bouge pas.",
        ),
        (
            "Le prix du retournement",
            "Le conseil suit la tendance, et quand elle se retourne il a toujours un temps de retard. Ses membres "
            "regardent la semaine, le mois, l'année : ces horizons mettent des jours à changer d'avis.",
            "{serie} soirées perdues, c'est sans doute ce retard qui se paie. Tous les travaux sur la tendance le "
            "disent. Elle perd aux retournements et gagne quand elle dure. Reste à savoir combien durera celle-ci.",
        ),
    ],
    "serie_victoires": [
        (
            "Gardons la tête froide",
            "{serie} soirs de suite, le conseil a vu juste. La tentation est grande d'y voir du talent. Prudence : "
            "sur une poignée de soirées, le hasard suffit à expliquer une série, dans un sens comme dans l'autre.",
            "Ce qui compte, c'est le classement sur la saison face à « rien ne bouge ». Il dira, dans quelques mois, "
            "si la tendance paie. Pas avant.",
        ),
        (
            "Pas de quoi pavoiser",
            "{serie} soirées sans faute. Le conseil a la main heureuse, et sa règle y est pour quelque chose : une "
            "tendance qui dure est le terrain où elle brille.",
            "Le jour où le marché se retournera, les six membres mettront quelques séances à changer d'avis. La série "
            "d'aujourd'hui ne dit rien de ces soirs-là.",
        ),
        (
            "Le marché aide le conseil",
            "Quand le marché garde le même cap plusieurs jours, le conseil a la partie facile. Ses six membres "
            "suivent la tendance, et la tendance, ces jours-ci, ne change pas.",
            "{serie} soirs gagnés de suite disent surtout cela. Le vrai examen viendra au premier retournement. C'est "
            "là qu'on verra si l'avance prise tient.",
        ),
    ],
    "partage": [
        (
            "Le conseil se tait",
            "Trois voix contre trois : pour {crypto}, le conseil n'a pas de majorité, et Bulletin parie que le prix "
            "ne bougera pas. Ce n'est pas une dérobade.",
            "Un vote partagé dit que les horizons se contredisent. La semaine voit monter ce que l'année voit "
            "baisser, ou l'inverse. Le plus honnête est alors de ne rien prédire. Le pari finira à égalité et ne "
            "comptera pas.",
        ),
        (
            "Trois contre trois",
            "Pour {crypto}, le conseil s'est coupé en deux. Les horizons courts et les horizons longs ne racontent "
            "pas la même histoire, et aucun ne l'emporte.",
            "Bulletin parie donc que le cours ne bougera pas. « Rien ne bouge » parie la même chose : la soirée "
            "finira à égalité et ne comptera pas au classement. Une copie blanche, assumée.",
        ),
        (
            "L'abstention a du bon",
            "Aucune majorité pour {crypto} cette nuit. On pourrait reprocher au conseil de se défiler. Ce serait "
            "oublier qu'un vote partagé est déjà une information : le marché n'a pas de direction nette.",
            "Dans ce cas, la règle ne force rien. Le pari reste au prix de la veille et la soirée ne compte pas. "
            "Mieux vaut une copie blanche qu'une réponse tirée au sort.",
        ),
    ],
    "tempete": [
        (
            "Gros temps",
            "Le bitcoin bouge de {agitation} par jour cette semaine, bien plus qu'à l'ordinaire. Par gros temps, le "
            "conseil vise plus loin, car son pari suit l'agitation du mois écoulé.",
            "C'est un pari plus risqué. Pour gagner, le cours doit partir dans le bon sens et parcourir plus de la "
            "moitié du chemin. Quand tout s'agite, le bon sens ne suffit pas toujours.",
        ),
        (
            "Le chemin s'allonge",
            "{agitation} par jour en moyenne cette semaine pour le bitcoin. Le pari du conseil grandit avec "
            "l'agitation : plus le marché a bougé ce mois-ci, plus la cible s'éloigne de la veille.",
            "C'est logique, et c'est risqué. Pour gagner, le cours doit parcourir plus de la moitié de ce chemin. Par "
            "gros temps, le conseil peut avoir raison sur le sens et perdre quand même.",
        ),
        (
            "Le vote ne regarde pas le vent",
            "Le bitcoin bouge de {agitation} par jour cette semaine, bien au-dessus de son habitude. Par ce temps, "
            "les écarts entre le pari et la clôture se creusent, dans un sens comme dans l'autre.",
            "Le conseil n'en tient pas compte dans son vote, et c'est voulu. Ses membres jugent la direction. "
            "L'agitation ne change que la distance du pari, jamais son sens.",
        ),
    ],
    "calme": [
        (
            "Mer d'huile",
            "Le bitcoin ne bouge que de {agitation} par jour cette semaine. Le marché somnole, et le conseil vise "
            "court : quand rien ne bouge, son pari reste près de la veille.",
            "Ces soirées-là se jouent à peu de chose. Un rien suffit à donner raison à l'adversaire.",
        ),
        (
            "Les soirées ingrates",
            "{agitation} par jour en moyenne : le bitcoin traverse une semaine calme. Le conseil vise alors près de "
            "la veille, et chaque pari se joue à peu de chose.",
            "Ce sont les soirées les plus ingrates. « Rien ne bouge », qui parie toujours la veille, n'a jamais autant "
            "raison que quand le marché somnole.",
        ),
        (
            "Éloge de l'ennui",
            "Une semaine sans histoire pour le bitcoin, à {agitation} par jour en moyenne. Le lecteur y verra de "
            "l'ennui. La rédaction y voit le test le plus exigeant du conseil, qui doit viser juste à quelques euros.",
            "Le conseil ne change rien à son vote pour autant. Ses membres regardent la direction, et la direction se "
            "lit aussi dans les semaines tranquilles.",
        ),
    ],
    "budget_devant": [
        (
            "Sortir à temps",
            "Le budget de Bulletin vaut {v} ; celui qui aurait tout acheté au départ et attendu, {g}. L'écart ne doit "
            "rien au flair. Quand le conseil vote la baisse, le budget sort du marché.",
            "L'inverse arrive aussi. Un marché qui repart sans prévenir laisse le budget en caisse pendant que le "
            "cours monte. C'est le prix de la prudence.",
        ),
        (
            "L'avance du budget",
            "{v} pour le budget de Bulletin, {g} pour qui aurait tout acheté au départ et attendu. Le conseil a "
            "réduit la voilure à temps, et l'écart vient de là.",
            "Ce n'est pas une prouesse. Le budget suit le vote, le vote suit la tendance, et il sort quand le marché "
            "baisse depuis un moment. Qu'il reparte d'un coup, et l'avance peut fondre.",
        ),
        (
            "Moins exposé, moins touché",
            "Le budget vaut {v} ce matin. Acheté au départ puis gardé, le même argent vaudrait {g}. La différence "
            "tient à une seule chose, la part placée, qui suit le nombre de voix pour la hausse.",
            "Quand le conseil vote la baisse, le budget garde ses euros. C'est une protection, et elle coûte cher le "
            "jour où le marché remonte sans prévenir.",
        ),
    ],
    "budget_derriere": [
        (
            "Le prix de la prudence",
            "{v} pour Bulletin, {g} pour qui aurait tout acheté au départ et attendu. Le conseil est sorti trop tôt, "
            "ou revenu trop tard : c'est le risque de qui suit la tendance.",
            "La tendance se paie au retournement et se rattrape quand elle dure. Le budget n'a pas dit son dernier "
            "mot.",
        ),
        (
            "Le mauvais tempo",
            "{v} pour Bulletin, {g} pour le même départ acheté et gardé. Le conseil a eu le mauvais tempo, placé "
            "quand le marché cédait ou en caisse quand il reprenait.",
            "C'est le défaut connu des règles de tendance, qui arrivent toujours un peu après le mouvement. La "
            "rédaction le savait en gelant la règle le 16 décembre. Elle ne la changera pas pour rattraper le retard.",
        ),
        (
            "Juger sur la durée",
            "Le budget de Bulletin vaut {v}, contre {g} pour qui aurait acheté au départ sans plus rien toucher. Sur "
            "quelques semaines, l'écart ne veut pas dire grand-chose.",
            "Ce qui compte est la saison entière, avec ses hausses, ses baisses et ses retournements. Le conseil sort "
            "du marché dans les longues baisses. C'est là qu'on verra s'il mérite sa place.",
        ),
    ],
    "defaut": [
        (
            "Battre « rien ne bouge »",
            "Battre « rien ne bouge » est plus difficile qu'il n'y paraît. Parier que demain ressemblera à "
            "aujourd'hui est une stratégie redoutable, car le cours bouge rarement de beaucoup en une nuit.",
            "Le conseil, lui, prend un risque à chaque séance, et le paie souvent. Son but tient en une ligne : "
            "gagner plus souvent que son adversaire sur la saison.",
        ),
        (
            "Le meilleur adversaire",
            "« Rien ne bouge » ne réfléchit pas, ne vote pas, ne se trompe jamais de beaucoup. Il parie chaque soir "
            "que le cours de demain sera celui d'aujourd'hui, et c'est souvent presque vrai.",
            "Le battre plus d'une fois sur deux serait déjà un exploit. Les chercheurs qui ont tenté de prévoir le "
            "bitcoin au jour le jour s'y sont souvent cassé les dents. Le conseil essaie quand même, chaque nuit.",
        ),
        (
            "Pourquoi une règle gelée",
            "La règle du conseil n'a pas changé depuis le 16 décembre 2026, et elle ne changera pas. Une règle qu'on "
            "retouche après coup finit toujours par coller au passé.",
            "Ce journal préfère une règle simple jugée honnêtement à une règle savante ajustée chaque semaine. Le "
            "classement face à « rien ne bouge » dira, sur la saison, ce qu'elle vaut.",
        ),
    ],
}
