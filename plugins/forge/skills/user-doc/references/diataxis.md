# Diataxis appliqué aux cas forge

Les quatre types sont ceux du standard (`tutoriel`, `guide`, `reference`, `explication`). Ce qui
suit est propre à forge : où va chaque cas de la matrice, et le test de chaque type en contrôle
qualité.

| Le cas répond à… | Il va dans… |
|---|---|
| « que se passe-t-il exactement si… ? » (tous les cas, sans exception) | la référence, table « Cas et comportements » |
| « comment j'atteins tel résultat ? » (parcours nominaux, variantes, récupération d'une erreur) | un guide |
| « pourquoi ça se comporte ainsi ? » (règle contre-intuitive, limite assumée, hors périmètre) | une explication |
| le premier parcours complet, pour quelqu'un qui découvre | le tutoriel |

Un même cas peut figurer dans plusieurs pages sous des formes différentes : une ligne de la table
en référence, une étape de récupération dans un guide.

- **Référence** : la seule page exhaustive par construction ; les autres y renvoient. Sa structure
  suit l'interface et reste identique d'une feature à l'autre.
- **Guide** : le titre énonce l'objectif de l'utilisateur (« Corriger un import rejeté »), jamais
  le nom de l'outil (« Import CSV »). Les échecs probables vont en fin de page, chacun relié à sa
  ligne de référence.
- **Explication** : en registre fonctionnel, sur des règles métier et des arbitrages produit.
  Une décision d'architecture va dans un ADR, pas dans la documentation utilisateur.
- **Tutoriel** : la page la plus chère à maintenir (chaque étape dépend de la précédente), donc
  produite seulement quand elle a un lecteur.
- Une capture montre un seul cas ; un message se recopie, il ne se paraphrase pas.
- Une feature minuscule peut tenir en un guide et une référence courte : deux pages justes valent
  mieux que quatre pages creuses.

## Contrôle par type

| Type | Test |
|---|---|
| Tutoriel | La destination est annoncée dans la première phrase. Chaque étape a un résultat visible. Aucune option, aucun paramètre listé. |
| Guide | Le titre énonce un objectif. Les prérequis sont listés. Les étapes sont ordonnées. Aucune table exhaustive, aucun pourquoi développé. |
| Référence | Aucune instruction ni aucun argument. La table « Cas et comportements » contient tous les cas non exclus. Les messages sont cités mot pour mot. |
| Explication | « À propos de <titre> » se lit naturellement. Aucune étape numérotée. Registre fonctionnel. |
