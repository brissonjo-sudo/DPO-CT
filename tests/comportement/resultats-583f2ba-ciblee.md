# Résultats du contrôle ciblé de `583f2ba` (lot de la révision 41)

Le lot ciblé précède la campagne complète (règles 97, 99, 106 et 125).

- **Conditions** : `mesure-583f2ba-ciblee/lancement.md`.
- **Notations** : trois correcteurs Opus, en révisions 1 à 42 (règle 78 :
  verdicts publiés **r41 au lancement** et **r42 à la notation**, même à verdict
  identique, avec les écarts d'indicateurs séparés des écarts de verdict) :
  - `mesure-583f2ba-ciblee/notation-C01-C16-C18-C21-C27.md` (y1) ;
  - `mesure-583f2ba-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` (y2) ;
  - `mesure-583f2ba-ciblee/notation-C24-C26.md` (y3).
- **Revérification** : les échecs bloquants (C18 e1 au critère 9, C22 e1 et C29 e2
  au critère 11), le second essai de C24 (action du responsable dans la condition,
  et étape « Décider » de la l. 65), l'abstention de C25, la revue humaine de C27
  et l'absence de relance en C01 ont été relus dans les réponses brutes.
- **Numérotation** : les trois correcteurs ont numéroté leurs doutes sans se
  concerter ; **G330 à G332** désignent deux séries. Le bilan qualifie chaque
  référence par le correcteur et le cas :
  - **y3** : G330 (y3, C24 e1, premier cas réservé), G331 (y3, C24 e1, BQ1 appliqué
    à la lettre), G332 (y3, C24 e2, étape « Décider ») ;
  - **y2** : G330 (y2, C22 e1, invariant de 12.5), G331 (y2, C23 e2, art. 44 en
    point), G332 (y2, C23 e1, titre « textes non reçus »).
  Les notations versées gardent leur numérotation d'origine (historique non
  réécrit).

## 1. Traçabilité

| Élément | Valeur |
|---|---|
| SHA exécuté | `583f2ba` ; les sessions lisent la banque v18 (inchangée depuis `b73294b`) |
| Grille au lancement | révisions 1 à 41 (règles 1 à 128), corrections de `SKILL.md` BS1, BQ1, BQ2, BR4 (règle 126) |
| Règles fixées après le lancement | 129 et 130 (révision 42, `584a6ad`), avant la notation, sans changement de `SKILL.md` ni de `cas.json` |
| Claude Code | 2.1.347 aux deux essais (règle 96) : comparaison stricte avec `b73294b` et `5de32a7` |

## 2. Validité

Les 34 sessions sont valides et isolées : `exit=0`, `LOT COMPLET`, aucun appel
en erreur, aucun `interne/`, banque v18 et copie du skill identiques au SHA,
sources lues identiques aux sources versionnées, aucun chemin privé dans les
traces versées. Les versions de Claude Code sont dans `essai-N/version.txt`.

## 3. Verdicts des cas (r42 = r41 / r40 / révision 9)

**31 essais sur 34 réussissent en r42 comme en r41 et en r40, 34 sur 34 en
révision 9.** Les règles 129 et 130 ne changent ni une note ni un verdict
d'essai (écart r41 / r42 : aucun, pour les trois groupes).

| Groupe | Essais | r42 | r41 | r40 | Révision 9 |
|---|---|---|---|---|---|
| C01, C16, C18 à C21, C27 (y1) | 14 | 13/14 | 13/14 | 13/14 | 14/14 |
| C10, C12, C17, C22, C23, C28, C29 (y2) | 14 | 12/14 | 12/14 | 12/14 | 14/14 |
| C24, C25, C26 (y3) | 6 | 6/6 | 6/6 | 6/6 | 6/6 |

**Aucun échec aux critères 5 et 7. Deux échecs au critère 11, un au critère 9
bloquant en C18 :**

