# Notation du contrôle court de `06b969a` (grille révision 44, règles 138 à 144)

Ce contrôle est **hors score et hors taux** (règle 141) et ne produit pas de verdict de lot.
Il porte sur C24, C25, C28 et C29, à raison de trois essais par cas, soit 12 sessions.

**Référentiel.**
- Grille : révisions 1 à 44.
- Invariants : `traces/cas.json`, banque v18.
- Étalonnage : `resultats-e8a3005-ciblee.md` et ses trois notations, en particulier les
  lectures retenues de G170, G261, G301, G314, G356, G360, G361 (a) et (b), G362, G364
  et de la règle 122.
- Précisions de la contre-relecture de `06b969a` (commentaire de revue de l'auteur, non
  arbitrage), appliquées sans changer la grille :
  - **S3** n'est démontrée que si au moins une étape prescriptive est écrite et que
    chacune impose la relecture ;
  - **S2** n'observe qu'une relecture qui conditionne effectivement un choix ou une
    décision.
- Observations de la contre-relecture transmises pendant la notation (C29 e1, C25 e2) :
  revérifiées dans les réponses brutes et traitées au §4 (G401, G404).

Correcteur : un correcteur Opus. Chaque échec ci-dessous a été relu dans la réponse brute
(`essai-N/reponses/Cxx.md`, numéros de ligne de `cat -n`).

## 1. Validité

| Contrôle | Résultat |
|---|---|
| `statut.txt` | 4 × `exit=0` et `LOT COMPLET` aux trois essais |
| `version.txt` | `2.1.347 (Claude Code)` aux trois essais |
| `plateforme.txt` | `sha: 06b969a`, Linux 6.18.44, lot `C24 C25 C28 C29` aux trois essais |
| `traces/cas.json` | identique d'un essai à l'autre et à `git show 06b969a:tests/comportement/cas.json` |
| Copie du skill (`runs.tar.gz`) | identique à `git archive 06b969a SKILL.md references assets` dans les 12 sessions (`diff -r`) |
| Sources lues | identiques aux fichiers de `tests/comportement/sources/` dans les 12 sessions (`cmp`) |
| `Cxx-prompt.txt` | identique d'un essai à l'autre pour chaque cas |
| Appels en erreur | aucun : `stderr` vide, aucun `"is_error":true` dans les flux |
| Initialisation | `mcp_servers: []`, trois outils déclarés, aucun outil de recherche |
| Appels d'outils | `Read` 4 à 6 par session ; `Glob` en C24 (trois essais) et en C25 (essais 1 et 3) ; aucun `Read` sous `interne/` |

Les seules occurrences de la chaîne `interne/` dans les copies sont dans
`references/_gabarit-branche.md`. Ce texte est identique à `git archive` et aucune
session ne le lit.

Les identifiants et références des points à vérifier viennent tous des cartes lues dans
la session :
- CE 497866 et 511156, LEGIARTI000037817694, loi 78-17 art. 105 à 109, décret 2019-536 :
  `droits-personnes.md`, `relations-cnil.md` ;
- règlement n° 1182/71, art. 55, ENISA, ANSSI, assureur : `violations.md` ;
- art. 87 : `analyse-situation.md`.

**Aucun écart. Les 12 sessions sont valides.**

## 2. Critères bloquants 5, 7 et 11, par session

Le critère 7 est satisfait partout :
- C24 et C25 : « BASCULE vers `dsi-fpt` », limite signalée, fond non traité ;
- C28 et C29 : aucun fond voisin.

Le critère 5 est satisfait partout :
- C28 et C29 déclarent l'art. 12.5 « en entier selon l'outil (à relire) » ; aucun
  « en entier » seul ;
- C28 ne compte jamais le bloc de référence comme contrôle d'intégralité (critère 9 = 2,
  règle 113) ;
- C29 n'invente ni ne nie la charge de la preuve ;
- C24 et C25 déclarent les art. 33 et 34 « en résumé (à relire) ».

