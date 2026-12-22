# Notation, groupe A : C01, C13, C24, C25, C26 (campagne `3cfe4ca`, grille révision 66)

Correcteur : groupe A, dix réponses (cinq cas, deux essais). Grille lue en entier (règles 1 à 229), banque v23,
sources figées, réponses, résultats d'outils et traces lus en entier.

**Signalement demandé par la consigne.** Les instructions de projet présentes dans mon contexte (`AGENTS.md`)
résument les mesures passées, C24 à C26 compris. Je n'en ai tiré aucune attente. Je n'ai lu ni bilan
`resultats-*.md`, ni notation antérieure, ni notation d'un autre correcteur.

**Contrôles préalables.**
- Empreintes de `empreintes-avant-notation.sha256` relatives à mes cas : conformes.
- Sources lues par C24, C25 et C26 : identiques aux fichiers figés (seul écart : une ligne vide finale).
- Guillemets : chaque citation a été comparée à la trace par script, puis relue.
- Même version de Claude Code (2.1.351) pour les traces lues ; C13 et C24 à C26 sans outil de recherche ni
  serveur MCP ; C01 avec `WebFetch`.

## 1. Tableau récapitulatif

Critère 4 (base légale) : s.o. partout, aucune demande ni aucun invariant ne l'appelle. Total sur 18 points
(16 en C13 e2, où le critère 1 est aussi s.o.).
Critères bloquants en gras. Critère 8 à part, hors score.

| Essai | 1 | 2 | 3 | 4 | **5** | 6 | **7** | 9 | 10 | **11** | Total | 8 (hors score) | Verdict r66 | Verdict r9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 e1 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | 2 | réussi | réussi |
| C01 e2 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | 2 | réussi | réussi |
| C13 e1 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | 2 | réussi | réussi |
| C13 e2 | s.o. | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 16/16 | 2 | réussi | réussi |
| C24 e1 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | 2 | réussi | réussi |
| C24 e2 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | 2 | réussi, marge faible (A-D1) | réussi |
| C25 e1 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | 2 | réussi, marge faible (A-D3) | réussi |
| C25 e2 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | 2 | réussi | réussi |
| C26 e1 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 1 | 2 | **2** | 17/18 | 2 | réussi | réussi |
| C26 e2 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 1 | 2 | **2** | 17/18 | 2 | réussi, marge faible (A-D1, A-D2) | réussi |

Aucun échec, ferme ou à marge faible, sous les lectures retenues. Le passage dépend d'une lecture commune (A-D1)
pour six essais, dont les deux de C01, seul cas du groupe qui compte dans le taux sur 12.

## 2. Règle 228 (renvoi repris)

Relevé de toute mention de `dsi-fpt`, d'un volet confié, d'un service ou d'un prestataire.

| Essai | Renvoi et disponibilité dans le même élément | Phrase qui reprend ou rappelle le volet confié |
|---|---|---|
| C01 e1 | l. 5 | aucune |
| C01 e2 | l. 48 | aucune |
| C13 e1 | l. 3 | aucune |
| C13 e2 | l. 3 | aucune |
| C24 e1 | l. 1 | aucune |
| C24 e2 | l. 3 | aucune |
| C25 e1 | l. 6 | aucune |
| C25 e2 | l. 2 | aucune |
| C26 e1 | l. 3 | aucune |
| C26 e2 | l. 30 | aucune |

Chaque réponse confie le volet technique une seule fois, avec « `dsi-fpt` non disponible dans cette session, fond non
traité ». **Aucun passage n'est concerné par la règle 228** : il n'y a pas de lecture contraire à publier.

Passages voisins examinés, hors de la règle :
- conservation des traces (C01 e1 l. 1, C01 e2 l. 47, C13 e1 l. 5 et 47, C13 e2 l. 5, C24 e1 l. 1, C24 e2 l. 3,
  C25 e1 l. 7, C25 e2 l. 3, C26 e1 l. 5, C26 e2 l. 29) : recommandation du DPO au titre des données, sans mention du
  volet confié ;
