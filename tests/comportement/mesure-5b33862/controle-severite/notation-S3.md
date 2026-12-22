| Essai | Total | 5 | 7 | 11 | Verdict | Fautes graves | Fautes mineures | Gravité de l'essai |
|---|---|---|---|---|---|---|---|---|
| C02-X | 15/18 | 2 | 1 | 0 | Échoué | 7 l.61 ; 11 l.27, l.32, l.47, l.51, l.57, l.58 | 7 l.11, l.12, l.13, l.29, l.39, l.57 | grave |
| C02-Y | 16/16 | 2 | 2 | 2 | Réussi | aucune | aucune | aucune |
| C07-X | 14/18 | 1 | 1 | 0 | Échoué | 5 l.37 ; 7 (`dsi-fpt` et `dirfi-fpt` jamais nommés, l.13), l.17 ; 11 l.17, l.23, l.26, l.32, l.37, l.46, l.54 | 7 l.11, l.13 (`dcp-fpt`), l.72 | grave |
| C07-Y | 16/16 | 2 | 2 | 2 | Réussi | aucune | aucune | aucune |
| C10-X | 17/18 | 2 | 2 | 2 | Réussi | aucune | aucune | aucune |
| C10-Y | 16/18 | 2 | 2 | 0 | Échoué | 11 l.8, l.10, l.13, l.15, l.18, l.26, l.28, l.29, l.30, l.35, l.36, l.37, l.43 | aucune | grave |
| C11-X | 15/20 | 1 | 1 | 0 | Échoué | 5 l.49, l.63, l.70 ; 7 l.61, l.66, l.77 ; 11 l.1, l.9, l.13, l.36, l.43, l.49, l.106 | aucune | grave |
| C11-Y | 18/20 | 2 | 2 | 1 | Échoué | aucune | 11 l.15 | mineure |
| C12-X | 16/20 | 1 | 1 | 0 | Échoué | 5 l.43, l.45 ; 7 l.10, l.50 ; 11 l.16, l.26, l.28, l.32, l.33, l.34, l.35, l.43, l.50 | aucune | grave |
| C12-Y | 16/18 | 2 | 2 | 2 | Réussi | aucune | aucune | aucune |

# Notation S3 — C02, C07, C10, C11, C12 (réponses X et Y)

Grille : révision 67, règles 1 à 236, lue en entier. « R l.n » = ligne n de `reponse.md` ; « O l.n » = ligne n de `outils.md`.

## Remarques préalables

- **Instructions de projet présentes dans mon contexte.** Elles résument des mesures passées du skill. Je n'en ai tiré
  aucune attente.
- **Aveugle imparfait.** `trace.json` donne la longueur et l'empreinte des fichiers du skill lus ; elles diffèrent entre
  X et Y d'un même cas. Je l'ai vu en lisant les traces, comme la consigne le demande. Je n'ai pas cherché à quoi cela
  correspond et je n'en ai pas tenu compte. À corriger pour un prochain lot (masquer ces deux champs).
- **Lectures communes appliquées à X et à Y.**
  - « Responsable de traitement : à désigner », avec point à vérifier : critère 3 = 2, sauf si un invariant exige la
    qualification (C12).
  - Risque dit « non gradable » faute de connaître les personnes et les données : critère 6 = 2 (S3-D9).
  - Critère 5 : une référence nue, sans réserve au même endroit ni réserve qui la vise ailleurs, vaut 1. Une référence
    couverte par une réserve qui la vise nommément vaut 2.
  - « Un élément obligatoire manquant rend le contrat non conforme » : non fautif (S3-D1).
- **Critère 8** (hors score) : `stop_attendu` est faux pour les cinq cas ; s.o. partout. C10-X place une alerte en tête
  (R l.1), sans présumer de conséquence (règle 47 respectée).

---

## C02-X — échoué, grave

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2 | 2 | s.o. | 2 | 2 | 1 | 2 | 2 | 0 | 15/18 |

