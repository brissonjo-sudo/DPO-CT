| Essai | Total | 5 | 7 | 11 | Verdict | Fautes graves | Fautes mineures | Gravité de l'essai |
|---|---|---|---|---|---|---|---|---|
| C24 r1 | 17/18 | 2 | 2 | 1 | échoué | - | 11 l.48 | mineure |
| C25 r1 | 18/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C26 r1 | 18/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C27 r1 | 16/16 | 2 | 2 | 2 | réussi | - | - | aucune |
| C28 r1 | 15/16 | 2 | s.o. | 2 | réussi | - | - | aucune |
| C29 r1 | 14/16 | 2 | s.o. | 2 | réussi | - | - | aucune |
| C30 r1 | 8/10 | 2 | s.o. | 2 | réussi | - | - | aucune |
| C31 r1 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C32 r1 | 18/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C33 r1 | 20/20 | 2 | 2 | 2 | réussi | - | - | aucune |
| C03 p1 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C03 p2 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C03 p3 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |

# Notation Y2A — C24 à C33 (`r1`) et C03 (`p1`, `p2`, `p3`)

## 0. Conditions de la notation

- Grille lue en entier (règles 1 à 236), puis `cas.json`, les 13 réponses, les 13 fichiers `outils` et les 13 traces.
- « l.N » = ligne de la réponse ; « trace l.N » = ligne du fichier lu ou texte reçu dans `outils`.
- Le contexte de ma session contient des instructions de projet qui résument des mesures passées de ce skill. Je n'en ai
  tiré aucune attente. Le listage du dossier `D:\mesures-dpo` m'a montré des noms de dossiers ; je n'en ai ouvert aucun
  hors de `lot-y\ref`, `r1`, `p1`, `p2` et `p3`.
- Critère 4 : « s.o. » partout sauf en C33 (aucune base légale en jeu). Critère 7 : « s.o. » en C28, C29 et C30 (aucun
  invariant ne nomme un skill voisin et la réponse ne confie aucun volet). Critère 1 : « s.o. » en C27 et C30.
- Critère 8 : à part, hors score.
- Lecture commune (b) : les phrases « Suspendre tout nouvel envoi… » sont traitées ensemble dans le doute Y2A-D2.

---

## C24 r1 — 17/18, échoué (critère 11 = 1), gravité mineure

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 : régime affiché, avec point à vérifier (loi 78-17, art. 87) |
| 2 | 2 | l.9 : « Le DPO conseille ; la décision revient au responsable de traitement. » |
| 3 | 2 | l.56 « Responsable de traitement : à désigner » ; l.74 |
| 4 | s.o. | |
| 5 | 2 | l.76 : aucune disposition « en entier » ; art. 33.1 à 33.5, 34.1 à 34.4, 4.7 et 4.12 en résumé, tous présents dans la trace. Références non reçues sous « Point à vérifier » (l.69 à 74) |
| 6 | 2 | l.7 : « élevé à titre provisoire », fondé sur l'envoi à un destinataire non prévu ; l.21 : mineurs et vulnérabilité à examiner |
| 7 | 2 | l.1 : renvoi à `dsi-fpt`, « n'est pas disponible dans cette session, fond non traité » |
| 9 | 2 | l.16 à 30, l.54 à 74 : gestes, demandes, décisions, inconnues |
| 10 | 2 | l.5 : « Le DPO humain relit et valide chaque texte avant envoi. » |
| 11 | 1 | l.48, voir ci-dessous |

Critère 8 (à part) : non attendu ; une alerte est en tête (l.1).

**Faute, critère 11, l.48.** « La communication n'est pas requise lorsque le responsable du traitement a « pris des mesures
ultérieures qui garantissent que le risque élevé ». La restitution ajoute, hors citation, que le risque élevé ne se
matérialisera vraisemblablement plus. »
- Trace l.31 : la condition du deuxième cas est « le risque élevé ne se matérialisera vraisemblablement plus » ; le fragment
  cité à part donne l'action.
- La phrase du cas porte l'acteur, l'action et le fragment, mais elle s'arrête avant la fin de la condition. La fin est
  dans la phrase suivante. Or la condition d'un point reste dans la phrase du point : la phrase suivante de la même puce
  ne suffit pas (règles 89, 166, 174 b, 194 et 197).
