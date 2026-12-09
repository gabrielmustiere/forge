# Format de `forge/stack.md`

````markdown
# Exploitation et contraintes — <Nom du projet>

> Stack applicative : voir `composer.json`, `package.json`, `compose.yaml`. <!-- seulement les manifestes présents -->

## Hébergement

<Où tourne la production : VPS, PaaS, cloud ; reverse proxy, CDN> (`<fichier>` ou utilisateur). <!-- ou « Local uniquement (POC). » -->

## Environnements

| Environnement | Où | URL | Déploiement |
|---|---|---|---|
| dev | poste local | <https://projet.wip> | — |
| prod | <…> | <…> | <pipeline, commande ou à la main> |

## Secrets

<Où ils vivent (gestionnaire, `.env.local` du serveur, secrets de CI) et comment ils arrivent sur le serveur.>

## CI/CD

<Pipeline et ce qu'il fait (`<fichier>`), ou « Aucune, choix assumé : <raison>. »>

## Services externes

- <Rôle> : <service> (`<fichier>` ou utilisateur). <!-- mails, stockage, paiement, erreurs, API tierces ; ou « Aucun. » -->

## Contraintes

- <Version épinglée et pourquoi, exigence client, réglementation>. <!-- ou « Aucune connue. » -->

## Dette d'exploitation

- <Ce qui manque ou tient du bricolage, et son risque>. <!-- ou « Aucune connue. » -->
````

Chaque fait porte sa source : un fichier entre backticks, ou `(utilisateur)`. Sans source :
`_non renseigné_`. Pas de date ni de changelog : git les porte.
