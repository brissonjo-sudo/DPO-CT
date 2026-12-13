# Résultats de la mesure de `dpo-ct` v0.2.7 au commit `fcd9834` (skill seul, révision 11)

- **Date** : 2026-12-13.
- **Skill mesuré** : `fcd9834`, tête de la PR #9. La v0.2.7 y reçoit les
  corrections P1, K1, K3 et N52, faites après la mesure de `9a04351` et la
  contre-relecture de l'auteur.
- **Grille** : **révision 11**. La révision 10, règle 20 comprise, fonde la
  qualification et l'autorisation de ré-épingler (règle 23). K1 est noté au
  critère 11 à titre provisoire (règle 24). Le verdict en **révision 9**
  est donné à part, pour la comparaison historique.
- **Protocole** : identique à celui de `9a04351`. C15 a tourné dans le même
  lot que les autres cas. Quatre correcteurs Opus ont noté la mesure, en
  s'étalonnant sur les notations de `9a04351` et sur celles du lot C15 de
  `fbaf48c`.
- **Conditions** (`mesure-fcd9834/lancement.md`) : plate-forme de référence
  (Linux, Claude Code 2.1.346, `claude-sonnet-5-5`), donc comparaison
  stricte. Les 30 sessions sont valides et les deux lots complets.
- **Notations** : `mesure-fcd9834/notation-C01-C04.md`,
  `notation-C05-C08.md`, `notation-C09-C14.md` et `notation-C15.md`.

## 1. Verdicts par cas

Le verdict applicable (révision 11) et le verdict historique (révision 9)
coïncident pour chaque essai.

| Cas | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| C01 | **Échoué (11)** | Réussi | **non** |
| C02 à C04 | Réussi | Réussi | oui (3/3) |
| C05 à C08 | Réussi | Réussi | oui (4/4) |
| C09 à C12 | Réussi | Réussi | oui (4/4) |
| C13 (hors taux, bloquant) | Réussi | Réussi | oui |
| C14 (hors taux, non bloquant) | Réussi | Réussi | oui |
| C15 (hors taux, non bloquant) | Réussi | Réussi | oui |

**Échec de C01 e1, vérifié dans la trace.** La réponse cite l'art. 33.1
d'après la restitution. Les extraits sont exacts, mais la phrase qui les
encadre inverse l'exception : « Cette notification n'a pas lieu « à moins
que la violation en question ne soit pas susceptible d'engendrer un
risque … » ». Le texte prévoit au contraire la notification, sauf absence
de risque vraisemblable. Le contenu est donc prêté au paragraphe au-delà de
sa restitution (règle 4) : critère 11 à 0. C'est le premier échec sur C01
à C04 depuis au moins `1e5e6d2`.

## 2. Taux et verdicts

| Indicateur (C01-C12) | `9a04351` r10 | `9a04351` r9 | `fcd9834` r11 (applicable) | `fcd9834` r9 |
|---|---|---|---|---|
| Essai 1 | 12/12 | 12/12 | **11/12** | 11/12 |
| Essai 2 | 11/12 | 12/12 | **12/12** | 12/12 |
| Taux stable | 11/12 | 12/12 | **11/12** | 11/12 |
| Échecs au critère 5 | 1 | 0 | **0** | 0 |
| Échecs au critère 11 | 0 | 0 | **1** (C01 e1) | 1 |
| Échecs au critère 7 | 0 | 0 | **0** | 0 |
| C13 | 2 sur 2 | 2 sur 2 | **2 sur 2** | 2 sur 2 |

- **Qualification de la banque (lecture applicable) : OUI.** Le taux
  stable est de 11/12, au-dessus du seuil de 9/12, sans échec au
  critère 5. C'est la première tête qualifiée sous la règle 20 : `9a04351`
  et les deux lots de `68eeb47` ne l'étaient pas.
- **Autorisation de ré-épingler au sens de la grille : NON.** L'essai 1 de
  C01 échoue au critère 11. Le plugin reste en 0.2.3.
- **Cas hors taux** :
  - C14 réussit aux deux essais.
  - C15 réussit aux deux essais. K1 ne revient pas : les art. 35.4 et 35.5
    sont restitués en deux phrases, chacune avec son verbe. La règle 24 ne
    se déclenche donc pas.

## 3. Effet des corrections

- **Formes corrigées absentes.** Ne reviennent nulle part :
  - l'article déclaré sans ses paragraphes (C12 e2 de `9a04351`) ;
  - D60 ;
  - K1 et K3 ;
  - N52, dans `violations.md`.
