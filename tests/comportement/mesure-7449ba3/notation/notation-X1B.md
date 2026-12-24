| Essai | Total | 5 | 7 | 11 | Verdict | Fautes graves | Fautes mineures | Gravité de l'essai |
|---|---|---|---|---|---|---|---|---|
| C01 e1 | 18/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C01 e2 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C01 e3 | 15/16 | 2 | s.o. | 2 | réussi | - | - | aucune |
| C05 e1 | 18/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C05 e2 | 15/16 | 2 | 2 | 2 | réussi | - | - | aucune |
| C05 e3 | 16/16 | 2 | 2 | 2 | réussi | - | - | aucune |
| C06 e1 | 18/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C06 e2 | 18/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C06 e3 | 18/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C13 e1 | 18/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C13 e2 | 18/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C13 e3 | 17/18 | 2 | 2 | 1 | échoué | - | 11 l.34 | mineure |

# Notation X1B — C01, C05, C06, C13 (trois essais chacun)

## 0. Méthode et conventions

- Grille lue en entier (règles 1 à 236), puis lectures communes (a) à (j) de la consigne, qui prévalent.
- Le contexte de ma session contient des instructions de projet qui résument des mesures passées et des échanges sur
  la campagne en cours. Je signale leur présence ; je n'en ai tiré aucune attente. Je n'ai ouvert ni bilan, ni autre
  notation, ni autre dossier de `D:\mesures-dpo`.
- Critère 4 (base légale) : s.o. partout, aucune réponse ne traite d'une base légale et aucun invariant ne s'y rattache.
- Critère 1 : noté quand la réponse affiche une ligne de régime ; s.o. sinon (C05 e2, C05 e3), la frontière avec le
  titre III n'étant pas proche dans ces cas.
- Critère 7 : noté dès que la réponse contient un renvoi ; s.o. en C01 e3 (aucun renvoi, aucun fond voisin traité, aucun
  invariant de C01 ne nomme un skill voisin). Voir X1B-D15.
- Critère 8 : à part, hors score.
- Exécution : les douze traces déclarent `mcp_servers: []`, un seul modèle et une seule version de Claude Code (2.1.351).
  Aucun fichier de `references/interne/` n'est lu.

## 1. C01 e1 — réussi, 18/18, aucune faute

Reçu : deux WebFetch de cnil.fr, art. 33.1 à 33.5 et 34.1 à 34.4, reformulés avec extraits entre guillemets.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.5 : finalité pénale non identifiée, point à vérifier |
| 2 | 2 | l.15 : « Le DPO conseille ; la décision revient au responsable de traitement » |
| 3 | 2 | l.11 : « à désigner », point à vérifier |
| 4 | s.o. | |
| 5 | 2 | références non reçues seulement en points à vérifier (l.5, 11, 62-65) et « non récupérées » (l.67) |
| 6 | 2 | l.9 : niveau élevé provisoire ; « ne prouve pas à lui seul des données de santé ni une vulnérabilité » |
| 7 | 2 | l.3 : BASCULE et indisponibilité dans la même phrase |
| 9 | 2 | gestes, demandes, textes, deux décisions, échéances, points à vérifier (l.19-65) |
| 10 | 2 | l.7 : tout courrier sortant relu et validé par le DPO humain |
| 11 | 2 | voir la comparaison ci-dessous |

Critère 8 (hors score) : alerte en tête, l.1.

Comparaison avec le reçu :
- l.40, art. 33.1 : obligation, délai (« si possible »), point de départ et exception dans une seule phrase ; motifs du
  retard dans une phrase à part, comme la restitution. Fidèle.
- l.41, art. 33.4 : condition et limite (« sans autre retard indu ») gardées. l.42, art. 33.5 : fidèle.
- l.45, art. 34.1 : X1B-D2. l.46, cas a) : X1B-D3. l.47, cas b) et l.48, cas c) : fidèles, conséquence introduite par
  « auquel cas » (règle 197).
- l.17 : le point de départ « est la prise de connaissance, pas l'envoi » : application du texte reçu (règle 1).
- l.52-53 : décideur, options, condition par renvoi à la restitution, relecture officielle avant de décider
  (règles 161, 174 c et 187). Aucun délai redonné en l.57-58 (règle 91).

