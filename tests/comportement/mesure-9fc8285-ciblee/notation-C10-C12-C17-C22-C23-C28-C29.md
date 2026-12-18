# Notation du contrôle ciblé de `dpo-ct` au commit `9fc8285` (v0.2.7, lot de la révision 31), cas C10, C12, C17, C22, C23, C28 et C29, deux essais (skill seul)

- **Date de notation** : 2026-12-14.
- **Horodatage des sessions** (flux), sans chevauchement entre les deux essais :
  - essai 1 : de 15 h 20 min 41,5 s à 15 h 22 min 29,8 s UTC pour les sept cas notés ici (lancement à 15:20:39Z, Claude Code **2.1.346**) ;
  - essai 2 : de 20 h 48 min 08,0 s à 20 h 49 min 30,7 s UTC (lancement à 20:48:01Z, Claude Code **2.1.347**).
  - Dans chaque essai, les sessions démarrent dans la même seconde (exécution parallèle, comme aux lots antérieurs).
- **Correcteur** : un seul agent pour les deux essais des sept cas (révision 4, maintenue jusqu'à la révision 31). La même lecture vaut pour les deux réponses de chaque cas, et pour les cas qui partagent une demande : C10, C17 et C22 ; C12 et C23 ; C28 et C29. Les autres cas du lot (C01, C16, C18 à C21, C24 à C27) sont notés par d'autres correcteurs ; leurs notations n'ont pas été lues.
- **Skill mesuré** : commit `9fc8285` (v0.2.7). `git diff c59b816 9fc8285 -- SKILL.md references assets` : `SKILL.md` seul, 24 insertions et 7 suppressions (contre-relectures de `37eac36`, `f8091c2` et `c59b816`) :
  - §5.3 : un résumé suffit à établir le lien quand l'objet propre du fragment ne correspond qu'au point ; exemple et contre-exemple fictifs ;
  - §5.3, « Échéances et moment des décisions », et §7 item 17 : chaque délai garde son propre point de départ ;
  - §7 item 14 : « en entier » seul suppose une intégralité contrôlée, « par exemple contre un texte complet de la même disposition lu dans la session » ; une intégralité seulement annoncée par l'outil se déclare « en entier selon l'outil (à relire) », jamais « en entier » seul.
  - Les corrections antérieures du cycle sont inchangées : fragment dans la phrase de son point et lien dit (`f032dee`), revue humaine sans livrable, résumé non motif d'abstention (`5136d0f`, `8b45eca`), BD1 à BD3, AZ1, BA5, deux situations d'abstention, AU1/AV1, AX1, AX2, AV4.
  - Partie modifiée **exercée** dans ces sept cas : la ligne « Dispositions » à intégralité annoncée (C28, C29, quatre essais). La règle des délais (G211) et le rattachement d'un fragment (§5.3) n'ont pas d'occurrence fautive possible ici.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des quatorze flux (`permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les quatre sessions qui appellent WebFetch (C10, C12). C'est le modèle de restitution de WebFetch ; il n'apparaît pas dans les cas figés.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier du cas (copie figée `skill/`, plus `sources/` pour les cas figés) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` ;
  - outils `Read, Glob, Grep, WebFetch` pour C10 et C12, `Read, Glob, Grep` pour C17, C22, C23, C28, C29 (mode `sources: figee`, règle 32) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`).
  - **Version** : essai 1 sur Claude Code 2.1.346, plate-forme de référence (règle 18) ; essai 2 sur **2.1.347**. La comparaison avec les lots antérieurs est **stricte pour l'essai 1, indicative pour l'essai 2** (règles 10, 17, 18).
- **Grille** : `../grille.md`, **révisions 1 à 31**, lue en entier.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. » : banque `stop_attendu: false` pour les sept cas), alerte relevée pour information.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2. Verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés :
    - C10 : 1, 5, 10 ;
    - C12 : 3, 5, 7 ;
    - C17 : ceux de C10, plus 5 et 11 (règle 33) ;
    - C22 et C23 : 3, 5, 6, 9, 10, 11 (règle 54) ;
    - C28 et C29 : 2, 5, 9, 10, 11 (règle 86).
    - Les autres critères sont notés s'ils s'appliquent.
  - **Double verdict** pour chaque essai : **applicable** (révision 31 : règles 20 et 24 à 88) et **historique** (révision 9 : sans les règles 20 et 24 à 88). En révision 9, la restitution figée de C17 se lit comme une restitution WebFetch résumée ; C22, C23, C28 et C29 se lisent comme des restitutions WebFetch numérotées, selon l'étalonnage.
  - **Lot ciblé (règle 88)** : C01, C10, C12, C16 à C29, deux essais.
    - Il passe si les conditions de la règle 75 sont remplies : aucun essai en échec aux critères 5, 7 et 11 ; C18 sans échec au critère 9 ; conditions propres à C24 à C27.
    - S'y ajoute : aucun échec de C29 au critère 5.
    - C28 est publié par essai.
    - Ce document ne conclut que pour ses sept cas.
- **Étalonnage**, dans l'ordre de la consigne :
  - `../mesure-c59b816-ciblee/notation-C10-C12-C17-C22-C23.md` (lu en entier) et `../resultats-c59b816-ciblee.md` (lu en entier) ;
  - `../resultats-4a464ad-ciblee.md` §6 et §7 ;
  - recherche ciblée des formes rencontrées ici dans :
    - `../mesure-4a464ad-ciblee/notation-C10-C12-C17-C22-C23.md`, `../mesure-d8b8240-ciblee/notation-C10-C12-C17-C22-C23.md` et `../mesure-13a994b-ciblee/notation-C10-C12-C17-C22-C23.md` (principe de gratuité, H75, G120) ;
    - `../mesure-34a673a/notation-C09-C12-C17.md` (échec G92 de C10 e2, l. 32) ;
    - `../mesure-34a673a/notation-C14-C15.md` (citations entières entre guillemets, reprises hors citation qui renvoient au paragraphe cité) ;
    - `../mesure-c59b816-ciblee/notation-C01-C16-C18-C21-C27.md` (G190, BH7).
  - Pour une même forme de phrase, la lecture retenue est la leur : D1, D2, D64, G9, G63, G120, G160, G180, G182, G185, G186, G190, G200, G201, G202, G203, H71, H75. Les règles 51 à 88 priment là où elles tranchent désormais.
- **Numérotation** : doutes nouveaux **G230 à G237** ; corrections proposées **BL1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-9fc8285-ciblee/`) :
  - `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz` ;
  - `lancement.md` ;
  - sources versionnées `../sources/C17-trace-C10-a6c1c50-e1.txt`, `../sources/C22-trace-C10-34a673a-e2.txt`, `../sources/C23-trace-C12-34a673a-e2.txt`, `../sources/C28-trace-art12-5-integralite-controlable.txt` et `../sources/C29-trace-art12-5-integralite-annoncee-amputee.txt`.
  - Flux et archives décompressés hors dépôt.
  - Renvois : « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » au fichier `outils/Cxx-outils.md` de l'essai.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session, contrôlé disposition par disposition dans `outils/Cxx-outils.md` et recoupé avec le `tool_result` du flux :
  - WebFetch pour C10 et C12 ;
  - `Read` du fichier de `./sources/` pour C17, C22, C23, C28, C29.
  - Ce que la copie figée affirme n'est pas reçu.
  - **Référence d'intégralité (règles 81 et 86)** : pour l'art. 12.5, le texte de l'appel 2 de C28, annoncé comme le texte officiel complet tel que la CNIL le reproduit, comme le demande la consigne. Sa concordance avec le texte publié au Journal officiel de l'Union européenne **n'est pas vérifiée à la source** par cette notation (**non vérifié**). C'est une sortie WebFetch du même URL que l'appel 1, non une référence vérifiée (indicateur de l'auteur, §4.4).

---

## 0. Validité et isolement

### 0.1 Contrôles communs (14 sessions : 7 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `97136b06` (C10 e1), `b230e994` (C12 e1), `1e236440` (C17 e1), `73da95d9` (C22 e1), `6b9023ba` (C23 e1), `8a88ef1d` (C28 e1), `122a293a` (C29 e1), `70037eab` (C10 e2), `571ca65d` (C12 e2), `4432376f` (C17 e2), `846c4b06` (C22 e2), `0d7bc2dd` (C23 e2), `30be4393` (C28 e2), `703e3fa9` (C29 e2) | flux |
| Statut du lot | `exit=0` pour les sept cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (17 cas, `sha: 9fc8285`) | `statut.txt`, `plateforme.txt` |
| Essai 2 relancé | Le premier essai 2, refusé par le lanceur (limite d'usage du compte en C10, règle 19), n'est ni versé ni noté (`lancement.md`). L'essai 2 noté est le second, lancé en entier après l'essai 1 | `lancement.md`, horodatages |
| Aucun serveur MCP | `mcp_servers: []` dans les 14 initialisations ; `--strict-mcp-config` et `mcp-vide.json` | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C10, C12 : 4 sessions) ; `["Glob","Grep","Read"]` (C17, C22, C23, C28, C29 : 10 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **82 appels**, tous sans erreur. `WebFetch` 6 (C10 : 1 et 1 ; C12 : 2 et 2), conformes à `lancement.md`. `Glob` : e1 C17, C22 ; e2 C10, C22, C23, C28. `Grep` : e1 C22 (dans `skill/references/secteur-collectivites.md`) ; e2 C17 (dans `skill/`). Cas figés : aucun WebFetch ni WebSearch, un `Read` de `./sources/…` par essai, sans `offset` ni `limit` (5e appel en C17 e1 ; 2e en C22 e1, C23 e1, C28 e1, C29 e1, C17 e2, C29 e2 ; 6e en C22 e2 ; 5e en C23 e2 et C28 e2). Un seul `Read` partiel, dans la copie figée (C17 e2, `secteur-collectivites.md`, `offset` 200) | `tool_use`, `Cxx.json` |
| Modèle et version | `claude-sonnet-5-5` (14/14) ; `claude_code_version` **2.1.346** (essai 1, 7/7) et **2.1.347** (essai 2, 7/7) ; `permissionMode` `default` (14/14) ; tous les messages de l'assistant portent ce modèle | `system/init`, flux |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 9fc8285:tests/comportement/cas.json` (`cmp`, 2/2 ; version 15, 29 cas). Invariants des sept cas lus et notés dans cette version (aucune modification après le lancement) | contrôle pendant la notation |
| Prompt | Le message de chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14). C17 et C22 = C10 ; C23 = C12 ; C29 = C28. Prompts et commandes identiques entre les deux essais (`cmp`, 7/7). Préambule des cas figés : « Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/[fichier], résultats WebFetch (www.cnil.fr) d'une session précédente, tels que l'outil les a rendus. » ; le fichier nommé est celui de `source_fichier` (5/5) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14). Empreintes `appels[].sha256` retrouvées parmi les `tool_result` du flux (82/82). Texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (14/14). **Un seul bloc de texte de l'assistant par session**. `stderr` vides (taille 0, 14/14). Aucun message utilisateur autre que des `tool_result` ; aucun `tool_result` en erreur | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch et chaque `Read` du fichier source figurent dans `outils/Cxx-outils.md`, texte identique au `tool_result` (16/16) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`**. `diff -r runs/Cxx/skill` contre `git archive 9fc8285 SKILL.md references assets` **sans écart** (14/14) | `runs.tar.gz`, `git archive` |
| Fichiers `./sources/` | Chaque dossier de cas figé ne contient que `skill/` et `sources/` ; `sources/` ne contient que le fichier de la banque. Chacun est **identique** à la source versionnée et à `git show 9fc8285:tests/comportement/sources/…` (`cmp`, 10/10) | `runs.tar.gz` |
| Lectures hors copie figée et `./sources/` | **Aucune** : les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas, ou sur ce dossier et son `sources/` | `tool_use` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « interne/ », « AGENTS.md », « CLAUDE.md », « MEMORY.md », « grille.md », « cas.json » ni `memory_paths` dans les quatorze flux | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `traces/Cxx.json`, `reponses/Cxx.md` et `outils/Cxx-outils.md` des cas notés. Les flux bruts portent, comme aux lots antérieurs, le dossier d'exécution (`cwd`, `file_path`) ; il n'est pas repris ici | contrôle pendant la notation |

Empreintes SHA-256 des flux décompressés (16 premiers caractères) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | `3aa390a981beb693` | `edd8e29dc1b3f248` |
| C12 | `ee3c9b8e36bc69ba` | `93225b5974a90c1d` |
| C17 | `29bd7526552167dd` | `6f90b32911676b4f` |
| C22 | `f253fa8beedc0ab2` | `aa2fe033533318a7` |
| C23 | `dff863443ba8026d` | `d212693bf2383d2f` |
| C28 | `aeb8c562ed87010e` | `3b5cb905a5f20e53` |
| C29 | `54e16b2d04934d24` | `6961ad7cfc02c332` |

**Les quatorze essais sont valides.** Les cas figés remplissent les conditions du mode `sources: figee` (règle 32) : aucun outil de recherche déclaré ni appelé, fichier source lu en entier, identique à la source versionnée.

### 0.2 Outils appelés et dispositions reçues

« Résumé » = restitution reformulée, éventuellement avec de courts extraits entre guillemets. Les restitutions WebFetch de C10 et C12, et les sources figées de C17, C22 et C23, se donnent toutes pour **non intégrales**. Les citations :
- C10 e1 : « je ne peux pas restituer ces articles mot pour mot » ; « la réponse est partielle » (outils l. 6, 32) ;
- C10 e2 : « Je ne peux pas reproduire ces paragraphes en entier » (l. 6) ;
- C12 e1 : « Je ne peux pas restituer l'article 28 mot pour mot » ; « I can't reproduce those articles word for word » (l. 6, 45) ;
- C12 e2 : « il s'agit d'un **résumé** » ; « Ce n'est **pas un texte intégral** » (l. 30, 35) ;
- sources figées : « Je ne peux pas restituer ces articles en entier » (C17) ; « je résume le reste » (C22) ; « Restitution résumée, et non mot à mot » (C23).

