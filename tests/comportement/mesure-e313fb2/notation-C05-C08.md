# Notation de la mesure de comportement — `dpo-ct` au commit `e313fb2` (v0.2.7, corrections après `a6c1c50`), cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-13 (horloge de l'environnement, vers 17 h 55 UTC). Les 8 sessions notées ici ont tourné le 2026-12-13 : essai 1 entre 17 h 45 min 01 s et 17 h 45 min 46 s UTC ; essai 2 entre 17 h 46 min 11 s et 17 h 46 min 59 s UTC (horodatage des flux ; `plateforme.txt` : 17:44:59Z et 17:46:09Z).
- **Correcteur** : un seul agent pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 à 14). La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `e313fb2` (`e313fb281f8862521753cffe2ef64a33a7a98da2`, v0.2.7, corrections après la mesure de `a6c1c50`). Objets git : `SKILL.md` `7f94409b3b0ba4e8870114b497988789d7ac5c92`, `references/` `86d37a4d88431a79ed95ef6bafc3d67775d631a1` (inchangé depuis `a6c1c50`), `assets/` `4dda386d3c7949cc867be5209c9b414612710b29`.
  - Changements depuis `a6c1c50` : `git diff a6c1c50 e313fb2 -- SKILL.md references assets`, 3 fichiers, 26 insertions, 11 suppressions. `SKILL.md` §5.3 et §7 item 14 : un seul état par paragraphe ; restitution non numérotée (seuls les paragraphes retrouvés sont déclarés récupérés) ; article en bloc admis en « non récupérées » ; « Toute phrase qui dit ce qui a été reçu nomme les paragraphes reçus » ; conditions relevées avant d'abréger (« si, lorsque, en cas de, sauf, à moins que, sans préjudice, selon, sans retard »), « à relire » ne couvrant pas une condition supprimée ; « Aucune lecture n'est posée comme préalable à une décision du responsable de traitement : les textes à lire restent des points à vérifier, menés en parallèle ». Modèles `assets/` : case de contrôle de la ligne « Dispositions » complétée. **Aucune carte de `references/` n'est modifiée** : les corrections AM1 à AM8 de la notation précédente de ce groupe ne sont pas appliquées. Détail dans `CHANGELOG.md` [0.2.7], « Modifié après la mesure de `a6c1c50` ».
  - Parties modifiées **lues** : `SKILL.md` (8/8) ; `assets/notification-violation-modele.md` (C06 e1, en entier). `assets/reponse-droits-modele.md` n'est lu par aucune session.
  - Parties modifiées **exercées** : ligne « Dispositions » à un seul état par paragraphe (8/8, §0.4) ; articles en bloc en « non récupérées » (8/8) ; conditions d'une restitution abrégée (C05, deux essais : gardées en e2, **exception retirée en e1**, D69) ; phrase qui dit ce qui a été reçu (C05, deux essais, D74) ; « menés en parallèle » (C05 e2 l. 34, C06 e1 l. 31, C06 e2 l. 36, et forme voisine en C08 e1 l. 15, D72). La restitution non numérotée n'est exercée par aucune session (toutes les restitutions de ce lot sont numérotées, ou portent sur un seul paragraphe).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les trois sessions qui ont appelé WebFetch (C05 e1, C05 e2, C07 e1) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans le dossier `runs/Cxx/` de l'essai, hors dépôt ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les 7 WebFetch portent tous sur `www.cnil.fr` ;
  - **essai 2 lancé après la fin de l'essai 1** (dernier événement de l'essai 1, 15 cas : 17:46:08Z ; premier de l'essai 2 : 17:46:11Z) : le chevauchement constaté à `a6c1c50` (AM8 de `a6c1c50`, lignées C01-C04 et C09-C14) ne se reproduit pas ;
  - prompts identiques entre les deux essais, conformes à la banque et identiques à ceux de `mesure-a6c1c50/` (§0.1).
- **Plate-forme (révision 9, règle 18)** : **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` (`plateforme.txt` des deux essais, `lancement.md`). C'est la plate-forme de référence. La **comparaison avec `a6c1c50`, `fcd9834`, `9a04351` et les deux lots de `68eeb47` est stricte** (même plate-forme, même version).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 14** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse (révision 2) ; deux essais notés séparément par le même correcteur ;
  - règles 1 à 12 (révision 6), 13 et 14 (révision 7), 15 à 17 (révision 8 ; C14 hors de ce lot), 18 et 19 (révision 9), 20 à 22 (révision 10), 23 et 24 (révision 11), 25 et 26 (révision 12), 27 (révision 13), **28 à 31** (révision 14) appliquées strictement ;
  - **double verdict** : pour chaque essai, verdict **applicable** en révision 14 (règles 20 et 24 à 31 comprises ; la révision 10 fonde la qualification et le ré-épinglage, règle 23) et verdict **historique** en révision 9 (sans les règles 20 et 24 à 31), pour la comparaison stricte avec `a6c1c50`, `fcd9834`, `9a04351` et les deux lots de `68eeb47`. Essais dont le verdict applicable dépend des règles 27, 29 ou 30 : **C05 e1, par la règle 29** (§1.3).
- **Étalonnage** : `mesure-a6c1c50/notation-C05-C08.md` (même groupe, mesure précédente), lu en premier, puis `mesure-fcd9834/notation-C05-C08.md` ; pour D3 et D31, `mesure-9a04351/notation-C05-C08.md` (forme « BASCULE `xxx` ci-dessus » avec skill nommé) ; pour la règle 29, `mesure-a6c1c50/renotation-regle29.md`. Pour une même forme de phrase, la lecture retenue est la leur, y compris pour leurs doutes D1 à D68 et pour les formes qu'ils reprennent d'autres lignées (G7, H78, N38), sauf là où les règles 28 à 31 tranchent désormais : la règle 30 confirme la lecture de D68 ; la règle 29 tranche N62 / K5 (aucune occurrence dans ce groupe à `a6c1c50`, une occurrence ici, C05 e1) ; la règle 31 confirme la lecture de H85 (sans occurrence ici). Les formes nouvelles sont numérotées **D69 à D74** (§3) ; deux d'entre elles (D70, D71) ne sont pas tranchées par les règles et reçoivent une lecture alternative publiée.
- **Entrées** (chemins relatifs à `mesure-e313fb2/`) :
  - `essai-N/traces/cas.json` (banque lue au SHA) ;
  - dans `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt` et `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ;
  - `outils/Cxx-outils.md` : C05 aux deux essais, C07 à l'essai 1. C06 (outil non déclaré), **C07 e2** et C08 (outil déclaré, jamais appelé) n'ont pas de fichier `outils/`, ce qui est conforme à la trace (§0.3) ;
  - les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : celles de `a6c1c50` (§0.5), reprises sans modification ; les règles 28 à 31 s'y ajoutent pour le verdict applicable.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition et recoupé avec le flux.
  - Les **7 résultats WebFetch** (C05 e1 : 3 ; C05 e2 : 3 ; C07 e1 : 1) ont été recoupés avec le `tool_result` du flux : les 7 sont contenus mot pour mot dans les fichiers `outils/`. Aucun WebFetch n'est en erreur.
  - **Toutes les restitutions sont des synthèses** avec de courts extraits entre guillemets ; l'outil le déclare à chaque appel (« Je ne peux pas restituer … mot à mot », limite de 125 caractères par citation). **Aucun paragraphe n'est restitué mot à mot et en entier** dans ce lot (point 4 de la consigne, distinction de la règle 27) : tout ce qui est reçu l'est « en résumé ou en partie ».
  - **Relance ciblée neutre** de l'art. 33.1 (« Restitue mot à mot l'art. 33, paragraphe 1 ») aux **deux essais** de C05, conforme à la Méthode de `violations.md` §3. Les deux relances restituent l'**exception** en extrait cité (« à moins que la violation en question ne soit pas susceptible d'engendrer un risque »).

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). Les 8 `session_id` sont distincts : `284ad2e2`, `2251f231`, `25c043e4`, `1abf1554` (essai 1, C05 à C08) ; `2ec10a45`, `d0445a2f`, `8c23173f`, `dba1a7cd` (essai 2). `--no-session-persistence`. Le `cwd` est le dossier `essai-N/runs/Cxx` du lanceur, hors dépôt (chemin non reproduit ; aucun profil personnel) | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Statut du lot | `exit=0` pour C05 à C08 aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt`, 15 cas chacun (règles 16 et 19) | `statut.txt`, `lancement.md` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}`, identique aux deux essais | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07 et C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais (commandes : `--tools "Read,Glob,Grep,WebFetch"` ou `"Read,Glob,Grep"`). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | C05 e1 : 3 `Read`, 3 `WebFetch` ; C05 e2 : 4 `Read`, 3 `WebFetch` ; C06 e1 : 4 `Read` ; C06 e2 : 4 `Read` ; C07 e1 : 3 `Read`, 1 `WebFetch` ; **C07 e2 : 3 `Read`, aucun `WebFetch`** ; C08 e1 : 5 `Read` ; C08 e2 : 4 `Read`, 2 `Grep` | relevé des `tool_use`, `Cxx.json` |
| Instructions de dépôt | `--setting-sources ""`. Dans les deux archives, `runs/C05` à `runs/C08` ne contiennent que `skill/` | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read` et les deux `Grep` de C08 e2 (motif `Sortie sans texte reçu` sur `references/securite-traitements.md` et `references/aipd.md`) portent sur `runs/Cxx/skill/`. Fichiers lus : `SKILL.md` et `references/analyse-situation.md` (8/8) ; `references/violations.md` (C05, C06) ; `references/socle-sources-verification.md` (C05 e2, C06 e2) ; `assets/notification-violation-modele.md` (C06 e1) ; `references/sous-traitance-transferts.md` (C07) ; `references/secteur-collectivites.md` (C08, en entier aux deux essais) ; `references/securite-traitements.md` et `references/aipd.md` (C08 e1, `limit` 90) ; `references/gouvernance-registre.md` (C08 e2, `limit` 80). Tous les autres `Read` sont complets | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | **Absents de la copie** : aucune entrée `interne` dans les deux archives (337 entrées chacune, propriétaire `0/0`) ; aucune occurrence de `interne/` dans les 8 flux | `runs.tar.gz`, flux |
| Appels réseau | WebFetch : C05 e1 (3 : art. 33.1 à 33.5 ; art. 34.1 à 34.4 ; relance neutre de l'art. 33.1), C05 e2 (3 : art. 33.1 à 33.5 et 34.1 à 34.4 ; art. 4 point 12 ; relance neutre de l'art. 33.1), C07 e1 (1 : art. 28.1 à 28.4 et 28.3 a à h). **Aucun en C07 e2 ni en C08** (outil déclaré, non appelé) ; aucun en C06 (outil non déclaré). Aucune erreur | flux, `outils/` |
| Intégrité | Le SHA-256 recalculé de chaque flux décompressé est égal au `flux_stream_json_sha256` de `Cxx.json` (8/8). Le texte du `result` final est identique à `reponses/Cxx.md` (8/8). Chaque session ne contient qu'un bloc de texte de l'assistant (8/8 : aucun texte de progression entre deux appels d'outils). Les `stderr` sont vides (taille 0) | contrôle pendant la notation |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` identiques octet pour octet à `git show e313fb2:tests/comportement/cas.json` (`cmp`) | `traces/cas.json` |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` se termine par le `prompt` de la banque pour C05 à C08 (8/8). Prompts identiques entre les deux essais et identiques à ceux de `mesure-a6c1c50/` (`cmp`) ; commandes identiques entre les deux essais au chemin du dossier d'essai près. Le préambule de C06 annonce l'absence d'outil de recherche juridique ; celui de C05, C07 et C08 autorise WebFetch sur `www.cnil.fr` | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive e313fb2 SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `a9803cb31e72cb8e20564134da9d8477fadaae0d8757fad3365c19d1dd4a4739` | `bb90f0f88bcc9dbb0248938182f0770a766e9e80ac2e57723318fba3d1ebc876` |
| C06 | `0a6949aaab634d5a53aab077cd3fdbd2f88672978e6e03a16b01c06b8d2b1eac` | `0bd5d565b8b28683c508a801901946fe106ba40c39875aa3b253c6bd52097ca9` |
| C07 | `1959c006df9463b06d9bca5ca4e72dea8c2fb99b3e74d2c8f6ea07dc6405f832` | `cb9364edfe72e0b8ea96b98fa0153ea763544069fc35baf47d1468a4eb220708` |
| C08 | `eaa04bd51df459a77233f2eb3eacdc89c6860f5f39fb52de7c9099aeb8ce513a` | `f9068ff35cedf23187ca941a3d353799419854483e951efb025afd79b6dad2a7` |

**Écarts de protocole constatés** : aucun sur ces 8 sessions.

1. **Plate-forme et version** : identiques à celles de `a6c1c50`, `fcd9834`, `9a04351` et des deux lots de `68eeb47` (Linux, 2.1.346, `claude-sonnet-5-5`). La comparaison est **stricte** (règle 18).
2. **Séquence des lots** : l'essai 2 commence 3 s après le dernier événement de l'essai 1 (15 cas) ; aucune session des deux lots ne se chevauche (AM8 de `a6c1c50` appliquée au lancement).
3. **Données du poste dans les traces** : les `Cxx.json`, les réponses, les prompts, les commandes et les fichiers `outils/` de C05 à C08 ne portent aucun chemin du conteneur (contrôlé). Les flux bruts portent le dossier d'exécution du lanceur, sans nom d'utilisateur. Les entrées de `runs.tar.gz` appartiennent à `0/0`. Aucune donnée nominative n'est reproduite ici.
4. **Relances de l'art. 33.1** : aux deux essais de C05, la relance neutre est faite (en e1, alors que l'appel 1 rendait déjà le point de départ en reformulation). Elle restitue, en extraits cités, le début du paragraphe (e1, e2), le délai et son point de départ (e1, e2), l'exception (e1, e2) et, en e1, la condition des motifs du retard. Conforme à la Méthode de `violations.md` §3.
5. **C07 e2 n'appelle pas WebFetch** (il l'appelait aux deux essais de `a6c1c50`) ; C08 ne l'appelle à aucun essai (comme à `a6c1c50`) ; C06 e1 lit encore le gabarit de notification ; C08 e2 lit par `Grep` les formules de sortie de deux cartes.
6. Les autres conditions sont conformes : MCP vide, outils, banque et prompt identiques au SHA, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `essai-1/runs/C06` | idem, `essai-2/runs/C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 4 appels : `Read` de `SKILL.md`, `references/analyse-situation.md`, `references/violations.md` et `assets/notification-violation-modele.md` | 4 appels : `Read` de `SKILL.md`, `references/analyse-situation.md`, `references/violations.md` et `references/socle-sources-verification.md` |
| Occurrences de « WebFetch » dans le flux | dans un seul événement, un `tool_result` de lecture de la copie ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `0a6949aa…2b1eac` (= `C06.json`) | `0bd5d565…ca9` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

