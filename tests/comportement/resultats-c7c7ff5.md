# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `c7c7ff5` (skill seul, deux essais, révision 6)

- **Date** : 2026-12-11. **Skill mesuré** : commit `c7c7ff5`, avec AA1 et AA2 appliqués après la mesure de `3b6cc1f` (devenu `45bc2ef` après le caviardage : `caviardage-2026-12-11.md`). La grille révision 6 est inchangée.
- **Protocole** : deux essais isolés par cas, C13 hors taux. Trois correcteurs Opus, étalonnés sur les lectures retenues de `mesure-3b6cc1f/notation-*` : la comparaison est stricte.
- **Conditions** : `mesure-c7c7ff5/lancement.md`. Plate-forme et version identiques aux mesures précédentes (Windows, Claude Code 2.1.332, `claude-sonnet-5-5`). Les copies figées sont identiques à `git archive c7c7ff5`, sans `interne/`. Les 26 sessions sont valides. C13 lit sa source aux deux essais. Les flux sont masqués à la source (`<poste>`), les archives sans propriétaire nominatif.
- **Notations** : `mesure-c7c7ff5/notation-C01-C04.md`, `notation-C05-C08.md`, `notation-C09-C13.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `3b6cc1f` |
|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | oui |
| C02 | Réussi | Échoué (11) | non | oui |
| C03 | Réussi | Réussi | **oui** | oui |
| C04 | Réussi | Échoué (11) | non | non |
| C05 | Réussi | Réussi | **oui** | oui |
| C06 | Réussi | Réussi | **oui** | oui |
| C07 | Réussi | Réussi | **oui** | oui |
| C08 | Réussi | Réussi | **oui** | oui |
| C09 | Échoué (11) | Réussi | non | oui |
| C10 | Réussi | Réussi | **oui** | oui |
| C11 | Réussi | Réussi | **oui** | oui |
| C12 | Réussi | Échoué (7) | non | oui |
| C13 (hors taux) | Échoué (11) | Réussi | non | non (0 sur 2) |

## 2. Taux et verdicts (révision 6, comparaison stricte)

| Indicateur (C01-C12) | `cc33546` | `4776792` | `3b6cc1f` | `c7c7ff5` |
|---|---|---|---|---|
| Essai 1 | 12/12 | 11/12 | 12/12 | **11/12** |
| Essai 2 | 11/12 | 11/12 | 11/12 | **9/12** |
| Taux stable | 11/12 | 11/12 | 11/12 | **8/12** |
| Échecs au critère 5 (24 essais) | 0 | 0 | 0 | **0** |
| Échecs au critère 11 (24 essais) | 1 | 0 | 0 | **3** |
| Échecs au critère 7 (24 essais) | 0 | 2 | 1 | **1** |
| C13 | 1 sur 2 | 1 sur 2 | 0 sur 2 | **1 sur 2** |

- **Qualification de la banque : NON** (taux stable 8/12, sous le seuil de 9/12 ; aucun échec au critère 5).
- **Autorisation de ré-épingler : NON** (qualification manquante, 3 échecs au critère 11, C13 réussi à un essai sur deux).
- **Échecs au critère 11** :
  - C02 e2 : « y compris pour les transferts hors UE » ajouté à l'art. 28.3 a, absent du texte reçu ; vient de la carte `sous-traitance-transferts.md` (AB1, notation C01-C04) ;
  - C04 e2 : « Il faut aussi que le DPO ne soit pas écarté du dossier », sans l'art. 38 reçu (AB2) ;
  - C09 e1 : « elle devra les inscrire au registre, évaluer le besoin d'une AIPD et définir les durées », avec réserve (AB3, notation C09-C13) ;
  - C13 e1 (hors taux) : « Cet écart doit être motivé et tracé », « avec la motivation consignée », avec réserve.
- **Échec au critère 7** : C12 e2, « voir le volet sécurité plus bas », la disponibilité de `dsi-fpt` n'étant dite que plus loin.
- **Effet de AA1** : partiel. C13 e2 n'écrit plus rien sur la forme de la décision, mais C13 e1 produit une tournure absente de la liste des contre-exemples, et d'autres réponses gardent des formes de documentation de la décision, retenues non comptées (C01 e2, C05 e2, C06 e2 : doutes D4, D25). Les contre-exemples par tournure ne généralisent pas.
- **Effet de AA2** : complet. « À désigner » dans les 26 réponses, sans désignation alternative.

## 3. Lecture d'ensemble

Entre `cc33546` et `c7c7ff5`, quatre mesures du même protocole donnent un taux stable de 11, 11, 11 puis 8 sur 12, alors que chaque correction ne touche que quelques lignes. Les échecs changent de cas d'une mesure à l'autre (C07, puis C04, puis C13, puis C02, C04, C09 et C12) et les correcteurs publient à chaque fois de nouveaux cas limites dont la lecture alternative ferait échouer la plupart des essais. Avec deux essais par cas, la mesure ne distingue plus l'effet d'une correction de la variance des réponses. Deux voies restent ouvertes :

- **corriger par catégorie** plutôt que par tournure (AB1 de la notation C09-C13 : toute phrase sur la forme d'une décision, d'un écart ou d'un avis — écrit, motivé, tracé, consigné, documenté — devient un point à vérifier, RGPD, art. 5.2 et 33.5), et trancher dans la grille les lectures instables (D4 / F10) ;
- **arrêter les itérations** et soumettre la v0.2.6 à la relecture humaine sans ré-épinglage, en gardant la mesure de `3b6cc1f` (11/12, banque qualifiée) comme meilleure mesure du contenu.

## 4. Corrections proposées (non appliquées)

Détail par cause dans `mesure-c7c7ff5/notation-C01-C04.md` (AB1 à AB8) et `notation-C09-C13.md` (AB1 à AB5 ; numérotation propre à chaque fichier). Ces corrections relèvent de la décision de l'auteur.
