---
name: review
description: Juge le diff d'une story contre son intention (pitch.md, plan.md) et les standards du projet — conformité, bugs, sécurité, régressions — et rend un verdict fermé ; review.md gardé seulement si un point reste ouvert.
user_invocable: true
disable-model-invocation: true
argument-hint: "[slug ou dossier de story ; rien pour relire le diff seul]"
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash(git diff:*)
  - Bash(git log:*)
  - Bash(git status:*)
  - Bash(git show:*)
  - Bash(git merge-base:*)
  - Bash(git ls-files:*)
  - Bash(gh pr:*)
---

# /forge:review — Le diff contre l'intention

La review juge le diff contre ce qui avait été décidé, puis rend le verdict que lit
`/forge:sync`. Elle corrige ce que l'utilisateur accepte de corriger et ne commite pas.

## 1. Entrées

- Story : `forge/story/NNN-x-slug/`, par slug ou par chemin (préfixes `f`, `r`, `t`). L'intention
  y est écrite :
  - `pitch.md` (feature) : les règles métier numérotées et les critères d'acceptation ;
  - `plan.md` : Périmètre, Hors scope, Ordre d'exécution, Critères de sortie, et sa section
    `## Écarts d'implémentation`, qui liste les écarts déclarés avec leur raison ;
  - refacto : `## Comportement externe à préserver` et `### Tests de caractérisation` ;
  - tech : `## Métriques (baseline → cible)` et `## Retour arrière`.

  Une petite feature peut n'avoir qu'un `pitch.md` : on la juge sur lui seul.
- Diff : stagé, sinon working tree, sinon la branche contre la branche par défaut ; demande si
  plusieurs sont valables. Rien à relire : dis-le et arrête-toi.
- Stack : lis `forge/stack.md` s'il existe ; projet Sylius → lis
  `${CLAUDE_SKILL_DIR}/../../references/stacks/sylius.md`.
- Sans story, il n'y a pas d'intention à confronter : relis le diff sur les standards et la
  checklist, verdict dans la conversation, sans fichier.

## 2. Ce que la review vérifie

Charge `${CLAUDE_SKILL_DIR}/references/axes.md`, et dans cet ordre :

1. La conformité à l'intention (§1 d'`axes.md`). C'est ce qu'aucune relecture générique ne
   voit : « la règle 7 du pitch n'est pas tenue », « le critère 1 n'est pas appliqué à
   l'édition ».
2. Les standards du projet : les `.claude/rules/` de la zone touchée, le CLAUDE.md ou l'AGENTS.md,
   `sylius.md` pour un projet Sylius. Un écart → `[CONV]`.
3. La checklist de correction (§2 d'`axes.md`) : sécurité, robustesse, migrations, performance,
   tests. La review la couvre elle-même, fichier par fichier.

Format des findings, catalogue fermé des tags et verdicts :
`${CLAUDE_SKILL_DIR}/../../references/document-format.md` §7. Un écart avec le pitch ou le plan
qui n'est pas déclaré dans `## Écarts d'implémentation` est un `[PLAN]` ; un écart déclaré se
juge sur sa raison.

## 3. Écrire, puis présenter

Écris `forge/story/NNN-x-slug/review.md` (`${CLAUDE_SKILL_DIR}/references/template.md`) avant de
présenter quoi que ce soit : la passe survit ainsi à une interruption. `## Hors review` reçoit ce
qui ne se vérifie qu'en environnement réel (bascule d'infra, certificat, délivrabilité d'un
email, appareil réel, suite E2E à rejouer), avec la méthode.

Présente les findings par niveau. Pour les bloquants et les importants, propose de corriger
maintenant ; l'option recommandée est « tout corriger », mineurs rapides compris. Laisser un point
ouvert est un choix explicite de l'utilisateur : il reste non coché, et `/forge:sync` le reprendra
en dette. Après les corrections, relance les tests et la QA du projet (commandes du CLAUDE.md ou
de l'AGENTS.md), puis coche ce qui est corrigé.

## 4. Verdict

- Mets à jour `review.md` : cases cochées, `Statut` de la Synthèse.
- **PRÊT À COMMITER** : aucun bloquant ni important ouvert. **PRÊT À COMMITER SOUS RÉSERVE** :
  dis laquelle. **CORRECTIONS REQUISES** : liste ce qui reste.
- Supprime `review.md` s'il ne reste rien d'ouvert (aucune case non cochée, pas de réserve,
  `## Hors review` vide) et qu'il n'est pas suivi par git (`git ls-files --error-unmatch` échoue).
  Les corrections sont dans le diff ; un fichier déjà commité ne se touche pas. Dis-le en une
  ligne.
- Un finding qui révèle une décision structurante jamais justifiée passe le test de
  `${CLAUDE_SKILL_DIR}/../../references/adr-prompting.md` ; le finding reste un finding, la
  proposition s'ajoute après le verdict.

## 5. Clôture

Prêt, ou prêt sous réserve :

> **Suite** — `/forge:sync NNN-x-slug` : réaligner le pitch, cocher les critères et reprendre ce
> qui reste ouvert.

Corrections requises :

> **Suite** — `/forge:implem NNN-x-slug`, puis une nouvelle `/forge:review NNN-x-slug` : corriger
> les points listés ci-dessus.

Sans story : **Suite** — `/forge:release` (ou `/forge:commit` pour livrer sans version).

Selon le cas — `/code-review` natif en complément sur un gros diff : d'autres relecteurs, un
autre angle.
