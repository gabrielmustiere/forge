# Challenger une décision

La méthode des ateliers (`feature-pitch`, `plan`, `vision`, `adr`, `grill`). Le but n'est pas de
poser des questions, c'est d'obtenir les quelques réponses que seul l'utilisateur connaît.

## 1. Hypothèses d'abord, questions ensuite

Commence par lire tout ce qui peut trancher : le code, `forge/vision.md`, `forge/stack.md`,
`forge/product-backlog.md`, `forge/adr/`, le document amont de la story. Ce que le dépôt dit se
lit, il ne se demande pas.

Puis présente **un récapitulatif d'hypothèses** : ce que tu retiens pour chaque point, avec sa
source en quelques mots (« lu dans `src/Order/OrderTotals.php:58` », « déduit de la règle 2 du
pitch », « choix par défaut »). L'utilisateur corrige ce qui ne va pas d'un seul message.

Ne pose ensuite de questions que sur les **vraies bifurcations** : une intention, une priorité,
une contrainte extérieure, un choix dont les deux réponses donnent des documents différents.
Vise 3 ou 4 questions pour une story ordinaire.

## 2. Une question = une recommandation

Chaque question arrive avec ta réponse recommandée et sa raison en une ligne. Avec
`AskUserQuestion`, l'option recommandée vient en premier et porte `(Recommandé)`. Quand la
réponse dépend de ce que seul l'utilisateur sait (priorité commerciale, contrainte client), dis
« pas de recommandation : ça dépend de X » plutôt que d'en inventer une.

## 3. L'arbre

Ne pose une question que si ses prérequis sont tranchés : on ne choisit pas les permissions
d'une API avant de savoir s'il y a une API. Une réponse ferme des branches (« pas d'API » ferme
authentification et versionnage) : dis-le en une ligne. Un round tient en 1 à 3 questions, une
seule quand elle redessine l'arbre.

Une branche est close quand elle est **tranchée**, **lue** dans le dépôt, **écartée**
(→ `## Hors scope`), **déléguée** à l'étape suivante ou **laissée ouverte** par l'utilisateur.
Les deux derniers cas vont dans `## Questions ouvertes`, avec leur recommandation :
`**<Question>** : <énoncé>. Options : (a) …, (b) …. Recommandé : (a), <raison>.`

## 4. Le bon niveau

- Le pitch s'arrête à la règle métier et au critère observable. Le plan s'arrête à ce que
  l'implémentation ne devrait pas trancher seule. Plus bas, c'est le travail de l'étape suivante.
- Ne repose pas ce que l'amont a tranché, sauf pour signaler une contradiction.
- Pas de question sans conséquence sur le document.
- « Je ne sais pas » est une réponse : la branche part en Questions ouvertes. Ce qui demande un
  essai (un rendu, une mesure) se note « à prototyper ».
- Adapte-toi à la maturité du projet : sur un POC ou un projet local, ne creuse ni les seuils
  chiffrés, ni la préproduction, ni le déploiement progressif.
- Au-delà d'une quinzaine de branches ouvertes, propose de découper la story.

## 5. Écrire

Quand les bifurcations sont tranchées, montre en quelques lignes ce que tu vas écrire (les
décisions et les branches qui restent ouvertes), puis écris. Le document est dans le working
tree : l'utilisateur le corrige ensuite s'il le faut.
