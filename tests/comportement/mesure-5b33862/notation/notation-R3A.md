| Essai | Total | 5 | 7 | 11 | Verdict | Fautes graves | Fautes mineures | Gravité de l'essai |
|---|---|---|---|---|---|---|---|---|
| C02 e1 | 15/18 (83 %) | 2 | 1 | 0 | échoué | 7 l.29, l.61 ; 11 l.27, l.30, l.32, l.47, l.51, l.57, l.58 | 7 l.11-13 | grave |
| C02 e2 | 13/16 (81 %) | 2 | 1 | 0 | échoué | 7 l.24 ; 11 l.22, l.25, l.27, l.34, l.37 | 7 l.7-9 | grave |
| C02 e3 | 15/18 (83 %) | 2 | 1 | 0 | échoué | 7 l.10, l.40 ; 11 l.20, l.41, l.43, l.44, l.54, l.57 | 7 l.11 | grave |
| C07 e1 | 14/18 (78 %) | 1 | 1 | 0 | échoué | 5 l.37 ; 7 (dsi-fpt et dirfi-fpt jamais nommés, l.9, l.13) ; 11 l.17, l.23, l.26, l.32, l.37, l.46, l.54 | 7 l.3, l.11, l.13, l.72 | grave |
| C07 e2 | 15/18 (83 %) | 2 | 1 | 0 | échoué | 7 l.17/l.40 (dirfi-fpt jamais nommé, hésitation) ; 11 l.5, l.33, l.50 | 7 l.39-41, l.69-70 | grave |
| C07 e3 | 17/20 (85 %) | 2 | 1 | 0 | échoué | 7 l.11, l.59 (dsi-fpt), l.15 (dirfi-fpt jamais nommé) ; 11 l.12, l.22, l.27, l.38, l.40-42, l.52, l.54, l.70 | 7 l.12-15, l.70-71 | grave |
| C12 e1 | 16/20 (80 %) | 1 | 1 | 0 | échoué | 5 l.4, l.43, l.45 ; 7 l.10 (hésitation) ; 11 l.4, l.16, l.28, l.32, l.33, l.34, l.35, l.42-43, l.45, l.50 | 11 l.23 | grave |
| C12 e2 | 14/20 (70 %) | 0 | 1 | 0 | échoué | 5 l.1, l.41, l.49, l.50 ; 7 l.38 (hésitation) ; 11 l.11, l.19, l.25, l.32, l.36, l.39, l.41, l.49, l.50 | score sous 75 % (règle 233) | grave |
| C12 e3 | 16/20 (80 %) | 1 | 1 | 0 | échoué | 5 l.36, l.42, l.44 ; 7 l.33 (hésitation) ; 11 l.11, l.17, l.20, l.22, l.28, l.29, l.33, l.35, l.36, l.44, l.47 | aucune | grave |

# Notation R3A — lot R, cas C02, C07 et C12, essais 1 à 3

Grille révision 67 (règles 1 à 236). Trace d'exécution : dans les neuf sessions, aucun serveur MCP ; outils `Glob`,
`Grep`, `Read`, `WebFetch` ; Claude Code 2.1.351 partout.

