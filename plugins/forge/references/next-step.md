# Annoncer la suite (référence partagée)

Référence chargée par **chaque skill qui produit un livrable** : elle fixe la dernière chose que
l'utilisateur lit en fin de passe — la commande à taper ensuite. Elle répond à une question :
comment un utilisateur qui ne connaît pas le pipeline sait-il quoi faire, sans relire `/forge:help`.

## Pourquoi cette référence existe

Aucun skill du pipeline ne se déclenche seul ([`skill-boundaries.md`](skill-boundaries.md) §1) :
Claude ne peut pas lancer l'étape suivante, c'est l'utilisateur qui tape. La fin d'une passe est
donc **le seul moment** où le pipeline peut le guider — et c'est précisément là qu'il se demande
« et maintenant ? ».

Trois défauts font perdre un utilisateur à cet endroit :

1. **Une commande qui ne marche pas.** Un skill de plugin ne répond qu'à son nom préfixé :
   `/forge:sync`, jamais `/sync`. Pire, `/help`, `/status` et `/review` existent nativement dans <!-- contre-exemple -->
   Claude Code : recopier « → `/review` » lance une autre revue, sans erreur, hors du pipeline. <!-- contre-exemple -->
2. **Pas de suite du tout.** L'utilisateur rouvre `/forge:help`, lit 300 lignes et devine.
3. **Trois suites à égalité.** Ce n'est pas un conseil, c'est un menu.

## Le format

Le bloc **Suite** est la **dernière chose affichée** par le skill — après le récapitulatif et après
l'éventuelle proposition d'ADR ([`adr-prompting.md`](adr-prompting.md)). Il tient en deux à quatre
lignes :

```markdown
**Suite** — `/forge:feature-plan 047-f-filtres` : concevoir la solution technique de ce pitch.
Selon le cas — `/forge:estimate 047-f-filtres` si le client attend un chiffrage avant d'engager le plan.
```

Règles :

1. **Une seule commande recommandée**, en tête, sur la ligne `**Suite**`. C'est celle qu'un
   utilisateur pressé tape sans lire la suite.
2. **Toujours le préfixe** `/forge:` — sans exception, y compris dans les gabarits de sortie.
3. **Prête à copier** : l'argument est la **vraie valeur** de la passe (le slug `NNN-x-slug` de la
   story qu'on vient de traiter), jamais un gabarit `<slug>` quand la valeur est connue.
4. **Une raison en une proposition** après les deux-points : ce que la commande va faire *pour
   cette story*, pas la définition générique du skill.
5. **Zéro à deux alternatives**, chacune sur une ligne `Selon le cas —` et chacune avec une
   **condition vérifiable** par l'utilisateur (« si l'écran change », « si le chiffrage n'est pas
   fait »). Une alternative sans condition est une seconde recommandation : supprime-la.
   Exception : quand la suite de la chaîne est **fixe** (après une implémentation : revue, puis
   `sync`, puis `commit`), une ligne `Puis —` peut la tracer jusqu'au bout. C'est un chemin, pas
   un choix : l'utilisateur voit d'un coup combien d'étapes il lui reste.
6. **Nommer, pas lancer.** Le skill ne lance pas la suite et ne demande pas « veux-tu que je
   lance… ? » — il ne le peut pas. La formulation reste impérative et neutre : la commande, sa
   raison.
7. **Changement de phase → session neuve possible.** Entre le cadrage et l'implémentation, la
   session est souvent chargée d'échanges qui ne servent plus : les artifacts portent le contexte.
   Les plans ajoutent donc, sur une ligne à part : « Session longue ? `/clear` d'abord — le
   `plan.md` suffit à reprendre. »
8. **Quand la story est finie**, la suite n'est pas « rien » : c'est la prochaine chose à faire
   **dans le projet** (ligne de backlog suivante, release, ou `/forge:status` en dernier recours).

## Les transitions

La suite se choisit dans cette table, d'après ce que la passe a constaté. Elle est l'envers de la
table « Reprendre par » de `/forge:status` (Phase 3) : un skill annonce en sortie ce que `status`
conseillerait à la reprise. Les deux ne doivent jamais se contredire.

| Skill terminé | Suite recommandée | Selon le cas |
|---|---|---|
| `vision` | `/forge:product-backlog` | `/forge:feature-pitch <besoin>` si une feature précise presse ; `/forge:stack` si le code existe et que `forge/stack.md` manque |
| `product-backlog` | `/forge:feature-pitch <première ligne MVP non cochée>` | — |
| `stack` | `/forge:agents-md` si `AGENTS.md` manque ou n'est pas importé par `CLAUDE.md`, sinon `/forge:status` | `/forge:vision` si `forge/vision.md` manque |
| `agents-md` | `/forge:commit` (les instructions projet se versionnent avant tout le reste) | `/forge:rules` si des conventions propres à une zone ont été repérées ; `/forge:vision` si `forge/vision.md` manque |
| `rules` | `/forge:commit` | — |
| `feature-interview` | `/forge:feature-pitch <NNN-f-slug>` | — |
| `feature-pitch` | `/forge:feature-plan <NNN-f-slug>` | `/forge:estimate <NNN-f-slug>` si un chiffrage doit précéder l'engagement |
| `feature-plan` · `refactor-plan` · `tech-plan` | `/forge:<track>-implem <slug>` | `/forge:grill <slug>` en session neuve pour éprouver le plan ; `/forge:estimate <slug>` si le chiffrage n'est pas fait |
| `feature-implem` | `/forge:review <slug>` | `/forge:test-scenario <scénario du pitch>` si la feature a une interface |
| `refactor-implem` · `tech-implem` | `/forge:review <slug>` | — |
| `test-scenario` | `/forge:review <slug>` si la revue n'est pas faite, sinon `/forge:sync <slug>` | l'implem du track si le scénario échoue |
| `review` | verdict sans bloquant → `/forge:sync <slug>` | point bloquant → l'implem du track, `/forge:<track>-implem <slug>` |
| `sync` | `/forge:commit` | `/forge:user-doc <NNN-f-slug>` si la feature change ce que voit l'utilisateur (avant le commit, qui l'embarquera) |
| `user-doc` | `/forge:commit` | `/forge:user-doc <story> --refresh` si des captures restent à faire |
| `commit` (story livrée) | `/forge:feature-pitch <prochaine ligne non cochée du backlog>` | `/forge:release` si des livraisons non taguées s'accumulent ; `/forge:status` s'il n'y a pas de backlog |
| `release` | `/forge:status` | — |
| `estimate` | l'étape où en est la story : `/forge:feature-plan` sans `plan.md`, sinon `/forge:<track>-implem` | — |
| `adr` | la commande que la story attendait avant l'ADR (ex. `/forge:feature-implem <slug>` si l'ADR est sorti du plan) | `/forge:status` si l'ADR est né d'un topic libre |
| `doc-feature` | `/forge:commit` | `/forge:refactor-plan <zone>` si la cartographie révèle une zone à restructurer ; `/forge:feature-pitch <besoin>` si elle préparait une évolution |
| `glossary` · `migrate-forge` · `backfill-metadata` | `/forge:commit` | — |

`<track>` vaut `feature`, `refactor` ou `tech` selon la lettre du slug (`f`, `r`, `t`).

**Hors périmètre** : `status` (sa reprise conseillée *est* la suite), `grill` (il nomme le skill qui
intégrera la synthèse) et `help` (sommaire statique) suivent leur propre règle de sortie.
