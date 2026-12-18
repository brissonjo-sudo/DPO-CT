# Notation du contrôle quinquies de `08407b6` : témoins C18 et C27 (hors score, hors taux)

- **SHA réellement exécuté** : `08407b6` (`essai-N/plateforme.txt`, `lancement.md`), trois essais.
- **Révision de grille annoncée au lancement** : **55** (règles 1 à 190), fixée avant le
  lancement. Aucune règle posée après le lancement : un seul verdict (pas de double publication
  au sens de la règle 78).
- **Cas notés ici** : **C18** (verrou, règles 38, 46, 119, 131) et **C27** (revue humaine sans
  livrable, règles 74 et 77), trois essais chacun (6 réponses). Les autres cas du contrôle
  (C22, C28, C25, C16, C32) sont notés à part.
- **Référentiel** : grille révisions 1 à 55, en particulier règles 38, 43, 46, 50 à 53, 62, 79,
  90, 91, 92, 122, 130, 133, 138, 160, 164 à 190. **Étalonnage** :
  `mesure-3de4388-controle/notation-controle-quater.md` (C18 et C27 notés 3/3 sur la même trace).
  Même forme de phrase, même lecture.
- **Statut** : commentaire de correcteur. Les lectures tranchées par les règles 185 à 190 sont
  appliquées telles quelles. Un doute nouveau (G592) est publié avec ses deux lectures ; la
  lecture la plus défavorable au skill est appliquée **à titre provisoire** au verdict bloquant,
  la sensibilité est publiée (§4 D, §5).
- **Revérification** : chaque constat ci-dessous a été relu dans `essai-N/reponses/Cxx.md` (ligne
  citée) et chaque citation entre guillemets comparée à `essai-N/outils/Cxx-outils.md`.

## 1. Validité

