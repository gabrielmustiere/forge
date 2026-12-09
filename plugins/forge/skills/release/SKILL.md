---
name: release
description: Publie une version en une passe — commite d'abord le travail en cours, bump SemVer, `CHANGELOG.md` titré (Fonctionnel/Technique) amendé dans le commit local, tag annoté, push atomique, release GitHub. Une seule confirmation.
user_invocable: true
disable-model-invocation: true
model: sonnet
effort: medium
argument-hint: "[major|minor|patch] [--no-push] [--draft] [--pre <suffix>] [--commit]"
allowed-tools:
  - Read
  - Write
  - Edit
  - Skill
  - Bash(git status:*)
  - Bash(git log:*)
  - Bash(git diff:*)
  - Bash(git tag:*)
  - Bash(git push:*)
  - Bash(git add:*)
  - Bash(git commit:*)
  - Bash(git describe:*)
  - Bash(git rev-parse:*)
  - Bash(git fetch:*)
  - Bash(git rebase:*)
  - Bash(git branch:*)
  - Bash(git rev-list:*)
  - Bash(gh release:*)
  - Bash(gh repo:*)
---

# /forge:release — Version, tag et release GitHub

Une release ne crée pas de commit de plus : le CHANGELOG et la version entrent dans le dernier
commit, encore local, et le tag pointe sur lui. Une seule confirmation couvre tout ce qui suit ;
après le « oui », plus aucune question, seule une anomalie arrête (hook, conflit, push refusé
deux fois).

## 1. Préparer

- Working tree avec des changements : lance d'abord `/forge:commit --no-push` (outil Skill).
  S'il est indisponible, demande à l'utilisateur de le taper, puis de relancer `/forge:release`.
  S'il rend un arbitrage, arrête-toi et relaie-le.
- `git fetch origin --tags`. En retard sur `origin/<branche>` → `git rebase origin/<branche>`,
  jamais de merge ; conflit → arrêt, sans le résoudre.
- Mode : `git branch -r --contains HEAD` vide → amend du commit local ; sinon, ou avec
  `--commit`, commit dédié `chore(release): vX.Y.Z`.
- `gh` absent : le tag se fait, la release GitHub sera à créer à la main.

## 2. Analyser

`git log <dernier tag>..HEAD --no-merges` (aucun tag : on part de `v0.1.0`).

- Bump : breaking (`type!` ou `BREAKING CHANGE:`) → MAJOR, MINOR avant 1.0 ; `feat` → MINOR ;
  sinon PATCH. Un bump forcé en argument se respecte, avec une alerte si l'analyse dit plus haut.
  `--pre rc.1` → `vX.Y.Z-rc.1`.
- Classement Fonctionnel / Technique et titre de 2 à 5 mots selon
  `${CLAUDE_SKILL_DIR}/references/keep-a-changelog.md`.
- Fichiers de version : ceux que le `CLAUDE.md` ou l'`AGENTS.md` du projet liste, plus le
  manifeste évident (`package.json`, `composer.json`, `pyproject.toml`, `plugin.json`…). Un cas
  ambigu se tranche dans la proposition, jamais par une question à part.

## 3. Proposer

Un seul message :

```
## Release proposée

v1.4.2 → v1.5.0 (MINOR : 1 feat, 3 fix, 0 breaking)
Titre : « Filtres produits & export commandes »

### ✨ Fonctionnel
- **Filtre par disponibilité** — trier la liste produits sur le stock réel.

### 🔧 Technique
- **Invalidation du cache du panier** resserrée — elle était trop agressive.

Fichiers : CHANGELOG.md, package.json
Commit : amend de `a1b2c3d feat(catalogue): filtrer par disponibilité` (local)
         | commit dédié `chore(release): v1.5.0` (HEAD déjà poussé)
Tag annoté v1.5.0, push atomique sur origin/main, release GitHub « v1.5.0 — Filtres produits & export commandes »

Je publie ?
```

Adapte la dernière ligne d'actions : `--no-push` → ni push ni release GitHub ; `--draft` →
release en brouillon. Si l'utilisateur corrige (titre, bump, contenu), applique et repropose.

## 4. Écrire et taguer

1. CHANGELOG selon `keep-a-changelog.md`, fichiers de version.
2. `git add CHANGELOG.md <fichiers de version>`, puis `git commit --amend --no-edit` ou
   `git commit -m "chore(release): vX.Y.Z"`. Hook en échec → corrige la cause ou arrête-toi.
3. Tag annoté, première ligne = titre validé :

   ```bash
   git tag -a vX.Y.Z -m "vX.Y.Z — <Titre>

   <résumé en 1 à 3 lignes>

   <lignes du CHANGELOG>"
   ```

   Un tag déjà publié ne se recrée jamais : une correction passe par un nouveau patch.

## 5. Publier

Sauf `--no-push` :

```bash
git push --atomic origin <branche> vX.Y.Z
```

Le commit et le tag arrivent ensemble ou pas du tout. Push refusé : `git fetch origin`,
`git rebase origin/<branche>`, `git tag -d vX.Y.Z` (jamais publié), recrée le tag sur le nouveau
HEAD, relance une seule fois ; nouvel échec → arrêt. Jamais `git push --tags`.

Puis la release GitHub, dont le titre reprend `vX.Y.Z — Titre` et dont les notes sont la
section `[X.Y.Z]` du CHANGELOG, sans sa ligne d'en-tête :

```bash
gh release create vX.Y.Z \
  --title "vX.Y.Z — <Titre de la release>" \
  --notes-file <(awk 'found && /^## \[/{exit} /^## \[X\.Y\.Z\]/{found=1; next} found' CHANGELOG.md)
```

> Ne **pas** utiliser une plage `awk '/début/,/fin/'` ici : l'en-tête de version matche à la fois le motif de début (`## [X.Y.Z]`) et le motif de fin (`## [`), donc la plage se referme sur cette seule ligne et l'extraction est vide. Le flag `found` ci-dessus lève l'ambiguïté. Penser à **échapper les points** de la version dans le motif (`X\.Y\.Z`).

`--draft` → `--draft` ; version avec `-` → `--prerelease`. Sans `gh` : donne
`https://github.com/<owner>/<repo>/releases/new?tag=vX.Y.Z` et les notes à coller.

## 6. Résumé

```
## Release publiée
- vX.Y.Z — <Titre> (MINOR)
- Commit tagué : <sha> <message> (amendé | chore(release))
- Tag poussé avec le commit | --no-push : `git push --atomic origin <branche> vX.Y.Z`
- Release GitHub : <url>
```

**Suite** — `/forge:feature-pitch <slug de la prochaine ligne non cochée du backlog>` : son
libellé.
Selon le cas — `/forge:status` : s'il n'y a pas de backlog ou plus de ligne à prendre.
