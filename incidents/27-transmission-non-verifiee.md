## Problème

Une procédure automatisée prévoyait de produire un document puis de
l'envoyer par courrier électronique. Le document a été créé, mais
l'envoi prévu n'a pas été effectué correctement.

## Symptômes

Le document était disponible, mais rien ne confirmait son envoi à
l'adresse prévue.

## Conséquences

Il fallait vérifier séparément si le document avait été transmis.
Sa présence ne suffisait pas à confirmer la fin de la procédure.

## Solution

Suivre deux étapes distinctes : vérifier le document produit, puis
contrôler l'adresse de destination et le résultat de l'envoi. Si ce
résultat manque, indiquer « document créé, envoi non confirmé ».

## Règle qui en découle

Ne pas déduire le succès d'un envoi de la seule existence du fichier.
Chaque étape obligatoire doit avoir son propre critère de réussite.
