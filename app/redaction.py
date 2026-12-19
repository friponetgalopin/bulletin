"""La rédaction : choisit et remplit les textes du numéro (app/textes.py) à partir des chiffres calculés par
app/journal.py. Les chiffres du jour sortent en <b class="vi">, le seul endroit où le violet entre dans le texte."""

import hashlib
from datetime import date

from markupsafe import Markup, escape

from app import textes
from app.web import MOIS_LONGS, euros, pct_fr

NOMBRES = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix"]
NOMS = {"BTC": "le bitcoin", "ETH": "l'ether"}


def _mot(n: int) -> str:
    return NOMBRES[n] if n < len(NOMBRES) else str(n)


def _vi(texte: str) -> Markup:
    return Markup('<b class="vi">{}</b>').format(texte)


def _tirer(jour: str, banque: list[str]) -> str:
    return banque[int(hashlib.md5(jour.encode()).hexdigest(), 16) % len(banque)]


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
    votes: dict[str, list[int]], paris: dict[str, float], veilles: dict[str, float], mois: float | None, s: int
) -> list[Markup]:
    """Les paragraphes de l'article de une, montants en euros. mois : le bitcoin il y a trente jours ; s : serie()."""
    hausse = {k: sum(x > 0 for x in v) for k, v in votes.items()}
    sens = {k: "partage" if h == 3 else "hausse" if h > 3 else "baisse" for k, h in hausse.items()}
    if sens["BTC"] == sens["ETH"] != "partage" and hausse["BTC"] in (0, 6) and hausse["ETH"] == hausse["BTC"]:
        tete = (
            f"La séance n'a pas duré. Le conseil de classe a voté la {sens['BTC']} à l'unanimité, "
            "pour le bitcoin comme pour l'ether."
        )
    elif "partage" in sens.values():
        qui = " et ".join(NOMS[k] for k in sens if sens[k] == "partage")
        tete = f"Séance serrée au conseil de classe : trois voix contre trois pour {qui}."
    elif sens["BTC"] == sens["ETH"]:
        nb, ne = (_mot(max(hausse[k], 6 - hausse[k])) for k in ("BTC", "ETH"))
        tete = (
            f"Le conseil de classe penche pour la {sens['BTC']} : {nb} voix sur six pour le bitcoin, {ne} pour l'ether."
        )
    else:
        tete = (
            f"Le conseil de classe s'est divisé cette nuit : il voit le bitcoin à la {sens['BTC']} "
            f"et l'ether à la {sens['ETH']}."
        )
    p1 = Markup("<span class='lieu'>Paris, 2 h 30.</span> — ") + escape(tete) + " "
    for k in ("BTC", "ETH"):
        lead = "Il vise" if k == "BTC" else "Pour l'ether, la cible est fixée à"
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
        paras.append(
            Markup(
                escape(
                    f"Il y a trente jours, le bitcoin cotait {euros(mois)} ; il a {verbe} {pct_fr(ecart)} depuis. "
                    "Aucun des six membres ne regarde la seule séance d'hier : la Pressée compare à la semaine "
                    "passée, la Sage à l'an dernier, "
                    "les autres entre les deux."
                )
            )
        )
    if s <= -2:
        paras.append(
            Markup(
                escape(
                    f"Reste que le marché, lui, ne vote pas. {_mot(-s).capitalize()} soirs de suite, "
                    "il a démenti le conseil."
                )
            )
        )
    elif s >= 2:
        paras.append(Markup(escape(f"Le conseil reste sur {_mot(s)} soirées sans faute. Il ne s'en vante pas.")))
    return paras


# ——— hier ———

SOUS_TITRES = {
    "2/2": ["Carton plein.", "Deux sur deux.", "Sans faute.", "Le conseil a vu juste sur toute la ligne."],
    "0/2": ["Zéro pointé.", "Soirée blanche.", "« Rien ne bouge » l'emporte deux fois.", "Le conseil repassera."],
    "1/2BTC": ["Le bitcoin sauve la soirée.", "Un partout, grâce au bitcoin."],
    "1/2ETH": ["L'ether sauve la soirée.", "Un partout, grâce à l'ether."],
    "1/1": ["Un gagné, un nul."],
    "0/1": ["Un perdu, un nul."],
    "nul": ["Deux nuls : le conseil n'avait rien parié."],
}


def hier(jour: str, lignes: list[dict], resultat: dict, taux: float, s: int) -> dict:
    """Titre, sous-titre et récit de la rubrique « Hier ». lignes : celles du numéro d'hier, avec leur note."""
    g, j = resultat["gagnes"], resultat["joues"]
    cle = "nul" if not j else f"{g}/{j}"
    if cle == "1/2":
        cle += next(lg["symbole"] for lg in lignes if lg["note"] and lg["note"]["gagne"])
    if s <= -2:
        titre = f"{_mot(-s).capitalize()} soirs, {_mot(-s)} revers"
    elif s >= 2:
        titre = f"{_mot(s).capitalize()} soirs sans faute"
    else:
        titre = {
            "2/2": "Carton plein",
            "0/2": "Le marché dit non",
            "nul": "Rien à juger",
            "1/1": "Un gagné, un nul",
            "0/1": "Un perdu, un nul",
        }.get(cle[:3], "Un partout")
    return {
        "titre": titre,
        "sous_titre": _tirer(jour, SOUS_TITRES[cle]),
        "recit": " ".join(_recit(lg, taux) for lg in lignes if lg["note"]),
    }


def _recit(lg: dict, taux: float) -> str:
    nom = NOMS[lg["symbole"]].capitalize()
    pv, rv = lg["valeur"] / lg["veille"] - 1, lg["reel"] / lg["veille"] - 1
    if lg["note"]["gagne"] is None:
        return f"{nom} n'était pas parié, le conseil s'étant partagé ; il a fini à {pct_fr(rv, True)}."
    if lg["note"]["gagne"]:
        return (
            f"{nom} a fini à {euros(lg['reel'] * taux)}, {pct_fr(rv, True)}, pour un pari à {pct_fr(pv, True)} : "
            "plus près que « rien ne bouge »."
        )
    if (pv > 0) != (rv > 0):
        return (
            f"{nom} est parti dans l'autre sens : {pct_fr(rv, True)} quand le conseil l'attendait à {pct_fr(pv, True)}."
        )
    return (
        f"{nom} a pris le bon chemin mais s'est arrêté en route : {pct_fr(rv, True)} pour un pari à "
        f"{pct_fr(pv, True)}. « Rien ne bouge » était plus près."
    )


# ——— l'avis, le portrait, le chiffre, le carnet ———


def avis(s: int, votes: dict[str, list[int]], meteo: dict | None, place: dict | None) -> dict:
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
    titre, paras = textes.AVIS[cle]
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
    nom, pronom, horizon, texte = textes.MEMBRES[i]
    vb, ve = ("la hausse" if votes[k][i] > 0 else "la baisse" for k in ("BTC", "ETH"))
    ce_soir = (
        f"Ce soir, {pronom} vote {vb} pour le bitcoin comme pour l'ether."
        if vb == ve
        else f"Ce soir, {pronom} vote {vb} pour le bitcoin et {ve} pour l'ether."
    )
    return {"nom": nom[0].upper() + nom[1:], "horizon": horizon, "texte": f"{texte} {ce_soir}"}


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
    return textes.SAVIEZ[date.fromisoformat(jour).toordinal() % len(textes.SAVIEZ)]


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
