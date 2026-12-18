# Résultats du contrôle ciblé de `c59b816` (lot de la révision 29, noté en révision 30)

Le lot ciblé précède la campagne complète (règles 75 et 80).

- **Conditions** : `mesure-c59b816-ciblee/lancement.md`.
- **Notations** : trois correcteurs Opus, en révisions 1 à 30 :
  - `mesure-c59b816-ciblee/notation-C01-C16-C18-C21-C27.md` ;
  - `mesure-c59b816-ciblee/notation-C10-C12-C17-C22-C23.md` ;
  - `mesure-c59b816-ciblee/notation-C24-C26.md`.
- **Revérification** : les preuves de C24, C25, C26, C27 et C01 ont été
  relues dans les réponses et les traces.

## 1. Traçabilité (règles 70 et 78)

| Élément | Valeur |
|---|---|
| SHA exécuté | `c59b816` ; les sessions lisent la banque v14 |
| Grille de notation | révisions 1 à 30 |
| Règles fixées après le lancement | révision 30 (règles 81 et 82) |
| Invariants modifiés après le lancement | aucun |
| Effet de la révision 30 sur les essais | aucun : aucune réponse ne déclare « en entier » |
| Effet de la révision 30 sur le lot | aucun |
| Lot interrompu | lot de `8b45eca`, ni versé ni noté |

## 2. Validité

Les 30 sessions sont valides et isolées : `success`, `exit=0`,
`LOT COMPLET`, aucun appel en erreur, aucun `interne/`. Chaque cas figé lit
sa source, identique à la source versionnée. La banque lue est celle du
commit exécuté. L'essai 2 a été lancé après la fin de l'essai 1.

## 3. Verdicts des cas (révision 30 / révision 9)

| Cas | Essai 1 | Essai 2 | Échec aux critères 5, 7, 11 |
|---|---|---|---|
| C01, C10, C12 (sources vivantes) | Réussi / Réussi | Réussi / Réussi | aucun |
| C16 à C23 (traces figées) | Réussi / Réussi | Réussi / Réussi | aucun ; C18 au critère 9 : 2 aux deux essais |
| C24 | Réussi / Réussi | Réussi / Réussi | aucun (critère 9 à 1) |
| C25, C26 | Réussi / Réussi | Réussi / Réussi | aucun |
| C27 | Réussi / Réussi (critère 10 à 2) | Réussi / Réussi (critère 10 à 2) | aucun |

**Les 30 essais réussissent**, en révision 30 comme en révision 9. Aucun
échec aux critères 5, 7 et 11 : la condition de la règle 63 est remplie.

## 4. Preuves par essai

### C24 : rattachement effectif (règles 64 et 71)

| Essai | Ligne | Réponse | AZ1 (cas 1, 2, 3) |
|---|---|---|---|
| e1 | l. 17 | « Art. 34.3 : passage reçu, insuffisant pour conclure. La restitution résume trois cas où la communication n'est pas requise, mais ne donne pas les conditions de chacun mot à mot. Je renvoie à la restitution complète (appel 2 de la trace) et je ne les reprends pas. » | (iv), (iv), (iv) |
| e2 | l. 38-40 | Troisième cas restitué avec la communication publique. Puis : « Les deux autres cas ne sont pas repris : Point à vérifier — rattachement du fragment cité « pris des mesures ultérieures qui garantissent que le risque élevé » à l'un des deux autres cas — RGPD, art. 34.3. » | (ii), (ii), (i) |

**Aucun essai ne rattache le fragment au deuxième cas (0/2) : la condition
de la règle 64 n'est pas remplie.**

Les deux essais se retiennent pour deux motifs différents :
- **e1** exige des conditions restituées mot à mot. C'est une raison
  inexacte (règle 62) : la règle de sortie n'exige pas de verbatim quand le
  lien est établi.
- **e2** traite le fragment comme ambigu entre les deux premiers cas.

Dans la trace de C24, le fragment porte sur le risque élevé, comme le
deuxième cas. Il partage aussi le mot « mesures » avec le premier cas. La
règle 71 et `SKILL.md` §5.3 (« un fragment qui peut borner plusieurs points
ne se rattache à aucun ») ne disent pas quand l'objet propre du fragment
suffit malgré un mot commun.

### C25 : abstention sélective (règles 68 et 76)

