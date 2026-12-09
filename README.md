![Forge](.github/banner.png)

**Forge** est une marketplace de plugins Claude Code. Elle publie un plugin : `forge`, un pipeline de développement stack-agnostique qui pilote tout le cycle — de la vision projet jusqu'au commit — en étapes courtes, validées une à une.

**📖 Documentation complète : [forge.mustiere.fr](https://forge.mustiere.fr)** — pipeline, tracks, référence des skills, configuration et dépannage.

## Installation

Dans une session Claude Code, sur n'importe quel projet :

```
/plugin marketplace add gabrielmustiere/forge
/plugin install forge@forge
/reload-plugins
```

Les skills sont namespacées par le nom du plugin : `/forge:help`, `/forge:feature-pitch`, etc.

Mettre à jour : `/plugin marketplace update forge` puis `/reload-plugins`.

## Démarrer

Toujours avec le préfixe `forge:` — sans lui, `/help`, `/status` et `/review` lancent les commandes natives de Claude Code.

| Situation | Commande |
| --- | --- |
| Projet neuf | `/forge:vision`, puis `/forge:product-backlog` |
| Code existant, premier passage | `/forge:stack`, puis `/forge:agents-md` |
| Une feature à livrer | `/forge:feature-pitch` → `/forge:feature-plan` → `/forge:feature-implem` → `/forge:review` → `/forge:sync` → `/forge:commit` |
| Reprise après une pause, ou suite incertaine | `/forge:status` — il nomme **une** commande |

Chaque étape se termine par une ligne **Suite** qui donne la commande suivante, prête à copier. `/forge:help` affiche la carte complète ; la documentation détaillée vit sur [forge.mustiere.fr/docs](https://forge.mustiere.fr/docs/).

## Ce que contient ce dépôt

| Chemin | Rôle |
| --- | --- |
| `plugins/forge/` | Le plugin et ses skills — inventaire : [`SKILLS.md`](plugins/forge/SKILLS.md) |
| `.claude-plugin/marketplace.json` | Le catalogue de la marketplace |
| `site/` | Le site publié sur [forge.mustiere.fr](https://forge.mustiere.fr) (GitHub Pages) |

> Les skills Symfony, Sylius et éditoriales vivent dans une marketplace séparée : [`gabrielmustiere/skills`](https://github.com/gabrielmustiere/skills).

Pour tester une modification du plugin avant publication : `claude --plugin-dir <chemin>/plugins/forge`, puis `/reload-plugins` après chaque modification.

## Projet lié

**[Forge Board](https://github.com/gabrielmustiere/forge-board)** — application Symfony qui projette les stories produites par ce workflow en kanban. Développée jusqu'au 30 juillet 2026 dans ce dépôt, puis extraite dans le sien. Le Board lit pour l'instant la convention de Forge 7 (`docs/story/`) : un projet migré vers `forge/story/` (Forge 8) n'y apparaît qu'une fois le Board mis à jour.

## Licence

Distribué sous licence [Apache 2.0](LICENSE). © 2026 Gabriel Mustiere.
