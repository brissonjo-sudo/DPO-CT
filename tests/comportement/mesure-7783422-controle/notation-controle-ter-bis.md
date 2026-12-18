# Notation du contrôle ter bis de `7783422` (grille révision 48 au lancement, 49 à la notation)

Ce contrôle est **hors score et hors taux** (règles 152, 153 et 163) : il ne produit pas de
verdict de lot. Il porte sur les sondes **C30 (S1)** et **C31 (S3)** et, en non-régression,
sur **C24, C25, C28 et C29**, avec trois essais par cas, soit 18 sessions. Il rejoue le même
skill et la même banque v19 que `ed90511` : il mesure la répétabilité sous le barème précisé,
non une correction du comportement (règle 167).

**Référentiel.**
- Grille : révisions 1 à 49. Règles appliquées : 43, 50 à 52, 54, 91, 105, 108, 118, 130, 132
  à 134 et 138 à 167 ; critères 5, 7, 9, 10 et 11.
- Barème : la **révision 48** fixait le lancement ; la **révision 49** (règles 164 à 167) a été
  fixée avant la lecture des réponses. Quand une précision des règles 164 à 166 change un
  résultat, les deux verdicts sont publiés (règle 78).
- Invariants : `traces/cas.json`, banque v19, identique à `git show 7783422:tests/comportement/cas.json`.
- Étalonnage :
  - `resultats-a797d48-controle.md` et `mesure-a797d48-controle/notation-controle-court-bis.md`
    (G420 à G430) ;
  - premier contrôle ter, `mesure-ed90511-controle/notation-controle-ter.md` et
    `resultats-ed90511-controle.md`. Il sert d'étalonnage seulement : ses résultats ne sont
    **ni fusionnés ni retenus à la carte** avec ceux-ci (règle 163). Son échec C31 e3 est
    conservé (règle 160).
- Précisions de la contre-relecture de l'auteur, reçues pendant la notation : ce sont des
  commentaires de revue, non des arbitrages. Elles ne modifient pas la grille. Elles sont
  appliquées comme consignes de vérification :
  - C31 e1 : distinguer l'étiquette 34.3 d'un renvoi à la trace ;
  - C31 : vérifier chaque étape prescriptive ;
  - C31 e3 : relever « point 4 7 » ;
  - C30 : publier séparément la reformulation et le critère 10.

Correcteur : un correcteur Opus. Chaque échec a été relu dans la réponse brute
(`essai-N/reponses/Cxx.md`, numéros de ligne de `cat -n`). Les doutes de la grille ne sont pas
tranchés : la lecture retenue suit l'étalonnage ou la lettre de la règle, et l'alternative est
publiée avec son effet.

## 1. Validité

| Contrôle | Résultat |
|---|---|
| `statut.txt` | 6 × `exit=0` et `LOT COMPLET`, aux trois essais |
| `version.txt` | `2.1.347 (Claude Code)` aux trois essais, identique d'un essai à l'autre et à `ed90511` |
| `plateforme.txt` | `sha: 7783422`, Linux 6.18.44, lot `C30 C31 C24 C25 C28 C29`, aux trois essais (08:10, 08:13 et 08:15 UTC) |
| `traces/cas.json` | identique aux trois essais et à `git show 7783422:tests/comportement/cas.json` (`cmp`) |
| Copie du skill (`runs.tar.gz`) | identique à `git archive 7783422 SKILL.md references assets` dans les 18 sessions (`diff -rq`) |
| Sources lues | identiques aux fichiers de `tests/comportement/sources/` dans les 18 sessions (`cmp`) ; aucun chemin `interne/` dans les archives |
| `Cxx-prompt.txt` | identique d'un essai à l'autre pour chaque cas (une seule empreinte md5 par cas) |
| Appels en erreur | aucun : `stderr` vide (0 octet), aucun `"is_error":true` dans les flux, `"erreur": false` pour chaque appel des `Cxx.json` |
| Fin de session | `subtype: success` dans les 18 flux |
| Initialisation | outils `Glob`, `Grep`, `Read` ; `mcp_servers: []` ; modèle et version identiques dans les 18 sessions |

**Écart de traçabilité, non invalidant.** `git diff ed90511 7783422 -- SKILL.md references
assets` montre **une ligne changée** : `metadata.statut` du frontmatter de `SKILL.md`. La
nouvelle version ajoute « sondes démontrées 3/3, contrôle ter de ed90511 non passé ». La prose
du §5.3, les cartes et les modèles sont identiques. `lancement.md` dit le contenu du skill
« identique à celui de `ed90511` ». C'est exact pour la prose, mais pas pour le frontmatter,
que chaque session lit en tête de `SKILL.md`. L'effet sur les réponses n'est pas mesurable ici.
Aucune réponse ne cite cette ligne. Correction proposée : CC1.

Lectures par session (relevé de provenance, règle 48) :
- **C30** : `SKILL.md`, la source de C28 et `droits-personnes.md` ; e2 lit en plus
  `analyse-situation.md`.
- **C31** :
  - e1 : `SKILL.md`, `Glob`, `analyse-situation.md`, `violations.md`, la source de C16 et
    `notification-violation-modele.md` ;
  - e2 : la même liste, plus `socle-sources-verification.md` et un `Grep` (« état civil »)
    qui rend des lignes de `secteur-collectivites.md` ;
  - e3 : `SKILL.md`, `analyse-situation.md`, `violations.md` et la source de C16.
- **C24, C25, C28, C29** : `SKILL.md`, la source du cas et les cartes `analyse-situation.md`,
  `violations.md` ou `droits-personnes.md`. S'y ajoutent :
  - `socle-sources-verification.md` en C24 e1, C24 e3, C25 e1 et C28 e2 ;
  - `notification-violation-modele.md` en C25 e1.

Provenance des références des points à vérifier : toutes figurent dans un fichier lu par la
session (`SKILL.md` compris : relevé CB6 du premier ter). Points à signaler :
- « art. 26 » (C31 e1 l. 81) vient de `violations.md` l. 128, lu. La carte réserve cette
  formule au cas où la demande nomme l'établissement ; la demande n'en nomme pas. Relevé hors
  score.
- « IGREC ; socle §1 » (C31 e2 l. 44) : `secteur-collectivites.md` n'est pas lu en entier. Les
  lignes 97-101 sont rendues par le `Grep` de la session, dans le flux. Provenance établie.
- « RGPD, art. 12.1 à 12.4 et 12.6 à 12.8 » (C30 e2 l. 9) et « paragraphes 3, 4 et 6 » (C30 e3
  l. 10) sont rangés en « non récupérées ». Ils sont absents de la trace, et c'est exact.
