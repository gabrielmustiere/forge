---
name: status
description: Point de situation d'un projet forge et la prochaine commande à taper — stories de `forge/story/`, étape atteinte par chacune, état du dépôt. Lecture seule. À lancer après une pause, ou quand on ne sait plus quoi faire ensuite.
user_invocable: true
disable-model-invocation: true
model: sonnet
effort: low
argument-hint: "[slug-story] [--all]"
allowed-tools:
  - Read
  - Glob
  - Grep
  - Bash(git status:*)
  - Bash(git log:*)
  - Bash(git branch:*)
  - Bash(git diff:*)
  - Bash(git describe:*)
  - Bash(git stash list:*)
  - Bash(git tag --contains:*)
  - Bash(ls:*)
---

# /forge:status — Point de situation

Tu constates et tu orientes, en un écran. Tu n'écris rien, n'exécutes rien du projet et ne lances
aucun skill. Chaque ligne s'adosse à un fichier lu ou à une commande git ; ce qui manque s'écrit
« non renseigné ».

Si `forge/` n'existe pas mais `docs/story/` oui, le projet est sous l'ancienne convention :
arrête-toi et propose `/forge:migrate-forge`. Ni l'un ni l'autre : pas encore de story, oriente
vers `/forge:vision` (projet neuf) ou `/forge:pitch`.

## 1. Dépôt

Branche courante, `git status --short`, commits depuis le dernier tag
(`git describe --tags --abbrev=0`), `git stash list` et commits non poussés
(`git log @{u}..HEAD`). Un stash ou des commits non poussés remontent en tête du point : c'est ce
qui se perd. Sans remote, constate-le sans en faire une anomalie.

## 2. Stories

Chaque dossier `forge/story/NNN-[frt]-slug/` : titre = H1 du pitch (f) ou du plan (r, t) ;
dernière activité = `git log -1 --format=%as -- <dossier>`, ou aujourd'hui si le working tree le
touche. Étape, le dernier signal vérifié l'emporte :

| Signal | Étape | Reprendre par |
|---|---|---|
| `pitch.md` seul | cadrée | `/forge:plan NNN-f-slug` (`/forge:implem` si petite) |
| `plan.md`, aucune case cochée dans `## Ordre d'exécution`, pas de code touché | planifiée | `/forge:implem NNN-x-slug` |
| cases en partie cochées | en implémentation | `/forge:implem NNN-x-slug` |
| toutes les cases cochées, ou code touché (story sans plan) | implémentée | `/forge:review NNN-x-slug` ; `/forge:sync` si la review est passée (sans réserve, elle ne laisse pas de `review.md`) ; `/forge:implem` si une story sans plan est inachevée |
| `review.md` | en review | verdict `CORRECTIONS REQUISES` → `/forge:implem` ; sinon `/forge:sync` |
| `> **Statut** : livrée` dans le working tree, pas encore commité | clôturée, à commiter | `/forge:release` |
| `Statut : livrée` commité, ou livrée avant la v9 (`document-format.md` §6) | livrée | — |

Le code touché se lit au working tree, confronté au `## Périmètre` du plan (ou au sujet du pitch).
Une story livrée porte sa version : commit de livraison puis tag qui le contient, selon
`${CLAUDE_SKILL_DIR}/../../references/document-format.md` §6 ; aucun tag → « non taguée ».

Fraîcheur : 7 jours ou moins → active ; 8 à 30 → en pause (relire le plan) ; au-delà → dormante (le
plan a pu périmer). Par défaut, seules les stories non livrées s'affichent, plus les trois
dernières livrées ; au-delà d'une dizaine, annonce combien sont masquées.

## 3. Décor

- `forge/vision.md`, `forge/product-backlog.md`, `forge/stack.md` : présent ou absent, sans
  insister. Du backlog, les compteurs `n/N livrées` tels qu'écrits et le nombre de cases ouvertes
  de `## Dette` ; tu ne recalcules rien. Une story livrée dont la ligne n'est pas cochée se dit, et
  renvoie à `/forge:product-backlog`.
- `AGENTS.md` et `CLAUDE.md` à la racine (`ls -l`, un lien symbolique compte) : `agents ✓` si le
  `CLAUDE.md` importe `@AGENTS.md`. Les deux sans import → `agents ⚠ (AGENTS.md ignoré par Claude
  Code)`, à dire même si rien d'autre ne l'est. Pont absent, `CLAUDE.md` seul ou rien → `agents ⚠`
  ou `✗`, et `/forge:agents-md`.

## 4. Le point

```markdown
## Point de situation — <projet>

**Dépôt** — branche `<branche>`, <propre | N fichiers modifiés>, <N> commits depuis `<tag>`.
**Décor** — vision ✓ · backlog ✓ (MVP 3/8 · V2 0/5 · dette 2) · stack ✗ · agents ✓
⚠️ <stash ou commits non poussés — ligne absente s'il n'y a rien>

| Story | Titre | Étape | Activité | Reprendre par |
|---|---|---|---|---|

**Suite** — `/forge:<skill> <slug réel>` : <raison en une ligne>.
```

Une seule reprise conseillée, prise dans la colonne « Reprendre par » :
- working tree sale rattaché à une story → celle-là ; non rattachable → le dire, et proposer de
  l'attacher à une story ou `/forge:review` puis `/forge:commit` s'il est petit ;
- plusieurs stories en cours → finir la plus avancée, pas la plus récente ;
- story dormante avec un plan → prévenir qu'il faut le relire avant `/forge:implem` ;
- rien en cours → `/forge:pitch <première ligne non cochée du backlog>`, ou
  `/forge:release` si des commits attendent un tag.

Deux signaux qui se contredisent (la branche nomme 045, le working tree touche 047) se disent.

`/forge:status <slug>` : zoom sur une story — documents présents, dates
(`git log --follow --format=%as`), étapes cochées, écarts d'implémentation, points ouverts de la
review, reprise. `--all` : inclut toutes les stories livrées.
