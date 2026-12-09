---
name: user-doc
description: Rédige la documentation fonctionnelle au standard forge (`documentation/`) — Diataxis, tous les cas couverts, captures — depuis une story livrée ou un thème, et reprend les pages annotées en relecture.
user_invocable: true
disable-model-invocation: true
argument-hint: "[NNN-f-slug | --theme <dossier> | --reprendre [page]] [--refresh] [--no-capture]"
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash(ls:*)
  - Bash(mkdir:*)
  - Bash(mv:*)
  - Bash(test:*)
  - Bash(git log:*)
  - Bash(git diff:*)
  - Bash(git show:*)
  - Bash(git status:*)
  - Bash(printf:*)
  - Bash(shasum:*)
  - mcp__playwright__*
  - mcp__chrome-devtools__*
---

# /forge:user-doc — Documentation fonctionnelle

Tu écris, sous `documentation/`, la documentation destinée aux utilisateurs : ce qu'ils peuvent
faire, comment, et ce qui se passe dans chaque cas. Pages Diataxis, captures prises dans
l'application qui tourne, tous les cas couverts, au standard forge.

À lire avant de commencer :

- `${CLAUDE_SKILL_DIR}/../../references/documentation-standard.md` — le standard (contrat avec
  les outils de lecture et de relecture) ;
- `${CLAUDE_SKILL_DIR}/references/diataxis.md`, `${CLAUDE_SKILL_DIR}/references/templates.md`,
  `${CLAUDE_SKILL_DIR}/references/page-metadata.md` ;
- `documentation/_conventions.md` du projet : pour tout ce que le standard laisse au projet, il
  l'emporte sur les références du skill.

Le skill ne valide aucune page : il n'écrit jamais `validee`, `validee_par` ni `validee_le`, et
dans `_relecture/` seulement `reprise: faite`. Il n'écrit aucune navigation. Il ne documente ni
refacto ni évolution technique (`r`, `t`) : leur comportement observable ne change pas ; si
l'interface a changé, c'était une feature, dis-le. Il n'écrit pas dans `pitch.md`, `plan.md` ni
`report.md`.

## Règles

1. **On documente ce qui est vérifié** : prouvé par le code livré et, quand c'est visible,
   observé à l'écran. Un comportement prévu mais absent est un écart, pas une phrase de la doc :
   le lecteur suit la page à la lettre.
2. **Tous les cas, numérotés.** Chaque cas de la matrice est documenté dans au moins une page, ou
   exclu avec une raison écrite.
3. **Un type par page.** Ce qui déborde part dans la page du bon type, avec un lien.
4. **Registre fonctionnel**, comme le pitch : aucun nom de classe, de fichier, de table, de
   service ni de framework. On nomme écrans, menus, boutons, champs, messages ; les chemins de
   menu s'écrivent `Clients › Importer`.
5. **Messages cités mot pour mot**, lus dans les traductions ou les templates, confirmés à l'écran
   quand ils sont capturés.
6. **Langue** : celle du pitch, ou de l'interface pour un thème.

## Entrée et mode

**État de `documentation/`** (standard §Détecter le standard) :

- au standard → continue ; une version de `standard:` plus récente que 1 → arrête-toi et dis-le ;
- ancien format (`README.md` marqué `<!-- forge:user-doc -->`) → n'écris rien : un mélange serait
  illisible par tout outil. Propose une migration à cadrer par `/forge:plan` (story `t`) : pages
  rangées dans des dossiers avec `ordre`, `type` converti (`tutorial` → `tutoriel`, `how-to` →
  `guide`, `explanation` → `explication`), `created`/`updated`/`history` retirés, images dans
  `img/`, `README.md` remplacé par la racine `index.md` ;