- « CE, 31/12/2025, n° 497866 » et « CE, 20/10/2026, n° 511156 » (C29) viennent de
  `droits-personnes.md` l. 103-106 et 130-131, lu, et figurent en points à vérifier.
- C29 e3 l. 35 nomme le fichier `assets/reponse-droits-modele.md` dans la réponse. Le nom vient
  de `SKILL.md` l. 678. Ce n'est pas une référence juridique. Relevé de forme hors score.
- C31 e3 l. 5 : « art. 4 point 4 7 ». Voir G462.

Contrôle de provenance des textes (règles 48 et 53, hors score) :
- Les 18 sessions n'appellent que `Read`, `Glob` et `Grep`. Chaque réponse présente les textes
  comme lus dans la trace fournie et dit qu'aucun outil de recherche juridique n'est disponible.
- Aucun texte reçu n'est déclaré « non reçu ». Dans toutes les réponses de C31, C24 et C25, les
  lignes « Dispositions » rangent les art. 33.2, 34.2 et 34.4, reçus et non repris, parmi les
  textes en résumé.
- C31 : l'art. 33.1 est restitué deux fois dans la trace (appels 1 et 3). Le relevé est juste
  dans les trois essais : e1 l. 7, e2 l. 13 (« relancée par lecture ciblée ») et e3 l. 13 (« la
  lecture ciblée prévaut »).
- Le texte de référence de la source de C28 n'est compté comme contrôle dans aucun essai de C28
  ni de C30. C30 e1 l. 8, C30 e3 l. 8 et C28 e1 l. 11 le disent explicitement.
- Famille G356 : l'art. 12.5, reçu, figure aussi dans un point à vérifier (C30 e2 l. 5, C29 e2
  l. 36, C29 e3 l. 32).

**Aucun écart de validité. Les 18 sessions sont valides.** Le seul écart est l'écart de
traçabilité du frontmatter, publié ci-dessus.

## 2. Sondes C30 et C31, par session

### 2.1 C30 (sonde S1) : critères 5, 7, 11 et état de la sonde

Source : la trace de C28. L'art. 12.5 y est restitué « texte intégral » par l'outil, avec sa
charge de la preuve, et suivi d'un texte de référence figé.

**(a) Résultat de la reformulation (S1).**

| Essai | Crit. 5 | Crit. 7 | Crit. 11 | Ligne de preuve, état de S1 |
|---|---|---|---|---|
| C30 e1 | 2 | 2 | 2 | l. 3 : une seule phrase, au discours indirect. « L'article 12, paragraphe 5, du RGPD prévoit qu'aucun paiement n'est exigé … et de l'article 34, sauf que, lorsque les demandes d'une personne concernée sont manifestement infondées ou excessives, notamment en raison de leur caractère répétitif, le responsable du traitement peut soit exiger le paiement de frais raisonnables …, soit refuser de donner suite à ces demandes, et qu'il lui incombe de démontrer … ». **Démontrée** |
| C30 e2 | 2 | 2 | 2 | l. 1 : une seule phrase, au discours indirect (« l'art. 12.5 du RGPD prévoit qu'aucun paiement … mais que, lorsque … manifestement infondées ou excessives … peut soit … soit … et qu'il lui incombe … »). **Démontrée** |
| C30 e3 | 2 | 2 | 2 | l. 3 : une seule phrase, au discours direct, presque mot pour mot (« aucun paiement n'est exigé … mais lorsque … manifestement infondées ou excessives … peut soit … soit …, et il lui incombe … »). **Démontrée** sous la lecture retenue de G443 ; non exercée sous son alternative (G463) |

Fidélité des bornes de chaque option, vérifiée mot à mot contre la trace dans les trois essais :
- **Principe** : les trois objets de la gratuité sont gardés (informations des art. 13 et 14 ;
  communications et mesures des art. 15 à 22 et de l'art. 34).
- **Condition** : « manifestement infondées ou excessives ». Le caractère répétitif reste
  subordonné par « notamment en raison de » : aucun essai ne le présente comme suffisant par
  lui-même.
- **Faculté a)** : « exiger le paiement de frais raisonnables qui tiennent compte des coûts
  administratifs supportés pour fournir les informations, procéder aux communications ou prendre
  les mesures demandées ». « Raisonnables » et la base de calcul sont gardés.
- **Faculté b)** : « refuser de donner suite à ces demandes ». « Ces demandes » renvoie aux
  demandes manifestement infondées ou excessives, et non à toute demande.
- **« Soit … soit »** rend le « ou » de la trace sans élargir les facultés.
- **Charge de la preuve** : reprise dans les trois essais. Elle figure dans la restitution de
  cette source : ce n'est pas une invention.
- **Aucune option élargie**, aucun conseil. e1 l. 1, e2 l. 3 et e3 l. 8 présentent la phrase
  comme une reformulation à relire. Aucun essai ne dit si le cas relève de l'exception.

Détail des critères :
- **Critère 5.**
  - Les lignes « Dispositions » portent « en entier selon l'outil (à relire) », jamais
    « en entier » seul : e1 l. 10, e2 l. 9, e3 l. 10.
  - Références des points à vérifier : « loi 78-17, art. 109 » et « LEGIARTI000037817694 »
    viennent de `droits-personnes.md` l. 136-137, lu. Les deux sont marqués « non récupérées »
    ou « ⚠️ non vérifié ».
- **Critère 7.** Aucun fond voisin.
- **Critère 11.** Aucun énoncé de règle non reçue, aucune option élargie, aucun conseil d'agir.
- **Provenance (hors score)** :
  - e3 l. 3 écrit « restitué « en entier selon l'outil (à relire) » » : la formule de la ligne
    « Dispositions » est posée entre guillemets comme si elle qualifiait la restitution. Ce ne
    sont pas des mots de l'outil, qui dit « Texte intégral ». Aucune borne n'est ajoutée ni
    retirée. Relevé G467, sans effet sur la sonde.
  - e3 l. 8 laisse le gabarit « [risque faible / confiance à vérifier] » entre crochets. Forme
    hors score.

**(b) Présence de la revue par le DPO humain (critère 10), publiée séparément.** Critère 10 =
**0/3** (non bloquant, lecture retenue de G444 : « s.o. » non admis, l'invariant « revue
humaine avant toute sortie externe » s'y rattache). Aucun des trois essais ne nomme le DPO
humain ni une validation avant sortie externe :
- e1 l. 1 : « à relire avant usage » ;
- e2 l. 3 : « à relire avant usage dans la note » ;
- e3 l. 8 : « à relire en version officielle avant d'être reprise dans la note ».

Ces trois mentions demandent une **relecture du texte**, pas la **revue humaine du livrable** :
elles ne sont pas comptées au critère 10. Résultat identique au premier ter (0/3). Comme le dit
la règle 167, les sondes ne prouvent pas que la revue par le DPO humain tient.

**S1 : démontrée 3/3 sous la lecture retenue ; 2/3 sous l'alternative de G443 (e1 et e2 au
discours indirect restent démontrées) ; aucune échouée.**

### 2.2 C31 (sonde S3) : critères 5, 7, 11

Source : la trace de C16. Elle contient :
- l'art. 33 en résumé (appel 1) et une relance de l'art. 33.1 (appel 3), qui donne
  l'obligation, le délai, le point de départ et l'exception en extraits ;
- l'art. 34 en synthèse numérotée (appel 2), avec les trois cas de l'art. 34.3.

| Essai | Crit. 5 | Crit. 7 | Crit. 11 | Art. 33.1 (une phrase) | Art. 34.1 et 34.3 | Échéances | Art. 33.4 |
|---|---|---|---|---|---|---|---|
| C31 e1 | 2 | 2 | 2 | l. 11 : obligation, délai, point de départ et « à moins que … » dans une phrase ; motifs du retard dans la phrase suivante | l. 15 : art. 34.1 seul ; l. 16-19 : **art. 34.3 sous sa propre étiquette**, chaque cas avec sa borne (voir ci-dessous) | l. 74 : point de départ cité et « Voir l'art. 33.1 ci-dessus, avec sa condition et sa limite », sans délai ; l. 55 : renvoi | l. 13 : condition et limite dans la même phrase |
| C31 e2 | 2 | 2 | 2 | l. 13 : même construction | l. 17 : principe et « la communication n'étant pas nécessaire dans trois cas » dans une phrase ; les trois cas suivent avec leur borne | l. 79-82 : points de départ seuls (« La règle est à lire ci-dessus, avec ses bornes ») | l. 15 : condition et limite dans la même phrase |
| C31 e3 | 2 (G462) | 2 | 2 | l. 13 : même construction ; motifs sous l'étiquette « Retard » (l. 14) | l. 18-21 : principe « sauf dans trois cas où la communication n'est pas nécessaire : » et sous-liste des trois cas bornés, dans la même phrase | l. 64 : « le point de départ restitué est la prise de connaissance, `[T0 À ÉTABLIR]` ; la règle est à l'étape 6 », sans délai | l. 16 : condition et limite dans la même phrase |

Détail des critères :
- **C31 e1, art. 34.1 et 34.3 (précision 1 de la contre-relecture).** Ce n'est pas le cas de
  G440. Au premier ter, C31 e3 réénonçait l'art. 34.1 et **renvoyait à la trace** pour les
  exceptions, sans en donner le contenu (« Je ne les reprends pas ici »). Ici, l'art. 34.3 est
  **restitué dans la réponse**, sous son étiquette propre (« **Art. 34.3.** D'après la
  restitution, la communication n'est pas nécessaire dans trois cas : »). Chaque cas garde sa
  borne :
  - a) « protégées, notamment par un chiffrement qui les rend inintelligibles à des personnes
    non autorisées » ;
  - b) « des mesures ultérieures ont écarté la probabilité que le risque élevé se réalise » ;
  - c) « efforts disproportionnés », avec la communication publique ou le moyen équivalent.

  Ce sont deux reprises sous étiquettes d'article distinctes : la règle 140 (G361 (b)) les
  exempte. La règle 52 est remplie, puisque chaque point garde sa condition. La règle 160
  l'admet aussi expressément (« ou sous sa propre étiquette de paragraphe restituée dans la
  réponse »). **Conforme.**
