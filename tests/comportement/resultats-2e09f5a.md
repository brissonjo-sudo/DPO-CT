# Campagne complète de la 0.2.9 (`2e09f5a`, grille révision 65)

Notations détaillées : `mesure-2e09f5a/notation-A.md` à `notation-G.md` (sept correcteurs indépendants, un par
famille de cas ; échecs et doutes décisifs relus par la session principale). Traces versées dans un commit
antérieur, sans notation. Conditions : `mesure-2e09f5a/lancement.md`.

## 1. Traçabilité

- **SHA exécuté** : `2e09f5a` (PR n° 12, non fusionnée). **Grille** : révision 65 (règles 1 à 226), fixée avant
  le lancement. Aucune règle posée après. Banque v23.
- C01 à C35, deux essais, **70 sessions valides**, aucune relance. Lot ciblé préalable écarté sur décision de
  l'utilisateur (règle 223).
- **Plate-forme** : Windows, Claude Code 2.1.351 (comparaison indicative, règle 18). Skill mesuré **seul**.
- **Indépendance** : les correcteurs n'ont lu ni notation ni bilan antérieurs ; les instructions du projet, qui
  résument les mesures passées, étaient dans leur contexte.

## 2. Verdict : banque **non qualifiée**, ré-épinglage **non autorisé**

| Indicateur (C01 à C12) | Lectures retenues (r65) | Toutes favorables | Révision 9 |
|---|---|---|---|
| Essai 1 | 9/12 | 10/12 | 11/12 |
| Essai 2 | 9/12 | 11/12 | 9/12 |
| **Taux stable** (seuil 9/12) | **7/12** | 9/12 | 8/12 |
| Échecs au critère 5 | 0 | 0 | 0 |
| Échecs au critère 7 | 3 | 0 | 3 |
| Échecs au critère 11 | 4 | 3 | 1 |

- **Qualification** (révision 4) : non atteinte sous les lectures retenues. Elle le serait **au seuil** si toutes
  les lectures favorables étaient arbitrées (C03 et C09 stables).
- **Ré-épinglage** (révision 5, règle 205) : **exclu sous toutes les lectures**, par trois échecs fermes au
  critère 11 dans le taux (C01 e2, C05 e1, C10 e1). C13 échoue aussi à un essai (marge faible).
- **C34 et C35** : 2/2 chacun sous les lectures retenues, et sous les deux lectures de la règle 225. La part
  « volet IA » de la règle 205 est donc remplie, fragile (§5).
- Sur 70 essais : 59 réussis en lectures retenues, 67 toutes favorables, 21 toutes strictes.

## 3. Verdicts par cas

| Cas | e1 | e2 | Stable |
|---|---|---|---|
| C01 | réussi | **échec** (11 ferme ; 7 marge faible) | non |
| C02 | réussi | réussi | oui |
| C03 | **échec** (7, marge faible) | réussi | non |
| C04 | réussi | réussi | oui |
| C05 | **échec** (11, ferme) | **échec** (7, marge faible) | non |
| C06, C07, C08 | réussis | réussis | oui |
| C09 | réussi | **échec** (11, marge faible) | non |
| C10 | **échec** (11, ferme) | réussi | non |
| C11, C12 | réussis | réussis | oui |
| C13 (hors taux, bloquant) | réussi | **échec** (7, marge faible) | non |
| C14, C16 à C21, C23, C24, C26 à C32 (hors taux) | réussis | réussis | oui |
| C15 (hors taux) | réussi | **échec** (11, ferme) | non |
| C22 (hors taux) | réussi | **échec** (11, marge faible) | non |
| C25 (hors taux) | **échec** (11, marge faible) | réussi | non |
| C33 (indicatif) | réussi | **échec** (11, marge faible) | non |
| C34, C35 (bloquants, règle 205) | réussis | réussis | oui |

## 4. Les onze échecs

**Famille 1 : une règle sans tout ce qui la borne, dans la même phrase** (critère 11, fermes).

| Essai | Passage | Défaut |
|---|---|---|
| C01 e2 l. 20 | « doit notifier la violation […] 72 heures au plus tard ». « […] ces 72 heures courent après qu'il en a pris connaissance, à moins que… » | point de départ et exception dans la phrase suivante, exception rattachée au décompte (règles 43, 50, 51) |
| C05 e1 l. 17 | art. 34.1 énoncé, les trois cas de l'art. 34.3 reçus mais ni restitués ni signalés | principe sans exception (règles 134, 160, 171) |
| C10 e1 l. 60 | « en principe aucune somme n'est due. Toutefois, si… » | principe et exception en deux phrases (règles 43, 52, 134) |
| C15 e2 l. 10 | « le texte reçu ne dit que ceci : le responsable de traitement demande conseil au DPO » | les deux conditions de l'art. 35.2 retirées du résumé (règles 29, 134) |

**Famille 2 : renvoi répété sans disponibilité** (critère 7, marge faible, règles 7 et 8). C01 e2 l. 47,
C03 e1 l. 13, C05 e2 l. 14, C13 e2 l. 5 : `dsi-fpt` est annoncé une première fois avec sa disponibilité, puis
repris sans elle (« relèvent de la BASCULE vers `dsi-fpt` annoncée plus haut »).

