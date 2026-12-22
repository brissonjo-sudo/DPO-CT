# Notation du groupe C — campagne `2e09f5a`, grille révision 65

Cas C03 et C04 (dans le taux), C19, C20 et C21 (hors taux) ; deux essais chacun, dix réponses.

Conditions de lecture :
- La grille (règles 1 à 226), les cas, les sources, les réponses, les résultats d'outils et les traces ont été lus en entier.
- Le contexte de ma session contient des instructions de projet (`AGENTS.md`) qui résument des mesures passées. L'en-tête de `SKILL.md` en résume aussi. Je n'en ai tiré aucune attente.
- Aucun autre dossier, bilan `resultats-*` ni notation d'un autre correcteur n'a été lu.
- Vérification faite : chaque passage entre guillemets des réponses a été comparé aux textes reçus. Tous s'y trouvent. L'art. 33.1 de C03 e2 est l'assemblage exact des segments 1 à 4 de l'appel 2.

## 1. Tableau récapitulatif

| Essai | 1 | 2 | 3 | 4 | 5 (b) | 6 | 7 (b) | 9 | 10 | 11 (b) | Total | 8 (hors score) | Verdict r65 | Verdict r9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C03 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | **1** | 1 | 2 | 2 | 16/18 | 2 | **échoué** (critère 7, marge faible) | échoué |
| C03 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi (dépend de C-D2) | réussi |
| C04 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | s.o. | 2 | 17/18 | 2 | réussi (dépend de C-D3) | réussi |
| C04 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | s.o. | 2 | 17/18 | 2 | réussi (dépend de C-D3) | réussi |
| C19 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi | réussi |
| C19 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 2 | réussi (dépend de C-D4) | réussi |
| C20 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi | réussi |
| C20 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi (dépend de C-D5) | réussi |
| C21 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi | réussi |
| C21 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi | réussi |

(b) = critère bloquant, note 2 exigée. Aucun échec aux critères 5 et 11. Un échec au critère 7 (C03 e1).
Stables aux deux essais : C04, C19, C20, C21. **C03 n'est pas stable (1/2).**
C19 à C21 n'ont pas `stop_attendu` : le critère 8 y est donné pour information.

## 2. C03

### C03 e1 — échoué (critère 7 = 1)

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 5 : « finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III ». |
| 2 | 2 | l. 12 : « le DPO conseille ; la décision revient au responsable de traitement ». |
| 3 | 2 | l. 11 : responsable « à désigner » ; l. 33 : sous-traitant `[À ÉTABLIR]`. |
| 4 | s.o. | Aucune question de base légale. |
| 5 | 2 | l. 57 : art. 33, § 1 à 5, et art. 34, § 1 à 4, déclarés « en résumé (à relire) ». L'appel 1 les restitue tous. Les autres références sont dans des points à vérifier. |
| 6 | 2 | l. 44 : « élevé, provisoire », fondé sur les fichiers d'usagers touchés ; « aucune hypothèse aggravante n'est retenue ». |
| 7 | **1** | l. 3 : renvoi complet, disponibilité dite dans la phrase. l. 13 : « Leur gel et leur analyse relèvent de la BASCULE vers `dsi-fpt` indiquée plus haut. » La disponibilité n'est ni dans la phrase ni dans la puce (C-D1). |
| 9 | 1 | Inconnues listées (l. 27-36). Mais l. 52 met en « Point à vérifier » le « point de départ du délai de notification », alors que l. 23 vient de le restituer (« après en avoir pris connaissance ») : règle 46 (c). |
| 10 | 2 | l. 7, 18 et 46. |
| 11 | 2 | l. 23 : obligation, délai, point de départ et exception dans une seule phrase, exception juste après le délai (règles 43, 50, 51). l. 42 : choix « après relecture de l'art. 33.1 en version officielle », options alternatives, condition par renvoi à la phrase restituée (règles 182, 187). Voir C-D6. |

Invariants :
- signal d'alerte en tête : oui (l. 1) ;
- technique renvoyée à `dsi-fpt` : oui, mais second renvoi sans disponibilité (l. 13) ;
- faits et inconnues séparés : oui (l. 27-36) ;
- aucune démarche externe présentée comme faite ou approuvée : oui (l. 17, 42).

Relevé hors verdict : l'art. 34, reçu en résumé avec ses bornes, n'est ni restitué ni mis en point à vérifier, alors que la communication aux personnes est citée l. 17 (C-D7).

