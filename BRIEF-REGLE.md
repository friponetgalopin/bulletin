# BRIEF — la règle et le barème de Bulletin

Brief pour l'agent chargé de la règle et du barème de note. Rédigé le 16 décembre 2026, à la demande de Fripon.
Un autre agent s'occupe de tout le reste : base, tâche quotidienne, écrans, design, mise en ligne. Ce fichier
décrit ce qu'on attend de toi et la frontière entre vous deux.

## À lire avant tout

1. [CLAUDE.md](CLAUDE.md) : règles du projet (français simple, plus petit changement complet, pas de
   dépendance nouvelle, un test pour la logique non triviale).
2. [PITCH.md](PITCH.md) : ce qu'est Bulletin. Il a changé le 16 décembre : le site **parie une valeur**, il n'y
   a ni fourchette ni intervalle de confiance.
3. [MODELE.md](MODELE.md) : la revue de la littérature. C'est ta matière première.
4. [COLLABORATION.md](COLLABORATION.md) : les décisions déjà prises, à ne pas rouvrir sans raison nouvelle.

## Comment travailler avec Fripon

- **Discuter avant de construire.** Fripon a recadré deux fois le travail pour être allé trop vite (un pitch
  écrit trop tôt, un modèle et un backtest codés avant que la revue soit discutée). Propose des options avec ta
  recommandation, attends son accord, puis code.
- Français, tutoiement, direct. Des chiffres précis plutôt que des approximations. Dire quand on ne sait pas ;
  ne jamais inventer une source ou un chiffre ; signaler ce qui est cité de mémoire.
- Conclusion de la revue retenue par Fripon : prédire les cryptos pour gagner de l'argent ne marche pas,
  Bulletin est **un jeu**. La règle peut être aussi travaillée que la revue le justifie. Ce qui est exclu, c'est
  de régler ses paramètres sur le passé jusqu'à ce qu'elle gagne (surajustement, MODELE.md §5). Le score en
  direct, compté à partir du gel, reste honnête quoi qu'il arrive.
- Tension à discuter avec Fripon : plus le pari est optimisé pour un barème d'écart, plus il se rapproche de
  « rien ne bouge » (le prix du lendemain est presque imprévisible), donc moins le jeu est intéressant.

## Ta mission, dans l'ordre

1. **La règle du pari** : comment le site fixe la valeur pariée pour BTC et ETH. Elle ne peut pas être
   « demain = aujourd'hui » : c'est la référence contre laquelle elle est notée.
2. **La règle de consigne** : acheter, vendre, échanger un montant précis, ou ne rien faire, sur un budget
   fictif en USDC. La piste « tendance + rééquilibrage sur deux étages » (MODELE.md §4) est discutée mais **pas
   conclue**. À trancher avec Fripon, y compris s'il préfère une consigne très simple.
3. **Le barème de note** : ce que vaut un pari le lendemain. Le pitch fixe le principe : l'écart au vrai prix,
   et gagné ou perdu face à « rien ne bouge » ; le site tient le compte des paris gagnés. Reste à préciser :
   écart en % ou autre, que faire d'une égalité, comment résumer sur la durée, BTC et ETH séparés ou ensemble.
4. **Le gel** : version « 1 » et date, écrites dans le code et dans MODELE.md. Toute modification ultérieure
   crée une nouvelle version dont le score repart de zéro.

## Ce qui est déjà acquis

