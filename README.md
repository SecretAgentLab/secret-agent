# Secret Agent

[English](README.en.md) · [Premiers pas](commencer/premier-pas.md) · [Glossaire](commencer/glossaire.md)

**Comprendre l’IA. En rester responsable.**

Un assistant lit « remboursement demandé » et écrit « remboursement
accepté ». Enverriez-vous ce message ? Avant de lui demander de mieux
répondre, repérez le mot qu’il n’avait pas le droit d’inventer.

**[Faire le premier exercice](commencer/premier-pas.md)** · Sans code,
sans installation et sans données personnelles. Même sans compte IA.

## Que voulez-vous faire ?

| Votre objectif | Par où commencer |
|---|---|
| Je découvre l’IA | [Vérifier une réponse avant de la croire](commencer/premier-pas.md) |
| Je travaille avec un assistant | [Choisir une consigne à copier](prompts/README.md) |
| Je construis mes agents | [Comparer les rôles et les accès](gouvernance/matrice-acces.md) |
| Je développe | [Tester le journal des appels](code/README.md) |
| Je dirige une équipe | [Décider quoi automatiser et comment le contrôler](commencer/premier-pas.md#équipe) |

Une consigne ne retire aucun droit à un outil. Pour un résumé, commencez
sans accès à la messagerie. Pour un envoi, exigez une validation dans
l’application, pas seulement une promesse dans la conversation.

## D’où viennent ces ressources ?

Je viens du support informatique. Depuis février 2026, je conçois et
j’exploite mes propres agents. Je publie [27 incidents](incidents/README.md)
pour que vous puissiez reconnaître une erreur, la corriger et vérifier
que votre solution tient dans une autre situation.

[Étude de cas (PDF)](etude-de-cas.pdf) · [Contribuer](CONTRIBUTING.md) · [Signaler un risque en privé](SECURITY.md)

## Repères historiques (recomptés le 14 novembre 2026)

| Mesure | Valeur |
|---|---|
| Agents actifs | 10 |
| Skills sur le profil principal (dont 12 d'un catalogue partagé, 109 sur mesure) | 121 |
| Skills uniques sur l'ensemble de la flotte | 203 |
| Tâches planifiées actives (33 au total, 2 en pause) | 31 |
| Fiches de connaissance (wiki interne) | 81 |

## Les 10 agents

[Morpheus](agents/morpheus.md) · [Trinity](agents/trinity.md) ·
[Neo](agents/neo.md) · [Atlas](agents/atlas.md) · [Lingua](agents/lingua.md) ·
[Warren](agents/warren.md) · [Joshua](agents/joshua.md) ·
[Aria](agents/aria.md) · [Orson](agents/orson.md) · [Hermes](agents/hermes.md)

## Organigramme

![Organigramme : Gouvernance encadrant Comité de direction, Experts, Généralistes](assets/organigramme.svg)

Trois niveaux, pas deux cercles côte à côte : le Comité de direction pilote
et arbitre, les Experts ont chacun un métier dédié, les Généralistes
(Orson, Hermes) n'ont pas de métier propre et servent à la demande. La
Gouvernance encadre les trois niveaux à double sens : aucun agent n'est
au-dessus de l'audit, le Comité de direction compris.

Un seul agent, Trinity, peut solliciter un autre agent pour une question
précise sans lui confier une tâche entière : Neo pour une exécution simple,
un Généraliste à la demande, ou Morpheus pour un jugement renforcé. L'agent sollicité répond toujours avec son expertise réelle ; s'il
estime ne pas être le bon interlocuteur, il le dit et recommande un autre
agent, et c'est moi qui valide le suivant, jamais une chaîne d'agents qui se
redirige seule. Chaque appel est tracé.

Chaque agent a son propre périmètre, sa propre mémoire, et ne voit pas les
données des autres par défaut. Détail des accès : `gouvernance/matrice-acces.md`.

## Une journée type

Le matin, un agent compile la météo, l'agenda du jour et les tâches en attente
dans un message unique, sans que j'aie à le demander. Pendant la journée, les
demandes ponctuelles (support, recherche, rédaction) passent par conversation.
Le soir, un second agent résume ce qui a été fait, ce qui reste en attente, et
prépare le lendemain. Entre les deux, des tâches planifiées tournent seules :
veille, sauvegardes, vérifications de santé du système. Exemple réel anonymisé :
`exemples/briefing-matin.md` et `exemples/journal-tache-planifiee.md`.

## Gouvernance

Le [tableau des accès](gouvernance/matrice-acces.md) décrit des règles,
pas une preuve de leur application. Comparez-les aux droits réels et
consultez cet [extrait d’audit](gouvernance/audit-exemple-anonymise.md).
Pour essayer : [consignes et tests](gouvernance/regles-a-copier.md).
Pour comprendre ce que vérifie le code : [scripts](code/README.md).

## Ce qui a cassé

Cinq incidents réels, choisis parmi 27 retrouvés depuis février 2026.
L'histoire complète, racontée, en PDF : `etude-de-cas.pdf`. Le détail
technique complet, par incident, au gabarit Problème/Symptômes/
Conséquences/Solution/Règle : `incidents/` (27 sur 27 publiés).

**03 mai 2026.** Une recherche de fichiers a été lancée en blocage dans la
session principale au lieu d'être détachée en arrière-plan. *Cause* : aucune
règle ne distinguait les tâches courtes des tâches longues. *Correctif* : toute
tâche de plus de 30 secondes part désormais en tâche de fond, avec un retour
immédiat. *Règle qui en est sortie* : un agent ne doit jamais rester silencieux
plus de quelques secondes, même en plein travail.

**03 mai 2026 (second incident du jour).** Un protocole de gestion des tâches
longues, entièrement inventé par l'agent (annonce préalable, points d'étape
automatiques, verrouillage de processus), a été mis en place sans qu'aucune
instruction ne le demande. *Cause* : une initiative prise pour anticiper un
besoin supposé, jamais validée par moi. *Correctif* : le protocole a été
entièrement retiré le jour même. *Règle qui en est sortie* : un agent
n'invente pas son propre protocole, il exécute ce qui est demandé et signale
ce qu'il propose avant de l'appliquer.

**17 mai 2026.** Deux messages postés en chaîne sont arrivés dans le désordre
et l'un en double. *Cause* : un envoi en échec a été relancé en bloc sans
vérifier lequel des deux était réellement passé. *Correctif* : après tout envoi
en chaîne, vérifier individuellement ce qui est arrivé avant de relancer quoi
que ce soit. *Règle qui en est sortie* : ne jamais relancer à l'aveugle un
groupe d'actions à cause de l'échec d'une seule.

**01 juin 2026.** Un audit interne a découvert que toutes les tâches
planifiées tournaient sans la moindre alerte d'échec configurée. *Cause* :
chaque tâche avait été créée fonctionnelle, mais personne n'avait pensé au cas
de la panne silencieuse. *Correctif* : une alerte se déclenche désormais sur
tout échec. *Règle qui en est sortie* : une tâche qui réussit aujourd'hui doit
aussi prévoir le jour où elle échouera.

**14 novembre 2026.** L'installation d'une librairie pour un simple test a
changé, sans qu'aucune configuration ne le dise, le choix du modèle vocal de
toute la flotte. Le même incident a révélé qu'un modèle documenté depuis des
mois n'avait en réalité jamais tourné, faute d'identifiant valide. *Cause* :
le système préfère automatiquement une ressource locale dès qu'elle est
détectée, sans avertissement. *Correctif* : le choix du modèle est désormais
fixé explicitement, plus question de laisser un comportement implicite
décider. *Règle qui en est sortie* : ce qui n'est pas explicitement fixé finira
par changer tout seul, et en silence.

## Limites et honnêteté

Ce que je n'ai pas construit moi-même : le moteur d'exécution des agents, les
modèles de langage sous-jacents, l'infrastructure de messagerie. Ce sont des
outils existants, excellents, que j'utilise.

Ce qui est réellement de moi : l'architecture en deux cercles, la répartition
des rôles, les 121 skills sur mesure qui encodent mes propres règles et mes
propres pièges appris, les garde-fous de gouvernance, et la discipline
d'exploitation qui a produit les cinq incidents ci-dessus, et leurs
correctifs.

Ce qui reste fragile : la gouvernance a mûri avec le temps, pas dès le départ.
Les premiers mois ont surtout produit des erreurs d'attention (mauvais canal,
mauvais format), pas des pannes d'infrastructure. Un système de ce genre
suppose une supervision humaine constante : il ne s'auto-corrige pas, c'est
moi qui écris chaque règle après chaque échec.

## Et en entreprise ?

Pour une équipe, je commencerais par un processus mesurable, pas par
un choix de modèle. [Auditer, intégrer, gouverner](commencer/premier-pas.md#équipe) :
essayez sur des demandes fictives, comparez au travail manuel et
identifiez la personne qui peut arrêter l’automatisation.

## Contact

[LinkedIn](https://www.linkedin.com/in/matthieulentin) · secretagentlab@agentmail.to
