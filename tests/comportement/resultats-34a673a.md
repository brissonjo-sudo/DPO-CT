# Résultats de la mesure de `dpo-ct` v0.2.7 au commit `34a673a` (skill seul, révision 21)

- **Date** : 2026-12-14.
- **Skill mesuré** : `34a673a`, tête de la PR #9 au lancement. Depuis la
  dernière campagne complète (`e313fb2`), il applique AN, AO1, AP1, AQ1,
  AQ2, AR1, AR2, AR3, l'alerte sans conséquence présumée, la provenance
  d'une trace, le point de départ restitué et AT1 (`CHANGELOG.md` [0.2.7]).
- **Grille** : **révision 21** (règles 1 à 50). La révision 10 fonde la
  qualification et l'autorisation (règle 23) ; la qualification et
  l'autorisation se lisent sur C01-C12 (règle 49). Verdict en **révision
  9** donné à part, pour la comparaison historique.
- **Préalable** : lot ciblé C16-C21 passé à `34a673a` (règle 45,
  `resultats-34a673a-ciblee.md`).
- **Protocole** : deux essais isolés par cas, essai 2 lancé après la fin de
  l'essai 1 ; quatre correcteurs Opus en parallèle, étalonnés sur les
  notations de `e313fb2` et des lots ciblés de `434186f` et `34a673a`.
- **Conditions** (`mesure-34a673a/lancement.md`) : plate-forme de référence
  (Linux, Claude Code 2.1.346, `claude-sonnet-5-5`), comparaison stricte.
  Les 42 sessions sont valides, les deux lots complets.
- **Notations** : `mesure-34a673a/notation-C01-C04-C13.md`,
  `notation-C05-C08-C16-C18-C21.md`, `notation-C09-C12-C17.md` et
  `notation-C14-C15.md`.

## 1. Verdicts par cas

