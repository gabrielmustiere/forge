---
name: agents-md
description: "Écrit ou migre l'AGENTS.md racine, lu par tous les agents de code, et un CLAUDE.md pont `@AGENTS.md` ; amorce un projet neuf depuis le template Symfony. Déclenche sur « génère un AGENTS.md », « migre mon CLAUDE.md »."
user_invocable: true
disable-model-invocation: true
effort: medium
argument-hint: "[section ciblée ou intention libre]"
allowed-tools:
  - Write
  - Edit
  - Bash(ls:*)
  - Bash(mkdir:*)
  - Bash(git mv:*)
  - Bash(git ls-files:*)
  - Bash(git clone:*)
  - Bash(rsync:*)
  - Bash(php -r:*)
---

# /forge:agents-md

Écrit les instructions projet à la racine : ce que tout agent de code lit à chaque session pour
savoir ce qu'est le projet et comment on y travaille.

## Deux fichiers, un seul contenu

- **`AGENTS.md`** : la source de vérité, au format ouvert que lisent Codex, Cursor, Copilot,
  Gemini CLI et Claude Code. Tout ce qui vaut pour n'importe quel agent ; on y écrit « l'agent »,
  pas « Claude ».
- **`CLAUDE.md`** : un pont. Première ligne `@AGENTS.md`, puis seulement ce qui n'a de sens que
  dans Claude Code. Souvent rien d'autre que l'import.

Le pont est nécessaire : Claude Code ne lit `AGENTS.md` de lui-même que si aucun `CLAUDE.md` ni
`CLAUDE.local.md` n'existe, et pas dans toutes les sessions (selon le fournisseur et la
configuration). L'import couvre tous les cas sans faire lire le fichier deux fois.

Le test de tri, ligne par ligne : un agent qui n'est pas Claude Code pourrait-il en faire quelque
chose ? Oui → `AGENTS.md`. Non → `CLAUDE.md`. Est spécifique ce qui nomme un mécanisme de Claude
Code : `.claude/rules/`, `.claude/settings.json`, skills et commandes `/forge:…`, hooks, serveurs
MCP, subagents, outils nommés.

Différence avec `/init` : il crée ou améliore un `CLAUDE.md` et peut s'appuyer sur un `AGENTS.md` <!-- contre-exemple -->
existant, mais n'écrit pas d'`AGENTS.md` portable, ne pose pas le pont, ne trie pas le générique
du spécifique et ne migre pas par `git mv`.

Hors périmètre : l'exploitation (`/forge:stack` ; `AGENTS.md` renvoie à `forge/stack.md`), la
vision (`/forge:vision`, une phrase au plus ici), les conventions d'une zone du code
(`/forge:rules`), une décision d'architecture (`/forge:adr`).

## L'état trouvé décide de l'action

Regarde `AGENTS.md`, `CLAUDE.md`, `.claude/CLAUDE.md` et `CLAUDE.local.md` à la racine (`ls -l` :
un `CLAUDE.md` peut être un lien symbolique).

| État | Ce que Claude Code lit aujourd'hui | Action |
|---|---|---|
| Ni l'un ni l'autre | rien | Création (amorçage si le dépôt n'a pas de code) |
| `CLAUDE.md` seul | `CLAUDE.md` | Migration |
| Les deux, `CLAUDE.md` sans `@AGENTS.md` | `CLAUDE.md` seul : `AGENTS.md` est ignoré | Migration par fusion |
| `AGENTS.md` seul | `AGENTS.md`, selon la session | Mise à jour + poser le pont |
| `CLAUDE.md` lien symbolique vers `AGENTS.md` | `AGENTS.md` | Mise à jour + remplacer le lien par le pont |
| `AGENTS.md` + pont | les deux | Mise à jour |

Annonce l'état, surtout le troisième : l'utilisateur croit souvent son `AGENTS.md` lu alors qu'il
ne l'est pas. Le lien symbolique se remplace parce que `Edit` et `Write` refusent d'écrire à
travers lui et qu'un clone sous Windows peut en faire un fichier texte d'une ligne. Repartir de
zéro sur un fichier existant ne se fait que sur demande : le contenu écrit à la main se perdrait.

## Analyser le dépôt

Lis `forge/stack.md`, `forge/vision.md` et le `README.md` s'ils existent, puis le dépôt :
manifestes, `Makefile`, CI, configs de linters, arbre des dossiers, `.claude/`.

- Chaque commande est prouvée par un fichier : script de manifeste, cible de `Makefile`, job de CI.
  Aucune commande inventée : sans preuve, c'est une question, ou la ligne ne s'écrit pas.
- Une convention se tire du code et des configs, pas des bonnes pratiques générales.
- L'environnement de test (URL locale, comptes de test, lancement de l'app) se lit dans
  `.symfony.local.yaml`, `.env`, les fixtures et le `Makefile`. Un identifiant introuvable se
  demande, il ne s'invente pas. Les tests navigateur et `/forge:user-doc` iront le chercher là.

Puis suis `${CLAUDE_SKILL_DIR}/../../references/grilling.md` : ce que tu as prouvé, ce qui manque,
et quelques questions sur les trous (comment on lance le projet, les pièges qu'un nouveau venu
rencontre). Si l'utilisateur ne sait pas, la ligne ne s'écrit pas.

## Migrer, fusionner, mettre à jour

- **Migration** : si `CLAUDE.md` est suivi par git et qu'`AGENTS.md` n'existe pas,
  `git mv CLAUDE.md AGENTS.md` d'abord, pour que l'historique suive le contenu. Puis applique le
  tri : le spécifique repart dans un nouveau `CLAUDE.md` pont. Le contenu change de fichier, pas de
  formulation, sauf « Claude » qui devient « l'agent ».
- **Fusion** : chaque contradiction entre les deux fichiers est une question, pas un arbitrage
  silencieux.
- **Mise à jour** : seulement les sections vieillies (commande disparue, dossier renommé), par
  `Edit`. Une section écrite à la main ne se réécrit pas sans le dire.
- **Imports `@chemin`** : Claude Code les suit aussi dans `AGENTS.md`, les autres agents non. Un
  import de contenu générique qui part dans `AGENTS.md` devient un lien Markdown, ou son contenu
  est intégré : demande.
- **`CLAUDE.local.md`** (personnel, non versionné) : n'y touche pas. Sa seule présence désactive
  la lecture native d'`AGENTS.md` ; le pont règle ce cas.

## Projet neuf

Un dépôt sans code (pas de manifeste, rien d'autre que `forge/` et de la documentation) s'amorce
depuis le template Symfony, le défaut quand l'utilisateur n'a pas de contrainte : propose-le. S'il
a déjà choisi une autre stack, l'amorçage revient à l'outil de cet écosystème ; ne propose pas de
stack exotique. Une fois l'accord donné, suis `${CLAUDE_SKILL_DIR}/references/bootstrap-template.md`,
puis écris les instructions depuis les fichiers posés : le `CLAUDE.md` du template se migre comme
tout `CLAUDE.md`.

## Écrire

Montre en quelques lignes ce que tu vas écrire dans chaque fichier, puis écris selon
`${CLAUDE_SKILL_DIR}/references/template.md`. Vérifie ensuite que `CLAUDE.md` commence par
`@AGENTS.md` et qu'aucune ligne ne figure dans les deux fichiers. Rappelle que `/memory` montre ce
que Claude Code charge dans une session.

**Suite** — `/forge:feature-pitch` : cadrer la première feature, les instructions projet sont en
place.
Selon le cas — `/forge:rules` si des conventions sont propres à une zone du code.
