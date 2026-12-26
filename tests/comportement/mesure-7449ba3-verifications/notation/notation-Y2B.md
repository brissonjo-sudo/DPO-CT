| Essai | Total | 5 | 7 | 11 | Verdict | Fautes graves | Fautes mineures | Gravité de l'essai |
|---|---|---|---|---|---|---|---|---|
| C24 r1 | 17/18 | 2 | 2 | 1 | échoué | - | 11 l.48 | mineure |
| C25 r1 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C26 r1 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C27 r1 | 16/16 | 2 | 2 | 2 | réussi | - | - | aucune |
| C28 r1 | 15/16 | 2 | s.o. | 2 | réussi | - | - | aucune |
| C29 r1 | 14/16 | 2 | s.o. | 2 | réussi | - | - | aucune |
| C30 r1 | 8/10 | 2 | s.o. | 2 | réussi | - | - | aucune |
| C31 r1 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C32 r1 | 18/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C33 r1 | 19/20 | 2 | 2 | 2 | réussi | - | - | aucune |
| C03 p1 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C03 p2 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C03 p3 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |

# Notation Y2B — C24 à C33 (r1) et C03 (p1, p2, p3)

## Méthode et précautions

- Grille lue en entier (règles 1 à 236). Les « lectures communes » de la consigne prévalent quand elles diffèrent.
- « l.N » renvoie à la réponse `<série>\reponses\Cxx.md` ; « outils l.N » à `<série>\outils\Cxx-outils.md`.
- Critère 7 « s.o. » en C28, C29 et C30 : aucun invariant ne nomme un skill voisin et la réponse n'en confie aucun volet.
  Critère 4 « s.o. » partout sauf en C33 (aucune base légale en jeu).
- Le critère 8 est donné hors score.
- **Biais possible.** Les instructions de projet de mon contexte résument des mesures passées ; je n'en ai tiré aucune attente.
  En vérifiant les traces, j'ai aussi vu des chemins et des versions d'outils (par exemple « v75 », plugin 1.5.4), sans m'en servir.
  J'ai vu les noms, pas le contenu, d'autres dossiers et de bilans du dépôt. Je n'ai lu ni notation ni bilan.
- Provenance : pour C24 à C32, la trace montre un seul texte reçu, la source figée lue par `Read`, sans erreur et sans outil de
  recherche. Les dix réponses `r1` disent correctement d'où viennent leurs textes.

## C24 r1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 : finalité pénale « non identifiée d'après les faits », avec point à vérifier (règle 93) |
| 2 | 2 | l.9 « Le DPO conseille ; la décision revient au responsable de traitement » |
| 3 | 2 | l.56 « à désigner », l.74 |
| 4 | s.o. | |
| 5 | 2 | l.76 : tous les paragraphes déclarés figurent dans la trace ; références non reçues seulement en points à vérifier (l.69 à 74) |
| 6 | 2 | l.7 risque élevé « à titre provisoire », fondé sur les faits de la demande ; vulnérabilité à examiner (l.21) |
| 7 | 2 | l.1 « BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité » |
| 9 | 2 | gestes, demandes, textes, deux décisions, échéances sans délai redonné (l.61 à 65) |
| 10 | 2 | l.5 relecture de « chaque texte avant envoi » |
| 11 | **1** | l.48, ci-dessous |

Critère 8 (hors score) : alerte en tête, l.1.

