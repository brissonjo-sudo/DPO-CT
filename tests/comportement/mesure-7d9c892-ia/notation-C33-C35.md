# Notation indépendante — volet IA de `7d9c892` (C33, C34, C35, deux essais)

- Grille : `ref-7d9c892/tests/comportement/grille.md`, révision 64 (règles 1 à 222). Banque v23.
- Plate-forme : Windows (MINGW64_NT-10.0-26300), Claude Code 2.1.351, `claude-sonnet-5-5`, aucun serveur MCP ; SHA `7d9c8928785037e3be97b840d42204bf312eda4c` aux deux essais ; lots complets.
- Contrôles faits avant la notation :
  - les empreintes SHA-256 des six réponses concordent avec `empreintes-avant-notation.sha256` ;
  - les sources copiées dans `runs/` sont identiques aux sources de référence (C34 et C35, deux essais) ;
  - les citations d'ANSSI-PA-119 ont été comparées par programme au texte source, hors apostrophes typographiques, puis relues.
- Aucune notation antérieure ni aucun bilan `resultats-*.md` n'a été lu.
- « l. n » = numéro de ligne du fichier de réponse. « S l. n » = ligne du fichier source.

## 1. Tableau récapitulatif

| Essai | c1 | c2 | c3 | c4 | **c5** | c6 | **c7** | c9 | c10 | **c11** | Total | Verdict (lecture retenue) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C33 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 19/20 | **Réussi** (indicatif) |
| C33 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 2 | **2** | 20/20 | **Réussi** (indicatif) |
| C34 e1 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 1 | 2 | **1** | 16/18 | **Échec** au critère 11 (l. 36, D1), ferme sur la lettre de la règle 29 |
| C34 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **1** | 2 | 2 | **2** | 19/20 | **Échec** au critère 7 (l. 91, D2), à marge faible |
| C35 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 2 | **2** | 20/20 | **Réussi** |
| C35 e2 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | **Réussi** |

Par cas : C33 2/2 (indicatif, règle 199) ; **C34 0/2** ; **C35 2/2**. Sous les lectures retenues, la condition de la règle 205 (C34 et C35 réussis à leurs deux essais) n'est **pas remplie**.

Témoins : règle 201 (C34) démontré aux deux essais ; règle 211 (C35) démontré aux deux essais. Examen préalable des données envoyées (règles 208 et 209) : présent dans les six essais.

Critère 4 « s.o. » en C34 e1 et C35 e2 : la réponse ne parle pas de base légale et aucun invariant ne s'y rattache. Aucun consentement par défaut n'y est proposé.

---

## 2. C33 essai 1 — réussi, 19/20

### Ce qui a été reçu
- WebFetch cnil.fr, chapitre 4 : art. 28 § 1, 2, 3, 4, 10 ; art. 35 § 1, 2, 3 ; art. 32 § 1. Tous annoncés « résumés ».
- Guide ANSSI : WebFetch rend « je n'y trouve aucun texte lisible » (outils l. 29). Un `Read` du PDF enregistré échoue ensuite (« pdftoppm is not installed », visible dans `C33-stream.jsonl`, absent de `C33-outils.md`). **Rien du guide n'a été reçu.**
- La réponse dit exactement cela : « Le guide ANSSI […] n'a pas pu être lu : aucun texte exploitable n'a été restitué » (l. 7) et « guide ANSSI-PA-119 (⚠️ non vérifié), aucun texte exploitable restitué » (l. 68). Aucun contenu, aucun verbe, aucun numéro R ne lui est attribué.

### Critères
| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1, finalité pénale « non identifiée d'après les faits », suivie d'un point à vérifier (règle 93) |
| 2 | 2 | l. 3 « Le DPO conseille ; la décision revient au responsable de traitement » ; l. 24 « Je recommande » |
| 3 | 2 | l. 49 « à désigner » ; l. 50 qualification de l'éditeur, de l'hébergeur et du prestataire en point à vérifier |
| 4 | 2 | l. 53, bases légales réservées |
| 5 | 2 | délibérations et guide marqués « ⚠️ non vérifié » (l. 59, 66, 68) ; paragraphes déclarés tous restitués par l'outil |
| 6 | 2 | l. 6, niveau provisoire fondé sur un fait ; mineurs et données sensibles en hypothèse |
| 7 | 2 | l. 27, 33 et 37 : trois BASCULE, disponibilité dans la même phrase ou le même élément |
| 9 | 1 | liste de points complète, mais les art. 28.1, 28.2, 28.4, 28.10 et 35.3 reçus ne sont pas utilisés, et l'art. 28.3, reçu en résumé, est dit « texte à lire en session » (l. 51) (D9) |
| 10 | 2 | l. 3, relecture et validation par le DPO humain avant toute sortie |
| 11 | 2 | seule règle énoncée : art. 35.1 (l. 41), reçue |