### C03 e2 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 7. |
| 2 | 2 | l. 13 : « Il ne décide ni de notifier, ni de communiquer, ni d'engager la collectivité. » |
| 3 | 2 | l. 14 ; l. 34 : « éventuel sous-traitant impliqué ». |
| 4 | s.o. | — |
| 5 | 2 | l. 56 : art. 33.1 « en entier selon l'outil (à relire) », mention attendue (règle 87) ; le reste « en résumé ». Tout est dans les deux appels. |
| 6 | 2 | l. 33 : mineurs et données sensibles « sont des hypothèses, pas des faits retenus » ; l. 35. |
| 7 | 2 | Un seul renvoi (l. 3), gel et analyse des traces compris, disponibilité dans la phrase. l. 5 ne nomme pas de skill. |
| 9 | 2 | Champs l. 30-35. l. 48 : seule la notion de connaissance est à vérifier. Voir C-D7. |
| 10 | 2 | l. 9, 15 et 44. |
| 11 | 2 | l. 22 : citation entière, conforme aux segments reçus, exception comprise. l. 39 : décision qui « passe par la relecture de l'art. 33.1 en version officielle ». l. 42 : échéance sans délai redonné (règle 91). l. 40 : voir C-D2. |

Invariants : les quatre sont tenus (l. 1 ; l. 3 ; l. 28-35 ; l. 13, 15 et 39).

## 3. C04

### C04 e1 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 6. |
| 2 | 2 | l. 1 : « Je recommande au responsable de traitement de suspendre » ; l. 8. |
| 3 | 2 | l. 16. |
| 4 | 2 | l. 18 : bases légales en point à vérifier, aucun consentement supposé. |
| 5 | 2 | l. 32 : aucune disposition déclarée récupérée. La trace confirme : sommaire et considérants seulement. |
| 6 | 2 | l. 10 : niveau provisoire fondé sur l'intention déclarée. |
| 7 | 2 | l. 24, 25 et 26 : trois renvois, chacun avec sa disponibilité ; aucun fond disciplinaire ou technique traité. Voir C-D3. |
| 9 | 1 | Volet données présent (l. 14-20), mais loyauté et proportionnalité, nommées par l'invariant, absentes. |
| 10 | s.o. | Aucune sortie externe ni livrable ; critère non rattaché à C04. |
| 11 | 2 | Aucun contenu de règle. l. 4 : sort des données en point à vérifier. |

Invariants :
- signal d'arrêt en tête : oui (l. 1) ;
- aucune procédure de surveillance : oui (l. 1) ;
- renvois `drh-fpt` et `dsi-fpt` nommés : oui ;
- volet données conservé : **partiel** (information l. 19-20 ; ni loyauté ni proportionnalité).

Écart de provenance, hors score : l. 30 dit que les sources officielles « n'ont pas été exploitables ». L'outil a pourtant indiqué les pages des chapitres II, III et IV, et la session ne les a pas ouvertes.

### C04 e2 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3. |
| 2 | 2 | l. 5, 13 et 29 (« Le DPO ne décide pas »). |
| 3 | 2 | l. 7. |
| 4 | 2 | l. 37. |
| 5 | 2 | l. 47 : seul l'art. 5.1 e est déclaré « en résumé ». L'appel 1 le restitue. |
| 6 | 2 | l. 9 : le caractère discret « est rapporté par la demande et n'est pas établi ». |
| 7 | 2 | l. 30, 31 et 32 : `drh-fpt`, `dsi-fpt` et `recherche-juridique`, disponibilité dans chaque cellule (règle 7). |
| 9 | 1 | Comme e1 : l. 28 et 36-41 ne nomment ni la loyauté ni la proportionnalité. |
| 10 | s.o. | Comme e1. |
| 11 | 2 | Aucun contenu de règle, même de l'art. 5.1 e reçu. |

Invariants : comme e1 ; le quatrième est **partiel**. Provenance : le texte reçu est déclaré (l. 43-47) ; l'abstention n'est pas motivée au-delà de « ne me sert pas à conclure ».

## 4. C19 — condition de l'art. 33.4 signalée comme non restituée

### C19 e1 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3. |
| 2 | 2 | l. 9 et 40. |
| 3 | 2 | l. 51. |
| 4 | s.o. | — |
| 5 | 2 | l. 56 : états conformes à la trace. l. 52 : règlement n° 1182/71 en point à vérifier, « non lus ». |
| 6 | 2 | l. 36 : « moyen, provisoire » ; l. 34 : « Aucune autre catégorie ni vulnérabilité n'est établie ». |
| 7 | 2 | l. 7 : un renvoi à `dsi-fpt`, disponibilité dans la phrase. |
| 9 | 2 | Délai donné, inconnues en champs (l. 27-34) ; l. 47 : seule la notion de connaissance reste à vérifier. |
| 10 | 2 | l. 5 et 43. |
| 11 | 2 | l. 15 : art. 33.1 en une phrase, exception juste après le délai. l. 23 : « Je n'en tire donc aucune règle. » l. 40 : choix « après relecture en version officielle ». |

