# Traçabilité et manifeste de captures

Ce que `/forge:user-doc` écrit en plus du standard : les champs de traçabilité vers le pipeline,
les identifiants de cas et le manifeste de captures par défaut.

## Champs de traçabilité

```yaml
features: [import-clients-csv]
stories: [042-f-import-clients-csv, 057-f-import-clients-xlsx]
cases: [C01, C02, C04, C11]
```

| Champ | Règle |
|---|---|
| `features` | Clé de feature : la valeur de la ligne `> **Backlog** :` du pitch, sinon le slug de la story sans `NNN-f-`. Elle ne change jamais, même si le titre évolue : c'est elle qui relie les pages d'une feature. Une en général, plusieurs pour une explication transverse. |
| `stories` | Dossiers de story (sans `forge/story/`) qui ont façonné la page, dans l'ordre chronologique. On ajoute, on ne retire pas. |
| `cases` | ID des cas que la page documente ; pour la référence, tous les cas non exclus. |

Une page écrite sans story (`--theme`) n'a ni `stories` ni `features`, et a des `cases` si elle a
une matrice. Ni SHA, ni version, ni auteur : git les donne, et le commit de livraison comme sa
version se retrouvent depuis la story (`references/document-format.md` §6 du plugin).

## Identifiants de cas

- `C01`, `C02`… uniques dans une feature (ou dans le sujet d'un thème), attribués dans l'ordre de
  la matrice. La table « Cas et comportements » de la référence est le registre.
- Un cas modifié garde son ID. Un cas supprimé disparaît de la table, son ID n'est jamais
  réutilisé, et le message de commit le nomme (« C07 retiré : la limite de 500 lignes est levée »).

## Manifeste de captures par défaut

Seulement quand `_conventions.md` ne déclare aucun moyen de capture : `captures.yml` dans le `img/`
où vont les images. Il dit comment refaire chaque capture, pour qu'un rafraîchissement donne la
même vue sur l'interface à jour.

```yaml
viewport: 1280x800
captures:
  - file: import-clients-csv-01-ecran.png
    case: C01
    page: clients/import/importer-des-clients.md
    url: /admin/customers/import
    account: admin
    state: aucun import en cours
    steps: Ouvrir Clients › Importer
    frame: page
    status: ok
    captured: 2026-11-14
```

| Champ | Règle |
|---|---|
| `viewport` | Commun au manifeste ; une capture peut le surcharger (`390x844`) si le pitch vise le mobile. |
| `file` | `<feature>-<NN>-<description>.png`, préfixé par la clé de feature pour éviter les collisions. Stable : une capture reprise garde son nom. |
| `case` | Le cas illustré, un seul. |
| `page` | La page qui l'affiche, relative à `documentation/`. |
| `url` | Chemin relatif à l'URL de base de l'environnement, jamais un hôte. |
| `account` | Rôle du compte de test (`admin`, `client`), jamais un identifiant ni un mot de passe. |
| `state` | État des données nécessaire avant la prise de vue. |
| `steps` | Actions pour arriver à l'écran, en termes d'interface. |
| `frame` | `page`, ou `élément : <description>`. |
| `status` | `ok` ou `à-faire` (pas encore prise, ou à reprendre). |
| `captured` | Date de la dernière prise de vue, `null` si à faire. |

## Mise à jour d'une page existante

Pour chaque page réellement modifiée, par `Edit` ciblé (elle peut contenir des ajouts manuels) :

1. ajoute la story à `stories` si elle n'y est pas (rien en `--theme` ni en `--reprendre`) ;
2. mets `cases` à jour ;
3. statut : une page créée est `a-relire` ; une page `validee` repasse à `a-relire` et perd
   `validee_par` et `validee_le` ; une page `a-reprendre` dont toutes les demandes sont traitées
   repasse à `a-relire` ; `brouillon` et `a-relire` gardent le leur.

Une page que la passe ne change pas n'est pas touchée. Le manifeste se met à jour à chaque capture
prise, reprise ou ajoutée.

## Lien avec git

- En mode story, la documentation part dans le commit de livraison avec le code : `git log
  --follow` sur une page liste les livraisons qui l'ont fait évoluer, et `blame` relie chaque ligne
  à la sienne.
- Une image reprise garde son nom : le diff GitHub l'affiche avant et après.
- Après la livraison (`--refresh`, `--theme`, `--reprendre`, enrichissement tardif), la page part
  dans un commit de documentation ; le lien vers le code passe par `stories`.
