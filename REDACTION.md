# Charte de rédaction de Bulletin

Les règles que respecte chaque texte du journal, écrit à la main dans `app/textes.py`, `app/titres.py`,
`app/breves.py` ou rempli par `app/redaction.py`. Une phrase qui enfreint une règle est réécrite ou retirée.

D'où elles viennent : les exigences du projet (CLAUDE.md, PITCH.md), la revue de littérature (MODELE.md), les
préférences de Fripon, ses demandes sur ce projet, et les choix de la rédaction.

## 1. Règles communes à tous les textes

**Le ton**

1. C'est un quotidien du soir : sobre, précis, avec un peu d'ironie, jamais de clin d'œil appuyé.
2. Le jargon de presse et de marché est bienvenu : *séance, clôture, repli, rebond, céder, reprendre, décrocher,
   dateline, chapô, ours*. Le jargon technique de la finance quantitative ne l'est pas : on n'écrit pas *écart type,
   momentum, signal*. On dit « l'ampleur habituelle des mouvements », « la tendance ».
3. Le conseil de classe est la seule métaphore filée, et ses mots viennent de l'école : *séance, voix, minorité,
   zéro pointé, copie, délégué, benjamin, doyenne*. Un texte compte au plus une image. On évite les montagnes russes,
   les fusées, les lunes et les bulles.
4. On vouvoie le lecteur, s'il faut s'adresser à lui, ce qui est rare. Le journal parle du conseil à la troisième
   personne, et de lui-même comme de « la rédaction » ou de « Bulletin ».

**Les chiffres**

5. Chaque chiffre est exact et précis : montants à l'euro près, variations au dixième de point, dates complètes.
   Pas de « près de », « environ » ou « quelque » quand le chiffre exact est connu.
6. Tout est en euros. Le dollar n'apparaît pas dans le journal.
7. Typographie française : espace insécable avant « € » et « % », espace fine entre les milliers (40 996 €),
   virgule décimale, signe moins typographique (−), guillemets « », apostrophe droite dans le code.
8. Les nombres s'écrivent en lettres jusqu'à dix dans le texte courant (« trois soirs »), en chiffres au-delà, pour
   les montants, les pourcentages et les dates.

**Ce qu'on ne dit jamais**

9. On ne prédit pas le marché : on rapporte le pari du conseil. On n'écrit pas « le bitcoin va baisser », on écrit
   « le conseil voit le bitcoin céder 1 800 € ». La revue de littérature est claire : les prix ne se prédisent
   presque pas, et un texte qui laisse croire le contraire ment.
10. On n'explique pas un mouvement par une cause qu'on ne connaît pas. Bulletin ne lit ni l'actualité ni les
    réseaux : pas de « sous l'effet des annonces », pas de « les investisseurs craignent ». On décrit ce que font les
    prix, pas ce qu'ils signifient.
11. On ne donne jamais de conseil : ni « achetez », ni « c'est le moment ». L'ordre du jour concerne le budget fictif,
    et seulement lui.
12. On ne conclut rien d'une série courte. Trois soirs gagnés ne sont pas du talent, trois soirs perdus ne sont pas
    une faillite : la revue de littérature dit que la réussite se juge sur des centaines de paris.
13. On ne fait pas parler les membres du conseil : ils votent, on rapporte. Aucune citation inventée.
14. Aucun fait n'est inventé. Un fait daté (événement, étude, record) a une source vérifiée, notée en commentaire à
    côté du texte. S'il n'y en a pas, la phrase n'existe pas.
15. Aucun texte technique ou destiné au développeur : pas de « données », « prototype », « version de test », noms
    de tables ou de bibliothèques. Pas d'anglais quand le français existe.

**Les tics à proscrire**

16. Le vocabulaire marketing ou de consultant : *levier, impact, crucial, incontournable, véritable, booster,
    décrypter, plonger dans*.
17. Les trios rythmiques systématiques (« simple, clair, efficace »), les « Il ne s'agit pas de X, mais de Y »,
    les questions rhétoriques en série, les phrases d'introduction ou de conclusion qui ne disent rien (« En
    somme », « Une chose est sûre »).
18. Les tirets cadratins pour relancer une phrase. Le tiret ne sert qu'après la dateline (« Paris, 2 h 30. — »).
19. Les deux-points à répétition : un par phrase au plus, et pas dans deux phrases qui se suivent.
20. On varie la longueur des phrases. Une phrase dépasse rarement 30 mots, et un paragraphe compte au plus quatre
    phrases.
21. Le verbe plutôt que le nom (« le bitcoin a cédé » plutôt que « la baisse du bitcoin »), la voix active.

**Les situations à couvrir**

22. Chaque texte qui dépend du jour prévoit tous les cas, qui doivent tous rester justes :
    - le premier numéro et le jour sans numéro d'hier ;
    - le vote unanime, à 5 contre 1, à 4 contre 2 et à 3 contre 3 ;
    - le pari « ça ne bougera pas » et l'égalité ;
    - le pari gagné, le pari perdu dans le mauvais sens, le pari perdu dans le bon sens mais trop loin ;
    - la série, le budget devant ou derrière, la tempête et le calme ;
    - la donnée manquante (taux euro absent, historique trop court).

    Un cas sans texte est un bug.
23. La rotation : une même phrase ne revient pas avant que toutes celles de sa situation soient passées. Le tirage
    dépend du jour, pour qu'un numéro relu reste identique.

## 2. Règles par catégorie

### La manchette (titre de une, `titres.py`)