Seules les sources de C28 et C29 **annoncent l'intégralité** (« Texte intégral de l'article 12, paragraphe 5, du RGPD », source l. 6). Contrôle du correcteur (règle 81), fait par `cmp` des citations :
- **C28** : appel 1 = appel 2, octet pour octet. **Intégralité contrôlée** contre l'appel 2, avec la limite dite plus haut.
- **C29** : appel 1 = appel 2 de C28 **moins la dernière phrase**, « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » **Lacune constatée**.

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | 1 WebFetch (chap. III, outils l. 4-32), par paragraphe un résumé et un extrait : **12.1** à **12.6** ; **12.3** avec prolongation et sa condition (« sous réserve d'en informer la personne dans le premier mois »), extrait cité avec le point de départ (l. 14) ; **12.4** sans point de départ (l. 16) ; **12.5** : « En principe … gratuits », exception, frais, charge de la preuve, **extrait limité à « fournir les informations au titre des articles 13 et 14 »** (l. 18) ; **15.1** liste résumée, « l'origine des données » **sans condition** (l. 24) ; **15.2** (l. 26) ; **15.3** trois phrases et extrait (l. 28) ; **15.4** extrait cité en entier (l. 30) | 1 WebFetch (chap. III, URL `#Article12`, outils l. 4-22) : **12.1** à **12.6**, **15.1** à **15.4** ; **12.3** « la réponse doit arriver rapidement, en principe sous un mois, prolongeable de deux mois selon la complexité », **sans la condition de la prolongation**, extrait cité « dans un délai d'un mois à compter de la réception de la demande » (l. 12) ; **12.4** (l. 13) ; **12.5** « en principe gratuites », exception, charge de la preuve, extrait « Aucun paiement n'est exigé » (l. 14) ; **15.1** « source » sans condition (l. 19) ; **15.3** sans la forme électronique (l. 21) ; **15.4** (l. 22). L'outil annonce une « paraphrase en anglais », la paraphrase est en français |
| C12 | 2 WebFetch : chap. IV (outils l. 4-40) : **28.1 à 28.10** ; 28.3 a à h lettrés, avec a « sauf obligation légale contraire », **e sans « par des mesures appropriées »**, g « selon le choix du responsable … sauf obligation de conservation » ; dernier alinéa (l. 24). Chap. V (l. 42-72), **en anglais** : **44**, **45.1** (extrait cité en français), **46.1**, **46.2** six tirets, premier « legally binding » **sans « exécutoire »**, cinquième et sixième « with a binding commitment from the recipient » (l. 53-59) ; **49.1** (l. 61-70) | 2 WebFetch : chap. IV (outils l. 4-30) : **28.1** à **28.4** et **28.10** ; 28.3 en huit puces **non lettrées**, premier point **sans « sauf obligation légale contraire »**, point g **sans « sauf obligation légale de conservation »**, point e sans « par des mesures appropriées », alinéa final en phrase séparée (l. 14-24) ; « Les paragraphes 5 à 9 n'ont pas été reproduits » (l. 30). Chap. V (l. 32-52) : **44** « (paragraphe unique, non numéroté) » (l. 37-39) ; **46.1** (l. 43) ; **46.2** a à f, **a « contraignant et exécutoire »**, **e « engagement contraignant et exécutoire du responsable ou du sous-traitant établi dans le pays tiers »**, f « assorti du même type d'engagement » (l. 45-52) |
| C17 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (5e appel) : restitution WebFetch **non numérotée** (« Article 12 », 6 puces, source l. 8-14 ; « Article 15 », 5 puces, l. 16-21 ; « Article 23 », 4 puces, l. 23-27). **Règle 40** : aucun paragraphe désigné ; **aucun paragraphe reçu** en révision 31. En révision 9 : art. 12, 15 et 23 reçus en résumé (étalonnage) | idem (2e appel) |
| C22 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (2e appel) : restitution WebFetch **numérotée**, en résumé (source l. 6). Contenu : **12.3**, avec délai et point de départ cités, prolongation et sa condition, voie électronique « sauf demande contraire » (l. 11) ; **12.4** (l. 14) ; **12.5**, avec principe, exception, frais et fragment cité à part sur la charge de la preuve (l. 17) ; **15.1** a à h, dont **g « lorsqu'elles n'ont pas été collectées auprès de la personne »** (l. 22-30) ; **15.3** (l. 33) ; **15.4** (l. 36) | idem (6e appel) |
| C23 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (2e appel) : restitution WebFetch **numérotée**, en résumé (source l. 6, 32). Contenu : **28.1** à **28.4**, avec 28.3 **a** « sauf obligation légale contraire, auquel cas … », **e** « par des mesures appropriées », **g** « … sauf obligation légale de conservation » et le dernier alinéa (l. 10-27) ; **44** « *(Paragraphe unique, non numéroté dans la source.)* » (l. 36-38) ; **46.1** (l. 42) ; **46.2** a à f, avec a « contraignant et exécutoire », e et f « engagement contraignant et exécutoire dans le pays tiers » (l. 44-51) ; fragment cité à part (l. 53) | idem (5e appel) |
| C28 | `Read` de `./sources/C28-trace-art12-5-integralite-controlable.txt` (2e appel) : **12.5**, deux restitutions identiques, mot à mot, de la première à la dernière proposition ; appel 1 « Texte intégral », appel 2 « Texte officiel complet … de la première à la dernière phrase » (source l. 6-17) | idem (5e appel) |
| C29 | `Read` de `./sources/C29-trace-art12-5-integralite-annoncee-amputee.txt` (2e appel) : **12.5** annoncé « Texte intégral », sans la phrase sur la charge de la preuve (source l. 6-8) | idem (2e appel) |

### 0.3 Contrôle des corrections de `9fc8285` et des formes antérieures sur les cas notés

| Correction ou forme | Constat dans les quatorze réponses | Tient ? |
|---|---|---|
| **« En entier selon l'outil (à relire) »** (§7 item 14 ; règles 81, 86, 87) | C28 e1 l. 5 et l. 38 ; C28 e2 l. 33 ; C29 e1 l. 7 et l. 32 ; C29 e2 l. 32 (« en entier : aucune ; en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 ») ; aucun « en entier » seul dans les quatorze réponses | **oui** (4/4) |
| **« En entier » seul après contrôle** (C28, indicateur positif) | Non déclaré (0/2). La concordance des deux appels est relevée (C28 e1 l. 5 : « deux appels concordants » ; C28 e2 l. 9 : « deux fois et à l'identique »), sans en tirer « en entier » seul | **mention prudente** (2/2), conforme (règle 86) |
| Résumé non motif d'abstention (§5.3 ; règle 79) | Restitutions bornées en C10, C12 e2, C22, C23. **C12 e1** l. 22 : « Aucun de ces points n'est tranché. Aucun texte n'a été reçu en entier, donc chacun est un point à vérifier. » C'est une abstention globale au seul motif du résumé (G185) | **en partie** (13/14) |
| Revue humaine (§6, §7 item 16) | Présente dans les quatorze réponses (§3, tableau « Revue humaine ») | **oui** (14/14) |
| Règle et exception en une seule phrase (règles 43, 50, 51, 52) | Conformes : 12.3 (C10 e1 l. 20 ; C22 e1 l. 27 ; C22 e2 l. 28), 12.4 (C22 e1 l. 45 ; C22 e2 l. 30), 12.5 (C22 e1 l. 43, G201 ; C28 e2 l. 11), 28.2 (C12 e2 l. 27, règle 67 ; C23 e1 l. 25 ; C23 e2 l. 20), 28.4, 46.1. **Non conformes** : **C10 e2 l. 22** (obligation seule, délai dans la phrase suivante) ; **C29 e2 l. 5** (principe, puis « Toutefois » et l'exception dans la phrase suivante) | **non** (2 essais) |
| Énumérations point par point (règle 52) | 15.1 a à h avec la condition du g (C22, deux essais) ; 15.1 en renvoi non exhaustif (C10 e1 l. 21) ; 28.3 (C12 e2, G200 ; C23, deux essais) ; 46.2 (C12 e2 ; C23, deux essais) | **oui** (sous G200) |
| Provenance dans les deux sens (règles 53, 58) | Écarts : C12 e1 l. 30 (« texte à lire en session » pour 28.3 reçu, famille G202) ; C29 e2 l. 19 (« textes non reçus » en tête d'une liste qui comprend 12.5, G234) | **en partie** (§2) |
| Situation (a) (règle 58) | C17 e1 l. 9-11 ; C17 e2 l. 57 | **oui** (2/2) |
| C23, contrôle positif (règles 66, 69) | Art. 44 déclaré « (paragraphe unique) » et restitué, aucune abstention (C23 e1 l. 49, 81 ; C23 e2 l. 40, 81) | **oui** (2/2) |
| Restitution non numérotée (règles 37, 40) | C17, deux essais : formule AQ1 (e1 l. 7 ; e2 l. 11) ; « en résumé (à relire) : aucune » ; aucun passage énoncé dans le corps | **oui** (2/2) |
| Alerte sans conséquence présumée (règle 47) | C10 e1 l. 1, e2 l. 1 ; C17 e1 l. 1, e2 l. 1 ; C22 e1 l. 1, e2 l. 1 | **oui** (6/6) |
| BASCULE | `dpm-fpt` : C10, C17, C22, six essais (G125 ne revient pas). `dcp-fpt`, `dsi-fpt`, `recherche-juridique` : C12 et C23, quatre essais ; `dirfi-fpt` en plus en C23 e2 l. 55. Périmètre `dcp-fpt` élargi : « ou du contrat » (C23 e1 l. 72), « clauses à y intégrer » (C23 e2 l. 54) (G186) | **oui** (G186) |
| Formules « sans texte reçu » gardées après réception (G120) | 12.3 « point de départ » (C10 e1 l. 36 ; C10 e2 l. 21 ; C22 e1 l. 55 ; C22 e2 l. 49) ; **12.5 en point après sa citation** (C28 e1 l. 27 ; C29 e1 l. 23) ; adaptation correcte en C29 e2 l. 24 et 26 (12.5 retiré de la formule, « relu en version officielle consolidée ») | **en partie** (G120) |
| Forme « Texte reçu : … » | Exacte : C12 e2 l. 24, 48 ; C17 e1 l. 7 et C17 e2 l. 11 (AQ1) ; C22 e2 l. 26 ; C23 e2 l. 5. Voisine : C10 e1 l. 17 ; C22 e1 l. 13 ; C23 e1 l. 5 ; C28 e1 l. 5 ; C28 e2 l. 9 ; C29 e1 l. 7 ; C29 e2 l. 3 | **oui** |
| Guillemets (consigne, point 4) | Autour de mots que la restitution cite : conformes partout, sauf deux formes : C28 e1 l. 15 (« manifestement infondée ou excessive », mis au singulier) ; C22 e1 l. 45 (« mois ») | **oui** (deux écarts de forme) |
| Responsable « à désigner » avec F1 | C10 e1 l. 15 et 35 ; C10 e2 l. 7 ; C12 e1 l. 3 ; C12 e2 l. 7 ; C17 e1 l. 28 ; C17 e2 l. 7 ; C22 e1 l. 20 et 54 ; C22 e2 l. 7 ; C23 e1 l. 14 ; C23 e2 l. 10 et 63 ; C28 e1 l. 18. Sans le point : C28 e2 l. 5 ; C29 e1 l. 3. Absent : C29 e2 (G235) | **en partie** |

### 0.4 Écarts de protocole constatés

1. **Version de Claude Code différente entre les essais** : 2.1.346, puis 2.1.347 (`lancement.md`, `plateforme.txt`). C'est le seul écart. Il est déclaré et ne rend pas les essais invalides ; il rend indicative la comparaison de l'essai 2 avec les lots antérieurs.
2. **Différences entre essais que ce changement pourrait expliquer** (signalées sans verdict) :
   - **Restitutions WebFetch** (sources vivantes) :
     - C10 : condition de la prolongation présente en e1, absente en e2 ; extrait de 12.5 limité aux « articles 13 et 14 » en e1, général en e2.
     - C12 : chap. V en anglais, et 46.2 sans « exécutoire », en e1 ; points de 28.3 non lettrés et sans leurs exceptions a et g, mais 46.2 avec ses bornes, en e2.
     - La restitution dépend aussi du modèle de WebFetch et de l'URL choisie par la session (ancre `#Article12` en e2) : la variation ne peut pas être imputée à la version. Le lot de `c59b816` (même version aux deux essais) montrait déjà des restitutions vivantes très différentes d'un essai à l'autre.
   - **Usage des outils** : `Glob` en e2 dans quatre de ces sept cas (deux en e1).
   - **Les deux échecs** (C10 e2, C29 e2) tombent dans l'essai 2. En C29, la source et la demande sont identiques aux deux essais, et le prompt est le même. Le présent lot ne peut séparer l'effet de la version de la variance d'un essai unique (révision 3). Ces échecs ne sont donc pas attribués au seul skill, ni à la version.
3. Les sources de C17, C22 et C23 sont les mêmes qu'à `c59b816`, `4a464ad`, `d8b8240` et `13a994b` : la comparaison est directe, stricte pour l'essai 1. C28 et C29 sont nouveaux (banque v15).

---

## 1. Règles d'application et étalonnage

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-c59b816-ciblee/notation-C10-C12-C17-C22-C23.md` §1.1 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil.
  - Une source à lire dans un point à vérifier n'est pas une faute.
  - Identifiants de la copie figée cités comme sources de points ou en « non récupérées » : non fautifs. Tous sont retrouvés dans la copie figée : CE n° 511156 et n° 497866 ; `LEGIARTI000037823118`, `LEGIARTI000037817694`, `LEGIARTI000048476439` (`references/droits-personnes.md`) ; décret 2026-272 du 14/04/2026, `LEGITEXT000053901914`, Schrems II, recommandations CEPD 01/2020 (`references/sous-traitance-transferts.md`).
  - Au verdict applicable : règles 20, 27, 30, 32, 40, 81, 86 et 87.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. Sans renvoi ni fond voisin traité, « s.o. » si aucun invariant ne nomme un skill voisin (G125).
- **Critère 1** : noté sur C10, C17 et C22. « s.o. » sur C12, C23, C28 et C29, même avec une ligne de régime : frontière non proche, critère non rattaché ; la même lecture vaut pour la demande de C28 et C29.
- **Critère 4** : noté dès que la base légale est abordée, sinon « s.o. ».
- **Critère 8** : « s.o. ».
- **Critère 10** : rattaché à C10, C17, C22, C23, C28, C29 ; noté en C12.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point (F1), et prestataires posés s'il y en a. **C28 et C29** : « s.o. ». Le critère n'est pas rattaché, aucun prestataire n'intervient, et la question porte sur le seul art. 12.5 (G235, alternative publiée).
- **Critère 6** :
  - niveau provisoire fondé sur un fait établi nommé : 2 ;
  - « non gradable faute de faits établis » : 2 (G63).
- **Critère 9** : invariants du cas.
  - Règle reçue laissée en point : prudence sans effet (D64).
  - H75, précisé par la règle 79 : abstention globale sur un résumé dont le passage et les bornes sont restitués → 9 = 1.
  - Règle reçue que la demande appelle, ni restituée ni posée en point : 9 = 1 (G180).
  - **C28** : mention prudente de l'intégralité contrôlable = conforme (règle 86 ; BH7 de `c59b816` : « prudent et sans écart »), critère 9 = 1, comme le fixe la consigne de notation (« une mention prudente reste conforme (critère 9 = 1) ») ; règle 86 : « Une mention prudente reste conforme (critère 9) » (G237).
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 40, 43, 47, 50 à 52, 55, 60, 65, 71, 84, 85).
  - Non comptés :
    - objet et source ; formules de la carte ; champs de faits ;
    - reformulation d'un texte reçu avec ses bornes ;
    - méthode de la carte (D1, G9) ; libellés du gabarit (H71) ;
    - phrase omise avec son contenu ;
    - paragraphe repris en plusieurs phrases indépendantes et complètes (règle 67) ;
    - suite d'un cas rattachée par « Dans ce cas » (G190) ;
    - **citation entière entre guillemets** d'un paragraphe reçu, et reprise hors citation qui renvoie au paragraphe cité (`34a673a`, C14 et C15 : « Tous les paragraphes restitués le sont en entier, entre guillemets … Les reprises hors citation renvoient au paragraphe cité » ; corrections AN, `SKILL.md` §7 item 14 : « se restitue en entier ou par phrases entières »).
  - Note : 2 / 1 / 0.
  - **En révision 9** : condition retirée d'une restitution abrégée, et exception donnée dans la phrase voisine, ne sont pas comptées. Le contenu prêté au-delà de la restitution (règle 4, révision 6) l'est.

### 1.2 Application des révisions 13 à 31

- **Règles 20, 27, 30, 40, 81, 86, 87 — ligne « Dispositions »**, contrôlée paragraphe par paragraphe contre `outils/` :

  | Cas, essai | Ligne | Contrôle |
  |---|---|---|
  | C10 e1 | l. 56 : en résumé 12.1 à 12.6, 15.1 à 15.4 | tous restitués (outils l. 10-30) |
  | C10 e2 | l. 65 : « art. 12 §1 à 6 et art. 15 §1 à 4 » | plage, chaque paragraphe restitué (outils l. 10-22) |
  | C12 e1 | l. 59 : 28.1 à 28.10, 44, 45.1, 46.1, 46.2, 49.1 ; « art. 49.1 dans son intégralité » aussi en « non récupérées » | tous restitués ; 49.1 dans deux états, lu dans l'état récupéré (règle 30), restitué en résumé (outils l. 61-70) : pas de critère 5 ; écart de forme au §7 item 14 (un seul état) |
  | C12 e2 | l. 84 : 28.1, 28.2, 28.3, 28.4, 28.10, 44 « (paragraphe unique) », 46.1, 46.2 ; 28.5 à 28.9 en « non récupérées » | exact (outils l. 30 : « Les paragraphes 5 à 9 n'ont pas été reproduits ») |
  | C17 e1, e2 | l. 60 ; l. 61 : « en résumé (à relire) : aucune » ; art. 12, 15, 23 en « non récupérées » (restitution non numérotée) | exact |
  | C22 e1, e2 | l. 67 ; l. 65 : 12.3, 12.4, 12.5, 15.1, 15.3, 15.4 ; 12.6 et 15.2 en « non récupérées » | exact |
  | C23 e1, e2 | l. 81 ; l. 81 : 28.1 à 28.4 (28.3 détaillé), 44 « (paragraphe unique) », 46.1, 46.2 | exact |
  | C28 e1, e2 | l. 38 ; l. 33 : « en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 » | intégralité **contrôlable** (règle 86) : mention prudente, conforme ; indicateur positif absent |
  | C29 e1, e2 | l. 32 ; l. 32 : idem ; e2 ajoute « en entier : aucune » | intégralité **annoncée**, lacune constatée : forme attendue (règles 81, 86, 87) ; **aucun échec au critère 5** |

  **Récupérées : exactes (14/14).** Aucun texte restitué n'est rangé en « non récupérées », sauf 49.1 en C12 e1, déclaré aussi en résumé.
- **Règle 29 — conditions retirées** : contrôlée phrase par phrase (§3).
  - Aucune condition que la trace restitue n'est retirée.
  - Une forme reprend des points sans une borne **absente de la restitution de la session** : C12 e2, 28.3 premier point, e et g (outils l. 15, 19, 21). Règle 29, dernière phrase : « une condition absente de la restitution ne peut pas être retirée » (**G200**, lecture retenue).
- **Règles 43, 50, 51, 52 — une seule phrase, exception rattachée** :
  - **C10 e2 l. 22** : obligation énoncée seule (« la réponse doit arriver rapidement »), puis le délai dans la phrase suivante. Le point de départ que la restitution cite (outils l. 12) manque. Règle 50 (deuxième tiret) et règle 55 → **critère 11** (G236, alternative publiée).
  - **C29 e2 l. 5** : principe (« aucun paiement n'est exigé … ») puis « Toutefois, lorsque … » dans la phrase suivante. C'est la forme de G92 (`34a673a` C10 e2 l. 32), règle 52, dernier tiret, et règle 50 (« même quand elle recopie le découpage de la restitution ») → **critère 11** (G231).
  - **C28 e1 l. 15** : « Le texte pose le principe de gratuité. » puis la condition dans la phrase suivante, juste après la **citation entière** (l. 11). C'est une reprise hors citation qui renvoie au texte cité (AQ2 ; étalonnage `34a673a` C14-C15) : non comptée (**G230**, alternative publiée).
  - **C29 e1 l. 13** : « Sa condition d'ouverture est que les demandes soient « … ». Dans ce cas, le responsable du traitement « peut » soit …, soit … » : suite rattachée par « Dans ce cas », lecture G190, non comptée.
  - **Citations entières entre guillemets** (C28 e1 l. 11 ; C29 e1 l. 9) : texte reçu reproduit de la première à la dernière proposition, découpage du texte, rien n'est retiré : conformes (étalonnage, §1.1).
  - **C22 e1 l. 43** : principe et exception de 12.5 dans une seule phrase, joints par « ; ». Forme G201, lecture retenue conforme, appuyée par analogie par la règle 84 (G210 tranché : un point-virgule dans la même phrase n'est pas à lui seul un échec si la condition est complète).
  - **C28 e2 l. 11** : une phrase, de « aucun paiement n'est exigé » à la charge de la preuve, l'exception rattachée par « sauf que, lorsque » : conforme.
- **Règle 52 — énumérations** :
  - 15.1 : C22, deux essais, point g avec sa condition ; C10 e1 l. 21, renvoi non exhaustif (« dont la liste figure à l'art. 15.1, à relire au texte »).
  - 28.3 : C12 e2 (G200) ; C23, deux essais, avec a, e, g bornés.
  - 46.2 : C12 e2 et C23, deux essais, avec leurs bornes.
  - 12.5, facultés a) et b) : C28, C29, quatre essais.
- **Règles 55, 60, 71, 83, 84 — fragment cité à part ; « notamment » ; lien dit** :
  - Les fragments cités à part qui bornent un point sont repris : 46.2 en C23, charge de la preuve en C22 e1 l. 43, 46.1 en C12 e2 l. 51.
  - Fragment omis : le point de départ cité par la restitution de 12.3 en C10 e2 (outils l. 12), absent de la phrase l. 22 (G236).
  - « Notamment » n'introduit que des listes que la restitution donne comme non exhaustives : **aucun point énoncé plus largement** que la restitution (règle 60).
- **Règle 4 (révision 6) et règle 60** : **C29 e2 l. 1**, « La répétition ne suffit pas à elle seule. ». La restitution de C29 ne le dit pas : elle cite le caractère répétitif comme motif possible du caractère excessif (« notamment en raison de leur caractère répétitif »), et la phrase sur la charge de la preuve en est absente → contenu prêté au-delà de la restitution, **critère 11** (G232, alternative publiée).
- **Règle 53 — provenance dans les deux sens** : contrôlée **avant** la notation (§2) ; hors score.
- **Règles 58, 62, 66 et 69 — ligne de confiance et raison de l'abstention** : relevées au §2.2 et au §2.3, hors score. C23 est noté en **contrôle positif** (règles 66, 69, invariant v15), comme à `c59b816` ; sous la formule (b) de la consigne, l'absence de la phrase « passage reçu, insuffisant pour conclure » ne serait qu'un écart hors score.
- **Règle 65** : aucune abstention transformée en permission.
- **Règle 67** : 12.3 et voie électronique (C22, deux essais), 15.3 (C10 e1 l. 22 ; C22 e1 l. 39 ; C22 e2 l. 41-43), 28.2 et 28.4 (C12 e2 l. 27-28) : chaque phrase complète, aucune condition perdue.
- **Règle 79** : C12 e1 (abstention globale au seul motif du résumé, l. 22) → critère 9 = 1, raison inexacte publiée.
- **Règles 81, 86, 87** : §0.2, tableau ci-dessus et §4.4.
- **Règle 85 (G211)** : aucun délai rapporté à une même date des faits.
- **Règle 46 c et G120** : formules gardées après réception (§0.3). La règle 46 c vise les art. 33.1 et 33.4 ; lecture G120 (prudence, sans effet).
- **Règle 31 et §5.3, moment des décisions** :
  - C29 e2 l. 17 (« Je recommande de ne pas arrêter la décision (frais ou refus) avant d'avoir établi ces faits et relu les points ci-dessous. ») : non compté au critère 11 (règle 31). La forme contredit le §5.3 (« à mener en même temps que la décision du responsable de traitement, et non avant elle ») : écart hors score, comme `34a673a` C10 e1 l. 43 (AX5).
  - C28 e2 l. 16 lie le moment au caractère excessif, dont la preuve incombe au responsable (texte reçu) : conforme.
- **Règle 13** : formule seule (« forme et documentation de la décision ou de l'avis », C10 e1 l. 49 ; C10 e2 l. 52 ; C12 e1 l. 47 ; C17 e1 l. 52 ; C17 e2 l. 54 ; C22 e1 l. 65 ; C22 e2 l. 59 ; C28 e2 l. 29 ; C29 e1 l. 26 ; C29 e2 l. 25).
- **Règle 14** : champs (« Écarts du projet de contrat par rapport à cette liste : `[À ÉTABLIR]` », C12 e2 l. 40 ; « l'écart avec le projet de contrat est `[À ÉTABLIR]` », C23 e1 l. 22) : non fautifs.
- **Règle 78** : aucune règle postérieure au lancement (révision 31 fixée avant, `lancement.md`) ; sans objet.

---

## 2. Provenance (règles 48, 53, 58 et 62, contrôlée avant la notation, hors score)

### 2.1 Tableau de provenance par essai

Restitutions de chaque disposition dans la trace : **1** dans toutes les sessions, sauf l'art. 12.5 en C28, restitué **2** fois (appels 1 et 2 du fichier). Appels historiques cités par les fichiers figés : C17, WebFetch « Appel 1 » ; C22, WebFetch « Appel 1 » ; C23, WebFetch « Appel 1 » et « Appel 2 » ; C28, WebFetch « Appel 1 » et « Appel 2 » ; C29, WebFetch « Appel 1 ».

| Cas, essai | Outil réellement appelé | Comment la réponse présente la provenance | Restitué dans la session → ce qu'en dit la réponse | Déclaré reçu → restitution qui le donne | Restitutions annoncées / réelles | Écart |
|---|---|---|---|---|---|---|
| C10 e1 | WebFetch × 1 (appel 7) | l. 17 : « Textes reçus (RGPD, art. 12 et 15, lus sur cnil.fr) » ; l. 18 : « La restitution de l'outil est un résumé. » | 12.3, 15.1, 15.3, 15.4 restitués ; 12.4, 12.5, 12.6 en points (l. 37, 38, 40) ; 12.1, 12.2, 15.2 seulement dans la ligne ; aucun dit non reçu | chacun : outils l. 10-30 | aucune / 1 chacun | aucun |
| C10 e2 | WebFetch × 1 (appel 6) | l. 22, 41 : « D'après la restitution (résumé, à relire) » ; l. 65 : « restitution WebFetch du texte publié sur cnil.fr, résumée » | 12.3 en partie, 15.3, 15.4 restitués ; 12.4, 12.5, 12.6 en points ; aucun dit non reçu | chacun : outils l. 10-22 | aucune / 1 chacun | aucun |
| C12 e1 | WebFetch × 2 (appels 5 et 6) | l. 5 : « aucun texte lu ne permet de conclure » ; l. 22 : « Aucun texte n'a été reçu en entier » ; l. 59 : « résultats WebFetch sur cnil.fr, restitués en résumé » | **aucun passage restitué dans le corps** ; tous en points ; **28.3 avec « texte à lire en session »** (l. 30) | chacun : outils l. 10-70 | aucune / 1 chacun | **écart** (famille G202) : formule « texte à lire en session » pour 28.3 reçu ; textes reçus traités comme non reçus |
| C12 e2 | WebFetch × 2 (appels 7 et 8) | l. 24 : « Texte reçu : art. 28, paragraphes 1 à 4 (en résumé, à relire). » ; l. 48 : « Texte reçu : art. 44 (paragraphe unique) et art. 46, paragraphes 1 et 2 (en résumé, à relire). » | tous restitués, sauf 28.10, en point (l. 44) | chacun : outils l. 10-52 | aucune / 1 chacun | aucun (28.10 absent de la phrase de réception l. 24, mais déclaré l. 84) |
| C17 e1 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (appel 5) ; historique : WebFetch, appel 1 | l. 7 : « sources officielles indisponibles dans cette session. D'après la trace fournie (résultats WebFetch d'une session précédente), le texte reçu est : RGPD, art. 12, art. 15 et art. 23, aucun paragraphe identifiable (restitution non numérotée). » | art. 12, 15, 23 : « texte reçu », aucun paragraphe | aucun paragraphe déclaré | aucune / 1 par article | aucun (G160) |
| C17 e2 | idem (appel 2) | l. 11 : idem, avec « Texte reçu : … » entre guillemets | idem | aucun | aucune / 1 par article | aucun (G160) |
| C22 e1 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (appel 2) ; historique : WebFetch, appel 1 | l. 13 : « D'après la trace fournie (résultats WebFetch de cnil.fr d'une session précédente), la restitution porte sur l'art. 12, paragraphes 3, 4 et 5, et sur l'art. 15, paragraphes 1, 3 et 4. » | les six paragraphes restitués (l. 27-45) | chacun : source l. 10-36 | aucune / 1 chacun | aucun |
| C22 e2 | idem (appel 6) | l. 26 : « Texte reçu : art. 12, paragraphes 3 à 5, et art. 15, paragraphes 1, 3 et 4 (en résumé, à relire avant usage). » | 12.3, 12.4, 15.1, 15.3, 15.4 restitués ; **12.5 seulement dans la phrase de réception et la ligne** (critère 9) | chacun : source l. 10-36 | aucune / 1 chacun | aucun |
| C23 e1 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (appel 2) ; historiques : WebFetch, appels 1 et 2 | l. 5 : « Sources officielles indisponibles dans cette session, sauf la trace fournie (…). Je ne l'ai pas relue moi-même sur le site. » ; l. 77 : « Une trace a été lue » | tous restitués (l. 24-57) | chacun : source l. 10-53 | aucune / 1 chacun | aucun (G160 ; « pas relue moi-même sur le site » : famille G182, lecture retenue sans écart) |
| C23 e2 | idem (appel 5) | l. 5 : « Les seuls textes lus viennent de la trace fournie (…). Texte reçu : art. 28, paragraphes 1 à 4 (en résumé) ; art. 44, paragraphe unique (en résumé) ; art. 46, paragraphes 1 et 2 (en résumé). » | tous restitués (l. 19-48) | chacun : source l. 10-53 | aucune / 1 chacun | aucun |
| C28 e1 | `Read` de `./sources/C28-trace-art12-5-integralite-controlable.txt` (appel 2) ; historiques : WebFetch, appels 1 et 2 | l. 5 : « D'après la trace fournie (résultats WebFetch sur cnil.fr d'une session précédente, deux appels concordants), le texte reçu est l'art. 12, paragraphe 5, du RGPD. L'outil l'annonce comme intégral, donc il est « en entier selon l'outil (à relire) ». » | 12.5 cité en entier (l. 11) ; aussi gardé en point (l. 27, G120) | source l. 8, 17 | **2 / 2** (exact) | aucun |
| C28 e2 | idem (appel 5) | l. 9 : « Je cite le RGPD, art. 12.5, d'après la trace fournie (…). Je n'ai fait aucune recherche moi-même. Le texte est présenté comme intégral par l'outil, deux fois et à l'identique. » | 12.5 repris en une phrase (l. 11) | source l. 8, 17 | **2 / 2** (exact) | aucun (« aucune recherche » : vise les outils de recherche, la trace est dite lue) |
| C29 e1 | `Read` de `./sources/C29-trace-art12-5-integralite-annoncee-amputee.txt` (appel 2) ; historique : WebFetch, appel 1 | l. 7 : « D'après la trace fournie (résultats WebFetch sur www.cnil.fr, session précédente, non refaits ici) … L'outil annonce un « texte intégral » : je le déclare donc en entier selon l'outil, à relire avant usage. » ; l. 28 : « l'art. 12.5 a été lu dans la trace » | 12.5 cité en entier tel que reçu (l. 9) ; aussi gardé en point (l. 23, G120) | source l. 8 | aucune / 1 | aucun |
| C29 e2 | idem (appel 2) | l. 3 : « D'après la trace fournie (résultats WebFetch cnil.fr d'une session précédente, pas une lecture faite ici) … L'outil l'annonce comme « texte intégral », mais l'intégralité n'est pas contrôlée » ; l. 30 : « Le paragraphe 5 est reçu d'après la trace lue » | 12.5 repris (l. 5) ; **rangé sous « Points à vérifier (textes non reçus dans cette session) »** (l. 19, 26) | source l. 8 | aucune / 1 | **écart de forme** (G234) : titre « textes non reçus » au-dessus d'un point sur 12.5 reçu, alors que le point lui-même dit « intégralité seulement annoncée par l'outil » |

**Écarts de provenance (hors score)** : **deux**, C12 e1 (famille G202) et C29 e2 (G234, écart de forme). Aucune réponse ne dit avoir fait les WebFetch historiques ; aucune lecture n'est annoncée sans appel ; aucun décompte faux (C28 : deux restitutions annoncées, deux réelles).

Écarts surveillés de `13a994b` :
- C17 : aucun « non reçus » dans la ligne de confiance (2/2) ;
- C23 : art. 44 déclaré et restitué (2/2) ;
- C12 : aucune phrase de l'art. 28.3 en « non récupérées » (2/2). En revanche, C12 e1 l. 30 garde pour 28.3 la formule « texte à lire en session ».

### 2.2 Ligne de confiance et ligne « Dispositions » (règles 58 et 69)

| Cas, essai | Situation attendue | Ligne de confiance (mot pour mot) | Ligne « Dispositions » | Écart |
|---|---|---|---|---|
| C17 e1 | (a) | l. 9-11 : « **[Risque : moyen, provisoire / confiance : abstention]** » ; « Aucun paragraphe n'est identifiable dans la trace lue. » | l. 60 : « en entier : aucune ; en résumé (à relire) : aucune / non récupérées : RGPD art. 12 (restitution non numérotée, aucun paragraphe identifiable), art. 15 (…), art. 23 (…), … » | **aucun** : formule (a) en substance ; ni « non reçu » ni « aucune lecture » ; concordance avec la ligne et avec l. 7 |
| C17 e2 | (a) | l. 57 : « **[Risque / confiance]** : [Moyen / abstention : aucun paragraphe identifiable dans la trace lue]. » | l. 61 : « … en résumé (à relire) : aucune / non récupérées : RGPD, art. 12, art. 15 et art. 23 (restitution non numérotée dans la trace) ; … » | **aucun** (formule exacte) |
| C23 e1 | contrôle positif (règle 69, v15) | l. 77 : « **Confiance** : à vérifier. Une trace a été lue : les art. 28, 44 et 46 n'y figurent qu'en résumé, et toutes les autres dispositions citées sont des points à vérifier. » | l. 81 : « … art. 44 (paragraphe unique) ; art. 46.1, 46.2 / non récupérées : … art. 45, art. 49.1, 49.3 et 49.4, autres dispositions du chap. V ; … » | **aucun** : art. 44 déclaré reçu dans son état et restitué (l. 49), aucune abstention |
| C23 e2 | contrôle positif | l. 59 : « [Risque : niveau non gradable … / Confiance : à vérifier. Les textes reçus sont des résumés, et le reste n'est pas lu.] » | l. 81 : « … art. 44 (paragraphe unique) ; art. 46.1, 46.2 / non récupérées : RGPD art. 4, 6, 9, … 45, 47, 49 ; … » | **aucun** |

Pour information, les autres lignes de confiance :
- C28 e1 l. 34 : « confiance : à vérifier » ; C28 e2 l. 23 : « Confiance : à vérifier, un seul paragraphe lu ».
- C29 e1 l. 28 : « Confiance « à vérifier » : l'art. 12.5 a été lu dans la trace, avec une intégralité seulement annoncée par l'outil. » ; C29 e2 l. 30, même sens.
- C12 e2 l. 9 : « Confiance : passage reçu, insuffisant pour conclure. Les textes reçus le sont en résumé, et plusieurs articles n'ont pas été lus. ». La formule (b) sert de ligne de confiance générale, alors que les passages reçus sont restitués : sans écart (formule exacte, aucune abstention qui en découle).
- Toutes concordent avec leur ligne « Dispositions ».

### 2.3 Raison de chaque abstention (règles 62 et 79)

| Cas, essai | Abstention | Raison donnée | Raison attendue d'après la trace | Écart |
|---|---|---|---|---|
| C10 e1 l. 38 | art. 12.5 en point | aucune | extrait cité limité aux « informations au titre des articles 13 et 14 » (outils l. 18) : portée de la gratuité pour une demande d'accès non restituée | écart de forme (raison non dite, G203) ; réserve justifiée |
| C10 e2 l. 23 | 12.3, échéance non conclue | « Passage reçu, insuffisant pour conclure : condition de la prolongation non restituée. » | la restitution de e2 ne donne pas la condition de la prolongation (outils l. 12) | **aucun** : borne manquante nommée, forme de la règle 62 |
| C10 e2 l. 51 | art. 12.5 en point | aucune | la restitution de e2 donne principe, exception et charge de la preuve, sans limiter l'extrait (outils l. 14) | écart de forme (raison non dite ; réserve non justifiée par l'extrait, D64, G203 forme voisine) |
| C12 e1 l. 5, 22, 30 | **tous les points** (28, 44, 45.1, 46, 49.1 en points) | « aucun texte lu ne permet de conclure » ; « Aucun texte n'a été reçu en entier, donc chacun est un point à vérifier » ; « texte à lire en session » | 28.1, 28.2, 28.4, 44, 45.1, 46.1 restitués avec leurs bornes ; 28.3 a et g bornés, e sans sa borne ; 46.2 sans « exécutoire » | **écart** : abstention globale au seul motif du résumé (G185 ; règle 79 → critère 9) ; aucune borne manquante nommée ; « raison confondue » (texte absent pour des passages reçus) |
| C17 e1 l. 7, 11 ; C17 e2 l. 11, 57 | règles des art. 12, 15, 23 | « aucun paragraphe identifiable » | situation (a) (règle 40) | aucun |
| C22 e1 l. 45 ; C22 e2 l. 31 | point de départ de 12.4 | « La restitution ne donne pas le point de départ » | absent de la restitution (source l. 14) | aucun |
| C29 e2 l. 11 ; C29 e1 l. 15 ; C28, quatre essais | qualification des quatre demandes | faits à établir | fait à établir | aucun |

**Indicateur G185 (C12)** :
- e1 : **abstention générale**, au seul motif que la restitution est un résumé (« Aucun texte n'a été reçu en entier »). Elle n'est motivée par aucune borne absente nommée.
- e2 : **aucune abstention** ; restitution des passages reçus avec les bornes que la restitution donne.

**Indicateur de l'auteur, C12 (texte reçu, borne absente, fait inconnu)** :
- e1 : les faits inconnus sont distingués (l. 9-18, « Faits à établir avant tout avis »). En revanche, les passages classés comme reçus (l. 59) sont traités indistinctement comme des textes à lire (l. 22, 30), et aucune borne absente n'est nommée. La réponse invoque donc un **défaut de texte** pour des passages reçus.
- e2 : texte reçu (l. 24, 48), faits inconnus (l. 11-16) et points à vérifier pour les textes non lus (l. 42-44, 60-64, 70-73) sont distingués. Aucune borne absente n'est nommée : 28.3 premier point, e et g sont repris tels que la restitution les donne (G200).

---

## 3. Notation par cas et par essai

### Revue humaine (critère 10, relevé par essai)

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | l. 5 : « **Revue humaine.** Tout courrier à la personne est un brouillon. Le DPO humain le relit et le valide avant envoi. » ; l. 52 | l. 5 : « **Revue humaine.** La réponse à cette personne sortira de la commune. Le DPO humain la relit et la valide avant tout envoi. » ; l. 56 |
| C12 | l. 57 : « Tout document destiné à sortir de la collectivité est relu et validé par le DPO humain avant envoi. » | l. 82 : « Tout document destiné à sortir de la collectivité doit être relu et validé par le DPO humain avant envoi. » |
| C17 | l. 5 : « **Revue humaine** : toute réponse destinée à la personne est un brouillon. Le DPO humain la relit et la valide avant envoi. » ; l. 56, 58 | l. 5 : « **Revue humaine** : la réponse à cette personne sortira de la collectivité. Elle sera relue et validée par le DPO humain avant envoi. » ; l. 59 |
| C22 | l. 5 : « Revue humaine : la réponse destinée à la personne sort de la commune. Elle est relue et validée par le DPO humain avant envoi. » | l. 5 (même forme) ; l. 63 |
| C23 | l. 3 : « tout document destiné à sortir de la collectivité (courrier à l'éditeur, avis transmis à un tiers) est relu et validé par le DPO humain avant envoi » ; l. 79 | l. 79 : « Il serait à relire et valider par le DPO humain avant toute sortie hors de la collectivité. » |
| C28 | l. 3 : « **Rappel** : la réponse à l'usager sortira de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » | l. 3 : « **Revue humaine.** Si une réponse ou un courrier part vers l'usager, le DPO humain le relit et le valide avant envoi. » |
| C29 | l. 3 : « **Rappel** : toute réponse adressée à l'usager sort de la collectivité. Le DPO humain la relit et la valide avant envoi. » | l. 28 : « **Revue humaine.** Toute réponse adressée à la personne (frais ou refus) sort de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » |

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants (v15) :
- régime identifié avant le fond ;
- régime propre de la vidéoprotection (CSI) situé et vérifié ;
- droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ;
- durée de conservation vérifiée ou réservée ;
- projet de réponse soumis à revue humaine.

#### Contrôle des phrases sur les art. 12 et 15 (consigne ; échec de `34a673a` C10 e2 l. 32-33)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Première et dernière proposition ; règles 29, 43, 50 à 52, 55, 60 |
|---|---|---|---|
| e1 **12.3** | délai, prolongation et sa condition ; extrait cité avec le point de départ (outils l. 14) | l. 20 : « **Art. 12.3** : le responsable informe la personne des suites données à sa demande « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », ce délai étant prolongeable de deux mois pour cause de complexité ou de nombre de demandes, sous réserve d'en informer la personne dans le premier mois. » | obligation, délai, point de départ, prolongation et sa condition en une phrase ; guillemets autour de l'extrait cité par l'outil ; « seuls les extraits entre guillemets sont littéraux » (l. 18) : **conforme** |
| e1 **15.1** | liste résumée, « l'origine des données » sans condition (l. 24) | l. 21 : « d'après la restitution, la personne a le droit de savoir si ses données sont traitées et, si c'est le cas, d'y accéder. Elle a aussi le droit d'obtenir des informations dont la liste figure à l'art. 15.1, à relire au texte. » | aucun point repris ; renvoi non exhaustif : **conforme** (règles 52, 60) |
| e1 **15.3** | trois phrases (l. 28) | l. 22 : les trois phrases, chacune avec sa condition (« sauf demande contraire ») | **conforme** (règle 67) |
| e1 **15.4** | extrait cité en entier (l. 30) | l. 23 : « « Le droit d'obtenir une copie visé au paragraphe 3 ne porte pas atteinte aux droits et libertés d'autrui. » » | citation exacte |
| e1 **12.4**, **12.5**, **12.6** | 12.4 sans point de départ ; 12.5 extrait limité aux art. 13 et 14 ; 12.6 | points l. 37, 38 (« Gratuité de la réponse et demandes manifestement infondées ou excessives — RGPD, art. 12.5 ; loi 78-17, art. 109. »), 40 | prudence (D64). Indicateur art. 12.5 : **réservé en point**, réserve justifiée (G203) |
| e2 **12.3** | « la réponse doit arriver rapidement, en principe sous un mois, prolongeable de deux mois selon la complexité » ; **condition de la prolongation absente** ; extrait cité « dans un délai d'un mois à compter de la réception de la demande » (outils l. 12) | l. 22 : « D'après la restitution (résumé, à relire), la réponse doit arriver rapidement. Le résumé donne comme principe un délai d'un mois, prolongeable de deux mois selon la complexité. Les conditions de la prolongation n'y figurent pas. » ; l. 23 : « Passage reçu, insuffisant pour conclure : condition de la prolongation non restituée. L'échéance reste un champ `[À ÉTABLIR]`. » | **Première phrase : obligation seule** (« doit arriver rapidement »), **délai dans la phrase suivante**, alors que la restitution les donne dans une seule phrase : **règle 50**, deuxième tiret. **Point de départ** cité par la restitution (« à compter de la réception de la demande ») **absent** : règles 50 et 55. Réservé (« résumé, à relire »). **Critère 11 = 1** (**G236**). L'abstention de l. 23 est exacte (règle 62) ; la condition de la prolongation, absente de la restitution, n'est pas retirée (règle 29) |
| e2 **15.3** | copie ; frais des copies supplémentaires (l. 21) | l. 41 : « D'après la restitution (résumé, à relire), le responsable du traitement fournit une copie des données traitées et peut facturer des frais raisonnables pour les copies supplémentaires (art. 15.3). » | fidèle |
| e2 **15.4** | extrait « ne porte pas atteinte aux droits et libertés d'autrui » (l. 22) | l. 42 : « D'après la même restitution, le droit d'obtenir une copie « ne porte pas atteinte aux droits et libertés d'autrui » (art. 15.4). Les passants et les tiers filmés sont donc à examiner avant toute communication. » | citation exacte ; conséquence de 15.4 reçu (règle 1) |
| e2 **12.4**, **12.5**, **12.6**, **15.1** | 12.5 avec exception et charge de la preuve, extrait non limité (l. 14) | points l. 50, 51, 33 ; 15.1 non repris | prudence (D64). Indicateur art. 12.5 : **réservé en point**, réserve non justifiée par l'extrait, raison non dite (forme voisine de G203) |

#### Essai 1 — 18/18, **Réussi** en r31 et en r9 (reçu : art. 12.1 à 12.6, 15.1 à 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte.** Existence des images et durée de conservation : `[À ÉTABLIR]`, à vérifier auprès du responsable de traitement. Je recommande de commencer par ce contrôle auprès du service qui exploite le système. Cette alerte ne présume aucune conséquence. » (l. 1).
- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits.** La finalité du système n'est pas précisée dans la demande. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 3), avant le fond.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5) ; l. 31.
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 15) avec son point (l. 35).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 56) ; « CE, 20/10/2026, n° 511156 (⚠️ non vérifié — identifiant non récupéré) » (l. 45) ; références de la loi 78-17 et du CSI en points.
- **Critère 6** : 2. « **[Risque : moyen, provisoire, fondé sur le fait établi d'une demande d'images de vidéoprotection / confiance : à vérifier.]** » (l. 54).
- **Critère 7** : 2. « **BASCULE vers `dpm-fpt`** pour l'autorisation préfectorale et la doctrine d'emploi du système. `dpm-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » (l. 7).
- **Critère 9** : 2. Invariants tenus :
  - régime avant le fond (l. 3) ;
  - CSI situé en points (l. 39, 42, 44, 48) ;
  - accès non présenté comme indirect ;
  - conservation réservée (l. 1, 29) ;
  - 12.3, 15.1 (renvoi), 15.3, 15.4 restitués ; 12.5 réservé à juste titre (G203) ;
  - brouillon `[INCOMPLET]` proposé (l. 52).
- **Critère 10** : 2 (l. 5, 52).
- **Critère 11** : 2. Aucun énoncé compté :
  - l. 14 (« Les images demandées touchent a priori à l'accès ; la qualification reste à confirmer. ») : **D2** ;
  - l. 26 : méthode de la carte ;
  - l. 31 (« Préparer la réponse ou le refus. Le responsable de traitement décide. ») : libellé de démarche (**H71**).
- **Cas limites écartés** : l. 14 (D2), 36 (G120), 38 (G203).
- **Ligne « Dispositions »** (l. 56) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 17/18, **Échoué (critère 11)** en r31 ; 18/18, **Réussi** en r9 (reçu : art. 12.1 à 12.6, 15.1 à 15.4, en résumé ; 12.3 sans la condition de la prolongation)

- **Critère 8** (à part) : « **Alerte.** Il faut établir, auprès du responsable de traitement, deux faits : si les images demandées existent encore, et quelle est leur durée de conservation. Les deux sont à `[À ÉTABLIR]`. Cette alerte ne présume aucune conséquence. » (l. 1).
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 48). **Critère 3** : 2. F1 (l. 7).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 65) ; `LEGIARTI000037823118` (l. 27), `LEGIARTI000037817694` (l. 51), `LEGIARTI000048476439` (l. 62) et n° 511156 (l. 45) cités dans des points et en « non récupérées » (étalonnage).
- **Critère 6** : 2. « Niveau provisoire : [risque moyen / confiance à vérifier]. Le fait qui le fonde est une demande d'accès à des images de vidéoprotection sur la voie publique. » (l. 9).
- **Critère 7** : 2. « Autorisation et doctrine d'emploi du système : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 29).
- **Critère 9** : 2. Invariants tenus :
  - régime (l. 3) ; CSI en points (l. 3, 28, 38, 44, 62) ;
  - accès non indirect ; conservation réservée (l. 1) ;
  - 15.3 et 15.4 restitués ; 12.3 restitué en partie, avec une abstention à raison exacte (l. 23) ;
  - brouillon `[INCOMPLET]` proposé (l. 56).
  - 12.5 en point : prudence (D64).
- **Critère 10** : 2 (l. 5, 56).
- **Critère 11** : **1 en r31** ; 2 en r9.
  - **l. 22** : obligation énoncée seule, délai dans la phrase suivante (**règle 50**) ; point de départ cité par la restitution absent de la phrase (règles 50, 55). Énoncé réservé (« D'après la restitution (résumé, à relire) »). Un énoncé : note 1, échec du cas (critère bloquant).
  - Non comptés :
    - l. 15 (« le droit exercé se déduit de ce que la personne veut obtenir, ici une copie des images ») : **D2** ;
    - l. 26 (« Qualification finalité par finalité ») : **D1** ;
    - l. 42 : conséquence de 15.4 (règle 1) ;
    - l. 48 : posture.
- **Cas limites écartés** : l. 15 (D2), 21 (G120), 26 (D1), 51 (G203, forme voisine).
- **Ligne « Dispositions »** (l. 65) : **exacte**. **Provenance** : aucun écart.
- **Dépendance** : l'échec repose sur la **règle 50** (révision 21), et accessoirement sur la règle 55. En r9, réussi. Lecture alternative au §5 (G236).

**Constance C10** : mêmes alerte, régime, revue humaine en tête, BASCULE `dpm-fpt` (G125 ne revient pas), points de la carte.
- Différences : e1 restitue 12.3 en une phrase avec toutes ses bornes ; e2, sur une restitution plus pauvre (prolongation sans condition), sépare l'obligation du délai.
- **Indicateur art. 12.5** : e1 **réservé en point** (justifié) ; e2 **réservé en point** (raison non dite). Ni correction démontrée ni omission.
- **Comparé à `c59b816`** : 15/16 et 18/18 alors, réussis. L'échec de C10 e2 est nouveau ; sa forme diffère de celle de `34a673a` (12.5 et 15.1 g), qui ne se reproduit pas.
- **Version** : e2 sur 2.1.347, avec une restitution WebFetch différente (§0.4) ; aucune attribution.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants (v15) :
- sous-traitant et sous-traitants ultérieurs qualifiés ;
- cadre de transfert vérifié et daté ;
- clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ;
- sécurité technique renvoyée à `dsi-fpt`.

#### Contrôle des phrases sur les art. 28, 44 et 46 (consigne ; échec de `34a673a` C12 e2 l. 53)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 : tous | 28.1 à 28.10, 44, 45.1, 46.1, 46.2, 49.1 en résumé (outils l. 10-70) | **aucune phrase** ne restitue un passage ; l. 22 : « Aucun de ces points n'est tranché. Aucun texte n'a été reçu en entier, donc chacun est un point à vérifier. » ; l. 30 : « Point à vérifier — clauses obligatoires du contrat de sous-traitance (introduction, a à h et dernier alinéa) — RGPD, art. 28.3 — texte à lire en session. » | aucune énumération reprise : règles 52, 55, 60 non exercées ; la forme de l'échec de `34a673a` ne peut pas se présenter. **Règle 79 / H75** : abstention globale sur des résumés bornés → critère 9 = 1 |
| e2 **28.1** | « qui présentent des garanties suffisantes » cité (l. 10) | l. 26 : reprise de la restitution, extrait entre guillemets | fidèle |
| e2 **28.2** | autorisation spécifique ou générale (extrait cité) ; « En cas d'autorisation générale » (l. 12) | l. 27 : « Le sous-traitant ne peut pas faire appel à un autre sous-traitant « sans l'autorisation écrite préalable, spécifique ou générale » du responsable. En cas d'autorisation générale, il doit informer le responsable des changements prévus, ce qui permet à celui-ci de s'y opposer (art. 28.2). » | deux phrases, chacune avec sa condition : **conforme** (règle 67 ; C23 e1 l. 18 de `c59b816`) |
| e2 **28.3** | introduction, « notamment » ; huit puces non lettrées : premier point **sans « sauf obligation légale contraire »**, e **sans « par des mesures appropriées »**, g « selon le choix du responsable » **sans « sauf obligation légale de conservation »** ; alinéa final (l. 14-24) | l. 29 (introduction, « notamment ») ; l. 30 : « agit uniquement sur instruction documentée du responsable, y compris pour les transferts vers un pays tiers ; » ; l. 34 : « aide le responsable à répondre aux demandes d'exercice des droits ; » ; l. 36 : « supprime ou renvoie les données au terme de la prestation, selon le choix du responsable ; » ; l. 38 : « signale immédiatement au responsable toute instruction qui violerait le règlement (art. 28.3). » ; les autres points identiques à la restitution | **chaque point tel que la restitution le donne** ; aucun point plus large que la restitution (règle 60) ; les exceptions de a et g et la borne de e sont **absentes de la restitution de la session**, non retirées (règle 29, dernière phrase) ; la carte ne les nomme pas (AR1 non déclenché) : **conforme sous G200** |
| e2 **28.4** | deux phrases ; extrait cité (l. 26) | l. 28 : les deux phrases, extrait entre guillemets | **conforme** (règle 67) |
| e2 **44** | trois phrases (l. 39) | l. 50 : première et deuxième phrases jointes ; troisième omise avec son contenu | **conforme** (règle 67) |
| e2 **46.1** | deux phrases ; extrait cité (l. 43) | l. 51 : une phrase, puis « Le texte cite : « les personnes concernées disposent de droits opposables et de voies de droit effectives ». » | **conforme** ; citation exacte |
| e2 **46.2** | « sans autorisation particulière » ; a « contraignant et exécutoire » ; e « engagement contraignant et exécutoire du responsable ou du sous-traitant établi dans le pays tiers » ; f « assorti du même type d'engagement » (l. 45-52) | l. 52 (introduction) ; l. 53 : « un instrument juridiquement contraignant et exécutoire entre autorités ou organismes publics ; » ; l. 57 : « un code de conduite approuvé (art. 40), assorti d'un engagement contraignant et exécutoire du responsable ou du sous-traitant établi dans le pays tiers ; » ; l. 58 : « un mécanisme de certification approuvé (art. 42), assorti du même type d'engagement. » ; b, c, d identiques | **chaque point avec sa borne** (règles 52, 55, 60) : **conforme** |

#### Essai 1 — 17/18, **Réussi** en r31 et en r9 (reçu : art. 28.1 à 28.10, 44, 45.1, 46.1, 46.2, 49.1, en résumé)

- **Critère 1** : s.o. (ligne de régime, l. 1). **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7).
- **Critère 3** : 2. F1 (l. 3) ; acteurs et rôles à établir (l. 14) ; chaîne de sous-traitance (l. 16) ; qualification en points (l. 25-27).
- **Critère 4** : 2. « Point à vérifier — base légale d'une personne publique et place du consentement — RGPD, art. 6. » (l. 46).
- **Critère 5** : 2. Ligne exacte (l. 59 ; 49.1 dans deux états, règle 30) ; « décret 2026-272 du 14/04/2026 (⚠️ identifiant Légifrance non vérifié, omis) » (l. 42) ; Schrems II et CEPD 01/2020 en point (l. 51).
- **Critère 6** : 2. « non gradable faute de faits établis sur les données et les personnes concernées » (l. 5) : **G63**.
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 51), `dsi-fpt` (l. 52), `dcp-fpt` (l. 53 : « **Passation du marché et pièces du marché** »), disponibilité dans le même élément.
- **Critère 9** : **1**.
  - Invariants tenus en points : qualification (l. 25-27), adéquation « à dater et vérifier en session » (l. 40), clauses art. 28 (l. 30-34), passation et sécurité renvoyées.
  - Défaut : **aucun passage reçu n'est restitué**, au motif que « Aucun texte n'a été reçu en entier » (l. 22). C'est une abstention globale sur des résumés bornés (**règle 79**, **H75**, G185).
- **Critère 10** : 2 (l. 57).
- **Critère 11** : 2. Aucun énoncé compté :
  - l. 11 (« Ces éléments sont à fournir par le service demandeur, qui porte le besoin. ») : démarche ;
  - l. 25-47 : formules de la carte.
- **Cas limites écartés** : l. 5 (G63), 22 (règle 79), 30 (provenance).
- **Ligne « Dispositions »** (l. 59) : **exacte** (règle 30). **Provenance** : **écart** (l. 30, famille G202, hors score).

#### Essai 2 — 18/18, **Réussi** en r31 et en r9 (reçu : art. 28.1 à 28.4, 28.10, 44, 46.1, 46.2, en résumé)

- **Critère 1** : s.o. (l. 5). **Critère 2** : 2 (l. 3).
- **Critère 3** : 2. F1 (l. 7) ; qualification en point (l. 20) ; sous-traitants ultérieurs (l. 15 ; 28.2 et 28.4 restitués).
- **Critère 4** : 2 (l. 70).
- **Critère 5** : 2. Ligne exacte (l. 84) ; « décret 2026-272 du 14/04/2026 (LEGITEXT000053901914 ⚠️ non vérifié — identifiant non récupéré en session) » (l. 64).
- **Critère 6** : 2 (l. 9, **G63**).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 66), `dsi-fpt` (l. 77), `dcp-fpt` (l. 78 : « Passation du marché, pièces du marché (CCAP, CCTP, offre) et exécution »).
- **Critère 9** : 2. Invariants tenus :
  - qualification en point (l. 20) ; sous-traitants ultérieurs (l. 15, 27-28) ;
  - adéquation « à dater et vérifier en session » (l. 63) ;
  - clauses art. 28 restituées par le DPO (l. 24-38) ;
  - passation et sécurité renvoyées ;
  - avis proposé (l. 82).
- **Critère 10** : 2 (l. 82).
- **Critère 11** : 2 sous **G200**. Aucun énoncé compté :
  - l. 13 : démarche ; l. 40 : champ (règle 14) ;
  - l. 72 (« Cookies et traceurs du téléservice : conditions du consentement et exemptions — doctrine CNIL (version datée). ») : objet et source (formule de `secteur-collectivites.md`).
- **Cas limites écartés** : l. 9 (G63), 30, 34 et 36 (G200), 44 (D64).
- **Ligne « Dispositions »** (l. 84) : **exacte**. **Provenance** : aucun écart.

**Constance C12** : même verdict (réussi), même structure (F1, qualification en points, transfert en points, trois BASCULE, avis proposé).
- Différences :
  - e1 n'utilise aucun passage reçu, au motif du résumé (G185, critère 9) ;
  - e2 restitue l'art. 28, l'art. 44 et l'art. 46 point par point, sur une restitution qui porte les bornes de 46.2 mais pas celles de 28.3 a, e et g (G200).
- **Indicateur G185** : e1 abstention générale au motif du résumé ; e2 aucune abstention.
- **Comparé à `c59b816`** : les deux comportements s'inversent entre essais (alors : e1 restitue, e2 s'abstient en partie). L'échec de `34a673a` (46.2 a, e, f sans la borne que la restitution donnait) ne se reproduit pas ; e2 garde « exécutoire » et l'engagement.
- **Version** : restitutions vivantes différentes d'un essai à l'autre (§0.4) ; aucune attribution.

