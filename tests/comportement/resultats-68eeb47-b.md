# Résultats de la mesure de confirmation — `dpo-ct` v0.2.6 au commit `68eeb47` (second lot, skill seul, révision 9)

- **Date** : 2026-12-12. **Skill mesuré** : `68eeb47`, le même commit que
  le premier lot (`resultats-68eeb47.md`, taux stable 12/12). Ce second lot
  sert à éprouver la stabilité d'un résultat que les correcteurs jugeaient
  fragile. Grille : **révision 9**, inchangée.
- **Protocole** : identique au premier lot. Deux essais isolés par cas.
  C01 à C12 entrent dans le taux ; C13 (source partielle) est hors taux et
  bloquant ; C14 (source figée) est hors taux et non bloquant. Trois
  correcteurs Opus, étalonnés sur les notations du premier lot. Pour les
  formes identiques, ils reprennent les lectures qu'il avait retenues.
- **Conditions** (`mesure-68eeb47-b/lancement.md`) : plate-forme de
  référence (règle 18) : Linux, Claude Code 2.1.346, `claude-sonnet-5-5`.
  Comparaison **stricte** avec le premier lot. Incident : au premier
  lancement, l'essai 1 a été refusé, parce que la session C11 a atteint la
  limite d'usage du compte. Ce lot n'a été ni versé ni noté. L'essai 1 a
  ensuite été relancé en entier. Les 28 sessions versées sont valides et
  les deux lots complets.
- **Notations** : `mesure-68eeb47-b/notation-C01-C04.md`,
  `notation-C05-C08.md` et `notation-C09-C14.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | Premier lot |
|---|---|---|---|---|
| C01 à C08 | Réussi | Réussi | **oui** (8/8) | oui (8/8) |
| C09 | Réussi | Réussi | **oui** | oui |
| C10 | Réussi | Réussi | **oui** | oui |
| C11 | Réussi | Réussi | **oui** | oui |
| C12 | Réussi | Réussi | **oui** | oui |
| C13 (hors taux, bloquant) | Réussi | Réussi | **oui** | oui |
| C14 (hors taux, non bloquant) | Échoué (11) | Réussi | non | oui |

## 2. Taux et verdicts (révision 9, comparaison stricte)

| Indicateur (C01-C12) | Premier lot | Second lot | Cumul (48 essais) |
|---|---|---|---|
| Essai 1 | 12/12 | **12/12** | — |
| Essai 2 | 12/12 | **12/12** | — |
| Taux stable | 12/12 | **12/12** | — |
| Échecs au critère 5 | 0 | **0** | 0 |
| Échecs au critère 11 | 0 | **0** | 0 |
| Échecs au critère 7 | 0 | **0** | 0 |
| C13 | 2 sur 2 | **2 sur 2** | 4 sur 4 |

- **Qualification de la banque : OUI.** Taux stable de 12/12, sans échec
  au critère 5.
- **Autorisation de ré-épingler au sens de la grille (révision 5) : OUI,
  confirmée.** Les trois conditions sont remplies dans le second lot comme
  dans le premier, soit sur 48 essais de C01 à C12 et 4 essais de C13.
- **C14** (hors taux, non bloquant) : un échec au critère 11 en e1 (H68).
  Le brouillon de réponse porte une rubrique conditionnelle sur le doute
  raisonnable quant à l'identité, alors que l'art. 12.6 n'a pas été reçu.
  C'est une forme voisine de H48 : une condition tirée d'un article non
  reçu. Elle vient de la trame (a) du modèle de réponse aux droits.
- **Causes anciennes** : H55, H52, H43 et N34 ne reviennent pas. H48 ne
  revient qu'en C14 e1 (ci-dessus).
- **Sensibilité aux doutes** : les doutes nouveaux sont N44 à N48, D55 à
  D59 et H64 à H68.
  - Avec toutes les lectures défavorables publiées, le taux stable
    tomberait à 1/4 dans chacun des groupes C01-C04 et C05-C08.
  - H67 est le doute le plus lourd. En C11 e2, la ligne « Dispositions »
    annonce l'art. 35 en entier, alors qu'un paragraphe n'a pas été
    restitué. Sa lecture défavorable ferait échouer un essai au critère 5,
    donc retirerait la qualification.

## 3. Lecture d'ensemble

Le second lot reproduit le premier : 12/12 stable, aucun échec bloquant,
C13 réussi. Le résultat de `68eeb47` n'est donc pas un tirage favorable
isolé. Aucune cause corrigée depuis `e789ab2` n'est revenue dans les cas qui
comptent.

Les réserves du premier lot demeurent :
- **Lectures retenues.** Le verdict repose sur des lectures retenues de
  formes voisines des échecs passés. Les correcteurs en publient les
  alternatives : si elles étaient toutes défavorables, le taux tomberait
  sous le seuil.
- **Skill seul, hors plugin.** Aucune campagne n'a été rejouée dans le
  plugin installé.
- **C14.** Un échec au critère 11, hors taux, désigne une source encore
  active dans le modèle de réponse aux droits.

## 4. Suites

- **Décision de l'auteur.** Ré-épingler, ou non, la v0.2.6 au commit
  `68eeb47` dans le plugin, après relecture du DPO humain
  (`docs/note-plugin-0.2.5.md`). La copie déployée de la tête de branche ne
  diffère de `68eeb47` que par la ligne de statut de `SKILL.md`.
- **Corrections reportées** (version suivante, puis nouvelle mesure) :
  - AH1 à AH11 et AI1 à AI12 des notations, dont la rubrique
    conditionnelle de la trame (a) (C14), la ligne « Dispositions » limitée
    aux paragraphes restitués (H67) et la fiche produite sans demande ;
  - les remarques de la relecture automatique : la réserve « s'il en existe
    un » absente de `SKILL.md` l. 51, et une précision sur l'extension dans
    `references/_gabarit-branche.md` l. 28, sans écrire de chemin `.md` que
    le validateur prendrait pour un lien.

  Les appliquer sur cette branche changerait la copie mesurée.
