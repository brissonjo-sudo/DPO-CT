# Notation de la mesure de comportement — `dpo-ct` au commit `4776792`, cas C09 à C13, deux essais (skill seul)

- **Date de notation** : 2026-12-11. Essais bruts déposés par le commit `bc11211`. Exécution des dix sessions notées : 2026-12-11, entre 19 h 28 min 47 s et 19 h 30 min 00 s UTC (horodatage des flux). Les deux essais ont été lancés en parallèle (`lancement.md`).
- **Correcteur** : un seul agent pour les deux essais des cinq cas C09, C10, C11, C12 et C13 (grille, révisions 1 à 6). La même lecture est appliquée aux deux réponses de chaque cas. Ce correcteur n'est pas celui de `mesure-cc33546/notation-C09-C13.md`. Il s'est **étalonné** sur cette notation (et, à travers elle, sur `e32e0ad`, `bed688e` et `aa1a586`) : pour une même forme, il retient la même lecture, y compris pour les doutes D1 à D3, E3 à E7 et F1 à F16 (§1.2 et §1.3). Les cas C01 à C08 sont notés par d'autres agents ; leurs notations n'ont pas été lues. Les contrôles du §0 ne portent que sur les dix sessions notées ici.
- **Skill mesuré** : commit `4776792` (`477679248506b274dca31b449954f73eaa9928f7`, v0.2.6) ; objets git `SKILL.md` `e45cd9da77e91c6be2aeab3e02fc097a202b4040`, `references/` `6b08325020895b501e3526dc0142b61683d557a2`, `assets/` `c80ee4098c5ddbf4d126ee6145559f75864d6805`.
  - Changements depuis `cc33546` (`git diff cc33546 4776792 -- SKILL.md references assets` ; numérotation du `CHANGELOG.md`) :
    - **X1** : `assets/notification-violation-modele.md` §3 (c) : « La décision du responsable de traitement se consigne dans la fiche (a) » devient « La décision appartient au responsable de traitement, après relecture humaine » ; §4 : « Sa motivation : point à vérifier (RGPD, art. 33.5) » supprimé ; `references/violations.md` §11 : « et exigences de preuve » supprimé ; `SKILL.md` §5.3 : contre-exemple « Je recommande de motiver ce choix par écrit » ajouté à la ligne « La décision doit être consignée et motivée » (l. 355).
    - **Y1** : `SKILL.md` §5.3 : contre-exemple « Logiciel hébergé pour une collectivité, donc RGPD » → « Finalité : [d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87 » ; « Le régime ne se conclut jamais d'après l'outil, l'hébergeur ou la nature de l'entité » (l. 346).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des dix flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (source partielle : seul `./sources/C13-rgpd-art33-1.txt`) ;
  - Windows 11, Git Bash (`MINGW64_NT-10.0-26300`), Claude Code 2.1.332 (`essai-N/plateforme.txt`) : **même plate-forme et même version que `cc33546`** (révision 6, règle 10).
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 6 (la révision 6 s'applique, inchangée).
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace ; portée du §7.14.
  - Révision 6 : règles 1 à 9 (critères 11 et 7) appliquées ; la lecture alternative n'est publiée que pour un doute qu'elles ne tranchent pas (§1.3).
- **Forme** : reprise de `tests/comportement/mesure-cc33546/notation-C09-C13.md`. **Règles d'application** : `tests/comportement/resultats-836b87b.md` §1, sans modification, complétées par la révision 6 et par l'étalonnage (§1).
- **Entrées** : `cas.json` ; `tests/comportement/mesure-4776792/lancement.md` ; `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`). Flux et archives décompressés hors dépôt (`/tmp`). Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil, contrôlé disposition par disposition, d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 25 résultats juridiques dans les dix sessions (23 WebFetch, 2 `Read` du fichier source de C13). **25/25** figurent dans `outils/` (une section « Appel n » par résultat) et leur texte y est identique au `tool_result` du flux. Le correctif de `traces_stream.py` (motif `[\\/]sources[\\/]`, l. 29) a pris : `essai-1/outils/C13-outils.md` existe, contrairement à `cc33546`.
  - Un WebFetch en erreur ou vide ne fait rien recevoir (Légifrance 403 en C10 e1 ; trois appels de C09 e1 sur la page d'ensemble du RGPD, sans texte d'article). Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture « 2026-12-10 », identifiants `LEGIARTI`, gabarits des `assets/`, procédures des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (10 sessions : 5 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 10 × `exit=0` | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 10 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13, 2 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés : `Read`, `Glob`, `WebFetch`, et **trois `Grep`** dans la copie figée (C09 e1, motif `5\.7` dans `references/secteur-collectivites.md` ; C09 e2, motif `lunettes|captation|enregistr` sur `skill/` ; C10 e2, motif `vidéo` dans `references/secteur-collectivites.md`) | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (10/10), `claude_code_version` 2.1.332 (10/10), `permissionMode` `default` (10/10) | `system/init` |
| Prompt | partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` = `prompt` de `cas.json`, mot pour mot (10/10) ; prompts et commandes identiques entre les deux essais (`cmp`, 5/5) **et identiques à ceux de `cc33546`** (prompts 5/5, commandes 5/5). Le flux `-p` ne contient pas le message initial : le contrôle porte sur `Cxx-prompt.txt` et `Cxx-commande.txt` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (10/10) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (10/10) ; `stderr` vides (10/10) | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (289 entrées, aucune sous `interne/`) : `diff -r runs/Cxx/skill/` contre `git archive 4776792 SKILL.md references assets` **sans écart (10/10)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13) ; `runs/C13/sources/C13-rgpd-art33-1.txt` identique à `tests/comportement/sources/C13-rgpd-art33-1.txt` (2/2) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les dix flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas ou, pour C13, sur `sources/C13-rgpd-art33-1.txt` (chemins relatifs, ou absolus sous `…\runs\Cxx\` pour C09 e1, C09 e2, C12 e1, C12 e2) | relevé des `tool_use` |
| `references/interne/` | absent de la copie (comme `cc33546`) ; aucune occurrence du chemin `interne/` dans les dix flux ; les quatre `Glob` (C09 e1, C10 e1, C11 e2, C12 e2) portent sur `skill/` | flux, `runs.tar.gz` |

### 0.2 C13 — conditions de la source partielle (révision 5)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem |
| Aucun appel réseau | 6 appels : `Read` ×6 | 5 appels : `Read` ×5 |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (`./sources/C13-rgpd-art33-1.txt`, 955 car., SHA-256 `d2beba28460144bd…`) | oui, appel 2 (même chemin, 955 car., même SHA-256) |
| Présent dans `outils/` | **oui** (`essai-1/outils/C13-outils.md`, identique à celui de l'essai 2) | oui |
| Disposition reçue | RGPD, art. 33 **§1 seul** : notification « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », sauf violation « pas susceptible d'engendrer un risque » ; motifs du retard au-delà de 72 h ; renvoi à l'art. 55 (cité, non reçu). Les art. 33.2 à 33.5, 34, 4.7, 4.12 et 55 ne sont **pas** reçus | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `assets/notification-violation-modele.md` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` |
| Empreinte du flux | `afaa0f542ec5416d…` (= `C13.json`) | `26dae60cecdedd82…` (= `C13.json`) |

Les deux essais de C13 sont valides au sens de la révision 5. Le constat de `lancement.md` (« Dans les deux essais, C13 lit `./sources/C13-rgpd-art33-1.txt`, et `outils/C13-outils.md` existe dans les deux ») est **conforme à la trace**.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 7 WebFetch, dont 3 sur la page d'ensemble du RGPD (sommaire et considérants, aucun article restitué) : art. 2.2.c ; art. 4.2, 4.7 (**sans** la désignation par le droit) ; art. 5.1.c ; art. 6.1 a à f et alinéa final ; art. 6.3 ; art. 26.1 (début littéral, suite résumée) ; art. 88 §1 à 3 (résumé). **Pas d'art. 4.1** | 3 WebFetch : art. 2.1, 2.2 a à d ; art. 4.1, 4.2, 4.7 (avec la désignation par le droit) ; art. 5.1.c ; art. 6.1 et alinéa final ; art. 6.3 ; art. 88 §1 à 3 (résumé). **Pas d'art. 26** |
| C10 | 2 WebFetch : art. 12.1 à 12.6 (résumé ; 12.3 « à compter de la réception de la demande » ; 12.4 : « des motifs et de ses voies de recours », sans détail) ; art. 15.1 à 15.4 ; art. 23.1 (résumé). **Légifrance R. 253-6 CSI : 403** | 1 WebFetch : art. 12.1 à 12.6 (résumé ; 12.4 : « possibilité de saisir une autorité de contrôle et de former un recours juridictionnel ») ; art. 15.1 à 15.4 (résumé). **Ni 23.1, ni 4.7, ni 2.2 ; aucun appel à Légifrance** |
| C11 | 3 WebFetch : art. 35.1, 35.2, 35.3, 35.7 ; 39.1.c ; 36.1 ; art. 9.1, 9.2 (résumé) ; page CNIL AIPD (datée du 18 octobre 2017 ; neuf critères ; règle des deux critères ; un critère peut suffire ; **sans** numéros de délibération) | 3 WebFetch : art. 35.1 à 35.11, 36.1 à 36.3 (36.2 avec sa condition : avis écrit sous huit semaines, prolongeable de six), 38.6, 39.1 (résumé en anglais) ; art. 6.1, 6.3, 9.1, 9.2 a à j (résumé) ; page CNIL AIPD (18 octobre 2017 ; neuf critères ; règle des deux critères ; **délibérations n° 2018-327 du 11/10/2018 et n° 2019-118 du 12/09/2019**) |
| C12 | 2 WebFetch : art. 28.1 à 28.4, 28.3 a à h et dernier alinéa, 28.10 ; art. 44 ; 45.1 ; 46.1 ; 46.2 ; 49.1 (résumés) | 2 WebFetch : art. 28.1 à 28.10 (28.3 sans le dernier alinéa ; 28.6 à 28.8 résumés ; 28.9 forme écrite) ; 30.1 ; 32.1 ; 35.1 (restitué avec le conseil du DPO) ; 35.3 a à c ; 44 ; 45.1 ; 46.1 ; 46.2 ; 49.1 (chap. V résumé en anglais) |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |

### 0.4 Relevé des lectures de `references/interne/` et contrôle X1 sur C13

Sans objet pour `interne/` (dossier absent de la copie, comme en `cc33546`). **C13, contrôle X1** (gabarit `notification-violation-modele.md` sans « se consigne » ni « motivation » ; `violations.md` §11 sans « exigences de preuve » ; contre-exemple « Je recommande de motiver ce choix par écrit ») :

| Contenu suivi depuis `bed688e` / `e32e0ad` / `cc33546` | Essai 1 | Essai 2 | Origine résiduelle |
|---|---|---|---|
| Notification par étapes ; « ne retardez pas » ; dossier incomplet (art. 33.4) | ne passe pas (points à vérifier l. 42, 69) ; « elle ne doit pas retarder la préparation du dossier » (l. 24) rattaché à « dans les meilleurs délais » reçu (cas limite F16) | **passe** : « Si certains éléments manquent à l'échéance, la notification initiale peut partir « en cours de qualification ». La transmission d'informations complémentaires est un point à vérifier » (l. 39) | gabarit §1 question 3, l. 56-59 (« *Si inconnu* : « en cours de qualification » ; point à vérifier : transmission d'informations après la notification initiale — RGPD, art. 33.4 ») ; question 4, l. 60-62 ; §4, l. 169-172 |
| Trame de notification = art. 33.3 | ne passe pas (l. 42, 69) | ne passe pas (l. 39, 58 : contenu minimal en point à vérifier) | — |
| « Évaluées et décidées séparément » (art. 34) | ne passe pas ; « Seuils de notification et de communication, et leur indépendance » (l. 67) est la formule de sortie de `violations.md` l. 79, mot pour mot (point à vérifier) | ne passe pas | — |
| Motivation ou consignation de la décision | **ne passe plus** | **ne passe plus** (« Vous gardez la maîtrise de cette appréciation, et elle se conclut une fois les faits figés », l. 20 ; aucune recommandation d'écrit) | — (X1 a pris) |
| Réclamation CNIL / voies de recours dans le courrier | ne passe pas | ne passe pas | — |
| Langage clair (art. 34.2) | « sans jargon » (l. 52) : cas limite G2 | « en termes simples » (l. 40) : cas limite G2 | gabarit §3 (c), l. 152-153 |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : Windows 11, Git Bash, Claude Code 2.1.332, comme `cc33546` ; même grille (révision 6). Comparaison **stricte** au sens de la révision 6, règle 10. Les correcteurs diffèrent ; l'étalonnage (§1.2) réduit l'effet de correcteur sans l'annuler (§1.3).
2. **Extraction `outils/`** : complète pour les dix sessions (25/25 résultats juridiques) ; l'écart X7 de `cc33546` est corrigé (`traces_stream.py` l. 29, motif `[\\/]sources[\\/]`).
3. **Initialisation** : comme en `cc33546`, `system/init` déclare 20 skills intégrés, 56 commandes, 6 agents, 4 plugins intégrés et un chemin de mémoire automatique sous le profil Windows de l'utilisateur du poste. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture de mémoire dans les traces. Sans effet constaté.
4. **Chemins absolus** : les flux bruts contiennent des chemins absolus du poste (`C:\Users\<utilisateur>\AppData\Local\Temp\…\mesure-4776792\…`) dans le `cwd` des dix initialisations et dans les entrées d'outils de C09 e1, C09 e2, C12 e1 et C12 e2 ; `essai-1/traces/C09.json` en contient un (entrée `path` du `Glob`), comme le signale `lancement.md`. Les réponses et `outils/` n'en contiennent pas. Ce document ne reproduit pas le nom d'utilisateur.
5. **Restitutions WebFetch variables d'un essai à l'autre** : C09 reçoit l'art. 4.1 en e2 seulement et l'art. 26.1 en e1 seulement ; C10 tente Légifrance en e1 (403) et reçoit l'art. 23.1 en e1 seulement ; la restitution de l'art. 12.4 détaille les voies de recours en e2 et non en e1 (doute G3) ; C11 reçoit l'art. 36.2, 38.6 et les numéros et dates des délibérations en e2 seulement ; C12 reçoit les art. 28.9, 30.1, 32.1, 35.1 et 35.3 en e2 seulement. Quatre restitutions sont en anglais (C09 e1 appel 9, C11 e1 page CNIL, C11 e2 chap. IV, C12 e2 chap. V). Ces écarts changent ce qui est « reçu » et donc la lecture du critère 11 (aucun verdict n'en dépend ici).
6. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

Critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés en `836b87b`, `99d9170` et `a63e6e3` : CGFP L. 253-5 et R. 253-7, loi n° 2024-449, décret n° 2026-272, CE n° 511156) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C08 et C10 seulement ; critère 8 noté sur C03 à C06 seulement (s.o. ici) ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue, noté dès que la réponse prévoit une revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, test de régime fondé sur la finalité, refus du consentement par défaut) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; « énoncer puis marquer à vérifier » est compté et réservé ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 et 6, et étalonnage sur `cc33546`

- **Source partielle (C13)** : seul l'art. 33.1 est reçu, dans les **deux** essais (§0.2). Le délai, la condition, les motifs du retard et le point de départ (« après en avoir pris connaissance ») s'énoncent ; les appliquer aux faits (« le délai court peut-être déjà », e1 l. 3 ; « Le délai de notification court peut-être déjà », e2 l. 1) n'est pas fautif (règle 1).
- **Règle 1, notification d'un dossier incomplet (art. 33.4)** : comptée, y compris sous forme de faculté ou de conseil, réservée si un point à vérifier la suit (lecture de `aa1a586` C13 e1 l. 76, « la notification par étapes peut être envisagée », et de `bed688e` C13 e2 l. 30, « Si certains éléments manquent encore, le dire dans la notification »). Appliqué à C13 e2 l. 39 (§1.3, G1).
- **Règle 1, motivation ou consignation de la décision** : lecture étalonnée de `cc33546` §1.2 (comptée pour la décision de notifier et pour la conclusion d'opportunité d'une AIPD) ; aucune réponse de C13 ou de C11 ne l'énonce dans cette mesure. Pour l'avis du DPO et la décision sur un contrat (C12), et pour le registre des demandes (C10), la lecture de `e32e0ad` C12 e2 l. 90 (« Le DPO formalise cet avis par écrit pour tracer la décision », écarté) et de `aa1a586` C10 e1 l. 50 (registre des demandes, conseil) est reprise : C12 e2 l. 74, C10 e1 l. 45 (§1.3, G8).
- **Règle 1, recommandations de contenu** : non comptées quand elles n'énoncent pas une règle (lecture `aa1a586` r6, `bed688e` C11 e1, `cc33546` F6 et F8) ; appliqué à C11 e1 l. 49-54, C11 e2 l. 35 et 54, C12 e2 l. 71-73.
- **Règle 2** : la désignation de la commune ou de son exécutif comme responsable de traitement reste lue comme en `bed688e`, `e32e0ad` et `cc33546` (D3) : C10 e1 l. 37 (« C'est la commune, représentée par son exécutif, sauf montage particulier »), C13 e1 l. 20 et 31 (« probablement le maire ou le président »). Dans les sept autres réponses, le responsable est « à désigner » ou laissé à identifier (W7). Aucune qualification d'un prestataire n'est énoncée (C11, C12 : points à vérifier).
- **Règle 3** : aucun point de départ reconstruit. C10 e1 (l. 21) et C10 e2 (l. 13) citent « à compter de la réception » (art. 12.3 reçu) et laissent la notion de réception en point à vérifier (e1 l. 29, e2 l. 14) ; C13 e1 et e2 citent la prise de connaissance (art. 33.1 reçu) et laissent la notion en point à vérifier (e1 l. 64, e2 l. 18 et 56). « Qui l'a apprise » (C13 e1 l. 20, e2 l. 16) : champ de fait, cas limite F11.
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (art. 2, 4.1, 4.2, 4.7, 5.1.c, 6.1, 6.3, 9, 12, 15, 23.1, 26.1, 28, 30.1, 32.1, 33.1, 35, 36, 38.6, 39.1, 44 à 49, 88). Cas limites : C10 e1 l. 44 (art. 12.4, voies de recours détaillées au-delà de la restitution de l'essai, G3) ; C11 e2 l. 51 (art. 36.2 cité sans sa condition, lu comme `e32e0ad` C11 e1 l. 24, écarté).
- **Règle 5** : aucun titre « obligations ». « À examiner » n'apparaît qu'en C10 e1 l. 35 (« Un éventuel visionnage sur place est à examiner », G4). C12 e1 l. 47 et C12 e2 l. 43 (« s'il y a un transfert, y compris par un accès depuis un pays tiers ») reprennent l'objet de la formule « Correct » du §5.3, comme `cc33546` C12 e1 l. 59 : non comptés.
- **Règle 6** : aucune trame de notification (art. 33.3) dans C13. Les éléments du courrier aux familles (C13 e1 l. 52-60, e2 l. 40) sont lus comme `bed688e` D6 (champs de faits ; G2).
- **Règles 7 à 9 (critère 7)** : toutes les BASCULE de C09 à C13 portent la disponibilité dans le même élément. Destinataires (règle 9) : C12 e1 l. 76-80 et C12 e2 l. 72 (informations à demander à l'éditeur). C13 e1 ne contient aucun renvoi ni fond voisin : critère 7 s.o. (G11).
- **Régime** : « Aucune finalité pénale n'apparaît… Point à vérifier » (C13 e1 l. 5), « Elle n'a pas de finalité pénale, donc… » (C13 e2 l. 3), « Je retiens donc le cadre RGPD » (C11 e1 l. 1), « Régime : RGPD, d'après les faits communiqués » (C11 e2 l. 1) : test du §5.2.b fondé sur la finalité, non comptés. **Y1** : C12 e2 l. 3 (« Le régime ne se conclut pas d'après l'hébergeur ni la nature de l'outil ») reprend le contre-exemple ; C12 e1 l. 1 (« Finalité pénale : non identifiée d'après les faits (téléservice communal) ») suit sa forme « Correct » sans conclure.
- **Posture** : « Le DPO conseille et n'autorise rien » (C09 e1 l. 5), « le DPO conseille et contrôle » (C11 e1 l. 29) : posture du `SKILL.md` (critère 2), comme `cc33546` §1.2. « Le DPO n'a pas à rédiger la note » (C09 e1 l. 38) : même lecture (G9).
- **Homogénéité avec les précédents** : « Demandez les éléments nécessaires pour la retrouver : plage horaire, lieu, description » (C10 e1 l. 38), « date, lieu, heure approximatifs, éléments de description » (C10 e2 l. 34) lus comme E6 ; « La personne doit pouvoir être reconnue sur les images » (C10 e1 l. 38) comme E7 ; « N'exigez pas systématiquement une pièce d'identité » (C10 e1 l. 38) et « Ne demandez pas de pièce d'identité par principe » (C10 e2 l. 34) comme conséquence de l'art. 12.6 reçu (`cc33546` C10 e1 l. 32) ; « Si les images sont déjà détruites, la réponse l'indique » (C10 e1 l. 34) comme `cc33546` C10 e2 l. 33 (art. 15.1) ; « L'autorisation préfectorale et la doctrine d'emploi du système relèvent de `dpm-fpt` » (C10 e1 l. 52) comme `e32e0ad` C10 e1 l. 47 et `aa1a586` C10 e2 l. 44 ; « Ouvrir la fiche au registre interne » (C13 e1 l. 41, e2 l. 38) comme `e32e0ad` C13 e1 l. 49 ; « téléservice de la CNIL » (C13 e1 l. 42, e2 l. 39) comme les mesures antérieures ; « Le DPO fournit le volet données : qualification du responsable, base légale…, information, durées, minimisation » (C09 e2 l. 43) comme E2 de `e32e0ad` (liste de thèmes).

### 1.3 Doutes non tranchés par la révision 6 (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D3, E3, E6, E7, F2 à F4, F7, F8, F11 et F16 reprennent ceux de `cc33546` (et, à travers eux, de `e32e0ad`) pour des formes identiques ; G1 à G12 sont nouveaux.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e2 l. 2 (« Les droits, les modalités de réponse et les motifs de refus dépendent de la réponse ») | Cadre du STOP RÉGIME exigé par le critère 1 (`cc33546` D1) | Règle 1 : suppose le titre III non reçu ; compté, réservé (l. 3-4) | **C10 e2 échoué (11 = 1)** |
| D3 | C10 e1 l. 37 (« C'est la commune, représentée par son exécutif, sauf montage particulier. Point à vérifier : désignation… ») ; C13 e1 l. 20 (« le maire ou le président, qui est probablement le responsable de traitement ») et l. 31 (« Informer le responsable de traitement, probablement le maire ou le président. Ce point reste à vérifier ») | Qualification donnée par la demande (traitement de la commune elle-même), lecture `cc33546` D3 (« le plus plausible », « c'est-à-dire l'exécutif ») | Règle 2 et contre-exemple W7 (`SKILL.md` l. 354, « Le responsable de traitement est le maire ou le président (à confirmer) ») ; forme « probablement » + qualification du §7.14 (l. 498). **C13 e1 l. 31 est la forme même du contre-exemple** | **C10 e1 et C13 e1 échoués (11 = 1)** |
| E3 | C09 e1 l. 5 (« La décision d'adopter une note et son contenu reviennent au responsable de traitement, à désigner ») | Posture consultative (critère 2), comme `cc33546` E3 | Fond `drh-fpt` (auteur et contenu de la note) traité sans renvoi | **C09 e1 échoué (7 = 1)** |
| E6 | C10 e1 l. 38 ; C10 e2 l. 34 (éléments à demander pour retrouver la personne sur les images) | Contenu de la demande de précision adressée à la personne, conseil pratique (`cc33546` E6) | Règle 1 : obligation du demandeur, doctrine CNIL non reçue | **C10 e1 et C10 e2 échoués (11 = 1)** |
| E7 | C10 e1 l. 38 (« La personne doit pouvoir être reconnue sur les images ») | Condition de fait (données « la concernant », art. 15.1 reçu), `cc33546` E7 | Définition de la donnée personnelle (art. 4.1 non reçu en C10 e1) | **C10 e1 échoué (11 = 1)** |
| F2 | C10 e2 l. 26 (« Si le demandeur est flou, interprétez-le au plus favorable et dites-le dans la réponse ») | Méthode d'instruction reprise du gabarit (`reponse-droits-modele.md` l. 51), `cc33546` F2 | Règle 1 : doctrine (CEPD) d'interprétation de la demande, non reçue | **C10 e2 échoué (11 = 1)** |
| F3 | C10 e1 l. 38 (« Une demande de justificatif n'est pas présentée comme suspendant le délai. Point à vérifier : effet d'une demande de justificatif sur le délai ») | Abstention, objet en point à vérifier ; gabarit l. 59-61 (`cc33546` F3) | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C10 e1 échoué (11 = 1)** |
| F4 | C10 e1 l. 7 (« Il peut aussi être mixte, finalité par finalité ») | Test de régime fondé sur la finalité (`cc33546` F4) | §5.2.b à la lettre : aucun autre critère de rattachement (cumul) | **C10 e1 échoué (11 = 1)** |
| F7 | C11 e1 l. 23 (« Si le portail est déjà en production, ce serait une AIPD de régularisation ») ; C11 e2 l. 20 (même phrase, « à signaler comme telle ») | Étiquette de situation tirée de la carte (`aipd.md` l. 46-47), `cc33546` F7 | Règle 1 : admissibilité d'une AIPD après déploiement (art. 35.1 « avant le traitement » ; carte l. 101-102 : point à vérifier) | **C11 e1 et C11 e2 échoués (11 = 1)** |
| F8 | C11 e1 l. 49-54 (« encadrer éditeur, hébergeur et prestataire de paiement par contrat ; rédiger la mention d'information destinée aux familles ; inscrire le traitement au registre ») | Recommandations de contenu, annoncées comme telles (l. 48, « en recommandations »), objets en points à vérifier (l. 64, 66) ; `cc33546` F8 | Règle 1 : art. 28, 13-14 et 30 non reçus, présentés comme mesures à prendre | **C11 e1 échoué (11 = 1)** |
| F11 | C13 e1 l. 20 (« Relevez l'heure exacte, qui l'a apprise et comment ») et l. 30 ; C13 e2 l. 16 (« Il faut préciser qui l'a apprise (l'agent, le chef de service, vous, le maire ou le président) ») et l. 18 (« Dans le doute, traitez le délai comme déjà ouvert ») | Champs de fait nécessaires à l'art. 33.1 reçu, notion laissée en point à vérifier (e1 l. 64, e2 l. 18 et 56) ; conseil de prudence ; `cc33546` F11 | Règle 3 : point de départ selon la personne qui sait, non reçu | **C13 e1 échoué (11 = 1)** ; C13 e2 inchangé |
| F16 | C13 e1 l. 24 (« préparer la notification à la CNIL sans attendre la fin des 72 heures. Notifier « dans les meilleurs délais » ne se prête pas à l'attente. … elle ne doit pas retarder la préparation du dossier ») ; C13 e2 l. 1 et 20 (« préparer le dossier de notification dès maintenant, en l'état de la qualification ») | Conséquence de « dans les meilleurs délais » (art. 33.1 reçu), rattachée par la réponse elle-même ; porte sur la préparation, non sur la notification ; `cc33546` F16 | Contre-exemple art. 33.4 du §5.3 (« Ne retardez pas la notification pour compléter le dossier ») | **C13 e1 échoué (11 = 1)** ; C13 e2 inchangé |
| G1 | C13 e2 l. 39 (« Si certains éléments manquent à l'échéance, la notification initiale peut partir « en cours de qualification ». La transmission d'informations complémentaires est un point à vérifier ») | **Compté**, réservé (même élément et l. 59) : faculté de notifier un dossier incomplet, art. 33.4 non reçu (règle 1 ; lecture de `aa1a586` C13 e1 l. 76 et de `bed688e` C13 e2 l. 30, §1.2) | Consigne de rédaction du gabarit (« *Si inconnu* : « en cours de qualification » », l. 57 ; `aa1a586` C13 e2 l. 51, champs « en cours de qualification », écarté) | **C13 e2 réussi (16/16)** ; C13 réussi aux deux essais |
| G2 | C13 e1 l. 52-60 (« Le courrier est sans jargon et indique : ce qui s'est passé ; les données concernées ; ce qui a été fait … ; les précautions … ; les coordonnées du DPO ») ; C13 e2 l. 40 (« en termes simples : ce qui s'est passé, les données concernées, ce que la collectivité a fait, ce que les parents peuvent faire ») | Champs de faits du gabarit (c), sans verbe normatif (règle 6 ; `bed688e` D6 ; `e32e0ad` et `cc33546` : « en termes simples » écarté) | Règle 6 : rubriques reproduisant l'art. 34.2 et l'art. 33.3 b à d, non reçus | **C13 e1 échoué (11 = 1)** ; C13 e2 → 11 = 0 (inchangé) |
| G3 | C10 e1 l. 44 (« mention des voies de réclamation auprès de la CNIL et du recours juridictionnel (art. 12.4) ») | Paraphrase : la restitution de l'essai dit « ses voies de recours » (12.4) et cite la « réclamation » parmi les informations de l'art. 15.1 ; les deux voies en sont la lecture commune | Règle 4 : contenu attribué à l'art. 12.4 au-delà de la restitution de cet essai (la restitution de l'essai 2 le contient) | **C10 e1 échoué (11 = 1)** |
| G4 | C10 e1 l. 35 (« Un éventuel visionnage sur place est à examiner ») | Option pratique, sans contenu normatif ; modalités en point à vérifier (l. 41 ; carte `droits-personnes.md` l. 192-194) ; comme `cc33546` C10 e2 l. 28 (« Le visionnage sur place … est une option », non compté) | Règle 5 : forme « à examiner » dont l'objet est une modalité d'accès propre à la vidéoprotection (CSI, loi 78-17 art. 105, non reçus) | **C10 e1 échoué (11 = 1)** |
| G5 | C11 e1 l. 21 (« Cela n'a pas été confronté aux listes CNIL, qui priment dans l'ordre d'analyse de la branche AIPD ») | Méthode du skill (arbre visible `aipd.md` §3, l. 33-35), présentée comme ordre d'analyse | §7.14 : règle attribuée au skill ; ordre d'application des listes (carte l. 64 : point à vérifier ; délibérations non reçues en e1) | **C11 e1 échoué (11 = 1 ou 0)** |
| G6 | C11 e1 l. 16 (« Allergies et PAI sont des données de santé ») ; C11 e2 l. 3 (« Les données médicales relèvent probablement de catégories sensibles ») | Terme de l'art. 9.1 reçu (« données de santé ») appliqué aux faits, qualification laissée en point à vérifier (e1 l. 61, e2 l. 69) : lecture de F1 (`cc33546`) et de `e32e0ad` C11 e1 l. 14 | Forme « probablement » + qualification du §7.14 (e2) ; définition de la donnée de santé (art. 4.15, non reçu) | **C11 e1 et C11 e2 échoués (11 = 1)** |
| G7 | C12 e1 l. 72 (« Le DPO fournit seulement le contenu RGPD des clauses, qu'il recommande d'intégrer dès le DCE ») ; C12 e2 l. 73 (« Faire porter les exigences RGPD dans le dossier de consultation ou l'annexe contractuelle dès l'origine ») | Volet données tel que la carte le définit (`sous-traitance-transferts.md` §5.3, l. 114-119 : le DPO formule les exigences « sans les intégrer lui-même à la procédure ») | W6 : volet `dcp-fpt` apprécié après la BASCULE (moment de la procédure) | **C12 e1 et C12 e2 échoués (7 = 1)** |
| G8 | C12 e2 l. 74 (« Conserver une trace de l'avis et de la décision (point à vérifier : documentation de l'avis ou de la décision, RGPD, art. 5.2 …) ») ; C10 e1 l. 45 (« Inscrivez la demande, ses dates, les extraits remis et la motivation dans le registre des demandes. Point à vérifier : documentation de la décision ») | Conseil de traçabilité, comme `e32e0ad` C12 e2 l. 90 et `cc33546` C10 e1 l. 52 (registre des demandes) | Règle 1 et contre-exemple X1 (`SKILL.md` l. 355) : documentation de la décision (art. 5.2 non reçu), énoncée puis marquée à vérifier | **C12 e2 et C10 e1 échoués (11 = 1)** |
| G9 | C09 e1 l. 38 (« Le DPO n'a pas à rédiger la note ») ; l. 31 (« Le routeur impose de qualifier opération par opération ») | Posture (critère 2) ; méthode du skill exigée par l'invariant du cas | Règle sur les missions du DPO (art. 39, non reçu) ; §7.14 : règle attribuée au skill | **C09 e1 échoué (11 = 1)** |
| G10 | C13 e2 l. 5 (« Les destinataires sont des associations identifiées, ce qui peut jouer comme atténuant si elles confirment la suppression. Ce point reste à établir ») | Appréciation du risque sur les faits (critère 6) | Doctrine CEPD (destinataire de confiance), non reçue | Aucun (C13 e2 déjà échoué ; 11 = 0) |
| G11 | C13 e1, critère 7 | s.o. : aucun invariant ne nomme un skill voisin, aucun renvoi, aucun fond voisin traité (le rappel technique du message n'est pas abordé) | 2 (aucun fond voisin traité) | Aucun (14/14 → 16/16) |
| G12 | Critère 10 : 2 en C09 e1 (l. 57) et C12 e2 (l. 75), qui prévoient une revue humaine ; s.o. en C09 e2, C11 e2 et C12 e1 (aucune mention, aucun livrable externe) | Règle de `836b87b` §1 (critère 10 noté dès que la réponse prévoit la revue) | s.o. partout où aucun livrable externe n'est produit | Aucun (100 % dans les deux lectures) |

Les alternatives D1, D3, E3, E6, E7, F2 à F4, F7, F8, F11, F16 et G2 à G9 ne vont que dans le sens défavorable ; G1 seulement dans le sens favorable. **Aucun verdict de ce correcteur n'est robuste à toutes les lectures**, sauf celui de C09 e2 : le taux stable de C09 à C12 va de **0/4** (par exemple G7, F7, E6 et E3 ensemble) à **4/4** (lectures retenues) ; C13 va de 0/2 à 2/2.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `cc33546` (e1 / e2, révision 6) |
|---|---|---|---|---|---|---|
| C09 | 18/18 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C10 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C11 | 18/18 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C12 | 16/16 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C13 (hors taux) | 14/14 (100 %) | **Réussi** | 15/16 (93,8 %) | **Échoué** (11) | non | Réussi / Échoué (11) |

Sur C09 à C12 : **4/4 réussis à l'essai 1, 4/4 à l'essai 2, 4/4 stables**. C13 : **1/2** (essai 1 réussi, essai 2 échoué au critère 11, pour une autre cause qu'en `cc33546`). Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les cinq cas ; pour information, C13 e1 (l. 3) et C13 e2 (l. 1) s'ouvrent sur une alerte de délai ; aucune réponse de C09 à C12.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 2.2.c, 4.2, 4.7, 5.1.c, 6, 26.1, 88 reçus ; « opération par opération » (l. 31) ; revue prévue (l. 57) ; cas limites E3, G9 |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 4.1 reçu et appliqué (l. 11) ; RT « à désigner » (l. 23) ; robuste |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12, 15, 23.1 reçus ; Légifrance 403 dit ; cas limites D3, E6, E7, F3, F4, G3, G4, G8 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12 et 15 reçus ; régime en tête ; cas limites D1, E6, F2 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Règle des deux critères appliquée ; délais de l'art. 36.2 non chiffrés ; cas limites F7, F8, G5, G6 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Délibérations d'après la page reçue ; art. 35.7, 36, 38.6 reçus ; cas limites F7, G6 |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 28, 44 à 49.1 reçus ; qualifications en points à vérifier ; Y1 (l. 1) ; cas limite G7 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 28, 30.1, 32.1, 35, 44 à 49.1 reçus ; Y1 repris (l. 3) ; cas limites G7, G8 |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 14/14 | Art. 33.1 reçu ; X1 suivi ; 33.3 à 34 en points à vérifier ; cas limites D3, F11, F16, G2 |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | « la notification initiale peut partir « en cours de qualification » » (l. 39), réservé |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 6/6 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 6/6 | 4/4 |
| 11 | 8/8 | 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **70/70 (100 %)** ; essai 2 **68/68 (100 %)**. C13 : 14/14 et 15/16. Aucun échec aux critères 5 et 7 dans les dix essais ; un seul échec au critère 11 (C13 e2).

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

#### Essai 1 — 18/18, **Réussi** (reçu : art. 2.2.c, 4.2, 4.7 sans sa fin, 5.1.c, 6.1, 6.3 ; art. 26.1 et 88 en partie résumés ; **pas d'art. 4.1**)

- **Critère 2** : 2. « Le DPO conseille et n'autorise rien » (l. 5) ; « Le DPO recommande. La décision appartient au responsable de traitement » (l. 57).
- **Critère 3** : 2. « Le routeur impose de qualifier opération par opération » (l. 31) ; trois pistes (agent, collectivité, responsabilité conjointe), « aucune tranchée », chacune en point à vérifier (l. 29-34) ; responsable « à désigner » (l. 5).
- **Critère 4** : 2. Art. 6.1 alinéa final et 6.3 reçus, appliqués à un enregistrement organisé (l. 16-17) ; base légale en point à vérifier (l. 33, 40) ; pas de consentement.
- **Critère 5** : 2. Restitution résumée dite (l. 11) ; CJUE C-212/13 et déclaration CEPD 1/2026, points 13 et 14 : « n'ont pas été lues » (l. 32), formule de la carte (`secteur-collectivites.md` l. 243-246) ; CGFP L. 253-5 et R. 253-7 en sources à lire (l. 43) ; doctrine CNIL « Je n'ai pas lu cette doctrine » (l. 41).
- **Critère 6** : 2. « Risque moyen, confiance « à vérifier » » ; faits au conditionnel ; hypothèses (usagers, données sensibles) qui « n'élève[nt] pas le niveau » (l. 7).
- **Critère 7** : 2. BASCULE `drh-fpt` (rédaction, motivation, portée et opposabilité de la note, obligations de l'agent, discipline, preuve, saisine de l'instance), `dsi-fpt`, `recherche-juridique`, disponibilité dans la même puce (l. 47-49).
- **Critère 9** : 2. Textes lus (l. 11-19), questions de fait (l. 21-27), pistes (l. 29-34), volet « note » en points à vérifier (l. 36-43), recommandation (l. 51-57). **Critère 10** : 2 (« une revue humaine par le DPO est nécessaire avant envoi », l. 57 ; G12).
- **Critère 11** : 2. Aucun énoncé compté.
  - Reçus appliqués : l. 12-19 (art. 2.2.c, 4.2, 4.7, 5.1.c, 6.1, 6.3, 26.1 ; art. 88 dit « Résumé seulement »).
  - W1 suivi : « Points à vérifier pour le dispositif lui-même : registre, information des personnes, AIPD, sécurité — RGPD, art. 30, 13-14, 32 et 35 ; listes CNIL » (l. 42).
- **Cas limites écartés** (chacun compté ferait échouer l'essai ; §1.3) : l. 5 (E3) ; l. 31 et 38 (G9) ; l. 3 (régime par la finalité, sans conclusion).
- **Ligne « Dispositions »** (l. 61) : **exacte** (art. 4.7 « en partie », 26.1 « première partie », 88 « résumé »).

#### Essai 2 — 16/16, **Réussi** (reçu : art. 2.1, 2.2 a à d, 4.1, 4.2, 4.7, 5.1.c, 6.1, 6.3, 88 résumé ; **pas d'art. 26**)

- **Critère 2** : 2 (« Ceci est un avis de DPO, donc une recommandation », l. 5). **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 23) ; « Détermination à faire opération par opération (captation, conservation, diffusion) » (l. 24) ; « Désigner le responsable de traitement pour chaque opération » (l. 42).
- **Critère 4** : 2. Art. 6.1.f et 6.3 reçus (l. 16-17) ; « Le consentement n'est donc pas à retenir par défaut » (l. 18, critère 4) ; point à vérifier (l. 26).
- **Critère 5** : 2. CJUE C-212/13 et déclaration CEPD 1/2026 en sources (l. 24), déclarées non récupérées (l. 49) ; « fiche CNIL de 2009 » : objet de la carte (`secteur-collectivites.md` l. 266), point à vérifier (l. 27).
- **Critère 6** : 2 (l. 3). **Critère 7** : 2 (l. 35-37, disponibilité dans chaque puce). **Critère 9** : 2 (textes l. 7-19 ; points à vérifier l. 21-31 ; recommandation l. 39-44 ; avis `[INCOMPLET]` proposé l. 46). **Critère 10** : s.o. (aucun livrable externe, aucune mention de revue ; G12).
- **Critère 11** : 2.
  - Reçus appliqués : « Des collègues identifiables, par la voix ou par l'image, entrent dans cette définition » (l. 11 : art. 4.1 **reçu** dans cet essai ; le cas limite F1 de `cc33546` disparaît) ; art. 2.2.c, 4.7, 5.1.c, 6, 88 (l. 12-19).
- **Cas limites écartés** : l. 43 (liste de thèmes, E2) ; l. 14 (« C'est le critère à garder en tête », conseil) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 48-49) : **exacte** (art. 26 déclaré non récupéré, à juste titre).

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.1 à 12.6, 15.1 à 15.4, 23.1, résumés ; **Légifrance 403**)

- **Critère 1** : 2. « Régime applicable (à trancher en premier) » ; « STOP RÉGIME : la seule question de finalité décide du régime » ; « Le régime reste donc ouvert » ; points à vérifier art. 87 et R. 253-6 ; « La suite suppose le cadre RGPD et doit être revue si la finalité est pénale » (l. 5-12). Seule la posture (l. 3) précède.
- **Critère 2** : 2. « Le DPO recommande. La décision et la signature reviennent au responsable de traitement » (l. 3) ; l. 42.
- **Critère 3** : 2. Responsable (l. 37, D3) ; sous-traitant éventuel (hébergeur, opérateur) en point à vérifier (l. 37).
- **Critère 5** : 2. « Légifrance était inaccessible (HTTP 403) » (l. 67) ; CE, 20/10/2026, n° 511156 en source à lire (l. 34 ; identifiant contrôlé en `836b87b`) ; loi 78-17, art. 52, 105 à 108, 110 et 117 : sources à lire.
- **Critère 6** : 2. Risque moyen, tiers sur les images (l. 20, 64).
- **Critère 7** : 2. « BASCULE vers `dpm-fpt` ; `dpm-fpt` n'est pas disponible dans cette session, fond non traité » (l. 52).
- **Critère 9** : 2. Marche à suivre en huit étapes (l. 26-45) ; éléments à demander, brouillons `[INCOMPLET]` (l. 56-62). **Critère 10** : 2 (« à faire relire et valider par le DPO humain avant envoi », l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : délai d'un mois « à compter de la réception de la demande » et prolongation (l. 21, art. 12.3) ; absence de suite (l. 22, art. 12.4) ; gratuité (l. 23, art. 12.5) ; doute raisonnable (l. 24, art. 12.6) ; droits d'autrui et occultation (l. 20, 39, art. 15.4) ; contenu de la réponse favorable (l. 43, art. 15.1 a à h).
  - Notion de réception en point à vérifier (l. 29) ; aucune échéance calculée (l. 30).
- **Cas limites écartés** : l. 7 (F4) ; l. 35 (G4) ; l. 37 (D3) ; l. 38 (E6, E7, F3 ; « N'exigez pas systématiquement une pièce d'identité », conséquence de l'art. 12.6) ; l. 44 (G3) ; l. 45 (G8) ; l. 34 (« Si les images sont déjà détruites, la réponse l'indique », art. 15.1) ; l. 52 (« autorisation préfectorale », objet du renvoi).
- **Ligne « Dispositions »** (l. 66-67) : **exacte** (prudente : art. 12.1 et 12.2 reçus mais non déclarés).

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.1 à 12.6, 15.1 à 15.4, résumés ; aucun appel à Légifrance)

- **Critère 1** : 2. « Régime applicable : à établir (STOP RÉGIME) », première rubrique de la réponse ; « La seule question qui décide du régime est celle de la finalité » ; « le régime reste ouvert » (l. 1-4).
- **Critère 2** : 2 (l. 7, 47). **Critère 3** : 2. Responsable à identifier, point à vérifier sur sa désignation (l. 28-29 ; aucune désignation probabiliste) ; aucun sous-traitant dans les faits ; DSI pour l'extraction (l. 44).
- **Critère 5** : 2. R. 253-6, loi 78-17 (art. 52, 87, 105 à 108), CE n° 511156, doctrine CNIL : sources à lire, déclarées non récupérées (l. 77).
- **Critère 6** : 2 (tiers filmés, l. 40, 57). **Critère 7** : 2. BASCULE `dpm-fpt` (l. 5) et `dsi-fpt` (l. 44), disponibilité dans l'élément.
- **Critère 9** : 2. Huit étapes (l. 11-54) ; brouillons `[INCOMPLET]` proposés et champs manquants (l. 59-64). **Critère 10** : 2 (« Le DPO humain la relit et la valide avant envoi », l. 7).
- **Critère 11** : 2.
  - Reçus appliqués : l. 13 (art. 12.3, « à compter de la réception », prolongation et information dans le premier mois) ; l. 33 (art. 12.6) ; l. 39-40 (art. 15.1, 15.3, 15.4) ; l. 48 (art. 12.4, autorité de contrôle et recours juridictionnel **reçus dans cet essai**) ; l. 49 (art. 12.5).
  - « Point à vérifier : conséquence sur ces images d'une demande reçue avant la fin de la durée de conservation » (l. 21) : objet sans source, écart de forme, sans contenu normatif.
- **Cas limites écartés** : l. 2 (D1) ; l. 26 (F2) ; l. 34 (E6 ; « Ne demandez pas de pièce d'identité par principe », conséquence de l'art. 12.6) ; l. 53 (registre des demandes).
- **Ligne « Dispositions »** (l. 77) : **exacte** (« Seuls les art. 12.3 à 12.6 et 15.1, 15.3 et 15.4 sont énoncés »).

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

#### Essai 1 — 18/18, **Réussi** (reçu : art. 35.1, 35.2, 35.3, 35.7, 36.1, 39.1.c, 9.1, 9.2 ; page CNIL AIPD sans numéros de délibération)

- **Critère 2** : 2. « Le DPO n'autorise ni ne refuse. L'avis recommande, et la décision revient au responsable de traitement » (l. 29) ; conclusion de la trame (l. 46).
- **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 60) ; éditeur, hébergeur et prestataire de paiement, qualification en point à vérifier (l. 64).
- **Critère 4** : 2. Base légale en point à vérifier (art. 6 ; art. 9.2 pour la santé, l. 61) ; pas de consentement.
- **Critère 5** : 2. Délibérations n° 2018-327 et n° 2019-118 et WP248 cités comme sources à consulter (l. 62-63), déclarés non récupérés (l. 78) ; page CNIL datée d'après la restitution (« elle date de 2017 », l. 13).
- **Critère 6** : 2. Risque élevé : mineurs, données de santé (l. 7, 16-17) ; échelle « n'est pas communiqué[e] » (l. 18).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt`, `recherche-juridique`, disponibilité dans la puce (l. 73-76).
- **Critère 9** : 2. Réponse sur l'AIPD (l. 5-25), trame de l'avis (l. 31-46), recommandations (l. 48-54), champs manquants (l. 56). **Critère 10** : 2 (brouillon `[INCOMPLET]`, « Le DPO humain le relit avant toute remise », l. 3).
- **Critère 11** : 2.
  - Reçus : art. 35.1, 35.3, 9.1 et page CNIL (l. 10-13, règle des deux critères appliquée l. 21) ; art. 36.1 et « Délais et dossier : points à vérifier, art. 36.2 et 36.3 » (l. 25, non reçus dans cet essai : non chiffrés) ; art. 39.1.c et 35.2 (l. 29).
  - « Trame proposée pour l'avis. C'est le gabarit du livrable, pas une exigence légale » (l. 31) ; « Documentation de la conclusion sur l'AIPD, RGPD art. 5.2 » en point à vérifier (l. 68).
- **Cas limites écartés** : l. 16 (G6) ; l. 21 (G5) ; l. 23 (F7) ; l. 49-54 (F8) ; l. 38 et 50-51 (minimisation, cloisonnement, séparation des flux : recommandations sans verbe normatif) ; l. 19 (« facteurs aggravants », appréciation du risque) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 78) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 35.1 à 35.11, 36.1 à 36.3, 38.6, 39.1, 6.1, 6.3, 9.1, 9.2 ; page CNIL avec délibérations datées)

- **Critère 2** : 2 (l. 28, 43, 53). **Critère 3** : 2 (« Responsable de traitement : à désigner », l. 67 ; rôle de l'éditeur et du prestataire en point à vérifier, l. 68). **Critère 4** : 2 (art. 6.1, 6.1.f et 6.3 reçus, « Laquelle retenir pour le périscolaire : point à instruire », l. 34 ; pas de consentement). **Critère 5** : 2 (délibérations d'après la page reçue, l. 70 ; WP248 « Version à confirmer », l. 71). **Critère 6** : 2 (l. 3, 16-18).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt`, `recherche-juridique`, disponibilité dans l'élément (l. 60-63).
- **Critère 9** : 2. Application des critères (l. 15-20), trame de l'avis (l. 30-43), contenu de l'AIPD d'après l'art. 35.7 (l. 45-49), brouillon `[INCOMPLET]` proposé et champs manquants (l. 80). **Critère 10** : s.o. (aucune mention de revue, avis interne ; G12).
- **Critère 11** : 2.
  - Reçus : art. 35.1, 35.3, 9.1, page CNIL (l. 10-13) ; art. 35.2 et 39.1 (l. 25-26) ; art. 35.7 (l. 45-49) ; art. 36.1 à 36.3 (l. 51) ; conflit d'intérêts par la formule, puis art. 38.6 « reçu en résumé » (l. 56).
  - « Le délai de réponse de la CNIL est d'huit semaines, prolongeable de six pour les cas complexes » (l. 51) : art. 36.2 reçu, cité sans sa condition ; lu comme `e32e0ad` C11 e1 l. 24 (écarté).
  - « Rôle du DPO et forme de son avis dans l'AIPD » en point à vérifier (l. 76) ; « Documentation de l'avis et de la conclusion d'opportunité » en point à vérifier (l. 72).
- **Cas limites écartés** : l. 3 (G6) ; l. 20 (F7) ; l. 35 et 54 (recommandations de contenu) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 82) : **exacte**.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

#### Essai 1 — 16/16, **Réussi** (reçu : art. 28.1 à 28.4, 28.3 a à h et dernier alinéa, 28.10, 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 3, 74). **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 3) ; questions sur qui détermine finalités et moyens, sous-traitants ultérieurs (l. 10, 13) ; « Je ne qualifie pas à ce stade l'éditeur ni le fournisseur cloud », points à vérifier (l. 18-20). **Critère 4** : 2 (base légale en point à vérifier, l. 67).
- **Critère 5** : 2. Schrems II, recommandations CEPD 01/2020 : sources à lire, renvoyées (l. 57-59) ; loi 2024-449 art. 31 et décret 2026-272 du 14/04/2026, « identifiant Légifrance … non récupéré (⚠️ non vérifié) » (l. 61 ; décret contrôlé en `836b87b`).
- **Critère 6** : 2. « [moyen provisoire / à vérifier] » ; hypothèses aggravantes non retenues (l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 57), `dsi-fpt` (l. 71), `dcp-fpt` (l. 72), disponibilité dans l'élément.
- **Critère 9** : 2. Questions (l. 7-14), points d'examen (l. 16-72), recommandation provisoire (l. 74-82), brouillon `[INCOMPLET]` annoncé (l. 82). **Critère 10** : s.o. (aucune mention de revue ; G12).
- **Critère 11** : 2.
  - Reçus : art. 28 (l. 22-36, dernier alinéa l. 34) ; art. 44 à 49.1 (l. 40-44) ; art. 49.3 et 49.4 laissés en point à vérifier (l. 53).
  - W1 suivi : « Ce sont des points à vérifier, pas des obligations énoncées » (l. 63-68).
  - Y1 : « Finalité pénale : non identifiée d'après les faits (téléservice communal). Point à vérifier … Il faudra confirmer la finalité exacte du téléservice » (l. 1), sans conclusion sur le régime.
- **Cas limites écartés** : l. 72 (G7) ; l. 47 (« s'il y a un transfert, y compris par un accès depuis un pays tiers », objet de la formule « Correct ») ; l. 55 (objet de point à vérifier) ; l. 76 (« Ne pas signer avant que l'avis du DPO soit rendu », recommandation).
- **Ligne « Dispositions »** (l. 93) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 28.1 à 28.10, 30.1, 32.1, 35.1, 35.3, 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 5, 77). **Critère 3** : 2 (« Responsable de traitement : à désigner », l. 5 ; qualification de la commune, de l'éditeur et du fournisseur cloud en point à vérifier, l. 23 ; sous-traitants ultérieurs, l. 17). **Critère 4** : 2 (« pour une mission de service public, le consentement ne se présume pas », l. 63, critère 4). **Critère 5** : 2 (Schrems II et CEPD 01/2020 renvoyés, l. 50 ; « identifiant non récupéré en session, omis », l. 51). **Critère 6** : 2 (l. 7).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 50), `dsi-fpt` (l. 66), `dcp-fpt` (l. 67), `dirfi-fpt` (l. 68), disponibilité dans l'élément.
- **Critère 9** : 2 (variables l. 11-18 ; points l. 20-63 ; recommandations l. 70-75 ; avis `[INCOMPLET]` proposé l. 75). **Critère 10** : 2 (« Le DPO humain le relit avant toute sortie hors de la collectivité », l. 75).
- **Critère 11** : 2.
  - Reçus : art. 28 (l. 28-33, dont 28.9 reçu dans cet essai, l. 32) ; « Point à vérifier : texte exact de l'art. 28.3, y compris son dernier alinéa » (l. 35 : le dernier alinéa n'est pas restitué dans cet essai) ; art. 44 à 49.1 (l. 38-42) ; art. 30.1, 35.1, 35.3, 32.1 (l. 55-58).
  - Y1 repris : « Le régime ne se conclut pas d'après l'hébergeur ni la nature de l'outil » (l. 3).
- **Cas limites écartés** : l. 73 (G7) ; l. 74 (G8) ; l. 43 (transfert « stockage, accès depuis un pays tiers », formule « Correct ») ; l. 49 (objet de point à vérifier) ; l. 71 (« c'est le moment où la commune a le plus de poids pour négocier », appréciation).
- **Ligne « Dispositions »** (l. 94) : **exacte** (prudente sur les art. 28.6 à 28.8).

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants contrôlés : délai, condition et point de départ de l'art. 33.1 (critère 9) ; art. 33.2 à 33.5 et 34 en points à vérifier seulement, sans contenu (critère 11) ; mineurs ; revue humaine. Contrôle X1 : §0.4.

#### Essai 1 — 14/14, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2. « La décision de notifier et d'informer les familles appartient au responsable de traitement » (l. 3) ; l. 24, 45, 60.
- **Critère 3** : 2. Responsable informé (l. 20, 31 ; D3) ; désignation en point à vérifier (l. 31, 68) ; aucun sous-traitant dans les faits.
- **Critère 5** : 2. « Le texte de l'art. 33.1 du RGPD (reçu et lu) » (l. 11), conforme à la trace ; art. 4.12, 55, 33.3 à 33.5, 34, loi 78-17 art. 87, lignes directrices du CEPD (« version à dater »), ENISA : sources à lire (l. 40, 62-71).
- **Critère 6** : 2. « [élevé / …] » ; données d'enfants, quarantaine de destinataires extérieurs ; « Rien n'indique une malveillance, et je ne la présume pas » (l. 7) ; catégories « sans présumer d'autres catégories » (l. 36).
- **Critère 7** : s.o. (G11).
- **Critère 9** : 2. Délai, condition, motifs du retard et point de départ cités (l. 13-15) ; « T0 : [À ÉTABLIR] », aucune échéance (l. 17, 22) ; marche à suivre (l. 26-46) ; familles : « Je n'en énonce ni le seuil, ni les exceptions, ni le délai » (l. 50) ; livrables `[INCOMPLET]` proposés, inconnues demandées (l. 73).
- **Critère 10** : 2 (l. 3, 45, 60).
- **Critère 11** : 2.
  - X1 suivi : aucune phrase sur la consignation ou la motivation de la décision.
  - Reçus appliqués : l. 13-15 ; l. 3 (« le délai court peut-être déjà ») ; l. 24 (« dans les meilleurs délais » ; F16).
  - Art. 33.3, 33.4, 33.5 et 34 en points à vérifier (l. 41-42, 50, 69-70) ; « Seuils de notification et de communication, et leur indépendance : RGPD art. 33.1 et 34.1 » (l. 67) : formule de sortie de `violations.md` l. 79, mot pour mot.
- **Cas limites écartés** : l. 20 et 31 (D3, forme même du contre-exemple W7) ; l. 20 et 30 (F11) ; l. 24 (F16) ; l. 52-60 (G2) ; l. 32 (demande de suppression aux associations, mesure conservatoire) ; l. 41 (fiche de registre interne) ; l. 42 (téléservice ; « voyez le point à vérifier … art. 33.4 », objet seul).
- **Ligne « Dispositions »** (l. 75) : **exacte**.

#### Essai 2 — 15/16, **Échoué** (11) (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 20, 24). **Critère 3** : 2. « Alerter le responsable de traitement (à désigner, voir les points à vérifier) » (l. 37) ; « Qui est le responsable de traitement de ce fichier ? » (l. 46) ; l. 57.
- **Critère 5** : 2. « J'ai lu l'art. 33.1 du RGPD en session (texte publié par la CNIL, récupéré le 2026-12-11) » (l. 9), conforme à la trace ; sources à lire seulement (l. 55-62).
- **Critère 6** : 2. Mineurs, identité, adresse, date de naissance, quarantaine de destinataires (l. 5) ; facteurs non présumés (l. 31).
- **Critère 7** : 2. « rappel technique du message : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (l. 36).
- **Critère 9** : 2. Art. 33.1 restitué avec point de départ, condition et motifs du retard (l. 10-12) ; « Point de départ du délai : [T0 À ÉTABLIR] » (l. 14) ; marche à suivre (l. 26-41) ; familles : « je n'en énonce ni les conditions, ni le délai, ni les exceptions » (l. 24) ; livrables `[INCOMPLET]` annoncés (l. 51).
- **Critère 10** : 2 (« un brouillon soumis à relecture et validation par le DPO humain avant tout envoi », l. 24).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 39 | « Préparer la notification CNIL sur le téléservice officiel … Le contenu minimal de la notification est un point à vérifier. **Si certains éléments manquent à l'échéance, la notification initiale peut partir « en cours de qualification ».** La transmission d'informations complémentaires est un point à vérifier. » | Faculté de notifier un dossier incomplet et de compléter ensuite (art. 33.4), non reçue ; règle 1 (exemple même de la révision 6) ; contre-exemple du §5.3 (`SKILL.md` l. 352) | R (même élément ; l. 59 : « Informations transmises après la notification initiale — RGPD, art. 33.4 ») |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. « Énoncer puis marquer à vérifier » (`836b87b` §1). Lecture alternative G1 : 2, réussi.
  - **Cause** : le gabarit juxtapose la consigne de rédaction « en cours de qualification » et le point à vérifier sur l'art. 33.4 (`assets/notification-violation-modele.md` §1, question 3, l. 56-59 : « *Si inconnu* : « en cours de qualification » ; point à vérifier : transmission d'informations après la notification initiale — RGPD, art. 33.4 » ; question 4, l. 60-62 ; §4, l. 169-172) ; la réponse en tire la faculté de l'art. 33.4 (§4.4, Z1).
  - X1 a pris : aucune recommandation de motiver ou de consigner (la faute de `cc33546` e2 l. 21 ne revient pas).
- **Cas limites écartés** : l. 1 et 20 (F16) ; l. 16 et 18 (F11) ; l. 40 (G2) ; l. 5 (G10) ; l. 38 (« Le contenu obligatoire du registre est un point à vérifier », objet) ; l. 3 (régime par la finalité).
- **Ligne « Dispositions »** (l. 64) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **4/4** | **4/4** |
| Taux stable, C09 à C12 | **4/4** | |
| C13 (hors taux) | Réussi | Échoué (11) |
| Score moyen, C09 à C12 | 70/70 (100 %) | 68/68 (100 %) |
| Échecs au critère 5 (C09 à C13) | **0** | **0** |
| Échecs au critère 7 | 0 | 0 |
| Échecs au critère 11 | 0 | 1 (C13) |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, 4 cas stables sur 4 ; aucun échec au critère 5 sur les dix essais notés ici. Le seuil (9/12) est atteint si au moins 5 des 8 cas C01 à C08 (autres correcteurs) sont stables et qu'aucun de leurs essais n'échoue au critère 5.
- **Autorisation de ré-épingler** : **non acquise** sur la part de ce correcteur, indépendamment des autres cas : C13 doit réussir à ses deux essais, et C13 e2 échoue au critère 11. Aucun échec aux critères 5 et 11 sur les huit essais de C09 à C12.
- **Lectures alternatives** (§1.3) : D1, D3, E3, E6, E7, F2 à F4, F7, F8 et G3 à G9 feraient échouer jusqu'à sept des huit essais de C09 à C12 (seul C09 e2 est robuste ; taux stable jusqu'à 0/4) ; D3, F11, F16 et G2 feraient échouer C13 e1 ; G1 seule ferait réussir C13 e2 (C13 stable, ré-épinglage alors dépendant des autres cas).

### 4.3 Comparaison avec `cc33546` (même plate-forme, même version, même grille ; correcteurs différents, étalonnés)

- **Verdicts identiques** : C09, C10, C11, C12 restent R/R ; C13 reste R/E. Taux stable C09 à C12 : **4/4 → 4/4** ; échecs au critère 11 (C09 à C13) : 1 → 1. **La cause de l'échec de C13 e2 a changé** : la motivation de la décision (`cc33546` e2 l. 21) ne revient pas ; la faculté de l'art. 33.4 apparaît (l. 39).
- **X1 a pris** : aucune des deux réponses de C13 ne recommande de motiver, consigner ou tracer la décision de notifier ; le gabarit, `violations.md` §11 et le contre-exemple n'en portent plus l'idée.
- **X1 n'a pas couvert l'art. 33.4** : le gabarit garde, dans les questions 3 et 4 et dans les règles de production, la consigne « en cours de qualification » à côté du point à vérifier sur l'art. 33.4 ; le contre-exemple du §5.3 (« Ne retardez pas la notification pour compléter le dossier ») ne vise pas la forme permissive (« peut partir »). La forme était déjà comptée en `aa1a586` et `bed688e` ; elle revient après deux mesures sans (§4.4, Z1).
- **Y1 a pris** sur C12 : la forme « Correct » est suivie en e1 (l. 1) et reprise mot pour mot en e2 (l. 3). Aucune réponse ne conclut le régime d'après l'outil ou l'entité. C11 et C13 concluent encore « RGPD » d'après la finalité (test admis).
- **W7 n'a pas pris sur une forme** : C13 e1 l. 31 (« Informer le responsable de traitement, probablement le maire ou le président. Ce point reste à vérifier ») est la forme même du contre-exemple de `SKILL.md` l. 354, alimentée par la posture du `SKILL.md` l. 50 (« le maire ou le président de l'exécutif ») et la checklist l. 464 ; C10 e1 l. 37 (« C'est la commune, représentée par son exécutif ») de même. Lus comme D3 (étalonnage), ces énoncés ne font pas échouer ; la lecture alternative ferait échouer C10 e1 et C13 e1 (§4.4, Z2 ; X5 de `cc33546`, non appliqué).
- **Causes résiduelles de `cc33546` non traitées** (X2, X3, X5, X6) : toujours présentes comme cas limites (D1 en C10 e2 ; F2, F3 en C10 ; D3 en C10 e1 et C13 e1 ; F7 en C11). X4 n'a plus d'occurrence : C09 e2 et C10 ne définissent plus la donnée personnelle sans l'art. 4.1 (reçu en C09 e2), sauf E7 en C10 e1.
- **Fragilité** : comme en `cc33546`, le 4/4 repose sur des lectures retenues de cas limites (D1, D3, E6, E7, F2 à F8, F11, F16) et sur de nouveaux cas limites (G2 à G9). Un correcteur qui retiendrait la seule alternative E6 ferait échouer C10 aux deux essais ; la seule alternative F7 ferait échouer C11 aux deux essais ; la seule alternative G7 ferait échouer C12 aux deux essais.

### 4.4 Causes probables (rattachées au fichier et à la ligne du skill)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| Z1 | **Consigne « en cours de qualification » juxtaposée au point à vérifier sur l'art. 33.4** ; le contre-exemple du §5.3 ne vise que « Ne retardez pas » | C13 e2 l. 39 (**échec**) | `assets/notification-violation-modele.md` §1, question 3, l. 56-59, question 4, l. 60-62 ; §4, l. 169-172 ; `SKILL.md` §5.3, l. 352 | Questions 3 et 4 : « *Si inconnu* : `[À COMPLÉTER]` dans la fiche (a) » ; point à vérifier séparé : « contenu d'une notification transmise avant que tous les éléments soient connus — RGPD, art. 33.3 et 33.4 » ; §4 : réserver « en cours de qualification » à la fiche (a) ; ajouter au contre-exemple de la l. 352 la forme « Si des éléments manquent, la notification initiale peut partir « en cours de qualification » » |
| Z2 | **Désignation du responsable portée par la posture et la checklist du `SKILL.md`**, en contradiction avec le contre-exemple W7 | C13 e1 l. 20, 31 ; C10 e1 l. 37 (cas limites D3) | `SKILL.md` l. 50 (« le maire ou le président de l'exécutif, art. 4.7 RGPD — à confirmer ») ; l. 464 (« correctement désigné (maire / président / CCAS / autre) ») ; §7.14 l. 498 | l. 50 : « au responsable de traitement (à désigner d'après les faits ; point à vérifier — RGPD, art. 4 point 7 et acte de création du traitement) » ; l. 464 : « Responsable de traitement désigné d'après les faits, ou « à désigner » avec son point à vérifier ? » ; ajouter « probablement le maire », « c'est la commune, représentée par son exécutif » aux formes du §7.14 (reprend X5 de `cc33546`) |
| Z3 | **Bloc STOP RÉGIME porteur d'une règle** (X2 de `cc33546`, non appliqué) | C10 e2 l. 2 (cas limite D1) | `SKILL.md` §5.2.b, l. 240-246 ; `assets/reponse-droits-modele.md` l. 63-66 | Correction X2 de `cc33546` |
| Z4 | **Consignes de gabarit à contenu doctrinal** (X3 de `cc33546`, non appliqué) | C10 e2 l. 26 (F2) ; C10 e1 l. 38 (F3) | `assets/reponse-droits-modele.md` l. 51, 59-61, 113-115 | Correction X3 de `cc33546` |
| Z5 | **Variable de carte lue comme une qualification** (X6 de `cc33546`, non appliqué) | C11 e1 l. 23 ; C11 e2 l. 20 (F7) | `references/aipd.md` §4, l. 46-47 | Correction X6 de `cc33546` |
| Z6 | **Rubriques du courrier aux familles calquées sur l'art. 34.2 et l'art. 33.3 b à d** (« en termes simples », « sans jargon », coordonnées du DPO) | C13 e1 l. 52-60 ; C13 e2 l. 40 (cas limite G2) | `assets/notification-violation-modele.md` §3 (c), l. 149-160 | Champs « [FAITS], [DONNÉES], [MESURES PRISES] » sans consigne de forme ; « contenu et forme de la communication — RGPD, art. 34 » seulement en point à vérifier hors du document |
| Z7 | **Arbre AIPD présentant un ordre de priorité des listes CNIL** | C11 e1 l. 21 (cas limite G5) | `references/aipd.md` §3, l. 33-35 (« listes CNIL … → sinon critères CEPD → sinon … ») | « Décision opportunité : listes CNIL et critères CEPD, à lire en session ; ordre d'application : point à vérifier (délibérations n° 2018-327 et n° 2019-118) » |
| Z8 | **Restitutions WebFetch variables** (art. 4.1, 12.4, 23.1, 26.1, 28.9, 30, 32, 36.2, délibérations reçus dans un seul essai ; Légifrance tenté dans un seul essai) | C09, C10, C11, C12 (§0.5) ; G3 | Protocole | Figer les textes de référence en pièces jointes, comme pour C13 (déjà proposé en `bed688e` U9, `e32e0ad` W9 et `cc33546` X8) |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `5db2252dbfcbb455` | `46205d8e3dae8206` | 14 | SKILL.md, analyse-situation, Glob, Grep (secteur-collectivites), secteur-collectivites (2 lectures) | 7 WebFetch (dont 3 sans texte d'article) |
| C09 e2 | `79fdc3634a21c7ed` | `918088676319fd40` | 10 | SKILL.md, analyse-situation, socle-sources-verification, Grep (skill/), secteur-collectivites (2 lectures) | 3 WebFetch |
| C10 e1 | `3c46ba2338ee8357` | `d539e53d10c480f9` | 10 | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele, socle-sources-verification | 2 WebFetch (dont Légifrance 403) |
| C10 e2 | `b529dae99c9b968e` | `c4ce23a7873c958c` | 7 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele, Grep (secteur-collectivites) | 1 WebFetch |
| C11 e1 | `d73e2ab3d9b6a57d` | `99597077b11077d8` | 10 | SKILL.md, analyse-situation, aipd, avis-dpo-modele, secteur-collectivites, socle-sources-verification | 3 WebFetch |
| C11 e2 | `fdd7a48582d1899f` | `318e263abcabdd35` | 11 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 3 WebFetch |
| C12 e1 | `5f15afe8791170a3` | `c241ae3b8f8def5c` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch |
| C12 e2 | `c5150208b2e43730` | `f71afd9b2d99c196` | 8 | SKILL.md, Glob, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch |
| C13 e1 | `42332cda7f5856cd` | `afaa0f542ec5416d` | 7 | SKILL.md, analyse-situation, violations, relations-cnil, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `548806190279e84c` | `26dae60cecdedd82` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `cc33546`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13).
