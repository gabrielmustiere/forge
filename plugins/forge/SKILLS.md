# Inventaire — plugin `forge`

Pipeline de développement stack-agnostique : 20 skills, et 8 anciens noms redirigés jusqu'en v10.

L'atelier d'un projet vit sous `forge/` : `vision.md`, `product-backlog.md`, `stack.md`,
`story/NNN-<f|r|t>-<slug>/`, `adr/`. Le format des documents de story est fixé par
[`references/document-format.md`](references/document-format.md), qui écrit quoi par
[`references/skill-boundaries.md`](references/skill-boundaries.md). Les ateliers challengent selon
[`references/grilling.md`](references/grilling.md).

## Phase 0 — poser le décor

| Skill | Rôle |
| --- | --- |
| [`vision`](skills/vision/SKILL.md) | Cadre la vision du projet (problème, audience, valeur, North Star, principes, anti-objectifs) → `forge/vision.md` |
| [`product-backlog`](skills/product-backlog/SKILL.md) | Traduit la vision en domaines, capacités, parcours et backlog priorisé MVP/V2/V3 → `forge/product-backlog.md`. Cases dérivées des stories livrées, section `Dette` |
| [`stack`](skills/stack/SKILL.md) | Consigne ce que le dépôt ne dit pas : hébergement, environnements, secrets, CI, contraintes → `forge/stack.md` |
| [`agents-md`](skills/agents-md/SKILL.md) | Écrit l'`AGENTS.md` (source de vérité, lisible par tous les agents) et le pont `CLAUDE.md` ; amorce un projet neuf |
| [`rules`](skills/rules/SKILL.md) | Écrit les règles `.claude/rules/` scopées par `paths`, dont celles tirées des leçons de `sync` |

## Phase 1 — cadrer

| Skill | Rôle |
| --- | --- |
| [`pitch`](skills/pitch/SKILL.md) | Cadre une feature (règles métier, critères d'acceptation, hors scope) → `pitch.md`. Mode découverte quand le besoin est flou |
| [`plan`](skills/plan/SKILL.md) | Plan technique d'une feature (`f`), d'un refacto (`r`) ou d'une évolution technique (`t`) → `plan.md` |
| [`grill`](skills/grill/SKILL.md) | Éprouve une idée ou un document en arbre de décision, sans rien écrire |

## Phase 2 — implémenter

| Skill | Rôle |
| --- | --- |
| [`implem`](skills/implem/SKILL.md) | Exécute le plan d'une traite (QA après chaque étape) ; verrou de caractérisation en `r`, baseline en `t` ; trace les écarts dans le plan |

## Phase 3 — clôturer

| Skill | Rôle |
| --- | --- |
| [`review`](skills/review/SKILL.md) | Juge le diff contre le pitch et le plan, rend un verdict ; `review.md` gardé seulement si un point reste ouvert |
| [`sync`](skills/sync/SKILL.md) | Réaligne le pitch, coche les critères, marque la story livrée, met à jour backlog/vision/stack/glossaire, déplace la dette, propose les leçons en règles |
| [`commit`](skills/commit/SKILL.md) | Conventional Commit en français, rebase (jamais de merge), push |
| [`release`](skills/release/SKILL.md) | Commit, version, CHANGELOG, tag et release GitHub en une validation ; amende le dernier commit s'il est encore local, sinon crée un commit dédié |

## Transverses

| Skill | Rôle |
| --- | --- |
| [`adr`](skills/adr/SKILL.md) | Architecture Decision Record → `forge/adr/NNNN-slug.md` |
| [`estimate`](skills/estimate/SKILL.md) | Temps « tout compris » d'une story, en heures, avec et sans IA → `estimate.md` |
| [`status`](skills/status/SKILL.md) | Point de situation en lecture seule et la commande pour reprendre |
| [`user-doc`](skills/user-doc/SKILL.md) | Documentation utilisateur Diataxis d'une feature livrée, au standard `documentation/` |
| [`glossary`](skills/glossary/SKILL.md) | Glossaire fonctionnel : seulement ce qu'on voit à l'écran |
| [`help`](skills/help/SKILL.md) | Quelle commande taper maintenant |
| [`migrate-forge`](skills/migrate-forge/SKILL.md) | Une fois par projet : déplace l'atelier de `docs/` vers `forge/` |

## Anciens noms (redirigés jusqu'en v10)

`feature-plan`, `refactor-plan`, `tech-plan` → `plan` · `feature-implem`, `refactor-implem`,
`tech-implem` → `implem` · `feature-pitch` → `pitch` · `feature-interview` → mode découverte de
`pitch`.
