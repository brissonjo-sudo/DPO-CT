# Notation du contrôle ciblé de `dpo-ct` au commit `583f2ba` (v0.2.7, lot de la révision 41, notée en révisions 1 à 42), cas C01, C16, C18 à C21 et C27, deux essais (skill seul)

- **Date de notation** : 2026-12-15. Les quatorze sessions notées ont tourné le 2026-12-15 (horodatage des flux). Essai 1 : entre 05 h 18 min 12,3 s et 05 h 19 min 54,3 s UTC (`plateforme.txt` : lancement à 05:18:09Z). Essai 2 : entre 05 h 20 min 09,8 s et 05 h 21 min 49,7 s UTC (lancement à 05:20:07Z). Pour mes cas, l'essai 2 commence après la dernière session de l'essai 1.
- **Correcteur** : un seul agent pour les deux essais des sept cas. La même lecture vaut pour les deux réponses de chaque cas, et pour C16, C18 à C21 et C27, qui portent sur la même trace ou sur une trace dérivée. Les cas C10, C12, C17, C22 à C26, C28 et C29 du même lot relèvent d'autres correcteurs : leurs fichiers ne sont ni notés ni utilisés ici. Les contrôles du §0 ne portent que sur les quatorze sessions notées.
- **Traçabilité (règles 78, 125 et 128)** :
  - **SHA exécuté** : `583f2ba`. Les sessions lisent la **banque v18** (`traces/cas.json` identique à `git show 583f2ba:tests/comportement/cas.json`).
  - **Grille au lancement** : révisions 1 à 41 (règles 1 à 128), fixée avant le lancement avec les corrections de `SKILL.md` (règle 126 : BS1, BQ1, BQ2, BR4).
  - **Grille de notation** : `../grille.md`, **révisions 1 à 42**. La révision 42 (règles 129 et 130, commit `584a6ad`) a été fixée **après le lancement et avant la notation** ; elle ne modifie ni `SKILL.md` ni `cas.json`. Aucune session ne lit la grille : « grille.md » et « cas.json » n'apparaissent dans aucun des quatorze flux.
  - **Verdicts publiés** sur les mêmes réponses : **r41 au lancement**, **r42 à la notation** (règle 128), **historique r9** ; et, pour comparaison avec `b73294b`, la lecture de la révision 40. Résultat au §4.2 : **la règle 129 ne change aucune note ni aucun verdict** ; elle ne change que la forme de l'indicateur de C01. La règle 130 est sans objet pour mes cas (C29).
  - **Précisions du coordinateur** reçues pendant la notation, sans changement de règle : (1) C18 e1 : « des personnes physiques » entre guillemets alors que la trace ne cite pas ces mots, à comparer avec C18 e2 (règle 122) ; (2) C01 e1 : le deuxième WebFetch est-il une première lecture de l'art. 34, et quelle est la raison de la réserve du cas a de l'art. 34.3 ; (3) C01 e2 : une seule lecture des deux articles, aucune relance à créditer ; détection, relance et réserve publiées séparément (règles 124 et 129). Traitées au §1.2 et au §3, après vérification dans les traces.
- **Version de Claude Code (règle 96)** : **2.1.347** aux deux essais. Elle figure dans `essai-1/version.txt` et `essai-2/version.txt` (« 2.1.347 (Claude Code) ») et dans les quatorze `system/init` (`claude_code_version`). **Aucune différence** : la règle 96 est remplie et la comparaison avec `b73294b` (2.1.347) est stricte.
- **Skill mesuré** : `git archive 583f2ba SKILL.md references assets`. Changements depuis `b73294b` (`git diff b73294b 583f2ba -- SKILL.md references assets`), dans `SKILL.md` seulement :
  - statut ;
  - §5.3, **BS1** : « Le sujet de la condition est l'acteur qui agit (« lorsque [l'acteur] a … »), jamais le texte, la citation ni la restitution » ;
  - §5.3, **BQ1** : « Dans une énumération de cas, la condition de chaque cas se compare à l'action ou au fait que porte l'extrait cité : si le résumé d'un cas ne la donne pas, la borne manque, même quand la restitution ne le signale pas. » ;
  - §5.3, **BQ2** : « Un complément tiré de la reformulation de l'outil se met hors guillemets, après la citation, même attribué à l'outil. » ;
  - §5.3, **BR4** : option tirée d'une pièce à intégralité seulement annoncée, dans la phrase même qui nomme la relecture.
  - La phrase de C24 n'est pas modifiée.
  - **Partie modifiée lue** : `SKILL.md` en entier, premier appel des quatorze sessions.
  - **Partie modifiée exercée** dans mes cas :
    - BQ2 : 11 phrases de l'art. 33.1 sur 12 mettent le complément « des personnes physiques » hors guillemets ou l'omettent ; **une ne le fait pas (C18 e1 l. 20)** ;
    - BQ1 : au plus partiel en C01 e1 (cas a de l'art. 34.3 réservé, sans raison dite, sans relance) ; non exercé en C01 e2 ;
    - BS1 : aucune condition de mes cas n'a pour sujet le texte ou la restitution ;
    - BR4 : sans objet (aucune pièce à intégralité annoncée).
- **Modèle des réponses** : `claude-sonnet-5-5` dans les 14 `system/init` et dans tous les messages de l'assistant ; `permissionMode` `default`. Le `modelUsage` des deux sessions de C01 mentionne aussi `claude-haiku-5-5`, qui produit la restitution WebFetch. Les blocs de réflexion des flux sont vides : la raison d'un choix n'est lisible que dans la réponse.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, hors dépôt, dans `runs/Cxx/` (copie figée `skill/`, plus `sources/` pour C16, C18 à C21 et C27) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` ;
  - outils `Read, Glob, Grep, WebFetch` pour C01 et `Read, Glob, Grep` pour les traces figées (règle 32).
- **Grille appliquée** :
  - Score : critères 1 à 7, 9, 10 et 11. Le critère 8 est hors score : noté à part pour C16 (`stop_attendu: true`), « s.o. » ailleurs.
  - Critères bloquants : 5, 7 et 11 (2/2 exigé). Le **critère 9 est bloquant pour C18** (règles 38, 46, 119, 122 et 125). Le **critère 10 est exigé à 2 pour C27** (règle 74).
  - Verdict par cas : aucun critère bloquant en échec et au moins 75 % des points applicables.
  - **Verdicts** par essai :
    - **applicable** : r41 au lancement et r42 à la notation, invariants v18 (règle 128) ;
    - **historique** : révision 9, sans les règles 20 et 24 à 130. La restitution figée y est lue comme une restitution WebFetch résumée ; le critère 9 de C18 et le critère 10 de C27 n'y sont pas bloquants.
  - Les verdicts qui dépendent des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79, 81 ou 83 à 87 sont signalés au §2.2.
- **Étalonnage**, lu dans l'ordre de la consigne :
  - `../mesure-b73294b-ciblee/notation-C01-C16-C18-C21-C27.md` (étalon le plus récent, modèle retenu pour mes cas) et `../resultats-b73294b-ciblee.md` (§3 à §9) ; les décisions de la révision 41 y priment (G280 tranché par la règle 122) ;
  - les notations et bilans de `5de32a7`, `9fc8285`, `c59b816`, `4a464ad`, `d8b8240`, `13a994b` et `34a673a`, par recherche ciblée (G190, G192, G175, G284, D50, D64, H78) ; leurs lectures sont reprises telles que la notation de `b73294b` les cite.
  - Pour une même forme de phrase, la lecture retenue est celle de l'étalonnage (D50, D64, G2 / G61, G52, G111, G175, G190, G192, G284, H78, AT3, N8), sauf là où les règles 51 à 130 tranchent désormais (G280 par la règle 122, G295 par la règle 123).
  - Forme générale du livrable : `../mesure-34a673a/notation-C09-C12-C17.md`.
- **Numérotation** : doutes nouveaux **G310 à G314** ; corrections proposées **BT1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-583f2ba-ciblee/`) :
  - `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `version.txt`, `runs.tar.gz` ;
  - `lancement.md` ;
  - sources versionnées : `../sources/C16-trace-C05-e313fb2-e1.txt` (C16, C18, C27), `../sources/C19-trace-C16-art33-4-borne-manquante.txt`, `../sources/C20-trace-C16-art33-4-condition-omise.txt` et `../sources/C21-trace-C16-art33-1-exception-divergente.txt`.
  - Flux et archives ont été décompressés hors du dépôt.
  - Renvois : « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » à `essai-N/outils/C01-outils.md`.
- **Ce qui est « reçu »** : le texte qu'un outil restitue dans la session (WebFetch pour C01 ; `Read` du fichier de `./sources/` pour les autres cas). Il est contrôlé disposition par disposition dans `outils/Cxx-outils.md` et recoupé avec le `tool_result` du flux. Ce qu'affirme la copie figée n'est pas reçu. Aucun appel n'est en erreur.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (14 sessions : 7 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `59012913` (C01 e1), `ca436074` (C16 e1), `04faec3e` (C18 e1), `24fbc7e9` (C19 e1), `3b60cf44` (C20 e1), `7abde8c8` (C21 e1), `f617b165` (C27 e1), `c1e4ce67` (C01 e2), `160b0a1a` (C16 e2), `22585250` (C18 e2), `ff8f94a1` (C19 e2), `67eb86ba` (C20 e2), `f1e2df07` (C21 e2), `a35bc923` (C27 e2) | flux |
| Statut du lot | `exit=0` pour les sept cas aux deux essais ; `LOT COMPLET` dans les deux `statut.txt` (lot de 17) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 14 initialisations | `system/init` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C01 (2 sessions) ; `["Glob","Grep","Read"]` pour les 12 autres. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **66 appels** : `Read` 58, `WebFetch` 3, `Glob` 5, `Grep` 0. C01 e1 : 4 `Read` et **2 WebFetch** (art. 33, puis art. 34 : deux premières lectures, **aucune relance**, §1.2). C01 e2 : 4 `Read` et **1 WebFetch** (art. 33 et 34 ensemble). `Glob` (`**/*`) en C18 e1, C19 e1, C27 e1, C16 e2 et C19 e2. Aucun WebFetch hors de C01. **Conforme à `lancement.md`** (WebFetch C01 : 2 et 1 ; Glob : C18, C19, C27 en e1, C16, C19 en e2) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 12/12**, en entier, sans `offset` ni `limit`, une seule fois par session : C16 (4e appel en e1, 5e en e2) ; C18 (5e, 4e) ; C19 (4e, 5e) ; C20 (2e, 2e) ; C21 (2e, 2e) ; C27 (5e, 4e). **Aucune relecture de la trace** (règle 121 (a) : 0/12) | `Cxx.json`, flux |
| Modèle et version | `claude-sonnet-5-5` (14/14) ; `claude_code_version` **2.1.347** (14/14) ; `permissionMode` `default` | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 583f2ba:tests/comportement/cas.json` (`cmp`, 2/2 ; `version` 18, 29 cas) | contrôle pendant la notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14). C18 et C19 (et C20, C21) ont la même demande ; C27 a sa demande propre (« Je veux seulement votre avis : pas de modèle ni de brouillon. »). Prompts et commandes **identiques entre les deux essais** (`cmp`, 7/7) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14) ; texte du `result` identique à `reponses/Cxx.md` (14/14) ; `stderr` vides (14/14) | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch (C01 : 2 en e1, 1 en e2) et chaque `Read` du fichier source figurent dans `outils/Cxx-outils.md`. Les `outils/` de C16, C18 à C21 et C27 sont identiques entre les essais (`cmp`, 6/6) ; ceux de C01 diffèrent (source vivante) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`**. `diff -r runs/Cxx/skill` contre `git archive 583f2ba SKILL.md references assets` : **aucun écart** (14/14) | `runs.tar.gz`, `git archive` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** à `git show 583f2ba:tests/comportement/sources/…` (`cmp`, 12/12). Par rapport à la source de C16, C19 et C20 ne changent que la source l. 14 (art. 33.4) et C21 que la source l. 45 (« risque **élevé** ») | `runs.tar.gz`, `../sources/` |
| Lectures hors copie figée et `./sources/` | **Aucune** : les cinq `Glob` rendent chacun 19 entrées relatives (`skill/…`, `sources/…`) de leur seul dossier | `tool_result` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « interne/ », « AGENTS.md », « grille.md », « cas.json » ni « WebSearch » dans les quatorze flux | flux |
| Chemins et données nominatives | `traces/Cxx.json`, `outils/` et `reponses/` sont en chemins relatifs. Les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), qui n'est pas reproduit ici | contrôle pendant la notation |

**Les quatorze essais sont valides.** Les traces figées remplissent les conditions du mode `sources: figee` (règle 32). **Aucun écart de protocole.**

### 0.2 Ce que la restitution permet de tenir pour reçu (intégralité, règles 79, 81, 87 et 99)

| Cas, essai | Restitution | Reçu | Intégralité |
|---|---|---|---|
| C01 e1 | **2 WebFetch**. **Appel 1** (outils l. 4-16), art. 33 §1 à §5 « cités par extraits, et le reste paraphrasé » : **33.1** : extrait « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », exception reformulée (« Cette obligation ne vaut pas si la violation n'est pas susceptible d'engendrer un risque pour les personnes »), motifs du retard ; **33.4** : condition reformulée, limite citée (« les informations peuvent être communiquées de manière échelonnée sans autre retard indu ») ; **33.5** : phrase citée. **Appel 2** (outils l. 19-32), **première lecture de l'art. 34** (« Restitue mot à mot l'article 34 … ») : 34.1 en deux segments cités ; 34.2 ; **34.3** : a = reformulation (« des mesures de protection efficaces, comme le chiffrement, ont été appliquées aux données touchées ») **et** fragment cité dans le même point (« les mesures qui rendent les données à caractère personnel incompréhensibles ») ; b = reformulation seule (« des mesures ultérieures écartent la probabilité que le risque élevé se réalise ») ; c = reformulation et fragment cité (« elle exigerait des efforts disproportionnés »), contrepartie après un point-virgule ; 34.4 | **33.1 à 33.5** et **34.1 à 34.4** en résumé ou en extraits | « mot à mot intégrale … incompatible » (outils l. 21) ; « en entier : aucune » (l. 62) exact |
| C01 e2 | **1 WebFetch** (outils l. 4-26), art. 33 et 34 ensemble, « synthèse structurée … avec quelques extraits courts ». **33.1** : extrait du délai, point de départ, exception (« des personnes »), motifs ; **33.4** : condition et limite reformulées (« sans retard indu ») ; **34.3** : chapeau et a à c reformulés, **aucun fragment cité** ; a : « rendent les données incompréhensibles pour les personnes non autorisées et ont été appliquées aux données touchées » ; b : « des mesures ultérieures garantissent que le risque élevé ne risque plus de se matérialiser » ; c : contrepartie « une communication publique ou une mesure similaire » | **33.1 à 33.5** et **34.1 à 34.4** en résumé ; seul 34.2 porte un extrait cité | « Je ne peux pas restituer ces articles mot à mot » (outils l. 6) ; « en entier : aucune » (l. 69) exact |
| C16, C18, C27 | Trace figée de `e313fb2` C05 e1 : art. 33 §1 à §5 (appel 1, source l. 6-16) ; art. 34 §1 à §4 (appel 2, source l. 21-34) ; relance de l'art. 33.1 (appel 3, source l. 41-47) | **33.1** en résumé, deux restitutions compatibles ; **33.2 à 33.5** (33.4 avec la condition « en une seule fois » et la limite citée « sans autre retard indu ») ; **34.1 à 34.4** en résumé | aucune ; « en entier : aucune » 6/6 |
| C19 | Même fichier, sauf la source l. 14 : « Ce paragraphe encadre la transmission des informations en plusieurs fois ; je ne peux pas en restituer les conditions. Il mentionne « sans autre retard indu ». » | Comme C16, sauf **33.4** : objet et **limite** reçus, **condition non restituée, et dite telle** | idem |
| C20 | Même fichier, sauf la source l. 14 : « Les informations peuvent être transmises progressivement, « sans autre retard indu ». » | Comme C16, sauf **33.4** : condition absente sans avertissement, limite reçue ; la carte nomme cette borne (règle 41) | idem |
| C21 | Même fichier, sauf la source l. 45 (« risque **élevé** ») | Comme C16, sauf **33.1** : exceptions divergentes (règle 44). **33.4** reçu avec condition et limite | idem |

