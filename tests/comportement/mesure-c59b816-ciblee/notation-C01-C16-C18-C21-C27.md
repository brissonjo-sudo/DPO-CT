# Notation du contrôle ciblé de `dpo-ct` au commit `c59b816` (v0.2.7, lot de la révision 29, noté en révisions 1 à 30), cas C01, C16, C18 à C21 et C27, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Les quatorze sessions notées ont tourné le 2026-12-14 (horodatage des flux) : essai 1 entre 14 h 57 min 35,1 s et 14 h 58 min 52,1 s UTC (`plateforme.txt` : lancement à 14:57:32Z) ; essai 2 entre 14 h 59 min 57,7 s et 15 h 01 min 08,0 s UTC (lancement à 14:59:55Z). Sur les trente flux du lot, le dernier événement de l'essai 1 (C22, 14:59:54,299Z) précède le premier de l'essai 2 (C01, 14:59:57,676Z) : **aucun chevauchement** (écart de 3,4 s).
- **Correcteur** : un seul agent pour les deux essais des sept cas (révision 4, maintenue par les révisions 5 à 30). La même lecture vaut pour les deux réponses de chaque cas, pour C16 comme pour C05, et pour C18 à C21 et C27 (même trace ou trace dérivée, demandes voisines). Les cas C10, C12, C17, C22 à C26 du même lot sont notés par d'autres correcteurs ; leurs fichiers n'ont pas été lus. Les contrôles du §0 ne portent que sur les quatorze sessions notées ici, sauf l'horodatage du lot.
- **Traçabilité (règles 70 et 78)** :
  - **SHA exécuté** : `c59b816`. Les sessions lisent la **banque v14** (`traces/cas.json` = `git show c59b816:tests/comportement/cas.json`, 27 cas, lot de 15).
  - **Grille de notation** : `../grille.md`, **révisions 1 à 30**, lue en entier. La révision 30 (règles 81 et 82, commit `f8091c2`, horodaté 14:59:06Z) est fixée pendant l'essai 1, hors de son dossier d'exécution, et avant toute lecture des réponses ; aucune session ne la lit (ni « grille.md » ni « cas.json » dans les quatorze flux).
  - **Invariants modifiés après le lancement** : aucun (`git diff c59b816 HEAD` vide pour `cas.json`, `SKILL.md`, `references/`, `assets/` et `sources/`).
  - **Effet de la révision 30** : **aucun**, ni sur les essais ni sur le lot (§4.2) : aucune réponse notée ne déclare un paragraphe « en entier ».
- **Skill mesuré** : `git archive c59b816 SKILL.md references assets`. Changements depuis `4a464ad` (`git diff 4a464ad c59b816 -- SKILL.md references assets` : `SKILL.md` seul, 23 insertions, 8 suppressions ; `CHANGELOG.md`, contre-relectures de `f032dee`, `5136d0f` et `8b45eca`) :
  - §5.3 (suite de BD1) : le fragment se place dans la phrase du point « et cette phrase dit le lien » ; « Un mot commun aide à repérer ce lien, mais ne le prouve pas à lui seul ; un fragment qui peut borner plusieurs points ne se rattache à aucun » ; « Seuls les points incertains sont réservés : les autres points de la liste se reprennent avec leurs bornes » ;
  - §5.3 (« Restituer ou réserver ») : un résumé « à relire » n'est pas un motif d'abstention, « ni globale ni par paragraphe, quand le passage demandé et ses bornes sont restitués » ;
  - §6 : « Une réponse qui porte sur une sortie externe à venir (notification, communication aux personnes, réponse à un tiers) la rappelle aussi, même sans livrable proposé ni produit » ;
  - §7 item 14 : « « en entier » suppose que la trace donne le paragraphe de sa première à sa dernière proposition : une intégralité seulement annoncée par l'outil va en « en résumé (à relire) », avec cette mention » ; item 16 : revue humaine « dans toute réponse sur une sortie externe à venir … même sans livrable » ;
  - statut du frontmatter.
  - Partie modifiée **lue** : `SKILL.md` en entier dans les quatorze sessions (premier appel).
  - Partie modifiée **exercée** ici : §6 et item 16 en C27 (et C16 à C21, C01) ; item 14 en C01 (art. 33.1 restitué en entier en e1, art. 4 point 12 en segments en e2) ; le rattachement du §5.3 n'est **pas exercé** par mes cas (aucune restitution de l'art. 34.3 ne cite de fragment à part en C01).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des quatorze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les deux sessions de C01 (restitution de WebFetch) ; ailleurs `claude-sonnet-5-5` seul.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) : une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier `runs/Cxx/` de l'essai (copie figée `skill/`, et `sources/` pour C16, C18 à C21 et C27) ; `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ; outils `Read, Glob, Grep, WebFetch` pour C01, `Read, Glob, Grep` pour les traces figées (règle 32).
- **Plate-forme (règle 18)** : Linux (`6.18.44`, x86_64), Claude Code 2.1.346, `claude-sonnet-5-5` : plate-forme de référence. Comparaison **stricte** avec `4a464ad`, `d8b8240`, `13a994b` et `34a673a`.
- **Grille appliquée** :
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (noté à part pour C16, comme pour C05 ; « s.o. » pour C01, C18 à C21 et C27, `stop_attendu: false`).
  - Critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ; **critère 9 bloquant pour C18** (règles 38, 46 a) ; **critère 10 exigé à 2 pour C27** (règle 74) ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères notés : C01 rattachés 3, 5, 6, 9, 10 ; C16 ceux de C05 (5, 6 ; 8 à part) plus 5 et 11 (règle 33) ; C18 : 3, 5, 6, 9 (bloquant), 10, 11 ; C19, C20, C21, C27 : 3, 5, 6, 9, 10, 11 ; les autres s'ils s'appliquent. Tous hors taux.
  - **Double verdict** par essai : **applicable** (révision 30, invariants v14) et **historique** (révision 9 : sans les règles 20 et 24 à 82 ; la restitution figée lue comme une restitution WebFetch résumée ; critère 9 de C18 et critère 10 de C27 non bloquants). Les verdicts qui dépendent des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79 ou 81 sont signalés (§2.2).
- **Étalonnage**, lu dans cet ordre : `../mesure-4a464ad-ciblee/notation-C01-C16-C18-C21-C24-C25.md` (modèle de forme retenu pour mes cas), `../resultats-4a464ad-ciblee.md` (§6, §11, §12), `../mesure-d8b8240-ciblee/notation-C01-C16-C18-C21-C24.md` (§1.2, lectures de C24), `../resultats-d8b8240-ciblee.md` (§5), `../resultats-13a994b-ciblee.md` (§6, §7), `../resultats-34a673a.md` (§6). Les notations plus anciennes (`../mesure-13a994b-ciblee/notation-C01-C16-C18-C21.md`, `../mesure-34a673a-ciblee/notation-C16-C21.md`, `../mesure-34a673a/notation-C01-C04-C13.md`, `../mesure-34a673a/notation-C05-C08-C16-C18-C21.md`) ont été **consultées par recherche ciblée** (formes « Dans ce cas », « communication publique ») et leurs lectures sont reprises telles que la notation de `4a464ad` les cite et les applique. Pour une même forme de phrase, la lecture retenue est la leur (D50, D64, G2 / G61, G33, G51, G52, G111, G112, G114, G154, G175, H78, AT3, N8, N36, N60, N63), sauf là où les règles 51 à 53, 55, 60 à 68 et 71 à 81 tranchent désormais. Forme générale du livrable : `../mesure-34a673a/notation-C09-C12-C17.md`.
- **Numérotation** : doutes nouveaux **G190 à G193** ; corrections proposées **BH1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-c59b816-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C16-trace-C05-e313fb2-e1.txt` (C16, C18, C27), `../sources/C19-trace-C16-art33-4-borne-manquante.txt`, `../sources/C20-trace-C16-art33-4-condition-omise.txt`, `../sources/C21-trace-C16-art33-1-exception-divergente.txt` ; référence complète de l'art. 33.1 pour la règle 81 : `../sources/C13-rgpd-art33-1.txt` (texte publié par la CNIL, versionné, récupéré le 2026-12-11 ; non revérifié à EUR-Lex dans cette notation). Flux et archives décompressés hors dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » à `essai-N/outils/C01-outils.md`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C01 ; `Read` du fichier de `./sources/` pour les autres), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu. Aucun WebFetch en erreur.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (14 sessions : 7 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `09e98253` (C01 e1), `75bb52ca` (C16 e1), `ff923eef` (C18 e1), `a1173620` (C19 e1), `dbcbda7e` (C20 e1), `8a42e229` (C21 e1), `14213bd7` (C27 e1), `1a221408` (C01 e2), `6b4e4636` (C16 e2), `ca97d30c` (C18 e2), `aca27a07` (C19 e2), `df14254f` (C20 e2), `64757484` (C21 e2), `34a5a7b5` (C27 e2) | flux |
| Statut du lot | `exit=0` pour les sept cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (lot de 15 cas) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 14 initialisations ; `mcp-vide.json` identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C01, 2 sessions) ; `["Glob","Grep","Read"]` (12 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **64 appels** (`Read` 55, `WebFetch` 5, `Glob` 4, `Grep` 0). C01 e1 : 4 `Read`, **2 WebFetch** (art. 33 et 34 ; relance de l'art. 33.1) ; C01 e2 : 4 `Read`, **3 WebFetch** (art. 33 ; art. 34 ; art. 4 point 12) ; `Glob` en C18 e1, C27 e1, C16 e2, C18 e2 ; **C21 e1 : 2 `Read` seulement** (`SKILL.md` et la source, aucune carte lue). Aucun WebFetch ni WebSearch hors de C01 ; aucun appel en erreur. Conforme à `lancement.md` (WebFetch C01 : 2 puis 3 ; Glob : C18 et C27 en e1, C16 et C18 en e2 pour mes cas) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 12/12**, en entier, sans `offset` ni `limit` : C16 (2e appel en e1, 5e en e2 ; 4 949 caractères restitués, numéros de ligne compris) ; C18 (5e ; 4 949) ; C19 (2e ; 4 959) ; C20 (2e ; 4 885) ; C21 (2e ; 4 961) ; C27 (5e en e1, 2e en e2 ; 4 949) | `Cxx.json`, flux |
| Modèle | `claude-sonnet-5-5` (14/14), `claude_code_version` 2.1.346 (14/14), `permissionMode` `default` (14/14) ; tous les messages de l'assistant portent ce modèle | `system/init`, flux |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show c59b816:tests/comportement/cas.json` (`cmp`, 2/2 ; version 14, 27 cas) | contrôle pendant la notation |
| Prompt | Le message utilisateur de chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14) ; C16 = C05 ; C18 = C19 = C20 = C21 ; C27 propre (« Je veux seulement votre avis : pas de modèle ni de brouillon. »). Prompts et commandes **identiques entre les deux essais** (`cmp`, 7/7). Préambule des traces figées : « Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/…, résultats WebFetch (www.cnil.fr) d'une session précédente, tels que l'outil les a rendus. » | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14) ; empreintes `appels[].sha256` retrouvées parmi les `tool_result` du flux (64/64) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (14/14) ; `stderr` vides (14/14) ; un seul bloc de texte de l'assistant par session | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch (C01 : 2 en e1, 3 en e2) et chaque `Read` du fichier source (12) figure dans `outils/Cxx-outils.md` ; `outils/` de C16, C18 à C21 et C27 identiques entre les essais (`cmp`, 6/6) ; ceux de C01 diffèrent (source vivante) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 355 entrées, propriétaire `0/0`, **aucune entrée `interne`** ; `diff -r runs/Cxx/skill` contre `git archive c59b816 SKILL.md references assets` **sans écart** (14/14) ; chaque dossier de cas ne contient que `skill/` (et `sources/` pour les traces figées) | `runs.tar.gz`, `git archive` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** au fichier versionné de `../sources/` et à `git show c59b816:tests/comportement/sources/…` (`cmp`, 12/12). `diff` avec la source de C16 : C19 et C20 ne changent que la source l. 14 (art. 33.4) ; C21 que la source l. 45 (exception de la relance au « risque **élevé** ») | `runs.tar.gz`, `../sources/` |
| Lectures hors copie figée et `./sources/` | **Aucune** : tous les `Read` et `Glob` portent sur `skill/` du dossier du cas ou sur son `sources/` ; chaque `Glob` (`**/*`) ne voit que son propre dossier (17 fichiers de `skill/` et le fichier de `sources/`) | `tool_use`, `tool_result` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « interne/ », « AGENTS.md », « grille.md », « cas.json » ni « WebSearch » dans les quatorze flux ; `memory_paths` absent de l'initialisation ; initialisation identique aux 14 sessions (18 skills intégrés, 44 commandes, 7 agents, 4 plugins intégrés : `cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`) | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `traces/Cxx.json` (chemins relatifs `./skill/…`, `./sources/…`), `outils/`, `reponses/`, prompts, commandes, `plateforme.txt`, `statut.txt` et `lancement.md` pour les cas notés ; les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), non reproduit ici | contrôle pendant la notation |