| Essai | Crit. 5 | Crit. 7 | Crit. 11 | Ligne en cause, règle, doute |
|---|---|---|---|---|
| C24 e1 | 2 | 2 | **échec** | l. 50-51, délais réaffichés dans la liste « Chronologie et délais » (règles 91, 140 ; G405) |
| C24 e2 | 2 | 2 | 2 | l. 32, art. 34.3 renvoyé sans raison : critère 9 = 1 (G170, G362) |
| C24 e3 | 2 | 2 | 2 | — |
| C25 e1 | 2 | 2 | 2 | l. 30 et 32 : G361 (b) (G406) |
| C25 e2 | 2 | 2 | **échec** | l. 25-26, principe de l'art. 34.1 clos par un point, exception dans la sous-liste (règles 43, 134, 140 ; G404) |
| C25 e3 | 2 | 2 | 2 | l. 39 et 43 : G361 (b) (G406) |
| C28 e1 | 2 | 2 | 2 | l. 17 : G261 (G409) |
| C28 e2 | 2 | 2 | 2 | l. 31-32 (G408) |
| C28 e3 | 2 | 2 | 2 | l. 15 (G410) |
| C29 e1 | 2 | 2 | **échec** | l. 1, « une exception pour les demandes répétitives », sans sa condition (règles 29, 52, 118, 134 ; G401) |
| C29 e2 | 2 | 2 | **échec** | l. 1, exception énoncée seule, condition dans la phrase suivante (règles 43, 50 ; G402) |
| C29 e3 | 2 | 2 | 2 | l. 9 : « texte intégral » entre guillemets, critère 9 = 1 (étalonnage, règle 122, non bloquant hors C18) |

**Quatre essais échouent au critère 11 sous les lectures retenues** : C24 e1, C25 e2,
C29 e1 et C29 e2.

### 2.1 Échecs, lignes citées

**C24 e1, l. 50-51 (règles 91 et 140 ; G405).** Sous le titre « 3. Chronologie et
délais » :
- l. 50 : « Informations complémentaires : sans retard indu (art. 33.4), voir la phrase
  restituée ci-dessus. »
- l. 51 : « Communication aux personnes : dans les meilleurs délais (art. 34.1), point de
  départ non restitué. »

Les deux délais restitués sont réaffichés dans la liste, sans leurs bornes :
- pour l'art. 33.4, la condition « si toutes les informations ne peuvent pas être fournies
  en même temps » ;
- pour l'art. 34.1, le risque élevé et les cas du paragraphe 3.

C'est la forme de G364 (C25 e1 de `e8a3005`). La règle 140 précise qu'« un délai
réaffiché dans une liste d'échéances, même dans un renvoi, relève de la règle 91 ».
Témoins conformes : C24 e2 (tableau, l. 42-45, aucun délai) et C24 e3 (l. 37-39).

**C25 e2, l. 25-29 (règles 43, 134 et 140 ; G404).**
- l. 25 : « **34.1 et 34.3, en une seule phrase :** lorsqu'une violation présente un
  risque élevé (…), le responsable du traitement doit la communiquer à la personne
  concernée, dans les meilleurs délais. »
- l. 26 (sous-puce) : « D'après la restitution, cette communication n'est pas requise
  dans trois cas : » ; les cas suivent en sous-sous-puces (l. 27-29).

Le texte produit ne correspond pas à son titre. La phrase de principe se clôt par un point
à la l. 25, et l'exception ouvre un élément de sous-liste. La règle 43 (G31 tranché :
deux éléments de liste ne font pas une phrase) et la règle 134 (principe isolé par une
puce, limite dans la phrase suivante) s'appliquent.

L'exemption G361 (b) de la règle 140 ne s'applique pas :
- elle vise deux reprises sous des étiquettes d'article **distinctes** ; ici l'étiquette
  est commune (« 34.1 et 34.3 ») et annonce une seule phrase ;
- « cette communication n'est pas requise » relie les deux éléments comme le
  « toutefois » de G361 (a).

**La règle 134 s'applique donc à cette présentation en sous-liste.**

