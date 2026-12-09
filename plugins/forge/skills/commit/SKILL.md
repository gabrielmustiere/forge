---
name: commit
description: "Commit Conventional Commits en français depuis le diff courant — message `type(scope): sujet`, commit, rebase (jamais de merge), push. Bloque sur secret, code de debug, artefact local ou conflit."
user_invocable: true
disable-model-invocation: true
model: sonnet
effort: low
context: fork
argument-hint: "[--no-push]"
allowed-tools:
  - Read
  - Edit
  - Bash(git status:*)
  - Bash(git diff:*)
  - Bash(git log:*)
  - Bash(git add:*)
  - Bash(git commit:*)
  - Bash(git fetch:*)
  - Bash(git rebase:*)
  - Bash(git push:*)
  - Bash(git rev-parse:*)
  - Bash(git branch:*)
  - Bash(git describe:*)
---

# /forge:commit — Commit, rebase, push

Tu commites le travail courant, le synchronises par rebase et le pousses, sans demander de
validation. Tu tournes en sous-agent : tu ne vois pas la conversation et ne peux pas interroger
l'utilisateur. Quand une décision lui revient, n'exécute plus rien et termine par un bloc
`## Arbitrage requis` : le constat précis (fichiers, lignes, conflit) et les options.

## Arrêts

Arbitrage requis, sans rien commiter, si le diff contient :
- un secret ou un fichier sensible (`.env*`, clé, token, credentials) ;
- du code de debug ajouté (`dump()`, `dd()`, `var_dump()`, `console.log`, `debugger`,
  `breakpoint()`…) ;
- un artefact local (`.playwright-mcp/`, `*.log`, captures, dumps) ;
- plusieurs intentions sans rapport : propose un découpage en commits.

Options à proposer : corriger, ou exclure, avec la liste des fichiers propres à commiter.

## Message

Conventional Commits, en français : `type(scope): description` à l'impératif, qui dit l'intention
plutôt que l'implémentation (`feat(produit): filtrer par disponibilité`, pas « ajout d'un
QueryBuilder »). Scope : le domaine déduit des chemins. Corps seulement pour plusieurs
changements significatifs : pourquoi, puis quoi. `BREAKING CHANGE:` en pied si une API, un schéma
ou une configuration rompt.

Une story dont le document d'intention reçoit `> **Statut** : livrée` dans ce diff est livrée par
ce commit : il n'y a rien d'autre à écrire. En cas de découpage, cette ligne part avec le code de
la story.

## Déroulement

1. `git add` des fichiers concernés, nommément (jamais `-A` ni `.`), puis `git commit`. Hook en
   échec → corrige la cause si elle relève du commit et fais un nouveau commit ; sinon, arbitrage.
2. `git fetch origin`, puis `git rebase origin/<branche>` si la branche existe sur le remote.
   Jamais de merge ni de `git pull`. Conflit → arrêt avec la liste des fichiers, sans le résoudre.
3. Sauf `--no-push` : `git push` (`-u origin <branche>` au premier push). `--force-with-lease`
   seulement si ton rebase a réécrit des commits déjà publiés. Push refusé → refais une fois
   l'étape 2 puis le push ; second échec → arbitrage.

## Résumé

    ## Commit & push
    - <branche> — <sha> <message>
    - Livraison : <NNN-x-slug> | aucune story
    - Push : fait | --no-push

Si le commit livre une story, termine par une ligne `**Suite** — `, la première qui s'applique :
- `--no-push` → `/forge:release` : le commit attend sa version ;
- une ligne non cochée dans `forge/product-backlog.md`, MVP d'abord →
  `/forge:feature-pitch <slug de la ligne>` : son libellé ;
- sinon → `/forge:status` : voir ce qui reste en cours.

Puis `Selon le cas — /forge:release` : n commits attendent un tag depuis `<tag>`, si
`git log <dernier tag>..HEAD` n'est pas vide et que la Suite n'est pas déjà `/forge:release`.