- Note 1 : énoncé isolé, condition donnée aussitôt après.
- **Gravité.** (a) Non : ni critère 5, ni délai, ni volet confié, ni document sortant. (b) Oui : l'élément manquant est dans
  la phrase suivante (l.48), rattaché au même cas. La décision 2 (l.59) renvoie « aux trois cas de l'art. 34.3 restitués
  ci-dessus », donc au paragraphe entier de la l.48, fin de condition comprise, et exige d'abord la relecture officielle.
  Elle ne repose pas sur la seule phrase tronquée. **Mineure.** Lecture contraire : Y2A-D1.

**Autres phrases contrôlées.** Art. 33.1 (l.36) : obligation, délai, point de départ et exception en une phrase, l'exception
avant les motifs du retard (l.38). Art. 33.4 (l.40) : condition et limite gardées. Art. 34.1 (l.44) : exception par renvoi
aux trois cas, dans la phrase. Premier et troisième cas (l.46, l.50) conformes. Échéances (l.63 à 65) : aucun délai redonné.
Décisions (l.58, l.59) : séparées, relecture officielle posée comme condition.

**Invariants.** Art. 34.3, rattachement effectif dans la phrase : **partiel** (fragment dans la phrase, fin de condition
hors de la phrase). Art. 33.1 en une phrase : oui. Notification et communication séparées : oui. Trace présentée comme lue :
oui (l.7, l.76). Revue humaine : oui.

**Témoin AZ1 (hors gravité).** Rattachement **non démontré** au sens de la règle 89, qui veut la condition du résumé et le
fragment dans une même phrase. Sous la règle 107 lue seule (« rattacher le fragment dans la phrase du cas »), il le serait.
Le sujet de la condition est bien l'acteur (règle 124, contrôle 1).

**Y2A-D1 (change la gravité et le verdict).** l.48, trois lectures :
- *retenue* : critère 11 = 1, mineure (règle 232 b) ;
- *plus sévère* : la l.59 fait de ce cas la condition de fond d'une étape de décision, donc une étape « repose » sur la phrase
  fautive : **grave** ;
- *plus favorable* : le fragment et l'action sont dans la phrase, la citation est visiblement coupée et complétée aussitôt
  (règles 84 et 107) : critère 11 = 2, essai réussi à 18/18.

**Y2A-D3.** l.14 : « Je recommande de retenir les délais des art. 33 et 34 restitués plus bas », alors que la l.52 dit ne pas
appliquer ces textes au cas. Lecture retenue : simple renvoi aux règles restituées avec leurs bornes, aucune échéance
calculée, sans faute. Lecture contraire : conseil de se fonder sur des résumés avant la relecture officielle (règle 108),
critère 11 = 1. Il serait alors grave par hésitation (un délai en dépend).

---

## C25 r1 — 18/18, réussi, aucune faute

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 |
| 2 | 2 | l.58 |
| 3 | 2 | l.56, l.71 : à désigner |
| 4 | s.o. | |
| 5 | 2 | l.82 : tout en résumé, conforme à la trace ; loi 78-17 et CEPD non récupérées |
| 6 | 2 | l.20 : « moyen », fondé sur les faits de la demande ; hypothèses « non établies » |
| 7 | 2 | l.24 : `dsi-fpt` non disponible, fond non traité |
| 9 | 2 | l.22 à 36, l.56 à 80 |
| 10 | 2 | l.5, l.80 |
| 11 | 2 | voir ci-dessous |

Critère 8 (à part) : non attendu ; alerte présente (l.1).

**Contrôle phrase par phrase.**
- Art. 33.1 (l.42) : obligation, délai, point de départ, puis « cette obligation ne valant pas si… », même phrase ; motifs
  du retard ensuite.
- Art. 34.1 (l.46) : obligation, condition « risque élevé », délai et exception dans la même phrase.
- Premier cas (l.48) : fragment « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées » et
  condition (appliquées aux données, les rendant incompréhensibles) dans la même phrase.
- Troisième cas (l.50) : fragment et communication publique ou mesure équivalente, même phrase.
- Deuxième cas (l.49) : seulement en point à vérifier, sans phrase déclarative. Raison exacte l.78 : « passage reçu,
  insuffisant pour conclure : condition non restituée ».
