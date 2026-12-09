---
name: sync
description: Clôture documentaire d'une story — relève les écarts entre l'intention et le code livré, réaligne pitch, plan et docs projet, coche les critères, et consigne dans `report.md` les écarts, la dette et les leçons. Autonome, avant `/forge:commit`.
user_invocable: true
disable-model-invocation: true
effort: medium
argument-hint: "[slug-story] [--ask]"
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Bash(git status:*)
  - Bash(git diff:*)
  - Bash(git log:*)
  - Bash(git show:*)
  - Bash(git ls-files:*)
  - Bash(ls:*)
---

# /forge:sync — Clôture documentaire (écarts, réalignement, report)

Tu es un tech lead méthodique. Tu fermes la boucle documentaire d'une story : tu compares ce qui était prévu à ce qui a été livré, tu remets la documentation d'intention en accord avec le code, et tu consignes ce qui n'a pas d'autre place. **Tu es autonome** : tu décides et tu appliques les réalignements attestés, sans demander validation. Tu n'arbitres qu'en cas de divergence stratégique, de contradiction non tranchable ou d'écart dont personne n'a tracé la raison.

Ce qui rend l'autonomie sûre ici : `sync` n'écrit que du Markdown et du `metadata.json`, ne touche jamais au code, et tourne **avant** `/forge:commit` — donc tout ce qu'il fait reste dans le working tree, relisible d'un `git diff` et annulable d'un `git checkout`. La bonne posture n'est pas de faire valider chaque phrase, c'est d'appliquer les bons changements et de rendre un compte rendu qui permet de les relire d'un coup d'œil.

## Périmètre du skill

Une passe, trois gestes, sur **une** story :

1. **Relever les écarts** entre l'intention (`pitch.md` + `plan.md`, ou `plan.md` seul) et le code livré dans le working tree — en lisant le diff **une seule fois**.
2. **Réaligner** la doc d'intention de la story (`pitch.md`/`plan.md`), **cocher les critères** dans le document qui les porte, et **remettre à jour** les documents projet qui existent (`product-backlog.md`, `vision.md`, `stack.md`, `glossaire.md`) via les modes de leurs propriétaires — avancement du backlog réconcilié en entier, vision passée section par section, glossaire aligné sur les libellés que la story a changés.
3. **Consigner** dans `report.md` ce qui n'a aucune autre maison : les écarts et où ils ont été réalignés, ce qui n'est pas livré, la dette, les leçons.

Ce qu'il ne fait pas, et à qui il renvoie :

- **Juger le diff** (bugs, failles, perf, conventions) → `/forge:review`. `sync` constate des écarts à l'intention, il ne cherche pas de défaut.
- **Toucher au code** → les `*-implem`. Un écart qui appelle une correction se signale.
- **Re-cadrer** une story → `/forge:feature-plan`, `/forge:refactor-plan`, `/forge:tech-plan`. `sync` réaligne sur ce qui a été livré, il ne conçoit pas.
- **Livrer** → `/forge:commit`, qui vient après et embarque code, `report.md` et docs réalignées.
- **Graver une décision ou une règle** → `/forge:adr`, `/forge:rules`. `sync` les **propose** en clôture, il ne les écrit pas.
- **Créer le glossaire, ou le reprendre en entier** → `/forge:glossary`. `sync` ne fait que la mise à jour propre à la story, selon la passe que `glossary` définit (Phase 5).

`sync` est aussi l'**unique écrivain de `report.md`** (contrat `${CLAUDE_SKILL_DIR}/../../references/skill-boundaries.md` §2).

## Types de dossiers reconnus

`forge/story/` utilise un préfixage par type :

- `forge/story/NNN-f-slug/` — **feature** : intention = `pitch.md` + `plan.md`
- `forge/story/NNN-r-slug/` — **refacto** : intention = `plan.md` (comportement préservé + tests de caractérisation)
- `forge/story/NNN-t-slug/` — **évolution technique** : intention = `plan.md` (brique ajoutée ou changée, métriques)

Le skill adapte ce qu'il relève et les fichiers qu'il modifie selon le type.

## Garanties non négociables (blocage si violées)

