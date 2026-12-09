# Format d'un fichier de règle

````markdown
---
paths:
  - "<glob>"
---

# <Zone>

- <règle actionnable et vérifiable>
````

Rien d'autre : ni titre de projet, ni date, ni contexte.

## Globs

| Motif | Matche |
|---|---|
| `src/**/*.php` | tous les PHP sous `src/`, à toute profondeur |
| `src/*.php` | les PHP directement dans `src/`, pas les sous-dossiers |
| `src/**/*.{ts,tsx}` | plusieurs extensions |
| `*.md` | les Markdown à la racine seulement |
| `.github/workflows/**` | un dossier en point, écrit en toutes lettres |

Un chemin qui n'existe pas (`app/` quand le projet dit `src/`) ne matche rien, sans erreur.

## Exemple

```markdown
---
paths:
  - "src/Repository/**/*.php"
---

# Repositories

- Tout QueryBuilder vit ici, jamais dans un contrôleur ni un service.
- Une méthode retourne une entité ou une liste d'entités, pas un tableau associatif.
- Les jointures chargées sont explicites (`addSelect`) : on ne compte pas sur le lazy loading.
```

Ce qui ne s'écrit pas dans une règle :

- « Ce dossier contient les repositories Doctrine » : un constat, le code le dit.
- « Écrire des requêtes performantes » : ne décide rien.
- « Doctrine 3.2 depuis mars 2024 » : de l'historique, git le porte.
- « `symfony console` plutôt que `php bin/console` » : de l'outillage, aucun `paths` ne le
  déclenche au bon moment (`AGENTS.md`).