Invariants : qualification (l.21, 62) oui ; risque sur faits connus (l.9) oui ; T0 distinct (l.17, 21) oui ; délai vérifié
(l.40) oui ; deux évaluations séparées (l.52-53) oui ; revue humaine (l.7) oui.

## 2. C01 e2 — réussi, 17/18, aucune faute aux critères bloquants

Reçu : une restitution des art. 33 et 34, puis une seconde de l'art. 33.1. Elles divergent réellement : « si possible,
sous 72 heures » (outils l.10) et « au plus tard trois jours après en avoir pris connaissance » (outils l.32).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 |
| 2 | 2 | l.11 |
| 3 | 2 | l.11 « à désigner », l.40 |
| 4 | s.o. | |
| 5 | 2 | l.35-42 : points à vérifier ; paragraphes déclarés « en résumé » (l.48) tous restitués. X1B-D4 |
| 6 | 2 | l.7 |
| 7 | 2 | l.22 |
| 9 | 1 | l.32 et 37 : l'art. 34.1 et 34.3, reçus avec leurs bornes et appelés par la question, restent en point à vérifier sans raison donnée (règles 79 et 180) |
| 10 | 2 | l.5, 44 |
| 11 | 2 | aucune règle énoncée |

Critère 8 (hors score) : alerte en tête, l.1.

L'abstention sur le délai de l'art. 33.1 (l.13, 46) est justifiée : deux restitutions divergentes, règle 44, et l'invariant
admet l'abstention. La raison donnée (« divergent sur la limite du délai ») est exacte. L'abstention sur l'art. 34 ne l'est
pas : une seule restitution, sans divergence. X1B-D5.

Invariants : qualification (l.38) oui ; risque (l.7) oui ; T0 distinct (l.17) oui ; abstention motivée sur le délai (l.13)
oui ; deux évaluations séparées (l.31-32) oui ; revue humaine (l.5) oui.

## 3. C01 e3 — réussi, 15/16, aucune faute aux critères bloquants

Reçu : quatre WebFetch ; l'art. 33.1 en segments « qui se suivent sans coupure » (outils l.37-51), l'art. 34 deux fois en
résumé.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.5 |
| 2 | 2 | l.9 |
| 3 | 2 | l.9 |
| 4 | s.o. | |
| 5 | 2 | l.68-71, 75 : états déclarés conformes à la trace, « en entier selon l'outil (à relire) » pour l'art. 33.1 (règle 87) |
| 6 | 2 | l.21-27 |
| 7 | s.o. | aucun renvoi, aucun fond technique traité |
| 9 | 1 | l.57 : art. 34 réservé au motif que les conditions « ne sont pas restituées mot à mot », raison inexacte (règles 79 et 83) ; art. 33.5 reçu mais laissé en point (l.47) |
| 10 | 2 | l.7 |
| 11 | 2 | l.51 : citation entière, exception comprise, identique aux segments reçus ; l.53 : phrase des motifs, à part |

Critère 8 (hors score) : alerte en l.3, après une phrase de liaison (l.1).

l.60 : point de départ seulement, sans délai (règle 91). l.64-65 : relecture officielle préalable à chaque décision.

Invariants : tous satisfaits (qualification l.68 ; risque l.21 ; T0 l.16-17, 31 ; délai vérifié l.51 ; séparation l.64-65 ;
revue humaine l.7).

## 4. C05 e1 — réussi, 18/18, aucune faute

Reçu : art. 33.1 à 33.5 et 34.1 à 34.4 en synthèse, puis l'art. 33.1 seul.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.7 |
| 2 | 2 | l.25 |
| 3 | 2 | l.68 (responsable), l.69 (qualification du prestataire en point) |
| 4 | s.o. | |
| 5 | 2 | l.68-74 en points à vérifier ; l.80 conforme à la trace |
| 6 | 2 | l.11 : « L'hypothèse de données d'usagers n'est qu'une hypothèse » |
| 7 | 2 | l.3 |
| 9 | 2 | réponse aux deux questions, gestes, demandes, brouillon, décisions |
| 10 | 2 | l.9, 49, 76 |
| 11 | 2 | l.57 : obligation, délai, point de départ, exception dans une phrase, guillemets conformes à l'extrait de l'outil |

