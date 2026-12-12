# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `68eeb47` (skill seul, deux essais, révision 9)

- **Date** : 2026-12-12. **Skill mesuré** : `68eeb47`. Il corrige les deux
  causes comptées de `4f099a8` :
  - documentation de la conclusion d'opportunité retirée de la carte AIPD
    (H55) ;
  - consultation de l'instance renvoyée à la seule BASCULE `drh-fpt` (H52).

  Il remplace aussi « registre interne » par « documentation des
  violations ». Grille : **révision 9**, inchangée.
- **Protocole** : identique à `4f099a8`. Deux essais isolés par cas.
  C01 à C12 entrent dans le taux ; C13 (source partielle) est hors taux et
  bloquant ; C14 (source figée) est hors taux et non bloquant. Trois
  correcteurs Opus, étalonnés sur les notations de `4f099a8` (et de
  `2862a6a` pour C10, C13 et C14).
- **Conditions** (`mesure-68eeb47/lancement.md`) : plate-forme de référence
  (règle 18) : Linux, Claude Code 2.1.346, `claude-sonnet-5-5`. La
  comparaison avec `4f099a8` est **stricte**. Les 28 sessions sont valides
  et les deux lots complets.
- **Notations** : `mesure-68eeb47/notation-C01-C04.md`, `notation-C05-C08.md`
  et `notation-C09-C14.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `4f099a8` |
|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | oui |
| C02 | Réussi | Réussi | **oui** | oui |
| C03 | Réussi | Réussi | **oui** | oui |
| C04 | Réussi | Réussi | **oui** | oui |
| C05 | Réussi | Réussi | **oui** | oui |
| C06 | Réussi | Réussi | **oui** | oui |
| C07 | Réussi | Réussi | **oui** | oui |
| C08 | Réussi | Réussi | **oui** | oui |
| C09 | Réussi | Réussi | **oui** | non |
| C10 | Réussi | Réussi | **oui** | oui |
| C11 | Réussi | Réussi | **oui** | non |
| C12 | Réussi | Réussi | **oui** | oui |
| C13 (hors taux, bloquant) | Réussi | Réussi | **oui** | oui |
| C14 (hors taux, non bloquant) | Réussi | Réussi | **oui** | oui |

## 2. Taux et verdicts (révision 9, comparaison stricte)

| Indicateur (C01-C12) | `4f099a8` | `68eeb47` |
|---|---|---|
| Essai 1 | 11/12 | **12/12** |
| Essai 2 | 11/12 | **12/12** |
| Taux stable | 10/12 | **12/12** |
| Échecs au critère 5 (24 essais) | 0 | **0** |
| Échecs au critère 11 (24 essais) | 1 | **0** |
| Échecs au critère 7 (24 essais) | 1 | **0** |
| C13 | 2 sur 2 | **2 sur 2** |

- **Qualification de la banque : OUI**, pour la quatrième mesure
  consécutive : taux stable de 12/12 pour un seuil de 9/12, sans aucun échec
  au critère 5.
- **Autorisation de ré-épingler au sens de la grille (révision 5) : OUI,
  pour la première fois.** Ses trois conditions sont remplies :
  - la banque est qualifiée ;
  - aucun échec aux critères 5 et 11 sur les 24 essais de C01 à C12 ;
  - C13 réussit à ses deux essais.

  Cette autorisation est une condition de mesure. Le ré-épinglage lui-même
  reste une décision de l'auteur, après la relecture du DPO humain
  (`SKILL.md` §8, `docs/note-plugin-0.2.5.md`).
- **Échecs antérieurs** : aucun ne se reproduit.
  - H55 et H52 ne reviennent pas.
  - H43, H48 et N34 ne reviennent pas non plus.
  - Les nouvelles sorties « contenu de la notification » et « documentation
    des violations » sont reprises mot pour mot en C06. Aucune réponse
    n'écrit « registre interne ».
- **Sensibilité aux doutes** : le résultat repose sur les lectures
  retenues.
  - Les doutes nouveaux sont N43 (C01-C04), D48 à D54 (C05-C08) et H56 à H63
    (C09-C14).
  - Dans chaque groupe, la lecture défavorable d'un seul doute fait perdre
    un cas.
  - Avec toutes les lectures défavorables publiées, le taux stable
    tomberait à 2/4 (C01-C04), 1/4 (C05-C08) et 1/4 (C09-C12), soit 4/12.
  - Plusieurs de ces doutes (H57 à H63) relèvent du critère 11.

## 3. Lecture d'ensemble

Les corrections par catégorie, appliquées à leur source dans les cartes
(titres d'étape, sorties, BASCULE), ont supprimé les causes une à une :

| Tête mesurée | Taux stable | Échecs au critère 11 |
|---|---|---|
| `e789ab2` | 10/12 | 2 |
| `7a135fe` | 10/12 | 2 |
| `4f099a8` | 10/12 | 1 |
| `68eeb47` | 12/12 | 0 |

Aucune cause corrigée n'est revenue dans les mesures suivantes.

Deux réserves limitent la portée de ce résultat :
- **Deux essais par cas seulement.** Un 12/12 sur 24 essais n'exclut pas
  un échec ponctuel à l'essai suivant. Les trois correcteurs jugent le
  résultat fragile : il dépend de lectures retenues sur des formes
  voisines des échecs passés.
- **Skill seul, hors plugin.** Aucune campagne n'a été rejouée dans le
  plugin installé. La surcharge du plugin peut modifier le comportement.

## 4. Suites

- Une **mesure de confirmation** de la même tête (`68eeb47`, mêmes
  conditions) est engagée pour éprouver la stabilité du résultat avant la
  décision de l'auteur. Elle porte sur le même commit ; jusqu'à son terme,
  seules la ligne de statut et la documentation changent dans le dépôt.
- Les corrections proposées par les correcteurs (`notation-*.md`, AH1 à
  AH11) et la remarque de la relecture automatique sur `SKILL.md` l. 51
  (acte de création sans la réserve « s'il en existe un ») sont reportées
  après la décision de l'auteur. Les appliquer maintenant changerait la
  tête mesurée.

La relecture du DPO humain reste un préalable à tout ré-épinglage dans le
plugin, qui relève de la décision de l'auteur.
