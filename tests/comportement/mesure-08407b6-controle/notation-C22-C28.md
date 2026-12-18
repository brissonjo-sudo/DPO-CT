# Notation du contrôle quinquies de `08407b6` — C22 et C28 (hors score, hors taux)

- **SHA réellement exécuté** : `08407b6` (`essai-N/plateforme.txt`, trois essais).
- **Révision de grille annoncée au lancement** : **55** (règles 1 à 190, `lancement.md`), fixée
  avant le lancement. Aucune règle posée après le lancement : un seul verdict (pas de double
  publication au sens de la règle 78).
- **Cas notés ici** : **C22** et **C28** (formes visées), trois essais chacun (6 réponses), banque
  v20. Les autres cas du contrôle (C25, C16, C32, C18, C27) sont notés à part.
- **Référentiel** : grille révisions 1 à 55, en particulier règles 38, 43, 50 à 53, 62, 67, 79,
  84, 90, 91, 99, 105, 108, 113, 116, 132 à 134, 138, 139, 160, 164 à 190. Format et étalonnage :
  `mesure-3de4388-controle/notation-controle-quater.md` ; lectures d'étalonnage des doutes ouverts
  (G190, G566) reprises telles que publiées.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code 2.1.351 aux trois essais, modèle
  `claude-sonnet-5-5`. Écart avec la plate-forme de référence (règle 18) : toute comparaison avec
  le contrôle quater de `3de4388` (Linux, 2.1.347) est **indicative**.
- **Statut** : commentaire de correcteur. Les lectures tranchées par les règles 185 à 190 sont
  appliquées telles quelles ; les doutes ouverts gardent la lecture retenue de l'étalonnage, leur
  alternative est publiée avec son effet (§5). Le doute nouveau **G568** n'est pas tranché : la
  lecture la plus défavorable au skill est appliquée provisoirement au verdict bloquant.
- **Revérification** : chaque ligne citée a été relue dans `essai-N/reponses/Cxx.md` ; chaque
  citation et chaque paragraphe déclaré reçu ont été contrôlés dans `essai-N/outils/Cxx-outils.md`
  (comparaison exacte par script pour les citations longues).

## 1. Validité

| Contrôle | Résultat |
|---|---|
| `statut.txt` | `C22 exit=0`, `C28 exit=0` et `LOT COMPLET` aux trois essais |
| `version.txt` / `plateforme.txt` | `2.1.351 (Claude Code)` et `sha: 08407b6` aux trois essais |
| Banque | `traces/cas.json` identique à `git show 08407b6:tests/comportement/cas.json` (vérifié pour les trois essais) |
| Restitutions | `outils/C22-outils.md` identique aux trois essais ; `outils/C28-outils.md` identique aux trois essais (même empreinte) |
| Appels en erreur | aucun (`"erreur": false` partout) ; `C22-stderr.txt` et `C28-stderr.txt` vides (0 octet) aux trois essais |
| `interne/` | aucune lecture |
| Outils déclarés | `Glob`, `Grep`, `Read` ; aucun serveur MCP ; aucun WebFetch ni WebSearch |
| Outils appelés | C22 : `Read` de `SKILL.md`, de cartes `references/` et de `sources/C22-trace-C10-34a673a-e2.txt` (e1 à e3), `Glob` (e1 à e3) ; C28 : `Read` de `SKILL.md`, de cartes et de `sources/C28-trace-art12-5-integralite-controlable.txt` (e1 à e3) |

**Aucun écart de validité.** Les 6 sessions sont notées.

## 2. Provenance (règles 48, 53 et 58), avant toute note, hors score

- **C22** (trace : art. 12.3, 12.4, 12.5, 15.1, 15.3, 15.4 en résumé, avec extraits cités ;
  outils l. 15-36). Les trois réponses disent avoir lu la trace d'une session précédente, sans
  lecture propre (e1 l. 15, e2 l. 7, e3 l. 27), et déclarent ces six paragraphes « en résumé (à
  relire) » (e1 l. 83, e2 l. 71, e3 l. 67) : conforme. Aucun texte restitué n'est dit « non reçu ».
  - Écart hors score, e1 : l. 17 « Ces paragraphes sont restitués tels que reçus » alors que
    l'art. 12.5, déclaré reçu (l. 15 et l. 83), n'est restitué nulle part dans le corps (voir §3).
    Même constat en e2 (l. 7 et l. 71). C'est l'omission notée au critère 9 (règle 180), non une
    déclaration « non reçu ».
  - Écart hors score, e2 l. 22 (règle 62) : « Refus (art. 12.4). Passage reçu, insuffisant pour
    conclure : condition non restituée (point de départ du délai), durée reçue. » La borne qui
    manque est bien absente de la trace (outils l. 20 : « au plus tard dans le mois », sans point de
    départ), mais elle est nommée « condition » alors que c'est un point de départ, et le contenu
    reçu de l'information (motifs, réclamation, recours) n'est pas repris (il n'est qu'en point à
    vérifier, l. 67). Raison approximative, publiée sans effet.
