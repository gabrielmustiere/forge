---
name: feature-pitch
description: Cadre une feature avant développement — règles métier, critères d'acceptation, hors scope — alignée sur la vision et le backlog ; mode découverte si l'idée est encore floue. Écrit forge/story/NNN-f-slug/pitch.md.
user_invocable: true
disable-model-invocation: true
argument-hint: "[idée, même vague, ou slug d'une ligne du backlog]"
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash(ls:*)
  - Bash(mkdir:*)
---

# /forge:feature-pitch — Cadrer une feature

Le pitch dit quoi livrer et pourquoi. C'est le document durable de la story : le plan, la review,
`sync` et `estimate` le lisent, et ses règles restent la référence métier après livraison. Il
s'écrit dans le registre fonctionnel (`${CLAUDE_SKILL_DIR}/../../references/document-format.md`
§3) : ce que la reconnaissance du code apprend se traduit en capacité, et une piste technique
part en `## Questions ouvertes`, marquée `(plan)`.

## 1. Contexte

- Si `forge/` n'existe pas mais `docs/story/` oui, le projet est sous l'ancienne convention :
  arrête-toi et propose `/forge:migrate-forge`.
- `forge/vision.md`, s'il existe : le problème, l'audience, les principes et les anti-objectifs.
  Une feature qui contredit un anti-objectif ou un principe se signale tout de suite : si c'est un
  pivot assumé, il passe d'abord par `/forge:vision`.
- `forge/product-backlog.md`, s'il existe (tu n'y écris rien) :
  - retrouve la ligne de la feature, par slug ou par sujet, et retiens son slug tel qu'écrit ; son
    pitch et ses dépendances amorcent le cadrage. Une feature absente du backlog se signale :
    backlog incomplet (`/forge:product-backlog`) ou feature hors périmètre ;
  - « cadrons la prochaine » : propose les premières lignes MVP non cochées qui n'ont pas encore
    de dossier dans `forge/story/`, et demande laquelle ;
  - une dépendance non livrée (ligne non cochée) se signale avant d'aller plus loin.

## 2. Cadrable ou flou ?

L'idée est cadrable quand on voit ce qui change pour l'utilisateur et qu'on peut imaginer un écran
ou un parcours, même grossier. Alors, passe au cadrage (§4).

Sinon (« améliorer les commandes », « il manque un truc côté relances »), ne refuse pas : passe en
mode découverte (§3). Une idée claire mais trop large (« refondre tout X ») se découpe : propose
2 à 4 stories et cadre la première.

## 3. Mode découverte

L'utilisateur sait ce qui le gêne, pas comment le formuler : le flou est la matière de départ.

- Pas de jargon dans tes questions : ni « périmètre », ni « parcours », ni « critère
  d'acceptation », ni « MVP ». Deux ou trois questions par tour, ouvertes, en texte libre plutôt
  qu'en formulaire.
- Reconnaissance ciblée : avec les mots du besoin, cherche ce que le produit fait déjà autour, et
  traduis chaque trouvaille en capacité (« `class Cart` et `CheckoutController` » → « le client
  remplit déjà un panier et passe commande »). Elle nourrit tes questions : « le produit fait déjà
  X ; c'est de ça que tu parles ? ».
- Les techniques :
  - un exemple récent et concret : « raconte-moi la dernière fois que c'est arrivé » ; si
    l'utilisateur généralise, ramène-le au cas précis ;
  - pourquoi : creuse d'un cran à chaque cause, et arrête-toi à une motivation stable (« pour ne
    pas perdre la vente ») ;
  - la conséquence : « et si on ne fait rien ? » ; une réponse tiède signale un besoin mineur, et
    tu le dis ;
  - la baguette magique : « demain c'est réglé : qu'est-ce que tu ne fais plus ? » ; si la réponse
    est une solution (« un bouton qui… »), redescends au besoin (« ce bouton te permettrait de
    quoi ? ») ;
  - contraste et bords : « ça inclut aussi Y, ou seulement X ? » ; les « ça, c'est autre chose »
    font le hors scope ;
  - qui souffre du problème, qui profite de la solution : ce ne sont pas toujours les mêmes ;
  - la reformulation-miroir après chaque réponse importante : « donc si je comprends bien, … c'est
    ça ? » ; l'utilisateur corrige une reformulation plus vite qu'il n'en produit une ;
  - aucune question qui induit la réponse (« tu ne voudrais pas plutôt un tableau de bord ? »).
- Dès que tu peux énoncer le besoin en une phrase (qui, déclencheur, résultat attendu) et que
  l'utilisateur acquiesce, dis-le clairement et enchaîne sur le cadrage : ce qu'il a déjà dit
  devient des hypothèses, pas des questions à reposer. S'il demande de conclure, conclus.

## 4. Cadrage

Méthode : `${CLAUDE_SKILL_DIR}/../../references/grilling.md`. Lis d'abord, présente tes
hypothèses avec leur source, puis 3 ou 4 vraies questions, chacune avec sa recommandation.

La graine de l'arbre (où chercher, pas un questionnaire) :

- pourquoi : le problème, et ce qui se passe si on ne fait rien ;
- qui : quels rôles, avec quels droits ;
- périmètre et priorité : l'indispensable au lancement, et ce qui peut attendre ;
- cas limites : donnée manquante, droits insuffisants, double soumission, état incohérent ;
- existant à étendre : ce que le produit ou ses dépendances font déjà (le code, `documentation/`
  s'il existe) ; une extension vaut mieux qu'une réinvention ;
- impacts transverses réels, à passer en revue : droits d'accès, cloisonnement des données
  (organisation, client, canal de vente), traduction, emails et notifications, exposition à des
  tiers, données existantes à reprendre, apparence selon le thème ou la marque, comportement par
  défaut. Seuls ceux qui s'appliquent entrent dans le document.

Un énoncé du type « en tant qu'admin, je veux gérer X » ne se cadre pas tel quel : fais dire
quoi précisément et pourquoi, ou découpe.

Dans le document, chaque règle métier est numérotée et vérifiable, et chaque critère
d'acceptation est observable par un utilisateur, formulé pour durer : `sync` le coche en place.

## 5. Écrire

- Dossier : `forge/story/NNN-f-<slug>/`, alloué selon `document-format.md` §1 (compteur global,
  collision de slug → demande).
- Gabarit : `${CLAUDE_SKILL_DIR}/references/template.md`. Les titres de section s'écrivent au
  caractère près : `plan`, `review`, `sync` et `estimate` les cherchent par leur nom.
- H1 : le titre seul, qui dit ce que la story change.
- `> **Backlog** :` seulement si la ligne a été retrouvée au §1 ; sinon, pas de ligne. Jamais
  devinée : une valeur fausse coche la mauvaise ligne à la livraison.
- Annonce en quelques lignes ce que tu écris (les décisions, les branches qui restent ouvertes),
  puis écris sans attendre de « go » : l'utilisateur corrige ensuite dans le fichier.

## 6. Clôture

> Pitch écrit : `forge/story/NNN-f-slug/pitch.md`
>
> **Suite** — `/forge:plan NNN-f-slug` : concevoir la solution technique de ce pitch.
> Selon le cas — `/forge:implem NNN-f-slug` si la story est petite (une règle, quelques centaines
> de lignes) ; `/forge:estimate NNN-f-slug` si un chiffrage doit précéder l'engagement.

Le slug réel de la story, jamais le gabarit.
