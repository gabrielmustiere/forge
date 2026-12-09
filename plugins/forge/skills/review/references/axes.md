# Axes de review

## 1. Conformité à l'intention

- Tous types : un fichier du diff hors du Périmètre, ou un sujet du Hors scope entré dans le
  diff ; une étape de l'Ordre d'exécution non faite ; un critère de sortie que ni le diff ni les
  tests ne prouvent. Écart non déclaré dans `## Écarts d'implémentation` → `[PLAN]`.
- Feature : chaque règle numérotée et chaque critère d'acceptation du pitch est-il tenu, y compris
  sur les chemins secondaires (création et édition, liste et détail, clavier et souris, rôle le
  moins privilégié) ? Une règle tenue sans test qui la vérifie → `[TEST]`.
- Refacto : un item du Comportement externe à préserver a bougé (signature publique, réponse,
  effet de bord) → bloquant. La caractérisation existe-t-elle, et a-t-elle été vue verte sur
  l'ancien code (sortie citée dans le plan ou la conversation) ? Sinon → bloquant.
- Tech : chaque métrique a-t-elle une valeur mesurée après le diff, avec sa méthode, et la cible
  est-elle atteinte ? Le Retour arrière prévu est-il réellement possible ?

## 2. Checklist de correction

- Sécurité : accès non vérifié (route, voter, donnée d'une autre organisation ou d'un autre
  client) ; état partagé entre requêtes (service à état sans réinitialisation en mode worker) ;
  injection ; sortie non échappée, fichiers servis compris (SVG, HTML téléversé) ; redirection
  vers une cible fournie par l'utilisateur (`//hôte`, `/\hôte`) ; CSRF ; secret commité.
- Robustesse : erreur avalée ; garde-fou qui laisse passer quand sa vérification échoue ; une
  écriture secondaire qui fait échouer l'opération principale ; double soumission et
  concurrence ; valeur vide ou forgée qui finit en erreur 500.
- Migrations : générées, réversibles ou irréversibilité dite ; colonne obligatoire sur table non
  vide ; perte de données ; données existantes à reprendre.
- Performance : requêtes en boucle (N+1), liste non paginée sur une collection qui grandit.
- Tests : les règles et les cas limites sont couverts ; un test vérifie vraiment ce qu'il nomme ;
  un test existant cassé ou modifié pour passer → bloquant.
- Reste : code de débogage laissé, libellé en dur dans un projet traduit, commentaire rendu faux
  par le diff.
