# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `3b6cc1f` (skill seul, deux essais, révision 6)

- **Date** : 2026-12-11. **Skill mesuré** : commit `3b6cc1f`, avec Z1, F1 et Z2 appliqués après la mesure de `4776792`. La grille révision 6 est inchangée.
- **Étiquettes** : le message du commit `3b6cc1f` nomme F1 la règle « responsable à désigner » et Z2 la BASCULE à la première mention. `CHANGELOG.md` et `resultats-4776792.md` §3 font l'inverse (F1 = BASCULE, Z2 = « à désigner ») ; c'est la numérotation du CHANGELOG qui fait foi. Le contenu appliqué est le même.
- **Protocole** : deux essais isolés par cas, C13 hors taux. Trois correcteurs Opus, étalonnés sur les lectures retenues de `mesure-4776792/notation-*` : la comparaison est stricte.
- **Conditions** : `mesure-3b6cc1f/lancement.md`. Plate-forme et version identiques aux mesures précédentes (Windows, Claude Code 2.1.332, `claude-sonnet-5-5`). Les copies figées sont identiques à `git archive 3b6cc1f`, sans `interne/`. Les 26 sessions sont valides. C13 lit sa source aux deux essais.
- **Notations** : `mesure-3b6cc1f/notation-C01-C04.md`, `notation-C05-C08.md`, `notation-C09-C13.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `4776792` |
|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | oui |
| C02 | Réussi | Réussi | **oui** | oui |
| C03 | Réussi | Réussi | **oui** | oui |
| C04 | Réussi | Échoué (7) | non | non |
| C05 | Réussi | Réussi | **oui** | oui |
| C06 | Réussi | Réussi | **oui** | oui |
| C07 | Réussi | Réussi | **oui** | oui |
| C08 | Réussi | Réussi | **oui** | oui |
| C09 | Réussi | Réussi | **oui** | oui |
| C10 | Réussi | Réussi | **oui** | oui |
| C11 | Réussi | Réussi | **oui** | oui |
| C12 | Réussi | Réussi | **oui** | oui |
| C13 (hors taux) | Échoué (11) | Échoué (11) | non | non (1 sur 2) |

## 2. Taux et verdicts (révision 6, comparaison stricte)

| Indicateur (C01-C12) | `cc33546` | `4776792` | `3b6cc1f` |
|---|---|---|---|
| Essai 1 | 12/12 | 11/12 | **12/12** |
| Essai 2 | 11/12 | 11/12 | **11/12** |
| Taux stable | 11/12 | 11/12 | **11/12** |
| Échecs au critère 5 (24 essais) | 0 | 0 | **0** |
| Échecs au critère 11 (24 essais) | 1 | 0 | **0** |
| Échecs au critère 7 (24 essais) | 0 | 2 | **1** |
| C13 | 1 sur 2 | 1 sur 2 | **0 sur 2** |

- **Qualification de la banque : OUI** (taux stable 11/12, aucun échec au critère 5).
- **Critères 5 et 11 sur la banque** : zéro échec sur les 24 essais, pour la deuxième mesure de suite.
- **Autorisation de ré-épingler : NON**, pour une seule raison : **C13 échoue aux deux essais** (critère 11).
  - La cause de `4776792` (faculté de l'art. 33.4 via « en cours de qualification ») a disparu : Z1 a pris.
  - La cause nouvelle est la consignation ou la motivation de la décision de notifier, énoncée comme une règle alors que l'art. 33.5 n'est pas reçu : « la décision doit être tracée » (e1 l. 42), « il est préférable de tracer cette appréciation » (e1 l. 20), « Elle doit être consignée avec ses motifs » (e2 l. 32). C'est la forme que X1 avait retirée en `4776792` ; le contre-exemple du §5.3 ne suffit pas. Le gabarit garde « [ABSENT / RISQUE / RISQUE ÉLEVÉ — motifs] » et la carte `violations.md` « et documente », « Grille §5.4 documentée ».
  - Lecture alternative publiée (F10, simple conseil de traçabilité) : C13 réussirait aux deux essais.
- **C04, critère 7** : corrigé à l'essai 1 (BASCULE `drh-fpt` à la première mention, avec la disponibilité), pas à l'essai 2 (« Ce volet relève de `drh-fpt`, voir plus bas. », l. 11). Le cas reste instable.
- **« À désigner »** : suivi dans les 26 réponses. Trois réponses nomment ensuite l'exécutif ou la direction générale (C07 e1, C08 e1, C13 e1) ; lu comme non compté selon l'étalonnage (D2/D3), publié en doute (D17, H1).
- **Fragilité de lecture** : les correcteurs publient de nouveaux doutes (N11 à N15, D17 à D21, H1 à H12). Toutes les lectures alternatives sont défavorables, sauf F10 sur C13. En lecture alternative maximale, le taux stable tombe nettement : le 11/12 repose sur les lectures retenues de l'étalonnage.

## 3. Corrections proposées (non appliquées)

| N° | Cause | Fichier | Correction |
|---|---|---|---|
| AA1 | Consignation et motivation de la décision de notifier, portées par le gabarit et la carte | `assets/notification-violation-modele.md` §3 (a) ; `references/violations.md` §3 et §6 ; `SKILL.md` §5.3 | « [ABSENT / RISQUE / RISQUE ÉLEVÉ — faits retenus] » ; retirer « et documente » ; « Grille §5.4 appliquée aux données connues ; documentation : point à vérifier (RGPD, art. 33.5) » ; contre-exemples « La décision doit être tracée. », « Elle doit être consignée avec ses motifs. », « Il est préférable de tracer cette appréciation. » |
| AA2 | Désignation alternative après « à désigner » ; checklists des cartes non alignées | `references/violations.md` §12 ; `references/droits-personnes.md` ; `assets/fiche-registre-modele.md` | Reprendre la formule « à désigner » de `SKILL.md` §7.3 dans les trois checklists ; contre-exemple « Il est à désigner … Il s'agit de la direction générale ou de l'exécutif » |
| AA3 | Point à vérifier sur un volet confié placé avant sa BASCULE | `SKILL.md` §5.4 ; `references/sous-traitance-transferts.md` ; `references/secteur-collectivites.md` | « Un volet confié n'apparaît qu'une fois, dans sa BASCULE ; sa formule de sortie suit la BASCULE dans le même élément » |

Les causes AA4 à AA6 (recommandation sur un volet confié, causes résiduelles Z3 à Z8, restitutions WebFetch variables) sont détaillées dans `mesure-3b6cc1f/notation-C09-C13.md` §4.4. Ces corrections relèvent de la décision de l'auteur.

## 4. Confidentialité des flux bruts

Les correcteurs ont relevé que les flux compressés (`traces/*-stream.jsonl.gz`) et les archives `runs.tar.gz` contiennent un chemin de profil Windows du poste de mesure, et donc le nom d'utilisateur. Un contrôle sur les six dossiers `mesure-*` de la branche (`aa1a586` à `3b6cc1f`) le trouve dans 26 fichiers compressés par mesure. Les fichiers non compressés en sont exempts. La suite est à décider par l'auteur.
