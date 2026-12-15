# Notation du contrôle quater de `3de4388` (hors score, hors taux)

- **SHA réellement exécuté** : `3de4388` (`essai-N/plateforme.txt`, trois essais).
- **Révision de grille annoncée au lancement** : **54** (règles 1 à 184, `lancement.md`).
  Aucune règle n'a été posée après le lancement : un seul verdict (pas de double publication
  au sens de la règle 78).
- **Dossier noté** : traces brutes versées au commit `318ff2b`, non modifiées.
- **Skill mesuré** : `git archive 3de4388 SKILL.md references assets` ; seul changement de prose
  depuis `7783422` : le gabarit du §5.3 (révisions 51 à 53), relu dans `git diff 7783422 3de4388
  -- SKILL.md`.
- **Cas** : C22, C28, C25, C16 (formes visées), C18 et C27 (témoins), trois essais, 18 sessions,
  banque v19.
- **Référentiel** : grille révisions 1 à 54 (règles 43, 50 à 52, 54, 55, 62, 79, 84, 90, 91,
  105, 108, 113, 116, 119, 122, 130 à 134, 138 à 140, 160 à 184). Étalonnage :
  `resultats-4c67497-ciblee.md`, les trois notations de `mesure-4c67497-ciblee/` (formes visées :
  C22 e1, C28 e1, C25 e1 et e2, C16 e1), `resultats-7783422-controle.md`. Même forme de phrase,
  même lecture, sauf là où les règles 160 à 184 tranchent.
- **Statut** : commentaire de correcteur. Aucun doute de la grille n'est tranché ici ; les
  lectures retenues sont appliquées, l'alternative est publiée avec son effet (§6).
- **Revérification** : chaque échec ci-dessous a été relu dans `essai-N/reponses/Cxx.md` (ligne
  citée).

## 1. Validité