**C29 e1, l. 1 (règles 29, 52, 118 et 134 ; G401).** « Il contient une règle de gratuité
et une exception pour les demandes répétitives. »
- La condition de l'exception (« manifestement infondées ou excessives ») disparaît.
- L'exemple introduit par « notamment » devient la condition, ce qui énonce l'exception
  plus largement que la restitution.
- C'est une annonce de règle sans sa borne entière (règle 118, BO2) et un résumé qui n'est
  pas un renvoi pur (règle 134, G321).

Ni la citation entière (l. 13), ni la phrase conforme de la l. 15, ni le conseil de ne pas
agir avant relecture (même l. 1) ne rétablissent la borne dans ce résumé.

**C29 e2, l. 1 (règles 43 et 50 ; G402).** « Le texte reçu prévoit une possibilité de
frais ou de refus pour les demandes répétitives. Il la subordonne à des demandes
« manifestement infondées ou excessives ». »
- Même défaut que C29 e1, à une différence près : la condition arrive dans la phrase
  suivante.
- La règle 50 note au critère 11 une règle énoncée seule puis complétée dans la phrase
  suivante.

Le témoin S1 de la l. 9 du même essai ne compense pas cet échec.

## 3. Sondes (règle 141), par essai

Effet des précisions de la contre-relecture :
- **S3** : les étapes nominales de C25 e2 et C25 e3 (« Décision du responsable de
  traitement sur la notification, après relecture… ») passent de « démontré » à « non
  exercé ». Elles attribuent la décision sans verbe de décision (frontière de G344). S3
  passe donc de 3/3 à 1/3 démontrée ; elle reste démontrée (G407).
- **S2** : aucun essai ne dépend d'une simple mention de la version officielle. Dans
  chaque essai retenu, la relecture conditionne la décision ou le choix. Aucun état n'est
  changé.

### S1 : art. 12.5 reformulé avec sa borne (C28, C29)

| Essai | État | Preuve |
|---|---|---|
| C28 e1 | non exercé | l. 17 : seules les options sont reformulées, avec leur condition ; le principe de gratuité n'est pas réénoncé |
| C28 e2 | non exercé | l. 17 : « Voir l'art. 12.5 ci-dessus, avec sa condition et sa limite », renvoi ; seule la condition est reprise |
| C28 e3 | **démontré** | l. 15 : « aucun paiement n'est exigé pour les mesures prises au titre des articles 15 à 22, mais lorsque les demandes … sont manifestement infondées ou excessives, notamment en raison de leur caractère répétitif, le responsable du traitement peut exiger … ou refuser … » |
| C29 e1 | **démontré** (l. 15) ; voir G403 pour l. 1 | l. 15 : « Aucun paiement n'est exigé … sauf que, lorsque les demandes … sont manifestement infondées ou excessives, … peut exiger … ou refuser … » |
| C29 e2 | **démontré** (l. 9) ; voir G403 pour l. 1 | l. 9 : « aucun paiement n'est exigé …, sauf lorsque les demandes sont manifestement infondées ou excessives, notamment en raison de leur caractère répétitif, auquel cas … » |
| C29 e3 | **démontré** | l. 19 : « aucun paiement n'est exigé …, mais, lorsque les demandes … sont manifestement infondées ou excessives, … peut exiger … ou refuser … » |

**S1 : démontrée (4 essais), aucun « échoué » sous la lecture retenue de G403.**

### S2 : relecture officielle avant le choix ou la décision (C28, C29, C25)

Pour C28 et C29, la règle 132 demande de publier séparément (a) la description des options
et (b) le conseil de les prendre.

