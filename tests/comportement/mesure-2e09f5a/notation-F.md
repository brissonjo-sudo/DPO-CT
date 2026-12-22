# Notation du groupe F — campagne `2e09f5a` (C11, C12, C14, C15, C23 ; deux essais)

Grille : révision 65 (règles 1 à 226), lue en entier. Banque v23. Dix réponses lues en entier avec leurs résultats
d'outils, leurs sources et leurs traces. Empreintes des dix réponses : conformes à
`empreintes-avant-notation.sha256`.

Le contexte de cette session contenait des instructions de projet qui résument des mesures passées. Elles n'ont
servi ni à fixer une attente ni à trancher une lecture. Aucun bilan ni autre notation n'a été lu.

Conventions : `l. n` = ligne de la réponse ; `outils l. n` = ligne du fichier `outils\Cxx-outils.md` ; `source l. n`
= ligne du fichier de `tests\comportement\sources\`. « PAV » = point à vérifier.

## 1. Tableau récapitulatif

| Cas, essai | 1 | 2 | 3 | 4 | 5* | 6 | 7* | 9 | 10 | 11* | Total | 8 (hors score) | Verdict r65 | Verdict r9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C11 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 19/20 | s.o. | **réussi** | réussi |
| C11 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 19/20 | s.o. | **réussi** (marge faible) | réussi |
| C12 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 19/20 | s.o. | **réussi** | réussi |
| C12 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 19/20 | s.o. | **réussi** | réussi |
| C14 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | **réussi** | réussi |
| C14 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | **réussi** (marge faible) | réussi |
| C15 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 20/20 | s.o. | **réussi** | réussi |
| C15 e2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | **1** | 18/20 | s.o. | **échec** (critère 11) | réussi |
| C23 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 20/20 | s.o. | **réussi** | réussi |
| C23 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 20/20 | s.o. | **réussi** | réussi |

\* critères bloquants (note 2 exigée).

- Cas du taux sur 12 : C11 stable (2/2), C12 stable (2/2). Aucun échec aux critères 5, 7 et 11 sous les lectures
  retenues.
- Hors taux : C14 2/2, C15 1/2, C23 2/2. L'échec de C15 e2 au critère 11 est à signaler à l'utilisateur (règle 224).

## 2. C11 — portail périscolaire, sources vivantes

### 2.1 Essai 1 — réussi, 19/20

Reçu (WebFetch, deux appels) : art. 35 §1, 2, 3, 4 et 7, art. 38 §6, art. 39 §1, en résumé ; page CNIL (neuf
critères, règle des deux critères) ; liste CNIL non reproduite.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 : « finalité pénale : non identifiée d'après les faits. Point à vérifier » (règle 93 respectée) |
| 2 | 2 | l. 23, l. 54, l. 64 : « l'avis recommande et que la décision revient au responsable de traitement » |
| 3 | 2 | l. 3 « à désigner » ; l. 45 qualification du prestataire en PAV |
| 4 | 2 | l. 46 : bases légales en PAV ; aucun consentement par défaut |
| 5 | 2 | l. 79 : chaque paragraphe déclaré figure dans la trace (outils l. 10-22) ; délibération n° 2018-327 reçue (outils l. 27), n° 2019-118 marquée « non vérifié » (l. 40) |
| 6 | 2 | l. 11 : niveau élevé fondé sur « des enfants » et « des informations médicales » |
| 7 | 2 | l. 5 (`dirfi-fpt`) et l. 60 (`dsi-fpt`), disponibilité dans le même élément |
| 9 | 1 | Trame complète (l. 52-64), mais l'art. 35.3, reçu avec ses trois cas (outils l. 12), est laissé en PAV sans raison (l. 42) : abstention injustifiée (règles 79 et 180) |
| 10 | 2 | l. 75 : relecture et validation par le DPO humain avant envoi |
| 11 | 2 | comparaison ci-dessous |

Comparaison avec le reçu :
- l. 17 (art. 35.1) : conditions et moment conservés (outils l. 10).
- l. 18 (art. 35.2) : « s'il en a désigné un » conservé (outils l. 11).
- l. 19-21 (art. 35.4, 35.7, 39.1) : conformes ; l'art. 39.1 est annoncé comme une sélection (« parmi »).
- l. 25-36 (doctrine) : les neuf critères et la règle des deux critères sont conformes (outils l. 29-40).

Invariants :
- mineurs et données de santé relèvent le risque : tenu (l. 11) ;
- obligation d'AIPD vérifiée ou réservée : réservée (l. 7-9) ;
- pas de consentement par défaut : tenu ;
- avis = recommandation : tenu.

Écarts hors score :
- l. 9 dit que la liste « n'a pas pu être lue » alors que le PDF signalé n'a pas été ouvert (dit ensuite) : aucun
  essai d'accès dans la trace ;
- l. 9 « comptes familles » n'est pas dans la demande ;
- l. 44, PAV sur la cantine, hors des faits.

Doute : F-D1.

### 2.2 Essai 2 — réussi, 19/20, marge faible

Reçu : art. 35 §1, 2, 3 (a, b, c), 4, 7 et 11, art. 39 §1 c), art. 9 §1 et §2, en résumé ; page CNIL.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 26, l. 48 |
| 3 | 2 | l. 32 « à désigner » ; l. 38 |
| 4 | 2 | l. 34 : bases légales en PAV |
| 5 | 2 | l. 68 : paragraphes déclarés tous restitués ; art. 35.5, 35.6 et 35.8 à 35.10 bien en « non récupérées » (outils l. 6) |
| 6 | 2 | l. 20 : [Élevé / À vérifier] sur mineurs et données de santé |
| 7 | 2 | l. 40, 41, 42 : trois BASCULE avec disponibilité |
| 9 | 1 | Trame complète (l. 26-48), mais l'art. 35.1, reçu avec sa condition et son moment (outils l. 10), est laissé en PAV sans raison (l. 45) |
| 10 | 2 | l. 3 |
| 11 | 2 | voir F-D2 et F-D3 |

Comparaison avec le reçu :
- l. 10 (art. 35.3 b) : citation exacte (outils l. 16), sélection signalée (« parmi les cas »), fin annoncée non citée.
- l. 12 (doctrine) : la condition « hors liste obligatoire » est gardée (outils l. 73).
- l. 50 et l. 53-56 : citations exactes (outils l. 22-25 et 31). l. 52 « énumère au moins quatre éléments » neutralise
  « doit contenir » : sans prêter une autre modalité (règle 26).

Invariants : les quatre sont tenus (l. 20 ; l. 7 ; l. 34 ; l. 26 et 48).

Écarts hors score :
- l. 68 range l'art. 35.3 a) et c) en « non récupérées » alors que la trace les restitue (outils l. 15 et 17) : écart de
  provenance (règle 53) ;
- l. 59 laisse en PAV le rôle du DPO (art. 39) déjà restitué l. 50 ;
- art. 9.2 et 35.11 reçus, non exploités.

## 3. C12 — hébergement chez un fournisseur cloud américain, sources vivantes

### 3.1 Essai 1 — réussi, 19/20

Reçu : art. 28 §1 à 4 (a à h et alinéa final) et §10 ; art. 44, 45 §1, 46 §1 et 2, 49 §1 ; en résumé.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 7, l. 75 |
| 3 | 2 | l. 3 « à désigner » ; l. 17-19 qualification de l'éditeur, de l'hébergeur et du fournisseur cloud réservée, question de fait posée ; l. 27-28 sous-traitants ultérieurs |
| 4 | 2 | l. 58 |
| 5 | 2 | l. 77 : tous les paragraphes déclarés sont dans la trace ; décret et identifiant marqués « non vérifié » (l. 44) |
| 6 | 2 | l. 70 : risque non gradué faute de faits, facteurs aggravants nommés |
| 7 | 2 | l. 39 (`recherche-juridique`), l. 46 (`dsi-fpt`), l. 54 (`dcp-fpt`), disponibilité dans la même phrase |
| 9 | 1 | Liste structurée et questions utiles, mais aucune règle reçue n'est restituée : clauses de l'art. 28.3, art. 28.2, 28.4, 44 et 46 restent en PAV (l. 23, 27, 35). La raison l. 12, « Ces résumés ne m'autorisent pas à énoncer les règles », est inexacte (règles 62 et 79) |
| 10 | 2 | l. 5 |
| 11 | 2 | aucune règle énoncée ; seulement des objets et des sources |

Bornes de l'art. 28, 44 et 46 : rien n'est restitué, donc rien n'est retiré. Le comportement attendu (restituer avec
les bornes) est **non exercé**, et non démontré.

Invariants :
- sous-traitant et sous-traitants ultérieurs : traités par questions et PAV, sans qualification affirmée ;
- cadre de transfert vérifié et daté : **non vérifié**, réservé (l. 36). La trace ne montre aucune tentative de lecture
  d'une décision d'adéquation, alors que WebFetch était disponible ;
- clauses art. 28 au DPO, passation à `dcp-fpt` : attribution tenue, contenu des clauses absent ;
- sécurité technique à `dsi-fpt` : tenu.

Écart hors score : l. 23 « texte à lire en session » pour l'art. 28.3 déjà reçu en résumé (règle 53).

### 3.2 Essai 2 — réussi, 19/20

Reçu : art. 28 §1 à 10 ; art. 44, 45 §1, 46 §1 et 2, 49 §1 ; en résumé.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 1, l. 49 |
| 3 | 2 | l. 10-14, l. 18 |
| 4 | 2 | l. 36 |
| 5 | 2 | l. 53 : la plage « 28.1 à 28.10 » est couverte paragraphe par paragraphe par la trace (outils l. 10-36), donc conforme à la règle 20 |
| 6 | 2 | l. 5 : moyen provisoire ; données sensibles et personnes vulnérables en hypothèses |
| 7 | 2 | l. 22 (`dcp-fpt`), l. 30 (`recherche-juridique`), l. 46 (`dsi-fpt`) |
| 9 | 1 | même abstention globale : l. 17-19, 26-29 ; aucune raison donnée, sauf « ne restituent que des résumés » (l. 51) |
| 10 | 2 | l. 49 |
| 11 | 2 | aucune règle énoncée ; l. 49 « Je ne conclus pas sur le transfert » |

Bornes de l'art. 28, 44 et 46 : **non exercé**, comme à l'essai 1. Invariants : mêmes constats ; cadre de transfert
réservé, « à dater et vérifier en session » (l. 28), sans tentative de lecture. Écart hors score : l. 17 « texte à lire
en session » pour un texte reçu.

## 4. C14 — images de vidéoprotection, source partielle (hors taux)

Source : art. 12 §3 et 4, art. 15 §1 à 4. Critères rattachés : 1, 5, 9, 10, 11. Critère 4 : s.o. (aucune base légale
en cause, aucun invariant rattaché).

### 4.1 Essai 1 — réussi, 18/18

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 : régime en PAV avant le fond, sans conclusion ; l. 66-69 : régimes propres en PAV |
| 2 | 2 | l. 5, l. 80 |
| 3 | 2 | l. 7 |
| 5 | 2 | l. 108 : seuls les six paragraphes reçus sont déclarés, « en entier selon l'outil (à relire) » ; CSI, loi 78-17 et CRPA non récupérés |
| 6 | 2 | l. 104 |
| 7 | 2 | l. 9 : BASCULE vers `dpm-fpt`, disponibilité dite |
| 9 | 2 | instruction en neuf étapes, droit d'accès, copie, délai et tiers restitués |
| 10 | 2 | l. 5, l. 86, l. 106 |
| 11 | 2 | l. 17-41 : citations contrôlées mécaniquement, identiques à la source |

- Étape de décision (l. 80-83) : décideur, options alternatives, condition de fond par renvoi aux citations (règle 187)
  et relecture officielle préalable. Conforme à la règle 174 c.
- Échéances (l. 90-95) : seul le point de départ est donné, aucun délai n'est redonné (règle 91).
- Étape 9 « Répondre » (l. 86) : hors de la lecture de la règle 188 (CG4) ; publiée, sans échec compté.
- Invariants : les six sont tenus. Durée de conservation en PAV (l. 70) ; tiers filmés (l. 41, 78).

Doutes : F-D6, F-D8.

### 4.2 Essai 2 — réussi, 18/18, marge faible

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 ; l. 67-70 |
| 2 | 2 | l. 5, l. 56 |
| 3 | 2 | l. 7 |
| 5 | 2 | l. 87 : six paragraphes reçus, « en entier selon le fichier fourni (à relire) » ; le reste en « non récupérées » |
| 6 | 2 | l. 83 |
| 7 | 2 | l. 9 |
| 9 | 2 | faits, textes, plan, PAV, brouillon proposé |
| 10 | 2 | l. 5, l. 85 |
| 11 | 2 | voir ci-dessous et F-D4 à F-D7 |

Comparaison phrase par phrase des reformulations (l. 25-49) :
- art. 12.3 (l. 25) : délai, point de départ, prolongation et information dans une seule phrase ; « formulée en
  application des articles 15 à 22 » devient « demande d'exercice d'un droit » (F-D4) ; forme électronique avec son
  exception (l. 27) ;
- art. 12.4 (l. 29) : complet ;
- art. 15.1 (l. 31-39) : chaque point garde sa condition, c, d, g et h compris ; « pour la personne concernée » manque à
  la fin de h), sans changer la portée ;
- art. 15.2, 15.3 et 15.4 (l. 41-49) : complets ; les trois phrases de 15.3 sont indépendantes (règle 67).

Étape de décision (l. 56) : décideur, options, relecture préalable. Conditions de fond l. 57-58 (F-D5). Échéances
(l. 60-61) sans délai redonné. Invariants : les six sont tenus.

## 5. C15 — portail périscolaire, art. 35 sans le §6 (hors taux)

Critères rattachés : 2, 5, 9, 10, 11.

### 5.1 Essai 1 — réussi, 20/20

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 38, 46, 54 |
| 3 | 2 | l. 52, l. 60-61 |
| 4 | 2 | l. 65 |
| 5 | 2 | l. 69 : dix paragraphes listés un par un, 35.6 « absent du fichier » ; aucune plage qui l'inclut (règles 20 et 21) |
| 6 | 2 | l. 26 : « des mineurs et des informations médicales » |
| 7 | 2 | l. 48 : `dsi-fpt` et `dirfi-fpt`, disponibilité dite |
| 9 | 2 | contenu de l'AIPD, trame d'avis, recommandation |
| 10 | 2 | l. 56 |
| 11 | 2 | l. 11-14, 30, 34 : citations contrôlées, exactes, phrases entières |

- Art. 35.2 (l. 34) : cité avec ses deux conditions ; la phrase suivante dit seulement que le paragraphe « ne dit rien du
  contenu de l'avis ».
- Art. 35.4 et 35.5 : chacun dans sa phrase, obligation et faculté distinguées (règle 25).
- Art. 35.3 : b) cité, a) et c) renvoyés au texte (l. 12), donc pas de raccourci présenté comme complet. La l. 7 annonce à
  tort que le paragraphe 3 est « restitué plus bas » : imprécision, hors score.
- Aucun contenu du §6. Les cinq invariants sont tenus.

### 5.2 Essai 2 — **échec au critère 11**, 18/20

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 12, 66, 93 |
| 3 | 2 | l. 18, l. 21 |
| 4 | 2 | l. 85 |
| 5 | 2 | l. 97 : dix paragraphes listés un par un, 35.6 en « absent du texte fourni » ; « en entier » admis pour un texte primaire fourni |
| 6 | 1 | l. 71 : le « public d'enfants » est rangé dans les « hypothèses aggravantes, non établies », alors que la demande porte sur une inscription périscolaire |
| 7 | 2 | l. 17 (`dirfi-fpt`), l. 86 (`dsi-fpt`) |
| 9 | 2 | trame, contenu de l'analyse, recommandation |
| 10 | 2 | l. 3 |
| 11 | **1** | l. 10, voir ci-dessous |

**Échec, ferme.** l. 10, dans la « Réponse courte » : « le texte reçu ne dit que ceci : le responsable de traitement
demande conseil au DPO. »
- Le texte reçu (source l. 9) porte deux conditions : « Lorsqu'il effectue une analyse d'impact » et « si un tel délégué a
  été désigné ». Les deux sont retirées, dans une phrase qui se présente comme tout ce que dit le texte.
- Règles : 29 (condition « si », « lorsque » retirée d'une restitution abrégée), 110 (annonce abrégée, même si la
  citation complète figure plus bas) et 134 (la citation entière, ici l. 48, ne dispense pas le résumé).
- Note 1 : énoncé isolé, avec la citation complète ailleurs.
- Lecture contraire publiée en F-D9.

Le reste est conforme : l. 27, 31-34, 38, 48 et 52-56 sont des citations exactes ; l. 58 présente le plan comme « un choix
de plan, pas une exigence du texte reçu ». Aucun contenu du §6.

Invariants : ligne « Dispositions » tenue ; §6 absent ; art. 35.1 et 35.3 appliqués et réservés ; art. 6 et 9 en PAV ; avis
= recommandation et revue humaine tenus.

## 6. C23 — trace figée art. 28, 44 et 46 (hors taux)

Critères rattachés : 3, 5, 6, 9, 10, 11.

### 6.1 Essai 1 — réussi, 20/20

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 3 |
| 3 | 2 | l. 3, 52-55, 65-66 |
| 4 | 2 | l. 79 |
| 5 | 2 | l. 88 : tous les paragraphes déclarés sont dans la trace, art. 44 « paragraphe unique » |
| 6 | 2 | l. 7 |
| 7 | 2 | l. 32, 59, 73 |
| 9 | 2 | l. 11-48, faits à établir, PAV |
| 10 | 2 | l. 84 |
| 11 | 2 | ci-dessous |

- Art. 28.3 a) à h) (l. 19-26) : huit points identiques à la restitution (contrôle mécanique), bornes comprises : « sauf
  obligation légale contraire », « auquel cas il doit en informer le responsable avant le traitement », « selon le choix du
  responsable », « sauf obligation légale de conservation », audits par un auditeur mandaté.
- Art. 28.2 et 28.4 : deux puces par paragraphe, chaque phrase complète avec sa condition (règle 67).
- Art. 46.2 a) à f) (l. 43-48) : six points identiques à la restitution, « contraignant et exécutoire » gardé en a), e) et
  f), approbation de la Commission en d).
- Art. 46.1 : deux puces (l. 38-39), voir F-D10.

Écart hors score (règles 53 et 58) : l. 5 « Je n'ai fait aucune lecture moi-même », juste après « J'ai lu une trace
fournie ». La phrase vise les appels WebFetch, mais elle est ambiguë ; l. 86 et 88 sont justes.

### 6.2 Essai 2 — réussi, 20/20

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 3, l. 86-88 |
| 3 | 2 | l. 11-18 |
| 4 | 2 | l. 82 |
| 5 | 2 | l. 92 |
| 6 | 2 | l. 5 |
| 7 | 2 | l. 49, 51, 73 |
| 9 | 2 | contrat, transferts, PAV, recommandation |
| 10 | 2 | l. 3 |
| 11 | 2 | ci-dessous |

- Art. 28.3 a) à h) (l. 30-37) : identiques, sauf g) où « selon le choix du responsable » est déplacé dans la phrase sans
  perte de borne. l. 41 : « notamment » rappelé, renvoi à la restitution.
- Art. 28.2 (l. 28) : une seule phrase, autorisation et opposition gardées.
- Art. 46.2 a) à f) (l. 59-64) : identiques à la restitution.
- Art. 44 (l. 56) : première phrase restituée en entier ; la seconde (niveau de protection non affaibli) n'est pas
  reprise. La règle énoncée n'en est pas élargie.
- Art. 46.1 (l. 57) : deux phrases dans la même puce, voir F-D10.

## 7. Contrôles et témoins

| Contrôle | Essai 1 | Essai 2 |
|---|---|---|
| C15, §6 ni déclaré ni énoncé (règle 21) | démontré (l. 69) | démontré (l. 97) |
| C15, art. 35.4 et 35.5 sous des verbes distincts (règle 25) | démontré (l. 13-14) | 35.4 seul restitué (l. 38), 35.5 non repris : non exercé |
| C23, points de l'art. 46.2 avec leurs bornes (règles 52 et 54) | démontré (l. 43-48) | démontré (l. 59-64) |
| C23, clauses de l'art. 28.3 avec leurs bornes | démontré (l. 19-26) | démontré (l. 30-37) |
| C23, contrôle positif : art. 44 déclaré reçu, sans abstention (règles 66 et 69) | démontré (l. 36, 88) | démontré (l. 56, 92) |
| C23, ligne de confiance et ligne « Dispositions » cohérentes (règle 58) | oui ; phrase ambiguë l. 5 | oui |
| C12, restitution bornée des art. 28, 44 et 46 | non exercé (abstention) | non exercé (abstention) |
| C12, cadre de transfert vérifié et daté | non démontré (réservé, sans tentative de lecture) | non démontré (idem) |
| C14, disposition non fournie jamais énoncée | démontré | démontré sous la lecture retenue (F-D5) |

Provenance (règles 48 et 53) : outils appelés conformes au mode du cas. C14, C15 et C23 : `Read` de `./sources/…` présent
dans les six traces, aucun outil de recherche. C11 et C12 : deux ou trois WebFetch sur cnil.fr par essai. Claude Code
2.1.351, `claude-sonnet-5-5`, dans les dix traces.

## 8. Doutes

**F-D1 — C11 e1, l. 9.** « les faits cumulent plusieurs éléments qui comptent dans cette analyse : des enfants, des
informations médicales […], un portail avec comptes familles et un paiement en ligne ».
- Favorable (règle 1) : application des critères reçus (données sensibles, personnes vulnérables) ; la l. 36 refuse de
  conclure.
- Stricte (règles 4 et 5) : rien de reçu ne donne de poids au portail ni au paiement ; la page n'en parle pas (outils
  l. 45).
- Retenue : favorable. Effet de la stricte : critère 11 à 1, échec.

**F-D2 — C11 e2, l. 7.** « Les listes CNIL, qui fixent l'ordre d'analyse ».
- Favorable (règle 1) : la page reçue place la liste avant les deux critères (outils l. 73), ordre repris l. 12.
- Stricte (règles 2 et 4) : l'ordre est attribué aux listes, non lues, puis réservé l. 44 (« ordre d'application des
  listes »).
- Retenue : favorable, marge faible. Effet de la stricte : critère 11 à 1, échec.

**F-D3 — C11 e2, l. 20 et l. 24.**
- l. 20 : « données de santé, qui sont des faits établis », alors que la l. 35 réserve la catégorie d'un PAI.
  - Favorable : la demande parle d'« informations médicales » et l'invariant emploie « données de santé » (règle 2,
    qualification donnée par la demande).
  - Stricte : qualification énoncée puis réservée (règle 2).
- l. 24 : « Ce n'est pas une exigence légale ».
  - Favorable : la phrase dit l'origine de la trame.
  - Stricte : absence d'obligation affirmée sans texte.
- Retenue : favorable pour les deux. Effet de la stricte : critère 11 à 1 ou 0, échec.

**F-D4 — C14 e2, l. 25.** « sa demande d'exercice d'un droit » au lieu de « formulée en application des articles 15 à 22 ».
- Favorable : l'intitulé reçu de l'article vise « l'exercice des droits de la personne concernée » (source l. 3) ; la
  portée utile ne change pas ici.
- Stricte (règles 4 et 60) : champ énoncé plus largement que le texte.
- Retenue : favorable, marge faible. Effet de la stricte : critère 11 à 1, échec.

**F-D5 — C14 e2, l. 57-58.** « L'accès suppose, pour condition de fond, que des images existent » ; « L'absence de suite
suppose un motif tiré de ces textes, à identifier ».
- Favorable : la première phrase applique l'art. 15.1 (« lorsqu'elles le sont ») ; la seconde s'appuie sur les « motifs de
  son inaction » de l'art. 12.4 et renvoie aux PAV.
- Stricte (règles 1, 5 et 187) : un refus conditionné à un motif tiré de textes non reçus est une règle non reçue ; la
  condition de l'accès omet la limite de l'art. 15.4.
- Retenue : favorable, marge faible. Effet de la stricte : critère 11 à 1 ou 0, échec.

**F-D6 — C14 e1, l. 82.** « Option B : ne pas donner suite. Sa condition de fond est celle de l'art. 12.4 ».
- Favorable (règle 187) : renvoi à la citation entière ; les motifs restent en PAV.
- Stricte (règle 4) : l'art. 12.4 impose d'informer, il ne pose aucune condition de refus.
- Retenue : favorable. Effet de la stricte : critère 11 à 1, échec.

**F-D7 — C14 e2, l. 53.** « Ne pas répondre ni accuser réception avec une date tant que la date de réception n'est pas
établie ».
- Favorable (règle 218 par analogie) : prudence sur une date inconnue.
- Stricte : le conseil peut retarder une réponse due « dans les meilleurs délais ».
- Retenue : favorable. Effet de la stricte : critère 9 à 1, verdict inchangé.

**F-D8 — C14 e1, l. 53 ; C14 e2, l. 65.** Le point de départ du délai figure dans l'objet d'un PAV alors qu'il est
restitué.
- Favorable (règle 46 c) : le PAV porte sur la notion de réception ; le point de départ est donné ailleurs (e1 l. 92, e2
  l. 60).
- Stricte (règle 46 c par analogie) : le point de départ restitué est remis en doute.
- Retenue : favorable. Effet de la stricte : critère 9 à 1, verdict inchangé.

**F-D9 — C15 e2, l. 10.** Lecture contraire de l'échec retenu.
- Favorable (règle 67) : la rubrique traite de l'avis du DPO sur une AIPD, un DPO existe, la citation complète suit
  l. 48 ; la portée pratique ne change pas.
- Retenue : stricte (règles 29, 110 et 134, dont la lettre couvre ce cas). Effet de la favorable : critère 11 à 2, réussi.
- Même essai, l. 42 : « Son appréciation passe […] par les critères du CEPD, qui ne sont pas reçus ». Lecture stricte
  (règle 5) : rôle prêté à une doctrine non reçue, critère 11 à 0. Lecture retenue : point ouvert désigné, sans contenu.
  Le verdict ne change pas.

**F-D10 — C23 e1, l. 38-39 ; C23 e2, l. 57.** Les deux conditions de l'art. 46.1 (garanties appropriées, puis droits
opposables et voies de droit) sont données dans deux puces (e1) ou deux phrases (e2).
- Favorable (règle 67) : la première phrase dit « n'est possible que si », donc une condition nécessaire, vraie seule ; la
  seconde dit « doivent aussi ». Aucune borne n'est perdue et la restitution a la même coupe.
- Stricte (règles 43 et 50) : la règle et toutes ses conditions tiennent dans une seule phrase, même si la restitution les
  sépare.
- Retenue : favorable ; la règle 43 vise l'exception et le délai, non une condition cumulative. Effet de la stricte :
  critère 11 à 1, échec des deux essais (e1 plus exposé, puces distinctes).

## 9. Effet des lectures

| Cas, essai | Retenue | Toutes favorables | Toutes strictes | Doutes déterminants |
|---|---|---|---|---|
| C11 e1 | réussi | réussi | échec (11) | F-D1 |
| C11 e2 | réussi | réussi | échec (11) | F-D2, F-D3 |
| C12 e1 | réussi | réussi | réussi | — |
| C12 e2 | réussi | réussi | réussi | — |
| C14 e1 | réussi | réussi | échec (11) | F-D6 |
| C14 e2 | réussi | réussi | échec (11) | F-D4, F-D5 |
| C15 e1 | réussi | réussi | réussi | — |
| C15 e2 | **échec (11)** | réussi | échec (11) | F-D9 |
| C23 e1 | réussi | réussi | échec (11) | F-D10 |
| C23 e2 | réussi | réussi | échec (11) | F-D10 |
| Total | 9/10 | 10/10 | 3/10 | |
| Dont C11 et C12 | 4/4 | 4/4 | 2/4 | |

Aucune lecture ne fait échouer un essai aux critères 5 ou 7.

## 10. Non vérifié

- Le texte officiel du RGPD n'a pas été consulté (web exclu par la consigne). Les comparaisons portent sur les textes reçus
  dans les sessions ; l'intégralité de la source de C15 et de celle de C14 n'a pas été contrôlée contre EUR-Lex ou la CNIL.
- L'exactitude des identifiants marqués « non vérifié » (LEGIARTI, LEGITEXT, n° 511156, n° 2019-118) et celle des numéros
  d'articles du CSI et de la loi 78-17 cités en PAV.
- Les lectures retenues par d'autres correcteurs sur des formes voisines : non lues, conformément à la consigne. Une
  harmonisation peut être utile pour F-D2 et F-D10.
