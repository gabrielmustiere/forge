# Sylius — pièges spécifiques

À lire quand `composer.json` contient `sylius/sylius`. Seulement ce qu'un développeur Symfony
rate facilement sur Sylius.

- **Validation** : une contrainte custom sur une entité Sylius (ou qui en hérite) doit porter
  `groups: ['Default', 'sylius']`. Sans le groupe `sylius`, les formulaires Sylius ne l'évaluent
  jamais et les données invalides passent sans erreur.
- **Resource surchargée** : en plus de l'héritage de la classe Sylius, la déclarer dans
  `config/packages/_sylius.yaml` (`sylius_<bundle>.resources`), sinon admin, shop et API
  continuent d'utiliser la classe d'origine.
- **FormTypeExtension + Twig Hooks** : étendre un FormType ajoute le champ au modèle, mais son
  rendu passe par les hooks. Un hook manquant donne un 422 silencieux : le champ n'est pas
  affiché, donc pas envoyé, donc rejeté par la validation. Une extension de `ProductVariantType`
  se rend dans les hooks `product_variant.(create|update)` **et** `product.(create|update)` : le
  produit simple passe aussi par ce FormType.
- **Thèmes** : seul le shop a des thèmes, l'admin n'en a pas. Avant de modifier un template shop,
  chercher les overrides dans `themes/*/templates/bundles/Sylius*Bundle/` et les mettre à jour
  aussi, sinon le thème diverge sans bruit.
- **Multi-channel** : une donnée propre à un channel se filtre par channel dans ses repositories
  et ses grids admin ; les fixtures couvrent au moins deux channels, sinon une fuite entre
  channels reste invisible en développement.
- **Composants Twig** dans un sous-dossier : `<twig:Media:MonComposant />`, avec le préfixe de
  dossier, sinon le tag est rendu tel quel.
- **États** : ne jamais écrire un état directement (`setState`), passer par une transition de la
  state machine déclarée (Symfony Workflow sur Sylius 2, `winzou_state_machine` sur Sylius 1),
  sinon les callbacks ne s'exécutent pas.
- **Vendor** : aucune modification ; tout passe par les mécanismes d'extension (Resource,
  listener, decorator, hook, FormTypeExtension, callbacks).