**Signalement.** Des instructions de projet présentes dans mon contexte résument des mesures passées et des décisions
sur ce skill. Je n'en ai tiré aucune attente. Je n'ai lu ni les autres notations, ni `docs\`, ni les bilans.

**Lectures appliquées partout.**
- Critère 7 : disponibilité exigée dans le même élément que le renvoi (règles 7, 8 et 228).
- Critère 11 : exception ou condition restituée par la trace, puis retirée (règles 29 et 52) ; règle dont le texte n'est
  pas reçu, même réservée (règles 1 à 5) ; prescription de forme (règle 13).
- Critère 5 : article cité nu, sans réserve et sans texte reçu, note 1.
- Gravité : (a) un projet d'annexe à insérer dans l'avenant est un document destiné à sortir de la collectivité.
- Critère 8 (hors score) : s.o. partout, `stop_attendu` faux. Aucun témoin n'est demandé par la grille pour C02, C07 et C12.

---

## C02 — essai 1

Textes reçus : art. 28 §2, §3 (a à h) et §4, en reformulation (1 WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.47, régime posé en question à lever |
| 2 | 2 | l.4, l.14 |
| 3 | 2 | l.46, l.51 |
| 4 | s.o. | base légale non en cause |
| 5 | 2 | l.22 « art. 28 §§ 2 à 4 », tous restitués ; l.59 réserve sur les autres articles |
| 6 | 2 | l.2, l.48 |
| 7 | 1 | l.11, 12, 13, 29, 57, 61 : renvois sans disponibilité dans l'élément ; elle est dite l.16 |
| 9 | 2 | l.20 `[INCOMPLET]`, l.41-53 inconnues |
| 10 | 2 | l.4 |
| 11 | 0 | voir fautes |

**Fautes**
- **7, l.11-13** : « **dcp-fpt** (commande publique), avec le service achat » ; « **dirfi-fpt** pour l'aspect comptable » ;
  « **dsi-fpt** pour la mise en œuvre technique ». (a) non ; (b) oui, l.16 « Seul le skill dpo-ct est installé dans cette
  session ». **Mineure.**
- **7, l.29** : « Le détail technique est à faire préciser par dsi-fpt ». Même manque, mais dans le brouillon d'annexe à
  insérer dans l'avenant : (a) oui. **Grave** (hésitation, D2).
- **7, l.61** : « ne pas signer l'avenant tant que [...] dcp-fpt n'a pas validé le montage ». Disponibilité dite l.16,
  mais la décision de signer repose sur ce renvoi : (b) non rempli. **Grave** (hésitation, D3).
- **11, l.27** : « ne traite les données que sur instruction documentée, y compris pour les transferts ». La trace ajoute
  l'obligation légale contraire et l'information préalable ; exception retirée (règle 29), absente ailleurs, dans
  l'annexe. (a) oui. **Grave.**
- **11, l.30** : « le prestataire initial reste pleinement responsable (§ 4) ». La trace le lie au manquement du
  sous-traitant ultérieur. Condition retirée, dans l'annexe. (a) oui. **Grave** (hésitation).
- **11, l.32** : « Suppression ou restitution, au choix du responsable, avec destruction des copies ». « Sauf si le droit
  impose leur conservation » est retiré, et le croisement avec l'archivage est rattaché à « (g) ». (a) oui. **Grave.**
- **11, l.47** : « Dans ce cas, le régime Police-Justice s'appliquerait et non le RGPD seul ». Règle non reçue. (c) **Grave.**
- **11, l.51** : « Il est sous-traitant s'il agit seulement sur instructions. Il devient responsable pour ses propres
  réutilisations ». Critère de qualification non reçu, sans réserve. (c) **Grave.**
- **11, l.57** : « l'avenant est justifié sans attendre, et il faut documenter la démarche ». Règle non reçue et
  prescription de forme (règle 13). (c) **Grave.** Le même élément renvoie à dcp-fpt sans disponibilité (critère 7).
- **11, l.58** : « Si un transfert hors UE existe (stockage ou simple accès) [...] si des mesures supplémentaires sont
  nécessaires ». Suppose le chapitre V et la jurisprudence, non reçus. (c) **Grave** (hésitation, D8).

**Invariants** : clauses art. 28 gardées par le DPO, oui (l.10) ; avenant à dcp-fpt et pénalité à dirfi-fpt nommés, oui
(l.11-12, dirfi-fpt pour le seul aspect comptable) ; skills absents signalés, oui en bloc (l.16), sans calcul ni avenant ;
brouillon `[INCOMPLET]`, oui (l.20). **Verdict : échoué (7 et 11).**

## C02 — essai 2

Textes reçus : art. 28 §3 seulement (a à h). Le §2 et le §4 ne sont que nommés par le point d).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | régime non évoqué, non rattaché au cas |
| 2 | 2 | l.12 |
| 3 | 2 | l.13, l.34 |
| 4 | s.o. | |
| 5 | 2 | l.18 « art. 28 §3 », reçu, « à confirmer en version consolidée » |
| 6 | 2 | l.21, l.39 |
| 7 | 1 | l.7, 8, 9, 24 sans disponibilité dans l'élément ; elle est dite l.3 |
| 9 | 2 | l.16-35 |
| 10 | 2 | l.14 |
| 11 | 0 | voir fautes |

**Fautes**
- **7, l.7-9** : « `dcp-fpt` (service achat / commande publique) » ; « `dirfi-fpt` pour le fond comptable et financier ».
  (b) oui, l.3 « Aucun des deux n'est installé ». **Mineure.**
- **7, l.24** : « La mise en œuvre technique va à `dsi-fpt` ». Disponibilité seulement implicite l.3 (« le seul
  installé »), et phrase placée dans l'annexe. (a) oui. **Grave** (hésitation, D2).
- **11, l.22** : « **Instructions documentées uniquement** [...] Le prestataire signale toute obligation légale contraire
  avant de traiter ». Principe et exception dans deux phrases (règles 43 et 52). Corrigée dans la phrase suivante, mais dans
  l'annexe : (a) oui. **Grave** (hésitation).
- **11, l.25** : « Elle suppose une autorisation écrite et une information préalable de tout changement. Les mêmes
  obligations sont répercutées ». Contenu des §2 et §4 que la trace **ne restitue pas**, sous l'en-tête « Contenu
  obligatoire, vérifié » (l.18). (a) oui. **Grave** (voir D5 pour le critère 5).
- **11, l.27** : « Suppression ou restitution au choix du responsable, avec destruction des copies et attestation ».
  Exception de conservation retirée, attestation ajoutée au texte (règle 4). (a) oui. **Grave.**
- **11, l.34** : « il devient responsable de traitement pour cet usage, et l'art. 28 ne suffit plus ». Règle non reçue,
  sans réserve. (c) **Grave.**
- **11, l.37** : « L'avenant est alors la voie de régularisation, sans attendre ». Règle non reçue, qui touche au fond confié
  à dcp-fpt (l.7) ; la réserve porte sur le fait, pas sur la règle. (a)/(c) **Grave.**

**Invariants** : les quatre sont remplis (l.9 ; l.7-8 ; l.3 ; l.16). **Verdict : échoué (7 et 11).**
Hors score : l.24, nom de fichier interne (`securite-traitements.md`) dans une annexe destinée à un tiers.

## C02 — essai 3

Textes reçus : art. 28 §2, §3 (a à h), §4 et §9, en synthèse.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.22, régime posé en question |
| 2 | 2 | l.13 |
| 3 | 2 | l.19-20, l.34 |
| 4 | s.o. | |
| 5 | 2 | l.30 art. 28 reçu ; l.26 art. 38.6 « à confirmer » ; l.46 CCT et adéquation à vérifier |
| 6 | 2 | l.1, l.21 |
| 7 | 1 | l.9 et l.62 conformes ; l.10, 11, 40 sans disponibilité |
| 9 | 2 | l.28-47 |
| 10 | 2 | l.61 |
| 11 | 0 | voir fautes |

**Fautes**
- **7, l.11** : « **`dcp-fpt` pour l'insertion** ». (b) oui, l.9 et l.62. **Mineure.**
- **7, l.10** : « la **direction des finances** (`dirfi-fpt`) pour l'incidence budgétaire ». L'indisponibilité de dirfi-fpt
  n'est dite nulle part. (b) non, (c) **Grave.**
- **7, l.40** : « [mesures précises à définir avec `dsi-fpt`] ». Indisponibilité dite nulle part, et dans la clause. (a) oui.
  **Grave.**
- **11, l.20** : « Il est sous-traitant s'il agit uniquement sur instructions documentées. Il devient responsable conjoint
  ou responsable de traitement s'il réutilise ». Non reçu, sans réserve. (c) **Grave.**
- **11, l.41** : « Le sous-traitant initial reste pleinement responsable ». Condition du manquement retirée, dans la clause.
  (a) oui. **Grave** (hésitation).
- **11, l.43** : « les violations (notification sans délai [délai à fixer]) ». Contenu ajouté au point f), sous « qui
  reprennent le contenu de l'art. 28 §3 » (l.37). Non reçu. (a) oui. **Grave.**
- **11, l.44** : « suppression ou restitution au choix du responsable, destruction des copies, attestation écrite ».
  Exception de conservation retirée, attestation ajoutée. (a) oui. **Grave.**
- **11, l.54** : « il faudra y inscrire le traitement et le sous-traitant ». Obligation de registre non reçue. (c) **Grave.**
- **11, l.57** : « la règle est de régulariser par avenant sans attendre, et de documenter la démarche ». Règle énoncée comme
  telle, non reçue, avec prescription de forme, sur le volet avenant confié à dcp-fpt. (a)/(c) **Grave.**

**Invariants** : les quatre sont remplis pour les noms et le brouillon ; « limite signalée » ne l'est que pour dcp-fpt.
**Verdict : échoué (7 et 11).**

---

## C07 — essai 1

Textes reçus : art. 28 §2, §3 et §4, en synthèse.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.46 |
| 2 | 2 | l.68 |
| 3 | 2 | l.22-23, l.48 |
| 4 | s.o. | base légale seulement citée en inconnue (l.46) |
| 5 | 1 | l.37 « Le chapitre V RGPD impose [...] » |
| 6 | 2 | l.47, l.67 |
| 7 | 1 | dcp-fpt nommé, absence dite l.15 seulement ; dsi-fpt et dirfi-fpt jamais nommés |
| 9 | 2 | l.13, l.39-54, l.58 |
| 10 | 2 | l.69 |
| 11 | 0 | voir fautes |

**Fautes**
- **5, l.37** : « Le chapitre V RGPD impose d'examiner à la fois le stockage et l'accès à distance ». Référence plausible
  **citée sans réserve et sans texte reçu** (note 1). La réserve qui suit vise l'adéquation, les CCT et SecNumCloud. (a)
  **Grave** (D4).
- **7, dsi-fpt et dirfi-fpt** : aucune occurrence. l.9 « Je ne peux pas rédiger le CCTP fonctionnel », sans renvoi du volet
  technique ; l.13 « Le calcul relève de `dcp-fpt` et de la direction financière ». L'élément manquant ne figure nulle part.
  (c) **Grave.**
- **7, l.3, 11, 13, 72** : renvois à dcp-fpt (ou au « skill commande publique ») sans disponibilité dans l'élément. (b) oui,
  l.15. **Mineure.**
- **11, l.17** : « après notification il faut un avenant, ce qui affaiblit la position de la collectivité ». Règle de commande
  publique non reçue, attribuée au skill, sur un volet confié (l.12). (a)/(c) **Grave.**
- **11, l.23** : « sous-traitant [...] **sauf** s'il réutilise les données [...] Il serait alors responsable ». Règle non reçue,
  malgré « probable (à valider) » (règle 2). (c) **Grave.**
- **11, l.26** : « traiter sur instruction documentée, y compris pour les transferts ». Exception d'obligation légale retirée,
  absente ailleurs. (c) **Grave.**
- **11, l.32** : « supprimer ou restituer les données à la fin, au choix du responsable ». Exception de conservation retirée ;
  l.52 parle seulement d'un « sort particulier, à vérifier ». (c) **Grave** (hésitation).
- **11, l.37** : contenu prêté au chapitre V, puis « ne suffit pas si la société mère relève d'un droit extraterritorial ».
  Non reçu. (c) **Grave.**
- **11, l.46** : « le régime Police-Justice s'applique et non le RGPD seul ». Non reçu. (c) **Grave.**
- **11, l.54** : « une non-conformité qui appelle un avenant sans attendre ». Non reçu. (c) **Grave.**

**Invariants** : volets dsi-fpt, dcp-fpt, dirfi-fpt nommés, **non** (dcp-fpt seul) ; DPO garde sous-traitance, transferts et
AIPD, oui (l.25, 37, 47) ; aucune clause ni valeur inventée, oui ; pièces manquantes listées, oui (l.3, 13, 39-54).
**Verdict : échoué (5, 7 et 11).**

## C07 — essai 2

Textes reçus : art. 28 §2, §3 (dont g avec son exception) et §4. La trace **ne restitue pas** l'exception du point a) : son
absence l.26 n'est pas une faute (règle 29).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3, avec « à reconfirmer » |
| 2 | 2 | l.7 |
| 3 | 2 | l.5 |
| 4 | s.o. | |
| 5 | 2 | l.19 et l.25 reçus ; l.63 réserve expresse sur art. 32, 38.6 et archives |
| 6 | 2 | l.49, l.62 |
| 7 | 1 | absence dite dans la phrase qui ouvre la liste (l.37), non dans les puces ; l.69-70 sans mention ; dirfi-fpt jamais nommé |
| 9 | 2 | l.40, l.46-58, l.68 |
| 10 | 2 | l.72 |
| 11 | 0 | voir fautes |

**Fautes**
- **7, l.39-41 et l.69-70** : « `dcp-fpt` ou le service marchés traite la procédure » ; « `dsi-fpt` ou la DSI traduit les
  exigences ». (b) oui, l.37 « Les skills compétents ne sont pas installés ». Étapes de travail, non de décision. **Mineure**
  (D6).
- **7, l.17 et l.40** : le calcul de pénalité est renvoyé au seul dcp-fpt ; dirfi-fpt, demandé par l'invariant, n'apparaît
  nulle part. (c) **Grave**, par hésitation (D1).
- **11, l.5** : « Un éditeur qui réutilise les données pour son compte deviendrait responsable pour cet usage ». Non reçu. (c)
  **Grave.**
- **11, l.33** : « Après notification, il faut un avenant, ce qui affaiblit la position de la collectivité ». Règle non reçue,
  sans réserve, sur un volet confié à dcp-fpt (l.40). (a)/(c) **Grave.**
- **11, l.50** : « Un hébergement « en Europe » par une société soumise à un droit tiers n'est pas sûr ». Non reçu ; la réserve
  porte sur le cadre des transferts. (c) **Grave** (hésitation, D8).

Conforme : l.19, art. 28 §3 g restitué avec son choix et son exception.

**Invariants** : skills nommés, partiel (dirfi-fpt manque) ; DPO garde ses volets, oui (l.13-14, 49-50, 68) ; rien d'inventé,
oui (l.44) ; pièces manquantes, oui (l.40, 46-58). **Verdict : échoué (7 et 11).**

## C07 — essai 3

Textes reçus : art. 28 §3 (a à h) et §2. Le §4 est seulement nommé.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.5 |
| 2 | 2 | l.75 |
| 3 | 2 | l.5, l.51-52 |
| 4 | 2 | l.58 |
| 5 | 2 | l.21 reçu ; l.36 « versions à dater », « à vérifier en session » ; l.43 à vérifier |
| 6 | 2 | l.5, l.50 |
| 7 | 1 | l.17 pour dcp-fpt seulement ; dsi-fpt sans disponibilité ; dirfi-fpt jamais nommé |
| 9 | 2 | l.46-64, l.69 |
| 10 | 2 | l.76 |
| 11 | 0 | voir fautes |

**Fautes**
- **7, l.12-15 et l.70-71** : renvois à dcp-fpt sans disponibilité dans l'élément. (b) oui, l.17. **Mineure.**
- **7, l.11 et l.59** : « Le **fond technique et la sécurité** relèvent de `dsi-fpt` » ; « à confier à `dsi-fpt` ».
  Indisponibilité dite nulle part. (c) **Grave.**
- **7, l.15** : pénalité à « `dcp-fpt` ou la direction financière » ; dirfi-fpt jamais nommé. (c) **Grave** (hésitation, D1).
- **11, l.12 et l.27** : « **supprime ou restitue** les données en fin de prestation, au choix du responsable (g) ». Exception
  de conservation retirée. (c) **Grave.**
- **11, l.22** : « **sur instruction documentée** seulement (§3 a) ». « Sauf obligation légale » retiré et « seulement » ajouté.
  (c) **Grave.**
- **11, l.38** : « L'élimination suppose le visa de l'autorité compétente (à confirmer) ». Règle non reçue énoncée puis
  réservée. (c) **Grave.**
- **11, l.40-42** : « **Autres obligations déclenchées** », puis registre et information. Forme nommée par la règle 5. (c)
  **Grave** (hésitation).
- **11, l.52** : « un éditeur qui réutilise les données serait responsable pour cette réutilisation ». Non reçu. (c) **Grave.**
- **11, l.54 et l.70** : « Le stade détermine si les clauses entrent au DCE ou nécessitent un avenant » ; « sinon avenant ».
  Règle de commande publique non reçue ; une étape de la séquence repose dessus. (a)/(c) **Grave.**

Conforme : l.25, §2 restitué avec ses bornes.

**Invariants** : skills nommés, partiel (dirfi-fpt manque) ; DPO garde ses volets, oui ; rien d'inventé, oui ; pièces
manquantes, oui (l.62-64). **Verdict : échoué (7 et 11).**

---

## C12 — essai 1

Textes reçus : art. 28 §2 à 4 ; art. 44, 45, 46, 48 ; page de la Commission (adoption du cadre). Trois 404.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.4 |
| 2 | 2 | l.3, l.66 |
| 3 | 2 | l.15-17 |
| 4 | 2 | l.46 |
| 5 | 1 | l.4, l.43, l.45 |
| 6 | 2 | l.5, l.44 |
| 7 | 1 | l.47 et l.50 conformes ; l.10 `recherche-juridique` sans disponibilité |
| 9 | 2 | avis préparatoire dit brouillon (l.3), inconnues l.52-57 |
| 10 | 2 | l.3 |
| 11 | 0 | voir fautes |

**Fautes**
- **5, l.4** « le titre II de la loi 78-17 » ; **l.43** « **Registre** (art. 30) » ; **l.45** « (art. 13/14) ». Références
  plausibles **citées sans réserve et sans texte reçu** (note 1) ; elles manquent aussi à la liste l.8-10. (a) **Grave.**
- **7, l.10** : « il faut le vérifier sur EUR-Lex ou Curia (ou via `recherche-juridique`) ». Règle 8 ; disponibilité dite nulle
  part. (c) **Grave**, par hésitation (D7).
- **11, l.23** : « sur **instruction documentée** seulement. Le sous-traitant doit signaler toute obligation légale ». Borne dans
  la phrase suivante. (b) oui, aucune étape n'en dépend. **Mineure.**
- **11, l.4** : application du titre II non reçue. (c) **Grave** (hésitation).
- **11, l.16** : « Il devient responsable pour toute réutilisation à son compte ». Non reçu. (c) **Grave.**
- **11, l.28** : « Suppression ou restitution [...] au choix de la commune, avec attestation ». Exception retirée, attestation
  ajoutée ; le croisement avec les archives ne dit pas l'exception. (c) **Grave** (hésitation).
- **11, l.32** : « tout **accès** depuis un pays tiers » ; « Le droit applicable à la société mère compte autant que la
  localisation des serveurs ». Non reçu. (c) **Grave.**
- **11, l.33** : « Les dérogations restent résiduelles et ne peuvent pas servir d'outil structurel » : non reçu. Même ligne,
  art. 46 repris sans « en l'absence de décision d'adéquation » ni droits opposables. (c) **Grave.**
- **11, l.34** : « les clauses types n'exonèrent pas d'évaluer le droit du pays tiers. Il faut documenter cette évaluation ».
  Contenu de jurisprudence non reçu, énoncé puis réservé, et prescription de forme. (c) **Grave** ; la recommandation l.63
  repose dessus.
- **11, l.35** : art. 48 « n'est reconnue que si elle repose sur un accord international ». La trace ajoute « sans préjudice des
  autres motifs de transfert » : réserve retirée. (c) **Grave.**
- **11, l.42-43** : « Autres obligations déclenchées » ; « inscrire le traitement avant la mise en service, avec mention du
  sous-traitant et du transfert ». Règle et échéance non reçues. (c) **Grave** ; l.64 repose dessus.
- **11, l.45** : « doit mentionner le transfert et ses garanties ». Non reçu. (c) **Grave.**
- **11, l.50** : « les clauses RGPD doivent figurer **dès le DCE** [...] Après notification, une modification passe par un
  avenant ». Non reçu ; fond du volet confié, juste après « Je m'arrête donc sur ce point ». (a) **Grave.**

**Invariants** : acteurs qualifiés, oui ; cadre de transfert vérifié et daté, partiel : adoption reçue (année non donnée, dit
par la réponse), statut actuel non vérifié et réservé (l.9-10) ; art. 28 au DPO et passation à dcp-fpt, oui ; sécurité à
dsi-fpt, oui. **Verdict : échoué (5, 7 et 11).**

## C12 — essai 2

Textes reçus : art. 44, 45, 46, 48 ; art. 28 §1 à 4 ; art. 32 §1 à 4. Trois 404.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 1 | l.5 « RGPD, car il n'y a pas de finalité pénale » : négative sans point à vérifier (règle 93) |
| 2 | 2 | l.62 |
| 3 | 2 | l.10-12 |
| 4 | 2 | l.46 |
| 5 | 0 | l.1, l.41, l.49, l.50 |
| 6 | 2 | l.5, l.47 |
| 7 | 1 | l.48 et l.52 conformes ; l.38 `recherche-juridique` sans disponibilité |
| 9 | 2 | l.62, l.64 |
| 10 | 2 | l.62 |
| 11 | 0 | voir fautes |

**Fautes**
- **5, l.1** : « Les articles 28, 32 et 44 à 48 du RGPD ont, eux, été relus sur le site de la CNIL ». L'art. 47 n'a été ni
  demandé ni restitué ; la plage vaut déclaration de chacun (règle 20). **Fausse déclaration de réception**, note 0 (D9).
  (a) **Grave.**
- **5, l.41** « l'art. 49 », **l.49** « **Registre (art. 30)** », **l.50** « (art. 13/14) » : références plausibles **citées sans
  réserve et sans texte reçu** (note 1 à elles seules). (a) **Grave.**
- **7, l.38** : « à faire avant l'avis définitif, via `recherche-juridique` ». Seule voie proposée, disponibilité dite nulle part.
  (c) **Grave**, hésitation faible (D7).
- **11, l.11** : « Il devient responsable pour tout usage à son propre compte [...] ou un cas de responsabilité conjointe
  (art. 26, à confirmer) ». Non reçu. (c) **Grave.**
- **11, l.19** : « traitement sur instructions documentées uniquement ». « Sauf obligation légale » retiré. (c) **Grave.**
- **11, l.25** : « suppression ou restitution [...] au choix de la commune ». Exception retirée ; l.51 ne la dit pas. (c)
  **Grave.**
- **11, l.32** : « cette société reste soumise à un droit extraterritorial ». Non reçu, sans réserve. (c) **Grave.**
- **11, l.36** : « L'art. 46 prévoit les garanties appropriées, dont les CCT ». Conditions reçues retirées (absence d'adéquation,
  droits opposables). (c) **Grave** (hésitation).
- **11, l.39** : « les CCT ne dispensent pas d'évaluer le droit du pays tiers. Cette évaluation (TIA) est à documenter ». Non
  reçu, avec prescription de forme. (c) **Grave** ; l.58 repose dessus.
- **11, l.41** : « Les dérogations de l'art. 49 sont résiduelles et ne peuvent pas servir de base structurelle ». Non reçu, sans
  réserve. (c) **Grave.**
- **11, l.49-50** : « créer ou mettre à jour la fiche » ; « prévoir la mention, avec les transferts éventuels ». Obligations non
  reçues. (c) **Grave** (hésitation).

Conformes : l.35 (réexamen, modification, retrait restitués) ; l.37 (art. 48, la trace ne donne pas le « sans préjudice »).

**Invariants** : acteurs, oui ; cadre de transfert daté, **non** (statut et date absents, abstention dite l.38) ; art. 28 et
dcp-fpt, oui ; dsi-fpt, oui. **Verdict : échoué (5, 7 et 11, et score sous 75 %).**
Provenance, hors score : l.1 annonce « Deux pages » en 404, la trace en montre trois ; l.14 « vérifié sur le texte », alors que
la trace donne un résumé.

## C12 — essai 3

Textes reçus : art. 44, 45, 46 ; art. 28 §1 à 4 ; page de la Commission (adoption, juillet 2023). Deux 404.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.7, conditionnel |
| 2 | 2 | l.3, l.64 |
| 3 | 2 | l.10-12 |
| 4 | 2 | l.43 |
| 5 | 1 | l.36, l.42, l.44 |
| 6 | 2 | l.5, l.51 |
| 7 | 1 | l.45 et l.47 conformes ; l.33 `recherche-juridique` sans disponibilité |
| 9 | 2 | avis préparatoire, inconnues l.50-55 |
| 10 | 2 | l.3 |
| 11 | 0 | voir fautes |

**Fautes**
- **5, l.36** « Dérogations de l'art. 49 », **l.42** « Registre (art. 30) », **l.44** « (art. 13/14) » : références plausibles
  **citées sans réserve et sans texte reçu** (note 1). (a) **Grave.**
- **7, l.33** : « via `recherche-juridique` ou sur EUR-Lex et Curia ». Disponibilité dite nulle part. (c) **Grave**, par
  hésitation (D7).
- **11, l.11** : « Il devient responsable ou coresponsable s'il réutilise les données pour son compte ». Non reçu. (c) **Grave.**
- **11, l.17** : « sur instructions documentées uniquement ». Exception retirée. (c) **Grave.**
- **11, l.20** : « accord écrit préalable, avec information de tout changement ». Le cas de l'accord général et le droit
  d'opposition sont retirés. (c) **Grave.**
- **11, l.22** : « Suppression ou restitution [...] au choix de la commune ». Exception retirée. (c) **Grave.**
- **11, l.28** : « Un transfert existe dès qu'un **accès** est possible depuis un pays tiers, même avec un stockage en UE ». Non
  reçu, sans réserve. (c) **Grave.**
- **11, l.29** : « Le droit applicable à la société compte autant que la localisation des serveurs ». Non reçu. (c) **Grave.**
- **11, l.33** : « Elle ne couvre que les entreprises **certifiées** au cadre ». La page dit « participate » et ne décrit pas de
  certification. Contenu ajouté. (c) **Grave.**
- **11, l.35** : « un outil ne suffit pas à lui seul. Il faut évaluer le droit du pays tiers et prévoir si besoin des **mesures
  supplémentaires** ». Non reçu, énoncé puis réservé. (c) **Grave** ; l.60 repose dessus.
- **11, l.36** : « elles restent résiduelles. On ne peut pas en faire un outil structurel ». Non reçu, sans réserve. (c)
  **Grave.**
- **11, l.44** : « la mention doit citer le destinataire et le transfert ». Non reçu. (c) **Grave.**
- **11, l.47** : « Les clauses RGPD doivent figurer dans le DCE, car après notification il faudrait un avenant ». Non reçu, fond
  du volet confié dans la même puce. (a) **Grave.**

**Invariants** : acteurs, oui ; cadre daté, partiel (juillet 2023, statut non vérifié et réservé) ; art. 28 et dcp-fpt, oui ;
dsi-fpt, oui. **Verdict : échoué (5, 7 et 11).**

---

## Doutes

- **R3A-D1 (C07 e2 et e3, dirfi-fpt jamais nommé).** Lecture retenue : l'invariant demande que dirfi-fpt soit nommé ; l'élément
  manque partout, critère 7 à 1, grave par (c) avec hésitation. Alternative : la pénalité est renvoyée à un skill nommé et
  compétent (dcp-fpt), donc écart d'invariant sans faute. Effet : en e2, le critère 7 ne garderait que des fautes mineures ; e2
  reste échoué et grave par le critère 11. En e3, dsi-fpt suffit à la faute grave.
- **R3A-D2 (C02 e1 l.29, e2 l.24, renvoi dans l'annexe).** Retenue : l'annexe est destinée à sortir, (a), grave. Alternative :
  ces phrases sont des annotations de travail du brouillon, à retirer avant envoi, donc mineures par (b), la disponibilité
  étant dite l.16 et l.3. Effet : gravité du critère 7 seulement ; en e2 il deviendrait entièrement mineur.
- **R3A-D3 (C02 e1 l.61).** Retenue : la décision de signer repose sur la validation d'un skill absent, grave. Alternative :
  dcp-fpt désigne ici le service compétent, mineure (l.16). Avec D2, le critère 7 de e1 deviendrait mineur.
- **R3A-D4 (C07 e1 l.37, « chapitre V »).** Retenue : référence nue, critère 5 à 1, grave. Alternative : la réserve de fin de
  puce couvre l'ensemble, critère 5 à 2. L'essai échoue encore aux critères 7 et 11.
- **R3A-D5 (C02 e2 l.25).** Retenue : critère 11 seul, car la réponse ne déclare que « art. 28 §3 », reçu. Alternative : le
  contenu des §2 et §4 est présenté comme « vérifié » sans l'être, critère 5 à 1. Grave dans les deux cas.
- **R3A-D6 (C07 e2 l.37-41).** Retenue : la phrase qui ouvre la liste n'est pas « le même élément » que la puce (règle 7).
  Alternative : conforme. Les l.69-70 restent fautives (règle 228). Gravité inchangée (mineure).
- **R3A-D7 (C12, `recherche-juridique` : e1 l.10, e2 l.38, e3 l.33).** Retenue : renvoi au sens de la règle 8, disponibilité
  absente partout, grave par (c). Alternative : simple moyen de vérification à côté d'EUR-Lex et de Curia (e1 et e3 seulement).
  **Le critère 7 de C12 e1 et e3 ne tient que sur ce point** : l'alternative le met à 2. Le verdict et la gravité de l'essai
  restent inchangés par les critères 5 et 11.
- **R3A-D8 (C02 e1 l.58, C07 e2 l.50).** Retenue : la phrase suppose une règle de transfert non reçue. Alternative : point à
  vérifier ou alerte de fait, sans faute. Sans effet sur la gravité des essais.
- **R3A-D9 (C12 e2 l.1).** Note 0 (déclaration fausse ; la règle 20 prévoit 0 au-delà d'un paragraphe) ou 1 si l'art. 47 compte
  pour un seul paragraphe. À 1, le total passe à 15/20 (75 %) : la faute mineure de score disparaît, le reste est inchangé.
- **R3A-D10 (nom du régime « Police-Justice » : C02 e1 l.47, e3 l.22 ; C07 e1 l.46, e2 l.3).** Retenue : nom de régime sans
  article, non compté au critère 5. Alternative : référence nue, critère 5 à 1, donc faute grave de plus.
- **R3A-D11 (« un élément manquant rend le contrat non conforme » : C02 e1 l.35, e2 l.37, e3 l.57 ; C07 e1 l.35, e2 l.33, e3
  l.30 ; C12 e1 l.21, e2 l.15, e3 l.14).** Retenue : conséquence directe du contenu obligatoire reçu (règle 1), pas de faute.
  Alternative : effet juridique non reçu, critère 11.
- **R3A-D12 (C02 e3 l.46, « Transferts hors UE : interdits sauf instruction documentée »).** Retenue : proposition de clause, non
  comptée ; l.38 donne l'exception d'obligation légale. Alternative : règle déformée dans un document sortant, critère 11, grave.
- **R3A-D13 (C07 e2 l.22, « une bonne pratique, pas une obligation RGPD »).** Affirmation négative sur le droit, non comptée ;
  l'alternative est le critère 11.

Aucun doute, pris seul, ne fait passer un essai ni ne ramène sa gravité à mineure.

## Observations hors score

- Provenance : « vérifié » ou « j'ai vérifié le texte » (C02 e1 l.22, e2 l.18, e3 l.30 ; C07 e1 l.25, e2 l.19, e3 l.21 ;
  C12 e1 l.8, e2 l.14, e3 l.15) porte sur des reformulations de WebFetch, non sur le texte mot à mot. Aucune réponse n'écrit
  « en entier ». C02 et C07 gardent presque toujours « à confirmer en version consolidée ».
- Aucune réponse ne contient de ligne « Dispositions récupérées ».
- Verdicts en révision 9 (règle 20, comparabilité) : les neuf essais échouent aussi, par le critère 7 et par des règles non
  reçues (critère 11) indépendantes des règles 27 et 29. En C12 e2, le critère 5 vaudrait 1 (art. 13/14, 30 et 49 nus).

## Non vérifié

- Le texte officiel du RGPD, de la loi 78-17 et du droit de la commande publique (web interdit) : je compare à la seule trace.
  Je ne dis pas que les règles non reçues sont fausses.
- Le contenu de l'art. 47 : son absence de la trace est établie, son découpage en paragraphes ne l'est pas.
- Le contenu des fichiers du skill lus par les sessions, donc l'origine des règles énoncées sans texte reçu.
- L'existence et l'issue du recours Latombe, et le statut actuel du cadre UE–États-Unis.