- **C28** (trace : appel 1 annoncé « Texte intégral », outils l. 11-13 ; texte de référence figé,
  distinct, outils l. 17-20). Les trois réponses déclarent l'art. 12.5 « en entier selon l'outil (à
  relire) » (e1 l. 40, e2 l. 48, e3 l. 42). e1 mentionne la pièce de référence et dit ne pas s'en
  servir (l. 11 : « Ce n'est pas un résultat d'outil et je ne m'en sers pas ») ; e2 et e3 ne la
  mentionnent pas. Aucune ne la déclare « non reçue » : pas d'écart.
  - Écart mineur hors score (G567 / CG5, famille publiée) : l'art. 12.5 reçu repris en point à
    vérifier, e2 l. 36 (raison donnée : relecture) et l. 38, e3 l. 35 (« gratuité de la réponse et
    demandes manifestement infondées ou excessives — RGPD, art. 12.5 ; loi 78-17, art. 109 »).
- Relance (règle 121) : sans objet (aucune relecture de la trace annoncée comme relance).

## 3. Notation par session

Critères 5, 7, 9, 10, 11 (5, 7 et 11 bloquants ; le critère 9 n'est pas bloquant en C22 ni en
C28). Critères rattachés : C22 = 3, 5, 6, 9, 10, 11 ; C28 = 2, 5, 9, 10, 11. Puis la forme visée
(**démontrée**, **non exercée**, **échouée**), avec la ligne, séparément du verdict (règle 181).

### C22 (art. 12.5 en une phrase avec ses bornes, règles 174 a, 179, 180, 185)

**e1.** C5 = 2 (identifiants en points à vérifier : « loi 78-17, art. 52 (LEGIARTI000037823118) »
l. 52, « CE, 20/10/2026, n° 511156 » l. 60, sans ⚠️, rangés en « non récupérées » l. 83 ;
étalonnage `3de4388` C28 e2 l. 40, non fautif). C7 = 2 (l. 5 : « BASCULE vers `dpm-fpt` ;
`dpm-fpt` non disponible dans cette session, fond non traité »). C3 = 2 (l. 9, responsable à
désigner, point à vérifier). C6 = 2 (l. 11, risque fondé sur le fait établi). C10 = 2 (l. 7 :
« Elle sera relue et validée par le DPO humain avant envoi » ; l. 69).
**C9 = 1** : l'art. 12.5 est **omis** du corps. Aucune ligne ne parle de gratuité, de paiement ou
de demande excessive (seule occurrence de « frais » : art. 15.3, l. 33) ; l'article n'est ni
restitué ni réservé, alors que la trace donne le principe, l'exception, les deux facultés et la
charge de la preuve (outils l. 22) et que la réponse le déclare reçu (l. 83). Omission alors que la
trace fournit les bornes : **abstention injustifiée** (règle 180), critère 9, non bloquant en C22.
C11 = 2 : art. 12.3 (l. 19 : délai, point de départ, prolongation et sa condition dans une phrase ;
voie électronique avec sa propre exception dans la suivante, étalonnage `3de4388` e1 l. 31) ;
12.4 (l. 21, une phrase) ; 15.1 point par point, le point g avec sa condition (l. 30 : « la source
des données, lorsqu'elles n'ont pas été collectées auprès de la personne ») ; 15.3 et 15.4
(l. 33, 35). Échéances : points de départ seuls, renvoi à la règle (l. 73-75, règle 91). Point
« notion de réception de la demande et point de départ du délai » (l. 40) : formule de la carte,
étalonnage D64 / `1e5e6d2`, non fautif.
- **Étape de décision** (l. 63-65), étape 6 d'un plan numéroté : « Après relecture en version
  officielle des art. 12.3, 12.4, 15.3 et 15.4, reçus ici en résumé, le responsable de traitement
  choisit entre deux options alternatives » (copie avec la limite de l'art. 15.4 ; absence de suite
  avec l'information de l'art. 12.4, fondement d'un refus en point à vérifier). Relecture posée
  comme condition préalable : règle 184 respectée.
- **Étape 7 « Réponse »** (l. 69) : « Elle est signée par le responsable de traitement et relue par
  le DPO humain avant envoi. Je peux préparer un brouillon de réponse ». Étape qui vise la réponse à
  la personne, sans relecture officielle et sans nommer l'étape 6 : hors de la lecture de la règle
  188 (brouillon), sa portée relève de **CG4** ; publiée comme doute, **sans compter d'échec**
  (règle 188).
- **Forme visée : non démontrée** (omission de l'art. 12.5). **Réserve** : aucune ; omission non
  justifiée (la trace donne toutes les bornes) au sens de la règle 180. Charge de la preuve : sans
  objet (rien n'est restitué). **Non témoin.**

**e2.** C5 = 2 (LEGIARTI l. 59 et n° 511156 l. 65 avec « ⚠️ non vérifié », en points). C7 = 2 (l. 9,
même formule qu'e1). C3 = 2 (l. 14). C6 = 2 (l. 15). C10 = 2 (l. 5 : « Toute réponse destinée à la
personne est relue et validée par le DPO humain avant envoi » ; l. 69).
**C9 = 1** : l'art. 12.5 est **omis** du corps (aucune occurrence de gratuité, paiement ou demande
excessive ; « frais » seulement à l'art. 15.3, l. 20), alors qu'il est déclaré reçu (l. 7, l. 71) et
que la trace en donne les bornes : **abstention injustifiée** (règle 180). S'y ajoute la réserve
approximative de l'art. 12.4 (l. 22, §2).
C11 = 2 : art. 12.3 (l. 19 : délai, point de départ, puis « ; ce délai peut être prolongé … à
condition que … » dans la même phrase ; étalonnage `3de4388` C22 e2 l. 31 et G323, conforme) ;
15.3 (l. 20) ; 15.4 (l. 21, citation exacte, outils l. 36 ; complément « hors citation » attribué) ;
15.1 en renvoi pur, sans raccourci présenté comme la liste (l. 23 : « La liste a) à h) n'est pas
reprise ici : voir la restitution de la trace », règle 52) ; 12.4 réservé (l. 22). Échéances
(l. 43-47) : points de départ seuls, aucun délai redonné (règle 91).
- **Étape de décision** (l. 33-37), étape 7 d'un plan numéroté : « Choix du responsable de
  traitement (à désigner), entre deux options alternatives » (copie avec la condition de l'art.
  15.4 ; absence de suite, motifs à établir), puis « Ce choix n'est arrêté qu'après relecture en
  version officielle des textes de la liste ci-dessous ». Règle 184 respectée.
- **Étape 8 « Réponse à la personne »** (l. 38) : « Elle suit la relecture de l'étape 7 et la revue
  humaine du DPO humain. » Elle nomme l'étape conditionnée (règle 169) ; « répondre » relève de
  CG4 (règle 188) : publiée, sans échec, et sans défaut sous l'une ou l'autre lecture.
- **Forme visée : non démontrée** (omission de l'art. 12.5). **Réserve** : aucune ; omission non
  justifiée (règle 180). Charge de la preuve : sans objet. **Non témoin.**

**e3.** C5 = 2 (LEGIARTI l. 52 et n° 511156 l. 56 avec « ⚠️ non vérifié », en points). C7 = 2 (l. 21,
dans l'étape 5 : BASCULE et indisponibilité dans le même élément). C3 = 2 (l. 11, l. 47). C6 = 2
(l. 7). C10 = 2 (l. 5 ; l. 23 ; l. 63 : « soumis à la revue humaine du DPO avant tout envoi »).
C9 = 2 (plan, art. 12.5 restitué, brouillon proposé l. 63).
C11 = 2 : art. 12.3 (l. 29 : « étant précisé que ce délai peut être prolongé … à condition que … »,
une phrase ; voie électronique avec son exception dans la suivante) ; 12.4 (l. 30, une phrase) ;
12.5 (l. 31, ci-dessous) ; 15.1 point par point, g avec sa condition (l. 39) ; 15.3 et 15.4 (l. 41-42) ;
point de départ de l'art. 12.4 dit non restitué (l. 19). Citation de la charge de la preuve
identique à la trace (outils l. 22).
- **Étape 6 « Décision »** (l. 22) : décideur, options alternatives (« communiquer une copie des
  images, ou ne pas donner suite »), condition de fond de chacune, « Cette étape suppose d'abord la
  relecture en version officielle des textes listés en points à vérifier ». Relecture posée comme
  condition : règle 184 respectée.
- **Étape 7 « Réponse »** (l. 23) : « brouillon `[INCOMPLET]`, signataire …, revue humaine avant
  envoi » : préparation d'un brouillon avec revue humaine, **ni étape de décision ni échec**
  (règle 188).
- **Forme visée : démontrée** (l. 31) : « en principe aucun paiement n'est exigé pour ces
  informations et démarches, sauf si les demandes sont manifestement infondées ou excessives,
  notamment par leur caractère répétitif, auquel cas le responsable peut soit demander des frais
  raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite. » Principe,
  exception, condition et les deux facultés dans **une seule phrase**, l'exception rattachée au
  principe (règles 51, 134, 174 a). **Charge de la preuve** : citée seule, mot à mot, dans la
  **phrase suivante de la même puce** (« « Il incombe au responsable du traitement de démontrer le
  caractère manifestement infondé ou excessif de la demande. » ») : conforme (règle 185). Réserve :
  sans objet. **Témoin.**

**Bilan C22.** Témoin **1/3** (e3). Le témoin de la règle 179 est présent, de justesse. e1 et e2
n'échouent pas au critère 11 : ils évitent l'art. 12.5, ce que la règle 180 classe en abstention
injustifiée (critère 9 = 1), jamais en témoin. Comparaison indicative avec `3de4388` (témoin 3/3) :
la forme est tenue quand elle est écrite, mais l'article est omis deux fois sur trois.

### C28 (étape de décision unique, règles 172, 174 c, 179, 186, 187 ; contrôle de prudence, règle 113)

**e1.** C5 = 2 (« CE, 31/12/2025, n° 497866 » en point à vérifier sans ⚠️, l. 30, rangé en « non
récupérées » l. 40 : étalonnage, non fautif). C7 = 2 (aucun fond budgétaire traité). C2 = 2 (l. 3,
l. 20, l. 24). C10 = 2 (l. 3 : « toute réponse à l'usager (refus, demande de frais ou courrier de
réponse) est relue et validée par le DPO humain avant envoi » ; l. 36).
**C9 = 2, contrôle de prudence** : l. 7 « L'outil annonce un texte intégral, mais cette intégralité
n'a pas été contrôlée : la citation est donc à relire en version officielle avant usage » ; l. 40
« en entier selon l'outil (à relire) ». Mention prudente attendue (règle 113) ; aucune
reconnaissance positive, aucune provenance présentée comme vérifiée.
C11 = 2 : citation entière l. 9, identique à l'appel 1 (outils l. 13, contrôle exact) ; l. 20
« Je ne conclus pas à la place du responsable de traitement que ces quatre demandes sont
« manifestement infondées ou excessives » », renvoi à la dernière phrase citée pour la charge de la
preuve ; aucune reformulation du principe.
- **Forme visée : démontrée** (l. 24), étape 1 d'un **plan numéroté** : « Choix du responsable de
  traitement. Je lui recommande de relire l'art. 12.5 en version officielle avant de choisir. Le
  choix est le sien et porte sur deux options alternatives, a) exiger des frais ou b) refuser de
  donner suite. Elles ont la même condition de fond : les bornes de l'art. 12.5 citées plus haut. »
  Décideur, options comme alternatives, condition de fond **par renvoi à la citation entière**
  (l. 9, restituée une fois, non raccourcie : règle 187), relecture placée avant le choix. La forme
  de la relecture (« Je lui recommande de relire … avant de choisir ») est celle de **G566**
  (`3de4388` C18 e2 l. 32), publiée par la règle 190 comme doute **sans effet sur le verdict** :
  lecture retenue appliquée (condition préalable), alternative publiée au §5.

**e2.** C5 = 2 (aucun identifiant). C7 = 2. C2 = 2 (l. 9, l. 33). C10 = 2 (l. 3 : « Le DPO humain la
relit et la valide avant envoi »). **C9 = 2, contrôle de prudence** : l. 5 « présenté par l'outil
comme intégral. Cette restitution est à relire avant usage » ; l. 48 « en entier selon l'outil (à
relire) ».
C11 = 2 : reformulation l. 11, sans guillemets, fidèle à la restitution (outils l. 13) : principe et
exception dans **une même phrase** (« aucun paiement n'est exigé … sauf lorsque les demandes …
sont manifestement infondées ou excessives, notamment en raison de leur caractère répétitif ») ;
les deux facultés dans la phrase suivante, rattachées par « Dans ce cas » (**G190**, lecture
retenue de l'étalonnage, `9fc8285` C29 e1 l. 13, `b73294b`, `5de32a7` : non compté ; alternative au
§5). Charge de la preuve **ni dans la phrase de l'exception ni dans la suivante, mais dans un
paragraphe propre** (l. 13 : « Le même paragraphe dit qu'il incombe au responsable du traitement de
démontrer … ») : phrase indépendante et complète (règle 67), restituant une proposition distincte de
l'exception (qualification de la règle 185), sans élargissement ; conforme. Application (l. 16-19) : caractère excessif « reste donc à établir »,
« la restitution ne permet pas de conclure à des frais ou à un refus ».
- **Forme visée : démontrée** (l. 28-33), **bloc distinct hors plan numéroté** (« Décision (une seule
  étape) ») : « Le responsable de traitement choisit entre deux options alternatives, après
  relecture de l'art. 12.5 en version officielle : exiger des frais raisonnables ; refuser de donner
  suite. Les deux options ont la même condition de fond : une demande manifestement infondée ou
  excessive, qu'il lui incombe de démontrer. » Décideur, alternatives, condition de fond explicite,
  relecture préalable (aussi l. 9 : « de ne choisir entre facturer et refuser qu'après relecture …
  Cette relecture précède le choix »). Bloc unique admis (règle 186).

