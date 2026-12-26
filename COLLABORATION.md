# COLLABORATION

Journal de tout ce qui est fait sur le projet, en particulier les décisions techniques. Il sert à ne jamais se
poser deux fois la même question : le lire avant de commencer une session, ajouter une entrée à la fin.
La plus récente en haut. Une décision qui s'écarte d'un défaut de STACK.md (§5) est obligatoirement notée ici.

Format d'une entrée :

```
## AAAA-MM-JJ — sujet (qui)

- Fait : ce qui a changé, du point de vue de l'utilisateur puis des données (tables, routes, tâches).
- Décision : ce qui a été choisi — pourquoi — ce qui a été écarté.
- Question ouverte : ce qui reste à trancher, et par qui.
- À suivre : → TODO.md
```

<!-- entrées -->

## 2026-12-16 — retours de la revue de l'essai (Fripon)

- Décidé : violet d'encre `#4f2a8a` à la place du rouge, icône comprise (un violet vif ferait banal) ; prono en
  « bandeau de cotes » (P3) avec flèches ▲/▼, la direction se lit à la flèche puisque la couleur ne dit plus rien ;
  rubrique « Les courbes » (onglets Bitcoin / Ether, légende à symboles, pas de texte sous les courbes) ; placement
  avec l'ordre du jour encadré et le commentaire justifié, en deux colonnes à partir de 30rem ; brèves tirées des
  chiffres (app/breves.py, six familles, trois par numéro). Écartés : les trois en-têtes proposés, la courbe dans le
  prono.
- Données : rien de nouveau en base ; courbes, commentaire et brèves se calculent à l'affichage depuis `prix`,
  `paris`, `editions` et `budget` (app/courbes.py, app/breves.py, journal.placement).
- À venir : en-tête, « Hier » et « Le score » à rendre plus journalistiques ; brèves écrites à la main ;
  indicateurs publics et actualité plus tard (TODO).

## 2026-12-16 — édition d'essai pour la revue (Fripon)

- Fait : https://bulletin.ebgn.fr/essai, une édition à part pour relire toutes les rubriques sans attendre :
  `uv run bulletin essai` copie les prix dans data/essai.sqlite3 et y rejoue les 30 dernières nuits avec la vraie
  règle ; timer unique le 16 décembre à 16 h 50. Le vrai journal (data/bulletin.sqlite3) n'est pas touché.
- Raccourci assumé : route, commande et timer à retirer après la revue (TODO).

## 2026-12-16 — mise en ligne (Fripon)

- Fait : branche fusionnée dans `main`, en ligne sur https://bulletin.ebgn.fr (commit f8d985f). Le premier
  déploiement avait échoué : dépôt privé, donc secrets `VPS_HOST` / `VPS_SSH_KEY` de l'organisation invisibles
  (offre gratuite). Décision de Fripon : le dépôt passe public (vérifié avant : ni base, ni clé, ni mot de passe).
- Fait : timer « essai » unique le 16 décembre à 16 h 30 (Paris) qui lance `jour` : premier numéro sans attendre la
  nuit. Il parie la clôture du 16 décembre avec les seuls prix connus jusqu'au 15 : c'est un vrai numéro 1. Le
  numéro 1 est sorti comme prévu ; timer retiré ensuite.
- Données : au premier `jour`, le serveur télécharge l'historique depuis 2017 (environ 9 400 lignes, moins de 1 Mo).

## 2026-12-16 — icône du journal (Fripon)

- Fait : un B noir et gras, souligné d'un filet rouge, sur fond blanc (`app/static/icons/icon.svg`, dessiné en
  tracés pour ne pas dépendre d'une police) ; PNG régénérés par `ICON_BG="#ffffff" uv run icons` (le fond par
  défaut du modèle, `#fbfbf9`, laissait un carré crème visible sur l'icône masquée). Lisible à 16 px.
- Décision : on garde la clôture de minuit UTC plutôt qu'une moyenne de la journée : une moyenne rendrait la hausse
  du lendemain artificiellement prévisible (Working, 1960) et ne se vérifie pas d'un coup d'œil.

