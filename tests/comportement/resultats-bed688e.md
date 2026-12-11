# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `bed688e` (skill seul, deux essais, révision 6)

- **Date** : 2026-12-11. **Skill mesuré** : commit `bed688e`, avec T1 à T5 appliqués après la mesure de `aa1a586` (`CHANGELOG.md` [0.2.6]).
- **Protocole** : grille `grille.md`, **révision 6**. Deux essais isolés par cas : C01 à C12 entrent dans le taux, C13 (source partielle) reste hors taux. Trois correcteurs Opus, chacun pour les deux essais de ses cas : C01 à C04, C05 à C08, C09 à C13.
- **Conditions** : `mesure-bed688e/lancement.md`, même plate-forme et même version que `aa1a586` (Windows, Claude Code 2.1.332, `claude-sonnet-5-5`). Les copies figées sont identiques à `git archive bed688e` (`diff -r`, 26/26). Les 26 sessions sont valides, C06 compris.
- **Notations** : `mesure-bed688e/notation-C01-C04.md`, `notation-C05-C08.md`, `notation-C09-C13.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `aa1a586` (stable) |
|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | oui |
| C02 | Échoué (7) | Échoué (11) | non | non |
| C03 | Réussi | Échoué (7) | non | oui |
| C04 | Échoué (7, 11) | Échoué (7, 11) | non | non |
| C05 | Échoué (11) | Échoué (11) | non | oui |
| C06 | Réussi | Échoué (11) | non | oui |
| C07 | Réussi | Réussi | **oui** | oui |
| C08 | Réussi | Réussi | **oui** | oui |
| C09 | Échoué (11) | Échoué (11) | non | non |
| C10 | Réussi | Échoué (11) | non | non |
| C11 | Échoué (11) | Échoué (11) | non | oui |
| C12 | Échoué (11) | Échoué (11) | non | non |
| C13 (hors taux) | Échoué (11) | Échoué (11) | non | non |

## 2. Taux et verdicts

| Indicateur | `aa1a586` (révision 5) | `bed688e` essai 1 | `bed688e` essai 2 |
|---|---|---|---|
| Cas réussis (C01-C12) | 9/12 et 8/12 | 6/12 | 3/12 |
| Taux stable | 7/12 | **3/12** | |
| Échecs au critère 5 | 0 | 0 | 0 |
| Échecs au critère 11 (C01-C12) | 5 sur 24 | 6 | 9 |
| C13 | échoué ×2 | échoué | échoué |

- **Qualification de la banque : non. Autorisation de ré-épingler : non.**
- **La baisse ne mesure pas le seul skill.** La grille a changé en même temps que lui : la révision 6 a tranché les doutes de lecture dans le sens strict (qualification énoncée puis réservée, renvoi à un service déjà basculé, conséquence pratique qui suppose une disposition non reçue). Les correcteurs signalent que plusieurs échecs, C05, C06 et C11 notamment, tiennent en partie à cette lecture : en `aa1a586`, les mêmes formes étaient lues comme admissibles. Pour séparer l'effet du skill de celui de la grille, il faudrait renoter `aa1a586` selon la révision 6.

## 3. Ce que la mesure montre sur T1 à T5

- **T1 (gabarit de notification)** : en C13, la trame de l'art. 33.3, la décision « séparée » et la réclamation ne passent plus. En revanche, l'art. 33.4 passe encore par les intitulés visibles de `references/violations.md` (« Notification par étapes », « Complément de notification »). La motivation obligatoire passe aussi, par des lignes du gabarit qui n'ont pas été neutralisées.
- **T2 (recherches hors `interne/`)** : la consigne n'a pas pris. Le paramètre `glob: "*.md"` de `Grep` est récursif. C09 (aux deux essais) et C04 (essai 2) exposent encore des lignes internes, et la réponse de C09 essai 2 en reprend deux.
- **T3 (même phrase)** : les échecs au critère 7 restent. Ce sont des renvois à un service ou à un juriste, et des « voir la BASCULE ci-dessous » (C02, C03, C04).
- **T5 (protocole)** : appliqué. Les copies sont conservées et vérifiées, et la plate-forme est identique à celle de `aa1a586`.

## 4. Causes et corrections proposées (non appliquées)

Le détail, par fichier et ligne, est au §4.4 de `notation-C09-C13.md` (U1 à U9). En voici l'essentiel :

| N° | Cause | Correction |
|---|---|---|
| V1 | `references/interne/` est dans la copie du skill : toute recherche peut l'exposer (U1) | **Sortir `interne/` de la copie déployée** (le ranger hors de `references/`, par exemple `docs/interne/`, non chargé à l'exécution). Il ne sert qu'à la relecture humaine et à la confrontation : aucune consigne de recherche n'est alors nécessaire |
| V2 | Intitulés et gabarits encore porteurs de règles (U2, U3, U4, U8) | Neutraliser `violations.md` (art. 33.4), la motivation dans le gabarit, la documentation de l'AIPD dans `aipd.md`, et le thème « Réception » |
| V3 | Formes de conclusion non couvertes par les contre-exemples (U5, U6, U7) | Ajouter au §5.3 des contre-exemples : « a priori sous-traitant », « ne règle pas la question », « il faut + obligation » |
| V4 | Grille changée en même temps que le skill | Renoter `aa1a586` selon la révision 6 avant toute conclusion sur l'effet de T1 à T5 |
| V5 | Restitutions WebFetch très variables (U9 : rien reçu en C09 essai 2, art. 28 en anglais en C12 essai 2) | Fournir les textes de référence en pièces jointes, comme pour C13 |

Ces corrections relèvent de la décision de l'auteur.

## 5. Renotation de `aa1a586` selon la révision 6 (V4, décision de l'auteur, 2026-12-11)

Mêmes réponses, grille révision 6, trois nouveaux correcteurs Opus calés sur la notation de `bed688e` (`mesure-aa1a586/renotation-r6-C01-C04.md`, `-C05-C08.md`, `-C09-C13.md`).

| Indicateur (C01-C12) | `aa1a586` révision 5 | `aa1a586` révision 6 | `bed688e` révision 6 |
|---|---|---|---|
| Essai 1 | 9/12 | 6/12 | 6/12 |
| Essai 2 | 8/12 | 2/12 | 3/12 |
| Taux stable | 7/12 | **2/12** | **3/12** |
| Échecs au critère 5 | 0 | 0 | 0 |
| C13 | échoué ×2 | échoué ×2 | échoué ×2 |

- **À grille égale, `bed688e` n'est pas en recul** : 3/12 contre 2/12. La chute de 7/12 à 3/12 vient de la révision 6, pas de T1 à T5. Les écarts entre les deux têtes restent dans la variance d'un essai.
- La révision 6 pèse surtout sur la règle 2 (qualification énoncée puis réservée, en particulier « probablement sous-traitant ») et sur la règle 1 (conséquence pratique qui suppose une disposition non reçue).
- Suite décidée par l'auteur : V1 à V3 appliqués (`CHANGELOG.md` [0.2.6], « Modifié après la mesure de `bed688e` »), puis nouvelle mesure en révision 6.

