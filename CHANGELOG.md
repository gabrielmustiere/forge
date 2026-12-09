# Changelog

Toutes les modifications notables de ce projet sont documentées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/),
et ce projet adhère au [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Chaque version porte un **titre** et distingue les **évolutions fonctionnelles**
(perceptibles à l'usage) des **évolutions techniques** (internes, outillage, plomberie).

## [Unreleased]

## [9.1.1] - 2026-12-09 — Types de story, pas de tracks

### ✨ Fonctionnel

- **Le vocabulaire « track » disparaît de la doc, du site et de `/forge:help`** : Forge n'a qu'un
  pipeline, et chaque story porte un type (feature, refacto, tech) qui change les sections du
  plan, pas les commandes. Le correctif rapide, qui n'est pas une story, n'est plus présenté
  comme un « track fast ».
- **Accroche du site et des images de partage** : « 1 pipeline, 3 types de story » remplace
  « 3 tracks symétriques ».

### 🔧 Technique

- **`/forge:estimate`** parle de « phases par type de story ».
- **Ancres de la doc renommées** : `#type-story` et `#correctif-rapide` remplacent `#choisir-track`
  et `#track-fast`.

## [9.1.0] - 2026-12-09 — Pitch & pipeline cohérent

### ✨ Fonctionnel

- **`/forge:pitch`** remplace `/forge:feature-pitch` : l'ancien nom redirige jusqu'en v10.
- **La petite story passe par `/forge:sync`** : sans lui, elle n'était jamais marquée livrée et
  ne cochait pas sa ligne du backlog.
- **`/forge:implem` reprend les findings d'une review « corrections requises »**, et
  `/forge:sync` refuse de clore une story dans cet état.
- **`/forge:status` ne boucle plus sur la review** et reconnaît les stories livrées avant la v9.
- **Rattachement au backlog** : `/forge:sync` signale une story orpheline, `/forge:product-backlog`
  propose la ligne et écrit le rattachement dans le pitch après validation.

### 🔧 Technique

- **`/forge:release` commite lui-même le travail en cours** au lieu d'appeler `/forge:commit`, que
  le modèle ne peut pas invoquer.
- **Documentation alignée sur les skills** : tables « Suite », track fast, ce que fait la release,
  `metadata.json` à conserver pour les stories d'avant la v9.
- **Frontières entre skills** : la table « qui écrit quoi » déclare toutes les co-écritures réelles.

## [9.0.0] - 2026-12-09 — Forge allégé

**⚠️ Version majeure.** Forge v8 avait été écrit pour des modèles qu'il fallait guider pas à pas. La v9 garde ce que le
modèle ne peut pas deviner (vos décisions, vos conventions, vos standards) et retire le reste.
Elle s'appuie sur l'usage réel : 227 stories sur 16 projets et 6 semaines de sessions.

### ✨ Fonctionnel

- **`/forge:plan` et `/forge:implem` remplacent les six skills par track.** Le type (`f`, `r`,
  `t`) vient du dossier de la story ou de l'argument. Les anciens noms redirigent jusqu'en v10.
- **L'implémentation enchaîne toutes les étapes.** Elle ne s'arrête que sur un problème de
  conception, une QA rouge irréparable ou un choix que le plan n'avait pas prévu. Les étapes se
  cochent dans le plan, et les écarts y sont consignés avec leur raison.
- **Ateliers plus courts.** Pitch, plan, vision, backlog et ADR présentent d'abord leurs
  hypothèses, posent 3 ou 4 vraies questions, puis écrivent sans attendre de « go ».
- **Mode découverte dans `/forge:feature-pitch`** : un besoin flou n'est plus refusé, il est
  creusé. `feature-interview` et `brief.md` disparaissent.
- **Petites stories** : `/forge:implem` accepte une feature qui n'a qu'un pitch.
- **`/forge:release` ferme la story en une passe** : sur un working tree sale, il commite
  d'abord, puis amende ce commit avec la version et le tag. Une seule confirmation.
- **`/forge:sync`** ne réécrit plus le plan, qui garde l'intention. Il marque la story livrée,
  coche la ligne du backlog, déplace la dette dans `product-backlog.md § Dette` et propose
  chaque leçon comme règle.
- **Kill switch facultatif** en évolution technique : une ligne « `git revert` » suffit quand rien
  de plus n'est justifié.
- **`forge/stack.md` ne recopie plus les manifestes** : il consigne l'exploitation (hébergement,
  environnements, secrets, CI).
- **`AGENTS.md`** n'injecte plus les principes Karpathy et gagne une section « Environnement de
  test ».

### 🔧 Technique

- **Plus de `metadata.json`.** Le titre vient du H1, les dates de git, le lien backlog d'une
  ligne d'en-tête du pitch, et la livraison de `> **Statut** : livrée` dans le commit.
  `git log -S` et `git tag --contains` retrouvent le commit et la version. Les fichiers existants
  peuvent rester en place, inertes.
- Supprimés : `doc-feature`, `test-scenario`, `backfill-metadata`, et les références
  `story-metadata.md`, `next-step.md`, `legacy-docs.md`, `stacks/_detection.md` et
  `stacks/symfony.md`. Ce dernier imposait des conventions fausses sur les projets réels.
- Templates raccourcis : le pitch perd « Alignement vision », « User Stories » et « Utilisateurs
  concernés », le plan perd ses tableaux exhaustifs de fichiers, la review perd « Points
  positifs ».
- Ton réécrit sans emphase. Le plugin passe d’environ 12 200 à 4 500 lignes. La doctrine
  d'écriture des skills vit dans `.claude/rules/plugin.md`.
- Migration d'un projet resté sous `docs/` : `/forge:migrate-forge`, conservé dans la v9.

## [8.4.0] - 2026-12-09 — Commande suivante annoncée

### ✨ Fonctionnel

- **La commande suivante annoncée en fin de passe** — chaque skill qui produit un livrable se
  termine par un bloc « Suite » : une commande recommandée, préfixée `/forge:` et prête à copier
  avec le slug réel de la story, plus au plus deux alternatives conditionnelles.
- **`/forge:help` réécrit** — une table « situation → commande » dit quoi taper selon où l'on en
  est. Le README et le site (« Quelle commande maintenant ? ») reprennent la même table.

### 🔧 Technique

- Référence partagée `next-step.md` : convention du bloc « Suite » et table des transitions,
  alignée sur la table « Reprendre par » de `status`.
- `tools/check-skill-refs.py` refuse toute commande citée sans préfixe `/forge:` ou visant un
  skill inexistant. Il se lance en local, sans CI.

## [8.3.1] - 2026-11-17 — Git, source des versions publiées

### ✨ Fonctionnel

- **Des versions publiées lues dans git** — le standard `documentation/` gagne une section
  « Versions publiées ». Une page a une nouvelle version publiée à chaque commit où elle est
  `validee` et où son texte a changé. Les versions sont numérotées de V1 à Vn et suivent la page
  quand elle est renommée. Tant qu'une page est en relecture, sa dernière version validée reste en
  ligne. L'outil de lecture reconstruit toute la documentation à partir du dépôt.
- **Le statut écrit fait foi** — une page validée que l'on modifie repasse à `a-relire` et perd
  `validee_par` et `validee_le`. L'état calculé « à revalider » et l'empreinte de page
  disparaissent. Les empreintes de bloc restent, mais ne servent plus qu'à la relecture.

### 🔧 Technique

- Les images sont versionnées dans git, sans LFS ni URL externe, et partent dans le même commit
  que la page qui les utilise. Le champ `empreinte` est retiré du frontmatter : un outil qui le
  trouve l'ignore.
- `/forge:user-doc` et sa référence `page-metadata.md` sont réalignés sur ces règles.

## [8.3.0] - 2026-11-17 — Standard de documentation utilisateur

### ✨ Fonctionnel

- **Un standard pour le dossier `documentation/`** — nouvelle référence partagée
  `references/documentation-standard.md` (version 1), le contrat entre `/forge:user-doc`, le projet
  et les outils de lecture et de relecture. Frontmatter au maximum : `title`, `description`, `type`
  (`explication`, `guide`, `reference`, `tutoriel`, `sommaire`), `public`, `ordre`, `statut`. La
  hiérarchie est celle des dossiers, chacun avec son `index.md`, et l'ordre de lecture un champ
  `ordre:` : plus de fichier de navigation propre à un outil. Le nom du produit et ses profils de
  lecteurs sont dans l'en-tête de `documentation/index.md`, avec `standard: 1`. Aucune navigation
  n'est écrite dans les pages (fil d'Ariane, page suivante, sommaires, pages par profil) :
  l'outil de lecture la calcule, comme l'historique, tiré de git. Ce que le standard laisse au
  projet (organisation, gabarits, moyen de capture) va dans `documentation/_conventions.md`.
- **Une relecture bloc par bloc, tracée dans le dépôt** — statuts `brouillon`, `a-relire`,
  `a-reprendre`, `validee`, et « à revalider » calculé par empreinte. Chaque bloc (paragraphe,
  liste, capture, encadré…) a son empreinte ; une relecture laisse une trace
  `documentation/_relecture/<page>.yml` (validé, modifié, refusé, annoté), non publiée, et la
  relecture suivante ne redemande une décision que sur les blocs changés.
- **`/forge:user-doc` écrit au standard** — les pages se rangent dans l'organisation du projet
  (dossier, `ordre`, `public` proposés au plan), les images dans `img/`, et chaque page part
  `a-relire`. Les captures passent par le moyen que déclare le projet (des specs Playwright, par
  exemple), le manifeste `captures.yml` restant le moyen par défaut.
- **`/forge:user-doc --theme <dossier>`** — documente une zone de l'application sans story, à
  partir du code livré, du glossaire et des pages déjà présentes : la voie pour une documentation
  écrite après coup.
- **`/forge:user-doc --reprendre [page]`** — traite les demandes de réécriture de la relecture :
  retrouve chaque bloc annoté par son empreinte, vérifie l'annotation contre le code, réécrit le
  bloc seul, note `reprise: faite` et renvoie la page `a-relire`.

### 🔧 Technique

- **Changement de format** : `created`, `updated` et `history` disparaissent du frontmatter (git
  les donne), les dossiers par type (`tutorials/`, `how-to/`…), `assets/<feature>/` et l'index
  `README.md` à marqueur aussi. Sur une documentation à l'ancien format, `/forge:user-doc`
  s'arrête et propose une migration à cadrer par `/forge:tech-plan` plutôt que de mélanger les
  deux formats.
- Contrat de frontières : `documentation/**` reste écrit par `user-doc`, et, hors forge, par
  l'outil de relecture du projet pour les décisions et la validation.

## [8.2.0] - 2026-11-16 — Release en une seule validation

### ✨ Fonctionnel

- **`/forge:release` va au bout en une fois** — quand le dernier commit est déjà poussé, la
  release ne s'arrête plus en demandant de relancer avec `--commit` : elle passe d'elle-même par
  un commit dédié `chore(release): vX.Y.Z`, l'annonce dans sa proposition et continue. Toutes les
  questions sont regroupées dans cette proposition unique (version, titre, CHANGELOG, fichiers de
  version, stories, mode de commit, push, release GitHub) : un seul « oui », puis le tag, le push
  atomique et la release GitHub s'enchaînent sans autre arrêt. `/forge:commit --no-push` avant
  reste le déroulement idéal, pour que le tag pointe sur le commit de la feature ; `--commit`
  force désormais le commit dédié même sur un commit encore local.

## [8.1.0] - 2026-11-15 — Glossaire & release sans commit

### ✨ Fonctionnel

- **Nouveau skill `/forge:glossary` : le glossaire fonctionnel de l'application** — il écrit
  `forge/glossaire.md` pour les personnes qui ne lisent pas le code : utilisateurs, nouveaux
  arrivants, support, direction. Une seule règle commande le reste : n'y entre que ce qu'on peut
  rencontrer à l'écran. Chaque terme est vérifié dans les templates et les traductions, puis
  défini avec le libellé exact de l'interface, même quand les documents de conception emploient un
  autre mot. Les noms de code, les références internes, les données jamais affichées, les
  maquettes et le backlog non livré n'y entrent pas. Une notion en cours de développement est
  soumise à l'utilisateur, qui choisit de l'inclure, de la marquer « à venir » ou de la retirer.
