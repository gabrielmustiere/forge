# Amorçage depuis le template Symfony

Pour un dépôt sans code, une fois que l'utilisateur a accepté l'amorçage. Le template :
`gabrielmustiere/symfony-template` (https://github.com/gabrielmustiere/symfony-template).

Il embarque Symfony 8 (PHP ≥ 8.5), SQLite (`var/data.db`), Messenger (transport Doctrine),
Tailwind CSS 4 et Flowbite par AssetMapper, Stimulus et Symfony UX, PHPUnit et Playwright, PHPStan
et PHP-CS-Fixer, Mailpit (Docker), le serveur MCP `symfony-ai-mate` (`mate/`) et le design system
« Paper » (`DESIGN.md`). Tout passe par le `Makefile` : `make init`, `make serve`, `make quality`,
`make ci`.

## Récupérer sans écraser

Le dépôt contient déjà `forge/` (vision, backlog, peut-être des stories) : on ne clone jamais
par-dessus.

```bash
tpl=$(mktemp -d)
git clone --depth 1 https://github.com/gabrielmustiere/symfony-template.git "$tpl"
rsync -a --ignore-existing --exclude .git --exclude releases --exclude CHANGELOG.md \
  --exclude forge --exclude docs "$tpl"/ ./
```

- `--ignore-existing` ne remplace aucun fichier du projet. Ceux qui existaient des deux côtés
  (souvent `README.md`, `CLAUDE.md`, `.gitignore`) ont été sautés : compare-les à ceux du template
  et demande lesquels prendre.
- `releases/` et `CHANGELOG.md` sont l'histoire du template ; le projet repart d'un changelog
  vierge que `/forge:release` remplira.
- `forge/` et `docs/` du template ne portent qu'un ADR d'exemple : ils ne sont pas copiés, le
  compteur d'ADR du projet reste libre.

## Personnaliser

Le template porte l'identité `template` (domaine local `template.wip`). Demande le nom du projet en
kebab-case (`mon-app`), puis remplace :

| Fichier | Emplacement | Valeur du template | Nouvelle valeur |
|---|---|---|---|
| `.symfony.local.yaml` | `proxy.domains` | `- template` | `- <projet>` (domaine `<projet>.wip`) |
| `.env` | `DEFAULT_URI` | `"http://template.wip"` | `"http://<projet>.wip"` |
| `.env.dev` | `APP_SECRET` | secret du template | un nouveau secret (ci-dessous) |
| `compose.yaml` | `services.mailpit.container_name` | `template-mailpit-dev` | `<projet>-mailpit-dev` |
| `README.md` | titre, badge CI, `template.wip` | `# Symfony Template`, `gabrielmustiere/symfony-template` | nom et dépôt du projet |
| `CLAUDE.md` | description en tête | « Template Symfony 8… » | une phrase sur le projet |

Le secret du template ne se réutilise jamais :

```bash
php -r "echo bin2hex(random_bytes(16)).PHP_EOL;"
```

La valeur va dans `.env.dev` ; `APP_SECRET=` reste vide dans `.env`. `composer.json` n'a pas de
`name` : rien à renommer, sauf si l'utilisateur en veut un. Le reste (DSN, ports, autres
`container_name`) est déjà cohérent : n'y touche pas.

## Ensuite

Donne les commandes de démarrage sans les lancer : `make init` (dépendances, base, fixtures),
`docker compose up -d` (Mailpit), `make serve` (`https://<projet>.wip`). Puis reviens au skill : le
`CLAUDE.md` du template se migre en `AGENTS.md` et pont, et l'environnement de test se remplit
depuis `.symfony.local.yaml` et les fixtures.
