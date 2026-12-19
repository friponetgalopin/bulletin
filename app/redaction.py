"""La rédaction : choisit et remplit les textes du numéro (app/textes.py) à partir des chiffres calculés par
app/journal.py. Les chiffres du jour sortent en <b class="vi">, le seul endroit où le violet entre dans le texte."""

from datetime import date

from markupsafe import Markup, escape

from app import editos, phrases, textes
from app.web import MOIS_LONGS, euros, pct_fr

NOMBRES = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix"]
NOMS = {"BTC": "le bitcoin", "ETH": "l'ether"}


def _mot(n: int) -> str:
    return NOMBRES[n] if n < len(NOMBRES) else str(n)


def _vi(texte: str) -> Markup:
    return Markup('<b class="vi">{}</b>').format(texte)


def _tour(jour: str, banque: list, decalage: int = 0):
    """À tour de rôle selon la date : rien ne revient avant que toute la banque soit passée (REDACTION.md, règle 23)."""
    return banque[(date.fromisoformat(jour).toordinal() + decalage) % len(banque)]


def _maj(texte: str) -> str:
    return texte[0].upper() + texte[1:]


def _le(d: date) -> str:
    return f"{'1ᵉʳ' if d.day == 1 else d.day} {MOIS_LONGS[d.month - 1]}"


def serie(forme: list[dict]) -> int:
    """forme : résultats des numéros précédents, du plus récent au plus ancien. > 0 : soirées sans faute d'affilée,
    < 0 : soirées sans un pari gagné ; les soirées sans pari joué (deux égalités) ne cassent pas la série."""
    joues = [r for r in forme if r["joues"]]
    if not joues:
        return 0
    sans_faute = joues[0]["gagnes"] == joues[0]["joues"]
    if not sans_faute and joues[0]["gagnes"]:
        return 0
    n = next(
        (i for i, r in enumerate(joues) if (r["gagnes"] == r["joues"]) != sans_faute or 0 < r["gagnes"] < r["joues"]),
        len(joues),
    )
    return n if sans_faute else -n


# ——— le conseil de classe ———


def proces_verbal(votes: dict[str, list[int]]) -> dict:
    """votes : {symbole: 6 votes ±1, dans l'ordre de textes.MEMBRES}. Les lignes du tableau et une phrase par crypto."""
    lignes = [(nom, horizon, votes["BTC"][i], votes["ETH"][i]) for i, (nom, _, horizon, _) in enumerate(textes.MEMBRES)]
    return {"lignes": lignes, "decisions": [_decision(s, votes[s]) for s in ("BTC", "ETH")]}


def _decision(symbole: str, v: list[int]) -> str:
    hausse = sum(x > 0 for x in v)
    nom = "Bitcoin" if symbole == "BTC" else "Ether"
    if hausse * 2 == len(v):
        return f"{nom} : trois voix partout, pas de majorité ; le pari s'en tient à la veille."
    sens, n = ("hausse", hausse) if hausse * 2 > len(v) else ("baisse", len(v) - hausse)
    contre = [textes.MEMBRES[i][0] for i, x in enumerate(v) if (x > 0) != (sens == "hausse")]
    if not contre:
        return f"{nom} : {sens} à l'unanimité."
    qui = " et ".join([", ".join(contre[:-1]), contre[-1]] if len(contre) > 1 else contre)
    return f"{nom} : {sens}, {_mot(n)} voix contre {_mot(len(v) - n)} ; {qui} en minorité."


def chapo(votes_btc: list[int], chapeau: str) -> str:
    hausse = sum(x > 0 for x in votes_btc)
    n = max(hausse, 6 - hausse)
    sens = "la hausse" if hausse > 3 else "la baisse"
    tete = {
        6: f"Six voix sur six pour {sens}.",
        5: f"Cinq voix contre une pour {sens}.",
        4: f"Quatre voix contre deux pour {sens}.",
    }
    return f"{tete.get(n, 'Trois partout pour le bitcoin.')} {chapeau}"


