"""Les règles du modèle, la simulation d'un budget fictif frais compris, et la note des prévisions J+1.

Tout est calculé à la clôture d'un jour avec les prix connus ce jour-là, jamais ceux du lendemain.
Les règles et leurs raisons sont dans MODELE.md.
"""

from dataclasses import dataclass

FRAIS = 0.0099  # SwissBorg, compte Standard : 0,99 % par ordre (MODELE.md, « Les frais »)
SYMBOLES = ("BTC", "ETH")


@dataclass(frozen=True)
class Regle:
    nom: str
    famille: str  # R0 référence, R1 tendance, R2 momentum, R3 rotation
    n: int = 0  # jours de la moyenne mobile (R1)
    bande: float = 0.0  # ± autour de la moyenne pour changer d'état (R1)
    semaines: int = 0  # horizon du momentum (R2, R3)


VARIANTES = (
    [Regle("R0", "R0")]
    + [Regle(f"R1 MM{n} ±{b:.0%}", "R1", n=n, bande=b) for n in (50, 100, 200) for b in (0.0, 0.05)]
    + [Regle(f"R2 {k} sem.", "R2", semaines=k) for k in (1, 4, 12)]
    + [Regle(f"R3 {k} sem.", "R3", semaines=k) for k in (1, 4, 12)]
)


def haussier(regle: Regle, cl: list[float]) -> list[bool | None]:
    """État de la règle sur une crypto, jour par jour : True haussier, False baissier, None historique trop court."""
    etats: list[bool | None] = []
    if regle.famille == "R1":
        somme, etat = 0.0, False
        for t, p in enumerate(cl):
            somme += p - (cl[t - regle.n] if t >= regle.n else 0.0)
            if t < regle.n - 1:
                etats.append(None)
                continue
            mm = somme / regle.n
            if p > mm * (1 + regle.bande):
                etat = True
            elif p < mm * (1 - regle.bande):
                etat = False  # entre les deux bornes : on garde l'état de la veille
            etats.append(etat)
    elif regle.famille in ("R2", "R3"):
        d = 7 * regle.semaines
        etats = [None if t < d else cl[t] > cl[t - d] for t in range(len(cl))]
    else:
        etats = [None] * len(cl)
    return etats


def cibles(regle: Regle, closes: dict[str, list[float]]) -> list[dict[str, float] | None]:
    """Pour chaque jour, la part du budget à tenir dans chaque crypto (le reste en USDC)."""
    nb = len(closes["BTC"])
    if regle.famille == "R0":
        return [{"BTC": 0.5, "ETH": 0.5}] * nb
    etats = {s: haussier(regle, closes[s]) for s in SYMBOLES}
    out: list[dict[str, float] | None] = []
    for t in range(nb):
        if any(etats[s][t] is None for s in SYMBOLES):
            out.append(None)
        elif regle.famille == "R3":
            d = 7 * regle.semaines
            perf = {s: closes[s][t] / closes[s][t - d] for s in SYMBOLES}
            meilleur = max(SYMBOLES, key=lambda s: perf[s])
            out.append({s: (1.0 if s == meilleur and perf[s] > 1 else 0.0) for s in SYMBOLES})
        else:
            out.append({s: (0.5 if etats[s][t] else 0.0) for s in SYMBOLES})
    return out


@dataclass
class Resultat:
    valeurs: list[float]  # valeur du budget chaque jour, budget de départ = 1
    changements: int  # jours où la consigne a demandé d'acheter, vendre ou échanger
    frais: float  # total payé, en part du budget de départ

    @property
    def final(self) -> float:
        return self.valeurs[-1]

    @property
    def pire_chute(self) -> float:
        sommet, pire = self.valeurs[0], 0.0
        for v in self.valeurs:
            sommet = max(sommet, v)
            pire = min(pire, v / sommet - 1)
        return pire


def simuler(regle: Regle, closes: dict[str, list[float]], debut: int, fin: int, frais: float = FRAIS) -> Resultat:
    """Budget de 1 en USDC au jour `debut`, mené jusqu'au jour `fin` inclus en suivant la règle.

    On ne rééquilibre que quand la cible change : entre deux changements, la consigne est « ne rien faire ».
    Un échange BTC↔ETH compte comme un seul ordre, d'où les frais sur max(ventes, achats).
    """
    usdc, qte = 1.0, {s: 0.0 for s in SYMBOLES}
    cible_prec: dict[str, float] | None = None
    valeurs, changements, total_frais = [], 0, 0.0
    toutes = cibles(regle, closes)
    for t in range(debut, fin + 1):
        prix = {s: closes[s][t] for s in SYMBOLES}
        valeur = usdc + sum(qte[s] * prix[s] for s in SYMBOLES)
        cible = toutes[t]
        if cible is None:
            raise ValueError(f"{regle.nom} n'a pas assez d'historique au jour {t}")
        if cible != cible_prec:
            ecarts = {s: cible[s] * valeur - qte[s] * prix[s] for s in SYMBOLES}
            ventes = sum(-e for e in ecarts.values() if e < 0)
            achats = sum(e for e in ecarts.values() if e > 0)
            cout = frais * max(ventes, achats)
            if cout > 0:
                changements += 1
                total_frais += cout
            valeur -= cout
            qte = {s: cible[s] * valeur / prix[s] for s in SYMBOLES}
            usdc = valeur - sum(qte[s] * prix[s] for s in SYMBOLES)
            cible_prec = cible
        valeurs.append(valeur)
    return Resultat(valeurs, changements, total_frais)


# --- Prévision J+1 : direction avec une confiance, fourchette à 80 % -------------------------------------------

ALPHA = 0.2  # fourchette à 80 %
FENETRE = 30  # jours de rendements pour la fourchette


def rendements(cl: list[float]) -> list[float]:
    """r[t] = variation entre la clôture t-1 et t ; r[0] n'existe pas (0)."""
    return [0.0] + [cl[t] / cl[t - 1] - 1 for t in range(1, len(cl))]


def quantile(xs: list[float], q: float) -> float:
    s = sorted(xs)
    i = q * (len(s) - 1)
    bas = int(i)
    return s[bas] + (s[min(bas + 1, len(s) - 1)] - s[bas]) * (i - bas)


def confiances(etats: list[bool | None], r: list[float], debut: int, fin: int) -> dict[bool, float]:
    """Part des lendemains en hausse selon l'état de la veille, mesurée sur [debut, fin]."""
    compte = {True: [0, 0], False: [0, 0]}
    for t in range(debut, fin):
        if etats[t] is not None:
            compte[etats[t]][0] += r[t + 1] > 0
            compte[etats[t]][1] += 1
    return {e: (h / n if n else 0.5) for e, (h, n) in compte.items()}


def score_intervalle(bas: float, haut: float, y: float, alpha: float = ALPHA) -> float:
    """Gneiting et Raftery (2007) : largeur, plus une pénalité si la valeur sort de la fourchette. Plus bas = mieux."""
    return (haut - bas) + (2 / alpha) * (max(bas - y, 0.0) + max(y - haut, 0.0))
