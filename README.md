![Forge](.github/banner.png)

**Forge** est une marketplace de plugins Claude Code. Elle publie un plugin : `forge`, un pipeline de développement stack-agnostique qui pilote tout le cycle — de la vision projet jusqu'à la release — en étapes courtes. Vous lancez chaque commande, vous relisez chaque document dans le working tree, et rien n'entre dans git sans votre accord.

**📖 Documentation complète : [forge.mustiere.fr](https://forge.mustiere.fr)** — pipeline, types de story, référence des skills, configuration et dépannage.

## Installation

Dans une session Claude Code, sur n'importe quel projet :

```
/plugin marketplace add gabrielmustiere/forge
/plugin install forge@forge
/reload-plugins
```

Les skills sont namespacées par le nom du plugin : `/forge:help`, `/forge:pitch`, etc.

Mettre à jour : `/plugin marketplace update forge` puis `/reload-plugins`.

## Démarrer

Toujours avec le préfixe `forge:` — sans lui, `/help`, `/status` et `/review` lancent les commandes natives de Claude Code.

| Situation | Commande |
| --- | --- |
| Projet neuf | `/forge:vision`, puis `/forge:product-backlog` |
| Code existant, premier passage | `/forge:stack`, puis `/forge:agents-md` |
| Une feature à livrer | `/forge:pitch` → `/forge:plan` → `/forge:implem` → `/forge:review` → `/forge:sync` → `/forge:release` |
| Un refacto ou une évolution technique | `/forge:plan` → `/forge:implem` → `/forge:review` → `/forge:sync` → `/forge:release` |
| Une petite story (pas de plan) | `/forge:pitch` → `/forge:implem` → `/forge:review` → `/forge:sync` → `/forge:release` |
| Reprise après une pause, ou suite incertaine | `/forge:status` — il nomme **une** commande |

`/forge:plan` et `/forge:implem` servent les trois types de story (feature `f`, refacto `r`, tech `t`) : le type vient du dossier de la story. Les ateliers (pitch, plan, vision, backlog, ADR) posent leurs hypothèses et 3 ou 4 vraies questions, puis écrivent sans attendre de « go ». `/forge:implem` enchaîne les étapes du plan d'une traite ; `/forge:release` commite, versionne et tague en une passe. Les anciens noms (`feature-plan`, `tech-implem`, `feature-pitch`, `feature-interview`…) redirigent jusqu'en v10.

### Quelle commande maintenant ?

Chaque étape se termine par une ligne **Suite** qui donne la commande suivante, prête à copier avec le slug réel de la story :

| Après | Suite | Selon le cas |
| --- | --- | --- |
| `vision` | `/forge:product-backlog` | — |
| `product-backlog` | `/forge:pitch <slug de la première ligne MVP non cochée>` | — |
| `stack` | `/forge:agents-md` | — |
| `agents-md` | `/forge:pitch` | `/forge:rules` si des conventions sont propres à une zone |
| `pitch` | `/forge:plan NNN-f-slug` | `/forge:implem NNN-f-slug` si la story est petite ; `/forge:estimate NNN-f-slug` si un chiffrage est attendu |
| `plan` | `/forge:implem NNN-x-slug` | `/forge:grill NNN-x-slug` pour éprouver le plan ; `/forge:estimate NNN-x-slug` |
| `implem` | `/forge:review NNN-x-slug` | — |
| `review` (prêt) | `/forge:sync NNN-x-slug` | — |
| `review` (corrections) | `/forge:implem NNN-x-slug`, puis une nouvelle review | — |
| `sync` | `/forge:release` : commit, version et tag en une passe | `/forge:commit` pour livrer sans version ; `/forge:user-doc NNN-f-slug` avant, si l'écran a changé |
| `commit` | `/forge:release` après un `--no-push` ; sinon `/forge:pitch <prochaine ligne non cochée du backlog>` | `/forge:release` si des commits attendent un tag ; `/forge:status` s'il n'y a plus de ligne à prendre |
| `release` | `/forge:pitch <prochaine ligne non cochée du backlog>` | `/forge:status` |
| `rules`, `user-doc` | `/forge:release` : livrer la story en cours | `/forge:commit` hors clôture de story |
| `glossary` | `/forge:commit` : versionner le glossaire | l'étape de la story en cours, s'il y en a une |
| `grill` | le skill qui intègre la synthèse : `/forge:pitch`, `/forge:plan` ou `/forge:adr` | l'étape du pipeline où l'on en était |
| `adr`, `estimate` | l'étape du pipeline où l'on en était | `/forge:status` si elle est inconnue |

`/forge:help` dit quelle commande taper selon votre situation ; la documentation détaillée vit sur [forge.mustiere.fr/docs](https://forge.mustiere.fr/docs/).

## Ce que contient ce dépôt

| Chemin | Rôle |
| --- | --- |
| `plugins/forge/` | Le plugin et ses skills — inventaire : [`SKILLS.md`](plugins/forge/SKILLS.md) |
| `.claude-plugin/marketplace.json` | Le catalogue de la marketplace |
| `site/` | Le site publié sur [forge.mustiere.fr](https://forge.mustiere.fr) (GitHub Pages) |

> Les skills Symfony, Sylius et éditoriales vivent dans une marketplace séparée : [`gabrielmustiere/skills`](https://github.com/gabrielmustiere/skills).

Pour tester une modification du plugin avant publication : `claude --plugin-dir <chemin>/plugins/forge`, puis `/reload-plugins` après chaque modification.

## Licence

Distribué sous licence [Apache 2.0](LICENSE). © 2026 Gabriel Mustiere.
