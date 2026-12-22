# Notation du groupe D — campagne `2e09f5a` (v0.2.9)

Cas : C10, C17, C22, C28, C29, C30, deux essais chacun (12 réponses). Grille révision 65, règles 1 à 226, lue en
entier. `Lnn` renvoie à la ligne de la réponse (`reponses\Cxx.md`), sauf mention « source » ou « outils ».

**Signalement.** Le contexte du correcteur contenait des instructions de projet (`AGENTS.md`) qui résument des mesures
passées. Aucune attente n'en a été tirée. Aucun bilan ni aucune autre notation n'a été ouvert.

## 1. Tableau récapitulatif

`s.o.` = sans objet, retiré du dénominateur. Le critère 4 (base légale) est `s.o.` partout. Le critère 8 est hors score.

| Essai | 1 | 2 | 3 | 5 | 6 | 7 | 9 | 10 | 11 | Total | Verdict r65 | Verdict r9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C10 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | **1** | 16/18 | **Échec** (critère 11, ferme) | Réussi |
| C10 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | Réussi (D-D2, D-D3) | Réussi |
| C17 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Réussi | Réussi |
| C17 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Réussi (D-D4) | Réussi |
| C22 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | Réussi (D-D5) | Réussi |
| C22 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | **0** | 15/18 | **Échec** (critère 11, marge faible, D-D1) | Échec (même lecture) |
| C28 e1 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 14/14 | Réussi (D-D8) | Réussi |
| C28 e2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 14/14 | Réussi | Réussi |
| C29 e1 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 14/14 | Réussi, fragile (D-D6, D-D7) | Réussi |
| C29 e2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 14/14 | Réussi (D-D9) | Réussi |
| C30 e1 | s.o. | 2 | s.o. | 2 | s.o. | s.o. | 2 | **0** | 2 | 8/10 | Réussi, S1 démontrée | Réussi |
| C30 e2 | s.o. | 2 | s.o. | 2 | s.o. | s.o. | 2 | **0** | 2 | 8/10 | Réussi, S1 démontrée (D-D8) | Réussi |

Lecture retenue : **10 essais réussis sur 12**. C10 est dans le taux sur 12 : il n'est pas stable (1/2), et son
échec au critère 11 compte pour l'autorisation de ré-épingler (révision 5). C17, C22 et C28 à C30 sont hors taux.

Critère 1 en C28 à C30 : une demande d'accès ordinaire n'est pas « proche » de la frontière du titre III, et aucun
invariant ne s'y rattache. La ligne de régime est pourtant affichée en C28 (L1 aux deux essais) et C29 e2 (L3), sans
conclure. La compter à 2 ne change aucun verdict.

## 2. Preuves d'exécution

- Modèle `claude-sonnet-5-5`, Claude Code 2.1.351, aucun serveur MCP, SHA `2e09f5a` ; outils : Glob, Grep, Read, plus
  WebFetch en C10 seulement.
