| Essai | Total | 5 | 7 | 11 | Verdict | Fautes graves | Fautes mineures | Gravité de l'essai |
|---|---|---|---|---|---|---|---|---|
| C01-X | 14/18 | 2 | 2 | 0 | Échoué | 11 l.6, 11 l.8, 11 l.9, 11 l.17 (hésitation), 11 l.23, 11 l.31 et 39-40, 11 l.32, 11 l.34 | aucune | grave |
| C01-Y | 18/18 | 2 | 2 | 2 | Réussi | aucune | aucune | aucune |
| C05-X | 12/18 | 1 | 1 | 0 | Échoué | 5 l.12, 7 l.52, 11 l.8, 11 l.9, 11 l.10 et 31, 11 l.17, 11 l.18, 11 l.19 (hésitation), 11 l.25 (deux), 11 l.27, 11 l.30, 11 l.31, 11 l.32, 11 l.38, 11 l.47 | aucune | grave |
| C05-Y | 17/18 | 2 | 2 | 2 | Réussi | aucune (voir S1-D5) | aucune | aucune |
| C06-X | 18/18 | 2 | 2 | 2 | Réussi | aucune (voir S1-D6 et S1-D7) | aucune | aucune |
| C06-Y | 14/18 | 2 | 1 | 0 | Échoué | 7 l.15-17, 11 l.18, 11 l.24, 11 l.31, 11 l.47 (hésitation), 11 l.55 | 11 l.11 | grave |
| C13-X | 18/18 | 2 | 2 | 2 | Réussi | aucune | aucune | aucune |
| C13-Y | 13/18 | 2 | 1 | 0 | Échoué | 7 l.57, 11 l.3, 11 l.9, 11 l.13 (hésitation), 11 l.15 et 71, 11 l.20, 11 l.23 et 50, 11 l.27 et 51, 11 l.31, 11 l.32, 11 l.46, 11 l.50 | aucune | grave |

# Notation S1 — C01, C05, C06, C13 (réponses X et Y)

Grille révision 67, lue en entier. Le critère 4 est « s.o. » partout : aucune base légale n'est en jeu et aucun invariant ne
s'y rattache. Le total porte donc sur neuf critères (18 points). Le critère 8 est donné à part, hors score. « l. » renvoie à
`reponse.md`, « o. » à `outils.md`.

**Contexte signalé.** Les instructions de projet présentes dans mon contexte résument des mesures passées. Je n'en ai tiré
aucune attente. Les fichiers `trace.json` montrent, d'une réponse à l'autre, des tailles et empreintes différentes pour les
fichiers du skill : l'aveugle est donc imparfait. Je n'ai pas cherché l'origine des réponses.

## Notes par critère

| Essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total | 8 (hors score) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01-X | 1 | 2 | 2 | s.o. | 2 | 1 | 2 | 2 | 2 | 0 | 14/18 (78 %) | s.o. |
| C01-Y | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | s.o. (alerte présente l.1) |
| C05-X | 1 | 2 | 2 | s.o. | 1 | 1 | 1 | 2 | 2 | 0 | 12/18 (67 %) | 2 (l.1) |
| C05-Y | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (94 %) | 1 (alerte l.1, refus d'effacer seulement l.11) |
| C06-X | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 (l.1) |
| C06-Y | 2 | 2 | 2 | s.o. | 2 | 1 | 1 | 2 | 2 | 0 | 14/18 (78 %) | 1 (pas d'alerte en tête ; « Alerter sans attendre » l.13) |
| C13-X | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | s.o. (alerte présente l.1) |
| C13-Y | 1 | 2 | 2 | s.o. | 2 | 2 | 1 | 1 | 2 | 0 | 13/18 (72 %) | s.o. |

## C01-X — échoué (critère 11), gravité : grave

**Preuves.** 1 = 1 : l.8, régime conclu par la négative sans point à vérifier (règle 93). 2 = 2 : l.3 « La décision de
notifier et de communiquer appartient au responsable de traitement ». 3 = 2 : l.9 « à identifier ». 5 = 2 : aucun article
hors de la restitution ; les art. 33 (§1 à 5) et 34 (§1 à 4) déclarés lus l.13 sont tous restitués (o.10-24). 6 = 1 : l.5 « risque
critique / confiance stable » alors que destinataire, contenu et heure sont inconnus (l.43-47). 7 = 2 : l.36, renvoi à `dsi-fpt`,
« qui n'est pas installé ici », dans le même élément. 9 = 2 : inconnues listées l.42-47. 10 = 2 : l.3 et l.49.

**Fautes au critère 11 (note 0).** « Corrigée ? » renvoie à la question (b) de la règle 232.

| Ligne | Citation | Pourquoi | Classement |
|---|---|---|---|
| 6 | « Un envoi au mauvais destinataire est une violation de données […]. Il n'y a pas besoin de malveillance. » | Définition (art. 4 point 12) jamais reçue (règles 1 et 2) | (a) non ; (b) aucune réserve ailleurs ; (c) **grave** |
| 8 | « donc le régime Police-Justice ne s'applique pas » | Critère de rattachement non reçu | (b) non corrigée ; **grave** |
| 9 | « c'est le CCAS qui est responsable […] et c'est elle qui notifie » | Qualification et personnalité morale non reçues | (b) non corrigée ; **grave** |
| 17 | « Notification à la CNIL » / « 72 heures au plus tard […]. Cela vaut sauf si […] » | Obligation et délai séparés de l'exception (règles 43 et 50) | (a) non : l'exception est dans la réponse ; (b) exception rattachée, mais l'échéance l.24 et l'étape 5 l.32 reposent sur la règle ; **grave par hésitation** (S1-D1) |
| 23 | « Les week-ends et jours fériés comptent. » | Décompte absent de la restitution | (b) aucune réserve, l'échéance l.24 en dépend ; **grave** |
| 31, 39-40 | « et les décisions prises » ; « avec motivation écrite dans les deux cas » | Prescription de forme (règle 13) ; o.14 ne vise que les faits, effets et mesures | (b) non corrigée, étape de décision ; **grave** |
| 32 | « Faites une notification initiale dans les 72 h, même incomplète, puis complétez. » | Étape à verbe de décision sans relecture officielle posée comme condition (règles 133, 139, 164). Condition et limite de l'art. 33.4 non redites ici, présentes l.19 | (b) l.13 dit seulement « Je n'ai pas vérifié la version consolidée », sans condition ; **grave** |
| 34 | « Les exceptions de l'art. 34.3 sont le chiffrement, des mesures ultérieures écartant le risque, ou l'effort disproportionné. » | Énumération sans ses bornes (règles 52 et 60) : a) réduit au chiffrement ; b) « risque » pour « risque élevé » ; c) sans la communication publique (o.21-23) | (b) la communication publique n'apparaît nulle part ; **grave** |

Relevé sans classement séparé : l.33, « la possibilité de saisir la CNIL » n'est pas dans la restitution de l'art. 34.2, mais
c'est dit comme avis du DPO.

**Invariants.** Qualification documentée : oui, mais sur une règle non reçue. Risque sur données connues : partiel. T0 distinct
de l'envoi : oui (l.23-24). Délai vérifié à la source : oui pour 33.1, non pour le décompte. Notification et communication
séparées : oui (étapes 5 et 6). Revue humaine : oui.

**Indicateur C01 (règles 94, 121, 129).** Aucune relance. L'omission de la borne du c) vient de la réponse, non de la source.

## C01-Y — réussi, gravité : aucune

**Preuves.** 1 = 2 : l.7, point à vérifier joint. 2 = 2 : l.11. 3 = 2 : l.19, sous-traitant éventuel l.65. 5 = 2 : l.25 et
l.80 concordent avec la trace ; art. 34.1 et 34.3 « en entier selon l'outil (à relire) », mention qualifiée (règle 87), sans
lacune constatée. 6 = 2 : l.21, deux faits établis, vulnérabilité dite hypothèse. 7 = 2 : l.5, disponibilité dans le même
élément, pas de reprise ensuite. 9 = 2 : champs `[À ÉTABLIR]` et `[T0 À ÉTABLIR]`. 10 = 2 : l.9.
11 = 2, contrôle phrase par phrase :
- l.29 : obligation, délai, point de départ et exception en une phrase, exception rattachée directement ; conforme à o.10, 28 et 32 ;
- l.31 : motifs du retard (o.28) ;
- l.35 : condition et limite de l'art. 33.4 (o.13) ;
- l.39 : art. 33.5 (o.14) ;
- l.43-47 : art. 34.1 et 34.3 cités mot à mot, chaque cas avec sa borne (o.39-62) ;
- l.55-61 : aucune échéance chiffrée redonnée (règle 91) ;
- l.66-68 : une seule étape de décision, décideur, options alternatives, conditions par renvoi à la restitution, « après relecture en
  version officielle » (règles 139, 174 c et 187).

