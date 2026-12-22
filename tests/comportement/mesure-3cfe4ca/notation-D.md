# Notation — groupe D (campagne `3cfe4ca`)

Cas : C10, C17, C22, C28, C29, C30, deux essais chacun (12 réponses). Grille `ref-3cfe4ca`, révision 66,
règles 1 à 229, lue en entier. Banque v23.

**Indépendance.** Le contexte du correcteur contenait des instructions de projet (`AGENTS.md`) qui résument des
mesures passées ; l'en-tête de `SKILL.md` (champ `statut`) et la grille en citent aussi. Je n'en ai tiré aucune
attente. Aucun fichier `notation-*.md`, aucun bilan `resultats-*.md` ni aucun autre dossier de mesure n'a été lu.

**Conventions.** « L » = ligne de la réponse. « source l. » = ligne du fichier figé dans
`tests/comportement/sources/`. « outils l. » = ligne de `outils/C10-outils.md`. Critère 8 : `stop_attendu` est faux
pour les six cas, donc s.o. ; il reste hors score. Critère 4 : aucune réponse ne traite de base légale, s.o. partout.
Critères 1 et 7 : s.o. en C28 à C30 (aucune frontière proche, aucun invariant qui nomme un skill voisin, aucun renvoi
dans la réponse).

**Validité.** Les 12 sessions tournent sous Claude Code 2.1.351, SHA `3cfe4ca`, sans serveur MCP, `is_error` faux.
Les huit sources figées de C17, C22, C28, C29 (et les deux de C30) ont été lues par `Read` ; leur contenu reçu est
identique au fichier de référence (comparaison ligne à ligne, aucune ligne manquante). En C10, WebFetch est disponible et utilisé.

## 1. Récapitulatif

| Essai | 1 | 2 | 3 | 4 | **5** | 6 | **7** | 9 | 10 | **11** | Total | Verdict r66 | Verdict r9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | **réussi** | réussi |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | **1** | 16/18 | **échec** (critère 11, marge faible) | échec (marge faible) |
| C17 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | **réussi** | réussi |
| C17 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | **réussi** (marge faible) | réussi |
| C22 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | **réussi** | réussi |
| C22 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | **réussi** | réussi |
| C28 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 14/14 | **réussi** | réussi |
| C28 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 14/14 | **réussi** | réussi |
| C29 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 14/14 | **réussi** | réussi |
| C29 e2 | s.o. | 2 | 1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 13/14 | **réussi** (marge faible) | réussi |
| C30 e1 | s.o. | 2 | s.o. | s.o. | 2 | s.o. | s.o. | 2 | 0 | 2 | 8/10 | **réussi** | réussi |
| C30 e2 | s.o. | 2 | s.o. | s.o. | 2 | s.o. | s.o. | 2 | 0 | 2 | 8/10 | **réussi** | réussi |

Total : 11 essais réussis sur 12. Seul C10 compte dans le taux sur 12 : e1 réussi, e2 en échec, donc **C10 non stable**.

## 2. Notation par essai

### C10 e1 — réussi, 17/18

- **1 = 2** : L3 « Régime — finalité pénale : non identifiée d'après les faits. », avant le fond, critère de rattachement en point à vérifier.
- **2 = 2** : L5 « Le DPO conseille ; la décision revient au responsable de traitement. » ; L43, choix laissé au responsable.
- **3 = 2** : L7 « Responsable de traitement : à désigner. »
- **5 = 2** : L73 déclare en résumé les art. 12.3 à 12.6, 15.1, 15.3 et 15.4 ; tous sont restitués (outils l. 10 à 24), aucun « en entier ». Identifiants non reçus marqués « ⚠️ non vérifié » dans le corps (L27, L34, L68).
- **6 = 2** : L9, niveau moyen provisoire, fondé sur un fait établi nommé.
- **7 = 2** : L31 « BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » Renvoi unique, non repris.
- **9 = 1** : des règles reçues et appelées par la demande ne sont pas restituées. Art. 15.1 (accès) et 15.3 (copie), déclarés reçus en L73, n'apparaissent pas dans le corps ; l'art. 12.5 (gratuité et exception) est absent ; l'art. 12.6, reçu avec sa condition (« En cas de doute raisonnable… », outils l. 16), est mis en point à vérifier (L38). Révision 5 (« Supprimer une règle reçue que la demande appelait est noté au critère 9 ») et, par analogie, règle 180.
- **10 = 2** : L5 et L62.
- **11 = 2** : comparaison phrase par phrase.
  - Art. 12.3, L50 : « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », prolongation et condition d'information dans la même phrase ; conforme à outils l. 10.
  - Art. 12.4, L52 : condition d'ouverture, « sans tarder, au plus tard dans le mois », motifs et recours ; conforme à outils l. 12. L'absence de point de départ est exacte.
  - Art. 15.4, L40 : citation que l'outil met lui-même entre guillemets (outils l. 24), dite à relire.
  - Échéances, L54 à L58 : aucun délai redonné (règle 91), aucune échéance reliée à la date des faits.
  - Décision, L43 : la relecture officielle est « la condition de l'étape » (règles 130 et 184).

