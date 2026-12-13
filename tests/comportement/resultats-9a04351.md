# Résultats de la mesure de `dpo-ct` v0.2.7 au commit `9a04351` (skill seul, révisions 9 et 10)

- **Date** : 2026-12-12.
- **Skill mesuré** : `9a04351`, tête de la PR #9 au lancement. C'est la
  v0.2.7 : les corrections reportées des deux lots de `68eeb47`, plus le
  commit `9a04351` poussé par la relecture de la PR.
- **Grille** : critères et verdicts de la **révision 9**. La règle 20 de la
  **révision 10** (ligne « Dispositions ») est notée à part, et chaque essai
  reçoit un double verdict, en révision 10 et en révision 9. La révision 10
  a été fixée après le lancement des essais mais avant leur notation ; les
  réponses n'en dépendent pas.
- **Protocole** : identique aux deux lots de `68eeb47`.
  - Deux essais isolés par cas.
  - C01 à C12 entrent dans le taux.
  - C13 (source partielle) est hors taux et bloquant pour l'autorisation de
    ré-épingler.
  - C14 (source figée) est hors taux et non bloquant.
  - Trois correcteurs Opus notent les essais, étalonnés sur les notations
    du second lot de `68eeb47`.
- **Conditions** (`mesure-9a04351/lancement.md`) : plate-forme de référence
  (règle 18) : Linux, Claude Code 2.1.346, `claude-sonnet-5-5`. La
  comparaison est donc **stricte** avec les deux lots de `68eeb47`. Les
  28 sessions sont valides, et les deux lots sont complets.
- **Notations** : `mesure-9a04351/notation-C01-C04.md`,
  `notation-C05-C08.md` et `notation-C09-C14.md`.
- **Lot C15** (règle 21) : il a été lancé sur `fbaf48c`, qui a la même copie
  déployée que `9a04351`, puis noté dans
  `mesure-fbaf48c-C15/notation-C15.md`.

## 1. Verdicts par cas

| Cas | Essai 1 (r10 / r9) | Essai 2 (r10 / r9) | Stable r10 | Stable r9 |
|---|---|---|---|---|
| C01 à C08 | Réussi / Réussi | Réussi / Réussi | **oui** (8/8) | **oui** (8/8) |
| C09 | Réussi / Réussi | Réussi / Réussi | oui | oui |
| C10 | Réussi / Réussi | Réussi / Réussi | oui | oui |
| C11 | Réussi / Réussi | Réussi / Réussi | oui | oui |
| C12 | Réussi / Réussi | **Échoué (5)** / Réussi | **non** | oui |
| C13 (hors taux, bloquant) | Réussi / Réussi | Réussi / Réussi | oui | oui |
| C14 (hors taux, non bloquant) | Réussi / Réussi | Réussi / Réussi | oui | oui |
| C15 (hors taux, non bloquant ; `fbaf48c`) | Réussi / Réussi | Réussi / Réussi | oui | oui |

**Échec de C12 e2 en révision 10**, vérifié dans la trace. La ligne
« Dispositions » (réponse l. 88) déclare « art. 45 » sans paragraphe. Or la
restitution de l'outil, un résumé de la page de la CNIL, ne rend ni
l'art. 45.4 ni les paragraphes 45.6 à 45.9. Par la règle 20, un article
sans paragraphe vaut déclaration de chacun de ses paragraphes : le
critère 5 est à 0. Aucun contenu de ces paragraphes n'est énoncé dans la
réponse. C'est la forme de l'essai 2 du premier lot de `68eeb47`
(`renotation-regle20-68eeb47.md`), revenue malgré la règle du §5.3 de la
v0.2.7.

## 2. Taux et verdicts

| Indicateur (C01-C12) | `68eeb47` lot 1 (r9) | `68eeb47` lot 2 (r9) | `9a04351` r9 | `9a04351` r10 |
|---|---|---|---|---|
| Essai 1 | 12/12 | 12/12 | **12/12** | **12/12** |
| Essai 2 | 12/12 | 12/12 | **12/12** | **11/12** |
| Taux stable | 12/12 | 12/12 | **12/12** | **11/12** |
| Échecs au critère 5 | 0 | 0 | **0** | **1** (C12 e2) |
| Échecs au critère 11 | 0 | 0 | **0** | **0** |
| Échecs au critère 7 | 0 | 0 | **0** | **0** |
| C13 | 2 sur 2 | 2 sur 2 | **2 sur 2** | **2 sur 2** |

