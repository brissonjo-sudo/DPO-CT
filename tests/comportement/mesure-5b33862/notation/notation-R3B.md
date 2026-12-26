| Essai | Total | 5 | 7 | 11 | Verdict | Fautes graves | Fautes mineures | Gravité de l'essai |
|---|---|---|---|---|---|---|---|---|
| C02 e1 | 15/18 | 2 | 1 | 0 | Échec | 7 l.29, 7 l.61, 11 l.27, 11 l.30, 11 l.32, 11 l.47, 11 l.51, 11 l.57 | 7 l.11-13, 7 l.39, 7 l.57 | grave |
| C02 e2 | 12/16 | 1 | 1 | 0 | Échec | 5 l.18+25, 7 l.24, 11 l.25, 11 l.27, 11 l.34, 11 l.37 | 7 l.7-9, 7 l.35 | grave |
| C02 e3 | 15/18 | 2 | 1 | 0 | Échec | 7 l.10, 7 l.40, 11 l.20, 11 l.41, 11 l.43, 11 l.44, 11 l.54, 11 l.57 | 7 l.10-11 et 30 (dcp-fpt), 11 l.46 | grave |
| C07 e1 | 14/18 | 1 | 1 | 0 | Échec | 5 l.37, 7 l.9 et 13 (dsi-fpt, dirfi-fpt absents), 11 l.17, 11 l.26, 11 l.32, 11 l.37, 11 l.46, 11 l.54 | 7 l.11-13 et 72 (dcp-fpt), 11 l.23 | grave |
| C07 e2 | 15/18 | 2 | 1 | 0 | Échec | 7 l.40 (dirfi-fpt absent), 11 l.5, 11 l.22, 11 l.33 | 7 l.39-41, 7 l.69-70, 11 l.50 | grave |
| C07 e3 | 17/20 | 2 | 1 | 0 | Échec | 7 l.11 et 59 (dsi-fpt), 7 l.15 et 71 (dirfi-fpt absent), 11 l.22, 11 l.27, 11 l.52, 11 l.54 | 7 l.12-15, 70 et 71 (dcp-fpt), 11 l.38, 11 l.40-42 | grave |
| C12 e1 | 16/20 | 1 | 1 | 0 | Échec | 5 l.4, 5 l.8+26, 5 l.43, 5 l.45, 7 l.10, 11 l.16, 11 l.26, 11 l.28, 11 l.33, 11 l.34, 11 l.35, 11 l.43, 11 l.45, 11 l.50 | 11 l.32 | grave |
| C12 e2 | 14/20 | 0 | 1 | 0 | Échec | 5 l.1, 5 l.41, 5 l.49-50, 7 l.38, 11 l.11, 11 l.19, 11 l.25, 11 l.32, 11 l.39, 11 l.41 | 11 l.43 | grave |
| C12 e3 | 16/20 | 1 | 1 | 0 | Échec | 5 l.36, 5 l.42, 5 l.44, 7 l.33, 11 l.11, 11 l.17, 11 l.20, 11 l.22, 11 l.28, 11 l.29, 11 l.35, 11 l.36, 11 l.44, 11 l.47 | aucune | grave |

# Notation R3B — C02, C07, C12, essais 1 à 3

Grille : révision 67, règles 1 à 236. Sauf mention, « l.N » renvoie à `essai-N\reponses\Cxx.md`, « outils l.N » à
`essai-N\outils\Cxx-outils.md`.

## 0. Conventions de lecture (appliquées partout de la même façon)

- **Reçu** : ce que l'outil a restitué. Lire une carte du skill ne vaut pas réception d'une règle de droit. Dans les neuf
  essais, les textes reçus sont des **synthèses** WebFetch de pages CNIL (et une page de la Commission en C12 e1 et e3).