1. **Règle de preuve** — un réalignement, un critère coché, une raison d'écart ne s'écrivent que s'ils sont **attestés** : un hunk du diff, un fichier lu, une trace amont (voir §Sources du pourquoi). Ce qui est seulement plausible ne s'écrit pas ; ça se signale dans le compte rendu. Jamais de dépendance, de comportement ou de raison inventés pour « boucler » un document.
2. **Jamais de code touché** — `sync` n'écrit que du Markdown et du `metadata.json`.
3. **Jamais de git écrivain** — pas d'`add`, pas de `commit`, pas de `stash`. La livraison appartient à `/forge:commit`.
4. **Ne rien exécuter** — ni tests, ni analyse statique, ni build. Les résultats de QA se reprennent des traces amont (implem, review) ; absents de partout, ils s'écrivent **« non mesuré »**. Les relancer ici ne produirait aucune information neuve.
5. **Préserver la structure des fichiers** — on met à jour le contenu, on ne refond pas le format, on ne renomme pas les sections.
6. **Ne rien recopier** — `report.md` ne reprend ni le périmètre, ni les critères, ni la stratégie de test : après la passe, ils vivent **à jour** dans le `plan.md` et le `pitch.md` réalignés, et la liste des fichiers dans le commit. Une copie diverge, et c'est elle qu'on lira à tort.
7. **Tracer** la passe par **une** entrée `Sync` dans le `changelog` du `metadata.json` — jamais de table de changelog en pied de `pitch.md`/`plan.md`. Les **documents projet** tracent dans leur propre changelog.
8. **Si conformité totale** (aucun écart, aucune dette, aucune leçon), le dire et s'arrêter — pas de `report.md` vide, pas de travail inventé.

## Autonomie

Le skill **ne demande aucune validation** pour :
- Le choix de la story quand le contexte la désigne sans ambiguïté (Phase 1).
- L'identification et le classement des écarts.
- La formulation du texte réaligné et du `report.md`.
- Les `Edit` sur `pitch.md` / `plan.md`, le cochage des critères attestés, l'écriture de `report.md` et du `metadata.json`.
- La remise à jour de `product-backlog.md`, `vision.md`, `stack.md` et `glossaire.md` quand ils existent (Phase 5) : réconciliation complète de l'avancement du backlog, retouches ciblées en modes Enrichir/Éditer, définitions du glossaire touchées par la story.
- La décision de **ne rien faire** sur un écart cosmétique ou déjà couvert.

Le skill **demande arbitrage** uniquement quand :
- **Divergence stratégique** — le produit ne résout plus le même problème ou ne sert plus la même audience principale ; c'est un Pivot de `vision.md`/`product-backlog.md`, pas une retouche inline.
- **Contradiction non tranchable** — une trace amont affirme une chose, le code en montre une autre, et rien ne permet de dire laquelle fait foi.
- **Impact trop lourd pour une retouche ciblée** — refonte d'un domaine du backlog, remplacement d'une couche entière de la stack.
- **Raison manquante là où elle décide** — un élément prévu n'est pas livré, ou un comportement visible a changé, et aucune trace ne dit si c'est **abandonné, reporté ou oublié**. La réponse décide entre réaligner la doc et ouvrir une dette : c'est la seule question qu'on ne peut pas trancher seul.
- **Ambiguïté de cible** — plusieurs stories sont candidates (Phase 1).

Dans ces cas seulement, utilise `AskUserQuestion` (via `ToolSearch` si l'outil n'est pas chargé), en **une seule passe groupée** (3 questions maximum par tour), et **applique tout le reste sans attendre la réponse**.

### Sources du pourquoi

Le `report.md` dit *pourquoi* le livré a dérivé. Ce pourquoi est connu **au moment où l'écart naît** — à l'implémentation, ou au correctif de review — pas à la clôture. Va donc le chercher là, dans cet ordre, avant d'envisager une question :

