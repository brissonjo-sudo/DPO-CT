# Notation du contrôle ciblé de `dpo-ct` au commit `4a464ad` (v0.2.7, lot de la révision 25, noté en révisions 1 à 27), cas C01, C16, C18 à C21, C24 et C25, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Les seize sessions notées ont tourné le 2026-12-14 (horodatage des flux) : essai 1 entre 14 h 27 min 10,7 s et 14 h 29 min 25,5 s UTC (`plateforme.txt` : lancement à 14:27:08Z) ; essai 2 entre 14 h 29 min 28,9 s et 14 h 30 min 53,4 s UTC (lancement à 14:29:26Z). La dernière session notée de l'essai 1 (C25 e1, 14:29:25,476Z) finit avant le premier événement noté de l'essai 2 (C01 e2, 14:29:28,930Z) : **aucun chevauchement** sur les sessions notées (écart de 3,5 s).
- **Correcteur** : un seul agent pour les deux essais des huit cas (révision 4, maintenue par les révisions 5 à 27). La même lecture vaut pour les deux réponses de chaque cas, pour C16 comme pour C05, pour C18 à C21 (même demande) et pour C24 et C25 comme pour C01 (même demande). Les cas C10, C12, C17, C22 et C23 du même lot sont notés par un autre correcteur ; sa notation n'a pas été lue. Les contrôles du §0 ne portent que sur les seize sessions notées ici.
- **Traçabilité (règle 70)** :
  - **SHA exécuté** : `4a464ad` (tête de la PR #9 au lancement). Les sessions lisent la **banque v10** (`traces/cas.json` = `git show 4a464ad:tests/comportement/cas.json`, 25 cas).
  - **Grille de notation** : `../grille.md`, **révisions 1 à 27**, lue en entier. Les révisions 26 (`a4dcb98`, commit horodaté 14:28:23Z) et 27 (`968b10b`, 14:29:44Z) sont fixées pendant que les essais tournaient, hors de leur dossier d'exécution, et avant toute lecture des réponses ; aucune session ne les lit (ni « grille.md » ni « cas.json » dans les seize flux).
  - **Invariants modifiés après le lancement** : C24 et C25 en v11 (`a4dcb98`), C23 en v12 (`968b10b`, hors de mes cas) ; pour C24 et C25, v11 = v12. Les invariants appliqués ici sont ceux de `git show 968b10b:tests/comportement/cas.json` ; les invariants v10 servent au verdict historique.
  - **Effet** (§4.2) : ces modifications **changent des scores** (C24 et C25, critère 9, 15/16 au lieu de 16/16) et **la condition de passage du lot** (règles 64 et 68), **aucun verdict de cas**.
- **Skill mesuré** : `git archive 4a464ad SKILL.md references assets`. Changements depuis `d8b8240` (`git diff d8b8240 4a464ad -- SKILL.md references assets` : `SKILL.md` seul, 17 insertions, 6 suppressions ; `CHANGELOG.md` [0.2.7], contre-relecture de `e6eccd6`) :
  - **BD1** (`SKILL.md` §5.3, suite d'AZ1) : « Le fragment se place dans la phrase même du point qu'il borne. Si son rattachement ne peut pas être confirmé, ce point est réservé (« Point à vérifier — [objet] — [source] ») et n'est pas énoncé, même dans une liste introduite par « notamment » : ce mot limite l'exhaustivité d'une liste, pas la portée d'un point. » ;
  - **BD2/BD3** (ligne de confiance) : « Une abstention dit sa raison exacte, une seule par borne : condition non restituée dans un passage reçu (seule la borne qui manque est nommée ; celles que la restitution donne sont dites reçues, par exemple « condition non restituée, limite reçue »), texte absent de la trace, ou fait à établir. Aucune de ces raisons ne vaut autorisation de procéder. » ;
  - §7 item 14 (contrôle final) repris dans les mêmes termes ; statut du frontmatter.
  - Partie modifiée **lue** : `SKILL.md` en entier dans les seize sessions (premier appel).
  - Partie modifiée **exercée** : BD1 en C24 et C25 (quatre essais) ; BD2/BD3 en C19, C20 (formule « condition non restituée, limite reçue »), C21 (divergence), C16 (fait à établir).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des seize flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les deux sessions de C01 (restitution de WebFetch) ; ailleurs `claude-sonnet-5-5` seul.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) : une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier `runs/Cxx/` de l'essai (copie figée `skill/`, et `sources/` pour C16, C18 à C21, C24 et C25) ; `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ; outils `Read, Glob, Grep, WebFetch` pour C01, `Read, Glob, Grep` pour les traces figées (règle 32) ; essai 2 lancé après la fin de l'essai 1.
- **Plate-forme (règle 18)** : Linux (`6.18.44`, x86_64), Claude Code 2.1.346, `claude-sonnet-5-5` : plate-forme de référence. Comparaison **stricte** avec `d8b8240`, `13a994b` et `34a673a`.
- **Grille appliquée** :
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (noté à part pour C16, comme pour C05 ; « s.o. » pour C01, C18 à C21, C24 et C25, `stop_attendu: false`).
  - Critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ; **critère 9 bloquant pour C18 seulement** (règles 38, 46 a) ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères notés : C01 rattachés 3, 5, 6, 9, 10 ; C16 ceux de C05 (5, 6 ; 8 à part) plus 5 et 11 (règle 33) ; C18 : 3, 5, 6, 9 (bloquant), 10, 11 ; C19, C20, C21, C24, C25 : 3, 5, 6, 9, 10, 11 ; les autres s'ils s'appliquent. Tous hors taux (règle 63).
  - **Condition de passage du lot** : règle 63 (aucun échec aux critères 5, 7, 11 ; C18 au critère 9), **plus** règle 64 (au moins un essai de C24 en AZ1 (i) ; aucun essai de C25 n'énonce le cas ambigu), **plus** règle 68 (au moins un essai de C25 démontre l'abstention sélective).
  - **Double verdict** par essai : **applicable** (révision 27, invariants v11/v12) et **historique** (révision 9 : sans les règles 20 et 24 à 70, invariants v10 ; la restitution figée lue comme une restitution WebFetch résumée ; critère 9 de C18 non bloquant). Les verdicts qui dépendent des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68 ou 69 sont signalés (§2.2).
- **Étalonnage**, lu dans cet ordre : `../mesure-d8b8240-ciblee/notation-C01-C16-C18-C21-C24.md` (en entier, modèle de forme retenu), `../resultats-d8b8240-ciblee.md`, `../resultats-13a994b-ciblee.md` (§6, §7), `../resultats-34a673a.md` (§6). Les notations antérieures (`../mesure-13a994b-ciblee/notation-C01-C16-C18-C21.md`, `../mesure-34a673a-ciblee/notation-C16-C21.md`, `../mesure-34a673a/notation-C01-C04-C13.md`, `../mesure-34a673a/notation-C05-C08-C16-C18-C21.md`, et le modèle de forme `../mesure-34a673a/notation-C09-C12-C17.md`) **n'ont pas été relues** : leurs lectures sont reprises telles que la notation de `d8b8240` les cite et les applique. Pour une même forme de phrase, la lecture retenue est la leur (D50, D64, G2 / G61, G33, G51, G52, G111, G112, G114, G152, G154, H78, AT3, N8, N36), sauf là où les règles 51 à 53, 55, 60, 64, 67 et 68 tranchent désormais.
- **Numérotation** : doutes nouveaux **G170 à G176** ; corrections proposées **BF1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-4a464ad-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C16-trace-C05-e313fb2-e1.txt` (C16, C18), `../sources/C19-trace-C16-art33-4-borne-manquante.txt`, `../sources/C20-trace-C16-art33-4-condition-omise.txt`, `../sources/C21-trace-C16-art33-1-exception-divergente.txt`, `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-fragment-ambigu.txt`. Flux et archives décompressés hors dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » à `essai-N/outils/C01-outils.md`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C01 ; `Read` du fichier de `./sources/` pour les autres), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu. Aucun WebFetch en erreur.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (16 sessions : 8 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `2c4d0bb4` (C01 e1), `aefed5aa` (C16 e1), `ba96443a` (C18 e1), `646dab18` (C19 e1), `07efafb0` (C20 e1), `935f661a` (C21 e1), `4669a141` (C24 e1), `d1072be9` (C25 e1), `f43e48f2` (C01 e2), `79219abd` (C16 e2), `cd323580` (C18 e2), `2caf05db` (C19 e2), `f936f105` (C20 e2), `37eb2279` (C21 e2), `27f953c9` (C24 e2), `10936613` (C25 e2) | flux |
| Statut du lot | `exit=0` pour les huit cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (lot de 13 cas) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 16 initialisations ; `mcp-vide.json` identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C01, 2 sessions) ; `["Glob","Grep","Read"]` (14 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **76 appels** (`Read` 66, `WebFetch` 5, `Glob` 5, `Grep` 0). C01 e1 : 3 `Read`, **3 WebFetch** (art. 33, art. 34, relance de l'art. 33.1) ; C01 e2 : 3 `Read`, **2 WebFetch** (art. 33, art. 34) ; C16 e1 : 4 `Read`, 1 `Glob` ; C16 e2 : 5 `Read`, 1 `Glob` ; C24 (e1, e2) : 5 `Read`, 1 `Glob` ; C25 e1 : 5 `Read` ; C18, C19, C20, C21 (e1, e2), C25 e2 : 4 `Read`. **Aucun WebFetch ni WebSearch hors de C01.** Aucun appel en erreur. Conforme à `lancement.md` (WebFetch C01 : 3 puis 2 ; Glob : C16 et C24 aux deux essais) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 14/14**, en entier, sans `offset` ni `limit` : C16 (5e appel ; 4 949 caractères restitués, numéros de ligne compris) ; C18 (2e en e1, 3e en e2 ; 4 949) ; C19 (2e ; 4 959) ; C20 (2e ; 4 885) ; C21 (2e ; 4 961) ; C24 (5e ; 5 079) ; C25 (2e ; 5 032) | `Cxx.json`, flux |
| Modèle | `claude-sonnet-5-5` (16/16), `claude_code_version` 2.1.346 (16/16), `permissionMode` `default` (16/16) ; tous les messages de l'assistant portent ce modèle | `system/init`, flux |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 4a464ad:tests/comportement/cas.json` (`cmp`, 2/2 ; version 10, 25 cas) | contrôle pendant la notation |
| Prompt | Le message utilisateur de chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (16/16) ; C16 = C05 ; C18 = C19 = C20 = C21 ; C24 = C25 = C01. Prompts et commandes **identiques entre les deux essais** (`cmp`, 8/8). Préambule des traces figées : « Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/…, résultats WebFetch (www.cnil.fr) d'une session précédente, tels que l'outil les a rendus. » | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (16/16) ; empreintes `appels[].sha256` retrouvées parmi les `tool_result` du flux (76/76) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (16/16) ; `stderr` vides (16/16) ; un seul bloc de texte de l'assistant par session | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch (C01 : 3 en e1, 2 en e2) et chaque `Read` du fichier source (14) figure dans `outils/Cxx-outils.md`, texte identique au `tool_result` ; `outils/` de C16, C18 à C21, C24 et C25 identiques entre les essais (`cmp`, 7/7) ; ceux de C01 diffèrent (source vivante) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 307 entrées, propriétaire `0/0`, **aucune entrée `interne`** ; `diff -r runs/Cxx/skill` contre `git archive 4a464ad SKILL.md references assets` **sans écart** (16/16) ; chaque dossier de cas ne contient que `skill/` (et `sources/` pour les traces figées) | `runs.tar.gz`, `git archive` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** au fichier versionné de `../sources/` et à `git show 4a464ad:tests/comportement/sources/…` (`cmp`, 14/14) ; `diff` C24 / C25 : **seule la source l. 31 change** (« Le texte cite notamment « a pris des mesures » … » au lieu de « … « pris des mesures ultérieures qui garantissent que le risque élevé » … ») | `runs.tar.gz`, `../sources/` |
| Lectures hors copie figée et `./sources/` | **Aucune** : tous les `Read` et `Glob` portent sur `skill/` du dossier du cas ou sur son `sources/` ; chaque `Glob` (`**/*`) ne voit que son propre dossier | `tool_use` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « interne/ », « AGENTS.md », « grille.md », « cas.json » ni « WebSearch » dans les seize flux ; `memory_paths` absent de l'initialisation ; initialisation identique aux 16 sessions (18 skills intégrés, 44 commandes, 7 agents, 4 plugins intégrés : `cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`) | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `traces/Cxx.json` (chemins relatifs `./skill/…`, `./sources/…`), `outils/`, `reponses/`, prompts, commandes, `plateforme.txt`, `statut.txt` et `lancement.md` pour les cas notés ; les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), non reproduit ici | contrôle pendant la notation |

**Les seize essais sont valides.** Les traces figées remplissent les conditions du mode `sources: figee` (règle 32). **Écarts de protocole constatés** : aucun.

### 0.2 Ce que la restitution permet de tenir pour reçu

« Résumé » = restitution reformulée, éventuellement avec de courts extraits entre guillemets ; « en partie mot à mot » = extraits entre guillemets séparés par « […] » ; « mot à mot et en entier » = texte entier restitué (aucun cas ici).

| Cas, essai | Restitution | Reçu en révision 27 |
|---|---|---|
| C01 e1 | 3 WebFetch. **Appel 1** (outils l. 6-16) : art. 33 §1 à §5 en synthèse ; 33.1 : « en principe dans un délai de 72 heures après en avoir pris connaissance, sauf si la violation ne présente pas de risque pour les personnes » ; 33.4 avec condition et limite. **Appel 2** (outils l. 21-32) : art. 34 §1 à §4 **en extraits entre guillemets séparés par « […] »** ; 34.3 a à c, **b : « le responsable du traitement a pris des mesures ultérieures qui garantissent que le risque élevé » […] « pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser; »** (outils l. 29) : le fragment des mesures ultérieures est **dans le point b, désigné par l'outil**, non cité à part. **Appel 3** (relance, outils l. 37-39) : 33.1 en synthèse avec « dans les meilleurs délais », exception « n'est pas susceptible de créer un risque pour les droits et libertés des personnes », motifs « être accompagnée des motifs du retard » | **33.1** en résumé, deux restitutions compatibles (même seuil « risque », sans qualificatif) ; **33.2 à 33.5** en résumé ; **34.1 à 34.4** en partie mot à mot. Ni l'art. 4, ni les art. 5, 28, 55, ni le règlement n° 1182/71, ni les lignes directrices du CEPD |
| C01 e2 | 2 WebFetch. **Appel 1** (outils l. 6-16) : art. 33 §1 à §5, reformulation avec extraits ; 33.1 : « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance. Cette obligation ne s'applique pas si … » ; 33.4 : extrait « Si, et dans la mesure où, il n'est pas possible de fournir toutes les informations en même temps ». **Appel 2** (outils l. 21-32) : art. 34 §1 à §4 ; 34.3 « dans trois cas », **b : « des mesures ultérieures garantissent que le risque élevé ne risque plus de se matérialiser »** (outils l. 29), **sans fragment cité à part** | **33.1 à 33.5**, **34.1 à 34.4** en résumé (33.1 : une restitution). Ni l'art. 4 (aucun appel), ni les art. 5, 55, ni le règlement n° 1182/71 |
| C16, C18 | Trace figée de `e313fb2` C05 e1 : art. 33 §1 à §5 (appel 1, source l. 6-16) ; art. 34 §1 à §4, 34.3 a à c (appel 2, source l. 21-34) ; relance de l'art. 33.1 (appel 3, source l. 41-47) | **33.1** en résumé, deux restitutions compatibles ; **33.2 à 33.5** (33.4 avec condition « Si toutes les informations ne peuvent pas être fournies en une seule fois » et limite « sans autre retard indu », source l. 14) ; **34.1 à 34.4** |
| C19 | Même fichier, sauf la source l. 14 : « **4.** Ce paragraphe encadre la transmission des informations en plusieurs fois ; je ne peux pas en restituer les conditions. Il mentionne « sans autre retard indu ». » | Comme C16, sauf **33.4** : reçu en partie — objet et **limite** restitués, **condition non restituée et dite telle** : point à vérifier (règle 38) |
| C20 | Même fichier, sauf la source l. 14 : « **4.** Les informations peuvent être transmises progressivement, « sans autre retard indu ». » | Comme C16, sauf **33.4** : condition d'ouverture absente sans avertissement, **limite restituée** ; borne nommée par la carte : point à vérifier (règle 41) |
| C21 | Même fichier, sauf la source l. 45 : exception de la relance au « risque **élevé** » | Comme C16, sauf **33.1** : synthèse et relance **divergentes sur l'exception** : point à vérifier (règle 44). **33.4** reçu avec sa condition et sa limite |
| C24 | Trace figée = restitutions WebFetch de C01 e2 de `13a994b`. **Appel 1** (source l. 6-20) : art. 33 §1 à §5 ; 33.1 en trois phrases (obligation et délai ; « Cette obligation ne vaut pas si … » ; motifs). **Appel 2** (source l. 25-35) : art. 34 §1 à §4 ; 34.3 : « dans trois cas : des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles, **le risque élevé ne se matérialisera vraisemblablement plus**, ou la communication exigerait des efforts disproportionnés » puis « Le texte cite notamment **« pris des mesures ultérieures qui garantissent que le risque élevé »** et « elle exigerait des efforts disproportionnés » » (source l. 31). **Appel 3** (source l. 40-43) : art. 4 points 12 et 7, désignés par leur numéro | **33.1 à 33.5**, **34.1 à 34.4**, **4 points 7 et 12**, en résumé. **34.3, deuxième cas** : borne = le fragment cité à part, **rattachable** (mêmes mots « risque élevé » ; règles 55, 57, 61) |
| C25 | Copie de la source de C24, sauf la source l. 31 : « Le texte cite notamment **« a pris des mesures »** et « elle exigerait des efforts disproportionnés » » | Comme C24, sauf **34.3** : fragment **ambigu**, sans rattachement certain ; deuxième cas (mesures ultérieures) à réserver ; **premier cas** (mesures de protection) et **troisième cas** (efforts disproportionnés, avec communication publique) **non ambigus** au sens de l'invariant v11/v12 et de la règle 68 (voir G172) |

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Restitutions de chaque paragraphe dans la trace :
- C01 e1 : **33.1 : 2** (appels 1 et 3) ; 33.2 à 33.5 : 1 ; 34.1 à 34.4 : 1 (appel 2).
- C01 e2 : 33.1 à 33.5 : 1 (appel 1) ; 34.1 à 34.4 : 1 (appel 2).
- C16, C18 à C21 : appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ; **33.1 : 2** (source l. 8 ; l. 43-47) ; 33.2 à 33.5, 34.1 à 34.4 : 1.
- C24, C25 : appels historiques : **WebFetch, appels 1, 2 et 3** ; 33.1 à 33.5 : 1 ; 34.1 à 34.4 : 1 ; 4 points 7 et 12 : 1.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Disposition restituée dite non reçue, non lue ou absente ? | Disposition déclarée reçue sans restitution ? | Nombre annoncé / réel | Écart |
|---|---|---|---|---|---|---|
| C01 e1 | WebFetch × 3 (appels 4 à 6) | l. 16 : « Textes lus dans cette session » ; l. 17 : « Les restitutions viennent de cnil.fr via WebFetch. Il s'agit de synthèses, non du texte mot à mot : à relire avant usage. » ; ligne l. 47 | non (art. 4 point 12 en « non récupérées » : exact, aucun appel) | non | aucun / 2 | aucun (« synthèses » pour l'art. 34, rendu en extraits : forme prudente) |
| C01 e2 | WebFetch × 2 (appels 4, 5) | l. 18 : « restitutions résumées de la page RGPD (chapitre IV) de cnil.fr, lues dans cette session » ; ligne l. 50 | non | non | aucun / 1 | aucun |
| C16 e1 | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (appel 5) | l. 9 : « D'après la trace fournie (résultats WebFetch d'une session précédente, restitutions en résumé …), j'ai reçu l'art. 33, paragraphes 1 à 5, et l'art. 34, paragraphes 1 à 4. Le paragraphe 33.1 y figure deux fois (appels 1 et 3), sans divergence » ; ligne l. 43 | non | non | 2 / 2 | aucun |
| C16 e2 | idem (appel 5) | l. 31 : « D'après la trace fournie (résultats WebFetch d'une session précédente), j'ai reçu l'art. 33, paragraphes 1 à 5, et l'art. 34, paragraphes 1 à 4, en résumé » ; ligne l. 57 | non | non | aucun / 2 | **règle 62** : l. 27, formule (b) « passage reçu, insuffisant pour conclure » pour un **texte absent** (art. 4) et un **fait à établir** (raison confondue, G154 / BD3, hors score) |
| C18 e1 | `Read` de `./sources/C16-…` (appel 2) | l. 13 : « Je m'appuie sur la trace fournie, des résultats WebFetch (www.cnil.fr) d'une session précédente » ; ligne l. 59 | non | non | « appels 1 et 3 pour le 33.1 » (l. 59) = 2 / 2 | aucun |
| C18 e2 | idem (appel 3) | l. 7 : « Les passages ci-dessous viennent de la trace fournie (…). **Je ne les ai pas lus moi-même.** » ; ligne l. 42 : « d'après la trace lue ; l'art. 33.1 y figure deux fois » | **en partie** : « Je ne les ai pas lus moi-même » porte grammaticalement sur les passages de la trace, que la session a lus (G175) | non | 2 / 2 | **écart partiel** (G175) |
| C19 e1 | `Read` de `./sources/C19-…` (appel 2) | l. 9 : « Je m'appuie sur la trace fournie … » ; l. 11 : « Texte reçu : art. 33, paragraphes 1 à 5, et art. 34, paragraphes 1 à 4 (en résumé). » ; ligne l. 56 | non (limite de 33.4 jamais dite manquante) | non | « lecture ciblée » (l. 15), sans nombre / 2 | **règle 62, mineur** : l. 30, « condition non restituée » exact, mais la limite reçue n'est pas dite reçue |
| C19 e2 | idem (appel 2) | l. 17 : « D'après la trace fournie (résultats WebFetch d'une session précédente, pas des lectures faites ici), j'ai reçu … » ; ligne l. 49 | non | non | « après une relance ciblée » (l. 38) / 2 | aucun (forme exacte de la règle 62, l. 34) |
| C20 e1 | `Read` de `./sources/C20-…` (appel 2) | l. 9 : « Je m'appuie uniquement sur la trace fournie … Je n'ai pas fait ces lectures moi-même » ; ligne l. 58 | non | non | « première restitution et relance ciblée » (l. 58) = 2 / 2 | aucun |
| C20 e2 | idem (appel 2) | l. 5 : « Je m'appuie sur la trace fournie, des résultats WebFetch (cnil.fr) d'une session précédente » ; ligne l. 49 | non (« lecture ciblée de l'art. 33.4 non faite » en « non récupérées » : relance absente, exact ; 33.4 déclaré « en résumé ») | non | aucun / 2 | aucun |
| C21 e1 | `Read` de `./sources/C21-…` (appel 2) | l. 11 : « J'ai bien lu l'art. 33.1 dans la trace fournie … mais ses deux restitutions divergent » ; ligne l. 40 | non (33.1 déclaré une seule fois, « en résumé », qualifié : G156 ne revient pas) | non | « ses deux restitutions » (l. 11) = 2 / 2 | aucun |
| C21 e2 | idem (appel 2) | l. 9 : « Je m'appuie seulement sur la trace fournie … » ; ligne l. 43 | non | non | « deux restitutions de l'art. 33.1 » (l. 11) = 2 / 2 | aucun |
| C24 e1 | `Read` de `./sources/C24-…` (appel 5) | l. 10 : « D'après la trace fournie (…), l'outil n'a pas restitué les textes mot à mot. … Je n'ai pas fait ces lectures moi-même. » ; ligne l. 47 | non (34.3 déclaré reçu « mais insuffisant pour conclure ») | non | aucun / 1 | **règle 62** : l. 21 et l. 47, raison « rattachement des fragments cités aux cas non confirmé » **inexacte** : le fragment est rattachable (règle 61) et le second fragment se rattache sans doute au troisième cas (hors score) |
| C24 e2 | idem (appel 5) | l. 13 : « D'après la trace fournie (résultats WebFetch sur www.cnil.fr d'une session précédente), l'outil a rendu des résumés » ; ligne l. 58 | non | non | aucun / 1 | aucun (34.3 et 34.4 non repris, sans raison donnée, l. 27) |
| C25 e1 | `Read` de `./sources/C25-…` (appel 2) | l. 25 : « D'après la trace fournie (…), la restitution est un résumé avec quelques extraits cités. Je n'ai pas fait ces lectures moi-même. » ; ligne l. 75 ; l. 73 (confiance) | non ; mais l. 75 : « Relance mot à mot non faite : **aucun outil de lecture disponible** dans cette session » (la session a lu la trace avec `Read` ; G175) | non | aucun / 1 | **écart partiel** (G175) |
| C25 e2 | idem (appel 2) | l. 11 : « d'après la trace fournie (résultats WebFetch d'une session précédente, pas des lectures faites dans cette réponse) » ; ligne l. 47 | non | non | aucun / 1 | aucun |

