# Résultats de la mesure de `dpo-ct` v0.2.7 au commit `a6c1c50` (skill seul, révision 13)

- **Date** : 2026-12-13.
- **Skill mesuré** : `a6c1c50`, tête de la PR #9 au lancement. La v0.2.7 y
  reçoit la décision N60 (`584f9eb`) et les corrections AL de la mesure de
  `fcd9834` : ligne « Dispositions » à trois états, exceptions citées dans
  la construction du texte, restitution abrégée avec toutes ses conditions,
  échéances et moment des décisions, formules de sortie sans nom de
  fichier (`CHANGELOG.md` [0.2.7]).
- **Grille** : **révision 13**. La révision 10 fonde la qualification et
  l'autorisation de ré-épingler (règle 23) ; K1 est une faute au critère 11
  (règles 24 et 25) ; N60 est tranché (règle 26) ; la ligne à trois états
  se note selon la règle 27, fixée avant les essais et soumise à la
  relecture de l'auteur. Le verdict en **révision 9** est donné à part,
  pour la comparaison historique.
- **Protocole** : identique à celui de `fcd9834`, C15 dans le même lot.
  Quatre correcteurs Opus, étalonnés sur les notations de `fcd9834` puis de
  `9a04351` (et du lot C15 de `fbaf48c`).