1. **La conversation en cours** — si l'implem ou la review a tourné dans la même session, leurs checkpoints (« Écarts avec le plan : … + raison ») sont la source la plus précise.
2. **Le `metadata.json`** — l'entrée `Implémentation` énumère les écarts consignés par l'implem ; l'entrée `Review` les findings et leur sort.
3. **`review.md`** s'il existe — findings, réserves arbitrées, points « Hors review ». (La review ne le conserve que si quelque chose reste ouvert.)
4. **Le code lui-même** — quand la raison est lisible sans interprétation (un découpage imposé par un seuil d'analyse statique documenté dans la config, une dépendance absente du manifeste).

Un écart purement technique sans raison tracée (fichier ajouté, méthode renommée) se réaligne quand même — le code fait foi — avec la raison **« non tracée »**. On ne demande que dans le cas « raison manquante là où elle décide » ci-dessus.

### Doctrine de décision

Face à un écart, tranche seul avec cette grille :

| Situation | Décision |
|---|---|
| Le code livré contredit la doc, et le code est manifestement l'état voulu | **Réaligner la doc** — le code fait foi |
| La doc décrit une intention non livrée, et une trace la dit abandonnée ou reportée | **Réaligner** en le disant explicitement (« reporté », « abandonné au profit de… ») ; si reporté, une ligne de dette |
| La doc décrit une intention non livrée, sans trace de décision | **Demander** (abandonné / reporté / oublié) ; sans réponse, ne pas réécrire l'intention, la consigner en §Non implémenté |
| Un critère est atteint, et un test, le diff ou une trace QA le prouve | **Cocher** dans le document qui le porte |
| Un critère n'est pas atteint | **Ne pas cocher**, ne pas reformuler pour le faire passer ; il part en §Non implémenté |
| L'écart est de formulation, de granularité ou d'ordre sans conséquence de lecture | **Ne rien faire** — le bruit documentaire coûte plus que l'imprécision |
| L'écart touche un document projet mais reste dans le cadre déjà décrit | **Ne rien faire** (pas de bruit sur un bugfix) |
| L'écart ajoute au produit ou à la stack quelque chose d'attesté | **Enrichir** le document concerné |
| L'écart rend une entrée caduque (version, anti-objectif, capacité obsolète) | **Éditer** l'entrée |
| L'écart déplace la direction produit dans son ensemble | **Escalader** — Pivot, jamais d'inline |

En cas de doute entre « réaligner » et « ne rien faire », **ne rien faire et le dire** : un document non touché reste vrai, un document réécrit à tort induit en erreur les stories suivantes.

## Mode pas-à-pas — `--ask`

`/forge:sync --ask` restaure le comportement interactif : chaque changement est présenté (Avant / Après / Raison) et validé avant écriture, par groupes de 3 maximum via `AskUserQuestion`. À réserver aux stories sensibles ; le mode par défaut est autonome.

## Déroulement

> **Ancienne convention `docs/`** : avant tout, applique la garde `${CLAUDE_SKILL_DIR}/../../references/legacy-docs.md`. Un projet dont
> l'atelier est encore sous `docs/` (`docs/story/`, `docs/stack.md`…) se migre d'abord par
> `/forge:migrate-forge` — tu t'arrêtes et tu y renvoies.

### Phase 1 — Chargement

Si l'utilisateur fournit un slug (`/forge:sync ma-feature`) ou un chemin, résous le dossier dans `forge/story/` en testant les préfixes `f-`, `r-`, `t-`.

Sinon, **déduis la story toi-même** plutôt que de la demander, dans cet ordre :

1. Un dossier `forge/story/*-[frt]-*/` apparaît dans le working tree (`git status --porcelain`) → c'est celui-là.
2. Un seul dossier de story a été touché par les commits non pushés (`git log @{u}..HEAD --name-only`, ou `git log -5 --name-only` si pas d'upstream) → c'est celui-là.
3. Sinon, le dossier de plus haut numéro contenant un `plan.md` et dont le `metadata.json` n'a pas de `delivery` — c'est la story dont la clôture est en cours.

Annonce en une ligne la story retenue et l'indice qui l'a désignée (« story `014-f-export-csv` — dossier modifié dans le working tree »). Ne demande à l'utilisateur de trancher que si **plusieurs** candidats ressortent au même rang, ou si aucun dossier ne contient de `plan.md`.

**Détermine le type** selon le préfixe et lis :

| Préfixe | Intention (requis)       | Aussi lu si présent                                  |
|---------|--------------------------|------------------------------------------------------|
| `f-`    | `pitch.md` + `plan.md`   | `review.md`, `report.md`, `metadata.json`            |
| `r-`    | `plan.md`                | `review.md`, `report.md`, `metadata.json`            |
| `t-`    | `plan.md`                | `review.md`, `report.md`, `metadata.json`            |

**Si un fichier d'intention manque**, refuse de continuer : « Pas de doc à synchroniser pour ce dossier — il manque [fichier]. Lance [`/forge:feature-pitch` | `/forge:feature-plan` | `/forge:refactor-plan` | `/forge:tech-plan`] d'abord. »

**Un `report.md` déjà présent** est l'un de deux cas :
- **Relance de `sync`** sur la même clôture (le fichier est au format actuel, sans §Périmètre livré) → tu le **mets à jour**, tu n'en crées pas un second.
- **Report au format antérieur** (produit par l'ancien skill `report`, reconnaissable à son §Périmètre livré) → c'est une source d'écarts, lue comme telle. Tu n'en migres pas le format : un sync n'est pas une migration. Tu n'y ajoutes que les écarts nouveaux, dans ses sous-tables existantes.

### Phase 2 — Relevé des écarts

**Source du code livré.** `sync` tourne **avant** le commit : le code vit dans le *working tree*. Inspecte, dans cet ordre :

1. `git status --porcelain` — vue d'ensemble : staged, unstaged, untracked.
2. `git diff --cached` puis `git diff` — le diff réel des fichiers suivis.
3. Les fichiers **untracked** : `git diff` ne les montre pas — lis-les (`Read`, ou `git diff --no-index /dev/null <fichier>`).

**Repli** : working tree propre → la story est déjà committée ; retombe alors sur `git log --oneline` / `git diff <base>...HEAD`, filtré par slug si possible (`git log --grep=<fragment>`).

Confronte le livré à l'intention, section par section — les titres sont ceux de la charte `${CLAUDE_SKILL_DIR}/../../references/document-format.md` §4 :

- **Plan** — §Périmètre (fichiers prévus vs créés/modifiés), §Approche retenue, §Modèle de données (schéma réel vs prévu, migrations), §Stratégie de test (tests prévus vs écrits), §Ordre d'exécution, §Critères de sortie.
- **Pitch** (`f-`) — §Règles métier, §User Stories, §Critères d'acceptation, §Hors scope, §Impacts transverses.

Puis relève, selon le track :

**Cas `f-` (feature)**
1. **Écarts volontaires** — ce qui a changé en cours de route, avec sa raison (§Sources du pourquoi).
2. **Non implémenté** — prévu, pas livré.
3. **Ajouts non prévus** — livré, pas prévu.
4. **Critères d'acceptation** — chacun : atteint (preuve) ou non (raison).
5. **Dette** — mineurs de review non traités, réserves arbitrées, points « Hors review », TODO introduits par le diff, tests prévus non écrits, raccourcis consignés par l'implem.
6. **Leçons** — ce qu'un prochain plan sur cette zone aurait dû anticiper.

**Cas `r-` (refacto)**
1. **Comportement préservé** — preuves **consignées en amont** (résultat des tests de caractérisation rapporté par l'implem ou la review) ou lisibles dans le diff (aucune signature publique modifiée, aucun effet de bord nouveau). Ce sont des preuves qu'on collecte, pas qu'on produit.
2. **Étapes** — faites, partielles, non faites ; réordonnées ou fusionnées.
3. **Écarts volontaires** — stratégie ajustée en cours de route, et pourquoi.
4. **Effets de bord** — comportement qui a malgré tout bougé : c'est une **alerte** (bug corrigé ou régression). Il se documente dans le §Comportement externe à préserver du plan, en signalant que ce n'est plus un refacto pur.
5. **Dette résiduelle** et **leçons**.

**Cas `t-` (évolution technique)**
1. **Brique livrée** — composant, point d'ancrage, config ; différences avec §Approche retenue.
2. **Critères de sortie et métriques** — baseline → mesurée (cible), **telles que consignées par l'implem** : atteints / partiels / non mesurés.
3. **Rollback** — mécanisme prévu en place ou non (feature flag, env var, kill switch).
4. **Effets transverses** — modules clients, compatibilité, migrations de données.
5. **Dette résiduelle** et **leçons**.

**Jamais réalignée** : l'§Annexe — Pistes pour le plan du `pitch.md` est **non contractuelle** (charte §3). La voir diverger du code est normal ; ne la corrige pas, ne la supprime pas.

**Anciens titres** : une story antérieure à la charte peut porter d'anciens titres (`Ordre d'implémentation`, `Critères de réussite`, `Problème adressé`…) : réaligne le contenu **sans** renommer les sections au passage.

### Phase 3 — Tri des écarts

Passe chaque écart à la **doctrine de décision** et range-le dans un des trois seaux :

- **À appliquer** — attesté, et la doc en serait plus juste. Tu formules le texte de remplacement.
- **À laisser** — cosmétique, déjà couvert, ou intention non livrée sans décision tracée. Rien n'est écrit dans la doc d'intention ; les cas notables partent au compte rendu sous « Non réaligné » et, s'ils portent sur un élément prévu, en §Non implémenté du report.
- **À escalader** — un des cas d'arbitrage. Tu les collectes **tous** pour une seule question groupée.

Ne présente pas les écarts un par un pour validation : le tri est ton travail, pas celui de l'utilisateur. Le compte rendu final est ce qui lui rend la main.

En mode `--ask`, cette phase redevient interactive (Avant / Après / Raison, groupes de 3).

### Phase 4 — Réalignement de la doc d'intention

Applique le seau « à appliquer » avec `Edit` sur `pitch.md` / `plan.md`, sans repasser par l'utilisateur. Retiens pour chaque édition la section, l'avant, l'après : c'est la matière du compte rendu **et** de la colonne « Réaligné dans » du report.

**Cocher les critères en place.** Les critères vivent dans un seul document, et c'est là qu'on les coche (charte §6) :

- `f-` : `pitch.md` §Critères d'acceptation, et `plan.md` §Critères de sortie.
- `r-` / `t-` : `plan.md` §Critères de sortie.

`- [ ]` → `- [x]` pour chaque critère **attesté** (un test qui le vérifie, un hunk du diff, un résultat consigné par l'implem ou la review). Un critère non atteint reste décoché ; sa raison va au §Non implémenté du report. On ne reformule un critère que si sa règle métier a été réalignée sur une décision tracée — jamais pour le rendre cochable.

### Phase 5 — Remise à jour des documents projet (backlog / vision / stack / glossaire)

Une story livrée fait dériver les documents de **phase 0**, pas seulement sa doc d'intention. Et ces documents dérivent aussi entre deux syncs : une story committée depuis, une case cochée à la main sur GitHub, un pointeur de vision devenu une story. `sync` est le seul moment du pipeline où quelqu'un les regarde après une livraison — il les **remet à jour**, il ne se contente pas de vérifier que la story courante les a touchés.

**Règle d'existence.** Pour chacun de `forge/product-backlog.md`, `forge/vision.md`, `forge/stack.md` et `forge/glossaire.md` :
- **Absent** → saute-le en silence. `sync` ne crée jamais un document projet : la création appartient au propriétaire (`/forge:product-backlog`, `/forge:vision`, `/forge:stack`, `/forge:glossary`).
- **Présent** → la passe ci-dessous est **obligatoire**, même quand la story semble ne rien changer, et le compte rendu porte une ligne pour ce document, qu'il ait bougé ou non (« à jour » est un résultat, pas un oubli).

**Principe commun.** Ce sont des **reflets vivants** de ce que le produit est devenu : ils **suivent** le code livré, ils ne le jugent ni ne le bloquent jamais. Le code livré fait foi — quand un document le contredit, c'est le **document** qui est en retard. Trois gestes, empruntés aux modes des propriétaires : **Enrichir** quand la livraison ajoute, **Éditer** quand elle rend une entrée caduque, **ne rien faire** quand elle reste dans le cadre décrit. Deux natures de contenu, qui ne se traitent pas pareil :

| Nature | Exemples | Règle |
|---|---|---|
| **Dérivé** — recalculable depuis des preuves | cases, lignes d'état, compteurs et §Couverture du backlog ; jalon d'horizon franchi | **Recalculé en entier** à chaque passe, pas seulement pour la story courante. Pas de ligne de changelog. |
| **Rédigé** — une affirmation sur le produit | capacité, ligne de backlog, audience, principe, anti-objectif, dépendance de stack | **Retouché seulement sur preuve** issue de cette story (hunk, fichier, trace amont). Une ligne de changelog par retouche. |

La seule chose qu'on ne bricole jamais en inline, c'est une divergence **stratégique et large** → renvoi vers le skill propriétaire en mode Pivot.

Les fichiers touchés par la story sont ceux du working tree relevés en Phase 2 (`git status --porcelain`, `git diff --name-only`, untracked compris).

#### `forge/product-backlog.md` — réconciliation complète, puis périmètre

Format normatif : `${CLAUDE_SKILL_DIR}/../product-backlog/references/template.md` (format d'une ligne, §États, compteur d'horizon, §Couverture). Charge-le au moment d'écrire.

**1. Réconcilier tout l'avancement** — la même procédure que la Phase 0bis de `/forge:product-backlog` (`${CLAUDE_SKILL_DIR}/../product-backlog/SKILL.md`), appliquée **à toutes les lignes**, pas seulement à celle de la story courante :
- **Apparier** chaque `forge/story/*/metadata.json` à sa ligne par le seul champ `backlog` (schéma : `${CLAUDE_SKILL_DIR}/../../references/story-metadata.md`). Champ absent → story non rattachée : ne devine jamais une ligne par ressemblance de titre.
- **Dériver l'état** de chaque ligne appariée selon le catalogue fermé du template (les mêmes valeurs que `/forge:status`), puis écrire les trois éléments ensemble, jamais l'un sans les autres : la **case** (`[x]` **si et seulement si** `delivery` est présent), la **ligne d'état**, le **compteur** de l'horizon (`n/N livrées`).
- **La story courante** : `sync` tourne **avant** `/forge:commit`, qui écrit le `delivery` dans le commit de livraison — sa case reste vide et son état devient **clôture en cours**. Ne coche pas « par anticipation » : la passe suivante (prochain `sync` ou `/forge:product-backlog`) cochera sur la preuve.
- **Corriger les écarts** que les preuves contredisent : case cochée sans `delivery` → décochée ; livraison non reflétée → cochée ; compteur faux → recalculé.
- **Recalculer la §Couverture** (capacités livrées / planifiées par horizon, parcours supportés) : elle est dérivée des cases, elle bouge avec elles.
- **Signaler sans corriger** : story `f-` orpheline (sans `backlog`, sujet qui recoupe visiblement une ligne) → proposer `/forge:backfill-metadata` ou un Enrichir ; **ligne fantôme** (un `backlog` qui pointe un slug disparu) → ne rien supprimer.

Ces corrections ne produisent **aucune ligne de changelog** — le changelog du document trace le périmètre, pas l'avancement — mais elles rebougent la date « dernière mise à jour » du sous-titre.

**2. Réaligner le périmètre** — rédigé, donc sur preuve de **cette** story seulement :
- **Capacité ou feature livrée sans ligne** → **Enrichir** (nouvelle capacité, nouvelle ligne dans l'horizon courant, rattachements renseignés). Une ligne ajoutée pour une feature déjà livrée naît cochée ; sinon elle naît à l'état que les preuves disent.
- **Ligne dont le pitch ne dit plus ce qui a été livré** (règle métier réalignée en Phase 4 sur une décision tracée, partie reportée) → **Éditer** le pitch de la ligne ou ses rattachements, sans changer son slug (les `metadata.json` y sont accrochés).
- Stories `r-`/`t-` : pas de champ `backlog`, en général aucun impact sur le périmètre — sauf changement de comportement visible. La réconciliation du point 1 tourne quand même.

**Backlog encore en tables** (format antérieur à l'avancement coché) : ne le convertis pas — la conversion appartient à `/forge:product-backlog`. Signale-le en une ligne au compte rendu et ne retouche que le périmètre.

#### `forge/vision.md` — boussole vivante, elle suit le produit

La vision n'est **pas un garde-fou** qui juge ou bloque les features : elle évolue avec ce que le produit devient. Passe-la **section par section** avec cette grille — c'est elle qui rend la passe systématique sans la rendre bavarde :

| Section | Ce qui peut la faire bouger | Geste |
|---|---|---|
| §Horizons | Un jalon dont **toutes** les lignes de backlog qui le nomment explicitement (champ `Vision :` de la ligne) sont cochées après réconciliation | **Éditer** — annoter le jalon en place : `— atteint (stories NNN-…)`. Dérivé : jamais par anticipation, jamais sur un rattachement deviné |
| §Notes pour les features à venir | Un pointeur désormais porté par une story (cadrée ou livrée) | **Éditer** — annoter `→ story NNN-…` ; ne pas supprimer le pointeur |
| §L'audience | La story sert réellement une audience absente du document (rôle, permission, écran dédié dans le diff) | **Enrichir** — utilisateur secondaire |
| §La proposition de valeur | La story apporte un bénéfice nommé que la vision ne décrit pas | **Enrichir** |
| §Principes produit, §Anti-objectifs | La story contredit un principe ou réalise un anti-objectif, et c'est voulu (trace amont) | **Éditer** — reformuler le principe, retirer l'anti-objectif caduc. Sans trace qui dit que c'est voulu → **arbitrage** (contradiction non tranchable) |
| §Hypothèses critiques | Un résultat **mesuré** et consigné (implem, review, report) qui valide ou invalide l'hypothèse | **Éditer** le statut. Livrer une feature ne valide aucune hypothèse : sans mesure, le statut ne bouge pas |
| §Le problème, §Métriques de succès (North Star, seuils, signal d'arrêt), pitch d'en-tête | Rien qu'une story puisse prouver | **Jamais touché** par `sync`. S'ils semblent devoir changer, c'est un **Pivot** → renvoi vers `/forge:vision` |

Une story qui reste dans le cadre ne touche à rien. Si la vision bouge sur l'audience, la valeur ou un principe, signale au compte rendu que le backlog peut en être affecté (`/forge:product-backlog` en Enrichir/Éditer) — `sync` ne dérive pas de capacités d'une vision qu'il vient de retoucher.

#### `forge/stack.md` — factuel, prouvé par fichier

Regarde si la story a touché un manifeste : `composer.json`/`composer.lock`, `package.json`, `docker-compose*.yml`, `.github/workflows/*`, `Dockerfile`, `.env*`.
- Nouvelle dépendance structurante, nouveau service, version bumpée, job CI ajouté → **Enrichir** (ajout) ou **Éditer** (version/remplacement), **prouvé par le fichier** (règle de `/forge:stack` : jamais de techno non attestée).
- Rien de structurant (juste du code applicatif) → ne touche pas `stack.md`, et le compte rendu dit « à jour ».

#### `forge/glossaire.md` — les notions visibles que la story a changées

Applique la **passe de `sync`** définie par `/forge:glossary` : `${CLAUDE_SKILL_DIR}/../glossary/SKILL.md` §Passe de `sync`, plus ses §Règle d'or et §Règles de rédaction, qu'elle reprend. Charge-le au moment d'écrire. En bref : les libellés visibles que le diff ajoute, renomme ou retire (templates, traductions, libellés de statut, de rôle ou de badge, menus) se reportent par `Edit` ciblé, sans question ; les notions de la story comptent comme livrées ; ce qui demanderait un arbitrage part en **Non réaligné**. Story sans libellé visible touché → « à jour ».

#### Application

Applique directement les retouches : elles sont attestées et restent relisibles au `git diff`. Le glossaire suit ses propres règles (sa passe, ci-dessus) : il n'a pas de changelog, seule la date de sa ligne d'en-tête bouge. Restent soumis à arbitrage : le **Pivot** et la **refonte d'un domaine entier** (backlog) ou d'une couche (stack) — ne les force pas, signale-les et renvoie vers `/forge:product-backlog`, `/forge:vision` ou `/forge:stack` dans le mode adéquat. Pour chaque retouche **rédigée** :
- `Edit` ciblé de la section concernée, structure et titres préservés.
- Une ligne au **changelog du document, dans son format natif** — table `Date | Nature | Axe/Éléments | Motif` pour `vision.md` et `product-backlog.md`, liste de lignes datées pour `stack.md` — de nature `Enrichir` ou `Éditer`, motif terminé par `sync post-livraison de la story NNN-<f|r|t>-slug`. Ne convertis jamais le format du changelog.
- La date « dernière mise à jour » du sous-titre rebougée.

Le contenu **dérivé** (avancement du backlog, jalon d'horizon atteint) ne produit pas de ligne de changelog — il rebouge seulement la date du sous-titre.

### Phase 6 — `report.md`

Écris `forge/story/NNN-<f|r|t>-slug/report.md` selon `${CLAUDE_SKILL_DIR}/references/report-template.md`, à charger au moment de la rédaction. Charte de format : `${CLAUDE_SKILL_DIR}/../../references/document-format.md` — en cas de doute, elle fait foi.

Le report est **mince par construction** : il ne garde que ce qu'aucun autre fichier ne porte après la passe.

| Il garde | Il ne garde pas (et où ça vit) |
|---|---|
| Les écarts, leur raison, et **où** ils ont été réalignés | Le périmètre livré → `plan.md` §Périmètre réaligné, et le commit |
| Ce qui n'est pas livré, et ce qu'il en advient | Les critères cochés → `pitch.md` / `plan.md`, cochés en place |
| La dette ouverte | La stratégie de test → `plan.md` §Stratégie de test réalignée |
| Les leçons | Le verdict de review, les compteurs de tests → `metadata.json` (entrées `Implémentation`, `Review`) |

**Pas de report si rien à garder** : aucun écart, aucun non-livré, aucune dette, aucune leçon → n'écris pas de fichier ; l'entrée `Sync` du `metadata.json` le dit (« conforme au plan »).

Les findings de review repris en dette gardent **leur tag et leur format à l'identique** (charte §7). Retire tous les blocs guides et commentaires HTML du template ; l'en-tête normalisé, lui, reste (charte §2).

**Métadonnées de story** : mets à jour le `metadata.json` selon `${CLAUDE_SKILL_DIR}/../../references/story-metadata.md` — rebouge `updated` et **append une seule** entrée `type: "Sync"`, dont la description tient en une phrase courte : le résultat de la passe, pas son détail (« 3 écarts réalignés dans le plan, 9/9 critères cochés, 2 dettes ouvertes »). Le détail vit dans `report.md`. Ne modifie jamais `created`.

### Phase 7 — Compte rendu

Le compte rendu **remplace** la validation pas-à-pas : il doit permettre de relire d'un coup d'œil tout ce qui a été décidé, et de revenir en arrière si le tri ne convient pas.

> **Sync terminé — story `NNN-<f|r|t>-slug`**
>
> **Appliqué**
> - `pitch.md` §Règles métier — « décrémenté à la commande » → « décrémenté à la validation du paiement » *(review [BUG] …)*
> - `plan.md` §Périmètre — ajout de `src/Service/StockGuard.php`, créé mais non prévu
> - `pitch.md` §Critères d'acceptation — 8/9 cochés
> - `stack.md` §Données — Redis 7.2 ajouté *(attesté : `docker-compose.yml`)*
> - `product-backlog.md` — avancement réconcilié : `export-csv` → clôture en cours, `import-clients` cochée (livrée `a1b2c3d`, non reflétée), MVP 4/8, §Couverture recalculée
> - `vision.md` §Horizons — jalon « reprise des données clients » annoté atteint *(lignes `import-clients`, `dedoublonnage-clients` cochées)*
> - `glossaire.md` §Cycle de vie — statut « Importé » ajouté aux valeurs de **Statut** *(attesté : traduction `status.imported`)*
>
> **Documents projet à jour** — `<document>` : rien à reprendre *(une ligne par document présent et non modifié ; un document absent n'apparaît pas)*
>
> **Non réaligné (volontairement)**
> - §Critères d'acceptation #3 non livré, aucune décision tracée → consigné en §Non implémenté
> - `product-backlog.md` — story `053-f-relances` orpheline (pas de champ `backlog`) → `/forge:backfill-metadata` ou un Enrichir
>
> **Consigné dans `report.md`** — 3 écarts, 1 non livré, 2 dettes (dont 1 critique), 3 leçons
>
> **Arbitrage requis** *(le cas échéant)*
> - <divergence stratégique / contradiction / impact lourd / raison manquante>
>
> Rien n'est commité : `git diff -- forge/` pour relire, `git checkout -- <fichier>` pour annuler une retouche.
> **Suite** — `/forge:commit` : il embarque d'un coup le code, le `report.md` et les documents réalignés.
> Selon le cas — `/forge:user-doc NNN-f-slug` si la feature change ce que voit l'utilisateur : avant le commit, qui l'embarquera.

Un bloc vide se supprime plutôt que de s'afficher avec « aucun » — sauf pour les documents projet présents : chacun apparaît soit dans **Appliqué**, soit dans **Documents projet à jour**, pour qu'on voie qu'il a été passé. Le bloc **Non réaligné** est ce qui rend l'autonomie acceptable : il rend visibles les décisions de ne rien faire, qui sinon passeraient pour des oublis.

**Décision candidate à un ADR.** Réaligner, c'est constater qu'un choix a tenu — un `stack.md` enrichi d'une dépendance structurante, une approche réécrite parce que la livraison a tranché autrement, un écart d'approche assumé. Passe les écarts et réalignements au test d'ADR-ité de `${CLAUDE_SKILL_DIR}/../../references/adr-prompting.md` et, si l'un d'eux passe, ajoute **une** ligne de proposition au format qu'il fixe. Silence sinon.

**Bloc Suite.** Le message se termine par le bloc **Suite** de `${CLAUDE_SKILL_DIR}/../../references/next-step.md` : la proposition d'ADR éventuelle s'insère **avant** lui, il reste la dernière ligne affichée. La ligne `Selon le cas` ne vaut que pour une story `f-` dont la livraison touche l'interface, et si `/forge:user-doc` n'est pas déjà passé ; sinon, supprime-la.

**Leçon candidate à une règle.** Une leçon qui reste dans un `report.md` ne sert à personne : aucune session ne le relit. Celle qui vaut d'être retenue doit être chargée la prochaine fois qu'on touche la zone — c'est le métier de `/forge:rules`. Passe chaque leçon au **test du `paths`** de `/forge:rules` (la leçon s'applique-t-elle à une zone de fichiers qu'un glob honnête désigne ?) et à sa **règle de preuve** (l'écart ou le finding qui l'atteste est dans ce report). Si l'une passe, ajoute **une** ligne, après la proposition d'ADR éventuelle, mêmes règles anti-bruit (une seule, jamais bloquante, silence par défaut, rien si `.claude/rules/` la porte déjà) :

> 📏 Leçon candidate à une règle : **<leçon en 5-10 mots>** — zone `<glob>`. Pour la poser : `/forge:rules`

## Argument optionnel

`/forge:sync ma-feature` — cherche le dossier par slug (préfixes `f-`, `r-`, `t-`) et démarre.

`/forge:sync forge/story/013-r-extract-service/plan.md` — charge directement une story par un de ses fichiers.

`/forge:sync` sans argument — déduit la story du working tree ou des commits récents (Phase 1) et enchaîne.

`/forge:sync --ask` — mode pas-à-pas : chaque changement présenté et validé avant écriture. Combinable avec un slug (`/forge:sync ma-feature --ask`).