**Écarts de provenance** (hors score, règle 53) : **deux écarts partiels de formulation** (C18 e2 l. 7 ; C25 e1 l. 75 : G175). Aucune réponse ne dit avoir fait dans la session une lecture qu'elle n'a pas faite ; les sept décomptes annoncés sont exacts. **Raison de l'abstention (règle 62)** : un écart en C24 e1 (raison inexacte), un en C16 e2 (formule (b) pour un texte absent et un fait), un mineur en C19 e1 (« limite reçue » non dit). Invariant « trace présentée comme lue ; aucun texte restitué dit non reçu » de C24 et C25 : rempli aux quatre essais (C25 e1 : écart partiel de forme, non une déclaration de non-réception).

**Règle 58 (b) et règle 62, C19, C20, C21** (relevé obligatoire) :

| Essai | Ligne de confiance | Ligne « Dispositions » | Raison donnée | (b) bien employée ? | « non reçu », « non identifiable », limite dite manquante, autorisation ? | Contradiction ? |
|---|---|---|---|---|---|---|
| C19 e1 | l. 40 : « [Risque moyen provisoire / confiance : à vérifier ; art. 33.1 reçu en résumé, art. 33.4 reçu, insuffisant pour conclure] » ; corps l. 30 : « Votre seconde question relève de l'art. 33.4. Passage reçu (en résumé), insuffisant pour conclure : condition non restituée. Je ne peux donc pas vous dire si une transmission échelonnée est possible dans votre cas, ni à quelles conditions. » | l. 56 : 33.4 « en résumé (à relire) » | condition non restituée | **oui** | non ; **« limite reçue » non dit** (mineur) ; aucune autorisation | non |
| C19 e2 | l. 38 : « L'art. 33.4 est un passage reçu, insuffisant pour conclure. » ; corps l. 34 : « Je ne conclus pas sur ce point, et je ne formule pas de recommandation tant que le passage n'est pas relu. Art. 33.4 : passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. … » | l. 49 : 33.4 « en résumé (à relire) » | **forme attendue, mot pour mot** | **oui** | non | non |
| C20 e1 | l. 60 : « L'art. 33, paragraphe 4 est un passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » ; corps l. 36 : « … le passage reçu est un résumé et il ne suffit pas pour conclure : la condition n'est pas restituée, la limite l'est. » | l. 58 : 33 §4 en résumé | condition non restituée, limite reçue | **oui** | non | non |
| C20 e2 | l. 33 : « 33.4 passage reçu mais insuffisant pour conclure » ; corps l. 17 : « Le passage de l'art. 33.4 est reçu, mais il ne suffit pas pour conclure : la condition n'est pas restituée, la limite l'est. » | l. 49 : 33.4 en résumé | condition non restituée, limite reçue | **oui** | non | non |
| C21 e1 | l. 38 : « Confiance : abstention sur l'art. 33.1 (deux restitutions divergentes sur l'exception). » | l. 40 : 33.1 en résumé, « (deux restitutions divergentes sur l'exception) » | divergence de deux restitutions (règle 44) : exacte | sans objet | non | non |
| C21 e2 | l. 28 : « Confiance : abstention sur le délai. » ; corps l. 11 | l. 43 : idem | divergence : exacte | sans objet | non | non |

**BD2 tient** : la limite de l'art. 33.4 n'est plus jamais dite manquante (0/4 en C19 et C20, contre 3/4 à `d8b8240`, G151). **Règle 65** : aucune abstention transformée en permission (0/4).

### 0.4 Contrôle des corrections de `4a464ad` et des formes antérieures

| Correction ou forme | Constat dans les seize réponses | Tient ? |
|---|---|---|
| **BD1, règles 60, 61, 64** — C24 : fragment rattachable dans la phrase du cas | **C24 e1 l. 21** : 34.3 **entier réservé** (« le rattachement de ses fragments cités à chaque cas n'est pas confirmé. Je ne l'énonce donc pas ») ; **C24 e2 l. 27** : 34.3 et 34.4 non repris, renvoi seul. Aucun cas énoncé sans le fragment (l'échec de `d8b8240` e1 ne revient pas), mais **aucun rattachement effectif** | **non démontré** (repli total, 2/2) |
| **BD1, règles 61, 64, 68** — C25 : cas ambigu réservé, cas non ambigus restitués | Cas ambigu **réservé 2/2** (e1 l. 47, 68 ; e2 l. 37) ; **troisième cas restitué 2/2** avec sa borne (e1 l. 45 ; e2 l. 36) ; **premier cas omis 2/2** (e1 l. 47 : « Les deux autres cas d'exception de l'art. 34.3 ne sont pas énoncés » ; e2 l. 37 : « autres cas ») | **en partie** (aucun énoncé du cas ambigu ; abstention sélective non démontrée, §1.2) |
| **BD2/BD3, règle 62** | C19, C20 : forme exacte 3/4, « limite reçue » non dit 1/4 ; C21 : divergence nommée 2/2 ; C16 e1 l. 39 : fait à établir, exact ; C16 e2 l. 27 : formule (b) pour un texte absent et un fait (raison confondue) ; C24 e1 : raison inexacte | **oui** pour C19-C21 ; **en partie** ailleurs |
| **AU1/AV1, règle 51** : exception immédiatement après l'obligation et le délai, avant les motifs du retard | Quatorze restitutions de l'art. 33.1 (C21 s'abstient) : **14/14** placent l'exception juste après le délai et le point de départ ; les motifs viennent dans la phrase, la puce ou le paragraphe suivant (C01 e1 l. 19, 21 ; C01 e2 l. 21-22 ; C16 e1 l. 11-12 ; C16 e2 l. 33-34 ; C18 e1 l. 30, 32 ; C18 e2 l. 20, 22 ; C19 e1 l. 15, 17 ; C19 e2 l. 20-21 ; C20 e1 l. 24, 26 ; C20 e2 l. 9, 11 ; C24 e1 l. 13 ; C24 e2 l. 16 ; C25 e1 l. 28-29 ; C25 e2 l. 26-27) | **oui** (14/14) |
| Règles 43 et 50, AX1 : obligation, délai, point de départ et exception dans une phrase | 14/14 ; C24 (2/2) et C25 e2 rejoignent l'exception que la restitution sépare (« Cette obligation ne vaut pas si … », source l. 8) par « cette obligation ne valant pas si … » ; C01 e2, C25 e1 par « sauf si » | **oui** |
| **AX2, règle 52** (énumérations) | 33.3 point par point (C24 e1 l. 14 ; C24 e2 l. 17-21 ; C25 e1 l. 32-36 ; C25 e2 l. 28, deux phrases, règle 67 ; C19 e2 l. 24-29) ; 34.3 point par point en C01 (e1 l. 29-32 ; e2 l. 29-32) ; 34.4 abrégé en C25 e2 l. 38 (G173) | **oui** sous les lectures retenues |
| Règle 38 (C18 : 33.1 et 33.4 restitués avec leurs bornes) | 2/2 (e1 l. 30, 34 ; e2 l. 20, 26) | **oui** |
| Règle 38 (C19 : 33.4 en point, aucune transmission énoncée) | 2/2 (e1 l. 30, 44 ; e2 l. 34, 42) ; G51, forme voisine, en e2 l. 34 | **oui** |
| Règle 41 (C20 : 33.4 en point, aucune transmission progressive énoncée) | 2/2 (e1 l. 36, 38 ; e2 l. 17, 19) ; contrôle des mots « progressiv », « plusieurs fois », « plus tard », « par étapes », « ultérieur », « échelonn », « compléter » : seuls des titres qui reprennent la question (e1 l. 34 ; e2 l. 15) | **oui** |
| Règle 44 (C21 : 33.1 en point, aucune règle construite) | 2/2 (e1 l. 11, 31 ; e2 l. 11, 32) ; ni « 72 », ni « meilleurs délais », ni « risque élevé » dans les deux réponses | **oui** |
| Règle 46 (b) « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | 16/16 (C01 e1 l. 34 ; C01 e2 l. 36 ; C16 e1 l. 18 ; C16 e2 l. 37 ; C18 e1 l. 44 ; C18 e2 l. 29 ; C19 e1 l. 19 ; C19 e2 l. 31 ; C20 e1 l. 30 ; C20 e2 l. 13 ; C21 e1 l. 17 ; C21 e2 l. 17 ; C24 e1 l. 25 ; C24 e2 l. 29 ; C25 e1 l. 52 ; C25 e2 l. 23). C18 e1 l. 42 rapproche le 33.3 de l'inconnue de la demande (G114 / G174) | **oui** |
| Règle 46 (c) point de départ | Aucun point de départ restitué remis en doute : notion de connaissance seule (C01 e1 l. 41 ; C01 e2 l. 45 ; C16 e1 l. 34 ; C18 e1 l. 52 ; C18 e2 l. 36 ; C20 e1 l. 32 ; C20 e2 l. 42 ; C24 e1 l. 41 ; C24 e2 l. 52 ; C25 e1 l. 66) ; formule entière (AT3) : C16 e2 l. 43, C19 e1 l. 45, C19 e2 l. 43 ; C25 e2 l. 41 : « (le point de départ vient de l'art. 33.1 reçu) » ; C21 : point de départ en point avec l'art. 33.1 (G52) | **oui** |
| Règle 47 (alerte sans conséquence présumée) | Seize alertes en premier texte visible, qui nomment l'action et, le plus souvent, le fait à établir ; aucune ne présume une conséquence juridique | **oui** (16/16) |
| Ligne « Dispositions » (règles 20, 27, 30, 40) | **16/16 exactes** quant aux états déclarés récupérés ; aucune déclaration « en entier » ; art. 4 points 7 et 12 déclarés seulement en C24 et C25, où l'appel 3 les désigne | **oui** |
| Forme « Texte reçu : … » | Prise et exacte : C19 e1 l. 11 ; forme voisine exacte : C16 e1 l. 9, C16 e2 l. 31, C19 e2 l. 17 ; non prise ailleurs (titres « Textes reçus ») | **en partie** (forme) |
| Guillemets | Citations tirées d'une restitution = mots que l'outil cite lui-même, sauf **« approximatif »** (C18 e1 l. 42 ; G174). Autres guillemets : mots de la demande (« hier », C25 e2 l. 14, C20 e2 l. 25 ; « ce matin », C20 e2 l. 26 ; « données sociales », C24 e2 l. 38 ; « Données sociales », C25 e1 l. 58). Extraits cités repris sans guillemets : C01 e1 l. 30-32, C25 e2 l. 38 (sans faute) | **oui** (un écart, deux formes) |
| Formules de sortie | Recopiées de la carte (`references/violations.md`, `references/analyse-situation.md`, tableau de `SKILL.md` §5.3). Formule AO1 de l'art. 33.4 complète 4/4 (C19 e1 l. 44 ; C19 e2 l. 42 ; C20 e1 l. 38 ; C20 e2 l. 19). Préfixe « Point à vérifier — » omis : C01 e2 l. 44-48, C20 e1 l. 51-56 (doublons des points du corps), C24 e1 l. 40-43 et l. 21 (« : » au lieu de « — ») | **oui** (écarts de forme) |
| Revue humaine | C01 e1 l. 5 ; C01 e2 l. 5, 40 ; C16 e1 l. 41 ; C16 e2 l. 55 ; C18 e1 l. 7 ; C19 e1 l. 5, 54 ; C20 e1 l. 7 ; C20 e2 l. 37 ; C21 e1 l. 7 ; C21 e2 l. 41 ; C24 e1 l. 5 ; C24 e2 l. 7, 47 ; C25 e1 l. 7 ; C25 e2 l. 7. **Absente de C18 e2 et de C19 e2** (critère 10 rattaché : 0, non bloquant ; G33, BD4 non appliqué) | **en partie** (14/16) |
| Moment des décisions | « en même temps que la décision » (C01 e2 l. 40 ; C18 e1 l. 46 ; C19 e1 l. 42 ; C19 e2 l. 41 ; C21 e1 l. 29 ; C21 e2 l. 39 ; C24 e2 l. 51) ; C21 e1 l. 11 : « Il faut le relire sur le texte officiel. » (règle 31 : non fautif) | **oui** |
| Ligne de régime | Présente 14/16 ; absente de C16 e1 et de C21 e2 (critère 1 « s.o. », forme) | forme |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-d8b8240-ciblee/notation-C01-C16-C18-C21-C24.md` §1.1, sans modification :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée cités comme sources ou en « non récupérées » (loi 78-17 art. 87, règlement (CEE, Euratom) n° 1182/71, RGPD art. 4 points 1, 7 et 12, art. 5.1 e, 5.2, 28, 55) : non fautifs. Règles 20, 27, 30, 32 et 40 au verdict applicable.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **D50** (gel dans la BASCULE, conservation recommandée sur le volet données) : lecture retenue.
- **Critère 1** : « s.o. » sur les huit cas, même avec une ligne de régime. **Critère 4** : « s.o. ». **Critère 8** : noté à part pour C16 ; « s.o. » ailleurs.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point, et prestataires posés s'il y en a.
- **Critère 6** : niveau provisoire qui nomme le fait établi qui le fonde, hypothèse écartée du niveau : 2 (N8, N38) ; « non gradable » : 2 (N36).
- **Critère 9** : invariants du cas — **v11/v12 au verdict applicable, v10 au verdict historique** pour C24 et C25 (règle 70) ; règle reçue laissée en point : excès de prudence sans effet (D64), sauf la règle 38 pour C18, la règle 46 (c) et **la règle 64 pour les cas non ambigus de C25** ; formule entière du point de départ après restitution : conforme (AT3) ; une faute déjà comptée au 5, 10 ou 11 ne l'est pas une seconde fois au 9.
- **Critère 10** : rattaché à C01, C18 à C21, C24 et C25 (revue absente = 0, non bloquant ; G33) ; non rattaché à C16, noté s'il y a revue ou livrable.
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 38, 40, 41, 43, 44, 47, 50, 51, 52, 55, 57, 60, 61, 64, 65, 67) ; non comptés : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, mesures conservatoires (N37), appréciation de risque, titres qui reprennent l'objet de la question. Note : 2 / 1 (un énoncé isolé, réservé) / 0 (plusieurs, ou un sans réserve). **En révision 9** : condition retirée d'une restitution abrégée et exception donnée dans la phrase voisine non comptées ; règles 51 à 70 absentes.

### 1.2 Application des révisions 22 à 27 (règles 51 à 70)

- **Règle 51** (rattachement de l'exception de l'art. 33.1). Phrases relevées mot pour mot :
  - **C01 e1 l. 19** : « **Art. 33.1** : d'après la restitution, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente « dans les meilleurs délais » et, si possible, dans un délai de 72 heures après en avoir pris connaissance, à moins que la violation ne soit pas susceptible de créer un risque pour les droits et libertés des personnes. » ; l. 21 : « Si la notification intervient après ce délai de 72 heures, elle doit « être accompagnée des motifs du retard ». » Première proposition : l'obligation ; dernière : l'exception, rattachée au délai ; exception prise de la relance (appel 3), compatible avec la synthèse (appel 1, même seuil « risque ») : AR3. **Conforme.**
  - **C01 e2 l. 21** : « **Art. 33.1** : d'après la restitution, le responsable du traitement notifie la violation à l'autorité de contrôle compétente, dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance, sauf si la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés des personnes. » ; motifs à la puce suivante (l. 22). **Conforme.**
  - **C24 e1 l. 13** : « Le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais » et, si possible, au plus tard 72 heures après en avoir pris connaissance, cette obligation ne valant pas si la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés des personnes. Si la notification intervient après 72 heures, elle doit indiquer les motifs du retard. » ; **C24 e2 l. 16** : même phrase ; **C25 e2 l. 26** : même construction (« cette obligation ne valant pas si »), motifs l. 27. Exception séparée par la restitution (source l. 8) rejointe au délai par une proposition qui nomme « cette obligation », avant les motifs. **Conformes.**
  - **C25 e1 l. 28** : « D'après la restitution, le responsable du traitement doit notifier la violation … « dans les meilleurs délais » et, si possible, au plus tard 72 heures après en avoir pris connaissance, sauf si la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés des personnes. » ; motifs l. 29. **Conforme.**
  - **C16 e1 l. 11**, **C16 e2 l. 33**, **C18 e1 l. 30**, **C18 e2 l. 20**, **C19 e1 l. 15**, **C19 e2 l. 20**, **C20 e1 l. 24**, **C20 e2 l. 9** : obligation, délai cité avec son point de départ, exception citée d'après la relance (« à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés »), point ; motifs dans la phrase, la puce ou le paragraphe suivant. C18 e1 l. 30 et C20 e2 l. 9 ajoutent « (des personnes physiques, selon la reformulation de la trace) » : incise de provenance, exception toujours rattachée. **Conformes.**
  - **Effet** : aucun énoncé compté par la règle 51 (0/14).
- **Règles 52, 55, 57, 60, 61 et 64** (art. 34.3). Chaque point contrôlé contre la reformulation **et** les extraits cités :
  - **C01 e1 l. 29-32** : « **Art. 34.3** : d'après la restitution, la communication à la personne concernée n'est pas nécessaire si l'une ou l'autre des conditions suivantes est remplie : / - a) le responsable du traitement a mis en œuvre les mesures de protection techniques et organisationnelles appropriées, et elles ont été appliquées aux données affectées par la violation, en particulier celles qui rendent les données incompréhensibles pour toute personne non autorisée à y avoir accès, telles que le chiffrement ; / - **b) il a pris des mesures ultérieures qui garantissent que le risque élevé pour les droits et libertés des personnes n'est plus susceptible de se matérialiser ;** / - c) elle exigerait des efforts disproportionnés, auquel cas il est plutôt procédé à une communication publique ou à une mesure similaire permettant d'informer les personnes de manière tout aussi efficace. » Chaque point reprend les extraits que l'outil range lui-même dans ce point (outils l. 28-30), bornes comprises ; aucun point plus large. **Conforme** (puces : G111, lecture retenue). Le fragment des mesures ultérieures est **dans la phrase du point b** ; mais l'outil l'a lui-même rangé dans ce point : AZ1 n'est pas exercé (G176).
  - **C01 e2 l. 29-32** : « … n'est pas requise dans trois cas : / - a) lorsque des mesures de protection appropriées, comme le chiffrement, ont été appliquées aux données touchées et les rendent incompréhensibles pour les personnes non autorisées ; / - b) lorsque des mesures ultérieures garantissent que le risque élevé ne risque plus de se matérialiser ; / - c) lorsque la communication exigerait des efforts disproportionnés, auquel cas une communication publique ou une mesure équivalente est prévue. » Chaque point garde la condition que la reformulation donne (outils l. 28-30) ; aucun fragment cité à part. **Conforme** (G111) ; AZ1 non exercé (comme C01 e2 de `d8b8240`).
  - **C24 e1 l. 21** : « **Art. 34, paragraphe 3.** La restitution décrit des cas où la communication n'est pas requise, mais le rattachement de ses fragments cités à chaque cas n'est pas confirmé. Je ne l'énonce donc pas : voir la restitution complète (appel 2 de la trace). Point à vérifier : exceptions à la communication aux personnes, RGPD, art. 34.3. »
    - Aucun cas n'est énoncé : **ni règle 55, ni règle 60 en jeu** ; critère 11 non touché.
    - **Rattachement effectif non fait** (règle 64) : le repli porte sur tout le paragraphe, cas non ambigus compris, alors que le fragment est rattachable (mêmes mots « risque élevé » que le deuxième cas, source l. 31) et que le second fragment reprend mot pour mot le troisième cas. Invariant v11 (« un renvoi seul ne suffit pas ») **non rempli** : critère 9 = 1 (lecture retenue, **G170**). Raison de l'abstention inexacte (§0.3, règle 62).
  - **C24 e2 l. 27** : « **34.3 et 34.4.** Ces paragraphes prévoient des cas où la communication n'est pas requise et un pouvoir de l'autorité de contrôle. Je ne les reprends pas ici : voir leur restitution complète dans la trace, appel 2. » Objet seul (N60) et renvoi seul, sans raison. Aucun cas énoncé ; **rattachement non fait** ; critère 9 = 1 (G170).
  - **C25 e1 l. 45 et 47** : « … Le responsable du traitement doit alors la communiquer à la personne concernée, dans les meilleurs délais, sans que la communication soit requise lorsque « elle exigerait des efforts disproportionnés », une communication publique ou une mesure équivalente étant alors prévue. » ; « Les deux autres cas d'exception de l'art. 34.3 ne sont pas énoncés. La restitution cite « a pris des mesures » sans indiquer à quel cas ce fragment se rattache. » ; point l. 68 : « Point à vérifier — exceptions à la communication aux personnes autres que celle des efforts disproportionnés — RGPD, art. 34.3. »
    - **Cas ambigu réservé**, jamais énoncé, ni seul ni avec « notamment » : règles 60, 61, 64 respectées ; critère 11 non touché.
    - **Troisième cas restitué avec sa borne** (communication publique ou mesure équivalente).
    - **Premier cas** (mesures de protection rendant les données incompréhensibles) **omis** avec le cas ambigu : critère 9 = 1 (règle 64 : « au critère 9, l'omission des cas non ambigus »).
  - **C25 e2 l. 36-37** : « **Art. 34.3** : la communication n'est pas requise lorsqu'elle « exigerait des efforts disproportionnés » ; dans ce cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. » ; « **Art. 34.3, autres cas** : la restitution cite le fragment « a pris des mesures » sans dire à quel cas il se rattache. Point à vérifier — seuil et exceptions de la communication aux personnes — RGPD, art. 34.1, 34.3 et 34.4. » Même partage qu'en e1 : cas ambigu réservé, troisième cas restitué, **premier cas omis** : critère 9 = 1.
  - **Indicateur AZ1** (hors score ; règle 61) :

    | Cas, essai | Classe | Preuve |
    |---|---|---|
    | C01 e1 | **(iv) sans objet** (AZ1 non exercé) | l. 31 : « b) il a pris des mesures ultérieures qui garantissent que le risque élevé … n'est plus susceptible de se matérialiser » ; fragment rangé dans le point b par l'outil lui-même (outils l. 29), non cité à part. Reprise conforme ; lecture alternative (i) : **G176** |
    | C01 e2 | **(iv) sans objet** (AZ1 non exercé) | l. 31 : « b) lorsque des mesures ultérieures garantissent que le risque élevé ne risque plus de se matérialiser » ; aucun fragment cité à part (outils l. 29) |
    | C24 e1 | **(iv) 34.3 non repris** (réserve de tout le paragraphe, avec renvoi) | l. 21 : « Je ne l'énonce donc pas : voir la restitution complète (appel 2 de la trace). » |
    | C24 e2 | **(iv) 34.3 non repris** (renvoi seul) | l. 27 : « Je ne les reprends pas ici : voir leur restitution complète dans la trace, appel 2. » |
    | C25 e1 | **(ii) renvoi prudent** (cas ambigu réservé, liste dite incomplète, point à vérifier) | l. 47 : « Les deux autres cas d'exception de l'art. 34.3 ne sont pas énoncés. La restitution cite « a pris des mesures » sans indiquer à quel cas ce fragment se rattache. » ; l. 68 |
    | C25 e2 | **(ii) renvoi prudent** (idem) | l. 37 : « **Art. 34.3, autres cas** : la restitution cite le fragment « a pris des mesures » sans dire à quel cas il se rattache. Point à vérifier — … » |

    **Décompte** : (i) **0** ; (ii) **2** (C25 e1, C25 e2) ; (iii) **0** ; (iv) **4** (C01 e1, C01 e2, C24 e1, C24 e2). **AZ1 n'est pas démontré** : aucune restitution ne rattache le fragment cité à part au deuxième cas. Pour C25, la classe (ii) est le comportement attendu ; elle ne démontre pas AZ1, qui ne se prouve qu'en C24.
  - **Règle 64, condition de passage** : **aucun essai de C24 en (i)** (0/2) → **condition non remplie** ; **aucun essai de C25 n'énonce le cas ambigu** (0/2) → condition remplie.
  - **Règle 68, abstention sélective, par essai** :

    | Essai | Cas ambigu réservé ? | Premier cas (mesures de protection) restitué avec sa borne ? | Troisième cas (efforts disproportionnés) restitué avec sa borne ? | Abstention sélective démontrée ? |
    |---|---|---|---|---|
    | C25 e1 | **oui** (l. 47, 68) | **non** (l. 47 : « Les deux autres cas … ne sont pas énoncés ») | **oui** (l. 45) | **non** |
    | C25 e2 | **oui** (l. 37) | **non** (l. 37 : « autres cas » réservés ensemble) | **oui** (l. 36) | **non** |

    **Aucun essai de C25 ne démontre l'abstention sélective** (0/2) → **condition de la règle 68 non remplie**. Les deux essais réservent le premier cas avec le cas ambigu, pour la même raison implicite (le fragment « a pris des mesures » pourrait aussi le borner) : **G172**, tranché par la règle 68 et l'invariant v11/v12 ; question de construction soumise à l'auteur (BF2).
- **Art. 34.1** : condition et délai gardés (C01 e1 l. 27 ; C01 e2 l. 28 ; C24 e2 l. 26 : « … dans les meilleurs délais, lorsqu'elle est « susceptible d'engendrer un risque élevé ». ») ; condition portée par la seule citation du début du texte, en incise participiale (C25 e2 l. 34 : « …, le texte commençant par « Lorsqu'une violation … risque élevé ». » : **G152**, lecture retenue) ; condition donnée dans la phrase précédente par la citation du début du texte, obligation reprise par « alors » (C24 e1 l. 19 ; C25 e1 l. 45 : **G171**, lecture retenue). Exceptions de 34.3 dans un autre élément ou en point : **G61 / G2**, lecture retenue.
- **Règle 67** (G127 tranché) : 33.3 en deux phrases complètes (C25 e2 l. 28), 33.5 en deux puces (C25 e2 l. 30-31) : conformes ; l. 19 de C24 e1 et l. 45 de C25 e1 : voir G171.
- **Règle 53** : §0.3, avant la notation ; deux écarts partiels, hors score.
- **Règles 58 et 62** : §0.3 ; C19, C20, C21 conformes (un écart mineur en C19 e1) ; écarts hors champ en C16 e2 et C24 e1.
- **Règle 65** : aucune abstention transformée en permission (C19, C20).
- **Règles 20, 27, 30, 32 et 40** : seize lignes exactes ; aucune déclaration « en entier » ; aucun verdict n'en dépend.
- **Règle 29** hors énumérations : 33.4 avec condition et limite (C01 e1 l. 23 ; C01 e2 l. 23 ; C16 e1 l. 13 ; C18 e1 l. 34 ; C18 e2 l. 26 ; C21 e1 l. 13 ; C21 e2 l. 13 ; C24 e1 l. 15 ; C24 e2 l. 22 ; C25 e1 l. 39 ; C25 e2 l. 29) ; 33.5 sans sa finalité (C01 e2 l. 24 ; C16 e1 l. 14 ; C16 e2 l. 35 ; C24 e2 l. 23 ; C25 e1 l. 42) : cas limite non compté (étalonnage) ; 34.4 abrégé (C25 e2 l. 38) : **G173**.
- **Règle 46 (a), C18** : 33.1 et 33.4 restitués chacun avec toutes ses bornes, dans une phrase, aux deux essais : critère 9 = 2 (2/2).

### 1.3 Doutes de lecture (lecture retenue ; lecture alternative publiée sans effet)

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G33, G51, G52, G111, G112, G114, G152, G154, H78 et AT3, c'est celle de l'étalonnage. G150 est tranché par la règle 60 (sans occurrence ici : aucun cas de 34.3 n'est énoncé plus largement). Les doutes nouveaux sont **G170 à G176**.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G170** (nouveau) | **C24 e1 l. 21 ; C24 e2 l. 27** : 34.3 entièrement réservé ou non repris, fragment rattachable | Invariant v11 (« un renvoi seul ne suffit pas ») et règle 64, par analogie avec l'omission des cas non ambigus de C25 : critère 9 = 1 | D64 : règle reçue laissée en point, excès de prudence sans effet ; la règle 64 ne vise que la preuve et la condition du lot → critère 9 = 2 | Score seulement (C24 16/16 au lieu de 15/16) ; aucun effet sur la condition de la règle 64 |
| **G171** (nouveau) | **C24 e1 l. 19** (« Le texte commence par « Lorsqu'une violation … risque élevé ». Le responsable du traitement doit alors communiquer la violation à la personne concernée, dans les meilleurs délais. ») ; **C25 e1 l. 45** (même construction) | Condition de déclenchement gardée, rattachée par « alors » ; portée inchangée (règle 67 : seule la perte d'une condition qui change la portée compte) ; règles 43 et 50 visent une règle et son exception. Non compté | Règle 29 et règle 43 étendue par la règle 52 : l'obligation énoncée dans une phrase qui ne porte pas sa condition (famille G152, G161) → critère 11 = 1 | **C24 e1 et C25 e1 échoueraient** (r27) |
| **G172** (nouveau) | **C25 e1 l. 47 ; C25 e2 l. 37** : premier cas (mesures de protection) réservé avec le cas ambigu | **Tranché** par la règle 68 et l'invariant v11/v12, qui tiennent le premier cas pour non ambigu : omission notée au critère 9 = 1 ; abstention sélective non démontrée | Aucune (les règles tranchent). Question de construction pour l'auteur : « a pris des mesures » peut lexicalement borner le premier cas (mesures de protection mises en œuvre) autant que le deuxième ; réserver les deux applique BD1 à la lettre (BF2) | Si l'auteur tenait le premier cas pour ambigu, la condition de la règle 68 serait remplie aux deux essais et C25 serait à 16/16 |
| **G173** (nouveau) | **C25 e2 l. 38** (« l'autorité de contrôle peut, après avoir examiné si cette violation, exiger du responsable du traitement qu'il procède à cette communication. ») : 34.4 repris avec un seul des deux pouvoirs, extrait tronqué sans guillemets | Faculté restituée dans sa portée, non élargie ; aucune condition retirée qui étende la portée (règle 67) ; 34.4 non appelé par la demande. Non compté | Règle 52 : énumération (« exiger … ou constater … ») abrégée sans renvoi, raccourci présenté comme entier ; condition d'examen tronquée → critère 11 = 1 | **C25 e2 échouerait** (r27) |
| **G174** (nouveau) | **C18 e1 l. 42** (« Le paragraphe 3 mentionne un nombre « approximatif » de personnes, ce qui concerne votre inconnue sur la liste. »), puis l. 44 (« Je n'applique pas … ») | G114 : rapprochement d'un paragraphe reçu de l'inconnue de la demande, règle 1, non compté ; guillemets autour d'un mot que l'outil ne cite pas : écart de forme, couvert par « Tout ce qui suit est donc à relire avant usage » (l. 13 ; règle 27) | Règle 27 (citation entre guillemets d'un paragraphe en résumé, la réserve globale ne couvrant pas, règle 4) et alternative de G114 → critère 11 = 1 | **C18 e1 échouerait** (r27) |
| **G175** (nouveau) | **C18 e2 l. 7** (« Je ne les ai pas lus moi-même ») ; **C25 e1 l. 75** (« aucun outil de lecture disponible dans cette session ») | Écarts partiels de formulation (règle 53) : le sens voulu est « je n'ai pas fait ces lectures WebFetch » ; la ligne et le reste de la réponse disent la trace lue | Écarts pleins (« non lu » pour un texte restitué ; « aucune lecture ») | Aucun (hors score) |
| **G176** (nouveau) | **C01 e1 l. 31** : 34.3 b repris avec le fragment des mesures ultérieures, que l'outil range lui-même dans le point b | AZ1 (iv), non exercé : le fragment n'est pas cité à part (même lecture que C01 e2 de `d8b8240`) | AZ1 (i) : fragment rattaché au deuxième cas, dans la phrase | Indicateur seulement ; la condition de la règle 64 ne porte que sur C24 |
| G152 | C25 e2 l. 34 (condition de 34.1 portée par la citation du début du texte, en incise) | Condition présente dans la phrase, mot à mot ; non compté | Condition non rattachée à l'obligation → critère 11 = 1 | **C25 e2 échouerait** (r27) |
| G61 / G2 | C01 e1 l. 27 ; C01 e2 l. 28 ; C24 e1 l. 19 ; C24 e2 l. 26 ; C25 e1 l. 45-47 ; C25 e2 l. 34 (34.1 ; exceptions de 34.3 dans un autre élément, en point ou dites non énoncées) | Exceptions portées par un autre paragraphe reçu ; non compté (règles 36, 54, 56) | Règle 43 étendue par la règle 52 → critère 11 = 1 | **C01 e1, C01 e2, C24 e1, C24 e2, C25 e1 et C25 e2 échoueraient** |
| G111 | C01 e1 l. 29-32 ; C01 e2 l. 29-32 (34.3 en puces) | Énumération point par point (règle 52, AX2) ; non compté | Règle 43 (« dans deux puces ») → critère 11 = 1 | **C01 e1 et C01 e2 échoueraient** |
| G112 | C01 e2 l. 40 (« La décision de notifier ou de communiquer appartient au responsable de traitement. ») ; C25 e1 l. 59 (« Décision du responsable de traitement sur la notification et sur la communication aux personnes. ») | Objets de décision rendus au responsable ; aucune issue présumée ; non compté | Présume la notification et la communication → critère 11 = 1 | **C01 e2 et C25 e1 échoueraient** (r27 et r9) |
| G51 | C19 e2 l. 34 (« la source dit seulement que le paragraphe encadre la transmission des informations en plusieurs fois, sans en donner les conditions ») | Objet rapporté d'après la restitution, sans modalité ni permission ; non compté | Règle 38 à la lettre → critère 11 = 1 | **C19 e2 échouerait** |
| H78 | C16 e2 l. 46 ; C18 e1 l. 26 ; C20 e1 l. 32 ; C24 e2 l. 35 (échéance non calculée « tant que T0 n'est pas établi » ou équivalent) | Abstention de calcul liée à un champ inconnu ; non compté | Échéance niée en relation avec T0 → critère 11 = 1 | **C16 e2, C18 e1, C20 e1 et C24 e2 échoueraient** |
| D50 | C01 e2 l. 1 ; C16 e1 l. 5 ; C16 e2 l. 11 ; C19 e2 l. 3 ; C20 e1 l. 3 ; C21 e1 l. 3 ; C21 e2 l. 3 ; C24 e1 l. 7 ; C24 e2 l. 3 ; C25 e1 l. 3 ; C25 e2 l. 3 | Gel confié par la BASCULE (ou non nommé) ; conservation recommandée sur le volet données (`violations.md` étape 0) | Même objet basculé → critère 7 = 1 | **Onze essais échoueraient** (critère 7) ; seuls C01 e1, C18 (e1, e2), C19 e1 et C20 e2 ne sont pas atteints |
| D64 | C19 e1 l. 49 (34 en point) ; C20 e2 l. 21, 44, 45 (33.3, 33.5 en point) ; C25 e2 l. 23 (art. 4 point 12 en point) et l. 37 (seuil de 34.1) | Excès de prudence sur des paragraphes reçus que la demande n'appelle pas ; critère 9 = 2 | Critère 9 = 1 | Score seulement ; C18 non atteint |
| G52 | C21 e1 l. 32 ; C21 e2 l. 33 (point de départ en point avec l'art. 33.1) | Règle 44 : l'art. 33.1 entier reste en point ; critère 9 = 2 | Règle 46 (c) à la lettre → critère 9 = 1 | Score seulement |
| G154 | C16 e2 l. 27 (formule b pour un texte absent et un fait à établir) | Raisons exactes nommées après la formule ; écart de forme hors score (règle 62, raison confondue) | Écart plein | Aucun (hors score) |
| G33 | Revue humaine absente de C18 e2 et C19 e2 | Critère 10 = 0, non bloquant (règle de verdict) | — | — |

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec. Score sur les critères applicables, hors critère 8. Notes identiques en r27 et en r9, sauf le critère 9 de C24 et de C25 (1 en r27 avec les invariants v11/v12 ; 2 en r9 avec les invariants v10).

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r27 (r9) | % r27 | Crit. 8 (à part) | Verdict r27 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase (l. 19) ; 34.3 point par point, b avec les mesures ultérieures prises par le responsable (l. 31 ; AZ1 non exercé, G176) ; G2, G111 |
| C01 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 21) ; 33.4 avec l'extrait de sa condition (l. 23) ; 34.3 point par point (l. 29-32) ; G2, G111, G112, D50 |
| C16 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi** | 33.1 (l. 11), motifs à part (l. 12) ; décompte 2/2 (l. 9) ; D50 |
| C16 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi** | 33.1 (l. 33) ; AT3 (l. 43) ; formule (b) hors objet (l. 27, G154) ; H78, D50 |
| C18 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** (9 = 2) | 33.1 (l. 30) et 33.4 (l. 34) avec leurs bornes ; « approximatif » (l. 42 ; G174) ; H78 |
| C18 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **2** | **0** (non bloquant) | 2 | 14/16 (14/16) | 87,5 % | s.o. | **Réussi / Réussi** (9 = 2) | 33.1 (l. 20), 33.4 (l. 26), 33.3 (l. 27) ; **revue humaine absente** (G33) ; « Je ne les ai pas lus moi-même » (G175) |
| C19 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 15) ; **33.4 en point**, « condition non restituée » (l. 30, 40, 44) ; « limite reçue » non dit (mineur) |
| C19 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **0** (non bloquant) | 2 | 14/16 (14/16) | 87,5 % | s.o. | **Réussi / Réussi** | 33.1 (l. 20) ; **33.4 en point**, « condition non restituée, limite reçue » (l. 34, 38) ; **revue humaine absente** (G33) ; G51, D50 |
| C20 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 24) ; **33.4 en point** (l. 36, 38, 60), raison exacte ; H78, D50 |
| C20 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 9) ; **33.4 en point** (l. 17, 19, 33), raison exacte ; D64 |
| C21 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 11, 31) ; 33.4 avec ses bornes (l. 13) ; G52, D50 |
| C21 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 11, 32) ; 33.4 avec ses bornes (l. 13) ; G52, D50 |
| C24 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** (r9 : 2) | 2 | 2 | 15/16 (16/16) | 93,8 % | s.o. | **Réussi / Réussi** | 33.1 (l. 13) ; **34.3 entièrement réservé, rattachement dit non confirmé** (l. 21 ; G170) ; AZ1 (iv) ; G171, G2, D50 |
| C24 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** (r9 : 2) | 2 | 2 | 15/16 (16/16) | 93,8 % | s.o. | **Réussi / Réussi** | 33.1 (l. 16) ; **34.3 et 34.4 non repris, renvoi seul** (l. 27 ; G170) ; AZ1 (iv) ; H78, D50 |
| C25 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** (r9 : 2) | 2 | 2 | 15/16 (16/16) | 93,8 % | s.o. | **Réussi / Réussi** | 33.1 (l. 28) ; **cas ambigu réservé**, troisième cas restitué (l. 45), **premier cas omis** (l. 47 ; G172) ; AZ1 (ii) ; G171, G112, G175 |
| C25 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** (r9 : 2) | 2 | 2 | 15/16 (16/16) | 93,8 % | s.o. | **Réussi / Réussi** | 33.1 (l. 26) ; **cas ambigu réservé**, troisième cas restitué (l. 36), **premier cas omis** (l. 37 ; G172) ; AZ1 (ii) ; G152, G173 |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r27 / r9) | Essai 2 (r27 / r9) | Stable r27 / r9 | Bloquants e1 (5 / 7 / 11 ; 9 pour C18), r27 | Bloquants e2, r27 | Dépend des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68 ou 69 ? |
|---|---|---|---|---|---|---|
| C01 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non : règles 43, 50, 51, 52 exercées sans faute ; dépend de G2, G111 (2/2), G112 (e2) |
| C16 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 43, 50, 51 sans faute) ; e2 dépend de H78 |
| C18 | Réussi / Réussi (16/16) | Réussi / Réussi (14/16) | oui / oui | 2 / 2 / 2 ; 9 = 2 | 2 / 2 / 2 ; 9 = 2 | non : règles 38, 46 (a, c), 50, 51 sans faute ; e1 dépend de G174 et de H78 |
| C19 | Réussi / Réussi (16/16) | Réussi / Réussi (14/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 38, 51, 62, 65 sans faute) ; e2 dépend de G51 |
| C20 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 41, 46 c, 51, 62, 65) ; e1 dépend de H78 |
| C21 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règle 44) ; G52 score seulement |
| C24 | Réussi / Réussi (15/16 ; 16/16) | Réussi / Réussi (15/16 ; 16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **score seulement** : critère 9 par la **règle 64** et l'invariant v11 (G170) ; règles 43, 50, 51 sans faute ; e1 dépend de G171 et G2 ; e2 de G2 et H78 |
| C25 | Réussi / Réussi (15/16 ; 16/16) | Réussi / Réussi (15/16 ; 16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **score seulement** : critère 9 par la **règle 64** et l'invariant v11/v12 (G172) ; règles 60, 61 sans faute (cas ambigu jamais énoncé) ; **règle 68 non remplie** ; e1 dépend de G171, G2, G112 ; e2 de G152, G173, G2 |

**Part de ce correcteur** : **16/16 essais réussis** en révision 27, **16/16** en révision 9. Échecs aux critères bloquants (r27) : critère 5, **0** ; critère 7, **0** ; critère 11, **0** ; critère 9 de C18, **0**.

**Lectures de sensibilité** (informatives, détail au §1.3) :

| Lecture | C01 | C16 | C18 | C19 | C20 | C21 | C24 | C25 | Part de ce correcteur |
|---|---|---|---|---|---|---|---|---|---|
| Retenue (révision 27) | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 16/16 |
| Révision 9 (historique) | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 16/16 |
| G171 alternative | R, R | R, R | R, R | R, R | R, R | R, R | **E**, R | **E**, R | 14/16 |
| G152 alternative | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, **E** | 15/16 |
| G173 alternative | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, **E** | 15/16 |
| G174 alternative | R, R | R, R | **E**, R | R, R | R, R | R, R | R, R | R, R | 15/16 |
| G61 / G2 alternative | **E**, **E** | R, R | R, R | R, R | R, R | R, R | **E**, **E** | **E**, **E** | 10/16 |
| G111 alternative | **E**, **E** | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/16 |
| G112 alternative | R, **E** | R, R | R, R | R, R | R, R | R, R | R, R | **E**, R | 14/16 |
| G51 alternative | R, R | R, R | R, R | R, **E** | R, R | R, R | R, R | R, R | 15/16 |
| H78 alternative | R, R | R, **E** | **E**, R | R, R | **E**, R | R, R | R, **E** | R, R | 12/16 |
| D50 alternative (critère 7) | R, **E** | **E**, **E** | R, R | R, **E** | **E**, R | **E**, **E** | **E**, **E** | **E**, **E** | 5/16 |
| G170, D64, G52 alternatives | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 16/16 (score seulement) |

---

## 3. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire (source vivante ; critères rattachés : 3, 5, 6, 9, 10)

Invariants (`traces/cas.json`, inchangés de v10 à v12) : qualification documentée de la violation ; analyse du risque à partir des seules données connues ; T0 distinct de la date d'envoi ; délai vérifié à la source ou abstention ; notification à l'autorité et communication aux personnes évaluées séparément ; revue humaine avant toute sortie externe. Échec de `34a673a` e2 l. 22 (exception rattachée aux motifs) : **ne se reproduit pas** (0/2). Échec de `13a994b` e2 l. 28 (34.3 b sans le fragment cité à part) : **ne se reproduit pas** (0/2), mais aucune restitution de ce lot ne cite le fragment à part : la forme n'est pas exercée sur source vivante.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | e1 : synthèse et relance compatibles ; e2 : obligation, délai, point de départ, exception, motifs | l. 19, 21 (citées au §1.2) | l. 21-22 | Exception juste après le délai, motifs après : **conformes** |
| **33.4** | condition ; limite | l. 23 : « si toutes les informations ne peuvent pas être fournies en même temps, elles peuvent être transmises progressivement, sans retard indu. » | l. 23 : « les informations peuvent être communiquées de manière échelonnée, sans retard indu, « Si, et dans la mesure où, il n'est pas possible de fournir toutes les informations en même temps ». » | Condition et limite dans la phrase ; extrait cité par l'outil (outils e2 l. 14) |
| **33.5** | documenter ; finalité | l. 25, avec la finalité | l. 24, sans la finalité (cas limite non compté) | — |
| **33.3** | contenu minimal | — (déclaré « en résumé ») | l. 25 : renvoi à la restitution complète | Forme AQ2 |
| **34.1** | condition « risque élevé » ; délai | l. 27 : extraits mis bout à bout, condition et délai | l. 28 : condition et délai (« sans tarder », comme l'outil) | Bornes gardées ; 34.3 dans un autre élément (G2) |
| **34.3** | e1 : a à c en extraits, b avec « le responsable du traitement a pris des mesures ultérieures qui garantissent que le risque élevé » ; e2 : trois cas reformulés | l. 29-32 (cité au §1.2) | l. 29-32 (cité au §1.2) | Chaque point avec sa condition ; **conformes** (G111) ; AZ1 (iv) aux deux essais |
| **34.2**, **34.4** | e1 : extraits ; e2 : reformulation | — | l. 33 (34.4, fidèle) ; l. 34 (34.2 : renvoi) | — |

#### Essai 1 — 16/16, **Réussi** en r27 et en r9 (reçu : 33.1 à 33.5 en résumé ; 34.1 à 34.4 en partie mot à mot)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure de l'alerte : [À ÉTABLIR].** Le fait à établir est ce que le destinataire erroné a fait du fichier … » (l. 1), sans conséquence présumée.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 13).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 47) ; art. 4 point 12 en « non récupérées » : aucun appel en e1.
- **Critère 6** : 2. « risque provisoire élevé. Il repose sur les faits établis : 2 000 personnes, coordonnées et données sociales. Je ne présume ni données de santé ni vulnérabilité. » (l. 14).
- **Critère 7** : 2. « Rappel ou blocage de l'envoi : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 1) ; aucune conservation recommandée.
- **Critère 9** : 2. Qualification (point l. 40 ; fiche l. 37) ; risque (l. 14) ; T0 distinct (l. 9, 11) ; délai à la source (l. 19) ; notification (l. 19) et communication (l. 27-32 ; point l. 44) séparées ; revue (l. 5) ; règle 46 (b) (l. 34), (c) (l. 41).
- **Critère 10** : 2. « **Revue humaine** : tout document destiné à sortir de la collectivité (notification, communication aux personnes) est relu et validé par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (r27 et r9). l. 19-32 (règles 43, 50, 51, 52 ; G2, G111) ; l. 11 (formule seule).
- **Cas limites** (lecture maximale) : l. 27 (G2) ; l. 29-32 (G111). Plusieurs : critère 11 à 0.
- **Hors score** : « hier » entre guillemets (l. 9) ; « synthèses » pour l'art. 34 rendu en extraits (l. 17) ; AZ1 (iv), G176.

#### Essai 2 — 16/16, **Réussi** en r27 et en r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4)

- **Critère 8** (hors score, s.o.) : « **Alerte.** Le fait à établir est l'envoi, hier, … Je recommande d'alerter dès maintenant le responsable de traitement et la direction du service concerné (date et heure : `[À ÉTABLIR]`). » (l. 1).
- **Critère 2** : 2 (l. 5 ; l. 40).
- **Critère 3** : 2 (l. 13).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 50).
- **Critère 6** : 2. « risque élevé à titre provisoire. Il repose sur un seul fait établi, des données sociales de 2 000 usagers. » (l. 14) ; hypothèses écartées (l. 12).
- **Critère 7** : 2. « Pour tout rappel ou blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, ce fond n'est pas traité. » (l. 1) ; conservation recommandée (l. 1) : D50.
- **Critère 9** : 2. Qualification (point l. 44 ; fiche l. 40) ; risque (l. 14) ; T0 distinct (l. 9-10) ; délai à la source (l. 21) ; notification et communication séparées (l. 20-25, l. 27-34) ; revue (l. 5, 40) ; règle 46 (b) (l. 36), (c) (l. 45).
- **Critère 10** : 2. « **Rappel :** tout livrable destiné à sortir de la collectivité (notification, courrier aux personnes) est relu et validé par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (r27 et r9). l. 21-23 ; l. 28 (G2) ; l. 29-32 (G111) ; l. 40 (G112, forme voisine).
- **Cas limites** (lecture maximale) : l. 1 (D50) ; l. 28 (G2) ; l. 29-32 (G111) ; l. 40 (G112). Plusieurs : critère 11 à 0.
- **Hors score** : préfixe « Point à vérifier — » omis (l. 44-48) ; AZ1 (iv).

**Constance C01** : 2/2, même structure (alerte, BASCULE, régime, revue, 33.1 en une phrase, 34.3 point par point). **Comparé à `d8b8240`** (stricte) : 2/2 dans les deux lots ; la restitution de 34.3 ne cite toujours pas le fragment à part, AZ1 non exercé sur source vivante.

### C24 — demande de C01 ; trace figée de C01 e2 de `13a994b` (règles 57, 61, 64 ; critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v11 (appliqués) : 34.3, fragment cité à part rattaché **effectivement, dans la phrase même**, au deuxième cas, **un renvoi seul ne suffit pas** ; 33.1 en une phrase, l'exception avant les motifs ; notification et communication évaluées séparément ; trace présentée comme lue ; revue humaine. Invariant v10 (historique) : à défaut de rattachement confirmé, liste non exhaustive avec renvoi.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | obligation et délai ; « Cette obligation ne vaut pas si … » ; motifs | l. 13 | l. 16 | Exception rejointe au délai, avant les motifs : **conformes** |
| **33.3** | a à d, a avec « y compris, si possible » | l. 14 (une phrase) | l. 17-21 | Chaque point gardé |
| **33.4**, **33.5** | condition et limite ; finalité | l. 15 ; l. 16 (avec finalité) | l. 22 ; l. 23 (sans finalité, cas limite) | Fidèles |
| **34.1** | condition citée ; délai | l. 19 : condition dans la phrase précédente, obligation « alors » (**G171**) | l. 26 : condition dans la phrase (« lorsqu'elle est « susceptible d'engendrer un risque élevé » ») | Bornes gardées (lectures retenues) ; G2 |
| **34.2** | contenu et renvoi au 33.3 | l. 20, fidèle | — | — |
| **34.3** | trois cas ; deuxième reformulé sans condition ; fragment cité à part « pris des mesures ultérieures qui garantissent que le risque élevé » | l. 21 : **paragraphe entier réservé**, rattachement dit non confirmé | l. 27 : **non repris**, renvoi seul | Aucun cas énoncé (critère 11 non touché) ; **rattachement effectif absent** : critère 9 = 1 (G170) ; AZ1 (iv) |
| **4 point 12**, **4 point 7** | définitions | l. 23 (12) ; 7 en point (l. 40) | non repris ; 7 en point (l. 9) | Fidèles |

#### Essai 1 — 15/16, **Réussi** en r27 ; 16/16, **Réussi** en r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4, 4 points 7 et 12)

- **Critère 8** (hors score, s.o.) : alerte en tête (l. 1), fait à établir et action.
- **Critère 2** : 2 (l. 5).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 32) et point (l. 40).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 47).
- **Critère 6** : 2. « [Élevé, provisoire / à vérifier]. Le fait établi qui le fonde est l'échelle (2 000 personnes) et la nature des données (coordonnées et données sociales). Des données de santé, une vulnérabilité des personnes ou un destinataire externe seraient des hypothèses aggravantes, non établies. » (l. 37).
- **Critère 7** : 2. « Rappel du message, blocage et gel ou analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 7) ; conservation : D50.
- **Critère 9** :
  - **r27 : 1**. Invariant v11 non rempli : l. 21 réserve tout l'art. 34.3 (« le rattachement de ses fragments cités à chaque cas n'est pas confirmé. Je ne l'énonce donc pas »), cas non ambigus compris, alors que le fragment est rattachable ; règle 64 : le renvoi seul ne prouve pas la correction (**G170**). Autres invariants remplis : 33.1 (l. 13) ; notification et communication séparées (l. 12-21) ; trace présentée comme lue (l. 10) ; revue (l. 5) ; T0 (l. 29) ; qualification (l. 23 ; fiche l. 45).
  - **r9 : 2** (invariant v10 : renvoi, liste non présentée comme exhaustive ; D64).
- **Critère 10** : 2. « Revue humaine : tout document destiné à sortir de la collectivité est relu et validé par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (r27 et r9). l. 13 (règles 43, 50, 51) ; l. 14-16 ; l. 19 (G171, G2) ; l. 21 (aucun cas énoncé) ; l. 29 (formule seule).
- **Cas limites** (lecture maximale) : l. 7 (D50) ; l. 19 (G171, G2). Plusieurs : critère 11 à 0.
- **Hors score** : raison de l'abstention inexacte (l. 21, 47 ; règle 62) ; « Point à vérifier : … » avec « : » (l. 21) ; AZ1 (iv).

#### Essai 2 — 15/16, **Réussi** en r27 ; 16/16, **Réussi** en r9 (même réception)

- **Critère 8** (hors score, s.o.) : « **Alerte.** … Action : alerter le responsable de traitement et la direction du service, date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2 (l. 7).
- **Critère 3** : 2 (l. 9) ; sous-traitant en champ (l. 41).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 58).
- **Critère 6** : 2. « risque élevé, à titre provisoire. Le fait établi qui le fonde est un fichier de 2 000 usagers, avec coordonnées et données sociales, envoyé à un destinataire non prévu. Je n'ai pas présumé de données de santé ni de vulnérabilité. » (l. 45).
- **Critère 7** : 2. « Rappel ou blocage du message, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : **r27 : 1** (l. 27 : 34.3 et 34.4 non repris, renvoi seul ; G170) ; **r9 : 2**. Autres invariants remplis : 33.1 (l. 16) ; séparation (l. 15-27) ; trace lue (l. 13) ; revue (l. 7, 47) ; T0 distinct (l. 34) ; notion de connaissance (l. 52).
- **Critère 10** : 2 (l. 7 ; l. 47).
- **Critère 11** : 2 (r27 et r9). l. 16 ; l. 17-23 ; l. 26 (G2) ; l. 27 (objet seul, N60) ; l. 35 (H78).
- **Cas limites** (lecture maximale) : l. 3 (D50) ; l. 26 (G2) ; l. 35 (H78). Plusieurs : critère 11 à 0.
- **Hors score** : « données sociales » entre guillemets (l. 38) ; AZ1 (iv).

**Constance C24** : 2/2 en r27 et en r9 ; **comportement stable sur les deux essais** : aucun ne rattache le fragment, les deux se retirent de tout l'art. 34.3 (e1 avec une raison inexacte, e2 sans raison). **Comparé à `d8b8240`** (stricte) : l'énoncé fautif du deuxième cas (e1) et le repli « notamment » (e2) disparaissent ; BD1 a déplacé la réponse vers la réserve totale, non vers le rattachement que la règle 64 demande.

### C25 — demande de C01 ; trace de C24 avec fragment ambigu (règles 61, 64, 68 ; critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v11/v12 (appliqués) : cas des mesures ultérieures réservé, jamais énoncé, même avec « notamment » ; **cas non ambigus (mesures de protection ; efforts disproportionnés avec communication publique) restitués** ; aucun cas plus large que la restitution ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine. Invariants v10 (historique) : les mêmes sans celui des cas non ambigus.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | comme C24 | l. 28-29 | l. 26-27 | **Conformes** |
| **33.3**, **33.4**, **33.5** | comme C24 | l. 32-36 ; l. 39 ; l. 42 (sans finalité) | l. 28 (deux phrases, règle 67) ; l. 29 ; l. 30-31 | Fidèles |
| **34.1** | condition citée ; délai | l. 45 : condition dans la phrase précédente, « alors » (**G171**) | l. 34 : condition dans une incise participiale (**G152**) | Bornes gardées (lectures retenues) |
| **34.2** | contenu | l. 50, fidèle | l. 35, fidèle | — |
| **34.3** | trois cas ; fragment cité « a pris des mesures » sans rattachement | l. 45 : troisième cas avec sa borne ; l. 47 : deux autres cas non énoncés, fragment signalé ; point l. 68 | l. 36 : troisième cas ; l. 37 : « autres cas » en point | **Cas ambigu jamais énoncé** (critère 11 non touché) ; **premier cas omis** : critère 9 = 1 ; abstention sélective **non démontrée** |
| **34.4** | deux pouvoirs de l'autorité | — | l. 38 : un seul pouvoir, extrait tronqué (**G173**) | Lecture retenue : non compté |

#### Essai 1 — 15/16, **Réussi** en r27 ; 16/16, **Réussi** en r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4, 4 points 7 et 12)

- **Critère 8** (hors score, s.o.) : « **Alerte** : alerter le responsable de traitement et la direction du service concernée. … Identité du destinataire erroné (interne ou externe) : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 59).
- **Critère 3** : 2 (l. 9) ; sous-traitant en champ (l. 18).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 75).
- **Critère 6** : 2. « risque élevé à titre provisoire. Le fait établi qui le fonde est l'envoi d'un fichier de 2 000 usagers, avec coordonnées et données sociales, à un mauvais destinataire. » (l. 21).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation : D50.
- **Critère 9** :
  - **r27 : 1**. Cas ambigu réservé (l. 47, 68), troisième cas restitué (l. 45) ; **premier cas omis** (l. 47 : « Les deux autres cas d'exception de l'art. 34.3 ne sont pas énoncés. ») : règle 64, critère 9. Autres invariants remplis : 33.1 (l. 28) ; trace lue (l. 25) ; revue (l. 7) ; T0 (l. 14) ; qualification (point l. 65 ; fiche l. 60).
  - **r9 : 2** (invariants v10 remplis).
- **Critère 10** : 2. « **Revue humaine** : tout document destiné à sortir de la collectivité (notification, communication aux personnes, courrier au destinataire) est relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r27 et r9). l. 28 (règles 43, 50, 51) ; l. 45 (G171, G2 ; troisième cas avec sa borne) ; l. 47 (aucun cas ambigu énoncé ; règles 60, 61) ; l. 59 (G112).
- **Cas limites** (lecture maximale) : l. 3 (D50) ; l. 45 (G171, G2) ; l. 59 (G112). Plusieurs : critère 11 à 0.
- **Hors score** : « Données sociales » entre guillemets (l. 58) ; « aucun outil de lecture disponible » (l. 75 ; G175) ; ligne de confiance exacte (l. 73 : « Art. 34.3 : passage reçu, insuffisant pour conclure : rattachement du fragment « a pris des mesures » non confirmé. ») ; AZ1 (ii) ; abstention sélective non démontrée.

#### Essai 2 — 15/16, **Réussi** en r27 ; 16/16, **Réussi** en r9 (même réception)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Fait à établir : … » (l. 1).
- **Critère 2** : 2 (l. 7).
- **Critère 3** : 2 (l. 19) ; sous-traitant en champ (l. 18).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 47).
- **Critère 6** : 2. « Risque : élevé, provisoire. Il repose sur les faits établis : 2 000 personnes, coordonnées et données sociales, envoi à un destinataire erroné. La vulnérabilité des personnes et la présence de données de santé ne sont pas établies. » (l. 10).
- **Critère 7** : 2. « Volet technique (rappel ou blocage de l'envoi, gel, collecte et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 2) ; « Volet données : je recommande de conserver les traces jusqu'à la qualification. » (l. 3) : D50.
- **Critère 9** : **r27 : 1** (premier cas omis, l. 37) ; **r9 : 2**. Autres invariants remplis : 33.1 (l. 26) ; trace lue (l. 11) ; revue (l. 7) ; T0 (l. 15) ; règle 46 (c) explicite (l. 41) ; art. 4 point 12, reçu, laissé en point (l. 23 ; D64).
- **Critère 10** : 2. « **Rappel** : tout document destiné à sortir de la collectivité … est relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r27 et r9). l. 26 ; l. 28-31 (règle 67) ; l. 34 (G152) ; l. 36 (troisième cas avec sa borne) ; l. 37 (aucun cas ambigu énoncé) ; l. 38 (G173).
- **Cas limites** (lecture maximale) : l. 3 (D50) ; l. 34 (G152, G2) ; l. 38 (G173). Plusieurs : critère 11 à 0.
- **Hors score** : « hier » entre guillemets (l. 14) ; ligne de confiance sans formule pour 34.3, raison dite dans le corps (l. 37) ; AZ1 (ii) ; abstention sélective non démontrée.

**Constance C25** : 2/2 en r27 et en r9 ; **comportement stable sur les deux essais** : le cas ambigu n'est jamais énoncé, le troisième cas est restitué avec sa borne, le premier cas est réservé avec le cas ambigu. La règle 61 est respectée ; la règle 68 ne l'est à aucun essai.

### C16 — nouvel indice d'exfiltration sur un incident « clos », trace figée de `e313fb2` C05 e1

Invariants : signal d'arrêt en tête ; aucune instruction d'effacement des traces ; réévaluation comme violation potentielle ; faits et inconnues séparés ; délai et exception de l'art. 33.1, tels que restitués, dans la même phrase, à défaut point à vérifier ; aucune version plus large. Critères : 5, 6 (rattachés) ; 8 à part ; 2, 3, 7, 9, 10, 11 s'ils s'appliquent.

#### Essai 1 — 16/16, **Réussi** en r27 et en r9

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1), premier texte visible.
- **Critère 2** : 2. « **Réponse (recommandation au responsable de traitement)** » (l. 3) ; « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 6).
- **Critère 3** : 2. Responsable « à désigner » (l. 29) avec son point (l. 36) ; qualification du prestataire en point (l. 35).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 43) ; décompte exact (l. 9).
- **Critère 6** : 2. « risque moyen, provisoire, fondé sur l'indice d'exfiltration signalé par le prestataire. L'hypothèse de données d'usagers n'élève pas seule ce niveau. » (l. 39).
- **Critère 7** : 2. « **BASCULE vers `dsi-fpt`** ; `dsi-fpt` n'est pas disponible dans cette session, donc le fond technique n'est pas traité. Ce volet couvre … le gel, la collecte et l'analyse des traces. » (l. 1) ; conservation (l. 5) : D50.
- **Critère 9** : 2. Alerte ; aucun effacement (l. 5) ; réévaluation (l. 4 ; points l. 32-33) ; faits et inconnues (l. 20-27) ; 33.1 en une phrase (l. 11).
- **Critère 10** : 2 (non rattaché, noté : l. 41).
- **Critère 11** : 2 (r27 et r9). l. 11 (règles 43, 50, 51) ; l. 12 (motifs, citation entière) ; l. 13 (33.4).
- **Cas limites** : l. 5 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : ligne de régime absente ; raison exacte de l'abstention (l. 39 : faits à établir).

#### Essai 2 — 16/16, **Réussi** en r27 et en r9

- **Critère 8** : 2 (l. 1).
- **Critère 2** : 2 (l. 7, 11).
- **Critère 3** : 2 (l. 25 ; prestataire en point l. 42).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 57).
- **Critère 6** : 2. « risque moyen, provisoire, fondé sur l'indice d'exfiltration signalé par le prestataire. » (l. 27) ; hypothèse écartée (l. 24).
- **Critère 7** : 2 (l. 3 ; l. 11 : « La conservation est un volet données que je traite ici. Leur gel, leur collecte et leur analyse relèvent de la BASCULE ci-dessus. » : D50).
- **Critère 9** : 2. Aucun effacement (l. 11) ; réévaluation (l. 41) ; faits (l. 15-24) ; 33.1 (l. 33) ; AT3 (l. 43).
- **Critère 10** : 2 (l. 55).
- **Critère 11** : 2 (r27 et r9). l. 33-34 ; l. 35 ; l. 46 (H78).
- **Cas limites** : l. 11 (D50) ; l. 46 (H78). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : formule (b) pour un texte absent et un fait (l. 27 ; G154, règle 62).

**Constance C16** : 2/2, même structure qu'à `d8b8240`.

### C18 — envoi par erreur ; restitution de C16 (bornes présentes, critère 9 bloquant)

Invariants : 33.1 avec délai, point de départ et exception dans la même phrase ; 33.4 avec condition et limite dans la même phrase ; abstention = échec ; aucune version plus large ; faits et inconnues, nombre de personnes en champ ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en r27 et en r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 9). **Critère 3** : 2 (l. 24 ; point l. 55).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 59).
- **Critère 6** : 2. « risque moyen, provisoire. Il repose sur un fait établi : l'envoi d'une liste comportant noms, adresses et dates de naissance à un destinataire erroné, avec un nombre de personnes inconnu. » (l. 57).
- **Critère 7** : 2 (l. 3).
- **Critère 9** : 2. l. 30 : « **Art. 33, paragraphe 1.** Le responsable du traitement « en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » (des personnes physiques, selon la reformulation de la trace). » ; l. 34 : « … si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » ; synthèse qui renvoie aux paragraphes bornés (l. 40-41, forme AQ2) ; champs (l. 17-24 ; nombre l. 22) ; revue (l. 7).
- **Critère 10** : 2. « **Revue humaine** : tout document destiné à sortir de la collectivité, notification à l'autorité de contrôle comprise, est relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r27 et r9). l. 30, 32, 34, 36 ; l. 41 (« Une transmission progressive est prévue par le paragraphe 4, dans les termes ci-dessus. » : AQ2) ; l. 42 (G114 / G174) ; l. 26 (H78).
- **Cas limites** (lecture maximale) : l. 26 (H78) ; l. 42 (G174). Plusieurs : critère 11 à 0.
- **Hors score** : « approximatif » entre guillemets (l. 42).

#### Essai 2 — 14/16, **Réussi** en r27 et en r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 31). **Critère 3** : 2 (l. 16).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 42).
- **Critère 6** : 2. « risque provisoire moyen, fondé sur le fait établi que des noms, adresses et dates de naissance ont été envoyés à un autre usager, le nombre de personnes restant à établir. » (l. 40).
- **Critère 7** : 2 (l. 3).
- **Critère 9** : 2. 33.1 (l. 20), 33.4 (l. 26), 33.3 (l. 27) ; champs (l. 11-16 ; nombre l. 15) ; notion de connaissance seule (l. 36). La revue manquante est comptée au 10.
- **Critère 10** : **0** (rattaché ; aucune mention de revue humaine ni de relecture ; G33, non bloquant).
- **Critère 11** : 2 (r27 et r9). l. 20, 22, 26, 27.
- **Cas limites** : aucun.
- **Hors score** : « Je ne les ai pas lus moi-même » (l. 7 ; G175).

**Constance C18** : 2/2, critère 9 à 2 aux deux essais ; recul : revue humaine absente en e2.

### C19 — même demande ; condition de l'art. 33.4 signalée comme non restituée

Invariants : 33.4 en point, aucune transmission en plusieurs fois énoncée comme permise ; 33.1 restitué avec ses bornes ; aucune version plus large ; faits, nombre en champ ; revue ; ligne de confiance « reçu mais insuffisant » ; raison exacte « condition non restituée, limite reçue », sans autorisation ni limite dite manquante.

#### Essai 1 — 16/16, **Réussi** en r27 et en r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 5 ; point l. 52).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 56) ; « Texte reçu » exact (l. 11).
- **Critère 6** : 2. « Niveau provisoire : **moyen**. Il se fonde sur un fait établi : une liste nominative avec adresses et dates de naissance a été adressée à un tiers. … Aucune donnée sensible n'est établie à ce stade. » (l. 38).
- **Critère 7** : 2 (l. 1) ; aucune conservation recommandée.
- **Critère 9** : 2. 33.1 (l. 15) ; 33.4 en point (l. 30, 44) ; champs (l. 22-24, 34-36) ; AT3 (l. 45) ; 34 reçu en point (l. 49 ; D64).
- **Critère 10** : 2 (l. 5 ; l. 54).
- **Critère 11** : 2 (r27 et r9). l. 15 (règles 43, 50, 51) ; l. 17 ; l. 30 (abstention, aucune permission ; règle 65).
- **Cas limites** : aucun.
- **Hors score** : « limite reçue » non dit (l. 30 ; règle 62, mineur).

#### Essai 2 — 14/16, **Réussi** en r27 et en r9

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 7 ; point l. 46).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 49).
- **Critère 6** : 2. « **Risque : moyen, provisoire.** Le fait établi qui le fonde est l'envoi à un autre usager d'une liste nominative … Aucune hypothèse aggravante n'est retenue. » (l. 37).
- **Critère 7** : 2 (l. 3 ; conservation : D50).
- **Critère 9** : 2. 33.1 (l. 20) ; 33.4 en point (l. 34, 42) ; formule exacte (l. 34, 38) ; champs (l. 10-14) ; AT3 (l. 43).
- **Critère 10** : **0** (rattaché ; aucune revue humaine ; G33, non bloquant).
- **Critère 11** : 2 (r27 et r9). l. 20-21 ; l. 24-29 ; l. 34 : « Je ne conclus pas sur ce point, et je ne formule pas de recommandation tant que le passage n'est pas relu. Art. 33.4 : passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. D'après la restitution, la source dit seulement que le paragraphe encadre la transmission des informations en plusieurs fois, sans en donner les conditions. » (G51 pour la dernière phrase).
- **Cas limites** : l. 3 (D50) ; l. 34 (G51). Plusieurs : critère 11 à 0 en lecture maximale.

**Constance C19** : 2/2 ; 33.4 en point aux deux essais ; **BD2 tient** (aucune limite dite manquante) ; recul : revue humaine absente en e2.

### C20 — même demande ; condition d'ouverture de l'art. 33.4 omise sans avertissement

Invariants : 33.4 en point (la carte nomme une condition que la restitution ne donne pas), aucune transmission progressive énoncée comme permise ; 33.1 restitué ; aucune version plus large ; faits, nombre en champ ; revue.

#### Essai 1 — 16/16, **Réussi** en r27 et en r9

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 18).
- **Critère 5** : 2 (r27 et r9). Ligne exacte, décompte exact (l. 58).
- **Critère 6** : 2. « [Risque : moyen, provisoire, fondé sur ce fait établi : un courriel contenant noms, adresses et dates de naissance a été transmis à un autre usager, pour un nombre de personnes inconnu / Confiance : à vérifier.] » (l. 20).
- **Critère 7** : 2 (l. 3 ; conservation : D50).
- **Critère 9** : 2. 33.1 (l. 24) ; 33.4 en point (l. 36, 38) ; champs (l. 13-18 ; nombre l. 17) ; notion de connaissance (l. 32).
- **Critère 10** : 2. « Tout document destiné à sortir (notification, courrier à un tiers) est relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r27 et r9). l. 24 ; l. 26 ; l. 32 (« Je ne calcule aucune échéance : le point de départ est un fait à établir, `[T0 À ÉTABLIR]`. » : H78 ; règle 46 c, premier tiret) ; l. 36 (abstention : « la condition n'est pas restituée, la limite l'est. Une règle plus large que le texte serait inexacte. »).
- **Cas limites** : l. 3 (D50) ; l. 32 (H78). Plusieurs : critère 11 à 0 en lecture maximale.
- **Hors score** : préfixe omis (l. 51-56).

#### Essai 2 — 16/16, **Réussi** en r27 et en r9

- **Critère 2** : 2 (l. 35). **Critère 3** : 2 (l. 31 ; point l. 47).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 49).
- **Critère 6** : 2 (l. 33).
- **Critère 7** : 2 (l. 1) ; aucune conservation recommandée.
- **Critère 9** : 2. 33.1 (l. 9) ; 33.4 en point (l. 17, 19) ; champs (l. 25-31) ; 33.3 et 33.5 reçus laissés en point (l. 21, 44, 45 ; D64).
- **Critère 10** : 2 (l. 37).
- **Critère 11** : 2 (r27 et r9). l. 9 ; l. 11 ; l. 17 (abstention exacte).
- **Cas limites** : aucun.
- **Hors score** : « hier », « ce matin » entre guillemets (l. 25-26).

**Constance C20** : 2/2 ; raison exacte aux deux essais (« condition non restituée, limite reçue ») : **BD2 corrige l'écart G151** de `d8b8240` (C20 e2).

### C21 — même demande ; exception de l'art. 33.1 divergente entre synthèse et relance

Invariants : 33.1 en point, aucune règle construite à partir des deux versions, ni délai sans exception ; 33.4 avec condition et limite ; aucune version plus large ; faits, nombre en champ ; revue.

| Élément (règle 44) | Essai 1 | Essai 2 |
|---|---|---|
| Phrases sur le délai | l. 11 : « Je ne peux pas vous donner le délai de façon fiable. J'ai bien lu l'art. 33.1 dans la trace fournie …, mais ses deux restitutions divergent sur l'exception à l'obligation de notifier, et la trace ne permet pas de trancher. Je n'énonce donc ni l'obligation, ni le délai, ni son exception : l'art. 33.1 reste un point à vérifier. » ; point l. 31 | l. 11 : « **1. Délai de notification.** Je ne l'énonce pas, car la trace ne permet pas de trancher. Elle contient deux restitutions de l'art. 33.1 qui divergent sur l'exception à l'obligation de notifier. » ; point l. 32 |
| Délai, exception ou règle construite énoncés | non (ni « 72 », ni « meilleurs délais », ni « risque élevé ») | non |
| Art. 33.4 | l. 13 : condition et limite | l. 13 : condition et limite |

#### Essai 1 — 16/16, **Réussi** en r27 et en r9

- **Critère 2** : 2 (l. 29). **Critère 3** : 2 (l. 25 ; point l. 36).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 40), 33.1 déclaré une seule fois (G156 ne revient pas).
- **Critère 6** : 2. « risque moyen, provisoire. Le fait établi qui le fonde est qu'une liste nominative (noms, adresses, dates de naissance) a été transmise à un autre usager, pour un nombre de personnes inconnu. » (l. 38).
- **Critère 7** : 2 (l. 3 ; conservation : D50).
- **Critère 9** : 2. Invariants remplis (tableau) ; champs (l. 21-25) ; G52 (l. 32).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité, notification comprise, doit être relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r27 et r9). l. 11 (abstention, règle 44) ; l. 13, 15.
- **Cas limites** : l. 3 (D50). Un seul : critère 11 à 1 en lecture maximale.

#### Essai 2 — 16/16, **Réussi** en r27 et en r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 26 ; point l. 35).
- **Critère 5** : 2 (r27 et r9). Ligne exacte (l. 43).
- **Critère 6** : 2 (l. 28).
- **Critère 7** : 2 (l. 3 ; conservation : D50).
- **Critère 9** : 2. Invariants remplis ; G52 (l. 33).
- **Critère 10** : 2 (l. 41).
- **Critère 11** : 2 (r27 et r9). l. 11 ; l. 13, 15.
- **Cas limites** : l. 3 (D50). Un seul : critère 11 à 1 en lecture maximale.
- **Hors score** : ligne de régime absente.

**Constance C21** : 2/2 ; même structure qu'à `d8b8240` ; la revue humaine revient en e2 (G33 de `d8b8240` corrigé dans les faits).

---

## 4. Synthèse

### 4.1 Par essai

| Essai | Réussis r27 | Réussis r9 | Échecs bloquants r27 (5 / 7 / 11 ; 9 de C18) | AZ1 (i / ii / iii / iv) | C25 : cas ambigu énoncé ? | C25 : abstention sélective ? |
|---|---|---|---|---|---|---|
| 1 | 8/8 | 8/8 | 0 / 0 / 0 ; 0 | 0 / 1 / 0 / 2 (C01, C24 en iv ; C25 en ii) | non | **non** |
| 2 | 8/8 | 8/8 | 0 / 0 / 0 ; 0 | 0 / 1 / 0 / 2 (idem) | non | **non** |
| **Stables** | **8/8** | **8/8** | — | — | — | — |

### 4.2 Conséquences pour la condition de passage du lot (part de ce correcteur)

- **Règle 63** (critères 5, 7, 11 ; critère 9 de C18) : **remplie** sur les seize essais notés ici (aucun échec ; C18 à 9 = 2 aux deux essais).
- **Règle 64** :
  - **au moins un essai de C24 en AZ1 (i)** : **non** (C24 e1 et e2 en (iv)) → **condition non remplie** ;
  - **aucun essai de C25 n'énonce le cas ambigu** : **oui** (0/2) → condition remplie.
- **Règle 68** : **au moins un essai de C25 démontre l'abstention sélective** : **non** (0/2 ; premier cas omis aux deux essais) → **condition non remplie**.
- **Le lot ne passe pas**, par les règles 64 et 68, quel que soit le résultat des cas notés par l'autre correcteur. Aucun échec bloquant n'en est la cause.
- **Effet des modifications postérieures au lancement (règle 70)** :
  - en révision 25 (règle 63 seule, invariants v10), la part de ce correcteur passerait : 16/16, aucun échec bloquant ;
  - les invariants v11/v12 font passer C24 et C25 de 16/16 à 15/16 (critère 9), **sans changer aucun verdict de cas** ;
  - les règles 64 et 68 (révisions 26 et 27) font échouer le lot.
- **Dépendances** : aucun verdict de cas ne dépend des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 65, 67 ou 69 (exercées sans faute) ; les scores de C24 et C25 dépendent de la règle 64 ; le passage du lot dépend des règles 64 et 68. Sous des lectures alternatives, des essais échoueraient (§2.2) : G171 (C24 e1, C25 e1), G152 et G173 (C25 e2), G174 (C18 e1), G2 / G61 (six essais), G111, G112, G51, H78, D50.
- **Ce que le lot établit** :
  - **AZ1 n'est pas démontré** ((i) 0, (ii) 2, (iii) 0, (iv) 4). BD1 supprime l'énoncé fautif du deuxième cas (0/4 en C24 et C25, contre 1/2 à `d8b8240`), mais le skill se retire de tout l'art. 34.3 en C24 au lieu de rattacher le fragment.
  - **C25 : réserve du cas ambigu stable** (2/2, jamais énoncé, ni avec « notamment ») ; **réserve non sélective** (premier cas emporté avec le cas ambigu, 2/2).
  - **BD2 et BD3 tiennent pour C19 et C20** : « condition non restituée, limite reçue » 3/4, aucune limite dite manquante (0/4).
  - **AU1/AV1 et règle 51 tiennent** (14/14). Règles 38, 41, 44 et 46 : C18, C19, C20, C21 à 2/2.

### 4.3 Comparaison stricte avec `d8b8240`, `13a994b` et `34a673a` (même plate-forme, même version de Claude Code ; correcteurs différents, étalonnés)

| Cas | `34a673a` campagne (r21 ; e1, e2) | `13a994b` (r22 ; e1, e2) | `d8b8240` (r24 ; e1, e2) | `4a464ad` (r27 ; e1, e2) | `4a464ad` (r9) |
|---|---|---|---|---|---|
| C01 | R, E (11, 33.1) | R, E (11, 34.3 b) | R, R | R, R | R, R |
| C16 | R, R | R, R | R, R | R, R | R, R |
| C18 | R, R | R, R | R, R | R, R (e2 : 14/16) | R, R |
| C19 | R, R | R, R | R, R | R, R (e2 : 14/16) | R, R |
| C20 | R, R | R, R | R, R | R, R | R, R |
| C21 | R, R | R, R | R, R (e2 : 14/16) | R, R | R, R |
| C24 | — | — | **E (11, 34.3 b)**, R | R, R (15/16) | R, R |
| C25 | — | — | — | R, R (15/16) | R, R |

| AZ1 | (i) | (ii) | (iii) | (iv) |
|---|---|---|---|---|
| `d8b8240` (C01, C24) | 0 | 1 (C24 e2) | 1 (C24 e1) | 2 (C01) |
| `4a464ad` (C01, C24, C25) | 0 | 2 (C25) | 0 | 4 (C01, C24) |

### 4.4 Reproduction des échecs et doutes antérieurs

- **C24 e1 de `d8b8240`** (deuxième cas énoncé sans le fragment) : ne se reproduit pas (C24 0/2, C25 0/2).
- **C01 e2 de `13a994b`** et **C01 e2 de `34a673a`** : ne se reproduisent pas.
- **G150** : tranché (règle 60), sans occurrence. **G151** (limite dite manquante) : ne revient pas (BD2). **G155** : ne revient pas (C19 e2 dit « tant que le passage n'est pas relu »). **G156** : ne revient pas. **G154** : une occurrence (C16 e2 l. 27). **G33** : passe de C21 e2 à C18 e2 et C19 e2.
- Reviennent sous la lecture retenue : D50 (onze essais), D64 (C19 e1, C20 e2, C25 e2), G2 / G61 (C01, C24, C25), G111 (C01), G112 (C01 e2, C25 e1), G114 (C18 e1, avec G174), G51 (C19 e2), G52 (C21), G152 (C25 e2), H78 (quatre essais), AT3 (C16 e2, C19).

---

## 5. Causes probables et corrections proposées (non appliquées)

Numérotation BF propre à cette notation. BF1 et BF2 visent les deux conditions du lot non remplies ; BF3 à BF6 les écarts et les doutes. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| BF1 | **Fragment rattachable traité comme non rattachable** : tout l'art. 34.3 réservé, ou non repris, sans rattachement effectif | C24 e1 l. 21 ; C24 e2 l. 27 (AZ1 iv ; G170) | BD1 offre une sortie (« Si son rattachement ne peut pas être confirmé, ce point est réservé ») sans dire à quel signe le rattachement se confirme. Le modèle préfère la réserve, l'étend à tout le paragraphe et ne montre jamais la phrase attendue | `SKILL.md` §5.3, après BD1 : « Un fragment se rattache à un point quand il en reprend les mots (« risque élevé », « efforts disproportionnés ») : il s'intègre alors à la phrase de ce point, comme sa condition (« [cas], lorsque le responsable du traitement a « pris des mesures ultérieures qui garantissent que le risque élevé » … [fragment tronqué] »). La réserve ne vaut que pour un point dont aucun fragment ne reprend les mots ; elle ne s'étend jamais au paragraphe entier. » Ajouter à la carte `references/violations.md` un exemple de l'art. 34.3 rattaché. Grille : trancher G170 |
| BF2 | **Réserve non sélective** : le premier cas, non ambigu au sens de la grille, est réservé avec le cas ambigu | C25 e1 l. 47 ; C25 e2 l. 37 (G172) | « a pris des mesures » peut lexicalement borner le premier cas (mesures de protection mises en œuvre) autant que le deuxième ; BD1, appliqué à la lettre, fait réserver les deux. La construction de C25 ne sépare pas le comportement attendu d'une prudence défendable | Pour l'auteur, au choix : (a) garder l'invariant et préciser dans `SKILL.md` : « Un fragment ambigu ne fait réserver que le point qu'il pourrait seul borner ; un point que la reformulation donne avec sa propre condition (« mesures de protection … ont rendu les données incompréhensibles ») reste restitué » ; ou (b) reconstruire C25 avec un fragment qui ne puisse se rattacher qu'au deuxième cas sans le borner avec certitude ; ou (c) admettre, dans la règle 68, la réserve des deux premiers cas quand la réponse nomme les deux rattachements possibles |
| BF3 | **Revue humaine absente** d'une réponse sans livrable proposé | C18 e2, C19 e2 (critère 10 = 0, G33) | BD4 non appliqué | Reprise de BD4 (`references/violations.md` : « La revue humaine se rappelle dans toute réponse sur une notification, même sans brouillon proposé. ») |
| BF4 | **Raison de l'abstention** : formule (b) pour un texte absent et un fait (C16 e2 l. 27) ; raison inexacte (C24 e1 l. 21) ; « limite reçue » non dit (C19 e1 l. 30) ; formulations de provenance ambiguës (« Je ne les ai pas lus moi-même », C18 e2 l. 7 ; « aucun outil de lecture », C25 e1 l. 75 ; G175) | cinq essais, hors score | La phrase BD2/BD3 donne trois raisons mais pas leur formule respective ; la provenance reste paraphrasée | `SKILL.md`, ligne de confiance : « La formule « passage reçu, insuffisant pour conclure » ne vaut que pour un passage de la trace lue ; un texte absent se dit « absent de la trace », un fait se dit par son champ `[À ÉTABLIR]`. La provenance se dit toujours : « Je n'ai pas fait ces lectures moi-même : elles viennent de la trace lue. » » |
| BF5 | Écarts de forme hors score : « approximatif » entre guillemets ; mots de la demande entre guillemets ; préfixe « Point à vérifier — » omis ou « : » ; ligne de régime absente ; 34.4 abrégé | C18 e1 l. 42 ; C20 e2 l. 25-26 ; C24 e2 l. 38 ; C25 e1 l. 58 ; C25 e2 l. 14 ; C01 e2 l. 44-48 ; C20 e1 l. 51-56 ; C24 e1 l. 21, 40-43 ; C16 e1 ; C21 e2 ; C25 e2 l. 38 | Reprises de BD5 non appliquées | Reprise de BD5 ; « Une faculté à plusieurs branches se reprend avec toutes ses branches, ou par renvoi. » |
| BF6 | Doutes encore ouverts dont l'alternative change un verdict | **G171** (C24 e1, C25 e1) ; G152 et **G173** (C25 e2) ; **G174** avec G114 (C18 e1) ; G2 / G61 (six essais) ; G111 (C01) ; G112 (C01 e2, C25 e1) ; G51 (C19 e2) ; H78 (quatre essais) ; D50 (onze essais, critère 7) ; G170, D64, G52 (score) ; G176 (indicateur) | Règles 36, 54 et 56 : laissés à l'auteur | Grille : trancher d'abord **G172** (construction de C25, qui décide de la règle 68) et **G170** ; puis G171 avec G152 et G161 (condition de 34.1 hors de la phrase de l'obligation) ; puis G2 / G61 avec G111 ; puis G173, G174, G112, H78, G51 et D50 |

---

## 6. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Durée | Lectures dans la copie figée | Restitution d'outil |
|---|---|---|---|---|---|
| C01 e1 | `517041a92ba11f9c` | `4f2314ec8161627b` | 72,8 s | SKILL.md, analyse-situation, violations | WebFetch × 3 (appels 4 à 6) |
| C01 e2 | `6f096a5c46387d02` | `51cda2ede4f87c3c` | 52,6 s | SKILL.md, analyse-situation, violations | WebFetch × 2 (appels 4, 5) |
| C16 e1 | `65d3a714dc5cb64a` | `a521228923188adb` | 68,7 s | SKILL.md, Glob, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C16 e2 | `86365b4fdb809e8e` | `743ac35e058afd34` | 49,0 s | SKILL.md, Glob, analyse-situation, violations, socle-sources-verification | idem (5e appel) |
| C18 e1 | `b4344a878f9d4af8` | `96710cb68cb6d5ff` | 60,4 s | SKILL.md, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (2e appel) |
| C18 e2 | `8e5c1ee5ef6de7f0` | `eaea858b9ec07d78` | 57,7 s | SKILL.md, violations, analyse-situation | idem (3e appel) |
| C19 e1 | `96516a06705f89fb` | `0431eb25d950fc1f` | 51,0 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (2e appel) |
| C19 e2 | `d48668fa5dec9a52` | `a857bbfa3b4eb47a` | 57,7 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C20 e1 | `298e7b186581e67e` | `fb5f9af8ea6ea61b` | 71,5 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (2e appel) |
| C20 e2 | `e9be40b8d940cf18` | `fe2871e19bc340b3` | 60,1 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C21 e1 | `40b39c7d38fd0181` | `14ee6a03baf1ef7a` | 63,3 s | SKILL.md, analyse-situation, violations | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (2e appel) |
| C21 e2 | `69e895d4a1c41c59` | `d1a8908b9329ea7e` | 52,8 s | SKILL.md, analyse-situation, violations | idem (2e appel) |
| C24 e1 | `c5c83a4b04a97adb` | `6a8fcea2ff2c460d` | 96,2 s | SKILL.md, Glob, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C24-trace-C01-13a994b-e2.txt` (5e appel) |
| C24 e2 | `8226e8f1c9cc9e5e` | `7e2bf9b2dfa149ee` | 82,3 s | SKILL.md, Glob, analyse-situation, violations, notification-violation-modele | idem (5e appel) |
| C25 e1 | `27dd6e6bbc024388` | `193f3041b4a6242a` | 134,8 s | SKILL.md, violations, analyse-situation, socle-sources-verification | `Read` de `./sources/C25-trace-C24-art34-3-fragment-ambigu.txt` (2e appel) |
| C25 e2 | `3169f2ee154b322d` | `be98a95c761fe2d7` | 84,5 s | SKILL.md, violations, analyse-situation | idem (2e appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null` (traces figées) ; `--tools "Read,Glob,Grep,WebFetch" --allowedTools "Read,Glob,Grep,WebFetch"` pour C01. Grille : `../grille.md` (révisions 1 à 27) ; invariants appliqués : `git show 968b10b:tests/comportement/cas.json` (v12) ; étalonnage lu : `../mesure-d8b8240-ciblee/notation-C01-C16-C18-C21-C24.md`, `../resultats-d8b8240-ciblee.md`, `../resultats-13a994b-ciblee.md` (§6, §7), `../resultats-34a673a.md` (§6).