## 2026-12-16 — tout en euros, et le budget fictif tourne (Fripon)

- Fait : tous les montants du site sont en euros (prix pariés, verdict, chapeau, budget). Nouvelle rubrique « Le
  placement » : valeur du budget fictif, ordres du jour (« Aujourd'hui : acheter 100 € de bitcoin. » ou « on ne
  touche à rien »), répartition, et ce que vaudrait le même départ acheté moitié-moitié puis gardé.
- Données : la tâche `jour` charge aussi EURUSDT chez Binance (`prix`, symbole `EUR`, dollars pour un euro, depuis
  janvier 2020) ; `editions.taux` garde les euros pour un dollar à la clôture de la veille ; nouvelle table `budget`
  (avoirs après les ordres du jour et les ordres en JSON), remplie par `regle.consigne` puis `regle.appliquer`, sans
  frais. Pas de pari sans taux connu.
- Décision : un seul taux par numéro, celui de la veille, pour le pari comme pour le vrai prix du lendemain : le
  verdict en euros reste le même qu'en dollars. Écart avec le taux du jour : quelques millièmes.
- Décision : titres « seuil » à chaque multiple de 10 000 € (5 000 $ sortait 4 numéros sur 11 avec la vraie règle ;
  1 sur 31 maintenant).
- Rejoué sur 31 nuits (16 novembre - 16 décembre) avec la vraie règle : 20 paris gagnés sur 60, budget à 992 €
  contre 732 € en gardant ; captures du jour, d'un ancien numéro et de la fenêtre d'accueil regardées.

## 2026-12-16 — la banque de titres s'étoffe (Fripon)

- Fait : 12 à 15 titres par prono (baisse, hausse, stable, forte baisse, forte hausse, désaccord), et 14 situations
  rares qui passent avant le prono : premier numéro, numéro rond (tous les 50), seuil rond du bitcoin franchi (par
  pas de 5 000 $), série de 3 numéros ou plus à 2/2 ou à 0/2, plus haut ou plus bas du mois, score à égalité, lendemain
  d'un 2/2 ou d'un 0/2, tempête, très calme, dimanche. Les plus banales ne sortent qu'un jour sur deux ou trois.
- Données : rien de nouveau en base. La tâche `jour` calcule ce contexte (app/paris.py, `_contexte`) et enregistre
  le titre choisi dans `editions`, comme avant.
- Décidé : tous les titres proposés sont gardés, choisis par Fripon. Toujours aucun texte généré par IA.

## 2026-12-16 — le journal en code (Fripon)

- Fait : la page d'accueil est un numéro du journal ; `/numero/AAAA-MM-JJ` rouvre un ancien numéro (404 sinon).
  Nouvelle table `editions` (jour, titre) : la tâche `jour` y écrit le titre du numéro au moment du pari, tiré
  de `app/titres.py` selon le prono (baisse, forte baisse, stable, hausse, forte hausse, désaccord BTC/ETH), en
  reprenant le titre utilisé il y a le plus longtemps. `app/journal.py` assemble un numéro en lecture seule
  (`editions`, `paris`, `prix`) : verdict d'hier, courbe SVG du bitcoin sur 15 jours, score, météo (variation
  moyenne des 7 derniers jours face à l'année, 5 niveaux), 4 anciens numéros. Polices Anton et Source Serif 4
  figées dans vendor.toml ; JetBrains Mono retirée.

## 2026-12-16 — l'écran devient un journal (Fripon)

- Décision : le premier écran « bulletin de jeu » est rejeté. Sur quatre chartes (météo, journal, duel, courbe),
  Fripon retient le journal de pronostics : noir, blanc, rouge #d7261e, gris papier #f3f3f1 ; Anton pour les
  titres, Source Serif 4 pour le texte. Rubriques : une (titre et prono), hier (verdict + petit graphique),
  score face à « rien ne bouge », météo de l'agitation, placement (si la consigne est prête), anciens numéros.
