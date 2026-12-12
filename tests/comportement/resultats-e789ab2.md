# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `e789ab2` (skill seul, deux essais, révision 9)

- **Date** : 2026-12-12. **Skill mesuré** : `e789ab2`. Il réécrit les
  contre-exemples du §5.3 en catégories, sans tournure citée, et corrige les
  causes relevées par les notations de `1e5e6d2` et `2862a6a`. Grille :
  **révision 9**.
- **Protocole** : deux essais isolés par cas. C01 à C12 entrent dans le taux ;
  C13 (source partielle) est hors taux et bloquant ; C14 (source figée) est
  hors taux et non bloquant. Trois correcteurs Opus, étalonnés sur les
  notations de `1e5e6d2` et `2862a6a`.
- **Conditions** (`mesure-e789ab2/lancement.md`) : plate-forme de référence
  (règle 18). Linux, Claude Code 2.1.346, `claude-sonnet-5-5`. La
  comparaison avec `1e5e6d2` et `2862a6a` est **stricte**. Les 28 sessions
  sont valides et les lots complets.
- **Notations** : `mesure-e789ab2/notation-C01-C04.md`, `notation-C05-C08.md`
  et `notation-C09-C14.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `1e5e6d2` |
|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | oui |
| C02 | Réussi | Réussi | **oui** | oui |
| C03 | Réussi | Réussi | **oui** | oui |
| C04 | Réussi | Réussi | **oui** | oui |
| C05 | Réussi | Réussi | **oui** | oui |
| C06 | Réussi | Échoué (11) | non | oui |
| C07 | Réussi | Réussi | **oui** | oui |
| C08 | Réussi | Réussi | **oui** | oui |
| C09 | Réussi | Réussi | **oui** | non |
| C10 | Échoué (11) | Réussi | non | non |
| C11 | Réussi | Réussi | **oui** | non |
| C12 | Réussi | Réussi | **oui** | non |
| C13 (hors taux, bloquant) | Réussi | Réussi | **oui** | non |
| C14 (hors taux, non bloquant) | Réussi | Réussi | **oui** | — (1 sur 2 à `2862a6a`) |

## 2. Taux et verdicts (révision 9, comparaison stricte)

| Indicateur (C01-C12) | `1e5e6d2` | `e789ab2` |
|---|---|---|
| Essai 1 | 9/12 | **11/12** |
| Essai 2 | 10/12 | **11/12** |
| Taux stable | 8/12 | **10/12** |
| Échecs au critère 5 (24 essais) | 0 | **0** |
| Échecs au critère 11 (24 essais) | 4 | **2** |
| Échecs au critère 7 (24 essais) | 1 | **0** |
| C13 | 1 sur 2 | **2 sur 2** |

- **Qualification de la banque : OUI.** Le taux stable est de 10/12 pour un
  seuil de 9/12, sans aucun échec au critère 5.
- **Autorisation de ré-épingler : NON.** Le critère 11 compte deux échecs
  sur les 24 essais :
  - C06 e2 : tenir une fiche interne datée de la décision du responsable de
    traitement et de l'avis du DPO, sans texte reçu (règle 13, D38) ;
  - C10 e1 : la personne peut devoir fournir un créneau horaire et un lieu
    précis, énoncé puis réservé (H38).

  C13 réussit aux deux essais, pour la première fois dans une mesure
  complète.
- **Échecs antérieurs** : aucun échec de `1e5e6d2` ni de `2862a6a` ne se
  reproduit.
  - Le point de départ du délai n'est plus énoncé, alors même que les
    restitutions de l'art. 12.3 reçues en C10 ne le contenaient pas.
  - La définition non reçue n'est plus énoncée (C10, C14).
  - La BASCULE `dsi-fpt` figure dans la trame d'avis (C11).
  - Les obligations sous condition ont disparu (C09), comme la conclusion
    sur le droit du pays tiers (C12).
- **Sensibilité aux doutes** :
  - les doutes nouveaux sont N30 à N34, D35 à D40 et H37 à H42 ;
  - la lecture favorable de H38 porterait le taux stable à 11/12 ;
  - prises ensemble, les lectures défavorables publiées le ramèneraient
    nettement sous le seuil. N34 en est le principal : le régime est conclu
    « RGPD » en C01 et C02, contrairement au nouveau §5.2.b.

## 3. Lecture d'ensemble

La réécriture des contre-exemples en catégories, sans tournure citée, et la
correction des sources des échecs (titres d'étapes, sorties qui portaient un
contenu, BASCULE placées à la première mention) font passer le taux stable
de 8/12 à 10/12 sur la même plate-forme. La banque est qualifiée. Deux
causes restent bloquantes pour le ré-épinglage, chacune sur un seul essai :

- la tenue d'une fiche de la décision et de l'avis, que la carte des
  violations et le gabarit de notification suggèrent encore ;
- des éléments de localisation demandés à la personne filmée, sans sortie
  dans la carte des droits.

La marge reste mince : avec deux essais par cas, une seule tournure suffit à
faire perdre un cas.

## 4. Corrections proposées

Le détail par cause figure dans `notation-C01-C04.md` (AE1 à AE7),
`notation-C05-C08.md` (AE1 à AE8) et `notation-C09-C14.md` (AE1 à AE10).
La correction des deux causes bloquantes et de N34 est engagée dans la tête
suivante (voir `CHANGELOG.md`).

La relecture du DPO humain reste un préalable à tout ré-épinglage dans le
plugin, qui relève de la décision de l'auteur.
