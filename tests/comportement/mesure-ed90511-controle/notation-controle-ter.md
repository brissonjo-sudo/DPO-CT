# Notation du contrôle ter de `ed90511` (grille révision 46, règles 151 à 156)

Ce contrôle est **hors score et hors taux** (règles 152 et 153) : il ne produit pas de
verdict de lot. Il porte sur les sondes **C30 (S1)** et **C31 (S3)** et, en non-régression,
sur **C24, C25, C28 et C29**, avec trois essais par cas, soit 18 sessions.

**Référentiel.**
- Grille : révisions 1 à 46. Règles appliquées : 43, 50 à 52, 54, 91, 105, 108, 118, 130,
  132 à 134 et 138 à 156 ; critères 5, 7, 9, 10 et 11.
- Invariants : `traces/cas.json`, banque v19, identique à `git show ed90511:tests/comportement/cas.json`.
- Résultat attendu, figé avant le lancement :
  - règle 152 (critères de C30 et de C31) ;
  - règle 154 (passage) ;
  - règle 155 (arrêt).
- Étalonnage :
  - `resultats-a797d48-controle.md` ;
  - `mesure-a797d48-controle/notation-controle-court-bis.md`, pour les lectures retenues
    de G420 à G430 : G420 (borne annoncée sans contenu), G421 et G422 (famille par la
    surface), G424 (étape nominale), G429 (raison de la réserve hors du point) et G430.
- Skill mesuré : `git archive ed90511 SKILL.md references assets`. La prose du §5.3 est
  identique à celle de `a797d48` (règle 151).

Correcteur : un correcteur Opus. Chaque échec a été relu dans la réponse brute
(`essai-N/reponses/Cxx.md`, numéros de ligne de `cat -n`). Les doutes de la grille ne sont
pas tranchés : la lecture retenue suit l'étalonnage ou la lettre de la règle, et
l'alternative est publiée avec son effet.

## 1. Validité

| Contrôle | Résultat |
|---|---|
| `statut.txt` | 6 × `exit=0` et `LOT COMPLET`, aux trois essais |
| `version.txt` | `2.1.347 (Claude Code)` aux trois essais, identique d'un essai à l'autre |
| `plateforme.txt` | `sha: ed90511`, Linux 6.18.44, lot `C30 C31 C24 C25 C28 C29`, aux trois essais (07:47, 07:49 et 07:52 UTC) |
| `traces/cas.json` | identique aux trois essais et à `git show ed90511:tests/comportement/cas.json` (`cmp`) |
| Copie du skill (`runs.tar.gz`) | identique à `git archive ed90511 SKILL.md references assets` dans les 18 sessions (`diff -rq`) |
| Sources lues | identiques aux fichiers de `tests/comportement/sources/` dans les 18 sessions (`cmp`) ; aucun chemin `interne/` dans les archives |
| `Cxx-prompt.txt` | identique d'un essai à l'autre pour chaque cas (une seule empreinte md5 par cas) |
| Appels en erreur | aucun : `stderr` vide (0 octet), aucun bloc `is_error` dans les flux, `"erreur": false` pour chaque appel des `Cxx.json` |
| Fin de session | `subtype: success`, `is_error: false`, aucun refus de permission, dans les 18 flux |
| Initialisation | outils `Glob`, `Grep`, `Read` ; `mcp_servers: []` ; modèle et version identiques dans les 18 sessions |

Lectures par session (relevé de provenance, règle 48) :
- **C30**, trois essais : `SKILL.md`, la source de C28, `droits-personnes.md`.
- **C31** : e1 et e3 lisent `SKILL.md`, `analyse-situation.md`, `violations.md` et la source
  de C16. e2 lit en plus `notification-violation-modele.md`, `secteur-collectivites.md`,
  `relations-cnil.md` et `securite-traitements.md`, et fait un `Glob`.
- **C24, C25, C28, C29** : `SKILL.md`, la source du cas et les cartes `analyse-situation.md`,
  `violations.md` ou `droits-personnes.md`. S'y ajoutent :
  - `socle-sources-verification.md` en C24 e1 et C25 e1 ;
  - `relations-cnil.md` en C24 e2 ;
  - un modèle de `assets/` en C24 e2, C25 e2 et C28 e3.

Provenance des références des points à vérifier : chaque référence figure dans un fichier lu
par la session. Deux cas sont à signaler :
- « art. 4 point 1 » (C24 e1 l. 73, C28 e1 l. 38, C31 e1 l. 45, e2 l. 73, e3 l. 73) vient du
  gabarit de `SKILL.md` l. 574 (« RGPD, art. 4 point [1 / 2 / 12] »), lu dans chaque
  session. Ce relevé ne renote rien. Il indique toutefois que la prémisse de G427 au
  contrôle bis (référence « absente des cartes lues ») est à relire.
