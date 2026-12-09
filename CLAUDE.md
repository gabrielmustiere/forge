# CLAUDE.md

## Nature du repo

Ce dépôt héberge **deux sujets distincts** qui cohabitent :

1. **La marketplace `forge`** — un catalogue de plugins Claude Code distribué via GitHub (`plugins/`, `.claude-plugin/`). Pas de build ni de runtime : du JSON et du Markdown consommés chez les utilisateurs qui font `/plugin marketplace add gabrielmustiere/forge`.
2. **Le site public** (`site/`) — deux pages HTML statiques publiées sur [forge.mustiere.fr](https://forge.mustiere.fr) via GitHub Pages : la vitrine du plugin et sa documentation. Aucun build, aucune dépendance.

L'application **Forge Board** (kanban des stories) a vécu ici jusqu'au 2026-07-30, puis dans `gabrielmustiere/forge-board` ; elle est abandonnée depuis le 2026-12-09. Aucun fichier Symfony n'a sa place ici, et aucun skill ne doit plus en dépendre.

---

# Partie 1 — Marketplace `forge` (plugins Claude Code)

La marketplace ne publie qu'**un seul plugin** : `forge`, un pipeline de développement stack-agnostique. Les skills Symfony, Sylius et éditoriales vivent dans une marketplace séparée : `gabrielmustiere/skills`.

Source de vérité :
- `.claude-plugin/marketplace.json` → catalogue (un seul plugin : `forge`)
- `plugins/forge/.claude-plugin/plugin.json` → manifeste du plugin
- `plugins/forge/skills/<skill>/SKILL.md` → une skill (frontmatter YAML + instructions Markdown)
- `plugins/forge/SKILLS.md` → inventaire lisible (2 colonnes skill / rôle). À mettre à jour à chaque ajout/retrait/renommage de skill.

Références externes : [docs plugins](https://code.claude.com/docs/fr/plugins), [docs skills](https://code.claude.com/docs/fr/skills), [docs marketplaces](https://code.claude.com/docs/fr/plugin-marketplaces).

## Architecture du plugin

Règle structurelle critique : `skills/`, `commands/`, `agents/`, `hooks/` vont **à la racine du plugin**, jamais dans `.claude-plugin/`. Seul `plugin.json` habite `.claude-plugin/`.

Namespacing : les skills sont toujours invoquées en préfixant par le nom du plugin → `/forge:help`, pas `/help`. Le préfixe vient du champ `name` dans `plugin.json`.

Résolution des `source` dans `marketplace.json` : `metadata.pluginRoot: "./plugins"` permet d'écrire `"source": "./plugins/forge"`.

## Workflow d'édition du plugin

### Ajouter une skill au plugin forge
1. Créer `plugins/forge/skills/<nouveau-skill>/SKILL.md` avec frontmatter `name` + `description`
2. Bumper `version` dans `plugins/forge/.claude-plugin/plugin.json` (semver) **et** dans `.claude-plugin/marketplace.json`
3. Ajouter une ligne (skill / rôle) dans `plugins/forge/SKILLS.md`, `help`, le site et le README
4. Mettre à jour le `CHANGELOG.md` et lancer `python3 tools/check-skill-refs.py`
5. `git push`

## Conventions du plugin

- Kebab-case partout (noms de skills, noms de dossiers) — le `name` YAML du SKILL.md doit matcher le nom du dossier
- Français dans les `description`
- Semver dans `plugin.json` et `marketplace.json` (gardés alignés)
- Frontmatter SKILL.md minimal = `name` + `description`. Comment écrire le corps d'une skill : `.claude/rules/plugin.md`. Champs utiles : `disable-model-invocation`, `user_invocable`, `allowed-tools`, `paths`
- Substitutions dispo dans le contenu SKILL.md : `$ARGUMENTS`, `$0`, `$1`, `${CLAUDE_SKILL_DIR}`, `${CLAUDE_SESSION_ID}`

## Piège fréquent (plugin)

Une skill qui ne se déclenche pas automatiquement → le problème est presque toujours la `description` (trop vague ou sans les mots-clés que l'utilisateur dirait naturellement). Fix : rendre la description plus spécifique et inclure les phrases déclencheurs. Les descriptions > 250 caractères sont tronquées dans la liste de skills chargée en contexte.

---

# Partie 2 — Site public (`site/`)

Les règles de style et de structure du site (CSS/JS partagés, charte, mobile-first, contraste) sont dans `.claude/rules/site.md`, chargé dès qu'on travaille sous `site/`. Pas de `site/CLAUDE.md` : tout `site/` est publié tel quel sur GitHub Pages.

- **Version en dur** : le site affiche la version du plugin à plusieurs endroits. `plugins/forge/.claude-plugin/plugin.json` est la **source de vérité** ; `tools/check-site-version.py` vérifie la cohérence et **le déploiement échoue** en cas de dérive. **Fichiers de version pour `/forge:release`** (amendés dans le commit tagué, avec le `CHANGELOG.md`) : `plugins/forge/.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `site/index.html` et `site/docs/index.html` (`softwareVersion` + `data-forge-version`), `site/llms.txt` (`Version :`). Lancer `python3 tools/check-site-version.py` avant le tag.
- **Images** : `assets/og.png` et `.github/banner.png` se régénèrent depuis `tools/og-source.html` et `tools/banner-source.html` (procédure en commentaire dans chaque fichier). Ne pas les éditer à la main.
