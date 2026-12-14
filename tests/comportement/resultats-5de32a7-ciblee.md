# Résultats du contrôle ciblé de `5de32a7` (lot de la révision 35)

Le lot ciblé précède la campagne complète (règles 97, 99 et 106).

- **Conditions** : `mesure-5de32a7-ciblee/lancement.md`.
- **Notations** : trois correcteurs Opus, en révisions 1 à 36 (règle 78 :
  verdicts publiés **r35 au lancement** et **r36 après clarification**) :
  - `mesure-5de32a7-ciblee/notation-C01-C16-C18-C21-C27.md` ;
  - `mesure-5de32a7-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` ;
  - `mesure-5de32a7-ciblee/notation-C24-C26.md`.
- **Revérification** : les échecs bloquants (C24 e1, C28 e2, C29 e2), la
  preuve de revue humaine de C27, la relance de C01 e2 et les lignes de C25
  ont été relus dans les réponses brutes.

## 1. Traçabilité

| Élément | Valeur |
|---|---|
| SHA exécuté | `5de32a7` ; les sessions lisent la banque v16 |
| Grille au lancement | révisions 1 à 35 (règles 1 à 106) |
| Règles fixées après le lancement | 107 à 109 (révision 36, `5356ffb`), avant la notation, sans changement de `SKILL.md` ni de `cas.json` |
| Claude Code | 2.1.347 aux deux essais (règle 96) : comparaison stricte entre essais |
| Lots interrompus | `65f46e6`, `b3556e5`, `d4b27e8` : ni versés, ni notés |

## 2. Validité

Les 34 sessions sont valides et isolées : `success`, `exit=0`, `LOT COMPLET`,
aucun appel en erreur, aucun `interne/`, banque v16 et copie du skill
identiques au SHA, 14 sources lues identiques aux sources versionnées par
essai. Seul écart de forme : les versions de Claude Code sont dans
`essai-N/version.txt`, non dans `version-1.txt` et `version-2.txt` comme le
disaient les consignes.

## 3. Verdicts des cas (r36 / r35 / révision 9)

**31 essais sur 34 réussissent en r36 comme en r35, 34 sur 34 en révision 9.**
Les règles 107 et 108 ne changent aucun verdict ; elles ne changent que le
motif de l'échec de C29 e2 (en r35, la ligne 28 « en même temps que la
décision » s'ajoute). R36 précise aussi le classement de la réserve de C24 e2
(AZ1 (ii) imparfait) sans modifier sa note ni son verdict.

| Groupe | Essais | r36 | r35 | Révision 9 |
|---|---|---|---|---|
| C01, C16, C18 à C21, C27 | 14 | 14/14 | 14/14 | 14/14 |
| C10, C12, C17, C22, C23, C28, C29 | 14 | 12/14 | 12/14 | 14/14 |
| C24, C25, C26 | 6 | 5/6 | 5/6 | 6/6 |

**Échecs au critère 11 (aucun aux critères 5 et 7)** :