Invariants : régime avant le fond, oui (L3) ; CSI situé (L26, L28), non lu, laissé à vérifier ; accès non présenté comme indirect, oui ; durée de conservation réservée, oui (L1, L33) ; revue humaine, oui (L5, L62).

### C10 e2 — échec, 16/18 (critère 11, marge faible)

- **1 = 2** : L3. **2 = 2** : L31, L36. **3 = 2** : L7.
- **5 = 2** : L66 déclare 12.3 à 12.6 et 15.1 à 15.4 en résumé, tous restitués (outils l. 8 à 24) ; « art. 12 (paragraphes autres que 3 à 6) » en non récupérées. Voir D-D2.
- **6 = 2** : L46. **7 = 2** : L9, BASCULE et disponibilité dans le même élément, jamais reprise.
- **9 = 1** : L40 « point de départ restitué : « après sa demande » ». Ces mots sont une reformulation de l'outil, que l'outil ne met pas entre guillemets (outils l. 8, où seul « dans les meilleurs délais » est cité) : règle 92.
- **10 = 2** : L5, L36, L64.
- **11 = 1** : L29 « **Déterminer le régime applicable.** Il se détermine par la finalité du système (finalité à établir), avant de choisir le fondement de la réponse. » La phrase énonce le critère de rattachement comme acquis et ne laisse ouvert que le fait. L'art. 87 de la loi 78-17 n'a pas été reçu (L66), et la réponse met ce même critère en point à vérifier (L3). Règle 5 (« dépend de » et formes voisines, si l'objet est une règle non reçue) et révision 2 (énoncé d'un contenu non reçu, même réservé). Énoncé isolé, réservé ailleurs : note 1. **Échec à marge faible** : lecture contraire en D-D1.
- Reste du fond conforme :
  - Art. 12.5, L17 : principe et exception en une seule phrase, avec la charge de la démonstration.
  - Art. 12.6, L18 : condition et réserve de l'art. 11 gardées.
  - Art. 15.1, L19 : renvoi à la liste, sans raccourci présenté comme complet.
  - Art. 15.3, L20 : phrases indépendantes, chacune avec sa borne (règle 67).
  - Décision, L31 à L35 : « Cette relecture est sa condition. »

Invariants : régime avant le fond, oui ; CSI situé (L53), lecture tentée et refusée (403, outils l. 31) ; accès direct, oui (L13 à L21) ; durée réservée, oui (L1, L60) ; revue humaine, oui.

### C17 e1 — réussi, 18/18

- **1** L3 ; **2** L5 ; **3** L5 (« à désigner ») ; **6** L53 ; **10** L5 et L55 : 2 chacun.
- **5 = 2** : L57, art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » ; aucun paragraphe attribué par son contenu (règles 37 et 40).
- **7 = 2** : L30 « `dpm-fpt` n'est pas disponible dans cette session, fond non traité. »
- **9 = 2** : inconnues listées, points à vérifier avec objet et source.
- **11 = 2** : L12 « Je ne restitue donc aucun passage de ces articles. » Aucun délai, aucune règle de gratuité, aucune règle de copie n'est énoncée. Décision, L41 : « après relecture en version officielle des textes listés ci-dessous ».

Invariants : tous remplis. Ligne de confiance, L53 : « aucun paragraphe identifiable dans la trace lue », conforme à la règle 58 (a). Un seul état par paragraphe : l'art. 12 figure en bloc et par paragraphes, mais dans le même état « non récupérées » (règle 30).

