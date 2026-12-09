---
name: plan
description: Cadre le comment d'une story avant le code — feature depuis son pitch.md, refacto (r) ou évolution technique (t) — et écrit forge/story/<NNN>-<f|r|t>-<slug>/plan.md.
user_invocable: true
disable-model-invocation: true
argument-hint: "[NNN-f-slug | r <intention> | t <intention>]"
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash(ls:*)
  - Bash(git log:*)
  - Bash(git blame:*)
---

# /forge:plan — Plan technique d'une story

Tu cadres avec l'utilisateur le comment d'une story, puis tu écris son `plan.md`. Tu ne codes
pas : c'est `/forge:implem`.

## 1. Story et type

Si `forge/` n'existe pas mais `docs/story/` oui, le projet est sous l'ancienne convention :
arrête-toi et propose `/forge:migrate-forge`.

- `NNN-x-slug`, slug seul ou chemin : la lettre du dossier donne le type. Si `plan.md` existe
  déjà, tu le révises par retouches ciblées, sans renommer de section ni décocher d'étape.
- `r <intention>` ou `t <intention>` : nouvelle story de ce type (si l'intention désigne une
  story existante, c'est elle).
- Sans argument : liste les features qui ont un `pitch.md` sans `plan.md`, et demande.
- Sinon, tranche le type en une question, ta recommandation en tête :

| Ce qui change | Type |
|---|---|
| Un utilisateur ou un admin voit quelque chose de nouveau | `f` : il faut d'abord un pitch → `/forge:feature-pitch` |
| La structure du code, avec un comportement externe strictement identique | `r` |
| Infra, outillage, dépendance, base, déploiement, sécurité, perf, sans fonctionnalité nouvelle | `t` |

Une story qui « en profite pour » changer d'un type à l'autre se scinde : si le diff ne se coupe
pas en deux PR, elle n'est pas pure. Refacto et évolution technique mêlés : le refacto d'abord.

Charge le bloc du type : `${CLAUDE_SKILL_DIR}/references/type-feature.md`,
`${CLAUDE_SKILL_DIR}/references/type-refacto.md` ou `${CLAUDE_SKILL_DIR}/references/type-tech.md`.
Il dit l'entrée requise, ce qu'il faut explorer, la graine de l'arbre et les sections propres.

Lis `forge/stack.md` s'il existe ; projet Sylius → lis
`${CLAUDE_SKILL_DIR}/../../references/stacks/sylius.md`.

## 2. Atelier

Suis `${CLAUDE_SKILL_DIR}/../../references/grilling.md` : récapitulatif d'hypothèses sourcées
(code lu, pitch, choix par défaut), puis 3 ou 4 vraies questions sur les bifurcations, chacune
avec ta recommandation. Ce que le code dit se lit. Une branche s'arrête à ce que l'implémentation
ne devrait pas trancher seule : le nommage et la forme interne du code restent à `/forge:implem`.

Quand les bifurcations sont tranchées, montre en quelques lignes ce que tu vas écrire (décisions,
branches qui restent ouvertes), puis écris sans attendre de « go » : le plan est dans le working
tree, l'utilisateur le corrige ensuite.

## 3. Écriture

- **Dossier** : `f` → celui du pitch. `r` / `t` → nouveau dossier alloué selon
  `${CLAUDE_SKILL_DIR}/../../references/document-format.md` §1 (compteur global, slug déjà pris :
  demander, ne rien écraser).
- **Format** : `${CLAUDE_SKILL_DIR}/references/template.md`. Garde les sections communes et
  celles marquées pour le type, supprime les autres. Les titres s'écrivent au caractère près :
  `implem`, `review`, `sync`, `status` et `estimate` les cherchent par leur nom
  (`document-format.md` §5).
- H1 : `Plan technique — <titre réel>`. Pour `r` et `t`, c'est le titre de la story ; pour `f`,
  c'est le H1 du pitch qui le porte.
- Les étapes de `## Ordre d'exécution` sont vérifiables une à une : `implem` les coche et
  enchaîne sans s'arrêter, donc une étape floue devient une décision prise sans toi.

## 4. Clôture

`Plan prêt : forge/story/NNN-x-slug/plan.md`, puis en deux ou trois lignes les décisions clés et
les questions restées ouvertes.

Passe la décision la plus structurante de `## Approche retenue` et `### Alternatives écartées` au
test de `${CLAUDE_SKILL_DIR}/../../references/adr-prompting.md` : une ligne de proposition s'il
passe, rien sinon.

Termine par, avec le slug réel :

**Suite** — `/forge:implem NNN-x-slug` : exécuter le plan, étape par étape, QA à chaque étape.
Selon le cas — `/forge:grill NNN-x-slug` pour éprouver le plan avant de coder ;
`/forge:estimate NNN-x-slug` si un chiffrage est attendu.
