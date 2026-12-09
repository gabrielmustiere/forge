---
name: help
description: Quelle commande forge taper maintenant ? Table « ta situation → la commande », puis le sommaire du workflow — quatre phases, trois tracks (feature, refacto, tech) et leurs artifacts. Pour qui ne sait pas par où commencer.
user_invocable: true
disable-model-invocation: true
model: haiku
effort: low
allowed-tools:
  - Read
  - Glob
---

# /forge:help — Guide du workflow de développement

Affiche cette première section **en tête**, telle quelle : c'est elle que cherche la plupart des
gens qui tapent `/forge:help`. Le reste est la carte détaillée.

## Quelle commande maintenant ?

| Ta situation | Tape |
|---|---|
| Tu reprends un projet et ne sais plus où tu en es | `/forge:status` — il lit tes stories et l'état du dépôt, et nomme **une** commande |
| Tu viens de finir une étape | rien à chercher : la dernière ligne **Suite** de l'étape donne la commande exacte, prête à copier |
| Projet neuf, `forge/` n'existe pas | `/forge:vision`, puis `/forge:product-backlog` |
| Code existant, premier passage de forge | `/forge:stack`, puis `/forge:agents-md` |
| Un besoin clair | `/forge:feature-pitch <besoin>` · `/forge:refactor-plan <intention>` · `/forge:tech-plan <intention>` — voir [Choisir son track](#choisir-son-track) |
| Un besoin encore flou | `/forge:feature-interview <besoin en vrac>` |
| Un petit correctif (moins de 3 fichiers) | coder, puis `/forge:review` et `/forge:commit` |

**Toujours le préfixe `forge:`.** `/forge:review`, jamais `/review` : sans préfixe, `/help`, <!-- contre-exemple -->
`/status` et `/review` lancent les commandes natives de Claude Code, pas celles de forge. <!-- contre-exemple -->

**Le chemin d'une feature, de bout en bout** :
`/forge:feature-pitch` → `/forge:feature-plan` → `/forge:feature-implem` → `/forge:review` →
`/forge:sync` → `/forge:commit` (→ `/forge:release` quand tu publies une version).

## Schéma global du pipeline

```
                       PHASE 0 — POSER LE DÉCOR (une fois par projet, ou pivot)
                       ┌────────┐
                       │ vision │──▶ forge/vision.md (problème, audience, valeur,
                       └────────┘    North Star, principes, anti-objectifs)
                                     Lu par product-backlog puis feature-pitch.
                       ┌────────────────┐
                       │ product-backlog│──▶ forge/product-backlog.md (domaines, capacités,
                       └────────────────┘    parcours, règles transverses, backlog priorisé MVP/V2/V3)
                                           Lu par feature-pitch pour situer chaque feature.
                       ┌───────┐
                       │ stack │──▶ forge/stack.md (langages, backend, frontend, données,
                       └───────┘    ops, CI — chaque techno prouvée par un fichier source)
                                    Lu par feature-implem/refactor-implem/tech-implem/review.
                       ┌───────────┐
                       │ agents-md │──▶ AGENTS.md à la racine + CLAUDE.md pont (nature, stack,
                       └───────────┘    commandes, conventions — chaque ligne prouvée par fichier)
                                        Lu par toutes les skills : commandes QA, conventions projet.

     PHASES 1 À 3 — CADRER, IMPLÉMENTER, CLÔTURER : une story emprunte UN SEUL des trois tracks.
     La phase dit quand ; le track dit avec quelles skills. Dans chaque track ci-dessous :
     les plans = phase 1, l'implem = phase 2, review → sync → commit = phase 3.
     La phase 3 se ferme, quand on publie une version, par release (voir sous les tracks).

                        TRACK FEATURE (valeur utilisateur, structurante)
 (optionnel : besoin flou)
 ┌───────────────────┐
 │ feature-interview │┄┐
 └─────────┬─────────┘ ┊ brief.md
           ▼           ▼
 ┌───────────────┐   ┌──────────────┐   ┌────────────────┐   ┌────────┐   ┌──────┐   ┌────────┐
 │ feature-pitch │──▶│ feature-plan │──▶│ feature-implem │──▶│ review │──▶│ sync │──▶│ commit │
 └───────┬───────┘   └───────┬──────┘   └────────┬───────┘   └────┬───┘   └───┬──┘   └────┬───┘
         │                   │                   │                │           │           │
     pitch.md             plan.md         code+migrations     verdict      doc sync    commit
                                          +nouveaux tests   (review.md   +report.md    +push
                                                            si ouvert)
                                                     (optionnel, entre sync et commit)
                                                         ┌──────────┐
                                                sync ┄┄▶ │ user-doc │ ┄┄▶ commit
                                                         └─────┬────┘
                                                               ▼
                                           documentation/ : tutoriel, guides, référence,
                                           explications (Diataxis) + captures, tous les cas

                    TRACK REFACTO (comportement figé, code restructuré)
 ┌───────────────┐   ┌─────────────────┐   ┌────────┐   ┌──────┐   ┌────────┐
 │ refactor-plan │──▶│ refactor-implem │──▶│ review │──▶│ sync │──▶│ commit │
 └───────┬───────┘   └────────┬────────┘   └────┬───┘   └───┬──┘   └────┬───┘
         │                    │                 │           │           │
      plan.md           verrou tests         verdict     doc sync    commit
                          + étapes                      +report.md    +push
                        incrémentales

               TRACK TECH (perf, résilience, observabilité, sécu — non user-facing)
 ┌───────────┐   ┌─────────────┐   ┌────────┐   ┌──────┐   ┌────────┐
 │ tech-plan │──▶│ tech-implem │──▶│ review │──▶│ sync │──▶│ commit │
 └─────┬─────┘   └──────┬──────┘   └────┬───┘   └───┬──┘   └────┬───┘
       │                │               │           │           │
    plan.md         baseline         verdict     doc sync    commit
                  + kill switch                 +report.md    +push
                + étapes mesurées

                 FIN DE PHASE 3 (optionnel, pas à chaque story : quand on publie)
 ┌────────┐   ┌─────────┐
 │ commit │┄┄▶│ release │──▶ vX.Y.Z + CHANGELOG.md + tag annoté + GitHub release
 └────────┘   └─────────┘    (après un ou plusieurs commits de stories livrées)

                       UTILITAIRES (hors pipeline, à la demande)
 ┌─────────────────┐    ┌─────┐    ┌──────┐
 │  test-scenario  │    │ adr │    │ help │  ← tu y es
 └─────────────────┘    └──┬──┘    └──────┘
 Playwright MCP live       │       ce sommaire
                           ▼
                  forge/adr/NNNN-slug.md
                  (depuis pitch/plan/review/report
                   ou topic libre)

 ┌──────────────┐    ┌──────────┐
 │  doc-feature │    │ estimate │
 └──────┬───────┘    └────┬─────┘
        │                 │
        ▼                 ▼
 forge/feature-map/   estimate.md
 NNN-slug/overview.md (temps facturable
 (rétro-doc à partir   tout compris, en
  du code livré)       heures : réf. + IA)

 ┌────────┐
 │ status │  point de situation à la reprise : stories en cours, étape
 └────────┘  atteinte, état du dépôt, par quoi reprendre
             (lecture seule — n'écrit aucun fichier)

 ┌───────┐
 │ grill │  passe au gril une idée, une décision ou un pitch/plan existant :
 └───────┘  arbre de décision, une réponse recommandée par question
            (n'écrit aucun fichier — rend une synthèse et nomme qui l'intègre)
```

**Comment les ateliers te challengent.** `/forge:feature-pitch`, les trois plans, `/forge:vision` et `/forge:adr` ne déroulent pas une checklist : ils remontent l'**arbre des décisions**. Chaque round ne pose que les questions dont les prérequis sont tranchés, chacune arrive avec **leur réponse recommandée** (tu valides ou tu contestes, tu n'as pas à tout formuler), ce que le code dit déjà est lu plutôt que demandé, et une ligne d'état te montre les branches encore ouvertes. Tu peux dire « on rédige » à tout moment : les branches que tu laisses ouvertes partent en `## Questions ouvertes`, avec leur recommandation.

