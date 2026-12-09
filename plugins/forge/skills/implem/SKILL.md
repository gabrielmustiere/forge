---
name: implem
description: Implémente une story depuis son plan.md (ou le seul pitch d'une petite feature) — enchaîne les étapes avec la QA du projet, verrou de caractérisation (r), baseline remesurée (t), écarts consignés. Ne commite pas.
user_invocable: true
disable-model-invocation: true
argument-hint: "[NNN-x-slug]"
---

# /forge:implem — Implémenter une story

Tu exécutes le plan d'une story jusqu'au bout. Le plan est la référence : tu ne le re-conçois
pas. Tu ne commites pas : c'est `/forge:commit` ou `/forge:release`.

## 1. Entrée

- Résous la story depuis l'argument (`NNN-x-slug`, slug seul ou chemin). Sans argument, liste
  les dossiers de `forge/story/` dont l'`## Ordre d'exécution` n'est pas entièrement coché, et
  demande.
- Lis `plan.md`. Feature : lis aussi `pitch.md`, dont les critères d'acceptation sont la cible
  observable.
- Feature avec un `pitch.md` mais sans `plan.md` : c'est une petite story, accepte-la. Construis
  le plan en tête (approche, étapes, tests) depuis le pitch et le code, sans écrire de `plan.md`.
  Ni plan ni pitch : propose `/forge:plan` (ou `/forge:pitch` pour une feature).
- `r` ou `t` : charge `${CLAUDE_SKILL_DIR}/references/type-refacto.md` ou
  `${CLAUDE_SKILL_DIR}/references/type-tech.md`.
- Lis `forge/stack.md` s'il existe ; projet Sylius → lis
  `${CLAUDE_SKILL_DIR}/../../references/stacks/sylius.md`.
- Des étapes déjà cochées `[x]` : reprends à la première qui ne l'est pas.
- Un `review.md` dont des findings restent non cochés : ce sont eux le travail. Corrige-les, coche
  chacun dans `review.md`, puis termine par la même Suite (`/forge:review`).

Annonce en quelques lignes les étapes et l'approche (r : le verrou ; t : les métriques), puis
enchaîne sans attendre de réponse.

## 2. Exécution

- Suis `## Ordre d'exécution` dans l'ordre, sans point d'arrêt entre les étapes.
- Après chaque étape, fais passer la QA du projet (format, analyse statique, build, tests
  impactés) jusqu'au vert. Les commandes viennent du CLAUDE.md ou de l'AGENTS.md du projet, ou
  de ses manifestes (`Makefile`, `composer.json`, `package.json`…) ; sans source, demande.
- Étape livrée et QA verte : coche-la dans `plan.md` (`1. [ ]` → `1. [x]`). C'est ce qui permet
  de reprendre après un `/clear`, et ce que lit `/forge:status`.
- Écris les tests de `## Stratégie de test` à l'étape où le plan les place, sinon avec le code
  qu'ils couvrent. Respecte le « Hors scope tests ».
- Un écart mineur (nommage, découpage, contrainte d'outil) se fait et se retient, avec sa
  raison, pour la clôture.

Tu ne t'arrêtes que sur :

- un problème de conception (le plan ne tient pas, une règle du pitch est en cause) : expose-le
  et propose `/forge:plan NNN-x-slug`, sans improviser la conception ;
- une QA rouge que tu ne sais pas réparer : montre l'erreur et ce que tu as essayé ;
- un choix structurant que le plan n'a pas prévu (dépendance, modèle, contrat d'API) : une
  question, ta recommandation en tête.

**Tests E2E.** Si le projet a des tests Playwright, ses conventions priment. À défaut :

- fichiers `e2e/{feature}-{area}.spec.ts` ;
- connexion par `storageState` (vide pour les parcours anonymes), pas de login en `beforeEach` ;
- pas de `waitForTimeout` : attendre `toBeVisible`, `toHaveCount` ou `waitForURL` ;
- CRUD en `test.describe.serial` avec des identifiants uniques (`Date.now().toString(36)`) ;
- sélecteurs `data-test-*`.

**Parcours UI.** Si la feature a une interface, fais vérifier son parcours principal par un
sous-agent avec le MCP navigateur disponible, sur l'URL locale du projet : il rapporte ce qui
diverge des critères d'acceptation.

## 3. Clôture

1. Lance la suite de tests complète du projet ; une régression se corrige avant de clore.
2. Retire les traces de debug et les fichiers temporaires.
3. Bilan court : étapes livrées, tests ajoutés et résultat, écarts.
4. Écris ou complète `## Écarts d'implémentation` en fin de `plan.md` : une puce
   `<écart> — <raison>` par écart, `Aucun.` s'il n'y en a pas. C'est la seule trace que
   `/forge:sync` aura du pourquoi. Petite story sans `plan.md` : les écarts restent dans le bilan.
5. Un choix tranché en cours de route que le plan n'avait pas prévu passe au test de
   `${CLAUDE_SKILL_DIR}/../../references/adr-prompting.md` : une ligne de proposition s'il passe,
   rien sinon.

Termine par, avec le slug réel :

**Suite** — `/forge:review NNN-x-slug` : revue du diff contre le pitch et le plan.
