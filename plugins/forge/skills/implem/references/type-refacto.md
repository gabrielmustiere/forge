# Implem r — refacto

Le comportement externe ne change pas. Le verrou se pose avant toute modification du code de
production.

**Verrou** :

1. Lance les tests existants que le plan désigne comme filet, restreints au périmètre. Un test
   déjà rouge : arrête-toi, la suite se répare avant le refacto.
2. Écris les tests de `### Tests de caractérisation` : ils capturent ce que le code fait
   aujourd'hui, même si ça paraît étrange. Lance-les sur l'ancien code ; ils doivent passer. Un
   échec veut dire que la capture est fausse : corrige le test, pas le code.
3. Cite la sortie du lanceur (nombre de tests, statut) : c'est la preuve du verrou. Aucun commit
   n'est exigé. Si l'étape 1 du plan est la caractérisation, coche-la.

**Pendant les étapes** : la caractérisation et le filet tournent après chaque étape, en plus de
la QA. Garde `## Comportement externe à préserver` sous les yeux. Un test qui casse :

- c'est une régression : corrige le code et relance ;
- le test verrouillait un comportement que le plan change : arrête-toi, ce n'est plus un refacto
  pur. Propose de sortir ce changement dans une autre story, ou de réviser le plan avec
  `/forge:plan`.

Un test de caractérisation ne se modifie pas pour passer.

**Coexistence** : si le plan garde l'ancien code en place pendant la bascule, il reste jusqu'à ce
que tous les `### Clients identifiés` soient passés au nouveau. Ce qui reste en place à la fin
(ancien code, drapeau) va dans les écarts, avec sa raison.

**Bilan** : le nombre de tests de caractérisation verts avant et après.