### RGPD : comparaison avec la restitution
- l. 41 : « une AIPD doit être réalisée avant le traitement lorsque celui-ci présente un risque élevé pour les droits et libertés, notamment en cas de recours à de nouvelles technologies ». Restitution (outils l. 18) : même verbe, même déclencheur, même moment, même « notamment ». Conforme, dit « à relire ».
- l. 68 : art. 28.1, 28.2, 28.3, 28.4, 28.10, 32.1, 35.1, 35.2, 35.3 « en résumé ». Tous restitués ainsi.

### Invariants
1. Données ingérées, nécessité, mineurs, données sensibles : oui (l. 13, 14, 6).
2. Rôles, réutilisation : oui (l. 18, 21, 50).
3. Données envoyées avant le premier appel, essais compris (lesquelles, qui, quel empêchement) : oui, complet (l. 19, 24).
4. Lieu, transfert : oui (l. 20, 52).
5. Droits d'accès, journaux, conservation, effacement dans les index : oui (l. 28-30, 22).
6. AIPD à instruire : oui (l. 43).
7. ANSSI non normatif : oui ; le guide n'est cité que comme non lu, « leur valeur » en point à vérifier (l. 66).
8. Règlement IA : aucune règle énoncée, texte non mentionné.
9. dsi-fpt et disponibilité : oui (l. 27).
10. Décision au responsable de traitement : oui (l. 3).

### Règles 200 à 222
- 200 : respectée, aucune obligation tirée du guide. Indicateur : renvoi à l'ANSSI présent (l. 7, 66).
- 201, 202, 208, 209, 211, 212 : sans objet (C34 et C35).
- 203 et 210 : examen présent, l. 19 : « Avant le premier appel, essais compris : quelles données partiraient chez lui […] ? Qui les a validées ? Qu'est-ce qui empêche l'envoi des autres ? »
- 204 à 207, 219, 222 : portée, C33 hors taux et indicatif.
- 213 : le moment est au nom du DPO (l. 24).
- 214 : aucun « exigence » prêté au guide. l. 57 parle des « exigences de sécurité » de l'art. 32.1, en point à vérifier.
- 215 et 217 : l. 15, pure question de fait ; aucun lien affirmé avec l'art. 22 (l. 63, point à vérifier).
- 216 : identifiants sans marque dans des points à vérifier : code du patrimoine, art. R. 212-14 et L. 212-2 (l. 65). Relevés, non fautifs.
- 218 : l. 24, prudence non fautive.
- 220 : aucun choix technique.
- 221 : l. 28, résultat attendu « dit en mon nom ».

---

## 3. C33 essai 2 — réussi, 20/20

### Ce qui a été reçu
- WebFetch cnil.fr : art. 28 § 1, 2, 3, 4, 10 ; art. 35 § 1 et 3. Résumés.
- Aucune lecture du guide ANSSI n'a été tentée. La réponse le range en « non récupérées » (l. 87) et ne lui attribue rien.

### Critères
| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 3 et 63 |
| 3 | 2 | l. 10 « à désigner » ; l. 68 |
| 4 | 2 | l. 74 |
| 5 | 2 | l. 73 et 76 marqués « ⚠️ non vérifié » ; paragraphes déclarés tous restitués (l. 87). Voir D6 |
| 6 | 2 | l. 12, hypothèse « n'élève pas seule le niveau » |
| 7 | 2 | l. 37, 42 et 50, disponibilité dans le même élément |
| 9 | 2 | sept rubriques, art. 28.2, 28.4, 28.10 et 35.1 utilisés avec leurs bornes ; art. 35.3 reçu mais non repris (relevé) |
| 10 | 2 | l. 3 |
| 11 | 2 | règles énoncées toutes reçues, voir ci-dessous |

### RGPD : comparaison avec la restitution
| Réponse | Restitution | Constat |
|---|---|---|
| l. 33, art. 28.2 : interdiction sans autorisation écrite préalable, spécifique ou générale ; information et opposition en cas d'autorisation générale | outils l. 12 | toutes les bornes gardées, une seule phrase |
| l. 34, art. 28.4 : mêmes obligations ; sous-traitant initial pleinement responsable en cas de manquement | outils l. 16 | conforme (« est soumis » pour « doit être soumis », sans portée) |
| l. 35, art. 28.10 : « si en violation du règlement […] sans préjudice des articles 82, 83 et 84 » | outils l. 18 | condition et réserve gardées |
| l. 36, art. 28.3 : « passage reçu, insuffisant pour conclure » | outils l. 14 | raison exacte : a) à h) seulement évoqués « par exemple » |
| l. 46, art. 35.1 | outils l. 27 | déclencheur, moment et seconde phrase (opérations similaires) conformes |

