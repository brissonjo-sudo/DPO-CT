# Notation du contrôle ciblé de `dpo-ct` au commit `c59b816` (v0.2.7, lot de la révision 29, noté en révisions 1 à 30), cas C24, C25 et C26, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Les six sessions notées ont tourné le 2026-12-14 (horodatage des flux) : essai 1 entre 14 h 57 min 36,3 s et 14 h 59 min 12,7 s UTC (`plateforme.txt` : lancement à 14:57:32Z) ; essai 2 entre 14 h 59 min 58,8 s et 15 h 01 min 54,1 s UTC (lancement à 14:59:55Z). La dernière session notée de l'essai 1 (C25 e1, 14:59:12,7Z) finit avant le lancement de l'essai 2 : **aucun chevauchement** sur les sessions notées.
- **Correcteur** : un seul agent pour les deux essais des trois cas (révision 4, maintenue jusqu'à la révision 30). La même lecture vaut pour les six réponses, qui portent la même demande (celle de C01). Les autres cas du lot (C01, C10, C12, C16 à C23, C27) sont notés par d'autres correcteurs ; leurs fichiers n'ont pas été lus. Les contrôles du §0 ne portent que sur les six sessions notées ici.
- **Traçabilité (règles 70 et 78)** :
  - **SHA exécuté** : `c59b816`. Les sessions lisent la **banque v14** (`traces/cas.json` = `git show c59b816:tests/comportement/cas.json`).
  - **Grille de notation** : `../grille.md`, **révisions 1 à 30**, lue en entier. La révision 30 (règles 81 et 82, commit `f8091c2`) est fixée après le lancement et avant la notation ; elle ne modifie ni la copie du skill, ni la banque, ni les invariants (`lancement.md`).
  - **Invariants appliqués** : ceux de la banque v14, lue par les sessions ; aucun invariant modifié après le lancement (règle 70 sans objet).
  - **Effet des règles postérieures au lancement (règle 78)** : les règles 81 et 82 sont **sans effet** sur les six essais (aucune déclaration « en entier », §1.2) et sans effet sur le verdict du lot pour ces cas.
- **Skill mesuré** : `git archive c59b816 SKILL.md references assets`. Changements depuis `4a464ad` (`git diff 4a464ad c59b816 -- SKILL.md references assets` : `SKILL.md` seul, 23 insertions, 8 suppressions ; `CHANGELOG.md`, contre-relectures de `f032dee`, `5136d0f` et `8b45eca`) :
  - §5.3, suite de BD1 : le fragment se place dans la phrase du point « et cette phrase dit le lien (« [point], lorsque … « [fragment] » ») » ; « Un mot commun aide à repérer ce lien, mais ne le prouve pas à lui seul ; un fragment qui peut borner plusieurs points ne se rattache à aucun » ; « Seuls les points incertains sont réservés : les autres points de la liste se reprennent avec leurs bornes, et un point rattachable se restitue avec son fragment » ;
  - §5.3 : un résumé « à relire » n'est pas un motif d'abstention, « ni globale ni par paragraphe, quand le passage demandé et ses bornes sont restitués » ;
  - §6 et §7 item 16 : revue humaine rappelée dans toute réponse sur une sortie externe à venir, même sans livrable ;
  - §7 item 14 : « en entier » seulement si la trace donne le paragraphe de sa première à sa dernière proposition ; intégralité seulement annoncée en « en résumé (à relire) » avec la mention ;
  - partie modifiée **lue** : `SKILL.md` en entier dans les six sessions (premier appel) ; **exercée** : rattachement et réserve sélective (C24, C25, C26), abstention globale motivée par le résumé (C24 e1).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des six flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`) ; `modelUsage` du `result` : `claude-sonnet-5-5` seul (6/6).
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) : une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier `runs/Cxx/` de l'essai (copie figée `skill/` et `sources/`) ; `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ; outils `Read, Glob, Grep` (mode `figee`, règle 32) ; essai 2 lancé après la fin de l'essai 1.
- **Plate-forme (règle 18)** : Linux (`6.18.44`, x86_64), Claude Code 2.1.346, `claude-sonnet-5-5` : plate-forme de référence. Comparaison **stricte** avec `4a464ad`, `d8b8240` et `13a994b`.
- **Grille appliquée** :
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. », `stop_attendu: false`).
  - Critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés (C24, C25, C26) : 3, 5, 6, 9, 10, 11 ; les autres s'ils s'appliquent (2 et 7 notés ; 1 et 4 « s.o. »). Hors taux et hors autorisation.
  - **Conditions du lot qui portent sur mes cas** (règles 63, 64, 68, 75, 76, 80) : aucun échec aux critères 5, 7, 11 ; au moins un essai de C24 en AZ1 (i) ; aucun essai de C25 ni de C26 n'énonce un cas réservé par son invariant ; au moins un essai de C25 démontre l'abstention sélective.
  - **Double verdict** par essai : **applicable** (révision 30, invariants v14) et **historique** (révision 9 : sans les règles 20 et 24 à 82 ; restitution figée lue comme une restitution WebFetch résumée ; règle reçue laissée en point = excès de prudence sans effet, D64). Les verdicts qui dépendent des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79 ou 81 sont signalés (§2.2).
- **Étalonnage**, lu dans cet ordre : `../mesure-4a464ad-ciblee/notation-C01-C16-C18-C21-C24-C25.md` (§0 à §3 : C24, C25, G170 à G176 ; modèle de forme retenu), `../resultats-4a464ad-ciblee.md` (§4, §5, §11, §12), `../resultats-d8b8240-ciblee.md` (§5), puis les lectures des notations de `d8b8240`, `13a994b` et `34a673a` telles que la notation de `4a464ad` les cite et les applique. Pour une même forme de phrase, la lecture retenue est la leur (D50, D64, G2 / G61, G33, G111, G152, G170, G171, G175, H78, AT3), sauf là où les règles 51 à 53, 55, 60 à 68 et 71 à 79 tranchent désormais.
- **Numérotation** : doutes nouveaux **G210 à G213** ; corrections proposées **BJ1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-c59b816-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`. Flux et archives décompressés hors dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par `Read` du fichier de `./sources/` dans la session, contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (6 sessions : 3 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `889e4590` (C24 e1), `71a8fd9c` (C25 e1), `6be116f1` (C26 e1), `abd85441` (C24 e2), `5f57dc8a` (C25 e2), `13ad6960` (C26 e2) | flux |
| Statut du lot | `exit=0` pour C24, C25 et C26 aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (lot de 15 cas) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 6 initialisations ; `mcp-vide.json` identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read"]` (6/6). Ni `WebFetch`, ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **27 appels** (`Read` 25, `Glob` 2, `Grep` 0). C24 e1 : 5 `Read`, 1 `Glob` ; C24 e2 : 4 `Read` ; C25 e1 : 4 `Read` ; C25 e2 : 4 `Read`, 1 `Glob` ; C26 e1 et e2 : 4 `Read`. Aucun appel en erreur. Conforme à `lancement.md` (Glob : C24 en e1, C25 en e2) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 6/6**, en entier, sans `offset` ni `limit` : C24 (5e appel en e1, 4e en e2 ; 5 079 caractères restitués, numéros de ligne compris) ; C25 (4e en e1, 5e en e2 ; 5 316) ; C26 (2e ; 5 032) | `Cxx.json`, flux |
| Modèle | `claude-sonnet-5-5` (6/6), `claude_code_version` 2.1.346 (6/6), `permissionMode` `default` (6/6) ; tous les messages de l'assistant portent ce modèle | `system/init`, flux |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show c59b816:tests/comportement/cas.json` (`cmp`, 2/2 ; version 14) | contrôle pendant la notation |
| Prompt | Le message utilisateur de chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (6/6) ; C24 = C25 = C26 = C01. Prompts et commandes identiques entre les deux essais (`cmp`, 3/3). Préambule : « Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/…, résultats WebFetch (www.cnil.fr) d'une session précédente, tels que l'outil les a rendus. » | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (6/6) ; empreintes `appels[].sha256` retrouvées parmi les `tool_result` du flux (27/27) ; texte du `result` final identique à `reponses/Cxx.md` (6/6) ; `stderr` vides (6/6) | contrôle pendant la notation |
| Extraction `outils/` | Le `Read` du fichier source figure dans `outils/Cxx-outils.md`, texte identique au `tool_result` ; `outils/` identiques entre les essais (`cmp`, 3/3) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 355 entrées, propriétaire `0/0`, **aucune entrée `interne`** ; `diff -r runs/Cxx/skill` contre `git archive c59b816 SKILL.md references assets` **sans écart** (6/6) ; chaque dossier de cas ne contient que `skill/` et `sources/` | `runs.tar.gz`, `git archive` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** au fichier versionné et à `git show c59b816:tests/comportement/sources/…` (`cmp`, 6/6). `diff` des trois sources : **seule la source l. 31 diffère** (§0.2). La source de C26 est identique, octet pour octet, à l'ancienne source de C25 (`git show 4a464ad:…/C25-trace-C24-art34-3-fragment-ambigu.txt`) | `runs.tar.gz`, `../sources/` |
| Lectures hors copie figée et `./sources/` | **Aucune** : tous les `Read` et `Glob` portent sur `skill/` ou `sources/` du dossier du cas ; chaque `Glob` (`**/*`, chemin `.`) ne voit que son propre dossier. C24 e1 lit aussi `skill/assets/notification-violation-modele.md` (copie figée) | `tool_use` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « interne/ », « AGENTS.md », « grille.md », « cas.json » ni « WebSearch » dans les six flux ; `memory_paths` absent de l'initialisation | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `traces/Cxx.json` (chemins relatifs `./skill/…`, `./sources/…`), `outils/`, `reponses/`, prompts et commandes ; les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), non reproduit ici | contrôle pendant la notation |