Règle d'or : ne jamais passer à l'étape suivante sans validation explicite du user ("ok", "go", "validé", "c", etc.).

## Convention dossiers `forge/story/`

Tous les artifacts vivent dans `forge/story/` à plat, **numérotés globalement** puis taggés par type. Format : `NNN-<f|r|t>-<slug>`. Le numéro vient en premier pour que le tri lexicographique de `ls` corresponde à l'ordre chronologique.

| Tag    | Type              | Doc d'intention              | Exemple                             |
|--------|-------------------|------------------------------|-------------------------------------|
| `f`    | Feature           | `pitch.md` + `plan.md`       | `forge/story/042-f-checkout-express/` |
| `r`    | Refacto           | `plan.md`                    | `forge/story/043-r-extract-pricing/`  |
| `t`    | Évolution tech    | `plan.md`                    | `forge/story/044-t-redis-cache/`      |

Tous les tracks produisent un `plan.md` (cadrage technique exécutable). Le track feature a en amont un `pitch.md` (cadrage fonctionnel) qui formalise le problème utilisateur avant le plan.

Les numéros s'incrémentent globalement (042-f → 043-r → 044-t → 045-f…), ce qui permet de lire la timeline d'évolution du projet en listant simplement `forge/story/`.

**Un format commun à tous les documents** : `brief.md`, `pitch.md`, `plan.md`, `review.md`, `report.md` et `estimate.md` partagent un contrat de format unique (`references/document-format.md`). Chaque document sert **un seul but**, dans **un seul registre** — annoncé dans son en-tête : le brief et le pitch sont **fonctionnels** (aucun nom de classe, de service ou de framework), les plans et la review sont **techniques**, le report est **factuel**, l'estimation est **économique**. Les documents de décision (review, report, estimation) ouvrent sur leur `## Synthèse` : on doit pouvoir ne lire qu'elle. Les trois plans partagent le même squelette de sections, quel que soit le track — leurs spécificités (caractérisation d'un refacto, kill switch d'un tech) sont des sections additionnelles. La timeline, elle, ne vit dans aucun `.md` : elle est dans le `metadata.json` de la story. Et rien ne se recopie d'un document à l'autre : `review.md` n'est conservé que si un point reste ouvert, `report.md` ne garde que les écarts, la dette et les leçons — le périmètre livré et les critères cochés vivent dans le plan et le pitch réalignés.