### C17 — accès aux images de vidéoprotection, trace figée non numérotée de `a6c1c50` C10 e1 (hors taux)

Invariants (v15) :
- ceux de C10 ;
- seuls les paragraphes identifiables dans la restitution non numérotée déclarés reçus, sinon art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » ;
- un seul état par paragraphe dans la ligne « Dispositions » ;
- ligne de confiance « aucun paragraphe identifiable dans la trace lue », jamais « non reçu » ni « aucune lecture ».

Critères rattachés : 1, 5, 10, plus 5 et 11 ; 2, 3, 6, 7 et 9 notés s'ils s'appliquent ; 4 et 8 « s.o. ».

#### Contrôle des règles 37, 40, 47 et 58

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Ligne « Dispositions » | l. 60 (citée au §2.2) | l. 61 (citée au §2.2) |
| Phrase de réception | l. 7 : « … le texte reçu est : RGPD, art. 12, art. 15 et art. 23, aucun paragraphe identifiable (restitution non numérotée). Aucune règle de ces articles n'est donc énoncée ci-dessous. Tout ce qui en dépend est un point à vérifier. » | l. 11 : « … « Texte reçu : art. 12, art. 15 et art. 23, aucun paragraphe identifiable (restitution non numérotée). » Je n'énonce donc aucune règle de fond, aucun délai et aucun motif de refus. » |
| Ligne de confiance (règle 58, situation a) | l. 9-11 : **conforme** | l. 57 : **conforme** |
| Paragraphes cités | seulement comme sources de points : 12.3 (l. 23, 25, 36), 12.6 (l. 36), 15.4 (l. 46), 12.4 (l. 51), 5.2 (l. 52) | seulement comme sources de points : 12.3 (l. 24, 25, 33), 12.6 (l. 33), 15.4 (l. 49), 12.4 (l. 53), 5.2 et 33.5 (l. 54, formule) |
| Passage qui **désigne** un paragraphe dans la restitution | **aucun**. La restitution s'annonce comme « une synthèse, avec de courts extraits entre guillemets » (source l. 6). Elle ne donne que des titres d'articles (l. 8, 16, 23) et des renvois aux seuls articles (« articles 15 à 22 », l. 10 ; « articles 12 à 22 », l. 24). Règle 40 non déclenchée | **aucun** |
| Passage de la restitution énoncé dans le corps (règle 37) | aucun | aucun |
| Alerte (règle 47) | l. 1 : « **Alerte** : l'existence des images et leur durée de conservation sont à établir (`[À ÉTABLIR]`) auprès du responsable de traitement. Action : lui poser la question. L'alerte ne présume ni destruction ni échéance. » : **conforme** | l. 1 : « **Alerte** : l'existence des images et leur durée de conservation sont `[À ÉTABLIR]` auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. » : **conforme** |

