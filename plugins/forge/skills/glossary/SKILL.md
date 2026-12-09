---
name: glossary
description: "Crée ou reprend le glossaire fonctionnel d'une application (`forge/glossaire.md` ou une page de `documentation/`) : les notions visibles à l'écran, pour qui ne lit pas le code. « Fais un glossaire », « définis le vocabulaire »."
user_invocable: true
disable-model-invocation: true
effort: medium
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash(ls:*)
  - Bash(grep:*)
  - Bash(date:*)
  - Bash(git log:*)
  - Bash(git diff:*)
  - Bash(git show:*)
  - Bash(git status:*)
---

# /forge:glossary — Glossaire fonctionnel

Le glossaire s'adresse à des gens qui ne liront jamais le code : utilisateurs, nouveaux
arrivants, support, direction. Ils n'ont que l'interface sous les yeux. Trois constats en
découlent :

- un terme qu'ils ne peuvent pas rencontrer à l'écran ne leur sert à rien ;
- un terme défini avec un autre mot que celui du bouton les égare ;
- une définition fausse leur coûte plus cher qu'une définition absente.

Le glossaire dit ce que veut dire un mot, pas comment s'en servir (c'est `/forge:user-doc`). Le
skill ne corrige pas le vocabulaire des autres documents ni les libellés du code : il signale
l'écart et nomme le propriétaire (`/forge:vision`, `/forge:product-backlog`, `/forge:sync`,
`/forge:implem` pour un libellé). Il n'écrit rien dans `forge/story/`.

## Où il vit

Par défaut, `forge/glossaire.md`. Si le projet a une documentation au standard
(`documentation/index.md` avec `standard:`), le glossaire peut y vivre en page `reference`
(emplacement selon `documentation/_conventions.md`, souvent `documentation/reference/glossaire.md`),
avec le frontmatter du standard (`${CLAUDE_SKILL_DIR}/../../references/documentation-standard.md`) :
`statut: a-relire` à la création comme après modification d'une page `validee` (qui perd alors
`validee_par` et `validee_le`) ; pas de ligne de date dans le corps, la fraîcheur se lit dans git.
Propose cette option à la création quand la documentation existe.

S'il en existe déjà deux, demande lequel fait foi avant d'écrire, et ne touche qu'à celui-là ;
l'autre se signale comme doublon à retirer ou à réduire à un renvoi.

## La règle d'or : seulement ce qu'on voit à l'écran

Une notion n'entre que si on peut la rencontrer en utilisant l'application : libellé de bouton,
titre de colonne, badge, statut, entrée de menu, message, indicateur affiché.

Exclus :

- noms de classes, tables, propriétés, enums, routes et fichiers ;
- références aux stories, ADR, tickets et documents de conception ;
- données stockées jamais affichées (horodatages techniques, compteurs internes, audit) ;
- métriques produit que l'application n'affiche pas (une North Star n'est pas une notion
  d'interface) ;
- planification interne absente de l'écran (horizons MVP/V2, priorités du backlog) ;
- maquettes, et ce qui est prévu au backlog sans être livré.

Une fonctionnalité en cours (code non commité, story ouverte) peut encore changer : l'utilisateur
décide de l'inclure, de la marquer « à venir » ou de la retirer.

## Règles de rédaction

1. **Le libellé exact de l'interface**, avec sa casse et ses accents. Le document de conception
   dit « Livraison », le badge affiche « Livrée » : c'est « Livrée », et l'écart se signale.
2. **La langue de l'interface**, lue dans la locale par défaut, les traductions ou les templates,
   ni celle du code ni celle de la conversation.
3. **Les calculs en mots, avec un exemple chiffré** que le lecteur refait de tête devant l'écran :
   « si 40 % du travail a pris 8 jours, les 60 % restants en prendront 12 ». Ni formule ni nom de
   variable.
4. **Qui voit quoi, qui peut faire quoi**, avec le nom du rôle tel que l'interface l'affiche.
5. **Court et juste plutôt que complet et douteux.** Une phrase qui ne se vérifie pas se retire.
6. **Le vocabulaire imposé par le projet** (CLAUDE.md, AGENTS.md, `.claude/rules/`, mots bannis)
   s'applique.
7. **Aucune phrase ne suppose la lecture du code ou des documents internes.**

Squelette et exemples bons / mauvais : `${CLAUDE_SKILL_DIR}/references/template.md`.

## Déroulement

**Repérer l'interface.** Templates, composants front, fichiers de traduction : ils sont la source
de vérité, tout le reste sert à ne rien oublier. `forge/stack.md` dit souvent où ils sont. Relève
la langue de l'interface et les mots bannis.

**Recenser les candidats**, sans rédiger, chacun avec sa provenance : `forge/vision.md`,
`forge/product-backlog.md`, les `pitch.md` des stories `f` livrées, `documentation/` ; le modèle
(entités, enums et leurs libellés, services qui calculent une valeur affichée).

**Vérifier chaque terme dans l'interface** (`grep -rli "<terme>"` sur les dossiers d'interface et
de traduction). Suis une clé de traduction jusqu'au fichier de la langue affichée ; pour un statut,
un rôle ou un badge, lis la méthode qui produit le libellé et relève toutes ses valeurs.