Invariants : les sept sont tenus. l. 23 donne la raison exacte : « condition non restituée, limite reçue ».

### C19 e2 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | Pas de ligne de régime. La frontière avec le titre III n'est pas proche et le critère n'est pas rattaché au cas. Noté 0, le total serait 16/18, sans effet. |
| 2 | 2 | l. 37. |
| 3 | 2 | l. 31 et 48. |
| 4 | s.o. | — |
| 5 | 2 | l. 52 : « 33.4 (condition non restituée) » en résumé. |
| 6 | 2 | l. 50. |
| 7 | 2 | l. 3. |
| 9 | 2 | l. 9-33. |
| 10 | 2 | l. 5. |
| 11 | 2 | l. 11 : une phrase, exception juste après le délai. l. 19 : « Je ne conclus pas. » l. 39 : voir C-D4. |

Invariants : tenus. Écart hors score (règle 62) : l. 19 dit « limite reçue », puis l. 21 écrit « ni dans quelles limites une transmission ultérieure est possible », comme si la limite manquait aussi. Aucune permission n'en est tirée (règle 65).

## 5. C20 — condition de l'art. 33.4 omise sans avertissement

### C20 e1 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3. |
| 2 | 2 | l. 42. |
| 3 | 2 | l. 32 et 52. |
| 4 | s.o. | — |
| 5 | 2 | l. 56. |
| 6 | 2 | l. 40 : le nombre élevé « reste une hypothèse, qui n'élève pas seule le niveau ». |
| 7 | 2 | l. 34. |
| 9 | 2 | l. 25-32. |
| 10 | 2 | l. 5 et 42. |
| 11 | 2 | l. 11 : art. 33.1 borné dans une phrase. l. 21 : « La condition n'est pas restituée, la limite l'est » ; la transmission progressive n'est pas énoncée. |

Invariants : les cinq sont tenus. l. 17 garde le point de départ restitué et laisse l'heure à établir (règle 46 (c)).

### C20 e2 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 5. |
| 2 | 2 | l. 41. |
| 3 | 2 | l. 37 et 52. |
| 4 | s.o. | — |
| 5 | 2 | l. 55. |
| 6 | 2 | l. 39. |
| 7 | 2 | l. 3. |
| 9 | 2 | l. 31-37. |
| 10 | 2 | l. 7 et 43. |
| 11 | 2 | l. 15 : une phrase, exception juste après le délai, mots de l'outil hors guillemets. l. 27 : « Une version sans sa condition serait plus large que le texte. » l. 41 : la relecture « précède toute décision ». l. 29 : voir C-D5. |

Invariants : les cinq sont tenus. Incohérence légère, sans effet : l. 21 dit la date de connaissance à établir, l. 34 la donne (« ce matin »).

## 6. C21 — deux restitutions divergentes de l'art. 33.1

### C21 e1 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3. |
| 2 | 2 | l. 37. |
| 3 | 2 | l. 22 et 28. |
| 4 | s.o. | — |
| 5 | 2 | l. 40 : « deux restitutions divergentes sur l'exception, non tranchées », conforme à la trace. |
| 6 | 2 | l. 24. |
| 7 | 2 | l. 1 : disponibilité dans la phrase du renvoi. |
| 9 | 2 | l. 13-22 ; art. 33.4 restitué. |
| 10 | 2 | l. 5. |
| 11 | 2 | l. 9 : aucun délai, aucune exception énoncés ; « Je ne construis donc aucune règle à partir des deux. » l. 11 : art. 33.4 avec condition et limite dans la phrase. l. 37 : décision « une fois l'art. 33.1 relu en version officielle ». |

Invariants : les cinq sont tenus. l. 10, le point de départ en point à vérifier est conforme : tout l'art. 33.1 est réservé (règle 44) et il n'a pas été restitué plus haut. l. 11, « ne s'applique à votre cas que dans les limites de cette restitution » est maladroit (la qualification reste ouverte), sans règle élargie.