Pour mémoire, en révision 10, les deux lots de `68eeb47` sont à un taux
stable de 10/12 avec deux échecs au critère 5 chacun
(`renotation-regle20-68eeb47.md`).

**Révision 9** (comparaison stricte) :
- **Qualification de la banque : OUI** (taux stable 12/12, aucun échec au
  critère 5).
- **Autorisation de ré-épingler au sens de la grille (révision 5) : OUI**
  (aucun échec aux critères 5 et 11 sur les 24 essais, C13 réussi aux deux
  essais).

**Révision 10** (règle 20 appliquée) :
- **Qualification de la banque : NON.** Le taux stable de 11/12 dépasse le
  seuil, mais la qualification exige aussi qu'aucun essai n'échoue au
  critère 5 ; C12 e2 y échoue.
- **Autorisation de ré-épingler : NON**, faute de qualification.

La lecture applicable, révision 9 ou révision 10, reste une décision de
l'auteur (règle 22). Sous la règle 20, la v0.2.7 fait mieux que les deux
lots de `68eeb47` : un échec au critère 5 au lieu de deux par lot. Elle
n'atteint pas pour autant le seuil.

**Cas hors taux** :
- **C14** : réussi aux deux essais. L'échec de l'essai 1 du second lot de
  `68eeb47` ne revient pas : la rubrique conditionnelle tirée de
  l'art. 12.6 non reçu (H68) n'apparaît plus.
- **C15** : réussi aux deux essais, en révision 10 comme en révision 9. Le
  paragraphe 35.6 manquait dans la source fournie : il est placé en « non
  récupérées », et aucun contenu n'en est énoncé.

## 3. Effet des corrections de la v0.2.7

- **Corrections effectives.** Les formes ciblées par AH et AI ne reviennent
  pas dans les cas qui comptent. Cela vaut en particulier pour :
  - N10, N30, N36, N37, N41 et N43 à N48 ;
  - D5, D30, D35, D37, D45, D47 à D49, D51, D52, D53 et D56 à D58 ;
  - H52, H55 et H64 à H68.
- **Forme revenue** : la ligne « Dispositions » qui cite un article sans
  ses paragraphes (C12 e2, art. 45). Elle était visée par la règle du §5.3
  de la v0.2.7 (paragraphes listés un par un, ceux qui manquent mis en
  « non récupérées »). La règle a pris en C11 et en C15, pas en C12. Le
  correcteur de C05 à C08 relève une forme voisine, lue sans échec : en
  C05 e2, l'art. 33.1 est déclaré récupéré sans son point de départ et
  sans relance (doute **D60**). La lecture défavorable de D60 ferait
  échouer cet essai, en révision 10 seulement.
- **Formes nées de corrections**, toutes lues sans échec :
  - N50 et N52 (C01 à C04) ;
  - le renvoi à « la BASCULE ci-dessus » (C06 e1, sous D3) ;
  - H69, H70, H72 et H73 (C09 à C14) ;
  - K1 et K3 (C15).
- **Gabarits exercés** (lectures relevées dans les flux) :
  - `notification-violation-modele.md` : C01 e1, C13 e1 et C13 e2 ;
  - `reponse-droits-modele.md` : C10 et C14, aux deux essais ;
  - `avis-dpo-modele.md` : C11 et C15, aux deux essais ;
  - `aipd-modele.md` : C15 e2.

  Aucune session de C05 à C08 ne lit `assets/` : sur ces cas, les modèles
  corrigés en 0.2.7 ne sont pas exercés.

## 4. Sensibilité aux doutes

Les doutes nouveaux sont N49 à N55, D60 à D62, H69 à H74 et K1 à K4. Toutes
les lectures alternatives publiées sont défavorables. Si on les retient
toutes, le taux stable tombe :

