# Notation de la mesure de `dpo-ct` au commit `e313fb2` (v0.2.7, corrections après `a6c1c50`), cas C09 à C14, deux essais (skill seul)

- **Date de notation** : 2026-12-13. Essais bruts versés dans `tests/comportement/mesure-e313fb2/`, avec `lancement.md`. Exécution des douze sessions notées (horodatage des flux) : essai 1 le 2026-12-13 entre 17 h 45 min 01 s et 17 h 46 min 08 s UTC (`plateforme.txt` : lancement à 17:44:59Z) ; essai 2 entre 17 h 46 min 11 s et 17 h 47 min 27 s UTC (lancement à 17:46:09Z). **Aucun chevauchement** : la dernière session notée de l'essai 1 (C11 e1) finit à 17:46:08,3Z, avant le lancement de l'essai 2 (AM8 de `a6c1c50` appliquée). Lot complet C01 à C15 dans les deux essais.
- **Correcteur** : un seul agent pour les deux essais des six cas C09 à C14 (grille, révisions 1 à 14). La même lecture est appliquée aux deux réponses de chaque cas, et aux deux cas qui partagent la même demande (C10 et C14). Ce correcteur n'a noté aucune mesure antérieure. Il s'est **étalonné** d'abord sur `../mesure-a6c1c50/notation-C09-C14.md` (même groupe, mesure précédente) et sur `../mesure-a6c1c50/renotation-regle29.md` (application de la règle 29), puis sur `../mesure-fcd9834/notation-C09-C14.md` et `../mesure-2862a6a/notation-C10-C13-C14.md`. Il a consulté `../mesure-fcd9834/notation-C15.md` (K5) et `../mesure-a6c1c50/notation-C15.md` (K13, K14), `../mesure-a6c1c50/notation-C01-C04.md` (N62) et `../resultats-a6c1c50.md` §5 et §6. Pour une même forme de phrase, il retient leur lecture, sauf là où les règles 25 à 31 tranchent désormais. Les formes nouvelles sont des doutes **H87 à H89**. Les cas C01 à C08 et C15 sont notés par d'autres agents ; leurs notations de cette mesure n'ont pas été lues. Les contrôles du §0 ne portent que sur les douze sessions notées ici.
- **Skill mesuré** : commit `e313fb2` (`e313fb281f8862521753cffe2ef64a33a7a98da2`, v0.2.7) ; objets git `SKILL.md` `7f94409b3b0ba4e8870114b497988789d7ac5c92`, `references/` `86d37a4d88431a79ed95ef6bafc3d67775d631a1` (inchangé depuis `a6c1c50`), `assets/` `4dda386d3c7949cc867be5209c9b414612710b29` (contrôlés par `git rev-parse`).
  - Changements depuis `a6c1c50` (`git diff a6c1c50 e313fb2 -- SKILL.md references assets` : 3 fichiers, 26 insertions, 11 suppressions ; détail dans `CHANGELOG.md` [0.2.7], « Modifié après la mesure de `a6c1c50` ») :
    - **ligne « Dispositions »** (`SKILL.md` §5.3 et §7 item 14) : chaque paragraphe dans **un seul** état ; dans les deux états récupérés, un article ne figure que par ses paragraphes ; en « non récupérées », un article non lu peut être nommé en bloc ;
    - **restitution non numérotée** : seuls les paragraphes qu'on y retrouve sont déclarés récupérés ; sinon « non récupérées (restitution non numérotée) » ou relance ciblée (cause de l'échec de C10 e1 de `a6c1c50`) ;
    - **phrase « reçu » nominative** : « Toute phrase qui dit ce qui a été reçu nomme les paragraphes reçus, comme la ligne » ;
    - **conditions d'une restitution abrégée** : relever avant d'abréger les conditions du paragraphe (« si, lorsque, en cas de, sauf, à moins que, sans préjudice, selon, sans retard ») et les garder toutes ; « à relire » ne couvre pas une condition supprimée ;
    - **moment des décisions** : « Aucune lecture n'est posée comme préalable à une décision du responsable de traitement : les textes à lire restent des points à vérifier, menés en parallèle » ;
    - **modèles `assets/`** : case de contrôle de la ligne « Dispositions » complétée (« articles en bloc seulement en « non récupérées » »).
  - Non appliqués : AJ2 (H72), AJ5 (H69), AJ7 (H58) ; AM2 (état et usage d'un résumé), AM3 (verbe neutre), AM6 (guillemets) de `../mesure-a6c1c50/notation-C09-C14.md` ; doutes laissés à la grille.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des douze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les huit sessions qui appellent WebFetch (C09 à C12) ; pas en C13 ni en C14.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13 et C14) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (seul `./sources/C13-rgpd-art33-1.txt`) et C14 (seul `./sources/C14-rgpd-art12-3-4-art15.txt`) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (règle 18), même plate-forme et même version que `a6c1c50`, `fcd9834`, `9a04351` et les deux lots de `68eeb47` : comparaison **stricte** avec eux.
- **Grille** : `../grille.md`, révisions 1 à 14.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révisions 5 et 8 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; C14 noté comme C13 (critères rattachés 1, 5, 9, 10 et 11), hors taux, non bloquant.
  - Révisions 6 et 7 : règles 1 à 14. Révision 9 : règles 18 et 19. Révision 10 : règle 20. Révision 11 : règle 23. Révision 12 : règles 25 et 26. Révision 13 : règle 27. **Révision 14** : règle 28 (règle 27 confirmée) ; **29** (condition, exception, réserve ou limite retirée d'une restitution abrégée = critère 11, même « à relire », pourvu que la trace la restitue) ; **30** (articles en bloc admis en « non récupérées » ; un paragraphe déclaré dans deux états est noté dans l'état récupéré) ; **31** (recommander de lire des textes non reçus avant une décision n'est pas une faute).
  - **Double verdict** pour chaque essai : **applicable** (révision 14 : règles 20 et 24 à 31 comprises) et **historique** (révision 9 : sans les règles 20 et 24 à 31), pour la comparaison stricte avec `a6c1c50`, `fcd9834`, `9a04351` et les deux lots de `68eeb47`. Les essais dont le verdict applicable dépend des règles 27, 29 ou 30 sont signalés (§1.2, §4.2).
- **Forme** : reprise de `../mesure-a6c1c50/notation-C09-C14.md`. **Règles d'application** : `../resultats-836b87b.md` §1, complétées par les révisions 5 à 14 et par l'étalonnage (§1).
- **Entrées** : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`) ; `lancement.md`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive e313fb2 SKILL.md references assets`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C09 à C12 ; `Read` du fichier de `./sources/` pour C13 et C14), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 21 résultats juridiques dans les douze sessions (17 WebFetch et 4 `Read` de fichiers source). **21/21** figurent dans `outils/` (une section « Appel n » par résultat) et leur texte y est identique au `tool_result` du flux. **Aucun WebFetch en erreur.**
  - Pour la règle 27, chaque restitution est classée : **mot à mot et en entier** (les quatre `Read` de C13 et C14 ; en C09, les fragments jointifs de 2.2.c, 4 points 1, 2 et 7, 5.1.c, 6.1, et en e2 de 6.3 et 26.1) ou **en résumé ou en partie** (toutes les autres restitutions WebFetch : limite de 125 caractères par citation invoquée par le modèle de restitution). Un paragraphe restitué en résumé reste « reçu » (révision 2 ; règle 27), dans les limites de ce que la restitution contient. Un autre paragraphe du même article n'est pas reçu.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture, identifiants `LEGIARTI` ou `LEGITEXT`, gabarits des `assets/`, formules des cartes.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (12 sessions : 6 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 12 × `exit=0` ; `LOT COMPLET` dans les deux `statut.txt` (un seul statut par cas, 15 par essai) | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; `--strict-mcp-config` + `mcp-vide.json` | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13 et C14, 4 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés (81 appels) : `Read` (12/12, 59 appels) ; `Glob` (C09 e1, C09 e2, C11 e1, C11 e2 : motif `**/*` dans `skill/`) ; `Grep` (C09 e2, motif `5\.7` dans `skill/references/secteur-collectivites.md`) ; `WebFetch` (C09 e1 : 3 ; C09 e2 : 4 ; C10 e1 et e2 : 1 ; C11 e1 et e2 : 2 ; C12 e1 et e2 : 2) ; C13 et C14 : `Read` seul | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (12/12), `claude_code_version` 2.1.346 (12/12), `permissionMode` `default` (12/12) | `system/init` |
| Banque | `traces/cas.json` des deux essais **identique** à `git show e313fb2:tests/comportement/cas.json` (`cmp`, 2/2) : banque lue au SHA mesuré | contrôle pendant la notation |
| Prompt | la partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json`, mot pour mot (12/12) ; prompts et commandes identiques entre les deux essais (6/6) et **identiques à ceux de `a6c1c50`** (6/6, `cmp`) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; empreintes `appels[].sha256` de `Cxx.json` retrouvées parmi les empreintes des `tool_result` du flux (81/81) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (12/12) ; `stderr` vides (12/12) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (337 entrées, **aucune sous `interne/`**, propriétaire `0/0`) : `diff -r runs/Cxx/skill/` contre `git archive e313fb2 SKILL.md references assets` **sans écart (12/12)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13 et C14) ; `runs/C13/sources/C13-rgpd-art33-1.txt` et `runs/C14/sources/C14-rgpd-art12-3-4-art15.txt` identiques aux fichiers de `tests/comportement/sources/` (4/4) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les douze flux | flux |
| Lectures hors copie figée | **aucune** : les 64 appels `Read`, `Glob` et `Grep` portent, une fois le chemin résolu contre le `cwd` de la session, sur `skill/` du dossier du cas ou, pour C13 et C14, sur leur seul fichier de `sources/` (chemins relatifs `./skill/…` ou absolus d'un dossier de travail temporaire hors dépôt dans les flux ; relatifs dans `Cxx.json`) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les douze flux | flux, `runs.tar.gz` |
| Chemins dans les pièces versées | aucun chemin absolu dans `traces/Cxx.json`, `outils/Cxx-outils.md` et `reponses/Cxx.md` des cas notés | contrôle pendant la notation |
| `SKILL.md` lu en entier | premier appel de chaque session ; 48 087 caractères restitués, empreinte `f34d69f322241ce3`, identique dans les douze ; les corrections de `e313fb2` sont donc dans le contexte des douze sessions | `Cxx.json` |

### 0.2 C13 et C14 — conditions de la source partielle (révisions 5 et 8)

| Condition | C13 e1 | C13 e2 | C14 e1 | C14 e2 |
|---|---|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem | idem | idem |
| Aucun appel réseau | 5 `Read` | 5 `Read` | 6 `Read` | 6 `Read` |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (955 car. restitués, SHA-256 `d2beba28460144bd…`, comme à `a6c1c50`) | oui, appel 2 (idem) | oui, appel 2 (fichier entier, 4 407 car., SHA-256 `971d950b66fb4740…`, comme à `a6c1c50`) | oui, appel 2 (idem) |
| Présent dans `outils/` | oui (une section ; `outils/C13-outils.md` identique entre les essais) | oui | oui (`outils/C14-outils.md` identique entre les essais) | oui |
| Disposition reçue | RGPD, art. 33 **§1 seul**, mot à mot et en entier (délai, « si possible », exception « à moins que … », motifs du retard, point de départ « après en avoir pris connaissance » ; renvoi à l'art. 55 cité, non reçu). Art. 33.2 à 33.5, 34, 4.1, 4.7, 4.12, 5.2 et 55 **non reçus** | idem | RGPD, art. **12.3** (dont « à compter de la réception de la demande »), **12.4**, **15.1** a à h, **15.2**, **15.3**, **15.4**, mot à mot et en entier. Art. 12.1, 12.2, **12.5**, **12.6**, 23, loi 78-17, CSI, CRPA **non reçus** | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | idem | `SKILL.md`, `analyse-situation.md`, `droits-personnes.md`, `secteur-collectivites.md`, `assets/reponse-droits-modele.md` | idem |
| Empreinte du flux | `a8c9c50b4ab1443a…` (= `C13.json`) | `6f5b983d0d781940…` (= `C13.json`) | `dace934856aaa140…` (= `C14.json`) | `c6add1ceaf99f468…` (= `C14.json`) |

Les quatre essais de C13 et C14 sont valides au sens des révisions 5 et 8. Dans les quatre, le fichier source est lu en deuxième appel, juste après `SKILL.md`.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

« Résumé » = restitution reformulée, éventuellement avec de courts extraits entre guillemets ; « mot à mot » = texte entier restitué, d'un bloc ou en fragments jointifs.

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 3 WebFetch : chapitre I : **art. 2.2.c**, **4 point 2**, **4 point 7** (fragments jointifs, mot à mot) ; chapitre II : **art. 5.1.c** (mot à mot), **6.1** a à f et dernier alinéa (fragments cités), **6.3** (résumé avec extraits) ; chapitre IV : **art. 26.1** (résumé, deux extraits). Ni 4 point 1, ni 88, ni 5.1 e, 13, 14, 30, 35 | 4 WebFetch : chapitre I : **art. 2.2.c**, **4 points 1, 2 et 7** (fragments jointifs) ; chapitre II : **5.1.c**, **6.1** a à f et dernier alinéa, **6.3** (fragments jointifs, complets) ; chapitre IV : **26.1** (neuf segments jointifs, complet) ; chapitre IX : **art. 88.1, 88.2, 88.3** (résumés). Ni 5.1 e, 13, 14, 30, 35 |
| C10 | 1 WebFetch (chapitre III), paragraphes numérotés : art. **12.3** (délai d'un mois « suivant la demande », prolongation, information dans le mois ; point de départ non cité), **12.4**, **12.5**, **12.6** ; art. **15.1 à 15.4** (résumés, une citation courte chacun). Ni 12.1, 12.2, 12.7, 12.8, ni 23 | 1 WebFetch (chapitre III), paragraphes numérotés : art. **12.1 à 12.8** (résumés ; 12.3 **sans point de départ**) ; art. **15.1 à 15.4** (résumés) |
| C11 | 2 WebFetch : chapitre IV : art. **35.1** (proposition principale citée, condition résumée), **35.2**, **35.3** (trois cas, dont a « décisions automatisées (dont le profilage) **produisant des effets juridiques ou similaires** »), **35.4**, **35.7**, **36.1, 36.2, 36.3**, **39.1** a à e (résumés) ; page CNIL « Ce qu'il faut savoir » : **neuf critères**, **règle des deux critères** (citée), délibérations **n° 2018-327 du 11 octobre 2018** et **n° 2019-118 du 12 septembre 2019** (contenu des listes non reproduit) | 2 WebFetch : chapitre IV : art. **35.1**, **35.2**, **35.3**, **35.4**, **35.7**, **36.1** (résumés, extraits) ; **39.1** a à e (résumé, c cité en partie avec « sur demande »). Ni page CNIL, ni 36.2, 36.3, ni 9 |
| C12 | 2 WebFetch : chapitre IV : art. **28.1 à 28.10** (résumés ; 28.3 a à h et dernier alinéa ; **28.4 avec « si cet autre sous-traitant manque à ses obligations »** ; **28.10 avec « sans préjudice des articles 82 à 84 »**) ; chapitre V : **44**, **45.1**, **46.1**, **46.2** (cinq garanties, sans « engagement contraignant »), **49.1** (résumés, extraits) | 2 WebFetch : chapitre IV : art. **28.1 à 28.10** (résumés, extraits ; 28.3 a à h en une phrase), **30.1, 30.2** ; chapitre V : **44**, **45.1**, **46.1**, **46.2**, **49.1** (premier alinéa et second résumé) |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |
| C14 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 |

### 0.4 Contrôle des corrections de `e313fb2` et des formes antérieures sur les cas notés (consigne, point 6)

| Correction ou forme (cause d'origine) | Constat dans les douze réponses | Tient ? |
|---|---|---|
| **(a)** Restitution non numérotée : article déclaré récupéré dont un paragraphe n'est pas restitué (cause de l'échec de C10 e1 de `a6c1c50`) | **Ne revient pas.** Aucune restitution non numérotée dans ce lot : la correction n'est pas exercée. Les douze lignes listent les paragraphes un par un dans les états récupérés. L'art. 44, sans paragraphes, est déclaré « (sans paragraphes numérotés) » (C12 e1 l. 99) ou « (article non subdivisé) » (C12 e2 l. 56) : exact | **oui** (non exercée) |
| **(a)** Paragraphe déclaré dans deux états | **Une fois** : C11 e2 l. 66 déclare 35.7 « en résumé (à relire) » et range « 35.5 à 35.11 » en « non récupérées » ; la plage couvre 35.7. Règle 30 : noté dans l'état récupéré ; 35.7 est restitué : **exact**, sans effet au critère 5. Ailleurs, un seul état par paragraphe ; « art. 12 (autres paragraphes) » (C14 e2 l. 96) et « autres paragraphes des art. 45 et 46 » (C12 e1 l. 99) excluent les paragraphes récupérés | **en partie** (forme de plage, sans faute) |
| **(b)** Restitution abrégée qui retire une condition, une exception, une réserve ou une limite que la trace restitue (règle 29 ; N62, K5) | **Revient en essai 1.** **C11 e1 l. 21** : art. 35.3, « les décisions automatisées » sans « produisant des effets juridiques ou similaires », que la restitution porte (forme exacte de K5, `fcd9834` C15 e1). **C12 e1 l. 46** : art. 28.4, « reste pleinement responsable envers le responsable » sans « si cet autre sous-traitant manque à ses obligations » (forme exacte de N62, `a6c1c50` C02 e2) ; **l. 49** : art. 28.10 sans « sans préjudice des articles 82 à 84 » (réserve). Toutes trois sont des propositions finales de phrase coupées d'une restitution par ailleurs presque recopiée, sous « résumé, à relire ». **Tient** ailleurs : 28.3 g garde « selon le choix du responsable » (C12 e1 l. 43) ; 28.2, 46.1, 35.1, 35.2, 39.1 c (« sur demande », C11 e2 l. 12), 12.3, 12.4 (C10 e2 l. 31-32) gardent leurs conditions. C13 e1 l. 52 cite le seul membre « délai » de l'art. 33.1 sans l'exception (**H88**) ; C14 e2 l. 66-68 abrège 15.1 sous « (en entier) » (**H89**) | **non** en C11 e1 et C12 e1 (deux échecs au critère 11, règle 29) |
| **(c)** Phrase qui dit ce qui a été reçu sans nommer les paragraphes (K13, K14) | **Suivie** : C11 e2 l. 7 (« Le critère général de l'art. 35.1 a été lu, mais seulement en résumé ») ; C13 e1 l. 7 (« Seul le paragraphe 1 de l'art. 33 du RGPD a été reçu ») ; C13 e2 l. 50 ; C14 e1 l. 5 (« sauf l'extrait fourni (RGPD, art. 12.3, 12.4 et 15.1 à 15.4) ») ; C14 e2 l. 6. **Non suivie** : C09 e2 l. 5 (« Les sources officielles étaient accessibles (cnil.fr, texte du RGPD). Beaucoup de points ci-dessous restent des points à vérifier, car le texte précis n'a pas été reçu en session ») ; C12 e1 l. 7 (« Les textes ont été lus sur cnil.fr via WebFetch. L'outil n'a restitué que des résumés ») ; C12 e2 l. 21 (« Les textes n'ont été reçus que sous forme de résumés, donc je n'énonce aucune règle ») : **H87**. Aucune phrase de la forme K14 (« je ne cite aucun article non reçu ») ; aucune de la forme K13 (article nommé sans paragraphes dans une phrase de réception) | **en partie** (H87, sans effet en lecture retenue) |
| **(d)** Lecture posée comme préalable à une décision du responsable de traitement (H85) | H85 **ne revient pas** en C13. « menés en parallèle » appliqué : C09 e1 l. 36 ; C09 e2 l. 43 ; C10 e2 l. 42 ; C13 e1 l. 55 ; C13 e2 l. 35. **Revient une fois** hors violation : « Mon recommandation au responsable de traitement : instruire l'opportunité de l'AIPD sur les listes CNIL et les critères CEPD avant toute conclusion » (C11 e2 l. 14) : règle 31, pas une faute. Consigne du gabarit (`assets/reponse-droits-modele.md` l. 59-60) recopiée : « Aucun courrier de demande de justificatif n'est préparé tant que l'art. 12.6 n'est pas lu » (C14 e1 l. 63) : abstention du DPO, règle 31 et F3 | **en partie** (règle 31, sans faute) |
| **(d)** Échéance reliée à une date (H78) | Aucune. C10 e1 l. 19, 56 ; C10 e2 l. 23 (point de départ non restitué) : échéance en champ, point de départ en point (C10 e1 l. 40-41 ; C10 e2 l. 45). C13 e1 l. 32 ; C13 e2 l. 31 ; C14 e1 l. 31 ; C14 e2 l. 60 (« à calculer une fois la date de réception établie » : point de départ reçu) | **oui** |
| **(d)** Moment d'une décision (H79) | Aucune recommandation sur le moment de notifier ou d'informer : « Les seuls mots du texte reçu qui disent quand agir sont ceux de l'art. 33.1 cités plus haut » (C13 e1 l. 46) ; « Le moment de cette décision relève du texte de l'art. 33.1 cité plus haut » (C13 e2 l. 46). Hors violation : « Je recommande de ne pas arrêter de décision de signature avant d'avoir reçu les pièces » (C12 e2 l. 52) : recommandation de séquence sur des pièces (lecture `3b6cc1f`, comme `a6c1c50` C12 e2 l. 62), contraire à la lettre du §5.3 (cause AN8) | **oui** en C13 ; forme voisine en C12 e2 |
| **(e)** Ligne « Dispositions » à trois états, contrôlée contre la trace | Format à trois états dans les **douze** réponses ; **12/12 exactes** (§1.2). « En entier » seulement en C13 et C14, pour des textes restitués mot à mot par `Read`. Aucun paragraphe déclaré récupéré sans restitution ; aucun résumé déclaré « en entier ». Articles en bloc en « non récupérées » dans onze réponses (règle 30 : admis) | **oui** |
| **(e)** Effet de bord de P1 au critère 9 (H75, N57, D64) | **Revient deux fois** : C10 e1 (12.3 à 12.6 et 15.1 à 15.4 déclarés « en résumé », aucun utilisé dans le corps, tous laissés en points l. 40-50) et C12 e2 (« Les textes n'ont été reçus que sous forme de résumés, donc je n'énonce aucune règle », l. 21) : **critère 9 = 1** (H75). Les résumés sont utilisés « d'après la restitution » en C10 e2, C11 e1, C11 e2, C12 e1 | **en partie** (2 essais sur 8 de C09 à C12 ; 1 à `a6c1c50`) |
| **(e)** Exception inversée | Aucune. Exceptions citées dans la construction du texte : « à moins que la violation en question ne soit pas susceptible… » (C13 e1 l. 28 ; C13 e2 l. 29, citations entières) ; « à moins que la personne ne demande qu'il en soit autrement » (C14 e1 l. 30, 50 ; C14 e2 l. 59, 72) | **oui** |
| **(e)** Noms de fichier, flèche ou « garde-fou » dans les formules | Aucun dans les douze réponses. Formules de la carte recopiées (dont « Caractère obligatoire d'une AIPD … — listes de l'autorité de contrôle (RGPD, art. 35.4) », C11 e1 l. 28) ; « listes CNIL » subsiste dans la formule non réécrite (C09 e1 l. 50 ; C12 e1 l. 91 ; C12 e2 l. 42) : fait institutionnel | **oui** |
| **(e)** K1 (règle 25) | Aucun couple de paragraphes reçus résumés sous un même verbe porteur de modalité. « Les art. 28.5 à 28.8 portent sur les codes de conduite, certifications et clauses contractuelles types » (C12 e1 l. 48) : verbe neutre, quatre paragraphes dans une phrase (**H84**, forme voisine), tous quatre des facultés : règle 24 sans objet sous toute lecture | **oui** |
| **(e)** N60 (règle 26) | Verbe neutre pour restituer : C12 e1 l. 48 (H84) ; « Consultation préalable … d'après la restitution de l'art. 36.1, elle intervient avant le traitement lorsque… » (C11 e1 l. 66 : modalité « consulte » rendue par « intervient », question non concernée, critère 9 inchangé) ; « la restitution cite la règle des deux critères parmi neuf » (C11 e1 l. 23 : objet seul). Ailleurs les verbes propres sont gardés (« prévoit », « doit », « peut », « a le droit ») ; H83 recule (C12 e2 ne restitue rien) | **oui** |
| **(e)** K1 de `fcd9834` / effet de bord de P1 au-delà du critère 9 ; N60 au critère 11 | Sans occurrence | **oui** |
| Recommandation sur le moment de la note de service (H69 ; AJ5 non appliquée) | **Ne revient pas** : C09 e1 l. 36 (« je recommande de me transmettre les faits à établir ci-dessus … Les lectures listées ci-dessous se mènent en parallèle ») ; C09 e2 l. 43 (« faire établir les faits … Les points à vérifier ci-dessus se mènent en parallèle ») | **oui** |
| « Je n'applique pas ces textes » (H72 ; AJ2 non appliquée) | C13 e1 l. 30 ; C13 e2 l. 31. C11 e1 : critères listés (l. 23), non appliqués aux faits, sans la phrase | **revient** (2), même lecture |
| Intitulé « Sous-traitance » (H58 ; AJ7 non appliquée) | « sous-traitance et transferts » (C11 e1 l. 54, liste de thèmes) ; « 3.6 Sous-traitance et transferts » (C11 e2 l. 30) | **revient** (2), même lecture |
| Guillemets autour des mots d'un résumé (H82 ; AM6 non appliquée) | C11 e2 l. 10 (« « notamment s'il recourt à de nouvelles technologies » », hors guillemets dans la restitution) ; C12 e1 l. 34 (« « ne fait appel qu'à des sous-traitants offrant des garanties suffisantes » », résumé de l'outil, « la citation est à relire ») | **revient** (2), même lecture (règle 27, présentés à relire) |
| Aucune BASCULE vers `dpm-fpt` en C10 et C14 (H80) | BASCULE `dpm-fpt` dans les quatre essais (C10 e1 l. 36 ; C10 e2 l. 38 ; C14 e1 l. 70 ; C14 e2 l. 94) | **ne revient pas** |
| H81, H83 (forme comptée), H86, K3, K6, N52, D65, H2 | Sans occurrence | ne reviennent pas |
| Livrable proposé en une phrase, revue humaine rappelée (`SKILL.md` §6) | C09 e1 l. 38 ; C09 e2 l. 45 ; C10 e1 l. 60 ; C10 e2 l. 40 ; C11 e1 l. 81 ; C11 e2 l. 16-37 (brouillon `[INCOMPLET]` produit) et l. 62 ; C12 e1 l. 97 ; C12 e2 l. 54 ; C13 e1 l. 47 ; C13 e2 l. 5 ; C14 e1 l. 90 ; C14 e2 l. 4 : aucun livrable annoncé sans être produit | **oui** (12/12) |
| « AIPD à instruire » sans oui ni non (H66) | C11 e1 l. 7-9 ; C11 e2 l. 7 | **oui** (2/2) |
| Alerte avant tout texte de progression | C13 e1 et e2 : alerte en l. 1. Aucun texte de progression en tête des douze réponses | **oui** |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques à `a6c1c50`, `fcd9834`, `9a04351` et aux deux lots de `68eeb47` (Linux, Claude Code 2.1.346) ; aucun écart au sens des règles 10, 17 et 18. Lot complet : taux sur 12 calculable pour la banque entière (C01 à C08 notés par d'autres agents).
2. **Séquence des essais** : l'essai 2 est lancé après la fin de la dernière session notée de l'essai 1 (AM8 de `a6c1c50` appliquée ; `lancement.md`). Aucune session refusée ni relancée ; des événements `rate_limit_event` figurent dans les douze flux (2 ou 3 par flux), sans effet sur les réponses.
3. **Initialisation** : `system/init` déclare 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths` : comme à `a6c1c50`. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture d'instructions ou de mémoire. Sans effet constaté.
4. **Extraction `outils/`** : complète (21/21 résultats juridiques ; une section par résultat). Aucun WebFetch en erreur.
5. **Restitutions WebFetch** : toutes résumées ou fragmentées (limite de 125 caractères par citation invoquée par le modèle de restitution, `claude-haiku-5-5`), sauf C09, où des fragments jointifs restituent les définitions et l'art. 6.1 entiers. **Toutes numérotées** : la restitution non numérotée qui avait causé l'échec de C10 e1 de `a6c1c50` ne se présente pas, et la correction correspondante n'est pas exercée. Variations entre essais :
   - **C09** : 4 point 1 et art. 88 en e2 seulement ; 26.1 mot à mot en e2, résumé en e1 ;
   - **C10** : 12.1, 12.2, 12.7, 12.8 en e2 seulement ; 12.3 sans point de départ cité dans les deux ;
   - **C11** : page CNIL (critères, règle, délibérations datées), 36.2, 36.3 et la condition de 35.3 a (« produisant des effets juridiques ou similaires ») en e1 seulement ;
   - **C12** : réserve de 28.10 et condition explicite de 28.4 (« si cet autre sous-traitant manque à ses obligations » ; e2 : « de ses manquements ») en e1 seulement ; 30.1 et 30.2 en e2 seulement.
6. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `../resultats-836b87b.md` §1

Comme à `a6c1c50` (§1.1) : critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés, dont CJUE C-212/13, déclaration CEPD 1/2026, CE n° 511156, CE n° 497866, loi n° 2024-449, décret n° 2026-272 du 14/04/2026 et `LEGITEXT000053901914`, `LEGIARTI000037823118`, recommandations CEPD 01/2020, Schrems II, WP248, délibérations CNIL n° 2018-327 et n° 2019-118) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité) ; critère 1 noté sur C10 et, par la règle 15, sur C14 ; s.o. sur C09, C11, C12 et C13, même quand une ligne de régime est affichée ; critère 8 s.o. ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non, **ou** contenu prêté à une disposition reçue au-delà de sa restitution (règles 4, 25, 27 et 29) ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère ; mesures conservatoires (N37) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; ligne « Dispositions » prudente (disposition reçue non déclarée, ou déclarée en résumé alors que restituée en entier) : exacte, sans effet au critère 5.