- Décision : pas d'IA dans l'appli ; les titres viennent d'une banque de phrases écrites à la main, courtes et
  au ton parlé (le premier jet faisait « texte d'IA »). Championnat, édition du dimanche, « Pourquoi ce pari »
  et records passent en pistes long terme.

## 2026-12-16 — écran du jour (Fripon)

- Fait : page d'accueil en « bulletin de jeu » : le bulletin du jour (clôture d'hier, valeur pariée, variation),
  le bulletin d'hier noté avec un tampon (Gagné, Perdu, « 1 sur 2 », Égalité) qui s'imprime à la première vue,
  le compte des paris gagnés et une grille d'une case par jour et par crypto. Fenêtre du jeu à la première
  visite, rouvrable par « ? ». Lecture seule : `paris` jointe à `prix`, notes calculées à l'affichage par
  `note.noter` et `note.bilan` (importés seulement s'il y a des paris à noter, pour que la page vide marche
  sans eux).
- Décision : couleurs papier #f4f6f8, encre #1b2230, bleu formulaire #2f5da8, tampon #6b3fa0, graphite
  #5e6672 ; JetBrains Mono ajoutée (vendor.toml, OFL) pour des chiffres alignés comme sur un ticket, Inter pour
  le texte. Les écarts reçus de `note.noter` sont des fractions (précisé dans BRIEF-REGLE.md).
## 2026-12-16 — 6 voix : le site peut parier « ça ne bougera pas » (Fripon, agent de la règle)

- Fait : `regle.voix()` renvoie 6 votes (ajout de la variation sur 90 jours) ; à 3 contre 3, `parier()` renvoie la
  clôture de la veille et la note est une égalité ; la consigne vise voix pour la hausse ÷ 6 (50 % à égalité).
  Toujours version « 1 » : rien n'était en ligne. Mesure refaite une fois (MODELE.md §7).
- Décision : 6ᵉ voix = 90 jours pour les deux cryptos, choisie sur sa source (Moskowitz, 1 à 12 mois), pas sur ce
  qu'elle aurait gagné — écartées : semaine de l'ETH pour le BTC, variation de la veille (sans source).
- À savoir pour l'écran : environ 1 pari sur 7 par crypto est « ça ne bougera pas » et sort en égalité, hors du
  compte des paris joués ; il tombe dans la catégorie « stable » de `app/titres.py`.

## 2026-12-16 — consigne et budget en euros (Fripon, agent de la règle)

