# Proposer un ADR

Plusieurs skills peuvent, en clôture, proposer de graver une décision avec `/forge:adr`. Ils
proposent, ils n'écrivent pas.

## Le test

Une décision mérite un ADR si elle coche au moins 3 de ces 4 critères :

1. **Structurante** : elle engage plus que le fichier courant (contrat d'interface, dépendance,
   modèle de données, frontière de module, protocole).
2. **Coûteuse à inverser** : revenir en arrière demande une migration, une reprise de données ou
   une casse d'API, pas un `git revert`.
3. **Alternative sérieuse écartée**, pour une raison qui ne se déduit pas du code.
4. **Question du futur lecteur** : dans six mois, le code seul ne dira pas « pourquoi comme ça ».

En dessous, rien. Échouent typiquement : un nommage, un helper du framework, ce que la convention
du projet imposait, un correctif de bug. Une décision produit (audience, priorité, périmètre)
relève de `vision` ou `product-backlog`, pas d'un ADR.

## La proposition

- Une seule par passe : la plus structurante.
- En toute fin de clôture, juste avant la ligne Suite. Jamais de question, jamais d'attente.
- Regarde d'abord `forge/adr/` : une décision déjà couverte ne se repropose pas. Une décision qui
  en contredit un existant se signale comme remplacement.
- Silence par défaut : la plupart des passes n'ont rien à proposer.

> 💡 Décision candidate à un ADR : **stocker les sessions en Redis plutôt qu'en base** —
> alternative sérieuse écartée et retour arrière coûteux. `/forge:adr 014-t-sessions-redis`

> ⚠️ Cette décision contredit `forge/adr/0004-sessions-en-base.md` : un ADR qui le remplace serait
> plus juste. `/forge:adr 014-t-sessions-redis`