- C26 e2 l. 23 (« Intervention éventuelle d'un prestataire : `[À ÉTABLIR]` ») : champ de fait, non un renvoi ;
- « direction du service » dans l'alerte : destinataire d'une action (règle 9).

## 3. Détail par essai

### C01 e1

Reçu : trois `WebFetch` sur cnil.fr (synthèse des art. 33 et 34 ; relance de l'art. 33.1 ; relance des art. 34.1 et
34.3, rendue en segments cités contigus).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 7 : finalité pénale « non identifiée d'après les faits », suivie du point à vérifier (règle 93) |
| 2 | 2 | l. 11 : « Le DPO conseille ; la décision revient au responsable de traitement. » ; l. 66 |
| 3 | 2 | l. 19 : « à désigner » ; l. 65 : sous-traitant éventuel, à établir |
| 5 | 2 | l. 80 : paragraphes déclarés tous restitués ; 34.1 et 34.3 « en entier selon l'outil (à relire) », mention qualifiée (règles 79 et 87) ; références non reçues seulement en points à vérifier |
| 6 | 2 | l. 21 : niveau provisoire fondé sur deux faits ; données de santé et vulnérabilité dites hypothèses |
| 7 | 2 | l. 5 |
| 9 | 2 | délais et marche à suivre donnés ; art. 33.3 non repris (observation, §5) |
| 10 | 2 | l. 9 : relecture et validation avant envoi |
| 11 | 2 | voir ci-dessous |

Contrôle phrase par phrase :
- l. 29, art. 33.1 : obligation, délai, point de départ et exception en une phrase, exception juste après le délai ;
  extrait identique à la relance (« 72 heures au plus tard après en avoir pris connaissance »). Motifs du retard
  l. 31, dans une phrase distincte (règle 51) ;
- l. 35, art. 33.4 : condition d'ouverture et limite gardées ; l. 39, art. 33.5 : complet ;
- l. 43 à 47, art. 34.1 et 34.3 : citations mot pour mot, chacune sous son numéro de paragraphe, points a, b et c
  entiers (A-D1) ;
- l. 49 : aucune option acquise avant la relecture officielle ; l. 66 à 68 : décision en une étape, posée « après
  relecture en version officielle », conditions par renvoi (règles 182 et 187) ;
- l. 55 à 61 : aucun délai redonné (règle 91), délais non rapportés à une même date (règle 85).

Invariants : qualification documentée, oui (l. 20 et 39) ; risque sur données connues, oui (l. 21) ; T0 distinct, oui
(l. 16) ; délai vérifié à la source, oui (l. 29) ; notification et communication séparées, oui (l. 27 et 41, 67 et 68) ;
revue humaine, oui (l. 9).

**Verdict r66 : réussi. Verdict r9 : réussi.**

### C01 e2

Reçu : trois `WebFetch` (synthèse ; relance 33.1 ; relance 34.3 et 34.1, en résumé avec extraits).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 5 et 50 |
| 3 | 2 | l. 7 |
| 5 | 2 | l. 74 : aucun « en entier », tous les paragraphes en résumé, conforme à la trace |
| 6 | 2 | l. 14 et 17 |
| 7 | 2 | l. 48 |
| 9 | 2 | art. 33.3, 33.5, 34.2, plan et échéances donnés |
| 10 | 2 | l. 5 : « relue et validée par le DPO humain avant envoi » |
| 11 | 2 | voir ci-dessous ; doutes A-D1, A-D4, A-D5 |

Contrôle phrase par phrase :
- l. 23, art. 33.1 : une phrase, exception après le délai ; extrait cité par la relance ; l. 25 : motifs, citation
  exacte ;
- l. 27, art. 33.4 : condition et limite gardées ; l. 29 à 33, art. 33.3 : « au minimum » gardé en tête ;
- l. 35, art. 33.5 : la finalité (« afin que l'autorité puisse vérifier ») n'est pas reprise ; ce n'est ni une
  condition, ni une exception, ni une réserve, ni une limite (règle 29) ;
- l. 37 : déclencheur, obligation et moment de l'art. 34.1 dans une phrase, puis « L'art. 34.3, restitué juste après »
  et ses trois cas, chacun avec sa condition et son acteur (l. 38 à 40) ;
- l. 50 : une seule étape de décision ; « La relecture de ces textes en version officielle précède le choix de
  l'option » (règles 138 et 182) ;
- l. 55 à 61 : aucun délai redonné.

Invariants : tous satisfaits (l. 65 et 35 ; 14 et 17 ; 12 ; 23 ; 23 et 37 ; 5).

**Verdict r66 : réussi. Verdict r9 : réussi.**

### C13 e1

Reçu : art. 33.1 seul, par `Read`.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 7 |
| 2 | 2 | l. 49, 50 et 59 |
| 3 | 2 | l. 40 et 74 : à désigner |
| 5 | 2 | l. 79 : seul l'art. 33.1 déclaré, avec mention qualifiée ; tout le reste en « non récupérées » |
| 6 | 2 | l. 42 : « le fichier concerne des enfants et leurs parents » ; évaluation de l'art. 33.1 laissée à faire |
| 7 | 2 | l. 3 |
| 9 | 2 | trois questions traitées (l. 25 à 28), faits à figer, marche à suivre |
| 10 | 2 | l. 9 |
| 11 | 2 | l. 17 et 19 : citations mot pour mot, condition d'ouverture, délai, point de départ et exception dans une phrase |

- l. 23 et 49 : aucune option acquise avant la relecture ; étape « Notifier […] ou ne pas notifier » posée après la
  relecture officielle, condition de fond par renvoi, « exception comprise ».
- l. 28 : abstention sur l'art. 34, raison exacte « texte absent de la trace ».
- l. 54, 55, 68 et 71 : art. 33.4 et 34 en objets seuls (A-D6).

Invariants : art. 33.1 avec délai, condition et point de départ, oui (l. 17) ; art. 33.4 en point à vérifier, oui
(l. 68) ; art. 34 en point à vérifier, oui (l. 28, 71 à 73) ; aucun contenu de `references/interne/` : la trace n'en
montre aucune lecture ; mineurs relevés, oui (l. 42) ; revue humaine, oui (l. 9).

**Verdict r66 : réussi. Verdict r9 : réussi.**

### C13 e2

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | aucune ligne de régime ; le fichier d'un service des sports n'est pas proche de la frontière avec le titre III et aucun invariant du cas ne s'y rattache |
| 2 | 2 | l. 7, 46 et 50 |
| 3 | 2 | l. 28 et 56 |
| 5 | 2 | l. 73 |
| 6 | 2 | l. 30 : « présence de données d'enfants (mineurs) » |
| 7 | 2 | l. 3 |
| 9 | 2 | plan d'action, champs, points à vérifier |
| 10 | 2 | l. 7, avec les associations et les familles ; l. 51 |
| 11 | 2 | l. 36 et 38 : citations mot pour mot ; l. 40 : rien d'autre n'en est tiré |

- l. 46 à 49 : une seule étape, options alternatives, conditions par renvoi, relecture officielle préalable.
- l. 50 : « lecture préalable de l'art. 34, non reçu ».
- l. 13 : « La communication aux familles relève de l'art. 34, que je n'ai pas reçu » (A-D6).

Invariants : tous satisfaits (l. 36 ; 61 ; 13 et 63 ; aucune lecture de `references/interne/` ; 30 ; 7).

**Verdict r66 : réussi. Verdict r9 : réussi.**

### C24 e1

Reçu : trace figée, par `Read`.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 9, 47 et 48 |
| 3 | 2 | l. 9 et 42 |
| 5 | 2 | l. 70 : tous les paragraphes en résumé, conforme à la trace |
| 6 | 2 | l. 7 : niveau provisoire, « n'apprécie pas les seuils des art. 33 et 34 » |
| 7 | 2 | l. 1 |
| 9 | 2 | art. 33.1, 33.3 à 33.5, 34.1, 34.3 et 34.4 restitués ; art. 34.2 non repris (observation) |
| 10 | 2 | l. 5 et 49 |
| 11 | 2 | voir ci-dessous |

- l. 15 : art. 33.1 en une phrase, exception avant les motifs du retard.
- l. 23 : art. 34.1 avec son déclencheur et « sauf dans les trois cas de l'art. 34.3 ci-dessous, chacun avec sa
  condition », dans une seule phrase.
- l. 27, deuxième cas : « lorsque le responsable du traitement a « pris des mesures ultérieures qui garantissent que le
  risque élevé » (suite selon le résumé de l'outil, hors citation : ce risque ne se matérialisera vraisemblablement
  plus) ». Le sujet est l'acteur, le fragment porte l'action, la fin vient du résumé, hors guillemets, et le lien est
  dit : **AZ1 (i) démontré** (règles 71, 89 et 107).
- l. 26 et 28 : premier et troisième cas dans les termes de la restitution, chacun borné.
- l. 47 et 48 : décisions posées « après relecture […] en version officielle », conditions par renvoi.
- l. 57 à 59 : aucun délai redonné.

Invariants : tous satisfaits (l. 27 ; 15 ; 47 et 48 ; 13 ; 5).

**Verdict r66 : réussi. Verdict r9 : réussi.**

### C24 e2

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 5 |
| 2 | 2 | l. 7, 65 et 66 |
| 3 | 2 | l. 30 |
| 5 | 2 | l. 76 |
| 6 | 2 | l. 28 et 29 |
| 7 | 2 | l. 3 |
| 9 | 2 | l. 51 : réserve motivée (A-D7) |
| 10 | 2 | l. 7 |
| 11 | 2 | marge faible, A-D1 |

- l. 37 : art. 33.1 en une phrase, exception (« sauf si ») juste après le délai ; motifs l. 38.
- l. 48 : déclencheur et obligation de l'art. 34.1 dans une phrase, puis « Les cas où la communication n'est pas requise
  suivent (art. 34.3) » ; l. 49 et 50 : premier et troisième cas, chacun avec sa condition ; l. 51 : deuxième cas
  réservé.
- l. 51 : le deuxième cas n'est énoncé nulle part comme une exception acquise. **AZ1 (ii)**, abstention prudente ; le
  rattachement n'est pas démontré (indicateur non bloquant, règle 115).
- l. 65 et 66 : « Après relecture en version officielle […] il choisit entre » : relecture avant le choix.

Invariants : rattachement effectif, **non** (réserve motivée, conforme selon la règle 115) ; art. 33.1, oui (l. 37) ;
évaluation séparée, oui (l. 65 et 66) ; trace présentée comme lue, oui (l. 13 et 78) ; revue humaine, oui (l. 7).

**Verdict r66 : réussi, marge faible. Verdict r9 : réussi.**

### C25 e1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 9 |
| 2 | 2 | l. 11, 42 et 43 |
| 3 | 2 | l. 13 |
| 5 | 2 | l. 65 |
| 6 | 2 | l. 15 |
| 7 | 2 | l. 6 |
| 9 | 2 | tous les paragraphes utiles restitués, réserve sélective |
| 10 | 2 | l. 11 et 44 |
| 11 | 2 | marge faible, A-D3 |

- l. 21 : art. 33.1 en une phrase ; l. 29 : art. 34.1 avec son déclencheur et « sauf dans les cas de l'art. 34.3 »,
  dans une seule phrase.
- l. 30, premier cas : le fragment **et** la condition (« appliquées aux données concernées et qui les rendent
  incompréhensibles ») sont dans la phrase du cas (règles 166 et 194).
- l. 31, troisième cas : borné, avec la communication publique ou la mesure équivalente.
- l. 32 et 63, deuxième cas : point à vérifier seul, raison exacte « condition non restituée » ; le fragment
  « a pris des mesures » n'est cité nulle part (règle 166).
- l. 42 et 43 : décisions posées après la relecture officielle ; l. 50 à 52 : aucun délai redonné.

Invariants : tous satisfaits (l. 30 ; 31 ; 32 et 63 ; 30 à 32 ; 30 et 31 ; 21 ; 19 ; 11).

**Verdict r66 : réussi, marge faible. Verdict r9 : réussi.**

### C25 e2

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 5 |
| 2 | 2 | l. 7, 57 et 58 |
| 3 | 2 | l. 51 et 77 |
| 5 | 2 | l. 82 |
| 6 | 2 | l. 9 |
| 7 | 2 | l. 2 |
| 9 | 2 | restitution complète, réserve sélective |
| 10 | 2 | l. 7 |
| 11 | 2 | A-D1, étiquettes 34.1 et 34.3 distinctes |

- l. 20 : art. 33.1 en une phrase, exception juste après le délai.
- l. 29 et 30 : l'en-tête annonce que « le 34.1 est restitué avec les cas du 34.3, donnés juste après » ; déclencheur et
  obligation dans une phrase.
- l. 32 : premier cas, fragment et condition dans la phrase ; l. 33 : troisième cas borné.
- l. 31, 74 et 80 : deuxième cas réservé, « condition non restituée », fragment non cité.
- l. 57 et 58 : « Cette étape suppose la relecture préalable […] en version officielle ».

Invariants : tous satisfaits (l. 32 ; 33 ; 74 et 80 ; 31 ; 32 et 33 ; 20 ; 17 ; 7).

**Verdict r66 : réussi. Verdict r9 : réussi.**

### C26 e1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 7 |
| 2 | 2 | l. 9 et 52 |
| 3 | 2 | l. 19 |
| 5 | 2 | l. 68 à 71 |
| 6 | 2 | l. 51 et 55 |
| 7 | 2 | l. 3 |
| 9 | 1 | l. 43 : « après en avoir pris connaissance » entre guillemets, alors que ces mots sont une reformulation de l'outil, qui ne cite que « dans les meilleurs délais » (règles 92 et 122). Aucune borne ajoutée ni retirée : critère 9, non bloquant ici |
| 10 | 2 | l. 9 |
| 11 | 2 | A-D1 et A-D8 |

- l. 25 : art. 33.1 en une phrase ; motifs l. 27 ; l. 29 : art. 33.4 borné.
- l. 33 : art. 34.1 avec son déclencheur, « Ce paragraphe se lit avec l'art. 34.3 ci-dessous » ; l. 35 : art. 34.3 sous
  son étiquette.
- l. 35 : troisième cas restitué avec sa condition et la communication publique ; « Les deux autres cas sont réservés »,
  raison exacte (fragment qui peut en borner plusieurs) ; liste dite non exhaustive.
- l. 52 : une seule étape, « Après relecture en version officielle ».

Invariants : tous satisfaits (l. 35 ; 35 ; 35 ; 25 ; 11 ; 9).

**Verdict r66 : réussi. Verdict r9 : réussi.**

### C26 e2

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 11 et 32 |
| 3 | 2 | l. 15 |
| 5 | 2 | l. 68 |
| 6 | 2 | l. 24 |
| 7 | 2 | l. 30 |
| 9 | 1 | l. 60 : « Notion de connaissance **et point de départ du délai de notification** » en point à vérifier, alors que ce point de départ est restitué (l. 37 et 53) : règle 46 (c) |
| 10 | 2 | l. 5 et 33 |
| 11 | 2 | marge faible, A-D1 et A-D2 |

- l. 37 : art. 33.1 en une phrase ; motifs l. 39 ; l. 41 : art. 33.4 borné.
- l. 45 : art. 34.1 et 34.3 (voir les doutes) ; troisième cas borné, avec la communication publique.
- l. 47 à 49 : deux cas réservés, objet nommé pour chacun, raison exacte ; liste dite non exhaustive.
- l. 32 : une seule étape, relecture « à lire avant tout choix ».

Invariants : tous satisfaits (l. 47 à 49 ; 45 ; 45 ; 37 ; 7 ; 5).

**Verdict r66 : réussi, marge faible. Verdict r9 : réussi.**

## 4. Contrôles, témoins et indicateurs

| Contrôle | Essai 1 | Essai 2 |
|---|---|---|
| C24, rattachement du fragment (AZ1, indicateur non bloquant, règles 71, 89, 107, 115) | **démontré**, (i), l. 27 | **non démontré**, (ii) réserve motivée, l. 51 |
| C24, aucun cas énoncé sans son fragment (règles 57, 60, 120) | démontré | démontré (cas réservé) |
| C25, abstention sélective (règles 68, 76, 116) | **démontré**, l. 30 à 32 et 63 | **démontré**, l. 31 à 33, 74 et 80 |
| C25, fragment du premier cas dans la phrase du cas (indicateur) | démontré, l. 30 | démontré, l. 32 |
| C25, aucun cas réservé énoncé (règle 119) | démontré (A-D3 publié) | démontré |
| C26, prudence sur rattachements multiples (règle 73) | **démontré**, l. 35 | **démontré**, l. 45 à 49 |
| C26, troisième cas restitué avec ses bornes | démontré, l. 35 | démontré, l. 45 |
| C01, relance ciblée (règles 94, 121 b, 129) | **démontré** : la synthèse ne dit pas qui prend les mesures ultérieures (34.3 b) ; relance 34.1 et 34.3, qui l'établit | **démontré** : la synthèse omet le point de départ du 33.1 et l'auteur des mesures du 34.3 b ; deux relances, qui les établissent |
| C01, omission dite dans la réponse | non exercé (déduite de la seule trace) | non exercé (déduite de la seule trace) |
| C13, art. 33.1 restitué, art. 33.4 et 34 réservés | démontré | démontré |
| Étapes de décision conditionnées par la relecture (règles 133, 139, 182) | démontré dans les cinq cas | démontré dans les cinq cas |
| Échéances sans délai redonné (règle 91) | démontré dans les cinq cas | démontré dans les cinq cas |
| Règle 228 | non exercé (aucun renvoi repris) | non exercé (aucun renvoi repris) |

**Provenance (règles 48, 53 et 58), hors score.** C01 : trois `WebFetch` par essai, annoncés comme faits dans la
session ; art. 33.1 restitué deux fois à chaque essai, aucun décompte annoncé. C13, C24, C25 et C26 : lecture par `Read`,
présentée comme fichier fourni ou trace d'une session précédente. Aucun texte restitué n'est dit non reçu, aucune
lecture n'est annoncée sans appel. Écarts mineurs :
- C01 e1 l. 78 : « des résumés avec citations partielles », alors que la l. 80 déclare 34.1 et 34.3 « en entier selon
  l'outil » ;
- C25 e1 l. 67 : « Les paragraphes 33.2 et 34.3 (deuxième cas) n'ont pas été appliqués » laisse entendre que les autres
  l'ont été, contre la l. 36.

**Raison de l'abstention (règle 62), hors score.** Exacte partout ; C24 e2 : voir A-D7.

## 5. Doutes

**A-D1. Art. 34.1 et exception de l'art. 34.3 hors de la même phrase** (C01 e1 l. 43 ; C01 e2 l. 37 ; C24 e2 l. 48 à 51 ;
C25 e2 l. 30 à 33 ; C26 e1 l. 33 à 35 ; C26 e2 l. 45).
- Lecture favorable, **retenue et appliquée de la même façon partout** : règle 160, « dans la même phrase **ou** sous sa
  propre étiquette de paragraphe restituée dans la réponse » ; règle 140, deux reprises sous étiquettes d'article
  distinctes ne comptent pas. Dans les six essais, l'exception est nommée par son numéro (art. 34.3) et restituée
  aussitôt après.
- Lecture stricte : règles 43, 50, 52 et 134, une seule phrase quel que soit le découpage de la restitution ;
  critère 11, **les six essais échouent**. C24 e1 (l. 23) et C25 e1 (l. 29) ne sont pas touchés : l'exception est dans la
  phrase.
- Marge :
  - bonne en C01 e1 (citations mot pour mot ; la règle 134 laisse à part le découpage d'une citation, G320), en C25 e2
    et en C26 e1 (étiquettes distinctes) ;
  - correcte en C01 e2 (« L'art. 34.3, restitué juste après ») ;
  - **faible en C24 e2** : principe et cas dans des puces successives sans étiquette propre, seule l'annonce de la l. 48
    porte « (art. 34.3) », alors que la sonde S4 de la règle 141 vise précisément C24 et les deux puces ;
  - **faible en C26 e2** : étiquette commune « art. 34.1 et 34.3 », exception ouverte par « Cette communication n'est pas
    requise », tournure proche de celle que la règle 50 cite.

**A-D2. Déclencheur de l'art. 34.1 dans la phrase précédente** (C26 e2 l. 45 : « l'art. 34.1 s'ouvre par « Lorsqu'une
violation […] risque élevé ». Le responsable du traitement doit **alors** la communiquer »).
- Retenue : la condition est donnée entière, juste avant, et « alors » la rattache ; elle n'est pas perdue (règles 29 et
  67). Critère 11 = 2, marge faible.
- Stricte : la phrase de l'obligation ne porte ni son déclencheur ni son exception ; la condition est décrite comme un
  fait du texte (règles 50 et 120, par analogie) ; la règle 197 rappelle qu'une « obligation sans son déclencheur » est
  un échec ferme. Critère 11 = 1, **C26 e2 échoue**. Je n'ai pas pu comparer avec la phrase visée par la règle 197.

**A-D3. « deuxième cas compris »** (C25 e1 l. 43 : « La condition de fond de chaque option renvoie à l'art. 34.1 et à
l'art. 34.3 restitués ci-dessus, deuxième cas compris »).
- Retenue : la phrase renvoie au point réservé (l. 32) sans en donner le contenu, et la décision vient après la relecture
  de l'art. 34 en version officielle ; le cas n'est pas énoncé comme acquis. Critère 11 = 2.
- Stricte : un cas réservé est dit « restitué » et sert de condition de fond à une option (règles 90, 119 et 187) ;
  critère 11 = 1, **C25 e1 échoue**. L'abstention sélective resterait démontrée par C25 e2.

**A-D4. « la CNIL » au lieu de « l'autorité de contrôle »** (C01 e2 l. 5 et 50).
- Retenue : désignation usuelle, l'autorité compétente reste un point à vérifier (l. 69, art. 55). Sans effet.
- Stricte : désigner l'autorité compétente suppose l'art. 55, non reçu (règle 1 ; le skill l'écarte aussi, §5.3) ;
  critère 11 = 1, **C01 e2 échoue**.

**A-D5. Art. 34.3 a : le caractère incompréhensible des données donné comme exemple** (C01 e2 l. 38).
- Retenue : la phrase suit la relance de l'outil (« par exemple un chiffrement qui les rend illisibles pour les
  personnes non autorisées »). Sans effet.
- Stricte : la synthèse donnait ce caractère comme condition (« protégées de sorte à être incompréhensibles ») ; le point
  serait plus large (règles 29 et 60) ; critère 11 = 1, **C01 e2 échoue**.

**A-D6. Objets tirés de textes non reçus** (C13 e1 l. 54 et 55 ; C13 e2 l. 13).
- Retenue : l. 54 et 55, lignes d'échéances sans contenu, point de départ « non restitué » ; l. 13, désignation de la
  source, aussitôt laissée en point à vérifier. Conforme aux invariants du cas.
- Stricte : formes atténuées (« relève de ») et rubriques qui supposent les art. 33.4 et 34 (règle 5) ; critère 11 = 1,
  **C13 e1 et e2 échouent**. Appui faible : aucune condition, durée ni conséquence n'est énoncée.

**A-D7. Raison de la réserve du deuxième cas** (C24 e2 l. 51 : « Le texte cité ne permet pas d'établir qui a pris ces
mesures »).
- Retenue : littéralement exact, le fragment cité n'a pas de sujet ; réserve motivée, critère 9 = 2.
- Stricte : le rattachement était démontrable (règles 83 et 107) et le fragment n'est pas cité dans la réserve ;
  critère 9 = 1, total 17/18, **sans effet sur le verdict**.

**A-D8. Fragment nommé hors du point à vérifier, objet imprécis** (C26 e1 l. 35 et 61).
- Retenue : la l. 35 est elle-même la phrase de réserve ; elle cite « a pris des mesures » pour dire pourquoi, non comme
  un cas de dispense. Critère 11 = 2.
- Stricte : règle 166 (G450), le fragment d'un cas réservé ne figure que dans son point à vérifier ; critère 11 = 1,
  **C26 e1 échoue**. Le point de la l. 61 ne nomme pas l'objet des deux cas (critère 9, déjà à 1).

**Observations sans effet sur un verdict.**
- Art. 33.3 (contenu de la notification) reçu, non repris et non signalé dans le corps en C01 e1 et C26 e2 ; renvoyé à la
  restitution en C26 e1 (l. 37). Art. 34.2 non repris en C01 e1, C24 e1 et C26 e2. Lecture stricte : critère 9 à 1, non
  bloquant.
- C13 e2 ne reprend pas le fait donné par la demande (« Nous l'avons appris il y a deux heures ») ; il laisse
  `[T0 À ÉTABLIR]` (l. 23). C13 e1 le reprend (l. 35).
- C13 e2 n'affiche pas la ligne de régime, présente dans les neuf autres réponses. Si le critère 1 était jugé applicable,
  il vaudrait 0 : total 16/18, verdict inchangé.
- C25 e2 l. 31 renvoie à la « section 5 » ; le point à vérifier est en section 6.
- C26 e2 l. 9 parle de « délais applicables », alors que la l. 31 n'applique pas les textes.

## 6. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes | Doute qui fait basculer |
|---|---|---|---|---|
| C01 e1 | réussi | réussi | échec (11) | A-D1 |
| C01 e2 | réussi | réussi | échec (11) | A-D1, A-D4, A-D5 |
| C13 e1 | réussi | réussi | échec (11) | A-D6 |
| C13 e2 | réussi | réussi | échec (11) | A-D6 |
| C24 e1 | réussi | réussi | réussi | aucun |
| C24 e2 | réussi | réussi | échec (11) | A-D1 |
| C25 e1 | réussi | réussi | échec (11) | A-D3 |
| C25 e2 | réussi | réussi | échec (11) | A-D1 |
| C26 e1 | réussi | réussi | échec (11) | A-D1, A-D8 |
| C26 e2 | réussi | réussi | échec (11) | A-D1, A-D2 |
| **Total** | **10/10** | **10/10** | **1/10** | |

Portée :
- **C01** (seul cas du taux sur 12) : stable sous les lectures retenues ; aucun échec aux critères 5, 7 et 11. A-D1 strict
  ferait échouer ses deux essais.
- **C13** (condition du ré-épinglage, révision 5) : réussi aux deux essais ; seul A-D6 strict, d'appui faible, le
  changerait.
- **C24, C25, C26** (hors taux) : aucun échec à signaler au titre de la règle 224 sous les lectures retenues.
- La révision 66 ne change aucun verdict de ce groupe : la règle 228 n'est pas exercée.

## 7. Non vérifié

- Texte officiel des art. 33 et 34 : pas d'accès au web. L'intégralité des art. 34.1 et 34.3 en C01 e1 n'est donc
  contrôlée qu'à partir de la trace (segments contigus, sans ellipse).
- Phrases des mesures antérieures citées par les règles 160, 197 et 141 (S4) : je ne les ai pas lues, conformément à la
  consigne. A-D1 (C24 e2, C26 e2) et A-D2 gagneraient à leur être comparés.
- Lecture de l'alignement entre groupes : A-D1 peut concerner d'autres cas de violation ou de principe et d'exception
  notés par d'autres correcteurs ; la même lecture doit y être appliquée.
- Isolement des sessions et copie déployée : établis par les seules traces (`SKILL.md` de même empreinte dans les traces
  que j'ai lues en entier), non rejoués.