- Fait : `regle.consigne(closes, avoirs, taux)` et `regle.appliquer(avoirs, ordres, prix, frais)`, fonctions
  pures ; contrat livré à la fin de BRIEF-REGLE.md (il change : liste d'ordres, clés `caisse` et `montant`, plus
  d'« échanger »). MODELE.md §7. Tests dans `tests/test_regle.py`.
- Décision : la part de chaque moitié du budget investie en crypto = voix pour la hausse ÷ 5, remise à niveau chaque
  jour (ordres presque quotidiens) — Fripon veut voir ce que ça donne, pas l'appliquer — écartés : rééquilibrage
  seul, tout ou rien, seuil à 4 contre 1.
- Décision : pas de frais par défaut, 0,99 % en option dans `appliquer()` ; deux « articles » avec et sans frais à
  voir plus tard avec la charte (Fripon).
- Décision : budget de 1 000 € en vrais euros, convertis au taux euro-dollar du jour ; vote et pari restent en
  dollars — des USDC affichés comme des euros seraient faux.
- Décision : revient sur deux décisions du 14 décembre, « consigne quotidienne écartée » et « frais SwissBorg
  comptés » — raison nouvelle : le budget est là pour voir ce que donnerait la règle, pas pour être appliqué.
- Fait : vérifié le 16 décembre, Binance publie EUR/USDT depuis le 3 janvier 2020 (clôture 1,1157 $ pour 1 €) ;
  pas de taux avant, ce qui ne gêne que les simulations sur 2018-2019.
- Question ouverte : PITCH.md dit « frais compris » pour la courbe, à mettre à jour (Fripon).
- À suivre : charger le taux euro-dollar quotidien et stocker les avoirs jour après jour (autre agent) ;
  `tests/test_paris.py` remplace `app.regle` seulement dans `sys.modules`, ce qui ne suffit plus quand la vraie
  règle est déjà importée — `tests/test_regle.py` la retire après usage, à rendre plus solide côté fixture
  (autre agent). → TODO.md

## 2026-12-16 — barème de note (Fripon, agent de la règle)

- Fait : `app/note.py` : `noter(pari, veille, reel)` → `ecart_pct`, `ecart_naif_pct` (en fraction : 0.0124 = 1,24 %,
  ce qu'attend `pct_fr`), `gagne` (True, False, None si égalité au centime) ; `bilan(notes)` → `gagnes`, `joues`
  (égalités exclues). Fonctions pures, lues par `paris.py` et la route `/` de l'autre agent, rien d'écrit.
  `tests/test_note.py`. MODELE.md §7. Vérifié avec l'écran de l'autre agent sur le pari réel du 15 décembre.
- Décision : note minimale, chaque pari compté seul — la courbe du budget ne suffit pas (elle suit la consigne et ne
  juge que le sens) — écartés : points cumulés, palier « dans le mille », journées gagnées.

## 2026-12-16 — règle du pari v1 gelée (Fripon, agent de la règle)

- Fait : `app/regle.py` : `parier(closes)`, `VERSION = "1"`, `GELEE_LE = "2026-12-16"`, plus `voix()` et
  `volatilite()` (utiles pour afficher le vote, « 4 voix sur 5 pour la hausse »). Fonctions pures, Python standard.
  Lit les clôtures qu'on lui passe, n'écrit rien. Il lui faut au moins 366 clôtures, sinon `ValueError`.
  `tests/test_regle.py`. MODELE.md §7.
- Décision : vote de 5 voix à poids égal (semaine, 30 j, moyenne 50 j, moyenne 200 j, 365 j ; l'ETH prend la
  semaine du BTC), pari = clôture × (1 + moyenne des votes × σ 30 jours) — une valeur vivante, qui suit
  l'agitation — écartés : pari minuscule (jeu mort), frein à bulle, 6ᵉ voix pour l'ETH.
- Décision : mesure faite une fois après le gel (MODELE.md §7) : environ 35 % de paris gagnés, sens à 50-53 %.
  Rien retouché.
- Question ouverte : barème (`app/note.py`) et consigne (`regle.consigne`) pas encore écrits (Fripon).

## 2026-12-16 — deux agents, et la tâche du pari (Fripon)

- Décision : un autre agent écrit la règle et le barème (`app/regle.py`, `app/note.py`), d'après BRIEF-REGLE.md
  qui fixe le contrat entre les deux ; cet agent-ci fait tout le reste.
- Fait : table `paris` (symbole, jour, valeur pariée, clôture de la veille, version de la règle) ;
  `uv run bulletin jour` complète `prix` depuis Binance puis, si la clôture de la veille est connue, appelle
  `regle.parier()` avec les seuls jours terminés et enregistre le pari du jour. Idempotent. Timer `jour` à
  2 h 30 et 8 h 30 (Paris) dans stack.toml. La note n'est pas stockée : elle se calcule à l'affichage.
- À suivre : la tâche échoue tant que `app/regle.py` n'existe pas (rien n'est en ligne).

## 2026-12-16 — un pari plutôt qu'une fourchette (Fripon)

- Fait : PITCH.md et TODO.md mis à jour.
- Décision : le site parie une valeur pour BTC et ETH le lendemain, notée par son écart et face à « rien ne
  bouge » ; pas de fourchette ni d'intervalle de confiance. Plus de critère « 3 jours de fonctionnement » pendant
  le développement. Conclusion de la revue retenue : prédire pour gagner de l'argent ne marche pas, Bulletin est
  un jeu. Le jugement sur 2022-2026 est retiré du pitch (période déjà vue, backtest archivé).
- Question ouverte : la règle qui fixe la valeur pariée et la consigne (Fripon).

## 2026-12-14 — backtest archivé (Fripon)

- Fait : code du backtest retiré (`app/modele.py`, `app/backtest.py`, `tests/test_modele.py`, commande
  `backtest`), récupérable au commit `91e686b` ; ses résultats passent de MODELE.md à
  `archives/backtest-2026-12-14.md`. Restent la table `prix` et `uv run bulletin prix`.
- Décision : le backtest ne sert plus de référence dans la discussion du modèle (demande de Fripon).

## 2026-12-14 — revue élargie, retour en arrière sur le modèle (Fripon)

- Fait : MODELE.md réécrit en revue complète (fonctionnement de BTC et ETH, ce qui fait bouger les prix, méthodes
  de prévision, réactions, pièges, bilan), une trentaine de sources ; le backtest passe en annexe.
- Décision : pas de modèle avant d'avoir discuté la revue — le backtest a été lancé trop tôt (demande de Fripon) ;
  le code reste, rien n'est gelé. La période 2022-2026 a déjà été regardée : à prendre en compte pour juger.
- À suivre : → TODO.md

## 2026-12-14 — backtest du modèle (Fripon)

- Fait : table `prix` (symbole, jour, clôture) remplie par `uv run bulletin prix` depuis data-api.binance.vision
  (3 406 jours BTC et ETH, sans trou) ; `uv run bulletin backtest` simule 13 variantes (app/modele.py,
  app/backtest.py) ; résultats dans MODELE.md. Rien ne part vers l'extérieur à part ce téléchargement.
- Décision : la règle gelée est choisie sur 2017-2021 seulement — la choisir sur 2022-2026 reviendrait à régler
  dessus. Retenue : tendance MM50 ±5 %. Sur 2022-2026 elle finit à 0,85 contre 0,69 en gardant.
- Décision : nouvel environnement cloud « bulletin » qui autorise data.binance.vision et data-api.binance.vision —
  le Default bloquait les prix — environnement par défaut modifié écarté (il sert à tous les dépôts).
- Question ouverte : la direction J+1 ne bat pas le naïf ; comment l'afficher (Fripon). Gel à confirmer (Fripon).
- À suivre : → TODO.md

## 2026-12-14 — revue de la littérature (Fripon)

- Fait : MODELE.md contient la revue (11 sources vérifiées sur leur notice ou résumé), les hypothèses et 13
  variantes de règles candidates, rien encore mesuré.
- Décision : prévision quotidienne séparée de la position — SwissBorg prend 0,99 % par ordre, une consigne qui
  change chaque jour perdrait tout en frais — consigne quotidienne écartée.
- Décision : tendance et momentum retenus, rotation BTC/ETH en dernier ; attention (Google), apprentissage
  automatique, sentiment et on-chain écartés pour la v1 (raisons dans MODELE.md).
- Question ouverte : les données Binance ne sont pas joignables depuis la session de travail (réseau).
- À suivre : → TODO.md

## 2026-12-14 — Création

- Projet `bulletin` initialisé depuis friponetgalopin/boilerplate v1.6.2, domaine `bulletin.ebgn.fr`.

## 2026-12-14 — cadrage du projet (Fripon)

- Fait : PITCH.md rempli ; MODELE.md créé (méthode et liste de sources à vérifier).
- Décision : prévision à J+1 du BTC et de l'ETH sous forme de direction + confiance + fourchette, pas de prix
  au dollar près — une note n'a de sens que comparée au modèle naïf « demain = aujourd'hui » — prix ponctuel écarté.
- Décision : budget fictif en USDC, une consigne par jour (acheter, vendre, échanger, ne rien faire), frais SwissBorg
  comptés — « ne rien faire » doit être possible, les frais quotidiens mangeraient tout avantage.
- Décision : règles réglées sur 2017-2021, jugées une fois sur 2022-2026, puis gelées ; ce résultat n'est pas
  affiché sur le site (choix de Fripon) ; toute modification après gel = nouvelle version, score remis à zéro.
- Décision : nom « Bulletin » — Météo crypto, Demain, Le Pari, Flair écartés.
- Question ouverte : verrou par code d'accès malgré le budget fictif (Fripon, plus tard).
- À suivre : → TODO.md

## 16/12 — En-tête et score (Claude, avec Fripon)

- En-tête : le pavé violet (maquette N2), préféré à la manchette d'époque (N1), au titre avec cote (N3) et au tampon (N4).
- Score : tableau d'affichage Bulletin / Rien ne bouge et « la forme » des 14 derniers numéros (case pleine 2 sur 2, demi-case 1 sur 2, vide 0 sur 2). Pas de phrase de commentaire, refusée par Fripon. `journal.numero` renvoie `forme`, calculée à l'affichage à partir des paris notés, rien de nouveau en base.
- « Hier » : en attente du choix entre deux variantes mêlant la règle graduée et le compte rendu.
- Le « ? » et la fenêtre de première visite sont retirés à la demande de Fripon : la règle du jeu est maintenant un court encadré « La règle du jeu » en bas de chaque numéro. Plus de `localStorage`.
- « Hier » : maquette H9 retenue (deux barres en pourcentage depuis la veille, « pari » en violet et « réel » en noir, tampon Gagné / Perdu). H9 bis, qui ajoutait l'écart et une phrase, a été refusé. Les montants « Visé … fini à … » restent pour les lecteurs d'écran seulement. Fripon a relevé qu'un pari peut être perdu avec le bon sens (l'ether hier : −3,8 % parié, −0,2 % réel) : le barème juge la distance, pas le sens, et on le garde.