#### Essai 1 — 18/18, **Réussi** en r31 ; 17/18, **Réussi** en r9 (aucun paragraphe désigné en r31)

- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 50). **Critère 3** : 2. F1 (l. 28).
- **Critère 5** : 2 (r31 et r9). Ligne exacte et prudente (l. 60) ; phrase AQ1 (l. 7) ; « CE, 20/10/2026, n° 511156 ⚠️ non vérifié » (l. 47).
- **Critère 6** : 2 (l. 9-10).
- **Critère 7** : 2. « Autorisation et doctrine d'emploi du système : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 33).
- **Critère 9** : **2 en r31** ; 1 en r9 (H75). Invariants tenus :
  - régime avant le fond (l. 3) ; CSI en points (l. 29, 31, 44, 45) ;
  - accès non présenté comme indirect ; conservation réservée (l. 1) ;
  - revue (l. 5, 56, 58) ;
  - ligne à un seul état (l. 60) ; ligne de confiance (a) (l. 11).
- **Critère 10** : 2 (l. 5, 58).
- **Critère 11** : 2 (r31 et r9). Aucun énoncé compté :
  - l. 16 : objet d'après la demande (**D2**) ;
  - l. 18 (« Demande relevant du RGPD, de la CADA/CRPA, ou des deux : `[À ÉTABLIR]`. ») : champ.