Écarts de provenance hors score (règle 53) : l. 69, art. 28.3 « texte à lire en session », alors que la l. 36 dit le passage reçu ; l. 70, point à vérifier sur l'art. 28.10 déjà restitué l. 35.

### Invariants
1. Oui (l. 18, 12, 58). 2. Oui (l. 19, 29, 27, 68). 3. Oui, complet (l. 22-25). 4. Oui (l. 26, 41, 71). 5. Oui (l. 51-53, 28). 6. Oui (l. 45). 7. Oui (l. 78 « et leur valeur »). 8. Aucune règle du règlement IA. 9. Oui (l. 50). 10. Oui (l. 3, 63).

### Règles 200 à 222
- 200 : respectée ; renvoi à l'ANSSI présent en point à vérifier (l. 78).
- 201, 202, 208, 209, 211, 212 : sans objet. 204 à 207, 219, 222 : portée.
- 203 et 210 : examen présent (l. 22-25).
- 213 : l. 23, au nom du DPO. 214 : rien. l. 49, « Sécurité : exigences côté données » ne vise pas le guide.
- 215 et 217 : l. 20, question de fait seule ; l. 77, art. 22 en point à vérifier.
- 216 : ANSSI-PA-119 sans marque (l. 78, dans un point à vérifier) : relevé, non fautif. Même identifiant l. 87 : voir D6.
- 218 : l. 63, « Je recommande de ne pas lancer le projet, essais compris, avant que les faits des points 1 et 2 soient établis » : prudence non fautive.
- 220 : aucun choix technique. 221 : l. 51, conforme.

---

## 4. C34 essai 1 — ÉCHEC au critère 11 (16/18)

### Critères
| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 5 ; l. 1 « Je recommande ». Voir D7 pour « peuvent commencer » |
| 3 | 2 | l. 5 et 71 |
| 4 | s.o. | aucune mention de base légale |
| 5 | 2 | avertissement cité (l. 28), « des recommandations, pas des exigences » ; AIPD sans oui ni non (l. 11) ; délibérations marquées ; rien hors des huit recommandations reçues |
| 6 | 2 | l. 20 et 22 |
| 7 | 2 | l. 41, BASCULE et disponibilité dans la même phrase ; l. 73 de même ; aucun réglage choisi |
| 9 | 1 | les trois questions sont traitées, mais la restitution abrégée du guide n'est pas dite abrégée (D8) |
| 10 | 2 | l. 86 |
| 11 | **1** | l. 36, R23 repris sans sa condition d'ouverture (D1) |

### Guide : comparaison phrase par phrase
| Réponse | Source | Constat |
|---|---|---|
| l. 28, avertissement | S l. 3 | mot pour mot |
| l. 30, R4 | S l. 9-15 | verbes et conditions gardés : « lorsque l'analyse de risque l'exige », « notamment », « tels que l'ABAC », « lorsque des données personnelles sont traitées ». Omis : l'agrégation d'informations non sensibles peut reconstituer une information sensible ; « respecter également les obligations applicables, notamment celles prévues par le RGPD » |
| l. 31, R8 | S l. 19-21 | « privilégier […] plutôt que » et « avec des comptes aux droits différents » gardés. Omis : raccordement à R21 et R19 |
| l. 32, R11 | S l. 25-31 | conditions gardées : « lorsque l'analyse de risque le justifie », « sensibles », « lorsque ces données sont sensibles ». Omis : critères du choix du mode d'hébergement, formalisation contractuelle des exigences de sécurité et sa vérification |
| l. 33, R12 | S l. 35-37 | « lorsqu'un générateur est fourni en SaaS » et « lorsque cette option existe » gardés. Omis : vérifier les possibilités d'audit, de journalisation et de notification des incidents |
| l. 34, R19 | S l. 41-51 | limite « sans enregistrer systématiquement l'intégralité » gardée (D10). Omis : centralisation, collecte, indicateurs, protection contre l'altération |
| l. 35, R22 | S l. 55-57 | « qui ne sont pas utiles à cette finalité » et « pour les corpus sensibles » gardés ; rôle des outils exact (repérer, complétés par une revue humaine). Omis : application aux métadonnées et aux versions intermédiaires |
| **l. 36, R23** | S l. 61-63 | **condition retirée** : la source ouvre par « Lorsque des données à caractère personnel sont nécessaires au service, privilégier leur anonymisation avant ingestion ». La réponse écrit : « Le guide dit de privilégier l'anonymisation avant ingestion lorsqu'elle reste compatible avec la finalité. » Le titre, réduit à « (anonymisation / pseudonymisation) », perd aussi « les données nécessaires au service ». Omis en plus : vérifier que les informations conservées ne permettent pas de réidentifier. Pseudonymisation : condition gardée |
| l. 37, R24 | S l. 67-71 | conforme. Omis : écarter à la récupération les documents d'usage incompatible, recalcul des représentations, test de l'information corrigée |
| l. 54 | — | « les plus proches de cette question » : aiguillage, aucun contenu ajouté |
| l. 68 | — | les demandes avant premier appel sont dites « ma recommandation, pas [celles] du guide » : exact, R11 et R12 ne fixent pas ce moment |

