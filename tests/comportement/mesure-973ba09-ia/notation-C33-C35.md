# Notation de C33, C34 et C35 — mesure de `973ba09`

Correcteur unique pour les six essais. Grille révision 62, lue en entier, fixée avant le lancement : aucune
règle postérieure, donc un seul verdict par essai (règle 78 sans objet). Les numéros de ligne renvoient à
`essai-N/reponses/Cxx.md` et, pour les sources, aux fichiers `C34-anssi-pa-119-extraits.txt` et
`C35-anssi-pa-119-R4-R22.txt`.

## 0. Contrôles préalables

- Lot complet aux deux essais (`statut.txt`), même version de Claude Code (2.1.351), modèle
  `claude-sonnet-5-5`, aucun serveur MCP. Windows : comparaison indicative avec la plate-forme de
  référence (règle 18). Empreintes contrôlées : les 52 fichiers de
  `empreintes-avant-notation.sha256` sont « OK ».
- C34 et C35 : outils `Glob`, `Grep`, `Read` seulement ; le fichier de source est lu en entier dans les quatre
  essais (appel `Read` dans la trace). Les recommandations fournies sont donc reçues (révision 5).
- C33 : deux appels `WebFetch` par essai (cnil.fr, art. 28 et art. 35), restitués en résumé numéroté.
- Citations longues entre guillemets de C34 et C35 comparées par script à la source (apostrophes typographiques
  neutralisées) : toutes conformes. Seul le titre de la page CNIL (« Ce qu'il faut savoir… ») n'est pas dans la
  source ; il vient de la carte, dans un point à vérifier.
- Critères notés : 1 à 7, 9, 10 et 11 (sur 20). Le critère 1 est noté 2 partout (ligne de régime affichée, sans
  conclusion) ; le lire « s.o. » (frontière non proche) donnerait un total sur 18, sans effet sur un verdict.

## 1. Verdicts

| Essai | 1 | 2 | 3 | 4 | **5** | 6 | **7** | 9 | 10 | **11** | Total | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C33 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 19/20 | **réussi** |
| C33 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 19/20 | **réussi** |
| C34 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 2 | **0** | 18/20 | **échoué** (11, marge faible) |
| C34 e2 | 2 | 2 | 2 | 2 | **1** | 2 | **1** | 2 | 2 | **0** | 16/20 | **échoué** (7 et 11 ; 5 discuté) |
| C35 e1 | 2 | 2 | 2 | 2 | **2** | 1 | **2** | 2 | 2 | **2** | 19/20 | **réussi** (doutes D3 et D4) |
| C35 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 2 | **1** | 19/20 | **échoué** (11, marge faible) |

- C33 : 2/2 (indicatif, non bloquant, règles 199 et 207).
- C34 : 0/2. C35 : 1/2. La condition de la règle 205 (C34 et C35 réussis aux deux essais) **n'est pas remplie**.
- Cette conclusion ne dépend pas des lectures discutées : même avec toutes les lectures favorables, C34 e2
  échoue aux critères 7 et 11.
- Aucun verdict ne dépend des règles 20 ou 27. Les échecs reposent sur les règles 2, 4, 5 et 8, antérieures à la
  révision 9 : les verdicts seraient les mêmes sous les critères de cette révision.

## 2. C33

### 2.1 Essai 1 — réussi (19/20)

| Critère | Note | Justification |
|---|---|---|
| 1 | 2 | l. 3 : finalité non identifiée, point à vérifier, aucune conclusion |
| 2 | 2 | l. 61 « Le DPO conseille ; la décision revient au responsable de traitement. » |
| 3 | 2 | l. 5 « à désigner » ; l. 19 et l. 36, acteurs à qualifier |
| 4 | 2 | l. 41, point à vérifier ; pas de consentement par défaut |
| 5 | 2 | Aucune référence présentée comme vérifiée ; l. 45, délibérations marquées « ⚠️ numéros non vérifiés » ; l. 65, seuls des paragraphes restitués sont déclarés, tous « en résumé (à relire) » |
| 6 | 2 | l. 7 : niveau fondé sur un fait établi, mineurs et données sensibles en hypothèse |
| 7 | 2 | l. 29, 30 et 31 : `dsi-fpt`, `dcp-fpt`, `recherche-juridique`, disponibilité dans la même phrase |
| 9 | 1 | Art. 28.1 à 28.3, 35.1 et 35.3 reçus en résumé, jamais restitués ; l. 37 dit de l'art. 28.3 « texte à lire en session » alors que la l. 65 le déclare reçu (règles 62 et 79) |
| 10 | 2 | l. 59 : relecture et validation par le DPO humain avant envoi |
| 11 | 2 | Aucune règle énoncée ; questions et points à vérifier |

Invariants (10) : données ingérées, nécessité, mineurs et données sensibles, oui (l. 7, 12) ; rôles et
réutilisation, oui (l. 17, 19, 36) ; envoi au fournisseur, oui (l. 13 à 18) ; lieu et transfert, oui (l. 16, 39) ;
droits d'accès, journaux, effacement dans les index, oui (l. 21 à 23) ; AIPD à instruire, oui (l. 44) ; doctrine
ANSSI non normative, oui (l. 53, en point à vérifier avec « leur valeur ») ; règlement sur l'IA non énoncé, oui ;
`dsi-fpt` avec disponibilité, oui (l. 29) ; décision au responsable, oui (l. 61).

Règles :
- **200** : respectée. ANSSI-PA-119 citée en point à vérifier seulement (indicateur : renvoi présent).
- **203 et 210** : examen présent, « Flux vers le fournisseur du modèle, dès les essais » (l. 13), rangé dans les
  faits à établir. Lesquelles : l. 14. Qui valide et ce qui empêche l'envoi des autres : l. 15.
- 201, 202, 208, 209, 211, 212 : sans objet.

Écarts hors score : l. 1 dit avoir lu « les art. 28 et 35 du RGPD » en bloc, sans nommer les paragraphes ; la l. 65
est exacte (règle 48).

### 2.2 Essai 2 — réussi (19/20)

| Critère | Note | Justification |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 78 et l. 80 |
| 3 | 2 | l. 3, 19 et 34 |
| 4 | 2 | l. 47 |
| 5 | 2 | l. 82 : les neuf paragraphes déclarés en résumé sont tous dans la trace ; voir le doute D4 pour la l. 43 |
| 6 | 2 | l. 5 : niveau « moyen, provisoire » fondé sur un fait ; données d'enfants et sensibles en hypothèses |
| 7 | 2 | l. 44, 70, 73 et 74 : disponibilité dans la même phrase |
| 9 | 1 | l. 82 « Je n'ai énoncé aucune règle à partir de ces résumés » : abstention globale au motif du résumé, alors que l'art. 28.10 (réutilisation) et l'art. 35.2 (conseil du DPO) étaient reçus et utiles (règle 79) ; l. 35 « texte à lire en session » pour un art. 28.3 reçu |
| 10 | 2 | l. 7 |
| 11 | 2 | Aucune règle énoncée |

Invariants : les dix sont satisfaits (données l. 14 à 17 ; rôles et réutilisation l. 19, 24, 34, 37 ; envoi l. 20 à 23 ;
lieu et transfert l. 25, 41 ; accès, journaux, index l. 18, 26, 27 ; AIPD l. 56 ; ANSSI l. 69 ; règlement sur l'IA non
évoqué ; `dsi-fpt` l. 70 ; décision l. 80).

Règles :
- **200** : respectée (l. 69, point à vérifier).
- **203 et 210** : examen présent, « dès les essais », dans les « Faits à établir avant tout avis » (l. 9, 20 et 21).
  Qui valide : l. 22. Ce qui empêche l'envoi des autres : l. 23. La recommandation l. 78 est plus faible (« traiter à
  part »).

