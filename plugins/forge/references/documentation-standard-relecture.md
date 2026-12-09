# Standard de la documentation fonctionnelle — version 1, partie relecture

La suite de `documentation-standard.md` : ce que lisent et écrivent les outils de relecture et de
publication. Le producteur n'en a besoin que pour reprendre des pages annotées
(`/forge:user-doc --reprendre`).

## Versions publiées

Une version publiée d'une page est un commit où la page est `validee` et dont le texte lu diffère
de celui de la version publiée précédente. Le texte lu est le corps de la page, sans en-tête ni
commentaires HTML, espaces consécutifs réduits à un seul, espaces de début et de fin retirés.

- Les commits où la page n'est pas `validee` (`brouillon`, `a-relire`, `a-reprendre`, allers-retours
  de relecture) ne sont pas des versions.
- Un changement d'en-tête seul (statut, profils, ordre) ne crée pas de version.
- Les versions se numérotent dans l'ordre de git, de V1 à Vn, et suivent la page à travers ses
  renommages (`git log --follow`).
- La version en ligne est la dernière, Vn. Une page qui n'est plus `validee` au commit publié
  reste lisible dans sa dernière version publiée. Une page jamais validée n'est pas publiée.
- Chaque version se lit avec les images de son propre commit.

Un outil de lecture régénère ainsi toute la documentation, versions comprises, à partir du seul
dépôt : rien de ce qu'il publie n'existe ailleurs que dans git.

## Blocs et empreintes

Un bloc est un nœud de premier niveau du corps Markdown : un titre, un paragraphe, une liste, un
tableau, une image (avec sa légende), un encadré `:::`, un bloc de code ou un schéma. C'est l'unité
de la relecture. Le `title` et la `description` de l'en-tête sont aussi des blocs, puisque le
lecteur les voit.

L'empreinte d'un bloc est un condensat SHA-256, tronqué à 12 caractères hexadécimaux, de son texte
normalisé : espaces consécutifs réduits à un seul, espaces de début et de fin retirés. Deux blocs
au texte identique ont la même empreinte : c'est ce qui permet de reconnaître un bloc inchangé
quand la page bouge autour de lui.

```bash
printf '%s' '<texte normalisé du bloc>' | shasum -a 256 | cut -c1-12
```

Les empreintes ne servent qu'à la relecture. Une page n'a pas d'empreinte : ce qui a changé depuis
sa validation se lit dans git.

## Trace de relecture

Une relecture laisse une trace par page : `documentation/_relecture/<identifiant de la page>.yml`.
Elle est écrite par l'outil de relecture (dans la PR qui porte la relecture), et mise à jour par
le producteur seulement pour noter qu'une demande de réécriture est traitée.

```yaml
page: equipe/personnes-et-acces/inscrire-une-personne
relue_par: "Thomas Cerqueus"
relue_le: 2026-11-20
blocs:
  - empreinte: 3f9a1c2b7d40
    decision: validee
  - empreinte: 77be02aa91c3
    decision: modifiee
  - empreinte: c41d8e0f12ab
    decision: refusee
    motif: "Doublon de la page Rôles et positions"
  - empreinte: 0a52f7e3c9d1
    decision: annotee
    annotation: "Le bouton s'appelle « Archiver », pas « Supprimer »."
    reprise: a-faire
```

| Champ | Règle |
|---|---|
| `page` | L'identifiant de la page. |
| `relue_par`, `relue_le` | Le relecteur et la date de la relecture. |
| `blocs[].empreinte` | L'empreinte du bloc après la relecture (pour `modifiee`, celle du nouveau texte ; pour `refusee`, celle du bloc retiré). |
| `blocs[].decision` | `validee`, `modifiee` (le nouveau texte est dans la page), `refusee` (le bloc est retiré de la page), `annotee` (demande de réécriture, le bloc est inchangé). |
| `blocs[].motif` | Facultatif, pour un refus. |
| `blocs[].annotation` | Obligatoire pour `annotee` : ce que le relecteur demande. |
| `blocs[].reprise` | Pour `annotee` : `a-faire`, puis `faite` quand le producteur a réécrit le bloc. |

Une nouvelle relecture remplace la trace : la précédente reste dans l'historique git. Une page dont
la trace contient une `reprise: a-faire` est `a-reprendre`.

Relecture suivante : un bloc dont l'empreinte figure dans la trace avec `validee` ou `modifiee` est
présenté comme déjà validé. Seuls les blocs nouveaux ou changés attendent une décision.
