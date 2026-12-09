---
name: rules
description: "Écrit les règles `.claude/rules/` scopées par `paths`, chargées seulement quand l'agent ouvre un fichier de la zone ; reçoit les leçons proposées par `sync` ; retire de l'AGENTS.md ce qui part en règle."
user_invocable: true
disable-model-invocation: true
effort: medium
argument-hint: "[zone, ou « <leçon> » <zone>]"
allowed-tools:
  - Write
  - Edit
  - Bash(mkdir:*)
  - Bash(grep:*)
  - Bash(git log:*)
  - Bash(git diff:*)
---

# /forge:rules

Écrit dans `.claude/rules/` les conventions que le projet impose à qui écrit son code, une zone par
fichier, pour qu'elles ne coûtent du contexte que dans les sessions qui touchent la zone. Le seul
geste permis sur `AGENTS.md` et `CLAUDE.md` : retirer ce qui vient de partir en règle, et laisser
un renvoi court dans le pont.

Une règle est un Markdown dont le frontmatter porte `paths` : Claude Code la charge quand il lit un
fichier qui correspond. Sans `paths`, elle est chargée au démarrage comme `CLAUDE.md` : aucune
économie, sa place est dans `AGENTS.md`. Le `paths` est sa seule raison d'exister.

- Constat ou prescription : « on utilise Doctrine » est un constat (le manifeste le dit), « une
  requête ne sort pas du repository » est une règle.
- Contexte ou garantie : une règle se lit et se suit, rien ne la force. Pour bloquer ou réécrire
  une commande, c'est un hook `PreToolUse`.

## Entrées

- **Une leçon et sa zone**, proposées par `/forge:sync` en clôture de story : la leçon est la
  preuve. Applique le test du `paths`, ajoute-la au fichier de la zone ou crée-le, vérifie le glob,
  retire le doublon éventuel de l'`AGENTS.md`, et c'est tout.
- **Une zone ou une intention** : restreins-toi à elle ; la preuve est dans le code, un diff ou un
  finding de `review.md`.
- **Rien, sur un projet sans règles** : la matière est d'abord l'`AGENTS.md` (ou le `CLAUDE.md` pas
  encore migré), section par section, puis les patterns du code.

Lis les règles existantes avant d'en écrire : une règle ne doublonne ni une autre, ni l'`AGENTS.md`.
La demande dit s'il faut ajouter, corriger, resserrer un `paths` ou retirer une règle devenue
fausse. Une règle périmée continue d'être obéie : son retrait est l'entretien qui compte. On retire
en supprimant, sans barré ni archive.

## Deux tests par candidate

**Le test du `paths`** : quels fichiers l'agent doit-il être en train de lire pour que la règle
serve ? Un glob les nomme → règle. Le seul glob honnête serait `**/*` → ce n'est pas une règle de
zone, elle reste dans `AGENTS.md` (`/forge:agents-md`). Le piège courant est l'outillage
(« toujours le binaire `symfony` », « `pnpm`, jamais `npm` ») : lancer une commande n'est pas lire
un fichier, aucun `paths` ne la déclenche au bon moment. Elle va dans `AGENTS.md`, ou dans un hook
si l'utilisateur veut la garantie.

**La preuve** : un fichier (une config, un pattern tenu dans deux ou trois fichiers que tu peux
citer), un diff, un finding, ou la confirmation de l'utilisateur. Sinon c'est ton avis sur le
métier : demande, n'écris pas.

- La preuve se compte avant de s'affirmer, en fichiers et pas en occurrences :
  `grep -rl <motif> <zone> | wc -l`, pas `grep -rc`. C'est le nombre de fichiers qui dit si une
  convention est tenue.
- Ne prescris jamais plus large que ce que tu as mesuré. « 0 sélecteur par classe CSS » n'autorise
  pas « ni par classe ni par balise » : le second membre n'a pas été compté, et une règle que le
  code enfreint déjà apprend à l'agent à ignorer le fichier entier.

## Forme

Selon `${CLAUDE_SKILL_DIR}/references/template.md`.

- Une dizaine de lignes, trente au plus : au-delà, deux zones sont mélangées.
- Chaque puce parle à quelqu'un qui édite un fichier du `paths`. Un contrat entre deux zones (un
  `data-test` posé dans un template, ciblé par un test e2e) fait deux règles, une moitié chacune :
  elles ne se lisent jamais dans la même session.
- Pas de changelog, de date ni de contexte : la règle est injectée à chaque session de la zone,
  l'historique est dans git.
- Un fichier par zone, nommé d'après elle en kebab-case ; des sous-dossiers seulement quand le
  nombre le justifie.

Montre en quelques lignes les candidates triées par verdict (à écrire, recalées au `paths`, sans
preuve), pose les questions sur celles sans preuve, puis écris celles qui passent.

## Vérifier les globs

Un glob faux ne produit pas d'erreur : la règle ne se charge jamais. Vérifie avec l'outil `Glob`,
qui a la grammaire du déclencheur. Pas `find` ni `ls`, qui ignorent la sémantique de `**` et
rassurent à tort ; pas bash, dont la version 3.2 de macOS n'a pas `globstar` : `**` y devient `*`
et un glob juste paraît mort. À défaut de `Glob` :
`python3 -c "import glob; print(glob.glob('<motif>', recursive=True))"`, ou zsh.

1. Le glob matche-t-il au moins un fichier ?
2. Couvre-t-il ce que la règle vise ? Liste les fichiers et cherche ceux qu'elle nomme. `**` ne
   produit pas de composant qui commence par un point : `plugins/**/*` rate
   `plugins/forge/.claude-plugin/plugin.json`, il faut écrire `plugins/**/.claude-plugin/*`.
3. Le scope est-il honnête ? Un match énorme et hétérogène est une règle d'`AGENTS.md` déguisée.

Donne le compte par règle : `doctrine.md → src/Entity/**, src/Repository/** : 31 fichiers`.

## Retirer de l'AGENTS.md

Ce qui part en règle sort de l'`AGENTS.md` (ou du `CLAUDE.md` pas encore migré) : un doublon se
paie deux fois et finit par contredire l'autre.

- Seulement de la soustraction, par `Edit` ciblé, et seulement ce qui est parti en règle. Le reste
  appartient à `/forge:agents-md`.
- Cherche le doublon par le sens : la règle, écrite depuis le code, dit la même chose avec d'autres
  mots (« Interdit : QueryBuilder hors repository » et « tout QueryBuilder vit dans un repository »).
- Les autres agents ne chargent pas `.claude/rules/` : la convention retirée disparaît pour eux. Si
  le dépôt montre qu'ils servent (`.cursor/`, `.github/copilot-instructions.md`, `.codex/`),
  demande avant de retirer.
- Le pont `CLAUDE.md` doit renvoyer vers les zones, sous « Spécifique Claude Code » : une session
  qui ne fait que créer des fichiers peut ne jamais charger une règle. S'il manque, ajoute cette
  seule ligne, celle du gabarit de `/forge:agents-md` :

```markdown
- Conventions par zone : `.claude/rules/` (`doctrine.md`, `templates.md`), chargées à l'ouverture des fichiers concernés.
```

Termine par les règles écrites et leur compte, les lignes retirées de l'`AGENTS.md`, les candidates
recalées et leur destination ; `/memory` montre ce qui est chargé dans une session.

**Suite** — `/forge:release` : livrer la story dont `/forge:sync` a tiré la leçon.
Selon le cas — hors clôture de story, l'étape du pipeline où l'on en était (`/forge:status` si
elle est inconnue).
