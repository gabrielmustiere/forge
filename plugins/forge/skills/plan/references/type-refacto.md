# Type r — refacto

Le comportement externe reste strictement identique ; seule la structure change. Si un
comportement doit bouger, ce n'est plus un refacto : feature ou `t`, dans une autre story.

**Entrée** : ce qu'on restructure et le driver (couplage, testabilité, feature suivante bloquée,
dette mesurée). Sans driver clair, challenge : soit c'est cosmétique, soit le vrai problème est
ailleurs.

**Explorer** : le code visé en entier, tous ses appelants (`git blame` pour l'historique), les
tests qui le couvrent et leur couverture (forte, partielle, nulle).

**Graine de l'arbre** : forme cible en 3 ou 4 lignes → comportement observable à préserver
(URLs, routes, signatures publiques, réponses, effets de bord, vues, messages, cloisonnement) →
le filet existant suffit-il ? → tests de caractérisation à écrire (entrée → sortie actuelle, sans
juger) → étapes réversibles, coexistence de l'ancien et du nouveau code ou non.

**Règle** : on ne touche que du code dont le comportement est observable par un test. Un plan
`r` a donc toujours sa `### Tests de caractérisation` : la table des tests à écrire, ou « Aucun »
argumenté avec le risque accepté. Si la couverture manque, l'étape 1 de l'Ordre d'exécution écrit
la caractérisation.

**Une branche s'arrête** au comportement, au test qui le verrouille et à l'étape réversible.

**Sections propres** : `## Motivation` (au moins un chiffre vérifiable : lignes, occurrences,
durée mesurée), `### Forme cible`, `### Clients identifiés` (chaque catégorie dite affectée ou
non), `## Comportement externe à préserver` (chaque invariant dit « inchangé »),
`### Tests de caractérisation`. `## Modèle de données` dit presque toujours « Aucun impact
modèle. » ; un impact est un signal pour la review.

**ADR** : un découpage ou un pattern qui survivra au refacto.