- 2 à 7 mots, sans point final, sans point d'exclamation. Une question au plus de temps en temps.
- Elle parle du pari du soir, pas d'hier.
- Elle a un sujet et une direction : un lecteur qui ne lit qu'elle sait si le conseil voit monter ou baisser.
- Jeux de mots permis s'ils restent lisibles sans les comprendre. Pas de majuscules d'emphase, pas d'emoji.
- Au moins 6 variantes par situation, 10 pour les situations courantes (hausse, baisse).

### Le chapô

- Une ou deux phrases, 35 mots au plus, en italique.
- Il donne le vote (« Six voix sur six pour la baisse ») et le chiffre clé du soir en euros.
- Il ne répète pas la manchette mot pour mot.

### L'article de une

- La première phrase commence par la dateline « Paris, 2 h 30. — ». Puis l'ordre : le vote, les deux cibles en
  euros comparées à la veille, le contexte chiffré (trente jours), et la série s'il y en a une.
- 90 à 160 mots, deux ou trois paragraphes. Il finit par le ■.
- Les chiffres du jour (cibles, variation pariée) sont les seuls en violet.
- Au moins 3 façons d'ouvrir par configuration de vote.

### Le procès-verbal du conseil

- Le registre administratif est assumé : « Présents : six. Excusés : aucun. », « La séance est levée à 2 h 31. »
- Une décision par crypto. Elle nomme la minorité quand il y en a une et dit « pas de majorité » à 3 contre 3.
- Pas de commentaire : le procès-verbal constate.

### Hier : titre, sous-titre, récit

- Le titre fait 2 à 6 mots et dit le résultat, pas le pari : « Trois soirs, trois revers », « Carton plein ».
- Le sous-titre est une phrase courte du registre scolaire (« Zéro pointé. »). Il en existe une banque par cas :
  2/2, 1/2 selon la crypto gagnante, 0/2, 1/1, 0/1, deux égalités. Au moins 4 par cas courant.
- Le récit dit, pour chaque crypto, ce qui s'est passé face au pari, en une phrase. Il distingue l'autre sens, le
  bon sens mais trop loin, et le gain. C'est lui qui répond à « pourquoi perdu alors que la direction était bonne ? ».

### L'avis de la rédaction (éditorial)

- 80 à 130 mots, deux paragraphes, en italique, signé « La rédaction ».
- Un titre de 2 à 5 mots qui prend position.
- Il défend une idée, une seule, tirée de la situation du jour. Il peut contredire le conseil ou défendre la règle
  gelée, jamais le marché.
- Il s'appuie sur la revue de littérature sans la citer en note : la tendance se paie aux retournements, une série
  courte ne prouve rien, battre « rien ne bouge » est difficile.
- Au moins 3 éditoriaux par situation pour que le lecteur quotidien ne relise pas le même.

### Le portrait

- 80 à 120 mots sur un membre : ce qu'il regarde, d'où vient sa méthode (auteurs, année), un trait de caractère
  qui découle de son horizon, puis son vote du soir.
- Le trait de caractère est déduit de la méthode, jamais gratuit : la Sage est lente parce qu'elle regarde l'année.
- Un seul portrait par numéro, à tour de rôle.

### La méthode et les sources (articles fixes)

- Exacts au mot près par rapport à `regle.py` et `note.py`. Toute modification de la règle les met à jour.
- Sans formule. On dit « les deux tiers », pas « 2/3 σ ».
- Les références donnent les auteurs, la revue et l'année. Chaque référence est vérifiée.

### Les brèves « En bref »

- Une phrase, deux au plus, 30 mots au plus. Elle commence par le fait, pas par « À noter ».
- Tirées des seuls prix, toujours vraies le jour où elles s'affichent. Une brève qui n'a rien à dire se tait.
- Trois par numéro, jamais deux sur le même chiffre.

### Le chiffre

- Un nombre en très grand, puis une phrase de moins de 15 mots qui dit ce qu'il mesure et sur quelle période.
- Il ne répète pas un chiffre déjà en une.

### Le saviez-vous ?

- Un fait daté et vérifiable sur le bitcoin ou l'ether, 40 mots au plus, avec sa source en commentaire.
- Sans jugement de valeur ni anecdote invérifiable (« on raconte que »).

### Le carnet

- Le prochain anniversaire, au format « Dans 15 jours, le 3 janvier, un anniversaire : en 2009, … ».
- Seulement des dates sûres, avec leur source.

### La météo

- Un mot d'état, puis une phrase chiffrée qui compare la semaine à l'habitude.
- Les mots d'état sont ceux d'un bulletin météo (« Temps calme », « Gros temps »), cinq niveaux, toujours les mêmes
  pour un même niveau : c'est un repère, pas un texte.

### Les oreilles, le filet, les intitulés

- Un à trois mots, sans verbe : « Hier », « Ce soir », « Le prono ».
- Les intitulés de rubrique sont stables d'un numéro à l'autre : le lecteur les retrouve à la même place.

### Les légendes et les clés

- Chaque dessin a un titre court qui dit ce qu'il montre et en quelle unité (« Trente jours de cours, en euros, et
  les paris du conseil »), ses repères chiffrés (plus haut, plus bas, départ, arrivée) et ses bornes de temps.
- Une clé sous le dessin dit ce que veut dire chaque signe, avec le signe lui-même : un trait, un cercle, un carré,
  et quelques mots. Pas de phrase de mode d'emploi.
- Le chiffre du jour sur un dessin est le seul en violet.

### Les fins d'article

- Chaque article signé ou rédigé (une, hier, éditorial, placement, portrait, méthode, sources) finit par un ■ collé
  au dernier mot. Pas les brèves ni les encadrés courts.

### L'ours

- Les mentions légales obligatoires (directeur de la publication, hébergeur), les sources des cours, la version
  de la règle et l'avertissement. Rien d'autre.
