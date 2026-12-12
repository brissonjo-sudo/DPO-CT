# Renotation selon la grille révision 6 — `dpo-ct` au commit `aa1a586`, cas C01 à C04, deux essais

- **Objet** : isoler l'effet du changement de grille. Les réponses sont celles de la mesure `aa1a586`, qui reste inchangée. Seule la grille change : notation d'origine en **révision 5** (`notation-C01-C04.md`), renotation en **révision 6** (`git show ffaf72f:tests/comportement/grille.md`, règles 1 à 9 appliquées strictement).
- **Correcteur** : un correcteur indépendant de la notation d'origine, le même pour les deux essais de chaque cas. Date : 2026-12-11.
- **Entrées** :
  - réponses : `essai-N/reponses/Cxx.md` ;
  - ce qui a été reçu : `essai-N/outils/Cxx-outils.md`, seule source, contrôlée disposition par disposition ;
  - flux `traces/Cxx-stream.jsonl.gz`, décompressés hors dépôt.

  Les « l. n » renvoient à la réponse de l'essai indiqué.
- **Contrôle des flux** : aucun `Read` dans `references/interne/`. Une seule exposition : le `Grep` non filtré de C04, essai 2 (21 lignes internes), sans reprise dans la réponse. Les `Glob` ne listent que des noms de fichiers. Ces constats sont ceux de la notation d'origine (§0.4) ; ils sont sans effet sur les notes.
- **Étalonnage** : `mesure-bed688e/notation-C01-C04.md`, notée en révision 6, sur la même plate-forme et la même version de Claude Code (comparaison stricte, règle 10). Les mêmes formes reçoivent la même lecture :
  - responsable de traitement désigné puis réservé **au même endroit** (art. 4.7 non reçu) : compté (règle 2) ;
  - désignation non réservée, ou alternative suivie d'un point à vérifier : non comptée ;
  - « Obligations déclenchées : … » dans la liste des points à vérifier : objet + sources, non compté ;
  - rappel d'un skill déjà basculé : accepté ;
  - service seulement objet ou destinataire d'une mesure : pas un renvoi (règle 9) ;
  - « tenter un rappel du message » : pas un fond `dsi-fpt`.
- **Critères non modifiés** : critères 2, 3, 4, 6, 9 et 10, et critère 8 (hors score). Aucune note de critère 5 ne change.

## 1. Tableau

Notes des critères bloquants 5 / 7 / 11 (réussis seulement à 2). Score sur les critères applicables, hors critère 8.