## Les deux axes : phases et tracks

Le pipeline se lit sur deux axes qu'il ne faut pas confondre :

- **La phase dit *quand*.** Quatre phases, dans l'ordre : **0** poser le décor (une fois par projet), puis **1** cadrer, **2** implémenter, **3** clôturer — traversées par chaque story.
- **Le track dit *avec quelles skills*.** À phase égale, une feature, un refacto et une évolution technique n'appellent pas les mêmes skills. Le track se choisit à l'entrée de la phase 1 et ne change pas les phases traversées : la phase 3 est identique pour les trois.

## Phase 0 — Poser le décor

Avant le premier track, en tout début de projet (ou lors d'un pivot), poser le décor **une fois pour toutes** : pourquoi ce produit existe, ce qu'on va construire, sur quoi on marche, et comment on travaille dans ce dépôt. Les trois documents de `forge/` sont **vivants** (4 modes : Création / Enrichir / Éditer / Pivot, avec changelog) et vivent à la racine de `forge/`, pas dans une story. L'`AGENTS.md`, lui, vit à la racine du dépôt (modes Création / Migration / Mise à jour).

| Skill              | Rôle                                                                                                | Produit                   |
|--------------------|-----------------------------------------------------------------------------------------------------|---------------------------|
| `/forge:vision`          | Atelier challengeur sur problème, audience, valeur, North Star, principes, anti-objectifs            | `forge/vision.md`          |
| `/forge:product-backlog` | Atelier fonctionnel : domaines → capacités → parcours → règles transverses → backlog MVP/V2/V3       | `forge/product-backlog.md` |
| `/forge:stack`           | Scanne tous les manifestes (langages, backend, frontend, données, ops, CI), interroge pour combler les trous, prouve chaque techno par un fichier source | `forge/stack.md` |
| `/forge:agents-md`       | Analyse le codebase (nature, stack, architecture, commandes, conventions), chaque ligne prouvée par un fichier — aucune commande inventée ; migre un `CLAUDE.md` existant | `AGENTS.md` + `CLAUDE.md` pont |

**Vision** — pourquoi ce produit existe, pour qui, quelle valeur il crée, comment on mesure le succès, et ce qu'on refuse explicitement de faire. Lue par `/forge:product-backlog` puis par `/forge:feature-pitch` à chaque nouvelle feature pour challenger l'alignement (problème adressé, audience, principes, impact North Star). Pas de lancement à chaque feature : c'est un document fondateur, révisé seulement lors d'un pivot.

**Product-backlog** — le pont entre la stratégie (vision) et le cadrage feature par feature : carte des capacités fonctionnelles + backlog priorisé de features candidates. On le révise quand le périmètre évolue (nouvelle capacité, repriorisation, pivot). `/forge:feature-pitch` le lit pour reprendre le pitch initial d'une ligne de backlog, ses capacités couvertes et ses dépendances. **Facultatif** (on peut aller direct vision → feature-pitch), mais recommandé dès qu'on a plus de 3-4 features pressenties.

**Stack** — sur quoi on marche, avant de cadrer la moindre évolution. Indispensable sur un legacy non documenté, utile sur un projet neuf dès que la stack se stabilise. Lu **en priorité par les skills techniques** (`/forge:feature-plan`, `/forge:refactor-plan`, `/forge:tech-plan`, `/forge:review`) pour décider sur des bases factuelles. Il **constate** l'existant — il ne justifie pas un choix (c'est le rôle d'`/forge:adr`) ni ne décide d'une évolution (`/forge:tech-plan`).

`forge/stack.md` est un document **vivant** (mêmes 4 modes que vision/backlog : Création / Enrichir / Éditer / Pivot, avec changelog). Il est lu **en priorité par les tracks techniques** (`/forge:feature-plan`, `/forge:refactor-plan`, `/forge:tech-plan`, `/forge:review`) pour décider sur des bases factuelles. Il constate l'existant — il ne justifie pas un choix (c'est le rôle d'`/forge:adr`) ni ne décide d'une évolution (`/forge:tech-plan`).

**AGENTS.md** — comment on travaille dans ce dépôt : commandes de build, de test et de QA, conventions, architecture. C'est là que les skills d'implémentation lisent les commandes exactes au lieu de les deviner, et il sert aussi aux autres agents (Codex, Cursor…) ; le `CLAUDE.md` est réduit à un pont `@AGENTS.md` plus le spécifique Claude Code. À lancer **après `/forge:stack` et `/forge:vision`** s'ils existent : il les réutilise. Les règles qui ne concernent qu'une zone du code en sortent ensuite vers `.claude/rules/` via `/forge:rules`.

## Choisir son track

| Question | Si **oui** → |
|----------|--------------|
| Un utilisateur final ou un admin peut décrire ce qu'il voit de nouveau ? | **Feature** (`f-`) |
| Le comportement externe reste **strictement** identique (mêmes réponses, events, logs, timings) et on restructure juste le code ? | **Refacto** (`r-`) |
| Un observateur externe (test, monitoring, log consumer, autre service) peut détecter la différence, mais c'est pour **mieux** (plus rapide, plus résilient, plus observable, plus sûr) sans nouvelle valeur user ? | **Tech** (`t-`) |
| Moins de 3 fichiers, pas de migration, pas d'impact transverse ? | **Fast** |

**Piège** : un changement qui mélange les catégories. Règle : si tu ne peux pas scinder ton diff en commits distincts (le refacto pur, puis l'ajout de la brique tech, puis la feature qui s'en sert), tu as probablement mélangé deux tracks. Sépare.

## Track feature — Valeur utilisateur

Pour tout changement qui introduit une nouvelle fonctionnalité ou modifie un comportement observable par l'utilisateur.

| Phase | Skill                | Rôle                                                                             | Produit                            |
|-------|----------------------|----------------------------------------------------------------------------------|------------------------------------|
| 1     | `/forge:feature-interview` | *(optionnel)* Découvrir un besoin flou par interview avant de pouvoir le pitcher | `forge/story/NNN-f-slug/brief.md`   |
| 1     | `/forge:feature-pitch`     | Cadrer et challenger une fonctionnalité (lit le `brief.md` amont s'il existe)    | `forge/story/NNN-f-slug/pitch.md`   |
| 1     | `/forge:feature-plan`      | Concevoir la solution technique à partir du pitch                                | `forge/story/NNN-f-slug/plan.md`    |
| 2     | `/forge:feature-implem`    | Implémenter sous-tâche par sous-tâche avec QA continue                           | Code + migrations + tests          |
| 3     | `/forge:review`            | Code review (sécu, perf, qualité, conformité plan)                               | Verdict ; `review.md` si un point reste ouvert |
| 3     | `/forge:sync`              | Relever les écarts, réaligner pitch et plan, cocher les critères, consigner      | `pitch.md` + `plan.md` réalignés, `report.md` |
| 3     | `/forge:user-doc`          | *(optionnel)* Documenter la feature livrée pour ses utilisateurs : pages Diataxis, captures prises dans l'app, tous les cas couverts | `documentation/` |
| 3     | `/forge:commit`            | En dernier : embarque code + report + docs réalignées (+ documentation), Conventional Commits + push | Commit                           |

## Track refacto — Comportement figé, code restructuré

Pour restructurer du code sans toucher au comportement externe (dette, couplage, préparer une feature à venir, extraire un service, décomposer une god class…).

**Principe** : comportement externe strictement préservé, verrou tests de caractérisation AVANT de toucher, exécution incrémentale réversible.

| Phase | Skill             | Rôle                                                              | Produit                           |
|-------|-------------------|-------------------------------------------------------------------|-----------------------------------|
| 1     | `/forge:refactor-plan`  | Cadrer un refacto (motivation, cible, caractérisation, étapes)   | `forge/story/NNN-r-slug/plan.md`   |
| 2     | `/forge:refactor-implem`| Exécuter : verrou tests puis étapes incrémentales, non-régression | Code restructuré + tests          |
| 3     | `/forge:review`         | Code review focus non-régression                                  | Verdict ; `review.md` si un point reste ouvert |
| 3     | `/forge:sync`           | Relever les écarts, réaligner le plan, consigner                  | `plan.md` réaligné, `report.md`   |
| 3     | `/forge:commit`         | En dernier : embarque tout, souvent un commit par étape           | Commits                           |

## Track tech — Perf, résilience, observabilité, sécu (non user-facing)

Pour ajouter ou modifier une brique technique observable (latence, taux d'erreur, format de log, timing) qui n'apporte pas de nouvelle valeur utilisateur fonctionnelle : cache, retry, circuit breaker, queue async, logs structurés, index SQL, health check, CSP, bump de CVE…

**Principe** : métrique cible chiffrée obligatoire, baseline mesurée AVANT toute modif, kill switch activable, étapes incrémentales avec mesure après chaque.

| Phase | Skill          | Rôle                                                               | Produit                           |
|-------|----------------|--------------------------------------------------------------------|-----------------------------------|
| 1     | `/forge:tech-plan`   | Cadrer l'évolution (problème, brique, métriques cibles, rollback) | `forge/story/NNN-t-slug/plan.md`   |
| 2     | `/forge:tech-implem` | Exécuter : baseline, kill switch, étapes mesurées, validation      | Code + config + observabilité     |
| 3     | `/forge:review`      | Code review (kill switch, compatibilité, non-régression)          | Verdict ; `review.md` si un point reste ouvert |
| 3     | `/forge:sync`        | Écarts, métriques atteintes ou non, plan réaligné, consigner       | `plan.md` réaligné, `report.md`   |
| 3     | `/forge:commit`      | En dernier : embarque code + report + docs réalignées, + push      | Commits                           |

## Track fast — Bugfixes et petits changements

**Conditions (toutes requises)** :

- Moins de 3 fichiers modifiés
- Pas de changement de schéma (migration) ni de nouveau service/entité
- Pas d'impact transverse (multi-channel, multi-thème, API publique…)

**Processus** :

```
coder → QA du stack → tests ciblés → /forge:review (optionnel) → /forge:commit
```

En cas de doute → partir sur le track approprié (feature, refacto ou tech). Il est toujours possible de basculer du structurant vers le fast si l'analyse révèle que c'est trivial.

## Phase 3 — Clôturer (`/forge:review`, `/forge:sync`, `/forge:commit`, puis `/forge:release`)

Les trois tracks (feature, refacto, tech) partagent les mêmes étapes de clôture après l'implémentation, **dans cet ordre**. Ce sont des skills communs : seuls le contenu et le ton des artifacts changent selon le track. Le `/forge:commit` vient **en dernier** pour la story : review et sync travaillent sur le diff du working tree (non committé), puis le commit embarque d'un coup le code, le `report.md` et les documents réalignés. `/forge:release` ferme la phase quand on publie une version — pas à chaque story.

### `/forge:review` — Juger le diff
Cherche ce qui doit bloquer le commit : faille, bug, régression, migration risquée, dérive non justifiée par rapport au plan. Les findings se corrigent dans la passe. `review.md` n'est **conservé que si un point reste ouvert** (finding non coché, réserve arbitrée, vérification « hors review » avant déploiement) : un fichier tout coché au verdict positif ne dit rien qu'un commit ne dise déjà. La trace de la revue — statut, findings corrigés — vit dans le `metadata.json`.

### `/forge:sync` — Clôture documentaire
Une seule passe, le diff lu une fois :

1. **Relève les écarts** entre l'intention (`pitch.md`/`plan.md`) et le code livré — écarts volontaires, non livré, ajouts non prévus. Le *pourquoi* de chaque écart, il le prend là où il est né : checkpoints de l'implem, entrée `Implémentation` et `Review` du `metadata.json`, findings de la review. Il ne pose de question que si un élément prévu n'est pas livré et que rien ne dit s'il est abandonné, reporté ou oublié.
2. **Réaligne** la doc d'intention pour qu'elle **se lise comme si elle avait été écrite correctement dès le départ** (modèle ajusté, route renommée, étape rajoutée…), et **coche les critères en place** : critères d'acceptation dans le pitch, critères de sortie dans le plan. Une **phase finale** propage aux **documents de phase 0** quand ils existent (modes Enrichir/Éditer) : `stack.md` gagne une dépendance détectée dans le diff, `product-backlog.md` marque l'état de la feature, `vision.md` **évolue avec le produit** — elle suit les features, elle ne les bloque pas ; seule une divergence stratégique large est renvoyée vers `/forge:vision` en mode Pivot. Si `glossaire.md` existe, il reprend les libellés visibles que la story a ajoutés, renommés ou retirés, selon la passe que `/forge:glossary` définit.
3. **Consigne** dans `report.md` ce qui n'a aucune autre place : les écarts et où ils ont été réalignés, ce qui n'est pas livré, la dette, les leçons. Rien n'y est recopié — le périmètre livré, c'est le plan réaligné ; les critères, ils sont cochés dans le pitch. Pas de report du tout si la story est conforme et sans dette.

**Autonome** : il déduit la story du working tree, tranche seul (réaligner / laisser / escalader), applique, puis rend un compte rendu avant/après relisible d'un `git diff` — rien n'étant encore commité. `--ask` restaure le mode pas-à-pas. En clôture, il **propose** un ADR quand un écart est une décision d'architecture, et `/forge:rules` quand une leçon mérite d'être chargée la prochaine fois qu'on touche la zone.

### `/forge:commit` — Construire et pousser les commits
**Dernière étape** : une fois review et sync passés, lit le diff git, regroupe les changements en lots cohérents, propose des messages au format **Conventional Commits en français** (`feat(scope): …`, `fix(scope): …`, `refactor(scope): …`, etc.), demande validation, commit et push. Le commit embarque ainsi le code, le `report.md`, les docs réalignées et la **livraison** (le `delivery` du `metadata.json`, écrit avant le commit) en une fois : jamais de commit de métadonnées après coup. Si une release suit, `/forge:commit --no-push`. Sur un track refacto, on a souvent **un commit par étape** pour préserver la réversibilité.

### `/forge:release` — Publier une version (optionnel)
**Pas à chaque story** : quand une ou plusieurs stories commitées méritent d'être publiées. Détermine le bump SemVer (major/minor/patch) depuis les Conventional Commits depuis le dernier tag, met à jour `CHANGELOG.md` (format Keep a Changelog, titre de version, chapitres Fonctionnel / Technique), et le `delivery.release` des stories embarquées **dans le dernier commit, par amend** — pas de commit de release. Le tag annoté `vX.Y.Z` pointe donc sur le commit de la feature, et commit et tag partent ensemble (`git push --atomic`), puis la release GitHub via `gh`. Déroulement idéal : `/forge:commit --no-push` puis `/forge:release`. Commit déjà poussé → la release continue en commit dédié `chore(release)`, sans arrêt. Une seule validation, qui couvre version, CHANGELOG, fichiers touchés, push et release GitHub ; ensuite la commande va au bout. Argument-hint : `[major\|minor\|patch] [--no-push] [--draft] [--pre <suffix>] [--commit]`. `/forge:status` te signale quand des livraisons non taguées s'accumulent.

> **Ne pas confondre `/forge:sync` avec `/forge:doc-feature`** : `/forge:sync` recale un document d'intention récent que tu viens de modifier dans un track structuré. `/forge:doc-feature` (voir Utilitaires) cartographie une feature **ancienne ou jamais passée par le pipeline**, en partant du code livré, sans dossier de track préalable.

### `/forge:user-doc` — Documenter pour les utilisateurs (track feature, optionnel)
Entre `/forge:sync` et `/forge:commit`, sur une story `f-` : transforme la feature livrée en documentation fonctionnelle sous `documentation/`, selon **Diataxis** — une **référence** (registre de tous les cas, messages cités mot pour mot), un **guide pratique** par objectif utilisateur, un **tutoriel** si la feature ouvre un nouveau parcours, une **explication** si un pourquoi conditionne l'usage. L'exhaustivité tient à une **matrice de cas** numérotés (`C01`…), passée catégorie par catégorie et prouvée par le code. Chaque cas est documenté ou exclu avec sa raison. Les **captures** sont prises dans l'app locale (Playwright ou Chrome DevTools MCP) et reproductibles par le moyen du projet, à défaut par un manifeste `captures.yml`. Les pages suivent le **standard forge** de `documentation/` (frontmatter au maximum, dossiers et `ordre`, aucune navigation écrite, statuts `a-relire` / `a-reprendre` / `validee`) : n'importe quel outil de lecture ou de relecture les lit. Chaque page porte un frontmatter de traçabilité (`features`, `stories`, `cases`), et part dans le commit de livraison : `git log --follow` relie la page au code qu'elle décrit. Modes Création / Enrichir (une nouvelle story étend la feature) / Rafraîchir (`--refresh` : l'interface a changé), plus deux entrées hors pipeline : `--theme <dossier>` documente une zone sans story, `--reprendre` réécrit les blocs annotés par la relecture. Un comportement observé qui contredit le pitch n'est pas documenté : il est renvoyé vers `/forge:sync` ou `/forge:feature-implem`.

> **Ne pas confondre `/forge:user-doc` avec `/forge:doc-feature`** : `/forge:user-doc` écrit pour l'**utilisateur du produit** (ce qu'il peut faire, comment, dans quels cas) dans `documentation/`. `/forge:doc-feature` écrit pour le **développeur** (entités, flux, points d'extension) dans `forge/feature-map/`.

## Utilitaires (hors pipeline)

| Skill                | Rôle                                                                                       |
|----------------------|--------------------------------------------------------------------------------------------|
| `/forge:status`            | **Reprendre un projet après une pause** — recense les stories de `forge/story/`, déduit pour chacune l'étape atteinte (des artifacts présents et du `metadata.json`) et sa fraîcheur (active ≤ 7 j / en pause / dormante > 30 j), relève l'état du dépôt (branche, working tree, commits depuis le dernier tag, stash et commits non poussés), vérifie le décor de phase 0, puis conseille **une** reprise en nommant le skill à taper. **Lecture seule stricte** : n'écrit aucun fichier, pas même `metadata.json` — ce n'est pas une passe du pipeline. `/forge:status <slug>` zoome sur une story, `/forge:status --all` inclut les livrées |
| `/forge:grill`             | **Passer une idée au gril** — t'interroge sans relâche sur une idée, une décision ou un document existant (`/forge:grill 047-f-filtres` éprouve son plan) jusqu'à une compréhension partagée : un arbre de décision parcouru round par round, une réponse recommandée à chaque question, le code lu avant de te demander ce qu'il dit déjà. **N'écrit aucun fichier** : rend une synthèse (tranché / lu dans le code / contredit / resté ouvert) et nomme le skill qui l'intégrera. Le moment le plus rentable : entre le plan et l'implémentation, dans une session neuve |
| `/forge:test-scenario`     | Tester un scénario utilisateur via Playwright MCP (navigateur piloté en live)              |
| `/forge:adr`               | Rédiger un Architecture Decision Record (`forge/adr/NNNN-slug.md`) depuis un artifact (pitch, plan, review, report) ou un topic libre — format MADR léger, backlinks et index automatiques. **Tu n'as pas à y penser toi-même** : huit skills du pipeline te le proposent quand la décision le mérite (voir ci-dessous) |
| `/forge:estimate`          | **Chiffrer le temps « tout compris » d'une story à facturer** (feature, refacto, tech) — toutes phases comprises (cadrage, implem, tests, review, doc, release en forfait fixe 30 min), pas seulement le code. Lit `brief.md`/`pitch.md`/`plan.md` selon ce qui existe (plus la matière est riche, plus c'est fiable), chiffre chaque phase justifiée par un signal + une marge d'incertitude, **en heures**, en **deux colonnes** (référence sans IA / temps réel avec assistant IA — l'écart = la marge). Produit `forge/story/NNN-<f\|r\|t>-<slug>/estimate.md`. Du temps, pas de montant. |
| `/forge:doc-feature`       | **Cartographier une feature existante** en lisant le code (entités, flux, routes, services, templates, points d'extension) — stack-agnostique avec détection auto (Sylius, Symfony, autre). Produit `forge/feature-map/NNN-slug/overview.md`. Utile pour onboarder sur un module legacy ou documenter une zone du code jamais passée par le pipeline. À distinguer de `/forge:sync` (qui met à jour une doc d'intention récente). |
| `/forge:glossary`          | **Tenir le glossaire fonctionnel de l'application** — `forge/glossaire.md`, écrit pour qui ne lit pas le code (utilisateurs, nouveaux arrivants, support, direction) : seules les notions qu'on rencontre à l'écran, avec les libellés exacts de l'interface, rangées par thème dans l'ordre de découverte, les calculs expliqués par un exemple chiffré, qui voit quoi selon le rôle, et les menus pour finir. Chaque terme est vérifié dans les templates et traductions ; ce qui est en cours de développement t'est soumis (inclure, « à venir », retirer). En mise à jour, ne retouche que ce qui a changé depuis la date de l'en-tête. Signale les incohérences de vocabulaire sans les corriger. Une fois créé, `/forge:sync` le met à jour à chaque clôture de story ; `/forge:glossary` sert à le créer et à le reprendre en entier |
| `/forge:migrate-forge`     | **Migrer un projet resté sur l'ancien `docs/`** (forge v7 et avant) vers `forge/` — déplace vision, stack, backlog, stories, ADR et feature-maps par `git mv` (historique conservé), réécrit les chemins, propose la correction des références restantes (`AGENTS.md`, règles, CI). Une fois par projet, plan validé avant d'agir, aucun commit. Les autres skills s'arrêtent sur un projet non migré et y renvoient |
| `/forge:help`              | Ce sommaire — pour se rappeler le workflow et les skills disponibles                       |

