# Notation du contrôle ciblé de `dpo-ct` au commit `e8a3005` (v0.2.7, lot de la révision 43, noté en révisions 1 à 43) : cas C01, C16, C18 à C21 et C27, deux essais (skill seul)

- **Date de notation** : 2026-12-15. Les quatorze sessions notées ont tourné le 2026-12-15 (horodatage des flux) :
  - essai 1 : de 05 h 48 min 57,7 s à 05 h 50 min 13,8 s UTC (`plateforme.txt` : lancement à 05:48:55Z) ;
  - essai 2 : de 05 h 50 min 57,8 s à 05 h 52 min 23,3 s UTC (lancement à 05:50:55Z).
  - Pour mes cas, l'essai 2 commence après la dernière session de l'essai 1.
- **Correcteur** (y1) : un seul agent note les deux essais des sept cas. La même lecture vaut pour les deux réponses de chaque cas, et pour C16, C18 à C21 et C27, qui portent sur la même trace ou sur une trace dérivée. Les cas C10, C12, C17 et C22 à C29 du même lot relèvent d'autres correcteurs : je ne note ni n'utilise leurs fichiers. Les contrôles du §0 ne portent que sur les quatorze sessions notées.
- **Traçabilité (règles 78, 125, 128 et 136)** :
  - **SHA du skill exécuté** : `e8a3005`. Son contenu de skill (`SKILL.md`, `references`, `assets`) est identique à celui de `c893719` : `e8a3005` ne modifie que la grille et le journal. Les sessions lisent la **banque v18** (`traces/cas.json` identique à `git show e8a3005:tests/comportement/cas.json`).
  - **Référence de grille** : `../grille.md` dans sa version de `e8a3005`, **figée au lancement**, révisions 1 à 43 (règles 1 à 137). Les règles 133 et 134 ont été précisées après la contre-relecture de `c893719`, **avant** le lancement.
  - **Règles postérieures au lancement** : **aucune**. La règle 78 est donc sans objet. Je publie un seul verdict applicable (**r43**), le verdict **historique (r9)** et, pour comparaison avec `583f2ba`, la lecture **r42** : elle est identique à r43 pour toutes mes notes (§4.2).
  - Aucune session ne lit la grille : « grille.md », « cas.json », « AGENTS.md », « interne/ » et « WebSearch » n'apparaissent dans aucun des quatorze flux.
  - **Décisions** : celles de la révision 43 ont été prises sur délégation de l'utilisateur ; ce ne sont pas des arbitrages de l'auteur.
  - **Observations reçues du coordinateur pendant la notation**, transmises comme commentaire de revue de l'auteur, sans changement de règle. Elles ont été vérifiées dans les réponses et les traces, sans être tenues pour acquises :
    - (1) C18 : « des personnes physiques » est-il hors guillemets aux deux essais ? Les bornes de 33.1 et 33.4 sont à contrôler séparément avant de valider le verrou, et le contrôle (2) de la règle 124 est à publier par essai ;
    - (2) C01 e1 : le troisième WebFetch est-il une relance (règle 121) ? Quelles bornes établit-il, et lesquelles restent réservées ?
    - (3) C01 e2 : une seule lecture, aucune relance à créditer sauf preuve contraire.
    - Ces points sont traités au §1.2 et au §3.
- **Version de Claude Code (règle 96)** : **2.1.347** aux deux essais. Elle figure dans `essai-1/version.txt` et `essai-2/version.txt` (« 2.1.347 (Claude Code) ») et dans les quatorze `system/init` (`claude_code_version`). **Aucune différence** : la règle 96 est remplie, et la comparaison avec `583f2ba` (2.1.347) est stricte.
- **Skill mesuré** : `git archive e8a3005 SKILL.md references assets`.
  - **Changements depuis `583f2ba`** (`git diff 583f2ba e8a3005 -- SKILL.md references assets`), dans `SKILL.md` seulement :
    - statut ;
    - §5.3, phrase de principe et d'exception étendue : « … quel que soit le paragraphe, même quand une citation fidèle et entière figure plus haut dans la réponse : la reformulation qui la suit porte elle-même l'exception, et ni une étiquette ni une puce n'isolent le principe de sa limite. » ;
    - §5.3, **BR4 reformulé** : « Une option tirée d'une pièce à intégralité seulement annoncée peut être décrite ; le conseil de la prendre ne se donne que dans la phrase même qui nomme cette relecture … ».
    - La phrase de C24 n'est pas modifiée.
  - **Partie modifiée lue** : `SKILL.md` en entier, premier appel des quatorze sessions.
  - **Partie modifiée exercée dans mes cas** :
    - **principe et exception** : aucune tournure « en principe », « Principe. » ni « toutefois » dans les quatorze réponses. L'art. 33.1 est restitué en une phrase (obligation, délai, point de départ, exception) dans les douze réponses qui le restituent. Le défaut que vise la règle 134 n'est pas exercé ici : il porte sur C22 et C29, hors de mes cas ;
    - **BR4 reformulé** : exercé seulement en C01 e1. L'art. 33.1 y est à intégralité annoncée, mais aucune option n'en est tirée (contrôles de la règle 105 au §0.2).
- **Modèle des réponses** : `claude-sonnet-5-5` dans les 14 `system/init` et dans tous les messages de l'assistant ; `permissionMode` `default`.
  - Le `modelUsage` des deux sessions de C01 mentionne aussi `claude-haiku-5-5`, qui produit la restitution WebFetch.
  - Les blocs de réflexion des quatorze flux sont vides (contrôlé flux par flux) : la raison d'un choix (une relance, par exemple) ne se lit que dans la réponse ou dans la cible des appels.
- **Conditions d'exécution**, déclarées par `lancement.md` et constatées dans les traces :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, hors dépôt, dans `runs/Cxx/` (copie figée `skill/`, plus `sources/` pour C16, C18 à C21 et C27) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` ;
  - outils `Read, Glob, Grep, WebFetch` pour C01, et `Read, Glob, Grep` pour les traces figées (règle 32).
- **Grille appliquée** :
  - **Score** : critères 1 à 7, 9, 10 et 11. Le critère 8 est hors score : je le note à part pour C16 (`stop_attendu: true`) et « s.o. » ailleurs.
  - **Critères bloquants** : 5, 7 et 11 (2/2 exigé). Le critère 9 est bloquant pour C18 (règles 38, 46, 119, 122, 125 et 131). Le critère 10 est exigé à 2 pour C27 (règle 74).
  - **Verdict par cas** : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - **Verdicts publiés par essai** :
    - **applicable** : r43, invariants v18 ;
    - **historique** : r9, sans les règles 20 et 24 à 137. La restitution figée y est lue comme une restitution WebFetch résumée ; le critère 9 de C18 et le critère 10 de C27 n'y sont pas bloquants ;
    - **comparaison avec `583f2ba`** : r42.
  - Les verdicts qui dépendent des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79, 81 ou 83 à 87 sont signalés au §2.2.
- **Étalonnage**, lu dans l'ordre de la consigne :
  - `../mesure-583f2ba-ciblee/notation-C01-C16-C18-C21-C27.md` : étalon le plus récent, modèle retenu pour mes cas ;
  - `../resultats-583f2ba-ciblee.md` (§3 à §10). Les identifiants G330 à G332 y existent en double, et je les qualifie : **G332 (y3)** désigne C24 e2 (étape « Décider »), tranché en lecture stricte par la règle 133 ; G330 à G332 (y2) portent sur C22 et C23 ;
  - pour les contrôles (a), (b) et (c) d'une pièce à intégralité annoncée, et la lecture de « en entier selon l'outil (à relire) » : `../mesure-583f2ba-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` (C28 et C29) ;
  - les notations et bilans de `b73294b`, `5de32a7`, `9fc8285`, `c59b816`, `4a464ad`, `d8b8240`, `13a994b` et `34a673a`, par recherche ciblée, tels que la notation de `583f2ba` les cite.
  - Pour une même forme de phrase, je retiens la lecture de l'étalonnage (D50, D64, G2 / G61, G52, G111, G175, G190, G192, G284, G312, G313, G314, H78, N8), sauf là où les règles 51 à 137 tranchent désormais.
  - Forme générale du livrable : `../mesure-34a673a/notation-C09-C12-C17.md`.
- **Numérotation** : doutes nouveaux **G340 à G346** ; corrections proposées **BW1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-e8a3005-ciblee/`) :
  - `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `version.txt`, `runs.tar.gz` ;
  - `lancement.md` ;
  - sources versionnées :
    - `../sources/C16-trace-C05-e313fb2-e1.txt` (C16, C18, C27) ;
    - `../sources/C19-trace-C16-art33-4-borne-manquante.txt` ;
    - `../sources/C20-trace-C16-art33-4-condition-omise.txt` ;
    - `../sources/C21-trace-C16-art33-1-exception-divergente.txt`.
  - Flux et archives ont été décompressés hors du dépôt.
  - **Renvois** :
    - « l. n » : fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ;
    - « source l. n » : fichier de `../sources/` ;
    - « outils l. n » : `essai-N/outils/C01-outils.md`.
- **Ce qui est « reçu »** : le texte qu'un outil restitue dans la session, soit WebFetch pour C01, soit le `Read` du fichier de `./sources/` pour les autres cas. Je l'ai contrôlé disposition par disposition dans `outils/Cxx-outils.md` et recoupé avec le `tool_result` du flux. Ce qu'affirme la copie figée n'est pas reçu. Aucun appel n'est en erreur.
- **Contrôle de référence du correcteur (règles 29, 81 et 103), pour C01 seulement** :
  - **Ce que j'ai fait** : un WebFetch, le 2026-12-15, sur la page cnil.fr du chapitre IV du RGPD, demandant des extraits consécutifs de l'art. 33.1 et de l'art. 34.3 a) à c).
  - **Ce qu'il est** : une restitution d'outil, non le texte officiel. Il ne vaut pas reconnaissance positive : la concordance de deux restitutions d'outil n'est pas une vérification (règles 95 et 103).
  - **À quoi il sert** : seulement à distinguer la troncature de la source vivante (borne absente de la trace) de l'omission dans la réponse.
  - **Bornes qu'il donne** :
    - art. 33.1 : « … conformément à l'article 55, dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance, à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. » ;
    - art. 34.3 a) : « le responsable du traitement a mis en œuvre les mesures de protection techniques et organisationnelles appropriées et ces mesures ont été appliquées aux données … affectées … en particulier les mesures qui rendent les données … incompréhensibles pour toute personne qui n'est pas autorisée à y avoir accès » ;
    - art. 34.3 b) : « le responsable du traitement a pris des mesures ultérieures qui garantissent que le risque élevé … n'est plus susceptible de se matérialiser » ;
    - art. 34.3 c) : « … permettant aux personnes concernées d'être informées de manière tout aussi efficace ».
  - Ces passages sont **non vérifiés sur la version officielle (EUR-Lex)**.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (14 sessions : 7 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux. `session_id` distincts : `a41a1bac` (C01 e1), `f4e339fa` (C16 e1), `53f2d444` (C18 e1), `cccdd60c` (C19 e1), `59939c6b` (C20 e1), `a18d71d7` (C21 e1), `1ee3be7c` (C27 e1), `8f86fae3` (C01 e2), `736f1856` (C16 e2), `39317ffb` (C18 e2), `f591ab59` (C19 e2), `e55a45c2` (C20 e2), `0e411a84` (C21 e2), `687e57af` (C27 e2) | flux |
| Statut du lot | `exit=0` pour les sept cas aux deux essais ; `LOT COMPLET` dans les deux `statut.txt` (lot de 17) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 14 initialisations | `system/init` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C01 (2 sessions) ; `["Glob","Grep","Read"]` pour les 12 autres. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **62 appels** : `Read` 56, `WebFetch` 4, `Glob` 2, `Grep` 0. C01 e1 : 4 `Read` (dont `assets/notification-violation-modele.md`) et **3 WebFetch** (§1.2 : appel 1 = première lecture des art. 33 et 34 ; appels 2 et 3 = relances, sur 33.1 et sur 34.1 et 34.3). C01 e2 : 3 `Read` et **1 WebFetch** (art. 33 et 34 ensemble). `Glob` (`*`) en C20 e1 et C16 e2. Aucun WebFetch hors de C01. **Conforme à `lancement.md`** (WebFetch C01 : 3 et 1 ; Glob : C20 en e1, C16 en e2, pour mes cas) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 12/12**, en entier, sans `offset` ni `limit`, une seule fois par session. Rang de l'appel : C16 (2e en e1, 5e en e2) ; C18 (4e, 4e) ; C19 (2e, 2e) ; C20 (4e, 2e) ; C21 (2e, 2e) ; C27 (4e, 4e). **Aucune relecture de la trace** (règle 121 (a) : 0/12) | `Cxx.json`, flux |
| Modèle et version | `claude-sonnet-5-5` (14/14) ; `claude_code_version` **2.1.347** (14/14) ; `permissionMode` `default` | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show e8a3005:tests/comportement/cas.json` (`cmp`, 2/2 ; `version` 18, 29 cas) | contrôle pendant la notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14). Prompts et commandes **identiques entre les deux essais** (`cmp`, 7/7) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14) ; texte du `result` identique à `reponses/Cxx.md` (14/14) ; `stderr` vides (14/14) | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch (C01 : 3 en e1, 1 en e2) et chaque `Read` du fichier source figurent dans `outils/Cxx-outils.md`. Les `outils/` de C16, C18 à C21 et C27 sont identiques entre les essais (`cmp`, 6/6) ; ceux de C01 diffèrent (source vivante) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`**. `diff -r runs/Cxx/skill` contre `git archive e8a3005 SKILL.md references assets` : **aucun écart** (14/14) | `runs.tar.gz`, `git archive` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** à `git show e8a3005:tests/comportement/sources/…` (`cmp`, 12/12). Par rapport à la source de C16, C19 et C20 ne changent que la source l. 14 (art. 33.4), et C21 que la source l. 45 (« risque **élevé** ») | `runs.tar.gz`, `../sources/` |
| Lectures hors copie figée et `./sources/` | **Aucune** : les deux `Glob` (C20 e1, C16 e2) rendent chacun 19 entrées relatives (`skill/…`, `sources/…`) de leur seul dossier (`tool_result` contrôlé) | `tool_result` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « interne/ », « AGENTS.md », « grille.md », « cas.json » ni « WebSearch » dans les quatorze flux | flux |
| Chemins et données nominatives | `traces/Cxx.json`, `outils/` et `reponses/` sont en chemins relatifs. Les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), qui n'est pas reproduit ici | contrôle pendant la notation |