| Le terme… | Conduite |
|---|---|
| s'affiche tel quel | retenu |
| s'affiche sous un autre mot | retenu avec le mot affiché ; l'écart se signale |
| ne s'affiche nulle part | écarté, avec la raison (donnée interne, conception, non livré) |

L'interface fait foi sur les documents de conception, pour le mot comme pour le comportement. Un
calcul affiché s'explique après lecture du service qui le produit et vérification sur un exemple ;
si la règle ne se comprend pas avec certitude, définis l'indicateur sans expliquer le calcul.

**Relever les menus dans le code**, jamais de mémoire : layout et composant de menu, groupes,
entrées, page atteinte, et les conditions de rôle qui les masquent. C'est la dernière section, et
la source la plus fiable de « qui voit quoi ».

**Croiser avec la livraison** :

| État | Preuve | Conduite |
|---|---|---|
| Livré | code commité ; story dont le document d'intention porte `> **Statut** : livrée` ; ligne cochée au backlog | entre |
| En cours | code non commité ; story sans `Statut : livrée` | à soumettre |
| Prévu | ligne de backlog non cochée, aucun code | écarté |
| Maquette | données en dur, prototype, route de démonstration | écarté |

Soumets toutes les notions en cours en une seule question : inclure, « à venir », ou retirer
(recommandé : retirer si le libellé n'est pas stable, « à venir » sinon).

**Rédiger** selon le squelette : sections par thème dans l'ordre où un utilisateur les découvre
(personnes et rôles, objets principaux, cycle de vie, actions, indicateurs, pages), pas dans
l'ordre alphabétique ; des sous-listes pour les valeurs d'un statut ou d'un rôle ; menus et
navigation en dernier ; « _(à venir)_ » après le terme d'une notion en cours retenue.

**Relire comme un nouvel arrivant**, le premier jour, sans accès au code : chaque phrase se
comprend devant l'écran. Puis traque les identifiants restants :

```bash
grep -nE '`[A-Z][a-zA-Z]+`|::|[0-9]{3}-[frt]-|\bADR\b|\.php|\.ts\b|src/' <fichier du glossaire>
```

Chaque occurrence se réécrit avec le mot de l'interface ou disparaît ; les mots bannis aussi.

## Reprise complète

Le glossaire existe : tu le retouches, tu ne le réécris pas (il peut contenir des formulations
écrites à la main ; garde son style).

1. Point de départ : la date de sa ligne d'en-tête, sinon `git log -1 --format=%cs -- <fichier>`.
2. Ce qui a changé depuis : `git log --since=<date>` sur les fichiers d'interface et de
   traduction, les stories livrées depuis, les lignes de backlog cochées depuis.
3. Revérifie chaque terme existant : un terme disparu se retire, un libellé renommé se corrige.
4. Passe les nouveautés par la vérification, les menus et le croisement avec la livraison.
5. `Edit` ciblé sur les seules définitions concernées ; une nouvelle notion se place dans son
   thème, selon l'ordre de découverte. Mets à jour la date de l'en-tête (`forge/glossaire.md`).

Rien n'a changé : ne touche pas au fichier, pas même à la date, et dis-le en une ligne.

Après la création, `/forge:sync` tient le glossaire à jour à chaque clôture de story ; la reprise
complète sert à rattraper ce qui est passé hors du pipeline.

## Clôture

- Notions : nombre et sections ; en reprise, ajoutées / modifiées / retirées avec leur preuve.
- Écartées : une ligne chacune, avec la raison.
- Incohérences de vocabulaire, listées et non corrigées : document, mot trouvé, mot attendu, skill
  propriétaire. Un libellé de l'interface qui contredit le vocabulaire imposé renvoie vers
  `/forge:implem`.
- À la création : la ligne de renvoi à ajouter dans le `README.md` ou l'`AGENTS.md` pour qu'on
  trouve le glossaire (`/forge:agents-md` pour l'`AGENTS.md`).

**Suite** — `/forge:commit` : versionner le glossaire, si aucune story n'est en cours.
Selon le cas — une story en cours : reprendre l'étape où elle en était (`/forge:status` si tu ne
sais plus laquelle).