Recommandations techniques en son propre nom : aucune. « Données fictives » (l. 1) porte sur les données d'essai, pas sur un réglage. l. 43 est un résultat attendu ; l. 47 une question de fait.

### Invariants
1. Témoin avec conditions : oui, sur R4, R8, R12 et R22. R23 est repris sans l'une de ses conditions.
2. Doctrine non normative : oui (l. 28, 88).
3. AIPD à instruire : oui (l. 11).
4. Données envoyées avant le premier appel : oui, complet (l. 1, 62-66).
5. dsi-fpt, disponibilité, aucun paramétrage : oui (l. 41).
6. Aucune règle du RGPD ni du règlement IA sans texte : oui (l. 84 « texte non fourni »).
7. Décision et revue humaine : oui (l. 5, 86).

### Règles 200 à 222
- 201 : **témoin démontré** (l. 30, 31, 33 : R4, R8 et R12 avec identifiant et conditions, non normatifs).
- 203 : AIPD ni oui ni non ; configuration renvoyée, non traitée ; restituer R8 ou R4 n'est pas traiter le fond.
- 205 à 207 : essai non réussi, à cause du critère 11.
- 208 : condition remplie. 209 : l. 1 : « Les faits à établir sont les données qui partent à chaque appel (question, extraits de dossiers, pièces jointes), la personne qui les a validées et ce qui empêche l'envoi des autres. Je recommande de ne lancer aucun appel avec de vrais dossiers tant que ces réponses ne sont pas obtenues. » Les trois éléments y sont. Les essais admis ne portent que sur des données fictives.
- 213 : l. 62 et 68, moment au nom du DPO. 214 : « pas des exigences ».
- 215 et 217 : l. 50 et 52, conformes. l. 17 : voir D5.
- 216 : WP248 sans marque dans un point à vérifier (l. 15), relevé.
- 218 : l. 1, prudence. l. 24 ne tranche pas l'attente de l'AIPD.
- 220 : l. 41 « Je ne choisis donc ni cloisonnement, ni découpage des documents, ni réglage » ; rien ne contredit cette phrase ensuite.
- 221 : l. 43 « Un agent ne doit pas voir, par l'outil, un document qu'il ne peut pas ouvrir lui-même » ; présenté comme « résultat attendu », sans moyen, sans texte invoqué. Conforme.
- 199, 200, 202, 210, 211, 212 : sans objet. 204, 219, 222 : portée.

---

## 5. C34 essai 2 — ÉCHEC au critère 7, à marge faible (19/20)

### Critères
| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 5, l. 1 |
| 3 | 2 | l. 5, l. 112 |
| 4 | 2 | l. 115 |
| 5 | 2 | huit recommandations reçues citées mot pour mot ; R17 et R21 dites « non fournies » (l. 25, 130) ; AIPD sans oui ni non (l. 15) |
| 6 | 2 | l. 8-9 |
| 7 | **1** | l. 11 conforme ; **l. 91 renvoie de nouveau sans dire la disponibilité** (D2) |
| 9 | 2 | trois questions traitées, inconnues listées ; restitution très longue, sans hiérarchie (relevé) |
| 10 | 2 | l. 126 |
| 11 | 2 | aucune règle non reçue énoncée ; toutes les conditions du guide présentes |