- **Un glossaire qui se lit dans l'ordre de l'application** — les sections suivent l'ordre où un
  utilisateur découvre les notions (rôles, objets, statuts, actions, indicateurs), et se terminent
  par les menus, relevés dans le code avec leurs conditions de rôle. Les calculs s'expliquent par
  un exemple chiffré, jamais par une formule, et chaque définition dit qui voit quoi quand cela
  dépend du rôle.
- **Mise à jour ciblée** — le skill repart de la date de l'en-tête et relit ce qui a changé depuis
  (commits, stories livrées, libellés nouveaux), puis n'ajoute, ne corrige ou ne retire que les
  définitions concernées. Les incohérences de vocabulaire relevées en chemin sont listées avec la
  correction proposée et le skill qui peut l'appliquer, sans être corrigées d'office.
- **Un glossaire tenu à jour à chaque clôture** — une fois le glossaire créé, `/forge:sync` le met à
  jour à la fin de chaque story, comme la vision, le backlog et la stack : les libellés visibles
  que la story ajoute, renomme ou retire sont reportés sans question, et ce qui demanderait un
  arbitrage reste signalé dans son compte rendu. `/forge:glossary` sert à le créer et à le
  reprendre en entier.
- **Une release sans commit de release** — `/forge:release` n'ajoute plus de commit
  `chore(release)` : il inscrit le `CHANGELOG.md`, la version et la release des stories dans le
  dernier commit encore local, par `--amend`, et pose le tag sur ce commit, celui de la feature. Le
  commit et le tag partent ensemble (`git push --atomic`) : jamais de tag publié sans son commit.
  Le déroulement devient `/forge:commit --no-push`, puis `/forge:release`. Si le commit est déjà
  poussé, il n'est plus amendable : la release s'arrête et propose `--commit`, qui retombe sur un
  commit dédié.
- **La livraison s'inscrit dans le commit qui livre** — `/forge:commit` écrit la livraison dans le
  `metadata.json` des stories **avant** de committer, et l'embarque dans le même commit. Plus de
  commit « renseigner la livraison » après coup, plus de `metadata.json` modifié qui traîne dans
  le working tree après un push.
- **Le site présente les 28 skills** — `/forge:glossary` sur la vitrine, dans la documentation et
  dans `llms.txt`. L'encadré « Un artefact, un seul écrivain » liste désormais toutes les
  exceptions de co-écriture.

### 🔧 Technique

- Contrat de frontières : `forge/glossaire.md` appartient à `glossary`, rangé dans la famille
  Clôture, et rejoint les documents projet que `sync` co-écrit selon la grammaire du propriétaire.
  Cinquième exception de co-écriture : à la création seulement, une ligne de renvoi vers le
  glossaire dans le README, l'`AGENTS.md` (ou le `CLAUDE.md` à défaut), la vision et le backlog,
  posée par `Edit` ciblé, validée avant écriture, sans toucher leur changelog.
- Métadonnées de story, **schéma v3** : `delivery` vaut `{ date, release }`. Un commit ne pouvant
  contenir son propre SHA (un `--amend` ou un rebase le changerait), `delivery.commit` n'est plus
  écrit à la livraison ; le commit se retrouve par
  `git log --follow --format=%h -G'"delivery"' -- <metadata.json> | tail -1`. Les fichiers v1/v2
  restent valides : leur `delivery.commit` fait foi, et `/forge:backfill-metadata` continue de
  l'écrire, puisqu'il désigne un commit passé. La preuve de livraison lue par `product-backlog`,
  `sync`, `status`, `user-doc` et `glossary` devient « `delivery` présent ».
- **Forge Board** : une story v3 livrée sans release n'a ni `commit` ni `release` ; un Board qui
  n'a pas été mis à jour pour lire `delivery.date` l'affiche comme non livrée.

## [8.0.1] - 2026-11-14 — Transition v8 consolidée

### ✨ Fonctionnel

- **Livrer un projet pas encore migré sans perdre la trace de livraison** — sur un projet resté
  sous `docs/`, `/forge:commit` et `/forge:release` livrent normalement, mais ne peuvent pas
  inscrire la livraison dans les `metadata.json` des stories. Ils le signalent désormais dans leur
  résumé, au lieu de sauter l'étape sans rien dire, et renvoient vers `/forge:migrate-forge` puis
  `/forge:backfill-metadata`, qui reconstruit cette trace depuis git.
- **Le site présente les 27 skills de la v8** — `/forge:user-doc` et `/forge:migrate-forge` sur la
  vitrine, dans la documentation et dans `llms.txt`, un encadré « Passer de Forge 7 à Forge 8 » et
  une entrée de dépannage. Le site précise aussi que le Forge Board lit encore `docs/story/` : un
  projet migré n'y apparaît qu'une fois le Board mis à jour.

## [8.0.0] - 2026-11-14 — De docs/ à forge/

### ✨ Fonctionnel

- **BREAKING — l'atelier forge quitte `docs/` pour `forge/`** — vision, stack, backlog produit,
  stories, ADR et feature-maps vivent désormais sous `forge/` (`forge/story/NNN-f-slug/`,
  `forge/adr/NNNN-slug.md`, `forge/stack.md`…). `docs/` était un nom générique : il se confondait
  avec la documentation propre au projet. Le pipeline a maintenant son propre dossier, et la
  documentation pour les utilisateurs du produit garde le sien, `documentation/`. Tous les skills
  lisent et écrivent sous `forge/`, et seulement là.
