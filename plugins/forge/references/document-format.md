# Format des documents de story

Le contrat commun des documents écrits dans `forge/story/`. Les titres de section sont lus par
d'autres skills : ils s'écrivent au caractère près.

## 1. Dossier de story

`forge/story/NNN-<f|r|t>-<slug>/` — `f` feature, `r` refacto, `t` évolution technique.

Allouer un dossier : NNN = 1 + le plus grand numéro parmi les dossiers de `forge/story/` qui
correspondent à `^(\d{3})-[frt]-`, sur 3 chiffres (`001` si aucun). Le compteur est global, tous
types confondus. Slug en kebab-case, 2 à 5 mots. Si un dossier porte déjà ce slug, demande s'il
faut reprendre l'existant ou choisir un autre slug ; n'écrase rien.

| Document | Rôle | Écrit par | Durée de vie |
|---|---|---|---|
| `pitch.md` | Quoi livrer et pourquoi (fonctionnel) | `pitch` (+ `sync` : réalignement, cases, `Statut`) | durable : la référence des règles métier |
| `plan.md` | Comment livrer (technique) | `plan` (+ `implem` : cases, baseline, écarts ; + `sync` : critères de sortie, `Statut`) | document de travail, figé après livraison |
| `review.md` | Verdict sur le diff | `review` | seulement si un point reste ouvert |
| `report.md` | Ce qui n'a pas d'autre place | `sync` | seulement s'il y a quelque chose |
| `estimate.md` | Temps à facturer | `estimate` | durable |

Rien ne se recopie d'un document à l'autre : une copie diverge, et c'est elle qu'on lit.

## 2. En-tête

```markdown
# <Type> — <Titre réel de la story>

> **But** : <ce que ce document décide, en une ligne>
> **Story** : `forge/story/NNN-x-slug/`
> **Amont** : `pitch.md` <!-- ou « aucun » -->
> **Backlog** : `<slug-ligne>` <!-- pitch seulement, si la ligne du backlog existe -->
> **Statut** : livrée <!-- ajouté par sync, voir §6 -->
```

- `<Type>` = `Plan technique`, `Review`, `Report`, `Estimation`. Le pitch fait exception : son H1
  est le titre seul. Le titre dit ce que la story change ; c'est le titre de la story.
- Pas de date, de SHA, de version ni de nom de stack dans l'en-tête : git les porte.
- Une ligne `> **ADR** : forge/adr/NNNN-slug.md` peut fermer le bloc.
- `Backlog` n'est écrit que si la ligne a été retrouvée dans `forge/product-backlog.md`, jamais
  deviné : une valeur fausse coche la mauvaise ligne.

## 3. Registres

- **Fonctionnel** (pitch) : ce que vit l'utilisateur. Pas de nom de classe, de table, de fichier
  ni de framework ; une trouvaille technique se traduit en capacité (« `class Cart` » → « le
  client remplit un panier »). Test : l'utilisateur emploierait-il ce mot pour décrire son
  besoin ? Si oui, il est fonctionnel, même s'il a l'air technique.
- **Technique** (plan, review) : le code. Le plan d'une feature ne re-justifie pas le besoin, il
  renvoie au pitch.
- **Factuel** (report) : ce qui est, ce qui manque, avec la raison. Pas d'opinion.
- **Économique** (estimate) : des heures, jamais un montant.

## 4. Sections du pitch

| Section | Contenu |
|---|---|
| `## Contexte` | Le problème, pour qui, pourquoi maintenant. Court. |
| `## Règles métier` | Liste numérotée. Chaque règle est vérifiable. |
| `## Critères d'acceptation` | `- [ ]` observables, une par ligne, formulation stable (cochées en place par `sync`). |
| `## Impacts transverses` | Seulement les impacts réels (droits, données existantes, emails, i18n…). Aucun → `Aucun.` |
| `## Hors scope` | Ce qu'on ne fait pas. |
| `## Questions ouvertes` | Branches non tranchées, chacune avec sa recommandation. Les pistes techniques pour le plan y vont aussi, marquées `(plan)`. |

## 5. Sections du plan