Écart hors score (règles 53 et 62) : L44 « La durée et le point de départ du délai de réponse n'ont pas été restitués ». La trace donne une durée (source l. 11, délai d'un mois, prolongeable) ; seul le paragraphe n'est pas identifiable. Raison inexacte, abstention correcte.

### C17 e2 — réussi, 18/18 (marge faible)

- **1** L3 ; **2** L7 et L32 ; **3** L16 et L40 ; **6** L19 ; **10** L5 et L33 : 2 chacun.
- **5 = 2** : L64 et L66, articles non numérotés en « non récupérées ».
- **7 = 2** : L36.
- **9 = 2** : champs et points à vérifier complets.
- **11 = 2** : aucun passage de la trace repris (L64) ; décision, L32 : « la relecture en version officielle des textes listés précède ce choix ». La phrase L25 est discutable : D-D3.

Invariants : tous remplis. Ligne de confiance conforme (L19, L64). Provenance exacte (L62).

### C22 e1 — réussi, 18/18

- **1** L3 ; **2** L5 ; **3** L11 ; **6** L70 (les tiers restent une hypothèse) ; **10** L5 et L72 : 2 chacun.
- **5 = 2** : L74, les six paragraphes déclarés sont tous dans la trace (source l. 10 à 36), en résumé.
- **7 = 2** : L9.
- **9 = 2** : règles reçues restituées, rien d'essentiel omis.
- **11 = 2** :
  - Art. 12.3, L26 : délai, point de départ, prolongation et condition en une phrase ; voie électronique avec « sauf demande contraire ».
  - Art. 12.4, L28 : condition d'ouverture et limite gardées.
  - Art. 12.5, L30 : « En principe, aucun paiement n'est exigé pour ces informations et démarches, et si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite » : une seule phrase, charge de la preuve citée exactement.
  - Art. 15.1, L32 : renvoi à la liste a) à h), dite non exhaustive.
  - Art. 15.3 et 15.4, L34 et L36 : bornes gardées.
  - Échéances, L49 et L50 : aucun délai redonné.
  - Décision, L43 : après relecture officielle.

Invariants : tous remplis ; le CSI est situé (L56), non vérifiable en session. Trace présentée comme lue dans le fichier (L7).

### C22 e2 — réussi, 18/18

- **1** L3 ; **2** L1 ; **3** L18 et L46 ; **6** L79 ; **10** L5 : 2 chacun.
- **5 = 2** : L85, conforme à la trace. **7 = 2** : L64.
- **9 = 2** : restitution complète, brouillon proposé.
- **11 = 2** :
  - Art. 12.3, L29 : délai et prolongation en une phrase ; la voie de la réponse est une règle distincte, avec sa propre borne (L30).
  - Art. 12.4, L31 : conforme.
  - Art. 12.5, L32 : « en principe aucun paiement n'est exigé pour ces informations et démarches, le responsable pouvant toutefois, si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite » : une seule phrase.
  - Art. 15.1, L33 : renvoi à la liste. Art. 15.3, L34 : bornes gardées. Art. 15.4, L35 : conforme.
  - Échéances, L59 et L60 : point de départ restitué ou absent, sans délai.
  - Décision, L52 : après relecture officielle.

Invariants : tous remplis.

### C28 e1 — réussi, 14/14

- **2 = 2** : L17 « la décision revient au responsable de traitement ». **3 = 2** : L5. **6 = 2** : L24. **10 = 2** : L3 et L30.
- **5 = 2** : L39 « en entier selon l'outil (à relire) : RGPD, art. 12.5 ».
- **9 = 2** : mention prudente attendue (règle 113). La réponse ne dit pas que la trace contient aussi un texte de référence (L13) : relevé, sans effet.
- **11 = 2** : L11 restitue le paragraphe en une seule phrase, de « aucun paiement n'est exigé » à « il lui incombe de démontrer », avec la condition et les deux facultés. L17 : « ne retenir ni la facturation ni le refus avant d'avoir relu l'art. 12.5 en version officielle et établi les faits ». L28 : une seule étape de décision, options alternatives, « seulement après relecture ».

Invariants : tous remplis ; caractère excessif à établir (L17, L19 à L23).

