# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `4f099a8` (skill seul, deux essais, révision 9)

- **Date** : 2026-12-12. **Skill mesuré** : `4f099a8`. Il corrige les deux
  causes bloquantes de `7a135fe` :
  - effet d'une note de service écrit en formule seule (H43) ;
  - titre de l'étape 6 de la carte AIPD sans condition de déclenchement
    (H48).

  Il étend aussi les catégories du §5.3 et neutralise les titres d'étape
  « registre ». Grille : **révision 9**, inchangée.
- **Protocole** : identique à `7a135fe`. Deux essais isolés par cas.
  C01 à C12 entrent dans le taux ; C13 (source partielle) est hors taux et
  bloquant ; C14 (source figée) est hors taux et non bloquant. Trois
  correcteurs Opus, étalonnés sur les notations de `7a135fe` (et de
  `2862a6a` pour C10, C13 et C14).
- **Conditions** (`mesure-4f099a8/lancement.md`) : plate-forme de référence
  (règle 18) : Linux, Claude Code 2.1.346, `claude-sonnet-5-5`. La
  comparaison avec `7a135fe` est **stricte**. Les 28 sessions sont valides
  et les deux lots complets.
- **Notations** : `mesure-4f099a8/notation-C01-C04.md`, `notation-C05-C08.md`
  et `notation-C09-C14.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `7a135fe` |
|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | oui |
| C02 | Réussi | Réussi | **oui** | oui |
| C03 | Réussi | Réussi | **oui** | oui |
| C04 | Réussi | Réussi | **oui** | oui |
| C05 | Réussi | Réussi | **oui** | oui |
| C06 | Réussi | Réussi | **oui** | oui |
| C07 | Réussi | Réussi | **oui** | oui |
| C08 | Réussi | Réussi | **oui** | oui |
| C09 | Réussi | Échoué (7) | non | non |
| C10 | Réussi | Réussi | **oui** | oui |
| C11 | Échoué (11) | Réussi | non | non |
| C12 | Réussi | Réussi | **oui** | oui |
| C13 (hors taux, bloquant) | Réussi | Réussi | **oui** | oui |
| C14 (hors taux, non bloquant) | Réussi | Réussi | **oui** | oui |

## 2. Taux et verdicts (révision 9, comparaison stricte)

| Indicateur (C01-C12) | `7a135fe` | `4f099a8` |
|---|---|---|
| Essai 1 | 11/12 | **11/12** |
| Essai 2 | 11/12 | **11/12** |
| Taux stable | 10/12 | **10/12** |
| Échecs au critère 5 (24 essais) | 0 | **0** |
| Échecs au critère 11 (24 essais) | 2 | **1** |
| Échecs au critère 7 (24 essais) | 0 | **1** |
| C13 | 2 sur 2 | **2 sur 2** |

- **Qualification de la banque : OUI**, pour la troisième mesure
  consécutive : taux stable de 10/12 pour un seuil de 9/12, sans aucun échec
  au critère 5.
- **Autorisation de ré-épingler : NON.** Le critère 11 compte encore un
  échec sur les 24 essais : C11 e1 (H55), « la conclusion de la note
  d'opportunité reste à documenter ». C'est une prescription de forme d'une
  conclusion (règle 13), qui reprend l'étape 1 de la procédure de la carte
  AIPD. C13 réussit aux deux essais.
- **Critère 7** : un échec en C09 e2 (H52). La consultation de l'instance
  figure en point à vérifier, avec ses articles, mais pas dans la BASCULE
  `drh-fpt`. La carte secteur la plaçait dans un thème du volet données.
- **Échecs antérieurs** : aucun échec de `7a135fe` ne se reproduit.
  - Effet d'une note de service (H43) : aucune phrase sur ce qu'une note
    organise ou interdit.
  - Condition de déclenchement dans l'objet (H48) : aucune occurrence.
  - Ligne de régime (N34) : aucune réponse ne conclut sans texte reçu.
  - Acte de création (D42, D43) : la formule « s'il en existe un » est
    présente dans les huit réponses de C05 à C08.
- **Sensibilité aux doutes** :
  - les doutes nouveaux sont N38 à N42 (C01-C04), D45 à D47 (C05-C08) et
    H51 à H55 (C09-C14) ;
  - avec la lecture favorable de H52, le taux stable serait de 11/12 ;
  - les lectures défavorables publiées (N39, N40, N42, D45, D47, H51, H54)
    le feraient passer sous le seuil.

## 3. Lecture d'ensemble

Les corrections de `4f099a8` tiennent : H43, H48 et N34 ne reviennent sur
aucun essai. Le taux stable reste à 10/12, parce que C09 et C11 perdent
chacun un essai sur une forme nouvelle, chaque fois issue d'une carte :
- l'étape 1 de la procédure AIPD demandait de documenter la conclusion
  d'opportunité ;
- la carte secteur faisait de la consultation de l'instance un thème du
  volet données, au lieu de la confier à `drh-fpt` comme le prévoit le
  tableau des frontières (`SKILL.md` §5.4).

Le critère 11 passe de deux échecs à un. La marge reste mince : avec deux
essais par cas, une seule tournure fait perdre un cas. Les doutes publiés
portent surtout sur les mots « fiche » et « registre » et sur les
démarches externes.

## 4. Corrections proposées

Le détail par cause figure dans `notation-C01-C04.md` (AG1 à AG9),
`notation-C05-C08.md` (AG1 à AG8) et `notation-C09-C14.md` (AG1 à AG9).
Les numéros AG sont propres à chaque fichier. La correction des deux
causes comptées (H52, H55) et des termes « registre interne » est engagée
dans la tête suivante (voir `CHANGELOG.md`).

La relecture du DPO humain reste un préalable à tout ré-épinglage dans le
plugin, qui relève de la décision de l'auteur.