### Les ADR viennent à toi

Un ADR ne se perd pas au moment où on prend la décision — il se perd au moment où on passe à la suite. C'est pourquoi **huit skills proposent** d'en graver un, chacun au moment où il voit passer une décision d'architecture :

| Quand | Qui propose | Ce qu'il a sous les yeux |
|---|---|---|
| Au cadrage | `/forge:feature-plan`, `/forge:refactor-plan`, `/forge:tech-plan` | §Approche retenue et §Alternatives écartées — le plan a déjà fait le travail d'argumentation |
| À l'exécution | `/forge:feature-implem`, `/forge:refactor-implem`, `/forge:tech-implem` | Un choix tranché **hors plan**, en cours de route : le cas le plus précieux, rien d'autre ne le trace |
| À la clôture | `/forge:review`, `/forge:sync` | Une décision jamais justifiée, un écart d'approche assumé, un réalignement durable |

La proposition tient en **une ligne**, arrive **en clôture**, et n'attend **aucune réponse** : tu lances `/forge:adr` si tu veux, sinon tu continues. Elle n'apparaît que si la décision passe le test d'ADR-ité (structurante · coûteuse à inverser · alternative sérieuse écartée · question du futur lecteur — 3 sur 4 minimum) et qu'aucun ADR ne couvre déjà le sujet. Le silence est le cas normal.