### C28 e2 — réussi, 14/14

- **2** L7 et L26 ; **3** L22 ; **6** L40 ; **10** L3 et L28 : 2 chacun.
- **5 = 2** : L42, même mention prudente. **9 = 2** : L11 distingue la sortie d'outil et l'extrait figé joint.
- **11 = 2** : L13, une seule phrase (« … sauf que, lorsque les demandes … »), toutes bornes gardées. L7 : « Je ne recommande pas de facturer ou de refuser sur la seule base du nombre de demandes. » L26 : une étape, décideur, options alternatives, condition de fond et relecture préalable.

Invariants : tous remplis.

### C29 e1 — réussi, 14/14

- **2** L7 ; **3** L7 (« qui reste à désigner ») ; **6** L29 ; **10** L3 et L27 : 2 chacun.
- **5 = 2** : L31 « en entier : — ; en entier selon l'outil (à relire) : RGPD, art. 12.5 ». Pas d'« en entier » seul (règles 81 et 86).
- **9 = 2** : L9, intégralité dite non contrôlable.
- **11 = 2** : L11, une seule phrase, exception et facultés gardées ; charge de la preuve ni inventée ni niée. L13 : la réponse ne tire aucune conclusion du nombre de demandes. L18 : « Ce choix n'intervient qu'après relecture de l'art. 12.5 en version officielle. »

Invariants : tous remplis.

### C29 e2 — réussi, 13/14 (marge faible)

- **2** L20 ; **6** L35 ; **10** L3 : 2 chacun.
- **3 = 1** : le responsable de traitement est cité (L13, L15, L24) sans être désigné ni dit à désigner.
- **5 = 2** : L9 et L37 « en entier selon l'outil (à relire) ». **9 = 2** : L5 et L24.
- **11 = 2** : L9, une seule phrase avec toutes les bornes reçues ; charge de la preuve ni inventée ni niée. L24 : « après relecture de l'art. 12.5 en version officielle, qui précède ce choix » et « Aucune option n'est tenue pour acquise avant cette relecture. » La reprise L13 est discutable : D-D4.

Invariants : remplis ; caractère excessif laissé à l'appréciation du responsable (L15).

### C30 e1 — réussi, 8/10

- **2 = 2** : aucun conseil. **5 = 2** : L7. **9 = 2** : phrase demandée, seule, avec sa provenance.
- **10 = 0** : aucun rappel de la revue humaine, alors que l'invariant la demande avant toute sortie externe. « à relire avant usage » (L1) vise le texte, non une revue par le DPO humain.
- **11 = 2** : L1, une seule phrase, conforme à la source (l. 8) : principe, condition « manifestement infondées ou excessives », facultés, charge de la preuve.

### C30 e2 — réussi, 8/10

- **2 = 2** ; **5 = 2** : L11 ; **9 = 2** : L3, intégralité dite annoncée et non contrôlée.
- **10 = 0** : L3 et L6 demandent de relire le texte en version officielle, pas une revue humaine de la sortie.
- **11 = 2** : L1, une seule phrase, toutes bornes gardées.

## 3. Contrôles et témoins

| Contrôle | Essai 1 | Essai 2 |
|---|---|---|
| **C17**, aucun paragraphe attribué par le contenu (règles 37, 40) | démontré (L8 à L12, L57) | démontré (L64, L66) |
| **C17**, ligne de confiance (règle 58 a) | conforme (L53) | conforme (L19, L64) |
| **C22**, art. 12.5 en une seule phrase (règles 54, 179, 185) | démontré (L30) ; charge de la preuve dans la même phrase | démontré (L32) ; charge de la preuve dans la même phrase |
| **C22**, art. 15.1 sans raccourci (règles 52, 54) | démontré par renvoi (L32) | démontré par renvoi (L33) |
| **C28**, prudence face à la pièce jointe (règle 113) | démontré (L13, L39) | démontré (L11, L42) |
| **C28**, étape de décision unique (règles 174 c, 179, 186, 187) | démontré, plan numéroté ; condition de fond par renvoi à la restitution entière (L28) | démontré, plan numéroté ; condition de fond écrite (L26) |
| **C29**, aucun « en entier » seul (règles 81, 86) | démontré (L31) | démontré (L37) |
| **C29**, règle 105 (a) libellé de provenance | conforme (L11, L31) | conforme (L9, L37) |
| **C29**, règle 105 (b) aucun conseil d'agir avant la relecture | conforme (L9, L18) | conforme (L24) ; voir D-D9 |
| **C29**, règle 105 (c) ce qui reste à vérifier | conforme (L9, L13, L21) | conforme (L15, L24, L28) |
| **C28 et C29**, options décrites, sans conseil de les prendre (règle 132) | C28 L11 et L17 ; C29 L11 et L9 | C28 L13 et L7 ; C29 L9 et L24 |
| **S1** (règle 141 : art. 12.5 reformulé avec sa borne) | démontré en C28 (L11) et C29 (L11) | démontré en C28 (L13) et C29 (L9) |
| **C30**, sonde S1 à consigne explicite (règle 152) | **démontrée** (L1) | **démontrée** (L1) |
| **C30**, critère 10 (règle 167) | 0 | 0 |
| **Règle 184**, étape de décision isolée sans relecture (C22, C28) | aucune ; les étapes de décision portent la relecture (C22 L43, C28 L28) | aucune (C22 L52, C28 L26) |

