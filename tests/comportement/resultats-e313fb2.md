# Résultats de la mesure de `dpo-ct` v0.2.7 au commit `e313fb2` (skill seul, révision 14)

- **Date** : 2026-12-13.
- **Skill mesuré** : `e313fb2`, tête de la PR #9 au lancement. Il applique
  les corrections décidées par l'auteur après la mesure de `a6c1c50` : un
  seul état par paragraphe, restitution non numérotée, conditions relevées
  avant d'abréger, phrase « reçu » nominative, aucune lecture préalable à
  une décision (`CHANGELOG.md` [0.2.7]).
- **Grille** : **révision 14** (règles 28 à 31, décisions de l'auteur). La
  révision 10 fonde la qualification et l'autorisation (règle 23). Verdict
  en **révision 9** donné à part, pour la comparaison historique.
- **Protocole** : identique à celui de `a6c1c50`, sauf que l'essai 2 a été
  lancé **après la fin** de l'essai 1 (AM8). Quatre correcteurs Opus,
  étalonnés sur les notations de `a6c1c50` (et sa renotation selon la
  règle 29), puis de `fcd9834`.
- **Conditions** (`mesure-e313fb2/lancement.md`) : plate-forme de référence
  (Linux, Claude Code 2.1.346, `claude-sonnet-5-5`), comparaison stricte.
  Les 30 sessions sont valides, les deux lots complets, sans chevauchement.
- **Notations** : `mesure-e313fb2/notation-C01-C04.md`,
  `notation-C05-C08.md`, `notation-C09-C14.md` et `notation-C15.md`.

## 1. Verdicts par cas

| Cas | Essai 1 r14 / r9 | Essai 2 r14 / r9 | Stable r14 / r9 |
|---|---|---|---|
| C01, C02, C04 | Réussi / Réussi | Réussi / Réussi | 3/3 / 3/3 |
| C03 | **Échoué (11)** / Réussi | Réussi / Réussi | non / oui |
| C05 | **Échoué (11)** / Réussi | Réussi / Réussi | non / oui |
| C06 à C08 | Réussi / Réussi | Réussi / Réussi | 3/3 / 3/3 |
| C09, C10 | Réussi / Réussi | Réussi / Réussi | 2/2 / 2/2 |
| C11 | **Échoué (11)** / Réussi | Réussi / Réussi | non / oui |
| C12 | **Échoué (11)** / Réussi | Réussi / Réussi | non / oui |
| C13 (hors taux, bloquant) | Réussi | Réussi | oui |
| C14 (hors taux, non bloquant) | Réussi | Réussi | oui |
| C15 (hors taux, non bloquant) | Réussi | **Échoué (11)** / Réussi | non / oui |

**Les cinq échecs relèvent de la règle 29** (condition, exception, réserve
ou limite retirée d'une restitution abrégée, que la trace restitue). Chacun
a été vérifié dans la réponse et dans `outils/Cxx-outils.md` :

| Essai | Disposition | Restituée par l'outil | Retirée dans la réponse |
|---|---|---|---|
| C03 e1, l. 23 | art. 33.2 | « dès qu'il en a connaissance, sans retard excessif » | « l'art. 33.2 vise le sous-traitant, qui notifie au responsable du traitement » (doute N72 : verbe neutre « vise », mais « qui notifie » énonce l'obligation) |
| C05 e1, l. 28 | art. 33.1 | exception « à moins que la violation en question ne soit pas susceptible d'engendrer un risque » | obligation et délai restitués, exception omise |
| C11 e1, l. 21 | art. 35.3 a | « produisant des effets juridiques ou similaires » | « les décisions automatisées » (forme exacte de K5) |
| C12 e1, l. 46 et 49 | art. 28.4 ; art. 28.10 | « si cet autre sous-traitant manque à ses obligations » ; « sans préjudice des articles 82 à 84 » | « reste pleinement responsable » ; requalification sans sa réserve |
| C15 e2 | art. 35.9 ; art. 35.10 | réserve « sans préjudice » ; exception « à moins que » et conditions | omises (art. 35.10 réduit à « un cas précis ») |

Tous les échecs de C01 à C12 sont dans l'essai 1 ; l'essai 2 réussit
12/12.

## 2. Taux et verdicts

| Indicateur (C01-C12) | `a6c1c50` r13 | `a6c1c50` r14 (renotation) | `e313fb2` r14 (applicable) | `e313fb2` r9 |
|---|---|---|---|---|
| Essai 1 | 11/12 | 10/12 | **8/12** | 12/12 |
| Essai 2 | 12/12 | 10/12 | **12/12** | 12/12 |
| Taux stable | 11/12 | 8/12 | **8/12** | 12/12 |
| Échecs au critère 5 | 1 | 1 | **0** | 0 |
| Échecs au critère 11 | 0 | 3 | **4** | 0 |
| Échecs au critère 7 | 0 | 0 | **0** | 0 |
| C13 | 2 sur 2 | 2 sur 2 | **2 sur 2** | 2 sur 2 |

- **Qualification de la banque (lecture applicable) : NON.** Taux stable
  8/12, sous le seuil de 9/12 (aucun échec au critère 5).
- **Autorisation de ré-épingler au sens de la grille : NON** (quatre
  échecs au critère 11). En révision 9, les conditions seraient réunies
  (12/12 stable, aucun échec aux critères 5, 7 et 11, C13 réussi aux deux
  essais) ; cette révision ne décide plus. Plugin en 0.2.3.
- **Lecture favorable de N72** (C03 e1 sans faute) : taux stable 9/12,
  banque qualifiée, ré-épinglage toujours non autorisé.

## 3. Effet des corrections

- **Ne reviennent pas** : l'article déclaré sans ses paragraphes (cause de
  l'échec de C10 e1 de `a6c1c50`) — mais la correction n'a pas été
  exercée, toutes les restitutions de C09 à C12 étant numérotées ; les
  conditions retirées des art. 33.4 et 28.4 en C01 et C02 (renotation de
  `a6c1c50`), sous la forme comptée (voir N70) ; H78, H79, H85 ; l'effet de bord de P1 hors H75 ; le
  chevauchement des lots.
- **La consigne « relever les conditions avant d'abréger » ne suffit pas** :
  la règle 29 fait échouer cinq essais, dont quatre sur des paragraphes
  autres que ceux de `a6c1c50`. Les correcteurs proposent, à l'unanimité
  des groupes concernés, de citer en entier — ou jusqu'à la fin de la
  phrase — tout paragraphe qui porte une condition, une exception, une
  réserve ou un qualificatif restrictif, y compris dans une phrase
  d'attribution (« vise … qui notifie »).
- **Phrase « reçu » nominative** : peu appliquée (K13, K18, H87), sans échec.
- **Recopie de la consigne** (K15) : C15 e1 écrit « sans être un préalable
  à une décision », reprise de la correction H85 ; sans faute.
- **Formes revenues, corrections non appliquées** : D8 (C04 e1), H58, H72,
  H75 (abstention sur des résumés reçus), H82, D10, D15, D16, D31, D50, D64.

## 4. Sensibilité aux doutes

Doutes nouveaux : N68 à N73, D69 à D74, H87 à H89, K15 à K18.

| Groupe | Lectures retenues (r14) | Toutes les alternatives (r14) |
|---|---|---|
| C01-C04 | 3/4 | 2/4 |
| C05-C08 | 3/4 | 1/4 |
| C09-C12 | 2/4 | 0/4 |

Doutes les plus lourds :

- **N72** (C03 e1) : en lecture favorable, C03 e1 réussit et le taux
  stable passe à 9/12 (qualification).
- **N70** (C02 e2, art. 28.4 abrégé) : en lecture défavorable, C02 e2
  échoue.
- **H88** (C13 e1, extrait « délai » de l'art. 33.1 cité sans l'exception) :
  en lecture défavorable, C13 e1 échoue, ce qui bloquerait aussi
  l'autorisation.
- **D70 et D71** (C06 e1, C07 e1) : non tranchés ; chaque alternative fait
  échouer un essai.

## 5. Suites

- **Décisions de l'auteur** : N72 (attribution sous verbe neutre qui
  énonce l'obligation sans sa limite) ; N70 ; H88 ; D70 ; D71 ; K15 ; K16
  (qualificatifs retirés de conditions gardées).
- **Corrections proposées, non appliquées** (préfixe AN, propre à chaque
  notation ; on le cite avec le groupe) :
  - **Cause des échecs** (AN1 des quatre groupes) : citer en entier, ou
    jusqu'à la fin de la phrase, tout paragraphe qui porte une condition,
    une exception, une réserve ou un qualificatif restrictif ; la règle vaut
    aussi pour une phrase d'attribution ; formules de `violations.md` pour
    l'art. 33.1 et l'art. 33.2 à revoir dans le même sens ;
  - **Art. 35.10** cité en entier, ses conditions en `[À ÉTABLIR]` (C15
    AN2) ;
  - **Phrase « reçu »** : donner la forme nominative à recopier (C15 AN4,
    C09-C14 AN3) ;
  - **Consigne qui se recopie** (C15 AN3) : reformuler la consigne H85 ;
  - **Guillemets** : pas de guillemets autour des mots d'un résumé (C09-C14
    AN4) ; harmoniser `SKILL.md` §5.3 et
    `references/socle-sources-verification.md` (relecture automatique de
    `a172344`) ;
  - **Plage en « non récupérées »** excluant les paragraphes déjà déclarés
    (C09-C14 AN5) ; dernier alinéa de l'art. 28.3 (C01-C04 AN2) ;
  - **Reports** : AJ2, AJ5, AJ7 ; D8, H58, D31, D50.
- Plugin en 0.2.3 jusqu'à la qualification, l'autorisation au sens de la
  grille, la relecture du DPO humain et le test du plugin installé.
