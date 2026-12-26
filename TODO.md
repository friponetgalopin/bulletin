# TODO

Tailles (charge estimée, temps de travail effectif) :
**XS** < 1 h · **S** ≈ une demi-journée · **M** ≈ une journée · **L** 2 à 3 jours · **XL** plus de 3 jours (à découper).

Une ligne par tâche : `- [ ] [S] Verbe + objet — précision (origine : REVIEW 2026-12-11, raccourci, idée…)`.
Cocher quand c'est fait **et** en ligne. Dans chaque rubrique, du plus urgent au moins urgent.

## Bugs

## Prototype en cours (jusqu'au critère « Fini quand » de PITCH.md)

- [x] [S] Remplir PITCH.md
- [x] [XS] Renommer le dépôt en `bulletin` sur GitHub, puis initialiser le projet (STACK.md §17) — origine : pitch
- [x] [M] Revue de la littérature dans MODELE.md, sources lues et vérifiées — origine : pitch
- [x] [XS] Relever la grille de frais SwissBorg (échange, écart de prix) — origine : pitch
- [ ] [XS] Vérifier dans l'application SwissBorg le frais réel d'un échange et l'écart de prix (0,99 % annoncé) — origine : revue
- [x] [S] Charger l'historique journalier BTC et ETH depuis 2017 — origine : pitch
- [x] [M] Backtest des règles candidates (2017-2021 / 2022-2026, frais compris) — origine : pitch
- [x] [XS] Décider quoi afficher comme prévision : une valeur pariée, notée face à « rien ne bouge » — origine : Fripon
- [x] [S] Choisir la règle qui fixe la valeur pariée, à partir de MODELE.md, puis la geler (version 2 à six voix, gelée le 16 décembre) — origine : Fripon
- [x] [S] Choisir le barème de note et écrire `app/note.py` — origine : BRIEF-REGLE
- [x] [S] Choisir la règle de consigne et écrire `regle.consigne` — origine : BRIEF-REGLE
- [x] [S] Charger le taux euro-dollar quotidien (EURUSDT chez Binance, à inverser : `consigne` attend des euros pour un dollar) — origine : Fripon, 16 décembre
- [x] [S] Afficher tous les montants en euros (prix pariés, chapeau, budget) — origine : Fripon, 16 décembre
- [x] [XS] Titres « seuil » trop fréquents avec la vraie règle (4 numéros sur 11 rejoués) : ne garder que les multiples de 10 000 $ — origine : essai de fusion
- [x] [XS] Fixture de `tests/test_paris.py` : remplacer aussi l'attribut `app.regle` — origine : agent de la règle
- [x] [S] Plan de design (couleurs, polices, mise en page) et écran de référence
- [x] [S] Écran du jour : valeur pariée BTC/ETH, note d'hier, paris gagnés — origine : pitch
- [x] [M] Refaire l'écran en journal (maquette validée le 16/12) : une avec titre tiré d'une banque de phrases, verdict d'hier avec petit graphique, score face à « rien ne bouge », météo de l'agitation, anciens numéros — origine : Fripon
- [x] [S] Étoffer la banque de titres (app/titres.py) : une dizaine par situation, au ton parlé, à relire par Fripon — origine : Fripon
- [x] [S] Écran du jour : consigne sur le budget fictif — origine : pitch
- [x] [XS] Icône du site au motif du journal (encore celle du modèle de départ)
- [x] [S] Tâche quotidienne `uv run bulletin jour` : prix du jour et pari du jour ; la note se calcule à l'affichage — origine : pitch
- [x] [S] Consigne quotidienne et budget fictif dans la tâche, une fois la règle de consigne choisie — origine : pitch
- [x] [XS] Retirer le timer « essai » de stack.toml (lancé une fois le 16 décembre à 16 h 30) — origine : Fripon
- [x] [XS] Retirer l'édition d'essai après la revue : route /essai, commande `essai`, timer « essai »
- [ ] [XS] Retirer de nouveau l'édition d'essai après la revue de Galopin (route, commande, timer, fichier sur le VPS) — origine : Fripon, 20 décembre — origine : Fripon
- [x] [S] Courbe du budget fictif face à « acheter au départ et garder » (rubrique « Les courbes ») — origine : pitch
- [x] [S] Revue du 16/12 : violet d'encre à la place du rouge, prono en bandeau de cotes avec flèches, rubrique « Les courbes » (prix sur 30 jours avec les paris, budget contre « garder »), placement en colonnes avec l'ordre du jour encadré, brèves tirées des chiffres — origine : Fripon
- [x] [M] En-tête du journal : le pavé violet (N2), titre en blanc et numéro en gros — origine : Fripon
- [x] [S] « Le score » en tableau d'affichage (S1) avec la forme des 14 derniers numéros — origine : Fripon
- [x] [S] « Hier » en barres « pari » contre « réel » depuis la veille (maquette H9), avec tampon Gagné / Perdu — origine : Fripon
- [x] [S] Pied de page du journal, en ours — origine : Fripon
- [ ] [M] Brèves « Le saviez-vous ? » écrites à la main : 23 écrites et sourcées le 19 décembre, en viser une quarantaine — origine : Fripon
- [ ] [M] Indicateurs publics en brèves : indice « peur et cupidité », compte à rebours du halving (source extérieure, sans précipitation) — origine : Fripon
- [ ] [L] Actualité : titres d'un ou deux flux RSS, à discuter (risque de faux lien de cause) — origine : Fripon
- [x] [XS] Mettre en ligne sur bulletin.ebgn.fr — origine : pitch
- [x] [L] Refonte « Le Soir » : manchette gothique, une en colonnes, procès-verbal du conseil de classe, gravures, éditorial, portraits, méthode et sources, ours — origine : Fripon
- [x] [M] Charte de rédaction (REDACTION.md) et banque de textes (358 textes, tous tournent selon la date) — origine : Fripon

## Améliorations

- [ ] [S] Règle v3 : la consigne n'agit qu'à partir d'une demi-voix d'écart (41,67 € sur 1 000 €), fini les ordres d'un euro à vote inchangé ; prête sur la branche claude/regle-v3, à intégrer en semaine de correction — origine : REVIEW.md, remarque de Fripon du 26 décembre
- [ ] [XS] Supprimer data/essai.sqlite3 sur le VPS (plus lu par l'application) — origine : clôture
- [ ] [XS] Paragraphe à lettrine : grands blancs entre les mots sur téléphone (justification dans une colonne étroite) — origine : captures du 19 décembre
- [ ] [S] « Hier » : barres pari / réel trop petites sur téléphone — origine : captures du 19 décembre
- [ ] [S] Contrôle automatique de la banque contre les règles mesurables de REDACTION.md (phrases, deux-points, longueur des manchettes), en test — origine : clôture


## Pistes long terme

- [ ] [L] Championnat : Fripon et Eliott parient aussi chaque jour, classement avec Bulletin et « rien ne bouge » (verrou, joueurs, formulaire) — origine : Fripon
- [ ] [M] Édition du dimanche : bilan de la semaine, meilleur et pire pari — origine : Fripon
- [ ] [S] Rubrique « Pourquoi ce pari » : ce que la règle a vu, en deux lignes — origine : Fripon
- [ ] [S] Records : plus gros écart, pari le plus juste, plus longue série — origine : Fripon
