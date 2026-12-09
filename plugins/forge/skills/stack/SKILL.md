---
name: stack
description: "Documente ce que le dépôt ne dit pas sur l'exploitation : hébergement, environnements, secrets, CI/CD, services externes, contraintes, dette. Écrit `forge/stack.md`, lu par les skills techniques."
user_invocable: true
disable-model-invocation: true
model: sonnet
effort: medium
argument-hint: "[sujet ciblé : hébergement, secrets, CI…]"
allowed-tools:
  - Write
  - Edit
  - Bash(ls:*)
  - Bash(mkdir:*)
---

# /forge:stack

Écrit `forge/stack.md`, « Exploitation et contraintes » : ce qu'un agent ne peut pas lire dans le
dépôt et dont il a besoin pour proposer une solution réaliste. Les versions et les dépendances sont
dans les manifestes, qu'il relit en deux lectures : ne les recopie pas, une copie vieillit.

## Ce qui va dans le fichier

Hébergement, environnements, secrets (où ils vivent, comment ils arrivent sur le serveur), CI/CD ou
son absence assumée, services externes (mails, stockage, paiement, suivi des erreurs), contraintes
(version épinglée et sa raison, exigence client, réglementation), dette d'exploitation. 20 à 40
lignes.

Pas de convention de code : ce fichier constate, une règle prescrit (`/forge:rules`). Pas de choix
à trancher : « faut-il migrer vers X » relève de `/forge:adr` ou de `/forge:plan`.

## Lire, puis demander

Lis `forge/stack.md` s'il existe, puis ce qui parle d'exploitation : `Dockerfile`, `compose*.yaml`,
`.github/workflows/`, `.gitlab-ci.yml`, cibles de déploiement du `Makefile`, `.env` et `.env.dist`
(les DSN trahissent les services externes), fichiers de plateforme (`fly.toml`,
`.platform.app.yaml`, `vercel.json`), Ansible, Terraform. Chaque fait cite son fichier, ou
`(utilisateur)` quand c'est l'utilisateur qui le donne ; sans source, `_non renseigné_`. Un outil de
CI n'est pas la production, un service `compose` de développement non plus.

Puis suis `${CLAUDE_SKILL_DIR}/../../references/grilling.md` : hypothèses d'abord, quelques
questions sur ce que les fichiers taisent (où tourne la production, comment arrivent les secrets,
combien d'environnements). « On n'est qu'en local » est une réponse complète : écris-la, ne creuse
ni préproduction ni supervision.

La demande dit s'il faut créer, compléter ou corriger. Pas de changelog ni d'archive : git garde
l'historique.

Quand l'utilisateur demande un conseil (hébergement, CI), propose d'abord ce qu'il utilise déjà, ou
le plus simple qui marche ; pas de brique exotique. Un dépôt sans code n'a rien à exploiter :
n'écris pas de fichier vide, l'amorçage d'un projet neuf (Symfony par défaut) se fait avec
`/forge:agents-md`.

## Écrire

Montre en quelques lignes ce que tu vas écrire, puis écris `forge/stack.md` (`mkdir -p forge`)
selon `${CLAUDE_SKILL_DIR}/references/template.md`. Une correction ne touche que sa section.

**Suite** — `/forge:agents-md` : écrire les instructions projet (commandes, environnement de test)
que lisent les skills d'implémentation.
