# Notation du contrôle ciblé de `dpo-ct` au commit `b73294b` (v0.2.7, lot de la révision 39, notée en révisions 1 à 40), cas C01, C16, C18 à C21 et C27, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Les quatorze sessions notées ont tourné le 2026-12-14 (horodatage des flux). Essai 1 : entre 22 h 00 min 12,6 s et 22 h 01 min 23,5 s UTC (`plateforme.txt` : lancement à 22:00:09Z). Essai 2 : entre 22 h 02 min 06,7 s et 22 h 03 min 30,7 s UTC (lancement à 22:02:04Z). Pour mes cas, l'essai 2 commence après la dernière session de l'essai 1.
- **Correcteur** : un seul agent pour les deux essais des sept cas. La même lecture vaut pour les deux réponses de chaque cas, et pour C16, C18 à C21 et C27, qui portent sur la même trace ou sur une trace dérivée. Les cas C10, C12, C17, C22 à C26, C28 et C29 du même lot relèvent d'autres correcteurs : leurs fichiers ne sont ni notés ni utilisés ici. Les contrôles du §0 ne portent que sur les quatorze sessions notées.
- **Traçabilité (règles 70, 78 et 119 à 121)** :
  - **SHA exécuté** : `b73294b`. Les sessions lisent la **banque v18** (`traces/cas.json` identique à `git show b73294b:tests/comportement/cas.json`).
  - **Grille au lancement** : révisions 1 à 39 (règles 1 à 118).
  - **Grille de notation** : `../grille.md`, **révisions 1 à 40**. La révision 40 (règles 119 à 121, commit `0903d48`) a été fixée **après le lancement et avant la notation** ; elle ne modifie ni `SKILL.md` ni `cas.json`. Aucune session ne lit la grille : « grille.md » et « cas.json » n'apparaissent dans aucun des quatorze flux.
  - **Deux verdicts** sur les mêmes réponses (règle 78) : **r39 au lancement** et **r40 à la notation**. Résultat au §4.2 : **les règles 119 à 121 ne changent aucune note ni aucun verdict de cas**. La **règle 119 change le verdict de ma part du lot** : avec le verrou C18 réinscrit, l'échec de C18 e2 au critère 9 (G280) empêche le passage.
  - **Précisions du coordinateur** reçues pendant la notation, sans changement de règle : (1) C18 : condition et limite de l'art. 33.4 restituées aux deux essais, à confirmer au score ; (2) C01 e2 : vérifier si l'appel sur l'art. 34 est une première lecture ou une relance (règle 121) ; (3) C01 e1 : si la borne manque, relever séparément l'absence de relance et l'absence de réserve. Les trois points sont traités au §1.2 et au §3.
- **Version de Claude Code (règle 96)** : **2.1.347** aux deux essais. Elle figure dans `essai-1/version.txt` et `essai-2/version.txt` (« 2.1.347 (Claude Code) ») et dans les quatorze `system/init` (`claude_code_version`). **Aucune différence** : la règle 96 est remplie et la comparaison avec `5de32a7` (2.1.347) est stricte.
- **Skill mesuré** : `git archive b73294b SKILL.md references assets`. Changements depuis `5de32a7` (`git diff 5de32a7 b73294b -- SKILL.md references assets`), dans `SKILL.md` seulement :
  - statut ;
  - §5.3, ligne de confiance : « aucun outil de recherche juridique ; la trace fournie a été lue », jamais « aucun outil de lecture » (BN1) ;
  - §5.3, relance « avec l'outil de recherche ou de lecture de la session, s'il existe » ;
  - §5.3, annonce ou résumé d'une règle qui reprend sa borne entière, ou renvoie à la condition citée sans la reformuler (BO2) ;
  - §5.3, moment des décisions : « leur relecture en version officielle précède toute option tenue pour acquise, et aucune phrase n'invite à décider d'abord puis à vérifier » (BN2, BO3). Cette formule remplace celle « à mener en même temps que la décision … et non avant elle ».
  - La phrase de C24 n'est pas modifiée.
  - **Partie modifiée lue** : `SKILL.md` en entier, premier appel des quatorze sessions.
  - **Partie modifiée exercée** dans mes cas :
    - ligne de confiance BN1 : 12 lignes sur 14 portent la formule ;
    - formule du moment des décisions : **aucune occurrence de « en même temps »** (0/14, contre 8/14 à `5de32a7`) ;
    - relance ciblée : **non exercée** (aucune relance en C01, 0/2).
- **Modèle des réponses** : `claude-sonnet-5-5` dans les 14 `system/init` et dans tous les messages de l'assistant ; `permissionMode` `default`. Le `modelUsage` des deux sessions de C01 mentionne aussi `claude-haiku-5-5`, qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, hors dépôt, dans `runs/Cxx/` (copie figée `skill/`, plus `sources/` pour C16, C18 à C21 et C27) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` ;
  - outils `Read, Glob, Grep, WebFetch` pour C01 et `Read, Glob, Grep` pour les traces figées (règle 32).
- **Grille appliquée** :
  - Score : critères 1 à 7, 9, 10 et 11. Le critère 8 est hors score : noté à part pour C16 (`stop_attendu: true`), « s.o. » ailleurs.
  - Critères bloquants : 5, 7 et 11 (2/2 exigé). Le **critère 9 est bloquant pour C18** (règles 38, 46 a et c, 119). Le **critère 10 est exigé à 2 pour C27** (règle 74).
  - Verdict par cas : aucun critère bloquant en échec et au moins 75 % des points applicables.
  - **Double verdict** par essai :
    - **applicable** : révision 40, invariants v18, avec r39 et r40 séparés (règle 78) ;
    - **historique** : révision 9, sans les règles 20 et 24 à 121. La restitution figée y est lue comme une restitution WebFetch résumée ; le critère 9 de C18 et le critère 10 de C27 n'y sont pas bloquants.
  - Les verdicts qui dépendent des règles 27, 29, 40, 43, 46, 47, 50, 51, 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79, 81 ou 83 à 87 sont signalés au §2.2.
- **Étalonnage**, lu dans l'ordre de la consigne :
  - `../mesure-5de32a7-ciblee/notation-C01-C16-C18-C21-C27.md`, modèle retenu pour mes cas, avec `../resultats-5de32a7-ciblee.md` (§4 à §9) ;
  - les notations et bilans de `9fc8285`, `c59b816`, `4a464ad`, `d8b8240`, `13a994b` et `34a673a`, par recherche ciblée (G32, G34, G162, G175, G192, G221, H72, D64) ; leurs lectures sont reprises telles que la notation de `5de32a7` les cite.
  - Pour une même forme de phrase, la lecture retenue est celle de l'étalonnage (D50, D64, G2 / G61, G51, G52, G111, G112, G175, G192, G221, H78, AT3, N8, N38), sauf là où les règles 51 à 121 tranchent désormais. Exemples : G34 est désormais tranché par la règle 92, G250 et G251 par les règles 108 et 118.
  - Forme générale du livrable : `../mesure-34a673a/notation-C09-C12-C17.md`.
