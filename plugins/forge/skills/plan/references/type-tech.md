# Type t — évolution technique

Infra, outillage, dépendance, base, déploiement, sécurité ou perf, sans fonctionnalité nouvelle.
Une règle métier qui change en fait une feature ; une restructuration du code passe d'abord par
un refacto.

**Entrée** : le problème et pourquoi maintenant (incident, échéance, CVE, story suivante
bloquée).

**Explorer** : comment on mesure aujourd'hui ; les briques déjà présentes (l'existant avant une
nouvelle dépendance) ; les clients du code touché ; les prérequis d'infra (DNS, certificats,
secrets, CI).

**Graine de l'arbre** : métrique, baseline et méthode → brique → point d'ancrage et impact sur
les clients → retour arrière → ordre (instrumenter d'abord, une bascule par environnement) → ce
qui ne se teste qu'en environnement réel.

**Métrique** : un plan `t` a toujours sa `## Métriques (baseline → cible)`, avec une cible
chiffrée ou un critère binaire vérifiable (`grep` → 0 occurrence, `curl` → 200). La baseline se
mesure sur le code actuel et se cite avec le hash du commit ; `implem` la remesure sur HEAD. Si on
ne sait pas mesurer, on instrumente d'abord : l'étape 1 de l'Ordre d'exécution pose la mesure, et
rien d'autre ne bouge avant une valeur de référence.

**Une cible n'est pas un test** : `## Stratégie de test` reste due. Ce qui ne se vérifie qu'en
environnement réel (bascule, certificat, service tiers) va dans le « Hors scope tests » et devient
une étape de bascule.

**Retour arrière** : un kill switch (variable d'environnement, drapeau) seulement si un chemin
critique de production change de comportement. On le décrit alors : son nom, son état par défaut,
la vérification OFF/ON/OFF, et l'observation ou le retrait du drapeau s'ils sont prévus. Sinon,
la seule ligne « `git revert` + redéploiement ».

**Une branche s'arrête** à la cible chiffrée ou binaire et au mécanisme de retour.

**Sections propres** : `## Motivation` (avec la ligne **Pourquoi maintenant**),
`## Métriques (baseline → cible)`, `## Retour arrière`. Une nouvelle dépendance se nomme dans
`## Approche retenue` : c'est une information pour la review.

**ADR** : un composant retenu, une stratégie de repli.
