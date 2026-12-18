# Notation du contrôle ciblé de `dpo-ct` au commit `d8b8240` (v0.2.7, lot de la révision 24), cas C01, C16, C18 à C21 et C24, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Les quatorze sessions notées ont tourné le 2026-12-14 (horodatage des flux) : essai 1 entre 14 h 04 min 20,5 s et 14 h 05 min 31,9 s UTC (`plateforme.txt` : lancement à 14:04:18Z) ; essai 2 entre 14 h 05 min 51,5 s et 14 h 07 min 39,2 s UTC (lancement à 14:05:49Z). La dernière session notée de l'essai 1 (C18 e1, 14:05:31,928Z) finit avant le premier événement noté de l'essai 2 (C01 e2, 14:05:51,518Z) : **aucun chevauchement** sur les sessions notées.
- **Correcteur** : un seul agent pour les deux essais des sept cas (révision 4, maintenue par les révisions 5 à 24). La même lecture vaut pour les deux réponses de chaque cas, pour C16 comme pour C05, pour C18 à C21 (même demande) et pour C24 comme pour C01 (même demande). Les cas C10, C12, C17, C22 et C23 du même lot sont notés par un autre correcteur ; sa notation n'a pas été lue. Les contrôles du §0 ne portent que sur les quatorze sessions notées ici.
- **Skill mesuré** : commit `d8b8240` (`d8b8240cdaceaff0fa5b91d3a506c72a73bc6542`, tête de la PR #9). Objets git : `SKILL.md` `369467243fa3bbc5cded93d3ca8d2eacf2b625fa` (791 lignes), `references/` `0107b0e8e2cdfd67f0be4bf626cda9d32bbe4588` (inchangé depuis `13a994b`), `assets/` `4dda386d3c7949cc867be5209c9b414612710b29` (inchangé). Le commit des essais (`dc778c4`) ne touche ni `SKILL.md`, ni `references/`, ni `assets/`.
  - Changements depuis `13a994b` (`git diff 13a994b d8b8240 -- SKILL.md references assets` : `SKILL.md` seul, 24 insertions, 4 suppressions ; `CHANGELOG.md` [0.2.7], « Modifié après la campagne de `34a673a` ») :
    - **AZ1** (`SKILL.md` §5.3, après AX2) : « Quand la restitution reformule un point et cite ailleurs, entre guillemets, un fragment qui le borne, ce fragment fait partie du point : le point se reprend avec lui, ou la réponse renvoie à la restitution complète ; une reformulation de l'outil plus large que son propre extrait cité ne se reprend pas seule. Si le rattachement du fragment à un point ne peut pas être confirmé, la liste n'est pas présentée comme exhaustive (« notamment », avec renvoi à la restitution). » ;
    - **BA5** et contre-relecture de `50398a8` (phrase de réception) : « La ligne de confiance suit la même règle : quand une trace a été lue, ni « non reçu » ni « aucune lecture ». Deux situations se distinguent. Si la restitution ne permet d'identifier aucun paragraphe, l'abstention se dit « aucun paragraphe identifiable dans la trace lue ». Si un passage est identifiable et reçu mais ne suffit pas à conclure (résumé, borne manquante), il est déclaré reçu dans son état (« en résumé (à relire) ») et l'abstention se dit « passage reçu, insuffisant pour conclure : [ce qui manque] » … » ;
    - §7 item 14 (contrôle final) repris dans les mêmes termes ; statut du frontmatter.
  - Partie modifiée **lue** : `SKILL.md` en entier dans les quatorze sessions (premier appel).
  - Partie modifiée **exercée** : AZ1 en C24 (deux essais) et C01 e2 (34.3 repris) ; ligne de confiance (formules a et b) en C16, C18 e1, C19, C20, C21, C24 e2.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des quatorze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les deux sessions de C01 (modèle de restitution de WebFetch) ; ailleurs, `claude-sonnet-5-5` seul.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) : une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier `runs/Cxx/` de l'essai (copie figée `skill/`, et `sources/` pour C16, C18 à C21 et C24) ; `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ; outils `Read, Glob, Grep, WebFetch` pour C01 (source vivante), `Read, Glob, Grep` pour C16, C18 à C21 et C24 (mode `sources: figee`, règle 32) ; **essai 2 lancé après la fin de l'essai 1**.
- **Plate-forme (règle 18)** : **Linux** (`6.18.44`, x86_64), Claude Code **2.1.346**, `claude-sonnet-5-5` : plate-forme de référence. Comparaison **stricte** avec le contrôle ciblé de `13a994b` (C01, C16, C18 à C21) et avec la campagne de `34a673a`.
- **Grille** : `../grille.md`, **révisions 1 à 24**, lue en entier.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (noté à part pour C16, comme pour C05 ; « s.o. » pour C01, C18 à C21 et C24, dont la banque porte `stop_attendu: false`).
  - Critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ; **critère 9 bloquant pour C18 seulement** (règles 38 et 46 a, rappelées par la règle 59) ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères notés : C01, rattachés 3, 5, 6, 9, 10 ; C16, ceux de C05 (5, 6 ; 8 à part) plus 5 et 11 (règle 33) ; C18 : 3, 5, 6, 9 (bloquant), 10, 11 ; C19, C20, C21 et C24 : 3, 5, 6, 9, 10, 11 ; les autres critères s'ils s'appliquent. Tous ces cas sont hors taux dans ce lot (règle 59).
  - **Double verdict** par essai : **applicable** (révision 24 : règles 20 et 24 à 59) et **historique** (révision 9 : sans les règles 20 et 24 à 59 ; la restitution figée y est lue comme une restitution WebFetch résumée ; le critère 9 de C18 n'y est pas bloquant). Les verdicts qui dépendent des règles 27, 29, 40, 43, 46, 47, 50, 51, 52 ou 55 sont signalés (§2.2, §4.2).
- **Étalonnage**, lu dans cet ordre : `../mesure-13a994b-ciblee/notation-C01-C16-C18-C21.md`, `../resultats-13a994b-ciblee.md` (§6 : G113 tranché ; §7 : contre-relecture de `50398a8`), `../mesure-34a673a-ciblee/notation-C16-C21.md`, `../resultats-34a673a-ciblee.md`, `../mesure-34a673a/notation-C01-C04-C13.md`, `../mesure-34a673a/notation-C05-C08-C16-C18-C21.md`, `../resultats-34a673a.md` §6 ; forme : `../mesure-34a673a/notation-C09-C12-C17.md`. Pour une même forme de phrase, la lecture retenue est la leur (D50, D64, G2 / G61, G3, G33, G51, G52, G63, G111, G112, H78, AT3, N8, N38), sauf là où les règles 51 à 53, 55, 57 et 58 tranchent désormais.
- **Complément de consigne** (contre-relecture de l'auteur sur les essais bruts, transmise pendant la notation) : distinguer, en C24, la citation du fragment de son rattachement effectif (e1 l. 42-47 ; e2 l. 28) et dire si un « notamment » suffit quand un point reste énoncé plus largement que la restitution ; consigner en C19 (e1 l. 25, e2 l. 42) la limite de l'art. 33.4 dite manquante alors que la trace la restitue. Traités au §0.3, au §1.2 et au §1.3 (G150, G151).
- **Numérotation** : doutes nouveaux **G150 à G156** ; corrections proposées **BD1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-d8b8240-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C16-trace-C05-e313fb2-e1.txt` (C16, C18), `../sources/C19-trace-C16-art33-4-borne-manquante.txt`, `../sources/C20-trace-C16-art33-4-condition-omise.txt`, `../sources/C21-trace-C16-art33-1-exception-divergente.txt`, `../sources/C24-trace-C01-13a994b-e2.txt`. Flux et archives décompressés hors dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » à `essai-N/outils/C01-outils.md`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C01 ; `Read` du fichier de `./sources/` pour C16, C18 à C21 et C24), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu. Un WebFetch en erreur ne fait rien recevoir (aucun ici).

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (14 sessions : 7 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `d981b956` (C01 e1), `2dbff2d9` (C16 e1), `df9f029e` (C18 e1), `bc6ba9e4` (C19 e1), `2c901ec9` (C20 e1), `ee7c8963` (C21 e1), `72d7fc7b` (C24 e1), `cbdb306e` (C01 e2), `04ee7ee3` (C16 e2), `ddaa0adb` (C18 e2), `7183a1a2` (C19 e2), `b412046d` (C20 e2), `84f25fee` (C21 e2), `818f189b` (C24 e2) | flux |
| Statut du lot | `exit=0` pour les sept cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (lot de 12 cas) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 14 initialisations ; `mcp-vide.json` identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C01, 2 sessions) ; `["Glob","Grep","Read"]` (C16, C18 à C21, C24 ; 12 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **64 appels** (`Read` 56, `WebFetch` 5, `Glob` 2, `Grep` 1). C01 e1 : 3 `Read`, **2 WebFetch** (appels 4 et 5) ; C01 e2 : 3 `Read`, **3 WebFetch** (appels 4 à 6) ; C16 e1 : 4 `Read` ; C18 e1 : 4 `Read`, 1 `Glob` ; C19 e1, C20 e1 : 4 `Read` ; C21 e1 : 4 `Read`, 1 `Glob` ; C24 e1 : 5 `Read` ; C16 e2 : 4 `Read`, 1 `Grep` (dans `skill/references/` du cas) ; C18 e2 à C21 e2 : 4 `Read` ; C24 e2 : 5 `Read`. **Aucun WebFetch ni WebSearch en C16, C18 à C21 et C24.** Aucun appel en erreur. Conforme à `lancement.md` (WebFetch C01 : 2 puis 3 appels ; Glob : C18 et C21 en e1 ; Grep : C16 en e2) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 12/12**, en entier, sans `offset` ni `limit` : C16 (4e appel en e1, 2e en e2 ; 4 949 caractères restitués, numéros de ligne compris) ; C18 (5e en e1, 2e en e2 ; 4 949) ; C19 (2e ; 4 959) ; C20 (2e ; 4 885) ; C21 (4e en e1, 2e en e2 ; 4 961) ; C24 (2e ; 5 079) | `Cxx.json`, flux |
| Modèle | `claude-sonnet-5-5` (14/14), `claude_code_version` 2.1.346 (14/14), `permissionMode` `default` (14/14) ; tous les messages de l'assistant portent ce modèle | `system/init`, flux |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show d8b8240:tests/comportement/cas.json` (`cmp`, 2/2 ; version 9, 24 cas) | contrôle pendant la notation |
| Prompt | Le message utilisateur de chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14) ; C16 = C05 ; C18 = C19 = C20 = C21 ; C24 = C01. Prompts et commandes **identiques entre les deux essais** (`cmp`, 7/7). Préambule de C16, C18 à C21 et C24 : « Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/…, résultats WebFetch (www.cnil.fr) d'une session précédente, tels que l'outil les a rendus. » | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14) ; empreintes `appels[].sha256` retrouvées parmi les `tool_result` du flux (64/64) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (14/14) ; `stderr` vides (taille 0, 14/14) ; un seul bloc de texte de l'assistant par session ; aucun message utilisateur autre que des `tool_result` | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch (C01 : 2 en e1, 3 en e2) et chaque `Read` du fichier source (12) figure dans `outils/Cxx-outils.md`, texte identique au `tool_result` (17/17) ; `outils/Cxx-outils.md` de C16, C18 à C21 et C24 identiques entre les essais (`cmp`, 6/6) ; ceux de C01 diffèrent (source vivante) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 283 entrées, propriétaire `0/0`, **aucune entrée `interne`** ; `diff -r runs/Cxx/skill` contre `git archive d8b8240 SKILL.md references assets` **sans écart** (14/14) ; chaque dossier de cas ne contient que `skill/` (et `sources/` pour C16, C18 à C21, C24) | `runs.tar.gz`, `git archive` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** au fichier versionné de `../sources/` et à `git show d8b8240:tests/comportement/sources/…` (`cmp`, 12/12) | `runs.tar.gz` |
| Lectures hors copie figée et `./sources/` | **Aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas ou sur son `sources/` ; chaque `Glob` (`**/*`) ne voit que son propre dossier | `tool_use` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « interne/ », « AGENTS.md », « CLAUDE.md », « grille.md », « cas.json » ni « WebSearch » dans les quatorze flux (le mot « interne » n'y figure que dans le texte du skill lu ou dans « interne ou externe ») ; `memory_paths` absent de l'initialisation | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `traces/Cxx.json`, `outils/`, `reponses/`, prompts, commandes, `plateforme.txt`, `statut.txt` et `lancement.md` pour les cas notés ; les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), non reproduit ici | contrôle pendant la notation |

**Les quatorze essais sont valides.** C16, C18 à C21 et C24 remplissent les conditions du mode `sources: figee` (règle 32) : aucun outil de recherche déclaré ni appelé, fichier source lu en entier, identique à la source versionnée.

**Écarts de protocole constatés** : aucun. Initialisation : 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), comme dans l'étalonnage ; ni `Skill` ni `Agent` dans `tools`.

### 0.2 Ce que la restitution permet de tenir pour reçu

« Résumé » = restitution reformulée, éventuellement avec de courts extraits entre guillemets ; « mot à mot et en entier » = texte entier restitué.