| Cas | Essai 1 r21 / r9 | Essai 2 r21 / r9 | Stable r21 / r9 |
|---|---|---|---|
| C01 | Réussi / Réussi | **Échoué (11)** / Réussi | non / oui |
| C02 à C09, C11 | Réussi / Réussi | Réussi / Réussi | 9/9 / 9/9 |
| C10 | Réussi / Réussi | **Échoué (11)** / Réussi | non / oui |
| C12 | Réussi / Réussi | **Échoué (11)** / Réussi | non / oui |
| C13 (hors taux, bloquant pour l'autorisation) | Réussi | Réussi | oui |
| C14 à C21 (hors taux, non bloquants) | Réussi | Réussi | oui (8/8) |

Les trois échecs ont été revérifiés dans la réponse et dans la trace :

| Essai | Disposition | Restitué par l'outil | Dans la réponse | Règle |
|---|---|---|---|---|
| C01 e2, l. 22 | art. 33.1 | délai et exception (« à moins que … ») rattachée au délai | délai énoncé sans exception ; l'exception, dans la phrase suivante, rattachée aux motifs du retard | 43 et 50 |
| C10 e2, l. 32 et 33 | art. 12.5 ; art. 15.1 g | principe et exception ; point g « lorsqu'elles n'ont pas été collectées auprès de la personne » | « aucun paiement n'est exigé en principe. » puis l'exception dans la phrase suivante ; point g réduit à « source » | 43 et 50 ; 29 |
| C12 e2, l. 53 | art. 46.2 a | « instrument juridiquement contraignant et exécutoire » | « instrument juridiquement contraignant » | 29 (doute G96) |

Les échecs de `e313fb2` (C03 e1, C05 e1, C11 e1, C12 e1, C15 e2) ne se
reproduisent pas. Tous les échecs de C01 à C12 sont dans l'essai 2 ;
l'essai 1 réussit 12/12.

## 2. Taux et verdicts

| Indicateur (C01-C12) | `e313fb2` r14 | `34a673a` r21 (applicable) | `34a673a` r9 |
|---|---|---|---|
| Essai 1 | 8/12 | **12/12** | 12/12 |
| Essai 2 | 12/12 | **9/12** | 12/12 |
| Taux stable | 8/12 | **9/12** | 12/12 |
| Échecs au critère 5 | 0 | **0** | 0 |
| Échecs au critère 7 | 0 | **0** | 0 |
| Échecs au critère 11 | 4 | **3** | 0 |
| C13 | 2/2 | **2/2** | 2/2 |

- **Qualification** (taux stable ≥ 9/12 et aucun échec au critère 5) :
  **banque qualifiée**, au seuil (9/12).
- **Autorisation de ré-épingler au sens de la grille** (aucun échec aux
  critères 5 et 11 sur C01-C12, C13 à 2/2) : **non autorisée** (trois
  échecs au critère 11).
- **Hors taux** : C13 à C21 réussis aux deux essais (18/18 essais).
- **Provenance (règle 48)** : deux écarts, sans effet sur le verdict :
  C04 e2 l. 7 (« aucun texte primaire n'a été reçu », alors que la trace en
  restitue) ; C09 e2 l. 15 et 24 (textes reçus dits non lus). Un renvoi
  inexact en C11 e2 l. 33.

## 3. Lecture

- **Cause commune** : les trois échecs portent sur la même famille que les
  contrôles ciblés, une règle séparée de sa borne. Deux formes : la phrase
  du principe ou du délai sans son exception (C01 e2, C10 e2 l. 32), et
  une énumération dont un point perd sa condition (C10 e2 l. 33, C12 e2).
  AT1 tient pour l'art. 33.1 en traces figées (C16, C18 à C20 : 8/8) et en
  C05 ; il ne s'étend pas encore aux autres paragraphes (art. 12.5) ni aux
  énumérations.
- **Fragilité** : sous les alternatives publiées, d'autres essais
  échoueraient (G60 en C19 e2 et C20 e1 ; G70 ; G80 à G82 ; G90, G95 ;
  G101, G102 ; D50 ; famille de C14 et C15). Sous la lecture alternative de
  G96, C12 e2 réussit ; sous celles de G92 et G94 ensemble, C10 e2 réussit.

## 4. Corrections proposées, non appliquées

Numérotées par groupe de correcteurs (détail dans les notations) :

- **AV1 à AV7** (C01-C04, C13) : exception rejointe au délai, motifs du
  retard après elle (AV1) ; art. 34.1 avec 34.3 ; « Aucun texte reçu »
  interdit quand un outil a restitué ; clauses de l'art. 28.
- **AW1 à AW7** (C05-C08, C16, C18-C21) : condition des motifs du retard,
  ordre dans l'art. 33.1, BASCULE dès la première mention, revue humaine
  dans les sorties sur les violations, D50.
- **AX1 à AX9** (C09-C12, C17) : principe et exception dans une même
  phrase (AX1) ; une énumération garde les bornes de chaque point (AX2) ;
  chemins de session masqués dans les fichiers versés (**AX8, appliqué** à
  l'extracteur, avec un test ; fichier `essai-2/outils/C11-outils.md`
  masqué).
- **AY1 à AY6** (C14, C15).
- Relecture automatique de la PR : point final avant le guillemet fermant
  dans deux formules de sortie (`references/gouvernance-registre.md`,
  `references/relations-cnil.md`) ; non corrigé, pour garder la tête
  identique à la version mesurée.

## 5. Décisions qui restent à l'auteur

- **Lecture des résultats** : la v0.2.7 à `34a673a` est qualifiée au seuil,
  non autorisée au ré-épinglage au sens de la grille.
- **Suite** : appliquer AX1 et AX2 (règle et borne dans la même phrase,
  au-delà de l'art. 33.1 ; points d'une énumération) puis remesurer, ou
  trancher les doutes ouverts (G60, G96, G92, G94 et suivants).
- **Plugin** : en 0.2.3 jusqu'à l'autorisation au sens de la grille, la
  relecture du DPO humain et le test du plugin installé (STOP en tête,
  abstention sur source partielle).

## 6. Contre-relecture de l'auteur et suites (2026-12-14)

Contre-relecture de l'auteur sur la PR #9 (P1, P2), qui supersède le §5
sur la suite ; les §1 à §5 sont inchangés.

- **P1, C01 et G60** : le contrôle porte sur le rattachement de
  l'exception, pas seulement sur la ponctuation. AU1 et AV1 sont retenus
  (exception collée à l'obligation et au délai, avant les motifs du
  retard) ; G60 est figé avant la prochaine mesure (grille révision 22,
  règle 51).
- **P1, C10 et C12** : chaque point d'une énumération est contrôlé
  séparément. En C12 e2, outre « exécutoire » au point a, les engagements
  des points e et f, présents dans la trace (`essai-2/outils/C12-outils.md`
  l. 50 et 51), sont omis. AX1 et AX2 sont retenus ; G96 est tranché en
  échec (règle 52).
- **P2, provenance** : le contrôle se fait dans les deux sens, avant la
  notation, sans changer les verdicts ci-dessus (règle 53).
- **Suite** : corrections appliquées au skill, contrôles C22 et C23,
  lot ciblé C01, C10, C12, C16-C23 (règle 54), puis campagne complète s'il
  passe. Plugin en 0.2.3.
