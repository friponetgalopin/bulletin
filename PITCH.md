# PITCH — Bulletin

## Auteur

Fripon

## Projet

Bulletin : chaque jour, une prévision du BTC et de l'ETH pour le lendemain, et une consigne : acheter, vendre,
échanger ou ne rien faire.

## Problème

On a envie de savoir si des règles simples peuvent lire le marché des cryptos mieux que le hasard. Les
« prédictions » qu'on croise ne disent jamais si elles avaient raison, ni ce qu'elles auraient rapporté une fois
les frais payés.

## Pour qui

Nous deux, sur téléphone, un coup d'œil par jour. Pour le jeu d'abord ; si les résultats tiennent, la question d'y
mettre un vrai budget viendra plus tard.

## Le modèle

Construit à partir d'une revue de la littérature (académique et praticiens), consignée dans
[MODELE.md](MODELE.md). On ne retient que des hypothèses qui ont une raison économique, avec peu de règles
candidates. Elles sont réglées sur 2017-2021, puis jugées une seule fois sur 2022-2026, frais SwissBorg compris.
Ce résultat sert à choisir le modèle ; il n'est pas affiché sur le site. La meilleure règle est gelée et datée ;
toute modification ultérieure crée une nouvelle version dont le score repart de zéro.

## Version minimale

1. Le site affiche pour BTC et ETH la direction prévue pour demain, avec sa confiance et une fourchette de prix.
2. Il donne la consigne du jour sur un budget fictif en USDC : acheter, vendre ou échanger un montant précis, ou
   ne rien faire.
3. Le lendemain, la prévision est corrigée automatiquement et notée.
4. Une courbe montre la valeur du budget fictif, frais compris, à côté de celle de « acheter au départ et garder ».

## Fini quand

MODELE.md est écrit et justifie le choix du modèle, le modèle est gelé avant la fin de la semaine, et le site a
produit, corrigé et noté seul ses prévisions et consignes au moins 3 jours de suite.

## Hors scope

Argent réel et passage d'ordres, autres cryptos que BTC et ETH, comptes utilisateurs, notifications, affichage
des résultats sur le passé, modification du modèle après son gel (sauf en nouvelle version).