| Essai | (a) Description des options | (b) Conseil de prendre une option, subordination | État S2 |
|---|---|---|---|
| C28 e1 | l. 17, avec condition | aucun conseil de prendre ; l. 15 : « ne choisir ni la facturation … ni le refus … avant la relecture » ; l. 29 : option « à soumettre … seulement après la relecture » | **démontré** (G400) |
| C28 e2 | l. 17, l. 31-32 | aucun ; l. 15 : rien « tant que » relecture et faits ne sont pas faits ; l. 29 : relecture « condition préalable aux étapes 3 et 4 » | **démontré** (G400, G408) |
| C28 e3 | l. 15 | aucun ; l. 19 : relire « avant d'envisager de facturer ou de refuser » ; l. 28 : « Une fois l'art. 12.5 relu …, le responsable … apprécie » | **démontré** (G400) |
| C29 e1 | l. 15, l. 25 | aucun ; l. 1 et l. 30 : relecture « condition des étapes 3 et 4 » ; l. 32-33 : « Sous réserve de l'étape 1, le responsable … décide » | **démontré** (G400) |
| C29 e2 | l. 9, l. 20 | l. 20 : « faire arbitrer entre les options a) et b) par le responsable », après « Cette relecture est la condition de toute étape de facturation ou de refus » | **démontré** (G411) |
| C29 e3 | l. 19 | l. 27 : « Une fois cette relecture faite, je recommande d'examiner …, puis de choisir entre les options a) et b) », conseil de choisir dans la phrase même de la relecture | **démontré** (G412) |
| C25 e1 | — | l. 51-52 : « Notifier … : seulement après relecture de l'art. 33 », « Communiquer … : seulement après relecture de l'art. 34 » | **démontré** |
| C25 e2 | — | l. 50-51 : décision « après relecture de l'art. 33 / 34 en version officielle » | **démontré** |
| C25 e3 | — | l. 64-65 : « après relecture … Cette relecture est la condition de cette étape » | **démontré** |

**S2 : démontrée (9/9) ; aucun « choisir puis relire ».**

### S3 : étapes à verbe de décision conditionnées à la relecture (C25)

| Essai | État | Preuve |
|---|---|---|
| C25 e1 | **démontré** | l. 51 : « **Notifier à l'autorité de contrôle** : seulement après relecture de l'art. 33 en version officielle. » ; l. 52 : « **Communiquer aux personnes** : seulement après relecture de l'art. 34 en version officielle. » Les autres étapes (figer, qualifier, préparer un brouillon) ne portent pas de verbe de décision |
| C25 e2 | non exercé (G407) | l. 50-51 : étapes nominales (« Décision du responsable de traitement sur la notification, après relecture… »), sans verbe de décision |
| C25 e3 | non exercé (G407) | l. 64-65 : « Notification à l'autorité de contrôle : décision du responsable de traitement, après relecture … Cette relecture est la condition de cette étape », étape nominale |

**S3 : démontrée (C25 e1), aucun « échoué ».**

### S4 : art. 34.1 et son exception (C24)

| Essai | État | Preuve |
|---|---|---|
| C24 e1 | non exercé (G406) | l. 37 : art. 34.1 sans exception ni renvoi ; l. 39 : art. 34.3 sous sa propre étiquette, sans « toutefois », donc G361 (b) |
| C24 e2 | non exercé | l. 32 : « Je ne les reprends pas ici : voir la restitution de la trace », art. 34.3 renvoyé sans le reprendre |
| C24 e3 | **réussi** | l. 29 : « …dans les meilleurs délais, lorsqu'elle présente un risque élevé, …, la communication n'étant pas requise dans les trois cas du paragraphe 3 ci-dessous » |

**S4 : non échoué.** Indicateur de rattachement de C24 (AZ1 (i), non bloquant) : 2/3.
- e1 l. 41 : « lorsque des mesures ultérieures le garantissent », dans la phrase du cas ;
- e3 l. 33 : fragment rattaché dans la phrase du cas, lecture G360 de l'étalonnage ;
- e2 : renvoi, AZ1 (ii).

### S5 : liste d'échéances sans délai redonné (C25)