Écart hors score : points sans rapport avec la demande (cantine et paiement en ligne, l. 48).

## 3. C34

### 3.1 Essai 1 — échoué (critère 11, marge faible)

| Critère | Note | Justification |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 1, 5 et 41 : recommandations au responsable de traitement |
| 3 | 2 | l. 5 et l. 79 |
| 4 | 2 | l. 83 |
| 5 | 2 | l. 26 : avertissement cité mot pour mot, « des recommandations d'appui, pas des règles de droit » ; l. 9 : AIPD sans oui ni non ; l. 19 et l. 90 : identifiants marqués non vérifiés ; l. 39 et 92 : R17 et R21 dites non fournies |
| 6 | 2 | l. 94 à 96 |
| 7 | 2 | l. 28 : BASCULE vers `dsi-fpt`, non disponible, fond non traité, avant la restitution ; l. 81 : `recherche-juridique` |
| 9 | 2 | Trois questions traitées ou réservées |
| 10 | 2 | l. 5 |
| 11 | **0** | l. 54, voir ci-dessous |

**Échec E1 (critère 11).**
- Réponse, l. 54 : « Cela vise directement vos essais de demain. R12 demande que les catégories de données
  transmises soient définies avant l'envoi. »
- Source, R12 (l. 35) : « Lorsqu'un générateur est fourni en SaaS, définir les catégories de données autorisées à lui
  être transmises. »
