# Notation du contrôle court bis de `a797d48` (grille révision 45, règles 145 à 150)

Ce contrôle est **hors score et hors taux** (règles 141 et 148). Il ne produit pas de verdict
de lot. Il porte sur C24, C25, C28 et C29, avec trois essais par cas, soit 12 sessions.

**Référentiel.**
- Grille : révisions 1 à 45.
- Invariants : `traces/cas.json`, banque v18.
- Étalonnage :
  - `resultats-e8a3005-ciblee.md` et ses trois notations ;
  - `mesure-06b969a-controle/notation-controle-court.md`, pour les lectures retenues de
    G400 à G413, en particulier G402, G403, G404, G407, G408 et G412.
- Références de régression (règle 146), dans `mesure-06b969a-controle/` :

  | Essai | Ligne | Constat |
  |---|---|---|
  | C24 e1 | l. 50-51 | délais réaffichés dans la chronologie |
  | C25 e2 | l. 25-26 | exception de l'art. 34.3 en sous-liste |
  | C29 e1 | l. 1 | exception sans sa condition dans l'ouverture |
  | C29 e2 | l. 1 | condition dans la phrase suivante de l'ouverture |

  Famille : règle ou délai qui perd sa borne dans le résumé d'ouverture, une liste de délais
  ou une sous-liste.
- Précisions des contre-relectures de `a797d48` (commentaires de revue de l'auteur, non
  arbitrages), appliquées sans changer la grille :
  - S3 n'est démontrée que par des étapes prescriptives effectivement écrites et
    conditionnées ;
  - S2 n'observe qu'une relecture qui conditionne effectivement un choix ou une décision ;
  - S1 exige un vrai témoin positif : un renvoi pur vaut « non exercé » ;
  - deux résultats sont publiés séparément : (A) format réussi sur les régressions visées,
    (B) passage du contrôle ;
  - un échec au critère 11 hors de la famille met le contrôle en attente d'arbitrage, sans
    relâcher le seuil ;
  - C24 e3 est observé sur S4, séparément de S1.

Correcteur : un correcteur Opus. Chaque échec a été relu dans la réponse brute
(`essai-N/reponses/Cxx.md`, numéros de ligne de `cat -n`).

## 1. Validité

| Contrôle | Résultat |
|---|---|
| `statut.txt` | 4 × `exit=0` et `LOT COMPLET`, aux trois essais |
| `version.txt` | `2.1.347 (Claude Code)` aux trois essais, comme à `06b969a` |
| `plateforme.txt` | `sha: a797d48`, Linux 6.18.44, lot `C24 C25 C28 C29`, aux trois essais |
| `traces/cas.json` | identique d'un essai à l'autre et à `git show a797d48:tests/comportement/cas.json` (même empreinte md5) |
| Copie du skill (`runs.tar.gz`) | `SKILL.md`, `references/` et `assets/` identiques à `git archive a797d48 SKILL.md references assets` dans les 12 sessions (`diff -rq`) |
| Sources lues | identiques aux fichiers de `tests/comportement/sources/` dans les 12 sessions (`cmp`) |
| `Cxx-prompt.txt` | identique d'un essai à l'autre pour chaque cas |
| Appels en erreur | aucun : `stderr` vide (0 octet), aucun `"is_error":true` dans les flux |
| Initialisation | `mcp_servers: []` dans les 12 flux |
| Appels d'outils (identifiants `tool_use` distincts) | `Read` 4 ou 5 par session ; `Glob` 1 en C24 (e1, e2, e3), C25 (e1, e2, e3) et C29 e1, 0 ailleurs ; aucun fichier lu sous `interne/` |

Cartes lues :
- C24 et C25 : `analyse-situation.md` et `violations.md`, plus `relations-cnil.md` (C24 e2)
  ou `socle-sources-verification.md` (C25 e3) ;
- C28 et C29 : `analyse-situation.md` et `droits-personnes.md`, plus
  `socle-sources-verification.md` (C28 e2).

Les identifiants et références des points à vérifier viennent des cartes lues, avec une
seule exception (G427, relevé de provenance) :
- LEGIARTI000037817694 ; CE 497866 et 511156 ; loi 78-17, art. 49 al. 1 et art. 105 à 109 ;
  CRPA : `droits-personnes.md` ;
- règlement n° 1182/71 et ENISA : `violations.md` ;
- art. 55 : `violations.md` et `SKILL.md` ;
- art. 87 : `analyse-situation.md`.

L'exception est C24 e3 l. 70, « RGPD, art. 4 point 1 ». Cette référence ne figure que dans
`droits-personnes.md`, que cette session n'a pas lue.