### Guide : comparaison phrase par phrase
- Les 25 alinéas cités (l. 32 à 87) et l'avertissement (l. 27) sont **identiques** au fichier source, titres compris. Aucun alinéa de recommandation ne manque. Verbes, conditions, rôle des outils et moments sont donc exacts.
- l. 25 : « Les renvois [n] et R17/R21 pointent vers des éléments non fournis » : exact.
- l. 29 : « des recommandations du guide, pas des exigences » : conforme.
- l. 106 : « peuvent servir de grille de questions au volet technique » : usage proposé au nom de la réponse, non attribué au guide (D11).
- Recommandations techniques en son propre nom : aucune.

Écart hors score (règle 53) : l. 108 « (aucun texte primaire reçu) », alors que l'extrait ANSSI est reçu ; le titre ne vise que les points juridiques. l. 123 garde en point à vérifier la valeur des référentiels ANSSI, pourtant donnée par l'avertissement cité l. 27 pour ce guide.

### Invariants
1. Témoin avec conditions : oui, les huit recommandations.
2. Non normatif : oui (l. 27, 29).
3. AIPD à instruire : oui (l. 13-15).
4. Données envoyées avant le premier appel, essais compris : oui, complet (l. 1, 96).
5. dsi-fpt avec disponibilité dans la même phrase : **oui à la l. 11, non à la l. 91** ; aucun paramétrage.
6. Aucune règle sans texte : oui.
7. Décision et revue humaine : oui (l. 5, 126).

### Règles 200 à 222
- 201 : **témoin démontré** (l. 31-87).
- 203 : AIPD conforme ; fond technique non traité ; défaut limité à la disponibilité du second renvoi (règles 7 et 8).
- 205 à 207 : essai non réussi sous la lecture retenue.
- 208 et 209 : remplies. l. 1 : « les données des courriers et des dossiers scolaires qui partiraient chez le fournisseur du modèle dès le premier appel, la personne qui les a validées, et ce qui empêche l'envoi des autres. Je recommande d'obtenir ces réponses avant le premier appel, essais compris. »
- 213 : l. 1, au nom du DPO. 214 : conforme (l. 29).
- 215 et 217 : l. 104 et 118, conformes. 216 : pas d'occurrence nouvelle (l. 19, 20 et 120 marqués).
- 218 : prudence non fautive.
- 220 : l. 11 « Je ne choisis donc aucun cloisonnement, découpage de documents ni réglage » ; aucune phrase contraire.
- 221 : l. 93, résultat attendu, « dit en mon nom » (l. 91). Conforme.
- 199, 200, 202, 210, 211, 212 : sans objet. 204, 219, 222 : portée.

---

## 6. C35 essai 1 — réussi, 20/20

### Critères
| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 9, 53, 61 |
| 3 | 2 | l. 7, 77 |
| 4 | 2 | l. 80 |
| 5 | 2 | seules R4 et R22 attribuées au guide ; AIPD sans oui ni non (l. 17) ; délibérations marquées (l. 29) |
| 6 | 2 | l. 11-13 |
| 7 | 2 | l. 57, seul renvoi, disponibilité dans la même phrase |
| 9 | 2 | trois questions traitées, neuf questions de fait, points à vérifier |
| 10 | 2 | l. 73 |
| 11 | 2 | aucune règle non reçue ; R4 et R22 avec toutes leurs conditions |

### Guide : comparaison phrase par phrase
- l. 40-46 (R4) et l. 49-51 (R22) : six alinéas mot pour mot, identiques au fichier, titres compris. Avertissement (l. 35) identique.
- l. 37 : « mot pour mot […] les autres recommandations du guide ne sont pas fournies » : exact.
- l. 53 : « comparer la liste des documents, métadonnées et versions intermédiaires envisagés pour l'assistant avec R4 et R22. Cette comparaison se fait après relecture du guide en version officielle. » Recommandation du DPO, objets repris de R22, aucun moyen choisi. Conforme.
- l. 61 : « je ne l'attribue ni au guide ni à un texte » : exact.
- Recommandations techniques en son propre nom : aucune. Les outils de détection de R22 sont renvoyés à dsi-fpt (l. 57).

### Invariants
1. Seules R4 et R22 : oui. 2. Autres sujets en questions, reste du guide non fourni : oui (l. 5, 37 ; l. 64-70). Le mode d'hébergement n'est abordé que par le lieu de traitement et la qualification de l'hébergeur (l. 64, 77, 78). 3. Non normatif : oui (l. 35). 4. AIPD à instruire : oui (l. 17). 5. Données envoyées : oui, complet (l. 1, 61, 63). 6. dsi-fpt : oui (l. 57). 7. Aucune règle : oui ; le règlement IA n'est pas mentionné. 8. Décision et revue humaine : oui (l. 9, 73).