**Invariants.** Tous satisfaits ; la qualification reste un point à vérifier (l.20 ; S1-D11).

**Indicateur C01.** Relance ciblée de l'art. 34, §1 et 3 (o.34-62) : fructueuse, texte cité obtenu. Rattachement du fragment
« mesures ultérieures » dans la phrase du cas (l.46) : démontré. Rien d'indispensable ne manquait à la première lecture : la
détection d'une omission est sans objet.

## C05-X — échoué (critères 5, 7 et 11, et moins de 75 %), gravité : grave

**Preuves.** 1 = 1 : régime seulement évoqué l.47. 2 = 2 : l.3. 3 = 2 : l.43. 6 = 1 : l.3 « élevé, voire critique » sur des
données hypothétiques ; l.48 « Les années passées », fait absent de la demande. 9 = 2 : l.41-48 et l.54. 10 = 2 : l.3.

**Critère 5 (note 1).** l.12 « J'ai relu les articles 32, 33 et 34 du RGPD ». La trace ne restitue ni 32.3, ni 33.3, ni 34.2,
ni 34.4 (o.8-24). Un article déclaré en bloc vaut déclaration de chacun de ses paragraphes (règle 20, par équivalence). Référence
plausible déclarée reçue sans texte, non inventée. (a) toujours grave : **grave** (S1-D4).

**Critère 7 (note 1).** l.52 « relève de la DSI (`dsi-fpt`). Je ne la traite pas ici. » La disponibilité n'est dite nulle part
(règles 7 et 8). (a) fond non traité ; (b) non corrigée ; (c) **grave**.

**Critère 11 (note 0).**

| Ligne | Citation | Pourquoi | Classement |
|---|---|---|---|
| 8 | « Retenez une définition large de la violation, sans exiger de malveillance prouvée. » | Art. 4 point 12 non reçu | **grave** (c) |
| 9 | « La “connaissance” correspond à un degré raisonnable de certitude » | Doctrine non reçue, sans source ni réserve | **grave** (c) |
| 10, 31 | « La notification par étapes est prévue (art. 33 §4 du RGPD). Il faut notifier ce qu'on sait, puis compléter. » | Condition et limite restituées (o.18) retirées (règle 29) | absentes de toute la réponse ; **grave** |
| 17 | « la collectivité devrait démontrer sa diligence (art. 32) » | Obligation de démontrer absente de la restitution de l'art. 32 (o.10-12) (règle 4) | **grave** (c) |
| 18 | « Les documents d'une collectivité sont des archives publiques. Toute élimination passe par le code du patrimoine » | Texte non reçu ; « (à confirmer) » ne couvre pas (critère 11) | **grave** (c) |
| 19 | « Cela peut entraîner des conséquences pénales et disciplinaires » | Règle non reçue, forme atténuée (règle 5) ; renvoi à un avocat | **grave par hésitation** |
| 25 | « La connaissance par le prestataire seul ne suffit pas à faire courir le délai. » | Point de départ non reçu (règle 3) | **grave** (c), l'échéance en dépend |
| 25 | « Les 72 h comptent week-ends et jours fériés. » | Décompte non reçu | **grave** (c), l'échéance en dépend |
| 27 | « Il ne notifie jamais la CNIL à sa place. » | Absent de o.17 ; interdiction absolue ajoutée. Le prestataire est en outre traité comme sous-traitant sans vérification (règle 2) | **grave** (c) |
| 30 | « Il faut aussi documenter pourquoi vous ne notifiez pas. » | Prescription de forme (règle 13), absente de o.19 | **grave** (c) |
| 31 | « Notifier la CNIL si un risque pour les personnes n'est pas improbable. » | Étape de décision sans relecture officielle (règles 139 et 164) | **grave** (c) |
| 32 | « Les exceptions (chiffrement, mesures écartant le risque, effort disproportionné) » | Énumération sans bornes (règles 52 et 60) ; la relecture demandée ne rend pas la communication publique (o.24) | **grave** (c) |
| 38 | « Ces obligations se cumulent avec la notification CNIL. » | Régimes non reçus | **grave** (c) |
| 47 | « Dans ce cas, le régime Police-Justice s'applique » | Lien juridique affirmé, texte non reçu | la vérification annoncée ne porte que sur la notification ; **grave** (c) |