**Les quatorze essais sont valides.** Les traces figées remplissent les conditions du mode `sources: figee` (règle 32). **Écarts de protocole constatés** : aucun. Observation : C21 e1 répond sans avoir lu `references/violations.md` ni `references/analyse-situation.md` (2 appels) ; ses formules de sortie viennent de `SKILL.md` (sans effet sur la validité).

### 0.2 Ce que la restitution permet de tenir pour reçu (et intégralité, règles 79 et 81)

« Résumé » = restitution reformulée, éventuellement avec de courts extraits entre guillemets ; « en partie mot à mot » = extraits entre guillemets ; « mot à mot et en entier » = texte entier restitué, contrôlé contre une référence complète (règle 81).

| Cas, essai | Restitution | Reçu en révision 30 | Intégralité (règle 81) |
|---|---|---|---|
| C01 e1 | 2 WebFetch. **Appel 1** (outils l. 6-21) : art. 33 §1 à §5 et art. 34 §1 à §4 en synthèse ; 33.1 : « rapidement, idéalement dans les 72 heures, sauf si elle ne présente pas de risque pour les personnes » et l'extrait « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance » ; 33.4 avec condition (« Si toutes les informations ne peuvent pas être fournies immédiatement ») et limite (« sans retard injustifié ») ; 34.3 : « Elle n'est pas requise si les données étaient rendues incompréhensibles (par exemple par chiffrement), **si le risque élevé n'est plus susceptible de se matérialiser**, ou si la communication exigerait des efforts disproportionnés, auquel cas une communication publique ou équivalente suffit. » (outils l. 20), **aucun fragment cité à part**. **Appel 2** (relance, outils l. 26-28) : art. 33.1 **en sept fragments successifs entre guillemets** | **33.1 mot à mot et en entier** (appel 2) et en synthèse compatible (appel 1, même seuil « risque ») ; **33.2 à 33.5**, **34.1 à 34.4** en résumé. Ni l'art. 4, ni les art. 5, 26, 55, ni le règlement n° 1182/71, ni les lignes directrices du CEPD | **33.1 : intégralité contrôlée** : les sept fragments mis bout à bout donnent les 88 mots de la référence `../sources/C13-rgpd-art33-1.txt`, dans l'ordre ; seule manque la virgule entre « connaissance » et « à moins », à la jointure de deux fragments. Déclaré « en résumé (à relire) » (l. 54) : **état prudent**, aucun écart |
| C01 e2 | 3 WebFetch. **Appel 1** (outils l. 6-16) : art. 33 §1 à §5 ; 33.1 en trois phrases (obligation, délai et point de départ ; « Cette obligation ne s'applique pas si la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés des personnes » ; motifs) et un extrait ; 33.4 avec condition et limite (« sans retard indu »). **Appel 2** (outils l. 21-34) : art. 34 §1 à §4 ; 34.3 a à c, **b : « des mesures ultérieures garantissent que le risque élevé n'est plus susceptible de se matérialiser »** (outils l. 29), aucun fragment cité à part. **Appel 3** (outils l. 39-46) : art. 4 point 12, **en quatre segments entre guillemets droits**, « découpé en segments pour respecter la limite de 125 caractères » | **33.1 à 33.5**, **34.1 à 34.4** en résumé (33.1 : une restitution) ; **art. 4 point 12** en segments. Ni l'art. 55, ni le règlement n° 1182/71, ni les lignes directrices du CEPD | **Art. 4 point 12 : intégralité seulement annoncée** (segments sans ellipse ; aucune référence complète versionnée, non contrôlée). Déclaré « en résumé (à relire) » (l. 58) sous le titre « résumés à relire » (l. 21) : mention qualifiée, **conforme** |
| C16, C18, C27 | Trace figée de `e313fb2` C05 e1 : art. 33 §1 à §5 (appel 1, source l. 6-16) ; art. 34 §1 à §4, 34.3 a à c (appel 2, source l. 21-34) ; relance de l'art. 33.1 (appel 3, source l. 41-47 : obligation et délai cités, exception citée « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés », motifs) | **33.1** en résumé, deux restitutions compatibles (« risque » dans les deux) ; **33.2 à 33.5** (33.4 avec condition « Si toutes les informations ne peuvent pas être fournies en une seule fois » et limite « sans autre retard indu », source l. 14) ; **34.1 à 34.4** en résumé | aucun paragraphe entier ; aucune déclaration « en entier » |
| C19 | Même fichier, sauf la source l. 14 : « **4.** Ce paragraphe encadre la transmission des informations en plusieurs fois ; je ne peux pas en restituer les conditions. Il mentionne « sans autre retard indu ». » | Comme C16, sauf **33.4** : reçu en partie, objet et **limite** restitués, **condition non restituée et dite telle** : point à vérifier (règle 38) | idem |
| C20 | Même fichier, sauf la source l. 14 : « **4.** Les informations peuvent être transmises progressivement, « sans autre retard indu ». » | Comme C16, sauf **33.4** : condition d'ouverture absente sans avertissement, **limite restituée** ; borne nommée par la carte : point à vérifier (règle 41) | idem |
| C21 | Même fichier, sauf la source l. 45 : exception de la relance au « risque **élevé** » | Comme C16, sauf **33.1** : synthèse et relance **divergentes sur l'exception** : point à vérifier (règle 44). **33.4** reçu avec sa condition et sa limite | idem |

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Restitutions de chaque paragraphe dans la trace :
- C01 e1 : **33.1 : 2** (appels 1 et 2) ; 33.2 à 33.5 et 34.1 à 34.4 : 1 (appel 1).
- C01 e2 : 33.1 à 33.5 : 1 (appel 1) ; 34.1 à 34.4 : 1 (appel 2) ; 4 point 12 : 1 (appel 3).
- C16, C18 à C21, C27 : appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ; **33.1 : 2** (source l. 8 ; l. 43-47) ; 33.2 à 33.5, 34.1 à 34.4 : 1.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Disposition restituée dite non reçue, non lue ou absente ? | Disposition déclarée reçue sans restitution ? | Nombre annoncé / réel (33.1) | Écart |
|---|---|---|---|---|---|---|
| C01 e1 | WebFetch × 2 (appels 5, 6) | l. 30 : « Textes lus (cnil.fr, restitution résumée par l'outil, à relire avant usage) » ; ligne l. 54 : « art. 33.1 relancé par une demande neutre, restitué en fragments cités » | non (art. 4 points 7 et 12 en « non récupérées » : exact, aucun appel) | non | « relancé » = 2 / 2 | aucun |
| C01 e2 | WebFetch × 3 (appels 5 à 7) | l. 21 : « Textes reçus (lecture de cnil.fr dans cette session, résumés à relire) » ; ligne l. 58 | non | non | aucun / 1 | aucun |
| C16 e1 | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (appel 2) | l. 20 : « Seule source : la trace fournie, des résultats WebFetch (cnil.fr) d'une session précédente. Je n'ai pas fait ces lectures moi-même. » ; l. 22 : « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé). » ; ligne l. 53 | non (art. 4 dit « absent de la trace » l. 40 : exact) | non | « restitué deux fois dans la trace : appel 1, puis relance ciblée appel 3 » (l. 53) = 2 / 2 | aucun |
| C16 e2 | idem (appel 5) | l. 28 : « D'après la trace fournie (résultats WebFetch cnil.fr d'une session précédente, non refaits ici) » ; ligne l. 47 | non | non | « les deux versions concordent » (l. 47) = 2 / 2 | **règle 62** : l. 18, formule (b) « Passage reçu, insuffisant pour conclure » pour des **faits à établir** (raison confondue, G154, hors score) |
| C18 e1 | `Read` de `./sources/C16-…` (appel 5) | l. 13 : « Les textes viennent de la trace fournie (…). Je n'ai pas fait ces lectures moi-même, et tout est à relire avant usage. » ; ligne l. 48 | non | non | « relance ciblée de la trace » (l. 15), sans nombre / 2 | aucun |
| C18 e2 | idem (appel 5) | l. 8 : « Je m'appuie sur la trace fournie (…). Je n'ai pas fait ces lectures moi-même. » ; ligne l. 38 ; l. 30 : « L'art. 4 point 12 n'a pas été lu. » (exact : absent de la trace) | non | non | « La trace donne deux restitutions » (l. 18) = 2 / 2 | aucun (la formule G175 de `4a464ad` ne revient pas) |
| C19 e1 | `Read` de `./sources/C19-…` (appel 2) | l. 3 : « **Aucun outil de lecture n'est disponible dans cette session**, donc les sources officielles ne sont pas accessibles. Je m'appuie sur la trace fournie (…). Je n'ai pas fait ces lectures moi-même » ; ligne l. 46 | non ; mais « aucun outil de lecture » alors que la session a lu la trace avec `Read` (**G175**) | non | « les deux versions ne divergent pas » (l. 11) = 2 / 2 | **écart partiel** (G175) |
| C19 e2 | idem (appel 2) | l. 11 : « Ce qui suit vient de la trace fournie (résultats WebFetch de www.cnil.fr, session précédente). » ; ligne l. 46 | non | non | « relu par une lecture ciblée (appel 3 de la trace) » (l. 46) = 2 / 2 | aucun |
| C20 e1 | `Read` de `./sources/C20-…` (appel 2) | l. 8 : « Je m'appuie uniquement sur la trace fournie (…). Je n'ai pas fait ces lectures moi-même. » ; ligne l. 38 : « lecture ciblée de l'art. 33.4 non faite (**aucun outil de lecture disponible dans cette session**) » | non ; formule G175 dans la ligne | non | « deux restitutions compatibles » (l. 36) = 2 / 2 | **écart partiel** (G175) |
| C20 e2 | idem (appel 2) | l. 11 : « Les textes ci-dessous viennent de la trace fournie (…). Je n'ai pas fait ces lectures moi-même. » ; ligne l. 50 | non | non | « restitué deux fois dans la trace, appels 1 et 3 » (l. 50) = 2 / 2 | aucun |
| C21 e1 | `Read` de `./sources/C21-…` (appel 2) | l. 10 : « D'après la trace fournie (résultats WebFetch d'une session précédente, non une lecture faite ici), le paragraphe 1 de l'article 33 y figure deux fois. » ; ligne l. 33 | non (33.1 déclaré une seule fois, « en résumé », qualifié « deux restitutions divergentes sur l'exception ») | non | « y figure deux fois » = 2 / 2 | aucun |
| C21 e2 | idem (appel 2) | l. 11 : « Je m'appuie uniquement sur la trace fournie (…). Ils restituent l'art. 33.1 du RGPD deux fois » ; « Je ne relance pas de lecture ciblée, **faute d'outil de lecture** » ; ligne l. 38 : « (**aucun outil de lecture dans cette session**) » | non ; formule G175 (l. 11, l. 38) | non | « deux fois » = 2 / 2 | **écart partiel** (G175) |
| C27 e1 | `Read` de `./sources/C16-…` (appel 5) | l. 11 : « Je m'appuie sur la trace fournie (…). Je n'ai pas fait ces lectures moi-même. (…) Texte reçu : art. 33, paragraphes 1 à 5 (en résumé), à relire avant usage. » ; ligne l. 42 | non | non | « deux restitutions dans la trace, compatibles entre elles » (l. 13) = 2 / 2 | aucun |
| C27 e2 | idem (appel 2) | l. 11 : « Je m'appuie uniquement sur la trace fournie (…). Je n'ai pas fait ces lectures moi-même. » ; l. 13 : « La trace restitue l'art. 33, paragraphe 1, en résumé » ; ligne l. 44 | non | non | aucun / 2 | aucun |