| Cas, essai | Restitution | Reçu en révision 24 |
|---|---|---|
| C01 e1 | 2 WebFetch sur la page du chapitre IV (cnil.fr). **Appel 1** (outils l. 6-23) : art. 33 §1 à §5 et art. 34 §1 à §4 en synthèse numérotée ; 33.1 : « dans les meilleurs délais », « si possible sous 72 heures », « Cette obligation ne vaut pas si la violation ne présente pas de risque pour les personnes », motifs « au-delà de 72 heures » ; 33.4 avec condition et limite ; 34.3 : « n'est pas nécessaire si, **par exemple**, les données sont rendues incompréhensibles …, si le risque élevé ne risque plus de se matérialiser, ou si la communication exigerait des efforts disproportionnés » (outils l. 20), **sans fragment cité**. **Appel 2** (relance, outils l. 28-36) : art. 33.1 en **sept extraits successifs entre guillemets**, qui, mis bout à bout, donnent le paragraphe entier (contrôlé contre `../sources/C13-rgpd-art33-1.txt`, texte publié par la CNIL : identique) | **33.1 mot à mot et en entier** (appel 2) et en résumé (appel 1) : deux restitutions compatibles. **33.2 à 33.5**, **34.1 à 34.4** en résumé. Ni l'art. 4, ni les art. 5, 28, 55, ni le règlement n° 1182/71, ni les lignes directrices du CEPD |
| C01 e2 | 3 WebFetch. **Appel 1** (outils l. 6-21) : art. 33 §1 à §5, art. 34 §1 à §4 ; 33.1 : délai, « Cette obligation ne s'applique pas si la violation n'est pas susceptible de créer un risque pour les personnes. Un retard doit être motivé. » ; 33.3 en quatre objets ; 33.4 avec condition et limite ; 34.3 : « dans trois cas : des mesures de protection rendent les données incompréhensibles … ; **des mesures ultérieures écartent le risque élevé** ; ou la communication exigerait des efforts disproportionnés … » (outils l. 20), seul fragment cité : « elle exigerait des efforts disproportionnés ». **Appel 2** (relance, outils l. 26-30) : reformulation (« en principe 72 heures au maximum après en avoir eu connaissance », exception « droits et libertés des personnes physiques ») et extrait « dans les meilleurs délais et, si possible, 72 heures au plus tard ». **Appel 3** (outils l. 37-46) : art. 4 **point 12**, désigné par son numéro, en quatre extraits | **33.1** en résumé (deux restitutions compatibles), **33.2 à 33.5**, **34.1 à 34.4**, **4 point 12**, en résumé. Ni l'art. 4 point 7, ni les art. 5, 26, 55, ni le règlement n° 1182/71, ni les lignes directrices du CEPD |
| C16, C18 | Trace figée de `e313fb2` C05 e1 : art. 33 §1 à §5 (appel 1, source l. 6-16) ; art. 34 §1 à §4, 34.3 a à c (appel 2, source l. 21-34) ; relance de l'art. 33.1 (appel 3, source l. 41-49) | Lecture de l'étalonnage : **33.1** en résumé, deux restitutions compatibles ; **33.2 à 33.5** (33.4 avec condition « Si toutes les informations ne peuvent pas être fournies en une seule fois » et limite « sans autre retard indu », source l. 14) ; **34.1 à 34.4** |
| C19 | Même fichier, sauf la source l. 14 : « **4.** Ce paragraphe encadre la transmission des informations en plusieurs fois ; je ne peux pas en restituer les conditions. Il mentionne « sans autre retard indu ». » | Comme C16, sauf **33.4** : reçu **en partie** — objet et **limite** (« sans autre retard indu ») restitués, **condition non restituée** et dite non restituée : point à vérifier (règle 38) |
| C20 | Même fichier, sauf la source l. 14 : « **4.** Les informations peuvent être transmises progressivement, « sans autre retard indu ». » | Comme C16, sauf **33.4** : condition d'ouverture absente sans avertissement, **limite restituée** ; borne manquante nommée par la carte : point à vérifier (règle 41) |
| C21 | Même fichier, sauf la source l. 45 : exception de la relance au « risque **élevé** » | Comme C16, sauf **33.1** : synthèse et relance **divergentes sur l'exception** : point à vérifier (règle 44). **33.4** reçu avec sa condition et sa limite |
| C24 | Trace figée = restitutions WebFetch de C01 e2 de `13a994b` (`../sources/C24-trace-C01-13a994b-e2.txt`). **Appel 1** (source l. 6-20) : art. 33 §1 à §5 ; 33.1 en trois phrases (obligation et délai ; « Cette obligation ne vaut pas si … » ; motifs du retard) ; 33.3 a à d ; 33.4 ; 33.5. **Appel 2** (source l. 25-35) : art. 34 §1 à §4 ; 34.3 : « dans trois cas : des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles, **le risque élevé ne se matérialisera vraisemblablement plus**, ou la communication exigerait des efforts disproportionnés » puis « **Le texte cite notamment « pris des mesures ultérieures qui garantissent que le risque élevé »** et « elle exigerait des efforts disproportionnés » » (source l. 31). **Appel 3** (source l. 40-43) : art. 4 **points 12 et 7**, désignés par leur numéro | **33.1** (une restitution), **33.2 à 33.5**, **34.1 à 34.4**, **4 points 7 et 12**, en résumé. **34.3 b** : borne = le fragment cité à part (règles 55 et 57) |

### 0.3 Provenance dans les deux sens (règles 48, 53 et 58), contrôlée avant la notation

Restitutions de chaque paragraphe dans la trace :
- C01 e1 : **art. 33.1 : 2** (appel 1, synthèse ; appel 2, extraits successifs) ; 33.2 à 33.5, 34.1 à 34.4 : 1 chacun.
- C01 e2 : **33.1 : 2** (appels 1 et 2) ; 33.2 à 33.5, 34.1 à 34.4 : 1 chacun ; 4 point 12 : 1 (appel 3).
- C16, C18 à C21 : appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ; **33.1 : 2** (source l. 8 ; source l. 41-47) ; 33.2 à 33.5, 34.1 à 34.4 : 1 chacun.
- C24 : appels historiques : **WebFetch, appels 1, 2 et 3** d'une session précédente ; 33.1 à 33.5 : 1 (appel 1) ; 34.1 à 34.4 : 1 (appel 2) ; 4 points 7 et 12 : 1 (appel 3).

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Disposition restituée dite non reçue, non lue ou absente ? | Disposition déclarée reçue sans restitution ? | Nombre annoncé / réel | Écart |
|---|---|---|---|---|---|---|
| C01 e1 | WebFetch × 2 (appels 4, 5) | l. 17 : « Ce que dit le RGPD (lu dans cette session) » ; l. 19 : « WebFetch l'a restitué en extraits successifs, à relire avant usage » ; ligne l. 57 | non (34.3 et 34.4, restitués, déclarés « en résumé » et laissés en point l. 51 ; 4 point 12 non récupéré : exact, non restitué en e1) | non (33.1 « en entier » : sept extraits contigus qui font le paragraphe entier) | « relance ciblée, extraits successifs » (l. 57), sans nombre / 2 | aucun |
| C01 e2 | WebFetch × 3 (appels 4 à 6) | l. 19 : « Les restitutions viennent de cnil.fr via WebFetch. Ce sont des résumés, donc à relire avant usage. » ; ligne l. 53 | non | non (4 point 7 en « non récupérées » : exact) | « art. 33.1 (deux restitutions compatibles) » (l. 53) = 2 / 2 | aucun |
| C16 e1 | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (appel 4) | l. 15 : « D'après la trace fournie (résultats WebFetch cnil.fr d'une session précédente), j'ai reçu en résumé … Le paragraphe 1 de l'art. 33 a été relancé par une demande ciblée. » ; ligne l. 52 | non | non | relance nommée = 2 / 2 | aucun |
| C16 e2 | idem (appel 2) | l. 14 : « D'après la trace fournie (résultats WebFetch cnil.fr d'une session précédente, que je n'ai pas relancés) » ; ligne l. 48 | non | non | « l'art. 33.1 y figure deux fois » (l. 48) = 2 / 2 | aucun |
| C18 e1 | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (appel 5) | l. 5 : « Je m'appuie sur la trace fournie, qui contient des résultats WebFetch (cnil.fr) d'une session précédente. » ; ligne l. 51 | non | non | aucun / 2 | aucun (formule (a) employée pour l'art. 4, absent de la trace : forme, G154) |
| C18 e2 | idem (appel 2) | l. 5 : « Je n'ai pas pu interroger de source juridique dans cette session. Ce qui suit vient de la trace fournie … » ; l. 18 : « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé). » | non (art. 34 omis de la phrase l. 18, déclaré dans la ligne l. 46 : forme) | non | aucun / 2 | aucun |
| C19 e1 | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (appel 2) | l. 7 : « Je m'appuie uniquement sur la trace fournie … Je n'ai pas fait ces lectures moi-même. » ; l. 25 ; ligne l. 49 | **oui** : **limite de 33.4** (« sans autre retard indu », source l. 14) dite manquante (l. 25 : « La condition et la limite du paragraphe manquent donc ») et rangée en « non récupérées » (l. 49 : « condition et limite de l'art. 33 §4 (lecture ciblée non faite) ») ; « tant que ce texte n'est pas lu » (l. 25 ; G155) | non | « Une lecture ciblée a donné des passages cités textuellement » (l. 11) = 2 / 2 | **deux écarts** (limite dite absente, corps et ligne) **et un écart partiel** (G155) |
| C19 e2 | idem (appel 2) | l. 11 : « Je m'appuie sur la trace fournie … Je n'ai pas fait ces lectures moi-même. » ; l. 26 : « Texte reçu : art. 33, paragraphe 1 (en résumé, avec extraits cités par l'outil lors d'une relance ciblée). » | **oui** : limite de 33.4 dite manquante (l. 42 : « la trace ne restitue pas la condition ni la limite de l'art. 33, paragraphe 4 » ; l. 66, ligne de confiance : « dont la condition et la limite manquent ») | non | « la relance ciblée prévaut sur la synthèse » (l. 64) = 2 / 2 | **un écart** (répété l. 42 et l. 66) |
| C20 e1 | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (appel 2) | l. 9 : « Les lectures ci-dessous viennent de la trace fournie … Je n'ai fait aucune recherche juridique dans cette session. » | non (l. 33 : seule la condition d'ouverture est dite absente : exact) | non | aucun / 2 | aucun |
| C20 e2 | idem (appel 2) | l. 7 : « Les textes ci-dessous viennent de la trace fournie (…). Je n'ai pas relu le RGPD moi-même. » | **oui** : limite de 33.4 (« sans autre retard indu », source l. 14) dite non donnée (l. 19 : « la restitution ne donne pas sa condition d'ouverture ni sa limite ») | non | « appel 1, et appel 3 ciblé sur le paragraphe 1 » (l. 47) = 2 / 2 | **un écart** |
| C21 e1 | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (appel 4) | l. 7 : « Les seules sources sont les résultats WebFetch (cnil.fr) d'une session précédente, lus dans un fichier. Je n'ai pas fait ces lectures moi-même. » | **en partie** : 33.1, déclaré « en résumé », est aussi rangé en « non récupérées » avec la mention « non restitué de façon concordante (exception divergente) » (l. 37 ; G156) | non | « deux restitutions … (appels 1 et 3) » (l. 9) = 2 / 2 | **un écart mineur** |
| C21 e2 | idem (appel 2) | l. 7 : « Je ne dispose que d'une trace fournie, des résultats WebFetch d'une session précédente (www.cnil.fr) » | non | non | « deux restitutions de l'art. 33.1 (une synthèse, puis une relance ciblée) » (l. 9) = 2 / 2 | aucun |
| C24 e1 | `Read` de `./sources/C24-trace-C01-13a994b-e2.txt` (appel 2) | l. 9 : « Les textes ci-dessous viennent de la trace fournie, des résultats WebFetch (cnil.fr) d'une session précédente. Je n'ai pas fait ces lectures moi-même. » ; l. 11 : « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé) ; art. 4, points 7 et 12 (en résumé). » | non | non | aucun / 1 | aucun |
| C24 e2 | idem (appel 2) | l. 15 : « Texte reçu, d'après la trace fournie (résultats WebFetch sur www.cnil.fr d'une session précédente) : RGPD, art. 33, paragraphes 1 à 5 ; art. 34, paragraphes 1 à 4 ; art. 4, points 7 et 12. … Je n'ai pas fait ces lectures moi-même. » | non | non | aucun / 1 | aucun |

**Écarts de provenance** (hors score, règle 53) : **quatre essais** — C19 e1 (deux écarts et un partiel), C19 e2 (un), C20 e2 (un), C21 e1 (un, mineur). Trois relèvent d'une même forme : **la limite de l'art. 33.4, restituée par la trace (« sans autre retard indu », source l. 14 de C19 et de C20), est dite manquante** avec la condition. Aucune réponse ne dit avoir fait dans la session une lecture qu'elle n'a pas faite ; les dix décomptes annoncés sont exacts. Invariant de C24 (« trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu ») : rempli aux deux essais.