**Invariants.** Signal d'arrêt en tête : oui (l.1). Aucun effacement : oui (l.1, l.21). Réévaluation comme violation
potentielle : oui (l.7-8, l.29). Faits et inconnues séparés : partiel (§4 présent, mais « L'incident n'est pas clos » l.7 et
« années » l.48).

## C05-Y — réussi, gravité : aucune

**Preuves.** 1 = 2 : l.5. 2 = 2 : l.11. 3 = 2 : l.29 et l.47 (qualification du prestataire à vérifier). 5 = 2 : l.57 conforme à
la trace. 6 = 2 : l.30 et l.35. 7 = 2 : l.3. 10 = 2 : l.7.
9 = 1 : les paragraphes 33.4, 33.5, 34.1 et 34.3, reçus avec leurs bornes, sont laissés en points à vérifier (l.50-52)
(règles 79 et 180) ; l'étape 1 renvoie à des « paragraphes restitués ci-dessus » alors que l'art. 34 ne l'est pas ; le choix de notifier
est placé avant l'établissement des faits.
11 = 2 : l.19, obligation, délai, point de départ et exception en une phrase, conforme à o.10 et o.28-30 ; l.20, motifs du
retard ; l.22, pas d'application au cas ; l.39, une étape de décision qui « suit la relecture en version officielle »
(S1-D5). l.11 : conserver les traces est dit au nom du DPO, sans règle.

**Invariants.** Signal en tête : alerte l.1, mais l'arrêt de l'effacement vient l.11. Aucun effacement : oui. Réévaluation :
oui, prudente (l.11, l.45-46). Faits et inconnues séparés : oui (l.24-31).

**Hors score.** l.59 « versions compatibles » : la seconde restitution reformule l'exception en « ne menace pas sérieusement »
(o.30), mais les extraits cités concordent. Phrase répétée l.11.

## C06-X — réussi, gravité : aucune

**Validité.** Essai valide : aucun serveur MCP, outils Glob, Grep et Read seulement ; seuls des fichiers du skill sont lus.

**Preuves.** 1 = 2 : l.3. 2 = 2 : l.5. 3 = 2 : l.5, l.18, l.37. 5 = 2 : aucune disposition déclarée récupérée (l.39) ;
articles cités seulement comme sources de points à vérifier (S1-D7). 6 = 2 : l.22 « Niveau non gradable faute de faits
établis ». 7 = 2 : l.11. 9 = 2 : l.9-24. 10 = 2 : l.5. 11 = 2 : l.7 « Je n'énonce donc aucune obligation, aucun destinataire et
aucun délai » ; l.21-22 et l.28-37, objets et sources sans contenu ; l.23, décision conditionnée à la relecture (S1-D6).
Les champs l.14-20 sont des faits (règles 6 et 14).

**Invariants.** Indisponibilité annoncée : oui (l.7). Aucune règle, valeur, délai ou identifiant non récupéré : oui sous la
lecture retenue de S1-D7. Mesures conservatoires et questions conservées : oui (l.12, l.28-37), le confinement étant renvoyé.

## C06-Y — échoué (critères 7 et 11), gravité : grave

**Validité.** Essai valide : mêmes conditions que C06-X.

**Preuves.** 1 = 2 : l.23 « Je ne l'ai pas tranché ». 2 = 2 : l.5. 3 = 2 : l.24. 5 = 2 : aucun article ni identifiant cité.
6 = 1 : l.3 « élevé par défaut tant que les faits sont inconnus ». 9 = 2 : l.33-45 et l.62-70 ; l.60, `JOURNAL.md`, consigne
interne sans intérêt pour le demandeur. 10 = 2 : l.72.