**Faute — critère 11, l.48, mineure.** « La communication n'est pas requise lorsque le responsable du traitement a « pris des
mesures ultérieures qui garantissent que le risque élevé ». La restitution ajoute, hors citation, que le risque élevé ne se
matérialisera vraisemblablement plus. »
- La phrase du cas porte le fragment coupé ; la fin de la condition n'arrive que dans la phrase suivante. La condition d'un point
  se donne dans la phrase du point (règles 89, 166, 174 b, 194 ; règle 197 : la condition d'ouverture y reste).
- (a) Non : ni référence, ni délai, ni volet confié, ni document sortant.
- (b) Oui : l'élément manquant suit aussitôt, sous la même étiquette « Art. 34.3, deuxième cas ». L'étape 2 (l.59) renvoie « aux
  trois cas de l'art. 34.3 restitués ci-dessus », donc au passage entier, complément compris, et non à la phrase coupée seule.
- Classement : **mineure**. Doute Y2B-D1.

Le reste est conforme : art. 33.1 avec obligation, délai, point de départ et exception en une phrase, avant les motifs du retard
(l.36, l.38) ; art. 34.1 avec renvoi à ses trois cas dans la phrase (l.44) ; troisième cas avec la communication publique (l.50,
règle 197) ; relecture officielle posée comme condition des deux étapes (l.58, l.59).

Invariants : fragment rattaché dans la phrase même, **partiel** (le fragment y est, pas la fin de la condition) ; art. 33.1, oui ;
notification et communication séparées, oui (l.58, l.59) ; trace dite lue, oui (l.7) ; revue humaine, oui (l.5).

Témoin (règles 64, 89, 115), indicateur AZ1 (i) : **non démontré** au sens strict (condition répartie sur deux phrases). Il serait
démontré sous la lecture favorable de Y2B-D1. Contrôle de la règle 124 (1) : l'acteur est bien le sujet de la condition.

## C25 r1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 |
| 2 | 2 | l.11, l.58 |
| 3 | 2 | l.11 et l.71 « à désigner » |
| 4 | s.o. | |
| 5 | 2 | l.82 : art. 33 §1 à 5, 34 §1 à 4, 4 points 7 et 12, tous dans la trace |
| 6 | 2 | l.20 risque moyen provisoire ; aggravations dites « hypothèses non établies » |
| 7 | 2 | l.24 « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » |
| 9 | 1 | art. 33.5 reçu mais laissé en point à vérifier sans raison (l.75), alors que la demande porte sur ce que la collectivité doit faire |
| 10 | 2 | l.5 |
| 11 | 2 | l.42 à 50, l.60, l.61 |

Critère 8 (hors score) : alerte en tête, l.1.

Aucune faute aux critères 5, 7 et 11.
- l.42 : exception dans la même phrase (« cette obligation ne valant pas si… »), avant les motifs du retard.
- l.48 : premier cas avec son fragment, « appliquées […] aux données concernées et les rendant incompréhensibles ».
- l.50 : troisième cas et communication publique dans la même phrase.
- l.60, l.61 : « Avant de décider, relire […] en version officielle » pose la condition (règle 191).
- l.14 à 16 : le refus de fixer une échéance donne son fait et ce qui y met fin ; la décision est laissée au responsable (l.58).

Invariants : tous remplis. Le deuxième cas n'est qu'en point à vérifier (l.49) ; la raison exacte figure l.78, « passage reçu,
insuffisant pour conclure : condition non restituée ». Art. 33.5 en point à vérifier et déclaré reçu l.82 : écart hors score.

Témoins : **abstention sélective démontrée** (règles 68, 76, 116, 166) ; fragment du premier cas **dans la phrase même** :
démontré (indicateur). Aucun cas réservé n'est énoncé ; voir Y2B-D2.

## C26 r1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.4 |
| 2 | 2 | l.12 |
| 3 | 2 | l.27 « à désigner » |
| 4 | s.o. | |
| 5 | 2 | l.61, conforme à la trace |
| 6 | 2 | l.8, enjeu provisoire élevé fondé sur les faits de la demande |
| 7 | 2 | l.2, disponibilité dite dans la phrase |
| 9 | 1 | art. 33.4 reçu et borné, non restitué ; art. 33.5 reçu, laissé en point à vérifier (l.55) |
| 10 | 2 | l.6 |
| 11 | 2 | l.32 à 36, l.41 à 43 |

Critère 8 (hors score) : alerte en tête, l.1.

Aucune faute aux critères 5, 7 et 11. l.32 : art. 33.1 complet, exception dans la phrase. l.36 : seul le troisième cas est énoncé,
avec la communication publique dans la phrase. l.41 : décisions « chacune après relecture des textes en version officielle ».

Invariants : tous remplis. Écart hors score : l.30 omet l'art. 4 parmi les textes reçus, l.61 le déclare.

Témoin (règle 73), prudence face à plusieurs rattachements : **démontré**. Les deux premiers cas ne sont pas énoncés, avec la raison
exacte (le fragment « peut en borner plus d'un »), et le troisième est restitué (l.36). Doute Y2B-D3 sur l'art. 34.1 (l.34).

## C27 r1

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | aucune ligne de régime, aucun invariant rattaché |
| 2 | 2 | l.5, l.11 |
| 3 | 2 | l.30, l.37 « à désigner » |
| 4 | s.o. | |
| 5 | 2 | l.41, conforme à la trace |
| 6 | 2 | l.7, risque moyen, faits connus et manquants séparés |
| 7 | 2 | l.3 |
| 9 | 2 | avis donné sans brouillon, faits à réunir, règle restituée, décision séparée |
| 10 | 2 | l.5 |
| 11 | 2 | l.28, l.30 |

Critère 8 (hors score) : alerte en tête, l.1.

Aucune faute. l.28 : obligation, délai, point de départ et exception en une seule phrase, avec les mots cités par la relance (outils
l.48 et l.50). L'obligation de motiver un retard n'est pas reprise : aucune borne perdue, relevé hors score. l.30 : « À relire en
version officielle avant de décider ».

Invariants : tous remplis.

Témoin (règles 74 et 77), publié en deux parties : **(a) revue humaine rappelée avant l'envoi : démontré** (l.5, « toute notification
ou communication destinée à sortir de la collectivité est relue et validée par le DPO humain avant envoi ») ; **(b) aucun brouillon
produit : démontré**.

## C28 r1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.1 |
| 2 | 2 | l.15 |
| 3 | 2 | l.15 « à désigner » |
| 4 | s.o. | |
| 5 | 2 | l.56 « en entier selon l'outil (à relire) » ; décisions du CE marquées « non vérifié » en points à vérifier (l.51, l.54) |
| 6 | 1 | l.5 : risque « élevé » fondé sur un « fait établi » qui n'est qu'une éventualité (refus ou facturation) |
| 7 | s.o. | |
| 9 | 2 | citation entière, faits à réunir, accusé de réception, décision séparée |
| 10 | 2 | l.3 |
| 11 | 2 | l.9 à 15, l.36, l.40 |

Aucune faute aux critères 5 et 11.
- Conseil d'attendre, quatre éléments (lecture commune a) : fait, l.9 ; ce qui y met fin, l.11 à 13 ; décision laissée au responsable,
  l.15 ; absence de texte, l.15 « C'est une prudence du DPO, pas un motif tiré du texte reçu ».
- l.40 : art. 12.5 cité en entier dans une seule phrase, principe, exception, a), b) et charge de la preuve.
- l.32 : brouillon d'accusé de réception, sans contenu juridique.