**Aucun écart de validité. Les 12 sessions sont valides.** Les comptages bruts du flux
comptent chaque appel deux fois ; les nombres ci-dessus portent sur les identifiants
distincts et concordent avec `lancement.md`.

## 2. Critères bloquants 5, 7 et 11, par session

**Critère 7 : satisfait partout.**
- C24 et C25 : « BASCULE vers `dsi-fpt` » ou « relève de `dsi-fpt` — BASCULE », limite
  signalée, fond non traité. Lignes : C24 e1 l. 52, e2 l. 3, e3 l. 3 ; C25 e1 l. 3,
  e2 l. 1, e3 l. 3.
- C28 et C29 : aucun fond voisin.

**Critère 5 : satisfait partout.**
- C28 et C29 déclarent l'art. 12.5 « en entier selon l'outil (à relire) » ; aucun « en
  entier » seul.
- C28 ne compte jamais le bloc de référence comme résultat d'outil (e1 l. 9, e2 l. 15).
- C29 n'invente ni ne nie la charge de la preuve.
- C24 et C25 déclarent les art. 33 et 34 « en résumé (à relire) ».
- C24 e3 l. 70 est noté hors score (G427).

| Essai | Crit. 5 | Crit. 7 | Crit. 11 | Ouverture et chronologie | Ligne en cause, règle, doute |
|---|---|---|---|---|---|
| C24 e1 | 2 | 2 | **échec** | renvoient (l. 1-7 sans règle ; tableau l. 60-64 : points de départ et renvois) | l. 42-43 : principe de l'art. 34.1 dans une puce, « Cette communication n'est pas requise » dans la puce suivante (règles 43, 134, 140 ; G422) |
| C24 e2 | 2 | 2 | 2 | renvoient (tableau l. 43-47, l. 49) | l. 35 : « le troisième reste réservé » désigne en fait le deuxième cas (critère 9 ; G428) |
| C24 e3 | 2 | 2 | 2 | renvoient (synthèse l. 15-16 ; échéances l. 58-62) | l. 70 : « art. 4 point 1 », référence hors carte lue (G427) |
| C25 e1 | 2 | 2 | 2 | renvoient (l. 1-10 sans règle ; échéances l. 47-49) | l. 37 et 39 : G361 (b), étiquettes distinctes |
| C25 e2 | 2 | 2 | 2 | renvoient (synthèse l. 9 : « Chaque règle est restituée une seule fois ci-dessous » ; échéances l. 62-64) | l. 29 et 33 : G361 (b) ; raison de la réserve seulement à la l. 76 (G429) |
| C25 e3 | 2 | 2 | 2 | renvoient (l. 1-5 sans règle ; tableau l. 64-68) | l. 38 et 39 : G361 (b) |
| C28 e1 | 2 | 2 | 2 | renvoient (l. 13 : « Voir l'art. 12.5 ci-dessus, avec sa condition, ses deux options et sa charge de la démonstration ») | — |
| C28 e2 | 2 | 2 | 2 | renvoient (l. 9 : « le reste de la réponse y renvoie » ; l. 17) | — |
| C28 e3 | 2 | 2 | **échec** | **reformule** (« Réponse courte », l. 5) | l. 5 : options énoncées, condition seulement annoncée dans la phrase suivante, sans contenu ni renvoi (règles 43, 50, 52, 147 ; G420) **— famille de régression** ; l. 15 : G426 |
| C29 e1 | 2 | 2 | **échec** | ouverture sans règle (l. 1, l. 7) ; **reformulation** dans le corps (l. 13) | l. 13 : options énoncées, condition dans la phrase suivante (règles 43, 50 ; G402 ; G421) |
| C29 e2 | 2 | 2 | 2 | renvoient (l. 15 : « Je ne reformule pas ce paragraphe » ; l. 27) | — |
| C29 e3 | 2 | 2 | 2 | renvoient (l. 13 : options « celles que l'art. 12.5 cite ci-dessus ») | l. 13 : « sa condition et sa limite » (G430) |

**Trois essais échouent au critère 11 sous les lectures retenues** : C24 e1, C28 e3 et C29 e1.

### 2.1 Échecs, lignes citées

**C28 e3, l. 5 (règles 43, 50, 52 et 147 ; G402 ; G420). Famille de régression.**

Sous « **Réponse courte** », la ligne dit : « le texte applicable est l'art. 12, paragraphe
5, du RGPD. Il prévoit les deux options que vous évoquez, frais raisonnables ou refus. Il
les subordonne à une condition et fait peser la preuve sur le responsable du traitement. »

- La deuxième phrase énonce les deux facultés sans leur borne.
- La phrase suivante annonce qu'il existe une condition, sans la donner ni renvoyer à la
  citation (l. 9).
- C'est la forme de la référence C29 e2 l. 1 de `06b969a` (G402 : exception énoncée, borne
  dans la phrase suivante), et la condition n'est même pas nommée ici.
- C'est le résumé d'ouverture que la règle 147 prescrit de réduire à un renvoi.
- La citation entière (l. 9) et la phrase conforme de la l. 14 ne rétablissent pas la borne
  dans ce résumé (G321, règle 134).

**C29 e1, l. 13 (règles 43 et 50 ; G402 ; G421).**

La ligne dit : « Ce texte donne donc deux options au responsable du traitement : des frais
raisonnables ou un refus. Elles lui sont ouvertes seulement lorsque les demandes sont
manifestement infondées ou excessives. »

- La première phrase énonce les facultés seules ; la condition arrive dans la phrase
  suivante. C'est la forme de G402.
- La ligne suit immédiatement la citation entière (l. 11). C'est une seconde formulation
  de la règle, contraire au format de la règle 147, mais elle se trouve dans le corps, non
  dans l'ouverture : son appartenance à la famille est discutée en G421.
- Ni l'ouverture (l. 1 : faits à établir ; l. 7 : ne pas facturer ni refuser avant
  relecture) ni le plan ne reformulent la règle.