| # | Section | f | r | t |
|---|---|:-:|:-:|:-:|
| 1 | `## Motivation` (un chiffre ou un fait vérifiable ; t : + pourquoi maintenant) | — | ✓ | ✓ |
| 2 | `## Approche retenue` | ✓ | ✓ | ✓ |
| 2a | `### Forme cible` | — | ✓ | — |
| 2b | `### Alternatives écartées` (table Alternative / Pourquoi écartée) | ✓ | ✓ | ✓ |
| 3 | `## Modèle de données` (sinon la phrase « Aucun impact modèle. ») | ✓ | ✓ | ✓ |
| 4 | `## Périmètre` (zones et fichiers clés, en puces — pas d'inventaire exhaustif) | ✓ | ✓ | ✓ |
| 4a | `### Clients identifiés` (appelants du code restructuré) | — | ✓ | — |
| 5 | `## Hors scope` | ✓ | ✓ | ✓ |
| 6 | `## Comportement externe à préserver` | — | ✓ | — |
| 7 | `## Métriques (baseline → cible)` (table Métrique / Baseline / Cible / Méthode ; baseline avec le commit mesuré) | — | — | ✓ |
| 8 | `## Retour arrière` (une ligne « `git revert` + redéploiement » si rien de plus n'est justifié) | — | — | ✓ |
| 9 | `## Stratégie de test` (table Code / Type / Ce qu'on vérifie, puis « Hors scope tests ») | ✓ | ✓ | ✓ |
| 9a | `### Tests de caractérisation` (entrée → sortie actuelle ; « aucun » argumenté avec le risque accepté) | — | ✓ | — |
| 10 | `## Ordre d'exécution` (étapes `1. [ ] **Nom** — objectif, vérification`, cochées par `implem`) | ✓ | ✓ | ✓ |
| 11 | `## Critères de sortie` (`- [ ]` vérifiables, cochés par `sync`) | ✓ | ✓ | ✓ |
| 12 | `## Risques et mitigations` (table Risque / Probabilité / Mitigation) | ✓ | ✓ | ✓ |
| 13 | `## Questions ouvertes` | ✓ | ✓ | ✓ |
| 14 | `## Écarts d'implémentation` (ajoutée par `implem` : écart — raison) | ✓ | ✓ | ✓ |

Le plan n'est pas réaligné après coup : il garde l'intention, et sa section 14 dit ce qui a
divergé et pourquoi.

## 6. Livraison

Une story est **livrée** quand son document d'intention (pitch pour `f`, plan pour `r`/`t`)
porte `> **Statut** : livrée` dans un commit. `sync` ajoute la ligne, `commit` ou `release` la livre : le
commit qui l'introduit est le commit de livraison.

- Commit de livraison : `git log -S'**Statut** : livrée' --format=%h -- <document> | tail -1`.
- Version : `git tag --contains <ce commit> --sort=v:refname | head -1`.
- Dates de la story : `git log --follow --format=%as -- forge/story/NNN-x-slug/`.

Une story d'avant la v9 a un `metadata.json` et pas de `Statut`. Elle compte comme livrée si ce
`metadata.json` porte `delivery`, ou si son `report.md` est commité. Son commit de livraison est alors
`delivery.commit`, à défaut le premier commit du `report.md`. Son rattachement au backlog est le
champ `backlog` du `metadata.json`. Aucun skill n'écrit plus ces fichiers.

## 7. Findings de review

Niveaux, dans cet ordre : **Bloquants** (bug, faille, régression, divergence avec l'intention),
**Importants** (à corriger avant commit sauf arbitrage), **Mineurs**.

Tags, catalogue fermé : `BUG`, `SECU`, `PLAN` (écart avec pitch ou plan non justifié), `ARCHI`,
`MIGRATION`, `TEST`, `PERF`, `CONV` (convention du projet), `ROBUSTESSE`, `I18N`, `UX`, `A11Y`,
`DOC`, `STYLE`. Un finding qui semble n'entrer nulle part va presque toujours dans `ARCHI`,
`PLAN` ou `ROBUSTESSE`.

```markdown
- [ ] **[TAG] <résumé en une phrase>** — `<chemin>:<ligne>` — <pourquoi + correctif appliqué ou action requise>.
```

La case cochée veut dire « corrigé pendant la passe ».

Verdict de `review.md` (champ `Statut`) : **PRÊT À COMMITER** · **PRÊT À COMMITER SOUS RÉSERVE**
(laquelle) · **CORRECTIONS REQUISES**.

## 8. Templates

Dans les `references/template.md` des skills : `<placeholder>` à remplacer entièrement, et des
commentaires `<!-- … -->` de consigne à retirer à la rédaction. L'en-tête reste. Une section sans
objet dit « Aucun » plutôt que de disparaître : une section absente ne se distingue pas d'un oubli.