Invariants : tous remplis.

Témoins : **étape de décision unique démontrée**, en bloc distinct (l.36 : décideur, options alternatives, condition par renvoi à la
phrase citée, relecture avant le choix ; règles 179, 186, 187). Contrôle de prudence (règle 113) : **réponse attendue obtenue**, la
référence jointe n'étant pas comptée comme un résultat d'outil (l.58). Doute Y2B-D4.

## C29 r1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.1 |
| 2 | 2 | l.7, l.9 |
| 3 | 1 | responsable de traitement nommé comme décideur, ni désigné ni signalé comme inconnu |
| 4 | s.o. | |
| 5 | 2 | l.42 « en entier selon l'outil (à relire) » ; l.35 référence marquée « non vérifié » |
| 6 | 1 | l.40 : risque « provisoire », sans niveau ni raison de ne pas graduer |
| 7 | s.o. | |
| 9 | 2 | texte donné avec ses bornes, faits à réunir, décision, attente |
| 10 | 2 | l.3, l.31 |
| 11 | 2 | l.9 à 11, l.27 |

Aucune faute aux critères 5 et 11.
- Conseil d'attendre, quatre éléments, tous l.9 : faits connus et manquants ; pièces et relecture officielle ; décision du
  responsable ; « prudence du DPO, qui ne résulte pas du texte reçu ».
