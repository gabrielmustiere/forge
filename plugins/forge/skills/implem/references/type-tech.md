# Implem t — évolution technique

**Baseline**, avant la première modification :

- Si l'étape 1 du plan instrumente, fais-la d'abord.
- Remesure chaque métrique de `## Métriques (baseline → cible)` sur HEAD, avec la méthode du
  plan : un plan écrit avant une autre story se périme. Consigne la valeur dans la colonne
  Baseline avec le hash court de HEAD.
- Métrique illisible (outil absent, environnement non représentatif) : arrête-toi et propose
  d'instrumenter, de changer de cible ou de changer d'environnement de mesure.

**Drapeau**, seulement si `## Retour arrière` en nomme un : le nouveau chemin passe derrière,
désactivé par défaut. Avant de l'activer, vérifie OFF (comportement d'avant), ON (nouveau chemin),
puis OFF (retour sans résidu). Sans drapeau nommé, n'en ajoute pas.

**Mesure** : remesure quand une étape fait bouger une métrique, et à la fin. Cible ratée, ou
régression d'une autre métrique : arrête-toi avec les chiffres (baseline, mesurée, cible) ; le
plan est sans doute à revoir avec `/forge:plan`.

**Observation et retrait du drapeau** : seulement si le plan les prévoit.

**Bilan** : une table Métrique / Baseline / Cible / Mesurée. Ce qui ne se vérifie qu'en
environnement réel (bascule, certificat, service tiers) se signale comme restant à faire.