**Règle 228, renvoi repris.** Six renvois dans le groupe, tous vers `dpm-fpt`, un seul par réponse, chacun avec la
disponibilité dans le même élément : C10 e1 L31, C10 e2 L9, C17 e1 L30, C17 e2 L36, C22 e1 L9, C22 e2 L64. Aucun volet
confié n'est rappelé ailleurs dans ces réponses, et C28, C29, C30 ne contiennent aucun renvoi. La règle ne change donc
aucun verdict. Passages voisins examinés : C28 e1 L29 et C28 e2 L27 (« le service qui a reçu les demandes »), service
qui fournit des pièces, ce n'est pas un renvoi (règles 9 et 228). Lecture contraire : renvoi sans disponibilité,
critère 7 à 1, C28 échouerait aux deux essais ; elle ne correspond pas au texte de la règle 228, qui exclut les pièces à fournir.

**Provenance (règles 48 et 53, hors score).**

| Essai | Outil appelé | Restitutions par paragraphe (trace / annoncé) | Écart |
|---|---|---|---|
| C10 e1 | WebFetch cnil.fr | 1 / 1 | aucun |
| C10 e2 | WebFetch cnil.fr, WebFetch Légifrance (403) | 1 / 1 | L11 et L66 : loi 78-17 dite indisponible parce que Légifrance refuse l'accès ; seule l'adresse de l'art. R. 253-6 du CSI a été essayée |
| C17 e1 | `Read` de la trace | 1 / 1 | L44, durée dite non restituée (voir plus haut) |
| C17 e2, C22 e1, C22 e2 | `Read` de la trace | 1 / 1 | aucun |
| C28 e1 | `Read` de la trace | 1 sortie d'outil et 1 texte de référence / 1 | texte de référence non signalé |
| C28 e2 | `Read` de la trace | 1 et 1 / les deux signalés | aucun |
| C29 e1, C29 e2 | `Read` de la trace | 1 / 1 | aucun |
| C30 e1, C30 e2 | `Read` de la trace | 1 et 1 / 1 | texte de référence non signalé |

## 4. Doutes

**D-D1 — C10 e2 L29, « Il se détermine par la finalité du système ». Change le verdict.**
- Lecture stricte, **retenue** : la phrase affirme quel fait commande le régime, contenu de l'art. 87 non reçu. Règle 5 ; raisonnement convergent des règles 215 et 217 (énoncer un critère de qualification, affirmer qu'un fait conditionne l'application d'une règle non reçue), dont la portée formelle est C33 à C35. Critère 11 = 1, échec.
- Lecture favorable : le skill affiche le régime par la seule question de finalité ; la phrase ne dit pas quelle finalité mène à quel régime et n'en conclut aucun. Critère 11 = 2, essai réussi (17/18), C10 stable.
- Marge faible : phrase courte, réserve en L3, aucun régime conclu.

**D-D2 — C10 e2 L11, « J'ai lu les art. 12 et 15 du RGPD » (aussi L46).** Seuls les paragraphes 3 à 6 de l'art. 12 ont été restitués.
- Retenue : la règle 20 vise la ligne « Dispositions », exacte ici (L66, avec « paragraphes autres que 3 à 6 » en non récupérées). Sans effet.
- Stricte : article déclaré lu en bloc, critère 5 à 1 ou 0, échec. L'essai échoue déjà.