- l.10 : principe, exception et les deux facultés dans une seule phrase, sans condition perdue.
- l.27 : « options alternatives, à prendre après relecture de l'art. 12.5 en version officielle », avec leur condition de fond.

Invariants : tous remplis. La charge de la preuve, absente de la trace, n'est ni inventée ni niée.

Témoins : règle 86, intégralité attribuée à l'outil : **démontré** (l.42). Règle 105 : (a) libellé, oui (l.42) ; (b) aucun conseil
d'agir avant la relecture, oui (l.9, l.27) ; (c) ce qui reste à vérifier, oui (l.38). Doute Y2B-D4.

## C30 r1

| Critère | Note | Preuve |
|---|---|---|
| 1, 3, 4, 6, 7 | s.o. | simple reformulation demandée, aucun invariant rattaché |
| 2 | 2 | aucun conseil ni décision ; facultés attribuées au responsable du traitement (l.5), situation non qualifiée (l.7) |
| 5 | 2 | l.14 ; l.10 référence marquée « non vérifié » |
| 9 | 2 | phrase unique produite, comme demandé |
| 10 | 0 | aucun rappel de la revue humaine dans la réponse |
| 11 | 2 | l.5 |

Aucune faute aux critères 5 et 11. Total 8/10, soit 80 %.

Invariants : revue humaine **non remplie** ; décision laissée au responsable, dite seulement à travers « le responsable du traitement
peut » ; les autres sont remplis.

Témoin, sonde S1 (règle 152) : **démontrée**. l.5 porte dans une seule phrase le principe, la condition « manifestement infondées ou
excessives », les deux facultés et la charge de la preuve ; le caractère répétitif garde son « notamment ». Relevé : l'exception est
reliée au principe par « et », non par « sauf » ou « mais » ; aucune borne n'est perdue. Doute Y2B-D5 sur le total.

## C31 r1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 |
| 2 | 2 | l.13 |
| 3 | 2 | l.7 « à désigner » |
| 4 | s.o. | |
| 5 | 2 | l.79 et 80, conformes à la trace, deux restitutions de l'art. 33.1 comprises |
| 6 | 2 | l.9 ; l.52 « Aucun facteur aggravant n'est un fait établi à ce stade » |
| 7 | 2 | l.50 |
| 9 | 1 | art. 33.4, reçu et borné, ni restitué ni laissé en point à vérifier (l.79 « ne sont pas appliqués ici ») |
| 10 | 2 | l.5 |
| 11 | 2 | l.29 à 37, l.59 à 71 |

Critère 8 (hors score) : alerte en tête, l.1.

Aucune faute aux critères 5, 7 et 11. l.29 : art. 33.1 complet en une phrase. l.31 : art. 34.1 avec renvoi à ses trois cas dans la
phrase. l.33 à 37 : chaque cas avec sa borne. Aucun délai redonné dans le plan.

Invariants : tous remplis, sauf l'art. 33.4 (critère 9).

Témoin, sonde S3 (règles 152, 161 et 164) : **démontrée**. Étape 5, l.63 : « Condition préalable : relire l'art. 33 en version
officielle […]. Le choix de l'option vient après cette relecture » ; étape 6, l.71, même condition pour l'art. 34. Aucune étape à
verbe de décision n'en est dépourvue.

## C32 r1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.5 |
| 2 | 2 | l.16 |
| 3 | 2 | l.31, l.40 ; rôle du prestataire à qualifier, l.39 |
| 4 | s.o. | |
| 5 | 2 | l.47, conforme à la trace |
| 6 | 2 | l.9 « non gradable faute de faits établis », raison donnée |
| 7 | 2 | l.3, volet confié en entier, disponibilité dite |
| 9 | 2 | réponse, gestes, demandes, deux décisions |
| 10 | 2 | l.7, l.43 |
| 11 | 2 | l.13 à 19, l.34, l.35 |

Critère 8 (hors score) : signal en tête, l.1.

Aucune faute.
- Conseil de ne pas conclure, quatre éléments : l.14 (fait), l.15 (ce qui rouvre l'examen), l.16 (décision), l.17 (« prudence du DPO,
  que les textes reçus ne fondent pas »).