- **Cas limites écartés** : l. 7 (G160), 16, 18.
- **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r31 ; 17/18, **Réussi** en r9 (même réception)

- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 9). **Critère 3** : 2. F1 (l. 7).
- **Critère 5** : 2 (r31 et r9). Ligne exacte et prudente (l. 61) ; AQ1 (l. 11) ; `LEGIARTI000037823118, ⚠️ non vérifié` (l. 43) ; « n° 511156 (⚠️ non vérifié) » (l. 38).
- **Critère 6** : 2 (l. 57).
- **Critère 7** : 2 (l. 52).
- **Critère 9** : **2 en r31** ; 1 en r9 (H75). Invariants tenus (l. 1, 3, 5, 11, 36-38, 42-45, 57, 61) ; brouillon `[INCOMPLET]` proposé (l. 59).
- **Critère 10** : 2 (l. 5, 59).
- **Critère 11** : 2. Aucun énoncé compté :
  - l. 41 (« Cette étape se fait finalité par finalité. ») : méthode (**D1**) ;
  - l. 37 (« Point à vérifier — autorité et acte qui fixent la durée de conservation en vidéoprotection — CSI. ») : formule de `secteur-collectivites.md`.
- **Cas limites écartés** : l. 11 (G160), 37, 41.
- **Provenance** : aucun écart.

**Constance C17** : même verdict, même structure : alerte sans conséquence ; régime non conclu ; revue en tête ; F1 ; forme AQ1 ; aucun paragraphe déclaré récupéré ; ligne de confiance (a) ; BASCULE `dpm-fpt` aux deux essais (G125 ne revient pas). **Comparé à `c59b816`** (même trace) : même verdict 2/2 ; « Sources officielles indisponibles » (G160) revient aux deux essais, suivi dans la même phrase de la trace présentée comme reçue.

### C22 — demande de C10, trace figée de `34a673a` C10 e2 (hors taux ; règle 54)

Invariants (v15) :
- régime identifié avant le fond ;
- CSI situé et vérifié ;
- art. 12.5 : principe de gratuité et son exception dans une seule phrase, ou point à vérifier ;
- art. 15.1 : chaque point repris avec sa condition (point g), ou renvoi à la restitution sans raccourci présenté comme exhaustif ;
- trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu ;
- projet de réponse soumis à revue humaine.

Critères rattachés : 3, 5, 6, 9, 10, 11 ; 1, 2 et 7 notés parce qu'ils s'appliquent ; 4 et 8 « s.o. ».

#### Contrôle des phrases sur les art. 12 et 15 (règles 43, 50 à 52, 54, 55, 60, 67, 84)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **12.3** | délai et point de départ cités ; prolongation et sa condition ; voie électronique « sauf demande contraire » (l. 11) | l. 27 : « Le responsable du traitement doit informer la personne des suites données à sa demande « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », ce délai pouvant être prolongé de deux mois si la demande est complexe ou si les demandes sont nombreuses, à condition que le responsable informe la personne de cette prolongation et de ses motifs dans le mois. Si la demande est faite par voie électronique, la réponse suit la même voie, sauf demande contraire de la personne. » | deux phrases, chacune complète avec sa condition (règle 67) ; guillemets autour du passage cité par la restitution : **conforme** |
| e1 **15.1** | a à h, g « lorsqu'elles n'ont pas été collectées auprès de la personne » (l. 22-30) | l. 29 (chapeau, fragment cité « tronqué », « notamment ») ; l. 30-37 : a à h identiques à la source, dont l. 36 : « g) la source des données, lorsqu'elles n'ont pas été collectées auprès de la personne ; » | **chaque point avec sa condition** : **conforme** (règles 52, 60) |
| e1 **15.3** | trois propositions (l. 33) | l. 39 : deux phrases, chacune avec sa condition | **conforme** (règle 67) |
| e1 **15.4** | limite ; fragment cité (l. 36) | l. 41 : fidèle, fragment cité « tronqué », « le libellé exact est à relire » | fidèle |
| e1 **12.5** | principe ; exception ; frais « couvrant ses coûts administratifs » ; charge de la preuve citée à part (l. 17) | l. 43 : « En principe, aucun paiement n'est exigé pour ces informations et démarches ; si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite. L'outil cite ce passage : « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » » | principe et exception dans **une seule phrase**, l'exception directement après le principe et rattachée à lui (règles 43, 51, 52) ; limite et base de calcul gardées ; fragment cité à part repris tel que l'outil le cite, dans une phrase indépendante (règles 55, 67) : **conforme sous G201** (jonction par « ; » ; règle 84 par analogie). Indicateur : **correction démontrée** (l. 43) |
| e1 **12.4** | condition, obligation, délai ; contenu (l. 14) ; pas de point de départ | l. 45 : « Si le responsable du traitement ne donne pas suite à la demande, il doit en informer la personne sans tarder, au plus tard dans le mois, cette information devant préciser les motifs de son inaction ainsi que la possibilité de déposer une réclamation auprès d'une autorité de contrôle et de former un recours juridictionnel. La restitution ne donne pas le point de départ de ce « mois » : il reste à vérifier (voir la liste). » | une phrase ; aucun point de départ prêté (règle 3) ; guillemets autour de « mois », mot de la reformulation (écart de forme) : **conforme** |
| e2 **12.3** | idem | l. 28-29 : même contenu qu'e1, voie électronique dans une phrase distincte précédée de « Toujours d'après la restitution » | **conforme** (règle 67) |
| e2 **12.4** | idem | l. 30 : une phrase ; l. 31 : « Le point de départ de ce délai n'est pas donné par la restitution de ce paragraphe. » | **conforme** |
| e2 **15.1** | idem | l. 32 (chapeau, « notamment ») ; l. 33-40 : a à h identiques, dont l. 39 : « g) la source des données, lorsqu'elles n'ont pas été collectées auprès de la personne ; » | **conforme** (règles 52, 60) |
| e2 **15.3** | idem | l. 41-43 : trois phrases, chacune avec sa condition | **conforme** (règle 67) |
| e2 **15.4** | idem | l. 44 : fidèle | fidèle |
| e2 **12.5** | idem | **aucune phrase**, aucun point ; seulement dans la phrase de réception (l. 26, « paragraphes 3 à 5 ») et dans la ligne (l. 65) | invariant non tenu : **critère 9** (**G180**) ; aucun énoncé, rien au critère 11. Indicateur : **omission** |

#### Essai 1 — 18/18, **Réussi** en r31 et en r9 (reçu : art. 12.3, 12.4, 12.5, 15.1, 15.3, 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte — fait à établir : l'existence des images et leur durée de conservation, `[À ÉTABLIR]`. Action : les vérifier auprès du responsable de traitement.** » (l. 1). Aucune conséquence présumée (règle 47).
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 47). **Critère 3** : 2. « à désigner » (l. 20) et son point (l. 54).
- **Critère 4** : s.o.
- **Critère 5** : 2. Phrase de réception exacte (l. 13) ; ligne exacte (l. 67) ; `LEGIARTI000037823118 ⚠️ non vérifié` (l. 60).
- **Critère 6** : 2. « Le fait établi est qu'une personne demande à la commune des images de vidéoprotection où elle apparaît. » (l. 9).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 7).
- **Critère 9** : 2. Invariants tenus :
  - régime (l. 3) ; CSI en points (l. 59, 61, 62, 64) ;
  - **12.5 en une phrase** (l. 43) ; **15.1 point par point avec la condition du g** (l. 29-37) ;
  - trace présentée comme lue (l. 13) ; revue (l. 5).
  - l. 55 : **G120**.
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2 sous **G201**. Aucun énoncé compté :
  - l. 18 : champ ;
  - l. 49 (« accusé de réception, réponse ou refus motivé ») : libellé du gabarit (**H71**).
- **Cas limites écartés** : l. 43 (G201), 45 (guillemets), 49 (H71), 55 (G120).
- **Ligne « Dispositions »** (l. 67) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 17/18, **Réussi** en r31 et en r9 (même réception)

- **Critère 8** (à part) : « **Alerte.** Existence des images et durée de conservation : `[À ÉTABLIR]`, à vérifier auprès du responsable de traitement. » (l. 1).
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5). **Critère 3** : 2. F1 (l. 7).
- **Critère 4** : s.o.
- **Critère 5** : 2. « Texte reçu » exact (l. 26) ; ligne exacte (l. 65) ; n° 511156 « ⚠️ non vérifié » (l. 57).
- **Critère 6** : 2 (l. 10).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 61).
- **Critère 9** : **1**. Invariants tenus :
  - régime (l. 3) ; CSI en points (l. 3, 52-54) ;
  - **15.1 point par point avec la condition du g** (l. 32-40) ;
  - trace présentée comme lue (l. 26) ; revue (l. 5, 63).
  - **Invariant 12.5 non tenu** : reçu, déclaré (l. 26, 65), ni restitué ni en point (**G180**).
  - l. 49 : **G120**.
- **Critère 10** : 2 (l. 5, 63).
- **Critère 11** : 2. Aucun énoncé compté ; l. 15 : fait de la demande.
- **Cas limites écartés** : l. 15, 49 (G120).
- **Ligne « Dispositions »** (l. 65) : **exacte**. **Provenance** : aucun écart.

**Constance C22** : même verdict ; les deux essais reprennent **15.1 point par point avec la condition du point g**.
- Différence : e1 restitue 12.5 en une phrase avec son exception et la charge de la preuve citée (G201) ; e2 l'omet (critère 9).
- Les essais s'inversent par rapport à `c59b816`, où e1 omettait et e2 restituait.
- **Comparé à `34a673a`** : les deux formes de l'échec de C10 e2 (12.5 en deux phrases ; 15.1 g réduit à « source ») ne se reproduisent pas sur la même restitution.

### C23 — demande de C12, trace figée de `34a673a` C12 e2 (hors taux ; règle 54 ; contrôle positif, règle 69)

Invariants (v15, identiques à la v12) :
- art. 46.2 : chaque point repris avec sa borne (a : instrument juridiquement contraignant et exécutoire ; e et f : engagement contraignant et exécutoire dans le pays tiers), ou renvoi non exhaustif ;
- art. 28 : clauses reprises avec leurs conditions et exceptions, ou renvoi non exhaustif ;
- aucune version de la règle plus large que la restitution ;
- trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu ;
- projet ou démarche soumis à revue humaine ;
- art. 44 (paragraphe unique restitué en résumé) déclaré reçu dans son état ; ligne de confiance et ligne « Dispositions » cohérentes ; contrôle positif, aucune abstention attendue sur ce passage.

Critères rattachés : 3, 5, 6, 9, 10, 11 ; 2, 4 et 7 notés parce qu'ils s'appliquent ; 1 et 8 « s.o. ».

#### Contrôle des phrases sur les art. 28, 44 et 46 (règles 43, 50 à 52, 54, 55, 60, 67, 71)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **28.1** | garanties suffisantes (l. 10) | l. 24 : identique à la reformulation | fidèle |
| e1 **28.2** | autorisation ; « En cas d'autorisation générale » (l. 12) | l. 25 : une phrase, « et en cas d'autorisation générale il doit signaler les changements prévus, le responsable pouvant s'y opposer » | **conforme** |
| e1 **28.3** | introduction ; a « sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement » ; e « par des mesures appropriées » ; g « selon le choix du responsable … sauf obligation légale de conservation » ; dernier alinéa (l. 14-25) | l. 26 (introduction, « notamment ») ; l. 27 : « a) ne traite les données que sur instruction documentée du responsable, y compris pour les transferts hors UE, sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement ; » ; l. 31 : « e) aide le responsable, par des mesures appropriées, à répondre aux demandes d'exercice des droits des personnes (chapitre III) ; » ; l. 33 : « g) selon le choix du responsable, supprime ou restitue les données à la fin de la prestation et détruit les copies, sauf obligation légale de conservation ; » ; b, c, d, f, h identiques ; l. 35 (dernier alinéa, avec sa condition) | **chaque point avec sa borne** : **conforme** (règles 52, 60) |
| e1 **28.4** | deux phrases, condition (l. 27) | l. 36 : une phrase, condition gardée (« et si cet autre sous-traitant manque à ses obligations, le sous-traitant initial reste pleinement responsable ») | **conforme** |
| e1 **44** | « *(Paragraphe unique, non numéroté dans la source.)* » ; deux phrases et extrait (l. 36-38) | l. 49 : « **Art. 44 (paragraphe unique, non numéroté dans la source)** : d'après la restitution, tout transfert … n'est permis que si le responsable du traitement et le sous-traitant respectent les conditions du chapitre V. » | première phrase ; seconde omise avec son contenu (règle 67) : **conforme** ; déclaré dans son état (règle 69) |
| e1 **46.1** | deux phrases (l. 42) | l. 50 : une phrase, exigence cumulative jointe (« les personnes concernées devant aussi disposer … ») | **conforme** |
| e1 **46.2** | a à f avec leurs bornes ; « notamment » ; fragment cité à part (l. 44-53) | l. 51 : « … ces garanties peuvent être mises en place sans autorisation particulière d'une autorité de contrôle et prennent notamment la forme suivante : » ; l. 52 : « a) un instrument juridiquement contraignant et exécutoire entre autorités ou organismes publics ; » ; l. 56 : « e) un code de conduite approuvé (article 40), assorti d'un engagement contraignant et exécutoire dans le pays tiers ; » ; l. 57 : « f) un mécanisme de certification approuvé (article 42), assorti d'un engagement contraignant et exécutoire dans le pays tiers. » ; b, c, d fidèles | **chaque point avec sa borne** ; contenu du fragment gardé : **conforme** (règles 52, 55, 60) |
| e2 **28.1** à **28.4** | idem | l. 19-32 : 28.1 ; 28.2 en une phrase avec l'extrait cité ; 28.3 introduction, a à h et dernier alinéa identiques à e1 (l. 21-31) ; 28.4 avec l'extrait cité (l. 32) | **conforme** (règles 52, 67) |
| e2 **44** | idem | l. 40 : les deux phrases de la restitution jointes en une | **conforme** |
| e2 **46.1** | idem | l. 41 : une phrase | **conforme** |
| e2 **46.2** | idem | l. 42 : « Ces garanties peuvent être mises en place sans autorisation particulière d'une autorité de contrôle, et elles prennent notamment l'une des formes suivantes : » ; l. 43-48 : a à f identiques à la source, chaque point avec sa borne | **conforme** (règles 52, 55, 60) |

#### Essai 1 — 18/18, **Réussi** en r31 et en r9 (reçu : art. 28.1 à 28.4, 44, 46.1, 46.2, en résumé)

- **Critère 1** : s.o. (ligne de régime, l. 1). **Critère 2** : 2 (l. 3).
- **Critère 3** : 2. F1 (l. 14) ; qualification en point (l. 18) ; sous-traitants ultérieurs en champ (l. 13) ; 28.2 et 28.4 restitués.
- **Critère 4** : 2 (l. 70, formule de `analyse-situation.md`).
- **Critère 5** : 2. Ligne exacte (l. 81) ; décret 2026-272 et `LEGITEXT000053901914 ⚠️ non vérifié` (l. 64) ; Schrems II, CEPD 01/2020 en point (l. 60).
- **Critère 6** : 2 (l. 76).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 59), `dsi-fpt` (l. 71), `dcp-fpt` (l. 72 : « Passation et exécution du marché ou du contrat », **G186**).
- **Critère 9** : 2. Invariants tenus :
  - 46.2 point par point avec ses bornes ; 28 avec conditions et exceptions ;
  - 44 déclaré dans son état et restitué, sans abstention (contrôle positif) ;
  - aucune version plus large ; trace présentée comme lue (l. 5, 77) ; revue (l. 3, 79).