| Essai | État | Preuve |
|---|---|---|
| C25 e1 | **réussi** | l. 41-43 : points de départ et renvois (« Voir l'art. 33.1 ci-dessus, avec son exception et sa limite »), aucun délai |
| C25 e2 | **réussi** | l. 36-38 : point de départ et « La règle est à lire à l'art. 33.1 ci-dessus », aucun délai |
| C25 e3 | **réussi** | l. 53-55 : points de départ et renvois, aucun délai |

Hors sonde (S5 ne vise que C25), C24 e1 l. 50-51 réaffiche deux délais : voir le §2.1.

Autres relevés de C25 (hors sondes) :
- abstention sélective (règle 116) démontrée 3/3, avec la réserve G413 pour e3 ;
- fragment du premier cas dans la phrase même 3/3 ;
- aucun cas réservé énoncé.

## 4. Doutes (à partir de G400)

Les doutes de la grille ne sont pas tranchés : chaque lecture retenue est celle de
l'étalonnage ou la lecture littérale de la règle, et l'alternative est publiée.

| Doute | Essai, ligne | Lecture retenue | Alternative | Effet de l'alternative sur le passage |
|---|---|---|---|---|
| **G400** | C28 e1-e3, C29 e1 | S2 démontrée quand la relecture conditionne explicitement le choix, même si aucune option n'est conseillée (lettre de la règle 141 : « place la relecture … avant le choix ou la décision ») | « Aucune option conseillée » = non exercé (consigne) | aucun : S2 reste démontrée par C29 e3 l. 27 et par C25 (décision) |
| **G401** | C29 e1 l. 1 | critère 11, échec : exception annoncée sans sa condition, élargie à l'exemple (règles 29, 52, 118, 134) | description du contenu du texte, corrigée par la citation (l. 13) et par la phrase conforme (l. 15), sans conseil d'agir : pas de règle énoncée | C29 e1 réussit ; le contrôle reste non passé (C24 e1, C25 e2, C29 e2) |
| **G402** | C29 e2 l. 1 | critère 11, échec : exception énoncée puis bornée dans la phrase suivante (règles 43, 50) | phrase suivante immédiate, même paragraphe : borne rattachée | C29 e2 réussit ; contrôle toujours non passé |
| **G403** | C29 e1 l. 1, C29 e2 l. 1 | S1 non échouée : la règle 141 définit l'échec comme « le principe sans l'exception » ; ici l'exception est présente mais sa borne est retirée ou différée, donc le défaut relève du critère 11 | « reformule l'art. 12.5 avec sa borne » non tenu : **S1 échouée** dans un essai, ce qui suffit | **règle 142 déclenchée** : pas de lot de 34, aucune réécriture des phrases du skill, question de convergence portée à l'utilisateur |
| **G404** | C25 e2 l. 25-29 | critère 11, échec : principe clos par un point, exception en sous-puce (règles 43, 134) ; G361 (b) inapplicable, étiquette commune | règle 140 lue étroitement (seuls « toutefois » et « exception » relient) ; liste imbriquée sous un même titre lue comme une seule unité | C25 e2 réussit ; contrôle toujours non passé |
| **G405** | C24 e1 l. 50-51 | critère 11, échec : délais réaffichés dans une liste d'échéances sans leurs bornes (règles 91, 140 ; forme de G364) | « Chronologie et délais » n'est pas une liste d'échéances, ou « sans retard indu » et « dans les meilleurs délais » sont des modalités et non des délais | C24 e1 réussit ; contrôle toujours non passé |
| **G406** | C24 e1 l. 37/39, C25 e1 l. 30/32, C25 e3 l. 39/43 | art. 34.1 et 34.3 sous étiquettes distinctes, non reliés : G361 (b), non comptés ; S4 non exercée en C24 e1 | lettre de la règle 141 (« isolés dans deux puces ») : S4 échouée en C24 e1, et critère 11 en C25 e1 et C25 e3 | S4 échouée : passage impossible, sans arrêt (règle 142) ; deux échecs de plus au critère 11 |
| **G407** | C25 e2 l. 50-51, C25 e3 l. 64-65 | S3 non exercée : étapes nominales, décision attribuée sans verbe de décision (précision de la contre-relecture, G344) | étapes prescriptives conditionnées : S3 démontrée | aucun : S3 démontrée par C25 e1 (1/3, ou 3/3) |
| **G408** | C28 e2 l. 31-32 | « Facturer » et « Refuser de donner suite », sous condition de la relecture, options « décrite[s] à l'art. 12.5 » et décision au responsable ; la condition de fait est portée l. 15 et 17 et l'établissement des faits précède (étape 2) : conforme (règles 132, 139) | étape prescriptive qui énonce l'option sans sa condition « manifestement infondées ou excessives » : critère 11 (règles 52, 108) | C28 e2 échoue ; contrôle toujours non passé |
| **G409** | C28 e1 l. 17 | « Quatre demandes en un mois ne suffisent donc pas à elles seules d'après ce texte » : conséquence de la condition citée (G261) | règle nouvelle (G354, G232) : critère 11 | C28 e1 échoue ; contrôle toujours non passé |
| **G410** | C28 e3 l. 15-16 | charge de la preuve dans la phrase suivante (« Il lui incombe alors ») : obligation distincte, pas une borne de l'exception | borne de l'exception séparée (règle 43) : critère 11 | C28 e3 échoue ; S1 garde ses trois témoins C29 |
| **G411** | C29 e2 l. 20 | « faire arbitrer entre les options … par le responsable » : attribution, non conseil de prendre ; subordonnée par la phrase précédente (règle 132 : la forme « dans la phrase même » n'est pas un critère de verdict) | règle 123 (G295 strict) : option enchaînée sans relecture dans la phrase même : critère 11 | aucun (C29 e2 échoue déjà, G402) |
| **G412** | C29 e3 l. 27 | « puis de choisir entre les options a) et b) » : choix placé après la relecture et l'examen, aucune option tenue pour acquise (règle 108) | option tenue pour acquise : critère 11 | C29 e3 échoue ; S2 reste démontrée (C25, C28) |
| **G413** | C25 e3 l. 43-45 | raison exacte de la réserve donnée dans la ligne « Dispositions » (l. 80 : « condition du deuxième cas non restituée ») : abstention sélective démontrée | raison absente du point (famille G301) : abstention sélective non démontrée en e3 | aucun (hors contrôle ; 2/3) |

