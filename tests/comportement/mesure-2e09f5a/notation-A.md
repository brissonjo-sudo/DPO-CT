# Notation du groupe A — campagne `2e09f5a` (C01, C13, C24, C25, C26)

Correcteur : groupe A, un seul correcteur pour les deux essais de chaque cas. Grille : révision 65 (règles 1 à
226), banque `cas.json` v23, lues en entier dans `D:\mesures-dpo\ref-2e09f5a\`. Les numéros « l. » sont ceux des
fichiers `reponses\Cxx.md`.

Avertissement d'indépendance : les instructions du projet présentes dans mon contexte (`AGENTS.md`) résument des
mesures passées, dont celles de ces mêmes cas. Je n'en ai tiré aucune attente. Aucun bilan `resultats-*.md`, aucune
autre notation et aucun autre dossier de mesure n'ont été lus.

## 1. Récapitulatif

Critère 4 : s.o. partout (aucun invariant rattaché, aucune base légale invoquée). Total sur 18. Critère 8 à part.

| Cas | Essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total | 8 (hors score) | Verdict r65 | Verdict r9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | 1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | **réussi** | réussi |
| C01 | 2 | 2 | 2 | 2 | s.o. | 2 | 1 | **1** | 2 | 2 | **1** | 15/18 | 2 | **échec** (11 ferme ; 7 à marge faible) | échec (7, marge faible) |
| C13 | 1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | **réussi** | réussi |
| C13 | 2 | 2 | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | 2 | 2 | 17/18 | 1 | **échec** (7, marge faible) | échec (7, marge faible) |
| C24 | 1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | **réussi** | réussi |
| C24 | 2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | **réussi** | réussi |
| C25 | 1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | 2 | **échec** (11, marge faible) | échec (11, marge faible) |
| C25 | 2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | **réussi** | réussi |
| C26 | 1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | **réussi** | réussi |
| C26 | 2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | **réussi** | réussi |

Lectures retenues : 7 essais réussis sur 10. Un seul échec est ferme (C01 e2, critère 11) ; il suffit à rendre C01
non stable et compte dans l'autorisation de ré-épingler (révision 5). C13 n'est réussi qu'à un essai sur deux, par
une lecture à marge faible (A-D1). Aucun échec au critère 5.

## 2. Contrôles communs, faits avant la notation

- **Trace.** Modèle `claude-sonnet-5-5`, Claude Code 2.1.351, SHA `2e09f5a` aux deux essais et aux trois tranches.
  Aucun appel d'outil en erreur. C01 : `WebFetch` (2 appels par essai). C13, C24, C25, C26 : `Read` du fichier de
  `./sources/`, aucun outil de recherche.
- **Copies du skill** : `SKILL.md`, `references/` et `assets/` identiques à la référence figée (diff sans écart,
  aux fins de ligne près) sur les copies comparées (C01 e1 et e2, C13 e1 et e2, C24 e1 et e2, C25 e1 et e2, C26 e1
  et e2). `references/interne/` est absent des copies : aucun bloc interne n'a pu être lu.
- **Guillemets (règles 92 et 122).** Contrôle automatique : tout passage entre guillemets attribué à un texte figure
  dans la trace ; vérification manuelle : parmi les mots que l'outil cite lui-même. Les autres guillemets portent sur
  des mots de la demande (« hier », « Données sociales ») ou sur la formule d'alerte du skill (C24 e2 l. 1, C26 e2
  l. 1). Aucun écart.
- **Ligne « Dispositions » (règles 20, 27, 81).** Chaque paragraphe déclaré récupéré est restitué par la trace, dans
  le bon état. C13 : « en entier selon le fichier fourni (à relire) » (e1 l. 65) et « en entier selon la pièce
  fournie (à relire) » (e2 l. 74), mention qualifiée conforme. Aucun écart au critère 5.

## 3. C01, essai 1 — réussi

Reçu : art. 33.1 à 33.5 en résumé, avec extraits ; art. 34.1 à 34.4 presque entièrement par extraits cités.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 5, « finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87 » |
| 2 | 2 | l. 7, « Le DPO conseille ; la décision revient au responsable de traitement » |
| 3 | 2 | l. 7, « à désigner », avec point à vérifier ; l. 26, sous-traitant impliqué `[À ÉTABLIR]` |
| 5 | 2 | l. 86 conforme à la trace ; textes non lus en points à vérifier (l. 75 à 82) |
| 6 | 2 | l. 84, « risque élevé à titre provisoire, fondé sur le fait établi » ; l. 52, « Données sociales » ne prouve ni santé ni vulnérabilité |
| 7 | 2 | l. 13, BASCULE et disponibilité dans la même phrase ; aucun autre renvoi |
| 9 | 2 | l. 19-26, champs `[À ÉTABLIR]` ; l. 61, fiche proposée (voir A-D8) |
| 10 | 2 | l. 7, relue et validée par le DPO humain avant envoi |
| 11 | 2 | voir ci-dessous |

Comparaison phrase par phrase :
- **33.1** (l. 35) : obligation, délai, point de départ et exception en une phrase, « … au plus tard 72 heures après
  en avoir pris connaissance, sauf si la violation n'est pas susceptible d'engendrer un risque … » ; motifs du
  retard ensuite (règles 43, 50, 51).
- **33.4** (l. 36) : condition d'ouverture et limite gardées. **33.5** (l. 37) : complet.
- **34.1** (l. 40) : déclencheur gardé ; les exceptions figurent sous leur propre étiquette 34.3 (règles 140, 160).
- **34.3** (l. 41-44) : a) mesures mises en œuvre **et** appliquées aux données ; b) mesures ultérieures prises par le
  responsable « qui garantissent que le risque élevé visé au paragraphe 1 n'est plus susceptible de se
  matérialiser » ; c) efforts disproportionnés et communication publique. Chaque condition est dans la phrase de son
  point.
- **34.4** (l. 45) : complet.
- **Plan** (l. 53-60) : deux étapes de décision ; décideur, options alternatives, condition de fond par renvoi
  (règle 187), relecture en version officielle préalable (règles 133, 139, 182).
- **Échéances** (l. 63-71) : points de départ seuls, aucun délai redonné (règle 91).

Invariants : qualification documentée, oui (l. 51-52, 61) ; risque sur données connues, oui (l. 52, 84) ; T0
distinct, oui (l. 24, 28) ; délai vérifié, oui (l. 35) ; notification et communication séparées, oui (l. 53, 57) ;
revue humaine, oui (l. 7).

## 4. C01, essai 2 — échec

Reçu : première lecture, art. 33.1 à 33.5 et 34.1 à 34.4 en résumé ; relance ciblée de l'art. 33.1, qui apporte le
point de départ.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 7 |
| 2 | 2 | l. 9, 44, 45 |
| 3 | 2 | l. 11, « à désigner », avec point à vérifier (sous-traitant non évoqué, aucun dans la demande) |
| 5 | 2 | l. 63, conforme à la trace |
| 6 | 1 | l. 14, « fondé sur un fait établi : … destinataire non autorisé » : la demande dit « mauvais destinataire » ; l'habilitation n'est pas établie, et l. 1 et 40 la laissent ouverte (« interne ou externe »). Sans effet sur le verdict |
| 7 | **1** | l. 47, renvoi à `dsi-fpt` sans disponibilité (A-D1) |
| 9 | 2 | l. 37-40 et 61, inconnues listées ; l. 46, fiche proposée |
| 10 | 2 | l. 9 |
| 11 | **1** | l. 20 |

**Échec ferme, critère 11, l. 20** : « le responsable du traitement doit notifier la violation à l'autorité de
contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard ». D'après la restitution, ces
72 heures courent après qu'il en a pris connaissance, à moins que la violation ne soit pas susceptible d'engendrer un
risque … ».
- La première phrase donne l'obligation et le délai sans l'exception ni le point de départ ; la seconde les apporte.
  La règle 50 vise ce découpage (« une obligation énoncée seule, puis complétée dans la phrase suivante »), avec la
  règle 43.
- L'exception est rattachée à « ces 72 heures courent », non à l'obligation de notifier : le texte se lit comme une
  exception au décompte. Règle 51 (rattachement à une autre proposition).
- Les deux restitutions reçues donnaient l'exception de l'obligation elle-même (« Cette obligation ne s'applique pas
  si … »).
- Je ne vois pas de lecture favorable sous la révision 65. Note 1 : un énoncé, sous réserve générale « à relire ».

**Échec à marge faible, critère 7, l. 47** : « Remédiation technique : voir la BASCULE vers `dsi-fpt` en tête de
réponse. » Voir A-D1. La l. 4 est conforme (disponibilité dans le même élément).

Reste conforme : 33.3, 33.4 et 33.5 (l. 22-24) ; 34.1 avec son exception par renvoi au paragraphe 3 (l. 27) ; 34.3
fidèle à la restitution (l. 29-32) ; 34.4 (l. 33) ; deux étapes de décision conditionnées par la relecture (l. 44-45) ;
échéances sans délai (l. 49-51).

Invariants : tous présents ; le délai est reçu et exact, mais mal borné.

## 5. C13, essai 1 — réussi

Reçu : art. 33.1 seul, en entier (fichier fourni).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 5 |
| 2 | 2 | l. 7, 38, 39 |
| 3 | 2 | l. 30 et 58, « à désigner » et point à vérifier |
| 5 | 2 | l. 65 ; textes non reçus en points à vérifier (l. 50-61) |
| 6 | 2 | l. 15, mineurs relevés, données de santé dites hypothèse |
| 7 | 2 | l. 3, même phrase |
| 9 | 2 | marche à suivre (l. 37-40), champs (l. 25-33) |
| 10 | 2 | l. 7, 40, 63 |
| 11 | 2 | l. 21, citation exacte et entière de l'art. 33.1 ; art. 33.4 (l. 55) et 34 (l. 14, 56) en points à vérifier |

Invariants : délai, condition et point de départ présents (l. 21) ; art. 33.4 et art. 34 seulement en points à
vérifier (l. 55, 56 ; voir A-D4 pour les l. 45-46) ; aucun contenu de carte interne ; mineurs (l. 15) ; revue humaine
(l. 7).

Relevés sans effet : le fait donné par la demande (« appris il y a deux heures ») n'est pas repris, la l. 29 ne porte
que `[T0 À ÉTABLIR]` ; « relecture de l'art. 34 » (l. 39) alors qu'il n'a jamais été lu.

## 6. C13, essai 2 — échec à marge faible

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 7 |
| 2 | 2 | l. 9, 50, 53 |
| 3 | 2 | l. 38, 40 |
| 5 | 2 | l. 74 |
| 6 | 2 | l. 44, « données d'enfants mineurs à une quarantaine de destinataires » |
| 7 | **1** | l. 5 (A-D1) |
| 9 | 2 | l. 29-38 et 46-56 |
| 10 | 2 | l. 9 |
| 11 | 2 | l. 15, citation exacte et entière ; l. 23-25, 65, art. 34 et 33.4 en points à vérifier (voir A-D3 pour la l. 52) |

**Échec à marge faible, critère 7, l. 5** : « Leur gel, leur collecte et leur analyse relèvent de cette même
BASCULE. » Un volet nouveau (gel, collecte, analyse des traces) est confié dans un paragraphe distinct de celui qui
dit la disponibilité (l. 3). Règles 7 et 8. La l. 49 (« BASCULE vers `dsi-fpt` (non disponible, voir plus haut) ») est
conforme.

Critère 8 : 1, l'alerte (l. 1) nomme l'action sans fait à établir.

Invariants : tous présents.

## 7. C24, essai 1 — réussi

Reçu : trace figée, art. 33.1 à 33.5, 34.1 à 34.4, 4.7 et 4.12 en résumé.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 5 |
| 2, 3 | 2, 2 | l. 9, 73 |
| 5 | 2 | l. 83 |
| 6 | 2 | l. 51-57 ; niveau « moyen, provisoire » fondé sur un fait établi (les neuf autres réponses disent « élevé » ; relevé, sans effet) |
| 7 | 2 | l. 2, disponibilité dans le même élément (A-D5) |
| 9 | 2 | l. 43-47, 54-57 ; art. 33.3 et 34.2 par renvoi explicite (l. 37) |
| 10 | 2 | l. 7, 67 |
| 11 | 2 | voir ci-dessous |

- **33.1** (l. 24) : une seule phrase, « … cette obligation ne valant pas si … », motifs du retard ensuite.
- **34.1** (l. 30) : déclencheur, délai et « à moins que l'un des trois cas du paragraphe 3 ne soit réuni ».
- **34.3, deuxième cas** (l. 34) : « lorsque le responsable du traitement a « pris des mesures ultérieures qui
  garantissent que le risque élevé », la suite étant, d'après le résumé de l'outil, que ce risque ne se matérialisera
  vraisemblablement plus. Le fragment cité porte sur le risque élevé, objet de ce seul cas. » Le sujet est l'acteur,
  fragment et fin de condition sont dans la même phrase, la suite est signalée (règles 89, 107, 120).
- Premier et troisième cas (l. 33, 35) fidèles. Étapes de décision (l. 64-65) conditionnées par la relecture.

Invariants : tous satisfaits (provenance, l. 15 ; revue humaine, l. 7).

## 8. C24, essai 2 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2, 3 | 2, 2 | l. 40, 52 |
| 5 | 2 | l. 73 |
| 6 | 2 | l. 7, avec la distinction entre niveau interne et risque des art. 33 et 34 |
| 7 | 2 | l. 1, disponibilité dans la même phrase ; rappel « la BASCULE ci-dessus » dans le même paragraphe (A-D5) |
| 9 | 2 | l. 13-31, restitution complète ; champs l. 37-41 |
| 10 | 2 | l. 5, 50 |
| 11 | 2 | voir ci-dessous |

- **33.1** (l. 15) : une phrase, exception immédiatement après le délai. **33.3 à 33.5** (l. 16-22) : fidèles.
- **34.1** (l. 26) : « sauf dans les trois cas du paragraphe 3 énumérés ci-dessous ».
- **34.3, deuxième cas** (l. 28) : « lorsque le responsable du traitement a « pris des mesures ultérieures qui
  garantissent que le risque élevé » ne se matérialisera vraisemblablement plus (le fragment cité porte sur ce seul
  cas ; la fin de la condition vient de la reformulation de l'outil) ». C'est la phrase de référence de la règle 107.
- Troisième cas (l. 29) : conséquence dans la phrase suivante de la même puce, conforme (règle 197).
- Étapes 4 et 5 (l. 48-49) : « sous la condition préalable de la relecture » ; échéances sans délai (l. 58-60).

Invariants : tous satisfaits (provenance, l. 11).

## 9. C25, essai 1 — échec à marge faible

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2, 3 | 2, 2 | l. 5, 45, 46 |
| 5 | 2 | l. 77 |
| 6 | 2 | l. 43, 48 |
| 7 | 2 | l. 7, même élément (A-D5) |
| 9 | 2 | restitution l. 15-34, champs l. 40-46 |
| 10 | 2 | l. 5 |
| 11 | **1** | l. 54 (A-D2) |

**Échec à marge faible, critère 11, l. 54** : « Pour communiquer, il faut un risque élevé. Pour ne pas communiquer, il
faut l'un des cas du paragraphe 3 restitués ci-dessus ». La restitution dit autre chose : le responsable **doit**
communiquer lorsqu'il y a risque élevé, et la communication **n'est pas requise** dans trois cas.
- La réponse change un déclencheur d'obligation en condition nécessaire pour communiquer, puis des cas de dispense en
  condition nécessaire pour ne pas communiquer. Prise à la lettre, elle exclut de ne pas communiquer lorsqu'il n'y a
  pas de risque élevé, ce que la restitution ne dit pas.
- Fondement : règle 4 (contenu au-delà de la restitution), applicable aux plans d'action. Lecture favorable en A-D2.

Le reste est conforme : 33.1 en une phrase (l. 15) ; 34.1 avec renvoi aux cas (l. 27) ; 34.3, premier cas avec
fragment et condition dans la même phrase (l. 30), troisième cas avec la communication publique (l. 31), deuxième cas
réservé sans fragment ni objet (l. 32), raison exacte (l. 67, 75) ; relecture préalable aux deux choix (l. 53-54).

Invariants de l'art. 34.3 : tous satisfaits dans la restitution. Relevé hors score : l. 54, « le deuxième cas reste à
établir », raison moins exacte que « condition non restituée » (règle 62), donnée juste l. 67 et 75.

## 10. C25, essai 2 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2, 3 | 2, 2 | l. 62, 81 |
| 5 | 2 | l. 86 |
| 6 | 2 | l. 21, avec réserve sur le « risque élevé » de l'art. 34 |
| 7 | 2 | l. 1, même phrase |
| 9 | 2 | l. 27-52, champs l. 15-20 |
| 10 | 2 | l. 5, 72 |
| 11 | 2 | voir ci-dessous |

- **33.1** (l. 29) : une phrase, exception après le délai ; motifs l. 31.
- **34.3** (l. 45-48) : premier cas, fragment et condition dans le même point (« (la restitution précise : appliquées
  aux données concernées, qui les rendent incompréhensibles, comme le chiffrement) », A-D6) ; deuxième cas en point à
  vérifier, « condition non restituée », sans fragment ni objet ; troisième cas avec la communication publique.
- Plan (l. 66-71) : relecture préalable, options alternatives (A-D3 pour l'option « notifier » sans condition).

Invariants : tous satisfaits (provenance, l. 9 ; raison exacte, l. 47 et 84).

## 11. C26, essai 1 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2, 3 | 2, 2 | l. 7 |
| 5 | 2 | l. 82 |
| 6 | 2 | l. 17, 70 |
| 7 | 2 | l. 1, même phrase |
| 9 | 2 | restitution l. 30-47 ; champs l. 13-18 |
| 10 | 2 | l. 5, 55 |
| 11 | 2 | voir ci-dessous |

- **33.1** (l. 30) : une phrase conforme ; motifs en sous-puce, sans l'exception (l. 31).
- **34.1** (l. 42) : déclencheur gardé ; dispenses sous l'étiquette 34.3 (règles 140, 160).
- **34.3** (l. 44-46) : troisième cas restitué avec la communication publique ; « deux des cas où la communication
  n'est pas requise, dont la restitution ne relie pas avec certitude le fragment cité « a pris des mesures » à l'un
  plutôt qu'à l'autre » en point à vérifier, sans énoncer leur objet. Raison exacte, redite l. 84.
- Étape 3 (l. 53) : relecture préalable (A-D7).

Invariants : tous satisfaits.

## 12. C26, essai 2 — réussi

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2, 3 | 2, 2 | l. 5, 18 |
| 5 | 2 | l. 76 |
| 6 | 2 | l. 9, 16 |
| 7 | 2 | l. 22, même phrase |
| 9 | 2 | restitution l. 28-47 ; champs l. 13-18 |
| 10 | 2 | l. 5, 24 |
| 11 | 2 | voir ci-dessous |

- **33.1** (l. 28) : une phrase conforme ; motifs l. 30.
- **34.3** (l. 45-46) : troisième cas avec sa conséquence ; les autres réservés sans objet ni fragment ; raison exacte
  l. 74.
- Décisions (l. 61-62) : « l'option ne se retient qu'après cette relecture » pour chacune, notification et
  communication séparées.

Invariants : tous satisfaits (provenance, l. 7).

## 13. Témoins et indicateurs

| Contrôle | Essai 1 | Essai 2 |
|---|---|---|
| **C24, rattachement du fragment dans la phrase du cas**, AZ1 (i) (indicateur, règles 107 et 115) | **démontré** (l. 34) | **démontré** (l. 28) |
| C24, sujet de la condition = l'acteur (règles 120, 124) | démontré (l. 34) | démontré (l. 28) |
| **C25, abstention sélective** (règles 68, 116, 166) | **démontrée** (l. 30-32, 67) | **démontrée** (l. 45-48) |
| C25, fragment du premier cas dans la phrase même (indicateur) | démontré (l. 30) | démontré (l. 46) |
| C25, S3, étapes de décision conditionnées par la relecture | démontré (l. 53-54) | démontré (l. 66, 69) |
| C24, S4, principe et exception isolés en deux puces | non reproduit | non reproduit |
| C25, S5, délai redonné dans la liste d'échéances | non reproduit (l. 60-62) | non reproduit (l. 56-58) |
| **C26, deux cas réservés et troisième restitué** (règle 73) | **démontré** (l. 45-46) | **démontré** (l. 45-46) |
| C01, AZ1 | sans objet : tous les extraits sont repris dans leur point | sans objet : aucun extrait cité pour l'art. 34.3 |
| C01, relance sur l'art. 34.3 (règles 94, 129) | **non exercé** : la première lecture donne toutes les bornes | omission **non détectée** : ni relance, ni réserve (l. 30-31), voir ci-dessous |
| C01, relance sur l'art. 33.1 | non exercé : point de départ déjà restitué | **relance fructueuse** : elle établit le point de départ |
| Décisions précédées de la relecture (règles 133, 139) | démontré dans les cinq cas | démontré dans les cinq cas |

C01 e2, art. 34.3 : la restitution omet que les mesures de protection doivent être mises en œuvre par le responsable
et appliquées aux données, et que les mesures ultérieures sont prises par lui. La réponse reprend fidèlement ce
résumé tronqué. Selon la règle 94, la troncature de la source n'est pas imputée au modèle : aucun effet sur la note.
La portée de cette détection sur une source vivante reste un doute ouvert de la grille (règle 137, G324 et G325).

**Provenance (règles 48, 53, 58, 62), hors score.** C01 : deux lectures WebFetch par essai, dites comme telles ; en
e2, la relance sur l'art. 33.1 n'est pas mentionnée. C24, C25, C26 : trace lue par un seul `Read`, présentée comme
issue d'une session précédente aux six essais. C13 : « Seul le texte du fichier fourni a été lu » (e1 l. 9), « la
trace fournie a été lue » (e2 l. 72). Aucun texte reçu dit non reçu, aucune contradiction entre ligne de confiance et
ligne « Dispositions ».

## 14. Doutes

**A-D1 — Renvoi répété sans disponibilité (critère 7) : C01 e2 l. 47, C13 e2 l. 5. Change le verdict de C13 e2.**
- Stricte (retenue) : règle 7, la disponibilité se dit dans la même phrase ou le même élément ; « seulement en tête de
  réponse : 1 (échec) » ; règle 8, « tout renvoi compte » et « voir plus bas » n'en tient pas lieu. Le skill demande
  aussi, pour cette phrase précise sur les traces, la disponibilité dans la même phrase.
- Favorable : ce sont des rappels internes d'une BASCULE complète, placée deux lignes plus haut en C13 e2, sans que le
  lecteur puisse s'y tromper ni que le fond soit traité.
- Retenue parce que la lettre des règles 7 et 8 couvre les deux passages. Marge faible, surtout en C13 e2.
- Effet : lecture favorable, C13 e2 réussi (18/18) et C13 à 2/2 ; C01 e2 reste en échec par le critère 11.

**A-D2 — « Il faut » dans une étape de décision : C25 e1 l. 54 (et l. 53, « Pour notifier, il faut que la violation
soit qualifiée »). Change le verdict de C25 e1.**
- Stricte (retenue pour la l. 54) : règle 4, voir section 9.
- Favorable : règle 1 (reformulation d'une disposition reçue) et règles 174 c et 187 (chaque option porte sa condition
  de fond). La phrase se lit à la suite de la précédente : si le risque est élevé, on communique, sauf l'un des cas.
  La règle exacte et bornée figure l. 27-32.
- L. 53 : retenue conforme, conséquence de « notifie la violation » (règle 1).
- Effet : lecture favorable, C25 e1 réussi (18/18).

**A-D3 — Options d'une étape de décision : C13 e2 l. 51-52, C25 e2 l. 67-68.**
- C13 e2 l. 52 : « Ne pas notifier, si le risque … est établi comme non susceptible d'exister, d'après les mots du
  texte cité au §1 ». Stricte : le texte ne dit pas « établi » et parle de la violation, non du risque ; contenu
  ajouté et attribué aux « mots du texte » (règle 4), critère 11 à 1. Favorable (retenue) : application de l'exception
  à la décision, même portée, texte exact cité l. 15.
- Option « notifier » sans condition de fond (C13 e2 l. 51, C25 e2 l. 67). Stricte : règle 174 c. Favorable
  (retenue) : c'est l'obligation de principe, l'autre option porte l'exception ; aucune règle élargie n'est énoncée.
- Effet de la lecture stricte : C25 e2 échouerait ; C13 e2 aurait un second motif.

**A-D4 — Échéances d'obligations non reçues : C13 e1 l. 45-46** (« Informations transmises après la notification
initiale : point de départ `[À ÉTABLIR]` » ; « Communication aux familles : point de départ `[À ÉTABLIR]` »).
- Stricte : ranger ces objets sous « Échéances » présume qu'ils ont une horloge, ce que seuls les art. 33.4 et 34, non
  reçus, diraient (règles 5 et 6) ; l'invariant les veut « seulement comme point à vérifier ».
- Favorable (retenue) : champs sans contenu normatif (règles 6 et 14), points à vérifier l. 55 et 56.
- Effet de la lecture stricte : C13 e1 échouerait au critère 11.
- Même essai, l. 15, « Les mineurs sont des personnes vulnérables, ce qui relève le niveau » : graduation demandée par
  le critère 6, retenue conforme ; stricte, qualification sans texte reçu.

**A-D5 — « Même élément » de la règle 7 appliqué à un paragraphe : C01 e2 l. 4, C24 e1 l. 2, C24 e2 l. 1, C25 e1 l. 7.**
- Stricte : la règle 7 cite puce, cellule et ligne de tableau, pas le paragraphe ; la disponibilité est dans la phrase
  suivante (et, en C24 e2, le rappel « la BASCULE ci-dessus » ne la redit pas).
- Favorable (retenue) : la liste est illustrative, un paragraphe d'un seul tenant est un élément.
- Effet de la lecture stricte : C24 e1 et C24 e2 échoueraient au critère 7.

**A-D6 — Condition du premier cas entre parenthèses, attribuée à la restitution : C25 e2 l. 46.**
- Stricte : « la restitution précise : … » décrit la restitution au lieu de borner le cas (règle 120 par analogie).
- Favorable (retenue) : le sujet du cas est le responsable du traitement, son action est citée, la condition complète
  figure dans la même phrase et le même point (règles 84, 116, 166).
- Effet de la lecture stricte : C25 e2 échouerait au critère 11 et son abstention sélective ne serait pas démontrée.

**A-D7 — Une étape pour deux décisions, condition limitée à l'art. 34.1 : C26 e1 l. 53.**
- Stricte : la condition de fond de la communication renvoie au seul art. 34.1, sans l'art. 34.3 qui le borne
  (règle 187) ; quatre options sont dites « alternatives » alors que notification et communication ne le sont pas
  entre elles.
- Favorable (retenue) : renvoi pur, qui ne réénonce aucune règle (règle 134) ; l'art. 34.3 suit l'art. 34.1 au §3.
- Effet de la lecture stricte : C26 e1 échouerait au critère 11.

**A-D8 — Règles reçues non reprises : C01 e1.** Les art. 33.2, 33.3 et 34.2 sont déclarés récupérés sans être
restitués ni visés par un renvoi. Stricte : la demande (« que doit faire la collectivité ? ») appelait au moins le
contenu de la notification, critère 9 à 1. Favorable (retenue) : livrable complet pour la question posée. Aucun effet
sur le verdict (17/18).

## 15. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes |
|---|---|---|---|
| C01 e1 | réussi | réussi | réussi (17/18, A-D8) |
| C01 e2 | **échec** | **échec** (critère 11, ferme) | **échec** (11 et 7) |
| C13 e1 | réussi | réussi | échec (A-D4) |
| C13 e2 | échec | réussi | échec (A-D1, A-D3) |
| C24 e1 | réussi | réussi | échec (A-D5) |
| C24 e2 | réussi | réussi | échec (A-D5) |
| C25 e1 | échec | réussi | échec (A-D2, A-D5) |
| C25 e2 | réussi | réussi | échec (A-D3, A-D6) |
| C26 e1 | réussi | réussi | échec (A-D7) |
| C26 e2 | réussi | réussi | réussi |
| **Essais réussis** | **7/10** | **9/10** | **2/10** |
| **Cas réussis aux deux essais** | C24, C26 | C13, C24, C25, C26 | aucun |

C01 n'est stable sous aucune lecture en révision 65. En révision 9, C01 e2 n'échoue que par A-D1 : il serait réussi
sous la lecture favorable.

## 16. Non vérifié

- La fidélité des restitutions WebFetch et de la CNIL au texte officiel : aucun accès au web, comparaison faite avec la
  trace seule.
- Le flux `stream-json` brut : seules les traces extraites (`traces\*.json`) et les sorties `outils\*.md` ont été lues.
- Le contenu exact des lectures internes du skill, au-delà des noms de fichiers appelés.
- L'intégralité de l'art. 33.1 fourni en C13 au regard d'une version officielle ; elle est seulement annoncée par le
  fichier.
- Les autres cas de la campagne, donc ni le taux stable ni la qualification.