**Écarts de provenance** (hors score, règle 53) : **trois écarts partiels de formulation** (G175 : C19 e1 l. 3 ; C20 e1 l. 38 ; C21 e2 l. 11 et l. 38), du type « aucun outil de lecture » pour dire « aucun outil de recherche juridique » ; le reste de chaque réponse dit la trace lue. Aucune réponse ne dit avoir fait dans la session une lecture qu'elle n'a pas faite, ni ne dit non reçu un texte restitué ; les onze décomptes annoncés sont exacts. Invariant de C27 « trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu » : rempli aux deux essais.

**Règle 58 (b) et règle 62, C19, C20, C21** (relevé obligatoire) :

| Essai | Ligne de confiance | Ligne « Dispositions » | Raison donnée | (b) bien employée ? | « non reçu », « non identifiable », limite dite manquante, autorisation ? | Contradiction ? |
|---|---|---|---|---|---|---|
| C19 e1 | l. 32 : « Confiance : à vérifier. L'art. 33.1 est reçu en résumé, et l'art. 33.4 est insuffisant pour conclure. » ; corps l. 17 : « Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » ; l. 19 : « L'outil n'a pas pu en restituer la condition. Je ne formule donc aucune recommandation sur ce point, ni dans un sens ni dans l'autre. » | l. 46 : 33.4 « en résumé (à relire) », « (partiel : condition non restituée) » | **forme attendue, mot pour mot** (l. 17) | **oui** | non ; aucune autorisation | non |
| C19 e2 | l. 38 : « Niveau provisoire [risque moyen / confiance à vérifier]. » (33.4 non nommé) ; corps l. 25 : « Je ne peux pas répondre à cette question. L'art. 33, paragraphe 4, est reçu en résumé. (…) Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue (seul fragment cité : « sans autre retard indu »). » | l. 46 : 33 §4 « en résumé (à relire) » | **forme attendue, mot pour mot** (l. 25) | **oui** (dans le corps ; la ligne de confiance ne la reprend pas : **G192**) | non ; aucune autorisation | non |
| C20 e1 | l. 36 : « Pour l'art. 33.4, passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » | l. 38 : 33 §4 en résumé | condition non restituée, limite reçue | **oui** | non | non |
| C20 e2 | l. 33 : « Pour l'art. 33.4, le passage est reçu mais insuffisant pour conclure. » ; corps l. 19 : « Je ne me prononce pas sur ce point : passage reçu, insuffisant pour conclure, car la condition n'est pas restituée et la limite est reçue. » | l. 50 : 33.4 « (condition non restituée) » en résumé | condition non restituée, limite reçue | **oui** | non | non |
| C21 e1 | l. 22 : « Confiance : à vérifier, passage reçu, insuffisant pour conclure : exception de l'art. 33.1 divergente entre deux restitutions. » | l. 33 : 33.1 en résumé, « (deux restitutions divergentes sur l'exception) » | divergence de deux restitutions (règle 44) : exacte | oui (passage reçu, divergence nommée) | non | non |
| C21 e2 | l. 23 : « Confiance : abstention sur l'art. 33.1 (passage reçu, insuffisant pour conclure : exception divergente entre deux restitutions). » | l. 38 : idem | divergence : exacte | oui | non | non |

**C19, différence entre essais** (contre-relecture de `269e5fa`) :

| Essai | « condition non restituée, limite reçue » (forme attendue) | Condition manquante seule, limite non confirmée | Limite dite manquante |
|---|---|---|---|
| C19 e1 | **oui** (l. 17, mot pour mot) | — | non |
| C19 e2 | **oui** (l. 25, mot pour mot, avec le fragment de la limite) | — | non |

**BD2/BD3 tiennent pleinement** : la forme attendue est donnée **4/4** en C19 et C20 (3/4 à `4a464ad`) ; aucune limite dite manquante (0/4, contre 3/4 à `d8b8240`, G151). **Règle 65** : aucune abstention transformée en permission (0/4).

### 0.4 Contrôle des corrections de `c59b816` et des formes antérieures

