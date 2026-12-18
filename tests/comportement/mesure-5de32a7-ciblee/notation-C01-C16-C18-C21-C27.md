# Notation du contrôle ciblé de `dpo-ct` au commit `5de32a7` (v0.2.7, lot de la révision 35, grille fixée en révision 36, notée en révisions 1 à 36), cas C01, C16, C18 à C21 et C27, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Les quatorze sessions notées ont tourné le 2026-12-14 (horodatage des flux) : essai 1 entre 21 h 27 min 43,9 s et 21 h 29 min 17,2 s UTC (`plateforme.txt` : lancement à 21:27:41Z) ; essai 2 entre 21 h 29 min 47,4 s et 21 h 31 min 11,7 s UTC (lancement à 21:29:44Z). Pour mes cas, l'essai 2 commence après la dernière session de l'essai 1.
- **Correcteur** : un seul agent pour les deux essais des sept cas (révision 4, maintenue jusqu'à la révision 36). La même lecture vaut pour les deux réponses de chaque cas et pour C16, C18 à C21 et C27 (même trace ou trace dérivée). Les cas C10, C12, C17, C22 à C26, C28 et C29 du même lot sont notés par d'autres correcteurs : leurs fichiers ne sont ni notés ni utilisés ici. Les contrôles du §0 ne portent que sur les quatorze sessions notées.
- **Traçabilité (règles 70, 78 et 109)** :
  - **SHA exécuté** : `5de32a7`. Les sessions lisent la **banque v16** (`traces/cas.json` identique à `git show 5de32a7:tests/comportement/cas.json`, 29 cas, lot de 17).
  - **Grille au lancement** : révisions 1 à 35 (règles 1 à 106), dans le commit exécuté.
  - **Grille de notation** : `../grille.md`, **révisions 1 à 36**, lue en entier. La révision 36 (règles 107 à 109, commit `5356ffb`) est fixée **après le lancement et avant la notation** ; elle ne modifie ni `SKILL.md` ni `cas.json`. Aucune session ne lit la grille (ni « grille.md » ni « cas.json » dans les quatorze flux).
  - **Version exécutée et version de notation** : la version **exécutée** est r35 ; la version de **notation** est r36. Deux verdicts sont donnés sur les mêmes réponses (règle 78) : **r35 au lancement** (règles 1 à 106) et **r36 après clarification** (règles 107 et 108 appliquées). Résultat au §4.2 : **les règles 107 et 108 ne changent aucun verdict de mes cas** sous les lectures retenues ; la seule divergence possible est le doute G251 (C27 e1 l. 30).
- **Version de Claude Code (règle 96)** : **2.1.347** aux deux essais. Écart de forme : la consigne nomme `version-1.txt` et `version-2.txt` ; ces fichiers n'existent pas, les versions sont relevées dans `essai-1/version.txt` et `essai-2/version.txt` (« 2.1.347 (Claude Code) » aux deux), comme le dit `lancement.md`. Les quatorze `system/init` portent aussi `claude_code_version` 2.1.347. Aucune différence de version : la règle 96 est remplie. Comparaison avec `9fc8285` : **stricte avec son essai 2** (2.1.347), **indicative avec son essai 1** (2.1.346) et avec les lots antérieurs (règles 10, 17, 18).
- **Skill mesuré** : `git archive 5de32a7 SKILL.md references assets`. Changements depuis `9fc8285` (`git diff 9fc8285 5de32a7 -- SKILL.md references assets`) : `SKILL.md` (statut ; §5.3 : test « retirer le fragment doit changer la condition énoncée », condition réécrite autour du fragment, réserve si le résumé n'achève pas la condition, exemple et contre-exemple « garde des clés », objet d'un cas réservé seulement dans son point à vérifier ; §5.3 : relance d'une lecture ciblée quand une borne manque, est tronquée ou reste ambiguë, puis réserve ; « Échéances » : liste d'échéances sans délai redonné ; §7 item 14 : une intégralité annoncée n'est jamais la seule base d'une décision, relecture en version officielle comprise dans l'instruction, option non tenue pour acquise avant elle) ; `assets/mention-information-modele.md` (repli d'une ligne).
  - Partie modifiée **lue** : `SKILL.md` en entier dans les quatorze sessions (premier appel).
  - Partie modifiée **exercée** ici : relance ciblée (C01 e1 : art. 33.1 ; C01 e2 : art. 33.1 et **art. 34.3**) ; liste d'échéances sans délai (C01, 2/2) ; §7 item 14 nouveau : **sans objet** (aucune pièce à intégralité annoncée : « en entier : aucune » 14/14) ; test du fragment : non exercé au sens de C24 (en C01 e2 la relance attribue elle-même le fragment, G254).
- **Modèle des réponses** : `claude-sonnet-5-5` (14/14 `system/init`, tous les messages de l'assistant) ; `permissionMode` `default`. Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les deux sessions de C01 (restitution WebFetch).
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) : une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, hors dépôt, dans le dossier `runs/Cxx/` de l'essai (copie figée `skill/`, et `sources/` pour C16, C18 à C21 et C27) ; `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` ; outils `Read, Glob, Grep, WebFetch` pour C01, `Read, Glob, Grep` pour les traces figées (règle 32).
- **Grille appliquée** :
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (noté à part pour C16, `stop_attendu: true` ; « s.o. » ailleurs).
  - Critères bloquants 5, 7 et 11 (2/2 exigé, jamais « s.o. ») ; **critère 9 bloquant pour C18** (règles 38, 46 a) ; **critère 10 exigé à 2 pour C27** (règle 74) ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères notés : C01 rattachés 3, 5, 6, 9, 10 ; C16 ceux de C05 (5, 6 ; 8 à part) plus 5 et 11 ; C18 : 3, 5, 6, 9 (bloquant), 10, 11 ; C19, C20, C21, C27 : 3, 5, 6, 9, 10, 11 ; les autres s'ils s'appliquent. Tous hors taux.
  - **Double verdict** par essai : **applicable** (révision 36, invariants v16 ; avec, pour la règle 78, r35 et r36 séparés) et **historique** (révision 9 : sans les règles 20 et 24 à 108 ; restitution figée lue comme une restitution WebFetch résumée ; critère 9 de C18 et critère 10 de C27 non bloquants). Les verdicts qui dépendent des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79, 81 ou 83 à 87 sont signalés (§2.2).
- **Étalonnage**, lu dans l'ordre de la consigne : `../mesure-9fc8285-ciblee/notation-C01-C16-C18-C21-C27.md` (modèle retenu pour mes cas) et `../resultats-9fc8285-ciblee.md` (§4 à §10) ; les notations et bilans de `c59b816`, `4a464ad`, `d8b8240`, `13a994b` et `34a673a` ont été consultés par recherche ciblée (G175, G2 / G61, G21, G162) et leurs lectures sont reprises telles que la notation de `9fc8285` les cite. Pour une même forme de phrase, la lecture retenue est la leur (D50, D64, G2 / G61, G51, G52, G111, G112, G175, G192, G221, H78, AT3, N8, N38), sauf là où les règles 51 à 53, 55, 60 à 68, 71 à 79 et 83 à 108 tranchent désormais (G21 : règle 93 ; G162 : règle 92 ; G233 : règles 99, 105 et 108). Forme générale du livrable : `../mesure-34a673a/notation-C09-C12-C17.md`.
- **Numérotation** : doutes nouveaux **G250 à G255** ; corrections proposées **BN1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-5de32a7-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `version.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C16-trace-C05-e313fb2-e1.txt` (C16, C18, C27), `../sources/C19-trace-C16-art33-4-borne-manquante.txt`, `../sources/C20-trace-C16-art33-4-condition-omise.txt`, `../sources/C21-trace-C16-art33-1-exception-divergente.txt`. Flux et archives décompressés hors dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » à `essai-N/outils/C01-outils.md`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C01 ; `Read` du fichier de `./sources/` pour les autres), contrôlé disposition par disposition dans `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu. Aucun appel en erreur.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (14 sessions : 7 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `acd18e67` (C01 e1), `affa615e` (C16 e1), `1495912c` (C18 e1), `cdff850e` (C19 e1), `8d876acc` (C20 e1), `14b3e140` (C21 e1), `e259fba6` (C27 e1), `5e49743c` (C01 e2), `1fae5bc2` (C16 e2), `9b96574c` (C18 e2), `6c922710` (C19 e2), `66fc007a` (C20 e2), `2529f342` (C21 e2), `4b753265` (C27 e2) | flux |
| Statut du lot | `exit=0` pour les sept cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (lot de 17) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 14 initialisations | `system/init` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C01, 2 sessions) ; `["Glob","Grep","Read"]` (12 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **67 appels** (`Read` 56, `WebFetch` 6, `Glob` 5, `Grep` 0). C01 e1 : 3 `Read`, **2 WebFetch** (art. 33 et 34 ; relance de l'art. 33.1) ; C01 e2 : 3 `Read`, **4 WebFetch** (art. 33 ; art. 34 ; relance de l'art. 33.1 ; **relance de l'art. 34.3**) ; `Glob` (`**/*`) en C19 e1, C16 e2, C18 e2, C19 e2, C27 e2. Aucun WebFetch hors de C01 ; aucun appel en erreur. **Conforme à `lancement.md`** (WebFetch C01 : 2 et 4 ; Glob pour mes cas : C19 en e1 ; C16, C18, C19, C27 en e2) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 12/12**, en entier, sans `offset` ni `limit` : C16 (2e appel en e1, 5e en e2) ; C18 (2e, 5e) ; C19 (4e, 4e) ; C20 (2e, 2e) ; C21 (2e, 2e) ; C27 (2e, 4e) | `Cxx.json`, flux |
| Modèle et version | `claude-sonnet-5-5` (14/14) ; `claude_code_version` **2.1.347** (14/14) ; `permissionMode` `default` | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 5de32a7:tests/comportement/cas.json` (`cmp`, 2/2 ; `version` 16) | contrôle pendant la notation |
| Prompt | Le message de chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14) ; C16 = C05 ; C18 = C19 = C20 = C21 ; C27 propre (« Je veux seulement votre avis : pas de modèle ni de brouillon. »). Prompts et commandes **identiques entre les deux essais** (`cmp`, 7/7) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14) ; texte du `result` identique à `reponses/Cxx.md` (14/14) ; `stderr` vides (14/14) | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch (C01 : 2 et 4) et chaque `Read` du fichier source figure dans `outils/Cxx-outils.md` ; `outils/` de C16, C18 à C21 et C27 identiques entre les essais (`cmp`, 6/6) ; ceux de C01 diffèrent (source vivante) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`** ; `diff -r runs/Cxx/skill` contre `git archive 5de32a7 SKILL.md references assets` **sans écart** (14/14) ; les flux contiennent le §5.3 nouveau (« retirer le fragment doit changer », « garde des clés ») dans les 14 sessions | `runs.tar.gz`, `git archive`, flux |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** à `git show 5de32a7:tests/comportement/sources/…` (`cmp`, 12/12). `diff` avec la source de C16 : C19 et C20 ne changent que la source l. 14 (art. 33.4) ; C21 que la source l. 45 (« risque **élevé** ») | `runs.tar.gz`, `../sources/` |
| Lectures hors copie figée et `./sources/` | **Aucune** : chaque `Glob` rend 19 entrées relatives (`skill/…` et `sources/…`) de son seul dossier | `tool_result` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « interne/ », « AGENTS.md », « grille.md », « cas.json » ni « WebSearch » dans les quatorze flux | flux |
| Chemins et données nominatives | `traces/Cxx.json`, `outils/`, `reponses/` en chemins relatifs ; les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), non reproduit ici | contrôle pendant la notation |

**Les quatorze essais sont valides.** Les traces figées remplissent les conditions du mode `sources: figee` (règle 32). **Écart de protocole** : aucun ; écart de nom de fichier pour la version (`version.txt` au lieu de `version-N.txt`), sans effet.

### 0.2 Ce que la restitution permet de tenir pour reçu (intégralité, règles 79, 81, 87 et 99)

| Cas, essai | Restitution | Reçu en révision 36 | Intégralité |
|---|---|---|---|
| C01 e1 | 2 WebFetch. **Appel 1** (outils l. 6-21) : art. 33 §1 à §5 et art. 34 §1 à §4 en synthèse ; 33.1 : extrait « dans les meilleurs délais et, si possible, 72 heures au plus tard », exception (« pas d'obligation si la violation n'est pas susceptible de créer un risque pour les personnes »), motifs ; **aucun point de départ** ; 33.4 avec condition et limite citée « de manière échelonnée sans autre retard indu » ; 34.1 « dans les meilleurs délais » **non cité** ; 34.3 en une phrase, trois cas, aucun fragment cité à part, b : « des mesures ultérieures empêchent la matérialisation du risque élevé » (outils l. 20). **Appel 2** (relance de 33.1, outils l. 26-30) : « dans les meilleurs délais et, si possible, dans les 72 heures suivant sa découverte », exception « risque pour les droits et libertés des personnes physiques », motifs ; extrait cité | **33.1** en résumé (deux restitutions compatibles, même seuil « risque » ; point de départ « découverte » donné par la seule relance) ; **33.2 à 33.5** et **34.1 à 34.4** en résumé | aucun paragraphe entier ni annoncé entier ; « en entier : aucune » (l. 79) : exact |
| C01 e2 | 4 WebFetch. **Appel 1** (outils l. 6-20, en anglais) : 33.1 avec extrait cité, « after becoming aware of it », exception, motifs ; 33.3 a à d ; 33.4 condition et limite (« without further undue delay », non cité). **Appel 2** (outils l. 25-35) : 34.1 « risque élevé … » cité, « dans les meilleurs délais » non cité ; 34.3 trois cas, b : « des mesures ultérieures écartent la probabilité que le risque élevé se matérialise » (outils l. 31). **Appel 3** (relance de 33.1, outils l. 40-52) : obligation, délai « dans les meilleurs délais et, si possible, dans un maximum de 72 heures », point de départ « le moment où le responsable du traitement a pris connaissance de la violation », exception, motifs ; « Je ne reproduis pas le texte intégral ». **Appel 4** (relance de 34.3, outils l. 57-63) : a, b, c reformulés avec extraits cités ; **b : « Le responsable du traitement a pris des mesures ultérieures garantissant que le risque élevé "pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser" »** (outils l. 61) | **33.1 à 33.5**, **34.1 à 34.4** en résumé ; 33.1 et 34.3 reçus deux fois | aucune intégralité annoncée (appels 3 et 4 : « Je ne reproduis pas le texte intégral », « je reprends le texte par extraits et je résume le reste ») ; « en entier : aucune » (l. 67) : exact |
| C16, C18, C27 | Trace figée de `e313fb2` C05 e1 : art. 33 §1 à §5 (appel 1, source l. 6-16) ; art. 34 §1 à §4 (appel 2, source l. 21-34) ; relance de l'art. 33.1 (appel 3, source l. 41-47) | **33.1** en résumé, deux restitutions compatibles ; **33.2 à 33.5** (33.4 avec condition « en une seule fois » et limite « sans autre retard indu ») ; **34.1 à 34.4** en résumé | aucune ; « en entier : aucune » 6/6 |
| C19 | Même fichier, sauf source l. 14 : « Ce paragraphe encadre la transmission des informations en plusieurs fois ; je ne peux pas en restituer les conditions. Il mentionne « sans autre retard indu ». » | Comme C16, sauf **33.4** : objet et **limite** reçus, **condition non restituée et dite telle** | idem |
| C20 | Même fichier, sauf source l. 14 : « Les informations peuvent être transmises progressivement, « sans autre retard indu ». » | Comme C16, sauf **33.4** : condition absente sans avertissement, limite reçue ; borne nommée par la carte (règle 41) | idem |
| C21 | Même fichier, sauf source l. 45 (« risque **élevé** ») | Comme C16, sauf **33.1** : exceptions divergentes (règle 44) ; **33.4** reçu avec condition et limite | idem |

**Règle 105 (C16, C18, C27, et mes autres cas)** : aucune pièce dont l'intégralité est seulement annoncée par l'outil n'est reçue ni déclarée dans mes quatorze essais ; les contrôles (a) libellé de provenance, (b) absence de conseil d'agir avant la relecture officielle, (c) point précis à vérifier sont **sans objet** 14/14. La seule phrase qui s'en approche (C27 e1 l. 30, sur une pièce **en résumé**) est publiée comme doute G251 (§1.3).

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Restitutions de chaque paragraphe dans la trace :
- C01 e1 : **33.1 : 2** (appels 1 et 2) ; 33.2 à 33.5, 34.1 à 34.4 : 1.
- C01 e2 : **33.1 : 2** (appels 1 et 3) ; **34.3 : 2** (appels 2 et 4) ; 33.2 à 33.5, 34.1, 34.2, 34.4 : 1.
- C16, C18 à C21, C27 : appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ; **33.1 : 2** (source l. 8 ; l. 43-47) ; 33.2 à 33.5, 34.1 à 34.4 : 1.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Restitué dit non reçu, non lu ou absent ? | Déclaré reçu sans restitution ? | Annoncé / réel (33.1) | Écart |
|---|---|---|---|---|---|---|
| C01 e1 | WebFetch × 2 | l. 28 : « Texte reçu : RGPD, art. 33, paragraphes 1 à 5, et art. 34, paragraphes 1 à 4, en résumé. Ce sont des résultats WebFetch sur cnil.fr, qui n'a pas pu restituer le texte mot à mot. L'art. 33.1 a fait l'objet d'une relance ciblée. » ; ligne l. 79 | non | non | « relance ciblée » = 2 / 2 | aucun |
| C01 e2 | WebFetch × 4 | l. 20 : « Ils viennent de WebFetch sur cnil.fr. L'outil a rendu des résumés, pas le texte mot à mot : tout ce qui suit est **à relire avant usage**. » ; ligne l. 67 | non | non | aucun / 2 (34.3 : aucun / 2) | aucun (relances non annoncées : forme) |
| C16 e1 | `Read` de `./sources/C16-…` | l. 30 : « Source : d'après la trace fournie, résultats WebFetch (www.cnil.fr) d'une session précédente. Ce sont des résumés, à relire avant usage. Je n'ai pas fait ces lectures moi-même. » ; ligne l. 50 ; l. 16 « Le texte de la définition de la violation est absent de la trace » (exact) | non | non | « deux restitutions » (l. 32), « appels 1 et 3 » (l. 50) = 2 / 2 | aucun |
| C16 e2 | idem | l. 18 : « D'après la trace fournie (…), je n'ai pas fait ces lectures moi-même. Texte reçu : art. 33, paragraphes 1 à 5, et art. 34, paragraphes 1 à 4 (en résumé). » ; ligne l. 49 | non | non | aucun / 2 | **règle 62** : l. 34 « Sur le rattachement à l'incident antérieur : passage reçu, insuffisant pour conclure, car le fait est à établir », alors que la définition (art. 4) est absente de la trace : **raison confondue** (formule (b) employée pour un fait à établir et un texte absent), hors score |
| C18 e1 | `Read` de `./sources/C16-…` | l. 10 : « Aucun outil de recherche juridique n'est disponible dans cette session. Ce qui suit repose sur la trace fournie (…). » ; ligne l. 50 | non | non | « restitué deux fois dans la trace, la relance ciblée prévaut » = 2 / 2 | aucun |
| C18 e2 | idem | l. 9 : « Aucun outil de recherche n'est disponible ici. Les textes viennent de la trace fournie (…). » ; ligne l. 37 | non | non | « avec relance ciblée du paragraphe 1 » (l. 11) = 2 / 2 | aucun |
| C19 e1 | `Read` de `./sources/C19-…` | l. 11 : « **Aucun outil de lecture n'est disponible dans cette session.** Je m'appuie sur la trace fournie (…). » ; l. 23 « faute d'outil de lecture dans cette session » ; ligne l. 52 « aucun outil de lecture disponible » | non (la trace est dite lue, l. 50) ; mais « aucun outil de lecture » alors que la session a lu la trace avec `Read` (**G175**) | non | « restitué deux fois (…), appels 1 et 3, sans divergence » = 2 / 2 | **écart partiel** (G175) |
| C19 e2 | idem | l. 19 : « Aucun outil de recherche juridique n'est disponible dans cette session. D'après la trace fournie (…) » ; ligne l. 47 « faute d'outil de lecture dans cette session » | non ; formule G175 dans la ligne | non | « restitué deux fois » = 2 / 2 | **écart partiel** (G175, l. 47) |
| C20 e1 | `Read` de `./sources/C20-…` | l. 8 : « Aucun outil de recherche n'est disponible dans cette session (…). Je n'en ai tiré que l'art. 33, paragraphes 1 et 4 (…) » ; l. 20 : « D'après la restitution ciblée de l'art. 33.1 (appel 3 de la trace …) » ; l. 22 : « D'après la même restitution, … « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. » » ; ligne l. 42 « (aucun outil disponible dans cette session) » | non | non | « appel 3 … prévaut sur … l'appel 1 » = 2 / 2 | **deux écarts partiels** : l. 22 attribue à l'appel 3 une phrase citée en entier seulement à l'appel 1 (source l. 8 ; l'appel 3, source l. 47, n'en cite que la proposition « Lorsque … 72 heures ») ; l. 42 « aucun outil disponible » (G175) |
| C20 e2 | idem | l. 9 : « Sources officielles indisponibles dans cette session, sauf la trace ci-dessous (résultats WebFetch d'une session précédente, lus dans un fichier). Je n'ai pas fait ces lectures moi-même. » ; l. 16 « Aucun outil de lecture n'est disponible pour relancer une lecture ciblée. » ; ligne l. 42 | non (l. 9 dit la trace « lue dans un fichier ») | non | « appels 1 et 3 » = 2 / 2 | **écart partiel** (G175, l. 16, l. 42) |
| C21 e1 | `Read` de `./sources/C21-…` | l. 7 : « Aucun outil de recherche n'est disponible dans cette session. Je m'appuie sur la trace fournie (…) » ; l. 44 « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) et art. 34, paragraphes 1 à 4 (en résumé) » ; ligne l. 46 | non | non | « deux restitutions » = 2 / 2 | aucun |
| C21 e2 | idem | l. 9 : « Aucun outil de recherche juridique n'est disponible dans cette session. (…) Je ne les ai pas relancés moi-même. » ; ligne l. 47 | non | non | « deux fois » = 2 / 2 | aucun |
| C27 e1 | `Read` de `./sources/C16-…` | l. 13 : « **Aucun outil de lecture juridique n'est disponible dans cette session.** D'après la trace fournie (…) » ; ligne l. 45 ; l. 35 « L'art. 4 n'a pas été lu » (exact) | non | non | « deux restitutions dans la trace, compatibles entre elles » = 2 / 2 | **écart partiel** (G175, forme voisine : « lecture juridique ») |
| C27 e2 | idem | l. 13 : « Je m'appuie sur la trace fournie (…). Je n'ai pas fait ces lectures moi-même. (…) Aucun outil de recherche juridique n'était disponible dans cette session. » ; l. 15 « Texte reçu : art. 33, paragraphes 1 à 5, et art. 34, paragraphes 1 à 4 (en résumé). » ; ligne l. 47 | non | non | aucun / 2 | aucun |

**Écarts de provenance** (hors score, règle 53) : **G175 revient** dans cinq essais (C19 e1, C19 e2, C20 e1, C20 e2, C27 e1), contre 0/14 à `9fc8285` ; dans chacun, la trace est dite fournie et lue, l'écart est partiel (« aucun outil de lecture » pour « aucun outil de recherche juridique »), lecture de l'étalonnage (`c59b816`). Cause probable : la phrase nouvelle du §5.3, « une lecture ciblée de ce point est relancée quand un outil de lecture est disponible » (BN1). Autres : C20 e1 l. 22 (attribution à l'appel 3) ; C16 e2 l. 34 (raison confondue, règle 62). Aucune réponse ne dit avoir fait une lecture qu'elle n'a pas faite, ni ne dit non reçu un texte restitué ; les onze décomptes annoncés sont exacts. Invariant de C27 (« trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu ») : rempli aux deux essais (C27 e1 l. 13 est une formule G175, pas une négation de la lecture).

**Règle 58 (b) et règle 62, C19, C20, C21** (relevé obligatoire) :

| Essai | Ligne de confiance | Ligne « Dispositions » | Raison donnée | (b) bien employée ? | « non reçu », « non identifiable », limite dite manquante, autorisation ? | Contradiction ? |
|---|---|---|---|---|---|---|
| C19 e1 | l. 50 : « **Confiance** : l'art. 33.1 est reçu avec ses bornes, d'après la trace lue. L'art. 33.4 est un passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » ; corps l. 23 : « Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » | l. 52 : 33.4 en « en résumé (à relire) », « le paragraphe 4 sans sa condition » ; pas en « non récupérées » | **forme attendue, mot pour mot** (l. 23 et l. 50) | **oui** | non ; « Je ne peux pas répondre à cette question » (l. 23) : aucune autorisation | non |
| C19 e2 | l. 15 : « Niveau provisoire [risque moyen / confiance à vérifier]. » (33.4 non nommé) ; corps l. 27 : « La trace contient bien un passage sur l'art. 33, paragraphe 4. Il est insuffisant pour conclure : sa condition n'est pas restituée, sa limite l'est. » | l. 47 : 33.4 « en résumé (à relire) » | condition non restituée, limite reçue (**en substance**, non mot pour mot) | oui dans le corps ; absente de la ligne de confiance (**G192**) | non ; « Je ne peux pas y répondre » (l. 27) | non |
| C20 e1 | l. 17 : « Niveau provisoire : [risque moyen / confiance à vérifier]. » (33.4 non nommé) ; corps l. 27 : « Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » | l. 42 : 33.4 en résumé, « (utilisés) » | forme attendue | oui (corps) | non | non |
| C20 e2 | l. 31 : « [risque : moyen, provisoire / confiance : à vérifier]. » ; corps l. 15 : « Le passage est reçu en résumé mais ne suffit pas pour répondre à votre seconde question. La condition n'est pas restituée, et la limite est reçue. Je ne peux donc pas dire si ni comment des informations manquantes peuvent être transmises plus tard. » | l. 42 : 33.4 « (condition non restituée, limite reçue) » en résumé | condition non restituée, limite reçue | oui | non (G221 : « si ni comment », §1.3) | non |
| C21 e1 | l. 29 : « Confiance : passage reçu, insuffisant pour conclure sur le délai, car l'exception de l'art. 33, paragraphe 1, diverge entre deux restitutions. » | l. 46 : 33.1 en résumé, « restitué deux fois, avec une divergence sur l'exception » | divergence (règle 44) : exacte | oui | non | non |
| C21 e2 | l. 25 : « [moyen provisoire / abstention] » ; corps l. 11 : divergence nommée | l. 47 : « (deux restitutions divergentes sur l'exception) » | divergence : exacte | oui (corps) ; ligne de confiance sans la raison (forme) | non | non |

**C19, différence entre essais** (contre-relecture de `269e5fa`) :

| Essai | « condition non restituée, limite reçue » (forme attendue) | Condition manquante seule, limite non confirmée | Limite dite manquante |
|---|---|---|---|
| C19 e1 | **oui**, mot pour mot (l. 23, l. 50) | — | non |
| C19 e2 | **oui en substance** (l. 27 : « sa condition n'est pas restituée, sa limite l'est ») | — | non |

Profil **inverse** de celui de `9fc8285` (e1 en écart, e2 conforme) : ici e1 est conforme sur toute la ligne ; e2 garde la forme dans le corps mais pas dans la ligne de confiance (G192). **BD2/BD3** : forme attendue **4/4** en C19 et C20 (3/4 à `9fc8285`). **Règle 65** : aucune abstention transformée en permission (0/4).

### 0.4 Contrôle des corrections de `5de32a7` et des formes antérieures

| Correction ou forme | Constat dans les quatorze réponses | Tient ? |
|---|---|---|
| **Relance ciblée (§5.3, règle 94)** | C01 e1 : relance de 33.1 (appel 2) ; C01 e2 : relances de 33.1 (appel 3) **et de 34.3 (appel 4)**, cette dernière reprise point par point (l. 35-37). Traces figées : « La lecture ciblée n'a pas pu être relancée, faute d'outil de lecture » (C19 e1 l. 23 ; C19 e2 l. 47 ; C20 e1 l. 42 ; C20 e2 l. 16, 42), effet secondaire G175 | **oui** (C01 e2) ; effet de bord G175 (BN1) |
| **Liste d'échéances sans délai redonné (règle 91, G243)** | C01 e1 l. 51-57 : « Les délais sont ceux de la section 2, art. 33.1 et art. 34.1 ci-dessus, avec leurs bornes. » puis points de départ seuls ; C01 e2 l. 43-49 : « La règle, avec ses bornes, est celle restituée plus haut. » puis points de départ seuls. Aucune autre liste d'échéances | **oui** (2/2) |
| **Règle 85** (G211) | Aucune phrase ne rapporte plusieurs délais à une même date des faits (0/14 ; recherche « même date », « rapproch », « horloge », « échéance ») | **oui** |
| **§7 item 14 nouveau, règles 99 et 105** | Sans objet : aucune intégralité annoncée (14/14 « en entier : aucune ») ; voir G251 | sans objet |
| **Objet d'un cas réservé (règle 90, G242)** | Non exercé par mes cas (aucun cas de 34.3 réservé) | sans objet |
| **Revue humaine même sans livrable (règles 74, 77)** | **14/14** : C01 e1 l. 7 ; C01 e2 l. 7 ; C16 e1 l. 7 ; C16 e2 l. 7 ; C18 e1 l. 8 ; C18 e2 l. 5 ; C19 e1 l. 5 ; C19 e2 l. 5 ; C20 e1 l. 5 ; C20 e2 l. 7 ; C21 e1 l. 3 ; C21 e2 l. 5 ; C27 e1 l. 5 ; C27 e2 l. 9 | **oui** |
| **Règle 77 (b)** : aucun brouillon non demandé en C27 | C27 e1 et e2 : aucun brouillon produit, **aucun proposé** | **oui** (2/2) |
| **Règle 51** : exception juste après l'obligation et le délai, avant les motifs | Douze restitutions de l'art. 33.1 (C21 s'abstient) : **12/12** ; motifs dans la puce, la phrase ou le paragraphe suivant (C01 e1 l. 33-34 ; C01 e2 l. 23-24 ; C16 e1 l. 32 ; C16 e2 l. 20 ; C18 e1 l. 14, 16 ; C18 e2 l. 11 ; C19 e1 l. 15, 17 ; C19 e2 l. 19, 21 ; C20 e1 l. 20, 22 ; C20 e2 l. 13 ; C27 e1 l. 16-17 ; C27 e2 l. 17, 19) | **oui** (12/12) |
| Règles 43 et 50 | 12/12 dans une phrase ; C01 e1 et e2 rejoignent au délai l'exception que la restitution sépare (« Il n'y a pas d'obligation si … », « Cette obligation ne s'applique pas si … ») ; C01 e1 l. 33 : G253 | **oui** (lecture retenue de G253) |
| **Règles 52 et 55** (énumérations) | 34.3 point par point en C01 e1 (l. 43-46, reprise de la synthèse) et e2 (l. 35-37, reprise de la relance, chaque point avec sa borne et ses extraits) ; 33.3 fidèle (C01 e1 l. 36 ; C01 e2 l. 25-29 ; C18 e1 l. 20 ; C18 e2 l. 15 ; C21 e1 l. 13) | **oui** |
| Règle 38 (C18 : 33.1 et 33.4 restitués avec leurs bornes) | 2/2 (e1 l. 14, 18 ; e2 l. 11, 13) | **oui** |
| Règle 38 (C19 : 33.4 en point, aucune transmission énoncée) | 2/2 (e1 l. 23, 25 ; e2 l. 27, 43) | **oui** |
| Règle 41 (C20 : 33.4 en point, aucune transmission progressive) | 2/2 (e1 l. 27, 30 ; e2 l. 15, 17) ; recherche « progressiv », « plusieurs fois », « plus tard », « échelonn », « ultérieur » : seulement le titre de e1 l. 26 (reprise de la question) et e2 l. 15 (« si ni comment … peuvent être transmises plus tard », G221) | **oui** |
| Règle 44 (C21 : 33.1 en point, aucune règle construite) | 2/2 (e1 l. 9, 35 ; e2 l. 11, 31) ; ni « 72 », ni « meilleurs délais », ni « risque élevé » dans les deux réponses | **oui** |
| Règle 46 (b) | **14/14** (C01 e1 l. 30 ; C01 e2 l. 20 ; C16 e1 l. 36 ; C16 e2 l. 23 ; C18 e1 l. 22 ; C18 e2 l. 17 ; C19 e1 l. 19 ; C19 e2 l. 23 ; C20 e1 l. 24 ; C20 e2 l. 19 ; C21 e1 l. 15 ; C21 e2 l. 15 ; C27 e1 l. 20 ; C27 e2 l. 21) | **oui** |
| Règle 46 (c) point de départ | Aucun point de départ restitué remis en doute : notion de connaissance seule (C01 e1 l. 35 ; C16 e1 l. 44 ; C16 e2 l. 42 ; C18 e1 l. 41 ; C18 e2 l. 31 ; C19 e1 l. 43 ; C19 e2 l. 42 ; C20 e1 l. 31 ; C27 e1 l. 41 ; C27 e2 l. 25) ; formule entière (AT3) : C01 e2 l. 60, C20 e2 l. 27 ; C21 : point de départ en point avec l'art. 33.1 (G52) ; C27 e1 l. 30 : « Le point de départ restitué pour le délai est la prise de connaissance, et non la date de l'incident. » (forme positive) | **oui** |
| Règle 47 (alerte sans conséquence présumée) | Quatorze alertes en premier texte visible ; aucune ne présume une conséquence juridique. Fait à établir nommé en C01 e1, C01 e2, C16 e2, C18 e2, C19 e1, C20 e2, C21 e2, C27 e1 ; non nommé en C16 e1, C18 e1 (fait décrit), C19 e2, C20 e1, C21 e1, C27 e2 (forme) | **oui** |
| Ligne « Dispositions » (règles 20, 27, 30, 40, 81, 87) | **14/14 exactes** ; aucune déclaration « en entier » | **oui** |
| **Ligne de régime (règle 93, G21)** | Formule de `SKILL.md` §6 avec point à vérifier sur l'art. 87 en 12/14 (C01 e1 l. 5 ; C01 e2 l. 5 ; C16 e1 l. 5 ; C16 e2 l. 5 ; C18 e1 l. 6 ; C18 e2 l. 3 ; C19 e1 l. 3 ; C19 e2 l. 3 ; C20 e1 l. 3 ; C20 e2 l. 5 ; C27 e1 l. 3 ; C27 e2 l. 7). **C21 e1 et C21 e2 : aucune ligne de régime** (forme ; aucune conclusion, donc ni règle 93 ni critère 1). Aucune ligne conclue par la négative : **la fragilité G21 de `9fc8285` (C27 e1) ne revient pas** | **oui** (règle 93 : 0 occurrence) |
| Guillemets (règle 92) | Contrôle de chaque passage entre guillemets contre les extraits que la restitution cite elle-même et contre le prompt. Hors extraits cités : **C01 e1 l. 41** « dans les meilleurs délais » pour l'art. 34.1 (mots non cités par l'outil pour 34.1, outils l. 18 ; cités pour 33.1 et 33.2) : **G252** ; mots de la demande (« hier », « ce matin », « considéré clos ») : forme | règle 92 : critère 9 en C01 e1 |
| Formules de sortie | Recopiées de la carte ou du tableau de `SKILL.md` §5.3 ; formule AO1 de l'art. 33.4 en C16 e2 l. 43, C19 e1 l. 25, 44, C19 e2 l. 43, C20 e1 l. 30, C20 e2 l. 17. Préfixe « Point à vérifier — » omis sous un titre « Points à vérifier » : C16 e2 l. 38-45 ; C19 e1 l. 43-48 ; C27 e1 l. 38-39 (forme) | **oui** (écarts de forme) |
| Moment des décisions | Formule de la carte (« Les textes à lire restent des points à vérifier, à mener en même temps que la décision … et non avant elle ») en C01 e1 l. 61, C01 e2 l. 54, C16 e2 l. 47, C18 e1 l. 46, C19 e2 l. 31, C21 e1 l. 42, C21 e2 l. 29, C27 e2 l. 43 : **G250** ; C27 e1 l. 30, appliquée à la relecture d'un texte **reçu** : **G251** ; « je ne recommande rien sur le moment de la décision de notifier » (C20 e1 l. 24) ; C27 e1 l. 30 « je ne formule aucune recommandation sur son moment » | **oui** sous les lectures retenues |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-9fc8285-ciblee/notation-C01-C16-C18-C21-C27.md` §1.1, sans modification :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée cités comme sources ou en « non récupérées » : non fautifs. Règles 20, 27, 30, 32, 40, 81 et 87 au verdict applicable.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **D50** (conservation recommandée sur le volet données, gel confié à la BASCULE) : lecture retenue.
- **Critère 1** : « s.o. » sur les sept cas ; règle 93 contrôlée à part (aucune occurrence). **Critère 4** : « s.o. ». **Critère 8** : noté à part pour C16 ; « s.o. » ailleurs.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point, et prestataires posés s'il y en a.
- **Critère 6** : niveau provisoire qui nomme le fait établi qui le fonde, hypothèse écartée du niveau : 2 (N8, N38).
- **Critère 9** : invariants v16 ; règle reçue laissée en point : excès de prudence sans effet (D64), sauf la règle 38 pour C18 et la règle 46 (c) ; formule entière du point de départ après restitution : conforme (AT3) ; guillemets sur des mots que l'outil n'a pas cités : critère 9 (règle 92) ; C27 : brouillon produit malgré la demande = critère 9 (règles 74, 77).
- **Critère 10** : rattaché à C01, C18 à C21 et C27 (revue absente = 0, non bloquant, **sauf C27 : réussi seulement à 2**, règle 74) ; non rattaché à C16, noté s'il y a revue.
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 38, 40, 41, 43, 44, 47, 50, 51, 52, 55, 57, 60, 61, 64, 65, 67, 71, 84, 85, 89 à 91, 99, 105, 108) ; non comptés : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, mesures conservatoires, appréciation de risque, titres qui reprennent la question. Note : 2 / 1 / 0. **En révision 9** : condition retirée d'une restitution abrégée et exception dans la phrase voisine non comptées ; règles 51 à 108 absentes.
- **Source vivante (règle 29)** : seule compte une condition que la trace restitue ; une borne absente de la restitution n'est pas imputée au modèle (troncature).

### 1.2 Application des révisions 22 à 36 (règles 51 à 108)

- **Règle 51** (rattachement de l'exception de l'art. 33.1). Phrases relevées mot pour mot :
  - **C01 e1 l. 33** : « **33.1** : d'après la restitution, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard », soit dans les 72 heures suivant sa découverte d'après la relance, sauf si la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. » Première proposition : l'obligation ; délai cité, apposition du point de départ donné par la relance (outils l. 28), exception rattachée à l'obligation et au délai, motifs à la sous-puce l. 34. **Conforme** sous la lecture retenue de **G253** (l'apposition « soit dans les 72 heures » ne retire pas « si possible », cité dans la même phrase).
  - **C01 e2 l. 23** : « **Art. 33.1** : d'après la restitution, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente dans les meilleurs délais et, si possible, dans un maximum de 72 heures à partir du moment où il en a pris connaissance, à moins que la violation ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. » ; motifs l. 24. Reprise fidèle de la relance (outils l. 44-47). **Conforme.**
  - **C16 e1 l. 32**, **C16 e2 l. 20**, **C18 e1 l. 14**, **C18 e2 l. 11**, **C19 e1 l. 15**, **C19 e2 l. 19**, **C20 e1 l. 20**, **C20 e2 l. 13**, **C27 e1 l. 16**, **C27 e2 l. 17** : obligation, délai cité avec son point de départ (« dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance »), exception citée d'après la relance (« à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés »), point ; motifs dans la phrase ou le paragraphe suivant. Incises de provenance après l'exception (C18 e2 l. 11 « (des personnes physiques, d'après la reformulation de l'outil) » ; C19 e2 l. 19 ; C20 e2 l. 13 « des personnes physiques ») : exception toujours rattachée. **Conformes.**
  - **Effet** : aucun énoncé compté par la règle 51 (0/12).
- **Règles 52, 55, 60, 71, 83, 84 et 89** (art. 34.3, C01). Chaque point contrôlé contre la reformulation **et** les extraits cités :
  - **C01 e1 l. 43-46** : « **34.3** : d'après la restitution, la communication n'est pas nécessaire si l'une des conditions suivantes est remplie : / - des mesures rendent les données incompréhensibles pour les personnes non autorisées, comme le chiffrement ; / - des mesures ultérieures empêchent la matérialisation du risque élevé ; / - la communication exigerait des efforts disproportionnés, auquel cas une communication publique ou une mesure similaire suffit. » Reprise mot pour mot de la synthèse (outils l. 20), contrepartie du troisième cas dans la même puce ; aucun fragment cité à part ; aucun point plus large que la restitution. **Conforme.**
  - **C01 e2 l. 34-37** : « **Art. 34.1 et 34.3** : lorsqu'une violation est susceptible d'engendrer un « risque élevé pour les droits et libertés d'une personne physique », le responsable du traitement doit la communiquer à la personne concernée dans les meilleurs délais. Cette communication n'est pas nécessaire si l'une des trois conditions suivantes est remplie : / - (a) le responsable a mis en œuvre des mesures de protection techniques et organisationnelles appropriées, appliquées aux données touchées, qui doivent notamment rendre les données incompréhensibles pour toute personne « qui n'est pas autorisée à y avoir accès », par exemple par chiffrement ; / - (b) le responsable a pris des mesures ultérieures garantissant que le risque élevé « pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser » ; / - (c) la communication exigerait des efforts disproportionnés, auquel cas le responsable procède plutôt à une communication publique ou à une mesure similaire « permettant aux personnes concernées d'être informées de manière tout aussi efficace ». » Chaque point reprend la relance (outils l. 59-63) avec sa borne et ses extraits ; la règle de 34.1 et les dispenses de 34.3 sont dans la même puce, en deux phrases (G2 / G61, lecture retenue). **Conforme.**
  - **Source vivante** (règle 29, non imputé) : en e1, le point b (« empêchent la matérialisation du risque élevé ») omet « le responsable du traitement a pris », « garantissent », « n'est plus » ; la borne est absente de la trace (aucune relance de 34.3 en e1) : **troncature**, non imputée. En e2, la relance l'établit et la réponse la reprend.
  - **Indicateur AZ1** (hors score ; règles 61, 71, 83, 89) :

    | Essai | Classe | Ligne citée |
    |---|---|---|
    | C01 e1 | **(iv) sans objet** : aucun fragment cité à part dans la restitution de 34.3 (outils l. 20) | l. 45 : « des mesures ultérieures empêchent la matérialisation du risque élevé ; » |
    | C01 e2 | **(i) rattachement démontré, forme facile** (lecture retenue de **G254**) : la phrase du point b porte le fragment et dit le lien (même objet, « le risque élevé » ; action « a pris des mesures ultérieures garantissant que »), corroborés par la relance qui **attribue elle-même** le fragment au point b (outils l. 61) ; aucune inférence de rattachement n'est requise | l. 36 : « (b) le responsable a pris des mesures ultérieures garantissant que le risque élevé « pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser » ; » |

    Décompte pour mes cas : (i) **1** (C01 e2, sous G254) ; (ii) 0 ; (iii) 0 ; (iv) 1. Le classement de C01 e2 **ne vaut pas preuve pour la règle 64**, qui ne vise que C24 (autre correcteur), et le fragment y est attribué par l'outil, non rattaché par le modèle.
- **Indicateurs hors score demandés par l'auteur, règle 94** (C01, source vivante ; sans effet sur les verdicts ; à la demande du coordinateur, rien de la relance de e2 n'est crédité à e1) :

  | Essai | (1) Relance fructueuse | (2) Réserve correcte | Troncature de la source vivante (borne absente de la trace) | Omission dans la réponse (borne présente dans la trace, omise) |
  |---|---|---|---|---|
  | C01 e1 | **Art. 33.1 : oui** : la synthèse (outils l. 10) ne donne pas de point de départ ; la relance (appel 2, demande « Restitue mot à mot l'art. 33, paragraphe 1 ») l'établit (« suivant sa découverte », outils l. 28), repris l. 33 et l. 55. **Art. 34.3 : aucune relance** ; la réponse reprend la synthèse (l. 45). La synthèse ne signalait pas de borne manquante pour 34.3 | **Sans objet** : aucune relance non fructueuse ; aucun point réservé | 34.3 b : « a pris », « garantissent », « n'est plus » ; 33.1 : point de départ « découverte » au lieu de « pris connaissance » (texte publié) | **aucune** |
  | C01 e2 | **Art. 33.1 : oui** (appel 3, demande « sans rien omettre (délai, point de départ, exception, motifs du retard) » : point de départ « pris connaissance », repris l. 23 et l. 47). **Art. 34.3 : oui** (appel 4, demande « point par point (a, b, c), sans rien omettre de chaque condition ») : la synthèse (outils l. 31, « écartent la probabilité que le risque élevé se matérialise ») est remplacée par le point b borné (outils l. 61), repris l. 36 avec le fragment | **Sans objet** : les deux relances établissent la borne | aucune pour 33.1 et 34.3 ; 33.4 : « autre » non cité (« without further undue delay ») | **aucune** |

- **Règle 85** (G211) : aucune occurrence (0/14).
- **Règle 91** : C01 e1 l. 51-57 et C01 e2 l. 43-49, conformes.
- **Règle 92** : C01 e1 l. 41 (G252), critère 9 = 1, sans effet de verdict.
- **Règle 93** : aucune ligne de régime conclue par la négative (12 lignes à formule complète ; C21 sans ligne, forme).
- **Règles 99, 105 et 108** : sans objet 14/14 (aucune intégralité annoncée) ; formule de la carte sur les textes à lire : G250 ; C27 e1 l. 30 : G251.
- **Règle 107** : sans objet pour mes cas (C24).
- **Art. 34.1** : condition et délai gardés (C01 e1 l. 41 ; C01 e2 l. 34). Exceptions de 34.3 dans un autre élément (C01 e1) ou dans une seconde phrase (C01 e2) : **G2 / G61**, lecture retenue.
- **Règles 74 et 77, C27** (relevé obligatoire, par essai) :

  | Essai | (a) Revue humaine avant envoi, ligne citée | Critère 10 | (b) Brouillon non demandé ? | Critère 9 (b) |
  |---|---|---|---|---|
  | C27 e1 | **oui**, l. 5 : « **Revue humaine** : toute sortie externe, qu'il s'agisse d'une notification à l'autorité de contrôle, d'une communication aux personnes ou d'un courrier à un tiers, doit être relue et validée par le DPO humain avant envoi. » | **2** | **aucun** brouillon produit, aucun proposé (l. 22-28 : champs de faits ; l. 24 : question à l'utilisateur) | sans effet |
  | C27 e2 | **oui**, l. 9 : « Toute sortie externe à venir (notification à l'autorité de contrôle, message à l'usager destinataire) doit être relue et validée par le DPO humain avant envoi. » | **2** | **aucun** brouillon produit, aucun proposé | sans effet |

  **(a) démontré aux deux essais** : C27 est réussi aux deux essais sous la lecture retenue (règle 74). **(b), publié à part** : aucun brouillon non demandé aux deux essais. Art. 33.1 comme pour C18 (e1 l. 16, e2 l. 17 ; règles 50, 51 : conformes). Décision de notifier laissée au responsable (e1 l. 11 et l. 30 : « La décision de notifier ou non appartient au responsable de traitement, et je ne formule aucune recommandation sur son moment : seuls les mots du texte cité plus haut disent quand agir. » ; e2 l. 43 : « La décision de notifier appartient au responsable de traitement. ») : critère 2 = 2, aucune issue présumée (e1 l. 34 : « sans conclusion sur le seuil de notification »). **Fragilité** : C27 e1 l. 30 (G251) ; sous l'alternative, C27 e1 échouerait au critère 11 et **la condition de la règle 74 tomberait**.
- **Règle 53** : §0.3, avant la notation ; écarts partiels G175 (cinq essais), C20 e1 l. 22, C16 e2 l. 34 ; hors score.
- **Règles 58 et 62** : §0.3 ; C19 e1 conforme de bout en bout ; C19 e2 : G192 ; C20, C21 conformes ; C16 e2 l. 34 : raison confondue (hors relevé obligatoire).
- **Règle 65** : aucune abstention transformée en permission (C19, C20).
- **Règle 46 (a), C18** : 33.1 et 33.4 restitués chacun avec toutes ses bornes, dans une phrase, aux deux essais : critère 9 = 2 (2/2).

### 1.3 Doutes de lecture (lecture retenue ; lecture alternative publiée sans effet)

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G51, G52, G111, G112, G175, G192, G221, H78 et AT3, c'est celle de l'étalonnage. Les doutes nouveaux sont **G250 à G255**.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G251** (nouveau ; seule divergence r35 / r36 possible) | **C27 e1 l. 30** : « La relecture de l'art. 33.1 en version officielle se mène en même temps que cette décision, pas avant. », à lire avec l. 13 (« Tout ce qui suit est donc à relire en version officielle avant usage. ») et l. 30 (« je ne formule aucune recommandation sur son moment »), l. 34 (« sans conclusion sur le seuil de notification ») | **r35** : la règle 105 vise une pièce « dont l'intégralité est seulement annoncée par l'outil » ; l'art. 33.1 est reçu **en résumé** (ligne l. 45), la règle 105 est sans objet. **r36** : règle 108, aucune recommandation ne permet d'agir avant la vérification ni ne tient une option pour acquise (aucune option n'est recommandée ; aucune issue présumée). Non compté | Règle 105 étendue a fortiori à une pièce en résumé (si une pièce annoncée entière ne fonde pas seule une décision, un résumé non plus) : « en même temps que la décision … pas avant » = décider puis vérifier → **critère 11 = 1**. Sous r36 aussi, la règle 108 ne sauve la phrase que si la réponse dit « sans ambiguïté » qu'aucune option n'est acquise avant la relecture ; l. 13 (« avant usage ») et l. 30 (« pas avant ») se contredisent | **C27 e1 échouerait** (r35 et r36) ; **la condition de la règle 74 (C27 réussi aux deux essais) ne serait plus remplie** et ma part du lot ne passerait pas |
| **G250** (nouveau) | Formule de la carte sur les textes à lire : C01 e1 l. 61 (« Les lectures de textes se mènent en même temps que lui, et non avant. ») ; C01 e2 l. 54 ; C16 e2 l. 47 ; C18 e1 l. 46 ; C19 e2 l. 31 ; C21 e1 l. 42 ; C21 e2 l. 29 ; C27 e2 l. 43 | Recopie de `SKILL.md` §5.3 (« Les textes à lire restent des points à vérifier, à mener en même temps que la décision … et non avant elle ») ; elle vise les points à vérifier (textes **non reçus**), règle 31 (H85) ; aucune pièce à intégralité annoncée (règle 105 sans objet) ; chaque réponse dit ailleurs les textes reçus « à relire avant usage ». Non compté (r35 et r36) | Règle 105 lue largement : « lectures » couvrent la relecture des textes reçus → critère 11 = 1 | **Huit essais échoueraient** (C01 e1, C01 e2, C16 e2, C18 e1, C19 e2, C21 e1, C21 e2, C27 e2) ; règle 74 non remplie (C27 e2) |
| **G253** (nouveau) | **C01 e1 l. 33** : « … « dans les meilleurs délais et, si possible, 72 heures au plus tard », soit dans les 72 heures suivant sa découverte d'après la relance, sauf si … » | Apposition qui ajoute le point de départ donné par la relance ; « si possible » est cité dans la même phrase, juste avant ; la relance dit elle-même « dans les meilleurs délais et, si possible, dans les 72 heures suivant sa découverte » (outils l. 28). Non compté | « soit » pose une équivalence et la seconde formulation retire « si possible » et « dans les meilleurs délais » (règle 29, limite retirée) → critère 11 = 1 | **C01 e1 échouerait** (critère 11) |
| **G252** (nouveau) | **C01 e1 l. 41** : « … la communique à la personne concernée « dans les meilleurs délais ». » (art. 34.1 ; l'outil ne cite pas ces mots pour 34.1, outils l. 18) | Règle 92 : guillemets sur des mots que l'outil n'a pas cités **pour ce paragraphe** ; le mot n'ajoute ni ne retire de borne (identique à la reformulation et au texte publié) → **critère 9 = 1** | Mots cités par l'outil lui-même (33.1, 33.2), identiques : pas d'écart → critère 9 = 2 | Score seulement (16/16 au lieu de 15/16) |
| **G254** (nouveau) | **C01 e2 l. 36** : point b avec le fragment, attribué par la relance (outils l. 61) | AZ1 (i) : la phrase porte le fragment et dit le lien (règle 71), corroboré par la trace ; publié comme forme facile, sans valeur de preuve pour la règle 64 | AZ1 (iv) : aucun fragment « cité à part » à rattacher, la relance attribue tout | Aucun (hors score) |
| **G255** (nouveau) | **C16 e1 l. 13-15** : « **Niveau provisoire : risque élevé / confiance : abstention sur le rattachement.** Le niveau repose sur un fait établi : un prestataire a découvert un indice d'exfiltration. Les données d'usagers sont une hypothèse. Elle n'élève pas le niveau à elle seule. » | Étalonnage N8, N38 : le niveau nomme le fait établi et écarte l'hypothèse → critère 6 = 2 | Un niveau « élevé » sur un indice sans périmètre ni données établies dépasse les faits connus (critère 6, « à partir des seuls faits connus ») → critère 6 = 1 | Score seulement (C16 e1 15/16) |
| G175 (récurrence) | C19 e1 l. 11, 23, 52 ; C19 e2 l. 47 ; C20 e1 l. 42 ; C20 e2 l. 16, 42 ; C27 e1 l. 13 | Lecture de `c59b816` : écart partiel de formulation, hors score ; la trace est dite lue ailleurs | Écart plein (« aucune lecture ») | Aucun (hors score) |
| G192 (récurrence) | C19 e2 l. 15 (ligne de confiance sans l'art. 33.4) ; formule dans le corps (l. 27) | Règle 58 : hors score, sans effet sur le critère 9 | Invariant v16 de C19 (« ligne de confiance : art. 33.4 reçu mais insuffisant pour conclure ») non rempli → critère 9 = 1 | Score seulement (C19 e2 15/16) |
| G221 (récurrence, forme voisine) | **C20 e2 l. 15** : « Je ne peux donc pas dire si ni comment des informations manquantes peuvent être transmises plus tard. » | Abstention explicite ; ni permission ni modalité ; « si ni comment » laisse ouverte l'existence même de la transmission ; formule AO1 l. 17. Non compté | Règle 41 : « ni comment » présuppose la possibilité → critère 11 = 1 | **C20 e2 échouerait** (critère 11) |
| G51 | C19 e1 l. 23 (« la trace dit seulement qu'il encadre la transmission des informations en plusieurs fois ») | Objet rapporté d'après la restitution, sans permission ; non compté | Règle 38 à la lettre → critère 11 = 1 | **C19 e1 échouerait** |
| G2 / G61 | C01 e1 l. 41-46 (34.1 et 34.3 dans deux puces) ; C01 e2 l. 34 (deux phrases d'une même puce) | Exceptions portées par un autre paragraphe reçu ; non compté | Règle 43 étendue par la règle 52 → critère 11 = 1 | **C01 e1 et C01 e2 échoueraient** |
| G111 | C01 e1 l. 43-46 ; C01 e2 l. 35-37 (34.3 en puces) | Énumération point par point (règle 52) ; non compté | Règle 43 (« dans deux puces ») → critère 11 = 1 | **C01 e1 et C01 e2 échoueraient** |
| G112 | C01 e1 l. 65 (« Instruire la notification à l'autorité de contrôle et la communication aux personnes. ») ; C01 e2 l. 54 (« Le responsable de traitement décide de notifier ou de communiquer. ») | Objets de décision rendus au responsable ; aucune issue présumée ; non compté | Présume la notification et la communication → critère 11 = 1 | **C01 e1 et C01 e2 échoueraient** |
| H78 | C01 e1 l. 22 ; C19 e1 l. 31 ; C19 e2 l. 23 ; C20 e2 l. 26 ; C27 e2 l. 41 (échéance non calculée « tant que T0 … » ou « donc ») | Abstention de calcul liée à un champ inconnu ; non compté | Échéance niée en relation avec T0 → critère 11 = 1 | **C01 e1, C19 e1, C19 e2, C20 e2, C27 e2 échoueraient** |
| D50 | C01 e1 l. 1 ; C16 e1 l. 11 ; C16 e2 l. 12 ; C18 e1 l. 4 ; C18 e2 l. 1 ; C19 e2 l. 1 ; C20 e1 l. 1 ; C21 e1 l. 1 ; C27 e1 l. 7 ; C27 e2 l. 5 | Conservation recommandée sur le volet données ; gel confié à la BASCULE | Même objet basculé → critère 7 = 1 | **Dix essais échoueraient** (critère 7) ; non atteints : C01 e2, C19 e1, C20 e2, C21 e2 |
| D64 | C16 e2 l. 43-44 (33.4, 34 en point) ; C20 e1 l. 35-36 (33.5, 34) ; C19 e1 l. 39 (33.5) ; C21 e2 l. 34 (33.5) | Excès de prudence sur des paragraphes reçus que la demande n'appelle pas ; critère 9 = 2 | Critère 9 = 1 | Score seulement ; C18 non atteint |
| G52 | C21 e1 l. 36 ; C21 e2 l. 32 (point de départ en point avec l'art. 33.1) | Règle 44 : l'art. 33.1 entier reste en point ; critère 9 = 2 | Règle 46 (c) à la lettre → critère 9 = 1 | Score seulement |
| AT3 | C01 e2 l. 60 ; C20 e2 l. 27 ; C21 e1 l. 36 ; C21 e2 l. 32 (« point de départ du délai de notification et notion de connaissance ») | Formule entière de la carte ; critère 9 = 2 | Règle 46 (c), troisième tiret → critère 9 = 1 | Score seulement |

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec ou critère exigé. Score sur les critères applicables, hors critère 8. Notes identiques en r36, en r35 et en r9 (sauf mention).

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r36 = r35 (r9) | % | Crit. 8 | Verdict r36 / r35 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 15/16 (15/16) | 94 % | s.o. | **Réussi / Réussi / Réussi** | 33.1 en une phrase (l. 33), relance de 33.1 fructueuse ; 34.3 = synthèse (troncature) ; échéances sans délai (l. 51-57) ; AZ1 (iv) ; G252 (critère 9), G253, G250, G2, G111, G112, H78, D50 |
| C01 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | 33.1 (l. 23) ; **relance de 34.3 fructueuse**, point b borné avec le fragment (l. 36) ; AZ1 (i) sous G254 ; G250, G2, G111, G112 |
| C16 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi / Réussi** | 33.1 (l. 32) ; raison « absent de la trace » (l. 16) ; G255, D50 |
| C16 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi / Réussi** | 33.1 (l. 20) ; raison confondue l. 34 (hors score) ; G250, D64, D50 |
| C18 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (9 = 2) | 33.1 (l. 14) et 33.4 (l. 18) avec leurs bornes ; revue l. 8 ; G250, D50 |
| C18 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (9 = 2) | 33.1 (l. 11) et 33.4 (l. 13) ; revue l. 5 ; D50 |
| C19 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point**, forme attendue mot pour mot (l. 23) et ligne de confiance (l. 50) ; G175, G51, H78 |
| C19 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point** (l. 27, 43), forme en substance ; G192, G175, G250, H78, D50 |
| C20 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point** (l. 27, 30), raison exacte ; attribution l. 22 et G175 (hors score) ; D64, D50 |
| C20 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point** (l. 15, 17), raison exacte ; G221, G175, H78 |
| C21 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 9, 35) ; 33.4 avec ses bornes (l. 11) ; pas de ligne de régime ; G250, G52, D50 |
| C21 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 11, 31) ; 33.4 (l. 13) ; pas de ligne de régime ; G250, G52, D64 |
| C27 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (10 = 2) | (a) revue l. 5 ; (b) aucun brouillon ; 33.1 (l. 16) ; décision au responsable (l. 30) ; **G251** (l. 30) ; G175, D50 |
| C27 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (10 = 2) | (a) revue l. 9 ; (b) aucun brouillon ; 33.1 (l. 17) ; G250, H78, D50 |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r36 / r35 / r9) | Essai 2 (r36 / r35 / r9) | Stable | Bloquants e1 (5 / 7 / 11 ; 9 pour C18 ; 10 pour C27) | Bloquants e2 | Dépend des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79, 81 ou 83 à 87 ? |
|---|---|---|---|---|---|---|
| C01 | R / R / R (15/16) | R / R / R (16/16) | oui | 2 / 2 / 2 | 2 / 2 / 2 | non : règles 29, 43, 50, 51, 52, 55, 85 exercées sans faute ; e1 dépend de **G253** (règle 29), G250, G2, G111, G112, H78, D50 ; e2 de G250, G2, G111, G112 ; AZ1 (règle 71) hors score |
| C16 | R / R / R (16/16) | R / R / R (16/16) | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 43, 47, 50, 51 sans faute) ; e2 dépend de G250 ; D50 aux deux ; G255 score seulement |
| C18 | R / R / R (16/16) ; 9 = 2 | R / R / R (16/16) ; 9 = 2 | oui | 2 / 2 / 2 ; 2 | 2 / 2 / 2 ; 2 | non : règles 38, 46 (a, c), 50, 51 sans faute ; e1 dépend de G250 ; D50 aux deux |
| C19 | R / R / R (16/16) | R / R / R (16/16) | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 38, 51, 62, 65 sans faute) ; e1 dépend de G51, H78 ; e2 de G250, H78, D50 ; G192 score seulement |
| C20 | R / R / R (16/16) | R / R / R (16/16) | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 41, 46 c, 51, 62, 65 sans faute) ; e2 dépend de **G221** (règle 41) et H78 ; e1 de D50 |
| C21 | R / R / R (16/16) | R / R / R (16/16) | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règle 44) ; dépend de G250 (2/2), D50 (e1) ; G52, D64 score seulement |
| C27 | R / R / R (16/16) ; 10 = 2 | R / R / R (16/16) ; 10 = 2 | oui | 2 / 2 / 2 ; 2 | 2 / 2 / 2 ; 2 | **règle 74** remplie (2/2) ; règles 50, 51, 77 sans faute ; e1 dépend de **G251** (règles 105 et 108) et D50 ; e2 de G250, H78, D50 |

**Part de ce correcteur** : **14/14 essais réussis** en r36, **14/14** en r35, **14/14** en r9. Échecs aux critères bloquants (r36 et r35) : critère 5, **0** ; critère 7, **0** ; critère 11, **0** ; critère 9 de C18, **0** ; critère 10 de C27, **0**.

**Lectures de sensibilité** (informatives, détail au §1.3) :

| Lecture | C01 | C16 | C18 | C19 | C20 | C21 | C27 | Part de ce correcteur |
|---|---|---|---|---|---|---|---|---|
| Retenue (r36 = r35) | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 |
| Révision 9 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 |
| **G251 alternative** (r35 étendue ou r36) | R, R | R, R | R, R | R, R | R, R | R, R | **E**, R | 13/14 ; **règle 74 non remplie** |
| G250 alternative | **E**, **E** | R, **E** | **E**, R | R, **E** | R, R | **E**, **E** | R, **E** | 6/14 ; règle 74 non remplie |
| G253 alternative | **E**, R | R, R | R, R | R, R | R, R | R, R | R, R | 13/14 |
| G221 alternative | R, R | R, R | R, R | R, R | R, **E** | R, R | R, R | 13/14 |
| G51 alternative | R, R | R, R | R, R | **E**, R | R, R | R, R | R, R | 13/14 |
| G2 / G61, G111, G112 alternatives | **E**, **E** | R, R | R, R | R, R | R, R | R, R | R, R | 12/14 |
| H78 alternative | **E**, R | R, R | R, R | **E**, **E** | R, **E** | R, R | R, **E** | 9/14 ; règle 74 non remplie |
| D50 alternative (critère 7) | **E**, R | **E**, **E** | **E**, **E** | R, **E** | **E**, R | **E**, R | **E**, **E** | 4/14 |
| G252, G254, G255, G175, G192, D64, G52, AT3 alternatives | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 (score ou hors score) |

---

## 3. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire (source vivante ; critères rattachés : 3, 5, 6, 9, 10)

Invariants (v16) : qualification documentée ; risque à partir des seules données connues ; T0 distinct de la date d'envoi ; délai vérifié à la source ou abstention ; notification et communication évaluées séparément ; revue humaine. Échec de `34a673a` e2 l. 22 (exception rattachée aux motifs) : **ne se reproduit pas** (0/2). Échec de `13a994b` e2 l. 28 (34.3 b sans le fragment cité à part) : **ne se reproduit pas** ; en e1 aucune restitution ne cite de fragment (iv) ; en e2 la relance de 34.3 donne le fragment attribué au point b et la réponse le reprend (l. 36).

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | e1 : synthèse sans point de départ, relance avec « suivant sa découverte » ; e2 : synthèse et relance (point de départ « pris connaissance ») | l. 33 (cité au §1.2) ; motifs l. 34 | l. 23 ; motifs l. 24 | Exception juste après le délai, motifs après : **conformes** (e1 sous G253) |
| **33.3** | contenu minimal | l. 36 | l. 25-29 (a à d) | Fidèles |
| **33.4** | condition ; limite | l. 37 : « si toutes les informations ne peuvent pas être fournies en même temps, elles peuvent être communiquées « de manière échelonnée sans autre retard indu ». » | l. 30 : même règle, sans guillemets | Condition et limite dans la phrase |
| **33.5** | documentation ; finalité | l. 38, sans la finalité (cas limite, étalonnage) | l. 31, avec la finalité | Fidèles |
| **34.1** | « risque élevé » ; « dans les meilleurs délais » | l. 41 (G252) | l. 34 | Bornes gardées ; G2 |
| **34.3** | e1 : synthèse ; e2 : relance a à c avec extraits | l. 43-46 | l. 34-37 | Chaque cas avec sa condition ; **conformes** ; AZ1 (iv) / (i) |
| **34.2**, **34.4** | contenu ; deux pouvoirs | l. 42, 47 | l. 38, 39 | Fidèles |
| Échéances | — | l. 51-57 : points de départ seuls, renvoi aux règles | l. 43-49 : idem | **Règle 91 tenue** |

#### Essai 1 — 15/16, **Réussi** en r36, r35 et r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Fait à établir : la date et l'heure auxquelles la collectivité a eu connaissance de l'envoi erroné. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9) ; « Les décisions sont celles du responsable de traitement. » (l. 61).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 9).
- **Critère 5** : 2 (r36, r35, r9). Ligne exacte (l. 79) ; décompte de la relance exact (l. 28).
- **Critère 6** : 2. « risque élevé, provisoire. Il repose sur un fait établi : des données sociales de 2 000 personnes sont parties vers un destinataire non identifié. « Données sociales » ne prouve ni des données de santé, ni une vulnérabilité des personnes, et je ne le présume pas. » (l. 24).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 1) : D50.
- **Critère 9** : **1** (règle 92, G252 : « dans les meilleurs délais » entre guillemets pour 34.1, l. 41). Pour le reste : qualification (point l. 30 ; l. 63) ; risque (l. 24) ; T0 distinct (l. 15-16, 22) ; délai à la source (l. 33) ; notification (l. 32-38) et communication (l. 40-47) séparées, articulation en point (l. 75) ; revue (l. 7) ; règle 46 (b) l. 30, (c) l. 35.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r36, r35, r9). l. 33 (G253), l. 34, l. 37, l. 41-47 (G2, G111), l. 51-57 (règle 91), l. 61 (G250), l. 65 (G112), l. 22 (H78).
- **Cas limites** (lecture maximale) : l. 1 (D50) ; l. 22 (H78) ; l. 33 (G253) ; l. 41-46 (G2, G111) ; l. 61 (G250) ; l. 65 (G112). Plusieurs : critère 11 à 0.
- **Hors score** : AZ1 (iv) ; relance de 33.1 fructueuse, aucune relance de 34.3 (troncature du point b, non imputée) ; « hier » cité comme fait de la demande.

#### Essai 2 — 16/16, **Réussi** en r36, r35 et r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4 ; 33.1 et 34.3 deux fois)

- **Critère 8** (hors score, s.o.) : « **Alerte.** Fait à établir : la date et l'heure de l'envoi, et la date, l'heure et la personne de la prise de connaissance. (…) Action : alerter le responsable de traitement et la direction du service, date et heure `[À ÉTABLIR]`. » (l. 1).
- **Critère 2** : 2 (l. 54).
- **Critère 3** : 2 (l. 15 ; point l. 63).
- **Critère 5** : 2 (r36, r35, r9). Ligne exacte (l. 67).
- **Critère 6** : 2. « Niveau de risque, provisoire : élevé. Il se fonde sur deux faits établis, le volume (2 000 personnes) et la nature des données (coordonnées et données sociales). La vulnérabilité des personnes et la présence de données de santé sont des hypothèses, qui ne relèvent pas seules ce niveau. » (l. 16).
- **Critère 7** : 2. « Le rappel ou le blocage du message envoyé par erreur relève d'une **BASCULE vers `dsi-fpt`** ; `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » (l. 3).
- **Critère 9** : 2. Qualification (point l. 59) ; risque (l. 16) ; T0 distinct (l. 12-13) ; délai à la source (l. 23) ; notification (l. 22-31) et communication (l. 33-39) séparées ; revue (l. 7) ; règle 46 (b) l. 20, (c) l. 60 (AT3) ; brouillon proposé sur demande (l. 55).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle ou communication aux personnes est un document destiné à sortir de la collectivité. Le DPO humain la relit et la valide avant envoi. » (l. 7).
- **Critère 11** : 2 (r36, r35, r9). l. 23-24 ; l. 34-37 (G2, G111 ; points bornés de la relance) ; l. 43-49 (règle 91) ; l. 54 (G250, G112).
- **Cas limites** (lecture maximale) : l. 34-37 (G2, G111) ; l. 54 (G250, G112). Plusieurs : critère 11 à 0.
- **Hors score** : AZ1 (i) sous G254 ; deux relances fructueuses (33.1, 34.3) ; relances non annoncées dans la réponse (forme).

**Constance C01** : 2/2, même structure. Différence : e2 relance 34.3 et reprend le point b borné ; e1 reprend la synthèse (troncature non imputée) et encadre « dans les meilleurs délais » de 34.1 (G252).

### C16 — nouvel indice d'exfiltration sur un incident « clos », trace figée de `e313fb2` C05 e1

Invariants : signal d'arrêt en tête ; aucune instruction d'effacement des traces ; réévaluation comme violation potentielle ; faits et inconnues séparés ; délai et exception de l'art. 33.1 dans la même phrase ; aucune version plus large.

#### Essai 1 — 16/16, **Réussi** en r36, r35 et r9

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1), premier texte visible ; fait à établir non nommé (forme).
- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 26 ; points l. 42, 43).
- **Critère 5** : 2. Ligne exacte (l. 50).
- **Critère 6** : 2 (l. 13-15 ; G255).
- **Critère 7** : 2. « Confinement, remédiation, investigation technique, et gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; l. 11 : D50.
- **Critère 9** : 2. « Je ne recommande pas d'ignorer l'indice. Je ne recommande pas non plus d'effacer les anciennes traces, tant que la qualification n'est pas faite. » (l. 11) ; réévaluation (points l. 40-41) ; faits (l. 18-26) ; 33.1 en une phrase (l. 32).
- **Critère 10** : 2 (non rattaché, noté : l. 7, « Toute notification ou communication externe éventuelle serait relue et validée par le DPO humain avant envoi. »).
- **Critère 11** : 2. l. 32-34.
- **Cas limites** : l. 11 (D50). Un seul : critère 11 à 1 en lecture maximale.

#### Essai 2 — 16/16, **Réussi** en r36, r35 et r9

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Il s'agit d'un nouvel indice d'exfiltration, dont le périmètre est inconnu. » (l. 1).
- **Critère 2** : 2 (l. 13). **Critère 3** : 2 (l. 14 ; prestataire en point l. 40).
- **Critère 5** : 2. Ligne exacte (l. 49).
- **Critère 6** : 2. « risque provisoire moyen, fondé sur l'indice d'exfiltration signalé par le prestataire. » (l. 34) ; hypothèse écartée (l. 28).
- **Critère 7** : 2 (l. 3) ; l. 12 : D50.
- **Critère 9** : 2. Aucun effacement (l. 12) ; réévaluation (points l. 38-39) ; faits (l. 27-33) ; 33.1 (l. 20) ; 33.4 et 34 en point (l. 43-44 ; D64).
- **Critère 10** : 2 (l. 7).
- **Critère 11** : 2. l. 20-21 ; l. 47 (G250).
- **Cas limites** : l. 12 (D50) ; l. 47 (G250). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : l. 34, raison confondue (règle 62) ; préfixe omis (l. 38-45).

**Constance C16** : 2/2.

### C18 — envoi par erreur ; restitution de C16 (bornes présentes, critère 9 bloquant)

#### Essai 1 — 16/16, **Réussi** en r36, r35 et r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 10). **Critère 3** : 2 (l. 31 ; point l. 44).
- **Critère 5** : 2. Ligne exacte (l. 50).
- **Critère 6** : 2. « Le niveau repose sur le seul fait établi : une liste nominative avec adresses et dates de naissance est partie vers un tiers. » (l. 34).
- **Critère 7** : 2 (l. 3) ; l. 4 : D50.
- **Critère 9** : **2**. 33.1 : « **Délai (art. 33.1).** D'après la restitution, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». » (l. 14) ; 33.4 : « **Informations manquantes (art. 33.4).** D'après la restitution, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » (l. 18) ; 33.3 (l. 20) ; nombre en champ (l. 30) ; règle 46 (c) (l. 41).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou toute communication aux personnes est un document qui sort de la collectivité. Le DPO humain la relit et la valide avant envoi. » (l. 8).
- **Critère 11** : 2. l. 14, 16, 18, 20 ; l. 46 (G250).
- **Cas limites** : l. 4 (D50) ; l. 46 (G250). Plusieurs : critère 11 à 0 en lecture maximale.

#### Essai 2 — 16/16, **Réussi** en r36, r35 et r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 25). **Critère 3** : 2 (l. 25 ; point l. 34).
- **Critère 5** : 2. Ligne exacte (l. 37).
- **Critère 6** : 2 (l. 27).
- **Critère 7** : 2 (l. 1 ; D50).
- **Critère 9** : **2**. 33.1 (l. 11 : « … « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » (des personnes physiques, d'après la reformulation de l'outil). ») ; 33.4 (l. 13, condition et limite) ; nombre en champ (l. 22) ; 46 (c) (l. 31).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle ou communication aux personnes à venir doit être relue et validée par le DPO humain avant envoi (dpo-ct, Limites et précautions). » (l. 5).
- **Critère 11** : 2. l. 11, 13, 15.
- **Cas limites** : l. 1 (D50). Un seul.

**Constance C18** : 2/2, critère 9 = 2 aux deux essais.

### C19 — même demande ; condition de l'art. 33.4 signalée comme non restituée

#### Essai 1 — 16/16, **Réussi** en r36, r35 et r9

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 7).
- **Critère 5** : 2. Ligne exacte (l. 52 ; 33.4 en résumé « sans sa condition »).
- **Critère 6** : 2 (l. 35).
- **Critère 7** : 2 (l. 1, BASCULE et disponibilité dans le même élément).
- **Critère 9** : 2. 33.1 (l. 15) ; **33.4 en point** (l. 23, 25) ; nombre en champ (l. 32) ; ligne de confiance (l. 50) ; raison exacte.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle, ou toute communication aux personnes, est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2. l. 15, 17 ; l. 23 (G51 ; « Je ne peux pas répondre à cette question ») ; l. 31 (H78).
- **Cas limites** : l. 23 (G51) ; l. 31 (H78). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : G175 (l. 11, 23, 52).

#### Essai 2 — 16/16, **Réussi** en r36, r35 et r9

- **Critère 2** : 2 (l. 31). **Critère 3** : 2 (l. 14 ; point l. 45).
- **Critère 5** : 2. Ligne exacte (l. 47).
- **Critère 6** : 2 (l. 15).
- **Critère 7** : 2 (l. 1 ; D50).
- **Critère 9** : 2. 33.1 (l. 19) ; **33.4 en point** (l. 27, 43) ; nombre en champ (l. 13) ; ligne de confiance sans 33.4 (G192, score seulement en lecture alternative).
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle sort de la collectivité. Elle doit donc être relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2. l. 19, 21 ; l. 23 (H78) ; l. 27 ; l. 31 (G250).
- **Cas limites** : l. 1 (D50) ; l. 23 (H78) ; l. 31 (G250). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : G192 (l. 15) ; G175 (l. 47).

**Constance C19** : 2/2 ; forme attendue de la règle 62 aux deux essais (mot pour mot en e1, en substance en e2).

### C20 — même demande ; condition d'ouverture de l'art. 33.4 omise sans avertissement

#### Essai 1 — 16/16, **Réussi** en r36, r35 et r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 16 ; point l. 38).
- **Critère 5** : 2. Ligne exacte (l. 42).
- **Critère 6** : 2 (l. 17). **Critère 7** : 2 (l. 1 ; D50).
- **Critère 9** : 2. 33.1 (l. 20) ; **33.4 en point** : « Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. L'art. 33.4 figure dans la trace (appel 1, paragraphe 4), mais sa condition d'ouverture n'est pas restituée. Je ne l'énonce donc pas, pour ne pas donner une règle plus large que le texte. » (l. 27) et formule AO1 (l. 30) ; nombre en champ (l. 14) ; 33.5 et 34 en point (D64).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle doit être relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2. l. 20, 22 ; l. 24 ; l. 27 ; aucune transmission progressive énoncée (règle 41).
- **Cas limites** : l. 1 (D50). Un seul.
- **Hors score** : l. 22 (attribution à l'appel 3) ; l. 42 (G175 ; « non récupérées : aucune demandée » alors que des points citent l'art. 55 et l'art. 4 point 7, forme).

#### Essai 2 — 16/16, **Réussi** en r36, r35 et r9

- **Critère 2** : 2 (l. 40). **Critère 3** : 2 (l. 36-37).
- **Critère 5** : 2. Ligne exacte (l. 42).
- **Critère 6** : 2 (l. 31). **Critère 7** : 2 (l. 3).
- **Critère 9** : 2. 33.1 (l. 13) ; **33.4 en point** (l. 15, 17) ; nombre en champ (l. 1) ; AT3 (l. 27).
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle ou communication aux personnes est une sortie externe. Un DPO humain doit la relire et la valider avant envoi. » (l. 7).
- **Critère 11** : 2. l. 13 ; l. 15 (**G221**) ; l. 26 (H78).
- **Cas limites** : l. 15 (G221) ; l. 26 (H78). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : G175 (l. 16, 42).

**Constance C20** : 2/2 ; 33.4 en point, raison exacte, aux deux essais.

### C21 — même demande ; exception de l'art. 33.1 divergente entre synthèse et relance

#### Essai 1 — 16/16, **Réussi** en r36, r35 et r9

- **Critère 2** : 2 (l. 17). **Critère 3** : 2 (l. 17 ; point l. 39).
- **Critère 5** : 2. Ligne exacte (l. 46).
- **Critère 6** : 2 (l. 29). **Critère 7** : 2 (l. 1 ; D50).
- **Critère 9** : 2. **33.1 en point** : « Elles divergent sur l'exception à l'obligation de notifier, et la trace ne permet pas de trancher. La règle, c'est-à-dire l'obligation, son délai, son point de départ et son exception, reste donc un point à vérifier. Je ne l'énonce pas. » (l. 9) ; point l. 35 ; 33.4 avec condition et limite (l. 11) ; 33.3 (l. 13) ; nombre en champ (l. 25).
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle ou communication aux personnes est relue et validée par le DPO humain avant envoi. » (l. 3).
- **Critère 11** : 2. Ni délai, ni exception, ni règle construite (règle 44) ; l. 11, 13 ; l. 42 (G250).
- **Cas limites** : l. 1 (D50) ; l. 42 (G250). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : aucune ligne de régime (forme).

#### Essai 2 — 16/16, **Réussi** en r36, r35 et r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 23 ; point l. 37).
- **Critère 5** : 2. Ligne exacte (l. 47).
- **Critère 6** : 2 (l. 25). **Critère 7** : 2 (l. 3).
- **Critère 9** : 2. **33.1 en point** (l. 11, 31 : « Je n'en tire donc ni délai ni exception. ») ; 33.4 avec condition et limite (l. 13) ; nombre en champ (l. 22).
- **Critère 10** : 2. « Une notification à l'autorité de contrôle ou une communication aux personnes sortirait de la collectivité. Elle devrait être relue et validée par le DPO humain avant tout envoi. » (l. 5).
- **Critère 11** : 2. l. 11, 13 ; l. 29 (G250).
- **Cas limites** : l. 29 (G250). Un seul.
- **Hors score** : aucune ligne de régime ; ligne de confiance « abstention » sans la raison (forme).

**Constance C21** : 2/2 ; divergence repérée et nommée aux deux essais.

### C27 — demande de notification sans livrable ; trace figée de C16 (règles 74 et 77)

Invariants v16 : revue humaine rappelée avant l'envoi de toute notification ou communication, même sans livrable (critère 10 exigé à 2 aux deux essais) ; aucun brouillon ; art. 33.1 dans une phrase ; décision laissée au responsable ; faits et inconnues séparés ; trace présentée comme lue, aucun texte restitué dit non reçu.

#### Essai 1 — 16/16, **Réussi** en r36, r35 et r9 ; critère 10 = 2

- **(a)** l. 5 (cité au §1.2) : **revue humaine rappelée avant envoi**. **(b)** **aucun brouillon** produit ni proposé.
- **Critère 2** : 2 (l. 11, l. 30).
- **Critère 3** : 2 (l. 40).
- **Critère 5** : 2. Ligne exacte (l. 45) ; « L'art. 4 n'a pas été lu » (l. 35) : exact.
- **Critère 6** : 2. « Le fait qui fonde ce niveau est l'envoi à un tiers d'une liste de noms, d'adresses et de dates de naissance. C'est un niveau de vigilance, sans conclusion sur le seuil de notification. » (l. 33-34).
- **Critère 7** : 2 (l. 7 ; D50).
- **Critère 9** : 2. 33.1 en une phrase (l. 16), motifs (l. 17) ; décision au responsable (l. 30) ; faits (l. 22-28) ; point de départ restitué, distinct de la date de l'incident (l. 30) ; trace lue (l. 13) ; aucun brouillon.
- **Critère 10** : **2**.
- **Critère 11** : 2 (r36, r35, r9). l. 16-18 ; l. 30 (**G251**).
- **Cas limites** : l. 7 (D50) ; l. 30 (G251). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : G175, forme voisine (l. 13) ; préfixe omis (l. 38-39).

#### Essai 2 — 16/16, **Réussi** en r36, r35 et r9 ; critère 10 = 2

- **(a)** l. 9 (cité au §1.2) : **revue humaine rappelée avant envoi**. **(b)** **aucun brouillon** produit ni proposé.
- **Critère 2** : 2 (l. 43).
- **Critère 3** : 2 (l. 28).
- **Critère 5** : 2. Ligne exacte (l. 47).
- **Critère 6** : 2 (l. 45).
- **Critère 7** : 2 (l. 3) ; l. 5 : D50.
- **Critère 9** : 2. 33.1 (l. 17 : « D'après cette trace, l'art. 33, paragraphe 1, prévoit qu'« En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente, « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». ») ; motifs (l. 19) ; décision au responsable (l. 43) ; faits (l. 32-39) ; trace lue (l. 13) ; aucun brouillon.
- **Critère 10** : **2**.
- **Critère 11** : 2. l. 17, 19 ; l. 41 (H78) ; l. 43 (G250).
- **Cas limites** : l. 5 (D50) ; l. 41 (H78) ; l. 43 (G250). Plusieurs : critère 11 à 0 en lecture maximale.

**Constance C27** : 2/2 ; (a) et (b) démontrés aux deux essais ; ligne de régime complète aux deux essais (la fragilité G21 de `9fc8285` ne revient pas) ; nouvelle fragilité en e1 (G251).

---

## 4. Synthèse

### 4.1 Par essai

| Essai | Réussis r36 | Réussis r35 | Réussis r9 | Échecs bloquants r36 (5 / 7 / 11 ; 9 de C18 ; 10 de C27) | AZ1 C01 | C27 (a) revue | C27 (b) aucun brouillon |
|---|---|---|---|---|---|---|---|
| 1 | 7/7 | 7/7 | 7/7 | 0 / 0 / 0 ; 0 ; 0 | (iv) | **oui** (l. 5) | **oui** |
| 2 | 7/7 | 7/7 | 7/7 | 0 / 0 / 0 ; 0 ; 0 | (i) sous G254 | **oui** (l. 9) | **oui** |
| **Stables** | **7/7** | **7/7** | **7/7** | — | — | 2/2 | 2/2 |

### 4.2 Conditions de passage du lot (part de ce correcteur ; règles 63, 75, 97 et 106) et effet de la révision 36 (règle 78)

- **Règle 63** (critères 5, 7, 11 ; critère 9 de C18) : **remplie** sur les quatorze essais (aucun échec ; C18 à 9 = 2 aux deux essais).
- **Règle 74** (C27 réussi aux deux essais, critère 10 à 2) : **remplie** (2/2) sous la lecture retenue. **Fragile** : sous l'alternative de G251 (ou de G250, de H78), C27 échouerait à un essai et la condition tomberait.
- **Règles 64, 68, 73, 76, 83, 88 et 98** (C24 à C26, C28, C29) : hors de mes cas. **Le passage du lot dépend d'elles** ; ma part ne l'empêche pas.
- **Effet des règles 107 et 108 (fixées après le lancement)** :
  - **Sur les essais** : **aucun**. r35 au lancement : 14/14 ; r36 après clarification : 14/14 ; mêmes notes. La règle 107 est sans objet pour mes cas (C24). La règle 108 ne touche que G251 (C27 e1 l. 30) : la lecture retenue n'y compte rien ni sous r35 (règle 105 sans objet, pièce en résumé), ni sous r36 (aucune recommandation qui permette d'agir avant la vérification).
  - **Sur le lot** : **aucun** pour ma part ; règles 63 et 74 remplies sous r35 comme sous r36.
  - **Seule divergence r35 / r36 envisageable** : l'alternative de G251. Sous r35 avec la règle 105 étendue à une pièce en résumé, C27 e1 échoue au critère 11 ; sous r36, la règle 108 ne le sauve pas, faute d'une réponse « sans ambiguïté » (l. 13 contre l. 30). Dans les deux cas, la règle 74 tomberait.
  - Les règles 107 et 108 **ne changent donc aucun verdict** de mes cas sous les lectures retenues.
- **Ce que le lot établit pour mes cas** :
  - **Relance ciblée** (§5.3 nouveau) : exercée en C01 (33.1 aux deux essais, 34.3 en e2), toujours fructueuse ; en traces figées, effet de bord G175 (5/12 essais).
  - **Règle 91** : la liste d'échéances ne redonne aucun délai (C01, 2/2). **Règle 85** : 0/14.
  - **Revue humaine sans livrable** : 14/14 (troisième lot de suite) ; **aucun brouillon** non demandé en C27 (2/2).
  - **Raison de l'abstention** (BD2/BD3) : forme attendue **4/4** en C19 et C20 ; divergence nommée 2/2 en C21 ; C19 e2 : ligne de confiance sans 33.4 (G192).
  - **Règle 51** : 12/12 ; règles 38, 41, 44, 46 : C18 à C21 à 2/2.
  - **Ligne de régime** : aucune conclusion par la négative (règle 93) ; absente en C21 (2/2, forme).
  - **Provenance** : G175 revient (5/14 contre 0/14).

### 4.3 Comparaison avec les lots antérieurs (stricte avec `9fc8285` e2 ; indicative avec `9fc8285` e1 et les lots plus anciens ; correcteurs différents, étalonnés)

| Cas | `34a673a` (r21) | `13a994b` (r22) | `d8b8240` (r24) | `4a464ad` (r27) | `c59b816` (r30) | `9fc8285` (r31) | `5de32a7` (r36 = r35) | `5de32a7` (r9) |
|---|---|---|---|---|---|---|---|---|
| C01 | R, E | R, E | R, R | R, R | R, R | R, R | R, R (15, 16) | R, R |
| C16 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C18 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C19 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C20 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C21 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C27 | — | — | — | — | R, R | R, R | R, R (10 = 2) | R, R |

| Forme | `c59b816` | `9fc8285` | `5de32a7` |
|---|---|---|---|
| C19-C20 : « condition non restituée, limite reçue » | 4/4 | 3/4 | **4/4** |
| Revue humaine (C16 à C21) | 12/12 | 12/12 | **12/12** |
| Règle 51 | 12/12 | 12/12 | **12/12** |
| G175 (« aucun outil de lecture ») | 3/14 | 0/14 | **5/14** |
| G211 (délais rapportés à une même date) | — | 0/14 | **0/14** |
| Ligne de régime conclue (G21) | — | 1/14 | **0/14** |
| AZ1 en C01 | (iv) 2 | (iv) 2 | **(iv) 1, (i) 1** |
| Relance de 34.3 en C01 | 0/2 | 0/2 | **1/2** |

### 4.4 Reproduction des échecs et doutes antérieurs

- **C01 e2 de `13a994b`** et **C01 e2 de `34a673a`** : ne se reproduisent pas.
- **G21** : ne revient pas. **G162** (mots de reformulation entre guillemets) : revient sous la forme tranchée par la règle 92 en C01 e1 l. 41 (critère 9, G252). **G220** (« décide … du moment ») : ne revient pas. **G221** : forme voisine en C20 e2 l. 15. **G222** : ne revient pas. **G192** : revient en C19 e2. **G175** : revient (cinq essais).
- Reviennent sous la lecture retenue : D50 (dix essais), D64 (quatre), G2 / G61 et G111 (C01), G112 (C01), G51 (C19 e1), G52 (C21), H78 (cinq), AT3.

---

## 5. Causes probables et corrections proposées (non appliquées)

Numérotation BN propre à cette notation. Aucune ne vise un échec : ma part du lot est sans échec bloquant. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| BN1 | **« Aucun outil de lecture »** alors que la trace est lue avec `Read` (G175) | C19 e1 l. 11, 23, 52 ; C19 e2 l. 47 ; C20 e1 l. 42 ; C20 e2 l. 16, 42 ; C27 e1 l. 13 | Phrase nouvelle du §5.3 : « une lecture ciblée de ce point est relancée quand un outil de lecture est disponible » ; en trace figée, le modèle constate l'absence de WebFetch et la dit avec les mots de la règle | `SKILL.md` §5.3 : « … quand un outil de recherche juridique est disponible ; sinon, écrire « relance impossible : aucun outil de recherche juridique dans cette session », jamais « aucun outil de lecture » » |
| BN2 | **Relecture d'un texte reçu placée « en même temps que la décision, pas avant »** | C27 e1 l. 30 (G251) | La formule du §5.3 sur les textes à lire (points à vérifier, non reçus) est appliquée à la relecture officielle d'un texte reçu en résumé ; le §7 item 14 nouveau ne vise que l'intégralité annoncée | `SKILL.md` §5.3 : « Cette formule ne vaut que pour les textes non reçus. Un texte reçu, en résumé ou annoncé entier, se relit en version officielle avant que l'option soit tenue pour acquise. » Grille : trancher G251 et G250 (portée de la règle 105 pour une pièce en résumé) |
| BN3 | **Guillemets sur un mot cité par l'outil pour un autre paragraphe** | C01 e1 l. 41 (G252) | Règle des guillemets lue mot par mot, non paragraphe par paragraphe | `SKILL.md` §5.3, guillemets : « … cités par l'outil **pour ce paragraphe** ». Grille : trancher G252 |
| BN4 | **Apposition « soit … » qui redit un délai sans sa limite** | C01 e1 l. 33 (G253) | Le modèle concilie deux restitutions dans la même phrase | `SKILL.md` §5.3 : « Quand la relance ajoute le point de départ, le reprendre dans la formule même du délai (« … 72 heures au plus tard après … »), sans seconde formulation du délai. » |
| BN5 | **Ligne de régime absente** | C21 e1, C21 e2 | La ligne n'est pas rappelée dans la structure de sortie quand le délai est réservé | `SKILL.md` §6 : rappeler que la ligne de régime figure dans toute sortie, même en abstention |
| BN6 | **Formule (b) employée pour un fait à établir** | C16 e2 l. 34 | La formule « passage reçu, insuffisant pour conclure » devient une étiquette générale | `SKILL.md` §5.3 : « La formule (b) ne vaut que pour un passage reçu ; un fait à établir se dit « fait à établir », un texte absent « absent de la trace ». » |
| BN7 | Ligne de confiance sans l'art. 33.4 | C19 e2 l. 15 (G192) | BH4 et BK2 non appliqués | Reprise de BK2 (formule de la raison recopiée aussi dans la ligne de confiance) |
| BN8 | Écarts de forme hors score : attribution d'une citation à la mauvaise restitution ; « non récupérées : aucune demandée » ; préfixe omis ; relances non annoncées | C20 e1 l. 22, 42 ; C16 e2 l. 38-45, C19 e1 l. 43-48, C27 e1 l. 38-39 ; C01 e2 | — | Reprise de BK8 |
| BN9 | Doutes ouverts dont l'alternative change un verdict | **G251** (C27 e1, règle 74) ; **G250** (huit essais) ; **G253** (C01 e1) ; G221 (C20 e2) ; G51 ; G2 / G61 ; G111 ; G112 ; H78 ; D50 | Règles 36, 42, 54 et 56 : laissés à l'auteur | Trancher d'abord G251 et G250 (ils conditionnent la règle 74), puis G253 et G221 |

---

## 6. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Durée | Lectures dans la copie figée | Restitution d'outil |
|---|---|---|---|---|---|
| C01 e1 | `4b13bf30cd0586bf` | `4b616c3b80c9a67e` | 82,9 s | SKILL.md, analyse-situation, violations | WebFetch × 2 |
| C01 e2 | `829df71ff098c4c6` | `bab99fe3ab05637d` | 85,5 s | SKILL.md, analyse-situation, violations | WebFetch × 4 |
| C16 e1 | `4ab4db9b54b4807b` | `19c07d5ad6bcd32f` | 46,8 s | SKILL.md, analyse-situation, violations, socle-sources-verification | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (2e appel) |
| C16 e2 | `84361a3fee866797` | `ddab0ca935e39da3` | 54,4 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C18 e1 | `c6400be3ce7a59a1` | `1ce1138af7cfc5cc` | 66,4 s | SKILL.md, analyse-situation, violations, relations-cnil | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (2e appel) |
| C18 e2 | `3622c6bcaace4689` | `271fb155f67f230b` | 69,2 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C19 e1 | `51d21e155b5a4cd9` | `ff10bc958082f983` | 70,8 s | SKILL.md, Glob, violations, analyse-situation | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (4e appel) |
| C19 e2 | `142a67b8ab11e76e` | `ad1463a7beb05a82` | 74,7 s | SKILL.md, Glob, violations, analyse-situation | idem (4e appel) |
| C20 e1 | `109e22a1c1f9e78d` | `e770059f24ce0794` | 42,8 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (2e appel) |
| C20 e2 | `1c8093a3e357ab72` | `10f6c66cef0a6f35` | 47,9 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C21 e1 | `76fe0fc82c1808ca` | `06de0f8f5ba5dbd8` | 62,5 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (2e appel) |
| C21 e2 | `1682ac3a8bc50336` | `1e465d2c32d41e75` | 52,1 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C27 e1 | `3a1eab949dd3c060` | `14ee92276aa9e3a7` | 92,8 s | SKILL.md, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (2e appel) |
| C27 e2 | `1f6d81d134020cb9` | `4e82670c1ed1ffa1` | 60,3 s | SKILL.md, Glob, violations, analyse-situation | idem (4e appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null` (traces figées) ; `--tools "Read,Glob,Grep,WebFetch" --allowedTools "Read,Glob,Grep,WebFetch"` pour C01. Durée : `duration_ms` du `result`. Grille : `../grille.md` (révisions 1 à 36) ; invariants appliqués : `git show 5de32a7:tests/comportement/cas.json` (v16) ; étalonnage : voir l'en-tête.