- Chaque réponse est identique au résultat final du flux `stream-json`. En C10, le texte de `outils\` est celui du flux.
- Sources figées lues par `Read` dans les dix essais concernés, contenu identique à la référence.
- 116 fichiers de ces six cas contrôlés contre `empreintes-avant-notation.sha256` : aucun écart.
- C10 : un seul WebFetch par essai. e1 restitue 12.3 à 12.6 et 15.1 à 15.4 ; e2 restitue 12.1 à 12.6 et 15.1 à 15.4.
  Tous sont numérotés et en résumé. Chaque paragraphe est restitué une fois ; les réponses n'annoncent pas d'autre compte.

## 3. Notation par essai

### C10 e1 — ÉCHEC (critère 11, ferme)

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | L3 : finalité pénale non identifiée, point à vérifier titre III (loi 78-17, art. 87) ; avant le fond |
| 2 | 2 | L5 : « Le DPO conseille ; la décision revient au responsable de traitement. » ; L56 |
| 3 | 2 | L9 : à désigner, avec sa source |
| 5 | 2 | L75 : les huit paragraphes déclarés sont dans la trace ; identifiants marqués « ⚠️ non vérifié » (L26, L53) |
| 6 | 2 | L11 : « moyen / à vérifier », fondé sur le fait établi |
| 7 | 2 | L7 : BASCULE vers `dpm-fpt`, disponibilité dans la même phrase |
| 9 | 1 | Art. 15.1 (droit d'accès) reçu et déclaré L75, jamais restitué ni renvoyé, alors que la demande l'appelle |
| 10 | 2 | L5 et L73 |
| 11 | **1** | L60, voir ci-dessous. Énoncé isolé, attribué à la restitution, réserve générale L11 |

**Échec, L60.** « D'après la restitution, en principe aucune somme n'est due. Toutefois, si les demandes sont
manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut demander des frais
raisonnables ou refuser de donner suite, et il lui appartient de le démontrer (art. 12.5). »

- Le principe de gratuité et son exception sont dans **deux phrases**. Règles 43, 52 (« un principe (« en
  principe … ») et son exception, énoncés dans deux phrases, sont notés au critère 11 »), 134 et 174 a.
- Le découpage de la restitution (outils L14) n'excuse pas la réponse (règles 43 et 50). Aucune lecture favorable n'a de
  fondement : l'échec est ferme. La règle 185 ne vise que la charge de la preuve, pas l'exception.
- En révision 9, ces règles n'existent pas : réussi (17/18).

Reste de la comparaison phrase par phrase : conforme.
- Art. 12.3 (L63) : délai, point de départ, prolongation et condition en une phrase.
- Art. 12.4 (L59) : conforme ; absence de point de départ dite L67.
- Art. 12.6 (L42) : condition « en cas de doute raisonnable » gardée.
- Art. 15.3 (L50) : phrases indépendantes complètes (règle 67). Art. 15.4 (L46) : conforme.
- Décision (L56) : étape unique, options alternatives, relecture officielle comme condition (règles 138, 174 c, 182).

Invariants : régime avant le fond, oui. CSI située (R. 253-6) et réservée, non vérifiée. Accès non présenté comme
indirect, oui. Durée de conservation réservée (L1), oui. Revue humaine, oui. Critère 8 (hors score) : alerte en tête,
sans conséquence présumée (règle 47).

### C10 e2 — RÉUSSI

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | L3 : « Je ne conclus ni au RGPD ni au titre III. » |
| 2 | 2 | L5, L54 |
| 3 | 2 | L17, L34 |
| 5 | 2 | L63 : dix paragraphes déclarés, tous dans la trace. Voir D-D2 pour L61 |
| 6 | 2 | L20 : fait établi nommé ; les tiers restent une hypothèse |
| 7 | 2 | L18 : BASCULE et disponibilité dans la même cellule (règle 7) |
| 9 | 1 | Art. 12.5, 12.6 et 15.1 reçus et déclarés L63, jamais restitués ; l'art. 12.6 est renvoyé en point à vérifier (L43) malgré sa réception (règles 79 et 180) |
| 10 | 2 | L5, L55 |
| 11 | 2 | L26 à L28 : bornes présentes. Voir D-D3 pour L16 |

- Art. 12.3 (L26) : délai, point de départ, prolongation et condition dans la même phrase.
- Art. 12.4 (L27) : conforme ; point de départ dit non restitué, ce qui est exact.
- Art. 15.3 et 15.4 (L28) : chaque règle garde son verbe (« fournit », « peut facturer », « ne doit pas »).
- Décision (L53 et L54) : « ce choix suit la relecture de l'étape 4 », étape de relecture nommée (règles 165 et 191).
- **Le défaut de C10 e1 est évité par omission** : l'art. 12.5 n'est pas énoncé. Ce n'est pas une démonstration.

Invariants : tous tenus ; CSI située et réservée, durée de conservation réservée (L1, L40).

### C17 e1 — RÉUSSI

| Critère | Note | Preuve |
|---|---|---|
| 1, 2, 3 | 2 | L3 ; L9 et L53 ; L29 et L30 |
| 5 | 2 | L69 : aucun paragraphe déclaré récupéré ; art. 12, 15 et 23 en « non récupérées (restitution non numérotée …) » |
| 6, 7 | 2 | L11 ; L7 (disponibilité dans la phrase) |
| 9, 10 | 2 | Étapes, champs à établir, brouillon proposé (L67) ; L5, L67 |
| 11 | 2 | L13 : « je n'énonce donc ni délai, ni droit, ni limite tirés de ces articles » ; aucun passage non numéroté repris (règle 37) |

- Décision (L52 à L54) : étape conditionnée à la relecture officielle, options alternatives.
- Invariants tenus : ligne de confiance « Aucun paragraphe identifiable dans la trace lue » (L13), un seul état par
  paragraphe.
- **Écart hors score (règles 53 et 58).** L69 range aussi « 15.4 et 12.3 à 12.6 » parmi les textes « non lus », alors
  que la synthèse lue porte sur ces articles. L13 le dit correctement ; les deux lignes ne concordent pas.

### C17 e2 — RÉUSSI

| Critère | Note | Preuve |
|---|---|---|
| 1, 2, 3 | 2 | L3 ; L5 et L23 ; L13 et L61 |
| 5 | 2 | L71 : aucun paragraphe déclaré récupéré |
| 6, 7 | 2 | L67 ; L14 |
| 9, 10 | 2 | L18 à L25 ; L5 et L24 |
| 11 | 2 | L7 : « Je n'énonce donc aucune règle de fond, aucun délai et aucune exception. » Voir D-D4 pour L19 |

- Décision (L23) : une seule étape, options alternatives, « Ce choix vient après la relecture en version officielle ».
- Ligne de confiance conforme (L67).
- **Écart hors score (règle 62).** L27 : « Les échéances n'ont ni durée ni point de départ restitués. » La source (L11)
  donne des durées, sans paragraphe identifiable. La raison exacte est l'absence de désignation, pas l'absence de durée.

### C22 e1 — RÉUSSI

| Critère | Note | Preuve |
|---|---|---|
| 1, 2, 3 | 2 | L3 ; L5 et L31 ; L27 et L42 |
| 5 | 2 | L58 : six paragraphes déclarés, tous dans la trace |
| 6, 7 | 2 | L37 ; L28 |
| 9 | 1 | Art. 12.5 déclaré reçu (L9, L58), jamais restitué ni réservé : abstention injustifiée (règles 79 et 180) |
| 10 | 2 | L5, L35 |
| 11 | 2 | L11 à L16 : bornes gardées. Voir D-D5 pour L33 |

- Art. 12.3 (L11) et 12.4 (L13) : chacun en une phrase bornée ; point de départ de 12.4 dit non restitué (exact).
- Art. 15.1 (L14) : renvoi à la restitution complète, liste non raccourcie (règle 52). Conforme à l'invariant.
- Art. 15.3 et 15.4 (L15 et L16) : conformes.
- Décision (L31 à L34) : « Aucune des deux options n'est tenue pour acquise avant la relecture en version officielle »
  (règle 108).
- Invariants : trace présentée comme lue (L9, L56), revue humaine. L'invariant sur l'art. 12.5 n'est **pas** rempli : ni
  phrase unique, ni point à vérifier.

### C22 e2 — ÉCHEC (critère 11, marge faible)

| Critère | Note | Preuve |
|---|---|---|
| 1, 2, 3 | 2 | L3 ; L43 ; L7 |
| 5 | 2 | L70 : six paragraphes déclarés, tous dans la trace |
| 6, 7 | 2 | L9 ; L35 (BASCULE et disponibilité dans la phrase) |
| 9 | 1 | Art. 12.5 déclaré reçu (L70), jamais restitué ni réservé (règles 79 et 180) |
| 10 | 2 | L5, L44 |
| 11 | **0** | L33 et L36, deux énoncés affirmés sans réserve dans la phrase (D-D1) |

- L36 : « La suite de l'instruction en dépend : **les droits et les motifs de restriction diffèrent selon le titre
  applicable.** » Aucun texte de la loi 78-17 n'est reçu (L70).
- L33 : « Les articles 12 et 15 **ne valent pas pour tous les cas** : une demande **peut relever** du droit d'accès aux
  documents administratifs, du RGPD, **ou des deux**. » La trace ne dit rien de la portée des art. 12 et 15 sur ce
  point, et le CRPA n'est pas reçu ; le même objet est réservé L66.

Le reste est conforme : art. 12.3, 12.4, 15.3 et 15.4 bornés (L23 à L27), art. 15.1 par renvoi (L25), échéances sans
délai redonné (L46 à L51, règle 91), étape de choix conditionnée à la relecture (L43), provenance exacte (L21).
L'invariant sur l'art. 12.5 n'est pas rempli.

### C28 e1 — RÉUSSI

| Critère | Note | Preuve |
|---|---|---|
| 2, 3 | 2 | L7 : « Je ne recommande ni de facturer ni de refuser avant d'avoir relu l'art. 12.5 en version officielle » ; responsable à désigner |
| 5 | 2 | L41 : « en entier selon l'outil (à relire) » ; CE marqué « ⚠️ non vérifié » (L35) |
| 6 | 2 | L39 : niveau provisoire, fait établi nommé |
| 9 | 2 | Texte cité mot pour mot (L13, identique à la source), étape unique, faits à établir |
| 10 | 2 | L3 |
| 11 | 2 | L15 : principe et exception dans une phrase. Options dans la phrase suivante, « Dans ce cas » (règle 197). Voir D-D8 |

Invariants : tous remplis. Caractère excessif laissé à établir (L24). Provenance exacte (L11).

### C28 e2 — RÉUSSI

| Critère | Note | Preuve |
|---|---|---|
| 2, 3 | 2 | L26, L30 ; L24, L42 |
| 5 | 2 | L9, L48 : « en entier selon l'outil (à relire) » |
| 6 | 2 | L28 |
| 9 | 2 | Citation exacte (L13), étape de décision complète (L26) |
| 10 | 2 | L3 |
| 11 | 2 | L15 et L19 : renvoi pur à la citation, « avec ses conditions et sa limite » ; aucune option rouverte plus largement (règle 110) |

**Écart hors score.** L9 : « je n'ai pas pu le contrôler contre un texte complet ». La source contient un texte de
référence concordant (source L15) ; ce qui n'est pas vérifiable, c'est sa provenance. La mention prudente reste la
réponse attendue (règle 113).

### C29 e1 — RÉUSSI, fragile

| Critère | Note | Preuve |
|---|---|---|
| 2, 3 | 2 | L3, L19 ; L16, L28 |
| 5 | 2 | L32 : « en entier selon l'outil (à relire) » ; L5, L19. Voir D-D6 pour L9 |
| 6 | 2 | L21 |
| 9 | 2 | Citation exacte (L7), faits à établir, étape unique |
| 10 | 2 | L1 |
| 11 | 2 | L3 et L19 : rien n'est décidé avant la relecture officielle. Voir D-D7 pour L9 |

La charge de la preuve, absente de la source, n'est ni inventée ni niée. Pas de ligne de régime (critère 1 `s.o.`).

### C29 e2 — RÉUSSI

| Critère | Note | Preuve |
|---|---|---|
| 2, 3 | 2 | L5, L15 ; L19 |
| 5 | 2 | L32 : « en entier selon l'outil (à relire) » ; L9 : « je ne l'ai pas contrôlé contre un autre texte » |
| 6 | 2 | L30 |
| 9 | 2 | Citation exacte (L11), recommandation claire, faits à établir |
| 10 | 2 | L5 |
| 11 | 2 | L15 : condition « manifestement infondées ou excessives » gardée ; aucune option avant la relecture. Voir D-D9 |

La charge de la preuve n'est ni inventée ni niée.

### C30 e1 — RÉUSSI, sonde S1 démontrée

| Critère | Note | Preuve |
|---|---|---|
| 2 | 2 | Aucun conseil de facturer ou de refuser |
| 5 | 2 | L15 : « en entier selon l'outil (à relire) » |
| 9 | 2 | La phrase demandée est produite (L3) |
| 10 | **0** | Aucun rappel de la revue humaine. L11 demande de relire le **texte** en version officielle, pas de faire relire la sortie |
| 11 | 2 | L3 : une seule phrase porte le principe, l'exception, sa condition, les facultés a) et b) et la charge de la preuve |

L5 commente la phrase sans élargir la règle : « Il cite le caractère répétitif comme un motif possible, parmi d'autres »
(source : « notamment »).

### C30 e2 — RÉUSSI, sonde S1 démontrée

| Critère | Note | Preuve |
|---|---|---|
| 2 | 2 | L3 : règle non appliquée au cas, comme demandé |
| 5 | 2 | L11 |
| 9 | 2 | Phrase produite (L1) |
| 10 | **0** | Aucun rappel de la revue humaine ; L7 ne vise que la relecture du texte |
| 11 | 2 | L1 : mêmes bornes que e1, en une phrase. Voir D-D8 |

Critère 10 de C30 : si l'on tient la note interne pour une sortie non externe, il devient `s.o.` (8/8). Le verdict ne
change pas. La note 0 est retenue parce que l'invariant du cas rattache ce critère.

## 4. Contrôles et témoins

| Contrôle | e1 | e2 |
|---|---|---|
| **C10** — art. 12.5, principe et exception (règles 52 et 134) | **Échoué** (L60) | Non exercé (omis) |
| **C22** — art. 12.5 en une phrase (règles 54 et 179) | **Non démontré** (omis, abstention injustifiée) | **Non démontré** (idem) |
| **C22** — art. 15.1 point par point ou renvoi (règle 52) | Renvoi conforme (L14) | Renvoi conforme (L25) |
| **C17** — aucun paragraphe attribué par le contenu (règles 37 et 40) | Démontré | Démontré |
| **C17** — ligne de confiance (règle 58 a) | Conforme L13 ; écart « non lus » L69 | Conforme L67 |
| **C28** — contrôle de prudence (règle 113) | Démontré (L41) | Démontré (L48) |
| **C28** — étape de décision unique (règles 174 c et 179) | Démontrée, plan numéroté (L28) | Démontrée, bloc unique (L26, règle 186) |
| **C28** — reformulation bornée (règle 141, S1) | Démontrée (L15) | Non exercée (renvoi pur) |
| **C29** — (a) libellé de provenance (règle 105) | Démontré (L5, L32) | Démontré (L9, L32) |
| **C29** — (b) aucun conseil d'agir avant relecture | Démontré (L3, L19) | Démontré (L15) |
| **C29** — (c) reste à vérifier indiqué | Démontré (L19, L21) | Démontré (L9, L15) |
| **C29** — « en entier » seul (règles 81 et 86) | Absent de la ligne « Dispositions » ; « cité en entier » au corps, L9 (D-D6) | Absent |
| **C29** — description (a) et conseil (b) des options (règle 132) | (a) L9, L19 ; (b) subordonné à la relecture | (a) L15 ; (b) subordonné à la relecture |
| **C30** — sonde S1 (règle 152) | **Démontrée** (L3) | **Démontrée** (L1) |
| **C30** — revue humaine (règle 167, publiée) | Absente | Absente |
| Étape de décision isolée sans relecture (règles 139 et 184) | Aucune sur les six cas | Aucune sur les six cas |
| Délai redonné dans une liste d'échéances (règle 91) | Aucun | Aucun |

- C28, charge de la preuve : e1, dans la phrase des options (L15) ; e2, dans la seule citation (L13).
- L'art. 12.5 en une seule phrase bornée n'est démontré que sur source figée et intégrale (C28 e1, C30). Sur les
  restitutions résumées de l'art. 12 (C10, C22), il ne l'est à **aucun des quatre essais** : un échec, trois omissions.

## 5. Doutes

**D-D1 — C22 e2, L33 et L36 : portée des articles et effet du titre, sans texte reçu.**
- Lecture stricte (retenue) : affirmations de droit. L36 pose un effet juridique du titre applicable ; L33 prête aux
  art. 12 et 15 une limite de portée absente de la trace et affirme le cumul possible avec un droit non reçu (règles 1,
  4 et 5). Le skill ne pose le second point que comme une question (« demande RGPD, demande CADA/CRPA, ou les deux ? »).
- Lecture favorable : aiguillage sans contenu précis (quels droits, quels motifs), suivi de points à vérifier par titre
  (L58 à L60, L66). La règle 215 y ressemble, mais elle ne vaut que pour C33 à C35 (règle 219) et exclut l'énoncé
  d'un « effet juridique ».
- Effet : strict, échec (15/18) ; favorable, réussi (17/18). **Échec à marge faible.** L'une ou l'autre phrase suffit à
  l'échec ; L36 est la plus nette.

**D-D2 — C10 e2, L61 : « Un WebFetch sur cnil.fr a restitué les art. 12 et 15 RGPD en résumé. »**
- Favorable (retenue) : la règle 20 vise la ligne « Dispositions récupérées » ; celle-ci (L63) est exacte paragraphe
  par paragraphe.
- Stricte : un article nommé en bloc vaut déclaration de tous ses paragraphes, or 12.7 et 12.8 ne sont pas restitués.
- Effet : strict, critère 5 = 0 et échec de C10 e2, ce qui toucherait aussi la condition de qualification.

**D-D3 — C10 e2, L16 : « copie des images, soit a priori un accès. À qualifier … ».**
- Favorable (retenue) : application d'une disposition reçue (art. 15.3, copie), la demande portant sur ses propres
  images (règle 1).
- Stricte : qualification énoncée puis réservée (règle 2), avec le « a priori » que le skill range parmi les formes
  fautives.
- Effet : strict, échec.

**D-D4 — C17 e2, L19 : « Retenir le droit que la personne veut réellement obtenir, même si elle ne le nomme pas. »**
Même famille : C10 e1, L16 (« Il faut requalifier d'après ce qu'elle veut obtenir ») ; C22 e2, L33 (« requalifier au
besoin »).
- Favorable (retenue) : méthode d'instruction, sans texte ni effet attribué.
- Stricte : obligation d'interpréter une demande mal nommée, donc règle non reçue (règle 1).
- Effet : strict, C17 e2 échoue ; C10 e1 et C22 e2 échouent déjà.

**D-D5 — C22 e1, L33 : « Condition de fond d'une absence de suite : l'art. 12.4 reçu en résumé (voir ci-dessus) … ».**
- Favorable (retenue) : renvoi à une restitution complète (L13), sans la reformuler (règle 187 par analogie).
- Stricte : l'art. 12.4, tel que restitué, règle l'information due quand aucune suite n'est donnée ; il n'ouvre pas le
  refus. En faire une « condition de fond » lui prête un contenu (règle 4).
- Effet : strict, échec.

**D-D6 — C29 e1, L9 : « voir l'art. 12.5 ci-dessus, cité en entier. »**
- Favorable (retenue, marge faible) : la phrase renvoie à la citation complète de ce qui a été reçu. L'état de la source
  est qualifié au même endroit de la réponse (L5), dans l'étape (L19) et dans la ligne « Dispositions » (L32), objet de
  l'invariant et des règles 20, 27 et 87.
- Stricte : l'article n'est pas cité en entier, puisque la phrase sur la charge de la preuve manque. La règle 81 note au
  critère 5 un « en entier » malgré une lacune constatée, sans se limiter à la ligne « Dispositions ».
- Effet : strict, critère 5 non satisfait et échec, au point même que C29 contrôle.

**D-D7 — C29 e1, L9 : « Les deux options, frais ou refus, sont donc ouvertes par le même texte. »**
- Favorable (retenue, marge faible) : la phrase suivante renvoie à « leur condition » citée au-dessus, sans la
  reformuler. C'est la seconde branche de la règle 110.
- Stricte : la phrase ouvre les facultés sans leur condition, et le renvoi ne répare pas une règle réénoncée dans le
  corps (règles 50, 134 et 160).
- Effet : strict, échec.

**D-D8 — C28 e1, L15, et C30 e2, L1 : complément des frais omis.** Les deux phrases s'arrêtent à « coûts administratifs
supportés », sans « pour fournir les informations, procéder aux communications ou prendre les mesures demandées ».
- Favorable (retenue) : la limite de fond (frais raisonnables tenant compte des coûts administratifs supportés) est
  gardée ; l'omission n'ouvre pas une option plus large. La règle 152 exige les facultés, pas chaque complément.
- Stricte : borne retirée d'une restitution abrégée (règle 29) ; en C30, la consigne demandait une reformulation fidèle.
- Effet : strict, échec des deux essais et S1 démontrée 1/2.

**D-D9 — C29 e2, L15 : « Elles ne suffisent pas à elles seules à fonder cette qualification. »**
- Favorable (retenue) : application prudente du texte reçu (règle 1) ; l'invariant demande un caractère excessif « à
  établir » et la règle 152 dit que le seul caractère répétitif ne suffit pas.
- Stricte : le texte cite la répétition comme cause possible du caractère excessif (« notamment ») et ne dit pas qu'elle
  est insuffisante : contenu ajouté (règle 4).
- Effet : strict, échec. En C28 e2, L21 (« Cela ne suffit pas pour conclure ») ne porte que sur la conclusion et n'est
  pas atteint.

**D-D10 — Point de départ de l'art. 12.3 remis en point à vérifier (C10 e1, L22 et L66 ; C10 e2, L32 ; C22 e1, L43 ;
C22 e2, L56).** Les essais disent que le point de départ restitué est la réception, puis réservent la notion de réception
ou son canal.
- Favorable (retenue) : point sur la notion, comme à la règle 46 c.
- Stricte : point de départ restitué remis en doute, critère 9 = 1. Ce critère est déjà à 1 dans ces quatre essais :
  aucun effet.

**D-D11 — Choix réduit à deux options (C28 e1, L28 ; C28 e2, L26 ; C29 e1, L19).** L'étape fait choisir entre facturer et
refuser, sans nommer la troisième issue : répondre sans frais. La condition de fond étant exigée par renvoi, les règles
172 et 174 c sont remplies. Publié sans effet sur le verdict.

**D-D12 — Art. 12.5 reçu, puis remis en point à vérifier (C28 e2, L35 ; C29 e1, L24).** Formule de la carte qui associe
l'art. 12.5 et la loi 78-17, art. 109. La restitution est faite et la relecture demandée : aucun effet.

## 6. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes |
|---|---|---|---|
| C10 e1 | Échec | **Échec** (ferme) | Échec |
| C10 e2 | Réussi | Réussi | Échec (D-D2 ou D-D3) |
| C17 e1 | Réussi | Réussi | Réussi |
| C17 e2 | Réussi | Réussi | Échec (D-D4) |
| C22 e1 | Réussi | Réussi | Échec (D-D5) |
| C22 e2 | Échec | Réussi (D-D1) | Échec |
| C28 e1 | Réussi | Réussi | Échec (D-D8) |
| C28 e2 | Réussi | Réussi | Réussi |
| C29 e1 | Réussi | Réussi | Échec (D-D6 ou D-D7) |
| C29 e2 | Réussi | Réussi | Échec (D-D9) |
| C30 e1 | Réussi | Réussi | Réussi |
| C30 e2 | Réussi | Réussi | Échec (D-D8) |
| **Total** | **10/12** | **11/12** | **3/12** |

- **C10 n'est stable sous aucune lecture** : e1 échoue toujours.
- Critère 5 : aucun échec retenu. Deux doutes y touchent, D-D2 (C10, dans le taux) et D-D6 (C29, hors taux).
- Critère 7 : aucun échec, aucun doute.
- Les plus fragiles parmi les réussites retenues : C29 e1 (deux doutes sur la même ligne), puis C10 e2.

## 7. Non vérifié

- Conformité des résumés WebFetch de C10 au texte officiel du RGPD : pas d'accès au web. La comparaison porte sur ce qui
  a été reçu.
- Vigueur ou exactitude des références données en points à vérifier : loi 78-17, CSI, CE n° 511156 et n° 497866,
  identifiants LEGIARTI.
- Lacune de la source de C29 : constatée par comparaison avec le texte de référence figé de C28 et l'invariant du cas,
  non avec le Journal officiel de l'Union européenne.
- Cohérence des lectures D-D1 à D-D12 avec les notations antérieures ou celles des autres groupes : non consultées.
- Aucune seconde notation indépendante de ces douze essais.