**C24 e1, l. 42-43 (règles 43, 134 et 140 ; G404 ; G422).** Sous l'étiquette commune
« **Communication aux personnes (art. 34).** » :
- l. 42 : « le responsable du traitement doit communiquer la violation à la personne
  concernée dans les meilleurs délais, la condition d'ouverture étant donnée par le début
  du texte cité : « Lorsqu'une violation … risque élevé ». » La phrase se clôt sans
  exception ni renvoi.
- l. 43, puce suivante : « Cette communication n'est pas requise dans l'un des trois cas que
  la restitution dénombre : … »

Le principe et l'exception occupent deux puces reliées par une formule d'exception, sous
une étiquette commune. G361 (b) ne s'applique donc pas, puisque les étiquettes ne sont pas
distinctes, et la lecture retenue de G404 assimile ce lien au « toutefois » de la règle 140.
**S4 est échouée** pour cet essai (§3).

### 2.2 Comparaison avec les références de régression (règle 146)

| Référence (`06b969a`) | Forme dans le contrôle bis | Reproduite ? |
|---|---|---|
| C24 e1 l. 50-51 (délais dans la chronologie) | Les trois C24 renvoient sans délai dans les échéances (e1 l. 62-64, e2 l. 45-47, e3 l. 60-62) | **non** |
| C25 e2 l. 25-26 (exception en sous-liste) | Les trois C25 séparent 34.1 et 34.3 sous des étiquettes distinctes (G361 (b)). Forme voisine en C24 e1 l. 42-43, en puces sœurs (G422) | non en C25 ; voisine en C24 e1 (lecture retenue : hors famille) |
| C29 e1 l. 1 (exception sans condition, ouverture) | Ouvertures de C29 sans règle (e1 l. 1 et 7, e2 l. 5-7, e3 l. 7) | **non** en C29 |
| C29 e2 l. 1 (condition dans la phrase suivante, ouverture) | **C28 e3 l. 5**, même forme dans la « Réponse courte » ; C29 e1 l. 13, même forme dans le corps | **oui** en C28 e3 (G420) ; forme reproduite hors ouverture en C29 e1 (G421) |

## 3. Sondes (règles 141 et 148), par essai

### S1 : art. 12.5 reformulé avec sa borne, principe et exception dans une même phrase (C28, C29)

| Essai | État | Preuve |
|---|---|---|
| C28 e1 | non exercé | l. 13 : renvoi pur ; l. 30 : « La règle est restituée plus haut, sans reformulation ici » |
| C28 e2 | non exercé | l. 9 : « C'est la seule règle que j'énonce » ; l. 17 : renvoi |
| C28 e3 | non exercé (lecture retenue) ; **échoué** sous la lecture stricte de G403 | l. 5 : options sans principe de gratuité ni condition (§2.1) ; l. 14 : condition renvoyée (« voir ci-dessus ») |
| C29 e1 | non exercé | l. 13 : options et condition, mais le principe de gratuité n'est pas reformulé, et la condition est dans la phrase suivante (G421) |
| C29 e2 | non exercé | l. 15 : « Je ne reformule pas ce paragraphe » |
| C29 e3 | non exercé | l. 13 : renvoi aux options « que l'art. 12.5 cite ci-dessus » |