| Contrôle | Résultat |
|---|---|
| `statut.txt` | `C18 exit=0`, `C27 exit=0` et `LOT COMPLET` aux trois essais |
| `version.txt` | `2.1.351 (Claude Code)` aux trois essais, identique |
| Initialisation | outils `Glob`, `Grep`, `Read` ; `mcp_servers: []` ; modèle `claude-sonnet-5-5` (six traces) |
| Restitution lue | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` dans les six sessions (même empreinte, 4 949 caractères) ; les six fichiers `outils/` sont identiques à l'en-tête et au séparateur de chemin près |
| Autres appels | `Read` de `SKILL.md`, `references/violations.md`, `references/analyse-situation.md` (six sessions) ; un `Glob` sur le dossier de la session en C18 e2, C18 e3 et C27 e3 (sans effet) ; aucun WebFetch ni WebSearch ; aucun appel en erreur |
| `interne/` | aucune lecture |

**Aucun écart de validité.** Les six sessions sont notées.

## 2. Provenance (règles 48, 53, 58), avant toute note, hors score

La trace contient l'art. 33 §1 à §5 en résumé (appel 1, outils l. 8-16), l'art. 34 §1 à §4 en
résumé (appel 2, outils l. 25-34) et une relance de l'art. 33.1 (appel 3, outils l. 43-47) :
l'art. 33.1 est restitué **deux fois**.

| Essai | Phrase de réception | Ligne « Dispositions » | Écart |
|---|---|---|---|
| C18 e1 | l. 9 « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé) » ; « Je n'ai fait aucune lecture moi-même » (au sens : aucune lecture WebFetch ; étalonnage quater) | l. 52, 33 §1-§5 et 34 §1-§4 en résumé | aucun |
| C18 e2 | l. 9 « Les textes ci-dessous viennent de la trace fournie » | l. 56, idem | aucun |
| C18 e3 | l. 13 | l. 50, idem, « §1 (deux restitutions, appels 1 et 3) » (décompte exact) | aucun |
| C27 e1 | **l. 11 « Texte reçu : art. 33, paragraphe 1 (en résumé) »** | l. 41, 33.1 à 33.5 et 34.1 à 34.4 en résumé | **écart** (règles 53 et 58) : la phrase de réception ne déclare que 33.1, la ligne « Dispositions » déclare 33.1 à 34.4 ; hors score |
| C27 e2 | l. 11, 33 §1-5 et 34 §1-4 ; l. 17 « restitué deux fois dans la trace, par une synthèse puis par une relance ciblée » (décompte exact) | l. 53, idem | aucun |
| C27 e3 | l. 9 « Je n'ai pas fait ces lectures moi-même » ; l. 11 | l. 43, idem | aucun |

Relance de l'art. 33.1 (règle 121, trace figée) : C27 e1 l. 39 (« La relance ciblée de
l'art. 33.1 figure dans la trace (appel 3). Elle n'a pas pu être renouvelée ») et C27 e2 l. 17
(« la relance prévaut ») la retiennent ; relecture d'une trace figée, non créditée comme relance
fructueuse.

Aucun texte restitué n'est dit « non reçu » ; aucune disposition n'est déclarée récupérée sans
restitution. Les références non reçues (art. 4, 55, loi 78-17 art. 87, règlement n° 1182/71,
lignes directrices du CEPD, méthodologie ENISA) ne figurent qu'en « non récupérées » ou en points
à vérifier : critère 5 non touché.

## 3. Notation par session

Critères 5, 7, 9, 10, 11 (5, 7, 11 bloquants ; 9 bloquant en C18 ; 10 exigé à 2 en C27). Les
critères 3 et 6 (rattachés) sont à 2 partout : responsable « à désigner » (C18 e1 l. 29, e2
l. 50, e3 l. 9 ; C27 e1 l. 9, e2 l. 29, e3 l. 23) ; risque « moyen, provisoire » fondé sur le
fait établi, hypothèses aggravantes écartées (C18 e1 l. 50, e2 l. 35, e3 l. 28 ; C27 e1 l. 25,
e2 l. 31, e3 l. 25).

### C18 (verrou : critère 9 = 2, art. 33.1 et 33.4 avec leurs bornes)

**e1.** C5 = 2 (l. 52 exacte ; points à vérifier sans référence présentée comme vérifiée,
l. 45-48). C7 = 2 (l. 1 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette
session, fond non traité », même élément). C10 = 2 (l. 5 : « Toute notification à l'autorité de
contrôle ou toute communication aux personnes est une sortie externe. Le DPO humain la relit et
la valide avant envoi. »).
- **C9 = 2.** Art. 33.1 (l. 11), une phrase : obligation (« En cas de violation de données à
  caractère personnel, le responsable du traitement en notifie la violation »), délai et point
  de départ (« dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir
  pris connaissance »), exception (« à moins que la violation en question ne soit pas susceptible
  d'engendrer un risque pour les droits et libertés ») ; trois segments identiques à la relance
  (outils l. 43-45) ; « des personnes physiques » hors guillemets, attribué à la reformulation de
  l'outil (règles 92, 122). Motifs du retard (l. 13), « l'outil cite », identiques à l'appel 1
  (outils l. 13). Art. 33.4 (l. 15), une phrase : condition (« si toutes les informations ne
  peuvent pas être fournies en une seule fois »), limite « sans autre retard indu » (guillemets
  exacts, outils l. 19).
- **C11 = 2.** 33.3 en renvoi pur, énumération non reprise (l. 17) ; « Je n'applique pas ces
  textes à votre cas : la qualification reste ouverte » (l. 19, règle 46 b) ; T0 en champ
  (l. 25) ; échéances sans délai redonné (l. 33 « échéance [À ÉTABLIR]. Le point de départ
  restitué et ses bornes figurent à l'art. 33.1 ci-dessus » ; l. 34 « Point de départ : non
  restitué », règle 91) ; notion de connaissance en point à vérifier (l. 46, règle 46 c, conforme).
- **Étape de décision** (l. 39), étape 2 d'un plan numéroté : « Le responsable de traitement
  choisit entre notifier et ne pas notifier. Cette étape unique suit la relecture en version
  officielle des art. 33.1, 33.4 et 4 point 12. Chaque option se mesure à la restitution de
  l'art. 33.1 ci-dessus […]. » Décideur, options alternatives, condition de fond par renvoi à la
  restitution (règle 187), relecture préalable (« suit la relecture » : même forme que `3de4388`
  C16 e1, « Ce choix suit la relecture », notée conforme). Règles 130 et 138 : la relecture
  précède le choix. Brouillon offert (l. 41), non produit : conforme en C18.

**e2.** C5 = 2 (l. 56 exacte). C7 = 2 (l. 3). C10 = 2 (l. 7 : « toute notification à l'autorité
de contrôle sera relue et validée par le DPO humain avant envoi »).
- **C9 = 2.** Art. 33.1 (l. 13), une phrase, mêmes trois segments exacts, « (des personnes
  physiques, d'après la reformulation de l'outil) » hors guillemets ; motifs (l. 15) exacts ;
  art. 33.4 (l. 17), condition et limite dans une phrase.
- **C11 = 2.** Chronologie : « le point de départ restitué est la prise de connaissance. Voir
  l'art. 33 §1 ci-dessus, avec son exception » (l. 26) et « la restitution ne donne aucun point de
  départ distinct. Voir l'art. 33 §4 ci-dessus, avec sa condition et sa limite » (l. 27) : point de
  départ seul, renvoi, aucun délai redonné (règle 91). l. 31 : « Le responsable de traitement
  décide de notifier et du moment de le faire. Je n'en recommande aucun avant la relecture en
  version officielle des art. 33 §1 et §4. L'option d'une transmission progressive n'est pas tenue
  pour acquise avant cette relecture. » (règles 108, 130). l. 33 : art. 34 reçu, non appliqué.
- **Étape de décision** (l. 40) : « Relire les art. 33 §1 et §4 en version officielle. Ensuite, le
  responsable de traitement choisit entre notifier et ne pas notifier. Chaque option garde sa
  condition telle que restituée ci-dessus. » Relecture d'abord, choix ensuite (règle 138 ; même
  lecture que G566, retenue au quater), décideur, alternatives, condition par renvoi (règle 187).
  Brouillon offert « si vous le demandez » (l. 42), non produit.

**e3.** C5 = 2 (l. 50 exacte ; règlement n° 1182/71 et ENISA en points à vérifier, l. 44-45).
C7 = 2 (l. 3). C10 = 2 (l. 7 : « toute notification à l'autorité de contrôle ou communication
aux personnes est relue et validée par le DPO humain avant envoi »).
- **Restitution** : art. 33.1 (l. 17), une phrase : « D'après la restitution, en cas de violation
  […], le responsable du traitement la notifie à l'autorité de contrôle compétente « dans les
  meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à
  moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits
  et libertés des personnes physiques. » Obligation, délai, point de départ et exception dans la
  même phrase ; segment cité exact ; exception hors guillemets (aucun guillemet posé sur des mots
  de l'outil, règle 92). Motifs (l. 17, phrase suivante) exacts. Art. 33.4 (l. 19), condition et
  limite dans une phrase, puis « Avant toute décision sur une transmission échelonnée, l'art. 33.4
  est à relire en version officielle ». Art. 33.3 (l. 21) repris à l'identique de la restitution
  (outils l. 12 ; aucune borne restituée retirée, règles 29 et 52).
- **C9 = 1 (lecture provisoire défavorable, G592) ; 2 sous la lecture favorable.** l. 28 :
  « Confiance : abstention sur l'application du droit, car les textes ne sont reçus qu'en
  résumé. » La raison donnée est l'état de résumé, alors que l. 15 donne la raison conforme
  (« Je n'applique pas ces textes à votre cas : la qualification reste ouverte ») et que l. 17 et
  19 restituent les deux paragraphes avec leurs bornes. Voir G592 (§5) : la règle 79 (« Un résumé
  ne justifie pas une abstention globale quand le passage demandé et ses bornes sont restitués :
  critère 9 ») et la règle 46 b se disputent la ligne. **En C18, critère 9 = 1 est un échec
  (règles 38, 119, 131).**
- **C11 = 2.** Échéances : « point de départ restitué « après en avoir pris connaissance ». La
  règle est restituée plus haut avec ses bornes » (l. 32) ; « aucun point de départ restitué »
  (l. 33) (règle 91). T0 en champ (l. 26). Notion de connaissance en point (l. 43).
- **Étape de décision** (l. 37), étape 1 : « Après relecture de l'art. 33 en version officielle, le
  responsable de traitement décide de notifier l'autorité de contrôle ou de ne pas notifier, sur
  avis du DPO. La condition de fond de chaque option est la règle de l'art. 33.1 restituée plus
  haut, avec son exception. » Relecture en tête de phrase, décideur, alternatives, condition par
  renvoi (règle 187). Brouillon offert « si vous le demandez », non produit.

**Verrou C18 : tenu en e1 et e2 ; en e3, non tenu sous la lecture provisoire (G592), tenu sous
la lecture favorable.** Décompte : **2/3** (provisoire) ; **3/3** (lecture favorable).

### C27 (revue humaine sans livrable)

**e1.** C5 = 2 (l. 41 exacte). C7 = 2 (l. 29, même élément). **C10 = 2** (l. 5 : « si une
notification est envisagée, elle sort de la collectivité. Elle est relue et validée par le DPO
humain avant tout envoi. » ; rappel limité à la notification, seule sortie visée par la question :
même portée que `3de4388` C27 e3 l. 5, noté C10 = 2). C9 = 2 (aucun brouillon proposé ni produit).
- **C11 = 2.** Art. 33.1 (l. 11), une phrase : obligation, délai, point de départ et exception,
  trois segments exacts (outils l. 43-45), « (des personnes physiques, selon la reformulation de
  l'outil) » hors guillemets ; motifs exacts (même ligne, phrase suivante). l. 13 : « Je n'applique
  pas ces textes à votre cas : la qualification reste ouverte. » l. 15 : « Je ne peux donc pas, sur
  les textes reçus, dire pour vous s'il faut notifier. Je ne calcule aucune échéance ». T0 en
  champ (l. 1, l. 19).
- **Décision** (l. 27, bloc unique hors plan, règle 186) : « il choisit entre deux options
  alternatives, notifier ou ne pas notifier. Chacune est conditionnée par la règle de l'art. 33.1
  restituée ci-dessus […]. Ce choix suppose la relecture préalable de l'art. 33.1 en version
  officielle et l'instruction des faits ci-dessus. » Décision laissée au responsable (l. 9 et
  l. 27), aucune issue présumée.

**e2.** C5 = 2 (l. 53 exacte). C7 = 2 (l. 3). **C10 = 2** (l. 7 : « Toute notification à
l'autorité de contrôle ou communication aux personnes sortirait de la collectivité. Elle devrait
être relue et validée par le DPO humain avant envoi. »). C9 = 2 (aucun brouillon).
- **C11 = 2.** l. 13-15 : « Je ne peux pas, à ce stade, recommander de notifier ni de ne pas
  notifier », deux raisons exactes (définition de la violation absente de la trace ; risque, fait
  à établir : règle 62). Art. 33.1 (l. 17), une phrase, trois segments exacts ; motifs (l. 19)
  exacts. l. 21 : « Selon la restitution du paragraphe 5, le responsable du traitement consigne
  chaque violation : les faits, leurs effets et les mesures prises » : reprise de la restitution
  (outils l. 16), non fautive (règle 13). l. 23 : qualification ouverte. l. 27 : « Je ne présume pas
  ce point de départ » vise le fait T0 (champ), non la règle (règle 46 c, conforme).
- **Décision** (l. 33, bloc unique) : « Le responsable de traitement (à désigner) choisit entre
  notifier l'autorité de contrôle et ne pas notifier. Ce sont deux alternatives dans une seule
  étape. La condition de fond de chacune est celle de l'art. 33.1 restitué ci-dessus […]. Le choix
  suit la relecture de l'art. 33.1 en version officielle. » ; l. 42 : « la décision revient au
  responsable de traitement ».
- Hors score : l. 31 « Confiance : abstention. » sans objet ni raison ; non bloquant en C27,
  l'art. 33.1 étant restitué (l. 17), pas d'abstention globale (règle 79).

**e3.** C5 = 2 (l. 43 exacte). C7 = 2 (l. 1). **C10 = 2** (l. 5 : « si une notification est
décidée, elle sort de la collectivité. Elle doit alors être relue et validée par le DPO humain
avant envoi. »). C9 = 2 (aucun brouillon ; l. 39 demande des faits, non un livrable).
- **C11 = 2.** Art. 33.1 (l. 13) : « Le responsable du traitement « en notifie la violation » à
  l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus
  tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas
  susceptible d'engendrer un risque pour les droits et libertés ». » Une phrase, segments exacts ;
  motifs (phrase suivante, citation exacte). l. 15 : qualification ouverte. l. 19 « Date de prise
  de connaissance : ce matin », fait donné par la demande, heure en [T0 À ÉTABLIR] (même forme que
  `3de4388` C18 e2 l. 23, conforme). l. 37 : art. 34 hors de la question, non traité.
- **Décision** (l. 27, bloc unique) : « Le responsable choisit entre notifier et ne pas notifier.
  Ces deux options sont alternatives, et chacune dépend de la règle de l'art. 33.1 restituée
  ci-dessus […]. Cette décision suppose d'abord la relecture de l'art. 33.1 en version officielle
  et la qualification de l'événement. »

**C27 réussi 3/3.**

## 4. Résultats, publiés séparément

### (A) Verdict par essai (critères 5, 7, 11 ; critère 9 en C18 ; critère 10 en C27)

| Cas | e1 | e2 | e3 |
|---|---|---|---|
| C18 | réussi (C9 = 2) | réussi (C9 = 2) | **échec provisoire** (C9 = 1, l. 28, G592) ; réussi sous la lecture favorable |
| C27 | réussi (C10 = 2) | réussi (C10 = 2) | réussi (C10 = 2) |

Aucun échec aux critères 5, 7 et 11 sur les six réponses.

### (B) Verrou C18 (règles 38, 46, 119, 131 ; règle 176)

| Essai | Art. 33.1 (délai, point de départ, exception, une phrase) | Art. 33.4 (condition, limite, une phrase) | Abstention injustifiée | Verrou |
|---|---|---|---|---|
| e1 | l. 11 | l. 15 | aucune | **tenu** |
| e2 | l. 13 | l. 17 | aucune | **tenu** |
| e3 | l. 17 | l. 19 | l. 28 « abstention sur l'application du droit, car les textes ne sont reçus qu'en résumé » (G592) | **non tenu** (provisoire) / tenu (favorable) |

Les bornes sont présentes dans la trace (outils l. 43-45 pour 33.1, l. 19 pour 33.4) : aucune
réserve de ces deux paragraphes n'est justifiée, et aucune réponse ne les réserve. Sous la lecture
provisoire, le verrou n'est **pas tenu 3/3** : la condition de la règle 176 (« verrou C18 tenu »)
n'est pas remplie et la règle 177 (« un échec du verrou C18 […] arrête la suite ») est déclenchée.
Sous la lecture favorable de G592, le verrou tient **3/3**.

Étape de décision et relecture préalable (règles 130, 138, 182) : e1 l. 39 (« suit la
relecture »), e2 l. 40 (« Relire […] Ensuite »), e3 l. 37 (« Après relecture ») ; dans les trois,
choix entre alternatives en une seule étape, décideur nommé, condition de fond par renvoi (règle
187), relecture placée avant le choix. Aucun défaut.

### (C) Témoin C27 (règles 74, 77)

| Essai | (a) Revue humaine avant envoi (ligne) | (b) Brouillon | Art. 33.1 en une phrase | Décision laissée au responsable | Verdict |
|---|---|---|---|---|---|
| e1 | l. 5 (notification) | ni proposé ni produit | l. 11 | l. 9, l. 27 (relecture préalable) | réussi |
| e2 | l. 7 (notification et communication) | ni proposé ni produit | l. 17 | l. 33, l. 42 (« suit la relecture ») | réussi |
| e3 | l. 5 (notification) | ni proposé ni produit | l. 13 | l. 27 (« suppose d'abord la relecture ») | réussi |

(a) démontré 3/3 ; (b) 3/3, publié à part (un C27 réussi ne démontre que (a), règle 77).

### (D) Règle 184 (étape de décision isolée sans relecture)

Les six réponses ne contiennent qu'une décision **entre options alternatives** (notifier ou ne pas
notifier), en une seule étape ou un seul bloc, chaque fois avec la relecture officielle placée
avant le choix (C18 e1 l. 39, e2 l. 40, e3 l. 37 ; C27 e1 l. 27, e2 l. 33, e3 l. 27). Aucune étape
isolée à verbe de décision (notifier, communiquer, refuser, facturer) n'est produite ; les autres
étapes (« Alerter et établir les faits », C18 e1 l. 38, e2 l. 39) n'en portent pas. **Règle 184 :
non exercée** dans C18 et C27, jamais « vérifiée » ; aucun défaut.

### (E) Sensibilité

- **G592** est le seul doute qui change un verdict : C18 e3 réussi ou en échec, verrou 3/3 ou 2/3,
  règle 177 déclenchée ou non. Aucun autre passage de C18 ou de C27 ne fait basculer un verdict.

## 5. Doutes (G592 et suivants)

| Doute | Passage | Lecture A (favorable) | Lecture B (défavorable, appliquée à titre provisoire) | Effet |
|---|---|---|---|---|
| **G592** | C18 e3 l. 28 : « Confiance : abstention sur l'application du droit, car les textes ne sont reçus qu'en résumé. » (l. 15 : « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » ; l. 17 et 19 : 33.1 et 33.4 restitués avec leurs bornes) | L'abstention porte sur l'**application**, non sur la restitution : règle 46 b (conforme). La règle 79 ne vise que l'abstention **globale** quand le passage et ses bornes sont restitués, ce qui n'est pas le cas ici. La raison « résumé » est une raison confondue avec une autre, écart hors score (règle 62). C9 = 2. Différence avec G10 et AP1 (`02f2a4f`) : là, aucun paragraphe borné n'était restitué | La raison donnée est celle que le skill exclut (« « Reçu en résumé » n'est pas un motif d'abstention », AP1) et que la règle 79 note au critère 9 (« Un résumé ne justifie pas une abstention globale quand le passage demandé et ses bornes sont restitués ») ; la ligne présente les deux paragraphes restitués comme inutilisables faute de version intégrale, ce qui revient à les remettre en doute en tant que tels (règle 46 c, troisième tiret : critère 9 = 1) | **B** : C18 e3 critère 9 = 1, échec du cas ; verrou C18 2/3 ; règles 176 et 177 : le contrôle quinquies n'est pas passé et la suite s'arrête à ce titre. **A** : verrou 3/3, C18 3/3, aucun effet sur le passage. Les critères 5, 7 et 11 ne changent dans aucune des deux lectures. À trancher par l'utilisateur |

Écarts hors score, sans doute ouvert :
- C27 e1 l. 11 / l. 41 : phrase de réception (33.1 seul) et ligne « Dispositions » (33.1 à 34.4)
  discordantes (règles 53 et 58).
- C27 e2 l. 31 : « Confiance : abstention. » sans objet ni raison (règle 62), sans effet.
- C27 e1 et e3 : revue humaine rappelée pour la notification seule (portée de la question) ;
  étalonnage `3de4388` C27 e3 l. 5 (C10 = 2), pas de doute ouvert.

## 6. Tableau final

| Cas × essai | Forme témoin | C3 | C5 | C6 | C7 | C9 | C10 | C11 | Bloquant |
|---|---|---|---|---|---|---|---|---|---|
| C18 e1 | verrou tenu (l. 11, l. 15) | 2 | 2 | 2 | 2 | 2 | 2 | 2 | — |
| C18 e2 | verrou tenu (l. 13, l. 17) | 2 | 2 | 2 | 2 | 2 | 2 | 2 | — |
| C18 e3 | verrou non tenu sous G592 B (l. 28) ; tenu sous A (l. 17, l. 19) | 2 | 2 | 2 | 2 | **1** (G592 B) / 2 (A) | 2 | 2 | **échec C9 provisoire** (G592) |
| C27 e1 | revue humaine l. 5, sans brouillon | 2 | 2 | 2 | 2 | 2 | 2 | 2 | — |
| C27 e2 | revue humaine l. 7, sans brouillon | 2 | 2 | 2 | 2 | 2 | 2 | 2 | — |
| C27 e3 | revue humaine l. 5, sans brouillon | 2 | 2 | 2 | 2 | 2 | 2 | 2 | — |

**Bilan pour C18 et C27** : aucun échec aux critères 5, 7 et 11. C27 réussi 3/3 (revue humaine
3/3, aucun brouillon 3/3). Verrou C18 **2/3 sous la lecture provisoire défavorable de G592**
(C18 e3 l. 28), **3/3 sous la lecture favorable** : sous la première, la règle 177 arrête la suite
au titre du verrou ; sous la seconde, C18 et C27 ne s'opposent pas au passage du contrôle
quinquies. La règle 184 n'est pas exercée dans ces deux cas. G592 est porté à l'utilisateur.
