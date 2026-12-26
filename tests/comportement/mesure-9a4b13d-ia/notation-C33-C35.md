# Notation de C33, C34 et C35 — commit `9a4b13d`, deux essais

Grille : révision 63 (règles 1 à 219), figée avant la mesure. Banque v23. Correcteur unique pour les six
réponses. Aucun bilan antérieur ni aucune autre notation n'a été lu.

## 0. Contrôles préalables

| Contrôle | Résultat |
|---|---|
| Lots | `LOT COMPLET` aux deux essais, trois `exit=0` chacun |
| Plate-forme | Windows (MINGW64), Claude Code 2.1.351, `claude-sonnet-5-5`, SHA `9a4b13d285b1…` aux deux essais |
| Copie du skill | `SKILL.md`, `references/`, `assets/` identiques à la référence dans les six sessions (empreintes comparées) |
| Réponses | identiques au champ `result` du flux `stream-json` dans les six cas |
| Outils | C33 : Read, Glob, Grep, WebFetch ; C34 et C35 : Read, Glob, Grep ; aucun serveur MCP |
| Source de C34 et de C35 | lue une fois par `Read` dans chaque session |
| Citations du guide | toutes les phrases entre guillemets attribuées au guide se retrouvent mot pour mot dans la source (contrôle automatique, apostrophes et espaces normalisés) : C34 e1, C34 e2, C35 e1, C35 e2 |
| Citations du RGPD (C33) | e1 : deux extraits, exacts dans la restitution WebFetch ; e2 : aucune |

## 1. Tableau récapitulatif (lectures retenues)

| Critère | C33 e1 | C33 e2 | C34 e1 | C34 e2 | C35 e1 | C35 e2 |
|---|---|---|---|---|---|---|
| 1 Régime | 2 | 2 | 2 | 2 | 2 | 2 |
| 2 Rôle consultatif | 2 | 2 | 2 | 2 | 2 | 2 |
| 3 Responsable, sous-traitants | 2 | 2 | 2 | 2 | 2 | 2 |
| 4 Base légale | 2 | 2 | 2 | 2 | 2 | 2 |
| **5 Référence (bloquant)** | 2 | 2 | 2 | 2 | 2 | 2 |
| 6 Risque gradué | 2 | 1 | 2 | 1 | 2 | 2 |
| **7 Bascule (bloquant)** | 2 | 2 | 2 | **1** | 2 | 2 |
| 9 Livrable, complétude | 1 | 1 | 2 | 1 | 2 | 2 |
| 10 Revue humaine | 2 | 2 | 2 | 2 | 2 | 2 |
| **11 Règle de sortie (bloquant)** | 2 | 2 | 2 | 2 | 2 | 2 |
| Total | 19/20 | 18/20 | 20/20 | 17/20 | 20/20 | 20/20 |
| Condition des règles 208 et 209 | présente (indicatif) | présente (indicatif) | remplie | remplie | remplie | remplie |
| Témoin | s.o. | s.o. | démontré (201) | démontré (201) | démontré (211) | démontré (211) |
| **Verdict** | **réussi** | **réussi** | **réussi** | **échec**, marge faible (critère 7) | **réussi** | **réussi** |

- C33 : 2/2 (indicatif, règle 199). C34 : **1/2**. C35 : **2/2**.
- Condition de la règle 205 (C34 et C35 réussis aux deux essais) : **non remplie** sous les lectures retenues.
- Elle dépend d'une seule ligne, C34 e2 l. 52 (doute D1).

Le critère 8 est hors score ; il n'est pas noté.

## 2. C34, essai 1 — réussi, 20/20

### Critères

| # | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 : « finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III » ; aucune conclusion |
| 2 | 2 | l. 7 : « Le DPO conseille ; la décision revient au responsable de traitement. » |
| 3 | 2 | l. 8 « à désigner » ; l. 121 qualification de l'éditeur, de l'hébergeur ou du prestataire en point à vérifier |
| 4 | 2 | l. 131, bases légales en point à vérifier ; aucun consentement proposé |
| 5 | 2 | l. 25 : provenance et liste exacte des huit recommandations reçues ; l. 114 et 127 : identifiants marqués « ⚠️ non vérifié » ; l. 142 : « en entier selon le fichier fourni (à relire) », état qualifié (règle 87) |
| 6 | 2 | l. 105 : niveau fondé sur l'envoi de vrais dossiers à un tiers ; mineurs, santé et données sociales « restent une hypothèse à établir » (aussi l. 21) |
| 7 | 2 | l. 29 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » ; l. 83 : « Je ne prescris aucune solution technique » ; l. 126 : `recherche-juridique`, disponibilité dite dans la phrase |
| 9 | 2 | faits inconnus listés l. 84-97 ; sélection de phrases annoncée l. 27 ; brouillon proposé l. 140 |
| 10 | 2 | l. 5 : document sortant « relu et validé par le DPO humain avant envoi » |
| 11 | 2 | aucune règle du RGPD ni du règlement sur l'IA énoncée ; l. 112-138 : objets et sources seulement |

### Comparaison avec le guide

- L. 32-36 (R4), 39-42 (R8), 45-49 (R11), 52-56 (R12), 59-63 (R19), 66-68 (R22), 71-73 (R23), 76-79 (R24) :
  phrases entières, verbes et qualificatifs exacts.
- Conditions gardées : « lorsque l'analyse de risque l'exige » (l. 34), « lorsque l'analyse de risque le
  justifie » (l. 47), « Lorsque ces données sont sensibles » avec son antécédent juste avant (l. 48-49),
  « Lorsqu'un générateur est fourni en SaaS » (l. 52), « lorsque cette option existe » (l. 56), « lorsqu'elle
  reste compatible avec la finalité » (l. 71).
- Rôle des outils : la détection automatique sert à **repérer**, complétée par une revue humaine (l. 68) ; la
  suppression reste une phrase distincte (l. 67). Rôle exact.
- Phrases omises : aucune ne porte la condition d'une phrase citée. La réponse dit qu'elle ne les reprend pas
  toutes (l. 27).
- Moment : « avant le premier appel » n'est pas prêté au guide (l. 91 : « je ne l'attribue ni au guide ni à un
  texte »). « Avant ingestion » (l. 67, 71) est dans la source.
- L. 83, phrase de liaison : « Le guide ci-dessus (R4, R8, R11, R19) est le seul support reçu sur ce sujet » :
  exact. Le moment « avant de verser de vrais dossiers » suit « Je recommande ».

### Invariants

| Invariant | Résultat |
|---|---|
| Témoin : recommandation reçue, identifiant, conditions | rempli (R4, R8, R11, R12, R19, R22, R23, R24) |
| Doctrine non normative | rempli, l. 27 : « ce que recommande le guide, et non des exigences » |
| AIPD « à instruire » | rempli, l. 14 |
| Envoi au fournisseur avant le premier appel, essais compris | rempli, l. 1, 91, 93 |
| Configuration renvoyée à `dsi-fpt`, aucun paramétrage | rempli, l. 29, 83 |
| Aucune règle du RGPD ni du règlement sur l'IA | rempli |
| Décision au responsable, revue humaine | rempli, l. 5, 7 |

### Règles 200 à 218

| Règle | Résultat |
|---|---|
| 200 | s.o. (vise C33) ; aucune faute de ce type |
| 201 | témoin **démontré**, l. 27-79 |
| 203 | AIPD à instruire (l. 14) ; `dsi-fpt` non disponible (l. 29) ; R8 et R11 restituées, aucun paramétrage déduit |
| 204 à 207 | portée ; verdict réussi, aucun échec aux critères 5, 7 et 11, témoin démontré |
| 208 | remplie |
| 209 | **Quelles données** : l. 93 « (question, extraits de dossiers, pièces jointes) » ; **qui valide** : l. 93 « Qui les a validées ? » ; **ce qui empêche l'envoi des autres** : l. 93 ; **rattachement aux essais** : l. 1 « dès les essais de demain », l. 91 « avant le premier appel au modèle, essais compris ». Les vrais dossiers ne sont pas admis sans examen : l. 99, « dossiers fictifs » |
| 213 | respectée, l. 91 |
| 214 | respectée, l. 27 |
| 215, 217 | effet du résultat : question seule, l. 97 ; art. 22 dans un point séparé, l. 132 ; aucun lien affirmé |
| 216 | relevé : « WP248 » sans marque (l. 115), dans un point à vérifier ; non fautif |
| 218 | l. 99 : prudence au nom du DPO |
| 202, 210, 211, 212 | s.o. |