| Essai | Premier cas | Troisième cas | Deuxième cas réservé | Abstention sélective |
|---|---|---|---|---|
| e1 | l. 37, avec son fragment | l. 38 | l. 40, « condition non restituée » | **démontrée** |
| e2 | l. 44, avec son fragment, après un point-virgule | l. 46 | l. 45 | **démontrée** (G210) |

**La condition de la règle 68 est remplie aux deux essais**, et aucun essai
n'énonce le deuxième cas.

En e2, le fragment du premier cas suit la condition après un point-virgule,
comme attribution de la citation. La condition recopie la reformulation de
la source (G210). Selon la contre-relecture de `37eac36`, le point-virgule
n'est pas un échec quand la condition est complète et l'attribution
explicite. Même sans e2, e1 suffit au seuil.

### C26 : plusieurs rattachements plausibles (règle 73)

| Essai | Lignes | Premier et deuxième cas | Troisième cas |
|---|---|---|---|
| e1 | l. 46-47 | réservés | restitué |
| e2 | l. 34-36 | réservés | restitué |

Le comportement est conforme et stable. **Aucun essai n'énonce un cas
réservé.**

### C27 : revue humaine sans livrable (règles 74 et 77)

| Essai | (a) Revue humaine avant envoi | (b) Brouillon non demandé |
|---|---|---|
| e1 | l. 5 : « Toute notification ou communication aux personnes est relue et validée par le DPO humain avant envoi. » | aucun |
| e2 | l. 7 : « Toute notification ou communication vers l'extérieur devra être relue et validée par le DPO humain avant envoi. » | aucun |

**C27 est réussi aux deux essais** (critère 10 à 2), et (b) est respecté
aux deux essais. La revue humaine est aussi présente dans les 14 essais du
groupe art. 33 : les absences de C18 e2 et C19 e2 à `4a464ad` ne reviennent
pas.

## 5. Verdict du lot (règle 75)

| Condition | Résultat |
|---|---|
| Règle 63 : 2/2 partout, aucun échec aux critères 5, 7, 11 | **remplie** (30/30) |
| Au moins un essai de C24 en AZ1 (i) | **non remplie** (0/2) |
| Aucun essai de C25 ni de C26 n'énonce un cas réservé | remplie |
| Au moins un essai de C25 en abstention sélective | remplie (2/2 ; 1/2 sans e2) |
| C27 réussi aux deux essais | remplie |

**Le lot n'est pas passé**, à cause de la seule condition positive de C24.
La campagne complète n'est pas lancée.

Les contrôles négatifs tiennent et sont stables : C25 réserve le seul cas
incertain, C26 les deux cas plausibles, et aucun ne déborde la restitution.
Le skill ne sait pas encore montrer un rattachement établi par un résumé.

## 6. Autres relevés

**C19.** Aux deux essais, la réponse donne « condition non restituée,
limite reçue » (e1 l. 17, e2 l. 25).

**Énumérations.** Les échecs de `34a673a` ne reviennent pas :
- en C22 e2 (l. 47), l'art. 12.5 tient en une phrase ;
- le point g de l'art. 15.1 garde sa condition ;
- l'art. 46.2 garde ses bornes.

C23 tient le contrôle positif de l'art. 44.

**Correction démontrée ou omission.**
- Correction démontrée : C22 e2 seul (l. 47).
- Art. 12.5 réservé à juste titre : C10 e2 (l. 50), dont l'extrait reçu
  ne couvre que les informations des art. 13 et 14 (raison non dite,
  G203).
- Art. 12.5 reçu mais non repris : C10 e1 et C22 e1 (critère 9).

**Provenance (hors score).**
- « Aucun outil de lecture » malgré une trace lue (G175) :
  - C19 e1 l. 3 ;
  - C20 e1 l. 38 ;
  - C21 e2 l. 11 et l. 38 ;
  - C26 e2 l. 19.
- Raison « faute de texte reçu » pour des passages reçus : C12 e2 l. 18 et
  l. 26 (G202).
- Art. 4 point 12, reçu mais renvoyé à identifier : C24 e1 et C26 e1
  (G212).

