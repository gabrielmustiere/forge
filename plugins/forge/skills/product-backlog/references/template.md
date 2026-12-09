# Format de `forge/product-backlog.md`

````markdown
# Product Backlog — <Nom du projet>

> Carte des capacités et backlog priorisé, dérivés de `forge/vision.md`.

## Domaines fonctionnels

| # | Domaine | Ce qu'il couvre |
|---|---|---|
| D1 | <Nom> | <une ligne> |

## Capacités

### D1 — <Domaine>

- **C1.1** — <acteur> peut <verbe> <objet métier> (pour <bénéfice>).

## Parcours utilisateurs principaux

### P1 — <Nom du parcours>

- **Acteur** : <un utilisateur de « L'audience » de la vision>.
- **Déclencheur** : <ce qui lance le parcours>.
- **Étapes** : C1.1 → C1.3 → C2.5.
- **État final** : <ce qui a changé>.
- **Fréquence** : <estimation>. <!-- ajouter « Partiel au MVP : C2.5 en V2. » si besoin -->

## Règles métier transverses

<!-- Sous-titres seulement s'ils ont du contenu : Permissions et rôles, Workflows et états, Contraintes de gestion, Exigences réglementaires, Conventions. Sinon « Aucune. » -->
- <règle valable pour plusieurs capacités>

## Backlog priorisé

> Cases dérivées des stories livrées (`Backlog` et `Statut : livrée` du pitch, dans HEAD) : une case cochée à la main est décochée à la passe suivante.

### MVP — <Lancement> · `1/2 livrées`

- [x] `import-clients-csv` — Permettre au commercial d'importer ses clients depuis un CSV. · C1.1, C1.2 · dép. —
- [ ] `relance-facture-j15` — Relancer automatiquement une facture impayée à J+15. · C2.3 · dép. `import-clients-csv`

### V2 — <Court terme> · `0/1 livrées`

- [ ] `<slug>` — <Pitch en une ligne>. · <capacités> · dép. <slugs ou —>

### V3 — <Long terme>

Aucune.

## Notes pour `/forge:pitch`

<Pointeurs bruts : sensibilités, écrans esquissés, dépendances externes. Lister, pas concevoir.>

## Dette

<!-- Ajoutée par /forge:sync ; cochée à la main ou par la story qui la traite. « Aucune. » sinon. -->
- [ ] <dette, en une phrase> — story NNN-x-slug
````

## Ligne de backlog

```markdown
- [ ] `<slug>` — <Pitch en une ligne>. · <capacités> · dép. <dépendances>
```

- Une ligne, un item de liste : une case Markdown ne se rend qu'en début d'item, jamais dans un
  tableau.
- Les champs se séparent par ` · `. Sans dépendance : `dép. —`.
- Pas de ligne d'état sous l'item : l'étape d'une story en cours se lit avec `/forge:status`.
- Le titre d'horizon porte `n/N livrées` : `n` lignes cochées sur `N`. Horizon vide : pas de
  compteur, et « Aucune. ».