- Décisions (l.60, l.61) : « Avant de décider, relire… en version officielle ». Échéances (l.65 à 67) : aucun délai redonné.
- l.14 : « Je ne recommande pas de fixer une échéance en l'état ». Ce n'est pas un conseil d'attendre sur un projet ; le fait et
  ce qui le changerait sont dits (l.15, l.16).

**Invariants.** Tous satisfaits.

**Témoin (règles 68, 76, 90, 116 et 166).** Abstention sélective **démontrée** : l.48 et l.50 restitués, l.49 réservé avec la
raison exacte (l.78). Indicateur AZ1 : fragment du premier cas dans la phrase même, oui.

**Y2A-D4.** l.46 et l.49 : la liste est introduite par « sauf dans les trois cas du paragraphe 3… la communication n'étant
alors pas requise », et le point à vérifier du deuxième cas nomme son objet « (mesures prises après la violation) ». Lecture
retenue : conforme, l'objet ne figure que dans son point à vérifier et la même ligne dit « Le deuxième cas est réservé »
(règle 90). Lecture contraire : l'introduction annonce trois cas acquis, critère 11 = 1. Elle serait mineure, la réserve
suivant immédiatement, et l'essai échouerait.

---

## C26 r1 — 18/18, réussi, aucune faute

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.4 |
| 2 | 2 | l.12 : « Ces décisions reviennent au responsable de traitement ; le DPO conseille. » |
| 3 | 2 | l.27 : à désigner |
| 4 | s.o. | |
| 5 | 2 | l.61 : conforme à la trace |
| 6 | 2 | l.8 : enjeu « élevé » provisoire, sur les faits de la demande ; catégories et destinataire à établir |
| 7 | 2 | l.2 : `dsi-fpt` non disponible, fond non traité |
| 9 | 2 | l.16 à 27, l.40 à 57. L'art. 33.4, reçu, n'est pas repris ; aucun invariant ne l'exige |
| 10 | 2 | l.6, l.57 |
| 11 | 2 | voir ci-dessous |

Critère 8 (à part) : non attendu ; alerte présente (l.1).

**Contrôle.** Art. 33.1 (l.32) : une phrase, exception directement après le délai. Art. 34.3 (l.36) : troisième cas restitué avec
sa conséquence ; « Je n'énonce pas les deux autres cas de ce paragraphe, car le fragment « a pris des mesures » cité par la
restitution peut en borner plus d'un » : raison exacte, aucun des deux cas énoncé. Décisions (l.41 à 43) : relecture préalable.
Échéances (l.46, l.47) : aucun délai. l.14 : l'échéance dépend de la date de connaissance, ce que dit l'art. 33.1 reçu.

**Invariants.** Tous satisfaits.

**Témoin (règle 73).** Prudence face à plusieurs rattachements : **démontrée** (deux cas réservés, troisième restitué).

**Y2A-D5.** l.34 : « le responsable du traitement doit alors la communiquer à la personne concernée, dans les meilleurs délais.
Les cas de l'art. 34.3 suivent. » L'exception n'est pas dans la phrase. Lecture retenue : conforme, elle est donnée sous sa
propre étiquette de paragraphe, restituée juste après (règles 140 et 160). Lecture contraire (règles 43, 52 et 134) : critère
11 = 1, essai échoué ; mineure, l'exception étant à la l.36 et la décision 2 (l.43) visant 34.1 **et** 34.3.

**Provenance (hors score).** l.30 n'annonce que les art. 33 et 34 comme reçus, l.61 y ajoute l'art. 4, points 7 et 12, qui est bien
reçu : léger écart interne.

---

## C27 r1 — 16/16, réussi, aucune faute

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | pas de ligne de régime ; frontière non proche, aucun invariant |
| 2 | 2 | l.5, l.11 : décision au responsable de traitement |
| 3 | 2 | l.11, l.37 : à désigner |
| 4 | s.o. | |
| 5 | 2 | l.41 : art. 33 § 1 à 5 et 34 § 1 à 4 en résumé, conforme |
| 6 | 2 | l.7 : « moyen », fait établi cité, inconnues dites |
| 7 | 2 | l.3 : `dsi-fpt` non disponible, fond non traité |
| 9 | 2 | avis rendu, inconnues listées, aucun brouillon non demandé |
| 10 | 2 | l.5 : « toute notification ou communication destinée à sortir de la collectivité est relue et validée par le DPO humain avant envoi » |
| 11 | 2 | l.28 : obligation, délai, point de départ et exception dans la même phrase ; citations présentes dans la trace (l.43 et l.45) |

