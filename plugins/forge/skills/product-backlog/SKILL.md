---
name: product-backlog
description: "Traduit la vision en domaines, capacités, parcours et backlog MVP/V2/V3, avec l'avancement dérivé des stories livrées et la dette ouverte. Écrit ou fait évoluer `forge/product-backlog.md`, lu par `pitch`."
user_invocable: true
disable-model-invocation: true
effort: medium
argument-hint: "[intention ou domaine ciblé]"
allowed-tools:
  - Write
  - Edit
  - Bash(mkdir:*)
  - Bash(git grep:*)
  - Bash(git log:*)
  - Bash(git show:*)
---

# /forge:product-backlog

Écrit `forge/product-backlog.md` : la carte des capacités du produit et le backlog priorisé qui en
découle, assez précis pour que `/forge:pitch` prenne une ligne et la cadre sans repasser
par la vision. Le registre est fonctionnel : des acteurs, des actions, des règles métier ; ni
entité, ni table, ni endpoint.

`forge/vision.md` est requis. S'il manque, arrête-toi et propose `/forge:vision`.

## Ouvrir la session

1. Lis `forge/vision.md` et le backlog s'il existe. Les lignes de `## Évolutions` de la vision
   datées après le dernier commit du backlog (`git log -1 --format=%as -- forge/product-backlog.md`)
   sont des décisions pas encore répercutées : signale-les d'abord.
2. Réconcilie l'avancement (section suivante) et restitue-le en une ligne : « Avancement : MVP 3/8,
   V2 0/5 ; décochée : `slug-x` (aucune story livrée) ; orpheline : `053-f-…` ». Rien à corriger :
   « Avancement à jour. »

La demande dit le reste :

- pas de fichier → l'atelier complet de `${CLAUDE_SKILL_DIR}/references/phases-creation.md` ;
- un ajout (capacité, parcours, règle, ligne) ou une correction (reformulation, repriorisation,
  retrait) → seulement les éléments touchés, puis le contrôle de cohérence ;
- une refonte (« réajustement complet », vision refondue) → les phases à nouveau, en reprenant ce
  qui tient encore. Git garde l'ancien fichier.

## Avancement : dérivé, jamais saisi

Une ligne est cochée si et seulement si une story dont le pitch porte ``> **Backlog** : `<slug>` ``
a `> **Statut** : livrée` dans HEAD. Une commande donne toutes les paires :

```bash
git grep -F -e '**Backlog**' -e '**Statut** : livrée' HEAD -- 'forge/story/*/pitch.md'
```

- Ni la parole de l'utilisateur, ni une case cochée à la main, ni une story en cours ne cochent une
  ligne : la case dit « livré », pas « prévu ». Un pitch modifié mais non commité ne compte pas.
- La ligne `Backlog` du pitch est le seul appariement. Une story `f` qui n'en a pas n'est rattachée
  à rien, même si son slug ressemble à une ligne : ne l'apparie pas au jugé. Propose la ligne
  qu'elle sert (une nouvelle s'il le faut) ; une fois validé, écris ``> **Backlog** : `<slug>` `` à
  la fin de l'en-tête de son pitch, seule retouche que tu fais hors de ton fichier.
- Plusieurs stories sur une ligne : cochée dès que l'une est livrée.
- Un `Backlog` qui pointe un slug absent du fichier : signale-le, ne supprime rien.
- Les compteurs `n/N livrées` se recalculent avec les cases, jamais à part.

`/forge:sync` coche la ligne de la story qu'il clôt ; la réconciliation complète se fait ici, à
chaque ouverture.

Compatibilité : un backlog d'avant la v9 perd ses lignes d'état à la première passe et ses cases se
recalculent depuis git. Une story livrée avant la v9 n'a pas de `Statut` : elle compte et se
rattache selon `${CLAUDE_SKILL_DIR}/../../references/document-format.md` §6.

## L'atelier

Suis `${CLAUDE_SKILL_DIR}/../../references/grilling.md` : propose domaines, capacités et priorités
en hypothèses tirées de la vision, et ne questionne que sur les vraies bifurcations (ce qui est
MVP, ce qui sort du périmètre).

Refuse :

- un domaine vague (« back-office », « gestion ») ;
- une capacité sans verbe d'action (« gestion des utilisateurs ») ;
- une ligne rattachée à aucune capacité, ou qui ne sert rien de la vision (problème, audience,
  principe, North Star) ;
- une ligne qui contredit un anti-objectif : c'est `/forge:vision` qu'il faut rouvrir ;
- un MVP qui porte plus de la moitié des lignes.

Contrôle de cohérence après un ajout ou une correction : doublon sous un autre nom, parcours cassé
ou ligne orpheline après un retrait, ligne MVP qui dépend d'une ligne V2. Retirer ou reformuler une
ligne cochée demande une raison : elle est en production.

## Écrire

Montre en quelques lignes ce que tu vas écrire, puis écris `forge/product-backlog.md`
(`mkdir -p forge`) selon `${CLAUDE_SKILL_DIR}/references/template.md`, corrections d'avancement
comprises. Une ligne ajoutée naît décochée, sauf si un pitch livré s'y rattache.

`## Dette` ne se dérive pas : `/forge:sync` y ajoute les dettes des stories, l'utilisateur ou la
story qui en traite une la coche. Ne la recalcule pas.

Termine par un résumé : domaines, capacités, parcours, lignes par horizon avec leur compteur, et
les capacités qu'aucune ligne ne sert (oubli, anti-objectif ou capacité obsolète). Puis :

**Suite** — `/forge:pitch <slug de la première ligne MVP non cochée>` : cadrer « <pitch de
la ligne> », prochaine feature du MVP.