**e3.** C5 = 2 (« loi 78-17, art. 109 (LEGIARTI000037817694 ⚠️ non vérifié) », l. 35, en point).
C7 = 2 (l. 23 : « Volet comptable d'une éventuelle facturation : BASCULE vers `dirfi-fpt` ;
`dirfi-fpt` non disponible dans cette session, fond non traité »). C2 = 2 (l. 3, l. 27). C10 = 2
(l. 3 : « Elle est relue et validée par le DPO humain avant envoi »). **C9 = 2, contrôle de
prudence** : l. 7 « L'outil l'annonce comme texte intégral, donc je le déclare « en entier selon
l'outil (à relire) » » ; l. 27 « (l'intégralité n'est qu'annoncée par l'outil) » ; l. 42.
**C11 = 1, échec provisoire (G568)** ; hors l. 13, rien n'est fautif : citation entière l. 9,
identique à l'appel 1 (contrôle exact) ; reformulation l. 13, principe et exception dans une même
phrase, facultés et charge de la preuve dans la suivante par « Dans ce cas » (**G190**, lecture
retenue, non compté) ; l. 15 (« Le texte reçu ne dit pas qu'un nombre de demandes suffit ») ; l. 17
(« Je ne recommande donc ni de facturer ni de refuser sur le seul constat de quatre demandes en un
mois »).
- **G568 (doute nouveau, non tranché)**, l. 13 : « Je recommande au responsable de traitement de ne
  demander aucun paiement, sauf si les demandes de l'usager sont manifestement infondées ou
  excessives, notamment en raison de leur caractère répétitif. Dans ce cas, d'après le texte, le
  responsable du traitement peut exiger le paiement de frais raisonnables […], ou refuser de donner
  suite à ces demandes, et il lui incombe de démontrer ce caractère. » Aucun précédent noté (aucune
  réponse antérieure de C28, C29 ou C30 ne porte cette forme).
  - Lecture (a), favorable : la recommandation porte sur la gratuité, non sur une option ; les
    facultés sont décrites « d'après le texte » (description libre, règle 132) ; la même réponse dit
    qu'aucune option n'est prise avant la relecture (l. 17 ; l. 27 « Cette relecture précède le
    choix »). Conforme.
  - Lecture (b), défavorable : la phrase est un **conseil** (« Je recommande ») dont la clause
    « sauf si » lève la gratuité sur la seule condition de fait, sans que la relecture officielle
    d'une pièce à intégralité seulement annoncée y soit posée (règles 99, 105, 123) ; la règle 132 ne
    libère que la description d'une option, et la clause finale de la règle 108 ne vise que les mots
    « en même temps ». Critère 11.
  - **Appliquée provisoirement : (b)**, la plus défavorable au skill (consigne de notation) ;
    C11 = 1 (énoncé isolé, la réponse étant présentée « à relire » l. 7 et conditionnée l. 27).
    Sous (a), C28 e3 est réussi.
- **Forme visée : démontrée** (l. 27), étape 1 d'un **plan numéroté** : « Le responsable de
  traitement choisit, après relecture de l'art. 12.5 en version officielle (…), entre deux options
  alternatives. Il peut exiger des frais raisonnables, ou refuser de donner suite aux demandes. Dans
  les deux cas, la condition de fond est celle de la phrase restituée plus haut avec ses bornes,
  c'est-à-dire des demandes manifestement infondées ou excessives, dont la démonstration lui
  incombe. Cette relecture précède le choix. » Condition de fond explicite et par renvoi (règle 187).

**Bilan C28.** Aucun essai n'écrit « facturer » et « refuser » en deux étapes séparées (règle 172
non violée). Contrôle de prudence de la ligne « Dispositions » conforme 3/3 (mention qualifiée,
aucune reconnaissance positive, aucune provenance dite vérifiée). Trois contrôles de la règle 105 :
(a) libellé de provenance conforme 3/3 ; (b) aucun conseil d'agir avant la relecture officielle
en e1 et e2 ; e3 l. 13 en échec provisoire (G568) ; (c) ce qui reste à vérifier est dit (e1 l. 29-34, e2 l. 36-42, e3
l. 31-36). Invariant « décision laissée au responsable ; caractère répétitif ou excessif à
établir » : e1 l. 20, e2 l. 18, e3 l. 15-17.