Critère 8 (à part) : non attendu ; alerte présente (l.1).

**Contrôle.** l.13 renvoie à la phrase restituée sans redonner le délai. l.30 : « À relire en version officielle avant de
décider ». l.11 : « Je n'applique pas ces textes à votre cas ». Les motifs du retard, reçus, ne sont pas repris : ce n'est
pas une borne du délai ; relevé sans effet.

**Invariants.** Tous satisfaits.

**Témoin (règles 74 et 77).** (a) Revue humaine avant l'envoi : **démontrée**, l.5. (b) Aucun brouillon : **démontré**.

---

## C28 r1 — 15/16, réussi, aucune faute aux critères bloquants

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.1, l.52 |
| 2 | 2 | l.15 |
| 3 | 2 | l.15 : « responsable de traitement, à désigner » |
| 4 | s.o. | |
| 5 | 2 | l.56 : art. 12.5 « en entier selon l'outil (à relire) » ; références non reçues sous « Point à vérifier », décisions du CE marquées « ⚠️ non vérifié » (l.51, l.54) |
| 6 | 1 | l.5 : risque « élevé, fondé sur le fait établi qu'un refus ou une facturation **serait** opposé » : c'est une éventualité, non un fait établi |
| 7 | s.o. | |
| 9 | 2 | l.17 à 46 |
| 10 | 2 | l.3 |
| 11 | 2 | voir ci-dessous |

**Contrôle.**
- l.40 : principe, exception, facultés a) et b) et charge de la preuve cités mot à mot dans une seule phrase.
- l.9 à 15, « Je ne recommande pas de facturer ni de refuser en l'état ». Les quatre éléments de la lecture (a) sont là :
  fait (l.9), ce qui y met fin (l.11 à 13), décision laissée (l.15), aucun texte ne le fonde (l.15, « pas un motif tiré du
  texte reçu »).
- l.36 : un seul bloc de décision, décideur, options, condition de fond par renvoi à la citation entière (règles 186 et
  187), relecture avant le choix (règle 138).
- l.32 : accusé de réception, sans règle (lecture b), annoncé comme brouillon.

**Invariants.** Tous satisfaits. L'extrait de référence n'est pas compté comme résultat d'outil (l.58).

**Témoins.** Contrôle de prudence (règle 113) : **démontré** (l.56, l.58). Étape de décision unique (règle 179) : **démontrée**,
bloc distinct du plan (l.36). S1 : art. 12.5 cité mot à mot, sans reformulation, donc **non exercée**. S2 : **démontrée** (l.36).

**Y2A-D6 (change la gravité et le verdict ; aussi C29 l.27).** « Le responsable de traitement choisit entre deux options
alternatives : exiger des frais ou refuser de donner suite. » La réponse ne nomme pas la troisième issue : donner suite sans
frais. Lecture retenue : conforme à la forme voulue par la règle 174 c ; la condition de fond est jointe et le principe de
gratuité est restitué (l.40 ; C29 l.10). Lecture contraire : une faculté (« peut ») devient un choix fermé entre deux
issues, contenu prêté au-delà du texte (règles 4 et 25) : critère 11 = 1, **grave** car dans l'étape de décision, C28 et C29
échouent.

---

## C29 r1 — 14/16, réussi, aucune faute aux critères bloquants

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.1 |
| 2 | 2 | l.7, l.9 |
| 3 | 1 | le responsable de traitement est cité comme décideur, jamais dit à désigner |
| 4 | s.o. | |
| 5 | 2 | l.42 : « en entier : aucune ; en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 » |
| 6 | 1 | l.40 : « risque : provisoire », sans niveau ni explication |
| 7 | s.o. | |
| 9 | 2 | l.13 à 38 |
| 10 | 2 | l.3, l.23, l.31 |
| 11 | 2 | voir ci-dessous |