def une(
    jour: str,
    votes: dict[str, list[int]],
    paris: dict[str, float],
    veilles: dict[str, float],
    mois: float | None,
    s: int,
) -> list[Markup]:
    """Les paragraphes de l'article de une, montants en euros. mois : le bitcoin il y a trente jours ; s : serie()."""
    hausse = {k: sum(x > 0 for x in v) for k, v in votes.items()}
    sens = {k: "partage" if h == 3 else "hausse" if h > 3 else "baisse" for k, h in hausse.items()}
    if sens["BTC"] == sens["ETH"] != "partage" and hausse["BTC"] in (0, 6) and hausse["ETH"] == hausse["BTC"]:
        cas = "unanime"
    elif "partage" in sens.values():
        cas = "partage"
    elif sens["BTC"] == sens["ETH"]:
        cas = "meme"
    else:
        cas = "divergent"
    tete = _tour(jour, phrases.OUVERTURES[cas]).format(
        sens=sens["BTC"],
        nb=_mot(max(hausse["BTC"], 6 - hausse["BTC"])),
        ne=_mot(max(hausse["ETH"], 6 - hausse["ETH"])),
        qui=" et ".join(NOMS[k] for k in sens if sens[k] == "partage"),
        sb=sens["BTC"],
        se=sens["ETH"],
    )
    p1 = Markup("<span class='lieu'>Paris, 2 h 30.</span> — ") + escape(tete) + " "
    for k in ("BTC", "ETH"):
        lead = "Le conseil vise" if k == "BTC" else "Pour l'ether, la cible est fixée à"
        if sens[k] == "partage":
            p1 += (
                escape(f"Pour {NOMS[k]}, faute de majorité, il s'en tient au cours d'hier, ")
                + _vi(euros(veilles[k]))
                + ". "
            )
            continue
        v = paris[k] / veilles[k] - 1
        if k == "BTC":
            p1 += Markup("{} {} pour le bitcoin ce soir, contre {} hier, soit {} de {}. ").format(
                lead, _vi(euros(paris[k])), euros(veilles[k]), "une hausse" if v > 0 else "un repli", _vi(pct_fr(v))
            )
        else:
            p1 += Markup("{} {}, contre {}. ").format(lead, _vi(euros(paris[k])), euros(veilles[k]))
    paras = [p1]
    if mois:
        ecart = veilles["BTC"] / mois - 1
        verbe = "gagné" if ecart > 0 else "cédé"
        paras.append(escape(_tour(jour, phrases.CONTEXTE).format(mois=euros(mois), verbe=verbe, ecart=pct_fr(ecart))))
    if abs(s) >= 2:
        banque = phrases.SERIE["defaites" if s < 0 else "victoires"]
        paras.append(escape(_tour(jour, banque).format(n=_mot(abs(s)), N=_maj(_mot(abs(s))))))
    return paras


# ——— hier ———


def hier(jour: str, lignes: list[dict], resultat: dict, taux: float, s: int) -> dict:
    """Titre, sous-titre et récit de la rubrique « Hier ». lignes : celles du numéro d'hier, avec leur note."""
    g, j = resultat["gagnes"], resultat["joues"]
    cle = "nul" if not j else f"{g}/{j}"
    if cle == "1/2":
        cle += next(lg["symbole"] for lg in lignes if lg["note"] and lg["note"]["gagne"])
    if abs(s) >= 2:
        n = _mot(abs(s))
        titre = _tour(jour, phrases.TITRES_SERIE["defaites" if s < 0 else "victoires"]).format(n=n, N=_maj(n))
    else:
        titre = _tour(jour, phrases.TITRES_HIER[cle[:3]])
    return {
        "titre": titre,
        "sous_titre": _tour(jour, phrases.SOUS_TITRES[cle]),
        "recit": " ".join(_recit(jour, i, lg, taux) for i, lg in enumerate(lignes) if lg["note"]),
    }


def _recit(jour: str, i: int, lg: dict, taux: float) -> str:
    pv, rv = lg["valeur"] / lg["veille"] - 1, lg["reel"] / lg["veille"] - 1
    if lg["note"]["gagne"] is None:
        cas = "egalite"
    elif lg["note"]["gagne"]:
        cas = "gagne"
    else:
        cas = "autre_sens" if (pv > 0) != (rv > 0) else "trop_court"
    nom = NOMS[lg["symbole"]]
    return _tour(jour, phrases.RECITS[cas], i).format(
        Nom=_maj(nom), nom=nom, reel=euros(lg["reel"] * taux), rv=pct_fr(rv, True), pv=pct_fr(pv, True)
    )


