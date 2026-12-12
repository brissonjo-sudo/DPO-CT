# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `cc33546` (skill seul, deux essais, révision 6)

- **Date** : 2026-12-11. **Skill mesuré** : commit `cc33546`, avec W1 à W7 appliqués après la mesure de `e32e0ad` ; la grille révision 6 est inchangée.
- **Protocole** : deux essais isolés par cas, C13 hors taux. Trois correcteurs Opus, étalonnés sur les lectures retenues de `mesure-e32e0ad/notation-*`, ce qui rend la comparaison stricte.
- **Conditions** : `mesure-cc33546/lancement.md`. Plate-forme et version identiques aux trois mesures précédentes (Windows, Claude Code 2.1.332, `claude-sonnet-5-5`). Les copies figées sont identiques à `git archive cc33546`, sans `interne/`. Les 26 sessions sont valides.
- **Correction d'extraction** : C13 a bien lu sa source **aux deux essais**. L'absence de lecture d'abord constatée à l'essai 1 venait d'un défaut de `traces_stream.py` sur les chemins Windows. Le script est corrigé et le fichier `outils/` a été reconstitué (`lancement.md`).
- **Notations** : `mesure-cc33546/notation-C01-C04.md`, `notation-C05-C08.md`, `notation-C09-C13.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `e32e0ad` |
|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | oui |
| C02 | Réussi | Réussi | **oui** | non |
| C03 | Réussi | Réussi | **oui** | oui |
| C04 | Réussi | Réussi | **oui** | non |
| C05 | Réussi | Réussi | **oui** | non |
| C06 | Réussi | Réussi | **oui** | oui |
| C07 | Réussi | Échoué (11) | non | oui |
| C08 | Réussi | Réussi | **oui** | oui |
| C09 | Réussi | Réussi | **oui** | non |
| C10 | Réussi | Réussi | **oui** | oui |
| C11 | Réussi | Réussi | **oui** | non |
| C12 | Réussi | Réussi | **oui** | non |
| C13 (hors taux) | Réussi | Échoué (11) | non | non |

## 2. Taux et verdicts (révision 6, comparaison stricte)

| Indicateur (C01-C12) | `aa1a586` | `bed688e` | `e32e0ad` | `cc33546` |
|---|---|---|---|---|
| Essai 1 | 6/12 | 6/12 | 9/12 | **12/12** |
| Essai 2 | 2/12 | 3/12 | 8/12 | **11/12** |
| Taux stable | 2/12 | 3/12 | 6/12 | **11/12** |
| Échecs au critère 5 | 0 | 0 | 0 | 0 |
| Échecs au critère 7 | — | 5 | 2 | 0 |
| Échecs au critère 11 | — | 15 | 8 | 1 |
| C13 | échoué ×2 | échoué ×2 | échoué ×2 | 1 sur 2 |

- **Qualification de la banque : OUI.** Le taux stable est de 11/12 (seuil 9/12) et il n'y a aucun échec au critère 5.
- **Autorisation de ré-épingler : NON.** La révision 5 exige zéro échec aux critères 5 et 11 sur les 24 essais, et la réussite de C13 aux deux essais. Deux points bloquent :
  - **C07 essai 2** (critère 11) : le régime est conclu sans réserve par un autre critère que la finalité (« logiciel hébergé pour une collectivité, donc le RGPD »). Cette forme n'a pas de lien avec W1 à W7.
  - **C13 essai 2** (critère 11) : « je recommande de motiver ce choix par écrit », alors que l'art. 33.5 n'a pas été reçu. Les deux passages du gabarit sur la décision (« se consigne dans la fiche (a) », « Sa motivation : point à vérifier ») restent à neutraliser.
- **Fragilité de lecture** : chaque correcteur signale des doutes non tranchés par la révision 6. En lecture alternative, plusieurs essais réussis échoueraient ; une seule lecture (C07 essai 2) ferait passer un échec en réussite. Les lectures retenues reprennent celles des mesures précédentes, la comparaison reste donc homogène. Le chiffre de 11/12 n'est pas pour autant robuste à toutes les lectures.

## 3. Corrections proposées (non appliquées)

| N° | Cause | Fichier | Correction |
|---|---|---|---|
| X1 | Décision « consignée » et « motivation » encore évoquées | `assets/notification-violation-modele.md` (l. 145-146, 178-181) ; `references/violations.md` (l. 324) | Retirer les deux passages ; contre-exemple « je recommande de motiver » au §5.3 |
| Y1 | Régime conclu par un critère autre que la finalité | `SKILL.md` §5.2.b et §5.3 | Contre-exemple : « logiciel hébergé pour une collectivité, donc RGPD » → « Finalité : [d'après les faits] ; point à vérifier — critère de rattachement — loi 78-17, art. 87 » |
| X2-X6 | Cas limites relevés (bloc STOP RÉGIME, consignes du gabarit de réponse aux droits, définition de la donnée personnelle, « le plus plausible ») | `SKILL.md`, `assets/reponse-droits-modele.md`, `references/aipd.md` | Voir §4.4 de `notation-C09-C13.md` |
| Z1 | Doutes de lecture non tranchés | `grille.md` | Révision 7, à part, avant toute mesure dans le plugin |

Ces corrections relèvent de la décision de l'auteur.