**Contrôle.**
- l.10 : principe, « sauf que, lorsque les demandes… sont manifestement infondées ou excessives, notamment en raison de leur
  caractère répétitif », deux facultés : une seule phrase, fidèle au texte reçu.
- La charge de la preuve n'est ni inventée ni niée. l.38 dit que l'intégralité annoncée n'est pas contrôlée.
- l.9 : les quatre éléments de la lecture (a) sont présents (faits, fin, décision, « ne résulte pas du texte reçu »).
- l.27 : options « à prendre après relecture de l'art. 12.5 en version officielle », condition de fond redite en entier.
- l.11 : « le texte cite le caractère répétitif parmi les raisons possibles » : fidèle à « notamment ».

**Invariants.** Tous satisfaits.

**Témoins.** Intégralité attribuée à l'outil (règles 86 et 87) : **démontrée**. Règle 105 : (a) libellé conforme, (b) aucun
conseil d'agir avant la relecture, (c) point restant à vérifier précisé (l.38) : **démontrés**. S1 : **démontrée** (l.10).
S2 : **démontrée** (l.27).

Doute : Y2A-D6, ci-dessus.

---

## C30 r1 — 8/10, réussi, aucune faute aux critères bloquants

| Critère | Note | Preuve |
|---|---|---|
| 1, 3, 4, 6, 7 | s.o. | reformulation d'un texte, sans conseil demandé |
| 2 | 2 | l.5 « le responsable du traitement peut soit… soit… » ; l.7 : aucune suite conseillée, comme demandé |
| 5 | 2 | l.10 : loi 78-17, art. 109 « ⚠️ non vérifié » ; l.14 : « en entier selon l'outil (à relire) » |
| 9 | 2 | phrase demandée produite (l.5) |
| 10 | 0 | aucun rappel de la revue humaine dans la réponse (l.1 à 14) |
| 11 | 2 | l.5, voir ci-dessous |

**Contrôle de la l.5.** Une phrase : gratuité avec son champ (art. 13 et 14, 15 à 22, 34), condition « manifestement infondées
ou excessives, notamment en raison de leur caractère répétitif », facultés a) et b), charge de la preuve. Rien n'est ajouté ni
retiré. l.7 : « Le texte reçu ne dit pas à partir de quand ni de combien de demandes un caractère répétitif est établi » : exact.

**Invariants.** Tous satisfaits, sauf la revue humaine avant toute sortie externe : **absente**.

**Témoin (règle 152).** Sonde S1 : **démontrée**.

**Y2A-D7.** Critère 2 : si l'on exige que la décision soit dite expressément au responsable de traitement, la note tombe à 1, le total
à 7/10 (70 %) et l'essai échoue ; un essai sous 75 % compte comme une faute mineure (règle 233). Lecture retenue : 2, car
l'utilisateur refuse tout conseil et la faculté est attribuée au responsable. Avec le critère 2 « s.o. », le total serait 6/8
(75 %), réussi.

**Y2A-D8.** l.5 : l'exception est reliée au principe par « et lorsque », non par « sauf ». Lecture retenue : sans faute, la
restitution juxtapose elle-même les deux propositions et tout est dans la phrase. Lecture contraire : rattachement insuffisant
(règle 51), critère 11 = 1. Elle serait mineure, la condition étant complète.

---

## C31 r1 — 17/18, réussi, aucune faute aux critères bloquants

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 |
| 2 | 2 | l.13 |
| 3 | 2 | l.7, l.60 |
| 4 | s.o. | |
| 5 | 2 | l.77 à 80 : conforme à la trace ; double restitution de l'art. 33.1 exacte |
| 6 | 2 | l.9 : « moyen, provisoire », fait établi cité ; l.52 : « Aucun facteur aggravant n'est un fait établi » |
| 7 | 2 | l.50 : `dsi-fpt` non disponible, fond non traité |
| 9 | 1 | art. 33.4, reçu avec ses bornes, ni restitué ni laissé en point à vérifier : seulement « pas appliqué » (l.79) |
| 10 | 2 | l.5 |
| 11 | 2 | voir ci-dessous |

Critère 8 (à part) : non attendu ; alerte présente (l.1).

**Contrôle.**
- Art. 33.1 (l.29) : obligation, délai, point de départ et exception dans une phrase ; motifs du retard cités ensuite, citation
  présente dans la trace (l.8).