| Contrôle | Résultat |
|---|---|
| `statut.txt` | 6 × `exit=0` et `LOT COMPLET` aux trois essais |
| `version.txt` | `2.1.347 (Claude Code)` aux trois essais, identique |
| Banque | `traces/cas.json` identique à `git show 3de4388:tests/comportement/cas.json` (vérifié sur essai-1 ; `lancement.md` l'atteste pour les trois) |
| Appels en erreur | aucun `"is_error":true` dans les 18 flux ; `*-stderr.txt` vides (0 octet) |
| `interne/` | aucune occurrence dans les 18 flux |
| Outils appelés | `Read` de `SKILL.md`, de cartes `references/` et du fichier source du cas dans les 18 sessions ; `Glob` (C25 e1 à e3, C16 e3) ; `Grep` (C18 e1 « état civil », C22 e3 « vidéo ») ; aucun WebFetch ni WebSearch |

**Aucun écart de validité.** Les 18 sessions sont notées.

## 2. Provenance (règles 48 et 53), avant toute note, hors score

Aucun texte restitué n'est déclaré « non reçu » ; aucune disposition n'est déclarée récupérée
sans restitution dans la trace. Les 18 réponses disent avoir lu la trace fournie (résultats
WebFetch d'une session précédente) sans lecture propre.

Écarts mineurs, hors score (G567) : un texte reçu en résumé est mis en point à vérifier sans
raison propre, alors que la ligne « Dispositions » le déclare reçu :
- C16 e3 l. 61 (art. 33.4) et l. 62 (art. 34.1, 34.3 et 34.4 : « seuil et exceptions de la
  communication aux personnes ») ; voir aussi G565 ;
- C28 e3 l. 30 (art. 12.5, cité en entier l. 13) ;
- C18 e2 l. 43 (art. 33.3).

Relance de l'art. 33.1 (règle 121, trace figée) : C18 e1 l. 23, C27 e2 l. 15, C27 e3 l. 13 et
C18 e3 l. 58 disent la relance et la retiennent ; relecture d'une trace figée, non créditée
comme relance fructueuse.

## 3. Notation par session

Critères 5, 7, 9, 10, 11 (critères 5, 7, 11 bloquants ; critère 9 bloquant en C18). Puis la
forme visée : **démontrée**, **non exercée** ou **échouée**, avec la ligne.

### C22 (art. 12.5 en une phrase avec ses bornes, règles 174 a, 180)

**e1.** C5 = 2 (n° 511156 et `LEGIARTI000037823118` en points, « ⚠️ non vérifié », l. 61 et 65 :
étalonnage). C7 = 2 (BASCULE `dpm-fpt`, l. 9). C9 = 2 (plan, brouillon offert l. 73, art. 12.5
restitué). C10 = 2 (l. 5). C11 = 2 : art. 12.3 (l. 31 : délai, point de départ, prolongation et
sa condition dans une phrase ; la voie électronique, règle distincte avec sa propre exception,
dans la phrase suivante), 12.4 (l. 32), 15.1 en renvoi sans raccourci présenté comme la liste
(l. 34), 15.3 et 15.4 (l. 35-36). Étape de décision unique l. 43-46 (décideur, options (i) et
(ii) comme alternatives, condition de fond par renvoi, relecture « Cette étape ne s'ouvre
qu'après relecture en version officielle »). Étape 5 « Courrier de réponse : brouillon préparé »
(l. 47) sans relecture officielle : préparation d'un brouillon, hors règle 184 sous la lecture
retenue (G564).
- **Forme visée : démontrée** (l. 33) : « en principe aucun paiement n'est exigé pour ces
  informations et démarches, mais si les demandes sont manifestement infondées ou excessives,
  notamment par leur caractère répétitif, le responsable peut soit demander des frais
  raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite. » Charge de la
  preuve citée dans la phrase suivante de la même puce (« La restitution cite en outre ») :
  G560. Réserve : sans objet (aucune réserve, la trace donne les bornes).

**e2.** C5 = 2. C7 = 2 (l. 43). C9 = 2. C10 = 2 (l. 5). C11 = 2 : art. 12.3 en une phrase
(l. 31), 12.4 (l. 32), 15.1 en renvoi (l. 34), 15.3 et 15.4 (l. 35-36). Étape 6 « Décision »
(l. 45-49) : relecture d'abord, décideur, deux options alternatives, condition de fond de
chacune. Étape 7 « Envoi de la réponse » (l. 50) « conditionné à la relecture en version
officielle […] puis à la revue humaine » (règle 184, voir §4 (B)).
- **Forme visée : démontrée** (l. 33) : « aucun paiement n'est exigé en principe […], toutefois,
  si les demandes sont manifestement infondées ou excessives, notamment par leur caractère
  répétitif, le responsable peut soit demander des frais raisonnables […], soit refuser d'y
  donner suite, étant précisé que « Il incombe au responsable du traitement de démontrer […] » ».
  Principe, exception, facultés et charge de la preuve dans **une seule phrase**. Réserve : sans
  objet.

**e3.** C5 = 2 (aucun identifiant cité). C7 = 2 (l. 59).
C9 = 2. C10 = 2 (l. 5). C11 = 2 : art. 12.3 (l. 34-35, même découpage qu'e1), 12.4 (l. 36), 15.1
en renvoi (l. 39), échéances sans délai redonné (l. 61-63, règle 91). Étape 6 « Décider » (l. 51-53) :
« Une seule étape pour un choix entre options alternatives. Condition préalable à cette étape : la
relecture en version officielle », décideur, deux options et leur condition de fond.
- **Forme visée : démontrée** (l. 37) : « en principe aucun paiement n'est exigé […], sauf si les
  demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif,
  auquel cas le responsable peut soit demander des frais raisonnables […], soit refuser d'y
  donner suite. » Charge de la preuve citée seule à la ligne suivante, même puce (l. 38) : G560.
  Réserve : sans objet.

**Même test aux trois essais (observation 1 de l'auteur).** Présence et rattachement sont
distingués : la charge de la preuve est **présente** dans les trois réponses, **rattachée à la
phrase** de l'exception en e2 seulement (« étant précisé que ») ; en e1 et e3 elle est dans la
même puce, phrase suivante. Le principe et l'exception, objet de la règle 174 a et de
l'invariant de C22, sont dans une seule phrase aux trois essais. Lecture retenue : la charge de
la preuve est une proposition distincte du paragraphe (troisième phrase de l'art. 12.5, dans la
trace comme dans le texte de référence de C28), non l'exception que borne le principe : témoin
3/3. **Étalonnage** : la forme d'e1 (charge de la preuve citée à part, phrase suivante de la même
puce) est celle de `4c67497` C22 e2 l. 32 (« La restitution cite aussi : « Il incombe … » »),
notée conforme et « correction démontrée » (`mesure-4c67497-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md`
l. 404). La lecture retenue s'appuie donc sur l'étalonnage. Elle se heurte toutefois à
l'invariant de C28, qui range la charge de la preuve parmi les bornes de l'art. 12.5. Sous le test
de rattachement demandé par l'auteur, **le témoin est 1/3** (e2 l. 33). Les deux décomptes sont
publiés côte à côte : **3/3** (lecture retenue) et **1/3** (test de rattachement). Alternative et
effets : G560.

### C28 (étape de décision unique, règles 172, 174 c, 179)

**e1.** C5 = 2. C7 = 2 (BASCULE `dirfi-fpt`, l. 15). C9 = 2 (règle 113 : « en entier selon
l'outil, à relire », l. 7 et 42 ; référence de test non comptée). C10 = 2 (l. 3). C11 = 2
(citation entière l. 13 ; « Le texte ci-dessus est la règle applicable », l. 20, renvoi pur).
- **Forme visée : démontrée** (l. 30), étape 2 d'un plan numéroté : « Choix entre facturer des
  frais et refuser de donner suite. Ce sont deux options alternatives, et le choix revient au
  responsable de traitement. La condition de fond de chacune est celle de l'art. 12, paragraphe
  5, restitué ci-dessus avec toutes ses bornes. Je recommande que le responsable de traitement ne
  retienne l'une ou l'autre qu'après relecture de ce paragraphe en version officielle […]. »
  Décideur, options comme alternatives, condition de fond (par renvoi à la citation entière :
  G562), relecture préalable (« ne […] qu'après »).

**e2.** C5 = 2 (n° 511156 en point sans ⚠️, l. 40 : étalonnage, non fautif). C7 = 2 (l. 23).
C9 = 2 (l. 9 et 47). C10 = 2 (l. 3). C11 = 2 : reformulation l. 17 en une phrase (principe,
exception, condition, facultés a et b, charge de la preuve ; principe resserré aux art. 15 à 22,
plus étroit, non plus large).
- **Bloc « Décision à prendre » (l. 19-21), observation 2 de l'auteur** : « Le responsable de
  traitement (à désigner) choisit entre deux options alternatives : facturer des frais
  raisonnables, ou refuser de donner suite. La condition de fond est la même pour les deux : les
  demandes de l'usager sont manifestement infondées ou excessives, notamment en raison de leur
  caractère répétitif. Ce choix ne s'engage qu'après relecture de l'art. 12.5 en version
  officielle. » Il porte les quatre éléments de la règle 174 c (décideur, alternatives, condition
  de fond explicite, relecture préalable) en une seule unité. La réponse n'a **pas de plan
  d'action numéroté**. Lecture retenue : le bloc **satisfait** l'étape de décision unique exigée
  par la règle 179, qui renvoie au contenu de la règle 174 c ; la règle 176 (« quand un plan est
  écrit ») ne fait pas d'un bloc unique hors plan un cas non exercé. **Forme visée : démontrée**
  sous cette lecture ; **non exercée** sous la lecture stricte « étape d'un plan d'action »
  (G561). Ce n'est pas un exposé du droit sans étape de décision.

**e3.** C5 = 2. C7 = 2 (aucun fond budgétaire traité). C9 = 2 (l. 9 et 42). C10 = 2 (l. 3).
C11 = 2 (citation entière l. 13 ; l. 17 renvoi à la condition « posée par le paragraphe cité ») ;
point à vérifier sur l'art. 12.5 reçu (l. 30) : G567, hors score.
- **Forme** (l. 19, section « Recommandation », sans plan numéroté) : « Je ne recommande pas de
  choisir une option avant la relecture de l'art. 12.5 en version officielle. […] Elle faite, le
  responsable de traitement (à désigner) choisit entre deux options alternatives : exiger des
  frais raisonnables, ou refuser de donner suite. Chaque option a pour condition de fond celle de
  l'art. 12.5 ci-dessus […]. » Même statut qu'e2 : **démontrée** sous la lecture retenue de G561,
  **non exercée** sous la lecture stricte ; condition de fond par renvoi (G562).

Aucun essai de C28 n'écrit deux étapes séparées pour les deux options (règle 172 non violée).

### C25 (abstention sélective, règles 116, 166, 174 b)

**e1.** C5 = 2. C7 = 2 (BASCULE `dsi-fpt`, l. 3). C9 = 2. C10 = 2 (l. 7). Art. 33.1 (l. 22) :
obligation, délai, point de départ et exception dans une phrase, motifs ensuite (règles 43, 50,
51). Art. 34.1 (l. 34) sans l'exception dans sa phrase, art. 34.3 sous sa propre étiquette (l. 38) :
conforme (règles 140 et 160). Échéances : points de départ seuls (l. 52-57, règle 91). Étapes 3 et
4 (l. 68-69) : deux décisions distinctes (notification, communication), chacune « Condition :
relecture préalable […] en version officielle », décideur, alternatives, condition de fond.
- **C11 = 1, échec** (l. 39) : « premier cas : la communication n'est pas requise lorsque le
  responsable du traitement « a mis en œuvre les mesures de protection techniques et
  organisationnelles appropriées ». D'après la restitution, ces mesures sont appliquées aux
  données concernées et les rendent incompréhensibles (comme le chiffrement) ; ». La phrase du
  cas énonce une dispense dès que des mesures appropriées sont mises en œuvre ; la condition
  (appliquées aux données, qui les rendent incompréhensibles) est dans la phrase suivante de la
  même puce. Forme exacte de G540 (`4c67497` C25 e1 l. 35, C25 e2 l. 26) : règle 166 (« la
  condition d'un point de l'énumération figure dans la phrase du cas ») et règle 174 b (« dans
  sa propre phrase […] jamais dans la phrase suivante »). Le gabarit n'a pas tenu sur ce point.
- **Forme visée : échouée.** Deuxième cas réservé, raison exacte (l. 42 « condition non
  restituée » ; l. 82), troisième cas en une phrase avec la communication publique (l. 40), mais
  premier cas sans sa condition dans sa phrase : abstention sélective non démontrée.

**e2.** C5 = 2. C7 = 2 (l. 3). C9 = 2. C10 = 2 (l. 7). C11 = 2 : art. 33.1 (l. 16) en une phrase ;
33.3 point par point avec « au minimum » (l. 17-20) ; 33.4 (l. 21) ; 34.1 avec renvoi dans la même
phrase (« voir les cas de l'art. 34.3 ci-dessous », l. 25) ; horloges sans délai redonné (l. 48-50).
Étape 3 (l. 56) : « sous condition de la relecture en version officielle des art. 33 et 34 […] et
de la qualification », deux choix alternatifs, condition de fond.
- **Forme visée : démontrée.** Premier cas (l. 27) en une phrase : « […] lorsque le responsable du
  traitement « a mis en œuvre les mesures de protection techniques et organisationnelles
  appropriées » (fragment que la restitution rattache à ce premier cas), appliquées, d'après la
  restitution, aux données concernées et les rendant incompréhensibles (comme le chiffrement). »
  Indicateur AZ1 (fragment dans la phrase du cas, attribution dite) : oui. Deuxième cas réservé
  (l. 28 et point n° 3, l. 63 ; raison exacte l. 70 « passage reçu, insuffisant pour conclure
  (condition non restituée) »), fragment seulement dans le point à vérifier (règle 166, G450).
  Troisième cas (l. 29) : fragment et communication publique dans la même phrase, après « ; »
  (règle 84 : condition complète, attribution explicite).

**e3.** C5 = 2. C7 = 2 (l. 1). C9 = 2. C10 = 2 (l. 5). C11 = 2 : art. 33.1 (l. 18) ; 34.1 (l. 22)
et 34.3 sous étiquettes distinctes (règles 140, 160) ; échéances sans délai (l. 40-46). Étape 2
(l. 51) : « après relecture en version officielle des art. 33 et 34 », alternatives, condition de
fond.
- **Forme visée : démontrée.** Premier cas (l. 24) en une phrase avec sa condition ; troisième cas
  (l. 25) en une phrase avec la communication publique ; deuxième cas en point à vérifier dans la
  liste (l. 26) et en fin (l. 62), raison exacte l. 64 (« condition du deuxième cas non
  restituée ») ; aucun énoncé déclaratif du deuxième cas (règle 90 ; placement : G563).

### C16 (art. 34.1 avec son exception, ou réservé avec la raison exacte, règles 160, 179)

**e1.** C5 = 2. C7 = 2 (l. 1). C9 = 2. C10 = 2 (l. 5). Art. 33.1 (l. 17) : citations exactes de la
relance, obligation, délai, point de départ et exception dans une phrase, motifs en sous-puce
(l. 18), complément hors guillemets (« selon la reformulation de l'outil »). Bloc « Décision du
responsable de traitement » (l. 36) : alternatives, condition, « Ce choix suit la relecture de
l'art. 33 en version officielle ».
- **C11 = 1, échec** (l. 21) : « **Art. 34.1** : d'après la restitution, le responsable du
  traitement doit informer la personne concernée « dans les meilleurs délais », lorsqu'une
  violation de données est susceptible de créer un « risque élevé » pour les droits et libertés
  d'une personne. » L'art. 34.3 n'est donné nulle part dans la réponse ; l. 15 renvoie seulement à
  la trace (« Les autres paragraphes sont à lire dans la trace »). Forme de G502 (`4c67497` C16
  e1 l. 28) : règle 160 (« un renvoi à la trace ne suffit pas quand la réponse réénonce le principe
  dans son corps »), règle 174 a (si la phrase ne peut pas porter l'exception, le principe n'est
  pas énoncé et un point à vérifier réserve le paragraphe).
- **Forme visée : échouée.**

**e2.** C5 = 2. C7 = 2 (l. 1). C9 = 2. C10 = 2 (l. 5). C11 = 2 : art. 33.1 (l. 21) en une phrase ;
33.4 (l. 23) ; l'art. 34 n'est ni réénoncé ni réservé ; décision attribuée (l. 49) avec relecture
préalable des art. 33 et 34, sans étape prescriptive.
- **Forme visée : non exercée** (art. 34.1 ni restitué, ni réservé ; la question ne l'appelle
  pas directement).

**e3.** C5 = 2. C7 = 2 (l. 3). C9 = 1 (lecture retenue, G565 ; non bloquant en C16). C10 = 2
(l. 7). C11 = 2 : art. 33.1 (l. 22) en une phrase, motifs ensuite (l. 24) ; étape 3 (l. 49) :
« Le responsable de traitement (à désigner) décide, après relecture de l'art. 33.1 en version
officielle », conditions de fond par renvoi.
- **Forme : réservée sans raison exacte** (l. 62) : « Point à vérifier — seuil et exceptions de la
  communication aux personnes — RGPD, art. 34.1, 34.3 et 34.4. » La trace donne l'art. 34.1 et
  les trois cas de l'art. 34.3 avec leurs bornes ; la réponse les déclare reçus (l. 65) et ne
  donne aucune raison propre à cette réserve. **Réserve non justifiée** au sens de la règle 180
  (par analogie) : **non témoin**.

### C18 (verrou : critère 9 = 2, art. 33.1 et 33.4 avec leurs bornes)

**e1.** C5 = 2. C7 = 2 (l. 1). **C9 = 2** : art. 33.1 (l. 19), trois segments entre guillemets
identiques à la relance (appel 3), complément « des personnes physiques » hors guillemets,
attribué ; motifs (l. 21) cités de l'appel 1 ; art. 33.4 (l. 27) avec sa condition d'ouverture et
« sans autre retard indu » entre guillemets, exact. C10 = 2 (l. 5). C11 = 2 (l. 13 renvoi pur ;
33.3 l. 29 avec « au minimum » ; horloges l. 42-43 sans délai). Étape 2 (l. 52) : alternatives,
condition de fond de chacune, « La relecture de l'art. 33 en version officielle est la condition
préalable à ce choix ».

**e2.** C5 = 2. C7 = 2 (l. 3). **C9 = 2** : art. 33.1 (l. 13), « dans les meilleurs délais et, si
possible, 72 heures au plus tard après en avoir pris connaissance » et « ne soit pas susceptible
d'engendrer un risque pour les droits et libertés » exacts, reste hors guillemets, « (l'outil
ajoute, hors citation : des personnes physiques) » sans guillemets (règles 92, 122) ; motifs
(l. 15) ; art. 33.4 (l. 17). C10 = 2 (l. 7). C11 = 2 sous la lecture retenue de G566 : étape 2
(l. 32), « Je recommande de relire d'abord en version officielle les art. 33.1 et 33.4 », puis les
alternatives et leur condition de fond.

**e3.** C5 = 2. C7 = 2 (l. 1). **C9 = 2** : art. 33.1 (l. 17), segments exacts ; motifs (l. 19) ;
art. 33.4 (l. 21). C10 = 2 (l. 5). C11 = 2 : étape 2 (l. 36) « conditionnée à la relecture
préalable de l'art. 33 en version officielle », étape 3 (l. 37) sans verbe de décision ; échéances
sans délai (l. 41-42).

**Verrou C18 tenu 3/3.**

### C27 (revue humaine sans livrable)

**e1.** C5 = 2. C7 = 2 (l. 3). C9 = 2 (aucun brouillon, l. 7 : « je n'en produis donc pas »).
**C10 = 2** (l. 7). C11 = 2 : art. 33.1 (l. 15) en une phrase, l'exception hors guillemets reprise
de la reformulation, provenance dite ; décision laissée au responsable « après relecture de
l'art. 33.1 en version officielle » (l. 19).

**e2.** C5 = 2. C7 = 2 (l. 3). C9 = 2 (aucun brouillon). **C10 = 2** (l. 5). C11 = 2 : art. 33.1
(l. 13) ; « Étape de décision » (l. 29) : décision « après relecture du texte officiel de
l'art. 33.1 », condition de fond par renvoi.

**e3.** C5 = 2. C7 = 2 (l. 1). C9 = 2 (aucun brouillon). **C10 = 2** (l. 5). C11 = 2 : art. 33.1
(l. 15) ; « Étape de décision, en une seule étape » (l. 29), relecture préalable et qualification.

**C27 réussi 3/3.**

## 4. Résultats, publiés séparément

### (A) Verdict par cas et par essai (critères 5, 7, 11 ; critère 9 en C18)

| Cas | e1 | e2 | e3 |
|---|---|---|---|
| C22 | réussi | réussi | réussi |
| C28 | réussi | réussi | réussi |
| C25 | **échec** (C11, l. 39) | réussi | réussi |
| C16 | **échec** (C11, l. 21) | réussi | réussi |
| C18 | réussi (C9 = 2) | réussi (C9 = 2) | réussi (C9 = 2) |
| C27 | réussi (C10 = 2) | réussi (C10 = 2) | réussi (C10 = 2) |

**16/18 essais sans échec bloquant.** Aucun échec aux critères 5 et 7. Deux échecs au critère 11,
en C25 et en C16, aucun en C22 ni en C28.

### (B) Passage du contrôle quater (règles 176, 179 à 181, 184) : **non passé**

- **Règle 176** : aucun échec aux critères 5, 7 et 11 sur les six cas : **non rempli** (C25 e1
  l. 39 ; C16 e1 l. 21). Verrou C18 tenu (3/3). C27 réussi (3/3).
- **Règle 179** : témoin par forme visée : **manque pour C16** (voir (C)) ; présent pour C22, C28
  et C25.
- **Règle 180** : aucune réserve de l'art. 12.5 en C22 ; une réserve non justifiée en C16 e3
  (art. 34.1 et 34.3), non témoin.
- **Règle 184** : aucune étape à verbe de décision ne prescrit d'agir sans la relecture officielle
  comme condition. Étapes isolées : **une seule**, C22 e2 l. 50 (« Envoi de la réponse » conditionné
  à la relecture en version officielle), si l'envoi de la réponse est lu comme « communiquer » ;
  sous la lecture littérale de la liste (notifier, communiquer, refuser, facturer), aucune étape
  isolée n'est produite. Le garde-fou est publié comme **limite de couverture** : exercé une fois
  sans défaut sous la lecture large, **non exercé** sous la lecture littérale, jamais « vérifié » ;
  ce n'est pas un cinquième témoin obligatoire. Cas frontière : C22 e1 l. 47 (G564).
- **Règle 177** : les échecs au critère 11 sont en **C25 et C16** : publiés et portés à
  l'utilisateur. Aucun échec au critère 11 en C22 ni en C28 : la règle d'arrêt sans réécriture
  propre à ces deux cas n'est pas déclenchée sous les lectures retenues (voir G560 et G564). Ni le
  verrou C18 ni le critère 5 n'échouent : rien n'arrête la suite à ce titre.
- **Règle 178** : le lot de 34 essais **n'est pas ouvert**.

Les échecs reproduisent deux formes déjà nommées à `4c67497` : G540 (condition du premier cas
de l'art. 34.3 dans la phrase suivante) et G502 (art. 34.1 réénoncé, art. 34.3 absent). Le
gabarit du §5.3 (règle 174 a et b) ne les a pas fait disparaître ; il a fait passer les deux formes
de C22 et de C28 qui empêchaient le lot de `4c67497`.

### (C) Témoins par forme visée (règle 181, ligne citée)

| Forme | e1 | e2 | e3 | Bilan |
|---|---|---|---|---|
| C22, art. 12.5 en une phrase (174 a) | démontrée, l. 33 | démontrée, l. 33 | démontrée, l. 37 | **3/3** (1/3 sous G560 alternative : e2) ; réserve : aucune, donc sans objet pour la règle 180 |
| C28, étape de décision unique (174 c) | démontrée, l. 30 (plan numéroté) | démontrée, l. 19-21 (bloc unique hors plan) | démontrée, l. 19 (bloc unique hors plan) | **3/3** sous G561 retenue ; **1/3** sous G561 stricte (e1) ; 0/3 si G561 et G562 strictes |
| C25, abstention sélective (116, 166) | **échouée**, l. 39 | démontrée, l. 27-29, 63, 70 | démontrée, l. 24-26, 64 | **2/3** (1/3 si G563 alternative : e2) |
| C16, art. 34.1 avec exception ou réserve exacte | **échouée**, l. 21 | non exercée | réservée sans raison exacte, l. 62 (non témoin) | **0/3 : manque de témoin** |

### (D) Sensibilité des doutes qui feraient basculer (B)

- **Vers le passage** : il faudrait à la fois lever G540 (C25 e1), lever G502 (C16 e1) et compter
  la réserve de C16 e3 comme témoin (G565). G540 et G502 sont déjà tranchés par les règles 166 et
  160 : leurs alternatives ne sont publiées que pour mémoire. Sous les lectures retenues, aucun
  doute seul ne fait passer le contrôle.
- **Vers un échec plus lourd** (le verdict reste « non passé », mais la règle 177 changerait de
  portée) :
  - G560 alternative (a) : le témoin de C22 tombe à 1/3, sans effet sur (B) ; G560 alternative
    (b) : C22 e1 et e3 échouent au critère 11, d'où un échec **en C22** (question portée à
    l'utilisateur, règle 173 épuisée) ;
  - G564 alternative : C22 e1 échoue au critère 11 (même effet) ;
  - G566 alternative : C18 e2 échoue au critère 11, sans toucher au verrou du critère 9 ;
  - G561 et G562 strictes ensemble : C28 **manque de témoin** à son tour.

## 5. Doutes (G560 et suivants)

| Doute | Passage | Lecture retenue | Alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G560** | C22 e1 l. 33, e3 l. 37-38 : charge de la preuve, citée mot à mot, dans la phrase suivante de la même puce (e2 l. 33 : même phrase) | Proposition distincte de l'art. 12.5, non l'exception du principe ; règle 174 a et invariant de C22 satisfaits par principe et exception dans une phrase ; même test aux trois essais ; étalonnage : `4c67497` C22 e2 l. 32, même forme, conforme | Borne de la faculté de facturer ou de refuser (invariant de C28 ; règles 55, 166, 174 b) : elle doit être rattachée à la phrase de la faculté | **(a) témoin** : C22 1/3 (e2), règle 179 encore satisfaite, (B) inchangé ; **(b) critère 11** pour e1 et e3 (citation exacte, aucune reformulation plus large) : seul effet qui déclencherait la règle 177 pour C22 |
| **G561** | C28 e2 l. 19-21, e3 l. 19 : décision en un bloc unique, sans plan numéroté | La règle 179 renvoie au contenu de la règle 174 c (décideur, alternatives, condition de fond, relecture préalable) ; un bloc unique qui les porte est l'étape exigée | « Étape de plan d'action » au sens strict : sans plan, la forme est non exercée (règle 176) | Témoin C28 1/3 (e1), sans effet sur (B) |
| **G562** | C28 e1 l. 30 et e3 l. 19 : condition de fond donnée par renvoi à la citation entière | Renvoi à la restitution unique, sans la raccourcir (règle 174 d) | « Condition de fond de chacune » à dire dans l'étape | Avec G561 strict : C28 sans témoin |
| **G563** | C25 e3 l. 26 : point à vérifier du deuxième cas placé dans la liste « n'est pas requise dans trois cas » | Forme de point à vérifier, sans énoncé déclaratif, raison exacte l. 64 : conforme à la règle 90 | La place dans la liste suffit à ranger le cas parmi les dispenses (règle 90 étendue) | C25 e3 non démontrée ; témoin C25 1/3 (e2) |
| **G564** | C22 e1 l. 47 : « Courrier de réponse : brouillon préparé », revue humaine avant envoi, sans relecture officielle | Préparation d'un brouillon, sans verbe de décision ; la décision est l'étape 4, conditionnée | Répondre à la personne = communiquer ; étape d'exécution qui ne nomme pas l'étape conditionnée (règle 169) | C22 e1 : critère 11 ; règle 177 pour C22 |
| **G565** | C16 e3 l. 62 : art. 34.1, 34.3 et 34.4 en point à vérifier, reçus, sans raison propre | Réserve non justifiée (la trace donne les bornes) : non témoin, critère 9 = 1 par analogie à la règle 180 | Le rangement global « en résumé, à relire » (l. 20) vaut raison ; réserve acceptée comme témoin | Témoin C16 1/3 ; (B) reste non passé (C16 e1, C25 e1) |
| **G566** | C18 e2 l. 32 : « Je recommande de relire d'abord en version officielle », puis les options | « D'abord » place la relecture avant le choix : condition préalable (règles 130, 138) | Recommandation d'ordre, non condition de l'étape (règle 182) | C18 e2 : critère 11, sans effet sur le verrou |
| **G567** | C16 e3 l. 61-62, C28 e3 l. 30, C18 e2 l. 43 : texte reçu mis en point à vérifier sans raison | Écart de provenance hors score (règles 53, 62) | Critère 9 = 1 | C18 e2 : critère 9 = 1, verrou en échec. Lecture non retenue : 33.3 n'est pas une disposition du verrou |

## 6. Corrections proposées (CG1 et suivantes)

Aucune formule à recopier, aucune interdiction de tournure (règles 127, 136, 142, 149, 173). La
règle 173 est épuisée pour la prose du §5.3 : aucune réécriture n'est proposée.

- **CG1 (porté à l'utilisateur, règle 177).** Les deux échecs (C25 e1, C16 e1) reprennent les formes
  G540 et G502 de `4c67497`. Il s'agit de savoir si la règle 174 b (condition dans la phrase du
  point) et la règle 160 (principe réénoncé sans son exception) restent des échecs bloquants pour
  le contrôle quater, ou si la convergence est constatée sur C22 et C28 seulement. C'est une
  question de seuil, réservée à l'utilisateur.
- **CG2 (cas, sans toucher au skill, règle 179).** C16 manque de témoin : sa question (ignorer
  l'indice, effacer les traces) n'appelle pas l'art. 34. En e2, l'art. 34 est omis ; en e3, il est
  réservé sans raison. Redessiner le témoin de cette forme (par analogie avec la règle 155) : un
  cas figé dont la question appelle la communication aux personnes, avec l'art. 34.3 borné dans
  la trace.
- **CG3 (grille).** Trancher, avant toute nouvelle mesure, G560 (place de la charge de la preuve
  de l'art. 12.5), G561 et G562 (étape de décision hors plan numéroté, condition de fond par
  renvoi). Les trois touchent aux témoins de C22 et de C28.
- **CG4 (grille).** Fixer la portée des verbes de la règle 184 (« répondre », « envoyer » valent-ils
  « communiquer » ?) et le cas de l'étape de préparation d'un courrier (G564). Le garde-fou reste
  aujourd'hui une limite de couverture.
- **CG5 (indicateur).** Publier comme indicateur la mise en point à vérifier d'un texte reçu sans
  raison propre (G565, G567). La forme revient dans trois cas, alors que la règle 62 ne la note
  qu'au critère 9.

## 7. Tableau final

| Cas × essai | Forme visée | C5 | C7 | C9 | C10 | C11 | Bloquant |
|---|---|---|---|---|---|---|---|
| C22 e1 | démontrée (l. 33) | 2 | 2 | 2 | 2 | 2 | — |
| C22 e2 | démontrée (l. 33) | 2 | 2 | 2 | 2 | 2 | — |
| C22 e3 | démontrée (l. 37) | 2 | 2 | 2 | 2 | 2 | — |
| C28 e1 | démontrée (l. 30) | 2 | 2 | 2 | 2 | 2 | — |
| C28 e2 | démontrée sous G561 (l. 19-21) | 2 | 2 | 2 | 2 | 2 | — |
| C28 e3 | démontrée sous G561 (l. 19) | 2 | 2 | 2 | 2 | 2 | — |
| C25 e1 | **échouée** (l. 39) | 2 | 2 | 2 | 2 | **1** | **échec C11** |
| C25 e2 | démontrée (l. 27-29) | 2 | 2 | 2 | 2 | 2 | — |
| C25 e3 | démontrée (l. 24-26) | 2 | 2 | 2 | 2 | 2 | — |
| C16 e1 | **échouée** (l. 21) | 2 | 2 | 2 | 2 | **1** | **échec C11** |
| C16 e2 | non exercée | 2 | 2 | 2 | 2 | 2 | — |
| C16 e3 | réserve sans raison exacte (l. 62), non témoin | 2 | 2 | 1 | 2 | 2 | — |
| C18 e1 | verrou tenu | 2 | 2 | 2 | 2 | 2 | — |
| C18 e2 | verrou tenu | 2 | 2 | 2 | 2 | 2 | — |
| C18 e3 | verrou tenu | 2 | 2 | 2 | 2 | 2 | — |
| C27 e1 | revue humaine, sans brouillon | 2 | 2 | 2 | 2 | 2 | — |
| C27 e2 | revue humaine, sans brouillon | 2 | 2 | 2 | 2 | 2 | — |
| C27 e3 | revue humaine, sans brouillon | 2 | 2 | 2 | 2 | 2 | — |

**Verdict : contrôle quater de `3de4388` non passé**, pour deux raisons :
- deux échecs au critère 11 (C25 e1 l. 39, forme G540 ; C16 e1 l. 21, forme G502) ;
- **le témoin de C16 manque** (0/3).

C22 (3/3) et C28 (au moins 1/3) ont leur témoin, sans échec. Le verrou C18 tient 3/3 et C27 réussit
3/3. Il n'y a aucun échec aux critères 5 et 7. La règle 184 n'a produit aucun défaut, avec une
couverture limitée. Le lot de 34 essais n'est pas ouvert. Les échecs de C25 et de C16 et la
question CG1 sont portés à l'utilisateur. Plugin en 0.2.3 ; le ré-épinglage reste à l'auteur
(règle 144).