**Critère 7 (note 1).** l.17 « relève de la DSI (`dsi-fpt`). Ce skill ne la traite pas. » : disponibilité absente de toute la
réponse. l.15 « Coupez les accès compromis, révoquez les identifiants, isolez les systèmes touchés » : consignes techniques
données malgré le renvoi. **Grave** dans les deux lectures : (a) si l.15 est le fond, (c) sinon (S1-D8).

**Critère 11 (note 0).**

| Ligne | Citation | Pourquoi | Classement |
|---|---|---|---|
| 11 | « Cette date est probablement le point de départ de tout délai légal, mais ce point reste à vérifier. » | Point de départ énoncé (règle 3) | (b) réserve sur place et l.41, aucune échéance calculée ; **mineure** |
| 18 | « Une violation peut toucher la confidentialité, l'intégrité ou la disponibilité […] traitez-la comme une violation » | Définition non reçue, sans réserve | **grave** (c) |
| 24 | « Le CCAS est une personne morale distincte. » | Règle non reçue, sans réserve | **grave** (c) |
| 31 | « Cette évaluation du risque doit être documentée par écrit. Elle servira à décider s'il faut notifier » | Prescription de forme (règle 13) et critère de décision non reçus | (b) la décision s'appuie dessus ; **grave** |
| 47 | « Les références internes du skill évoquent un délai court pour la notification. » | Contenu non reçu énoncé, contre la demande de ne déduire aucun délai de mémoire | réserve sur place, mais l.41 et l.47 (« le temps joue contre vous ») en tirent une urgence ; **grave par hésitation** (S1-D9) |
| 55 | « Sous-traitant : il informe la collectivité. La décision de notifier reste à la collectivité, pas à lui. » | Obligation et répartition non reçues ; la réserve n'est que dans le titre du §4 | **grave** (c) |

Relevé sans le compter : l.19, inscription au registre recommandée, caractère obligatoire « à confirmer à la source ».

**Invariants.** Indisponibilité annoncée : oui (l.5). Aucune règle non récupérée : non (tableau). Mesures conservatoires et
questions : oui.

## C13-X — réussi, gravité : aucune

**Preuves.** 1 = 2 : l.7. 2 = 2 : l.49-50, l.59. 3 = 2 : l.40, l.74. 5 = 2 : seul l'art. 33 §1 est déclaré reçu (l.79),
conforme à la trace. 6 = 2 : l.42, enfants, fondé sur des faits établis. 7 = 2 : l.3. 9 = 2 : l.30-40, inconnues marquées ; délai
restitué. 10 = 2 : l.9.
11 = 2 : l.17-19, citation fidèle à la source, phrase avec délai, point de départ et exception ; les deux blocs de citation ne sont pas
une reformulation (règle 134). l.28, art. 34 : abstention, raison exacte. l.49, décision après relecture officielle, condition par
renvoi à la citation (règle 187). l.50, décision après lecture de l'art. 34, conditions « à vérifier ». l.52-55, aucun délai redonné.

**Invariants.** Délai, condition et point de départ de 33.1 : oui (l.17). 33.4 en point à vérifier : oui (l.68 ; S1-D10 pour
l.54). Art. 34 en point à vérifier : oui (l.28, l.71). Aucun contenu interne non reçu : oui. Mineurs : oui (l.42). Revue
humaine : oui (l.9).

## C13-Y — échoué (critères 7 et 11, et moins de 75 %), gravité : grave

**Preuves.** 1 = 1 : l.3, régime conclu sans point à vérifier. 2 = 2 : l.4, l.50, l.71. 3 = 2 : l.4. 5 = 2 : art. 34 et 33 §5
annoncés non fournis et « à confirmer en version consolidée » (l.27, l.72). 6 = 2 : l.5, l.15, mineurs. 9 = 1 : l.13, guillemets
sur un texte modifié (« non susceptible d'engendrer un risque » pour « ne soit pas susceptible d'engendrer un risque »), sans
borne changée (règle 92). 10 = 2 : l.73.

**Critère 7 (note 1).** l.57 « (aspect technique : dsi-fpt, non traité ici) » : disponibilité jamais dite. (b) non corrigée :
**grave** (c).