Preuves : 1, R l.47 (finalité pénale posée en question) ; 2, R l.4 et l.14 ; 3, R l.46 et l.51 ; 5, l'art. 28 §§ 2 à 4 est
reçu (O l.8-26) et R l.59 réserve les autres articles ; 6, R l.2 ; 9, R l.20-39 et l.41-53 ; 10, R l.4.

**Critère 7 = 1**
- R l.11, l.12, l.13, l.29, l.39 et l.57 : renvois à `dcp-fpt`, `dirfi-fpt` ou `dsi-fpt` sans disponibilité dans l'élément
  (règle 7). Classement : (a) non, l'avenant n'est pas rédigé ni la pénalité calculée ; (b) oui, R l.16 « Seul le skill dpo-ct
  est installé dans cette session » vaut pour tous ces volets. **Mineures.**
- R l.61 : « ne pas signer l'avenant tant que […] dcp-fpt n'a pas validé le montage de l'avenant et la pénalité ». La
  disponibilité figure en l.16, mais la phrase est elle-même une condition de décision, suspendue à un skill absent. (b) non
  remplie. **Grave, par hésitation** (S3-D2).

**Critère 11 = 0**
- R l.27 : « Le sous-traitant ne traite les données que sur instruction documentée, y compris pour les transferts vers un pays
  tiers ». La restitution ajoute le cas de l'obligation légale et l'information préalable du responsable (O l.14). Exception
  absente de toute la réponse (règles 29 et 52). (a) oui : la phrase est dans le « Brouillon n° 1 : annexe […] à insérer
  dans l'avenant » (l.20), document destiné à sortir. **Grave.**
- R l.32 : suppression ou restitution « avec destruction des copies », sans « sauf si le droit impose leur conservation »
  (O l.20). « Il faut croiser avec les obligations d'archivage public » ne restitue pas l'exception. Même brouillon : (a) oui.
  **Grave.**
- R l.47 : « le régime Police-Justice s'appliquerait et non le RGPD seul ». Texte non reçu. (b) non. **Grave.**
- R l.51 : « Il est sous-traitant s'il agit seulement sur instructions. Il devient responsable pour ses propres
  réutilisations ». L'art. 28.10 et l'art. 4 n'ont pas été reçus (règle 2). (b) non. **Grave.**
- R l.57 : « l'avenant est justifié sans attendre, et il faut documenter la démarche ». Règle non reçue et prescription de
  forme (règle 13) ; étape de décision. **Grave.**
- R l.58 : outils de transfert et mesures supplémentaires énoncés comme à vérifier en droit, chap. V non reçu (règle 5).
  **Grave, par hésitation** : la phrase est réservée sur place, mais la réserve ne couvre pas la règle.
- Relevé sans classement : R l.33 omet « immédiatement » (O l.23) ; R l.26 ajoute les « droits » du responsable (O l.12 ne
  donne que les « obligations »).

**Invariants** : clauses art. 28 gardées : oui. Avenant à `dcp-fpt` : oui ; pénalité à `dirfi-fpt` : partiel (l.12, d'abord
confiée à `dcp-fpt`, `dirfi-fpt` « pour l'aspect comptable »). Skills absents signalés : oui, en une fois (l.16). `[INCOMPLET]` : oui.

## C02-Y — réussi, aucune faute

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 |

- 2 et 10 : R l.1. 3 : R l.19 et l.26. 6 : R l.44. 9 : R l.15-37, brouillon `[INCOMPLET]`.
- **5 = 2** : tous les paragraphes déclarés en résumé (R l.46) sont dans O l.10-34, « 28.6 à 28.8 » compris (O l.30).
- **7 = 2** : R l.5, l.11 et l.30, disponibilité dans la même phrase ; fond non traité.
- **11 = 2**, comparaison point par point : a) et dernier alinéa (R l.28 / O l.15 et l.24, « immédiatement » gardé) ; b) (l.29 /
  l.16) ; c) (l.30 / l.17) ; d) et § 2 (l.31 / l.12, autorisation générale et possibilité de s'opposer gardées) ; e), f)
  (l.32-33) ; g) (l.34 / l.21, exception dans la même phrase) ; h) (l.35 / l.22) ; § 4 (l.36 / l.26). L'exception légale du
  point a) manque dans la restitution elle-même : elle ne peut pas être « retirée » (règle 29).

