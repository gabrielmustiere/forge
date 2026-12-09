# Frontières des skills

Une règle : **un artifact, un écrivain**. Un skill qui voudrait modifier l'artifact d'un autre
ne l'écrit pas : il signale l'écart et nomme le skill propriétaire. Deux écrivains sur un même
fichier, ce sont deux versions qui divergent.

## Qui écrit quoi

| Artifact | Écrivain |
|---|---|
| `forge/story/*-f-*/pitch.md` | `pitch` (+ `sync` : réalignement, cases, `Statut` ; + `product-backlog` : ligne `Backlog`) |
| `forge/story/*/plan.md` | `plan` (+ `implem` : cases de l'Ordre d'exécution, baseline remesurée dans `## Métriques`, `## Écarts d'implémentation` ; + `sync` : critères de sortie, `Statut` pour r/t) |
| `forge/story/*/review.md` | `review` (+ `implem` : cases des findings corrigés) |
| `forge/story/*/report.md` | `sync` |
| `forge/story/*/estimate.md` | `estimate` |
| `forge/vision.md` | `vision` (+ `sync`) |
| `forge/product-backlog.md` | `product-backlog` (+ `sync` : cases, `## Dette`) |
| `forge/stack.md` | `stack` (+ `sync`) |
| Glossaire : `forge/glossaire.md`, ou sa page `reference` sous `documentation/` | `glossary` (+ `sync`) |
| `forge/adr/**` | `adr` |
| `documentation/**` | `user-doc` |
| `AGENTS.md` + pont `CLAUDE.md` | `agents-md` (+ `rules` : retrait de ce qui part en règle, renvoi vers `.claude/rules/` dans le pont) |
| `.claude/rules/**` | `rules` |
| Code du projet | `implem` (+ `review` : corrections acceptées pendant la passe) |
| Commits et push | `commit` |
| `CHANGELOG.md`, fichiers de version, tags | `release` |

## Écriture git

Seuls `commit` et `release` écrivent dans git (`add`, `commit`, `push`, `tag`). Les autres
skills laissent leur travail dans le working tree, relisible par `git diff`. C'est la seule
capacité bornée : tests, build et linters du projet restent libres.

## Co-écriture

Les `+` du tableau sont des retouches ciblées, jamais des réécritures :

- `sync` retouche les documents projet seulement sur preuve tirée de la story (un hunk, un
  fichier), et le dit dans son compte rendu. Une divergence stratégique (le produit ne sert plus
  le même problème ou la même audience) ne s'absorbe pas : elle renvoie vers le propriétaire.
- `rules` ne retire de l'`AGENTS.md` que ce qu'il vient de déplacer dans `.claude/rules/`.
- `adr` ajoute une ligne `> **ADR** :` à l'en-tête du document de story d'où vient la décision.
- `product-backlog` n'écrit la ligne `Backlog` d'un pitch qu'après validation du rattachement.

Une autre co-écriture signale un découpage à revoir.

## Invocation

Les skills portent `disable-model-invocation: true` : des voisins comme `review` et `sync`, ou
`plan` et `implem`, se ressemblent trop pour un aiguillage automatique. L'utilisateur tape la
commande, ou demande explicitement d'enchaîner. Seul `adr` se déclenche seul : il n'a pas de
voisin et n'ajoute qu'une ligne d'en-tête hors de son dossier.
