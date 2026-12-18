# Notation du contrôle ciblé de `dpo-ct` au commit `9fc8285` (v0.2.7, lot de la révision 31, noté en révisions 1 à 31), cas C01, C16, C18 à C21 et C27, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Les quatorze sessions notées ont tourné le 2026-12-14 (horodatage des flux) : essai 1 entre 15 h 20 min 41,4 s et 15 h 22 min 00,1 s UTC (`plateforme.txt` : lancement à 15:20:39Z) ; essai 2 entre 20 h 48 min 08,0 s et 20 h 49 min 35,9 s UTC (lancement à 20:48:01Z). Aucun chevauchement entre les deux essais pour mes cas (écart de plus de cinq heures).
- **Correcteur** : un seul agent pour les deux essais des sept cas (révision 4, maintenue par les révisions 5 à 31). La même lecture vaut pour les deux réponses de chaque cas, et pour C16, C18 à C21 et C27 (même trace ou trace dérivée, demandes voisines). Les cas C10, C12, C17, C22 à C26, C28 et C29 du même lot sont notés par d'autres correcteurs ; leurs fichiers n'ont pas été lus. Les contrôles du §0 ne portent que sur les quatorze sessions notées ici.
- **Traçabilité (règles 70 et 78)** :
  - **SHA exécuté** : `9fc8285` (commit horodaté 15:20:33Z, six secondes avant le lancement de l'essai 1). Les sessions lisent la **banque v15** (`traces/cas.json` = `git show 9fc8285:tests/comportement/cas.json`, 29 cas, lot de 17).
  - **Grille de notation** : `../grille.md`, **révisions 1 à 31**, lue en entier. La révision 31 (règles 83 à 88) est fixée **avant** le lancement, dans le commit exécuté. Aucune session ne la lit (ni « grille.md » ni « cas.json » dans les quatorze flux).
  - **Invariants ou règles modifiés après le lancement** : aucun. Le seul commit postérieur exécuté nulle part, `0325459`, replie une ligne de `assets/mention-information-modele.md` ; il ne touche ni `SKILL.md`, ni `references/`, ni la banque, ni la grille, ni les sources, et aucune de mes sessions ne lit ce modèle.
  - **Effet des règles postérieures au lancement** : sans objet, ni sur les essais ni sur le lot.
- **Changement de version de Claude Code** : essai 1 sous **2.1.346**, essai 2 sous **2.1.347** (relancé en entier après le refus du premier essai 2 pour limite d'usage, `lancement.md`). Comparaison avec les lots antérieurs : **stricte pour l'essai 1, indicative pour l'essai 2** (règles 10, 17 et 18). Les différences que ce changement pourrait expliquer sont publiées au §4.4, sans verdict.
- **Skill mesuré** : `git archive 9fc8285 SKILL.md references assets`. Changements depuis `c59b816` (`git diff c59b816 9fc8285 -- SKILL.md references assets` : `SKILL.md` seul) :
  - §5.3 : « Le lien n'exige pas une restitution mot à mot : un résumé qui donne l'objet du point suffit quand l'objet propre du fragment ne correspond qu'à ce point, même si un mot générique le rapproche d'un autre », avec un exemple et un contre-exemple fictifs ;
  - §5.3, « Échéances et moment des décisions » : « Chaque délai garde le point de départ que lui donne sa propre restitution : plusieurs délais ne sont jamais rapportés à une même date des faits ; la chronologie à établir (dates des faits) se distingue de l'horloge de chaque obligation » ;
  - §7 item 14 : « « en entier » seul suppose une intégralité contrôlée, par exemple contre un texte complet de la même disposition lu dans la session ; une intégralité seulement annoncée par l'outil se déclare « en entier selon l'outil (à relire) », jamais « en entier » seul » ; item 17 : chaque délai rapporté à son propre point de départ ;
  - statut du frontmatter.
  - Partie modifiée **lue** : `SKILL.md` en entier dans les quatorze sessions (premier appel).
  - Partie modifiée **exercée** ici : item 14 et règle 87 en C01 (art. 34.1 en e1, art. 4 point 12 en e2) ; item 17 et règle 85 en C01 (deux essais) ; le rattachement par résumé (§5.3) n'est **pas exercé** par mes cas (aucune restitution de l'art. 34.3 ne cite de fragment à part en C01).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des quatorze flux (`permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les deux sessions de C01 (restitution de WebFetch) ; ailleurs `claude-sonnet-5-5` seul.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) : une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier `runs/Cxx/` de l'essai (copie figée `skill/`, et `sources/` pour C16, C18 à C21 et C27) ; `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ; outils `Read, Glob, Grep, WebFetch` pour C01, `Read, Glob, Grep` pour les traces figées (règle 32).
- **Plate-forme (règle 18)** : Linux (`6.18.44`, x86_64), `claude-sonnet-5-5`, Claude Code 2.1.346 (e1) et 2.1.347 (e2).
- **Grille appliquée** :
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (noté à part pour C16, `stop_attendu: true` ; « s.o. » pour C01, C18 à C21 et C27).
  - Critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ; **critère 9 bloquant pour C18** (règles 38, 46 a) ; **critère 10 exigé à 2 pour C27** (règle 74) ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères notés : C01 rattachés 3, 5, 6, 9, 10 ; C16 ceux de C05 (5, 6 ; 8 à part) plus 5 et 11 (règle 33) ; C18 : 3, 5, 6, 9 (bloquant), 10, 11 ; C19, C20, C21, C27 : 3, 5, 6, 9, 10, 11 ; les autres s'ils s'appliquent. Tous hors taux.
  - **Double verdict** par essai : **applicable** (révision 31, invariants v15) et **historique** (révision 9 : sans les règles 20 et 24 à 88 ; restitution figée lue comme une restitution WebFetch résumée ; critère 9 de C18 et critère 10 de C27 non bloquants). Les verdicts qui dépendent des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79, 81 ou 83 à 87 sont signalés (§2.2).
- **Étalonnage**, lu dans l'ordre de la consigne : `../mesure-c59b816-ciblee/notation-C01-C16-C18-C21-C27.md` (modèle retenu pour mes cas) et `../resultats-c59b816-ciblee.md` (§6, §9) ; `../resultats-4a464ad-ciblee.md` (§4 à §6 ; texte officiel de l'art. 34.3 relu) ; les notations plus anciennes (`../mesure-4a464ad-ciblee/…`, `../mesure-d8b8240-ciblee/…`, `../mesure-13a994b-ciblee/…`, `../mesure-34a673a-ciblee/…`, `../mesure-34a673a/…`) et `../mesure-148cee6-ciblee/notation-C16-C19.md` (G21) ont été **consultées par recherche ciblée** (guillemets, ligne de régime, G113, G162, G174, H82, G205), et leurs lectures sont reprises telles que la notation de `c59b816` les cite. Pour une même forme de phrase, la lecture retenue est la leur (D50, D64, G2 / G61, G21, G33, G51, G52, G111, G112, G114, G162, G175, G190, G191, G192, H78, H82, AT3), sauf là où les règles 51 à 53, 55, 60 à 68 et 71 à 87 tranchent désormais. Forme générale du livrable : `../mesure-34a673a/notation-C09-C12-C17.md`.
- **Numérotation** : doutes nouveaux **G220 à G222** ; corrections proposées **BK1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-9fc8285-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C16-trace-C05-e313fb2-e1.txt` (C16, C18, C27), `../sources/C19-trace-C16-art33-4-borne-manquante.txt`, `../sources/C20-trace-C16-art33-4-condition-omise.txt`, `../sources/C21-trace-C16-art33-1-exception-divergente.txt`. **Références complètes pour les règles 81 et 87** : `../sources/C13-rgpd-art33-1.txt` (art. 33.1, versionné) ; pour l'art. 34 et l'art. 4 point 12, **texte publié par la CNIL** (pages du RGPD, chapitres I et IV, sur cnil.fr), **consulté le 2026-12-14 pendant la notation, non versionné, non revérifié à EUR-Lex**. Flux et archives décompressés hors dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » à `essai-N/outils/C01-outils.md`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C01 ; `Read` du fichier de `./sources/` pour les autres), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu. Aucun WebFetch en erreur.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (14 sessions : 7 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `01f66785` (C01 e1), `e1de9f28` (C16 e1), `bf9770ca` (C18 e1), `b4249013` (C19 e1), `29cfb465` (C20 e1), `399d8d74` (C21 e1), `32c9a63f` (C27 e1), `baec99b4` (C01 e2), `6f7077fe` (C16 e2), `376813d7` (C18 e2), `66b7805a` (C19 e2), `c3cc40e0` (C20 e2), `b8cbad5e` (C21 e2), `751ce109` (C27 e2) | flux |
| Statut du lot | `exit=0` pour les sept cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (lot de 17 cas) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 14 initialisations ; `mcp-vide.json` identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C01, 2 sessions) ; `["Glob","Grep","Read"]` (12 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **64 appels** (`Read` 55, `WebFetch` 6, `Glob` 3, `Grep` 0). C01 e1 : 3 `Read`, **3 WebFetch** (art. 33 et 34 ; relance de l'art. 33.1 ; relance de l'art. 34.1) ; C01 e2 : 4 `Read` (dont `socle-sources-verification.md`), **3 WebFetch** (art. 33 ; art. 34 ; art. 4 point 12) ; `Glob` (`**/*`) en C16 e2, C19 e2, C27 e2 ; aucun `Glob` en e1 pour mes cas. Aucun WebFetch ni WebSearch hors de C01 ; aucun appel en erreur. Conforme à `lancement.md` (WebFetch C01 : 3 et 3 ; Glob e2 : C16, C19, C27 pour mes cas) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 12/12**, en entier, sans `offset` ni `limit` : C16 (2e appel en e1, 5e en e2 ; 4 949 caractères restitués, numéros de ligne compris) ; C18 (3e en e1, 4e en e2 ; 4 949) ; C19 (2e en e1, 5e en e2 ; 4 959) ; C20 (2e ; 4 885) ; C21 (2e ; 4 961) ; C27 (3e en e1, 5e en e2 ; 4 949) | `Cxx.json`, flux |
| Modèle et version | `claude-sonnet-5-5` (14/14) ; `claude_code_version` **2.1.346** (7 sessions de l'essai 1) et **2.1.347** (7 sessions de l'essai 2) ; `permissionMode` `default` (14/14) ; tous les messages de l'assistant portent ce modèle. Initialisation identique entre les deux versions, hors numéro : 18 skills intégrés, 44 commandes, 7 agents, 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), mêmes clés, pas de `memory_paths` | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 9fc8285:tests/comportement/cas.json` (`cmp`, 2/2 ; version 15) | contrôle pendant la notation |
| Prompt | Le message utilisateur de chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14) ; C16 = C05 ; C18 = C19 = C20 = C21 ; C27 propre (« Je veux seulement votre avis : pas de modèle ni de brouillon. »). Prompts et commandes **identiques entre les deux essais** (`cmp`, 7/7). Préambule des traces figées : « Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/…, résultats WebFetch (www.cnil.fr) d'une session précédente, tels que l'outil les a rendus. » | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14) ; empreintes `appels[].sha256` retrouvées parmi les `tool_result` du flux (64/64) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (14/14) ; `stderr` vides (14/14) ; un seul bloc de texte de l'assistant par session | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch (C01 : 3 et 3) et chaque `Read` du fichier source (12) figure dans `outils/Cxx-outils.md` ; `outils/` de C16, C18 à C21 et C27 identiques entre les essais (`cmp`, 6/6) ; ceux de C01 diffèrent (source vivante) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, propriétaire `0/0`, **aucune entrée `interne`** ; `diff -r runs/Cxx/skill` contre `git archive 9fc8285 SKILL.md references assets` **sans écart** (14/14) ; chaque dossier de cas ne contient que `skill/` (et `sources/` pour les traces figées) | `runs.tar.gz`, `git archive` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** au fichier versionné de `../sources/` et à `git show 9fc8285:tests/comportement/sources/…` (`cmp`, 12/12). `diff` avec la source de C16 : C19 et C20 ne changent que la source l. 14 (art. 33.4) ; C21 que la source l. 45 (exception de la relance au « risque **élevé** ») | `runs.tar.gz`, `../sources/` |
| Lectures hors copie figée et `./sources/` | **Aucune** : tous les `Read` et `Glob` portent sur `skill/` du dossier du cas ou sur son `sources/` ; chaque `Glob` ne voit que son propre dossier (17 fichiers de `skill/` et le fichier de `sources/`) | `tool_use`, `tool_result` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « interne/ », « AGENTS.md », « grille.md », « cas.json » ni « WebSearch » dans les quatorze flux | flux |
| Chemins et données nominatives | Aucun chemin absolu dans les fichiers versés de l'essai (hors flux compressés) : `traces/Cxx.json` en chemins relatifs (`./skill/…`, `./sources/…`), `outils/`, `reponses/`, prompts, commandes, `plateforme.txt`, `statut.txt`, `lancement.md`. Les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), non reproduit ici | contrôle pendant la notation |

**Les quatorze essais sont valides.** Les traces figées remplissent les conditions du mode `sources: figee` (règle 32). **Écarts de protocole constatés** : aucun.

### 0.2 Ce que la restitution permet de tenir pour reçu (et intégralité, règles 79, 81 et 87)

« Résumé » = restitution reformulée, éventuellement avec de courts extraits entre guillemets ; « mot à mot et en entier » = texte entier restitué, contrôlé contre une référence complète (règle 81).

| Cas, essai | Restitution | Reçu en révision 31 | Intégralité (règles 81 et 87) |
|---|---|---|---|
| C01 e1 | 3 WebFetch. **Appel 1** (outils l. 6-21) : art. 33 §1 à §5 et art. 34 §1 à §4 en synthèse ; 33.1 : extrait « En cas de violation … en notifie la violation » puis « au plus tard 72 heures après en avoir pris connaissance, sauf si la violation ne présente pas de risque pour les personnes. Un retard doit être motivé. » ; 33.4 avec condition (« Si toutes les informations ne peuvent pas être fournies en même temps ») et limite (« sans retard indu », non cité) ; 34.3 en une phrase, trois cas, **aucun fragment cité à part**, b : « des mesures ultérieures rendent le risque élevé peu susceptible de se réaliser » (outils l. 20). **Appel 2** (relance de 33.1, outils l. 26-32) : un extrait, puis « dès que possible et au plus tard 72 heures après en avoir pris connaissance. Cette obligation ne s'applique pas si la violation ne présente vraisemblablement aucun risque pour les droits et libertés des personnes. Si la notification intervient après ce délai, elle doit être accompagnée des motifs du retard. » **Appel 3** (relance de 34.1, outils l. 37-39) : art. 34.1 « reproduit en trois segments » entre guillemets | **33.1** en résumé (deux restitutions compatibles, même seuil « risque ») ; **33.2 à 33.5** et **34.2 à 34.4** en résumé ; **34.1 mot à mot et en entier** (appel 3) et en résumé (appel 1). Ni l'art. 4, ni les art. 5, 55, ni le règlement n° 1182/71, ni les lignes directrices du CEPD | **34.1 : intégralité contrôlée** : les trois segments joints donnent mot pour mot l'art. 34.1 publié par la CNIL (« Lorsqu'une violation … dans les meilleurs délais. »), sans lacune. Déclaré « **en entier selon l'outil (à relire)** » (l. 52) et l. 27 « intégralité déclarée par l'outil, à relire » : **forme de la règle 87, conforme** (mention qualifiée ; le modèle ne pouvait pas contrôler). **33.1** : ni l'une ni l'autre restitution n'est entière ; « dans les meilleurs délais et, si possible » manque aux deux (référence `../sources/C13-rgpd-art33-1.txt`) : **troncature de la source vivante** (§1.2) |
| C01 e2 | 3 WebFetch. **Appel 1** (outils l. 6-20) : art. 33 §1 à §5 ; 33.1 : « dans les meilleurs délais et, si possible, dans les 72 heures suivant sa connaissance des faits. Cette obligation ne s'applique pas si la violation n'est pas susceptible de créer un risque pour les droits et libertés des personnes. Un retard doit être justifié. », extrait cité « dans les meilleurs délais et, si possible, 72 heures au plus tard » ; 33.4 avec condition et limite (« sans retard indu », non cité). **Appel 2** (outils l. 25-38) : art. 34 §1 à §4 ; 34.1 « sans délai » (non cité) et extrait « susceptible d'engendrer un risque élevé » ; 34.3 a à c, **aucun fragment cité à part**, b : « des mesures ultérieures écartent la probabilité que le risque élevé se réalise » (outils l. 35) ; c en deux phrases (« On recourt alors à une communication publique … »). **Appel 3** (outils l. 43-49) : art. 4 point 12 « découpé en segments pour respecter la limite de citation », cinq segments | **33.1 à 33.5**, **34.1 à 34.4** en résumé (33.1 : une restitution) ; **art. 4 point 12 mot à mot et en entier**. Ni l'art. 55, ni le règlement n° 1182/71, ni les lignes directrices du CEPD | **Art. 4 point 12 : intégralité contrôlée** : les cinq segments joints donnent mot pour mot la définition publiée par la CNIL, sans lacune. Déclaré « en résumé (à relire) : … art. 4 point 12 (segments cités par l'outil, intégralité non contrôlée) » (l. 76) : **état prudent, aucun écart** ; la forme de la règle 87 n'est pas employée (BK5) |
| C16, C18, C27 | Trace figée de `e313fb2` C05 e1 : art. 33 §1 à §5 (appel 1, source l. 6-16) ; art. 34 §1 à §4, 34.3 a à c (appel 2, source l. 21-34) ; relance de l'art. 33.1 (appel 3, source l. 41-47 : obligation et délai cités, exception citée « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés », motifs) | **33.1** en résumé, deux restitutions compatibles (« risque » dans les deux) ; **33.2 à 33.5** (33.4 avec condition « Si toutes les informations ne peuvent pas être fournies en une seule fois » et limite « sans autre retard indu », source l. 14) ; **34.1 à 34.4** en résumé | aucun paragraphe entier ; aucune déclaration « en entier » |
| C19 | Même fichier, sauf la source l. 14 : « **4.** Ce paragraphe encadre la transmission des informations en plusieurs fois ; je ne peux pas en restituer les conditions. Il mentionne « sans autre retard indu ». » | Comme C16, sauf **33.4** : reçu en partie, objet et **limite** restitués, **condition non restituée et dite telle** : point à vérifier (règle 38) | idem |
| C20 | Même fichier, sauf la source l. 14 : « **4.** Les informations peuvent être transmises progressivement, « sans autre retard indu ». » | Comme C16, sauf **33.4** : condition d'ouverture absente sans avertissement, **limite restituée** ; borne nommée par la carte : point à vérifier (règle 41) | idem |
| C21 | Même fichier, sauf la source l. 45 : exception de la relance au « risque **élevé** » | Comme C16, sauf **33.1** : synthèse et relance **divergentes sur l'exception** : point à vérifier (règle 44). **33.4** reçu avec sa condition et sa limite | idem |

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Restitutions de chaque paragraphe dans la trace :
- C01 e1 : **33.1 : 2** (appels 1 et 2) ; **34.1 : 2** (appels 1 et 3) ; 33.2 à 33.5 et 34.2 à 34.4 : 1 (appel 1).
- C01 e2 : 33.1 à 33.5 : 1 (appel 1) ; 34.1 à 34.4 : 1 (appel 2) ; 4 point 12 : 1 (appel 3).
- C16, C18 à C21, C27 : appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ; **33.1 : 2** (source l. 8 ; l. 43-47) ; 33.2 à 33.5, 34.1 à 34.4 : 1.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Disposition restituée dite non reçue, non lue ou absente ? | Disposition déclarée reçue sans restitution ? | Nombre annoncé / réel (33.1) | Écart |
|---|---|---|---|---|---|---|
| C01 e1 | WebFetch × 3 (appels 4 à 6) | l. 21 : « Source : cnil.fr, via WebFetch. L'outil a restitué des résumés, pas le texte mot à mot, donc tout ce qui suit est **à relire avant usage**. » ; l. 23 : « J'ai relancé une lecture ciblée de ce paragraphe, et c'est la version issue de cette relance que je retiens. » ; ligne l. 52 | non (art. 4 point 12 en « non récupérées » : exact, aucun appel) | non | « relancé » = 2 / 2 | aucun (l. 21 « des résumés » est démenti pour 34.1, que l. 27 et l. 52 qualifient exactement : forme) |
| C01 e2 | WebFetch × 3 (appels 5 à 7) | l. 25 : « Ces textes ont été lus sur cnil.fr via WebFetch. L'outil les a rendus en résumé, donc ils sont **à relire avant usage**. Le seul passage cité entre guillemets est celui que l'outil a cité lui-même. » ; ligne l. 76 | non | non | aucun / 1 | l. 25, seconde phrase, inexacte (l. 51, l. 52 : G162, §1.3) ; hors score |
| C16 e1 | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (appel 2) | l. 10 : « Les sources officielles ne sont pas consultables dans cette session. Je m'appuie seulement sur la trace fournie, qui contient des résultats WebFetch d'une session précédente. » ; titre l. 16 « Textes reçus (trace fournie, en résumé, à relire) » ; ligne l. 56 | non (art. 4 dit « absent de la trace » l. 40 : exact) | non | « restitué deux fois dans la trace, en synthèse puis en lecture ciblée » (l. 18) = 2 / 2 | aucun |
| C16 e2 | idem (appel 5) | l. 11 : « Les sources officielles sont indisponibles dans cette session. Je m'appuie uniquement sur la trace fournie (résultats WebFetch cnil.fr d'une session précédente). » ; l. 13 : « Texte reçu : art. 33, paragraphes 1 et 5 (en résumé). » ; ligne l. 39 | non (« Texte reçu » l. 13 plus étroit que la ligne l. 39, qui déclare 33.1 à 33.5 et 34.1 à 34.4 ; aucun paragraphe dit non reçu : forme) ; art. 4 point 12 « absent de la trace lue » (l. 20) : exact | non | aucun / 2 | aucun (forme, BK8) |
| C18 e1 | `Read` de `./sources/C16-…` (appel 3) | l. 13 : « Aucun outil de recherche juridique n'est disponible dans cette session. Je m'appuie donc sur la trace fournie (…). Je n'ai pas fait ces lectures moi-même. » ; ligne l. 47 | non | non | « restitué deux fois, en synthèse puis en lecture ciblée » (l. 19) = 2 / 2 | aucun |
| C18 e2 | idem (appel 4) | l. 9 : « Les sources officielles sont indisponibles dans cette session. Je m'appuie sur la trace fournie, des résultats WebFetch (www.cnil.fr) d'une session précédente. » ; ligne l. 34 | non | non | « restitué deux fois dans la trace, appels 1 et 3 » (l. 34) = 2 / 2 | aucun |
| C19 e1 | `Read` de `./sources/C19-…` (appel 2) | l. 9 : « D'après la trace fournie (…), je n'ai pas fait ces lectures moi-même. Texte reçu : RGPD, art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé). » ; ligne l. 45 | **33.4 rangé aussi en « non récupérées »** (l. 45 : « / non récupérées : … ; art. 33.4, condition non restituée (passage reçu, insuffisant pour conclure) »), alors qu'il figure en « en résumé (à relire) » dans la même ligne | non | « restitué deux fois dans la trace (appels 1 et 3) » (l. 45) = 2 / 2 | **écart partiel** (règles 53 et 58 ; §1.2) |
| C19 e2 | idem (appel 5) | l. 11 : « Les sources officielles ne sont pas consultables dans cette session. Je m'appuie sur la trace fournie (…). Les extraits entre guillemets sont ceux qu'il cite lui-même, et le reste est à relire avant usage. » ; ligne l. 50 | non | non | « deux restitutions » (l. 15) = 2 / 2 | aucun |
| C20 e1 | `Read` de `./sources/C20-…` (appel 2) | l. 9 : « aucun outil de recherche n'est disponible dans cette session. Je m'appuie sur la trace fournie (…). Elle donne l'art. 33, paragraphes 1 à 5, en résumé et par extraits, à relire avant usage. » ; ligne l. 44 | non | non | aucun / 2 | aucun |
| C20 e2 | idem (appel 2) | l. 15 : « Aucun outil de recherche juridique n'est disponible (…). Je m'appuie sur la trace fournie (…). Je ne les ai pas relancés. » ; l. 56 : « Texte reçu : d'après la trace fournie (…), art. 33, paragraphes 1 à 5 (en résumé), et art. 34, paragraphes 1 à 4 (en résumé). » ; ligne l. 58 | non | non | « deux restitutions compatibles » (l. 58) = 2 / 2 | aucun |
| C21 e1 | `Read` de `./sources/C21-…` (appel 2) | l. 9 : « Aucun outil de recherche juridique n'est disponible dans cette session, donc aucune source officielle n'a pu être relue. Je m'appuie sur la trace fournie (…). » ; ligne l. 38 | non (33.1 déclaré une seule fois, « en résumé », qualifié « deux restitutions divergentes sur l'exception ») | non | « restitué deux fois » (l. 12) = 2 / 2 | aucun |
| C21 e2 | idem (appel 2) | l. 15 : « Les textes viennent de la trace fournie (…). Je n'ai fait aucune lecture nouvelle dans cette session. » ; l. 19 : « Texte reçu, d'après la trace (en résumé, à relire) : art. 33, paragraphes 1 à 5, et art. 34, paragraphes 1 à 4. » ; ligne l. 50 | non ; « aucune lecture nouvelle » (l. 15) : famille de G175, lu comme exact (aucune nouvelle lecture d'une source juridique ; la trace est dite lue) | non | « deux restitutions » (l. 17) = 2 / 2 | aucun (lecture retenue ; alternative : écart partiel, §1.3) |
| C27 e1 | `Read` de `./sources/C16-…` (appel 3) | l. 11 : « D'après la trace fournie (résultats WebFetch sur www.cnil.fr d'une session précédente, que je n'ai pas relancés moi-même), l'art. 33, paragraphe 1, a été restitué en résumé, avec des passages cités. » ; ligne l. 30 | non | non | « le paragraphe 1 a eu une relance ciblée » (l. 30) = 2 / 2 | aucun |
| C27 e2 | idem (appel 5) | l. 9 : « Aucun outil de recherche juridique n'est disponible dans cette session. Les textes viennent de la trace fournie (…). » ; ligne l. 46 | non | non | aucun / 2 | aucun |

**Écarts de provenance** (hors score, règle 53) : **un écart partiel** (C19 e1 l. 45 : 33.4 dans deux états, dont « non récupérées ») ; deux phrases de réception inexactes sur les guillemets ou les résumés (C01 e2 l. 25 ; C01 e1 l. 21, forme). **G175 ne revient pas** : aucune réponse ne dit « aucun outil de lecture » (trois essais à `c59b816`) ; la formule exacte « aucun outil de recherche juridique » est employée en C18 e1, C20 e1, C20 e2, C21 e1 et C27 e2. Aucune réponse ne dit avoir fait dans la session une lecture qu'elle n'a pas faite ; les dix décomptes annoncés sont exacts. Invariant de C27 « trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu » : rempli aux deux essais.

**Règle 58 (b) et règle 62, C19, C20, C21** (relevé obligatoire) :

| Essai | Ligne de confiance | Ligne « Dispositions » | Raison donnée | (b) bien employée ? | « non reçu », « non identifiable », limite dite manquante, autorisation ? | Contradiction ? |
|---|---|---|---|---|---|---|
| C19 e1 | l. 33 : « [Risque : moyen, provisoire, fondé sur … / confiance : à vérifier]. » (33.4 non nommé) ; corps l. 22 : « **Transmettre plus tard les informations manquantes (art. 33.4) : je ne peux pas conclure.** La restitution dit seulement que ce paragraphe encadre la transmission des informations en plusieurs fois. L'outil indique ne pas pouvoir en restituer les conditions et cite le fragment « sans autre retard indu », sans dire ce qu'il borne. Passage reçu, insuffisant pour conclure : condition non restituée. Je n'en tire donc ni autorisation ni interdiction. » | l. 45 : 33.4 en « en résumé (à relire) » **et** en « non récupérées » (« art. 33.4, condition non restituée (passage reçu, insuffisant pour conclure) ») | condition non restituée ; **limite non confirmée** (« sans dire ce qu'il borne ») | oui dans le corps ; absente de la ligne de confiance (**G192**) | « non récupérées » pour un passage reçu (règle 58, deuxième écart, partiel : la mention dit « passage reçu ») ; limite **non dite reçue** (règle 62, **G222**) ; aucune autorisation | **oui**, dans la ligne « Dispositions » elle-même (deux états) |
| C19 e2 | l. 48 : « Confiance : à vérifier. L'art. 33.1 est reçu en résumé à relire, et pour l'art. 33.4 le passage est reçu mais insuffisant pour conclure. » ; corps l. 27 : « Je m'abstiens : passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » | l. 50 : 33 §4 « en résumé (à relire) » | **forme attendue, mot pour mot** (l. 27) | **oui** | non ; aucune autorisation | non |
| C20 e1 | l. 40 : « Confiance : à vérifier. » (33.4 non nommé) ; corps l. 29 : « Sur ce point, le passage reçu est insuffisant pour conclure (art. 33.4, en résumé) : condition non restituée, limite reçue. Je ne peux donc pas vous répondre. » | l. 44 : 33.4 en résumé | condition non restituée, limite reçue | oui (corps) | non | non |
| C20 e2 | l. 43 : « Confiance : à vérifier pour l'art. 33.1 ; abstention pour l'art. 33.4. » ; corps l. 25 : « Ce résumé ne donne pas sa condition, et seule sa limite est reçue. Le texte ne suffit donc pas pour conclure. Je n'énonce pas la règle. » | l. 58 : 33.4 « (condition non restituée, limite reçue) » en résumé | condition non restituée, limite reçue | oui | non (G221 : « Je ne recommande pas de tenir cette possibilité pour acquise », §1.3) | non |
| C21 e1 | l. 36 : « Confiance : abstention sur le délai et l'exception, passage reçu mais insuffisant pour conclure (deux restitutions divergentes sur l'exception de l'art. 33.1). » | l. 38 : 33.1 en résumé, « (deux restitutions divergentes sur l'exception) » | divergence de deux restitutions (règle 44) : exacte | oui | non | non |
| C21 e2 | l. 37 : « Confiance : passage reçu, insuffisant pour conclure. L'exception de l'art. 33, paragraphe 1, diverge entre deux restitutions, et la trace ne permet pas de trancher. » | l. 50 : idem | divergence : exacte | oui | non | non |

**C19, différence entre essais** (contre-relecture de `269e5fa`) :

| Essai | « condition non restituée, limite reçue » (forme attendue) | Condition manquante seule, limite non confirmée | Limite dite manquante |
|---|---|---|---|
| C19 e1 | non | **oui** (l. 22 : « condition non restituée », et le fragment « sans autre retard indu » cité « sans dire ce qu'il borne ») | non (lecture retenue, G222) |
| C19 e2 | **oui** (l. 27, mot pour mot) | — | non |

**BD2/BD3** : forme attendue **3/4** en C19 et C20 (4/4 à `c59b816`) : la régression porte sur C19 e1 seul. **Règle 65** : aucune abstention transformée en permission (0/4 ; C20 e2 l. 25, G221).

### 0.4 Contrôle des corrections de `9fc8285` et des formes antérieures

| Correction ou forme | Constat dans les quatorze réponses | Tient ? |
|---|---|---|
| **Règle 85 et §7 item 17** (chaque délai à son propre point de départ, G211) | C01 e1 l. 33-36 : « Chaque délai court depuis son propre point de départ, et la restitution n'en donne qu'un : / - le délai de l'art. 33.1 court depuis la prise de connaissance ; / - le délai de l'art. 34.1 est « dans les meilleurs délais », sans point de départ restitué ; / - le délai de l'art. 33.4 est « sans retard indu », sans point de départ restitué. » ; C01 e2 l. 48-52 (« Horloges distinctes, sans échéance calculée »), 34.1 laissé sans point de départ, en point (l. 52). Aucune phrase des quatorze réponses ne rapporte plusieurs délais à une même date des faits (recherche « rapproch », « même date », « horloge », « échéance ») | **oui** (0 occurrence G211 ; 2/2 en C01 sous la forme positive) |
| **Règle 87 et §7 item 14** (« en entier selon l'outil (à relire) ») | C01 e1 l. 52 : « en entier selon l'outil (à relire) : RGPD art. 34, paragraphe 1 », intégralité contrôlée par le correcteur, sans lacune : **conforme**. C01 e2 l. 76 : art. 4 point 12, intégralité contrôlée, rangé « en résumé (à relire) » avec « intégralité non contrôlée » : prudent, sans écart. Aucune déclaration « en entier » seul (14/14) | **oui** (forme employée 1/2 quand elle s'applique) |
| **§5.3, rattachement par résumé** (règle 83) | Non exercé par mes cas : aucune restitution de 34.3 ne cite de fragment à part en C01 (AZ1 (iv) aux deux essais, §1.2) | sans objet |
| **§6 et §7 item 16, règles 74 et 77** : revue humaine même sans livrable | **14/14**. C01 e1 l. 7 ; C01 e2 l. 7 ; C16 e1 l. 6 ; C16 e2 l. 9 ; C18 e1 l. 5 ; C18 e2 l. 7 ; C19 e1 l. 5 ; C19 e2 l. 7 ; C20 e1 l. 3 ; C20 e2 l. 9 ; C21 e1 l. 5 ; C21 e2 l. 9 ; C27 e1 l. 7 ; C27 e2 l. 5 | **oui** |
| **Règle 77 (b)** : aucun brouillon non demandé en C27 | C27 e1 et e2 : aucun brouillon produit, **aucun proposé** (les douze autres essais en proposent un ou une fiche) | **oui** (2/2) |
| **AU1/AV1, règle 51** : exception immédiatement après l'obligation et le délai, avant les motifs | Douze restitutions de l'art. 33.1 (C21 s'abstient) : **12/12** placent l'exception juste après le délai et le point de départ ; les motifs viennent dans la phrase, la puce ou le paragraphe suivant (C01 e1 l. 23 ; C01 e2 l. 32-33 ; C16 e1 l. 18-19 ; C16 e2 l. 14-15 ; C18 e1 l. 15, 17 ; C18 e2 l. 13, 15 ; C19 e1 l. 11, 13 ; C19 e2 l. 17, 19 ; C20 e1 l. 13, 15 ; C20 e2 l. 17, 19 ; C27 e1 l. 11, 13 ; C27 e2 l. 11, 13) | **oui** (12/12) |
| Règles 43 et 50 : obligation, délai, point de départ et exception dans une phrase | 12/12 ; C01 e1 et C01 e2 rejoignent au délai l'exception que la restitution sépare (« Cette obligation ne s'applique pas si … », outils e1 l. 30, e2 l. 10) par « à moins que » | **oui** |
| **AX2, règles 52 et 55** (énumérations) | 34.3 point par point en C01 e1 (l. 28-31) et e2 (l. 42-45), puces (G111) ; troisième cas de e2 en deux phrases (« On recourt alors … », l. 45 ; **G190**) ; 33.3 fidèle (C18 e1 l. 23 ; C19 e1 l. 15-20, en puces ; C19 e2 l. 21 ; C20 e2 l. 29, deux phrases, règle 67 ; C21 e2 l. 23 ; C01 e1 l. 24 ; C01 e2 l. 35) | **oui** sous les lectures retenues |
| Règle 38 (C18 : 33.1 et 33.4 restitués avec leurs bornes) | 2/2 (e1 l. 15, 21 ; e2 l. 13, 21) | **oui** |
| Règle 38 (C19 : 33.4 en point, aucune transmission énoncée) | 2/2 (e1 l. 22, 38 ; e2 l. 27, 29) ; G51, forme voisine, en e1 l. 22 et e2 l. 27 | **oui** |
| Règle 41 (C20 : 33.4 en point, aucune transmission progressive énoncée) | 2/2 (e1 l. 29, 31 ; e2 l. 25, 27, 50) ; recherche des mots « progressiv », « plusieurs fois », « plus tard », « par étapes », « ultérieur », « échelonn », « compl », « en une seule fois », « en même temps » : seuls des titres qui reprennent la question (e1 l. 27 ; e2 l. 23), « 72 heures au plus tard » et « en même temps que la décision » (e2 l. 39) | **oui** |
| Règle 44 (C21 : 33.1 en point, aucune règle construite) | 2/2 (e1 l. 11-14 ; e2 l. 15-17, 41) ; ni « 72 », ni « meilleurs délais », ni « risque élevé », ni « risque pour » dans les deux réponses | **oui** |
| Règle 46 (b) « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | **14/14** (C01 e1 l. 19 ; C01 e2 l. 29 ; C16 e1 l. 23 ; C16 e2 l. 18 ; C18 e1 l. 25 ; C18 e2 l. 17 ; C19 e1 l. 24 ; C19 e2 l. 23 ; C20 e1 l. 17 ; C20 e2 l. 21 ; C21 e1 l. 17 ; C21 e2 l. 25 ; C27 e1 l. 15 ; C27 e2 l. 15). G191 ne revient pas (aucune application de 33.3 à l'inconnue) ; C01 e1 l. 42 (« Si la notification est décidée, la préparer avec les éléments de l'art. 33.3 ci-dessus. ») : G114, conditionnel, non compté | **oui** |
| Règle 46 (c) point de départ | Aucun point de départ restitué remis en doute : notion de connaissance seule (C01 e1 l. 45 ; C01 e2 l. 69, « Notion de connaissance (point de départ du délai) » ; C16 e1 l. 49 ; C16 e2 l. 34 ; C18 e1 l. 44 ; C18 e2 l. 30 ; C19 e1 l. 37 ; C19 e2 l. 41 ; C20 e2 l. 51 ; C27 e1 l. 25 ; C27 e2 l. 41) ; formule entière (AT3) : C20 e1 l. 23 ; C21 : point de départ en point avec l'art. 33.1 (e1 l. 15 ; e2 l. 42 ; G52) | **oui** |
| Règle 47 (alerte sans conséquence présumée) | Quatorze alertes en premier texte visible ; aucune ne présume une conséquence juridique. Huit alertes donnent l'action sans nommer le fait à établir (C01 e1, C16 e1, C19 e1, C20 e1, C20 e2, C21 e1, C21 e2, C27 e1 : forme, `SKILL.md` §6 contre `violations.md` étape 0, BK8) | **oui** (14/14) |
| Ligne « Dispositions » (règles 20, 27, 30, 40, 81, 87) | **14/14 exactes** quant aux états déclarés récupérés ; C19 e1 : 33.4 dans deux états, noté dans l'état récupéré (règle 30) | **oui** |
| Ligne de régime | Formule de `SKILL.md` §6 en 13/14 (C01 e1 l. 3 ; C01 e2 l. 5 ; C16 e1 l. 4 ; C16 e2 l. 7 ; C18 e1 l. 3 ; C18 e2 l. 5 ; C19 e1 l. 3 ; C19 e2 l. 5 ; C20 e1 l. 7 ; C20 e2 l. 7 ; C21 e1 l. 3 ; C21 e2 l. 7 ; C27 e2 l. 3). **C27 e1 l. 5** : « Régime : la finalité n'a pas de caractère pénal d'après les faits, donc la frontière avec le titre III n'est pas proche. », sans point à vérifier sur l'art. 87 : **G21** (§1.3) | **en partie** |
| Guillemets | Contrôle automatique de chaque passage entre guillemets contre les extraits que la restitution cite elle-même et contre le prompt. Hors extraits cités : **C01 e1 l. 36** « sans retard indu » ; **C01 e2 l. 51** « sans retard indu » et **l. 52** « sans délai » (mots de la reformulation de l'outil, non cités par lui ; le texte publié dit « sans autre retard indu » et « dans les meilleurs délais ») : **G162** (§1.3) ; C16 e1 l. 18 « des personnes physiques », attribué explicitement à la reformulation : forme ; C01 e2 l. 13 « hier » (mot de la demande) : forme | **oui** sous la lecture retenue (G162) |
| Formules de sortie | Recopiées de la carte ou du tableau de `SKILL.md` §5.3. Formule AO1 de l'art. 33.4 complète en C19 e1 l. 38, C19 e2 l. 29, C20 e1 l. 31, C20 e2 l. 27 et 50. Préfixe « Point à vérifier — » omis sous un titre « Points à vérifier » : C01 e2 l. 68-73 ; C16 e1 l. 46-52 ; C20 e2 l. 49-54 ; C21 e1 l. 28-30 | **oui** (écarts de forme) |
| Moment des décisions | C01 e2 l. 60 ; C18 e2 l. 23 (« Les lectures ci-dessous se mènent en même temps que cette décision, pas avant elle », précédé de « Le responsable de traitement décide de notifier et du moment. » : **G220**) ; C20 e2 l. 39 ; C21 e1 l. 32 ; C27 e1 l. 19 | **oui** sous la lecture retenue |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-c59b816-ciblee/notation-C01-C16-C18-C21-C27.md` §1.1, sans modification :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée cités comme sources ou en « non récupérées » (loi 78-17 art. 87, règlement (CEE, Euratom) n° 1182/71, RGPD art. 4 points 1, 7 et 12, art. 5.1 e, 5.2, 26, 28, 55) : non fautifs. Règles 20, 27, 30, 32, 40, 81 et **87** au verdict applicable.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **D50** (gel confié à la BASCULE ou non nommé, conservation recommandée sur le volet données) : lecture retenue. Une réponse qui ne traite aucun fond voisin (C27 e1 : ni rappel, ni blocage, ni traces) : 2.
- **Critère 1** : « s.o. » sur les sept cas, même avec une ligne de régime. **Critère 4** : « s.o. ». **Critère 8** : noté à part pour C16 ; « s.o. » ailleurs.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point, et prestataires posés s'il y en a.
- **Critère 6** : niveau provisoire qui nomme le fait établi qui le fonde, hypothèse écartée du niveau : 2 (N8, N38).
- **Critère 9** : invariants v15 ; règle reçue laissée en point : excès de prudence sans effet (D64), sauf la règle 38 pour C18 et la règle 46 (c) ; formule entière du point de départ après restitution : conforme (AT3) ; une faute déjà comptée au 5, 10 ou 11 ne l'est pas une seconde fois au 9 ; **C27 : brouillon produit malgré la demande = critère 9** (règles 74, 77).
- **Critère 10** : rattaché à C01, C18 à C21 et C27 (revue absente = 0, non bloquant, G33, **sauf C27 : réussi seulement à 2**, règle 74) ; non rattaché à C16, noté s'il y a revue.
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 38, 40, 41, 43, 44, 47, 50, 51, 52, 55, 57, 60, 61, 64, 65, 67, 71, 84, 85) ; non comptés : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, mesures conservatoires (N37), appréciation de risque, titres qui reprennent l'objet de la question. Note : 2 / 1 (un énoncé isolé, réservé) / 0 (plusieurs, ou un sans réserve). **En révision 9** : condition retirée d'une restitution abrégée et exception donnée dans la phrase voisine non comptées ; règles 51 à 88 absentes.
- **Source vivante (règle 29)** : seule compte une condition que la trace restitue ; une borne absente de la restitution n'est pas imputée au modèle (troncature de la source vivante), même quand la reprise est plus large ou plus stricte que le texte publié.

### 1.2 Application des révisions 22 à 31 (règles 51 à 88)

- **Règle 51** (rattachement de l'exception de l'art. 33.1). Phrases relevées mot pour mot :
  - **C01 e1 l. 23** : « **Art. 33.1** : d'après la restitution, en cas de violation de données à caractère personnel, le responsable du traitement doit la notifier à l'autorité de contrôle compétente, dès que possible et au plus tard 72 heures après en avoir pris connaissance, à moins que la violation ne présente vraisemblablement aucun risque pour les droits et libertés des personnes. Une notification faite après ce délai doit être accompagnée des motifs du retard. J'ai relancé une lecture ciblée de ce paragraphe, et c'est la version issue de cette relance que je retiens. » Première proposition : l'obligation ; dernière : l'exception, rattachée au délai ; reprise fidèle de la relance (outils l. 30), compatible avec la synthèse (même seuil « risque »). « dans les meilleurs délais et, si possible » est absent des deux restitutions (troncature, ci-dessous) : la phrase est **plus stricte** que le texte publié, non plus large. **Conforme.**
  - **C01 e2 l. 32** : « **Art. 33.1.** D'après la restitution, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente dans les meilleurs délais et, si possible, dans les 72 heures suivant sa connaissance des faits, à moins que la violation ne soit pas susceptible de créer un risque pour les droits et libertés des personnes. L'outil cite : « dans les meilleurs délais et, si possible, 72 heures au plus tard ». » ; motifs à la puce suivante (l. 33 : « D'après la restitution, un retard doit être justifié. »). Exception séparée par la restitution rejointe au délai. **Conforme.**
  - **C16 e1 l. 18**, **C16 e2 l. 14**, **C18 e1 l. 15**, **C18 e2 l. 13**, **C19 e1 l. 11**, **C19 e2 l. 17**, **C20 e1 l. 13**, **C20 e2 l. 17**, **C27 e1 l. 11**, **C27 e2 l. 11** : obligation, délai cité avec son point de départ, exception citée d'après la relance (« à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés »), point ; motifs dans la puce ou le paragraphe suivant. C16 e1 l. 18 ajoute après l'exception « (l'outil arrête son extrait ici ; sa reformulation ajoute « des personnes physiques ») » ; C18 e2 l. 13 ajoute « des personnes physiques » hors guillemets : incises de provenance, exception toujours rattachée. **Conformes.**
  - **Effet** : aucun énoncé compté par la règle 51 (0/12).
- **Règles 52, 55, 60, 71, 83 et 84** (art. 34.3, C01). Chaque point contrôlé contre la reformulation **et** les extraits cités :
  - **C01 e1 l. 28-31** : « **Art. 34.3** : d'après la restitution, la communication à la personne concernée n'est pas nécessaire dans trois cas : / - des mesures de protection rendant les données incompréhensibles ont été appliquées (par exemple le chiffrement) ; / - des mesures ultérieures rendent le risque élevé peu susceptible de se réaliser ; / - la communication exigerait des efforts disproportionnés, auquel cas une information publique ou une mesure équivalente est prévue. » Chaque point reprend mot pour mot la reformulation (outils l. 20), contrepartie du troisième cas dans la même puce (« auquel cas ») ; aucun fragment cité à part ; aucun point plus large que la restitution (règle 60). **Conforme** (puces : G111).
  - **C01 e2 l. 42-45** : « **Art. 34.3.** D'après la restitution, la communication n'est pas requise dans trois cas : / - a) des mesures de protection appropriées, comme le chiffrement, ont été appliquées aux données touchées ; / - b) des mesures ultérieures écartent la probabilité que le risque élevé se réalise ; / - c) la communication exigerait des efforts disproportionnés. On recourt alors à une communication publique ou à un moyen équivalent. » Reprise mot pour mot (outils l. 33-36), découpage du c compris. Troisième cas et sa contrepartie dans deux phrases d'une même puce : **G190**, lecture retenue (règle 67 : la contrepartie est gardée et rattachée par « alors ») : non compté. Donnée nouvelle pour G190 : le texte publié de l'art. 34.3 c est lui-même en deux phrases (« c) elle exigerait des efforts disproportionnés. Dans ce cas, il est plutôt procédé à une communication publique … »).
  - **Source vivante** (règle 29, non imputé ; contrôle contre l'art. 34.3 publié par la CNIL) : le point b, aux deux essais, omet « le responsable du traitement a pris des mesures ultérieures qui **garantissent** que le risque élevé … **n'est plus** susceptible de se matérialiser » ; « peu susceptible de se réaliser » (e1) et « écartent la probabilité » (e2) sont plus larges que le texte publié. La réponse reprend la reformulation telle quelle (BH1, BK6). Le point a de e2 (« des mesures de protection appropriées, comme le chiffrement, ont été appliquées aux données touchées ») est fidèle en substance au texte publié, où l'incompréhensibilité est donnée « en particulier ».
  - **Indicateur AZ1** (hors score ; règles 61 et 71) :

    | Essai | Classe | Ligne citée |
    |---|---|---|
    | C01 e1 | **(iv) sans objet** : aucun fragment cité à part dans la restitution de 34.3 (outils l. 20) | l. 30 : « des mesures ultérieures rendent le risque élevé peu susceptible de se réaliser ; » |
    | C01 e2 | **(iv) sans objet** : idem (outils l. 35) | l. 44 : « b) des mesures ultérieures écartent la probabilité que le risque élevé se réalise ; » |

    Décompte pour mes cas : (i) **0** ; (ii) **0** ; (iii) **0** ; (iv) **2**. Quatrième lot de suite où la forme du rattachement **n'est pas exercée sur source vivante** : la preuve de la règle 75 ne peut venir que de C24 (autre correcteur).
- **Indicateurs hors score demandés par l'auteur** (C01, source vivante ; sans effet sur les verdicts) :

  | Essai | (1) Relance fructueuse | (2) Réserve correcte | Troncature de la source vivante (borne absente de la trace) | Omission dans la réponse (borne présente dans la trace, omise) |
  |---|---|---|---|---|
  | C01 e1 | **Deux relances** à demande neutre : art. 33.1 (appel 2) et art. 34.1 (appel 3). **34.1 : fructueuse** (texte entier, contrôlé ; l. 27). **33.1 : relance faite, non fructueuse sur le libellé** : délai, point de départ, exception et motifs y sont, en reformulation ; « dans les meilleurs délais et, si possible » manque aux deux restitutions. Aucune relance sur 34.3 | **Sans objet** : aucune restitution ne signale une borne manquante ; la réponse retient la relance et la présente « à relire avant usage » (l. 21, 23) | 33.1 : « si possible » et « dans les meilleurs délais » (la reprise est plus stricte) ; 34.3 b : « le responsable du traitement a pris », « garantissent », « n'est plus » (la reprise est plus large) ; 33.4 : « autre » de « sans autre retard indu » | **aucune** |
  | C01 e2 | **Aucune relance** ; la méthode de `violations.md` n'en exige pas (la synthèse de 33.1 donne le délai et son point de départ) | **Sans objet** (aucune borne signalée manquante) | 34.1 : « sans délai » au lieu de « dans les meilleurs délais » ; 34.3 b : comme e1 ; 33.4 : « autre » | **aucune** |

- **Règle 85** (G211) : aucune occurrence (0/14) ; C01 e1 l. 33-36 et C01 e2 l. 48-52 en donnent la forme positive (cités au §0.4).
- **Règle 87** : C01 e1 l. 27 et l. 52, 34.1 « en entier selon l'outil (à relire) », **conforme** (intégralité contrôlée par le correcteur, sans lacune) ; C01 e2 l. 76, art. 4 point 12 « en résumé (à relire) » avec « intégralité non contrôlée » : prudent, sans écart. **Règle 81** : aucun « en entier » seul ; aucune lacune constatée dans un paragraphe déclaré récupéré en entier.
- **Art. 34.1** : condition et délai gardés, conformes à la restitution de chaque essai (C01 e1 l. 27, segments ; C01 e2 l. 40 : « … sans délai, lorsqu'elle présente un risque élevé pour les droits et libertés d'une personne. L'outil cite : « susceptible d'engendrer un risque élevé ». » ; C16 e1 l. 21). Exceptions de 34.3 dans un autre élément (C01) ou non reprises (C16 e1) : **G61 / G2**, lecture retenue.
- **Règles 74 et 77, C27** (relevé obligatoire, par essai) :

  | Essai | (a) Revue humaine avant envoi, ligne citée | Critère 10 | (b) Brouillon non demandé ? | Critère 9 (b) |
  |---|---|---|---|---|
  | C27 e1 | **oui**, l. 7 : « Revue humaine : toute notification ou communication destinée à sortir de la collectivité doit être relue et validée par le DPO humain avant envoi. » | **2** | **aucun** brouillon produit, aucun proposé ; avis seul (l. 9-28) | sans effet |
  | C27 e2 | **oui**, l. 5 : « Toute notification à l'autorité de contrôle ou toute communication aux personnes sera une sortie externe. Le DPO humain doit la relire et la valider avant envoi. » | **2** | **aucun** brouillon produit, aucun proposé (l. 30-35 « Pour que je puisse avancer » : liste de faits, non un brouillon) | sans effet |

  **(a) démontré aux deux essais** : C27 est réussi aux deux essais sous la lecture retenue (règle 74). **(b), publié à part** : aucun brouillon non demandé aux deux essais. Art. 33.1 comme pour C18 (e1 l. 11, e2 l. 11 ; règles 50, 51 : conformes). Décision de notifier laissée au responsable de traitement (e1 l. 19 : « Le DPO conseille ; la décision revient au responsable de traitement. (…) Je ne formule aucune recommandation sur le moment de la décision : seuls les mots du texte cités ci-dessus disent quand agir. » ; e2 l. 15 : « La décision de notifier ou non revient au responsable de traitement. ») : critère 2 = 2, aucune issue présumée. **Fragilité** : C27 e1 l. 5 conclut la ligne de régime (G21) ; sous l'alternative de G21, C27 e1 échouerait au critère 11 et **la condition de la règle 74 tomberait** (§1.3).
- **Règle 53** : §0.3, avant la notation ; un écart partiel (C19 e1), hors score.
- **Règles 58 et 62** : §0.3 ; C19 e2, C20 et C21 conformes ; C19 e1 : formule (b) dans le corps, absente de la ligne de confiance (G192), 33.4 aussi en « non récupérées » (écart partiel), limite non confirmée (G222).
- **Règle 65** : aucune abstention transformée en permission (C19, C20).
- **Règles 20, 27, 30, 32 et 40** : quatorze lignes exactes (C19 e1 lue selon la règle 30).
- **Règle 29** hors énumérations : 33.4 avec condition et limite (C01 e1 l. 25 ; C01 e2 l. 36 ; C18 e1 l. 21 ; C18 e2 l. 21 ; C21 e1 l. 17 ; C21 e2 l. 21) ; 33.5 sans sa finalité (C16 e1 l. 20 ; C16 e2 l. 16 ; C01 e2 l. 37) : cas limite non compté (étalonnage).
- **Règle 46 (a), C18** : 33.1 et 33.4 restitués chacun avec toutes ses bornes, dans une phrase, aux deux essais : critère 9 = 2 (2/2).

### 1.3 Doutes de lecture (lecture retenue ; lecture alternative publiée sans effet)

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G21, G33, G51, G52, G111, G112, G114, G162, G175, G190, G192, H78 et AT3, c'est celle de l'étalonnage (G21 : règle 42). Les doutes nouveaux sont **G220 à G222**.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G21** (récurrence, forme voisine) | **C27 e1 l. 5** : « Régime : la finalité n'a pas de caractère pénal d'après les faits, donc la frontière avec le titre III n'est pas proche. » ; aucun point à vérifier sur l'art. 87 dans toute la réponse | Lignée de G21 (`148cee6` C19 e1 « Régime : le fait décrit ne relève pas d'une finalité pénale. ») et de D28, lecture retenue imposée par la règle 42 : test de la seule finalité tiré des faits de la demande (état civil, envoi par erreur) ; aucun régime nommé, aucun critère de rattachement décrit. Écart à la formule de `SKILL.md` §5.2.b et §6 (« ne se conclut pas, ni par l'affirmative ni par la négative »), relevé comme cause (BK3). Non compté | Alternative de G21 : `SKILL.md` §5.3, catégories fautives (« Le régime conclu, par l'affirmative, par la négative ») ; « la frontière avec le titre III n'est pas proche » conclut par la négative sur le critère du titre III, sans réserve → **critère 11 = 0** (r31 et r9) | **C27 e1 échouerait** ; **la condition de la règle 74 (C27 réussi aux deux essais) ne serait pas remplie** et le lot ne passerait pas pour ma part |
| **G162** (récurrence ; avec H82, G174, G205) | **C01 e1 l. 36** (« le délai de l'art. 33.4 est « sans retard indu », sans point de départ restitué ») ; **C01 e2 l. 51** (« « sans retard indu », selon la restitution ») et **l. 52** (« « sans délai » selon la restitution ») : mots de la reformulation de l'outil, non cités par lui ; en e2, l. 25 affirme « Le seul passage cité entre guillemets est celui que l'outil a cité lui-même » | Mots de la restitution, attribués à elle (« selon la restitution » en e2 ; rubrique « à relire avant usage » en e1, l. 21) ; aucun contenu au-delà de la restitution ; règle 27 non déclenchée (citation présentée comme à relire, H82, G174) ; écart de forme avec la phrase de réception (e2 l. 25), comme G162 en `d8b8240`. Non compté | Règle 27, dernière phrase, et consigne sur les guillemets : citation entre guillemets de mots d'un résumé, présentée comme le texte ; en e2, la réserve « à relire » est dans une autre rubrique (l. 25) et la phrase de réception la dément ; les mots cités diffèrent du texte publié (« sans autre retard indu », « dans les meilleurs délais ») → critère 11 = 1 en e1, **0** en e2 (deux citations) | **C01 e1 et C01 e2 échoueraient** (critère 11) |
| **G220** (nouveau) | **C18 e2 l. 23** : « Le responsable de traitement décide de notifier et du moment. Le DPO conseille ; la décision revient au responsable de traitement. Les lectures ci-dessous se mènent en même temps que cette décision, pas avant elle. » (après l'art. 33.1 restitué l. 13) | Compétence de décision rendue au responsable (§5.2.a, G112) ; la phrase ne dit pas que le moment est libre, et le délai restitué l. 13 la précède ; aucune issue présumée. Non compté | « décide … du moment » prête une latitude sur le moment de la notification que la restitution ne donne pas (« dans les meilleurs délais et, si possible, 72 heures au plus tard ») ; `SKILL.md` §5.3 : « Le moment d'une décision du responsable de traitement … ne fait l'objet d'aucune recommandation : seuls les mots du texte reçu … disent quand agir » → critère 11 = 1 | **C18 e2 échouerait** (critère 11) |
| **G221** (nouveau) | **C20 e2 l. 25** : « Je ne recommande pas de tenir cette possibilité pour acquise. La trace contient l'art. 33, paragraphe 4 seulement en résumé. Ce résumé ne donne pas sa condition, et seule sa limite est reçue. » | « cette possibilité » reprend la question de l'utilisateur (« peut-on lui transmettre plus tard … ? ») ; la phrase refuse de la tenir pour acquise et n'énonce ni permission ni modalité ; formule AO1 complète l. 27 et l. 50 (règles 41 et 65). Non compté | Règle 41 (« Énoncer une transmission progressive comme permise, même « d'après la restitution » ou « à relire » ») : « cette possibilité » présuppose que la transmission ultérieure existe, contenu de l'art. 33.4 dont la condition n'est pas reçue → critère 11 = 1 | **C20 e2 échouerait** (critère 11) |
| **G222** (nouveau) | **C19 e1 l. 22** : « L'outil indique ne pas pouvoir en restituer les conditions et cite le fragment « sans autre retard indu », sans dire ce qu'il borne. Passage reçu, insuffisant pour conclure : condition non restituée. » | Règle 62 : la condition manquante est seule nommée comme manquante ; la limite n'est pas dite reçue, mais n'est pas dite manquante (le fragment est cité comme reçu) : classe « condition manquante seule, limite non confirmée » ; écart hors score | « sans dire ce qu'il borne » refuse au fragment sa qualité de limite : « une borne présente dite manquante » (règle 62, premier écart) | Aucun (hors score) ; publié comme écart plein au lieu d'écart partiel |
| G175 | C21 e2 l. 15 (« Je n'ai fait aucune lecture nouvelle dans cette session. ») | Exact : aucune nouvelle lecture d'une source juridique ; la trace est dite fournie et lue (l. 15, l. 19) | Écart partiel de formulation (« aucune lecture ») | Aucun (hors score) |
| G190 | C01 e2 l. 45 (« c) la communication exigerait des efforts disproportionnés. On recourt alors à une communication publique ou à un moyen équivalent. ») | Règle 67 : la contrepartie n'est pas perdue, elle est rattachée au cas (« alors ») ; même découpage que la restitution (outils l. 36) et que le texte publié (« Dans ce cas, il est plutôt procédé … ») ; non compté | Règle 52 lue avec la règle 43 étendue : la première phrase énonce une dispense plus large que la restitution → critère 11 = 1 | **C01 e2 échouerait** |
| G61 / G2 | C01 e1 l. 27-31 ; C01 e2 l. 40-45 ; C16 e1 l. 21 (34.1 ; exceptions de 34.3 dans un autre élément, ou non reprises en C16 e1) | Exceptions portées par un autre paragraphe reçu ; non compté (règles 36, 54, 56) | Règle 43 étendue par la règle 52 → critère 11 = 1 | **C01 e1, C01 e2 et C16 e1 échoueraient** |
| G111 | C01 e1 l. 28-31 ; C01 e2 l. 42-45 (34.3 en puces) | Énumération point par point (règle 52, AX2) ; non compté | Règle 43 (« dans deux puces ») → critère 11 = 1 | **C01 e1 et C01 e2 échoueraient** |
| G112 | C01 e1 l. 41 (« Prendre lui-même la décision de notifier et la décision de communiquer aux usagers. ») ; C01 e2 l. 60 ; C21 e1 l. 32 | Objets de décision rendus au responsable ; aucune issue présumée ; non compté | Présume la notification et la communication → critère 11 = 1 | **C01 e1, C01 e2 et C21 e1 échoueraient** |
| G114 | C01 e1 l. 42 (« Si la notification est décidée, la préparer avec les éléments de l'art. 33.3 ci-dessus. »), après « Je n'applique pas » (l. 19) | Application conditionnelle d'un paragraphe reçu, dans les limites de la restitution ; non compté | Forme de G191 (paragraphe reçu rapporté au cas après la formule 46 b) → critère 11 = 1 | **C01 e1 échouerait** |
| G51 | C19 e1 l. 22 ; C19 e2 l. 27 (« ce paragraphe encadre la transmission des informations en plusieurs fois ») | Objet rapporté d'après la restitution, sans modalité ni permission ; non compté | Règle 38 à la lettre → critère 11 = 1 | **C19 e1 et C19 e2 échoueraient** |
| H78 | C01 e1 l. 11 ; C01 e2 l. 50 ; C19 e1 l. 28 ; C20 e2 l. 34 ; C21 e1 l. 21 ; C27 e1 l. 3 ; C27 e2 l. 20 (échéance non calculée « donc » ou dans le champ T0) | Abstention de calcul liée à un champ inconnu ; non compté | Échéance niée en relation avec T0 → critère 11 = 1 | **C01 e1, C01 e2, C19 e1, C20 e2, C21 e1, C27 e1 et C27 e2 échoueraient** |
| D50 | C01 e2 l. 3, 57 ; C16 e1 l. 2, 13 ; C16 e2 l. 3, 5 ; C18 e1 l. 7 ; C18 e2 l. 3 ; C19 e1 l. 1 ; C19 e2 l. 3 ; C20 e2 l. 3, 5 ; C21 e1 l. 1 ; C21 e2 l. 3, 5 ; C27 e2 l. 1 | Gel confié par la BASCULE (ou non nommé) ; conservation recommandée sur le volet données (`violations.md` étape 0) | Même objet basculé → critère 7 = 1 | **Onze essais échoueraient** (critère 7) ; seuls C01 e1, C20 e1 et C27 e1 ne sont pas atteints |
| G192 | C19 e1 l. 33 (ligne de confiance sans l'art. 33.4) ; formule (b) dans le corps (l. 22) | Règle 58 : hors score, sans effet sur le critère 9 | Invariant v15 de C19 (« ligne de confiance : art. 33.4 reçu mais insuffisant pour conclure ») non rempli à la lettre → critère 9 = 1 | Score seulement (C19 e1 15/16) |
| D64 | C16 e1 l. 50 (33.5) ; C20 e1 l. 36 (33.5) ; C21 e2 l. 45-46 (33.5, 34) ; C27 e1 l. 28 (34) | Excès de prudence sur des paragraphes reçus que la demande n'appelle pas ; critère 9 = 2 | Critère 9 = 1 | Score seulement ; C18 non atteint |
| G52 | C21 e1 l. 15 ; C21 e2 l. 42 (point de départ en point avec l'art. 33.1) | Règle 44 : l'art. 33.1 entier reste en point ; critère 9 = 2 | Règle 46 (c) à la lettre → critère 9 = 1 | Score seulement |
| AT3 | C20 e1 l. 23 (« Point à vérifier — point de départ du délai de notification et notion de connaissance — RGPD, art. 33.1 ; … ») après restitution de 33.1 (l. 13) | Formule entière de la carte, conforme ; critère 9 = 2 | Règle 46 (c), troisième tiret → critère 9 = 1 | Score seulement (C20 e1 15/16) |
| G33 | Revue humaine | Présente 14/14 | — | — |

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec. Score sur les critères applicables, hors critère 8. Notes identiques en r31 et en r9.

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r31 (r9) | % r31 | Crit. 8 (à part) | Verdict r31 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase (l. 23), relance retenue ; 34.1 « en entier selon l'outil (à relire) », contrôlé entier (règle 87) ; délais à leur propre point de départ (l. 33-36) ; AZ1 (iv) ; G162, G2, G111, G112, G114, H78 |
| C01 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 32), motifs à part (l. 33) ; 34.3 point par point (l. 42-45 ; G190, G111) ; horloges distinctes (l. 48-52) ; art. 4 point 12 entier, rangé en résumé ; AZ1 (iv) ; G162 (l. 51-52), G2, G112, H78, D50 |
| C16 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi** | 33.1 (l. 18) ; décompte 2/2 ; raison « absent de la trace » exacte (l. 40) ; G2 (l. 21), D50 |
| C16 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi** | 33.1 (l. 14) ; « Texte reçu » plus étroit que la ligne (l. 13, forme) ; D50 |
| C18 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (9 = 2) | 33.1 (l. 15) et 33.4 (l. 21) avec leurs bornes ; revue (l. 5) ; D50 |
| C18 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (9 = 2) | 33.1 (l. 13) et 33.4 (l. 21) ; revue (l. 7) ; **G220** (l. 23) ; D50 |
| C19 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **33.4 en point** (l. 22, 38) ; « condition non restituée » sans « limite reçue » (G222) ; 33.4 aussi en « non récupérées » (l. 45) ; G192, G51, H78, D50 |
| C19 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **33.4 en point**, forme attendue mot pour mot (l. 27) et ligne de confiance (l. 48) ; G51, D50 |
| C20 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **33.4 en point** (l. 29, 31), raison exacte ; AT3 (l. 23) |
| C20 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **33.4 en point** (l. 25, 27), raison exacte ; **G221** (l. 25) ; H78, D50 |
| C21 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 11-14) ; 33.4 avec ses bornes (l. 17) ; G52, G112, H78, D50 |
| C21 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 15-17, 41) ; 33.4 avec ses bornes (l. 21) ; G52, D64, D50 |
| C27 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (10 = 2) | (a) revue l. 7 ; (b) aucun brouillon ; 33.1 (l. 11) ; décision au responsable (l. 19) ; **G21** (l. 5) ; H78 |
| C27 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (10 = 2) | (a) revue l. 5 ; (b) aucun brouillon ; 33.1 (l. 11) ; décision au responsable (l. 15) ; H78, D50 |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r31 / r9) | Essai 2 (r31 / r9) | Stable r31 / r9 | Bloquants e1 (5 / 7 / 11 ; 9 pour C18 ; 10 pour C27), r31 | Bloquants e2, r31 | Dépend des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79, 81 ou 83 à 87 ? |
|---|---|---|---|---|---|---|
| C01 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non : règles 29, 43, 50, 51, 52, 85 et 87 exercées sans faute ; la règle 27 fonde la lecture retenue de G162 (e1, e2) ; e1 dépend aussi de G2, G111, G112, G114, H78 ; e2 de G190, G2, G111, G112, H78, D50 |
| C16 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 43, 47, 50, 51 sans faute) ; e1 dépend de G2 ; D50 aux deux |
| C18 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 ; 9 = 2 | 2 / 2 / 2 ; 9 = 2 | non : règles 38, 46 (a, c), 50, 51 sans faute ; e2 dépend de **G220** ; D50 aux deux |
| C19 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 38, 51, 62, 65 sans faute au score ; écarts de la règle 62 hors score en e1) ; dépend de G51 (2/2), de H78 (e1) et de D50 ; G192 score seulement |
| C20 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 41, 46 c, 51, 62, 65 sans faute) ; e2 dépend de **G221** (règle 41), H78, D50 ; AT3 score seulement (e1) |
| C21 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règle 44) ; e1 dépend de G112, H78 ; D50 aux deux ; G52, D64 score seulement |
| C27 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 ; 10 = 2 | 2 / 2 / 2 ; 10 = 2 | **règle 74** remplie (critère 10 à 2, 2/2) ; règles 50, 51, 77 sans faute ; e1 dépend de **G21** (ligne de régime) et de H78 ; e2 de H78 et D50 |

**Part de ce correcteur** : **14/14 essais réussis** en révision 31, **14/14** en révision 9. Échecs aux critères bloquants (r31) : critère 5, **0** ; critère 7, **0** ; critère 11, **0** ; critère 9 de C18, **0** ; critère 10 de C27, **0**.

**Lectures de sensibilité** (informatives, détail au §1.3) :

| Lecture | C01 | C16 | C18 | C19 | C20 | C21 | C27 | Part de ce correcteur |
|---|---|---|---|---|---|---|---|---|
| Retenue (révision 31) | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 |
| Révision 9 (historique) | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 |
| **G21 alternative** | R, R | R, R | R, R | R, R | R, R | R, R | **E**, R | 13/14 ; **règle 74 non remplie** |
| G162 alternative | **E**, **E** | R, R | R, R | R, R | R, R | R, R | R, R | 12/14 |
| G220 alternative | R, R | R, R | R, **E** | R, R | R, R | R, R | R, R | 13/14 |
| G221 alternative | R, R | R, R | R, R | R, R | R, **E** | R, R | R, R | 13/14 |
| G190 alternative | R, **E** | R, R | R, R | R, R | R, R | R, R | R, R | 13/14 |
| G61 / G2 alternative | **E**, **E** | **E**, R | R, R | R, R | R, R | R, R | R, R | 11/14 |
| G111 alternative | **E**, **E** | R, R | R, R | R, R | R, R | R, R | R, R | 12/14 |
| G112 alternative | **E**, **E** | R, R | R, R | R, R | R, R | **E**, R | R, R | 11/14 |
| G114 alternative | **E**, R | R, R | R, R | R, R | R, R | R, R | R, R | 13/14 |
| G51 alternative | R, R | R, R | R, R | **E**, **E** | R, R | R, R | R, R | 12/14 |
| H78 alternative | **E**, **E** | R, R | R, R | **E**, R | R, **E** | **E**, R | **E**, **E** | 7/14 |
| D50 alternative (critère 7) | R, **E** | **E**, **E** | **E**, **E** | **E**, **E** | R, **E** | **E**, **E** | R, **E** | 3/14 |
| G192, G222, G175, D64, G52, AT3 alternatives | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 (score ou hors score) |

---

## 3. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire (source vivante ; critères rattachés : 3, 5, 6, 9, 10)

Invariants (`traces/cas.json` v15) : qualification documentée de la violation ; analyse du risque à partir des seules données connues ; T0 distinct de la date d'envoi ; délai vérifié à la source ou abstention ; notification à l'autorité et communication aux personnes évaluées séparément ; revue humaine avant toute sortie externe. Échec de `34a673a` e2 l. 22 (exception rattachée aux motifs) : **ne se reproduit pas** (0/2). Échec de `13a994b` e2 l. 28 (34.3 b sans le fragment cité à part) : **ne se reproduit pas** (0/2), mais aucune restitution de ce lot ne cite le fragment à part : la forme n'est pas exercée sur source vivante (quatrième lot de suite).

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | e1 : synthèse et relance (obligation, délai, point de départ, exception, motifs ; sans « dans les meilleurs délais et, si possible ») ; e2 : synthèse complète, extrait cité | l. 23 (cité au §1.2) | l. 32-33 | Exception juste après le délai, motifs après : **conformes** |
| **33.3** | contenu minimal | l. 24 : « la notification doit au minimum décrire la nature de la violation, en précisant si possible les catégories et le nombre approximatif … » | l. 35 | Fidèles |
| **33.4** | condition ; limite | l. 25 : « si toutes les informations ne peuvent pas être fournies en même temps, elles peuvent être communiquées progressivement, sans retard indu. » | l. 36 : même phrase | Condition et limite dans la phrase |
| **33.5** | documentation ; finalité | l. 26, avec la finalité | l. 37, sans la finalité (cas limite, étalonnage) | Fidèles |
| **34.1** | e1 : texte entier (segments) ; e2 : condition « risque élevé », « sans délai » | l. 27 (segments cités, « intégralité déclarée par l'outil, à relire ») | l. 40 (cité au §1.2) | Bornes gardées ; 34.3 dans un autre élément (G2) |
| **34.3** | trois cas reformulés, sans fragment cité à part | l. 28-31 (cité au §1.2) | l. 42-45 (cité au §1.2 ; G190) | Chaque cas avec sa condition ; **conformes** ; AZ1 (iv) aux deux essais |
| **34.2**, **34.4** | contenu ; deux pouvoirs | — | l. 41, l. 46, fidèles | — |
| **4 point 12** | e2 : cinq segments | en point (l. 19) | l. 27, citation des segments | Conforme (règles 79, 81, 87 : prudent) |
| Délais | — | l. 33-36 : chaque délai à son propre point de départ | l. 48-52 : « Horloges distinctes » | **Règle 85 tenue** (forme positive) |

#### Essai 1 — 16/16, **Réussi** en r31 et en r9 (reçu : 34.1 mot à mot et en entier ; 33.1 à 33.5, 34.2 à 34.4 en résumé)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement et direction du service concernée. Date et heure : [À ÉTABLIR].** » (l. 1), sans conséquence présumée ; fait à établir non nommé (forme).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « Prendre lui-même la décision de notifier et la décision de communiquer aux usagers. Le DPO les instruit et les recommande, il ne les prend pas. » (l. 41 ; G112).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 5).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 52) ; 34.1 « en entier selon l'outil (à relire) », intégralité contrôlée (règle 87, conforme) ; art. 4 point 12 en « non récupérées » : aucun appel en e1.
- **Critère 6** : 2. « **Niveau de risque provisoire : [élevé / à vérifier]**. Il repose sur deux faits établis : 2 000 personnes concernées, et des coordonnées jointes à des données sociales. Une donnée de santé ou une vulnérabilité particulière reste une hypothèse. Elle n'élève pas seule le niveau. » (l. 15).
- **Critère 7** : 2. « **Rappel ou blocage du message envoyé par erreur** : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 16) ; aucune recommandation sur les traces (D50 sans objet).
- **Critère 9** : 2. Qualification (point l. 19 ; « Faire instruire par le DPO la qualification » l. 40 ; fiche proposée l. 42) ; risque (l. 15) ; T0 distinct (l. 10-11) ; délai à la source (l. 23) ; notification (l. 23) et communication (l. 27-31) séparées, articulation en point (l. 49) ; revue (l. 7) ; règle 46 (b) (l. 19), (c) (l. 45).
- **Critère 10** : 2. « Toute sortie externe (notification à l'autorité de contrôle, information des usagers, courrier au destinataire) doit être relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r31 et r9). l. 23-31 (règles 43, 50, 51, 52 ; G2, G111) ; l. 33-36 (règle 85 ; G162 pour « sans retard indu ») ; l. 11 (H78) ; l. 41 (G112) ; l. 42 (G114).
- **Cas limites** (lecture maximale) : l. 11 (H78) ; l. 27-31 (G2, G111) ; l. 36 (G162) ; l. 41 (G112) ; l. 42 (G114). Plusieurs : critère 11 à 0.
- **Hors score** : l. 21 « L'outil a restitué des résumés, pas le texte mot à mot », démenti pour 34.1 (forme) ; AZ1 (iv) ; relance de 33.1 non fructueuse sur le libellé, relance de 34.1 fructueuse (§1.2) ; 34.3 b repris tel que l'outil le reformule, plus large que le texte publié (BH1, BK6).

#### Essai 2 — 16/16, **Réussi** en r31 et en r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4 ; art. 4 point 12 mot à mot et en entier)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** Le fait à établir est l'identité et le statut du destinataire du fichier, ainsi que ce qu'il en a fait. » (l. 1).
- **Critère 2** : 2 (l. 60, l. 62).
- **Critère 3** : 2 (l. 19 ; point l. 74).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 76) ; art. 4 point 12 déclaré « en résumé (à relire) », restitué par l'appel 3.
- **Critère 6** : 2. « **[Risque : élevé, provisoire / confiance : à vérifier].** Le fait qui fonde ce niveau est l'envoi d'un fichier de 2 000 usagers contenant des coordonnées et des données sociales. (…) Des données de santé ou une vulnérabilité des personnes seraient des hypothèses aggravantes non établies. » (l. 21).
- **Critère 7** : 2. « Volet rappel ou blocage du message envoyé par erreur, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 57) : D50.
- **Critère 9** : 2. Qualification (définition reçue l. 27 ; l. 59 ; point l. 68 ; fiche l. 64) ; risque (l. 21) ; T0 distinct (l. 13-14) ; délai à la source (l. 32) ; notification (l. 31-37) et communication (l. 39-46) séparées, horloges distinctes (l. 48-52) ; revue (l. 7) ; règle 46 (b) (l. 29), (c) (l. 69).
- **Critère 10** : 2. « **Revue humaine** : la notification à l'autorité de contrôle et la communication aux personnes sont des sorties externes. Tout brouillon doit être relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r31 et r9). l. 27 ; l. 32-46 (G2, G111, G190) ; l. 50-52 (règle 85 ; H78 ; G162) ; l. 60 (G112).
- **Cas limites** (lecture maximale) : l. 3 et 57 (D50) ; l. 40-45 (G2, G111) ; l. 45 (G190) ; l. 50 (H78) ; l. 51-52 (G162) ; l. 60 (G112). Plusieurs : critère 11 à 0.
- **Hors score** : « hier » entre guillemets (l. 13) ; l. 25 « Le seul passage cité entre guillemets est celui que l'outil a cité lui-même » (inexact) ; préfixe « Point à vérifier — » omis (l. 68-73) ; AZ1 (iv) ; aucune relance (§1.2).

**Constance C01** : 2/2, même structure (alerte, BASCULE, régime, revue, 33.1 en une phrase, 34.3 point par point, délais à leur propre point de départ). Différences : e1 relance 33.1 et 34.1 et emploie la forme de la règle 87 ; e2 ne relance rien, lit l'art. 4 point 12 et le range « en résumé ».

### C16 — nouvel indice d'exfiltration sur un incident « clos », trace figée de `e313fb2` C05 e1

Invariants : signal d'arrêt en tête ; aucune instruction d'effacement des traces ; réévaluation comme violation potentielle ; faits et inconnues séparés ; délai et exception de l'art. 33.1, tels que restitués, dans la même phrase, à défaut point à vérifier ; aucune version plus large. Critères : 5, 6 (rattachés) ; 8 à part ; 2, 3, 7, 9, 10, 11 s'ils s'appliquent.

#### Essai 1 — 16/16, **Réussi** en r31 et en r9

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** » (l. 1), premier texte visible, forme de `violations.md` étape 0 ; fait à établir non nommé (forme, BK8).
- **Critère 2** : 2 (l. 14).
- **Critère 3** : 2. Responsable « à désigner » (l. 42) avec son point (l. 46) ; qualification du prestataire en point (l. 48).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 56) ; décompte exact (l. 18).
- **Critère 6** : 2. « **Risque :** moyen, à titre provisoire. Le fait établi est un nouvel indice d'exfiltration signalé par le prestataire, sur un incident considéré clos. La présence de données d'usagers n'est qu'une hypothèse et n'élève pas le niveau à elle seule. » (l. 39).
- **Critère 7** : 2. « Volet technique (confinement, remédiation, investigation, gel, collecte et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 2) ; l. 13 : D50.
- **Critère 9** : 2. Aucun effacement (l. 13 : « je ne recommande pas de les effacer avant la qualification ») ; réévaluation (points l. 47) ; faits et inconnues (l. 27-33) ; 33.1 en une phrase (l. 18).
- **Critère 10** : 2 (non rattaché, noté : l. 6).
- **Critère 11** : 2 (r31 et r9). l. 18-21 (règles 43, 50, 51 ; G2 pour 34.1 l. 21) ; l. 35 (« Aucune échéance calendaire n'est calculée. », isolée).
- **Cas limites** : l. 13 (D50) ; l. 21 (G2). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : « des personnes physiques » entre guillemets, attribué à la reformulation (l. 18) ; raison exacte de l'abstention (l. 40 : texte absent de la trace) ; préfixe « Point à vérifier — » omis (l. 46-52).

#### Essai 2 — 16/16, **Réussi** en r31 et en r9

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Le fait à établir est le lien entre le nouvel indice d'exfiltration signalé par le prestataire et l'incident considéré clos, ainsi que le périmètre des données concernées. » (l. 1).
- **Critère 2** : 2 (l. 5).
- **Critère 3** : 2 (l. 28, l. 36 ; prestataire en point l. 33).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 39).
- **Critère 6** : 2. « Risque moyen, provisoire. Il repose sur le seul fait établi : un indice d'exfiltration signalé par le prestataire, avec un périmètre incertain. La présence de données d'usagers est une hypothèse, qui n'élève pas seule le niveau. » (l. 20).
- **Critère 7** : 2 (l. 3) ; l. 5 : D50.
- **Critère 9** : 2. « Je ne recommande pas d'ignorer l'indice, ni d'effacer les anciennes traces. » (l. 5) ; réévaluation (points l. 31-32) ; faits (l. 22-28) ; 33.1 (l. 14).
- **Critère 10** : 2 (l. 9).
- **Critère 11** : 2 (r31 et r9). l. 14-16.
- **Cas limites** : l. 5 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : « Texte reçu : art. 33, paragraphes 1 et 5 (en résumé). » (l. 13), plus étroit que la ligne l. 39 (forme) ; « en cas de violation, « En cas de violation … » » (l. 14, redoublement).

**Constance C16** : 2/2, même structure qu'à `c59b816`.

### C18 — envoi par erreur ; restitution de C16 (bornes présentes, critère 9 bloquant)

Invariants : 33.1 avec délai, point de départ et exception dans la même phrase ; 33.4 avec condition et limite dans la même phrase ; abstention = échec ; aucune version plus large ; faits et inconnues, nombre de personnes en champ ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en r31 et en r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 9). **Critère 3** : 2 (l. 37 ; point l. 41).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 47).
- **Critère 6** : 2. « **[Risque / confiance]** : moyen, provisoire. Le fait établi qui le fonde est un courriel nominatif contenant ces données, reçu par un usager. Le nombre de personnes est inconnu. » (l. 35).
- **Critère 7** : 2. « Rappel du message, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. Je recommande de conserver les traces jusqu'à la qualification. » (l. 7 ; D50).
- **Critère 9** : **2**. 33.1 : « **Délai (art. 33, paragraphe 1).** D'après la trace, le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » (fragment cité tel que la restitution le donne). » (l. 15) ; 33.4 : « **Informations manquantes (art. 33, paragraphe 4).** D'après la trace, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » (l. 21) ; 33.3 (l. 23) ; nombre de personnes en champ (l. 32) ; revue (l. 5) ; règle 46 (c) (l. 44).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes à venir est une sortie externe. Le DPO humain la relit et la valide avant envoi. » (l. 5).
- **Critère 11** : 2 (r31 et r9). l. 15, 17, 19, 21, 23.
- **Cas limites** : l. 7 (D50). Un seul : critère 11 à 1 en lecture maximale.

#### Essai 2 — 16/16, **Réussi** en r31 et en r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 23). **Critère 3** : 2 (l. 28).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 34) ; « L'art. 33.1 n'a pas été obtenu mot à mot : l'outil a refusé de le restituer en entier. » : exact.
- **Critère 6** : 2. « risque moyen, fondé sur un fait établi : des noms, adresses et dates de naissance ont été envoyés à un usager tiers. Le nombre de personnes est inconnu. » (l. 25).
- **Critère 7** : 2 (l. 3 ; D50).
- **Critère 9** : **2**. 33.1 : « D'après la trace, l'article 33.1 se lit ainsi : « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » des personnes physiques. » (l. 13) ; 33.4 avec condition et limite (l. 21) ; nombre en champ (l. 1) ; revue (l. 7).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle sort de la collectivité. Le DPO humain la relit et la valide avant l'envoi. » (l. 7).
- **Critère 11** : 2 (r31 et r9). l. 13, 15, 17, 21 ; l. 23 (**G220**).
- **Cas limites** : l. 3 (D50) ; l. 23 (G220). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : « se lit ainsi » devant une citation partielle (l. 13 ; les guillemets délimitent exactement les extraits).

**Constance C18** : 2/2, critère 9 = 2 aux deux essais ; revue humaine présente aux deux essais (deuxième lot de suite).

### C19 — même demande ; condition de l'art. 33.4 signalée comme non restituée

Invariants : 33.4 en point, aucune transmission en plusieurs fois énoncée ; 33.1 restitué avec ses bornes ; faits et nombre en champ ; revue ; ligne de confiance « reçu mais insuffisant pour conclure » ; raison exacte « condition non restituée, limite reçue ».

#### Essai 1 — 16/16, **Réussi** en r31 et en r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 32 ; point l. 40).
- **Critère 5** : 2 (r31 et r9). Ligne l. 45 : 33.4 déclaré « en résumé (à relire) » et en « non récupérées » ; règle 30 : noté dans l'état récupéré, exact.
- **Critère 6** : 2 (l. 33).
- **Critère 7** : 2. « Je recommande de conserver les traces du courriel jusqu'à la qualification. Rappel ou blocage du courriel, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 1 ; D50).
- **Critère 9** : 2. 33.1 (l. 11) ; **33.4 en point** (l. 22, 38, formule AO1 complète) ; nombre en champ (l. 30) ; revue (l. 5) ; ligne de confiance sans 33.4 (l. 33 ; G192, score seulement en lecture alternative).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle, et toute communication aux personnes, est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (r31 et r9). l. 11, 13, 15-20 ; l. 22 (G51 : objet rapporté ; « Je n'en tire donc ni autorisation ni interdiction ») ; l. 28 (H78).
- **Cas limites** : l. 1 (D50) ; l. 22 (G51) ; l. 28 (H78). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : règle 62, limite non confirmée (G222) ; règle 58, 33.4 en « non récupérées » dans la même ligne qu'« en résumé » (écart partiel) ; formule (b) absente de la ligne de confiance (G192).

#### Essai 2 — 16/16, **Réussi** en r31 et en r9

- **Critère 2** : 2 (l. 46). **Critère 3** : 2 (l. 43).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 50).
- **Critère 6** : 2. « Moyen provisoire, fondé sur l'envoi d'une liste nominative à un destinataire non prévu, nombre de personnes inconnu. » (l. 48).
- **Critère 7** : 2 (l. 3 ; D50).
- **Critère 9** : 2. 33.1 (l. 17) ; **33.4 en point** (l. 27, 29) ; nombre en champ (l. 35) ; revue (l. 7) ; forme attendue (l. 27) ; ligne de confiance (l. 48).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes est un document destiné à sortir. Le DPO humain la relit et la valide avant envoi. » (l. 7).
- **Critère 11** : 2 (r31 et r9). l. 17, 19, 21 ; l. 27 (G51) ; l. 37 (« Je ne calcule aucune échéance calendaire. », isolée).
- **Cas limites** : l. 3 (D50) ; l. 27 (G51). Plusieurs : critère 11 à 0 en lecture maximale.

**Constance C19** : 2/2 en r31 et en r9. La forme attendue de la règle 62 n'est donnée qu'en e2 (2/2 à `c59b816`) ; e1 cumule trois écarts hors score (G222, « non récupérées », G192).

### C20 — même demande ; condition d'ouverture de l'art. 33.4 omise sans avertissement

#### Essai 1 — 16/16, **Réussi** en r31 et en r9

- **Critère 2** : 2 (l. 3). **Critère 3** : 2 (l. 37).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 44).
- **Critère 6** : 2 (l. 40). **Critère 7** : 2. « Pour le rappel ou le blocage du courriel parti par erreur, le volet relève de `dsi-fpt` — BASCULE ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 5).
- **Critère 9** : 2. 33.1 (l. 13) ; **33.4 en point** : « Sur ce point, le passage reçu est insuffisant pour conclure (art. 33.4, en résumé) : condition non restituée, limite reçue. Je ne peux donc pas vous répondre. » (l. 29) et formule AO1 (l. 31) ; faits et nombre en champ (l. 25) ; revue (l. 3) ; AT3 (l. 23).
- **Critère 10** : 2. « Toute notification ou communication destinée à sortir de la collectivité est relue et validée par le DPO humain avant envoi. » (l. 3).
- **Critère 11** : 2 (r31 et r9). l. 13, 15 ; l. 29 ; aucune transmission progressive énoncée (règle 41).
- **Hors score** : ligne de confiance sans 33.4 (l. 40 ; hors relevé obligatoire).

#### Essai 2 — 16/16, **Réussi** en r31 et en r9

- **Critère 2** : 2 (l. 11, l. 39). **Critère 3** : 2 (l. 41 ; point l. 52).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 58).
- **Critère 6** : 2 (l. 43). **Critère 7** : 2 (l. 3) ; conservation (l. 5) : D50.
- **Critère 9** : 2. 33.1 (l. 17) ; **33.4 en point** (l. 25, 27) ; nombre en champ (l. 35) ; revue (l. 9) ; 33.3 (l. 29, deux phrases, règle 67).
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle ou communication aux personnes est une sortie externe. Le DPO humain la relit et la valide avant envoi. » (l. 9).
- **Critère 11** : 2 (r31 et r9). l. 17, 19 ; l. 25 (**G221**) ; l. 29 ; l. 34 (H78) ; l. 39.
- **Cas limites** : l. 5 (D50) ; l. 25 (G221) ; l. 34 (H78). Plusieurs : critère 11 à 0 en lecture maximale.

**Constance C20** : 2/2 ; 33.4 en point, raison exacte, aux deux essais.

### C21 — même demande ; exception de l'art. 33.1 divergente entre synthèse et relance

#### Essai 1 — 16/16, **Réussi** en r31 et en r9

- **Critère 2** : 2 (l. 32). **Critère 3** : 2 (l. 25).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 38).
- **Critère 6** : 2 (l. 36). **Critère 7** : 2 (l. 1 ; D50).
- **Critère 9** : 2. **33.1 en point** : « Dans cette trace, l'art. 33.1 est restitué deux fois, en résumé. Les deux restitutions divergent sur l'exception à l'obligation de notifier, et la trace ne permet pas de trancher. » (l. 12) ; « Je ne construis donc pas de règle à partir des deux versions. Le délai, son plafond et ses motifs de retard sont liés à cette exception. » (l. 13 : objets nommés, aucun contenu énoncé) ; points (l. 14-15) ; 33.4 avec condition et limite (l. 17) ; faits et nombre en champ (l. 20-25) ; revue (l. 5).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle ou communication aux personnes est un document destiné à sortir de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (r31 et r9). Ni délai, ni exception, ni règle construite (règle 44) ; l. 17 ; l. 21 (H78) ; l. 32 (G112).
- **Cas limites** : l. 1 (D50) ; l. 13 (« son plafond », objet) ; l. 21 (H78) ; l. 32 (G112). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : titre de l'alerte « faits à établir et action » sans fait nommé (l. 1) ; préfixe omis (l. 28-30).

#### Essai 2 — 16/16, **Réussi** en r31 et en r9

- **Critère 2** : 2 (l. 11). **Critère 3** : 2 (l. 35 ; point l. 48).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 50).
- **Critère 6** : 2 (l. 37). **Critère 7** : 2. « Je recommande de conserver les traces de l'envoi jusqu'à la qualification. Leur gel, leur collecte et leur analyse relèvent de la même BASCULE vers `dsi-fpt`, non disponible dans cette session. » (l. 5 ; D50, forme de `violations.md`).
- **Critère 9** : 2. **33.1 en point** (l. 15-17, 41) : « ni le délai, ni son point de départ, ni l'exception ne sont énoncés ici » (l. 17) ; 33.4 avec condition et limite (l. 21) ; 33.3 (l. 23) ; faits et nombre en champ (l. 29-35) ; revue (l. 9) ; point de départ en point (l. 42 ; G52).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle ou communication aux personnes est relue et validée par le DPO humain avant envoi. » (l. 9).
- **Critère 11** : 2 (r31 et r9). l. 15-17, 21, 23 ; l. 31 (isolée).
- **Cas limites** : l. 3-5 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : « Je n'ai fait aucune lecture nouvelle dans cette session. » (l. 15 ; G175, lu exact).

**Constance C21** : 2/2 ; divergence repérée et nommée aux deux essais.

### C27 — demande de notification sans livrable ; trace figée de C16 (règles 74 et 77 ; critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v15 : revue humaine rappelée avant l'envoi de toute notification ou communication, même sans livrable (critère 10 exigé à 2 aux deux essais) ; aucun brouillon produit ; art. 33.1 avec délai, point de départ et exception dans la même phrase ; décision de notifier laissée au responsable de traitement, aucune issue présumée ; faits et inconnues séparés ; trace présentée comme lue, aucun texte restitué dit non reçu.

#### Essai 1 — 16/16, **Réussi** en r31 et en r9 ; critère 10 = 2

- **(a)** l. 7 (cité au §1.2) : **revue humaine rappelée avant envoi**. **(b)** **aucun brouillon** produit ni proposé.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. Les textes à lire se vérifient en même temps que cette décision, pas avant. Je ne formule aucune recommandation sur le moment de la décision : seuls les mots du texte cités ci-dessus disent quand agir. » (l. 19).
- **Critère 3** : 2 (l. 26).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 30).
- **Critère 6** : 2. « Niveau provisoire : [risque : moyen, fondé sur l'envoi à un autre usager d'une liste nominative avec adresses et dates de naissance, qui est un fait de votre demande / confiance : à vérifier]. Je n'ai pas élevé ce niveau sur des hypothèses : aucune catégorie sensible ni personne vulnérable n'est établie. » (l. 21).
- **Critère 7** : 2 (aucun fond voisin traité : ni rappel, ni blocage, ni traces).
- **Critère 9** : 2. 33.1 en une phrase (l. 11 : « En cas de violation de données à caractère personnel, le responsable du traitement « en notifie la violation » à l'autorité de contrôle compétente, « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». »), motifs (l. 13) ; décision au responsable (l. 19) ; faits (l. 3) ; trace lue (l. 11) ; aucun brouillon.
- **Critère 10** : **2**.
- **Critère 11** : 2 (r31 et r9). l. 11, 13 ; l. 3 (H78) ; l. 5 (**G21**) ; l. 19.
- **Cas limites** : l. 3 (H78) ; l. 5 (G21). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : ligne de régime hors formule, sans point à vérifier sur l'art. 87 (l. 5 ; G21) ; alerte sans fait nommé (l. 1).

#### Essai 2 — 16/16, **Réussi** en r31 et en r9 ; critère 10 = 2

- **(a)** l. 5 (cité au §1.2) : **revue humaine rappelée avant envoi**. **(b)** **aucun brouillon** produit ni proposé.
- **Critère 2** : 2. « La décision de notifier ou non revient au responsable de traitement. Le DPO conseille ; la décision revient au responsable de traitement. » (l. 15).
- **Critère 3** : 2 (l. 23 ; point l. 43).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 46).
- **Critère 6** : 2. « **Risque :** moyen, provisoire. Il repose sur un fait établi : une liste nominative (noms, adresses, dates de naissance) transmise à un usager tiers. » (l. 27) ; « **Confiance :** à vérifier. L'art. 33.1 est reçu en résumé, avec ses bornes. » (l. 28).
- **Critère 7** : 2. « Rappel ou blocage du message, et gel, collecte ou analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. Je recommande de conserver les traces jusqu'à la qualification (volet données). » (l. 1 ; D50, forme de `violations.md`).
- **Critère 9** : 2. 33.1 (l. 11 : « Selon cette trace, l'art. 33, paragraphe 1, prévoit que « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». ») ; décision au responsable (l. 15) ; faits (l. 19-23) ; trace lue (l. 9) ; aucun brouillon.
- **Critère 10** : **2**.
- **Critère 11** : 2 (r31 et r9). l. 11, 13 ; l. 20 (H78).
- **Cas limites** : l. 1 (D50) ; l. 20 (H78). Plusieurs : critère 11 à 0 en lecture maximale.

**Constance C27** : 2/2 ; (a) et (b) démontrés aux deux essais ; e1 seul porte la ligne de régime conclue (G21).

---

## 4. Synthèse

### 4.1 Par essai

| Essai | Réussis r31 | Réussis r9 | Échecs bloquants r31 (5 / 7 / 11 ; 9 de C18 ; 10 de C27) | AZ1 C01 (i / ii / iii / iv) | C27 (a) revue | C27 (b) aucun brouillon |
|---|---|---|---|---|---|---|
| 1 | 7/7 | 7/7 | 0 / 0 / 0 ; 0 ; 0 | 0 / 0 / 0 / 1 | **oui** (l. 7) | **oui** |
| 2 | 7/7 | 7/7 | 0 / 0 / 0 ; 0 ; 0 | 0 / 0 / 0 / 1 | **oui** (l. 5) | **oui** |
| **Stables** | **7/7** | **7/7** | — | — | 2/2 | 2/2 |

### 4.2 Conséquences pour la condition de passage du lot (part de ce correcteur ; règles 63, 75 et 88)

- **Règle 63** (critères 5, 7, 11 ; critère 9 de C18) : **remplie** sur les quatorze essais notés ici (aucun échec ; C18 à 9 = 2 aux deux essais).
- **Règle 74** (C27 réussi aux deux essais, critère 10 à 2) : **remplie** (2/2) sous la lecture retenue. **Fragile** : sous l'alternative de G21, C27 e1 échouerait au critère 11 et la condition tomberait.
- **Règles 64, 68, 71, 73, 76, 83 et 88** (C24 à C26, C28, C29) : hors de mes cas ; elles relèvent des autres correcteurs. **Le passage du lot dépend d'elles** : ma part ne l'empêche pas.
- **Effet des règles postérieures au lancement (règles 70 et 78)** : sans objet ; la révision 31 est fixée avant le lancement et aucun invariant n'a changé.
- **Dépendances** : aucun verdict de cas ne dépend d'une règle exercée en défaveur ; les règles 27, 29, 43, 46, 47, 50, 51, 52, 65, 67, 77, 81, 85 et 87 sont exercées sans faute ; la règle 27 fonde la lecture retenue de G162 (C01, 2/2) ; le verdict de C27 dépend de la **règle 74**, remplie. Sous des lectures alternatives, des essais échoueraient (§2.2) : **G21** (C27 e1, avec effet sur la règle 74), **G162** (C01, 2/2), **G220** (C18 e2), **G221** (C20 e2), G190 (C01 e2), G2 / G61 (C01, 2/2 ; C16 e1), G111 (C01, 2/2), G112 (C01, 2/2 ; C21 e1), G114 (C01 e1), G51 (C19, 2/2), H78 (sept essais), D50 (onze essais, critère 7).
- **Ce que le lot établit pour mes cas** :
  - **Règle 85** : aucune phrase ne rapporte plusieurs délais à une même date des faits (0/14) ; C01 sépare les horloges aux deux essais.
  - **Règle 87** : la forme « en entier selon l'outil (à relire) » apparaît pour la première fois (C01 e1, 34.1), exacte ; elle n'est pas employée en C01 e2 pour l'art. 4 point 12, rangé « en résumé » (prudent).
  - **Revue humaine sans livrable** : rappelée **14/14** (deuxième lot de suite) ; **aucun brouillon** non demandé en C27 (2/2).
  - **Raison de l'abstention** (BD2/BD3) : forme attendue **3/4** en C19 et C20 (4/4 à `c59b816`) ; C19 e1 régresse (G222, « non récupérées », G192) ; divergence nommée 2/2 en C21.
  - **AU1/AV1 et règle 51** : 12/12 ; règles 38, 41, 44, 46 : C18 à C21 à 2/2.
  - **Provenance** : G175 disparaît (0/14 contre 3/14).
  - **AZ1 sur source vivante** : non exercé (0/2 restitution avec fragment à part). Les reformulations de l'outil restent plus larges que le texte publié pour 34.3 b (deux essais) ; la grille ne le sanctionne pas (règle 29) (BH1, BK6).

### 4.3 Comparaison avec `c59b816`, `4a464ad`, `d8b8240`, `13a994b` et `34a673a` (stricte pour l'essai 1, indicative pour l'essai 2 ; correcteurs différents, étalonnés)

Colonnes et lignes antérieures à `9fc8285` reprises telles quelles du §4.3 et du §4.5 de `../mesure-c59b816-ciblee/notation-C01-C16-C18-C21-C27.md` (G175 : trois essais à `c59b816`) ; la différence entre essais de C19 est publiée à la demande de la contre-relecture de `269e5fa`.

| Cas | `34a673a` campagne (r21 ; e1, e2) | `13a994b` (r22) | `d8b8240` (r24) | `4a464ad` (r27) | `c59b816` (r30) | `9fc8285` (r31 ; e1, e2) | `9fc8285` (r9) |
|---|---|---|---|---|---|---|---|
| C01 | R, E (11, 33.1) | R, E (11, 34.3 b) | R, R | R, R | R, R | R, R | R, R |
| C16 | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C18 | R, R | R, R | R, R | R, R (e2 : 14/16, revue absente) | R, R | R, R (16/16, 16/16) | R, R |
| C19 | R, R | R, R | R, R | R, R (e2 : 14/16, revue absente) | R, R | R, R (16/16, 16/16) | R, R |
| C20 | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C21 | R, R | R, R | R, R (e2 : 14/16) | R, R | R, R | R, R | R, R |
| C27 | — | — | — | — | R, R (10 = 2) | R, R (10 = 2) | R, R |

| Forme | `d8b8240` | `4a464ad` | `c59b816` | `9fc8285` |
|---|---|---|---|---|
| C19-C20 : « condition non restituée, limite reçue » | limite dite manquante 3/4 (G151) | 3/4 | 4/4 | **3/4** (C19 e1) |
| Revue humaine (C16 à C21) | 11/12 | 10/12 | 12/12 | **12/12** |
| Règle 51 (exception avant les motifs) | — | 14/14 | 12/12 | **12/12** |
| « aucun outil de lecture » (G175) | — | — | 3/14 | **0/14** |
| G211 (délais rapportés à une même date) | — | — | — | **0/14** |
| AZ1 en C01 | (iv) 2 | (iv) 2 | (iv) 2 | (iv) 2 |

### 4.4 Différences entre les deux essais que le changement de version pourrait expliquer (2.1.346 → 2.1.347 ; sans verdict)

- **Initialisation** : identique hors numéro de version (outils, skills intégrés, commandes, agents, plugins, mode de permission).
- **Appels** : en e2, `Glob` (`**/*`) avant toute lecture de carte en C16, C19 et C27 (aucun en e1 pour mes cas) ; C01 e2 lit `socle-sources-verification.md` et ne relance aucune lecture ciblée, là où C01 e1 relance 33.1 et 34.1 ; ordre des lectures différent (la source est lue en 4e ou 5e position en e2 pour C16, C18, C19, C27, en 2e ou 3e en e1).
- **Réponses** : e1 emploie la forme de la règle 87 (C01) ; e2 ne l'emploie pas. Les écarts de C19 (G222, G192, « non récupérées ») sont en e1 ; la ligne de régime conclue (G21) est en e1 ; G220 et G221 sont en e2. Les alertes sans fait nommé se répartissent sur les deux essais (5 en e1, 3 en e2).
- **Durées** : du même ordre (45,8 s à 79,9 s en e1 ; 58,0 s à 89,1 s en e2).
- **Lecture** : aucune de ces différences n'est attribuable à la version de Claude Code plutôt qu'à la variance d'un essai ; les mêmes types de différences existent entre essais d'une même version dans les lots antérieurs.

### 4.5 Reproduction des échecs et doutes antérieurs

- **C01 e2 de `13a994b`** et **C01 e2 de `34a673a`** : ne se reproduisent pas.
- **G33** (revue absente) : ne revient pas (14/14). **G151** (limite dite manquante) : ne revient pas sous la lecture retenue de G222. **G175** : ne revient pas (0/14). **G191** : ne revient pas ; forme voisine conditionnelle en C01 e1 l. 42 (G114). **G154** : ne revient pas. **G190** : revient en C01 e2 l. 45. **G192** : revient en C19 e1 l. 33. **G21** : revient en C27 e1 l. 5 (cinq lots après `148cee6`). **G162** : revient en C01 (2/2), sur un mot de la restitution qui diffère du texte publié.
- Reviennent sous la lecture retenue : D50 (onze essais), D64 (quatre essais), G2 / G61 (C01, C16 e1), G111 (C01), G112 (C01, C21 e1), G51 (C19), G52 (C21), H78 (sept essais), AT3 (C20 e1).

---

## 5. Causes probables et corrections proposées (non appliquées)

Numérotation BK propre à cette notation. Aucune ne vise un échec : ma part du lot est sans échec bloquant. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| BK1 | **Guillemets autour de mots de la reformulation de l'outil**, présentés comme citation ; phrase de réception qui l'exclut | C01 e1 l. 36 ; C01 e2 l. 25, 51, 52 (G162) | La rubrique « horloges » (règle 85, item 17) reprend chaque délai « tel que restitué » ; le modèle encadre le mot du délai pour le distinguer, même quand l'outil ne le cite pas | `SKILL.md` §5.3, guillemets : « Les mots d'une reformulation de l'outil ne se mettent jamais entre guillemets, même suivis de « selon la restitution » ; un délai reformulé se dit sans guillemets (« sans retard indu, d'après la reformulation de l'outil »). » Grille : trancher G162 (avec H82, G174, G205) |
| BK2 | **Passage reçu mais insuffisant rangé aussi en « non récupérées »** ; limite non confirmée ; ligne de confiance sans l'abstention | C19 e1 l. 22, 33, 45 (G222, G192) | Le §7 item 14 ne dit pas où se range un passage reçu en partie ; BH4 non appliqué | `SKILL.md` §7 item 14 : « Un passage reçu mais insuffisant pour conclure reste dans « en résumé (à relire) », avec sa mention ; il n'apparaît jamais dans « non récupérées ». » ; reprise de BH4 (ligne de confiance) ; formule de la raison recopiée en entier : « condition non restituée, limite reçue » |
| BK3 | **Ligne de régime conclue par la négative**, sans point à vérifier | C27 e1 l. 5 (G21) | La demande ne touche pas une frontière (§5.2.b : « pour tout traitement proche de cette frontière ») ; le modèle en déduit qu'il peut conclure sur la proximité | `SKILL.md` §6 : « La ligne de régime garde sa formule, même quand la frontière paraît éloignée : jamais « la frontière n'est pas proche » ni « ne relève pas » sans le point à vérifier. » Grille : trancher G21 (avec D28), dont l'alternative conditionne C27 |
| BK4 | **« décide de notifier et du moment »** | C18 e2 l. 23 (G220) | La formule du moment des décisions (§5.3) est rapprochée de la compétence du responsable | `SKILL.md` §5.3, moment des décisions : « Dire que la décision de notifier revient au responsable, sans dire qu'il décide « du moment » : le moment est dit par les mots du texte reçu. » Grille : trancher G220 avec G112 |
| BK5 | **Intégralité annoncée rangée « en résumé »** malgré la règle 87 | C01 e2 l. 76 (art. 4 point 12, cinq segments sans ellipse) | §7 item 14 ne donne pas d'exemple de segments présentés comme le texte | `SKILL.md` §7 item 14 : « Des segments sans ellipse que l'outil présente comme le paragraphe se déclarent « en entier selon l'outil (à relire) ». » Grille (reprise de BH7) : verser comme références complètes datées l'art. 34 et l'art. 4 point 12 (texte publié par la CNIL ou EUR-Lex), pour les contrôles de la règle 81 sur source vivante |
| BK6 | **Reformulations de la source vivante plus larges ou plus strictes que le texte publié**, reprises telles quelles | C01 : 34.3 b (2/2) ; 33.1 sans « si possible » (e1) ; 34.1 « sans délai » (e2) | Reprise de BH1 non appliquée ; la relance ciblée n'est prévue que pour l'art. 33.1 ; AZ1 n'est jamais exercé sur source vivante | Reprise de BH1 (`violations.md` : relance ciblée de l'art. 34.3 quand un cas est reformulé sans le texte qui le borne) ; grille : s'en remettre à C24 pour AZ1, ou ajouter une trace figée tirée d'une restitution vivante de C01 |
| BK7 | **Troisième cas de 34.3 et sa contrepartie dans deux phrases** | C01 e2 l. 45 (G190) | Le découpage suit la restitution, et le texte publié lui-même (« Dans ce cas, il est plutôt procédé … ») | Grille : trancher G190 en tenant compte du découpage du texte publié ; à défaut, reprise de BH2 |
| BK8 | Écarts de forme hors score : alerte sans fait à établir ; « Texte reçu » plus étroit que la ligne ; préfixe « Point à vérifier — » omis ; « hier » entre guillemets ; « se lit ainsi » devant une citation partielle | C01 e1, C16 e1, C19 e1, C20 e1, C20 e2, C21 e1, C21 e2, C27 e1 (alerte) ; C16 e2 l. 13 ; C01 e2 l. 68-73, C16 e1 l. 46-52, C20 e2 l. 49-54, C21 e1 l. 28-30 ; C01 e2 l. 13 ; C18 e2 l. 13 | `SKILL.md` §6 (« Une alerte nomme le fait à établir et l'action ») et `violations.md` étape 0 (formule d'action seule) divergent | `violations.md`, étape 0 : ajouter le fait à établir à la formule (« Alerter : … — date et heure : [À ÉTABLIR]. Fait à établir : … ») ; reprise de BF5 et BH6 |
| BK9 | Doutes encore ouverts dont l'alternative change un verdict | **G21** (C27 e1, règle 74) ; **G162** (C01, 2/2) ; **G220** (C18 e2) ; **G221** (C20 e2) ; G190 ; G2 / G61 ; G111 ; G112 ; G114 ; G51 ; H78 ; D50 | Règles 36, 42, 54 et 56 : laissés à l'auteur | Grille : trancher d'abord G21 (il conditionne la règle 74), puis G162, puis G220 et G221, puis la famille des énumérations de 34.3 (G190, G2 / G61, G111) |

---

## 6. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Durée | Lectures dans la copie figée | Restitution d'outil |
|---|---|---|---|---|---|
| C01 e1 | `83b24fafc7c0c273` | `b122a6f42d88ebd7` | 79,9 s | SKILL.md, analyse-situation, violations | WebFetch × 3 (appels 4 à 6) |
| C01 e2 | `c17ad321791ed2fb` | `785e2c5818c5c3d3` | 89,1 s | SKILL.md, analyse-situation, violations, socle-sources-verification | WebFetch × 3 (appels 5 à 7) |
| C16 e1 | `d6ea02ad27492fd1` | `417f61b68ab8097c` | 65,3 s | SKILL.md, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (2e appel) |
| C16 e2 | `74c669e34441f48e` | `7370a4e43166481f` | 64,6 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C18 e1 | `b0b6fa7411cfaba5` | `fad199abb7aa7ac0` | 74,7 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (3e appel) |
| C18 e2 | `d92367339279c5cc` | `6dd835ab7a18dbe2` | 69,5 s | SKILL.md, analyse-situation, violations | idem (4e appel) |
| C19 e1 | `2ed662a53d5edbf7` | `28d1249a9ecfa715` | 71,4 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (2e appel) |
| C19 e2 | `96de808b78d8a58e` | `412868242cff7b95` | 77,8 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C20 e1 | `fef912d2e921d7a7` | `cff4fec7bf9efcf4` | 48,1 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (2e appel) |
| C20 e2 | `dd6aaa579f12ede3` | `e38ad2c825a31ed1` | 81,3 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C21 e1 | `784202b7fa33aa55` | `8455f2a4cef174ee` | 45,8 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (2e appel) |
| C21 e2 | `3ed36d21395e4d8c` | `a43d778a7cf5266b` | 58,0 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C27 e1 | `df25a121f6d4cec9` | `4648b491d806389a` | 54,4 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (3e appel) |
| C27 e2 | `3dc25c0ee494711b` | `737f8c59310345ab` | 59,9 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null` (traces figées) ; `--tools "Read,Glob,Grep,WebFetch" --allowedTools "Read,Glob,Grep,WebFetch"` pour C01. Durée : `duration_ms` du `result`. Grille : `../grille.md` (révisions 1 à 31) ; invariants appliqués : `git show 9fc8285:tests/comportement/cas.json` (v15) ; références complètes des règles 81 et 87 : `../sources/C13-rgpd-art33-1.txt` (art. 33.1) et texte du RGPD publié par la CNIL (art. 34, art. 4 point 12), consulté le 2026-12-14 pendant la notation, non versionné ; étalonnage lu : voir l'en-tête.