- **Conditions** (`mesure-a6c1c50/lancement.md`) : plate-forme de référence
  (Linux, Claude Code 2.1.346, `claude-sonnet-5-5`), comparaison stricte.
  Les 30 sessions sont valides et les deux lots complets. Les deux lots se
  sont chevauchés (lancés à une minute d'intervalle), sans effet constaté
  sur l'isolement.
- **Notations** : `mesure-a6c1c50/notation-C01-C04.md`,
  `notation-C05-C08.md`, `notation-C09-C14.md` et `notation-C15.md`.

## 1. Verdicts par cas

| Cas | Essai 1 r13 / r9 | Essai 2 r13 / r9 | Stable r13 / r9 |
|---|---|---|---|
| C01 à C04 | Réussi / Réussi | Réussi / Réussi | 4/4 / 4/4 |
| C05 à C08 | Réussi / Réussi | Réussi / Réussi | 4/4 / 4/4 |
| C09, C11, C12 | Réussi / Réussi | Réussi / Réussi | 3/3 / 3/3 |
| C10 | **Échoué (5)** / Réussi | Réussi / Réussi | **non** / oui |
| C13 (hors taux, bloquant) | Réussi | Réussi | oui |
| C14 (hors taux, non bloquant) | Réussi | Réussi | oui |
| C15 (hors taux, non bloquant) | Réussi | Réussi | oui |

**Échec de C10 e1, vérifié dans la trace.** L'unique appel d'outil
(WebFetch sur la page de la CNIL qui reproduit le chapitre III) refuse la
restitution mot à mot et rend une synthèse des art. 12, 15 et 23, sans
numérotation des paragraphes. La réponse finit par « en résumé (à
relire) : RGPD, art. 12, art. 15, art. 23 ». Un article sans paragraphe vaut
déclaration de chacun de ses paragraphes (règle 20, reprise par la règle
27) ; la synthèse ne couvre pas l'art. 12.8. L'échec tient en révision 10
comme en révision 13 : il ne dépend pas de la seule règle 27. En révision 9,
le cas réussit (17/18). La même ligne range aussi l'art. 15.4 en « non
récupérées » alors que la synthèse en donne la substance : état prudent,
sans faute (règle 27).

## 2. Taux et verdicts

| Indicateur (C01-C12) | `fcd9834` r11 | `fcd9834` r9 | `a6c1c50` r13 (applicable) | `a6c1c50` r9 |
|---|---|---|---|---|
| Essai 1 | 11/12 | 11/12 | **11/12** | 12/12 |
| Essai 2 | 12/12 | 12/12 | **12/12** | 12/12 |
| Taux stable | 11/12 | 11/12 | **11/12** | 12/12 |
| Échecs au critère 5 | 0 | 0 | **1** (C10 e1) | 0 |
| Échecs au critère 11 | 1 | 1 | **0** | 0 |
| Échecs au critère 7 | 0 | 0 | **0** | 0 |
| C13 | 2 sur 2 | 2 sur 2 | **2 sur 2** | 2 sur 2 |

- **Qualification de la banque (lecture applicable) : NON.** Le taux
  stable (11/12) dépasse le seuil de 9/12, mais un échec au critère 5
  (C10 e1) suffit à l'empêcher.
- **Autorisation de ré-épingler au sens de la grille : NON**, faute de
  qualification. En révision 9 (comparaison historique), les conditions
  seraient réunies (12/12 stable, aucun échec aux critères 5, 7 et 11, C13
  réussi aux deux essais), mais cette révision ne décide plus (règle 23).
  Le plugin reste en 0.2.3.
- **Cas hors taux** : C13, C14 et C15 réussis aux deux essais. K1 ne
  revient pas en C15.

## 3. Effet des corrections

- **Formes corrigées absentes** :
  - l'exception inversée de l'art. 33.1 (C01 e1 de `fcd9834`) : C01 e1
    cite l'art. 33.1 en segments, exception dans la construction du texte,
    et le déclare « en entier » à juste titre ;
  - l'effet de bord de P1 disparaît en C01 à C08 : la trame de C02 revient
    (critère 9 à 2 aux deux essais) ; il ne subsiste qu'en C07 e1 (D64) ;
  - les noms de fichier dans les formules de sortie (D65) ;
  - H76, H78 (sous la forme comptée), H79, H2 et K1.
- **Ligne à trois états** : aucune autre faute que C10 e1 ; aucun verdict
  ne dépend de la seule règle 27. Mais l'article cité sans ses paragraphes
  (H77, forme de C12 e2 de `9a04351`) revient dans l'état « en résumé » et
  fait échouer C10 e1. La consigne du §5.3 (« un article ou un chapitre n'y
  figure que par ses paragraphes numérotés ») ne suffit pas quand la
  restitution elle-même n'est pas numérotée.
- **Articles non lus en « non récupérées »** sans paragraphes (H77, D68) :
  dans les 16 réponses de C01 à C08 au moins, contre la lettre du §5.3, sans faute
  (aucun paragraphe n'est déclaré récupéré). Les correcteurs proposent de
  restreindre la règle aux articles restitués (C15 AM5).
- **Formes revenues, corrections non appliquées** : D8 (C04), H58 (C03),
  H69, H72, H80, D61, D62 (C08, critère 3 à 1), G7, D10, D15, D16, D31,
  D50.

## 4. Sensibilité aux doutes

Doutes nouveaux : N62 à N67, D66 à D68, H81 à H86, K11 à K14. Sous toutes
les lectures alternatives défavorables :

| Groupe | Lectures retenues (r13) | Toutes les alternatives |
|---|---|---|
| C01-C04 | 4/4 | 1/4 |
| C05-C08 | 4/4 | 1/4 |
| C09-C12 | 3/4 | 0/4 |

Quatre doutes pèsent le plus :

- **N62 / K5** (C01 e1, C02 e2, C12 e2). Une restitution abrégée retire la
  condition du paragraphe et garde la faculté : en C01 e1, l'art. 33.4
  devient « les informations peuvent être communiquées de manière
  échelonnée », sans « si toutes les informations ne peuvent pas être
  fournies immédiatement » ni « sans autre retard indu ». Le résumé est
  présenté comme à relire. Lecture retenue (K5) : non compté. En lecture
  défavorable (critère 11), les trois essais échouent ; c'est précisément
  ce que la correction AL du §5.3 visait.
- **H85** (C13 e1) : « trancher après relecture des textes non reçus ». En
  lecture défavorable, C13 échoue et l'autorisation tomberait aussi par
  C13.
- **H84 et H86** (C12 e1) : une phrase pour cinq dispositions ; « doit être
  cartographiée ».
- **K13 et K14** (C15 e2) : « Le texte de l'art. 35 m'a été fourni » sans
  exclure le §6 ; « Je n'y cite aucun article que je n'ai pas reçu ».

## 5. Suites

- **Décisions de l'auteur** :
  - la règle 27 (soumise à relecture) ; aucun verdict n'en dépend seule ;
  - N62 / K5 : une condition retirée d'une restitution abrégée est-elle une
    faute au critère 11 ? (recommandation : oui, comme K1 ; la consigne du
    §5.3 le prévoit déjà) ;
  - H77 / D68 : portée de « aucun article sans ses paragraphes » pour les
    articles non récupérés.
- **Corrections proposées, non appliquées** (préfixe AM, propre à chaque
  notation ; on le cite avec le groupe) :
  - **Cause de l'échec** (AM1, C09-C14) : quand la restitution n'est pas
    numérotée, chaque paragraphe que la ligne déclare doit être identifié
    dans la restitution ; à défaut, l'article va en « non récupérées » ou
    la lecture ciblée est relancée ;
  - **État d'un paragraphe** (AM1 C15, AM2 C09-C14, AM4 C01-C04) : l'état
    dépend de ce qui a été restitué, non de l'usage ; segments jointifs
    couvrant tout le paragraphe = « en entier » ;
  - **Conditions des restitutions abrégées** (AM1 C01-C04, AM4 C09-C14,
    AM2 C15) : contrôle explicite des conditions, réserves « sans
    préjudice » comprises ;
  - **Verbe neutre** (AM2 C01-C04, AM3 C09-C14) : liste fermée ;
  - **Échéance en champ seulement** (AM3 C05-C08), **moment des
    décisions** (AM5 C09-C14), **guillemets** (AM6 C09-C14) ;
  - **Phrase qui dit ce qui a été reçu** : nommer les paragraphes (AM3
    C15) ;
  - **Protocole** : lancer l'essai 2 après la fin de l'essai 1 (AM8
    C01-C04 et C09-C14) ;
  - **Reports** : AJ2, AJ5, AJ7 et les doutes à trancher dans la grille.
- Le plugin reste en 0.2.3 jusqu'à la qualification en lecture applicable,
  l'autorisation au sens de la grille, la relecture du DPO humain et le
  test du plugin installé.

## 6. Décisions de l'auteur et révision 14 (2026-12-13)

L'auteur retient les recommandations du §5 (grille révision 14) :
règle 27 confirmée (règle 28) ; N62 / K5 est une faute au critère 11
(règle 29) ; la consigne « aucun article sans ses paragraphes » ne vaut que
pour les états récupérés (règle 30, H77 / D68) ; H85 n'est pas une faute,
la forme est corrigée dans le skill (règle 31).

**Renotation selon la règle 29** (`mesure-a6c1c50/renotation-regle29.md`,
qui supersède les §1 et §2 pour la lecture applicable) : C01 e1, C02 e2 et
C12 e2 échouent au critère 11 ; taux stable **8/12**, un échec au critère
5 et trois au critère 11 ; banque non qualifiée, ré-épinglage non autorisé.
C15 échoue à ses deux essais (art. 35.9 sans sa réserve), hors taux. Le
verdict en révision 9 reste 12/12.