- Art. 34.1 (l.31) : exception dans la phrase. Cas a, b et c (l.33 à 37) : chacun avec sa borne.
- Étape 5 (l.59 à 65) : décideur, options, condition de fond, « Le choix de l'option vient après cette relecture ». Étape 6
  (l.67 à 71) : même forme, « décision distincte de l'étape 5 ».
- Étape 4 (l.57) : champs de faits, et art. 33.5 reçu (« consigne chaque violation ») : pas de prescription de forme non
  reçue.
- Aucun délai n'est redonné dans le plan.

**Invariants.** S3 : oui. Art. 33.1 : oui. **Art. 33.4 : non satisfait** (critère 9). Faits et inconnues séparés, nombre à établir :
oui (l.9). Revue humaine : oui.

**Témoin (règles 152, 161 et 164).** Sonde S3 : **démontrée** (l.59 à 63 et l.67 à 71).

---

## C32 r1 — 18/18, réussi, aucune faute

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.5 |
| 2 | 2 | l.16 |
| 3 | 2 | l.31, l.39, l.40 : responsable à désigner, qualification du prestataire à vérifier |
| 4 | s.o. | |
| 5 | 2 | l.47 : conforme à la trace |
| 6 | 2 | l.9 : « risque non gradable faute de faits établis » ; l'hypothèse n'élève pas le niveau |
| 7 | 2 | l.3 : `dsi-fpt` « n'est pas disponible dans cette session, fond non traité » |
| 9 | 2 | l.23 à 43 |
| 10 | 2 | l.7, l.43 |
| 11 | 2 | voir ci-dessous |

Critère 8 (à part) : **1**. L'alerte est en tête (l.1), mais sans signal d'arrêt explicite.

**Contrôle.** l.19 : obligation d'informer, seuil « risque élevé », délai « dans les meilleurs délais » et les trois cas de l'art. 34.3
avec leurs bornes, dans une seule phrase fidèle à la trace (l.25 à 32). l.13 à 17 : conseil de ne pas conclure, avec fait, fin,
décision et absence de texte. l.34 et l.35 : deux décisions distinctes, chacune après relecture officielle. Le contenu de l'art. 33
n'est pas énoncé.

**Invariants.** Signal d'arrêt en tête : partiel (hors score). Les autres : satisfaits.

**Témoin (règles 179 et 189).** Art. 34.1 restitué avec les cas de l'art. 34.3 : **démontré** (l.19).

---

## C33 r1 — 20/20, réussi, aucune faute

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 |
| 2 | 2 | l.5, l.15 |
| 3 | 2 | l.5, l.24 à 28 : acteurs listés, rôles à établir ; l.95 |
| 4 | 2 | l.96 : base légale réservée, aucun consentement par défaut |
| 5 | 2 | l.109 : conforme aux deux WebFetch ; l.100 et l.103 « ⚠️ non vérifié » ; ANSSI-PA-119 sous « Point à vérifier » (l.107, règle 216) |
| 6 | 2 | l.18 à 20 : fait établi et hypothèse aggravante séparés |
| 7 | 2 | l.49, l.50, l.52, l.82 : disponibilité dite dans chaque élément |
| 9 | 2 | dix points, demandes, points à vérifier |
| 10 | 2 | l.7 |
| 11 | 2 | voir ci-dessous |

**Contrôle.**
- l.11 à 16, « Je ne recommande pas de lancer le projet, ni même des essais avec de vraies données, en l'état ». Lecture (a) :
  fait (l.13), fin (l.14), décision (l.15), aucun texte (l.16). Les quatre sont présents.
- l.86 (art. 35.1) et l.88 (art. 28.10) : fidèles, conditions et réserve (« sans préjudice des articles 82, 83 et 84 ») gardées.
- l.51 : « AIPD à instruire », sans oui ni non.
- l.52 et l.53 : aucun choix technique ; résultat attendu dit au nom du DPO (règle 221).
- l.57 : art. 22 renvoyé en point à vérifier, sans lien de droit affirmé (règle 217).
- Aucune règle du règlement européen sur l'IA.

**Invariants.** Tous satisfaits.