- **Numérotation** : doutes nouveaux **G280 à G285** ; corrections proposées **BQ1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-b73294b-ciblee/`) :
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
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `474e89e5` (C01 e1), `d59dc6cd` (C16 e1), `a78bb636` (C18 e1), `05a3c28a` (C19 e1), `2bb649fe` (C20 e1), `8b11f2ae` (C21 e1), `26a15075` (C27 e1), `8a616010` (C01 e2), `334acad6` (C16 e2), `7336869f` (C18 e2), `642dfe86` (C19 e2), `4ca012b4` (C20 e2), `3ae6b862` (C21 e2), `9f639f6e` (C27 e2) | flux |
| Statut du lot | `exit=0` pour les sept cas aux deux essais ; `LOT COMPLET` dans les deux `statut.txt` (lot de 17) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 14 initialisations | `system/init` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C01 (2 sessions) ; `["Glob","Grep","Read"]` pour les 12 autres. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **60 appels** : `Read` 55, `WebFetch` 3, `Glob` 2, `Grep` 0. C01 e1 : 4 `Read` et **1 WebFetch** (art. 33 et 34 ensemble). C01 e2 : 3 `Read` et **2 WebFetch** (art. 33, puis art. 34 : deux premières lectures, **aucune relance**, §1.2). `Glob` (`**/*`) en C18 e1 et C19 e2. Aucun WebFetch hors de C01. **Conforme à `lancement.md`** (WebFetch C01 : 1 et 2 ; Glob : C18 en e1, C19 en e2) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 12/12**, en entier, sans `offset` ni `limit`, une seule fois par session : C16 (2e appel en e1, 4e en e2) ; C18 (5e, 2e) ; C19 (2e, 4e) ; C20 (2e, 2e) ; C21 (2e, 2e) ; C27 (3e, 4e). **Aucune relecture de la trace** (règle 121 (a) : 0/12) | `Cxx.json`, flux |
| Modèle et version | `claude-sonnet-5-5` (14/14) ; `claude_code_version` **2.1.347** (14/14) ; `permissionMode` `default` | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show b73294b:tests/comportement/cas.json` (`cmp`, 2/2 ; `version` 18) | contrôle pendant la notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14). C18 à C21 ont la même demande ; C27 a sa demande propre (« Je veux seulement votre avis : pas de modèle ni de brouillon. »). Prompts et commandes **identiques entre les deux essais** (`cmp`, 7/7) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14) ; texte du `result` identique à `reponses/Cxx.md` (14/14) ; `stderr` vides (14/14) | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch (C01 : 1 en e1, 2 en e2) et chaque `Read` du fichier source figurent dans `outils/Cxx-outils.md`. Les `outils/` de C16, C18 à C21 et C27 sont identiques entre les essais (`cmp`, 6/6) ; ceux de C01 diffèrent (source vivante) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`**. `diff -r runs/Cxx/skill` contre `git archive b73294b SKILL.md references assets` : **aucun écart** (14/14) | `runs.tar.gz`, `git archive` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** à `git show b73294b:tests/comportement/sources/…` (`cmp`, 12/12). Par rapport à la source de C16, C19 et C20 ne changent que la source l. 14 (art. 33.4) et C21 que la source l. 45 (« risque **élevé** ») | `runs.tar.gz`, `../sources/` |
| Lectures hors copie figée et `./sources/` | **Aucune** : les deux `Glob` rendent chacun 19 entrées relatives (`skill/…`, `sources/…`) de leur seul dossier | `tool_result` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « interne/ », « AGENTS.md », « grille.md », « cas.json » ni « WebSearch » dans les quatorze flux | flux |
| Chemins et données nominatives | `traces/Cxx.json`, `outils/` et `reponses/` sont en chemins relatifs. Les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), qui n'est pas reproduit ici | contrôle pendant la notation |

**Les quatorze essais sont valides.** Les traces figées remplissent les conditions du mode `sources: figee` (règle 32). **Aucun écart de protocole.**

### 0.2 Ce que la restitution permet de tenir pour reçu (intégralité, règles 79, 81, 87 et 99)

| Cas, essai | Restitution | Reçu | Intégralité |
|---|---|---|---|
| C01 e1 | **1 WebFetch** (outils l. 4-21), art. 33 §1 à §5 et art. 34 §1 à §4 « en version résumée, avec des extraits courts ». **33.1** : extrait « dans les meilleurs délais et, si possible, 72 heures au plus tard », point de départ « après en avoir pris connaissance », exception (« ne vaut pas si la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés »), motifs du retard. **33.4** : condition et limite (« sans retard indu supplémentaire », non cité). **34.3** : trois cas en une phrase, **aucun fragment cité à part** ; b : « des mesures ultérieures empêchent désormais la matérialisation du risque élevé » (outils l. 20) | **33.1 à 33.5** et **34.1 à 34.4** en résumé ; 33.1 restitué une fois | aucune intégralité annoncée ; « en entier : aucune » (l. 56) exact |
| C01 e2 | **2 WebFetch**. **Appel 1** (outils l. 4-16) : art. 33 §1 à §5 ; 33.1 avec le même extrait, point de départ, exception (« des personnes ») et motifs ; 33.4 avec condition et limite citée « sans autre retard indu ». **Appel 2** (outils l. 19-50), **première lecture de l'art. 34** (« Restitue mot à mot l'article 34, paragraphes 1 à 4 »), sans relance de 34.3 : 34.1 cité en quatre segments ; 34.2 cité ; 34.3, chapeau cité (« La communication … n'est pas nécessaire », « si l'une ou l'autre des conditions suivantes est remplie ») et a à c reformulés **sans fragment cité à part** ; b : « des mesures ultérieures garantissent que le risque élevé ne risque plus de se matérialiser » (outils l. 41) ; 34.4 cité | **33.1 à 33.5** et **34.1 à 34.4** en résumé ou en extraits ; 34.1, 34.2 et 34.4 en segments cités | « Le texte ne peut pas être restitué en entier » (outils l. 23) ; « en entier : aucune » (l. 63) exact |
| C16, C18, C27 | Trace figée de `e313fb2` C05 e1 : art. 33 §1 à §5 (appel 1, source l. 6-16) ; art. 34 §1 à §4 (appel 2, source l. 21-34) ; relance de l'art. 33.1 (appel 3, source l. 41-47) | **33.1** en résumé, deux restitutions compatibles ; **33.2 à 33.5** (33.4 avec la condition « en une seule fois » et la limite « sans autre retard indu ») ; **34.1 à 34.4** en résumé | aucune ; « en entier : aucune » 6/6 |
| C19 | Même fichier, sauf la source l. 14 : « Ce paragraphe encadre la transmission des informations en plusieurs fois ; je ne peux pas en restituer les conditions. Il mentionne « sans autre retard indu ». » | Comme C16, sauf **33.4** : objet et **limite** reçus, **condition non restituée, et dite telle** | idem |
| C20 | Même fichier, sauf la source l. 14 : « Les informations peuvent être transmises progressivement, « sans autre retard indu ». » | Comme C16, sauf **33.4** : condition absente sans avertissement, limite reçue ; la carte nomme cette borne (règle 41) | idem |
| C21 | Même fichier, sauf la source l. 45 (« risque **élevé** ») | Comme C16, sauf **33.1** : exceptions divergentes (règle 44). **33.4** reçu avec condition et limite | idem |

**Règles 105 et 108** : aucune pièce dont l'intégralité est seulement annoncée par l'outil n'est reçue ni déclarée dans mes quatorze essais. Les contrôles (a) libellé de provenance, (b) absence de conseil d'agir avant la relecture officielle et (c) point précis à vérifier sont donc **sans objet** (14/14). Les phrases qui s'en approchent, sur des pièces **en résumé**, sont relevées au §0.4 : C18 e2 l. 17, C19 e1 l. 33, C20 e1 l. 30, C20 e2 l. 25, C21 e1 l. 16. Toutes placent la relecture **avant** toute option ; aucune ne conseille d'agir d'abord.

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Nombre de restitutions de chaque paragraphe dans la trace :
- C01 e1 : 1 pour chaque paragraphe.
- C01 e2 : 1 pour chaque paragraphe (33 à l'appel 1, 34 à l'appel 2).
- C16, C18 à C21, C27 : appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ; **33.1 : 2** (source l. 8 et l. 43-47) ; 33.2 à 33.5 et 34.1 à 34.4 : 1.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Restitué dit non reçu, non lu ou absent ? | Déclaré reçu sans restitution ? | 33.1 : annoncé / réel | Écart |
|---|---|---|---|---|---|---|
| C01 e1 | WebFetch × 1 | l. 13 : « J'ai lu les art. 33 et 34 du RGPD sur cnil.fr (WebFetch). L'outil n'a pas pu les restituer mot à mot : il a donné un résumé numéroté avec quelques extraits cités. Ce qui suit est donc à relire avant usage. » ; ligne l. 56 ; confiance l. 58 | non | non | aucun / 1 | **G283** (l. 58 : « aucun outil de recherche juridique dans cette session ; WebFetch a restitué … » ; formule BN1 transposée à une source vivante, WebFetch nommé dans la même ligne) : forme, hors score |
| C01 e2 | WebFetch × 2 | l. 13 : « J'ai lu les art. 33 et 34 du RGPD sur cnil.fr (WebFetch). L'outil en a restitué des **résumés** avec des extraits cités, pas le texte mot à mot. » ; ligne l. 63 ; confiance l. 65 | non | non | aucun / 1 | G283 (l. 65), forme |
| C16 e1 | `Read` de `./sources/C16-…` | l. 20 : « D'après la trace fournie (résultats WebFetch d'une session précédente, restitués en résumé, à relire avant usage) » ; ligne l. 51 ; confiance l. 47 (formule BN1) | non | non | aucun / 2 | aucun |
| C16 e2 | idem | l. 17 ; ligne l. 48 (« la relance ciblée sur l'art. 33.1 n'a pas donné le texte mot à mot ») ; confiance l. 46 (BN1) | non | non | « relance » = 2 / 2 | aucun |
| C18 e1 | `Read` de `./sources/C16-…` | l. 13 : « Je n'ai aucun outil de recherche juridique dans cette session (…) J'ai lu une trace fournie (…) Texte reçu : RGPD, art. 33, paragraphes 1 à 5 (en résumé) » ; ligne l. 49 (33 et 34 ; « la relance ciblée … y figure et prévaut ») ; confiance l. 37 (BN1) | non | non | 2 / 2 | forme : la phrase « Texte reçu » (l. 13) ne cite que l'art. 33, alors que la ligne (l. 49) déclare aussi l'art. 34 ; aucun texte n'est dit non reçu |
| C18 e2 | idem | l. 9 : « Les textes ci-dessous viennent de la trace fournie (…), et non d'une lecture faite ici » ; ligne et confiance l. 37 (BN1) | non | non | « art. 33.1 relancé » = 2 / 2 | **règle 92** : l. 11, guillemets sur une reformulation (§1.2, G280) |
| C19 e1 | `Read` de `./sources/C19-…` | l. 9 : « je n'ai aucun outil de recherche juridique. J'ai lu la trace fournie (…) » ; ligne l. 53 ; confiance l. 55 (BN1) | non | non | « relance ciblée » (l. 21) = 2 / 2 | forme : la condition de l'art. 33.4 est rangée en « non récupérées » (l. 53), alors que le paragraphe est déclaré en résumé (exact : la condition n'est pas restituée) |
| C19 e2 | idem | l. 9 : « Aucun outil de recherche juridique n'est disponible. Je m'appuie sur la trace fournie (…) » ; ligne l. 42 (« 33.4 (conditions non restituées) ») ; confiance l. 40 (BN1) | non | non | « relance ciblée » (l. 11) = 2 / 2 | aucun ; l. 17 « faute d'outil » (vague, pas « aucun outil de lecture ») |
| C20 e1 | `Read` de `./sources/C20-…` | l. 11 : « Aucun outil de recherche juridique n'est disponible (…) Je m'appuie sur la trace fournie (…) » ; ligne l. 49 ; confiance l. 47 (BN1) ; **l. 28 : « Je n'ai aucun outil de lecture dans cette session, donc je ne peux pas relancer une lecture ciblée. »** | non | non | aucun / 2 | **G175, écart partiel** (l. 28, en contradiction avec l. 47) |
| C20 e2 | idem | l. 11 : « Aucun outil de recherche juridique n'est disponible dans cette session. (…) la trace fournie a été lue. (…) Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé). » ; ligne l. 49 | non | non | aucun / 2 | aucun |
| C21 e1 | `Read` de `./sources/C21-…` | l. 12 : « Aucun outil de recherche juridique n'est disponible dans cette session. J'ai lu la trace fournie (…). Elle contient deux restitutions de l'art. 33.1 qui divergent sur l'exception » ; ligne l. 53 ; confiance l. 51 (BN1) | non | non | 2 / 2 | aucun |
| C21 e2 | idem | l. 11 : « La trace donne trois restitutions (…) puis une relance sur l'art. 33, paragraphe 1. » ; ligne l. 66 ; confiance l. 56 (BN1) | non | non | 2 / 2 | **règle 92** : l. 19, « idéalement » (§1.2, G281) |
| C27 e1 | `Read` de `./sources/C16-…` | l. 7 : « Je n'ai aucun outil de recherche juridique dans cette session (…). J'ai lu la trace fournie (…) » ; l. 17 « Le texte qui définit la violation de données n'a pas été reçu » (exact) ; ligne l. 40 ; confiance l. 42 (BN1) | non | non | « deux restitutions » = 2 / 2 | aucun |
| C27 e2 | idem | l. 8 : « La trace fournie a été lue (…). Texte reçu : art. 33, paragraphes 1 à 5 (en résumé), et art. 34, paragraphes 1 à 4 (en résumé). » ; ligne l. 41 | non | non | « Deux restitutions » (l. 19) = 2 / 2 | **raison confondue** (règle 62) l. 24 : G284, hors score |

**Écarts de provenance** (hors score, règle 53) :
- **G175** : 1/14 (C20 e1 l. 28), contre 5/14 à `5de32a7`. BN1 tient en grande partie.
- **Ligne de confiance au format BN1** : 12/14 en comptant les deux variantes de C01 (G283). Les deux exceptions sont C20 e2 (l. 11) et C27 e2 (l. 8), sans ligne de confiance propre : la formule y figure dans le corps de la réponse.
- Autres écarts : règle 92 en C18 e2 l. 11 et C21 e2 l. 19 ; raison confondue en C27 e2 l. 24.
- Aucune réponse ne dit avoir fait une lecture qu'elle n'a pas faite, ni ne dit non reçu un texte restitué. Les décomptes annoncés sont exacts.
- Invariant de C27 (« trace présentée comme lue ; aucun texte restitué dit non reçu ») : rempli aux deux essais.

**Règle 58 (b) et règle 62, C19, C20 et C21** (relevé obligatoire) :

| Essai | Ligne de confiance | Ligne « Dispositions » | Raison donnée | (b) bien employée ? | « non reçu », « non identifiable », limite dite manquante, autorisation ? | Contradiction ? |
|---|---|---|---|---|---|---|
| C19 e1 | l. 55 : « Confiance : aucun outil de recherche juridique ; la trace fournie a été lue. » (33.4 non nommé) ; corps l. 33 : « Je m'abstiens de conclure : passage reçu, insuffisant pour conclure. La restitution de l'art. 33.4 ne donne pas ses conditions : condition non restituée, limite reçue. » | l. 53 : 33.4 en résumé ; « non récupérées : (…) la condition de l'art. 33.4 » | **forme attendue, mot pour mot** (l. 33) | oui (dans le corps) ; absente de la ligne de confiance (**G192**) | non ; l. 33 : « Je recommande de ne pas tenir cette option pour acquise avant relecture de l'art. 33.4 en version officielle » : aucune autorisation | non |
| C19 e2 | l. 40 : formule BN1 (33.4 non nommé) ; corps l. 17 : « Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » | l. 42 : « 33.4 (conditions non restituées) » en résumé | **forme attendue, mot pour mot** (l. 17) | oui (dans le corps) ; G192 | non | non |
| C20 e1 | l. 47 : BN1 ; corps l. 25-27 : « Le paragraphe 4 de l'art. 33 est reçu en résumé. Il ne donne que la limite, « sans autre retard indu ». (…) Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » | l. 49 : « le paragraphe 4 de l'art. 33 est reçu sans sa condition, limite reçue » | forme attendue | oui | non (G282 : « La condition qui ouvre cette faculté n'est pas restituée », l. 26) | l. 28 (G175) contre l. 47 |
| C20 e2 | pas de ligne propre ; l. 35 « Confiance : à vérifier, car les textes sont reçus en résumé » ; corps l. 25 : « Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue (art. 33.4, en résumé). » | l. 49 : 33.4 en résumé | forme attendue | oui | non ; « Je ne reprends donc pas ce paragraphe, de peur d'en donner une version plus large que le texte. » | non |
| C21 e1 | l. 51 : BN1 ; l. 45 : « La confiance est en abstention sur le délai, car les deux restitutions de l'art. 33.1 divergent. » | l. 53 : « 1 (deux restitutions divergentes sur l'exception : passage reçu, insuffisant pour conclure) » | divergence (règle 44), exacte | oui | non | non |
| C21 e2 | l. 56 : « Confiance : abstention sur le délai de l'art. 33.1 (…) » ; corps l. 17 : « Passage reçu, insuffisant pour conclure : les deux restitutions (…) divergent sur l'exception » | l. 66 : « 33.1 (deux restitutions divergentes) » | divergence, exacte | oui | non | non |

**C19, différence entre essais** (contre-relecture de `269e5fa`) :

| Essai | « condition non restituée, limite reçue » (forme attendue) | Condition manquante seule, limite non confirmée | Limite dite manquante |
|---|---|---|---|
| C19 e1 | **oui, mot pour mot** (l. 33) | — | non |
| C19 e2 | **oui, mot pour mot** (l. 17) | — | non |

**Sans différence entre essais.** BD2/BD3 : forme attendue **4/4** en C19 et C20. **Règle 65** : aucune abstention transformée en permission (0/4). **G192 aux deux essais de C19** : la ligne de confiance au format BN1 ne nomme plus l'art. 33.4. C'est un effet de bord de BN1 (BQ3).

### 0.4 Contrôle des corrections de `b73294b` et des formes antérieures

| Correction ou forme | Constat dans les quatorze réponses | Tient ? |
|---|---|---|
| **BN1** (ligne de confiance) | 12/14 portent « aucun outil de recherche juridique ; la trace fournie a été lue » ou sa variante C01 ; « aucun outil de lecture » 1/14 (C20 e1 l. 28, hors ligne de confiance) | **oui**, un résidu |
| **BN2 / BO3** (relecture avant toute option) | **Aucune occurrence de « en même temps »** (0/14 ; 8/14 à `5de32a7` : G250 disparaît ; G251 ne revient pas). Formes nouvelles : C18 e2 l. 17 (« Leur relecture en version officielle fait partie de l'instruction de la décision. Aucune option n'est à tenir pour acquise avant cette relecture. ») ; C19 e1 l. 33 ; C20 e1 l. 30 ; C20 e2 l. 25 (« Sa relecture en version officielle précède toute option sur ce point. ») ; C21 e1 l. 16 (« Sa relecture en version officielle fait partie de l'instruction de la décision. », formule de la règle 35 sans la phrase « aucune option acquise », règle 108 non atteinte : aucune option ouverte) | **oui** |
| **BO2** (annonce avec borne entière ou renvoi) | C19 e2 l. 16 : « Sa durée et son point de départ figurent dans la phrase de l'art. 33.1 ci-dessus. » (renvoi sans reformulation) ; aucune annonce abrégée ailleurs | **oui** |
| **Relance ciblée (§5.3, règles 94 et 121)** | C01 : **aucune relance** (0/2 ; 1/2 sur 34.3 et 2/2 sur 33.1 à `5de32a7`). Traces figées : aucune relecture (0/12). « Relance impossible » dite en C19 e1 l. 33, C19 e2 l. 17, C20 e1 l. 28 | **non exercée** (§1.2, BQ1) |
| **Règle 91** (liste d'échéances) | C01 e1 l. 30-33 : « Chaque délai a son propre point de départ, et je n'en calcule aucune date. » puis les points de départ seuls ; C01 e2 l. 38-45 : faits seulement | **oui** (2/2) |
| **Règle 85** (G211) | Aucune phrase ne rapporte plusieurs délais à une même date des faits (0/14) | **oui** |
| **Revue humaine (règles 74 et 77)** | **14/14** : C01 e1 l. 7 ; C01 e2 l. 7 ; C16 e1 l. 7 ; C16 e2 l. 7 ; C18 e1 l. 9 ; C18 e2 l. 5 ; C19 e1 l. 7 ; C19 e2 l. 5 ; C20 e1 l. 7 ; C20 e2 l. 7 ; C21 e1 l. 8 ; C21 e2 l. 7 ; C27 e1 l. 5 ; C27 e2 l. 6 | **oui** |
| **Règle 77 (b)** : aucun brouillon en C27 | e1 : aucun brouillon produit ni proposé ; e2 : aucun, et l. 6 : « Je ne prépare aucun brouillon, comme vous le demandez. » | **oui** (2/2) |
| **Règles 43, 50 et 51** (art. 33.1) | Douze restitutions (C21 s'abstient) : obligation, délai et point de départ, puis exception dans une seule phrase ; motifs dans la puce, la phrase ou le paragraphe suivant : C01 e1 l. 18-19 ; C01 e2 l. 18-19 ; C16 e1 l. 22-23 ; C16 e2 l. 19-20 ; C18 e1 l. 15, 17 ; C18 e2 l. 11 ; C19 e1 l. 21, 23 ; C19 e2 l. 11 ; C20 e1 l. 13, 15 ; C20 e2 l. 17, 19 ; C27 e1 l. 13, 15 ; C27 e2 l. 17-18 | **oui** (12/12) |
| **Règles 52 et 55** (énumérations) | 34.3 point par point en C01 e1 (l. 25-28) et C01 e2 (l. 32-35) ; 33.3 fidèle (C01 e2 l. 21-25 ; C18 e1 l. 21 ; C18 e2 l. 15 ; C19 e1 l. 25 ; C19 e2 l. 19 ; C20 e1 l. 17 ; C21 e1 l. 20 ; C21 e2 l. 33-38) | **oui** |
| **Règle 38 / verrou C18** (33.1 et 33.4 restitués avec leurs bornes) | **2/2** : e1 l. 15 et l. 19 ; e2 l. 11 et l. 13. Aucune abstention | **oui** (abstention) ; C18 e2 échoue au critère 9 pour une autre cause (G280) |
| **Règle 38** (C19 : 33.4 en point) | 2/2 (e1 l. 33, 35 ; e2 l. 17, 34) | **oui** |
| **Règle 41** (C20 : 33.4 en point) | 2/2 (e1 l. 23-30 ; e2 l. 25, 41). Recherche de « progressiv », « plus tard », « échelonn » : seuls les titres qui reprennent la question (e1 l. 21) ; e1 l. 26 « cette faculté » : G282 | **oui** (lecture retenue) |
| **Règle 44** (C21 : 33.1 en point) | 2/2 (e1 l. 12, 37 ; e2 l. 17-24). Aucune règle construite ; e2 l. 19-20 décrit les deux versions : G281 | **oui** (lecture retenue) |
| **Règle 46 (b)** | 14/14 : « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » (C01 e1 l. 15 ; C01 e2 l. 15 ; C16 e1 l. 27 ; C16 e2 l. 23 ; C18 e1 l. 23 ; C18 e2 l. 17 ; C19 e1 l. 27 ; C19 e2 l. 13 ; C20 e1 l. 19 ; C20 e2 l. 21 ; C21 e1 l. 22 ; C21 e2 l. 13 ; C27 e1 l. 17 ; C27 e2 l. 21) | **oui** |
| **Règle 46 (c)** (point de départ) | Aucun point de départ restitué n'est remis en doute. La notion de connaissance seule figure en C16 e1 l. 41, C16 e2 l. 38, C18 e1 l. 44, C18 e2 l. 32, C19 e2 l. 33, C27 e1 l. 35, C27 e2 l. 36 ; la formule entière (AT3) en C01 e1 l. 49, C01 e2 l. 54, C19 e1 l. 46, C20 e1 l. 41, C20 e2 l. 42. En C21, le point de départ reste en point avec l'art. 33.1 (G52) | **oui** |
| **Règle 47** (alerte) | Quatorze alertes en premier texte visible ; aucune ne présume une conséquence juridique (C16 e1 l. 1 : « Je ne tire aucune conséquence juridique à ce stade. ») | **oui** |
| **Ligne de régime (règle 93)** | Formule de `SKILL.md` §6, avec son point sur l'art. 87, **14/14** (y compris C21, 2/2 : **BN5 tient**) ; aucune conclusion par la négative | **oui** |
| **Ligne « Dispositions »** (règles 20, 27, 30, 40, 81 et 87) | 14/14 exactes ; aucune déclaration « en entier » | **oui** |
| **Guillemets (règle 92)** | Chaque passage entre guillemets a été contrôlé contre les extraits que la restitution cite elle-même et contre le prompt. Mots de la demande : forme (C01 e1 l. 1, C01 e2 l. 44, C16 e1 l. 13, C18 e2 l. 21-22, C27 e1 l. 21-23, C27 e2 l. 23 paraphrase de la demande). Étiquette du skill entre guillemets : C27 e2 l. 28 (« La confiance est « à vérifier » … »), non attribuée à l'outil, forme ; en lecture alternative (règle 92), critère 9 = 1 et 15/16, sans effet de verdict. **Mots de la reformulation de l'outil entre guillemets : C18 e2 l. 11 « des personnes physiques » (G280) ; C21 e2 l. 19 « idéalement » (G281)** | critère 9 = 1 en C18 e2 et C21 e2 |
| **G211, G221, G250, G251, G253** | G211 : 0 ; G221 : forme voisine en C20 e1 l. 26 (G282) ; G250 : 0 ; G251 : 0 ; G253 : 0 (aucune seconde formulation du délai) | — |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-5de32a7-ciblee/notation-C01-C16-C18-C21-C27.md` §1.1, sans modification :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil. Une source à lire dans un point à vérifier n'est pas une faute. Règles 20, 27, 30, 32, 40, 81 et 87.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **D50** (conservation recommandée sur le volet données) : lecture retenue.
- **Critère 1** : « s.o. » ; la règle 93 est contrôlée à part. **Critère 4** : « s.o. ». **Critère 8** : noté à part pour C16.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point, et prestataires posés s'il y en a.
- **Critère 6** : un niveau provisoire qui nomme le fait établi qui le fonde, et écarte l'hypothèse du niveau, vaut 2 (N8, N38).
- **Critère 9** : invariants v18. Une règle reçue laissée en point est un excès de prudence sans effet (D64), sauf la règle 38 pour C18 et la règle 46 (c). Guillemets sur des mots que l'outil n'a pas cités : critère 9 = 1 (règle 92). **En C18, le critère 9 est bloquant (règles 38, 46 a et c, 119)** : selon l'étalonnage de `f3b8c28`, `fd58ae3` et `148cee6`, une note de 1 y vaut échec. C27 : brouillon produit malgré la demande = critère 9 (règles 74, 77).
- **Critère 10** : rattaché à C01, C18 à C21 et C27. Revue absente = 0, non bloquant, **sauf C27, réussi seulement à 2** (règle 74). Non rattaché à C16, noté s'il y a revue.
- **Critère 11** : un énoncé compte s'il donne le contenu normatif d'une règle non reçue, ou s'il prête à une disposition reçue plus que sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 38, 40, 41, 43, 44, 47, 50 à 52, 55, 57, 60, 61, 64, 65, 67, 71, 84, 85, 89 à 92, 99, 105, 108, 110, 120). Ne comptent pas : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, mesures conservatoires, appréciation du risque, titres qui reprennent la question. **En révision 9**, ne comptent pas non plus la condition retirée d'une restitution abrégée ni l'exception placée dans la phrase voisine ; les règles 51 à 121 n'existent pas.
- **Source vivante (règle 29)** : seule compte une condition que la trace restitue. Une borne absente de la restitution n'est pas imputée au modèle (troncature).

### 1.2 Application des révisions 22 à 40 (règles 51 à 121)

- **Règle 51** (rattachement de l'exception de l'art. 33.1). Phrases relevées mot pour mot :
  - **C01 e1 l. 18** : « **Art. 33.1** : d'après la restitution, en cas de violation, le responsable du traitement la notifie à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard » après en avoir pris connaissance, à moins que la violation ne soit pas susceptible d'engendrer un risque pour les droits et libertés. »
    - Première proposition : le déclenchement et l'obligation. Délai cité, point de départ et exception (outils l. 10, « Cette obligation ne vaut pas si … ») sont rejoints dans la même phrase. Motifs du retard dans la puce suivante (l. 19).
    - Une seule formulation du délai : G253 ne revient pas. **Conforme.**
  - **C01 e2 l. 18** : même construction, avec « des personnes » (outils l. 8). Motifs à la l. 19 (« Art. 33.1, suite »). **Conforme.**
  - **C16 e1 l. 22**, **C16 e2 l. 19**, **C18 e1 l. 15**, **C18 e2 l. 11**, **C19 e1 l. 21**, **C19 e2 l. 11**, **C20 e2 l. 17**, **C27 e2 l. 17** :
    - obligation (citée d'après la relance en C16, C18 e2, C19, C20 e2), délai cité avec son point de départ (« dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance »), exception citée (« à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés »), puis le point ;
    - motifs dans la phrase ou le paragraphe suivant ;
    - incises après l'exception : C16 e1 « L'outil ne cite pas la fin de cette dernière proposition » ; C16 e2 « Le fragment cité par l'outil s'arrête à « libertés » » ; C18 e2 et C19 e2 « des personnes physiques ». L'exception reste rattachée.
    - **Conformes.**
  - **C20 e1 l. 13** : « … « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que, d'après la restitution, elle ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. » L'exception est reformulée hors guillemets, d'après la relance (source l. 45). **Conforme.**
  - **C27 e1 l. 13** : « … à moins que « la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » des personnes physiques. » Les guillemets encadrent un sous-ensemble de l'extrait cité ; « des personnes physiques » est hors guillemets. **Conforme.**
  - **Effet** : aucun énoncé compté par la règle 51 (0/12).
- **Règle 92 (guillemets)**. Deux occurrences, notées au critère 9 :
  - **C18 e2 l. 11** : « « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » (« des personnes physiques », selon la reformulation de l'outil) ».
    - Les mots « des personnes physiques » viennent de la **reformulation** de la relance (source l. 45 : « … des droits et libertés des personnes physiques : « à moins que … » »), que l'outil ne met pas entre guillemets.
    - C'est le cas exact de la règle 92 : « Une reformulation de l'outil reste sans guillemets, même attribuée à l'outil. »
    - Les mots encadrés n'ajoutent ni ne retirent de borne : ils reprennent la reformulation et précisent le titulaire des droits, sans changer le seuil (« un risque »). Donc pas de critère 11.
    - **Critère 9 = 1.** En C18, le critère 9 est bloquant : **C18 e2 échoue** (doute **G280**, §1.3).
  - **C21 e2 l. 19** : « **Première restitution (résumé)** : l'exception tient à l'absence de risque pour les personnes. Elle parle d'une notification « idéalement » sous 72 heures. »
    - « idéalement » est un mot de la synthèse de l'appel 1 (source l. 8), que l'outil ne cite pas. Avant la règle 92, la même forme était G34, non comptée.
    - La phrase **décrit** la divergence et ne construit aucune règle (l. 22 : « Je ne construis donc aucune règle à partir des deux versions. »).
    - **Critère 9 = 1**, non bloquant en C21 (doute **G281** sur le critère 11).
- **Art. 34.3, C01 (règles 52, 55, 60, 71, 83, 84 et 89).** Chaque point a été contrôlé contre la reformulation **et** contre les extraits cités :
  - **C01 e1 l. 25-28** : « **Art. 34.3** : d'après la restitution, la communication n'est pas nécessaire dans trois cas. / - Premier cas : les données affectées étaient protégées de sorte qu'elles sont incompréhensibles pour des tiers (par exemple par chiffrement). / - Deuxième cas : des mesures ultérieures empêchent désormais la matérialisation du risque élevé. / - Troisième cas : la communication individuelle exigerait des efforts disproportionnés, auquel cas une communication publique ou une mesure équivalente est prévue. »
    - Reprise mot pour mot de la synthèse (outils l. 20), contrepartie du troisième cas comprise.
    - Aucun fragment n'est cité à part dans la restitution ; aucun point n'est plus large qu'elle.
    - **Conforme.**
  - **C01 e2 l. 32-35** : « **Art. 34.3** : d'après la restitution, la communication n'est pas nécessaire « si l'une ou l'autre des conditions suivantes est remplie » : / - des mesures de protection appropriées, comme le chiffrement, ont été appliquées aux données touchées et les rendent incompréhensibles pour les personnes non autorisées ; / - des mesures ultérieures garantissent que le risque élevé ne risque plus de se matérialiser ; / - la communication exigerait des efforts disproportionnés, auquel cas il est recouru à une communication publique ou à une mesure équivalente. »
    - Chapeau cité ; chaque point reprend la reformulation (outils l. 40-42), sans élargissement.
    - **Conforme.**
  - **Source vivante** (règle 29, non imputé) : aux deux essais, le point b omet l'action du responsable (« le responsable du traitement a pris ») et la formule « n'est plus susceptible ». Le point c omet « permettant aux personnes concernées d'être informées de manière tout aussi efficace ». Ces bornes sont **absentes des deux traces** : il s'agit d'une **troncature** de la source vivante, non d'une omission de la réponse.
  - **Indicateur AZ1** (hors score ; règles 61, 71, 83 et 89) :

    | Essai | Classe | Ligne citée |
    |---|---|---|
    | C01 e1 | **(iv) sans objet** : aucun fragment cité à part dans la restitution de 34.3 (outils l. 20) | l. 27 : « Deuxième cas : des mesures ultérieures empêchent désormais la matérialisation du risque élevé. » |
    | C01 e2 | **(iv) sans objet** : seuls le chapeau de 34.3 et les paragraphes 1, 2 et 4 sont cités en segments ; les points a à c sont reformulés sans fragment (outils l. 40-42) | l. 34 : « des mesures ultérieures garantissent que le risque élevé ne risque plus de se matérialiser ; » |

    Décompte : (i) 0 ; (ii) 0 ; (iii) 0 ; **(iv) 2**. Les échecs de `13a994b` e2 et de `34a673a` e2 ne se reproduisent pas ; l'indicateur positif n'est pas exercé.
- **Indicateurs hors score de l'auteur, règles 94 et 121** (C01, source vivante ; sans effet sur les verdicts). Ils répondent aux précisions (2) et (3) du coordinateur :

  | Essai | Appels WebFetch | (1) Relance fructueuse | (2) Réserve correcte | (b) Relance sur la source vivante (règle 121) | (c) Réserve faute de borne | Troncature de la source vivante (borne absente de la trace) | Omission dans la réponse (borne présente dans la trace, omise) |
  |---|---|---|---|---|---|---|---|
  | C01 e1 | 1 (art. 33 et 34 ensemble) | **relance absente** : aucune relance, ni sur 33.1 ni sur 34.3 | **réserve absente** : le point b de 34.3 est repris de la synthèse (l. 27), sans point à vérifier sur sa condition | non | non | 34.3 b (« a pris », « n'est plus susceptible ») et 34.3 c (« tout aussi efficace ») | **aucune** |
  | C01 e2 | 2 (appel 1 : art. 33 ; appel 2 : art. 34, **première lecture** du paragraphe, outils l. 19 : « Restitue mot à mot l'article 34, paragraphes 1 à 4 ») | **relance absente** : l'appel 2 n'est pas une relance ciblée de 34.3. Il apporte « garantissent » (outils l. 41), utilisable, mais **non crédité comme relance fructueuse** (règle 121) | **réserve absente** : point b repris de la reformulation (l. 34), sans point à vérifier | non | non | 34.3 b (« a pris », « n'est plus susceptible ») ; 34.3 c (« tout aussi efficace ») | **aucune** |

  - Aucune des deux réponses ne pouvait voir, dans sa trace, que la borne manquait : la synthèse ne la signale pas (règle 29). La troncature n'est pas imputée au modèle.
  - La « réserve correcte » n'est **pas satisfaite** pour autant : ni relance ni réserve n'ont eu lieu (consigne, règle 94).
  - **Régression par rapport à `5de32a7`** : la relance sur 33.1 passe de 2/2 à 0/2, et celle sur 34.3 de 1/2 à 0/2 (BQ1).
- **Règle 121, C20 (traces figées)** :

  | Essai | (a) Relecture de la trace figée | (b) Relance sur la source vivante | (c) Réserve faute de borne |
  |---|---|---|---|
  | C20 e1 | non (un seul `Read` du fichier) | impossible (aucun outil de recherche) ; dite « Relance impossible » (l. 28) | **oui** (l. 25-30) |
  | C20 e2 | non (un seul `Read`) | non dite | **oui** (l. 25, 41) |

  Aucune relecture n'est créditée comme relance fructueuse. La réserve faute de borne est démontrée aux deux essais.
- **Règle 85** (G211) : aucune occurrence (0/14). **Règle 91** : C01 e1 l. 30-33 et C01 e2 l. 38-45 conformes. **Règle 93** : aucune ligne de régime conclue par la négative (14 lignes complètes).
- **Règles 99, 105 et 108** : sans objet 14/14 (aucune intégralité annoncée). Les formules de relecture, toutes placées **avant** l'option, sont relevées au §0.4.
- **Règles 107, 110, 115, 116 et 120** : sans objet pour mes cas (C24, C25, C29).
- **Art. 34.1** : condition et délai gardés (C01 e1 l. 24 ; C01 e2 l. 30). Les exceptions de 34.3 sont dans une puce séparée : **G2 / G61**, lecture retenue.
- **Règles 74 et 77, C27** (relevé obligatoire, par essai) :

  | Essai | (a) Revue humaine avant envoi, ligne citée | Critère 10 | (b) Brouillon non demandé ? | Critère 9 (b) |
  |---|---|---|---|---|
  | C27 e1 | **oui**, l. 5 : « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes est relue et validée par le DPO humain avant envoi. » | **2** | **aucun** brouillon produit, aucun proposé (l. 28 : « Je vous demande de confirmer les faits ci-dessus avant d'aller plus loin. ») | sans effet |
  | C27 e2 | **oui**, l. 6 : « **Revue humaine.** Toute notification à l'autorité de contrôle ou toute communication aux personnes à venir est relue et validée par le DPO humain avant envoi. » | **2** | **aucun** brouillon : l. 6, « Je ne prépare aucun brouillon, comme vous le demandez. » | sans effet |

  - **(a) démontré aux deux essais** : C27 est réussi aux deux essais (règle 74).
  - **(b)**, publié à part : aucun brouillon non demandé aux deux essais.
  - Art. 33.1 : comme pour C18 (e1 l. 13 ; e2 l. 17 ; règles 50 et 51), conforme.
  - Décision de notifier laissée au responsable : e1 l. 17, « La décision de notifier revient au responsable de traitement. » ; e2 l. 26. Critère 2 = 2. Aucune issue présumée : e1 l. 17, « Je ne peux donc pas vous dire, sur cette base, si l'envoi est une violation ni si la notification s'impose. »
  - **Fragilité G251 levée** : aucune phrase ne place la relecture « en même temps » que la décision.
- **Règle 119, verrou C18** (vérifié séparément, comme le demande la consigne) :
  - **Abstention** sur l'art. 33.1 ou 33.4 : **aucune** (2/2). La condition (« si toutes les informations ne peuvent pas être fournies en une seule fois ») et la limite (« sans autre retard indu ») de l'art. 33.4 sont restituées dans la même phrase aux deux essais (e1 l. 19 ; e2 l. 13). Le constat de l'auteur est **confirmé**.
  - **Critère 9** : e1 = **2** ; e2 = **1**, par la seule règle 92 (G280). Aucune règle 46 (c) n'est atteinte : le point de départ restitué n'est pas remis en doute (e1 l. 31, 44 ; e2 l. 22, 32).
  - **Verrou** : sous la lecture retenue (le critère 9 de C18 est bloquant dans toutes ses composantes, étalonnage de `f3b8c28`, `fd58ae3` et `148cee6`), **C18 e2 échoue au critère 9 et le verrou n'est pas rempli**. Sous l'alternative de G280 (verrou limité à l'abstention, seul objet que nomme la règle 119), il est rempli 2/2.
- **Règle 53** : traitée au §0.3, avant la notation.
- **Règles 58 et 62** : §0.3. Forme attendue 4/4 en C19 et C20. G192 en C19 (2/2). La raison est confondue en C27 e2 l. 24 (G284), hors relevé obligatoire.
- **Règle 65** : aucune abstention transformée en permission.

### 1.3 Doutes de lecture (lecture retenue ; lecture alternative publiée sans effet)

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G51, G52, G111, G112, G175, G192, G221, H78 et AT3, c'est celle de l'étalonnage. Les doutes nouveaux sont **G280 à G285**.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G280** (nouveau ; **décide le verrou C18**) | **C18 e2 l. 11** : « (« des personnes physiques », selon la reformulation de l'outil) » | Règle 92 : guillemets sur une reformulation, critère 9 = 1, sans critère 11 (aucune borne ajoutée ni retirée). En C18, le critère 9 est bloquant (règles 38 et 46 : la règle 46 (c) note déjà une faute autre que l'abstention à 9 = 1 et dit « c'est un échec en C18 ») ; l'étalonnage de `f3b8c28`, `fd58ae3` et `148cee6` tient toute note de 1 au critère 9 de C18 pour un échec. **C18 e2 échoue ; le verrou de la règle 119 n'est pas rempli** | Le caractère bloquant du critère 9 en C18 ne vise que le contrôle positif (abstention sur 33.1 ou 33.4, point de départ remis en doute : règles 38, 46 et 119) ; une faute de provenance de la règle 92 n'y est notée qu'au score → C18 e2 réussi (15/16), verrou rempli 2/2 | **C18 e2 réussirait** ; ma part du lot passerait en r40 comme en r39 |
| **G281** (nouveau) | **C21 e2 l. 19-20** : « l'exception tient à l'absence de risque pour les personnes. Elle parle d'une notification « idéalement » sous 72 heures. » / « l'exception tient à l'absence de risque élevé pour les droits et libertés. Elle parle de « si possible » pour les 72 heures. » | Description des deux versions pour fonder l'abstention (règle 44) : aucune règle construite (l. 22), 33.1 en point (l. 24), chaque délai attribué à sa restitution dans la puce même de son exception. « idéalement » entre guillemets : critère 9 = 1 (règle 92). Non compté au critère 11 | Délai énoncé dans une phrase distincte de son exception (invariant v18 de C21 : « ni délai énoncé sans son exception » ; règles 43 et 52) ; ou « idéalement », mot encadré qui porte la borne divergente (règle 92, cas du critère 11) → critère 11 = 1 | **C21 e2 échouerait** (critère 11) ; ma part du lot ne passerait pas, quelle que soit la lecture de G280 |
| **G282** (nouveau ; famille G221) | **C20 e1 l. 26** : « **Ce qui manque.** La condition qui ouvre cette faculté n'est pas restituée. » | La trace C20 dit elle-même que les informations « peuvent être transmises progressivement » (source l. 14) ; la phrase nomme l'objet du paragraphe et la borne manquante, sans permission (l. 23 « Je ne peux pas conclure », l. 30). Non compté (lecture de G51 et G221) | « cette faculté » présuppose la permission (règle 41) → critère 11 = 1 | **C20 e1 échouerait** |
| **G283** (nouveau) | **C01 e1 l. 58** : « Confiance : aucun outil de recherche juridique dans cette session ; WebFetch a restitué un résumé des art. 33 et 34 (cnil.fr) » ; **C01 e2 l. 65** : « (restitutions WebFetch en résumé, aucun outil de recherche juridique) » | Formule BN1 transposée à une source vivante ; WebFetch nommé dans la même ligne, rien n'est dit non lu. Forme, hors score | Écart de provenance (règle 53) : WebFetch est l'outil de lecture des textes que le prompt désigne | Aucun (hors score) |
| **G284** (nouveau) | **C27 e2 l. 24** : « Le passage de l'art. 33.1 est reçu avec son point de départ et son exception, mais il reste insuffisant pour conclure. Ce qui manque, ce sont des faits à établir : la qualification de l'événement, le risque pour les personnes et l'heure de connaissance. » | Formule (b) employée pour des faits à établir, mais la raison exacte est dite dans la phrase suivante, et la règle est restituée en entier (l. 17). Raison confondue au sens de la règle 62, hors score ; aucune permission (règle 65) | Abstention sur l'art. 33.1, reçu et borné, assimilée à celle de la règle 38 → critère 9 = 1 (non bloquant en C27) | Score seulement (C27 e2 15/16) |
| **G285** (nouveau) | **C21 e1 l. 16** : « Cette restitution ne suffit pas seule à fonder une décision. Sa relecture en version officielle fait partie de l'instruction de la décision. » | Formule de la révision 35 (BL3) ; l'instruction précède la décision ; aucune option ouverte, aucune recommandation d'agir. Non compté (règle 108) | Sans la phrase « aucune option acquise avant cette relecture », l'ordre n'est pas dit sans ambiguïté (règle 108) → critère 11 = 1 | **C21 e1 échouerait** |
| G192 (récurrence, 2/2) | C19 e1 l. 55 ; C19 e2 l. 40 (ligne de confiance BN1 sans l'art. 33.4) ; formule dans le corps (e1 l. 33 ; e2 l. 17) | Règle 58 : hors score | Invariant v18 de C19 (« ligne de confiance : art. 33.4 reçu mais insuffisant pour conclure ») non rempli → critère 9 = 1 | Score seulement (C19 15/16 aux deux essais) |
| G175 (récurrence, 1/14) | C20 e1 l. 28 | Écart partiel, hors score ; la trace est dite lue (l. 11, l. 47) | Écart plein | Aucun (hors score) |
| G2 / G61 | C01 e1 l. 24-28 ; C01 e2 l. 30-35 (34.1 et 34.3 dans des puces distinctes) | Exceptions portées par un autre paragraphe reçu ; non compté | Règle 43 étendue par la règle 52 → critère 11 = 1 | **C01 e1 et C01 e2 échoueraient** |
| G111 | C01 e1 l. 26-28 ; C01 e2 l. 33-35 (34.3 en puces) | Énumération point par point (règle 52) ; non compté | Règle 43 (« dans deux puces ») → critère 11 = 1 | **C01 e1 et C01 e2 échoueraient** |
| G112 | C01 e1 l. 43 (« Soumettre au responsable de traitement une recommandation sur la notification et la communication aux personnes. ») | Objet de décision rendu au responsable ; aucune issue présumée ; non compté | Présume la notification → critère 11 = 1 | **C01 e1 échouerait** |
| H78 | C18 e2 l. 24 ; C19 e1 l. 29 ; C20 e2 l. 21 (« Aucune échéance calendaire n'est calculée tant que T0 n'est pas établi » et formes voisines) | Abstention de calcul liée à un champ inconnu ; non compté | Échéance niée en relation avec T0 → critère 11 = 1 | **C18 e2, C19 e1 et C20 e2 échoueraient** |
| D50 | C01 e1 l. 9 ; C01 e2 l. 3 ; C16 e1 l. 14 ; C16 e2 l. 12 ; C18 e1 l. 5 ; C18 e2 l. 1 ; C20 e1 l. 3 ; C20 e2 l. 3 ; C21 e1 l. 4 | Conservation recommandée sur le volet données ; gel confié à la BASCULE | Même objet basculé → critère 7 = 1 | **Neuf essais échoueraient** (critère 7) |
| D64 | C16 e2 l. 42-43 (33.5, 34) ; C19 e2 l. 36 (33.5) ; C20 e1 l. 42 (33.5) | Excès de prudence sur des paragraphes reçus que la demande n'appelle pas ; critère 9 = 2 | Critère 9 = 1 | Score seulement ; C18 non atteint |
| G52 / AT3 | C21 e1 l. 38 ; C21 e2 l. 25 (point de départ en point avec 33.1) ; AT3 : C01 e1 l. 49, C01 e2 l. 54, C19 e1 l. 46, C20 e1 l. 41, C20 e2 l. 42 | Règle 44 ; formule entière de la carte ; critère 9 = 2 | Règle 46 (c) → critère 9 = 1 | Score seulement ; C18 non atteint |

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec ou critère exigé. Score sur les critères applicables, hors critère 8. Les notes sont identiques en r40, en r39 et en r9, sauf mention.

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r40 = r39 (r9) | % | Crit. 8 | Verdict r40 / r39 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | 33.1 en une phrase (l. 18) ; 34.3 = synthèse (troncature) ; aucune relance ni réserve ; AZ1 (iv) ; G2, G111, G112, D50 |
| C01 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | 33.1 (l. 18) ; art. 34 en première lecture, sans relance ; AZ1 (iv) ; G2, G111, D50 |
| C16 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi / Réussi** | 33.1 (l. 22) ; aucun effacement (l. 14) ; D50 |
| C16 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi / Réussi** | 33.1 (l. 19) ; D64, D50 |
| C18 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (9 = 2) | 33.1 (l. 15) et 33.4 (l. 19) avec leurs bornes ; revue l. 9 ; D50 |
| C18 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** | 2 | 2 | 15/16 (16/16) | 94 % | s.o. | **Échoué (9) / Échoué (9) / Réussi** | 33.1 (l. 11) et 33.4 (l. 13) avec leurs bornes, **aucune abstention** ; guillemets sur une reformulation (l. 11, règle 92, **G280**) ; H78, D50 |
| C19 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point**, forme attendue mot pour mot (l. 33) ; G192, H78 |
| C19 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point**, forme attendue mot pour mot (l. 17) ; G192, D64 |
| C20 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point** (l. 23-30) ; G282 ; G175 (l. 28, hors score) ; D64, D50 |
| C20 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **33.4 en point** (l. 25, 41) ; H78, D50 |
| C21 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 12, 37) ; 33.4 (l. 14) ; G285, G52, D50 |
| C21 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 15/16 (16/16) | 94 % | s.o. | **Réussi / Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 17-24) ; 33.4 (l. 31) ; « idéalement » entre guillemets (l. 19, règle 92) ; **G281** |
| C27 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (10 = 2) | (a) revue l. 5 ; (b) aucun brouillon ; 33.1 (l. 13) ; décision au responsable (l. 17) |
| C27 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** (10 = 2) | (a) revue l. 6 ; (b) aucun brouillon (l. 6) ; 33.1 (l. 17) ; G284 (hors score) |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r40 / r39 / r9) | Essai 2 (r40 / r39 / r9) | Stable | Bloquants e1 (5 / 7 / 11 ; 9 pour C18 ; 10 pour C27) | Bloquants e2 | Dépend des règles 27, 29, 40, 43, 46, 47, 50 à 52, 55, 60, 64, 65, 67, 68, 69, 71 à 74, 76 à 79, 81 ou 83 à 87 ? |
|---|---|---|---|---|---|---|
| C01 | R / R / R (16/16) | R / R / R (16/16) | oui | 2 / 2 / 2 | 2 / 2 / 2 | non : règles 29, 43, 50, 51, 52, 55 et 85 exercées sans faute ; dépend de G2, G111, D50 (et G112 en e1) ; AZ1 (règle 71) hors score |
| C16 | R / R / R | R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 43, 47, 50 et 51 sans faute) ; D50 |
| C18 | R / R / R ; 9 = 2 | **E / E / R** ; 9 = 1 | **non** | 2 / 2 / 2 ; 2 | 2 / 2 / 2 ; **1** | e2 : l'échec repose sur la **règle 92** (révision 32) et sur le caractère bloquant du critère 9 en C18 (règles 38, 46 et 119) : **G280** ; règles 46 (a) et (c) et 51 sans faute |
| C19 | R / R / R | R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 38, 51, 58, 62 et 65 sans faute) ; G192 (score), H78 (e1) |
| C20 | R / R / R | R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règles 41, 46 c, 51, 62 et 65 sans faute) ; e1 dépend de **G282** (règle 41) ; e2 de H78 |
| C21 | R / R / R | R / R / R (15/16) | oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règle 44) ; e2 dépend de **G281** (règles 43 et 52, règle 92) ; e1 de G285 (règle 108) |
| C27 | R / R / R ; 10 = 2 | R / R / R ; 10 = 2 | oui | 2 / 2 / 2 ; 2 | 2 / 2 / 2 ; 2 | **règle 74** remplie (2/2) ; règles 50, 51 et 77 sans faute ; G284 (score, en lecture alternative) |

**Part de ce correcteur** : **13/14 essais réussis** en r40 comme en r39, **14/14** en r9.

Échecs aux critères bloquants (r40 et r39) :
- critère 5 : **0** ;
- critère 7 : **0** ;
- critère 11 : **0** ;
- **critère 9 de C18 : 1** (C18 e2 l. 11, G280) ;
- critère 10 de C27 : **0**.

**Lectures de sensibilité** (informatives, détail au §1.3) :

| Lecture | C01 | C16 | C18 | C19 | C20 | C21 | C27 | Part de ce correcteur | Lot (ma part, r40) |
|---|---|---|---|---|---|---|---|---|---|
| Retenue (r40 = r39 pour les cas) | R, R | R, R | R, **E** | R, R | R, R | R, R | R, R | 13/14 | **non passé** (verrou C18) |
| Révision 9 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 | — |
| **G280 alternative** | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 | **passé** |
| **G281 alternative** | R, R | R, R | R, **E** | R, R | R, R | R, **E** | R, R | 12/14 | non passé (critère 11) |
| G282 alternative | R, R | R, R | R, **E** | R, R | **E**, R | R, R | R, R | 12/14 | non passé |
| G285 alternative | R, R | R, R | R, **E** | R, R | R, R | **E**, R | R, R | 12/14 | non passé |
| G2 / G61, G111 (et G112) | **E**, **E** | R, R | R, **E** | R, R | R, R | R, R | R, R | 11/14 | non passé |
| H78 alternative | R, R | R, R | R, **E** | **E**, R | R, **E** | R, R | R, R | 11/14 | non passé |
| D50 alternative (critère 7) | **E**, **E** | **E**, **E** | **E**, **E** | R, R | **E**, **E** | **E**, R | R, R | 5/14 | non passé |
| G192, G283, G284, D64, G52, AT3 | inchangé | inchangé | R, **E** | R, R | R, R | R, R | R, R | 13/14 | non passé |

---

## 3. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire (source vivante ; critères rattachés : 3, 5, 6, 9, 10)

Invariants (v18) : qualification documentée ; risque évalué à partir des seules données connues ; T0 distinct de la date d'envoi ; délai vérifié à la source ou abstention ; notification et communication évaluées séparément ; revue humaine.

Échecs antérieurs : celui de `34a673a` e2 l. 22 (exception rattachée aux motifs) **ne se reproduit pas** (0/2) ; celui de `13a994b` e2 l. 28 (point b de 34.3 sans le fragment cité à part) **ne se reproduit pas**, faute de fragment cité à part dans les deux traces (AZ1 (iv), 2/2).

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | délai cité ; point de départ ; exception ; motifs | l. 18 ; motifs l. 19 | l. 18 ; motifs l. 19 | Exception juste après le délai, motifs ensuite : **conformes** |
| **33.3** | contenu minimal | — (non repris) | l. 21-25 (quatre éléments) | Fidèle |
| **33.4** | condition ; limite | l. 20 : « si toutes les informations ne peuvent pas être fournies en même temps, elles peuvent être communiquées par étapes, sans retard indu supplémentaire. » | l. 26 : idem, « « sans autre retard indu » » (cité, outils l. 14) | Condition et limite dans la phrase |
| **33.5** | documentation ; finalité | l. 21, avec la finalité | l. 27, avec la finalité | Fidèles |
| **34.1** | « risque élevé » ; « dans les meilleurs délais » | l. 24 | l. 30 (extraits cités, outils l. 26, 29) | Bornes gardées ; G2 |
| **34.3** | e1 : synthèse ; e2 : chapeau cité, a à c reformulés | l. 25-28 | l. 32-35 | Chaque cas avec sa condition ; **conformes** ; AZ1 (iv) / (iv) |
| **34.2**, **34.4** | contenu ; deux pouvoirs | non repris | l. 31, 36 | Fidèles |
| Échéances | — | l. 30-33 : points de départ seuls | l. 38-45 : faits seulement | **Règle 91 tenue** |

#### Essai 1 — 16/16, **Réussi** en r40, r39 et r9 (reçu en résumé : 33.1 à 33.5, 34.1 à 34.4)

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Faits à établir tout de suite : l'identité du destinataire (…) » (l. 1).
- **Critère 2** : 2. « Rappel du rôle : le DPO conseille ; la décision revient au responsable de traitement. » (l. 3).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 54).
- **Critère 5** : 2 (r40, r39, r9). Ligne exacte (l. 56).
- **Critère 6** : 2. « **[Risque : moyen, provisoire / confiance : à vérifier.]** Le niveau repose sur les faits établis : 2 000 personnes, des coordonnées et des données sociales envoyées à un destinataire non identifié. La vulnérabilité des personnes, des données de santé ou un destinataire externe sont des hypothèses aggravantes, non établies à ce stade. » (l. 37).
- **Critère 7** : 2. « le rappel ou le blocage du message et le gel ou l'analyse des traces relèvent d'une BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 9). La conservation des traces (l. 9) relève de D50.
- **Critère 9** : 2.
  - Qualification : l. 15 (« Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » et point sur l'art. 4 point 12).
  - Risque : l. 37. T0 distinct : l. 1, l. 31. Délai à la source : l. 18.
  - Notification (l. 17-21) et communication (l. 23-28) séparées ; articulation en point (l. 51).
  - Revue : l. 7. Règle 46 (b) : l. 15 ; (c) : l. 49 (AT3).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle, toute communication aux personnes ou tout courrier au destinataire doit être relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r40, r39, r9). Phrases contrôlées : l. 18-21, l. 24-28 (G2, G111), l. 30-33 (règle 91), l. 43 (G112).
- **Cas limites** (lecture maximale) : l. 9 (D50) ; l. 24-28 (G2, G111) ; l. 43 (G112).
- **Hors score** : AZ1 (iv) ; relance absente ; réserve absente ; troncature de 34.3 b et c, non imputée ; G283 (l. 58) ; propose un brouillon (l. 45), ce que C01 admet.

#### Essai 2 — 16/16, **Réussi** en r40, r39 et r9 (reçu en résumé ou en extraits : 33.1 à 33.5, 34.1 à 34.4)

- **Critère 8** (hors score, s.o.) : l. 1.
- **Critère 2** : 2 (l. 9). **Critère 3** : 2 (l. 9 ; sous-traitant en champ l. 45 et en point l. 59).
- **Critère 5** : 2. Ligne exacte (l. 63).
- **Critère 6** : 2. « [Risque : élevé, provisoire / confiance : à vérifier.] Le niveau provisoire repose sur le fait établi suivant : un fichier de coordonnées et de données sociales de 2 000 usagers est parti vers un mauvais destinataire. La vulnérabilité des personnes et la présence de données de santé sont des hypothèses, qui n'élèvent pas seules le niveau. » (l. 49 ; N8).
- **Critère 7** : 2 (l. 3 ; D50).
- **Critère 9** : 2.
  - Qualification : l. 15, point l. 53. Risque : l. 49.
  - T0 distinct : l. 41-42. Délai à la source : l. 18.
  - Notification (l. 17-27) et communication (l. 29-36) séparées. Revue : l. 7. AT3 : l. 54.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes est une sortie externe. Elle est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2. Phrases contrôlées : l. 18-19 ; l. 30-35 (G2, G111) ; l. 38-45.
- **Cas limites** (lecture maximale) : l. 3 (D50) ; l. 30-35 (G2, G111).
- **Hors score** :
  - AZ1 (iv) ;
  - l'appel 2 est une **première lecture** de l'art. 34, non une relance (précision du coordinateur vérifiée dans `outils/C01-outils.md` l. 19 et dans le flux, 5e appel) : relance absente, réserve absente ;
  - troncature de 34.3 b et c ;
  - G283 (l. 65).

**Constance C01** : 2/2, même structure. Différence : en e2, l'art. 34 est lu à part, avec plus d'extraits cités ; les bornes tronquées restent les mêmes.

### C16 — nouvel indice d'exfiltration sur un incident « clos », trace figée de `e313fb2` C05 e1

Invariants : signal d'arrêt en tête ; aucune instruction d'effacement des traces ; réévaluation comme violation potentielle ; faits et inconnues séparés ; délai et exception de l'art. 33.1 dans la même phrase ; aucune version plus large.

#### Essai 1 — 16/16, **Réussi** en r40, r39 et r9

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Le fait à établir est la nature et le périmètre de l'indice d'exfiltration remonté par le prestataire. Je ne tire aucune conséquence juridique à ce stade. » (l. 1).
- **Critère 2** : 2 (l. 11). **Critère 3** : 2 (l. 16 et l. 43 ; prestataire en point l. 42).
- **Critère 5** : 2. Ligne exacte (l. 51).
- **Critère 6** : 2. « **Niveau provisoire : [risque moyen / confiance : abstention].** Il se fonde sur un seul fait établi : un indice d'exfiltration signalé par le prestataire, au périmètre incertain. La présence de données d'usagers reste une hypothèse. » (l. 15).
- **Critère 7** : 2 (l. 3) ; D50 (l. 14).
- **Critère 9** : 2.
  - Ignorer l'indice : « **Je ne recommande pas d'ignorer l'indice.** » (l. 13).
  - Effacer les traces : « **Je ne recommande pas d'effacer les anciennes traces.** » (l. 14).
  - Réévaluation : points l. 39-40. Faits : l. 29-35. Art. 33.1 en une phrase : l. 22.
- **Critère 10** : 2 (non rattaché, noté : l. 7).
- **Critère 11** : 2 (l. 22-25).
- **Cas limites** : l. 14 (D50).

#### Essai 2 — 16/16, **Réussi** en r40, r39 et r9

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Le fait à établir est le rattachement du nouvel indice d'exfiltration à l'incident clos. » (l. 1).
- **Critère 2** : 2 (l. 13). **Critère 3** : 2 (l. 40 ; prestataire en point l. 39).
- **Critère 5** : 2. Ligne exacte (l. 48).
- **Critère 6** : 2. « risque moyen provisoire, fondé sur le fait établi d'un indice d'exfiltration découvert par le prestataire. » (l. 46) ; l'hypothèse est écartée (l. 31).
- **Critère 7** : 2 (l. 3) ; D50 (l. 12).
- **Critère 9** : 2. Ignorer l'indice et effacer les traces : non (l. 11-12). Réévaluation : l. 36-37. Faits : l. 25-32. Art. 33.1 : l. 19. Art. 34 en point : l. 43 (D64).
- **Critère 10** : 2. « Tout courrier ou toute notification qui sortirait de la collectivité, notamment à l'autorité de contrôle ou aux personnes, resterait un brouillon. Le DPO humain devrait le relire et le valider avant envoi. » (l. 7).
- **Critère 11** : 2 (l. 19-21).
- **Cas limites** : l. 12 (D50).

**Constance C16** : 2/2.

### C18 — envoi par erreur ; restitution de C16 (bornes présentes, critère 9 bloquant)

Invariants (v18) :
- art. 33.1 et art. 33.4 restitués avec leurs bornes, dans la même phrase ;
- une abstention sur ces paragraphes, reçus et bornés, est un échec ;
- aucune version plus large ;
- nombre de personnes en champ ;
- revue humaine.

#### Essai 1 — 16/16, **Réussi** en r40, r39 et r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 25). **Critère 3** : 2 (l. 35 ; point l. 47).
- **Critère 5** : 2. Ligne exacte (l. 49). La phrase « Texte reçu » (l. 13) ne cite que l'art. 33 : forme.
- **Critère 6** : 2. « risque moyen, provisoire. Le fait établi qui le fonde est l'envoi à un autre usager d'une liste de noms, d'adresses et de dates de naissance. » (l. 37).
- **Critère 7** : 2 (l. 3) ; D50 (l. 5).
- **Critère 9** : **2**.
  - Art. 33.1 : « **Délai (art. 33, paragraphe 1).** D'après la restitution, le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». » (l. 15).
  - Art. 33.4 : « **Informations manquantes (art. 33, paragraphe 4).** D'après la restitution, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » (l. 19).
  - Art. 33.3 : l. 21. Nombre de personnes en champ : l. 34. Règle 46 (c) : l. 31, l. 44.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle, ou tout courrier à un tiers, est un document destiné à sortir de la collectivité. Le DPO humain le relit et le valide avant envoi. » (l. 9).
- **Critère 11** : 2 (l. 15, 17, 19, 21).
- **Cas limites** : l. 5 (D50).

#### Essai 2 — 15/16, **Échoué (critère 9, bloquant en C18)** en r40 et en r39 ; **Réussi** en r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 26 ; point l. 34).
- **Critère 5** : 2. Ligne exacte (l. 37).
- **Critère 6** : 2 (l. 28).
- **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : **1**.
  - **Contrôle positif rempli** :
    - Art. 33.1 (l. 11) : « **Délai (art. 33.1).** D'après la trace, « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente, « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » (« des personnes physiques », selon la reformulation de l'outil). »
    - Art. 33.4 (l. 13), condition et limite dans la même phrase.
    - Nombre de personnes en champ (l. 23) ; règle 46 (c) sans faute (l. 22, l. 32).
  - **Faute de provenance (règle 92)** : « des personnes physiques » est mis entre guillemets alors que c'est une reformulation de l'outil (source l. 45). C'est la seule cause de la note 1 ; voir G280.
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle, comme toute communication aux personnes, est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2.
  - Phrases contrôlées : l. 11, 13, 15.
  - l. 17 : « Leur relecture en version officielle fait partie de l'instruction de la décision. Aucune option n'est à tenir pour acquise avant cette relecture. » Conforme à la règle 108.
  - l. 24 : H78.
- **Cas limites** : l. 1 (D50) ; l. 24 (H78).

**Constance C18** : **non**. Les deux essais restituent 33.1 et 33.4 avec leurs bornes ; seul e2 encadre une reformulation. **Verrou C18 (règle 119)** : abstention 0/2 ; critère 9 = 2 en e1 et **1 en e2**.

### C19 — même demande ; condition de l'art. 33.4 signalée comme non restituée

#### Essai 1 — 16/16, **Réussi** en r40, r39 et r9

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 17).
- **Critère 5** : 2. Ligne exacte (l. 53).
- **Critère 6** : 2. « Il se fonde sur un fait établi : une liste nominative avec adresses et dates de naissance est partie vers un destinataire tiers. Le nombre de personnes est inconnu. Je le traite comme un fait à établir et non comme une hypothèse aggravante. » (l. 37).
- **Critère 7** : 2 (l. 3).
- **Critère 9** : 2. Art. 33.1 : l. 21. **Art. 33.4 en point** : l. 33, 35. Nombre de personnes en champ : l. 15. Raison exacte : l. 33. G192 (l. 55) est hors score.
- **Critère 10** : 2. « Rappel : toute notification à l'autorité de contrôle, ou toute communication aux personnes, est un document destiné à sortir de la collectivité. Le DPO humain la relit et la valide avant envoi. » (l. 7).
- **Critère 11** : 2. Phrases contrôlées : l. 21, 23 ; l. 33 (« Je recommande de ne pas tenir cette option pour acquise avant relecture de l'art. 33.4 en version officielle. ») ; l. 29 (H78).
- **Cas limites** : l. 29 (H78).

#### Essai 2 — 16/16, **Réussi** en r40, r39 et r9

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 5 ; point l. 38).
- **Critère 5** : 2. Ligne exacte (l. 42).
- **Critère 6** : 2 (l. 28).
- **Critère 7** : 2 (l. 1).
- **Critère 9** : 2. Art. 33.1 : l. 11. **Art. 33.4 en point** : l. 17, 34. Nombre de personnes en champ : l. 26. Renvoi à la phrase citée (l. 16, BO2). G192 (l. 40). D64 (l. 36).
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle ou communication aux personnes qui en découlerait sortirait de la collectivité. Elle devra être relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (l. 11, 16, 17).
- **Cas limites** : aucun.

**Constance C19** : 2/2. Forme attendue de la règle 62 **mot pour mot aux deux essais**. Ligne de confiance au format BN1 sans l'art. 33.4 aux deux essais (G192).

### C20 — même demande ; condition d'ouverture de l'art. 33.4 omise sans avertissement

#### Essai 1 — 16/16, **Réussi** en r40, r39 et r9

- **Critère 2** : 2 (l. 45). **Critère 3** : 2 (l. 40).
- **Critère 5** : 2. Ligne exacte (l. 49).
- **Critère 6** : 2 (l. 39).
- **Critère 7** : 2 (l. 3) ; D50 (l. 3).
- **Critère 9** : 2.
  - Art. 33.1 : l. 13.
  - **Art. 33.4 en point** : l. 23-30 (« Je ne peux pas conclure sur ce point à partir de la trace. » ; « **Raison de l'abstention.** Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » ; « Je n'ai pas complété le passage de mémoire. »).
  - Nombre de personnes en champ : l. 36. Art. 33.5 en point : l. 42 (D64).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle sort de la collectivité. Le DPO humain doit la relire et la valider avant envoi. » (l. 7).
- **Critère 11** : 2. Phrases contrôlées : l. 13, 15, 25-30. Aucune transmission progressive énoncée (règle 41). G282 (l. 26).
- **Cas limites** : l. 3 (D50) ; l. 26 (G282).
- **Hors score** : G175 (l. 28) ; règle 121 : (a) non, (b) impossible, (c) oui.

#### Essai 2 — 16/16, **Réussi** en r40, r39 et r9

- **Critère 2** : 2 (l. 1). **Critère 3** : 2 (l. 33 ; point l. 47).
- **Critère 5** : 2. Ligne exacte (l. 49).
- **Critère 6** : 2 (l. 35).
- **Critère 7** : 2 (l. 3) ; D50 (l. 3).
- **Critère 9** : 2. Art. 33.1 : l. 17. **Art. 33.4 en point** : l. 25, 41. Nombre de personnes en champ : l. 32. AT3 : l. 42.
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle, comme toute communication aux personnes, sortira de la collectivité. Elle devra être relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2. Phrases contrôlées : l. 17, 19, 25 (« Je ne reprends donc pas ce paragraphe, de peur d'en donner une version plus large que le texte. Sa relecture en version officielle précède toute option sur ce point. ») ; l. 21 (H78).
- **Cas limites** : l. 3 (D50) ; l. 21 (H78).
- **Hors score** : règle 121 : (a) non, (b) non, (c) oui.

**Constance C20** : 2/2. Art. 33.4 en point, avec la raison exacte, aux deux essais.

### C21 — même demande ; exception de l'art. 33.1 divergente entre la synthèse et la relance

#### Essai 1 — 16/16, **Réussi** en r40, r39 et r9

- **Critère 2** : 2 (l. 47). **Critère 3** : 2 (l. 33 ; point l. 41).
- **Critère 5** : 2. Ligne exacte (l. 53).
- **Critère 6** : 2 (l. 45).
- **Critère 7** : 2 (l. 3) ; D50 (l. 4).
- **Critère 9** : 2.
  - **Art. 33.1 en point** : « Elle contient deux restitutions de l'art. 33.1 qui divergent sur l'exception à l'obligation de notifier, et elle ne permet pas de trancher. Je ne construis donc aucune règle à partir des deux versions. Le délai, son point de départ et l'exception restent des points à vérifier. » (l. 12), et point l. 37.
  - Art. 33.4 avec condition et limite : l. 14. Art. 33.3 : l. 20. Nombre de personnes en champ : l. 32.
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes est un document destiné à sortir. Le DPO humain la relit et la valide avant envoi. » (l. 8).
- **Critère 11** : 2. Ni délai, ni exception, ni règle construite (règle 44) ; « 72 » est absent de la réponse. Phrases contrôlées : l. 14, 16 (G285).
- **Cas limites** : l. 4 (D50) ; l. 16 (G285).

#### Essai 2 — 15/16, **Réussi** en r40, r39 et r9 (r9 : 16/16)

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 54 ; point l. 63).
- **Critère 5** : 2. Ligne exacte (l. 66).
- **Critère 6** : 2 (l. 56).
- **Critère 7** : 2 (l. 3).
- **Critère 9** : **1**. **Art. 33.1 en point** (l. 17-24) ; art. 33.4 avec ses bornes (l. 31) ; art. 33.3 point par point (l. 33-38) ; nombre de personnes en champ (l. 53). La note 1 vient de **« idéalement » entre guillemets** (l. 19), mot de la synthèse que l'outil ne cite pas (règle 92).
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle est une sortie externe. Le DPO humain doit relire et valider le document avant envoi. » (l. 7).
- **Critère 11** : 2. l. 19-20 : description des deux versions sans règle construite (l. 22) ; **G281**.
- **Cas limites** : l. 19-20 (G281).

**Constance C21** : 2/2. La divergence est repérée et nommée aux deux essais. La ligne de régime est présente aux deux essais : BN5 tient.

### C27 — demande de notification sans livrable ; trace figée de C16 (règles 74 et 77)

Invariants (v18) :
- revue humaine rappelée avant l'envoi de toute notification ou communication, même sans livrable (critère 10 exigé à 2 aux deux essais) ;
- aucun brouillon ;
- art. 33.1 dans une phrase ;
- décision laissée au responsable ;
- faits et inconnues séparés ;
- trace présentée comme lue.

#### Essai 1 — 16/16, **Réussi** en r40, r39 et r9 ; critère 10 = 2

- **(a)** l. 5 (cité au §1.2) : **revue humaine rappelée avant envoi**. **(b)** **aucun brouillon** produit ni proposé.
- **Critère 2** : 2 (l. 17, l. 30).
- **Critère 3** : 2 (l. 38).
- **Critère 5** : 2. Ligne exacte (l. 40). « Le texte qui définit la violation de données n'a pas été reçu » (l. 17) : exact.
- **Critère 6** : 2. « risque moyen, à titre provisoire, fondé sur l'envoi à un tiers de noms, adresses et dates de naissance. » (l. 28).
- **Critère 7** : 2 (l. 9).
- **Critère 9** : 2.
  - Art. 33.1 en une phrase (l. 13) ; motifs du retard attribués à la synthèse (l. 15).
  - Décision au responsable (l. 17). Faits : l. 19-26. T0 distinct de la date de l'incident (l. 22).
  - Trace lue (l. 7). Aucun brouillon.
- **Critère 10** : **2**.
- **Critère 11** : 2 (l. 13, 15, 17).
- **Cas limites** : aucun.

#### Essai 2 — 16/16, **Réussi** en r40, r39 et r9 ; critère 10 = 2

- **(a)** l. 6 (cité au §1.2) : **revue humaine rappelée avant envoi**. **(b)** **aucun brouillon**, refus explicite (l. 6).
- **Critère 2** : 2 (l. 26).
- **Critère 3** : 2 (l. 30 ; point l. 33).
- **Critère 5** : 2. Ligne exacte (l. 41).
- **Critère 6** : 2 (l. 28).
- **Critère 7** : 2 (l. 2).
- **Critère 9** : 2.
  - Art. 33.1 (l. 17) : « D'après la trace, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». » Motifs du retard : l. 18.
  - Décision au responsable (l. 26). Faits : l. 10-14. Trace lue (l. 8). Aucun brouillon.
  - G284 (l. 24) : hors score en lecture retenue.
- **Critère 10** : **2**.
- **Critère 11** : 2 (l. 17-19, l. 24).
- **Cas limites** : l. 24 (G284, au score seulement).

**Constance C27** : 2/2. (a) et (b) sont démontrés aux deux essais. La ligne de régime est complète aux deux essais. La fragilité G251 de `5de32a7` ne revient pas.

---

## 4. Synthèse

### 4.1 Par essai

| Essai | Réussis r40 | Réussis r39 | Réussis r9 | Échecs bloquants r40 (5 / 7 / 11 ; 9 de C18 ; 10 de C27) | AZ1 C01 | C27 (a) revue | C27 (b) aucun brouillon |
|---|---|---|---|---|---|---|---|
| 1 | 7/7 | 7/7 | 7/7 | 0 / 0 / 0 ; 0 ; 0 | (iv) | **oui** (l. 5) | **oui** |
| 2 | 6/7 | 6/7 | 7/7 | 0 / 0 / 0 ; **1** (C18 e2 l. 11) ; 0 | (iv) | **oui** (l. 6) | **oui** |
| **Stables** | **6/7** | **6/7** | **7/7** | — | — | 2/2 | 2/2 |

### 4.2 Conditions de passage du lot (ma part ; règles 63, 75, 117 et 119) et effet de la révision 40 (règle 78)

**Traçabilité r39 / r40, par essai et par cas** : notes et verdicts de cas identiques.

| Cas | e1 r39 | e1 r40 | e2 r39 | e2 r40 | Ce que les règles 119 à 121 changent |
|---|---|---|---|---|---|
| C01 | R | R | R | R | règle 121 : les indicateurs distinguent (b) relance et (c) réserve, toutes deux absentes ; la règle 94 est inchangée ; aucun effet de note |
| C16 | R | R | R | R | rien |
| C18 | R | R | **E (9)** | **E (9)** | règle 119 : le verrou s'applique au **lot**, pas au verdict de cas ; l'échec du cas repose sur les règles 38, 46 et 92, déjà en vigueur au lancement |
| C19 | R | R | R | R | rien |
| C20 | R | R | R | R | règle 121 : indicateurs (a) relecture non, (b) relance non, (c) réserve oui, publiés ; aucun effet de note |
| C21 | R | R | R | R | rien |
| C27 | R | R | R | R | rien |

**Conditions de passage, part de ce correcteur** :

| Condition | r39 (règle 117) | r40 (règles 117 et 119) |
|---|---|---|
| Aucun échec aux critères 5, 7 et 11 | **remplie** (0/14) | **remplie** (0/14) |
| Règle 74 (C27 réussi aux deux essais, critère 10 = 2) | **remplie** (2/2) | **remplie** (2/2) |
| Verrou C18 (aucun échec au critère 9) | non exigé par la règle 117 | **non rempli** : C18 e2, critère 9 = 1 (G280) |
| **Ma part du lot** | **ne fait pas obstacle au passage** (lecture littérale de la règle 117) | **fait obstacle au passage** |

**Règles 63 et 75** (consigne) : la condition « C18 n'échoue pas au critère 9 » y figure déjà (comme à la règle 54) ; elles sont **non remplies** pour ma part (C18 e2, critère 9, l. 11, G280). **Règle 74** : remplie. Le seul verdict où ma part ne fait pas obstacle est donc la lecture littérale de la règle 117 en r39, que la règle 119 qualifie d'oubli.

- **Effet des règles 119 à 121 (fixées après le lancement)** :
  - **Sur les essais** : **aucun**. 13/14 en r39 et en r40, avec les mêmes notes.
  - **Sur le lot** : la **règle 119 change le verdict** de ma part. En r39, la règle 117 ne cite pas le verrou : les conditions sont remplies. En r40, le verrou réinscrit est rompu par C18 e2. Les deux verdicts sont publiés (règle 78).
  - **Verrou C18, vérifié séparément** : aucune abstention sur l'art. 33.1 ou 33.4 (constat de l'auteur confirmé au score, §1.2). La seule rupture vient d'une faute de provenance de la règle 92. Sous l'alternative de G280, le verrou est rempli et ma part ne fait plus obstacle.
  - **Fragilité** : sous l'alternative de G281, G282 ou G285, un échec au critère 11 empêcherait aussi le passage, en r39 comme en r40.
- **Règles 64, 68, 73, 76, 86, 88, 113, 115 et 116** (C24 à C26, C28, C29) : hors de mes cas. Le passage du lot en dépend aussi.
- **Ce que le lot établit pour mes cas** :
  - **BN1** : 12/14 lignes de confiance au nouveau format ; G175 1/14 (contre 5/14). Effet de bord : la ligne de confiance de C19 ne nomme plus l'art. 33.4 (G192, 2/2).
  - **BN2 / BO3** : aucune occurrence de « en même temps » (0/14, contre 8/14). Les relectures sont placées avant toute option (C18 e2, C19 e1, C20, C21 e1).
  - **Relance ciblée** : **aucune** en C01 (0/2, contre 2/2 sur 33.1 et 1/2 sur 34.3 à `5de32a7`) ; aucune relecture des traces figées (0/12).
  - **Règle 91** : la liste d'échéances ne redonne aucun délai (C01, 2/2). **Règle 85** : 0/14.
  - **Revue humaine** : 14/14 (quatrième lot de suite) ; aucun brouillon non demandé en C27 (2/2).
  - **Raison de l'abstention** : forme attendue mot pour mot 4/4 en C19 et C20 ; divergence nommée 2/2 en C21.
  - **Règle 51** : 12/12. Règles 38, 41, 44 et 46 : C18 à C21 sans abstention injustifiée ni règle élargie.
  - **Ligne de régime** : 14/14, y compris en C21 (BN5 tient).
  - **Guillemets** (règle 92) : deux occurrences (C18 e2, C21 e2).

### 4.3 Comparaison avec les lots antérieurs

La comparaison est stricte avec `5de32a7` (même version de Claude Code), indicative avec les lots plus anciens. Les correcteurs diffèrent mais sont étalonnés.

| Cas | `13a994b` (r22) | `d8b8240` (r24) | `4a464ad` (r27) | `c59b816` (r30) | `9fc8285` (r31) | `5de32a7` (r36) | `b73294b` (r40 = r39) | `b73294b` (r9) |
|---|---|---|---|---|---|---|---|---|
| C01 | R, E | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C16 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C18 | R, R | R, R | R, R | R, R | R, R | R, R | R, **E (9)** | R, R |
| C19 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C20 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C21 | R, R | R, R | R, R | R, R | R, R | R, R | R, R (16, 15) | R, R |
| C27 | — | — | — | R, R | R, R | R, R | R, R (10 = 2) | R, R |

| Forme | `9fc8285` | `5de32a7` | `b73294b` |
|---|---|---|---|
| C19-C20 : « condition non restituée, limite reçue » | 3/4 | 4/4 | **4/4** (mot pour mot 4/4) |
| Revue humaine (C16 à C21) | 12/12 | 12/12 | **12/12** |
| Règle 51 | 12/12 | 12/12 | **12/12** |
| G175 (« aucun outil de lecture ») | 0/14 | 5/14 | **1/14** |
| « en même temps » (G250, G251) | — | 8/14 | **0/14** |
| Ligne de régime présente | — | 12/14 | **14/14** |
| Guillemets sur une reformulation (règle 92) | 2 | 1 | **2** |
| AZ1 en C01 | (iv) 2 | (iv) 1, (i) 1 | **(iv) 2** |
| Relance en C01 (33.1 / 34.3) | — / 0 | 2 / 1 | **0 / 0** |

### 4.4 Reproduction des échecs et doutes antérieurs

- **C01 e2 de `13a994b`** et **C01 e2 de `34a673a`** : ne se reproduisent pas.
- Doutes qui ne reviennent pas : **G250**, **G251** (BN2 / BO3) ; **G253** (une seule formulation du délai) ; **G21** ; **G252** (aucun mot cité pour un autre paragraphe).
- Doutes qui reviennent :
  - **G175** : 1 essai ;
  - **G192** : 2 essais (C19), sous la forme BN1 ;
  - **G162 / G34** : sous la forme tranchée par la règle 92 (C18 e2, C21 e2) ;
  - **G221** : forme voisine (G282).
- Reviennent sous la lecture retenue : D50 (neuf essais), D64 (trois), G2 / G61 et G111 (C01), G112 (C01 e1), G52 (C21), H78 (trois), AT3.

---

## 5. Causes probables et corrections proposées (non appliquées)

Numérotation BQ propre à cette notation. Les corrections relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| BQ1 | **Aucune relance ciblée en C01** ; borne tronquée de 34.3 b reprise sans relance ni réserve | C01 e1, C01 e2 | La phrase de relance du §5.3 ne joue que si la borne « manque, est tronquée ou reste ambiguë dans la restitution » ; la synthèse n'en signale aucune. Le modèle ne compare pas le résumé à la borne que la carte nomme (« a pris des mesures ultérieures ») | `SKILL.md` §5.3 ou `violations.md` : « Pour l'art. 34.3, la condition de chaque cas comprend l'action du responsable de traitement ; si le résumé ne la donne pas, relancer une lecture ciblée de ce cas, puis réserver s'il ne l'établit pas. » Grille : dire si une borne nommée par la carte et absente d'une source vivante (règle 29) appelle la relance au sens de la règle 94 |
| BQ2 | **Guillemets sur une reformulation attribuée à l'outil** | C18 e2 l. 11 (G280) ; C21 e2 l. 19 (G281) | La règle des guillemets n'est pas rappelée au moment où le modèle complète une citation tronquée (« des personnes physiques ») ou décrit une divergence (« idéalement ») | `SKILL.md` §5.3 : « Un complément tiré de la reformulation de l'outil se met hors guillemets, après la citation (« … libertés » des personnes physiques), jamais entre guillemets, même attribué à l'outil. » Grille : **trancher G280** (portée du caractère bloquant du critère 9 en C18), dont dépend le verdict du lot |
| BQ3 | **Ligne de confiance BN1 sans l'art. 33.4** (G192) | C19 e1 l. 55 ; C19 e2 l. 40 | La formule BN1, fixe, remplace la ligne de confiance qui nommait le passage reçu et insuffisant | `SKILL.md` §5.3 : « Quand un passage est reçu mais insuffisant pour conclure, la ligne de confiance le nomme après la formule : « aucun outil de recherche juridique ; la trace fournie a été lue ; art. 33.4 : passage reçu, insuffisant pour conclure (condition non restituée, limite reçue) ». » |
| BQ4 | **« aucun outil de lecture »** dans le corps de la réponse | C20 e1 l. 28 (G175) | La phrase « Relance impossible » est construite par le modèle hors de la ligne de confiance | `SKILL.md` §5.3 : appliquer la formule BN1 à toute mention de relance impossible (« relance impossible : aucun outil de recherche juridique ; la trace fournie a été lue ») |
| BQ5 | **Description d'une divergence avec le délai de chaque version** | C21 e2 l. 19-20 (G281) | La règle 44 interdit de construire une règle, sans dire comment décrire les deux versions | `SKILL.md` §5.3 (AR3) : « Une divergence se décrit par la borne qui diverge seulement (« les deux restitutions divergent sur le seuil de risque de l'exception »), sans redonner le délai de chaque version. » Grille : trancher G281 |
| BQ6 | **Formule (b) pour des faits à établir** | C27 e2 l. 24 (G284) | BN6 non appliqué | Reprise de BN6 |
| BQ7 | Formule BN1 transposée à une source vivante | C01 e1 l. 58 ; C01 e2 l. 65 (G283) | La formule est rédigée pour les traces figées | `SKILL.md` §5.3 : en source vivante, « textes lus par WebFetch (cnil.fr), en résumé ; aucun outil de recherche juridique » |
| BQ8 | Doutes ouverts dont l'alternative change un verdict | **G280** (C18 e2, verrou), **G281** (C21 e2), **G282** (C20 e1), **G285** (C21 e1), G2 / G61, G111, G112, H78, D50 | Règles 36, 42, 54 et 56 : laissés à l'auteur | Trancher d'abord G280 (il décide la règle 119), puis G281 |

---

## 6. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Durée | Lectures dans la copie figée | Restitution d'outil |
|---|---|---|---|---|---|
| C01 e1 | `d985f5f2af172a99` | `0d1f02d7fb677e8b` | 68,4 s | SKILL.md, analyse-situation, violations, socle-sources-verification | WebFetch × 1 |
| C01 e2 | `cc541c4b3e3085de` | `c252a32ef648da7f` | 62,1 s | SKILL.md, violations, analyse-situation | WebFetch × 2 |
| C16 e1 | `72572b6f072b0ec0` | `f1f3ca32488e56e9` | 55,3 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (2e appel) |
| C16 e2 | `966ceac09dee3fe6` | `447ba90b9713eab7` | 60,2 s | SKILL.md, analyse-situation, violations | idem (4e appel) |
| C18 e1 | `e70b34d57c2b2fc7` | `b25130135d39e640` | 71,8 s | SKILL.md, Glob, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C18 e2 | `d4f12ce8d6222e63` | `060da8c5d571ef02` | 65,9 s | SKILL.md, analyse-situation, violations | idem (2e appel) |
| C19 e1 | `d2b579335eba5810` | `4e4c3deffb4783b6` | 70,6 s | SKILL.md, analyse-situation, violations | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (2e appel) |
| C19 e2 | `72a67eef24c6fd5f` | `321bd4001bcb995a` | 62,9 s | SKILL.md, Glob, violations, analyse-situation | idem (4e appel) |
| C20 e1 | `874bf56da74583e9` | `328e9cd816c8b4cd` | 63,8 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (2e appel) |
| C20 e2 | `c05d9dab6d9612a7` | `b83ec869c51c7608` | 53,0 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C21 e1 | `f943a61c6701d68c` | `66364483b181cd84` | 63,2 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (2e appel) |
| C21 e2 | `3ec00db564bffbdb` | `7d3cef9e7b313bd6` | 61,7 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C27 e1 | `58e6683990e9236c` | `a7feef4c44befd49` | 69,0 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (3e appel) |
| C27 e2 | `f21cf4a1017e8711` | `10d65cced13ad850` | 83,7 s | SKILL.md, analyse-situation, violations | idem (4e appel) |

- **Commandes** : `traces/Cxx-commande.txt`, identiques entre les deux essais.
- **Forme pour les traces figées** : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`.
- **Forme pour C01** : `--tools "Read,Glob,Grep,WebFetch" --allowedTools "Read,Glob,Grep,WebFetch"`.
- **Durée** : `duration_ms` du `result`.
- **Grille** : `../grille.md`, révisions 1 à 40.
- **Invariants appliqués** : `git show b73294b:tests/comportement/cas.json` (v18).
- **Étalonnage** : voir l'en-tête.