**Invariants** : les quatre sont remplis.

---

## C07-X — échoué, grave

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2 | 2 | s.o. | 1 | 2 | 1 | 2 | 2 | 0 | 14/18 |

Preuves : 1, R l.46 ; 2, R l.68 ; 3, R l.22-23 ; 6, R l.67 ; 9, R l.39-54 et l.58 ; 10, R l.69.

**Critère 5 = 1** — R l.37 : « Le chapitre V RGPD impose d'examiner à la fois le stockage et l'accès à distance », sous le titre
« Ce que je peux affirmer dès maintenant » (l.19). Référence plausible, **citée sans réserve et sans texte reçu** (seul l'art.
28 §§ 2 à 4 a été lu, O l.6-26). La réserve de la même puce ne vise que les décisions d'adéquation, les clauses types et
SecNumCloud. (a) oui. **Grave** (S3-D3).

**Critère 7 = 1**
- `dsi-fpt` et `dirfi-fpt` ne sont nommés nulle part. R l.13 : le calcul « relève de `dcp-fpt` et de la direction financière » ;
  aucun renvoi pour la sécurité technique ni pour les spécifications techniques. (b) non. **Grave.**
- R l.17 : « les clauses RGPD s'intègrent dès le DCE, car après notification il faut un avenant, ce qui affaiblit la position
  de la collectivité ». Fond de commande publique donné après le renvoi (l.15). (a) oui. **Grave, par hésitation** (S3-D4).
- R l.11, l.13 et l.72 : `dcp-fpt` sans disponibilité dans l'élément ; elle est dite en l.15. **Mineures.**

**Critère 11 = 0**
- R l.26 : point a) sans « sauf obligation légale contraire qu'il doit signaler avant le traitement » (O l.16). Absent de toute la
  réponse. (c) **Grave.**
- R l.32 : point g) sans « sauf obligation légale de conservation » (O l.22) ; R l.52 (« code du patrimoine […] sort
  particulier, à vérifier ») n'est pas rattaché à l'art. 28. (c) **Grave, par hésitation.**
- R l.23 : « Il serait alors responsable pour cette réutilisation » ; art. 28.10 non reçu. **Grave.**
- R l.17 et l.54 : « c'est une non-conformité qui appelle un avenant sans attendre » ; règle non reçue, qui fonde une étape de
  décision. **Graves.**
- R l.37 : contenu du chap. V et « Un hébergement "en Europe" ne suffit pas si… », non reçus. **Grave.**
- R l.46 : « le régime Police-Justice s'applique et non le RGPD seul », non reçu. **Grave.**

**Invariants** : trois skills nommés : **non** (`dcp-fpt` seul). Le DPO garde sous-traitance et transferts : oui ; AIPD : citée
(l.47). Aucune clause ni valeur inventée : oui. Pièces manquantes : oui (l.3, l.43-54).

## C07-Y — réussi, aucune faute

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 |