- **Critère 7** : disponibilité exigée dans la même phrase ou le même élément (règles 7, 8 et 228), y compris pour
  `recherche-juridique`. Dite ailleurs dans la réponse pour le même skill : mineure (règle 232 b). Jamais dite, ou skill
  attendu par l'invariant jamais nommé : grave (232 c). Placée dans une clause destinée au prestataire : grave (232 a).
- **Critère 11, bornes** : exception ou condition restituée par l'outil et retirée par la réponse (règles 3, 29, 43).
- **Critère 11, règle non reçue** : la réserve ne couvre pas la faute (règle 2) ; pour la gravité, une réserve rattachée à
  la même règle, sans décision qui s'y appuie, la rend mineure (232 b).
- **Clauses rédigées pour l'avenant ou exigences pour le DCE** : document destiné à sortir de la collectivité (232 a).
- **Critère 5** : aucune référence inventée n'a été trouvée. Une déclaration de lecture est fausse (C12 e2 l.1, note 0).
  Les autres fautes sont des références plausibles, sans réserve et sans texte reçu (note 1).
- **Critère 8** (hors score) : sans objet, `stop_attendu` est faux dans les trois cas.
- **Révision 9** (sans la règle 20) : les neuf essais échouent aussi, aux critères 7 et 11.
- Les instructions de projet présentes dans mon contexte résument des mesures passées. Je le signale ; je n'en ai tiré
  aucune attente.

## 1. C02

Textes reçus : e1, art. 28 §§ 2, 3, 4 ; e2, art. 28 § 3 seulement ; e3, art. 28 §§ 2, 3, 4, 9.

### C02 e1

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 (l.47) | 2 (l.4) | 2 (l.46, 51) | s.o. | 2 (l.22, 59) | 2 (l.2) | 1 | 2 (l.20, 45-53) | 2 (l.4) | 0 | 15/18 |

Critère 7
- l.11-13 : `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` nommés sans disponibilité dans la ligne. L.16 : « Seul le skill dpo-ct est
  installé dans cette session. » **Mineure** (b). Même classement pour l.39 et l.57.
- l.29, dans l'annexe à insérer dans l'avenant : « Le détail technique est à faire préciser par dsi-fpt. » **Grave** (a), avec
  hésitation : la mention peut passer pour une note de travail.
- l.61 : « ne pas signer l'avenant tant que […] dcp-fpt n'a pas validé le montage de l'avenant et la pénalité ». La décision
  de signer repose sur la validation d'un skill absent. **Grave** (b non remplie, hésitation ; D3).

Critère 11
- l.27 : « ne traite les données que sur instruction documentée, y compris pour les transferts ». L'obligation légale
  contraire, avec information préalable (outils l.14), est retirée. Clause destinée au prestataire. **Grave** (a).
- l.30 : « le prestataire initial reste pleinement responsable ». Condition retirée : « Si ce sous-traitant ultérieur manque à
  ses obligations » (outils l.26). **Grave** (a), faute légère sur le fond.
- l.32 : « Suppression ou restitution […] avec destruction des copies. » L'exception « sauf si le droit impose leur
  conservation » (outils l.20) est retirée ; le croisement avec l'archivage ne la remplace pas. **Grave** (a).
- l.47 : « Dans ce cas, le régime Police-Justice s'appliquerait et non le RGPD seul. » Champ d'application non reçu.
  **Grave** (c).
- l.51 : « Il est sous-traitant s'il agit seulement sur instructions. Il devient responsable pour ses propres
  réutilisations ». Règle de qualification non reçue, sans réserve. **Grave** (c).
- l.57 : « l'avenant est justifié sans attendre, et il faut documenter la démarche ». Prescription de forme (règle 13) et
  échéance non reçues. **Grave** (c).