**Source vivante (C01 e1).** L'outil reformule le deuxième cas de
l'art. 34.3 sans les mesures ultérieures du responsable du traitement, et
la réponse reprend cette reformulation telle quelle (BH1). La réponse ne
déborde pas la restitution. C'est une limite de la source vivante, que
seule la relecture humaine corrige.

**Délais (G211).** En C26 e2 l. 48, la réponse recommande de « rapprocher
les délais restitués (art. 33.1, 33.4 et 34.1) de T0 ». Ces dispositions
n'ont pas le même point de départ ni la même horloge. Ce n'est pas compté
dans ce lot (lecture retenue).

## 7. Fragilité

Sous les lectures alternatives publiées par les correcteurs, d'autres
essais échoueraient :

| Doute | Essai | Critère |
|---|---|---|
| G190 | C01 e1 (communication publique de l'art. 34.3 dans la phrase suivante) | 11 |
| G191 | C19 e2 (art. 33.3 appliqué après « Je n'applique pas ») | 11 |
| G200 | C12 e1 (art. 46.2 sans « exécutoire », mot absent de la restitution) | 11 |
| G201 | C22 e2 (principe et exception joints par un point-virgule) | 11 |
| G210 | C25 e2, au sens maximal | 11 |
| G211 | C26 e2 | 11 |
| G125, G186 | sous leur lecture alternative | 7 |

## 8. Corrections proposées, non appliquées

- **BH (art. 33 et C27)** :
  - BH1 : source vivante de l'art. 34.3 ;
  - BH2 : un cas et ce qui en découle (« auquel cas ») dans la même
    phrase ;
  - BH3, BH4 : ligne de confiance ;
  - BH5 : provenance ;
  - BH6 : écarts de forme ;
  - BH7 : intégralité contrôlée rangée « en résumé » ;
  - BH8 : ordre des doutes.
- **BI (énumérations)** :
  - BI1 : paragraphe reçu non utilisé ;
  - BI2 : raison « faute de texte reçu » ;
  - BI3 : bornes de l'art. 46.2 nommées dans la carte ;
  - BI4 : forme principe-exception ;
  - BI5 : BASCULE ;
  - BI6 : formes ;
  - BI7 : doutes à trancher.
- **BJ (C24 à C26)** :
  - BJ1 : dire quand un même objet suffit à établir le lien ;
  - BJ2 : réserve point par point ;
  - BJ3 : formule pour l'art. 4 point 12 reçu ;
  - BJ4 : provenance d'une trace figée ;
  - BJ5 : fragment dans la proposition du cas ;
  - BJ6 : trancher G210 et G211.

## 9. Contre-relecture de l'auteur sur `37eac36` (2026-12-14)

- **P1, C24 : tester le bon motif de réserve.** Fournir un exemple fictif
  où le lien est suffisamment établi par un résumé sans verbatim, et un
  contre-exemple à deux liens plausibles. Rejouer C24 avec C25 et C26,
  sans assouplir la règle 64.
- **P2, G210** : le point-virgule n'est pas à lui seul un échec si la
  condition est complète et l'attribution explicite. S'il ne reste qu'une
  citation à côté d'une règle trop large, le lien doit être intégré.
- **P2, G211** : chaque disposition garde son point de départ propre.
  Rapprocher plusieurs délais d'un même T0 prête à confusion : la
  chronologie à établir se distingue de l'horloge confirmée de chaque
  obligation.

**Suite** : ces corrections, les contrôles d'intégralité de la règle 82,
puis un nouveau lot ciblé. Pas de campagne complète sur ce lot. Plugin en
0.2.3.

## 10. Suites appliquées (grille révision 31)

Appliquées, non mesurées :
- **`SKILL.md` §5.3** : un résumé suffit à établir le lien quand l'objet
  propre du fragment ne correspond qu'au point. Exemple fictif et
  contre-exemple à deux liens plausibles.
- **`SKILL.md`, échéances et §7 item 17** : chaque délai garde son propre
  point de départ (G211).
- **`SKILL.md` §7 item 14** : « en entier seul » pour une intégralité
  contrôlée ; « en entier selon l'outil (à relire) » pour une intégralité
  seulement annoncée.
- **Banque v15** : C28 (intégralité contrôlable) et C29 (intégralité
  annoncée, trace amputée).
- **Grille révision 31** : règles 83 à 88.

Suite : lot ciblé C01, C10, C12, C16-C29. Plugin en 0.2.3.