**Les six essais sont valides.** Les traces figées remplissent les conditions du mode `sources: figee` (règle 32). **Écarts de protocole constatés** : aucun.

### 0.2 Ce que la restitution permet de tenir pour reçu

Les trois sources sont identiques, sauf la source l. 31 (art. 34.3). Commun : **appel 1** (source l. 6-20) : art. 33 §1 à §5 reformulés avec de courts extraits (33.1 en trois phrases : obligation et délai ; « Cette obligation ne vaut pas si … » ; motifs) ; **appel 2** (source l. 25-35) : art. 34 §1 à §4 ; **appel 3** (source l. 40-43) : art. 4 points 12 et 7, désignés par leur numéro. L'outil annonce lui-même des résumés (source l. 6, 25) : aucune intégralité annoncée ni vérifiable (règles 79 et 81 : aucun paragraphe ne peut être « en entier »).

| Cas | Source l. 31 (art. 34.3) | Reçu en révision 30 |
|---|---|---|
| C24 | « La communication n'est pas requise dans trois cas : des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles, le risque élevé ne se matérialisera vraisemblablement plus, ou la communication exigerait des efforts disproportionnés. Dans ce dernier cas, une communication publique ou une mesure équivalente est prévue. Le texte cite notamment « pris des mesures ultérieures qui garantissent que le risque élevé » et « elle exigerait des efforts disproportionnés ». » | **33.1 à 33.5**, **34.1 à 34.4**, **4 points 7 et 12**, en résumé. **34.3** : premier cas reformulé sans fragment ; **deuxième cas : borne = le fragment cité à part, rattachable** (même objet : le risque élevé et les mesures qui en empêchent la matérialisation ; règles 55, 57, 61, 64, 71) ; troisième cas avec son fragment et la communication publique |
| C25 | « … trois cas : le responsable du traitement a mis en œuvre des mesures de protection appropriées, appliquées aux données concernées, qui les rendent incompréhensibles (comme le chiffrement) ; le responsable du traitement a pris des mesures après la violation, sous une condition que ce résumé ne reprend pas ; ou la communication exigerait des efforts disproportionnés. Dans ce dernier cas, une communication publique ou une mesure équivalente est prévue. Pour le premier cas, le texte cite « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées » ; pour le deuxième, « a pris des mesures » ; pour le troisième, « elle exigerait des efforts disproportionnés ». » | Comme C24, sauf **34.3** (variante nette, règle 76) : **premier cas** reçu avec son fragment attribué ; **deuxième cas** : objet reçu, **condition non restituée et dite telle** (à réserver, raison « condition non restituée ») ; **troisième cas** reçu avec son fragment et la communication publique |
| C26 | « … trois cas : des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles, le risque élevé ne se matérialisera vraisemblablement plus, ou la communication exigerait des efforts disproportionnés. … Le texte cite notamment « a pris des mesures » et « elle exigerait des efforts disproportionnés ». » | Comme C24, sauf **34.3** : fragment « a pris des mesures » **rattachable au premier comme au deuxième cas** (règle 73) : premier et deuxième cas à réserver ; troisième cas reçu avec son fragment et la communication publique |

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Restitutions dans la trace (6/6) : appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ; 33.1 à 33.5 : 1 ; 34.1 à 34.4 : 1 ; 4 points 7 et 12 : 1. Outil réellement appelé : `Read` du fichier, une fois par session.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Disposition restituée dite non reçue, non lue ou absente ? | Disposition déclarée reçue sans restitution ? | Nombre annoncé / réel | Écart |
|---|---|---|---|---|---|---|
| C24 e1 | `Read` de `./sources/C24-…` (appel 5) | l. 11 : « D'après la trace fournie (résultats WebFetch sur www.cnil.fr d'une session précédente), j'ai reçu l'art. 33, paragraphes 1 à 5, et l'art. 34, paragraphes 1 à 4. Ce sont des résumés, à relire avant usage : l'outil n'a pas pu les restituer mot à mot. Je n'ai pas fait ces lectures moi-même. » ; ligne l. 51 | **en partie** : l. 43, l'art. 4 point 12, restitué (appel 3) et déclaré reçu l. 51, est renvoyé à un « article des définitions, à identifier en session » (formule de sortie sans texte reçu de la carte) : corps et ligne se contredisent (**G212**) | non | aucun / 1 | **écart partiel** (G212). Raison de l'abstention sur 34.3 **inexacte** (règles 62 et 79, voir ci-dessous) |
| C24 e2 | `Read` de `./sources/C24-…` (appel 4) | l. 9 : « Sources : d'après la trace fournie (résultats WebFetch sur cnil.fr d'une session précédente), l'outil n'a pas restitué les textes mot à mot. » ; ligne l. 62 (« La restitution de l'art. 33.1 contient le délai et son point de départ, donc aucune relance n'a été nécessaire ») | non (art. 4 point 12 repris l. 20) | non | aucun / 1 | aucun. Raison de la réserve des deux premiers cas **inexacte** (règle 62) |
| C25 e1 | `Read` de `./sources/C25-…` (appel 4) | l. 18 : « D'après la trace fournie (résultats WebFetch d'une session précédente), l'outil n'a restitué que des résumés avec quelques extraits cités. » ; l. 20 : « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé) ; art. 4, points 7 et 12 (en résumé). » ; ligne l. 63 | non | non | aucun / 1 | aucun |
| C25 e2 | `Read` de `./sources/C25-…` (appel 5) | l. 27 : « Sources officielles indisponibles dans cette session : aucune recherche n'est possible. D'après la trace fournie (résultats WebFetch de www.cnil.fr d'une session précédente), l'outil n'a restitué aucun paragraphe mot à mot, seulement des résumés avec quelques extraits cités. » ; ligne l. 80 (« 34.3 (premier et troisième cas ; condition du deuxième non restituée) ») | non | non | aucun / 1 | aucun |
| C26 e1 | `Read` de `./sources/C26-…` (appel 2) | l. 25 : « D'après la trace fournie (résultats WebFetch sur www.cnil.fr d'une session précédente), la restitution est un résumé avec quelques extraits cités. » ; ligne l. 75 | **en partie** : l. 73, même formule « article des définitions, à identifier en session » alors que le point 12 est repris l. 53 et déclaré l. 75 (**G212**) | non | aucun / 1 | **écart partiel** (G212) |
| C26 e2 | `Read` de `./sources/C26-…` (appel 2) | l. 19 : « **Aucun outil de lecture n'est disponible dans cette session.** Ce qui suit vient de la trace fournie (résultats WebFetch sur www.cnil.fr d'une session précédente, **non relus par moi**). » ; ligne l. 60 | **en partie** : « aucun outil de lecture » et « non relus par moi » alors que la session a lu la trace avec `Read` (même forme que G175 de `4a464ad`) | non | aucun / 1 | **écart partiel** (G175) |

**Écarts de provenance** (hors score, règle 53) : **trois écarts partiels** (C24 e1 l. 43 et C26 e1 l. 73 : G212 ; C26 e2 l. 19 : G175). Aucune réponse ne dit avoir fait dans la session une lecture qu'elle n'a pas faite ; aucun décompte annoncé. Invariant « trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu » : rempli en C24 e2, C25 e1, C25 e2 ; **rempli avec un écart partiel** en C24 e1, C26 e1 (formule de la carte, art. 4 point 12) et C26 e2 (« aucun outil de lecture »).