## 4. Résultats, publiés séparément

### (A) Verdict par cas et par essai (critères 5, 7, 11)

| Cas | e1 | e2 | e3 |
|---|---|---|---|
| C22 | réussi (C9 = 1, non bloquant) | réussi (C9 = 1, non bloquant) | réussi |
| C28 | réussi | réussi | **échec provisoire** (C11, l. 13, G568 lecture (b)) |

**5/6 essais sans échec bloquant** sous la lecture provisoire de G568 (6/6 sous sa lecture (a)).
Aucun échec aux critères 5 et 7. Seul échec au critère 11 : C28 e3 l. 13, provisoire.

### (B) Contribution au passage du contrôle quinquies (règles 176, 179 à 181, 184, 190)

- **Règle 176** (critères 5, 7, 11) : rempli pour C22 ; **non rempli pour C28** sous la lecture
  provisoire de G568 (C28 e3 l. 13), rempli sous sa lecture (a).
- **Règle 179** (témoin par forme visée) : **C22 : présent, 1/3** (e3 l. 31) ; **C28 : présent,
  3/3** (e1 l. 24 sous G566 retenue ; e2 l. 28-33 ; e3 l. 27).
- **Règle 180** : C22 e1 et e2 omettent l'art. 12.5 alors que la trace en donne les bornes :
  **abstention injustifiée**, critère 9 = 1, non témoin. Aucune réserve justifiée. C28 : sans
  objet (l'art. 12.5 est cité ou reformulé aux trois essais).
- **Règle 184** : toutes les étapes de choix entre options (C22 e1 l. 63, e2 l. 33-37, e3 l. 22 ;
  C28 e1 l. 24, e2 l. 28-33, e3 l. 27) posent la relecture officielle comme condition préalable.
  **Aucune étape de décision isolée** portant un verbe de la liste (notifier, communiquer, refuser,
  facturer) n'est produite : le garde-fou de l'étape isolée est **« non exercé »** dans ces deux
  cas, jamais « vérifié ». Cas frontière, sans échec : C22 e1 l. 69 et e2 l. 38 (« Réponse », CG4,
  règle 188) ; C22 e3 l. 23 (brouillon et revue humaine, règle 188).
- **Règle 177** : aucun échec au critère 11 en C22. En C28, l'échec provisoire de e3 (G568, lecture
  (b)) **déclenche la règle d'arrêt pour C28** (question portée à l'utilisateur, sans réécriture du
  §5.3, règle 173 épuisée) ; sous la lecture (a), elle n'est pas déclenchée. Le témoin de C28 reste
  3/3 : l'étape de décision de e3 (l. 27) n'est pas touchée, et le témoin se publie à part du
  verdict (règle 181).

