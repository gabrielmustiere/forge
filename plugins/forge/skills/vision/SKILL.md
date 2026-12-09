---
name: vision
description: "Atelier de vision produit (phase 0) : problème, audience, valeur, North Star, principes, anti-objectifs. Écrit ou fait évoluer `forge/vision.md`, lu par `product-backlog` et `feature-pitch`."
user_invocable: true
disable-model-invocation: true
argument-hint: "[pitch ou évolution visée]"
allowed-tools:
  - Write
  - Edit
  - Bash(mkdir:*)
  - Bash(git log:*)
---

# /forge:vision

Écrit `forge/vision.md` : pourquoi le produit existe, pour qui, comment on saura qu'il réussit, et
ce qu'on refuse de faire. Ni spec de feature (`/forge:feature-pitch`), ni roadmap datée : des
horizons, pas un Gantt. Une idée de feature qui surgit va dans `## Notes pour les features à venir`.

## Avant de questionner

Lis `forge/vision.md` s'il existe et le `README.md`, et survole les titres de `forge/story/` : une
vision révisée après des livraisons ne contredit pas en silence ce qui est livré. La stack ne sert
à rien ici.

La demande dit ce qu'il faut faire :

- pas de fichier → le créer ;
- un ajout (audience secondaire, anti-objectif, hypothèse) → compléter les sections concernées ;
- un point faux ou flou → le corriger en place ;
- un problème, une audience principale ou un modèle qui change → refondre le fichier ; git garde
  l'ancien.

Un ajout qui contredit un principe ou un anti-objectif, ou qui déplace l'audience principale, est
une refonte qui ne dit pas son nom : signale-le.

## L'atelier

Suis `${CLAUDE_SKILL_DIR}/../../references/grilling.md`. Les sept axes de
`${CLAUDE_SKILL_DIR}/references/axes-challenge.md` sont la graine de l'arbre : le problème se
tranche avant l'audience, l'audience avant la valeur, la valeur avant la métrique. Pour un ajout ou
une correction, ne rouvre que l'axe touché et vérifie qu'il ne contredit pas les autres.

- **Pitch** : à la création ou à la refonte, une phrase au gabarit « <ce que c'est> pour <qui>,
  qui résout <quel problème> en <comment> ». Pars de `$ARGUMENTS` s'il en contient un.
- **Pas de formulation creuse** : « plateforme », « solution complète », « innovant », « innover »,
  « disrupter », « expérience fluide », « expérience exceptionnelle », « centré utilisateur ».
  Redemande avec un verbe concret et un sujet identifiable.
- **Chaque axe se valide par un fait observable.** Si l'on ne peut pas dire comment on saurait que
  c'est faux, rien n'est dit.
- **Maturité** : sur un POC ou un projet local, les seuils chiffrés de la North Star et le signal
  d'arrêt sont facultatifs. Écris « Non fixés (POC). » plutôt que de les arracher.
- **Branches ouvertes** : ce que l'utilisateur laisse ouvert devient une ligne de
  `## Hypothèses critiques` au statut « À tester », avec le moyen de l'invalider.

## Écrire

Montre en quelques lignes ce que tu vas écrire, puis écris `forge/vision.md` (`mkdir -p forge`)
selon `${CLAUDE_SKILL_DIR}/references/template.md`. Un ajout ou une correction ne touche que ses
sections.

`## Évolutions` reçoit une ligne datée par décision produit qui change la vision (audience ajoutée,
principe renversé, refonte), avec sa raison. Une reformulation ou une précision n'y va pas : git
la garde.

Termine par ce qui a changé, puis :

**Suite** — `/forge:product-backlog` : traduire la vision en domaines, capacités et backlog
priorisé (après une évolution : la répercuter sur le périmètre).