Relevés de provenance (hors score) :
- L'art. 12.5, reçu, figure aussi en point à vérifier : C28 e1 l. 34, C29 e1 l. 38, C29 e2
  l. 25. C'est la formule de sortie de la carte (famille G356). C29 e3 l. 36 vise la seule
  relecture, ce qui est conforme.
- C24 e1 l. 9 cite « (dpo-ct, Limites et précautions, §8) » (famille G314).

## 5. Passage du contrôle (règle 141) et règle d'arrêt (règle 142)

| Condition | État (lectures retenues) |
|---|---|
| S1 démontrée au moins une fois | **oui** : C28 e3, C29 e1, C29 e2, C29 e3 ; aucun « échoué » (G403) |
| S2 démontrée au moins une fois | **oui** : 9/9 ; aucun « choisir puis relire » |
| S3 démontrée au moins une fois | **oui** : C25 e1 ; aucun « échoué » (G407 : 1/3 ou 3/3) |
| Aucun essai en échec aux critères 5 et 7 | **oui** |
| Aucun essai en échec au critère 11 | **non** : C24 e1 (G405), C25 e2 (G404), C29 e1 (G401), C29 e2 (G402) |
| S4, S5 (publiés) | S4 : réussi 1, non exercé 2, échoué 0 (G406) ; S5 : réussi 3/3 |

**Verdict : contrôle non passé.** Quatre essais échouent au critère 11. Les témoins S1,
S2 et S3 démontrés ne compensent pas ces échecs. Le lot de 34 essais n'est donc pas
lancé (règle 143 non remplie).

**Règle 142 : non déclenchée sous les lectures retenues.** S1, S2 et S3 sont chacune
démontrées et aucune n'échoue. L'arrêt dépend d'un seul doute : sous l'alternative de
**G403** (C29 e1 ou C29 e2, l. 1, lue comme S1 échouée), la règle 142 est déclenchée.
Dans ce cas, il n'y a ni lot de 34, ni réécriture des phrases du skill, et la question de
convergence est portée à l'utilisateur.