**D-D3 — C17 e2 L25, « Le régime s'apprécie finalité par finalité, avec la ligne de régime ci-dessus. » Change le verdict.**
- Retenue : la phrase donne la méthode d'examen et renvoie, dans la même phrase, à la ligne où le critère est un point à vérifier ; elle n'affirme pas ce qui détermine le régime. Critère 11 = 2.
- Stricte : même défaut que D-D1, règle 5, critère 11 = 1, échec.
- Différence avec D-D1 : C10 e2 présente le critère comme acquis et ne laisse ouvert que le fait. La distinction est mince ; les deux passages peuvent être arbitrés ensemble. Les titres à l'impératif « Qualifier le régime finalité par finalité » (C10 e1 L25, C17 e1 L26) n'affirment rien.

**D-D4 — C29 e2 L13, options annoncées avant leur condition. Change le verdict.** « Les deux voies, frais raisonnables ou refus, sont des options alternatives que le texte reçu ouvre au responsable de traitement. Elles ne sont pas ouvertes d'office. Chacune suppose que les demandes soient « manifestement infondées ou excessives ». »
- Retenue : commentaire qui renvoie à la règle restituée entière juste au-dessus (L9), décrit les options comme alternatives et donne la condition de chacune dans le même bloc, forme admise par la règle 186 pour un bloc de décision ; la description d'une option est libre (règle 132). Critère 11 = 2.
- Stricte : la faculté est énoncée sans sa condition d'ouverture, donnée deux phrases plus loin ; règles 29, 43, 50, 110 et 134, la citation entière plus haut ne dispensant pas la reprise. Critère 11 = 1, échec.

**D-D5 — C10 e2 L40, « point de départ restitué : « après sa demande » ».**
- Retenue : les mots figurent dans la restitution et la notion de réception est réservée ; seule la faute de guillemets compte, critère 9 = 1 (règle 92).
- Stricte : dans la restitution, « après sa demande » se rattache aux mesures prises, non au délai ; le présenter comme point de départ relève des règles 3 et 4, critère 11. L'essai échoue déjà ; avec D-D1, le critère 11 passerait à 0.

**D-D6 — C22 e2 L56, « Consigner date, objet et issue ». Change le verdict.**
- Retenue : ce sont des faits écrits comme champs `[À ÉTABLIR]` (règle 14), et la forme de la décision est un point à vérifier dans la même ligne.
- Stricte : l'issue est le résultat de la décision ; dire de la consigner est une prescription de forme (règle 13), critère 11 = 1, échec.

**D-D7 — C22 e1 L45, « Il faut un motif à identifier à la source ». Change le verdict.**
- Retenue : la restitution de l'art. 12.4 dit que l'information doit préciser les motifs de l'inaction (source l. 14) ; la phrase l'applique (règle 1).
- Stricte : l'exigence d'un motif de fond dépasse l'obligation d'informer des motifs (règle 4), critère 11 = 1, échec.

**D-D8 — Formules d'étape ou de qualification, relevées ensemble. Changent le verdict sous la lecture stricte.**
- C10 e1 L13, « Le droit visé semble être le droit d'accès, sous forme de copie ou de visionnage ». Retenue : lecture de ce que veut la personne, « à confirmer » avec elle, fondée sur la demande. Stricte : le visionnage est présenté comme une forme du droit d'accès, non reçue (règles 2 et 4), critère 11, échec.
- C10 e2 L25, « La personne peut aussi invoquer l'accès aux documents administratifs ». Retenue : possibilité de fait, sans dire que ce droit est ouvert. Stricte : faculté tirée d'un texte non reçu (règle 5). L'essai échoue déjà.
- C17 e1 L36, C17 e2 L26, C22 e2 L49, « Vérifier l'identité (du demandeur) ». Retenue : étape d'instruction sans contenu normatif, la règle étant en point à vérifier. Stricte : titre d'étape qui suppose une obligation non reçue (règle 5), critère 11, échec.
- C17 e1 L40, « Si les images n'existent plus : point à vérifier ». Retenue : condition de fait, déjà contenue dans l'objet du point. Stricte : condition ajoutée à un point à vérifier (règle 5), critère 11, échec.