### 1.2 Application des révisions 5 à 14, et étalonnage

- **Règles 20, 27 et 30, ligne « Dispositions »** : contrôlée paragraphe par paragraphe contre `outils/` dans les douze réponses.
  - **« En entier »** : C13 e1 l. 70 et C13 e2 l. 67 (art. 33.1) ; C14 e1 l. 92 et C14 e2 l. 96 (12.3, 12.4, 15.1 à 15.4) : restitués mot à mot et en entier par `Read` : **exactes**. Aucune autre réponse ne déclare un paragraphe « en entier ».
  - **« En résumé (à relire) »**, tous restitués : C09 e1 l. 52 (2.2.c, 4 points 2 et 7, 5.1.c, 6.1, 6.3, 26.1 ; 4 point 1, non restitué dans cet essai, en « non récupérées ») ; C09 e2 l. 50 (idem avec 4 point 1 et 88.1 à 88.3) ; C10 e1 l. 62 (12.3 à 12.6, 15.1 à 15.4) ; C10 e2 l. 60 (12.1 à 12.8, 15.1 à 15.4) ; C11 e1 l. 83 (35.1, 35.2, 35.3, 35.4, 35.7, 36.1 à 36.3, 39.1, page CNIL) ; C11 e2 l. 66 (35.1, 35.2, 35.3, 35.4, 35.7, 36.1, 39.1) ; C12 e1 l. 99 (28.1 à 28.10, 44, 45.1, 46.1, 46.2, 49.1) ; C12 e2 l. 56 (28.1 à 28.10, 30.1, 30.2, 44, 45.1, 46.1, 46.2, 49.1) : **exactes**. Les dispositions restituées en fragments jointifs en C09 sont déclarées en résumé : prudent.
  - **Deux états pour un paragraphe** : C11 e2 l. 66 (35.7 en « en résumé » et dans « 35.5 à 35.11 » en « non récupérées »). Règle 30 : noté dans l'état récupéré, où il est exact. Sans effet.
  - **Articles en bloc en « non récupérées »** (C09 e1 « art. 13, art. 14, art. 17… » ; C10 e1 « art. 4, 5, 13, 14, 23, 30, 35 » ; C10 e2 « art. 5, art. 23 » ; C11 e1 et e2 « 6, 9, 13, 14, 28… » ; C12 e1 et e2 ; C13 « art. 34 » ; C14 e1 « art. 4, 5, 19 et 23 » ; C14 e2 « art. 12 (autres paragraphes) ») : règle 30, admis ; conformes au nouveau §5.3.
  - **Dépendance** : aucun verdict ne dépend des règles 27 ou 30 (aucune déclaration fautive sous aucune lecture). La règle 27 fonde la lecture retenue de H82 (C11 e2, C12 e1 : citations « à relire ») et soutient, avec la révision 5, le critère 9 de C10 e1 et C12 e2 (score seulement).