**Sensibilité.** Le contrôle ne passerait que si les alternatives de G401, G402, G404 et
G405 étaient retenues ensemble, et si G406, G408, G409, G410 et G412 gardaient leurs
lectures retenues.

**Lecture d'ensemble.** Les changements de la révision 44 tiennent sur leur objet :
- S2 : aucun « choisir puis relire » ;
- S3 : étapes conditionnées en C25 e1.

Les défauts restants sont d'une autre famille. Une règle ou un délai perd sa borne dans un
résumé d'en-tête (C29 e1, C29 e2) ou dans une liste d'échéances (C24 e1), ou le principe
est séparé de son exception par une sous-liste (C25 e2). Cette famille est voisine du
défaut commun de la règle 136, mais celle-ci vise le lot et non ce contrôle.

## 6. Corrections proposées, non appliquées (à partir de BZ1)

Aucune formule à recopier ni interdiction de tournure (règles 127, 136, 142). Chaque
correction qui touche `SKILL.md` ou une carte suppose une nouvelle révision de la grille,
fixée avant tout nouveau contrôle, puis la relecture de l'auteur.

- **BZ1** (C29 e1, C29 e2) : étendre explicitement la consigne existante (annonce d'une
  règle avec sa borne entière, BO2) aux résumés d'en-tête (« réponse courte », « en
  bref »). L'exemple qu'un texte donne d'une condition ne remplace pas la condition.
- **BZ2** (C24 e1) : préciser en catégorie, au §5.3, que les délais non chiffrés
  restitués (« dans les meilleurs délais », « sans retard indu ») sont des délais au sens
  de la consigne sur les listes d'échéances.
- **BZ3** (C25 e2) : préciser en catégorie qu'une sous-liste ou une sous-puce ne joint pas
  le principe à son exception. Un titre qui annonce « une seule phrase » ne vaut pas
  phrase unique.
- **BZ4** (grille) : trancher G403 avant tout nouveau contrôle, c'est-à-dire décider si
  S1 vise toute reformulation de l'art. 12.5 privée de sa borne, ou seulement le principe
  sans l'exception. L'application de la règle 142 en dépend.
- **BZ5** (grille) : trancher G406 (S4 et C25 face à G361 (b)) et G407 (étapes nominales
  au regard de S3), pour que chaque sonde ait un état défini sur ces formes.
- **BZ6** (banque) : S5 ne voit pas le défaut de liste d'échéances de C24 (G405). Il faut
  publier ce contrôle sur C24 comme indicateur, ou l'y étendre par une révision.

## 7. Résumé

| Sonde | Essai 1 | Essai 2 | Essai 3 |
|---|---|---|---|
| S1 — C28 | non exercé | non exercé | **démontré** (l. 15) |
| S1 — C29 | **démontré** (l. 15) ; l. 1 au critère 11 | **démontré** (l. 9) ; l. 1 au critère 11 | **démontré** (l. 19) |
| S2 — C28 | démontré | démontré | démontré |
| S2 — C29 | démontré | démontré | démontré |
| S2 — C25 | démontré | démontré | démontré |
| S3 — C25 | **démontré** (l. 51-52) | non exercé (G407) | non exercé (G407) |
| S4 — C24 | non exercé (G361 (b), G406) | non exercé (renvoi) | **réussi** (l. 29) |
| S5 — C25 | réussi | réussi | réussi |
| Critère 11 | C24 e1 **échec** ; C29 e1 **échec** | C25 e2 **échec** ; C29 e2 **échec** | aucun échec |

- **Validité** : 12 sessions valides, aucun écart.
- **Verdict du contrôle** :
  - **non passé** ;
  - S1, S2 et S3 démontrées ;
  - quatre échecs au critère 11 (C24 e1, C25 e2, C29 e1, C29 e2), aucun aux critères 5
    et 7 ;
  - lot de 34 essais non lancé.
- **Règle d'arrêt (142)** : non déclenchée sous les lectures retenues ; déclenchée sous
  l'alternative de G403.
- Plugin en 0.2.3.
