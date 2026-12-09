# Estimation — <Titre réel de la story>

> **But** : chiffrer en heures le temps « tout compris » de la story.
> **Story** : `forge/story/NNN-x-slug/`
> **Amont** : `<pitch.md | plan.md>` — fiabilité <fonctionnelle | affinée>

## Synthèse

- **Somme des phases** — sans IA : <X> h · avec IA : <Xia> h
- **Marge** : <faible +10 % | moyenne +20 % | élevée +35 %> — <raison en une phrase>
- **Total à retenir** — sans IA : **<Y> h** · avec IA : **<Yia> h** <!-- ou fourchette <bas>–<haut> h si élevée -->
- **Écart** : <Y − Yia> h

## Décomposition par phase

<!-- Seulement les phases du track (method.md §1). Chaque ligne a son signal. -->

| Phase | Sans IA | Avec IA | État | Signal |
|---|:-:|:-:|---|---|
| Cadrage fonctionnel | <h> | <h> | <déjà fait / reste> | <ex. pitch écrit, 2 h d'ajustements restants> |
| Conception technique | <h> | <h> | <déjà fait / reste> | <ex. plan détaillé, 8 fichiers identifiés> |
| Implémentation | <h> | <h> | reste | <ex. 6 fichiers dont 1 migration avec reprise de données> |
| Tests | <h> | <h> | reste | <ex. r : caractérisation de 3 chemins avant modification> |
| Review et corrections | <h> | <h> | reste | <ex. zone sensible, une passe et ses reprises> |
| Documentation de clôture | <h> | <h> | reste | <ex. sync, pas de doc utilisateur> |
| Release et déploiement | 0,5 | 0,5 | reste | forfait fixe |
| **Somme** | **<X> h** | **<Xia> h** | | |

## Signaux de complexité relevés

<!-- Ce qui a nourri les chiffres, du plus lourd au plus léger, avec sa source (pitch, plan, code). -->

- <ex. reprise des commandes existantes dans la migration : poste à part entière>

## Marge d'incertitude

- **Niveau** : <faible | moyenne | élevée> (+<n> %)
- **Sources** : <ex. pas encore de plan ; question ouverte sur la règle de remise ; API externe mal connue>

## Hypothèses et exclusions

- **Hypothèses** : <ex. accès de production en place ; pas de reprise historique au-delà de la migration prévue>
- **Exclusions** : <ex. formation, support après livraison, évolutions hors du pitch>

## À reconfirmer

<!-- Estimation sur pitch seul : « relancer /forge:estimate après le plan ». Sinon : Aucun. -->

## Calibration

<!-- Ajoutée quand la story est livrée (SKILL, « Story livrée ») ; d'ici là : Aucun. -->