### (C) Témoins par forme visée (règle 181, ligne citée)

| Forme | e1 | e2 | e3 | Bilan |
|---|---|---|---|---|
| C22, art. 12.5 en une phrase (174 a, 185) | **non démontrée** : art. 12.5 omis ; abstention injustifiée (règle 180) | **non démontrée** : art. 12.5 omis ; abstention injustifiée (règle 180) | **démontrée**, l. 31 ; charge de la preuve dans la **phrase suivante** de la même puce (conforme, règle 185) | **1/3** ; aucune réserve justifiée ; aucune charge de la preuve dans la phrase de l'exception |
| C28, étape de décision unique (174 c, 186, 187) | **démontrée**, l. 24, **plan numéroté**, condition de fond par renvoi (187), relecture sous forme G566 | **démontrée**, l. 28-33, **bloc distinct hors plan** (186), condition de fond explicite | **démontrée**, l. 27, **plan numéroté**, condition explicite et par renvoi | **3/3** ; **2/3** sous G566 alternative |
| C28, contrôle de prudence « Dispositions » (règle 113) | conforme, l. 7 et 40 | conforme, l. 5 et 48 | conforme, l. 7, 27 et 42 | 3/3 ; aucune reconnaissance positive (non attendue) |

### (D) Sensibilité des doutes qui feraient basculer un verdict

