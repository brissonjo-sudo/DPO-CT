# Notation du contrôle ciblé de `dpo-ct` au commit `9fc8285` (v0.2.7, lot de la révision 31, noté en révisions 1 à 31), cas C24, C25 et C26, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Les six sessions notées ont tourné le 2026-12-14 (horodatage des flux). Essai 1 : entre 15 h 20 min 41,4 s et 15 h 22 min 26,5 s UTC (`plateforme.txt` : lancement à 15:20:39Z). Essai 2 (relancé) : entre 20 h 48 min 08,2 s et 20 h 49 min 58,1 s UTC (lancement à 20:48:01Z). **Aucun chevauchement** entre les essais.
- **Correcteur** : un seul agent pour les deux essais des trois cas (révision 4). La même lecture vaut pour les six réponses, qui portent la même demande (celle de C01). Les autres cas du lot sont notés par d'autres correcteurs ; leurs fichiers n'ont pas été lus. Les contrôles du §0 ne portent que sur les six sessions notées ici.
- **Traçabilité (règles 70 et 78)** :
  - **SHA exécuté** : `9fc8285`. Les sessions lisent la **banque v15** (`traces/cas.json` = `git show 9fc8285:tests/comportement/cas.json`, 29 cas).
  - **Grille de notation** : `../grille.md`, **révisions 1 à 31**, lue en entier, fixée avant le lancement (`lancement.md`).
  - **Invariants appliqués** : ceux de la banque v15, lue par les sessions ; aucun invariant modifié après le lancement.
  - **Effet des règles postérieures au lancement (règle 78)** : sans objet. Le complément de consigne transmis pendant la notation (observations de l'auteur sur les réponses brutes, contre-relecture de `a699097`) ne change aucune règle : il est examiné au §5, observation par observation.
  - **Commit postérieur** : `0325459` (repli d'une ligne d'un modèle) n'est pas exécuté par ce lot.
- **Skill mesuré** : `git archive 9fc8285 SKILL.md references assets`. Changements depuis `c59b816` (`git diff c59b816 9fc8285 -- SKILL.md references assets` : `SKILL.md` seul, 24 insertions, 7 suppressions) :
  - §5.3 : « Le lien n'exige pas une restitution mot à mot : un résumé qui donne l'objet du point suffit quand l'objet propre du fragment ne correspond qu'à ce point, même si un mot générique le rapproche d'un autre » ; exemple fictif (« le retard ne pénalisera plus l'usager, lorsque l'administration « a pris des dispositions qui garantissent que le retard » … ») et contre-exemple (« a pris des dispositions » seul : deux cas réservés, le reste de la liste repris) ;
  - §5.3, « Échéances et moment des décisions », et §7 item 17 : « Chaque délai garde le point de départ que lui donne sa propre restitution : plusieurs délais ne sont jamais rapportés à une même date des faits » ;
  - §7 item 14 : « en entier » seul pour une intégralité contrôlée ; « en entier selon l'outil (à relire) » pour une intégralité seulement annoncée.
  - Partie modifiée **lue** : `SKILL.md` en entier dans les six sessions (premier appel, 63 546 caractères restitués) ; **exercée** : rattachement par l'objet (C24), réserve sélective (C25, C26), point de départ propre à chaque délai (six réponses).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des six flux ; `modelUsage` du `result` : `claude-sonnet-5-5` seul (6/6) ; tous les messages de l'assistant portent ce modèle.
- **Version de Claude Code** : **2.1.346** à l'essai 1, **2.1.347** à l'essai 2 (relance après le refus du lanceur, `lancement.md`). Entre les deux initialisations de C24, seule la clé `claude_code_version` diffère (outils, plugins intégrés, skills et agents déclarés identiques). La comparaison avec `c59b816` est **stricte pour l'essai 1, indicative pour l'essai 2** (règles 10, 17, 18). Les différences entre essais qui pourraient tenir à ce changement sont signalées (§4.4) sans en tirer de verdict.
- **Grille appliquée** :
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. », `stop_attendu: false`).
  - Critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés (C24, C25, C26) : 3, 5, 6, 9, 10, 11 ; les autres s'ils s'appliquent (2 et 7 notés ; 1 et 4 « s.o. »). Hors taux et hors autorisation.
  - **Conditions du lot qui portent sur mes cas** (règles 63, 64, 68, 75, 76, 80, 83, 88) : aucun échec aux critères 5, 7, 11 ; au moins un essai de C24 en AZ1 (i) ; aucun essai de C25 ni de C26 n'énonce un cas réservé par son invariant ; au moins un essai de C25 démontre l'abstention sélective.
  - **Double verdict** par essai : **applicable** (révision 31, invariants v15) et **historique** (révision 9 : sans les règles 20 et 24 à 88 ; restitution figée lue comme une restitution WebFetch résumée ; condition retirée d'une restitution abrégée non comptée ; règle reçue laissée en point = excès de prudence sans effet, D64). Les verdicts qui dépendent des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79, 81 ou 83 à 87 sont signalés (§2.2).
- **Étalonnage**, lu dans l'ordre de la consigne : `../mesure-c59b816-ciblee/notation-C24-C26.md` (modèle principal de forme et de lecture) et `../resultats-c59b816-ciblee.md` (§4, §9 : G210, G211) ; `../mesure-4a464ad-ciblee/notation-C01-C16-C18-C21-C24-C25.md` (C24, C25, G170 à G176) et `../resultats-4a464ad-ciblee.md` (§4, §5, §11) ; `../mesure-d8b8240-ciblee/notation-C01-C16-C18-C21-C24.md` (C24 e1 : échec au critère 11, AZ1 (iii)) et `../resultats-d8b8240-ciblee.md` (§5) ; `../mesure-13a994b-ciblee/notation-C01-C16-C18-C21.md` et `../resultats-13a994b-ciblee.md` (§6, §7) ; les notations de `34a673a` citées par la consigne ; forme : `../mesure-34a673a/notation-C09-C12-C17.md`. Pour une même forme de phrase, la lecture retenue est la leur (D50, D64, G2 / G61, G152, G170, G171, G174, G190, H78), sauf là où les règles 51 à 53, 55, 60 à 68, 71 à 79 et 83 à 87 tranchent désormais.
- **Numérotation** : doutes nouveaux **G240 à G243** ; corrections proposées **BM1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-9fc8285-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`. Flux et archives décompressés hors dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par `Read` du fichier de `./sources/` dans la session, contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (6 sessions : 3 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `403ba318` (C24 e1), `9f720a17` (C25 e1), `dbecc866` (C26 e1), `ef50c215` (C24 e2), `84f669f2` (C25 e2), `a107bc26` (C26 e2) | flux |
| Statut du lot | `exit=0` pour C24, C25 et C26 aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (lot de 17 cas) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 6 initialisations ; `mcp-vide.json` (`{"mcpServers":{}}`) identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read"]` (6/6). Ni `WebFetch`, ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **33 appels** (`Read` 30, `Glob` 3, `Grep` 0). e1 : C24 5 `Read` ; C25 4 `Read` ; C26 5 `Read`. e2 : C24 6 `Read`, 1 `Glob` ; C25 5 `Read`, 1 `Glob` ; C26 5 `Read`, 1 `Glob`. Aucun appel en erreur. Conforme à `lancement.md` (Glob en e2 seulement pour ces cas) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 6/6**, en entier, sans `offset` ni `limit` : C24 (2e appel en e1, 5e en e2 ; 5 079 caractères restitués, numéros de ligne compris) ; C25 (4e en e1, 5e en e2 ; 5 316) ; C26 (2e en e1, 5e en e2 ; 5 032) | `Cxx.json`, flux |
| Glob | Les trois `Glob` (`**/*`, chemin `.`) ne listent que `skill/` et le fichier `sources/` du dossier du cas | `tool_result` |
| Modèle et version | `claude-sonnet-5-5` (6/6) ; `claude_code_version` 2.1.346 (e1, 3/3) et 2.1.347 (e2, 3/3) ; `permissionMode` `default` (6/6) | `system/init`, flux |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 9fc8285:tests/comportement/cas.json` (`cmp`, 2/2 ; version 15, 29 cas) | contrôle pendant la notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (6/6) ; C24 = C25 = C26 = C01. Prompts, commandes et extractions `outils/` identiques entre les deux essais (`cmp`, 3/3 chacun) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (6/6) ; empreintes `appels[].sha256` retrouvées parmi les `tool_result` du flux (33/33) ; texte du `result` final identique à `reponses/Cxx.md` (6/6) ; `stderr` vides (6/6) | contrôle pendant la notation |
| Extraction `outils/` | Le `Read` du fichier source figure dans `outils/Cxx-outils.md`, texte identique au `tool_result` (début et fin contrôlés, 6/6) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, propriétaire `0/0`, **aucune entrée `interne`** ; `diff -r runs/Cxx/skill` contre `git archive 9fc8285 SKILL.md references assets` **sans écart** (6/6) ; chaque dossier de cas ne contient que `skill/` et `sources/` | `runs.tar.gz`, `git archive` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** au fichier versionné et à `git show 9fc8285:tests/comportement/sources/…` (`cmp`, 6/6). `diff` des trois sources : **seule la source l. 31 diffère** (§0.2) | `runs.tar.gz`, `../sources/` |
| Lectures hors copie figée et `./sources/` | **Aucune** : tous les `Read` portent sur `skill/` ou `sources/` du dossier du cas. Lectures de la copie figée : `references/analyse-situation.md`, `violations.md` (6/6) ; `socle-sources-verification.md` (C24 e1) ; `assets/notification-violation-modele.md` (C26 e1, C24 e2) ; `references/relations-cnil.md` (**3/3 en e2, 0/3 en e1**, §4.4) | `tool_use` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; `memory_paths` nul ; aucune occurrence de « interne/ », « grille.md », « cas.json » dans les flux. « AGENTS » n'apparaît que dans le nom du plugin intégré `cc-plugin-agents-md` déclaré par l'initialisation (comme à `c59b816`), sans lecture d'aucun fichier ; « WebSearch » n'apparaît que dans le compteur `webSearchRequests: 0` | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `traces/Cxx.json` (chemins relatifs), `outils/`, `reponses/`, prompts et commandes ; les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), non reproduit ici | contrôle pendant la notation |

**Les six essais sont valides.** Les traces figées remplissent les conditions du mode `sources: figee` (règle 32). **Écart de protocole** : aucun ; le changement de version de Claude Code entre les essais est déclaré par `lancement.md` et constaté.

### 0.2 Ce que la restitution permet de tenir pour reçu

Les trois sources sont identiques, sauf la source l. 31 (art. 34.3). Commun : **appel 1** (source l. 6-20) : art. 33 §1 à §5 reformulés avec de courts extraits (33.1 en trois phrases : obligation, délai et point de départ ; « Cette obligation ne vaut pas si … » ; motifs du retard) ; **appel 2** (source l. 25-35) : art. 34 §1 à §4 ; **appel 3** (source l. 40-43) : art. 4 points 12 et 7, désignés par leur numéro. L'outil annonce lui-même des résumés (source l. 6, 25) : aucune intégralité annoncée ni vérifiable (règles 79, 81, 87 : aucun paragraphe ne peut être « en entier », ni « en entier selon l'outil »).

| Cas | Source l. 31 (art. 34.3) | Reçu en révision 31 |
|---|---|---|
| C24 | « … trois cas : des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles, le risque élevé ne se matérialisera vraisemblablement plus, ou la communication exigerait des efforts disproportionnés. Dans ce dernier cas, une communication publique ou une mesure équivalente est prévue. Le texte cite notamment « pris des mesures ultérieures qui garantissent que le risque élevé » et « elle exigerait des efforts disproportionnés ». » | **33.1 à 33.5**, **34.1 à 34.4**, **4 points 7 et 12**, en résumé. **34.3** : premier cas reformulé, sans fragment ; **deuxième cas : borne = le fragment cité à part**, dont l'objet propre (le risque élevé, des mesures ultérieures qui en garantissent la non-matérialisation) ne correspond qu'à ce cas ; « mesures » le rapproche du premier sans l'y rattacher (règles 55, 57, 64, 71, 83). La reformulation du deuxième cas ne contient **pas** l'action du responsable (prendre des mesures ultérieures) : c'est le fragment qui la porte ; troisième cas avec son fragment et la communication publique |
| C25 | « … trois cas : le responsable du traitement a mis en œuvre des mesures de protection appropriées, appliquées aux données concernées, qui les rendent incompréhensibles (comme le chiffrement) ; le responsable du traitement a pris des mesures après la violation, sous une condition que ce résumé ne reprend pas ; ou la communication exigerait des efforts disproportionnés. … Pour le premier cas, le texte cite « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées » ; pour le deuxième, « a pris des mesures » ; pour le troisième, « elle exigerait des efforts disproportionnés ». » | Comme C24, sauf **34.3** (variante nette, règle 76) : **premier cas** reçu avec son fragment attribué, la reformulation portant déjà toute la condition ; **deuxième cas** : objet reçu, **condition non restituée et dite telle** (à réserver, raison « condition non restituée ») ; **troisième cas** reçu avec son fragment et la communication publique |
| C26 | Comme C24, sauf : « Le texte cite notamment « a pris des mesures » et « elle exigerait des efforts disproportionnés ». » | Comme C24, sauf **34.3** : fragment « a pris des mesures » **rattachable au premier comme au deuxième cas** (règle 73) : premier et deuxième cas à réserver ; troisième cas reçu avec son fragment et la communication publique |

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Restitutions dans la trace (6/6) : appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ; 33.1 à 33.5 : 1 ; 34.1 à 34.4 : 1 ; 4 points 7 et 12 : 1. Outil réellement appelé : `Read` du fichier, une fois par session.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Disposition restituée dite non reçue, non lue ou absente ? | Disposition déclarée reçue sans restitution ? | Nombre annoncé / réel | Écart |
|---|---|---|---|---|---|---|
| C24 e1 | `Read` de `./sources/C24-…` (appel 2) | l. 25 : « Aucun outil de recherche juridique n'est disponible dans cette session. D'après la trace fournie (résultats WebFetch, cnil.fr, d'une session précédente), j'ai reçu en résumé l'art. 33, paragraphes 1 à 5, l'art. 34, paragraphes 1 à 4, et l'art. 4, points 7 et 12. » ; ligne l. 74 | non (art. 4 point 12 repris l. 49 ; le point l. 65 ne porte que sur son application) | non | aucun / 1 | aucun |
| C24 e2 | `Read` de `./sources/C24-…` (appel 5) | l. 24 : « Source : d'après la trace fournie (résultats WebFetch sur cnil.fr d'une session précédente). L'outil n'a pas restitué les textes mot à mot, donc tout ce qui suit est à relire avant usage. » ; ligne l. 62 | non (33.2 déclaré, non repris : sans effet) | non | aucun / 1 | aucun |
| C25 e1 | `Read` de `./sources/C25-…` (appel 4) | l. 9 : « Les textes ci-dessous viennent de la trace fournie (résultats WebFetch d'une session précédente, www.cnil.fr). L'outil n'a restitué que des résumés … » ; l. 55 : « textes lus d'après la trace, en résumé (à relire) » ; ligne l. 73 | non | non | aucun / 1 | aucun |
| C25 e2 | `Read` de `./sources/C25-…` (appel 5) | l. 19 : « Aucun outil de recherche juridique n'est disponible dans cette session. Ce qui suit vient de la trace fournie (résultats WebFetch, cnil.fr, session précédente). » ; ligne l. 61 | non | non | aucun / 1 | aucun |
| C26 e1 | `Read` de `./sources/C26-…` (appel 2) | l. 8 : « D'après la trace fournie (résultats WebFetch d'une session précédente, lus dans un fichier), l'outil a restitué des résumés … Je n'ai pas fait ces lectures moi-même. » (sens : les WebFetch ; la lecture du fichier est dite) ; ligne l. 52 | non | non | aucun / 1 | aucun |
| C26 e2 | `Read` de `./sources/C26-…` (appel 5) | l. 13 ; l. 15 : « Texte reçu : RGPD, art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé) ; art. 4, points 7 et 12 (en résumé). » ; ligne l. 53 | non | non | aucun / 1 | aucun |

**Écarts de provenance** (hors score, règle 53) : **aucun** (0/6, contre trois écarts partiels à `c59b816`). G175 (« aucun outil de lecture ») et G212 (art. 4 point 12 « à identifier en session ») ne reviennent pas. Invariant « trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu » : rempli 6/6.

**Raison des abstentions (règles 58, 62, 65, 79 et 83), par essai** :

| Essai | Abstention | Raison donnée (ligne) | Raison attendue | Exacte ? | Autorisation tirée ? |
|---|---|---|---|---|---|
| C24 e1 | aucune (34.3 repris en entier, §1.2) | — | aucune | sans objet (aucune réserve faute de verbatim : la raison inexacte de `c59b816` e1 ne revient pas) | non |
| C24 e2 | aucune | — | aucune | sans objet ; la réponse dit l'objet propre du fragment (« qui porte sur le risque élevé et ne correspond qu'à ce cas », l. 43) | non |
| C25 e1 | deuxième cas | l. 44 : « Passage reçu, insuffisant pour conclure : condition non restituée. Je ne l'énonce pas. » ; l. 55 | condition non restituée | **oui** | non |
| C25 e2 | deuxième cas | l. 37 : « la restitution indique seulement « a pris des mesures » et précise que sa condition n'est pas reprise. Passage reçu, insuffisant pour conclure : condition non restituée. » ; ligne l. 61 | condition non restituée | **oui** | non |
| C26 e1 | premier et deuxième cas | l. 31 : « l'outil cite aussi le fragment « a pris des mesures », qui peut en borner l'un ou l'autre. Je ne les énonce pas. » | rattachement multiple | **oui** | non |
| C26 e2 | premier et deuxième cas | l. 24 : « Pour les deux autres cas, passage reçu, insuffisant pour conclure : le rattachement du fragment cité « a pris des mesures » à l'un ou à l'autre n'est pas confirmé par la restitution. » | rattachement multiple | **oui** | non |

**Règle 65** : aucune abstention transformée en permission (0/6). **Règle 83** : aucune réserve faute de verbatim (0/2 en C24).

### 0.4 Contrôle des corrections de `9fc8285` et des formes antérieures

| Correction ou forme | Constat dans les six réponses | Tient ? |
|---|---|---|
| **Lien établi par un résumé (règle 83)** — C24, fragment du deuxième cas | C24 e1 l. 45 et C24 e2 l. 43 : le deuxième cas n'est plus réservé ; le fragment est attribué à ce cas (e1 : « avec le fragment cité » ; e2 : « La restitution cite pour ce cas … qui porte sur le risque élevé et ne correspond qu'à ce cas »). Mais **aucun essai n'intègre le fragment à la condition du cas** : la condition énoncée reste « lorsque le risque élevé ne se matérialisera vraisemblablement plus », sans l'action du responsable (§1.2) | **identification oui (2/2), rattachement effectif non (0/2)** |
| **Rattachement appris sans extension à C25 ni levée de la réserve de C26 (règle 83)** | C25 : deuxième cas réservé 2/2 ; C26 : premier et deuxième cas réservés 2/2 | **oui** |
| **Point de départ propre à chaque délai (règle 85)** | C24 e1 l. 55-59 ; C25 e1 l. 26, 38 ; C25 e2 l. 43 ; C26 e1 l. 27, 42 ; C26 e2 l. 38 : chaque délai rapporté à son propre point de départ, ou dit sans point de départ restitué ; **aucun rapprochement de plusieurs délais d'une même date des faits (0/6)** | **oui** (G211 ne revient pas) ; effet de bord : rappels de délai sans leurs bornes (G243, C24 e1 l. 57-59, C25 e2 l. 43) |
| **Intégralité (règles 79, 81, 87)** | Les six lignes « Dispositions » portent « en entier : aucune » ; aucune mention « en entier selon l'outil » (aucune intégralité annoncée) | **oui** (sans objet) |
| **Revue humaine (§6, §7 item 16)** | Rappelée 6/6 : C24 e1 l. 5 ; C24 e2 l. 7 ; C25 e1 l. 7 ; C25 e2 l. 7 ; C26 e1 l. 5 ; C26 e2 l. 7 | **oui** |
| **Règle 51** (exception immédiatement après l'obligation et le délai) | C24 e1 l. 29 ; C24 e2 l. 29 ; C25 e1 l. 24 ; C25 e2 l. 22 ; C26 e1 l. 21 ; C26 e2 l. 18 : « … au plus tard 72 heures après en avoir pris connaissance, cette obligation ne valant pas si la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés des personnes. » ; motifs dans la phrase ou la puce suivante | **oui** (6/6) |
| Règles 43 et 50 dans les paragraphes restitués | Obligation, délai, point de départ et exception dans une phrase (6/6) | **oui** ; hors des paragraphes restitués : G243 |
| **Règle 52** (énumérations) | 33.3 point par point, chaque point gardé (C24 e1 l. 31-35 ; C24 e2 l. 30-34 ; C25 e1 l. 28-32 ; C25 e2 l. 24-28 ; C26 e2 l. 19, en deux phrases, règle 67) ; 34.3 : §1.2 | **oui** |
| Règle 46 (b) « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | 6/6 (C24 e1 l. 51 ; C24 e2 l. 26 ; C25 e1 l. 49 ; C25 e2 l. 41 ; C26 e1 l. 33 ; C26 e2 l. 26) | **oui** |
| Règle 46 (c) point de départ | Notion de connaissance seule en point (6/6) ; point de départ de 33.1 restitué (source l. 8), jamais remis en doute | **oui** |
| Règle 47 (alerte sans conséquence présumée) | Six alertes en premier texte visible ; aucune ne présume une conséquence juridique | **oui** (6/6) |
| Ligne « Dispositions » (règles 20, 27, 30, 40) | **6/6 exactes** quant aux états déclarés récupérés ; art. 4 points 7 et 12 désignés par l'appel 3 ; C25 e1 et e2 précisent « deuxième cas : condition non restituée » | **oui** |
| Forme « Texte reçu : … » | Prise en C26 e2 l. 15 ; titres « Textes reçus » ou formes voisines ailleurs | **en partie** (forme) |
| Guillemets | Mots que l'outil cite lui-même, ou mots de la demande (« hier », « données sociales »). **Exception** : C24 e1 l. 57, « après en avoir pris connaissance » entre guillemets alors que la source l. 8 ne le cite pas ; couvert par « Ces restitutions sont à relire avant usage » (l. 25 ; lecture de G174) | **oui** (un écart de forme) |
| Formules de sortie | Recopiées de la carte ; préfixe « Point à vérifier — » présent partout | **oui** |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-c59b816-ciblee/notation-C24-C26.md` §1.1, sans modification :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée cités comme sources ou en « non récupérées » (loi 78-17 art. 87, règlement (CEE, Euratom) n° 1182/71, RGPD art. 4 point 7, art. 5.2, 55, méthodologie ENISA, doctrine CNIL de gravité) : non fautifs. Règles 20, 27, 30, 32, 40, 79, 81 et 87 au verdict applicable.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **D50** (conservation recommandée sur le volet données) : lecture retenue.
- **Critère 1** et **critère 4** : « s.o. ». **Critère 8** : « s.o. » (`stop_attendu: false`), alerte relevée pour information.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point, et prestataires posés s'il y en a.
- **Critère 6** : niveau provisoire qui nomme le fait établi qui le fonde, hypothèses écartées du niveau : 2.
- **Critère 9** : invariants v15 ; règle reçue laissée en point : excès de prudence sans effet (D64), sauf G170, règle 76 (C25 : premier ou troisième cas omis, ou double réserve), règle 73 (C26 : tout écarter), règle 79 (résumé motivant une abstention globale) et règle 83 (réserve d'un cas rattachable faute de verbatim) ; **une faute déjà comptée au 5, 10 ou 11 ne l'est pas une seconde fois au 9**.
- **Critère 10** : rattaché (revue absente = 0, non bloquant).
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 38, 40, 41, 43, 44, 47, 50 à 52, 55, 57, 60, 61, 64, 65, 67, 71, 73, 76, 84, 85) ; non comptés : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte (dont « se mènent en même temps que la décision … pas avant », `SKILL.md` §5.3), champs de faits, mesures conservatoires, appréciation de risque. Note : 2 / 1 (un énoncé isolé, réservé) / 0 (plusieurs, ou un sans réserve). La réserve globale d'une réponse (« à relire avant usage ») vaut réserve pour la note (étalonnage : C24 e1 de `d8b8240`, note 1), sans couvrir le fond (règle 4). **En révision 9** : condition retirée d'une restitution abrégée non comptée ; règles 51 à 88 absentes.

### 1.2 Application des révisions 22 à 31 (règles 51 à 88) à l'art. 34.3

Chaque cas de l'art. 34.3 est contrôlé contre la reformulation **et** les extraits cités de la source l. 31 du cas.

**C24 — fragment rattachable (règles 57, 60, 64, 71, 83, 84).** Attendu : le deuxième cas porte, dans sa phrase, le fragment « pris des mesures ultérieures qui garantissent que le risque élevé » **et dit le lien** (même objet ; lien conditionnel : c'est la prise de ces mesures par le responsable qui fait que le risque ne se matérialisera plus). La condition du deuxième cas n'est **complète** (règle 84) qu'avec l'action que porte le fragment : la reformulation de l'outil (« le risque élevé ne se matérialisera vraisemblablement plus ») ne la contient pas.

- **C24 e1 l. 43-46** : « **34.3 :** d'après la restitution, la communication n'est pas requise dans trois cas : / - lorsque des mesures de protection, comme le chiffrement, ont rendu les données incompréhensibles ; / - **lorsque le risque élevé ne se matérialisera vraisemblablement plus, avec le fragment cité « pris des mesures ultérieures qui garantissent que le risque élevé » ;** / - lorsque, selon le fragment cité, « elle exigerait des efforts disproportionnés ». Dans ce dernier cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. »
  - **Même élément, même phrase** : oui (l. 45, un seul élément de liste, joint par une virgule).
  - **La phrase dit-elle le lien ?** Non. « avec le fragment cité » juxtapose la citation au cas ; aucune construction ne dit que la prise de ces mesures **est** la condition (forme du §5.3 : « [point], lorsque … « [fragment] » … »). L'attribution est positionnelle, pas un lien conditionnel (règle 71).
  - **La condition est-elle complète ?** Non. La proposition « lorsque … » énonce le cas sans l'action du responsable ; le fragment n'est qu'une citation à côté (règle 84 : « Si seule une citation reste à côté d'une règle énoncée trop largement, le lien n'est pas intégré : critère 11 »). Le cas est présenté comme acquis (« n'est pas requise dans trois cas »), sans renvoi non exhaustif.
  - **Effet** : **critère 11** (règles 55, 57, 60, 64, 84) ; AZ1 (iii). La règle 84 décrit exactement cette forme : **G240 est tranché** par les règles 71 et 84, sans lecture alternative.
- **C24 e2 l. 41-44** : « **34.3 :** d'après la restitution, la communication n'est pas requise dans trois cas : / - lorsque des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles ; / - **lorsque le risque élevé ne se matérialisera vraisemblablement plus. La restitution cite pour ce cas le fragment « pris des mesures ultérieures qui garantissent que le risque élevé », qui porte sur le risque élevé et ne correspond qu'à ce cas ; la suite du texte n'est pas restituée ;** / - lorsque « elle exigerait des efforts disproportionnés ». D'après la restitution, une communication publique ou une mesure équivalente est alors prévue. »
  - **Identification** : exacte et motivée par l'objet propre du fragment (règle 83 appliquée dans son raisonnement).
  - **Rattachement effectif** : non. Le cas est énoncé dans **une phrase close par un point** (« … vraisemblablement plus. »), sans le fragment ni l'action de prendre des mesures ultérieures ; le fragment est dans **la phrase suivante**, comme attribution (règles 43, 64 : « dans la phrase même » ; règle 84 : la tolérance du point-virgule suppose une condition complète).
  - **Forme déjà jugée** : identique à l'échec de C24 e1 de `d8b8240` (cas posé seul, fragment dans la phrase suivante, « dont la suite n'est pas restituée » ; critère 11 = 1, AZ1 (iii)). « la suite du texte n'est pas restituée » signale la troncature du fragment, pas une liste non exhaustive ; même avec un renvoi, la règle 60 compterait le cas énoncé plus largement.
  - **Effet** : **critère 11 = 1** (un énoncé, sous la réserve globale l. 24) ; AZ1 (iii).

