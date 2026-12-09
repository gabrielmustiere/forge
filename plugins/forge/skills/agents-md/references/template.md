# Squelettes d'`AGENTS.md` et du pont `CLAUDE.md`

Une section ne s'écrit que si sa matière est prouvée par un fichier ou donnée par l'utilisateur :
ces fichiers sont lus à chaque session.

## `AGENTS.md`

````markdown
# AGENTS.md

Ce fichier guide les agents de code qui travaillent sur ce dépôt.

## Nature du projet

<Une à trois phrases : ce qu'est le projet, à quoi il sert, son type. Reprend `forge/vision.md` s'il existe.>

## Stack

<L'essentiel en une ou deux lignes ; le détail est dans les manifestes.> Exploitation et contraintes : `forge/stack.md`.

## Architecture

<Dossiers principaux et leur rôle, points d'entrée, frontières entre modules. Un arbre commenté vaut mieux qu'un paragraphe.>

## Commandes

<!-- Seulement les commandes présentes dans un manifeste, un Makefile ou la CI. -->
- Installer : `<…>`
- Lancer : `<…>`
- Tester : `<…>`
- Qualité : `<…>`

## Environnement de test

- URL locale : `<https://projet.wip>` <!-- celle que visent les tests navigateur : le domaine du proxy local plutôt que 127.0.0.1 s'il existe -->
- Comptes de test : `<identifiant>` / `<mot de passe>` (<rôle>) <!-- tirés des fixtures, jamais inventés -->
- Démarrer l'app : `<commande>` <!-- et les services annexes : base, mails -->

## Conventions

<Ce que les manifestes ne disent pas : nommage, structure imposée, style de commit, langue du code et des commentaires. Tiré du code et des configs.>

## Pièges fréquents

<Les erreurs qu'un nouveau venu commet sur ce projet, seulement celles qu'on a constatées.>
````

## `CLAUDE.md`

````markdown
@AGENTS.md

## Spécifique Claude Code

- Conventions par zone : `.claude/rules/` (`<zone>.md`), chargées à l'ouverture des fichiers concernés.
- <Skills, hooks, serveurs MCP, subagents du projet : une ligne chacun.>
````

Sans spécifique, le fichier s'arrête à `@AGENTS.md`. Le renvoi vers `.claude/rules/` appartient au
pont : les autres agents ne chargent pas ces règles.

## Rédaction

- Court et impératif : « lance les tests avec `make test` », pas « le projet dispose d'une suite de
  tests ».
- Une ligne, un fichier : rien ne figure dans les deux, un doublon est lu deux fois et finit par
  diverger.
- `AGENTS.md` renvoie à `forge/stack.md` et `forge/vision.md` au lieu de les recopier.
- Des liens Markdown, pas des imports `@`, dans `AGENTS.md` : seul Claude Code développe `@chemin`.