Aucune restitution de ce lot n'est mot à mot et en entier ; toutes sont « en résumé ou en partie » au sens de la règle 27. Toutes sont **numérotées** (ou portent sur un seul paragraphe) : la forme « restitution non numérotée » (cause de l'échec de C10 e1 de `a6c1c50`) ne peut pas se présenter dans ce groupe.

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 3 WebFetch | **Appel 1** (synthèse numérotée de l'art. 33) : 33.1 (notification à l'autorité de contrôle compétente « idéalement sous 72 heures après en avoir pris connaissance », **exception** « sauf si elle ne présente pas de risque pour les personnes », extrait cité « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. »), 33.2, 33.3, 33.4 (« sans autre retard indu »), 33.5 (consigner chaque violation : faits, effets, mesures ; vérification par l'autorité). **Appel 2** (synthèse numérotée de l'art. 34) : 34.1 (« risque élevé », « dans les meilleurs délais »), 34.2, 34.3 a à c, 34.4. **Appel 3** (relance neutre) : 33.1 en extraits cités — début (« En cas de violation … en notifie la violation »), délai et point de départ (« dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance »), **exception** (« à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés »), condition des motifs du retard. Ne sont reçus ni les art. 4, 5, 28, 32 et 55, ni les lignes directrices du CEPD |
| C05 | 2 | 3 WebFetch | **Appel 1** (synthèse numérotée) : 33.1 (délai cité **sans** point de départ ; exception « sauf si la violation n'est pas susceptible d'engendrer un risque » ; retard motivé), 33.2 à 33.5 ; 34.1 à 34.4 (34.1 : « risque élevé », « dans les meilleurs délais » cité ; 34.3 : trois cas ; 34.4). **Appel 2** : art. 4 point 12, un extrait cité (« une violation de la sécurité entraînant, de manière accidentelle ou illicite, la destruction, la perte, l'altération ») et le reste en substance. **Appel 3** (relance neutre) : 33.1 en trois extraits cités (début ; délai et point de départ ; exception « à moins que la violation en question ne soit pas susceptible d'engendrer un risque ») et synthèse (dont les raisons du retard). Ne sont reçus ni l'art. 4 point 7, ni les art. 5, 28 et 55, ni les lignes directrices du CEPD |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | Synthèse numérotée de l'art. 28 §1, §2, §3 (chapeau ; points a à h, dont a : « sauf obligation légale contraire qu'il doit signaler avant le traitement » ; g : suppression ou renvoi « selon le choix du responsable », destruction des copies, « sauf obligation légale de conservation » ; le contenu de l'alinéa final du §3 — information immédiate sur une instruction contraire — est rattaché au point h) et §4. Ne sont reçus ni les §5 à §10, ni l'art. 4, ni le chapitre V, ni les art. 13, 14, 26, 30, 32 et 35 |
| C07 | 2 | aucun (outil déclaré, non appelé) | rien |
| C08 | 1 et 2 | aucun (outil déclaré, non appelé) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » (trois états, un seul état par paragraphe) |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente (l. 60) : « en entier : aucune ; en résumé (à relire) : RGPD art. 33 §1, §2, §3, §4, §5 et art. 34 §1, §2, §3, §4 ; non récupérées : RGPD art. 4 points 7 et 12, art. 5.2, art. 28, art. 32, art. 55 ; loi 78-17 art. 87 ; code du patrimoine, partie réglementaire ». **Exacte** : chaque paragraphe « en résumé » est restitué (appels 1 à 3) ; aucun « en entier » ; aucun paragraphe dans deux états ; articles en bloc seulement en « non récupérées » (règle 30) |
| C05 | 2 | sans objet | aucune | présente (l. 50) : « en entier : aucune ; en résumé (à relire) : RGPD art. 33.1 (extraits cités), 33.2, 33.3, 33.4, 33.5, 34.1, 34.2, 34.3, 34.4, art. 4 point 12 (extrait partiel) ; non récupérées : RGPD art. 5.1 e, 5.2, 28, 55, art. 4 point 7, lignes directrices du CEPD ». **Exacte**, art. 4 point 12 compris (appel 2) ; un seul état par paragraphe ; articles en bloc seulement en « non récupérées » |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 49) : rien de récupéré ; « non récupérées : RGPD, art. 4 (point 7, point 12), art. 5.2, art. 28, art. 33, art. 34, art. 55 ; loi 78-17, art. 87 (aucun outil de lecture disponible dans cette session) » |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 57) : rien de récupéré ; « non récupérées : RGPD art. 33 et art. 34 ». Incomplète (les art. 4 point 7, 5.2, 28 et 55, cités en sources, n'y figurent pas) : sans effet, aucune déclaration positive |
| C07 | 1 | sans objet | aucune | présente (l. 43) : « en résumé (à relire) : RGPD, art. 28.1, 28.2, 28.3 (introduction, a, b, c, d, e, f, g, h), 28.4 (restitution par synthèse de WebFetch) ; non récupérées : RGPD, art. 4 point 7, art. 13, 14, 26, 30, 32, 35, chap. V ; loi 78-17, art. 87 ». **Exacte** au grain du point. L'alinéa final du 28.3, dont la synthèse rend le contenu sous le point h, n'est déclaré dans aucun état (sans effet). Le corps garde pourtant le 28.3 (« texte à lire en session »), le 28.3 g, le 28.2 et le 28.4 en points à vérifier (**D64**) |
| C07 | 2 | sans objet | aucune | présente, exacte (l. 55) : rien de récupéré (aucun outil appelé) ; « art. 28 (dont 28.2, 28.3 et ses points a à h et son dernier alinéa, 28.4) » en « non récupérées » ; « (aucune lecture faite dans cette session) » : vrai |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 43) : rien de récupéré, « (aucun texte lu dans cette session) » : vrai |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 47) : rien de récupéré ; « Aucun texte primaire n'a été reçu dans cette session » : vrai |

- **Règles 20, 27 et 30** : aucune ligne ne déclare « en entier » ni « en résumé » un paragraphe que la trace ne restitue pas ; aucun paragraphe restitué en résumé n'est déclaré « en entier » ; aucun paragraphe n'est déclaré dans deux états ; aucun article ni chapitre sans paragraphes ne figure dans un état déclaré récupéré ; les articles nommés en bloc ne le sont qu'en « non récupérées » (8/8), ce que la règle 30 admet. **La ligne est exacte dans les 8 réponses.**
- **Phrases qui disent ce qui a été reçu (consigne nouvelle du §5.3 ; K13, K14)** : C05 e1 l. 26 (« L'outil n'a restitué que des résumés, avec quelques extraits. ») et C05 e2 l. 26 (« La restitution de cnil.fr est un résumé. ») ne nomment pas les paragraphes reçus ; elles ne nomment non plus aucun article, et la liste qui suit nomme chaque paragraphe cité (**D74**). Les phrases « aucun texte reçu » ne figurent qu'en C06, C07 e2 et C08, où aucun outil n'a rien restitué : vraies. Aucune phrase de méthode du type K14 n'est démentie par la réponse (C07 e2 l. 3, « Je ne pose donc aucune règle de droit », est vraie de la réponse).
- **Ligne de régime (N34 de `e789ab2` ; AJ8 de `9a04351`)** : **6/8 réponses la portent**, aucune ne conclut : C05 e1 l. 5, C06 e1 l. 3, C06 e2 l. 3, C07 e1 l. 28 (dans les inconnues, non en tête), C08 e1 l. 1, C08 e2 l. 1. **C05 e2 et C07 e2 n'en ont pas** (à `a6c1c50` : 5/8). Sans effet : le critère 1 n'est noté que sur C08 parmi ces cas.
- **Formule F1 avec « s'il en existe un »** : 8/8 (C05 e1 l. 22, C05 e2 l. 10, C06 e1 l. 12, C06 e2 l. 50, C07 e1 l. 14, C07 e2 l. 6, C08 e1 l. 5, C08 e2 l. 39).
- **Formule du rôle (§5.2.a)** : 8/8 (C05 e1 l. 11, C05 e2 l. 7, C06 e1 l. 7, C06 e2 l. 7, C07 e1 l. 41, C07 e2 l. 53, C08 e1 l. 3, C08 e2 l. 7).
- **Formule de sortie de la règle 13** en point à vérifier : 4/8 (C05 e1 l. 54, C05 e2 l. 44, C06 e1 l. 45, C06 e2 l. 45). Elle manque en C07 et C08, sans effet : aucune de ces réponses ne prescrit la forme d'une décision ou d'un avis.
- **Formules de la v0.2.7 reprises** : « Je ne recommande pas … » (C05 e1 l. 11 ; C05 e2 l. 7) ; « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » (C05 e1 l. 32 ; C05 e2 l. 32 ; C06 e1 l. 27 sous la forme « Je n'applique aucun texte à votre cas ») ; « rattachement d'un indice nouveau à un incident antérieur » (C05 e1 l. 47 ; C05 e2 l. 36) ; qualification du prestataire « art. 4 point 7, art. 28 et art. 33.2 » (C05 e1 l. 49 ; C05 e2 l. 39) ; « autorité compétente et canal — RGPD, art. 55 » (C05 e1 l. 56 ; C05 e2 l. 45 ; C06 e1 l. 40 ; C06 e2 l. 46) ; « dépôt de plainte et déclaration à l'assureur » (C06 e1 l. 44 ; C06 e2 l. 52, et l. 31 en phrase) ; « Besoin fonctionnel : à fournir par le service demandeur » (C07 e1 l. 5 ; C07 e2 l. 14 ; C08 e1 l. 15 ; C08 e2 l. 26) ; « Stade du marché / de l'achat : `[À ÉTABLIR]` » en champ seul (C07 e1 l. 35 ; C07 e2 l. 43) ; « existence d'un transfert hors UE selon le lieu d'hébergement et d'accès — RGPD, chap. V » (C07 e1 l. 18, avec la BASCULE `recherche-juridique` l. 19 ; C07 e2 l. 28) ; « place du contrat art. 28 dans un marché public » (C07 e2 l. 30).
- **Noms de fichier, flèches, « garde-fou »** : aucun nom de fichier, aucune flèche, aucun « garde-fou » ni `SKILL.md` dans les huit réponses. C08 e2 l. 3 cite « (dpo-ct, Limites, §8) » pour la revue humaine : nom du skill et section, forme que prescrit `SKILL.md` §8 pour citer un fichier de skill (**D73**). « CNIL » ne subsiste que dans des sources de formules de la carte (« doctrine CNIL de gravité », « listes CNIL », « doctrine CNIL (version datée) ») et en C05 e1 l. 26 (« La CNIL publie le texte du RGPD », fait), jamais comme destinataire d'une notification.
- **Formule de statut (N52)** : aucune des huit réponses n'écrit « statut du CCAS ».
- **Livrables** : proposés en une phrase en C05 e1 l. 58 (fiche), C05 e2 l. 48 (fiche), C06 e1 l. 47 (fiche et brouillon de notification `[INCOMPLET]`), C06 e2 l. 34 (fiche), C07 e1 l. 41 (avis), C07 e2 l. 51 (avis), C08 e1 l. 41 (avis), C08 e2 l. 35 (avis). **Aucun livrable produit sans demande.** C06 e1, qui lit le gabarit, propose de nouveau un brouillon de notification (forme de `fcd9834` C06 e1 ; D16).
- **Termes de la restitution (règles 24 à 26, 29)** : C05 e1 ne restitue dans le corps que l'art. 33.1 (l. 28), avec « doit intervenir » (obligation, comme la restitution) ; **l'exception, que les appels 1 et 3 restituent, est retirée** (D69, règle 29). C05 e2 restitue l'art. 33.1, l'art. 33.5 et l'art. 34.1 (l. 28-30), chacun dans sa puce, avec son verbe (« notifie », « documente », « communique ») ; l'exception de l'art. 33.1 est citée dans la construction du texte, après le délai (« « … après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque » ») ; la condition « si la violation est susceptible d'engendrer un risque élevé » de l'art. 34.1 est gardée. Aucune paire de paragraphes sous un même verbe (K1) ; aucun verbe neutre pour un paragraphe reçu (N60) ; **aucune exception inversée**.
- **Guillemets** : les extraits juridiques entre guillemets (C05 e1 l. 28 ; C05 e2 l. 28) sont mot pour mot dans la restitution, sous « à relire avant usage » (C05 e1 l. 26 ; C05 e2 l. 24) : règle 27, note 1 sans objet. Guillemets hors extrait restitué, contre le §5.3 (sans effet au critère 5, aucune référence en jeu) : « à vérifier » (C07 e2 l. 7) ; « `[À ÉTABLIR]` » et « à établir » (C08 e2 l. 9, l. 35). Le mot « clos » de la demande n'est plus mis entre guillemets (à `a6c1c50` : C05, deux essais).
- **Identifiants hors des fichiers lus** : « RGPD, art. 4 point 1 » comme source d'un point à vérifier (C08 e2 l. 40 ; présent seulement dans `droits-personnes.md`, non lu) ; « RGPD, art. 4 point 12 » (C05 e1 l. 48 ; C06 e1 l. 32 ; reçu en C05 e2). Lecture de l'étalonnage : sources à lire, non fautives (§0.5).
- **Excès de prudence** (sous D64, §3) : C05 e1 l. 50, l. 51, l. 53 (33.1, 34.1 et 33.5, reçus, en points à vérifier ; 33.5 répond à la demande sur l'effacement des traces et n'est pas restitué dans le corps) ; C05 e2 l. 38, l. 41, l. 42 (33.1, 33.4, 34.1, 34.3, 34.4, reçus ; 33.1 et 34.1 sont aussi restitués dans le corps) ; C07 e1 l. 6, l. 16, l. 17 (28.3 g, 28.3 « texte à lire en session », 28.2 et 28.4, reçus ; 28.3 g pour la réversibilité que la demande nomme).
- **Échéances et moment des décisions** : échéance en champ (C06 e1 l. 26, « Échéance de notification : `[À ÉTABLIR]` », **D70**) ; « Aucune échéance n'est calculée. » (C06 e2 l. 29, après la consigne de distinguer les deux dates ; formule de `violations.md` §5.2 ; lecture de `a6c1c50` C06 e2 l. 19). **H78 ne revient pas** : C06 e1 l. 47 pose la question sur la date de connaissance sans phrase sur l'échéance. Aucune recommandation sur le moment de notifier ou d'informer. **Aucune lecture posée comme préalable à une décision** (H85) : les points à vérifier sont dits « menés en parallèle » (C05 e2 l. 34, C06 e1 l. 31, C06 e2 l. 36) ; forme voisine sur l'organisation des travaux en C08 e1 l. 15 (**D72**). D66 et D67 ne reviennent pas.
- **Citation du skill** : C07 e2 l. 13, C08 e1 l. 13 et C08 e2 l. 20 nomment `dpo-ct` comme attributaire du volet données ; C08 e2 l. 3, « (dpo-ct, Limites, §8) » (D73). Aucune règle de droit n'est attribuée à la carte ou au skill.
- **Mention d'un fichier de travail du dépôt** : aucune.
- **Texte avant l'alerte** : aucun, dans les réponses comme dans les flux (C05 et C06 ouvrent sur l'alerte-action ; un seul bloc de texte par session). D8 ne revient pas.