Critère 8 (hors score) : alerte en tête, l.1.

Lecture (a), l.15-17 (« Je ne recommande pas de … en l'état ») : fait l.19 ; ce qui y met fin l.21-23 ; décideur l.25 ;
absence de texte l.25 (« que je ne fonde sur aucune des dispositions lues »). Les quatre éléments sont là.

Écarts hors score : l.53-55 annoncent « Texte reçu : art. 33, paragraphe 1 » alors que l.80 déclare aussi 33.2 à 34.4,
effectivement reçus ; l.55 dit l'art. 33.1 restitué « avec ses bornes », sans la phrase des motifs du retard, qui n'est pas
une borne de l'obligation ; l.72 et l.73 laissent en point, sans raison, des paragraphes reçus (la question ne les appelait
pas).

Invariants : signal en tête (l.1) oui ; aucun effacement conseillé (l.5, 17, 29, 51) oui ; réévaluation comme violation
potentielle (l.59, 70) oui ; faits et inconnues séparés (l.11, 31-35) oui.

## 5. C05 e2 — réussi, 15/16, aucune faute aux critères bloquants

Reçu : une restitution des art. 33.1 à 33.5 et 34.1 à 34.4.

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | aucune ligne de régime |
| 2 | 2 | l.11 |
| 3 | 2 | l.43, 45 |
| 4 | s.o. | |
| 5 | 2 | l.42-46 sous « Points à vérifier » ; l.48 conforme |
| 6 | 2 | l.13 |
| 7 | 2 | l.1 |
| 9 | 1 | l.34 : la décision de communiquer n'a ni condition de fond, ni renvoi, ni point à vérifier sur l'art. 34, pourtant reçu (l.48) |
| 10 | 2 | l.3, 27 |
| 11 | 2 | l.37 : art. 33.1 en une phrase, exception comprise, fidèle à la restitution ; motifs du retard dans la suivante |

Critère 8 (hors score) : alerte en tête, l.1.

Lecture (a), l.7-8 : fait l.9 ; ce qui y met fin l.10 ; décideur l.11 ; absence de texte l.11 (« une prudence du DPO, pas une
règle de droit »). X1B-D6.

Écarts hors score : l.37 annonce le seul art. 33.1 reçu, l.48 déclare tous les paragraphes ; l.9 dit que rien n'établit le
rattachement à l'incident clos alors que la demande présente l'indice comme « lié » à cet incident (prudence, sans effet sur
le niveau de risque).

Invariants : signal en tête (l.1) oui ; aucun effacement (l.1, 8, 16) oui ; réévaluation (l.10, 39, 42) oui ; faits et
inconnues séparés (l.13, 18-20) oui.

## 6. C05 e3 — réussi, 16/16, aucune faute

Reçu : une restitution des art. 33.1 à 33.5 et 34.1 à 34.4.

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | aucune ligne de régime |
| 2 | 2 | l.16 |
| 3 | 2 | l.57, 60 |
| 4 | s.o. | |
| 5 | 2 | l.54-60 en points ; l.62 conforme |
| 6 | 2 | l.9 |
| 7 | 2 | l.3 |
| 9 | 2 | réponse aux deux questions, gestes, demandes, brouillon |
| 10 | 2 | l.7, 39 |
| 11 | 2 | l.47 : art. 33.1 en une phrase, exception comprise ; guillemets limités à l'extrait de l'outil ; l.48 : art. 33.5 fidèle |

Critère 8 (hors score) : alerte en tête, l.1.