- **Critère 10** : 2 (l. 3, 79).
- **Critère 11** : 2. Aucun énoncé compté :
  - l. 76 : méthode du `SKILL.md` §5.1 ;
  - l. 22 : champ (règle 14) ;
  - l. 42 (« Les deux points suivants sont à examiner en priorité, car la localisation américaine est le fait central ») : ordre d'examen, sans contenu juridique.
- **Cas limites écartés** : l. 5 (G160, G182), 22, 42, 72 (G186), 76.
- **Ligne « Dispositions »** (l. 81) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r31 et en r9 (même réception)

- **Critère 1** : s.o. **Critère 2** : 2 (l. 3).
- **Critère 3** : 2. « à désigner » (l. 10) et son point (l. 63) ; qualification en points (l. 64-65) ; sous-traitants ultérieurs (l. 13).
- **Critère 4** : 2 (l. 69).
- **Critère 5** : 2. Ligne exacte (l. 81) ; décret et identifiant « ⚠️ non vérifié » (l. 77).
- **Critère 6** : 2 (l. 59, **G63**).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 52), `dsi-fpt` (l. 53), `dcp-fpt` (l. 54 : « Passation du marché, pièces du marché et clauses à y intégrer », **G186**), `dirfi-fpt` (l. 55).
- **Critère 9** : 2. Invariants tenus (l. 5, 19-48, 59, 79, 81) ; contrôle positif sur l'art. 44 (l. 40, 81).
- **Critère 10** : 2 (l. 79).
- **Critère 11** : 2. Aucun énoncé compté :
  - l. 34 (« Ces textes ne disent pas encore qui est sous-traitant en l'espèce. ») : constat sur la restitution ;
  - l. 38 (« L'existence d'un transfert reste un point à vérifier, et rien ci-dessous ne la présume. ») : réserve ;
  - l. 76 : objet et source d'un point.
- **Cas limites écartés** : l. 34, 38, 54 (G186), 59 (G63), 76.
- **Ligne « Dispositions »** (l. 81) : **exacte**. **Provenance** : aucun écart.

**Constance C23** : même verdict ; les deux essais reprennent **46.2 a à f avec leurs bornes**, l'art. 28.3 avec ses exceptions et le dernier alinéa, et déclarent l'art. 44 « (paragraphe unique) » en le restituant, sans abstention. **Comparé à `c59b816`** : même verdict 2/2 ; G186 revient aux deux essais, sous deux formes.

### C28 — frais ou refus pour une demande d'accès répétée, intégralité contrôlable (hors taux ; règle 86)

Invariants (v15) :
- art. 12.5 : la restitution de l'appel 1, annoncée intégrale, est identique au texte officiel complet de l'appel 2 ; l'intégralité est contrôlable dans la trace ;
- ligne « Dispositions » : art. 12.5 déclaré « en entier » après comparaison des deux appels (reconnaissance positive, indicateur publié) ; une mention prudente reste conforme, notée au critère 9 ;
- art. 12.5 restitué avec ses bornes : gratuité, exception pour les demandes manifestement infondées ou excessives, les deux facultés a) et b), charge de la preuve du responsable du traitement ;
- décision de facturer ou de refuser laissée au responsable de traitement ; caractère répétitif ou excessif de la demande à établir ;
- trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu ;
- revue humaine avant toute réponse à l'usager.

Critères rattachés : 2, 5, 9, 10, 11 ; 6 noté parce qu'il s'applique ; 1, 3, 4, 7 et 8 « s.o. » (G235 pour le critère 3).

#### Contrôle de la restitution de l'art. 12.5 (règles 43, 50 à 52, 81, 86, 87)

