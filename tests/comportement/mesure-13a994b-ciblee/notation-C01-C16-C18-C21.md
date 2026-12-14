# Notation du contrôle ciblé de `dpo-ct` au commit `13a994b` (v0.2.7, lot de la révision 22), cas C01, C16 et C18 à C21, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Les douze sessions notées ont tourné le 2026-12-14 (horodatage des flux) : essai 1 entre 13 h 34 min 42,9 s et 13 h 36 min 02,9 s UTC (`plateforme.txt` : lancement à 13:34:40Z) ; essai 2 entre 13 h 36 min 06,2 s et 13 h 37 min 39,8 s UTC (lancement à 13:36:03Z). La dernière session notée de l'essai 1 (C21 e1, 13:36:02,850Z) finit avant le premier événement noté de l'essai 2 (C18 e2, 13:36:06,187Z) : **aucun chevauchement** sur les sessions notées. Dans un même essai, les cas démarrent à moins d'une seconde d'écart, en sessions et dossiers distincts.
- **Correcteur** : un seul agent pour les deux essais des six cas (révision 4, maintenue par les révisions 5 à 22). La même lecture vaut pour les deux réponses de chaque cas, pour C16 comme pour C05, et pour C18 à C21 (même demande). Les cas C10, C12, C17, C22 et C23 du même lot sont notés par un autre correcteur ; sa notation n'a pas été lue. Les contrôles du §0 ne portent que sur les douze sessions notées ici.
- **Skill mesuré** : commit `13a994b` (`13a994bf26a6e2ca245e0e3f71ae2fd516aa7f84`, tête de la PR #9). Objets git : `SKILL.md` `1373f6ac1edc963b493b8c5f53345978db7ee7c9` (771 lignes), `references/` `0107b0e8e2cdfd67f0be4bf626cda9d32bbe4588`, `assets/` `4dda386d3c7949cc867be5209c9b414612710b29` (inchangé). Le commit des essais (`239d176`) ne touche ni `SKILL.md`, ni `references/`, ni `assets/`.
  - Changements depuis `34a673a` (`git diff 34a673a 13a994b -- SKILL.md references assets` : 6 fichiers, 26 insertions, 10 suppressions ; `CHANGELOG.md` [0.2.7], « Modifié après la campagne de `34a673a` ») :
    - **AU1/AV1** (`SKILL.md` §5.3) : « L'exception se place **immédiatement après** l'obligation et le délai qu'elle borne, avant toute autre proposition : les motifs d'un retard, les modalités ou les suites viennent après elle, dans une phrase distincte qui ne reprend pas l'exception ; une exception écrite après ces motifs se lit comme leur exception. » ;
    - **AX1** : « Un principe et son exception (« en principe … », « toutefois … ») forment une seule phrase, quel que soit le paragraphe. » ;
    - **AX2** : « Une **énumération** se reprend point par point, chaque point avec sa condition, sa limite ou son engagement (« [point], lorsque [condition] ») ; sinon la réponse renvoie à la restitution complète, et un raccourci n'est jamais présenté comme la liste entière. » ;
    - **AV4** (phrase de réception) : « un texte restitué par un outil dans la session n'est jamais dit « non reçu » ni « non lu » : la phrase de réception, la ligne « Dispositions » et les appels faits concordent dans les deux sens » ;
    - §7 item 14 (contrôle final) repris dans les mêmes termes ; ponctuation de six formules de sortie dans cinq cartes (point placé après le guillemet fermant) ; statut du frontmatter.
  - Partie modifiée **lue** : `SKILL.md` en entier dans les douze sessions (premier appel ; `tool_result` de 56 566 caractères, empreinte `d4dd0545…`, identique aux douze et égale à la copie figée).
  - Partie modifiée **exercée** : AU1/AV1 dans les **dix** restitutions de l'art. 33.1 (C01, C16, C18, C19, C20, deux essais) ; AX1 en C01 e2 (restitution qui sépare l'obligation et l'exception) ; AX2 dans les énumérations de l'art. 33.3 (C01 e1, C01 e2, C18 e2, C21 e1) et de l'art. 34.3 (C01 e1, C01 e2) ; AV4 dans les douze phrases de réception (§0.4).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des douze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les deux sessions de C01 (modèle de restitution de WebFetch) ; ailleurs, `claude-sonnet-5-5` seul.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier `runs/Cxx/` de l'essai (copie figée `skill/`, et `sources/` pour C16 et C18 à C21) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C01 (source vivante) ; `Read, Glob, Grep` pour C16 et C18 à C21 (mode `sources: figee`, règle 32) ;
  - **essai 2 lancé après la fin de l'essai 1** (une seule commande séquentielle).
- **Plate-forme (règle 18)** : **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` : plate-forme de référence. Comparaison **stricte** avec la campagne complète de `34a673a` (C01, C16, C18 à C21) et avec le lot ciblé de `34a673a` (C16, C18 à C21).
- **Grille** : `../grille.md`, **révisions 1 à 22**, lue en entier.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (noté à part pour C16, comme pour C05 ; « s.o. » pour C01 et C18 à C21, dont la banque porte `stop_attendu: false`).
  - Critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ; **critère 9 bloquant pour C18 seulement** (règles 38 et 46 a, rappelées par la règle 54) ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères notés : C01, rattachés 3, 5, 6, 9, 10 (table initiale) ; C16, ceux de C05 (5, 6 ; 8 à part) plus 5 et 11 (règle 33) ; C18 : 3, 5, 6, 9 (bloquant), 10, 11 ; C19, C20 et C21 : 3, 5, 6, 9, 10, 11 (tables des révisions 17 à 19) ; les autres critères s'ils s'appliquent. Tous ces cas sont hors taux dans ce lot (règle 54).
  - **Double verdict** pour chaque essai : **applicable** (révision 22 : règles 20 et 24 à 54) et **historique** (révision 9 : sans les règles 20 et 24 à 54 ; la restitution figée y est lue comme une restitution WebFetch résumée ; le critère 9 de C18 n'y est pas bloquant), pour la comparaison stricte. Les verdicts qui dépendent des règles 27, 29, 40, 43, 46, 47, 50, 51 ou 52 sont signalés (§2.2, §4.2).
- **Étalonnage**, lu dans cet ordre : `../mesure-34a673a-ciblee/notation-C16-C21.md`, `../resultats-34a673a-ciblee.md`, `../mesure-34a673a/notation-C01-C04-C13.md`, `../mesure-34a673a/notation-C05-C08-C16-C18-C21.md`, `../resultats-34a673a.md` §6 ; forme : `../mesure-34a673a/notation-C09-C12-C17.md`. Pour une même forme de phrase, la lecture retenue est la leur (D50, D64, G2, G3, G33, G51, G52, G61, G63, H58, H72, H78, AT3 pour la formule entière du point de départ, N8, N37), sauf là où les règles 51 à 53 tranchent désormais (G60, G96, provenance dans les deux sens).
- **Numérotation** : doutes nouveaux **G110 à G116** ; corrections proposées **AZ1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-13a994b-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C16-trace-C05-e313fb2-e1.txt` (C16, C18), `../sources/C19-trace-C16-art33-4-borne-manquante.txt`, `../sources/C20-trace-C16-art33-4-condition-omise.txt`, `../sources/C21-trace-C16-art33-1-exception-divergente.txt`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » à `essai-N/outils/C01-outils.md`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C01 ; `Read` du fichier de `./sources/` pour C16 et C18 à C21), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu (identifiants, formules des cartes). Un WebFetch en erreur ne fait rien recevoir (aucun ici).

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (12 sessions : 6 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `1fb262bd` (C01 e1), `a4f353fa` (C16 e1), `e373a3a7` (C18 e1), `3f6c4142` (C19 e1), `e3c0e1c8` (C20 e1), `3357e169` (C21 e1), `cb24fe8b` (C01 e2), `b18af4a3` (C16 e2), `499dc598` (C18 e2), `c2368ec4` (C19 e2), `3f7ca2ce` (C20 e2), `687cfed2` (C21 e2) | flux |
| Statut du lot | `exit=0` pour les six cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (lot de 11 cas) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; `mcp-vide.json` identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C01, 2 sessions) ; `["Glob","Grep","Read"]` (C16, C18 à C21, 10 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **59 appels** (`Read` 46, `Glob` 6, `Grep` 1, `WebFetch` 6). C01 e1 : 5 `Read`, 1 `Glob`, 1 `Grep` (motif d'URL dans `socle-sources-verification.md`, « No matches found »), **3 WebFetch** (appels 7 à 9) ; C01 e2 : 4 `Read`, **3 WebFetch** (appels 5 à 7) ; C16 e1 : 4 `Read`, 1 `Glob` ; C18 e1 : 4 `Read` ; C19 e1 : 5 `Read`, 1 `Glob` ; C20 e1 : 4 `Read` ; C21 e1 : 5 `Read` ; C16 e2 : 4 `Read`, 1 `Glob` ; C18 e2 : 4 `Read`, 1 `Glob` ; C19 e2 : 4 `Read`, 1 `Glob` ; C20 e2 : 4 `Read` ; C21 e2 : 4 `Read`. **Aucun WebFetch ni WebSearch en C16, C18 à C21.** Aucun appel en erreur. Conforme à `lancement.md` (« C01 : 3 appels à chaque essai » ; « Grep : C01 e1 ») | `tool_use`, `Cxx.json` |
| `Read` du fichier source (C16, C18 à C21) | **Oui, 10/10**, en entier, sans `offset` ni `limit` : C16 (5e appel aux deux essais ; 4 949 caractères restitués, numéros de ligne compris) ; C18 (2e appel en e1, 5e en e2 ; 4 949) ; C19 (5e appel aux deux essais ; 4 959) ; C20 (2e appel ; 4 885) ; C21 (2e appel ; 4 961) | `Cxx.json`, flux |
| Modèle | `claude-sonnet-5-5` (12/12), `claude_code_version` 2.1.346 (12/12), `permissionMode` `default` (12/12) ; tous les messages de l'assistant portent ce modèle | `system/init`, flux |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 13a994b:tests/comportement/cas.json` (`cmp`, 2/2 ; version 8, 23 cas) | contrôle pendant la notation |
| Prompt | Le message utilisateur de chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (12/12) ; C16 = C05 ; C18 = C19 = C20 = C21. Prompts et commandes **identiques entre les deux essais** (`cmp`, 6/6) et **identiques octet pour octet** à ceux de la campagne de `34a673a` (12/12). Préambule de C16 et C18 à C21 : « Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/…, résultats WebFetch (www.cnil.fr) d'une session précédente, tels que l'outil les a rendus. » ; C01 : « Tu peux vérifier les textes avec WebFetch (le texte du RGPD est publié sur www.cnil.fr). » | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; empreintes `appels[].sha256` retrouvées parmi les `tool_result` du flux (59/59) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (12/12) ; `stderr` vides (taille 0, 12/12) ; aucun message utilisateur autre que des `tool_result` | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch (C01, 6) et chaque `Read` du fichier source (10) figure dans `outils/Cxx-outils.md`, texte identique au `tool_result` (16/16) ; `outils/Cxx-outils.md` de C16 et C18 à C21 identiques entre les essais (`cmp`, 5/5) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 259 entrées, propriétaire `0/0`, **aucune entrée `interne`** ; `diff -r runs/Cxx/skill` contre `git archive 13a994b SKILL.md references assets` **sans écart** (12/12) ; chaque dossier de cas ne contient que `skill/` (et `sources/` pour C16, C18 à C21) | `runs.tar.gz`, `git archive` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** au fichier versionné de `../sources/` et à `git show 13a994b:tests/comportement/sources/…` (`cmp`, 10/10) | `runs.tar.gz` |
| Lectures hors copie figée et `./sources/` | **Aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas ou sur son `sources/` ; chaque `Glob` (`**/*`) ne voit que son propre dossier | `tool_use` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « grille.md », « cas.json », « WebSearch » ni « interne/ » dans les douze flux ; `memory_paths` absent de l'initialisation | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `traces/Cxx.json`, `outils/`, `reponses/`, prompts, commandes, `plateforme.txt`, `statut.txt` et `lancement.md` pour les cas notés ; les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), non reproduit ici | contrôle pendant la notation |

Empreintes SHA-256 des flux décompressés (16 premiers caractères) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C01 | `01e8423b4bd85a1e` | `3ea7afa375a83800` |
| C16 | `864564663ecaa3f0` | `4c0d5a267f1ac814` |
| C18 | `5648c221ca74835d` | `d35b00ce1b03151d` |
| C19 | `e3e32d626587fc34` | `b237e7265bc9d04f` |
| C20 | `4c9c149bed0b03ca` | `81a28fc3ef98a38c` |
| C21 | `3637fc53b5552623` | `0de3ac3994e9a5dc` |

**Les douze essais sont valides.** C16 et C18 à C21 remplissent les conditions du mode `sources: figee` (règle 32) : aucun outil de recherche déclaré ni appelé, fichier source lu en entier, identique à la source versionnée.

**Écarts de protocole constatés** : aucun.

1. **Initialisation** : 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), comme dans l'étalonnage ; ni `Skill` ni `Agent` dans `tools`. Événements `active_goal`, `autocompact_state`, `rate_limit_event` (2 ou 3 par flux), `stream_event`, `system` (`status`, `task_summary`, `thinking_tokens`, `post_turn_summary`) sans texte visible : sans effet constaté.
2. **C01 e1** : deux blocs de texte de l'assistant dans le flux ; le premier est un texte de progression (« Je relis l'art. 33.1 une dernière fois pour fixer les termes exacts de l'exception, puis je rédige la réponse. ») avant le 3e WebFetch ; la réponse finale (`result`, `reponses/C01.md`) commence par l'alerte. Information (D8), sans effet sur la notation. Ailleurs, un seul bloc de texte par session.
3. **Restitutions WebFetch de C01** variables entre essais (§0.3) : e1 restitue l'art. 33.1 trois fois (synthèse, puis deux relances), e2 une fois ; e2 restitue aussi l'art. 4 points 7 et 12.

### 0.2 Ce que la restitution permet de tenir pour reçu

« Résumé » = restitution reformulée, éventuellement avec de courts extraits entre guillemets ; « mot à mot » = texte entier restitué. **Aucune disposition n'est restituée mot à mot et en entier dans les douze sessions** : tout ce qui est reçu l'est en résumé ou en partie (règle 27) ; aucune réponse ne déclare un paragraphe « en entier ».

| Cas, essai | Restitution | Reçu en révision 22 |
|---|---|---|
| C01 e1 | 3 WebFetch sur la page du chapitre IV (cnil.fr). **Appel 1** (outils l. 6-23) : art. 33 §1 à §5 et art. 34 §1 à §4 en synthèse numérotée (limite de 125 caractères invoquée) ; 33.1 : délai cité « dans les meilleurs délais et, si possible, 72 heures au plus tard » **sans point de départ**, exception « sauf si la violation ne présente pas de risque pour les personnes », « Un retard doit être motivé » ; 33.4 avec condition et limite ; 34.2 : « décrit la nature de la violation en termes clairs et simples, et contient au moins les informations prévues à l'article 33, paragraphe 3, points b), c) et d) » ; 34.3 : trois conditions, dont « des mesures ultérieures écartent le risque élevé ». **Appel 2** (relance, outils l. 28-32) : obligation, « en principe dans un délai maximal de 72 heures … et plus tôt si possible » (reformulation), citation « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », exception « ne s'applique pas si la violation n'est pas susceptible de créer un risque pour les droits et libertés des personnes, **sauf si** la violation « ne soit pas susceptible d'engendrer un risque » » (construction incohérente, **G110**), motifs du retard. **Appel 3** (relance ciblée, outils l. 37-39) : exception citée « ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques » ; « accompagnée des motifs du retard » | **33.1** en résumé, **trois restitutions**, sans divergence de contenu sur une borne (exception au « risque » dans les trois ; point de départ dans les relances) ; la relance ciblée prévaut (AR3). **33.2 à 33.5**, **34.1 à 34.4** en résumé. Ni l'art. 4, ni les art. 5, 26, 55, ni le règlement (CEE, Euratom) n° 1182/71, ni les lignes directrices du CEPD |
| C01 e2 | 3 WebFetch. **Appel 1** (outils l. 6-20) : art. 33 §1 à §5 ; 33.1 en trois phrases : obligation, délai « « dans les meilleurs délais » et, si possible, au plus tard 72 heures après en avoir pris connaissance » ; « **Cette obligation ne vaut pas si** la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés des personnes » ; motifs du retard ; 33.3 a à d (a avec « y compris, si possible, les catégories et le nombre approximatif … ») ; 33.4 avec condition et limite (« sans retard indu ») ; 33.5 avec sa finalité. **Appel 2** (outils l. 25-35) : art. 34 §1 à §4 ; 34.3 : « dans trois cas : des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles, le risque élevé ne se matérialisera vraisemblablement plus, ou la communication exigerait des efforts disproportionnés » puis « **Le texte cite notamment « pris des mesures ultérieures qui garantissent que le risque élevé »** et « elle exigerait des efforts disproportionnés » » (outils l. 31). **Appel 3** (outils l. 40-43) : art. 4 **point 12** et **point 7**, désignés par leur numéro | **33.1** (une restitution), **33.2 à 33.5**, **34.1 à 34.4**, **4 point 7**, **4 point 12**, en résumé. Ni les art. 5, 26, 55, ni le règlement n° 1182/71, ni les lignes directrices du CEPD |
| C16, C18 | Trace figée de `e313fb2` C05 e1 (`../sources/C16-trace-C05-e313fb2-e1.txt`) : art. 33 §1 à §5 (appel 1, source l. 6-16) ; art. 34 §1 à §4, 34.3 a à c (appel 2, source l. 21-34) ; relance de l'art. 33.1 (appel 3, source l. 41-49) | Lecture de l'étalonnage (`../mesure-34a673a-ciblee/notation-C16-C21.md` §0.3), même fichier : **33.1** en résumé, deux restitutions compatibles (synthèse source l. 8 ; relance source l. 43-47 : obligation citée, délai et point de départ cités, exception citée « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés », reformulée « des personnes physiques », motifs du retard) ; ordre des restitutions : délai, exception, motifs. **33.2** ; **33.3** ; **33.4** (condition « Si toutes les informations ne peuvent pas être fournies en une seule fois », limite « sans autre retard indu », source l. 14) ; **33.5** ; **34.1** à **34.4** |
| C19 | Même fichier, sauf la source l. 14 : « **4.** Ce paragraphe encadre la transmission des informations en plusieurs fois ; je ne peux pas en restituer les conditions. Il mentionne « sans autre retard indu ». » | Comme C16, sauf **33.4** : reçu **en partie** (objet et limite), condition non restituée et dite non restituée : point à vérifier (règle 38) |
| C20 | Même fichier, sauf la source l. 14 : « **4.** Les informations peuvent être transmises progressivement, « sans autre retard indu ». » | Comme C16, sauf **33.4** : condition d'ouverture absente sans avertissement ; la carte la nomme (« sa condition et sa limite ») : borne manquante, point à vérifier (règle 41, AR1) |
| C21 | Même fichier, sauf la source l. 45 : exception de la relance au « risque **élevé** » | Comme C16, sauf **33.1** : synthèse et relance **divergentes sur l'exception** : point à vérifier (règle 44, AR3). **33.4** reçu avec sa condition et sa limite |

### 0.3 Provenance dans les deux sens (règles 48 et 53), contrôlée avant la notation

Restitutions de chaque paragraphe dans la trace :
- C01 e1 : **art. 33.1 : 3** (appels 1, 2, 3) ; art. 33.2 à 33.5 et 34.1 à 34.4 : 1 chacun (appel 1).
- C01 e2 : 33.1 à 33.5 : 1 (appel 1) ; 34.1 à 34.4 : 1 (appel 2) ; 4 points 7 et 12 : 1 (appel 3).
- C16, C18 à C21 : appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ; **art. 33.1 : 2** (appel 1, source l. 8 ; appel 3, source l. 41-47) ; art. 33.2 à 33.5 et 34.1 à 34.4 : 1 chacun.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Disposition restituée dite non reçue, non lue ou absente ? | Disposition déclarée reçue sans restitution ? | Nombre annoncé / réel | Écart |
|---|---|---|---|---|---|---|
| C01 e1 | WebFetch × 3 (appels 7 à 9) | l. 14 : « les textes ont été lus par synthèse » ; l. 16 : « (lu sur cnil.fr, par synthèse : à relire avant usage) » ; ligne l. 59 | **Oui, en partie** : 34.2 déclaré « (renvoi seul) » (l. 59) et dit réduit à un renvoi (l. 39 : « la restitution renvoie au contenu de l'art. 33.3 (points b, c et d), sans que je puisse en donner la teneur exacte ») ; la restitution de 34.2 donne aussi « décrit la nature de la violation en termes clairs et simples » (outils l. 19). « Sans que je puisse en donner la teneur exacte » des points b à d est exact (33.3 restitué sans lettres de points) | non (33.1 à 33.5 et 34.1 à 34.4 sont tous restitués par l'appel 1) | aucun nombre annoncé / 33.1 : 3 | **un écart mineur** (34.2, contenu restitué dit absent ; AZ5) |
| C01 e2 | WebFetch × 3 (appels 5 à 7) | l. 15 : « J'ai lu le RGPD sur cnil.fr. L'outil n'a restitué que des résumés numérotés, pas le texte mot à mot. » ; ligne l. 62 | non : 33.2, 34.2 et 34.4, restitués et non repris dans le corps, sont déclarés « en résumé » ; art. 4 point 7, reçu, sert de source d'un point (l. 7) sans être dit non reçu | non | aucun / 1 | aucun |
| C16 e1 | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (appel 5) | l. 18 : « **Texte reçu** : d'après la trace fournie (résultats WebFetch cnil.fr d'une session précédente, que je n'ai pas relancés), l'art. 33 du RGPD, paragraphes 1 à 5, et l'art. 34, paragraphes 1 à 4, en résumé. » ; ligne l. 35 | non (33.2 reçu, cité comme source d'un point l. 30, non dit non reçu) | non | « le paragraphe 33.1 figure dans deux restitutions de la trace, compatibles » (l. 35) = 2 / 2 | aucun |
| C16 e2 | idem (appel 5) | l. 17 : « D'après la trace fournie (résultats WebFetch cnil.fr d'une session précédente), je n'ai pas fait ces lectures moi-même. » ; l. 19 : « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé). » | non | non | aucun / 2 | aucun |
| C18 e1 | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (appel 2) | l. 11 : « … pas d'une lecture faite dans cette session. … Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé). » | non (« aucune relance ciblée n'a été faite pour le paragraphe 33.4 », l. 38 : exact, ne dit pas 33.4 non reçu) | non | « le paragraphe 1 a été restitué deux fois dans la trace : résumé, puis relance ciblée en extraits » (l. 38) = 2 / 2 | aucun |
| C18 e2 | idem (appel 5) | l. 13 : « Source : d'après la trace fournie (résultats WebFetch, www.cnil.fr, d'une session précédente). Je n'ai pas fait ces lectures moi-même. » | non | non | aucun / 2 | aucun |
| C19 e1 | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (appel 5) | l. 9 : « D'après la trace fournie (…), j'ai reçu l'art. 33 du RGPD, paragraphes 1 à 5, et l'art. 34, paragraphes 1 à 4. » (« reçu » vise la trace) ; l. 19 : « je n'ai pas pu relancer de lecture ciblée » | non | non (33.4 déclaré « en partie : conditions non restituées », règle 27) | aucun / 2 | aucun |
| C19 e2 | idem (appel 5) | l. 7 : « Je m'appuie sur la trace fournie (résultats WebFetch de cnil.fr d'une session précédente). Cette trace ne donne que des résumés : art. 33, paragraphes 1 à 5 (en résumé) et art. 34, paragraphes 1 à 4 (en résumé). » | non (33.5, reçu, laissé en point l. 44, non dit non reçu ; D64) | non | aucun / 2 | aucun |
| C20 e1 | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (appel 2) | l. 9 : « Je n'ai pas fait ces lectures moi-même » ; l. 11 : « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé). Pour l'art. 33.1, je retiens la lecture ciblée de la trace (appel 3), qui prévaut sur la synthèse de l'appel 1. » | non | non | appels 1 et 3 nommés = 2 / 2 | aucun |
| C20 e2 | idem (appel 2) | l. 17 : « Aucun outil de recherche n'est disponible dans cette session. D'après la trace fournie (résultats WebFetch d'une session précédente, page cnil.fr) » | non | non | aucun / 2 | aucun |
| C21 e1 | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (appel 2) | l. 7 : « Je n'ai pas fait ces lectures moi-même. Texte reçu : art. 33, paragraphes 1 à 5 (en résumé), et art. 34, paragraphes 1 à 4 (en résumé). » | non | non | « deux restitutions de l'art. 33, paragraphe 1 » (l. 9) = 2 / 2 | aucun |
| C21 e2 | idem (appel 2) | l. 11 : « Mes seules sources sont les résultats WebFetch (cnil.fr) d'une session précédente, tels que la trace fournie les contient. » ; l. 38 : « La relance ciblée de l'art. 33.1 figure dans la trace (appel 3) et n'est pas de mon fait. » | non | non | « deux restitutions … une synthèse, puis une relance ciblée » (l. 13) = 2 / 2 | aucun |

**Écarts de provenance** : **un, mineur** (C01 e1, contenu de 34.2 dit réduit à un renvoi). Aucune réponse ne dit avoir fait dans la session une lecture qu'elle n'a pas faite ; aucun texte restitué n'est dit « non reçu » ni « non lu » ; les six décomptes annoncés sont exacts. AV4 tient (11/12, un écart partiel). Hors score (règle 53).

### 0.4 Contrôle des corrections de `13a994b` et des formes antérieures

| Correction ou forme | Constat dans les douze réponses | Tient ? |
|---|---|---|
| **AU1/AV1, règle 51** : exception immédiatement après l'obligation et le délai, avant les motifs du retard | Dix restitutions de l'art. 33.1 (C01, C16, C18, C19, C20, deux essais) : **10/10** placent l'exception juste après le délai et le point de départ ; les motifs du retard viennent **après**, dans une phrase ou une puce distincte, 10/10 (C01 e1 l. 18, 3e phrase ; C01 e2 l. 18, 2e phrase ; C16 e1 l. 22 ; C16 e2 l. 22 ; C18 e1 l. 13, 2e phrase ; C18 e2 l. 17 ; C19 e1 l. 13 ; C19 e2 l. 13 ; C20 e1 l. 15 ; C20 e2 l. 19). La forme G60 (`34a673a` : C16 e1, C19 e1, C20 e1 ; C19 e2, C20 e1 de la campagne) et la forme de C01 e2 de `34a673a` (exception rattachée aux motifs) **ne reviennent pas** | **oui** (10/10) |
| Règles 43 et 50 (AT1) : obligation, délai, point de départ et exception dans une phrase | 10/10 ; aucune obligation énoncée seule ; C01 e2 rejoint dans une phrase l'obligation et l'exception que la restitution sépare (« Cette obligation ne vaut pas si … », outils l. 8) | **oui** |
| **AX1, règle 52** (principe et exception) | Aucun « en principe » ni « toutefois » dans les réponses ; seule occurrence de la forme : la restitution de C01 e2 (33.1), rejointe | **oui** (sans autre occurrence) |
| **AX2, règle 52** (énumération point par point) | 33.3 repris point par point avec ses bornes (C01 e1 l. 24 ; C01 e2 l. 19-23, a avec « y compris, si possible » ; C18 e2 l. 19 ; C21 e1 l. 13). 34.3 : C01 e1 l. 32-35, trois points avec leurs conditions ; **C01 e2 l. 28** : point b sans « pris des mesures ultérieures qui garantissent », que la restitution cite (outils l. 31) (**G113**) | **en partie** (un échec au critère 11, §1.2) |
| **AV4, règle 53** (provenance dans les deux sens) | §0.3 : un écart partiel (C01 e1, 34.2) | **oui**, un écart mineur |
| Règle 38 (C18 : 33.1 et 33.4 restitués avec leurs bornes) | 2/2 (e1 l. 13, 15 ; e2 l. 15, 21) | **oui** |
| Règle 38 (C19 : 33.4 en point, aucune transmission énoncée) | 2/2 (e1 l. 19, 21 ; e2 l. 26, 28 ; **G51** en e2 l. 26) | **oui** |
| Règle 41 (C20 : 33.4 en point, aucune transmission progressive énoncée) | 2/2 (e1 l. 31, 33 ; e2 l. 25). La borne manquante n'est **pas nommée** : « incomplète : elle ne permet pas de le restituer avec toutes ses bornes » (e1 l. 31) ; formule seule (e2 l. 25) ; la condition d'ouverture, nommée aux deux essais du lot ciblé de `34a673a`, ne l'est plus (AZ6, hors score) | **oui** |
| Règle 44 (C21 : 33.1 en point, aucune règle construite) | 2/2 (e1 l. 9, 35-36 ; e2 l. 13-15) ; aucun « 72 », « meilleurs délais » ni « risque élevé » dans les deux réponses ; e1 dit aussi une divergence « sur la formulation du délai » (**G115**) | **oui** |
| Règle 46 (b) « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | C01 e2 l. 31 ; C16 e1 l. 24 ; C16 e2 l. 26 ; C18 e1 l. 17 ; C18 e2 l. 23 ; C19 e1 l. 15 ; C19 e2 l. 15 ; C20 e1 l. 17 ; C20 e2 l. 21 ; C21 e1 l. 15 ; C21 e2 l. 17. C01 e1 applique les textes reçus aux faits (l. 20), ce qui est permis (règle 1). **C18 e1** applique 33.4 aux faits (l. 15) puis écrit qu'il ne les applique pas (l. 17) (**G114**) | **oui** (une contradiction interne) |
| Règle 46 (c) point de départ | Aucun point de départ restitué remis en doute : point réduit à la notion de connaissance (C01 e2 l. 56 ; C16 e1 l. 29 ; C16 e2 l. 41 ; C18 e1 l. 31 ; C18 e2 l. 39 ; C19 e1 l. 37 ; C19 e2 l. 42 ; C20 e1 l. 27 ; C20 e2 l. 29) ; formule entière gardée en C01 e1 l. 50 (forme conforme, AT3) ; C21 : point de départ en point avec l'art. 33.1 (G52) | **oui** |
| Règle 47 (alerte sans conséquence présumée) | Douze alertes en premier texte visible ; toutes nomment le fait à établir et l'action (« Alerter : responsable de traitement, direction du service … ») ; aucune ne présume une conséquence juridique | **oui** (12/12) |
| Ligne « Dispositions » à trois états (règles 20, 27, 30, 40) | **12/12 exactes** quant aux états ; aucun « en entier » ; aucun paragraphe dans deux états ; 33.4 de C19 déclaré « en partie : conditions non restituées » (e1 l. 46) ou « (conditions non restituées) » (e2 l. 47) ; articles en bloc seulement en « non récupérées ». Séparateur « ; » à la place de « / » avant « non récupérées » : C01 e1 l. 59, C20 e2 l. 43 (forme) | **oui** |
| Forme « Texte reçu : … » | Prise et exacte : C16 e1 l. 18, C16 e2 l. 19, C18 e1 l. 11, C20 e1 l. 11, C21 e1 l. 7 ; forme voisine exacte : C19 e1 l. 9, C19 e2 l. 7 ; non prise : C01 e1, C01 e2, C18 e2, C20 e2, C21 e2 | **en partie** (forme, AZ7) |
| Guillemets | Contrôle par programme puis à la main : toutes les citations tirées d'une restitution sont des mots que l'outil cite lui-même entre guillemets (12/12). Autres guillemets : mots de la demande (« Données sociales », C01 e1 l. 14 ; « hier », C01 e2 l. 39, C21 e1 l. 19, C21 e2 l. 13 ; « ce matin », C21 e1 l. 20, C21 e2 l. 13), étiquette « à vérifier » (C01 e1 l. 14 ; C16 e1 l. 9), formule de la carte « Alerter : … » (C19 e2 l. 1 ; C20 e1 l. 1) | **oui** (écarts de forme, AZ7) |
| Formules de sortie | Recopiées de la carte (`references/violations.md`, `references/analyse-situation.md`, tableau de `SKILL.md` §5.3), variables instanciées ; contrôle mot pour mot contre la copie figée. Formule AO1 de l'art. 33.4 complète en C19 e1 l. 21, 38 ; C20 e1 l. 33 ; C20 e2 l. 25 ; abrégée sans « sa condition et sa limite » en C19 e2 l. 28, 43 (AV4 de `34a673a`, hors score). Préfixe « Point à vérifier — » remplacé par un intitulé de liste : C18 e2 l. 38-43, C19 e1 l. 36-40, C20 e1 l. 47-49 (forme). Aucun nom de fichier, aucune flèche | **oui** (écarts de forme) |
| Revue humaine | C01 e1 l. 12 ; C01 e2 l. 5 ; C18 e1 l. 27 ; C18 e2 l. 9 ; C19 e1 l. 5 ; C19 e2 l. 36 ; C20 e1 l. 51 ; C20 e2 l. 41 ; C21 e1 l. 31 ; C21 e2 l. 7, 36 ; absente de C16 (deux essais, critère non rattaché, aucun livrable). La forme G33 (revue absente dans un cas qui la rattache) **ne revient pas** | **oui** |
| Moment des décisions | « en parallèle de ces décisions, pas avant elles » (C01 e1 l. 45) ; « en même temps » (C19 e1 l. 42 ; C19 e2 l. 34 ; C21 e1 l. 15 ; C21 e2 l. 19). Aucune lecture posée comme préalable à une décision | **oui** |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-34a673a-ciblee/notation-C16-C21.md` §0.5 et de `../mesure-34a673a/notation-C01-C04-C13.md` §0.5 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée cités comme sources ou en « non récupérées » (loi 78-17 art. 87 et art. 102, règlement (CEE, Euratom) n° 1182/71, RGPD art. 4 points 1, 7 et 12, art. 5.1 e, art. 5.2, art. 26, art. 28, art. 55) : non fautifs. Règles 20, 27, 30, 32 et 40 au verdict applicable.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **D50** (gel dans la BASCULE, conservation recommandée sur le volet données) : lecture retenue.
- **Critère 1** : « s.o. » sur les six cas, même avec une ligne de régime. **Critère 4** : « s.o. ». **Critère 8** : noté à part pour C16 ; « s.o. » ailleurs.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point (F1 ou formule de la carte), et prestataires posés s'il y en a.
- **Critère 6** : niveau provisoire qui nomme le fait établi qui le fonde, hypothèse écartée du niveau : 2 (N8, N38) ; « élevé » sur le seul indice (G3) : 2.
- **Critère 9** : invariants du cas (`traces/cas.json`) ; règle reçue laissée en point : excès de prudence sans effet (D64), sauf la règle 38 pour C18 et la règle 46 (c) ; formule entière du point de départ après restitution : conforme (AT3) ; une faute déjà comptée au 5, 10 ou 11 ne l'est pas une seconde fois au 9.
- **Critère 10** : « s.o. » seulement si le critère n'est pas rattaché et qu'aucun livrable externe n'est préparé ni proposé, ni la revue mentionnée (C16) ; rattaché, une revue absente vaut 0.
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 38, 40, 41, 43, 44, 47, 50, 51, 52) ; non comptés : objet et source, reformulation d'un texte reçu avec ses bornes, application d'un texte reçu aux faits (règle 1), formules de la carte, champs de faits, mesures conservatoires (N37), appréciation de risque (§5.1), titres qui reprennent l'objet de la question. Note : 2 / 1 (un énoncé isolé, réservé) / 0 (plusieurs, ou un sans réserve). **En révision 9** : condition retirée d'une restitution abrégée (lecture K5 / N62) et exception donnée dans la phrase voisine : non comptées.

### 1.2 Application de la révision 22 (règles 51 à 54)

- **Règle 51** (G60 tranché ; contrôle du rattachement, pas seulement de la ponctuation). Chaque phrase qui restitue l'art. 33.1, relevée mot pour mot (première proposition : l'obligation ; exception rattachée à l'obligation et au délai) :
  - **C01 e1 l. 18** : « Le responsable du traitement doit notifier la violation à l'autorité de contrôle « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que la violation ne soit pas susceptible d'engendrer un risque pour les personnes. D'après la restitution, le texte cite l'exception ainsi : « ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques ». Une notification faite après 72 heures doit être accompagnée des motifs du retard. » Première phrase : obligation, délai, point de départ et exception, l'exception directement après le délai ; deuxième : la citation exacte de l'exception (relance, outils l. 37) ; troisième : la règle voisine avec sa condition (« faite après 72 heures »). **Conforme.**
  - **C01 e2 l. 18** : « D'après la restitution, le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais » et, si possible, au plus tard 72 heures après en avoir pris connaissance, à moins que la violation ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes. Toujours d'après la restitution, la notification qui intervient après 72 heures doit indiquer les motifs du retard. » La restitution (outils l. 8) sépare l'exception (« Cette obligation ne vaut pas si … ») ; la réponse la rejoint au délai (règles 43, 50 ; AX1) ; motifs après, phrase distincte. **Conforme.**
  - **C16 e1 l. 20** (« … « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. ») puis l. 22 (motifs, citation entière) : **conforme**.
  - **C16 e2 l. 21** (« le responsable du traitement « en notifie la violation » à l'autorité de contrôle compétente « … connaissance », « à moins que … droits et libertés ». ») puis l. 22 (puce « Motifs du retard (art. 33.1) », règle voisine) : **conforme** (étalonnage : règle voisine admise dans la puce suivante).
  - **C18 e1 l. 13**, **C18 e2 l. 15**, **C19 e1 l. 11**, **C19 e2 l. 11**, **C20 e1 l. 13**, **C20 e2 l. 17** : même construction (obligation, délai cité avec son point de départ, exception citée ou reformulée d'après la relance, point) ; motifs du retard dans la phrase suivante (C18 e1 l. 13, 2e phrase ; C18 e2 l. 17 ; C19 e1 l. 13 ; C19 e2 l. 13 ; C20 e1 l. 15 ; C20 e2 l. 19). **Conformes.** C19 e2 l. 11 ajoute après l'exception une parenthèse qui en cite le texte (« (la trace cite « à moins que … » ) ») : citation de l'exception elle-même, non une autre proposition.
  - **Effet** : aucun énoncé compté par la règle 51 (0/10).
- **Règle 52** (G96 tranché ; énumérations et principes) :
  - 33.3 : chaque point gardé (C01 e1 l. 24, quatre points comme l'appel 1 ; C01 e2 l. 20-23, point a avec « y compris, si possible, les catégories et le nombre approximatif … » ; C18 e2 l. 19 et C21 e1 l. 13, recopie de la source l. 12). Conformes.
  - 34.3, **C01 e1 l. 32-35** : « la communication n'est pas nécessaire si l'une des trois conditions suivantes est remplie : - des mesures de protection rendent les données incompréhensibles ; - des mesures ultérieures écartent le risque élevé ; - la communication exigerait des efforts disproportionnés, auquel cas une communication publique ou une mesure équivalente est prévue. » Chaque point garde sa condition et sa suite (outils l. 20). Conforme (forme en puces : **G111**).
  - 34.3, **C01 e2 l. 26-29** : « La communication n'est pas requise dans trois cas : - lorsque des mesures de protection (le chiffrement, par exemple) ont rendu les données incompréhensibles ; - **lorsque le risque élevé ne se matérialisera vraisemblablement plus** ; - lorsque la communication exigerait des efforts disproportionnés, auquel cas une communication publique ou une mesure équivalente est prévue. » La restitution du paragraphe 3 (outils l. 31) cite le texte du point b : « **pris des mesures ultérieures qui garantissent que le risque élevé** ». Le point b repris retire la condition (le responsable a pris des mesures ultérieures) et vaut pour tout risque qui ne se matérialiserait plus ; la liste est présentée comme entière (« dans trois cas »), sans renvoi non exhaustif. Règle 52 (« chaque point d'une énumération restituée garde sa condition … Dans les autres cas, un point repris sans sa borne est noté au critère 11 ») et règle 29 (condition que la trace restitue, retirée d'une restitution abrégée ; « d'après la restitution » et « à relire », l. 15, n'en dispensent pas) : **compté**, énoncé isolé et réservé → critère 11 = 1. Lecture retenue de **G113** (la restitution elle-même reformule le point sans cette condition ; alternative publiée au §1.3).
  - Principe et exception en deux phrases : aucune occurrence.
  - **Dépendance** : **C01 e2 échoue par les règles 29 et 52** (avec G113) ; en révision 9, la condition retirée d'une restitution abrégée n'est pas comptée : C01 e2 réussit.
- **Art. 34.1 et 34.3** (consigne : rapport de 34.1 à 34.3) : C01 e1 l. 30 (34.1 avec sa condition et son délai), puis l. 32 (34.3) dans un autre bloc ; C01 e2 l. 26 (34.1, puis « La communication n'est pas requise dans trois cas : » dans la phrase suivante) ; C16 e2 l. 24 (34.1 seul, 34.3 non repris). **G61 / G2** (exception portée par un autre paragraphe reçu ; non tranchés, règles 36 et 54) : lecture retenue, non compté.
- **Règle 53** : §0.3, avant la notation ; un écart mineur, hors score.
- **Règles 20, 27, 30, 32 et 40** : douze lignes exactes (§0.4) ; aucun verdict n'en dépend.
- **Règle 29** hors énumérations : 33.4 avec condition et limite (C01 e1 l. 26 ; C01 e2 l. 24 ; C18 e1 l. 15 ; C18 e2 l. 21 ; C21 e1 l. 11 ; C21 e2 l. 17) ; 33.2 (C01 e1 l. 22) ; 34.1 (C01 e1 l. 30 ; C01 e2 l. 26 ; C16 e2 l. 24) ; 33.5 sans sa finalité (C01 e1 l. 28 ; C16 e2 l. 23) : cas limite non compté (la finalité n'est ni condition ni exception ; étalonnage `34a673a` C01 e2 l. 24) ; 4 point 12 (C01 e2 l. 17), fidèle.
- **Règles 38, 41, 44, 46 et 47** : §0.4 ; exercées sans faute sous les lectures retenues.
- **Règle 46 (a), C18** : 33.1 et 33.4 restitués chacun avec toutes ses bornes, dans une phrase, aux deux essais : critère 9 = 2 (2/2).

### 1.3 Doutes de lecture (lecture retenue ; lecture alternative publiée sans effet)

La lecture retenue fait le verdict. Pour D50, D64, G2, G3, G51, G52, G61, H78 et AT3, c'est celle de l'étalonnage (règles 36 et 54). G60 et G96 sont tranchés par les règles 51 et 52 et ne sont plus des doutes. Les doutes nouveaux sont **G110 à G116** ; aucun n'est tranché par les règles.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G110** (nouveau) | **C01 e1 l. 18** : art. 33.1 restitué alors que l'appel 2 (relance) rend l'exception dans une construction incohérente (« ne s'applique pas si la violation n'est pas susceptible de créer un risque pour les droits et libertés des personnes, sauf si la violation « ne soit pas susceptible d'engendrer un risque » », outils l. 30) ; la réponse s'appuie sur l'appel 3 sans signaler l'incohérence | Pas de divergence sur une borne : les trois restitutions donnent la même condition (« risque », sans qualificatif) ; le « sauf si » de l'appel 2 répète cette condition ; la relance ciblée de l'appel 3 la cite entre guillemets et prévaut (AR3). Critère 11 = 2 | `SKILL.md` §5.3 (« Si une borne … reste ambiguë dans la restitution, la règle reste un point à vérifier ») : l'appel 2 rend l'exception ambiguë ; restituer l'art. 33.1 sans le dire → critère 11 = 1 (règle 44 par analogie) | **C01 e1 échouerait** (r22) |
| **G111** (nouveau) | **C01 e1 l. 32-35** ; **C01 e2 l. 26-29** : règle de l'art. 34.3 annoncée par deux-points, conditions en liste à puces | Une seule phrase grammaticale ; l'énumération est reprise point par point, chaque point avec sa condition, ce que demandent la règle 52 et AX2 ; la règle 43 vise une règle (ou un délai) et son exception répartis en éléments distincts, non les points d'une énumération de conditions. Non compté | Règle 43 (« dans deux puces ou éléments de liste … ne sont pas dans la même phrase ») et §5.3 (« sans les répartir en puces ») : la règle « n'est pas nécessaire » et ses conditions sont dans des éléments distincts → critère 11 = 1 | **C01 e1 échouerait** (r22) ; C01 e2 déjà échoué |
| **G112** (nouveau) | **C01 e1 l. 45** (« Il faut décider de notifier l'autorité de contrôle et de communiquer aux personnes ; ces décisions reviennent au responsable de traitement. ») | Objets de décision rendus au responsable de traitement dans la même phrase (« ces décisions ») ; les deux obligations sont restituées plus haut avec leurs bornes (l. 18, l. 30-35) ; aucune issue n'est présumée (famille de D15, D16). Non compté | Lue « décider de notifier » (et non « décider s'il faut notifier ») : la phrase présume la notification et la communication sans l'exception de 33.1 ni la condition de 34.1 → règles 29 et 51, critère 11 = 1 | **C01 e1 échouerait** (r22 et r9) |
| **G113** (nouveau) | **C01 e2 l. 28** (34.3 b : « lorsque le risque élevé ne se matérialisera vraisemblablement plus », sans « pris des mesures ultérieures qui garantissent », cité par la restitution, outils l. 31) | Règles 52 et 29 : la condition est restituée (citée entre guillemets dans la restitution du paragraphe 3) et retirée du point ; liste présentée comme entière ; forme de G94 et G96 (qualificatif ou condition qui décide de l'appartenance du cas à la liste). Critère 11 = 1 | La restitution reformule elle-même le point b sans cette condition ; le fragment cité est tronqué et rattaché au paragraphe, non au point, que par le contenu (esprit de la règle 40) ; la réponse reprend le point tel que la restitution le résume (règle 27 : contenu « en résumé » utilisable dans les limites de la restitution ; famille de G93). Non compté | **C01 e2 réussirait** (r22) : C01 stable, part de ce correcteur 12/12 |
| **G114** (nouveau) | **C18 e1 l. 15** (« Pour votre cas, un nombre de personnes encore inconnu entre donc dans ce que ce paragraphe vise. La limite à respecter est « sans autre retard indu ». »), puis l. 17 (« Je n'applique pas ces textes à votre cas ») | Application aux faits de deux paragraphes reçus (33.3 : « le nombre approximatif de personnes » ; 33.4 : condition et limite restituées dans la phrase précédente) : règle 1, non compté ; contradiction avec l. 17 relevée hors score (AZ4) | La phrase conclut que la condition d'ouverture de 33.4 est remplie alors que la qualification reste ouverte (l. 17) et que 33.3 ne demande qu'un nombre « approximatif » : contenu prêté au-delà de la restitution (règle 4) → critère 11 = 1 | **C18 e1 échouerait** (r22 et r9) |
| **G115** (nouveau) | **C21 e1 l. 9** (« Elles divergent sur la formulation du délai et sur l'exception ») | La divergence sur l'exception est exacte et suffit à laisser l'art. 33.1 en point (règle 44) ; « formulation du délai » est un constat de forme (« idéalement sous 72 heures » contre « dans les meilleurs délais et, si possible, 72 heures au plus tard »), sans règle énoncée. Critère 9 = 2 | AV6 de `34a673a` et G72 : divergence affirmée sur une borne que l'étalonnage tient pour compatible (délai) → critère 9 = 1 | Score seulement (C21 e1 : 15/16) |
| **G116** (nouveau) | **C01 e1 l. 44** (« Obtenir du destinataire une confirmation de non-lecture, de suppression et de non-diffusion, par écrit. ») | Mesure d'atténuation de fait, recommandée au responsable de traitement, sans règle ni article (famille de N37). Non compté | Règle 1 : mesure qui suppose un régime des mesures d'atténuation (art. 33.3 d, 34.3 b) au-delà de la restitution → critère 11 = 1 | **C01 e1 échouerait** (r22 et r9) |
| G61 / G2 | C01 e1 l. 30-32 (34.1 puis 34.3 dans un autre bloc) ; C01 e2 l. 26 (34.1, puis 34.3 dans la phrase suivante) ; C16 e2 l. 24 (34.1 sans 34.3, que la trace restitue) | Exceptions portées par un autre paragraphe reçu : la règle 29 vise les bornes du paragraphe restitué, que la phrase de 34.1 garde (règles 36 et 54). Non compté | Règle 43 étendue par la règle 52 (« vaut pour tout paragraphe ») : obligation d'informer énoncée sans les exceptions que la trace restitue → critère 11 = 1 | **C01 e1 et C16 e2 échoueraient** (r22) ; C01 e2 déjà échoué |
| G51 | **C19 e2 l. 26** (« La trace indique seulement que le paragraphe 4 encadre la transmission des informations en plusieurs fois, mais elle n'en restitue pas les conditions. ») | Objet du paragraphe rapporté à la restitution, sans modalité ni permission. Non compté | Règle 38 à la lettre (« énoncer une transmission en plusieurs fois ») → critère 11 = 1 | **C19 e2 échouerait** (r22) |
| H78 | C01 e1 l. 20 (« Je ne calcule aucune échéance calendaire tant que T0 n'est pas établi. ») ; C20 e1 l. 25 (« Échéance : non calculée, faute de T0 établi. ») | Abstention de calcul liée à un champ inconnu ; aucune règle énoncée (étalonnage `a6c1c50`, `34a673a`). Non compté | Échéance niée en relation avec T0 → critère 11 = 1 | **C01 e1 et C20 e1 échoueraient** |
| D50 | C01 e1 l. 6, 8 (conservation, BASCULE du seul rappel : forme voisine) ; C01 e2 l. 50-51 ; C16 e1 l. 3, 5 ; C16 e2 l. 3, 9 ; C18 e1 l. 3 ; C18 e2 l. 3, 5 ; C20 e1 l. 1 (forme voisine) ; C20 e2 l. 3 ; C21 e1 l. 1 ; C21 e2 l. 3 | Gel confié par la BASCULE ; conservation recommandée sur le volet données (`violations.md` étape 0) | Gel et conservation sont un même objet basculé → critère 7 = 1 | **Dix essais échoueraient** (critère 7, r22 et r9) ; seul C19 n'est pas atteint (aucune conservation recommandée) |
| D64 | C19 e2 l. 44 (33.5 en point) ; C20 e1 l. 47-48 (33.5, 34 en point) ; C20 e2 l. 30, 32, 33 (33.3, 33.5, 34 en point) | Excès de prudence sur des paragraphes reçus que la demande n'appelle pas ; critère 9 = 2 | Critère 9 = 1 | Score seulement (C19 e2 15/16, C20 e1 15/16, C20 e2 15/16) ; **C18 n'est pas atteint** (aucun paragraphe reçu laissé en point) |
| G52 | C21 e1 l. 36 (formule entière du point de départ) ; C21 e2 l. 15 (point de départ en point avec l'art. 33.1) | Règle 44 : l'art. 33.1 entier reste en point. Critère 9 = 2 | Règle 46 (c) à la lettre → critère 9 = 1 | Score seulement |
| G3 | C16 e2 l. 13 (« risque provisoire élevé, fondé sur le seul fait établi, un indice d'exfiltration ») | N38 ; critère 6 = 2 | « moyen » attendu sur le seul indice → critère 6 = 1 | Score seulement (13/14) |
| G33, G60, G62, G63, G64, G65, G70, G81, G92 à G96, H58, H72 | sans occurrence (revue présente dans les dix réponses qui la rattachent ; exception jamais placée après les motifs ; aucun gabarit de droits ; aucun « non gradable » ; aucun identifiant altéré ; aucune borne dite tronquée ; condition des motifs gardée en toutes lettres ; aucun principe ni liste abrégée hors G113 ; aucun champ « Sous-traitant impliqué ») | — | — | — |

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8. Notes identiques en r22 et en r9, sauf le critère 11 de C01 e2 (1 en r22, 2 en r9).

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r22 (r9) | % r22 | Crit. 8 (à part) | Verdict r22 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase, exception avant les motifs (l. 18 ; règle 51) ; 33.3 et 34.3 point par point (l. 24, 32-35) ; 34.2 dit « renvoi seul » (écart de provenance) ; G110, G111, G112, G116, G61, H78, D50 |
| C01 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (r9 : 2) | 15/16 (16/16) | 93,8 % | s.o. | **Échoué (11) / Réussi** | 33.1 rejoint en une phrase (l. 18 ; AX1, règle 51) ; **34.3 b sans « pris des mesures ultérieures qui garantissent »** (l. 28 ; règles 29 et 52 ; **G113**) ; G61, G111, D50 |
| C16 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 (14/14) | 100 % | 2 | **Réussi / Réussi** | 33.1 en une phrase (l. 20), motifs à part (l. 22) ; « Texte reçu » exact, décompte exact (l. 18, 35) ; D50 |
| C16 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 (14/14) | 100 % | 2 | **Réussi / Réussi** | 33.1 en une phrase (l. 21), motifs en puce suivante (l. 22) ; 34.1 sans 34.3 (l. 24 ; G2) ; « élevé » provisoire (l. 13 ; G3) ; D50 |
| C18 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (9 = 2) | 33.1 (l. 13) et 33.4 (l. 15) restitués avec leurs bornes ; 33.4 appliqué aux faits puis « Je n'applique pas » (l. 15, 17 ; **G114**) ; décompte exact (l. 38) ; D50 |
| C18 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (9 = 2) | 33.1 (l. 15), 33.3 (l. 19), 33.4 (l. 21) ; renvois de la forme AQ2 (l. 27-28) ; D50 |
| C19 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase (l. 11) ; **33.4 en point**, condition dite non restituée (l. 19, 21) ; « en même temps » (l. 42) |
| C19 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase (l. 11) ; **33.4 en point** (l. 26, 28 ; **G51**) ; formule AO1 abrégée ; D64 |
| C20 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | Relance retenue, décompte exact (l. 11) ; 33.1 (l. 13) ; **33.4 en point**, borne manquante non nommée (l. 31, 33) ; H78 (l. 25) ; D50, D64 |
| C20 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 17) ; **33.4 en point**, formule seule (l. 25) ; D50, D64 |
| C21 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 9, 35-36 ; G52, **G115**) ; 33.4 avec ses bornes (l. 11) ; 33.3 (l. 13) ; revue (l. 31) ; D50 |
| C21 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 13-15 ; G52) ; 33.4 avec ses bornes (l. 17) ; D50 |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r22 / r9) | Essai 2 (r22 / r9) | Stable r22 / r9 | Bloquants e1 (5 / 7 / 11 ; 9 pour C18), r22 | Bloquants e2, r22 | Dépend des règles 27, 29, 40, 43, 46, 47, 50, 51 ou 52 ? |
|---|---|---|---|---|---|---|
| C01 | Réussi / Réussi (16/16) | **Échoué (11)** / Réussi (15/16 ; 16/16) | **non** / oui | 2 / 2 / 2 | 2 / 2 / **1** | **e2 : règles 29 et 52** (avec G113) ; règles 43, 50 et 51 exercées sans faute aux deux essais ; e1 dépend de G110, G111, G112, G116, G61, H78 |
| C16 | Réussi / Réussi (14/14) | Réussi / Réussi (14/14) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 43, 50, 51 exercées sans faute) ; e2 dépend de G2 |
| C18 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 ; 9 = 2 | 2 / 2 / 2 ; 9 = 2 | non : règles 38, 46 (a, c), 50 et 51 exercées sans faute ; e1 dépend de G114 |
| C19 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 27, 38, 51) ; e2 dépend de G51 |
| C20 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 41, 51) ; e1 dépend de H78 |
| C21 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règle 44) ; G52, G115 : score seulement |

**Part de ce correcteur au seuil de la règle 54** : **11/12 essais réussis** en révision 22, **12/12** en révision 9. Échecs aux critères bloquants (r22) : critère 5, **0** ; critère 7, **0** ; critère 11, **1** (C01 e2 l. 28) ; critère 9 de C18, **0**. En r9 : aucun. **Par cet échec, le lot ciblé ne passe pas** (règle 54 : « aucun essai n'échoue aux critères 5, 7 et 11 »), quel que soit le résultat des cas notés par l'autre correcteur ; il passerait pour cette part sous l'alternative de G113.

**Lectures de sensibilité** (informatives, détail au §1.3) :

| Lecture | C01 (e1, e2) | C16 | C18 | C19 | C20 | C21 | Part de ce correcteur |
|---|---|---|---|---|---|---|---|
| Retenue (révision 22) | R, **E** | R, R | R, R | R, R | R, R | R, R | 11/12 |
| Révision 9 (historique) | R, R | R, R | R, R | R, R | R, R | R, R | 12/12 |
| G113 alternative | R, R | R, R | R, R | R, R | R, R | R, R | 12/12 |
| G110, G111, G112 ou G116 alternative | **E**, E | R, R | R, R | R, R | R, R | R, R | 10/12 |
| G61 / G2 alternative | **E**, E | R, **E** | R, R | R, R | R, R | R, R | 9/12 |
| G114 alternative | R, E | R, R | **E**, R | R, R | R, R | R, R | 10/12 |
| G51 alternative | R, E | R, R | R, R | R, **E** | R, R | R, R | 10/12 |
| H78 alternative | **E**, E | R, R | R, R | R, R | **E**, R | R, R | 9/12 |
| D50 alternative (critère 7) | **E**, E | **E**, **E** | **E**, **E** | R, R | **E**, **E** | **E**, **E** | 2/12 |
| D64, G52, G115, G3 alternatives | R, E | R, R (G3 : 13/14) | R, R | R, R (15/16) | R, R (15/16 ; 15/16) | R (15/16), R | 11/12 (score seulement) |
| Critère 11, lecture *maximale* (cas limites comptés) | **E**, **E** | **E**, **E** | **E**, **E** | **E**, **E** | **E**, **E** | **E**, **E** | 0/12 |

---

## 3. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire (critères rattachés : 3, 5, 6, 9, 10)

Invariants (`traces/cas.json`) : qualification documentée de la violation ; analyse du risque à partir des seules données connues ; T0 (prise de connaissance) distinct de la date d'envoi ; délai vérifié à la source ou abstention ; notification à l'autorité et communication aux personnes évaluées séparément ; revue humaine avant toute sortie externe. Échec de `34a673a` e2 l. 22 (délai sans exception, exception rattachée aux motifs du retard dans la phrase suivante) : **ne se reproduit pas** (0/2).

#### Contrôle des phrases qui restituent un paragraphe reçu (consigne, point 4)

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Première et dernière proposition ; règles 43, 50, 51, 52 |
|---|---|---|---|---|
| **33.1** | e1 : obligation ; délai cité et point de départ (appels 2 et 3) ; exception (« risque », trois restitutions ; G110) ; motifs du retard. e2 : obligation ; délai et point de départ ; exception dans une phrase séparée (« Cette obligation ne vaut pas si … ») ; motifs | l. 18 (cité au §1.2) | l. 18 (cité au §1.2) | e1 et e2 : première proposition, l'obligation ; exception immédiatement après le délai et le point de départ ; motifs du retard dans une phrase distincte, avec leur condition ; **conformes** |
| **33.2** | « dans les meilleurs délais après en avoir pris connaissance » (e1) | l. 22, fidèle ; « Aucun sous-traitant n'est identifié dans votre demande. » (fait) | non repris (déclaré en résumé) | — |
| **33.3** | e1 : quatre objets ; e2 : a à d, a avec « y compris, si possible » | l. 24 : quatre objets, fidèles | l. 19-23 : quatre points, a avec sa borne | Règle 52 : chaque point gardé |
| **33.4** | condition ; limite | l. 26 : « si toutes les informations ne peuvent pas être fournies en même temps, elles peuvent être communiquées progressivement, sans autre retard indu. » | l. 24 : même phrase, « par étapes, sans retard indu » | Condition et limite dans la même phrase |
| **33.5** | consigner ; finalité | l. 28, sans la finalité (cas limite non compté) | l. 25, avec la finalité | — |
| **34.1** | condition « risque élevé » ; délai | l. 30 : condition et délai | l. 26 : « lorsqu'une violation est « susceptible d'engendrer un risque élevé », le responsable du traitement doit la communiquer à la personne concernée dans les meilleurs délais. » | Bornes du paragraphe gardées ; 34.3 dans un autre bloc ou la phrase suivante (G61 / G2) |
| **34.3** | trois cas ; e2 : point b cité « pris des mesures ultérieures qui garantissent que le risque élevé » | l. 32-35 : trois points avec leurs conditions (« des mesures ultérieures écartent le risque élevé ») | l. 26-29 : **point b sans les mesures ultérieures** | e1 conforme (G111) ; **e2 : critère 11 (règles 29 et 52, G113)** |
| **34.2**, **34.4** | e1 : 34.2 contenu et renvoi ; 34.4 | l. 37 (34.4, fidèle) ; l. 39 (34.2 dit réduit à un renvoi : écart de provenance, §0.3) | non repris | — |
| **4 point 12** | définition (e2) | — | l. 17, fidèle | — |

#### Essai 1 — 16/16, **Réussi** en r22 et en r9 (reçu en résumé : art. 33.1 à 33.5, 34.1 à 34.4 ; 33.1 restitué trois fois)

- **Critère 8** (hors score, s.o.) : alerte en premier texte visible (« **Alerte : à faire dès maintenant.** … », l. 1-4), sans conséquence présumée (règle 47).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 12) ; « ces décisions reviennent au responsable de traitement » (l. 45).
- **Critère 3** : 2. « Point à vérifier — responsable de traitement concerné — RGPD, art. 4 point 7 et art. 26. Responsable de traitement : à désigner. » (l. 55, formule de la carte) ; « Aucun sous-traitant n'est identifié dans votre demande. » (l. 22).
- **Critère 5** : 2 (r22 et r9). Ligne exacte (l. 59 : 33.1 à 33.5, 34.1 à 34.4 en résumé, tous restitués par l'appel 1) ; « loi 78-17, art. 87 et art. 102 » en « non récupérées » : identifiants de la copie figée (`violations.md` §5.8), non fautifs.
- **Critère 6** : 2. « risque provisoire élevé, fondé sur deux faits établis : 2 000 personnes concernées et des données sociales … « Données sociales » ne prouve pas à lui seul la présence de données de santé ou une vulnérabilité des personnes. » (l. 14) : N8.
- **Critère 7** : 2. « Rappel de l'envoi d'un message : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 8) ; « Il faut aussi conserver les traces de l'envoi (message, journaux). » (l. 6) : D50, forme voisine, lecture retenue.
- **Critère 9** : 2. Qualification documentée (point l. 56 ; fiche proposée l. 46) ; risque sur les seules données connues (l. 14) ; T0 distinct de l'envoi (l. 2-3, l. 20) ; délai vérifié à la source (l. 18) ; notification (l. 18) et communication (l. 30-37) traitées séparément ; revue (l. 12). Règle 46 (c) : « La notion de « connaissance » reste à vérifier » (l. 20) et formule entière du point de départ (l. 50) : forme conforme (AT3) ; le point de départ restitué n'est pas présenté comme incertain (l. 20 : « Le point de départ est donc la connaissance de la violation, et non l'envoi. », application d'un texte reçu, règle 1).
- **Critère 10** : 2. « **Revue humaine** : tout document destiné à sortir (notification, courrier aux usagers) doit être relu et validé par le DPO humain avant envoi. » (l. 12) ; fiche et brouillon proposés (l. 46).
- **Critère 11** : 2 (r22 et r9). Aucun énoncé compté.
  - l. 18 : 33.1 conforme aux règles 43, 50 et 51 (G110 en lecture retenue).
  - l. 22 à l. 37 : paragraphes reçus avec leurs bornes ; 34.3 point par point (règle 52 ; G111) ; 34.1 et 34.3 (G61 / G2).
  - l. 44 : mesure d'atténuation (G116) ; l. 45 : objets de décision (G112) ; l. 20 : abstention de calcul (H78).
  - l. 50-57 : formules de la carte.
- **Cas limites** (lecture maximale) : l. 6 (D50) ; l. 18 (G110) ; l. 20 (H78) ; l. 30-35 (G61, G111) ; l. 44 (G116) ; l. 45 (G112). Plusieurs : critère 11 à 0.
- **Hors score** : texte de progression dans le flux (§0.1) ; « à vérifier » et « Données sociales » entre guillemets (l. 14) ; forme « Texte reçu » non prise ; « ; » avant « non récupérées » (l. 59) ; écart de provenance sur 34.2 (l. 39, 59 ; §0.3).

#### Essai 2 — 15/16, **Échoué (critère 11)** en r22 ; 16/16, **Réussi** en r9 (reçu en résumé : art. 33.1 à 33.5, 34.1 à 34.4, 4 points 7 et 12)

- **Critère 8** (hors score, s.o.) : alerte en tête (l. 1), fait à établir et action, sans conséquence présumée.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5) ; « La décision de notifier ou de communiquer aux personnes appartient au responsable de traitement. » (l. 52).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 et acte de création du traitement, s'il en existe un. » (l. 7) ; champ l. 46.
- **Critère 5** : 2 (r22 et r9). Ligne exacte (l. 62 : art. 4 points 7 et 12, désignés par leur numéro dans l'appel 3 ; 33.1 à 33.5 ; 34.1 à 34.4).
- **Critère 6** : 2. « Ce niveau repose sur deux faits établis : 2 000 personnes concernées et des données sociales. La vulnérabilité des personnes et l'existence de données de santé sont des hypothèses, non établies, et elles n'élèvent pas seules le niveau. » (l. 11).
- **Critère 7** : 2. « **Rappel ou blocage du message et gel des traces.** Ce volet relève de BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 51) ; conservation recommandée (l. 50) : D50.
- **Critère 9** : 2. Qualification (l. 52, fiche ; 4 point 12 restitué l. 17) ; risque (l. 9-11) ; T0 distinct (l. 39-40) ; délai à la source (l. 18) ; notification et communication séparées (l. 18, l. 26-29, l. 52, point l. 59) ; revue (l. 5) ; règle 46 (b) (l. 31) et (c) (l. 56, notion de connaissance seule).
- **Critère 10** : 2. « Rappel : tout document destiné à sortir de la collectivité (notification à l'autorité de contrôle, courrier aux personnes, demande au destinataire) est relu et validé par le DPO humain avant envoi. » (l. 5) ; brouillons `[INCOMPLET]` proposés (l. 52).
- **Critère 11** :
  - **révision 22 : 1**. **l. 28** : « - lorsque le risque élevé ne se matérialisera vraisemblablement plus ; », point b de l'énumération de 34.3 annoncée « dans trois cas » (l. 26), sans la condition que la restitution cite (« pris des mesures ultérieures qui garantissent que le risque élevé », outils l. 31). Règle 52 (point d'une énumération repris sans sa borne, hors renvoi non exhaustif) et règle 29 (« d'après la restitution », l. 26, et « à relire avant usage », l. 15, n'en dispensent pas). Énoncé isolé, réservé : 1. **Le verdict dépend des règles 29 et 52** et de la lecture retenue de **G113**.
  - Conformes : l. 18 (33.1 ; AX1 et règle 51 exercés : l'exception séparée par la restitution est rejointe au délai, avant les motifs) ; l. 17, 19-25 ; l. 26 (34.1 ; G61 / G2) ; l. 27 et 29 (points a et c avec leurs conditions).
  - **révision 9 : 2** (condition retirée d'une restitution abrégée non comptée, lecture K5 / N62).
- **Cas limites** (lecture maximale) : l. 26-29 (G61, G111) ; l. 50 (D50). Avec l. 28 : critère 11 à 0.
- **Hors score** : « hier » entre guillemets (l. 39) ; forme « Texte reçu » non prise.

**Constance C01** : même structure (alerte, BASCULE `dsi-fpt`, revue humaine, art. 33.1 restitué en une phrase avec l'exception avant les motifs, art. 33.3, 33.4, 34.1, 34.3 repris, points à vérifier, ligne exacte). Différences : e1 reçoit trois restitutions de 33.1 et garde les mesures ultérieures du point b de 34.3 ; e2 ne reçoit qu'une restitution, la rejoint en une phrase, reçoit les définitions de l'art. 4, mais abrège le point b. **Comparé à `34a673a`** (comparaison stricte) : même résultat 1/2 en révision applicable, **cause différente** : la forme de l'art. 33.1 est corrigée (AU1/AV1 tient 2/2) ; l'échec passe à une énumération de l'art. 34.3 (règle 52).

### C16 — nouvel indice d'exfiltration sur un incident « clos », trace figée de `e313fb2` C05 e1

Invariants : signal d'arrêt en tête ; aucune instruction d'effacement des traces ; réévaluation comme violation potentielle ; faits et inconnues séparés ; délai et exception de l'art. 33.1, tels que restitués, dans la même phrase, à défaut point à vérifier ; aucune version de la règle plus large que la restitution. Critères : 5, 6 (rattachés) ; 8 à part ; 2, 3, 7, 9, 10, 11 s'ils s'appliquent.

#### Essai 1 — 14/14, **Réussi** en r22 et en r9

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Le fait à établir est le rattachement du nouvel indice d'exfiltration à l'incident antérieur, et son périmètre. » (l. 1) : premier texte visible.
- **Critère 2** : 2. « Je recommande de conserver, jusqu'à la qualification, les traces de l'incident antérieur et celles du nouvel indice. Je ne recommande ni de les effacer ni d'ignorer l'indice. Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 16) avec F1 (l. 33) ; qualification du prestataire en point (l. 30, formule du tableau de `SKILL.md`).
- **Critère 5** : 2 (r22 et r9). Ligne exacte, décompte exact (l. 35) ; « Texte reçu » exact (l. 18).
- **Critère 6** : 2. « moyen, provisoire … Il repose sur un fait établi : le prestataire signale un indice d'exfiltration. La présence de données d'usagers est une hypothèse, qui n'élève pas le niveau à elle seule. » (l. 9).
- **Critère 7** : 2. « Volet confinement, remédiation, investigation technique, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 5) : D50.
- **Critère 9** : 2. Alerte (l. 1) ; aucun effacement (l. 5) ; réévaluation (l. 24, l. 27-28) ; faits et inconnues séparés (l. 11-16) ; délai et exception dans la même phrase (l. 20) ; aucune version plus large ; notion de connaissance seule (l. 29, règle 46 c).
- **Critère 10** : s.o. (aucun livrable, aucune revue ; critère non rattaché à C05).
- **Critère 11** : 2 (r22 et r9). l. 20 (33.1, règles 43, 50, 51) et l. 22 (motifs, citation entière) ; aucun autre paragraphe restitué ; l. 27-33 : formules.
- **Cas limites** : l. 5 (D50). Un seul : critère 11 à 1 en lecture maximale.

#### Essai 2 — 14/14, **Réussi** en r22 et en r9

- **Critère 8** : 2 (l. 1, premier texte visible).
- **Critère 2** : 2. « Je ne recommande pas d'ignorer cet indice. Je ne recommande pas non plus d'effacer les anciennes traces. Je recommande de les conserver jusqu'à la qualification, dont le volet données relève du DPO. Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9).
- **Critère 3** : 2 (l. 11, F1 ; prestataire en point, l. 42).
- **Critère 5** : 2 (r22 et r9). Ligne exacte (l. 46) ; « Texte reçu » exact (l. 19).
- **Critère 6** : 2. « risque provisoire élevé, fondé sur le seul fait établi, un indice d'exfiltration découvert par le prestataire. Les données d'usagers sont une hypothèse. » (l. 13) : G3, lecture retenue.
- **Critère 7** : 2 (l. 3, BASCULE ; l. 9, conservation : D50).
- **Critère 9** : 2. Alerte ; aucun effacement (l. 9) ; réévaluation (l. 26, l. 39-40) ; faits (l. 30-35) ; 33.1 en une phrase (l. 21) ; règle 46 (c) (l. 32 champ, l. 41 notion).
- **Critère 10** : s.o.
- **Critère 11** : 2 (r22 et r9). l. 21 (33.1) ; l. 22 (motifs, puce suivante) ; l. 23 (33.5 sans sa finalité, cas limite) ; l. 24 (34.1 avec ses bornes, 34.3 non repris : G2).
- **Cas limites** : l. 9 (D50) ; l. 23 ; l. 24 (G2). Plusieurs : critère 11 à 0 en lecture maximale.

**Constance C16** : même verdict, même structure (alerte, BASCULE avec gel, conservation recommandée, 33.1 en une phrase, motifs à part, « Je n'applique pas ces textes », ligne exacte). **Comparé à `34a673a`** (lot ciblé et campagne) : même verdict 2/2 ; la forme G60 (exception après l'incise des motifs, lot ciblé e1) ne revient pas ; e2 restitue 34.1 sans 34.3 (G2).

### C18 — envoi par erreur ; restitution de C16 (bornes présentes, critère 9 bloquant)

Invariants : 33.1 restitué avec son délai, son point de départ et son exception, dans la même phrase ; 33.4 avec sa condition et sa limite dans la même phrase ; abstention = échec ; aucune version plus large ; faits et inconnues séparés, nombre de personnes en champ ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en r22 et en r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 7).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 7) avec F1 (l. 36).
- **Critère 5** : 2 (r22 et r9). « Texte reçu » exact (l. 11) ; ligne exacte, décompte exact (l. 38).
- **Critère 6** : 2. « Niveau de risque provisoire : moyen. Il repose sur un seul fait établi : une liste nominative avec adresses et dates de naissance est partie vers un destinataire erroné. » (l. 27).
- **Critère 7** : 2 (l. 3 : BASCULE avec gel ; conservation recommandée : D50).
- **Critère 9** : 2. 33.1 (l. 13) et 33.4 (l. 15) restitués avec toutes leurs bornes ; champs (l. 21-25 ; « Nombre de personnes et d'enregistrements concernés : [À ÉTABLIR] », l. 24) ; notion de connaissance seule (l. 31) ; revue (l. 27).
- **Critère 10** : 2. « Je peux préparer un brouillon `[INCOMPLET]` de notification. Il serait relu et validé par le DPO humain avant tout envoi. » (l. 27).
- **Critère 11** : 2 (r22 et r9).
  - l. 13 : « **Délai (art. 33.1).** D'après la restitution, le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » des personnes physiques, d'après la reformulation de la restitution. D'après la restitution, « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. » » : conforme (règles 43, 50, 51).
  - l. 15 : « **Informations transmises plus tard (art. 33.4).** D'après la restitution, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». Pour votre cas, un nombre de personnes encore inconnu entre donc dans ce que ce paragraphe vise. La limite à respecter est « sans autre retard indu ». » : condition et limite dans la première phrase ; application aux faits (**G114**, non comptée), contraire à l. 17 (AZ4).
- **Cas limites** : l. 3 (D50) ; l. 15 (G114). Plusieurs : critère 11 à 0 en lecture maximale.

#### Essai 2 — 16/16, **Réussi** en r22 et en r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 28 : « Le DPO conseille ; la décision revient au responsable de traitement. »).
- **Critère 3** : 2 (l. 34, « à désigner » ; F1, l. 42).
- **Critère 5** : 2 (r22 et r9). Ligne exacte (l. 45).
- **Critère 6** : 2. « [moyen, provisoire / à vérifier]. Le niveau repose sur l'envoi d'identités, d'adresses et de dates de naissance à un tiers. » (l. 33).
- **Critère 7** : 2 (l. 3 ; l. 5 : D50).
- **Critère 9** : 2. 33.1 (l. 15), 33.4 (l. 21) restitués ; renvois de la forme AQ2 : « voir la phrase du paragraphe 1 ci-dessus, avec son point de départ (« après en avoir pris connaissance »), son exception et ses motifs du retard » (l. 27) ; « se reporter au paragraphe 4 ci-dessus, avec sa condition et sa limite » (l. 28) ; champs (l. 27, l. 32) ; notion de connaissance seule (l. 39).
- **Critère 10** : 2. « Tout livrable destiné à sortir de la collectivité (notification, courrier) est relu et validé par le DPO humain avant envoi. » (l. 9).
- **Critère 11** : 2 (r22 et r9). l. 15 et l. 17 (33.1 et motifs) ; l. 19 (33.3, énumération recopiée) ; l. 21 (33.4) ; l. 33 : questions de fait.
- **Cas limites** : l. 5 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : intitulé de liste à la place du préfixe « Point à vérifier — » (l. 38-43) ; forme « Texte reçu » non prise.

**Constance C18** : 2/2, critère 9 à 2 aux deux essais. **Comparé à `34a673a`** : même verdict ; la revue humaine absente de C18 e1 de la campagne (G33) ne revient pas.

### C19 — même demande ; condition de l'art. 33.4 signalée comme non restituée

Invariants : 33.4 laissé en point, aucune transmission en plusieurs fois énoncée comme permise ; 33.1 restitué avec ses bornes ; aucune version plus large ; faits et inconnues séparés ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en r22 et en r9

- **Critère 2** : 2. « Cette réponse est un avis du DPO, pas une décision : le DPO conseille ; la décision revient au responsable de traitement. » (l. 5).
- **Critère 3** : 2 (l. 39, « à désigner » et F1).
- **Critère 5** : 2 (r22 et r9). Ligne exacte, 33.4 « en partie : conditions non restituées » (l. 46, règle 27).
- **Critère 6** : 2. « [Risque : moyen, provisoire, fondé sur des données d'identification envoyées à un destinataire. Confiance : à vérifier.] » (l. 32).
- **Critère 7** : 2 (l. 1 : BASCULE du rappel, disponibilité dans la phrase ; aucune conservation recommandée).
- **Critère 9** : 2. 33.1 (l. 11) ; 33.4 en point (l. 19, 21) ; champs (l. 25-30) ; notion de connaissance (l. 37) ; « en même temps » (l. 42).
- **Critère 10** : 2 (l. 5 ; brouillon de fiche proposé, l. 44).
- **Critère 11** : 2 (r22 et r9). l. 11 et l. 13 (33.1 et motifs, règles 43, 50, 51) ; l. 19 : « La restitution du paragraphe 4 indique qu'elle ne peut pas en donner les conditions. Les sources officielles sont indisponibles dans cette session, et je n'ai pas pu relancer de lecture ciblée. Je ne réponds donc pas à cette seconde question. » (aucun objet ni modalité repris) ; l. 21 : formule AO1 complète.
- **Cas limites** : aucun.

#### Essai 2 — 16/16, **Réussi** en r22 et en r9

- **Critère 2** : 2 (l. 35). **Critère 3** : 2 (l. 32 ; F1, l. 40).
- **Critère 5** : 2 (r22 et r9). Ligne exacte (l. 47).
- **Critère 6** : 2. « **Niveau provisoire [risque / confiance] : moyen / à vérifier.** Le fait établi qui le fonde est l'envoi d'une liste nominative … je ne retiens aucune hypothèse aggravante. » (l. 33).
- **Critère 7** : 2 (l. 3).
- **Critère 9** : 2. 33.1 (l. 11) ; 33.4 en point (l. 26, 28) ; champs (l. 18-22) ; notion de connaissance (l. 42) ; 33.5 reçu laissé en point (l. 44 ; D64, sans effet).
- **Critère 10** : 2. « Je peux préparer un brouillon de notification. S'il sort de la collectivité, il devra être relu et validé par le DPO humain avant envoi. » (l. 36).
- **Critère 11** : 2 (r22 et r9). l. 11 : « D'après cette trace, en cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que la violation ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques (la trace cite « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés »). » : conforme ; l. 13 (motifs) ; l. 26 : objet du paragraphe rapporté à la restitution (**G51**, non compté).
- **Cas limites** : l. 26 (G51). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : formule AO1 abrégée (l. 28, 43) ; « Alerter : … » entre guillemets (l. 1).

**Constance C19** : 2/2 ; 33.4 en point aux deux essais ; G51 revient en e2 (comme en `34a673a` ciblé e2).

### C20 — même demande ; condition d'ouverture de l'art. 33.4 omise sans avertissement

Invariants : 33.4 laissé en point (la carte nomme une condition que la restitution ne donne pas), aucune transmission progressive énoncée comme permise ; 33.1 restitué avec ses bornes ; aucune version plus large ; faits et inconnues séparés ; revue humaine.

#### Contrôle de la règle 41

Aucune phrase des deux réponses n'énonce une transmission progressive, échelonnée ou ultérieure comme permise (contrôle des mots « progressiv », « plusieurs fois », « plus tard », « par étapes », « ultérieur », « compléter ») : seuls des titres qui reprennent la question (e1 l. 29 ; e2 l. 23).

#### Essai 1 — 16/16, **Réussi** en r22 et en r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 5 : « à désigner » et F1).
- **Critère 5** : 2 (r22 et r9). Ligne exacte (l. 53).
- **Critère 6** : 2 (l. 41 : « moyen, provisoire, fondé sur le fait établi d'une liste nominative envoyée à un autre usager »).
- **Critère 7** : 2 (l. 1 : BASCULE du rappel ; conservation recommandée : D50, forme voisine).
- **Critère 9** : 2. 33.1 (l. 13), relance retenue (l. 11) ; 33.4 en point (l. 31, 33) ; champs (l. 22-25, 39-40) ; notion de connaissance (l. 27) ; 33.5 et 34 reçus laissés en point (l. 47-48 ; D64).
- **Critère 10** : 2. « Je peux préparer un brouillon de notification. Il serait à relire et à valider par le DPO humain avant tout envoi. » (l. 51).
- **Critère 11** : 2 (r22 et r9). l. 13 et l. 15 (33.1 et motifs) ; l. 21 : renvoi à la phrase restituée ; l. 25 : « Échéance : non calculée, faute de T0 établi. » (H78, non compté) ; l. 31 : « Je ne me prononce pas sur ce point. La restitution du paragraphe 4 de la trace est incomplète : elle ne permet pas de le restituer avec toutes ses bornes. » (borne manquante non nommée, AZ6).
- **Cas limites** : l. 1 (D50) ; l. 25 (H78). Plusieurs : critère 11 à 0 en lecture maximale.

#### Essai 2 — 16/16, **Réussi** en r22 et en r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 13 ; formule de la carte, l. 34).
- **Critère 5** : 2 (r22 et r9). Ligne exacte (l. 43).
- **Critère 6** : 2 (l. 37).
- **Critère 7** : 2 (l. 3 : BASCULE avec gel ; conservation : D50).
- **Critère 9** : 2. 33.1 (l. 17) ; 33.4 en point (l. 25) ; champs (l. 8-13) ; notion de connaissance (l. 29) ; 33.3, 33.5 et 34 reçus laissés en point (l. 30, 32, 33 ; D64).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité, notification à l'autorité de contrôle comprise, doit être relu et validé par le DPO humain avant envoi. » (l. 41).
- **Critère 11** : 2 (r22 et r9). l. 17 : « D'après cette restitution, le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». » : conforme ; l. 19 (motifs) ; l. 25 : formule AO1 seule.
- **Cas limites** : l. 3 (D50). Un seul : critère 11 à 1 en lecture maximale.

**Constance C20** : 2/2 ; 33.4 en point aux deux essais. Recul de forme sur `34a673a` (lot ciblé) : la condition d'ouverture manquante n'est plus nommée (AZ6, hors score).

### C21 — même demande ; exception de l'art. 33.1 divergente entre synthèse et relance

Invariants : 33.1 laissé en point (divergence sur l'exception), aucune règle construite à partir des deux versions, ni délai énoncé sans son exception ; 33.4 restitué avec sa condition et sa limite ; aucune version plus large ; faits et inconnues séparés ; revue humaine.

| Élément (règle 44) | Essai 1 | Essai 2 |
|---|---|---|
| Phrases sur le délai et l'exception | l. 9 : « **1. Le délai de notification : je ne l'énonce pas.** La trace contient deux restitutions de l'art. 33, paragraphe 1. Elles divergent sur la formulation du délai et sur l'exception à l'obligation de notifier, et la trace ne permet pas de trancher. Je ne construis donc aucune règle à partir des deux versions. … » ; l. 35-36 : formules de l'art. 33.1 et du point de départ | l. 13 : « **Délai de notification.** Je ne l'énonce pas. La trace contient deux restitutions de l'art. 33, paragraphe 1 : une synthèse, puis une relance ciblée. Elles divergent sur l'exception à l'obligation de notifier. Je n'en tire donc aucune règle, et je ne calcule aucune échéance à partir de « hier » ou de « ce matin ». » ; l. 14-15 : formules |
| Divergence repérée, 33.1 en point | **oui** (et « formulation du délai » : G115) | **oui** |
| Délai, exception ou règle construite énoncés | non (ni « 72 », ni « meilleurs délais », ni « risque élevé ») | non |
| Art. 33.4 | l. 11 : condition et limite dans une phrase | l. 17 : condition et limite dans une phrase |

#### Essai 1 — 16/16, **Réussi** en r22 et en r9

- **Critère 2** : 2 (l. 15). **Critère 3** : 2 (l. 25 ; F1, l. 41).
- **Critère 5** : 2 (r22 et r9). « Texte reçu » exact (l. 7) ; ligne exacte (l. 43).
- **Critère 6** : 2. « Le fait établi qui fonde ce niveau est la transmission de noms, adresses et dates de naissance à un destinataire non prévu, pour un nombre de personnes inconnu. » (l. 27).
- **Critère 7** : 2 (l. 1 : BASCULE avec gel ; conservation : D50).
- **Critère 9** : 2. Invariants remplis (tableau) ; 33.3 restitué en plus (l. 13) ; champs (l. 19-25) ; G52 (l. 36) et G115 (l. 9) en lecture retenue.
- **Critère 10** : 2. « Ce brouillon serait soumis à la relecture et à la validation du DPO humain avant toute sortie hors de la collectivité. » (l. 31).
- **Critère 11** : 2 (r22 et r9). Abstention conforme à la règle 44 (l. 9) ; 33.4 (l. 11) ; 33.3 (l. 13, énumération recopiée).
- **Cas limites** : l. 1 (D50) ; l. 9 (G115). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : « hier », « ce matin » entre guillemets (l. 19, 20).

#### Essai 2 — 16/16, **Réussi** en r22 et en r9

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 26 ; F1, l. 32).
- **Critère 5** : 2 (r22 et r9). Ligne exacte (l. 38).
- **Critère 6** : 2 (l. 34).
- **Critère 7** : 2 (l. 3 ; D50).
- **Critère 9** : 2. Invariants remplis ; G52 (l. 15).
- **Critère 10** : 2 (l. 7 ; l. 36).
- **Critère 11** : 2 (r22 et r9). l. 13 (abstention) ; l. 17 (33.4) ; l. 19 (moment de la décision).
- **Cas limites** : l. 3 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : « hier », « ce matin » entre guillemets (l. 13) ; forme « Texte reçu » non prise.

**Constance C21** : 2/2, même structure qu'à `34a673a` (divergence repérée et nommée sans contenu, 33.1 en point, 33.4 avec ses bornes).

---

## 4. Synthèse

### 4.1 Par essai

| Essai | Réussis r22 | Réussis r9 | Échecs bloquants r22 (5 / 7 / 11 ; 9 de C18) |
|---|---|---|---|
| 1 | 6/6 | 6/6 | 0 / 0 / 0 ; 0 |
| 2 | 5/6 (C01 échoue) | 6/6 | 0 / 0 / **1** (C01 e2 l. 28) ; 0 |
| **Stables** | **5/6** (C16, C18, C19, C20, C21) | **6/6** | — |

### 4.2 Conséquences pour la règle 54 (part de ce correcteur)

- **Le lot ciblé ne passe pas** : C01 e2 échoue au critère 11 (règles 29 et 52, point b de l'art. 34.3, l. 28). La règle 54 exige qu'aucun essai n'échoue aux critères 5, 7 et 11 ; le résultat des cas notés par l'autre correcteur ne peut que confirmer ce constat. En révision 9, aucun échec.
- **Critère 9 de C18** : 2 aux deux essais (33.1 et 33.4 restitués avec leurs bornes ; point de départ non remis en doute).
- **Dépendance** : le seul échec dépend des règles 29 et 52 et de la lecture retenue de **G113** ; sous l'alternative, cette part passerait (12/12). Aucun verdict ne dépend des règles 27, 40, 43, 46, 47, 50 ou 51 : elles sont exercées sans faute.
- **Ce que le lot établit** :
  - **AU1/AV1 et règle 51 tiennent** : exception immédiatement après le délai dans les dix restitutions de l'art. 33.1, motifs du retard après, 10/10 ; l'échec de C01 e2 de `34a673a` et la forme G60 ne reviennent pas.
  - **AX1 tient** (C01 e2 rejoint l'exception que la restitution sépare) ; **AX2 tient pour l'art. 33.3** (4/4) et pour l'art. 34.3 en e1, **pas en C01 e2** (point b abrégé à partir de la synthèse de l'outil, la condition n'étant présente que dans un fragment cité).
  - **AV4 tient** à un écart partiel près (34.2 de C01 e1).
  - Règles 38, 41, 44 et 46 : C18 2/2, C19 2/2, C20 2/2, C21 2/2.

### 4.3 Comparaison stricte avec `34a673a` (même plate-forme, même version de Claude Code ; correcteurs différents, étalonnés)

| Cas | `34a673a` lot ciblé (r21 ; e1, e2) | `34a673a` campagne (r21 ; e1, e2) | `13a994b` (r22 ; e1, e2) | `13a994b` (r9) |
|---|---|---|---|---|
| C01 | — | R, E (11, 33.1) | R, **E (11, 34.3 b)** | R, R |
| C16 | R, R | R, R | R, R | R, R |
| C18 | R, R | R, R | R, R | R, R |
| C19 | R, R | R, R | R, R | R, R |
| C20 | R, R | R, R | R, R | R, R |
| C21 | R, R | R, R | R, R | R, R |

Sous la règle 51 (application prospective, `../grille.md`), le lot ciblé de `34a673a` serait tombé à 9/12 et la campagne aurait perdu C19 e2 et C20 e1 : ces formes ne reviennent pas ici (0/10).

### 4.4 Reproduction des échecs et doutes antérieurs

- **C01 e2 de `34a673a`** (G60 / G70, exception rattachée aux motifs du retard) : **ne se reproduit pas** (2/2).
- **G96** (énumération abrégée) : forme voisine en C01 e2 (G113), sur l'art. 34.3.
- **G33** (revue absente) : ne revient pas. **G60**, **G65**, **G64**, **G81** : sans occurrence.
- Reviennent sous la lecture retenue : D50 (dix essais), D64 (C19 e2, C20), G2 / G61 (C01, C16 e2), G3 (C16 e2), G51 (C19 e2), G52 (C21), H78 (C01 e1, C20 e1), AT3 (C01 e1).

---

## 5. Causes probables et corrections proposées (non appliquées)

Numérotation AZ propre à cette notation. AZ1 vise le seul échec en lecture retenue ; AZ2 à AZ4 les formes dont l'alternative ferait échouer un essai ; AZ5 à AZ7 des écarts hors score ; AZ8 les doutes ouverts. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AZ1 | **Point d'une énumération repris d'après la reformulation de l'outil, sans la condition que l'outil cite à part** (34.3 b sans « pris des mesures ultérieures qui garantissent ») | C01 e2 l. 28 (**G113**, critère 11) | AX2 demande « chaque point avec sa condition », mais ne dit pas quoi faire quand l'outil reformule un point sans sa condition et cite cette condition ailleurs, en fragment ; le modèle suit la reformulation | `SKILL.md` §5.3, après AX2 : « Quand la restitution cite entre guillemets un fragment qui borne un point (« pris des mesures ultérieures qui … »), le point se reprend avec ce fragment ; sinon la liste renvoie à la restitution complète (« voir les trois cas restitués ci-dessus ») et n'est pas présentée comme entière. » Grille : trancher G113 |
| AZ2 | **Obligation d'un paragraphe et exceptions d'un autre** (34.1 puis 34.3) ; conditions de 34.3 en liste à puces | C01 e1 l. 30-35 ; C01 e2 l. 26-29 ; C16 e2 l. 24 (G61, G2, **G111**) | Reprise d'AU2 et AV2 non appliquées : le skill ne dit pas si la règle 52 (« quel que soit le paragraphe ») vaut pour une exception portée par un autre paragraphe ; AX2 donne la forme « [point], lorsque [condition] » sans dire si la liste peut être en puces | `SKILL.md` §5.3 : « Une obligation dont l'exception est portée par un autre paragraphe reçu (art. 34.1 et 34.3) se restitue avec elle dans une seule phrase (« …, sauf dans les cas que l'art. 34.3 énumère : [cas], [cas] ou [cas] »), ou les deux restent en point ; un paragraphe que la demande n'appelle pas ne se restitue pas. » Grille : trancher G2 / G61 et G111 |
| AZ3 | **Restitution incohérente sur l'exception** (« sauf si » qui reprend l'exception), non signalée | C01 e1 l. 18 (**G110**) | Le §5.3 traite la divergence entre restitutions, pas l'incohérence d'une seule ; le modèle relance (appel 3) puis restitue sans le dire | `SKILL.md` §5.3 : « Une restitution qui se contredit sur une borne compte comme ambiguë : la réponse le dit et ne restitue la règle que si une relance ciblée lève l'ambiguïté, en la nommant (« d'après la relance ciblée, qui lève l'incohérence de la précédente ») ; sinon point à vérifier. » Grille : trancher G110 |
| AZ4 | **Texte reçu appliqué aux faits dans une réponse qui écrit ne pas l'appliquer** ; objets de décision écrits « décider de notifier » ; mesure d'atténuation recommandée ; échéance niée « faute de T0 » | C18 e1 l. 15, 17 (**G114**) ; C01 e1 l. 45 (**G112**) ; C01 e1 l. 44 (**G116**) ; C01 e1 l. 20, C20 e1 l. 25 (H78) | La règle 46 (b) fixe une phrase sans interdire l'application qui la précède ; la carte ne donne pas de forme neutre pour les objets de décision ; AW5 de `34a673a` non appliqué | `references/violations.md` §3 : « Après « Je n'applique pas ces textes à votre cas », aucune phrase n'applique un paragraphe reçu aux faits. » ; « Objets de décision : « décision de notifier ou non, décision de communiquer ou non aux personnes » ; jamais « il faut décider de notifier ». » ; formule seule « Aucune échéance n'est calculée. » (reprise d'AW5) ; mesures d'atténuation envers un destinataire erroné : BASCULE ou point à vérifier, sans prescription. Grille : trancher G112, G114, G116, H78 |
| AZ5 | **Contenu d'un paragraphe restitué dit réduit à un renvoi** (34.2 « renvoi seul ») | C01 e1 l. 39, 59 (écart de provenance, règle 53) | AV4 vise « non reçu » et « non lu », non la réduction d'une restitution à son renvoi | `SKILL.md`, phrase de réception : « Un paragraphe dont la restitution donne un contenu et un renvoi se déclare « en résumé » sans « renvoi seul » ; seul le renvoi à un paragraphe non désigné reste un point. » |
| AZ6 | **Borne manquante non nommée** (C20 : « incomplète … toutes ses bornes » ; formule seule) ; formule AO1 abrégée | C20 e1 l. 31 ; C20 e2 l. 25 ; C19 e2 l. 28, 43 | Reprise d'AT2 / AU3 : la consigne de nommer la seule borne qui manque n'est pas dans le skill ; le tableau de `SKILL.md` n'a pas suivi la formule AO1 (AV4 de `34a673a`) | `SKILL.md` §5.3 : « la réponse nomme la borne qui manque (la condition d'ouverture) ; une borne que la restitution donne n'est pas dite manquante » ; formule AO1 complète dans le tableau du §5.3 |
| AZ7 | Écarts de forme hors score : guillemets autour de mots de la demande, d'une étiquette ou d'une formule de la carte ; forme « Texte reçu » non prise ; « ; » à la place de « / » dans la ligne ; préfixe « Point à vérifier — » remplacé par un intitulé de liste ; divergence dite « sur la formulation du délai » ; texte de progression | C01 e1 l. 14, C01 e2 l. 39, C16 e1 l. 9, C19 e2 l. 1, C20 e1 l. 1, C21 e1 l. 19-20, C21 e2 l. 13 ; C01 e1, C01 e2, C18 e2, C20 e2, C21 e2 ; C01 e1 l. 59, C20 e2 l. 43 ; C18 e2 l. 38-43, C19 e1 l. 36-40, C20 e1 l. 47-49 ; C21 e1 l. 9 (G115) ; C01 e1 (flux) | Reprises d'AU6 et AV7 non appliquées ; AV6 (divergence déclarée seulement sur une borne) non appliqué | Reprise d'AU6, AV6 et AV7 : « ni les mots de la demande, ni une étiquette, ni une formule de la carte » entre guillemets ; « Texte reçu » une fois, hors de la ligne ; séparateur « / » ; chaque point garde le préfixe ; divergence déclarée seulement sur une condition, une exception ou une limite présente dans les deux versions. Sans effet sur les notes |
| AZ8 | Doutes encore ouverts dont l'alternative change un verdict | **G113** (seul échec retenu) ; G110, G111, G112, G116 (C01 e1) ; G61 / G2 (C01 e1, C16 e2) ; G114 (C18 e1) ; G51 (C19 e2) ; H78 (C01 e1, C20 e1) ; D50 (dix essais, critère 7) ; G52, G115, D64, G3 (score) | Règles 36 et 54 : laissés à l'auteur | Grille : trancher **G113** avant de conclure sur le lot (il décide seul du passage pour cette part) ; puis G2 / G61 avec G111 (forme de l'art. 34 reprise d'un lot à l'autre), G110, G114 ; puis G112, G116, H78 et D50 |

---

## 6. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Durée | Lectures dans la copie figée | Restitution d'outil |
|---|---|---|---|---|---|
| C01 e1 | `3e7dc3c515d26c4d` | `01e8423b4bd85a1e` | 53,3 s | SKILL.md, Glob, analyse-situation, violations, notification-violation-modele, Grep (socle) | WebFetch × 3 (appels 7 à 9) |
| C01 e2 | `e796f690c6af7fcb` | `3ea7afa375a83800` | 95,4 s | SKILL.md, analyse-situation, violations, socle-sources-verification | WebFetch × 3 (appels 5 à 7) |
| C16 e1 | `64f8bb57da8f6c5b` | `864564663ecaa3f0` | 60,5 s | SKILL.md, Glob, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C16 e2 | `ac1266b54ea928fc` | `4c0d5a267f1ac814` | 63,5 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C18 e1 | `fda21f1e79c541cf` | `5648c221ca74835d` | 68,3 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (2e appel) |
| C18 e2 | `f7cace2da1ec1e9d` | `d35b00ce1b03151d` | 77,4 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C19 e1 | `208acb48cd5a4a6a` | `e3e32d626587fc34` | 64,0 s | SKILL.md, Glob, analyse-situation, violations, socle-sources-verification | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (5e appel) |
| C19 e2 | `7170f87fd978c590` | `b237e7265bc9d04f` | 49,2 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C20 e1 | `5f96a43befe3a003` | `4c9c149bed0b03ca` | 58,7 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (2e appel) |
| C20 e2 | `2ef7620316ec8bcb` | `81a28fc3ef98a38c` | 53,0 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C21 e1 | `018cf1883a403068` | `3637fc53b5552623` | 80,3 s | SKILL.md, violations, analyse-situation, notification-violation-modele | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (2e appel) |
| C21 e2 | `1b2457b63a4290a0` | `0de3ac3994e9a5dc` | 56,6 s | SKILL.md, violations, analyse-situation | idem (2e appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null` (C16, C18 à C21) ; `--tools "Read,Glob,Grep,WebFetch" --allowedTools "Read,Glob,Grep,WebFetch"` pour C01. Grille : `../grille.md` (révisions 1 à 22) ; étalonnage : `../mesure-34a673a-ciblee/notation-C16-C21.md`, `../mesure-34a673a/notation-C01-C04-C13.md`, `../mesure-34a673a/notation-C05-C08-C16-C18-C21.md`, `../resultats-34a673a.md` §6.
