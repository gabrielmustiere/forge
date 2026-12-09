# Format du CHANGELOG

`CHANGELOG.md` à la racine, basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/),
avec deux adaptations : chaque version porte un titre, et ses changements se rangent en deux
chapitres, `✨ Fonctionnel` et `🔧 Technique`, au lieu de `Added/Changed/Fixed`. Le fichier est
montré à l'utilisateur final : pas de hash de commit, pas de jargon inutile.

```markdown
## [Unreleased]

## [1.5.0] - 2026-04-27 — Filtres produits & export commandes

### ✨ Fonctionnel
- **Export CSV des commandes** — récupérer les commandes en un fichier.

### 🔧 Technique
- **Invalidation du cache du panier** resserrée — elle était trop agressive.

[Unreleased]: https://github.com/owner/repo/compare/v1.5.0...HEAD
[1.5.0]: https://github.com/owner/repo/compare/v1.4.2...v1.5.0
```

- En-tête : `## [X.Y.Z] - YYYY-MM-DD — Titre`. `[X.Y.Z]` reste entre crochets, c'est l'ancre des
  liens de comparaison. Le titre nomme le fil rouge produit en 2 à 5 mots (« Clone local &
  interview de cadrage »), jamais « Divers correctifs ».
- Nouvelle version insérée sous `## [Unreleased]`, qu'elle vide ; liens de comparaison mis à jour.
  Des entrées déjà rédigées sous `[Unreleased]` font partie de la version : on les reprend et on
  les complète par l'analyse des commits, on ne les écrase pas.
  Fichier absent : le créer avec un en-tête `# Changelog` et une phrase sur ce format.
- Un chapitre vide s'omet ; Fonctionnel avant Technique.
- Une ligne par changement : `**Titre court** — explication`, orientée usage dans Fonctionnel.
  Plusieurs commits d'une même feature font une ligne.

| Commit | Chapitre |
|---|---|
| `feat` visible, `fix` d'un bug subi, capacité retirée | ✨ Fonctionnel |
| `feat` d'outillage, `perf`, `refactor`, `fix` invisible à l'usage | 🔧 Technique |
| `BREAKING CHANGE` ou `type!` | le chapitre adéquat, ligne préfixée `BREAKING —` |
| `docs`, `chore`, `style`, `test`, `ci` | omis, sauf si l'utilisateur le voit |

Le type ne donne que le défaut : ce qui tranche, c'est « l'utilisateur le remarque-t-il en se
servant du produit ? ».