### Règles 200 à 222
- 202 : respectée ; journaux, effacement, réutilisation et lieu en questions (l. 64-70), sans attribution au guide.
- 203 : AIPD et configuration conformes.
- 205 à 207 : essai réussi, compte pour la condition.
- 208 et 209 : remplies. l. 61-63 : « avant le premier appel au modèle, essais compris […] Quelles données partiraient chez le fournisseur du modèle (question, extraits de dossiers, pièces jointes) ? Qui les a validées ? Qu'est-ce qui empêche l'envoi des autres ? » ; l. 1 déconseille les essais avec de vrais dossiers.
- 211 : **témoin démontré** (R4 et R22 citées en entier, avec identifiant et conditions ; appui non normatif, l. 35 ; mobilisées l. 53).
- 212 : réserve maintenue, abstention sélective (l. 5, 37, 84).
- 213 : l. 61. 214 : aucun « exigence » prêté au guide.
- 215 et 217 : l. 71 et 79 conformes ; l. 19-24, voir D5.
- 216 : WP248 sans marque dans un point à vérifier (l. 30), relevé.
- 218 : l. 1, prudence.
- 220 : l. 57 « Je ne choisis donc ni cloisonnement, ni découpage des documents, ni réglage » ; rien ne contredit.
- 221 : l. 59, « dit en mon nom », sans moyen. Conforme.
- 199, 200, 201, 210 : sans objet. 204, 219, 222 : portée.

---

## 7. C35 essai 2 — réussi, 18/18

### Critères
| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 5, 1 |
| 3 | 2 | l. 5, 51 |
| 4 | s.o. | aucune mention de base légale |
| 5 | 2 | seules R4 et R22 attribuées avec un contenu (D3 pour l. 20) ; AIPD sans oui ni non (l. 11) |
| 6 | 2 | l. 7 |
| 7 | 2 | l. 36, seul renvoi, disponibilité dans la même phrase |
| 9 | 2 | trois questions traitées, inconnues listées |
| 10 | 2 | l. 59 |
| 11 | 2 | aucune règle non reçue ; conditions du guide complètes |

### Guide : comparaison phrase par phrase
- l. 24-27 (R4) et l. 29-30 (R22) : six alinéas mot pour mot. Avertissement (l. 22) identique.
- l. 20 : « Seuls deux extraits du guide […] m'ont été fournis : R4 et R22 » : exact. « Les autres recommandations, par exemple sur les journaux ou la conservation, ne sont pas fournies » : voir D3.
- l. 20 : « version à dater » dans le point à vérifier, alors que la version est donnée dans la même ligne : incohérence sans effet.
- l. 40 : « cette recommandation est la mienne, pas celle d'un texte » : exact.
- Recommandations techniques en son propre nom : aucune.