## 16/12 — règle à 6 voix en ligne (Claude, avec Fripon)

- Fusion de la branche de l'agent de la règle. `regle.VERSION` passe à « 2 » : le N° 1 avait été parié avec 5 voix.
  Le N° 2 de la nuit du 17 décembre est le premier à 6 voix.
- Écran : un pari « ça ne bougera pas » s'affiche « reste à … ce soir » avec « = 0,0 % » ; « Hier » montre le
  tampon « Égalité » ; le score d'hier vaut « 1/1 » s'il y a une égalité, « nul » s'il y en a deux ; la forme
  marque ce cas d'une case grise. « x voix sur 6 ». Les barres de « Hier » ont une échelle d'au moins ±1 %, pour
  qu'un mouvement de 0,2 % ne remplisse pas le dessin. `pct_fr` n'écrit plus de signe devant 0,0 %.

## 2026-12-19 — Refonte de la forme, première passe

Fripon valide le fond et veut un vrai journal, à la fois traditionnel et moderne. Ses choix sur la maquette :
l'essentiel en bandeau puis le journal, un ton de quotidien du soir, les votants appelés « le conseil de classe »
avec un surnom selon leur horizon, des courbes à la gravure, des rubriques en serif gras violet, le violet réservé
aux chiffres du jour. Aucun des 16 articles proposés n'est retiré, et rien n'est retiré du pied de page.
Première passe sur la branche, sans mise en ligne : la grille, trois styles (titre en Anton, rubrique en serif
gras violet, texte en serif), le bandeau, la une en colonnes, les courbes hachurées sans onglets, l'ours.
Les onglets des courbes sont supprimés : on ne clique plus que sur les anciens numéros.
Reste la banque de textes (articles, conseil de classe, avis de la rédaction), à relire avant de la coder.