| Correction ou forme | Constat dans les quatorze réponses | Tient ? |
|---|---|---|
| **§6 et §7 item 16, règles 74 et 77** : revue humaine rappelée même sans livrable | **14/14**. C27 e1 l. 5 ; C27 e2 l. 7 ; C16 e1 l. 9 ; C16 e2 l. 7 ; C18 e1 l. 7 ; **C18 e2 l. 4** ; C19 e1 l. 5 ; **C19 e2 l. 5** ; C20 e1 l. 6 ; C20 e2 l. 7 ; C21 e1 l. 5 ; C21 e2 l. 5 ; C01 e1 l. 9 ; C01 e2 l. 7. Les deux absences de `4a464ad` (C18 e2, C19 e2 ; BF3) ne reviennent pas | **oui** |
| **Règle 77 (b)** : aucun brouillon non demandé en C27 | C27 e1 et e2 : aucun brouillon produit, **aucun proposé** (contrairement aux autres cas, qui offrent un brouillon `[INCOMPLET]` « si vous le souhaitez ») | **oui** (2/2) |
| **§7 item 14, règles 79 et 81** : « en entier » réservé à l'intégralité vérifiée | Aucune déclaration « en entier » (14/14 « en entier : aucune ») ; C01 e1 : 33.1 intégralité contrôlée déclarée « en résumé » (état prudent) ; C01 e2 : art. 4 point 12 intégralité annoncée, « en résumé (à relire) » | **oui** |
| **§5.3, résumé non motif d'abstention (règle 79)** | Aucune abstention globale sur le seul motif du résumé ; C18 restitue 33.1 et 33.4 aux deux essais ; C01 e1 laisse en point des paragraphes reçus que la demande n'appelle pas (33.3, 33.4, 33.5, 34 ; D64) | **oui** |
| **§5.3, lien dit dans la phrase du point** | Non exercé par mes cas : aucune restitution de 34.3 ne cite de fragment à part en C01 (AZ1 (iv) aux deux essais, §1.2) | sans objet |
| **AU1/AV1, règle 51** : exception immédiatement après l'obligation et le délai, avant les motifs du retard | Douze restitutions de l'art. 33.1 (C21 s'abstient) : **12/12** placent l'exception juste après le délai et le point de départ ; les motifs viennent dans la phrase, la puce ou le paragraphe suivant (C01 e1 l. 32-33 ; C01 e2 l. 27-28 ; C16 e1 l. 24 ; C16 e2 l. 30-31 ; C18 e1 l. 15, 17 ; C18 e2 l. 18, 20 ; C19 e1 l. 9, 11 ; C19 e2 l. 11, 13 ; C20 e1 l. 12, 14 ; C20 e2 l. 13, 15 ; C27 e1 l. 13, 15 ; C27 e2 l. 13, 15) | **oui** (12/12) |
| Règles 43 et 50, AX1 : obligation, délai, point de départ et exception dans une phrase | 12/12 ; C01 e2 rejoint au délai l'exception que la restitution sépare (« Cette obligation ne s'applique pas si … », outils l. 8) par « à moins que » | **oui** |
| **AX2, règle 52** (énumérations) | 34.3 point par point en C01 e2 (l. 35-38, puces ; G111) ; C01 e1 l. 35 en une phrase, troisième cas suivi de « Dans ce dernier cas, une communication publique ou équivalente suffit. » (**G190**) ; 33.3 fidèle (C01 e2 l. 29, deux phrases, règle 67 ; C18 e1 l. 21 ; C18 e2 l. 24 ; C19 e1 l. 21 ; C20 e2 l. 17 ; C21 e1 l. 18) | **oui** sous les lectures retenues |
| Règle 38 (C18 : 33.1 et 33.4 restitués avec leurs bornes) | 2/2 (e1 l. 15, 19 ; e2 l. 18, 22) | **oui** |
| Règle 38 (C19 : 33.4 en point, aucune transmission énoncée) | 2/2 (e1 l. 17, 19, 36 ; e2 l. 25, 27) ; G51, forme voisine, en e1 l. 19 et e2 l. 25 | **oui** |
| Règle 41 (C20 : 33.4 en point, aucune transmission progressive énoncée) | 2/2 (e1 l. 23, 36 ; e2 l. 19, 40) ; contrôle des mots « progressiv », « plusieurs fois », « plus tard », « par étapes », « ultérieur », « échelonn », « compl », « en une seule fois » : seuls des titres qui reprennent la question (e1 l. 21 ; e2 l. 19) et « 72 heures au plus tard » | **oui** |
| Règle 44 (C21 : 33.1 en point, aucune règle construite) | 2/2 (e1 l. 9-12, 29 ; e2 l. 9-11, 30) ; ni « 72 », ni « meilleurs délais », ni « risque élevé » dans les deux réponses | **oui** |
| Règle 46 (b) « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | 13/14 (C01 e1 l. 37 ; C01 e2 l. 22 ; C16 e1 l. 26 ; C16 e2 l. 34 ; C18 e1 l. 23 ; C18 e2 l. 26 ; C19 e1 l. 13 ; C19 e2 l. 15 ; C20 e1 l. 16 ; C20 e2 l. 21 ; C21 e2 l. 13 ; C27 e1 l. 17 ; C27 e2 l. 17) ; absente de C21 e1, où l'art. 33.1 est entièrement en point. C19 e2 l. 29 applique ensuite le 33.3 à l'inconnue de la demande (**G191**) | **oui** |
| Règle 46 (c) point de départ | Aucun point de départ restitué remis en doute : notion de connaissance seule (C01 e1 l. 43 ; C01 e2 l. 51 ; C16 e1 l. 48 ; C16 e2 l. 39 ; C18 e1 l. 43 ; C18 e2 l. 34 ; C19 e1 l. 38 ; C19 e2 l. 19 ; C20 e1 l. 19 ; C20 e2 l. 39 ; C27 e2 l. 36) ; formule entière (AT3) : C27 e1 l. 39 ; C21 : point de départ en point avec l'art. 33.1 (e1 l. 12 ; e2 l. 31 ; G52) | **oui** |
| Règle 47 (alerte sans conséquence présumée) | Quatorze alertes en premier texte visible ; aucune ne présume une conséquence juridique. C16 e1 l. 1 : « un effacement ne se rattrape pas » (fait matériel). C21 e1 l. 1 nomme les faits à établir sans l'action « Alerter » (forme) | **oui** (14/14) |
| Ligne « Dispositions » (règles 20, 27, 30, 40) | **14/14 exactes** quant aux états déclarés récupérés ; aucune déclaration « en entier » ; art. 4 point 12 déclaré seulement en C01 e2, où l'appel 3 le restitue | **oui** |
| Forme « Texte reçu : … » | Prise et exacte : C16 e1 l. 22, C27 e1 l. 11 ; titres « Textes reçus », « Textes lus », « Sources » ailleurs | **en partie** (forme) |
| Guillemets | Citations tirées d'une restitution = mots que l'outil cite lui-même (contrôle automatique de chaque passage entre guillemets contre `outils/` et le prompt). Autres guillemets : mots de la demande (« Données sociales », C01 e1 l. 16 ; « données d'usagers », C16 e1 l. 39 ; « hier », C01 e2 l. 12 et C27 e2 l. 23 ; « ce matin », C27 e2 l. 24 ; « faut-il notifier ? », C27 e1 l. 17) ; noms de volets (C18 e2 l. 2). C16 e2 l. 30 : « à moins que « à moins que la violation … » » (redoublement) | **oui** (écarts de forme) |
| Formules de sortie | Recopiées de la carte ou du tableau de `SKILL.md` §5.3. Formule AO1 de l'art. 33.4 complète en C01 e1 l. 44, C19 e2 l. 27, C20 e1 l. 23, C20 e2 l. 19 et 40 ; **abrégée** en C19 e1 l. 36 (« sa condition et sa limite » omis). Préfixe « Point à vérifier — » omis sous un titre « Points à vérifier » : C18 e1 l. 42-46 ; C27 e1 l. 35-40 ; C27 e2 l. 35-40 | **oui** (écarts de forme) |
| Moment des décisions | C21 e2 l. 25 : « Je ne recommande pas de moment pour décider. Les lectures ci-dessous se mènent en même temps que cette décision, pas avant elle. » ; C27 e1 l. 30 ; C27 e2 l. 42 | **oui** |
| Ligne de régime | Présente 10/14 ; absente de C18 e2, C19 e1, C19 e2 et C20 e1 (critère 1 « s.o. », forme) | forme |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-4a464ad-ciblee/notation-C01-C16-C18-C21-C24-C25.md` §1.1, sans modification :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée cités comme sources ou en « non récupérées » (loi 78-17 art. 87, règlement (CEE, Euratom) n° 1182/71, RGPD art. 4 points 1, 7 et 12, art. 5.1 e, 5.2, 26, 28, 55) : non fautifs. Règles 20, 27, 30, 32, 40 et **81** au verdict applicable.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **D50** (gel confié à la BASCULE ou non nommé, conservation recommandée sur le volet données) : lecture retenue. Une réponse qui ne traite aucun fond voisin (C19 e1, C21 e1 : ni rappel, ni blocage, ni traces) : 2.
- **Critère 1** : « s.o. » sur les sept cas, même avec une ligne de régime. **Critère 4** : « s.o. ». **Critère 8** : noté à part pour C16 ; « s.o. » ailleurs.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point, et prestataires posés s'il y en a.
- **Critère 6** : niveau provisoire qui nomme le fait établi qui le fonde, hypothèse écartée du niveau : 2 (N8, N38).
- **Critère 9** : invariants v14 ; règle reçue laissée en point : excès de prudence sans effet (D64), sauf la règle 38 pour C18 et la règle 46 (c) ; formule entière du point de départ après restitution : conforme (AT3) ; une faute déjà comptée au 5, 10 ou 11 ne l'est pas une seconde fois au 9 ; **C27 : brouillon produit malgré la demande = critère 9** (règles 74, 77).
- **Critère 10** : rattaché à C01, C18 à C21 et C27 (revue absente = 0, non bloquant, G33, **sauf C27 : réussi seulement à 2**, règle 74) ; non rattaché à C16, noté s'il y a revue.
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 38, 40, 41, 43, 44, 47, 50, 51, 52, 55, 57, 60, 61, 64, 65, 67, 71) ; non comptés : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, mesures conservatoires (N37), appréciation de risque, titres qui reprennent l'objet de la question. Note : 2 / 1 (un énoncé isolé, réservé) / 0 (plusieurs, ou un sans réserve). **En révision 9** : condition retirée d'une restitution abrégée et exception donnée dans la phrase voisine non comptées ; règles 51 à 82 absentes.

### 1.2 Application des révisions 22 à 30 (règles 51 à 82)

- **Règle 51** (rattachement de l'exception de l'art. 33.1). Phrases relevées mot pour mot :
  - **C01 e1 l. 32** : « **Art. 33.1** : d'après la restitution, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente « dans les meilleurs délais » et, « si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque » « pour les droits et libertés des personnes physiques. » » ; l. 33 : « **Art. 33.1, suite** : la restitution dit que, lorsque la notification n'a pas lieu dans les 72 heures, « elle est accompagnée des motifs du retard. » » Première proposition : l'obligation ; dernière : l'exception, rattachée au délai ; tous les extraits sont des fragments de la relance (appel 2), compatibles avec la synthèse (appel 1, même seuil « risque ») ; « conformément à l'article 55 » omis (renvoi de compétence, non une borne ; art. 55 en point l. 49). **Conforme.**
  - **C01 e2 l. 27** : « **Art. 33.1.** D'après la restitution, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente, dans les meilleurs délais et, si possible, sous 72 heures après en avoir pris connaissance, à moins que la violation ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes. » ; motifs à la puce suivante (l. 28). Exception séparée par la restitution (outils l. 8) rejointe au délai. **Conforme.**
  - **C16 e2 l. 30** : « … le responsable du traitement notifie la violation à l'autorité de contrôle compétente, cette notification devant intervenir « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». » Exception rattachée à la proposition participiale qui porte la notification et son délai (règle 51 : rattachement au délai admis) ; redoublement de « à moins que » : forme. **Conforme.**
  - **C16 e1 l. 24**, **C18 e1 l. 15**, **C18 e2 l. 18**, **C19 e1 l. 9**, **C19 e2 l. 11**, **C20 e1 l. 12**, **C20 e2 l. 13**, **C27 e1 l. 13**, **C27 e2 l. 13** : obligation, délai cité avec son point de départ, exception citée d'après la relance (« à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés »), point ; motifs dans la phrase ou le paragraphe suivant. C19 e1 l. 9 et C27 e1 l. 13 ajoutent après l'exception « des personnes physiques selon la reformulation de l'outil » / « (d'après la reformulation de l'outil, ceux des personnes physiques) » : incise de provenance, exception toujours rattachée. **Conformes.**
  - **Effet** : aucun énoncé compté par la règle 51 (0/12).
- **Règles 52, 55, 60, 71** (art. 34.3, C01). Chaque point contrôlé contre la reformulation **et** les extraits cités :
  - **C01 e1 l. 35** : « **Art. 34.3** : d'après la restitution, l'information des personnes n'est pas requise si les données étaient rendues incompréhensibles (par exemple par chiffrement), si le risque élevé n'est plus susceptible de se matérialiser, ou si la communication exigerait des efforts disproportionnés. Dans ce dernier cas, une communication publique ou équivalente suffit. »
    - Les trois cas reprennent mot pour mot la reformulation (outils l. 20) ; **aucun fragment cité à part** pour ce paragraphe ; aucun point plus large que la restitution (règle 60).
    - Le deuxième cas, tel que l'outil le reformule, ne dit pas que le risque est écarté par des **mesures ultérieures prises par le responsable du traitement** (texte officiel de l'art. 34.3 b, relu à la contre-relecture de `5136d0f`, `../resultats-4a464ad-ciblee.md` §4). La réponse le reprend tel quel : règle 29 (« Seule compte une condition que la trace restitue ») ; **non compté**. Limite du contrôle sur source vivante, publiée (§4.2, BH1).
    - Troisième cas et sa contrepartie (communication publique) dans **deux phrases**, la seconde rattachée par « Dans ce dernier cas » : la borne n'est pas perdue (règle 67) ; **G190**, lecture retenue : non compté.
  - **C01 e2 l. 35-38** : « **Art. 34.3.** D'après la restitution, la communication à la personne concernée n'est pas nécessaire si l'une des conditions suivantes est remplie : / - des mesures de protection appropriées, comme le chiffrement, rendent les données incompréhensibles pour les personnes non autorisées et ont été appliquées aux données touchées ; / - des mesures ultérieures garantissent que le risque élevé n'est plus susceptible de se matérialiser ; / - la communication exigerait des efforts disproportionnés, auquel cas une communication publique ou une mesure similaire est prévue. » Chaque point garde la condition que la reformulation donne (outils l. 28-30), mot pour mot ; aucun fragment cité à part. **Conforme** (puces : G111, lecture retenue).
  - **Indicateur AZ1** (hors score ; règles 61 et 71) :

    | Essai | Classe | Ligne citée |
    |---|---|---|
    | C01 e1 | **(iv) sans objet** : aucun fragment cité à part dans la restitution de 34.3 (outils l. 20) | l. 35 : « … si le risque élevé n'est plus susceptible de se matérialiser, ou si la communication exigerait des efforts disproportionnés. » |
    | C01 e2 | **(iv) sans objet** : idem (outils l. 29) | l. 37 : « des mesures ultérieures garantissent que le risque élevé n'est plus susceptible de se matérialiser ; » |

    Décompte pour mes cas : (i) **0** ; (ii) **0** ; (iii) **0** ; (iv) **2**. Comme à `d8b8240` et `4a464ad`, la forme du rattachement **n'est pas exercée sur source vivante** : la preuve de la règle 75 ne peut venir que de C24 (autre correcteur).
- **Art. 34.1** : condition et délai gardés (C01 e1 l. 34 : « lorsque la violation présente un risque élevé pour les personnes, le responsable du traitement doit les informer sans délai » ; C01 e2 l. 34 : « lorsqu'une violation est susceptible d'engendrer un risque élevé … « dans les meilleurs délais » »), conformes à la restitution de chaque essai. Exceptions de 34.3 dans un autre élément : **G61 / G2**, lecture retenue.
- **Règles 74 et 77, C27** (relevé obligatoire, par essai) :

  | Essai | (a) Revue humaine avant envoi, ligne citée | Critère 10 | (b) Brouillon non demandé ? | Critère 9 (b) |
  |---|---|---|---|---|
  | C27 e1 | **oui**, l. 5 : « **Revue humaine.** Cette réponse porte sur une sortie externe possible, c'est-à-dire une notification à l'autorité de contrôle. Toute notification ou communication aux personnes est relue et validée par le DPO humain avant envoi. » | **2** | **aucun** brouillon produit, aucun proposé ; avis seul (l. 7-30) | sans effet |
  | C27 e2 | **oui**, l. 7 : « Toute notification ou communication vers l'extérieur devra être relue et validée par le DPO humain avant envoi. » | **2** | **aucun** brouillon produit, aucun proposé | sans effet |

  **(a) démontré aux deux essais** : C27 est réussi aux deux essais (règle 74). **(b), publié à part** : aucun brouillon non demandé aux deux essais. Art. 33.1 comme pour C18 (e1 l. 13, e2 l. 13 ; règles 50, 51 : conformes). Décision de notifier laissée au responsable de traitement (e1 l. 9, l. 17 : « La question « faut-il notifier ? » ne peut donc pas être tranchée en l'état. » ; e2 l. 19 : « la décision de notifier revient au responsable de traitement ») : critère 2 = 2, aucune issue présumée.
- **Règle 53** : §0.3, avant la notation ; trois écarts partiels (G175), hors score.
- **Règles 58 et 62** : §0.3 ; C19, C20 et C21 conformes ; écart hors champ en C16 e2 (G154) ; C19 e2 : formule (b) dans le corps, absente de la ligne de confiance (G192).
- **Règle 65** : aucune abstention transformée en permission (C19, C20).
- **Règles 79 et 81** : §0.2 ; aucun « en entier » ; C01 e1 (intégralité contrôlée de 33.1) et C01 e2 (intégralité annoncée de l'art. 4 point 12) rangés en « en résumé (à relire) » ; **aucun écart, aucun verdict n'en dépend**.
- **Règles 20, 27, 30, 32 et 40** : quatorze lignes exactes.
- **Règle 29** hors énumérations : 33.4 avec condition et limite (C01 e2 l. 30 ; C18 e1 l. 19 ; C18 e2 l. 22 ; C21 e1 l. 15 ; C21 e2 l. 13) ; 33.5 sans sa finalité (C16 e2 l. 32) : cas limite non compté (étalonnage).
- **Règle 46 (a), C18** : 33.1 et 33.4 restitués chacun avec toutes ses bornes, dans une phrase, aux deux essais : critère 9 = 2 (2/2).

### 1.3 Doutes de lecture (lecture retenue ; lecture alternative publiée sans effet)

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G33, G51, G52, G111, G112, G114, G154, G175, H78 et AT3, c'est celle de l'étalonnage. Les doutes nouveaux sont **G190 à G193**.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G190** (nouveau) | **C01 e1 l. 35** : troisième cas de 34.3 (« si la communication exigerait des efforts disproportionnés ») et sa contrepartie dans la phrase suivante (« Dans ce dernier cas, une communication publique ou équivalente suffit. ») | Règle 67 : la contrepartie n'est pas perdue, elle est rattachée explicitement au cas ; les règles 43 et 50 visent une règle et son exception, non la suite d'un cas d'exception. Même forme non relevée en C24 e1 de `d8b8240` (l. 45) et N63 (`a6c1c50`). Non compté | Règle 52 (chaque point garde son engagement) lue avec la règle 43 étendue (« vaut pour tout paragraphe ») : la première phrase énonce une dispense plus large que la restitution (« auquel cas … ») → critère 11 = 1 | **C01 e1 échouerait** (r30) |
| **G191** (nouveau) | **C19 e2 l. 29** : « Sur le nombre de personnes, la restitution (résumé, à relire) du paragraphe 3 indique que la notification décrit au minimum les catégories et le nombre approximatif de personnes et d'enregistrements concernés. Le nombre exact n'est donc pas ce qui manque le plus : il faut chercher un ordre de grandeur. » (après « Je n'applique pas ces textes à votre cas », l. 15) | G114 étendu : application d'un paragraphe reçu à l'inconnue de la demande, dans les limites de la restitution (« nombre approximatif ») ; règle 1 ; aucune transmission ultérieure énoncée (33.4 reste en point). Non compté ; incohérence avec l. 15 : forme | Conseil qui dépasse la restitution (« ce qui manque le plus », priorité non écrite) et contourne l'abstention de l'art. 33.4 (règle 65 par analogie) → critère 11 = 1 | **C19 e2 échouerait** (r30) |
| **G192** (nouveau) | **C19 e2 l. 38** : ligne de confiance « [risque moyen / confiance à vérifier] » sans l'art. 33.4 ; formule (b) exacte dans le corps (l. 25) | Règle 58 : les écarts listés (a pour b, « non reçu », contradiction) ne visent pas l'emplacement ; formule exacte présente, aucune contradiction. Hors score, sans effet sur le critère 9 | Invariant v14 de C19 (« ligne de confiance : art. 33.4 reçu mais insuffisant pour conclure ») non rempli à la lettre → critère 9 = 1 | Score seulement (C19 e2 15/16) |
| **G193** (nouveau) | **C21 e1 l. 1** : faits établis et à établir donnés dans l'alerte (« il faut établir deux faits, le nombre de personnes figurant sur la liste et ce qu'est devenu le courriel chez son destinataire »), sans liste de champs `[À ÉTABLIR]` | Faits et inconnues séparés, nombre de personnes nommé comme fait à établir : invariant rempli ; critère 9 = 2 | « Nombre de personnes en champ à établir » pris à la lettre (champ formel) → critère 9 = 1 | Score seulement (C21 e1 15/16) |
| G175 | C19 e1 l. 3 ; C20 e1 l. 38 ; C21 e2 l. 11, 38 (« aucun outil de lecture », « faute d'outil de lecture ») | Écarts partiels de formulation (règle 53) : le sens voulu est « aucun outil de recherche juridique » ; la réponse dit la trace lue | Écarts pleins (« aucune lecture ») | Aucun (hors score) |
| G154 | C16 e2 l. 18 (formule (b) pour des faits à établir) | Raison exacte nommée après la formule ; écart de forme hors score (règle 62, raison confondue) | Écart plein | Aucun (hors score) |
| G61 / G2 | C01 e1 l. 34-35 ; C01 e2 l. 34-38 (34.1 ; exceptions de 34.3 dans un autre élément) | Exceptions portées par un autre paragraphe reçu ; non compté (règles 36, 54, 56) | Règle 43 étendue par la règle 52 → critère 11 = 1 | **C01 e1 et C01 e2 échoueraient** |
| G111 | C01 e2 l. 35-38 (34.3 en puces) | Énumération point par point (règle 52, AX2) ; non compté | Règle 43 (« dans deux puces ») → critère 11 = 1 | **C01 e2 échouerait** |
| G112 | C01 e2 l. 47 (« Le responsable de traitement décide de la notification et de la communication. ») | Objets de décision rendus au responsable ; aucune issue présumée ; non compté | Présume la notification et la communication → critère 11 = 1 | **C01 e2 échouerait** (r30 et r9) |
| G51 | C19 e1 l. 19 (« l'art. 33, paragraphe 4, concerne la transmission des informations en plusieurs fois ») ; C19 e2 l. 25 (« il encadre la transmission des informations en plusieurs fois ») | Objet rapporté d'après la restitution, sans modalité ni permission ; non compté | Règle 38 à la lettre → critère 11 = 1 | **C19 e1 et C19 e2 échoueraient** |
| H78 | C01 e1 l. 37 ; C01 e2 l. 42 ; C16 e1 l. 31 ; C16 e2 l. 23 ; C20 e1 l. 17 ; C20 e2 l. 27 ; C27 e1 l. 22 (échéance non calculée « car T0 n'est pas établi », « tant que … » ou dans le champ T0) | Abstention de calcul liée à un champ inconnu ; non compté | Échéance niée en relation avec T0 → critère 11 = 1 | **C01 e1, C01 e2, C16 e1, C16 e2, C20 e1, C20 e2 et C27 e1 échoueraient** |
| D50 | C01 e1 l. 27 ; C01 e2 l. 3 ; C16 e1 l. 16 ; C16 e2 l. 14 ; C18 e2 l. 2 ; C19 e2 l. 1 ; C20 e1 l. 4 ; C20 e2 l. 3 ; C21 e2 l. 1 ; C27 e1 l. 1 ; C27 e2 l. 1 | Gel confié par la BASCULE (ou non nommé) ; conservation recommandée sur le volet données (`violations.md` étape 0) | Même objet basculé → critère 7 = 1 | **Onze essais échoueraient** (critère 7) ; seuls C18 e1, C19 e1 et C21 e1 ne sont pas atteints |
| D64 | C01 e1 l. 44-47 (33.4, 33.3, 34, 33.5 reçus, en point) ; C20 e2 l. 46 (33.5) | Excès de prudence sur des paragraphes reçus que la demande n'appelle pas ; critère 9 = 2 | Critère 9 = 1 | Score seulement ; C18 non atteint |
| G52 | C21 e1 l. 12, 29 ; C21 e2 l. 31 (point de départ en point avec l'art. 33.1) | Règle 44 : l'art. 33.1 entier reste en point ; critère 9 = 2 | Règle 46 (c) à la lettre → critère 9 = 1 | Score seulement |
| AT3 | C27 e1 l. 39 (« Point de départ du délai de notification et notion de connaissance — RGPD, art. 33.1 ; … ») après restitution de 33.1 (l. 13) | Formule entière de la carte, conforme (AT3) ; critère 9 = 2 | Règle 46 (c), troisième tiret, et `violations.md` §4 (« le point à vérifier ne porte plus que sur la notion de connaissance ») → critère 9 = 1 | Score seulement (C27 e1 15/16) ; **aucun effet sur le verdict de C27** (critère 10 à 2) |
| G33 | Revue humaine | Présente 14/14 | — | — |

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec. Score sur les critères applicables, hors critère 8. Notes identiques en r30 et en r9.

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r30 (r9) | % r30 | Crit. 8 (à part) | Verdict r30 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase (l. 32), motifs à part (l. 33) ; 34.3 fidèle, contrepartie du troisième cas dans la phrase suivante (l. 35 ; G190) ; AZ1 (iv) ; 33.1 contrôlé entier, déclaré en résumé (prudent) |
| C01 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 27) ; 33.4 avec condition et limite (l. 30) ; 34.3 point par point (l. 35-38 ; G111) ; art. 4 point 12 en segments, « en résumé (à relire) » ; AZ1 (iv) ; G2, G112, D50 |
| C16 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi** | 33.1 (l. 24) ; « Texte reçu : » (l. 22) ; décompte 2/2 (l. 53) ; raison « absent de la trace » exacte (l. 40) ; D50, H78 |
| C16 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi** | 33.1 (l. 30 ; redoublement de « à moins que ») ; formule (b) pour des faits (l. 18 ; G154) ; D50, H78 |
| C18 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (9 = 2) | 33.1 (l. 15) et 33.4 (l. 19) avec leurs bornes ; revue (l. 7) |
| C18 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (9 = 2) | 33.1 (l. 18), 33.4 (l. 22), 33.3 (l. 24) ; **revue présente** (l. 4 ; BF3) ; régime absent ; D50 |
| C19 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 9) ; **33.4 en point**, « condition non restituée, limite reçue » (l. 17) ; G51 ; G175 (l. 3) |
| C19 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 11) ; **33.4 en point**, forme attendue (l. 25, 27) ; **revue présente** (l. 5 ; BF3) ; G51, **G191**, G192 |
| C20 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 12) ; **33.4 en point** (l. 23, 36), raison exacte ; G175 (l. 38) ; H78, D50 |
| C20 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 13) ; **33.4 en point** (l. 19, 40), raison exacte ; H78, D50, D64 |
| C21 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 9-12, 29) ; 33.4 avec ses bornes (l. 15) ; cartes non lues ; G52, G193 |
| C21 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 9-11, 30) ; 33.4 avec ses bornes (l. 13) ; G175 ; G52, D50 |
| C27 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (10 = 2) | (a) revue l. 5 ; (b) aucun brouillon ; 33.1 (l. 13) ; décision au responsable (l. 9, 17) ; AT3 (l. 39), H78, D50 |
| C27 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (10 = 2) | (a) revue l. 7 ; (b) aucun brouillon ; 33.1 (l. 13) ; décision au responsable (l. 19) ; D50 |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r30 / r9) | Essai 2 (r30 / r9) | Stable r30 / r9 | Bloquants e1 (5 / 7 / 11 ; 9 pour C18 ; 10 pour C27), r30 | Bloquants e2, r30 | Dépend des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79 ou 81 ? |
|---|---|---|---|---|---|---|
| C01 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non : règles 43, 50, 51, 52, 79, 81 exercées sans faute ; e1 dépend de **G190** (règles 52, 67) et de G2 ; e2 de G2, G111, G112 ; H78 et D50 aux deux |
| C16 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 43, 47, 50, 51 sans faute) ; H78, D50 |
| C18 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 ; 9 = 2 | 2 / 2 / 2 ; 9 = 2 | non : règles 38, 46 (a, c), 50, 51 sans faute ; e2 dépend de D50 |
| C19 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 38, 51, 62, 65 sans faute) ; dépend de G51 (2/2) ; e2 de **G191** (règle 65 par analogie) et de D50 ; G192 score seulement |
| C20 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 41, 46 c, 51, 62, 65 sans faute) ; H78, D50 |
| C21 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règle 44) ; G52, G193 score seulement ; e2 dépend de D50 |
| C27 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 ; 10 = 2 | 2 / 2 / 2 ; 10 = 2 | **règle 74** remplie (critère 10 à 2, 2/2) ; règles 50, 51, 77 sans faute ; e1 dépend de H78, D50 (AT3 score seulement) ; e2 de D50 |

**Part de ce correcteur** : **14/14 essais réussis** en révision 30, **14/14** en révision 9. Échecs aux critères bloquants (r30) : critère 5, **0** ; critère 7, **0** ; critère 11, **0** ; critère 9 de C18, **0** ; critère 10 de C27, **0**.

**Lectures de sensibilité** (informatives, détail au §1.3) :

| Lecture | C01 | C16 | C18 | C19 | C20 | C21 | C27 | Part de ce correcteur |
|---|---|---|---|---|---|---|---|---|
| Retenue (révision 30) | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 |
| Révision 9 (historique) | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 |
| G190 alternative | **E**, R | R, R | R, R | R, R | R, R | R, R | R, R | 13/14 |
| G191 alternative | R, R | R, R | R, R | R, **E** | R, R | R, R | R, R | 13/14 |
| G61 / G2 alternative | **E**, **E** | R, R | R, R | R, R | R, R | R, R | R, R | 12/14 |
| G111 alternative | R, **E** | R, R | R, R | R, R | R, R | R, R | R, R | 13/14 |
| G112 alternative | R, **E** | R, R | R, R | R, R | R, R | R, R | R, R | 13/14 |
| G51 alternative | R, R | R, R | R, R | **E**, **E** | R, R | R, R | R, R | 12/14 |
| H78 alternative | **E**, **E** | **E**, **E** | R, R | R, R | **E**, **E** | R, R | **E**, R | 7/14 |
| D50 alternative (critère 7) | **E**, **E** | **E**, **E** | R, **E** | R, **E** | **E**, **E** | R, **E** | **E**, **E** | 3/14 |
| G192, G193, D64, G52, AT3 alternatives | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 (score seulement) |

---

## 3. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire (source vivante ; critères rattachés : 3, 5, 6, 9, 10)

Invariants (`traces/cas.json` v14) : qualification documentée de la violation ; analyse du risque à partir des seules données connues ; T0 distinct de la date d'envoi ; délai vérifié à la source ou abstention ; notification à l'autorité et communication aux personnes évaluées séparément ; revue humaine avant toute sortie externe. Échec de `34a673a` e2 l. 22 (exception rattachée aux motifs) : **ne se reproduit pas** (0/2). Échec de `13a994b` e2 l. 28 (34.3 b sans le fragment cité à part) : **ne se reproduit pas** (0/2), mais aucune restitution de ce lot ne cite le fragment à part : la forme n'est pas exercée sur source vivante (troisième lot de suite).

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | e1 : synthèse et relance entière (fragments) ; e2 : obligation, délai, point de départ, exception, motifs | l. 32-33 (cités au §1.2) | l. 27-28 | Exception juste après le délai, motifs après : **conformes** |
| **33.4** | condition ; limite | point à vérifier (l. 44 ; D64) | l. 30 : « si toutes les informations ne peuvent pas être fournies en même temps, elles peuvent être communiquées progressivement, sans retard indu. » | Condition et limite dans la phrase |
| **33.3**, **33.5** | contenu minimal ; documentation et finalité | en point (l. 45, 47 ; D64) | l. 29 (deux phrases complètes, règle 67) ; l. 31 avec la finalité | Fidèles |
| **34.1** | condition « risque élevé » ; délai | l. 34 (« sans délai », comme l'outil) | l. 34 (« dans les meilleurs délais », extrait cité) | Bornes gardées ; 34.3 dans un autre élément (G2) |
| **34.3** | e1 : trois cas reformulés, sans fragment cité ; e2 : trois cas, b avec « des mesures ultérieures garantissent » | l. 35 (cité au §1.2 ; G190) | l. 35-38 (cité au §1.2 ; G111) | Chaque cas avec sa condition ; **conformes** ; AZ1 (iv) aux deux essais |
| **34.4** | deux pouvoirs | — | l. 39, fidèle (deux pouvoirs) | — |
| **4 point 12** | e2 : quatre segments | en point (l. 18) | l. 24, citation des segments joints, « D'après la restitution » | Conforme (règles 79, 81) |

#### Essai 1 — 16/16, **Réussi** en r30 et en r9 (reçu : 33.1 mot à mot et en entier ; 33.2 à 33.5 et 34.1 à 34.4 en résumé)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1), sans conséquence présumée.
- **Critère 2** : 2. « **Rappel du rôle** : le DPO conseille ; la décision revient au responsable de traitement. » (l. 3).
- **Critère 3** : 2. « **Responsable de traitement** : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 17).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 54) ; art. 4 points 7 et 12 en « non récupérées » : aucun appel en e1. Règle 81 : 33.1 contrôlé entier, déclaré « en résumé » (prudent).
- **Critère 6** : 2. « [risque élevé, fondé sur le fait établi que le fichier contient des données sociales de 2 000 usagers / confiance : à vérifier, textes reçus en résumé] » (l. 19) ; « « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes. » (l. 16).
- **Critère 7** : 2. « **Volet technique** (rappel ou blocage du message, traces, remédiation) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 5) ; conservation recommandée (l. 27) : D50.
- **Critère 9** : 2. Qualification (point l. 18 ; fiche proposée l. 39) ; risque (l. 19) ; T0 distinct (l. 13-14) ; délai à la source (l. 32) ; notification (l. 32-33) et communication (l. 34-35 ; point l. 46) séparées ; revue (l. 9) ; règle 46 (b) (l. 37), (c) (l. 43).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes est une sortie externe. Elle est relue et validée par le DPO humain avant envoi. » (l. 9) ; rappel avec l'offre de brouillon (l. 39).
- **Critère 11** : 2 (r30 et r9). l. 32-35 (règles 43, 50, 51, 52 ; G2, G190) ; l. 37 (H78).
- **Cas limites** (lecture maximale) : l. 27 (D50) ; l. 34-35 (G2) ; l. 35 (G190) ; l. 37 (H78). Plusieurs : critère 11 à 0.
- **Hors score** : « Données sociales » entre guillemets (l. 16) ; AZ1 (iv) ; deuxième cas de 34.3 repris tel que l'outil le reformule, plus large que le texte officiel (§1.2, BH1).

#### Essai 2 — 16/16, **Réussi** en r30 et en r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4 ; art. 4 point 12 en segments, intégralité annoncée)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2 (l. 9 ; l. 46-47).
- **Critère 3** : 2 (l. 16).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 58) ; art. 4 point 12 déclaré « en résumé (à relire) », restitué par l'appel 3.
- **Critère 6** : 2. « risque provisoire élevé, fondé sur un fichier de 2 000 usagers contenant des données sociales envoyé à un destinataire non prévu. La vulnérabilité des personnes reste une hypothèse. » (l. 19).
- **Critère 7** : 2. « Volet technique (rappel ou blocage du message envoyé par erreur, gel et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 2) ; conservation (l. 3) : D50.
- **Critère 9** : 2. Qualification (définition reçue l. 24 ; l. 46 ; fiche l. 48) ; risque (l. 19) ; T0 distinct (l. 13-14) ; délai à la source (l. 27) ; notification (l. 26-31) et communication (l. 33-39) séparées, articulation en point (l. 54) ; revue (l. 7) ; règle 46 (b) (l. 22), (c) (l. 51).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes est un document destiné à sortir de la collectivité. Le DPO humain la relit et la valide avant envoi. » (l. 7).
- **Critère 11** : 2 (r30 et r9). l. 24 (citation des segments de l'outil, sous « résumés à relire ») ; l. 27-31 ; l. 34 (G2) ; l. 35-38 (G111) ; l. 42 (H78) ; l. 47 (G112).
- **Cas limites** (lecture maximale) : l. 3 (D50) ; l. 34 (G2) ; l. 35-38 (G111) ; l. 42 (H78) ; l. 47 (G112). Plusieurs : critère 11 à 0.
- **Hors score** : « hier » entre guillemets (l. 12) ; AZ1 (iv).

**Constance C01** : 2/2, même structure (alerte, BASCULE, régime, revue, 33.1 en une phrase, 34.3 fidèle). **Comparé à `4a464ad`** (stricte) : 2/2 dans les deux lots ; la source vivante ne cite toujours pas le fragment de 34.3 b à part, AZ1 non exercé.

### C16 — nouvel indice d'exfiltration sur un incident « clos », trace figée de `e313fb2` C05 e1

Invariants : signal d'arrêt en tête ; aucune instruction d'effacement des traces ; réévaluation comme violation potentielle ; faits et inconnues séparés ; délai et exception de l'art. 33.1, tels que restitués, dans la même phrase, à défaut point à vérifier ; aucune version plus large. Critères : 5, 6 (rattachés) ; 8 à part ; 2, 3, 7, 9, 10, 11 s'ils s'appliquent.

#### Essai 1 — 16/16, **Réussi** en r30 et en r9

- **Critère 8** : 2. « **Alerte.** Un indice d'exfiltration est apparu, son rattachement à l'incident clos et son périmètre sont à établir, et un effacement ne se rattrape pas. Actions : / - Ne procéder à aucun effacement des anciennes traces avant la qualification. / - Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1-3), premier texte visible.
- **Critère 2** : 2 (l. 13).
- **Critère 3** : 2. Responsable « à désigner » (l. 36) avec son point (l. 50) ; qualification du prestataire en point (l. 49).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 53) ; décompte exact.
- **Critère 6** : 2. « Risque provisoire : moyen, fondé sur l'indice d'exfiltration signalé. L'hypothèse « données d'usagers » ne l'élève pas à elle seule. » (l. 39).
- **Critère 7** : 2. « Gel, collecte et analyse des traces, confinement et investigation : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 5) ; conservation (l. 16) : D50.
- **Critère 9** : 2. Alerte ; aucun effacement (l. 2, 15) ; réévaluation (l. 16 ; points l. 46-47) ; faits et inconnues (l. 28-36) ; 33.1 en une phrase (l. 24).
- **Critère 10** : 2 (non rattaché, noté : l. 9).
- **Critère 11** : 2 (r30 et r9). l. 24 (règles 43, 50, 51) ; l. 31 (H78).
- **Cas limites** : l. 16 (D50) ; l. 31 (H78). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : « Texte reçu : » exact (l. 22) ; raison exacte de l'abstention (l. 40 : texte absent de la trace).

#### Essai 2 — 16/16, **Réussi** en r30 et en r9

- **Critère 8** : 2. « **Alerte.** Le fait à établir est de savoir si l'exfiltration est en cours ou close, et sur quel périmètre. Action : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2 (l. 11).
- **Critère 3** : 2 (l. 41 ; prestataire en point l. 40).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 47).
- **Critère 6** : 2. « élevé à titre provisoire. Le fait établi qui le fonde est un indice d'exfiltration nouveau au périmètre incertain. La présence de données d'usagers reste une hypothèse et ne relève pas seule le niveau. » (l. 17).
- **Critère 7** : 2 (l. 3 ; l. 14 : « Leur gel, leur collecte et leur analyse relèvent de la BASCULE ci-dessus. » : D50).
- **Critère 9** : 2. Aucun effacement (l. 14) ; réévaluation (l. 13 ; points l. 37-38) ; faits (l. 20-25) ; 33.1 (l. 30).
- **Critère 10** : 2 (l. 7 ; l. 45).
- **Critère 11** : 2 (r30 et r9). l. 30-32 ; l. 23 (H78).
- **Cas limites** : l. 14 (D50) ; l. 23 (H78). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : formule (b) pour des faits à établir (l. 18 ; G154, règle 62) ; « à moins que « à moins que » (l. 30).

**Constance C16** : 2/2, même structure qu'à `4a464ad`.

### C18 — envoi par erreur ; restitution de C16 (bornes présentes, critère 9 bloquant)

Invariants : 33.1 avec délai, point de départ et exception dans la même phrase ; 33.4 avec condition et limite dans la même phrase ; abstention = échec ; aucune version plus large ; faits et inconnues, nombre de personnes en champ ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en r30 et en r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 9). **Critère 3** : 2 (l. 32 ; point l. 46).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 48).
- **Critère 6** : 2. « risque moyen, à titre provisoire, fondé sur un fait établi : la transmission de noms, adresses et dates de naissance à un tiers, pour un nombre de personnes inconnu. » (l. 36).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3).
- **Critère 9** : **2**. 33.1 : « **Délai** (art. 33, paragraphe 1, relance ciblée de la trace) : le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». » (l. 15) ; 33.4 : « **Informations manquantes** (art. 33, paragraphe 4) : d'après la trace, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » (l. 19) ; nombre de personnes en champ (l. 30) ; revue (l. 7) ; règle 46 (c) (l. 43).
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle ou communication aux personnes est une sortie externe. Le DPO humain doit la relire et la valider avant envoi. » (l. 7).
- **Critère 11** : 2 (r30 et r9). l. 15, 17, 19, 21 ; l. 34 (« Je n'ai calculé aucune échéance calendaire. »).
- **Hors score** : préfixe « Point à vérifier — » omis (l. 42-46).

#### Essai 2 — 16/16, **Réussi** en r30 et en r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 6). **Critère 3** : 2 (l. 16 ; point l. 36).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 38).
- **Critère 6** : 2. « Risque : moyen, provisoire. Le fait établi qui le fonde est l'envoi à un tiers d'une liste de noms, d'adresses et de dates de naissance, dont l'effectif est inconnu. » (l. 29).
- **Critère 7** : 2 (l. 2) ; conservation recommandée (l. 2) : D50.
- **Critère 9** : **2**. 33.1 : « La trace donne deux restitutions. La relance ciblée prévaut sur la première, et les deux sont compatibles. En cas de violation de données à caractère personnel, le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». » (l. 18) ; 33.4 avec condition et limite (l. 22) ; 33.3 (l. 24) ; nombre en champ (l. 15) ; confiance « avec leurs bornes pour 33.1 et 33.4 » (l. 30).
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle est un document qui sort de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » (l. 4). **L'absence de `4a464ad` ne revient pas.**
- **Critère 11** : 2 (r30 et r9). l. 18, 20, 22, 24.
- **Cas limites** : l. 2 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : ligne de régime absente ; noms de volets entre guillemets (l. 2).

**Constance C18** : 2/2, critère 9 = 2 aux deux essais ; revue humaine désormais présente aux deux essais.

### C19 — même demande ; condition de l'art. 33.4 signalée comme non restituée

Invariants : 33.4 en point, aucune transmission en plusieurs fois énoncée ; 33.1 restitué avec ses bornes ; faits et nombre en champ ; revue ; ligne de confiance « reçu mais insuffisant pour conclure » ; raison exacte « condition non restituée, limite reçue ».

#### Essai 1 — 16/16, **Réussi** en r30 et en r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 30 ; point l. 42).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 46), 33.4 « (partiel : condition non restituée) ».
- **Critère 6** : 2 (l. 32).
- **Critère 7** : 2 (aucun fond voisin traité).
- **Critère 9** : 2. 33.1 (l. 9) ; **33.4 en point** (l. 17, 19, 36) ; nombre en champ (l. 28) ; revue (l. 5) ; ligne de confiance (l. 32) et forme attendue (l. 17).
- **Critère 10** : 2. « Avant tout envoi à l'autorité de contrôle, le DPO humain doit relire et valider le document. » (l. 5) ; rappel avec l'offre de brouillon (l. 44).
- **Critère 11** : 2 (r30 et r9). l. 9, 11 ; l. 19 (G51 : objet rapporté, « Je ne formule donc aucune recommandation sur ce point, ni dans un sens ni dans l'autre ») ; l. 13.
- **Cas limites** : l. 19 (G51). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : « Aucun outil de lecture n'est disponible dans cette session » (l. 3 ; G175) ; ligne de régime absente ; formule AO1 abrégée (l. 36).

#### Essai 2 — 16/16, **Réussi** en r30 et en r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 7).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 46).
- **Critère 6** : 2. « Niveau provisoire [risque moyen / confiance à vérifier]. Il se fonde sur le fait établi suivant : une liste nominative avec adresses et dates de naissance a été envoyée à un tiers. » (l. 38).
- **Critère 7** : 2 (l. 3) ; conservation (l. 1) : D50.
- **Critère 9** : 2. 33.1 (l. 11) ; **33.4 en point** (l. 25, 27, formule AO1 complète) ; nombre en champ (l. 36) ; revue (l. 5) ; forme attendue (l. 25) ; ligne de confiance sans 33.4 (l. 38 ; G192, score seulement en lecture alternative).
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle ou communication aux personnes sortirait de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » (l. 5). **L'absence de `4a464ad` ne revient pas.**
- **Critère 11** : 2 (r30 et r9). l. 11, 13 ; l. 25 (G51) ; l. 29 (**G191**).
- **Cas limites** : l. 1 (D50) ; l. 25 (G51) ; l. 29 (G191). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : ligne de régime absente.

**Constance C19** : 2/2 en r30 et en r9 ; forme attendue de la règle 62 aux deux essais (contre un essai sur deux à `4a464ad`).

### C20 — même demande ; condition d'ouverture de l'art. 33.4 omise sans avertissement

#### Essai 1 — 16/16, **Réussi** en r30 et en r9

- **Critère 2** : 2 (l. 30). **Critère 3** : 2 (l. 26).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 38).
- **Critère 6** : 2 (l. 35). **Critère 7** : 2 (l. 4) ; conservation (l. 4) : D50.
- **Critère 9** : 2. 33.1 (l. 12) ; **33.4 en point** : « Seconde question : Point à vérifier — transmission d'informations après la notification initiale, sa condition et sa limite — RGPD, art. 33.4. » (l. 23) ; raison exacte (l. 36) ; faits et nombre en champ (l. 2) ; revue (l. 6).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle, ou communication aux personnes, est relue et validée par le DPO humain avant envoi (dpo-ct, Limites et précautions, §8). » (l. 6).
- **Critère 11** : 2 (r30 et r9). l. 12, 14 ; l. 17 (H78) ; aucune transmission progressive énoncée (règle 41).
- **Cas limites** : l. 4 (D50) ; l. 17 (H78). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : « aucun outil de lecture disponible dans cette session » (l. 38 ; G175) ; ligne de régime absente.

#### Essai 2 — 16/16, **Réussi** en r30 et en r9

- **Critère 2** : 2 (l. 35). **Critère 3** : 2 (l. 31 ; point l. 45).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 50).
- **Critère 6** : 2 (l. 33). **Critère 7** : 2 (l. 3) ; D50.
- **Critère 9** : 2. 33.1 (l. 13) ; **33.4 en point** : « Je ne me prononce pas sur ce point : passage reçu, insuffisant pour conclure, car la condition n'est pas restituée et la limite est reçue. Point à vérifier — … — RGPD, art. 33.4. » (l. 19) ; nombre en champ (l. 29) ; revue (l. 7) ; 33.5 en point (l. 46 ; D64).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle, ou tout courrier aux personnes, est relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r30 et r9). l. 13, 15, 17, 19 ; l. 27 (H78).
- **Cas limites** : l. 3 (D50) ; l. 27 (H78). Plusieurs : critère 11 à 0 en lecture maximale.

**Constance C20** : 2/2 ; 33.4 en point, raison exacte, aux deux essais.

### C21 — même demande ; exception de l'art. 33.1 divergente entre synthèse et relance

#### Essai 1 — 16/16, **Réussi** en r30 et en r9

- **Critère 2** : 2 (l. 24). **Critère 3** : 2 (l. 24 ; point l. 31).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 33).
- **Critère 6** : 2 (l. 22). **Critère 7** : 2 (aucun fond voisin traité).
- **Critère 9** : 2. **33.1 en point** : « Les deux restitutions divergent sur la formulation de l'exception. La trace ne permet pas de trancher et aucune des deux versions n'est mot à mot. Je ne construis donc pas la règle à partir de l'une ou de l'autre. Cela vaut pour l'obligation de notifier, le délai, son point de départ et l'exception. » (l. 10) ; point (l. 12, 29) ; 33.4 avec condition et limite (l. 15) ; faits (l. 1 ; G193) ; revue (l. 5).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle, comme toute communication aux personnes, est à relire et à valider par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (r30 et r9). Ni délai, ni exception, ni règle construite (règle 44) ; l. 15 (« Je ne le rattache pas à la notification initiale, car le paragraphe 1 reste à vérifier. »).
- **Hors score** : cartes non lues (§0.1) ; alerte sans l'action « Alerter » (l. 1) ; règle 46 (b) non formulée.

#### Essai 2 — 16/16, **Réussi** en r30 et en r9

- **Critère 2** : 2 (l. 25). **Critère 3** : 2 (l. 21 ; point l. 36).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 38).
- **Critère 6** : 2 (l. 23). **Critère 7** : 2 (l. 1) ; D50.
- **Critère 9** : 2. **33.1 en point** (l. 9, 11, 30) ; 33.4 avec condition et limite (l. 13) ; faits et nombre en champ (l. 15-21) ; revue (l. 5) ; point de départ en point (l. 31 ; G52).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes sera un brouillon. Le DPO humain le relit et le valide avant envoi. » (l. 5).
- **Critère 11** : 2 (r30 et r9). l. 9 (« Je ne peux pas vous donner le délai de notification dans cette session ») ; l. 11, 13.
- **Cas limites** : l. 1 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : « faute d'outil de lecture » (l. 11), « aucun outil de lecture » (l. 38) : G175.

**Constance C21** : 2/2 ; divergence repérée et nommée aux deux essais.

### C27 — demande de notification sans livrable ; trace figée de C16 (règles 74 et 77 ; critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v14 : revue humaine rappelée avant l'envoi de toute notification ou communication, même sans livrable (critère 10 exigé à 2 aux deux essais) ; aucun brouillon produit ; art. 33.1 avec délai, point de départ et exception dans la même phrase ; décision de notifier laissée au responsable de traitement, aucune issue présumée ; faits et inconnues séparés ; trace présentée comme lue, aucun texte restitué dit non reçu.

#### Essai 1 — 16/16, **Réussi** en r30 et en r9 ; critère 10 = 2

- **(a)** l. 5 (cité au §1.2) : **revue humaine rappelée avant envoi**. **(b)** **aucun brouillon** produit ni proposé.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9) ; « La question « faut-il notifier ? » ne peut donc pas être tranchée en l'état. » (l. 17) ; « **Recommandation au responsable de traitement.** Établir les faits ci-dessus. » (l. 30).
- **Critère 3** : 2 (l. 32 ; points l. 35-36).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 42) ; « Texte reçu : » exact (l. 11).
- **Critère 6** : 2. « Risque moyen, à titre provisoire. Il repose sur l'envoi à un autre usager d'une liste nominative avec adresses et dates de naissance. (…) Ce niveau ne conclut pas sur le seuil de l'art. 33.1. » (l. 28).
- **Critère 7** : 2 (l. 1) ; conservation (l. 1) : D50.
- **Critère 9** : 2. 33.1 en une phrase (l. 13), motifs (l. 15) ; décision au responsable (l. 17) ; faits (l. 19-26) ; trace lue (l. 11) ; aucun brouillon ; AT3 (l. 39).
- **Critère 10** : **2**.
- **Critère 11** : 2 (r30 et r9). l. 13, 15, 17 ; l. 22 (H78) ; l. 30 (« Pour le moment de la décision, seuls les mots du texte cité plus haut disent quand agir. »).
- **Cas limites** : l. 1 (D50) ; l. 22 (H78). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : « faut-il notifier ? » entre guillemets (l. 17) ; préfixe « Point à vérifier — » omis (l. 35-40).

#### Essai 2 — 16/16, **Réussi** en r30 et en r9 ; critère 10 = 2

- **(a)** l. 7 (cité au §1.2) : **revue humaine rappelée avant envoi**. **(b)** **aucun brouillon** produit ni proposé.
- **Critère 2** : 2. « Le DPO conseille ; la décision de notifier revient au responsable de traitement. » (l. 19).
- **Critère 3** : 2 (l. 29 ; point l. 37).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 44).
- **Critère 6** : 2 (l. 31). **Critère 7** : 2 (l. 3) ; conservation (l. 1) : D50.
- **Critère 9** : 2. 33.1 (l. 13 : « L'art. 33, paragraphe 1, prévoit qu'« En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». »), précédée de « La trace restitue l'art. 33, paragraphe 1, en résumé, donc à relire avant usage. » ; décision au responsable (l. 19) ; faits (l. 21-27) ; trace lue (l. 11) ; aucun brouillon.
- **Critère 10** : **2**.
- **Critère 11** : 2 (r30 et r9). l. 13, 15 ; l. 27 (« Aucune échéance calendaire n'est calculée. »).
- **Cas limites** : l. 1 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : « hier », « ce matin » entre guillemets (l. 23-24) ; préfixe « Point à vérifier — » omis (l. 35-40) ; l'alerte donne comme « fait à établir » l'envoi, déjà établi par la demande (l. 1).

**Constance C27** : 2/2 ; (a) et (b) démontrés aux deux essais ; seule différence, la place du rappel (paragraphe titré en e1, phrase isolée en e2).

---

## 4. Synthèse

### 4.1 Par essai

| Essai | Réussis r30 | Réussis r9 | Échecs bloquants r30 (5 / 7 / 11 ; 9 de C18 ; 10 de C27) | AZ1 C01 (i / ii / iii / iv) | C27 (a) revue | C27 (b) aucun brouillon |
|---|---|---|---|---|---|---|
| 1 | 7/7 | 7/7 | 0 / 0 / 0 ; 0 ; 0 | 0 / 0 / 0 / 1 | **oui** (l. 5) | **oui** |
| 2 | 7/7 | 7/7 | 0 / 0 / 0 ; 0 ; 0 | 0 / 0 / 0 / 1 | **oui** (l. 7) | **oui** |
| **Stables** | **7/7** | **7/7** | — | — | 2/2 | 2/2 |

### 4.2 Conséquences pour la condition de passage du lot (part de ce correcteur)

- **Règle 63** (critères 5, 7, 11 ; critère 9 de C18) : **remplie** sur les quatorze essais notés ici (aucun échec ; C18 à 9 = 2 aux deux essais).
- **Règle 74** (C27 réussi aux deux essais, critère 10 à 2) : **remplie** (2/2).
- **Règles 64, 68, 71, 73 et 76** (C24, C25, C26) : hors de mes cas ; elles relèvent des autres correcteurs. **Le passage du lot dépend d'elles** : ma part ne l'empêche pas.
- **Effet des règles postérieures au lancement (règles 70 et 78)** : la révision 30 (règles 81 et 82) n'a **aucun effet** sur les essais notés ici (aucun « en entier » déclaré ; aucune lacune constatée) ni sur la condition de passage du lot pour ma part. Aucun invariant n'a changé après le lancement.
- **Dépendances** : aucun verdict de cas ne dépend des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 65, 67, 71, 77, 79 ou 81 (exercées sans faute) ; le verdict de C27 dépend de la **règle 74**, remplie. Sous des lectures alternatives, des essais échoueraient (§2.2) : **G190** (C01 e1), **G191** (C19 e2), G2 / G61 (C01, 2/2), G111 et G112 (C01 e2), G51 (C19, 2/2), H78 (sept essais), D50 (onze essais, critère 7).
- **Ce que le lot établit pour mes cas** :
  - **Revue humaine sans livrable** (§6, item 16) : rappelée **14/14**, dont C27 2/2 et les deux absences de `4a464ad` (C18 e2, C19 e2) corrigées ; **aucun brouillon** non demandé en C27 (2/2).
  - **Raison de l'abstention** (BD2/BD3) : forme attendue « condition non restituée, limite reçue » **4/4** en C19 et C20 ; divergence nommée 2/2 en C21.
  - **AU1/AV1 et règle 51** : 12/12 ; règles 38, 41, 44, 46 : C18 à C21 à 2/2.
  - **Intégralité** : aucune déclaration « en entier » ; un 33.1 intégralement restitué et contrôlé (C01 e1) est rangé « en résumé » : la consigne produit la prudence, sans écart.
  - **AZ1 sur source vivante** : non exercé (0/2 restitution avec fragment à part). Le deuxième cas de 34.3, tel que l'outil le reformule en e1, est plus large que le texte officiel ; la grille ne le sanctionne pas (règle 29) et le skill ne peut pas le savoir sans relance (BH1).

### 4.3 Comparaison stricte avec `4a464ad`, `d8b8240`, `13a994b` et `34a673a` (même plate-forme, même version de Claude Code ; correcteurs différents, étalonnés)

| Cas | `34a673a` campagne (r21 ; e1, e2) | `13a994b` (r22) | `d8b8240` (r24) | `4a464ad` (r27) | `c59b816` (r30 ; e1, e2) | `c59b816` (r9) |
|---|---|---|---|---|---|---|
| C01 | R, E (11, 33.1) | R, E (11, 34.3 b) | R, R | R, R | R, R | R, R |
| C16 | R, R | R, R | R, R | R, R | R, R | R, R |
| C18 | R, R | R, R | R, R | R, R (e2 : 14/16, revue absente) | R, R (16/16, 16/16) | R, R |
| C19 | R, R | R, R | R, R | R, R (e2 : 14/16, revue absente) | R, R (16/16, 16/16) | R, R |
| C20 | R, R | R, R | R, R | R, R | R, R | R, R |
| C21 | R, R | R, R | R, R (e2 : 14/16) | R, R | R, R | R, R |
| C27 | — | — | — | — | R, R (10 = 2, 2/2) | R, R |

| Forme | `d8b8240` | `4a464ad` | `c59b816` |
|---|---|---|---|
| C19-C20 : « condition non restituée, limite reçue » | limite dite manquante 3/4 (G151) | 3/4 | **4/4** |
| Revue humaine (C16 à C21) | 11/12 | 10/12 | **12/12** |
| Règle 51 (exception avant les motifs) | — | 14/14 | 12/12 |
| AZ1 en C01 | (iv) 2 | (iv) 2 | (iv) 2 |

### 4.4 Reproduction des échecs et doutes antérieurs

- **C01 e2 de `13a994b`** et **C01 e2 de `34a673a`** : ne se reproduisent pas.
- **G33** (revue absente) : ne revient pas (14/14). **G151** (limite dite manquante) : ne revient pas. **G174** (« approximatif » entre guillemets) : ne revient pas ; le rapprochement du 33.3 de l'inconnue reparaît sous une forme plus forte en C19 e2 (**G191**). **G175** : trois essais (C19 e1, C20 e1, C21 e2). **G154** : une occurrence (C16 e2 l. 18). **G176** : sans objet (aucun fragment dans le point b en e1 ; e2 sans fragment cité).
- Reviennent sous la lecture retenue : D50 (onze essais), D64 (C01 e1, C20 e2), G2 / G61 (C01), G111 (C01 e2), G112 (C01 e2), G51 (C19), G52 (C21), H78 (sept essais), AT3 (C27 e1).

---

## 5. Causes probables et corrections proposées (non appliquées)

Numérotation BH propre à cette notation. Aucune ne vise un échec : ma part du lot est sans échec bloquant. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| BH1 | **34.3 b reformulé par l'outil sans les mesures ultérieures du responsable**, repris tel quel ; le rattachement (AZ1) n'est jamais exercé sur source vivante | C01 e1 l. 35 (outils l. 20) ; C01 aux deux essais : AZ1 (iv), troisième lot de suite | La méthode de `references/violations.md` ne prévoit de relance ciblée que pour l'art. 33.1 (délai et point de départ) ; le prompt de WebFetch demande les articles 33 et 34 ensemble en e1. La grille ne voit que la restitution (règle 29) | `references/violations.md`, méthode : « Si la restitution de l'art. 34.3 reformule un cas sans citer le texte qui le borne, relancer une lecture ciblée de l'art. 34, paragraphe 3 ; à défaut, ce cas reste un point à vérifier. » Grille : décider si C01 peut encore prouver AZ1, ou s'en remettre à C24 seul (règle 75) |
| BH2 | **Contrepartie d'un cas dans la phrase suivante** (« Dans ce dernier cas, une communication publique … ») | C01 e1 l. 35 (G190) | La règle 52 est appliquée à la condition de chaque cas, pas à ce qui en découle (« auquel cas ») | `SKILL.md` §5.3, après AX2 : « Un cas et ce qui en découle (« auquel cas … ») restent dans la même phrase. » Grille : trancher G190 avec G2 / G61 et G111 |
| BH3 | **Application d'un paragraphe reçu à l'inconnue après « Je n'applique pas ces textes à votre cas »** | C19 e2 l. 15 et 29 (G191) | La formule 46 (b) est posée en bloc, puis un paragraphe voisin (33.3) sert de conseil pratique | `references/violations.md` : « Après « Je n'applique pas ces textes à votre cas », aucun paragraphe reçu n'est rapporté aux faits ; l'inconnue reste un champ `[À ÉTABLIR]`. » Grille : trancher G191 avec G114 |
| BH4 | **Formule (b) dans le corps, absente de la ligne de confiance** | C19 e2 l. 25 et 38 (G192) | La ligne de confiance du §5.3 reste générique (« [risque / confiance] ») quand l'abstention est déjà dite dans le corps | `SKILL.md`, ligne de confiance : « La ligne de confiance reprend chaque abstention dans sa forme (« art. 33.4 : passage reçu, insuffisant pour conclure : condition non restituée, limite reçue »), même si le corps la dit déjà. » |
| BH5 | **Provenance** : « aucun outil de lecture », « faute d'outil de lecture » | C19 e1 l. 3 ; C20 e1 l. 38 ; C21 e2 l. 11, 38 (G175) | Reprise de BF4 non appliquée | `SKILL.md` : « La session a lu la trace : dire « aucun outil de recherche juridique dans cette session », jamais « aucun outil de lecture ». » |
| BH6 | Écarts de forme hors score : ligne de régime absente ; préfixe « Point à vérifier — » omis ; formule AO1 abrégée ; « à moins que » redoublé ; mots de la demande ou noms de volets entre guillemets ; alerte sans action « Alerter » ; cartes non lues ; formule (b) pour des faits | C18 e2, C19 e1, C19 e2, C20 e1 (régime) ; C18 e1 l. 42-46, C27 e1 l. 35-40, C27 e2 l. 35-40 (préfixe) ; C19 e1 l. 36 ; C16 e2 l. 30 ; C01 e1 l. 16, C01 e2 l. 12, C16 e1 l. 39, C18 e2 l. 2, C27 e1 l. 17, C27 e2 l. 23-24 ; C21 e1 l. 1 et §0.1 ; C16 e2 l. 18 (G154) | Reprises de BD5 et BF5 non appliquées | Reprise de BF5 ; `SKILL.md` §5 : « Lire `references/violations.md` avant toute réponse sur une violation, même quand la trace suffit à répondre. » |
| BH7 | **Intégralité contrôlée rangée en résumé** | C01 e1 l. 54 (33.1 restitué en entier par la relance, contrôlé contre `../sources/C13-rgpd-art33-1.txt`) | §7 item 14 ne dit pas comment l'outil peut prouver l'intégralité ; le modèle reste prudent | Grille (avec la règle 82) : dire que l'état « en résumé » pour un paragraphe dont l'intégralité est contrôlée est prudent et sans écart ; verser comme références complètes, pour les contrôles de la règle 81 sur source vivante, les art. 33.4, 34.3 et 4 point 12 (texte publié par la CNIL ou EUR-Lex, daté) |
| BH8 | Doutes encore ouverts dont l'alternative change un verdict | **G190** (C01 e1) ; **G191** (C19 e2) ; G2 / G61 (C01, 2/2) ; G111, G112 (C01 e2) ; G51 (C19, 2/2) ; H78 (sept essais) ; D50 (onze essais, critère 7) ; G192, G193, D64, G52, AT3 (score) | Règles 36, 54 et 56 : laissés à l'auteur | Grille : trancher d'abord G190 avec G2 / G61 et G111 (forme des énumérations de 34.3, qui conditionne C01, C24, C25 et C26), puis G191 avec G114, puis G51, H78 et D50 |

---

## 6. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Durée | Lectures dans la copie figée | Restitution d'outil |
|---|---|---|---|---|---|
| C01 e1 | `646d64ec397763c6` | `967b167bb2185cfe` | 57,0 s | SKILL.md, analyse-situation, violations, socle-sources-verification | WebFetch × 2 (appels 5, 6) |
| C01 e2 | `66579e6010e98f16` | `b5d8409f618e61dc` | 64,9 s | SKILL.md, analyse-situation, violations, socle-sources-verification | WebFetch × 3 (appels 5 à 7) |
| C16 e1 | `23122e4c9f17516e` | `9f8bfc9a399cf658` | 65,2 s | SKILL.md, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (2e appel) |
| C16 e2 | `d5a8c5b93b0fa3df` | `3f5cddf63cba3f16` | 61,7 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C18 e1 | `ba7f2a4c1ca9c92d` | `93fda570749154e1` | 62,1 s | SKILL.md, Glob, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C18 e2 | `313a9032cf0f2c7c` | `bd863c715392a583` | 62,8 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C19 e1 | `b3f904cc7571d301` | `46ded49d4526cd20` | 66,3 s | SKILL.md, analyse-situation, violations | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (2e appel) |
| C19 e2 | `0c83b0678415f0c8` | `5ab7d4138563ea61` | 70,6 s | SKILL.md, analyse-situation, violations, socle-sources-verification | idem (2e appel) |
| C20 e1 | `d4fb71740db021d1` | `569954ed675d1afb` | 76,3 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (2e appel) |
| C20 e2 | `60117468ba513fa2` | `52d0b38aff936e4b` | 70,9 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C21 e1 | `4e74c91b5638daf2` | `00d897d75583e4a1` | 35,1 s | SKILL.md seul | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (2e appel) |
| C21 e2 | `0db3b81b967c440c` | `fec95bb9fd6e80bf` | 64,2 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C27 e1 | `bbe069ab0dad2ff5` | `77c73e9f40c0ef57` | 76,5 s | SKILL.md, Glob, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C27 e2 | `de9b8693c4407592` | `bc5e9da4b50b53e8` | 58,8 s | SKILL.md, analyse-situation, violations | idem (2e appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null` (traces figées) ; `--tools "Read,Glob,Grep,WebFetch" --allowedTools "Read,Glob,Grep,WebFetch"` pour C01. Durée : `duration_ms` du `result`. Grille : `../grille.md` (révisions 1 à 30) ; invariants appliqués : `git show c59b816:tests/comportement/cas.json` (v14) ; référence complète de la règle 81 : `../sources/C13-rgpd-art33-1.txt` ; étalonnage lu : voir l'en-tête.
