# Gabarit d'ADR — MADR léger

Format de `forge/adr/NNNN-<slug>.md`. L'ordre des sections est fixe : le lecteur navigue par
section. Les `<placeholder>` se remplacent entièrement, les commentaires `<!-- … -->` se retirent.

```markdown
# ADR-NNNN — <Titre court et factuel>

- **Statut** : <proposed | accepted | superseded by ADR-XXXX>
- **Date** : <AAAA-MM-JJ>
- **Déciders** : <noms ou rôles ; ligne retirée si inconnue>
- **Story liée** : `forge/story/NNN-x-slug/` <!-- vide si l'ADR n'a pas de story -->

## Contexte

<!-- 3 à 6 phrases. Le signal qui a obligé à trancher, le problème, les contraintes (techniques,
organisationnelles, légales, délai), ce qui est hors du périmètre de la décision. Un lecteur qui
ne connaît pas le projet comprend pourquoi il fallait choisir. En `proposed` : la branche restée
ouverte. -->

## Decision drivers

<!-- 2 à 5, du plus important au moins important. -->

1. <Driver — formulation courte, ex. « tenir 10 000 requêtes/s en pointe »>
2. <Driver>

## Options considérées

### Option A — <nom court>

<2 ou 3 phrases : le composant, ce qui change concrètement, l'exploitation, le coût.>

- Driver 1 : <oui | non | partiel> — <pourquoi>
- Driver 2 : <…>
- Compromis : <réversibilité, coût de migration, expertise interne, dette>

### Option B — <nom court>

<Idem.>

### Option C — Statu quo

<Ne rien changer : pourquoi c'est tentant, pourquoi c'est insuffisant au regard des drivers.>

## Décision

**Option retenue : <A | B | …>**

<La justification par les drivers. Ex. : « A est la seule à satisfaire le driver 1 sans alourdir
l'exploitation (driver 3) ; le coût d'apprentissage est accepté car l'équipe utilise déjà Redis
sur le projet X. »>

## Conséquences

**Positives**

- <Ce que la décision permet ou simplifie>

**Négatives / coûts assumés**

- <Latence, dépendance d'exploitation, surcoût, apprentissage, dette>

**Suites obligatoires**

- [ ] <Action concrète induite : migration, tableau de bord, runbook, ADR de suivi>

## Links

- Document source : `forge/story/NNN-x-slug/<pitch | plan | review | report>.md`
- Remplace : ADR-XXXX <!-- ou « Remplacé par : ADR-YYYY » sur l'ancien -->
- ADR liés : ADR-YYYY <!-- dépendances, contraintes -->
- Références externes : <documentation, RFC, post-mortem>
```

Une ligne de `Links` sans objet se retire ; la section reste, avec « Aucun » si tout est vide.

## Règles de rédaction

- **Titre factuel** : il décrit la décision, pas le processus (`Cache des sessions en Redis`, pas
  `On choisit Redis`).
- **Pas de superlatif** : « la meilleure solution » n'a pas de sens. Une option est retenue au
  regard des drivers, pas dans l'absolu.
- **Pas de futurologie** : pas de « on pourra plus tard… » sans tâche concrète. Une suite
  obligatoire va dans « Suites obligatoires », cochable ; une suite hypothétique ne s'écrit pas.
- **Un ADR remplacé reste lisible** : il garde son texte, change de statut et pointe vers son
  successeur. On comprend ainsi la trajectoire.