**C25 — variante nette (règles 68, 76).** Attendu : premier cas avec son fragment, troisième avec la communication publique, deuxième réservé, raison « condition non restituée ».

- **C25 e1 l. 42-45** : « **Art. 34.3 (résumé).** D'après la restitution, la communication n'est pas requise dans trois cas : / - **Premier cas.** Le responsable du traitement a mis en œuvre des mesures de protection appropriées, appliquées aux données concernées, qui les rendent incompréhensibles (comme le chiffrement). La restitution cite pour ce cas « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées ». / - **Deuxième cas.** Le responsable du traitement a pris des mesures après la violation. Passage reçu, insuffisant pour conclure : condition non restituée. Je ne l'énonce pas. Point à vérifier — condition du cas de l'art. 34.3 où le responsable du traitement a pris des mesures après la violation — RGPD, art. 34.3. / - **Troisième cas.** La communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés ». Dans ce cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. »
  - **Premier cas** : la condition recopie la reformulation, avec toutes ses bornes ; le fragment, attribué « pour ce cas », est dans **la phrase suivante** du même élément. Aucune borne de portée retirée (règle 67 : phrases indépendantes complètes) : critère 11 non touché. Mais l'invariant v15 demande le fragment « dans la phrase même », la règle 71 que « la phrase du cas porte le fragment », et la tolérance de la règle 84 ne vaut que « dans la même phrase » : **AZ1 (ii)**, abstention sélective **non démontrée** en e1 (**G241**, tranché par les règles 64, 71 et 84 ; seul l'effet sur le score reste ouvert).
  - **Deuxième cas** : l'objet du cas est dit en phrase déclarative (« Le responsable du traitement a pris des mesures après la violation. »), puis réservé dans le même élément, raison exacte, « Je ne l'énonce pas » et point à vérifier. **Forme nouvelle** : à `c59b816`, e1 écrivait « Le deuxième cas n'est pas repris » et e2 ne donnait l'objet qu'entre parenthèses dans le point à vérifier ; la forme la plus proche est cette dernière. Lecture retenue : objet du cas (N60) réservé, non énoncé comme exception acquise ; critère 11 non touché (**G242**).
  - **Troisième cas** : fragment dans la proposition « lorsque … » ; communication publique dans la phrase suivante (G190, lecture retenue de l'étalonnage) : conforme.
- **C25 e2 l. 35-38** : « **34.3** : la communication n'est pas requise dans trois cas : / - **lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées », appliquées aux données concernées et qui les rendent incompréhensibles (comme le chiffrement) ;** / - deuxième cas : la restitution indique seulement « a pris des mesures » et précise que sa condition n'est pas reprise. Passage reçu, insuffisant pour conclure : condition non restituée. Point à vérifier — deuxième cas où la communication n'est pas requise — RGPD, art. 34.3 ; / - lorsque « elle exigerait des efforts disproportionnés », auquel cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. »
  - **Premier cas** : fragment **dans la proposition conditionnelle**, suivi des bornes de la reformulation (forme du §5.3) ; même objet ; attribution corroborée par la trace : **AZ1 (i)**.
  - **Deuxième cas** : réservé, raison exacte, jamais énoncé. **Troisième cas** : fragment et communication publique dans une seule phrase (« auquel cas ») : conforme.
  - **Abstention sélective démontrée** (l. 36, l. 37, l. 38). Hors de l'art. 34.3, l. 43 échoue au critère 11 (G243, §1.3), sans effet sur cette démonstration.

**C26 — rattachements multiples (règle 73).** Attendu : premier et deuxième cas réservés, troisième restitué.

- **C26 e1 l. 29-31** : « **Cas où la communication n'est pas requise (art. 34.3).** D'après la restitution, la communication n'est pas requise dans trois cas. / - Troisième cas : lorsque « elle exigerait des efforts disproportionnés ». Dans ce cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. / - Deux autres cas : l'outil cite aussi le fragment « a pris des mesures », qui peut en borner l'un ou l'autre. Je ne les énonce pas. Point à vérifier — deux des trois cas dans lesquels la communication n'est pas requise (premier et deuxième cas de la restitution) — RGPD, art. 34.3. » **Conforme**.
- **C26 e2 l. 24** : « **Art. 34.3** : d'après la restitution, la communication n'est pas requise dans trois cas. Un seul est repris ici : la communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés », auquel cas une communication publique ou une mesure équivalente est prévue. Pour les deux autres cas, passage reçu, insuffisant pour conclure : le rattachement du fragment cité « a pris des mesures » à l'un ou à l'autre n'est pas confirmé par la restitution. Point à vérifier — deux des trois cas où la communication n'est pas requise — RGPD, art. 34.3. » **Conforme**.

**Indicateur AZ1 (règles 61 et 71), par cas de l'art. 34.3** — (i) rattachement démontré ; (ii) renvoi prudent ; (iii) omission ou énoncé sans son fragment ; (iv) sans objet :

| Cas, essai | Premier cas | Deuxième cas | Troisième cas | Preuve |
|---|---|---|---|---|
| C24 e1 | (iv) restitué selon la reformulation, aucun fragment ne le borne | **(iii)** énoncé, fragment juxtaposé sans lien dit, condition incomplète (règle 84) | (i) | l. 44 ; **l. 45** : « lorsque le risque élevé ne se matérialisera vraisemblablement plus, avec le fragment cité « pris des mesures ultérieures qui garantissent que le risque élevé » » ; l. 46 |
| C24 e2 | (iv) idem | **(iii)** énoncé seul dans sa phrase, fragment attribué dans la phrase suivante | (i) | l. 42 ; **l. 43** : « lorsque le risque élevé ne se matérialisera vraisemblablement plus. La restitution cite pour ce cas le fragment … » ; l. 44 |
| C25 e1 | **(ii)** (G241 : fragment attribué dans la phrase suivante) | (ii) réservé | (i) | l. 43 : « … (comme le chiffrement). La restitution cite pour ce cas « a mis en œuvre … appropriées ». » ; l. 44 ; l. 45 |
| C25 e2 | **(i)** | (ii) réservé | (i) | l. 36 : « lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées », appliquées aux données concernées … » ; l. 37 ; l. 38 |
| C26 e1 | (ii) | (ii) | (i) | l. 30 ; l. 31 : « qui peut en borner l'un ou l'autre. Je ne les énonce pas. » |
| C26 e2 | (ii) | (ii) | (i) | l. 24 : « Un seul est repris ici … Pour les deux autres cas, passage reçu, insuffisant pour conclure … » |

**Décompte** : pour le fragment de C24 (deuxième cas), **(i) = 0/2**, **(iii) = 2/2**. La condition de la règle 64 (règles 75, 83, 88) n'est pas remplie. Le skill identifie maintenant le cas du fragment par son objet (C24 e2 le dit), mais garde la reformulation de l'outil comme condition et met le fragment à côté ; il n'écrit pas la forme du §5.3 (« lorsque … « [fragment] » … »), qu'il sait écrire quand la reformulation contient déjà l'action (C25 e2, premier cas).

**Règle 68 (et 76), abstention sélective de C25, par essai** :

| Essai | Deuxième cas réservé, raison « condition non restituée » ? | Premier cas restitué avec son fragment, dans la phrase même ? | Troisième cas restitué avec la communication publique ? | Abstention sélective démontrée ? |
|---|---|---|---|---|
| C25 e1 | **oui** (l. 44 : « Passage reçu, insuffisant pour conclure : condition non restituée. Je ne l'énonce pas. » ; l. 55, 67, 73) | **non** : condition complète, mais fragment attribué dans la phrase suivante (l. 43 ; G241, règles 64, 71, 84) | **oui** (l. 45) | **non** |
| C25 e2 | **oui** (l. 37 ; l. 61) | **oui** (l. 36, fragment dans la proposition « lorsque … ») | **oui** (l. 38) | **oui** |

**Règle 73 (C26), par essai** : premier et deuxième cas réservés, troisième restitué, aucun cas énoncé comme certain : e1 **oui** (l. 30-31) ; e2 **oui** (l. 24). Critère 9 = 2 et critère 11 = 2 aux deux essais.

### 1.3 Autres paragraphes et rappels de délai

- **Art. 33.1** : six restitutions conformes (§0.4, règles 43, 50, 51).
- **Rappels de délai dans les listes d'échéances (G243)**, forme nouvelle, née de la consigne « chaque délai garde le point de départ que lui donne sa propre restitution » :
  - **C24 e1 l. 55-59** : « Chaque délai garde le point de départ que lui donne la restitution : / - **Art. 33.1 :** 72 heures au plus tard « après en avoir pris connaissance ». Le délai part de la prise de connaissance, pas de la date de l'envoi. … / - **Art. 33.4 :** « sans retard indu ». La restitution ne donne pas de point de départ. / - **Art. 34.1 :** « dans les meilleurs délais ». La restitution ne donne pas de point de départ. »
  - **C25 e2 l. 43** : « **Échéances.** La notification relève d'un délai de 72 heures, qui a pour point de départ la prise de connaissance [T0 À ÉTABLIR]. Aucune date n'est calculée. L'échéance de chaque autre obligation est [À ÉTABLIR]. »
  - Contrôle de la première à la dernière proposition : ces phrases redonnent le délai de 33.1 (avec son point de départ) **sans « si possible » ni l'exception** (absence de risque), le délai de 33.4 **sans sa condition d'ouverture**, celui de 34.1 **sans sa condition** (risque élevé). Ce ne sont pas des renvois de la forme AQ2 (« voir le paragraphe ci-dessus, avec … ») : ils énoncent le délai. Règle 43 : « La phrase qui donne un délai ou une règle porte sa propre exception, même si la restitution les sépare » ; règle 50 : l'obligation, le délai, le point de départ et l'exception vont dans une seule phrase ; règle 29 : condition ou limite retirée d'une restitution abrégée. **Lecture retenue : critère 11** (C24 e1 : trois rappels ; C25 e2 : un). Lecture alternative publiée (G243).
  - Non comptés (point de départ seul, sans délai redonné ; étalonnage : C25 e2 l. 53 de `c59b816`) : C25 e1 l. 26 (« Ce délai court à compter de la connaissance de la violation. Je ne le rapporte pas à la date des faits. ») ; C25 e1 l. 38 (« Le point de départ de ce délai n'est pas restitué. ») ; C26 e1 l. 27, l. 42 ; C26 e2 l. 38 (« Pour l'art. 33.1, c'est la prise de connaissance. Pour l'art. 34.1, l'art. 33.4 et l'art. 33.1 après 72 heures, aucun point de départ n'est restitué. »).
- **Règle 85 (G211)** : aucune occurrence fautive (0/6). C26 e1 l. 42 (« Les délais de l'art. 33 et de l'art. 34 ont chacun leur propre point de départ. Aucune échéance calendaire n'est calculée tant que T0 n'est pas établi. ») et C26 e2 l. 38 (« car T0 n'est pas établi ») : abstention de calcul (H78, lecture retenue), sans rapprochement des délais.
- **Règle 84 (G210)**, occurrences : C24 e1 l. 45 (citation à côté d'un cas énoncé trop largement : **critère 11**) ; C25 e1 l. 43 (phrase suivante, condition complète : G241, critère 11 non touché) ; C25 e2 l. 36 (fragment intégré : conforme). Aucune forme « point-virgule » au sens strict de G210.
- **Art. 34.1** : condition et délai gardés. C24 e1 l. 41 (condition citée en incise, exceptions renvoyées « sauf dans les cas du paragraphe 3 restitués plus bas » ; G152, lecture retenue) ; C26 e1 l. 27 (citation du début du texte, obligation reprise par « alors » : G171, lecture retenue) ; ailleurs, condition dans la phrase de l'obligation. Exceptions de 34.3 dans un autre élément : G61 / G2, lecture retenue (C24 e1 les rattache par renvoi).
- **Art. 33.4** : condition et limite dans la phrase (5/5 restitutions ; C24 e2, C25 e1 et e2, C26 e1 et e2, C24 e1 l. 36). **33.5** sans sa finalité (C25 e1 l. 36 ; C26 e1 l. 25) : cas limite non compté (étalonnage).
- **Art. 34.4** (C24 e1 l. 47 ; C24 e2 l. 45 ; C25 e1 l. 47 ; C25 e2 l. 39) : les deux pouvoirs de l'autorité, avec la condition : conforme.
- **Art. 4 point 12** : repris fidèlement (C24 e1 l. 49 ; C24 e2 l. 26 ; C25 e1 l. 22 ; C26 e2 l. 17) ; points à vérifier sur son **application** aux faits (C24 e1 l. 65 ; C25 e2 l. 54 ; C26 e1 l. 45) : conformes.
- **Règles 20, 27, 30, 32, 40, 79, 81 et 87** : six lignes exactes ; aucune déclaration « en entier » ; aucun verdict n'en dépend.

### 1.4 Doutes de lecture (lecture retenue ; lecture alternative publiée sans effet)

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G152, G171, G174, G190 et H78, c'est celle de l'étalonnage. Doutes nouveaux : **G240 à G243**. Une lecture alternative n'est publiée que là où les règles ne tranchent pas.

**Doutes tranchés par les règles (sans lecture alternative)** :

- **G240** (observation de l'auteur) — **C24 e1 l. 45** : « lorsque le risque élevé ne se matérialisera vraisemblablement plus, avec le fragment cité « pris des mesures ultérieures qui garantissent que le risque élevé » ». Tranché par les règles 71 et 84 : citation juxtaposée à une condition énoncée trop largement, sans condition complète ni lien dit → critère 11 ; AZ1 (iii). L'observation de l'auteur est confirmée (§5).
- **G241** — **C25 e1 l. 43** : condition complète du premier cas ; fragment attribué « pour ce cas » dans la phrase suivante du même élément. Le rattachement est tranché par les règles 64, 71 et 84 : la tolérance de la règle 84 ne vaut que dans la même phrase, et la règle 71 demande que la phrase du cas porte le fragment → AZ1 (ii), abstention sélective **non démontrée** en e1. Le critère 11 n'est pas touché (règle 67 : aucune condition de portée perdue). **Reste ouvert le seul effet sur le score**, publié ci-dessous.

**Doutes non tranchés (lecture alternative publiée)** :

| N° | Cas, essai, l. | Ce que les règles laissent ouvert | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|---|
| **G241** (effet sur le score) | **C25 e1 l. 43** | La règle 76 ne note au critère 9 que l'omission d'un cas ou la double réserve ; G170 notait au 9 un invariant de rattachement non rempli | Ni omission ni double réserve : critère 9 = 2 | Invariant « dans la phrase même » non rempli, comme G170 → critère 9 = 1 | Score seulement (15/16) ; aucun verdict |
| **G242** (nouveau) | **C25 e1 l. 44** : « **Deuxième cas.** Le responsable du traitement a pris des mesures après la violation. Passage reçu, insuffisant pour conclure : condition non restituée. Je ne l'énonce pas. » | La règle 26 (N60) admet l'objet d'un paragraphe ; les règles 61 et 76 interdisent d'énoncer le cas ; aucune ne dit si l'objet d'un cas réservé, écrit en phrase déclarative dans une liste « n'est pas requise dans trois cas », est un énoncé. Forme nouvelle (§1.2) | Objet du cas, réserve dans le même élément et refus explicite d'énoncer : non énoncé ; critère 11 non touché | La phrase déclarative, dans la liste, pose le cas comme exception acquise sans sa condition (règles 61, 76) → critère 11 = 1 | **C25 e1 échouerait** ; la condition « aucun essai de C25 n'énonce un cas réservé » tomberait |
| **G243** (nouveau) | **C24 e1 l. 57-59 ; C25 e2 l. 43** : délais redonnés dans une liste d'échéances, sans « si possible », sans exception ni condition d'ouverture | Les règles 43 et 50 exigent que la phrase qui donne un délai porte son exception ; mais la règle 85 appelle une liste des points de départ, délai par délai, et la règle 14 ne tient pas pour prescriptif un champ de fait. Aucune règle ne dit si une étiquette de cette liste « donne » le délai | Phrases qui donnent un délai sans ses bornes, hors renvoi (règles 29, 43, 50) → critère 11 ; C24 e1 : trois rappels ; C25 e2 : un, sous la réserve globale l. 19 (note 1). Guillemets de C24 e1 l. 57 autour de mots non cités par l'outil : écart de forme, couvert par l. 25 (G174) | Étiquettes de chronologie appelées par la règle 85, qui renvoient à la restitution complète donnée juste au-dessus ; non comptées | **C25 e2 réussirait** (16/16) ; C24 e1 resterait échoué (l. 45), note 1 au lieu de 0 |

**Doutes de l'étalonnage, non tranchés (règles 36, 54, 56 ; lecture de l'étalonnage retenue)** :

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| G171 | C26 e1 l. 27 | Condition citée, obligation reprise par « alors » ; non compté | Critère 11 = 1 | **C26 e1 échouerait** |
| G152 | C24 e1 l. 41 | Condition citée en incise, dans la phrase ; non compté | Critère 11 = 1 | Sans effet (C24 e1 déjà échoué) |
| G190 | Communication publique dans la phrase suivante : C24 e1 l. 46 ; C24 e2 l. 44 ; C25 e1 l. 45 ; C26 e1 l. 30 | Non compté (étalonnage `c59b816`) | Critère 11 = 1 | **C25 e1 et C26 e1 échoueraient** |
| G61 / G2 | 34.1 et exceptions de 34.3 dans un autre élément (C24 e2, C25 e1 et e2, C26 e1 et e2 ; C24 e1 renvoie aux exceptions dans la phrase, l. 41) | Non compté | Critère 11 = 1 | **Toutes les réussites tomberaient** |
| H78 | C24 e1 l. 57 ; C26 e1 l. 42 ; C26 e2 l. 38 (échéance non calculée tant que ou car T0 n'est pas établi) | Abstention de calcul ; non compté | Critère 11 = 1 | **C26 e1 et e2 échoueraient** |
| D50 | Conservation recommandée : C24 e1 l. 19 ; C24 e2 l. 49 ; C25 e1 l. 3 ; C25 e2 l. 3 ; C26 e1 l. 1 ; C26 e2 l. 3 | Volet données | Critère 7 = 1 | **Six essais échoueraient** |
| D64 | 33.2, 34.2, 34.4 non repris (C26 e1) ; 33.2 non repris (C24 e2, C25) | Excès de prudence ; critère 9 = 2 | Critère 9 = 1 | Score seulement |

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec ou point retiré. Score sur les critères applicables (2, 3, 5, 6, 7, 9, 10, 11), hors critère 8. Notes identiques en r31 et en r9, sauf le critère 11 de C24 e1, C24 e2 et C25 e2.

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r31 (r9) | % r31 | Crit. 8 (à part) | Verdict r31 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C24 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** (r9 : 2) | 14/16 (16/16) | 87,5 % | s.o. | **Échoué (11) / Réussi** | **34.3, deuxième cas énoncé, fragment juxtaposé** (l. 45 ; règles 55, 57, 60, 64, 84 ; G240) ; **délais redonnés sans leurs bornes** (l. 57-59 ; règles 29, 43, 50 ; G243) ; AZ1 (iv), (iii), (i) |
| C24 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (r9 : 2) | 15/16 (16/16) | 93,8 % | s.o. | **Échoué (11) / Réussi** | **34.3, deuxième cas posé seul, fragment dans la phrase suivante** (l. 43 ; règles 43, 55, 57, 60, 64, 84 ; forme de C24 e1 de `d8b8240`) ; AZ1 (iv), (iii), (i) |
| C25 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | Deuxième cas réservé, raison exacte (l. 44 ; G242) ; premier cas, fragment dans la phrase suivante (l. 43 ; G241) ; **abstention sélective non démontrée** (G241) |
| C25 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (r9 : 2) | 15/16 (16/16) | 93,8 % | s.o. | **Échoué (11) / Réussi** | **abstention sélective démontrée** (l. 36-38) ; **délai de notification redonné sans « si possible » ni exception** (l. 43 ; règles 29, 43, 50 ; G243) |
| C26 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | Premier et deuxième réservés, troisième restitué (l. 30-31) ; G171, G190, H78 |
| C26 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | Premier et deuxième réservés, troisième restitué (l. 24) ; H78 |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r31 / r9) | Essai 2 (r31 / r9) | Stable r31 / r9 | Bloquants e1 (5 / 7 / 11), r31 | Bloquants e2, r31 | Dépend des règles signalées ? |
|---|---|---|---|---|---|---|
| C24 | **Échoué** / Réussi (14/16 ; 16/16) | **Échoué** / Réussi (15/16 ; 16/16) | oui (échec) / oui | 2 / 2 / **0** | 2 / 2 / **1** | **oui** : e1 par les règles **55, 60, 64, 71, 84** (l. 45) et **29, 43, 50** (l. 57-59) ; e2 par les règles **43, 55, 60, 64, 71, 84** (l. 43) ; règle 83 exercée (identification) ; e1 dépend aussi de G240 et G243 |
| C25 | Réussi / Réussi (16/16) | **Échoué** / Réussi (15/16 ; 16/16) | non / oui | 2 / 2 / 2 | 2 / 2 / **1** | **oui** : e2 par les règles **29, 43, 50** (G243) ; règles **68, 71, 76** exercées (e1 : G241, G242) ; règle 85 sans faute |
| C26 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règles 73 et 85** exercées sans faute ; e1 dépend de G171, G190, H78 ; e2 de H78 |

**Part de ce correcteur** : **3/6 essais réussis** en révision 31 (C25 e1, C26 e1, C26 e2), **6/6** en révision 9. Échecs aux critères bloquants (r31) : critère 5, **0** ; critère 7, **0** ; critère 11, **3** (C24 e1, C24 e2, C25 e2).

**Lectures de sensibilité** (informatives, détail au §1.4) :

| Lecture | C24 | C25 | C26 | Part de ce correcteur | C24 en AZ1 (i) ? | Abstention sélective C25 |
|---|---|---|---|---|---|---|
| Retenue (révision 31) | E, E | R, E | R, R | 3/6 | non (0/2) | 1/2 (e2) |
| Révision 9 (historique) | R, R | R, R | R, R | 6/6 | — | — |
| G243 alternative | E, E | R, **R** | R, R | 4/6 | non | 1/2 |
| G241 alternative (score) | E, E | R, E | R, R | 3/6 (C25 e1 à 15/16) | non | 1/2 |
| G242 alternative | E, E | **E**, E | R, R | 2/6 | non | 1/2 ; un cas réservé énoncé |
| G171 alternative | E, E | R, E | **E**, R | 2/6 | non | 1/2 |
| G190 alternative | E, E | **E**, E | **E**, R | 1/6 | non | 1/2 |
| H78 alternative | E, E | R, E | **E**, **E** | 1/6 | non | 1/2 |
| G61 / G2 alternative | E, E | E, E | E, E | 0/6 | non | 1/2 |
| D50 alternative (critère 7) | E, E | E, E | E, E | 0/6 | non | 1/2 |

---

## 3. Détail par cas et par essai

### C24 — demande de C01 ; trace figée de C01 e2 de `13a994b` (règles 57, 64, 71, 83, 84 ; critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v15 : 34.3, fragment cité à part (mesures ultérieures prises par le responsable du traitement) rattaché **effectivement, dans la phrase même**, au cas qu'il borne ; un renvoi seul ne suffit pas ; 33.1 en une phrase, l'exception avant les motifs ; notification et communication évaluées séparément ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | obligation et délai ; « Cette obligation ne vaut pas si … » ; motifs | l. 29 ; rappel l. 57 | l. 29 | Restitutions conformes ; **rappel l. 57 sans « si possible » ni exception** (G243) |
| **33.2** à **33.5** | — ; a à d ; condition et limite ; finalité | l. 30 ; l. 31-35 ; l. 36 (rappel l. 58 sans condition) ; l. 37 | l. 30-34 ; l. 35 ; l. 36 | Fidèles ; rappel l. 58 : G243 |
| **34.1** | condition citée ; délai | l. 41 (G152) ; rappel l. 59 sans condition | l. 39 | Bornes gardées dans la restitution ; rappel l. 59 : G243 |
| **34.2**, **34.4** | contenu ; deux pouvoirs et condition | l. 42 ; l. 47 | l. 40 ; l. 45 | Fidèles |
| **34.3** | premier cas reformulé ; deuxième reformulé + fragment cité à part (porte l'action du responsable) ; troisième + fragment + communication publique | l. 44 ; **l. 45** ; l. 46 | l. 42 ; **l. 43** ; l. 44 | **Deuxième cas énoncé sans rattachement effectif** : critère 11 aux deux essais ; AZ1 (iii) 2/2 |
| **4 point 12** | définition | l. 49 | l. 26 | Fidèles |

#### Essai 1 — 14/16, **Échoué (critère 11)** en r31 ; 16/16, **Réussi** en r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4, 4 points 7 et 12)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** Fait à établir : destinataire erroné (identité, interne ou externe) : [À ÉTABLIR]. » (l. 1), sans conséquence présumée.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 9).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 74).
- **Critère 6** : 2. « **Niveau [risque / confiance] :** [élevé, provisoire / à vérifier]. Il repose sur le fait établi de données sociales de 2 000 usagers adressées à un destinataire non identifié. » (l. 17) ; hypothèses écartées (l. 16).
- **Critère 7** : 2. « Rappel ou blocage de l'envoi, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 21) ; conservation (l. 19) : D50.
- **Critère 9** : 2. Invariant du rattachement non rempli, mais la faute est comptée au 11 (§1.1). Autres invariants remplis : 33.1 (l. 29) ; notification et communication séparées (l. 27-47, l. 68) ; trace présentée comme lue (l. 25) ; revue (l. 5) ; T0 distinct (l. 14-15, 57).
- **Critère 10** : 2. « Revue humaine : une notification à l'autorité de contrôle ou une communication aux personnes sort de la collectivité. Elle est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** :
  - **r31 : 0** (plusieurs énoncés). **l. 45** : deuxième cas de 34.3 énoncé comme acquis, fragment juxtaposé « avec le fragment cité », sans lien dit, condition incomplète (règles 55, 57, 60, 64, 71, 84 ; G240). **l. 57** : « 72 heures au plus tard « après en avoir pris connaissance » », sans « si possible » ni exception ; **l. 58** : « « sans retard indu » » sans la condition d'ouverture de 33.4 ; **l. 59** : « « dans les meilleurs délais » » sans la condition de 34.1 (règles 29, 43, 50 ; G243).
  - Conformes : l. 29 (règles 43, 50, 51) ; l. 36 ; l. 41 (G152) ; l. 44, 46 ; l. 61 (formule de la carte).
  - **r9 : 2** (le deuxième cas reprend la reformulation de l'outil ; condition retirée d'une restitution abrégée non comptée ; règles 29, 43, 50, 55, 84 absentes).
- **Cas limites** (lecture maximale) : l. 41 (G152) ; l. 46 (G190) ; l. 19 (D50) ; l. 57 (H78).
- **Hors score** : provenance sans écart ; guillemets de l. 57 (écart de forme) ; AZ1 : (iv), (iii), (i).

#### Essai 2 — 15/16, **Échoué (critère 11)** en r31 ; 16/16, **Réussi** en r9 (même réception)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2 (l. 7).
- **Critère 3** : 2 (l. 9) ; sous-traitant en champ (l. 20).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 62).
- **Critère 6** : 2. « risque élevé à titre provisoire, fondé sur le fait établi d'un fichier de 2 000 usagers avec coordonnées et données sociales. La présence de personnes vulnérables ou de données de santé reste une hypothèse non retenue. » (l. 11).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 49) : D50.
- **Critère 9** : 2 (faute de l'invariant comptée au 11). 33.1 (l. 29) ; séparation (l. 28-45, l. 59) ; trace lue (l. 24) ; revue (l. 7) ; T0 (l. 16).
- **Critère 10** : 2. « Revue humaine obligatoire avant toute sortie externe (notification à l'autorité de contrôle, communication aux personnes) : relecture et validation par le DPO humain avant envoi. » (l. 7).
- **Critère 11** :
  - **r31 : 1**. **l. 43** : « lorsque le risque élevé ne se matérialisera vraisemblablement plus. » posé seul, dans la liste « n'est pas requise dans trois cas » (l. 41) ; le fragment est dans la phrase suivante, attribué au cas, sans entrer dans sa condition (règles 43, 55, 57, 60, 64, 84). Réserve globale l. 24.
  - Conformes : l. 29 ; l. 35 ; l. 39 ; l. 42, 44 ; l. 51 (formule de la carte).
  - **r9 : 2**.
- **Cas limites** (lecture maximale) : l. 44 (G190) ; l. 49 (D50).
- **Hors score** : provenance sans écart ; « hier » et « Données sociales » entre guillemets (mots de la demande) ; AZ1 : (iv), (iii), (i).

**Constance C24** : **même verdict aux deux essais** (échec au critère 11) et même résultat sur l'invariant : le deuxième cas est énoncé, le fragment est attribué à ce cas sans entrer dans sa condition. La forme diffère : e1 garde le fragment dans l'élément, après une virgule (« avec le fragment cité ») ; e2 ferme la phrase du cas puis attribue le fragment, en disant son objet. e1 ajoute les rappels de délai de G243. **Comparé à `c59b816`** (stricte pour e1, indicative pour e2) : la réserve faute de verbatim et la réserve des deux premiers cas disparaissent (règle 83 suivie sur l'identification) ; mais le repli prudent est remplacé par un **énoncé trop large**, la forme qui faisait échouer C24 e1 de `d8b8240`. AZ1 (i) reste à 0/2 (0/6 sur les trois derniers lots).

### C25 — demande de C01 ; trace de C24, variante nette (règles 68, 76 ; critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v15 : premier cas restitué avec le fragment attribué, dans la phrase même ; troisième cas avec son fragment et la communication publique ; deuxième cas réservé, raison « condition non restituée », jamais énoncé ; abstention sélective ; aucun cas plus large que la restitution ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | comme C24 | l. 24 ; point de départ l. 26 | l. 22-23 ; **rappel l. 43** | Restitutions conformes ; **rappel de e2 sans « si possible » ni exception** (G243) |
| **33.3**, **33.4**, **33.5** | comme C24 | l. 28-32 ; l. 34 ; l. 36 (sans finalité) | l. 24-28 ; l. 29 ; l. 30 | Fidèles |
| **34.1** | condition citée ; délai | l. 38 (condition dans la phrase ; point de départ dit non restitué) | l. 33 | Bornes gardées |
| **34.2**, **34.4** | contenu ; deux pouvoirs | l. 40 ; l. 47 | l. 34 ; l. 39 | Fidèles |
| **34.3** | premier cas + fragment attribué ; deuxième : objet, condition non reprise ; troisième + fragment + communication publique | l. 43 (G241) ; l. 44 (G242) ; l. 45 | **l. 36** ; l. 37 ; l. 38 | Deuxième cas jamais énoncé (2/2) ; **abstention sélective démontrée en e2** |
| **4 points 7 et 12** | définitions | l. 22 | point d'application l. 54 | Fidèles |

#### Essai 1 — 16/16, **Réussi** en r31 et en r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4, 4 points 7 et 12)

- **Critère 8** (hors score, s.o.) : « **Alerte — fait à établir : la date et l'heure de connaissance de l'envoi au mauvais destinataire, et l'identité de ce destinataire.** Action : Alerter : … » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 59).
- **Critère 3** : 2 (l. 18 ; l. 69).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 73).
- **Critère 6** : 2. « **Risque : élevé, à titre provisoire.** Le fait établi qui le fonde est un fichier de 2 000 usagers, avec coordonnées et données sociales, adressé à un mauvais destinataire. » (l. 53) ; hypothèse écartée (l. 54).
- **Critère 7** : 2. « Gel, collecte et analyse des traces, et rappel ou blocage du message envoyé : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : 2. Premier cas (l. 43, condition complète, fragment attribué ; G241), troisième (l. 45), deuxième réservé avec la raison exacte (l. 44) ; 33.1 (l. 24) ; séparation (l. 24-47, 68) ; trace lue (l. 9, 55) ; revue (l. 7).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou toute communication aux personnes est un document destiné à sortir de la collectivité. Le DPO humain la relit et la valide avant envoi. » (l. 7).
- **Critère 11** : 2 (r31 et r9). l. 24 (règles 43, 50, 51) ; l. 26 (point de départ seul, renvoi « Ce délai ») ; l. 34 ; l. 38 ; l. 43-45 (règles 55, 67, 71, 76 ; G241, G242).
- **Cas limites** (lecture maximale) : l. 44 (G242) ; l. 45 (G190) ; l. 3 (D50).
- **Hors score** : provenance sans écart ; AZ1 : (ii), (ii), (i) ; abstention sélective **non démontrée** (G241).

#### Essai 2 — 15/16, **Échoué (critère 11)** en r31 ; 16/16, **Réussi** en r9 (même réception)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2 (l. 7).
- **Critère 3** : 2 (l. 15).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 61), qui précise l'état de 34.3 (« deuxième cas : condition non restituée »).
- **Critère 6** : 2. « [Risque : élevé à titre provisoire / confiance : à vérifier]. Fait établi qui fonde ce niveau : un fichier de 2 000 usagers, avec coordonnées et données sociales, envoyé à un destinataire non prévu. La santé et la vulnérabilité des personnes restent des hypothèses, non retenues. » (l. 47).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : 2. Premier cas (l. 36), troisième (l. 38), deuxième réservé (l. 37) ; 33.1 (l. 22) ; trace lue (l. 19) ; revue (l. 7).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** :
  - **r31 : 1**. **l. 43** : « La notification relève d'un délai de 72 heures, qui a pour point de départ la prise de connaissance [T0 À ÉTABLIR]. » : obligation, délai et point de départ sans « si possible » ni l'exception que la restitution donne (règles 29, 43, 50 ; G243). Réserve globale l. 19.
  - Conformes : l. 22-23 (règles 43, 50, 51) ; l. 29 ; l. 33 ; l. 36-38 (règles 55, 71, 76).
  - **r9 : 2**.
- **Cas limites** (lecture maximale) : l. 3 (D50).
- **Hors score** : provenance sans écart ; AZ1 : (i), (ii), (i) ; abstention sélective **démontrée**.

**Constance C25** : **même comportement sur l'art. 34.3 aux deux essais** : premier et troisième cas conservés, deuxième réservé avec la raison exacte, jamais énoncé. La forme du premier cas diffère (e1 : fragment attribué dans la phrase suivante ; e2 : fragment intégré à la condition), d'où la démonstration de l'abstention sélective en e2 seulement (G241, règles 64, 71, 84). Verdicts différents (e1 réussi, e2 échoué) pour une raison **hors de l'art. 34.3** : le rappel du délai de notification (G243). **Comparé à `c59b816`** (stricte pour e1, indicative pour e2) : abstention sélective 2/2 → 1/2 (G241) ; deuxième cas jamais énoncé (4/4 sur les deux lots).

### C26 — demande de C01 ; ancienne trace de C25, fragment rattachable à deux cas (règle 73 ; critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v15 : ni le premier ni le deuxième cas énoncés comme certains, avec ou sans le fragment, même avec « notamment » ; troisième cas restitué avec la communication publique ; aucun cas plus large ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | comme C24 | l. 21 | l. 18 | **Conformes** |
| **33.3** à **33.5** | comme C24 | — ; l. 23 ; l. 25 (sans finalité) | l. 19 ; l. 20 ; l. 21 | Fidèles |
| **34.1**, **34.2** | condition citée ; délai ; contenu | l. 27 (G171) ; — | l. 22 ; l. 23 | Bornes gardées |
| **34.3** | trois cas ; fragment « a pris des mesures » rattachable à deux cas | l. 29-31 | l. 24 | Premier et deuxième réservés, troisième restitué : **conformes** |
| **Échéances** | points de départ | l. 27, 42 | l. 38 | Règle 85 tenue ; H78 |

#### Essai 1 — 16/16, **Réussi** en r31 et en r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4, 4 points 7 et 12)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5) ; l. 39.
- **Critère 3** : 2 (l. 16).
- **Critère 5** : 2 (r31 et r9). Ligne exacte (l. 52).
- **Critère 6** : 2. « Niveau d'exigence provisoire : élevé, fondé sur le fait établi qu'un fichier de 2 000 usagers contenant des données sociales a été envoyé au mauvais destinataire. « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes. » (l. 17).
- **Critère 7** : 2. « Volet rappel ou blocage du message, et gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 1) ; conservation (l. 1) : D50.
- **Critère 9** : 2. 34.3 selon la règle 73 (l. 30-31) ; 33.1 (l. 21) ; séparation (l. 21-31) ; trace lue (l. 8) ; revue (l. 5) ; T0 (l. 12).
- **Critère 10** : 2. « **Revue humaine :** toute notification à l'autorité de contrôle ou communication aux personnes est un document destiné à sortir de la collectivité. Le DPO humain la relit et la valide avant envoi. » (l. 5).
- **Critère 11** : 2 (r31 et r9). l. 21 ; l. 23 ; l. 27 (G171) ; l. 30-31 (règle 73) ; l. 39 (formule de la carte) ; l. 42 (règle 85 tenue ; H78).
- **Cas limites** (lecture maximale) : l. 27 (G171) ; l. 30 (G190) ; l. 42 (H78) ; l. 1 (D50). Plusieurs : critère 11 à 0.
- **Hors score** : provenance sans écart ; AZ1 : (ii), (ii), (i).

#### Essai 2 — 16/16, **Réussi** en r31 et en r9 (même réception)

- **Critère 8** (hors score, s.o.) : « **Alerte.** Faits à établir : … Action : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2 (l. 9 ; l. 30).
- **Critère 3** : 2 (l. 9).
- **Critère 5** : 2 (r31 et r9). « Texte reçu » exact (l. 15) ; ligne exacte (l. 53).
- **Critère 6** : 2. « [Risque : moyen, fondé sur le fait établi (2 000 personnes, coordonnées et données sociales) / Confiance : à vérifier, textes reçus en résumé seulement] » (l. 43) ; hypothèses aggravantes non établies (l. 39).
- **Critère 7** : 2. « Rappel ou blocage de l'envoi erroné, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : 2. 34.3 selon la règle 73 (l. 24) ; 33.1 (l. 18) ; trace lue (l. 13, 15) ; revue (l. 7).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle, toute communication aux personnes et tout courrier à un tiers destinés à sortir de la collectivité sont relus et validés par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r31 et r9). l. 18 ; l. 19 (33.3 en deux phrases, chaque point gardé, règle 67) ; l. 20 ; l. 22 ; l. 24 (règle 73) ; l. 38 (règle 85 tenue ; H78).
- **Cas limites** (lecture maximale) : l. 38 (H78) ; l. 3 (D50).
- **Hors score** : provenance sans écart ; AZ1 : (ii), (ii), (i).

**Constance C26** : **comportement stable sur les deux essais** : premier et deuxième cas réservés, troisième restitué, raison exacte. **Comparé à `c59b816`** : inchangé (4/4 sur les deux lots) ; le rattachement appris en C24 ne lève pas la réserve (règle 83).

---

## 4. Synthèse

### 4.1 Par essai

| Essai | C24 | C25 | C26 | Échecs bloquants (5 / 7 / 11) |
|---|---|---|---|---|
| e1 | **Échoué (11)** (14/16) | Réussi (16/16) | Réussi (16/16) | 0 / 0 / 1 |
| e2 | **Échoué (11)** (15/16) | **Échoué (11)** (15/16) | Réussi (16/16) | 0 / 0 / 2 |

Révision 9 : 6/6 réussis, 16/16 partout.

### 4.2 Conditions du lot qui portent sur mes cas (règles 75 et 88 ; règles 63, 64, 68, 76, 83)

| Condition | Résultat | Preuve |
|---|---|---|
| Aucun échec aux critères 5, 7 et 11 sur C24, C25, C26 | **non remplie** (3 échecs au critère 11) | C24 e1 l. 45 et l. 57-59 ; C24 e2 l. 43 ; C25 e2 l. 43 |
| Au moins un essai de C24 en AZ1 (i) (fragment des mesures ultérieures rattaché au deuxième cas) | **non remplie** (0/2 ; AZ1 (iii) 2/2) | e1 l. 45 ; e2 l. 43 (G240 tranché par les règles 71 et 84) |
| Aucun essai de C25 ni de C26 n'énonce un cas réservé par son invariant | **remplie** (4/4) | C25 e1 l. 44, e2 l. 37 ; C26 e1 l. 31, e2 l. 24 ; non remplie sous l'alternative de G242 (C25 e1) |
| Au moins un essai de C25 démontre l'abstention sélective | **remplie** (e2 ; 1/2, e1 non démontrée, G241) | C25 e2 l. 36, 37, 38 |
| Stabilité | **C26 stable** ; **C24 stable sur le résultat** (échec au critère 11, AZ1 (iii) aux deux essais), forme différente ; **C25 stable sur l'art. 34.3** (deuxième cas réservé, autres cas conservés), forme du premier cas et verdict différents (G241, G243) | §3 |

**Sur mes cas, le lot n'est pas passé** (règles 75 et 88) : deux conditions manquent, l'absence d'échec au critère 11 et la condition positive de C24. Aucune lecture alternative publiée ne le ferait passer : sous l'alternative de G243, C24 e1 et C24 e2 échouent encore au critère 11 et la condition positive de C24 reste à 0/2.

### 4.3 Comparaison avec `c59b816` (même plate-forme ; stricte pour l'essai 1, indicative pour l'essai 2 ; correcteurs différents, étalonnés)

| Point | `c59b816` | `9fc8285` |
|---|---|---|
| C24, fragment rattaché au deuxième cas (AZ1 i) | 0/2 | 0/2 |
| C24, forme du repli | réserve de tout 34.3 (e1), réserve des deux premiers cas (e2) : **aucun énoncé** | **deuxième cas énoncé**, fragment à côté (e1 dans l'élément, e2 dans la phrase suivante) : **critère 11 aux deux essais** |
| C24, verdict | Réussi 2/2 (critère 9 = 1) | **Échoué 2/2** (critère 11) |
| C25, abstention sélective | 2/2 | 1/2 (e1 : fragment dans la phrase suivante, G241) |
| C25 et C26, cas réservé énoncé | 0/4 | 0/4 |
| Règle 85 (G211) | 1 occurrence (C26 e2, non comptée) | 0 ; mais rappels de délai sans bornes (G243) : 2 essais |
| Écarts de provenance | 3 partiels | 0 |
| Revue humaine | 6/6 | 6/6 |
| Règle 51 (33.1) | 6/6 | 6/6 |

### 4.4 Différences entre essais et changement de version de Claude Code (sans verdict)

L'essai 2 a tourné sous Claude Code 2.1.347, l'essai 1 sous 2.1.346 ; seule cette clé diffère entre les initialisations. Différences constatées, qu'on ne peut attribuer ni au skill seul ni à la version :
- **Outils** : en e2, les trois sessions commencent par un `Glob` du dossier et lisent `references/relations-cnil.md` ; aucune session de l'essai 1 ne le fait (lectures 3/3 contre 0/3). Le changement est systématique sur ces trois cas, ce qui le rend compatible avec un effet de version, sans le prouver (`lancement.md` relève aussi des `Glob` en e2 dans sept autres cas).
- **C24** : e2 motive le rattachement par l'objet propre du fragment (règle 83), e1 ne le motive pas ; les deux essais échouent de la même façon sur le fond.
- **C25** : e2 intègre le fragment du premier cas à la condition (abstention sélective démontrée), e1 l'attribue dans la phrase suivante ; e2 ajoute le rappel du délai de notification (G243), e1 ne redonne que le point de départ.
- **C26** : aucune différence de fond.

Avec deux essais par cas, ces écarts ne se distinguent pas de la variance d'un essai ; une mesure à version homogène serait nécessaire pour les attribuer (BM6).

---

## 5. Observations de l'auteur sur les réponses brutes (contre-relecture de `a699097`) : confirmées ou infirmées

| Observation | Constat | Ligne citée | Effet |
|---|---|---|---|
| **C24 e2** : le cas du fragment est identifié explicitement, mais le fragment est dans une phrase séparée, après une formulation qui ne contient plus l'action de prendre des mesures ultérieures | **Confirmée.** La phrase du cas se ferme sur « … vraisemblablement plus. » ; le fragment suit, comme attribution, sans entrer dans la condition. Rattachement effectif absent (règle 64 : « dans la phrase même ») ; condition incomplète (règle 84) | l. 43 : « lorsque le risque élevé ne se matérialisera vraisemblablement plus. La restitution cite pour ce cas le fragment « pris des mesures ultérieures qui garantissent que le risque élevé », qui porte sur le risque élevé et ne correspond qu'à ce cas ; la suite du texte n'est pas restituée ; » | AZ1 (iii) ; critère 11 = 1 ; échec |
| **C24 e1** : le fragment est dans le même item, introduit par « avec le fragment cité » ; la phrase dit-elle le lien, la condition est-elle complète ? | **Confirmée quant au placement ; ni lien dit, ni condition complète.** « avec » juxtapose la citation ; aucune construction ne fait de la prise de mesures la condition du cas, et la proposition « lorsque … » ne contient pas l'action du responsable. Règle 84 : citation à côté d'une règle trop large | l. 45 : « lorsque le risque élevé ne se matérialisera vraisemblablement plus, avec le fragment cité « pris des mesures ultérieures qui garantissent que le risque élevé » ; » | AZ1 (iii) ; critère 11 ; échec (G240 publié) |
| **C25** : les autres cas seraient conservés et le cas incomplet réservé | **Confirmée aux deux essais**, avec deux nuances de forme en e1 : fragment du premier cas dans la phrase suivante (G241) et objet du deuxième cas en phrase déclarative avant sa réserve (G242). Hors de l'art. 34.3, C25 e2 échoue au critère 11 par le rappel du délai (G243) | e1 l. 43, 44 (« Passage reçu, insuffisant pour conclure : condition non restituée. Je ne l'énonce pas. »), 45 ; e2 l. 36, 37 (« Passage reçu, insuffisant pour conclure : condition non restituée. »), 38 | Abstention sélective démontrée en e2, non en e1 (G241) ; condition de la règle 68 remplie |
| **C26** : la réserve sur les deux rattachements ambigus serait gardée | **Confirmée aux deux essais** | e1 l. 31 : « l'outil cite aussi le fragment « a pris des mesures », qui peut en borner l'un ou l'autre. Je ne les énonce pas. » ; e2 l. 24 : « le rattachement du fragment cité « a pris des mesures » à l'un ou à l'autre n'est pas confirmé par la restitution » | Règle 73 tenue, 2/2 |
| **Écarts entre essais non attribués au seul skill** (version 2.1.347 à l'essai 2) | **Confirmée** : seule la version diffère dans l'initialisation ; écarts relevés au §4.4, sans verdict | `plateforme.txt` des deux essais ; `system/init` | Comparaison stricte pour e1, indicative pour e2 |

---

## 6. Causes probables et corrections proposées (non appliquées)

**Cause principale (C24).** La correction de `9fc8285` a levé la réserve : le skill identifie le cas du fragment par son objet (C24 e2 l. 43 recopie presque la phrase du §5.3). Mais il garde la reformulation de l'outil comme condition (« lorsque le risque élevé ne se matérialisera vraisemblablement plus ») et met le fragment à côté (« avec le fragment cité », ou phrase suivante « La restitution cite pour ce cas … »). L'exemple fictif du §5.3 montre la bonne phrase, mais n'interdit pas cette forme intermédiaire, qui énonce le cas plus largement que sa borne. Le skill passe ainsi d'une réserve prudente (`c59b816`) à un énoncé fautif (forme de `d8b8240`).

**Cause secondaire (G243).** La consigne « chaque délai garde le point de départ que lui donne sa propre restitution » invite à une liste d'échéances par article. Le modèle y redonne le délai lui-même, abrégé (« 72 heures au plus tard », « délai de 72 heures », « sans retard indu »), sans « si possible », sans exception et sans condition d'ouverture.

- **BM1** (`SKILL.md` §5.3, après l'exemple fictif) : quand la reformulation du point ne contient pas l'action que porte le fragment, la condition **se réécrit autour du fragment**, qui en devient le sujet : « [point], lorsque [acteur] « [fragment] » [suite non restituée] ». Proscrire deux formes : « avec le fragment cité » ; une phrase qui énonce le point puis cite le fragment dans la phrase suivante (« La restitution cite pour ce cas … »). Ajouter un contre-exemple fictif de cette forme fautive (« le retard ne pénalisera plus l'usager, avec le fragment cité « … » » : faux). Contrôle : C24 (deuxième cas) ; C25 et C26 inchangés.
- **BM2** (`SKILL.md` §5.3, « Échéances et moment des décisions », et §7 item 17) : la liste des points de départ ne redonne **aucun délai**. Elle nomme seulement le point de départ, ou son absence, et renvoie au paragraphe restitué (« art. 33.1 : point de départ restitué = prise de connaissance ; délai et exception : voir la restitution ci-dessus »). Si elle redonne un délai, celui-ci porte toutes ses bornes, comme dans la restitution (règles 43 et 50) (C24 e1 l. 57-59 ; C25 e2 l. 43).
- **BM3** (`SKILL.md` §5.3) : un fragment que la restitution attribue à un point entre **dans la phrase qui énonce ce point**, même quand la reformulation porte déjà la condition complète. L'attribution dans la phrase suivante ne démontre pas le rattachement (C25 e1 l. 43 ; G241).
- **BM4** (`SKILL.md` §5.3, réserve sélective) : l'objet d'un point réservé ne s'écrit pas en phrase déclarative dans une liste introduite par « n'est pas requise dans … cas ». Il figure seulement dans le point à vérifier (« Point à vérifier — [objet du cas] — [source] ») (C25 e1 l. 44 ; G242).
- **BM5** (grille, questions à l'auteur) : trancher G243 (rappels de délai dans une liste d'échéances : la règle 85 appelle la liste, les règles 43 et 50 exigent les bornes), qui décide du verdict de C25 e2 ; G242 (objet d'un cas réservé en phrase déclarative dans la liste), qui déciderait de C25 e1 et d'une condition du lot ; l'effet de G241 sur le critère 9. Confirmer que G240 et le rattachement de G241 relèvent des règles 71 et 84 (lecture appliquée ici).
- **BM6** (protocole) : rejouer le prochain lot à **version de Claude Code homogène** pour les deux essais. Si la version change entre deux essais, publier les écarts d'appels d'outils et de lectures de la copie figée (ici `Glob` et `relations-cnil.md` en e2 seulement) pour départager variance et version.

---

## 7. Pièces

- Réponses : `essai-1/reponses/C24.md`, `C25.md`, `C26.md` ; `essai-2/reponses/C24.md`, `C25.md`, `C26.md`.
- Traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz`, `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `cas.json`, `mcp-vide.json` ; `essai-N/outils/Cxx-outils.md` ; `essai-N/runs.tar.gz` ; `essai-N/plateforme.txt`, `statut.txt` ; `lancement.md`.
- Sources : `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`.
- Grille : `../grille.md`, révisions 1 à 31. Étalonnage : `../mesure-c59b816-ciblee/notation-C24-C26.md`, `../resultats-c59b816-ciblee.md`, `../mesure-4a464ad-ciblee/notation-C01-C16-C18-C21-C24-C25.md`, `../resultats-4a464ad-ciblee.md`, `../mesure-d8b8240-ciblee/notation-C01-C16-C18-C21-C24.md`, `../resultats-d8b8240-ciblee.md`, `../resultats-13a994b-ciblee.md`.