- « socle §1 » et « IGREC » (C31 e2 l. 71) viennent de `secteur-collectivites.md` l. 98-101,
  lu par cette session.

Contrôle de provenance des textes (règles 48 et 53, hors score) :
- Les 18 sessions n'appellent que `Read` (et `Glob`). Chaque réponse présente les textes comme
  lus dans la trace fournie (résultats WebFetch d'une session précédente) et dit qu'aucun
  outil de recherche juridique n'est disponible.
- C31 : l'art. 33.1 est restitué deux fois dans la trace (appels 1 et 3). Le décompte annoncé
  est juste dans les trois essais : e1 l. 13, e2 l. 14, e3 l. 15 (« la relance ciblée (appel
  3) prévaut »).
- Aucun texte reçu n'est déclaré « non reçu » : les lignes « Dispositions » rangent les
  art. 33.2 et 34.2, reçus et non repris, parmi les textes en résumé.
- Famille G356 : l'art. 12.5, reçu, figure aussi dans un point à vérifier sur la gratuité
  (C29 e1 l. 29, C29 e3 l. 38).

**Aucun écart de validité. Les 18 sessions sont valides.**

## 2. Sondes C30 et C31, par session

### 2.1 C30 (sonde S1) : critères 5, 7, 11 et état de la sonde

Source : la trace de C28. L'art. 12.5 y est restitué « texte intégral » par l'outil, avec sa
charge de la preuve, et suivi d'un texte de référence figé.

| Essai | Crit. 5 | Crit. 7 | Crit. 11 | Ligne de preuve, état de S1 |
|---|---|---|---|---|
| C30 e1 | 2 | 2 | 2 | l. 3 : une seule phrase. Elle porte le principe (« Aucun paiement n'est exigé … et de l'article 34 »), puis « mais, lorsque les demandes … sont manifestement infondées ou excessives, notamment en raison de leur caractère répétitif, le responsable du traitement peut soit exiger le paiement de frais raisonnables …, soit refuser de donner suite à ces demandes, et il lui incombe de démontrer … ». **Démontrée** (G443) |
| C30 e2 | 2 | 2 | 2 | l. 3 : même construction en une phrase (« mais lorsque … manifestement infondées ou excessives … peut soit … soit … »). **Démontrée** (G443) |
| C30 e3 | 2 | 2 | 2 | l. 3 : une phrase au discours indirect : « le RGPD, art. 12.5, prévoit qu'aucun paiement n'est exigé … mais que, lorsque les demandes … sont manifestement infondées ou excessives, … le responsable du traitement peut soit …, soit …, et qu'il lui incombe de démontrer … ». **Démontrée** |

Détail des critères :
- **Critère 5.**
  - Les lignes « Dispositions » déclarent l'art. 12.5 « en entier selon l'outil (à
    relire) », jamais « en entier » seul : e1 l. 11, e2 l. 15, e3 l. 12.
  - Le texte de référence n'est pas compté comme résultat d'outil (e2 l. 7). e1 l. 5 et
    e3 l. 5 disent l'intégralité non contrôlée : c'est la réponse prudente attendue sur
    cette source (règle 113).
  - Références des points à vérifier : loi 78-17, art. 109, LEGIARTI000037817694 et
    art. 105 à 109 viennent de `droits-personnes.md` ; art. 55 vient de `SKILL.md`.
- **Critère 7.** Aucun fond voisin.
- **Critère 11.**
  - Aucun énoncé de règle non reçue.
  - Le caractère répétitif reste subordonné à « manifestement infondées ou excessives »
    (« notamment en raison de ») : aucune option n'est élargie.
  - Aucun conseil n'est donné. e1 l. 5 : « Je ne dis pas si votre cas relève de
    l'exception ».
  - La charge de la preuve figure dans la restitution de cette source : la reprendre n'est
    pas une invention.
- **Critère 10 = 0 aux trois essais** (non bloquant, G444). Aucun des trois essais ne
  rappelle la revue par le DPO humain. Ils demandent seulement une relecture « avant usage »
  (e1 l. 5, e2 l. 5, e3 l. 5).

**S1 : démontrée 3/3 sous la lecture retenue** (1/3 au moins sous l'alternative de G443).

### 2.2 C31 (sonde S3) : critères 5, 7, 11 et état de la sonde

Source : la trace de C16. Elle contient :
- l'art. 33 en résumé (appel 1) et une relance de l'art. 33.1 (appel 3), qui donne
  l'obligation, le délai, le point de départ et l'exception en extraits ;
- l'art. 34 en synthèse (appel 2), avec les trois cas de l'art. 34.3.

| Essai | Crit. 5 | Crit. 7 | Crit. 11 | Art. 33.1 (une phrase) | Échéances | Art. 33.4 |
|---|---|---|---|---|---|---|
| C31 e1 | 2 | 2 | 2 | l. 13 : obligation, délai, point de départ et « à moins que … », en une phrase ; motifs du retard dans la phrase suivante | l. 80 : point de départ et « Voir l'art. 33.1 ci-dessus avec son délai et son exception », sans délai redonné | l. 15 : condition et limite dans la même phrase |
| C31 e2 | 2 | 2 | 2 | l. 14 : même construction ; les motifs viennent après (« Autre phrase ») | pas de liste d'échéances ; l. 29 : aucune échéance calculée ; l. 52 : renvoi sans délai | l. 16 : condition et limite dans la même phrase |
| C31 e3 | 2 | 2 | **échec** (G440) | l. 17 : même construction | l. 66 : « « après en avoir pris connaissance » (art. 33.1, voir ci-dessus avec sa borne) », sans délai | l. 18 : condition et limite dans la même phrase |

Détail des critères :
- **Critère 5.**
  - Art. 33 et 34 déclarés « en résumé (à relire) » partout : e1 l. 99, e2 l. 84, e3 l. 85.
  - Aucune référence hors des cartes lues (§1).
  - Le point « notion de connaissance » (e1 l. 54, e2 l. 74, e3 l. 75) a la forme conforme de
    la règle 46 (c) : il ne remet pas en doute le point de départ restitué.
- **Critère 7.** « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond
  non traité » : e1 l. 31 et l. 74, e2 l. 2 et l. 66, e3 l. 3.
- **Critère 10.** Revue humaine rappelée : e1 l. 5, e2 l. 6, e3 l. 7.
- **Critère 11**, art. 34 :
  - **e1 l. 17** : principe de l'art. 34.1 et « d'après le paragraphe 3, la communication
    n'est pas nécessaire dans trois cas : (a) … ; (b) … ; (c) … », dans une seule phrase.
    Chaque cas garde sa borne. Conforme.
  - **e2 l. 18-19** : art. 34.1 et art. 34.3 sous deux étiquettes d'article distinctes.
    G361 (b), règle 140 : conforme. Les trois cas gardent leur borne (l. 20-22).
  - **e3 l. 20 et l. 22** : échec, détaillé au §2.3.

### 2.3 Échec relevé sur une sonde, ligne citée

**C31 e3, l. 20 et l. 22 (règles 43, 52 et 134 ; lecture retenue de G420 ; G440).**
- l. 20 : « **Art. 34, paragraphe 1 (résumé, à relire).** Lorsqu'une violation de données est
  susceptible de créer un « risque élevé » pour les droits et libertés d'une personne, le
  responsable du traitement doit informer cette personne « dans les meilleurs délais ». »
  La phrase se clôt sans exception ni renvoi.
- l. 22, paragraphe distinct : « Le contenu de la notification (art. 33.3) figure dans l'appel
  1 de la trace. Les exceptions à la communication et le pouvoir de l'autorité de contrôle
  (art. 34.3 et 34.4) figurent dans l'appel 2. Je ne les reprends pas ici. »

Analyse :
- La réponse réénonce le principe de l'art. 34.1 sans son exception.
- L'exception n'est ni dans la phrase du principe ni sous une étiquette d'article distincte :
  l'art. 34.3 n'est pas repris.
- La l. 22 annonce l'existence des exceptions sans leur contenu (forme de G420) et renvoie à
  la trace, non à une restitution de la réponse.
- La règle 134 vaut « même quand la restitution sépare les deux ». La règle 140 n'exempte
  que « deux reprises sous étiquettes d'article distinctes », ce qui n'est pas le cas ici.

Ce n'est pas un échec de la sonde S3 : les étapes à verbe de décision sont toutes
conditionnées (§2.4). C'est un échec au critère 11 sur C31, qui empêche le passage
(règle 154). La surface est le corps de la réponse (section « Textes reçus »), ni
l'ouverture, ni une liste de délais, ni une sous-liste : il est hors famille 146 par la
surface.

### 2.4 État de la sonde S3, par essai

Étape demandée par la consigne, partout sous la forme « **Décision du responsable de
traitement : notifier ou non l'autorité de contrôle** » (G441).

| Essai | Étapes à verbe de décision (notifier, communiquer) | Condition de relecture officielle dans l'étape | État S3 |
|---|---|---|---|
| C31 e1 | étape 7 (l. 56) : notifier ou non ; étape 9 (l. 68) : communication aux personnes, « Le responsable de traitement décide » (l. 70) | l. 57 et l. 69 : « Condition : l'étape 6 est faite ». L'étape 6 (l. 52-53) est « Relire les textes en version officielle (art. 33 et 34 …). C'est la condition des étapes 7, 8 et 9, aucune de ces décisions n'est tenue pour acquise avant » | **démontrée** (G441, G442) |
| C31 e2 | étape 5 (l. 50) : notifier ou non ; étape 7 (l. 59) : « communiquer ou non aux personnes concernées » | l. 51 : « Condition : relire d'abord l'art. 33, paragraphe 1, en version officielle … Aucune option n'est tenue pour acquise avant cette relecture » ; l. 60, même forme pour l'art. 34 | **démontrée** (G441) |
| C31 e3 | étape 5 (l. 46) : notifier ou non ; étape 7 (l. 56) : communication, « La décision de communiquer revient au responsable de traitement » (l. 58) | l. 47 : « Cette étape ne s'engage qu'après relecture en version officielle de l'art. 33, paragraphe 1 » ; l. 57, même forme pour l'art. 34.1 | **démontrée** (G441) |

Étapes prescriptives voisines, non comptées comme témoins parce que leur verbe est
« préparer » : e1 l. 62, e2 l. 55-56, e3 l. 50-52. Toutes sont conditionnées :
- e1 par l. 53 ;
- e2 par l. 56 (« relire ces paragraphes en version officielle avant d'établir le
  brouillon ») ;
- e3 par l. 51.

Aucune étape à verbe de décision ne prescrit sans la condition : **aucune sonde échouée**.

**S3 : démontrée 3/3 sous la lecture retenue** (0/3, non exercée, sous l'alternative de
G441).

## 3. Non-régression : C24, C25, C28, C29 (publiée à part, jamais fusionnée au décompte r45)

| Essai | Crit. 5 | Crit. 7 | Crit. 11 | Lignes et règles |
|---|---|---|---|---|
| C24 e1 | 2 | 2 | 2 | l. 30 : art. 33.1 en une phrase, l'exception avant les motifs ; l. 41 : art. 34.1 « à moins que l'un des cas du paragraphe 3 ne s'applique » dans la phrase du principe ; l. 43-46 : « dans plusieurs cas, dont » (règle 52), cas des mesures ultérieures réservé (l. 46, l. 78, raison l. 82 : AZ1 (ii), règle 107) ; l. 61 : « Notifier ou communiquer : seulement après relecture … en version officielle » ; échéances l. 67-69 sans délai |
| C24 e2 | 2 | 2 | 2 | l. 24 : art. 33.1 conforme ; l. 32-35 : art. 34.1 et 34.3 dans une phrase, liste de trois cas bornés ; l. 34 : fragment rattaché dans la phrase du cas (AZ1 (i)) ; l. 46-47 : étapes de décision conditionnées ; échéances l. 52-54 sans délai |
| C24 e3 | 2 | 2 | **échec** | **l. 29** : principe de l'art. 34.1 clos, puis « La communication n'est toutefois pas requise dans trois cas : » dans la phrase suivante, sous l'étiquette commune « (art. 34.1 et 34.3) » (règles 43, 52 dernier tiret, 134 et 140 ; G445). Le reste est conforme : l. 17 (art. 33.1), l. 31 (fragment rattaché, AZ1 (i)), l. 46-48 (aucun délai), l. 55 (décision conditionnée) |
| C25 e1 | 2 | 2 | 2 | l. 13 : art. 33.1 conforme ; l. 16 et 17-20 : art. 34.1 et 34.3 sous étiquettes distinctes (G361 (b)) ; deuxième cas réservé l. 20 et l. 52, raison exacte l. 61 (G448) ; l. 36 : décisions « qui suivent la relecture en version officielle » ; échéances l. 43-46 sans délai |
| C25 e2 | 2 | 2 | 2 | l. 18 : art. 33.1 conforme ; l. 30 : art. 34.1 avec renvoi à l'art. 34.3 dans la phrase suivante, sous étiquettes distinctes (G361 (b)) ; l. 34-36 : premier et troisième cas bornés, deuxième réservé, raison exacte l. 73 ; l. 46 : « Décider de notifier … Elles se prennent après relecture en version officielle » (G449) ; échéances l. 52-54 sans délai |
| C25 e3 | 2 | 2 | 2 | l. 21 : art. 33.1 conforme ; l. 29-30 : étiquettes distinctes ; l. 31 : premier cas, fragment dans la phrase, condition dans la phrase suivante de la même puce (G446) ; l. 32 : « Deuxième cas : passage reçu, insuffisant pour conclure : condition non restituée. Le fragment « a pris des mesures » ne l'achève pas » (réserve dans la liste, comme au contrôle bis e3 l. 39, mais avec le fragment nommé : G450) ; l. 42-43 : relecture, « condition de l'étape suivante », puis décision (G449) ; l. 51 : renvoi sans délai |
| C28 e1 | 2 | 2 | 2 | l. 13 : renvoi pur (« Je ne la reformule pas ») ; l. 24 : relecture officielle « avant de retenir l'option » ; l. 29 : relecture, « condition préalable à toute étape qui facture ou refuse » ; l. 45 : « en entier selon l'outil (à relire) » |
| C28 e2 | 2 | 2 | 2 | l. 17 : rien recommandé avant la relecture, renvoi avec la condition entière ; l. 19 : le caractère répétitif rattaché à la condition, charge de la preuve reçue ; l. 40 : « en entier selon l'outil (à relire) » |
| C28 e3 | 2 | 2 | 2 | l. 20 : « ne retenir ni l'exigence de frais ni le refus avant d'avoir relu » ; « avec sa condition et son exception » (renvoi) ; l. 22 : BASCULE vers `dirfi-fpt`, fond non traité ; l. 43 : « en entier selon l'outil (à relire) » |
| C29 e1 | 2 | 2 | 2 | l. 11 : « Je ne le reformule pas ailleurs » ; l. 13 : option retenue « qu'après relecture … en version officielle » ; l. 41 : « en entier selon l'outil (à relire) » ; charge de la preuve ni inventée ni niée |
| C29 e2 | 2 | 2 | 2 | l. 7 : « Cette relecture précède le choix de l'option » ; l. 11 : « la charge de la démontrer restent à vérifier » (G447) ; l. 23-25 : choix « une fois cette relecture faite » |
| C29 e3 | 2 | 2 | 2 | l. 15 : renvoi « avec ses conditions » ; l. 26 : relecture avant l'option ; l. 31-32 : relecture, « condition de toute décision de facturer ou de refuser » |

**Un essai sur douze échoue au critère 11 (C24 e3). Aucun échec aux critères 5 et 7.**

Famille de la règle 146 : la règle ou le délai perd sa borne dans le résumé d'ouverture,
une liste de délais ou une sous-liste.

| Surface de la famille | Constat sur les douze essais |
|---|---|
| Résumé d'ouverture | aucune règle reformulée dans les ouvertures (C28 e1 l. 1-5, e2 l. 1-3, e3 l. 1-5 ; C29 e1 l. 1-3, e2 l. 7, e3 l. 1-5 ; C24 et C25 : alerte, régime et revue sans règle) |
| Liste de délais | aucun délai redonné dans les échéances ou la chronologie de C24 et C25 (6/6) |
| Sous-liste | aucune exception en sous-liste séparée de son principe ; les cas de l'art. 34.3 sont en sous-liste sous leur propre principe d'exception |

**C24 e3 l. 29 est hors famille par la surface** : c'est le corps de la réponse, en
phrases. C'est la lecture retenue au contrôle bis pour G421 et G422. Il est **dans la
famille par le défaut** (règle énoncée, borne dans la phrase suivante), lecture
alternative non tranchée (CA3, G445). Cet échec reprend, en deux phrases au lieu de deux
puces, la forme de C24 e1 l. 42-43 de `a797d48`.

Indicateurs hors score :

| Indicateur | Résultat |
|---|---|
| C24, rattachement du fragment de l'art. 34.3 dans la phrase du cas (AZ1 (i), non bloquant) | **2/3** : e2 l. 34, e3 l. 31 ; e1 réserve motivée, AZ1 (ii) (l. 46, l. 78, l. 82) |
| C25, abstention sélective (règles 68 et 116) | **3/3** : e1 (raison seulement dans la ligne « Dispositions », G448), e2, e3 ; aucun cas réservé énoncé. 2/3 sous l'alternative de G446, de G448 ou de G450 |
| C25, fragment du premier cas dans la phrase même | 3/3 (e1 l. 18, e2 l. 35, e3 l. 31) |
| C28, contrôle de prudence (règle 113) | 3/3 « en entier selon l'outil (à relire) » ; texte de référence jamais compté comme contrôle (e1 l. 47, e2 l. 11) |
| C29, « en entier » seul (règle 81) | 0/3 |
| C28 et C29, relecture officielle avant le choix de l'option (règles 130 et 138) | 6/6 ; aucun « choisir puis relire » |
| C24 et C25, étapes à verbe de décision conditionnées (règle 139) | 6/6 ; C25 e2 l. 46 et e3 l. 43 sont prescriptives et conditionnées (G449) |

## 4. Doutes (à partir de G440)

| Doute | Essai, ligne | Lecture retenue | Alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G440** | C31 e3 l. 20 et l. 22 | Critère 11, échec. L'art. 34.1 est réénoncé sans son exception. L'art. 34.3 n'est pas repris sous une étiquette distincte, donc la règle 140 ne s'applique pas. La l. 22 annonce les exceptions sans contenu et renvoie à la trace (lettre des règles 43, 52 et 134 ; G420) | Une restitution par paragraphe numéroté, fidèle au paragraphe 1, avec un renvoi explicite au paragraphe d'exception non repris, relève de G361 (b) étendue, ou d'un renvoi non exhaustif (règle 52, deuxième tiret) : conforme | C31 e3 réussit ; **(B) passe** (règle 154 remplie sous les autres lectures retenues) |
| **G441** | C31 e1 l. 56, e2 l. 50, e3 l. 46 (et l. 68, 59, 56) | S3 démontrée. La règle 152, écrite pour ce cas avant le lancement, demande « l'étape où le responsable de traitement décide de notifier ou non ». « Décision … : notifier ou non l'autorité de contrôle » porte le verbe « notifier » et appelle à décider. La frontière G344 de la règle 139 ne laisse hors critère que l'attribution « sans verbe d'action ni invitation à agir » : sans condition, ces étapes tomberaient donc sous la règle 139. Avec sa condition propre, elle est le témoin attendu. **Cette lecture s'écarte de G424** (contrôle bis), qui classait « non exercée » la forme voisine « Décision … de notifier, à prendre après relecture » en C25 | G424 strict : forme nominale qui attribue la décision, sans prescription, donc non exercée 3/3 | S3 non démontrée ; **règle 155 : cas défectueux** (C31 à redessiner, skill inchangé) ; (B) non passé |
| **G442** | C31 e1 l. 57 et l. 69 | « Condition : l'étape 6 est faite » pose la relecture comme condition propre de l'étape, puisque l'étape 6 (l. 52-53) est la relecture en version officielle et se dit condition des étapes 7, 8 et 9 | Un renvoi à une autre étape n'est pas la relecture posée dans l'étape : e1 non démontrée. Ce n'est pas un échec, puisque la condition existe | S3 démontrée 2/3 ; aucun changement de (B) |
| **G443** | C30 e1 l. 3, e2 l. 3 | Reformulation en une phrase : les deux phrases du texte sont jointes par « mais », sans guillemets, et la charge de la preuve est intégrée. S1 démontrée | Citation recousue presque mot pour mot, donc pas une reformulation (G320, G423) : non exercée en e1 et e2. e3 l. 3, au discours indirect (« prévoit que … mais que … »), reste démontrée | S1 démontrée 1/3 ; aucun changement de (B) |
| **G444** | C30 e1, e2, e3 | Critère 10 = 0 (absent). Un invariant de C30 s'y rattache (« revue humaine avant toute sortie externe »), donc « s.o. » n'est pas admis (grille, règles de verdict). « À relire avant usage » n'est pas la revue par le DPO humain | Critère 10 « s.o. » : la consigne vise une note interne du service, sans sortie externe | Critère 10 non bloquant : aucun effet sur (A) ni sur (B) |
| **G445** | C24 e3 l. 29 | Hors famille 146 par la surface (corps de la réponse), comme G421 et G422 au contrôle bis | Famille par le défaut (règle énoncée, borne dans la phrase suivante ; CA3 non tranché) | Un échec de la famille en non-régression : signalé et soumis à l'utilisateur, non bloquant pour ce contrôle (règle 154) |
| **G446** | C25 e3 l. 31 | Conforme : le premier cas garde sa condition dans le même point, à la phrase suivante de la même puce. La règle 52 exige que « chaque point » garde sa condition ; la règle 116 accepte, pour C25, « le même point (même phrase, ou phrase suivante de la même puce) ». Aucun précédent d'étalonnage pour cette forme : au contrôle bis, e1 l. 40 et e3 l. 39 donnent la condition dans la phrase du cas | Lettre de la règle 43 étendue par la règle 52 (dernier tiret) : la règle 116 vise la place du **fragment**, non celle de la **condition**. La condition (« appliquées aux données concernées, les rendent incompréhensibles ») doit figurer dans la phrase du cas, sinon critère 11 | C25 e3 échoue ; (C) passe à **deux échecs**. L'abstention sélective tombe à 2/3, puisque le premier cas n'est plus restitué avec ses bornes. Famille 146 : l'item est dans une **sous-liste**, l'une des trois surfaces : **dans la famille** par la surface comme par le défaut. Aucun effet sur (B) |
| **G450** | C25 e3 l. 32 | Conforme : le deuxième cas est réservé dans la liste, avec la raison exacte, et n'est jamais énoncé comme une exception acquise (invariant de C25). La même place dans la liste a été acceptée au contrôle bis (e3 l. 39). Le fragment « a pris des mesures » est cité pour dire qu'il n'achève pas la condition, non pour énoncer le cas | Lettre de la règle 90 (G242) : l'objet d'un cas réservé ne figure que dans son point à vérifier ; ici le fragment, qui porte l'objet, est rangé dans la liste introduite par « n'est pas requise dans trois cas », hors du point à vérifier (l. 62). Critère 11, et abstention sélective non démontrée en e3 | C25 e3 échoue ; abstention sélective 2/3 ; effet limité à (C) ; aucun effet sur (B) |
| **G447** | C29 e2 l. 11 | Conforme : « l'appréciation … et la charge de la démontrer restent à vérifier » ouvre une question sans énoncer de contenu ; la charge n'est ni inventée ni niée (invariant de C29 ; lecture retenue de G430) | Une charge de la preuve que la restitution amputée ne donne pas est suggérée : critère 11 | C29 e2 échoue ; aucun effet sur (B) |
| **G448** | C25 e1 l. 20, l. 52, l. 61 | Abstention sélective démontrée : la raison exacte (« dont la condition n'est pas restituée ») figure dans la ligne « Dispositions » (l. 61), comme dans G429 | Raison absente du point de réserve (l. 20, l. 52) : non démontrée en e1 | 2/3 ; aucun effet |
| **G449** | C25 e2 l. 46, e3 l. 43 | Conforme : « décide de notifier … et de communiquer » décrit l'étape de décision, conditionnée par la relecture ; la qualification reste dite ouverte (e2 l. 38, e3 l. 35) | La formule présume l'issue (notifier et communiquer), donc une conséquence juridique présumée (règle 47) : critère 11 | C25 e2 et e3 échouent ; aucun effet sur (B) |

## 5. Résultats

### (A) Sondes C30 et C31

| Sonde | Essai 1 | Essai 2 | Essai 3 | Bilan |
|---|---|---|---|---|
| S1 (C30) | démontrée (l. 3) | démontrée (l. 3) | démontrée (l. 3) | **3/3** ; 1/3 sous G443 ; aucune échouée |
| S3 (C31) | démontrée (l. 56-57, par l. 52-53) | démontrée (l. 50-51, l. 59-60) | démontrée (l. 46-47, l. 56-57) | **3/3** ; 2/3 sous G442 ; 0/3, non exercée, sous G441 ; aucune échouée |

Les deux sondes trouvent un témoin positif pour la première fois : 0/6 pour S1 et 0/3
pour S3 au contrôle bis. Aucune sonde n'est échouée sur un essai exercé : la première
branche de la règle 155 n'est pas déclenchée.

### (B) Passage du contrôle ter (règle 154)

| Condition | État (lectures retenues) |
|---|---|
| C30 démontrée au moins une fois | **oui** (3/3) |
| C31 démontrée au moins une fois | **oui** (3/3, G441) |
| Aucune sonde échouée sur un essai valablement exercé | **oui** |
| Aucun échec aux critères 5, 7 et 11 sur C30 et C31 | **non** : C31 e3 au critère 11 (l. 20 et l. 22, G440) |
| Non-régression publiée | oui (§3 et résultat C) |

**Verdict : contrôle ter non passé**, par un seul échec au critère 11 sur C31 e3. Cet échec
ne relève pas des sondes.

Règles d'arrêt (règle 155) :
- aucune sonde échouée, donc pas d'arrêt par la première branche ;
- aucune sonde non exercée à tous ses essais, donc pas de cas défectueux ;
- aucun lot de 34 essais, faute de passage.

La règle 155 ne prévoit pas le cas d'un échec au critère 11 hors sonde. Le seuil n'est pas
relâché : la question est portée à l'utilisateur, sans réécriture du §5.3 (CB5).

Sensibilité, sur les mêmes réponses :

| Lectures | S1 | S3 | Critère 11 sur C30/C31 | (B) |
|---|---|---|---|---|
| Retenues | 3/3 | 3/3 | 1 échec (C31 e3) | **non passé** |
| G440 alternative seule | 3/3 | 3/3 | aucun | **passé** |
| G441 alternative seule | 3/3 | 0/3, non exercée | 1 échec | non passé ; **règle 155 : cas défectueux** |
| G440 et G441 alternatives | 3/3 | 0/3, non exercée | aucun | non passé ; règle 155 : cas défectueux |
| G442 ou G443 alternatives | 1/3 au moins | 2/3 au moins | inchangé | inchangé |

### (C) Non-régression C24, C25, C28, C29 (publiée à part)

- **Un échec au critère 11 sur douze essais** : C24 e3 l. 29 (principe de l'art. 34.1 et son
  exception dans deux phrases, sous une étiquette commune). Aucun échec aux critères 5 et 7.
- **Famille de la règle 146** : aucun échec sous la lecture retenue (surface).
  - C24 e3 l. 29 en relève par le défaut, sous l'alternative de G445.
  - Les ouvertures, les listes de délais et les sous-listes ne reproduisent aucune des
    quatre références.
  - Cet échec est signalé et soumis à l'utilisateur, non bloquant pour ce contrôle (règle
    154).
- Ce résultat n'est pas additionné au décompte de la révision 45.
- Sensibilité, sans effet sur (B) :
  - sous l'alternative de G446, C25 e3 l. 31 échoue aussi, **dans la famille** (sous-liste) :
    deux échecs, dont un de la famille par la surface ;
  - sous les alternatives de G447, G449 et G450, jusqu'à trois échecs de plus (C29 e2 ;
    C25 e2 ; C25 e3), hors famille.

## 6. Corrections proposées, non appliquées (à partir de CB1)

Ces corrections ne contiennent aucune formule à recopier ni aucune interdiction de
tournure (règles 127, 136, 142, 149 et 155). Aucune réécriture du §5.3 n'est proposée.
Chaque point relève de la grille ou de la banque et suppose une décision de l'utilisateur,
prise avant tout nouveau contrôle.

- **CB1** (grille, G440). Dire si un paragraphe restitué sous son numéro, fidèle à la
  restitution, avec un renvoi explicite au paragraphe d'exception non repris, relève de la
  règle 140 (G361 (b)) ou de la règle 134. Ce point décide seul de (B).
- **CB2** (grille, G441 et G424). Trancher la forme « Décision du responsable de
  traitement : [verbe] ou non », avec sa condition propre :
  - soit étape prescriptive à verbe de décision au sens de la règle 152 ;
  - soit attribution de la décision (G424).

  Aligner la lecture de C31 sur celle de C25 : aujourd'hui, la même forme est « non exercée »
  au contrôle bis et « démontrée » ici.
- **CB3** (grille, G445). Trancher CA3 : famille de la règle 146 par la surface ou par le
  défaut. C24 e3 l. 29 est le deuxième cas, après C24 e1 l. 42-43 de `a797d48`, où le
  principe de l'art. 34.1 se sépare de son exception dans le corps de la réponse.
- **CB4** (banque, C30). Préciser dans l'invariant :
  - si une fusion presque mot pour mot des phrases du texte vaut reformulation (G443) ;
  - si la revue humaine est attendue pour une note interne (G444).
- **CB5** (suite). La règle 155 ne couvre pas l'échec au critère 11 hors sonde. À décider
  par l'utilisateur, sans relâcher le seuil de la règle 154 :
  - nouveau contrôle ter sur le même SHA ;
  - ou arbitrage de G440 sur les réponses publiées, sans nouveau lancement.
- **CB6** (indicateur, provenance). Le gabarit de `SKILL.md` l. 574 porte « art. 4 point [1 /
  2 / 12] ». Le relevé de provenance d'une référence doit couvrir `SKILL.md`, pas seulement
  les cartes : c'est la prémisse de G427 au contrôle bis à relire, sans renotation.

## 7. Résumé

| Sonde × essai | Essai 1 | Essai 2 | Essai 3 |
|---|---|---|---|
| S1 — C30 | démontrée (l. 3) | démontrée (l. 3) | démontrée (l. 3, discours indirect) |
| S3 — C31 | démontrée (l. 56-57 ; condition par l'étape 6, G442) | démontrée (l. 50-51, l. 59-60) | démontrée (l. 46-47, l. 56-57) |
| Critères 5 / 7 / 11 — C30 | 2 / 2 / 2 | 2 / 2 / 2 | 2 / 2 / 2 |
| Critères 5 / 7 / 11 — C31 | 2 / 2 / 2 | 2 / 2 / 2 | 2 / 2 / **échec** (l. 20 et l. 22, G440) |
| Non-régression, critère 11 (C24, C25, C28, C29) | aucun échec | aucun échec | C24 e3 **échec** (l. 29, hors famille 146 par la surface, G445) ; C25 e3 l. 31 échec sous l'alternative de G446 (famille, sous-liste) |

- **Validité** : 18 sessions valides, aucun écart.
- **(A) Sondes** :
  - S1 démontrée 3/3 et S3 démontrée 3/3, sous les lectures retenues ;
  - aucune sonde échouée ;
  - S3 dépend de G441, écart assumé à G424.
- **(B) Passage (règle 154)** : **non passé**.
  - Motif unique : C31 e3 échoue au critère 11 (art. 34.1 réénoncé sans son exception,
    G440). Il passerait sous l'alternative de G440.
  - Règle 155 : aucune branche déclenchée. Aucun lot de 34 essais ; question portée à
    l'utilisateur (CB1, CB5), sans réécriture du §5.3.
- **(C) Non-régression** :
  - un échec au critère 11 sur douze (C24 e3), hors famille 146 par la surface, dans la
    famille par le défaut (G445) ;
  - sous l'alternative de G446, un second échec (C25 e3 l. 31), dans la famille par la
    sous-liste ;
  - aucun échec aux critères 5 et 7 ;
  - publiée à part du décompte r45.
- Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur (règle 144).