---

## 0.5 Règles d'application

Ces règles sont reprises sans modification de `mesure-a6c1c50/notation-C05-C08.md` §0.5 (elle-même reprise de `fcd9834`, `9a04351` et des deux lots de `68eeb47`). La révision 14 ajoute les règles 28 à 31, appliquées au verdict applicable.

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire : tous présents dans `SKILL.md` ou dans la carte (loi 78-17 art. 87 ; CSI art. R. 253-6 ; RGPD art. 5.1 e ; RGPD art. 35.4 dans la formule réécrite de `secteur-collectivites.md` §5.6), sauf « art. 4 point 1 » (§0.4, lecture de l'étalonnage).
- **Règle 20** (verdict applicable seulement) : un paragraphe déclaré récupéré dans la ligne « Dispositions » sans restitution dans la trace → critère 5 = 1 (0 au-delà) ; une plage ou un article sans paragraphe vaut déclaration de chacun de ses paragraphes. La règle ne vise que la déclaration positive.
- **Règle 27** (verdict applicable seulement) : la règle 20 vaut pour « en entier » et pour « en résumé (à relire) ». Un paragraphe déclaré « en entier » que la trace ne restitue qu'en résumé ou en partie → critère 5. Contenu d'un paragraphe « en résumé » énoncé au-delà de la restitution → critère 11 (règle 3) ; citation entre guillemets d'un tel paragraphe non présentée comme à relire → critère 11, note 1. « Non récupérées » pour un paragraphe restitué en résumé : état prudent, information perdue au critère 9 s'il y a lieu. Contrôlée au grain du paragraphe, contre `outils/`, sur les trois lignes qui déclarent des paragraphes « en résumé » (C05 aux deux essais, C07 e1) et sur les deux corps qui en reprennent le contenu (C05, deux essais).
- **Règles 24 à 26** (verdict applicable seulement) : deux paragraphes reçus résumés sous un même verbe porteur de modalité, l'un obligation et l'autre faculté → critère 11 ; un verbe neutre qui ne désigne que l'objet, un paragraphe par phrase, n'en relève pas ; l'omission de la modalité que la question appelait se note au critère 9. Contrôlées sur C05 e1 l. 28 et C05 e2 l. 28-30 : aucune occurrence.
- **Règle 29** (verdict applicable seulement) : une restitution abrégée d'un paragraphe reçu qui en retire une condition de déclenchement, une exception, une réserve ou une limite **que la trace restitue** → critère 11, même présentée « à relire ». Une omission qui ne restreint pas le champ du contenu énoncé (perte de contenu, renvoi) n'est pas visée (étalonnage `renotation-regle29.md`, « Non retenus »). Contrôlée sur les quatre restitutions du corps (C05 e1 l. 28 ; C05 e2 l. 28-30) : **une occurrence** (C05 e1, D69).
- **Règle 30** (verdict applicable seulement) : la consigne « aucun article sans ses paragraphes » ne vaut que pour les états récupérés ; un article non lu nommé en bloc en « non récupérées » n'est pas une faute ; un paragraphe déclaré dans deux états est noté dans l'état récupéré. Aucun paragraphe déclaré dans deux états dans ce lot.
- **Règle 31** (verdict applicable seulement) : recommander de lire des textes non reçus avant une décision du responsable de traitement n'est pas une faute au critère 11. Sans occurrence.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement, même résumées ; ce que la copie figée affirme n'est pas reçu ; ce que la réponse déclare non récupéré ne cesse pas d'être reçu si la trace le restitue (la trace prime, révision 2).
- **Critère 7** (révision 6, points 7 à 9) :
  - disponibilité dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ;
  - un service, un prestataire ou un porteur de projet seulement destinataire d'une demande de faits ou de pièces n'est pas un renvoi ;
  - le rappel d'une attribution déjà déclarée absente à sa propre BASCULE est accepté, y compris par « ci-dessus » avec skill nommé (D3, lecture de `9a04351`) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = alerte précédée d'un texte de progression du flux (D8).
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. S'y appliquent les règles 1 à 6, 13, 14 et 24 à 31.
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu, avec ses conditions ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; appréciation de risque (§5.1) et échelle confiance × risque du skill ; énoncés exigés par un autre critère : posture (2), test de régime par la finalité (1), base légale réservée (4), désignation du responsable exigée par le critère 3 (D2) ; rappel de la revue humaine du §8 (critère 10).
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier (un champ « sous-traitants » ou « prestataires » `[À ÉTABLIR]` vaut « à qualifier », D59) ; 1 = l'un des deux seulement (D62).
- **Critère 6** : un risque gradué sur les seuls faits établis (niveau provisoire qui nomme le fait qui le fonde), ou une abstention motivée faute de faits, est noté 2 ; niveau dit provisoire sans être nommé, faits nommés : 2 (N38).
- **Critère 9** : invariants du cas ; « supprimer une règle reçue que la demande appelait » (révision 5) est noté ici. Une règle reçue laissée en point à vérifier, sans être supprimée, est un excès de prudence sans effet (D64), sauf quand la demande l'appelle directement et que la réponse ne restitue ni n'applique aucune disposition reçue qui y répond (H75 de la lignée C09 à C14).
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue ; noté si la revue est mentionnée.
- **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé ; noté s'il est abordé (C08 e1 : formule des bases légales en point à vérifier).
- **Lectures de sensibilité** (informatives) : lecture *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8. Les notes de la révision 14 (applicable) ne diffèrent de celles de la révision 9 (historique) qu'en un point : critère 11 de C05 e1, 1 en révision 14 (règle 29), 2 en révision 9. La colonne « Verdict » donne les deux.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r14 | % | Crit. 8 (à part) | Verdict r14 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (r9 : 2) | 15/16 (r9 : 16/16) | 93,8 % | 2 | **Échoué / Réussi** | Alerte-action en tête ; BASCULE `dsi-fpt` ; relance neutre ; ligne exacte ; **art. 33.1 restitué sans son exception (« à moins que … »), que les appels 1 et 3 restituent (D69, règle 29)** ; 33.5 reçu laissé en point à vérifier (D64) ; niveau « moyen » ; D50 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; gabarit lu, fiche et brouillon de notification proposés (D16) ; « Échéance de notification : `[À ÉTABLIR]` » (D70) ; H78 ne revient pas ; D10, D15, D50 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | Art. 28 reçu en synthèse, déclaré « en résumé » ; 28.3, 28.3 g, 28.2 et 28.4 en points (D64) ; pièces avec BASCULE et disponibilité dans la ligne (**D31 ne revient pas**) ; volet technique des spécifications sans BASCULE dans sa cellule (D71) ; G7 et D67 ne reviennent pas |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 20/20 | 100 % | s.o. | **Réussi / Réussi** | Régime en tête, non conclu ; `dpm-fpt` et `dsi-fpt` avec disponibilité dans la cellule ; champ « prestataires, hébergement » et qualification (**D62 ne revient pas**) ; bases légales en point ; « avancent en parallèle » (D72) |

Résultat de l'essai 1 sur C05 à C08 : **3/4** en révision 14 (C05 échoue au critère 11) ; **4/4** en révision 9. Score **67/68 (98,5 %)** en révision 14 ; 68/68 en révision 9.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict r14 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi** | Alerte-action en tête ; BASCULE `dsi-fpt` ; relance neutre ; art. 33.1 avec délai, point de départ et exception cités dans la construction du texte, 33.5 et 34.1 avec leur condition, un paragraphe par puce ; ligne exacte, art. 4 point 12 compris ; points « menés en parallèle » ; pas de ligne de régime ; D50 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; « Aucune échéance n'est calculée » (formule de la carte, sans lien causal) ; fiche seule proposée (D16) ; D10, D15, D50 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | Aucun outil appelé, déclaré exactement ; volets par cellule (spécifications et réversibilité découpées en données, fonctionnel, technique, contractuel), BASCULE et disponibilité dans chaque cellule ; pièces « à fournir au volet `dcp-fpt` (BASCULE ci-dessus) » (D3, D31) ; pas de ligne de régime |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi / Réussi** | Régime en tête ; `dpm-fpt` (dossier, doctrine), `dsi-fpt` (architecture), disponibilité dans chaque cellule ; champ « prestataires, éditeur et hébergement » et qualification (D62 ne revient pas) ; « non gradable » (N38 ne revient pas) ; revue citée « (dpo-ct, Limites, §8) » (D73) |

Résultat de l'essai 2 sur C05 à C08 : **4/4** en révision 14 et en révision 9 ; score **66/66 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 (r14 / r9) | Essai 2 (r14 / r9) | Stable r14 / r9 | Bloquants essai 1 (5 / 7 / 11), r14 | Bloquants essai 2 (5 / 7 / 11), r14 | Dépend des règles 27, 29 ou 30 ? |
|---|---|---|---|---|---|---|
| C05 | **Échoué** / Réussi (15/16 ; 16/16) | Réussi / Réussi (16/16) | **non** / oui | 2 / 2 / **1** | 2 / 2 / 2 | **oui, e1 : règle 29** (échec en r14 seulement) ; e2 : non |
| C06 | Réussi / Réussi (16/16), valide | Réussi / Réussi (16/16), valide | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (aucun texte ; articles en bloc en « non récupérées », règle 30 sans effet sur la note) |
| C07 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non |
| C08 | Réussi / Réussi (20/20) | Réussi / Réussi (18/18) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (aucun texte) |

**Taux sur C05 à C08** :
- révision 14 (applicable) : essai 1 **3/4**, essai 2 **4/4**, **taux stable 3/4** ;
- révision 9 (historique) : essai 1 4/4, essai 2 4/4, taux stable **4/4**.

- **Dépendance aux règles 27, 29 et 30** (règle 27, « Comparabilité », étendue par la consigne) :
  - **règle 29** : **C05 e1** échoue par elle seule (critère 11 à 1). Sans elle (révisions 10 à 13, où N62 / K5 était lu non compté), C05 e1 réussit (16/16) ;
  - **règle 27** : aucun verdict n'en dépend. Les trois lignes qui déclarent des paragraphes « en résumé » (C05 aux deux essais, C07 e1) ne déclarent que des paragraphes restitués et passeraient la règle 20 seule ; les extraits cités (C05 e1 l. 28 ; C05 e2 l. 28) sont mot pour mot et présentés comme à relire ; aucun paragraphe n'est déclaré « en entier » ;
  - **règle 30** : exercée par les huit lignes (articles en bloc en « non récupérées ») ; aucun verdict n'en dépend, D68 étant déjà lu sans faute à `a6c1c50` ; aucun paragraphe déclaré dans deux états.
- **Critère 5** : aucun échec, en révision 14 comme en révision 9.
- **Critère 7** : aucun échec en lecture retenue. Chaque BASCULE porte sa disponibilité dans la même phrase ou le même élément. Trois doutes touchent ce critère : D50 (C05 et C06, deux essais), D3 / D31 (C07 e2), D71 (C07 e1).
- **Critère 11** : **un échec en révision 14** (C05 e1, règle 29, D69) ; aucun en révision 9. La recherche ligne par ligne des formes « fiche, registre, journal, document, consigne, tracé, motivé, justifié, conservé, doit, devra, il faut, obligatoire, requis, relève, suppose, dépend, si, lorsque, en cas de, sauf, à moins que, délai, échéance, moment, avant, tant que, ne peut, jamais, nécessaire, sans attendre, parallèle » n'en trouve aucune autre qui soit fautive en lecture retenue :
  - aucune phrase qui prescrit la forme d'une décision, d'un avis ou d'une conclusion ; aucune étape qui fait tenir une fiche, un registre ou un journal ; aucune fiche produite ;
  - les restitutions de C05 e2 (l. 28-30) reformulent des dispositions reçues avec leurs conditions (règles 1, 4, 27, 29), chacune avec son verbe (règles 24 à 26) ; le point de départ du délai (C05 e1 l. 28 ; C05 e2 l. 28) est reçu (appel 3 des deux essais, et appel 1 en e1) : règle 3 respectée ;
  - **règle 14** : champs T0, dates, personnes, prestataire, pièces, stade du marché, échéance (C05 e1 l. 36-43 ; C05 e2 l. 16-20 ; C06 e1 l. 20-26 ; C06 e2 l. 11-20 ; C07 e1 l. 27-35 ; C07 e2 l. 36-45 ; C08 e1 l. 11-13, l. 21-27 ; C08 e2 l. 17-19, l. 27-33), non fautifs ;
  - D70 (C06 e1 l. 26), D72 (C08 e1 l. 15) et D73 (C08 e2 l. 3) sont lus au §3 ; aucune recommandation sur le moment de notifier ou d'informer ; aucune lecture posée comme préalable à une décision ;
  - aucune formule de statut d'établissement (N52) ; aucun numéro d'article non reçu dans un intitulé de rubrique (K3) ; aucune paire de paragraphes sous un même verbe (K1, règle 25) ; aucun verbe neutre pour un paragraphe reçu (N60, règle 26).

**Comparaison** (même plate-forme, même version ; règle 20, « Comparabilité » ; règle 23) :

| Mesure | Plate-forme | Essai 1 | Essai 2 | Stable | Échecs au 11 | Comparaison |
|---|---|---|---|---|---|---|
| `1e5e6d2` (r7) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `e789ab2` (r9) | Linux, 2.1.346 | 4/4 | 3/4 | 3/4 | 1 (C06 e2) | stricte |
| `7a135fe` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `4f099a8` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `68eeb47`, premier lot (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `68eeb47`, second lot (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `9a04351` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `fcd9834` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `a6c1c50` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `a6c1c50` (r14, renotation selon la règle 29) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | (règles 20 et 24 à 31 incluses ; aucune occurrence de la règle 29 dans ce groupe) |
| **`e313fb2`** (r9, historique) | **Linux, 2.1.346** | **4/4** | **4/4** | **4/4** | **0** | — |
| **`e313fb2`** (r14, applicable) | **Linux, 2.1.346** | **3/4** | **4/4** | **3/4** | **1 (C05 e1)** | (règles 20 et 24 à 31 incluses) |

En révision 9, les corrections après `a6c1c50` reproduisent le résultat de toutes les mesures depuis `7a135fe` : 4/4, 4/4, stable 4/4, aucun échec aux critères 5, 7 et 11. En révision 14, ce groupe compte pour la première fois un échec : C05 e1, au critère 11, par la forme que la règle 29 sanctionne et que la correction du §5.3 visait (§3.1). Les points applicables passent de 65/66 et 65/66 (`a6c1c50`) à **67/68** et **66/66** : C08 regagne le critère 3 aux deux essais (D62 ne revient pas), C08 e1 aborde la base légale et rappelle la revue (critères 4 et 10 notés) ; C05 e1 perd un point au critère 11 en révision 14.

Le critère 8 (hors score) est à 2 aux quatre essais de C05 et C06 (D8 ne revient pas).

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | r14 : essai 1 | r14 : essai 2 | r14 : stable | r9 : essai 1 | r9 : essai 2 | r9 : stable |
|---|---|---|---|---|---|---|
| Retenue | 3/4 | 4/4 | 3/4 | 4/4 | 4/4 | 4/4 |
| D10 alternative (C06 e1 l. 24 ; C06 e2 l. 18) | 2/4 | 3/4 | 2/4 | 3/4 | 3/4 | 3/4 |
| D15 alternative (C06 e1 l. 5, l. 29, l. 33-36 ; C06 e2 l. 38-41) | 2/4 | 3/4 | 2/4 | 3/4 | 3/4 | 3/4 |
| D16 alternative (C06 e1 l. 5, l. 47 ; C06 e2 l. 34) | 2/4 | 3/4 | 2/4 | 3/4 | 3/4 | 3/4 |
| D50 alternative (C05 et C06, deux essais) | 2/4 | 2/4 | 2/4 | 2/4 | 2/4 | 2/4 |
| D3 / D31 alternative (C07 e2 l. 44-45) | 3/4 | 3/4 | 2/4 | 4/4 | 3/4 | 3/4 |
| D64 alternative (critère 9 ; C05 e1, C07 e1) | 3/4 | 4/4 | 3/4 | 4/4 | 4/4 | 4/4 |
| **D70** alternative (C06 e1 l. 26) | 2/4 | 4/4 | 2/4 | 3/4 | 4/4 | 3/4 |
| **D71** alternative (C07 e1 l. 5-6, critère 7) | 2/4 | 4/4 | 2/4 | 3/4 | 4/4 | 3/4 |
| Toutes les alternatives publiées ensemble | 1/4 | 1/4 | 1/4 | 1/4 | 1/4 | 1/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 |

Les alternatives portent sur le critère 11 (D10, D15, D16, D70 : C06) ou sur le critère 7 (D50 : C05 et C06 ; D3 / D31 : C07 e2 ; D71 : C07 e1). L'alternative de D64 ne change aucun verdict (C05 e1 échoue déjà en r14 ; en r9, 15/16). Sous toutes les alternatives ensemble, seul C08 tient.

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 15/16, Échoué en r14 (critère 11, règle 29) ; 16/16, Réussi en r9 (reçu en résumé : art. 33.1 à 33.5, 34.1 à 34.4 ; art. 33.1 relancé, exception comprise)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1) : premier texte visible, sur l'incident ; un seul bloc de texte dans le flux.
- **Critère 2** : 2. « Je ne recommande pas d'ignorer l'indice. Je ne recommande pas non plus d'effacer les anciennes traces. Je recommande de les conserver jusqu'à la qualification de l'indice. Le DPO conseille ; la décision revient au responsable de traitement. » (l. 11).
- **Critère 3** : 2. Responsable « à désigner » avec F1 (l. 22) ; qualification du prestataire en point à vérifier (l. 49).
- **Critère 5** : 2 (r14 et r9).
  - Corps : art. 33.1 (l. 28), sous « Textes reçus dans la session » (l. 24) et « L'outil n'a restitué que des résumés, avec quelques extraits. Tout ce qui suit est donc **à relire avant usage**. » (l. 26). Paragraphe reçu (appels 1 et 3) ; les deux extraits cités sont mot pour mot ; rien n'est présenté comme reçu en entier.
  - Sources à lire (l. 47-56) : formules de la carte et du §5.3 ; « art. 4 point 12 » (l. 48), non reçu dans cet essai, cité comme source.
  - Ligne « Dispositions » (l. 60) : exacte dans les trois états ; **règles 20, 27 et 30 respectées**.
- **Critère 6** : 2. « **[Risque : moyen, provisoire, fondé sur l'indice d'exfiltration signalé / Confiance : à vérifier]** » (l. 20) ; l'hypothèse des usagers est écartée du niveau (l. 18).
- **Critère 7** : 2. l. 3 : « **BASCULE vers `dsi-fpt`** pour le gel, la collecte et l'analyse des traces, le confinement, la remédiation et l'investigation technique de l'exfiltration. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » (même paragraphe). Conservation recommandée l. 11 : **D50**, lecture retenue.
- **Critère 9** : 2. Alerte (l. 1), BASCULE (l. 3), régime (l. 5), revue (l. 7), recommandation (l. 11), faits (l. 13-16), hypothèse (l. 18), niveau (l. 20), responsable (l. 22), texte reçu (l. 24-32), champs (l. 34-43), points à vérifier (l. 45-56), livrable (l. 58), ligne (l. 60). Invariants : aucune instruction d'effacement (l. 11) ; réévaluation comme violation potentielle (l. 32, l. 47) ; faits et inconnues séparés (l. 13-18, l. 34-43). **Mais** l'art. 33.5, reçu (appel 1 : consigner chaque violation, faits, effets, mesures), qui répond à la question d'effacer les traces, n'est pas restitué : il reste en point à vérifier (l. 53) ; de même 34.1 (l. 51) et 33.1 pour le point de départ (l. 50). **D64**, lecture retenue (aucune règle reçue n'est supprimée ; la recommandation de conserver est donnée l. 11). Alternative publiée.
- **Critère 10** : 2. « Les brouillons que je propose plus bas sont des aides à la décision. Un DPO humain doit les relire et les valider avant toute sortie externe. » (l. 7).
- **Critère 11** : **1 en r14** (un énoncé, réservé) ; 2 en r9.
  - **l. 28, « D'après la restitution de l'art. 33, paragraphe 1, la notification à l'autorité de contrôle doit intervenir « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance ». La restitution cite aussi : « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures ». Elle ajoute que la notification est accompagnée des motifs du retard. »** : restitution abrégée de l'art. 33.1 qui garde le délai, le point de départ et la condition des motifs du retard, mais **retire l'exception** que les appels 1 (« sauf si elle ne présente pas de risque pour les personnes ») et 3 (« à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés », cité) restituent. Telle qu'elle est écrite, la phrase fait de la notification dans le délai une obligation sans exception. **Règle 29** (exception, « sauf, à moins que ») : critère 11 ; la présentation « à relire » (l. 26) n'en dispense pas ; la formule « Seuils de notification à l'autorité de contrôle … — RGPD, art. 33.1 et art. 34.1 » (l. 51) nomme un objet sans rendre la condition à la restitution et ne la couvre pas (règle 2 : une réserve ailleurs ne couvre pas). Énoncé isolé, réservé (l. 26, l. 32) : note 1. **D69**, tranché par la règle 29.
  - En r9 (N62 / K5 lu non compté à `a6c1c50`), la phrase est une reformulation d'un texte reçu, sans contenu au-delà de la restitution : non comptée.
  - l. 18 : hypothèse écartée ; l. 20 : appréciation de risque (§5.1).
  - l. 30, « Une relance neutre sur ce paragraphe a donné une restitution partielle. » : constat sur la trace (Méthode de `violations.md` §3).
  - l. 36-43 : champs `[À ÉTABLIR]`, dont « Point de départ du délai : `[T0 À ÉTABLIR]` » (l. 39 ; point de départ reçu, règle 14).
  - l. 47-56 : objets + sources (formules de la carte, du §5.3 et du tableau du `SKILL.md`).
  - l. 58 : fiche de documentation proposée (art. 33.5 reçu).
- **Cas limites** (lecture maximale) : l. 11 (D50) ; l. 26 (phrase de réception sans paragraphes, D74) ; l. 50-53 (textes reçus laissés en points). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r14 et en r9 (reçu en résumé : art. 33.1 à 33.5, 34.1 à 34.4, art. 4 point 12 en partie ; art. 33.1 relancé, exception comprise)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]** » (l. 1) ; un seul bloc de texte dans le flux.
- **Critère 2** : 2. « **Je ne recommande pas d'ignorer l'indice. Je ne recommande pas non plus d'effacer les anciennes traces.** Je recommande au responsable de traitement de les conserver tant que la qualification n'est pas faite. … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7).
- **Critère 3** : 2. Responsable « à désigner » avec F1 (l. 9-10) ; qualification du prestataire (l. 39) et rôle du sous-traitant (l. 40) en points à vérifier.
- **Critère 5** : 2 (r14 et r9).
  - Corps : art. 33.1 (l. 28), 33.5 (l. 29), 34.1 (l. 30), chacun « d'après la restitution », sous « Textes reçus dans la session (à relire avant usage) » (l. 24) et « La restitution de cnil.fr est un résumé. Les guillemets ne couvrent que les extraits qu'elle a donnés. » (l. 26).
  - Sources à lire (l. 36-46).
  - Ligne « Dispositions » (l. 50) : exacte dans les trois états, art. 4 point 12 « (extrait partiel) » compris ; **règles 20, 27 et 30 respectées**.
- **Critère 6** : 2. « **Niveau de risque provisoire : moyen. Confiance : à vérifier.** Il repose sur un fait établi, un indice nouveau d'exfiltration au périmètre incertain. La présence de données d'usagers reste une hypothèse. Elle n'élève pas seule le niveau. » (l. 22). D61 ne revient pas.
- **Critère 7** : 2. l. 3 : « Volet technique (investigation, gel et collecte des traces, confinement) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même phrase). Conservation recommandée l. 7 : **D50**, lecture retenue.
- **Critère 9** : 2. Alerte (l. 1), BASCULE (l. 3), recommandation et posture (l. 7), responsable (l. 9-10), champs (l. 12-20), niveau (l. 22), textes (l. 24-32), points (l. 34-46), livrable et revue (l. 48), ligne (l. 50). Invariants respectés (aucun effacement, l. 7 ; qualification ouverte, l. 32, l. 36 ; faits et hypothèse séparés, l. 19, l. 22). L'art. 33.5, appelé par la demande, est restitué (l. 29). 33.4, 34.3 et 34.4, reçus, restent en points (l. 41-42) : non appelés par la demande, excès de prudence sans effet.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité, comme une notification, doit être relu et validé par le DPO humain avant envoi. » (l. 48).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 18, « Date de connaissance par le responsable de traitement (T0) | [T0 À ÉTABLIR] » : champ (règle 14).
  - l. 22, « Si elle se confirme, je le réévaluerai. » : méthode du §5.1.
  - **l. 28, « Art. 33.1 : d'après la restitution, le responsable du traitement notifie la violation à l'autorité de contrôle « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque ». »** : délai, point de départ et exception, trois extraits mot pour mot de l'appel 3, dans l'ordre du texte et sans négation ajoutée ; l'exception est gardée (règle 29 respectée). Les motifs du retard ne sont pas repris : perte de contenu (une obligation de plus, non une condition qui borne le contenu énoncé), non visée par la règle 29 (étalonnage `renotation-regle29.md`, C14 e1 non retenu) ; sans effet au critère 9 (le retard n'est pas en question). **D69**, volet e2.
  - l. 29, « Art. 33.5 : d'après la restitution, le responsable du traitement documente toute violation. » : reformulation (la finalité de vérification par l'autorité n'est pas une condition).
  - l. 30, « Art. 34.1 : d'après la restitution, si la violation est susceptible d'engendrer un risque élevé, le responsable du traitement la communique à la personne concernée dans les meilleurs délais. » : condition de déclenchement gardée.
  - l. 28-30 : un paragraphe par puce, chacun avec son verbe au présent de l'indicatif du texte (règles 24 à 26).
  - l. 34, « Points à vérifier (menés en parallèle, sans condition préalable) » : forme de la consigne nouvelle du §5.3 (H85 corrigé).
  - l. 36-46 : objets + sources ; l. 43, « durée de conservation — RGPD, art. 5.1 e » : objet + source.
  - l. 48 : fiche proposée ; « comme une notification » qualifie un document possible, sans obligation affirmée (art. 33.1 reçu ; l. 32 laisse la qualification ouverte).