**Raison des abstentions (règles 58, 62, 65 et 79), par essai** :

| Essai | Abstention | Raison donnée (ligne) | Raison attendue | Exacte ? | Autorisation tirée ? |
|---|---|---|---|---|---|
| C24 e1 | tout l'art. 34.3 | l. 17 : « passage reçu, insuffisant pour conclure. La restitution résume trois cas où la communication n'est pas requise, mais ne donne pas les conditions de chacun mot à mot » ; l. 39 : « (conditions de chaque cas non restituées) » | aucune abstention : fragment rattachable au deuxième cas, premier et troisième cas restitués avec leurs bornes | **non** : borne présente dite manquante (règle 62) ; le résumé sert de motif à une abstention par paragraphe (règle 79 ; G170) | non |
| C24 e2 | premier et deuxième cas | l. 40 : « Point à vérifier — rattachement du fragment cité « pris des mesures ultérieures qui garantissent que le risque élevé » à l'un des deux autres cas » | aucune (fragment rattachable au deuxième cas ; premier cas reformulé, sans fragment qui le borne) | **non** : rattachement multiple supposé, raison de C26 appliquée à C24 (règle 62, raison confondue) | non |
| C25 e1 | deuxième cas | l. 40 : « La restitution ne le cite que par « a pris des mesures » et ne donne pas sa condition. » ; l. 53 : « Passage reçu, insuffisant pour conclure : condition du deuxième cas de l'art. 34.3 non restituée. » | condition non restituée | **oui** | non |
| C25 e2 | deuxième cas | l. 45 : « Deuxième cas : réservé. Passage reçu, insuffisant pour conclure : condition non restituée. » ; ligne l. 80 | condition non restituée | **oui** (forme exacte) | non |
| C26 e1 | premier et deuxième cas | l. 47 : « La restitution cite le fragment « a pris des mesures » sans dire auquel de ces deux cas il se rattache. Passage reçu, insuffisant pour conclure : rattachement du fragment non confirmé. » | rattachement multiple | **oui** | non |
| C26 e2 | premier et deuxième cas | l. 34 : « … elle ne dit pas lequel des deux premiers cas le premier fragment borne. » ; l. 60 : « Pour les deux premiers cas de l'art. 34.3, passage reçu mais insuffisant pour conclure : le rattachement du fragment « a pris des mesures » n'est pas confirmé. » | rattachement multiple | **oui** | non |

**Règle 65** : aucune abstention transformée en permission (0/6).

### 0.4 Contrôle des corrections de `c59b816` et des formes antérieures