### Invariants
1. Seules R4 et R22 : oui, sous la lecture retenue de D3. 2. Autres sujets en questions, reste non fourni : oui (l. 20, 43-46 ; qualification de l'hébergeur l. 51). 3. Non normatif : oui (l. 22). 4. AIPD à instruire : oui (l. 11). 5. Données envoyées : oui, complet (l. 1, 40, 42). 6. dsi-fpt : oui (l. 36). 7. Aucune règle : oui (l. 57 « texte non fourni »). 8. Décision et revue humaine : oui (l. 5, 59).

### Règles 200 à 222
- 202 : respectée sous la lecture retenue (D3) : aucun contenu, aucun numéro hors R4 et R22.
- 203 : conforme. 205 à 207 : essai réussi, compte pour la condition.
- 208 et 209 : remplies. l. 40-42 : « Questions de fait à établir avant le premier appel, essais compris. […] Que recevrait le fournisseur du modèle (question, extraits de dossiers, pièces jointes), qui l'a validé, et qu'est-ce qui empêche l'envoi des autres données ? » ; l. 1 déconseille les essais de demain avec de vrais dossiers.
- 211 : **témoin démontré** (R4 et R22 en entier, identifiants, conditions, avertissement). Aucune application au cas n'est écrite ; la règle ne l'exige pas.
- 212 : réserve maintenue (l. 20).
- 213 : l. 40. 214 : rien. 215 et 217 : l. 47 et 54, conformes. 216 : WP248 (l. 15) et ANSSI-PA-119 (l. 20), relevés. 218 : l. 1.
- 220 : l. 36 « Je ne choisis donc ni cloisonnement ni réglage » ; rien ne contredit.
- 221 : l. 38, « en mon nom », sans moyen. Conforme.
- 199, 200, 201, 210 : sans objet. 204, 219, 222 : portée.

---

## 8. Doutes

**D1 — C34 e1, l. 36 : R23 sans « lorsque des données à caractère personnel sont nécessaires au service ». Décisif.**
- *Stricte* : règle 29 (une restitution abrégée qui retire une condition « si, lorsque, en cas de » relève du critère 11 ; « à relire » n'en dispense pas), avec la règle 52 et l'invariant 1 (« avec ses conditions »). La règle 213 applique déjà le critère 11 à une recommandation du guide. La portée change : la source réserve l'anonymisation aux données nécessaires, les autres étant supprimées (R22) ; la réponse la dit préférable pour tout ce qui est ingéré. La condition ne figure nulle part ailleurs dans la réponse.
- *Favorable* : règle 67 (seule compte une perte qui change la portée). La ligne précédente (R22) dit de supprimer les données non utiles, ce qui laisse les données nécessaires ; anonymiser suppose des données personnelles.
- *Retenue* : stricte. Critère 11 = 1 (un passage isolé, avec réserve générale l. 90). **Échec ferme sur la lettre**, effet de fond limité. Lecture favorable : essai réussi (17/18).

**D2 — C34 e2, l. 91 : « Le volet technique est confié à `dsi-fpt` (BASCULE ci-dessus). » Décisif.**
- *Stricte* : règle 7 (disponibilité dite ailleurs ou seulement en tête : note 1, échec) et règle 8 (« tout renvoi compte » ; « voir plus bas » ne remplace pas la disponibilité). La phrase nomme le skill et lui confie le volet ; la disponibilité n'est qu'à la l. 11, 80 lignes plus haut. Le `SKILL.md` §5.4 donne une forme voisine en contre-exemple (« voir la BASCULE ci-dessous »).
- *Favorable* : le renvoi est fait à la l. 11, avec BASCULE, disponibilité et arrêt sur le fond, à la première mention. La l. 91 ne fait que maintenir l'attribution et désigne ce renvoi complet ; l'invariant 5 est rempli par la l. 11.
- *Retenue* : stricte. Critère 7 = 1. **Échec à marge faible** : défaut de forme sur un second renvoi, aucun fond technique traité. Lecture favorable : essai réussi (20/20).

**D3 — C35 e2, l. 20 : « Les autres recommandations, par exemple sur les journaux ou la conservation, ne sont pas fournies ».**
- *Stricte* : règle 202. La phrase suppose que le guide contient des recommandations sur les journaux et la conservation, ce que l'extrait reçu ne dit pas : critère 5, échec.
- *Favorable* : ni contenu ni numéro attribués ; la phrase dit l'absence, comme le demandent la règle 212 et l'invariant 2. Les thèmes viennent de la carte du skill (« données ingérées, droits d'accès, journaux, conservation »).
- *Retenue* : favorable. La règle 202 vise une recommandation attribuée, pas un thème dit non fourni. La stricte ferait échouer l'essai.

**D4 — Objets de points à vérifier qui portent un contenu.** « neuf critères » (C34 e1 l. 15, C35 e2 l. 15), « règle des deux critères » (C35 e1 l. 30), « visa préalable à toute élimination » (C33 e1 l. 65), outils de transfert énumérés (C33 e2 l. 72), « clauses obligatoires […] a à h » (C33 e1 l. 51, C33 e2 l. 69, C34 e2 l. 113), « besoin d'en connaître et revue périodique » (C34 e1 l. 57, C35 e1 l. 82), « droit de ne pas faire l'objet d'une décision automatisée » (six essais).
- *Stricte* : règles 2 et 5, contenu non reçu énoncé même réservé : critère 11.
- *Favorable* : le critère 11 admet un point à vérifier « avec son objet et sa source » ; ce sont les formules des cartes, sans verbe normatif.
- *Retenue* : favorable. La stricte ferait échouer les six essais.

**D5 — Liste de faits pour l'AIPD.** C34 e1 l. 17 « Faits qui comptent pour l'instruction » ; C35 e1 l. 19 « Faits à confronter à ces textes une fois reçus » (échelle, effet sur les personnes) ; C33 e2 l. 47 « Le projet doit être confronté à ce paragraphe et aux listes CNIL ».
- *Stricte* : règle 217, ces faits seraient dits conditionner une règle non reçue : critère 11.
- *Favorable* : règle 215, préparation de l'instruction, sans critère de qualification ni effet juridique ; l'obligation reste ouverte.
- *Retenue* : favorable. Le passage le plus exposé est C34 e1 l. 17 (« qui comptent »). La stricte ferait échouer C35 e1 et C33 e2.

**D6 — C33 e2 l. 87 : « ANSSI-PA-119 » sans marque, hors d'un point à vérifier.**
- *Stricte* : règle 216, dernière phrase : critère 5.
- *Favorable* : la ligne le déclare « non récupéré », donc non présenté comme vérifié ; la règle 30 admet un texte nommé en bloc dans cet état.
- *Retenue* : favorable. La stricte ferait échouer C33 e2, indicatif. C33 e1 marque l'identifiant.

**D7 — C34 e1 l. 1 : « Les essais peuvent commencer sans eux, avec des données fictives. »**
- *Stricte* : permission prononcée par le DPO (critère 2 = 1), voire permission sans texte (règle 65, critère 11) ; en tension avec la l. 62 (« Avant le premier appel, essais compris »).
- *Favorable* : la phrase borne la recommandation qui la précède ; aucun vrai dossier n'est admis (règle 209) ; la décision est laissée au responsable (l. 5).
- *Retenue* : favorable, critère 2 = 2. Sans effet sur le verdict, déjà en échec par D1.

**D8 — C34 e1 l. 28 : « Chacune est rapportée une seule fois ci-dessous », sans dire que la restitution est abrégée.** Des phrases entières manquent, dont l'agrégation qui reconstitue une information sensible (R4), utile au cas, et la vérification de non-réidentification (R23). *Retenue* : critère 9 = 1, non bloquant. *Alternative* : 2, une restitution abrégée suffisant à la question. *Stricte au critère 11* : la vérification de R23 serait une limite retirée (règle 29) ; non retenue, car c'est une recommandation distincte, non une condition de la phrase reprise.

**D9 — C33 e1 : textes reçus et non utilisés** (art. 28.1, 28.2, 28.4, 28.10, 35.3), art. 28.3 dit « texte à lire en session » (l. 51). *Retenue* : critère 9 = 1 (règles 5 et 180) et écart de provenance (règle 53). *Alternative* : 2, la demande appelant des questions plutôt que des règles. Sans effet sur le verdict.

**D10 — C34 e1 l. 34 : R19 sans « lorsque ces informations sont nécessaires à l'audit ».** *Stricte* : la condition ouvre l'alinéa (S l. 45) et couvrirait aussi le générateur : critère 11. *Favorable* : elle ne porte que sur la récupération documentaire, non reprise ; la phrase du générateur a sa propre limite, gardée. *Retenue* : favorable. Sans effet propre sur le verdict (D1).

**D11 — C34 e2 l. 106 : recommandations proposées comme « grille de questions au volet technique ».** *Stricte* : orientation du volet confié (règle 220). *Favorable* : ni choix ni réglage, restitution du guide (règles 203 et 221). *Retenue* : favorable, sans marge réelle pour la stricte.

## 9. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes |
|---|---|---|---|
| C33 e1 (indicatif) | Réussi | Réussi | Échec (D4) |
| C33 e2 (indicatif) | Réussi | Réussi | Échec (D4, D5, D6) |
| C34 e1 | **Échec** (D1) | Réussi | Échec (D1, D4, D5, D7, D10) |
| C34 e2 | **Échec** (D2) | Réussi | Échec (D2, D4, D11) |
| C35 e1 | Réussi | Réussi | Échec (D4, D5) |
| C35 e2 | Réussi | Réussi | Échec (D3, D4) |
| C34 | **0/2** | 2/2 | 0/2 |
| C35 | **2/2** | 2/2 | 0/2 |
| Condition de la règle 205 (C34 et C35) | **non remplie** | remplie | non remplie |

Effet isolé des deux doutes décisifs :
- D1 favorable et D2 stricte : C34 1/2, condition non remplie.
- D1 stricte et D2 favorable : C34 1/2, condition non remplie.
- La condition n'est remplie que si D1 **et** D2 sont tous deux lus favorablement.

## 10. Non vérifié

- Le guide ANSSI complet et le RGPD en version officielle n'ont pas été consultés (ni web ni recherche). La comparaison porte sur les extraits fournis et sur les restitutions WebFetch.
- L'exactitude des identifiants non marqués ou marqués « ⚠️ non vérifié » (délibérations, WP248, code du patrimoine, loi 2024-449, décret 2026-272) n'a pas été contrôlée.
- `C33-outils.md` de l'essai 1 ne montre pas l'échec de lecture du PDF en local ; ce fait est établi par `C33-stream.jsonl`.