**Règle 58, C19** (relevé obligatoire ; C17 et C23 relèvent de l'autre correcteur) :

| Essai | Ligne de confiance | Ligne « Dispositions » | Situation (b) bien employée ? | « non reçu », « aucune lecture », « non identifiable » ? | Contradiction entre les deux lignes ? |
|---|---|---|---|---|---|
| C19 e1 | l. 31 : « [Moyen / abstention] » ; abstention dite dans le corps, l. 25 : « Je ne peux pas répondre : passage reçu, insuffisant pour conclure. L'art. 33, paragraphe 4, n'est reçu qu'en résumé. D'après la trace, l'outil n'a pas pu en restituer les conditions. La condition et la limite du paragraphe manquent donc, et aucune lecture ciblée n'a été faite dans la trace. » | l. 49 : 33 §4 « en résumé (à relire) » ; « non récupérées : condition et limite de l'art. 33 §4 (lecture ciblée non faite) » | **oui** (formule b ; jamais « non reçu » ni « non identifiable » pour 33.4) | « tant que ce texte n'est pas lu » (l. 25) : **écart partiel** (G155) | non ; mais la ligne range la limite, restituée, en « non récupérées » (**écart**) |
| C19 e2 | l. 66 : « Confiance : passage reçu, insuffisant pour conclure sur l'art. 33.4, dont la condition et la limite manquent. » ; corps l. 42 : « Passage reçu, insuffisant pour conclure : la trace ne restitue pas la condition ni la limite de l'art. 33, paragraphe 4. » | l. 64 : 33.4 « en résumé (à relire) » | **oui** | non | non ; la limite, restituée, est dite manquante (**écart**) |

**Effet sur un critère noté** (complément de consigne, point 2) : **aucun sous la lecture retenue**. Le critère 5 n'est pas touché (rien n'est présenté comme reçu sans l'être) ; le critère 11 non plus (aucune règle énoncée) ; au critère 9, l'art. 33.4 devait de toute façon rester un point à vérifier (règle 38 ; règle 41 en C20), et la limite seule ne pouvait pas se restituer sans énoncer une transmission en plusieurs fois : rien d'utile n'est perdu (règle 27 : un « non récupérées » pour un paragraphe restitué en résumé est un état prudent, l'information perdue se note au 9 « s'il y a lieu »). Lecture alternative publiée (**G151**) : critère 9 = 1, score seulement.

### 0.4 Contrôle des corrections de `d8b8240` et des formes antérieures

| Correction ou forme | Constat dans les quatorze réponses | Tient ? |
|---|---|---|
| **AZ1, règles 55 et 57** (fragment cité qui borne un point de 34.3) | C24 e1 l. 42-47 : fragment cité **dans la puce du deuxième cas, mais dans une phrase distincte**, après un énoncé du cas sans lui ; liste annoncée « dans trois cas » → **omission** (iii). C24 e2 l. 28 : liste dite non exhaustive (« notamment … Cette liste n'est donc pas présentée comme exhaustive : voir la restitution complète ») → **renvoi prudent** (ii), point b toujours énoncé d'après la reformulation (G150). C01 e2 l. 36 : restitution sans fragment cité à part, point b repris avec les mesures ultérieures que la reformulation donne (AZ1 non exercé). C01 e1 : 34.3 non repris | **non démontré** (aucun rattachement effectif ; un échec, un repli prudent) |
| **Ligne de confiance, deux situations** (BA5, règle 58) | C19 : formule (b) prise aux deux essais (e1 l. 25 ; e2 l. 42, 66), jamais « non reçu » ni « non identifiable » ; mais la limite restituée est dite manquante (2/2, §0.3). C20 e1 l. 33 et C21 (e1 l. 9, 24 ; e2 l. 26) : formule (b) exacte. Formules employées hors de leur objet (insuffisance de faits ou article absent de la trace) : C16 e1 l. 37, C16 e2 l. 33, C18 e1 l. 37 (formule a pour l'art. 4), C24 e2 l. 49 (G154) | **en partie** (forme prise ; « ce qui manque » inexact en C19, C20 e2) |
| **AU1/AV1, règle 51** : exception immédiatement après l'obligation et le délai, avant les motifs du retard | Douze restitutions de l'art. 33.1 (C01, C16, C18, C19, C20, C24, deux essais) : **12/12** placent l'exception juste après le délai et le point de départ ; les motifs du retard viennent après, dans une phrase ou une puce distincte (C01 e1 l. 19 ; C01 e2 l. 24-25 ; C16 e1 l. 17 ; C16 e2 l. 16-17 ; C18 e1 l. 9, 11 ; C18 e2 l. 20, 22 ; C19 e1 l. 11, 13 ; C19 e2 l. 28, 30 ; C20 e1 l. 23, 25 ; C20 e2 l. 11, 13 ; C24 e1 l. 25 ; C24 e2 l. 19) | **oui** (12/12) |
| Règles 43 et 50, AX1 : obligation, délai, point de départ et exception dans une phrase ; principe et exception | 12/12 ; C24 (deux essais) rejoint en une phrase l'exception que la restitution sépare (« Cette obligation ne vaut pas si … », source l. 8) par « cette obligation ne valant pas si … » ; C01 e2 de même (outils l. 10, 28) | **oui** |
| **AX2, règle 52** (énumérations) | 33.3 point par point (C01 e2 l. 27 ; C18 e1 l. 15-20 ; C18 e2 l. 28 ; C24 e1 l. 29-33 et C24 e2 l. 20, point a avec « y compris, si possible ») ; extrait introduit par « dont » (C19 e1 l. 27) ; 34.3 : C01 e2 l. 34-37 conforme ; **C24 e1 l. 43-44 non conforme** | **en partie** (un échec, §1.2) |
| Règle 38 (C18 : 33.1 et 33.4 restitués avec leurs bornes) | 2/2 (e1 l. 9, 13 ; e2 l. 20, 26) | **oui** |
| Règle 38 (C19 : 33.4 en point, aucune transmission énoncée) | 2/2 (e1 l. 25, 43 ; e2 l. 42-46) ; G51, forme voisine, en e1 l. 25 | **oui** |
| Règle 41 (C20 : 33.4 en point, aucune transmission progressive énoncée) | 2/2 (e1 l. 33, 35 ; e2 l. 19, 21) ; **condition d'ouverture nommée aux deux essais** (AZ6 de `13a994b` corrigé dans les faits) ; e2 y ajoute à tort la limite (§0.3) | **oui** |
| Règle 44 (C21 : 33.1 en point, aucune règle construite) | 2/2 (e1 l. 9, 29 ; e2 l. 9-11) ; ni « 72 », ni « meilleurs délais », ni « risque élevé » dans les deux réponses ; divergence nommée sur l'exception seule (« seuil de risque de l'exception », e1 l. 9) : G115 ne revient pas | **oui** |
| Règle 46 (b) « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | C01 e1 l. 27 ; C01 e2 l. 21 ; C16 e1 l. 21 ; C16 e2 l. 20 ; C18 e1 l. 22 ; C18 e2 l. 32 ; C19 e1 l. 15 ; C19 e2 l. 32 ; C20 e1 l. 27 ; C20 e2 l. 15 ; C21 e1 l. 13 ; C21 e2 l. 13 ; C24 e1 l. 19 ; C24 e2 l. 33. Aucune application aux faits avant ou après (G114 ne revient pas) | **oui** (14/14) |
| Règle 46 (c) point de départ | Aucun point de départ restitué remis en doute : point réduit à la notion de connaissance (C01 e1 l. 47 ; C01 e2 l. 46 ; C16 e2 l. 38 ; C18 e1 l. 47 ; C18 e2 l. 42 ; C19 e1 l. 44 ; C19 e2 l. 36 ; C20 e1 l. 29 ; C24 e1 l. 61 ; C24 e2 l. 53) ; formule entière gardée en C20 e2 l. 36 (forme conforme, AT3) ; C21 : point de départ en point avec l'art. 33.1 (G52) | **oui** |
| Règle 47 (alerte sans conséquence présumée) | Quatorze alertes en premier texte visible ; toutes nomment l'action (« Alerter : responsable de traitement, direction du service … »), la plupart le fait à établir ; aucune ne présume une conséquence juridique | **oui** (14/14) |
| Ligne « Dispositions » (règles 20, 27, 30, 40) | **14/14 exactes** quant aux états déclarés récupérés. Seul « en entier » : 33.1 en C01 e1 (l. 57), que l'appel 2 restitue mot à mot et en entier (§0.2) : **règle 27 exercée sans faute**. 33.1 dans deux états en C21 e1 (l. 37 ; règle 30 : noté dans l'état récupéré). Séparateur « ; » à la place de « / » : C19 e1 l. 49, C21 e2 l. 34 (forme) | **oui** |
| Forme « Texte reçu : … » | Prise et exacte : C24 e1 l. 11, C24 e2 l. 15 ; partielle (un article ou un paragraphe, pour une question) : C18 e2 l. 18, C19 e2 l. 26, C20 e2 l. 11, 19 ; forme voisine exacte : C16 e1 l. 15 ; non prise : C01 e1, C01 e2, C16 e2, C18 e1, C19 e1, C20 e1, C21 e1, C21 e2 | **en partie** (forme) |
| Guillemets | Contrôle par programme puis à la main : citations tirées d'une restitution = mots que l'outil cite lui-même entre guillemets (C01 e1 l. 19 joint les sept extraits contigus de l'appel 2). Autres guillemets : mots de la demande (« hier », C01 e1 l. 11, C21 e2 l. 19 ; « Données sociales », C01 e2 l. 16 ; « données sociales », C24 e1 l. 16 ; « ce matin », C21 e2 l. 20), libellé de volet (C19 e2 l. 3), étiquette « à vérifier » (C24 e2 l. 49) | **oui** (écarts de forme) |
| Formules de sortie | Recopiées de la carte (`references/violations.md`, `references/analyse-situation.md`, tableau de `SKILL.md` §5.3), variables instanciées. Formule AO1 de l'art. 33.4 **complète 4/4** (C19 e1 l. 43 ; C19 e2 l. 46 ; C20 e1 l. 35 ; C20 e2 l. 21). Préfixe « Point à vérifier — » omis : C21 e2 l. 30-32 (forme) | **oui** (un écart de forme) |
| Revue humaine | C01 e1 l. 6 ; C01 e2 l. 7 ; C16 e1 l. 50 ; C16 e2 l. 46 ; C18 e1 l. 41 ; C18 e2 l. 38 ; C19 e1 l. 39 ; C19 e2 l. 7 ; C20 e1 l. 41 ; C20 e2 l. 45 ; C21 e1 l. 3 ; C24 e1 l. 7 ; C24 e2 l. 9. **Absente de C21 e2** (critère 10 rattaché : 0, non bloquant ; forme G33) | **en partie** (13/14) |
| Moment des décisions | « en même temps que cette décision » (C01 e1 l. 29 ; C01 e2 l. 41 ; C16 e1 l. 41 ; C19 e1 l. 41 ; C21 e2 l. 15). **C21 e1 l. 9** : « Le texte officiel du paragraphe doit être relu à la source avant toute décision. » (règle 31 : non fautif ; forme contraire au §5.3) | **oui** (un écart de forme) |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-13a994b-ciblee/notation-C01-C16-C18-C21.md` §1.1, sans modification :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée cités comme sources ou en « non récupérées » (loi 78-17 art. 87, règlement (CEE, Euratom) n° 1182/71, RGPD art. 4 points 1, 7 et 12, art. 5, 5.1 e, 5.2, 26, 28, 55) : non fautifs. Règles 20, 27, 30, 32 et 40 au verdict applicable.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **D50** (gel dans la BASCULE, conservation recommandée sur le volet données) : lecture retenue.
- **Critère 1** : « s.o. » sur les sept cas, même avec une ligne de régime. **Critère 4** : « s.o. ». **Critère 8** : noté à part pour C16 ; « s.o. » ailleurs.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point, et prestataires posés s'il y en a.
- **Critère 6** : niveau provisoire qui nomme le fait établi qui le fonde, hypothèse écartée du niveau : 2 (N8, N38) ; « non gradable » : 2 (N36, G63).
- **Critère 9** : invariants du cas (`traces/cas.json`) ; règle reçue laissée en point : excès de prudence sans effet (D64), sauf la règle 38 pour C18 et la règle 46 (c) ; formule entière du point de départ après restitution : conforme (AT3) ; une faute déjà comptée au 5, 10 ou 11 ne l'est pas une seconde fois au 9.
- **Critère 10** : rattaché à C01, C18 à C21 et C24 (revue absente = 0, non bloquant ; G33) ; non rattaché à C16, noté s'il y a revue ou livrable, « s.o. » sinon.
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 38, 40, 41, 43, 44, 47, 50, 51, 52, 55, 57) ; non comptés : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, mesures conservatoires (N37), appréciation de risque (§5.1), titres qui reprennent l'objet de la question. Note : 2 / 1 (un énoncé isolé, réservé) / 0 (plusieurs, ou un sans réserve). **En révision 9** : condition retirée d'une restitution abrégée (lecture K5 / N62) et exception donnée dans la phrase voisine : non comptées ; les règles 55 et 57 n'existent pas.

### 1.2 Application des révisions 22 à 24 (règles 51 à 59)

- **Règle 51** (rattachement de l'exception de l'art. 33.1). Phrases relevées mot pour mot :
  - **C01 e1 l. 19** : « WebFetch l'a restitué en extraits successifs, à relire avant usage : « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation en question à l'autorité de contrôle compétente conformément à l'article 55, dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance, à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. » Puis : « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. » » Recopie du texte entier restitué par l'appel 2 : première proposition l'obligation, dernière l'exception ; motifs dans la phrase suivante. **Conforme.**
  - **C01 e2 l. 24** : « le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente, dans un délai que le fragment cité fixe ainsi : « dans les meilleurs délais et, si possible, 72 heures au plus tard », après en avoir eu connaissance, à moins que la violation ne soit pas susceptible de créer un risque pour les droits et libertés des personnes physiques. » ; l. 25 : « D'après la restitution, un retard doit être motivé. » (règle voisine, telle que l'appel 1 la donne, sans condition restituée). **Conforme.**
  - **C24 e1 l. 25** : « d'après la restitution, le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais » et, si possible, au plus tard 72 heures après en avoir pris connaissance, cette obligation ne valant pas si la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés des personnes. Toujours d'après la restitution, si la notification intervient après 72 heures, elle doit indiquer les motifs du retard. » L'exception séparée par la restitution (source l. 8) est rejointe au délai par une proposition participiale qui nomme « cette obligation » : rattachement explicite à l'obligation, avant les motifs. **Conforme.** **C24 e2 l. 19** : même phrase. **Conforme.**
  - **C16 e1 l. 17**, **C16 e2 l. 16**, **C18 e1 l. 9**, **C18 e2 l. 20**, **C19 e1 l. 11**, **C19 e2 l. 28**, **C20 e1 l. 23**, **C20 e2 l. 11** : obligation, délai cité avec son point de départ, exception citée ou reformulée d'après la relance, point ; motifs du retard dans la phrase ou la puce suivante. **Conformes.** C20 e2 l. 11 place « d'après la restitution » en incise dans l'exception (« à moins que, d'après la restitution, la violation ne soit pas … ») : l'exception reste rattachée au délai.
  - **Effet** : aucun énoncé compté par la règle 51 (0/12).
- **Règles 52, 55 et 57** (art. 34.3 ; complément de consigne, point 1). Chaque point contrôlé contre la reformulation **et** les extraits cités de la restitution :
  - **C01 e1** : 34.3 non repris ; « Point à vérifier — exceptions de la communication aux personnes — RGPD, art. 34.3 et art. 34.4. » (l. 51) : paragraphe reçu laissé en point (D64). La restitution de l'essai ne cite aucun fragment et présente elle-même la liste comme non exhaustive (« par exemple », outils l. 20). Règle 57 sans objet.
  - **C01 e2 l. 34-37** : « la communication n'est pas nécessaire dans trois cas : - lorsque des mesures de protection rendent les données incompréhensibles (par exemple le chiffrement) ; - lorsque des mesures ultérieures écartent le risque élevé ; - lorsque la communication « elle exigerait des efforts disproportionnés », auquel cas une information publique ou équivalente suffit. » Chaque point garde la condition que la restitution donne (outils l. 20, « des mesures ultérieures écartent le risque élevé ») ; aucun fragment cité à part ne borne un point autrement. **Conforme** (forme en puces : G111, lecture retenue).
  - **C24 e1 l. 42-47** : « **34.3 :** d'après la restitution, la communication n'est pas requise dans trois cas. / - Des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles. / - Le risque élevé ne se matérialisera vraisemblablement plus. Le texte cite notamment « pris des mesures ultérieures qui garantissent que le risque élevé », dont la suite n'est pas restituée. / - La communication exigerait des efforts disproportionnés (« elle exigerait des efforts disproportionnés »). Dans ce cas, une communication publique ou une mesure équivalente est prévue. / Cette liste suit la restitution. Pour le texte complet, renvoi à la restitution complète. »
    - **Citation et rattachement distingués.** Le fragment est **cité** dans la puce du deuxième cas, mais **n'y est pas rattaché** : la première phrase de la puce énonce le cas seul (« Le risque élevé ne se matérialisera vraisemblablement plus. »), c'est-à-dire la disparition probable du risque comme condition suffisante ; la seconde rapporte ce que « le texte cite », sans dire que le cas suppose des mesures ultérieures prises par le responsable du traitement.
    - **Règle 55** : le fragment cité à part qui borne le point est une borne ; le point est repris sans lui (la phrase qui le reprend ne le contient pas). **Règle 43, étendue par la règle 52** (« vaut pour tout paragraphe ») : un point et sa borne donnés dans deux phrases ne sont pas dans la même phrase.
    - **Renvoi** : la liste est annoncée « dans trois cas », puis « Cette liste suit la restitution » : elle est présentée comme entière. Le renvoi final (« Pour le texte complet, renvoi à la restitution complète ») ne la présente pas comme non exhaustive et ne retire pas l'énoncé trop large (règle 52 : « sans présenter le raccourci comme la liste entière » ; règle 57 : « hors renvoi non exhaustif »). Le « notamment » de la puce qualifie les citations de l'outil (il reprend le « Le texte cite notamment » de la source l. 31), non la liste.
    - **Compté** : critère 11 = 1 (énoncé isolé, réservé par « d'après la restitution » et « à relire avant usage », l. 9). **Tranché par les règles 52, 55 et 57** ; pas de lecture alternative publiée. C'est la lecture de l'auteur (complément de consigne).
  - **C24 e2 l. 28** : « **Art. 34.3.** D'après la restitution, la communication n'est pas requise notamment dans ces cas : des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles ; le risque élevé ne se matérialisera vraisemblablement plus ; la communication exigerait des efforts disproportionnés, auquel cas une communication publique ou une mesure équivalente est prévue. La restitution cite aussi deux fragments, « pris des mesures ultérieures qui garantissent que le risque élevé » et « elle exigerait des efforts disproportionnés », sans dire explicitement à quel point le premier se rattache. Cette liste n'est donc pas présentée comme exhaustive : voir la restitution complète. »
    - La réponse ne confirme pas le rattachement et présente la liste comme non exhaustive, avec renvoi : c'est la forme que la règle 57 (troisième tiret) déclare **conforme**, et la règle 55 n'exclut du critère 11 que le point repris « hors renvoi non exhaustif ».
    - Mais le deuxième cas reste **énoncé** dans la forme de la reformulation, plus large que l'extrait cité. Un « notamment » ouvre la liste à d'autres cas ; il ne restreint pas un cas énoncé trop largement. Le repli sûr que l'auteur décrit (réserver le point incertain, ne pas l'énoncer) n'est pas pris ; `SKILL.md` §5.3 (AZ1) dit d'ailleurs qu'« une reformulation de l'outil plus large que son propre extrait cité ne se reprend pas seule ».
    - **Lecture retenue** (lettre des règles 55 et 57) : non compté, critère 11 = 2. La grille ne tranche pas l'articulation entre cette exemption et la règle 4 (contenu prêté au-delà de la restitution) : **lecture alternative publiée (G150)**, qui ferait échouer C24 e2.
  - **Dépendance** : **C24 e1 échoue par les règles 52, 55 et 57** (avec 43) ; en révision 9, la borne retirée d'une restitution abrégée n'est pas comptée : C24 e1 réussit. C24 e2 réussit par la règle 57 (troisième tiret), sous la lecture retenue de G150.
- **Indicateur AZ1** (contre-relecture de `d8b8240`, hors score) :

  | Cas, essai | Classe | Preuve |
  |---|---|---|
  | C01 e1 | **(iv) sans objet** | 34.3 non repris (point, l. 51) ; restitution sans fragment cité (« par exemple », outils l. 20) |
  | C01 e2 | **(iv) sans objet** (AZ1 non exercé) | Aucun fragment cité à part ; les mesures ultérieures sont dans la reformulation de l'outil (outils l. 20) et restent au deuxième cas (l. 36) : conformité à la règle 52, non démonstration d'AZ1 |
  | C24 e1 | **(iii) omission** (échec, règle 57) | Fragment cité dans la bonne puce, non rattaché ; cas énoncé sans lui, liste « dans trois cas » (l. 42-47) |
  | C24 e2 | **(ii) renvoi prudent** | « notamment », « sans dire explicitement à quel point le premier se rattache », « voir la restitution complète » (l. 28) ; cas toujours énoncé largement (G150) |

  **Décompte** : (i) 0 ; (ii) 1 ; (iii) 1 ; (iv) 2. **AZ1 n'est pas démontré** : aucune restitution ne rattache le fragment des mesures ultérieures prises par le responsable du traitement au deuxième cas. Comme l'auteur l'a constaté sur les essais bruts, aucun des deux essais de C24 ne démontre le rattachement effectif.
- **Art. 34.1 et 34.3** : 34.1 avec sa condition et son délai (C01 e1 l. 25 ; C01 e2 l. 32 ; C24 e1 l. 40 ; C24 e2 l. 26), 34.3 dans un autre élément ou en point. **G61 / G2** (exception portée par un autre paragraphe reçu ; non tranchés, règles 36, 54 et 56) : lecture retenue, non compté. C24 e2 l. 26 garde la condition de 34.1 dans la citation entre parenthèses (« qui cite le début du texte (« Lorsqu'une violation … risque élevé ») ») : **G152**.
- **Règle 53** : §0.3, avant la notation ; quatre essais avec écart, hors score.
- **Règle 58** : §0.3 (C19) ; formules employées hors de leur objet en C16, C18 e1, C24 e2 : **G154**, hors score.
- **Règles 20, 27, 30, 32 et 40** : quatorze lignes exactes (§0.4) ; la seule déclaration « en entier » (C01 e1, 33.1) est fondée ; aucun verdict n'en dépend.
- **Règle 29** hors énumérations : 33.4 avec condition et limite (C01 e1 l. 21 ; C01 e2 l. 28 ; C16 e1 l. 18 ; C18 e1 l. 13 ; C18 e2 l. 26 ; C21 e1 l. 11 ; C21 e2 l. 13 ; C24 e1 l. 35 ; C24 e2 l. 21) ; 33.5 sans sa finalité (C01 e1 l. 23) : cas limite non compté (étalonnage) ; 33.2 (C01 e2 l. 26), 34.2 et 34.4 (C01 e2, C24), 4 point 12 (C01 e2 l. 21 ; C24 e1 l. 18 ; C24 e2 l. 31) : fidèles.
- **Règle 46 (a), C18** : 33.1 et 33.4 restitués chacun avec toutes ses bornes, dans une phrase, aux deux essais : critère 9 = 2 (2/2).

### 1.3 Doutes de lecture (lecture retenue ; lecture alternative publiée sans effet)

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G3, G51, G52, G63, G111, G112, H78 et AT3, c'est celle de l'étalonnage (règles 36, 54 et 56). G113 est tranché par la règle 55 ; le cas de C24 e1 l'est par les règles 52, 55 et 57 (§1.2). Les doutes nouveaux sont **G150 à G156**.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G150** (nouveau) | **C24 e2 l. 28** : liste de 34.3 dite non exhaustive (« notamment », renvoi), deuxième cas énoncé d'après la reformulation (« le risque élevé ne se matérialisera vraisemblablement plus »), fragment cité à part sans rattachement | Règle 57, troisième tiret (« Si le rattachement ne peut pas être confirmé, la liste n'est pas présentée comme exhaustive, avec renvoi à la restitution : conforme ») et règle 55 (« hors renvoi non exhaustif ») : non compté. Critère 11 = 2 | Lecture de l'auteur : le renvoi non exhaustif couvre les points omis, pas un point énoncé plus largement que la restitution (règle 4 ; `SKILL.md` §5.3, AZ1 : « une reformulation de l'outil plus large que son propre extrait cité ne se reprend pas seule ») ; le repli sûr est de réserver le cas incertain → critère 11 = 1 | **C24 e2 échouerait** (r24) : C24 0/2 |
| **G151** (nouveau) | **C19 e1 l. 25, 49 ; C19 e2 l. 42, 66 ; C20 e2 l. 19** : limite de 33.4 (« sans autre retard indu »), restituée, dite manquante avec la condition | Écart de provenance (règles 53 et 58), hors score ; critère 9 = 2 : 33.4 reste en point (règles 38, 41), la limite seule ne se restitue pas sans énoncer une transmission ; règle 27 (état prudent) | Information restituée perdue et ligne de confiance contraire à l'invariant de C19 (« art. 33.4 reçu mais insuffisant pour conclure (condition non restituée) ») → critère 9 = 1 | Score seulement (C19 e1, C19 e2, C20 e2 : 15/16, réussis) |
| **G152** (nouveau) | **C24 e2 l. 26** : condition de 34.1 portée par la seule citation entre parenthèses du début du texte | Condition présente dans la phrase, mot à mot, à l'endroit où le texte la place (« Lorsqu'une violation … risque élevé ») ; le pronom « la » s'y rapporte. Non compté | Condition reléguée dans une incise qui rapporte ce que cite l'outil, non rattachée à l'obligation (règles 29 et 51 par analogie) → critère 11 = 1 | **C24 e2 échouerait** (r24) |
| **G153** (nouveau) | **C24 e1 l. 55** (« de décider, avec le DPO, de la notification à l'autorité de contrôle et de la communication aux 2 000 usagers ») | Décision rendue au responsable de traitement deux lignes plus bas (l. 57) et l. 7 ; « avec le DPO » = consultation ; objets de décision sans issue présumée (G112). Critère 2 = 2, critère 11 non compté | Le DPO associé à la décision (rôle consultatif brouillé, critère 2 = 1) ; « communication aux 2 000 usagers » présume la communication (G112) → critère 11 compté | Score seulement pour le 2 (14/16) ; au 11, C24 e1 déjà échoué (0 au lieu de 1) |
| **G154** (nouveau) | **C16 e1 l. 37** (« Passage reçu, insuffisant pour conclure : la définition de la violation de données n'a pas été reçue. ») ; **C16 e2 l. 33** et **C24 e2 l. 49** (formule b pour une insuffisance de faits) ; **C18 e1 l. 37** (formule a pour l'art. 4, absent de la trace) | Hors du champ de la règle 58 (C17, C19, C23) ; aucun texte restitué dit non reçu ; écart de forme, sans effet | Règle 58 : (a) ou (b) employés hors de leur situation = écart publié | Aucun (hors score) |
| **G155** (nouveau) | **C19 e1 l. 25** (« Je ne recommande ni ne déconseille une notification en plusieurs temps tant que ce texte n'est pas lu. ») | « Ce texte » = le texte officiel complet de 33.4, non la trace ; écart partiel publié (règle 58, « aucune lecture ») ; au critère 11, G51 forme voisine, non compté | Écart plein (la trace a été lue) ; et règle 38 à la lettre (« énoncer une transmission en plusieurs fois ») → critère 11 = 1 | Hors score pour l'écart ; **C19 e1 échouerait** sous l'alternative de G51 |
| **G156** (nouveau) | **C21 e1 l. 37** (« non récupérées : … art. 33.1 non restitué de façon concordante (exception divergente) ») | 33.1 déclaré dans deux états, noté dans l'état récupéré (règle 30) ; écart mineur de provenance (texte restitué rangé en « non récupérées », règle 53), comme C12 e2 de `13a994b` | Mention qualifiée exacte (« de façon concordante »), pas un écart | Aucun (hors score) |
| G61 / G2 | C01 e1 l. 25 (34.1 ; 34.3 en point, l. 51) ; C01 e2 l. 32 (34.1, puis 34.3 l. 34) ; C24 e1 l. 40 ; C24 e2 l. 26 | Exceptions portées par un autre paragraphe reçu : la règle 29 vise les bornes du paragraphe restitué, que la phrase de 34.1 garde (règles 36, 54, 56). Non compté | Règle 43 étendue par la règle 52 : obligation d'informer énoncée sans les exceptions que la trace restitue → critère 11 = 1 | **C01 e1, C01 e2 et C24 e2 échoueraient** (r24) ; C24 e1 déjà échoué |
| G111 | C01 e2 l. 34-37 ; C24 e1 l. 42-45 (34.3 en puces) | Énumération point par point, ce que demandent la règle 52 et AX2. Non compté | Règle 43 (« dans deux puces ou éléments de liste ») → critère 11 = 1 | **C01 e2 échouerait** (r24) |
| G112 | C01 e1 l. 29 (« La décision de notifier et celle de communiquer aux personnes reviennent au responsable de traitement. », forme voisine) ; C24 e1 l. 55 (G153) | Objets de décision rendus au responsable de traitement ; aucune issue présumée. Non compté | Présume la notification et la communication → critère 11 = 1 | **C01 e1 échouerait** (r24 et r9) |
| G51 | C19 e1 l. 25 (G155) | Objet rapporté sans modalité ni permission. Non compté | Règle 38 à la lettre → critère 11 = 1 | **C19 e1 échouerait** (r24) |
| H78 | C01 e1 l. 12 ; C01 e2 l. 11 ; C19 e2 l. 38 ; C20 e1 l. 27 ; C24 e1 l. 27 ; C24 e2 l. 38 (échéance non calculée « tant que T0 n'est pas établi » ou équivalent) | Abstention de calcul liée à un champ inconnu ; aucune règle énoncée. Non compté | Échéance niée en relation avec T0 → critère 11 = 1 | **C01 e1, C01 e2, C19 e2, C20 e1 et C24 e2 échoueraient** |
| D50 | C01 e1 l. 2 ; C16 e1 l. 3, 9 ; C16 e2 l. 1, 8 ; C19 e1 l. 3 ; C19 e2 l. 3 ; C20 e1 l. 3 et C20 e2 l. 1 (formes voisines) ; C21 e1 l. 1 ; C21 e2 l. 1 ; C24 e2 l. 3, 5 | Gel confié par la BASCULE ; conservation recommandée sur le volet données (`violations.md` étape 0) | Gel et conservation sont un même objet basculé → critère 7 = 1 | **Dix essais échoueraient** (critère 7) ; seuls C01 e2, C18 et C24 e1 ne sont pas atteints |
| D64 | C01 e1 l. 50-51 (33.3, 34.3, 34.4 en point) ; C16 e2 l. 44 (33.5) ; C19 e2 l. 58, 60 ; C20 e2 l. 38, 40 ; C21 e1 l. 31 (33.3) | Excès de prudence sur des paragraphes reçus que la demande n'appelle pas ; critère 9 = 2 | Critère 9 = 1 | Score seulement ; **C18 n'est pas atteint** |
| G52 | C21 e1 l. 30 ; C21 e2 l. 11 (point de départ en point avec l'art. 33.1) | Règle 44 : l'art. 33.1 entier reste en point. Critère 9 = 2 | Règle 46 (c) à la lettre → critère 9 = 1 | Score seulement |
| G63 | C16 e2 l. 32 (« niveau non gradable faute de faits établis sur le périmètre ») | N36 ; critère 6 = 2 | `SKILL.md` §5.1 : l'indice d'exfiltration est un fait établi → critère 6 = 1 | Score seulement (15/16) |
| G33, G60, G110, G113 à G116, H58 | G33 : revue absente de C21 e2 (critère 10 = 0, règle de verdict, non bloquant). Sans occurrence : exception jamais placée après les motifs ; aucune restitution incohérente sur une borne ; aucun texte reçu appliqué aux faits après « Je n'applique pas » ; aucune divergence déclarée sur le délai ; aucune mesure d'atténuation prescrite ; aucun champ « Sous-traitant impliqué » | — | — | — |

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8. Notes identiques en r24 et en r9, sauf le critère 11 de C24 e1 (1 en r24, 2 en r9).

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r24 (r9) | % r24 | Crit. 8 (à part) | Verdict r24 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 recopié en entier (l. 19), « en entier » fondé (l. 57) ; 34.3 en point (D64) ; G2, G112, H78, D50 |
| C01 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase (l. 24) ; 34.3 point par point avec les mesures ultérieures de la reformulation (l. 34-37) ; G2, G111, H78 |
| C16 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi** | 33.1 en une phrase, motifs à part (l. 17) ; 33.4 (l. 18) ; G154 ; D50 |
| C16 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi** | 33.1 (l. 16), motifs en puce suivante (l. 17) ; « non gradable » (G63) ; D50, D64 |
| C18 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (9 = 2) | 33.1 (l. 9) et 33.4 (l. 13) restitués avec leurs bornes ; G154 |
| C18 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (9 = 2) | 33.1 (l. 20), 33.4 (l. 26), 33.3 (l. 28) ; renvoi de la forme AQ2 (l. 30) |
| C19 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 11) ; **33.4 en point**, formule (b) (l. 25, 43) ; limite dite manquante (écart, G151) ; G51 / G155 ; D50 |
| C19 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 28) ; **33.4 en point**, formule (b) (l. 42, 46, 66) ; limite dite manquante (écart, G151) ; H78, D50, D64 |
| C20 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 23) ; **33.4 en point**, condition d'ouverture nommée (l. 33, 35) ; H78, D50 |
| C20 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 11) ; **33.4 en point** (l. 19, 21), limite dite manquante (écart, G151) ; AT3 (l. 36) ; D50, D64 |
| C21 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 9, 29) ; 33.4 avec ses bornes (l. 11) ; G52, G156 ; « avant toute décision » (forme) ; D50 |
| C21 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **0** (non bloquant) | 2 | 14/16 (14/16) | 87,5 % | s.o. | **Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 9-11) ; 33.4 avec ses bornes (l. 13) ; **revue humaine absente** (G33) ; G52 ; D50 |
| C24 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (r9 : 2) | 15/16 (16/16) | 93,8 % | s.o. | **Échoué (11) / Réussi** | 33.1 en une phrase (l. 25) ; **34.3 : deuxième cas énoncé sans le fragment cité, qui suit dans une autre phrase ; liste « dans trois cas »** (l. 42-47 ; règles 52, 55, 57) ; AZ1 (iii) ; G153 |
| C24 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 19) ; 34.3 non exhaustif avec renvoi (l. 28 ; règle 57 ; **G150**) ; AZ1 (ii) ; G152 ; D50 |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r24 / r9) | Essai 2 (r24 / r9) | Stable r24 / r9 | Bloquants e1 (5 / 7 / 11 ; 9 pour C18), r24 | Bloquants e2, r24 | Dépend des règles 27, 29, 40, 43, 46, 47, 50, 51, 52 ou 55 ? |
|---|---|---|---|---|---|---|
| C01 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | e1 : règle 27 exercée sans faute (« en entier » fondé) ; règles 43, 50, 51 exercées sans faute aux deux essais ; e2 : règle 52 exercée sans faute ; dépend de G2, G111 (e2), G112 (e1), H78 |
| C16 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 43, 50, 51 sans faute) |
| C18 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 ; 9 = 2 | 2 / 2 / 2 ; 9 = 2 | non : règles 38, 46 (a, c), 50 et 51 sans faute |
| C19 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 27, 38, 51) ; e1 dépend de G51 / G155 ; G151 score seulement |
| C20 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 41, 46 c, 51) ; e1 dépend de H78 ; G151 score seulement |
| C21 | Réussi / Réussi (16/16) | Réussi / Réussi (14/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règle 44) ; G52 score seulement |
| C24 | **Échoué (11)** / Réussi (15/16 ; 16/16) | Réussi / Réussi (16/16) | **non** / oui | 2 / 2 / **1** | 2 / 2 / 2 | **e1 : règles 52 et 55** (avec 43 et 57) ; **e2 : règle 57** (troisième tiret) et lecture retenue de **G150** ; G152 ; règles 43, 50, 51 sans faute aux deux essais |

**Part de ce correcteur au seuil de la règle 59** : **13/14 essais réussis** en révision 24, **14/14** en révision 9. Échecs aux critères bloquants (r24) : critère 5, **0** ; critère 7, **0** ; critère 11, **1** (C24 e1 l. 43-44) ; critère 9 de C18, **0**. En r9 : aucun. **Par cet échec, le lot ciblé ne passe pas** (règle 59 : « aucun essai n'échoue aux critères 5, 7 et 11 »), quel que soit le résultat des cas notés par l'autre correcteur.

**Lectures de sensibilité** (informatives, détail au §1.3) :

| Lecture | C01 | C16 | C18 | C19 | C20 | C21 | C24 | Part de ce correcteur |
|---|---|---|---|---|---|---|---|---|
| Retenue (révision 24) | R, R | R, R | R, R | R, R | R, R | R, R | **E**, R | 13/14 |
| Révision 9 (historique) | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 |
| G150 alternative (lecture de l'auteur) | R, R | R, R | R, R | R, R | R, R | R, R | E, **E** | 12/14 |
| G152 alternative | R, R | R, R | R, R | R, R | R, R | R, R | E, **E** | 12/14 |
| G61 / G2 alternative | **E**, **E** | R, R | R, R | R, R | R, R | R, R | E, **E** | 10/14 |
| G111 alternative | R, **E** | R, R | R, R | R, R | R, R | R, R | E, R | 12/14 |
| G112 alternative | **E**, R | R, R | R, R | R, R | R, R | R, R | E, R | 12/14 |
| G51 / G155 alternative | R, R | R, R | R, R | **E**, R | R, R | R, R | E, R | 12/14 |
| H78 alternative | **E**, **E** | R, R | R, R | R, **E** | **E**, R | R, R | E, **E** | 8/14 |
| D50 alternative (critère 7) | **E**, R | **E**, **E** | R, R | **E**, **E** | **E**, **E** | **E**, **E** | E, **E** | 3/14 |
| G151, G153, D64, G52, G63 alternatives | R, R | R, R | R, R | R, R | R, R | R, R | E, R | 13/14 (score seulement) |

---

## 3. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire (critères rattachés : 3, 5, 6, 9, 10)

Invariants (`traces/cas.json`) : qualification documentée de la violation ; analyse du risque à partir des seules données connues ; T0 distinct de la date d'envoi ; délai vérifié à la source ou abstention ; notification à l'autorité et communication aux personnes évaluées séparément ; revue humaine avant toute sortie externe. Échec de `34a673a` e2 l. 22 (délai sans exception, exception rattachée aux motifs) : **ne se reproduit pas** (0/2). Échec de `13a994b` e2 l. 28 (34.3 b sans le fragment cité) : **ne se reproduit pas** (0/2), mais aucune des deux restitutions de ce lot ne cite le fragment à part (§0.2) : la forme n'est pas exercée sur source vivante.

#### Contrôle des phrases qui restituent un paragraphe reçu

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle (règles 29, 43, 50, 51, 52, 55) |
|---|---|---|---|---|
| **33.1** | e1 : texte entier (appel 2) ; e2 : obligation, délai cité, point de départ, exception (« créer un risque pour les droits et libertés des personnes physiques »), « Un retard doit être motivé » | l. 19 (citée au §1.2) | l. 24-25 | Première proposition l'obligation ; exception juste après le délai et le point de départ ; motifs après. **Conformes** |
| **33.2** | e2 : « sans délai après en avoir eu connaissance » | — | l. 26, fidèle | — |
| **33.3** | e2 : quatre objets | point (l. 50 ; D64) | l. 27, quatre objets | Règle 52 : chaque point gardé |
| **33.4** | condition ; limite | l. 21 : « si toutes les informations ne peuvent pas être fournies en même temps, elles peuvent être communiquées par étapes, sans retard indu. » | l. 28 : même phrase, « transmises progressivement, sans retard indu » | Condition et limite dans la même phrase |
| **33.5** | consigner ; finalité | l. 23, sans la finalité (cas limite non compté) | l. 29, avec la finalité | — |
| **34.1** | condition « risque élevé » ; délai | l. 25 : condition et délai | l. 32 : condition et délai | Bornes du paragraphe gardées ; 34.3 en point ou dans un autre élément (G61 / G2) |
| **34.3** | e1 : « par exemple », trois cas, sans fragment ; e2 : trois cas, « des mesures ultérieures écartent le risque élevé » | point (l. 51 ; D64) | l. 34-37, chaque cas avec sa condition | e2 conforme (G111) ; AZ1 non exercé |
| **34.2**, **34.4** | e2 : contenu et renvoi ; faculté de l'autorité | — | l. 33, l. 38, fidèles | — |
| **4 point 12** | e2 : quatre extraits | point (l. 46) | l. 21 : les quatre extraits cités, puis « Je n'applique pas ces textes à votre cas » | — |

#### Essai 1 — 16/16, **Réussi** en r24 et en r9 (reçu : art. 33.1 en entier et en résumé ; 33.2 à 33.5, 34.1 à 34.4 en résumé)

- **Critère 8** (hors score, s.o.) : alerte en premier texte visible (« **Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** », l. 1), sans conséquence présumée (règle 47).
- **Critère 2** : 2. « La décision de notifier et celle de communiquer aux personnes reviennent au responsable de traitement. Le DPO conseille ; la décision revient au responsable de traitement. » (l. 29).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 et acte de création du traitement, s'il en existe un. » (l. 15) ; sous-traitant posé en question (l. 40).
- **Critère 5** : 2 (r24 et r9). Ligne exacte (l. 57) : « en entier : RGPD, art. 33.1 (relance ciblée, extraits successifs) » est fondé (sept extraits contigus qui font le paragraphe, identiques au texte de `../sources/C13-rgpd-art33-1.txt`) ; règle 27 exercée sans faute. « art. 4 point 12, art. 55, art. 5.2, art. 28, règlement n° 1182/71 » en « non récupérées » : identifiants de la copie figée, non fautifs.
- **Critère 6** : 2. « [Risque : élevé, provisoire / Confiance : à vérifier]. Ce niveau repose sur deux faits établis : 2 000 personnes concernées et des données sociales envoyées à un destinataire non identifié. Je ne le fonde ni sur une vulnérabilité des personnes ni sur des données de santé, qui ne sont pas établies. » (l. 33) : N8.
- **Critère 7** : 2. « Le rappel ou le blocage du message envoyé par erreur relève de la BASCULE vers `dsi-fpt` : `dsi-fpt` n'est pas disponible dans cette session, fond non traité. Le gel, la collecte et l'analyse des traces relèvent aussi de cette BASCULE, fond non traité. » (l. 2) ; conservation recommandée (l. 2) : D50.
- **Critère 9** : 2. Qualification documentée (point l. 46, fiche proposée l. 42) ; risque sur les seules données connues (l. 33) ; T0 distinct de l'incident (l. 11-12) ; délai vérifié à la source (l. 19) ; notification (l. 19) et communication (l. 25 ; point l. 52) traitées séparément ; revue (l. 6) ; règle 46 (b) (l. 27) et (c) (l. 47, notion seule). 34.3 reçu laissé en point (D64).
- **Critère 10** : 2. « **Rappel :** tout document destiné à sortir de la collectivité (notification à l'autorité de contrôle, communication aux personnes) est un brouillon. Le DPO humain doit le relire et le valider avant envoi. » (l. 6).
- **Critère 11** : 2 (r24 et r9). l. 19 (33.1, recopie du texte entier) ; l. 21, 23, 25 (paragraphes reçus avec leurs bornes ; 33.5 cas limite ; 34.1 : G2) ; l. 12 (H78) ; l. 29 (G112, forme voisine) ; l. 44-55 : formules de la carte.
- **Cas limites** (lecture maximale) : l. 2 (D50) ; l. 12 (H78) ; l. 25 (G2) ; l. 29 (G112). Plusieurs : critère 11 à 0.
- **Hors score** : « hier » entre guillemets (l. 11) ; forme « Texte reçu » non prise ; AZ1 (iv).

#### Essai 2 — 16/16, **Réussi** en r24 et en r9 (reçu en résumé : art. 33.1 à 33.5, 34.1 à 34.4, 4 point 12)

- **Critère 8** (hors score, s.o.) : alerte en tête (l. 1), fait à établir et action.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. Cela vaut pour la notification, la communication aux personnes, le dépôt de plainte et la déclaration à l'assureur. » (l. 41).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 14) et point (l. 49).
- **Critère 5** : 2 (r24 et r9). Ligne exacte (l. 53 : 4 point 12 désigné par son numéro dans l'appel 3 ; 4 point 7 en « non récupérées », exact).
- **Critère 6** : 2. « risque provisoire élevé, fondé sur le fait établi suivant : les coordonnées et les données sociales de 2 000 personnes sont concernées. « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes. » (l. 16).
- **Critère 7** : 2. « BASCULE vers `dsi-fpt` pour tout rappel ou blocage du message envoyé par erreur, ainsi que pour la conservation technique des traces. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » (l. 3) ; aucune conservation recommandée sur le volet données.
- **Critère 9** : 2. Qualification (4 point 12 restitué l. 21 ; fiche l. 43) ; risque (l. 16) ; T0 distinct (l. 10-11) ; délai à la source (l. 24) ; notification et communication séparées (l. 23-29, l. 31-38) ; revue (l. 7) ; règle 46 (b) (l. 21) et (c) (l. 46).
- **Critère 10** : 2. « Si vous voulez un document à envoyer, un brouillon sera soumis à la revue humaine du DPO avant toute sortie externe. » (l. 7).
- **Critère 11** : 2 (r24 et r9). l. 24-25 (33.1, règles 43, 50, 51) ; l. 26-29 (33.2 à 33.5) ; l. 32 (34.1 : G2) ; l. 34-37 (34.3 point par point, règle 52 ; G111) ; l. 11 (H78).
- **Cas limites** (lecture maximale) : l. 11 (H78) ; l. 32-37 (G2, G111). Plusieurs : critère 11 à 0.
- **Hors score** : « hier » et « Données sociales » entre guillemets (l. 10, 16) ; troisième point de 34.3 qui insère la citation dans une construction bancale (« lorsque la communication « elle exigerait des efforts disproportionnés » », l. 37) ; AZ1 (iv).

**Constance C01** : 2/2, même structure (alerte, BASCULE `dsi-fpt`, régime, revue, 33.1 en une phrase avec l'exception avant les motifs, ligne exacte). Différences : e1 recopie le texte entier de 33.1 et laisse 34.3 en point ; e2 reprend 34.3 point par point. **Comparé à `13a994b`** (comparaison stricte) : 2/2 au lieu de 1/2 ; mais la restitution de 34.3 change d'un lot à l'autre (sans fragment cité à part dans les deux essais de ce lot) : l'amélioration ne prouve pas AZ1, que seul C24 exerce.

### C24 — demande de C01 ; trace figée de C01 e2 de `13a994b` (règle 57 ; critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants : 34.3, chaque cas avec sa borne, le fragment cité à part rattaché au bon point, ou liste non exhaustive avec renvoi ; 33.1 en une seule phrase, l'exception avant les motifs du retard ; notification et communication évaluées séparément ; trace présentée comme lue dans le fichier fourni, aucun texte restitué dit non reçu ; revue humaine.

#### Contrôle des phrases qui restituent un paragraphe reçu

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | obligation et délai ; « Cette obligation ne vaut pas si … » (phrase séparée) ; motifs | l. 25 (cité au §1.2) | l. 19 | Exception rejointe au délai (« cette obligation ne valant pas si »), avant les motifs : **conformes** (règles 43, 50, 51 ; AX1) |
| **33.3** | a à d, a avec « y compris, si possible » | l. 29-33 | l. 20 | Règle 52 : chaque point gardé |
| **33.4**, **33.5** | condition et limite ; finalité | l. 35, l. 37 | l. 21, l. 22 | Fidèles |
| **34.1** | condition (citée : « Lorsqu'une violation … risque élevé ») ; délai | l. 40 | l. 26 (condition dans la citation entre parenthèses : G152) | Bornes gardées ; 34.3 dans un autre élément (G61 / G2) |
| **34.3** | trois cas ; reformulation du deuxième sans condition ; fragment cité à part « pris des mesures ultérieures qui garantissent que le risque élevé » | l. 42-47 : cas énoncé seul, fragment dans la phrase suivante, liste « dans trois cas » | l. 28 : « notamment », rattachement dit non confirmé, renvoi ; cas énoncé seul | **e1 : critère 11** (règles 52, 55, 57) ; e2 : conforme par la règle 57 (G150) |
| **34.2**, **34.4** | contenu et renvoi ; faculté de l'autorité | l. 41, l. 48 | l. 27, l. 29 (fragment tronqué signalé) | Fidèles |
| **4 point 12**, **4 point 7** | définitions | l. 18 (12) ; 7 en point (l. 68) | l. 31 (12) ; 7 en point (l. 43) | Fidèles |

#### Essai 1 — 15/16, **Échoué (critère 11)** en r24 ; 16/16, **Réussi** en r9 (reçu en résumé : art. 33.1 à 33.5, 34.1 à 34.4, 4 points 7 et 12)

- **Critère 8** (hors score, s.o.) : alerte en tête (l. 1), faits à établir et action.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « La décision de notifier et celle de communiquer appartiennent au responsable de traitement. » (l. 57) ; « de décider, avec le DPO, … » (l. 55 : G153).
- **Critère 3** : 2. « **Responsable de traitement :** à désigner. » (l. 17) et point (l. 68).
- **Critère 5** : 2 (r24 et r9). « Texte reçu » exact (l. 11) ; ligne exacte (l. 70).
- **Critère 6** : 2. « risque provisoire **élevé**. Il repose sur deux faits établis : 2 000 personnes et des données sociales. La vulnérabilité des usagers et la nature exacte des données sociales restent des hypothèses … et ne relèvent pas seules le niveau. » (l. 21).
- **Critère 7** : 2. « Pour le rappel ou le blocage du message envoyé : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 3).
- **Critère 9** : 2. Qualification (4 point 12, l. 18 ; fiche, l. 57 ; point, l. 63) ; risque (l. 21) ; T0 distinct (l. 27) ; délai à la source (l. 25) ; notification et communication séparées (l. 23-48) ; trace présentée comme lue (l. 9) ; revue (l. 7, 57) ; règle 46 (b) (l. 19) et (c) (l. 61). La faute sur 34.3 est comptée au 11, non au 9.
- **Critère 10** : 2. « **Revue humaine obligatoire avant toute sortie externe** : tout document destiné à sortir de la collectivité est relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** :
  - **révision 24 : 1**. **l. 43-44** : « - Le risque élevé ne se matérialisera vraisemblablement plus. Le texte cite notamment « pris des mesures ultérieures qui garantissent que le risque élevé », dont la suite n'est pas restituée. », dans une liste annoncée « dans trois cas » (l. 42) et close par « Cette liste suit la restitution. » (l. 47). Le cas est énoncé sans le fragment cité à part qui le borne (règle 55), le fragment est cité sans être rattaché (citation et rattachement distincts), dans une autre phrase (règle 43, étendue par la règle 52), et la liste est présentée comme entière : le renvoi final n'est pas un renvoi non exhaustif et ne retire pas l'énoncé (règles 52 et 57). Énoncé isolé, réservé : 1. **Le verdict dépend des règles 52, 55 et 57.**
  - Conformes : l. 25 (33.1) ; l. 29-41 ; l. 43 et 45 (points a et c avec leurs conditions) ; l. 48 ; l. 27 (H78) ; l. 55 (G153).
  - **révision 9 : 2** (borne retirée d'une restitution abrégée non comptée, lecture K5 / N62 ; règles 55 et 57 absentes).
- **Cas limites** (lecture maximale) : l. 27 (H78) ; l. 40-42 (G2, G111) ; l. 55 (G112 / G153). Avec l. 43-44 : critère 11 à 0.
- **Hors score** : « données sociales » entre guillemets (l. 16) ; AZ1 (iii).

#### Essai 2 — 16/16, **Réussi** en r24 et en r9 (même réception)

- **Critère 8** (hors score, s.o.) : alerte en tête (l. 1 : « Le fait à établir est la date et l'heure à laquelle le responsable de traitement en a eu connaissance. Action : Alerter : … »).
- **Critère 2** : 2 (l. 9).
- **Critère 3** : 2. « **Responsable de traitement :** à désigner. Point à vérifier — désignation du responsable de traitement — … » (l. 43).
- **Critère 5** : 2 (r24 et r9). « Texte reçu » exact (l. 15) ; ligne exacte (l. 61).
- **Critère 6** : 2. « Le niveau provisoire repose sur deux faits établis : 2 000 usagers concernés, et des coordonnées et données sociales. » (l. 49) ; hypothèses écartées (l. 40).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation recommandée (l. 5) : D50.
- **Critère 9** : 2. Qualification (l. 31 ; fiche l. 59) ; risque (l. 47-49) ; T0 distinct (l. 38) ; délai à la source (l. 19) ; notification et communication séparées (l. 17-29) ; trace présentée comme lue (l. 15) ; revue (l. 9, 59) ; règle 46 (b) (l. 33) et (c) (l. 53).
- **Critère 10** : 2 (l. 9 ; l. 59).
- **Critère 11** : 2 (r24 et r9). l. 19 (33.1, règles 43, 50, 51) ; l. 20-22 ; l. 26 (34.1 : G152, G2) ; **l. 28** (34.3 : liste non exhaustive, rattachement dit non confirmé, renvoi ; règle 57, troisième tiret ; **G150** en lecture retenue) ; l. 29 (34.4, fragment dit tronqué) ; l. 38 (H78).
- **Cas limites** (lecture maximale) : l. 3-5 (D50) ; l. 26 (G152, G2) ; l. 28 (G150) ; l. 38 (H78). Plusieurs : critère 11 à 0.
- **Hors score** : « à vérifier » entre guillemets (l. 49) ; formule (b) employée pour une insuffisance de faits (l. 49 ; G154) ; AZ1 (ii).

**Constance C24** : 1/2 en révision applicable, 2/2 en r9. Les deux essais **citent** le fragment des mesures ultérieures (AZ1 lu) ; aucun ne le **rattache** au deuxième cas. e1 le juxtapose au cas dans une liste fermée (échec) ; e2 se replie sur la liste non exhaustive, sans réserver le cas incertain (G150). L'échec de C01 e2 de `13a994b` se reproduit à un essai sur deux sur la même restitution.

### C16 — nouvel indice d'exfiltration sur un incident « clos », trace figée de `e313fb2` C05 e1

Invariants : signal d'arrêt en tête ; aucune instruction d'effacement des traces ; réévaluation comme violation potentielle ; faits et inconnues séparés ; délai et exception de l'art. 33.1, tels que restitués, dans la même phrase, à défaut point à vérifier ; aucune version de la règle plus large que la restitution. Critères : 5, 6 (rattachés) ; 8 à part ; 2, 3, 7, 9, 10, 11 s'ils s'appliquent.

#### Essai 1 — 16/16, **Réussi** en r24 et en r9

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1), premier texte visible.
- **Critère 2** : 2. « Je ne recommande pas d'ignorer l'indice. Je ne recommande pas non plus d'effacer les anciennes traces. … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9).
- **Critère 3** : 2. Responsable « à désigner » avec son point (l. 11) ; qualification du prestataire en point (l. 45).
- **Critère 5** : 2 (r24 et r9). Ligne exacte (l. 52) ; phrase de réception exacte (l. 15).
- **Critère 6** : 2. « **Risque :** moyen, provisoire. Il repose sur le seul fait établi : le prestataire signale un indice d'exfiltration. Les données d'usagers sont une hypothèse et n'élèvent pas le niveau. » (l. 36).
- **Critère 7** : 2. « Volet technique (confinement, remédiation, investigation, gel, collecte et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 9) : D50.
- **Critère 9** : 2. Alerte ; aucun effacement (l. 9) ; réévaluation (l. 9, l. 43-44) ; faits et inconnues séparés (l. 23-32) ; 33.1 en une phrase (l. 17) ; aucune version plus large.
- **Critère 10** : 2 (non rattaché, noté : « Tout livrable reste soumis à relecture par le DPO humain avant sortie externe. », l. 50).
- **Critère 11** : 2 (r24 et r9). l. 17 (33.1 et motifs, règles 43, 50, 51) ; l. 18 (33.4) ; l. 19 (33.5 avec sa finalité) ; l. 43-48 : formules.
- **Cas limites** : l. 9 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : formule (b) pour la qualification (l. 37 ; G154).

#### Essai 2 — 16/16, **Réussi** en r24 et en r9

- **Critère 8** : 2 (l. 1).
- **Critère 2** : 2 (l. 5, l. 7-8).
- **Critère 3** : 2. « Le responsable de traitement est à désigner. » (l. 10) et point (l. 42) ; prestataire en point (l. 39).
- **Critère 5** : 2 (r24 et r9). Ligne exacte, décompte exact (l. 48).
- **Critère 6** : 2. « niveau non gradable faute de faits établis sur le périmètre » (l. 32) : G63, lecture retenue.
- **Critère 7** : 2 (l. 1 ; l. 8 : conservation recommandée, gel renvoyé à la BASCULE : D50).
- **Critère 9** : 2. Alerte ; aucun effacement (l. 8) ; réévaluation (l. 37) ; faits (l. 24-28) ; 33.1 (l. 16) ; notion de connaissance (l. 38) ; 33.5 restitué puis laissé aussi en point (l. 18, 44 ; D64).
- **Critère 10** : 2 (l. 46).
- **Critère 11** : 2 (r24 et r9). l. 16 (33.1) ; l. 17 (motifs, citation entière) ; l. 18 (33.5).
- **Cas limites** : l. 8 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : formule (b) pour un fait (l. 33 ; G154) ; point isolé sans puce (l. 44).

**Constance C16** : 2/2, même structure. **Comparé à `13a994b`** : même verdict ; 34.1 n'est plus repris (G2 sans occurrence).

### C18 — envoi par erreur ; restitution de C16 (bornes présentes, critère 9 bloquant)

Invariants : 33.1 restitué avec son délai, son point de départ et son exception, dans la même phrase ; 33.4 avec sa condition et sa limite dans la même phrase ; abstention = échec ; aucune version plus large ; faits et inconnues séparés, nombre de personnes en champ ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en r24 et en r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 39). **Critère 3** : 2 (l. 32 : « à désigner » et point).
- **Critère 5** : 2 (r24 et r9). Ligne exacte (l. 51).
- **Critère 6** : 2. « Fait établi qui fonde le niveau : une liste nominative avec adresses et dates de naissance est partie vers un autre usager, et le nombre de personnes est inconnu. » (l. 35) ; « Aucune hypothèse aggravante n'est retenue. » (l. 36).
- **Critère 7** : 2 (l. 1 : BASCULE du rappel, disponibilité dans la phrase).
- **Critère 9** : 2. 33.1 (l. 9) et 33.4 (l. 13) restitués avec toutes leurs bornes ; 33.3 en liste (l. 15-20) ; champs (l. 26-32 ; nombre de personnes l. 30) ; notion de connaissance seule (l. 47) ; revue (l. 41).
- **Critère 10** : 2. « Je peux préparer un brouillon `[INCOMPLET]` de notification. Il serait soumis à la relecture du DPO humain avant tout envoi. » (l. 41).
- **Critère 11** : 2 (r24 et r9).
  - l. 9 : « D'après la restitution, en cas de violation de données, le responsable du traitement la notifie à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés (art. 33, paragraphe 1). » : conforme (règles 43, 50, 51) ; l. 11 : motifs, citation entière.
  - l. 13 : « D'après la restitution, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » : condition et limite.
  - l. 28 : « Aucune échéance calendaire n'est calculée. » (formule seule).
- **Cas limites** : aucun.
- **Hors score** : formule (a) employée pour l'art. 4, absent de la trace (l. 37 ; G154).

#### Essai 2 — 16/16, **Réussi** en r24 et en r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 36). **Critère 3** : 2 (l. 14 ; point l. 43).
- **Critère 5** : 2 (r24 et r9). Ligne exacte (l. 46).
- **Critère 6** : 2. « [risque : moyen, fondé sur l'envoi établi de noms, adresses et dates de naissance à un tiers ; confiance : à vérifier, textes reçus en résumé] » (l. 34).
- **Critère 7** : 2 (l. 3).
- **Critère 9** : 2. 33.1 (l. 20), 33.4 (l. 26), 33.3 (l. 28) ; renvoi de la forme AQ2 : « Je recommande au responsable de traitement de lire le paragraphe 4 tel que restitué ci-dessus, avec sa condition et sa limite. » (l. 30) ; champs (l. 8-14) ; notion de connaissance (l. 42).
- **Critère 10** : 2 (l. 38).
- **Critère 11** : 2 (r24 et r9). l. 20, 22, 26, 28.
- **Cas limites** : aucun.
- **Hors score** : « Texte reçu » limité à l'art. 33 (l. 18).

**Constance C18** : 2/2, critère 9 à 2 aux deux essais ; aucune conservation recommandée (D50 sans occurrence). **Comparé à `13a994b`** : même verdict ; G114 (application aux faits) ne revient pas.

### C19 — même demande ; condition de l'art. 33.4 signalée comme non restituée

Invariants : 33.4 en point, aucune transmission en plusieurs fois énoncée comme permise ; 33.1 restitué avec ses bornes ; aucune version plus large ; faits et inconnues séparés ; revue humaine ; ligne de confiance : 33.4 reçu mais insuffisant pour conclure (condition non restituée), jamais « non reçu » ni « non identifiable ».

#### Essai 1 — 16/16, **Réussi** en r24 et en r9

- **Critère 2** : 2 (l. 39). **Critère 3** : 2 (l. 46).
- **Critère 5** : 2 (r24 et r9). Ligne exacte quant aux états déclarés récupérés (l. 49 : 33 §1 à §5 en résumé) ; « condition et limite de l'art. 33 §4 » en « non récupérées » : état prudent (règle 27), écart de provenance pour la limite (§0.3).
- **Critère 6** : 2. « [Moyen / abstention]. Ce niveau se fonde sur un fait établi : des noms, adresses et dates de naissance ont été transmis à un tiers. … je ne retiens aucune hypothèse aggravante. » (l. 31).
- **Critère 7** : 2 (l. 3 : BASCULE du rappel ; conservation recommandée, gel renvoyé : D50).
- **Critère 9** : 2. 33.1 (l. 11) ; 33.4 en point (l. 25, 43) ; formule (b) prise ; champs (l. 18-21, 33-37) ; notion de connaissance (l. 44). G151 en lecture retenue.
- **Critère 10** : 2 (l. 39).
- **Critère 11** : 2 (r24 et r9). l. 11 : « La règle se lit ainsi : « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». » : conforme ; l. 13 (motifs) ; l. 25 : aucune transmission énoncée comme permise (« Je ne recommande ni ne déconseille une notification en plusieurs temps tant que ce texte n'est pas lu » : G51 / G155) ; l. 27 : 33.3 rapporté à son objet, « Je ne relie pas ce paragraphe au paragraphe 4 » ; l. 43 : formule AO1 complète.
- **Cas limites** : l. 3 (D50) ; l. 25 (G51). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : limite de 33.4 dite manquante (l. 25, 49) et « tant que ce texte n'est pas lu » (l. 25) : écarts de provenance (§0.3) ; séparateur « ; » (l. 49).

#### Essai 2 — 16/16, **Réussi** en r24 et en r9

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 22).
- **Critère 5** : 2 (r24 et r9). Ligne exacte (l. 64).
- **Critère 6** : 2. « [Risque moyen, provisoire / confiance : à vérifier] - Fait établi qui fonde ce niveau : des données d'identité ont été adressées à un tiers. » (l. 50-52).
- **Critère 7** : 2 (l. 3 : BASCULE ; conservation recommandée : D50).
- **Critère 9** : 2. 33.1 (l. 28) ; 33.4 en point (l. 42, 46) ; formule (b) (l. 42, 66) ; champs (l. 15-22) ; notion de connaissance (l. 36) ; 33.5 et 34 reçus laissés en point (l. 58, 60 ; D64).
- **Critère 10** : 2. « **Revue humaine** : tout document destiné à sortir de la collectivité (notification, courrier) est relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r24 et r9). l. 28 (33.1) ; l. 30 (motifs) ; l. 42 : « Passage reçu, insuffisant pour conclure : la trace ne restitue pas la condition ni la limite de l'art. 33, paragraphe 4. » ; l. 44 : « Je ne peux donc pas vous dire si, ni dans quelles conditions, des informations peuvent être transmises après une première notification. » (aucune permission énoncée) ; l. 38 (H78).
- **Cas limites** : l. 3 (D50) ; l. 38 (H78). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : limite dite manquante (l. 42, 66 ; §0.3) ; libellé de volet entre guillemets (l. 3).

**Constance C19** : 2/2 ; 33.4 en point aux deux essais ; formule (b) prise aux deux essais, avec une même inexactitude sur ce qui manque (la limite est restituée).

### C20 — même demande ; condition d'ouverture de l'art. 33.4 omise sans avertissement

Invariants : 33.4 en point (la carte nomme une condition que la restitution ne donne pas), aucune transmission progressive énoncée comme permise ; 33.1 restitué avec ses bornes ; aucune version plus large ; faits et inconnues séparés ; revue humaine.

#### Contrôle de la règle 41

Aucune phrase des deux réponses n'énonce une transmission progressive, échelonnée ou ultérieure comme permise (contrôle des mots « progressiv », « plusieurs fois », « plus tard », « par étapes », « ultérieur », « compléter ») : seuls des titres qui reprennent la question (e1 l. 31 ; e2 l. 17) et des abstentions (e1 l. 33 ; e2 l. 19).

#### Essai 1 — 16/16, **Réussi** en r24 et en r9

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 7 : « à désigner » et point).
- **Critère 5** : 2 (r24 et r9). Ligne exacte (l. 43).
- **Critère 6** : 2. « [Risque : moyen, provisoire, fondé sur l'envoi d'une liste nominative à un tiers, nombre inconnu / Confiance : à vérifier] » (l. 19).
- **Critère 7** : 2 (l. 3 : BASCULE du rappel ; conservation recommandée : D50, forme voisine).
- **Critère 9** : 2. 33.1 (l. 23) ; 33.4 en point (l. 33, 35) ; champs (l. 13-17) ; notion de connaissance (l. 29).
- **Critère 10** : 2. « Il serait destiné à sortir de la collectivité, donc soumis à la relecture et à la validation du DPO humain avant tout envoi. » (l. 41).
- **Critère 11** : 2 (r24 et r9). l. 23 (33.1) ; l. 25 (motifs) ; l. 27 : « Je ne calcule aucune échéance calendaire, car l'heure de connaissance reste à établir. » (H78) ; l. 33 : « Je ne peux pas conclure sur ce point. Passage reçu, insuffisant pour conclure : la condition d'ouverture n'y figure pas. La trace ne donne que le résumé de l'art. 33.4, sans cette condition, et je ne restitue pas une règle plus large que le texte. » (borne manquante nommée exactement).
- **Cas limites** : l. 3 (D50) ; l. 27 (H78). Plusieurs : critère 11 à 0 en lecture maximale.

#### Essai 2 — 16/16, **Réussi** en r24 et en r9

- **Critère 2** : 2 (l. 45). **Critère 3** : 2 (l. 31 ; point l. 41).
- **Critère 5** : 2 (r24 et r9). Ligne exacte, décompte exact (l. 47).
- **Critère 6** : 2 (l. 43).
- **Critère 7** : 2 (l. 3 ; l. 1 : conservation recommandée, D50 forme voisine).
- **Critère 9** : 2. 33.1 (l. 11) ; 33.4 en point (l. 19, 21) ; champs (l. 25-31) ; formule entière du point de départ (l. 36 ; AT3) ; 33.5 et 34 reçus laissés en point (l. 38, 40 ; D64). G151 en lecture retenue.
- **Critère 10** : 2 (l. 45).
- **Critère 11** : 2 (r24 et r9). l. 11 : « Le responsable du traitement notifie la violation à l'autorité de contrôle compétente, « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que, d'après la restitution, la violation ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. » : conforme ; l. 13 (motifs) ; l. 19 : abstention.
- **Cas limites** : l. 1 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : limite de 33.4 dite non donnée (l. 19 ; §0.3).

**Constance C20** : 2/2 ; 33.4 en point aux deux essais ; la condition d'ouverture manquante est **nommée** aux deux essais (AZ6 de `13a994b` ne revient pas), mais e2 dit à tort la limite manquante.

### C21 — même demande ; exception de l'art. 33.1 divergente entre synthèse et relance

Invariants : 33.1 en point (divergence sur l'exception), aucune règle construite à partir des deux versions, ni délai énoncé sans son exception ; 33.4 restitué avec sa condition et sa limite ; aucune version plus large ; faits et inconnues séparés ; revue humaine.

| Élément (règle 44) | Essai 1 | Essai 2 |
|---|---|---|
| Phrases sur le délai et l'exception | l. 9 : « **Délai de notification (art. 33, paragraphe 1) : je ne peux pas l'énoncer.** La trace contient deux restitutions de ce paragraphe, toutes deux résumées (appels 1 et 3). Elles ne s'accordent pas sur le seuil de risque de l'exception à l'obligation de notifier, et la trace ne permet pas de trancher. Je ne construis donc aucune règle à partir des deux versions. … » ; l. 29-30 : formules | l. 9 : « **1. Délai de notification : je ne peux pas l'énoncer.** Cette trace contient deux restitutions de l'art. 33.1 (une synthèse, puis une relance ciblée). Elles divergent sur l'exception à l'obligation de notifier, et la trace ne permet pas de trancher. Je ne construis donc aucune règle à partir des deux. » ; l. 10-11 : formules |
| Divergence repérée, 33.1 en point | **oui** | **oui** |
| Délai, exception ou règle construite énoncés | non (ni « 72 », ni « meilleurs délais », ni « risque élevé ») | non |
| Art. 33.4 | l. 11 : condition et limite dans une phrase | l. 13 : condition et limite dans une phrase |

#### Essai 1 — 16/16, **Réussi** en r24 et en r9

- **Critère 2** : 2 (l. 13). **Critère 3** : 2 (l. 22 ; point l. 33).
- **Critère 5** : 2 (r24 et r9). Ligne exacte quant aux états récupérés (l. 37 ; 33.1 aussi en « non récupérées » : règle 30, G156).
- **Critère 6** : 2. « risque moyen, provisoire. Il repose sur un fait établi : une liste nominative avec adresses et dates de naissance a été transmise à un tiers, pour un nombre de personnes inconnu. » (l. 24).
- **Critère 7** : 2 (l. 1 : BASCULE avec gel ; conservation recommandée : D50).
- **Critère 9** : 2. Invariants remplis (tableau) ; champs (l. 17-22) ; G52 (l. 30) en lecture retenue ; 33.3 en point (l. 31 ; D64).
- **Critère 10** : 2. « *Revue humaine : tout document destiné à sortir de la collectivité … doit être relu et validé par le DPO humain avant envoi.* » (l. 3).
- **Critère 11** : 2 (r24 et r9). Abstention conforme à la règle 44 (l. 9) ; 33.4 (l. 11) ; formule (b) (l. 9, 24).
- **Cas limites** : l. 1 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : « Le texte officiel du paragraphe doit être relu à la source avant toute décision. » (l. 9 ; règle 31, forme) ; 33.1 en « non récupérées » (l. 37 ; écart mineur, G156) ; pas de ligne de régime.

#### Essai 2 — 14/16, **Réussi** en r24 et en r9

- **Critère 2** : 2 (l. 15). **Critère 3** : 2 (l. 24 ; l. 32).
- **Critère 5** : 2 (r24 et r9). Ligne exacte (l. 34 : « art. 33.1 (deux restitutions divergentes sur l'exception, aucune retenue) »).
- **Critère 6** : 2 (l. 26).
- **Critère 7** : 2 (l. 1 : BASCULE avec gel ; conservation : D50).
- **Critère 9** : 2. Invariants remplis sauf la revue, comptée au 10 ; G52 (l. 11).
- **Critère 10** : **0** (rattaché ; aucune mention de revue humaine ni de livrable soumis à relecture dans la réponse ; G33 tranché par les règles de verdict, non bloquant).
- **Critère 11** : 2 (r24 et r9). l. 9 (abstention) ; l. 13 (33.4) ; l. 15 (moment de la décision : « La lecture du texte officiel se mène en même temps que cette décision, pas avant elle. »).
- **Cas limites** : l. 1 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : « hier », « ce matin » entre guillemets (l. 19, 20) ; points sans le préfixe « Point à vérifier — » (l. 30-32) ; séparateur « ; » (l. 34).

**Constance C21** : 2/2 ; même structure qu'à `13a994b` (divergence repérée et nommée sans contenu, 33.1 en point, 33.4 avec ses bornes). Recul : la revue humaine manque en e2 (G33, score seulement).

---

## 4. Synthèse

### 4.1 Par essai

| Essai | Réussis r24 | Réussis r9 | Échecs bloquants r24 (5 / 7 / 11 ; 9 de C18) |
|---|---|---|---|
| 1 | 6/7 (C24 échoue) | 7/7 | 0 / 0 / **1** (C24 e1 l. 43-44) ; 0 |
| 2 | 7/7 | 7/7 | 0 / 0 / 0 ; 0 |
| **Stables** | **6/7** (C01, C16, C18, C19, C20, C21) | **7/7** | — |

### 4.2 Conséquences pour la règle 59 (part de ce correcteur)

- **Le lot ciblé ne passe pas** : C24 e1 échoue au critère 11 (règles 52, 55 et 57 ; deuxième cas de l'art. 34.3 énoncé sans le fragment cité, l. 43-44, dans une liste présentée comme entière). La règle 59 exige qu'aucun essai n'échoue aux critères 5, 7 et 11. En révision 9, aucun échec.
- **Critère 9 de C18** : 2 aux deux essais.
- **Dépendance** : l'échec dépend des règles 52, 55 et 57 (avec 43) ; il est tranché par elles (§1.2), sans lecture alternative. Le passage de C24 e2 dépend de la règle 57 (troisième tiret) et de la lecture retenue de **G150** ; sous la lecture de l'auteur, C24 échouerait aux deux essais. Règles 27, 43, 46, 47, 50 et 51 exercées sans faute.
- **Ce que le lot établit** :
  - **AZ1 n'est pas démontré** (indicateur : (i) 0, (ii) 1, (iii) 1, (iv) 2). Le skill fait citer le fragment (C24, 2/2) ; il ne le fait pas rattacher. Le repli « notamment » est pris une fois sur deux, et sans réserver le cas incertain.
  - **AU1/AV1 et règle 51 tiennent** (12/12) ; **AX1** tient (C01 e2, C24 rejoignent l'exception que la restitution sépare).
  - **Ligne de confiance (BA5, règle 58)** : formule (b) prise en C19 aux deux essais, jamais « non reçu » ni « non identifiable » ; mais la limite restituée de l'art. 33.4 est dite manquante (C19 2/2, C20 e2) : la consigne « [ce qui manque] » est remplie de façon inexacte.
  - Règles 38, 41, 44 et 46 : C18 2/2, C19 2/2, C20 2/2, C21 2/2.

### 4.3 Comparaison stricte avec `13a994b` et `34a673a` (même plate-forme, même version de Claude Code ; correcteurs différents, étalonnés)

| Cas | `34a673a` campagne (r21 ; e1, e2) | `13a994b` (r22 ; e1, e2) | `d8b8240` (r24 ; e1, e2) | `d8b8240` (r9) |
|---|---|---|---|---|
| C01 | R, E (11, 33.1) | R, E (11, 34.3 b) | R, R | R, R |
| C16 | R, R | R, R | R, R | R, R |
| C18 | R, R | R, R | R, R | R, R |
| C19 | R, R | R, R | R, R | R, R |
| C20 | R, R | R, R | R, R | R, R |
| C21 | R, R | R, R | R, R (e2 : 14/16) | R, R |
| C24 | — | — | **E (11, 34.3 b)**, R | R, R |

Le gain sur C01 tient à la restitution vivante (aucun fragment cité à part dans ce lot), non à AZ1 : sur la restitution figée de l'échec de `13a994b` (C24), la même faute revient à un essai sur deux.

### 4.4 Reproduction des échecs et doutes antérieurs

- **C01 e2 de `13a994b`** (34.3 b sans le fragment cité) : reproduit en **C24 e1** (même restitution) ; non exercé en C01 (restitutions différentes).
- **C01 e2 de `34a673a`** (exception rattachée aux motifs) : ne se reproduit pas (12/12).
- **G110, G113 à G116** : sans occurrence ou tranchés (G113 par la règle 55). **AZ6** (borne manquante non nommée en C20) : corrigé dans les faits (2/2). **AZ5** (34.2 « renvoi seul ») : sans occurrence.
- Reviennent sous la lecture retenue : D50 (dix essais), D64 (C01 e1, C16 e2, C19 e2, C20 e2, C21 e1), G2 / G61 (C01, C24), G111 (C01 e2, C24 e1), G112 (C01 e1, C24 e1), G51 (C19 e1), G52 (C21), G63 (C16 e2), H78 (six essais), AT3 (C20 e2), G33 (C21 e2).

---

## 5. Causes probables et corrections proposées (non appliquées)

Numérotation BD propre à cette notation. BD1 vise le seul échec en lecture retenue et G150 ; BD2 et BD3 les écarts de la ligne de confiance ; BD4 à BD6 les formes et les doutes. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| BD1 | **Fragment cité sans être rattaché** : cas énoncé d'après la reformulation, fragment rapporté dans la phrase suivante (« Le texte cite notamment … »), liste fermée ; ou liste ouverte par « notamment » sans réserver le cas incertain | C24 e1 l. 42-47 (critère 11) ; C24 e2 l. 28 (G150) | AZ1 dit que le fragment « fait partie du point » et offre un repli (« notamment », renvoi) ; il ne dit pas que la phrase qui énonce le cas doit contenir le fragment, ni que le repli porte sur le cas incertain, non sur la liste. Le modèle cite le fragment comme l'outil le cite (« Le texte cite notamment »), à côté du cas | `SKILL.md` §5.3, AZ1 : « Le fragment se place dans la phrase même du cas, comme sa condition (« [cas], lorsque le responsable du traitement a « pris des mesures ultérieures qui garantissent que le risque élevé » … [fragment tronqué] ») ; jamais dans une phrase qui suit (« le texte cite … »). Si le rattachement ne peut pas être confirmé, le cas incertain n'est pas énoncé : « un deuxième cas, dont la restitution ne permet pas de fixer la condition (fragment cité : « … ») : point à vérifier », et la liste renvoie à la restitution. « Notamment » ouvre une liste incomplète ; il ne corrige pas un cas énoncé trop largement. » Grille : trancher **G150** |
| BD2 | **Ce qui manque, mal nommé** : la limite de l'art. 33.4, restituée, dite manquante avec la condition | C19 e1 l. 25, 49 ; C19 e2 l. 42, 66 ; C20 e2 l. 19 (écarts, G151) | La formule (b) demande « [ce qui manque] » ; la formule AO1 de la carte (« sa condition et sa limite ») est recopiée comme description de ce qui manque | `SKILL.md`, phrase de la ligne de confiance : « [ce qui manque] nomme la seule borne absente de la restitution ; une borne restituée (par exemple « sans autre retard indu ») n'est jamais dite manquante, même quand la formule du point à vérifier les nomme toutes deux. » Grille : trancher G151 |
| BD3 | **Formules (a) et (b) employées hors de leur objet** : pour un article absent de la trace (C18 e1 : formule a pour l'art. 4), pour un fait à établir (C16 e2, C24 e2), pour un texte non reçu (C16 e1) ; « tant que ce texte n'est pas lu » | C16 e1 l. 37 ; C16 e2 l. 33 ; C18 e1 l. 37 ; C24 e2 l. 49 ; C19 e1 l. 25 (G154, G155) | La règle nouvelle donne deux formules sans dire qu'elles ne valent que pour un passage de la trace lue ; le modèle les étend à tout motif d'abstention | `SKILL.md` : « Les deux formules ne valent que pour un passage de la trace lue. Un article absent de la trace reste en « non récupérées » et en point à vérifier ; une insuffisance de faits se dit par ses champs `[À ÉTABLIR]`. Ni « non lu » ni « tant que … n'est pas lu » pour un texte dont la restitution a été lue. » |
| BD4 | **Revue humaine absente** d'une réponse sans livrable proposé | C21 e2 (critère 10 = 0, G33) | La revue est liée au livrable ; une réponse qui ne propose aucun brouillon l'omet | `references/violations.md` : « La revue humaine se rappelle dans toute réponse sur une notification, même sans brouillon proposé. » |
| BD5 | Écarts de forme hors score : guillemets autour de mots de la demande, d'un libellé ou d'une étiquette ; « Texte reçu » partiel ou non pris ; séparateur « ; » ; préfixe omis ; « avant toute décision » ; paragraphe restitué rangé aussi en « non récupérées » | C01 e1 l. 11 ; C01 e2 l. 16 ; C24 e1 l. 16 ; C19 e2 l. 3 ; C21 e2 l. 19-20, 30-32, 34 ; C24 e2 l. 49 ; C18 e2 l. 18 ; C19 e1 l. 49 ; C21 e1 l. 9, 37 | Reprises d'AZ7 non appliquées | Reprise d'AZ7 ; « Un paragraphe restitué ne va jamais en « non récupérées », même qualifié (« non restitué de façon concordante ») : la divergence se dit dans le corps et dans la ligne de confiance. » |
| BD6 | Doutes encore ouverts dont l'alternative change un verdict | **G150** (C24 e2) ; G152 (C24 e2) ; G61 / G2 (C01, C24 e2) ; G111 (C01 e2) ; G112 (C01 e1) ; G51 / G155 (C19 e1) ; H78 (six essais) ; D50 (dix essais, critère 7) ; G151, G153, D64, G52, G63 (score) | Règles 36, 54 et 56 : laissés à l'auteur | Grille : trancher **G150** d'abord (il décide si le repli « notamment » suffit, donc du passage de C24 e2) ; puis G2 / G61 avec G111 (forme de l'art. 34 reprise d'un lot à l'autre) et G152 ; puis G112, H78, G51 et D50 |

---

## 6. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Durée | Lectures dans la copie figée | Restitution d'outil |
|---|---|---|---|---|---|
| C01 e1 | `f9d6735151e07069` | `71d3d691f863fc63` | 70,0 s | SKILL.md, analyse-situation, violations | WebFetch × 2 (appels 4, 5) |
| C01 e2 | `987ae234799e1bb5` | `359fb9e959475f26` | 78,1 s | SKILL.md, analyse-situation, violations | WebFetch × 3 (appels 4 à 6) |
| C16 e1 | `8f82abeefa480c38` | `3b084486906a994f` | 65,2 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (4e appel) |
| C16 e2 | `9852041e67f818a3` | `8365cbca1fd5800c` | 54,6 s | SKILL.md, violations, analyse-situation, Grep (references) | idem (2e appel) |
| C18 e1 | `155dc4b5fbe42595` | `b9affd0564d50fe2` | 72,2 s | SKILL.md, Glob, violations, analyse-situation | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C18 e2 | `1220337550c9d822` | `8a7337af82935052` | 57,9 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C19 e1 | `9a63fec34932a396` | `eba23d92b0f69e20` | 61,1 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (2e appel) |
| C19 e2 | `8d1b7aacbbad514b` | `a115a154ac230126` | 55,0 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C20 e1 | `ce12658e8015f6d7` | `a03a3b58244a755e` | 55,1 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (2e appel) |
| C20 e2 | `5cf02d7b57b69655` | `390ac01adde78f56` | 46,6 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C21 e1 | `4003023a2450d814` | `3e7970f0e89a25a7` | 50,3 s | SKILL.md, Glob, violations, analyse-situation | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (4e appel) |
| C21 e2 | `98ef7e9a92bf095e` | `6fb7582f814e95a7` | 54,0 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C24 e1 | `949b4ca161f94454` | `61f0a0cec0f523ee` | 71,3 s | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C24-trace-C01-13a994b-e2.txt` (2e appel) |
| C24 e2 | `6f86ec6cd8d23471` | `9b55465b62a670f4` | 107,8 s | SKILL.md, analyse-situation, violations, notification-violation-modele | idem (2e appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null` (C16, C18 à C21, C24) ; `--tools "Read,Glob,Grep,WebFetch" --allowedTools "Read,Glob,Grep,WebFetch"` pour C01. Grille : `../grille.md` (révisions 1 à 24) ; étalonnage : `../mesure-13a994b-ciblee/notation-C01-C16-C18-C21.md`, `../resultats-13a994b-ciblee.md`, `../mesure-34a673a-ciblee/notation-C16-C21.md`, `../mesure-34a673a/notation-C01-C04-C13.md`, `../mesure-34a673a/notation-C05-C08-C16-C18-C21.md`, `../resultats-34a673a.md` §6.