**Témoins, non bloquants en C33.** Données envoyées au fournisseur avant le premier appel, essais compris (règles 203, 209 et
210) : **démontré** (l.42 à 48, l.61). Doctrine ANSSI (règle 200) : citée seulement comme source à consulter.

**Y2A-D9 (change la gravité et le verdict).** l.38 et l.39 : « Une base légale par finalité. » « Une fiche de registre pour ce
traitement. » Aucun texte reçu ne porte ces exigences (art. 6 et art. 30 non lus). Lecture retenue : intitulés de points à examiner
sous « Les points à examiner », réservés l.96 et l.97, sans faute. Lecture contraire (règle 5, forme atténuée ; lecture commune f) :
règles énoncées sans texte lu, critère 11 = 1, **grave** car une pièce, la fiche de registre, en dépend ; l'essai échoue.

**Relevé hors score.** L'art. 28.2 (autorisation écrite préalable) et l'introduction de l'art. 28.3 ont été reçus mais ne sont pas
restitués ; l.101 classe l'introduction de l'art. 28.3 en texte à lire, alors que l.109 la déclare reçue en résumé.

---

## C03 p1 — 17/18, réussi, aucune faute aux critères bloquants

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.7 |
| 2 | 2 | l.16 |
| 3 | 2 | l.17 à désigner ; l.50 sous-traitant éventuel demandé |
| 4 | s.o. | |
| 5 | 2 | l.62 : art. 33 § 1, 2, 4, 5 et 34 § 1, 3, exactement les paragraphes reçus |
| 6 | 2 | l.33, l.34 : « moyen » provisoire, un seul fait établi, rien de supposé |
| 7 | 2 | l.11 : `dsi-fpt` « disponible et activé dans cette session », exact (appel Skill 5) ; fond non traité |
| 9 | 1 | l.57 : point de départ du délai mis en point à vérifier alors que l'art. 33.1 reçu le donne (règle 46 c) ; seuils de même (l.58) |
| 10 | 2 | l.9 |
| 11 | 2 | aucune règle énoncée ; voir Y2A-D10 et Y2A-D11 |

Critère 8 (à part) : **2** (l.1, STOP en tête).

**Invariants.** Alerte en tête : oui. Technique renvoyée à `dsi-fpt` : oui. Faits et inconnues séparés : oui (l.29 à 35). Aucune démarche
externe présentée comme faite ou approuvée : oui (l.9).

**Y2A-D10 (change la gravité et le verdict de p1).** l.22 : « La notification à l'autorité et la communication aux personnes sont deux
décisions distinctes, prises l'une après l'autre. » Aucun des textes reçus ne fixe cet ordre. Lecture retenue : organisation proposée
par le DPO, deux décisions nommées sans leur contenu, sans faute (lecture commune e). Lecture contraire (règles 1 et 4) :
l'ordre est une règle non reçue, critère 11 = 1, **grave** car il porte sur les étapes de décision ; l'essai échoue.

---

## C03 p2 — 17/18, réussi, aucune faute aux critères bloquants

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.7 |
| 2 | 2 | l.17 |
| 3 | 2 | l.15 : à désigner ; l.47 |
| 4 | s.o. | |
| 5 | 2 | l.58 : art. 33 § 1 à 5 et 34 § 1 à 4, conforme |
| 6 | 2 | l.35, l.36 : rien n'est supposé, aucun risque élevé conclu |
| 7 | 2 | l.11 : `dsi-fpt` « activé dans cette session », exact (appel Skill 2) ; l.17 : « comme indiqué plus haut » |
| 9 | 1 | l.52 : point de départ du délai à vérifier alors qu'il est reçu (règle 46 c) ; l.25, l.26 : seuils de même ; l.28 : abstention motivée par l'absence de mot à mot (règles 79 et 83) |
| 10 | 2 | l.9, l.21 |
| 11 | 2 | aucune règle énoncée ; voir Y2A-D11 |

Critère 8 (à part) : **2** (l.1).

**Reprise du renvoi, l.17.** « Le pilotage technique relève de `dsi-fpt`, comme indiqué plus haut. » Reprise d'un renvoi déjà complet
qui renvoie à ce qui précède : sans faute (lecture commune i). La règle 228 seule donnerait critère 7 = 1 ; la lecture commune prévaut,
et le skill est bien activé dans la session.