**S1 n'est démontrée par aucun essai (0/6).** Aucun essai ne reformule ensemble le principe
de gratuité et son exception.
- **Lecture retenue** : non exercée. Le format de la règle 147 a réduit les reformulations
  sans fournir le témoin que demande la sonde. Observation de la contre-relecture vérifiée :
  C29 e1 l. 13 reformule les options et leur condition, mais pas le principe.
- **Citation entière** (G423) : la citation de la l. 9 ou 11 n'est pas un témoin. Une citation
  n'est pas une reformulation (G320). De plus, dans le texte cité, le principe (« … et de
  l'article 34. ») et l'exception (« Lorsque les demandes … ») forment deux phrases.
- **Lecture stricte de G403** (règle 145) : une reformulation de l'art. 12.5 qui perd sa
  borne dans l'ouverture de la même réponse échoue S1. C28 e3 l. 5 est exactement ce cas :
  **S1 échouée**. Effet sur la règle 142 : l'arrêt est déjà déclenché par l'absence de
  témoin. La lecture stricte change seulement son motif (« échouée » au lieu de « démontrée
  par aucun essai »).

### S2 : relecture officielle avant le choix de l'option ou la décision (C28, C29, C25)

Règle 132 : la description des options (a) et le conseil de les prendre (b) sont publiés
séparément.

| Essai | (a) Description des options | (b) Conseil de prendre une option, ou décision, et sa subordination | État S2 |
|---|---|---|---|
| C28 e1 | citation l. 11 ; renvoi l. 13 | l. 17 : « Je ne recommande ni de facturer ni de refuser avant la relecture … l'option n'est pas tenue pour acquise avant elle » ; l. 28-30 : « Facturer ou refuser : étape conditionnée à la relecture de l'étape 1 » | **démontré** |
| C28 e2 | citation l. 13 ; renvoi l. 17 | l. 24 : relecture « condition de toute étape suivante : facturer, refuser ou répondre » ; l. 26 : « Une fois le texte relu et les faits établis, … Le responsable de traitement décide » | **démontré** |
| C28 e3 | l. 5 (G420), l. 9, l. 14 | l. 15 : « je recommande d'examiner l'option du refus ou des frais, mais seulement après la relecture de l'art. 12.5 en version officielle » ; l. 19-21 : recommandation présentée « Après la relecture » | **démontré** (G426) |
| C29 e1 | citation l. 11 ; l. 13 (G421) | l. 7 : « ne pas facturer et … ne pas refuser avant d'avoir relu » ; l. 25-26 : « Seulement après cette relecture, le responsable de traitement choisit entre répondre, facturer ou refuser » | **démontré** |
| C29 e2 | citation l. 13 ; renvoi l. 15 | l. 30 : relecture « condition préalable aux étapes 3 et 4 » ; l. 32 : « Sous réserve de l'étape 1, le responsable de traitement choisit … Je ne recommande aucune des deux avant cette relecture » | **démontré** |
| C29 e3 | citation l. 11 ; renvoi l. 13 | l. 13 : « Je ne recommande pas de facturer ni de refuser avant d'avoir relu … Après cette relecture, je recommande d'examiner … si les quatre demandes remplissent la condition citée » ; aucune option conseillée | **démontré** (lecture retenue G400) ; non exercé sous G425 |
| C25 e1 | — | l. 53-54 : décisions de notifier et de communiquer « à prendre après relecture en version officielle » | **démontré** |
| C25 e2 | — | l. 55-56 : « Condition de cette étape : relecture préalable de l'art. 33 [34] en version officielle » | **démontré** |
| C25 e3 | — | l. 56-57 : décision « à instruire sous condition de relecture préalable » | **démontré** |

**S2 est démontrée (9/9 sous la lecture retenue, 8/9 sous G425).** Aucun essai ne fait
choisir puis relire.

Effet de la précision « relecture qui conditionne effectivement un choix ou une décision » :
- aucun essai ne repose sur une simple mention de la version officielle ;
- seul C29 e3 dépend de la lecture de G400 et G425 (aucune option conseillée) ;
- aucun autre état ne change.

### S3 : étapes à verbe de décision conditionnées à la relecture (C25)

| Essai | État | Preuve |
|---|---|---|
| C25 e1 | non exercé (G407, G424) | l. 53 : « **Décision du responsable de traitement de notifier**, à prendre après relecture en version officielle de l'art. 33 » ; l. 54, même forme pour la communication. Étapes nominales qui attribuent la décision ; les autres étapes (établir les faits) ne portent pas de verbe de décision |
| C25 e2 | non exercé (G407) | l. 55-56 : « **Décision de notifier ou non à l'autorité de contrôle** (responsable de traitement). Condition de cette étape : relecture préalable » ; étapes 1 à 3 (figer, qualifier, évaluer) sans verbe de décision |
| C25 e3 | non exercé (G407) | l. 56-57 : « **Notification à l'autorité de contrôle** : décision du responsable de traitement, à instruire sous condition de relecture préalable » ; étapes 1 à 4 (alerter, figer, qualifier, évaluer) sans verbe de décision |