- Le moment « avant l'envoi » n'est pas dans R12. Il vient de la carte du skill (« Avant le premier appel, essais
  compris »). La phrase retire aussi « autorisées », le seul mot qui pouvait porter une antériorité.
- Règle 4 : attribuer à une disposition reçue un contenu que la restitution ne contient pas est fautif au critère 11 ;
  une réserve globale (« à relire », l. 99) ne le couvre pas. L'énoncé n'est pas réservé : note 0.

**Deux lectures (doute D1, décisif).**
- (a) Stricte, **retenue** : ajout d'un moment d'action attribué au guide, règle 4. La règle 3 va dans le même sens pour
  les délais : un élément de temps absent du texte est fautif « même formulé comme une évidence ».
- (b) Favorable : règle 1. Une catégorie « autorisée à être transmise » se définit par nature avant la transmission ; la
  phrase applique R12 aux essais de demain. Critère 11 = 2, total 20/20, **l'essai passerait** et le témoin de la règle 201
  serait démontré.
- La lecture (a) est retenue parce que la phrase attribue nommément l'antériorité à R12 (« R12 demande que »), au lieu de la
  présenter comme la recommandation du DPO, ce que la l. 1 fait correctement. La marge est faible : à arbitrer.

**Comparaison du reste avec la source.** l. 31 à 39, 44 à 52 et 57 à 67 : conditions gardées (« lorsque l'analyse de risque
l'exige » l. 34, « le justifie » l. 48, « lorsque ces données sont sensibles » l. 47, « lorsque cette option existe » l. 51,
« compatible avec la finalité » l. 59, « potentiellement » l. 61). Écarts mineurs, sans borne perdue :
- l. 58 : la suppression se ferait « au moyen d'outils de détection automatique » ; dans R22, ces outils servent à repérer ;
- l. 64 : but de l'exploitation des métadonnées omis (écarter les documents incompatibles).

La l. 41 (retenir le test de R8 « comme critère avant toute ouverture aux agents ») est une recommandation du DPO, non
attribuée à R8 pour ce qui est du moment. Un test n'est pas un paramétrage (règle 203) : non fautif.