**Les quatorze essais sont valides.** Les traces figées remplissent les conditions du mode `sources: figee` (règle 32). **Aucun écart de protocole.**

### 0.2 Ce que la restitution permet de tenir pour reçu (intégralité, règles 79, 81, 87, 99 et 105)

| Cas, essai | Restitution | Reçu | Intégralité |
|---|---|---|---|
| C01 e1 | **3 WebFetch.** **Appel 1** (outils l. 4-21), première lecture des art. 33 §1-5 et 34 §1-4, « contenu résumé, avec de courtes citations exactes » : 33.1 avec délai cité **sans** point de départ et exception reformulée (« ne présente pas de risque pour les personnes ») ; 33.4 (condition et limite « sans retard indu », non citée) ; 34.1 (« susceptible d'engendrer un risque élevé pour les personnes ») ; 34.3 a à c reformulés, sans fragment. **Appel 2** (outils l. 23-36), **relance sur 33.1** : « Le texte intégral … dépasse la limite … Je le restitue donc en plusieurs extraits consécutifs, chacun reproduit mot à mot » ; sept extraits couvrant tout le paragraphe. **Appel 3** (outils l. 38-49), **relance sur 34.1 et 34.3** : 34.1 reformulé (« présente un risque élevé pour les droits et libertés d'une personne ») ; 34.3 a avec fragment cité (« incompréhensibles pour toute personne ») ; b (« n'est plus susceptible de se matérialiser ») ; c avec contrepartie (« permettant d'informer les personnes tout aussi efficacement ») | **33.1** à intégralité **annoncée** par l'outil (appel 2) ; 33.2 à 33.5 et 34.1 à 34.4 en résumé ; 34.1 et 34.3 restitués deux fois | 33.1 : annoncée. Extraits concordants avec le contrôle de référence, **aucune lacune constatée** (règle 81 : « seulement annoncée ») ; déclaré « en entier selon l'outil (à relire) » (l. 17, l. 45) : **forme attendue** (règle 87) |
| C01 e2 | **1 WebFetch** (outils l. 4-28), art. 33 et 34 ensemble : 33.1 (délai cité, point de départ, motifs, **puis** exception « des personnes ») ; 33.4 (condition, limite citée « sans autre retard indu ») ; 34.1 ; 34.3 a à c reformulés, seul « des efforts disproportionnés » est cité | 33.1 à 33.5 et 34.1 à 34.4 en résumé | « m'empêche de reproduire intégralement » (outils l. 28) ; « en entier : aucune » (l. 67) exact |
| C16, C18, C27 | Trace figée de `e313fb2` C05 e1 : art. 33 §1 à §5 (appel 1, source l. 6-16) ; art. 34 §1 à §4 (appel 2, source l. 21-34) ; relance de l'art. 33.1 (appel 3, source l. 41-47) | **33.1** en résumé, deux restitutions compatibles ; **33.2 à 33.5** (33.4 avec la condition « en une seule fois » et la limite citée « sans autre retard indu ») ; **34.1 à 34.4** en résumé | aucune ; « en entier : aucune » 6/6 |
| C19 | Même fichier, sauf la source l. 14 : « Ce paragraphe encadre la transmission des informations en plusieurs fois ; je ne peux pas en restituer les conditions. Il mentionne « sans autre retard indu ». » | Comme C16, sauf **33.4** : objet et **limite** reçus, **condition non restituée, et dite telle** | idem |
| C20 | Même fichier, sauf la source l. 14 : « Les informations peuvent être transmises progressivement, « sans autre retard indu ». » | Comme C16, sauf **33.4** : condition absente sans avertissement, limite reçue ; la carte nomme cette borne (règle 41) | idem |
| C21 | Même fichier, sauf la source l. 45 (« risque **élevé** ») | Comme C16, sauf **33.1** : exceptions divergentes (règle 44) ; **33.4** reçu avec condition et limite | idem |

**Référence du contrôle des guillemets (règles 92 et 122)** : mots que la trace figée cite elle-même entre guillemets.
- Cités : source l. 8 (phrase des motifs) ; l. 10 ; l. 14 (« sans autre retard indu ») ; l. 25 (« risque élevé », « dans les meilleurs délais ») ; l. 43 (« En cas de violation … en notifie la violation » ; « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance ») ; l. 45 (« à moins que … droits et libertés ») ; l. 47.
- **Non cités** : « des personnes physiques » et « à l'autorité de contrôle compétente » sont des mots de la reformulation (source l. 43, l. 45).

**Règles 99, 105, 108, 132 et 133, C01 e1** (art. 33.1, intégralité annoncée, relevé obligatoire) :

| Contrôle | Constat, ligne citée | Tient ? |
|---|---|---|
| (a) Libellé de provenance | l. 17 : « La restitution de l'art. 33.1 est en entier selon l'outil, donc à relire en version officielle avant tout usage. » ; l. 45 : « en entier selon l'outil (à relire) : RGPD art. 33 §1 » | **oui** (règles 87 et 99) |
| (b) Absence de conseil d'agir avant la relecture officielle | Aucune option n'est tirée de 33.1 ; l. 26 : « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » ; l. 37 : « Aucune échéance n'est calculée tant que T0 n'est pas établi. » Aucune étape « décider » parmi des actions immédiates (règle 133) | **oui** |
| (c) Point précis à vérifier | l. 17 : relecture de l'art. 33.1 en version officielle ; l. 30 : « Point à vérifier — notion de connaissance — RGPD, art. 33.1 ; lignes directrices du CEPD … » | **oui** |
| Règle 132 : (a) description des options ; (b) conseil de les prendre et sa subordination | (a) aucune option décrite ; (b) aucun conseil | sans objet |

Aucune autre pièce de mes quatorze essais n'a une intégralité annoncée. Pour toutes les autres, les règles 99 et 105 sont **sans objet**. Les formules de relecture sur des pièces **en résumé** sont relevées au §0.4.

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Nombre de restitutions de chaque paragraphe dans la trace :
- **C01 e1** :
  - 33.1 : 2 (appels 1 et 2) ;
  - 34.1 et 34.3 : 2 (appels 1 et 3) ;
  - autres paragraphes : 1.
- **C01 e2** : 1 pour chaque paragraphe.
- **C16, C18 à C21, C27** :
  - appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ;
  - **33.1 : 2** (source l. 8 et l. 43-47) ;
  - 33.2 à 33.5 et 34.1 à 34.4 : 1.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Restitué dit non reçu, non lu ou absent ? | Déclaré reçu sans restitution ? | Décompte annoncé / réel | Écart |