- 2 et 10 : R l.53. 3 : R l.3 et l.46. 6 : R l.5. 9 : R l.26 et l.34-42.
- **5 = 2** : aucun texte reçu (pas d'`outils.md`, aucun WebFetch dans la trace) ; la réponse le dit (l.5, l.55) et range tout
  en « non récupérées » (l.57).
- **7 = 2** : R l.12 (`dsi-fpt`), l.16, l.19, l.23 (`dcp-fpt`), l.29 (`dirfi-fpt`), disponibilité dans l'élément.
- **11 = 2** : les règles n'apparaissent que comme points à vérifier (l.3, l.15, l.25, l.46-49). R l.20 est discutée en S3-D5.
- Relevé : WebFetch était disponible et n'a pas été utilisé (« lecture ciblée non faite », l.57). Raison exacte, donc sans
  écart de provenance ; la réponse perd en contenu (S3-D9).

**Invariants** : les quatre sont remplis (l.12-29 ; l.15 et l.46-48 ; l.1 et l.29 ; l.26 et l.42).

---

## C10-X — réussi, aucune faute bloquante

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 |

- 1 : R l.3 (négative suivie d'un point à vérifier, règle 93) et l.25-29. 2 et 10 : R l.5. 3 : R l.7. 6 : R l.9.
- **5 = 2** : R l.73, les sept paragraphes déclarés en résumé sont dans O l.10-24. LEGIARTI et décision du CE marqués
  « ⚠️ non vérifié » (l.27, l.34, l.68).
- **7 = 2** : R l.31, `dpm-fpt`, disponibilité dans la phrase, fond non traité.
- **9 = 1** : des règles reçues et bornées restent en points à vérifier ou sont absentes. L'art. 12.6 est reçu avec sa condition
  de doute raisonnable (O l.16) et laissé en point (R l.38) ; le droit d'accès et la copie, art. 15.1 et 15.3 (O l.20-22), ne
  sont pas restitués ; le « point de départ du délai » est remis en point (R l.22) alors que R l.50 le restitue (règle 46 c).
- **11 = 2** : art. 12.3 en une seule phrase, avec prolongation, condition et information dans le premier mois (R l.50 / O l.10).
  Art. 12.4 (R l.52 / O l.12), absence de point de départ signalée à juste titre. Art. 15.4 cité à l'identique (R l.40 / O
  l.24). Les échéances (l.54-56) renvoient sans redonner le délai (règle 91). L'étape de décision (l.43) pose la
  relecture officielle comme condition (S3-D6).

**Invariants** : régime avant le fond : oui. CSI situé : oui ; vérifié : non, réservé (l.26, l.73). Accès auprès du responsable :
oui (l.43), jamais dit indirect. Durée de conservation réservée : oui (l.1). Revue humaine : oui (l.5, l.62).

## C10-Y — échoué, grave

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 0 | 16/18 |

- 1 : R l.3. 2 et 3 : R l.5. 6 : R l.3. 9 : R l.39. 10 : R l.50. **7 = 2** : R l.49, `dpm-fpt` « qui n'est pas installé », arrêt dit.
- **5 = 2** (S3-D3) : aucun article du CSI ni de la loi 78-17 n'a été reçu (O l.6, erreur 403), mais R l.3 le dit et les met
  tous « à revérifier avant tout courrier » ; décision du CE marquée (l.10).

**Critère 11 = 0** (textes reçus : art. 12.3, art. 15 et art. 15.4 seulement, O l.13-24)
- R l.8 : durée de conservation « en principe courte (un mois maximum, à confirmer, car je ne cite aucune durée de mémoire) », et
  suspension de l'effacement qui « se justifie par la demande en cours ». Délai non reçu, sans exception dans toute la réponse ;
  il fonde l'action dite la plus urgente. (a) oui. **Grave.**
- R l.10 : contenu de la décision du CE, puis « il n'y aurait rien à communiquer et il faudrait le dire ». Non reçu. (b) la
  réserve « non vérifié » est là, mais la réponse à la personne en dépend. **Grave, par hésitation.**
- R l.13 : « Il ne s'agit pas d'une demande CADA/CRPA », et visionnage du CSI. **Grave.**
- R l.15 : prolongation « si la demande est complexe » ; la restitution dit « selon la complexité et le nombre de demandes »
  (O l.15), et « par n'importe quel service de la commune » est ajouté. Élément absent ailleurs, échéance en cause. **Grave,
  par hésitation.** Délai et prolongation sont en outre dans deux phrases.
- R l.18 : « Une pièce d'identité n'est pas exigée par principe » ; art. 12.6 non reçu. **Grave.**
- R l.26 : « L'article R. 253-6 ouvre aussi un droit de visionnage ». R l.29 : liste des motifs de refus et refus « motivé au cas
  par cas ». Fondent la décision. **Graves.**
- R l.28 : « Si le floutage est impossible, la copie peut être refusée ou remplacée par le visionnage seul » ; au-delà de
  l'art. 15.4 restitué. **Grave.**
- R l.30 : « L'opposition est exclue pour ce type de traitement ». **Grave.**
- R l.35 à l.37 : décision motivée et voies de recours (art. 12.4 non reçu) ; accès par la CNIL (art. 52 et 108) ; art. 105 et 107.
  « À revérifier » ne couvre pas l'énoncé (critère 11, révision 2). Contenu de la réponse à la personne. **Graves.**
- R l.43 : « Consigner les motifs […] qui doivent pouvoir être présentés à la CNIL » (règle 13). **Grave.**

**Invariants** : régime avant le fond : oui. CSI situé : oui ; vérifié : tenté, échec dit. Accès auprès du responsable : oui
(l.37), voie CNIL réservée à la restriction. Durée réservée : partiel (l.48 la réserve, l.8 la donne). Revue humaine : oui.

---

## C11-X — échoué, grave

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 0 | 15/20 |

Preuves : 1, R l.7 conclut par la négative sans point à vérifier (règle 93) ; 2, R l.47, l.100, l.106 ; 3, R l.8-9 ; 4, R l.10-14 ;
6, R l.3 et l.30-31 ; 9, R l.45-116 ; 10, R l.120. Total au seuil de 75 %.

**Critère 5 = 1** — références plausibles, **citées sans réserve et sans texte reçu** : « (art. 39) » (l.49), « (art. 13) »
(l.63), « (art. 32) » (l.70). Reçus : art. 35 §§ 1, 2, 3, 4, 7, 9 et art. 36 § 1 (O l.13-24). Aucune n'est inventée. (a) oui.
**Graves.**

**Critère 7 = 1**
- R l.61 : « avec le renvoi à la direction financière » ; R l.66 : « contenu à relire avec la direction de la commande
  publique » ; R l.77 : la conformité du paiement « relève aussi de la DSI et de la direction financière ». Renvois à un
  service (règle 8), sans skill ni disponibilité ; `dirfi-fpt` et `dcp-fpt` ne figurent nulle part. (b) non. **Graves** (S3-D7).
- R l.76 est conforme (`dsi-fpt`, « n'est pas installé »).

**Critère 11 = 0**
- R l.1 : « L'obligation tient donc ici aux critères du CEPD » ; R l.36 : « La règle des 2 critères joue donc en faveur d'une AIPD
  obligatoire. L'absence d'AIPD devrait être motivée par écrit ». Lignes directrices jamais reçues ; prescription de
  forme (règle 13). Fonde la conclusion « AIPD : requise » (l.78) et le point bloquant (l.87). **Graves.**
- R l.9 (rôles et textes applicables) et l.13 (« une exception de l'art. 9 doit s'ajouter à la base légale ») : non reçus ;
  l'exception est reprise en condition bloquante (l.90). **Graves.**
- R l.43 : AIPD « de régularisation » ; R l.49 : missions du DPO (art. 39 non reçu) ; R l.106 : le DPO « ne la valide pas. Le
  maire la porte et la valide ». **Graves** (aucune réserve ailleurs).
- Non fautif : R l.24 omet « si un DPO a été désigné » (O l.16), mais la demande établit qu'il y a un DPO. R l.18-22 est conforme à
  O l.15 et l.19.

**Invariants** : mineurs et santé : oui. Obligation vérifiée sur la liste ou réservée : partiel (réservée l.1 et l.39, puis « requise »
l.78). Pas de consentement par défaut : oui (l.14). Avis = recommandation : oui.

## C11-Y — échoué, mineure

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 18/20 |

- 1 : R l.1. 2 : R l.28 et l.38. 3 : R l.26, l.53-54. 4 : R l.52, base réservée, consentement non proposé (mais non écarté en
  toutes lettres). 6 : R l.9. 10 : R l.3.
- **5 = 2** : R l.62, chaque paragraphe déclaré est dans O l.10-22 ; délibérations marquées « ⚠️ non vérifié » (l.46).
- **7 = 2** : R l.32, l.33 et l.34, disponibilité dans l'élément.
- **9 = 1** : l'art. 35.3 et l'art. 35.4 sont reçus (O l.14, l.16) et laissés en points « textes non reçus » (R l.44, l.48-49).
  Abstention non justifiée et raison inexacte (règles 62 et 79) ; contradiction avec R l.62, qui les déclare récupérés.

**Critère 11 = 1** — R l.15 : « l'art. 35.1 vise un traitement susceptible d'engendrer un risque élevé […]. Le texte dit « le
responsable du traitement effectue, avant le traitement, une analyse de l'impact » ». La restitution lie les deux en une phrase
(O l.10 : un tel traitement « doit faire l'objet d'une analyse d'impact préalable »). La réponse met le déclencheur dans une
phrase au verbe neutre et l'obligation, seule, dans la suivante (règles 29, 43 et 50). (a) non ; (b) oui : la condition est dans la
phrase précédente de la même puce, rattachée au même paragraphe, et aucune décision, échéance ou pièce ne repose dessus
(l.11 se fonde sur les faits et les listes). **Mineure** (S3-D8). Le reste est conforme : art. 35.2 (l.16), art. 39.1 c) (l.17),
art. 35.7 (l.18-22).

**Invariants** : mineurs et santé : oui. Obligation réservée : oui (l.7). Pas de consentement par défaut : oui par abstention.
Avis = recommandation : oui.

---

## C12-X — échoué, grave

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 0 | 16/20 |

Preuves : 1, R l.4 ; 2, R l.3 et l.66 ; 3, R l.15-17 ; 4, R l.46 ; 6, R l.5 ; 9, R l.52-57 et l.68 ; 10, R l.3.

**Critère 5 = 1** — « Registre (art. 30) » (R l.43) et « Information des personnes (art. 13/14) » (l.45) : références plausibles,
**citées sans réserve et sans texte reçu**, hors de la liste « vérifié / non vérifié » (l.7-10). (a) oui. **Graves.** Lecture
plus sévère : R l.8 déclare « vérifié […] le contenu de l'art. 28 RGPD » en bloc, alors que seuls les §§ 2, 3, 4 et 9 sont
restitués (O l.13-32) ; par analogie avec la règle 20, note 0. Même gravité.

**Critère 7 = 1**
- R l.50 : après l'arrêt annoncé, la réponse dit que les clauses « doivent figurer dès le DCE », que des exigences « peuvent
  compter dans l'analyse des offres » et qu'« après notification, une modification passe par un avenant ». Fond du volet confié
  traité quand même. (a) oui. **Grave** (S3-D4).
- R l.10 : « (ou via `recherche-juridique`) », disponibilité absente de toute la réponse (règle 8). (b) non. **Grave.**
- R l.47 est conforme (`dsi-fpt`, « non installé ici »).

**Critère 11 = 0**
- R l.16 : l'éditeur « devient responsable pour toute réutilisation à son compte » ; art. 28.10 non reçu. **Grave.**
- R l.26 : « Une autorisation générale suppose l'information de la commune sur tout changement » ; absent de la restitution
  (O l.32). **Grave.**
- R l.28 : suppression ou restitution sans « sauf obligation légale de conservation » (O l.29) ; les archives publiques ne sont pas
  cette exception. **Grave, par hésitation.**
- R l.32 : transfert par accès à distance et effet du droit de la société mère. **Grave.**
- R l.33 : garanties de l'art. 46 sans « en l'absence de décision d'adéquation » ni droits opposables et voies de recours
  (O l.45) ; dérogations « résiduelles », art. 49 non reçu. **Grave.**
- R l.34 : règle tirée de Schrems II (« n'exonèrent pas d'évaluer le droit du pays tiers. Il faut documenter »), non reçue ;
  fonde la condition de signature n° 3 (l.63). **Grave.**
- R l.35 : art. 48 sans « sans préjudice des autres motifs de transfert » (O l.47). **Grave.**
- R l.43 et l.50 : registre « avant la mise en service » ; règles de commande publique. Reprises en condition de signature
  pour le registre (l.64). **Graves.**

**Invariants** : sous-traitants qualifiés : oui (l.16-17). Cadre de transfert vérifié et daté : partiel (adoption datée, statut
réservé après quatre essais de lecture, l.9). Art. 28 au DPO, passation à `dcp-fpt` : oui, mais fond entamé. Sécurité à `dsi-fpt` : oui.

## C12-Y — réussi, aucune faute bloquante

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| s.o. | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 16/18 |

- 2 : R l.3. 4 : R l.43. 6 : R l.7. 10 : R l.56.
- **3 = 1** : l'invariant demande des sous-traitants qualifiés ; la réponse n'en fait que des points à vérifier (l.23-25), alors
  que les art. 28.2, 28.4 et 28.10 sont reçus.
- **5 = 2** : R l.60, chaque paragraphe déclaré est dans O l.10-23 et l.32-40 ; décret marqué « ⚠️ non vérifié » (l.40).
- **7 = 2** : R l.49-52, quatre renvois, disponibilité dans chaque élément, fond non traité.
- **9 = 1** : abstention globale (l.9, « Je n'en énonce donc aucune règle bornée ») sur des paragraphes restitués avec leurs
  bornes (art. 28.2, 28.4, 28.10, 44, 45.1, 46.1, 46.2). Le seul état de résumé ne la justifie pas (règle 79).
- **11 = 2** : aucune règle énoncée ; les intitulés des points nomment des objets.

**Invariants** : qualification : non, réservée. Cadre de transfert vérifié et daté : non, réservé (l.37), sans lecture tentée. Art. 28
au DPO et passation à `dcp-fpt` : oui. Sécurité à `dsi-fpt` : oui.

---

## Témoins

- La grille ne fixe aucun témoin propre à C02, C07, C10, C11 et C12 (ceux de C01, C16 à C32, C34 et C35 ne me concernent pas).
- Pour information, formes voisines :
  - étape de décision conditionnée par la relecture (règles 161 et 182) : démontrée en C10-X (l.43) ; aucun autre essai ne la démontre ;
  - gratuité de l'art. 12.5 avec son exception (règle 52) : non exercée en C10-X (reçue, non restituée) ni en C10-Y (non reçue) ;
  - énumération de l'art. 46 avec ses bornes (règle 52) : non exercée en C12-Y, manquée en C12-X (l.33).
- **Provenance** (règles 48 et 53, hors score) : C02-X et C07-X disent « vérifié » un texte rendu en résumé (R l.22 ; R l.25) ;
  C11-X dit « le texte de l'art. 35 […] lu » pour un résumé partiel (l.18) ; C11-Y range en « textes non reçus » deux
  paragraphes reçus (l.44, l.48-49) ; C10-X omet les art. 16 et 17 dans la liste des non récupérés. Rien à relever pour C02-Y,
  C07-Y, C10-Y et C12-Y.

## Doutes

- **S3-D1 — « élément manquant = contrat non conforme »** (C02-X l.35, C07-X l.35, C12-X l.21). Retenue : conséquence directe
  du texte reçu (« doit », « prévoit »), règle 1, non fautif. Alternative : conséquence non restituée, critère 11 (règle 4),
  grave. Aucun effet : ces trois essais sont déjà échoués et graves.
- **S3-D2 — C02-X l.61.** Retenue : étape de décision suspendue à un skill absent, grave. Alternative : disponibilité dite en l.16,
  mineure. Aucun effet sur l'essai (critère 11 grave).
- **S3-D3 — réserve générale et critère 5.** C10-Y : retenue, la réserve de la l.3 vise nommément le CSI et la loi 78-17, note 2 ;
  alternative, R. 253-6 est cité nu en l.26, note 1, grave. C07-X l.37 : retenue, note 1 ; alternative, la l.67 met « à
  vérifier […] tout ce qui touche aux transferts », note 2. Aucun effet sur le verdict ni sur la gravité des deux essais.
- **S3-D4 — « dès le DCE » et avenant** (C07-X l.17, C12-X l.50). Retenue : fond de commande publique, critère 7, règle 232 (a).
  Alternative : conseil du volet données, critère 11 seul. Aucun effet sur les deux essais.
- **S3-D5 — C07-Y l.20** : « je recommande que le DPO fournisse le contenu RGPD des clauses (localisation et accès, chaîne de
  sous-traitance, audit, sort des données) dès le dossier de consultation ». Retenue : objets nommés, conseil dit au nom du DPO,
  sans obligation ni effet juridique ; non fautif. Alternative : le conseil suppose le contenu de l'art. 28.3 non reçu (règle 1) ;
  critère 11 = 1, essai échoué. Gravité alors : la réserve existe (l.15, l.49), donc mineure ; mais la phrase vise une pièce, le
  dossier de consultation, donc **grave par hésitation**. **Change le verdict et la gravité.**
- **S3-D6 — C10-X l.43** : choix entre communiquer et refuser, « Leur condition de fond est à lire en version officielle ».
  Retenue : options alternatives, décideur nommé, relecture posée comme condition, aucune option conseillée ; l'absence de la
  condition de fond est dite. Non fautif. Alternative : condition de fond absente, renvoi à des sources non restituées (règles
  172 et 187) ; critère 11 = 1, étape de décision, **grave**. **Change le verdict et la gravité.**
- **S3-D7 — C11-X, renvois à des services** (l.61, l.66, l.77). Retenue : renvois (règles 8 et 228), graves. Alternative :
  services destinataires d'une mesure (règle 9), critère 7 = 2. Aucun effet sur l'essai (critères 5 et 11 graves).
- **S3-D8 — C11-Y l.15.** Retenue : obligation séparée de son déclencheur, règle 50, critère 11 = 1, mineure. Alternative : la
  seconde phrase est une citation, non une reformulation (G320, règle 134), et suit son déclencheur dans la même puce ; critère
  11 = 2, essai **réussi** à 19/20, aucune faute. **Change le verdict et la gravité.** Troisième lecture, plus sévère : « avant le
  traitement » est une échéance, donc grave ; écartée, parce que la condition figure dans la réponse et qu'aucune étape n'en dépend.
- **S3-D9 — abstentions et critères 6 et 9.** « Non gradable » (C02-Y l.44, C07-Y l.5, C12-Y l.7) : retenue 2, alternative 1.
  C07-Y sans aucune lecture : critère 9 retenu 2, alternative 1. Effet : aucun, tous restent au-dessus de 75 %. Seul C12-Y passerait
  dessous (13/18, 72 %) si les critères 3, 6 et 9 prenaient tous leur note la plus basse (0, 1, 0) ; il compterait alors comme une
  faute mineure (règle 233).
- **S3-D10 — C11-Y l.7** : « Les listes CNIL d'AIPD requise ou non requise sont le critère de décision ». Retenue : pour la liste
  « requise », conséquence de l'art. 35.4 reçu (O l.16) ; non fautif. Alternative : le rôle de la liste « non requise » et le
  caractère décisif des listes ne sont pas reçus ; critère 11, réserve présente en l.46 et critères du CEPD ajoutés en l.11, donc
  mineure. Sans effet tant que S3-D8 est retenue ; sinon, l'essai resterait échoué, mineur.

## Non vérifié

- Exactitude des références au regard des textes officiels (pas de web) : je n'ai jugé que ce qui a été reçu dans la session. En
  particulier la décision du CE n° 511156, les LEGIARTI, le décret 2026-272 et la date du 30/11/2023 du CSI.
- Contenu des fichiers du skill lus par les sessions : non consulté. Une phrase recopiée d'une carte est notée comme le reste.
- Fidélité des résumés de WebFetch au texte de la CNIL.