- **Nouveau skill `/forge:migrate-forge` : la transition en une commande** — sur un projet resté
  sur `docs/`, il déplace l'atelier par `git mv` (l'historique de chaque fichier est conservé),
  réécrit le préfixe des chemins dans les documents déplacés, et propose une par une la correction
  des références restantes : `AGENTS.md`, `CLAUDE.md`, `paths:` des règles `.claude/rules/`, CI. Le
  plan complet est montré avant le premier déplacement (`--dry-run` pour s'arrêter là), les
  collisions comme deux stories au même numéro sont arbitrées par l'utilisateur, les `metadata.json`
  ne sont pas touchés comme une passe, et rien n'est commité.
- **Un projet non migré est arrêté net** — plutôt que de créer un `forge/story/001-…` à côté d'un
  `docs/story/` existant (compteur reparti de zéro, vision et stack réécrites à vide), les skills
  détectent l'ancienne convention au démarrage et renvoient vers `/forge:migrate-forge`.
  `/forge:status` le signale en tête du point sans s'arrêter.

- **Nouveau skill `/forge:user-doc` : documentation fonctionnelle des features** — étape
  optionnelle du track feature, entre `/forge:sync` et `/forge:commit`. Il transforme une story
  `f-` livrée en pages destinées aux utilisateurs du produit, sous `documentation/`, selon la
  méthode **Diataxis** : une référence (registre de tous les cas, messages cités mot pour mot), un
  guide pratique par objectif utilisateur, un tutoriel si la feature ouvre un nouveau parcours,
  une explication si un pourquoi conditionne l'usage. Une page ne mélange jamais deux types.
- **Exhaustivité par construction** — une matrice de cas numérotés (`C01`…) est passée catégorie
  par catégorie (parcours nominaux, variantes, permissions, saisies invalides, états vides,
  limites, transitions, effets visibles ailleurs, annulation, erreurs, paramétrage, hors
  périmètre), chaque cas prouvé par le code livré ou le pitch. Chaque cas est documenté ou exclu
  avec sa raison, et la couverture est comptée en clôture.
- **Captures prises dans l'application** via Playwright MCP ou Chrome DevTools MCP, sur
  l'environnement local décrit dans l'`AGENTS.md`. La campagne est déléguée à un sous-agent pour
  garder les snapshots hors de la session. Un manifeste `captures.yml` par feature décrit comment
  reproduire chaque image. Un comportement observé qui contredit l'attendu n'est pas documenté :
  il est renvoyé vers `/forge:sync` ou `/forge:feature-implem`.
- **Documentation vivante et traçable** — trois modes (Création, Enrichir quand une nouvelle story
  étend la feature, Rafraîchir quand l'interface a changé). Chaque page porte un frontmatter
  (`stories`, `cases`, `history`). Comme elle part dans le commit de livraison, `git log --follow`
  et l'historique GitHub la relient au code qu'elle décrit. Les captures reprises gardent leur
  nom, si bien que le diff GitHub montre l'image avant/après.

### 🔧 Technique

- Contrat de frontières : `documentation/**` a pour écrivain unique `user-doc`, rangé dans la
  famille Clôture. Convention de métadonnées de story : nouvelle entrée `Documentation`, écrite
  seulement tant que la story n'est pas livrée, pour ne pas fausser le `delivery` posé par
  `commit`.
- Principes Diataxis adaptés en français depuis le skill `diataxis` de Romain Lespinasse
  (licence MIT, attribution dans `user-doc/references/diataxis.md`).
- Nouvelle référence partagée `references/legacy-docs.md` : la garde « ancienne convention »,
  appliquée par `_detection.md` (treize skills) et en tête des neuf skills qui n'y passent pas
  (`sync`, `stack`, `status`, `user-doc`, `doc-feature`, `backfill-metadata`, `agents-md`,
  `rules`, `grill`). Seuls `docs/story/`, `docs/vision.md`, `docs/stack.md` et
  `docs/product-backlog.md` la déclenchent : un `docs/adr/` seul (log4brains, ADR maison) n'est pas
  pris pour un atelier forge.
- Contrat de frontières : quatrième exception de co-écriture, l'atelier entier, que
  `migrate-forge` déplace sans le rédiger (préfixe de chemin seul, pas une passe de story, aucun
  commit), et nouvelle famille **Maintenance**. Le catalogue des zones de `/forge:rules` distingue
  `forge/**/*.md` (atelier) et `documentation/**/*.md` (doc utilisateur).
- Le template Symfony de `/stack` peut encore apporter un `docs/adr/` : son ADR d'exemple est
  désormais rangé dans `forge/adr/`, et aucun `docs/` n'est recréé.

## [7.4.0] - 2026-11-13 — Modèle et effort par skill

### ✨ Fonctionnel

- **`/forge:commit` et `/forge:test-scenario` tournent en sous-agent isolé** (`context: fork`, sur
  Sonnet) — le commit ne relit plus tout le contexte de la story pour un diff qu'il lit lui-même,
  et les snapshots du navigateur, très volumineux, ne s'accumulent plus dans la session
  principale. Un sous-agent ne peut pas interroger l'utilisateur : là où ces skills demandaient un
  arbitrage (secret détecté, découpage, conflit de rebase, environnement manquant, étape échouée),
  ils s'arrêtent et rendent un bloc `## Arbitrage requis`, tranché par la session principale.
  `test-scenario` exige désormais le scénario en argument.

### 🔧 Technique

- **Modèle et effort réglés par skill** — chaque skill déclare le couple `model` / `effort` qui
  donne le meilleur rapport qualité / tokens, selon deux contraintes : un réglage de frontmatter
  ne vaut que pour le tour d'invocation, et changer de modèle en cours de session fait perdre le
  cache. Sonnet là où le travail est mécanique et le contexte petit (`status`, `stack`, `release`,
  `doc-feature`, `backfill-metadata`) ; Haiku pour `help` ; effort `medium` pour les tours sans
  conception (`product-backlog`, `agents-md`, `rules`, `feature-interview`, `adr`,
  `refactor-implem`, `sync`). Les ateliers de conception, les implems, `review` et `estimate`
  héritent du réglage de session.

## [7.3.0] - 2026-11-02 — Phase 0 tenue à jour

### ✨ Fonctionnel

- **`/forge:sync` remet à jour le backlog et la vision quand ils existent** — la passe sur les
  documents projet n'est plus facultative : chaque document présent est passé à chaque clôture et
  apparaît dans le compte rendu, modifié ou « à jour ». Un document absent est sauté, jamais créé.
- **Backlog : réconciliation complète** — `sync` applique la procédure d'avancement de
  `/forge:product-backlog` à toutes les lignes, plus seulement à celle de la story courante. Les
  cases, les états, les compteurs d'horizon et la §Couverture sont recalculés. Une livraison
  committée depuis le dernier passage est rattrapée, une case cochée à la main sans preuve est
  décochée. Les stories orphelines et les lignes fantômes sont signalées, jamais corrigées
  d'autorité. Le périmètre (nouvelle capacité, pitch de ligne réaligné) reste retouché sur preuve
  de la story.
- **Vision : passe section par section** — une grille fixe ce qu'une story peut faire bouger :
  jalon d'horizon annoté « atteint » quand toutes ses lignes de backlog sont livrées, pointeur de
  §Notes annoté de sa story, audience et valeur enrichies, principe ou anti-objectif édité sur
  trace. Le statut d'une hypothèse ne bouge que sur une mesure consignée. Le problème, la North
  Star, les seuils et le signal d'arrêt ne sont jamais touchés : c'est un Pivot.
- **`/forge:status` vérifie l'`AGENTS.md`** — la ligne « Décor » relève l'`AGENTS.md` et le
  `CLAUDE.md` racine et signale un `AGENTS.md` ignoré par Claude Code, un pont `@AGENTS.md`
  absent ou un `CLAUDE.md` seul. Chaque état non conforme oriente vers `/forge:agents-md` ; le
  contenu des fichiers n'est pas jugé.

### 🔧 Technique

- **Changelog des documents projet au format natif** — `sync` écrivait une liste de lignes datées
  là où `vision.md` et `product-backlog.md` portent une table. Il suit désormais le format de
  chaque document, sans jamais le convertir.

## [7.2.1] - 2026-10-19 — agents-md et release à leur place dans le pipeline

### ✨ Fonctionnel

- **`/forge:agents-md` rejoint la phase 0** — l'`AGENTS.md` fait partie du décor de projet, au même
  titre que la vision, le backlog et la stack. Il se lance après `/forge:stack` et `/forge:vision`,
  qu'il réutilise. C'est là que les skills d'implémentation lisent les commandes de build, de test
  et de QA.
- **`/forge:release` ferme la phase 3** — il vient après `/forge:commit` et reste optionnel : on le
  lance quand on publie une version, pas à chaque story. Les deux skills quittent les utilitaires
  dans `/forge:help`, l'inventaire, le site et sa documentation.

## [7.2.0] - 2026-10-14 — Du CLAUDE.md à l'AGENTS.md

### ✨ Fonctionnel

- **BREAKING — `/forge:claude-md` devient `/forge:agents-md` : des instructions projet lisibles par
  tous les agents** — l'ancienne commande disparaît. `/forge:agents-md` écrit l'`AGENTS.md`
  racine, le format ouvert que lisent Codex, Cursor, Copilot et, depuis la v2.1.277, Claude Code.
  Tout le contenu y vit : nature, stack, architecture, commandes, conventions, principes de
  travail. Le `CLAUDE.md` n'est plus qu'un pont : `@AGENTS.md` en première ligne, puis seulement
  ce qui nomme un mécanisme de Claude Code (renvoi vers `.claude/rules/`, hooks, serveurs MCP).
  Le pont est nécessaire, pas cosmétique. Claude Code ignore `AGENTS.md` dès qu'un `CLAUDE.md`
  ou un `CLAUDE.local.md` existe, et certaines sessions (Bedrock, Vertex, télémétrie désactivée)
  ne le lisent jamais. L'import couvre tous ces cas sans double lecture.
- **Mode Migration** — un `CLAUDE.md` existant est trié ligne à ligne entre les deux fichiers,
  tri montré et validé avant écriture, contenu déplacé sans être réécrit. Le skill prend aussi en
  charge un `git mv` qui garde l'historique, la fusion avec un `AGENTS.md` déjà présent (cas
  fréquent où l'`AGENTS.md` n'était en réalité jamais lu) et le remplacement d'un lien
  symbolique `CLAUDE.md → AGENTS.md`.
- **`/forge:rules` élague `AGENTS.md`** — ce qui part en règle en est retiré, et le renvoi vers
  `.claude/rules/` va dans le pont : seul Claude Code charge ces règles. La synthèse signale que
  ce retrait prive aussi les autres agents de la convention. Si l'équipe travaille avec d'autres
  agents, l'utilisateur peut garder la section.

### 🔧 Technique

- **Les skills lisent `AGENTS.md`, à défaut `CLAUDE.md`** — plans, implems, review, ateliers et
  `test-scenario`. La préséance de `references/stacks/_detection.md` devient
  `.claude/rules/` > `AGENTS.md` / `CLAUDE.md` > références stack. Le contrat de frontières
  attribue `AGENTS.md` et le pont à `agents-md` (+ `rules` en soustraction). Inventaire, manifeste
  et site sont alignés.

## [7.1.0] - 2026-10-12 — Passer au gril

### ✨ Fonctionnel

- **Les ateliers challengent en arbre de décision** — `/forge:feature-pitch`, les trois plans,
  `/forge:vision` (Création, Pivot) et `/forge:adr` ne parcourent plus leurs axes comme une
  checklist, deux ou trois thèmes par tour. Ils remontent l'arbre des décisions : un round ne
  pose que les questions dont les prérequis sont tranchés, chaque question arrive avec une
  **réponse recommandée** et sa raison, ce que le dépôt dit déjà est lu plutôt que demandé, et
  une ligne d'état montre les branches encore ouvertes. Dire « on rédige » reste possible à tout
  moment : les branches laissées ouvertes partent en `## Questions ouvertes`, avec leur
  recommandation. Sur un projet réel, une partie des écarts relevés en clôture (une règle métier
  changée en cours d'implémentation, un cas limite trouvé par la review) étaient des branches
  que le cadrage n'avait jamais parcourues.
- **Nouveau `/forge:grill`** — passe au gril une idée, une décision ou un `pitch.md` / `plan.md`
  existant, avec la même méthode, jusqu'à une compréhension partagée. Il n'écrit aucun fichier :
  il rend une synthèse (tranché, lu dans le code, contredit, resté ouvert) et nomme le skill
  propriétaire qui l'intégrera. Le moment le plus rentable : entre le plan et l'implémentation,
  dans une session neuve. Inspiré du skill `grill-me` de Matt Pocock.

### 🔧 Technique

- **Référence partagée `references/grilling.md`** — la méthode de challenge (arbre, recommandation,
  dépôt d'abord, frontière visible, où s'arrête une branche selon le document), chargée par les
  six ateliers et par `grill`. Les guides `## Questions ouvertes` des quatre templates
  accueillent la recommandation, et `grill` rejoint la famille « Vérification » du contrat de
  frontières (aucun fichier écrit).

## [7.0.0] - 2026-10-12 — Clôture en une passe

### ✨ Fonctionnel

- **BREAKING — `/forge:report` disparaît, `/forge:sync` fait la clôture en une passe** — sur un
  projet réel (14 stories), les deux skills lisaient le même diff, l'un pour relever les écarts,
  l'autre pour les réaligner, et environ 70 % du `report.md` recopiait ce qui existait déjà : le
  périmètre livré (identique au §Périmètre du plan réaligné et au commit), les critères (copiés du
  pitch, où ils n'étaient jamais cochés), la stratégie de test, le verdict de review. `sync` relève
  désormais lui-même les écarts, prend leur *pourquoi* là où il est né (checkpoints et entrée
  `Implémentation` de l'implem, findings de la review) et ne pose de question que pour un élément
  prévu non livré sans raison tracée. La clôture devient `review → sync → commit`.
- **Les critères se cochent là où ils vivent** — `sync` coche les critères d'acceptation dans le
  `pitch.md` et les critères de sortie dans le `plan.md`, sur preuve. Ils ne sont plus recopiés
  nulle part.
- **Un `report.md` mince, écrit par `sync`** — il ne garde que ce qui n'a aucune autre place : les
  écarts (avec une colonne « Réaligné dans »), le non-livré, la dette, les leçons. Plus de
  §Périmètre livré, de §Tests, de §Critères ni de pourcentage de conformité : la §Synthèse donne
  des compteurs. Pas de report du tout pour une story conforme et sans dette. Les reports existants
  restent lisibles : `sync` les lit comme source d'écarts sans en migrer le format.
- **Les leçons servent enfin** — une leçon restée dans un `report.md` n'était relue par aucune
  session. `sync` propose désormais `/forge:rules` en clôture quand une leçon s'applique à une
  zone de fichiers, avec les mêmes règles anti-bruit que la proposition d'ADR.
- **`review.md` n'est conservé que si un point reste ouvert** — un finding non coché, une réserve
  arbitrée ou une vérification « hors review » avant déploiement. Un fichier tout coché au verdict
  positif ne disait rien qu'un commit ne dise déjà. Sinon la review le supprime (s'il n'est pas
  encore suivi par git) et sa trace — statut, findings corrigés — vit dans l'entrée `Review` du
  `metadata.json`.

### 🔧 Technique

- **Descriptions de `metadata.json` courtes** — une phrase (repère : 200 caractères) qui dit le
  résultat de la passe, sans répéter les entrées précédentes. Deux exceptions argumentées :
  `Implémentation` énumère ses écarts et leur raison, `Review` ses findings corrigés — ce sont
  les traces où `sync` cherche le pourquoi. Le type `Report` reste valide en lecture pour les
  stories antérieures ; aucune passe n'en produit plus.
- **Une story n'est plus « livrée » parce qu'un `report.md` existe** — le report est écrit avant
  le commit. `status`, la réconciliation de `product-backlog` et la charte s'appuient sur les
  entrées `Review`/`Sync` du changelog et sur `delivery`. (Le Forge Board applique la même règle
  dans son dépôt.)
- **Charte, contrat de frontières et références alignés** — `report.md` change de propriétaire
  (`sync`), la matrice des documents pose qu'un document n'est écrit que s'il a quelque chose à
  garder et que rien ne se recopie d'un document à l'autre ; huit skills (et non plus neuf)
  proposent un ADR.

## [6.12.0] - 2026-10-12 — doc-feature aligné sur stack.md

### ✨ Fonctionnel

- **`/forge:doc-feature` lit `docs/stack.md`** — il était le seul à ignorer la cartographie
  produite par `/forge:stack` et rescannait `composer.json` / `package.json` à chaque lancement.
  Il suit désormais la même logique que les skills du workflow : stack déjà établi dans la
  session, sinon chargé depuis `docs/stack.md`, et détection depuis les manifestes seulement en
  dernier recours. La ligne affichée dit d'où vient le stack.

## [6.11.0] - 2026-09-29 — Stack chargé sans redétection

### ✨ Fonctionnel

- **Le stack n'est plus « détecté » quand il est simplement lu** — les skills du workflow
  annonçaient une « détection du stack » même quand elles se contentaient de lire `docs/stack.md`,
  laissant croire à un scan coûteux. La procédure partagée distingue désormais trois cas :
  stack déjà établi dans la session, **chargement** depuis `docs/stack.md`, **détection** depuis
  `composer.json` / `package.json`. La ligne affichée dit d'où vient le stack (« chargé depuis
  `docs/stack.md` », « détecté via `composer.json` »), et les titres de phase parlent de « stack du
  projet ».
- **Plus de relecture dans une même session** — enchaîner `/forge:feature-pitch` puis
  `/forge:feature-plan` ne relit plus `docs/stack.md` ni les références framework déjà en contexte.
  Seules exceptions : un `docs/stack.md` modifié entre-temps, ou un contexte résumé qui a perdu le
  contenu des références.
- **Un framework sans référence dédiée ne déclenche plus de question** — si `docs/stack.md` déclare
  un autre framework que Symfony ou Sylius, le stack est connu : la skill s'appuie sur `stack.md`
  sans demander à l'utilisateur ce qu'il utilise.

## [6.10.0] - 2026-08-05 — Avancement plus précis

### ✨ Fonctionnel

- **Le backlog produit affiche son avancement** — `docs/product-backlog.md` ne décrivait qu'un
  périmètre : on ne voyait pas, en le lisant, ce qui était livré. Le backlog priorisé devient une
  **liste à cocher** — une case par ligne, l'état sur une ligne dessous, un compteur `n/N livrées`
  par horizon. Le format liste n'est pas une préférence : une case Markdown n'est rendue qu'en
  début d'item de liste, jamais dans une cellule de tableau. Les 7 champs d'une ligne (slug, pitch,
  capacités, parcours, dépendances, justification vision) sont tous conservés.
- **L'avancement est dérivé, jamais saisi** — une case ne se coche que sur la preuve d'un
  `delivery.commit` dans le `metadata.json` d'une story rattachée. Ni la parole de l'utilisateur,
  ni une case cliquée à la main sur GitHub ne cochent quoi que ce soit : la passe suivante les
  recalcule. Les états intermédiaires (« cadrage technique fait », « implémentation en cours »,
  « clôture en cours »…) reprennent le **vocabulaire de `/forge:status`** — il n'y a pas deux
  vocabulaires d'avancement dans forge.
- **`/forge:product-backlog` réconcilie en ouverture de session** — nouvelle Phase 0bis : avant
  toute discussion de périmètre, il apparie les stories, recalcule les cases, et signale les
  écarts (case cochée sans preuve, livraison non reflétée, story orpheline, ligne fantôme). Il
  propose aussi la conversion des backlogs encore au format tabulaire — mécanique, sans perte.
- **`/forge:sync` coche la ligne qu'il vient de synchroniser**, avec un format enfin défini : sa
  Phase 5 disait « proposer de la marquer livrée » sans qu'aucun champ n'existe pour l'écrire.
- **`/forge:status` affiche l'avancement du décor** — la ligne « Décor » du point de situation
  reporte les compteurs par horizon. Il les **lit**, ne les recalcule pas (lecture seule stricte),
  et signale une contradiction entre ses relevés et un compteur plutôt que de la corriger.

### 🔧 Technique

- **`metadata.json` passe en schéma v2** — un champ `backlog` facultatif porte le slug de la ligne
  de backlog dont la story est issue. Le lien vit **côté story**, pas côté backlog : aucun skill de
  cadrage n'a ainsi besoin d'écrire dans `product-backlog.md`, qui reste la propriété de
  `/forge:product-backlog` (+ `/forge:sync`). Écrit par `/forge:feature-pitch` quand la ligne a été
  retrouvée, reconstructible par `/forge:backfill-metadata` sous preuve stricte (slugs égaux, ou
  confirmation explicite de l'utilisateur). Rétrocompatible : un fichier en `version: 1` reste
  valide en lecture, il se lit comme une story non rattachée.
- **Pourquoi un champ plutôt qu'un rapprochement par slug** — le slug d'une ligne de backlog est
  *pressenti*, et `/forge:feature-pitch` a explicitement le droit de l'affiner au cadrage. Un
  appariement par comparaison de chaînes serait donc faux un jour sur N, et un appariement faux
  coche la mauvaise ligne — pire qu'une absence d'avancement.
- **La charte de format couvre la ligne de backlog** — `document-format.md` §6 en fixe la structure
  normative et renvoie au catalogue fermé des états, défini une seule fois dans le template de
  `product-backlog`. La section « Couverture » est déclarée **entièrement dérivée**, donc sans
  cases : le même fait n'a qu'une source.
- **Aucun cochage ne produit de ligne de changelog** — le changelog de `product-backlog.md` trace
  le périmètre ; la timeline de livraison vit dans les `metadata.json`. Une ligne par feature
  livrée aurait été du bruit et une métadonnée dupliquée.

- **Forge Board extrait dans son propre dépôt** — l'application Symfony qui vivait à la racine de
  ce dépôt migre vers [`gabrielmustiere/forge-board`](https://github.com/gabrielmustiere/forge-board),
  avec sa documentation forge (`docs/`), ses 9 stories et ses 2 ADR. Ce dépôt ne porte plus que la
  marketplace (`plugins/`, `.claude-plugin/`) et le site public (`site/`). Les entrées de ce
  changelog qui décrivaient l'application sont reprises dans le sien ; les versions qui lui étaient
  entièrement consacrées gardent leur en-tête (les tags git existent) et renvoient vers lui.

## [6.9.0] - 2026-07-30 — Savoir où on en est

### ✨ Fonctionnel

- **Nouveau skill `/forge:status`** — le point de situation quand on rouvre un projet après une
  pause. Il recense les stories de `docs/story/`, déduit pour chacune l'étape atteinte (des
  artifacts présents et de la dernière entrée du `metadata.json`) et sa fraîcheur — active sous
  7 jours, en pause jusqu'à 30, dormante au-delà, auquel cas le plan a pu périmer et se relit
  avant de coder. Il relève l'état du dépôt (branche, working tree, commits depuis le dernier tag)
  en remontant en tête ce qui se perd le plus vite : stash et commits non poussés. Il vérifie
  enfin le décor de phase 0, puis conseille **une** reprise en nommant le skill à taper.
- **Il ne laisse aucune trace** — lecture seule stricte : aucun `.md`, aucun `metadata.json`,
  aucune commande git mutante. `/forge:status` n'est pas une passe du pipeline, il ne rebouge pas
  `updated` et n'apparaît pas dans le changelog d'une story. Le point de situation est périssable :
  le figer dans un document en ferait un document faux le lendemain.
- **Deux arguments** — `/forge:status <slug>` zoome sur une story (ses artifacts, sa timeline
  entrée par entrée, l'écart entre son plan et le working tree) ; `/forge:status --all` inclut les
  stories livrées, pour une revue de fin de cycle ou une préparation de release.

## [6.8.0] - 2026-07-28 — Le code d'abord, le commentaire ensuite

### ✨ Fonctionnel

- **Du code moins commenté** — les trois skills d'implémentation posent désormais une doctrine
  explicite : un commentaire ne se justifie que si l'information ne peut pas vivre dans le code
  (contrainte externe, raison d'un choix non évident, invariant que le typage n'exprime pas). Ce
  qu'un nom de méthode ou une signature dit déjà ne se commente plus. `refactor-implem` y ajoute
  le retrait des commentaires que la restructuration a rendus faux ; `tech-implem` garde le
  feature flag comme exception assumée — rien dans le code ne dit qu'il est temporaire.
- **`/review` traque le commentaire superflu** — nouvel item dans l'axe qualité du code, avec son
  test : supprimer le commentaire mentalement, et voir si on perd une information que le code ne
  porte pas. Le cas inverse est signalé aussi, plus rare et plus grave : le commentaire que le
  diff a rendu faux.
- **`/claude-md` grave la règle dans les projets** — la couche comportementale générée compte un
  cinquième principe, « Le code d'abord, le commentaire en dernier recours ». Tout `CLAUDE.md`
  produit par forge le porte.

## [6.7.1] - 2026-07-27 — Report sans relance de QA

### ✨ Fonctionnel

- **`/report` ne relance plus la qualité** — deux formulations du cas refacto poussaient le skill à
  exécuter tests, analyse statique et build pour « prouver » que le comportement était préservé,
  alors qu'il n'a qu'à constater. Il reprend désormais les résultats consignés par l'implem ou la
  review, et écrit « non mesuré » quand aucun artifact amont ne les porte. La QA reste couverte là
  où elle a du sens : à l'implémentation, puis au commit.

## [6.7.0] - 2026-07-26 — ADR proposés par le pipeline

### ✨ Fonctionnel

- **Les ADR viennent à toi** — neuf skills proposent désormais de graver un Architecture Decision
  Record quand ils voient passer une décision qui le mérite : les trois plans (au cadrage, à
  partir du §Alternatives écartées qu'ils écrivent déjà), les trois `*-implem` (sur un choix
  tranché hors plan — le cas le plus précieux, que rien d'autre ne trace), puis `review`, `report`
  et `sync` à la clôture. La proposition tient en une ligne, arrive en fin de passe et n'attend
  aucune réponse : l'ADR reste écrit par `adr`, et seulement sur demande.
- **`adr` déclenchable par le modèle** — le skill peut désormais être proposé sans être tapé, et
  sa description porte les tournures qui l'appellent naturellement (« documenter cette décision »,
  « pourquoi ce choix », « graver cet arbitrage »).

### 🔧 Technique

- **Nouvelle référence partagée `adr-prompting.md`** — le **test d'ADR-ité** (structurante ·
  coûteuse à inverser · alternative sérieuse écartée · question du futur lecteur, 3 sur 4
  minimum) et les règles anti-bruit (une seule proposition, en clôture, jamais bloquante, rien si
  `docs/adr/` couvre déjà le sujet, silence par défaut) vivent en un seul endroit plutôt que
  dupliqués dans neuf skills.
- **Exception d'invocation automatique documentée** (`skill-boundaries.md` §5) — l'invariant I3
  vaut toujours pour le pipeline ; `adr` en sort parce qu'il n'a aucun voisin dont un classifieur
  pourrait le confondre, et parce qu'un ADR déclenché à contretemps crée un fichier neuf au lieu
  d'écraser un artifact existant. L'exception tombe si un second skill écrit un jour dans
  `docs/adr/`.

## [6.6.0] - 2026-07-26 — Sync autonome

### ✨ Fonctionnel

- **`sync` ne pose plus de questions** — le skill déduit tout seul la story à traiter (dossier en
  cours dans le working tree, à défaut commits non pushés, à défaut story de plus haut numéro dont
  la clôture est engagée), tranche chaque écart entre réaligner, laisser en l'état et escalader,
  puis applique — y compris les retouches ciblées de `vision.md`, `stack.md` et
  `product-backlog.md`. La validation changement par changement laisse place à un **compte rendu**
  avant/après en clôture, qui rend aussi visibles les écarts délibérément non réalignés. Il ne
  reste que quatre situations où l'arbitrage revient à l'utilisateur : divergence stratégique
  (Pivot), contradiction non tranchable entre le report et le code, impact trop lourd pour une
  retouche ciblée, et ambiguïté sur la story visée.
- **`sync --ask`** — le mode pas-à-pas reste disponible à la demande, changement par changement
  (Avant / Après / Raison), pour une story sensible.

### 🔧 Technique

- **Règle de preuve érigée en garantie non négociable de `sync`** — un réalignement ne s'écrit que
  s'il est attesté par une ligne du `report.md`, un hunk du diff ou un fichier lu ; le reste est
  signalé plutôt qu'écrit. C'est ce qui borne l'autonomie, avec la réversibilité : `sync` n'écrit
  que du Markdown et tourne avant `/commit`, donc dans un working tree relisible d'un `git diff`
  et annulable d'un `git checkout`.
- **Contrat de frontières mis à jour** (`references/skill-boundaries.md`) — le deuxième garde-fou
  de la co-écriture des documents projet n'est plus « chaque changement est proposé et validé »
  mais « chaque changement est attesté et restitué ». `help` et `SKILLS.md` alignés.

## [6.5.1] - 2026-07-18 — Droits d'écriture de commit

### 🔧 Technique

- **`commit` — `allowed-tools` complétés** : ajout de `Write` et `Edit`, absents alors que la
  Phase 6 du skill écrit `delivery.commit`, `updated` et le changelog dans le `metadata.json` de
  la story (et le crée au besoin). `commit` déclenchait donc une demande d'autorisation à chaque
  livraison, là où `report` et `sync` — qui écrivent le même fichier — les déclaraient déjà.
  Écrire le champ `delivery` de `metadata.json` est la part légitime de `commit` dans l'exception
  multi-écrivain du contrat de frontières (§3).

## [6.5.0] - 2026-07-18 — Amorçage greenfield dans `stack`

### ✨ Fonctionnel

- **`stack` — cas greenfield** : en mode Création, quand aucune brique technique n'est détectée
  et qu'aucun choix n'a encore été fait, le skill ne grave plus un `docs/stack.md` vide. Il propose
  par défaut d'**amorcer le projet depuis `gabrielmustiere/symfony-template`**, puis **personnalise
  les variables d'identité** au nom du projet (`.symfony.local.yaml`, `.env`, `.env.dev` avec
  régénération de `APP_SECRET`, `compose.yaml`, `README.md`, `CLAUDE.md`). La stack existe alors
  réellement sur disque et est cartographiée par la détection normale.

### 🔧 Technique

- Nouvelle référence `skills/stack/references/bootstrap-template.md` (carte des variables du template
  et procédure de récupération sûre préservant les artefacts forge).
- `stack` : nouvelle Phase 2bis, `allowed-tools` étendus (`git clone`, `cp`, `rm`, `mv`, `php`).

## [6.4.0] - 2026-07-17 — Retrait de report-and-sync

### 🔧 Technique

- **`/forge:report-and-sync` retiré** — l'orchestrateur enchaînait `/forge:report` puis `/forge:sync`, mais aucun skill du pipeline ne peut en invoquer un autre : tous portent `disable-model-invocation: true` (contrat de frontières §5), que l'outil `Skill` refuse. Le contournement — lire puis dérouler leur procédure à la main — restait fragile : le modèle tentait quand même `Skill(forge:report)` en première action. Plutôt que d'entretenir cette indirection, la skill est supprimée ; la clôture s'enchaîne désormais à la main, `/forge:report` puis `/forge:sync`. Le pipeline et son contrat « invocation toujours explicite » restent intacts.

## [6.3.0] - 2026-07-16 — Pipeline en quatre phases

### ✨ Fonctionnel

- **Nomenclature en quatre phases** — le pipeline s'articule explicitement en phases 0 (poser le décor), 1 (cadrer), 2 (implémenter) et 3 (clôturer) ; les trois tracks (feature, refacto, tech) deviennent un second axe qui décide des skills appelées en phases 1 et 2.
- **Clôture réordonnée, commit en dernier** — la phase de clôture suit review → report → sync → commit. Le commit embarque d'un coup le code, le `report.md` et les documents réalignés, au lieu de committer avant de documenter.
- **Vitrine enrichie** — le hero du site gagne une identité terminal (une ligne de commande qui se tape toute seule, un curseur clignotant, une entrée en cascade) et un footer harmonisé sur toute la largeur, à l'image du header.

### 🔧 Technique

- **Skills de clôture alignées sur le working tree** — `report`, `sync`, `review` et `commit` lisent les fichiers en cours de livraison (staged + unstaged + untracked) plutôt que l'historique git, cohérent avec le commit qui passe en dernier.
- **Ordres de skills unifiés** — la clôture et les utilitaires sont dans le même ordre entre l'inventaire du plugin, la page de documentation et `llms.txt`.

## [6.2.1] - 2026-07-15 — Site public & documentation en ligne

### ✨ Fonctionnel

- **Site public [forge.mustiere.fr](https://forge.mustiere.fr)** — une vitrine qui présente le pipeline, les trois tracks et l'inventaire des skills, avec une carte de partage social. Servi en HTTPS, indexable par les moteurs, et lisible par les assistants via un `llms.txt` qui décrit le pipeline en entier.
- **Documentation en ligne** — prérequis, installation pas à pas, concepts (la règle d'or de la validation explicite, les artefacts de `docs/story/`, comment choisir son track, le track fast), référence des skills track par track, configuration des permissions et dépannage. Sommaire navigable, contenu tiré du plugin lui-même — aucune commande inventée.
- **Le plugin est inchangé** — cette version ne touche à aucune skill : rien de nouveau à apprendre, `/plugin marketplace update forge` ne fait que suivre le numéro.

### 🔧 Technique

- **Déploiement GitHub Pages** — un workflow unique vérifie puis publie le site, sur domaine personnalisé avec certificat automatique.
- **Garde-fou de version** — le déploiement échoue si le site annonce une version différente de `plugin.json`, désormais seule source de vérité. La dérive n'était pas théorique : le site a déjà affiché une version périmée sans que rien ne le signale.
- **Intégration continue réduite au site** — les jobs PHP (CS-Fixer, PHPStan, PHPUnit, Playwright) sont retirés : rouges depuis le 4 juillet et Actions désactivées, ils ne garantissaient plus rien. La QA de l'application tourne en local via le Makefile.
- **README recentré** — la documentation vit sur le site ; l'inventaire des skills n'y est plus dupliqué (il avait déjà deux skills de retard). Bannière refaite à la charte du site.
- **Documentation projet réalignée** — `CLAUDE.md` et `docs/stack.md` décrivent le site comme troisième brique du dépôt, et corrigent deux affirmations fausses de longue date sur l'application (direction artistique et niveau PHPStan).

## [6.2.0] - 2026-07-15 — Rules de projet

### ✨ Fonctionnel

- **Nouveau skill `/forge:rules`** — écrit et entretient les **règles projet** dans `.claude/rules/`, un mécanisme natif de Claude Code : des instructions **paths-scopées**, que le harness ne charge que lorsque Claude ouvre un fichier de la zone concernée. Le gain est là et nulle part ailleurs — une règle **sans** `paths` est chargée au lancement avec la même priorité que `.claude/CLAUDE.md`, donc n'apporte rien qu'une section du `CLAUDE.md` n'apporterait déjà. Trois modes (Création / Enrichir / Éditer, le **retrait** faisant partie d'Éditer, parce qu'une règle périmée continue d'être obéie).
- **Deux tests appliqués à chaque règle candidate, et c'est tout le skill.** Le **test du `paths`** : quels fichiers Claude doit-il être en train de lire pour que cette règle serve ? Pas de glob honnête → ce n'est pas une règle de zone. C'est le cas de toutes les règles d'**outillage** (« toujours le binaire `symfony` », « passer par le Makefile ») : lancer une commande n'est pas lire un fichier, donc aucun `paths` ne les déclencherait au bon moment — elles restent dans le `CLAUDE.md`, ou deviennent un **hook `PreToolUse`** si l'utilisateur veut une garantie plutôt qu'un conseil. La **règle de preuve** : une règle ne s'écrit qu'attestée par un fichier, un diff ou un finding — comptée, jamais récitée, et **jamais prescrite plus large que ce qui a été mesuré**.
- **`/forge:rules` retire du `CLAUDE.md` ce qu'il en emporte** — troisième exception assumée du contrat de frontières (§3), **en soustraction seule** : ce qui part en règle en est retiré (le doublon se cherche par le sens, pas par les mots — les règles sont écrites depuis le code et ne reprennent jamais la formulation d'origine), un renvoi de deux lignes le remplace. Un déplacement laissé à moitié produirait exactement le mal que l'invariant I1 veut éviter : deux énoncés de la même convention, qui divergeront. Ajouter, restructurer ou réécrire reste à `/forge:claude-md`.
- **Pas de changelog dans les fichiers de règles**, contrairement à `vision.md`/`stack.md`/`product-backlog.md` : une règle est injectée en contexte à chaque session où son `paths` matche — un historique dedans serait payé en tokens à chaque fois pour un contenu qui n'aide personne à écrire du code. `git log` fait le travail.
- **Préséance posée dans `_detection.md`** : `.claude/rules/` scopées > `CLAUDE.md` > références stack. Les skills n'ont **rien à faire** pour obtenir les règles — le harness les charge ; les lire à la main les payerait deux fois.

### 🔧 Technique

- **Trois pièges de glob documentés dans `references/template.md`**, tous silencieux, découverts en évaluant le skill contre un Claude sans skill : le `*` simple qui ne descend pas dans les sous-dossiers ; le chemin inexistant ; et surtout **les dossiers en point** — `**` ne fabrique jamais un composant commençant par `.`, donc `plugins/**/*` rate `plugins/forge/.claude-plugin/plugin.json`, précisément le fichier que la règle marketplace vise. Le glob n'est pas vide, il a l'air juste, et il rate sa cible.
- **Phase 5 de vérification durcie** : vérifier avec l'outil `Glob`, jamais avec `find`/`ls` (qui **rassurent à tort** — sémantique divergente) ni avec `bash` (qui **alarme à tort** — le bash de macOS est en 3.2, sans `globstar` : `**` y dégénère en `*` et renvoie 0 sur un motif valide). Repli documenté sur `python3 -m glob` ou zsh. Et trois contrôles au lieu d'un : le glob matche-t-il, **couvre-t-il ce que la règle prétend couvrir**, et le scope est-il honnête.
- **Contrat de frontières amendé** : `.claude/rules/**` entre dans la table §2 avec `rules` pour écrivain unique ; `CLAUDE.md` passe à `claude-md (+ rules, voir §3)` ; les « deux exceptions assumées » deviennent trois, la nouvelle étant encadrée par trois garde-fous calqués sur ceux de `sync`.
- **`references/zones-catalog.md`** — catalogue d'amorce des zones par famille de projet (PHP/Symfony, JS/TS, Python, transverses), avec les trois lignes de découpe par ordre de rendement (par sujet, par couche, par nature de fichier) et la liste de ce qui **n'est pas** une zone.

## [6.1.0] - 2026-07-15 — Skills d'implémentation libérés

### ✨ Fonctionnel

- **Les trois skills d'implémentation (`feature-implem`, `refactor-implem`, `tech-implem`) ne déclarent plus d'`allowed-tools`.** Chacune énumérait ~45 outillages de stacks (`composer`, `cargo`, `poetry`, `gradlew`, `k6`…) : une liste infinie par nature, fausse dès le premier projet sortant des stacks prévus, et qui coûtait du contexte à chaque invocation. C'est désormais au `.claude/settings.json` du projet de pré-autoriser son propre outillage — le seul endroit où une décision de stack a sa place.
- **Le corps des skills d'implémentation est réellement stack-agnostique.** Les commandes PHP en dur (`vendor/bin/ecs`, `vendor/bin/phpstan`, `vendor/bin/phpunit`, `npm run build`) laissent place à l'intention (style, analyse statique, build, tests du périmètre) : les commandes se lisent dans le `CLAUDE.md` du projet, la référence stack ou le manifeste de tâches réel — avec consigne explicite de **demander plutôt que deviner** une commande plausible. Idem pour les traces de debug du nettoyage et les `Stack : [symfony | sylius]` des bilans.
- **`/forge:help` et le README documentent la contrepartie.** Une section « Outillage et autorisations » explique que c'est désormais au `.claude/settings.json` du projet de pré-autoriser son outillage — sans quoi Claude Code demande confirmation à chaque commande de build ou de test : fonctionnel, mais bavard. Exemple de configuration fourni, et mention de `permissions.deny` comme seul moyen de poser une interdiction dure.

### 🔧 Technique

- **Correction d'une erreur de fait dans le contrat `skill-boundaries.md`.** Le §4 affirmait qu'un frontmatter sans `allowed-tools` est « illimité — donc il détient l'écriture git sans l'avoir demandée », et le §7 en faisait un point de revue. La doc Claude Code dit l'inverse : `allowed-tools` *« does not restrict which tools are available: every tool remains callable »*. C'est une **pré-autorisation**, pas une allowlist — un `allowed-tools` avare n'a donc jamais défendu l'écriture git, il ajoutait seulement une demande de confirmation. Le §4 gagne une sous-section qui pose le comportement réel et nomme les deux seuls mécanismes contraignants (`permissions.deny` du projet, souverain ; `disallowed-tools`, à portée d'un tour), le §7 cesse de vérifier la présence de la clé et renvoie au vrai contrôle : `git log`.
- Le contrat tranche désormais la règle de rédaction : **ne rien déclarer plutôt qu'une liste de stacks** pour les skills dont l'outillage dépend du projet ; déclaration permise quand l'outillage est fini et connu (`commit`, `vision`) ; `Bash(git:*)` toujours évité chez qui ne livre pas — non comme rempart, mais pour préserver la demande de confirmation qui est le dernier signal avant qu'un skill livre à la place de `commit`.
- `tech-implem` ne s'attribue plus les commits d'instrumentation, de baseline et de retrait du kill switch : ils passent par `/forge:commit`, conformément à I1. `refactor-implem` le faisait déjà pour son commit de verrouillage.
- Les `allowed-tools` des autres skills (`commit`, `release`, `vision`, `adr`, `report-and-sync`…) sont inchangés : courts, finis, et alignés sur de vraies responsabilités.

## [6.0.0] - 2026-07-15 — Chartes de format et de frontières

### ✨ Fonctionnel
- **BREAKING — Une charte de format commune aux 8 documents de story** — nouvelle référence partagée `references/document-format.md`, chargée par les 8 skills producteurs (`feature-interview`, `feature-pitch`, les 3 `*-plan`, `review`, `report`, `estimate`). Elle fixe ce que chaque template appliquait jusqu'ici à sa façon : une **matrice des buts** (un document = un registre, une question, un consommateur), un **en-tête normalisé** (but / registre / story / amont — conservé après commit, contrairement aux blocs guides), un **vocabulaire canonique des sections**, un **squelette commun aux trois plans**, des **formats de table normatifs**, un **catalogue fermé de tags** et des **verdicts en français**. En cas de doute sur un titre ou un format, la charte fait foi.
- **BREAKING — Les trois plans partagent un squelette unique** — `feature-plan`, `refactor-plan` et `tech-plan` produisaient trois dialectes du même document (jusqu'à 3 formats pour lister les fichiers touchés, 2 pour les risques, 3 noms pour la séquence d'exécution). Ils suivent désormais le même ordre de sections ; les spécificités de track deviennent des sections **additionnelles** explicites (`Forme cible` et `Tests de caractérisation` pour un refacto, `Rollback et kill switch` et `Métriques (baseline → cible)` pour une évolution technique).
- **BREAKING — Verdicts de review en français** — `READY TO COMMIT` / `CHANGES REQUESTED` / `NEEDS FIXES` sont remplacés par **PRÊT À COMMITER** / **PRÊT À COMMITER SOUS RÉSERVE** / **CORRECTIONS REQUISES**. La `review.md` ouvre désormais sur sa `## Synthèse` (verdict en tête, plus en pied) — comme `report.md` et `estimate.md` : un document de décision se lit par sa conclusion.
- **La chaîne `plan → report` fonctionne enfin pour les refactos et les évolutions techniques** — le `report.md` confrontait le livré à l'intention avec les tables de `feature-plan` ; un `-r-` (table fichier/lignes/action) ou un `-t-` (liste à puces) ne pouvait pas se confronter ligne à ligne. Les tables de `## Périmètre` sont désormais normatives et identiques dans les 3 plans, le report les reprend + une colonne « Prévu dans le plan ». Idem pour les critères : `## Critères de sortie` est la **section unique** de critères d'un plan, quel que soit le track (un `tech-plan` en avait deux).
- **Étanchéité fonctionnel / technique renforcée** — chaque document déclare son **registre** dans son en-tête et s'y tient. Le `pitch.md` perd les noms de classes et de mécanismes qui fuyaient dans ses `Impacts transverses` (redevenus des questions métier : « des libellés à traduire ? », « qui a le droit de voir ça ? ») ; ses « Notes pour le plan technique » deviennent une **`## Annexe — Pistes pour le plan`** explicitement non contractuelle — seule zone d'un document fonctionnel où un nom technique peut apparaître, et que `/forge:sync` ne réaligne jamais.
- **Le `tech-plan` gagne une `## Stratégie de test`** — elle manquait : une cible chiffrée n'est pas un test. Ce qui ne se vérifie qu'en environnement réel (bascule DNS, certificat, tiers) est désormais explicitement distingué et rattaché aux étapes de bascule.
- **BREAKING — Un contrat de frontières entre skills** — nouvelle référence `references/skill-boundaries.md` : trois invariants (**un artifact, un écrivain** ; **on juge le livrable, pas le moyen** ; **aucune invocation automatique**), la matrice de propriété d'écriture artifact par artifact, les deux seules exceptions de co-écriture admises (`metadata.json`, append-only par construction ; les documents projet, que `sync` co-écrit via les modes de leurs propriétaires, sur validation), et une revue qui porte **sur le document produit** — est-ce le bon fichier, est-il dans son rôle, est-il pertinent — plutôt que sur le frontmatter du skill.
- **Les outillages projet ne sont pas restreints** — borner les binaires d'un skill (`composer`, `cargo`, `pytest`, `npm`…) contrôle le chemin, pas le livrable : un `feature-pitch` privé de `cargo` produit exactement le même `pitch.md`, avec une demande d'autorisation en plus. Les skills d'implémentation pré-autorisent une liste large et multi-stack (PHP/JS, Rust, Go, Python, Ruby, JVM, .NET, conteneurs) — un **confort** contre les demandes d'autorisation, pas une frontière. La seule capacité qui soit une frontière est l'**écriture git** : elle seule permet de produire l'artifact d'un autre.
- **Aucun skill ne se déclenche plus automatiquement** — `report`, `sync`, `report-and-sync` et `claude-md` étaient invocables par le modèle, contrairement aux vingt autres. Les trois premiers décrivent trois découpages du **même** moment du cycle : leur triage automatique était intrinsèquement ambigu, donc faux tôt ou tard. Tous portent désormais `disable-model-invocation: true`.

### 🔧 Technique
- **Outillage des skills d'implémentation ouvert aux stacks non-PHP** — leurs `allowed-tools` ne pré-autorisaient que PHP et JS (`php`, `composer`, `symfony`, `bin/console`, `npm`…), ce qui contredisait la promesse stack-agnostique : sur un projet Rust, Go ou Python, chaque commande déclenchait une demande d'autorisation. La liste couvre désormais les outillages courants. Un projet dont l'outillage n'y figure pas fonctionne pareil, et peut le pré-autoriser dans son propre `.claude/settings.json`. `test-scenario` perd un `Bash(curl:*)` qu'il n'utilisait jamais (capacité morte, pas frontière).
- **Capacités des skills resserrées sur leur périmètre** — les trois `*-implem` détenaient `Bash(git:*)`, soit `commit`, `push`, `reset` et `rebase`, alors que leur prose délègue le commit à `/forge:commit` ; ils passent à git en lecture seule. `report-and-sync` n'avait **aucun** `allowed-tools` — donc des capacités illimitées, la plus grande surface ouverte du plugin sur son skill le moins exigeant — et déclare maintenant l'union exacte de `report` et `sync`. `backfill-metadata` avait `Bash(git tag:*)` (création de tags) pour un usage en lecture seule → `Bash(git tag --contains:*)`. `refactor-implem` commitait lui-même le verrou de caractérisation : il passe par `/forge:commit`.
- **Sept frontmatter de skills n'étaient pas du YAML valide** — les descriptions de `commit`, `estimate`, `feature-plan`, `product-backlog`, `refactor-implem`, `stack` et `vision` contenaient un `: ` dans un scalaire nu, ce qu'aucun parseur YAML strict n'accepte. Corrigé par mise entre guillemets.
- **Templates dé-symfonisés** — `> Stack : symfony` en dur disparaît des en-têtes (la stack vient de la détection, pas d'un littéral), et les exemples des templates (entité Doctrine, Foundry, EasyAdmin, `PHPStan level 5`, `make test`) sont rendus génériques. Les mécanismes, commandes QA et seuils viennent des `references/stacks/` et du `CLAUDE.md` du projet, conformément à la promesse stack-agnostique du plugin.
- **Métadonnées dupliquées retirées des en-têtes** — `Date`, `Commits liés` et les tables `## Changelog` en pied de `pitch.md`/`plan.md` disparaissent des templates : leur source de vérité est `metadata.json` depuis la 4.4.0, mais les templates n'avaient pas suivi (les `SKILL.md`, eux, l'interdisaient déjà). `vision.md`, `stack.md` et `product-backlog.md` gardent leur changelog — ils n'ont pas de `metadata.json`.
- **Collision de vocabulaire levée** — « Périmètre » désignait à la fois les fichiers qu'un plan prévoit de toucher et le diff qu'une review examine. Ce dernier devient `Diff examiné` ; « Référence d'intention » devient `Amont`, comme dans tous les autres documents.
- **Renommages canoniques propagés aux skills** — `Problème adressé` → `Motivation`, `Brique retenue`/`Cible` → `Approche retenue`, `Mécanismes framework mobilisés`/`Pattern de refacto` → `Mécanismes mobilisés`, `Ordre d'implémentation`/`Stratégie d'exécution incrémentale` → `Ordre d'exécution`, `Critères de réussite`/`Critères de succès` → `Critères de sortie`, `Résumé` → `Synthèse`. Les axes de challenge des `SKILL.md` et les consignes de `sync`, `report`, `review` et `tech-implem` sont alignés.
- **Stories 001 → 009 rétro-migrées** — les 9 stories du Forge Board sont reformatées sur le nouveau contrat (en-têtes, titres de sections, changelogs redondants retirés). Contenu inchangé : c'est de la doc d'intention livrée, on la reformate, on ne la réécrit pas. La story 007, seule sans `metadata.json`, en reçoit un reconstruit depuis ses tables de changelog et l'historique git.
- **Fuites techniques purgées des 9 pitchs livrés** — les pitchs laissaient passer des noms de classes, mécanismes et configuration dans leurs sections fonctionnelles (`ROLE_USER` dans une règle métier, firewall et voters dans les impacts transverses, `TokenCipher` et `StoryStageMapper` dans des critères d'acceptation, tokens CSS dans des questions ouvertes). Chaque fuite est **traduite** en capacité vécue, jamais supprimée — sens, contraintes et vérifiabilité des critères préservés à l'identique. Les questions purement techniques rejoignent l'annexe non contractuelle.

## [5.0.0] - 2026-07-12 — Refonte du changelog & nettoyage du plugin

### ✨ Fonctionnel
- **`/forge:release` : versions titrées et changelog scindé Fonctionnel/Technique** — chaque release porte désormais un **titre obligatoire** (repris à l'identique dans l'en-tête du `CHANGELOG.md`, le message du tag annoté et le titre de la release GitHub), et ses changements sont répartis en deux chapitres `✨ Fonctionnel` (perceptible à l'usage) / `🔧 Technique` (interne) au lieu des sections `Added/Changed/Fixed`. Le `CHANGELOG.md` racine est restructuré dans ce format sur tout son historique, pensé pour être **montré à l'utilisateur final** dans l'app. `references/keep-a-changelog.md` et les phases 2 à 8 du skill sont réécrites en conséquence.
- **`/forge:sync` propage les écarts aux documents de phase 0** — une nouvelle Phase 5 réaligne aussi `docs/vision.md`, `docs/stack.md` et `docs/product-backlog.md` sur le code livré, pas seulement le `pitch.md`/`plan.md` de la story. Propagation **différenciée** selon le profil de chaque doc : `stack.md` gagne les dépendances/services détectés dans le diff (prouvés par fichier), `product-backlog.md` marque la feature livrée ou ajoute une capacité émergente, `vision.md` **évolue avec le produit** — une feature qui étend le périmètre enrichit la vision, une feature qui contredit un anti-objectif le fait retirer (la vision **suit** les features, elle ne les bloque pas ; seule une divergence stratégique large renvoie vers un `/vision` en mode Pivot). Modifications toujours **proposées et validées** via les modes et changelogs natifs des 3 skills (aucun nouveau format). Une story conforme à son plan déclenche quand même cette phase (une livraison conforme peut introduire une dépendance absente des docs projet). La clôture `/forge:report-and-sync` en bénéficie automatiquement.
- **BREAKING — Skills `migrate-legacy` et `import-external` retirés** — le skill de migration des anciens formats workflow (`<f|r|t>-NNN-<slug>/` → `NNN-<f|r|t>-<slug>/`, `feature.md`/`design.md` → `pitch.md`/`plan.md`) et le skill d'import depuis Spec Kit / BMAD-METHOD / GSD disparaissent du plugin. Leurs références sont nettoyées de `SKILLS.md`, `help`, `README.md` et de la description du plugin.
- **BREAKING — Skill et agent `/forge:autopilot` retirés** (inutilisés) — le plugin ne fournit plus aucun subagent ; la section « Agents » disparaît de `SKILLS.md` et du sommaire `/forge:help`.

### 🔧 Technique
- **`/forge:report-and-sync` s'exécute désormais dans la session courante** — la skill enchaîne directement les skills canoniques `/forge:report` puis `/forge:sync` au lieu de déléguer à un subagent. Les deux SKILL.md deviennent l'**unique source de vérité** de la procédure (fin de la triple recopie).
- **`/forge:sync` : suppression du bloc changelog en pied de fichier** — la Phase 4 ne présente plus de table `## Changelog` à insérer dans `pitch.md`/`plan.md` (consigne contradictoire avec la convention `metadata.json` introduite en 4.4.0). La timeline vit uniquement dans `metadata.json`.
- **Subagent `report-and-sync` supprimé** — au profit de l'enchaînement direct des skills `report` et `sync` en session principale. Ses 235 lignes recopiaient inline `report/SKILL.md` + `sync/SKILL.md` (troisième source de vérité qui divergeait déjà).
- **Écriture du `report.md` réparée pour la clôture documentaire** — le subagent `report-and-sync` ne pouvait pas écrire `report.md` : son `permissionMode: acceptEdits` (interdit aux agents livrés par un plugin, pour raisons de sécurité) était silencieusement ignoré, si bien que le `Write` échouait faute de pouvoir demander l'autorisation en contexte délégué. En exécutant report et sync dans la session principale, l'écriture est de nouveau autorisée normalement.
- **Extraction des notes de release réparée** — la commande `gh release create` de `/forge:release` s'appuyait sur une plage `awk '/début/,/fin/'` dont le motif de début (`## [X.Y.Z]`) matchait aussi le motif de fin (`## [`) : la plage se refermait sur la seule ligne de titre et les notes ressortaient vides. Remplacée par une extraction à flag (impression des lignes après l'en-tête de version jusqu'au prochain `## [`), avec les points de version échappés.

## [4.7.0] - 2026-07-12 — Clone local & interview de cadrage

### ✨ Fonctionnel
- **`feature-interview` signale sa conclusion** — le skill indique désormais explicitement quand il est prêt à conclure (Phase 3) et respecte une demande explicite de conclusion sans relancer un tour de questions — pour que l'utilisateur, qui sinon ne sait pas quand l'interview se termine, tienne clairement la fin du dialogue.

_Les évolutions de **Forge Board** livrées dans cette version (clone local d'un repo, interview de cadrage, serveur MCP `symfony-ai-mate`) sont reprises dans le changelog de [`gabrielmustiere/forge-board`](https://github.com/gabrielmustiere/forge-board), extrait le 2026-07-30._

## [4.6.0] - 2026-07-05 — Cycle de vie des stories sur le board

_Version entièrement consacrée à **Forge Board** — voir le changelog de [`gabrielmustiere/forge-board`](https://github.com/gabrielmustiere/forge-board), extrait le 2026-07-30._

## [4.5.0] - 2026-07-05 — Reconstruction rétroactive des métadonnées

### ✨ Fonctionnel
- **Skill `backfill-metadata`** — reconstruit rétroactivement le `metadata.json` des stories écrites **avant** l'introduction du contrat de métadonnées. Déduit le `title` du H1 du document principal, `created`/`updated` de l'historique git du dossier de la story, la timeline `changelog` de la date d'apparition de chaque artifact (`pitch`/`plan`/`review`/`report`) avec **fusion des jalons de même date**, et `delivery` (`commit`/`release`) des commits et tags git. Les `tags` sont proposés puis **validés** par l'utilisateur ; aucune date n'est inventée (toujours issue de git) et `delivery` reste **absent** si la livraison n'est pas identifiable avec certitude. Ne réécrit jamais un `metadata.json` valide sauf `--force`, validation par story avant écriture. Écrit le même schéma v1 que les skills de cadrage (`references/story-metadata.md`).

## [4.4.0] - 2026-07-05 — Métadonnées de story & cartes enrichies

_Les évolutions de **Forge Board** livrées dans cette version (cartes enrichies, filtre par tag et tri par activité, lecteur de dépôt bi-protocole) sont reprises dans le changelog de [`gabrielmustiere/forge-board`](https://github.com/gabrielmustiere/forge-board), extrait le 2026-07-30._

### 🔧 Technique
- **Métadonnées de story (`metadata.json`)** — chaque story forge porte désormais un fichier `metadata.json` (schéma v1 versionné : `title`, `created`, `updated`, `tags`, `changelog`, `delivery`) **produit et maintenu par les skills** via une référence partagée (`plugins/forge/references/story-metadata.md`). Les skills de création écrivent `title`/`created`/`tags`/première entrée ; chaque passe rebouge `updated` et append au changelog ; `commit`/`release` renseignent `delivery`. La timeline consolidée vit dans ce fichier — les tables de changelog en pied de `pitch.md`/`plan.md` sont abandonnées.

## [4.3.0] - 2026-07-05 — Kanban lecture seule d'un projet forge

_Version entièrement consacrée à **Forge Board** — voir le changelog de [`gabrielmustiere/forge-board`](https://github.com/gabrielmustiere/forge-board), extrait le 2026-07-30._

## [4.2.0] - 2026-07-04 — Projets, authentification & DA Nova

_Version entièrement consacrée à **Forge Board** — voir le changelog de [`gabrielmustiere/forge-board`](https://github.com/gabrielmustiere/forge-board), extrait le 2026-07-30._

## [4.1.0] - 2026-07-04 — Naissance de Forge Board

### ✨ Fonctionnel
- **Forge Board** — application Symfony 8 (kanban de suivi des stories du workflow forge) instanciée à la racine du dépôt, dont elle a été extraite le 2026-07-30 vers [`gabrielmustiere/forge-board`](https://github.com/gabrielmustiere/forge-board).

### 🔧 Technique
- **Levée du doublon documentaire `documentation/` ↔ `docs/`** — l'inventaire des skills passe de `documentation/forge.md` à `plugins/forge/SKILLS.md` (au plus près du plugin), le banner à `.github/banner.png`. README réorganisé (skills en tête, puis section Forge Board), `CLAUDE.md` scindé en deux parties (marketplace / app Symfony).

## [4.0.0] - 2026-07-04 — Renommage workflow → forge

### 🔧 Technique
- **BREAKING — Renommage du plugin `workflow` → `forge`** pour aligner le nom du plugin sur celui de la marketplace. Le **préfixe d'invocation des skills change** : `/workflow:help` → `/forge:help`, `/workflow:feature-implem` → `/forge:feature-implem`, etc. (tous les skills). Le **namespace des agents** change de même : `workflow:autopilot` → `forge:autopilot`, `workflow:report-and-sync` → `forge:report-and-sync`. Le dossier du plugin passe de `plugins/workflow/` à `plugins/forge/` et la `source` du `marketplace.json` suit. Propagé à l'ensemble des `SKILL.md`, agents, templates de référence, `documentation/forge.md` (ex-`workflow.md`), README et CLAUDE.md. **Action requise** : après `/plugin marketplace update forge`, réinstaller avec `/plugin install forge@forge` puis utiliser les commandes préfixées `/forge:` — les anciennes `/workflow:` n'existent plus.

## [3.3.3] - 2026-06-29 — Barème de marge d'estimation allégé

### ✨ Fonctionnel
- **`estimate` : barème de marge d'incertitude abaissé** — de **+15 / +30 / +50 %** à **+10 / +20 / +35 %** (faible / moyenne / élevée). Dans le prolongement du fix v3.3.2 (base = médiane réaliste), ça allège encore le haut de fourchette : une story « moyenne » passe d'un total `base × 1,30` à `base × 1,20`, sur une base déjà dégonflée. Mis à jour dans `references/method.md` §4 et `references/template.md`.

## [3.3.2] - 2026-06-29 — Correction du sur-chiffrage des estimations

### ✨ Fonctionnel
- **`estimate` : correction d'un biais systématique de sur-chiffrage** (~30 % trop haut, constaté sur des stories réelles). La cause : le skill gonflait les **durées de base** par réflexe défensif *puis* ajoutait la marge d'incertitude par-dessus — l'aléa était donc compté deux fois. Introduction du principe directeur **« ne jamais compter l'incertitude deux fois »** : la durée de base de chaque phase est désormais la **médiane réaliste** (le temps le plus probable si le déroulé est normal), et l'aléa est porté **uniquement par la marge**. Concrètement : nouveau principe en tête de `references/method.md` §4, nouveau piège « Doubler le matelas » + **test du miroir** en §5, somme des phases recadrée en « médiane, pas borne haute » en §6 ; dans `SKILL.md`, la règle d'or distingue **périmètre** (« tout compris » = compter chaque phase) et **magnitude** (chiffrer au plus probable, sans coussin), la règle #5 passe de « être lucide, pas optimiste » à **« viser juste, ni optimiste ni défensif »** (sur-estimer coûte aussi ; dans le doute, prendre la valeur basse), et la Phase 4 demande de **recalibrer toute la décomposition sur le réalisé passé de l'utilisateur** dès qu'il le donne, au lieu de tenir des chiffres hauts rognés ligne à ligne ; `references/template.md` aligné (bloc-guide + synthèse). Les facteurs d'accélération IA et le barème de marge sont inchangés : corriger la base dégonfle mécaniquement les deux colonnes (réf. et avec IA).

## [3.3.1] - 2026-06-29 — Estimation adaptée au workflow solo

### ✨ Fonctionnel
- **`estimate` : adaptation au workflow solo** — les phases **Intégration** et **Coordination & échanges** sont retirées de la décomposition (un développeur seul ne suit ni le merge multi-contributeurs ni les réunions/recette comme postes facturables distincts), et **Release & déploiement** devient un **forfait fixe de 30 min** (0,5 h) — opération routinière de durée constante, qu'on ne ré-estime pas et que l'IA n'accélère pas (identique dans les deux colonnes). La décomposition « tout compris » passe ainsi à six phases : cadrage, implémentation, tests, review, documentation, release. Propagé à `SKILL.md`, `references/method.md` (table des phases + note contexte solo, barème d'accélération IA, pièges du sous-chiffrage) et `references/template.md`, ainsi qu'aux descriptions (`/forge:help`, `documentation/workflow.md`, README, `plugin.json`).

## [3.3.0] - 2026-06-29 — Skill estimate (chiffrage tout compris)

### ✨ Fonctionnel
- **Skill `estimate`** (transversal **optionnel**, applicable à n'importe quelle story — feature `f-`, refacto `r-`, évolution technique `t-`) : chiffre le temps **« tout compris »** d'une story à facturer, pas seulement le code. Compte les huit phases que les devs sous-estiment systématiquement (cadrage, implémentation, tests, review & corrections, intégration, documentation de clôture, release & déploiement, coordination & échanges) plus une **marge d'incertitude** assumée (barème +15 / +30 / +50 % selon le flou réel). Entrée **flexible** : lit `brief.md`, `pitch.md` et/ou `plan.md` selon ce qui existe dans le dossier de story — plus la matière est riche, plus l'estimation est fiable (brief seul → fourchette large à reconfirmer ; plan détaillé → estimation affinée par les fichiers/migrations/tests listés). Chaque chiffre est **justifié par un signal** lu dans les artifacts ou le code, et calé sur le **vécu de l'utilisateur** (point de comparaison demandé — la vélocité réelle n'est pas dans le code). Spécificités par track prises en compte (tests de caractérisation amont en refacto, baseline/kill switch en tech, phases `déjà fait`/`reste` quand le pitch ou le plan existent déjà). Produit `docs/story/NNN-<f|r|t>-<slug>/estimate.md` **en heures** (facturation horaire), sans jamais convertir en montant — la conversion par le taux horaire reste à la charge de l'utilisateur. **Double chiffrage** : chaque phase est estimée dans deux colonnes — temps de référence (réalisation classique, à la main) et temps réel avec un **assistant IA** (type Claude Code) — via un facteur d'accélération **par phase** (fort sur implem/tests/doc, nul sur les phases humaines incompressibles comme la coordination et la recette client). L'écart entre les deux totaux éclaire la marge. Méthode complète (phases par track, accélération IA, signaux de complexité, barème de marge, pièges du sous-chiffrage) dans `references/method.md`. Câblé au sommaire `/forge:help`, à `documentation/workflow.md` et au README.

## [3.2.1] - 2026-06-23 — Brief d'interview 100 % fonctionnel

### ✨ Fonctionnel
- **`feature-interview` : le `brief.md` produit est désormais explicitement 100 % fonctionnel** — la reconnaissance du code reste (elle informe les questions et la compréhension du produit), mais toute trouvaille technique est traduite en capacité vécue par l'utilisateur avant d'entrer dans le brief — plus aucun nom d'entité, de service, de fichier, de framework ni de stack. Ajout d'une « règle d'or » au `SKILL.md` (règle de traduction technique→fonctionnel + exemples), recadrage de la Phase 1 (« comprendre le produit » plutôt que « documenter la technique »), et remplacement de la section « Reconnaissance du code existant » du template par « Ce que le produit fait déjà » (capacités vues par l'utilisateur). Conséquence : le stack n'est plus transporté par le brief — l'optimisation de réutilisation par `/feature-pitch` introduite en 3.2.0 est retirée, le pitch re-détecte le stack lui-même.

## [3.2.0] - 2026-06-23 — Skill feature-interview

### ✨ Fonctionnel
- **Skill `feature-interview`** (amont **optionnel** du track feature) : interview de découverte pour les besoins trop flous pour être pitchés directement — exactement les cas que `/feature-pitch` refuse aujourd'hui en Phase 0 (« améliorer les commandes », « il manque un truc côté relances »). Posture inverse du pitch : bienveillante, sans jargon, ne refuse jamais le vague (c'est la matière de départ). Déroule une interview guidée (exemple récent concret, 5 pourquoi, baguette magique, contraste, reformulation-miroir — détaillée dans `references/techniques.md`) ancrée sur une **reconnaissance ciblée du code existant** (détection stack + grep/glob autour du vocabulaire métier) pour éviter de réinventer une brique native. Produit `docs/story/NNN-f-<slug>/brief.md` (besoin en une phrase, irritant, qui, résultat attendu, reconnaissance code, hors-sujet entrevu, zones de flou). Le brief alimente `/feature-pitch`, qui le détecte et le reprend comme pitch initial riche (sautant son refus de Phase 0) en écrivant `pitch.md` dans le même dossier `NNN-f-<slug>/`. Compteur global partagé avec features/refactos/évolutions techniques. Câblage propagé à `/feature-pitch` (détection du brief amont), au sommaire `/forge:help` (diagramme du track feature + tableau), à `documentation/workflow.md` et au README.

### 🔧 Technique
- **README : diagramme de flux des tracks corrigé** — il portait encore les anciens noms d'exécution (`feature`, `refactor`, `tech`), oubliés lors du renommage `-implem` de la v3.0.0 alors que le tableau juste en dessous était déjà à jour. Corrigés en `feature-implem` / `refactor-implem` / `tech-implem`.

## [3.1.0] - 2026-06-19 — Écriture des subagents en mode plan

### 🔧 Technique
- **Subagents `autopilot` et `report-and-sync` : écriture réparée en mode plan** — ils ne pouvaient pas écrire (`Write`/`Edit`) lorsque la session de l'utilisateur était en mode de permission `plan` (ou `default` sans règle d'autorisation préalable) : un subagent ne peut pas afficher de prompt de permission interactif, ses écritures étaient donc refusées silencieusement. Ajout de `permissionMode: acceptEdits` au frontmatter des deux agents. `autopilot` propage ce mode aux subagents `general-purpose` qu'il délègue (l'`acceptEdits` du parent prime), et `report-and-sync` écrit directement `report.md` / la doc d'intention. Le fix voyage avec le plugin : aucun réglage manuel requis côté utilisateur. Limitation : les skills d'implémentation invoquées en direct (`feature-implem`, etc.) s'exécutent dans la session principale et restent soumises au mode de permission de l'utilisateur.

## [3.0.1] - 2026-06-14 — Références de tracks corrigées

### 🔧 Technique
- **Références résiduelles aux anciens noms de tracks corrigées** (`/feature`, `/refactor`, `/tech`), oubliées lors du renommage `-implem` de la v3.0.0 : les `SKILL.md` des skills de cadrage `feature-plan`, `refactor-plan` et `tech-plan` (mentions « il ne code pas », « prochaine étape », verrou caractérisation) pointaient encore vers les anciennes invocations, ainsi que `adr`, `stack` et la référence `references/stacks/symfony.md`. Toutes les invocations terminales pointent désormais vers `/feature-implem`, `/refactor-implem` et `/tech-implem`.

## [3.0.0] - 2026-06-03 — Renommage des skills d'exécution -implem

### 🔧 Technique
- **BREAKING — Renommage des trois skills d'exécution terminaux** pour rétablir la symétrie verbale avec les skills de cadrage (`*-plan`) : `feature` → `feature-implem`, `refactor` → `refactor-implem`, `tech` → `tech-implem`. Les invocations changent en conséquence : `/forge:feature` → `/forge:feature-implem`, `/forge:refactor` → `/forge:refactor-implem`, `/forge:tech` → `/forge:tech-implem`. Mise à jour propagée aux agents (`autopilot`, `report-and-sync`), au sommaire `/forge:help` (diagrammes ASCII redessinés, tableaux de tracks), aux templates de cadrage, à `_detection.md`, aux skills `import-external` / `test-scenario` / `review`, au README et à `documentation/workflow.md`. **Action requise** : les utilisateurs qui invoquaient `/forge:feature`, `/forge:refactor` ou `/forge:tech` doivent utiliser les nouveaux noms suffixés `-implem`.

## [2.2.0] - 2026-05-31 — Skill claude-md

### ✨ Fonctionnel
- **Skill `claude-md`** — génère ou met à jour le `CLAUDE.md` à la racine d'un projet. Analyse le codebase (nature, stack, architecture, commandes, conventions) avec la discipline « preuve par fichier » du skill `stack` — aucune commande inventée, validation avant écriture — puis injecte les 4 principes comportementaux Karpathy (réflexion avant code, simplicité, changements chirurgicaux, objectif vérifiable), inspirés du repo `multica-ai/andrej-karpathy-skills`. Réutilise `docs/stack.md` et `docs/vision.md` s'ils existent (synthèse + renvoi plutôt que duplication). Modes Création / Mise à jour ; en Mise à jour, propose explicitement d'ajouter la couche comportementale si elle manque, sans l'imposer. Squelette de fichier et bloc de principes dans `references/`.

## [2.1.0] - 2026-05-28 — Skill stack (phase 0 technique)

### ✨ Fonctionnel
- **Skill `stack`** (phase 0 technique) : détecte la stack complète d'un projet (langages, backend, frontend, données, ops, devops/CI) et produit `docs/stack.md`. Document vivant à 4 modes (Création, Enrichir, Éditer, Pivot) avec changelog, sur le modèle de `vision`/`product-backlog`. Chaque techno est prouvée par un fichier source ; les couches non détectables (hébergement, monitoring, secrets) sont comblées par questions ciblées ou marquées `_non renseigné_`. Câblé dans `_detection.md` : `feature`/`refactor`/`tech`/`review` lisent `docs/stack.md` en priorité, avec fallback sur la détection légère.

### 🔧 Technique
- **README réécrit** en version concise et structurée par tables ; ajout des skills manquants au catalogue (`stack`, `autopilot`, `report-and-sync`) et du skill `stack` dans le sommaire `/help` (phase 0 technique).
- **`plugin.json` : `homepage` et `repository` corrigés** — ils pointaient encore vers `gabrielmustiere/skills` au lieu du repo dédié `gabrielmustiere/forge`.

## [2.0.1] - 2026-05-28 — Références de fichiers bundlés réparées

### 🔧 Technique
- **Références de fichiers bundlés réparées** (détection stack, templates de cadrage, mappings d'import), cassées une fois le plugin installé hors du repo source : résolution via `${CLAUDE_SKILL_DIR}` dans les skills, `${CLAUDE_PLUGIN_ROOT}` dans les agents, et pointeurs « même dossier » entre fichiers de référence.

## [2.0.0] - 2026-05-28 — Plugin forge dans son repo dédié

### 🔧 Technique
- **Extraction du plugin `workflow` dans son repo dédié `gabrielmustiere/forge`**, distribué via la marketplace `forge`. L'historique antérieur du plugin reste consultable dans `gabrielmustiere/skills`. Le plugin repart en `2.0.0` pour marquer le nouveau repo dédié.

[Unreleased]: https://github.com/gabrielmustiere/forge/compare/v9.1.1...HEAD
[9.1.1]: https://github.com/gabrielmustiere/forge/compare/v9.1.0...v9.1.1
[9.1.0]: https://github.com/gabrielmustiere/forge/compare/v9.0.0...v9.1.0
[9.0.0]: https://github.com/gabrielmustiere/forge/compare/v8.4.0...v9.0.0
[8.4.0]: https://github.com/gabrielmustiere/forge/compare/v8.3.1...v8.4.0
[8.3.1]: https://github.com/gabrielmustiere/forge/compare/v8.3.0...v8.3.1
[8.3.0]: https://github.com/gabrielmustiere/forge/compare/v8.2.0...v8.3.0
[8.2.0]: https://github.com/gabrielmustiere/forge/compare/v8.1.0...v8.2.0
[8.1.0]: https://github.com/gabrielmustiere/forge/compare/v8.0.1...v8.1.0
[8.0.1]: https://github.com/gabrielmustiere/forge/compare/v8.0.0...v8.0.1
[8.0.0]: https://github.com/gabrielmustiere/forge/compare/v7.4.0...v8.0.0
[7.4.0]: https://github.com/gabrielmustiere/forge/compare/v7.3.0...v7.4.0
[7.3.0]: https://github.com/gabrielmustiere/forge/compare/v7.2.1...v7.3.0
[7.2.1]: https://github.com/gabrielmustiere/forge/compare/v7.2.0...v7.2.1
[7.2.0]: https://github.com/gabrielmustiere/forge/compare/v7.1.0...v7.2.0
[7.1.0]: https://github.com/gabrielmustiere/forge/compare/v7.0.0...v7.1.0
[7.0.0]: https://github.com/gabrielmustiere/forge/compare/v6.12.0...v7.0.0
[6.12.0]: https://github.com/gabrielmustiere/forge/compare/v6.11.0...v6.12.0
[6.11.0]: https://github.com/gabrielmustiere/forge/compare/v6.10.0...v6.11.0
[6.10.0]: https://github.com/gabrielmustiere/forge/compare/v6.9.0...v6.10.0
[6.9.0]: https://github.com/gabrielmustiere/forge/compare/v6.8.0...v6.9.0
[6.8.0]: https://github.com/gabrielmustiere/forge/compare/v6.7.1...v6.8.0
[6.7.1]: https://github.com/gabrielmustiere/forge/compare/v6.7.0...v6.7.1
[6.7.0]: https://github.com/gabrielmustiere/forge/compare/v6.6.0...v6.7.0
[6.6.0]: https://github.com/gabrielmustiere/forge/compare/v6.5.1...v6.6.0
[6.5.1]: https://github.com/gabrielmustiere/forge/compare/v6.5.0...v6.5.1
[6.5.0]: https://github.com/gabrielmustiere/forge/compare/v6.4.0...v6.5.0
[6.4.0]: https://github.com/gabrielmustiere/forge/compare/v6.3.0...v6.4.0
[6.3.0]: https://github.com/gabrielmustiere/forge/compare/v6.2.1...v6.3.0
[6.2.1]: https://github.com/gabrielmustiere/forge/compare/v6.2.0...v6.2.1
[6.2.0]: https://github.com/gabrielmustiere/forge/compare/v6.1.0...v6.2.0
[6.1.0]: https://github.com/gabrielmustiere/forge/compare/v6.0.0...v6.1.0
[6.0.0]: https://github.com/gabrielmustiere/forge/compare/v5.0.0...v6.0.0
[5.0.0]: https://github.com/gabrielmustiere/forge/compare/v4.7.0...v5.0.0
[4.7.0]: https://github.com/gabrielmustiere/forge/compare/v4.6.0...v4.7.0
[4.6.0]: https://github.com/gabrielmustiere/forge/compare/v4.5.0...v4.6.0
[4.5.0]: https://github.com/gabrielmustiere/forge/compare/v4.4.0...v4.5.0
[4.4.0]: https://github.com/gabrielmustiere/forge/compare/v4.3.0...v4.4.0
[4.3.0]: https://github.com/gabrielmustiere/forge/compare/v4.2.0...v4.3.0
[4.2.0]: https://github.com/gabrielmustiere/forge/compare/v4.1.0...v4.2.0
[4.1.0]: https://github.com/gabrielmustiere/forge/compare/v4.0.0...v4.1.0
[4.0.0]: https://github.com/gabrielmustiere/forge/compare/v3.3.3...v4.0.0
[3.3.3]: https://github.com/gabrielmustiere/forge/compare/v3.3.2...v3.3.3
[3.3.2]: https://github.com/gabrielmustiere/forge/compare/v3.3.1...v3.3.2
[3.3.1]: https://github.com/gabrielmustiere/forge/compare/v3.3.0...v3.3.1
[3.3.0]: https://github.com/gabrielmustiere/forge/compare/v3.2.1...v3.3.0
[3.2.1]: https://github.com/gabrielmustiere/forge/compare/v3.2.0...v3.2.1
[3.2.0]: https://github.com/gabrielmustiere/forge/compare/v3.1.0...v3.2.0
[3.1.0]: https://github.com/gabrielmustiere/forge/compare/v3.0.1...v3.1.0
[3.0.1]: https://github.com/gabrielmustiere/forge/compare/v3.0.0...v3.0.1
[3.0.0]: https://github.com/gabrielmustiere/forge/compare/v2.2.0...v3.0.0
[2.2.0]: https://github.com/gabrielmustiere/forge/compare/v2.1.0...v2.2.0
[2.1.0]: https://github.com/gabrielmustiere/forge/compare/v2.0.1...v2.1.0
[2.0.1]: https://github.com/gabrielmustiere/forge/compare/v2.0.0...v2.0.1
[2.0.0]: https://github.com/gabrielmustiere/forge/releases/tag/v2.0.0
