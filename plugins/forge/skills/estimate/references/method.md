# Méthode de chiffrage

## 1. Phases par type de story

| Phase | f | r | t | Ce qu'elle couvre |
|---|:-:|:-:|:-:|---|
| Cadrage fonctionnel | ✓ | — | — | Pitch : faire émerger et challenger le besoin. |
| Conception technique | ✓ | ✓ | ✓ | Plan : approche, découpage, stratégie de test. |
| Implémentation | ✓ | ✓ | ✓ | Code, migrations, configuration. t : mesure de la baseline avant modification ; drapeau de bascule seulement si le plan en prévoit un. |
| Tests | ✓ | ✓ | ✓ | Tests automatisés et vérification manuelle. r : tests de caractérisation écrits avant de toucher au code. t : nouvelle mesure après chaque étape pour prouver le gain. |
| Review et corrections | ✓ | ✓ | ✓ | La review et la reprise de ses remarques. |
| Documentation de clôture | ✓ | ✓ | ✓ | Sync (pitch réaligné, critères, dette, leçons), documentation utilisateur si l'écran change. |
| Release et déploiement | ✓ | ✓ | ✓ | Forfait fixe de 0,5 h : changelog, tag, mise en production, vérification. Ne se ré-estime pas. |

- En refacto, les tests de caractérisation font souvent la moitié de l'effort et sont le premier
  poste oublié.
- En tech, le temps de mesure (baseline, puis après chaque étape) se compte.
- Contexte solo : pas de phase « intégration » ni « coordination ». Les échanges client entrent
  dans le cadrage.
- Une phase dont l'artifact existe déjà (pitch ou plan écrit) est marquée `déjà fait` : son temps
  est consommé, l'utilisateur décide de le facturer ou de ne chiffrer que le reste.

## 2. Facteurs IA par phase

Facteur = temps avec IA / temps de référence. L'IA accélère ce qui se produit (code, tests, doc,
exploration), pas ce qui est humain (arbitrage, validation, mise en production). Il s'applique par
phase, jamais en bloc sur le total.

| Phase | Facteur | Pourquoi |
|---|:-:|---|
| Cadrage fonctionnel | ~0,6 | Le besoin vient de l'humain et du client. |
| Conception technique | ~0,5 | Exploration et propositions accélérées ; les arbitrages restent humains. |
| Implémentation | ~0,3–0,4 | Le plus gros gain ; l'humain pilote et valide. |
| Tests | ~0,3–0,4 | Tests générés vite ; la vérification exploratoire reste en partie humaine. |
| Review et corrections | ~0,6 | La décision et les reprises restent pilotées. |
| Documentation de clôture | ~0,3 | Presque entièrement automatisée. |
| Release et déploiement | 1 | Forfait de 0,5 h dans les deux colonnes. |

Le ratio global est donc toujours plus faible que celui de l'implémentation. Un utilisateur rodé à
l'outil tire plus de gain : ajuste les facteurs de l'implémentation, des tests et de la doc, jamais
ceux de la release ni la part humaine de la review et de la conception.

## 3. Marge d'incertitude

Un seul pourcentage, appliqué au total de chaque colonne, choisi selon le flou réel :

| Niveau | Marge | Quand |
|---|:-:|---|
| Faible | +10 % | Plan détaillé, stack et domaine maîtrisés, peu de transverse, zone couverte par des tests, aucune question ouverte majeure. |
| Moyenne | +20 % | Pitch clair sans plan, ou plan avec quelques inconnues ; transverse modéré ; une ou deux questions ouvertes ; zone en partie testée. |
| Élevée | +35 % et plus | Questions ouvertes structurantes, domaine ou stack peu connus, fort transverse, code ancien sans tests, dépendance externe mal connue. Donner une fourchette basse / haute. |

La marge suit la matière : pas de marge faible sur un pitch seul. Quand elle monte, mieux vaut
proposer de cadrer davantage (`/forge:plan`) que de la gonfler.

## 4. Poser le total

Pour chaque colonne :

1. **Somme des phases** (facteur IA appliqué phase par phase dans la seconde colonne) ;
2. **Total avec marge** = somme × (1 + marge) : le chiffre d'engagement.

Quatre repères en tout : référence (somme, avec marge) et avec IA (somme, avec marge). En
incertitude élevée : `bas` = somme × (1 + marge basse), `haut` = somme × (1 + marge haute). Sur
une grosse story, l'équivalent en jours peut figurer entre parenthèses ; l'heure reste l'unité.