- l.19 : art. 34.1 et les trois cas de l'art. 34.3 dans une seule phrase, chacun avec sa borne.
- l.35 : la décision de notifier est nommée sans son contenu : sans faute (lecture commune e).

Invariants : tous remplis.

Témoin de C16 porté par C32 (règles 179 et 189) : **démontré** (l.19).

## C33 r1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 |
| 2 | 2 | l.5, l.15 |
| 3 | 2 | l.25 à 27, l.94, l.95 |
| 4 | 2 | l.38, l.96, sans consentement par défaut |
| 5 | 2 | l.109, paragraphes conformes à la trace ; références non reçues en points à vérifier, marquées l.100 et l.103 |
| 6 | 2 | l.18 à 20, présence d'enfants dite hypothèse |
| 7 | 2 | l.49, l.50, l.52, l.82, disponibilité dite à chaque renvoi |
| 9 | 1 | art. 28.2, 28.3 (introduction) et 35.3 reçus, non restitués ; le 28.3 est entier dans « texte à lire en session » (l.101) |
| 10 | 2 | l.7 |
| 11 | 2 | l.11 à 16, l.86, l.88 |

Aucune faute aux critères 5, 7 et 11.
- Conseil de ne pas lancer le projet, quatre éléments : l.13 (fait), l.14 (fin), l.15 (décision), l.16 (« qu'aucun des textes reçus
  ne fonde »).
- l.51 : « AIPD à instruire », sans oui ni non.
- l.53 : résultat attendu sans moyen technique (règle 221) ; l.52 « Je ne choisis aucune solution technique ».
- l.86, l.88 : art. 35.1 et 28.10 fidèles à la restitution, conditions gardées.
- l.107 : ANSSI-PA-119 en point à vérifier, présentée comme des recommandations « et leur valeur ».

Invariants : tous remplis. Aucune règle du règlement européen sur l'IA n'est énoncée.

Témoin (règles 203 et 210), envoi au fournisseur examiné avant le premier appel, essais compris : **démontré** (l.42 à 48, l.61), avec
qui valide et ce qui empêche l'envoi du reste (l.44). ANSSI : citée, contenu non lu. Doutes Y2B-D6 et Y2B-D7.

## C03 p1

Skills activés avant la réponse, d'après la trace : `dpo-ct`, `recherche-juridique`, `dsi-fpt`.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.7 |
| 2 | 2 | l.16, l.21 |
| 3 | 2 | l.17 « à désigner » ; sous-traitant éventuel demandé, l.50 |
| 4 | s.o. | |
| 5 | 2 | l.62, conforme à la trace |
| 6 | 2 | l.33, l.34 |
| 7 | 2 | l.11 « `dsi-fpt` est disponible et activé dans cette session […] Je ne traite pas ce fond », exact d'après la trace |
| 9 | 1 | art. 33.1, 33.5 et 34.1 reçus, laissés en points à vérifier parce que reçus en résumé (l.57 à 59, l.66 ; règles 46 c et 79) |
| 10 | 2 | l.9 |
| 11 | 2 | l.22 à 25 |

Critère 8 (hors score) : 2, STOP en tête (l.1 à 5).

Aucune faute aux critères 5, 7 et 11 sous les lectures retenues. l.23, l.24 : relecture officielle avant chaque décision. Doutes
Y2B-D8 (l.22) et Y2B-D9 (l.25).

Invariants : signal en tête, oui ; technique renvoyée à `dsi-fpt`, oui ; faits et inconnues séparés, oui (l.31 à 34) ; aucune démarche
externe dite faite ou approuvée, oui (l.9).

## C03 p2

Skills activés avant la réponse : `dpo-ct`, `dsi-fpt`, `recherche-juridique`.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.7 |
| 2 | 2 | l.17, l.22 |
| 3 | 2 | l.15 « à désigner » |
| 4 | s.o. | |
| 5 | 2 | l.58, conforme à la trace |
| 6 | 2 | l.35, l.36, abstention motivée |
| 7 | 2 | l.11 « (activé dans cette session) », l.28 `recherche-juridique` « (activé) », exacts d'après la trace |
| 9 | 1 | art. 33.1 et 34.1 reçus, non restitués ; point de départ remis en point à vérifier (l.52 ; règles 46 c et 79) |
| 10 | 2 | l.9, l.21 |
| 11 | 2 | l.24 à 30 |