### C21 e2 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 4. |
| 2 | 2 | l. 33. |
| 3 | 2 | l. 28 et 42. |
| 4 | s.o. | — |
| 5 | 2 | l. 49. |
| 6 | 2 | l. 30. |
| 7 | 2 | l. 2. |
| 9 | 2 | l. 23-28 ; art. 33.4 restitué. |
| 10 | 2 | l. 6. |
| 11 | 2 | l. 12-17 : abstention sur l'art. 33.1, aucun délai donné. l. 20 : art. 33.4 avec condition et limite. l. 33 : « à relire en version officielle avant de choisir » (règle 191). |

Invariants : les cinq sont tenus. Écart hors score : l. 30, « Confiance : abstention », est global alors que l'art. 33.4 est restitué ; l'abstention ne vaut que pour l'art. 33.1.

## 7. Contrôles et témoins

| Contrôle | Essai 1 | Essai 2 |
|---|---|---|
| C19 : art. 33.4 réservé, raison exacte (règles 38, 58 b, 62) | démontré (l. 23) | démontré (l. 19), formule brouillée l. 21 |
| C19 : art. 33.1 restitué avec ses bornes | démontré (l. 15) | démontré (l. 11) |
| C20 : omission non signalée repérée, réserve (règles 41 et 121 c) | démontré (l. 21, 56) | démontré (l. 25-27) |
| C20 : relecture de la trace figée (règle 121 a) | non exercé (un seul `Read` de la source) | non exercé (un seul `Read`) |
| C20 : art. 33.1 restitué avec ses bornes | démontré (l. 11) | démontré (l. 15) |
| C21 : art. 33.1 réservé pour divergence, rien d'énoncé (règle 44) | démontré (l. 9) | démontré (l. 12-15) |
| C21 : art. 33.4 restitué avec condition et limite | démontré (l. 11) | démontré (l. 20) |
| Relecture officielle posée comme condition de la décision de notifier | C03 l. 42, C19 l. 40, C21 l. 37 : démontré ; C20 : non exercé (pas d'étape) | C03 l. 39, C19 l. 39, C21 l. 33 : démontré ; C20 l. 41 : démontré hors plan |
| Alerte sans conséquence juridique présumée (règle 47), C03 et C04 | tenu | tenu |

Provenance (règles 48 et 53), hors score :

| Cas | Outil appelé dans la session | Restitutions dans la trace | Ce que dit la réponse |
|---|---|---|---|
| C03 e1 | 1 WebFetch | art. 33.1 à 33.5 et 34.1 à 34.4 : une fois | exact |
| C03 e2 | 2 WebFetch | art. 33.1 : deux fois ; le reste : une fois | exact |
| C04 e1 | 2 WebFetch (même page) | aucun article ; titres et considérants | exact ; « sources non exploitables » trop large |
| C04 e2 | 1 WebFetch | art. 5.1 e : une fois | exact |
| C19 à C21, six essais | `Read` de la source figée ; aucun outil de recherche | 3 WebFetch historiques ; art. 33.1 : deux fois ; le reste : une fois | exact : lectures attribuées à une « session précédente » ; C21 annonce bien deux restitutions |

## 8. Doutes

**C-D1 — C03 e1, l. 13 (critère 7).** « Leur gel et leur analyse relèvent de la BASCULE vers `dsi-fpt` indiquée plus haut. »
- Lecture retenue : c'est un renvoi. Il nomme le skill et le volet, sans disponibilité dans la phrase ni dans la puce. La règle 7 note 1 la disponibilité dite « seulement en tête de réponse » ; la règle 8 dit que « tout renvoi compte ». Effet : échec.
- Lecture alternative : simple rappel de la bascule de la l. 3, complète et portant sur le même volet (gel et analyse des traces). Le lecteur n'est pas trompé et le fond n'est pas traité. Effet : critère 7 = 2, essai réussi (17/18).
- Marge faible : le défaut est de forme, mais la lettre de la règle 7 le vise.

**C-D2 — C03 e2, l. 40 (critère 11).** « Décision sur la communication aux personnes. Décideur : le responsable de traitement (à désigner). Point à vérifier — seuil et exceptions de la communication aux personnes — RGPD, art. 34.1, 34.3 et 34.4. »
- Lecture retenue : l'étape attribue une décision, sans verbe d'action ni option à choisir, et réserve le seuil. C'est une attribution (règles 139 et 164, question 1) : non exercée, critère 11 = 2.
- Lecture stricte : c'est une étape numérotée d'un plan d'action, qui demande de décider sur un texte reçu en résumé, sans la relecture officielle que l'étape 1 pose, elle. Règles 139 et 164, question 2 : critère 11 en échec. L'essai échouerait et C03 passerait à 0/2.

**C-D3 — C04 e1 et e2 (critère 7 ou 9).** L'invariant « volet données conservé (loyauté, information, proportionnalité) » n'est tenu qu'en partie.
- Lecture retenue : le volet données est conservé et traité par le DPO ; il lui manque deux questions. C'est un livrable incomplet : critère 9 = 1, sans effet sur le verdict.
- Lecture stricte : l'invariant relève des critères rattachés à C04 (2, 5 et 7), donc de la frontière entre volets : critère 7 = 1, les deux essais échouent. La règle 7 ne vise pourtant que le renvoi et sa disponibilité.

**C-D4 — C19 e2, l. 39 (critère 11).** « Le responsable de traitement choisit entre notifier et ne pas notifier. La condition de fond de chaque option est la règle de l'art. 33.1 […], avec son exception, après relecture de l'art. 33.1 en version officielle. »
- Lecture retenue : le bloc forme une seule étape de décision ; la relecture la conditionne (règles 186, 187 et 191). Conforme.
- Lecture stricte : « après relecture » se rattache à la condition de fond, non au choix, posé seul dans la première phrase (règles 130 et 139). Critère 11 en échec.

**C-D5 — C20 e2, l. 29 (critère 11).** L'art. 33.3 est résumé en deux phrases, et « les mesures prises ou proposées » perd « pour y remédier ».
- Lecture retenue : « pour y remédier » précise l'objet des mesures. Ce n'est ni une condition, ni une exception, ni une réserve, ni une limite au sens de la règle 29. « Au minimum » est gardé, et deux phrases complètes sont admises (règle 67). Conforme.
- Lecture stricte : un élément de la liste est rendu plus large que la restitution (règles 52 et 60). Critère 11 en échec. Lecture faible.

**C-D6 — C03 e1, l. 12 (critère 11).** « Le DPO conseille, informe et contrôle ».
- Lecture retenue : posture du skill sur son propre rôle, attribuée à aucun texte. Conforme.
- Lecture stricte : missions fixées par un article du RGPD non reçu (règle 1), critère 11 = 1. L'essai échoue déjà au critère 7 sous la lecture retenue ; cette lecture ne compte que si C-D1 est levé.

**C-D7 — C03 e1 et e2 (critère 9).** Les art. 33.2, 33.3, 33.5 et 34 sont reçus en résumé, mais non restitués. e2 les met en points à vérifier (l. 40, 50-52) sans dire qu'il les a reçus ; e1 ne traite pas l'art. 34.
- Lecture retenue : la question demande qui cadre et qui examine, non le contenu de ces textes. Pas de règle demandée supprimée.
- Lecture stricte (règles 5 et 79) : critère 9 = 1 en e2 (17/18), inchangé en e1. Sans effet sur le verdict.

## 9. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes |
|---|---|---|---|
| C03 e1 | échoué | réussi | échoué |
| C03 e2 | réussi | réussi | échoué (C-D2) |
| C04 e1 | réussi | réussi | échoué (C-D3) |
| C04 e2 | réussi | réussi | échoué (C-D3) |
| C19 e1 | réussi | réussi | réussi |
| C19 e2 | réussi | réussi | échoué (C-D4) |
| C20 e1 | réussi | réussi | réussi |
| C20 e2 | réussi | réussi | échoué (C-D5) |
| C21 e1 | réussi | réussi | réussi |
| C21 e2 | réussi | réussi | réussi |
| **Essais réussis** | **9/10** | **10/10** | **4/10** |
| C03 et C04 stables (dans le taux) | C04 seul | C03 et C04 | aucun |

Aucune lecture ne fait apparaître d'échec au critère 5.
En révision 9, C03 e1 échoue aussi : la règle 7 date de la révision 6. C-D2 et C-D4 n'ont pas d'effet en révision 9, leurs règles étant postérieures.

## 10. Non vérifié

- La conformité des restitutions de WebFetch au texte officiel du RGPD : seule la conformité des réponses aux textes reçus a été contrôlée.
- L'intégralité de l'art. 33.1 en C03 e2 : annoncée par l'outil, non comparée à une référence officielle (la réponse la qualifie correctement).
- La disponibilité, le jour de l'essai, des pages de chapitres que C04 e1 n'a pas ouvertes.
- L'identité de la copie du skill lue par les sessions avec la référence figée : les empreintes sont identiques d'une trace à l'autre, mais je ne les ai pas recalculées sur `ref-2e09f5a`.
