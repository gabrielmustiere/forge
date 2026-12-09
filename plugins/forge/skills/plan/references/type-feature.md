# Type f — feature

Le pitch dit quoi et pourquoi ; le plan dit comment. Il ne re-justifie pas le besoin, il renvoie
au pitch (`> **Amont** : pitch.md`).

**Entrée** : `pitch.md` dans le dossier de la story. Sans pitch, ou avec un pitch trop flou pour
concevoir (règles non vérifiables, critères absents) : arrête-toi et propose
`/forge:feature-pitch <slug>` plutôt que d'inventer le fonctionnel. Une règle métier qui change
pendant l'atelier se corrige dans le pitch, pas dans le plan.

**Explorer** : le code du domaine touché (modèle, services, configuration, vues et leurs
overrides, tests existants) et le point d'extension que le framework prévoit.

**Graine de l'arbre** : les `## Questions ouvertes` du pitch, surtout celles marquées `(plan)` →
mécanisme d'extension, sans modifier le vendor → modèle et migration (rétrocompatibilité, reprise
des données existantes) → interface et formulaires → droits, API, i18n, emails selon les
`## Impacts transverses` du pitch → niveaux de test → ordre d'exécution.

**Une branche s'arrête** à ce que l'implémentation ne devrait pas trancher seule.

**Sections** : les sections communes seulement, sans `## Motivation` (le pitch la porte). Quand
une structure persistante change, `## Modèle de données` donne champs, types, nullabilité,
contraintes, côté propriétaire et cascade des relations.

**Ordre d'exécution** : des fondations vers l'interface (modèle → logique → intégration →
écran), les tests dans l'étape qui crée le code qu'ils couvrent.

**ADR** : une dépendance, un modèle de données ou une frontière de module qui survivront à la
feature.
