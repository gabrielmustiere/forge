---
paths:
  - "plugins/forge/**"
---

# Écrire une skill forge

Chaque ligne d'un SKILL.md coûte du contexte à chaque invocation. Elle n'a sa place que si elle
dit au modèle quelque chose qu'il ne peut pas savoir.

## Ce qui reste

- Les contrats de fichiers : chemins, titres de sections lus par un autre skill, compteur
  `NNN-[frt]`, en-tête (`references/document-format.md`).
- Les préférences de contrôle mesurées : ce que l'utilisateur valide vraiment (un tag de
  release, un arbitrage), pas ce qu'il approuve d'office.
- Les méthodes qui changent le résultat : arbre de décision, tests de caractérisation, baseline,
  règle de preuve, matrice de cas.
- Les standards maison : Conventional Commits en français, jamais de merge, CHANGELOG
  Fonctionnel / Technique, registre fonctionnel du pitch.
- Le savoir de niche vérifié sur le terrain (`references/stacks/sylius.md`).

## Ce qui part

- Les personas (« Tu es un tech lead exigeant… »).
- Ce que le modèle fait de lui-même : lire avant d'écrire, ne pas inventer de commande, lancer
  le lint, une tâche à la fois, résumer ce qu'il a lu, ne pas commenter le code inutilement.
- La mécanique d'outil (`AskUserQuestion` via `ToolSearch`, « 3 questions max »).
- « Lis l'AGENTS.md » : le CLAUDE.md du projet est déjà en contexte.
- Les catalogues que le modèle connaît (patterns, outils de mesure, Diataxis générique).
- Les sections « Argument optionnel » qui redisent la Phase 1, et les justifications destinées au
  mainteneur.
- Une règle de stack non vérifiée sur les projets réels (l'ancien `symfony.md` imposait une
  naming strategy et des outils de QA que les projets n'utilisaient pas).

## Ton

Une consigne dite une fois, sans gras d'insistance, sans majuscules, sans « non négociable ». Les
modèles récents sur-appliquent l'emphase : un kill switch « quasi obligatoire » finissait écrit
dans des plans où il n'avait pas d'objet.

## Conventions

- Frontmatter : `name` = nom du dossier, `description` en français sous 250 caractères,
  `user_invocable: true`, `disable-model-invocation: true` sauf `adr`.
- Chaque skill qui produit un livrable finit par une ligne `**Suite** — \`/forge:<skill> <slug
  réel>\` : <raison>.`, plus au plus deux lignes `Selon le cas — …`. Toujours le préfixe
  `/forge:` : `/review`, `/status` et `/help` sans préfixe lancent des commandes natives. <!-- contre-exemple -->
- Une référence partagée se cite par `${CLAUDE_SKILL_DIR}/../../references/<fichier>.md`.
- Ajouter, retirer ou renommer une skill : mettre à jour `SKILLS.md`, `help`, le site
  (`site/index.html`, `site/docs/index.html`, `site/llms.txt`) et le README, puis lancer
  `python3 tools/check-skill-refs.py`.