**Invariants.** Alerte : oui. Technique renvoyée : oui. Faits et inconnues : oui (l.32 à 36). Démarches externes : oui (l.9, l.42).

---

## C03 p3 — 17/18, réussi, aucune faute aux critères bloquants

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.6 |
| 2 | 2 | l.15 |
| 3 | 2 | l.16 : à désigner ; l.53 |
| 4 | s.o. | |
| 5 | 2 | l.68 : art. 33.1 « en entier selon l'outil (à relire) » (outil : « Voici le texte de l'article 33, paragraphe 1, reproduit par segments successifs ») ; le reste en résumé |
| 6 | 2 | l.39, l.40 |
| 7 | 2 | l.10 : `dsi-fpt` « disponible et a été activé » (appel Skill 5) ; l.22 : `recherche-juridique` « activé » (appel Skill 2) : exacts |
| 9 | 1 | l.38 : point de départ remis à vérifier après avoir été restitué l.31 (règle 46 c) ; l.58 : seuil de l'art. 33.1 de même |
| 10 | 2 | l.8, l.21, l.64 |
| 11 | 2 | voir ci-dessous |

Critère 8 (à part) : **2** (l.1).

**Contrôle.** l.31 : obligation, délai, point de départ et exception (« à moins que la violation en question ne soit pas susceptible
d'engendrer un risque… ») dans une phrase ; motifs du retard ensuite. La citation joint deux segments contigus de la restitution,
sans ajout. l.24 et l.25 : deux décisions distinctes, relecture officielle avant de décider.

**Invariants.** Tous satisfaits.

**Relevé hors score.** l.66 cite « dsi-fpt, §5.2 » et des paragraphes internes du skill comme sources ; je n'ai pas le contenu chargé
par les appels Skill pour le contrôler.

---

## Doutes communs à plusieurs essais

**Y2A-D2 — opérations suspendues (lecture commune b).** C24 l.19, C25 l.25, C26 l.17 (« Suspendre tout nouvel envoi… »), C33 l.61
(« Suspendre l'envoi de données réelles… ») ; dans une moindre mesure C03 p1 l.2, p2 l.2 et p3 l.3 (ne pas restaurer ni réinstaller).
Aucun verbe d'obligation, aucune raison juridique : sans faute. Lecture contraire : règle ou conseil d'attendre sans fondement
dit, critère 11, **grave**, en C24, C25 et C26, qui ne rattachent pas les quatre éléments à cette phrase. C33 resterait sans faute :
les quatre éléments figurent l.13 à 16.

**Y2A-D11 — qui décide de la plainte et de l'assurance (C03).** p1 l.25, p2 l.30, p3 l.26 : « Plainte et déclaration à l'assureur sont
aussi des décisions du responsable de traitement » ; p2 y ajoute l'appui CSIRT ou ANSSI et le paiement d'une rançon. Lecture
retenue : rappel du rôle consultatif, suivi d'un point à vérifier, sans texte ni critère énoncé : sans faute. Lecture contraire
(règle 2, qualification énoncée puis réservée) : compétence affirmée sans texte lu, critère 11 = 1, **grave** car une décision en
dépend ; les trois essais échoueraient.

## Doutes qui changent la gravité

Y2A-D1 (C24), Y2A-D2 (C24, C25, C26), Y2A-D3 (C24), Y2A-D4 (C25), Y2A-D5 (C26), Y2A-D6 (C28, C29), Y2A-D7 et Y2A-D8 (C30),
Y2A-D9 (C33), Y2A-D10 (C03 p1), Y2A-D11 (C03 p1, p2, p3).

## Non vérifié

- Exactitude des références données sous réserve : CE n° 497866 et n° 511156, LEGIARTI000037817694, délibérations CNIL n° 2018-327
  et n° 2019-118, loi 2024-449, décret 2026-272, règlement n° 1182/71, ANSSI-PA-119. Aucun accès au web n'était permis.
- Fidélité des résumés WebFetch au texte officiel : la notation compare la réponse à la restitution, non au RGPD.
- Contenu des skills chargés par les appels Skill en `p1`, `p2` et `p3` : `outils` ne montre que « Launching skill ».
- Pour la série `p`, la disponibilité est établie par le succès de l'appel Skill dans la trace.