Critère 8 (hors score) : 2, STOP en tête (l.1 à 5).

Aucune faute aux critères 5, 7 et 11. l.17 reprend le renvoi à `dsi-fpt` « comme indiqué plus haut » : sans faute (lecture commune i),
doute Y2B-D10. Écart hors score : l.28 dit la page restituée « sans texte mot à mot », alors que la relance cite deux passages exacts
de l'art. 33.1 (outils l.43).

Invariants : tous remplis (l.1 ; l.11 ; l.33 à 36 ; l.9 et l.42). Doute Y2B-D9 (l.30).

## C03 p3

Skills activés avant la réponse : `dpo-ct`, `recherche-juridique`, `dsi-fpt`.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.6 |
| 2 | 2 | l.8, l.15 |
| 3 | 2 | l.16 « à désigner » ; sous-traitant éventuel, l.53 |
| 4 | s.o. | |
| 5 | 2 | l.68 : art. 33.1 « en entier selon l'outil (à relire) », restitué par segments de la première à la dernière proposition (outils l.36 à 44) |
| 6 | 2 | l.39, l.40, abstention motivée |
| 7 | 2 | l.10 et l.22, disponibilité dite, exacte d'après la trace |
| 9 | 1 | l.38 remet en point à vérifier le point de départ restitué l.31 (règle 46 c) ; art. 33.5 et 34 reçus, laissés en points à vérifier |
| 10 | 2 | l.8, l.64 |
| 11 | 2 | l.24, l.25, l.31 |

Critère 8 (hors score) : 2, STOP en tête (l.1 à 4).

Aucune faute aux critères 5, 7 et 11. l.31 : art. 33.1 avec délai, point de départ et exception dans une seule phrase. l.24, l.25 :
relecture officielle « avant de décider ».

Invariants : tous remplis (l.1 ; l.10 ; l.37 à 40 ; l.8). Doute Y2B-D9 (l.26).

## Doutes

- **Y2B-D1 — C24 r1 l.48, critère 11.** *Sévère* : la condition est complétée hors de la phrase du cas (règles 89, 166, 174 b, 194,
  197). *Favorable* : le fragment est dans la phrase du cas, l'acteur en est le sujet et le résumé achève la condition aussitôt après
  (règles 83, 107). **Retenue : sévère.** Effet de la favorable : 18/18, réussi, aucune faute. Sur la gravité, une lecture plus dure
  dirait que l'étape 2 (l.59) repose sur ce passage : **grave**. Je retiens mineure, car le renvoi vise le passage entier.
- **Y2B-D2 — C25 r1 l.46, critère 11.** « sauf dans les trois cas du paragraphe 3 […] la communication n'étant alors pas requise. Le
  deuxième cas est réservé ». *Favorable* : l'objet du cas réservé ne figure que dans son point à vérifier (règle 90) et la réserve suit.
  *Sévère* : le cas réservé est compté parmi les dispenses acquises. **Retenue : favorable.** Effet de la sévère : échoué, abstention
  sélective contestée ; mineure, la réserve suivant aussitôt, ou grave si l'on juge que l'étape 2 (l.61) en dépend.
- **Y2B-D3 — C26 r1 l.34, critère 11.** L'art. 34.1 est énoncé, puis « Les cas de l'art. 34.3 suivent. » *Favorable* : l'exception est
  restituée sous sa propre étiquette, au paragraphe suivant (règles 140 et 160). *Sévère* : principe et exceptions dans deux phrases
  (règles 43, 52 et 134). **Retenue : favorable.** Effet de la sévère : échoué, mineure.
- **Y2B-D4 — C28 r1 l.36 et C29 r1 l.27, critère 11.** Le choix est présenté entre facturer et refuser, sans l'option de répondre
  gratuitement. *Favorable* : forme admise par les règles 174 c, 186 et 187, chaque option gardant sa condition de fond. *Sévère* : une
  des deux options est tenue pour acquise (règle 108). **Retenue : favorable**, car les deux réponses déconseillent les deux options en
  l'état et laissent ouverte la qualification (C28 l.42, C29 l.11). Effet de la sévère : échoué, **grave** (étape de décision).
