---
name: estimate
description: "Chiffre en heures le temps « tout compris » d'une story à facturer (cadrage, implem, tests, review, doc, release), sans IA et avec IA, depuis pitch.md ou plan.md. Produit `forge/story/NNN-x-slug/estimate.md`."
user_invocable: true
disable-model-invocation: true
argument-hint: "[slug de story ou chemin du dossier]"
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash(ls:*)
  - Bash(git log:*)
---

# /forge:estimate — Chiffrage « tout compris » d'une story

L'utilisateur facture à l'heure. L'estimation est la base de son devis : elle doit être juste et
défendable, phase par phase.

## Règles de chiffrage

- **Des heures, jamais d'euros.** Fractions de 0,5 h, ou 0,25 h pour une petite phase. Aucun taux,
  aucun montant : la conversion appartient à l'utilisateur.
- **Deux colonnes** : le temps de référence (réalisation classique, sans IA) et le temps réel avec
  un assistant de code. L'écart est la marge de l'utilisateur ; il choisit sa base de facturation.
- **Tout compris** : cadrage, conception, implémentation, tests, review et corrections,
  documentation de clôture, release. La release est un forfait fixe de 0,5 h dans les deux
  colonnes. Une phase qui paraît gratuite est celle qu'on oublie de facturer.
- **Médiane, marge une seule fois.** Chaque phase vaut sa durée la plus probable ; l'incertitude
  est portée par la marge globale, et par elle seule. Padder la base puis ajouter la marge compte
  l'aléa deux fois et sort un devis environ 30 % trop haut. Test du miroir : une ligne qui te
  paraît déjà « safe » est trop haute. Entre deux valeurs, prends la basse.
- **Chaque chiffre a son signal** : « implémentation : 12 h — 6 fichiers dont une migration avec
  reprise des données existantes », jamais une durée nue.

Phases par type de story, facteurs IA et barème de marge : `${CLAUDE_SKILL_DIR}/references/method.md`.

## Déroulement

1. **Story** : le slug ou le chemin donné, sinon liste `forge/story/` et demande laquelle. Le
   skill ne crée pas de dossier.
2. **Matière** : lis `pitch.md` et `plan.md` s'ils existent, et le code que le plan désigne
   (taille, couplage, présence de tests). Pitch seul → estimation fonctionnelle, marge au moins
   moyenne, à reconfirmer après le plan (une petite story sans plan reste une base valable) ;
   plan → estimation affinée. Sans aucun des deux, il n'y a rien à mesurer : renvoie vers
   `/forge:pitch` ou `/forge:plan`. `forge/stack.md` signale les amplificateurs de charge
   (multi-canal, multi-thème, code ancien peu testé, CI lente).
3. **Calibration** : lis les `forge/story/*/estimate.md` du projet. Reste cohérent avec eux, et
   cale-toi sur leurs lignes `## Calibration` quand elles existent : un réalisé vaut mieux que ton
   a priori, qui tend à courir trop haut. Sans estimation passée, demande avant de chiffrer un
   point de comparaison (« une story comparable t'a pris combien, tout compris ? ») et s'il est
   rodé à l'assistant de code ; puis recalibre toute la décomposition au prorata de cette ancre,
   pas ligne par ligne.
4. **Chiffrage** : décomposition phase par phase dans les deux colonnes, avec les phases déjà
   faites marquées (`déjà fait` / `reste`), la marge argumentée par le flou réel, puis les deux
   totaux (somme, puis avec marge).
5. **Écriture** : `estimate.md` dans le dossier de la story, selon
   `${CLAUDE_SKILL_DIR}/references/template.md`. L'utilisateur ajuste ensuite une phase, un facteur
   ou la marge : recalcule et réécris.

## Story livrée : comparer à l'estimé

Si le document d'intention (pitch pour `f`, plan pour `r` et `t`) porte `> **Statut** : livrée`
et qu'un `estimate.md` existe, propose d'y ajouter une ligne de calibration plutôt que de
rechiffrer. Durée calendaire : première et dernière date de
`git log --follow --format=%as -- forge/story/NNN-x-slug/`. Demande les heures réellement passées
si l'utilisateur les connaît (git ne les donne pas), puis écris dans `## Calibration` :
`Réalisé : <h réelles ou « non relevé »> sur <n> jours (<date> → <date>) — estimé <Yia> h avec IA,
écart <±x %> : <cause principale en quelques mots>.` C'est la matière des prochaines estimations.

## Clôture

Affiche les deux totaux avec marge et la base (pitch ou plan). Si l'estimation repose sur le pitch
seul, rappelle de la relancer après le plan avant de t'engager fermement.

**Suite** — l'étape où en est la story, slug réel : pitch sans plan → `/forge:plan NNN-f-slug` ;
plan présent → `/forge:implem NNN-x-slug`.
Selon le cas — petite story sans plan : `/forge:implem NNN-f-slug` ; story livrée : `/forge:status`.