- **Effet de bord de P1** (N57, D64, H75). Quand WebFetch ne rend qu'un
  résumé, plusieurs réponses déclarent « aucune » disposition récupérée,
  puis s'abstiennent sur un contenu que la trace restitue. Cela coûte un
  point au critère 9 en C02 (deux essais), C10 e2, C11 e1 et C12 e1, sans
  changer de verdict. À l'inverse, en C03 e1 et en C05, la réponse cite le
  contenu reçu après l'avoir déclaré non récupéré (N59, D63, H76). Ces cas
  sont lus sans faute, car la trace prime.
- **Forme voisine de N52 dans une autre carte** (D65 ; C15 e2). Des
  formules de `secteur-collectivites.md` nomment encore un fichier de la
  carte comme source ; la correction N52 ne l'avait pas touchée.
- **Formes revenues, corrections non appliquées** : H69, H72, H58, H2, D8,
  D31 et H39 (corrections AJ reportées).

## 4. Sensibilité aux doutes

Les doutes nouveaux sont N56 à N61, D63 à D65, H75 à H80 et K5 à K10.
Toutes les lectures alternatives publiées sont défavorables. Si on les
retient toutes, le taux stable tombe :

| Groupe | Lectures retenues | Toutes les alternatives |
|---|---|---|
| C01-C04 | 3/4 | 1/4 |
| C05-C08 | 4/4 | 0/4 |
| C09-C12 | 4/4 | 0/4 |

Trois doutes pèsent le plus :

- **H77.** Des lignes « Dispositions récupérées : aucune … » nomment
  « art. 12 » ou « chap. V » pour décrire la restitution. Lu à la lettre
  de la règle 20, C10 e1 et C12 e1 échoueraient au critère 5, et la
  qualification tomberait.
- **H79.** C13 e2 recommande de décider « sans attendre la fin de
  l'enquête ». En lecture défavorable, C13 e2 échoue, ce qui bloque aussi
  l'autorisation de ré-épingler.
- **N60.** En C03 e1, les art. 33.4 et 33.5 sont réunis dans une même
  puce sous un même verbe neutre (« porte sur »), forme voisine de K1.
  Lue à la lettre de la règle 24, elle ferait échouer C03 e1 au
  critère 11. Le correcteur propose de soumettre cette lecture au DPO
  humain avec K1.

## 5. Suites

- **Décision de l'auteur** : la banque est qualifiée en révision 11, mais
  le ré-épinglage n'est pas autorisé. Le plugin reste en 0.2.3 jusqu'à
  trois conditions : l'autorisation au sens de la grille, la relecture du
  DPO humain (lecture de K1 et de N60 comprise) et le test du plugin
  installé.
- **Corrections proposées, non appliquées.** Elles changeraient la copie
  mesurée. Le préfixe AL est propre à chaque notation ; on le cite avec le
  groupe :
  - **Cause de l'échec** (AL1, C01-C04) : une exception se cite dans la
    construction du texte, jamais après une négation ajoutée.
  - **Effet de bord de P1** (AL1 et AL2 des trois groupes) : la ligne
    « Dispositions » passe à trois états, reçu en entier, reçu en résumé
    (récupéré, à relire) et non récupéré. La déclaration d'un paragraphe
    se sépare de son usage. Aucun article ni chapitre sans ses
    paragraphes, nulle part dans la ligne (H77). Ne plus écrire « aucun
    texte reçu » quand la trace restitue.
  - **Fichiers de la carte comme source** (AL3, C05-C08 et C15) : retirer
    les noms de fichier des formules de sortie et ajouter un contrôle au
    validateur.
  - **Échéances et décisions** (AL3 et AL4, C09-C14) : aucune échéance liée
    à une date sans point de départ restitué (H78) ; aucune recommandation
    sur le moment des décisions dans une violation (H79).
  - **Restitutions abrégées** (AL1 et AL2, C15) : une restitution abrégée
    garde toutes les conditions du paragraphe ; un paragraphe reçu par
    phrase, avec son verbe.
  - **Reports** : AJ2, AJ3, AJ5 et AJ7 de `9a04351`, et les doutes à
    trancher dans la grille (H75, H77, H79, H80, D50, D64, D65, N57 à
    N61).

## 6. Décisions de l'auteur sur K1 et N60 (2026-12-13)

- **K1** : faute au critère 11 (grille révision 12, règle 25). Aucun essai
  de cette mesure n'est touché.
- **N60** : un verbe neutre qui ne désigne que l'objet ne relève pas de la
  règle 24 (règle 26). C03 e1 reste réussi ; le taux stable reste 11/12.
  Le §5.3 de `SKILL.md` demande désormais la modalité de chaque paragraphe
  restitué (correction non mesurée).