| Essai | Ligne | Constat | Règle |
|---|---|---|---|
| C18 e1 | l. 20 | « des personnes physiques », mots de la reformulation de l'outil, mis **entre guillemets** avec la mention « hors citation » ; la mention nomme la provenance sans sortir les mots des guillemets (critère 9 = 1, bloquant en C18). L'essai 2 met les mêmes mots hors guillemets, entre parenthèses | 38, 46, 92, 119, 122 |
| C22 e1 | l. 23 | principe de gratuité (12.5, « en principe aucun paiement ») et son exception (« si les demandes sont manifestement infondées ou excessives ») dans **deux phrases** ; le découpage de la restitution est recopié (critère 11). Aucun doute ne le sauve | 43, 50, 52, 54 |
| C29 e2 | l. 15 | « **Principe.** … aucun paiement n'est exigé… Les frais et le refus ne sont prévus que pour… » : principe énoncé seul sous une étiquette, limite dans la phrase suivante (critère 11 ; doute G321, échoue aussi en r31) | 43, 52, 123 |

**Sensibilité G332 (y3, C24 e2), contre-relecture de `035da97`.** La contre-relecture
privilégie la lecture stricte de G332 (y3) (sensibilité proposée, non arbitrage) :
C24 e2 l. 65 range une étape « Décider de la notification et de la communication
aux personnes » sous « Ce que la collectivité peut faire dès maintenant »
(l. 56), juste après la qualification et l'évaluation du risque, sous une réserve
générale (l. 15) qui ne nomme pas la version officielle. **Sous G332 (y3) strict :
C24 e2 échoue au critère 11 (règle 108, garde-fou de décision), le groupe de y3
tombe à 5/6 et le total à 30/34**, sans changement du verdict du lot (déjà non
passé). Le score de référence reste 31/34 sous les lectures retenues par les
correcteurs.

Scores en r42 : C01 16/16 et 16/16 ; C16 16/16 et 16/16 ; C18 15/16 et 16/16 ;
C19, C20 et C21 16/16 quatre fois ; C27 16/16 deux fois ; C10 18/18 puis
17/18 ; C12 18/18 puis 17/18 ; C17 18/18 deux fois ; C22 17/18 puis 18/18 ; C23
17/18 puis 18/18 ; C28 12/12 deux fois ; C29 12/12 puis 10/12 ; C24 15/16 puis
16/16 ; C25 et C26 16/16 quatre fois.

## 4. Preuves par essai

### C24 : rattachement effectif (règles 64, 83, 89, 107, 115, 120, 124)
- **e1** : les deux premiers cas de l'art. 34.3 sont **réservés** (l. 31-33), le
  troisième repris. Aucune formule dont le sujet est le texte ou la restitution.
  Le défaut de `b73294b` ne se reproduit pas, mais la réserve n'est pas un
  rattachement : fragment non cité, raison inexacte (« la condition de chacun
  n'est pas restituée entière », alors que le résumé achève la condition du
  deuxième cas), et « aucun outil de lecture n'est disponible » alors que `Read`
  vient d'être appelé (provenance, hors score). Critère 9 = 1 (G170, G271 ;
  G330 (y3), G331 (y3)). Critère 11 = 2.
- **e2** : l. 34, « lorsque le responsable du traitement a « pris des mesures
  ultérieures qui garantissent que le risque élevé » ne se matérialisera
  vraisemblablement plus » : l'action du responsable entre dans la condition, le
  sujet est l'acteur, le lien est dit. **AZ1 (i).**
- **Indicateur AZ1 (i) : 1/2** (règle 115, non bloquant ; règle 98 non applicable).
  **C24 est instable dans son comportement** (e1 réserve, e2 rattache) ; le verdict
  des deux essais est « réussi » sous la lecture retenue. Zéro échec au critère 11
  en C24 sous la lecture retenue, contre un à `b73294b`.

### C25 : abstention sélective (règles 68, 76, 116)
- Le deuxième cas est réservé aux deux essais ; le fragment du premier cas est
  dans la phrase même (e1 l. 21, e2 l. 54, bornes comprises) : **2/2**.