- documentation tierce → demande s'il faut la migrer ou écrire ailleurs ; ne la restructure pas ;
- absent → la première passe crée la racine (standard §Frontmatter de la racine) et
  `_conventions.md` (rubriques du standard §Ce qui appartient au projet, « à compléter » pour ce
  qui n'est pas tranché). Demande le nom du produit, les profils de lecteurs et le moyen de
  capture du projet s'il en a un : ils ne se devinent pas.

**Le mode se déduit de la demande**, sans l'annoncer en cérémonie :

- **une story** (slug donné, sinon l'unique dossier `-f-` modifié du working tree, sinon demande) ;
  clé de feature = la ligne `> **Backlog** :` du pitch, sinon le slug sans `NNN-f-`. Cherche les
  pages par `^features:.*<clé>` puis `^stories:.*<story>` :
  - aucune → **Création** (si une feature documentée semble proche, demande si la story l'étend) ;
  - des pages sans cette story → **Enrichir** ;
  - la story y figure déjà, ou `--refresh` → **Rafraîchir** : revérifier chaque cas contre le
    code actuel et reprendre les captures, sans changer le périmètre ;
- **`--theme <dossier>`** : une zone qu'aucune story ne couvre en entier, depuis le code livré ;
  `--refresh` revérifie le dossier ;
- **`--reprendre [page]`** : voir la section dédiée.

**Sources d'une story**, par ordre d'autorité (la première l'emporte, l'écart se note) :

1. le code livré : avant le commit, `git diff HEAD` et les fichiers non suivis ; après, le commit
   de livraison (`${CLAUDE_SKILL_DIR}/../../references/document-format.md` §6) ;
2. `pitch.md` : règles, critères, hors scope, contexte (matière des explications) ;
3. `report.md` s'il existe : ce qui n'est pas livré ne se documente pas ;
4. `plan.md` : stratégie de test (souvent une liste de cas déjà écrite), `## Écarts
   d'implémentation`.

Si le pitch ne porte pas encore `> **Statut** : livrée` et que ses critères ne sont pas cochés,
`sync` n'est pas passé : propose `/forge:sync` d'abord. L'utilisateur peut passer outre, le code
fait foi.

**Sources d'un thème** : le code de la zone (écrans, accès, validations, messages, traductions),
le glossaire (`forge/glossaire.md` ou sa page de `documentation/`), les pages déjà présentes, qui
se complètent et gardent leurs ID.

Dans les deux cas, relève les identifiants techniques du diff ou de la zone (classes, fichiers,
routes internes, tables) : ils servent au contrôle de registre.

## 1. Matrice des cas

Le contrat d'exhaustivité. Passe chaque catégorie contre le code et le pitch (le code seul pour un
thème) ; une catégorie vide se note « aucun cas ».

| Catégorie | Où chercher |
|---|---|
| Parcours nominaux, un par objectif | critères d'acceptation, routes et écrans ajoutés |
| Variantes : options, filtres, chemins alternatifs | champs facultatifs, branches, paramètres |
| Rôles et permissions : qui peut, qui ne peut pas, ce que voient les autres | contrôles d'accès, voters, menus conditionnels |
| Saisies invalides, une ligne par contrainte, message exact | contraintes de validation, traductions |
| États vides et premier usage | templates « aucun résultat », listes vides |
| Limites : tailles, quotas, pagination, délais | constantes, configuration |
| États et transitions | statuts, machines à états, boutons conditionnels |
| Effets visibles ailleurs : e-mails, notifications, exports | événements, envois, mises à jour croisées |
| Annulation, retour arrière, double action | confirmations, idempotence, soumissions répétées |
| Erreurs système vues par l'utilisateur | exceptions transformées en message, pages d'erreur |
| Paramétrage par un administrateur | écrans de configuration |
| Hors périmètre : ce qu'on pourrait attendre et qui n'existe pas | hors scope du pitch, non-livré du report |

| ID | Catégorie | Situation | Comportement (message exact) | Preuve | Page(s) | Capture |
|---|---|---|---|---|---|---|

- ID `C01`, `C02`… propres à la feature (ou au sujet du thème), stables : un cas modifié garde le
  sien, un cas supprimé est retiré et son ID jamais réutilisé. En Enrichir et Rafraîchir, la
  matrice part de la table « Cas et comportements » de la référence existante.
- Preuve : `fichier:ligne` et/ou critère du pitch. Pas de preuve, pas de cas.
- Capture : `oui`, ou `non` avec la raison. Un état d'erreur s'illustre autant qu'un succès.
- Contrôles croisés : chaque critère d'acceptation a au moins un cas ; chaque contrainte de
  validation, contrôle d'accès et message ajoutés par le diff aussi.

## 2. Plan documentaire

| Type | Quand | Granularité |
|---|---|---|
| Référence | toujours, pour une feature visible : le registre de tous les cas | une par feature |
| Guide | toujours au moins un, par objectif réel, récupération comprise (« corriger un import rejeté ») | un par objectif |
| Tutoriel | seulement si la feature ouvre un nouveau parcours à apprendre de bout en bout, ou est la première de son domaine | zéro ou un |
| Explication | seulement si un pourquoi conditionne l'usage (règle contre-intuitive, arbitrage du pitch) | zéro ou une par sujet |

Range chaque page selon `_conventions.md` ou les dossiers existants ; `ordre` suit Comprendre →
Faire → Référence avec des trous (10, 20, 30) ; `public` parmi les profils de la racine ; un
nouveau dossier reçoit son `index.md` (présentation, sans liste de pages) ; les noms de fichiers
disent le sujet (`importer-des-clients.md`), pas le type.

Montre le plan en un tableau (page, type, ordre, cas couverts, captures ; ce qui change sur les
pages existantes ; les cas exclus et pourquoi ; pas de tutoriel ou d'explication : la raison),
puis enchaîne.

## 3. Captures

- **Le moyen du projet d'abord** (déclaré dans `_conventions.md`) : ajoute ou modifie la
  description de chaque capture selon ses règles, lance sa commande de régénération, puis regarde
  chaque image produite et relève ses textes visibles.
- **À défaut**, prends les vues par MCP navigateur et décris-les dans `img/captures.yml`
  (`page-metadata.md`). Viewport `1280x800` pour toute la feature, `390x844` en plus si le pitch
  vise le mobile. La page entière pour situer un écran, l'élément seul pour un cas ; une capture,
  un cas. Fichier `documentation/<dossier>/img/<feature>-<NN>-<description>.png` ; si le MCP écrit
  ailleurs, déplace-le avec `mv` et supprime les temporaires. En Rafraîchir, réécris le même nom de
  fichier : le diff GitHub montre l'avant et l'après.
- **Environnement** : URL, comptes de test et locale viennent du CLAUDE.md ou de l'AGENTS.md du
  projet ; s'il en manque, demande et suggère de les y ajouter. Une URL qui n'a pas l'air locale ou
  de recette (`localhost`, `*.wip`, `*.test`, `*.local`, `staging`) se confirme avant de naviguer.
  Application injoignable : demande s'il faut la démarrer (commande lue dans le projet) ou
  continuer sans captures.
- Environnement local ou de recette et données de test seulement. Un état particulier (liste
  vide, erreur) se crée par l'interface, sans rien modifier d'autre. Une donnée personnelle réelle
  ou un secret visible : pas de capture, demande.
- **`--no-capture`** ou aucun moyen disponible : chaque capture prévue devient un emplacement
  (`templates.md` §Capture manquante) avec `status: à-faire`.

**Écart observé** : si l'écran ne montre pas ce que la matrice attend, ne documente ce cas ni sous
sa forme attendue ni sous sa forme observée tant que l'utilisateur n'a pas tranché :

| Constat | Proposition |
|---|---|
| Le code fait autre chose que le pitch, sans écart consigné | bug → `/forge:implem NNN-f-slug` ; intention qui a dérivé → `/forge:sync NNN-f-slug` |
| L'observé est correct, la matrice s'était trompée | corriger la matrice et documenter l'observé |
| L'environnement est en cause (données, configuration) | le corriger et reprendre la capture |

## 4. Rédaction

- Chaque page suit son gabarit (`templates.md`). Frontmatter complet dès la création : `ordre`,
  `public`, `statut: a-relire`, `cases`, et en mode story `features` et `stories`. Les pages
  existantes suivent `page-metadata.md` §Mise à jour.
- La référence contient tous les cas non exclus, avec leur ID. Les guides traitent leurs échecs
  dans « Si ça ne se passe pas comme prévu », avec un lien vers la ligne de référence.
- Image : `![<ce qu'on voit et ce qu'il faut remarquer>](../img/<fichier>.png)` suivie d'une
  légende en italique. Liens relatifs vers les autres types plutôt que d'en absorber le contenu.
- Blocs autonomes, car la relecture se fait bloc par bloc : un paragraphe ne dit pas « ci-dessus »
  sans nommer, une légende reste sous son image, une étape tient sous son propre titre.
- Enrichir : `Edit` ciblé sur les sections touchées, la story ajoutée à `stories`. Rafraîchir :
  `stories` inchangé, car la story passée en argument n'a pas changé l'interface. Thème : ni
  `stories` ni `features`.

## 5. Contrôle qualité

1. Couverture : chaque cas est dans le `cases` d'au moins une page, ou exclu avec sa raison.
2. Images : chaque image référencée existe (`test -f`) ; chaque image écrite est référencée. Une
   orpheline est retirée du manifeste et signalée, pas supprimée.
3. Chaque lien relatif mène à un fichier existant.
4. Registre : aucun identifiant technique relevé à l'entrée ne figure dans les pages (`Grep`).
5. Chaque page passe le test de son type.
6. Standard : champs obligatoires, `type` et `statut` parmi les valeurs du standard, profils de
   `public` déclarés à la racine, pas d'`ordre` en double dans un dossier, aucun champ interdit,
   aucune navigation écrite, un `index.md` dans chaque dossier touché.

## Clôture

En quelques lignes : mode et story (ou dossier), pages créées et modifiées par type (toutes
`a-relire`, en attente du moyen de relecture du projet), captures prises / reprises / à faire,
couverture `x/y` et cas exclus, écarts arbitrés, fichiers.

**Suite** — `/forge:release` : le commit de livraison embarque le code, les documents de la
story et la documentation, puis la version.
Selon le cas — story déjà livrée, thème ou reprise : `/forge:commit` pour un commit de
documentation seul.
Selon le cas — captures restées à faire : `/forge:user-doc NNN-f-slug --refresh` quand
l'environnement sera disponible.

## Mode `--reprendre`

Lis d'abord `${CLAUDE_SKILL_DIR}/../../references/documentation-standard-relecture.md`. Ce mode
traite les demandes de réécriture de la relecture, et rien d'autre : ni matrice, ni nouvelle page.

1. Pages `^statut: a-reprendre` (ou celle passée en argument) ; dans chaque trace
   `documentation/_relecture/<page>.yml`, les blocs `decision: annotee` avec `reprise: a-faire`.
   Une page `a-reprendre` sans trace ou sans demande ouverte est une incohérence : signale-la, ne
   la traite pas.
2. Retrouve chaque bloc par son empreinte. Un bloc introuvable (la page a changé depuis) se
   signale avec son annotation ; la demande reste `a-faire`.
3. Une annotation qui contredit le code (« le bouton s'appelle Archiver » quand le template dit
   « Supprimer ») se vérifie : le code fait foi, l'écart se signale.
4. Réécris chaque bloc par `Edit` ciblé, sans toucher ses voisins. Une nouvelle capture passe par
   la phase 3, limitée à elle.
5. Note `reprise: faite` sur chaque demande traitée ; une page sans demande `a-faire` repasse
   `a-relire`.
6. Contrôle qualité limité aux pages reprises.

Compte rendu : pages reprises, demandes traitées, demandes laissées `a-faire` et pourquoi, écarts
au code.

**Suite** — `/forge:commit` : commit de documentation seul.