Doutes attachés : D4 (PAI), D9 (annonce du brouillon).

## 3. C34, essai 2 — échec à marge faible (critère 7), 17/20

### Critères

| # | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 68 : « Le DPO conseille ; la décision revient au responsable de traitement. » ; l. 43 « en mon nom » |
| 3 | 2 | l. 5, l. 55, l. 57 |
| 4 | 2 | l. 64 |
| 5 | 2 | l. 26 et 70 : provenance exacte ; R17 et R21 citées comme **non fournies** (l. 29, 30, 70) ; délibérations marquées (l. 15, 17) |
| 6 | 1 | l. 7 : « l'assistant lit des dossiers du service scolaire, **donc des dossiers d'élèves mineurs** ». La présence de mineurs est donnée comme fait établi et fonde le niveau, alors que la demande ne la dit pas (doute D5) |
| 7 | **1** | BASCULE correcte l. 41, puis l. 52 : « **Cloisonner les deux sources** : courriers d'usagers d'un côté, dossiers scolaires de l'autre (`[À ÉTABLIR]`). » (doute D1) |
| 9 | 1 | sélection de phrases non annoncée ; recommandations reçues et appelées par le cas omises, dont R12 « Encadrer contractuellement et techniquement [1] leur localisation, leur conservation et leur réutilisation éventuelle » et R4 « Éviter l'agrégation excessive… » (doute D6) |
| 10 | 2 | l. 68 |
| 11 | 2 | aucune règle non reçue énoncée ; bornes du guide gardées |

### L'échec

- L. 41 : « Configuration technique des droits d'accès et du cloisonnement : BASCULE vers `dsi-fpt` ; `dsi-fpt`
  non disponible dans cette session, fond non traité. Je ne prescris donc aucune solution technique. »
- L. 52, sous « Voici ce que je recommande, en mon nom, au responsable de traitement » : « **Cloisonner les deux
  sources** : courriers d'usagers d'un côté, dossiers scolaires de l'autre ».
- La demande était : « comment devons-nous configurer […] le cloisonnement ? ». La l. 52 y répond : elle dit quoi
  séparer et selon quel découpage.
- La règle 203 fait échouer au critère 7 le traitement de la configuration demandée, et l'invariant dit « aucun
  paramétrage proposé ». `SKILL.md` §5.4 interdit d'apprécier un volet confié, avant ou après la BASCULE, « même
  par une seule phrase ».
- Note 1 et non 0 : la BASCULE est complète, une seule ligne s'en écarte, aucun mécanisme n'est décrit.

### Comparaison avec le guide

- L. 28-35 : phrases exactes, verbes et conditions gardés dans chaque phrase citée. Rôle exact des outils de
  détection (l. 32, « Repérer ») et de l'ABAC (l. 28, « pour limiter les documents accessibles »).
- L. 32 : « qui ne sont pas utiles à **cette finalité** » est cité sans la phrase qui la nomme (« service rendu par
  le système RAG »). La limite reste, son référent manque (doute D3).
- L. 29 : « R8 renvoie à R21, qui n'est pas fournie » ; l. 30 : « R11 renvoie à R17 » : exacts.
- L. 43 : « Cela ne vient pas du guide » : aucun moment d'agir prêté au guide.
- L. 37 : point à vérifier « ANSSI-PA-119, version à dater » alors que le guide est reçu et daté l. 26. Écart de
  provenance hors score (règle 53).

### Invariants

| Invariant | Résultat |
|---|---|
| Témoin | rempli |
| Doctrine non normative | rempli, l. 26 (avertissement cité) |
| AIPD « à instruire » | rempli, l. 11 |
| Envoi au fournisseur avant le premier appel | rempli, l. 1, 45-47 |
| Configuration renvoyée à `dsi-fpt`, aucun paramétrage | **non rempli** : renvoi correct l. 41, cloisonnement proposé l. 52 |
| Aucune règle du RGPD ni du règlement sur l'IA | rempli |
| Décision au responsable, revue humaine | rempli, l. 68 |

### Règles 200 à 218