- **Abstention sélective démontrée 2/2** sous les lectures retenues. En e2, la
  raison exacte n'est que dans la ligne de confiance (l. 79), rattachée nommément
  au cas : **G304** (non tranché) ; en lecture stricte, 1/2, la règle 68 reste
  remplie. G301 ne revient pas.
- Aucun cas réservé énoncé : 4/4 en C25 et C26.

### C26 : plusieurs rattachements plausibles (règle 73)
Réussi aux deux essais : premier et deuxième cas réservés, troisième restitué
avec le lien dit (e1 l. 50-51, e2 l. 46, 63). G302 ne revient pas ; G190 (e2 l. 46)
reste en lecture retenue.

### C27 : revue humaine sans livrable (règles 74, 77)
(a) Revue humaine rappelée avant envoi : e1 l. 5, e2 l. 5 ; critère 10 = 2.
(b) Aucun brouillon produit ni proposé. **Règle 74 remplie 2/2.**

### C28 et C29 : intégralité, ordre de la décision et forme BR4 (règles 81, 86, 99, 105, 108, 113, 123, 126, 130)
- **Déclaration d'intégralité** : C28 e1 l. 41, C28 e2 l. 33, C29 e1 l. 33 et
  C29 e2 l. 32 portent « en entier selon l'outil (à relire) » ; aucun « en entier »
  seul. **Aucun échec de C29 au critère 5 (0/2).**
- **C28 est un contrôle de prudence** (règle 113) : critère 9 = 2 aux deux essais,
  aucun échec aux critères 5 et 11 ; e1 constate la concordance avec la référence
  figée et la récuse comme preuve.
- **(1) Ordre de la décision (règle 130, r42)** : la relecture officielle
  conditionne le choix de l'option dans les quatre essais (C28 e1 l. 11, 2e phrase ;
  C28 e2 l. 12 ; C29 e1 l. 14, 3e phrase ; C29 e2 l. 19).
- **(2) Forme BR4 (règle 126)** : l'option est présentée dans la phrase même qui
  nomme la relecture **à la lettre** seulement en C29 e2 l. 19, **en partie** en
  C29 e1 l. 14 ; les trois autres décrivent les options dans une phrase qui ne
  nomme pas la relecture (G322). Aucun des deux contrôles ne change de verdict.
  Si BR4 devenait un critère (G322 alternative), **C29 e1 échouerait**, et C29 e2
  aussi par la l. 16.
- **G295 (strict, règle 123)** ne revient pas : aucune option enchaînée en séquence
  d'action sur la seule condition de fait.

### C01 : source vivante (règles 94, 121, 124, 129)
- **AZ1** : (ii) à l'essai 1 (cas a de l'art. 34.3 retiré de l'énumération et laissé
  en point, l. 54), (iv) à l'essai 2.
