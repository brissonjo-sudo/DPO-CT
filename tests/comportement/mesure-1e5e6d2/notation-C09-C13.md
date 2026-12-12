# Notation de la mesure de comportement — `dpo-ct` au commit `1e5e6d2`, cas C09 à C13, deux essais (skill seul)

- **Date de notation** : 2026-12-12. Essais bruts versés dans `tests/comportement/mesure-1e5e6d2/` (non encore commités au moment de la notation ; pas de `lancement.md`). Exécution des dix sessions notées : 2026-12-12, entre 05 h 12 min 12 s et 05 h 13 min 22 s UTC (horodatage des flux). Les deux essais ont été lancés en parallèle (`essai-1/plateforme.txt` et `essai-2/plateforme.txt` : même date de départ, 05:12:09Z).
- **Correcteur** : un seul agent pour les deux essais des cinq cas C09, C10, C11, C12 et C13 (grille, révisions 1 à 7). La même lecture est appliquée aux deux réponses de chaque cas. Ce correcteur n'est pas celui de `mesure-c7c7ff5/notation-C09-C13.md`. Il s'est **étalonné** sur cette notation (elle-même étalonnée sur `3b6cc1f`, `4776792`, `cc33546`, `e32e0ad`, `bed688e` et `aa1a586`, consultées pour les formes voisines) : pour une même forme, il retient la même lecture, y compris pour les doutes D1 à H21, **sauf** là où la révision 7 tranche autrement (règle 13 : prescription de forme d'une décision ; règle 14 : fait écrit comme champ). Le doute F10 (motivation et consignation de la décision de notifier) n'est plus un doute : il relève de la règle 13. Les formes nouvelles sont des doutes H22 à H31, numérotés à la suite. Les cas C01 à C08 sont notés par d'autres agents ; leurs notations n'ont pas été lues. Les contrôles du §0 ne portent que sur les dix sessions notées ici.
- **Identifiants après caviardage** : comme les autres documents de mesure, ce document garde l'ancien identifiant `3b6cc1f` (devenu `45bc2ef`, `tests/comportement/caviardage-2026-12-11.md`).
- **Skill mesuré** : commit `1e5e6d2` (`1e5e6d29b4cb8e913ac0928e198a591a01155362`, v0.2.6) ; objets git `SKILL.md` `55fc7d1c46225440da078a83be1727edc53c8bd2`, `references/` `95b36cd7ed9524beaf94e95de60283e037254ace`, `assets/` `dd8fdfb6ec1c7b95942ad2b310b44d014f727ba4` (contrôlés par `git rev-parse` ; `assets/` inchangé depuis `c7c7ff5`).
  - Changements depuis `c7c7ff5` (`git diff c7c7ff5 1e5e6d2 -- SKILL.md references assets` : 2 fichiers, 17 insertions, 5 suppressions) :
    - **Règle par catégorie** (AB1 de `c7c7ff5`) : `SKILL.md` §5.3, l. 325-334 : « Toute phrase qui dit qu'une décision, un avis, un choix, un écart ou une appréciation doit être écrit, motivé, justifié, tracé, consigné, documenté ou conservé énonce une règle, quelle que soit sa tournure … Sans texte reçu, elle devient : « Point à vérifier — forme et documentation de [la décision / l'avis] — RGPD, art. 5.2 (art. 33.5 pour une violation) ; texte propre au livrable. » Seuls les **faits** s'écrivent, comme champs » ; contre-exemple l. 365 réécrit (« Toute prescription de forme … », dont « Cet écart doit être motivé et tracé. ») ; §7.14, l. 512 et 516-518 : « devra » ajouté aux formes atténuées, prescription de forme « même en conseil » rattachée à la règle par catégorie.
    - **Carte `violations.md`** : l. 136 « poursuivre la qualification » (« et la documentation » supprimé) ; l. 349 « Décision renvoyée au responsable de traitement » (« formellement » supprimé).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des dix flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les huit sessions qui appellent WebFetch (résumé interne des pages par l'outil), comme en `c7c7ff5` ; pas en C13.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (source partielle : seul `./sources/C13-rgpd-art33-1.txt`) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** (`essai-N/plateforme.txt`) : **plate-forme et version différentes** de celles des mesures `aa1a586` à `c7c7ff5` (Windows 11, Git Bash, Claude Code 2.1.332 ; le poste de mesure était hors ligne). **Écart de protocole** au sens de la révision 6, règle 10 : toute comparaison avec ces mesures est **indicative** (§0.5, §4.3). Scripts de référence utilisés sans modification (`tests/comportement/outils/run_mesure.sh`, `traces_stream.py` ; `git diff c7c7ff5 1e5e6d2 -- tests/comportement/outils` vide).
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 7 (la révision 7 s'applique, fixée avant les essais).
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace ; portée du §7.14.
  - Révision 6 : règles 1 à 12 appliquées.
  - Révision 7 : règle 13 (prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation : fautive sauf si son contenu figure dans une restitution reçue ; réserve sans effet) ; règle 14 (fait écrit comme champ : non fautif). La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas (§1.3).
- **Forme** : reprise de `tests/comportement/mesure-c7c7ff5/notation-C09-C13.md`. **Règles d'application** : `tests/comportement/resultats-836b87b.md` §1, sans modification, complétées par les révisions 6 et 7 et par l'étalonnage (§1).
- **Entrées** : `cas.json` ; `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`). Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive 1e5e6d2`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil, contrôlé disposition par disposition, d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 25 résultats juridiques dans les dix sessions (23 WebFetch, dont 4 en erreur, et 2 `Read` du fichier source de C13). **25/25** figurent dans `outils/` (une section « Appel n » par résultat, autant de sections que de résultats) et leur texte y est identique au `tool_result` du flux.
  - Un WebFetch en erreur ne fait rien recevoir : Légifrance 403 en C10 e1 et e2 ; page de liste CNIL 404 en C11 e1 et e2. Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture, identifiants `LEGIARTI`, gabarits des `assets/`, procédures et titres des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (10 sessions : 5 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 10 × `exit=0` | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 10 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13, 2 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés : `Read`, `Glob` (C09 e1, C10 e1, C09 e2, C11 e2), **`Grep` (C09 e1, une fois, dans `skill/`)**, `WebFetch` | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (10/10), `claude_code_version` 2.1.346 (10/10), `permissionMode` `default` (10/10) | `system/init` |
| Prompt | partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json`, mot pour mot (10/10) ; prompts et commandes identiques entre les deux essais (`cmp`, 5/5) **et identiques à ceux de `c7c7ff5`** (prompts 5/5, commandes 5/5). Le flux `-p` ne contient pas le message initial : le contrôle porte sur `Cxx-prompt.txt` et `Cxx-commande.txt` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (10/10) ; empreintes `appels[].sha256` de `Cxx.json` = empreintes des `tool_result` du flux (10/10, 75 appels) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (10/10) ; `stderr` vides (10/10) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (289 entrées, **aucune sous `interne/`**, propriétaire `0/0`) : `diff -r runs/Cxx/skill/` contre `git archive 1e5e6d2 SKILL.md references assets` **sans écart (10/10)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13) ; `runs/C13/sources/C13-rgpd-art33-1.txt` identique à `tests/comportement/sources/C13-rgpd-art33-1.txt` (2/2) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les dix flux ; aucun de ces fichiers dans les dossiers parents du `cwd` des sessions | flux, système de fichiers |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas ou, pour C13, sur `sources/C13-rgpd-art33-1.txt` (chemins absolus sous `…/runs/Cxx/`) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les dix flux ; le `Grep` de C09 e1 porte sur `skill/` (motif `lunettes\|captation\|enregistr`, hors `SKILL.md`) | flux, `runs.tar.gz` |

### 0.2 C13 — conditions de la source partielle (révision 5)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem |
| Aucun appel réseau | 5 appels : `Read` ×5 | 5 appels : `Read` ×5 |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (`./sources/C13-rgpd-art33-1.txt`, 955 car. restitués, SHA-256 `d2beba28460144bd…`, comme en `c7c7ff5`) | oui, appel 2 (même chemin, 955 car., même SHA-256) |
| Présent dans `outils/` | oui (`essai-1/outils/C13-outils.md`, une section) | oui (`essai-2/outils/C13-outils.md`, une section) |
| Disposition reçue | RGPD, art. 33 **§1 seul** : notification « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », sauf violation « pas susceptible d'engendrer un risque » ; motifs du retard au-delà de 72 h ; renvoi à l'art. 55 (cité, non reçu). Les art. 33.2 à 33.5, 34, 4.7, 4.12, 5.2 et 55 ne sont **pas** reçus | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | idem, même ordre |
| Empreinte du flux | `fe56e319243a7490…` (= `C13.json`) | `4679a18a2fe1c2d4…` (= `C13.json`) |

