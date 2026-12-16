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

