"""`uv run bulletin backtest` : règle chaque variante sur 2017-2021, juge la meilleure de chaque famille sur 2022-2026.

Le jugement sur 2022-2026 ne doit servir qu'une fois (MODELE.md, « Méthode ») : ne pas relancer pour retoucher.
"""

from app import modele

FIN_REGLAGE = "2021-12-31"
DEBUT_JUGEMENT = "2022-01-01"


def _premier_jour_complet(closes: dict[str, list[float]]) -> int:
    """Premier jour où toutes les variantes ont assez d'historique, pour les comparer sur la même période."""
    return max(next(t for t, c in enumerate(modele.cibles(r, closes)) if c is not None) for r in modele.VARIANTES)


def _ligne(nom: str, res: modele.Resultat) -> str:
    return f"{nom:<16} {res.final:>8.2f} {res.pire_chute:>9.0%} {res.changements:>6} {res.frais:>8.1%}"


def _prevision(regle: modele.Regle, closes, i0: int, i1: int, j0: int, j1: int) -> list[str]:
    """Note la prévision J+1 sur [j0, j1], confiances et fourchette naïve mesurées sur [i0, i1]."""
    lignes = []
    for s in modele.SYMBOLES:
        r = modele.rendements(closes[s])
        etats = modele.haussier(regle, closes[s])
        conf = modele.confiances(etats, r, i0, i1)
        base = sum(r[t + 1] > 0 for t in range(i0, i1)) / (i1 - i0)
        fixe = [r[t] for t in range(i0, i1 + 1)]
        bas_fixe, haut_fixe = modele.quantile(fixe, modele.ALPHA / 2), modele.quantile(fixe, 1 - modele.ALPHA / 2)
        brier = brier_naif = si = si_naif = dedans = 0.0
        n = 0
        for t in range(j0, j1):
            y = r[t + 1]
            p = conf[etats[t]] if etats[t] is not None else base
            hausse = 1.0 if y > 0 else 0.0
            brier += (p - hausse) ** 2
            brier_naif += (base - hausse) ** 2
            recents = r[t - modele.FENETRE + 1 : t + 1]
            bas, haut = modele.quantile(recents, modele.ALPHA / 2), modele.quantile(recents, 1 - modele.ALPHA / 2)
            si += modele.score_intervalle(bas, haut, y)
            si_naif += modele.score_intervalle(bas_fixe, haut_fixe, y)
            dedans += bas <= y <= haut
            n += 1
        lignes.append(
            f"{s} : confiance hausse {conf[True]:.1%} / baisse {conf[False]:.1%} (base {base:.1%}) ; "
            f"Brier {brier / n:.4f} contre {brier_naif / n:.4f} naïf ; "
            f"fourchette 80 % : contient {dedans / n:.0%}, score {si / n:.4f} contre {si_naif / n:.4f} fixe"
        )
    return lignes


def rapport(jours: list[str], closes: dict[str, list[float]]) -> str:
    i0 = _premier_jour_complet(closes)
    i1 = max(t for t, j in enumerate(jours) if j <= FIN_REGLAGE)
    j0, j1 = jours.index(DEBUT_JUGEMENT), len(jours) - 1
    entete = f"{'règle':<16} {'final':>8} {'pire':>9} {'ordres':>6} {'frais':>8}"
    out = [f"Réglage {jours[i0]} → {jours[i1]} (budget de départ = 1)", entete]
    meilleures: dict[str, tuple[modele.Regle, modele.Resultat]] = {}
    for regle in modele.VARIANTES:
        res = modele.simuler(regle, closes, i0, i1)
        out.append(_ligne(regle.nom, res))
        if regle.famille not in meilleures or res.final > meilleures[regle.famille][1].final:
            meilleures[regle.famille] = (regle, res)
    # Le choix se fait sur le réglage seulement : choisir sur le jugement reviendrait à régler dessus.
    retenue = max(
        (r for r, _ in meilleures.values() if r.famille != "R0"), key=lambda r: meilleures[r.famille][1].final
    )
    out += ["", f"Retenue sur le réglage : {retenue.nom}"]
    out += ["", f"Jugement {jours[j0]} → {jours[j1]} : la meilleure de chaque famille", entete]
    for regle, _ in meilleures.values():
        out.append(_ligne(regle.nom, modele.simuler(regle, closes, j0, j1)))
    out += ["", "Prévision J+1 sur la période de jugement"]
    for regle, _ in meilleures.values():
        if regle.famille != "R0":
            out += [f"{regle.nom}"] + [f"  {ligne}" for ligne in _prevision(regle, closes, i0, i1, j0, j1)]
    return "\n".join(out)