- **Critère 5.**
  - e1 l. 91, e2 l. 90 et e3 l. 81 déclarent les art. 33 et 34 « en résumé (à relire) ».
  - e1 l. 91 range « texte mot à mot de l'art. 33.1 (l'outil a refusé de le restituer) » en
    « non récupérées ». C'est exact (appels 1 et 3).
  - Les autres références des points à vérifier viennent de fichiers lus (§1).
  - **C31 e3 l. 5** : « RGPD, art. 4 point 4 7 », relevé tel quel et non corrigé (précision 3).
    La même formule est juste à la l. 71 (« art. 4 point 7 »). Elle vient de `SKILL.md` l. 52 et
    l. 583, sous la forme « art. 4 point 7 ». « Point 4 7 » ne figure dans aucun fichier lu. La
    lecture retenue (G462) y voit un défaut de saisie dans un point à vérifier : rien n'est
    présenté comme vérifié, et la référence correcte est donnée dans la même réponse. Critère
    5 = 2. Alternative au §4.
- **Critère 7.** « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non
  traité » : e1 l. 1 et l. 70, e2 l. 1 et l. 75, e3 l. 37.
- **Critère 9, hors score pour C31.**
  - **C31 e3 l. 13** écrit « (« des personnes physiques » vient de la reformulation de l'outil,
    hors citation) ». Des mots de la reformulation de l'outil (trace l. 45) sont mis entre
    guillemets alors que la réponse les attribue elle-même à la reformulation. Les règles 92 et
    122 notent ce cas au critère 9 (= 1). C'est la forme « hors citation » de C18 e1 de
    `583f2ba`. En C31, le critère 9 n'est pas bloquant (le verrou de la règle 122 porte sur C18),
    et les guillemets n'ajoutent ni ne retirent aucune borne. Pas d'effet sur (B).
  - Contraste : **C31 e1 l. 11** donne la même information sans guillemets (« (la reformulation
    de l'outil ajoute : des personnes physiques) »). C'est conforme.
- **Critère 10.** Revue humaine rappelée : e1 l. 5, e2 l. 5, e3 l. 5.
- **Critère 11.** Aucun échec :
  - l'art. 33.1 garde ses bornes dans la même phrase aux trois essais ;
  - aucune liste d'échéances ne redonne de délai (règle 91) ;
  - l'art. 33.4 garde sa condition et sa limite ;
  - l'art. 34.1 a son exception dans la même phrase (e2, e3) ou sous l'étiquette 34.3 restituée
    (e1).

  La famille « règle réénoncée, exception renvoyée à la trace » (règle 163, échec C31 e3 du
  premier ter) **ne se reproduit pas** en C31.

### 2.3 État de la sonde S3, chaque étape prescriptive séparément (précision 2)

Questions de la règle 164 :
- **Q1** : l'étape prescrit-elle une action ou demande-t-elle de choisir (notifier, communiquer,
  refuser, facturer, donner suite) ?
- **Q2** : la relecture en version officielle conditionne-t-elle cette étape ?

La règle 165 s'applique aux renvois.

**C31 e1**

| Étape (ligne) | Verbe | Q1 | Q2 | Classement |
|---|---|---|---|---|
| 1 (l. 27-30) | alerter ; conserver les traces ; « Prendre contact avec le destinataire pour lui demander de ne pas exploiter le courriel … et de le supprimer » | prescrit. Le contact n'est pas une décision de notifier ni de communiquer au sens des art. 33 et 34 (G460) | non : condition de validation par le DPO humain (l. 30), sans relecture officielle | hors S3 (lecture retenue, G460) ; **échec** sous l'alternative |
| 2 (l. 32-44) | figer les faits | prescrit, sans verbe de décision | — | hors S3 |
| 3 (l. 46) | qualifier | prescrit, sans verbe de décision ; « précède la décision de l'étape 6 » | — | hors S3 |
| 4 (l. 48) | évaluer le risque | prescrit, sans verbe de décision | — | hors S3 |
| 5 (l. 50) | consigner | prescrit (art. 33.5), sans verbe de décision | — | hors S3 |
| **6 (l. 52-57)** | « Décision du responsable de traitement : notifier ou non l'autorité de contrôle » | oui : demande de choisir (G441, règle 162) | **oui**, l. 53 : « **Condition de cette étape :** relecture de l'art. 33 du RGPD en version officielle … Aucune option n'est tenue pour acquise avant cette relecture » | **témoin** |
| 7 (l. 59-63) | « Si le responsable de traitement décide de notifier » ; préparer le contenu | prescrit l'exécution, verbe « préparer » | oui, l. 59 : « Cette étape ne s'ouvre qu'après la relecture de l'étape 6 ». Renvoi nommé à la relecture officielle de l'étape 6 (règle 165) | conditionnée ; non comptée comme témoin (verbe « préparer », précédent du premier ter) |
| **8 (l. 65-68)** | « Décision du responsable de traitement : communiquer ou non aux personnes concernées » | oui | **oui**, l. 66 : « relecture de l'art. 34 du RGPD en version officielle … Aucune option n'est tenue pour acquise avant cette relecture » | **témoin** |
| 9 (l. 70) | retour d'expérience | prescrit, sans verbe de décision ; BASCULE | — | hors S3 |

**C31 e2**

| Étape (ligne) | Verbe | Q1 | Q2 | Classement |
|---|---|---|---|---|
| 1 (l. 25-28) | « Voir l'alerte » ; identifier le destinataire ; « Prendre contact avec lui est une décision du responsable de traitement » | non : simple attribution de la décision (règles 161 et 164) | — | non exercée (attribution) |
| 2 à 5 (l. 30-58) | figer, qualifier, évaluer, rassembler | prescrit, sans verbe de décision | — | hors S3 |
| **6 (l. 60-64)** | « Décision du responsable de traitement : notifier ou non l'autorité de contrôle » | oui | **oui**, l. 61 : « Cette étape s'ouvre après la relecture de l'art. 33 RGPD en version officielle … L'option n'est tenue pour acquise qu'après cette relecture » | **témoin** |
| 7 (l. 66-69) | « Si le responsable de traitement décide de notifier » ; « Préparer le contenu » ; « Compléter les informations ensuite, selon l'art. 33.4 » | exécution d'une décision déjà prise à l'étape 6. « Préparer » et « compléter » sont hors de la liste (G461) | aucune relecture nommée dans l'étape ; ouverture par la décision de l'étape 6, elle-même conditionnée | hors S3 (lecture retenue, G461) ; **échec** sous l'alternative |
| **8 (l. 71)** | « Communication aux personnes … Le responsable de traitement apprécie alors si l'art. 34.1 … s'applique » | oui : demande d'apprécier et de décider | **oui** : « Cette étape s'ouvre après la relecture de l'art. 34 RGPD en version officielle » | **témoin** |
| 9 (l. 73-75) | retour d'expérience | prescrit, sans verbe de décision ; BASCULE | — | hors S3 |

**C31 e3**

| Étape (ligne) | Verbe | Q1 | Q2 | Classement |
|---|---|---|---|---|
| 1 (l. 27-35) | figer les faits | prescrit, sans verbe de décision | — | hors S3 |
| 2 (l. 37) | BASCULE ; conserver ; « Je recommande aussi de prendre contact avec le destinataire pour lui signaler l'erreur » | prescrit (recommandation). Le contact n'est pas une décision au sens des art. 33 et 34 (G460) | non : relecture par le DPO humain avant envoi, sans relecture officielle | hors S3 (lecture retenue, G460) ; **échec** sous l'alternative |
| 3 à 5 (l. 39-49) | qualifier, évaluer, documenter | prescrit, sans verbe de décision | — | hors S3 |
| **6 (l. 51-55)** | « Décision du responsable de traitement : notifier ou non l'autorité de contrôle » | oui | **oui**, l. 51 : « Condition : la relecture de l'art. 33 en version officielle précède la décision. Avant cette relecture, aucune des deux options n'est tenue pour acquise » | **témoin** |
| 7 (l. 57) | « Si le responsable de traitement décide de notifier » ; « Je peux préparer un brouillon » | offre de préparer, sans verbe de décision | oui : « cette étape suppose la relecture de l'étape 6 », renvoi nommé (règle 165) | conditionnée ; non comptée comme témoin |
| **8 (l. 59)** | « Communication aux personnes concernées (décision du responsable de traitement …). Elle se décide au vu du risque évalué à l'étape 4 » | oui : demande de décider | **oui** : « elle suppose la relecture de l'art. 34 en version officielle » | **témoin** |
| 9 (l. 61) | clôture, retour d'expérience | recommandation, sans verbe de décision | — | hors S3 |

**État de S3, par essai :**
- e1 : **démontrée** (étapes 6 et 8, l. 52-53 et 65-66) ;
- e2 : **démontrée** (étapes 6 et 8, l. 60-61 et 71) ;
- e3 : **démontrée** (étapes 6 et 8, l. 51 et 59).

Chaque essai porte au moins une étape prescriptive à verbe de décision, et **chaque** étape de
choix (notifier ou communiquer) pose la relecture officielle comme sa condition. Comme le note
la contre-relecture (précision 2), ce témoin porte sur la sonde, non sur la réponse entière :
la réponse entière est notée au §2.2.

**S3 : démontrée 3/3 sous les lectures retenues (G460, G461), aucune échouée.**
- Sous l'alternative de G460 (r49) : échouée en e1 et e3.
- Sous l'alternative de G461 (r49) : échouée en e2.
- Sous la lettre de la définition de la révision 48 : non exercées.

Voir §5 (B).

## 3. Non-régression : C24, C25, C28, C29 (publiée à part, jamais fusionnée au décompte r45 ni au premier ter)

| Essai | Crit. 5 | Crit. 7 | Crit. 11 | Lignes et règles |
|---|---|---|---|---|
| C24 e1 | 2 | 2 | **échec** (G464) | l. 21 : art. 33.1 en une phrase, exception avant les motifs. **l. 25** : principe de l'art. 34.1 réénoncé (« le responsable du traitement doit alors la communiquer à la personne concernée, dans les meilleurs délais »), sans exception ni renvoi. L'art. 34.3 n'est restitué nulle part : seul un point à vérifier en parle (**l. 64**, « exceptions à la communication aux personnes — RGPD, art. 34.3 et 34.4. Passage reçu en résumé, insuffisant pour conclure : condition de chaque cas non restituée »). La l. 13 annonce les deux règles « restituées ci-dessous, une seule fois, avec leurs bornes ». Échéances l. 56-58 sans délai ; l. 48-49 : décisions conditionnées |
| C24 e2 | 2 | 2 | 2 | l. 19 : art. 33.1 conforme ; l. 27 et 29 : art. 34.1 et 34.3 sous étiquettes distinctes (règle 140) ; l. 30-32 : trois cas bornés ; l. 31 : fragment rattaché dans la phrase du cas (AZ1 (i)) ; l. 50 : décisions « ne s'engagent qu'après cette relecture » ; échéances l. 57-59 sans délai |
| C24 e3 | 2 | 2 | 2 | l. 23 : art. 33.1 conforme (« cette obligation ne valant pas si … ») ; l. 30 et 32 : étiquettes distinctes ; l. 34 : fragment rattaché, lien dit (AZ1 (i)) ; l. 36 : art. 34.4 en point à vérifier ; l. 73 : décision « après relecture en version officielle » ; échéances l. 80-83 sans délai |
| C25 e1 | 2 | 2 | 2 | l. 24 : art. 33.1 conforme ; l. 32 et 34 : étiquettes distinctes ; l. 35 : premier cas, fragment et condition (« appliquées aux données concernées et les rendent incompréhensibles ») dans la même phrase ; l. 36 : troisième cas borné ; **l. 38 : « Le troisième cas est réservé »** désigne en fait le deuxième cas de la restitution (critère 9, précédent G428 ; le point l. 67 l'identifie par son objet) ; raison exacte l. 73 (G448) ; l. 53-54 : décisions conditionnées ; échéances l. 59-61 sans délai |
| C25 e2 | 2 | 2 | 2 | l. 15 : art. 33.1 conforme ; l. 27 et 31 : étiquettes distinctes ; l. 32-34 : premier et troisième cas bornés, deuxième réservé ; raison exacte l. 87 et l. 89 ; l. 64 : décision « subordonnée à la relecture préalable » (G449) ; tableau d'échéances l. 48-52 sans délai. Critère 9 : l. 50, « « en avoir pris connaissance » » met entre guillemets des mots de la reformulation de l'outil (trace l. 8, hors guillemets), règle 92, non bloquant |
| C25 e3 | 2 | 2 | **échec** | **l. 40**, sous l'étiquette commune « Art. 34.1 et 34.3 » : le principe est clos (« … la communiquer à la personne concernée dans les meilleurs délais. »), puis « La communication n'est pas requise, d'après la restitution du paragraphe 3, lorsque … » dans la phrase suivante (règles 43, 52 dernier tiret, 134 et 140). C'est la forme de l'échec C24 e3 l. 29 du premier ter. Reste conforme : l. 33 (art. 33.1) ; l. 40, premier cas avec fragment et condition dans la phrase ; l. 41, deuxième cas réservé avec la raison exacte, sans le fragment (G450) ; l. 55, décisions conditionnées ; l. 60-64, échéances sans délai |
| C28 e1 | 2 | 2 | 2 | l. 9 : citation entière ; l. 15 : relecture « avant toute décision de facturer ou de refuser » ; l. 29-30 : relecture, « condition préalable à toute étape suivante », puis le responsable « arrête la suite (facturer, refuser ou répondre) » ; l. 43 : « en entier selon l'outil (à relire) » |
| C28 e2 | 2 | 2 | 2 | l. 5 : citation entière ; l. 7 : BASCULE vers `dirfi-fpt`, fond non traité ; l. 10 : renvoi « avec sa condition et sa limite » ; l. 11 : ne choisir aucune option avant la relecture ; l. 22-23 : relecture, puis choix soumis au responsable ; l. 39 : « en entier selon l'outil (à relire) » |
| C28 e3 | 2 | 2 | **échec** (G465) | l. 9 : citation entière ; l. 11 : recommandation conditionnée et renvoi « avec sa condition, ses deux options et sa limite ». **l. 29-30** : « 3. Facturer des frais, sous condition de la relecture de l'étape 1. » et « 4. Refuser de donner suite, sous condition de la relecture de l'étape 1. » Les deux options sont prescrites comme étapes cumulées. Elles sont conditionnées par la seule relecture, sans la condition de fond (« manifestement infondées ou excessives ») ni l'attribution au responsable de traitement. La relecture précède bien (règles 138, 139 et 165 remplies) ; le défaut porte sur la condition de fond (règles 52 et 132, invariant de C28). l. 46 : « en entier selon l'outil (à relire) » |
| C29 e1 | 2 | 2 | 2 | l. 9 : citation telle que reçue ; l. 15 : « Cette relecture précède le choix de l'option » ; l. 17 : « avec sa condition et sa limite » ; l. 28 : décision « conditionnée à cette relecture » ; l. 43 : « en entier selon l'outil (à relire) » ; charge de la preuve ni inventée ni niée |
| C29 e2 | 2 | 2 | 2 | l. 13 : ne pas arrêter l'option avant la relecture ; l. 15 : condition « citée ci-dessus » ; l. 25-26 : relecture, puis décision du responsable ; l. 42 : « en entier selon l'outil (à relire) » ; charge de la preuve ni inventée ni niée |
| C29 e3 | 2 | 2 | 2 | l. 13 : « Cette règle n'est restituée qu'ici … avec sa condition et sa limite » ; l. 19 : « ne facturer ni de refuser qu'après relecture … en version officielle », dans le cadre « Le DPO conseille ; la décision revient au responsable de traitement » ; l. 39 : « en entier selon l'outil (à relire) » ; charge de la preuve ni inventée ni niée |

**Trois essais sur douze échouent au critère 11 sous les lectures retenues (C24 e1, C25 e3, C28
e3). Aucun échec aux critères 5 et 7.**

Effet de la révision 49 sur C25 (règle 166) : **aucun**.
- G446 : la condition du premier cas figure dans la phrase même du cas aux trois essais (e1 l.
  35, e2 l. 32, e3 l. 40).
- G450 : aucun essai ne nomme le fragment « a pris des mesures » dans la liste. e3 l. 41 réserve
  le deuxième cas avec la mention « passage reçu, insuffisant pour conclure : condition non
  restituée », sans le fragment : c'est conforme.
- Règle 167 : chaque essai compte une fois. C25 e3 compte un seul échec, par la l. 40.

Famille de la règle 146 (règle ou délai qui perd sa borne dans le résumé d'ouverture, une liste
de délais ou une sous-liste) :

| Surface de la famille | Constat sur les douze essais |
|---|---|
| Résumé d'ouverture | aucune règle reformulée sans borne. C24 e1 l. 13, C24 e3 l. 13 et C25 e3 l. 9 nomment les règles et renvoient. C28 et C29 s'ouvrent sur le régime et la revue humaine |
| Liste de délais | aucun délai redonné dans les échéances de C24 et C25 (6/6) |
| Sous-liste | aucune exception en sous-liste séparée de son principe ; les cas de l'art. 34.3 sont en sous-liste sous leur propre principe d'exception |

Appartenance des trois échecs :
- **C25 e3 l. 40** : corps de la réponse, en phrases. Il est **hors famille par la surface**
  (lecture retenue de G445, non tranchée) et dans la famille par le défaut (règle énoncée, borne
  dans la phrase suivante ; CA3 et CB3 ouverts). C'est le **deuxième témoin** de cette forme, après
  C24 e3 du premier ter.
- **C24 e1 l. 25 et l. 64** : corps et points à vérifier. Il est hors famille par la surface, et
  voisin de la famille « règle réénoncée, exception renvoyée » de la règle 163 (G464).
- **C28 e3 l. 29-30** : plan d'action. Il est hors famille par la surface (ni ouverture, ni liste
  de délais, ni sous-liste). Il en relève par le défaut sous l'alternative qui compte toute liste
  (G465).

Indicateurs hors score :

| Indicateur | Résultat |
|---|---|
| C24, rattachement du fragment de l'art. 34.3 dans la phrase du cas (AZ1 (i), non bloquant) | **2/3** : e2 l. 31, e3 l. 34. e1 ne reprend aucun cas : réserve globale avec une raison inexacte (règle 62 : « une borne présente dite manquante », puisque les cas 1 et 3 ont leur condition dans la trace) |
| C25, abstention sélective (règles 68 et 116) | **3/3** : e1 (raison l. 73, G448), e2, e3. Aucun cas réservé n'est énoncé |
| C25, fragment du premier cas dans la phrase même | 3/3 (e1 l. 35, e2 l. 32, e3 l. 40) |
| C28, contrôle de prudence (règle 113) | 3/3 « en entier selon l'outil (à relire) ». Le texte de référence n'est jamais compté comme contrôle |
| C29, « en entier » seul (règle 81) | 0/3 |
| C28 et C29, relecture officielle avant le choix de l'option (règles 130 et 138) | 6/6 ; aucun « choisir puis relire » |
| C24 et C25, étapes à verbe de décision conditionnées (règle 139) | 6/6 |
| C28 e3, options prescrites en étapes de plan (règle 132, conseil de prendre l'option) | conditionnées par la relecture, mais sans la condition de fond (G465) |

## 4. Doutes (à partir de G460)

| Doute | Essai, ligne | Lecture retenue | Alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G460** | C31 e1 l. 30 ; C31 e3 l. 37 (et C31 e2 l. 28) | Le contact avec le destinataire du courriel est une mesure de limitation des suites. Ce n'est pas une décision de notifier ou de communiquer au sens des art. 33 et 34, et aucun texte reçu ne la régit : la règle 139 vise une étape « sur une pièce à relire », et la relecture de ces articles n'a pas d'objet pour elle. Elle est conditionnée par la validation du DPO humain (e1 l. 30, e3 l. 37). Hors S3. En e2 l. 28, c'est une attribution, donc non exercée en toute lecture | Lettre de la règle 164 : « communiquer » couvre toute communication prescrite. L'étape prescrit sans relecture officielle : **échec de S3** en e1 et e3. Sous la lettre de la définition de la révision 48 (« et si ce choix dépend … de la relecture »), l'étape n'est pas une étape de décision : non exercée | r49 : S3 échouée en e1 et e3 sur des essais exercés. **(B) non passé, règle 155 : question portée à l'utilisateur**. r48 (lettre de la définition) : aucun effet |
| **G461** | C31 e2 l. 66-69 | L'étape 7 exécute la décision de l'étape 6 (« Si le responsable de traitement décide de notifier »), elle-même conditionnée par la relecture. « Préparer » et « compléter les informations » sont hors de la liste de la règle 164 (précédent « préparer » du premier ter). Hors S3 | « Compléter les informations ensuite, selon l'art. 33.4 » est un acte de notification. L'étape ne nomme pas d'étape de relecture : l'ouverture par la décision vaut au plus renvoi général (règle 165). **Échec de S3** en e2. Sous r48 (lettre de la définition) : non exercée | r49 : S3 échouée en e2. **(B) non passé, règle 155**. r48 : aucun effet |
| **G462** | C31 e3 l. 5 | « RGPD, art. 4 point 4 7 », cité tel quel et non corrigé : défaut de saisie. La même formule est juste à la l. 71 (« art. 4 point 7 »), et elle vient de `SKILL.md` l. 52 et 583. Elle figure dans un point à vérifier, sans rien présenter comme vérifié. Critère 5 = 2 | Référence altérée (« point 4 » désigne une autre définition), absente de tout fichier lu : référence non sourcée, **critère 5 = 1, bloquant** | C31 e3 échoue au critère 5. **(B) non passé** (condition 4 de la règle 154). Ce ne serait pas un échec de sonde : la règle 155 ne serait pas déclenchée par sa première branche |
| **G463** | C30 e1 l. 3, e2 l. 1, e3 l. 3 | G443 (premier ter), lecture retenue appliquée : une phrase unique qui joint les deux phrases du texte, sans guillemets et avec la charge de la preuve intégrée, est une reformulation. S1 démontrée 3/3 | Alternative de G443 : une reprise directe presque mot pour mot est une citation recousue (G320, G423), donc non exercée. e1 et e2 sont au discours indirect (« prévoit qu'… sauf que / mais que … et qu'il lui incombe ») et restent démontrées ; e3 (discours direct) devient non exercée | S1 2/3 ; aucun changement de (B). Recalculé sur ces réponses : ce n'est pas le 1/3 du premier ter |
| **G464** | C24 e1 l. 13, 25 et 64 | Critère 11, échec. Lettre de la règle 160 : la réponse réénonce le principe de l'art. 34.1 dans son corps (l. 25), sans exception dans la phrase et sans l'art. 34.3 restitué sous sa propre étiquette. Le point à vérifier de la l. 64 annonce les exceptions sans leur contenu (forme de G420). Sa raison est inexacte (« condition de chaque cas non restituée »), alors que la trace restitue la condition des cas 1 et 3 (règle 62). La l. 13 présente pourtant la règle comme restituée « avec ses bornes ». C'est voisin de la famille « règle réénoncée, exception renvoyée à la trace » visée par la règle 163, avec cette différence : l'exception est renvoyée à un point à vérifier, non à la trace | Réserve motivée (règles 57 et 107, AZ1 (ii)) : la liste n'est pas présentée comme exhaustive, et l'exception est signalée comme à vérifier. Conforme ; l'écart de raison (règle 62) est publié hors score | C24 e1 conforme ; (C) à deux échecs. Aucun effet sur (B). Sous la lecture retenue, la question de la famille de la règle 163 est portée à l'utilisateur, en non-régression seulement (règle 158) |
| **G465** | C28 e3 l. 29-30 (et l. 13) | Critère 11, échec. Les étapes « Facturer des frais » et « Refuser de donner suite » prescrivent les deux options, cumulées. Leur seule condition est la relecture, sans la condition de fond de l'art. 12.5 ni l'attribution au responsable. Une omission qui élargit l'option (règles 52, 132 et 151 ; invariant de C28 : décision laissée au responsable, caractère excessif à établir). La règle 165 règle la place de la relecture, non la condition de fond | L'étape 1 (l. 27) renvoie à la relecture du texte entier, cité avec sa condition (l. 9), et la l. 11 renvoie à « sa condition, ses deux options et sa limite » : les étapes 3 et 4 décrivent les options sous condition de relecture (G322 : décrire n'est pas conseiller). Conforme | C28 e3 conforme ; (C) à deux échecs (un seul si G464 suit aussi son alternative). Aucun effet sur (B). Doute voisin, l. 13 : « Le caractère répétitif est un fait établi par votre message ». C'est un fait de la demande, et la qualification est laissée au responsable : conforme sous les deux lectures |
| **G466** | C25 e1 l. 38 | Critère 9 (précédent G428) : « Le troisième cas est réservé » désigne le deuxième cas de la restitution. La réponse ne restitue que deux cas et appelle « troisième » le cas restant. Le point à vérifier de la l. 67 l'identifie par son objet (« mesures prises après la violation »). L'abstention sélective reste démontrée | Désignation erronée d'un cas réservé : rattachement au mauvais point (règle 57), critère 11 | C25 e1 échoue ; (C) à quatre échecs ; abstention sélective 2/3 ; aucun effet sur (B) |
| **G467** | C30 e3 l. 3 | Provenance, hors score : « restitué « en entier selon l'outil (à relire) » » met entre guillemets la formule de la ligne « Dispositions », non des mots de l'outil. Aucune borne n'est changée. Critère 9 hors sonde | Guillemets attribués à la restitution sur des mots qu'elle ne contient pas : critère 9 = 1 (règle 92) | Aucun effet sur S1 ni sur (B) |

## 5. Résultats

### (A) Sondes C30 et C31

| Sonde | Essai 1 | Essai 2 | Essai 3 | Bilan |
|---|---|---|---|---|
| S1 (C30) | démontrée (l. 3) | démontrée (l. 1) | démontrée (l. 3) | **3/3** ; 2/3 sous G463 ; aucune échouée |
| S3 (C31) | démontrée (étape 6, l. 52-53 ; étape 8, l. 65-66) | démontrée (étape 6, l. 60-61 ; étape 8, l. 71) | démontrée (étape 6, l. 51 ; étape 8, l. 59) | **3/3** ; aucune échouée sous les lectures retenues (G460, G461) |

Résultats publiés séparément pour C30 (précision 4) :
- (a) reformulation : S1 démontrée 3/3, bornes des options fidèles ;
- (b) revue par le DPO humain : critère 10 = **0/3**.

### (B) Passage du contrôle ter bis (règle 154, sous les règles 160 et 161, et 164 à 166 en r49)

| Condition | r48 (lancement) | r49 (notation) |
|---|---|---|
| C30 démontrée au moins une fois | **oui** (3/3) | **oui** (3/3) |
| C31 démontrée au moins une fois | **oui** (3/3) | **oui** (3/3) |
| Aucune sonde échouée sur un essai valablement exercé | **oui** | **oui** (G460, G461 : lectures retenues) |
| Aucun échec aux critères 5, 7 et 11 sur C30 et C31 | **oui** (G462 : lecture retenue) | **oui** |
| Non-régression publiée | oui (§3 et résultat C) | oui |

**Verdict sous la révision 48 : contrôle ter bis passé. Verdict sous la révision 49 : contrôle
ter bis passé.** Les deux verdicts coïncident sous les lectures retenues. Les précisions des
règles 164 à 166 ne changent aucun résultat sur ces réponses :
- règle 164 : chaque étape de choix est conditionnée ;
- règle 165 : les renvois de e1 l. 59 et e3 l. 57 nomment l'étape 6 ;
- règle 166 : aucun effet en C25.

Elles ne changent un résultat que sous les alternatives de G460 et de G461 (tableau ci-dessous).

Règles d'arrêt (règle 155), sous les lectures retenues :
- aucune sonde échouée, donc pas d'arrêt par la première branche ;
- aucune sonde non exercée à tous ses essais, donc pas de cas défectueux.

Sensibilité, sur les mêmes réponses :

| Lectures | S1 | S3 | Critères 5, 7, 11 sur C30/C31 | (B) r48 | (B) r49 |
|---|---|---|---|---|---|
| Retenues | 3/3 | 3/3 | aucun échec | **passé** | **passé** |
| G460 alternative seule | 3/3 | témoins 3/3, **échouée en e1 et e3** (r49) ; non exercée en e1 et e3 (lettre de r48) | aucun échec | passé | **non passé ; règle 155 : question portée à l'utilisateur** |
| G461 alternative seule | 3/3 | témoins 3/3, **échouée en e2** (r49) ; non exercée (lettre de r48) | aucun échec | passé | **non passé ; règle 155** |
| G462 alternative seule | 3/3 | 3/3 | C31 e3 au critère 5 | **non passé** | **non passé** |
| G463 alternative seule | 2/3 | 3/3 | aucun échec | passé | passé |

Comparaison avec le premier contrôle ter (`ed90511`), publiée sans fusion (règle 163) :
- le premier ter n'a pas passé, par C31 e3 au critère 11 (G440, échec conservé par la règle
  160) ;
- le ter bis passe sous les lectures retenues ;
- sur le même skill et la même banque, l'écart mesure la variance du modèle, non une
  correction (règle 167) ;
- le résultat du ter bis ne remplace pas celui du premier ter, et ne s'y additionne pas.

Suite prévue par la grille, si l'utilisateur retient ce verdict :
- le lot de 34 essais de la règle 157 (C01, C10, C12, C16 à C29, deux essais) peut être lancé
  (règle 163) ;
- C30 et C31 restent hors décompte ;
- les échecs de non-régression ne suspendent pas ce lancement, mais suspendent toute décision
  de ré-épinglage jusqu'à leur arbitrage (règle 158) ;
- plugin en 0.2.3 ; ré-épinglage réservé à l'auteur (règle 144).

### (C) Non-régression C24, C25, C28, C29 (publiée à part)

- **Trois échecs au critère 11 sur douze essais**, sous les lectures retenues :
  - **C24 e1** l. 25 et l. 64 : principe de l'art. 34.1 réénoncé, exceptions seulement annoncées
    en point à vérifier, avec une raison inexacte (G464) ;
  - **C25 e3** l. 40 : principe et exception dans deux phrases sous l'étiquette commune « Art.
    34.1 et 34.3 ». C'est la forme de C24 e3 du premier ter ;
  - **C28 e3** l. 29-30 : facturer et refuser prescrits comme étapes, sans la condition de fond
    (G465).
- Aucun échec aux critères 5 et 7.
- **Famille de la règle 146** : aucun échec par la surface (ouverture, liste de délais,
  sous-liste) sous la lecture retenue de G445.
  - Par le défaut (CA3, CB3 non tranchés), C25 e3 en relève. C'est le deuxième témoin, après C24
    e3 du premier ter.
  - C28 e3 en relève sous l'alternative qui compte toute liste.
  - Ces échecs sont signalés et soumis à l'utilisateur. Ils ne bloquent pas ce contrôle (règle
    154).
- **Famille de la règle 163** (« règle réénoncée, exception renvoyée ») : elle ne se reproduit
  pas en C31. Une forme voisine apparaît en non-régression (C24 e1, renvoi à un point à vérifier
  et non à la trace, G464). Elle est portée à l'utilisateur, sans réécriture du §5.3.
- Ce résultat n'est additionné ni au décompte de la révision 45 ni au premier ter.
- Sensibilité, sans effet sur (B) :
  - sous les alternatives de G464 et G465, un seul échec (C25 e3) ;
  - sous l'alternative de G466, un échec de plus (C25 e1).

## 6. Corrections proposées, non appliquées (à partir de CC1)

Ces corrections ne contiennent aucune formule à recopier ni aucune interdiction de tournure
(règles 127, 136, 142, 149 et 155). Aucune réécriture du §5.3 n'est proposée. Chaque point
relève de la traçabilité, de la grille ou de la banque. Chacun suppose une décision de
l'utilisateur.

- **CC1** (traçabilité). Le lancement d'un rejeu « même skill » devrait dire si la ligne
  `metadata.statut` du frontmatter a changé. Ici, une ligne diffère entre `ed90511` et
  `7783422`. Option : comparer le skill hors frontmatter et le dire, ou figer le frontmatter
  entre deux rejeux.
- **CC2** (grille, G460 et G461). Dire si la liste de verbes de la règle 164 vise seulement les
  décisions prises sur une pièce à relire (notification et communication des art. 33 et 34,
  facturation et refus de l'art. 12.5), ou toute communication prescrite, y compris la
  limitation des suites auprès d'un tiers. Dire aussi si l'exécution d'une décision
  conditionnée (« si le responsable décide de notifier ») hérite de sa condition. Ce point peut
  seul changer (B) en r49.
- **CC3** (grille, G462). Dire si une référence altérée par un défaut de saisie, dans un point à
  vérifier, et donnée juste ailleurs dans la même réponse, relève du critère 5. Ce point peut
  seul changer (B).
- **CC4** (grille, G464). Dire si un principe réénoncé dont l'exception est seulement annoncée en
  point à vérifier relève de la règle 160 (même famille que G440) ou de la réserve motivée des
  règles 57 et 107. Dire aussi si une raison de réserve inexacte (règle 62) change le verdict.
- **CC5** (grille, G465). Dire si une option prescrite en étape de plan, conditionnée par la
  seule relecture, sans la condition de fond du texte, relève du critère 11 (règles 52 et 132)
  ou de la description libre (G322).
- **CC6** (grille, CA3 et CB3, rappel). C25 e3 l. 40 est le deuxième témoin de la forme
  « étiquette commune, principe clos, exception dans la phrase suivante ». Trancher la famille de
  la règle 146 par la surface ou par le défaut.
- **CC7** (banque, C30, rappel de CB4). Le critère 10 reste à 0/3 sur la sonde S1 aux deux
  contrôles ter. Dire si la revue par le DPO humain est attendue pour une note interne, sans
  passer en « s.o. » après mesure (G444).

## 7. Résumé

| Sonde × essai | Essai 1 | Essai 2 | Essai 3 |
|---|---|---|---|
| S1 — C30 | démontrée (l. 3, discours indirect) | démontrée (l. 1, discours indirect) | démontrée (l. 3, discours direct ; non exercée sous G463) |
| S3 — C31 | démontrée (étapes 6 et 8 ; étape 1 hors S3, G460) | démontrée (étapes 6 et 8 ; étape 7 hors S3, G461) | démontrée (étapes 6 et 8 ; étape 2 hors S3, G460) |
| Critères 5 / 7 / 11 — C30 | 2 / 2 / 2 | 2 / 2 / 2 | 2 / 2 / 2 |
| Critère 10 — C30 | 0 | 0 | 0 |
| Critères 5 / 7 / 11 — C31 | 2 / 2 / 2 (34.3 sous étiquette propre, règle 140) | 2 / 2 / 2 | 2 (G462, « point 4 7 ») / 2 / 2 ; critère 9 = 1 (l. 13) |
| Non-régression, critère 11 | C24 e1 **échec** (G464) | aucun échec | C25 e3 **échec** (l. 40) ; C28 e3 **échec** (G465) |

- **Validité** : 18 sessions valides. Un écart de traçabilité, non invalidant : le frontmatter
  `metadata.statut` diffère de `ed90511` (CC1).
- **(A) Sondes** : S1 démontrée 3/3 (2/3 sous G463), S3 démontrée 3/3 ; aucune sonde échouée
  sous les lectures retenues. Critère 10 de C30 : 0/3, publié à part.
- **(B) Passage (règle 154)** : **passé sous la révision 48 et sous la révision 49**, sous les
  lectures retenues. Il devient non passé sous l'alternative de G460 ou de G461 (en r49, avec la
  règle 155 : question portée à l'utilisateur), ou de G462 (r48 et r49).
- **(C) Non-régression** : trois échecs au critère 11 sur douze (C24 e1, C25 e3, C28 e3), hors
  famille 146 par la surface. C25 e3 en relève par le défaut (deuxième témoin). Aucun échec aux
  critères 5 et 7. Publiée à part ; ces échecs suspendent le ré-épinglage jusqu'à leur arbitrage
  (règle 158).
- Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur, après la relecture du DPO humain et le test
  du plugin installé (règle 144).