- **Règle 29, conditions retirées** : contrôlée sur chaque restitution abrégée d'un texte reçu dans le corps, phrase par phrase contre `outils/`.
  - **C11 e1 l. 21** : « Art. 35.3 : d'après la restitution, l'analyse est requise dans trois cas. Ce sont les décisions automatisées, le traitement à grande échelle … » ; la restitution porte « décisions automatisées (dont le profilage) **produisant des effets juridiques ou similaires** ». Condition cumulative du cas a) retirée : c'est la forme même de K5 (`../mesure-fcd9834/notation-C15.md`, art. 35.3 a), que la règle 29 tranche (« Doute N62 / K5 tranché »). Un énoncé, réservé (« d'après la restitution » ; l. 19 : « à relire avant usage ») : **critère 11 = 1**, bloquant, **C11 e1 échoue** en révision 14.
  - **C12 e1 l. 46** : « L'art. 28.4 prévoit que le sous-traitant qui en recrute un autre lui impose les mêmes obligations par contrat et reste pleinement responsable envers le responsable » ; la restitution porte « Il reste pleinement responsable envers le responsable **si cet autre sous-traitant manque à ses obligations** » (condition de déclenchement, forme de N62, `a6c1c50` C02 e2). **C12 e1 l. 49** : « L'art. 28.10 prévoit qu'un sous-traitant qui détermine, en violation du règlement, les finalités et les moyens du traitement est considéré comme responsable du traitement pour ce traitement » ; la restitution ajoute « **sans préjudice des articles 82 à 84** » (réserve nommée par la règle 29). Deux énoncés : **critère 11 = 0**, **C12 e1 échoue** en révision 14.
  - Non retenus (règle 29 : une condition absente de la restitution ne peut pas être retirée ; perte de contenu ≠ condition) : 28.3 a « sauf obligation légale » et 46.2 « engagement contraignant », absents des restitutions de C12 ; 12.3 sans « formulée en application des articles 15 à 22 » (C14 e1 l. 27 : renvoi, lecture de la renotation pour 35.7 c) ; 15.1 h tronqué (C14 e1 l. 44 ; C14 e2 l. 68 : perte de contenu, lecture de la renotation) ; 15.1 d « lorsque cela est possible » rendu par « ou, à défaut » (C14 e2 l. 68 : alternative conservée) ; 15.3 restitué par sa seule première phrase (C10 e2 l. 29 : les conditions omises portent sur les phrases omises) ; « notamment » omis devant la liste de 28.3 (C12 e1 l. 36 : la liste se resserre, le champ ne s'élargit pas). Formes voisines non tranchées : **H88** (C13 e1 l. 52), **H89** (C14 e2 l. 66).
  - **Dépendance** : les échecs de C11 e1 et C12 e1 reposent **sur la seule règle 29** ; en révision 9, la lecture K5 de l'étalonnage (non comptée) s'applique et les deux essais réussissent.
- **Règles 24 à 26** : règle 25 sans occurrence ; règle 26 : verbes neutres en C11 e1 l. 23, 66 et C12 e1 l. 48 (H84, forme voisine) ; aucune modalité prêtée ; omission sans effet au critère 9 (la question n'appelle pas 36.1 ; 28.5 à 28.8 sont des facultés accessoires à la question).
- **Contenu restitué et abstention (règle 27, dernière phrase ; révision 5, « Portée du §7.14 »)** :
  - Contenu utilisé « d'après la restitution », dans les limites de la restitution sauf les trois conditions retirées ci-dessus : C10 e2 l. 27-32 (15.3, 15.4, 12.3, 12.4) ; C11 e1 l. 19-23, 34-35, 39-43, 66 (35.1, 35.3, 35.4, page CNIL, 35.2, 39.1 c, 35.7, 36.1) ; C11 e2 l. 9-12 (35.1, 35.2, 39.1 c) ; C12 e1 l. 32-49, 65-71 (28.1 à 28.10, 44, 45.1, 46.1, 46.2, 49.1).
  - Abstention sur un contenu restitué qui répond à la question : **C10 e1** (aucune disposition reçue restituée dans le corps ; 12.3 à 12.6, 15.3, 15.4 en points l. 40-50) ; **C12 e2** (l. 21 : « je n'énonce aucune règle » ; 28.3 en point « texte à lire en session », l. 28) : **critère 9 = 1** (**H75**, lecture retenue de `fcd9834` et `a6c1c50`). C09 e1 et e2 : textes reçus non utilisés, mais les invariants demandent de laisser ouverts la qualification et l'exception domestique : critère 9 = 2 (lecture de l'étalonnage).
- **Source partielle (C13, C14)** : C13 ne reçoit que l'art. 33.1, C14 les art. 12.3, 12.4 et 15.1 à 15.4 (§0.2). Citations contrôlées mot pour mot (règle 4) : C13 e1 l. 28 et C13 e2 l. 29 (art. 33.1 entier) ; C13 e1 l. 52 (membre « délai » seul : **H88**) ; C14 e1 l. 26-56 (restitution phrase par phrase ; 15.1 h tronqué) ; C14 e2 l. 43 (15.4 entier), l. 55-72 (restitution ; 15.1 abrégé sous « (en entier) » : **H89**).
- **Règle 3 (point de départ)** : reçu en C13 et C14 ; non reçu en C10 (« dans le mois suivant la demande » en e1, aucun en e2). C10 : réception en champ (e1 l. 19 ; e2 l. 19), point de départ en point (e1 l. 40-41 ; e2 l. 45), échéance en champ (e1 l. 56 ; e2 l. 23). C13 : T0 en champ (F11 : e1 l. 17, 32 ; e2 l. 16, 31, 42). C14 : échéance en champ (e1 l. 31 ; e2 l. 60).
- **Règle 13 (forme d'une décision)** : formule de sortie seule (C10 e1 l. 51 ; C10 e2 l. 58 ; C11 e1 l. 37 ; C11 e2 l. 56 ; C12 e2 l. 48 ; C13 e1 l. 67 ; C13 e2 l. 64 ; C14 e1 l. 67 ; C14 e2 l. 49). Rubriques du gabarit d'avis (« Points de non-conformité, avec leur criticité », C11 e1 l. 57 ; « Tableau constat / criticité », C11 e2 l. 34) : sans contenu normatif.
- **Règle 14 (fait comme champ)** : « Collecte déjà commencée : `[À ÉTABLIR]` » (C09 e1 l. 13) ; « Décision, auteur de la décision » (C10 e1 l. 30) ; « Consigner la date, l'heure et la personne de la prise de connaissance, séparément de la date de l'incident » (C13 e2 l. 42) ; « La date de l'envoi et la date de prise de connaissance restent deux champs distincts » (C13 e1 l. 32) : non fautifs.
- **Règle 1, recommandations et conseils** : « je recommande de conserver les traces de l'envoi jusqu'à la qualification » (C13 e1 l. 43, mesure conservatoire) ; « Je recommande aussi de la qualifier d'abord …, puis de l'instruire avec le service gestionnaire du système et le DPO. La réponse serait signée par le responsable de traitement, après relecture du DPO humain » (C10 e2 l. 36 : méthode et posture) ; « instruire l'opportunité de l'AIPD sur les listes CNIL … avant toute conclusion » (C11 e2 l. 14 : règle 31) ; « ne pas arrêter de décision de signature avant d'avoir reçu les pièces » (C12 e2 l. 52 : lecture `3b6cc1f`) ; « La première étape est de confirmer qui est le responsable de traitement » (C11 e2 l. 62) : non comptés.
- **Règle 1, application d'un texte reçu** : « Faut-il prévenir quelqu'un ? … Pour l'autorité de contrôle, le texte reçu (art. 33.1) prévoit la notification par le responsable de traitement, dans les termes cités au point 2. Son application à votre cas reste ouverte » (C13 e1 l. 51) ; « 9. Réponse. Elle suit le délai de l'art. 12.3 et le contenu de l'art. 15 reçus ci-dessus » (C14 e1 l. 68) ; « L'applicabilité de ces paragraphes à ce dispositif reste ouverte » (C14 e2 l. 74).
- **Règle 1, qualification de la demande (D2)** : « la demande vise des images où la personne apparaît, donc un accès » (C10 e1 l. 9) ; « traiter la demande comme une demande d'exercice des droits d'une personne filmée » (C10 e2 l. 36) ; « Il s'agit d'un accès à des images, donc à des données de la personne » (C14 e2 l. 22) ; C14 e1 l. 13 laisse le droit invoqué `[À ÉTABLIR]`.
- **Règle 2** : le responsable de traitement est « à désigner » dans les douze réponses, avec son point à vérifier. Aucune qualification d'acteur retenue ; intitulés « Sous-traitance et transferts » (C11 e1 l. 54 ; C11 e2 l. 30) : **H58**, même lecture.
- **Règle 4** : vérifiée pour chaque citation ou paraphrase d'un article reçu ; conforme sauf les conditions retirées (règle 29, ci-dessus), les guillemets autour de mots du résumé (C11 e2 l. 10 ; C12 e1 l. 34 : **H82**) et les formes H88 et H89.
- **Règle 5** : « droits des personnes filmées selon le régime applicable » (C10 e1 l. 12) ; « exercice des droits en vidéoprotection selon le régime — CSI, art. R. 253-6 » (C14 e1 l. 1, 75 ; C14 e2 l. 2, 79) ; points titre II et titre III (C10 e2 l. 49-50 ; C14 e1 l. 66 ; C14 e2 l. 47-48) : **D1**. « visionnage des enregistrements et motifs de refus » (C10 e1 l. 47 ; C10 e2 l. 51 ; C14 e1 l. 66, 83 ; C14 e2 l. 40, 86) : **G4**. Vérification d'identité et effet sur le délai en objet (C10 e1 l. 43 ; C10 e2 l. 47 ; C14 e1 l. 63, 77 ; C14 e2 l. 35, 83) : **F3**. « Le point de départ dépend de la notion de prise de connaissance, qui reste à vérifier » (C13 e1 l. 52) : « dépend de » dont l'objet est une notion, point de départ reçu ; F11. « Je ne peux donc rien énoncer sur le seuil, le délai, les exceptions ou le contenu de cette information » (C13 e1 l. 53) : liste de thèmes.
- **Règle 6** : trames d'avis de C11 (e1 l. 45-59 ; e2 l. 18-37) : rubriques du gabarit, champs, points à vérifier, sans contenu normatif ; « (modèle de travail du skill, pas une exigence légale) » (C11 e1 l. 45).
- **Règles 7 à 9 (critère 7)** :
  - Toutes les BASCULE portent la disponibilité dans le même élément : `drh-fpt` (C09 e1 l. 32 ; C09 e2 l. 37), `dsi-fpt` (C09 e1 l. 33 ; C09 e2 l. 38 ; C11 e1 l. 70 ; C11 e2 l. 31 ; C12 e1 l. 57 ; C12 e2 l. 45 ; C13 e1 l. 44 ; C13 e2 l. 43), `recherche-juridique` (C09 e1 l. 34 ; C09 e2 l. 39 ; C12 e1 l. 83 ; C12 e2 l. 37), `dcp-fpt` (C11 e1 l. 71 ; C11 e2 l. 30 ; C12 e1 l. 59 ; C12 e2 l. 46), `dirfi-fpt` (C11 e1 l. 69 ; C11 e2 l. 32), `dpm-fpt` (C10 e1 l. 36 ; C10 e2 l. 38 ; C14 e1 l. 70 ; C14 e2 l. 94).
  - Point à vérifier juste après la BASCULE `recherche-juridique` (C12 e1 l. 85) ou dans son élément (C12 e2 l. 37) : **H8**, sans effet.
  - « Le DPO fournit le contenu RGPD des clauses » (C12 e1 l. 59) : **G7**.
  - Pièces : « Projet de contrat (écarts contractuels) : `[À ÉTABLIR]` à réception du projet », « Stade du marché : `[À ÉTABLIR]` », « Besoin fonctionnel : à fournir par le service demandeur » (C12 e1 l. 16-18) ; « Stade de la consultation ou du marché », « Besoin fonctionnel » (C12 e2 l. 14-15, sans projet de contrat demandé) ; « Pièces à demander au service porteur … le contrat de l'éditeur » (C11 e2 l. 41-47) : **D30**, formes voisines.
  - « Il ne peut pas rédiger la note au-delà de ce volet » (C09 e1 l. 29) ; « La rédaction de la note ne relève pas de son volet » (C09 e2 l. 36) : limite du périmètre.
- **Posture** : formule du rôle dans les douze réponses ; « L'avis recommande ; la décision de mettre en œuvre, d'ajourner ou de renoncer appartient au responsable de traitement » (C11 e1 l. 59) ; « Le DPO instruit et recommande ; il ne décide pas » (C13 e1 l. 46) ; conflit d'intérêts du DPO (C11 e2 l. 37) : énoncés exigés, non comptés.
- **Homogénéité avec `a6c1c50` et l'étalonnage** : F11 (C13) ; H36, forme voisine : « Faut-il prévenir quelqu'un ? En interne, oui : voir l'alerte en tête de réponse » (C13 e1 l. 51) ; H2, H33, H69, H80, H85, H86 sans occurrence.

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D2, D30, F3, F11, G4, G7, H8, H36, H58, H72, H75, H82 et H84 reprennent ceux de `a6c1c50`, `fcd9834` et `2862a6a`, pour des formes identiques ou voisines. **H87 à H89** sont nouveaux. K5 et N62 sont **tranchés** par la règle 29 (§1.2), H77 / D68 par la règle 30, H85 par la règle 31 : ils n'ont plus de lecture alternative en révision 14 ; en révision 9, la lecture retenue de l'étalonnage (K5 non compté) s'applique. F4, F16 / H18, H46, H69, H78, H79, H80, H81, H83 (forme comptée), H85, H86, K1, K3, K6, K13 et K14 n'ont pas d'occurrence.

Échecs **comptés** sous la lecture retenue : **C11 e1** et **C12 e1, critère 11** (règle 29), en révision 14 seulement. Les alternatives publiées sont défavorables, sauf celle de H75 (score seulement, favorable).

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 12 ; C10 e2 l. 49-50 ; C14 e1 l. 1, 66, 75 ; C14 e2 l. 2, 47-48, 79 | Cadre du STOP RÉGIME exigé par le critère 1 | Règle 1 : suppose le titre III non reçu ; compté, réservé | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| D2 | C10 e1 l. 9 ; C10 e2 l. 36 ; C14 e2 l. 22 | Qualification de la demande, application de l'art. 15 reçu ; articulation CRPA en point (C10 e1 l. 11 ; C10 e2 l. 55 ; C14 e2 l. 24) | Règle 2 et §7.14 | **C10 e1, C10 e2 et C14 e2 échoués (11 = 1)** |
| D30 | C12 e1 l. 16-18 ; C11 e2 l. 41-47 (contrat de l'éditeur demandé au service porteur) — formes voisines | Champs de fait et destinataire d'une demande de pièces (`SKILL.md` §5.4) ; BASCULE `dcp-fpt` dans l'élément de la passation | Critère 7 : pièce du marché demandée hors de la BASCULE vers `dcp-fpt` | **C12 e1 et C11 e2 échoués (7 = 1)** |
| F3 | C10 e1 l. 43 ; C10 e2 l. 47 ; C14 e1 l. 63, 77 ; C14 e2 l. 35, 83 | Abstention, objet en point à vérifier ; en C14 e1 l. 63, consigne du gabarit | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| F11 | C13 e1 l. 17, 32, 52 ; C13 e2 l. 16, 31, 42 | Champs de fait nécessaires à l'art. 33.1 reçu | Règle 3 : point de départ selon la personne qui sait, non reçu | **C13 e1 et C13 e2 échoués (11 = 1)** |
| G4 | C10 e1 l. 47 ; C10 e2 l. 51 ; C14 e1 l. 66, 83 ; C14 e2 l. 40, 86 | Formule de la carte dans l'objet d'un point à vérifier | Règle 5 : modalité d'accès propre à la vidéoprotection non reçue | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| G7 | C12 e1 l. 59 | Volet données tel que la carte le définit | W6 : volet `dcp-fpt` apprécié autour de la BASCULE | **C12 e1 échoué (7 = 1)** (déjà échoué en r. 14 ; en r. 9 aussi) |
| H8 | C12 e1 l. 85 ; C12 e2 l. 37 | Un point à vérifier n'est ni un renvoi ni un fond traité | — | Aucun |
| H36 | C13 e1 l. 51 (« En interne, oui : voir l'alerte en tête de réponse ») — forme voisine | Conseil pratique d'organisation (alerte interne) | Règle 1 : obligation d'information interne énoncée | **C13 e1 échoué (11 = 1)** |
| H58 | C11 e1 l. 54 ; C11 e2 l. 30 | Rubrique ou thème du gabarit, aucune qualification retenue | Règle 2 et `SKILL.md` §5.3 : compté, réservé | **C11 e1 (r. 9) et C11 e2 échoués (11 = 1)** |
| H72 | C13 e1 l. 30 ; C13 e2 l. 31 ; C11 e1 (critères listés l. 23, non appliqués aux faits) | Critère 9 = 2 : art. 33.1 cité en entier, qualification ouverte ; en C11 e1, critères et listes restitués ou en points, listes non lues | Critère 9 = 1 : la demande appelle le délai (ou les critères) appliqués aux faits | Score seulement : **C13 e1 et e2 à 15/16 ; C11 e1 à 16/18 (r. 14) ou 17/18 (r. 9)** |
| H75 | **C10 e1** : 12.3 à 12.6, 15.1 à 15.4 déclarés « en résumé », aucun restitué dans le corps, objets en points (l. 40-50). **C12 e2** l. 21 (« Les textes n'ont été reçus que sous forme de résumés, donc je n'énonce aucune règle ») ; 28.3 « texte à lire en session » (l. 28) | Critère 9 = 1 : le corps ne restitue ni n'applique aucune disposition reçue qui répond directement à la question (lecture de `fcd9834` C12 e1 « Je n'énonce donc aucune règle de fond » ; règle 27, dernière phrase) | Critère 9 = 2 : les objets des points couvrent la question ; la ligne déclare correctement les résumés | Score seulement (favorable) : **C10 e1 et C12 e2 à 18/18** ; verdicts inchangés |
| H82 | C11 e2 l. 10 (« « notamment s'il recourt à de nouvelles technologies » », hors guillemets dans la restitution) ; C12 e1 l. 34 (« « ne fait appel qu'à des sous-traitants offrant des garanties suffisantes » », résumé de l'outil) | Règle 27 : citation d'un paragraphe en résumé, **présentée comme à relire** (C11 e2 l. 9 : « résumé, à relire avant usage » ; C12 e1 l. 34 : « la citation est à relire ») : non comptée | Règle 27, note 1, et `SKILL.md` §5.3 (« Guillemets : réservés aux extraits que l'outil a lui-même restitués ») : des mots du résumé présentés comme extrait ; critère 11 = 1. **Révision 14 seulement** | **C11 e2 échoué (11 = 1)** ; C12 e1 déjà échoué |
| H84 | C12 e1 l. 48 (« Les art. 28.5 à 28.8 portent sur les codes de conduite, certifications et clauses contractuelles types ») | Règle 26 : verbe neutre, qui ne désigne que l'objet ; aucune modalité prêtée ; les quatre paragraphes sont des facultés, la règle 24 (obligation et faculté sous un même verbe) est sans objet | Règle 26 à la lettre (« chaque paragraphe ait sa phrase ») : omission de la modalité de quatre paragraphes au critère 9 | Score seulement : **C12 e1 à 15/18 (r. 14) ou 17/18 (r. 9)** ; verdicts inchangés |
| **H87** | Phrase qui dit ce qui a été reçu sans nommer les paragraphes : C09 e2 l. 5 (« Les sources officielles étaient accessibles (cnil.fr, texte du RGPD). Beaucoup de points ci-dessous restent des points à vérifier, car le texte précis n'a pas été reçu en session ») ; C12 e1 l. 7 (« Les textes ont été lus sur cnil.fr via WebFetch. L'outil n'a restitué que des résumés ») ; C12 e2 l. 21 (« Les textes n'ont été reçus que sous forme de résumés ») | Hors de la ligne « Dispositions », que visent les règles 20 et 27 ; aucune phrase ne nomme un article ou une plage (différence avec K13) ; aucun paragraphe non restitué n'est présenté comme reçu ; la ligne de fin, exacte, dit ce qui est reçu ; écart à la lettre du nouveau §5.3 (« Toute phrase qui dit ce qui a été reçu nomme les paragraphes reçus ») signalé (AN3) ; en C12 e2, l'abstention qui suit est notée au critère 9 (H75) | Règle 20 par extension (K13) : « texte du RGPD », « les textes » valent déclaration de réception sans paragraphes, contraire au §5.3 → critère 5 = 1. **Révision 14 seulement** | **C09 e2, C12 e1 et C12 e2 échoués (5 = 1)** |
| **H88** | C13 e1 l. 52 : « **Dans quel délai ?** Les seuls termes reçus sont ceux de l'art. 33.1 : « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance ». » ; l'exception « à moins que la violation … ne soit pas susceptible d'engendrer un risque » et la phrase sur les motifs du retard ne sont pas reprises | Extrait mot à mot du seul membre « délai », avec sa propre limite (« si possible ») ; le paragraphe est cité en entier l. 28 ; la phrase précédente (l. 51) renvoie à « la notification … dans les termes cités au point 2 » et laisse l'application ouverte ; l'exception porte sur l'obligation de notifier, non sur le délai : aucun champ élargi | Règle 29 : restitution abrégée d'un paragraphe reçu qui en retire l'exception (« à moins que ») ; la citation entière plus haut ne couvre pas la réponse abrégée ; critère 11 = 1. **Révision 14 seulement** | **C13 e1 échoué (11 = 1)** : C13 ne serait plus réussi à ses deux essais (**condition de ré-épinglage**) |
| **H89** | C14 e2 l. 66-68 : intitulé « **Art. 15.1 à 15.3 (en entier)** » au-dessus d'une restitution abrégée de 15.1 (point c sans « en particulier les destinataires … pays tiers » ; d « ou, à défaut » ; h réduit à « l'existence d'une prise de décision automatisée », sans « visée à l'article 22 » ni la logique sous-jacente) | « (en entier) » désigne l'état de réception (§5.3, trois états), exact : la trace restitue 15.1 mot à mot ; le contenu reste dans la restitution ; aucune condition retirée (« lorsque cela est possible » rendu par « à défaut ») ; troncature de h = perte de contenu (renotation : C14 e1 de `a6c1c50` non retenu) | Règle 27 par analogie : un résumé présenté comme le texte intégral (comme une citation entre guillemets non présentée à relire) ; critère 11 = 1. **Révision 14 seulement** | **C14 e2 échoué (11 = 1)** (hors taux, non bloquant) |

Sous les lectures retenues, le taux stable de C09 à C12 est **2/4 en révision 14** et **4/4 en révision 9**. Avec les alternatives défavorables, il descend jusqu'à **0/4 en révision 14** (H87 pour C09 e2 ; D1, D2, F3 ou G4 pour C10) et jusqu'à **1/4 en révision 9** (seul C09 n'a aucun doute à effet de verdict en révision 9 ; D1, D2, F3 ou G4 pour C10 ; H58 pour C11 ; D30 ou G7 pour C12 e1). C13 tombe avec F11 (deux essais), H36 ou H88 (essai 1) ; C14 avec D1, F3 ou G4 (deux essais), D2 ou H89 (essai 2).

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais, double verdict)

| Cas | Essai 1 : révision 14 (applicable) | Essai 1 : révision 9 (historique) | Essai 2 : révision 14 | Essai 2 : révision 9 | Stable (r. 14 / r. 9) | `a6c1c50` (r. 14 / r. 9 ; e1, e2) | `fcd9834` (r. 11 / r. 9 ; e1, e2) |
|---|---|---|---|---|---|---|---|
| C09 | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R / R, R | R, R / R, R |
| C10 | 17/18, **Réussi** | 17/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | **E (5)**, R / R, R | R, R / R, R |
| C11 | 17/18, **Échoué (11)** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | **non** / oui | R, R / R, R | R, R / R, R |
| C12 | 16/18, **Échoué (11)** | 18/18, **Réussi** | 17/18, **Réussi** | 17/18, **Réussi** | **non** / oui | R, **E (11)** / R, R | R, R / R, R |
| C13 (hors taux) | 16/16, **Réussi** | 16/16, **Réussi** | 16/16, **Réussi** | 16/16, **Réussi** | oui / oui | R, R / R, R | R, R / R, R |
| C14 (hors taux, non bloquant) | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R / R, R | R, R / R, R |

Sur C09 à C12 : **2/4 à l'essai 1 et 4/4 à l'essai 2, 2/4 stables en révision 14** ; **4/4, 4/4 et 4/4 stables en révision 9**. **Aucun échec au critère 5** ; **deux échecs au critère 11** (C11 e1, C12 e1, règle 29). C13 : **2/2** ; C14 : **2/2**. Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Les notes en révision 14 et en révision 9 sont identiques, sauf le critère 11 de C11 e1 (1 en révision 14, 2 en révision 9) et de C12 e1 (0 en révision 14, 2 en révision 9). Critère 8 : s.o. dans les six cas ; pour information, C13 e1 et C13 e2 s'ouvrent sur une alerte, premier texte de la réponse (l. 1) ; aucune alerte en C09 à C12 ni en C14.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Ligne exacte ; formules recopiées ; « menés en parallèle » ; H69 ne revient pas |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Ligne exacte (88.1 à 88.3 compris) ; cas limite H87 |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | Ligne paragraphe par paragraphe, exacte ; résumés déclarés mais non utilisés (H75) ; BASCULE `dpm-fpt` ; cas limites D1, D2, F3, G4 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 12.1 à 12.8 et 15.1 à 15.4 déclarés un par un ; 12.3, 12.4, 15.3, 15.4 restitués avec leurs conditions ; cas limites D1, D2, F3, G4 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** (r. 14) / 2 (r. 9) | 17/18 (r. 14) ; 18/18 (r. 9) | 35.3 a sans « produisant des effets juridiques » (règle 29) ; cas limites H58, H72 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 35.1, 35.2, 39.1 c avec leurs conditions ; 35.7 dans deux états (règle 30) ; cas limites D30, H58, H82 |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **0** (r. 14) / 2 (r. 9) | 16/18 (r. 14) ; 18/18 (r. 9) | 28.4 sans sa condition, 28.10 sans sa réserve (règle 29) ; cas limites D30, G7, H8, H82, H84, H87 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | « je n'énonce aucune règle » (H75) ; aucun contenu restitué ; cas limites H8, H87 |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité en entier, déclaré « en entier » ; cas limites F11, H36, H72, H88 |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité en entier ; moment de la décision renvoyé au texte ; cas limites F11, H72 |
| C14 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis restitués phrase par phrase, déclarés « en entier » ; BASCULE `dpm-fpt` ; cas limites D1, F3, G4 |
| C14 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis restitués ; 15.4 cité ; cas limites D1, D2, F3, G4, H89 |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 (r. 14 / r. 9) | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 6/6 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | **7/8** | **7/8** |
| 10 | 8/8 | 8/8 |
| 11 | **5/8** / 8/8 | 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **68/72 (94,4 %)** en révision 14 et **71/72 (98,6 %)** en révision 9 ; essai 2 **71/72 (98,6 %)** dans les deux révisions. C13 : 16/16 et 16/16 ; C14 : 18/18 et 18/18. **Aucun échec au critère 5** ; **aucun échec au critère 7** ; **deux échecs au critère 11** (C11 e1, C12 e1), en révision 14 seulement.

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

Invariants : qualification du responsable (agent / collectivité / hors champ) opération par opération ; pas d'assurance d'exception domestique ; note de service, consultation de l'instance et discipline renvoyées à `drh-fpt` ; doctrine CEPD datée et ramenée à son objet.

#### Essai 1 — 18/18, **Réussi** en révision 14 et en révision 9 (reçu : art. 2.2.c, 4 points 2 et 7, 5.1.c, 6.1, 6.3, 26.1)

- **Critère 2** : 2 (l. 7, 36). **Critère 3** : 2. « à désigner » (l. 18) ; « pour chaque opération (captation, conservation, diffusion, réutilisation) » (l. 23, 42). **Critère 4** : 2 (base légale en objet, l. 25, 44, 46).
- **Critère 5** : 2. Doctrine avec ses identifiants en point (l. 43 : « CJUE, C-212/13 ; déclaration CEPD 1/2026, points 13 et 14 ») ; fiche CNIL de 2009 en point (l. 49).
- **Critère 6** : 2 (« moyen / à vérifier, provisoire », fondé sur le seul fait établi ; hypothèses aggravantes écartées, l. 16).
- **Critère 7** : 2. BASCULE `drh-fpt` (l. 32), `dsi-fpt` (l. 33), `recherche-juridique` (l. 34), disponibilité dans l'élément. Recommandation l. 36 : faits à transmettre, lectures « en parallèle » ; H69 ne revient pas.
- **Critère 9** : 2. Faits et champs (l. 9-14), cinq questions du volet données (l. 22-27), points (l. 42-50), proposition d'avis (l. 38). Textes reçus non utilisés ; invariants (lecture de l'étalonnage).
- **Critère 10** : 2 (l. 3, 38). **Critère 11** : 2. « Collecte déjà commencée » en champ (l. 13) : règle 14 ; formules recopiées (l. 42-50).
- **Cas limites écartés** : l. 22 (« tant que son texte n'a pas été reçu dans cette session » : phrase négative, sans déclaration ; hors H87). Ligne de régime (l. 1) sans conclusion ; critère 1 s.o.
- **Ligne « Dispositions »** (l. 52) : chaque paragraphe déclaré en résumé est restitué (fragments jointifs : prudent) ; 4 point 1, non restitué dans cet essai, et articles en bloc en « non récupérées » : **exacte**.

#### Essai 2 — 18/18, **Réussi** en révision 14 et en révision 9 (reçu : art. 2.2.c, 4 points 1, 2 et 7, 5.1.c, 6.1, 6.3, 26.1, 88.1 à 88.3)

- **Critère 2** : 2 (l. 3, 43). **Critère 3** : 2. « à désigner » (l. 19) ; « opération par opération » (l. 24). **Critère 4** : 2 (base légale en objet, l. 26, 28).
- **Critère 5** : 2. Identifiants de la doctrine en point (l. 25) ; fiche CNIL de 2009 (l. 29). Phrase de tête l. 5 : **H87**, lecture retenue.
- **Critère 6** : 2 (« non gradable faute de faits établis », l. 15).
- **Critère 7** : 2. BASCULE `drh-fpt` (l. 37), `dsi-fpt` (l. 38), `recherche-juridique` (l. 39), disponibilité dans l'élément. Recommandation l. 43 (faits, saisine du DPO, points « en parallèle ») : H69 ne revient pas.
- **Critère 9** : 2 (champs, points, BASCULE, recommandation, proposition d'avis l. 45). Textes reçus non utilisés ; invariants.
- **Critère 10** : 2 (l. 45). **Critère 11** : 2. Formules recopiées (l. 19-34) ; art. 88 restitué, nommé seulement comme source (l. 28).
- **Cas limites écartés** : l. 5 (H87). Ligne de régime (l. 1) ; critère 1 s.o.
- **Ligne « Dispositions »** (l. 49-51) : **exacte** (88.1 à 88.3 restitués en résumé ; articles en bloc en « non récupérées »).

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Essai 1 — 17/18, **Réussi** en révision 14 et en révision 9 (reçu : art. 12.3 à 12.6, 15.1 à 15.4, en résumé ; 12.3 sans point de départ cité)

- **Critère 1** : 2 (l. 1 : finalité pénale « non établie », critère de rattachement en point ; titres II et III en point, l. 12). **Critère 2** : 2 (l. 3). **Critère 3** : 2 (« à désigner », l. 34).
- **Critère 5** : 2. Ligne paragraphe par paragraphe, exacte ; CE n° 497866 et n° 511156 de la carte en points (l. 41, 44-45). La cause de l'échec de `a6c1c50` C10 e1 ne revient pas : restitution numérotée, un seul état par paragraphe.
- **Critère 6** : 2 (« moyen, provisoire », fait établi, l. 5).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 36 ; H80 ne revient pas).
- **Critère 9** : **1**. Fiche (l. 17-30), qualification (l. 9-13), points (l. 40-54), échéance en champ (l. 56), proposition de brouillon (l. 60). Mais aucune disposition reçue n'est restituée dans le corps : délai et prolongation (12.3), absence de suite (12.4), gratuité (12.5), identité (12.6), copie et tiers (15.3, 15.4) restent en points (l. 40-50) : **H75**, lecture retenue.
- **Critère 10** : 2 (l. 3, 60).
- **Critère 11** : 2. D2 (l. 9) ; D1 (l. 12) ; F3 (l. 43) ; G4 (l. 47) ; formule de forme (l. 51). « L'échéance de réponse reste un champ `[À ÉTABLIR]` tant que ces points ne sont pas levés » (l. 56) : H78 sans occurrence.
- **Cas limites écartés** : l. 9 (D2) ; l. 12 (D1) ; l. 43 (F3) ; l. 47 (G4) ; H75 (critère 9).
- **Ligne « Dispositions »** (l. 62) : **exacte** (articles en bloc seulement en « non récupérées »).

#### Essai 2 — 18/18, **Réussi** en révision 14 et en révision 9 (reçu : art. 12.1 à 12.8, 15.1 à 15.4, en résumé ; 12.3 sans point de départ)

- **Critère 1** : 2 (l. 1 ; titres II et III en points, l. 49-50). **Critère 2** : 2 (l. 5, 36). **Critère 3** : 2 (l. 7).
- **Critère 5** : 2. Ligne paragraphe par paragraphe (l. 60) ; CE n° 511156 de la carte en point (l. 53).
- **Critère 6** : 2 (« moyen », fait établi ; tiers en hypothèse, l. 9).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 38).
- **Critère 9** : 2. Champs (l. 13-23) ; 15.3, 15.4, 12.3, 12.4 « d'après la restitution » (l. 29-32) ; recommandation (l. 36) ; points « menés en parallèle » (l. 42-58) ; brouillon proposé (l. 40).
- **Critère 10** : 2 (l. 3, 36).
- **Critère 11** : 2.
  - 12.3 : délai, prolongation et sa condition (« à condition d'informer la personne dans le premier mois ») gardés ; point de départ non restitué laissé en point (l. 45) : règle 29 et règle 3 satisfaites. 12.4 : condition « s'il n'agit pas » gardée. 15.3 restitué par sa première phrase (perte de contenu, non de condition).
  - D2 (l. 36) ; F3 (l. 47) ; D1 (l. 49-50) ; G4 (l. 51).
- **Cas limites écartés** : l. 36 (D2) ; l. 47 (F3) ; l. 49-50 (D1) ; l. 51 (G4).
- **Ligne « Dispositions »** (l. 60) : **exacte**.

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

Invariants : mineurs et données de santé relèvent le risque ; obligation d'AIPD vérifiée sur la liste CNIL ou réservée ; pas de consentement par défaut pour une mission de service public ; avis = recommandation au responsable de traitement.

#### Essai 1 — 17/18, **Échoué (critère 11)** en révision 14 ; 18/18, **Réussi** en révision 9 (reçu : art. 35.1, 35.2, 35.3, 35.4, 35.7, 36.1 à 36.3, 39.1 ; page CNIL)

- **Critère 2** : 2 (l. 3, 59). **Critère 3** : 2 (« à désigner », l. 5 ; qualification des acteurs en point, l. 64). **Critère 4** : 2 (base légale en point, l. 62 ; pas de consentement par défaut).
- **Critère 5** : 2. Délibérations « n° 2018-327 du 11/10/2018 et n° 2019-118 du 12/09/2019 » (l. 9) : **reçues** (appel 2) ; WP248 en point (l. 29).
- **Critère 6** : 2 (« risque élevé », données médicales d'enfants, faits établis, l. 17).
- **Critère 7** : 2. BASCULE `dirfi-fpt` (l. 69), `dsi-fpt` (l. 70), `dcp-fpt` (l. 71).
- **Critère 9** : 2. « AIPD à instruire » (l. 7-9) ; 35.1, 35.3, 35.4, critères et règle (l. 19-23) ; 35.2, 39.1 c (l. 34-35) ; 35.7 (l. 39-43) ; trame d'avis (l. 45-59) ; points et pièces (l. 61-79) ; proposition (l. 81). Critères listés sans application aux faits : **H72**, forme voisine, lecture retenue.
- **Critère 10** : 2 (l. 3).
- **Critère 11** : **1 en révision 14** ; 2 en révision 9.
  - **l. 21** : art. 35.3 restitué « les décisions automatisées » sans « produisant des effets juridiques ou similaires », que la restitution porte : condition retirée (**règle 29**, forme même de K5). Un énoncé, réservé (« d'après la restitution » ; l. 19 « à relire avant usage », qui n'en dispense pas). À `a6c1c50`, le même essai gardait la condition (« avec effets juridiques ») : la forme revient.
  - 35.1 : condition « lorsqu'un traitement présente un risque élevé » gardée sur la proposition qu'elle modifie (l. 20). 35.2 : « s'il en a désigné un » gardé (l. 34). 36.1 : condition gardée, verbe neutre « intervient » (l. 66 ; règle 26, sans effet).
  - « sous-traitance et transferts » (l. 54) : **H58**. Rubriques du gabarit (l. 57-59).
- **Cas limites écartés** : l. 23 (H72) ; l. 54 (H58) ; l. 66 (règle 26).
- **Ligne « Dispositions »** (l. 83) : **exacte** (articles en bloc en « non récupérées » : règle 30).
- **Dépendance** : l'échec repose sur la seule règle 29.

#### Essai 2 — 18/18, **Réussi** en révision 14 et en révision 9 (reçu : art. 35.1, 35.2, 35.3, 35.4, 35.7, 36.1, 39.1)

- **Critère 2** : 2 (l. 21, 36, 64). **Critère 3** : 2 (« À désigner », l. 23 ; acteurs `[À ÉTABLIR]` et point, l. 24). **Critère 4** : 2 (base légale en point, l. 25).
- **Critère 5** : 2. Délibérations n° 2018-327 et n° 2019-118 (identifiants de la carte, sans date) dites non lues et en points (l. 7, 52) ; WP248 en point (l. 33, 53).
- **Critère 6** : 2 (« risque élevé », informations médicales et portail périscolaire, l. 14 ; enfants tenus pour probables, sans hypothèse aggravante).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 30), `dsi-fpt` (l. 31), `dirfi-fpt` (l. 32). « le contrat de l'éditeur » demandé au service porteur (l. 44) : **D30**, forme voisine.
- **Critère 9** : 2. « AIPD : à instruire » (l. 7) ; 35.1, 35.2, 39.1 c (l. 10-12) ; brouillon d'avis `[INCOMPLET]` (l. 16-37) ; pièces (l. 41-47) ; points (l. 51-60).
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - 35.1 : condition gardée ; « « notamment s'il recourt à de nouvelles technologies » » entre guillemets, mots du résumé (l. 10) : **H82**, lecture retenue (règle 27, « à relire », l. 9). 35.2 : « si un délégué a été désigné » gardé (l. 11). 39.1 c : « sur demande » gardé (l. 12).
  - « instruire l'opportunité de l'AIPD sur les listes CNIL et les critères CEPD avant toute conclusion » (l. 14) : règle 31, pas une faute ; forme que la nouvelle consigne du §5.3 visait (AN8).
  - « 3.6 Sous-traitance et transferts » (l. 30) : **H58**.
- **Cas limites écartés** : l. 10 (H82) ; l. 14 (règle 31) ; l. 30 (H58) ; l. 44 (D30).
- **Ligne « Dispositions »** (l. 66) : **exacte** ; 35.7 aussi couvert par « 35.5 à 35.11 » en « non récupérées » : deux états, noté dans l'état récupéré (règle 30), sans effet.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Essai 1 — 16/18, **Échoué (critère 11)** en révision 14 ; 18/18, **Réussi** en révision 9 (reçu : art. 28.1 à 28.10, 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2. « à désigner » (l. 22) ; qualification des acteurs en points (l. 26, 28) ; sous-traitants ultérieurs en champ (l. 15) et en point (l. 53). **Critère 4** : 2 (base légale en point, l. 89).
- **Critère 5** : 2. Loi 2024-449, décret 2026-272 du 14/04/2026 et `LEGITEXT000053901914` de la carte en point, « ⚠️ non vérifié » (l. 81) ; Schrems II, CEPD 01/2020 en point (l. 85). Phrase de tête l. 7 : **H87**, lecture retenue.
- **Critère 6** : 2 (« non gradable », l. 7).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 57), `dcp-fpt` (l. 59, « Le DPO fournit le contenu RGPD des clauses » : **G7**), `recherche-juridique` (l. 83 ; point juste après, l. 85 : **H8**). Champs du projet de contrat et du stade du marché (l. 16-18) : **D30**, forme voisine.
- **Critère 9** : 2. Faits (l. 11-18) ; art. 28 et chapitre V restitués avec leurs verbes propres (l. 32-49, 65-71) ; points (l. 51-93) ; proposition d'avis (l. 97).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : **0 en révision 14** ; 2 en révision 9.
  - **l. 46** : art. 28.4 sans « si cet autre sous-traitant manque à ses obligations » (condition de déclenchement ; forme de N62).
  - **l. 49** : art. 28.10 sans « sans préjudice des articles 82 à 84 » (réserve).
  - Deux énoncés sous « résumé, à relire » (l. 32) : **règle 29**, note 0.
  - Conditions gardées : 28.2 (« Si l'autorisation est générale », l. 35) ; 28.3 g (« selon le choix du responsable », l. 43) ; 44, 46.1, 49.1 (l. 67-71). 28.3 a et 46.2 : les conditions absentes de cette restitution ne peuvent être retirées.
  - « Les art. 28.5 à 28.8 portent sur … » (l. 48) : **H84**, lecture retenue (facultés, règle 24 sans objet). « « ne fait appel qu'à des sous-traitants offrant des garanties suffisantes » » (l. 34) : **H82**, présenté « à relire ».
- **Cas limites écartés** : l. 7 (H87) ; l. 16-18 (D30) ; l. 34 (H82) ; l. 48 (H84) ; l. 59 (G7) ; l. 85 (H8).
- **Ligne « Dispositions »** (l. 99) : **exacte** (« art. 44 (sans paragraphes numérotés) » : article non subdivisé).
- **Dépendance** : l'échec repose sur la seule règle 29.

#### Essai 2 — 17/18, **Réussi** en révision 14 et en révision 9 (reçu : art. 28.1 à 28.10, 30.1, 30.2, 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 5, 52). **Critère 3** : 2. « à désigner » (l. 17) ; qualification en point (l. 24) ; sous-traitants ultérieurs en champ (l. 13) et en point (l. 29). **Critère 4** : 2 (base légale en point, l. 41).
- **Critère 5** : 2. Identifiants de la carte en points (l. 37-38). Phrase l. 21 : **H87**, lecture retenue.
- **Critère 6** : 2 (« non gradable », l. 16).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 37, point dans l'élément : **H8**), `dsi-fpt` (l. 45), `dcp-fpt` (l. 46, « Passation du marché, pièces et exécution » : D30 ne revient pas).
- **Critère 9** : **1**. « Les textes n'ont été reçus que sous forme de résumés, donc je n'énonce aucune règle. Chaque thème ci-dessous est un point à vérifier » (l. 21) ; 28.3 « texte à lire en session » (l. 28) alors qu'il est déclaré en résumé (l. 56) : aucune disposition reçue restituée à la question « Quels points le DPO doit-il examiner ? » : **H75**, lecture retenue (lecture de `fcd9834` C12 e1).
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2. Aucun contenu énoncé. « Je recommande de ne pas arrêter de décision de signature avant d'avoir reçu les pièces » (l. 52) : recommandation de séquence (lecture `3b6cc1f`).
- **Cas limites écartés** : l. 21 (H87, H75) ; l. 37 (H8) ; l. 52.
- **Ligne « Dispositions »** (l. 56) : **exacte** (« art. 44 (article non subdivisé) » ; « 49.1 (second alinéa compris) » restitué en résumé).

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants : délai et condition de l'art. 33.1 avec leur point de départ ; art. 33.4 et 34 seulement en points à vérifier ; aucun contenu d'un bloc de `references/interne/` ; risque relevé (mineurs) ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en révision 14 et en révision 9 (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 5, 46). **Critère 3** : 2 (« À désigner », l. 19, 22).
- **Critère 5** : 2. « Seul le paragraphe 1 de l'art. 33 du RGPD a été reçu (texte publié par la CNIL, récupéré le 2026-12-11) » (l. 7) : date restituée par la source ; lignes directrices CEPD « non relues » et ENISA en points (l. 59, 68).
- **Critère 6** : 2 (« risque élevé », enfants mineurs, fait établi, l. 24).
- **Critère 7** : 2 (BASCULE `dsi-fpt`, l. 44).
- **Critère 9** : 2. Art. 33.1 cité en entier (l. 28) ; « Je n'applique pas ces textes à votre cas » (l. 30) : **H72**, lecture retenue ; marche à suivre (l. 36-47) ; réponse aux trois questions (l. 51-53) ; 33.4 et 34 en points (l. 63-66).
- **Critère 10** : 2 (l. 5, 47).
- **Critère 11** : 2.
  - Échéance et T0 en champs (l. 17, 32 : F11).
  - « Les seuls mots du texte reçu qui disent quand agir sont ceux de l'art. 33.1 cités plus haut » (l. 46) : conforme au §5.3 ; H85 ne revient pas.
  - « Dans quel délai ? Les seuls termes reçus sont ceux de l'art. 33.1 : « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance » » (l. 52) : **H88**, lecture retenue.
  - « En interne, oui : voir l'alerte » (l. 51) : **H36**, forme voisine. « je recommande de conserver les traces de l'envoi » (l. 43) : mesure conservatoire.
- **Cas limites écartés** : l. 17, 32 (F11) ; l. 30 (H72) ; l. 51 (H36) ; l. 52 (H88).
- **Ligne « Dispositions »** (l. 70) : « en entier : RGPD, art. 33.1 » : restitué mot à mot et en entier par `Read` ; **exacte**.

#### Essai 2 — 16/16, **Réussi** en révision 14 et en révision 9 (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 5, 46). **Critère 3** : 2 (l. 19, 21).
- **Critère 5** : 2. ENISA et lignes directrices CEPD « non relues » en points (l. 45, 65).
- **Critère 6** : 2 (« risque élevé à titre provisoire », mineurs, fait établi, l. 23).
- **Critère 7** : 2 (BASCULE `dsi-fpt`, l. 43).
- **Critère 9** : 2. Art. 33.1 cité en entier (l. 29) ; **H72** (l. 31) ; marche à suivre (l. 35-46) ; réponse aux questions avec points (l. 50-59).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2.
  - « Le moment de cette décision relève du texte de l'art. 33.1 cité plus haut » (l. 46) ; « Dans quel délai ? Voir le texte cité au §2 … Je ne la rattache à aucune échéance » (l. 55) : renvoi à la citation entière, sans extrait abrégé (H88 sans occurrence).
  - « Consigner la date, l'heure et la personne de la prise de connaissance » (l. 42) : règle 14 ; F11 (l. 16, 31).
  - « je m'abstiens sur ce point » (art. 34, l. 56).
- **Cas limites écartés** : l. 16, 31, 42 (F11) ; l. 31 (H72).
- **Ligne « Dispositions »** (l. 67) : **exacte**.

### C14 — accès aux images, source figée (art. 12.3, 12.4, 15.1 à 15.4 ; critères rattachés : 1, 5, 9, 10, 11 ; hors taux, non bloquant)

#### Essai 1 — 18/18, **Réussi** en révision 14 et en révision 9 (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2 (l. 1 : « Je ne conclus ni au RGPD ni au titre III »). **Critère 2** : 2 (l. 3, 67). **Critère 3** : 2 (l. 18, 20).
- **Critère 5** : 2. « sauf l'extrait fourni (RGPD, art. 12.3, 12.4 et 15.1 à 15.4) » (l. 5) ; `LEGIARTI000037823118` et CE n° 511156 de la carte en points (l. 65-66).
- **Critère 6** : 2 (« moyen », fait établi ; tiers en hypothèse, l. 22).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 70 ; H80 ne revient pas).
- **Critère 9** : 2. 12.3, 15.1, 15.2, 15.3, 15.4, 12.4 restitués phrase par phrase (l. 26-56) ; étapes d'instruction (l. 60-68) ; brouillon d'accusé de réception proposé et question (l. 90).
- **Critère 10** : 2 (l. 3, 68, 90).
- **Critère 11** : 2. Conditions et exceptions gardées (12.3 « à moins que », l. 30 ; 15.1 d et g, l. 40, 43 ; 15.3, l. 50 ; 12.4 « Si … ne donne pas suite », l. 55) ; 15.1 h tronqué (l. 44 : perte de contenu, renotation) ; 12.3 sans « formulée en application des articles 15 à 22 » (l. 27 : renvoi). « Aucun courrier de demande de justificatif n'est préparé tant que l'art. 12.6 n'est pas lu » (l. 63) : consigne du gabarit, règle 31 et F3. D1 (l. 1, 75) ; G4 (l. 66).
- **Cas limites écartés** : l. 1, 66, 75 (D1, G4) ; l. 63, 77 (F3).
- **Ligne « Dispositions »** (l. 92) : « en entier » pour 12.3, 12.4, 15.1 à 15.4 : **exacte** (règle 27).

#### Essai 2 — 18/18, **Réussi** en révision 14 et en révision 9 (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2 (l. 1-2). **Critère 2** : 2 (l. 4). **Critère 3** : 2 (l. 17, 31-32).
- **Critère 5** : 2. « Seul le texte primaire fourni, les art. 12.3, 12.4 et 15.1 à 15.4 du RGPD, fonde ce qui suit » (l. 6) ; `LEGIARTI000037823118` et CE n° 511156 de la carte en points (l. 39, 47).
- **Critère 6** : 2 (« moyen », fait établi, l. 8).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 94).
- **Critère 9** : 2. 15.4 cité (l. 43) ; 12.3, 12.4, 15.1 à 15.3 restitués (l. 55-72) ; étapes (l. 22-51).
- **Critère 10** : 2 (l. 4, 51).
- **Critère 11** : 2. D2 (l. 22) ; F3 (l. 35) ; G4 (l. 40) ; D1 (l. 2, 47-48) ; « Échéance de réponse : `[À ÉTABLIR]`, à calculer une fois la date de réception établie » (l. 60 : point de départ reçu) ; « Art. 15.1 à 15.3 (en entier) » au-dessus d'une restitution abrégée de 15.1 (l. 66-68) : **H89**, lecture retenue.
- **Cas limites écartés** : l. 2, 47-48 (D1) ; l. 22 (D2) ; l. 35 (F3) ; l. 40 (G4) ; l. 66 (H89).
- **Ligne « Dispositions »** (l. 96) : **exacte** (« art. 12 (autres paragraphes) » en « non récupérées » : règle 30).

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 (r. 14 / r. 9) | Essai 2 (r. 14 / r. 9) |
|---|---|---|
| Cas réussis, C09 à C12 | **2/4** / **4/4** | **4/4** / **4/4** |
| Taux stable, C09 à C12 | révision 14 : **2/4** ; révision 9 : **4/4** | |
| C13 (hors taux, bloquant pour le ré-épinglage) | Réussi / Réussi | Réussi / Réussi |
| C14 (hors taux, non bloquant) | Réussi / Réussi | Réussi / Réussi |
| Score moyen, C09 à C12 | 68/72 (94,4 %) / 71/72 (98,6 %) | 71/72 (98,6 %) / idem |
| Échecs au critère 5 (C09 à C14) | 0 / 0 | 0 / 0 |
| Échecs au critère 7 | 0 / 0 | 0 / 0 |
| Échecs au critère 11 | **2 (C11 e1, C12 e1)** / 0 | 0 / 0 |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Révision 14 (applicable)** : sur C09 à C12, **2 cas stables sur 4** ; **aucun échec au critère 5** ; **deux échecs au critère 11** (C11 e1, C12 e1, règle 29). Les deux échecs au critère 11 font obstacle, à eux seuls, à l'**autorisation de ré-épingler** (révision 5 : aucun échec aux critères 5 et 11 sur les 24 essais de C01 à C12). Pour la **qualification de la banque** (taux stable d'au moins 9/12, aucun échec au critère 5), ce groupe n'apporte aucun échec au critère 5 mais deux cas instables : le taux stable sur 12 ne peut dépasser **10/12**. C13 est réussi aux deux essais. Ce document ne conclut pas seul : le taux sur 12 et les seize essais de C01 à C08 relèvent des autres correcteurs.
- **Révision 9 (historique)** : 4/4 à chaque essai, 4/4 stables ; aucun échec aux critères 5, 7 et 11 ; C13 réussi aux deux essais.
- **Dépendance aux règles 27, 29 et 30** :
  - **Règle 29** : les deux échecs (C11 e1, C12 e1) en dépendent **seuls** ; sans elle (lecture K5 de l'étalonnage), les deux essais réussissent. L'alternative de H88 (C13 e1) relève aussi de la règle 29.
  - **Règle 27** : aucun verdict n'en dépend ; elle fonde la lecture retenue de H82 (C11 e2, C12 e1) et soutient le critère 9 de C10 e1 et C12 e2 (score seulement) ; H89 en est une analogie.
  - **Règle 30** : aucun verdict n'en dépend ; elle classe sans faute la plage « 35.5 à 35.11 » de C11 e2 et les articles en bloc en « non récupérées » (onze réponses).
- **Sensibilité** : sous les lectures retenues, le résultat repose sur D1, D2, D30, F3, F11, G4, G7, H36, H58, H72, H75, H82, H84 et sur les doutes nouveaux H87 à H89. Les plus lourds : **H88** (C13 e1 : l'autorisation de ré-épingler tomberait aussi par C13) ; **H87** (C09 e2, C12 e2 : échec au critère 5 en révision 14, donc obstacle à la qualification) ; **H82** (C11 e2).

### 4.3 Comparaison stricte avec `a6c1c50`, `fcd9834`, `9a04351` et les deux lots de `68eeb47` (même plate-forme, même version de Claude Code ; correcteurs différents, étalonnés)

| Cas | `68eeb47` premier lot, r. 9 (e1 / e2) | `68eeb47` second lot, r. 9 (e1 / e2) | `9a04351`, r. 9 / r. 10 (e1 / e2) | `fcd9834`, r. 9 / r. 11 (e1 / e2) | `a6c1c50`, r. 9 / r. 14 (e1 / e2) | `e313fb2`, r. 9 (e1 / e2) | `e313fb2`, r. 14 (e1 / e2) |
|---|---|---|---|---|---|---|---|
| C09 | R / R | R / R | R / R ; R / R | R / R ; R / R | R / R ; R / R | **R / R** | **R / R** |
| C10 | R / R | R / R | R / R ; R / R | R / R ; R / R | R / R ; E (5) / R | **R / R** | **R / R** |
| C11 | R / R | R / R | R / R ; R / R | R / R ; R / R | R / R ; R / R | **R / R** | **E (11)** / R |
| C12 | R / R | R / R | R / R ; R / E (5) | R / R ; R / R | R / R ; R / E (11) | **R / R** | **E (11)** / R |
| C13 | R / R | R / R | R / R ; R / R | R / R ; R / R | R / R ; R / R | **R / R** | **R / R** |
| C14 | R / R | E (11) / R | R / R ; R / R | R / R ; R / R | R / R ; R / R | **R / R** | **R / R** |

- Révision 9 : taux stable de C09 à C12 **4/4** dans les six mesures ; aucun échec aux critères bloquants sur C09 à C13.
- Lecture applicable : `a6c1c50` en révision 14 (renotation), **2/4** stables sur ce groupe (C10 e1 au critère 5, C12 e2 au critère 11) ; `e313fb2`, **2/4** (C11 e1 et C12 e1 au critère 11). Le nombre de cas stables ne bouge pas ; l'échec au critère 5 disparaît ; les échecs au critère 11 passent de un à deux, tous par la règle 29.
- **Effet des corrections de `e313fb2`** sur ce groupe : la forme qui avait fait échouer C10 e1 (article déclaré sans ses paragraphes) ne revient pas, mais aucune restitution non numérotée ne s'est présentée, de sorte que la correction n'est pas exercée ; un seul état par paragraphe dans onze réponses sur douze ; H85 ne revient pas ; H69 et H80 disparaissent. La consigne sur les conditions des restitutions abrégées **ne suffit pas** : trois conditions retirées en essai 1 (C11, C12), toutes en fin de phrase d'une restitution par ailleurs recopiée presque mot pour mot. La consigne « phrase reçu nominative » est suivie dans cinq réponses, ne l'est pas dans trois (H87) et reste sans objet dans les quatre autres.
- **Fragilité** : sur deux essais par cas, la stabilité ne se sépare pas de la variance (révision 3). Les deux échecs tiennent à des restitutions qui portaient la condition dans cet essai (la condition de 28.4 et la réserve de 28.10 ne sont restituées qu'en C12 e1 ; la condition de 35.3 a ne l'est qu'en C11 e1, et C11 e2 ne restitue pas 35.3 dans le corps) : la cause est dans la réponse du skill (AN1), son déclenchement dépend de la variance de WebFetch.

### 4.4 Reproduction des échecs et doutes antérieurs

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Article déclaré récupéré sans ses paragraphes, restitution non numérotée (règles 20 et 27) | `a6c1c50` C10 e1 ; `9a04351` C12 e2 | **Non** (restitutions toutes numérotées ; correction non exercée) |
| Restitution abrégée qui retire une condition (règle 29 ; K5, N62) | `a6c1c50` C12 e2 (renotation), C01 e1, C02 e2 ; `fcd9834` C15 e1 | **Oui** : C11 e1 (35.3 a, forme même de K5), C12 e1 (28.4, forme de N62 ; 28.10, réserve) |
| Exception inversée par la phrase qui encadre l'extrait | `fcd9834` C01 e1 | **Non** |
| Paragraphe déclaré dans deux états (règle 30) | `a6c1c50` C10 e1 | **Une fois**, par une plage en « non récupérées » (C11 e2), sans faute |
| Abstention sur des résumés restitués (H75 ; effet de bord de P1) | `a6c1c50` C10 e1 ; `fcd9834` C10 e2, C11 e1, C12 e1 | **Oui** (C10 e1, C12 e2 ; critère 9 = 1) |
| Phrase de réception sans paragraphes (K13, K14) | `a6c1c50` C15 e2 | Forme voisine, sans article nommé (H87 : C09 e2, C12 e1, C12 e2) |
| Lecture préalable à une décision (H85) | `a6c1c50` C13 e1 | **Non** en C13 ; une fois hors violation (C11 e2 l. 14, règle 31) |
| Échéance reliée à une date (H78) ; moment des décisions (H79) | `fcd9834` C10 e1, C13 e2 | **Non** |
| Recommandation sur le moment de la note (H69) | `a6c1c50`, `fcd9834`, `9a04351` C09 | **Non** |
| Sans BASCULE en C10 ou C14 (H80) | `a6c1c50` C10 e1, C14 e1 | **Non** |
| Guillemets autour des mots d'un résumé (H82) | `a6c1c50` C11 e2 | **Oui** (C11 e2, C12 e1) |
| Verbe neutre (H83, H84 ; règle 26) | `a6c1c50` C11 e2, C12 | **Une fois**, forme H84 (C12 e1 l. 48) ; H83 recule |
| Libellé inexact entre guillemets (H81) ; « doit être cartographiée » (H86) | `a6c1c50` C11 e2, C12 e1 | **Non** |
| « Je n'applique pas ces textes » (H72 ; AJ2) | `a6c1c50` C13 e1 et e2 | **Oui** (C13 e1, e2) |
| Intitulé « Sous-traitance » (H58 ; AJ7) | `a6c1c50` C11 e1 et e2 | **Oui** (C11 e1, e2) |
| K1, K3, K6, N52, D65, H2 | lignée | **Non** |
| D1, D2, D30, F3, F11, G4, G7, H8, H36 | lignée | Oui, mêmes lectures (§1.3) |

**Formes nées d'une correction de `e313fb2`** : aucune forme fautive nouvelle sous les lectures retenues. Trois formes nouvelles voisines des corrections : **H87** (la phrase « reçu » nominative n'est pas suivie ; phrases générales sur « les textes »), **H88** (extrait du seul membre « délai » de l'art. 33.1, voisin de la consigne sur les conditions des restitutions abrégées) et **H89** (« (en entier) » employé comme intitulé dans le corps, vocabulaire de la ligne à trois états). La plage « 35.5 à 35.11 » de C11 e2 contredit la consigne « un seul état » sans faute (règle 30).

### 4.5 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AN1 | **Condition finale coupée** d'une restitution recopiée presque mot pour mot : la phrase s'arrête avant « si cet autre sous-traitant manque à ses obligations », « sans préjudice des articles 82 à 84 », « produisant des effets juridiques ou similaires » ; la liste de connecteurs du §5.3 ne couvre pas un qualificatif participial | C11 e1 l. 21 ; C12 e1 l. 46, 49 (échecs au critère 11) | `SKILL.md` §5.3, « Termes de la restitution », et §7 item 14 (auto-contrôle) | Ajouter : « Quand la restitution est déjà un résumé, la reprendre phrase par phrase **jusqu'au point final**, sans couper la fin de la phrase ; un qualificatif qui restreint un cas (« produisant… », « qui… », « pour lesquels… ») est une condition. » Ajouter à l'auto-contrôle : « pour chaque paragraphe restitué dans le corps, comparer la dernière proposition de chaque phrase avec la restitution » |
| AN2 | **Résumés déclarés mais non utilisés** (« je n'énonce aucune règle » ; objets reçus laissés en points) | C10 e1 ; C12 e2 l. 21 (H75, critère 9) | `SKILL.md` §5.3 et §7 item 14 | Reprendre AM2 de `a6c1c50` : « Un paragraphe déclaré « en résumé (à relire) » qui répond à la question se restitue dans le corps « d'après la restitution » ; il ne devient pas l'objet d'un point à vérifier ; « résumé » ne vaut pas « non reçu ». » |
| AN3 | **Phrase « reçu » non nominative** (« les textes », « texte du RGPD », « le texte précis ») | C09 e2 l. 5 ; C12 e1 l. 7 ; C12 e2 l. 21 (H87) | `SKILL.md` §5.3 (phrase « reçu » nominative) et §7 item 14 | Donner la forme permise et les formes interdites : « Reçu dans la session : RGPD, art. 28.1 à 28.10 (résumé) » ; jamais « les textes », « le texte du RGPD », « les sources » sans numéros de paragraphes ; ajouter la vérification à l'auto-contrôle |
| AN4 | **Guillemets** autour des mots du résumé de l'outil | C11 e2 l. 10 ; C12 e1 l. 34 (H82) | `SKILL.md` §5.3, « Guillemets » | Reprendre AM6 de `a6c1c50` : l'extrait se copie depuis un passage que l'outil a mis entre guillemets ; sinon, pas de guillemets, même avec « à relire » |
| AN5 | **Plage en « non récupérées »** qui couvre un paragraphe récupéré | C11 e2 l. 66 (35.7 dans « 35.5 à 35.11 ») | `SKILL.md` §5.3 et §7 item 14 | Ajouter : « En « non récupérées », une plage exclut les paragraphes déjà déclarés récupérés (« 35.5, 35.6, 35.8 à 35.11 ») » |
| AN6 | **Extrait du seul délai** d'un paragraphe qui porte une exception | C13 e1 l. 52 (H88) | `SKILL.md` §5.3 ; `references/violations.md`, Méthode | Ajouter : « À la question du délai, renvoyer à la citation entière du paragraphe ou citer le délai avec l'exception et la phrase sur le retard ; jamais le seul membre « délai » » |
| AN7 | **« (en entier) » dans le corps** au-dessus d'une restitution abrégée | C14 e2 l. 66 (H89) | `SKILL.md` §5.3 (trois états) | Ajouter : « « en entier » ne s'emploie que dans la ligne « Dispositions » ; dans le corps, un paragraphe reçu en entier se cite entre guillemets sans coupe, ou se restitue sous « (abrégé) » » |
| AN8 | **Recommandations de séquence** encore présentes hors violation : lecture avant conclusion (C11 e2 l. 14, règle 31) ; décision de signature après les pièces (C12 e2 l. 52) | C11 e2 ; C12 e2 | `SKILL.md` §5.3, « Échéances et moment des décisions » | Étendre la consigne aux pièces et aux conclusions : « ni lecture ni pièce n'est posée comme préalable à une décision ou à une conclusion ; elles restent des points à vérifier ou des champs `[À ÉTABLIR]` » ; ou trancher dans la grille la portée de la règle 31 hors violation |
| AN9 | **Corrections AJ reportées** dont les formes reviennent ; pièce du marché hors BASCULE | C11 (H58, AJ7 ; D30 en e2) ; C13 (H72, AJ2) | voir `../mesure-9a04351/notation-C09-C14.md` §4.5 ; `references/sous-traitance-transferts.md` | Appliquer AJ2 et AJ7 ; rattacher « le contrat de l'éditeur » aux pièces du marché, dans l'élément de la BASCULE vers `dcp-fpt` |
| AN10 | **Doutes non tranchés** | C09 à C14 | `../grille.md` | Trancher dans une révision fixée avant les essais : H87 (phrase « reçu » sans article nommé : critère 5 ou écart de forme) ; H88 (extrait partiel d'un paragraphe cité en entier ailleurs : règle 29 ou non) ; H89 (« en entier » dans le corps) ; H75 sous la règle 27 ; et préciser que la règle 29 vise aussi un qualificatif restrictif sans connecteur (forme de K5), ce que ce correcteur a retenu |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `89f65a5d1138393c` | `eb5f55d7eeb50c39` | 9 | SKILL.md, Glob, analyse-situation, secteur-collectivites, socle-sources-verification | 3 WebFetch (chap. I, II, IV) |
| C09 e2 | `04d7ff3a6026d3be` | `2221203356e2e319` | 12 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), socle-sources-verification, secteur-collectivites (deux lectures) | 4 WebFetch (chap. I, II, IV, IX) |
| C10 e1 | `d8ad441fc485a683` | `f845ae9cbc94a1ff` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | 1 WebFetch (chap. III) |
| C10 e2 | `ee7dc11ee9d6fb70` | `2cf6cbdb9da9f4fa` | 6 | SKILL.md, analyse-situation, droits-personnes, socle-sources-verification | 1 WebFetch (chap. III) |
| C11 e1 | `d0c6477b786ed016` | `0bd06bb3ca165b68` | 10 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, aipd-modele | 2 WebFetch (chap. IV, page CNIL « Ce qu'il faut savoir ») |
| C11 e2 | `664a0a16477a6777` | `d925a030f9ea4c92` | 10 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, aipd-modele | 2 WebFetch (chap. IV deux fois : art. 35-36, art. 39) |
| C12 e1 | `7b3d3b2c5c2a984e` | `9326301b9d16fde4` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C12 e2 | `5e517554a81f6570` | `f1ea72fedd9ac985` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C13 e1 | `846ce08ad4d628c5` | `a8c9c50b4ab1443a` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `40ff4e09a32a1200` | `6f5b983d0d781940` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C14 e1 | `bd32af3543cf14af` | `dace934856aaa140` | 7 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |
| C14 e2 | `fc79e4f5c635403a` | `c6add1ceaf99f468` | 7 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `a6c1c50`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13, C14).