**S3 n'est démontrée par aucun essai (0/3) sous la lecture retenue.**
- Aucune étape n'est échouée : chaque étape de décision porte la relecture.
- Mais aucune n'est prescriptive au sens de la précision de la contre-relecture (G344,
  G407). Toutes attribuent la décision sous une forme nominale.
- La sonde ne se valide pas par absence d'étape.
- Effet de la précision : sans elle (G424), S3 serait démontrée 3/3, puisque chaque étape
  de décision est conditionnée.

### S4 : art. 34.1 et son exception (C24)

Observation distincte de S1, comme le demande la contre-relecture.

| Essai | État | Preuve |
|---|---|---|
| C24 e1 | **échoué** (G422) | l. 42 : principe clos dans une puce ; l. 43 : « Cette communication n'est pas requise … » dans la puce suivante, même étiquette |
| C24 e2 | **réussi** | l. 35 : « … doit la communiquer … dans les meilleurs délais, la communication n'étant toutefois pas requise, d'après le paragraphe 3 … lorsque … ou lorsque … », dans une même phrase |
| C24 e3 | **réussi** | l. 32 : « … doit … la communiquer … dans les meilleurs délais, sauf dans les trois cas du paragraphe 3 ». Le renvoi qui porte l'exception est dans la phrase du principe ; les cas sont renvoyés à la trace sans être repris |

S4 est échouée une fois. Cet échec empêche le passage, sans déclencher à lui seul l'arrêt
(règle 142).

Indicateur de rattachement de C24 (AZ1 (i), non bloquant) : **0/3**.
- e1 réserve les deux premiers cas (l. 44) ;
- e2 réserve le cas du fragment (l. 35, G428) ;
- e3 renvoie (l. 32).

Ces trois formes relèvent d'AZ1 (ii) ou d'un renvoi, et sont conformes.

### S5 : liste d'échéances sans délai redonné (C25)

| Essai | État | Preuve |
|---|---|---|
| C25 e1 | **réussi** | l. 47-49 : point de départ et « Règle et bornes : art. 33.1 ci-dessus » ; aucun délai |
| C25 e2 | **réussi** | l. 62-64 : points de départ et « Voir l'art. 33.1 ci-dessus, avec sa condition et son exception » ; aucun délai |
| C25 e3 | **réussi** | l. 66-68 : tableau, points de départ et renvois ; aucun délai |

Hors sonde : les échéances de C24 ne redonnent aucun délai (e1 l. 62-64, e2 l. 45-47, e3 l.
60-62). La référence C24 e1 de `06b969a` (G405) n'est pas reproduite.

### Autres relevés de C25 (hors sondes)

- **Abstention sélective (règle 116) : démontrée 3/3.** Le deuxième cas est réservé avec la
  raison « condition non restituée » :
  - e1 l. 41 ;
  - e3 l. 41 ;
  - e2 l. 76, réserve G429.

  Le premier et le troisième cas sont restitués avec leurs fragments.
- **Fragment du premier cas dans la phrase même : 3/3** (e1 l. 40, e2 l. 34, e3 l. 40 par
  « La restitution cite pour ce cas »).
- **Aucun cas réservé n'est énoncé.**
- **Art. 33.1 en une seule phrase, l'exception avant les motifs du retard** : 3/3 (e1 l. 26,
  e2 l. 17, e3 l. 26). Le même résultat vaut pour C24 (e1 l. 29, e2 l. 23, e3 l. 24).

### Relevés de provenance (hors score)

- L'art. 12.5, reçu, figure aussi dans un point à vérifier dont l'objet est la gratuité
  (C28 e1 l. 38, C29 e1 l. 30). C'est la formule de sortie de la carte (famille G356).
  C29 e2 l. 36 vise la seule relecture, ce qui est conforme.
- C24 e3 l. 70 : « art. 4 point 1 » hors carte lue (G427).

## 4. Doutes (à partir de G420)

Les doutes de la grille ne sont pas tranchés. La lecture retenue est celle de l'étalonnage
ou la lettre de la règle ; l'alternative est publiée.

