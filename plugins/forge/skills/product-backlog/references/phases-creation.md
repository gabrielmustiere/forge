# Construire le backlog

Pour une création ou une refonte. Cinq étages, chacun s'appuie sur le précédent ; une incohérence
en aval renvoie à l'étage fautif.

## 1. Domaines

3 à 8 blocs métier, nommés en 1 à 3 mots qu'un membre de l'équipe comprend sans explication
(facturation : Comptes et rôles · Clients · Émission de factures · Suivi des paiements ·
Déclarations). Un domaine regroupe des capacités liées par un même objet, acteur ou processus, et
peut évoluer à part. Tout besoin de la vision tombe dans un domaine.

## 2. Capacités

3 à 10 par domaine, au format `<acteur> peut <verbe> <objet métier> (pour <bénéfice>)`, numérotées
`C<domaine>.<n>`.

- Oui : « Un commercial peut importer des clients depuis un CSV », « Le système peut relancer une
  facture impayée à J+15 ».
- Non : « Gestion des utilisateurs » (pas de verbe), « Module CRM avancé » (technique et flou),
  « Permettre la collaboration » (verbe vide, pas d'objet).

Une capacité dit quoi ; la feature dira comment c'est exposé (écran, email, tâche planifiée), et
plusieurs features peuvent livrer une capacité. Contrôle la granularité (ni « gérer les
commandes », ni « cliquer sur supprimer »), l'acteur explicite et les doublons d'un domaine à
l'autre.

## 3. Parcours

3 à 7 parcours de bout en bout : acteur (un utilisateur de « L'audience » de la vision), déclencheur, étapes en
capacités (`C1.1 → C2.3`), état final, fréquence. Ils servent à prioriser : un parcours central et
fréquent met ses capacités au MVP.

## 4. Règles transverses

Seulement celles qui valent pour plusieurs capacités : permissions et rôles, workflows et états,
contraintes de gestion, exigences réglementaires, conventions (devises, fuseaux, langues). Une
règle propre à une seule capacité attend le pitch de sa feature.

## 5. Backlog

Une ligne par feature candidate : un slug kebab-case court, un pitch « Permettre à <acteur> de
<action> pour <bénéfice> », les capacités couvertes, les dépendances, un horizon (MVP au lancement,
V2 juste après, V3 plus tard, alignés sur les horizons de la vision). Le pitch de la story pourra
affiner son propre slug : sa ligne `Backlog` garde celui du backlog.

- Chaque capacité MVP est servie par au moins une ligne MVP.
- Un parcours principal dont des étapes manquent au MVP est marqué partiel.
- Un MVP qui porte plus de la moitié des lignes se réduit : reporte le non-essentiel.
- Une ligne sans capacité est hors périmètre, ou il manque une capacité : reviens à l'étage 2.
- Sur un projet déjà en route, rattache les stories livrées à leurs lignes (`SKILL.md`, « Avancement ») :
  ces lignes naissent cochées.