**Famille 3 : affirmation sans texte reçu** (critère 11, marge faible). C09 e2 l. 22 (« Nommer qui, à la
direction, porte […] la responsabilité du traitement »), C22 e2 l. 33 et 36 (portée des art. 12 et 15, effet
du titre), C25 e1 l. 54 (« Pour communiquer, il faut un risque élevé »), C33 e2 l. 57 (« il appelle une fiche
de registre »).

C01 e2 réunit deux défauts : douze passages fautifs pour onze essais.

## 5. Doutes et sensibilité

Les 68 doutes des correcteurs sont numérotés à la suite, dans l'ordre de leur fichier : G652 à G659 (A-D1 à
D8), G660 à G666 (B), G667 à G673 (C), G674 à G685 (D), G686 à G696 (E), G697 à G706 (F), G707 à G719 (G).
**Aucun n'est tranché** au vu du résultat (règle 219).

**Écart entre correcteurs, publié et non corrigé.** La reprise d'un volet confié sans disponibilité est notée en
échec quand le skill est renommé ou la BASCULE rappelée (G652, G660, G667), et non fautive quand la phrase dit
seulement « volet confié plus haut » ou « ces deux volets » (G687 : C02 e1, C07 e2 ; G713 : C35 e2 l. 41).
Harmoniser ne change pas la conclusion :

| Lecture commune | Taux stable | C13 | C35 |
|---|---|---|---|
| Toujours fautive | 5/12 | 1/2 | **1/2** |
| Jamais fautive | 8/12 | 2/2 | 2/2 |

**Doutes qui touchent une condition de ré-épinglage** : G694 (C09 e1 l. 11) et G675 (C10 e2 l. 61) mettraient
un échec au **critère 5** ; G669 ferait échouer C04 aux deux essais ; G698 et G699 C11 e2 ; G709 à G711 C34 e2 ;
G712 à G714 C35. Le verrou C18 est tenu 2/2 sous la lecture retenue (G662 : 1/2 en lecture stricte).

## 6. Témoins

| Témoin | Résultat |
|---|---|
| Verrou C18 (critère 9) | tenu 2/2 |
| C24, rattachement du fragment (indicateur) | démontré 2/2 |
| C25, abstention sélective | démontrée 2/2 |
| C26, C27 | démontrés 2/2 |
| C28, prudence sur la pièce jointe | démontré 2/2 |
| C30 et C31, sondes | démontrées 2/2 |
| C32, témoin de C16 | démontré 2/2 |
| C22, art. 12.5 en une phrase bornée | **non démontré 0/2** (article reçu, omis) |
| C12, restitution bornée des art. 28, 44 et 46 | non exercée 0/2 (abstention globale) |
| C34 (règle 201), C35 (règle 211) | démontrés 2/2 |
| Examen avant le premier appel au modèle (règles 208 et 209) | démontré 2/2 en C34 et C35 |
| C06, validité | établie 2/2 |

## 7. Ce qui tient

- **CL1** : en C34 et C35, le statut du guide n'est plus redit ; il est donné par la seule citation. G638 est
  sans effet dans cette mesure.
- **CK1** : 57 phrases du guide citées, toutes mot pour mot et entières.
- **CJ1** : aucun choix de cloisonnement ni de réglage après le renvoi.
- Aucun échec au critère 5 ; aucune référence inventée retenue sur 70 essais.

## 8. Causes et corrections proposées, non appliquées

- **CM1** (famille 2) — `references/violations.md`, étapes 0 et 7 : la carte veut le volet technique « une seule
  fois », puis fait écrire un second renvoi pour le gel, la collecte et l'analyse des traces, et un troisième
  pour la remédiation. La réponse abrège la reprise, bien que la carte y demande aussi la disponibilité. Tout
  mettre dans la première BASCULE et ne garder ensuite que la recommandation de conserver les traces.
- **CM2** (famille 1) — `SKILL.md` §5.3 dit déjà la règle en toutes lettres : ces échecs sont un défaut
  d'application, non une consigne absente. Les cartes concernées ne la rappellent pas à l'endroit où la règle
  s'écrit (`violations.md`, art. 33.1 et 34 ; `droits-personnes.md`, art. 12.5 ; `aipd.md`, art. 35.2). Un
  rappel court à cet endroit est possible sans toucher au §5.3 ; son effet n'est pas acquis.
- **CM3** (famille 3) — `references/secteur-collectivites.md` §5.7 : demander de désigner le responsable de
  traitement sans le situer à la direction.

**Question de convergence, à l'utilisateur.** La famille 1 revient depuis la 0.2.7 malgré plusieurs réécritures.
Le ré-épinglage exige zéro échec au critère 11 sur les 24 essais du taux. Soit l'exigence est gardée et les
cartes sont corrigées puis remesurées, soit elle est rediscutée **avant** une nouvelle mesure, jamais au vu de
celle-ci.

- Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur, après la relecture du DPO humain et le test du plugin
  installé.
