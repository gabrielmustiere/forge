---
name: sync
description: Clôture documentaire d'une story — réaligne le pitch sur le code livré, coche les critères, marque la story livrée, coche le backlog, y range la dette, propose une règle par leçon. Autonome, avant `/forge:release`.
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

# /forge:sync — Clôture documentaire

Tu fermes la boucle documentaire d'une story avant sa livraison. Tu travailles en autonomie :
tout ce que tu écris reste dans le working tree, relisible par `git diff` et annulable, et le
compte rendu final tient lieu de validation. `--ask` : chaque retouche est présentée (avant,
après, raison) et validée avant écriture.

Tu n'écris que du Markdown. Tu ne touches pas au code (un écart qui appelle une correction se
signale et renvoie à `/forge:implem`) et tu n'exécutes rien : tests et mesures se reprennent des
traces de l'implémentation et de la review, « non mesuré » s'ils manquent.

## 1. Story et sources

Story : l'argument (slug ou chemin), sinon le dossier `forge/story/NNN-<f|r|t>-slug/` touché dans
le working tree. Annonce-la en une ligne ; ne demande que s'il y a plusieurs candidates ou aucune.

Intention : `pitch.md` (f, plus `plan.md` s'il existe), `plan.md` (r, t). S'il manque, arrête-toi
et nomme `/forge:pitch` ou `/forge:plan`. Un `review.md` au verdict `CORRECTIONS REQUISES` :
arrête-toi aussi, Suite `/forge:implem NNN-x-slug`. Format des documents :
`${CLAUDE_SKILL_DIR}/../../references/document-format.md`.

Code livré : le working tree (`git status`, `git diff`, `git diff --cached`, fichiers non suivis
compris), lu une fois. Working tree propre : le diff des commits qui touchent la story.

Le pourquoi d'un écart se cherche, dans l'ordre : la conversation en cours, la section
`## Écarts d'implémentation` du plan, `review.md`. Sans trace, la raison s'écrit « non tracée »,
jamais reconstituée.

## 2. Relever et trancher

Confronte le livré au pitch (règles métier, critères d'acceptation, hors scope) et au plan
(approche, modèle de données, stratégie de test, critères de sortie). Selon le type : r → le
comportement externe est préservé, d'après les preuves consignées par l'implémentation ; un effet
de bord est une alerte. t → métriques baseline → mesurée telles que consignées, retour arrière en
place.

Règle de preuve : un réalignement, une case cochée, une raison ne s'écrivent que s'ils sont
attestés par un hunk, un fichier lu ou une trace. Dans le doute, ne touche pas et dis-le : un
document non touché reste vrai, un document réécrit à tort trompe la story suivante.

Le plan ne se réaligne pas : il garde l'intention, et sa section 14 dit ce qui a divergé.

Arbitre seulement ces cas, en une question groupée (trois au plus), après avoir appliqué tout le
reste :
- prévu, non livré, sans trace : abandonné, reporté ou oublié ? Abandonné → réaligne le pitch ;
  reporté → une dette ; oublié → la story n'est pas finie, Suite `/forge:implem NNN-x-slug`.
  Tant que la réponse manque, n'ajoute ni `Statut` ni la case du backlog ;
- une trace que le code contredit ;
- une divergence stratégique (le produit ne sert plus le même problème ou la même audience) : elle
  revient à `/forge:vision` ou `/forge:product-backlog`, jamais en retouche.

## 3. La story

- Pitch : réaligne les règles métier et le hors scope quand le code livré est l'état voulu, par
  `Edit` ciblé, structure et titres conservés.
- Coche en place (`- [ ]` → `- [x]`) chaque critère attesté : critères d'acceptation du pitch,
  critères de sortie du plan. Un critère non atteint reste tel quel et part en non livré.
- Ajoute `> **Statut** : livrée` à la fin de l'en-tête du document d'intention (pitch pour f, plan
  pour r et t) : le commit qui l'embarque sera la livraison.

## 4. Documents projet

Seulement ceux qui existent ; tu n'en crées aucun. Ils suivent le code livré, ils ne le jugent
pas. Une retouche suit les conventions du document (journal, date d'en-tête).

- `forge/product-backlog.md` : coche la ligne nommée par `> **Backlog** :` dans le pitch et
  recalcule le compteur `n/N livrées` de son horizon. Un pitch sans ligne `Backlog` : signale la
  story orpheline et renvoie à `/forge:product-backlog`, qui propose le rattachement. Chaque dette (finding de review non corrigé, élément reporté) s'ajoute à la section
  `## Dette`, créée en fin de fichier si besoin : `- [ ] <dette> — story NNN-x-slug`, avec le tag
  du finding s'il en a un.
- `forge/vision.md` : seulement un jalon atteint (toutes ses lignes de backlog cochées) ou un fait
  nouvellement attesté (audience, valeur, principe, note devenue story). Le problème et les
  métriques ne bougent jamais ici.
- `forge/stack.md` : seulement si un manifeste, la CI ou un fichier Docker a changé, pour ce que le
  document décrit déjà, prouvé par le fichier.
- Le glossaire (`forge/glossaire.md`, ou sa page `reference` sous `documentation/`) : les libellés visibles que le diff ajoute, renomme ou retire (templates,
  traductions, statuts, rôles, badges, menus) mettent à jour les seules définitions concernées,
  vérifiées dans l'interface, dans le style du document. N'avance la date d'en-tête que si aucun
  commit hors livraison n'a touché l'interface depuis (`git log --since=<date> -- <dossiers
  d'interface>`, moins les commits qui introduisent un `Statut : livrée`) ; sinon garde-la et conseille une reprise par
  `/forge:glossary`. Une règle de calcul incertaine, un libellé provisoire ou une notion sans
  thème ne s'appliquent pas : ils vont en Non réaligné.

## 5. Leçons et `report.md`

Une leçon (ce qu'un prochain travail sur cette zone aurait dû savoir) ne s'archive pas : elle se
propose comme règle chargée sur sa zone (`/forge:rules`, avec un glob honnête) ou, si elle vaut
pour tout le projet, comme ligne d'`AGENTS.md`. Une leçon déjà portée par `.claude/rules/` ou
`AGENTS.md` se tait.

`report.md` (`${CLAUDE_SKILL_DIR}/references/report-template.md`) seulement s'il reste quelque
chose : un non-livré, une dette sans backlog pour l'accueillir, une leçon pas encore promue.
Sinon, pas de fichier. Relance sur une clôture déjà faite : mets à jour le report existant.

## 6. Compte rendu

> **Sync terminé — story `NNN-x-slug`**
> **Appliqué** : une ligne par retouche — fichier §section, avant → après, preuve.
> **Documents projet à jour** : les documents présents passés sans changement.
> **Non réaligné** : ce que tu as laissé, et pourquoi.
> **Dette** : n lignes ajoutées à `product-backlog.md` (ou au report).
> **Arbitrage requis** : s'il y a lieu.
> Rien n'est commité : `git diff -- forge/` pour relire.

Non réaligné rend l'autonomie relisible : n'y omets aucune décision de ne rien faire. Puis, s'il y
a lieu :
- une ligne de proposition d'ADR selon `${CLAUDE_SKILL_DIR}/../../references/adr-prompting.md` ;
- une seule ligne de promotion pour toutes les leçons, par exemple :
  > 📏 Leçons à promouvoir : **<leçon>** → `/forge:rules « <leçon> » <glob>` ; **<leçon>** → AGENTS.md (`/forge:agents-md`)

Termine par :

> **Suite** — `/forge:release` : commit, version et tag en une passe.
> Selon le cas — `/forge:commit` pour livrer sans version ; `/forge:user-doc NNN-f-slug` avant, si l'écran a changé.
