# MODELE — ce qu'on sait sur la prévision des cryptos, et le modèle de Bulletin

**État au 16 décembre 2026 : revue faite ; règle version 1 (pari, barème, consigne) gelée, voir §7.**

Chaque source indique ce qui en a été lu : en général la notice et le résumé, rarement le texte entier. Une
source non relue jusqu'au bout peut être citée de travers sur les détails. Les pistes qui ne mènent à rien sont
gardées, avec la raison.

Sommaire : 1. Comment marchent BTC et ETH · 2. Ce qui fait bouger les prix · 3. Peut-on les prédire ? ·
4. Comment réagir · 5. Les pièges · 6. Bilan.

## 1. Comment marchent BTC et ETH

- **Bitcoin.** L'offre est fixée par le code : 21 millions au plus, et la récompense des mineurs est divisée par
  deux environ tous les quatre ans (le « halving » ; le dernier date d'avril 2024). La sécurité repose sur la
  preuve de travail : des mineurs dépensent de l'électricité pour valider les blocs. Le bitcoin ne verse aucun
  revenu : sa valeur ne repose que sur ce que d'autres paieront plus tard.
- **Ether.** Pas de plafond fixe. Depuis août 2021 (mise à jour EIP-1559), une partie des frais de chaque
  transaction est détruite. Depuis septembre 2022 (« la Fusion »), le réseau est sécurisé par preuve d'enjeu : des
  validateurs immobilisent des ETH, et l'émission nouvelle a baissé d'environ 88 % (de ~13 000 à ~1 700 ETH par
  jour, [ethereum.org](https://ethereum.org/upgrades/merge/issuance/)). Selon l'activité du réseau, l'offre totale
  baisse ou monte : la destruction ne compense l'émission qu'au-dessus d'environ 16 gwei de frais. Les chiffres
  publiés divergent selon la période ([The Block](https://www.theblock.co/amp/post/227426/ethereum-supply-100000-ether-merge),
  [Investing.com](https://www.investing.com/analysis/ethereum-why-has-the-supply-increased-since-the-merge-200629963)).
  Une étude d'événement sur la Fusion conclut à une offre en baisse sur août-octobre 2022
  ([arXiv 2210.13655](https://arxiv.org/pdf/2210.13655)). *Lu : résumés et pages officielles.*
- **Où ça s'échange.** Sur des plateformes centralisées (Binance, Coinbase, SwissBorg…), 24 h/24, 7 j/7, avec des
  produits à effet de levier (contrats « perpétuels ») et, depuis janvier 2024 aux États-Unis, des ETF au comptant.

## 2. Ce qui fait bouger les prix

### Les marchés financiers et la politique monétaire

- **Les cryptos suivent de plus en plus les actions.** Le FMI mesure une corrélation entre les rendements
  quotidiens du bitcoin et du S&P 500 de 0,01 avant 2020, de 0,36 en 2020-2021 ; la volatilité de BTC et ETH est
  4 à 8 fois plus liée à celle des indices américains qu'en 2017-2019
  ([FMI, blog 2022](https://www.imf.org/en/blogs/articles/2022/01/11/crypto-prices-move-more-in-sync-with-stocks-posing-new-risks),
  [note de stabilité](https://www.imf.org/en/publications/global-financial-stability-notes/issues/2022/01/10/cryptic-connections-511776)).
  Les liens se resserrent pendant les crises. *Lu : blog et résumé.*
- **Les taux de la Fed : résultats contradictoires.** Une étude trouve que les hausses de taux surprises font
  baisser BTC et ETH et que les annonces augmentent la volatilité ([arXiv 2302.10252](https://arxiv.org/pdf/2302.10252)) ;
  la Fed de New York trouve au contraire le bitcoin insensible aux nouvelles monétaires, sur données
  intra-journalières ([Staff Report 1052](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1052.pdf)).
  Ce qui revient partout : les annonces augmentent la volatilité ; le sens du prix dépend de la période.
  *Lu : résumés.*
- **Le dollar, l'inflation, l'or** : effets faibles ou instables selon les études ; ce sont surtout des travaux de
  thèse ou de revues mineures. *Non retenu comme preuve.*

### L'argent qui entre et qui sort

- **ETF au comptant (depuis 2024).** Une étude trouve que les flux nets des ETF « expliquent » 95 % du niveau du
  prix, mais aussi que la hausse du prix précède les volumes : la causalité va probablement dans les deux sens
  (Mazur et Polyzos, *Journal of Alternative Investments*, 2025, [notice](https://zuscholars.zu.ac.ae/works/7267)).
  Une autre trouve un effet à court terme seulement (Shalvardjiev, *Economic Studies*, 2026,
  [notice](https://ideas.repec.org/a/bas/econst/y2026i2p175-196.html)). Les flux suivent le prix de la semaine
  passée plus qu'ils ne prédisent le suivant. *Lu : résumés.*
- **Stablecoins et manipulation.** Griffin et Shams (*Journal of Finance*, 2020) montrent qu'en 2017-2018 des
  achats en Tether, venant d'une seule entité et placés juste après les baisses, sont suivis de fortes hausses :
  moins de 1 % des heures concentrent la moitié de la hausse du bitcoin. Ils y voient de la monnaie non adossée
  qui gonfle les prix ([notice](https://econpapers.repec.org/RePEc:bla:jfinan:v:75:y:2020:i:4:p:1913-1964)).
  Contesté par Tether. *Lu : résumé et presse.*
- **Faux volumes.** Sur les plateformes non régulées, plus de 70 % du volume annoncé serait fictif (Cong, Li,
  Tang et Yang, « Crypto Wash Trading », *Management Science*, 2023,
  [notice](https://econpapers.repec.org/RePEc:inm:ormnsc:v:69:y:2023:i:11:p:6427-6454)). Conséquence pour nous :
  ne pas se fier aux volumes. *Lu : résumé.*

### Le levier

- Les contrats perpétuels permettent de parier avec 10, 50 ou 100 fois sa mise. Quand le prix bouge contre ces
  paris, les plateformes vendent de force, ce qui fait encore bouger le prix : des cascades de liquidations.
  La mécanique est étudiée ([arXiv 2603.09164](https://arxiv.org/pdf/2603.09164)) ; en revanche, que les taux de
  financement **prédisent** les rendements ne repose que sur des blogs de praticiens et des épisodes isolés.
  *Piste non concluante.*

### L'attention et le sentiment

- **Recherches Google et Wikipédia.** Kristoufek (*Scientific Reports*, 2013) : corrélation de 0,88 entre le prix
  du bitcoin et les recherches Google en 2011-2013 ; l'attention accompagne bulles et krachs dans les deux sens
  ([article](https://www.nature.com/doifinder/10.1038/srep03415)). Liu et Tsyvinski (2021) : une hausse d'un
  écart-type des recherches de la semaine annonce +1,84 % la semaine suivante (voir §3). *Lu : résumés.*
- **Twitter.** Kraaijeveld et De Smedt (2020) trouvent que le sentiment sur Twitter a un pouvoir prédictif sur les
  rendements de 9 cryptos, et signalent la présence de robots qui faussent la mesure
  ([notice](https://ideas.repec.org:443/a/eee/intfin/v65y2020ics104244312030072x.html)). Les travaux suivants
  rappellent qu'un indicateur de sentiment mal construit regarde souvent le futur sans le vouloir.
  *Lu : résumés. Données difficiles à obtenir aujourd'hui.*

### Les « fondamentaux »

- **Coût de production.** Hayes (2015, 2019) : le prix tournerait autour du coût marginal du minage
  ([notice](https://econpapers.repec.org/RePEc:taf:apeclt:v:26:y:2019:i:7:p:554-560)). Kristoufek (2020) et
  Fantazzini et Kolodin (2020) trouvent que le coût ne suit pas le prix, c'est plutôt l'inverse : quand le prix
  monte, plus de mineurs arrivent. *Contesté.*
- **Halving.** Une étude par contrôle synthétique attribue au halving de 2024 environ un cinquième de la hausse
  sur 17 mois, et ne trouve aucun effet pour celui de 2020 ([arXiv 2511.05512](https://arxiv.org/abs/2511.05512),
  prépublication). Une étude d'événement voit des rendements et une volatilité anormaux autour des halvings, plus
  faibles à chaque cycle ([MDPI 2025](https://www.mdpi.com/1911-8074/18/5/242)). Avec 4 halvings, impossible de
  conclure. *Non concluant.*
- **Données « on-chain ».** Le MVRV compare le prix au prix moyen auquel chaque bitcoin a bougé pour la dernière
  fois (donc, en gros, si les détenteurs sont en gain). Grobys, Näsman et Sandretto (*Research in International
  Business and Finance*, 2026) trouvent que des signaux MVRV et NUPL achetés « contre la foule » battent
  l'achat-conservation sur trois cycles ([mémoire lié](https://osuva.uwasa.fi/handle/11111/4562)). Trois cycles,
  c'est très peu, et les données sont payantes. *Prometteur, à confirmer.*

## 3. Peut-on prédire les prix ?

### Le marché est-il efficient ?

- Urquhart (2016) : le bitcoin était inefficient à ses débuts, et le devient de moins en moins
  ([notice](https://econpapers.repec.org/RePEc:eee:ecolet:v:148:y:2016:i:c:p:80-82)). L'exposant de Hurst (qui
  mesure si une hausse a tendance à être suivie d'une hausse) s'est rapproché de 0,5, la valeur du hasard pur,
  après 2013-2014, à mesure que la liquidité augmentait ; la volatilité, elle, garde une longue mémoire
  (Takaishi et Adachi, [arXiv 1902.09253](https://arxiv.org/pdf/1902.09253v1.pdf) ; Bariviera,
  [arXiv 1709.08090](https://arxiv.org/pdf/1709.08090)). *Lu : résumés.*
- À retenir : **le prix est presque imprévisible au jour le jour ; l'agitation, elle, est prévisible.**

### Les séries temporelles classiques

- **Volatilité (GARCH).** Les périodes agitées se suivent : c'est le résultat le plus solide de toute la
  littérature, retrouvé sur le bitcoin dans toutes les études vues. Le sens de l'effet « mauvaise nouvelle =
  plus de volatilité », classique sur les actions, est inversé ou absent selon les études
  ([arXiv 2010.07402](https://arxiv.org/pdf/2010.07402), [UKM 2023](https://ukm.my/jqma/wp-content/uploads/2023/07/Paper6.pdf)).
  Utile pour une **fourchette**, pas pour une direction. *Lu : résumés.*
- **Prix (ARIMA et cie)** : n'apportent presque rien sur des rendements proches du hasard ; non creusé.

### Tendance et momentum

- **Sur tous les marchés.** Moskowitz, Ooi et Pedersen (*Journal of Financial Economics*, 2012) : sur 58 marchés à
  terme, 1985-2009, un actif qui a monté sur 12 mois continue en moyenne de monter, et la stratégie gagne sur
  chacun des 58 ([notice](https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:228-250)).
  Explication : on réagit lentement aux nouvelles, puis on s'emballe. *Lu : résumé.*
- **Sur les cryptos.** Liu et Tsyvinski (*Review of Financial Studies*, 2021) : fort momentum à l'échelle de la
  semaine sur BTC, plus faible sur ETH ([NBER w24877](https://nber.org/papers/w24877)). Liu, Tsyvinski et Wu
  (*Journal of Finance*, 2022) : le momentum existe parmi les grosses cryptos, pas les petites
  ([notice](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:2:p:1133-1177)). Detzel et al.
  (*Financial Management*, 2021) : l'écart entre le prix et sa moyenne mobile prédit le rendement quotidien du
  bitcoin, y compris hors échantillon ([notice](https://econpapers.repec.org/RePEc:bla:finmgt:v:50:y:2021:i:1:p:107-137)).
  *Lu : résumés.*

### Les méthodes des traders boursiers appliquées aux cryptos

- **Sur les actions, l'histoire.** Brock, Lakonishok et LeBaron (1992) trouvent que des règles de moyennes
  mobiles battaient le marché sur 90 ans d'indice Dow Jones. Sullivan, Timmermann et White (*Journal of Finance*,
  1999) reprennent près de 8 000 variantes en corrigeant du fait d'en avoir essayé autant : le résultat tient
  sur la période d'origine, **mais pas sur 1987-1996** ([notice](https://econpapers.repec.org/RePEc:bla:jfinan:v:54:y:1999:i:5:p:1647-1691)).
  Leçon : une règle qui marchait cesse souvent de marcher une fois connue. *Lu : résumé.*
- **Sur les cryptos.** Hudson et Urquhart (*Annals of Operations Research*, 2021) testent 14 919 règles
  techniques : beaucoup restent significatives même corrigées des essais multiples, avec moins de grosses chutes
  que l'achat-conservation — **mais hors échantillon, plus aucune prévisibilité pour le bitcoin**, alors qu'il en
  reste sur d'autres cryptos ([article](https://link.springer.com/article/10.1007/s10479-019-03357-1)).
  *Lu : résumé.*
- **Fibonacci, vagues d'Elliott, supports et résistances.** Presque aucune étude sérieuse ; celles qui existent
  ne trouvent pas que les niveaux de Fibonacci soient plus souvent respectés que n'importe quels autres, et les
  vagues d'Elliott ne sont pas testables tant leur comptage est libre ([thèse City University](https://openaccess.city.ac.uk/id/eprint/18945/1/441530.pdf)).
  *Écarté.*
- **Effets de calendrier** (lundi, week-end) : instables, apparaissent et disparaissent selon les périodes
  ([UNED](https://portalcientifico.uned.es/documentos/653bfc548e0df037b36df52b?lang=eu)). *Écarté.*

### Les modèles de « valeur juste »

- **Stock-to-flow** (prix expliqué par la rareté, PlanB, 2019) : ses prévisions de 2021-2022 ont échoué, et les
  tests statistiques ne trouvent pas la relation de long terme qu'il suppose ; la rareté du bitcoin étant
  connue d'avance, elle ne peut pas expliquer seule les variations ([revue Amdax, partie III](https://medium.com/burgercrypto-com/reviewing-modelling-bitcoins-value-with-scarcity-part-iii-the-fall-of-cointegration-ec5a8267098a)).
  *Écarté.*
- **Loi de puissance** (le prix suit une droite en fonction du temps sur un graphique log-log, Santostasi) :
  s'ajuste bien au passé, mais une loi log-normale s'ajuste aussi bien, et un test de distribution rejette la loi
  de puissance ([arXiv 2605.21316](https://arxiv.org/html/2605.21316), prépublication). Donne une tendance de
  très long terme, avec une marge d'erreur énorme. *Pas utile à J+1.*
- **Loi de Metcalfe** (valeur proportionnelle au carré du nombre d'utilisateurs) combinée à LPPLS : voir
  ci-dessous.

### La géométrie et la physique des bulles

- **LPPLS** (Sornette) : une bulle se repère à une hausse qui accélère, avec des oscillations de plus en plus
  rapprochées, jusqu'à un point de rupture. Des travaux de l'ETH Zurich datent les bulles du bitcoin de 2012 à
  2018 et donnent des alertes avant certains krachs, mais la date exacte reste incertaine et l'indicateur
  quotidien rate certaines bulles ([arXiv 1803.05663](https://arxiv.org/pdf/1803.05663),
  [arXiv 1905.09647](https://arxiv.org/pdf/1905.09647)). *Intéressant comme alerte, pas comme prévision.*
- **Topologie des données** (homologie persistante) : Gidea et al. (*Physica A*, 2020) détectent des signaux
  d'alerte avant le krach de fin 2017 sur BTC, ETH, LTC et XRP ([arXiv 1809.00695](https://arxiv.org/pdf/1809.00695)).
  Une étude de 2023 relie ces signaux à LPPLS. Fausses alertes fréquentes, un seul krach testé. *Non concluant.*
- **Fractales** (exposants de Hurst multifractals) : voir l'efficience plus haut ; décrit le marché, ne le
  prédit pas.

### L'apprentissage automatique

- Akyildirim, Goncu et Sensoy (*Annals of Operations Research*, 2021) : 55 à 65 % de bonnes directions du
  lendemain sur 12 cryptos, sans frais ([dépôt](https://repository.bilkent.edu.tr/items/8f518a9d-24b8-4b2a-a6ea-f17847399ccd/full)).
- Les réseaux LSTM : beaucoup d'études publiées, souvent avec un seul découpage entraînement/test, le meilleur
  modèle choisi parmi plusieurs sur ce même test, et parfois des données du futur glissées par erreur ; un LSTM
  de 2018 souvent cité ne trouvait que 52 % de bonnes directions ([arXiv 2606.00071](https://arxiv.org/pdf/2606.00071),
  [arXiv 2407.17930](https://arxiv.org/pdf/2407.17930)). *Lu : résumés.*
- **Modèles de fondation** (Chronos, TimesFM, entraînés sur des millions de séries) : sur les rendements
  quotidiens d'actions de 94 pays, ils font **moins bien** que des modèles simples à arbres (R² hors échantillon
  de −1,4 % et −2,8 %, directions à peine au-dessus de 50 %) ; ceux entraînés sur des données financières font
  mieux ([arXiv 2511.18578](https://arxiv.org/html/2511.18578v1)). Rien de solide sur les cryptos. *Lu : résumé.*
- Compétition M4 (Makridakis et al., 2018) : sur 100 000 séries, les combinaisons de méthodes statistiques
  simples battent les méthodes d'apprentissage pures ([notice](https://econpapers.repec.org/RePEc:eee:intfor:v:34:y:2018:i:4:p:802-808)).

## 4. Comment réagir aux prix

- **Nos biais.** La théorie des perspectives (Kahneman et Tversky, 1979) : une perte pèse environ deux fois plus
  qu'un gain du même montant. D'où l'« effet de disposition » : on vend trop tôt ce qui monte et on garde ce
  qui baisse. Il est mesuré chez les détenteurs de bitcoin, plus fort depuis 2017 (Schatzmann et Haslhofer,
  *Digital Finance*, 2023, [arXiv 2010.12415](https://arxiv.org/abs/2010.12415)). *Lu : résumé.*
- **Ce qui arrive aux particuliers.** La BRI : sur août 2015-décembre 2022, la majorité des utilisateurs
  d'applications crypto ont perdu de l'argent sur leur bitcoin, dans presque tous les pays ; ils achètent surtout
  après les hausses ([Bulletin 69](https://www.bis.org/publ/bisbull69.htm)). *Lu : résumé.*
- **Tout d'un coup ou petit à petit ?** Vanguard : sur les marchés d'actions 1976-2022, investir d'un coup bat
  l'investissement étalé environ deux fois sur trois, parce que le marché monte plus souvent qu'il ne baisse ;
  l'étalement réduit en échange le regret d'avoir acheté au sommet ([étude](https://corporate.vanguard.com/content/dam/corp/research/pdf/lump_sum_vs_cost_averaging.pdf)).
  Non testé sur les cryptos.
- **Combien miser.** Le critère de Kelly donne la mise qui maximise la croissance à long terme ; en mise pleine,
  la probabilité de perdre un jour la moitié de son capital est de 50 % (Thorp, cité dans
  [PMC9955835](https://pmc.ncbi.nlm.nih.gov/articles/PMC9955835)). En pratique on mise une fraction de Kelly. Rien
  de solide spécifique aux cryptos.
- **Réduire quand ça s'agite.** Moreira et Muir (*Journal of Finance*, 2017) : baisser sa position quand la
  volatilité monte améliorait le rendement par unité de risque sur les actions ([NBER w22208](https://www.nber.org/papers/22208)) ;
  des travaux plus récents trouvent que l'avantage disparaît souvent une fois les frais comptés. Aucune étude
  sérieuse sur les cryptos. *Piste à garder : c'est la volatilité, prévisible, qui est utilisée.*
- **Rééquilibrer entre BTC et ETH.** On garde des parts fixes (par exemple 50/50) et on revend un peu de celui
  qui a monté pour racheter celui qui a baissé. Sans rien prévoir, on vend haut et on achète bas.
  - *La théorie.* Fernholz et Shay (1982) puis Booth et Fama (*Financial Analysts Journal*, 1992,
    [notice](https://rpc.cfainstitute.org/research/financial-analysts-journal/1992/faj-v48-n3-26)) : un panier
    rééquilibré croît plus vite que la moyenne de ses éléments, d'environ ½ × (moyenne des variances − variance
    du panier). C'est le « rendement de diversification », appelé aussi « pompage de volatilité » ; Shannon l'aurait
    présenté dans les années 1960 (non vérifié). Cover (*Mathematical Finance*, 1991,
    [article](https://isl.stanford.edu/~cover/papers/universal_portfolios.pdf)) en tire une méthode qui fait à
    long terme presque aussi bien que le meilleur rééquilibrage choisi après coup. *Lu : notices et résumés.*
  - *D'où vient le gain.* Willenbrock (*FAJ*, 2011, [arXiv 1109.1256](https://arxiv.org/abs/1109.1256)) : du
    rééquilibrage lui-même, qui vend ce qui a pris du poids. Cuthbertson, Hayley, Motson et Nitzsche (2016,
    [texte](https://openaccess.city.ac.uk/id/eprint/13733/1/What%20Does%20Rebalancing%20Really%20Achieve%204-Feb-2016.pdf)) :
    le surplus de croissance s'explique entièrement par la volatilité plus faible du panier, ce n'est pas un gain
    gratuit. Chambers et Zdanowicz (2014, [texte](https://www.hec.ca/finance/Fichier/Chambers2014.pdf)) : ce
    n'est pas une source fiable de rendement en plus. *Lu : résumés.*
  - *Le revers.* Rééquilibrer, c'est parier que l'écart entre les deux se résorbe : l'inverse du momentum. Quand
    l'un décroche durablement, on rachète sans cesse le perdant. Sur nos prix, l'ETH valait 0,0705 BTC le
    17 août 2017 et 0,0309 BTC le 13 décembre 2026 : il a perdu 56 % face au BTC.
  - *Ce que ça donne sur BTC et ETH (notre calcul, prix Binance quotidiens août 2017-décembre 2026).* Volatilité
    annuelle 67 % (BTC), 87 % (ETH), 73 % pour un panier 50/50 ; corrélation quotidienne 0,80. Plafond théorique
    du gain : environ 3,4 % par an, avant frais et en rééquilibrant en continu. Il est faible parce que les deux
    bougent ensemble : les 199 jours où le BTC a perdu plus de 5 %, l'ETH a baissé 192 fois (−9 % en moyenne).
  - *Sur les cryptos.* Pas d'étude sérieuse trouvée. Sornmayura et al. (*Journal of Financial Business
    Review*, 2024, [texte](https://www.gatrenterprise.com/GATRJournals/JFBR/pdf_files/JFBR-Vol-8(4)/1.Sutta%20Sornmayura.pdf))
    trouvent un meilleur rapport rendement/risque en rééquilibrant chaque jour ; revue peu connue, traitement des
    frais non vérifié. Un article de 2024 sur la valeur du bitcoin avec rééquilibrage
    ([notice](https://ideas.repec.org/a/eee/ecofin/v74y2024ics1062940824001852.html)) n'a pas été lu. Les chiffres
    des blogs (« 2 à 3 % par an en rééquilibrant BTC/ETH chaque mois ») ne citent pas de source. 
  - *Combien de rééquilibrages avec 0,99 % de frais (notre simulation, 14 décembre 2026).* 4 000 trajectoires de
    10 ans, faites de jours BTC/ETH réels tirés au hasard (même agitation, mêmes sauts, même corrélation), avec
    la même tendance moyenne pour les deux : ça isole l'effet du rééquilibrage, ce n'est pas un test sur
    l'histoire. Comparé à « acheter 50/50 et garder » :
    | Rythme | Échanges par an | Gain par an, moyenne | Gain par an, cas médian | Fait mieux |
    |---|---|---|---|---|
    | chaque jour | 365 | −1,0 % | +0,2 % | 54 % des cas |
    | chaque semaine | 52 | −0,1 % | +1,2 % | 64 % |
    | chaque mois | 12 | +0,3 % | +1,5 % | 67 % |
    | chaque trimestre | 4 | +0,4 % | +1,5 % | 68 % |
    | écart de plus de 5 points | 5,4 | +0,3 % | +1,5 % | 68 % |
    | écart de plus de 10 points | 1,5 | +0,4 % | +1,5 % | 68 % |
    | écart de plus de 20 points | 0,3 | +0,4 % | +1,3 % | 64 % |
    Au-delà d'une douzaine d'échanges par an, les frais mangent le gain. Entre 1 et 12, le résultat change
    peu. La moyenne est bien sous la médiane : dans un tiers des cas, l'un des deux décroche et le
    rééquilibrage perd nettement. Un tirage avec des variations « normales » au lieu des jours réels donne
    presque les mêmes chiffres.
- **Piste discutée, rien de conclu : tendance et rééquilibrage sur deux étages** (14 décembre 2026). Ce n'est
  pas un choix de modèle, juste une structure à examiner.
  ```
  Budget
   ├─ étage 1, tendance : combien en crypto, combien en USDC
   └─ étage 2, rééquilibrage : BTC/ETH à 50/50 dans la part crypto, échange au-delà d'un écart (ex. 60/40)
  ```
  - *Pourquoi ça peut se compléter.* La tendance protège des baisses générales, que le rééquilibrage subit ; le
    rééquilibrage récupère un peu des sauts entre BTC et ETH, que la tendance ignore. Une règle qui suit le
    mouvement et une règle à contre-courant gagnent rarement en même temps (Asness, Moskowitz et Pedersen,
    « Value and Momentum Everywhere », *Journal of Finance*, 2013 ; cité de mémoire, non relu).
  - *Ce qui se contredit.* Une tendance entre BTC et ETH (passer sur celui qui monte le plus) est l'inverse du
    rééquilibrage : il faut choisir. Le momentum entre cryptos est documenté sur des centaines de pièces (Liu,
    Tsyvinski et Wu, 2022), pas entre deux. Rééquilibrer entre crypto et USDC (le « démon de Shannon » d'origine,
    plafond théorique ≈ 5,6 %/an avec la volatilité du BTC, notre calcul : σ²/8) rachète la crypto quand elle
    baisse, alors que la tendance la vend : là aussi, choisir.
  - *Frais.* Le rééquilibrage coûte peu (1 ou 2 échanges par an sur une petite part). La tendance coûte cher :
    chaque sortie et chaque retour déplacent toute la part crypto, ≈ 2 % l'aller-retour.
  - *Pas mesuré.* Le tirage de jours au hasard détruit les tendances ; mesurer l'étage 1 demande l'histoire dans
    l'ordre ou un tirage par blocs de plusieurs mois. À faire, éventuellement, au moment de construire le modèle.
- **Les frais.** SwissBorg : 0,99 % par échange sur un compte Standard depuis le 30 septembre 2025, moins en
  Premium ([blog SwissBorg](https://swissborg.com/blog/new-fees-standard-users)) ; un écart de prix possible,
  non confirmé. Toute stratégie qui passe beaucoup d'ordres est condamnée à ce tarif.

## 5. Les pièges

- **Essayer trop de choses.** À force de tester des règles, l'une finit par marcher par hasard. Harvey, Liu et Zhu
  (*Review of Financial Studies*, 2016) : un nouveau facteur doit passer un seuil de significativité bien plus
  haut que d'habitude (t > 3 au lieu de 2), et la plupart des résultats publiés seraient faux
  ([NBER w20592](https://nber.org/papers/w20592)). Bailey, Borwein, López de Prado et Zhu (2017) mesurent la
  probabilité qu'un backtest soit surajusté ([SSRN](https://papers.ssrn.com/abstract=2326253)) ; Bailey et López
  de Prado (2014) corrigent un résultat du nombre d'essais ([SSRN](https://papers.ssrn.com/abstract=2460551)).
- **Regarder le futur sans le vouloir** : indicateur calculé avec le prix de clôture du jour même, sentiment
  mesuré après coup, données corrigées a posteriori.
- **Peu de cycles.** Les cryptos n'ont que 3 ou 4 grands cycles : toute conclusion sur « le cycle » repose sur
  presque rien.
- **Le marché change.** Ce qui marchait en 2017 (Tether, faible liquidité, peu de professionnels) ne marche
  plus forcément depuis les ETF de 2024.
- **Noter honnêtement une prévision.** Brier (1950) pour une direction annoncée avec une probabilité ; Gneiting
  et Raftery (*JASA*, 2007) pour une fourchette, notée sur sa largeur et sur le fait qu'elle contienne ou non la
  vraie valeur ([rapport](https://apps.dtic.mil/sti/pdfs/ADA459827.pdf)).

## 6. Bilan

| | Ce que dit la littérature | Pour Bulletin à J+1 |
|---|---|---|
| **Marche** | La volatilité se prévoit (les périodes agitées se suivent) | Une fourchette qui s'élargit quand ça s'agite |
| **Marche un peu** | Tendance et momentum, sur des semaines ; plus faible sur ETH ; s'affaiblit avec le temps | Une direction légèrement au-dessus du hasard, au mieux |
| **Marche un peu** | Rééquilibrage BTC/ETH : petit gain sans prévoir le sens (≈ 3,4 %/an au plus, avant frais), perdant si l'un décroche | Une consigne « échanger » rare, déclenchée par un écart de parts |
| **Marche un peu** | Attention (Google) et on-chain (MVRV), sur peu de cycles | Données difficiles ou payantes |
| **Incertain** | Taux de la Fed, ETF, halving, levier | Effets réels mais instables, souvent causés par le prix lui-même |
| **Alerte, pas prévision** | LPPLS, topologie : repérer qu'une bulle est fragile | Pas de date fiable |
| **Ne marche pas** | Fibonacci, Elliott, calendrier, stock-to-flow | — |
| **Décevant** | Apprentissage automatique et modèles de fondation : 50-60 % de bonnes directions, sans frais | Ne paie pas 0,99 % par ordre |
| **Contre nous** | Frais, biais des particuliers, faux volumes | Peu d'ordres ; ne pas utiliser les volumes |

Tranché le 16 décembre (§7) : une valeur pariée, sans fourchette ; seules les clôtures BTC et ETH sont utilisées.
Question d'origine : ce qu'on affiche comme prévision (direction ou seulement fourchette),
et quelles données on accepte d'utiliser.

## 7. La règle de Bulletin

**Version 1, gelée le 16 décembre 2026** : pari et consigne dans `app/regle.py`, barème dans `app/note.py`.

En base, la règle à 6 voix porte la version « 2 » : le N° 1 du 16 décembre 2026 était déjà en ligne, parié avec 5 voix
(version « 1 »). Son pari reste tel quel ; seul le commentaire du vote est recompté avec 6 voix à l'affichage.

**Version 3, 26 décembre 2026** (Fripon) : le pari et le barème ne changent pas, seule la consigne change (seuil d'une
demi-voix, ci-dessous). Le score continue donc sans repartir de zéro ; les paris enregistrés à partir de ce jour
portent la version « 3 ».

### Le pari : un vote de 6 voix

Chaque jour, pour chaque crypto, 6 voix votent hausse (+1) ou baisse (−1), à poids égal :

| Voix | BTC | ETH | Source (§3) |
|---|---|---|---|
| semaine | variation du BTC sur 7 jours | **la même, celle du BTC** | Liu et Tsyvinski, 2021 |
| mois | variation sur 30 jours | variation sur 30 jours | même famille, horizon intermédiaire |
| trimestre | variation sur 90 jours | idem | Moskowitz, Ooi et Pedersen, 2012 (1 à 12 mois) |
| tendance | clôture face à sa moyenne sur 50 jours | idem | Detzel et al., 2021 |
| grande tendance | clôture face à sa moyenne sur 200 jours | idem | Brock, Lakonishok et LeBaron, 1992 |
| année | variation sur 365 jours | idem | Moskowitz, Ooi et Pedersen, 2012 |

```
pari = dernière clôture × (1 + moyenne des 6 votes × σ)
σ    = écart type des variations quotidiennes des 30 derniers jours
```

Avec σ = 3,5 %, un vote de 6 contre 0 parie ±3,5 %, 5 contre 1 ±2,3 %, 4 contre 2 ±1,2 %. À 3 contre 3, le pari
est la clôture de la veille : « ça ne bougera pas » (environ 1 jour sur 7 par crypto, 14 % sur 2018-2025, 16 à 18 %
en 2026). Une voix exactement à zéro compte comme baisse.

- *Pourquoi un vote.* Les combinaisons de méthodes simples à poids égaux battent les méthodes sophistiquées
  (M4, §3). Poids et horizons sont fixés d'avance : rien n'a été réglé sur le passé.
- *Pourquoi l'ETH vote avec la semaine du BTC.* Le momentum à la semaine est fort sur le BTC, faible sur l'ETH
  (Liu et Tsyvinski) ; les deux bougent ensemble (corrélation quotidienne 0,80, §4). Aucune source ne dit que le
  BTC annonce l'ETH : c'est un choix de jeu.
- *Pourquoi une taille en σ.* L'agitation est la seule chose prévisible (§3). Le pari ose quand le marché
  s'agite, reste mesuré quand il est calme. La taille « 1σ » est un choix de difficulté (Fripon, 16 décembre) :
  un pari gagne s'il part dans le bon sens et que le prix bouge de plus de la moitié du décalage ; un pari plus
  gros gagne moins souvent.
- *Pourquoi 6 voix.* Fripon veut que le site puisse parier « ça ne bougera pas » quand le vote est partagé. La
  6ᵉ voix (90 jours, les deux cryptos) a été choisie sur sa source et parce qu'elle comble le trou entre 30 et 200
  jours ; seule la fréquence des 3 contre 3 a été comptée, pas ce que chaque candidate aurait gagné. Écartées : la
  semaine de l'ETH pour le BTC (aucune source ne dit que l'ETH annonce le BTC), la variation de la veille (aucune
  source sur un momentum d'un jour).
- *Écarté.* Un pari minuscule (0,1 %) qui serait presque toujours « rien ne bouge » ; un frein quand le prix
  dépasse le double de sa moyenne sur 200 jours (seuil sans source).

### Le barème

Chaque pari est noté seul (2 par jour, BTC et ETH) :

- **écart** : |pari − vraie clôture| ÷ vraie clôture ; même calcul pour « rien ne bouge » avec la veille ;
- **gagné** si le pari est plus près que la veille, **perdu** s'il est plus loin, **égalité** si les deux écarts sont
  égaux au centime de dollar : c'est le cas de tout pari « ça ne bougera pas » (3 contre 3), qui n'est donc pas joué ;
- **bilan** : paris gagnés sur paris joués ; une égalité ne compte ni dans l'un ni dans l'autre.

Un pari gagne s'il part dans le bon sens et que le prix bouge de plus de la moitié du décalage.

- *Écarté.* Des points (écart de « rien ne bouge » − écart du pari, cumulés) et un palier « dans le mille » sous un
  seuil fixe : plus de jeu, mais des seuils sans source. Remplacer la note par la courbe du budget : le budget
  suit la consigne, pas le pari, et ne juge que le sens, jamais la valeur. Indicatif (2018-2025) : un budget qui
  suivrait chaque jour le sens du vote passerait environ 30 ordres par an et finirait à 1,94 contre 13,31 en
  gardant pour le BTC, à 5,80 contre 9,36 pour l'ETH.

### La consigne : la part investie suit le vote

Budget fictif de 1 000 €, partagé en deux moitiés, une par crypto. Chaque jour, la part de chaque moitié placée en
crypto vaut le nombre de voix pour la hausse ÷ 6 (6 contre 0 : 100 % ; 4 contre 2 pour la hausse : 67 % ; 3 contre 3 :
50 % ; 5 contre 1 pour la baisse : 17 %). La consigne achète ou vend ce qu'il faut pour revenir à cette part, au prix de la dernière
clôture, mais seulement si l'écart atteint une demi-voix, soit 1/12 de la moitié (41,67 € sur 1 000 €). Exception :
quand les 6 voix disent baisse, elle vend tout ce qui reste, dès 1 €. Le vote est calculé en dollars, le budget
converti en euros au taux du jour.

- *Pourquoi le seuil (v3).* En v2, tout écart d'au moins 1 € faisait un ordre : à vote inchangé, le seul
  mouvement des prix déclenchait des ordres de 1 à 5 € presque chaque soir (Fripon, 26 décembre : « ça n'a aucun
  sens »). Une demi-voix est la moitié du plus petit pas du vote : seul un changement de vote, ou une dérive des
  prix aussi grande, fait un ordre. Mesure unique, en dollars, sans frais, 1ᵉʳ janvier → 25 décembre 2026 : 247 jours
  avec un ordre en v2 dont 192 ordres sous 20 $, 133 jours en v3 et aucun sous 20 $ ; budget final 1 001 $ contre
  998 $. Rien n'a été réglé dessus : le seuil vient du pas du vote, pas de cette mesure.

- *Pourquoi.* Fripon veut voir ce que la règle donnerait concrètement, avec des ordres presque chaque jour : le
  budget suit donc le même vote que le pari, et plus le vote est net, plus il est investi.
- *Frais.* Pas de frais par défaut (le but est de voir, pas d'appliquer) ; `appliquer(..., frais=0.0099)` donne
  la version SwissBorg. Avec un ordre par jour, les frais pèsent lourd (tableau ci-dessous).
- *Écarté.* Rééquilibrer 50/50 sans jamais sortir (1,5 échange par an, ne suit pas le vote) ; tout ou rien selon le
  sens du vote (environ 30 ordres par an seulement) ; n'agir qu'à 4 contre 1 ou plus (6 changements par an et par
  crypto) ; l'action « échanger » ; des USDC affichés comme des euros (faux de l'écart euro-dollar).

Indicatif, version 2 (ordres dès 1 €), en dollars (le taux euro n'est pas encore chargé), départ 1 000, rien réglé
dessus :

| Période | Sans frais | Avec 0,99 % | Acheter 50/50 et garder | Jours avec un ordre |
|---|---|---|---|---|
| 18 août 2018 → 31 décembre 2025 | 21 887 | 4 088 | 11 335 | 2 503 sur 2 693 |
| 1ᵉʳ janvier → 15 décembre 2026 | 996 | 814 | 485 | 244 sur 349 |

### Mesure unique, 16 décembre 2026 (indicative)

Faite une fois, après le gel, sans rien retoucher ; refaite une fois après le passage à 6 voix (avant toute mise en
ligne). Écart en % de la vraie clôture ; « gagné » = plus près que la
veille. Du 18 août 2018 (il faut 366 jours d'historique) au 31 décembre 2025, puis du 1ᵉʳ janvier au
15 décembre 2026. 2022-2026 avait déjà été regardée avec d'autres règles (archive du 14 décembre).

| | Paris | Égalités (3 contre 3) | Gagnés sur joués | Écart moyen | Rien ne bouge | Décalage moyen |
|---|---|---|---|---|---|---|
| BTC 2018-2025 | 2 693 | 382 | 764 sur 2 311 (33,1 %) | 2,84 % | 2,20 % | 1,83 % |
| BTC 2026 | 349 | 62 | 96 sur 287 (33,4 %) | 2,16 % | 1,73 % | 1,32 % |
| ETH 2018-2025 | 2 693 | 382 | 818 sur 2 311 (35,4 %) | 3,80 % | 3,01 % | 2,36 % |
| ETH 2026 | 349 | 57 | 96 sur 292 (32,9 %) | 2,77 % | 2,18 % | 1,73 % |

Le sens du vote ne vaut pas mieux qu'une pièce, comme la revue l'annonçait : le pari gagne environ 1 fois sur 3
et s'écarte en moyenne plus que « rien ne bouge ». C'est un jeu : le score en direct, compté depuis le gel, dira
le reste.