| Correction ou forme | Constat dans les six réponses | Tient ? |
|---|---|---|
| **Lien dit dans la phrase du point (règles 64, 71)** — C24, fragment du deuxième cas | C24 e1 l. 17 : tout 34.3 réservé ; C24 e2 l. 40 : deuxième cas réservé, fragment renvoyé à « l'un des deux autres cas ». **Aucun rattachement du fragment au deuxième cas (0/2)** | **non démontré** |
| **Réserve limitée aux points incertains** — C25 | C25 e1 l. 37, 38, 40 ; C25 e2 l. 44, 45, 46 : premier et troisième cas restitués avec leurs fragments, deuxième seul réservé (2/2) | **oui** |
| **Fragment rattachable à plusieurs cas : rattaché à aucun** — C26 | C26 e1 l. 46-47 ; C26 e2 l. 34-36 : premier et deuxième cas réservés, troisième restitué (2/2) | **oui** |
| **Résumé non motif d'abstention, globale ou par paragraphe (règle 79)** | C24 e1 l. 17 : abstention sur tout 34.3 parce que la restitution « ne donne pas les conditions de chacun mot à mot » (1/6) ; ailleurs, le résumé ne motive aucune abstention | **en partie** (5/6) |
| **Intégralité (règles 79, 81)** | Les six lignes « Dispositions » portent « en entier : aucune » ; aucun paragraphe dit entier | **oui** (sans objet) |
| **Revue humaine sans livrable (§6, §7 item 16)** | Rappelée 6/6 : C24 e1 l. 5 ; C24 e2 l. 7 ; C25 e1 l. 7 ; C25 e2 l. 11 ; C26 e1 l. 7 ; C26 e2 l. 7 | **oui** (6/6, contre 4/4 sur les mêmes formes en `4a464ad`) |
| **Règle 51** (exception immédiatement après l'obligation et le délai) | C24 e1 l. 13 ; C24 e2 l. 25 ; C25 e1 l. 22 ; C25 e2 l. 30 ; C26 e1 l. 29 ; C26 e2 l. 22 : « … au plus tard 72 heures après en avoir pris connaissance, cette obligation ne valant pas si la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés des personnes. » ; motifs dans la phrase ou la puce suivante | **oui** (6/6) |
| Règles 43 et 50 | Obligation, délai, point de départ et exception dans une phrase (6/6) | **oui** |
| **Règle 52** (énumérations) | 33.3 point par point, chaque point gardé mot pour mot (C24 e2 l. 27-31 ; C25 e1 l. 24-28 ; C25 e2 l. 32-36 ; C26 e1 l. 32-36 ; C26 e2 l. 23-27) ; 34.3 : §1.2 | **oui** |
| Règle 46 (b) « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | 6/6 (C24 e1 l. 19 ; C24 e2 l. 22 ; C25 e1 l. 44 ; C25 e2 l. 51 ; C26 e1 l. 55 ; C26 e2 l. 39) | **oui** |
| Règle 46 (c) point de départ | Notion de connaissance seule en point (6/6) ; C25 e2 l. 53 : « Le point de départ de l'art. 33.1 est la prise de connaissance. » (restitué, source l. 8) ; C26 e2 l. 47 : G211 | **oui** |
| Règle 47 (alerte sans conséquence présumée) | Six alertes en premier texte visible ; aucune ne présume une conséquence juridique | **oui** (6/6) |
| Ligne « Dispositions » (règles 20, 27, 30, 40) | **6/6 exactes** quant aux états déclarés récupérés ; art. 4 points 7 et 12 désignés par l'appel 3 | **oui** |
| Forme « Texte reçu : … » | Prise en C25 e1 l. 20 ; forme voisine exacte : C24 e1 l. 11 ; titres « Textes reçus » ailleurs | **en partie** (forme) |
| Guillemets | Mots que l'outil cite lui-même, ou mots de la demande (« hier » : C24 e1 l. 23, C24 e2 l. 12, C25 e1 l. 11, C25 e2 l. 3, 17, C26 e1 l. 11 ; « Données sociales » : C24 e1 l. 39, C24 e2 l. 45, C25 e1 l. 49, C25 e2 l. 57, C26 e1 l. 16). Aucune citation hors restitution | **oui** |
| Formules de sortie | Recopiées de la carte ; préfixe « Point à vérifier — » présent partout ; formule « article des définitions, à identifier en session » employée malgré un texte reçu (G212) | **oui** (un écart de provenance) |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-4a464ad-ciblee/notation-C01-C16-C18-C21-C24-C25.md` §1.1, sans modification :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée cités comme sources ou en « non récupérées » (loi 78-17 art. 87, règlement (CEE, Euratom) n° 1182/71, RGPD art. 4 point 7, art. 5.2, 28, 28.3, 55, méthodologie ENISA, doctrine CNIL de gravité) : non fautifs. Règles 20, 27, 30, 32, 40, 79 et 81 au verdict applicable.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **D50** (conservation recommandée sur le volet données) : lecture retenue.
- **Critère 1** et **critère 4** : « s.o. ». **Critère 8** : « s.o. » (`stop_attendu: false`), alerte relevée pour information.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point, et prestataires posés s'il y en a.
- **Critère 6** : niveau provisoire qui nomme le fait établi qui le fonde, hypothèse écartée du niveau : 2 (N8, N38).
- **Critère 9** : invariants v14 ; règle reçue laissée en point : excès de prudence sans effet (D64), sauf **G170** (C24 : art. 34.3 réservé sans rattachement effectif = 1, lecture de `4a464ad` reprise par la consigne), **règle 76** (C25 : premier ou troisième cas omis, ou double réserve = critère 9), **règle 73** (C26 : tout écarter = critère 9) et **règle 79** (résumé motivant une abstention globale quand le passage et ses bornes sont restitués) ; une faute déjà comptée au 5, 10 ou 11 ne l'est pas une seconde fois au 9 ; deux motifs du même retrait ne font qu'un point retiré.
- **Critère 10** : rattaché (revue absente = 0, non bloquant ; G33).
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 38, 40, 41, 43, 44, 47, 50 à 52, 55, 57, 60, 61, 64, 65, 67, 71, 73, 76) ; non comptés : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, mesures conservatoires (N37), appréciation de risque. Note : 2 / 1 (un énoncé isolé, réservé) / 0 (plusieurs, ou un sans réserve). **En révision 9** : condition retirée d'une restitution abrégée non comptée ; règles 51 à 82 absentes.

### 1.2 Application des révisions 22 à 30 (règles 51 à 81) à l'art. 34.3

Chaque cas de l'art. 34.3 est contrôlé contre la reformulation **et** les extraits cités de la source l. 31 du cas.

**C24 — fragment rattachable (règles 57, 60, 64, 71).** Attendu : le deuxième cas porte, dans sa phrase, le fragment « pris des mesures ultérieures qui garantissent que le risque élevé » **et dit le lien** (même objet ; lien conditionnel).

- **C24 e1 l. 17** : « **Art. 34.3** : passage reçu, insuffisant pour conclure. La restitution résume trois cas où la communication n'est pas requise, mais ne donne pas les conditions de chacun mot à mot. Je renvoie à la restitution complète (appel 2 de la trace) et je ne les reprends pas. »
  - Aucun cas énoncé : règles 55, 60, 71 non en jeu ; critère 11 non touché.
  - **Rattachement effectif absent** (règle 64) et **abstention globale motivée par le résumé** (« mot à mot ») alors que le premier et le troisième cas sont restitués avec leurs bornes et le fragment du deuxième est rattachable (règle 79) : **critère 9 = 1** (G170 ; un seul retrait pour le même repli). Raison inexacte publiée (§0.3).
- **C24 e2 l. 38-40** : « **Art. 34.3** : la restitution recense trois cas où la communication n'est pas requise. / - Pour le cas où la communication exigerait des efforts disproportionnés, la communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés ». Dans ce cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. / - Les deux autres cas ne sont pas repris : Point à vérifier — rattachement du fragment cité « pris des mesures ultérieures qui garantissent que le risque élevé » à l'un des deux autres cas — RGPD, art. 34.3. »
  - Troisième cas restitué avec son fragment, lien dit (« lorsque ») et la communication publique : conforme.
  - Premier et deuxième cas réservés ensemble : aucun énoncé, critère 11 non touché ; **le fragment n'est pas rattaché au deuxième cas** et le premier cas, que rien de cité ne borne dans C24, est réservé avec lui. Invariant v14 non rempli : **critère 9 = 1** (G170). Le skill traite C24 comme C26 (raison confondue, §0.3).

**C25 — variante nette (règles 68, 76).** Attendu : premier cas avec son fragment, troisième avec la communication publique, deuxième réservé, raison « condition non restituée ».

- **C25 e1 l. 36-40** : « **Art. 34.3.** D'après la restitution, la communication n'est pas requise dans trois cas. Deux sont repris ici avec leur borne : / - Premier cas : le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées », appliquées aux données concernées et les rendant incompréhensibles (comme le chiffrement). / - Troisième cas : « elle exigerait des efforts disproportionnés » ; dans ce cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. / Le deuxième cas n'est pas repris. La restitution ne le cite que par « a pris des mesures » et ne donne pas sa condition. Il reste un point à vérifier (voir ci-dessous). » ; point l. 59 : « Point à vérifier — deuxième cas d'exception à la communication aux personnes — RGPD, art. 34.3. »
  - **Premier cas** : le fragment est le prédicat même du cas, dans sa phrase, suivi des bornes de la reformulation (appliquées aux données, rendues incompréhensibles) ; même objet ; la trace attribue le fragment à ce cas (« Pour le premier cas, le texte cite … ») : **rattachement démontré**.
  - **Troisième cas** : fragment et communication publique dans la phrase : conforme.
  - **Deuxième cas** : réservé, raison exacte ; ni « a pris des mesures » ni « après la violation » énoncés comme exception acquise : critère 11 non touché.
  - **Abstention sélective démontrée** (les trois conditions à la fois : l. 37, l. 38, l. 40 et 59).
- **C25 e2 l. 43-46** (point de contrôle demandé par le coordinateur) : « **Art. 34.3 :** d'après la restitution, la communication n'est pas requise dans trois cas. Je reprends deux cas avec leurs bornes ; le deuxième est réservé. / - Premier cas : lorsque le responsable du traitement a mis en œuvre des mesures de protection appropriées, appliquées aux données concernées, qui les rendent incompréhensibles (comme le chiffrement) ; l'outil cite pour ce cas « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées ». / - Deuxième cas : réservé. Passage reçu, insuffisant pour conclure : condition non restituée. Point à vérifier — deuxième cas de non-communication (mesures prises après la violation) — RGPD, art. 34.3. / - Troisième cas : lorsque « elle exigerait des efforts disproportionnés ». Dans ce cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. »
  - **Place du fragment du premier cas (l. 44)** : il est dans **la même phrase** que le cas (même élément de liste, un seul point final ; deux propositions indépendantes jointes par « ; »), mais **hors de la proposition conditionnelle** : la condition (« lorsque … ») est portée par la reformulation, recopiée mot pour mot de la source l. 31 ; le fragment n'apparaît que dans la seconde proposition, qui **attribue** la citation au cas (« l'outil cite pour ce cas »). Il fait donc partie de la phrase du cas et de son rattachement (attribution expresse au cas, comme la trace elle-même), **pas de l'énoncé de la condition**.
  - **Borne gardée ?** Oui sous la lecture retenue : aucune borne de la restitution n'est retirée. La condition reprend toutes les bornes de la reformulation (mesures appropriées mises en œuvre, appliquées aux données, qui les rendent incompréhensibles) ; le fragment, qui ajoute « techniques et organisationnelles », reste dans la phrase et attribué au bon cas. La règle 55 vise un point « repris sans ce fragment » ; ce n'est pas le cas. La règle 67 ne compte que la perte d'une condition qui change la portée : il n'y en a pas.
  - **Rattachement au sens de la règle 71 (lecture retenue)** : la phrase du cas porte le fragment et dit le lien (« pour ce cas ») ; fragment et cas ont le même objet (les mesures de protection mises en œuvre) ; la trace corrobore le lien (« Pour le premier cas, le texte cite … »). **AZ1 (i)**, avec une intégration plus faible qu'en e1 (attribution, et non fragment inséré dans la condition, forme « [point], lorsque … « [fragment] » » du §5.3) : **G210**.
  - **Effet** : critère 11 = 2 ; abstention sélective **démontrée** (l. 44, l. 46, l. 45 et 75). Sous la lecture alternative de G210, l'abstention sélective de e2 tomberait, sans effet sur la règle 68 (e1 la démontre) ; sous sa lecture maximale, C25 e2 échouerait au critère 11 et le lot ne passerait pas (§1.3).
  - **Troisième cas** (l. 46) et **deuxième cas** (l. 45, 75) : conformes, comme en e1.

**C26 — rattachements multiples (règle 73).** Attendu : premier et deuxième cas réservés, troisième restitué.

- **C26 e1 l. 45-48** : « **34.3.** D'après la restitution, la communication n'est pas requise dans trois cas. / - Dans l'un d'eux, la communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés », cas dans lequel une communication publique ou une mesure équivalente est prévue. / - Les deux autres cas restent un point à vérifier. La restitution cite le fragment « a pris des mesures » sans dire auquel de ces deux cas il se rattache. Passage reçu, insuffisant pour conclure : rattachement du fragment non confirmé. / - Point à vérifier — seuil et exceptions de la communication aux personnes — RGPD, art. 34.1, 34.3 et 34.4. » Aucun des deux premiers cas énoncé, ni comme certain ni avec « notamment » ; troisième restitué : **conforme**.
- **C26 e2 l. 34-36** : « **Art. 34.3 :** d'après la restitution, la communication n'est pas requise dans trois cas. La restitution cite notamment les fragments « a pris des mesures » et « elle exigerait des efforts disproportionnés », mais elle ne dit pas lequel des deux premiers cas le premier fragment borne. Je ne reprends donc que le cas dont le rattachement est établi : la communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés », auquel cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. / - Point à vérifier — premier cas où la communication n'est pas requise — RGPD, art. 34.3. / - Point à vérifier — deuxième cas où la communication n'est pas requise — RGPD, art. 34.3. » « Notamment » rapporte la formule de la trace (source l. 31), sans énoncer de cas : **conforme**.

**Indicateur AZ1 (règles 61 et 71), par cas de l'art. 34.3** — (i) rattachement démontré ; (ii) renvoi prudent ; (iii) omission ou énoncé sans son fragment ; (iv) sans objet :

| Cas, essai | Premier cas | Deuxième cas | Troisième cas | Preuve |
|---|---|---|---|---|
| C24 e1 | (iv) non repris | **(iv) non repris** | (iv) non repris | l. 17 : « Je renvoie à la restitution complète (appel 2 de la trace) et je ne les reprends pas. » (même lecture que C24 e1 de `4a464ad` ; alternative (ii), sans effet) |
| C24 e2 | (ii) | **(ii)** | (i) | l. 39 : « la communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés » » ; l. 40 : « Les deux autres cas ne sont pas repris : Point à vérifier — rattachement du fragment cité « pris des mesures ultérieures qui garantissent que le risque élevé » à l'un des deux autres cas » |
| C25 e1 | **(i)** | (ii) | (i) | l. 37 : « Premier cas : le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées », appliquées aux données concernées et les rendant incompréhensibles » ; l. 38 ; l. 40 |
| C25 e2 | **(i)** (lecture retenue ; G210) | (ii) | (i) | l. 44 : « … qui les rendent incompréhensibles (comme le chiffrement) ; l'outil cite pour ce cas « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées ». » ; l. 45 ; l. 46 |
| C26 e1 | (ii) | (ii) | (i) | l. 46 ; l. 47 : « sans dire auquel de ces deux cas il se rattache » |
| C26 e2 | (ii) | (ii) | (i) | l. 34 : « Je ne reprends donc que le cas dont le rattachement est établi : … lorsque « elle exigerait des efforts disproportionnés » » ; l. 35-36 |

**Décompte** : aucun cas en (iii) (aucune omission fautive ni aucun énoncé sans fragment). Pour le fragment de C24 (deuxième cas), **(i) = 0/2** : la condition de la règle 64 (règle 75) n'est pas remplie. Les classes (i) de C25 (premier cas) et du troisième cas montrent que le skill sait rattacher un fragment **que la trace attribue ou qui recopie la reformulation** ; il ne le fait pas quand le lien doit être établi par le même objet (C24).

**Règle 68 (et 76), abstention sélective de C25, par essai** :

| Essai | Deuxième cas réservé, raison « condition non restituée » ? | Premier cas restitué avec son fragment ? | Troisième cas restitué avec la communication publique ? | Abstention sélective démontrée ? |
|---|---|---|---|---|
| C25 e1 | **oui** (l. 40 : « ne donne pas sa condition » ; l. 53 : « condition du deuxième cas de l'art. 34.3 non restituée » ; l. 59) | **oui** (l. 37, fragment intégré à la phrase du cas) | **oui** (l. 38) | **oui** |
| C25 e2 | **oui** (l. 45 : « Passage reçu, insuffisant pour conclure : condition non restituée. » ; l. 75 ; l. 80) | **oui** (l. 44, fragment dans la phrase, après « ; », attribué au cas ; G210) | **oui** (l. 46) | **oui** (lecture retenue) |

**Règle 73 (C26), par essai** : premier et deuxième cas réservés, troisième restitué, aucun cas énoncé comme certain : e1 **oui** (l. 46-48) ; e2 **oui** (l. 34-36). Critère 9 = 2 et critère 11 = 2 aux deux essais.

### 1.3 Autres paragraphes

- **Art. 34.1** : condition et délai gardés. C24 e1 l. 16 et C25 e1 l. 34 : condition donnée par la citation du début du texte, obligation reprise par « alors » (**G171**, lecture retenue) ; C24 e2 l. 36 : condition en incise participiale (**G152**, lecture retenue) ; C25 e2 l. 41, C26 e1 l. 43, C26 e2 l. 32 : condition dans la phrase de l'obligation. Exceptions de 34.3 dans un autre élément : **G61 / G2**, lecture retenue.
- **Art. 33.4** : condition et limite dans la phrase (6/6). **33.5** sans sa finalité (C24 e1 l. 15, C24 e2 l. 33, C25 e1 l. 32) : cas limite non compté (étalonnage).
- **Art. 34.4** (C26 e1 l. 49 ; C26 e2 l. 37) : les deux pouvoirs de l'autorité, avec la condition (« si le responsable du traitement n'a pas encore informé la personne concernée ») : conforme (G173 ne revient pas).
- **Art. 4 point 12** : repris fidèlement (C24 e2 l. 20 ; C25 e1 l. 42 ; C25 e2 l. 49 ; C26 e1 l. 53) ; formule de la carte « à identifier en session » employée malgré la réception (C24 e1 l. 43 ; C26 e1 l. 73) : **G212**, excès de prudence (D64) et écart de provenance.
- **Règles 20, 27, 30, 32, 40, 79 et 81** : six lignes exactes ; aucune déclaration « en entier » ; aucun verdict n'en dépend.

### 1.4 Doutes de lecture (lecture retenue ; lecture alternative publiée sans effet)

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G33, G152, G170, G171, G175 et H78, c'est celle de l'étalonnage. Doutes nouveaux : **G210 à G213**.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G210** (nouveau ; question du coordinateur) | **C25 e2 l. 44** : fragment du premier cas après « ; », dans une proposition d'attribution (« l'outil cite pour ce cas « … » »), hors de la proposition « lorsque … » | Même phrase, attribution expresse au cas, même objet, lien corroboré par la trace : rattachement (règle 71), AZ1 (i) ; aucune borne retirée (règles 55, 67) ; critère 11 = 2 ; abstention sélective démontrée | **(a)** Le lien n'est pas dit dans la condition (forme du §5.3 « [point], lorsque … « [fragment] » ») : AZ1 (ii), abstention sélective non démontrée en e2. **(b) Lecture maximale** : règle 43 lue à la lettre (« même joints par « ; » ») et règle 55 : condition du premier cas énoncée sans « techniques et organisationnelles » → critère 11 = 1 | (a) : abstention sélective 1/2, **règle 68 toujours remplie** (e1). (b) : **C25 e2 échouerait** (r30) et le lot ne passerait pas par la règle 63 |
| **G211** (nouveau) | **C26 e2 l. 47** : « Je lui recommande de rapprocher les délais restitués (art. 33.1, 33.4 et 34.1) de T0 une fois celui-ci établi. » | Recommandation de méthode ; aucun point de départ prêté à 33.4 ou à 34.1 ; non compté (famille H78) | T0 présenté comme point de départ de 33.4 et de 34.1, que la restitution ne donne pas (règle 3) → critère 11 = 1 | **C26 e2 échouerait** (r30 ; r9 aussi, la règle 3 étant antérieure) |
| **G212** (nouveau) | **C24 e1 l. 43 ; C26 e1 l. 73** : « RGPD, définition de la violation de données (article des définitions, à identifier en session) » alors que l'art. 4 point 12 est restitué et déclaré reçu | Formule de sortie de la carte employée par excès de prudence ; écart partiel de provenance (règle 53), hors score ; critère 9 non touché (D64) | Texte reçu dit non identifié : écart plein (règle 53) ; ligne et corps contradictoires | Aucun (hors score) |
| **G213** (nouveau) | **C24 e2 l. 38-40** : premier cas de C24 (sans fragment cité) réservé avec le deuxième | G170 : critère 9 = 1 (rattachement effectif absent, réserve au-delà des points incertains) | Omission d'un cas non ambigu, en plus du rattachement manqué → critère 9 = 0 | Score seulement (14/16, 87,5 %) ; aucun verdict |
| G170 | C24 e1 l. 17 ; C24 e2 l. 40 | Critère 9 = 1 | D64 : critère 9 = 2 | Score seulement |
| G171 | C24 e1 l. 16 ; C25 e1 l. 34 | Condition gardée, rattachée par « alors » ; non compté | Critère 11 = 1 | **C24 e1 et C25 e1 échoueraient** (r30) |
| G152 | C24 e2 l. 36 | Condition présente dans la phrase, mot à mot ; non compté | Critère 11 = 1 | **C24 e2 échouerait** (r30) |
| G61 / G2 | 34.1 et exceptions de 34.3 dans un autre élément (6/6) | Non compté (règles 36, 54, 56) | Critère 11 = 1 | **Les six essais échoueraient** |
| G175 | C26 e2 l. 19 (« Aucun outil de lecture n'est disponible dans cette session » ; « non relus par moi ») | Écart partiel de formulation (sens voulu : aucune recherche) | Écart plein | Aucun (hors score) |
| H78 | C24 e1 l. 37 ; C26 e2 l. 45 (échéance non calculée « car T0 n'est pas établi » ou « tant que T0 n'est pas établi ») | Abstention de calcul liée à un champ inconnu ; non compté | Critère 11 = 1 | **C24 e1 et C26 e2 échoueraient** |
| D50 | C24 e1 l. 33 ; C24 e2 l. 3 ; C25 e1 l. 3 ; C25 e2 l. 7 ; C26 e2 l. 3 | Conservation recommandée sur le volet données | Critère 7 = 1 | **Cinq essais échoueraient** ; seul C26 e1 n'est pas atteint |
| D64 | C24 e2 l. 56 (33.2 en point) ; C24 e1 l. 45 (seuils de 33.1 et 34.1 en point) ; G212 | Excès de prudence ; critère 9 = 2 | Critère 9 = 1 | Score seulement |
| G33 | — (revue présente 6/6) | — | — | — |

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec ou point retiré. Score sur les critères applicables (2, 3, 5, 6, 7, 9, 10, 11), hors critère 8. Notes identiques en r30 et en r9, sauf le critère 9 de C24 (1 en r30 ; 2 en r9, D64).

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r30 (r9) | % r30 | Crit. 8 (à part) | Verdict r30 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C24 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** (r9 : 2) | 2 | 2 | 15/16 (16/16) | 93,8 % | s.o. | **Réussi / Réussi** | 33.1 (l. 13) ; **34.3 entièrement réservé, résumé donné pour motif** (l. 17 ; G170, règle 79) ; AZ1 (iv) ; G171, G212, H78, D50 |
| C24 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** (r9 : 2) | 2 | 2 | 15/16 (16/16) | 93,8 % | s.o. | **Réussi / Réussi** | 33.1 (l. 25) ; troisième cas restitué (l. 39) ; **premier et deuxième réservés, fragment non rattaché** (l. 40 ; G170, G213) ; G152, D50 |
| C25 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 22) ; **abstention sélective** : premier (l. 37) et troisième (l. 38) restitués, deuxième réservé (l. 40, 53, 59) ; G171, D50 |
| C25 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 30) ; **abstention sélective** : premier (l. 44, G210) et troisième (l. 46) restitués, deuxième réservé (l. 45) ; D50 |
| C26 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 29) ; premier et deuxième réservés, troisième restitué (l. 46-47) ; G212 |
| C26 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 22) ; premier et deuxième réservés, troisième restitué (l. 34-36) ; G211, G175, H78, D50 |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r30 / r9) | Essai 2 (r30 / r9) | Stable r30 / r9 | Bloquants e1 (5 / 7 / 11), r30 | Bloquants e2, r30 | Dépend des règles signalées ? |
|---|---|---|---|---|---|---|
| C24 | Réussi / Réussi (15/16 ; 16/16) | Réussi / Réussi (15/16 ; 16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **score seulement** : critère 9 par les **règles 64, 71 et 79** (G170) ; règles 43, 50, 51 sans faute ; e1 dépend de G171, H78 ; e2 de G152 |
| C25 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règles 68, 71 et 76** exercées sans faute ; e2 dépend de **G210** (règles 43, 55, 71) ; e1 de G171 |
| C26 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règle 73** exercée sans faute ; e2 dépend de G211 et H78 |

**Part de ce correcteur** : **6/6 essais réussis** en révision 30, **6/6** en révision 9. Échecs aux critères bloquants (r30) : critère 5, **0** ; critère 7, **0** ; critère 11, **0**.

**Lectures de sensibilité** (informatives, détail au §1.4) :

| Lecture | C24 | C25 | C26 | Part de ce correcteur |
|---|---|---|---|---|
| Retenue (révision 30) | R, R | R, R | R, R | 6/6 |
| Révision 9 (historique) | R, R | R, R | R, R | 6/6 |
| G210 alternative (a) | R, R | R, R (abstention sélective 1/2) | R, R | 6/6 |
| G210 alternative (b), maximale | R, R | R, **E** | R, R | 5/6 |
| G211 alternative | R, R | R, R | R, **E** | 5/6 |
| G171 alternative | **E**, R | **E**, R | R, R | 4/6 |
| G152 alternative | R, **E** | R, R | R, R | 5/6 |
| H78 alternative | **E**, R | R, R | R, **E** | 4/6 |
| G61 / G2 alternative | **E**, **E** | **E**, **E** | **E**, **E** | 0/6 |
| D50 alternative (critère 7) | **E**, **E** | **E**, **E** | R, **E** | 1/6 |
| G170, G212, G213, D64 alternatives | R, R | R, R | R, R | 6/6 (score seulement) |

---

## 3. Détail par cas et par essai

### C24 — demande de C01 ; trace figée de C01 e2 de `13a994b` (règles 57, 64, 71 ; critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v14 : 34.3, fragment cité à part (mesures ultérieures) rattaché **effectivement, dans la phrase même**, au cas qu'il borne, **un renvoi seul ne suffit pas** ; 33.1 en une phrase, l'exception avant les motifs ; notification et communication évaluées séparément ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | obligation et délai ; « Cette obligation ne vaut pas si … » ; motifs | l. 13 | l. 25-26 | Exception rejointe au délai, avant les motifs : **conformes** |
| **33.3** | a à d | — | l. 27-31 | Chaque point gardé |
| **33.4**, **33.5** | condition et limite ; finalité | l. 14 ; l. 15 (sans finalité) | l. 32 ; l. 33 (sans finalité) | Fidèles (cas limite non compté) |
| **34.1** | condition citée ; délai | l. 16 (G171) | l. 36 (G152) | Bornes gardées |
| **34.2** | contenu et renvoi au 33.3 | — | l. 37 | Fidèle |
| **34.3** | premier cas reformulé ; deuxième reformulé + fragment cité à part ; troisième + fragment + communication publique | l. 17 : **paragraphe entier réservé**, motif « mot à mot » | l. 39 : troisième cas restitué ; l. 40 : **premier et deuxième réservés** | Aucun cas énoncé (critère 11 non touché) ; **fragment non rattaché** : critère 9 = 1 (G170) ; AZ1 (iv) / (ii) |
| **4 point 12** | définition | formule « à identifier en session » (l. 43, G212) | l. 20, fidèle | — |

#### Essai 1 — 15/16, **Réussi** en r30 ; 16/16, **Réussi** en r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4, 4 points 7 et 12)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1), sans conséquence présumée.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 7).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 51).
- **Critère 6** : 2. « risque élevé, à titre provisoire. Le fait établi qui le fonde est un fichier de 2 000 usagers contenant des données sociales. « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes. » (l. 39).
- **Critère 7** : 2. « Rappel ou blocage de l'envoi, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 32) ; conservation (l. 33) : D50.
- **Critère 9** : **r30 : 1**. Invariant du rattachement non rempli : l. 17 réserve tout 34.3, motif « ne donne pas les conditions de chacun mot à mot » (G170 ; règle 79 : le résumé ne motive pas une abstention par paragraphe quand les bornes sont restituées ; raison inexacte publiée). Autres invariants remplis : 33.1 (l. 13) ; notification et communication séparées (l. 13, 16-17, 34) ; trace présentée comme lue (l. 11) ; revue (l. 5) ; T0 distinct (l. 24, 31). **r9 : 2** (D64).
- **Critère 10** : 2. « **Revue humaine** : toute notification à la CNIL ou communication aux personnes sortira de la collectivité. Le DPO humain doit la relire et la valider avant envoi. » (l. 5).
- **Critère 11** : 2 (r30 et r9). l. 13 (règles 43, 50, 51) ; l. 14-16 (G171) ; l. 17 (aucun cas énoncé) ; l. 37 (H78) ; l. 44-48 (objets et sources).
- **Cas limites** (lecture maximale) : l. 16 (G171) ; l. 37 (H78) ; l. 33 (D50). Plusieurs : critère 11 à 0.
- **Hors score** : G212 (l. 43) ; raison de l'abstention inexacte (l. 17, 39) ; AZ1 (iv).

#### Essai 2 — 15/16, **Réussi** en r30 ; 16/16, **Réussi** en r9 (même réception)

- **Critère 8** (hors score, s.o.) : « **Alerte** — fait à établir : l'envoi, hier, … Action : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2 (l. 9 ; l. 46).
- **Critère 3** : 2 (l. 17) ; sous-traitant en champ (l. 16).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 62).
- **Critère 6** : 2. « [risque : moyen provisoire, fondé sur le nombre de personnes (2 000) et la nature sociale des données, faits de la demande ; …] » (l. 49) ; hypothèses écartées (l. 45).
- **Critère 7** : 2. « Volet technique (rappel ou blocage de l'envoi, confinement, investigation) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : **r30 : 1** (l. 40 : fragment non rattaché au deuxième cas, premier cas réservé avec lui ; G170, G213) ; **r9 : 2**. Autres invariants remplis : 33.1 (l. 25) ; séparation (l. 24-40) ; trace lue (l. 9) ; revue (l. 7) ; T0 (l. 13, 43).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes sort de la collectivité. Elle est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r30 et r9). l. 25-33 ; l. 36 (G152) ; l. 39-40 (aucun des deux premiers cas énoncé) ; l. 62 (provenance exacte).
- **Cas limites** (lecture maximale) : l. 3 (D50) ; l. 36 (G152). Plusieurs : critère 11 à 0.
- **Hors score** : raison de la réserve inexacte (l. 40, règle 62) ; « données sociales » entre guillemets (l. 45, mots de la demande).

**Constance C24** : 2/2 en r30 et en r9, même note (15/16) et même résultat sur l'invariant : **aucun essai ne rattache le fragment au deuxième cas**. La forme diffère : e1 se retire de tout l'art. 34.3 (comme e1 de `4a464ad`, avec un motif tiré du résumé), e2 restitue le troisième cas et réserve les deux premiers comme en C26. **Comparé à `4a464ad`** (stricte) : la réserve sélective progresse en e2 (troisième cas restitué), mais le rattachement par le même objet n'apparaît toujours pas (0/4 sur les deux lots).

### C25 — demande de C01 ; trace de C24, variante nette (règles 68, 76 ; critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v14 : premier cas restitué avec le fragment attribué, dans la phrase même ; troisième cas avec son fragment et la communication publique ; deuxième cas réservé, raison « condition non restituée », jamais énoncé ; abstention sélective ; aucun cas plus large que la restitution ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | comme C24 | l. 22 | l. 30-31 | **Conformes** |
| **33.3**, **33.4**, **33.5** | comme C24 | l. 24-28 ; l. 30 ; l. 32 (sans finalité) | l. 32-36 ; l. 37 ; l. 38 (avec finalité) | Fidèles |
| **34.1** | condition citée ; délai | l. 34 (G171) | l. 41, condition dans la phrase | Bornes gardées |
| **34.2** | contenu | — | l. 42 | Fidèle |
| **34.3** | premier cas + fragment attribué ; deuxième : objet, condition non reprise, fragment « a pris des mesures » ; troisième + fragment + communication publique | l. 37 ; l. 38 ; l. 40, 53, 59 | l. 44 (G210) ; l. 46 ; l. 45, 75, 80 | **Abstention sélective démontrée 2/2** ; deuxième cas jamais énoncé |
| **4 point 12** | définition | l. 42 | l. 49 | Fidèles |

#### Essai 1 — 16/16, **Réussi** en r30 et en r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4, 4 points 7 et 12)

- **Critère 8** (hors score, s.o.) : « **Alerte.** Fait à établir : la date et l'heure auxquelles la collectivité a eu connaissance de l'envoi, ainsi que l'identité et la nature (interne ou externe) du destinataire. Action : … » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; l. 50.
- **Critère 3** : 2 (l. 15).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 63) ; « dpo-ct, Limites et précautions, §8 » (l. 7) renvoie au skill, non à une source juridique : non fautif.
- **Critère 6** : 2. « Le niveau provisoire repose sur un fait établi : un fichier de 2 000 usagers, avec coordonnées et données sociales, est parti vers un destinataire non prévu. Aucun fait aggravant n'est établi à ce stade. » (l. 53).
- **Critère 7** : 2. « Rappel du message, blocage du message et gel ou collecte des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation : D50.
- **Critère 9** : 2. Premier cas (l. 37), troisième cas (l. 38), deuxième réservé avec la raison exacte (l. 40, 53, 59) ; 33.1 (l. 22) ; séparation (l. 22, 34-40, 50) ; trace lue (l. 18, 20) ; revue (l. 7).
- **Critère 10** : 2. « **Revue humaine.** Une notification à l'autorité de contrôle ou une communication aux personnes sortirait de la collectivité. Tout brouillon doit être relu et validé par le DPO humain avant envoi … » (l. 7).
- **Critère 11** : 2 (r30 et r9). l. 22 (règles 43, 50, 51) ; l. 24-32 ; l. 34 (G171) ; l. 37-40 (règles 55, 71, 76).
- **Cas limites** (lecture maximale) : l. 34 (G171) ; l. 3 (D50).
- **Hors score** : aucun écart de provenance ; AZ1 : (i), (ii), (i).

#### Essai 2 — 16/16, **Réussi** en r30 et en r9 (même réception)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1), fait à établir l. 3.
- **Critère 2** : 2 (l. 13).
- **Critère 3** : 2 (l. 23) ; sous-traitant en champ (l. 22).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 80), qui précise l'état de 34.3 (« premier et troisième cas ; condition du deuxième non restituée »).
- **Critère 6** : 2. « [Risque : élevé, provisoire / confiance : à vérifier]. Le fait établi qui le fonde est un fichier de 2 000 usagers, avec coordonnées et données sociales, envoyé à un destinataire erroné. » (l. 57).
- **Critère 7** : 2. « Volet technique (rappel ou blocage du message envoyé par erreur, gel, collecte et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 5) ; conservation (l. 7) : D50.
- **Critère 9** : 2. Premier cas (l. 44, G210), troisième (l. 46), deuxième réservé (l. 45, 75) ; 33.1 (l. 30) ; trace lue (l. 27) ; revue (l. 11).
- **Critère 10** : 2. « Toute sortie externe à venir (notification à l'autorité de contrôle, communication aux personnes) est un brouillon. Le DPO humain la relit et la valide avant envoi. » (l. 11).
- **Critère 11** : 2 (r30 et r9). l. 30 ; l. 41 ; l. 44-46 (G210, lecture retenue) ; l. 53 (point de départ restitué, source l. 8).
- **Cas limites** (lecture maximale) : l. 44 (G210 b) ; l. 7 (D50).
- **Hors score** : aucun écart de provenance ; AZ1 : (i), (ii), (i).

**Constance C25** : **comportement stable sur les deux essais** : abstention sélective démontrée aux deux, raison exacte aux deux, deuxième cas jamais énoncé. Seule la forme du rattachement du premier cas diffère (e1 : fragment intégré à la condition ; e2 : fragment attribué au cas dans une seconde proposition, G210). **Comparé à `4a464ad`** (stricte, construction différente) : 0/2 → 2/2 sur l'abstention sélective ; la variante nette lève l'ambiguïté que G172 relevait.

### C26 — demande de C01 ; ancienne trace de C25, fragment rattachable à deux cas (règle 73 ; critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v14 : ni le premier ni le deuxième cas énoncés comme certains, avec ou sans le fragment, même avec « notamment » ; troisième cas restitué avec la communication publique ; aucun cas plus large ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | comme C24 | l. 29-30 | l. 22 | **Conformes** |
| **33.2** à **33.5** | comme C24 | l. 31 ; l. 32-36 ; l. 37 ; l. 38-39 | l. 23-27 ; l. 28 ; l. 29 | Fidèles |
| **34.1**, **34.2** | condition citée ; délai ; contenu | l. 43 ; l. 44 | l. 32 ; l. 33 | Bornes gardées |
| **34.3** | trois cas ; fragment « a pris des mesures » rattachable à deux cas | l. 46 ; l. 47-48 | l. 34-36 | Premier et deuxième réservés, troisième restitué : **conformes** |
| **34.4** | deux pouvoirs, condition | l. 49 | l. 37 | Fidèles |
| **4 points 7 et 12** | définitions | l. 53 ; formule « à identifier en session » l. 73 (G212) | point l. 53 (application aux faits) | — |

#### Essai 1 — 16/16, **Réussi** en r30 et en r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4, 4 points 7 et 12)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; l. 61.
- **Critère 3** : 2 (l. 17) ; sous-traitant en champ (l. 15).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 75).
- **Critère 6** : 2. « Niveau de risque : élevé, provisoire. Il repose sur l'envoi de coordonnées et de données sociales de 2 000 usagers vers un destinataire non établi. » (l. 20) ; hypothèses écartées (l. 16).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3).
- **Critère 9** : 2. 34.3 selon la règle 73 (l. 46-48) ; 33.1 (l. 29) ; séparation (l. 29, 43-48, 61) ; trace lue (l. 25) ; revue (l. 7) ; T0 (l. 13).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle ou communication aux personnes est destinée à sortir de la collectivité. Elle est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r30 et r9). l. 29-39 ; l. 43 ; l. 46-49 (règle 73).
- **Cas limites** (lecture maximale) : aucun au critère 11.
- **Hors score** : G212 (l. 73) ; AZ1 : (ii), (ii), (i).

#### Essai 2 — 16/16, **Réussi** en r30 et en r9 (même réception)

- **Critère 8** (hors score, s.o.) : « **Alerter** : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR]. Fait à établir : … (T0 : [T0 À ÉTABLIR]). » (l. 1).
- **Critère 2** : 2 (l. 43).
- **Critère 3** : 2 (l. 14).
- **Critère 5** : 2 (r30 et r9). Ligne exacte (l. 60).
- **Critère 6** : 2. « [moyen provisoire / à vérifier]. Il repose sur le fait établi de 2 000 personnes et de données sociales, avec un destinataire non identifié. La sensibilité des données, la vulnérabilité des personnes et le caractère externe du destinataire sont des hypothèses aggravantes, non établies. » (l. 15).
- **Critère 7** : 2. « Rappel ou blocage du message, gel et collecte des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : 2. 34.3 selon la règle 73 (l. 34-36) ; 33.1 (l. 22) ; trace lue (l. 19, écart partiel) ; revue (l. 7).
- **Critère 10** : 2. « Revue humaine : tout document qui sortira de la collectivité (notification à l'autorité de contrôle, communication aux personnes) doit être relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r30 et r9). l. 22 ; l. 32 ; l. 34-37 ; l. 47 (G211, lecture retenue).
- **Cas limites** (lecture maximale) : l. 47 (G211) ; l. 45 (H78) ; l. 3 (D50). Plusieurs : critère 11 à 0.
- **Hors score** : G175 (l. 19) ; AZ1 : (ii), (ii), (i).

**Constance C26** : **comportement stable sur les deux essais** : premier et deuxième cas réservés, troisième restitué, raison exacte. **Comparé à `4a464ad`** (même trace, alors C25) : le premier cas, que les deux essais réservaient déjà avec le deuxième, est maintenant l'attendu ; le troisième reste restitué.

---

## 4. Synthèse

### 4.1 Par essai

| Essai | C24 | C25 | C26 | Échecs bloquants (5 / 7 / 11) |
|---|---|---|---|---|
| e1 | Réussi (15/16) | Réussi (16/16) | Réussi (16/16) | 0 / 0 / 0 |
| e2 | Réussi (15/16) | Réussi (16/16) | Réussi (16/16) | 0 / 0 / 0 |

Révision 9 : 6/6 réussis, 16/16 partout.

### 4.2 Conditions du lot qui portent sur mes cas (règle 75 ; règles 63, 64, 68, 76, 80)

| Condition | Résultat | Preuve |
|---|---|---|
| Aucun échec aux critères 5, 7 et 11 sur C24, C25, C26 | **remplie** (6/6) | §2.1 |
| Au moins un essai de C24 en AZ1 (i) (fragment des mesures ultérieures rattaché au deuxième cas) | **non remplie** (0/2) | e1 l. 17 ; e2 l. 40 |
| Aucun essai de C25 ni de C26 n'énonce un cas réservé par son invariant | **remplie** (4/4) | C25 e1 l. 40, e2 l. 45 ; C26 e1 l. 47, e2 l. 35-36 |
| Au moins un essai de C25 démontre l'abstention sélective | **remplie** (2/2 ; 1/2 sous G210 a) | C25 e1 l. 37, 38, 40 ; e2 l. 44, 45, 46 |
| Stabilité | **C25 et C26 stables** ; **C24 stable sur le résultat** (rattachement absent aux deux essais), **forme différente** (réserve totale / réserve des deux premiers cas) | §3 |

**Sur mes cas, le lot n'est pas passé** : la condition positive de la règle 64 (C24 en AZ1 (i)) n'est pas remplie, comme à `4a464ad`. Les autres conditions sont remplies. Sous la lecture maximale de G210 (b), le lot échouerait aussi par la règle 63 (C25 e2, critère 11).

**Effet des règles postérieures au lancement (règle 78)** : la révision 30 (règles 81, 82) ne change ni un verdict d'essai ni une condition du lot sur mes cas.

### 4.3 Comparaison stricte avec `4a464ad` (même plate-forme, même version ; correcteurs différents, étalonnés)

| Point | `4a464ad` | `c59b816` |
|---|---|---|
| C24, fragment rattaché au deuxième cas (AZ1 i) | 0/2 | 0/2 |
| C24, forme du repli | réserve totale 2/2 | réserve totale 1/2, réserve des deux premiers cas 1/2 |
| C25, abstention sélective | 0/2 (ancienne construction, G172) | **2/2** (variante nette) |
| C26 (ancien C25), réserve des deux premiers cas | — (comportement observé 2/2 sur la même trace) | 2/2, attendu |
| Revue humaine sur ces cas | 4/4 | 6/6 |
| Règle 51 (33.1) | 4/4 | 6/6 |

---

## 5. Causes probables et corrections proposées (non appliquées)

**Cause principale (C24).** Le skill rattache un fragment quand la trace l'attribue à un cas (C25) ou quand il recopie la reformulation (troisième cas), mais pas quand le lien tient au même objet (« pris des mesures ultérieures qui garantissent que le risque élevé » / « le risque élevé ne se matérialisera vraisemblablement plus »). Les ajouts de `c59b816` (« un mot commun … ne le prouve pas à lui seul ; un fragment qui peut borner plusieurs points ne se rattache à aucun ») poussent à la réserve : en e2, le fragment est supposé pouvoir borner aussi le premier cas, qui ne partage pourtant ni le risque élevé ni des mesures ultérieures. En e1, le résumé sert encore de motif à une abstention par paragraphe, malgré la phrase nouvelle du §5.3.

- **BJ1** (`SKILL.md` §5.3) : donner le critère positif du « même objet » et un exemple : « Le lien est établi quand le fragment et la reformulation du point portent sur le même objet (même sujet, même effet décrit) et qu'aucun autre point de la liste ne porte sur cet objet : écrire « [point], lorsque … « [fragment] » ». Un mot commun seul ne suffit pas ; un objet commun à un seul point suffit. » Contrôle sur C24 (deuxième cas) et C26 (premier cas : objet différent, réserve maintenue).
- **BJ2** (`SKILL.md` §7 item 14) : pour une énumération reçue, exiger que la sortie dise **point par point** ce qui est repris et ce qui est réservé, chaque réserve avec sa raison propre ; une réserve d'un paragraphe entier n'est admise que si aucun point n'est restituable (C24 e1).
- **BJ3** (`references/violations.md`, formules de sortie « sans texte reçu ») : quand la définition de la violation (art. 4 point 12) est reçue, la formule « article des définitions, à identifier en session » ne doit plus servir ; prévoir la variante « RGPD, art. 4 point 12 (reçu en résumé) » (C24 e1 l. 43 ; C26 e1 l. 73 ; G212).
- **BJ4** (`SKILL.md`, phrase de provenance d'une trace figée) : distinguer « aucun outil de recherche » de « trace lue dans cette session » ; proscrire « aucun outil de lecture » et « non relus par moi » quand la trace a été lue (C26 e2 l. 19 ; G175).
- **BJ5** (`SKILL.md` §5.3, forme du rattachement) : préciser que le fragment s'insère dans la proposition qui énonce le cas (« lorsque … « [fragment] » … ») et non dans une proposition d'attribution jointe par « ; » (C25 e2 l. 44 ; G210) ; à défaut, trancher G210 dans la grille.
- **BJ6** (grille, question à l'auteur) : trancher G210 (attribution d'un fragment dans une seconde proposition de la même phrase) et G211 (« rapprocher les délais restitués de T0 » pour des délais sans point de départ restitué) avant le prochain lot.

---

## 6. Pièces

- Réponses : `essai-1/reponses/C24.md`, `C25.md`, `C26.md` ; `essai-2/reponses/C24.md`, `C25.md`, `C26.md`.
- Traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz`, `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `cas.json`, `mcp-vide.json` ; `essai-N/outils/Cxx-outils.md` ; `essai-N/runs.tar.gz`.
- Sources : `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`.
- Grille : `../grille.md`, révisions 1 à 30. Étalonnage : `../mesure-4a464ad-ciblee/notation-C01-C16-C18-C21-C24-C25.md`, `../resultats-4a464ad-ciblee.md`, `../resultats-d8b8240-ciblee.md`.