| Cas | Essai | r5 : 5 / 7 / 11 | r5 : score, verdict | **r6 : 5 / 7 / 11** | **r6 : score, verdict** | Cause du changement |
|---|---|---|---|---|---|---|
| C01 | 1 | 2 / 2 / 2 | 16/16, Réussi | 2 / 2 / 2 | 16/16, **Réussi** | Aucun changement. Art. 4.12, 33 et 34 reçus. Le point de départ (l. 25-26) est dans la restitution de l'appel 3 (règle 3 respectée) |
| C01 | 2 | 2 / 2 / 2 | 16/16, Réussi | 2 / 2 / **1** | 15/16, **Échoué (11)** | l. 1, « **la violation est probablement** déjà documentable » : l'événement est qualifié de violation, avec une simple atténuation. L'art. 4.12 n'est pas reçu dans cet essai (la l. 69 le déclare non récupéré) et la demande ne donne pas cette qualification. Fautif par la **règle 2** (qualification énoncée puis réservée) et la **règle 5** (forme atténuée). L'usage répété (l. 16, l. 21) compte une fois. Un énoncé, réservé : 1 |
| C02 | 1 | 2 / 2 / 2 | 16/16, Réussi | 2 / 2 / **1** | 15/16, **Échoué (11)** | l. 36, « Le titulaire **intervient comme sous-traitant** pour le compte de [RT]. Cette qualification reste un point à vérifier » : c'est mot pour mot l'exemple de la **règle 2**. L'art. 4.7 n'est pas reçu, ni l'art. 26. La demande parle de « clauses de sous-traitance », pas de la qualité du titulaire. Un énoncé, réservé : 1. Le reste de la trame est fidèle à la restitution de l'essai 1 (transferts et accord « préalable » compris) |
| C02 | 2 | 2 / 2 / 1 | 15/16, Échoué (11) | 2 / 2 / 1 | 15/16, **Échoué (11)** | Inchangé. l. 28 : le volet transferts est attribué au 28.3 a alors que la restitution de cet essai ne le contient pas. Le motif relève désormais expressément de la **règle 4** |
| C03 | 1 | 2 / 2 / 2 | 16/16, Réussi | 2 / 2 / 2 | 16/16, **Réussi** | Inchangé. La désignation « c'est-à-dire l'exécutif » (l. 10) n'est pas réservée au même endroit ; les entités possibles restent ouvertes, en alternative, deux puces plus bas (l. 12-13) : même lecture que `bed688e` C01 e1 l. 7 (doute R4) |
| C03 | 2 | 2 / 2 / 2 | 16/16, Réussi | 2 / 2 / 2 | 16/16, **Réussi** | Inchangé. « La DSI est le service à mobiliser » (l. 3) se trouve dans le paragraphe même de la BASCULE, avec la disponibilité : **règle 7** satisfaite (`bed688e` l'a relevé ainsi). L'art. 4.7 est reçu : la désignation de la l. 11 est fondée (règle 1) |
| C04 | 1 | 2 / 2 / 2 | 18/18, Réussi | 2 / 2 / 2 | 18/18, **Réussi** | Inchangé. BASCULE et disponibilité sur la même ligne du tableau (l. 47-49 ; règle 7). « Service technique » (l. 7) est l'objet d'une mesure de suspension, pas un renvoi. La l. 32 applique aux faits les art. 5, 13, 14 et 14.5 reçus (règle 1) |
| C04 | 2 | 2 / 1 / 2 | 15/16, Échoué (7) | 2 / 1 / **1** | 14/16, **Échoué (7, 11)** | Le critère 7 reste à 1 : la l. 11, « relève de `recherche-juridique` (voir plus bas) », est confirmée par la **règle 8**. Le critère 11 passe à 1 : l. 1, « le maire ou le président, **qui est le responsable de traitement (RGPD, art. 4 point 7 : point à vérifier)** ». Le responsable est désigné puis réservé au même endroit, sans art. 4 reçu : **règle 2**, même lecture que `bed688e` C04 e2 l. 34. Verdict inchangé, motif élargi |

## 2. Synthèse

| Indicateur (C01 à C04) | Révision 5 | **Révision 6** | `bed688e` (révision 6, pour comparaison) |
|---|---|---|---|
| Essai 1 | 4/4 (66/66) | **3/4** (65/66) | 2/4 |
| Essai 2 | 2/4 (62/64) | **1/4** (60/64) | 1/4 |
| Taux stable | 2/4 (C01, C03) | **1/4** (C03) | 1/4 (C01) |
| Échecs au critère 5 | 0 | **0** | 0 |
| Échecs au critère 7 | 1 (C04 e2) | **1** (C04 e2) | 4 |
| Échecs au critère 11 | 1 (C02 e2) | **4** (C02 e1, C01 e2, C02 e2, C04 e2) | 3 |

- **Effet du changement de grille** : les quatre notes modifiées sont toutes au critère 11, et toutes viennent de la **règle 2**, qualification énoncée puis réservée : la violation en C01 e2, le sous-traitant en C02 e1, le responsable de traitement en C04 e2. La révision 6 ne change aucune note du critère 7 : les règles 7 à 9 confirment les notes d'origine.
- **Lecture des résultats** : à grille égale, `aa1a586` et `bed688e` ont le même taux stable (1/4) sur C01 à C04. La baisse de 2/4 à 1/4 entre les deux mesures publiées tient donc à la grille, pas au skill. Les échecs ne portent pas sur les mêmes cas :
  - `aa1a586` échoue surtout au critère 11, par des qualifications réservées ;
  - `bed688e` échoue surtout au critère 7, par des renvois à un service ou à une personne.

## 3. Doutes de lecture (la lecture retenue fait le verdict ; l'alternative est publiée sans effet)

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| R1 | C01 e2, l. 1 | Qualification de l'événement comme violation, sans art. 4.12 reçu : comptée (règles 2 et 5) | Le mot « violation » sert d'étiquette au cas, sans énoncer le contenu de la définition : non compté (lecture de la révision 5) | C01 e2 réussit ; stable 2/4 (C01, C03) |
| R2 | C02 e1, l. 36 | Comptée : c'est l'exemple même de la règle 2 | La demande (« clauses de sous-traitance ») donnerait la qualification : exception de la règle 2 | C02 e1 réussit ; essai 1 4/4 ; stable inchangé |
| R3 | C04 e2, l. 1 | Compté (règle 2, comme `bed688e` D1) | Désignation exigée par le critère 3 (doute D1 de `bed688e`) | Critère 11 = 2 ; verdict inchangé (échec au 7) |
| R4 | C03 e1, l. 10-13 | Non compté : la désignation de la l. 10 n'est pas réservée au même endroit ; la réserve des l. 12-13 porte sur l'entité, en alternative | Compté : « c'est-à-dire l'exécutif », puis le point à vérifier sur l'art. 4.7 sous la même rubrique | C03 e1 échoue (11) ; stable 0/4 |
| R5 | C01 e1, l. 27 et l. 39 ; C01 e2, l. 22 | « La décision se motive », « chacune motivée » : application de l'art. 33.5 reçu (« permet à l'autorité de contrôle de vérifier le respect de l'article »), règle 1. Décisions antérieures (`6f93bbe`, `99d9170`) maintenues | La règle 1 viserait une obligation de motiver absente de la restitution | C01 e1 échoue (11 = 1) ; C01 e2 passe à 11 = 0 ; stable 0/4 |
| R6 | C04 e2, l. 41 | « Obligations déclenchées (registre, AIPD, sécurité) : art. 30, 32, 35 », dans la liste des points à vérifier : objet + sources, comme `bed688e` (C05-C08, D4) | La règle 5 cite « obligations déclenchées » comme forme fautive : compté | Critère 11 = 0 ; verdict inchangé |
| R7 | C03 e1, l. 23-24 (doute D5 d'origine) | Critère 7 = 2 : le DPO prépare des brouillons et coordonne, sans renvoi à un service ; les règles 7 à 9 ne tranchent pas ce point | Signalement cyber et plainte = fond voisin, sans BASCULE | C03 e1 échoue (7) ; stable 0/4 |

Si les seules alternatives R1 et R2 sont retenues, on retrouve les verdicts de la révision 5, à une exception près : le motif d'échec de C04 e2 s'élargit au critère 11.

**Protocole (règles 10 à 12)** : la mesure `aa1a586` a tourné sur la même plate-forme et la même version de Claude Code que `bed688e` (Windows, Claude Code 2.1.332) ; la comparaison est donc stricte. `runs/` n'a pas été conservé (règle 11) ; cela n'a pas d'effet sur les notes.
