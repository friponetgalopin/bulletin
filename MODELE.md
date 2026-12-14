# MODELE — comment Bulletin prévoit

Revue de la littérature, hypothèses retenues ou écartées, règles candidates, résultats et date de gel.
Une source n'est citée qu'après vérification de sa référence et de son résultat principal (résumé ou notice) ;
quand seul le résumé a été lu, c'est précisé.

## Méthode

1. Revue des sources : ce qui est documenté sur la prévisibilité du BTC et de l'ETH, surtout à J+1.
2. Hypothèses : seulement celles qui ont une raison économique (qui paie, pourquoi ça durerait).
3. Règles candidates : peu nombreuses, peu de paramètres ; toutes notées ici, même celles qui échouent.
4. Réglage sur 2017-2021, jugement une seule fois sur 2022-2026, frais SwissBorg compris, face au modèle naïf
   (« demain = aujourd'hui ») et à « acheter au départ et garder ».
5. Gel : la règle retenue, sa version et sa date. Toute modification = nouvelle version, score remis à zéro.

## Revue (14 décembre 2026)

### Le marché est-il prévisible ?

- **Urquhart (2016)**, « The inefficiency of Bitcoin », *Economics Letters* 148, p. 80-82
  ([notice](https://econpapers.repec.org/RePEc:eee:ecolet:v:148:y:2016:i:c:p:80-82)). Sur 2010-2016, les
  rendements du bitcoin sont inefficients (tests de Ljung-Box, des runs, BDS…), mais sur la seconde moitié de
  l'échantillon certains tests concluent à l'efficience : le marché s'en rapproche. Bariviera (2017) attribue
  l'inefficience surtout à la première période ; Nadarajah et Chu (2017) la font disparaître par une simple
  transformation des rendements. *Lu : résumés.*
- Conséquence : ce qui était prévisible aux débuts l'est moins aujourd'hui. Un réglage sur 2017-2021 risque de
  capter un marché plus naïf que celui de 2022-2026 ; c'est justement ce que le découpage teste.

### Ce qui a été trouvé

- **Moskowitz, Ooi et Pedersen (2012)**, « Time series momentum », *Journal of Financial Economics* 104(2),
  p. 228-250 ([notice](https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:228-250)).
  Sur 58 contrats à terme (actions, devises, matières premières, obligations), 1985-2009 : le rendement passé
  d'un actif prédit son rendement futur ; l'effet dure environ un an puis s'inverse en partie. La stratégie à
  12 mois est positive sur chacun des 58 contrats. Explication proposée : réaction lente puis emballement des
  investisseurs ; les spéculateurs gagnent aux dépens des couvreurs. *Lu : résumé et notices.*
- **Liu et Tsyvinski (2021)**, « Risks and Returns of Cryptocurrency », *Review of Financial Studies* 34(6),
  p. 2689-2727 ([NBER w24877](https://nber.org/papers/w24877)). Fort momentum dans le temps sur BTC, ETH et XRP,
  **plus faible pour l'ETH**. L'attention des investisseurs prédit les rendements : pour le BTC, une hausse d'un
  écart-type des recherches Google de la semaine donne +1,84 % de rendement la semaine suivante. Aucune
  exposition aux facteurs boursiers ou macroéconomiques usuels ; coût du minage et ratios « prix/dividende » sans
  effet. Horizon étudié : la semaine, pas le jour. *Lu : résumé et synthèse VoxEU.*
- **Liu, Tsyvinski et Wu (2022)**, « Common Risk Factors in Cryptocurrency », *Journal of Finance* 77(2),
  p. 1133-1177 ([notice](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:2:p:1133-1177)).
  Trois facteurs (marché, taille, momentum) expliquent les rendements des cryptos, 2014-2018. Le momentum
  ne marche que parmi les grosses capitalisations. Porte sur le choix entre des centaines de cryptos : peu
  transposable à un choix entre deux. *Lu : résumé et synthèse Alpha Architect.*
- **Detzel, Liu, Strauss, Zhou et Zhu (2021)**, « Learning and predictability via technical analysis: evidence
  from bitcoin and stocks with hard-to-value fundamentals », *Financial Management* 50(1), p. 107-137
  ([notice](https://econpapers.repec.org/RePEc:bla:finmgt:v:50:y:2021:i:1:p:107-137)). Le rapport du prix à sa
  moyenne mobile prédit le rendement **quotidien** du bitcoin, dans et hors échantillon. Raison donnée : quand la
  valeur fondamentale est impossible à estimer, des investisseurs rationnels apprennent en regardant les prix
  passés, et l'analyse technique en découle. *Lu : résumé seulement.*
- **Akyildirim, Goncu et Sensoy (2021)**, « Prediction of cryptocurrency returns using machine learning »,
  *Annals of Operations Research* 297, p. 3-36 ([dépôt](https://repository.bilkent.edu.tr/items/8f518a9d-24b8-4b2a-a6ea-f17847399ccd/full)).
  Sur les 12 cryptos les plus liquides, quatre classifieurs (régression logistique, SVM, forêts aléatoires,
  réseaux de neurones) devinent la direction du lendemain dans 55 à 65 % des cas en moyenne, avec les prix passés
  et des indicateurs techniques. Les auteurs parlent d'une prévisibilité « limitée ». Aucun frais compté dans ce
  chiffre. *Lu : résumé.*

### Les pièges

- **Harvey, Liu et Zhu (2016)**, « …and the Cross-Section of Expected Returns », *Review of Financial Studies*
  29(1), p. 5-68 ([NBER w20592](https://nber.org/papers/w20592)). Tant de facteurs ont été essayés que le seuil
  usuel (t > 2) ne suffit plus : un nouveau facteur doit passer t > 3. Les auteurs estiment que la plupart des
  résultats publiés en finance sont probablement faux. *Lu : résumé.*
- **Bailey, Borwein, López de Prado et Zhu (2017)**, « The Probability of Backtest Overfitting », *Journal of
  Computational Finance* 20(4) ([SSRN](https://papers.ssrn.com/abstract=2326253)). Mesure la probabilité qu'un
  backtest soit surajusté ; un simple découpage en deux est jugé peu fiable quand on a essayé beaucoup de
  variantes. **Bailey et López de Prado (2014)**, « The Deflated Sharpe Ratio », *Journal of Portfolio
  Management* 40(5), p. 94-107 ([SSRN](https://papers.ssrn.com/abstract=2460551)) : corrige un résultat du nombre
  de stratégies essayées et des rendements non normaux. *Lu : résumés.*
- **Makridakis, Spiliotis et Assimakopoulos (2018)**, « The M4 Competition: Results, findings, conclusion and way
  forward », *International Journal of Forecasting* 34(4), p. 802-808
  ([notice](https://econpapers.repec.org/RePEc:eee:intfor:v:34:y:2018:i:4:p:802-808)). Sur 100 000 séries :
  12 des 17 meilleures méthodes sont des combinaisons de méthodes statistiques simples ; les 6 méthodes
  d'apprentissage automatique pures font moins bien que la référence combinée, une seule bat la méthode naïve.
  *Lu : résumé et synthèses.*

### Noter une prévision

- **Gneiting et Raftery (2007)**, « Strictly Proper Scoring Rules, Prediction, and Estimation », *Journal of the
  American Statistical Association* 102, p. 359-378 ([rapport technique](https://apps.dtic.mil/sti/pdfs/ADA459827.pdf)).
  Une règle de notation « propre » récompense la prévision honnête : on ne gagne rien à annoncer une confiance
  qu'on n'a pas. Le *score d'intervalle* note une fourchette sur sa largeur et sur le fait qu'elle contienne ou
  non la valeur réelle. *Lu : résumé ; formules à recopier depuis l'article.*
- **Brier (1950)** : le score de Brier (écart au carré entre la probabilité annoncée et ce qui arrive, 0 ou 1)
  est la règle propre classique pour une direction annoncée avec une confiance. *Non relu : référence connue.*

### Les frais

- **SwissBorg** : frais d'échange de **0,99 %** au plus pour les comptes Standard depuis le 30 septembre 2025
  ([blog SwissBorg](https://swissborg.com/blog/new-fees-standard-users), [politique tarifaire](https://swissborg.com/legal/pricing-policy)) ;
  moins pour les offres Premium (jetons BORG), avec un remboursement partiel selon le rang de fidélité.
  SwissBorg dit n'ajouter aucun écart de prix ; un comparatif tiers parle de 0,5 à 1,5 % d'écart : non confirmé.
  *Lu : résumés des pages ; montant exact à revoir sur l'application.*

## Ce qu'on en retient

1. **Les frais décident de tout.** À 0,99 % par ordre, un aller-retour coûte environ 2 %. Une règle qui devine
   la direction du lendemain 55 % du temps sur des variations de 2 à 3 % gagne en espérance quelques dixièmes de
   pourcent par jour : bien moins qu'un ordre. Donc **la prévision peut être quotidienne, la consigne ne doit
   presque jamais changer** : « ne rien faire » sera la consigne la plus fréquente, et une règle n'est retenue
   que si elle passe peu d'ordres.
2. **Séparer la prévision et la position.** La prévision J+1 (direction, confiance, fourchette) est publiée et
   notée chaque jour, sans frais. La consigne ne change que quand la position cible change.
3. **La tendance est l'hypothèse la mieux appuyée** : documentée sur des décennies de marchés à terme
   (Moskowitz et al.), retrouvée sur le bitcoin au jour (Detzel et al.) et à la semaine (Liu et Tsyvinski), avec
   deux explications (réaction lente puis emballement ; apprentissage par les prix quand la valeur est
   indéchiffrable).
4. **Plus faible pour l'ETH** (Liu et Tsyvinski) : on s'attend à moins bien faire sur l'ETH.
5. **Peu de règles, toutes comptées.** Chaque variante essayée est notée ici ; avec une poignée de règles et peu
   de paramètres, le découpage 2017-2021 / 2022-2026 reste interprétable.
6. **Pas d'apprentissage automatique** : 55-65 % de bonnes directions sans frais (Akyildirim et al.) ne suffit
   pas à payer 0,99 % par ordre, et M4 montre que les méthodes simples font aussi bien.

## Hypothèses

| Hypothèse | Raison économique | Décision |
|---|---|---|
| Tendance : au-dessus de sa moyenne mobile, le prix continue de monter | réaction lente, apprentissage par les prix | **retenue** |
| Momentum : un rendement passé positif sur quelques semaines annonce la suite | même raison, horizon semaine | **retenue** |
| Rotation BTC/ETH selon le momentum relatif | facteur momentum entre cryptos | **retenue, en dernier** : prouvé sur des centaines de cryptos, pas sur deux |
| Attention (recherches Google) | les nouveaux acheteurs arrivent avec l'attention | écartée : pas de source gratuite et stable au jour |
| Apprentissage automatique | — | écartée : voir point 6 |
| Sentiment, financement des contrats à terme, on-chain | — | écartées pour la v1 : données en plus, risque de surajustement |

## Règles candidates

Budget fictif en USDC, positions possibles : USDC, BTC, ETH, ou un mélange. Frais de 0,99 % sur chaque ordre.

- **R0 — Référence** : tout acheter le premier jour (moitié BTC, moitié ETH) et garder.
- **R1 — Tendance** : pour chaque crypto, investi si le prix de clôture est au-dessus de sa moyenne mobile sur
  *n* jours, sinon en USDC. Une bande de ± *b* % autour de la moyenne évite les allers-retours quand le prix
  la frôle. Paramètres : *n* ∈ {50, 100, 200}, *b* ∈ {0, 5 %}.
- **R2 — Momentum** : investi si le rendement des *k* dernières semaines est positif. *k* ∈ {1, 4, 12}.
- **R3 — Rotation** : tout le budget dans la crypto au meilleur rendement sur *k* semaines, si ce rendement est
  positif ; sinon tout en USDC. *k* ∈ {1, 4, 12}.

Soit 1 + 6 + 3 + 3 = 13 variantes au plus. Chacune est mesurée sur 2017-2021 (à partir du 4 mars 2018, quand la
moyenne sur 200 jours existe). Critère : la valeur finale du budget. La meilleure de chaque famille passe sur
2022-2026, mais **celle qu'on gèle est choisie sur 2017-2021** : la choisir sur 2022-2026 reviendrait à régler
dessus. Le jugement est lancé une seule fois, et noté tel quel ci-dessous.

**La prévision J+1** de chaque jour, pour chaque crypto :
- direction = celle de l'état de la règle (au-dessus de la moyenne : hausse) ;
- confiance = part des jours en hausse dans cet état, mesurée sur 2017-2021 ;
- fourchette à 80 % = quantiles 10 % et 90 % des rendements quotidiens des 30 derniers jours.

Notée par le score de Brier (direction) et le score d'intervalle (fourchette), chacun comparé à un modèle naïf :
pour la direction, la part des jours en hausse sur 2017-2021, quel que soit l'état ; pour la fourchette, les
quantiles 10 % et 90 % de tous les rendements de 2017-2021, sans tenir compte de la volatilité récente.

## Données

Clôtures journalières BTCUSDT et ETHUSDT de Binance (archives publiques, data-api.binance.vision), du
17 août 2017 au 13 décembre 2026 : 3 406 jours pour chacune, aucun jour manquant. Commande : `uv run bulletin prix`.
Les prix sont en USDT, assimilé à l'USDC du budget fictif.

## Résultats (14 décembre 2026, `uv run bulletin backtest`)

Budget de départ = 1, frais de 0,99 % par ordre. « Pire » : la plus forte baisse depuis un sommet. « Frais » :
total payé, en part du budget de départ (il peut dépasser 100 % quand le budget a grossi).

**Réglage, du 4 mars 2018 au 31 décembre 2021**

| Règle | Final | Pire | Ordres | Frais |
|---|---|---|---|---|
| R0 acheter et garder | 4,09 | −81 % | 1 | 1,0 % |
| R1 MM50 ±0 % | 6,16 | −59 % | 139 | 171,1 % |
| **R1 MM50 ±5 %** | **11,87** | −53 % | 44 | 82,6 % |
| R1 MM100 ±0 % | 6,38 | −50 % | 86 | 131,4 % |
| R1 MM100 ±5 % | 9,69 | −50 % | 27 | 42,6 % |
| R1 MM200 ±0 % | 3,41 | −64 % | 57 | 54,3 % |
| R1 MM200 ±5 % | 4,49 | −67 % | 25 | 19,1 % |
| R2 1 sem. | 1,16 | −66 % | 385 | 227,5 % |
| R2 4 sem. | 2,86 | −67 % | 199 | 117,7 % |
| R2 12 sem. | 3,19 | −76 % | 104 | 49,9 % |
| R3 1 sem. | 1,41 | −77 % | 320 | 272,8 % |
| R3 4 sem. | 1,11 | −83 % | 150 | 94,8 % |
| R3 12 sem. | 0,76 | −85 % | 113 | 69,6 % |

Retenue sur le réglage : **R1 MM50 ±5 %**. Seule la famille tendance bat la référence ; le momentum et la
rotation perdent, surtout à cause des frais (plusieurs centaines d'ordres).

**Jugement, du 1er janvier 2022 au 13 décembre 2026** (lancé une fois ; sur cette période le BTC finit au même
prix, 47 723 → 47 601 $, et l'ETH perd 61 %, 3 766 → 1 470 $)

| Règle | Final | Pire | Ordres | Frais |
|---|---|---|---|---|
| R0 acheter et garder | 0,69 | −69 % | 1 | 1,0 % |
| **R1 MM50 ±5 %** | **0,85** | −51 % | 73 | 28,8 % |
| R2 12 sem. | 0,69 | −52 % | 136 | 53,7 % |
| R3 1 sem. | 0,03 | −97 % | 435 | 115,7 % |

- La règle retenue fait mieux que garder (0,85 contre 0,69, soit +23 %) et tombe moins bas (−51 % contre −69 %),
  mais **perd quand même de l'argent** sur une période où l'ETH s'effondre.
- Les frais lui coûtent 0,29 du budget. Sans frais, elle finirait à 1,25 (calculé après coup, pour information :
  ce chiffre ne sert à aucun choix).
- Une seule période de test : l'écart avec la référence n'est pas testé statistiquement.

**Prévision J+1 de la règle retenue, sur 2022-2026**

| | Confiance si haussier / baissier | Brier (naïf) | Fourchette 80 % : contient | Score d'intervalle (fixe) |
|---|---|---|---|---|
| BTC | 53,8 % / 50,8 % | 0,2513 (0,2509) | 77 % | 0,1005 (0,1060) |
| ETH | 54,2 % / 49,0 % | 0,2508 (0,2503) | 75 % | 0,1331 (0,1420) |

- **La direction du lendemain ne vaut rien** : le score de Brier est légèrement moins bon que celui du modèle
  naïf, pour les deux cryptos. C'est ce que la revue laissait attendre au jour près.
- **La fourchette vaut quelque chose** : celle qui suit la volatilité des 30 derniers jours fait mieux que la
  fourchette fixe (−5 % et −6 % sur le score), mais elle est un peu trop étroite (77 % et 75 % au lieu de 80 %).
  La corriger maintenant serait la régler sur la période de jugement : c'est noté, pas corrigé.

## Modèle gelé