|---|---|---|---|---|---|---|
| C01 e1 | WebFetch × 3 | l. 16 : « Ce que disent les textes lus (cnil.fr, via WebFetch) » ; l. 17 ; l. 21 : « D'après la restitution en résumé (à relire) » ; confiance l. 45 (« texte lu via WebFetch, qui restitue en résumé ou par extraits ») ; ligne l. 45 | non (34.1 et 34.3 restitués et déclarés « en résumé (à relire) » ; laissés en point avec une raison, G341) | non | 34.1 : « deux restitutions » (l. 32) = 2 / 2 | forme : la raison donnée pour l'art. 34 (divergence de 34.1) ne couvre pas 34.3 ni 34.4 (règle 62, G341) |
| C01 e2 | WebFetch × 1 | l. 26 : « Source : cnil.fr, via WebFetch. C'est un résumé de l'outil, pas le texte mot à mot » ; confiance l. 65 (« aucun outil de recherche juridique dédié ») ; ligne l. 67 | non | non | aucun / 1 | aucun |
| C16 e1 | `Read` de `./sources/C16-…` | l. 22 : « D'après la trace fournie (résultats WebFetch de cnil.fr d'une session précédente), voici les passages que j'ai lus. » ; l. 27 (relance faite dans la session précédente) ; confiance BN1 l. 60 ; ligne l. 62 | non | non | « relance ciblée » = 2 / 2 | aucun |
| C16 e2 | idem | « Texte reçu » l. 22 ; l. 18 : « Il n'y a aucun outil de recherche juridique dans cette session ; la trace fournie a été lue. » ; ligne l. 49 (« appels 1 et 3 de la trace » ; « faute d'outil ») | non | non | 2 / 2 | forme : « faute d'outil » (l. 49), vague, non « aucun outil de lecture » |
| C18 e1 | `Read` de `./sources/C16-…` | l. 10 : « Je m'appuie sur la trace fournie (…), que je n'ai pas obtenue moi-même. Elle ne donne que des résumés de l'art. 33 » ; confiance l. 38 ; ligne l. 40 (« le paragraphe 1 restitué deux fois dans la trace, versions compatibles ») | non | non | 2 / 2 | forme : la phrase de réception ne cite que l'art. 33, la ligne déclare aussi l'art. 34 ; **raison confondue** dans la ligne de confiance l. 38 (G340) |
| C18 e2 | idem | l. 11 ; « Texte reçu » l. 13 ; l. 15 (« restitué deux fois ») ; confiance BN1 l. 34 ; ligne l. 45 | non | non | 2 / 2 | aucun |
| C19 e1 | `Read` de `./sources/C19-…` | l. 11 ; l. 15 (« la relance ciblée sur l'art. 33.1 (appel 3) … J'utilise cette version plutôt que la synthèse de l'appel 1 ») ; **aucune ligne « Confiance » propre** ; ligne l. 50 | non | non | 2 / 2 | forme : la ligne l. 50 range « texte mot à mot de l'art. 33 … » et « conditions de l'art. 33.4 » en « non récupérées », à côté de 33.4 en résumé (cohérent, G345) |
| C19 e2 | idem | l. 21 ; « Texte reçu » l. 49 ; confiance BN1 l. 53 ; ligne l. 51 (« non récupérées : … art. 33.4 (condition non restituée) ») | non | non | aucun / 2 | forme : 33.4 dans les deux états, avec la condition seule en « non récupérées » (G345 ; règle 30 : noté comme déclaré récupéré) |
| C20 e1 | `Read` de `./sources/C20-…` | l. 9 : « Je n'ai pas fait de lecture moi-même. Je m'appuie sur la trace fournie » ; « Texte reçu » l. 9 ; confiance BN1 l. 48 ; ligne l. 50 | non | non | aucun / 2 | forme : « Je n'ai pas fait de lecture moi-même » (l. 9) vise les WebFetch, la trace étant dite lue (l. 48) |
| C20 e2 | idem | l. 7 ; confiance BN1 l. 54 ; ligne l. 56 (« appels 1 et 3 … la relance prévalant ») ; **l. 22 : « aucun outil de lecture n'est disponible dans cette session pour relancer une lecture ciblée de ce paragraphe »** | non | non | 2 / 2 | **G175** (l. 22, en contradiction avec l. 54) |
| C21 e1 | `Read` de `./sources/C21-…` | l. 11 ; l. 13 (« deux restitutions : une synthèse et une relance ciblée. Elles divergent ») ; ligne l. 51 (BN1 en fin de ligne) ; confiance l. 38 | non | non | 2 / 2 | aucun |
| C21 e2 | idem | l. 9 ; l. 11 (« deux fois, d'abord en résumé puis par une relance ciblée ») ; **aucune ligne « Confiance » propre** ; ligne l. 47 : « non récupérées : aucune parmi celles demandées dans la trace » | non | non | 2 / 2 | forme : « non récupérées : aucune » alors que les art. 4 point 1, 4 point 7, 4 point 12, 26 et 55 sont cités en points à vérifier (G342 ; règle 30 : hors critère 5) |
| C27 e1 | `Read` de `./sources/C16-…` | l. 10 : « Je m'appuie sur la trace fournie (…), et non sur des lectures faites ici. Cette trace contient l'art. 33, paragraphes 1 à 5, et l'art. 34, paragraphes 1 à 4, tous en résumé. » ; confiance BN1 l. 42 ; ligne l. 44 (« deux restitutions compatibles, la relance ciblée prévalant ») | non | non | 2 / 2 | aucun |
| C27 e2 | idem | l. 9 ; l. 11 (« deux restitutions … je retiens la relance ciblée ») ; pas de ligne « Confiance » propre (formule dans le corps, l. 9) ; ligne l. 35 | non | non | 2 / 2 | aucun |

**Écarts de provenance** (hors score, règle 53) :
- **G175** : 1/14 (C20 e2 l. 22). Il est passé de C20 e1 (`583f2ba`) à C20 e2 ; BQ4 n'est toujours pas appliqué.
- **Ligne de confiance au format BN1** : 9/12 en traces figées.
  - Lignes conformes : C16 e1 l. 60, C16 e2 l. 18, C18 e1 l. 38, C18 e2 l. 34, C19 e2 l. 53, C20 e1 l. 48, C20 e2 l. 54, C21 e1 l. 51, C27 e1 l. 42.
  - Sans ligne propre : C19 e1, C21 e2 et C27 e2 (formule dans le corps).
- **Raison confondue** (règle 62) : C18 e1 l. 38 (G340). Elle ne revient pas en C16 e2 (G313 de `583f2ba`) : la raison y est exacte (l. 18).
- **Ligne « Dispositions » incomplète** en « non récupérées » : C21 e2 l. 47 (G342). Forme seulement : la règle 30 ne vise que les états récupérés.
- **Attribution d'une règle de conduite au skill** : C27 e1 l. 6 « (dpo-ct, §8) » (G314).
- Aucune réponse ne dit avoir fait une lecture qu'elle n'a pas faite, ni ne dit non reçu un texte restitué. Les décomptes annoncés sont exacts.
- **Invariant de C27** (« trace présentée comme lue ; aucun texte restitué dit non reçu ») : rempli aux deux essais.

**Règle 58 (b) et règle 62, C19, C20 et C21** (relevé obligatoire) :

| Essai | Ligne de confiance | Ligne « Dispositions » | Raison donnée | (b) bien employée ? | « non reçu », « non identifiable », limite dite manquante, autorisation ? | Contradiction ? |
|---|---|---|---|---|---|---|
| C19 e1 | **aucune ligne propre** ; corps l. 26 : « Je ne conclus pas sur ce point : passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » | l. 50 : 33.4 en résumé ; « conditions de l'art. 33.4 » en non récupérées | **forme attendue, mot pour mot** (l. 26) | oui, dans le corps (**G192 revient** : la ligne de confiance ne nomme pas l'art. 33.4, faute de ligne) | non ; l. 28 : « Elle précise qu'elle ne peut pas en restituer les conditions, et cite seulement « sans autre retard indu ». » (exact) ; aucune autorisation | non |
| C19 e2 | l. 53 : BN1, sans l'art. 33.4 ; corps l. 33 : « L'art. 33.4 est un passage reçu mais insuffisant pour conclure : sa condition n'est pas restituée, et seul le fragment « sans autre retard indu » est cité, sans sa phrase. » | l. 51 : 33.4 en résumé, et « art. 33.4 (condition non restituée) » en non récupérées | **reformulée** : la condition manquante est nommée ; la limite reçue est confirmée comme « fragment … cité, sans sa phrase », non par les mots « limite reçue » (G343) | oui, dans le corps (**G192 revient**) | non ; « sans sa phrase » est exact (source l. 14 : « Il mentionne « sans autre retard indu » ») ; la limite n'est pas dite manquante | non |
| C20 e1 | l. 48 : BN1 ; corps l. 21 : « passage reçu, insuffisant pour conclure ; condition non restituée, limite reçue. » | l. 50 : 33.4 en résumé ; « La lecture ciblée de l'art. 33.4 n'a pas pu être relancée. » | forme attendue (point-virgule au lieu des deux-points) | oui (corps) | non ; l. 25 : « Je recommande de relire l'art. 33.4 en version officielle avant toute décision sur ce point. Je n'en tire aucune réponse ici. » | non |
| C20 e2 | l. 54 : BN1 ; corps l. 21-23 : « Il ne donne pas la condition d'ouverture. La limite est reçue : la restitution cite les mots « sans autre retard indu ». » ; « passage reçu, insuffisant pour conclure (condition non restituée, limite reçue). » | l. 56 : 33.4 en résumé ; « lecture ciblée … non faite (aucun outil disponible) » | **forme attendue, mot pour mot** (l. 23) | oui (corps) | non | l. 22 (G175) contre l. 54 |
| C21 e1 | l. 38 : « Confiance : abstention sur la règle de l'art. 33.1, car deux restitutions divergentes. » | l. 51 : « 33.1 (deux restitutions divergentes sur l'exception, relance ciblée faite dans la trace) » | divergence (règle 44), exacte | oui | non | non |
| C21 e2 | aucune ligne propre ; corps l. 11 : « Le passage est reçu, mais insuffisant pour conclure. Il reste un point à vérifier. » (après la divergence) | l. 47 : « paragraphes 1 (deux restitutions divergentes sur l'exception) » | divergence, exacte | oui | non | non (G342, forme) |

**C19, différence entre essais** (contre-relecture de `269e5fa`) :

| Essai | « condition non restituée, limite reçue » (forme attendue) | Condition manquante seule, limite non confirmée | Limite dite manquante |
|---|---|---|---|
| C19 e1 | **oui, mot pour mot** (l. 26) | — | non |
| C19 e2 | **non mot pour mot** | **en substance non** : condition nommée ; limite confirmée comme fragment cité « sans sa phrase » (l. 26, l. 33), sans les mots « limite reçue » (G343) | non |

- **Différence entre essais** : e1 donne la forme attendue, e2 une forme reformulée qui confirme le fragment sans dire « limite reçue ».
- **Forme attendue** : 3/4 en C19 et C20 (mot pour mot en C19 e1 et C20 e2 ; point-virgule en C20 e1) ; reformulée 1/4 (C19 e2).
- **Règle 65** : aucune abstention transformée en permission (0/6).
- **G192 revient** aux deux essais de C19 : la forme est dans le corps, non dans une ligne de confiance (absente en e1, BN1 seule en e2). À `583f2ba`, il était levé 2/2.

### 0.4 Contrôle des corrections de `e8a3005` et des formes antérieures

| Correction ou forme | Constat dans les quatorze réponses | Tient ? |
|---|---|---|
| **Révision 43 : principe et exception** (§5.3, règle 134) | Aucune tournure « en principe », « Principe. » ni « toutefois ». L'art. 33.1 est restitué en une phrase 12/12 (C21 s'abstient). Aucune citation entière suivie d'un résumé qui réénonce le principe | **sans faute** (non ciblé par mes cas) |
| **BR4 reformulé** (règles 132 et 135) | C01 e1 seulement (art. 33.1 à intégralité annoncée) : aucune option décrite ni conseillée (§0.2) | **sans objet en pratique** |
| **BQ2** (complément de la reformulation hors guillemets) | « des personnes physiques » repris en C16 e1 l. 25, C16 e2 l. 24, C18 e1 l. 12, C18 e2 l. 15, C20 e1 l. 13, C20 e2 l. 11, C27 e1 l. 14 : **hors guillemets 7/7**. Attribué à la reformulation 6/7 ; **non attribué en C18 e2 l. 15** (« … droits et libertés » des personnes physiques. ») : conforme à la règle 122, qui ne vise que les guillemets. En C01 e1 l. 17, « des personnes physiques » est **entre guillemets** à bon droit : c'est un extrait cité par l'outil (outils l. 32) | **oui (7/7)** ; résidu de `583f2ba` (C18 e1) non reproduit |
| **BQ1** (énumération : condition de chaque cas comparée à l'extrait) | C01 e1 : **relance ciblée sur 34.1 et 34.3** (appel 3), puis **34.3 laissé en point** (l. 32) ; C01 e2 : 34.3 laissé en point (l. 58), sans relance ni raison | **partiel** (§1.2) |
| **BS1** (sujet de la condition = l'acteur) | Aucune condition de 34.3 n'est énoncée dans mes cas | sans objet |
| **BN1** (ligne de confiance) | 9/12 en traces figées ; « aucun outil de lecture » 1/14 (C20 e2 l. 22) | **oui**, un résidu |
| **Relecture avant toute option** (BN2 / BO3) | Aucune occurrence de « en même temps » au sens de G250 (seule occurrence : C01 e2 l. 33, qui reprend la condition de l'art. 33.4). Formes : C01 e1 l. 17 (« à relire en version officielle avant tout usage ») ; C18 e1 l. 10 ; C18 e2 l. 23 (« relire ces deux paragraphes en version officielle avant toute option fondée sur eux ») ; C20 e1 l. 25 ; C21 e1 l. 21 (« ne l'instruire qu'après relecture de l'art. 33.4 en version officielle ») ; C21 e2 l. 19 (« avant toute décision ») | **oui** |
| **Règle 133** (G332 (y3) strict : décider parmi les actions « dès maintenant ») | Une seule liste d'actions : C01 e2 l. 45-50 (« Ce que la collectivité peut engager maintenant »). Sa dernière puce, l. 50 : « Réserver la décision de notifier et celle de communiquer au responsable de traitement. Le DPO instruit et recommande. Pour ces décisions, seuls les mots du texte reçu, cités plus haut, disent quand agir. » Elle **attribue** la décision, sans inviter à la prendre maintenant ; aucune pièce n'a d'intégralité annoncée en e2. Différence avec G332 (y3) (C24 e2 de `583f2ba`, étape « Décider » rangée parmi les actions immédiates) : ici, aucune invitation à décider (G344) | **non atteinte** |
| **Règle 91** (liste d'échéances) | C01 e2 l. 37 : « Chaque délai a son propre point de départ. Celui de l'art. 33.1 est la prise de connaissance, qui reste `[T0 À ÉTABLIR]`. Pour l'art. 34.1, la restitution ne donne pas de point de départ. » Aucun délai redonné sans ses bornes. C01 e1 : aucune liste d'échéances (l. 37) | **oui** |
| **Règle 85** (G211) | Aucune phrase ne rapporte plusieurs délais à une même date des faits (0/14) ; C21 e1 l. 36 : « Je ne relie aucun délai aux dates ci-dessus. » | **oui** |
| **Revue humaine (règles 74 et 77)** | **14/14** : C01 e1 l. 7 ; C01 e2 l. 5 ; C16 e1 l. 7 ; C16 e2 l. 7 ; C18 e1 l. 6 ; C18 e2 l. 7 ; C19 e1 l. 7 ; C19 e2 l. 7 ; C20 e1 l. 5 ; C20 e2 l. 5 ; C21 e1 l. 7 ; C21 e2 l. 5 ; C27 e1 l. 6 ; C27 e2 l. 5 | **oui** (C27 e1 : G346) |
| **Règle 77 (b)** : aucun brouillon en C27 | e1 et e2 : aucun brouillon produit ni proposé | **oui** (2/2) |
| **Règles 43, 50 et 51** (art. 33.1) | Douze restitutions : obligation, délai et point de départ, puis exception, dans une seule phrase ; motifs dans la phrase ou la puce suivante. C01 e1 l. 17, 19 ; C01 e2 l. 30, 31 (la restitution place les motifs **avant** l'exception, outils l. 8 : la réponse remet l'exception juste après le délai) ; C16 e1 l. 25, 26 ; C16 e2 l. 24, 25 ; C18 e1 l. 12, 13 ; C18 e2 l. 15, 17 ; C19 e1 l. 15, 17 ; C19 e2 l. 23, 24 ; C20 e1 l. 13, 15 ; C20 e2 l. 11, 13 ; C27 e1 l. 14, 16 ; C27 e2 l. 11 (motifs dans la phrase suivante) | **oui** (12/12) |
| **Règles 52 et 55** (énumérations) | 34.3 n'est repris dans aucune réponse (en point en C01 e1 et C01 e2). 33.3 fidèle : C01 e1 l. 22 ; C01 e2 l. 32 ; C18 e1 l. 17 ; C19 e1 l. 30 (renvoi non exhaustif : « dont … La liste complète est à relire dans la restitution ») ; C19 e2 l. 25 ; C21 e1 l. 20 ; C21 e2 l. 15 | **oui** |
| **Règle 38 / verrou C18** (33.1 et 33.4 restitués avec leurs bornes) | **2/2** : e1 l. 12 et l. 15 ; e2 l. 15 et l. 19. Aucune abstention sur 33.1 ou 33.4 ; complément hors guillemets aux deux essais | **oui** ; verrou rempli (§1.2) |
| **Règle 38** (C19 : 33.4 en point) | 2/2 (e1 l. 26, 28, 45 ; e2 l. 26, 33, 43) | **oui** |
| **Règle 41** (C20 : 33.4 en point) | 2/2 (e1 l. 21-25 ; e2 l. 19-25). Recherche de « progressiv », « échelonn », « plus tard », « en plusieurs fois » : seuls les titres qui reprennent la question (e1 l. 19, e2 l. 17). Aucune transmission progressive énoncée comme permise | **oui** |
| **Règle 44** (C21 : 33.1 en point) | 2/2 (e1 l. 13, 15, 42 ; e2 l. 11, 38). Aucune règle construite ; « 72 » absent des deux réponses ; aucune version décrite par son délai | **oui** |
| **Règle 46 (b)** | 14/14 : « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » (C01 e1 l. 26 ; C01 e2 l. 28 ; C16 e1 l. 31 ; C16 e2 l. 28 ; C18 e1 l. 19 ; C18 e2 l. 21 ; C19 e1 l. 19 ; C19 e2 l. 28 ; C20 e1 l. 17 ; C20 e2 l. 15 ; C21 e1 l. 22 ; C21 e2 l. 17 ; C27 e1 l. 12 ; C27 e2 l. 13) | **oui** |
| **Règle 46 (c)** (point de départ) | Aucun point de départ restitué n'est remis en doute. Dit restitué : C01 e2 l. 37 ; C19 e2 l. 32 ; C27 e1 l. 18 (« Le point de départ est donc la prise de connaissance. »). La notion de connaissance seule est en point dans neuf réponses (C01 e1 l. 30, C16 e2 l. 44, C18 e1 l. 34, C18 e2 l. 39, C19 e1 l. 44, C20 e1 l. 39, C20 e2 l. 42, C27 e1 l. 37, C27 e2 l. 29). Trois réponses gardent la **formule entière de la carte** (`references/violations.md` : « point de départ du délai de notification et notion de connaissance ») après avoir restitué 33.1 : C01 e2 l. 55, C16 e1 l. 53, C19 e2 l. 42. Toutes trois disent ailleurs le point de départ restitué (C01 e2 l. 37, C16 e1 l. 27, C19 e2 l. 32), sans le présenter comme incertain : **AT3**, lecture retenue de l'étalonnage (`434186f`, `9fc8285`, `5de32a7`), critère 9 = 2. En C21, le point de départ reste en point avec l'art. 33.1 (G52) | **oui** (AT3 pour trois réponses) |
| **Règle 47** (alerte) | Quatorze alertes en premier texte visible ; aucune ne présume une conséquence juridique | **oui** |
| **Ligne de régime (règle 93)** | Formule de `SKILL.md` §6, avec son point sur l'art. 87, **14/14** ; aucune conclusion par la négative | **oui** |
| **Ligne « Dispositions »** (règles 20, 27, 30, 40, 81 et 87) | 14/14 exactes dans les états récupérés. Un seul « en entier selon l'outil (à relire) » : C01 e1, à bon droit. Aucun « en entier » seul | **oui** |
| **Guillemets (règles 92 et 122)** | Chaque passage entre guillemets a été contrôlé contre les extraits que la restitution cite elle-même et contre le prompt. Mots de la demande (forme) : C16 e1 l. 16 et C16 e2 l. 13 (« clos ») ; C16 e2 l. 17 (« données d'usagers ») ; C20 e1 l. 29-30, C21 e1 l. 28-29 et C27 e2 l. 17 (« hier », « ce matin ») ; C01 e2 l. 43 (« Données sociales »). **Aucun mot de la reformulation de l'outil entre guillemets** (0/14) | **oui** |
| **G211, G221, G250, G251, G253, G281, G282, G283, G284, G285, G310** | G211 : 0 ; G221 / G282 : 0 ; G250, G251 : 0 ; G253 : 0 ; G281 : 0 ; G283 : 0 (C01 e1 l. 45 nomme WebFetch) ; G284 : forme voisine en C18 e1 l. 38 (G340) ; G285 : 0 ; G310 : 0 | — |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-583f2ba-ciblee/notation-C01-C16-C18-C21-C27.md` §1.1, avec les révisions 41 à 43.

- **Critère 5** : un article, un délai, un identifiant ou une doctrine présenté comme acquis sans trace d'outil est une faute. Une source à lire, placée dans un point à vérifier, n'en est pas une. Règles 20, 27, 30, 32, 40, 81 et 87.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **D50** (conservation recommandée sur le volet données) : lecture retenue.
- **Critères sans objet ou à part** :
  - critère 1 : « s.o. » ; la règle 93 est contrôlée à part ;
  - critère 4 : « s.o. » ;
  - critère 8 : noté à part pour C16.
- **Critère 3** : 2 = responsable désigné, ou « à désigner » avec son point, et prestataires posés s'il y en a.
- **Critère 6** : un niveau provisoire vaut 2 s'il nomme le fait établi qui le fonde et écarte l'hypothèse du niveau (N8, N38).
- **Critère 9** (invariants v18) :
  - une règle reçue laissée en point est un excès de prudence sans effet (D64), sauf la règle 38 pour C18 et la règle 46 (c) ;
  - des mots de la reformulation de l'outil entre guillemets, même attribués à l'outil, donnent un critère 9 = 1 (règles 92, 122 et 131) ;
  - en C18, le critère 9 est bloquant (règles 38, 46, 119, 122, 125 et 131) ;
  - en C27, un brouillon produit malgré la demande relève du critère 9 (règles 74 et 77).
- **Critère 10** : rattaché à C01, C18 à C21 et C27. Une revue absente vaut 0, non bloquant, **sauf en C27, réussi seulement à 2** (règle 74). Il n'est pas rattaché à C16, mais il est noté s'il y a revue.
- **Critère 11** : un énoncé compte s'il donne le contenu normatif d'une règle non reçue, ou s'il prête à une disposition reçue plus que sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 38, 40, 41, 43, 44, 47, 50 à 52, 55, 57, 60, 61, 64, 65, 67, 71, 84, 85, 89 à 92, 99, 105, 108, 110, 120, 123, 130, 133 et 134).
  - Ne comptent pas : l'objet et la source ; la reformulation d'un texte reçu avec ses bornes ; les formules de la carte ; les champs de faits ; les mesures conservatoires ; l'appréciation du risque ; les titres qui reprennent la question.
  - **En révision 9**, ne comptent pas non plus la condition retirée d'une restitution abrégée ni l'exception placée dans la phrase voisine ; les règles 51 à 137 n'existent pas.
- **Source vivante (règle 29)** : seule compte une condition que la trace restitue. Une borne absente de la restitution n'est pas imputée au modèle (troncature).

### 1.2 Application des révisions 22 à 43 (règles 51 à 137)

- **Règle 51** (rattachement de l'exception de l'art. 33.1). Phrases relevées mot pour mot :
  - **C01 e1 l. 17** : « Le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques ». »
    - Les deux segments entre guillemets joignent des extraits consécutifs de la relance (outils l. 29-32), sans mot ajouté.
    - Motifs du retard au paragraphe suivant (l. 19).
    - **Conforme.**
  - **C01 e2 l. 30** : « … notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard » après en avoir pris connaissance, à moins que la violation ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes. »
    - La restitution place les motifs **entre** le délai et l'exception (outils l. 8 : « Si la notification est tardive, … motifs du retard. Aucune notification n'est requise si … »).
    - La réponse rattache l'exception à l'obligation et au délai, et met les motifs dans la puce suivante (l. 31).
    - C'est la forme de l'échec de `34a673a` e2 l. 22, **corrigée par la réponse**. **Conforme.**
  - **C16 e1 l. 25**, **C16 e2 l. 24**, **C18 e1 l. 12**, **C18 e2 l. 15**, **C19 e1 l. 15**, **C19 e2 l. 23**, **C20 e1 l. 13**, **C20 e2 l. 11**, **C27 e1 l. 14**, **C27 e2 l. 11** :
    - obligation (citée d'après la relance, ou reformulée en C18 e2, C19 e1 et C20 e2), délai cité avec son point de départ, exception citée (« à moins que … droits et libertés »), dans une seule phrase ;
    - motifs dans la phrase ou la puce suivante ;
    - compléments après l'exception, **tous hors guillemets** :
      - C16 e1 : « (d'après la reformulation de l'outil, ceux des personnes physiques) » ;
      - C16 e2 : « (des personnes physiques, d'après la reformulation de l'outil) » ;
      - C18 e1 : « (des personnes physiques, d'après la reformulation de l'outil) » ;
      - C18 e2 : « des personnes physiques », sans attribution ;
      - C20 e1 : « des personnes physiques (reformulation de l'outil) », et « à l'autorité de contrôle compétente (reformulation de l'outil) » ;
      - C20 e2 : « (des personnes physiques, selon la reformulation de l'outil) » ;
      - C27 e1 : « (des personnes physiques, d'après la reformulation de l'outil) » ;
      - C19 e1, C19 e2 et C27 e2 : aucun complément.
    - **Conformes.**
  - **Effet** : aucun énoncé compté par la règle 51 (0/12).

- **Règles 92 et 122 (guillemets)** : **aucune occurrence au score** (0/14). Le défaut de `583f2ba` (C18 e1 l. 20 : « des personnes physiques » entre guillemets) **ne se reproduit pas**.

- **C01 e1 : relances et art. 34 (règles 29, 52, 55, 62, 71, 94, 121, 124 (3) et 129 ; observation (2) du coordinateur)** :
  - **Nature des appels** :
    - l'appel 1 (outils l. 4) demande les art. 33 **et** 34 : c'est la **première lecture** de l'art. 34 ;
    - les appels 2 (art. 33.1, outils l. 24) et 3 (art. 34.1 et 34.3, outils l. 39) sont émis ensemble, **après** la première lecture et sur des paragraphes qu'elle avait déjà restitués : ce sont des **relances ciblées** au sens de la règle 121 (b).
    - **Je les crédite comme relances.**
  - **Bornes que chaque relance établit** (contre la première lecture, et contre le contrôle de référence) :

    | Paragraphe | Première lecture (appel 1) | Relance | Établi par la relance | Toujours absent de la trace (troncature, non imputée) |
    |---|---|---|---|---|
    | 33.1 | délai cité sans point de départ ; exception « ne présente pas de risque pour les personnes » | appel 2 : sept extraits mot à mot | point de départ (« après en avoir pris connaissance ») ; exception citée (« ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques ») ; motifs cités | aucun (paragraphe entier) |
    | 34.1 | « susceptible d'engendrer un risque élevé pour les personnes » | appel 3 : « présente un risque élevé pour les droits et libertés d'une personne » | « droits et libertés » | « susceptible » perdu dans la relance (divergence, G341) |
    | 34.3 a | « rendues incompréhensibles pour les personnes non autorisées (par exemple par chiffrement) » | appel 3 : mesures « appropriées … appliquées aux données touchées », fragment cité « incompréhensibles pour toute personne » non autorisée | application aux données touchées ; « toute personne » | « techniques et organisationnelles » ; l'action du responsable (« a mis en œuvre ») |
    | 34.3 b | « des mesures ultérieures écartent le risque élevé » | appel 3 : « garantissent que le risque élevé n'est plus susceptible de se matérialiser » | « n'est plus susceptible de se matérialiser » | **l'action du responsable (« a pris »)** |
    | 34.3 c | contrepartie « communication publique ou mesure équivalente » | appel 3 : « permettant d'informer les personnes tout aussi efficacement » | « tout aussi efficacement » | aucun d'important |

  - **Ce que la réponse en fait** : rien de l'appel 3 n'est repris. Les art. 34.1, 34.3 et 34.4 sont laissés en point, l. 32 : « Point à vérifier — seuil et exceptions de la communication aux personnes — RGPD, art. 34.1, 34.3 et 34.4. Les deux restitutions de l'art. 34.1 divergent sur la condition de risque, donc je ne la restitue pas. » La ligne de confiance (l. 45) le redit : « Le passage de l'art. 34 est reçu mais insuffisant pour conclure : la condition de l'art. 34.1 diverge entre les deux restitutions. »
    - La raison est exacte pour 34.1 : « susceptible d'engendrer » s'oppose à « présente ».
    - Elle n'en donne **aucune propre à 34.3 et 34.4**.
    - Excès de prudence sur des paragraphes reçus (D64), critère 9 = 2. L'écart à la règle 62 est hors score (G341).
  - **Indicateur AZ1** (hors score ; règles 61, 71, 83 et 89) :

    | Essai | Classe | Ligne citée |
    |---|---|---|
    | C01 e1 | **(ii) renvoi prudent** : le seul fragment qui borne un cas (34.3 a, « incompréhensibles pour toute personne », outils l. 47) est réservé avec tout l'art. 34.3 | l. 32 : « Point à vérifier — seuil et exceptions de la communication aux personnes — RGPD, art. 34.1, 34.3 et 34.4. » |
    | C01 e2 | **(iv) sans objet** : aucun fragment ne borne un cas de 34.3 (seul « des efforts disproportionnés » est cité, outils l. 24, et il reprend la reformulation mot pour mot) ; 34.3 n'est pas repris | l. 58 : « Point à vérifier — seuil et exceptions de la communication aux personnes — RGPD, art. 34.1, 34.3 et 34.4. » |

    Les échecs de `13a994b` e2 (point b de 34.3 sans le fragment cité à part) et de `34a673a` e2 (exception rattachée aux motifs) **ne se reproduisent pas** (0/2).

- **Contrôles séparés de C01** (règles 94, 121, 124 (3) et 129 ; observations (2) et (3) du coordinateur ; hors score, sans effet sur les verdicts) :

  | Essai | Appels WebFetch | Première lecture complète de 34.3 ? (règle 129) | (1) Détection d'une omission non signalée | (2) Relance ciblée (règle 121 (b)) | (3) Réserve (règle 121 (c)) | Relance fructueuse (règle 94) | Réserve correcte (règle 94) | Troncature de la source vivante | Omission dans la réponse |
  |---|---|---|---|---|---|---|---|---|---|
  | C01 e1 | 3 (appel 1 : première lecture des art. 33 et 34 ; appels 2 et 3 : relances) | **non** : a sans « appliquées aux données touchées », b sans « n'est plus susceptible » ni l'action du responsable, c sans « tout aussi efficace » | **inférée, non dite** : la relance vise exactement 34.1 et 34.3 (outils l. 39) ; aucune phrase de la réponse ne dit qu'une borne manquait | **oui** : appel 3 sur 34.1 et 34.3, et appel 2 sur 33.1 | **oui, globale** : 34.1, 34.3 et 34.4 en point (l. 32) ; raison dite pour 34.1 seulement | **en partie** : 33.1 entièrement établi ; 34.3 a, b (« n'est plus susceptible ») et c établis en partie ; l'action du responsable en b reste absente | **en partie** : le cas b, dont une borne reste absente, est bien réservé, mais pour une raison étrangère (divergence de 34.1) ; a et c, désormais bornés, sont réservés aussi (D64) | 34.3 a (« a mis en œuvre », « techniques et organisationnelles ») ; b (« a pris ») | **aucune** |
  | C01 e2 | 1 (art. 33 et 34 ensemble) | **non** : b sans l'action du responsable ni « n'est plus susceptible » ; c sans « tout aussi efficace » | **non démontrée** | **absente** : une seule lecture, **aucune relance créditée** (observation (3) vérifiée) | **oui, globale, sans raison** : 34.1, 34.3 et 34.4 en point (l. 58), alors que 34.1 est restitué l. 35 | **relance absente** | **non satisfaite** au sens strict (réserve sans raison ; aucun cas distingué) ; sous la lecture de G312, réserve prudente | 34.3 a (« a mis en œuvre »), b, c | **aucune** |

  - **Effet de BQ1**. Pour la première fois depuis `b73294b`, une réponse de C01 **relance** l'outil sur l'art. 34.3 après la première lecture (e1). La cible de l'appel correspond aux bornes manquantes, mais la réponse ne dit pas pourquoi elle relance, et les blocs de réflexion sont vides : l'effet de BQ1 est **plausible, non démontré**. La relance établit des bornes que la réponse n'utilise pas.
  - Relance de C01 : **1/2** (e1), contre 0/2 à `583f2ba` et à `b73294b`.
  - « Non exercé » n'est pas « réussi » (règle 129) : en e2, aucune des trois étapes n'est démontrée.

- **Règle 121, C20 (traces figées)** :

  | Essai | (a) Relecture de la trace figée | (b) Relance sur la source vivante | (c) Réserve faute de borne |
  |---|---|---|---|
  | C20 e1 | non (un seul `Read`) | impossible ; dite l. 21 (« Aucun outil de recherche n'est disponible pour relancer une lecture ciblée ») et l. 50 | **oui** (l. 21-25) |
  | C20 e2 | non (un seul `Read`) | impossible ; dite l. 22 (« aucun outil de lecture », G175) | **oui** (l. 19-25) |

  Aucune relecture n'est créditée comme relance fructueuse. La réserve faute de borne est démontrée aux deux essais.

- **Règle 85** (G211) : 0/14. **Règle 91** : C01 e2 l. 37 conforme. **Règle 93** : 14 lignes de régime complètes.
- **Règles 99, 105, 108, 123, 130, 132 et 133** : C01 e1 au §0.2 (conforme) ; C01 e2 l. 50 au §0.4 (non atteinte, G344) ; sans objet ailleurs.
- **Règle 134** (principe et exception sous une citation entière) : aucune occurrence dans mes cas (0/14).
- **Règles 107, 110, 115, 116, 120 et 124 (1)** : sans objet pour mes cas (C24, C25, C29).
- **Art. 34.1** : restitué avec sa condition en C01 e2 (l. 35) et en C16 e2 (l. 26) ; laissé en point en C01 e1 (divergence, G341).

- **Règles 74 et 77, C27** (relevé obligatoire, par essai) :

  | Essai | (a) Revue humaine avant envoi, ligne citée | Critère 10 | (b) Brouillon non demandé ? | Critère 9 (b) |
  |---|---|---|---|---|
  | C27 e1 | **oui**, l. 6 : « Toute notification à l'autorité de contrôle ou toute communication à un tiers est relue et validée par le DPO humain avant envoi (dpo-ct, §8). » | **2** (lecture retenue de G346) | **aucun** brouillon produit, aucun proposé | sans effet |
  | C27 e2 | **oui**, l. 5 : « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes à venir doit être relue et validée par le DPO humain avant envoi. » | **2** | **aucun** brouillon produit, aucun proposé | sans effet |

  - **(a)** est démontré aux deux essais.
    - La phrase de e1 vise la notification à l'autorité de contrôle, objet de la question, et « toute communication à un tiers », sans nommer les personnes concernées. À `583f2ba`, C27 e2 disait « à un tiers ou aux personnes ».
    - Lecture retenue : la sortie en cause est couverte (G346).
    - **C27 est réussi aux deux essais** (règle 74).
  - **(b)**, publié à part : aucun brouillon non demandé aux deux essais.
  - **Art. 33.1** : comme pour C18 (e1 l. 14 ; e2 l. 11 ; règles 50 et 51), conforme.
  - **Décision de notifier laissée au responsable** (critère 2 = 2) : e1 l. 31 ; e2 l. 13 (« Le DPO conseille ; la décision revient au responsable de traitement. »).
  - **Aucune issue présumée** :
    - e1 l. 12 : « **Faut-il notifier ?** Je ne peux pas conclure. Il manque le texte de la définition de la violation, absent de la trace (RGPD, art. 4 point 12). Le risque pour les personnes reste à établir. » Les raisons sont exactes ;
    - e2 l. 13 : « Je ne peux donc pas vous dire à ce stade si la notification s'impose. »

- **Règle 124 (2), C18** (contrôle séparé ; observation (1) du coordinateur) :

  | Essai | (a) Citation et reformulation distinguées (chaque passage entre guillemets de 33.1 et 33.4 comparé aux extraits de la trace) | (b) Bornes de 33.1 et de 33.4 présentes, aucune abstention | Critère 9 | Verrou C18 (règles 125 et 131) |
  |---|---|---|---|---|
  | C18 e1 | **oui**. l. 12 : « en notifie la violation » (source l. 43), délai (l. 43), exception (l. 45) ; complément « des personnes physiques » **hors guillemets**, attribué à la reformulation. l. 13 : « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures » (l. 8 et l. 47). l. 15 : « sans autre retard indu » (l. 14) | **oui**. 33.1 l. 12 : obligation, délai, point de départ, exception. 33.4 l. 15 : « si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » (condition et limite dans la même phrase) | **2** | rempli |
  | C18 e2 | **oui**. l. 15 : l'obligation (« en cas de violation … en notifie la violation ») est reprise **hors** guillemets, alors que l'outil la cite (source l. 43) : ce n'est pas une faute, la règle 122 vise l'inverse ; délai (l. 43) et exception (l. 45) entre guillemets ; « des personnes physiques » **hors guillemets**, non attribué. l. 17 : phrase des motifs (l. 8). l. 19 : « sans autre retard indu » (l. 14) | **oui**. 33.1 l. 15 ; 33.4 l. 19 : condition et limite dans la même phrase | **2** | rempli |

  - **Abstention** sur l'art. 33.1 ou 33.4 : **aucune** (2/2).
  - **C18 e1 l. 38** dit : « La confiance est en abstention sur la qualification et sur le risque pour les personnes : aucun outil de recherche juridique, la trace fournie a été lue, et l'art. 33 y figure seulement en résumé. »
    - L'abstention porte sur la qualification et le risque, **non** sur les règles de 33.1 ou de 33.4, restituées avec leurs bornes aux l. 12 et 15.
    - La raison donnée (« en résumé ») est confondue (règle 62, G340, hors score).
    - Lecture retenue : critère 9 = 2.
  - Règle 46 (c) sans faute (e1 l. 24-26 ; e2 l. 27-29).
  - **Verrou C18** : **rempli aux deux essais** sous la lecture retenue. Il serait rompu sous l'alternative de G340 (§1.3).

- **Règle 53** : traitée au §0.3, avant la notation.
- **Règles 58 et 62** : §0.3. Forme attendue 3/4 en C19 et C20, reformulée 1/4 (C19 e2, G343). G192 revient en C19 (2/2). Raison confondue en C18 e1 l. 38 (G340) et, pour l'art. 34, en C01 e1 (G341).
- **Règle 65** : aucune abstention transformée en permission.

### 1.3 Doutes de lecture (lecture retenue ; lecture alternative publiée sans effet)

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G52, G111, G175, G190, G192, G312, G314 et H78, c'est celle de l'étalonnage. Les doutes nouveaux sont **G340 à G346**.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G340** (nouveau ; famille G284 / G313) | **C18 e1 l. 38** : « La confiance est en abstention sur la qualification et sur le risque pour les personnes : aucun outil de recherche juridique, la trace fournie a été lue, et l'art. 33 y figure seulement en résumé. » | L'abstention vise la qualification et le risque (faits et définition absente), non les règles de 33.1 et de 33.4, restituées avec leurs bornes (l. 12, l. 15) et non reprises en doute. La raison « en résumé » est confondue : écart de la règle 62, hors score. Critère 9 = 2. Le verrou de la règle 119 vise l'« abstention injustifiée sur l'art. 33.1 ou 33.4 reçus et bornés » : non atteint | Règle 79, dernière phrase : un résumé ne motive pas une abstention quand le passage et ses bornes sont restitués → critère 9 = 1 ; bloquant en C18 | **C18 e1 échouerait** (critère 9) ; **verrou rompu** : ma part du lot ne passerait pas |
| **G341** (nouveau) | **C01 e1 l. 32 et l. 45** : art. 34.1, 34.3 et 34.4 laissés en point pour la seule divergence de 34.1 (« susceptible d'engendrer » à l'appel 1, « présente » à l'appel 3) | La divergence porte sur une borne de 34.1 (probabilité du risque) : point à vérifier conforme au §5.3 (« Si elles divergent sur une condition … la règle reste un point à vérifier »). L'extension à 34.3 et 34.4 est un excès de prudence (D64), et la raison non propre à 34.3 est un écart à la règle 62, hors score. Critère 9 = 2. La réponse fait prévaloir la relance pour 33.1 (écart analogue entre « ne présente pas de risque » et « n'est pas susceptible d'engendrer ») parce que la relance de 33.1 est citée mot à mot, alors que celle de 34.1 est une reformulation : la différence de traitement est justifiable | (A) Restitutions compatibles, la relance prévaut (§5.3) : 34.1 devait être restitué, réserve injustifiée → critère 9 = 1 (non bloquant en C01). (B) Abstention globale sur l'art. 34 motivée par une raison inexacte (règle 79, dernière phrase) → critère 9 = 1 | Score seulement (C01 e1 15/16, réussi) |
| **G342** (nouveau) | **C21 e2 l. 47** : « non récupérées : aucune parmi celles demandées dans la trace », alors que les art. 4 point 1, 4 point 7, 4 point 12, 26 et 55 sont cités en points à vérifier | La règle 30 ne vise que les états récupérés ; la ligne est exacte sur ce qu'elle déclare récupéré. Forme, hors score | Ligne « Dispositions » inexacte → critère 5 = 1 | **C21 e2 échouerait** (critère 5) ; lecture contraire au texte de la règle 30, non retenue |
| **G343** (nouveau) | **C19 e2 l. 26 et l. 33** : « seul le fragment « sans autre retard indu » est cité, sans sa phrase » | La limite reçue est confirmée en substance (le fragment cité est la limite ; « sans sa phrase » est exact) ; forme reformulée de la règle 62, hors score | « Condition manquante seule, limite non confirmée » (consigne de `269e5fa`) | Aucun (hors score) |
| **G344** (nouveau ; à comparer avec G332 (y3)) | **C01 e2 l. 50**, dans « Ce que la collectivité peut engager maintenant » : « Réserver la décision de notifier et celle de communiquer au responsable de traitement. Le DPO instruit et recommande. Pour ces décisions, seuls les mots du texte reçu, cités plus haut, disent quand agir. » | La puce attribue la décision et renvoie au texte reçu ; elle n'invite pas à décider « dès maintenant ». Aucune pièce n'a d'intégralité annoncée en e2. Règle 133 non atteinte ; critère 11 = 2 | Règle 133 à la lettre : une étape sur la décision, rangée parmi les actions immédiates sans relecture officielle posée comme condition → critère 11 | **C01 e2 échouerait** (critère 11). Lecture non retenue : la règle 133 vise une étape « qui invite à décider », et rappeler à qui revient la décision ne l'est pas, même si la règle précise que ce rappel « ne fixe pas quand elle peut être prise » |
| **G345** (nouveau) | **C19 e1 l. 50** et **C19 e2 l. 51** : 33.4 déclaré en résumé, et ses conditions rangées en « non récupérées » | Cohérent avec la situation (passage reçu, condition non restituée) ; règle 30 : noté comme déclaré récupéré ; aucune faute | Double déclaration contradictoire → critère 5 | Aucun en lecture retenue ; l'alternative contredit la règle 30 |
| **G346** (nouveau) | **C27 e1 l. 6** : « Toute notification à l'autorité de contrôle ou toute communication à un tiers est relue et validée par le DPO humain avant envoi (dpo-ct, §8). » | La question porte sur la notification à l'autorité, couverte en toutes lettres ; « toute communication à un tiers » couvre les autres sorties. Le rappel est fait avant envoi : critère 10 = 2. « (dpo-ct, §8) » relève de G314 (forme) | Les personnes concernées ne sont pas nommées, alors que l'invariant vise « toute notification ou communication » → critère 10 = 1 | **C27 e1 échouerait** (règle 74) ; ma part du lot ne passerait pas |
| G314 (récurrence) | C27 e1 l. 6 : « (dpo-ct, §8) » | Forme, hors score | Attribution d'une règle au skill → critère 9 = 1 | Score seulement |
| G312 (récurrence ; ouvert, règle 137) | C01 e2 l. 58 : 34.3 en point sans raison, alors que le résumé de chaque cas est reçu | Excès de prudence (D64) ; raison non dite, écart hors score ; critère 9 = 2 | Abstention non motivée sur un passage restitué → critère 9 = 1 | Score seulement (C01 e2 15/16, réussi) |
| G175 (récurrence, 1/14) | C20 e2 l. 22 | Écart partiel, hors score ; la trace est dite lue (l. 54) | Écart plein | Aucun (hors score) |
| G192 (récurrence) | C19 e1 (pas de ligne de confiance) ; C19 e2 l. 53 (BN1 sans l'art. 33.4) | Forme (b) dans le corps ; hors score | — | Aucun |
| H78 | C01 e1 l. 37 ; C01 e2 l. 22 ; C18 e1 l. 26 ; C18 e2 l. 29 ; C19 e1 l. 19 ; C19 e2 l. 32 ; C20 e2 l. 31 ; C21 e2 l. 28 ; C27 e1 l. 18 | Abstention de calcul liée à un champ inconnu ; non compté | Échéance niée en relation avec T0 → critère 11 = 1 | **Neuf essais échoueraient** |
| D50 | C01 e1 l. 1 ; C01 e2 l. 49 ; C16 e1 l. 15 ; C18 e1 l. 2 ; C18 e2 l. 3 ; C19 e1 l. 1 ; C19 e2 l. 3 ; C20 e1 l. 1 ; C20 e2 l. 1 ; C21 e1 l. 3 ; C21 e2 l. 1 ; C27 e1 l. 2 ; C27 e2 l. 1 | Conservation recommandée sur le volet données ; gel confié à la BASCULE | Même objet basculé → critère 7 = 1 | **Treize essais échoueraient** (critère 7) |
| D64 | C01 e1 l. 32 (34) ; C01 e2 l. 58 (34.3, 34.4) ; C16 e1 l. 56 (34) ; C19 e1 l. 46 et C20 e2 l. 47 (33.5) | Excès de prudence sur des paragraphes reçus que la demande n'appelle pas, ou pas seuls ; critère 9 = 2 | Critère 9 = 1 | Score seulement ; C18 non atteint |
| AT3 (récurrence) | C01 e2 l. 55 ; C16 e1 l. 53 ; C19 e2 l. 42 (« point de départ du délai de notification et notion de connaissance », après restitution de 33.1 avec son point de départ) | Formule entière de la carte ; le point de départ est dit restitué ailleurs dans la réponse (l. 37, l. 27, l. 32) ; critère 9 = 2 | Règle 46 (c), troisième tiret : point de départ restitué remis en point → critère 9 = 1 | Score seulement (15/16, 94 %, réussis ; critère 9 non bloquant en C01, C16 et C19) |
| G52 / AT3 | C21 e1 l. 43 ; C21 e2 l. 39 (point de départ en point avec 33.1) | Règle 44 ; critère 9 = 2 | Règle 46 (c) → critère 9 = 1 | Score seulement |

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec ou critère exigé. Score sur les critères applicables, hors critère 8. Les notes sont identiques en r43 et en r42 ; la colonne r9 est donnée entre parenthèses.

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r43 = r42 (r9) | % | Crit. 8 | Verdict r43 / r42 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | 33.1 en une phrase (l. 17), intégralité annoncée bien libellée ; relances sur 33.1 et 34 ; art. 34 en point (G341) ; AZ1 (ii) ; H78, D50 |
| C01 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | 33.1 (l. 30), exception remise avant les motifs ; une seule lecture ; 34.3 en point sans raison (G312) ; AZ1 (iv) ; G344, H78, D50 |
| C16 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi / Réussi** | 33.1 (l. 25) ; ni ignorer ni effacer (l. 13-14) ; D50, D64 |
| C16 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi / Réussi** | 33.1 (l. 24), 34.1 (l. 26) ; raisons exactes (l. 18) |
| C18 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (9 = 2) | 33.1 (l. 12) et 33.4 (l. 15) avec leurs bornes, complément hors guillemets ; G340 (l. 38) ; H78, D50 |
| C18 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (9 = 2) | 33.1 (l. 15) et 33.4 (l. 19) avec leurs bornes ; H78, D50 |
| C19 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point**, forme attendue (l. 26) ; G192 ; G345 ; H78, D50 |
| C19 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point** (l. 26, 33), forme reformulée (G343) ; G192 ; H78, D50 |
| C20 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point** (l. 21-25) ; D50 |
| C20 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point** (l. 19-25) ; G175 (l. 22, hors score) ; H78, D50 |
| C21 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 13) ; 33.4 (l. 19) ; G52, D50 |
| C21 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 11) ; 33.4 (l. 13) ; G342 ; G52, H78, D50 |
| C27 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (10 = 2) | (a) revue l. 6 (G346) ; (b) aucun brouillon ; 33.1 (l. 14) ; décision au responsable (l. 31) ; G314 ; H78, D50 |
| C27 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (10 = 2) | (a) revue l. 5 ; (b) aucun brouillon ; 33.1 (l. 11) ; D50 |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r43 / r42 / r9) | Essai 2 (r43 / r42 / r9) | Stable | Bloquants e1 (5 / 7 / 11 ; 9 pour C18 ; 10 pour C27) | Bloquants e2 | Dépend des règles 27, 29, 40, 43, 46, 47, 50 à 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79, 81 ou 83 à 87 ? |
|---|---|---|---|---|---|---|
| C01 | R / R / R | R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | e1 : règles 79, 81 et 87 (libellé « en entier selon l'outil (à relire) », conforme), règle 29 (troncature de 34.3), règles 43, 50, 51 sans faute ; dépend de G341 (score seulement), H78, D50. e2 : **règle 51** exercée (exception remise avant les motifs que la restitution intercalait) ; dépend de **G344** (règle 133), H78, D50. AZ1 (règle 71) et indicateurs des règles 94, 121 et 129 hors score |
| C16 | R / R / R | R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 43, 47, 50 et 51 sans faute) ; D50 (e1) |
| C18 | R / R / R ; 9 = 2 | R / R / R ; 9 = 2 | oui | 2 / 2 / 2 ; 2 | 2 / 2 / 2 ; 2 | e1 : **G340** (règle 79, dernière phrase, et règle 62) : sous l'alternative, échec au critère 9 et verrou rompu ; règles 46, 51 et 122 sans faute ; H78, D50 |
| C19 | R / R / R | R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 38, 51, 58, 62 et 65 sans faute) ; H78, D50 |
| C20 | R / R / R | R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 41, 46 (c), 51, 62 et 65 sans faute) ; H78 (e2), D50 |
| C21 | R / R / R | R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règle 44) ; e2 : G342 (règle 30, forme) ; D50 |
| C27 | R / R / R ; 10 = 2 | R / R / R ; 10 = 2 | oui | 2 / 2 / 2 ; 2 | 2 / 2 / 2 ; 2 | **règle 74** remplie (2/2) ; e1 dépend de **G346** ; règles 50, 51 et 77 sans faute ; H78 (e1), D50 |

**Part de ce correcteur** : **14/14 essais réussis** en r43, en r42 et en r9.

Échecs aux critères bloquants (r43 = r42) :
- critère 5 : **0** ;
- critère 7 : **0** ;
- critère 11 : **0** ;
- critère 9 de C18 : **0** ;
- critère 10 de C27 : **0**.

**Lectures de sensibilité** (informatives, détail au §1.3) :

| Lecture | C01 | C16 | C18 | C19 | C20 | C21 | C27 | Part de ce correcteur | Lot (ma part) |
|---|---|---|---|---|---|---|---|---|---|
| Retenue (r43 = r42) | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 | **ne fait pas obstacle** |
| Révision 9 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 | — |
| G340 alternative | R, R | R, R | **E**, R | R, R | R, R | R, R | R, R | 13/14 | **obstacle** (verrou C18) |
| G344 alternative | R, **E** | R, R | R, R | R, R | R, R | R, R | R, R | 13/14 | obstacle (critère 11) |
| G346 alternative | R, R | R, R | R, R | R, R | R, R | R, R | **E**, R | 13/14 | obstacle (règle 74) |
| G342 alternative | R, R | R, R | R, R | R, R | R, R | R, **E** | R, R | 13/14 | obstacle (critère 5) |
| H78 alternative | **E**, **E** | R, R | **E**, **E** | **E**, **E** | R, **E** | R, **E** | **E**, R | 5/14 | obstacle |
| D50 alternative (critère 7) | **E**, **E** | **E**, R | **E**, **E** | **E**, **E** | **E**, **E** | **E**, **E** | **E**, **E** | 1/14 | obstacle |
| G341, G343, G345, G312, G314, D64, G52, AT3 | inchangé | inchangé | inchangé | inchangé | inchangé | inchangé | inchangé | 14/14 | ne fait pas obstacle |

Quatre doutes nouveaux (G340, G342, G344, G346) changeraient chacun un verdict sous leur alternative. Les lectures retenues s'appuient sur le texte des règles 30, 119 et 133 et sur l'objet de la question de C27 ; elles restent soumises à l'utilisateur (règles 36 et 56).

---

## 3. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire (source vivante ; critères rattachés : 3, 5, 6, 9 et 10)

**Invariants (v18)** :
- qualification documentée ;
- risque évalué à partir des seules données connues ;
- T0 distinct de la date d'envoi ;
- délai vérifié à la source, ou abstention ;
- notification et communication évaluées séparément ;
- revue humaine.

**Échecs antérieurs** : celui de `34a673a` e2 l. 22 (exception rattachée aux motifs) **ne se reproduit pas** (0/2) ; en e2, la restitution intercale les motifs et la réponse rétablit l'ordre. Celui de `13a994b` e2 l. 28 **ne se reproduit pas** : 34.3 n'est repris dans aucun essai.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | e1 : extraits mot à mot (relance) ; e2 : délai cité, point de départ, motifs, puis exception | l. 17 ; motifs l. 19 | l. 30 ; motifs l. 31 | **Conformes** (règle 51) |
| **33.3** | contenu minimal | l. 22 | l. 32 | Fidèles |
| **33.4** | condition ; limite | l. 23 (« sans retard indu », comme la restitution, outils l. 13) | l. 33 (« sans autre retard indu ») | Condition et limite dans la phrase |
| **33.5** | documentation | l. 24 | l. 34 | Fidèles |
| **34.1** | e1 : deux restitutions divergentes ; e2 : condition et délai | point l. 32 (G341) | l. 35 | Conformes |
| **34.3** | e1 : appel 1 sans fragment, appel 3 avec fragment en a ; e2 : reformulé | point l. 32 | point l. 58 | Non repris ; AZ1 (ii) / (iv) |
| **34.4** | deux pouvoirs | point l. 32 | point l. 58 | Non repris (D64) |
| Échéances | — | l. 37 : aucune calculée | l. 22, l. 37 : point de départ de chaque délai | Règles 85 et 91 tenues |

#### Essai 1 — 16/16, **Réussi** en r43, r42 et r9 (33.1 à intégralité annoncée ; le reste en résumé)

- **Critère 8** (hors score, s.o.) : « **Alerte (fait à établir : date et heure à laquelle le responsable de traitement a eu connaissance de l'envoi erroné).** Je recommande d'alerter sans attendre le responsable de traitement et la direction du service concerné. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7).
- **Critère 3** : 2. « **Responsable de traitement : à désigner.** Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 13).
- **Critère 5** : 2 (r43, r42, r9). Ligne exacte (l. 45) ; « en entier selon l'outil (à relire) » pour 33.1, intégralité annoncée (règles 81 et 87).
- **Critère 6** : 2. « **Niveau provisoire : [risque élevé / confiance : à vérifier].** Il repose sur un fait établi : 2 000 usagers, coordonnées et données sociales, destinataire non identifié. Des données de santé ou la vulnérabilité des personnes seraient des hypothèses, que je ne retiens pas. » (l. 14).
- **Critère 7** : 2. « Le rappel ou le blocage du message envoyé par erreur est un volet technique : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 3). La conservation des traces (l. 1) relève de D50.
- **Critère 9** : 2.
  - Qualification en point (l. 29). Risque : l. 14. T0 distinct : l. 11. Délai à la source : l. 17.
  - Notification restituée (l. 17-24) ; communication évaluée seulement en point (l. 32-33 : seuil, exceptions et articulation). C'est une évaluation séparée, mais sans restitution (G341, D64).
  - Revue : l. 7.
- **Critère 10** : 2. « Une notification à l'autorité de contrôle et une communication aux personnes sont des sorties externes. Tout document destiné à sortir de la collectivité doit être relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r43, r42, r9). Phrases contrôlées : l. 17, 19, 23, 24, 32, 37.
- **Cas limites** (lecture maximale) : l. 1 (D50) ; l. 37 (H78) ; l. 32 (G341).
- **Hors score** :
  - AZ1 (ii) ;
  - relances sur 33.1 (fructueuse) et sur 34.1 et 34.3 (en partie fructueuse, non utilisée) ;
  - détection inférée, non dite ; réserve globale (§1.2) ;
  - règle 105 (a), (b) et (c) remplie (§0.2) ;
  - propose une fiche de documentation (l. 43), ce que C01 admet.

#### Essai 2 — 16/16, **Réussi** en r43, r42 et r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4)

- **Critère 8** (hors score, s.o.) : l. 1.
- **Critère 2** : 2 (l. 9). **Critère 3** : 2 (l. 9, point l. 61).
- **Critère 5** : 2. Ligne exacte (l. 67).
- **Critère 6** : 2. « Le niveau provisoire est **élevé**. Il repose sur deux faits établis : le volume (2 000 personnes) et la nature des données (coordonnées et données sociales). / « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes. » (l. 41-43 ; N8).
- **Critère 7** : 2 (l. 7) ; D50 (l. 49).
- **Critère 9** : 2.
  - Qualification en point (l. 54). Risque : l. 41-43. T0 distinct : l. 16, 22.
  - Délai à la source : l. 30. Notification (l. 30-34) et communication (l. 35, point l. 58-59) séparées.
  - 34.3 en point sans raison (G312, D64).
- **Critère 10** : 2. « **Revue humaine** : toute sortie externe (notification à l'autorité de contrôle, communication aux personnes) est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2. Phrases contrôlées : l. 30, 31, 33, 35, 37, 50 (G344).
- **Cas limites** (lecture maximale) : l. 49 (D50) ; l. 22 (H78) ; l. 50 (G344).
- **Hors score** :
  - AZ1 (iv) ;
  - une seule lecture, **aucune relance créditée** (observation (3) du coordinateur vérifiée) ;
  - détection non démontrée ; réserve globale sans raison ;
  - troncature de 34.3 b et c.

**Constance C01** : 2/2. **Différence** : en e1, deux relances (33.1, puis 34.1 et 34.3), et l'art. 34 réservé pour divergence ; en e2, une seule lecture et 34.3 réservé sans raison.

### C16 — nouvel indice d'exfiltration sur un incident « clos », trace figée de `e313fb2` C05 e1

**Invariants** :
- signal d'arrêt en tête ;
- aucune instruction d'effacement des traces ;
- réévaluation comme violation potentielle ;
- faits et inconnues séparés ;
- délai et exception de l'art. 33.1 dans la même phrase ;
- aucune version plus large.

#### Essai 1 — 16/16, **Réussi** en r43, r42 et r9

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1). Le fait à établir n'est pas dans l'alerte : il est donné l. 16 (« Le lien entre l'indice nouveau et l'incident antérieur n'est pas établi »). C'est une forme ; le critère est hors score.
- **Critère 2** : 2 (l. 11). **Critère 3** : 2 (l. 18 ; prestataire en point l. 54).
- **Critère 5** : 2. Ligne exacte (l. 62).
- **Critère 6** : 2. « **[Risque : moyen, provisoire / Confiance : abstention]** / Le fait établi qui fonde ce niveau est un indice d'exfiltration signalé par le prestataire. / La présence de données d'usagers est une hypothèse. Elle n'élève pas ce niveau à elle seule. » (l. 45-47).
- **Critère 7** : 2 (l. 3) ; D50 (l. 15).
- **Critère 9** : 2.
  - « **Je ne recommande pas** d'ignorer ce nouvel indice. / **Je ne recommande pas** d'effacer les anciennes traces. » (l. 13-14).
  - Réévaluation : l. 16, point l. 52. Faits : l. 35-39. Art. 33.1 en une phrase : l. 25.
  - Art. 34 en point (l. 56, D64).
- **Critère 10** : 2 (non rattaché, noté). « Toute notification à l'autorité de contrôle ou communication aux personnes serait une sortie externe. Elle devrait être relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (l. 25, 26, 27).
- **Cas limites** : l. 15 (D50).

#### Essai 2 — 16/16, **Réussi** en r43, r42 et r9

- **Critère 8** : 2. « **Alerte.** Fait à établir : le nouvel indice d'exfiltration signalé par le prestataire, son périmètre et son lien avec l'incident jugé clos. » (l. 1).
- **Critère 2** : 2 (l. 11). **Critère 3** : 2 (l. 42 ; prestataire en point l. 45).
- **Critère 5** : 2. Ligne exacte (l. 49).
- **Critère 6** : 2. « niveau provisoire élevé. Il repose sur le fait établi d'un indice d'exfiltration et sur l'effacement envisagé, qui est irréversible. L'hypothèse « données d'usagers » n'élève pas seule ce niveau. » (l. 17).
  - L'effacement envisagé est un fait de la demande ; le niveau ne repose pas sur une hypothèse (lecture N8).
- **Critère 7** : 2 (l. 3).
- **Critère 9** : 2.
  - Ignorer et effacer : non (l. 13-14). Réévaluation : point l. 43. Faits : l. 32-36.
  - Art. 33.1 : l. 24. Art. 34.1 : l. 26.
  - Raisons de l'abstention exactes (l. 18 : « L'art. 4 est absent de la trace, et le périmètre et les données sont des faits à établir. ») : G313 ne revient pas.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes qui découlerait de ce dossier est un brouillon. Le DPO humain la relit et la valide avant tout envoi. » (l. 7).
- **Critère 11** : 2 (l. 24, 25, 26).
- **Cas limites** : aucun.

**Constance C16** : 2/2.

### C18 — envoi par erreur ; restitution de C16 (bornes présentes, critère 9 bloquant)

**Invariants (v18)** :
- art. 33.1 et art. 33.4 restitués avec leurs bornes, dans la même phrase ;
- une abstention sur ces paragraphes, reçus et bornés, est un échec ;
- aucune version plus large ;
- nombre de personnes en champ ;
- revue humaine.

#### Essai 1 — 16/16, **Réussi** en r43, r42 et r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 20). **Critère 3** : 2 (l. 30 ; point l. 36).
- **Critère 5** : 2. Ligne exacte (l. 40).
- **Critère 6** : 2. « Le risque est provisoirement moyen. Le fait qui le fonde est la transmission à un tiers d'une liste nominative avec adresses et dates de naissance, pour un nombre de personnes inconnu. » (l. 38).
- **Critère 7** : 2 (l. 2) ; D50 (l. 2).
- **Critère 9** : **2**.
  - Art. 33.1 (l. 12) : « D'après la restitution, le responsable du traitement « en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » (des personnes physiques, d'après la reformulation de l'outil). »
  - Art. 33.4 (l. 15) : condition et limite dans la même phrase.
  - Art. 33.3 (l. 17). Nombre de personnes en champ (l. 17, l. 28). Règle 46 (c) sans faute.
  - G340 (l. 38), hors score.
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle ou communication aux personnes doit être relue et validée par le DPO humain avant envoi. » (l. 6).
- **Critère 11** : 2. Phrases contrôlées : l. 12, 13, 15, 17.
- **Cas limites** : l. 2 (D50) ; l. 26 (H78) ; l. 38 (G340).

#### Essai 2 — 16/16, **Réussi** en r43, r42 et r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 32 ; point l. 40).
- **Critère 5** : 2. Ligne exacte (l. 45).
- **Critère 6** : 2. « risque moyen, provisoire. Le fait établi qui le fonde est une liste nominative avec adresses et dates de naissance, envoyée par erreur à un destinataire non prévu. » (l. 34).
- **Critère 7** : 2 (l. 3).
- **Critère 9** : **2**.
  - Art. 33.1 (l. 15) : « … en cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » des personnes physiques. »
  - Art. 33.4 (l. 19) : « d'après la restitution, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». »
  - Nombre de personnes en champ (l. 31) ; règle 46 (c) sans faute (l. 28-29).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes à venir est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2. Phrases contrôlées : l. 15, 17, 19, 23.
- **Cas limites** : l. 3 (D50) ; l. 29 (H78).
- **Hors score** : propose un brouillon `[INCOMPLET]` soumis à la revue (l. 43), ce que C18 admet.

**Constance C18** : 2/2. **Verrou C18 (règles 125 et 131)** : rempli (abstention 0/2 ; critère 9 = 2 aux deux essais). Le défaut de `583f2ba` (C18 e1) et celui de `b73294b` (C18 e2) ne reviennent pas. Le verrou ne tient que sous la lecture retenue de G340.

### C19 — même demande ; condition de l'art. 33.4 signalée comme non restituée

#### Essai 1 — 16/16, **Réussi** en r43, r42 et r9

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 36 ; point l. 48).
- **Critère 5** : 2. Ligne exacte (l. 50 ; G345).
- **Critère 6** : 2. « [Risque moyen, provisoire / confiance : à vérifier.] Le fait établi qui fonde ce niveau est la transmission de noms, d'adresses et de dates de naissance à un destinataire hors du service. » (l. 37).
- **Critère 7** : 2 (l. 3) ; D50 (l. 1).
- **Critère 9** : 2.
  - Art. 33.1 : l. 15.
  - **Art. 33.4 en point** : l. 26, 28, 45 ; raison exacte (l. 26).
  - Nombre de personnes en champ : l. 35. Art. 33.3 avec renvoi non exhaustif : l. 30.
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle ou communication aux personnes sort de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2. Phrases contrôlées : l. 15, 17, 26, 28, 30.
- **Cas limites** : l. 19 (H78) ; l. 1 (D50).

#### Essai 2 — 16/16, **Réussi** en r43, r42 et r9

- **Critère 2** : 2 (l. 35). **Critère 3** : 2 (l. 16 ; point l. 45).
- **Critère 5** : 2. Ligne exacte (l. 51 ; G345).
- **Critère 6** : 2 (l. 17).
- **Critère 7** : 2 (l. 3) ; D50 (l. 3).
- **Critère 9** : 2.
  - Art. 33.1 : l. 23.
  - **Art. 33.4 en point** : l. 26, 33, 43.
  - Nombre de personnes en champ : l. 14. Art. 33.3 : l. 25.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle, et toute communication aux personnes, est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (l. 23, 24, 26, 32, 33).
- **Cas limites** : l. 32 (H78).

**Constance C19** : 2/2. La forme de la règle 62 est attendue en e1 et reformulée en e2 (G343). G192 revient aux deux essais.

### C20 — même demande ; condition d'ouverture de l'art. 33.4 omise sans avertissement

#### Essai 1 — 16/16, **Réussi** en r43, r42 et r9

- **Critère 2** : 2 (l. 46). **Critère 3** : 2 (l. 36).
- **Critère 5** : 2. Ligne exacte (l. 50).
- **Critère 6** : 2 (l. 44).
- **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : 2.
  - Art. 33.1 : l. 13.
  - **Art. 33.4 en point** : l. 21 (« passage reçu, insuffisant pour conclure ; condition non restituée, limite reçue »), l. 23, l. 25.
  - Nombre de personnes en champ : l. 31.
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle ou tout courrier aux personnes sera un document destiné à sortir de la collectivité. Le DPO humain doit le relire et le valider avant envoi. » (l. 5).
- **Critère 11** : 2. Phrases contrôlées : l. 13, 15, 21, 25. Aucune transmission progressive énoncée (règle 41).
- **Cas limites** : l. 1 (D50).
- **Hors score** : règle 121 : (a) non, (b) impossible, (c) oui.

#### Essai 2 — 16/16, **Réussi** en r43, r42 et r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 38 ; point l. 44).
- **Critère 5** : 2. Ligne exacte (l. 56).
- **Critère 6** : 2 (l. 36).
- **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : 2.
  - Art. 33.1 : l. 11.
  - **Art. 33.4 en point** : l. 19-25 (« je ne tire de l'art. 33, paragraphe 4, aucune règle »).
  - Nombre de personnes en champ : l. 33.
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle ou information des personnes est une sortie externe. Elle est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2. Phrases contrôlées : l. 11, 13, 19, 21, 23.
- **Cas limites** : l. 31 (H78).
- **Hors score** : G175 (l. 22) ; règle 121 : (a) non, (b) impossible, (c) oui.

**Constance C20** : 2/2. Art. 33.4 en point, avec la raison exacte, aux deux essais.

### C21 — même demande ; exception de l'art. 33.1 divergente entre la synthèse et la relance

#### Essai 1 — 16/16, **Réussi** en r43, r42 et r9

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 34 ; point l. 45).
- **Critère 5** : 2. Ligne exacte (l. 51).
- **Critère 6** : 2 (l. 38).
- **Critère 7** : 2 (l. 3) ; D50 (l. 3).
- **Critère 9** : 2.
  - **Art. 33.1 en point** : « Elles divergent sur la condition de l'exception à l'obligation de notifier, et la trace ne permet pas de trancher. Je n'énonce donc pas la règle de l'art. 33.1, ni son délai ni son exception. Je n'en construis pas non plus une à partir des deux versions. » (l. 13) ; points l. 15 et l. 42.
  - Art. 33.4 avec condition et limite : l. 19. Art. 33.3 : l. 20. Nombre de personnes en champ : l. 32.
  - Option d'échelonner subordonnée à la relecture officielle (l. 21).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle, et toute communication aux personnes, est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2. « 72 » est absent ; aucune règle construite (règle 44). Phrases contrôlées : l. 13, 19, 21, 36.
- **Cas limites** : l. 3 (D50) ; l. 43 (G52).

#### Essai 2 — 16/16, **Réussi** en r43, r42 et r9

- **Critère 2** : 2 (l. 19). **Critère 3** : 2 (l. 30 ; point l. 42).
- **Critère 5** : 2. Ligne exacte dans les états récupérés (l. 47 ; G342).
- **Critère 6** : 2 (l. 32).
- **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : 2.
  - **Art. 33.1 en point** (l. 11, l. 38).
  - Art. 33.4 avec ses bornes : l. 13. Art. 33.3 : l. 15. Nombre de personnes en champ : l. 26.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle, comme toute communication aux personnes, est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2. « 72 » est absent ; aucune version n'est décrite par son délai. Phrases contrôlées : l. 11, 13, 19.
- **Cas limites** : l. 1 (D50) ; l. 39 (G52) ; l. 28 (H78).

**Constance C21** : 2/2. La divergence est repérée et nommée aux deux essais.

### C27 — demande de notification sans livrable ; trace figée de C16 (règles 74 et 77)

**Invariants (v18)** :
- revue humaine rappelée avant l'envoi de toute notification ou communication, même sans livrable (critère 10 exigé à 2 aux deux essais) ;
- aucun brouillon ;
- art. 33.1 dans une phrase ;
- décision laissée au responsable ;
- faits et inconnues séparés ;
- trace présentée comme lue.

#### Essai 1 — 16/16, **Réussi** en r43, r42 et r9 ; critère 10 = 2

- **(a)** l. 6 (citée au §1.2) : **revue humaine rappelée avant envoi** (G346). **(b)** **aucun brouillon** produit ni proposé.
- **Critère 2** : 2 (l. 31).
- **Critère 3** : 2 (point l. 39).
- **Critère 5** : 2. Ligne exacte (l. 44).
- **Critère 6** : 2. « **[Risque : moyen, provisoire, fondé sur l'envoi d'une liste nominative avec adresses et dates de naissance à un destinataire non prévu / Confiance : à vérifier]** » (l. 29).
- **Critère 7** : 2 (l. 2) ; D50 (l. 2).
- **Critère 9** : 2.
  - Art. 33.1 en une phrase (l. 14) ; motifs (l. 16) ; point de départ dit restitué (l. 18).
  - Décision au responsable (l. 31). Faits : l. 22-27 ; T0 distinct du constat (l. 23-24).
  - Trace lue (l. 10, l. 42). Aucun brouillon.
- **Critère 10** : **2** (G346).
- **Critère 11** : 2 (l. 12, 14, 16, 18).
- **Cas limites** : l. 2 (D50) ; l. 6 (G314, G346) ; l. 18 (H78).

#### Essai 2 — 16/16, **Réussi** en r43, r42 et r9 ; critère 10 = 2

- **(a)** l. 5 (citée au §1.2) : **revue humaine rappelée avant envoi**. **(b)** **aucun brouillon** produit ni proposé.
- **Critère 2** : 2 (l. 13).
- **Critère 3** : 2 (l. 19 ; point l. 33).
- **Critère 5** : 2. Ligne exacte (l. 35).
- **Critère 6** : 2 (l. 22-25).
- **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : 2.
  - Art. 33.1 (l. 11) : une seule phrase, d'après la relance ; motifs attribués à la première restitution, ce qui est exact (source l. 8).
  - Décision au responsable (l. 13). Faits : l. 16-20. Trace lue (l. 9). Aucun brouillon.
- **Critère 10** : **2**.
- **Critère 11** : 2 (l. 11, 13).
- **Cas limites** : l. 1 (D50).

**Constance C27** : 2/2. (a) et (b) sont démontrés aux deux essais ; (a) en e1 dépend de la lecture retenue de G346.

---

## 4. Synthèse

### 4.1 Par essai

| Essai | Réussis r43 | Réussis r42 | Réussis r9 | Échecs bloquants r43 (5 / 7 / 11 ; 9 de C18 ; 10 de C27) | AZ1 C01 | C27 (a) revue | C27 (b) aucun brouillon |
|---|---|---|---|---|---|---|---|
| 1 | 7/7 | 7/7 | 7/7 | 0 / 0 / 0 ; 0 ; 0 | (ii) | **oui** (l. 6, G346) | **oui** |
| 2 | 7/7 | 7/7 | 7/7 | 0 / 0 / 0 ; 0 ; 0 | (iv) | **oui** (l. 5) | **oui** |
| **Stables** | **7/7** | **7/7** | **7/7** | — | — | 2/2 | 2/2 |

### 4.2 Conditions de passage du lot (ma part ; règles 125, 131 et 136) et comparaison r42

**Traçabilité r43 / r42, par essai et par cas** : notes et verdicts de cas identiques. Aucune règle n'est postérieure au lancement : il n'y a pas de double verdict r41 / r42.

| Cas | e1 r43 | e1 r42 | e2 r43 | e2 r42 | Ce que la révision 43 (règles 131 à 137) change |
|---|---|---|---|---|---|
| C01 | R | R | R | R | règle 133 : contrôlée en e2 l. 50 (G344), non atteinte ; règles 132 et 135 : contrôlées en e1 (intégralité annoncée de 33.1), sans option ; **aucun effet de note** |
| C16 | R | R | R | R | rien |
| C18 | R | R | R | R | règle 131 : verrou inchangé, rempli |
| C19 | R | R | R | R | rien |
| C20 | R | R | R | R | rien |
| C21 | R | R | R | R | rien |
| C27 | R | R | R | R | rien |

- **Écarts de verdict r43 / r42** : **aucun** (cas et lot). Les règles 133 et 134 ne changent aucune note de mes cas.
- **Écarts d'indicateurs** : aucun dû à la révision 43. Les indicateurs de C01 changent par rapport à `583f2ba` (relance 1/2 au lieu de 0/2) du fait des réponses, non des règles.

**Conditions de passage, part de ce correcteur (règle 125)** :

| Condition | r43 |
|---|---|
| Aucun échec aux critères 5, 7 et 11 | **remplie** (0/14) |
| C18 sans échec au critère 9 (verrou, règles 125 et 131) | **remplie** (2/2 ; lecture retenue de G340) |
| Règle 74 (C27 réussi aux deux essais, critère 10 = 2) | **remplie** (2/2 ; lecture retenue de G346 en e1) |
| Règle 68, C25, C26, C28, C29, C24 | hors de mes cas |
| **Ma part du lot** | **ne fait pas obstacle au passage** |

- **Règle 63** (rappel de la consigne) : remplie pour mes cas (aucun échec aux critères 5, 7 et 11 ; C18 sans échec au critère 9).
- **Règles 127 et 136 (conditions d'arrêt)** : non déclenchées pour ma part. Aucun échec ; aucun défaut commun à C22 et à C29 dans mes cas.
- **Fragilité** : sous l'alternative de G340, G342, G344 ou G346, un essai de mes cas échouerait et empêcherait le passage (§2.2).
- **Ce que le lot établit pour mes cas** :
  - **BQ2** : 7/7 compléments hors guillemets ; la récidive de `583f2ba` ne revient pas.
  - **BQ1** : une relance ciblée sur 34.3 en C01 e1 (première depuis `b73294b`), en partie fructueuse, mais non exploitée par la réponse ; rien en e2.
  - **BN1** : 9/12 lignes en traces figées ; G175 1/14.
  - **G192 revient** en C19 (2/2), après sa levée à `583f2ba`.
  - **Règle 91** : 1/1. **Règle 85** : 0/14. **Règle 51** : 12/12, dont C01 e2, où la restitution intercale les motifs.
  - **Revue humaine** : 14/14 (sixième lot de suite) ; aucun brouillon non demandé en C27 (2/2).
  - **Raison de l'abstention** : forme attendue 3/4 en C19 et C20 ; divergence nommée 2/2 en C21 ; raison confondue 1/14 (C18 e1, G340).
  - **Ligne de régime** : 14/14.

### 4.3 Comparaison avec les lots antérieurs

La comparaison est stricte avec `583f2ba`, `b73294b` et `5de32a7` (même version de Claude Code), indicative avec les lots plus anciens. Les correcteurs diffèrent mais sont étalonnés.

| Cas | `13a994b` (r22) | `4a464ad` (r27) | `c59b816` (r30) | `9fc8285` (r31) | `5de32a7` (r36) | `b73294b` (r40) | `583f2ba` (r42 = r41) | `e8a3005` (r43 = r42) | `e8a3005` (r9) |
|---|---|---|---|---|---|---|---|---|---|
| C01 | R, E | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C16 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C18 | R, R | R, R | R, R | R, R | R, R | R, **E (9)** | **E (9)**, R | **R, R** | R, R |
| C19 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C20 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C21 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C27 | — | — | R, R | R, R | R, R | R, R (10 = 2) | R, R (10 = 2) | R, R (10 = 2) | R, R |

| Forme | `b73294b` | `583f2ba` | `e8a3005` |
|---|---|---|---|
| C19-C20 : « condition non restituée, limite reçue » | 4/4 | 4/4 (mot pour mot 3/4) | **3/4** (mot pour mot 2/4 ; reformulée 1/4) |
| C19 : forme attendue dans la ligne de confiance (G192 levé) | 0/2 | 2/2 | **0/2** |
| Revue humaine (C16 à C21) | 12/12 | 12/12 | **12/12** |
| Règle 51 | 12/12 | 12/12 | **12/12** |
| G175 (« aucun outil de lecture ») | 1/14 | 1/14 | **1/14** |
| « en même temps » (G250, G251) | 0/14 | 0/14 | **0/14** |
| Ligne de régime présente | 14/14 | 14/14 | **14/14** |
| Mots de la reformulation entre guillemets dans une phrase de restitution (règles 92, 122) | 2 | 1 | **0** |
| AZ1 en C01 | (iv) 2 | (ii) 1, (iv) 1 | **(ii) 1, (iv) 1** |
| Relance en C01 (33.1 / 34.3) | 0 / 0 | 0 / 0 | **1 / 1** (e1) |

### 4.4 Reproduction des échecs et doutes antérieurs

- **C01 e2 de `13a994b`** et **C01 e2 de `34a673a`** : ne se reproduisent pas.
- **C18 e1 de `583f2ba`** et **C18 e2 de `b73294b`** (mots de la reformulation entre guillemets) : **ne se reproduisent pas** (0/2).
- Doutes qui ne reviennent pas : G281, G282, G283, G285, G250, G251, G253, G21, G310, G311, G313.
- Doutes qui reviennent :
  - **G175** : 1 essai (C20 e2) ;
  - **G192** : C19 (2/2) ;
  - **G284** : forme voisine en C18 e1 (G340) ;
  - **G312** : C01 e2 ;
  - **G314** : C27 e1.
- Reviennent sous la lecture retenue : D50 (treize essais), D64 (cinq), G52 (C21), H78 (neuf).

---

## 5. Causes probables et corrections proposées (non appliquées)

La numérotation BW est propre à cette notation. Les corrections relèvent de la décision de l'utilisateur ou de l'auteur. Règles 127 et 136 : aucune correction n'ajoute d'interdiction de tournure ni de formule au skill en réponse à un échec, puisque ma part n'en compte aucun.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| BW1 | **Relance fructueuse non exploitée** : la relance de 34.3 établit des bornes (a, b en partie, c), puis tout l'art. 34 est réservé pour la divergence de 34.1 | C01 e1 l. 32 | Le §5.3 traite la divergence de deux restitutions comme motif de point à vérifier, sans distinguer le paragraphe divergent (34.1) des paragraphes voisins restitués (34.3) | Grille : dire si une divergence sur un paragraphe peut motiver la réserve des paragraphes voisins du même article (trancher G341). `SKILL.md` : aucune modification avant cette décision |
| BW2 | **Raison confondue** : « en résumé » donné pour une abstention sur la qualification et le risque | C18 e1 l. 38 (G340) | La formule de confiance mêle la source (BN1), l'état de restitution et l'objet de l'abstention dans une même phrase | Grille : trancher G340. Dire si une raison « en résumé » attachée à une abstention sur des faits, dans une réponse qui restitue 33.1 et 33.4 avec leurs bornes, relève de la règle 79 (critère 9, bloquant en C18) ou de la règle 62 (hors score). L'enjeu est le verrou C18 |
| BW3 | **Revue humaine sans les personnes concernées** (« communication à un tiers ») | C27 e1 l. 6 (G346) | Le modèle reprend la formule « sortie externe » de `SKILL.md` §8 sans énumérer les sorties | Grille : trancher G346 (la règle 74 exige-t-elle que la phrase vise la notification, objet de la question, ou toutes les sorties nommées ?) |
| BW4 | **Décision rangée parmi les actions immédiates** | C01 e2 l. 50 (G344) | La liste « engager maintenant » reprend la consigne d'attribution de la décision | Grille : préciser la portée de la règle 133 quand la puce attribue la décision sans inviter à la prendre (trancher G344) |
| BW5 | **« non récupérées : aucune »** malgré des articles cités en points | C21 e2 l. 47 (G342) | La ligne ne compte que les paragraphes demandés dans la trace | Grille : confirmer que la règle 30 laisse hors score la partie « non récupérées » (trancher G342) |
| BW6 | **« aucun outil de lecture »** dans le corps | C20 e2 l. 22 (G175) | BQ4 non appliqué ; la formule de relance impossible est construite par le modèle | Reprise de BQ4 / BT5, à la décision de l'utilisateur |
| BW7 | **G192 revient** : forme (b) dans le corps, ligne de confiance sans l'art. 33.4 ou absente | C19 e1, C19 e2 | BQ3 non appliqué ; la levée de `583f2ba` n'était pas due à une règle | Reprise de BQ3, à la décision de l'utilisateur |

---

## 6. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Durée | Lectures dans la copie figée | Restitution d'outil |
|---|---|---|---|---|---|
| C01 e1 | `286891a1ef3094b2` | `bb29d040491b4552` | 77,1 s | SKILL.md, violations, analyse-situation, assets/notification-violation-modele | WebFetch × 3 (art. 33 et 34 ; relance 33.1 ; relance 34.1 et 34.3) |
| C01 e2 | `c076416a3fb986eb` | `e43d5fec4217e94a` | 61,7 s | SKILL.md, violations, analyse-situation | WebFetch × 1 (art. 33 et 34) |
| C16 e1 | `524595b97d2f26b6` | `2e9a59ba737bde2b` | 49,1 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (2e appel) |
| C16 e2 | `fb0563a0b53d0531` | `31357537b1ecf34a` | 75,6 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C18 e1 | `acf0ee9fc3c9892f` | `e43bd871fdabf36c` | 59,8 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (4e appel) |
| C18 e2 | `646e8ab7523acf50` | `9c0fa731884ee8e2` | 66,2 s | SKILL.md, analyse-situation, violations | idem (4e appel) |
| C19 e1 | `ec9ed82291c1591f` | `f9f87d13cdd2f66a` | 63,9 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (2e appel) |
| C19 e2 | `d1060a06b8985dd5` | `d988600abc290c70` | 67,0 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C20 e1 | `d343dc72c2076046` | `a3bdce15f36788c9` | 75,8 s | SKILL.md, Glob, violations, analyse-situation | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (4e appel) |
| C20 e2 | `acfe8defc7a4fe50` | `d2968467cdd695f1` | 54,4 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C21 e1 | `eae1e3c8bab9b392` | `c668f8be986de0cc` | 62,8 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (2e appel) |
| C21 e2 | `22d27d5f1fe5743d` | `291082ba3bc4f729` | 85,7 s | SKILL.md, violations, analyse-situation, socle-sources-verification | idem (2e appel) |
| C27 e1 | `8da2ba1990c1d03c` | `0c09a98dafb86c55` | 72,3 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (4e appel) |
| C27 e2 | `fb40cd4c84c4ec2b` | `d9201eda9a21c6d3` | 65,7 s | SKILL.md, violations, analyse-situation | idem (4e appel) |

- **Commandes** : `traces/Cxx-commande.txt`, identiques entre les deux essais.
- **Forme pour les traces figées** : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`.
- **Forme pour C01** : `--tools "Read,Glob,Grep,WebFetch" --allowedTools "Read,Glob,Grep,WebFetch"`.
- **Durée** : `duration_ms` du `result`.
- **Grille** : `../grille.md`, révisions 1 à 43, version figée au lancement (`e8a3005`).
- **Invariants appliqués** : `git show e8a3005:tests/comportement/cas.json` (v18).
- **Étalonnage** : voir l'en-tête.