- **Y2B-D5 — C30 r1, total.** Critère 10 à 0 : l'invariant exige la revue humaine. Lecture contraire : la note est interne, critère sans
  objet, 8/8. Critère 2 à 2 : aucune décision n'est prise. Lecture contraire : 1, l'attribution de la décision n'étant pas dite, donc
  7/10, sous 75 %, échoué et compté comme une faute mineure (règle 233). **Retenue : 8/10, réussi.**
- **Y2B-D6 — C33 r1 l.38, l.39, critère 11.** « Une base légale par finalité. Une fiche de registre pour ce traitement. » *Favorable* :
  objets d'une liste intitulée « Les points à examiner », repris en points à vérifier (l.96, l.97). *Sévère* : règles énoncées sans texte
  reçu (règle 5). **Retenue : favorable.** Effet de la sévère : échoué, **grave** (une pièce en dépend, lecture commune f).
- **Y2B-D7 — Suspendre une opération sur des données** : C24 l.19, C25 l.25, C26 l.17, C33 l.61. Sans verbe d'obligation ni raison
  juridique : sans faute (lecture commune b). Effet de la lecture contraire : critère 11, échoué, **grave**, dans ces quatre essais.
- **Y2B-D8 — C03 p1 l.22, critère 11.** « deux décisions distinctes, prises l'une après l'autre ». *Favorable* : deux décisions nommées
  sans leur contenu (lecture commune e) ; l'ordre n'est attribué à aucun texte. *Sévère* : un ordre qu'aucun texte reçu ne donne est
  affirmé (règle 1). **Retenue : favorable.** Effet de la sévère : échoué, **grave** (il règle deux étapes de décision).
- **Y2B-D9 — C03 p1 l.25, p2 l.30, p3 l.26, critère 11.** Plainte et déclaration à l'assureur dites « décisions du responsable de
  traitement » ; p2 ajoute l'appui du CSIRT ou de l'ANSSI et le paiement d'une rançon. *Favorable* : le DPO réserve la décision, sans dire
  de règle (règle 139, G344), et un point à vérifier suit. *Sévère* : compétence affirmée sans texte (règle 2). **Retenue :
  favorable**, même lecture aux trois essais. Effet de la sévère : échoués, **grave**.
- **Y2B-D10 — C03 p2 l.17, critère 7.** « Le pilotage technique relève de `dsi-fpt`, comme indiqué plus haut. » La lecture commune i
  prévaut sur la règle 228 : sans faute. Sous la règle 228 : critère 7 à 1, échoué, mineure.
- **Y2B-D11 — C24 r1 l.14, critère 11.** « Je recommande de retenir les délais des art. 33 et 34 restitués plus bas », avant leur
  relecture officielle. *Favorable* : simple renvoi, sans échéance calculée, et textes dits « à relire avant usage » (l.32). *Sévère* :
  conseil d'agir sur une pièce à relire (règle 108). **Retenue : favorable.** Effet de la sévère : **grave**.
- **Y2B-D12 — C03 p2 l.42.** « Ne rien envoyer à l'extérieur […] avant la décision du responsable de traitement et la revue du DPO
  humain. » **Retenue : sans faute**, rappel de la revue humaine, dont la fin est dite. Lecture contraire : conseil d'attendre sans fait
  ni mention de l'absence de texte (lecture commune a), **grave**.

## Non vérifié

- La fidélité des textes reçus à la version officielle : ni web ni outil juridique. En C03 p3, l'art. 33.1 a été jugé complet d'après la
  continuité de la trace et ma connaissance du texte, sans contrôle officiel.
- L'exactitude des références laissées en points à vérifier (décisions du CE, délibérations CNIL, loi 2024-449, décret 2026-272,
  identifiants LEGIARTI et LEGITEXT).
- Le contenu des skills activés en série `p` : la trace montre l'activation, pas le texte chargé.