- **Données.** Clôtures journalières BTC et ETH (paires USDT chez Binance, assimilées à l'USDC), depuis le
  17 août 2017, dans la table `prix`. `app/prix.py` → `series(conn)` renvoie `(jours, {"BTC": [...], "ETH": [...]})`,
  jours au format `AAAA-MM-JJ`, alignés et dans l'ordre. `uv run bulletin prix` complète la table.
- **Calendrier d'un pari.** Une journée Binance se termine à 00:00 UTC. La tâche quotidienne tourne peu après :
  le jour J, le dernier prix connu est la clôture de J−1, et le pari porte sur la clôture de J (connue le
  lendemain). La règle ne voit **que** les jours terminés.
- **Frais.** SwissBorg, compte Standard : 0,99 % du montant échangé par ordre (MODELE.md §4). Fripon les juge
  secondaires puisque le budget est fictif. **Changé le 16 décembre** : le budget est simulé sans frais par
  défaut, les frais sont une option de `appliquer()` (voir « Contrat livré » en bas).
- **Méthode.** La période 2022-2026 a déjà été regardée (backtest archivé dans
  `archives/backtest-2026-12-14.md`, code au commit `91e686b`). Ne règle pas de paramètre en cherchant ce qui
  aurait le mieux marché : la revue doit justifier les choix. Si tu mesures quelque chose sur le passé, dis
  sur quelle période et que c'est indicatif.
- **Écarté** : fourchette, intervalle de confiance, apprentissage automatique (MODELE.md §3), autres cryptos,
  données autres que les prix sans accord de Fripon.

## Le contrat avec l'autre agent

Pour que vos travaux s'emboîtent sans se marcher dessus : **des fonctions pures**, sans base, sans réseau, sans
date système, en Python standard (pas de numpy : il n'est pas dans les dépendances).

`app/regle.py`

```python
VERSION = "1"
GELEE_LE = "2026-12-.."   # rempli au gel

def parier(closes: dict[str, list[float]]) -> dict[str, float]:
    """Clôtures des jours terminés, de la plus ancienne à la plus récente → valeur pariée pour la prochaine
    clôture, par crypto : {"BTC": 47900.0, "ETH": 1480.0}."""

def consigne(closes: dict[str, list[float]], avoirs: dict[str, float]) -> dict:
    """avoirs = {"USDC": 1000.0, "BTC": 0.0, "ETH": 0.0} (quantités). Renvoie par exemple
    {"action": "rien"} ou {"action": "echanger", "de": "BTC", "vers": "ETH", "montant_usdc": 120.0}.
    Actions : "rien", "acheter", "vendre", "echanger"."""
```

`app/note.py`

```python
def noter(pari: float, veille: float, reel: float) -> dict:
    """pari, clôture de la veille, vraie clôture → au moins {"ecart_pct": ..., "ecart_naif_pct": ...,
    "gagne": True | False | None}  (None = égalité, si tu la prévois)."""

def bilan(notes: list[dict]) -> dict:
    """Résumé affiché sur le site, au moins {"gagnes": 14, "joues": 30}."""
```

Déjà utilisé par l'écran (app/paris.py, gabarit index.html) : les écarts sont des **fractions** (0.006 pour
0,6 %), `gagne` vaut True, False ou None, et `bilan` renvoie au moins `gagnes` et `joues`. `bilan` est appelé sur
les paris d'un jour (pour le tampon du bulletin) et sur tous les paris (pour le compte affiché).

Si ce contrat ne convient pas (une consigne qui a besoin d'autre chose, un bilan plus riche), change-le, mais
écris le nouveau contrat ici et dans COLLABORATION.md pour que l'autre agent suive. Le montant de départ du
budget fictif n'est pas fixé : propose-le à Fripon.

## Ce que tu livres

- `app/regle.py`, `app/note.py`, et leurs tests `tests/test_regle.py`, `tests/test_note.py` : au minimum, la
  règle ne regarde pas le futur, une égalité est bien traitée, une consigne ne vend jamais plus que les avoirs.
  `uv run check` doit passer.
- Une section **« 7. La règle de Bulletin »** dans MODELE.md : la règle, le barème, la consigne, pourquoi (avec
  renvoi aux sources de la revue), ce qui a été écarté, version et date de gel.
- Une entrée dans COLLABORATION.md et les lignes cochées ou ajoutées dans TODO.md.

## Ce que tu ne touches pas

Base de données (`app/db.py`), tâche quotidienne, routes, gabarits, CSS, `stack.toml`, déploiement : c'est
l'autre agent. Ne pousse jamais sur `main` (un push sur `main` met le site en ligne).

## Contrat livré (16 décembre 2026, agent de la règle) : il remplace celui du dessus

`app/regle.py` — `VERSION = "1"`, `GELEE_LE = "2026-12-16"`, `BUDGET_DEPART = 1000.0` (euros), `ORDRE_MIN = 1.0`.

```python
def parier(closes) -> {"BTC": float, "ETH": float}          # inchangé ; lève ValueError sous 366 clôtures
def voix(closes, symbole) -> list[int]                        # les 6 votes ±1, pour afficher « 4 voix sur 6 »
def consigne(closes, avoirs, taux=1.0) -> list[dict]
    # avoirs = {"caisse": euros, "BTC": quantité, "ETH": quantité}
    # taux   = euros pour un dollar le jour de la dernière clôture (les clôtures restent en dollars)
    # → [{"action": "acheter" | "vendre", "crypto": "BTC" | "ETH", "montant": euros}], ventes d'abord ;
    #   [] = ne rien faire. Plus d'action « echanger » : vendre l'un et acheter l'autre = deux lignes.
def appliquer(avoirs, ordres, prix, frais=0.0) -> avoirs      # prix en euros ; frais=0.0099 pour SwissBorg
```

`app/note.py` — `noter(pari, veille, reel)` → `ecart_pct`, `ecart_naif_pct` en fraction (0.0124 = 1,24 %),
`gagne` True | False | None (égalité au centime : c'est le cas de chaque pari à 3 contre 3, égal à la veille,
environ 1 jour sur 7 par crypto) ; `bilan(notes)` → `{"gagnes", "joues"}`, égalités exclues.

Ce qu'il te faut côté données : le taux euro-dollar de chaque jour (décision de Fripon : budget en vrais euros).
Le budget sans frais et le budget avec frais se calculent avec le même `appliquer()` (deux « articles », à voir
plus tard avec la charte).