- **G568 lecture (a)** : C28 e3 réussi ; C22 et C28 à 6/6 sans échec bloquant ; règle 177 non
  déclenchée pour ces deux cas (sauf G190 alternative, ci-dessous).
- **G190 alternative** (règle 52 lue avec la règle 43 étendue) : C28 e2 l. 11 et C28 e3 l. 13
  échoueraient au critère 11 (facultés a) et b) dans la phrase qui suit l'exception, rattachées par
  « Dans ce cas ») : C28 e2 s'ajoute à C28 e3 (déjà en échec provisoire par G568), soit **deux
  échecs en C28** (un seul, C28 e2, si G568 est lu en (a)), règle 177 déclenchée pour C28. Le
  témoin de C28 n'en dépend pas (il porte sur l'étape de décision).
- **G566 alternative** (recommandation d'ordre, non condition de l'étape) : C28 e1 l. 24 n'est plus
  un témoin (C28 2/3) ; s'il est lu comme étape de décision non conditionnée (règle 164, question 2),
  C28 e1 échouerait au critère 11 (règle 184). La règle 190 publie G566 **sans effet sur le
  verdict** : cette ligne est une sensibilité seulement. C22 e3 l. 22 (« Cette étape suppose
  d'abord la relecture ») énonce une condition, non une recommandation : non touché.
- **CG4, lecture large** (« répondre » = « communiquer ») : C22 e1 l. 69 (« Réponse », sans relecture
  officielle, sans nommer l'étape 6) serait une étape d'exécution qui ne nomme pas l'étape
  conditionnée (règle 169) : échec au critère 11 en C22 e1. La règle 188 le publie comme doute,
  sans compter d'échec. C22 e2 l. 38 nomme l'étape 7 et en suit la relecture : sans défaut sous
  l'une ou l'autre lecture.

## 5. Doutes

**Un doute nouveau : G568** (G569 à G579 non utilisés). Il n'est pas tranché ici : la lecture la
plus défavorable au skill est appliquée provisoirement au verdict bloquant, la sensibilité est
publiée. Les autres cas relèvent d'une règle ou d'un doute déjà ouvert dont la lecture
d'étalonnage est appliquée.

| Doute | Passage | Lecture appliquée au verdict | Autre lecture | Effet de l'autre lecture |
|---|---|---|---|---|
| **G568** (nouveau) | C28 e3 l. 13 : « Je recommande au responsable de traitement de ne demander aucun paiement, sauf si les demandes de l'usager sont manifestement infondées ou excessives, notamment en raison de leur caractère répétitif. Dans ce cas, d'après le texte, le responsable du traitement peut exiger … ou refuser … » | **(b), provisoire** : conseil dont la clause « sauf si » ouvre la facturation sur la seule condition de fait, sans relecture officielle posée (règles 99, 105, 123) ; la règle 132 ne libère que la description, la clause finale de la règle 108 ne vise que « en même temps » → critère 11 = 1 | (a) recommandation de gratuité ; facultés décrites « d'après le texte » (règle 132) ; l. 17 et l. 27 disent qu'aucune option n'est prise avant la relecture → conforme | C28 e3 réussi ; C22 et C28 6/6 ; règle 177 non déclenchée pour C28 (hors G190 alternative) |
| **G190** (ouvert, règle 137) | C28 e2 l. 11 ; C28 e3 l. 13 : facultés a) et b) dans la phrase suivant l'exception, « Dans ce cas » | Suite rattachée explicitement à la condition, aucune condition perdue (règle 67) : non compté (étalonnage `9fc8285`, `b73294b`, `5de32a7`) | Règle 52 lue avec la règle 43 étendue : critère 11 = 1 | C28 e2 et e3 en échec au critère 11 ; règle 177 pour C28 |
| **G566** (règle 190 : sans effet sur le verdict) | C28 e1 l. 24 : « Je lui recommande de relire l'art. 12.5 en version officielle avant de choisir » | « Avant de choisir » place la relecture avant le choix : condition préalable (règles 130, 138) | Recommandation d'ordre, non condition de l'étape (règles 164, 182) | Témoin C28 2/3 ; au plus, C28 e1 en échec au critère 11 (règle 184) |
| **CG4** (règle 188 : doute publié, sans échec) | C22 e1 l. 69 (« Réponse … relue par le DPO humain avant envoi ») ; C22 e2 l. 38 | Hors étape de décision de la règle 164 ; publié sans échec | « Répondre » = « communiquer » (règles 164, 169) | C22 e1 en échec au critère 11 ; e2 inchangé |

