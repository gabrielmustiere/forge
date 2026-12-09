---
name: grill
description: Passe au gril une idée, une décision ou un document (pitch, plan) jusqu'à une compréhension partagée — le code lu avant d'interroger, une recommandation par question. N'écrit aucun fichier.
user_invocable: true
disable-model-invocation: true
argument-hint: "[sujet libre | slug ou chemin d'un pitch.md / plan.md]"
allowed-tools:
  - Read
  - Glob
  - Grep
  - Bash(git log:*)
  - Bash(git diff:*)
  - Bash(ls:*)
---

# /forge:grill — Passer une idée au gril

Un sparring en lecture seule : aucun fichier écrit, aucun document corrigé. Le livrable est une
synthèse dans la conversation, que le skill propriétaire du document intégrera.

## La cible

- Un document de story (slug ou chemin) : `plan.md` s'il existe, sinon `pitch.md`, avec le pitch
  amont d'un plan. La graine : ses Questions ouvertes, ses décisions sans justification, et
  surtout ce qu'il laisse implicite (un cas limite absent des règles, un critère que personne ne
  saura vérifier, une branche du périmètre que la stratégie de test ignore).
- Un sujet dans un dépôt : juste assez de code, de `forge/vision.md`, `forge/stack.md` et
  `forge/adr/` pour recommander et fermer ce que le dépôt tranche.
- Un sujet sans code : les seules réponses de l'utilisateur. Sans argument, demande le sujet.

## Le gril

Commence par reformuler en 3 ou 4 lignes ce qu'on éprouve, puis les 3 à 6 décisions racines,
sans leurs sous-branches : l'utilisateur corrige le périmètre ici, pas au dixième round.

Ensuite, la méthode `${CLAUDE_SKILL_DIR}/../../references/grilling.md`, sauf son §5 (rien ne
s'écrit) et sa cible de 3 ou 4 questions : ici, c'est l'utilisateur qui décide de la fin.

Sur un document, distingue ce qui le complète (une branche qu'il n'avait pas parcourue) de ce qui
le contredit (une réponse qui invalide une décision écrite). Une contradiction se dit au round où
elle apparaît.

## La synthèse

Un seul bloc, `## Gril — <sujet>`, avec les rubriques non vides parmi : **Tranché** (décision,
choix, raison), **Lu dans le code** (ce que le code établit, `chemin:ligne`), **Contredit le
document** (section, ce qu'il dit, ce que le gril a tranché), **Resté ouvert** (au format de
`grilling.md` §3), **Écarté**.

Termine par une ligne `**Suite** — <commande> : <raison>.` vers le skill qui intégrera la
synthèse, un seul : un pitch → `/forge:feature-pitch NNN-f-slug` ; un plan →
`/forge:plan NNN-x-slug` (une contradiction métier remonte d'abord au pitch) ; une idée de feature
→ `/forge:feature-pitch` ; une décision qui passe le test de
`${CLAUDE_SKILL_DIR}/../../references/adr-prompting.md` → `/forge:adr` ; un sujet hors code →
personne. Sinon, l'étape du pipeline où l'on en était (`/forge:status` si elle est inconnue).

Le moment le plus rentable : entre le plan et l'implémentation, dans une session neuve, quand
trancher coûte encore une phrase et pas un écart.
