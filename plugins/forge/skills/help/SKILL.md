---
name: help
description: Quelle commande forge taper maintenant ? Table « ta situation → la commande », choix du type de story (feature, refacto, tech) et renvoi vers la documentation en ligne.
user_invocable: true
disable-model-invocation: true
model: haiku
effort: low
---

# /forge:help — Quelle commande maintenant ?

Affiche ce qui suit tel quel, sans les commentaires HTML. Si l'utilisateur a décrit sa situation (`$ARGUMENTS`), termine par
la ligne de la table qui lui correspond.

| Ta situation | Tape |
|---|---|
| Tu reprends un projet et ne sais plus où tu en es | `/forge:status` : il lit les stories et le dépôt, et nomme une commande |
| Tu viens de finir une étape | la ligne **Suite** de l'étape donne la commande exacte |
| Projet neuf, pas de `forge/` | `/forge:vision`, puis `/forge:product-backlog` |
| Code existant, premier passage de forge | `/forge:stack`, puis `/forge:agents-md` |
| Un besoin, clair ou flou | `/forge:pitch <besoin>` (mode découverte si c'est flou) |
| Une restructuration ou une évolution technique | `/forge:plan <intention>` |
| Un pitch ou un plan prêt | `/forge:implem NNN-x-slug` (une petite story n'a besoin que du pitch) |
| Un plan à éprouver avant de coder | `/forge:grill NNN-x-slug` |
| Du code à relire | `/forge:review NNN-x-slug` |
| Une story à clore et livrer | `/forge:sync NNN-x-slug`, puis `/forge:release` |
| Un petit correctif | coder, puis `/forge:review` et `/forge:commit` |
| Une décision à graver | `/forge:adr <sujet>` |
| Un chiffrage en heures | `/forge:estimate NNN-x-slug` |
| La documentation utilisateur, le glossaire | `/forge:user-doc NNN-f-slug`, `/forge:glossary` |
| Une convention propre à une zone du code | `/forge:rules` |

Une feature de bout en bout : `/forge:pitch` → `/forge:plan` → `/forge:implem` →
`/forge:review` → `/forge:sync` → `/forge:release`.

Toujours le préfixe `/forge:` : sans lui, `/help`, `/status` et `/review` lancent les commandes natives de Claude Code. <!-- contre-exemple -->

**Choisir le type de la story**

- **Feature** (`f`) : un utilisateur peut décrire ce qu'il voit de nouveau.
- **Refacto** (`r`) : le comportement externe reste strictement identique, seul le code change de forme.
- **Tech** (`t`) : un observateur externe (test, supervision, autre service) voit une différence, en mieux, sans valeur nouvelle pour l'utilisateur.

Un diff qui ne se scinde pas en commits distincts mélange deux types : sépare-les.

Les anciennes commandes `feature-plan`, `refactor-plan`, `tech-plan` mènent à `/forge:plan`,
`feature-implem`, `refactor-implem`, `tech-implem` à `/forge:implem`, et `feature-pitch` comme
`feature-interview` à `/forge:pitch`, jusqu'en v10.

Le reste (phases, documents produits, autorisations à poser dans `.claude/settings.json`) :
https://forge.mustiere.fr/docs/