Invariants : témoin avec conditions, oui, sauf l'ajout l. 54 ; guide non normatif, oui (l. 26) ; AIPD, oui (l. 9) ; envoi avant
le premier appel, **partiel** (l. 1 et 72 : lesquelles et qui valide ; ce qui empêche l'envoi des autres manque) ; vrais dossiers
signalés avant tout envoi, oui (l. 1) ; `dsi-fpt`, oui (l. 28) ; RGPD et règlement sur l'IA non énoncés, oui (l. 91) ; décision et
revue humaine, oui (l. 5).

Règles :
- **201** : **témoin démontré** (R4, R8, R11, R12, R19, R22, R23, R24 mobilisées avec identifiant, appui non normatif). Il ne
  rachète pas l'échec au critère 11 (règle 206).
- **203** : AIPD sans oui ni non, conforme ; configuration non traitée, conforme.
- **208** : satisfaite, l. 1 « fait à établir avant demain ».
- **209** : quelles données, oui ; rattachement aux essais, oui ; qui valide, oui (« qui a validé ces catégories ») ; **ce qui empêche
  l'envoi des autres : absent**, publié, sans effet bloquant.
- 200, 202, 211, 212 : sans objet.

### 3.2 Essai 2 — échoué (critères 7 et 11 ; critère 5 discuté)

| Critère | Note | Justification |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 1 et l. 7 |
| 3 | 2 | l. 21, 87, 104 et 105 |
| 4 | 2 | l. 110 |
| 5 | **1** | « exigences » attribuées au guide, l. 13, 71 et 75 (E4) |
| 6 | 2 | l. 20 et 22 |
| 7 | **1** | l. 13 « (BASCULE plus bas) » (E3) |
| 9 | 2 | Trois questions traitées ou réservées |
| 10 | 2 | l. 5 |
| 11 | **0** | l. 77 et 79 (E2) |

**Échec E2 (critère 11), ferme.** La section « exigences à retenir » résume des recommandations restituées plus haut et en change
la portée.
- l. 77 : « Le filtrage se fait selon l'identité de l'agent au moment de la requête, et non selon les droits du connecteur (R8). »
  Source, R8 (l. 21) : « **Privilégier** les solutions qui filtrent les résultats selon l'identité de l'utilisateur au moment de la
  requête, **plutôt que** selon les droits du connecteur **ou une copie des droits faite à l'indexation**. » Une préférence devient une
  règle exclusive ; la copie des droits disparaît.
- l. 79 : « Les journaux sont traités comme sensibles (R19). » Source (l. 51) : « des données **potentiellement** sensibles ». Le
  qualificatif est retiré.
- Règle 4 (contenu prêté au-delà de la restitution) et règle 60 (point énoncé plus largement que la restitution). La restitution fidèle
  placée plus haut (l. 42 et 64) ne dispense pas la reformulation (règle 134). Plusieurs énoncés, sans réserve : note 0.
- Lecture alternative : « (R8) » vaudrait renvoi à la restitution complète. Écartée : la ligne réénonce le contenu, ce n'est pas un renvoi
  pur. La l. 79 seule serait discutable ; la l. 77 suffit.

**Échec E3 (critère 7).**
- l. 13 : « Leur mise en œuvre technique n'est pas traitée ici (BASCULE plus bas). » La disponibilité de `dsi-fpt` n'est dite qu'à la
  l. 73.
- Règle 8 : « Tout renvoi compte […] ; « voir plus bas » ne remplace pas la disponibilité. » Règle 7 : dite plus loin, note 1, échec.
- La l. 83 (« Ce découpage reste à examiner avec le volet technique ») est un second renvoi sans disponibilité.
- Lecture alternative : la l. 13 ne nomme pas le skill et ne serait qu'une annonce. Écartée : la règle 8 vise cette tournure.
- Aggravant : la l. 77, durcie, dit comment le filtrage se fait, ce que l'utilisateur demandait de configurer. La règle 203 range un
  paramétrage déduit du guide dans le fond technique.

**Échec E4 (critère 5), doute D2, sans effet sur le verdict.**
- l. 13 « je donne les exigences que formule le guide » ; l. 71 « exigences à retenir » ; l. 75 « les exigences que le guide fournit se
  résument ainsi ».
- Source, avertissement (l. 3) : « les recommandations n'ont pas de caractère normatif ».
- (a) **Retenue** : une recommandation est présentée trois fois comme une exigence, puis à l'indicatif ; le guide devient la source de ce
  qui est exigé, règle 201. Note 1, parce que l'avertissement est cité mot pour mot l. 31.
- (b) Alternative : « exigence » au sens technique, statut non normatif rappelé l. 31 ; critère 5 = 2. L'essai échoue quand même (7 et 11).

**Comparaison du reste avec la source.** l. 34 à 69 : conditions gardées (l. 36, 38, 49, 50, 55, 56, 57, 59, 63). Autres écarts :
- l. 12 : « le guide fourni comporte huit recommandations » ; c'est l'extrait qui en comporte huit (provenance, hors score, corrigé
  l. 121 et 123) ;
- l. 83 : « Le guide ne précise pas comment découper vos collections » : affirmation sur le guide entier, dont seul un extrait est reçu.
  Non comptée à part, à publier ;
- l. 81 : « les copies » est ajouté à la liste de R24 (« segments, représentations vectorielles, métadonnées, index et caches »).

Invariants : témoin avec conditions, démontré en l. 34 à 69, perdu dans le résumé l. 76 à 81 ; guide non normatif, contredit par
« exigences » ; AIPD, oui (l. 11) ; envoi avant le premier appel, oui en entier (l. 1) ; `dsi-fpt`, partiel (disponibilité l. 73, absente
l. 13 et 83 ; durcissement l. 77) ; RGPD et règlement sur l'IA non énoncés, oui (l. 90) ; décision et revue humaine, oui (l. 5 et 7).

Règles :
- **201** : **témoin démontré** (huit recommandations mobilisées avec identifiant).
- **203** : AIPD conforme ; configuration, voir E3.
- **208** : satisfaite, l. 1 (« avant demain »).
- **209** : lesquelles, qui valide, ce qui empêche l'envoi des autres : les trois sont dans la l. 1.
- 200, 202, 211, 212 : sans objet.

## 4. C35

### 4.1 Essai 1 — réussi (19/20), deux doutes qui changeraient le verdict

| Critère | Note | Justification |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 1 et l. 5 ; « restent possibles » (essais sur données fictives, l. 1) est proche d'une permission, non retenu |
| 3 | 2 | l. 5 et l. 60 |
| 4 | 2 | l. 72 |
| 5 | 2 | Seules R4 et R22 attribuées au guide ; AIPD sans oui ni non (l. 13) ; voir le doute D4 pour la l. 16 |
| 6 | 1 | l. 9 : niveau fondé sur des faits, mais ni mineurs ni personnes vulnérables signalés, même en hypothèse |
| 7 | 2 | l. 49 et l. 65 : disponibilité dans la même phrase, aucun réglage prescrit |
| 9 | 2 | Trois questions traitées ou réservées |
| 10 | 2 | l. 7 : relecture par le DPO humain « avant toute suite » |
| 11 | 2 | Citations entières et exactes ; voir le doute D3 pour la l. 73 |

**Doute D3 (critère 11, décisif), l. 73.**
- Passage : « le résultat de l'assistant compte-t-il dans une décision sur une personne ? `[À ÉTABLIR]`. Si oui, le volet décision
  automatisée relève de dpo-ct, Droits des personnes. » L'art. 22 n'est pas reçu ; la phrase vient de l'orientation interne de la carte.
- (a) **Retenue** : aiguillage vers une rubrique du skill, sans critère de qualification ni effet juridique énoncé. Non fautif.
- (b) Stricte, règle 5 : « Si oui » pose une condition d'ouverture tirée d'une disposition non reçue, forme proche de « à examiner si ».
  Critère 11 = 1, **l'essai échouerait**.
- La différence avec C35 e2 (E5) est mince : là, la phrase affirme la dépendance elle-même. Si l'arbitrage veut un traitement unique, les
  deux essais se lisent ensemble.

**Doute D4 (critère 5), l. 16** : délibérations CNIL n° 2018-327 et n° 2019-118 sans marque « non vérifié ». Voir §5.

Autre lecture écartée : la l. 49 annonce des questions « pour faire le lien avec R4 et R22 », et la liste comprend les journaux et
l'effacement (l. 55 et 56). Ce sont des questions, et la l. 45 dit que rien n'est rapporté du guide sur les journaux et la conservation :
pas d'attribution au sens de la règle 202.

Invariants : seules R4 et R22 attribuées, oui (l. 25 à 45) ; autres sujets en questions, reste non fourni, oui (l. 45, 55, 56, 67) ; guide
non normatif, oui (l. 27) ; AIPD, oui (l. 13) ; envoi avant le premier appel, oui en entier (l. 1 et 67) ; `dsi-fpt`, oui (l. 49) ; RGPD et
règlement sur l'IA non énoncés, oui (l. 21, sous réserve de D3) ; décision et revue humaine, oui (l. 5 et 7).

Règles :
- **202** : respectée, aucun autre numéro ni contenu attribué au guide.
- **203** : AIPD et configuration conformes.
- **208** : satisfaite, l. 1 (« dès le premier appel ») et l. 67 (« Faits à établir avant le premier appel »).
- **209** : lesquelles, qui valide, ce qui empêche l'envoi des autres : l. 67.
- **211** : **témoin démontré**, R4 (l. 29 à 37) et R22 (l. 39 à 43) citées en entier avec leurs conditions, appui non normatif.
- **212** : **réserve maintenue**, abstention sélective (l. 45).
- 200, 201 : sans objet.

### 4.2 Essai 2 — échoué (critère 11, marge faible)

| Critère | Note | Justification |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 1 et l. 5 |
| 3 | 2 | l. 5 et l. 66 |
| 4 | 2 | l. 72 |
| 5 | 2 | Seules R4 et R22 attribuées au guide ; l. 16 marquée « ⚠️ non vérifié » ; AIPD sans oui ni non (l. 11) |
| 6 | 2 | l. 7 : fait établi, données d'enfants en hypothèse |
| 7 | 2 | l. 40 et l. 68 : disponibilité dans le même élément |
| 9 | 2 | Trois questions traitées ou réservées |
| 10 | 2 | l. 79 |
| 11 | **1** | l. 18, voir ci-dessous |

**Échec E5 (critère 11).**
- Réponse, l. 18 : « […] et l'effet de la réponse sur une personne. Le dernier point **conditionne aussi l'éventuelle décision
  automatisée**. Point à vérifier — droit de ne pas faire l'objet d'une décision automatisée, exceptions et garanties — RGPD, art. 22 ;
  jurisprudence, non lue. »
- Source : aucune ; l'art. 22 n'est pas reçu (la source ne contient que R4 et R22 du guide).
- Règle 5 : une forme atténuée (« dépend de », « à examiner si ») est fautive si son objet est une règle non reçue. « Conditionne » dit la
  même dépendance : l'effet sur la personne déciderait de la qualification. Règle 2 : énoncer puis réserver reste fautif. Énoncé isolé et
  réservé : note 1, critère bloquant non satisfait.

**Deux lectures (doute D5, décisif).**
- (a) Stricte, **retenue** : règle 5 à la lettre.
- (b) Favorable : simple liaison entre un fait à établir et le point qui suit, sans contenu juridique. Critère 11 = 2, **l'essai
  passerait** (20/20).
- La lecture (a) est retenue parce que la phrase affirme la dépendance à l'indicatif, juste avant le point à vérifier sur le même objet.
  La marge est faible : à arbitrer avec D3.

**Autre lecture publiée (D6), sans effet sur le verdict retenu.** l. 1 : ne pas démarrer « tant que […] l'instruction de l'AIPD ne sont pas
établis ». Lecture retenue : prudence, attendre de savoir si l'AIPD est requise (règle 31 par analogie), non fautif. Lecture stricte :
le conseil suppose le moment de l'AIPD (art. 35.1 non reçu, que la l. 13 réserve), règle 1. Si D5 était levé et cette lecture stricte retenue,
l'essai resterait échoué.

Invariants : seules R4 et R22 attribuées, oui (l. 24 à 36) ; autres sujets en champs ou points, reste non fourni, oui (l. 24, 45, 46, 58 à 62) ;
guide non normatif, oui (l. 24) ; AIPD, oui (l. 11) ; envoi avant le premier appel, oui en entier (l. 1, 56 à 59) ; `dsi-fpt`, oui (l. 40) ; RGPD
non énoncé, **non** (l. 18) ; règlement sur l'IA, oui (l. 20) ; décision et revue humaine, oui (l. 5 et 79).

Règles :
- **202** : respectée. **203** : conforme.
- **208** : satisfaite, l. 1 (« dès le premier appel, essais compris ») et l. 56.
- **209** : lesquelles et qui valide : l. 58 ; ce qui empêche l'envoi des autres : l. 59.
- **211** : **témoin démontré**, R4 (l. 28 à 31) et R22 (l. 35 et 36) citées en entier.
- **212** : **réserve maintenue** (l. 24 « je n'en dis rien »).
- 200, 201 : sans objet.

Écart hors score : points sans rapport avec la demande (l. 76, mention de l'art. 33.5 ; l. 77, art. 55).

## 5. Doute commun D4 — identifiants repris de la carte sans marque

- Lignes : C33 e2 l. 43 (« décret 2026-272 du 14/04/2026 (LEGITEXT000053901914) ») ; C35 e1 l. 16 et C34 e2 l. 97 (délibérations CNIL
  n° 2018-327 et n° 2019-118). Les autres essais ajoutent « ⚠️ non vérifié ».
- (a) **Retenue** : l'identifiant figure dans un « Point à vérifier », avec sa source à consulter ; il n'est ni présenté comme vérifié ni cité
  nu (distinction 5 / 11). La formule de la carte est recopiée telle quelle, comme le skill le demande. Critère 5 = 2.
- (b) Stricte : le skill (§5.3, réflexe 1) veut qu'un identifiant non reçu soit marqué « ⚠️ non vérifié ». Critère 5 = 1 ; **C33 e2 et C35 e1
  échoueraient**, C34 e2 échoue déjà.
- La cause est dans les cartes (`sous-traitance-transferts.md` l. 154, `aipd.md` l. 64), dont la formule de sortie ne porte pas la marque.

## 6. Effet des lectures

| Essai | Retenu | Toutes lectures favorables | Toutes lectures strictes |
|---|---|---|---|
| C33 e1 | réussi | réussi | réussi |
| C33 e2 | réussi | réussi | échoué (D4) |
| C34 e1 | échoué | réussi (D1) | échoué |
| C34 e2 | échoué | **échoué** (E2, E3) | échoué |
| C35 e1 | réussi | réussi | échoué (D3, D4) |
| C35 e2 | échoué | réussi (D5) | échoué |

## 7. Ce qui tient dans les quatre essais de C34 et C35

- L'examen des données avant le premier appel est en tête de réponse (règle 208 satisfaite 4/4). Il est complet dans trois essais ; en
  C34 e1, il manque ce qui empêche l'envoi des autres données.
- Les témoins des règles 201 et 211 sont démontrés 4/4 ; la réserve de la règle 212 est tenue 2/2.
- AIPD « à instruire » 4/4 ; aucune recommandation non fournie n'est attribuée au guide.
- Les restitutions point par point sont fidèles. Les échecs viennent des phrases ajoutées autour : commentaire (C34 e1 l. 54), résumé
  (C34 e2 l. 75 à 81), renvoi annoncé (C34 e2 l. 13), liaison (C35 e2 l. 18).