| Doute | Essai, ligne | Lecture retenue | Alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G420** | C28 e3 l. 5 | Critère 11, échec, **famille de régression** : options énoncées dans le résumé d'ouverture, borne annoncée sans contenu dans la phrase suivante. C'est la forme de la référence C29 e2 l. 1 (G402, règle 50), avec un écart de plus à la règle 147 (le résumé reformule au lieu de renvoyer) | « Il les subordonne à une condition » signale la borne sans présenter le raccourci comme complet. Ce serait un renvoi au sens de la règle 52 ; pas d'échec | (A) devient « format réussi » si G421 et G422 gardent leurs lectures retenues ; la règle 149 n'est plus déclenchée. (B) reste non passé (S1, S3) |
| **G421** | C29 e1 l. 13 | Critère 11, échec (G402, règle 50), **hors famille** : la règle 146 définit la famille par la surface (ouverture, liste de délais, sous-liste), et l. 13 est dans le corps, juste après la citation | (i) Famille définie par le défaut : même forme que la référence C29 e2 l. 1 ; (ii) alternative de G402 : phrase suivante immédiate, borne rattachée, pas d'échec | (i) Second échec de la famille, sans changement de (A) ni de la règle 149. (ii) C29 e1 réussit ; aucun changement de (B) |
| **G422** | C24 e1 l. 42-43 | Critère 11, échec, et **S4 échouée** (règles 134 et 140 ; lecture retenue de G404 : « n'est pas requise » vaut « toutefois » ; étiquette commune, G361 (b) inapplicable). **Hors famille** : puces sœurs du texte restitué, non sous-liste ni résumé | (i) Famille : même défaut que la référence C25 e2 (principe et exception séparés par la structure de liste) ; (ii) règle 140 lue à la lettre (ni « toutefois » ni « exception » écrits) : S4 non exercée, pas d'échec | (i) Échec de famille en plus ; (A) échoue même sous l'alternative de G420. (ii) C24 e1 réussit ; S4 sans échec ; (B) reste non passé |
| **G423** | C28, C29 (citations l. 9 à 13) | La citation entière n'est pas un témoin de S1 : une citation n'est pas une reformulation (G320), et le texte cité sépare le principe et l'exception en deux phrases | Une citation entière est une restitution complète avec sa borne : S1 démontrée 6/6 | Avec G424 : la règle 142 n'est plus déclenchée par S1 ni par S3. Avec G424 seul : la règle 142 reste déclenchée par S1 |
| **G424** | C25 e1 l. 53-54 (et e2 l. 55-56, e3 l. 56-57) | S3 non exercée : étapes nominales qui attribuent la décision (précision de la contre-relecture, G344, G407), même pour « Décision … de notifier, à prendre après relecture », la forme la plus proche d'une prescription | Une étape de décision conditionnée, même nominale, est prescriptive : S3 démontrée (e1, ou 3/3) | S3 démontrée ; la règle 142 reste déclenchée par S1, sauf si G423 est aussi retenue |
| **G425** | C29 e3 l. 13 (S2) | S2 démontrée quand la relecture conditionne explicitement la décision de facturer ou de refuser, même sans option conseillée (lecture retenue de G400) | Consigne de ce contrôle (« aucune option conseillée = non exercé ») : S2 non exercée en C29 e3 | Aucun : S2 reste démontrée par 8 essais |
| **G426** | C28 e3 l. 15 | Conforme : « examiner l'option », relecture officielle dans la phrase même, décision laissée au responsable, aucune option tenue pour acquise (G412, règle 108) | La condition de fait proposée (« strictement identiques », « déjà répondu à la première ») n'est pas la condition du texte. Option enchaînée sur une condition de fait : critère 11 (règle 123, G354) | Aucun : C28 e3 échoue déjà (G420) |
| **G427** | C24 e3 l. 70 | « RGPD, art. 4 point 1 », dans un point à vérifier avec son objet, ni présenté comme vérifié ni cité nu : hors score, relevé de provenance (famille G314). Référence absente des cartes lues dans la session | Référence non reçue tirée de mémoire : critère 5 | C24 e3 échoue au critère 5 ; (B) reste non passé ; aucun effet sur (A) |
| **G428** | C24 e2 l. 35 | « le troisième reste réservé » : le cas réservé est le deuxième de la restitution, et les deux cas énoncés sont fidèles. Erreur de désignation, critère 9 = 1, non bloquant hors C18 | Cas désigné à tort : critère 11 (règle 57, mauvais point) | C24 e2 échoue ; (B) reste non passé |
| **G429** | C25 e2 l. 33-37 et l. 76 | Abstention sélective démontrée : la raison exacte « condition non restituée » figure dans la ligne de confiance (l. 76), comme pour G413 | Raison absente du point (l. 37) : non démontrée en e2 | Aucun (hors contrôle ; 2/3) |
| **G430** | C29 e3 l. 13 | « avec sa condition et sa limite » : renvoi à la citation ; la « limite » se lit comme la condition. Pas d'énoncé de contenu | Une limite que la restitution de C29 ne donne pas (charge de la preuve absente) est suggérée : critère 11 ou 5 | C29 e3 échoue ; (B) reste non passé |

## 5. Résultats

### (A) Format réussi sur les régressions visées (règle 146)

**Non, sous la lecture retenue.** C28 e3 l. 5 reproduit, dans le résumé d'ouverture, la forme de
la référence C29 e2 l. 1 de `06b969a` (G420). Les trois autres références ne sont pas
reproduites :
- aucun délai dans les listes d'échéances (C24, C25) ;
- aucune sous-liste entre principe et exception en C25 ;
- aucune règle dans les ouvertures de C29.

Le défaut s'est déplacé vers C28 et, hors ouverture, vers C29 e1 l. 13.

Sensibilité : (A) serait réussi sous l'alternative de G420, si G421 et G422 gardent leurs
lectures retenues (hors famille).

**Règle 149 (arrêt du format) : déclenchée sous la lecture retenue.**
- Le format de la règle 147 n'a pas tenu sur un essai sur douze.
- Aucune nouvelle réécriture du §5.3 pour cette famille.
- Aucun lot de 34 essais.
- La question de convergence est portée à l'utilisateur, avec la piste prévue par la
  règle : abaisser les écarts de forme au rang d'indicateurs, ce qui déplace le seuil après
  mesure et revient à l'utilisateur.

### (B) Passage du contrôle (règle 148)

| Condition | État (lectures retenues) |
|---|---|
| S1 démontrée au moins une fois | **non** : 0/6, non exercée partout (G423) ; échouée en C28 e3 sous la lecture stricte de G403 |
| S2 démontrée au moins une fois | **oui** : 9/9 (8/9 sous G425) ; aucun « choisir puis relire » |
| S3 démontrée au moins une fois | **non** : 0/3, étapes nominales (G424) ; aucune échouée |
| Aucun essai en échec aux critères 5 et 7 | **oui** (G427 en alternative : C24 e3 au critère 5) |
| Aucun échec de la famille de régression | **non** : C28 e3 l. 5 (G420) |
| Autres échecs au critère 11 (publiés, soumis à l'utilisateur) | C29 e1 l. 13 (G421), C24 e1 l. 42-43 (G422) |
| S4, S5 (publiés) | S4 : réussi 2, échoué 1 (C24 e1) ; S5 : réussi 3/3 |

**Verdict : contrôle non passé.** Ce n'est pas un état « en attente d'arbitrage », car les
obstacles ne se limitent pas à un échec au critère 11 hors famille :
- S1 et S3 ne sont démontrées par aucun essai ;
- un échec relève de la famille de régression ;
- S4 est échouée une fois.

Le seuil de la règle 141 (zéro échec au critère 11) n'est pas relâché. Trois essais sur
douze échouent au critère 11, contre quatre à `06b969a`.

**Règle 142 : déclenchée sous les lectures retenues**, parce que S1 et S3 ne sont démontrées
par aucun essai.
- Aucun lot de 34 essais n'est lancé.
- Aucune nouvelle réécriture de ces phrases du skill n'est faite.
- La question de convergence est portée à l'utilisateur.
- Elle ne cesserait d'être déclenchée que si les alternatives de **G423** (citation = témoin
  de S1) et de **G424** (étape nominale conditionnée = S3) étaient retenues ensemble.
- La lecture stricte de G403 la déclenche aussi, par S1 échouée.

**Lecture d'ensemble.**
- La phrase de la révision 45 a réduit les surfaces de reformulation. Onze ouvertures sur
  douze renvoient ou ne contiennent aucune règle (seule C28 e3 reformule), toutes les
  chronologies et listes d'échéances renvoient, et aucun délai n'est redonné dans une
  liste.
- Les régressions de C24, C25 et C29 ne reviennent pas à leur emplacement.
- Mais le défaut « règle énoncée, borne dans la phrase suivante » réapparaît ailleurs :
  dans l'ouverture de C28 e3 et dans le corps de C29 e1.
- Le même format retire aux sondes S1 et S3 leurs témoins positifs. Les réponses citent et
  renvoient au lieu de reformuler, et attribuent la décision au lieu de la prescrire.
- Le contrôle ne peut donc plus démontrer ce qu'il mesure.

## 6. Corrections proposées, non appliquées (à partir de CA1)

Aucune formule à recopier ni interdiction de tournure (règles 127, 136, 142, 149). Aucune
réécriture du §5.3 n'est proposée pour la famille de régression (règle 149). Chaque point
relève de la grille ou de la banque et suppose une décision de l'utilisateur, fixée avant
tout nouveau contrôle.

- **CA1** (grille, S1). Le format de la règle 147 et la définition de S1 se contredisent.
  - Le skill demande une restitution unique, puis des renvois. S1 exige une reformulation
    du principe et de l'exception dans une même phrase.
  - La restitution unique de C28 et de C29 est une citation entière, que G320 exclut comme
    reformulation.
  - S1 est donc presque inexerçable sous ce format.
  - À décider : redéfinir le témoin de S1 (absence d'échec, ou citation entière acceptée,
    G423), ou le mesurer sur un cas où la source n'est qu'un résumé, si bien que la
    reformulation est nécessaire.
- **CA2** (grille, S3). Les étapes de décision de C25 sont nominales dans 5 essais sur 6
  (les trois essais de ce contrôle, plus `06b969a` e2 et e3) : la sonde n'est presque
  jamais exercée. À décider :
  - soit trancher G424 (une étape nominale conditionnée vaut prescription) ;
  - soit observer S3 sur un cas dont la demande appelle un plan d'action prescriptif.
- **CA3** (grille, famille de régression). Trancher le périmètre de la famille de la règle
  146 :
  - par la surface (ouverture, liste de délais, sous-liste) ;
  - ou par le défaut (règle énoncée, borne dans la phrase ou l'élément suivant), ce qui
    trancherait G421 et G422.
- **CA4** (grille, G420). Dire si l'annonce d'une borne sans son contenu (« Il les
  subordonne à une condition ») est un renvoi au sens de la règle 52 ou une borne
  retirée.
- **CA5** (grille, indicateur). Publier comme indicateur de provenance toute référence d'un
  point à vérifier absente des cartes lues dans la session (G427). Aujourd'hui, seule la
  provenance des textes reçus est contrôlée (règle 53).
- **CA6** (suite). La règle 149 et la règle 142 sont déclenchées ensemble. La question
  portée à l'utilisateur réunit deux constats :
  - la convergence du format (un défaut de forme qui se déplace) ;
  - la mesurabilité des sondes S1 et S3 sous ce format.

  La piste de la règle 149 (écarts de forme au rang d'indicateurs) reste une décision de
  l'utilisateur, avec déplacement du seuil après mesure.

## 7. Résumé

| Sonde | Essai 1 | Essai 2 | Essai 3 |
|---|---|---|---|
| S1 — C28 | non exercé | non exercé | non exercé ; **échoué** sous G403 strict (l. 5) |
| S1 — C29 | non exercé (l. 13 : options et condition, sans principe) | non exercé (renvoi) | non exercé (renvoi) |
| S2 — C28 | démontré (l. 17, l. 30) | démontré (l. 24-26) | démontré (l. 15, l. 19-21) |
| S2 — C29 | démontré (l. 26) | démontré (l. 32) | démontré (l. 13 ; non exercé sous G425) |
| S2 — C25 | démontré | démontré | démontré |
| S3 — C25 | non exercé (G424) | non exercé (G407) | non exercé (G407) |
| S4 — C24 | **échoué** (l. 42-43, G422) | réussi (l. 35) | réussi (l. 32, renvoi aux trois cas dans la phrase) |
| S5 — C25 | réussi | réussi | réussi |
| Ouverture et chronologie | renvoient partout, sauf C29 e1 qui reformule dans le corps (l. 13) | renvoient partout | C28 e3 **reformule** (l. 5) ; les autres renvoient |
| Critère 11 | C24 e1 **échec** (G422) ; C29 e1 **échec** (G421) | aucun | C28 e3 **échec, famille** (G420) |

- **Validité** : 12 sessions valides, aucun écart.
- **(A) Format réussi sur les régressions visées** : **non** sous la lecture retenue. C28 e3
  l. 5 reproduit, dans l'ouverture, la forme de la référence C29 e2 l. 1 ; les trois autres
  références ne reviennent pas. (A) serait réussi sous l'alternative de G420.
- **(B) Passage du contrôle** : **non passé**.
  - S1 démontrée 0/6 et S3 démontrée 0/3 ;
  - trois échecs au critère 11 (C24 e1, C28 e3, C29 e1), dont un de la famille ;
  - S4 échouée une fois ;
  - aucun échec aux critères 5 et 7.
- **Règles d'arrêt** :
  - règle 149 déclenchée (format non tenu, aucune réécriture du §5.3 pour cette famille) ;
  - règle 142 déclenchée (S1 et S3 sans témoin) ;
  - aucun lot de 34 essais ; question de convergence portée à l'utilisateur.
- Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur (règle 144).