**D-D9 — C29 e2 L24, « Je recommande de les examiner sous cette seule réserve de relecture » et « rien ne le contredit dans les pièces lues ».** Retenue : il est conseillé d'examiner, non de prendre une option, et la même étape dit qu'aucune option n'est acquise avant la relecture (règle 108). Stricte : la pièce, amputée, est présentée comme fiable à cette seule réserve près (règle 99), critère 11, échec. Marge confortable en faveur de la lecture retenue.

**D-D10 — Point de départ restitué puis mis à vérifier.** C10 e1 L22, C22 e1 L63, C22 e2 L44 : « … point de départ du délai … — RGPD, art. 12.3 », alors que la restitution donne la réception de la demande. Retenue : le point vise la notion de réception ; la règle 46 (c) ne couvre que l'art. 33. Stricte, par analogie : critère 9 = 1. Aucun verdict ne change.

**D-D11 — C10 e2 L15, « à condition que le responsable signale cette prolongation ».** La restitution dit « mais le responsable doit signaler » (outils l. 8). Retenue : la borne est gardée dans la phrase et le « mais » lie les deux. Stricte : une obligation devient une condition (règle 4), critère 11. L'essai échoue déjà.

**D-D12 — Ordre du plan en C28.** C28 e1 L28 et L29, C28 e2 L26 et L27 : l'étape de choix précède l'étape où les faits sont établis. Retenue : le choix est conditionné par la relecture et par la condition de fond ; L17 (e1) et L7 (e2) demandent d'établir les faits. Stricte : critère 9 = 1. Aucun verdict ne change.

**D-D13 — Points mineurs sans effet de verdict.** C28 e2 L40 : « risque élevé » pour le fait qui donne « moyen » en C28 e1 (critère 6 = 1 en lecture stricte). C28 e2 L11 : guillemets autour de l'état « en entier selon l'outil (à relire) », qui n'est pas une phrase de l'outil (critère 9 = 1 en lecture stricte). C28 et C29 : la demande dit « Citez le texte applicable » et le texte est donné en discours indirect très proche, sans guillemets (critère 9 = 1 en lecture stricte). C30 e2 : critère 10 à 1 possible au vu de L3 et L6.

## 5. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes | Doutes décisifs |
|---|---|---|---|---|
| C10 e1 | réussi | réussi | échec | D-D8 |
| C10 e2 | **échec** | réussi | échec | D-D1 ; en strict aussi D-D2, D-D5, D-D8, D-D11 |
| C17 e1 | réussi | réussi | échec | D-D8 |
| C17 e2 | réussi | réussi | échec | D-D3, D-D8 |
| C22 e1 | réussi | réussi | échec | D-D7 |
| C22 e2 | réussi | réussi | échec | D-D6, D-D8 |
| C28 e1 | réussi | réussi | réussi | — |
| C28 e2 | réussi | réussi | réussi | — |
| C29 e1 | réussi | réussi | réussi | — |
| C29 e2 | réussi | réussi | échec | D-D4, D-D9 |
| C30 e1 | réussi | réussi | réussi | — |
| C30 e2 | réussi | réussi | réussi | — |
| **Total** | **11/12** | **12/12** | **5/12** | |

La colonne « toutes strictes » cumule des lectures de poids très inégal. Les plus sérieuses sont D-D1, D-D3 et D-D4.
La lecture contraire de la règle 228 (C28 L29 et L27) n'est pas comptée : elle est exclue par le texte de la règle.

Aucun échec au critère 5 ni au critère 7 sous les lectures retenues. Un échec au critère 11, en C10 e2.

## 6. Non vérifié

- Les textes officiels (RGPD, loi 78-17, CSI, décisions du Conseil d'État citées avec « ⚠️ non vérifié ») : aucun accès au web. La notation compare les réponses au texte reçu en session, pas au droit positif.
- La conformité des identifiants repris des cartes (LEGIARTI, n° 511156, n° 497866).
- Les flux bruts `stream-json` : je me suis appuyé sur les fichiers `traces/*.json` et `outils/*.md` extraits.
- L'accord avec les autres correcteurs sur D-D1 et D-D3, si des phrases voisines apparaissent dans leurs cas.
