# PITCH — Bulletin

## Auteur

Fripon

## Projet

Bulletin : chaque jour, un pari sur le prix du BTC et de l'ETH le lendemain, noté le jour suivant, et une
consigne : acheter, vendre, échanger ou ne rien faire.

## Problème

On a envie de voir si une règle simple peut deviner le prix des cryptos mieux que le pari le plus bête,
« demain, rien ne bouge ». La revue dit que c'est presque impossible : Bulletin en fait un jeu. Les
« prédictions » qu'on croise ne disent jamais si elles avaient raison.

## Pour qui

Nous deux, sur téléphone, un coup d'œil par jour. Pour le jeu d'abord ; si les résultats tiennent, la question d'y
mettre un vrai budget viendra plus tard.

## Le modèle

Une règle simple, choisie à partir de la revue de la littérature consignée dans [MODELE.md](MODELE.md), fixe
la valeur pariée et la consigne du jour. Elle est gelée et datée ; toute modification ultérieure crée une
nouvelle version dont le score repart de zéro.

## Version minimale

1. Le site affiche pour BTC et ETH la valeur qu'il parie pour demain.
2. Il donne la consigne du jour sur un budget fictif en USDC : acheter, vendre ou échanger un montant précis, ou
   ne rien faire.
3. Le lendemain, le pari est noté automatiquement : son écart au vrai prix, et s'il a fait mieux ou moins bien
   que « rien ne bouge ». Le site tient le compte des paris gagnés.
4. Une courbe montre la valeur du budget fictif, frais compris, à côté de celle de « acheter au départ et garder ».

## Fini quand

MODELE.md est écrit et justifie le choix de la règle, la règle est gelée avant la fin de la semaine, et le site
produit, note et affiche seul ses paris et ses consignes chaque jour.

## Hors scope

Argent réel et passage d'ordres, fourchette ou intervalle de confiance, autres cryptos que BTC et ETH, comptes utilisateurs, notifications, affichage
des résultats sur le passé, modification du modèle après son gel (sauf en nouvelle version).