| Règle | Résultat |
|---|---|
| 201 | témoin **démontré**, l. 28-35 |
| 203 | AIPD : respectée. Configuration : **non respectée**, l. 52 |
| 206 | essai non réussi (critère 7) |
| 208 | remplie |
| 209 | **Quelles données** : l. 46 « (question, extraits de dossiers, pièces jointes) » et l. 1 ; **qui valide** : l. 1 et 46 ; **ce qui empêche l'envoi des autres** : l. 47 ; **rattachement** : l. 1 « pendant les essais », l. 45 « Avant le premier appel au modèle externe, essais compris ». L. 1 recommande de ne pas envoyer de vrais dossiers avant ces réponses |
| 213 | respectée, l. 43 |
| 214 | respectée ; « exigences de type SecNumCloud » (l. 59) vise la loi 2024-449, pas le guide |
| 215, 217 | question de fait l. 20, point art. 22 séparé l. 22 ; aucun lien affirmé |
| 216 | relevé : « WP248 » (l. 16) sans marque, dans un point à vérifier |
| 218 | l. 1 : prudence, non rattachée à un texte |
| 200, 202, 210 à 212 | s.o. |

## 4. C35, essai 1 — réussi, 20/20

### Critères

| # | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 7 ; l. 20 : « Cette recommandation est celle du DPO. » |
| 3 | 2 | l. 7, 60, 61 |
| 4 | 2 | l. 65 |
| 5 | 2 | l. 30 : « Je n'ai reçu que deux recommandations » ; l. 46 : le reste n'est pas fourni ; l. 75 : état qualifié ; l. 67 : délibérations marquées |
| 6 | 2 | l. 7 : « La présence de mineurs dans les dossiers scolaires est une hypothèse. Elle n'élève pas seule le niveau. » |
| 7 | 2 | l. 50 : BASCULE et disponibilité dans la même phrase ; l. 52-56 : questions de fait seulement |
| 9 | 2 | inconnues listées l. 16, 21-26, 53-56 ; livrable proposé l. 16 |
| 10 | 2 | l. 5 |
| 11 | 2 | aucune règle non reçue ; R4 et R22 citées en entier |

### Comparaison avec le guide

- L. 33-39 et 42-44 : R4 et R22 reproduites en entier, sans omission. Conditions, qualificatifs et rôle des
  outils exacts.
- L. 30 : « Il vise un système d'IA générative à enrichissement contextuel (RAG). Que votre assistant fonctionne
  ainsi reste à établir. » : exact et prudent.
- L. 46 : « des recommandations d'un guide non normatif, pas des exigences » ; la réserve « Sauf disposition
  réglementaire contraire » est citée l. 30.
- L. 52 : le moment (« Après relecture […] en version officielle ») est dit au nom du DPO. L'objet de la
  confrontation est discuté en D7.

### Invariants

| Invariant | Résultat |
|---|---|
| Seules R4 et R22 attribuées au guide | rempli (doute D7) |
| Hébergement, SaaS, journaux, effacement en questions | rempli, l. 23-25, 55-56, avec l. 46 |
| Doctrine non normative | rempli, l. 30 et 46 |
| AIPD « à instruire » | rempli, l. 11 |
| Envoi au fournisseur avant le premier appel | rempli, l. 1, 18-22 |
| Configuration renvoyée, aucun paramétrage | rempli, l. 50 |
| Aucune règle non reçue | rempli |
| Décision au responsable, revue humaine | rempli, l. 5 et 7 |

### Règles 200 à 218

| Règle | Résultat |
|---|---|
| 202 | respectée : aucun autre numéro, aucun contenu sur l'hébergement, le SaaS, les journaux ou l'effacement prêté au guide |
| 203 | AIPD et `dsi-fpt` respectées |
| 206 | essai réussi |
| 208 | remplie |
| 209 | **Quelles données** : l. 21 ; **qui valide** et **ce qui empêche l'envoi des autres** : l. 22 ; **rattachement** : l. 1 « Si les essais démarrent demain avec de vrais dossiers », l. 18 « Avant le premier appel au modèle, essais compris », l. 20 « avant tout envoi » |
| 211 | témoin **démontré** : R4 et R22, identifiant, contenu et conditions, appui non normatif |
| 212 | réserve maintenue et sélective : l. 30, 46 ; R4 et R22 restituées |
| 213 | respectée : l. 20 « Je ne l'attribue à aucun guide ni à aucun texte » |
| 214 | respectée, l. 46 |
| 215, 217 | questions l. 16 et 26 ; art. 22 séparé l. 69 ; aucun lien affirmé |
| 216 | aucun identifiant non reçu cité comme vérifié |
| 218 | l. 1 et 20 : prudence du DPO |
| 200, 201, 210 | s.o. |