# ——— l'avis, le portrait, le chiffre, le carnet ———


def avis(jour: str, s: int, votes: dict[str, list[int]], meteo: dict | None, place: dict | None) -> dict:
    partage = [NOMS[k] for k, v in votes.items() if sum(x > 0 for x in v) == 3]
    if s <= -3:
        cle = "serie_defaites"
    elif s >= 3:
        cle = "serie_victoires"
    elif partage:
        cle = "partage"
    elif meteo and meteo["niveau"] == 5:
        cle = "tempete"
    elif meteo and meteo["niveau"] == 1:
        cle = "calme"
    elif place and place["valeur"] > place["garde"] * 1.02:
        cle = "budget_devant"
    elif place and place["valeur"] < place["garde"] * 0.98:
        cle = "budget_derriere"
    else:
        cle = "defaut"
    titre, *paras = _tour(jour, editos.AVIS[cle])
    valeurs = {
        "serie": _mot(abs(s)).capitalize(),
        "crypto": " et ".join(partage),
        "agitation": pct_fr(meteo["semaine"]) if meteo else "",
        "v": euros(place["valeur"]) if place else "",
        "g": euros(place["garde"]) if place else "",
    }
    return {"titre": titre, "paras": [p.format(**valeurs) for p in paras]}


def portrait(numero: int, votes: dict[str, list[int]]) -> dict:
    i = (numero - 1) % len(textes.MEMBRES)
    nom, pronom, horizon, portraits = textes.MEMBRES[i]
    texte = portraits[(numero - 1) // len(textes.MEMBRES) % len(portraits)]
    vb, ve = ("la hausse" if votes[k][i] > 0 else "la baisse" for k in ("BTC", "ETH"))
    ce_soir = (
        f"Ce soir, {pronom} vote {vb} pour le bitcoin comme pour l'ether."
        if vb == ve
        else f"Ce soir, {pronom} vote {vb} pour le bitcoin et {ve} pour l'ether."
    )
    return {"nom": _maj(nom), "horizon": horizon, "texte": f"{texte} {ce_soir}"}


def chiffre(
    numero: int, btc_mois: float | None, eth_mois: float | None, bilan: dict | None, depuis: str
) -> dict | None:
    """Un nombre par jour, à tour de rôle : le bitcoin et l'ether sur trente jours, la part des paris gagnés."""
    choix = []
    if btc_mois is not None:
        choix.append((pct_fr(btc_mois, True), "le bitcoin sur trente jours."))
    if eth_mois is not None:
        choix.append((pct_fr(eth_mois, True), "l'ether sur trente jours."))
    if bilan and bilan["joues"]:
        choix.append(
            (
                f"{bilan['gagnes']} sur {bilan['joues']}",
                f"les paris gagnés par le conseil depuis le {_le(date.fromisoformat(depuis))}.",
            )
        )
    if not choix:
        return None
    valeur, texte = choix[numero % len(choix)]
    return {"valeur": valeur, "texte": texte}


def saviez(jour: str) -> str:
    return _tour(jour, textes.SAVIEZ)


def carnet(jour: str) -> str:
    """Le prochain anniversaire du carnet, aujourd'hui compris."""
    d = date.fromisoformat(jour)

    def prochaine(mmjj: str) -> date:
        m, j = map(int, mmjj.split("-"))
        cette_annee = date(d.year, m, j)
        return cette_annee if cette_annee >= d else date(d.year + 1, m, j)

    quand, annee, quoi = min(
        ((prochaine(mj), a, q) for mj, a, q in textes.CARNET if prochaine(mj).year > a), key=lambda t: t[0]
    )
    k = (quand - d).days
    if k == 0:
        return f"Il y a {quand.year - annee} ans jour pour jour, {quoi}."
    dans = "Demain" if k == 1 else f"Dans {k} jours"
    return f"{dans}, le {_le(quand)}, un anniversaire : en {annee}, {quoi}."