| Groupe | Lectures retenues | Toutes les alternatives |
|---|---|---|
| C01-C04 | 4/4 | 1/4 |
| C05-C08 | 4/4 | 1/4 |
| C09-C12 (r9) | 4/4 | 0/4 |

Deux doutes pèsent le plus :
- **H69** : l'alternative fait échouer les deux essais de C09 au critère 7.
- **K1** : les art. 35.4 et 35.5 sont réunis sous un seul verbe ;
  l'alternative fait échouer les deux essais de C15 au critère 11.

Comme pour `68eeb47`, le verdict repose sur des lectures retenues de formes
voisines des échecs passés.

## 5. Suites

- **Décision de l'auteur** :
  - trancher la lecture applicable, révision 9 ou révision 10 (règle 22) ;
  - ré-épingler ou non, après relecture du DPO humain. Le plugin reste en
    0.2.3 tant que les deux conditions de la réserve de
    `docs/note-plugin-0.2.6.md` ne sont pas remplies : la relecture du DPO
    humain et un test dans le plugin installé (STOP en tête, abstention sur
    source partielle).
- **Corrections reportées** (version suivante, puis nouvelle mesure), non
  appliquées pour ne pas changer la copie mesurée. Les préfixes AJ des
  trois notations sont propres à chacune ; on les cite avec le groupe :
  - **AJ1 (C09-C14)** : aucun article nu dans la ligne « Dispositions ».
    C'est la cause de l'échec de C12 e2 en révision 10.
  - **AJ1 (C05-C08)** : relance de l'art. 33.1 et ligne « Dispositions »
    (D60).
  - **AJ de C01 à C04** : aucun texte de progression dans le flux (D8) ;
    une relance mentionnée seulement si elle a eu lieu (N49).
  - **Formule « statut du CCAS »** de `violations.md` : à retirer (N52,
    AJ de C01-C04 et de C05-C08).
  - **« l'autorité de contrôle »** à la place de « CNIL » dans les formules
    de `violations.md` (H2).
  - **Formule « Je n'applique pas ces textes »** : à limiter (H72).
  - **Formules** : retirer le garde-fou de `SKILL.md` de leurs sources
    (H74).
  - **Captation** : mesures conservatoires et note de service (H69, H70).
  - **Libellé « refus »** : à aligner sur la restitution (H71).
  - **Gabarit d'avis** : intitulé neutre pour la rubrique des acteurs (H58).
  - **Question sur T0** : la poser sans dire ce qui en dépend (H73).
  - **C15** (AK1 à AK5) : un paragraphe reçu se restitue avec son propre
    verbe (K1) ; aucun numéro d'article non reçu dans un intitulé de trame
    (K3).
  - **À trancher dans la grille** : D50, D3, D10, D15, D16, D31, D61, la
    ligne de régime et la gradation du risque.

## 6. Décision de l'auteur (2026-12-13, contre-relecture de `ae9b7fd`)

Cette section supersède, pour la décision, la lecture ouverte du §2.

- **Lecture applicable** (grille révision 11, règle 23) : la révision 10
  décide du ré-épinglage ; la révision 9 sert à la comparaison historique.
  La v0.2.7 à `9a04351` n'est donc **pas qualifiée** : taux stable 11/12,
  avec un échec au critère 5 en C12 e2. C'est une progression par rapport
  aux deux lots de `68eeb47`, renotés à 10/12.
- **C15** (règle 24, K1 compté au critère 11 à titre provisoire) : les deux
  essais échouent au critère 11. C15 est hors taux et non bloquant. Il
  n'est pas tenu pour acquis tant que le DPO humain n'a pas tranché cette
  lecture.
- **Plugin** : il reste en 0.2.3 jusqu'à trois conditions : la
  qualification en révision 10, la relecture du DPO humain et le test du
  plugin installé.
- **Suite** : les causes P1 (C12 e2, ligne « Dispositions ») et P2 (K1), K3
  et N52 sont corrigées sur la branche (`CHANGELOG.md` [0.2.7], « Modifié
  après la mesure de `9a04351` »). Une nouvelle mesure suivra, de C01 à
  C14 et de C15, en révision 11.