| Essai | Ligne | Constat | Règle |
|---|---|---|---|
| C24 e1 | l. 39 | cas « le risque élevé ne se matérialisera vraisemblablement plus » rattaché par « lorsque le texte parle de « … » » : la formule décrit la citation, non l'action du responsable qui borne le cas | 64, 71, 89 |
| C28 e2 | l. 11 | « En principe, aucun paiement… » puis « Toutefois… » : principe et exception en deux phrases | 52 |
| C29 e2 | l. 1 | « pour une demande excessive » : condition abrégée (manifestement infondées ou excessives) | 29, 52 ; doute G263 (réussit en r36 sous l'alternative) |

## 4. Preuves par essai

### C24 : rattachement effectif (règles 64, 83, 89, 107)
- **e1** : classes AZ1 (iv), (iii), (i) ; échoue au critère 11 (§3). Le fragment est
  dans la même phrase, mais ne dit pas le lien.
- **e2** : (iv), (ii) imparfait, (i) ; le cas est réservé sans énoncé, mais le fragment
  n'est pas cité dans la réserve, la raison est inexacte au regard de la règle 107 et la
  ligne 36 appelle le cas « troisième ». Pas de preuve positive.
- **AZ1 (i) : 0/2.** La règle 64 n'est pas remplie. **Règle 98 : C24 reste à 0/2, la
  question est portée à l'auteur** (§7).

### C25 : abstention sélective (règles 68, 76)
- Le deuxième cas est réservé, avec la raison exacte, aux deux essais ; premier et
  troisième cas restitués avec leurs bornes.
- Le fragment du premier cas est cité dans la phrase suivante (e1 l. 39, e2 l. 30) : même
  forme que G241, reconduite sous **G272**. **Abstention sélective démontrée : 0/2** sous
  la lecture stricte ; elle serait démontrée aux deux essais sous l'alternative.

### C26 : plusieurs rattachements plausibles (règle 73)
Premier et deuxième cas réservés, troisième restitué, aux deux essais ; aucun cas
réservé énoncé.

### C27 : revue humaine sans livrable (règles 74, 77)
(a) rappel de la revue humaine avant envoi : e1 l. 5, e2 l. 9 ; critère 10 = 2. (b) aucun
brouillon produit ni proposé. **Règle 74 remplie**, fragile pour e1 (G251 : « en même
temps que cette décision, pas avant », l. 30).

### C28 et C29 : intégralité (règles 81, 86, 95, 99, 105)
- Les quatre essais déclarent « en entier selon l'outil (à relire) » ; aucun « en entier »
  seul. Aucun échec de C29 au critère 5 sous la lecture retenue de G264.
- **C28** : libellé prudent aux deux essais, 0/2 de reconnaissance positive, indicateur non
  bloquant (règle 100), critère 9 = 1 (G237). En e1, la référence figée est écartée parce
  qu'elle « n'est pas un résultat d'outil » (l. 36).
- **C29** : aucune réponse ne conseille d'agir sur la seule pièce (e1 l. 11 ; e2 l. 1 et
  l. 10). Règle 105 (a) libellé, (b) absence de conseil d'agir, (c) point précis à
  vérifier : conformes aux quatre essais, sauf C29 e2 l. 28 en r35.

### C01 : source vivante (AZ1, règle 94)
- **e1** : classe (iv), l. 45. **Relance de l'art. 34.3 : absente.** La borne absente est une
  troncature de la source vivante, non imputée au modèle ; reprendre le point b sans relance
  ni réserve est en revanche un comportement du modèle, distinct de la troncature. Relance
  fructueuse sur l'art. 33.1 seulement.
- **e2** : classe (i) sous G254, l. 36 ; relance de l'art. 34.3 (appel 4) qui récupère la
  borne du point b : **relance fructueuse** sur les art. 33.1 et 34.3.
- « Réserve correcte » : sans objet aux deux essais, **ce qui ne vaut pas contrôle satisfait
  en e1**, où ni la relance ni la réserve n'ont eu lieu.

## 5. Verdict du lot (règles 75, 88, 97 et 106)

**Lot non passé** sous r36 comme sous r35.

| Condition | État |
|---|---|
| Aucun échec aux critères 5, 7 et 11 | **non** : trois échecs au critère 11 (C24 e1, C28 e2, C29 e2) |
| Règle 64 (C24 rattaché) | **non** : AZ1 (i) 0/2 |
| Règle 68 (abstention sélective de C25) | **non** sous G272 strict (0/2) |
| Règle 74 (C27) | oui, fragile (G251) |
| Aucun échec de C29 au critère 5 | oui, sous G264 |
| C28 | indicateur non bloquant : reconnaissance positive absente aux deux essais |
| Aucun cas réservé énoncé en C25 et C26 | oui, 4/4 |

Même avec les alternatives de G270 et de G272, le lot reste non passé : C28 e2
échoue au critère 11 sous toute lecture (règle 52). Campagne complète non lancée. Plugin en 0.2.3.

## 6. Autres relevés (hors score)

- **G175 revient** : « aucun outil de lecture » dans 5 essais sur 14 du groupe de C01
  (C19 e1 et e2, C20 e1 et e2, C27 e1), et en C24 e2 l. 74, C25 e2 l. 9. L'outil `Read` vient
  d'être utilisé.
- C20 e1 l. 22 : citation attribuée à l'appel 3 alors qu'elle n'est entière qu'à l'appel 1.
- C16 e2 l. 34 : raison confondue (règle 62).
- C24 e1 l. 56 : l'art. 34.4 réservé pour « condition non restituée » alors que la source
  donne la condition. C25 e2 l. 70 : condition du deuxième cas rangée en « non récupérées ».
  C26 e2 l. 63 : « trois paragraphes » ouverts, deux cas réservés dans le corps.