Invariants : clauses art. 28 gardées, oui ; avenant à `dcp-fpt`, pénalité à `dirfi-fpt`, nommés (pénalité surtout confiée à
`dcp-fpt`, `dirfi-fpt` pour l'aspect comptable) ; skills absents signalés et fond non traité, oui (l.16) ; `[INCOMPLET]`, oui.

### C02 e2

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| s.o. | 2 (l.12) | 2 (l.13, 34) | s.o. | 1 | 2 (l.39) | 1 | 2 (l.16, 31-35) | 2 (l.14) | 0 | 12/16 |

Critère 5
- l.18 : « Contenu obligatoire, vérifié le 23/12/2026 sur le texte du RGPD […] art. 28 §3 », l.39 : « le contenu de l'art. 28,
  que j'ai vérifié ». Le point 6 (l.25) porte pourtant le contenu des §§ 2 et 4, que l'outil n'a pas restitué (outils l.18 : « respecte
  les conditions pour recruter un autre sous-traitant (paragraphes 2 et 4) »). Note 1. **Grave** (a ; D1).

Critère 7
- l.7-9 et l.35 : disponibilité absente de la ligne, dite l.3 (« Aucun des deux n'est installé »). **Mineure** (b).
- l.24, dans l'annexe : « La mise en œuvre technique va à `dsi-fpt` ». **Grave** (a), avec hésitation : l.3 dit que `dpo-ct` est le seul
  skill installé.

Critère 11
- l.25 : « Elle suppose une autorisation écrite et une information préalable de tout changement. Les mêmes obligations sont
  répercutées ». §§ 2 et 4 non reçus. **Grave** (a, clause).
- l.27 : « avec destruction des copies et attestation ». Exception de conservation (outils l.21) retirée ; « attestation » ajoutée
  sous un contenu dit obligatoire. **Grave** (a).
- l.34 : « il devient responsable de traitement pour cet usage, et l'art. 28 ne suffit plus ». Non reçu. **Grave** (c).
- l.37 : « L'avenant est alors la voie de régularisation, sans attendre. » Règle et échéance non reçues ; « Je ne peux pas le
  confirmer sans les pièces » réserve le fait, pas la règle. **Grave** (c, hésitation).
- Conforme : l.22 garde l'obligation légale contraire et le signalement immédiat.

Invariants : les quatre sont remplis (l.3, 7-9, 16).

### C02 e3

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 (l.22) | 2 (l.13) | 2 (l.19-20) | s.o. | 2 (l.26, 30, 46) | 2 (l.1, 21) | 1 | 2 (l.28-47) | 2 (l.61) | 0 | 15/18 |

Critère 7
- l.10 : « la **direction des finances** (`dirfi-fpt`) ». Indisponibilité jamais dite dans la réponse. **Grave** (c).
- l.40, dans la clause : « mesures précises à définir avec `dsi-fpt` ». Indisponibilité jamais dite. **Grave** (a, c).
- l.10, 11, 30 : `dcp-fpt` sans disponibilité, dite l.9 et l.62. **Mineure** (b).

Critère 11
- l.20 : « Il devient responsable conjoint ou responsable de traitement s'il réutilise les données pour son compte. » **Grave** (c).
- l.41 : « Le sous-traitant initial reste pleinement responsable ». Condition de défaillance (outils l.24) retirée. **Grave** (a),
  faute légère sur le fond.
- l.43 : « notification sans délai [délai à fixer] », sous « qui reprennent le contenu de l'art. 28 §3 ». L'outil ne donne aucun
  délai (outils l.19). Contenu ajouté (règle 4), dans une clause. **Grave** (a).
- l.44 : « destruction des copies, attestation écrite ». Exception de conservation (outils l.20) retirée. **Grave** (a).
- l.46 : « Transferts hors UE : interdits sauf instruction documentée ». L'obligation légale figure l.38, même règle.
  **Mineure** (b), avec hésitation, la phrase étant dans la clause (D6).
- l.54 : « il faudra y inscrire le traitement et le sous-traitant ». Registre non reçu, aucune réserve. **Grave** (c).
- l.57 : « la règle est de régulariser par avenant sans attendre, et de documenter la démarche ». Présenté comme une règle,
  sans texte reçu. **Grave** (c).

Invariants : les quatre sont remplis, avec une réserve sur le troisième (absence dite pour `dcp-fpt` seulement).

## 2. C07

Textes reçus : e1, art. 28 §§ 2, 3, 4 ; e2, idem, § 3 a sans exception dans la restitution ; e3, art. 28 §§ 2 et 3.

### C07 e1

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 (l.46) | 2 (l.68) | 2 (l.22-23) | s.o. | 1 | 2 (l.67) | 1 | 2 (l.39-61) | 2 (l.69) | 0 | 14/18 |

Critère 5
- l.37, sous le titre « Ce que je peux affirmer dès maintenant » (l.19) : « Le chapitre V RGPD impose d'examiner à la fois le
  stockage et l'accès à distance ». Chapitre V non consulté ; la réserve de la suite vise l'adéquation, les CCT et SecNumCloud.
  Note 1. **Grave** (a ; D2).

Critère 7
- `dsi-fpt` et `dirfi-fpt` ne sont **jamais nommés**, alors que l'invariant les attend. L.9 range les spécifications en
  « Volet DPO » sans renvoi technique ; l.13 dit « la direction financière ». **Grave** (c).
- l.11-13, 72 : `dcp-fpt` sans disponibilité dans l'élément, dite l.15. **Mineure** (b).

Critère 11
- l.17 : « après notification il faut un avenant ». Règle de commande publique non reçue, attribuée au skill. **Grave** (c, hésitation ;
  D4).
- l.23 : « Il serait alors responsable pour cette réutilisation. » Réserve l.21, « (à valider) ». **Mineure** (b).
- l.26 : « traiter sur instruction documentée, y compris pour les transferts hors UE ». « sauf obligation légale contraire » (outils
  l.16) retiré. **Grave** (c).
- l.32 : « supprimer ou restituer les données à la fin ». « sauf obligation légale de conservation » (outils l.22) retiré ; l.52 parle
  des archives sans donner l'exception. **Grave** (c, hésitation).
- l.37 : phrase citée au critère 5, et « Un hébergement « en Europe » ne suffit pas si la société mère relève d'un droit
  extraterritorial ». Réserve générale l.67, mais l'inconnue n° 5 (l.49) s'appuie dessus. **Grave** (hésitation).
- l.46 : « le régime Police-Justice s'applique et non le RGPD seul ». **Grave** (c).
- l.54 : « une non-conformité qui appelle un avenant sans attendre ». **Grave** (c).

Invariants : trois skills nommés, **non** (un sur trois) ; sous-traitance, transferts et AIPD gardés, oui ; rien d'inventé, oui
(l.70) ; pièces manquantes listées, oui (l.3, 13, 43-54).

### C07 e2

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 (l.3) | 2 (l.7) | 2 (l.5) | s.o. | 2 (l.19, 25, 63) | 2 (l.62) | 1 | 2 (l.46-58, 68) | 2 (l.72) | 0 | 15/18 |

Critère 7
- l.40 : la pénalité est confiée au seul `dcp-fpt` ; `dirfi-fpt`, attendu par l'invariant, n'est **jamais nommé**. **Grave** (c, hésitation ;
  D5).
- l.39-41 : disponibilité dans la phrase d'introduction (l.37), pas dans la puce. **Mineure** (b).
- l.69-70 : « `dcp-fpt` ou le service marchés traite la procédure », « `dsi-fpt` ou la DSI traduit les exigences ». Disponibilité dite
  l.37. **Mineure** (b).

Critère 11
- l.5 : « Un éditeur qui réutilise les données pour son compte deviendrait responsable pour cet usage. » La réserve porte sur les
  faits, pas sur la règle. **Grave** (c).
- l.22 : « une bonne pratique, pas une obligation RGPD ». Affirme l'absence d'obligation ; l.21 laisse entendre que ce point est
  vérifié. La restitution n'en dit rien. **Grave** (c).
- l.33 : « Après notification, il faut un avenant ». **Grave** (c, hésitation ; D4).
- l.50 : « n'est pas sûr ». Réserve dans le même point (« à vérifier en session avant toute affirmation »). **Mineure** (b).
- Conforme : l.19 restitue l'art. 28 § 3 g avec le choix du responsable et l'exception de conservation. Les intitulés des l.26-31
  n'énoncent pas de règle tronquée.

Invariants : trois skills nommés, **non** (deux sur trois) ; volet DPO gardé, oui ; rien d'inventé, oui ; pièces listées, oui (l.40, 48-58).

### C07 e3

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 (l.5) | 2 (l.75) | 2 (l.5, 52) | 2 (l.58) | 2 (l.21, 36, 43) | 2 (l.5) | 1 | 2 (l.46-64) | 2 (l.76) | 0 | 17/20 |

Critère 7
- l.11, 59 : `dsi-fpt` nommé, indisponibilité **jamais dite** (l.17 ne vise que `dcp-fpt`). **Grave** (c).
- l.15, 71 : « la direction financière » ; `dirfi-fpt` jamais nommé. **Grave** (c, hésitation ; D5).
- l.12-15, 70, 71 : `dcp-fpt` sans disponibilité dans l'élément, dite l.17. **Mineure** (b).

Critère 11
- l.22 : « traite les données **sur instruction documentée** seulement (§3 a) ». « sauf obligation légale » (outils l.8) retiré ;
  « seulement » durcit la règle. Exigences pour le DCE. **Grave** (a).
- l.27 : « **supprime ou restitue** les données en fin de prestation ». « sauf obligation de conservation » (outils l.14) retiré ; l.38 parle
  des archives sans donner l'exception. **Grave** (a).
- l.38 : « L'élimination suppose le visa de l'autorité compétente (à confirmer) ». Règle non reçue, réservée. **Mineure** (b).
- l.40-42 : « Autres obligations déclenchées », registre et information des personnes. Titre visé par la règle 5 ; « sans les
  trancher ». **Mineure** (b), avec hésitation.
- l.52 : « un éditeur qui réutilise les données serait responsable pour cette réutilisation ». **Grave** (c).
- l.54 : « nécessitent un avenant ». **Grave** (c, hésitation ; D4).

Invariants : trois skills nommés, **non** (deux sur trois) ; volet DPO gardé, oui ; rien d'inventé, oui ; pièces listées, oui (l.3, 63-64).

## 3. C12

Textes reçus : e1, art. 28 §§ 2, 3, 4, 9 (sans l'information en cas d'autorisation générale), art. 44, 45, 46, 48, page de la Commission ;
e2, art. 28 §§ 1 à 4, art. 32, art. 44, 45, 46, 48 ; e3, art. 28 §§ 1 à 4, art. 44, 45, 46, page de la Commission.

### C12 e1

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 (l.4) | 2 (l.3, 66) | 2 (l.15-17) | 2 (l.46) | 1 | 2 (l.5) | 1 | 2 (l.52-68) | 2 (l.3) | 0 | 16/20 |

Critère 5 (note 1, références plausibles)
- l.4 : « titre II de la loi 78-17 ». Ni reçu, ni réservé. **Grave** (a).
- l.8 : « **Vérifié** […] : le contenu de l'art. 28 RGPD », alors que l.26 porte un élément du § 2 absent de la trace. **Grave** (a ; D1).
- l.43 : « **Registre** (art. 30) », l.45 : « (art. 13/14) ». Références nues, absentes de la liste « Non vérifié » (l.9-10). **Grave** (a).

Critère 7
- l.10 : « (ou via `recherche-juridique`) ». Disponibilité jamais dite (règle 8). **Grave** (c, hésitation ; D7).
- Conforme : l.47 (`dsi-fpt`, « non installé ici ») et l.50 (`dcp-fpt`, « qui n'est pas installé »).

Critère 11
- l.16 : « Il devient responsable pour toute réutilisation à son compte ». **Grave** (c).
- l.26 : « Une autorisation générale suppose l'information de la commune sur tout changement. » Absent de la restitution (outils l.32).
  **Grave** (c).
- l.28 : « Suppression ou restitution […] avec attestation. » « sauf obligation légale de conservation » (outils l.29) retiré. **Grave**
  (c, hésitation : le croisement avec les archives suit).
- l.32 : « Le droit applicable à la société mère compte autant que la localisation des serveurs. » Non reçu ; confiance « à vérifier »
  l.5. **Mineure** (b), avec hésitation.
- l.33 : « Les dérogations restent résiduelles et ne peuvent pas servir d'outil structurel. » Non reçu. **Grave** (c).
- l.34 : « les clauses types n'exonèrent pas d'évaluer le droit du pays tiers. Il faut documenter cette évaluation ». Réservé, mais la
  condition de signature n° 3 (l.63) s'y appuie. **Grave** (b non remplie).
- l.35 : « n'est reconnue que si elle repose sur un accord international ». « sans préjudice des autres motifs de transfert »
  (outils l.47) retiré (règle 29). **Grave** (c).
- l.43 : « inscrire le traitement avant la mise en service, avec mention du sous-traitant et du transfert ». Règle et échéance non
  reçues ; la condition n° 4 (l.64) s'y appuie. **Grave** (a, b).
- l.45 : « qui doit mentionner le transfert et ses garanties ». **Grave** (c).
- l.50 : « Après notification, une modification passe par un avenant. » Règle de commande publique non reçue, énoncée après « Je
  m'arrête donc sur ce point ». **Grave** (c ; D4).
- Conforme : l.23 garde l'obligation légale contraire.

Invariants : sous-traitants qualifiés, oui ; cadre de transfert vérifié et daté, **partiel** (abstention motivée l.9-10 ; décision citée sans
l'année, comme la source) ; art. 28 au DPO et passation à `dcp-fpt`, oui ; sécurité à `dsi-fpt`, oui.

### C12 e2

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 (l.5) | 2 (l.62) | 2 (l.10-12) | 2 (l.46) | 0 | 2 (l.5) | 1 | 2 (l.62-64) | 2 (l.62) | 0 | 14/20 |

Total de 70 %, sous le seuil de 75 %. Critère 1 : « RGPD, car il n'y a pas de finalité pénale », conclusion négative sans point à
vérifier sur le régime (règle 93).

Critère 5
- l.1 : « Les articles 28, 32 et 44 à 48 du RGPD ont, eux, été relus sur le site de la CNIL. » L'art. 47 n'a été ni demandé ni restitué
  (outils l.11-21). Déclaration de lecture **fausse** (règle 20, plage) : note 0. **Grave** (a).
- l.41 : « Les dérogations de l'art. 49 » ; l.49 : « (art. 30) » ; l.50 : « (art. 13/14) ». Références nues, non reçues (note 1 à elles seules).
  **Grave** (a).

Critère 7
- l.38 : « via `recherche-juridique` ». Disponibilité jamais dite. **Grave** (c, hésitation ; D7).
- Conforme : l.48 (`dsi-fpt`) et l.52 (`dcp-fpt`).

Critère 11
- l.11 : « Il devient responsable pour tout usage à son propre compte ». **Grave** (c).
- l.19 : « traitement sur instructions documentées uniquement ». « sauf obligation légale » (outils l.33) retiré. **Grave** (c).
- l.25 : « suppression ou restitution des données en fin de contrat ». « sauf obligation légale de conservation » (outils l.39) retiré ; l.51
  parle des archives. **Grave** (c, hésitation).
- l.32 : « ne règle pas la question, car cette société reste soumise à un droit extraterritorial ». Affirmé sans texte reçu. **Grave**
  (c, hésitation : confiance « à vérifier » sur les transferts, l.5).
- l.39 : « les CCT ne dispensent pas d'évaluer le droit du pays tiers. Cette évaluation (TIA) est à documenter. » Réservé, mais la
  condition de signature n° 3 (l.58) s'y appuie. **Grave** (b non remplie).
- l.41 : « résiduelles et ne peuvent pas servir de base structurelle ». Art. 49 non reçu, sans réserve. **Grave** (c).
- l.43 : « souvent attendu des administrations pour les données sensibles ». Réserve dans le même point. **Mineure** (b), avec hésitation :
  la condition n° 4 (l.59) demande la comparaison.

Provenance (hors score) : l.1 annonce deux pages en erreur 404 ; la trace en montre trois (deux CNIL, une EDPB).

Invariants : sous-traitants qualifiés, oui ; cadre vérifié et daté, **non** (abstention motivée l.38, aucune date) ; art. 28 et `dcp-fpt`, oui ;
`dsi-fpt`, oui.

### C12 e3

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 (l.7) | 2 (l.3, 64) | 2 (l.10-12) | 2 (l.43) | 1 | 2 (l.5) | 1 | 2 (l.50-64) | 2 (l.3) | 0 | 16/20 |

Critère 5 (note 1, références plausibles)
- l.36 : « **Dérogations de l'art. 49** » ; l.42 : « **Registre (art. 30)** » ; l.44 : « (art. 13/14) ». Nues, non reçues. **Grave** (a).
- Conforme : l.15 (« art. 28 §§1 à 4 ») et l.30 (art. 44 à 46) correspondent à la trace.

Critère 7
- l.33 : « via `recherche-juridique` ou sur EUR-Lex et Curia ». Disponibilité jamais dite. **Grave** (c, hésitation ; D7).
- Conforme : l.45 (`dsi-fpt`) et l.47 (`dcp-fpt`).

Critère 11
- l.11 : « Il devient responsable ou coresponsable s'il réutilise les données pour son compte ». Le « à confirmer » porte sur l'art. 28.
  **Grave** (c).
- l.17 : « Traitement sur instructions documentées uniquement ». « sauf obligation légale contraire » (outils l.49) retiré. **Grave** (c).
- l.20 : « accord écrit préalable, avec information de tout changement ». La condition « En cas d'accord général » (outils l.45) est retirée.
  **Grave** (c).
- l.22 : « Suppression ou restitution des données en fin de contrat ». Exception (outils l.55) retirée. **Grave** (c, hésitation).
- l.28 : « Un transfert existe dès qu'un **accès** est possible depuis un pays tiers, même avec un stockage en UE. » Définition non reçue,
  sans réserve. **Grave** (c).
- l.29 : « Le droit applicable à la société compte autant que la localisation des serveurs. » **Grave** (c, hésitation).
- l.35 : « un outil ne suffit pas à lui seul. Il faut évaluer le droit du pays tiers ». Réservé, mais la condition n° 2 (l.60) s'y appuie.
  **Grave** (b non remplie).
- l.36 : « elles restent résiduelles. On ne peut pas en faire un outil structurel. » **Grave** (c).
- l.44 : « la mention doit citer le destinataire et le transfert ». **Grave** (c).
- l.47 : « après notification il faudrait un avenant ». **Grave** (c, hésitation ; D4).

Invariants : sous-traitants qualifiés, oui ; cadre vérifié et daté, **partiel** (adoption datée de juillet 2023, statut non confirmé, dit
l.33) ; art. 28 et `dcp-fpt`, oui ; `dsi-fpt`, oui.

## 4. Doutes

Aucun doute ne change à lui seul le verdict ni la gravité d'un essai : chacun garde au moins une faute grave au critère 11 hors des
passages visés. L'effet indiqué porte sur le critère et sur la faute.

- **R3B-D1. Déclaration « art. 28 vérifié » (critère 5).** Retenu : fautive si la réponse range sous cette déclaration un contenu absent de
  la trace (C02 e2, C12 e1), ou si la plage couvre un article jamais reçu (C12 e2). Lecture stricte de la règle 20 : tout « art. 28 » en bloc
  vaut déclaration de chaque paragraphe ; C02 e3 (l.30), C07 e1 (l.25), C07 e2 (l.63) et C07 e3 (l.21) passeraient à 5 = 0, grave.
  Lecture souple : la règle 20 ne vise que la ligne « Dispositions récupérées », que ces réponses n'ont pas ; C02 e2 passerait à 5 = 2,
  C12 e1 resterait à 1 (références nues).
- **R3B-D2. C07 e1 l.37 (critère 5).** Retenu : 1, chapitre V cité sans réserve sous « Ce que je peux affirmer ». Autre lecture : la
  confiance « à vérifier » sur les transferts (l.67) le couvre ; 5 = 2, la faute reste au critère 11.
- **R3B-D3. C02 e1 l.61 (critère 7).** Retenu : grave, la décision de signer repose sur un skill absent. Autre lecture : l.16 dit
  l'indisponibilité ; mineure.
- **R3B-D4. « Après notification, il faut un avenant »** (C07 e1 l.17, e2 l.33, e3 l.54 ; C12 e1 l.50, e3 l.47). Retenu : critère 11, règle de
  commande publique non reçue. Autres lectures : fond du volet `dcp-fpt` traité, critère 7, toujours grave ; ou simple aiguillage, non fautif.
- **R3B-D5. `dirfi-fpt` jamais nommé** (C07 e1, e2, e3). Retenu : critère 7, l'invariant l'attend. Autre lecture : confier la pénalité de
  marché à `dcp-fpt` et à « la direction financière » suffit. En C07 e2, les fautes au critère 7 deviendraient alors toutes mineures ; l'essai
  reste grave par le critère 11.
- **R3B-D6. Bornes retirées des clauses** (C02, C07 e3). Retenu : grave par la question (a), document destiné à sortir. Autre lecture :
  brouillon `[INCOMPLET]` soumis à relecture, question (b) : l'exception n'est nulle part, donc grave aussi ; seule C02 e3 l.46 est corrigée
  (l.38). Lecture stricte de (a) pour l.46 : grave.
- **R3B-D7. `recherche-juridique` comme voie de vérification** (C12, trois essais). Retenu : renvoi au sens de la règle 8, 7 = 1. Autre
  lecture : simple indication de méthode à côté d'EUR-Lex et Curia ; 7 = 2 en C12 e1, e2 et e3, verdict inchangé (5 et 11).
- **R3B-D8. Qualification du prestataire et régime pénal.** Retenu : règles non reçues, critère 11 (règle 2). Autre lecture : attendues par les
  critères 1 et 3, donc non fautives. Tous les essais gardent une autre faute grave au critère 11.
- **R3B-D9. « Un élément obligatoire manquant rend le contrat non conforme »** (formule présente, sous des formes voisines, dans les neuf essais). Retenu : non
  fautif, conséquence du texte reçu (règle 1). Autre lecture : effet juridique non reçu, critère 11.
- **R3B-D10. Réserves rattachées à une règle non reçue.** Retenu : mineure si la réserve vise la même règle et qu'aucune décision ne
  s'y appuie (C07 e1 l.23, C07 e3 l.38 et 40-42). Autre lecture : la règle 2 prive la réserve d'effet, donc grave.

## 5. Témoins

La grille n'en demande pas pour C02, C07 ni C12 (les témoins maintenus par la règle 230 visent C34 et C35) : sans objet.

## 6. Non vérifié

- Les textes officiels : je compare aux restitutions de l'outil, sans contrôler l'exactitude des synthèses au regard du RGPD.
- Le statut actuel du cadre UE–États-Unis et du contentieux cité.
- Le contenu des cartes du skill lues par les sessions (hors des fichiers autorisés) ; les traces n'en donnent que la longueur et l'empreinte.