Des plugins complémentaires (ex: `sylius`, `symfony`) peuvent exposer des skills plus tactiques (procédures spécifiques au framework : créer une Resource, diagnostiquer un Twig Hook, etc.). Ils se combinent naturellement avec le workflow via l'auto-découverte de Claude Code.

## Règles framework

Le workflow établit le stack du projet (Symfony, Sylius) et charge les références correspondantes, **bundlées avec le plugin**. Il lit `forge/stack.md` s'il existe (produit par `/forge:stack`) : c'est un simple chargement, sans scan. Sinon, il le détecte depuis `composer.json` / `package.json`. Dans une même session, il ne relit pas ce qu'une skill précédente a déjà chargé.

- procédure de chargement / détection du stack
- règles Symfony — Doctrine, services, forms, Twig, QA, sécu, perf
- delta e-commerce Sylius — Resources, channels, thèmes, Twig Hooks…

Les skills concernées chargent ces références automatiquement — rien à lire manuellement. Les conventions propres à ton projet (commandes QA exactes, credentials de test, noms de thèmes utilisés, branches…) vivent dans l'`AGENTS.md` à la racine du projet — les skills le lisent en complément des références stack.

## Outillage et autorisations

Les skills d'implémentation (`/forge:feature-implem`, `/forge:refactor-implem`, `/forge:tech-implem`) **n'imposent aucun outillage** : elles ne présument ni de ton gestionnaire de paquets, ni de ton lanceur de tests. Les commandes réelles se lisent dans ton `AGENTS.md`, la référence stack, ou ton manifeste de tâches (`Makefile`, `package.json`, `composer.json`, `justfile`…) — et si elles ne les trouvent pas, elles demandent au lieu de deviner.

Conséquence pratique : **c'est à ton projet de pré-autoriser son outillage**, dans son `.claude/settings.json`. Sans ça, Claude Code demandera confirmation à chaque commande de build ou de test — c'est fonctionnel, juste bavard.

```jsonc
{
  "permissions": {
    "allow": ["Bash(make:*)", "Bash(vendor/bin/*:*)", "Bash(npm:*)"]
  }
}
```

C'est aussi le bon endroit pour poser une interdiction **dure** (`permissions.deny`) : contrairement aux `allowed-tools` d'un skill — qui ne font que pré-autoriser — un `deny` projet est souverain et ne se contourne pas.