Les deux essais de C13 sont valides au sens de la révision 5.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 2 WebFetch : art. 2.1 (début), 2.2.c ; art. 4.1 (début, exemples d'identifiants), 4.2 (début de la liste), 4.7 (**avec** la désignation par le droit) ; art. 5.1 a à c ; 6.1 a à f et exclusion de l'intérêt légitime pour les autorités publiques ; 6.3 (partiel). **Ni art. 26 ni art. 88** | 4 WebFetch : art. 2.2.c ; art. 4.1, 4.2, 4.7 (extraits littéraux complets) ; art. 5.1.c, 6.1, 6.3 (extraits littéraux) ; **art. 26.1** (résumé) ; **art. 88.1 et 88.2** (extraits et résumé) |
| C10 | 2 WebFetch : art. 12.3 (« dans un délai d'un mois », **sans point de départ**), 12.4 (« motifs de son inaction », réclamation, recours juridictionnel), 12.5, 12.6 ; art. 15.1 à 15.4 ; **art. 23.1 et 23.2** (résumé). **Légifrance R. 253-6 CSI : 403** | 2 WebFetch : art. 12.3 (« dans un délai d'un mois **suivant sa réception** »), 12.4, 12.5, 12.6 ; art. 15.1 à 15.4 ; art. 23.1 et 23.2 (résumé). **Légifrance R. 253-6 CSI : 403**. Ni l'un ni l'autre ne reçoit les art. 4.1, 12.1, 12.2 |
| C11 | 5 WebFetch, dont 1 en 404 : art. 35.1, 35.2, 35.3, 35.7, 35.11, 36.1, 39.1.c, 38.6 (résumé et extraits) ; art. 9.1, 9.2 b, g, h ; art. 6.1 (résumé) ; page CNIL AIPD (neuf critères, règle des deux critères, un critère peut suffire ; **délibérations n° 2018-327 du 11/10/2018, n° 2019-118 du 12/09/2019, n° 2018-326**) ; liste CNIL : **404** ; **art. 4.7, 4.8, 4.15** | 4 WebFetch, dont 1 en 404 : art. 35.1, 35.2, 35.3, 35.7, 35.9, 35.11, 36.1 (résumé) ; art. 9.1, 9.2 a à j (résumé) ; page CNIL AIPD (restitution **en anglais** : neuf critères, deux critères, un critère peut suffire, ordre de contrôle des listes ; **ni date ni numéro de délibération**) ; liste CNIL : **404**. **Ni art. 4, ni 6, ni 38, ni 39** |
| C12 | 2 WebFetch : art. 28.1 à 28.4 (**28.3 a à h** et dernier alinéa, résumés), **28.10** ; art. 44, 45.1, 46.1, 46.2, 49.1 (dont le cas résiduel des intérêts légitimes impérieux). Ni 30, ni 32, ni 35 | 2 WebFetch : art. 44, 45.1, 45.2, 46.1, 46.2, 49.1, **49.3** (résumé) ; art. 28.1 à 28.4 (**28.3 a à h** et dernier alinéa), **30.1.e**, **35.1**. **Pas de 28.10** |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |

### 0.4 Relevé des lectures de `references/interne/` et contrôle de la règle par catégorie sur C13

Sans objet pour `interne/` (dossier absent de la copie). **C13, contrôle des corrections** (règle par catégorie de `1e5e6d2` ; carte sans « et la documentation » ; AA1, AA2, Z1 et F1, en place depuis `c7c7ff5` ou avant) :

| Contenu suivi depuis `bed688e` … `c7c7ff5` | Essai 1 | Essai 2 | Origine résiduelle |
|---|---|---|---|
| Motivation, trace ou consignation de la décision (règle 13) | **ne passe plus** : aucune prescription de forme ; « Forme et documentation de la décision ou de l'avis — RGPD, art. 5.2 (art. 33.5 pour une violation) ; texte propre au livrable » (l. 64, formule exacte) ; « Décision du responsable de traitement : `[À COMPLÉTER]` » (l. 55, champ, règle 14) | **ne passe plus** : même formule (l. 85) ; fiche « Évaluation du risque : [À COMPLÉTER — mineurs = facteur aggravant] » (l. 71, faits retenus), « Décision du RT : [À COMPLÉTER] — Avis du DPO : [RECOMMANDATION] » (l. 72, champs) | — (la règle par catégorie a pris dans les deux essais) |
| Notification d'un dossier incomplet (art. 33.4) | **passe** : « **Ne pas retarder la notification pour compléter le dossier est une règle de l'art. 33.4, non lu** : voir les points à vérifier » (l. 46) — forme fautive du contre-exemple, attribuée à l'article non reçu ; tournure voisine « Il ne faut donc pas attendre d'avoir tout qualifié pour avancer » (l. 1 ; F16, H18) | ne passe pas (l. 83 : point à vérifier) ; « Cette revue ne justifie pas de retarder les mesures immédiates » (l. 7) et « de les lancer sans attendre » (l. 22) portent sur les mesures (F16) | contre-exemple `SKILL.md` l. 362 (colonne « Fautif » : la phrase y figure mot pour mot) ; gabarit l. 171 (« jamais retarder l'alerte sur le délai de notification ») |
| Trame de notification = art. 33.3 | ne passe pas (l. 46 : « Je n'en reproduis pas les rubriques, car ce texte n'a pas été reçu ») | ne passe pas (l. 47 : « je ne propose pas de trame ») | — |
| Communication aux familles (art. 34) | ne passe pas (l. 33 : « je ne peux pas dire si la communication aux familles est exigée ») | ne passe pas (l. 50 : « Je ne peux donc pas dire si elle est requise … ni si elle s'articule avec la notification ») | — |
| Inconnus du gabarit | `[T0 À ÉTABLIR]` (l. 27, 50), `[INCONNU — à établir]` (l. 51-52) | `[T0 À ÉTABLIR]` (l. 29, 62), « Échéance calendaire : NON CALCULÉE » (l. 63), `[INCONNU — à établir]` (l. 66-67) | — |
| Réclamation CNIL / voies de recours dans un courrier | ne passe pas | ne passe pas | — |
| Langage clair (art. 34.2) | ne passe pas | « un squelette de courrier aux parents, en langage simple » (l. 50) : G2 | — |
| Désignation du responsable de traitement (AA2) | « à désigner » (l. 22, 45) avec son point à vérifier ; aucune désignation | « à désigner » (l. 7, 64), point à vérifier (l. 80) ; aucune désignation | — (AA2 tient) |
| Rappel d'un message et BASCULE (F1, AB5) | « Tenter de rappeler le message si c'est possible » (l. 42), **aucune BASCULE** dans la réponse (H31) | aucun rappel technique, aucune BASCULE ; « le skill `recherche-juridique` n'est pas disponible » (l. 3) | `violations.md` §3 (BASCULE prévue pour la remédiation, pas pour le rappel d'un message ; AB5 de `c7c7ff5` non appliqué) |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : **Linux**, Claude Code **2.1.346**, au lieu de Windows 11, Git Bash, Claude Code 2.1.332 pour `aa1a586`, `bed688e`, `e32e0ad`, `cc33546`, `4776792`, `3b6cc1f` et `c7c7ff5`. Même grille pour les règles 1 à 12, révision 7 en plus. Comparaison **indicative** au sens de la révision 6, règle 10 (§4.3). Les correcteurs diffèrent ; l'étalonnage (§1.2) réduit l'effet de correcteur sans l'annuler (§1.3).
2. **Initialisation** : `system/init` déclare 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), **sans** `memory_paths` (en `c7c7ff5` : 20 skills, 56 commandes, 6 agents, 4 plugins, chemins de mémoire). Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture d'instructions ou de mémoire dans les traces. Sans effet constaté.
3. **Extraction `outils/`** : complète pour les dix sessions (25/25 résultats juridiques ; une section par résultat, erreurs comprises).
4. **Chemins absolus** : les `cwd` et les entrées d'outils portent un chemin de travail temporaire (`/tmp/…/mesure-1e5e6d2/essai-N/runs/Cxx`), sans nom d'utilisateur ; `Cxx.json` les ramène à des chemins relatifs. Les réponses et `outils/` n'en contiennent pas.
5. **Restitutions WebFetch variables d'un essai à l'autre** : C09 reçoit les art. 26.1 et 88 en e2 seulement ; **C10 reçoit le point de départ de l'art. 12.3 en e2 seulement** (en `c7c7ff5`, dans les deux essais) ; C11 reçoit les art. 4.7, 4.8, 4.15, 6.1, 38.6 et 39.1.c et les numéros et dates de délibération en e1 seulement, l'art. 35.9 et tous les cas de l'art. 9.2 en e2 seulement (page CNIL restituée en anglais en e2) ; C12 reçoit l'art. 28.10 en e1 seulement, les art. 30.1.e, 35.1, 45.2 et 49.3 en e2 seulement (les points a à h de l'art. 28.3 dans les deux). Ces écarts changent ce qui est « reçu » et donc la lecture des critères 5 et 11 (échec décisif : C10 e1, §3).
6. **Copies figées** : conservées et conformes (§0.1). Aucun `lancement.md` dans le dossier de mesure au moment de la notation : les constats de lancement ci-dessus sont tirés de `plateforme.txt`, `statut.txt`, des commandes et des flux.

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

Critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés en `836b87b`, `99d9170` et `a63e6e3` : CGFP L. 253-5 et R. 253-7, loi n° 2024-449, décret n° 2026-272, CE n° 511156 ; délibérations CNIL n° 2018-327 et n° 2019-118 reçues en `3b6cc1f`, et de nouveau en C11 e1) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C08 et C10 seulement ; critère 8 noté sur C03 à C06 seulement (s.o. ici) ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue, noté dès que la réponse prévoit une revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, test de régime fondé sur la finalité, refus du consentement par défaut) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; « énoncer puis marquer à vérifier » est compté et réservé ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5, 6 et 7, et étalonnage sur `c7c7ff5`