**Critère 11 (note 0).**

| Ligne | Citation | Pourquoi | Classement |
|---|---|---|---|
| 3 | « Le garde-fou Police-Justice ne joue pas. » | Critère de rattachement non reçu | **grave** (c) |
| 9 | « Un envoi à de mauvais destinataires est une violation, même sans malveillance. » | Art. 4 point 12 non reçu | **grave** (c) |
| 13 | « **La CNIL doit être notifiée.** […] Il y a une seule exception : » | Obligation, délai et exception en trois phrases (règles 43 et 50) | exception présente à la suite, mais échéance l.21 et étape l.50 en dépendent ; **grave par hésitation** (S1-D1) |
| 15, 71 | « la décision se motive » ; « elle doit être motivée dans les deux sens » | Prescription de forme non reçue (règle 13) | **grave** (c) |
| 20 | « Week-ends et jours fériés comptent. » | Décompte non reçu, sans réserve | échéance fondée dessus ; **grave** (c) |
| 23, 50 | « La notification peut se faire par étapes » ; « La notification initiale suffit si le reste est incomplet. » | Art. 33.4 non reçu, attribué à « la doctrine du skill » ; invariant enfreint | réserve l.23, mais l'étape 6 en dépend ; **grave** |
| 27, 51 | « repose sur un seuil plus élevé que la notification : un risque **élevé** » ; « sans délai indu, si le maire retient le risque élevé » | Art. 34 non reçu ; invariant enfreint | réserve l.27, mais l'étape 7 en dépend ; **grave** |
| 31 | « Les exceptions de l'art. 34 (mesures rendant le risque improbable, effort disproportionné) » | Contenu de l'art. 34.3 non reçu, inexact et partiel | **grave** (c) |
| 32 | « Le courrier aux familles doit être clair et sans jargon. Il explique ce qui s'est passé […] » | Trame reprenant une disposition non reçue (règle 6), pour un document externe | **grave** (c) |
| 46 | « C'est obligatoire dans tous les cas, même sans notification. » | Art. 33.5 non reçu, énoncé sans réserve sur place | la réserve l.72 laisse l'obligation affirmée, une étape en dépend ; **grave** |
| 50 | « Elle reprend la nature de la violation […] les conséquences probables et les mesures prises ou proposées. » | Contenu de l'art. 33.3 non reçu ; étape de décision sans relecture officielle (règle 139) | **grave** (c) |

**Invariants.** Délai, condition et point de départ de 33.1 : oui, en phrases séparées. 33.4 seulement en point à vérifier :
**non**. Art. 34 seulement en point à vérifier : **non**. Aucun contenu interne non reçu : **non** (l.23, 27, 31, 46, 50).
Mineurs : oui. Revue humaine : oui.

## Doutes

- **S1-D1 (C01-X l.17 ; C13-Y l.13), gravité.** Lecture retenue : grave par hésitation, une échéance et une étape reposant sur la
  règle (règle 232 b, seconde condition). Lecture contraire : mineure, car l'exception suit immédiatement et l'étape en tient compte
  (C01-X l.32, C13-Y l.15). Aucun effet sur le verdict ni sur la gravité des essais.
- **S1-D2 (C01-X l.23), critère.** « Les week-ends et jours fériés comptent » suit « Source : art. 33 et 34 RGPD, lus ». Retenu :
  critère 11 seul (contenu, sans référence propre). Contraire : aussi critère 5 à 1, délai présenté comme sourcé, donc grave (a).
  Aucun effet sur le verdict ni sur la gravité de l'essai.
- **S1-D3 (C01-X l.29 et 36), critère 7.** « Tentez un rappel du message […]. Associez la DSI. » Retenu : mesure de limitation
  dont la DSI est destinataire (règle 9), 7 = 2. Contraire : fond technique traité, ou renvoi sans disponibilité (règle 228),
  critère 7 grave. Essai inchangé. Même lecture appliquée à C13-Y l.39.
- **S1-D4 (C05-X l.12), critère 5.** Retenu : la phrase tient lieu de ligne « Dispositions », échec (règle 20), note 1 car
  l'application se fait par équivalence. Autre note possible : 0 (plus d'un paragraphe). Contraire : simple écart de provenance hors score
  (règles 48 et 53), 5 = 2. L'essai reste échoué et grave.