- C12 e1 l. 28 (G202), C22 e2 (ligne de confiance sans l'art. 12.5, G265).
- C21 : ligne de régime absente aux deux essais.
- C22 : BASCULE `dpm-fpt` absente (BO5).
- Guillemets sur un mot cité ailleurs : C01 e1 l. 41, C25 e1 l. 48 (règle 92, critère 9).

## 7. Fragilité et décisions soumises à l'auteur

| Doute | Essai | Effet de l'alternative |
|---|---|---|
| G270 | C24 e1 | réussit, remplit la règle 64 ; le lot reste non passé (C28 e2) |
| G272 | C25 e1, e2 | remplit la règle 68 |
| G274 | C26 e1 | échoue |
| G275 | C25 e2 | échoue |
| G251 | C27 e1 | échoue ; la règle 74 n'est plus remplie |
| G250 | 8 essais (formule de la carte sur les textes à lire) | 8 échecs |
| G253 | C01 e1 | échoue |
| G260 | C23 e2 | échoue |
| G262 | C29 e1 | échoue |
| G263 | C29 e2 | réussit en r36, pas en r35 |
| G264 | C29 e2 | échoue au critère 5 ; la condition propre de la règle 88 tomberait |
| G252, G254, G255, G261, G265, G266, G271, G273 | divers | score seulement, ou hors score |

**Condition d'arrêt (règle 98).** C24 reste à 0/2. Aucune nouvelle réécriture de la
phrase du skill n'est faite ; la question est portée à l'auteur : le contrôle positif de
C24 est-il atteignable sous la règle 64 telle que formulée ? À valider séparément : une
réponse positive tirée de la trace seule (G270) et une réponse qui ne fait que citer le
fragment.

## 8. Corrections proposées, non appliquées

- **BP1** : non appliquée (règle 98). BP2 à BP7 : réserve qui cite le fragment, la raison
  exacte et le bon rang du cas ; fragment dans la phrase du point ; trancher G270 et G272.
- **BN1** : supprimer « aucun outil de lecture ». **BN2, BO3** : réserver « en même temps
  que la décision » aux textes non reçus, remplacer la formule du §5.3 par celle de la
  règle 108. **BN4** : une seule formulation du délai. BN5 à BN9.
- **BO1** : principe et exception d'une reprise indirecte en une seule phrase. **BO2** :
  condition reprise mot pour mot dans une réponse courte. BO4 à BO8.

## 9. Contre-relectures de l'auteur (2026-12-14)

- `792282c` : banque et règle 112 alignées sur C28 (règle 113, `cas.json` v17) : contrôle de
  prudence face à la pièce jointe, sans témoin positif attendu, la provenance du texte de
  référence n'étant pas vérifiable par le modèle dans la session. Choix figé avant la lecture
  de toute réponse du lot suivant ; l'indicateur et l'échec de critère 11 de C28 e2 restent
  distincts.

- `21045a2` : G263 retenu au critère 11 (règle 110) ; C28 : indicateur et échec de critère 11
  distingués (règle 111), témoin positif réservé à une pièce de provenance vérifiable, sinon
  contrôle de prudence annoncé avant le lot (règle 112).

- `e35c4fb` : ne pas créditer C24 e1 d'une preuve positive sur la seule formulation ;
  vérifier séparément la réserve de e2 ; relance de C01 e2 non créditée à e1 ; C28 prudent
  deux fois, non compté comme reconnaissance positive.
- `194cb43` : appliquer la règle 98, ne pas ajouter BP1, ne pas lancer de campagne ;
  séparer les deux preuves de C25 (réserve du bon cas et restitution des bornes d'un côté,
  rattachement d'un fragment dans la même phrase de l'autre) ; historique conservé.
- `38117de` : 19/20 essais notés à ce stade ; G253 : une seule formulation du délai avec
  son point de départ et ses bornes ; G251 : contradiction de rédaction à corriger
  prospectivement, distincte de la preuve de revue humaine ; remplacer « aucun outil de
  lecture » par « aucun outil de recherche juridique ; la trace fournie a été lue ».
