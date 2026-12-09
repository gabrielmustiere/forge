# Plan technique — <Titre réel de la story>

> **But** : <ce que ce plan décide, en une ligne>
> **Story** : `forge/story/<NNN>-<f|r|t>-<slug>/`
> **Amont** : `pitch.md` <!-- f ; « aucun » pour r et t -->

<!--
Consignes, à retirer avec tous les commentaires :
- Une section marquée [r], [t] ou [r, t] n'existe que pour ces types : supprime-la pour les
  autres. Les sections sans marque sont communes et restent, avec « Aucun. » et la raison si
  elles sont sans objet.
- Les titres s'écrivent au caractère près : implem, review, sync, status et estimate les
  cherchent par leur nom.
- Registre technique. Ni inventaire exhaustif de fichiers ni code recopié : le diff les donne.
- Une ligne `> **ADR** : forge/adr/NNNN-slug.md` peut fermer l'en-tête.
-->

## Motivation

<!-- [r, t] État actuel et friction, avec au moins un chiffre ou un fait vérifiable (lignes,
occurrences, durée mesurée, incident). Conséquence si on ne fait rien. Pas de valeur métier. -->

<État actuel, friction, chiffre ou fait vérifiable.>

**Pourquoi maintenant** : <déclencheur ou échéance> <!-- [t] -->

## Approche retenue

<!-- Un ou deux paragraphes d'architecture : quelle couche porte quoi, comment les pièces
s'assemblent, quels mécanismes du stack sont mobilisés et pourquoi ceux-là. t : nouvelle
dépendance ou non, impact sur les clients existants. -->

<Solution retenue.>

### Forme cible

<!-- [r] La structure après le refacto : arborescence si une couche apparaît, interface clé,
et comment les anciens appelants consomment la nouvelle forme. -->

<Forme cible.>

### Alternatives écartées

<!-- Deux à quatre options rejetées. C'est le seul « pourquoi » que le code ne dira pas : sans
lui, la review repose la question. -->

| Alternative | Pourquoi écartée |
|---|---|
| <alternative> | <raison en une phrase> |

## Modèle de données

<!-- Seulement si une structure persistante change : champs (type, nullable, contrainte),
index, relations (côté propriétaire, cascade), migration et reprise des données existantes.
Sinon, la phrase exacte ci-dessous. -->

Aucun impact modèle.

## Périmètre

<!-- Zones et fichiers clés, en puces. Pas d'inventaire exhaustif. -->

- <zone ou fichier clé> — <ce qui y change>

### Clients identifiés

<!-- [r] Tout ce qui appelle le code restructuré, par catégorie (vues, tests, configuration,
E2E, scripts), chacune dite affectée ou non. « Aucun client affecté » écrit vaut mieux qu'un
trou. -->

- <catégorie> — <affectée ou non, et pourquoi>

## Hors scope

<!-- Ce que ce plan ne fait pas côté technique (le hors scope métier est dans le pitch) :
chantiers voisins non embarqués, optimisations remises à plus tard. -->

- <sujet exclu> — <raison>

## Comportement externe à préserver

<!-- [r] Les invariants observables, chacun dit « inchangé » : URLs et routes, signatures
publiques, réponses (statuts, formats), effets de bord (envois, événements, journaux), vues
rendues, messages, droits et cloisonnement. Implem s'y réfère à chaque étape. -->

- **<invariant>** : inchangé.

## Métriques (baseline → cible)

<!-- [t] Cible chiffrée ou critère binaire vérifiable (`grep` → 0, `curl` → 200). Baseline
mesurée sur le code actuel, avec le hash du commit ; implem la remesure sur HEAD. Si on ne sait
pas mesurer, la baseline vaut « à mesurer » et l'étape 1 instrumente. -->

| Métrique | Baseline | Cible | Méthode |
|---|---|---|---|
| <métrique> | <valeur> (`<hash>`) | <cible> | <commande ou procédure> |

## Retour arrière

<!-- [t] Un kill switch seulement si un chemin critique de production change de comportement :
nom du drapeau ou de la variable, état par défaut, vérification OFF/ON/OFF, observation et
retrait du drapeau s'ils sont prévus. Sinon, cette seule ligne. -->

`git revert` + redéploiement.

## Stratégie de test

<!-- Le contrat de test, pas le code des tests ; niveaux et outils du projet. r : la table
commence par les tests existants qui servent de filet. t : une cible n'est pas un test ; ce qui
ne se vérifie qu'en environnement réel va en hors scope tests et devient une étape de bascule. -->

| Code | Type | Ce qu'on vérifie |
|---|---|---|
| `<chemin>` | <unit / functional / E2E> | <cas nominaux et cas d'erreur> |

**Hors scope tests** :

- <ce qu'on ne couvre pas> — <raison>

### Tests de caractérisation

<!-- [r] Les tests à écrire avant toute modification du code de production. Ils capturent ce
que le code fait aujourd'hui, sans juger ; implem les voit verts sur l'ancien code avant de
toucher quoi que ce soit. Si aucun n'est nécessaire : « Aucun », argumenté, avec le risque
accepté. -->

| Test à créer | Entrée → sortie actuelle | Type |
|---|---|---|
| `<chemin>` | <entrée> → <sortie observée aujourd'hui> | <type> |

## Ordre d'exécution

<!-- Étapes dans l'ordre des dépendances, chacune vérifiable seule ; implem les coche `[x]` une
fois livrées et vérifiées. f : des fondations vers l'interface, les tests dans l'étape qui crée
le code qu'ils couvrent. r : étape 1 = caractérisation ; dire où l'ancien et le nouveau code
coexistent. t : étape 1 = instrumentation si la baseline n'est pas mesurable ; une bascule
d'environnement est une étape, avec ses prérequis d'infra. -->

1. [ ] **<Nom de l'étape>** — <objectif>. Vérification : <commande ou critère observable>.
2. [ ] **<Nom de l'étape>** — <objectif>. Vérification : <…>.

## Critères de sortie

<!-- Vérifiables, cochés par sync. Commandes du projet, jamais inventées. r : caractérisation
verte avant et après. t : cibles de la section Métriques reprises en binaire, kill switch
vérifié s'il existe. -->

- [ ] <critère vérifiable>
- [ ] Suite de tests du projet verte, sans régression.

## Risques et mitigations

<!-- Risques techniques (les risques métier sont dans le pitch) : cloisonnement, performance,
migration irréversible, dépendance externe, comportement non couvert par les tests. -->

| Risque | Probabilité | Mitigation |
|---|---|---|
| <risque> | <faible / moyenne / élevée> | <mitigation concrète> |

## Questions ouvertes

<!-- Les branches déléguées ou laissées ouvertes pendant l'atelier, chacune avec sa
recommandation. Aucune → « Aucune. » -->

- **<Question>** : <énoncé>. Options : (a) …, (b) …. Recommandé : (a), <raison>.

<!-- `## Écarts d'implémentation` est ajoutée en fin de document par /forge:implem : ne l'écris
pas ici. -->