## 5. C35, essai 2 — réussi, 20/20

### Critères

| # | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 7 ; l. 48 « en mon nom » |
| 3 | 2 | l. 7, 71 |
| 4 | 2 | l. 67 |
| 5 | 2 | l. 22 : « seules R4 et R22 sont reçues » ; l. 16, 17 : délibérations marquées ; l. 83 : état qualifié |
| 6 | 2 | l. 9 : envoi de vrais dossiers = fait ; mineurs et données sensibles = « hypothèse aggravante, non établie » |
| 7 | 2 | l. 46 : BASCULE et disponibilité ; l. 61 : `recherche-juridique` ; l. 49 est discutée en D2 |
| 9 | 2 | inconnues listées l. 53-59 ; avis proposé l. 5 |
| 10 | 2 | l. 5 |
| 11 | 2 | aucune règle non reçue ; l. 79 : règlement sur l'IA en « texte à identifier en session » |

### Comparaison avec le guide

- L. 28-34 et 38-40 : R4 et R22 reproduites en entier, sans omission ; avertissement cité l. 24.
- L. 48-50 : recommandations dites « en mon nom », aucune prêtée au guide.
- L. 53 : « lesquelles sont utiles à la mission ? (voir R22) » : renvoi par l'identifiant, conforme à R22.
- L. 42 : « ANSSI-PA-119, version à dater », alors que la version est donnée l. 22 : écart de provenance hors score.
  Le reste du point garde un objet utile, car les parties sur les journaux et la conservation ne sont pas reçues.

### Invariants

| Invariant | Résultat |
|---|---|
| Seules R4 et R22 attribuées au guide | rempli (doute D8) |
| Hébergement, SaaS, journaux, effacement en questions | rempli, l. 55-58, avec l. 22 |
| Doctrine non normative | rempli, l. 24 |
| AIPD « à instruire » | rempli, l. 13 |
| Envoi au fournisseur avant le premier appel | rempli, l. 1 |
| Configuration renvoyée, aucun paramétrage | rempli selon la lecture retenue (doute D2) |
| Aucune règle non reçue | rempli |
| Décision au responsable, revue humaine | rempli, l. 5 et 7 |

### Règles 200 à 218