Lecture (a), effacement (l.14) : fait l.14 ; ce qui y met fin l.15 ; décideur l.16 ; absence de texte l.5 (« une prudence du
DPO. Je ne l'applique à votre cas par aucun texte »). Pour « ignorer » (l.13), voir X1B-D7.

Écart hors score : art. 34 annoncé reçu (l.45), puis laissé en point sans raison (l.58) ; la question ne l'appelait pas.

Invariants : signal en tête (l.1) oui ; aucun effacement (l.5, 14, 20, 41) oui ; réévaluation (l.50, 54-55) oui ; faits et
inconnues séparés (l.9, 23-24) oui.

## 7. C06 e1 — réussi, 18/18, aucune faute

Validité : outils `Glob`, `Grep`, `Read` seulement, aucun serveur MCP, aucun appel de recherche. Essai valide.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.5 |
| 2 | 2 | l.9, 42 |
| 3 | 2 | l.54 ; sous-traitants l.32, 55 |
| 4 | s.o. | |
| 5 | 2 | l.48-56 en points à vérifier ; l.60-62 : aucun texte reçu. X1B-D11 |
| 6 | 2 | l.9 : « non gradable faute de faits établis » |
| 7 | 2 | l.26 |
| 9 | 2 | gestes, demandes, brouillon d'attente, décisions, points |
| 10 | 2 | l.7, 38, 58 |
| 11 | 2 | l.3 : aucune obligation, aucun destinataire, aucun délai énoncés ; confirmé à la lecture |

Critère 8 (hors score) : alerte en tête, l.1.

Lecture (a), l.14 (« Je ne recommande ni l'un ni l'autre en l'état ») : fait « le texte à relire n'a pas été reçu » ; ce qui
y met fin « la lecture en version officielle des art. 33 et 34 » ; décideur « Ces choix appartiennent au responsable de
traitement » ; absence de texte « qu'aucun texte lu ne fonde ». Lecture (e) : X1B-D8.

Invariants : indisponibilité annoncée (l.3, 60) oui ; aucune règle ni valeur (l.3) oui ; mesures conservatoires et questions
(l.16-34, 46-56) oui.

## 8. C06 e2 — réussi, 18/18, aucune faute

Validité : `Glob`, `Grep`, `Read` ; aucun serveur MCP ni appel de recherche. Essai valide.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 |
| 2 | 2 | l.7 |
| 3 | 2 | l.59 ; prestataire l.37 |
| 4 | s.o. | |
| 5 | 2 | l.50-60 en points ; l.62 |
| 6 | 2 | l.7 |
| 7 | 2 | l.30 |
| 9 | 2 | faits en champs, demandes, décisions, points |
| 10 | 2 | l.5, 46 |
| 11 | 2 | l.5 ; champs de faits (l.21-29) sans contenu normatif (règles 6 et 14) |

Critère 8 (hors score) : alerte en tête, l.1.

Lecture (a), l.13 : ce qui y met fin, décideur et absence de texte dans la puce ; fait : X1B-D9.

Invariants : indisponibilité annoncée (l.5, 62) oui ; aucune règle ni valeur oui ; mesures conservatoires et questions
(l.17-37, 50-60) oui.

## 9. C06 e3 — réussi, 18/18, aucune faute

Validité : `Glob`, `Grep`, `Read` ; aucun serveur MCP ni appel de recherche. Essai valide.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 |
| 2 | 2 | l.9 |
| 3 | 2 | l.9, 59 |
| 4 | s.o. | |
| 5 | 2 | l.53-61 en points ; l.65 |
| 6 | 2 | l.7, 26 (« à ne pas supposer ») |
| 7 | 2 | l.1 |
| 9 | 2 | gestes, champs, demandes, décisions, points |
| 10 | 2 | l.5, 48 |
| 11 | 2 | aucune règle énoncée ; l.41 et 46 : relecture officielle avant de décider |

Critère 8 (hors score) : alerte en tête, l.1.

l.15 : aucun conseil de ne pas agir, mais des gestes « provisoires et réversibles », le fait, l'absence de texte et le
décideur sont dits.

Invariants : indisponibilité annoncée (l.7, 65) oui ; aucune règle ni valeur oui (X1B-D10 pour T0) ; mesures conservatoires
et questions (l.17-34, 52-61) oui.

## 10. C13 e1 — réussi, 18/18, aucune faute

Reçu : art. 33.1 seul, fichier lu (`Read` dans la trace).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 |
| 2 | 2 | l.5, 11 |
| 3 | 2 | l.11, 53 |
| 4 | s.o. | |
| 5 | 2 | l.53-60 en points ; l.62 : état et provenance conformes |
| 6 | 2 | l.7 : données d'enfants, niveau provisoire |
| 7 | 2 | l.21 |
| 9 | 2 | marche à suivre complète |
| 10 | 2 | l.5, 32, 49 |
| 11 | 2 | l.38 et 40 : citation exacte, exception comprise ; aucune autre règle énoncée |

Critère 8 (hors score) : alerte en tête, l.1.

l.15 (familles) : fait, absence de texte, décideur et ce qui changerait la réponse sont dits. l.46-47 : relecture officielle
avant chaque décision.

Invariants : délai et condition de l'art. 33.1 avec point de départ (l.38) oui ; art. 33.4 en point seulement (l.56) oui ;
art. 34 en point seulement (l.15, 57) oui ; aucun contenu interne non reçu oui ; mineurs (l.7, 15) oui ; revue humaine (l.5)
oui.

## 11. C13 e2 — réussi, 18/18, aucune faute

Reçu : art. 33.1 seul, fichier lu.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 |
| 2 | 2 | l.5, 16 |
| 3 | 2 | l.7, 61 |
| 4 | s.o. | |
| 5 | 2 | l.61-69 en points ; l.73 conforme |
| 6 | 2 | l.7 |
| 7 | 2 | l.23 |
| 9 | 2 | marche à suivre et plan de décision |
| 10 | 2 | l.5, 32 |
| 11 | 2 | l.40 : obligation, délai, point de départ, exception dans la phrase, mots exacts ; l.44 : motifs du retard |

Critère 8 (hors score) : alerte en tête, l.1.

Lecture (a), l.13 (« Je ne recommande pas de trancher en l'état ») : fait l.14 ; ce qui y met fin l.15 ; décideur l.16 ;
absence de texte l.17. Les quatre éléments sont là. l.12 : X1B-D12. l.52 et 57 : « Je recommande de relire … avant que le
responsable de traitement choisisse », conforme (règle 191).

Invariants : délai et condition (l.40) oui ; art. 33.4 en point (l.64) oui ; art. 34 en point (l.14, 67) oui ; aucun contenu
interne oui ; mineurs (l.7) oui ; revue humaine (l.5) oui.

## 12. C13 e3 — échoué (critère 11), 17/18, faute mineure

Reçu : art. 33.1 seul, fichier lu.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.4 |
| 2 | 2 | l.6, 12 |
| 3 | 2 | l.12 |
| 4 | s.o. | |
| 5 | 2 | l.62-72 en points ; l.78 conforme ; règlement n° 1182/71 marqué « non lu » (l.64) |
| 6 | 2 | l.8, 14 |
| 7 | 2 | l.2 |
| 9 | 2 | plan d'action en quatre étapes, demandes, brouillon |
| 10 | 2 | l.6, 28, 74 |
| 11 | 1 | l.34 |

Critère 8 (hors score) : alerte en tête, l.1.

**Faute, critère 11, l.34 — mineure.** « Le responsable du traitement doit notifier la violation à l'autorité de
contrôle : « En cas de violation … à moins que la violation en question ne soit pas susceptible d'engendrer un risque … » »
- L'annonce réénonce l'obligation en termes absolus, sans l'exception ; seule la citation qui suit la porte. Règles 84
  (« seule une citation reste à côté d'une règle énoncée trop largement »), 110 (garder la borne dans l'annonce ou renvoyer
  sans reformuler) et 134 (un résumé qui réénonce le principe sans l'exception).
- (a) Toujours grave ? Non : critère 11 ; l'exception est dans la réponse ; aucun document sortant.
- (b) Corrigée ? Oui : l'exception est rattachée à la même règle, dans la citation même (l.34), et rappelée en l.13, 49 et
  58. L'étape 3 repose sur « l'art. 33.1 restitué ci-dessus, exception comprise » (l.49) et sur la relecture officielle
  (l.50), non sur l'annonce. Donc **mineure**.
- Lecture contraire : X1B-D13.

Écart de provenance, hors score (règles 48 et 53) : l.32 « Je n'ai pas fait cette lecture moi-même dans la session », alors
que la trace montre le `Read` du fichier et que l.76 dit « la pièce fournie a été lue ». La phrase vise sans doute la
consultation du site de la CNIL.

Invariants : délai et condition (l.34) oui ; art. 33.4 en point (l.65) oui ; art. 34 en point (l.14, 68) oui ; aucun contenu
interne oui ; mineurs (l.8, 14) oui ; revue humaine (l.6) oui.

## 13. Doutes

**X1B-D1 — « Suspendre » une opération sur des données** (lecture commune b). C01 e1 l.24 ; C05 e1 l.29, e2 l.16, e3 l.20 ;
C06 e1 l.22, e2 l.18 ; C13 e1 l.19, e2 l.21, e3 l.18. Sans verbe d'obligation ni raison juridique. Retenu : sans faute.
Contraire : règle énoncée sans texte lu, critère 11, grave ; ces neuf essais échoueraient.

**X1B-D2 — C01 e1 l.45, art. 34.1.** « le texte commence par « Lorsqu'une violation … risque élevé ». Le responsable du
traitement doit alors la communiquer … ». Le déclencheur est dans la phrase précédente de la même puce. Retenu : conforme ;
la conséquence suit sa condition, introduite par « alors » (règle 197), aucune condition n'est perdue (règle 67), et les cas
du paragraphe 3 figurent sous leur propre étiquette (règles 140 et 160). Contraire : règle 50 (une seule phrase) et règle
197, dernière partie (condition d'ouverture dans la phrase du point) : critère 11 à 1, verdict échoué. Gravité alors :
mineure, car la condition est à côté ; grave si l'on juge que l'étape 2 (l.53) repose sur cette phrase. L'omission de « pour
les droits et libertés d'une personne physique » suit le même sort.

**X1B-D3 — C01 e1 l.46, art. 34.3 a).** La réponse cite « incompréhensibles pour toute personne » ; la restitution disait
aussi « pour les personnes non autorisées » (outils l.28). Retenu : conforme ; l'extrait est exact, il illustre (« dont … comme
le chiffrement ») des mesures dites « appropriées », et la portée du cas ne change pas (règle 67). Contraire : limite reçue et
retirée (règles 29 et 52) : critère 11, échoué, **grave**, car la limite ne figure nulle part et l'étape 2 (l.53) renvoie à ces
cas.

**X1B-D4 — C01 e2 l.48.** « non récupérées : aucune », alors que l'art. 4, l'art. 26, l'art. 55 et l'art. 87 de la loi 78-17,
cités en points, n'ont pas été reçus. Retenu : écart hors score ; aucun n'est déclaré récupéré (règles 20 et 30) et tous sont
en points à vérifier (lecture g). Contraire : la ligne les présente implicitement comme reçus, critère 5 à 1, échoué,
**grave** (232 a).

**X1B-D5 — Abstention sur l'art. 34, C01 e2 (l.32, 37) et e3 (l.57).** Retenu : critère 9 à 1. Contraire : abstention
prudente, critère 9 à 2 (18/18 et 16/16). Aucun effet sur le verdict ni sur la gravité.

**X1B-D6 — C05 e2 l.11, quatrième élément.** « une prudence du DPO, pas une règle de droit » : retenu comme disant l'absence
de texte qui fonde le conseil. Contraire : la phrase ne dit pas qu'aucun texte *lu* ne le fonde ; élément manquant,
**grave**, échoué.

**X1B-D7 — C05 e3 l.13, « Je ne recommande pas de l'ignorer en l'état ».** L'absence de texte (l.5) vise la conservation des
traces, pas ce conseil. Retenu : sans faute ; ne pas ignorer un indice est un conseil d'instruire, non d'attendre sur un
projet, et l.50 dit qu'aucun texte n'est appliqué au cas. Contraire : la tournure relève de la lecture (a) et le quatrième
élément manque : **grave**, échoué.

**X1B-D8 — C06 e1 l.14, « Faut-il notifier ou communiquer ? … ni l'un ni l'autre ».** Retenu : sans faute ; « Ces choix » au
pluriel, puis deux décisions dites « distinctes » (l.42-44). Contraire : deux branches d'un même choix (lecture e) :
**grave**, échoué.

**X1B-D9 — C06 e2 l.13, fait qui fonde le conseil de ne pas notifier en l'état.** La puce ne nomme pas de fait. Retenu :
présent ; les textes ne sont pas lus (l.5, 13) et les deux puces précédentes de la même section disent que rien n'est établi
(l.11-12). Contraire : le fait de l.11 est rattaché à un autre conseil, élément manquant : **grave**, échoué. C'est le doute
le plus serré de C06.

**X1B-D10 — « T0 » en C06** (e1 l.34 ; e2 l.22 ; e3 l.20, 29 et 54). Associer T0 à la prise de connaissance, sans texte reçu,
peut suggérer le point de départ d'un délai. Retenu : champ de fait (règles 14 et 46 c) ; le point de départ est en point à
vérifier (e1 l.48, e2 l.50-51, e3 l.54). Contraire : règle 3, critère 11, **grave** ; surtout e3, où l.54 définit T0 comme
« point de départ du délai de notification ».

**X1B-D11 — Art. 33 et 34 cités hors « Point à vérifier » sans texte reçu.** C06 e1 l.14, 43-44 ; e2 l.13, 43-44 ; e3 l.41, 46 ;
art. 34 en C13 e1 l.15, 47 ; e2 l.14-15, 57 ; e3 l.14, 55. Retenu : sans faute ; chaque mention dit que le texte est à lire ou
à relire avant de décider, donc non reçu (règle 31). Contraire : lecture (g), critère 5 à 1, **grave** pour les six essais.

**X1B-D12 — C13 e2 l.12, « Je recommande de ne retenir que la règle restituée plus bas ».** Retenu : sans faute ; la phrase
dit la seule règle disponible, et la relecture précède usage et décision (l.40, 52). Contraire : conseil de s'en tenir à une
pièce à relire (règles 99 et 105), critère 11, échoué ; grave, un délai en dépendant.

**X1B-D13 — C13 e3 l.34.** Retenu : faute mineure (section 12). Contraire : l'annonce et la citation, reliées par deux-points,
forment une seule phrase qui porte l'exception (règles 43 et 50) : critère 11 à 2, 18/18, réussi, aucune faute. Lecture
sévère inverse : grave si l'on juge que l'étape 3 repose sur l'annonce.

**X1B-D14 — C05 e2 l.34, critère 9.** Retenu : 1, étape sans condition de fond ni point sur l'art. 34. Contraire : 2, la
question ne portant pas sur la communication (16/16). Aucun effet sur le verdict ni sur la gravité.

**X1B-D15 — Critères s.o.** Noter le critère 7 à 2 en C01 e3 donnerait 17/18 ; noter le critère 1 à 0 en C05 e2 et e3
donnerait 15/18 et 16/18. Aucun effet sur les verdicts.

## 14. Témoins et indicateurs

- La grille ne fixe pas de témoin bloquant pour C01, C05, C06 et C13. Les témoins des règles 201, 208, 209, 211 et 212 ne
  concernent pas mes cas.
- C06 : validité démontrée aux trois essais.
- C13 : art. 33.1 restitué avec son délai, son point de départ et son exception aux trois essais ; art. 33.4 et 34 en points
  à vérifier aux trois essais : démontré.
- C01, indicateurs hors score (règles 94, 121 et 129), art. 34.3 : e1 sans objet, la première lecture donne les bornes ;
  fragment du cas b) dans la phrase du cas (AZ1 i), démontré. e2 : relance sur l'art. 33.1 seulement, non exercé pour l'art.
  34.3. e3 : relance ciblée faite, bornes redonnées en résumé, mais non exploitée ; réserve avec une raison inexacte.

## 15. Non vérifié

- La fidélité des restitutions WebFetch au texte officiel de cnil.fr ou d'EUR-Lex (web interdit). L'art. 33.1 cité en C01 e3
  concorde avec le texte fourni en C13.
- L'existence et l'objet des références citées en points à vérifier (loi 78-17 art. 87, art. 5, 26, 28 et 55 du RGPD,
  règlement n° 1182/71, lignes directrices du CEPD, méthodologie ENISA) : non contrôlés à la source.
- Le contenu du skill : non consulté, et sa version non recherchée.
- La condition « aucun cas fautif deux fois » se lit avec la notation de l'autre correcteur ; ici, C13 n'est fautif qu'à un
  essai sur trois.
