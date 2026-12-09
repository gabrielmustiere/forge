# Standard de la documentation fonctionnelle — version 1

Le contrat du dossier `documentation/` d'un projet forge, entre trois parties qui ne se
connaissent pas : le producteur (`/forge:user-doc`, qui écrit les pages), le projet (ses thèmes,
profils, gabarits et captures, décrits dans `documentation/_conventions.md`) et les outils de
lecture et de relecture, quelle que soit leur techno, qui lisent du Markdown et du YAML sans
exécuter de code. Ce fichier en est la partie rédacteur ; la partie relecture (versions publiées,
blocs et empreintes, trace de relecture) est dans `documentation-standard-relecture.md`. Les deux
forment la version 1.

## Principes

1. **Frontmatter au maximum.** Tout ce qui concerne une page est dans son en-tête ; un fichier à
   part n'existe que pour ce qui n'y tient pas (la trace de relecture par bloc).
2. **Ne stocker que ce qui est rédigé.** Navigation, sommaires, listes par profil, état de la
   documentation et historique se déduisent (git donne l'historique) : ils ne s'écrivent pas.
3. **Aucun code à exécuter.** Ordre, hiérarchie et paramètres se lisent dans des fichiers de
   données, jamais dans du JavaScript ou une configuration d'outil.
4. **Rien de propre à un outil** : ni `sidebars.js`, ni `mkdocs.yml`, ni champ de générateur de
   site. Un outil traduit le standard dans son format au moment de publier.
5. **Git est la source de vérité.** L'état d'une page à un commit se lit dans son en-tête à ce
   commit, sans calcul ; toute la documentation, versions publiées et images comprises, se
   reconstruit depuis le seul dépôt.

## Arborescence

```
documentation/
├── index.md                     ← racine : accueil + paramètres du projet
├── _conventions.md              ← règles propres au projet (non publié)
├── _relecture/                  ← traces de relecture, une par page relue (non publié)
│   └── equipe/inscrire-une-personne.yml
└── equipe/                      ← un dossier = un niveau de hiérarchie
    ├── index.md                 ← présente le dossier (type: sommaire)
    ├── img/                     ← images des pages de ce dossier et de ses sous-dossiers
    └── personnes-et-acces/
        ├── index.md
        └── inscrire-une-personne.md
```

- Une page est un fichier `.md` ; son identifiant est son chemin sans `documentation/` ni `.md`
  (`equipe/personnes-et-acces/inscrire-une-personne`).
- Un dossier est un niveau de hiérarchie et a toujours un `index.md` qui le présente.
- L'organisation (thème, module, parcours) est un choix du projet ; le standard fixe seulement le
  mécanisme : des dossiers et un ordre.
- Noms de fichiers et de dossiers en kebab-case, sans accents.
- Un fichier ou dossier dont le nom commence par `_` n'est jamais publié, à tout niveau.
- Les images vont dans un `img/`, celui du dossier de la page ou d'un parent, référencées en
  relatif (`![…](../img/nom.png)`), versionnées dans git (ni LFS ni URL externe), dans le même
  commit que la page qui les utilise.

## Frontmatter d'une page

```yaml
---
title: Inscrire une personne
description: Créer le compte d'un nouvel arrivant et lui donner son rôle.
type: guide
public: [direction]
ordre: 20
statut: a-relire
titre_court: Inscrire
avant_de_lire: [equipe/personnes-et-acces/roles-et-positions]
et_ensuite: equipe/profils/index
features: [inscription-personnes]
stories: [012-f-inscription]
cases: [C01, C02, C05]
---
```

| Champ | Obligatoire | Règle |
|---|---|---|
| `title` | oui | Le titre. Le `# H1` du corps, s'il existe, est identique. |
| `description` | oui | Une phrase, pour les sommaires, le « Et ensuite ? » et les moteurs de recherche. |
| `type` | oui | `tutoriel` (apprendre en faisant, parcours complet), `guide` (atteindre un objectif précis, par étapes), `reference` (décrire un écran ou une notion de façon exhaustive), `explication` (faire comprendre le pourquoi), `sommaire` (présenter un dossier ou la documentation). |
| `public` | oui | Profils visés, pris dans `profils` de la racine. Une page pour tous liste tous les profils de base. |
| `ordre` | oui, sauf la racine | Entier croissant. Page : sa place dans son dossier. `index.md` : la place du dossier parmi les pages et dossiers de son parent (dans son propre dossier, l'`index.md` vient toujours en premier). Laisser des trous (10, 20, 30). |
| `statut` | oui | `brouillon`, `a-relire`, `a-reprendre` ou `validee`. |
| `titre_court` | non | Libellé de menu quand `title` est trop long. |
| `avant_de_lire` | non | Identifiants de pages à lire d'abord. |
| `et_ensuite` | non | Identifiant de page qui remplace la page suivante calculée. |
| `features`, `stories`, `cases` | non | Traçabilité vers le pipeline forge, écrite par `/forge:user-doc`. Une page écrite hors d'une story ne les a pas. |
| `validee_par`, `validee_le` | si `validee` | Écrits avec `statut: validee` par qui valide (outil, commande du projet, personne) : son nom, la date `AAAA-MM-JJ`. Retirés quand la page quitte `validee`. |

Les listes (`public`, `avant_de_lire`, `features`, `stories`, `cases`) s'écrivent sur une ligne,
en `[a, b]` : une recherche ligne à ligne (`^stories:.*042-f-`) suffit à retrouver les pages.

Champs interdits : tout champ de générateur de site (`sidebar_label`, `sidebar_position`,
`pagination_prev`, `slug`…), tout historique (`created`, `updated`, `history`) et tout numéro de
version, que git donne. Le champ `empreinte`, retiré du standard, n'a plus de sens : un outil
l'ignore.

## Frontmatter de la racine

`documentation/index.md` est un `sommaire` dont l'en-tête porte en plus les paramètres du projet :

```yaml
---
title: CrewDesk, la documentation
description: À quoi sert CrewDesk, comment la documentation est organisée et par où commencer.
type: sommaire
public: [direction, lead, prod]
statut: a-relire
standard: 1
projet: CrewDesk
profils:
  direction: { libelle: Direction, description: "administre l'équipe, pilote et arbitre" }
  lead: { libelle: Lead, description: "anime une équipe et tient ses lots" }
  prod: { libelle: Prod, description: "réalise le travail et déclare son temps" }
  responsable: { libelle: Responsable de lot, description: "tient les chiffres d'un lot", position: true }
---
```

- `standard` : la version suivie (`1`) ; c'est le marqueur qui fait reconnaître la documentation.
- `projet` : le nom du produit, tel que le lecteur le connaît.
- `profils` : identifiant kebab-case → `libelle`, `description`, et `position: true` pour un profil
  qui s'ajoute à un autre (un responsable de lot est aussi lead ou prod). Les profils sans
  `position` sont les profils de base. Sans distinction de lecteurs : `tous: { libelle: Tous }`.

## Statuts

| Statut | Écrit par | Sens |
|---|---|---|
| `brouillon` | le producteur | En cours d'écriture, pas proposé à la relecture. |
| `a-relire` | le producteur | Attend sa relecture : page nouvelle, page reprise, page validée que l'on modifie. |
| `a-reprendre` | la relecture | Relue, avec des demandes de réécriture à traiter par le producteur. |
| `validee` | la validation | Validée, avec `validee_par` et `validee_le`. |

Le statut écrit fait foi : une page est validée à un commit si son en-tête y porte
`statut: validee`, quel que soit le circuit qui l'a écrit. Aucun outil ne calcule un autre état.
Une page validée que l'on modifie repasse à `a-relire` et perd ses champs de validation ; sa
dernière version validée reste en ligne jusqu'à la validation suivante (partie relecture,
§Versions publiées). Le producteur n'écrit jamais `validee`.

## Navigation calculée

Aucune navigation n'est écrite dans les pages. L'outil de lecture la calcule à partir des
dossiers, de `ordre` et du frontmatter : le fil d'Ariane (les `index.md` parents), la page
précédente et la suivante (parcours en profondeur, `index.md` d'abord puis les pages par `ordre` ;
`et_ensuite` remplace la suivante), le sommaire d'un dossier (pages et sous-dossiers avec leur
`description`), les pages par profil (`public`, dans l'ordre de lecture), l'état de la
documentation (pages par statut) et les versions publiées d'une page. Un `index.md` de dossier
contient donc un texte de présentation, pas la liste de ses pages.

## Captures

- Une capture se régénère, elle ne se retouche pas : il existe toujours un moyen reproductible de
  la refaire, et c'est lui qu'on modifie.
- Ce moyen est déclaré par le projet dans `_conventions.md` (specs Playwright, script…) ; à
  défaut, c'est le manifeste `img/captures.yml` de `/forge:user-doc`, à côté des images.
- Une image reprise garde son nom : le diff GitHub montre l'avant et l'après, et chaque version
  publiée lit l'image de son propre commit. Elle part dans le même commit que sa page.
- Le texte alternatif décrit ce que montre l'image, pour qui ne la voit pas.

## Ce qui appartient au projet

`documentation/_conventions.md` décrit, pour les rédacteurs et `/forge:user-doc` : l'organisation
en dossiers et où ranger une nouvelle page ; les gabarits propres au projet quand ils précisent
ceux du skill ; le vocabulaire imposé (renvoi au glossaire, mots interdits) ; le moyen de produire
les captures et ses règles (taille, cadrage, données) ; la commande de validation de secours, s'il
y en a une. Il ne redit pas le standard, il y renvoie.

## Détecter le standard

| Ce qu'on trouve | Conclusion |
|---|---|
| `documentation/index.md` avec `standard:` dans son en-tête | Documentation au standard, dans cette version. |
| `documentation/README.md` qui commence par `<!-- forge:user-doc -->` | Ancien format de `/forge:user-doc` (dossiers par type) : à migrer avant d'écrire. |
| `documentation/` sans l'un ni l'autre | Documentation tierce : ne pas la restructurer sans accord. |
| Pas de `documentation/` | Rien à migrer : la première passe crée la racine. |