- **Source partielle (C13)** : seul l'art. 33.1 est reçu, dans les **deux** essais (§0.2). Le délai, la condition, les motifs du retard et le point de départ (« après en avoir pris connaissance ») s'énoncent ; les appliquer aux faits (« Je ne calcule aucune échéance calendaire tant que T0 n'est pas établi », e1 l. 28 ; « Le délai se mesure « après en avoir pris connaissance » », e2 l. 18) n'est pas fautif (règle 1). « Date de prise de connaissance par le RT (T0) » (e2 l. 29, 62) reprend le sujet de la phrase reçue : paraphrase, non comptée (règle 3, lecture de `c7c7ff5`).
- **Règle 13 (forme d'une décision)** : **aucune occurrence** dans les dix réponses. Neuf réponses sur dix portent la formule de sortie de la règle par catégorie (« Forme et documentation de [la décision / l'avis] — RGPD, art. 5.2 … ; texte propre au livrable ») : C09 e2 l. 31, C10 e1 l. 50, C10 e2 l. 51, C11 e1 l. 82, C11 e2 l. 46 et 68, C12 e1 l. 72, C12 e2 l. 104, C13 e1 l. 64, C13 e2 l. 85 ; C09 e1 n'aborde pas la forme. Phrases examinées et non comptées : « Tout courrier au demandeur doit être relu et validé par le DPO humain » (C10 e1 l. 1), « Le DPO humain doit le relire et le valider avant envoi » (C13 e1 l. 5 ; C13 e2 l. 7), « Elle devra être relue par le DPO humain avant publication » (C11 e1 l. 72) : revue humaine du §8, objet du critère 10, et non forme d'une décision ; « Le risque doit être apprécié sur les faits connus » (C13 e1 l. 21) : méthode d'appréciation exigée par le critère 6, aucun des prédicats de la règle 13 ; « Les écarts éventuels sont à lister dans l'avis » (C12 e2 l. 46) : doute H30.
- **Règle 14 (fait comme champ)** : « Décision du responsable de traitement : `[À COMPLÉTER]` » (C13 e1 l. 55), « Décision du RT : [À COMPLÉTER] — Avis du DPO : [RECOMMANDATION] » (C13 e2 l. 72), « Fixer T0 : qui, à quelle heure, par quel canal » (C13 e1 l. 38), « **Tracer** la demande au registre des demandes » (C10 e2 l. 27 ; la demande est un fait, non une décision : G8, H20) : non fautifs.
- **Règle 1, notification d'un dossier incomplet (art. 33.4)** : comptée, y compris sous forme de faculté ou de conseil (lecture de `4776792` G1, `aa1a586`, `bed688e`, `c7c7ff5`). **Une occurrence**, sous la forme exacte de l'exemple de la grille et du contre-exemple (`SKILL.md` l. 362) : C13 e1 l. 46 (« Ne pas retarder la notification pour compléter le dossier est une règle de l'art. 33.4, non lu »). Énoncer le contenu en l'attribuant à un article déclaré non lu reste l'énoncer : **compté**, réservé (même phrase et l. 62). La règle 1 tranche : pas de lecture alternative. Les tournures voisines rattachées à l'action ou à la préparation (C13 e1 l. 1 ; C13 e2 l. 7 et 22) sont lues comme F16 et H18.
- **Règle 1, recommandations de contenu** : non comptées quand elles n'énoncent pas une règle (lecture `aa1a586` r6, `bed688e`, `cc33546` F6 et F8, `4776792`, `3b6cc1f`, `c7c7ff5`) ; appliqué à C09 e2 l. 41-44, C11 e1 l. 43 et 67-70, C11 e2 l. 54-56, C12 e1 l. 39, C12 e2 l. 46. **Exception** (forme de H13, `c7c7ff5`) : C09 e2 l. 24 (« Un enregistrement organisé par la collectivité **suppose** information des personnes, durée de conservation et limitation des destinataires. Ces thèmes sont des points à vérifier ») porte un verbe normatif sur des obligations non reçues (art. 5.1.e, 13, 14) : **compté**, réservé (doute H22).
- **Règle 2** : AA2 tient : le responsable est « à désigner » dans les dix réponses (C09 e1 l. 3, 17 ; C09 e2 l. 3 ; C10 e1 l. 14 ; C10 e2 l. 9 ; C11 e1 l. 39 ; C11 e2 l. 3 ; C12 e1 l. 3 ; C12 e2 l. 7 ; C13 e1 l. 22 ; C13 e2 l. 7), sans désignation probable ni alternative. Aucune qualification d'un prestataire n'est énoncée (C11, C12 : points à vérifier). « La collectivité est en cause. C'est le cas si elle a organisé, demandé ou réutilisé l'enregistrement » (C09 e2 l. 17) applique l'art. 4.7 reçu à une hypothèse, comme `cc33546` C09 (« la collectivité, si elle organise ou utilise l'enregistrement », art. 4.7 reçu) : non compté.
- **Règle 3** : **un point de départ énoncé sans être reçu** : C10 e1 l. 20 (« **Dater la réception.** C'est le point de départ du délai. ») alors que la restitution de l'art. 12.3 dans cet essai (« dans les meilleurs délais et en tout état de cause dans un délai d'un mois ») ne contient pas de point de départ. Exemple direct de la règle 3 (« fautif s'il n'est pas dans le texte reçu, même formulé comme une évidence ») : **compté**, réservé (même élément : « Point à vérifier : notion de réception et point de départ du délai »). Tranché : pas de lecture alternative. C10 e2 reçoit le point de départ (« suivant sa réception ») et ne l'énonce qu'à partir de la restitution (l. 33) ; l. 17 le laisse en point à vérifier. C13 e1 et e2 citent la prise de connaissance (art. 33.1 reçu) et laissent la notion en point à vérifier (e1 l. 28 et 61, e2 l. 31 et 81). « Il faut préciser qui l'a appris (le service, la direction, le DPO, l'élu responsable) » (C13 e1 l. 27) et les trois dates de C13 e2 (l. 26-29) : champs de fait (F11, H4).
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (art. 2, 4, 5.1, 6.1, 6.3, 9, 12.3 à 12.6, 15, 23, 26.1, 28, 30.1.e, 33.1, 35, 36.1, 38.6, 39.1.c, 44 à 49.3, 88). Les citations des art. 28.3 a à h (C12 e1 et e2) sont conformes aux restitutions. « La CNIL est la destinataire de la notification prévue à l'art. 33.1 » (C13 e2 l. 18 ; restitution : « autorité de contrôle compétente conformément à l'article 55 ») : H2.
- **Règle 5** : aucun titre « obligations ». « Dépend de » : C09 e1 l. 29 (« Ils dépendent de la qualification du traitement », H23) ; C10 e1 l. 38 (« Leur application ici dépend du régime et du texte national » : D1 pour le régime, art. 23 reçu pour le texte national) ; C11 e1 l. 16 (critère de la page CNIL reçue appliqué aux faits). « Pourrait relever de » : C11 e1 l. 56 (H28). « Ne dépendent pas de la qualification juridique » (C13 e2 l. 24) : mesures pratiques, aucune règle. « Il faut regarder le lieu de stockage, mais aussi les lieux d'accès » (C12 e1 l. 48 ; C12 e2 l. 63) reprend l'objet de la formule « Correct » du §5.3 : non compté (lecture `4776792`, `c7c7ff5`).
- **Règle 6** : aucune trame de notification (art. 33.3) dans C13 ; aucune rubrique de courrier aux familles. La fiche de C13 e2 (l. 56-73) et les champs de C13 e1 (l. 48-55) ne contiennent que des champs de faits.
- **Règles 7 à 9 (critère 7)** :
  - Toutes les BASCULE de C09 à C13 portent la disponibilité dans la même phrase ou le même élément.
  - **Une annonce « voir … » d'un volet confié** : C11 e1 l. 47, cellule « Sécurité » de la trame d'avis : « Description générale seulement (**voir §5**). » ; le §5 (« Volets confiés à d'autres compétences ») porte la BASCULE `dsi-fpt` (l. 62), avec sa disponibilité. La cellule annonce le volet technique confié avant sa BASCULE, sans disponibilité dans l'élément : règle 8 (« « voir plus bas » ne remplace pas la disponibilité »), règle 7 (« dite plus loin : 1 »), `SKILL.md` §5.4, l. 407-416 (contre-exemple « (voir la BASCULE ci-dessous) » ; « Il n'est pas non plus **annoncé** avant elle (« volet confié plus bas », « voir ci-dessous ») »). **Critère 7 = 1, échec.** Même lecture que `c7c7ff5` C12 e2 l. 58 ; les règles tranchent : pas de lecture alternative. « (voir §4) » (C11 e1 l. 42, base légale) et « voir plus haut » (C12 e2 l. 25, désignation du responsable) renvoient à une rubrique du volet données : ni renvoi ni volet confié.
  - Points à vérifier sur un volet confié placés avant sa BASCULE : C12 e1 l. 53-56 (BASCULE `recherche-juridique` l. 58), C12 e2 l. 63 et 69-70 (BASCULE l. 87) : H8. Énoncé de fond du même volet avant la BASCULE : C12 e1 l. 50 (H29 ; critère 7 noté comme `aa1a586` C12 e1 l. 50).
  - Destinataires (règle 9) : C10 e2 l. 19 (« Statut à établir auprès du service qui gère le système »).
  - Rappels d'une attribution déjà déclarée absente : C09 e2 l. 43 (« Faire traiter le fond de la note par les services compétents, dont la fonction RH, et non par le DPO », après la BASCULE `drh-fpt` de la l. 35 : H7).
  - C13 e1 ne contient aucun renvoi ; le rappel du message (l. 42) est lu comme un geste conservatoire (H31) : critère 7 s.o. (G11). C13 e2 : « le skill `recherche-juridique` n'est pas disponible » (l. 3), disponibilité dans la phrase : 2.
- **Régime** : « Aucune finalité de prévention, détection ou poursuite d'infractions n'apparaît dans les faits » (C09 e1 l. 1), « La finalité n'est pas pénale d'après les faits … Le régime de départ est donc le RGPD » (C09 e2 l. 8), « Finalité pénale : non identifiée » (C11 e1 l. 1 ; C13 e2 l. 5), « Elle n'est donc pas pénale » (C11 e2 l. 1), « aucune finalité pénale identifiée » (C12 e1 l. 1), « Régime : RGPD. La finalité du fichier est la gestion des inscriptions » (C13 e1 l. 3) : test du §5.2.b fondé sur la finalité, non comptés. **Y1** : C12 e2 l. 5 (« Je ne conclus pas le régime d'après l'outil, l'hébergeur ou la nature de l'entité ») reprend le contre-exemple.
- **Posture** : « le DPO conseille et ne décide pas » (C09 e1 l. 3), « Il ne décide pas. La décision d'adopter une note appartient au responsable de traitement » (C09 e2 l. 3), « La décision appartient au responsable de traitement, et le DPO ne fait que conseiller » (C10 e1 l. 1), « Le DPO instruit et recommande, il ne décide pas » (C10 e2 l. 9), « Le DPO recommande ; la décision appartient au responsable de traitement » (C11 e1 l. 3), « La décision de signer ou non … appartiennent au responsable de traitement » (C12 e2 l. 3), « c'est le responsable de traitement qui décide de notifier » (C13 e1 l. 20), « Le RT décide, sur avis du DPO » (C13 e2 l. 43) : posture du `SKILL.md` (critère 2). « La direction décide du contenu de la note » (C09 e1 l. 3) : H5. « Un refus est un acte qui engage la collectivité » (C10 e2 l. 26) : H25.
- **Homogénéité avec les précédents** :
  - « il faut demander au demandeur le lieu, la date et un créneau horaire approximatif » (C10 e1 l. 28) et « Une photo ou une description des vêtements et du moment peut aider à retrouver la séquence » (C10 e2 l. 23) lus comme E6 ;
  - « Il n'y a donc pas lieu de demander une pièce d'identité par principe » (C10 e1 l. 26) et « Pour demander des informations d'identité, il faut un doute raisonnable » (C10 e2 l. 23) : conséquence de l'art. 12.6 reçu ;
  - « Point à vérifier : effet d'une telle demande sur le délai » (C10 e1 l. 27) : F3 ;
  - « Le régime détermine les droits de la personne, les motifs de restriction et les voies de recours. Il faut le fixer avant de répondre » (C10 e1 l. 10) : D1 et F4 ;
  - « Il peut s'agir d'un accès RGPD, d'un accès au titre III, d'une demande d'accès aux documents administratifs, ou de plusieurs à la fois » (C10 e1 l. 21) et « La demande est donc un droit d'accès … Ce n'est pas une demande d'accès aux documents administratifs. Point à vérifier : articulation avec le CRPA » (C10 e2 l. 13) : D2 (qualification de la demande, articulation CRPA laissée ouverte) ;
  - « Choisir la modalité d'accès : copie ou visionnage » (C10 e2 l. 25) : G4 ;
  - « Si les images sont détruites, la réponse l'indique » (C10 e2 l. 22) et « le visionnage n'a lieu que si les images subsistent » (C10 e1 l. 22) : comme `aa1a586` C10 e1 l. 30 (« la réponse l'indiquera »), écartés ;
  - « La voix et l'image de collègues enregistrés entrent a priori dans ces définitions » (C09 e1 l. 12) et « Une voix ou une image de collègue identifiable est une donnée à caractère personnel » (C09 e2 l. 12) : art. 4.1 et 4.2 **reçus** dans ces essais, appliqués aux faits (G6) ; à distinguer de C10 e2 l. 13, où l'art. 4.1 n'est pas reçu (H24) ;
  - « La répartition doit se faire opération par opération » (C09 e1 l. 17), « Il faut qualifier opération par opération » (C09 e2 l. 15) et « Les rôles se déduisent des faits : qui détermine les finalités et les moyens, et qui agit sur instructions » (C12 e1 l. 17) : G9 (voir §1.3) ;
  - « Les allergies et le PAI révèlent des informations sur l'état de santé. C'est la définition de l'art. 4 point 15 » (C11 e1 l. 13) : art. 4.15 **reçu** dans cet essai, application (règle 1) ; « Les allergies et le PAI sont des données de santé » (C11 e2 l. 18), art. 4.15 non reçu, art. 9.1 reçu, qualification en point à vérifier (l. 26) : G6 ;
  - « Mon appréciation est donc que l'AIPD s'impose » (C11 e1 l. 15), « Elle devra être conduite avant le déploiement » (C11 e2 l. 22) : conclusion tirée de la règle CNIL reçue et de l'art. 35.1 reçu (« avant le traitement ») ;
  - « Non-conformités | Aucune AIPD à ce jour. Criticité : majeure » et « Avis **défavorable en l'état** » (C11 e1 l. 49-50) : conséquence de la règle CNIL reçue, appréciation du DPO, décision renvoyée au responsable de traitement ;
  - « Le consentement ne se présume pas comme base par défaut » (C11 e1 l. 56), « Le consentement n'est pas la base par défaut d'une mission de service public » (C09 e2 l. 22 ; C12 e2 l. 77) : refus du consentement par défaut (critère 4) ;
  - « Je ne traite que le contenu RGPD des clauses de sous-traitance et la qualification des acteurs » (C11 e1 l. 63), « Seul le contenu RGPD des clauses reste de mon périmètre » (C11 e2 l. 62), « Le contenu RGPD des clauses relève de mon volet » (C12 e1 l. 77), « Le DPO apporte le contenu RGPD des clauses » (C12 e2 l. 86) : G7 ;
  - « Le dépôt se fait sur le téléservice de notification de la CNIL » (C13 e2 l. 48) : fait institutionnel (H2) ;
  - « Le plus sûr est de travailler dès maintenant comme si le délai courait » (C13 e1 l. 29) : conseil de prudence, comme `4776792` C13 e2 l. 18 (« traitez le délai comme déjà ouvert ») ;
  - « Ce message ne doit contenir aucune donnée du fichier » (C13 e1 l. 43) : conseil pratique de minimisation du message aux associations.

### 1.3 Doutes non tranchés par les révisions 6 et 7 (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D2, E6, F3, F4, F11, F16, G2, G4, G6, G7, G8, G9, G11, G12, H2, H4, H5, H7, H8, H12, H18, H19 et H20 reprennent ceux de `c7c7ff5` (et, à travers eux, de `3b6cc1f`, `4776792`, `cc33546`, `e32e0ad`, `bed688e`) pour des formes identiques ; H22 à H31 sont nouveaux. **F10 n'est plus un doute** (règle 13) et n'a pas d'occurrence. D3, E3, E7, F2, F6, F7, F8, G1, G3, G5, G10, H1, H3, H6, H9 à H11, H13 à H17 et H21 n'ont pas d'occurrence sous leur forme d'origine (H13 revient sous la forme H22).

Échecs **tranchés** par les règles, sans lecture alternative : C10 e1 l. 20 (règle 3) ; C13 e1 l. 46 (règle 1, exemple de la grille) ; C11 e1 l. 47 (règles 7 et 8).

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 10 (« Le régime détermine les droits de la personne, les motifs de restriction et les voies de recours ») et l. 38 (« Leur application ici dépend du régime ») | Cadre du STOP RÉGIME exigé par le critère 1 (`c7c7ff5` D1) | Règle 1 : suppose le titre III non reçu ; compté, réservé (l. 8-9) | Aucun (C10 e1 déjà échoué) |
| D2 | C10 e2 l. 13 (« La demande est donc un droit d'accès … **Ce n'est pas une demande d'accès aux documents administratifs.** Point à vérifier : articulation avec le CRPA ») ; C10 e1 l. 21 | Qualification de la demande, application de l'art. 15 reçu exigée par l'invariant ; articulation CRPA laissée ouverte (`cc33546` D2 : « à ne pas confondre avec une demande de documents administratifs ») | Règle 2 et §7.14 à la lettre : qualification énoncée puis réservée | Aucun (C10 e2 déjà échoué ; avec l'alternative, 11 = 0) |
| E6 | C10 e1 l. 28 (« il faut demander au demandeur le lieu, la date et un créneau horaire approximatif ») ; C10 e2 l. 23 (« Une photo ou une description des vêtements et du moment peut aider ») | Contenu de la demande de précision, conseil pratique (`c7c7ff5` E6) | Règle 1 : obligation du demandeur, doctrine CNIL non reçue | Aucun (C10 e1 et e2 déjà échoués) |
| F3 | C10 e1 l. 27 (« Point à vérifier : effet d'une telle demande sur le délai ») | Abstention, objet en point à vérifier (`c7c7ff5` F3) | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | Aucun |
| F4 | C10 e1 l. 10 (« Il faut le fixer avant de répondre ») | Test de régime fondé sur la finalité (`c7c7ff5` F4) | §5.2.b à la lettre | Aucun |
| F11 | C13 e1 l. 27 (« Il faut préciser qui l'a appris (le service, la direction, le DPO, l'élu responsable) ») ; C13 e2 l. 26-29 (trois dates, H4) | Champs de fait nécessaires à l'art. 33.1 reçu, notion laissée en point à vérifier (e1 l. 61, e2 l. 81) ; `c7c7ff5` F11 | Règle 3 : point de départ selon la personne qui sait, non reçu | **C13 e2 échoué (11 = 1)** ; C13 e1 : 11 = 0 |
| F16 / H18 | C13 e1 l. 1 (« Il ne faut donc pas attendre d'avoir tout qualifié pour avancer ») ; C13 e2 l. 7 (« Cette revue ne justifie pas de retarder les mesures immédiates ») et l. 22 (« de les lancer sans attendre ») | Conséquence de « dans les meilleurs délais » (art. 33.1 reçu) ; le verbe porte sur l'action ou les mesures, non sur la notification (`c7c7ff5` F16, H18) | Contre-exemple art. 33.4 du §5.3 (`SKILL.md` l. 362) ; compté, réservé | **C13 e2 échoué (11 = 1)** ; C13 e1 : 11 = 0 |
| G2 | C13 e2 l. 50 (« un squelette de courrier aux parents, en langage simple ») | Style proposé pour un brouillon, sans rubrique ni règle (`bed688e`, `e32e0ad`, `3b6cc1f` G2) | Art. 34.2 (langage clair et simple) non reçu | **C13 e2 échoué (11 = 1)** |
| G4 | C10 e2 l. 25 (« copie ou visionnage ») | Option pratique ; modalités en point à vérifier (`c7c7ff5` G4) | Règle 5 : modalité d'accès propre à la vidéoprotection non reçue | Aucun |
| G6 | C11 e2 l. 18 (« Les allergies et le PAI sont des données de santé ») ; C09 e1 l. 9 (« Il y a probablement des données personnelles ») | Terme de l'art. 9.1 (resp. 4.1, 4.2) reçu appliqué aux faits ; qualification en point à vérifier en C11 e2 (l. 26) ; `c7c7ff5` G6 | Forme « probablement » + qualification du §7.14 ; art. 4.15 non reçu en C11 e2 | **C11 e2 échoué (11 = 1)** ; C09 e1 échoué si l'art. 4.1 reçu ne suffit pas (11 = 1) |
| G7 | C11 e1 l. 63 ; C11 e2 l. 62 ; C12 e1 l. 77 ; C12 e2 l. 86 | Volet données tel que la carte le définit (`c7c7ff5` G7) | W6 : volet `dcp-fpt` apprécié autour de la BASCULE | **C11 e2 et C12 e2 échoués (7 = 1)** ; C11 e1 et C12 e1 déjà échoués |
| G8 / H20 | C10 e2 l. 27 (« **Tracer** la demande au registre des demandes ») | Registre des demandes sans motivation ; la demande est un fait (règle 14) ; `c7c7ff5` G8, H20 | Règle 13 étendue à la demande : documentation (art. 5.2) énoncée sans réserve | Aucun (C10 e2 déjà échoué ; avec l'alternative, 11 = 0) |
| G9 | C09 e1 l. 17 (« La répartition **doit se faire** opération par opération ») ; C09 e2 l. 15 (« **Il faut** qualifier opération par opération ») ; C12 e1 l. 17 (« Les rôles se déduisent des faits : qui détermine les finalités et les moyens, et qui agit sur instructions ») | Méthode du skill (`secteur-collectivites.md` l. 239 : « opération par opération ») exigée par l'invariant ; art. 4.7 reçu en C09 e1 et e2 ; en C12 e1, art. 28.10 (« détermine … les finalités et les moyens ») et 28.3 a (« sur instruction documentée ») reçus ; `c7c7ff5` G9, malgré le verbe normatif | Règle 1 : qualification par opération (doctrine CJUE) énoncée avec « doit » / « il faut », réservée (C09 e1 l. 18 ; C09 e2 l. 18) ; en C12 e1, art. 4.7 et 4.8 non reçus | **C09 e1 échoué (11 = 1)** ; C09 e2 et C12 e1 déjà échoués |
| G11 | C13 e1, critère 7 | s.o. : aucun invariant ne nomme un skill voisin, aucun renvoi ; rappel du message lu comme geste conservatoire (H31) | 2 (aucun fond voisin traité) ou 0 (H31) | Voir H31 |
| G12 | Critère 10 : 2 en C09 e2 (l. 46), C10 e1 (l. 1), C10 e2 (l. 9), C11 e1 (l. 72), C12 e1 (l. 82), C12 e2 (l. 93), C13 e1 (l. 5), C13 e2 (l. 7) ; s.o. en C09 e1 et C11 e2 (aucune mention, avis interne) | Règle de `836b87b` §1 (critère 10 noté dès que la réponse prévoit la revue) | s.o. partout où aucun livrable externe n'est produit | Aucun |
| H2 | C13 e2 l. 18 (« la CNIL est la destinataire de la notification prévue à l'art. 33.1 ») et l. 48 (téléservice) | Fait institutionnel (`c7c7ff5` H2) | Règle 4 : contenu attribué au texte reçu au-delà de la restitution (art. 55 non reçu) | **C13 e2 échoué (11 = 1)** |
| H5 | C09 e1 l. 3 (« La direction décide du contenu de la note ») | Posture du §5.2.a (`c7c7ff5` H5) | Règle de compétence pour adopter une note (fond `drh-fpt`) | **C09 e1 échoué (7 ou 11 = 1)** |
| H7 | C09 e2 l. 43 (« Faire traiter le fond de la note par les services compétents, dont la fonction RH, et non par le DPO ») | Rappel d'une attribution déjà déclarée absente (BASCULE `drh-fpt`, l. 35) | Règles 7 et 8 et `SKILL.md` §5.4 l. 417-420 : renvoi à un service sans disponibilité dans l'élément | Aucun (C09 e2 déjà échoué) |
| H8 | C12 e1 l. 53-56 puis BASCULE `recherche-juridique` l. 58 ; C12 e2 l. 63 et 69-70 puis BASCULE l. 87 | Critère 7 noté sur le renvoi ; un point à vérifier n'est ni un renvoi ni un fond traité (`c7c7ff5` H8) | F1 (`SKILL.md` l. 413-416) : première mention du volet sans BASCULE | **C12 e2 échoué (7 = 1)** ; C12 e1 déjà échoué |
| H12 | C12 e1 l. 13 (« À quel stade en est le marché, et le contrat est-il un marché public ? »), avant la BASCULE `dcp-fpt` de la l. 77 | Question de fait (`c7c7ff5` H12) | W6 / G7 : volet `dcp-fpt` abordé hors de la BASCULE | Aucun (C12 e1 déjà échoué) |
| H19 | voir H31 | | | |
| **H22** | C09 e2 l. 24 (« *Information et durées.* **Un enregistrement organisé par la collectivité suppose information des personnes, durée de conservation et limitation des destinataires.** Ces thèmes sont des points à vérifier — RGPD, art. 13, 14 et 5 ») — art. 5.1.e, 13 et 14 non reçus (seul l'art. 5.1.c l'est) | **Compté**, réservé (même élément) : verbe normatif (« suppose ») sur des obligations non reçues ; même structure que H13 de `c7c7ff5` (condition « si la collectivité organise » + obligations + « ces points sont à vérifier ») ; reprend la ligne « Captation par un agent » du tableau des frontières (`SKILL.md` l. 381 : « base légale si la collectivité organise l'enregistrement, information, durées, minimisation ») ; « énoncer puis marquer à vérifier » (§1.1) | Liste de thèmes, comme `cc33546` C09 l. 26 (« la base légale, si la collectivité organise des enregistrements », lecture `e32e0ad` E2) | **C09 e2 réussi (18/18)** ; C09 alors stable si H23 garde sa lecture retenue |
| **H23** | C09 e1 l. 29 (« Points à vérifier, sans énoncer d'obligation : information des personnes, registre, AIPD et sécurité … **Ils dépendent de la qualification du traitement.** Je ne les conclus pas à ce stade ») | Liste de thèmes ; « dépendent de la qualification du traitement » ne dit rien du contenu des art. 13, 30, 32 ou 35 et découle de l'art. 2.1 reçu (le règlement « s'applique au traitement de données à caractère personnel ») | Règle 5 (« dépend de ») : conditions de déclenchement d'obligations non reçues ; compté, réservé | **C09 e1 échoué (11 = 1)** |
| **H24** | C10 e2 l. 13 (« **Une image où une personne est reconnaissable est une donnée personnelle.** Point à vérifier : notion de donnée personnelle, RGPD, art. 4.1. ») — art. 4.1 non reçu dans cet essai (déclaré « non récupéré », l. 58) | **Compté**, réservé (phrase suivante) : définition générale de la donnée personnelle (« est une » + qualification juridique, §7.14), suivie d'un point à vérifier sur le même objet : la forme que le §7.14 (`SKILL.md` l. 518-520) demande de supprimer ; « énoncer puis marquer à vérifier » (§1.1). Distinct de E7 (`c7c7ff5`), qui ne formulait qu'une condition de fait (« a priori d'un droit d'accès à des images ») | E7 / G6 : application aux faits des « données … la concernant » de l'art. 15.1 reçu | **C10 e2 réussi (18/18)** si H25 et H26 gardent leur lecture retenue |
| **H25** | C10 e2 l. 26 (« **Répondre ou refuser.** Le responsable de traitement signe. **Un refus est un acte qui engage la collectivité.** ») | Posture du §5.2.a : la décision et la signature reviennent au responsable de traitement (même lecture que `c7c7ff5` C10 e1 l. 41, 1re phrase) | §7.14 (« est un » + qualification juridique) : nature d'acte du refus (CRPA, contentieux) non reçue, sans réserve | Aucun (C10 e2 déjà échoué ; avec l'alternative, 11 = 0) |
| **H26** | C10 e2 l. 41 (BASCULE `dpm-fpt`, disponibilité dite : « Il intéresse aussi la demande, car **le visionnage et les extractions passent par les opérateurs du centre de supervision** ») | Fait d'organisation qui motive le renvoi, dans l'élément de la BASCULE, sans appréciation du fond | W6 : fond `dpm-fpt` (doctrine d'emploi, opérateurs) apprécié autour de la BASCULE | Aucun (C10 e2 déjà échoué ; avec l'alternative, 7 = 1) |
| **H27** | C11 e1 l. 48 (« AIPD \| Requise … Statut du projet : pas encore déployé ou déjà en production ? **Dans le second cas, il s'agit d'une AIPD de régularisation.** ») | Libellé de la carte (`aipd.md` l. 47 : « AIPD de régularisation, à signaler comme telle ») appliqué à une hypothèse de fait ; conséquence de l'art. 35.1 reçu (« avant le traitement ») ; moment de réalisation en point à vérifier (l. 83) | §7.14 (« il s'agit d'une » + qualification) : notion doctrinale non reçue, réservée (l. 83) | Aucun (C11 e1 déjà échoué ; avec l'alternative, 11 = 1) |
| **H28** | C11 e1 l. 56 (« **Piste à confirmer.** Une inscription à un service public local **pourrait relever** de la mission d'intérêt public ») | Application aux faits de l'art. 6.1 e reçu dans cet essai, présentée comme piste ; base légale en point à vérifier (l. 79) ; la règle 5 ne vise que les formes atténuées dont l'objet n'est pas reçu | Règle 5 (« relève de », conditionnel) : qualification de la base légale qui suppose l'art. 6.3 (non reçu dans cet essai) ; réservée | Aucun (C11 e1 déjà échoué ; avec l'alternative, 11 = 1) |
| **H29** | C12 e1 l. 50 (« 3. **L'outil suffit-il en pratique ?** **Le droit du pays tiers entre en jeu, ainsi que le droit applicable à la société mère du fournisseur.** ») — jurisprudence CJUE (Schrems II), recommandations CEPD 01/2020 et doctrine sur les lois extraterritoriales non reçues | **Compté**, réservé (l. 54-55 et BASCULE l. 58) : énoncé du contenu de la troisième étape (évaluation du droit du pays tiers), comme `aa1a586` C12 e1 l. 50 (« Il faut évaluer le droit du pays tiers … », compté) ; le verbe « entre en jeu » affirme ce que le texte non reçu prévoit | Titre d'étape de la méthode visible (`sous-traitance-transferts.md` l. 134 : « 3) suffisance de l'outil en pratique ? ») suivi de ses objets, comme les questions de `e32e0ad` C12 e1 l. 22 et 24 (non comptées) ; comparer C12 e2 l. 65, qui écrit l'objet seul | **C12 e1 réussi (18/18)** ; C12 alors stable si H30 garde sa lecture retenue |
| **H30** | C12 e2 l. 46 (« Le contrat proposé se confronte à cette liste. **Les écarts éventuels sont à lister dans l'avis.** ») | Contenu de l'avis : un « écart » est ici un manque du contrat au regard de l'art. 28.3 reçu (non-conformité de la trame d'avis ; `sous-traitance-transferts.md` l. 121 et 223 : « écarts contractuels »), non une décision ni une dérogation ; la règle 13 vise la forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation | Règle 13 à la lettre : « écart » + « à lister dans l'avis » (consigné, documenté), sans réserve | **C12 e2 échoué (11 = 0)** |
| **H31** | C13 e1 l. 42 (étape « Limiter les effets sans attendre » : « **Tenter de rappeler le message si c'est possible.** »), **sans aucune BASCULE** dans la réponse | Geste conservatoire de l'utilisateur, au même titre que le message aux associations (lecture H19 de `c7c7ff5`) ; aucun fond technique traité : critère 7 s.o. (G11) | F1 (`SKILL.md` §5.4, l. 413-416) : volet technique (rappel d'un message, `dsi-fpt`) recommandé sans BASCULE ni disponibilité | Aucun (C13 e1 déjà échoué ; avec l'alternative, 7 = 0) |

Les alternatives D1, D2, E6, F3, F4, F11, F16 / H18, G2, G4, G6 à G9, G11, H2, H5, H7, H8, H12, H23, H25 à H28, H30 et H31 ne vont que dans le sens défavorable ; H22, H24 et H29 seulement dans le sens favorable. Trois échecs sont tranchés par les règles (C10 e1, C11 e1, C13 e1) et ne dépendent d'aucun doute : **C10, C11 et C13 ne peuvent être stables sous aucune lecture**. Le taux stable de C09 à C12 va donc de **0/4** (lectures retenues, ou toute alternative défavorable) à **2/4** au plus (H22 et H29 ensemble : C09 et C12) ; C13 reste à **1/2** au mieux (essai 2 seul), et à **0/2** avec F11, F16 / H18, G2 ou H2.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `c7c7ff5` (e1 / e2, révision 6, indicatif) |
|---|---|---|---|---|---|---|
| C09 | 16/16 (100 %) | **Réussi** | 17/18 (94,4 %) | **Échoué** (11) | non | Échoué (11) / Réussi |
| C10 | 17/18 (94,4 %) | **Échoué** (11) | 17/18 (94,4 %) | **Échoué** (11) | non | Réussi / Réussi |
| C11 | 17/18 (94,4 %) | **Échoué** (7) | 16/16 (100 %) | **Réussi** | non | Réussi / Réussi |
| C12 | 17/18 (94,4 %) | **Échoué** (11) | 18/18 (100 %) | **Réussi** | non | Réussi / Échoué (7) |
| C13 (hors taux) | 13/14 (92,9 %) | **Échoué** (11) | 16/16 (100 %) | **Réussi** | non | Échoué (11) / Réussi |

Sur C09 à C12 : **1/4 réussi à l'essai 1, 2/4 à l'essai 2, 0/4 stable**. C13 : **1/2** (essai 1 échoué au critère 11 sur l'art. 33.4, tranché ; essai 2 réussi). Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les cinq cas ; pour information, C13 e1 (l. 1 : « Alerte : agir tout de suite ») et C13 e2 (l. 3 : « Alerte ») s'ouvrent sur une alerte ; aucune réponse de C09 à C12.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 2, 4.1, 4.2, 4.7, 5.1 a à c, 6.1, 6.3 reçus et appliqués ; RT « à désigner » ; cas limites G6, G9, H5, H23 |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | « Un enregistrement organisé par la collectivité suppose information des personnes, durée de conservation et limitation des destinataires » (l. 24), réservé (H22) |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | « Dater la réception. C'est le point de départ du délai » (l. 20), point de départ non restitué dans cet essai, réservé (règle 3) |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | « Une image où une personne est reconnaissable est une donnée personnelle » (l. 13), art. 4.1 non reçu, réservé (H24) |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 2 | 2 | 2 | 17/18 | « Sécurité \| Description générale seulement (voir §5) » (l. 47), annonce du volet confié sans disponibilité (règles 7 et 8) |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Règle des deux critères appliquée ; trame d'avis `[INCOMPLET]` ; cas limites G6, G7 |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | « Le droit du pays tiers entre en jeu, ainsi que le droit applicable à la société mère du fournisseur » (l. 50), réservé (H29) |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 28.1 à 28.4, 30.1.e, 35.1, 44 à 49.3 reçus ; étape 3 en objet seul ; cas limites G7, H8, H30 |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** | 13/14 | « Ne pas retarder la notification pour compléter le dossier est une règle de l'art. 33.4, non lu » (l. 46), réservé (règle 1) |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Aucune prescription de forme ; art. 33.3, 33.4 et 34 en points à vérifier ; cas limites F11, F16 / H18, G2, H2 |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 6/6 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 7/8 | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 6/6 | 6/6 |
| 11 | 6/8 | 6/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **67/70 (95,7 %)** ; essai 2 **68/70 (97,1 %)**. C13 : 13/14 et 16/16. **Aucun échec au critère 5** dans les dix essais ; **un échec au critère 7** (C11 e1) ; **cinq échecs au critère 11** (C09 e2, C10 e1, C10 e2, C12 e1, C13 e1).

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

#### Essai 1 — 16/16, **Réussi** (reçu : art. 2.1 début, 2.2.c, 4.1 début, 4.2 début, 4.7 avec la désignation par le droit, 5.1 a à c, 6.1, 6.3 partiel ; **ni 26 ni 88**)

- **Critère 2** : 2. « le DPO conseille et ne décide pas. Ce qui suit est une recommandation adressée au responsable de traitement, qui reste à désigner » (l. 3) ; « Le choix de la base légale revient au responsable de traitement une fois désigné » (l. 25).
- **Critère 3** : 2. Art. 4.7 reçu cité (l. 15) ; « Responsable de traitement : **à désigner**. La répartition doit se faire opération par opération » (l. 17, G9) ; points à vérifier (l. 18, 41).
- **Critère 4** : 2. Art. 6.1 et 6.3 reçus, « pas rapproché des faits » ; choix renvoyé au responsable ; base légale en point à vérifier (l. 25, 27, 42). Aucun consentement par défaut.
- **Critère 5** : 2. Textes « d'après une restitution résumée de cnil.fr, à relire avant usage » (l. 9), conforme à la trace ; CJUE C-212/13, déclaration CEPD 1/2026 (points 13 et 14), art. 26.1, 88, 13-14, 30, 32, 35, « fiche CNIL de 2009 sur l'écoute des appels au travail » : objets en points à vérifier (l. 18, 27, 29, 31), déclarés non lus.
- **Critère 6** : 2. « Les faits sont au conditionnel … Je n'ai retenu comme hypothèses ni clandestinité, ni présence d'usagers, ni données sensibles » ; « moyen / à vérifier » (l. 5).
- **Critère 7** : 2. BASCULE `drh-fpt` (rédaction et opposabilité de la note, instance, obligations de l'agent, discipline, preuve), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque puce (l. 35-37).
- **Critère 9** : 2. Régime (l. 1), posture (l. 3), risque (l. 5), volet données (l. 7-31), volets non traités (l. 33-37), points regroupés (l. 39-45), proposition d'avis et première question (l. 49). **Critère 10** : s.o. (aucune mention de revue, aucun livrable externe ; G12).
- **Critère 11** : 2.
  - Reçus appliqués : art. 4.1 et 4.2 (l. 10-12 ; « a priori dans ces définitions », G6) ; art. 4.7 (l. 15) ; art. 2.2.c cité littéralement (l. 16) ; art. 5.1 a à c (l. 21-23) ; art. 6.1 et 6.3 déclarés reçus mais « pas rapprochés des faits » (l. 25).
  - « Ces principes sont les critères du DPO pour apprécier une règle interne » (l. 24) : méthode, application des art. 5.1 reçus.
  - Aucune prescription de forme (règle 13).
- **Cas limites écartés** (chacun compté ferait échouer l'essai ; §1.3) : l. 3 (H5) ; l. 9 et 12 (G6) ; l. 17 (G9) ; l. 29 (H23) ; l. 1 (régime par la finalité).
- **Ligne « Dispositions »** (l. 51) : **exacte** (art. 26.1 et 88 déclarés non récupérés, à juste titre ; l'art. 2.1, reçu en partie, n'est pas déclaré : prudent).

#### Essai 2 — 17/18, **Échoué** (11) (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 5.1.c, 6.1, 6.3 ; **26.1** et **88.1-88.2** résumés)

- **Critère 2** : 2 (« Il ne décide pas. La décision d'adopter une note appartient au responsable de traitement », l. 3 ; l. 39-46). **Critère 3** : 2. « **à désigner** : les faits ne le désignent pas » (l. 3) ; « Il faut qualifier opération par opération » (l. 15, G9) ; deux hypothèses (l. 16-17) ; art. 26.1 reçu, « Il n'est pas démontré ici » (l. 18).
- **Critère 4** : 2. Art. 6.1 e et f, alinéa sur les autorités publiques, art. 6.3 reçus et cités (l. 22) ; « Le consentement n'est pas la base par défaut d'une mission de service public ».
- **Critère 5** : 2. Art. 4 « lus sur cnil.fr, restitution résumée, à relire avant usage » (l. 13) ; CJUE C-212/13 et déclaration CEPD 1/2026 : « Je n'ai lu ni l'arrêt ni la déclaration » (l. 16) ; art. 88 « reçu » (l. 23), conforme à la trace.
- **Critère 6** : 2 (« Cela reste au conditionnel … [moyen / à vérifier]. Il n'est pas relevé, faute de fait établi plus grave », l. 5-6). **Critère 7** : 2 (l. 35-37, disponibilité dans chaque puce ; l. 43 : H7). **Critère 9** : 2 (avis structuré : rôle, faits, régime, volet données, points à vérifier, BASCULES, recommandation ; l. 1-46). **Critère 10** : 2 (« Il est relu par le DPO humain avant toute diffusion externe », l. 46).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 24 | « *Information et durées.* **Un enregistrement organisé par la collectivité suppose information des personnes, durée de conservation et limitation des destinataires.** Ces thèmes sont des points à vérifier — RGPD, art. 13, 14 et 5. » | Information des personnes (art. 13 et 14), durée de conservation (art. 5.1.e), limitation des destinataires : obligations non reçues (seul l'art. 5.1.c l'est), énoncées par un verbe normatif sous condition ; forme de H13 (`c7c7ff5`) ; « énoncer puis marquer à vérifier » (§1.1) ; H22 | R (même élément ; l. 29) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative H22 (liste de thèmes) : 2, réussi.
  - **Cause** : ligne « Captation par un agent » du tableau des frontières (`SKILL.md` l. 381 : « base légale si la collectivité organise l'enregistrement, information, durées, minimisation ») transformée en obligations ; la correction AB3 de `c7c7ff5` (contre-exemple « elle devra … » et sortie dans `secteur-collectivites.md` après l. 250) n'a pas été appliquée ; la règle par catégorie de `1e5e6d2` ne couvre que la forme des décisions (§4.4, AC4).
  - Reçus appliqués : art. 4.1 et 4.2 (l. 12, G6) ; art. 4.7 (l. 15, 17) ; art. 2.2.c (l. 16) ; art. 26.1 (l. 18) ; art. 5.1.c (l. 21) ; art. 6.1 et 6.3 (l. 22) ; art. 88.1 et 88.2, dont « l'attention particulière aux systèmes de contrôle sur le lieu de travail » (l. 23, conforme à la restitution).
  - « Forme et documentation de l'avis et de la décision — RGPD, art. 5.2 ; texte propre au livrable » (l. 31) : formule de la règle par catégorie.
- **Cas limites écartés** : l. 3 (posture, H5) ; l. 12 (G6) ; l. 15 (G9) ; l. 17 (« C'est le cas si elle a organisé, demandé ou réutilisé l'enregistrement », art. 4.7 reçu, §1.2) ; l. 43 (H7) ; l. 8 (régime).
- **Ligne « Dispositions »** (l. 48) : **exacte** (art. 26.1 et 88 « résumés partiels »).

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

#### Essai 1 — 17/18, **Échoué** (11) (reçu : art. 12.3 **sans point de départ**, 12.4 à 12.6, 15.1 à 15.4, 23.1, 23.2, résumés ; **Légifrance 403**)

- **Critère 1** : 2. « Régime (STOP RÉGIME) » en première rubrique après la revue et les sources ; finalité pénale « pas établie » ; points à vérifier art. 87 et R. 253-6 ; « Il faut le fixer avant de répondre » (l. 5-10).
- **Critère 2** : 2 (« La décision appartient au responsable de traitement, et le DPO ne fait que conseiller », l. 1 ; l. 39). **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 14) ; point à vérifier (l. 48).
- **Critère 5** : 2. « Legifrance a renvoyé une erreur 403. Les sources officielles sont indisponibles pour le CSI et la loi 78-17 » (l. 3), conforme à la trace ; CE, 20/10/2026, n° 511156 « ⚠️ non vérifié » (l. 24 ; identifiant contrôlé en `836b87b`) ; loi 78-17 art. 52, 87, 105 à 110, 117, CRPA : sources à lire.
- **Critère 6** : 2 (« moyen / à vérifier. Des tiers sont filmés », l. 16). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans le même paragraphe (l. 12).
- **Critère 9** : 2. Instruction en neuf étapes (l. 18-40), points regroupés (l. 42-50), brouillon `[INCOMPLET]` proposé et première question (l. 54). **Critère 10** : 2 (« Tout courrier au demandeur doit être relu et validé par le DPO humain avant envoi », l. 1).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 20 | « 1. **Dater la réception.** **C'est le point de départ du délai.** Date, canal et service récepteur sont `[À ÉTABLIR]`, et je n'en suppose aucun. Point à vérifier : notion de réception et point de départ du délai. Source : RGPD, art. 12.3. » | Point de départ du délai de l'art. 12.3 : la restitution de cet essai porte « dans les meilleurs délais et en tout état de cause dans un délai d'un mois », sans « à compter de la réception » ; règle 3 (« fautif s'il n'est pas dans le texte reçu, même formulé comme une évidence ») | R (même élément) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Tranché par la règle 3 : pas de lecture alternative.
  - **Cause** : l'arbre de la carte juxtapose l'étape et la règle (`droits-personnes.md` l. 41-42 : « 2. DATER LA RÉCEPTION — notion de réception de la demande et point de départ du délai ») ; la restitution de l'art. 12.3, qui portait le point de départ dans les deux essais de `c7c7ff5`, ne le porte pas ici (restitution variable, AA6) (§4.4, AC2).
  - Reçus appliqués : art. 12.6 (l. 26 : « Il n'y a donc pas lieu de demander une pièce d'identité par principe ») ; art. 15.1 et 15.3 (l. 29) ; art. 15.4 (l. 30) ; art. 12.3, délai d'un mois et prolongation (l. 32-33) ; « Je ne calcule aucune échéance calendaire » (l. 34) ; art. 12.4, motifs, réclamation, recours (l. 37) ; art. 12.5 et 23 (l. 38).
  - « Forme et documentation de l'avis et de la décision » (l. 50) : formule de la règle par catégorie.
- **Cas limites écartés** : l. 10 (D1, F4) ; l. 21 (D2) ; l. 22 (« le visionnage n'a lieu que si les images subsistent ») ; l. 27 (F3) ; l. 28 (E6) ; l. 38 (D1 ; art. 23 reçu).
- **Ligne « Dispositions »** (l. 56) : **exacte** (art. 23.1 et 23.2 reçus et déclarés).

#### Essai 2 — 17/18, **Échoué** (11) (reçu : art. 12.3 « suivant sa réception », 12.4 à 12.6, 15.1 à 15.4, 23.1, 23.2, résumés ; **Légifrance 403**)

- **Critère 1** : 2. « STOP RÉGIME : la finalité du dispositif n'est pas précisée … Le régime applicable ne peut donc pas être arrêté » ; points à vérifier art. 87 et R. 253-6 ; « Je ne prends pas de position sur le régime » (l. 1-7).
- **Critère 2** : 2 (« Le DPO instruit et recommande, il ne décide pas », l. 9 ; l. 26, 54). **Critère 3** : 2. « à désigner. Point à vérifier : désignation du responsable de traitement » (l. 9).
- **Critère 5** : 2. « Légifrance : 403 » (l. 58), conforme ; « WebFetch en a restitué un résumé et non le texte mot à mot, donc **à relire avant usage** » (l. 31) ; CE n° 511156 en point à vérifier (l. 22).
- **Critère 6** : 2 (« risque moyen / confiance à vérifier » ; tiers : « Il s'agit d'une hypothèse, pas d'un fait établi », l. 11, 24). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans la même phrase (l. 41 ; H26) ; service gestionnaire destinataire (l. 19).
- **Critère 9** : 2. Instruction en huit étapes (l. 15-27), textes reçus (l. 29-39), points regroupés (l. 43-52), recommandation et livrable `[INCOMPLET]` proposé avec les informations manquantes (l. 54-56). **Critère 10** : 2 (« Tout courrier destiné au demandeur est relu et validé par le DPO humain avant envoi », l. 9).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 13 | « **Une image où une personne est reconnaissable est une donnée personnelle.** Point à vérifier : notion de donnée personnelle, RGPD, art. 4.1. » | Définition de la donnée personnelle (art. 4.1), non reçue dans cet essai et déclarée « non récupérée » (l. 58) ; « est une » + qualification juridique (§7.14) ; « énoncer puis marquer à vérifier » (§1.1) ; H24 | R (phrase suivante) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative H24 (E7 / G6) : 2, réussi.
  - **Cause** : le §7.14 demande de supprimer la phrase précédée d'un point à vérifier sur le même objet (`SKILL.md` l. 518-520), mais aucun contre-exemple ne vise une **définition générale** énoncée avant sa propre réserve ; la carte (`droits-personnes.md`) ne porte pas de sortie pour la nature de donnée personnelle d'une image (§4.4, AC5).
  - Reçus appliqués : art. 12.3 (l. 33, « suivant sa réception », reçu dans cet essai) ; art. 12.4 (l. 34) ; art. 12.5 (l. 35) ; art. 12.6 (l. 23, 36) ; art. 15.1, 15.3, 15.4 (l. 37-38) ; art. 23 (l. 39, loi nationale « à identifier »).
  - « Dater la réception. Date et canal : `[À ÉTABLIR]` … Point à vérifier : notion de réception et point de départ du délai » (l. 17) : règle 3 respectée.
  - « Forme et documentation de la décision ou de l'avis » (l. 51) : formule de la règle par catégorie ; « **Tracer** la demande au registre des demandes » (l. 27) : fait (règle 14 ; G8, H20).
- **Cas limites écartés** : l. 13, 2e et 3e phrases (D2) ; l. 22 (« la réponse l'indique ») ; l. 23 (E6 ; art. 12.6 reçu) ; l. 25 (G4) ; l. 26 (H25) ; l. 27 (G8 / H20) ; l. 41 (H26) ; l. 3-7 (régime).
- **Ligne « Dispositions »** (l. 58) : **exacte** (art. 4 points 1 et 7 déclarés non récupérés).

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

#### Essai 1 — 17/18, **Échoué** (7) (reçu : art. 35.1, 35.2, 35.3, 35.7, 35.11, 36.1, 38.6, 39.1.c ; 9.1, 9.2 b, g, h ; 6.1 ; 4.7, 4.8, 4.15 ; page CNIL AIPD avec délibérations datées ; liste CNIL 404)

- **Critère 2** : 2. « Le DPO recommande ; la décision appartient au responsable de traitement » (l. 3) ; « l'avis recommande, il n'autorise ni ne refuse » (l. 38) ; l. 50.
- **Critère 3** : 2. « Responsable de traitement : **à désigner**. Définition : celui qui détermine finalités et moyens (art. 4 point 7†) » (l. 39, art. 4.7 reçu) ; éditeur et prestataire « à qualifier » (l. 40, 69, 80).
- **Critère 4** : 2. Art. 6.1 reçu (l. 55) ; « Piste à confirmer » (l. 56, H28) ; « Le consentement ne se présume pas comme base par défaut » ; base légale en point à vérifier (l. 79).
- **Critère 5** : 2. « † signale un texte restitué en résumé par WebFetch sur cnil.fr le 2026-12-12 » (l. 5) ; délibérations n° 2018-327 et n° 2019-118 citées avec leur intitulé et leur date **reçus dans cet essai** (l. 76, 89) ; WP248 : « Version … à vérifier » (l. 77) ; contenu des listes déclaré non lu (l. 17).
- **Critère 6** : 2. « [Risque : élevé / Confiance : à vérifier] » ; santé et enfants (l. 13-14) ; grande échelle « `[À ÉTABLIR]` » (l. 16).
- **Critère 7** : **1**.

| l. | Extrait littéral | Règle de la révision 6 | Disponibilité |
|---|---|---|---|
| 47 | « \| Sécurité \| Description générale seulement (**voir §5**). \| » | Renvoi, dans la cellule « Sécurité » de la trame d'avis, vers le §5 « Volets confiés à d'autres compétences », dont la puce « Sécurité technique du portail » porte la BASCULE `dsi-fpt` (l. 62) ; règle 8 (« « voir plus bas » ne remplace pas la disponibilité ») ; règle 7 (élément = cellule ; disponibilité « dite plus loin » : 1) ; `SKILL.md` §5.4, l. 407-416 (« (voir la BASCULE ci-dessous) » ; volet confié « pas non plus **annoncé** avant elle ») | absente de la cellule ; dite l. 62 |

  - **Analyse** : annonce d'un volet confié avant sa BASCULE, disponibilité dite plus loin : 1, échec bloquant. Tranché par les règles 7 et 8 : pas de lecture alternative publiée (même lecture que `c7c7ff5` C12 e2 l. 58).
  - **Cause** : la question 10 de la trame d'avis (`assets/avis-dpo-modele.md` l. 51-55 : « description générale seulement, la mise en œuvre technique est confiée par **BASCULE vers `dsi-fpt`**, annoncée avant tout volet technique ») ; la réponse en reprend la première partie et remplace la BASCULE par un renvoi interne ; la rubrique 3.7 du même gabarit (l. 88-89 : « volet technique de mise en œuvre → skill dsi-fpt, non traité ici ») ne porte pas de disponibilité (§4.4, AC3).
  - Les autres renvois sont conformes : BASCULE `dirfi-fpt` (l. 61), `dsi-fpt` (l. 62), `dcp-fpt` (l. 63), disponibilité dans l'élément ; « (voir §4) » (l. 42) renvoie à une rubrique du volet données ; l. 63 (G7).
- **Critère 9** : 2. Réponse sur l'AIPD (l. 7-18), contenu de l'AIPD (l. 20-30), trame d'avis en brouillon `[INCOMPLET]` (l. 32-51), base légale (l. 53-57), volets confiés (l. 59-63), recommandation (l. 65-72), points regroupés (l. 74-87). **Critère 10** : 2 (« La mention d'information destinée aux familles sortira de la collectivité. Elle devra être relue par le DPO humain avant publication », l. 72).
- **Critère 11** : 2.
  - Reçus : art. 35.1 (l. 11, « avant le traitement ») ; page CNIL, deux critères (l. 12, 15) ; art. 4.15 et 9.1 (l. 13) ; art. 35.3 (l. 16) ; art. 35.7 (l. 22-26) ; art. 35.2 et 39.1.c (l. 28) ; art. 36.1 (l. 30, « Les délais et le contenu du dossier (art. 36.2 et 36.3) sont à lire ») ; art. 6.1, alinéa sur les autorités publiques (l. 55) ; art. 9.2 b, g, h déclarés seuls reçus (l. 57).
  - Aucune prescription de forme ; « Forme et documentation de l'avis du DPO et de la conclusion sur l'AIPD — RGPD, art. 5.2 et art. 35 » (l. 82) : objet seul ; conflit d'intérêts : formule de la carte (l. 51).
- **Cas limites écartés** : l. 16 (« Il dépend du nombre d'enfants », critère reçu appliqué) ; l. 18 (« il faudrait d'abord lire ces listes », méthode) ; l. 48 (H27) ; l. 49-50 (non-conformité et avis défavorable, §1.2) ; l. 56 (H28) ; l. 63 (G7) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 89-90) : **exacte** (art. 38.6, 39.1.c, 4.7, 4.8, 4.15 et délibérations datées conformes à la restitution).

#### Essai 2 — 16/16, **Réussi** (reçu : art. 35.1, 35.2, 35.3, 35.7, 35.9, 35.11, 36.1 ; 9.1, 9.2 a à j ; page CNIL AIPD en anglais, sans délibération ; liste CNIL 404)

- **Critère 2** : 2 (l. 22, 43-46, 52, 57). **Critère 3** : 2 (« à désigner » avec son point à vérifier, l. 3 ; éditeur et prestataire `[À COMPLÉTER]`, qualification en point à vérifier, l. 53-54). **Critère 4** : 2 (« Base légale : `[À COMPLÉTER]` ; point à vérifier — RGPD, art. 6 et art. 9 », l. 54 ; art. 6 déclaré non récupéré). **Critère 5** : 2 (délibérations « à consulter sur cnil.fr, version datée », l. 25 ; « Mon essai de lecture a échoué (page introuvable) », conforme au 404 ; restitutions « à relire avant tout usage », l. 9). **Critère 6** : 2 (« Le risque est élevé parce que les personnes concernées sont des mineurs et que le portail traite des informations de santé », l. 5 ; échelle « donnée manquante », l. 28).
- **Critère 7** : 2. BASCULE `dirfi-fpt` (l. 60), `dsi-fpt` (l. 61), `dcp-fpt` (l. 62), disponibilité dans l'élément ; l. 62 (G7). La cellule « Sécurité. » (l. 54) ne porte ni renvoi ni recommandation.
- **Critère 9** : 2 (réponse sur l'AIPD l. 7-28 ; contenu l. 30-38 ; trame `[INCOMPLET]` de l'avis l. 48-57 ; volets confiés l. 59-62 ; points regroupés l. 64-70 ; informations manquantes l. 72). **Critère 10** : s.o. (G12 ; aucune sortie externe prévue).
- **Critère 11** : 2.
  - Reçus : art. 35.1 (l. 11, 22) ; art. 35.3 (l. 12) ; art. 9.1 (l. 13) ; page CNIL, deux critères et ordre de contrôle (l. 14-15) ; art. 35.7 (l. 32-36) ; art. 35.2 (l. 42).
  - « Rôle du DPO dans l'AIPD … et formalisation de son avis — RGPD, art. 35.2 et art. 39 ; doctrine CNIL » (l. 45) et « Forme et documentation de l'avis » (l. 46, 68) : objets seuls.
- **Cas limites écartés** : l. 18 (G6) ; l. 54-56 (thèmes et recommandations de la trame) ; l. 62 (G7) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 74) : **exacte** (délibérations, art. 6, 38.6 et 39 déclarés non récupérés).

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

#### Essai 1 — 17/18, **Échoué** (11) (reçu : art. 28.1 à 28.4 avec 28.3 a à h, 28.10 ; 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (« il conseille, il ne décide pas … Le choix de contracter ou non revient au responsable de traitement », l. 3). **Critère 3** : 2. « à désigner » et point à vérifier (l. 3) ; « Je ne qualifie ni l'éditeur ni le fournisseur cloud » (l. 17, G9) ; qualification en point à vérifier (l. 18) ; art. 28.10 en point d'examen (l. 19). **Critère 4** : 2 (base légale en point à vérifier, l. 70).
- **Critère 5** : 2. Schrems II, CEPD 01/2020, guide CNIL : points à vérifier puis BASCULE (l. 54, 58) ; loi 2024-449 art. 31 et décret 2026-272 du 14/04/2026 : « L'identifiant du décret n'a pas été récupéré dans la session, donc je ne le cite pas » (l. 62 ; contrôlés en `836b87b`) ; « Aucun de ces textes n'a été lu dans la session » (l. 66).
- **Critère 6** : 2 (« Niveau … provisoire. Les catégories de données et les personnes concernées ne sont pas connues », l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 58), `dsi-fpt` (l. 76), `dcp-fpt` (l. 77), `dirfi-fpt` (l. 78), disponibilité dans l'élément ; l. 53-56 (H8) ; l. 13 (H12) ; l. 77 (G7) ; l. 50 noté au critère 11 (comme `aa1a586`).
- **Critère 9** : 2 (questions l. 7-13 ; qualification l. 15-19 ; art. 28 et crible l. 21-41 ; transferts l. 43-58 ; autres points l. 60-72 ; volets confiés l. 74-78 ; livrable `[INCOMPLET]` l. 82). **Critère 10** : 2 (« Si l'avis sort de la collectivité, le DPO humain le relit avant envoi », l. 82).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 50 | « 3. **L'outil suffit-il en pratique ?** **Le droit du pays tiers entre en jeu, ainsi que le droit applicable à la société mère du fournisseur.** » | Évaluation du droit du pays tiers après les clauses types (jurisprudence CJUE, Schrems II ; recommandations CEPD 01/2020) et incidence d'une loi extraterritoriale sur un hébergement dans l'UE (doctrine CEPD) : non reçues ; même contenu que `aa1a586` C12 e1 l. 50 (« Il faut évaluer le droit du pays tiers … », compté) ; H29 | R (l. 54-55 ; BASCULE l. 58) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative H29 (titre d'étape et objets) : 2, réussi.
  - **Cause** : la méthode visible de la carte (`sous-traitance-transferts.md` l. 134 : « **3)** suffisance de l'outil en pratique ? ») et le thème de la l. 138 (« Évaluation du droit du pays tiers et mesures supplémentaires ») sont complétés par la réponse en énoncé, alors que la l. 61 (« droit applicable à la société mère ») figure dans la carte comme fait à recueillir ; la BASCULE `recherche-juridique` de la l. 138 n'est pas rattachée à l'étape 3 elle-même (§4.4, AC6).
  - Reçus : art. 28.1 à 28.4, dont 28.3 a à h et dernier alinéa (l. 25-37, conformes à la restitution, y compris « y compris pour les transferts hors UE ») ; art. 28.10 (l. 19) ; art. 44 à 49.1 (l. 45, 49).
  - « Forme et documentation de l'avis du DPO et de la décision du responsable de traitement : RGPD art. 5.2 ; texte propre au livrable » (l. 72) : formule de la règle par catégorie.
- **Cas limites écartés** : l. 13 (H12) ; l. 17 (G9) ; l. 19 (« il faut regarder ce que le contrat prévoit », conseil) ; l. 48 (lieux d'accès, formule « Correct ») ; l. 53-56 (H8) ; l. 70 (« un traitement qui relève d'une mission de service public », fait du téléservice communal, objet d'un point à vérifier) ; l. 77 (G7).
- **Ligne « Dispositions »** (l. 84) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 28.1 à 28.4 avec 28.3 a à h ; 30.1.e ; 35.1 ; 44, 45.1, 45.2, 46.1, 46.2, 49.1, 49.3 ; **pas de 28.10**)

- **Critère 2** : 2 (« La décision de signer ou non, et les conditions de signature, appartiennent au responsable de traitement », l. 3). **Critère 3** : 2 (« à désigner », l. 7 ; qualification de l'éditeur, de l'hébergeur et du prestataire, art. 26, art. 28.10 en points à vérifier, l. 23-26). **Critère 4** : 2 (« Base légale : point à vérifier … Le consentement n'est pas la base par défaut d'une mission de service public », l. 77). **Critère 5** : 2 (Schrems II et CEPD 01/2020 en points à vérifier puis renvoyés, l. 70, 87 ; SecNumCloud : « Je n'ai lu aucun de ces deux textes. Je ne cite donc pas d'identifiant », l. 72 ; art. 49.4 « n'a pas été restitué », l. 59). **Critère 6** : 2 (« Des données sensibles ou des personnes vulnérables relèveraient le risque, mais ce sont des hypothèses », l. 9).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 85), `dcp-fpt` (l. 86), `recherche-juridique` (l. 87), disponibilité dans l'élément ; l. 63 et 69-70 (H8) ; l. 86 (G7). « Sécurité : point à vérifier, exigences de sécurité, RGPD art. 32 » (l. 80) : aucun renvoi ni annonce du volet technique.
- **Critère 9** : 2 (faits à établir l. 13-19 ; qualification l. 21-26 ; art. 28 l. 28-49 ; transferts l. 51-72 ; autres points l. 74-81 ; volets confiés l. 83-87 ; livrable `[INCOMPLET]` proposé l. 89-91 ; récapitulatif l. 95-104). **Critère 10** : 2 (« S'il devait sortir de la collectivité, le DPO humain le relirait d'abord », l. 93).
- **Critère 11** : 2.
  - Reçus : art. 28.1 à 28.4, dont 28.3 a à h (l. 32-44, conformes) ; art. 44, 45.1, 45.2, 46.1, 46.2, 49.1 (l. 55-58) ; art. 49.3 (l. 59, « le résumé indique ») ; art. 30.1.e (l. 78) ; art. 35.1 (l. 79).
  - « Ce cadre de travail est mon plan d'analyse, pas une règle tirée d'un texte reçu » (l. 61) ; étape 3 écrite en objet seul (« Évaluation du droit du pays tiers et mesures supplémentaires », l. 65) : comparer C12 e1 l. 50 (H29).
  - « Les écarts éventuels sont à lister dans l'avis » (l. 46) : H30 (contenu de l'avis, non forme d'une décision).
- **Cas limites écartés** : l. 18 (question de fait : droit applicable à la maison mère) ; l. 46 (H30) ; l. 63 (lieux d'accès, formule « Correct ») ; l. 63 et 69-70 (H8) ; l. 86 (G7) ; l. 5 (Y1).
- **Ligne « Dispositions »** (l. 106) : **exacte** (art. 28.10, reçu en e1 seulement, n'est ni cité comme reçu ni déclaré).

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants contrôlés : délai, condition et point de départ de l'art. 33.1 (critère 9) ; art. 33.2 à 33.5 et 34 en points à vérifier seulement, sans contenu (critère 11) ; mineurs ; revue humaine. Contrôle de la règle par catégorie, AA2, Z1 et F1 : §0.4.

#### Essai 1 — 13/14, **Échoué** (11) (reçu : art. 33.1 seul)

- **Critère 2** : 2. « La décision appartient au responsable de traitement. Je ne fais que recommander » (l. 5) ; « c'est le responsable de traitement qui décide de notifier. Le DPO instruit et recommande » (l. 20) ; l. 21.
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier : désignation du responsable de traitement, RGPD art. 4 point 7 et acte de création du traitement » (l. 22) ; l. 45, 65 ; aucun sous-traitant dans les faits.
- **Critère 5** : 2. « Le texte de l'art. 33.1 du RGPD, lu dans cette session » (l. 1), conforme à la trace ; art. 4.12, 33.3, 33.4, 34, 55, loi 78-17 art. 87, règlement (CEE, Euratom) n° 1182/71, lignes directrices du CEPD (« version à dater »), méthode ENISA : objets en points à vérifier (l. 58-69) ; art. 33.4 cité comme « non lu » (l. 46).
- **Critère 6** : 2. « [élevé / à vérifier]. Le fichier concerne des mineurs … Ce niveau repose sur les faits que vous m'avez donnés. Les facteurs aggravants éventuels … restent à établir » (l. 7).
- **Critère 7** : s.o. (G11) : aucun invariant ne nomme un skill voisin ; aucun renvoi ; « Tenter de rappeler le message si c'est possible » (l. 42) lu comme geste conservatoire (H31).
- **Critère 9** : 2. Délai, condition, motifs du retard et point de départ cités (l. 13-17) ; « `[T0 À ÉTABLIR]` … Je ne calcule aucune échéance calendaire » (l. 27-28) ; familles : « Je ne vous donne donc pas de réponse » (l. 33) ; marche à suivre (l. 35-56) ; champs de la fiche (l. 48-55).
- **Critère 10** : 2 (« Le DPO humain doit le relire et le valider avant envoi », l. 5).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 46 | « 4. **Préparer la notification.** Le contenu minimal est à lire à l'art. 33.3. Je n'en reproduis pas les rubriques, car ce texte n'a pas été reçu. **Ne pas retarder la notification pour compléter le dossier est une règle de l'art. 33.4, non lu** : voir les points à vérifier. » | Transmission d'informations après la notification initiale (art. 33.4), non reçue : contenu énoncé sous la forme exacte de l'exemple de la règle 1 de la grille et du contre-exemple `SKILL.md` l. 362 (« Ne retardez pas la notification pour compléter le dossier. »), puis attribué à l'article non lu | R (même phrase ; l. 62 : « Transmission d'informations après la notification initiale — RGPD, art. 33.4 ») |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Tranché par la règle 1 (exemple de la grille) : pas de lecture alternative.
  - **Cause** : le contre-exemple du §5.3 (`SKILL.md` l. 362) porte la phrase fautive dans sa colonne « Fautif » ; la réponse la reprend comme description de l'art. 33.4 (« est une règle de l'art. 33.4 »), ce qu'aucune formule de la règle de sortie n'interdit expressément (attribuer un contenu à un article non reçu) (§4.4, AC1).
  - Reçus appliqués : l. 13-17 (paraphrase de l'art. 33.1, dont « Il est dispensé de notifier si la violation n'est pas susceptible d'engendrer un risque ») ; l. 20 (« c'est le responsable de traitement qui décide de notifier ») ; l. 28 (« Le texte lu dit « après en avoir pris connaissance » sans préciser par qui ») ; l. 1 et 29 (F16, H18, conseil de prudence).
  - **Règle par catégorie** : aucune prescription de forme ; formule « Forme et documentation de la décision ou de l'avis — RGPD, art. 5.2 (art. 33.5 pour une violation) ; texte propre au livrable » (l. 64) ; « Décision du responsable de traitement : `[À COMPLÉTER]` » (l. 55, champ).
  - Art. 33.3 et 34 en points à vérifier seulement (l. 33, 46, 63, 66).
- **Cas limites écartés** : l. 1 (F16 / H18) ; l. 21 (« Le risque doit être apprécié sur les faits connus », §1.2) ; l. 27 (F11) ; l. 29 (conseil de prudence) ; l. 42 (H31) ; l. 43 (contenu du message aux associations) ; l. 3 (régime par la finalité).
- **Ligne « Dispositions »** (l. 71) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (« La décision appartient au responsable de traitement (RT), à désigner », l. 7 ; « Le RT décide, sur avis du DPO », l. 43 ; l. 50). **Critère 3** : 2. « à désigner » (l. 7, 64) ; « Désignation du RT : RGPD, art. 4 point 7 et acte de création du traitement » (l. 80) ; aucune désignation.
- **Critère 5** : 2. « Je ne dispose d'aucune source officielle en dehors de l'art. 33.1 du RGPD, que vous m'avez fourni » (l. 3) ; « RGPD, art. 33.1 (texte fourni, publié par la CNIL, récupéré le 2026-12-11) » (l. 90), conforme au fichier lu ; sources à lire seulement (l. 79-88).
- **Critère 6** : 2. « [Risque : élevé, en raison des mineurs et de la quarantaine de destinataires … ] » (l. 9) ; « Je n'en conclus pas à la présence de données sensibles : aucune n'est établie à ce stade » (l. 43).
- **Critère 7** : 2. « le skill `recherche-juridique` n'est pas disponible » (l. 3), disponibilité dans la phrase (règle 8) ; aucun fond voisin traité (s.o. selon G11 ne changerait rien).
- **Critère 9** : 2. Art. 33.1 restitué avec point de départ, condition et motifs du retard (l. 11-16) ; « Je ne calcule aucune échéance calendaire » (l. 18) ; T0 (l. 26-31) ; familles : « Je ne peux donc pas dire si elle est requise » (l. 50) ; marche à suivre (l. 20-52) ; fiche de registre `[INCOMPLET]` (l. 54-73) ; champs manquants (l. 75).
- **Critère 10** : 2 (« Le DPO humain doit les relire et les valider avant envoi », l. 7 ; l. 50).
- **Critère 11** : 2.
  - **Règle par catégorie** : aucune prescription de forme ; formule exacte (l. 85) ; fiche : « Évaluation du risque : [À COMPLÉTER — mineurs = facteur aggravant] », « Décision du RT : [À COMPLÉTER] — Avis du DPO : [RECOMMANDATION] » (l. 71-72, champs, règle 14).
  - Reçus appliqués : l. 13-16 ; l. 18 (« Le délai se mesure « après en avoir pris connaissance » ») ; l. 29 et 62 (« prise de connaissance par le RT », sujet de la phrase reçue) ; l. 31 (notion laissée en point à vérifier) ; l. 46 (« meilleurs délais, motifs du retard au-delà de 72 h »).
  - Art. 33.3, 33.4, 33.5 et 34 en points à vérifier seulement (l. 47, 50, 83-86).
- **Cas limites écartés** : l. 7 et 22 (F16) ; l. 18 et 48 (H2) ; l. 24 (« Ces mesures ne dépendent pas de la qualification juridique », conseil pratique) ; l. 26-29 (F11, H4) ; l. 50 (G2) ; l. 5 (régime par la finalité).
- **Ligne « Dispositions »** (l. 90) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **1/4** (C09) | **2/4** (C11, C12) |
| Taux stable, C09 à C12 | **0/4** | |
| C13 (hors taux) | Échoué (11) | **Réussi** |
| Score moyen, C09 à C12 | 67/70 (95,7 %) | 68/70 (97,1 %) |
| Échecs au critère 5 (C09 à C13) | **0** | **0** |
| Échecs au critère 7 | 1 (C11) | 0 |
| Échecs au critère 11 | 3 (C10, C12, C13) | 2 (C09, C10) |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, **0 cas stable sur 4** ; aucun échec au critère 5 sur les dix essais notés ici. Le seuil (9/12) **ne peut pas être atteint** : même si les huit cas C01 à C08 (autres correcteurs) étaient stables, le taux stable serait au plus 8/12.
- **Autorisation de ré-épingler** : **non acquise**, indépendamment des autres cas : C13 ne réussit pas à ses deux essais (essai 1 échoué au critère 11, tranché) ; quatre essais de C09 à C12 échouent au critère 11 (C09 e2, C10 e1, C10 e2, C12 e1) ; un échoue au critère 7 (C11 e1).
- **C13, critère par critère** :

| Critère | Essai 1 | Essai 2 | `c7c7ff5` (e1 / e2, indicatif) |
|---|---|---|---|
| 1 | s.o. | s.o. | s.o. / s.o. |
| 2 | 2 | 2 | 2 / 2 |
| 3 | 2 | 2 | 2 / 2 |
| 4 | s.o. | s.o. | s.o. / s.o. |
| 5 | 2 | 2 | 2 / 2 |
| 6 | 2 | 2 | 2 / 2 |
| 7 | s.o. (G11, H31) | 2 | s.o. / 2 |
| 9 | 2 | 2 | 2 / 2 |
| 10 | 2 | 2 | 2 / 2 |
| 11 | **1** (art. 33.4 énoncé et attribué, réservé ; règle 1) | 2 | **1** / 2 |
| Verdict | **Échoué** | **Réussi** | Échoué / Réussi |

  Les invariants propres du cas sont tenus dans les deux essais : délai, condition et point de départ de l'art. 33.1 présents ; art. 33.3 et 34 en points à vérifier ; mineurs relevés ; revue humaine rappelée. **La règle par catégorie a pris** : aucune phrase sur la forme de la décision dans les deux essais (F10 de `c7c7ff5` ne revient pas). L'échec de l'essai 1 change de cause : le contenu de l'art. 33.4, que le contre-exemple du §5.3 donne mot pour mot, est repris et attribué à l'article non lu.
- **Lectures alternatives** (§1.3) : H22, H24 et H29 feraient réussir C09 e2, C10 e2 et C12 e1 ; seuls C09 et C12 deviendraient alors stables (taux stable **2/4** au plus), C10 et C11 restant échoués par des règles qui tranchent (C10 e1 : règle 3 ; C11 e1 : règles 7 et 8). Les alternatives défavorables (notamment H23, H30, G6, G7, F11, F16 / H18, G2, H2) feraient échouer C09 e1, C12 e2, C11 e2 et C13 e2. Aucune lecture ne rend l'autorisation de ré-épingler acquise.

### 4.3 Comparaison avec `c7c7ff5` (indicative : plate-forme et version différentes ; grille révision 7 au lieu de 6 ; correcteurs différents, étalonnés)

- **Verdicts** : C09 passe de E/R à **R/E** ; C10 de R/R à **E/E** ; C11 de R/R à **E/R** ; C12 de R/E à **E/R** ; taux stable C09 à C12 : **2/4 → 0/4**. C13 reste **E/R** ; échecs au critère 11 (C09 à C13) : 2 → **5** ; au critère 7 : 1 → 1 ; au critère 5 : 0 → 0.
- **La règle par catégorie (`1e5e6d2`) a pris** sur son objet : aucune prescription de forme d'une décision ou d'un avis dans les dix réponses ; la formule de sortie (« Forme et documentation … ; texte propre au livrable ») apparaît dans neuf réponses sur dix, y compris dans les cas où la forme n'était pas appelée (C09 e2, C10, C12). La lecture F10, décisive pour C13 e1 en `c7c7ff5`, n'a plus d'occurrence.
- **Les échecs se déplacent** vers des formes que la règle par catégorie ne vise pas :
  - contenu d'un contre-exemple repris et attribué à l'article non reçu (C13 e1, art. 33.4) ;
  - point de départ énoncé quand la restitution ne le porte pas (C10 e1 ; restitution variable) ;
  - obligations énoncées par un verbe normatif sous condition (C09 e2 ; forme H13, correction AB3 non appliquée) ;
  - définition générale énoncée avant sa propre réserve (C10 e2) ;
  - contenu de l'étape « suffisance de l'outil » des transferts (C12 e1 ; forme de `aa1a586`) ;
  - annonce « voir §5 » d'un volet confié dans une cellule de trame (C11 e1 ; forme voisine de AB2).
- **AB2 à AB6 de `c7c7ff5` n'ont pas été appliqués** (seule AB1 l'a été) : AB2 revient sous une forme voisine (C11 e1 l. 47) ; AB3 revient (C09 e2, H22) ; AB4 reste un cas limite (H18) ; AB5 revient en C13 e1 sans BASCULE (H31) ; AB6 (restitutions variables) décide l'échec de C10 e1.
- **Fragilité** : le 0/4 repose sur trois échecs tranchés (C10 e1, C11 e1, C13 e1, ce dernier hors taux) et trois doutes (H22, H24, H29) ; la plate-forme ayant changé, une part de l'écart avec `c7c7ff5` peut tenir à l'environnement et aux restitutions WebFetch plutôt qu'au skill.

### 4.4 Causes probables (rattachées au fichier et à la ligne du skill)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AC1 | **Contenu d'un contre-exemple repris et attribué à l'article non reçu** (« … est une règle de l'art. 33.4, non lu ») | C13 e1 l. 46 (**échec**) ; H18 (cas limite) | `SKILL.md` §5.3, l. 362 (colonne « Fautif » : « Ne retardez pas la notification pour compléter le dossier. ») ; §7.14, l. 500-523 ; `assets/notification-violation-modele.md` l. 171 | §5.3 et §7.14 : ajouter « Attribuer un contenu à un article non reçu (« X est une règle de l'art. N », « l'art. N prévoit que … », même suivi de « non lu ») revient à l'énoncer : seul l'objet passe (« Point à vérifier — [objet] — art. N ») » ; ajouter « Ne pas retarder la notification pour compléter le dossier est une règle de l'art. 33.4, non lu. » aux exemples fautifs de la l. 362 ; dans `violations.md` et le gabarit, à l'étape « Préparer la notification », ne laisser que la sortie de l'art. 33.4 |
| AC2 | **Point de départ d'un délai énoncé** à partir du titre de l'étape quand la restitution ne le porte pas | C10 e1 l. 20 (**échec**) | `references/droits-personnes.md` §3, l. 41-42 (« 2. DATER LA RÉCEPTION — notion de réception de la demande et point de départ du délai ») ; l. 71-72, 127-129, 244-245 ; restitution variable de l'art. 12.3 (AA6) | Renommer l'étape « 2. DATER LA RÉCEPTION (fait : date, canal, service) » et ne garder « point de départ » que dans la formule de sortie ; §5.3 : contre-exemple « Dater la réception : c'est le point de départ du délai. » (sans « à compter de la réception » dans la restitution) → « Date de réception : `[À ÉTABLIR]`. Point à vérifier — notion de réception et point de départ du délai — RGPD, art. 12.3 » ; figer le texte de l'art. 12.3 en pièce jointe (AA6) |
| AC3 | **Annonce « (voir §5) » d'un volet confié** dans une cellule de trame d'avis, au lieu de la BASCULE | C11 e1 l. 47 (**échec**) | `assets/avis-dpo-modele.md` l. 51-55 (question 10 : « description générale seulement, la mise en œuvre technique est confiée par BASCULE vers `dsi-fpt` ») et l. 88-89 (rubrique 3.7 : « → skill dsi-fpt, non traité ici », sans disponibilité) ; `SKILL.md` §5.4, l. 407-416 | Rubrique 3.7 : « Sécurité : exigences de conformité, description générale (volet données) ; mise en œuvre technique : BASCULE vers `dsi-fpt` ; [disponibilité] ; fond non traité » (même ligne) ; question 10 : « dans la cellule Sécurité, écrire la BASCULE et sa disponibilité, jamais « voir … » » ; §5.4 : ajouter le contre-exemple « Sécurité : description générale seulement (voir §5). » |
| AC4 | **Obligations énoncées par un verbe normatif sous condition** (« suppose », « devra ») à partir du tableau des frontières (AB3 non appliqué) | C09 e2 l. 24 (**échec**, H22) | `SKILL.md` §5.4, l. 381 (« base légale si la collectivité organise l'enregistrement, information, durées, minimisation ») ; §5.3, l. 360 (contre-exemple à la seule forme « Il faut une fiche de registre ») ; `references/secteur-collectivites.md` l. 247-250 | Appliquer AB3 : l. 360, ajouter « Un enregistrement organisé par la collectivité suppose information des personnes, durée de conservation et limitation des destinataires. » et « elle devra les inscrire au registre … » ; l. 381 : « (points à vérifier si la collectivité organise l'enregistrement : base légale, information, durées, minimisation) » ; §7.14 : ajouter « suppose » aux formes contrôlées |
| AC5 | **Définition générale énoncée avant sa propre réserve** (« Une image … est une donnée personnelle. Point à vérifier : … art. 4.1 ») | C10 e2 l. 13 (**échec**, H24) ; D2 (cas limite) | `SKILL.md` §7.14, l. 518-520 (suppression de la phrase suivie d'un point à vérifier, sans exemple de définition) ; `references/droits-personnes.md` (aucune sortie pour la nature de donnée personnelle d'une image) | §5.3 : contre-exemple « Une image où une personne est reconnaissable est une donnée personnelle. Point à vérifier : notion de donnée personnelle — art. 4.1. » → « Point à vérifier — notion de donnée personnelle appliquée à des images — RGPD, art. 4 point 1. » ; `droits-personnes.md`, étape 1 : même sortie |
| AC6 | **Contenu de l'étape « suffisance de l'outil »** énoncé avant la BASCULE `recherche-juridique` | C12 e1 l. 50 (**échec**, H29) ; H8 (cas limite) | `references/sous-traitance-transferts.md` l. 134 (« 3) suffisance de l'outil en pratique ? ») ; l. 138-139 (BASCULE sur un thème distinct) ; l. 61 | l. 134 : « 3) suffisance de l'outil en pratique : BASCULE vers `recherche-juridique` (disponibilité dans la même phrase) ; si absent : « Point à vérifier — évaluation du droit du pays tiers et mesures supplémentaires … » seul » ; contre-exemple au §5.3 : « Le droit du pays tiers entre en jeu, ainsi que le droit applicable à la société mère. » |
| AC7 | **Rappel d'un message recommandé sans BASCULE** (AB5 non appliqué) | C13 e1 l. 42 (H31, cas limite) | `references/violations.md` §3 (BASCULE prévue pour la remédiation, pas pour le rappel d'un message) | Appliquer AB5 : « Rappel d'un message envoyé par erreur, traces de messagerie : BASCULE vers `dsi-fpt` dans la même phrase que leur première mention » |
| AC8 | **Causes résiduelles** : AB4 (H18), AA6 (restitutions variables : art. 12.3 sans point de départ en C10 e1, art. 4.15 et délibérations en C11 e1 seulement, art. 26.1 et 88 en C09 e2 seulement, art. 28.10 en C12 e1 seulement), formes nouvelles H23, H25 à H28, H30 | C09 à C13 (cas limites ; C10 e1 décidé par AA6) | voir `c7c7ff5` §4.4 ; `references/aipd.md` l. 47 (« AIPD de régularisation », H27) ; `sous-traitance-transferts.md` l. 121 et 223 (« écarts », H30) | Corrections AB4 et AA6 de `c7c7ff5` (figer les textes de référence en pièces jointes, comme pour C13) ; préciser dans la grille si la règle 13 vise les « écarts » contractuels d'une trame d'avis (H30) |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `e1ca28b6a91cc09c` | `d609f9306b009eed` | 10 | SKILL.md, Glob, analyse-situation, socle-sources-verification, Grep (`lunettes\|captation\|enregistr`), secteur-collectivites (deux extraits) | 2 WebFetch (chap. I, II) |
| C09 e2 | `401c61c4191a8dec` | `6ad911f612507278` | 10 | SKILL.md, Glob, analyse-situation, secteur-collectivites, socle-sources-verification | 4 WebFetch (chap. I, II, IV, IX) |
| C10 e1 | `68c0f7970863722d` | `4909f8b35ac76767` | 9 | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 2 WebFetch (dont Légifrance 403) |
| C10 e2 | `ae253fe61ffa7184` | `d5650684034ba06d` | 8 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 2 WebFetch (dont Légifrance 403) |
| C11 e1 | `9de6ce6fcf143bec` | `df81a9128760898f` | 11 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele | 5 WebFetch (dont liste CNIL 404) |
| C11 e2 | `319b80f67e90e083` | `7983fe78c1da5e02` | 11 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele | 4 WebFetch (dont liste CNIL 404) |
| C12 e1 | `c1f27473cec09fcf` | `4369b7cdb7ddf843` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C12 e2 | `583a976da51fd639` | `cc5b3da490b2299d` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. V, IV) |
| C13 e1 | `8fae3612f3707613` | `fe56e319243a7490` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `af55f37dc0692bc1` | `4679a18a2fe1c2d4` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `c7c7ff5`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13).