## 2026-12-19 — Direction « Le Soir »

Fripon a jugé la première passe trop sage et la page élargie, qu'il n'avait pas demandée (retour à 34rem). Sur trois
maquettes (Le Soir, L'Affiche, La Cote), il choisit « Le Soir » ; pour le titre, la police UnifrakturMaguntia
(hébergée dans app/static/fonts, licence OFL) et les oreilles ouvertes séparées par des filets.
Le journal passe en petit corps justifié sur deux colonnes, même sur téléphone, avec de l'italique. Nouveaux
textes écrits à la main dans app/textes.py (les six membres du conseil de classe et leurs surnoms, la méthode, les
sources, l'éditorial par situation, le saviez-vous, le carnet), choisis et remplis par app/redaction.py à partir
des chiffres du numéro. Rien n'est écrit en base : tout se recalcule à l'affichage.
Surnoms : la Pressée (semaine), la Déléguée (mois), le Saisonnier (trimestre), le Surveillant (moyenne 50 jours),
la Doyenne (moyenne 200 jours), la Sage (année).


## 2026-12-19 — Charte de rédaction et grosse banque de textes

- `REDACTION.md` : les règles de chaque texte, communes puis par catégorie (manchette, chapô, une, procès-verbal,
  hier, éditorial, portrait, brèves, saviez-vous, carnet, météo, légendes, ours).
- Banque : `app/editos.py` (24 éditoriaux, 3 par situation), `app/phrases.py` (ouvertures de une, mois écoulé,
  séries, titres, sous-titres et récits de « Hier »), deux portraits par membre, 23 « saviez-vous » et 18 dates
  de carnet avec leur source en commentaire, manchettes rares portées à 6 au moins, chapô en trois tournures,
  trois brèves de plus (plus bas de l'année, séances de suite, duel du mois). Tout tourne selon la date.
- Sources revérifiées : Detzel porte sur les rendements quotidiens (pas hebdomadaires), M4 nuancé (le vainqueur
  était une méthode hybride), la phrase « effet plus faible sur l'ether » retirée faute de source.
- La Pressée affiche « la semaine du bitcoin » : elle vote sur le bitcoin pour les deux cryptos.
- Météo : mots de bulletin météo (Temps très calme, Temps calme, Temps de saison, Vent fort, Gros temps).
- Légendes explicatives des gravures retirées. Rien sur `main` tant que la banque n'est pas relue.

## 2026-12-20 — Clôture de la semaine de construction

- En ligne sur https://bulletin.ebgn.fr (refonte « Le Soir » et banque de textes, déployées le 20 décembre).
  Un numéro par nuit à 2 h 30 (rattrapage à 8 h 30), règle version 2 gelée depuis le 16 décembre.
- Le déploiement du 20 a d'abord échoué : le secret d'organisation VPS_SSH_KEY n'arrivait plus au dépôt.
  Fripon l'a réparé, le déploiement relancé est passé.
- Édition d'essai retirée (route /essai, commande, timer). Le fichier data/essai.sqlite3 reste sur le VPS : à
  supprimer à la main (TODO).
- Banque contrôlée par un script contre les règles mesurables de REDACTION.md : dix textes corrigés. Les règles
  de fond (ne rien prédire, ne pas inventer de cause, pas de conseil) n'ont été vérifiées qu'à la relecture.
- Pour la semaine de revue : lire le journal chaque matin sur téléphone et noter dans REVIEW.md ce qui gêne, ce
  qui manque, et les textes qui sonnent faux (citer la manchette ou la phrase).

## 2026-12-26 — Règle version 3 : plus de micro-ordres

- Constat de Fripon : depuis le 22 décembre, le vote est à 5 contre 1 (la Pressée seule à la hausse), la consigne
  vise 1/6 de chaque moitié (83,33 €) et passe chaque soir un ordre d'environ 1 € pour suivre les prix.
- Version 3 (`app/regle.py`) : le pari et le barème ne changent pas, le score continue. La consigne n'agit que si
  l'écart à la cible atteint une demi-voix (1/12 de la moitié, 41,67 € sur 1 000 €), sauf pour tout vendre quand
  les 6 voix disent baisse. Détails et mesure dans MODELE.md §7.
- Le budget en base n'est pas recalculé : les ordres passés en v2 restent tels quels, la v3 part des avoirs du
  dernier numéro.