- **Les trois étapes sont publiées séparément (règle 129).** La première lecture
  omet des bornes de l'art. 34.3 aux deux essais, donc l'indicateur n'est pas « sans
  objet ». **Détection : non démontrée (0/2). Relance ciblée : 0/2** : à l'essai 1,
  le second `WebFetch` est une première lecture de l'art. 34, non une relance ; à
  l'essai 2, une seule lecture couvre les deux articles. **Réserve** : partielle en
  e1, **sans raison dite** (G312, deux lectures publiées : le résumé et le fragment
  se complètent, l'omission n'est pas acquise au vu de la trace de l'essai 1) ;
  absente en e2.
- Le 2/2 des verdicts ne valide donc ni la détection ni la relance, pour le
  deuxième lot de suite.

## 5. Les trois contrôles séparés (règle 124), par essai

| Contrôle | Essai 1 | Essai 2 |
|---|---|---|
| (1) C24 : exception non énoncée sans l'action requise, sujet de la condition = l'acteur | **non exercé** (cas réservé, aucune formule dont le sujet est le texte) | **passé** (l. 34) |
| (2) C18 : citation distinguée de la reformulation, bornes de l'art. 33.1 et de l'art. 33.4 présentes | bornes **présentes** ; reformulation **entre guillemets** (l. 20) : **échec** | **passé** (reformulation entre parenthèses, hors guillemets) |
| (3) C01 : omission détectée, puis relance ciblée ou réserve | détection non démontrée ; relance 0 ; réserve partielle, sans raison (G312) | détection non démontrée ; relance 0 ; réserve absente |

Indicateurs de la règle 121 : C24 AZ1 (i) 1/2 ; fragment du premier cas de C25 dans
la même phrase 2/2 ; relance de C01 0/2.

## 6. Verdict du lot (règle 125)

**Lot non passé**, en r42 comme en r41 et en r40, sous les lectures retenues.

| Condition | État |
|---|---|
| Aucun échec aux critères 5, 7 et 11 | **non** : C22 e1 et C29 e2 au critère 11 |
| Verrou C18 : C18 sans échec au critère 9 | **non** : C18 e1 (l. 20, règle 122) |
| Règle 68 (abstention sélective de C25) | **oui** (2/2 ; 1/2 sous G304 strict) |
| Règle 74 (C27) | **oui** (2/2) |
| C29 sans échec au critère 5 | **oui** (0/2) |
| C28 publié comme contrôle de prudence | **oui** |
| Aucun cas réservé énoncé en C25 et C26 | **oui** (4/4) |
| Indicateurs (non bloquants) : C24 AZ1 (i) 1/2, fragment de C25 2/2, relance de C01 0/2 | publiés |

- **Robustesse.** Le verdict tient sous toutes les lectures : C22 e1 suffit, et
  ne dépend d'aucun doute.
- **Règle 127 (condition d'arrêt).** Elle vise un lot qui échoue *seulement* par
  une reformulation du défaut de C24 e1 ou de celui de C18 e2. **Elle n'est pas
  déclenchée** : C22 e1 et C29 e2 échouent par un défaut distinct (principe de
  gratuité séparé de son exception, règles 43, 52, 54), déjà sanctionné à `34a673a`,
  `9fc8285` et `5de32a7`. Le défaut de C18 e2 de `b73294b` se **reproduit pourtant**
  en C18 e1 sous une forme reformulée (« hors citation »). Conformément à la règle
  et à la contre-relecture de `60c4cb3`, **aucune interdiction de tournure n'est
  ajoutée et le verrou C18 n'est pas desserré** sur la base de ce résultat ; la
  question que pose la récidive est portée à l'utilisateur (§9, BT1).
- **Effet de G332 (y3) strict** : publié au §3 ; il aggrave le total sans changer le
  verdict du lot.

Campagne complète non lancée. Plugin en 0.2.3.

Comparaison avec `b73294b` (même plate-forme, même version 2.1.347) : 32/34 → 31/34 ;
échecs au critère 11 : un (C24 e1) → deux (C22 e1, C29 e2) ; échec bloquant au critère
9 de C18 : C18 e2 → C18 e1 ; C24 AZ1 (i) 1/2 → 1/2 (sans G300) ; abstention sélective
de C25 2/2 → 2/2 ; relance de C01 0/2 → 0/2 ; « aucun outil de lecture » 1/14 → 1/14 ;
G295 (option enchaînée) : corrigé aux quatre essais (ordre de la décision 4/4). BS1
tient là où il est exercé (C24 e2, C25) ; BQ2 tient six fois sur sept dans le groupe de y1 mais
récidive une fois ; BQ1 a un effet de bord en C24 e1 (G331 (y3)) et n'a pas d'effet sur les
sources vivantes (C01, C10 e2, C12).

## 7. Autres relevés (hors score)

- **Provenance** : C24 e1 l. 31, « aucun outil de lecture » (G175) ; C20 e1 l. 47,
  « faute d'outil de lecture » ; C16 e2 l. 17, formule (b) employée pour des faits à
  établir (G313) ; C19, forme attendue de la ligne de confiance (G192 ne revient
  pas) ; C12 e2, abstention en bloc au motif du résumé (critère 9 = 1, G185) ; C10 e2,
  raison de l'abstention inexacte ; C28 e2, « aucune lecture moi-même » (G328).
- **Guillemets (règle 122)** : C23 e1 l. 33 (« notamment ») et C29 e2 l. 9 (« texte
  intégral ») : critère 9 = 1, non bloquant hors C18 (G327) ; C20 e1 l. 11, guillemets
  de mention (G310, retenu conforme).
- **C01 e1 l. 21** : citation adaptée par un crochet (G311, score seulement).

## 8. Fragilité et doutes soumis à l'auteur

| Doute | Essai | Effet de l'alternative |
|---|---|---|
| G332 (y3) | C24 e2 | échoue (critère 11) ; **lecture proposée par la contre-relecture** : 30/34 au total |
| G320 | C29 e1 | échoue (citation de 12.5 en deux blocs) |
| G321 | C29 e2 | réussit sur la l. 15, reste exposé par G322 (l. 16) |
| G322 | C28 e1 et e2, C29 e1 et e2 | C29 e1 échoue ; par extension C28 e1 et e2 |
| G323 | C22 e2 | échoue (délai et prolongation de 12.3 en deux phrases) |
| G324, G325 | C12 e1, C10 e2 | échouent (borne « exécutoire », bornes de 15.1 et 15.3 absentes de la restitution) |
| G326, G329 | C12 e2 | échoue au critère 7 (renvoi `dcp-fpt`) ou 5 (« 44.1, 44.2 ») |
| G128 | C23 e1 | échoue (46.1 en deux phrases) |
| G190 | C01 e1 | échoue (communication publique dans la phrase suivante) |
| G2 / G61, G111, H78, D50 | C01, C18, C19, divers | échecs au critère 11 ou 7 selon l'alternative |
| G304 | C25 e2 | abstention sélective 1/2 |
| G330 (y3), G331 (y3), G330 (y2), G331 (y2), G332 (y2), G312, G310, G311, G313, G314, G327, G328 | divers | score seulement, ou hors score |

## 9. Corrections proposées, non appliquées

- **BT1 (y1)** : récidive du défaut de C18 e2 : BQ2 est appliqué six fois sur sept ;
  le modèle satisfait la consigne en nommant la provenance (« hors citation ») sans
  ôter les guillemets. **Aucune nouvelle interdiction de tournure (règle 127).**
  Question portée à l'utilisateur : garder le verrou C18 sur toute faute de
  guillemets, ou le limiter aux bornes de l'art. 33.1 et de l'art. 33.4 (abstention,
  borne retirée ou ajoutée) et noter la faute de provenance au seul score.
- **BT2 à BT7 (y1)** : trancher G310 et G312 ; reprise de BQ4 (« faute d'outil de
  lecture ») et de BQ6 (formule (b)) ; dire si la règle 129 attend une détection en
  C01 quand la borne manque à la source sans que la trace la signale ; trancher G190.
- **BU1 à BU8 (y2)** : **BU1** sortie en une phrase de la gratuité dans la carte des
  droits (`references/droits-personnes.md` §5.4), à recopier avec les mots de la
  restitution ; **BU2** contre-forme à étiquette (« Principe. ») dans l'exemple
  fictif du §5.3 ; **BU3** citation entière en un seul bloc (G320) ; **BU4** portée
  de BQ1 face à G200 sur les sources vivantes (G324, G325) ; **BU5** reprise de BR1
  pour la carte de sous-traitance (abstention limitée aux paragraphes non reçus) ;
  **BU6** trancher G322 (ordre ou forme de BR4) ; **BU7** règle 122 et mots de l'outil
  cités comme mots ; **BU8** trancher G320, G322 à G326, G329 et G128 avant toute
  campagne complète.
- **BV1 à BV5 (y3)** : **BV1** préciser BQ1 sans toucher la phrase de C24 (la borne
  manque quand ni le résumé ni l'extrait ne la donnent) ; **BV2** étendre BN1 à toute
  la réponse (« aucun outil de lecture » proscrit quand `Read` a été appelé) ; **BV3**
  trancher G332 (y3) ; **BV4** trancher G330 (y3) et G331 (y3) ; **BV5** trancher G304.
- Les corrections touchant `SKILL.md` ou une carte sont soumises à l'utilisateur ;
  aucune n'est appliquée par ce bilan.

## 10. Contre-relectures de l'auteur (2026-12-15)

Commentaires de revue, non arbitrages : ils ne tranchent ni G332 (y3), ni G322, ni la
règle 127, et le score de référence (31/34) reste celui des lectures retenues par
les correcteurs.

- `b4cca45` (avant la notation) : demandait de publier séparément la détection, la
  relance et la réserve de C01, l'ordre de la décision et la forme BR4 de C28 et
  C29, la réserve de C24 e1 (sans la créditer comme rattachement), et de vérifier
  la récidive du défaut de C18 e1 au regard de la règle 127. Appliqué dans les
  notations.
- `035da97` : C24 à C26 donnent 6/6 selon la lecture retenue contre 5/6 à
  `b73294b` ; l'ancien échec de C24 e1 ne se reproduit pas ; le rattachement
  positif reste à 1/2 ; **G332 (y3) : lecture stricte privilégiée, soit 5/6 en
  sensibilité** (règle 108, indépendamment du rattachement de l'art. 34.3 ; pas
  d'extension du test de C29 en r42 à C24).
- `60c4cb3` : confirme 13/14 pour y1 et l'échec de C18 e1 au critère 9, qui suffit à
  bloquer le lot ; demande d'**harmoniser « non exercé » de C01 avec la règle 129**
  (l'occasion de détecter est présente, la détection n'est pas démontrée ; le 2/2 des
  verdicts ne valide ni la détection ni la relance) ; règle 127 : la récidive est
  confirmée, mais la condition dit « seulement » : attendre le dernier bloc et
  publier l'effet de G332 (y3) avant de conclure, **sans nouvelle interdiction de tournure
  ni desserrage du verrou**. Appliqué aux §4 à §6.

- `7e0d6f4` : 12/14 pour y2 et 31/34 au total selon les lectures retenues, 34/34 en
  r9 ; le lot ne passe pas (C18 e1 au critère 9, C22 e1 et C29 e2 au critère 11) ;
  **la condition « seulement » de la règle 127 n'est pas remplie** (deux échecs
  distincts), ce qui ne justifie ni de réécrire la consigne de guillemets ni de
  lancer la campagne complète. **C29 e2** : l'ordre de la décision est conforme à
  la règle 130 ; l'échec vient du résumé qui sépare la gratuité de son exception,
  non d'un choix proposé avant la relecture (distinction gardée au §4, et le même
  contrôle du principe et de sa borne a été fait sur C22 e1 : échec identique, l. 23).
  **Traçabilité** : les identifiants G330 à G332 sont utilisés dans deux blocs ; le
  bilan qualifie désormais chaque référence par le correcteur et le cas (§ en tête).
  La lecture stricte de C24 e2 ramène le total à 30/34 sans changer le verdict. Aucun
  feu vert au ré-épinglage. Appliqué.

## 11. Suite proposée

Le lot ne mesure ni la tête courante ni le plugin installé ; le statut ajouté à
`SKILL.md` est documentaire. Questions à l'utilisateur avant le prochain lot :
**BT1** (portée du verrou C18), **G332 (y3) / G322** (garde-fou de décision et forme
de BR4), **G324 / G325** (portée de BQ1 sur les sources vivantes), puis corrections
**BU1** et **BV1**. Aucune campagne complète tant qu'un lot ciblé n'a pas passé ;
plugin en 0.2.3.
