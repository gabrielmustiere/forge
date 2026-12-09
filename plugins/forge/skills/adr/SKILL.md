---
name: adr
description: "Rédige un Architecture Decision Record (MADR léger) → `forge/adr/NNNN-slug.md` : contexte, drivers, options écartées, conséquences. Déclenche sur « documenter cette décision », « pourquoi ce choix », « écrire un ADR », « graver cet arbitrage »."
user_invocable: true
disable-model-invocation: false
effort: medium
argument-hint: "[sujet, chemin d'un document, slug de story ou ADR existant]"
allowed-tools:
    - Read
    - Grep
    - Glob
    - Write
    - Edit
    - Bash(ls:*)
    - Bash(git log:*)
    - Bash(git diff:*)
    - Bash(git show:*)
---

# /forge:adr — Graver une décision d'architecture

Un ADR dit à un lecteur qui arrive dans six mois pourquoi on a dû trancher, ce qu'on a
sérieusement envisagé, ce qu'on a retenu au regard de quels critères, et ce qu'on accepte en
échange. Sans drivers explicites ni option écartée, il n'a pas de valeur : c'est une consigne.

Une décision = un ADR. Plusieurs choix indépendants font plusieurs fichiers.

Le skill ne code pas et ne cadre pas un besoin. Une décision qui suppose un cadrage fonctionnel
manquant renvoie vers `/forge:feature-pitch` ; une décision produit (audience, priorité,
périmètre) relève de `/forge:vision` ou `/forge:product-backlog`.

## Entrée

| Argument | Ce que tu fais |
|---|---|
| Chemin d'un document de story, ou slug (`forge/story/NNN-x-slug/`) | Lis le dossier. S'il contient plusieurs décisions, nomme-les et demande laquelle graver. |
| Sujet libre (« passer à Redis pour les sessions ») | Reformule en une phrase neutre (« trancher entre X et Y pour Z »). Cherche dans `forge/story/` la story qui le motive, pour le lien. |
| Un ADR existant (`forge/adr/NNNN-slug.md`) | Édition : passer de `proposed` à `accepted`, compléter, ou le remplacer. |
| Rien | Demande : un document de story, ou un sujet ? |

## Méthode

Applique `${CLAUDE_SKILL_DIR}/../../references/grilling.md` : lis d'abord ce qui peut trancher,
présente tes hypothèses avec leur source, pose seulement les vraies bifurcations (3 ou 4 au
plus), puis écris sans attendre de « go ».

À lire avant toute question :

- le code concerné (entités, services, points d'extension), à citer par chemin ;
- `git log` sur ces fichiers : un aller-retour passé sur ce choix est un argument ;
- `forge/adr/` (son `README.md` et les fichiers) : si un ADR traite déjà du sujet, celui-ci le
  remplace, dis-le dans le récapitulatif ;
- les contraintes externes (infrastructure, dépendances, CI) ; `forge/stack.md` s'il existe.

L'ordre de dépendance des questions : contexte, puis drivers, puis options, puis décision.

- **Contexte** : le signal qui a déclenché la décision (incident, performance, dette, contrainte
  légale, besoin produit) et ce qui est hors du périmètre de la décision.
- **Drivers** : 2 à 5 critères de choix, ordonnés par importance. Au-delà de 5, rien n'est
  priorisé. Un driver que l'utilisateur ne peut pas nommer signale une décision qui n'est pas mûre.
- **Options** : au moins 2, dont le statu quo quand il est envisageable. Chacune est confrontée à
  chaque driver (oui, non, partiel, et pourquoi), pas à une liste générique d'avantages.
- **Décision** : l'option retenue, justifiée par les drivers qu'elle satisfait.
- **Conséquences** : ce qu'elle permet, ce qu'elle coûte, et les suites obligatoires, cochables.
  Une suite qu'aucune story ne porte se signale.

Statut : `accepted` par défaut ; `proposed` si une branche reste ouverte sur les drivers ou les
options, et cette branche est citée dans le `## Contexte`. Mieux vaut un `proposed` honnête qu'une
décision faible figée.

## Écrire

1. **Numéro** : 1 + le plus grand `NNNN` de `forge/adr/`, sur 4 chiffres (`0001` si le dossier
   n'existe pas). Fichier `forge/adr/NNNN-<slug>.md`, slug court et factuel
   (`0007-cache-sessions-redis`, pas `0007-on-choisit-redis`).
2. **Contenu** : le gabarit et ses règles de rédaction, `${CLAUDE_SKILL_DIR}/references/template.md`.
   Date du jour en absolu (`AAAA-MM-JJ`).
3. **Index** `forge/adr/README.md` : crée-le s'il manque, sinon insère la ligne à son rang
   (tri par numéro croissant). Il est lu par `sync` et par les `AGENTS.md`.

   ```markdown
   # ADR

   | # | Titre | Statut | Date | Story liée |
   |---|---|---|---|---|
   | 0007 | Cache des sessions en Redis | accepted | 2026-05-20 | `042-f-checkout-express` |
   ```

   « Story liée » reste vide pour un ADR sans story.
4. **Backlink** : si la décision vient d'un document de story (`pitch.md`, `plan.md`,
   `review.md`, `report.md`), ajoute à la fin de son bloc d'en-tête la ligne
   `> **ADR** : forge/adr/NNNN-slug.md` (format de
   `${CLAUDE_SKILL_DIR}/../../references/document-format.md` §2). Une ligne par ADR ; ne touche
   pas au reste du document.
5. **Remplacement** : l'ancien ADR passe en `superseded by ADR-NNNN`, avec le nouveau dans ses
   `Links` ; le nouveau cite l'ancien dans les siens. L'ancien n'est jamais supprimé. Mets aussi
   à jour son statut dans l'index.

## Clôture

Trois lignes : le fichier écrit, son statut, les fichiers retouchés (index, backlink, ADR
remplacé). Selon le statut :

- `proposed` : « À trancher : relance `/forge:adr forge/adr/NNNN-slug.md` quand la branche
  ouverte est fermée. »
- remplacement : « Vérifie qu'aucun code ni aucune règle ne cite encore l'ADR-XXXX comme en
  vigueur. »

L'ADR est presque toujours une parenthèse : la suite est l'étape que la story attendait.

**Suite** — l'étape où en était la story, avec son slug réel : ADR né d'un `pitch.md` →
`/forge:plan NNN-f-slug` ; d'un `plan.md` → `/forge:implem NNN-x-slug` ; d'une `review.md` →
`/forge:sync NNN-x-slug` ; d'un `report.md` → `/forge:release`.
Selon le cas — sujet libre `accepted` qui reste à mettre en œuvre : `/forge:plan <intention>` (r
ou t) ou `/forge:feature-pitch <besoin>` ; sinon `/forge:status`.
