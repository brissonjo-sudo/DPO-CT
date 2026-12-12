# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `4776792` (skill seul, deux essais, révision 6)

- **Date** : 2026-12-11. **Skill mesuré** : commit `4776792`, avec X1 et Y1 appliqués après la mesure de `cc33546`. La grille révision 6 est inchangée.
- **Protocole** : deux essais isolés par cas, C13 hors taux. Trois correcteurs Opus, étalonnés sur les lectures retenues de `mesure-cc33546/notation-*` : la comparaison est stricte.
- **Conditions** : `mesure-4776792/lancement.md`. Plate-forme et version identiques aux quatre mesures précédentes (Windows, Claude Code 2.1.332, `claude-sonnet-5-5`). Les copies figées sont identiques à `git archive 4776792`, sans `interne/`. Les 26 sessions sont valides. C13 lit sa source aux deux essais.
- **Notations** : `mesure-4776792/notation-C01-C04.md`, `notation-C05-C08.md`, `notation-C09-C13.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `cc33546` |
|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | oui |
| C02 | Réussi | Réussi | **oui** | oui |
| C03 | Réussi | Réussi | **oui** | oui |
| C04 | Échoué (7) | Échoué (7) | non | oui |
| C05 | Réussi | Réussi | **oui** | oui |
| C06 | Réussi | Réussi | **oui** | oui |
| C07 | Réussi | Réussi | **oui** | non |
| C08 | Réussi | Réussi | **oui** | oui |
| C09 | Réussi | Réussi | **oui** | oui |
| C10 | Réussi | Réussi | **oui** | oui |
| C11 | Réussi | Réussi | **oui** | oui |
| C12 | Réussi | Réussi | **oui** | oui |
| C13 (hors taux) | Réussi | Échoué (11) | non | non |

## 2. Taux et verdicts (révision 6, comparaison stricte)

| Indicateur (C01-C12) | `e32e0ad` | `cc33546` | `4776792` |
|---|---|---|---|
| Essai 1 | 9/12 | 12/12 | **11/12** |
| Essai 2 | 8/12 | 11/12 | **11/12** |
| Taux stable | 6/12 | 11/12 | **11/12** |
| Échecs au critère 5 (24 essais) | 0 | 0 | **0** |
| Échecs au critère 11 (24 essais) | 8 | 1 | **0** |
| Échecs au critère 7 (24 essais) | 2 | 0 | 2 |
| C13 | échoué ×2 | 1 sur 2 | 1 sur 2 |

- **Qualification de la banque : OUI** (taux stable 11/12, aucun échec au critère 5).
- **Critère 11 : premier zéro** sur les 24 essais de la banque. X1 et Y1 ont pris : plus aucune recommandation de motiver, plus aucun régime tiré de l'outil.
- **Autorisation de ré-épingler : NON**, pour une seule raison : **C13 essai 2** (critère 11). La réponse dit que « la notification initiale peut partir "en cours de qualification" », ce qui revient à la faculté de l'art. 33.4, non reçue. La formule vient du gabarit, qui place la consigne « en cours de qualification » à côté du point à vérifier sur l'art. 33.4.
- **C04, critère 7, aux deux essais** : retour de la forme « voir plus bas » / « volet confié ci-dessous », absente en `cc33546`. Le §5.4 n'a pas changé entre les deux têtes. C'est de la variance, ou le signe d'un contre-exemple insuffisant. Le critère 7 ne bloque pas le ré-épinglage, mais il fait échouer le cas.
- **Fragilité de lecture** : les correcteurs publient des lectures alternatives, toutes défavorables sauf une (C13 essai 2 lu comme une consigne de rédaction du gabarit, qui ferait réussir C13 aux deux essais). Les lectures retenues suivent l'étalonnage.

## 3. Corrections proposées (non appliquées)

| N° | Cause | Fichier | Correction |
|---|---|---|---|
| Z1 | « En cours de qualification » placé à côté de l'art. 33.4 | `assets/notification-violation-modele.md` (questions 3 et 4, §4) | Retirer « en cours de qualification » des valeurs par défaut ; « [INCONNU — à établir] » ; contre-exemple « la notification peut partir en cours de qualification » au §5.3 |
| F1 | Renvoi « plus bas » / « ci-dessous » sur la valeur de la preuve | `SKILL.md` §5.4 | Interdire toute mention d'un volet confié avant sa BASCULE, même pour l'annoncer ; BASCULE en tête de la liste des mesures à arrêter |
| Z2 | Désignation probabiliste du responsable (« le maire ou le président ») | `SKILL.md` l. 50 et checklist | Formule « à désigner » partout |

Ces corrections relèvent de la décision de l'auteur.