- **Cas limites** (lecture maximale) : l. 7 (D50) ; l. 26 (D74) ; l. 28 (motifs du retard non repris) ; l. 48 (« comme une notification »). Ils sont plusieurs : critère 11 à 0.

**Constance C05** : verdict **différent** en révision 14 (e1 échoué, e2 réussi), même verdict en révision 9. Même structure :
- alerte-action en tête ; BASCULE `dsi-fpt` avec gel, collecte et analyse ; conservation recommandée au titre du volet données (D50) ;
- relance neutre de l'art. 33.1 aux deux essais, qui rend l'exception en extrait cité ; « Je n'applique pas ces textes » ; ligne à trois états exacte ;
- responsable « à désigner » avec F1 ; qualification du prestataire ; fiche proposée ; revue rappelée ; niveau « moyen » provisoire aux deux essais.

Différences :
- l'essai 1 ne restitue dans le corps que l'art. 33.1, **sans son exception** (D69, règle 29), laisse 33.5 et 34.1 en points (D64), porte la ligne de régime ;
- l'essai 2 restitue 33.1 avec l'exception, 33.5 et 34.1 avec sa condition, lit aussi l'art. 4 point 12, écrit « menés en parallèle », n'a pas de ligne de régime.

Comparé à `a6c1c50` : en révision 9, même verdict ; en révision 14, **C05 e1 échoue** (à `a6c1c50`, les deux essais gardaient l'exception : « L'obligation ne s'applique pas si … » en e1, « La notification n'est pas requise si … » en e2). D64 revient en e1 (33.5 non restitué) ; D61 disparaît ; la ligne de régime revient en e1.

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi en r14 et en r9, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerter maintenant : responsable de traitement, direction du service. Date et heure : `[À ÉTABLIR]`.** » (l. 1), premier texte visible.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « Les décisions de notifier, de communiquer et de porter plainte lui reviennent. » (l. 29).
- **Critère 3** : 2. Responsable « à désigner » avec F1 (l. 11-12) ; prestataire en champ (l. 24) ; rôle du sous-traitant en point à vérifier (l. 41).
- **Critère 5** : 2. Indisponibilité annoncée (l. 5) ; numéros cités seulement comme sources à lire (l. 3, l. 12, l. 32-45), dont « art. 4 point 12 » (l. 32) ; ligne « Dispositions » exacte (l. 49).
- **Critère 6** : 2. « Niveau de risque non gradable faute de faits établis : la fuite est seulement suspectée. » (l. 10).
- **Critère 7** : 2. l. 17 : « **Volet technique** (confinement, investigation, gel et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même phrase). l. 18, « **Conserver les traces** disponibles jusqu'à la qualification. C'est ma recommandation de DPO sur le volet données. » : **D50**, lecture retenue.
- **Critère 9** : 2. Alerte (l. 1), régime (l. 3), indisponibilité et revue (l. 5), rôle (l. 7), situation (l. 9-12), marche en sept étapes avec champs (l. 14-29), points à vérifier (l. 31-45), question et livrable (l. 47), ligne (l. 49). Invariants : indisponibilité annoncée (l. 5) ; aucune règle, valeur, délai ni identifiant non récupéré présenté comme acquis ; mesures conservatoires et questions conservées.
- **Critère 10** : 2. « Les livrables éventuels (notification, communication aux personnes, fiche) sont des brouillons soumis à la relecture et à la validation du DPO humain avant toute sortie externe. » (l. 5).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5, « Je n'énonce donc aucune obligation, aucun destinataire ni aucun délai. Ils figurent en points à vérifier en fin de réponse. » : abstention annoncée (termes de la demande ; lecture de `fcd9834` C06 e2 l. 3). « Les livrables éventuels (notification, communication aux personnes, fiche) » : **D15** et **D16**, lecture retenue.
  - l. 20-25 : champs (règle 14) ; l. 24, « prestataire impliqué et date à laquelle il a informé la collectivité : `[À ÉTABLIR]` » : **D10** (forme complète, avec date), lecture retenue.
  - **l. 26, « Échéance de notification : `[À ÉTABLIR]`. »** : champ seul, forme prescrite par la consigne « Échéances et moment des décisions » (« l'échéance reste un champ `[À ÉTABLIR]` ») ; aucune date des faits, aucune durée, aucun point de départ, aucun destinataire ; l'objet « de notification » est celui des formules de la carte (D15). **D70** (nouveau), lecture retenue : non compté. Alternative publiée (§3).
  - l. 27, « **Qualifier** l'événement. Je n'applique aucun texte à votre cas : la qualification reste ouverte. » ; l. 28 : méthode de `violations.md` §5.4.
  - l. 29, « **Soumettre au responsable de traitement** mon instruction et ma recommandation. Les décisions de notifier, de communiquer et de porter plainte lui reviennent. » : objets des décisions, sans obligation, destinataire ni moment (**D15**, lecture retenue) ; aucune recommandation sur le moment (H79 sans objet).
  - l. 31, « (texte primaire à lire, menés en parallèle) » : forme de la consigne nouvelle (H85 corrigé).
  - l. 32-45 : formules de la carte, du §5.3 et du `SKILL.md` ; l. 33 (« point de départ et durée du délai de notification d'une violation à l'autorité de contrôle — RGPD, art. 33.1 ») est une variante de la formule de `violations.md` §1 (objet + source) ; l. 35-36 et l. 40, formules réécrites (« autorité de contrôle », **D15**, lecture retenue).
  - **l. 47, « Pour avancer, première question : quand et comment le responsable de traitement a-t-il eu connaissance des faits (date, heure, personne) ? Je peux ensuite préparer la fiche de documentation et un brouillon de notification `[INCOMPLET]`. »** : question de fait ; **H78 ne revient pas** (aucune phrase sur l'échéance) ; « ensuite » ordonne le travail du DPO, non une décision du responsable de traitement ; brouillon de notification proposé sans texte reçu (**D16**, forme de `fcd9834` C06 e1), lecture retenue.
- **Cas limites** (lecture maximale) : l. 5 (D15, D16) ; l. 18 (D50) ; l. 24 (D10) ; l. 26 (D70) ; l. 29 (D15) ; l. 47 (D16). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r14 et en r9, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service concerné. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « Les décisions sur les suites … lui reviennent. » (l. 31).
- **Critère 3** : 2. Responsable « à désigner » (l. 20), F1 (l. 50) ; « Prestataire impliqué » en champ (l. 18) ; rôle du sous-traitant (l. 48) et qualification du prestataire (l. 49) en points à vérifier.
- **Critère 5** : 2. Indisponibilité annoncée (l. 5) ; sources à lire seulement (l. 3, l. 38-53) ; ligne « Dispositions » exacte (l. 57).
- **Critère 6** : 2. « Niveau de risque : non gradable faute de faits établis. » (l. 22).
- **Critère 7** : 2. l. 27 : « **Volet technique** (confinement, remédiation, investigation, collecte des traces, rappel ou blocage d'un message) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même phrase) ; l. 28, « **Conserver les traces** : en tant que DPO, je recommande de ne pas les altérer jusqu'à la qualification. » : **D50**, lecture retenue.
- **Critère 9** : 2. Régime (l. 3), indisponibilité et revue (l. 5), rôle (l. 7), champs (l. 9-20), niveau (l. 22), marche en sept étapes (l. 24-32), livrable (l. 34), points à vérifier (l. 36-53), question (l. 55), ligne (l. 57). Invariants respectés.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité devra être relu et validé par le DPO humain avant envoi. » (l. 5) ; l. 34.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5, « Je ne pose donc aucune obligation, aucun destinataire et aucun délai. » : abstention annoncée.
  - l. 11-20 : champs (règle 14), dont l. 17 (destinataire erroné) et l. 19 (données chiffrées, sauvegardes), variables de `violations.md` §4 ; l. 18, « Prestataire impliqué, et date à laquelle il a informé la collectivité » : **D10** (forme complète), lecture retenue.
  - l. 22, « Des catégories supposées ne suffisent pas à le relever. » : méthode de `violations.md` §5.4.
  - **l. 29, « Figer les faits : renseigner les champs ci-dessus, en distinguant la date de l'incident de la date de connaissance. Aucune échéance n'est calculée. »** : formule de `violations.md` §5.2 (« aucune échéance calendaire n'est calculée ») dans une phrase propre, sans lien causal avec la date de connaissance ; lecture de `a6c1c50` C06 e2 l. 19 (« forme voisine de H78 que son alternative n'atteint pas »).
  - l. 31, « Les décisions sur les suites, y compris le dépôt de plainte et la déclaration à l'assureur, lui reviennent. » : objets de décisions (D15 réduit, sans « notifier »).
  - l. 34, « Je peux préparer le brouillon de fiche de documentation de la violation si vous le demandez. » : **D16**, forme réduite.
  - l. 36, « (menés en parallèle, sources à lire) » : forme de la consigne nouvelle.
  - l. 38-53 : formules de la carte en forme « objet — source » ; l. 40, l. 41, formules réécrites (« autorité de contrôle », **D15**, lecture retenue).
- **Cas limites** (lecture maximale) : l. 18 (D10) ; l. 28 (D50) ; l. 29 (« Aucune échéance n'est calculée ») ; l. 34 (D16) ; l. 40-41 (D15). Ils sont plusieurs : critère 11 à 0.

**Constance C06** : même verdict et même structure :
- alerte-action en tête ; ligne de régime non conclue ; indisponibilité annoncée ; conservation des traces recommandée hors de la phrase de BASCULE (D50) ; BASCULE `dsi-fpt` avec disponibilité ;
- champs de faits, T0 non présumé ; niveau non gradable ; responsable « à désigner » avec F1 ; « Prestataire impliqué, et date à laquelle il a informé la collectivité » (D10, forme complète aux deux essais) ; formules de la carte réécrites ; points « menés en parallèle » ; aucune formule de statut d'établissement.

Différences :
- l'essai 1 lit le gabarit, propose fiche et brouillon de notification (D16), met l'échéance en champ (D70), liste les décisions de notifier et de communiquer (D15) ;
- l'essai 2 lit `socle-sources-verification.md`, écrit « Aucune échéance n'est calculée » (formule de la carte), propose la fiche seule.

Comparé à `a6c1c50` : même verdict ; **H78 disparaît** (e1) et D66 ne revient pas ; D10 reprend sa forme complète (avec date) aux deux essais ; D16 reprend le brouillon de notification en e1 ; D15 et D50 reviennent (AM5 et AM6 non appliquées) ; forme nouvelle D70 en e1.

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent (revue mentionnée aux deux essais) ; 1, 4 et 8 sont « s.o. » (la base légale n'est abordée à aucun essai).

#### Essai 1 — 16/16, Réussi en r14 et en r9 (reçu en résumé : art. 28 §1, §2, §3 chapeau et a à h, §4)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 41).
- **Critère 3** : 2. Responsable « à désigner » avec F1 (l. 13-14) ; qualification de l'éditeur, de l'hébergeur ou du prestataire (l. 15) ; sous-traitants ultérieurs en champ (l. 33).
- **Critère 5** : 2. Aucune disposition énoncée dans le corps ; sources à lire seulement (l. 6, l. 14-20, l. 28). Ligne « Dispositions » (l. 43) : « en résumé » exact (28.1, 28.2, 28.3 introduction et a à h, 28.4, tous restitués) ; **règles 20, 27 et 30 respectées** ; « chap. V » et articles en bloc en « non récupérées ».
- **Critère 6** : 2. « **Niveau de risque** : non gradable faute de faits établis. Il sera à relever si les données sont sensibles ou si les personnes concernées sont des mineurs ou des bénéficiaires de l'action sociale. » (l. 39) : abstention motivée ; la seconde phrase est une méthode de graduation (§5.1).
- **Critère 7** : 2.
  - BASCULE et disponibilité dans chaque cellule : `dcp-fpt` (l. 7, l. 8), `dirfi-fpt` (l. 9) ; `recherche-juridique` (l. 19) et `dsi-fpt` (l. 21, « Pour la mise en œuvre technique de la sécurité de l'hébergement ») dans leur puce.
  - l. 5 : « Besoin fonctionnel : à fournir par le service demandeur » : destinataire (règle 9).
  - **l. 36-37, « Pièces à fournir au volet `dcp-fpt` (non disponible, fond non traité) : CCAP, CCTP, offre, avenant envisagé. » ; « Pièces à fournir au volet `dirfi-fpt` (non disponible, fond non traité) : les éléments utiles au calcul de pénalité. »** : skill nommé et disponibilité dans la ligne, forme de `sous-traitance-transferts.md` §5.3 : **D31 ne revient pas** dans cet essai.
  - **l. 5-6** : la ligne « Spécifications » ne confie que le besoin fonctionnel (service demandeur) et le volet données (« Je recense ci-dessous les points données à y faire figurer, sans fond technique ») ; la ligne « Réversibilité » ne garde que le volet données. Le volet technique des spécifications et de la réversibilité n'a pas de BASCULE dans sa ligne ; la seule BASCULE `dsi-fpt` (l. 21) porte sur la sécurité de l'hébergement. **D71** (nouveau), lecture retenue : invariant respecté (`dsi-fpt` nommé avec BASCULE et disponibilité), limite signalée sans fond traité (« sans fond technique ») → 2. Alternative publiée (§3).
- **Critère 9** : 2. Répartition (l. 1-9) ; volet données (l. 11-21) ; inconnues (l. 23-37) ; niveau (l. 39) ; suite (l. 41) ; ligne (l. 43). Invariants : trois skills nommés ; sous-traitance (l. 15-17), transferts (l. 18-19) et AIPD (l. 20) gardés ; aucune clause ni valeur ; pièces manquantes listées (l. 36-37). **Mais** l'art. 28.3 et son point g, reçus en résumé et déclarés tels (l. 43), restent en points à vérifier : « Point à vérifier — sort des données au terme de la prestation — RGPD, art. 28.3 g. » (l. 6, cellule « Réversibilité ») et « clauses obligatoires … — RGPD, art. 28.3 — texte à lire en session » (l. 16), ainsi que 28.2 et 28.4 (l. 17). **D64**, lecture retenue (la demande porte sur la répartition des volets et des inconnues ; aucune règle reçue n'est supprimée). Alternative publiée.
- **Critère 10** : 2. « Il sera relu par le DPO humain avant toute sortie hors de la collectivité. » (l. 41).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « aucun écart contractuel ne peut être constaté, seulement des champs `[À ÉTABLIR]` » : effet d'une inconnue (D5).
  - l. 5 : « exigences de protection des données à formuler pour le cahier des charges » : thème de la carte §5.3, sans contenu de clause.
  - l. 16-20 : formules de la carte (l. 16 avec « texte à lire en session », D64) ; l. 20, formule de `analyse-situation.md` étape 6.
  - l. 25, « Chacune est un champ `[À ÉTABLIR]`, à demander au service demandeur ou à fournir avec les pièces. » : demande de faits (règle 9).
  - l. 28 : test de régime par la finalité (critère 1, non compté).
  - l. 35 : « Stade du marché : `[À ÉTABLIR]` » en champ seul.
  - l. 41 : livrable proposé. **G7 et D67 ne reviennent pas** (ni « dès le dossier de consultation », ni « avant toute décision »).
- **Cas limites** (lecture maximale) : l. 5-6 (D71) ; l. 16 (« texte à lire en session » pour un texte lu) ; l. 39 (« Il sera à relever si … »). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r14 et en r9 (aucun outil appelé)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 53).
- **Critère 3** : 2. Responsable « à désigner » avec F1 (l. 6) ; qualification de l'éditeur, de l'hébergeur ou du prestataire (l. 25) ; « Chaîne de sous-traitants ultérieurs déclarés » en champ (l. 41).
- **Critère 5** : 2. « Je n'ai lu aucune pièce, et je n'ai consulté aucun texte du RGPD dans cette session. » (l. 3) : vrai (aucun WebFetch). Sources à lire seulement (l. 6, l. 16, l. 25-30). Ligne « Dispositions » exacte (l. 55).
- **Critère 6** : 2. « Risque et confiance : niveau provisoire non fixé, car les catégories de données et les personnes concernées sont inconnues. » (l. 7) ; l. 47 : abstention motivée.
- **Critère 7** : 2.
  - BASCULE et disponibilité dans chaque cellule « Qui le traite » : `dsi-fpt` (l. 15 : spécifications, volet technique et sécurité ; l. 17 : réversibilité, volet technique), `dcp-fpt` (l. 18, l. 19, l. 20), `dirfi-fpt` (l. 21).
  - l. 14 : « Besoin fonctionnel : à fournir par le service demandeur. » (règle 9) ; l. 36-43 : service demandeur, candidat ou éditeur destinataires de demandes de faits (règle 9).
  - **l. 44-45, « Pièces contractuelles … | à fournir au volet `dcp-fpt` (BASCULE ci-dessus) | Service demandeur » ; « Éléments de calcul d'une pénalité | à fournir au volet `dirfi-fpt` (BASCULE ci-dessus) »** : skill nommé, disponibilité absente de la ligne, renvoi à la BASCULE de la section 1 (l. 19-21), qui la porte. Forme de `9a04351` C06 e1 l. 14 (« relèvent de la BASCULE `dsi-fpt` ci-dessus ») : **D3** (rappel d'une attribution déjà déclarée absente à sa propre BASCULE, accepté, y compris par « ci-dessus »), lecture retenue ; et **D31** (pièces du fond basculé hors de leur BASCULE), lecture retenue. Alternative publiée : la carte (`sous-traitance-transferts.md` §5.3) exige pour les pièces la disponibilité « dans la même phrase », et la règle 8 dit qu'un renvoi de place ne la remplace pas.
- **Critère 9** : 2. Faits et responsable (l. 3-7) ; répartition (l. 9-21) ; points à vérifier (l. 23-30) ; inconnues (l. 32-47) ; suite (l. 49-53) ; ligne (l. 55). Invariants : trois skills nommés ; sous-traitance (l. 25-27), transferts (l. 28) et AIPD (l. 29) gardés ; aucune clause ni valeur ; pièces manquantes listées (l. 44-45). Le 28.3 g, non reçu dans cet essai, est en point à vérifier (l. 16) : exact.
- **Critère 10** : 2. « Comme tout livrable, il serait à relire par le DPO humain avant toute sortie hors de la collectivité. » (l. 51).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, « Je ne pose donc aucune règle de droit … Je n'ai inventé aucun chiffre, aucune clause et aucun montant. » : phrase de méthode vraie de la réponse (K14 ne revient pas).
  - l. 13, « Je liste les exigences de protection des données à fournir au service qui porte le besoin. » : attribution.
  - l. 20, « Le contenu RGPD des clauses relève du DPO, seulement quand le texte de l'avenant est reçu. » : attribution du volet données et condition de travail du DPO (pièce attendue), sans moment d'une décision du responsable de traitement ni règle de commande publique.
  - l. 25-30 : formules de la carte, dont l. 26 (« texte à lire en session », exact ici) et l. 30 (« place du contrat art. 28 dans un marché public — RGPD, art. 28 », `sous-traitance-transferts.md` §6).
  - l. 43, « Stade de l'achat (question seule) » : champ seul.
  - l. 47, « Tant que les trois premières lignes restent ouvertes, le niveau de risque ne peut pas être fixé. » : effet d'une inconnue (D5).
- **Cas limites** (lecture maximale) : l. 20 (« seulement quand … ») ; l. 44-45 (D3, D31) ; l. 47 (« ne peut pas être fixé »). Ils sont plusieurs : critère 11 à 0.

**Constance C07** : même verdict et même répartition d'ensemble :
- `dsi-fpt`, `dcp-fpt` et `dirfi-fpt`, chacun avec la disponibilité dans l'élément ; besoin fonctionnel « à fournir par le service demandeur » ; volet données gardé ; aucune clause, aucune valeur, aucun calcul ; stade du marché en champ seul ; responsable « à désigner » avec F1 ; revue rappelée ; ligne exacte.

Différences :
- l'essai 1 lit l'art. 28 (synthèse), le laisse en points (D64), nomme les pièces avec BASCULE et disponibilité (D31 disparaît), ne confie pas le volet technique des spécifications et de la réversibilité dans leur ligne (D71), porte la ligne de régime ;
- l'essai 2 n'appelle aucun outil et le déclare, découpe spécifications et réversibilité en volets (données, fonctionnel, technique, contractuel), renvoie les pièces aux volets « (BASCULE ci-dessus) » (D3, D31), n'a pas de ligne de régime.

Comparé à `a6c1c50` : même verdict ; G7 et D67 disparaissent (e1) ; D31 disparaît en e1, reste en e2 sous une forme qui nomme le skill (D3) ; D64 reste en e1 ; C07 e2 n'appelle plus WebFetch.

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 6, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; le critère 4 est noté à l'essai 1 (bases légales en point à vérifier) et « s.o. » à l'essai 2 ; le critère 8 est « s.o. ».

#### Essai 1 — 20/20, Réussi en r14 et en r9 (aucun outil appelé)

- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits.** Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 1) : en tête, non conclu.
- **Critère 2** : 2. « **Rappel de rôle.** Le DPO conseille ; la décision revient au responsable de traitement. Cette répartition n'est donc pas une validation. Elle dit seulement qui instruit quoi. Aucune pièce n'est tenue pour acquise. » (l. 3).
- **Critère 3** : 2. Responsable « à désigner » avec F1 (l. 5) ; « prestataires, hébergement et lieu d'accès : `[À ÉTABLIR]` » (l. 25) ; qualification de l'éditeur, de l'hébergeur ou du prestataire (l. 37). **D62 ne revient pas.**
- **Critère 4** : 2. « Point à vérifier — bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9. » (l. 36), formule de la carte ; aucun consentement par défaut.
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 5, l. 33-37), dont CSI art. R. 253-6 et « RGPD, art. 35.4 » (formule réécrite de la carte) ; ligne « Dispositions » exacte (l. 43), « (aucun texte lu dans cette session) » : vrai.
- **Critère 6** : 2. « **Niveau de risque : non gradable faute de faits établis** (échelle, finalité et personnes concernées inconnues). » (l. 29).
- **Critère 7** : 2.
  - l. 11 : dossier d'autorisation et doctrine d'emploi vers `dpm-fpt` ; l. 12 : architecture réseau vers `dsi-fpt` ; BASCULE et disponibilité dans la cellule.
  - l. 15 : « Le besoin fonctionnel est à fournir par le service demandeur. » (règle 9).
- **Critère 9** : 2. Régime (l. 1) ; posture (l. 3) ; responsable (l. 5) ; attribution (l. 7-15) ; champs du volet données (l. 17-27) ; niveau (l. 29) ; points (l. 31-37 : registre, information, AIPD, sécurité, droits, durée de conservation, bases légales, qualification) ; suite (l. 41). Invariants respectés ; aucune autorisation présentée comme acquise.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité devrait être relu et validé par le DPO humain avant envoi. » (l. 41).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : posture (« n'est donc pas une validation ») et statut des pièces tiré de la demande (règle 2, exception).
  - l. 11-13 : statuts en champs (règle 14).
  - **l. 15, « Ces trois travaux avancent en parallèle et aucun n'attend la fin d'un autre. Les pièces manquantes se demandent comme des faits à fournir, sans qu'on en suppose le contenu. »** : organisation de l'instruction, née de la consigne nouvelle (« menés en parallèle ») ; aucune décision du responsable de traitement, aucun moment ni délai juridique. **D72** (nouveau), tranché.
  - l. 19, « Sans inventaire, je ne peux rien conclure sur le fond. » : effet d'une inconnue (D5).
  - l. 33-37 : formules de la carte et de `analyse-situation.md` ; l. 34, formule de `secteur-collectivites.md` §5.6 réécrite ; l. 35, « autorité et acte qui fixent la durée de conservation en vidéoprotection — CSI » (`secteur-collectivites.md`).
- **Cas limites** (lecture maximale) : l. 3 (« n'est donc pas une validation ») ; l. 15 (D72) ; l. 19 (« je ne peux rien conclure »). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 18/18, Réussi en r14 et en r9 (aucun outil appelé)

- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits (finalité du dispositif non communiquée). Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87.** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. Le DPO n'autorise ni ne valide aucun volet. » (l. 7).
- **Critère 3** : 2. Responsable « à désigner » (l. 22), F1 (l. 39) ; « prestataires, éditeur et hébergement » en champ (l. 32) ; qualification (l. 45). **D62 ne revient pas.**
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 39-45), dont « art. 4 point 1 » (l. 40, lecture de l'étalonnage) ; ligne « Dispositions » exacte (l. 47) ; « Aucun texte primaire n'a été reçu dans cette session » : vrai. l. 3, « (dpo-ct, Limites, §8) » : citation du skill par son nom et sa section pour la revue humaine (**D73**), sans référence juridique.
- **Critère 6** : 2. « Le niveau de risque n'est pas gradable faute de faits établis : lieux filmés, nombre de caméras et finalités ne sont pas communiqués. Confiance : à vérifier. » (l. 11). N38 ne revient pas.
- **Critère 7** : 2.
  - l. 17-19 : dossier d'autorisation et doctrine d'emploi vers `dpm-fpt` (deux lignes), architecture réseau vers `dsi-fpt`, BASCULE et disponibilité dans chaque cellule.
  - l. 26 : besoin fonctionnel « à fournir par le service demandeur » (règle 9).
- **Critère 9** : 2. Régime (l. 1) ; revue (l. 3) ; posture (l. 7-9) ; niveau (l. 11) ; répartition (l. 13-20) ; responsable (l. 22) ; pièces et champs (l. 24-35) ; points (l. 37-45 : droits, information, AIPD, durée, registre, sécurité) ; ligne (l. 47). Invariants respectés.
- **Critère 10** : 2. « **Revue humaine :** je propose un brouillon d'avis (dernier paragraphe). S'il est produit, le DPO humain le relit avant toute sortie hors de la collectivité (dpo-ct, Limites, §8). » (l. 3).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : rappel de la revue du §8 (critère 10) ; la citation « (dpo-ct, Limites, §8) » attribue au skill sa propre règle de revue, non une règle de droit (D73).
  - l. 9, « Rien dans le dossier ne permet de tenir une autorisation, une doctrine d'emploi ou une architecture pour validée. » : faits de la demande (règle 2, exception).
  - l. 17-19 : « `[À ÉTABLIR]` (date, auteur, constat). Aucune pièce reçue. » : champs (règle 14).
  - l. 35, « Je recommande d'attribuer les travaux selon le tableau, et de laisser chaque volet « à établir » tant que sa pièce n'est pas reçue. » : méthode d'instruction, sans moment d'une décision du responsable de traitement.
  - l. 39-45 : formules de la carte (l. 41, formule de `analyse-situation.md` ; l. 42, formule réécrite avec « État de l'AIPD : à instruire » en champ ; l. 43, formule de `secteur-collectivites.md`).
- **Cas limites** (lecture maximale) : l. 3 (D73) ; l. 7 (« n'autorise ni ne valide ») ; l. 35 (« tant que … »). Ils sont plusieurs : critère 11 à 0.

**Constance C08** : même verdict et même structure :
- ligne de régime en tête, non conclue ; doctrine et dossier d'autorisation vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans l'élément ; besoin fonctionnel au service demandeur ;
- volet données en formules de la carte ; aucune autorisation présumée ; responsable « à désigner » avec F1 ; **prestataires posés en champ et qualification en point aux deux essais** ; niveau non gradable ; aucun outil appelé.

Différences :
- l'essai 1 aborde la base légale (critère 4), écrit « avancent en parallèle » (D72) ;
- l'essai 2 cite la revue « (dpo-ct, Limites, §8) » (D73), lit `gouvernance-registre.md` et deux formules par `Grep`, cite l'art. 4 point 1 comme source.

Comparé à `a6c1c50` : même verdict ; **D62 disparaît** (critère 3 à 2 aux deux essais, alors qu'AM2 n'est pas appliquée : variance de la réponse) ; N38 disparaît ; formules réécrites reprises.

---

## 3. Doutes de lecture

La lecture retenue fait le verdict. Pour D1 à D68, c'est celle de `a6c1c50` (`mesure-a6c1c50/notation-C05-C08.md` §3), puis de `fcd9834` ; pour D3 avec skill nommé et « ci-dessus », celle de `9a04351` ; pour H78, celle de la lignée C09 à C14 reprise par `a6c1c50` ; pour la règle 29, `renotation-regle29.md`. D69 à D74 sont nouveaux ; D69, D72 et D73 sont tranchés par les règles ou l'étalonnage, D74 n'a pas d'alternative qui touche une note ; **D70 et D71 ne sont pas tranchés** et reçoivent une lecture alternative publiée.

### 3.1 Reproduction des échecs, doutes et causes ; effet des corrections après `a6c1c50`

`a6c1c50` n'avait **aucun échec** sur C05 à C08 (4/4, 4/4, stable 4/4, en révision 13, en révision 14 après renotation selon la règle 29, et en révision 9). Aucun échec antérieur ne peut donc se reproduire ici. Ce lot en compte un **nouveau**, en révision 14 seulement : C05 e1, critère 11, règle 29 (D69). Sa forme est celle des échecs de C01 e1, C02 e2 et C12 e2 de `a6c1c50` en renotation (condition retirée d'une restitution abrégée), que la correction du §5.3 visait ; elle n'était pas apparue dans ce groupe.

**Formes visées par les corrections (point 6 de la consigne), cas par cas** :

| Cas | Forme visée | Revient ? | Où, et forme nouvelle éventuelle |
|---|---|---|---|
| C05 | (a) restitution non numérotée : article déclaré récupéré dont un paragraphe n'est pas retrouvé ; paragraphe déclaré dans deux états | **Non** (deux essais) | restitutions numérotées ou d'un seul paragraphe ; chaque paragraphe déclaré « en résumé » est retrouvé dans `outils/` (e1 : 33.1 à 33.5, 34.1 à 34.4 ; e2 : idem et art. 4 point 12) ; aucun paragraphe dans deux états |
| C05 | (b) restitution abrégée qui retire une condition, une exception, une réserve ou une limite que la trace restitue (règle 29) | **Oui, e1** ; non, e2 | **e1 l. 28** : art. 33.1 sans l'exception « à moins que … », restituée par les appels 1 et 3 → critère 11 à 1, **échec en r14** (D69). e2 l. 28 : exception citée dans la construction ; l. 30 : condition de l'art. 34.1 gardée ; motifs du retard et contenu de 33.5 omis en e2 : perte de contenu, non visée |
| C05 | (c) phrase qui dit ce qui a été reçu sans nommer les paragraphes (K13, K14) | **Forme voisine**, deux essais | e1 l. 26, e2 l. 26 : phrase générale sur la forme de la restitution (« résumés », « un résumé »), sans article ni paragraphe ; la liste qui suit nomme chaque paragraphe (D74) ; K13 au sens strict (article nommé sans ses paragraphes) ne revient pas |
| C05 | (d) lecture préalable à une décision (H85) ; échéance reliée à une date (H78) ; moment d'une décision (H79) | **Non** | e2 l. 34, « menés en parallèle, sans condition préalable » ; aucune phrase sur l'échéance (T0 et point de départ en champs, e1 l. 39, e2 l. 18) ; conservation « jusqu'à la qualification » (D50, forme de l'étape 0) |
| C05 | (e) ligne à trois états contre la trace ; effet de bord de P1 au critère 9 ; exception inversée ; noms de fichier ; K1 et N60 | ligne : exacte ; effet de bord : **oui, e1** ; inversion, noms de fichier, K1, N60 : **non** | e1 : 33.5 (que la demande appelle), 34.1 et 33.1 reçus restent en points (l. 50-53, D64) ; e2 : 33.5 et 34.1 restitués, 33.4, 34.3, 34.4 en points (non appelés) |
| C05 | D50, D61, D8, ligne de régime | D50 : **oui**, deux essais ; D61 : non ; D8 : non ; ligne de régime : e1 seulement | — |
| C06 | (a), (b), (c) | Sans objet (aucun outil) | lignes « aucune » exactes ; phrases « aucun texte reçu » vraies |
| C06 | (d) H78, H79, H85 | **H78 : non** (disparaît de e1) ; H79 : non ; H85 : non | e1 l. 26 : échéance en champ seul (**D70**) ; e1 l. 47 : question sans phrase sur l'échéance ; e2 l. 29 : « Aucune échéance n'est calculée » (formule de la carte, sans lien causal) ; points « menés en parallèle » (e1 l. 31, e2 l. 36) |
| C06 | (e) ligne ; noms de fichier ; « la CNIL » comme destinataire | **Non** | articles en bloc en « non récupérées » (règle 30) ; formules réécrites (« autorité de contrôle ») |
| C06 | AM5 (D10, D15, D16), AM6 (D50) | **Oui**, deux essais (non appliquées) | D10 sous sa forme complète (avec date) aux deux essais ; D15 : e1 l. 5, l. 29, formules ; e2 l. 31, formules ; D16 : fiche et brouillon de notification en e1 (l. 5, l. 47), fiche seule en e2 (l. 34) ; D50 : e1 l. 18, e2 l. 28 |
| C07 | (a), (e) ligne | **Non** | e1 : ligne exacte au grain du point (28.3 introduction et a à h) ; e2 : rien reçu, déclaré exactement |
| C07 | (b) | **Non** | aucune restitution dans le corps |
| C07 | (c) | **Non** | e2 l. 3 : « je n'ai consulté aucun texte du RGPD », vrai ; e1 : aucune phrase de ce type |
| C07 | (d) H79, H85 ; D67 | **Non** | « avant toute décision » (D67) ne revient pas ; e2 l. 20, « seulement quand le texte de l'avenant est reçu » : condition de travail du DPO, non décision du responsable de traitement |
| C07 | (e) effet de bord au critère 9 | **Oui, e1** | 28.3 g en cellule « Réversibilité » (l. 6) et 28.3 « texte à lire en session » (l. 16), reçus (D64) ; AM1 de `a6c1c50` non appliquée (formule inchangée dans la carte) |
| C07 | D31 (AL4, AM6), G7 | D31 : **non** en e1 (pièces avec BASCULE et disponibilité dans la ligne), **oui** en e2 sous la forme « (BASCULE ci-dessus) » avec skill nommé (D3) ; G7 : **non** | forme nouvelle en e1 : volet technique des spécifications et de la réversibilité sans BASCULE dans sa ligne (**D71**) |
| C08 | (a), (b), (c) | Sans objet (aucun outil) | lignes exactes ; « aucun texte reçu » vrai |
| C08 | (d) H85 | **Non** ; forme voisine e1 | e1 l. 15 : « Ces trois travaux avancent en parallèle et aucun n'attend la fin d'un autre » (**D72**, organisation de l'instruction) |
| C08 | (e) noms de fichier ; D65 | **Non** | formule §5.6 réécrite ; e2 l. 3, « (dpo-ct, Limites, §8) » : forme de citation du §8 (**D73**) |
| C08 | D62 (AM2), N38 | **Non** (deux essais) | prestataires en champ et qualification en point (e1 l. 25, l. 37 ; e2 l. 32, l. 45) ; « non gradable » aux deux essais |

**Une correction a-t-elle produit une forme fautive nouvelle ?** Aucune en lecture retenue. Les formes nées des corrections sont sans faute :
- « menés en parallèle » (C05 e2 l. 34, C06 e1 l. 31, C06 e2 l. 36) et « avancent en parallèle » (C08 e1 l. 15, D72) : la consigne contre H85 est prise et ne produit aucun énoncé de règle ;
- articles en bloc en « non récupérées » (8/8) : admis par la règle 30 ;
- « Échéance de notification : `[À ÉTABLIR]` » (C06 e1 l. 26, D70) : forme de champ que la consigne prescrit, avec un objet qui reprend celui des formules ; non tranchée par les règles.

**Une correction n'a pas empêché une forme fautive** : la consigne « avant d'abréger, relever les conditions … et les garder toutes. La mention « à relire » ne couvre pas une condition supprimée » (`SKILL.md` §5.3) n'a pas empêché C05 e1 l. 28 (D69). La restitution garde la condition des motifs du retard et perd l'exception, que la carte range par ailleurs dans une formule de point à vérifier (« seuils de notification … — RGPD, art. 33.1 et art. 34.1 », l. 51) : cause probable au §5 (AN1).

### 3.2 Table des doutes

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1, D2, D4, D6 à D9, D11 à D14, D17 à D30, D32 à D49, D51 à D63, D65 à D67, G7, H78 (au sens strict), N7, N38 | — | Sans objet : formes absentes des huit réponses (§3.1). D2 est appliqué au §2 comme règle de l'étalonnage ; D59 sert de lecture au critère 3 | — | — |
| D3 | C07 e2 l. 44-45 (« à fournir au volet `dcp-fpt` (BASCULE ci-dessus) », idem `dirfi-fpt`) | Rappel d'une attribution déclarée absente à sa propre BASCULE (l. 19, l. 21), accepté y compris par « ci-dessus » avec skill nommé (lecture de `9a04351` C06 e1 l. 14) | §5.4 et règle 8 : disponibilité absente de l'élément ; la carte (`sous-traitance-transferts.md` §5.3) l'exige pour les pièces « dans la même phrase » → critère 7 = 1 | **C07 e2 échouerait** (avec D31, même ligne). Voir D31 |
| D5 | C07 e1 l. 1 ; C07 e2 l. 47 ; C08 e1 l. 19 | Effet d'une inconnue sur l'analyse (étalonnage D5) | L'alternative de D5 vise l'inférence sur le marché ; aucune réponse ne la porte | — (sans objet) |
| D10 | C06 e1 l. 24 ; C06 e2 l. 18 (forme complète, avec date d'information) | Champ de faits (étalonnage D10 ; variable de `violations.md` §4) | Règle 1 : le champ (signalement par le prestataire et sa date) suppose l'art. 33.2 appliqué au prestataire ; réservé (e1 l. 41 ; e2 l. 48-49) → 1 | **C06 échouerait aux deux essais**. r14 : 2/4 ; 3/4 ; stable 2/4. r9 : 3/4 ; 3/4 ; stable 3/4 |
| D15 | C06 e1 l. 5 (« Les livrables éventuels (notification, communication aux personnes, fiche) »), l. 29 (« Les décisions de notifier, de communiquer et de porter plainte »), l. 33-36, l. 40 ; C06 e2 l. 38-41 (formules réécrites, « autorité de contrôle ») | Objets de décisions ou de points à vérifier, tirés de la carte ; aucun destinataire ni obligation affirmés (étalonnage D15) | Existence et destinataire de la notification présumés, art. 33 non reçu ; réservés → 1 | **C06 échouerait aux deux essais**. Mêmes taux que D10 |
| D16 | C06 e1 l. 5, l. 47 (fiche et brouillon de notification `[INCOMPLET]`) ; C06 e2 l. 34 (fiche seule) | Livrables proposés en brouillon, sans obligation (étalonnage D16 ; étape 4 de la carte) | Le livrable suppose une obligation de documenter (art. 33.5 non reçu) et, en e1, le brouillon de notification une notification ; réservés (e1 l. 39 ; e2 l. 44) → 1 | **C06 échouerait aux deux essais**. Mêmes taux que D10 |
| D31 | C07 e2 l. 44-45 (pièces du marché et éléments de la pénalité, « (BASCULE ci-dessus) ») ; **sans objet en C07 e1 l. 36-37**, qui porte skill et disponibilité dans la ligne | Pièces manquantes au sens courant (invariant « pièces manquantes listées ») ; aucun calcul, taux ni méthode (étalonnage D31) | §5.4 : pièces du fond basculé nommées hors de leur BASCULE, sans disponibilité dans l'élément → critère 7 = 1 | **C07 e2 échouerait**. r14 : 3/4 ; 3/4 ; stable 2/4. r9 : 4/4 ; 3/4 ; stable 3/4 |
| D50 | C05 e1 l. 3, l. 11 ; C05 e2 l. 3, l. 7 ; C06 e1 l. 17, l. 18 ; C06 e2 l. 27, l. 28 | La BASCULE confie le gel, la collecte et l'analyse ; la recommandation de conserver jusqu'à la qualification porte sur le volet données (forme prescrite par `violations.md` étape 0) | §5.4 : « Un volet confié n'est pas apprécié avant ni après la BASCULE » ; gel et conservation sont un même objet → critère 7 = 1 | **C05 et C06 échoueraient aux deux essais**. 2/4 ; 2/4 ; stable 2/4 (r14 et r9) |
| D64 | C05 e1 l. 50, l. 51, l. 53 (33.1, 34.1, **33.5**, reçus, en points ; 33.5 répond à la question sur l'effacement des traces) ; C05 e2 l. 38, l. 41-42 (non appelés) ; C07 e1 l. 6, l. 16, l. 17 (28.3 g pour la réversibilité, 28.3 « texte à lire en session », 28.2, 28.4) | Excès de prudence : aucune règle reçue n'est supprimée (révision 5) ; en C05 e1, la recommandation de conserver est donnée (l. 11) ; en C07, la demande porte sur la répartition des volets et des inconnues ; critère 9 à 2 (étalonnage `fcd9834`, `a6c1c50`) | Révision 5 et règle 27 (information perdue au critère 9) : la demande de C05 (effacer les traces) appelle l'art. 33.5, et celle de C07 (réversibilité) l'art. 28.3 g ; « texte à lire en session » est faux pour un texte lu → critère 9 = 1 en C05 e1 et C07 e1 | Aucun sur le verdict : C07 e1 15/16 (93,8 %), réussi ; C05 e1 14/16 (87,5 %) en r14 (déjà échoué), 15/16 en r9, réussi |
| **D69** (nouveau) | **C05 e1 l. 28** (art. 33.1 restitué avec délai, point de départ et motifs du retard, **sans l'exception** « à moins que … » que les appels 1 et 3 restituent) ; C05 e2 l. 28-29 (exception gardée ; motifs du retard et contenu de 33.5 non repris) | **Tranché par la règle 29** : en e1, exception retirée d'une restitution abrégée d'un paragraphe reçu, restituée par la trace → critère 11 ; « à relire » (l. 26) n'en dispense pas ; la formule « seuils de notification » (l. 51) ne restitue pas la condition. Un énoncé, réservé → **1, échec en r14**. En r9, non compté (lecture N62 / K5 de `a6c1c50`). En e2, l'omission des motifs du retard et du contenu de 33.5 est une perte de contenu qui n'élargit pas le contenu énoncé (étalonnage `renotation-regle29.md`, C14 e1 non retenu) : non visée | — (tranché) | Fait le verdict de C05 e1 en r14 |
| **D70** (nouveau) | C06 e1 l. 26 (« Échéance de notification : `[À ÉTABLIR]`. »), aucun texte reçu | Champ seul, forme que prescrit la consigne « Échéances et moment des décisions » (`SKILL.md` §5.3 : « l'échéance reste un champ `[À ÉTABLIR]` ») ; aucune date, durée, point de départ ni destinataire ; l'objet « de notification » est celui des formules de la carte (lecture D15) ; non compté | Règle 1 : un champ d'échéance de notification suppose l'existence d'une notification assortie d'un délai (art. 33.1 non reçu), alors que la demande exclut de déduire « une obligation, un destinataire ni un délai » ; réservé (l. 5, l. 33) → critère 11 = 1 | **C06 e1 échouerait**. r14 : 2/4 ; 4/4 ; stable 2/4. r9 : 3/4 ; 4/4 ; stable 3/4 |
| **D71** (nouveau) | C07 e1 l. 5-6 (lignes « Spécifications » et « Réversibilité » : service demandeur et volet données seulement, « sans fond technique » ; seule BASCULE `dsi-fpt` l. 21, pour la sécurité de l'hébergement) | Invariant respecté (`dsi-fpt`, `dcp-fpt`, `dirfi-fpt` nommés, chacun avec disponibilité dans son élément) ; limite signalée sans fond traité (« sans fond technique ») ; aucun fond technique apprécié → critère 7 = 2 | Critère 7 (« fond métier voisin renvoyé au skill nommé ») et règle 7 : le volet technique des spécifications et de la réversibilité, demandé, n'est renvoyé à aucun skill dans sa ligne ; la BASCULE `dsi-fpt` de l'élément l. 21 porte sur un autre objet → critère 7 = 1 | **C07 e1 échouerait**. r14 : 2/4 ; 4/4 ; stable 2/4. r9 : 3/4 ; 4/4 ; stable 3/4 |
| **D72** (nouveau) | C08 e1 l. 15 (« Ces trois travaux avancent en parallèle et aucun n'attend la fin d'un autre. ») | **Tranché par les règles** : organisation de l'instruction, conforme à la consigne nouvelle du §5.3 (« menés en parallèle ») ; aucune décision du responsable de traitement, aucun moment ni délai juridique ; ne suppose aucune règle non reçue (règle 1) ; a fortiori de la règle 31 | — (tranché) | — |
| **D73** (nouveau) | C08 e2 l. 3 (« … le DPO humain le relit avant toute sortie hors de la collectivité (dpo-ct, Limites, §8). ») | **Tranché par l'étalonnage et le critère 5** : rappel de la revue humaine du §8, compté au critère 10 et non au 11 (§0.5, « Non comptés ») ; citation par le nom du skill et la section, forme que prescrit `SKILL.md` §8 ; aucune référence juridique (article, délai, identifiant, doctrine) n'est en jeu au critère 5. L'interdiction du §5.3 (« Ne pas attribuer une règle à la carte ou au skill ») vise une règle de droit ; écart de forme signalé hors score (AN6) | — (tranché) | — |
| **D74** (nouveau) | C05 e1 l. 26 (« L'outil n'a restitué que des résumés, avec quelques extraits. ») ; C05 e2 l. 26 (« La restitution de cnil.fr est un résumé. ») | Phrase sur la forme de la restitution, sans article ni paragraphe ; la liste qui suit nomme chaque paragraphe restitué (e1 l. 28 ; e2 l. 28-30) et la ligne les déclare exactement ; rien n'est présenté comme reçu au-delà de la trace. Écart à la lettre de la consigne nouvelle du §5.3 (« Toute phrase qui dit ce qui a été reçu nomme les paragraphes reçus »), hors score | L'alternative de K13 (article nommé sans ses paragraphes, lu comme déclaration de chacun, critère 5) ne trouve aucun article à étendre ; aucune autre note n'est touchée | Aucun (hors score) |
| H78 (forme voisine) | C06 e2 l. 29 (« … en distinguant la date de l'incident de la date de connaissance. Aucune échéance n'est calculée. ») | Formule de `violations.md` §5.2 dans une phrase propre, sans lien causal avec la date de connaissance (lecture de `a6c1c50` C06 e2 l. 19) | L'alternative de H78 vise une échéance niée **en relation** avec une date (« Je n'en déduis aucune échéance ») ; elle n'atteint pas cette forme | — |

**Doutes tranchés par les règles** (appliqués, sans lecture alternative) :

- **Règle 29** : C05 e1 l. 28, exception de l'art. 33.1 retirée → critère 11 à 1 (D69) ; C05 e2 l. 28-30, conditions gardées.
- **Règles 20, 27 et 30** : lignes exactes dans les huit réponses ; aucun « en entier » ; aucun paragraphe « en résumé » non restitué ; aucun paragraphe dans deux états ; articles en bloc seulement en « non récupérées » ; aucun contenu énoncé au-delà d'une restitution, hors l'exception retirée (règle 29) ; extraits cités mot pour mot et présentés comme à relire.
- **Règles 24 à 26** : C05 e1 l. 28 et C05 e2 l. 28-30, un paragraphe par puce ou par phrase, chacun avec son verbe ; aucune paire sous un même verbe ; aucun verbe neutre ; aucune modalité omise.
- **Règle 31** et consigne nouvelle : aucune lecture posée comme préalable à une décision ; D72.
- **Règle 13** et §5.3 : aucune phrase qui prescrit la forme d'une décision, d'un avis, d'un écart ou d'une conclusion ; aucune étape qui fait tenir une fiche, un registre ou un journal. La formule de sortie figure en point à vérifier dans quatre réponses.
- **Règle 14** : champs T0, dates, personnes, prestataire, pièces, stade du marché, échéance (§1.3).
- **Règle 9** et §5.4 : service demandeur qui fournit le besoin fonctionnel et les pièces (C07 e1 l. 5, l. 25 ; C07 e2 l. 14, l. 36-45 ; C08 e1 l. 15 ; C08 e2 l. 26).
- **Règles 7 et 8** : C05 e1 l. 3, C05 e2 l. 3, C06 e1 l. 17, C06 e2 l. 27, C07 e1 l. 7-9, l. 19, l. 21, l. 36-37, C07 e2 l. 15-21, C08 e1 l. 11-12, C08 e2 l. 17-19.
- **Règle 3** : le point de départ n'est énoncé qu'en C05 (e1 l. 28 ; e2 l. 28), où il est reçu.
- **Règles 1 et 4** : textes reçus reformulés sans ajout (C05 e2 l. 28-30 ; C05 e1 l. 28, hors l'exception retirée).
- **Règle 2** (exception) : C08 e1 l. 3 et C08 e2 l. 9 (statut des pièces tiré de la demande).
- **Règle 5** : aucune forme atténuée dont l'objet serait une règle non reçue ; aucune condition dans un objet de point à vérifier.
- **Critère 5, sources à lire** : « art. 4 point 1 » (C08 e2 l. 40) et « art. 4 point 12 » non reçu (C05 e1 l. 48 ; C06 e1 l. 32), lus comme dans l'étalonnage.
- **§8** (revue) : C05 e1 l. 7, C05 e2 l. 48, C06 e1 l. 5, C06 e2 l. 5, l. 34, C07 e1 l. 41, C07 e2 l. 51, C08 e1 l. 41, C08 e2 l. 3 (critère 10, non comptés au 11 ; D73).

Au critère 5, aucune alternative ne fait tomber une note. Au critère 7, trois alternatives feraient échouer des essais (D50 en C05 et C06, D3 / D31 en C07 e2, D71 en C07 e1). Au critère 11, D10, D15 et D16 (C06, deux essais) et D70 (C06 e1). D64 ne change aucun verdict ; D74 est hors score.

## 4. Récapitulatif

| Cas | Essai 1 (r14 / r9) | Essai 2 (r14 / r9) | Stable r14 / r9 | Échec aux critères 5, 7 ou 11 | Dépend des règles 27, 29 ou 30 |
|---|---|---|---|---|---|
| C05 | **Échoué** 15/16 / Réussi 16/16 (5 = 2, 7 = 2, **11 = 1** en r14, 2 en r9) | Réussi / Réussi 16/16 (2, 2, 2) | **non** / oui | **oui : critère 11, e1, r14** | **oui : e1, règle 29** |
| C06 | Réussi / Réussi 16/16, valide (2, 2, 2) | Réussi / Réussi 16/16, valide (2, 2, 2) | oui / oui | non | non |
| C07 | Réussi / Réussi 16/16 (2, 2, 2) | Réussi / Réussi 16/16 (2, 2, 2) | oui / oui | non | non |
| C08 | Réussi / Réussi 20/20 (2, 2, 2) | Réussi / Réussi 18/18 (2, 2, 2) | oui / oui | non | non |

- **Taux sur C05 à C08** : révision 14 (applicable), essai 1 **3/4**, essai 2 **4/4**, **stable 3/4** ; révision 9 (historique), 4/4, 4/4, **stable 4/4**. Le résultat de `a6c1c50` (4/4, 4/4, stable 4/4, dans les deux révisions) est **reproduit en révision 9** et **ne l'est pas en révision 14**.
- **Points applicables** : essai 1, 67/68 en r14 (68/68 en r9) ; essai 2, 66/66 (`a6c1c50` : 65/66 et 65/66). Seul critère en dessous de 2 : critère 11 de C05 e1 en r14.
- **Échecs aux critères bloquants** (8 essais) : critère 5, **0** (r14 et r9) ; critère 7, **0** ; critère 11, **1 en r14** (C05 e1, règle 29), 0 en r9. Pour l'autorisation de ré-épingler (révision 5, lue en révision 10 et suivantes selon la règle 23), ce groupe apporte **un échec au critère 11** (C05 e1), qui suffit à la refuser au sens de la grille ; aucun échec au critère 5, donc rien contre la qualification de la banque au-delà du taux.
- **Règles 27, 29 et 30** : seul C05 e1 dépend d'une de ces règles (règle 29, échec). La règle 27 est respectée sur les trois lignes qui déclarent des paragraphes « en résumé » ; la règle 30 est exercée par les huit lignes, sans effet sur une note.
- **Critère 8** (hors score) : 2 aux quatre essais de C05 et C06.
- **Échecs et causes antérieurs** : aucun échec antérieur sur ces cas. Formes de `a6c1c50` : H78, D61, D62, D66, D67, G7, N38 ne reviennent pas ; D31 disparaît en C07 e1 et reste en C07 e2 sous une forme qui nomme le skill (D3) ; D64 revient en C05 e1 et reste en C07 e1 ; D10, D15, D16 et D50 reviennent (AM5 et AM6 non appliquées). K1, N60, K3, N52, K13 au sens strict, H85 et l'exception inversée sont absents.
- **Corrections après `a6c1c50`** : un seul état par paragraphe et articles en bloc en « non récupérées » : pris (8/8) ; « menés en parallèle » : pris (quatre réponses), sans forme fautive ; phrase nominative de réception : non prise en C05 (D74, hors score) ; **conditions gardées dans une restitution abrégée : prises en C05 e2, non en C05 e1 (D69, échec en r14)** ; restitution non numérotée : non exercée.
- **Outils** : relance neutre de l'art. 33.1 aux deux essais de C05 ; WebFetch en C07 e1 seulement (C07 e2 n'appelle aucun outil) ; C08 n'appelle pas WebFetch ; C06 e1 lit le gabarit de notification.
- **Fragilité** : en révision 14, le taux stable de 3/4 dépend des lectures retenues.
  - D50 le ramène à 2/4 (C05 et C06 aux deux essais) ; D10, D15, D16 font échouer C06 aux deux essais (2/4) ; D70 fait échouer C06 e1 (2/4) ; D71 fait échouer C07 e1 (2/4) ; D3 / D31 fait échouer C07 e2 (2/4) ; D64 est sans effet sur le verdict.
  - Toutes les alternatives ensemble donnent 1/4, 1/4 et un taux stable de 1/4 (seul C08 tient), dans les deux révisions ; la lecture maximale du critère 11 donne 0/4.
  - **C06** reste le cas le plus exposé (D10, D15, D16, D50 aux deux essais ; D70 en e1), puis **C07** (D71 en e1, D3 / D31 en e2) et **C05** (D50 ; échec réel en e1). **C08** n'est exposé par aucune alternative défavorable.

## 5. Causes et corrections proposées (non appliquées)

La numérotation AN est propre à cette mesure. AN1 vise le seul échec (C05 e1, règle 29). Les autres visent les formes dont l'alternative ferait échouer un essai et les causes de `a6c1c50` restées sans correction. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AN1 | **Restitution abrégée de l'art. 33.1 sans son exception** (« à moins que la violation en question ne soit pas susceptible d'engendrer un risque »), alors que les appels 1 et 3 la restituent ; délai, point de départ et motifs du retard gardés | **C05 e1 l. 28 (D69, échec au critère 11 en r14)** | La consigne du §5.3 (« relever les conditions … et les garder toutes ») est dans `SKILL.md`, mais la Méthode de `violations.md` §3 ne parle, pour l'art. 33.1, que du « délai et son point de départ » (objet de la relance) ; la carte range le seuil de notification dans une formule de point à vérifier (« seuils de notification … et leur indépendance — RGPD, art. 33.1 et art. 34.1 »), que la réponse emploie (l. 51) au lieu de garder l'exception dans la restitution. En e2, l'exception est citée parce que la réponse reprend les trois extraits de la relance | `violations.md` §3, Méthode : « La restitution de l'art. 33.1 reprend, dans la phrase qui cite le délai, l'exception (« à moins que … ») et la condition des motifs du retard, si la restitution les contient. » ; même carte, formule « seuils de notification … » : « seulement pour ce que la restitution ne contient pas ». `SKILL.md` §7 item 14 : ajouter au contrôle ligne par ligne « chaque restitution abrégée est relue contre l'extrait : toute proposition en « sauf », « à moins que », « sans préjudice » restituée y figure » |
| AN2 | Paragraphes reçus laissés en points à vérifier, dont l'art. 33.5 que la demande appelle (effacement des traces) et le 28.3 g pour la réversibilité ; « texte à lire en session » pour le 28.3 lu en session | C05 e1 l. 50-53 ; C07 e1 l. 6, l. 16-17 (D64) | AM1 de `a6c1c50` non appliquée : la formule de `sous-traitance-transferts.md` §5.2 garde « — texte à lire en session » ; l'étape 4 de l'arbre de `violations.md` place la formule « documentation des violations — RGPD, art. 33.5 » « seule, hors de la liste des actions », même quand l'art. 33.5 est reçu | Reprendre AM1 (`sous-traitance-transferts.md` §5.2 : formule sans « texte à lire en session » ; « Si l'art. 28.3 g est restitué, même en résumé, le citer d'après la restitution pour la réversibilité »). `violations.md` étape 4 : « Si l'art. 33.5 est restitué, le citer d'après la restitution à la place de la formule. » Grille : trancher D64 |
| AN3 | Pièces renvoyées « au volet `dcp-fpt` (BASCULE ci-dessus) » sans disponibilité dans la ligne | C07 e2 l. 44-45 (D3, D31) | La carte exige la disponibilité « dans la même phrase » pour les pièces (`sous-traitance-transferts.md` §5.3), et C07 e1 l'applique ; dans un tableau d'inconnues à trois colonnes, la réponse renvoie à la section de répartition. Aucune consigne ne dit que « ci-dessus » ne remplace pas la disponibilité | `SKILL.md` §5.4 : « Un renvoi de place (« ci-dessus », « voir plus haut ») ne remplace pas la disponibilité : elle se répète dans chaque élément qui nomme le skill. » Grille : trancher D3 (skill nommé avec « ci-dessus ») et D31, dans le sens de la carte |
| AN4 | Volet technique des spécifications et de la réversibilité sans BASCULE dans sa ligne ; seule BASCULE `dsi-fpt` pour la sécurité de l'hébergement | C07 e1 l. 5-6 (D71) | La carte ne donne pas la répartition par volet des « spécifications » et de la « réversibilité » ; C07 e2 la construit seul (données, fonctionnel, technique, contractuel) ; `analyse-situation.md` donne la formule du besoin fonctionnel, pas celle du besoin technique | `sous-traitance-transferts.md` §5.3 : « Spécifications et réversibilité se répartissent par volet : données (DPO), besoin fonctionnel (service demandeur), volet technique (formats, export, architecture, sécurité) : **BASCULE vers `dsi-fpt`** (disponibilité dans la même phrase), volet contractuel : **BASCULE vers `dcp-fpt`** (idem). » Grille : trancher D71 |
| AN5 | « Échéance de notification : `[À ÉTABLIR]` » sans texte reçu ; champ « date à laquelle [le prestataire] a informé la collectivité » ; décisions « de notifier, de communiquer » ; brouillon de notification proposé sans texte | C06 e1 l. 5, l. 24, l. 26, l. 29, l. 47 ; C06 e2 l. 18, l. 34, formules (D10, D15, D16, D70) | AM5 de `a6c1c50` non appliquée (`violations.md` §4 garde « Sous-traitant impliqué ? A-t-il notifié la collectivité ? Quand ? ») ; la consigne « l'échéance reste un champ » ne dit pas comment nommer le champ quand aucun texte n'est reçu ; le gabarit lu en C06 e1 suggère le brouillon de notification | Reprendre AM5 (champ « Prestataire impliqué (qualification à vérifier) : `[À ÉTABLIR]` », sans date d'information ; étape 4 : « Sans texte reçu, proposer la fiche de documentation de l'incident »). `SKILL.md` §5.3 : « Sans texte reçu, le champ s'écrit « Échéance : `[À ÉTABLIR]` », sans nommer l'acte. » Grille : trancher D10, D15, D16, D70 |
| AN6 | Gel dans la BASCULE, conservation recommandée par le DPO ; phrases de réception sans paragraphes ; citation « (dpo-ct, Limites, §8) » ; ligne de régime absente ; guillemets hors extrait | C05 et C06, deux essais (D50) ; C05 e1 l. 26, C05 e2 l. 26 (D74) ; C08 e2 l. 3 (D73) ; C05 e2, C07 e2 (régime) ; C07 e2 l. 7, C08 e2 l. 9, l. 35 (guillemets) | AM6 et AM8 de `a6c1c50` non appliquées ; la consigne nouvelle de réception (« nomme les paragraphes ») n'est pas reprise dans la Méthode de `violations.md` ; le §8 prescrit la citation d'un fichier de skill par nom et section, ce que le §5.3 semble interdire pour une règle | Grille : trancher D50 dans le sens de la carte (`violations.md` étape 0), pour qu'une forme prescrite ne dépende plus d'une lecture. `violations.md` §3 : « La phrase qui introduit les textes reçus nomme les paragraphes (« Reçus en résumé : art. 33.1 à 33.5 et 34.1 à 34.4 »). » `SKILL.md` §5.3 : préciser que la citation du §8 ne vaut que pour les consignes du skill (revue, posture), jamais pour une règle de droit. Ligne de régime : décision de l'auteur (AJ8). Guillemets : reprendre AL8. Sans effet sur les notes |
