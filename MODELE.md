# MODELE — ce qu'on sait sur la prévision des cryptos, et le modèle de Bulletin

**État au 14 décembre 2026 : revue de la littérature en cours, aucun modèle choisi.** Le modèle viendra après,
une fois la revue discutée.

Chaque source indique ce qui en a été lu : en général la notice et le résumé, rarement le texte entier. Une
source non relue jusqu'au bout peut être citée de travers sur les détails. Les pistes qui ne mènent à rien sont
gardées, avec la raison.

Sommaire : 1. Comment marchent BTC et ETH · 2. Ce qui fait bouger les prix · 3. Peut-on les prédire ? ·
4. Comment réagir · 5. Les pièges · 6. Bilan · Annexe : essai de backtest fait trop tôt.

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
| **Marche un peu** | Attention (Google) et on-chain (MVRV), sur peu de cycles | Données difficiles ou payantes |
| **Incertain** | Taux de la Fed, ETF, halving, levier | Effets réels mais instables, souvent causés par le prix lui-même |
| **Alerte, pas prévision** | LPPLS, topologie : repérer qu'une bulle est fragile | Pas de date fiable |
| **Ne marche pas** | Fibonacci, Elliott, calendrier, stock-to-flow | — |
| **Décevant** | Apprentissage automatique et modèles de fondation : 50-60 % de bonnes directions, sans frais | Ne paie pas 0,99 % par ordre |
| **Contre nous** | Frais, biais des particuliers, faux volumes | Peu d'ordres ; ne pas utiliser les volumes |

À trancher ensemble avant tout modèle : ce qu'on affiche comme prévision (direction ou seulement fourchette),
et quelles données on accepte d'utiliser.

## Annexe : essai de backtest fait trop tôt (14 décembre 2026)

Fait avant que la revue soit discutée : ce n'est pas un choix de modèle. Le code est dans `app/modele.py` et
`app/backtest.py`. **Conséquence à retenir : la période 2022-2026 a déjà été regardée.** Pour juger le futur
modèle, il faudra tenir compte de ce regard (le dire, ou juger aussi sur des jours à venir).

Règles essayées : R0 acheter moitié BTC, moitié ETH et garder ; R1 tendance (investi au-dessus de la moyenne
mobile sur 50, 100 ou 200 jours, avec ou sans bande de ±5 %) ; R2 momentum (investi si le rendement sur 1, 4 ou
12 semaines est positif) ; R3 rotation (tout dans la crypto qui a le plus monté sur 1, 4 ou 12 semaines, si
elle a monté). Réglage sur 2017-2021, jugement sur 2022-2026, frais de 0,99 % par ordre.

### Résultats (14 décembre 2026, `uv run bulletin backtest`)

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