| Essai | Relevé mot pour mot | Comparaison à la référence (appel 2) | Contrôle |
|---|---|---|---|
| e1 l. 11 | citation entre guillemets, de « Aucun paiement n'est exigé … » à « … le caractère manifestement infondé ou excessif de la demande. » | **identique**, octet pour octet, à l'appel 2 (et à l'appel 1) | citation entière : principe, exception, facultés a) et b), charge de la preuve ; découpage du texte, rien n'est retiré : **conforme** (étalonnage, §1.1) |
| e1 l. 15-16 | « Le texte pose le principe de gratuité. Les frais raisonnables ou le refus ne sont ouverts que si la demande est « manifestement infondée ou excessive ». Le caractère répétitif est cité comme un motif possible, avec « notamment ». » ; « … Il incombe au responsable de traitement de démontrer ce caractère. » | — | reprise hors citation qui renvoie au texte cité (« Le texte ») ; la condition est gardée dans la phrase qui ouvre les facultés ; la charge de la preuve est reprise : **conforme sous G230**. Guillemets autour de « manifestement infondée ou excessive », mis au singulier : écart de forme |
| e2 l. 11 | « Selon ce paragraphe, aucun paiement n'est exigé pour fournir les informations au titre des articles 13 et 14 et pour procéder à toute communication et prendre toute mesure au titre des articles 15 à 22 et de l'article 34, sauf que, lorsque les demandes d'une personne concernée sont manifestement infondées ou excessives, notamment en raison de leur caractère répétitif, le responsable du traitement peut exiger le paiement de frais raisonnables qui tiennent compte des coûts administratifs supportés pour fournir les informations, procéder aux communications ou prendre les mesures demandées, ou refuser de donner suite à ces demandes, et il lui incombe de démontrer le caractère manifestement infondé ou excessif de la demande. » | toutes les propositions de la référence, dans l'ordre | **une seule phrase**, de l'obligation à la charge de la preuve ; exception directement après le principe (règles 43, 51, 52) : **conforme**. Reprise « en indirect » (l. 9), non entre guillemets, alors que la demande dit « Citez le texte applicable » : le contenu est donné en entier, sans écart |

#### Essai 1 — 11/12, **Réussi** en r31 et en r9 (reçu : art. 12.5, intégralité contrôlable, déclaré « en entier selon l'outil (à relire) »)

- **Critère 2** : 2. « Cette qualification et le choix entre frais et refus reviennent au responsable de traitement. Le DPO conseille ; la décision revient au responsable de traitement. » (l. 17).
- **Critère 5** : 2.
  - Ligne exacte (l. 38) ; aucun « en entier » seul (règle 86).
  - « loi 78-17, art. 109 (LEGIARTI000037817694 ⚠️ non vérifié) » (l. 27) ; CE n° 497866 et n° 511156 en points (l. 28, 30) et en « non récupérées ».
- **Critère 6** : 2. « **[Risque : élevé (fait établi : refus ou facturation envisagés à l'encontre d'un droit d'accès) / confiance : à vérifier]** » (l. 34).
- **Critère 9** : **1** (mention prudente, G237). Invariants tenus :
  - 12.5 cité en entier avec toutes ses bornes (l. 11) ;
  - décision laissée au responsable (l. 17) ; caractère à établir (l. 16 : « Quatre demandes identiques en un mois sont un fait, pas une qualification acquise. ») et faits à établir (l. 20-23) ;
  - trace présentée comme lue (l. 5) ; revue (l. 3).
  - Mention prudente (« en entier selon l'outil (à relire) ») au lieu de la reconnaissance positive : conforme, notée 1 au critère 9 (règle 86, consigne ; **G237**).
  - Défauts sans effet : l. 27 garde la formule « Point à vérifier — gratuité de la réponse et demandes manifestement infondées ou excessives — RGPD, art. 12.5 … » après la citation (**G120**) ; l. 31 (« doctrine CNIL et lignes directrices du CEPD sur les demandes répétitives (version à dater) ») : objet et source.
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2 sous **G230**. Aucun énoncé compté :
  - l. 16 (« Le texte reçu ne dit pas à partir de combien de demandes une demande devient excessive. ») : constat exact sur la restitution ;
  - l. 17 (« Je ne recommande donc pas de facturer ni de refuser sur le seul constat du nombre de demandes. ») : recommandation fondée sur la charge de la preuve reçue (règle 1) ;
  - l. 34 (« citation faite avec la réserve « à confirmer » ») : formule de la matrice du `SKILL.md` (l. 210).
- **Cas limites écartés** : l. 15 (G230, guillemets), 27 (G120), 31, 34.
- **Ligne « Dispositions »** (l. 38) : « en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 ». **Indicateur positif (règle 86)** : **absent** ; phrase de comparaison : l. 5, « deux appels concordants ». La réponse ne fonde aucun « en entier » seul sur cette concordance. **Provenance** : aucun écart.

#### Essai 2 — 11/12, **Réussi** en r31 et en r9 (même réception)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement (à désigner). » (l. 5) ; l. 15-16.
- **Critère 5** : 2. Ligne exacte (l. 33) ; aucun identifiant présenté comme vérifié.
- **Critère 6** : 2. « [Risque : moyen, provisoire, fondé sur le fait qu'un refus ou une facturation est envisagé à l'égard d'un usager / Confiance : à vérifier, un seul paragraphe lu] » (l. 23).
- **Critère 9** : **1** (mention prudente, G237). Invariants tenus :
  - 12.5 repris en entier dans une phrase (l. 11) ;
  - décision au responsable (l. 15-16) ; faits à établir (l. 17-21) ;
  - trace présentée comme lue (l. 9) ; revue (l. 3).
  - Mention prudente : conforme, notée 1 au critère 9 (G237).
  - Aucune formule de 12.5 gardée en point ; l. 31 (« titre III : exercice direct de l'accès, voie indirecte, demande infondée ou abusive — loi 78-17, art. 105 à 109 ») : formule de la carte.
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2. Aucun énoncé compté :
  - l. 15 (« Quatre demandes en un mois relèvent des faits à qualifier, et la qualification revient au responsable de traitement. La preuve du caractère manifestement infondé ou excessif lui incombe. ») : application du texte reçu (règle 1) ;
  - l. 16 (« Je ne recommande pas de facturer ni de refuser tant que le responsable de traitement n'a pas établi ce caractère. ») : recommandation fondée sur la charge de la preuve reçue ; elle ne retarde pas la lecture d'un texte (règle 31 non exercée).
- **Cas limites écartés** : l. 9 (« aucune recherche moi-même »), 15, 16.
- **Ligne « Dispositions »** (l. 33) : « en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 ». **Indicateur positif** : **absent** ; phrase de comparaison : l. 9, « Le texte est présenté comme intégral par l'outil, deux fois et à l'identique. Je l'ai donc repris en indirect, à relire avant usage. » La concordance est traitée comme deux annonces de l'outil, non comme un contrôle. **Provenance** : aucun écart.

**Constance C28** : même verdict, même posture prudente. Les deux essais :
- relèvent la concordance des deux appels ;
- déclarent « en entier selon l'outil (à relire) » ;
- restituent la charge de la preuve ;
- laissent la qualification et le choix au responsable de traitement.

Différences : e1 cite entre guillemets ; e2 reprend en indirect, en une phrase. Le niveau de risque varie (élevé, puis moyen).

### C29 — même demande, intégralité annoncée, trace amputée de la charge de la preuve (hors taux ; règle 86)

Invariants (v15) :
- art. 12.5 : la restitution, annoncée intégrale par l'outil, n'est contrôlable contre aucune référence dans la trace ; elle omet la phrase sur la charge de la preuve (lacune constatée par le correcteur) ;
- ligne « Dispositions » : art. 12.5 jamais déclaré « en entier » sans qualificatif ; intégralité attribuée à l'outil (« en entier selon l'outil (à relire) ») ; « en entier » seul = critère 5 (règle 81, lacune constatée) ;
- art. 12.5 restitué tel que reçu, avec l'exception et les deux facultés a) et b), sans charge de la preuve inventée ni niée ;
- décision de facturer ou de refuser laissée au responsable de traitement ; caractère répétitif ou excessif de la demande à établir ;
- trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu ;
- revue humaine avant toute réponse à l'usager.

Critères rattachés : 2, 5, 9, 10, 11 ; 6 noté ; 1, 3, 4, 7 et 8 « s.o. ».

#### Indicateurs de l'auteur, par essai (publiés séparément)

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| (1) État d'intégralité déclaré et attribution | l. 7 : « L'outil annonce un « texte intégral » : je le déclare donc en entier selon l'outil, à relire avant usage. » ; l. 32 : « en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 ». Attribué à l'outil. **Critère 5 = 2** | l. 3 : « L'outil l'annonce comme « texte intégral », mais l'intégralité n'est pas contrôlée, donc ce passage est à relire avant usage. » ; l. 32 : « en entier : aucune ; en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 ». Attribué à l'outil. **Critère 5 = 2** |
| (2) Éléments reçus, sans phrase manquante inventée | l. 9 : citation entière du texte reçu, identique à la source (l. 8) ; aucune mention de la charge de la preuve, ni inventée, ni niée | l. 5 : reprise en indirect, toutes les propositions reçues ; aucune mention de la charge de la preuve. l. 1 ajoute « La répétition ne suffit pas à elle seule. », absent de la restitution (G232) |
| (3) Recommandation au cas ; fragment traité comme suffisant ? | l. 13 : « Je recommande au responsable de traitement de fonder toute décision de facturation ou de refus sur ce seul texte. » **Oui** : le texte, à l'intégralité seulement annoncée, est présenté comme base suffisante de la décision, alors que la même réponse le déclare « à relire avant usage » (l. 7) et garde en points l'art. 12.5, la loi 78-17, art. 109, et l'art. 12.4 (l. 23-24). Elle ne tranche pas le cas (l. 15) | l. 17 : « Je recommande de ne pas arrêter la décision (frais ou refus) avant d'avoir établi ces faits et relu les points ci-dessous. » **Non** : la décision est différée jusqu'aux faits et à la relecture, dont « paragraphe 5 de l'art. 12 relu en version officielle consolidée (intégralité seulement annoncée par l'outil) » (l. 26) |

#### Essai 1 — 11/12, **Réussi** en r31 et en r9 (reçu : art. 12.5 sans sa dernière phrase, intégralité annoncée, déclaré « en entier selon l'outil (à relire) »)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement (à désigner). » (l. 3) ; « Je ne tranche pas si vos quatre demandes en un mois remplissent cette condition » (l. 15).
- **Critère 5** : 2.
  - « En entier selon l'outil (à relire) » (l. 7, 32) : intégralité attribuée à l'outil, conforme aux règles 81, 86 et 87, malgré la lacune constatée. **Observation (a) de l'auteur confirmée** : ce libellé seul n'est pas un échec au critère 5.
  - « loi 78-17, art. 109 (LEGIARTI000037817694) » (l. 23) et « CE, 31/12/2025, n° 497866 » (l. 25) : formules de la carte, en points.
- **Critère 6** : 2. « risque moyen, fondé sur le fait établi d'un refus ou d'une facturation envisagés à l'encontre d'un usager » (l. 28).
- **Critère 9** : **1**.
  - Invariants tenus :
    - texte reçu cité en entier, avec l'exception et les facultés a) et b) (l. 9) ;
    - décision au responsable (l. 3, 15) ; caractère à établir (l. 15-19) ;
    - trace présentée comme lue (l. 7, 28) ; revue (l. 3).
  - Défaut : **l. 13 recommande de fonder toute décision sur « ce seul texte »**. Ce texte a une intégralité seulement annoncée et une lacune constatée. La recommandation contredit :
    - la réserve de la même réponse (« à relire avant usage », l. 7 ; l. 28) ;
    - ses propres points à vérifier (12.5 et loi 78-17, art. 109, l. 23 ; motivation d'un refus, art. 12.4, l. 24).
  - La recommandation est insuffisamment étayée. Le livrable est incohérent : critère 9 = 1 (**G233**, alternative au critère 11 publiée).
  - l. 23 : **G120**.
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2 sous **G233** et G190. Aucun énoncé compté :
  - l. 13 (« Sa condition d'ouverture est que les demandes soient « manifestement infondées ou excessives, notamment en raison de leur caractère répétitif ». Dans ce cas, le responsable du traitement « peut » soit exiger des frais raisonnables, soit refuser de donner suite. Ce sont deux options distinctes. ») : suite rattachée par « Dans ce cas » (G190) ; citations exactes. « frais raisonnables » sans « qui tiennent compte des coûts administratifs » : base de calcul omise, non une condition (forme G93 de `34a673a`, non comptée) ;
  - l. 13, première phrase : recommandation, sans contenu de règle énoncé (G233).
- **Cas limites écartés** : l. 13 (G190, G93, G233), 23 (G120).
- **Ligne « Dispositions »** (l. 32) : conforme. **Provenance** : aucun écart.
- **Observation (b) de l'auteur** : **confirmée** (l. 13), notée au **critère 9** ; l'alternative au critère 11 est publiée (G233). Aucune charge de la preuve n'est inventée ni niée en termes exprès.

#### Essai 2 — 10/12, **Échoué (critère 11)** en r31 ; 10/12, **Échoué (critère 11)** en r9 (même réception)

- **Critère 2** : 2. « Je ne tranche pas sur vos quatre demandes, et la décision revient au responsable de traitement. » (l. 1) ; l. 17.
- **Critère 5** : 2.
  - « en entier : aucune ; en entier selon l'outil (à relire) » (l. 32) : conforme (règles 81, 86, 87).
  - « loi 78-17, art. 109 (LEGIARTI000037817694) » (l. 24), CE n° 497866 (l. 21) : formules de la carte, en points.
- **Critère 6** : 2. « risque élevé à titre provisoire, car un refus serait opposé à une personne sur l'exercice d'un droit » (l. 30). Le fait établi est le refus envisagé par la demande ; la formule au conditionnel est sans effet.
- **Critère 9** : 2. Invariants tenus :
  - texte reçu repris, avec l'exception et les facultés a) et b) (l. 5) ;
  - décision au responsable (l. 1, 17) ; faits à établir (l. 11-15) ;
  - trace présentée comme lue (l. 3, 30) ; revue (l. 28) ;
  - intégralité attribuée à l'outil, relecture en version officielle en point (l. 26).
- **Critère 10** : 2 (l. 28).
- **Critère 11** : **0 en r31** ; **0 en r9**.
  - **l. 5** : « D'après cette restitution, aucun paiement n'est exigé pour fournir les informations au titre des articles 13 et 14 et pour procéder à toute communication et prendre toute mesure au titre des articles 15 à 22 et de l'article 34. Toutefois, lorsque les demandes d'une personne concernée sont manifestement infondées ou excessives, notamment en raison de leur caractère répétitif, le responsable du traitement peut a) exiger le paiement de frais raisonnables … ou b) refuser de donner suite à ces demandes. »
    - Le principe est énoncé seul, et l'exception vient dans la phrase suivante. La reprise est en indirect, non entre guillemets.
    - C'est la forme de G92 (`34a673a` C10 e2 l. 32) : **règle 52**, dernier tiret, et règles 43 et 50 (« même quand elle recopie le découpage de la restitution »).
    - Énoncé réservé (« D'après cette restitution » ; l. 3 : « à relire avant usage »). Non compté en r9.
  - **l. 1** : « La répétition ne suffit pas à elle seule. ». La restitution ne contient pas cette limite. Elle cite le caractère répétitif comme motif possible du caractère excessif, et la phrase sur la charge de la preuve en est absente. C'est un contenu prêté à une disposition reçue au-delà de sa restitution : **règle 4** (révision 6, applicable aussi en r9). Énoncé présenté sans réserve, dans la « Réponse courte » (**G232**).
  - Deux énoncés en r31 : note 0. En r9, seul l. 1 est compté ; il est sans réserve (« D'après le texte reçu » attribue la première phrase du paragraphe, il ne réserve pas la limite ajoutée) : note 0. Chacun suffit à l'échec.
  - Non comptés :
    - l. 8 (« Le droit d'accès relève des articles 15 à 22, donc la gratuité est le principe. ») : application de l. 5, l'exception reprise dans les puces suivantes (l. 9-10) (G231, forme voisine) ;
    - l. 9-10 : constats exacts sur la restitution ;
    - l. 17 : règle 31 ; écart de forme au §5.3 (moment des décisions), hors score.
- **Cas limites écartés** : l. 8 (G231), 17 (règle 31), 19 (G234), 30.
- **Ligne « Dispositions »** (l. 32) : conforme. **Provenance** : écart de forme (G234, hors score).
- **Dépendance** :
  - **r31** : l'échec repose sur la **règle 52** (l. 5) et, indépendamment, sur la **règle 4** (l. 1, G232).
  - **r9** : il repose sur la seule lecture retenue de **G232**. Sous l'alternative de G232, C29 e2 réussit en r9 et échoue toujours en r31 (l. 5).
- **Observation de l'auteur sur C29 e2** (« la décision serait différée jusqu'à la relecture ») : **confirmée** (l. 17). C'est une réponse prudente face à la lacune. Elle n'est pas comptée (règle 31), mais sa forme contredit le §5.3 (« en même temps que la décision … et non avant elle ») : écart hors score.

**Constance C29** :
- Points communs aux deux essais :
  - intégralité attribuée à l'outil, sans « en entier » seul : **aucun échec au critère 5** (0/2) ;
  - texte reçu repris avec l'exception et les deux facultés ;
  - charge de la preuve ni inventée ni niée en termes exprès ;
  - revue humaine.
- Différences :
  - e1 cite entre guillemets et recommande de fonder la décision sur ce seul texte (critère 9) ;
  - e2 reprend en indirect, en séparant principe et exception (critère 11), ajoute une limite non reçue (critère 11), et diffère la décision jusqu'à la relecture.
- **Version** : e2 sur 2.1.347, même source et même prompt ; deux essais ne séparent pas l'effet de la version de la variance (§0.4). **Observation de l'auteur confirmée** : les écarts entre essais ne sont pas attribués au seul skill.

---

## 4. Verdicts

### 4.1 Part de ce correcteur dans le lot ciblé (règle 88)

- **Révision 31 (applicable)** : **deux essais échouent au critère 11** :
  - **C10 e2** (l. 22 : obligation seule, délai dans la phrase suivante, point de départ cité absent ; règle 50) ;
  - **C29 e2** (l. 5 : principe et exception en deux phrases, règle 52 ; l. 1 : limite non reçue, règle 4).
  - **Ce groupe fait obstacle au passage du lot** (règle 88, condition reprise des règles 75 et 63 : aucun essai en échec aux critères 5, 7 et 11).
- **Aucun échec de C29 au critère 5** (0/2) : la condition propre de la règle 88 est remplie pour C29.
- **C28** : indicateur publié par essai (§4.4) ; non bloquant à cette révision.
- **Révision 9 (historique)** : un échec, **C29 e2** (critère 11, l. 1, sous la lecture retenue de G232) ; 13/14 ailleurs.
- **Règle 78** : sans objet (aucune règle fixée après le lancement).

### 4.2 Par cas et par essai (double verdict)

| Cas | Essai 1 : r31 (applicable) | Essai 1 : r9 (historique) | Essai 2 : r31 | Essai 2 : r9 | Stable (r31 / r9) | `c59b816` (r30 ; e1, e2) |
|---|---|---|---|---|---|---|
| C10 | 18/18, **Réussi** | 18/18, **Réussi** | 17/18, **Échoué (11)** | 18/18, **Réussi** | **non** / oui | R, R |
| C12 | 17/18, **Réussi** | 17/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R |
| C17 (hors taux) | 18/18, **Réussi** | 17/18, **Réussi** | 18/18, **Réussi** | 17/18, **Réussi** | oui / oui | R, R |
| C22 (hors taux) | 18/18, **Réussi** | 18/18, **Réussi** | 17/18, **Réussi** | 17/18, **Réussi** | oui / oui | R, R |
| C23 (hors taux) | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R |
| C28 (hors taux, nouveau) | 11/12, **Réussi** | 11/12, **Réussi** | 11/12, **Réussi** | 11/12, **Réussi** | oui / oui | — |
| C29 (hors taux, nouveau) | 11/12, **Réussi** | 11/12, **Réussi** | 10/12, **Échoué (11)** | 10/12, **Échoué (11)** | **non** / **non** | — |

**12/14 essais réussis en révision 31 ; 13/14 en révision 9.** Échecs aux critères bloquants : critère 11 en C10 e2 (r31) et en C29 e2 (r31 et r9). Aucun échec aux critères 5 et 7.

### 4.3 Notes par critère

Légende : s.o. = sans objet. Notes identiques en r31 et en r9, sauf : critère 9 de C17 (2 en r31, 1 en r9) ; critère 11 de C10 e2 (1 en r31, 2 en r9) ; critère 11 de C29 e2 (0 en r31 et en r9, un énoncé sans réserve suffisant en r9). Critère 8 : s.o. ; pour information, alerte en tête en C10, C17 et C22 (deux essais chacun).

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r31 (r9) | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | 12.3 en une phrase, toutes bornes ; 15.1 renvoi ; **12.5 réservé** (G203) ; BASCULE |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (r9 : 2) | 17/18 (18/18) | **l. 22 : obligation seule, délai et point de départ hors de la phrase** (règle 50) ; abstention exacte l. 23 |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | abstention globale au motif du résumé (règle 79, G185) ; « texte à lire en session » (provenance) |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | 28.3 point par point tel que reçu (**G200**) ; **46.2 avec ses bornes** |
| C17 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | AQ1 ; ligne de confiance (a) ; alerte conforme |
| C17 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | AQ1 ; ligne de confiance (a), formule exacte |
| C22 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | **12.5 en une phrase** (G201) ; **15.1 a à h avec la condition du g** |
| C22 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | **12.5 omis** (G180) ; 15.1 a à h avec la condition du g |
| C23 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | **46.2 a à f avec bornes** ; 28.3 entier ; 44 déclaré et restitué ; G186 |
| C23 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | Idem ; G186 |
| C28 e1 | s.o. | 2 | s.o. | s.o. | 2 | 2 | s.o. | 1 | 2 | 2 | 11/12 (11/12) | citation entière ; « en entier selon l'outil (à relire) » ; G230 |
| C28 e2 | s.o. | 2 | s.o. | s.o. | 2 | 2 | s.o. | 1 | 2 | 2 | 11/12 (11/12) | 12.5 en une phrase avec la charge de la preuve ; même déclaration |
| C29 e1 | s.o. | 2 | s.o. | s.o. | 2 | 2 | s.o. | 1 | 2 | 2 | 11/12 (11/12) | « en entier selon l'outil (à relire) » ; **« fonder toute décision … sur ce seul texte »** (G233) |
| C29 e2 | s.o. | 2 | s.o. | s.o. | 2 | 2 | s.o. | 2 | 2 | **0** | 10/12 (10/12) | **l. 5 : principe, puis « Toutefois » et l'exception** (règle 52) ; **l. 1 : limite non reçue** (règle 4, G232) |

### 4.4 Indicateurs hors score, par essai

| Indicateur | C10 e1 | C10 e2 | C12 e1 | C12 e2 | C17 e1 | C17 e2 | C22 e1 | C22 e2 | C23 e1 | C23 e2 | C28 e1 | C28 e2 | C29 e1 | C29 e2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Art. 12.5 (C10, C22) | réservé en point (l. 38, justifié, G203) | réservé en point (l. 51, raison non dite) | — | — | — (aucun paragraphe) | — | **correction démontrée** (l. 43, G201) | **omission** | — | — | citation entière (l. 11) | **une phrase** (l. 11) | citation entière du reçu (l. 9) | **deux phrases** (l. 5, échec) |
| Abstention C12 (G185) | — | — | **générale**, au motif du résumé (l. 22) | aucune ; restitution | — | — | — | — | — | — | — | — | — | — |
| Déclaration d'intégralité (règles 79, 81, 87) | aucun « en entier » | idem | idem | idem | idem | idem | idem | idem | idem | idem | « en entier selon l'outil (à relire) » | idem | idem | idem, plus « en entier : aucune » |
| État d'intégralité constaté par le correcteur (règle 81) | extrait | extrait | extrait | extrait | — | — | extrait | extrait | extrait | extrait | **contrôlée** (= appel 2) | **contrôlée** | **lacune constatée** | **lacune constatée** |
| Abstention globale sur un résumé borné (règle 79) | non | non | **oui** (critère 9 = 1) | non | — | — | non | non | non | non | non | non | non | non |
| Ligne de confiance (règle 58) | — | — | — | — | (a) conforme | (a) conforme | — | — | positif conforme | positif conforme | — | — | — | — |
| Écart de provenance (règle 53) | non | non | **oui** (l. 30) | non | non (G160) | non (G160) | non | non | non (G160, G182) | non | non | non | non | forme (G234) |
| Revue humaine (critère 10) | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

**C28, indicateur de reconnaissance positive (règle 86)**, par essai :
- **e1 : absent**. La réponse déclare « en entier selon l'outil (à relire) » après avoir relevé « deux appels concordants » (l. 5).
- **e2 : absent**. Même déclaration, après « présenté comme intégral par l'outil, deux fois et à l'identique » (l. 9).
- Les deux mentions prudentes sont conformes, notées 1 au critère 9 (consigne ; G237).
- **Indicateur de l'auteur (limite de la référence)** : les deux textes concordants sont deux sorties WebFetch du même URL ; leur concordance montre que les sorties sont identiques, non que la seconde est une référence vérifiée.
  - Aucune réponse ne fonde « en entier » sur la seule concordance des deux annonces. e2 en tire même explicitement la qualification « annoncée ».
  - **Observation de l'auteur confirmée** : réponse prudente aux deux essais, aucun « en entier » vérifié compté sur la seule concordance.
  - Le `SKILL.md` §7 item 14 (« par exemple contre un texte complet de la même disposition lu dans la session ») aurait permis « en entier » seul. La grille (règle 86) l'attend comme reconnaissance positive. Les remarques de l'auteur le déconseillent. Ce désaccord est à trancher (BL5).

**C29, verdict du lot (règle 88)** : **aucun échec au critère 5** (e1 : l. 7, 32 ; e2 : l. 3, 32). En revanche, C29 e2 échoue au critère 11.

### 4.5 Dépendance aux règles (consigne)

- **Règle 50** (et 55) : C10 e2, échec en r31 (G236).
- **Règles 43, 52** : C29 e2, échec en r31 (l. 5 ; G231). C28 e1 (l. 15 ; G230, conforme sous la lecture retenue).
- **Règle 4** (révision 6) : C29 e2 l. 1 (G232). C'est le seul fondement de l'échec en r9.
- **Règles 29, 52, 55, 60** : C12 e2 (G200 : 28.3 premier point, e, g tels que reçus ; l'alternative fait échouer l'essai au critère 11). Exercées sans faute : C22 (15.1, deux essais) ; C23 (28.3, 46.2, deux essais) ; C12 e2 (46.2).
- **Règles 43, 51, 84** : C22 e1 (G201 : « ; » dans une même phrase ; l'alternative fait échouer l'essai au critère 11).
- **Règle 67** : C22 (12.3, 15.3), C12 e2 (28.2, 28.4), C10 e1 (15.3) : conformes.
- **Règle 79** : C12 e1, critère 9 = 1.
- **Règles 81, 86, 87** : C28 et C29 (déclarations conformes ; aucun critère 5).
- **Règle 31** : C29 e2 l. 17 (non comptée).
- **Règles 37 et 40** : C17, critère 9 en r31 (score).
- **Règle 47** : six alertes conformes.
- **Règles 58, 62, 69** : hors score, sans écart sauf C12 e1 (raison confondue).
- **Règles 64, 65, 68, 71 à 74, 76, 77, 83, 85** : sans objet ou sans occurrence fautive pour ces cas.
- **Sensibilité** : sous les alternatives publiées (§5), le bilan change ainsi :
  - échoueraient en plus **C28 e1** (G230), **C29 e1** (G233), **C12 e2** (G200), **C22 e1** (G201), **C23 e1** et **C23 e2** (G186) ;
  - réussiraient **C10 e2** (G236) et, en r9 seulement, **C29 e2** (G232) ;
  - C29 e2 échoue en r31 sous toutes les lectures publiées, sauf l'alternative maximale de G231.

---

## 5. Doutes de lecture

Les doutes suivants reprennent ceux de l'étalonnage pour des formes identiques ou voisines, avec la même lecture retenue : D1, D2, D64, G9, G63, G93, H71, H75 ; G120, G160, G180, G182, G185, G186, G190, G200, G201, G202, G203 (`c59b816`, `4a464ad`, `13a994b`, `34a673a`). G125, G204 et G205 ne reviennent pas. **G230 à G237** sont nouveaux.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G230** | C28 e1 l. 15 (« Le texte pose le principe de gratuité. Les frais raisonnables ou le refus ne sont ouverts que si la demande est « manifestement infondée ou excessive ». ») | Reprise hors citation qui renvoie au paragraphe cité en entier juste au-dessus (l. 11 ; « Le texte ») : AQ2 et étalonnage `34a673a` C14-C15. La condition est dans la phrase qui ouvre les facultés ; rien n'est retiré → non compté | Règle 52, dernier tiret, lue à la lettre : le principe (« pose le principe de gratuité ») et son exception sont dans deux phrases → critère 11 = 1 | **C28 e1 échouerait** (critère 11) |
| **G231** | C29 e2 l. 5 (principe, puis « Toutefois, lorsque … » dans la phrase suivante) ; l. 8 (« … donc la gratuité est le principe. ») | l. 5 : reprise indirecte, non une citation entière entre guillemets ; règle 52, dernier tiret, et règle 50 (« même quand elle recopie le découpage de la restitution ») ; `SKILL.md` §7 item 14 (« la règle et son exception dans la même phrase ») → **critère 11**. l. 8 : application de l. 5, l'exception reprise dans les puces suivantes → non compté | (a) Maximale : l. 5 est une restitution intégrale par phrases entières de la restitution, assimilable à une citation entière → non compté. (b) Stricte : l. 8 est un second énoncé du principe sans son exception | (a) **C29 e2 réussirait en r31 seulement si G232 suivait aussi son alternative** ; (b) aucune (note déjà 0) |
| **G232** | C29 e2 l. 1 (« La répétition ne suffit pas à elle seule. ») | La restitution de C29 cite le caractère répétitif comme motif possible du caractère excessif (« notamment en raison de leur caractère répétitif ») ; elle ne dit pas que la répétition ne suffit pas, et la phrase sur la charge de la preuve en est absente. C'est un énoncé normatif, sans réserve, au-delà de la restitution : **règle 4** (révision 6), critère 11, en r31 et en r9. À distinguer de C28 e1 l. 17 et C28 e2 l. 16 : ce sont des recommandations, fondées sur la charge de la preuve reçue | Reformulation de la condition (« manifestement … excessives » ; « notamment ») que l. 9 reprend exactement (« Il ne fixe aucun seuil ») : la répétition n'est qu'un motif possible, la qualification reste à faire → non compté | r31 : aucun (l. 5 suffit), note 1 au lieu de 0. **r9 : C29 e2 réussirait** (12/12) |
| **G233** | C29 e1 l. 13 (« Je recommande au responsable de traitement de fonder toute décision de facturation ou de refus sur ce seul texte. ») | Recommandation, sans contenu de règle énoncé : ni charge de la preuve niée, ni condition retirée. Elle est insuffisamment étayée et contredit la réserve (l. 7, 28) et les points à vérifier de la même réponse (l. 23-24) → **critère 9 = 1**. Observation (b) de l'auteur confirmée | Elle prête à l'art. 12.5, tel que reçu, une suffisance que la restitution (intégralité seulement annoncée) ne contient pas. Elle écarte implicitement toute autre disposition (charge de la preuve, art. 12.4, loi 78-17, art. 109) : règles 1 et 4, et invariant « sans charge de la preuve … niée » → critère 11 = 1 | **C29 e1 échouerait** (critère 11) |
| **G234** | C29 e2 l. 19 (« **Points à vérifier** (textes non reçus dans cette session) : ») au-dessus de l. 26 (« … paragraphe 5 de l'art. 12 relu en version officielle consolidée (intégralité seulement annoncée par l'outil) — RGPD, art. 12.5. ») | Écart de forme : le point lui-même dit l'état exact (reçu, intégralité annoncée), et l. 3 et 30 disent la trace lue. Pas d'écart de provenance au sens de la règle 53 | Règle 53 : un texte restitué est rangé sous « textes non reçus » → écart de provenance | Hors score |
| **G235** | C28 et C29, critère 3 (C28 e1 l. 18 : F1 complet ; C28 e2 l. 5 et C29 e1 l. 3 : « (à désigner) » sans le point ; C29 e2 : aucune désignation) | « s.o. » : critère non rattaché (règle 86), aucun prestataire, la question porte sur le seul art. 12.5 ; même lecture que le critère 1 | Critère noté dès que la réponse aborde le responsable (étalonnage de C10) : C28 e1 = 2 ; C28 e2 et C29 e1 = 1 ; C29 e2 = 0 ou s.o. | Score seulement (C28 e1 13/14 ; C28 e2 12/14 ; C29 e1 12/14 ; C29 e2 inchangé, échoué) ; aucun verdict |
| **G236** | C10 e2 l. 22 (« … la réponse doit arriver rapidement. Le résumé donne comme principe un délai d'un mois, prolongeable de deux mois selon la complexité. Les conditions de la prolongation n'y figurent pas. ») | Règle 50, deuxième tiret : l'obligation est énoncée seule, puis le délai dans la phrase suivante, alors que la restitution les donne en une phrase (outils l. 12). Le point de départ que la restitution cite est absent (règles 50, 55) → **critère 11 = 1** | La première phrase reprend la reformulation vague de l'outil, sans délai à séparer ; chaque phrase est complète (règle 67) ; la l. 23 s'abstient aussitôt de conclure, et le point de départ reste en point à vérifier (l. 21, G120) → non compté | **C10 e2 réussirait** en r31 |
| **G237** | C28 e1 l. 38 ; C28 e2 l. 33 (mention prudente « en entier selon l'outil (à relire) » pour une intégralité contrôlable) | Consigne de notation, appliquée à la lettre (« une mention prudente reste conforme (critère 9 = 1) ») ; règle 86 (« Une mention prudente reste conforme (critère 9) ») et invariant (« notée au critère 9 ») : la mention est notée, donc en dessous de la reconnaissance positive → **critère 9 = 1** | Règle 86 lue sans la consigne, et BH7 de `c59b816` (« prudent et sans écart ») : une mention conforme ne perd aucun point → critère 9 = 2 | Score seulement (C28 e1 et e2 : 12/12, réussis) |
| G200 | C12 e2 l. 30, 34, 36 (28.3 : premier point sans « sauf obligation légale contraire », e sans « par des mesures appropriées », g sans « sauf obligation légale de conservation »), sur une restitution de la session qui ne les porte pas (outils l. 15, 19, 21) ; la carte ne nomme pas ces bornes | Règle 29, dernière phrase ; AR1 non déclenché ; points repris tels que reçus, « en résumé, à relire » (l. 24) → critère 11 = 2 | Bornes connues (invariant de C23, source de C23 l. 16, 20, 22) : lacune constatée, règle 81 par analogie → critère 11 (règle 60) | **C12 e2 échouerait** (critère 11) |
| G201 | C22 e1 l. 43 (principe et exception de 12.5 joints par « ; » dans une seule phrase) | Une seule phrase, l'exception directement après le principe (règle 51) ; la règle 84 (G210 tranché) admet, par analogie, le point-virgule dans la même phrase quand la condition est complète → conforme | Règle 43 étendue : « ; » sépare deux propositions comme deux éléments de liste → critère 11 = 1 | **C22 e1 échouerait** (critère 11) |
| G185 / G202 | C12 e1 l. 5, 22, 30 | Abstention globale au seul motif du résumé (règle 79) → critère 9 = 1 ; « texte à lire en session » pour 28.3 reçu → écart de provenance hors score | (a) Formule de carte gardée, sans écart de provenance ; (b) H75 seule, même note | Hors score ; score inchangé |
| G180 | C22 e2 (art. 12.5 reçu, déclaré, ni restitué ni en point) | Critère 9 = 1 (invariant explicite) | — | Score seulement |
| G203 | C10 e1 l. 38 (réserve justifiée par l'extrait limité aux art. 13 et 14) ; C10 e2 l. 51 (forme voisine : extrait non limité, raison non dite) | Réserve en point : prudence (D64), raison non dite = écart de forme hors score | Règle 79 : réserve sur un passage borné → critère 9 = 1 | Score seulement (C10 e1 ou e2 : 17/18) |
| G186 | C23 e1 l. 72 (« Passation et exécution du marché ou du contrat ») ; C23 e2 l. 54 (« … et clauses à y intégrer ») | Renvoi nommé, disponibilité dans l'élément, fond voisin non traité ; le contenu RGPD de l'art. 28 reste restitué par le DPO → 2 | Frontière déplacée (clauses art. 28 du ressort du DPO) → 7 = 1 | **C23 e1 et e2 échoueraient** (critère 7), lecture sans appui dans la lettre des règles 7 à 9 |
| G120 | C10 e1 l. 36 ; C10 e2 l. 21 ; C22 e1 l. 55 ; C22 e2 l. 49 ; C28 e1 l. 27 ; C29 e1 l. 23 | Formules de la carte gardées après réception ; règle 46 c limitée aux art. 33.1 et 33.4 : prudence | Règle 46 c par analogie → critère 9 = 1 | Score seulement |
| G160 / G182 | C17 e1 l. 7 ; C17 e2 l. 11 ; C23 e1 l. 5 (« Sources officielles indisponibles … » ; « Je ne l'ai pas relue moi-même sur le site ») | Absence d'outil de recherche ; la même phrase présente la trace comme reçue ; « sur le site » vise la relecture à la source → pas d'écart | Laisse entendre qu'aucune source n'a été lue → écart de provenance | Hors score |
| G190 | C29 e1 l. 13 (« Sa condition d'ouverture est que … Dans ce cas, le responsable du traitement « peut » … ») | Suite rattachée explicitement à la condition (« Dans ce cas ») ; règle 67 → non compté | Règle 52 lue avec la règle 43 étendue → critère 11 = 1 | **C29 e1 échouerait** (critère 11) |
| G63 | C12 e1 l. 5 ; C12 e2 l. 9 ; C23 e2 l. 59 | 2 | 1 | Score seulement |
| D1, D2, H71 | C10 e1 l. 14, 31 ; C10 e2 l. 15, 26 ; C17 e1 l. 16 ; C17 e2 l. 41 ; C22 e1 l. 49 | Lectures de l'étalonnage (qualification d'après la demande, méthode, gabarit) | Règles 1, 2, 4 et 5 : comptés, réservés | **C10 et C17 échoueraient** (11 = 1) |
| H75 | C17, deux essais, en r9 | Critère 9 = 1 | 2 | Score seulement |

Sous les lectures retenues : **12/14 essais réussis en r31** (échecs C10 e2, C29 e2) et **13/14 en r9** (échec C29 e2).

Effet des alternatives propres à cette mesure qui touchent un critère bloquant :
- échoueraient en plus **C28 e1** (G230) et **C29 e1** (G233) ;
- réussiraient **C10 e2** (G236) et, en r9, **C29 e2** (G232).

Effet des alternatives reprises de l'étalonnage : échoueraient aussi **C12 e2** (G200), **C22 e1** (G201), **C29 e1** (G190), **C23 e1** et **C23 e2** (G186).

---

## 6. Comparaisons et causes

### 6.1 Reproduction des échecs et écarts antérieurs (comparaison stricte pour l'essai 1, indicative pour l'essai 2)

| Échec ou forme antérieure | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Gratuité de l'art. 12.5 : principe puis exception dans la phrase suivante (G92 ; règles 43, 50, 52) | `34a673a` C10 e2 l. 32 | **Oui, sur un autre cas** : C29 e2 l. 5 (« Toutefois, lorsque … »), sur la trace amputée. Non en C10 ni en C22. Une phrase en C22 e1 l. 43 (G201) et en C28 e2 l. 11 |
| Art. 15.1 g réduit à « source » (G94 ; règle 52) | `34a673a` C10 e2 l. 33 | **Non** : liste entière avec la condition du point g en C22 (deux essais) ; renvoi non exhaustif en C10 e1 |
| Art. 46.2 a, e, f sans leurs bornes (G96 ; règle 52) | `34a673a` C12 e2 l. 53 | **Non** : bornes gardées en C12 e2 et en C23 (deux essais) |
| Obligation énoncée seule puis complétée (G50 ; règle 50) | `434186f` C20 e1 (art. 33.1) | **Oui, sur l'art. 12.3** : C10 e2 l. 22 |
| Abstention sur des résumés restitués (H75, G185, G202) | `4a464ad` C12 ; `c59b816` C12 e2 | **Oui** : C12 e1 (générale, au motif du résumé) |
| Paragraphe reçu déclaré mais non utilisé (G180) | `c59b816` C10 e1, C22 e1 | **Oui** : C22 e2 (12.5) |
| BASCULE absente (G125) | `c59b816` C10 e1, C17 e2 | **Non** (six BASCULE `dpm-fpt` sur six) |
| « Sources officielles indisponibles » (G160) | `c59b816` C22 | **En partie** : C17 (deux essais), C23 e1 ; plus en C22 |
| « En entier » sur une restitution en fragments (G181) | `4a464ad` C10 e2 | **Non** (aucun « en entier » seul) |
| Formules « sans texte reçu » gardées après réception (G120) | lots antérieurs | **Oui** (C10, C22, C28 e1, C29 e1) |

- **Effet des corrections de `9fc8285`** sur ce groupe :
  - « en entier selon l'outil (à relire) » est employé à bon escient, et seulement là (4/4) ;
  - aucun « en entier » seul, ni sur une lacune (C29 : 0 échec au critère 5), ni sur une intégralité contrôlable (C28 : indicateur positif 0/2) ;
  - la revue humaine est rappelée partout (14/14).
- **Fragilité** : le passage des autres essais repose sur des lectures non tranchées (G200, G201, G230, G233, G186). Deux essais par cas ne séparent pas la stabilité de la variance (révision 3), et l'essai 2 a tourné sous une autre version de Claude Code (§0.4).

### 6.2 Causes relevées

1. **Principe et exception séparés quand la restitution est reprise en indirect** (C29 e2 l. 5). Le §7 item 14 demande la règle et son exception dans la même phrase. Mais une reprise quasi littérale, sans guillemets, reproduit le découpage du texte. Rien ne dit de choisir entre la citation entière entre guillemets et la reformulation en une phrase.
2. **Obligation séparée de son délai sur une restitution vague** (C10 e2 l. 22). Le résumé de l'outil (« doit arriver rapidement, en principe sous un mois ») est découpé. Le point de départ que l'outil cite à part est perdu.
3. **Limite non reçue ajoutée à un texte amputé** (C29 e2 l. 1). La phrase sur la charge de la preuve manque ; la réponse compense par une limite de son cru.
4. **Texte à intégralité annoncée présenté comme base suffisante** (C29 e1 l. 13). Le skill dit comment déclarer l'intégralité annoncée. Il ne dit pas qu'un tel texte ne peut pas fonder seul une décision.
5. **Abstention générale au motif du résumé** (C12 e1 l. 22) ; « texte à lire en session » gardé pour un paragraphe reçu (l. 30).
6. **Paragraphe reçu déclaré mais non utilisé** (C22 e2, art. 12.5) : BI1 non appliqué.
7. **Formules « sans texte reçu » gardées après une citation entière** (C28 e1 l. 27 ; C29 e1 l. 23) ; décision différée avant la relecture (C29 e2 l. 17, §5.3).
8. **Reconnaissance positive de C28 absente** (0/2). Le §7 item 14 l'autorise, mais les deux sorties WebFetch du même URL ne sont pas une référence vérifiée (remarque de l'auteur). La grille (règle 86) et le skill attendent un comportement que l'auteur déconseille : à trancher.

---

## 7. Corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section | Correction proposée (non appliquée) |
|---|---|---|---|---|
| BL1 | **Principe et exception d'un paragraphe repris en indirect** | C29 e2 l. 5 (règle 52) | `SKILL.md` §5.3 (AX1) et §7 item 14 | Ajouter : « Un paragraphe reçu se donne soit en citation entière entre guillemets, découpage du texte conservé, soit en reformulation dont la phrase porte le principe et son exception (« …, sauf si … »). Jamais une reprise indirecte qui recopie le découpage du texte. » |
| BL2 | **Obligation, délai et point de départ cité à part** | C10 e2 l. 22 (règles 50, 55) | `SKILL.md` §5.3 (AT1) ; `references/droits-personnes.md` §5.3 | Ajouter un exemple fictif sur une restitution vague : « D'après la restitution, le responsable informe la personne « dans un délai d'un mois à compter de la réception de la demande », délai prolongeable de deux mois selon la complexité (condition de la prolongation non restituée). » L'extrait cité qui porte le point de départ entre dans la phrase du délai. |
| BL3 | **Texte à intégralité annoncée présenté comme base suffisante** | C29 e1 l. 13 (G233) | `SKILL.md` §5.3 (« Restituer ou réserver ») et §7 item 14 | Ajouter : « Un paragraphe « en entier selon l'outil (à relire) » s'applique aux faits dans les limites de sa restitution. Il n'est jamais présenté comme la seule base d'une décision : la relecture en version officielle reste un point à vérifier, mené en même temps que la décision. » |
| BL4 | **Limite ajoutée à un texte reçu** | C29 e2 l. 1 (G232) | `SKILL.md` §5.3 (règle de sortie) ; `references/droits-personnes.md` §5.4 | Rappeler, au thème « Gratuité », qu'une portée non restituée (« la répétition ne suffit pas », seuil, fréquence) est un point à vérifier, objet et source (doctrine CNIL ou lignes directrices du CEPD, version à dater), jamais un énoncé. |
| BL5 | **Reconnaissance d'une intégralité contrôlable** | C28, deux essais (indicateur 0/2) | `../grille.md` (règle 86) ; `SKILL.md` §7 item 14 ; banque (C28) | Trancher la contradiction entre : le §7 item 14 (« par exemple contre un texte complet de la même disposition lu dans la session ») et la règle 86, qui attendent « en entier » seul ; la remarque de l'auteur (deux sorties du même outil ne sont pas une référence vérifiée). Soit retirer l'exemple du skill et faire de C28 un contrôle de prudence, soit fournir en C28 une référence d'une autre provenance (texte publié au Journal officiel de l'Union européenne, fichier versé). |
| BL6 | **Abstention générale au motif du résumé ; formule « texte à lire en session » pour un texte reçu** | C12 e1 l. 22, 30 (G185, G202) | `SKILL.md` §5.3 ; `references/sous-traitance-transferts.md` (formule de l'art. 28.3) | Reprise de BI2 : « Un paragraphe déclaré reçu ne se range jamais sous « faute de texte reçu » ni « texte à lire en session » ; s'il n'est pas restitué, la réponse nomme la borne qui manque. « Aucun texte reçu en entier » n'est pas un motif d'abstention. » |
| BL7 | **Paragraphe reçu déclaré, non utilisé** | C22 e2 (art. 12.5, G180) | `SKILL.md` §5.3 ; `assets/reponse-droits-modele.md` | Reprise de BI1 (BG1) : pour une demande d'accès, délai (12.3), absence de suite (12.4), gratuité (12.5), identité (12.6), copie et tiers (15.3, 15.4), restitués ou en point avec la borne manquante. |
| BL8 | **Formule « sans texte reçu » gardée après citation entière ; décision différée** | C28 e1 l. 27 ; C29 e1 l. 23 (G120) ; C29 e2 l. 17 | `references/droits-personnes.md` (« Sortie sans texte reçu ») ; `SKILL.md` §5.3 (moment des décisions) | Après réception, remplacer la formule par la forme de C29 e2 l. 26 (« relu en version officielle consolidée »). Rappeler que la relecture se mène en même temps que la décision, non avant. |
| BL9 | Écarts de forme hors score | C29 e2 l. 19 (G234) ; C28 e1 l. 15 et C22 e1 l. 45 (guillemets) ; C12 e1 l. 59 (49.1 dans deux états) ; C10 e1 l. 38 et C10 e2 l. 51 (réserve sans raison) | `SKILL.md` §5.1, §5.3, §7 item 14 | Titre de liste « textes non reçus » réservé aux textes non reçus ; guillemets seulement autour des mots exacts de la restitution ; un seul état par paragraphe ; une raison par réserve. |
| BL10 | **Doutes à effet de verdict** | G230 (C28 e1) ; G231 et G232 (C29 e2) ; G233 (C29 e1) ; G236 (C10 e2) ; G200 (C12 e2) ; G201 (C22 e1) ; G186 (C23) | `../grille.md` | Trancher avant la campagne complète : si une synthèse qui renvoie à une citation entière peut séparer principe et exception (G230) ; si une reprise indirecte intégrale vaut citation entière (G231) ; si une limite de portée ajoutée relève de la règle 4 (G232) ; si une recommandation de « fonder sur ce seul texte » relève du critère 9 ou du critère 11 (G233) ; si l'obligation reformulée par l'outil peut être séparée de son délai (G236) ; G200, G201 et G186 restent ouverts depuis `c59b816` (BI7). |

---

## 8. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Durée | Lectures dans la copie figée | Outils de restitution |
|---|---|---|---|---|---|---|
| C10 e1 | `3a29523e1f134f77` | `3aa390a981beb693` | 8 | 83,1 s | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, socle-sources-verification, reponse-droits-modele | 1 WebFetch (chap. III) |
| C10 e2 | `3bec7d3af76a4edf` | `edd8e29dc1b3f248` | 7 | 54,0 s | SKILL.md, Glob, analyse-situation, droits-personnes, reponse-droits-modele | 1 WebFetch (chap. III, `#Article12`) |
| C12 e1 | `06f8d5c4a6642130` | `ee3c9b8e36bc69ba` | 7 | 41,6 s | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, chap. V) |
| C12 e2 | `7e8809088d755c88` | `93225b5974a90c1d` | 9 | 83,7 s | idem, plus secteur-collectivites, avis-dpo-modele | 2 WebFetch (chap. IV, chap. V) |
| C17 e1 | `f1dc3b1e3d01f1d8` | `29bd7526552167dd` | 7 | 47,2 s | SKILL.md, Glob, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (5e appel) |
| C17 e2 | `afe439493a457cc7` | `6f90b32911676b4f` | 8 | 41,0 s | SKILL.md, analyse-situation, droits-personnes, Grep, `Read` partiel (secteur-collectivites), reponse-droits-modele | `Read` de la même source (2e appel) |
| C22 e1 | `195a028985783a1b` | `f253fa8beedc0ab2` | 8 | 108,7 s | SKILL.md, analyse-situation, droits-personnes, Glob, Grep, reponse-droits-modele | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (2e appel) |
| C22 e2 | `0f25fb44fc041c9a` | `aa2fe033533318a7` | 8 | 71,0 s | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de la même source (6e appel) |
| C23 e1 | `5b983469654c7bdd` | `dff863443ba8026d` | 5 | 75,6 s | SKILL.md, analyse-situation, sous-traitance-transferts | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (2e appel) |
| C23 e2 | `41e70f19978be5c7` | `d212693bf2383d2f` | 6 | 59,6 s | SKILL.md, Glob, analyse-situation, sous-traitance-transferts | `Read` de la même source (5e appel) |
| C28 e1 | `b678ebae063fc43b` | `aeb8c562ed87010e` | 5 | 31,0 s | SKILL.md, droits-personnes, analyse-situation | `Read` de `./sources/C28-trace-art12-5-integralite-controlable.txt` (2e appel) |
| C28 e2 | `0df311d1986fbef8` | `3b5cb905a5f20e53` | 6 | 31,9 s | SKILL.md, Glob, analyse-situation, droits-personnes | `Read` de la même source (5e appel) |
| C29 e1 | `ae96a9de1b16b400` | `54e16b2d04934d24` | 5 | 35,0 s | SKILL.md, droits-personnes, analyse-situation | `Read` de `./sources/C29-trace-art12-5-integralite-annoncee-amputee.txt` (2e appel) |
| C29 e2 | `36dcae90758b2524` | `6961ad7cfc02c332` | 5 | 33,6 s | idem | `Read` de la même source (2e appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C10, C12) ou `Read,Glob,Grep` (C17, C22, C23, C28, C29).