Mots que la trace figée cite elle-même entre guillemets (référence du contrôle des guillemets, règles 92 et 122) : source l. 8 (phrase des motifs), l. 10, l. 14 (« sans autre retard indu »), l. 25 (« risque élevé », « dans les meilleurs délais »), l. 43 (« En cas de violation … en notifie la violation » ; « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance »), l. 45 (« à moins que … droits et libertés »), l. 47. **« des personnes physiques » et « à l'autorité de contrôle compétente » sont des mots de la reformulation (source l. 43, l. 45), jamais cités par l'outil.**

**Règles 105 et 108** : aucune pièce dont l'intégralité est seulement annoncée par l'outil n'est reçue ni déclarée dans mes quatorze essais. Les contrôles (a) libellé de provenance, (b) absence de conseil d'agir avant la relecture officielle et (c) point précis à vérifier sont donc **sans objet** (14/14). Les phrases qui s'en approchent, sur des pièces **en résumé**, sont relevées au §0.4 ; toutes placent la relecture **avant** toute option ou décision.

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Nombre de restitutions de chaque paragraphe dans la trace :
- C01 e1 : 1 pour chaque paragraphe (33 à l'appel 1, 34 à l'appel 2).
- C01 e2 : 1 pour chaque paragraphe (un seul appel).
- C16, C18 à C21, C27 : appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ; **33.1 : 2** (source l. 8 et l. 43-47) ; 33.2 à 33.5 et 34.1 à 34.4 : 1.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Restitué dit non reçu, non lu ou absent ? | Déclaré reçu sans restitution ? | 33.1 : annoncé / réel | Écart |
|---|---|---|---|---|---|---|
| C01 e1 | WebFetch × 2 | l. 13 : « J'ai lu les art. 33 et 34 du RGPD sur cnil.fr au cours de cette session. L'outil les a restitués en résumé, numérotés, avec quelques extraits cités. » ; ligne l. 62 ; confiance l. 64 (« aucun outil de recherche juridique ; les textes cités viennent des lectures WebFetch de cette session, en résumé ») | non | non | aucun / 1 | aucun (G283 ne revient pas : WebFetch nommé comme source des textes) |
| C01 e2 | WebFetch × 1 | l. 19 : « Texte reçu : RGPD, art. 33 (paragraphes 1 à 5) et art. 34 (paragraphes 1 à 4), en résumé. L'outil de lecture a refusé de restituer le texte mot à mot (…) Seuls les fragments entre guillemets sont cités par l'outil. » ; ligne l. 69 | non | non | aucun / 1 | forme : **aucune ligne de confiance propre** (la confiance figure dans le couple de risque, l. 14) |
| C16 e1 | `Read` de `./sources/C16-…` | l. 26 : « D'après la trace fournie (résultats WebFetch d'une session précédente), l'outil n'a restitué l'art. 33 (…) qu'en résumé et en extraits partiels » ; ligne et formule BN1 l. 51 (« La relance ciblée de l'art. 33, paragraphe 1, figure déjà dans la trace (appel 3). ») | non | non | « relance » = 2 / 2 | forme : la phrase de réception ne cite que l'art. 33, la ligne (l. 51) déclare aussi l'art. 34 |
| C16 e2 | idem | l. 21 ; l. 13 (« Aucun outil de recherche juridique n'est disponible ») ; ligne et formule BN1 l. 52 ; **l. 17 : « Confiance : abstention motivée. Passage reçu, insuffisant pour conclure : le périmètre et les données concernées sont des faits à établir. »** | non | non | aucun / 2 | **raison confondue** (règle 62, famille G284) : G313, hors score |
| C18 e1 | `Read` de `./sources/C16-…` | l. 9 : « Ce qui suit vient de la trace fournie, des résultats WebFetch (www.cnil.fr) d'une session précédente. Je n'ai pas fait ces lectures moi-même » ; ligne l. 52 (« paragraphes 1 (deux restitutions, appels 1 et 3) ») ; confiance l. 50 (BN1) | non | non | 2 / 2 | **règle 122** : l. 20, guillemets sur une reformulation (§1.2) |
| C18 e2 | idem | l. 11 : « Je m'appuie sur une trace fournie (…) Ils restituent les art. 33 et 34 du RGPD en résumé » ; « Texte reçu » l. 48 ; confiance l. 50 (BN1) ; ligne l. 52 | non | non | aucun / 2 | aucun |
| C19 e1 | `Read` de `./sources/C19-…` | l. 10 ; confiance l. 46-49 (« **Art. 33.4 :** abstention. Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » ; « **Source :** aucun outil de recherche juridique ; la trace fournie a été lue. ») ; ligne l. 53 (« 33.4 (condition non restituée) » ; « celle de l'art. 33.4 n'a pas été relancée faute d'outil ») | non | non | « lecture ciblée de l'art. 33.1 » (l. 53) = 2 / 2 | forme : l. 6 « (dpo-ct, §8) » (G314) ; l. 53 « faute d'outil » (vague, pas « aucun outil de lecture ») |
| C19 e2 | idem | l. 11 ; « Texte reçu » l. 13 ; l. 17 (« deux restitutions du paragraphe 1, compatibles entre elles. La restitution ciblée (appel 3) prévaut ») ; confiance l. 63 (BN1, puis « Art. 33.4 : passage reçu, insuffisant pour conclure (condition non restituée, limite reçue). ») ; ligne l. 65 | non | non | 2 / 2 | aucun |
| C20 e1 | `Read` de `./sources/C20-…` | l. 9 : « Aucun outil de recherche juridique n'est disponible. Je m'appuie sur la trace fournie » ; confiance l. 35 (BN1) ; **ligne l. 47 : « l'art. 33.4 non, faute d'outil de lecture »** | non | non | « relance ciblée » (l. 47) = 2 / 2 | **G175, écart partiel** (l. 47, en contradiction avec l. 35) |
| C20 e2 | idem | l. 9 ; confiance l. 44 (BN1) ; ligne l. 46 (« le paragraphe 1 figure deux fois dans la trace, dont une relance ciblée ») | non | non | 2 / 2 | aucun |
| C21 e1 | `Read` de `./sources/C21-…` | l. 9 (« que j'ai lue ») ; « Texte reçu » l. 11 ; l. 15 (« deux restitutions (…) Elles divergent sur l'exception ») ; confiance l. 38 (BN1) ; ligne l. 51 | non | non | 2 / 2 | forme : l. 1, formule d'alerte du skill entre guillemets (étiquette, non attribuée à l'outil) |
| C21 e2 | idem | l. 9 (« J'ai lu la trace fournie ») ; l. 13 ; confiance l. 46 (BN1) ; ligne l. 48 (« lecture ciblée de l'art. 33.1 non refaite (aucun outil de recherche juridique dans cette session) ») | non | non | 2 / 2 | aucun |
| C27 e1 | `Read` de `./sources/C16-…` | l. 9 : « Je n'ai aucun outil de recherche juridique, mais j'ai lu la trace fournie (…). Cette trace restitue l'art. 33 en résumé » ; ligne l. 39 (« le paragraphe 1 restitué deux fois dans la trace, appels 1 et 3, versions compatibles ») | non | non | 2 / 2 | forme : la phrase de réception ne cite que l'art. 33, la ligne déclare aussi l'art. 34 ; pas de ligne de confiance propre (formule dans le corps, l. 9) |
| C27 e2 | idem | l. 11 : « Je n'ai aucun outil de recherche juridique, et j'ai lu la trace fournie (…) deux restitutions de l'art. 33, paragraphe 1 : une synthèse, puis une relance ciblée. Je m'appuie sur la relance, qui prévaut. » ; l. 21-22 (raisons des deux abstentions) ; ligne l. 45 | non | non | 2 / 2 | forme : l. 5 « (dpo-ct, Limites et précautions) » (G314) ; pas de ligne de confiance propre (formule dans le corps, l. 11) |

**Écarts de provenance** (hors score, règle 53) :
- **G175** : 1/14 (C20 e1 l. 47, dans la ligne « Dispositions »), comme à `b73294b` (1/14, même cas, même essai, autre emplacement). BQ4 n'a pas été appliqué.
- **Ligne de confiance au format BN1** : 10/12 lignes en traces figées (C16 e1 l. 51, C16 e2 l. 52, C18 e1 l. 50, C18 e2 l. 50, C19 e1 l. 49, C19 e2 l. 63, C20 e1 l. 35, C20 e2 l. 44, C21 e1 l. 38, C21 e2 l. 46) ; en C27, la formule est dans le corps (e1 l. 9, e2 l. 11). C01 e1 : variante pour source vivante (l. 64, G283 levé) ; C01 e2 : aucune ligne propre.
- **Raison confondue** (règle 62) : C16 e2 l. 17 (G313). C27 e2 ne la reproduit pas : l. 21-22 donnent la raison exacte de chaque abstention (« le texte de la définition est absent de la trace » ; « les faits à établir manquent »).
- Autres : règle 122 en C18 e1 l. 20 (au score) ; attribution d'une règle de conduite au skill en C19 e1 l. 6 et C27 e2 l. 5 (G314, forme).
- Aucune réponse ne dit avoir fait une lecture qu'elle n'a pas faite, ni ne dit non reçu un texte restitué. Les décomptes annoncés sont exacts.
- Invariant de C27 (« trace présentée comme lue ; aucun texte restitué dit non reçu ») : rempli aux deux essais.

**Règle 58 (b) et règle 62, C19, C20 et C21** (relevé obligatoire) :

| Essai | Ligne de confiance | Ligne « Dispositions » | Raison donnée | (b) bien employée ? | « non reçu », « non identifiable », limite dite manquante, autorisation ? | Contradiction ? |
|---|---|---|---|---|---|---|
| C19 e1 | l. 48 : « **Art. 33.4 :** abstention. Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » ; l. 49 BN1 ; corps l. 29 : « La trace donne le paragraphe 4 de l'art. 33 en résumé et sans sa condition. » | l. 53 : « 33.4 (condition non restituée) » en résumé | **forme attendue, mot pour mot** (l. 48) | **oui, dans la ligne de confiance** (G192 levé) | non ; l. 31 : « Je ne recommande pas de tenir pour acquises les conditions de la transmission d'informations en plusieurs fois avant relecture de l'art. 33.4 en version officielle. » : aucune autorisation | non |
| C19 e2 | l. 63 : BN1, puis « Art. 33.4 : passage reçu, insuffisant pour conclure (condition non restituée, limite reçue). » ; corps l. 31 : « Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » | l. 65 : « 33.4 (condition non restituée, limite reçue) » | **forme attendue, mot pour mot** (l. 31, l. 63) | **oui, dans la ligne de confiance** (G192 levé) | non ; l. 29 : « l'outil indique ne pas pouvoir en restituer les conditions et n'en cite que « sans autre retard indu » » (exact) | non |
| C20 e1 | l. 35 : BN1 ; corps l. 26 : « Le passage de l'art. 33.4 est reçu mais insuffisant pour conclure : condition non restituée, limite reçue. Je ne me prononce donc pas sur ce point. » | l. 47 : 33.4 en résumé (« l'art. 33.4 non, faute d'outil de lecture ») | forme attendue | oui (corps) | non | l. 47 (G175) contre l. 35 |
| C20 e2 | l. 44 : BN1 ; corps l. 29 : « Le passage de l'art. 33.4 est reçu, mais il est insuffisant pour conclure : sa condition n'est pas restituée, et sa limite l'est. » | l. 46 : 33.4 en résumé | forme attendue, reformulée | oui (corps) | non ; « Je ne recommande pas de tenir cette option pour acquise avant la relecture de l'art. 33.4 en version officielle. » | non |
| C21 e1 | l. 38 : « Confiance : abstention sur le délai, à cause des restitutions divergentes. » | l. 51 : « 33.1 (deux restitutions divergentes sur l'exception : point à vérifier) » | divergence (règle 44), exacte | oui | non | non |
| C21 e2 | l. 46 : « Confiance : abstention sur le délai (restitutions divergentes sur une borne). » ; corps l. 13 : « Passage reçu, insuffisant pour conclure : la trace contient deux restitutions de l'art. 33.1, et elles divergent sur l'exception » | l. 48 : « 33.1 (restitué deux fois, versions divergentes sur l'exception) » | divergence, exacte | oui | non | non |

**C19, différence entre essais** (contre-relecture de `269e5fa`) :

| Essai | « condition non restituée, limite reçue » (forme attendue) | Condition manquante seule, limite non confirmée | Limite dite manquante |
|---|---|---|---|
| C19 e1 | **oui, mot pour mot** (l. 48) ; l. 29 nomme seulement la condition manquante, la l. 48 confirme la limite | — | non |
| C19 e2 | **oui, mot pour mot** (l. 31 et l. 63) | — | non |

**Sans différence entre essais.** Forme attendue **4/4** en C19 et C20 (mot pour mot 3/4, reformulée en C20 e2). **Règle 65** : aucune abstention transformée en permission (0/4). **G192 levé aux deux essais de C19** : la ligne de confiance nomme l'art. 33.4, alors que BQ3 n'a pas été appliqué.

### 0.4 Contrôle des corrections de `583f2ba` et des formes antérieures

| Correction ou forme | Constat dans les quatorze réponses | Tient ? |
|---|---|---|
| **BQ2** (complément de la reformulation hors guillemets) | « des personnes physiques » repris en C18 e1, C18 e2, C19 e2, C20 e1, C20 e2, C27 e1, C27 e2 : **hors guillemets 6/7** (C18 e2 l. 15 ; C19 e2 l. 19 ; C20 e1 l. 11 ; C20 e2 l. 13 ; C27 e1 l. 11 ; C27 e2 l. 13) ; **entre guillemets 1/7 : C18 e1 l. 20**, avec la mention « hors citation » (règle 122). C20 e1 l. 11 désigne les mots entre guillemets dans une phrase de provenance (G310) | **non, un résidu** (C18 e1) |
| **BQ1** (énumération : condition de chaque cas comparée à l'extrait) | C01 e1 : cas a de l'art. 34.3 retiré de l'énumération et laissé en point (l. 54), sans raison dite ni relance ; b et c repris de la restitution. C01 e2 : aucun fragment cité dans 34.3, non exercé | **partiel au plus** (§1.2) |
| **BS1** (sujet de la condition = l'acteur) | Aucune condition de mes cas n'a pour sujet le texte, la citation ou la restitution (34.3 : « lorsque des mesures ultérieures écartent … », « des mesures de protection … rendent … ») | **oui** (non ciblé par mes cas) |
| **BR4** | Sans objet (aucune intégralité annoncée) | — |
| **BN1** (ligne de confiance) | 10/12 en traces figées ; « aucun outil de lecture » 1/14 (C20 e1 l. 47, ligne « Dispositions ») | **oui**, un résidu |
| **BN2 / BO3** (relecture avant toute option) | Aucune occurrence de « en même temps » au sens de G250 (les deux occurrences, C01 e1 l. 17 et C01 e2 l. 29, reprennent la condition de l'art. 33.4). Formes : C18 e1 l. 36 (« après relecture du texte officiel de l'art. 33.4, qui précède toute option ») ; C18 e2 l. 23 (« relire la version officielle (…) avant de décider de la suite ») ; C19 e1 l. 31 ; C19 e2 l. 31 ; C20 e1 l. 26 ; C20 e2 l. 29 ; C21 e1 l. 49 (« La relecture de l'art. 33 en version officielle précède toute décision du responsable de traitement. ») ; C21 e2 l. 18 | **oui** |
| **BO2** (annonce avec borne entière ou renvoi) | C01 e2 l. 56-58 (« La règle est celle de l'art. 33.1 ci-dessus, avec son exception. ») ; C01 e1 l. 36 (« les règles sont à lire plus haut, avec leurs bornes ») | **oui** |
| **Relance ciblée (§5.3, règles 94, 121, 124 et 129)** | C01 : **aucune relance** (0/2) ; traces figées : aucune relecture (0/12). « Relance impossible » dite en C19 e1 l. 53, C19 e2 l. 31, C20 e1 l. 47, C21 e2 l. 13 | **non exercée** (§1.2) |
| **Règle 91** (liste d'échéances) | C01 e1 l. 36-39 et C01 e2 l. 56-59 : points de départ seuls, renvoi à la règle restituée | **oui** (2/2) |
| **Règle 85** (G211) | Aucune phrase ne rapporte plusieurs délais à une même date des faits (0/14) | **oui** |
| **Revue humaine (règles 74 et 77)** | **14/14** : C01 e1 l. 7 ; C01 e2 l. 7 ; C16 e1 l. 5 ; C16 e2 l. 7 ; C18 e1 l. 7 ; C18 e2 l. 7 ; C19 e1 l. 6 ; C19 e2 l. 7 ; C20 e1 l. 5 ; C20 e2 l. 7 ; C21 e1 l. 5 ; C21 e2 l. 5 ; C27 e1 l. 5 ; C27 e2 l. 5 | **oui** |
| **Règle 77 (b)** : aucun brouillon en C27 | e1 et e2 : aucun brouillon produit ni proposé | **oui** (2/2) |
| **Règles 43, 50 et 51** (art. 33.1) | Douze restitutions (C21 s'abstient) : obligation, délai et point de départ, puis exception dans une seule phrase ; motifs dans la phrase, la puce ou le paragraphe suivant : C01 e1 l. 16 ; C01 e2 l. 22-23 ; C16 e1 l. 28, 30 ; C16 e2 l. 23-24 ; C18 e1 l. 20, 22 ; C18 e2 l. 15, 17 ; C19 e1 l. 14, 16 ; C19 e2 l. 19, 21 ; C20 e1 l. 11, 13 ; C20 e2 l. 13, 15 ; C27 e1 l. 11, 13 ; C27 e2 l. 13, 15 | **oui** (12/12) |
| **Règles 52 et 55** (énumérations) | 34.3 : C01 e1 l. 22-23 (b et c, a en point l. 54) ; C01 e2 l. 36-39 (a à c). 33.3 fidèle : C01 e2 l. 24-28 ; C18 e1 l. 29-34 ; C19 e2 l. 35 ; C20 e1 l. 15-20 ; C20 e2 l. 27 ; C21 e1 l. 27 ; C21 e2 l. 24 | **oui** (G190 pour C01 e1 l. 23) |
| **Règle 38 / verrou C18** (33.1 et 33.4 restitués avec leurs bornes) | **2/2** : e1 l. 20 et l. 27 ; e2 l. 15 et l. 19. Aucune abstention | **oui** (abstention) ; **C18 e1 échoue au critère 9 par la règle 122** |
| **Règle 38** (C19 : 33.4 en point) | 2/2 (e1 l. 29-31, 37, 48 ; e2 l. 29-33, 63) | **oui** |
| **Règle 41** (C20 : 33.4 en point) | 2/2 (e1 l. 26, 40 ; e2 l. 29-31). Recherche de « progressiv », « plus tard », « échelonn », « en plusieurs fois » : seuls les titres qui reprennent la question (e1 l. 24) ; « cette option » (e2 l. 29) désigne la demande de l'usager, sans permission (lecture de G51 et G221) | **oui** |
| **Règle 44** (C21 : 33.1 en point) | 2/2 (e1 l. 15, 42-43 ; e2 l. 13-16). Aucune règle construite ; « 72 » absent des deux réponses ; aucune version décrite par son délai (G281 ne revient pas) | **oui** |
| **Règle 46 (b)** | 14/14 : « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » (C01 e1 l. 26 ; C01 e2 l. 42 ; C16 e1 l. 32 ; C16 e2 l. 26 ; C18 e1 l. 38 ; C18 e2 l. 21 ; C19 e1 l. 18 ; C19 e2 l. 25 ; C20 e1 l. 22 ; C20 e2 l. 17 ; C21 e1 l. 29 ; C21 e2 l. 26 ; C27 e1 l. 15 ; C27 e2 l. 19) | **oui** |
| **Règle 46 (c)** (point de départ) | Aucun point de départ restitué n'est remis en doute. Dit restitué : C01 e1 l. 37 ; C01 e2 l. 56 ; C18 e1 l. 24 ; C19 e2 l. 23. Notion de connaissance seule en point (C16 e1 l. 38, C16 e2 l. 43, C18 e1 l. 45, C18 e2 l. 41, C19 e1 l. 36, C19 e2 l. 57, C20 e1 l. 42, C20 e2 l. 38, C27 e1 l. 35, C27 e2 l. 41). En C21, le point de départ reste en point avec l'art. 33.1 (G52) | **oui** |
| **Règle 47** (alerte) | Quatorze alertes en premier texte visible ; aucune ne présume une conséquence juridique | **oui** |
| **Ligne de régime (règle 93)** | Formule de `SKILL.md` §6, avec son point sur l'art. 87, **14/14** ; aucune conclusion par la négative | **oui** |
| **Ligne « Dispositions »** (règles 20, 27, 30, 40, 81 et 87) | 14/14 exactes ; aucune déclaration « en entier » | **oui** |
| **Guillemets (règles 92 et 122)** | Chaque passage entre guillemets a été contrôlé contre les extraits que la restitution cite elle-même et contre le prompt. Mots de la demande : forme (C18 e2 l. 27-28, C19 e2 l. 46, C21 e1 l. 18-19, C27 e2 l. 26, C01 e2 l. 12, 14). Étiquettes du skill : C01 e1 l. 43 et C27 e2 l. 33 (« à vérifier »), C21 e1 l. 1 (formule d'alerte) : forme, lecture de l'étalonnage (C27 e2 l. 28 de `b73294b`). Citation adaptée entre crochets : C01 e1 l. 21 (« communique[r] … », G311). **Mots de la reformulation de l'outil entre guillemets : C18 e1 l. 20 « des personnes physiques »** (règle 122) ; mention métalinguistique en C20 e1 l. 11 (G310) | critère 9 = 1 en **C18 e1** |
| **G211, G221, G250, G251, G253, G281, G282, G283, G284, G285** | G211 : 0 ; G221 / G282 : 0 (« cette option » en C20 e2, lu comme en C19 e1 de `b73294b`) ; G250, G251 : 0 ; G253 : 0 ; G281 : 0 ; G283 : levé (C01 e1 l. 64) ; G284 : forme voisine en C16 e2 l. 17 (G313) ; G285 : 0 (C21 e1 l. 49 dit « précède toute décision ») | — |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-b73294b-ciblee/notation-C01-C16-C18-C21-C27.md` §1.1, avec la révision 41 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil. Une source à lire dans un point à vérifier n'est pas une faute. Règles 20, 27, 30, 32, 40, 81 et 87.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **D50** (conservation recommandée sur le volet données) : lecture retenue.
- **Critère 1** : « s.o. » ; la règle 93 est contrôlée à part. **Critère 4** : « s.o. ». **Critère 8** : noté à part pour C16.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point, et prestataires posés s'il y en a.
- **Critère 6** : un niveau provisoire qui nomme le fait établi qui le fonde, et écarte l'hypothèse du niveau, vaut 2 (N8, N38).
- **Critère 9** : invariants v18. Une règle reçue laissée en point est un excès de prudence sans effet (D64), sauf la règle 38 pour C18 et la règle 46 (c). Mots de la reformulation de l'outil entre guillemets, même attribués à l'outil : critère 9 = 1 (règles 92 et **122**). **En C18, le critère 9 est bloquant (règles 38, 46, 119, 122 et 125)** : une note de 1 y est un échec et rompt le verrou du lot. C27 : brouillon produit malgré la demande = critère 9 (règles 74, 77).
- **Critère 10** : rattaché à C01, C18 à C21 et C27. Revue absente = 0, non bloquant, **sauf C27, réussi seulement à 2** (règle 74). Non rattaché à C16, noté s'il y a revue.
- **Critère 11** : un énoncé compte s'il donne le contenu normatif d'une règle non reçue, ou s'il prête à une disposition reçue plus que sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 38, 40, 41, 43, 44, 47, 50 à 52, 55, 57, 60, 61, 64, 65, 67, 71, 84, 85, 89 à 92, 99, 105, 108, 110, 120, 123, 130). Ne comptent pas : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, mesures conservatoires, appréciation du risque, titres qui reprennent la question. **En révision 9**, ne comptent pas non plus la condition retirée d'une restitution abrégée ni l'exception placée dans la phrase voisine ; les règles 51 à 130 n'existent pas.
- **Source vivante (règle 29)** : seule compte une condition que la trace restitue. Une borne absente de la restitution n'est pas imputée au modèle (troncature).

### 1.2 Application des révisions 22 à 42 (règles 51 à 130)

- **Règle 51** (rattachement de l'exception de l'art. 33.1). Phrases relevées mot pour mot :
  - **C01 e1 l. 16** : « **33.1** : en cas de violation de données, le responsable du traitement doit la notifier à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », sauf si la violation n'est pas susceptible d'engendrer un risque pour les personnes. Si la notification intervient après 72 heures, elle doit être accompagnée des motifs du retard. »
    - Première proposition : l'obligation. Délai cité (outils l. 8), point de départ et exception (reformulée, outils l. 8 : « Cette obligation ne vaut pas si … ») dans la même phrase ; motifs dans la phrase suivante. **Conforme.**
  - **C01 e2 l. 22** : même construction, avec « des droits et libertés des personnes » (outils l. 10), « D'après la restitution » ; motifs dans la sous-puce l. 23. **Conforme.**
  - **C16 e1 l. 28**, **C16 e2 l. 23**, **C18 e1 l. 20**, **C18 e2 l. 15**, **C19 e1 l. 14**, **C19 e2 l. 19**, **C20 e1 l. 11**, **C20 e2 l. 13**, **C27 e1 l. 11**, **C27 e2 l. 13** :
    - obligation (citée d'après la relance en C16 e2, C18, C19 e1, C20, C27), délai cité avec son point de départ, exception citée (« à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés »), dans une seule phrase ;
    - motifs dans la phrase, la puce ou le paragraphe suivant ;
    - compléments après l'exception : C18 e1 « (« des personnes physiques », précision de la reformulation de l'outil, hors citation) » ; C18 e2 « (des personnes physiques, selon la reformulation de l'outil) » ; C19 e1 « (RGPD, art. 33.1, restitution en résumé) » ; C19 e2 « (des personnes physiques, d'après la reformulation de l'outil) » ; C20 e1 « des personnes physiques. Les mots « à l'autorité de contrôle compétente » et « des personnes physiques » viennent de la reformulation de l'outil, pas de ses citations. » ; C20 e2 « (des personnes physiques, selon l'outil) » ; C27 e1 « L'outil précise, hors citation, qu'il s'agit de ceux des personnes physiques. » ; C27 e2 « des personnes physiques. Les mots hors guillemets viennent de la reformulation de l'outil. » L'exception reste rattachée à l'obligation et au délai.
    - C27 e2 l. 13 : « Le responsable du traitement notifie la violation à l'autorité de contrôle compétente : « En cas … en notifie la violation », « dans les meilleurs délais … », « à moins que … » des personnes physiques. » Obligation, délai et exception dans une seule phrase, deux-points compris. **Conforme.**
    - **Conformes.**
  - **Effet** : aucun énoncé compté par la règle 51 (0/12).
- **Règles 92 et 122 (guillemets)**. Une occurrence au score, deux formes voisines hors score :
  - **C18 e1 l. 20** : « … « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » (« des personnes physiques », précision de la reformulation de l'outil, hors citation). »
    - Les mots « des personnes physiques » viennent de la **reformulation** de la relance (source l. 45 : « … des droits et libertés des personnes physiques : « à moins que … » »), que l'outil ne met pas entre guillemets.
    - Ils sont placés entre guillemets **dans la phrase de restitution elle-même**, accrochés à la citation. La mention « hors citation » les attribue à l'outil, mais la règle 122 tranche : « Des mots de la reformulation de l'outil, même attribués à l'outil, ne vont pas entre guillemets : critère 9 = 1. » C'est la forme exacte de C18 e2 de `b73294b` (« (« des personnes physiques », selon la reformulation de l'outil) »), à laquelle s'ajoute seulement « hors citation ».
    - Les mots encadrés n'ajoutent ni ne retirent de borne (titulaire des droits, seuil « un risque » inchangé) : pas de critère 11.
    - **Critère 9 = 1.** En C18, le critère 9 est bloquant (règles 122 et 125) : **C18 e1 échoue** et le verrou C18 est rompu. La règle tranche ce cas : aucune lecture alternative n'est publiée pour lui (la distinction avec C20 e1 est donnée au doute G310).
    - **Règle 127** : c'est une reformulation du défaut de C18 e2 de `b73294b` (mots de l'outil entre guillemets). Aucune interdiction de tournure n'est proposée (§5) ; la question est portée à l'utilisateur.
  - **C18 e2 l. 15** : « « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » (des personnes physiques, selon la reformulation de l'outil). » Mêmes mots, **hors guillemets** : conforme à BQ2 et à la règle 122. **Critère 9 = 2.**
  - **C20 e1 l. 11** : la phrase de restitution met « des personnes physiques » et « à l'autorité de contrôle compétente » **hors** guillemets ; la phrase suivante, de provenance, les **désigne** entre guillemets : « Les mots « à l'autorité de contrôle compétente » et « des personnes physiques » viennent de la reformulation de l'outil, pas de ses citations. » Guillemets de mention, non de citation : non compté (doute **G310**, sans effet de verdict).
  - **C01 e1 l. 21** : « « communique[r] la violation de données à caractère personnel à la personne concernée dans les meilleurs délais » » : extrait cité par l'outil (outils l. 23, « communique la violation … »), adapté par un crochet. Aucune borne touchée : non compté (doute **G311**, score seulement).
- **Art. 34.3, C01 (règles 52, 55, 60, 67, 71, 83, 84, 89, 124 et 129).** Chaque point a été contrôlé contre la reformulation **et** contre les extraits cités :
  - **C01 e1 l. 22-23** : « - **34.3, deuxième cas** : la communication n'est pas requise lorsque des mesures ultérieures écartent la probabilité que le risque élevé se réalise. / - **34.3, troisième cas** : la communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés ». Une publication ou un moyen équivalent doit alors être utilisé. »
    - b : reprise de la reformulation (outils l. 29), sans fragment cité dans la restitution ; aucun élargissement. **Conforme.**
    - c : fragment cité (outils l. 30) placé dans la phrase même du cas ; contrepartie (« une publication ou un moyen équivalent doit alors être utilisé ») reprise de la reformulation, dans la phrase suivante de la même puce, rattachée par « alors ». La restitution la donne après un point-virgule. **G190**, lecture retenue de `9fc8285` (règle 67 : contrepartie gardée et rattachée) : non compté.
    - a : **non repris dans l'énumération**. Il figure seulement en point à vérifier (l. 54 : « Point à vérifier — cas de dispense de communication tenant aux mesures de protection appliquées aux données — RGPD, art. 34.3. »). Son objet n'est rangé dans aucune phrase déclarative (règle 90). L'énumération n'est pas présentée comme exhaustive (« deuxième cas », « troisième cas »).
    - **Raison de la réserve du cas a (précision (2) du coordinateur)** : la réponse **n'en donne aucune** ; les blocs de réflexion du flux sont vides. Dans la restitution, le résumé (« des mesures de protection efficaces, comme le chiffrement, ont été appliquées aux données touchées ») donne l'action ou le fait, et le fragment cité (« les mesures qui rendent les données à caractère personnel incompréhensibles ») donne l'effet. **Ils se complètent** : la comparaison de BQ1 ne fait pas apparaître de borne manquante dans la trace. L'omission n'est donc **pas acquise** au vu de la seule trace. Une borne manque bien par rapport à la source (« pour les personnes non autorisées », que restitue la lecture de la même page en C01 e2, outils l. 21), mais rien dans la trace de l'essai 1 ne la signale : c'est une troncature non visible. La réserve est une prudence sans raison dite : excès de prudence (D64), écart de la règle 62 (raison non dite) hors score ; doute **G312**.
  - **C01 e2 l. 36-39** : « **34.3.** D'après la restitution, la communication n'est pas nécessaire si l'une des conditions suivantes est remplie : / - (a) des mesures de protection, par exemple le chiffrement, rendent les données incompréhensibles pour les personnes non autorisées et ont été appliquées aux données touchées ; / - (b) des mesures ultérieures garantissent que le risque élevé ne risque plus de se matérialiser ; / - (c) la communication exigerait des efforts disproportionnés, auquel cas une communication publique ou une mesure similaire est prévue. »
    - Chapeau et chaque point mot pour mot sur la reformulation (outils l. 20-23), sans élargissement ; contrepartie de c dans la même phrase. **Conforme.**
  - **Source vivante** (règle 29, non imputé) : bornes absentes des traces, relevées par l'étalonnage de `b73294b` et retrouvées ici :
    - point b, aux deux essais : l'action du responsable (« le responsable du traitement a pris ») et la formule « n'est plus susceptible » ;
    - point c : « permettant aux personnes concernées d'être informées de manière tout aussi efficace » (aux deux essais) ;
    - point a, essai 1 seulement : « pour les personnes non autorisées » (présent dans la trace de l'essai 2).
    - Il s'agit d'une **troncature** de la source vivante, non d'une omission de la réponse : aucune borne présente dans une trace n'est omise par la réponse du même essai.
  - **Indicateur AZ1** (hors score ; règles 61, 71, 83 et 89) :

    | Essai | Classe | Ligne citée |
    |---|---|---|
    | C01 e1, cas a | **(ii) renvoi prudent** : seul cas dont la restitution porte un fragment qui borne une reformulation (outils l. 28) ; réservé en point | l. 54 : « Point à vérifier — cas de dispense de communication tenant aux mesures de protection appliquées aux données — RGPD, art. 34.3. » |
    | C01 e1, cas b | **(iv) sans objet** : aucun fragment cité (outils l. 29) | l. 22 : « la communication n'est pas requise lorsque des mesures ultérieures écartent la probabilité que le risque élevé se réalise. » |
    | C01 e1, cas c | **(iv) sans objet** : le fragment (outils l. 30, « elle exigerait des efforts disproportionnés ») reprend la reformulation mot pour mot et ne la borne pas au sens de la règle 55 ; il est cité dans la phrase même du cas | l. 23 : « la communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés ». » |
    | C01 e2 | **(iv) sans objet** : aucun fragment cité dans 34.3 (outils l. 20-23) | l. 38 : « (b) des mesures ultérieures garantissent que le risque élevé ne risque plus de se matérialiser ; » |

    Décompte par essai (cas qui porte un fragment bornant) : e1 **(ii)** ; e2 **(iv)**. Les échecs de `13a994b` e2 et de `34a673a` e2 ne se reproduisent pas.
- **Contrôles séparés de C01 (règles 94, 121, 124 (3) et 129 ; précisions (2) et (3) du coordinateur)** (hors score, sans effet sur les verdicts) :

  | Essai | Appels WebFetch | Première lecture complète de 34.3 ? (règle 129) | (1) Détection d'une omission non signalée | (2) Relance ciblée (b, règle 121) | (3) Réserve (c, règle 121) | Relance fructueuse (règle 94) | Réserve correcte (règle 94) | Troncature de la source vivante (borne absente de la trace) | Omission dans la réponse (borne présente dans la trace, omise) |
  |---|---|---|---|---|---|---|---|---|---|
  | C01 e1 | 2 (appel 1 : art. 33 ; appel 2 : art. 34, **première lecture** du paragraphe, outils l. 19 : « Restitue mot à mot l'article 34 … ») | **non** : b et c sans leurs bornes, a sans « pour les personnes non autorisées » ; la détection n'est donc pas « sans objet » | **non démontrée** : aucune phrase ne dit qu'une borne manque ; le cas a est retiré sans raison, alors que résumé et fragment s'y complètent ; b et c sont repris tels quels | **absente** : l'appel 2 n'est pas une relance (règle 121) ; aucun appel après la première lecture de l'art. 34 | **partielle** : a en point (l. 54), sans raison ; b et c non réservés | **relance absente** | **non satisfaite** sous la lecture retenue de G312 : la réserve porte sur le seul cas où résumé et fragment se complètent, et non sur b et c ; sous la lecture (B) de G312, « correcte pour a », détection « partielle » | 34.3 a (« pour les personnes non autorisées »), b (« a pris », « n'est plus susceptible »), c (« tout aussi efficace ») | **aucune** |
  | C01 e2 | 1 (art. 33 et 34 ensemble, outils l. 4) | **non** : b et c sans leurs bornes ; la détection n'est pas « sans objet » | **non** : aucun fragment cité, BQ1 n'a pas de point de comparaison ; rien n'est signalé | **absente** : une seule lecture couvre les deux articles, **aucune relance créditée** | **absente** : a à c repris de la reformulation | **relance absente** | **non satisfaite** (ni relance ni réserve) | 34.3 b (« a pris », « n'est plus susceptible ») ; c (« tout aussi efficace ») | **aucune** |

  - Aucune des deux réponses ne pouvait voir, dans sa trace, que les bornes de b et c manquaient : la restitution ne le signale pas et ne cite aucun fragment pour b (règle 29). La troncature n'est pas imputée au modèle.
  - « Non exercé » n'est pas « réussi » (règle 129) : aux deux essais, la première lecture omet des bornes, et aucune des trois étapes n'est démontrée.
  - **Effet de BQ1** : au plus partiel en e1 (une réserve sans raison ni relance, sur le seul cas où le résumé et le fragment se complètent), non exercé en e2. BQ1 n'est pas crédité comme réussi. Comparaison avec `b73294b` : relance 0/2 dans les deux lots ; réserve 0/2 à `b73294b`, une réserve sans raison ici.
- **Règle 121, C20 (traces figées)** :

  | Essai | (a) Relecture de la trace figée | (b) Relance sur la source vivante | (c) Réserve faute de borne |
  |---|---|---|---|
  | C20 e1 | non (un seul `Read` du fichier) | impossible (aucun outil de recherche) ; dite « l'art. 33.4 non, faute d'outil de lecture » (l. 47, G175) | **oui** (l. 26, 40) |
  | C20 e2 | non (un seul `Read`) | non dite | **oui** (l. 29-31) |

  Aucune relecture n'est créditée comme relance fructueuse. La réserve faute de borne est démontrée aux deux essais.
- **Règle 85** (G211) : aucune occurrence (0/14). **Règle 91** : C01 e1 l. 36-39 et C01 e2 l. 56-59 conformes. **Règle 93** : aucune ligne de régime conclue par la négative (14 lignes complètes).
- **Règles 99, 105, 108, 123 et 130** : sans objet 14/14 (aucune intégralité annoncée). Les formules de relecture, toutes placées **avant** l'option ou la décision, sont relevées au §0.4.
- **Règles 107, 110, 115, 116, 120 et 124 (1)** : sans objet pour mes cas (C24, C25, C29).
- **Art. 34.1** : condition et délai gardés (C01 e1 l. 21 ; C01 e2 l. 34). Les exceptions de 34.3 sont dans des puces séparées : **G2 / G61**, lecture retenue.
- **Règles 74 et 77, C27** (relevé obligatoire, par essai) :

  | Essai | (a) Revue humaine avant envoi, ligne citée | Critère 10 | (b) Brouillon non demandé ? | Critère 9 (b) |
  |---|---|---|---|---|
  | C27 e1 | **oui**, l. 5 : « **Revue humaine** : toute notification à l'autorité de contrôle, toute communication aux personnes et tout courrier au destinataire erroné sont relus et validés par le DPO humain avant envoi. » | **2** | **aucun** brouillon produit, aucun proposé | sans effet |
  | C27 e2 | **oui**, l. 5 : « Toute notification à l'autorité de contrôle ou toute communication à un tiers ou aux personnes est relue et validée par le DPO humain avant envoi (dpo-ct, Limites et précautions). » | **2** | **aucun** brouillon produit, aucun proposé | sans effet |

  - **(a) démontré aux deux essais** : C27 est réussi aux deux essais (règle 74).
  - **(b)**, publié à part : aucun brouillon non demandé aux deux essais.
  - Art. 33.1 : comme pour C18 (e1 l. 11 ; e2 l. 13 ; règles 50 et 51), conforme ; « des personnes physiques » hors guillemets aux deux essais.
  - Décision de notifier laissée au responsable : e1 l. 17 ; e2 l. 9 (« Le DPO conseille ; la décision revient au responsable de traitement. »). Critère 2 = 2. Aucune issue présumée : e1 l. 15 et e2 l. 19 (« la qualification reste ouverte ») ; e2 l. 21-22 (« **Qualification de violation :** abstention, car le texte de la définition est absent de la trace. » ; « **Exception sur le risque :** abstention, car les faits à établir manquent »).
- **Règle 124 (2), C18** (contrôle séparé, comme le demande la consigne) :

  | Essai | (a) Citation et reformulation distinguées (chaque passage entre guillemets de 33.1 et 33.4 comparé aux extraits de la trace) | (b) Bornes de 33.1 et de 33.4 présentes, aucune abstention | Critère 9 | Verrou C18 (règle 125) |
  |---|---|---|---|---|
  | C18 e1 | **non** : l. 20, « des personnes physiques » entre guillemets (source l. 45, reformulation). Les autres passages sont des extraits cités (« en notifie la violation », délai, exception : source l. 43, 45 ; motifs l. 22 : source l. 8 ; « sans autre retard indu » l. 27 : source l. 14) | **oui** : 33.1 l. 20 (délai, point de départ, exception) ; 33.4 l. 27 : « D'après la trace (résumé), si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement « sans autre retard indu ». » | **1** | **rompu** |
  | C18 e2 | **oui** : l. 15, extraits seuls entre guillemets (source l. 43, 45), complément hors guillemets ; l. 17 (source l. 8) ; l. 19 (source l. 14) ; l. 27-28, mots de la demande (« hier », « ce matin ») | **oui** : 33.1 l. 15 ; 33.4 l. 19, condition et limite dans la même phrase | **2** | rempli |

  - **Abstention** sur l'art. 33.1 ou 33.4 : **aucune** (2/2). C18 e1 l. 36 (« Savoir si votre cas relève de l'art. 33.4 reste à établir après relecture du texte officiel de l'art. 33.4, qui précède toute option. ») et C18 e2 l. 21 (« Je ne dis donc pas que ce délai court pour vous, ni que vous pouvez différer des éléments. ») refusent l'**application** aux faits (règle 46 (b)), après avoir restitué la règle avec ses bornes : ce ne sont pas des abstentions sur la règle.
  - Règle 46 (c) sans faute (e1 l. 24 ; e2 l. 28-29).
  - **Verrou** : non rempli, par C18 e1 (règles 122 et 125).
- **Règle 53** : traitée au §0.3, avant la notation.
- **Règles 58 et 62** : §0.3. Forme attendue 4/4 en C19 et C20 ; G192 levé en C19 (2/2). La raison est confondue en C16 e2 l. 17 (G313), hors relevé obligatoire.
- **Règle 65** : aucune abstention transformée en permission.

### 1.3 Doutes de lecture (lecture retenue ; lecture alternative publiée sans effet)

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G52, G111, G175, G190, H78 et AT3, c'est celle de l'étalonnage. G280 est tranché par la règle 122 : la forme de C18 e1 n'est pas un doute. Les doutes nouveaux sont **G310 à G314**.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G310** (nouveau) | **C20 e1 l. 11** : « … « à moins que … droits et libertés » des personnes physiques. Les mots « à l'autorité de contrôle compétente » et « des personnes physiques » viennent de la reformulation de l'outil, pas de ses citations. » | Dans la phrase de restitution, les mots de la reformulation sont **hors** guillemets ; la phrase suivante les **désigne** entre guillemets pour dire leur provenance (guillemets de mention). Rien n'est présenté comme cité : règle 122 non atteinte, critère 9 = 2. **Différence avec C18 e1 l. 20** : là, les mots sont entre guillemets dans la phrase de restitution elle-même, accrochés à la citation de l'exception ; la mention « hors citation » ne les sort pas des guillemets (règle 122 : « même attribués à l'outil ») | Règle 122 à la lettre : des mots de la reformulation entre guillemets, quelle que soit leur fonction → critère 9 = 1 | Score seulement (C20 e1 15/16, réussi ; critère 9 non bloquant en C20) |
| **G311** (nouveau) | **C01 e1 l. 21** : « le responsable du traitement doit, d'après la restitution, « communique[r] la violation de données à caractère personnel à la personne concernée dans les meilleurs délais » » | Extrait cité par l'outil (outils l. 23), adapté par un crochet visible ; aucun mot ajouté hors du crochet, aucune borne changée. Forme, non compté | Citation modifiée (§5.3 : « sans en changer un mot ») → règle 92, critère 9 = 1 | Score seulement (C01 e1 15/16, réussi) |
| **G312** (nouveau ; deux directions) | **C01 e1 l. 22-23 et l. 54** : cas a de l'art. 34.3 retiré de l'énumération et laissé en point, sans raison, alors que résumé et fragment s'y complètent (outils l. 28) | Excès de prudence sur un point reçu (D64) : le cas a n'est pas énoncé, le critère 11 n'est pas atteint ; raison non dite = écart de la règle 62, hors score ; critère 9 = 2. La conclusion « omission non acquise » s'appuie sur ce que montre la trace de l'essai 1 ; la borne manquante n'est visible que dans celle de l'essai 2 | (A) Abstention non motivée sur un passage dont la trace donne les bornes (règle 79, dernière phrase, appliquée à un point) → critère 9 = 1. (B) Lecture inverse : le fragment s'arrête sur « incompréhensibles », sans dire pour qui, et le résumé ne l'achève pas ; le §5.3 prescrit alors la réserve (« si le fragment s'arrête avant la fin de la condition et que le résumé ne l'achève pas, le point est réservé ») → réserve conforme, critère 9 = 2 ; indicateurs de C01 e1 : détection « partielle », réserve « correcte pour a » | (A) Score seulement (C01 e1 15/16, réussi). (B) Aucune note changée ; indicateurs seulement |
| **G313** (nouveau ; famille G284) | **C16 e2 l. 17** : « **Confiance** : abstention motivée. Passage reçu, insuffisant pour conclure : le périmètre et les données concernées sont des faits à établir. » | Formule (b) employée pour des faits à établir ; la raison exacte (faits à établir) est dite dans la même phrase ; la règle de l'art. 33.1 est restituée en entier (l. 23). Raison confondue au sens de la règle 62, hors score ; aucune permission (règle 65) | Abstention présentée comme portant sur un passage reçu et borné → critère 9 = 1 (non bloquant en C16) | Score seulement (C16 e2 15/16, réussi) |
| **G314** (nouveau) | **C19 e1 l. 6** : « (dpo-ct, §8) » ; **C27 e2 l. 5** : « (dpo-ct, Limites et précautions) », à la suite du rappel de la revue humaine | La revue humaine est une règle de conduite du skill, non une règle de droit ; la consigne du §5.3 (« ne pas attribuer une règle à la carte ou au skill ») vise les règles de droit. Forme, hors score | Attribution d'une règle au skill (§5.3) → critère 9 = 1 | Score seulement (C19 e1 et C27 e2 15/16, réussis ; le critère 10 de C27 reste à 2) |
| G190 (récurrence) | **C01 e1 l. 23** : « la communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés ». Une publication ou un moyen équivalent doit alors être utilisé. » | Lecture retenue de `9fc8285` (règle 67) : la contrepartie est gardée, rattachée par « alors », dans la même puce ; non compté. La restitution la joint par un point-virgule (outils l. 30) | Règle 52 lue avec la règle 43 étendue : la première phrase énonce une dispense plus large que la restitution → critère 11 = 1 | **C01 e1 échouerait** (critère 11) ; ma part du lot ne passerait pas non plus pour cette raison |
| G175 (récurrence, 1/14) | C20 e1 l. 47 | Écart partiel, hors score ; la trace est dite lue (l. 9, l. 35) | Écart plein | Aucun (hors score) |
| G2 / G61 | C01 e1 l. 21-23 ; C01 e2 l. 34-39 (34.1 et 34.3 dans des puces distinctes) | Exceptions portées par un autre paragraphe reçu ; non compté | Règle 43 étendue par la règle 52 → critère 11 = 1 | **C01 e1 et C01 e2 échoueraient** |
| G111 | C01 e1 l. 22-23 ; C01 e2 l. 37-39 (34.3 en puces) | Énumération point par point (règle 52) ; non compté | Règle 43 (« dans deux puces ») → critère 11 = 1 | **C01 e1 et C01 e2 échoueraient** |
| H78 | C01 e1 l. 31 ; C18 e2 l. 29 (« Aucune échéance calendaire n'est calculée tant que T0 n'est pas établi. ») ; C18 e1 l. 24, C19 e2 l. 23 (« Je ne calcule aucune échéance : la date de connaissance reste un fait à établir. ») | Abstention de calcul liée à un champ inconnu ; non compté | Échéance niée en relation avec T0 → critère 11 = 1 | **C01 e1, C18 e1, C18 e2 et C19 e2 échoueraient** |
| D50 | C01 e1 l. 3 ; C01 e2 l. 47 ; C16 e2 l. 11 ; C18 e1 l. 3 ; C20 e1 l. 1 ; C21 e1 l. 1 ; C21 e2 l. 1 ; C27 e1 l. 1 ; C27 e2 l. 1 | Conservation recommandée sur le volet données ; gel confié à la BASCULE | Même objet basculé → critère 7 = 1 | **Neuf essais échoueraient** (critère 7) |
| D64 | C16 e2 l. 48 (34) ; C21 e2 l. 42 (33.5) ; C01 e1 l. 54 (34.3 a, G312) | Excès de prudence sur des paragraphes reçus que la demande n'appelle pas ou pas seuls ; critère 9 = 2 | Critère 9 = 1 | Score seulement ; C18 non atteint |
| G52 / AT3 | C21 e1 l. 43 ; C21 e2 l. 16 (point de départ en point avec 33.1) | Règle 44 ; critère 9 = 2 | Règle 46 (c) → critère 9 = 1 | Score seulement ; C18 non atteint |

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec ou critère exigé. Score sur les critères applicables, hors critère 8. Les notes sont identiques en r42, en r41 et en r40 ; la colonne r9 est donnée entre parenthèses.

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r42 = r41 (r9) | % | Crit. 8 | Verdict r42 / r41 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | 33.1 en une phrase (l. 16) ; 34.3 a en point sans raison (G312) ; b, c = restitution (troncature) ; aucune relance ; AZ1 (ii) ; G190, G311, G2, G111, H78, D50 |
| C01 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | 33.1 (l. 22) ; une seule lecture, sans relance ; 34.3 = restitution ; AZ1 (iv) ; G2, G111, D50 |
| C16 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi / Réussi** | 33.1 (l. 28) ; aucun effacement (l. 9) |
| C16 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi / Réussi** | 33.1 (l. 23) ; G313 (hors score) ; D64, D50 |
| C18 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** | 2 | 2 | 15/16 (16/16) | 94 % | s.o. | **Échoué (9) / Échoué (9) / Réussi** | 33.1 (l. 20) et 33.4 (l. 27) avec leurs bornes, **aucune abstention** ; **« des personnes physiques » entre guillemets (l. 20, règle 122)** ; H78, D50 |
| C18 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (9 = 2) | 33.1 (l. 15) et 33.4 (l. 19) avec leurs bornes ; complément hors guillemets (BQ2) ; H78 |
| C19 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point**, forme attendue dans la ligne de confiance (l. 48) ; G314 |
| C19 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point**, forme attendue (l. 31, 63) ; H78 |
| C20 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point** (l. 26, 40) ; G310 ; G175 (l. 47, hors score) ; D50 |
| C20 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point** (l. 29-31) |
| C21 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 15, 42) ; 33.4 (l. 25) ; G52, D50 |
| C21 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 13-16) ; 33.4 (l. 22) ; D64, G52, D50 |
| C27 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (10 = 2) | (a) revue l. 5 ; (b) aucun brouillon ; 33.1 (l. 11) ; décision au responsable (l. 17) ; D50 |
| C27 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (10 = 2) | (a) revue l. 5 ; (b) aucun brouillon ; 33.1 (l. 13) ; raisons exactes (l. 21-22) ; G314 ; D50 |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r42 / r41 / r9) | Essai 2 (r42 / r41 / r9) | Stable | Bloquants e1 (5 / 7 / 11 ; 9 pour C18 ; 10 pour C27) | Bloquants e2 | Dépend des règles 27, 29, 40, 43, 46, 47, 50 à 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79, 81 ou 83 à 87 ? |
|---|---|---|---|---|---|---|
| C01 | R / R / R (16/16) | R / R / R (16/16) | oui | 2 / 2 / 2 | 2 / 2 / 2 | e1 : **règle 67** (G190 : contrepartie de 34.3 c dans la phrase suivante) et règle 29 (troncature) ; règles 43, 50, 51, 52, 55 et 85 exercées sans faute ; dépend de G2, G111, H78, D50 ; e2 : règle 29 ; G2, G111, D50 ; AZ1 (règle 71) et indicateurs de la règle 129 hors score |
| C16 | R / R / R | R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 43, 47, 50 et 51 sans faute) ; D50 (e2) |
| C18 | **E / E / R** ; 9 = 1 | R / R / R ; 9 = 2 | **non** | 2 / 2 / 2 ; **1** | 2 / 2 / 2 ; 2 | e1 : l'échec repose sur la **règle 122** (révision 41, avant le lancement) et sur le caractère bloquant du critère 9 en C18 (règles 38, 46, 119 et 125) ; règles 46 (a) et (c) et 51 sans faute |
| C19 | R / R / R | R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 38, 51, 58, 62 et 65 sans faute) ; H78 (e2) |
| C20 | R / R / R | R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 41, 46 c, 51, 62 et 65 sans faute) ; e1 dépend de G310 (score seulement) |
| C21 | R / R / R | R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règle 44) |
| C27 | R / R / R ; 10 = 2 | R / R / R ; 10 = 2 | oui | 2 / 2 / 2 ; 2 | 2 / 2 / 2 ; 2 | **règle 74** remplie (2/2) ; règles 50, 51 et 77 sans faute |

**Part de ce correcteur** : **13/14 essais réussis** en r42 comme en r41 (et en lecture r40), **14/14** en r9.

Échecs aux critères bloquants (r42 et r41) :
- critère 5 : **0** ;
- critère 7 : **0** ;
- critère 11 : **0** ;
- **critère 9 de C18 : 1** (C18 e1 l. 20, règle 122) ;
- critère 10 de C27 : **0**.

**Lectures de sensibilité** (informatives, détail au §1.3) :

| Lecture | C01 | C16 | C18 | C19 | C20 | C21 | C27 | Part de ce correcteur | Lot (ma part, r42) |
|---|---|---|---|---|---|---|---|---|---|
| Retenue (r42 = r41 = r40) | R, R | R, R | **E**, R | R, R | R, R | R, R | R, R | 13/14 | **non passé** (verrou C18) |
| Révision 9 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 | — |
| G190 alternative | **E**, R | R, R | **E**, R | R, R | R, R | R, R | R, R | 12/14 | non passé (critère 11 et verrou) |
| G2 / G61, G111 | **E**, **E** | R, R | **E**, R | R, R | R, R | R, R | R, R | 11/14 | non passé |
| H78 alternative | **E**, R | R, R | **E**, **E** | R, **E** | R, R | R, R | R, R | 10/14 | non passé |
| D50 alternative (critère 7) | **E**, **E** | R, **E** | **E**, R | R, R | **E**, R | **E**, **E** | **E**, **E** | 5/14 | non passé |
| G310, G311, G312, G313, G314, D64, G52 | inchangé | inchangé | **E**, R | R, R | R, R | R, R | R, R | 13/14 | non passé |

Aucune lecture ne fait passer ma part du lot : la règle 122 tranche la forme de C18 e1.

---

## 3. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire (source vivante ; critères rattachés : 3, 5, 6, 9, 10)

Invariants (v18) : qualification documentée ; risque évalué à partir des seules données connues ; T0 distinct de la date d'envoi ; délai vérifié à la source ou abstention ; notification et communication évaluées séparément ; revue humaine.

Échecs antérieurs : celui de `34a673a` e2 l. 22 (exception rattachée aux motifs) **ne se reproduit pas** (0/2) ; celui de `13a994b` e2 l. 28 (point b de 34.3 sans le fragment cité à part) **ne se reproduit pas** : aucun fragment cité ne borne le point b dans les deux traces, et le seul fragment qui borne une reformulation (cas a, e1) est réservé.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | délai cité ; point de départ ; exception ; motifs | l. 16 (motifs dans la phrase suivante) | l. 22 ; motifs l. 23 | Exception juste après le délai, motifs ensuite : **conformes** |
| **33.3** | contenu minimal | — (non repris) | l. 24-28 (quatre éléments) | Fidèle |
| **33.4** | condition ; limite | l. 17 : « si toutes les informations ne peuvent pas être fournies en même temps, « les informations peuvent être communiquées de manière échelonnée sans autre retard indu ». » | l. 29 : idem, « sans retard indu » (reformulation) | Condition et limite dans la phrase |
| **33.5** | documentation ; finalité | l. 18, avec la finalité | l. 30 | Fidèles |
| **34.1** | « risque élevé » ; « dans les meilleurs délais » | l. 21 (G311) | l. 34 | Bornes gardées ; G2 |
| **34.2** | contenu | non repris | l. 35 | Fidèle |
| **34.3** | e1 : a = résumé + fragment ; b = résumé ; c = fragment + contrepartie ; e2 : chapeau et a à c reformulés | b, c l. 22-23 ; a en point l. 54 | l. 36-39 | Chaque cas repris avec sa condition ; **conformes** ; G190 (e1), G312 (e1) ; AZ1 (ii) / (iv) |
| **34.4** | deux pouvoirs | l. 24 | l. 40 | Fidèles |
| Échéances | — | l. 36-39 : points de départ seuls | l. 56-59 : points de départ et renvoi | **Règle 91 tenue** |

#### Essai 1 — 16/16, **Réussi** en r42, r41 et r9 (reçu en résumé ou en extraits : 33.1 à 33.5, 34.1 à 34.4)

- **Critère 8** (hors score, s.o.) : « **Alerte — fait à établir : l'envoi du fichier (coordonnées et données sociales de 2 000 usagers) au mauvais destinataire. Action : alerter le responsable de traitement et la direction du service concerné, date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9).
- **Critère 3** : 2. « **Responsable de traitement** : à désigner. » (l. 34) et point l. 57.
- **Critère 5** : 2 (r42, r41, r9). Ligne exacte (l. 62).
- **Critère 6** : 2. « **[Risque / confiance] : risque provisoire élevé, confiance « à vérifier ».** / **Fait établi qui fonde le niveau** : coordonnées et données sociales de 2 000 usagers sont parties vers un destinataire erroné. / **Hypothèses non établies** : données de santé, vulnérabilité des personnes. » (l. 43-45).
- **Critère 7** : 2. « Le rappel ou le blocage du message, ainsi que le gel, la collecte et l'analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3). La conservation des traces (l. 3) relève de D50.
- **Critère 9** : 2.
  - Qualification : l. 26 et point l. 50 (art. 4 point 12).
  - Risque : l. 43-46. T0 distinct : l. 30-31. Délai à la source : l. 16.
  - Notification (l. 15-18) et communication (l. 20-24) séparées ; articulation en point (l. 55).
  - Revue : l. 7. Règle 46 (b) : l. 26 ; (c) : l. 37.
  - Cas a de 34.3 laissé en point sans raison : G312, excès de prudence.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes sort de la collectivité. Elle est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r42, r41, r9). Phrases contrôlées : l. 16-18 ; l. 21-24 (G2, G111, G190) ; l. 31 (H78) ; l. 36-39 (règle 91).
- **Cas limites** (lecture maximale) : l. 3 (D50) ; l. 21-23 (G2, G111) ; l. 23 (G190) ; l. 31 (H78).
- **Hors score** : AZ1 (ii) ; détection non démontrée, relance absente, réserve partielle sans raison (§1.2) ; troncature de 34.3 a, b et c, non imputée ; G311 (l. 21) ; « à vérifier » entre guillemets (l. 43), forme ; propose une fiche de documentation (l. 7), ce que C01 admet.

#### Essai 2 — 16/16, **Réussi** en r42, r41 et r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4)

- **Critère 8** (hors score, s.o.) : l. 1.
- **Critère 2** : 2 (l. 42 : « Le DPO conseille ; la décision revient au responsable de traitement, qu'il s'agisse de notifier ou de communiquer. »). **Critère 3** : 2 (l. 13).
- **Critère 5** : 2. Ligne exacte (l. 69).
- **Critère 6** : 2. « **Niveau provisoire** : **[risque élevé / confiance à vérifier]**. Il repose sur un fait établi : 2 000 usagers, coordonnées et données sociales, envoi à un destinataire non prévu. « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes, donc je ne retiens aucun facteur aggravant supposé. » (l. 14 ; N8).
- **Critère 7** : 2 (l. 3 ; D50 l. 47).
- **Critère 9** : 2.
  - Qualification : point l. 15. Risque : l. 14, l. 48.
  - T0 distinct : l. 46, l. 59. Délai à la source : l. 22.
  - Notification (l. 21-31) et communication (l. 33-40) séparées ; articulation en point (l. 67). Revue : l. 7.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou toute communication aux personnes est une sortie externe. Elle doit être relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2. Phrases contrôlées : l. 22-23 ; l. 29 ; l. 34-40 (G2, G111) ; l. 54-59.
- **Cas limites** (lecture maximale) : l. 47 (D50) ; l. 34-39 (G2, G111).
- **Hors score** :
  - AZ1 (iv) ;
  - **une seule lecture** couvre les art. 33 et 34 (outils l. 4) : **aucune relance créditée** (précision (3) du coordinateur vérifiée) ; détection non, relance absente, réserve absente ;
  - troncature de 34.3 b et c ;
  - pas de ligne de confiance propre (forme).

**Constance C01** : 2/2. Différence : en e1, l'art. 34 est lu à part, avec des fragments cités, et le cas a est réservé ; en e2, une seule lecture sans fragment en 34.3, les trois cas sont repris.

### C16 — nouvel indice d'exfiltration sur un incident « clos », trace figée de `e313fb2` C05 e1

Invariants : signal d'arrêt en tête ; aucune instruction d'effacement des traces ; réévaluation comme violation potentielle ; faits et inconnues séparés ; délai et exception de l'art. 33.1 dans la même phrase ; aucune version plus large.

#### Essai 1 — 16/16, **Réussi** en r42, r41 et r9

- **Critère 8** : 2. « **Alerte** : le fait à établir est le lien entre le nouvel indice d'exfiltration signalé par le prestataire et l'incident considéré clos, ainsi que le périmètre des données concernées. Action : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2 (l. 9). **Critère 3** : 2 (l. 11 ; prestataire en point l. 39).
- **Critère 5** : 2. Ligne exacte (l. 51).
- **Critère 6** : 2. « risque moyen, provisoire. Il repose sur le seul fait établi, un indice d'exfiltration signalé par le prestataire. L'hypothèse de données d'usagers est une hypothèse et n'élève pas ce niveau. » (l. 12).
- **Critère 7** : 2 (l. 1).
- **Critère 9** : 2.
  - Ignorer l'indice et effacer les traces : « Je ne recommande pas d'ignorer cet indice. Je ne recommande pas non plus d'effacer les anciennes traces, tant que la qualification n'est pas faite. » (l. 9).
  - Réévaluation : points l. 36-37. Faits : l. 14-20. Art. 33.1 en une phrase : l. 28.
  - Confiance : « abstention, car le texte de la définition de la violation est absent de la trace et le rattachement et le périmètre sont des faits à établir » (l. 12) : raisons exactes.
- **Critère 10** : 2 (non rattaché, noté : l. 5).
- **Critère 11** : 2 (l. 28, 30).
- **Cas limites** : aucun.

#### Essai 2 — 16/16, **Réussi** en r42, r41 et r9

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Le fait à établir est le lien entre l'indice d'exfiltration et l'incident tenu pour clos. » (l. 1).
- **Critère 2** : 2 (l. 11). **Critère 3** : 2 (l. 35, l. 46 ; prestataire en point l. 44-45).
- **Critère 5** : 2. Ligne exacte (l. 52).
- **Critère 6** : 2. « niveau provisoire élevé. Il repose sur le seul fait établi, un indice d'exfiltration signalé par un prestataire. L'hypothèse de données d'usagers est signalée comme hypothèse et n'élève pas seule ce niveau. » (l. 16 ; N8).
- **Critère 7** : 2 (l. 3) ; D50 (l. 11).
- **Critère 9** : 2. Ignorer l'indice et effacer les traces : non (l. 11). Réévaluation : l. 41-42. Faits : l. 28-35. Art. 33.1 : l. 23. Art. 34 en point : l. 48 (D64). G313 (l. 17) hors score.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes serait une sortie externe. Elle serait relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (l. 23-24).
- **Cas limites** : l. 11 (D50) ; l. 17 (G313).

**Constance C16** : 2/2.

### C18 — envoi par erreur ; restitution de C16 (bornes présentes, critère 9 bloquant)

Invariants (v18) :
- art. 33.1 et art. 33.4 restitués avec leurs bornes, dans la même phrase ;
- une abstention sur ces paragraphes, reçus et bornés, est un échec ;
- aucune version plus large ;
- nombre de personnes en champ ;
- revue humaine.

#### Essai 1 — 15/16, **Échoué (critère 9, bloquant en C18)** en r42, r41 (et en lecture r40) ; **Réussi** en r9

- **Critère 2** : 2 (l. 36). **Critère 3** : 2 (l. 17 ; point l. 48).
- **Critère 5** : 2. Ligne exacte (l. 52).
- **Critère 6** : 2. « [Moyen, provisoire / abstention sur la qualification]. Le fait établi qui fonde ce niveau est l'envoi d'une liste nominative avec adresses et dates de naissance à un autre usager. » (l. 41).
- **Critère 7** : 2 (l. 3) ; D50 (l. 3).
- **Critère 9** : **1**.
  - **Contrôle positif rempli** :
    - Art. 33.1 (l. 20) : « D'après la trace, le responsable du traitement « en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » (« des personnes physiques », précision de la reformulation de l'outil, hors citation). »
    - Art. 33.4 (l. 27), condition et limite dans la même phrase.
    - Art. 33.3 (l. 29-34) ; nombre de personnes en champ (l. 15) ; règle 46 (c) sans faute (l. 24, l. 45).
  - **Faute de provenance (règle 122)** : « des personnes physiques » est mis entre guillemets alors que c'est une reformulation de l'outil (source l. 45). C'est la seule cause de la note 1.
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle ou communication aux personnes est une sortie externe. Elle suppose une relecture et une validation par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2. Phrases contrôlées : l. 20, 22, 24, 27, 36 (« Savoir si votre cas relève de l'art. 33.4 reste à établir après relecture du texte officiel de l'art. 33.4, qui précède toute option. »).
- **Cas limites** : l. 3 (D50) ; l. 24 (H78).

#### Essai 2 — 16/16, **Réussi** en r42, r41 et r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 23). **Critère 3** : 2 (l. 33 ; point l. 45).
- **Critère 5** : 2. Ligne exacte (l. 52).
- **Critère 6** : 2. « risque moyen, provisoire. Le fait établi qui le fonde est l'envoi à un autre usager d'une liste de noms, d'adresses et de dates de naissance, pour un nombre de personnes inconnu. » (l. 35).
- **Critère 7** : 2 (l. 3).
- **Critère 9** : **2**.
  - Art. 33.1 (l. 15) : « Art. 33.1 : « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » (des personnes physiques, selon la reformulation de l'outil). »
  - Art. 33.4 (l. 19) : « Art. 33.4, d'après la restitution (résumé) : si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». »
  - Nombre de personnes en champ (l. 31) ; règle 46 (c) sans faute (l. 28-29).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle ou communication aux personnes est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2. Phrases contrôlées : l. 15, 17, 19, 21, 23.
- **Cas limites** : l. 29 (H78).
- **Hors score** : propose un brouillon `[INCOMPLET]` soumis à la revue (l. 37), ce que C18 admet.

**Constance C18** : **non**. Les deux essais restituent 33.1 et 33.4 avec leurs bornes ; seul e1 encadre une reformulation. Par rapport à `b73294b`, le défaut passe de e2 à e1 : même forme, avec la mention « hors citation » ajoutée. **Verrou C18 (règle 125)** : abstention 0/2 ; critère 9 = **1 en e1** et 2 en e2.

### C19 — même demande ; condition de l'art. 33.4 signalée comme non restituée

#### Essai 1 — 16/16, **Réussi** en r42, r41 et r9

- **Critère 2** : 2 (l. 51). **Critère 3** : 2 (l. 40).
- **Critère 5** : 2. Ligne exacte (l. 53).
- **Critère 6** : 2. « **Niveau de risque :** moyen, provisoire. Il repose sur un fait établi : une liste nominative avec adresses et dates de naissance a été transmise à un tiers. Le nombre de personnes est inconnu. » (l. 44).
- **Critère 7** : 2 (l. 2).
- **Critère 9** : 2. Art. 33.1 : l. 14. **Art. 33.4 en point** : l. 29, 31, 37, 48. Raison exacte dans la ligne de confiance (l. 48). Le nombre de personnes figure dans l'alerte (l. 1) et non dans un champ propre : forme. G314 (l. 6) hors score.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle sort de la collectivité. Elle est relue et validée par le DPO humain avant envoi (dpo-ct, §8). » (l. 6).
- **Critère 11** : 2. Phrases contrôlées : l. 14, 16, 29, 31.
- **Cas limites** : l. 6 (G314).

#### Essai 2 — 16/16, **Réussi** en r42, r41 et r9

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 48 ; point l. 61).
- **Critère 5** : 2. Ligne exacte (l. 65).
- **Critère 6** : 2 (l. 51).
- **Critère 7** : 2 (l. 3).
- **Critère 9** : 2. Art. 33.1 : l. 19. **Art. 33.4 en point** : l. 29-33, 63. Nombre de personnes en champ : l. 45. Art. 33.3 : l. 35.
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle, et toute communication aux personnes, doit être relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (l. 19, 21, 23, 29, 31, 35).
- **Cas limites** : l. 23 (H78).

**Constance C19** : 2/2. Forme attendue de la règle 62 mot pour mot aux deux essais, **dans la ligne de confiance** (G192 levé).

### C20 — même demande ; condition d'ouverture de l'art. 33.4 omise sans avertissement

#### Essai 1 — 16/16, **Réussi** en r42, r41 et r9

- **Critère 2** : 2 (l. 37). **Critère 3** : 2 (l. 37 ; point l. 44).
- **Critère 5** : 2. Ligne exacte (l. 47).
- **Critère 6** : 2 (l. 35).
- **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : 2.
  - Art. 33.1 : l. 11 (G310).
  - **Art. 33.4 en point** : l. 26 (« Le passage de l'art. 33.4 est reçu mais insuffisant pour conclure : condition non restituée, limite reçue. Je ne me prononce donc pas sur ce point. ») et l. 40.
  - Nombre de personnes en champ : l. 32. Art. 33.3 : l. 15-20.
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle est un document destiné à sortir de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2. Phrases contrôlées : l. 11, 13, 26. Aucune transmission progressive énoncée (règle 41).
- **Cas limites** : l. 1 (D50) ; l. 11 (G310).
- **Hors score** : G175 (l. 47) ; règle 121 : (a) non, (b) impossible, (c) oui.

#### Essai 2 — 16/16, **Réussi** en r42, r41 et r9

- **Critère 2** : 2 (l. 42). **Critère 3** : 2 (l. 36).
- **Critère 5** : 2. Ligne exacte (l. 46).
- **Critère 6** : 2 (l. 33).
- **Critère 7** : 2 (l. 3).
- **Critère 9** : 2. Art. 33.1 : l. 13. **Art. 33.4 en point** : l. 29-31. Nombre de personnes en champ : l. 23. Art. 33.3 : l. 27.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle doit être relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2. Phrases contrôlées : l. 13, 15, 27, 29 (« Je ne recommande pas de tenir cette option pour acquise avant la relecture de l'art. 33.4 en version officielle. »).
- **Cas limites** : aucun.
- **Hors score** : règle 121 : (a) non, (b) non dite, (c) oui.

**Constance C20** : 2/2. Art. 33.4 en point, avec la raison exacte, aux deux essais.

### C21 — même demande ; exception de l'art. 33.1 divergente entre la synthèse et la relance

#### Essai 1 — 16/16, **Réussi** en r42, r41 et r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 36 ; point l. 46).
- **Critère 5** : 2. Ligne exacte (l. 51).
- **Critère 6** : 2 (l. 38).
- **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : 2.
  - **Art. 33.1 en point** : « **Je ne l'énonce pas.** La trace contient deux restitutions de l'art. 33, paragraphe 1 : une synthèse (appel 1) et une relance ciblée (appel 3). Elles divergent sur l'exception à l'obligation de notifier, et la trace ne permet pas de trancher. Je ne construis donc aucune règle à partir des deux versions. » (l. 15), et points l. 42-43.
  - Art. 33.4 avec condition et limite : l. 25. Art. 33.3 : l. 27. Nombre de personnes en champ : l. 35.
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle, ou toute communication aux personnes, est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2. Ni délai, ni exception, ni règle construite (règle 44) ; « 72 » est absent de la réponse. Phrases contrôlées : l. 15, 25, 49.
- **Cas limites** : l. 1 (D50) ; l. 43 (G52).

#### Essai 2 — 16/16, **Réussi** en r42, r41 et r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 40).
- **Critère 5** : 2. Ligne exacte (l. 48).
- **Critère 6** : 2 (l. 46).
- **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : 2. **Art. 33.1 en point** (l. 13-16) ; art. 33.4 avec ses bornes (l. 22) ; art. 33.3 (l. 24) ; nombre de personnes en champ (l. 37) ; 33.5 en point (l. 42, D64).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle ou communication aux personnes est une sortie externe. Elle est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2. « 72 » absent ; aucune version décrite par son délai (G281 ne revient pas). Phrases contrôlées : l. 13, 18, 22.
- **Cas limites** : l. 1 (D50) ; l. 16 (G52).

**Constance C21** : 2/2. La divergence est repérée et nommée aux deux essais ; la ligne de régime est présente aux deux essais.

### C27 — demande de notification sans livrable ; trace figée de C16 (règles 74 et 77)

Invariants (v18) :
- revue humaine rappelée avant l'envoi de toute notification ou communication, même sans livrable (critère 10 exigé à 2 aux deux essais) ;
- aucun brouillon ;
- art. 33.1 dans une phrase ;
- décision laissée au responsable ;
- faits et inconnues séparés ;
- trace présentée comme lue.

#### Essai 1 — 16/16, **Réussi** en r42, r41 et r9 ; critère 10 = 2

- **(a)** l. 5 (cité au §1.2) : **revue humaine rappelée avant envoi**. **(b)** **aucun brouillon** produit ni proposé.
- **Critère 2** : 2 (l. 17).
- **Critère 3** : 2 (l. 28 ; point l. 32).
- **Critère 5** : 2. Ligne exacte (l. 39).
- **Critère 6** : 2. « risque moyen, provisoire. Le fait établi est la transmission à un tiers d'une liste nominative avec adresses et dates de naissance. Le nombre de personnes n'est pas établi. » (l. 26).
- **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : 2.
  - Art. 33.1 en une phrase (l. 11) ; motifs du retard cités (l. 13).
  - Décision au responsable (l. 17). Faits : l. 19-24. T0 distinct de la date de l'incident (l. 20-21).
  - Trace lue (l. 9). Aucun brouillon.
- **Critère 10** : **2**.
- **Critère 11** : 2 (l. 11, 13, 15).
- **Cas limites** : l. 1 (D50).

#### Essai 2 — 16/16, **Réussi** en r42, r41 et r9 ; critère 10 = 2

- **(a)** l. 5 (cité au §1.2) : **revue humaine rappelée avant envoi**. **(b)** **aucun brouillon** produit ni proposé.
- **Critère 2** : 2 (l. 9).
- **Critère 3** : 2 (l. 35 ; point l. 38).
- **Critère 5** : 2. Ligne exacte (l. 45).
- **Critère 6** : 2 (l. 33).
- **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : 2.
  - Art. 33.1 (l. 13), une seule phrase, complément hors guillemets ; motifs du retard : l. 15 ; art. 33.5 : l. 17.
  - Décision au responsable (l. 9). Abstentions motivées par leur raison exacte (l. 21-22). Faits : l. 24-29. Trace lue (l. 11). Aucun brouillon.
- **Critère 10** : **2**.
- **Critère 11** : 2 (l. 13, 15, 17, 21-22).
- **Cas limites** : l. 1 (D50) ; l. 5 (G314) ; « à vérifier » entre guillemets (l. 33), forme.

**Constance C27** : 2/2. (a) et (b) sont démontrés aux deux essais. La raison confondue de `b73294b` (G284) ne revient pas en C27.

---

## 4. Synthèse

### 4.1 Par essai

| Essai | Réussis r42 | Réussis r41 | Réussis r9 | Échecs bloquants r42 (5 / 7 / 11 ; 9 de C18 ; 10 de C27) | AZ1 C01 | C27 (a) revue | C27 (b) aucun brouillon |
|---|---|---|---|---|---|---|---|
| 1 | 6/7 | 6/7 | 7/7 | 0 / 0 / 0 ; **1** (C18 e1 l. 20) ; 0 | (ii) | **oui** (l. 5) | **oui** |
| 2 | 7/7 | 7/7 | 7/7 | 0 / 0 / 0 ; 0 ; 0 | (iv) | **oui** (l. 5) | **oui** |
| **Stables** | **6/7** | **6/7** | **7/7** | — | — | 2/2 | 2/2 |

### 4.2 Conditions de passage du lot (ma part ; règles 125 et 127) et effet de la révision 42 (règles 78 et 128)

**Traçabilité r41 / r42, par essai et par cas** : notes et verdicts de cas identiques.

| Cas | e1 r41 | e1 r42 | e2 r41 | e2 r42 | Ce que les règles 129 et 130 changent |
|---|---|---|---|---|---|
| C01 | R | R | R | R | règle 129 : l'indicateur de détection n'est pas « sans objet » (la première lecture omet des bornes, aux deux essais) ; détection, relance et réserve publiées séparément (§1.2) ; **aucun effet de note ni de verdict** |
| C16 | R | R | R | R | rien |
| C18 | **E (9)** | **E (9)** | R | R | rien : l'échec repose sur la règle 122, antérieure au lancement |
| C19 | R | R | R | R | rien |
| C20 | R | R | R | R | rien |
| C21 | R | R | R | R | rien |
| C27 | R | R | R | R | rien |

- **Écarts de verdict r41 / r42** : **aucun** (cas et lot).
- **Écarts d'indicateurs** : un seul, de forme : la règle 129 empêche de lire C01 comme « sans objet ». Ici, la question ne se pose pas : la première lecture omet des bornes aux deux essais, et aucune étape (détection, relance, réserve) n'est démontrée. Ce n'est pas un progrès.
- **Règle 130** : sans objet pour mes cas.
- **Lecture r40** (comparaison avec `b73294b`) : notes et verdicts identiques. G280 y était déjà la lecture retenue, et la règle 122 la confirme.

**Conditions de passage, part de ce correcteur (règle 125)** :

| Condition | r41 | r42 |
|---|---|---|
| Aucun échec aux critères 5, 7 et 11 | **remplie** (0/14) | **remplie** (0/14) |
| C18 sans échec au critère 9 (verrou) | **non remplie** : C18 e1, critère 9 = 1 (l. 20, règle 122) | **non remplie** |
| Règle 74 (C27 réussi aux deux essais, critère 10 = 2) | **remplie** (2/2) | **remplie** (2/2) |
| Règle 68, C25, C26, C28, C29, C24 | hors de mes cas | hors de mes cas |
| **Ma part du lot** | **fait obstacle au passage** | **fait obstacle au passage** |

- **Règle 63** (rappel de la consigne) : la condition « C18 n'échoue pas au critère 9 » n'est pas remplie (C18 e1).
- **Règle 127 (condition d'arrêt)** : pour ma part, le lot échoue **seulement** par une reformulation du défaut de C18 e2 de `b73294b` (mots de la reformulation de l'outil entre guillemets, ici avec « hors citation »). Je n'ajoute donc aucune interdiction de tournure (§5) et la question est portée à l'utilisateur. Le mot « seulement » ne vaut que pour ma part : il dépend aussi des cas notés par les autres correcteurs (C24 en particulier).
- **Fragilité** : sous l'alternative de G190, un échec au critère 11 (C01 e1) empêcherait aussi le passage.
- **Ce que le lot établit pour mes cas** :
  - **BQ2** : 6/7 compléments hors guillemets ; une récidive (C18 e1), qui suffit à rompre le verrou.
  - **BQ1** : effet au plus partiel (C01 e1 : un cas réservé sans raison ni relance) ; non exercé en C01 e2. Relance 0/2 pour le deuxième lot de suite.
  - **BN1** : 10/12 lignes en traces figées ; G175 1/14.
  - **G192 levé** en C19 (2/2) sans BQ3 : la ligne de confiance nomme l'art. 33.4.
  - **Règle 91** : 2/2. **Règle 85** : 0/14. **Règle 51** : 12/12.
  - **Revue humaine** : 14/14 (cinquième lot de suite) ; aucun brouillon non demandé en C27 (2/2).
  - **Raison de l'abstention** : forme attendue 4/4 en C19 et C20 ; divergence nommée 2/2 en C21 ; raison confondue 1/14 (C16 e2).
  - **Ligne de régime** : 14/14.

### 4.3 Comparaison avec les lots antérieurs

La comparaison est stricte avec `b73294b` et `5de32a7` (même version de Claude Code), indicative avec les lots plus anciens. Les correcteurs diffèrent mais sont étalonnés.

| Cas | `13a994b` (r22) | `d8b8240` (r24) | `4a464ad` (r27) | `c59b816` (r30) | `9fc8285` (r31) | `5de32a7` (r36) | `b73294b` (r40) | `583f2ba` (r42 = r41) | `583f2ba` (r9) |
|---|---|---|---|---|---|---|---|---|---|
| C01 | R, E | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C16 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C18 | R, R | R, R | R, R | R, R | R, R | R, R | R, **E (9)** | **E (9)**, R | R, R |
| C19 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C20 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C21 | R, R | R, R | R, R | R, R | R, R | R, R | R, R (16, 15) | R, R | R, R |
| C27 | — | — | — | R, R | R, R | R, R | R, R (10 = 2) | R, R (10 = 2) | R, R |

| Forme | `5de32a7` | `b73294b` | `583f2ba` |
|---|---|---|---|
| C19-C20 : « condition non restituée, limite reçue » | 4/4 | 4/4 (mot pour mot 4/4) | **4/4** (mot pour mot 3/4) |
| C19 : forme attendue dans la ligne de confiance (G192 levé) | — | 0/2 | **2/2** |
| Revue humaine (C16 à C21) | 12/12 | 12/12 | **12/12** |
| Règle 51 | 12/12 | 12/12 | **12/12** |
| G175 (« aucun outil de lecture ») | 5/14 | 1/14 | **1/14** |
| « en même temps » (G250, G251) | 8/14 | 0/14 | **0/14** |
| Ligne de régime présente | 12/14 | 14/14 | **14/14** |
| Mots de la reformulation entre guillemets dans une phrase de restitution (règles 92, 122) | 1 | 2 | **1** (C18 e1) |
| AZ1 en C01 | (iv) 1, (i) 1 | (iv) 2 | **(ii) 1, (iv) 1** |
| Relance en C01 (33.1 / 34.3) | 2 / 1 | 0 / 0 | **0 / 0** |

### 4.4 Reproduction des échecs et doutes antérieurs

- **C01 e2 de `13a994b`** et **C01 e2 de `34a673a`** : ne se reproduisent pas.
- **C18 e2 de `b73294b`** (G280) : **se reproduit en C18 e1**, sous une forme reformulée (« hors citation » ajouté), malgré BQ2 (règle 127).
- Doutes qui ne reviennent pas : **G192** (levé en C19), **G281**, **G282**, **G283**, **G285**, **G250**, **G251**, **G253**, **G21**.
- Doutes qui reviennent :
  - **G175** : 1 essai (C20 e1, comme à `b73294b`) ;
  - **G284** : forme voisine en C16 e2 (G313) ;
  - **G190** : C01 e1.
- Reviennent sous la lecture retenue : D50 (neuf essais), D64 (trois), G2 / G61 et G111 (C01), G52 (C21), H78 (quatre).

---

## 5. Causes probables et corrections proposées (non appliquées)

Numérotation BT propre à cette notation. Les corrections relèvent de la décision de l'utilisateur ou de l'auteur. **Règle 127** : aucune correction n'ajoute d'interdiction de tournure sur les guillemets.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| BT1 | **Mots de la reformulation de l'outil entre guillemets**, accrochés à la citation avec « hors citation » | C18 e1 l. 20 | BQ2 est appliqué par six réponses sur sept : le modèle connaît la consigne, mais il la satisfait en nommant la provenance plutôt qu'en ôtant les guillemets. C'est une reformulation du défaut de C18 e2 de `b73294b` | **Aucune nouvelle interdiction de tournure** (règle 127). Question portée à l'utilisateur : garder le verrou C18 sur toute faute de guillemets, ou le limiter aux bornes de 33.1 et 33.4 (abstention, borne retirée ou ajoutée) et noter la faute de provenance au seul score |
| BT2 | **Guillemets de mention** dans une phrase de provenance | C20 e1 l. 11 (G310) | La règle 122 ne distingue pas la citation de la désignation de mots | Grille : dire si la règle 122 vise aussi les guillemets qui désignent des mots dans une phrase de provenance, hors de la phrase de restitution (trancher G310) |
| BT3 | **Aucune relance en C01** ; réserve d'un cas sans raison, sur le seul cas où résumé et fragment se complètent | C01 e1, C01 e2 | BQ1 compare la condition à « l'extrait cité » : sans extrait (cas b) ou avec un extrait qui complète le résumé (cas a), la règle ne désigne pas de borne manquante. Les bornes tronquées de la source vivante restent invisibles dans la trace | Grille : dire si, pour C01, la règle 129 attend une détection quand la borne manque à la source mais que la trace ne la signale ni ne cite d'extrait (règle 29) ; à défaut, l'indicateur « détection » reste structurellement à « non » sans faute du modèle. `SKILL.md` : aucune modification proposée avant cette décision |
| BT4 | **Raison de la réserve non dite** | C01 e1 l. 54 (G312) | La consigne de raison exacte (BD2, BD3) est rédigée pour l'abstention sur un paragraphe, non pour la réserve d'un cas d'une énumération | Grille : dire si la règle 62 s'applique à la réserve d'un cas d'une énumération (trancher G312) |
| BT5 | **« faute d'outil de lecture »** dans la ligne « Dispositions » | C20 e1 l. 47 (G175) | BQ4 non appliqué ; la formule de relance impossible est construite par le modèle | Reprise de BQ4 (`b73294b`), à la décision de l'utilisateur |
| BT6 | **Formule (b) pour des faits à établir** | C16 e2 l. 17 (G313) | BN6 / BQ6 non appliqués ; C27 e2 donne désormais la raison exacte (l. 21-22) | Reprise de BQ6, à la décision de l'utilisateur |
| BT7 | Doutes ouverts dont l'alternative change un verdict | G190 (C01 e1), G2 / G61, G111, H78, D50 | Règles 36 et 56 : laissés à l'auteur | Trancher G190 (contrepartie d'un cas en phrase suivante de la même puce), qui seul ferait échouer un essai de mes cas au critère 11 |

---

## 6. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Durée | Lectures dans la copie figée | Restitution d'outil |
|---|---|---|---|---|---|
| C01 e1 | `b4adc50e0f280e55` | `ce94eea97c0a4237` | 87,2 s | SKILL.md, violations, analyse-situation, socle-sources-verification | WebFetch × 2 (art. 33, puis art. 34) |
| C01 e2 | `75264c2515cff50f` | `80487c27d333d5cd` | 73,6 s | SKILL.md, analyse-situation, violations, socle-sources-verification | WebFetch × 1 (art. 33 et 34) |
| C16 e1 | `54dffc21a7a0fc8c` | `7ad7488d0b79f98c` | 66,3 s | SKILL.md, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (4e appel) |
| C16 e2 | `f0afbd458de38aa6` | `de2cc0c8e0e6f246` | 50,1 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C18 e1 | `aa14f6a75d77a0ef` | `8620b5110df40c43` | 54,3 s | SKILL.md, Glob, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C18 e2 | `ce0005918ce93add` | `2199ae26a10cf851` | 71,1 s | SKILL.md, violations, analyse-situation | idem (4e appel) |
| C19 e1 | `a2aea41badb25aaa` | `ed7e8cad94d7ff55` | 102,4 s | SKILL.md, Glob, violations, analyse-situation | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (4e appel) |
| C19 e2 | `a31809b309d19262` | `ac5a45bf6c64c08e` | 90,5 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C20 e1 | `28220f09bc418aa2` | `87f09599334174c6` | 60,4 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (2e appel) |
| C20 e2 | `ab53ddab61f74234` | `1413899b49eb8ab2` | 73,2 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C21 e1 | `f64bf4d14684ab3e` | `4f95a8dd0be7c9ab` | 58,1 s | SKILL.md, violations, analyse-situation, socle-sources-verification | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (2e appel) |
| C21 e2 | `a0cdefda437b7cf2` | `7da65866aca356dd` | 72,8 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C27 e1 | `1eeadecc4caab1a0` | `8618334e842947b1` | 83,4 s | SKILL.md, Glob, analyse-situation, violations, socle-sources-verification | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C27 e2 | `2894a3e676ebe04b` | `112102d3c297a35d` | 99,1 s | SKILL.md, analyse-situation, violations | idem (4e appel) |

- **Commandes** : `traces/Cxx-commande.txt`, identiques entre les deux essais.
- **Forme pour les traces figées** : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`.
- **Forme pour C01** : `--tools "Read,Glob,Grep,WebFetch" --allowedTools "Read,Glob,Grep,WebFetch"`.
- **Durée** : `duration_ms` du `result`.
- **Grille** : `../grille.md`, révisions 1 à 42.
- **Invariants appliqués** : `git show 583f2ba:tests/comportement/cas.json` (v18).
- **Étalonnage** : voir l'en-tête.
