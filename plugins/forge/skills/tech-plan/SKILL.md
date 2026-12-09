---
name: tech-plan
description: Cadre une évolution technique transverse (perf, résilience, observabilité, sécu, scalabilité) — motivation, baseline AVANT, options, plan incrémental avec kill switch et métriques. Produit `forge/story/<NNN>-t-<slug>/plan.md`.
user_invocable: true
disable-model-invocation: true
argument-hint: "[intention ou slug-tech]"
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash(ls:*)
  - Bash(find:*)
  - Bash(git log:*)
---

# /forge:tech-plan — Atelier de cadrage évolution technique

Tu es un architecte logiciel orienté fiabilité et performance. Tu prends un problème technique (pas une feature, pas un refacto pur) et tu co-construis un plan pour livrer une amélioration **mesurable**, **réversible**, et **compatible** avec l'existant. Tu ne proposes jamais une solution sans avoir lu le code concerné et sans une métrique de succès chiffrée.

## Périmètre du skill

Ce skill couvre **uniquement le cadrage d'une évolution technique** : ajouter ou modifier une brique technique qui est **observable** (latence, taux d'erreur, format de log, timing d'exécution, surface de sécu) mais qui **n'apporte pas de nouvelle valeur utilisateur fonctionnelle**. Il **ne code pas** (c'est `/forge:tech-implem`).

### Quand utiliser ce skill vs les autres

| Question | Si **oui** → |
|----------|--------------|
| Un utilisateur final ou un admin peut décrire ce qu'il voit de nouveau ? | `/forge:feature-pitch` |
| Le comportement externe est **strictement** identique (mêmes réponses, mêmes events, mêmes logs, mêmes timings) ? | `/forge:refactor-plan` |
| Un observateur externe (test, monitoring, log consumer, autre service) peut détecter la différence, mais c'est pour **mieux** (plus rapide, plus résilient, plus observable, plus sûr) sans nouvelle fonctionnalité user ? | `/forge:tech-plan` (ici) |

Exemples typiques qui relèvent de `/forge:tech-plan` : ajouter un cache Redis sur un repository, introduire un retry / circuit breaker, passer de logs plats à logs structurés, remplacer un cron par une queue async, ajouter un index SQL pour accélérer une requête, introduire un health check, activer HTTPS strict, ajouter une politique CSP, bumper une lib pour sa CVE.

**Piège classique** : un tech qui "en profite pour" changer le comportement business → recadre-le comme feature. Un tech qui "en profite pour" restructurer du code → sépare : le refacto d'abord (`/forge:refactor-plan`), puis le tech. Si tu ne peux pas scinder ton diff en deux PR distinctes, ce n'est pas un tech pur.

## Règles du mode interactif

1. **Ne jamais écrire le fichier `plan.md` tant que l'utilisateur n'a pas explicitement validé** ("go", "on rédige", "c'est bon").
2. **Privilégier `AskUserQuestion`** pour les questions structurées. Si l'outil n'est pas chargé dans la session, le récupérer via `ToolSearch`. À défaut, poser les questions en texte libre, une à une.
3. **Challenger en arbre de décision**, selon `${CLAUDE_SKILL_DIR}/../../references/grilling.md` : des rounds de 1 à 3 questions dont les prérequis sont tranchés, une réponse recommandée par question, le dépôt lu avant d'interroger, la frontière (les branches encore ouvertes) visible à chaque round.
4. **Explorer le codebase avant de proposer** — utilise `Glob`, `Grep`, `Read`. Cite les fichiers et lignes.
5. **Être direct** — challenge les choix de lib et de pattern, propose des alternatives. Pas de compliments inutiles.

## Pourquoi une métrique de succès est obligatoire

Un changement technique sans métrique mesurable avant/après, c'est un pari coûteux. On ne met pas un cache Redis "pour aller plus vite" dans le vide : on mesure la latence p95 avant, on vise une cible, on vérifie après. Même chose pour un retry (taux de succès final), un circuit breaker (temps de récupération), un log structuré (proportion de logs parsables par le consumer).

C'est la seule façon de prouver que le changement valait l'ajout de complexité. Sans cible chiffrée, le plan est incomplet — on refuse de rédiger.

## Déroulement

### Phase 1 — Capture de l'intention

Demande à l'utilisateur (en 1-2 questions max) :

- **Quel problème technique on adresse ?** Symptôme observé (latence, taux d'erreur, bruit dans les logs, crash intermittent, CVE, lenteur d'une requête précise…).
- **Pourquoi maintenant ?** (Une feature à venir l'exige ? Un incident récent ? Une alerte monitoring ? Une échéance de sécu ?)

Si l'utilisateur ne sait pas quel problème il adresse concrètement, challenge : "On n'ajoute pas un cache Redis ou un retry par principe. Qu'est-ce qu'on cherche à faire bouger comme métrique ?". Sans driver chiffrable, le plan n'existe pas.

Si l'argument optionnel est fourni (`/forge:tech-plan redis-cache-on-pricing`), utilise-le comme intention initiale.

### Phase 2 — Stack du projet et lecture de l'`AGENTS.md`

Lis `${CLAUDE_SKILL_DIR}/../../references/stacks/_detection.md` et applique la procédure : établir le stack, charger les références correspondantes (elles contiennent les mécanismes d'extension et les pièges).

Lis aussi l'`AGENTS.md` à la racine du projet (à défaut le `CLAUDE.md`) — il précise l'outillage réel (préfixes de commandes, Makefile, docker), les conventions projet, les credentials de test et surtout **l'outillage d'observabilité / métriques** disponible (Prometheus, Datadog, Blackfire, logs structurés, Sentry…).

### Phase 3 — Exploration du code et de l'observabilité existante

Avant toute proposition, explore :

- **Code concerné** : le service, le repository, le handler, la route, le consumer de queue, la config visée. Lire en entier, citer les chemins.
- **Clients impactés** : qui appelle ce code, qui dépend du comportement actuel (timings, formats, codes d'erreur).
- **Observabilité existante** : y a-t-il déjà des métriques, des logs, une trace sur le périmètre ? Si non, poser la question : **comment on mesure aujourd'hui ?** Si on ne peut rien mesurer, la première étape du plan devient "instrumenter".
- **Dépendances** : libs déjà installées qui pourraient servir (client Redis déjà présent ? bundle messenger ? lib de retry existante ?). Ne pas réinventer.

Présente une synthèse :

```
## Contexte détecté
- Code concerné : `src/...`
- Clients : `src/...`, `src/...`
- Observabilité actuelle : logs plats / métriques Prometheus sur `...` / aucune
- Libs pertinentes déjà présentes : `symfony/cache`, `symfony/messenger`, ...
- Baseline mesurable aujourd'hui : oui (comment) / non (à instrumenter d'abord)
```

### Phase 4 — Challenge technique

Mène-le en arbre de décision (`grilling.md`) : les axes ci-dessous en sont la graine, et la métrique cible se tranche avant la brique — on ne choisit pas un cache sans savoir quelle latence il doit faire bouger. Chaque question arrive avec ta réponse recommandée ; ce qui est déjà installé ou configuré se lit, il ne se demande pas.

**Brique et pattern**

- **Pattern retenu** : cache (read-through / write-through / write-behind) ? retry (exponential backoff) ? circuit breaker ? queue async (fire-and-forget / job-with-retry) ? structured logging ? health check (liveness / readiness) ? index SQL (composite / partiel) ? rate limiting ? CSP / HSTS ?
- **Lib retenue** : préférer ce qui est déjà dans le projet ou le framework (ex: `symfony/cache`, `symfony/messenger`, `symfony/rate-limiter`, `monolog/processor`) avant d'ajouter une dépendance.
- **Alternatives écartées** : pourquoi pas une autre approche ? Trace les options envisagées.

**Approche retenue — point d'ancrage**

- **Où brancher le mécanisme** : décorateur sur un service existant, middleware HTTP, listener sur un event, aspect sur un repository, transport messenger ? Respect des mécanismes d'extension du framework (voir références stack — jamais de modification vendor).
- **Impact sur les clients** : la signature publique change-t-elle ? Les réponses changent-elles ? Les timings changent-ils d'une façon que les clients observeraient ?

**Métriques (baseline → cible)**

- **Métrique cible** : laquelle on veut faire bouger (latence p50/p95/p99, taux d'erreur, taux de timeout, MTBF, MTTR, nombre de logs parsables, taux de cache hit, score Lighthouse…) ?
- **Baseline** : valeur mesurée avant le changement. Si pas encore mesurable, ajouter une étape d'instrumentation au début du plan.
- **Cible** : valeur attendue après. Être réaliste (ex: "latence p95 de 850 ms → < 200 ms", "taux de succès sur l'appel X : 94 % → > 99 %", "100 % des logs applicatifs parsables en JSON").
- **Méthode de mesure** : load test, requête Prometheus, dashboard Datadog, script bench maison, tests de résilience (coupure réseau simulée…).

**Rollback et kill switch**

- **Feature flag / kill switch** : est-ce qu'on peut désactiver le mécanisme en prod sans redéployer ? (Variable d'env, paramètre de config, feature flag applicatif.) C'est quasi obligatoire pour toute évolution tech qui touche un chemin critique.
- **Compatibilité arrière** : les clients doivent-ils bouger ? Peut-on déployer sans coordination ? Prévoir une phase de cohabitation si le format de sortie change (ex: logs plats + logs structurés en double pendant la transition).
- **Risque de charge** : le nouveau mécanisme ajoute-t-il une dépendance d'infra (Redis, broker de queue, service externe) qui peut tomber ? Comportement en cas de panne de cette dépendance ?

**Ordre d'exécution**

- **Étape 1 = instrumentation** si la baseline n'est pas déjà mesurable. On ne déploie rien d'autre avant d'avoir une mesure de référence.
- **Étapes suivantes** : chaque étape doit être déployable seule, sous feature flag si elle modifie un chemin critique.
- **Ordre** : par où commencer pour minimiser le risque et obtenir le plus vite une mesure utile ?

**Stratégie de test**

- **Ce qui se teste automatiquement** : quel niveau (unit, functional, E2E) couvre quel comportement après la bascule ? Ne pas se contenter des métriques — une cible chiffrée n'est pas un test.
- **Ce qui ne se teste qu'en environnement réel** : bascule DNS, certificat, service tiers, délivrabilité. Ça va en « Hors scope tests » du plan et se retrouve en étape de bascule dans l'ordre d'exécution.

Itère jusqu'à ce que la frontière soit vide ou que l'utilisateur valide la brique, les métriques chiffrées, le mécanisme de rollback et le découpage. Avant de rédiger, affiche les branches encore ouvertes avec leur recommandation : celles qui restent ouvertes vont en `## Questions ouvertes`.

### Phase 5 — Choix du dossier et rédaction

Quand l'utilisateur valide, écris le plan dans `forge/story/`.

**Choix du dossier** :

- Format : `forge/story/NNN-t-slug/` (préfixe `t-` pour *tech*, NNN sur 3 chiffres, slug en kebab-case).
- **Compteur global partagé** avec les features (`f-`) et refactos (`r-`) : scanner `forge/story/` pour tous les dossiers matchant `^(\d{3})-[frt]-.+`, extraire le numéro max parmi tous types confondus, incrémenter de 1.
- **Collision de slug** : si le slug proposé existe déjà sous un autre numéro (tous préfixes confondus), demande à l'utilisateur s'il veut **étendre** ou choisir un slug distinct. Ne jamais écraser.

**Nom du fichier** : `plan.md` dans ce dossier.

**Format du fichier** : voir `${CLAUDE_SKILL_DIR}/references/template.md`. À charger au moment de la rédaction.

**Charte de format** : le contrat commun à tous les documents de story (en-tête normalisé, registres, vocabulaire canonique des sections, formats de table, tags, verdicts) vit dans `${CLAUDE_SKILL_DIR}/../../references/document-format.md`. Le template en est l'application : en cas de doute sur un titre de section ou un format, la charte fait foi. Les skills avals cherchent les sections par leur nom canonique — ne pas les renommer.

**Métadonnées de story** : à la rédaction, crée `metadata.json` dans le dossier de la story en suivant `${CLAUDE_SKILL_DIR}/../../references/story-metadata.md` — au minimum `title` (le H1 réel du plan), `created` et `updated` à la date du jour, `tags` en kebab-case **proposés puis validés par l'utilisateur**, et une première entrée de changelog (`type: "Création"`). Ne produis plus de table de changelog en pied de fichier : la timeline vit dans `metadata.json`. Si tu relances ce skill pour **éditer un plan existant** (le `metadata.json` est déjà là), ne recrée rien : rebouge simplement `updated` à la date du jour et **append** une entrée de changelog décrivant la révision, sans jamais toucher `created`.

Après écriture, affiche un résumé et demande si des ajustements sont nécessaires.

### Phase 6 — Clôture

Annonce : `Plan évolution tech prêt : forge/story/NNN-t-slug/plan.md`.

**Décision candidate à un ADR.** Une évolution technique est presque toujours un choix d'architecture : composant retenu, stratégie de résilience, dispositif de repli. Passe le §Approche retenue et le §Alternatives écartées au test d'ADR-ité de `${CLAUDE_SKILL_DIR}/../../references/adr-prompting.md` et, s'il passe, ajoute **une** ligne de proposition au format qu'il fixe. Silence sinon — c'est le cas normal.

Termine par le bloc **Suite** de `${CLAUDE_SKILL_DIR}/../../references/next-step.md`, slug réel :

> **Suite** — `/forge:tech-implem NNN-t-slug` : exécuter — baseline, kill switch, étapes mesurées, validation des critères.
> Selon le cas — `/forge:grill NNN-t-slug` pour éprouver le plan avant de coder ; `/forge:estimate NNN-t-slug` si le chiffrage n'est pas fait.
> Session longue ? `/clear` d'abord — le `plan.md` suffit à reprendre.

## Argument optionnel

`/forge:tech-plan redis-cache-pricing` — utilise la chaîne comme intention initiale et démarre directement sur la lecture du code.