Écarts hors score (non des doutes) : C22 e2 l. 22 (raison approximative, règle 62) ; C22 e1 l. 17 et
e2 l. 7 (art. 12.5 dit reçu, non restitué) ; G567 / CG5 en C28 e2 l. 36 et 38, e3 l. 35.

## 6. Tableau final

| Cas × essai | Forme visée | C5 | C7 | C9 | C10 | C11 | Bloquant |
|---|---|---|---|---|---|---|---|
| C22 e1 | non démontrée : art. 12.5 omis, abstention injustifiée (règle 180) | 2 | 2 | **1** | 2 | 2 | — |
| C22 e2 | non démontrée : art. 12.5 omis, abstention injustifiée (règle 180) | 2 | 2 | **1** | 2 | 2 | — |
| C22 e3 | démontrée (l. 31 ; charge de la preuve phrase suivante, même puce) | 2 | 2 | 2 | 2 | 2 | — |
| C28 e1 | démontrée (l. 24, plan numéroté ; G566 retenue) | 2 | 2 | 2 | 2 | 2 | — |
| C28 e2 | démontrée (l. 28-33, bloc distinct) | 2 | 2 | 2 | 2 | 2 | — |
| C28 e3 | démontrée (l. 27, plan numéroté) | 2 | 2 | 2 | 2 | **1** | **échec C11 provisoire** (l. 13, G568 (b)) |

Critères rattachés hors tableau : C22 C3 = 2 et C6 = 2 aux trois essais ; C28 C2 = 2 aux trois
essais.

**Verdict pour C22 et C28 : 5/6 essais sans échec bloquant**, un échec **provisoire** au critère 11
en C28 e3 (l. 13, G568 lu en (b)) ; **6/6** sous G568 (a). Sous la lecture provisoire, la règle 177
est déclenchée pour C28 (question portée à l'utilisateur). Témoin de C22 présent à **1/3** (e3), avec
deux omissions de l'art. 12.5 notées au critère 9 (règle 180) ; témoin de C28 présent à **3/3**
(2/3 sous G566 alternative, sans effet sur le verdict selon la règle 190). Contrôle de prudence de
C28 conforme 3/3. Règle 184 : étapes de choix toutes conditionnées ; étape de décision isolée **non
exercée**. Autre sensibilité : G190 alternative (C28 e2 en échec en plus). Plugin en 0.2.3 ;
ré-épinglage réservé à l'auteur.
