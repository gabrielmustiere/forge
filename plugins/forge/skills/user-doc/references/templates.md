# Gabarits de pages

Le guide et la référence, que toute feature visible produit. Les commentaires `<!-- … -->` sont
des consignes, retirées de la page. Un gabarit précisé par `documentation/_conventions.md`
l'emporte. Exemple : une feature « import de clients depuis un fichier CSV », rangée dans
`clients/import/`.

## Guide

`documentation/<dossier>/<objectif-a-l-infinitif>.md`

```markdown
---
title: Importer des clients depuis un fichier CSV
description: Ajouter plusieurs clients d'un coup à partir d'un fichier CSV.
type: guide
public: [admin]
ordre: 20
statut: a-relire
features: [import-clients-csv]
stories: [042-f-import-clients-csv]
cases: [C01, C02, C05, C06]
---

# Importer des clients depuis un fichier CSV

Ce guide montre comment ajouter plusieurs clients d'un coup à partir d'un fichier CSV.

## Avant de commencer

- Vous avez le rôle **Administrateur**.
- Votre fichier est au format CSV, encodé en UTF-8, et fait moins de 5 Mo.
<!-- les prérequis, rien d'autre -->

## Étapes

### 1. Ouvrir l'écran d'import

Dans le menu, choisissez **Clients › Importer**.

![Écran d'import : un champ de sélection de fichier et le bouton « Importer », désactivé tant qu'aucun fichier n'est choisi](../img/import-clients-csv-01-ecran.png)
*L'écran d'import, avant le choix du fichier.*

### 2. Choisir le fichier

<!-- les variantes réelles, sous la forme « si… » -->
Si votre fichier n'a pas de ligne d'en-têtes, décochez **La première ligne contient les en-têtes**.

### 3. Lancer l'import

Une fois l'import terminé, le message « 42 clients importés » s'affiche et la liste des clients
s'ouvre.

## Si ça ne se passe pas comme prévu

<!-- un échec probable par sous-section, sa sortie, et le lien vers sa ligne de référence -->

### Le message « Le fichier dépasse la taille maximale autorisée (5 Mo) » s'affiche

Découpez le fichier et importez les morceaux l'un après l'autre.
Voir [C05 dans la référence](import-de-clients.md#cas-et-comportements).

## Voir aussi

- [Import de clients — référence](import-de-clients.md) : tous les cas et tous les messages.
```

## Référence

`documentation/<dossier>/<ecran-ou-notion>.md`, une par feature.

```markdown
---
title: Import de clients — référence
description: Tous les champs, cas et messages de l'import de clients.
type: reference
public: [admin]
ordre: 30
statut: a-relire
features: [import-clients-csv]
stories: [042-f-import-clients-csv]
cases: [C01, C02, C03, C04, C05, C06, C07, C08, C10]
---

# Import de clients — référence

Import en masse de fiches clients depuis un fichier CSV, dans le back-office.

## Accès

| Rôle | Accès |
|---|---|
| Administrateur | Écran **Clients › Importer**, lancement d'un import |
| Gestionnaire | Pas d'entrée de menu ; l'adresse directe affiche « Accès refusé » |

## Écran « Importer des clients »

| Élément | Type | Obligatoire | Valeurs | Défaut |
|---|---|---|---|---|
| Fichier | sélection de fichier | oui | `.csv`, 5 Mo maximum | — |

## Cas et comportements

<!-- tous les cas non exclus de la matrice, dans l'ordre des ID ; messages mot pour mot -->

| ID | Situation | Comportement | Message affiché |
|---|---|---|---|
| C01 | Fichier valide | Les clients sont créés, la liste des clients s'ouvre | « 42 clients importés » |
| C06 | Une ligne sans e-mail | La ligne est ignorée, les autres sont importées | « 1 ligne ignorée : e-mail manquant (ligne 7) » |

![Bandeau d'erreur sous le formulaire : « 1 ligne ignorée : e-mail manquant (ligne 7) »](../img/import-clients-csv-04-erreur-email.png)
*C06 — une ligne sans e-mail.*

## États

<!-- si la feature a un cycle de vie : un état par ligne et ce qu'on peut y faire ; sinon, section retirée -->

## Limites

- 5 Mo par fichier. Un seul import à la fois par compte.

## Effets sur le reste de l'application

- Chaque client importé reçoit l'e-mail de bienvenue.

## Hors périmètre

- L'import ne met pas à jour un client existant.
```

## Capture manquante

Quand une capture n'a pas pu être prise, la page garde son emplacement :

```markdown
:::note Capture à venir
C06 : bandeau d'erreur après l'import d'un fichier dont une ligne n'a pas d'e-mail.
:::
<!-- user-doc:capture-a-faire import-clients-csv-04-erreur-email.png -->
```

Le manifeste porte `status: à-faire` (ou le moyen du projet garde la capture en attente) ;
`/forge:user-doc --refresh` remplace le bloc par l'image.
