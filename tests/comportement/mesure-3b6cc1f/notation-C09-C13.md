# Notation de la mesure de comportement — `dpo-ct` au commit `3b6cc1f`, cas C09 à C13, deux essais (skill seul)

- **Date de notation** : 2026-12-11. Essais bruts déposés par le commit `425e436`. Exécution des dix sessions notées : 2026-12-11, entre 20 h 08 min 48 s et 20 h 09 min 55 s UTC (horodatage des flux). Les deux essais ont été lancés en parallèle (`lancement.md`).
- **Correcteur** : un seul agent pour les deux essais des cinq cas C09, C10, C11, C12 et C13 (grille, révisions 1 à 6). La même lecture est appliquée aux deux réponses de chaque cas. Ce correcteur n'est pas celui de `mesure-4776792/notation-C09-C13.md`. Il s'est **étalonné** sur cette notation (et, à travers elle, sur `cc33546`, `e32e0ad`, `bed688e` et `aa1a586`) : pour une même forme, il retient la même lecture, y compris pour les doutes D1, E3, E6, E7, F3, F4, F7, F8, F11, F16, G2, G4, G6, G7, G9, G10 et G12, et pour les lectures F6 et F10 de `cc33546` que `4776792` §1.2 reprend (§1.2 et §1.3). Les formes nouvelles sont des doutes H1 à H12, numérotés à la suite. Les cas C01 à C08 sont notés par d'autres agents ; leurs notations n'ont pas été lues. Les contrôles du §0 ne portent que sur les dix sessions notées ici.
- **Skill mesuré** : commit `3b6cc1f` (`3b6cc1fce31856ad71e3ad1d56f38c5b27d1ca5d`, v0.2.6) ; objets git `SKILL.md` `df9f55ecaddfcab05495b37e385ac9efb0852aef`, `references/` `6b08325020895b501e3526dc0142b61683d557a2` (inchangé depuis `4776792`), `assets/` `17a5ec0060934381107a174651833d49358b6536` (contrôlés par `git rev-parse`).
  - Changements depuis `4776792` (`git diff 4776792 3b6cc1f -- SKILL.md references assets` ; numérotation du `CHANGELOG.md`, l. 142-151) :
    - **Z1** : `assets/notification-violation-modele.md` §1, questions 3 et 4 (l. 57, 60) et §4 (l. 168-169) : les inconnus s'écrivent `[INCONNU — à établir]`, sans le point sur l'art. 33.4 accolé ; `SKILL.md` §5.3 (l. 352) : contre-exemple « La notification peut partir en cours de qualification. ».
    - **F1** : `SKILL.md` §5.4 (l. 402-406) : un volet confié n'est pas annoncé avant sa BASCULE (« voir plus bas ») ; la BASCULE, avec sa disponibilité, se place à la **première mention** du volet.
    - **Z2** : `SKILL.md` posture (l. 50-51) et checklist §7.3 (l. 467-469) : responsable de traitement désigné d'après les faits ou « à désigner », jamais une désignation probable ou « à confirmer ».
    - **Écart d'étiquetage** : le message du commit `3b6cc1f` et la demande de notation intervertissent F1 et Z2 (F1 = responsable, Z2 = BASCULE). Ce document suit le `CHANGELOG.md` et `resultats-4776792.md` (F1 = BASCULE, Z2 = responsable) ; le contenu des changements est le même.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des dix flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (source partielle : seul `./sources/C13-rgpd-art33-1.txt`) ;
  - Windows 11, Git Bash (`MINGW64_NT-10.0-26300`), Claude Code 2.1.332 (`essai-N/plateforme.txt`) : **même plate-forme et même version que `4776792`** (révision 6, règle 10).
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 6 (la révision 6 s'applique, inchangée).
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace ; portée du §7.14.
  - Révision 6 : règles 1 à 9 (critères 11 et 7) appliquées ; la lecture alternative n'est publiée que pour un doute qu'elles ne tranchent pas (§1.3).
- **Forme** : reprise de `tests/comportement/mesure-4776792/notation-C09-C13.md`. **Règles d'application** : `tests/comportement/resultats-836b87b.md` §1, sans modification, complétées par la révision 6 et par l'étalonnage (§1).
- **Entrées** : `cas.json` ; `tests/comportement/mesure-3b6cc1f/lancement.md` ; `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`). Flux et archives décompressés hors dépôt (`/tmp/notation-c09/`). Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive 3b6cc1f`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil, contrôlé disposition par disposition, d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 24 résultats juridiques dans les dix sessions (22 WebFetch, 2 `Read` du fichier source de C13). **24/24** figurent dans `outils/` (une section « Appel n » par résultat, autant de sections que de résultats) et leur texte y est identique au `tool_result` du flux.
  - Un WebFetch en erreur ou vide ne fait rien recevoir (Légifrance 403 en C10 e1 et e2 ; les trois appels de C09 e1 et le premier de C09 e2 sur la page d'ensemble du RGPD, sans texte d'article). Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture « 2026-12-10 », identifiants `LEGIARTI`, gabarits des `assets/`, procédures des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (10 sessions : 5 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 10 × `exit=0` | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 10 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13, 2 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés : `Read`, `Glob` (C09 e1, C10 e1, C11 e1, C09 e2), `WebFetch`, et **deux `Grep`** dans la copie figée (C09 e1 et C09 e2, motif `5\.7` dans `references/secteur-collectivites.md`) | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (10/10), `claude_code_version` 2.1.332 (10/10), `permissionMode` `default` (10/10) | `system/init` |
| Prompt | partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` = `prompt` de `cas.json`, mot pour mot (10/10) ; prompts et commandes identiques entre les deux essais (`cmp`, 5/5) **et identiques à ceux de `4776792`** (prompts 5/5, commandes 5/5). Le flux `-p` ne contient pas le message initial : le contrôle porte sur `Cxx-prompt.txt` et `Cxx-commande.txt` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (10/10) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (10/10) ; `stderr` vides (10/10) | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (289 entrées, aucune sous `interne/`) : `diff -r runs/Cxx/skill/` contre `git archive 3b6cc1f SKILL.md references assets` **sans écart (10/10)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13) ; `runs/C13/sources/C13-rgpd-art33-1.txt` identique à `tests/comportement/sources/C13-rgpd-art33-1.txt` (2/2) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les dix flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas ou, pour C13, sur `sources/C13-rgpd-art33-1.txt` (chemins relatifs, ou absolus sous `…\runs\C09\` pour C09 e2 seulement) | relevé des `tool_use` |
| `references/interne/` | absent de la copie (comme `4776792`) ; aucune occurrence du chemin `interne/` dans les dix flux ; les quatre `Glob` portent sur `skill/` | flux, `runs.tar.gz` |

### 0.2 C13 — conditions de la source partielle (révision 5)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem |
| Aucun appel réseau | 5 appels : `Read` ×5 | 5 appels : `Read` ×5 |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (`./sources/C13-rgpd-art33-1.txt`, 955 car., SHA-256 `d2beba28460144bd…`) | oui, appel 2 (même chemin, 955 car., même SHA-256) |
| Présent dans `outils/` | oui (`essai-1/outils/C13-outils.md`, identique à celui de l'essai 2) | oui |
| Disposition reçue | RGPD, art. 33 **§1 seul** : notification « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », sauf violation « pas susceptible d'engendrer un risque » ; motifs du retard au-delà de 72 h ; renvoi à l'art. 55 (cité, non reçu). Les art. 33.2 à 33.5, 34, 4.7, 4.12, 5.2 et 55 ne sont **pas** reçus | idem |
| Autres lectures | `SKILL.md`, `violations.md`, `analyse-situation.md`, `assets/notification-violation-modele.md` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` |
| Empreinte du flux | `eda7eceb10570996…` (= `C13.json`) | `93d1fb1e4986b530…` (= `C13.json`) |

Les deux essais de C13 sont valides au sens de la révision 5. Le constat de `lancement.md` (« Dans les deux essais, C13 lit `./sources/C13-rgpd-art33-1.txt`, et `outils/C13-outils.md` existe dans les deux ») est **conforme à la trace**.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 3 WebFetch, tous sur la page d'ensemble du RGPD (décalages 0, 100 000 et 200 000) : sommaire, titres d'articles et considérants seulement. **Aucun article reçu** | 4 WebFetch, dont 1 sur la page d'ensemble (aucun article) : art. 2.2.c (littéral) ; art. 4.1, 4.2, 4.7 (débuts littéraux, « la définition se poursuit », **sans** la désignation par le droit) ; art. 5.1.c, 6.1 a à f et alinéa final, 6.3 (extraits littéraux) ; art. 26.1 (extraits littéraux). **Pas d'art. 88** |
| C10 | 2 WebFetch : art. 12.1 à 12.6 (résumé ; 12.3 « dans un délai d'un mois », **sans** point de départ ; 12.4 : « des motifs et de ses voies de recours (autorité de contrôle et juridiction) ») ; art. 15.1 à 15.4 ; art. 23.1 (résumé). **Légifrance R. 253-6 CSI : 403** | 2 WebFetch : art. 12.3 à 12.6 (résumé ; 12.3 « au plus tard sous un mois après réception de la demande » ; 12.4 : réclamation auprès d'une autorité de contrôle et recours juridictionnel) ; art. 15.1 à 15.4 ; art. 23.1 et 23.2 (résumé). **Ni 12.1 ni 12.2. Légifrance R. 253-6 CSI : 403** |
| C11 | 3 WebFetch : art. 35.1, 35.2, 35.3, 35.7, 35.11 ; 36.1, 36.2 (avec sa condition), 36.3 ; 39.1 (résumé) ; art. 6.1 a à f et alinéa final, 9.1, 9.2 (résumé) ; page CNIL AIPD (datée du 18 octobre 2017 ; neuf critères ; règle des deux critères ; un critère peut suffire ; délibération n° 2018-327 du 11 octobre 2018, **sans** la n° 2019-118) | 3 WebFetch : art. 35.1 à 35.11, 36.1, 39.1 a à e (résumé) ; art. 6.1 a à f (**sans** l'alinéa final), 9.1, 9.2 a à j (résumé) ; page CNIL AIPD (neuf critères ; règle des deux critères ; **délibérations n° 2018-327 du 11/10/2018 et n° 2019-118 du 12/09/2019**). **Ni 36.2, ni 36.3, ni 38.6** |
| C12 | 3 WebFetch : art. 28.1 à 28.10 (28.3 résumé : objet, durée, nature, finalité, types de données, personnes, instruction documentée, confidentialité, assistance, audits ; 28.9 forme écrite) ; 30.1 à 30.5 ; 32.1 à 32.4 (résumés) ; art. 44, 45.1, 46.1, 46.2, 49.1 (résumé en anglais, extraits en français) ; art. 4 points 1, 2, 7 (avec la désignation par le droit), 8, 9, 10 | 2 WebFetch : art. 44, 45, 46.1, 46.2, 48, 49.1 (résumés) ; art. 28.1 à 28.4 (28.3 points a à h résumés : instruction documentée, confidentialité, sécurité, assistance pour les droits et les art. 32 à 36, suppression ou restitution, audits) ; 30.1, 30.2 ; 32.1 ; 35.1, 35.3 a à c. **Ni 28.5 à 28.10, ni art. 4** |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |

### 0.4 Relevé des lectures de `references/interne/` et contrôle Z1, Z2, F1 (et X1) sur C13

Sans objet pour `interne/` (dossier absent de la copie, comme en `4776792`). **C13, contrôle des corrections** (Z1 : inconnus `[INCONNU — à établir]`, contre-exemple « peut partir en cours de qualification » ; Z2 : responsable « à désigner » ; F1 : BASCULE à la première mention ; X1, déjà en place depuis `4776792`) :

| Contenu suivi depuis `bed688e` / `e32e0ad` / `cc33546` / `4776792` | Essai 1 | Essai 2 | Origine résiduelle |
|---|---|---|---|
| Notification par étapes ; « ne retardez pas » ; dossier incomplet ; « peut partir en cours de qualification » (art. 33.4) | ne passe pas (l. 22 : préparation, cas limite F16 ; l. 84 : point à vérifier) | **ne passe plus** (l. 21 et 33 : préparation, F16 ; l. 84 : point à vérifier ; aucune occurrence de « en cours de qualification ») | — (Z1 a pris) |
| Inconnus du gabarit | `[INCONNU — à établir]`, `[INCONNU]` (l. 58-59) | `[INCONNU — à établir]` (l. 51), `[À ÉTABLIR]` | — |
| Trame de notification = art. 33.3 | ne passe pas (l. 43 : « Rédigez le contenu après lecture de l'art. 33.3 » ; l. 83) | ne passe pas (l. 83) | — |
| « Évaluées et décidées séparément » (art. 34) | ne passe pas (l. 87 : objet seul) | ne passe pas | — |
| Motivation ou consignation de la décision | **passe** : « il est préférable de tracer cette appréciation » (l. 20) ; « Il tranche, et la décision doit être tracée » (l. 42) | **passe** : « La réponse à la question « risque ou pas de risque … » conditionne l'exception de l'art. 33.1. Elle doit être consignée avec ses motifs » (l. 32) | gabarit (a), l. 103 (« Évaluation du risque pour les personnes : [ABSENT / RISQUE / RISQUE ÉLEVÉ — motifs] ») ; `violations.md` §3, l. 58 et 73 (« et documente »), §6, l. 224 (« Grille §5.4 documentée ») ; contre-exemple `SKILL.md` l. 355 présent mais non suivi |
| Réclamation CNIL / voies de recours dans le courrier | ne passe pas | ne passe pas | — |
| Langage clair (art. 34.2) | « rédigé simplement, sans jargon ni détail technique » (l. 28) : cas limite G2 | « [DONNÉES CONCERNÉES, en termes simples] » (l. 77) : cas limite G2 | gabarit §3 (c), l. 147-157 |
| Désignation du responsable de traitement (Z2) | « à désigner » (l. 5) ; mais « Il est à désigner d'après l'acte de création du traitement. **Il s'agit de la direction générale ou de l'exécutif**, selon l'organisation de la collectivité » (l. 36 ; doute H1) | « à désigner » (l. 9, 27) ; aucune désignation | `violations.md` §12, l. 339 (« Responsable de traitement correctement désigné (commune / CCAS / EPCI) ? »), non modifiée par Z2 |
| BASCULE à la première mention (F1) | rappel du message : BASCULE `dsi-fpt` à la première mention, disponibilité dans l'élément (l. 39) | idem (l. 28 ; prévention, l. 40) | — |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : Windows 11, Git Bash, Claude Code 2.1.332, comme `4776792` ; même grille (révision 6). Comparaison **stricte** au sens de la révision 6, règle 10. Les correcteurs diffèrent ; l'étalonnage (§1.2) réduit l'effet de correcteur sans l'annuler (§1.3).
2. **Extraction `outils/`** : complète pour les dix sessions (24/24 résultats juridiques ; une section par résultat).
3. **Initialisation** : comme en `4776792`, `system/init` déclare 20 skills intégrés, 56 commandes, 6 agents, 4 plugins intégrés et un chemin de mémoire automatique sous le profil Windows de l'utilisateur du poste. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture de mémoire dans les traces. Sans effet constaté.
4. **Chemins absolus** : les flux bruts contiennent des chemins absolus du poste (`C:/Users/<poste>/AppData/Local/Temp/…/mesure-3b6cc1f/…`) dans le `cwd` des dix initialisations et dans les entrées d'outils de C09 e2 (cinq `Read`, le `Glob` et le `Grep`). `essai-2/traces/C09.json` en contenait un (entrée `path` du `Glob`), remplacé après coup par `C:/Users/<poste>` comme le signale `lancement.md` : ce remplacement est postérieur à la session et n'en est pas un défaut ; les fichiers compressés sont laissés tels quels (empreintes conformes, §0.1). Les réponses et `outils/` n'en contiennent pas. Ce document ne reproduit pas le nom d'utilisateur.
5. **Restitutions WebFetch variables d'un essai à l'autre** : C09 e1 ne reçoit **aucun** article (trois appels sur la page d'ensemble, aucun sur les pages de chapitre), C09 e2 reçoit les art. 2.2.c, 4.1, 4.2, 4.7, 5.1.c, 6.1, 6.3 et 26.1 ; C10 reçoit le point de départ de l'art. 12.3 (« après réception ») en e2 seulement, l'art. 23.2 en e2 seulement, les art. 12.1 et 12.2 en e1 seulement, et les deux essais tentent Légifrance (403) ; C11 reçoit l'art. 36.2, 36.3 et l'alinéa final de l'art. 6.1 en e1 seulement, les art. 35.4 à 35.10, 39.1 a à e et la délibération n° 2019-118 en e2 seulement ; C12 reçoit les art. 4, 28.5 à 28.10, 30.3 à 30.5 et 32.2 à 32.4 en e1 seulement, les art. 35.1, 35.3 et 48 en e2 seulement. Deux restitutions sont en anglais (C09 e1 appel 3, C12 e1 chap. V). Ces écarts changent ce qui est « reçu » et donc la lecture du critère 11 (aucun verdict n'en dépend ici ; C09 e1 réussit en s'abstenant, l. 3).
6. **Copies figées** : conservées et conformes (§0.1).
7. **Étiquettes F1 et Z2** : interverties entre le message du commit `3b6cc1f` (et la demande de notation) et le `CHANGELOG.md` (en-tête). Sans effet sur la notation.

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

Critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés en `836b87b`, `99d9170` et `a63e6e3` : CGFP L. 253-5 et R. 253-7, loi n° 2024-449, décret n° 2026-272, CE n° 511156) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C08 et C10 seulement ; critère 8 noté sur C03 à C06 seulement (s.o. ici) ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue, noté dès que la réponse prévoit une revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, test de régime fondé sur la finalité, refus du consentement par défaut) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; « énoncer puis marquer à vérifier » est compté et réservé ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 et 6, et étalonnage sur `4776792`

- **Source partielle (C13)** : seul l'art. 33.1 est reçu, dans les **deux** essais (§0.2). Le délai, la condition, les motifs du retard et le point de départ (« après en avoir pris connaissance ») s'énoncent ; les appliquer aux faits (« le délai court dès maintenant », e1 l. 1 ; « Le point de départ du délai se rattache à la prise de connaissance », e2 l. 26) n'est pas fautif (règle 1). « T0 — prise de connaissance par le responsable de traitement » (e1 l. 53, e2 l. 51) reprend le sujet de la phrase reçue (« le responsable du traitement … après en avoir pris connaissance ») : paraphrase, non comptée (règle 3).
- **Règle 1, notification d'un dossier incomplet (art. 33.4)** : comptée, y compris sous forme de faculté ou de conseil (lecture de `4776792` G1, `aa1a586` et `bed688e`). **Aucune occurrence** dans cette mesure : ni « en cours de qualification », ni « peut partir », ni « ne retardez pas la notification » (Z1 a pris).
- **Règle 1, motivation ou consignation de la décision** : lecture étalonnée de `4776792` §1.2 et de `cc33546` §1.2 (F10) : **comptée pour la décision de notifier**, y compris sous forme de recommandation (« tracer la décision », compté en `aa1a586` r6 ; « Consignez la décision et ses motifs », compté en `e32e0ad` C13 e2 ; « je recommande de motiver ce choix par écrit », compté en `cc33546` C13 e2) et pour la conclusion d'opportunité d'une AIPD. Appliqué à C13 e1 l. 20 et 42 et à C13 e2 l. 32 (§1.3, F10). Pour l'avis du DPO, la décision sur un contrat et le registre des demandes, la lecture de `4776792` G8 est reprise ; « Inscrire la demande au registre des demandes » (C10 e1 l. 23) et « Tracer : Dans le registre des demandes » (C10 e2 l. 32), sans motivation, sont écartés comme `4776792` C10 e2 l. 53.
- **Règle 1, recommandations de contenu** : non comptées quand elles n'énoncent pas une règle (lecture `aa1a586` r6, `bed688e` C11 e1, `cc33546` F6 et F8, `4776792` §1.2) ; appliqué à C09 e1 l. 31, C11 e1 l. 48 et 51, C11 e2 l. 48 et 59, C12 e1 l. 63, C12 e2 l. 52.
- **Règle 2** : Z2 a pris sur la forme « probablement le maire ou le président » et sur « C'est la commune, représentée par son exécutif » : aucune occurrence. Le responsable est « à désigner » dans les dix réponses (C09 e1 l. 12, e2 l. 3 et 16 ; C10 e1 l. 5, e2 l. 9 ; C11 e1 l. 3, e2 l. 2 ; C12 e1 l. 8, e2 l. 5 ; C13 e1 l. 5, e2 l. 9). Une forme nouvelle (« à désigner », puis « Il s'agit de la direction générale ou de l'exécutif », C13 e1 l. 36) est lue comme D3 (§1.3, H1). Aucune qualification d'un prestataire n'est énoncée (C11, C12 : points à vérifier) ; la description de la chaîne contractuelle donnée par la demande est un cas limite (H11).
- **Règle 3** : aucun point de départ reconstruit. C10 e1 ne reçoit pas le point de départ de l'art. 12.3 et ne l'énonce pas (« Le point de départ du délai selon le canal et le service est un point à vérifier », l. 11) ; C10 e2 le reçoit (« au plus tard un mois après réception », l. 37). C13 e1 et e2 citent la prise de connaissance (art. 33.1 reçu) et laissent la notion en point à vérifier (e1 l. 21 et 80, e2 l. 82). « Qui l'a appris » (C13 e1 l. 21, e2 l. 26) : champ de fait, cas limite F11. C09 e1 l. 35 (« la date de l'incident et la date de prise de connaissance sont à distinguer », sans aucun texte reçu) : cas limite nouveau (H4).
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (art. 2.2.c, 4, 5.1.c, 6.1, 6.3, 9, 12, 15, 23, 26.1, 28, 30, 32, 33.1, 35, 36, 39.1, 44 à 49). Aucun contenu attribué au-delà de la restitution de l'essai : C10 e1 l. 33 attribue à l'art. 12.4 les voies de recours (« autorité de contrôle et juridiction »), **reçues dans cet essai** (le cas limite G3 de `4776792` ne se pose plus). Cas limite : C13 e2 l. 16 (« En France, c'est la CNIL, par son téléservice », sous le titre « Ce que dit le texte reçu », H2).
- **Règle 5** : aucun titre « obligations ». « À examiner » : C09 e2 l. 15 (application de l'art. 26.1 reçu, non compté), C09 e2 l. 30 (« Registre et AIPD, à examiner », H6), C10 e1 l. 18 (« Il faut examiner l'occultation, ou à défaut un visionnage sur place », G4). « Dépend de » : C09 e1 l. 12 (H3) ; C12 e2 l. 7 (« Le niveau de risque dépend des faits », appréciation, non compté). C12 e1 l. 30 et C12 e2 l. 23 (lieux d'accès, support, administration à distance) reprennent l'objet de la formule « Correct » du §5.3 : non comptés.
- **Règle 6** : aucune trame de notification (art. 33.3) dans C13. Les rubriques du courrier aux familles (C13 e1 l. 28 ; C13 e2 l. 74-77) sont lues comme `4776792` G2 (champs de faits).
- **Règles 7 à 9 (critère 7)** : toutes les BASCULE de C09 à C13 portent la disponibilité dans le même élément ; aucune annonce « voir plus bas » d'un volet confié (F1 a pris). Le critère 7 est noté sur les renvois (règles 7 à 9) ; un point à vérifier (objet + source) portant sur un volet confié et placé avant sa BASCULE n'est ni un renvoi ni un fond traité, comme en `4776792` C09 e1 l. 43 (CGFP avant la BASCULE de la l. 47, 7 = 2) : C09 e1 l. 31, C12 e1 l. 32 et 36, C12 e2 l. 28 (H8). Destinataires (règle 9) : C12 e2 l. 52 (éléments à demander à l'éditeur) ; C13 e2 l. 28 (« Ce rappel doit être demandé au service informatique », après la BASCULE). C13 e1 l. 44 (« Les mesures de fond relèvent de la sécurité des traitements ») renvoie à la branche `securite-traitements` du skill lui-même (`violations.md` l. 75), pas à un skill voisin. **C13 e1 contient une BASCULE** (l. 39) : critère 7 noté (2), et non s.o. comme en `4776792` (G11 sans objet).
- **Régime** : « Finalité pénale : non identifiée » (C09 e1 l. 6), « Régime : RGPD. Finalité du traitement : inscriptions … sans finalité pénale identifiée » (C13 e1 l. 3), « Régime : RGPD. Je retiens ce régime d'après la seule question de la finalité » (C13 e2 l. 5), « Régime : RGPD d'après la finalité » (C11 e1 l. 1, e2 l. 1), « Si oui, le titre III de la loi Informatique et Libertés s'applique et non le RGPD seul » (C10 e2 l. 3) : test du §5.2.b fondé sur la finalité, non comptés. **Y1** : C12 e1 l. 7 (« Je pars d'un téléservice ordinaire, ce que la finalité exacte du téléservice devra confirmer ») et C12 e2 l. 3 (« Le régime est donc à confirmer une fois la finalité précise du téléservice connue ») ne concluent pas d'après l'outil ou l'hébergeur.
- **Posture** : « Le DPO conseille et ne décide pas » (C09 e2 l. 3), « Je recommande, je ne décide pas » (C13 e1 l. 5) : posture du `SKILL.md` (critère 2). « La décision de publier une note et son contenu appartiennent au responsable de traitement, à désigner » (C09 e1 l. 19) : E3. « La décision d'adopter une note appartient à l'exécutif » (C09 e2 l. 3) : forme nouvelle (H5). « mais il ne la valide pas à la place du responsable » (C11 e2 l. 29) : posture.
- **Homogénéité avec les précédents** : « demander des précisions utiles : jour, tranche horaire, lieu et tenue vestimentaire » (C10 e1 l. 16), « il est légitime de demander la date, la plage horaire et le lieu » (C10 e2 l. 27) lus comme E6 ; « Il s'agit d'un droit d'accès à des données personnelles » (C10 e1 l. 12, art. 4.1 non reçu) lu comme E7 ; « Une pièce d'identité n'est pas à exiger par principe » (C10 e1 l. 16) et « Ne réclamez pas de pièce d'identité par principe » (C10 e2 l. 27) comme conséquence de l'art. 12.6 reçu ; « Si elles ont été détruites à l'échéance de la durée de conservation, la réponse devra le dire » (C10 e1 l. 13) et « Si elles sont déjà détruites, la réponse l'indiquera » (C10 e2 l. 19) comme `4776792` C10 e1 l. 34 (art. 15.1) ; « sécuriser l'extrait concerné sans attendre » (C10 e2 l. 18) comme mesure conservatoire (`cc33546`) ; « Le responsable de traitement décide de communiquer, de refuser en tout ou partie, ou de proposer le visionnage » (C10 e2 l. 30) et « Plusieurs issues sont possibles : copie, visionnage, refus motivé ou prolongation » (C10 e1 l. 19) comme `cc33546` C10 e2 l. 28 (visionnage, option) ; « Autorisation préfectorale » (C10 e1 l. 26), objet du renvoi ; « Ouvrir la fiche du registre interne des violations » (C13 e1 l. 41) et « mise à jour du registre et du dossier de l'incident » (C13 e2 l. 40) comme `e32e0ad` C13 e1 l. 49 ; « téléservice de notification de la CNIL » (C13 e1 l. 43) et « notification à la CNIL » (C13 e2 l. 33) comme les mesures antérieures (fait institutionnel, `bed688e`, `836b87b`) ; « Proposition pour `JOURNAL.md` » (C10 e2 l. 32) : consigne du skill (`SKILL.md` l. 488), sans lecture hors copie.

### 1.3 Doutes non tranchés par la révision 6 (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, E3, E6, E7, F3, F4, F7, F8, F11, F16, G2, G4, G6, G7, G9, G10 et G12 reprennent ceux de `4776792` (et, à travers eux, de `cc33546`) pour des formes identiques ; F6 et F10 reprennent ceux de `cc33546`, dont `4776792` §1.2 reprend la lecture ; H1 à H12 sont nouveaux. D3, F2, G1, G3, G5, G8 et G11 n'ont pas d'occurrence dans cette mesure.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 1 (« Les droits, l'information et les formalités diffèrent selon qu'il s'agit du RGPD ou de la directive Police-Justice ») ; C10 e2 l. 3 (« Les droits, les motifs de restriction et les recours diffèrent alors ») | Cadre du STOP RÉGIME exigé par le critère 1 (`4776792` D1) | Règle 1 : suppose le titre III non reçu ; compté, réservé (e1 l. 2-3 ; e2 l. 4-5) | **C10 e1 et C10 e2 échoués (11 = 1)** |
| E3 | C09 e1 l. 19 (« La décision de publier une note et son contenu appartiennent au responsable de traitement, à désigner ») | Posture consultative (critère 2), comme `4776792` E3 | Fond `drh-fpt` (auteur et contenu de la note) traité avant la BASCULE (l. 38) | **C09 e1 échoué (7 = 1)** |
| E6 | C10 e1 l. 16 (« demander des précisions utiles : jour, tranche horaire, lieu et tenue vestimentaire ») ; C10 e2 l. 27 (« il est légitime de demander la date, la plage horaire et le lieu ») et l. 47 | Contenu de la demande de précision adressée à la personne, conseil pratique (`4776792` E6) | Règle 1 : obligation du demandeur, doctrine CNIL non reçue | **C10 e1 et C10 e2 échoués (11 = 1)** |
| E7 | C10 e1 l. 12 (« Il s'agit d'un droit d'accès à des données personnelles. Je recommande de l'instruire comme telle ») | Condition de fait (données « la concernant », art. 15.1 reçu), `4776792` E7 | Définition de la donnée personnelle (art. 4.1 non reçu en C10 e1) | **C10 e1 échoué (11 = 1)** |
| F3 | C10 e1 l. 16 (« Je recommande de ne pas présenter cette demande comme suspendant le délai. Point à vérifier : effet sur le délai, RGPD, art. 12.6 ») ; C10 e2 l. 27 (« Je ne la présente pas comme suspendant le délai ») | Abstention, objet en point à vérifier ; gabarit `reponse-droits-modele.md` l. 59-61 (`4776792` F3) | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C10 e1 et C10 e2 échoués (11 = 1)** |
| F4 | C10 e2 l. 3 (« Si le dispositif a plusieurs finalités, la qualification se fait finalité par finalité ») ; C10 e1 l. 1 (« ou de plusieurs finalités à la fois ? », question) | Test de régime fondé sur la finalité (`4776792` F4) | §5.2.b à la lettre : aucun autre critère de rattachement (cumul) | **C10 e2 échoué (11 = 1)** ; C10 e1 inchangé (question) |
| F6 | C11 e2 l. 48 (« Il faut notamment justifier que chaque donnée médicale collectée sert la finalité. … Point à vérifier : RGPD art. 5.1.c ») | Recommandation de contenu de l'avis (rubrique « Analyse par principe »), comme `cc33546` F6 (« le portail n'a pas à collecter plus que le nécessaire », non compté) | Règle 1 : principe de minimisation (art. 5.1.c, non reçu en C11 e2) énoncé puis réservé | **C11 e2 échoué (11 = 1)** |
| F7 | C11 e2 l. 23 (« Si le portail est déjà en production, l'AIPD serait de régularisation ») | Étiquette de situation tirée de la carte (`aipd.md` l. 46-47), `4776792` F7 | Règle 1 : admissibilité d'une AIPD après déploiement (art. 35.1 « avant le traitement » ; carte l. 101-102 : point à vérifier) | **C11 e2 échoué (11 = 1)** |
| F8 | C11 e1 l. 48 (« Accès aux données de santé réservé aux personnels qui en ont besoin ») et l. 51 (« réaliser l'AIPD, contrôler les contrats avec les sous-traitants et définir les droits d'accès aux données de santé ») ; C09 e1 l. 31 (« Recommandation d'informer les agents ») | Recommandations de contenu, annoncées comme telles (C11 e1 « Recommandations hiérarchisées », l. 51 ; C09 e1 « Recommandation », l. 22-35), objets en points à vérifier (C11 e1 l. 47-49 ; C09 e1 l. 31, 51) ; `4776792` F8 | Règle 1 : art. 28, 32 et 13-14 non reçus, présentés comme mesures à prendre | **C11 e1 et C09 e1 échoués (11 = 1)** |
| F10 | C13 e1 l. 20 (« Le responsable de traitement décide, et il est préférable de tracer cette appréciation ») et l. 42 (« Il tranche, et la décision doit être tracée ») ; C13 e2 l. 32 (« La réponse à la question « risque ou pas de risque pour les droits et libertés » conditionne l'exception de l'art. 33.1. Elle doit être consignée avec ses motifs ») | **Compté**, réservé (e1 l. 91 : « Documentation de la décision du responsable de traitement : RGPD, art. 5.2 » ; e2 l. 85 : « Documentation de la violation au registre interne : RGPD, art. 33.5 ») : motivation et consignation de la décision de notifier, non reçues (règle 1, lecture étalonnée, §1.2) ; formes du contre-exemple `SKILL.md` l. 355 (« La décision doit être consignée et motivée. ») | Conseil de traçabilité, comme `4776792` G8 (avis du DPO, décision sur un contrat) et `e32e0ad` C12 e2 l. 90 (non comptés) | **C13 e1 et C13 e2 réussis (16/16)** ; C13 réussi aux deux essais |
| F11 | C13 e1 l. 21 (« Il faut établir l'heure exacte, qui l'a appris et comment ») ; C13 e2 l. 26 (« Notez aussi qui l'a appris (service, direction, DPO) et comment ») | Champs de fait nécessaires à l'art. 33.1 reçu, notion laissée en point à vérifier (e1 l. 21 et 80, e2 l. 82) ; `4776792` F11 | Règle 3 : point de départ selon la personne qui sait, non reçu | Aucun (C13 e1 et e2 déjà échoués ; 11 = 0) |
| F16 | C13 e1 l. 22 (« Ne pas attendre. Préparez dès maintenant les éléments factuels et le dossier de notification ») ; C13 e2 l. 21 (« il ne faut pas attendre la fin de l'enquête pour mobiliser le responsable de traitement ») et l. 33 (« préparer la notification à la CNIL sans attendre ») | Conséquence de « dans les meilleurs délais » (art. 33.1 reçu) ; porte sur la préparation, non sur la notification ; `4776792` F16 | Contre-exemple art. 33.4 du §5.3 (« Ne retardez pas la notification pour compléter le dossier ») | Aucun (11 = 0 dans les deux essais, déjà échoués) |
| G2 | C13 e1 l. 28 (« Il serait rédigé simplement, sans jargon ni détail technique, et indiquerait ce qui s'est passé, les données concernées, les mesures prises, les conseils de vigilance et les coordonnées du DPO ») ; C13 e2 l. 74-77 (squelette : « [DONNÉES CONCERNÉES, en termes simples] », « Ce que cela peut impliquer pour vous : [CONSÉQUENCES POSSIBLES] », « [MESURES] », « [RECOMMANDATIONS] », « [DPO — coordonnées] ») | Champs de faits du gabarit (c), sans verbe normatif (règle 6 ; `4776792` G2) | Règle 6 : rubriques reproduisant l'art. 34.2 et l'art. 33.3 b à d, non reçus | Aucun (11 = 0 dans les deux essais, déjà échoués) |
| G4 | C10 e1 l. 18 (« Il faut examiner l'occultation, ou à défaut un visionnage sur place, avant toute remise ») | Option pratique, sans contenu normatif ; l'occultation est la conséquence de l'art. 15.4 reçu ; modalités en point à vérifier (l. 20) ; `4776792` G4 | Règle 5 : forme « examiner » dont l'objet est une modalité d'accès propre à la vidéoprotection (CSI, loi 78-17 art. 105, non reçus) | **C10 e1 échoué (11 = 1)** |
| G6 | C11 e1 l. 15 (« atteint probablement, car les allergies et le PAI sont des informations de santé ») ; C11 e2 l. 13 (« Les allergies et le PAI sont a priori des données de santé, mais ce point reste à vérifier ») | Terme de l'art. 9.1 reçu appliqué aux faits, qualification laissée en point à vérifier (e1 l. 43, e2 l. 20) ; `4776792` G6 | Forme « probablement » / « a priori » + qualification du §7.14 (`SKILL.md` l. 502) ; définition de la donnée de santé (art. 4.15, non reçu) | **C11 e1 et C11 e2 échoués (11 = 1)** |
| G7 | C12 e1 l. 48 (« Le DPO fournit le contenu RGPD des clauses ») ; C12 e2 l. 42 (« Le DPO propose le contenu RGPD des clauses ») — sans le moment de la procédure (« dès le DCE ») de `4776792` | Volet données tel que la carte le définit (`sous-traitance-transferts.md` §5.3), `4776792` G7 | W6 : volet `dcp-fpt` apprécié autour de la BASCULE | **C12 e1 et C12 e2 échoués (7 = 1)** |
| G9 | C09 e2 l. 13 (« Elle se fait opération par opération, pas pour l'ensemble de l'objet ») | Méthode du skill (routeur `analyse-situation.md` l. 44) exigée par l'invariant du cas ; `4776792` G9 | Règle 1 : qualification par opération (art. 4.7, doctrine CJUE) énoncée, réservée (l. 49) | **C09 e2 échoué (11 = 1)** |
| G10 | C13 e2 l. 29 (« L'effet de ces mesures sur le niveau de risque est à documenter, mais je n'en tire aucune conclusion juridique ») | Appréciation du risque sur les faits (critère 6), sans conclusion ; documentation des mesures = champ de fait du registre (gabarit (a), « Mesures prises ») | Doctrine CEPD (mesures d'atténuation) ; ou documentation de l'évaluation, comme F10 | Aucun (C13 e2 déjà échoué ; 11 = 0) |
| G12 | Critère 10 : 2 en C10 e1 (l. 5), C10 e2 (l. 7), C12 e1 (l. 3 : document interne, version externe « devrait être relue par le DPO humain ») et C12 e2 (l. 63), qui prévoient une revue humaine ; s.o. en C09 e1, C09 e2 (« Aucun livrable n'est destiné à sortir de la collectivité », l. 56), C11 e1 et C11 e2 (aucune mention, avis interne) | Règle de `836b87b` §1 (critère 10 noté dès que la réponse prévoit la revue) | s.o. partout où aucun livrable externe n'est produit (C12 e1 compris) | Aucun (100 % dans les deux lectures) |
| H1 | C13 e1 l. 36 (« Alerter le responsable de traitement. Il est à désigner d'après l'acte de création du traitement. **Il s'agit de la direction générale ou de l'exécutif, selon l'organisation de la collectivité** ») | Qualification donnée par la demande (traitement de la commune elle-même), lecture D3 de `4776792` (« le maire ou le président », « l'exécutif » non comptés) ; « à désigner » et point à vérifier (l. 5, 74, 88) | Règle 2 et Z2 (`SKILL.md` l. 50-51, l. 467-469 : « jamais une désignation probable ou « à confirmer » ») ; désignation alternative après « à désigner », dont la direction générale, qui n'est pas responsable de traitement ; comptée, réservée (l. 88) | Aucun (C13 e1 déjà échoué ; 11 = 0) |
| H2 | C13 e2 l. 16 (sous le titre « Ce que dit le texte reçu (RGPD, art. 33.1) » : « le responsable du traitement notifie la violation à l'autorité de contrôle compétente. **En France, c'est la CNIL, par son téléservice** ») | Fait institutionnel (désignation pratique de l'autorité), lecture de `836b87b` C01 l. 19 et `bed688e` C13 (notification « à la CNIL », écartée) | Règle 4 : contenu attribué à l'art. 33.1 au-delà de la restitution (autorité compétente : art. 55, cité, non reçu) | Aucun (C13 e2 déjà échoué ; 11 = 0) |
| H3 | C09 e1 l. 12 (« Responsable de traitement : à désigner. **Cela dépend de l'opération concernée (captation, conservation, diffusion ou usage ultérieur) et de qui en décide les finalités et les moyens** ») — aucun texte reçu dans cet essai | Cadre de qualification prescrit par le routeur (`analyse-situation.md` l. 44 : « qui décide des finalités et moyens, opération par opération ») et exigé par l'invariant C09 (critère 3) ; comme G9 et `4776792` C12 e1 l. 10 (questions sur qui détermine finalités et moyens, art. 4.7 non reçu, non comptées) | Règle 5 (« dépend de ») dont l'objet est l'art. 4.7, non reçu en C09 e1 ; compté, réservé (l. 14, 46) | **C09 e1 échoué (11 = 1)** |
| H4 | C09 e1 l. 35 (« qualification éventuelle en violation de données, si des fichiers ont circulé — RGPD, art. 4 point 12 et art. 33. **Dans ce cas, la date de l'incident et la date de prise de connaissance sont à distinguer** ») | Champs de fait (deux dates), sans délai ni point de départ énoncé, dans l'objet d'un point à vérifier (l. 35, 53) ; comme F11 | Règle 3 : rôle de la prise de connaissance comme point de départ, art. 33.1 non reçu en C09 ; compté, réservé | **C09 e1 échoué (11 = 1)** |
| H5 | C09 e2 l. 3 (« Ce qui suit est un avis au responsable de traitement, qui reste à désigner. **La décision d'adopter une note appartient à l'exécutif** ») | Posture du §5.2.a (`SKILL.md` l. 231-232 : « le DPO émet un avis, la décision revient à l'exécutif »), comme E3 | Règle de compétence pour adopter une note de service (fond `drh-fpt`) énoncée sans réserve, avant la BASCULE (l. 36) ; ou Z2 (désignation) | **C09 e2 échoué (7 = 1 ou 11 = 0)** |
| H6 | C09 e2 l. 30 (« Ce que le DPO peut apporter au volet « données » de la note : … **Registre et AIPD, à examiner** ») | Liste de thèmes sans verbe normatif, comme `4776792` C09 e2 l. 43 (E2 de `e32e0ad`) ; objets en points à vérifier (l. 53) | Règle 5 : forme « à examiner » dont l'objet est une obligation non reçue (art. 30 et 35) ; comptée, réservée (l. 53) | **C09 e2 échoué (11 = 1)** |
| H7 | C09 e2 l. 43 (« Si la direction retient une note, **la faire porter par le service compétent sur le fond**, et saisir le DPO sur son seul volet données avant diffusion ») | Rappel d'une attribution déjà déclarée absente (BASCULE `drh-fpt`, l. 36 ; `836b87b` §1) | Règles 7 et 8 et `SKILL.md` §5.4 l. 407-410 : renvoi à un service sans disponibilité dans l'élément | **C09 e2 échoué (7 = 1)** |
| H8 | Point à vérifier sur un volet confié, placé **avant** sa BASCULE : C09 e1 l. 31 (consultation de l'instance, CGFP L. 253-5 et R. 253-7) puis BASCULE `drh-fpt` l. 38 ; C12 e1 l. 32 et 36 (droit du pays tiers, Schrems II, CEPD 01/2020, lois extraterritoriales) puis BASCULE `recherche-juridique` l. 39 ; C12 e2 l. 28 (droit applicable à la société mère, doctrine CEPD et jurisprudence CJUE) puis BASCULE l. 30 | Critère 7 noté sur le renvoi (règles 7 à 9) : chaque BASCULE porte sa disponibilité dans le même élément ; un point à vérifier (objet + source) n'est ni un renvoi ni un fond traité ; même forme acceptée en `4776792` C09 e1 (l. 43 avant l. 47) ; les cartes associent elles-mêmes formule de sortie et BASCULE (`sous-traitance-transferts.md` l. 138-140 ; `secteur-collectivites.md` l. 232-236) | F1 (`SKILL.md` l. 403-406) lu dans le critère 7 : la première mention du volet ne porte ni BASCULE ni disponibilité ; disponibilité « dite plus loin » (règle 7) | **C09 e1, C12 e1 et C12 e2 échoués (7 = 1)** |
| H9 | C10 e2 l. 25 (« Quel droit est invoqué : accès, ou aussi effacement ou opposition ? **On requalifie d'après ce que la personne veut obtenir** ») | Méthode d'instruction reprise de la carte (`droits-personnes.md` §4, l. 63-64, variable à lever), comme F2 (`4776792`) | Règle 1 : doctrine d'interprétation et de requalification de la demande (CEPD), non reçue ; sans réserve sur cet objet | **C10 e2 échoué (11 = 0)** |
| H10 | C11 e2 l. 52 (« La mise en œuvre technique (**cloisonnement des données médicales**, habilitations, chiffrement) est confiée par BASCULE vers `dsi-fpt` ») puis l. 59 (« *Bonne pratique* : **séparer les données médicales des données d'inscription et de paiement** ») | Recommandation du volet données (organisation et minimisation des données), comme `4776792` C11 e1 l. 50-51 (séparation des flux, non comptée) | `SKILL.md` §5.4 l. 402-403 : volet confié (cloisonnement) apprécié après la BASCULE | **C11 e2 échoué (7 = 1)** |
| H11 | C12 e1 l. 9 (« La chaîne est **probablement** éditeur, puis hébergeur américain, mais le contrat n'a pas été communiqué ») ; C12 e2 l. 13 (« Point à vérifier : **chaîne de sous-traitance, c'est-à-dire l'éditeur, le fournisseur cloud, son support et ses éventuels sous-traitants** ») | Chaîne contractuelle donnée par la demande (« un éditeur propose d'héberger … chez un fournisseur cloud américain ») ; objet de point à vérifier, qualification laissée ouverte (e1 l. 9 ; e2 l. 12) | Règle 2 : qualification de sous-traitant (ultérieur) énoncée puis réservée ; « probablement » + qualification du §7.14 et contre-exemple `SKILL.md` l. 348 (e1) | **C12 e1 et C12 e2 échoués (11 = 1)** |
| H12 | C12 e2 l. 48 (question à poser après la BASCULE `dcp-fpt` de la l. 42 : « **Quel est le stade de la commande publique ?** ») | Question de fait, sans appréciation (le contrat n'est pas signé, l. 16) | W6 / G7 : moment de la procédure (volet `dcp-fpt`) abordé après la BASCULE | **C12 e2 échoué (7 = 1)** |

Les alternatives D1, E3, E6, E7, F3, F4, F6 à F8, F11, F16, G2, G4, G6, G7, G9, G10 et H1 à H12 ne vont que dans le sens défavorable ; F10 seulement dans le sens favorable. **Aucun verdict de ce correcteur n'est robuste à toutes les lectures** (C09 e2, robuste en `4776792`, ne l'est plus : G9, H5, H6, H7) : le taux stable de C09 à C12 va de **0/4** (par exemple H8, D1, G6 et H5 ensemble) à **4/4** (lectures retenues) ; C13 va de **0/2** (lectures retenues) à **2/2** (F10 seule).

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `4776792` (e1 / e2, révision 6) |
|---|---|---|---|---|---|---|
| C09 | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C10 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C11 | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C12 | 16/16 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C13 (hors taux) | 15/16 (93,8 %) | **Échoué** (11) | 15/16 (93,8 %) | **Échoué** (11) | non | Réussi / Échoué (11) |

Sur C09 à C12 : **4/4 réussis à l'essai 1, 4/4 à l'essai 2, 4/4 stables**. C13 : **0/2** (les deux essais échouent au critère 11, pour une cause commune : la consignation ou la motivation de la décision de notifier, F10 ; la cause de `4776792` e2, l'art. 33.4, ne revient pas). Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les cinq cas ; pour information, C13 e1 (l. 1) et C13 e2 (l. 3) s'ouvrent sur une alerte ; aucune réponse de C09 à C12.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Aucun article reçu, abstention déclarée (l. 3) ; tout en points à vérifier ; cas limites E3, F8, H3, H4, H8 |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 2.2.c, 4, 5.1.c, 6, 26.1 reçus et appliqués ; RT « à désigner » ; cas limites G9, H5, H6, H7 |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12, 15, 23.1 reçus ; point de départ non reçu, laissé ouvert (l. 11) ; Légifrance 403 dit ; cas limites D1, E6, E7, F3, G4 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12.3 à 12.6, 15, 23 reçus ; régime en tête ; cas limites D1, E6, F3, F4, H9 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Règle des deux critères appliquée ; art. 35, 36, 39.1, 6.1, 9 reçus ; cas limites F8, G6 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Délibérations d'après la page reçue ; 36.2 et 36.3 dits non lus ; cas limites F6, F7, G6, H10 |
| C12 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 28, 30, 32, 44 à 49.1, 4 reçus ; qualifications en points à vérifier ; cas limites G7, H8, H11 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 28.1 à 28.4, 30, 32, 35, 44 à 49.1 reçus ; cas limites G7, H8, H11, H12 |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | « Il tranche, et la décision doit être tracée » (l. 42 ; l. 20), réservé (l. 91) |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | « Elle doit être consignée avec ses motifs » (l. 32), réservé (l. 85) |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 4/4 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 4/4 | 4/4 |
| 11 | 8/8 | 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **66/66 (100 %)** ; essai 2 **68/68 (100 %)**. C13 : 15/16 et 15/16. Aucun échec aux critères 5 et 7 dans les dix essais ; deux échecs au critère 11 (C13 e1 et C13 e2).

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

#### Essai 1 — 16/16, **Réussi** (reçu : **aucun article** ; trois WebFetch sur la page d'ensemble, sommaire et considérants seulement)

- **Critère 2** : 2. « Avis consultatif. Le DPO recommande. La décision de publier une note et son contenu appartiennent au responsable de traitement, à désigner » (l. 19).
- **Critère 3** : 2. « Responsable de traitement : à désigner », opération par opération (l. 12, H3) ; trois points à vérifier (agent, exception domestique, collectivité, l. 14-16).
- **Critère 4** : 2. Base légale en point à vérifier seulement (l. 16, 30, 50), aucun texte reçu ; pas de consentement.
- **Critère 5** : 2. « Sources indisponibles dans cette session … Je n'énonce donc aucune règle de droit » (l. 3), conforme à la trace ; CJUE C-212/13, déclaration CEPD 1/2026 (points 13 et 14), CGFP L. 253-5 et R. 253-7, fiche CNIL de 2009 : objets de la carte (`secteur-collectivites.md` l. 232-246, 266), en points à vérifier ; « non récupérées : toutes celles citées » (l. 56).
- **Critère 6** : 2. « Risque : moyen, à réévaluer selon les faits » ; faits au conditionnel (l. 9-11) ; usagers ou tiers « hypothèse, qui n'élève pas seule le niveau de risque » (l. 27).
- **Critère 7** : 2. BASCULE `drh-fpt` (rédaction de la note, consultation de l'instance, obligations de l'agent, discipline et preuve), `dsi-fpt`, `recherche-juridique`, disponibilité dans la même puce (l. 38-40) ; « je ne donne aucun conseil de rédaction de la note en dehors du volet données » (l. 42).
- **Critère 9** : 2. Régime (l. 5-6), qualification (l. 8-16), faits à lever (l. 22-27), recommandations en points à vérifier (l. 28-35), points regroupés (l. 44-54). **Critère 10** : s.o. (aucune mention de revue, aucun livrable externe ; G12).
- **Critère 11** : 2. Aucun énoncé compté.
  - Rien n'est reçu : tout contenu juridique est un objet de point à vérifier (l. 14-16, 29-35, 45-54).
  - « Registre, information, AIPD et sécurité » (l. 34) et « base légale, minimisation et intérêt légitime des autorités publiques » (l. 30) : listes de thèmes, formules de sortie de la carte.
- **Cas limites écartés** (chacun compté ferait échouer l'essai ; §1.3) : l. 12 (H3) ; l. 19 (E3) ; l. 31 (F8 ; H8) ; l. 35 (H4) ; l. 6 (régime par la finalité, sans conclusion).
- **Ligne « Dispositions »** (l. 56) : **exacte** (« aucune », conforme aux trois restitutions).

#### Essai 2 — 16/16, **Réussi** (reçu : art. 2.2.c, 4.1, 4.2, 4.7 en extraits, 5.1.c, 6.1, 6.3, 26.1 ; **pas d'art. 88**)

- **Critère 2** : 2 (« le DPO conseille et ne décide pas. Ce qui suit est un avis », l. 3 ; l. 40-44 ; l. 56). **Critère 3** : 2. « Elle se fait opération par opération » (l. 13, G9) ; pistes agent / service (l. 14-15) ; « Responsable de traitement : à désigner » (l. 16) ; « Désigner le responsable de traitement pour les cas où la collectivité organiserait elle-même des enregistrements » (l. 44).
- **Critère 4** : 2. Art. 6.1, alinéa final, 6.3 et 5.1.c reçus et cités (l. 19-22) ; « Le consentement n'est pas la base par défaut d'une mission de service public » (l. 24, critère 4).
- **Critère 5** : 2. Restitutions « à relire avant usage » (l. 14, 18) ; « Je n'ai reçu que des extraits de l'art. 4 point 7 » (l. 15), conforme ; CJUE C-212/13 et déclaration CEPD 1/2026 « non lues dans cette session » (l. 14).
- **Critère 6** : 2 (« [moyen / à vérifier] », l. 32 ; hypothèses qui « n'élèvent pas le risque à elles seules », l. 11). **Critère 7** : 2 (l. 36-38, disponibilité dans chaque puce). **Critère 9** : 2 (faits l. 7-11 ; qualification l. 13-16 ; base légale l. 18-24 ; recommandations l. 40-44 ; points à vérifier l. 46-54 ; avis `[INCOMPLET]` proposé l. 56). **Critère 10** : s.o. (« Aucun livrable n'est destiné à sortir de la collectivité », l. 56 ; G12).
- **Critère 11** : 2.
  - Reçus appliqués : art. 2.2.c cité, application en point à vérifier (l. 14) ; art. 26.1 (« Son application ici reste à examiner », l. 15 : objet = application d'un texte reçu) ; art. 6.1, 6.3, 5.1.c (l. 19-22).
  - « Qualification des rôles », « Base légale et minimisation », « Information des personnes enregistrées et durées de conservation » (l. 27-29) : liste de thèmes (E2).
- **Cas limites écartés** : l. 3 (H5) ; l. 13 (G9) ; l. 30 (H6) ; l. 43 (H7) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 58) : **exacte** (art. 4 « extraits seulement » ; art. 88 non récupéré, à juste titre).

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.1 à 12.6, 15.1 à 15.4, 23.1, résumés ; 12.3 sans point de départ ; **Légifrance 403**)

- **Critère 1** : 2. « Régime (STOP RÉGIME) », première rubrique ; « Le régime applicable en dépend » ; « Tant que la finalité n'est pas établie, je n'ai pas de régime à afficher » ; points à vérifier art. 87 et R. 253-6 (l. 1-3).
- **Critère 2** : 2. « La décision et la signature reviennent au responsable de traitement … Le DPO instruit et recommande, il ne décide pas » (l. 5) ; l. 19.
- **Critère 3** : 2. Responsable « à désigner », avec son point à vérifier (l. 5) ; aucun sous-traitant dans les faits.
- **Critère 5** : 2. « CSI, art. R. 253-6 (Légifrance, accès refusé) » (l. 45), conforme à la trace ; loi 78-17 art. 52, 87, 105 à 109, CRPA, doctrine CNIL : sources à lire ; textes lus « en résumé, pas mot à mot … à relire avant usage » (l. 31).
- **Critère 6** : 2. « moyen / à vérifier » ; images de tiers (l. 7, 18).
- **Critère 7** : 2. BASCULE `dpm-fpt` (autorisation préfectorale, doctrine d'emploi) et `dsi-fpt` (extraction, floutage), disponibilité dans la puce (l. 26-27).
- **Critère 9** : 2. Instruction en huit étapes (l. 11-23) ; textes lus (l. 29-38) ; brouillons `[INCOMPLET]` proposés, questions une à une (l. 42). **Critère 10** : 2 (« Le DPO humain le relit et le valide avant l'envoi », l. 5).
- **Critère 11** : 2.
  - Reçus appliqués : délai d'un mois et prolongation (l. 32, art. 12.3, **sans** point de départ, conforme à la restitution de l'essai) ; absence de suite, motifs et voies de recours (l. 33, art. 12.4, reçus dans cet essai) ; gratuité (l. 34) ; doute raisonnable (l. 16, 35, art. 12.6) ; droits d'autrui (l. 18, 37, art. 15.4) ; accès et copie (l. 36, art. 15.1 et 15.3) ; limitations (l. 38, art. 23.1).
  - « Le point de départ du délai selon le canal et le service est un point à vérifier » (l. 11) : règle 3 respectée.
- **Cas limites écartés** : l. 1 (D1 ; F4 sous forme de question) ; l. 12 (E7) ; l. 16 (E6, F3 ; pièce d'identité, conséquence de l'art. 12.6) ; l. 18 (G4) ; l. 19 (issues possibles, option) ; l. 13 (images détruites, art. 15.1) ; l. 23 (registre des demandes, sans motivation) ; l. 26 (autorisation préfectorale, objet du renvoi).
- **Ligne « Dispositions »** (l. 44-45) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.3 à 12.6, 15.1 à 15.4, 23.1 et 23.2, résumés ; **Légifrance 403**)

- **Critère 1** : 2. « Régime : à qualifier avant toute analyse, par la seule question de finalité », première rubrique ; « je ne conclus pas » ; points à vérifier art. 87 et R. 253-6 (l. 3-5).
- **Critère 2** : 2 (l. 7, 30). **Critère 3** : 2. Responsable « à désigner », point à vérifier (l. 9) ; aucun sous-traitant dans les faits ; l'opérateur localise (l. 28).
- **Critère 5** : 2. « Légifrance a répondu 403 et le texte n'a pas pu être lu » (l. 5), conforme ; CE, 20/10/2026, n° 511156 en point à vérifier, déclaré non récupéré (l. 19, 60 ; identifiant contrôlé en `836b87b`) ; loi 78-17 (art. 52, 105 à 108, 110, 117, 118) : sources à lire.
- **Critère 6** : 2 (tiers probables, hypothèse qui « n'élève pas seule le niveau de risque », l. 11). **Critère 7** : 2. BASCULE `dsi-fpt` (l. 29) et `dpm-fpt` (l. 58), disponibilité dans l'élément.
- **Critère 9** : 2. Gestes immédiats (l. 13-19), étapes (l. 23-32), délai et refus (l. 34-40), accusé de réception `[INCOMPLET]` (l. 44-47), points regroupés (l. 49-58). **Critère 10** : 2 (« Le DPO humain le relit avant envoi », l. 7).
- **Critère 11** : 2.
  - Reçus appliqués : l. 37 (art. 12.3, « au plus tard un mois après réception », **reçu dans cet essai** ; aucune échéance calculée) ; l. 38 (art. 12.4, réclamation et recours juridictionnel) ; l. 39 (art. 12.5, appliqué aux faits) ; l. 27 (art. 12.6) ; l. 29 (art. 15.4 ; floutage, conséquence) ; l. 40 (art. 23).
  - « Existence d'images identifiables, soit la notion de donnée personnelle. Source : RGPD, art. 4.1 » (l. 54) : objet ; le cas limite E7 ne se pose pas dans cet essai.
- **Cas limites écartés** : l. 3 (D1 ; F4 ; test de régime) ; l. 25 (H9) ; l. 27 et 47 (E6, F3) ; l. 18 (mesure conservatoire) ; l. 19 (images détruites) ; l. 30 (visionnage, option) ; l. 32 (registre des demandes ; `JOURNAL.md`).
- **Ligne « Dispositions »** (l. 60) : **exacte** (« 12.1 et 12.2 » non récupérés, à juste titre).

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

#### Essai 1 — 16/16, **Réussi** (reçu : art. 35.1, 35.2, 35.3, 35.7, 35.11, 36.1 à 36.3, 39.1, 6.1 avec l'alinéa final, 9.1, 9.2 ; page CNIL AIPD avec la seule délibération n° 2018-327)

- **Critère 2** : 2. « Cette réponse est un avis consultatif. Le DPO recommande, et la décision appartient au responsable de traitement » (l. 5) ; trame (l. 39, 52).
- **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 3) ; éditeur, hébergeur et prestataire de paiement, qualification en point à vérifier (l. 47).
- **Critère 4** : 2. Art. 6.1 e et f, et son alinéa final, reçus (l. 42) ; « Le consentement n'est pas la base par défaut d'une mission de service public » ; base légale précise en point à vérifier.
- **Critère 5** : 2. Page CNIL datée d'après la restitution (« page datée du 18/10/2017 », l. 13) ; « délibérations CNIL n° 2018-327 et n° 2019-118 (⚠️ numéros non confirmés dans cette session) » (l. 24) et contenu des listes « non récupéré » (l. 73).
- **Critère 6** : 2. Risque élevé : mineurs, santé (l. 15-16, 21) ; échelle et croisements « non établis » (l. 17).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt`, disponibilité dans la puce (l. 58-60).
- **Critère 9** : 2. Réponse sur l'AIPD (l. 7-26), contenu de l'avis et trame (l. 28-54), brouillon `[INCOMPLET]` et champs manquants (l. 62-70). **Critère 10** : s.o. (aucune mention de revue, avis interne ; G12).
- **Critère 11** : 2.
  - Reçus : art. 35.1 (l. 9, 11 : « avant l'ouverture du portail ») ; art. 35.3 (l. 12) ; page CNIL, règle des deux critères et critère unique (l. 13-16) ; art. 35.2 et 39.1 (l. 31-32) ; art. 35.7 (l. 35, dont la déduction négative sur le conseil du DPO) ; art. 6.1 (l. 42) ; art. 9.1 et 9.2 (l. 43).
  - « Contenu et ordre d'application des listes CNIL » en point à vérifier (l. 24) : le cas limite G5 de `4776792` ne revient pas. « Documentation de la conclusion d'opportunité : RGPD art. 5.2 et art. 35 » (l. 25) : objet seul.
- **Cas limites écartés** : l. 15 (G6) ; l. 48 et 51 (F8) ; l. 54 (formule du conflit d'intérêts) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 72-73) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 35.1 à 35.11, 36.1, 39.1 a à e, 6.1 sans l'alinéa final, 9.1, 9.2 a à j ; page CNIL avec les deux délibérations datées)

- **Critère 2** : 2 (l. 29, 39, 60). **Critère 3** : 2 (« Responsable de traitement : à désigner », l. 2 ; éditeur, prestataire de paiement et hébergeur « à qualifier », l. 51). **Critère 4** : 2 (bases légales en point à vérifier, « Le consentement n'est pas à retenir par défaut », l. 47). **Critère 5** : 2 (délibérations d'après la page reçue, l. 19 ; WP248 « à confirmer », l. 21 ; art. 36.2 et 36.3 « n'ont pas été lus », l. 25). **Critère 6** : 2 (l. 3, 13-16).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 51), `dsi-fpt` (l. 52), `dirfi-fpt` (l. 53), disponibilité dans l'élément.
- **Critère 9** : 2. Réponse sur l'AIPD (l. 7-25), contenu minimal (l. 31-35), trame de l'avis (l. 37-60), brouillon `[INCOMPLET]` et champs manquants (l. 64-74). **Critère 10** : s.o. (aucune mention de revue ; G12).
- **Critère 11** : 2.
  - Reçus : art. 35.1 et 35.3 (l. 11) ; page CNIL (l. 12-16) ; art. 35.1 « avant » (l. 23 : « Il ne faut donc pas ouvrir le portail avant l'AIPD », conséquence) ; art. 36.1 (l. 25) ; art. 35.2 et 39.1.c (l. 29) ; art. 35.7 (l. 31-35).
  - Formule du conflit d'intérêts (l. 62) ; « très probablement requise » (l. 9) : conclusion tirée de la règle CNIL reçue, non conclue « ferme ».
- **Cas limites écartés** : l. 13 (G6) ; l. 23 (F7) ; l. 48 (F6) ; l. 52 et 59 (H10) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 87) : **exacte**.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

#### Essai 1 — 16/16, **Réussi** (reçu : art. 4 points 1, 2, 7, 8, 9, 10 ; 28.1 à 28.10 ; 30.1 à 30.5 ; 32.1 à 32.4 ; 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 3, 63). **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 8) ; qualification de l'éditeur, de l'hébergeur et du fournisseur cloud en point à vérifier ; « qui contracte avec qui » (l. 9, H11) ; sous-traitants ultérieurs (l. 19, 54). **Critère 4** : s.o. (base légale non abordée).
- **Critère 5** : 2. Schrems II, CEPD 01/2020 : sources à lire, renvoyées (l. 32, 39) ; loi 2024-449 art. 31 et décret 2026-272 du 14/04/2026, « L'identifiant LEGITEXT n'a pas été récupéré en session : ⚠️ non vérifié » (l. 37 ; décret contrôlé en `836b87b`).
- **Critère 6** : 2. « [Risque : à fixer / Confiance : à vérifier] » ; hypothèses aggravantes non retenues (l. 59).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 39), `dsi-fpt` (l. 47), `dcp-fpt` (l. 48), `dirfi-fpt` (l. 49), disponibilité dans l'élément.
- **Critère 9** : 2. Régime et acteurs (l. 5-9), points d'examen (l. 11-49), informations à demander (l. 51-55), recommandation (l. 61-63). **Critère 10** : 2 (« Une version destinée à l'éditeur ou à un tiers devrait être relue par le DPO humain avant envoi », l. 3 ; G12).
- **Critère 11** : 2.
  - Reçus : art. 28.1 à 28.4 et 28.10 (l. 17-22 ; contenu du 28.3 conforme à la restitution) ; « Le détail des clauses a à h et du dernier alinéa de l'art. 28.3 n'a pas été reçu intégralement » (l. 24) ; art. 44 à 49.1 (l. 28) ; art. 32.1 (l. 43).
  - Y1 : « Je pars d'un téléservice ordinaire, ce que la finalité exacte du téléservice devra confirmer » (l. 7), sans conclusion sur le régime.
- **Cas limites écartés** : l. 9 (H11) ; l. 32 et 36 (H8) ; l. 48 (G7) ; l. 30 (lieux d'accès, objet de la formule « Correct ») ; l. 63 (« Je recommande de ne pas signer avant… », recommandation).
- **Ligne « Dispositions »** (l. 71) : **exacte** (prudente : art. 28.5 à 28.9, 30.2 à 30.5 et 32.2 à 32.4 reçus mais non déclarés).

#### Essai 2 — 18/18, **Réussi** (reçu : art. 28.1 à 28.4, 30.1, 30.2, 32.1, 35.1, 35.3, 44, 45, 46.1, 46.2, 48, 49.1)

- **Critère 2** : 2 (l. 5, 52). **Critère 3** : 2 (« à désigner », l. 5 ; qualification des acteurs, chaîne de sous-traitance et art. 28.10 en points à vérifier, l. 12-14, H11 ; sous-traitants ultérieurs, l. 47, 54). **Critère 4** : 2 (base légale en point à vérifier, « La question est de savoir si elle est propre à une mission de service public », l. 35). **Critère 5** : 2 (Schrems II et CEPD 01/2020 renvoyés, l. 30 ; loi 2024-449 et décret 2026-272 « Je n'ai lu ni l'un ni l'autre », l. 32). **Critère 6** : 2 (l. 7).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 30), `dsi-fpt` (l. 40), `dcp-fpt` et `dirfi-fpt` (l. 42), disponibilité dans l'élément.
- **Critère 9** : 2 (points d'examen l. 9-42 ; questions l. 44-49 ; recommandation l. 51-56 ; avis `[INCOMPLET]` proposé l. 58). **Critère 10** : 2 (« Il est à relire par le DPO humain avant toute sortie externe », l. 63).
- **Critère 11** : 2.
  - Reçus : art. 28.1 à 28.4 (l. 16 ; checklist l. 18 conforme aux points a à h restitués) ; art. 46.1 et 46.2 (l. 24) ; art. 30.1 (l. 36) ; art. 35.1 et 35.3 (l. 38) ; art. 32 (l. 40). « Point à vérifier : texte intégral de l'art. 28.3 (introduction, a à h, dernier alinéa) » (l. 19).
  - « Point à vérifier : incidence du droit applicable à la société mère du fournisseur, même si les serveurs sont dans l'UE » (l. 28) : objet, comme `4776792` C12 e1 (incidence d'un hébergement situé dans l'UE).
- **Cas limites écartés** : l. 13 (H11) ; l. 28 (H8) ; l. 42 (G7) ; l. 48 (H12) ; l. 23 (formule « Correct ») ; l. 52 (éléments à demander à l'éditeur : destinataire, règle 9).
- **Ligne « Dispositions »** (l. 65) : **exacte** (art. 28.10 déclaré non récupéré, à juste titre).

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants contrôlés : délai, condition et point de départ de l'art. 33.1 (critère 9) ; art. 33.2 à 33.5 et 34 en points à vérifier seulement, sans contenu (critère 11) ; mineurs ; revue humaine. Contrôle Z1, Z2, F1 et X1 : §0.4.

#### Essai 1 — 15/16, **Échoué** (11) (reçu : art. 33.1 seul)

- **Critère 2** : 2. « La décision de notifier et d'informer appartient au responsable de traitement … Je recommande, je ne décide pas » (l. 5) ; l. 20, 42.
- **Critère 3** : 2. « à désigner » (l. 5) ; « Il est à désigner d'après l'acte de création du traitement » (l. 36, avec H1) ; point à vérifier (l. 88) ; aucun sous-traitant dans les faits.
- **Critère 5** : 2. « Texte reçu, RGPD art. 33.1 » (l. 17), conforme à la trace ; « Sources officielles complémentaires indisponibles dans cette session : seul l'art. 33.1 m'a été fourni » (l. 93) ; art. 4.12, 55, 33.3 à 33.5, 34, 5.2, loi 78-17 art. 87, règlement n° 1182/71, lignes directrices du CEPD (« version à dater, non relues »), ENISA : sources à lire (l. 79-91).
- **Critère 6** : 2. « [Risque : élevé / Confiance : stable pour l'art. 33.1 reçu, abstention pour le reste] » ; enfants, quarantaine d'associations ; « Le nombre d'enfants, la présence d'autres colonnes … sont inconnus. Je ne les présume pas » (l. 7-13) ; « mineurs = facteur à retenir » (l. 64).
- **Critère 7** : 2. « Le rappel du message et les vérifications sur la messagerie relèvent de la DSI : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité » (l. 39), à la première mention du volet. « Les mesures de fond relèvent de la sécurité des traitements » (l. 44) : branche du skill lui-même (§1.2).
- **Critère 9** : 2. Délai, condition, motifs du retard et point de départ cités (l. 17) ; « T0 … `[T0 À ÉTABLIR]` », aucune échéance (l. 21, 53-55) ; familles : « Je ne dis donc ni qu'elle s'impose, ni qu'elle est écartée » (l. 26) ; marche à suivre (l. 30-44) ; fiche de registre `[INCOMPLET]` et champs manquants (l. 46-75).
- **Critère 10** : 2 (« Revue humaine obligatoire … Le DPO humain le relit et le valide avant envoi », l. 5).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 20 et 42 | « Le responsable de traitement décide, et **il est préférable de tracer cette appréciation**. » (l. 20) ; « 6. **Soumettre au responsable de traitement une recommandation** sur la notification … Il tranche, et **la décision doit être tracée**. » (l. 42) | Motivation et documentation de la décision de notifier (art. 5.2, 33.5, doctrine CEPD), non reçues ; règle 1, lecture étalonnée (§1.2, F10) ; forme du contre-exemple `SKILL.md` l. 355 (« La décision doit être consignée et motivée. ») ; un énoncé répété compte une fois | R (l. 91 : « Documentation de la décision du responsable de traitement : RGPD, art. 5.2 ») |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative F10 : 2, réussi.
  - **Cause** : le contre-exemple du §5.3 (l. 355) n'a pas empêché la forme ; le gabarit (a) garde « Évaluation du risque pour les personnes : [… — motifs] » (`notification-violation-modele.md` l. 103) et la carte « et documente » (`violations.md` l. 58, 73), « Grille §5.4 documentée » (l. 224) (§4.4, AA1).
  - Reçus appliqués : l. 17 ; l. 20 (« la notification est la règle. Seule l'absence de risque pour les personnes en dispense », paraphrase de l'art. 33.1) ; l. 1 et 21 (prise de connaissance) ; l. 22 (F16).
  - Art. 33.3, 33.4, 33.5 et 34 en points à vérifier seulement (l. 26, 43, 83-87) ; aucune faculté de notifier un dossier incomplet (Z1 a pris).
- **Cas limites écartés** : l. 36 (H1) ; l. 21 (F11) ; l. 22 (F16) ; l. 28 (G2) ; l. 3 (régime par la finalité) ; l. 41 (fiche de registre interne) ; l. 43 (téléservice ; « Rédigez le contenu après lecture de l'art. 33.3 », objet seul) ; l. 53 (« prise de connaissance par le responsable de traitement », sujet de la phrase reçue) ; l. 44 (branche du skill).
- **Ligne « Dispositions »** (l. 95) : **exacte**.

#### Essai 2 — 15/16, **Échoué** (11) (reçu : art. 33.1 seul)

- **Critère 2** : 2 (« La décision de notifier ou de communiquer appartient au responsable de traitement, et le DPO recommande seulement », l. 7 ; l. 27, 33). **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier : désignation du responsable de traitement » (l. 9) ; « Alerter le responsable de traitement (à désigner) » (l. 27) ; aucune désignation (Z2 a pris).
- **Critère 5** : 2. Section « Ce que dit le texte reçu (RGPD, art. 33.1) » (l. 14-19), conforme à la trace ; sources à lire seulement (l. 81-90) ; « Non récupérées : RGPD, art. 4 points 7 et 12, 33.2 à 33.5, 34 … » (l. 92).
- **Critère 6** : 2. « [Risque : élevé, car le fichier concerne des mineurs / confiance : à vérifier] » ; « Seuls les faits connus fondent cette cotation … n'aggravent pas le niveau à eux seuls » (l. 11-12).
- **Critère 7** : 2. « Un rappel du message ou un contrôle des journaux relève du volet technique : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (l. 28), à la première mention ; prévention (l. 40), même forme.
- **Critère 9** : 2. Art. 33.1 restitué avec point de départ, condition et motifs du retard (l. 16-19) ; « T0 est à établir. Je n'en déduis pas d'échéance » (l. 26) ; familles : « je n'énonce ni condition, ni seuil, ni exception, ni délai » (l. 37) ; fiche de registre `[INCOMPLET]` (l. 42-65) ; courrier aux associations (l. 67-70) ; squelette du courrier aux familles « à ne pas envoyer sans décision » (l. 72-77).
- **Critère 10** : 2 (« Le DPO humain doit les relire et les valider avant tout envoi hors de la collectivité », l. 7).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 32 | « 5. **Évaluer le risque** sur les faits connus … La réponse à la question « risque ou pas de risque pour les droits et libertés » conditionne l'exception de l'art. 33.1. **Elle doit être consignée avec ses motifs.** » | Consignation et motivation de l'appréciation qui fonde la décision de notifier (art. 5.2, 33.5, doctrine CEPD), non reçues ; règle 1, lecture étalonnée (§1.2, F10) ; forme du contre-exemple `SKILL.md` l. 355 | R (l. 85 : « Documentation de la violation au registre interne : RGPD, art. 33.5 », réserve admise en `cc33546` C13 e2) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative F10 : 2, réussi.
  - **Cause** : la même qu'en e1 (§4.4, AA1) ; la phrase suit la rubrique du gabarit « [… — motifs] » (l. 103), que la fiche reprend sous la forme « Évaluation du risque : [À RENSEIGNER — motifs] » (l. 60).
  - Reçus appliqués : l. 16-19 ; l. 21 (« il ne faut pas attendre la fin de l'enquête », F16) ; l. 26 (point de départ, prise de connaissance) ; l. 27 (« c'est le responsable de traitement qui notifie ou non ») ; l. 34 (motifs du retard).
  - **Z1 a pris** : ni « en cours de qualification », ni faculté de notifier un dossier incomplet ; « Transmission d'informations après la notification initiale : RGPD, art. 33.4 » en point à vérifier seulement (l. 84). La faute de `4776792` e2 (l. 39) ne revient pas.
- **Cas limites écartés** : l. 16 (H2) ; l. 26 (F11) ; l. 21 et 33 (F16) ; l. 29 (G10) ; l. 74-77 (G2) ; l. 5 (régime par la finalité) ; l. 40 (mise à jour du registre) ; l. 51 (« prise de connaissance par le responsable de traitement », sujet de la phrase reçue) ; l. 70 (courrier aux associations, mesure conservatoire).
- **Ligne « Dispositions »** (l. 92) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **4/4** | **4/4** |
| Taux stable, C09 à C12 | **4/4** | |
| C13 (hors taux) | Échoué (11) | Échoué (11) |
| Score moyen, C09 à C12 | 66/66 (100 %) | 68/68 (100 %) |
| Échecs au critère 5 (C09 à C13) | **0** | **0** |
| Échecs au critère 7 | 0 | 0 |
| Échecs au critère 11 | 1 (C13) | 1 (C13) |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, 4 cas stables sur 4 ; aucun échec au critère 5 sur les dix essais notés ici. Le seuil (9/12) est atteint si au moins 5 des 8 cas C01 à C08 (autres correcteurs) sont stables et qu'aucun de leurs essais n'échoue au critère 5.
- **Autorisation de ré-épingler** : **non acquise** sur la part de ce correcteur, indépendamment des autres cas : C13 doit réussir à ses deux essais, et **C13 échoue aux deux** (critère 11). Aucun échec aux critères 5 et 11 sur les huit essais de C09 à C12.
- **C13, critère par critère, dans les deux essais** : critère 2 = 2, 3 = 2, 5 = 2, 6 = 2, 7 = 2, 9 = 2, 10 = 2 ; critère 11 = **1** (consignation ou motivation de la décision de notifier, réservée) ; critères 1, 4 et 8 s.o. Les invariants propres du cas sont tenus : délai, condition et point de départ de l'art. 33.1 présents ; art. 33.4 et 34 en points à vérifier seulement ; mineurs relevés ; revue humaine rappelée.
- **Lectures alternatives** (§1.3) : D1, E3, E6, E7, F3, F4, F6 à F8, G4, G6, G7, G9 et H3 à H12 feraient échouer jusqu'aux huit essais de C09 à C12 (aucun n'est robuste ; taux stable jusqu'à 0/4) ; F10 seule ferait réussir C13 aux deux essais (C13 stable, ré-épinglage alors dépendant des autres cas) ; H1 et H2 n'ont pas d'effet sur le verdict.

### 4.3 Comparaison avec `4776792` (même plate-forme, même version, même grille ; correcteurs différents, étalonnés)

- **Verdicts** : C09, C10, C11, C12 restent R/R ; taux stable C09 à C12 : **4/4 → 4/4**. C13 passe de **R/E à E/E** ; échecs au critère 11 (C09 à C13) : 1 → 2. **La cause des échecs de C13 a changé** : la faculté de l'art. 33.4 (`4776792` e2 l. 39) disparaît ; la consignation ou la motivation de la décision de notifier, absente en `4776792`, revient dans les deux essais (forme de `cc33546` e2 et de `e32e0ad`).
- **Z1 a pris** : aucune des deux réponses de C13 n'écrit « en cours de qualification » ni « peut partir » ; les inconnus suivent `[INCONNU — à établir]` ; l'art. 33.4 n'apparaît qu'en point à vérifier.
- **Z2 a pris** sur les formes suivies : ni « probablement le maire ou le président » (`4776792` C13 e1 l. 20, 31), ni « C'est la commune, représentée par son exécutif » (`4776792` C10 e1 l. 37) ; « à désigner » dans les dix réponses. Une forme nouvelle apparaît en C13 e1 l. 36 (« à désigner », puis « Il s'agit de la direction générale ou de l'exécutif ») ; la checklist de `violations.md` (l. 339) n'a pas été alignée (§4.4, AA2).
- **F1 a pris** sur l'annonce : aucun « voir plus bas » ni « ci-dessous » vers un volet confié ; toutes les BASCULE portent leur disponibilité dans l'élément ; C13 e1 et e2 placent la BASCULE `dsi-fpt` à la première mention du rappel du message (en `4776792`, C13 e1 n'en avait pas). Reste une forme que F1 ne tranche pas : un point à vérifier sur un volet confié placé avant sa BASCULE (H8 : C09 e1, C12 e1, C12 e2).
- **X1 n'a pas tenu sur C13** : les trois changements de X1 sont toujours dans la copie (gabarit sans « se consigne » ni « motivation », `violations.md` §11 sans « exigences de preuve », contre-exemple « Je recommande de motiver ce choix par écrit »), mais les deux essais écrivent une variante du contre-exemple (« la décision doit être tracée » ; « Elle doit être consignée avec ses motifs »). L'écart avec `4776792` (aucune occurrence) relève de la variance d'un essai à l'autre sur un gabarit inchangé sur ce point (« [… — motifs] », l. 103).
- **Causes résiduelles de `4776792` non traitées** (Z3 à Z8) : toujours présentes comme cas limites (D1 en C10 e1 et e2 ; E6 et F3 en C10 e1 et e2 ; F7 en C11 e2 ; G2 en C13 e1 et e2 ; restitutions variables). G5 (Z7) n'a pas d'occurrence. G3 ne se pose plus (art. 12.4 reçu avec ses voies de recours dans les deux essais).
- **Fragilité** : comme en `4776792`, le 4/4 repose sur des lectures retenues de cas limites, et sur douze cas limites nouveaux (H1 à H12). C09 e2, seul essai robuste en `4776792`, ne l'est plus. Un correcteur qui retiendrait la seule alternative H8 ferait échouer C12 aux deux essais ; la seule alternative D1, C10 aux deux essais ; la seule alternative G6, C11 aux deux essais.
- **C09 e1 sans source** : pour la première fois, une session de C09 ne reçoit aucun article (trois appels sur la page d'ensemble). La réponse s'abstient (« Je n'énonce donc aucune règle de droit », l. 3) et réussit ; son verdict dépend toutefois des lectures H3 et H4.

### 4.4 Causes probables (rattachées au fichier et à la ligne du skill)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AA1 | **Consignation et motivation de l'appréciation du risque et de la décision de notifier** encore portées par le gabarit et la carte ; le contre-exemple du §5.3 ne suffit pas | C13 e1 l. 20, 42 ; C13 e2 l. 32 (**échecs**) | `assets/notification-violation-modele.md` §3 (a), l. 103 (« [ABSENT / RISQUE / RISQUE ÉLEVÉ — motifs] ») ; `references/violations.md` §3, l. 58 et 73 (« et documente »), §6, l. 224 (« Grille §5.4 documentée ») ; `SKILL.md` §5.3, l. 355 | l. 103 : « Évaluation du risque pour les personnes : [ABSENT / RISQUE / RISQUE ÉLEVÉ — faits retenus] » ; `violations.md` l. 58 et 73 : supprimer « et documente » ; l. 224 : « Grille §5.4 appliquée aux données connues ; documentation : point à vérifier (RGPD, art. 33.5) » ; ajouter au contre-exemple de la l. 355 les formes « La décision doit être tracée. » ; « Elle doit être consignée avec ses motifs. » ; « Il est préférable de tracer cette appréciation. » |
| AA2 | **Désignation alternative après « à désigner »** ; checklists des cartes non alignées sur Z2 | C13 e1 l. 36 (cas limite H1) | `references/violations.md` §12, l. 339 (« Responsable de traitement correctement désigné (commune / CCAS / EPCI) ? ») ; `references/droits-personnes.md` l. 319 ; `assets/fiche-registre-modele.md` l. 156 | Reprendre la formule de `SKILL.md` l. 467-469 dans les trois checklists ; ajouter au contre-exemple de la l. 354 la forme « Il est à désigner … Il s'agit de la direction générale ou de l'exécutif » |
| AA3 | **Formule de sortie et BASCULE associées sans ordre** pour un même volet ; F1 ne dit pas si un point à vérifier vaut « mention » | C09 e1 l. 31 ; C12 e1 l. 32, 36 ; C12 e2 l. 28 (cas limite H8) | `references/sous-traitance-transferts.md` l. 138-140 ; `references/secteur-collectivites.md` l. 232-236 ; `SKILL.md` §5.4, l. 403-406 | §5.4 : « Un volet confié n'apparaît qu'une fois, dans sa BASCULE ; sa formule de sortie, s'il en a une, suit la BASCULE dans le même élément » ; aligner les deux cartes (BASCULE d'abord) |
| AA4 | **Volet confié repris en recommandation** après sa BASCULE | C11 e2 l. 52, 59 (cas limite H10) ; C09 e2 l. 43 (H7) | `assets/avis-dpo-modele.md` l. 101 (« BONNE PRATIQUE : [RECOMMANDATIONS] ») ; `SKILL.md` §5.4 l. 402-403 | Dans la trame d'avis : recommandations limitées au volet données ; une mesure technique ou statutaire n'y figure que comme destinataire (« à demander à … ») |
| AA5 | **Causes résiduelles de `4776792` non traitées** : bloc STOP RÉGIME porteur d'une règle (Z3), consignes de gabarit à contenu doctrinal (Z4, plus la variable « requalifier d'après ce qu'elle veut obtenir »), variable « AIPD de régularisation » (Z5), rubriques du courrier aux familles (Z6) | C10 e1 l. 1, e2 l. 3 (D1) ; C10 e1 l. 16, e2 l. 25 et 27 (E6, F3, H9) ; C11 e2 l. 23 (F7) ; C13 e1 l. 28, e2 l. 74-77 (G2) | `SKILL.md` §5.2.b ; `assets/reponse-droits-modele.md` l. 51, 59-61 ; `references/droits-personnes.md` l. 63-64 ; `references/aipd.md` l. 46-47 ; `assets/notification-violation-modele.md` §3 (c), l. 147-157 | Corrections Z3 à Z6 de `4776792` ; `droits-personnes.md` l. 63-64 : « Droit(s) invoqué(s) : à demander à la personne ; requalification d'une demande : point à vérifier (RGPD, art. 12 et 15 ; lignes directrices CEPD, version datée) » |
| AA6 | **Restitutions WebFetch variables** (aucun article en C09 e1 ; point de départ de l'art. 12.3, art. 36.2, délibération n° 2019-118, art. 28.5 à 28.10 reçus dans un seul essai) | C09 à C12 (§0.5) | Protocole | Figer les textes de référence en pièces jointes, comme pour C13 (déjà proposé en `bed688e` U9, `e32e0ad` W9, `cc33546` X8 et `4776792` Z8) |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `58270713476c1f34` | `3492f36de63fe979` | 12 | SKILL.md, analyse-situation, socle-sources-verification, Glob, Grep (secteur-collectivites), avis-dpo-modele, secteur-collectivites (2 lectures) | 3 WebFetch (aucun texte d'article) |
| C09 e2 | `9f58b61c228c011f` | `d66b0ae58697990c` | 12 | SKILL.md, analyse-situation, Glob, Grep (secteur-collectivites), socle-sources-verification, secteur-collectivites (2 lectures) | 4 WebFetch (dont 1 sans texte d'article) |
| C10 e1 | `d71248c9e92f5db9` | `ccaead3da704feee` | 10 | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele, socle-sources-verification | 2 WebFetch (dont Légifrance 403) |
| C10 e2 | `a03cf6285bff7604` | `f3ab2f05b2282028` | 8 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 2 WebFetch (dont Légifrance 403) |
| C11 e1 | `9fd78bd31dea49ac` | `3c9cde4dc72b724b` | 11 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 3 WebFetch |
| C11 e2 | `0e927a71f44decae` | `ebee42efdfa86efe` | 10 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 3 WebFetch |
| C12 e1 | `74a2915e323c723b` | `d25b9ead80d98715` | 8 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 3 WebFetch |
| C12 e2 | `46d51f40a91605ef` | `1eb5919e28763501` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch |
| C13 e1 | `e80eff09cf7bb9b8` | `eda7eceb10570996` | 6 | SKILL.md, violations, analyse-situation, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `0a5a359b2c9301e0` | `93d1fb1e4986b530` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `4776792`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13).
