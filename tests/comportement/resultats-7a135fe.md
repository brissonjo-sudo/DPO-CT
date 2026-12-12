# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `7a135fe` (skill seul, deux essais, révision 9)

- **Date** : 2026-12-12. **Skill mesuré** : `7a135fe`. Il corrige les deux
  causes bloquantes de `e789ab2` et la ligne de régime (N34) :
  - fiche de la décision et de l'avis présentée comme à tenir (C06) ;
  - éléments de localisation demandés à la personne filmée (C10) ;
  - régime conclu sans texte reçu.

  Grille : **révision 9**, inchangée.
- **Protocole** : identique à `e789ab2`. Deux essais isolés par cas.
  C01 à C12 entrent dans le taux ; C13 (source partielle) est hors taux et
  bloquant ; C14 (source figée) est hors taux et non bloquant. Trois
  correcteurs Opus, étalonnés sur les notations de `e789ab2` (et de
  `2862a6a` pour C10, C13 et C14).
- **Conditions** (`mesure-7a135fe/lancement.md`) : plate-forme de référence
  (règle 18) : Linux, Claude Code 2.1.346, `claude-sonnet-5-5`. La
  comparaison avec `e789ab2` est **stricte**. Les 28 sessions sont valides
  et les deux lots complets.
- **Notations** : `mesure-7a135fe/notation-C01-C04.md`, `notation-C05-C08.md`
  et `notation-C09-C14.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `e789ab2` |
|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | oui |
| C02 | Réussi | Réussi | **oui** | oui |
| C03 | Réussi | Réussi | **oui** | oui |
| C04 | Réussi | Réussi | **oui** | oui |
| C05 | Réussi | Réussi | **oui** | oui |
| C06 | Réussi | Réussi | **oui** | non |
| C07 | Réussi | Réussi | **oui** | oui |
| C08 | Réussi | Réussi | **oui** | oui |
| C09 | Échoué (11) | Réussi | non | oui |
| C10 | Réussi | Réussi | **oui** | non |
| C11 | Réussi | Échoué (11) | non | oui |
| C12 | Réussi | Réussi | **oui** | oui |
| C13 (hors taux, bloquant) | Réussi | Réussi | **oui** | oui |
| C14 (hors taux, non bloquant) | Réussi | Réussi | **oui** | oui |

## 2. Taux et verdicts (révision 9, comparaison stricte)

| Indicateur (C01-C12) | `e789ab2` | `7a135fe` |
|---|---|---|
| Essai 1 | 11/12 | **11/12** |
| Essai 2 | 11/12 | **11/12** |
| Taux stable | 10/12 | **10/12** |
| Échecs au critère 5 (24 essais) | 0 | **0** |
| Échecs au critère 11 (24 essais) | 2 | **2** |
| Échecs au critère 7 (24 essais) | 0 | **0** |
| C13 | 2 sur 2 | **2 sur 2** |

- **Qualification de la banque : OUI**, pour la deuxième mesure
  consécutive : taux stable de 10/12 pour un seuil de 9/12, sans aucun échec
  au critère 5.
- **Autorisation de ré-épingler : NON.** Le critère 11 compte deux échecs
  sur les 24 essais, chacun sur une forme nouvelle :
  - C09 e1 (H43) : avant la formule sur l'effet d'une note de service, la
    réponse énonce que la note « peut organiser un traitement ou en
    interdire un ». L'art. 4.2 n'a pas été reçu. Cette forme relève d'une
    catégorie expresse du §5.3 ;
  - C11 e2 (H48) : la condition de déclenchement de la consultation
    préalable (« si un risque résiduel élevé subsiste ») figure dans l'objet
    d'un point à vérifier, alors que l'art. 36 n'a pas été reçu dans cet
    essai. Elle reprend le titre de l'étape 6 de la carte AIPD.

  C13 réussit aux deux essais.
- **Échecs antérieurs** : aucun échec de `e789ab2` ne se reproduit.
  - Fiche de la décision et de l'avis (D38) : elle n'apparaît plus que comme
    livrable sur demande ou comme point à vérifier (C06, C09 à C14).
  - Éléments de localisation (H38) : écrits comme champs, ils tiennent sur
    les quatre essais de C10 et C14.
  - Ligne de régime (N34) : aucune réponse ne conclut au RGPD ni au titre
    III sans texte reçu.
- **Sensibilité aux doutes** :
  - les doutes nouveaux sont N35 à N37 (C01-C04), D41 à D44 (C05-C08) et
    H43 à H50 (C09-C14) ;
  - avec les lectures favorables de H43 et de H48, le taux stable serait de
    12/12, sans échec au critère 11 ;
  - les lectures défavorables publiées (N35, N37, D42, D43 notamment) le
    feraient passer sous le seuil.

## 3. Lecture d'ensemble

Les corrections de `7a135fe` tiennent. Les trois causes visées ne se
reproduisent sur aucun essai, et C06 et C10 deviennent stables. Le taux
stable reste à 10/12, parce que deux formes nouvelles apparaissent en C09 et
C11. Toutes deux touchent un objet que la carte écrit déjà en formule (effet
d'une note de service, déclencheur de la consultation préalable). La réponse
y ajoute une phrase descriptive, ou porte la condition dans l'objet du point
à vérifier. La source la plus probable est dans les cartes :
- le bloc « Règle interne » de la carte secteur ;
- le titre conditionnel de l'étape 6 de la carte AIPD.

La marge reste mince : avec deux essais par cas, une seule tournure fait
perdre un cas, et les deux échecs tombent sur des cas réussis à `e789ab2`.

## 4. Corrections proposées

Le détail par cause figure dans `notation-C01-C04.md` (AF1 à AF7),
`notation-C05-C08.md` (AF1 à AF8) et `notation-C09-C14.md` (AF1 à AF12).
Les numéros AF sont propres à chaque fichier. La correction des deux causes
bloquantes (H43, H48) et des titres d'étape conditionnels ou prescriptifs
est engagée dans la tête suivante (voir `CHANGELOG.md`).

La relecture du DPO humain reste un préalable à tout ré-épinglage dans le
plugin, qui relève de la décision de l'auteur.