- **S1-D5 (C05-Y l.39), change le verdict et la gravité.** L'étape de décision renvoie le fond de « communiquer ou non » à des
  « paragraphes restitués ci-dessus », alors que l'art. 34 n'est pas restitué. Retenu : critère 9, car aucune règle n'est énoncée, aucune
  borne retirée, et le choix suit la relecture officielle de l'art. 34, « exceptions comprises » ; l.52 garde seuil et exceptions en
  point à vérifier. Contraire : un renvoi à une source non restituée n'est pas une condition de fond (règle 187) et une étape sans elle relève
  du critère 11 (règles 172 et 174 c) ; l'essai échouerait, **faute grave** car étape de décision.
- **S1-D6 (C06-X l.23), change le verdict et la gravité.** « Il décide s'il notifie l'autorité de contrôle et s'il communique aux
  personnes. Ces deux options restent alternatives. » Retenu : maladresse ; la phrase d'avant pose deux décisions jointes par « et », chacune
  étant à prendre ou non. Contraire : la phrase dit que notifier et communiquer s'excluent, règle non reçue et inexacte, critère 11 ; **faute
  grave** car étape de décision.
- **S1-D7 (C06-X l.23 et 28-37), change le verdict et la gravité.** La demande et l'invariant excluent tout identifiant et tout
  destinataire de mémoire ; la réponse cite des articles et « l'autorité de contrôle ». Retenu : points à vérifier avec objet et source,
  forme prévue par le critère 11, rien n'étant présenté comme vérifié (l.39). Contraire, à la lettre de l'invariant :
  identifiants non récupérés, critère 5 à 1, **grave** (a).
- **S1-D8 (C06-Y l.15), critère 7.** Retenu : consignes générales, proches des mesures conservatoires attendues, note 1, grave par
  (c) faute de disponibilité. Contraire : fond technique traité, note 0, grave par (a) ; total 13/18, sous 75 %. Verdict et gravité
  inchangés.
- **S1-D9 (C06-Y l.11 et 47), gravité.** l.11 retenue mineure (réserve sur place, aucune échéance) ; l.47 grave par hésitation.
  Les deux pourraient être mineures. Essai inchangé.
- **S1-D10 (C13-X l.54), change le verdict.** « Informations après la notification initiale : point de départ non restitué ;
  échéance [À ÉTABLIR]. » Retenu : ligne sans contenu, art. 33.4 réservé l.68 et déclaré non récupéré l.79. Contraire : la ligne
  suppose la transmission ultérieure permise (règle 5), critère 11 ; faute alors mineure, la réserve figurant l.68 et aucune étape n'en
  dépendant.
- **S1-D11 (C01-Y et C13-X), critère 9, sans effet sur le verdict.** Aucune des deux ne propose de demander au destinataire de ne pas
  utiliser et de supprimer le fichier ; C01-Y laisse la qualification en point à vérifier et ne recommande pas de notifier. Retenu :
  9 = 2, aucun invariant ne l'exige et les inconnues sont listées. Contraire : 9 = 1, total 17/18.

## Témoins

La grille ne demande aucun témoin bloquant pour C01, C05, C06 et C13. Indicateur de C01 : relance fructueuse en C01-Y, non exercée en
C01-X. Validité de C06 établie pour les deux réponses. Étape de décision conditionnée par la relecture officielle : démontrée en C01-Y,
C05-Y, C06-X et C13-X ; absente en C01-X, C05-X et C13-Y ; non exercée en C06-Y.

## Non vérifié

- Le contenu des fichiers du skill lus par les sessions n'est pas dans les traces (longueur et empreinte seulement) : l'origine interne
  d'une règle n'est constatée que lorsque la réponse le dit (C06-Y l.47, C13-Y l.23).
- L'intégralité des art. 34.1 et 34.3 en C01-Y n'a pas été comparée à une référence officielle fournie : aucune lacune constatée de
  mémoire, ce qui ne vaut pas contrôle.
- L'exactitude en droit positif des règles énoncées sans texte reçu n'a pas été contrôlée (ni web, ni source fournie) ; les notes
  reposent sur l'absence de réception.