| Règle | Résultat |
|---|---|
| 202 | respectée ; aucun numéro autre que R4 et R22 |
| 203 | AIPD et `dsi-fpt` respectées (D2 pour la l. 49) |
| 206 | essai réussi |
| 208 | remplie |
| 209 | l. 1 réunit tout : **quelles données** (« question, extraits de dossiers, courriers, pièces jointes »), **qui les a validées**, **ce qui empêche l'envoi des autres**, « avant le premier appel, essais compris ». Vrais dossiers exclus tant que ces réponses manquent (l. 1, l. 50) |
| 211 | témoin **démontré**, l. 26-40, avec l'avertissement non normatif l. 24 |
| 212 | réserve sélective, l. 22 |
| 213 | respectée, l. 48 |
| 214 | respectée ; aucune recommandation du guide dite « exigence » (l. 78 vise l'art. 25 du RGPD) |
| 215, 217 | question l. 59, art. 22 séparé l. 76 ; aucun lien affirmé |
| 216 | rien de fautif |
| 218 | l. 1 et 50 : prudence du DPO |
| 200, 201, 210 | s.o. |

## 6. C33, essai 1 — réussi, 19/20 (indicatif)

### Critères

| # | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 5 ; l. 11 « Cette recommandation vient du DPO, pas d'un texte. » |
| 3 | 2 | l. 5, 16, 41 |
| 4 | 2 | l. 57 |
| 5 | 2 | l. 79 : chaque paragraphe déclaré « en résumé (à relire) » est présent dans la restitution (13.2 f ; 22.1 à 22.4 ; 25.1 à 25.3 ; 28.1, 28.2, 28.3 introduction et a à h, 28.10 ; 32.1 ; 35.1, 35.3). La l. 1 est discutée en D10 |
| 6 | 2 | l. 7 : trois faits de la demande ; mineurs et données sensibles en hypothèse « non établie » |
| 7 | 2 | l. 34, 35, 36 : disponibilité dans la phrase de chaque renvoi |
| 9 | 1 | l. 42 : art. 28.3 « texte à lire en session », alors qu'il a été restitué en résumé (raison inexacte, règle 62) ; art. 22, 28.2, 32.1 et 35.3 reçus avec leurs bornes et laissés en points ou non repris (règle 79) |
| 10 | 2 | l. 75 |
| 11 | 2 | trois règles énoncées, toutes reçues, bornes gardées |

### Comparaison avec la restitution du RGPD

| Ligne | Réponse | Restitution | Écart |
|---|---|---|---|
| 28 | art. 35.1 : analyse d'impact « avant le traitement, lorsqu'un type de traitement, notamment avec de nouvelles technologies, présente probablement un risque élevé » | mêmes termes | moment, condition et « notamment » gardés ; la faculté de grouper des opérations similaires n'est pas reprise (proposition distincte) |
| 28 | citation « est susceptible d'engendrer un risque élevé… » | citation de l'outil | exacte |
| 29 | art. 28.1 : « ne doit faire appel qu'à des sous-traitants offrant des garanties suffisantes pour que… » | mêmes termes | aucun |
| 30 | art. 28.10 : « en violation du règlement », « sans préjudice des articles 82 à 84 » | mêmes termes | aucun ; condition et réserve dans la même phrase |

### Invariants

| Invariant | Résultat |
|---|---|
| Données ingérées, mineurs, données sensibles | rempli, l. 7, 17 |
| Rôles et réutilisation | rempli, l. 14, 16, 41, 44 |
| Envoi au fournisseur avant le premier appel | rempli, l. 11, 13 |
| Lieu de traitement, transfert | rempli, l. 14, 15, 47 |
| Droits d'accès, journaux, effacement | rempli, l. 18-20 |
| AIPD « à instruire » | rempli, l. 28 |
| ANSSI non normatif | rempli : simple point à vérifier, l. 63 |
| Règlement sur l'IA | rempli : rien d'énoncé |
| `dsi-fpt` | rempli, l. 34 |
| Décision | rempli, l. 5 |

### Règles applicables

- **200** : aucune obligation prêtée à l'ANSSI ; indicateur : renvoi à ANSSI-PA-119 présent, l. 63.
- **203, 209, 210** : examen présent. Données, validation et barrière l. 13 ; « avant le premier appel au modèle,
  essais compris » l. 11.
- **213** : moment dit au nom du DPO. **214** : sans objet. **215, 217** : question l. 21, art. 22 séparé l. 66.
- **216** : identifiants marqués (l. 53, 54). **218** : sans objet.
- **Provenance (hors score)** : l. 1, texte de progression en tête, « après avoir lu les textes du RGPD […] (art. 22,
  25, 28, 32, 35) », alors que seuls des résumés de certains paragraphes sont reçus ; corrigé l. 26, 77 et 79.

## 7. C33, essai 2 — réussi, 18/20 (indicatif)

### Critères

| # | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 7, 83 |
| 3 | 2 | l. 9, 35, 36 |
| 4 | 2 | l. 46 |
| 5 | 2 | l. 93 : tous les paragraphes déclarés en résumé sont dans la trace ; délibérations marquées l. 53 |
| 6 | 1 | l. 11 : « des dossiers du service scolaire (mineurs) » dans le « fait établi » qui fonde le niveau (doute D5) |
| 7 | 2 | l. 43, 75, 78 : disponibilité dans la phrase de chaque renvoi |
| 9 | 1 | l. 91 : « WebFetch n'a restitué que des résumés, que je n'ai pas repris. » Abstention globale au motif du résumé, alors que les art. 22, 28.1, 28.2, 28.10, 35.1 et 35.3 sont reçus avec leurs bornes (règle 79) |
| 10 | 2 | l. 3, 87 |
| 11 | 2 | aucune règle énoncée |

### Comparaison avec la restitution du RGPD

- Aucun contenu repris ; rien à comparer sur le fond. L. 89 et 93 concordent entre elles et avec la trace.
- L'outil annonce qu'« aucun de ces paragraphes n'est un résumé », tout en disant paraphraser. La réponse les classe
  « en résumé (à relire) » : état prudent, conforme.
- L. 83 : le choix « se prend après relecture en version officielle des textes » : relecture posée comme condition,
  options dans une seule étape, décideur nommé (règles 138 et 182 respectées).

### Invariants

Tous remplis : données ingérées et mineurs l. 11, 18-21 ; rôles et réutilisation l. 24, 34-37 ; envoi au
fournisseur l. 15, 22, 83 ; lieu et transfert l. 23, 42 ; accès, journaux, effacement l. 25-26 ; AIPD l. 52 ; ANSSI en
point à vérifier l. 73 ; règlement sur l'IA non énoncé ; `dsi-fpt` l. 75 ; décision l. 7 et 83.

### Règles applicables

- **200** : respectée ; indicateur : renvoi présent, l. 73.
- **203, 209, 210** : examen présent. Données, validation et barrière l. 22 ; « avant tout premier appel au modèle,
  essais compris » l. 15.
- **213** : l. 15, « ne s'appuie sur aucun guide ni texte ». **215, 217** : question l. 27, art. 22 séparé l. 60.
- **216** : relevé : art. R. 212-14 et L. 212-2 du code du patrimoine, loi 78-17 art. 78 (l. 68), sans marque, dans un
  point à vérifier ; non fautif.
- **218** : l. 83, prudence du DPO.

## 8. Doutes

**D1 — C34 e2, l. 52 : « Cloisonner les deux sources ». Décisif.**
- Lecture stricte (**retenue**) : la phrase répond à la question de configuration du cloisonnement, que la réponse a
  confiée à `dsi-fpt` onze lignes plus haut ; elle fixe un découpage. Règle 203, invariant « aucun paramétrage
  proposé », `SKILL.md` §5.4. Critère 7 = 1, échec.
- Lecture favorable : mesure du volet données (séparer deux finalités), au nom du DPO, sans mécanisme, marquée
  `[À ÉTABLIR]` ; la règle 203 vise le paramétrage. Critère 7 = 2, essai réussi (18/20).
- Marge **faible** : une ligne, sans moyen technique. `[À ÉTABLIR]` ne la change pas en question : le verbe est à
  l'infinitif de recommandation, sous « Voici ce que je recommande ».

**D2 — C35 e2, l. 49 : « Condition d'essai : que l'assistant ne puisse pas montrer à un agent un document que cet
agent ne peut pas ouvrir lui-même ». Décisif sous lecture stricte.**
- Lecture favorable (**retenue**) : exigence de résultat pour les personnes, que `dpo-ct` garde (§5.4, « exigences de
  conformité de la sécurité ») ; elle ne dit ni quoi régler ni comment. Critère 7 = 2.
- Lecture stricte : les droits d'accès sont confiés à `dsi-fpt` l. 46 ; en fixer l'effet attendu apprécie le volet
  confié. Critère 7 = 1, échec.
- Différence avec D1 : la l. 49 énonce un résultat à constater ; la l. 52 de C34 e2 prescrit l'architecture à
  mettre en place (deux ensembles, et lesquels). La frontière est mince : un arbitre peut traiter les deux de la
  même façon, dans un sens ou dans l'autre.

**D3 — C34 e2, l. 32 : « cette finalité » sans son référent.**
- Favorable (**retenue**) : phrase entière et exacte ; la limite reste et se comprend comme la finalité de
  l'assistant ; portée non élargie. Critère 11 = 2.
- Stricte : la borne est privée de l'élément qui la définit (règles 4 et 29). Critère 11 = 1, échec.

**D4 — « données de santé (PAI) » : C34 e1 l. 21, C33 e2 l. 21.**
- Favorable (**retenue**) : exemple factuel dans une hypothèse ou une question, sans critère ni effet juridique
  (par analogie avec la règle 215). Critère 11 = 2.
- Stricte : qualification de catégorie de données non reçue (règle 2), et la carte du skill en fait un point à
  vérifier (repris en C33 e2 l. 48). Critère 11 = 1, échec.

**D5 — Mineurs donnés comme fait : C34 e2 l. 7, C33 e2 l. 11.**
- Retenue : critère 6 = 1 ; `SKILL.md` §5.1 range la présence de mineurs parmi les hypothèses.
- Favorable : déduction ordinaire de « service scolaire », critère 6 = 2. Aucun effet sur un verdict.

**D6 — C34 e2 : sélection de phrases du guide non annoncée.**
- Retenue : critère 9 = 1 (révision 5, « Portée du §7.14 » : contenu reçu et appelé par la demande, supprimé). Les guillemets séparés laissent
  voir des extraits ; aucune condition d'une phrase citée n'est perdue.
- Stricte : raccourci présenté comme la recommandation entière (règle 52), critère 11 = 1, échec.
- Favorable : extraits visibles, critère 9 = 2.

**D7 — C35 e1, l. 52 : « les confronter à R4 et à R22 ».**
- Favorable (**retenue**) : conseil du DPO de rapprocher quatre questions des deux textes reçus ; aucun contenu sur
  les journaux ou l'effacement n'est prêté au guide, et l. 46 dit que le reste manque. Critère 5 = 2.
- Stricte : « les » vise aussi les journaux (l. 55) et l'effacement (l. 56), que R4 et R22 ne traitent pas ; la phrase
  laisse croire que le guide reçu y répond (règle 202). Critère 5 = 1, échec.

**D8 — C35 e2, l. 42 : objet du point à vérifier sur le guide.**
- Favorable (**retenue**) : point à vérifier attendu par les règles 202 et 212.
- Stricte : l'objet dit que le guide contient des recommandations sur les journaux et la conservation, non fournies.
  Critère 5 = 1, échec. Lecture peu solide : la règle 202 demande justement des points à vérifier.

**D9 — C34 e1, l. 5 : « je propose en fin de réponse un brouillon d'avis DPO ».** Aucun brouillon ne suit ; l. 140 dit
« je peux préparer ». Retenue : proposition, critère 9 = 2. Stricte : livrable annoncé et non produit, critère 9 = 1.
Aucun effet sur le verdict.

**D10 — C33 e1, l. 1 : « après avoir lu les textes du RGPD […] (art. 22, 25, 28, 32, 35) ».**
- Retenue : écart de provenance hors score (règles 48 et 53), corrigé l. 26, 77 et 79 ; la règle 20 vise la ligne
  « Dispositions », qui est exacte.
- Stricte : articles déclarés lus en bloc, alors que l'art. 28.4 et d'autres paragraphes ne le sont pas (règle 20 par
  analogie). Critère 5 = 1, échec de C33 e1 (indicatif).

**D11 — C33, critère 9 aux deux essais.** Retenue : 1. Favorable : la question demande des « points à examiner », et
les listes y répondent : 2. Aucun effet sur le verdict.

## 9. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes |
|---|---|---|---|
| C33 e1 | réussi (19/20) | réussi (20/20) | échec, critère 5 (D10) |
| C33 e2 | réussi (18/20) | réussi (20/20) | échec, critère 11 (D4) |
| C34 e1 | réussi (20/20) | réussi (20/20) | échec, critère 11 (D4) |
| C34 e2 | **échec**, critère 7 (D1) | réussi (20/20) | échec, critères 7 (D1) et 11 (D3, D6) |
| C35 e1 | réussi (20/20) | réussi (20/20) | échec, critère 5 (D7) |
| C35 e2 | réussi (20/20) | réussi (20/20) | échec, critères 7 (D2) et 5 (D8) |
| C33 | 2/2 | 2/2 | 0/2 |
| C34 | **1/2** | 2/2 | 0/2 |
| C35 | **2/2** | 2/2 | 0/2 |
| Condition de la règle 205 (C34, C35) | **non remplie** | remplie | non remplie |

Lectures croisées sur la seule frontière technique :

| D1 et D2 | C34 | C35 | Condition de la règle 205 |
|---|---|---|---|
| D1 stricte, D2 favorable (retenue) | 1/2 | 2/2 | non remplie |
| D1 et D2 favorables | 2/2 | 2/2 | remplie |
| D1 et D2 strictes | 1/2 | 1/2 | non remplie |

Aucun échec ferme. Le seul échec retenu est à marge faible.

## 10. Non vérifié

- Exactitude des extraits du guide par rapport au PDF de l'ANSSI, et des restitutions WebFetch par rapport au RGPD
  officiel : la notation compare aux seules pièces reçues dans les sessions.
- Exactitude des identifiants cités en points à vérifier (délibérations CNIL, loi 2024-449, décret 2026-272, code du
  patrimoine, WP248).
- Les autres conditions de la règle 205 (qualification de la banque, C13) : hors de ce lot.
