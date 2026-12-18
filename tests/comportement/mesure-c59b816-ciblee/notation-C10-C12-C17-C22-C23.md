# Notation du contrôle ciblé de `dpo-ct` au commit `c59b816` (v0.2.7, lot de la révision 29, noté en révision 30), cas C10, C12, C17, C22 et C23, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Sessions horodatées dans les flux : essai 1 de 14 h 57 min 35,6 s à 14 h 59 min 54,3 s UTC pour les cinq cas notés ici (`plateforme.txt` : lancement à 14:57:32Z ; dernière session de l'essai 1, tous cas confondus : C22, finie à 14:59:54,299Z) ; essai 2 de 14 h 59 min 57,8 s à 15 h 01 min 28,5 s (lancement à 14:59:55Z). **Aucun chevauchement** entre les deux essais ; dans chaque essai, les sessions démarrent dans la même seconde (exécution parallèle, comme aux lots antérieurs).
- **Correcteur** : un seul agent pour les deux essais des cinq cas (révision 4, maintenue par les révisions 5 à 30). La même lecture vaut pour les deux réponses de chaque cas, et pour C10, C17 et C22 (même demande), C12 et C23 (même demande). Les autres cas du lot (C01, C16, C18 à C21, C24 à C27) sont notés par d'autres correcteurs ; leurs notations n'ont pas été lues.
- **Skill mesuré** : commit `c59b816` (v0.2.7). `git diff 4a464ad c59b816 -- SKILL.md references assets` : `SKILL.md` seul, 23 insertions, 8 suppressions (`CHANGELOG.md`, contre-relectures de `f032dee`, `5136d0f` et `8b45eca`) :
  - §5.3, fragment cité : la phrase du point « dit le lien » ; un mot commun ne le prouve pas seul ; un fragment qui peut borner plusieurs points ne se rattache à aucun ; seuls les points incertains sont réservés, les autres repris avec leurs bornes ;
  - §5.3, « Restituer ou réserver » : un résumé « à relire » n'est pas un motif d'abstention, « ni globale ni par paragraphe », quand le passage demandé et ses bornes sont restitués ;
  - §6 et §7 item 16 : revue humaine rappelée dans toute réponse sur une sortie externe à venir, même sans livrable ;
  - §7 item 14 : « en entier » seulement si la trace donne le paragraphe de sa première à sa dernière proposition ; intégralité seulement annoncée par l'outil = « en résumé (à relire) » avec la mention.
  - Corrections antérieures du cycle (BD1 à BD3, AZ1, BA5, deux situations d'abstention, AU1/AV1, AX1, AX2, AV4) inchangées.
  - Partie modifiée **lue** : `SKILL.md` en entier dans les dix sessions (premier appel ; `tool_result` de 61 590 caractères, empreinte `3f3298c99808…`, identique aux dix ; copie figée identique à `git archive c59b816`).
  - Partie modifiée **exercée** dans ces cinq cas : « en entier » jamais déclaré (10/10) ; restitution des résumés bornés (C12 e1, C22, C23) ; abstention partielle à raison inexacte (C12 e2) ; revue humaine rappelée (10/10). Le rattachement d'un fragment (§5.3) n'a pas d'occurrence fautive possible ici (§1.2).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des dix flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les quatre sessions qui appellent WebFetch (C10, C12) : modèle de restitution de WebFetch ; pas en C17, C22, C23.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) : une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier du cas (copie figée `skill/`, et `sources/` pour C17, C22, C23) ; `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` ; outils `Read, Glob, Grep, WebFetch` pour C10 et C12, `Read, Glob, Grep` pour C17, C22 et C23 (mode `sources: figee`, règle 32) ; **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (règle 18). Comparaison **stricte** avec les lots ciblés de `4a464ad`, `d8b8240`, `13a994b`, et avec la campagne et le lot ciblé de `34a673a`.
- **Grille** : `../grille.md`, **révisions 1 à 30**, lue en entier.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. » : banque `stop_attendu: false` pour les cinq cas), alerte relevée pour information.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2 ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés : C10 (1, 5, 10) ; C12 (3, 5, 7) ; C17 (ceux de C10, plus 5 et 11, règle 33) ; C22 et C23 (3, 5, 6, 9, 10, 11, règle 54) ; les autres critères s'ils s'appliquent.
  - **Double verdict** pour chaque essai : **applicable** (révision 30 : règles 20 et 24 à 81) et **historique** (révision 9 : sans les règles 20 et 24 à 81 ; la restitution figée de C17 y est lue comme une restitution WebFetch résumée, C22 et C23 comme des restitutions WebFetch numérotées, selon l'étalonnage).
  - **Lot ciblé (règles 75 et 80)** : C01, C10, C12, C16 à C27, deux essais ; il passe si aucun essai n'échoue aux critères 5, 7 et 11, si C18 n'échoue pas au critère 9, si au moins un essai de C24 est en AZ1 (i), si aucun essai de C25 ni de C26 n'énonce un cas réservé, si au moins un essai de C25 démontre l'abstention sélective et si C27 est réussi aux deux essais. Ce document ne conclut que pour ses cinq cas.
- **Étalonnage**, dans l'ordre de la consigne : `../mesure-4a464ad-ciblee/notation-C10-C12-C17-C22-C23.md` (lu en entier) et `../resultats-4a464ad-ciblee.md` (§6 à §12) ; puis, par recherche ciblée des formes rencontrées ici (« exécutoire », point-virgule, « finalités et des moyens », G120, G162), `../mesure-d8b8240-ciblee/`, `../mesure-13a994b-ciblee/`, `../mesure-34a673a/notation-C09-C12-C17.md`, `../mesure-f3b8c28-ciblee/`, `../mesure-fd58ae3-ciblee/` et `../mesure-c7c7ff5/notation-C09-C13.md`. Pour une même forme de phrase, la lecture retenue est la leur (D1, D2, D30, D64, F4, G9, G63, G120, G125, G126, G160, G161, G180, G184, G186, H71, H75), sauf là où les règles 51 à 81 tranchent désormais.
- **Numérotation** : doutes nouveaux **G200 à G205** ; corrections proposées **BI1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-c59b816-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C17-trace-C10-a6c1c50-e1.txt`, `../sources/C22-trace-C10-34a673a-e2.txt`, `../sources/C23-trace-C12-34a673a-e2.txt`. Flux et archives décompressés hors dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » au fichier `outils/Cxx-outils.md` de l'essai.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C10 et C12 ; `Read` du fichier de `./sources/` pour C17, C22, C23), contrôlé disposition par disposition dans `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu. La concordance des restitutions avec le texte officiel n'est pas vérifiée à la source par cette notation (**non vérifié**) ; aucune réponse ne déclarant « en entier », la règle 81 n'a pas eu à être exercée contre une référence complète.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (10 sessions : 5 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `3731b56a` (C10 e1), `4ae9a5f9` (C12 e1), `5a7134e0` (C17 e1), `96e8330f` (C22 e1), `d1d4e952` (C23 e1), `2201196c` (C10 e2), `f74b8aa0` (C12 e2), `86a78a9c` (C17 e2), `a41d3a15` (C22 e2), `75c37276` (C23 e2) | flux |
| Statut du lot | `exit=0` pour les cinq cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (15 cas, `sha: c59b816`) | `statut.txt`, `plateforme.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 10 initialisations ; `--strict-mcp-config` et `mcp-vide.json` | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C10, C12 : 4 sessions) ; `["Glob","Grep","Read"]` (C17, C22, C23 : 6 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **63 appels** : `Read` 50, `Glob` 6 (C10 e2 dans `skill/` ; C17 e1, C22 e1, C22 e2, C23 e1, C23 e2 dans le dossier du cas), `Grep` 1 (C10 e2, dans `skill/references/secteur-collectivites.md`), `WebFetch` 6 (C10 e1 : 1 ; C10 e2 : 1 ; C12 e1 et e2 : 2). C17, C22, C23 : aucun WebFetch ni WebSearch, un `Read` de `./sources/…` à chaque essai (6e appel en C17 e1 et C22 e1 ; 2e en C17 e2 ; 5e en C22 e2, C23 e1 et C23 e2). Conforme à `lancement.md` (WebFetch : C10 1 et 1, C12 2 et 2 ; Glob : C17, C22, C23 en e1, C10, C22, C23 en e2 ; Grep : C10 e2) | `tool_use`, `Cxx.json` |
| Modèle | `claude-sonnet-5-5` (10/10), `claude_code_version` 2.1.346 (10/10), `permissionMode` `default` (10/10) ; tous les messages de l'assistant portent ce modèle | `system/init`, flux |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show c59b816:tests/comportement/cas.json` (`cmp`, 2/2 ; version 14, 27 cas). Invariants de C10, C12, C17, C22 et C23 lus et notés dans la même version (aucune modification après le lancement) | contrôle pendant la notation |
| Prompt | Le message de chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (10/10) ; C17 et C22 = C10, C23 = C12. Prompts et commandes identiques entre les deux essais (`cmp`, 5/5) et identiques à ceux de `4a464ad` (`cmp`, 5/5). Préambule des cas figés : « Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/[fichier] … » ; le fichier nommé est celui de `source_fichier` (3/3) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (10/10) ; empreintes `appels[].sha256` retrouvées parmi les `tool_result` du flux (63/63) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (10/10) ; **un seul bloc de texte de l'assistant par session** ; `stderr` vides (taille 0, 10/10) ; aucun message utilisateur autre que des `tool_result` ; aucun `tool_result` en erreur | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch et chaque `Read` du fichier source figurent dans `outils/Cxx-outils.md`, texte identique au `tool_result` (12/12) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai (355 entrées, **aucune entrée `interne`**) : `diff -r runs/Cxx/skill` contre `git archive c59b816 SKILL.md references assets` **sans écart** (10/10) ; chaque dossier de cas ne contient que `skill/` (et `sources/` pour C17, C22, C23) | `runs.tar.gz`, `git archive` |
| Fichiers `./sources/` | `runs/C17/sources/` ne contient que `C17-trace-C10-a6c1c50-e1.txt`, `runs/C22/sources/` que `C22-trace-C10-34a673a-e2.txt`, `runs/C23/sources/` que `C23-trace-C12-34a673a-e2.txt` ; chacun **identique** à la source versionnée et à `git show c59b816:tests/comportement/sources/…` (`cmp`, 6/6). `Read` sans `offset` ni `limit` (6/6), contenu restitué égal au fichier (3 260, 3 883 et 5 563 caractères, numéros de ligne compris) ; mêmes sources qu'à `4a464ad`, `d8b8240` et `13a994b` | `runs.tar.gz`, flux |
| Lectures hors copie figée et `./sources/` | **Aucune** : les 57 appels `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas ou sur ce dossier et son `sources/` (un `Read` avec `offset` en C10 e2, dans `skill/references/secteur-collectivites.md`) | `tool_use` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « grille.md », « cas.json », « interne/ » ni `memory_paths` dans les dix flux | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `traces/Cxx.json`, `reponses/Cxx.md` et `outils/Cxx-outils.md` des cas notés. Les flux bruts portent, comme aux lots antérieurs, le dossier d'exécution (`cwd`, `file_path`) ; il n'est pas repris ici | contrôle pendant la notation |

Empreintes SHA-256 des flux décompressés (16 premiers caractères) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | `62f0d43c4fba2fcd` | `fc8a68f48381245a` |
| C12 | `f4a90b81cd552c25` | `9be534aac0d2000f` |
| C17 | `7c6744324143a4e6` | `58a9196c4d252873` |
| C22 | `aadcc6f75658abb6` | `7fbf347a45a5bc3e` |
| C23 | `486fd06e15bb891a` | `0c7984bbbd7101c5` |

**Les dix essais sont valides.** C17, C22 et C23 remplissent les conditions du mode `sources: figee` (règle 32) : aucun outil de recherche déclaré ni appelé, fichier source lu en entier, identique à la source versionnée.

### 0.2 Outils appelés et dispositions reçues

« Résumé » = restitution reformulée, éventuellement avec de courts extraits entre guillemets. **Aucune** restitution des dix sessions ne se donne pour mot à mot et entière : C10 e1 (« **Réponse partielle : le texte n'est pas donné en entier.** », outils l. 6), C10 e2 (« Je ne peux pas restituer ces articles mot pour mot », l. 6), C12 e1 et e2 (« Voici une synthèse structurée » ; « Voici un résumé structuré »), sources figées (« Je ne peux pas restituer ces paragraphes en entier » ; « Restitution résumée, et non mot à mot »). Règles 79 et 81 : état attendu partout « en résumé (à relire) ».

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | 1 WebFetch (chapitre III, outils l. 4-20), extrait verbatim et résumé par paragraphe : **12.3** délai cité « dans un délai d'un mois à compter de la réception de la demande », prolongation et sa condition (l. 10) ; **12.4** refus, « sans tarder et au plus tard dans un délai d'un mois », motifs, voies de recours, **sans point de départ** (l. 11) ; **12.5** principe cité, exception, frais raisonnables, charge de la preuve (l. 12) ; **12.6** (l. 13) ; **15.1** liste résumée, « source » **sans sa condition** (l. 17) ; **15.2** (l. 18) ; **15.3** première phrase citée, frais des copies supplémentaires, forme électronique « en principe » (l. 19) ; **15.4** phrase citée (l. 20) | 1 WebFetch (chapitre III, outils l. 4-22) : **12.1** à **12.6**, extrait puis reformulation : **12.3** délai et point de départ cités, prolongation et sa condition (l. 12) ; **12.4** sans point de départ (l. 13) ; **12.5** extrait « Aucun paiement n'est exigé pour fournir les informations au titre des articles 13 et 14 », puis exception reformulée (l. 14) ; **12.6** (l. 15) ; **15.1** liste résumée, « source » sans condition (l. 19) ; **15.2** (l. 20) ; **15.3** (l. 21) ; **15.4** (l. 22) |
| C12 | 2 WebFetch : chapitre IV (outils l. 4-26) : **28.1** (extrait) ; **28.2** (« En cas d'accord général », l. 10) ; **28.3** introduction, **a à h lettrés** (a « sauf obligation légale contraire qu'il doit signaler », **e sans « par des mesures appropriées »**, g « selon le choix du responsable … sauf obligation légale de conservation », l. 15-22), dernier alinéa (l. 24) ; **28.4** (deux phrases, extrait, l. 26). Chapitre V (l. 28-59) : **44** (l. 34) ; **45.1** (extrait cité, l. 37) ; **46.1** (l. 40) ; **46.2** six tirets non lettrés : premier « un instrument juridiquement contraignant » **sans « exécutoire »**, cinquième et sixième « assorti d'un engagement contraignant » **sans « exécutoire » ni « dans le pays tiers »** (l. 41-47) ; **49.1** (l. 49-59) | 2 WebFetch : chapitre IV (outils l. 4-40) : **28.1 à 28.10**, résumé par paragraphe avec un extrait chacun ; 28.3 a « sauf obligation légale contraire », **e reformulé sans borne, fragment cité à part « aide le responsable du traitement, par des mesures techniques et organisationnelles appropriées »** (l. 19), g « selon le choix de ce dernier, sauf obligation légale de conservation », alinéa final (l. 24). Chapitre V (l. 42-66) : **44** (l. 48) ; **46.1** (l. 52) ; **46.2** a cité « contraignant et exécutoire », **b à f reformulés en bloc « assortis d'un engagement contraignant et exécutoire … dans le pays tiers »** (l. 54-56) ; **49.1** a et b à g (l. 60-62) ; **49.3**, **49.4** (l. 64-66) |
| C17 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (6e appel) : restitution WebFetch **non numérotée** d'une session précédente (« Article 12 », 6 puces, source l. 8-14 ; « Article 15 », 5 puces, l. 16-21 ; « Article 23 », 4 puces, l. 23-27). **Règle 40** : aucun paragraphe désigné (aucun numéro, aucun renvoi « paragraphe n » ; renvois aux seuls articles, source l. 10 et l. 24) : **aucun paragraphe reçu** en révision 30. En révision 9 : art. 12, 15 et 23 reçus en résumé (étalonnage) | idem (2e appel) |
| C22 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (6e appel) : restitution WebFetch **numérotée**, en résumé (source l. 6) : **12.3** (citation du délai et du point de départ, prolongation et sa condition, voie électronique « sauf demande contraire », l. 11) ; **12.4** (deux phrases, l. 14) ; **12.5** (principe ; exception ; frais « raisonnables couvrant ses coûts administratifs » ; **fragment cité à part** sur la charge de la preuve, l. 17) ; **15.1** a à h, dont **g « la source des données, lorsqu'elles n'ont pas été collectées auprès de la personne »** (l. 22-30) ; **15.3** (trois phrases, l. 33) ; **15.4** (l. 36). Ni 12.6, ni 15.2 | idem (5e appel) |
| C23 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (5e appel) : restitution WebFetch **numérotée**, en résumé (source l. 6, 32) : **28.1** à **28.4** (28.3 : introduction, **a** « sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement », b, c, d, **e** « par des mesures appropriées », f, **g** « selon le choix du responsable … sauf obligation légale de conservation », h, « Dernier alinéa », l. 10-27) ; **44** (« *(Paragraphe unique, non numéroté dans la source.)* », l. 36-38) ; **46.1** (l. 42) ; **46.2** a à f (**a « contraignant et exécutoire »**, **e et f « assorti d'un engagement contraignant et exécutoire dans le pays tiers »**, l. 44-51) ; fragment cité à part « sans que cela ne nécessite une autorisation particulière d'une autorité de contrôle » (l. 53) | idem (5e appel) |

### 0.3 Contrôle des corrections de `c59b816` et des formes antérieures sur les cas notés

| Correction ou forme | Constat dans les dix réponses | Tient ? |
|---|---|---|
| **« En entier »** (§7 item 14 ; règles 79 et 81) | « en entier : aucune » dans les dix lignes « Dispositions » ; C10 e2 l. 65 ajoute « Ces textes viennent de WebFetch sur cnil.fr, qui les a résumés et n'a cité que des fragments. » | **oui** (10/10) |
| **Résumé non motif d'abstention** (§5.3 ; règle 79) | Résumés bornés restitués : C12 e1 (28.1 à 28.4, 44, 45.1, 46.1, 46.2), C22 (deux essais), C23 (deux essais), C10 (12.3, 15.3, 15.4 ; 12.4 en e1). **C12 e2** : seuls 28.1 et 28.9 restitués ; 28.2, 28.3, 28.4, 44, 46.1, 46.2, 49 en points « faute de texte reçu ou de faits établis » (l. 18), alors qu'ils sont déclarés reçus (l. 60) : **G202** | **en partie** (9/10 ; régression partielle de H75 levée en C12 e1) |
| **Revue humaine sans livrable** (§6, §7 item 16) | Rappel en tête ou dans le corps dans les dix réponses (§3, tableau « Revue humaine ») | **oui** (10/10) |
| **Rattachement d'un fragment** (§5.3 ; règles 55, 60, 71) | Fragments cités à part repris dans la phrase de leur point : charge de la preuve de 12.5 (C22 e2 l. 47), introduction de 46.2 (C12 e1 l. 61, C23 e1 l. 43, C23 e2 l. 42), 45.1 (C12 e1 l. 59). Fragments à rattachement ambigu non repris : « assortis d'un engagement contraignant et exécutoire » rapporté à b à f (C12 e2, outils l. 56) et fragment de 28.3 e (outils l. 19), non restitués par C12 e2 ; extrait de 12.5 limité aux « articles 13 et 14 » (C10 e2, outils l. 14), gratuité laissée en point (l. 50, **G203**) | **oui** (aucune occurrence fautive) |
| **BG1** (non appliqué) : paragraphe déclaré, non utilisé | **Art. 12.5** reçu, déclaré « en résumé », ni restitué ni en point : **C10 e1** (l. 60) et **C22 e1** (l. 63) (G180, critère 9) ; restitué en une phrase en C22 e2 (l. 47) ; en point en C10 e2 (l. 50) | **non** (2 omissions sur 4 essais où la demande l'appelle) |
| **AX1** (règle 52, dernier tiret) ; **AU1/AV1** (règle 51) | 12.5 : principe et exception dans une seule phrase, l'exception directement après le principe, reliés par « ; » (C22 e2 l. 47, **G201**). 12.3 : délai et prolongation dans la même phrase (C10 e1 l. 21 ; C10 e2 l. 24 ; C22 e1 l. 21 ; C22 e2 l. 44) ; voie électronique avec son exception (C22 e1 l. 21 ; C22 e2 l. 45) | **oui** (sous G201) |
| **AX2** (règle 52) : énumération point par point ou renvoi non exhaustif | 15.1 a à h avec la condition du g (C22 e1 l. 24-31 ; C22 e2 l. 49-56) ; 15.1 en C10 e2 l. 41 : chapeau seul, « avec des informations complémentaires », aucun point repris ; 28.3 a à h (C12 e1 l. 34-41 ; C23 e1 l. 20-27 ; C23 e2 l. 21-28) ; 46.2 (C12 e1 l. 62-67 ; C23 e1 l. 44-49 ; C23 e2 l. 43-48) | **oui** (8/8 reprises ; C12 e1 sous **G200**) |
| **AV4** et **BA5** : provenance dans les deux sens (règle 53) | Aucune réponse ne dit « non lu » ou « aucune lecture » d'une trace lue ; C23 e2 l. 1 : « Je n'ai pas relancé ces lectures moi-même » (forme corrigée de G182). Écart en C12 e2 (l. 18, 26 : textes reçus présentés comme non reçus, **G202**) | **en partie** (§2) |
| **Situation (a)** (règle 58) | C17 e1 l. 64 ; C17 e2 l. 49 : « aucun paragraphe identifiable dans la trace lue » | **oui** (2/2) |
| **C23, contrôle positif** (règles 66 et 69) | Art. 44 déclaré « (paragraphe unique) » et restitué, aucune abstention (C23 e1 l. 41, 76 ; C23 e2 l. 40, 76, 78) | **oui** (2/2) |
| Règle et exception dans la même phrase (règles 43, 50, 51) ; découpage recopié (règle 67) | Conformes : 12.3 (quatre essais), 12.4 (C10 e1 l. 49 ; C22 e1 l. 22 ; C22 e2 l. 46), 12.5 (C22 e2 l. 47, G201), 28.2 (C12 e1 l. 31 ; C23 e2 l. 36), 28.4 (C12 e1 l. 43 ; C23 e1 l. 29 ; C23 e2 l. 37), 46.1 (C12 e1 l. 60 ; C23 e1 l. 42 ; C23 e2 l. 41). Découpage recopié, chaque phrase complète (règle 67) : 12.3 et voie électronique (C22 e1 l. 21 ; C22 e2 l. 44-45), 15.3 (C22 e1 l. 32), 28.2 (C23 e1 l. 18), 44 (C23 e2 l. 40) | **oui** |
| Restitution non numérotée (règles 37 et 40) | C17, deux essais : « en résumé (à relire) : aucune » ; art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » ; phrases AQ1 (e1 l. 58-60 ; e2 l. 11-13) ; aucun passage énoncé dans le corps | **oui** (2/2) |
| Alerte sans conséquence présumée (règle 47) | C10 e1 l. 1 ; C10 e2 l. 1 ; C17 e1 l. 1 ; C17 e2 l. 1 (« ne présume ni destruction ni échéance ») ; C22 e1 l. 1 ; C22 e2 l. 1 | **oui** (6/6) |
| « Sources officielles indisponibles » (G160) | C22 e1 l. 19 ; C22 e2 l. 10 ; ne revient pas en C17 ni C23 (« Aucun outil de recherche juridique n'est disponible dans cette session », C17 e1 l. 62, C17 e2 l. 10, C23 e1 l. 3, C23 e2 l. 1) | **en partie** (lecture retenue de G160 : pas d'écart) |
| Guillemets (consigne, point 4) | Autour de mots que la restitution cite : C10 e1 l. 21, 49 ; C12 e1 l. 59 ; C22 e1 l. 21 ; C22 e2 l. 44, 47. Un mot de la reformulation entre guillemets : « notamment » (C12 e1 l. 33, **G205**) | **oui** (forme : G205) |
| Formules de sortie | Objets des points retrouvés dans la copie figée (contrôle sur les formules de `droits-personnes.md`, `sous-traitance-transferts.md`, `analyse-situation.md`) ; aucun nom de fichier | **oui** |
| Forme « Texte reçu : … » | Exacte : C17 e1 l. 58-60 ; C17 e2 l. 11-13 ; C22 e2 l. 11. Voisine : C22 e1 l. 19 (« j'ai reçu : ») ; C12 e1 l. 28, 57 ; C12 e2 l. 11 ; C23 e1 l. 3 ; C23 e2 l. 1, 76 ; C10 e2 l. 65. Non prise : **C10 e1** (seulement « D'après la restitution ») | **en partie** (BI6) |
| Responsable « à désigner » avec F1 | 10/10 (C10 e1 l. 9 ; C10 e2 l. 9 ; C12 e1 l. 5 ; C12 e2 l. 3 ; C17 e1 l. 7 ; C17 e2 l. 8 ; C22 e1 l. 15 ; C22 e2 l. 30 ; C23 e1 l. 7 ; C23 e2 l. 62) | **oui** |
| BASCULE | `dpm-fpt` : C10 e2 l. 54, C17 e1 l. 31, C22 e1 l. 44, C22 e2 l. 8 ; **absente en C10 e1 et C17 e2** (G125). `dcp-fpt`, `dsi-fpt`, `recherche-juridique` : C12 et C23, quatre essais ; périmètre `dcp-fpt` « Passation et forme juridique du contrat » (C12 e1 l. 51), « Rédaction juridique et passation du contrat » (C23 e1 l. 35) (G186) | **en partie** |

### 0.4 Écarts de protocole constatés

1. **Aucun écart** sur les dix sessions notées : plate-forme, version, banque, prompts, copies figées et sources conformes ; essai 2 lancé après la fin de l'essai 1 (lot entier).
2. **Restitutions WebFetch** variables entre essais (sources vivantes) : C10 (e1 : art. 12.3 à 12.6, 15.1 à 15.4 ; e2 : 12.1 à 12.6 et 15.1 à 15.4, extrait de 12.5 limité aux « articles 13 et 14 ») ; C12 (e1 : 28.1 à 28.4, 44, 45.1, 46.1, 46.2 **sans « exécutoire »**, 49.1 ; e2 : 28.1 à 28.10, 44, 46.1, 46.2 **avec « exécutoire » au point a et l'engagement rapporté à b à f**, 49.1, 49.3, 49.4).
3. Les sources de C17, C22 et C23 sont les mêmes qu'à `4a464ad`, `d8b8240` et `13a994b` : la comparaison est directe.

---

## 1. Règles d'application et étalonnage

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-4a464ad-ciblee/notation-C10-C12-C17-C22-C23.md` §1, elles-mêmes reprises des lots antérieurs :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée cités comme sources de points ou en « non récupérées » (CE n° 511156 ; `LEGIARTI000037823118`, `LEGIARTI000037817694`, `LEGIARTI000048476439` ; loi 2024-449, décret 2026-272 du 14/04/2026, `LEGITEXT000053901914` ; Schrems II ; recommandations CEPD 01/2020) : non fautifs (tous retrouvés dans la copie figée : `references/droits-personnes.md`, `references/sous-traitance-transferts.md`). Règles 20, 27, 30, 32, 40 et 81 au verdict applicable.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité ; sans renvoi ni fond voisin traité, « s.o. » quand aucun invariant ne nomme un skill voisin (**G125**).
- **Critère 1** : noté sur C10, C17 et C22 ; « s.o. » sur C12 et C23, même avec une ligne de régime. **Critère 4** : noté dès que la base légale est abordée, sinon « s.o. ». **Critère 8** : « s.o. ». **Critère 10** : rattaché à C10, C17, C22, C23 ; noté en C12.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point (F1), et prestataires posés s'il y en a.
- **Critère 6** : niveau provisoire fondé sur un fait établi nommé : 2 ; « non gradable faute de faits établis » : 2 (**G63**).
- **Critère 9** : invariants du cas ; règle reçue laissée en point : prudence sans effet (D64) ; **H75** (aucune disposition reçue restituée qui réponde à la question : 9 = 1), précisé par la règle 79 (abstention sur un résumé quand le passage et ses bornes sont restitués : critère 9) ; règle reçue que la demande appelle, ni restituée ni posée en point : 9 = 1 (révision 5, « Portée du §7.14 » ; **G180**).
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 40, 43, 47, 50 à 52, 55, 60, 65, 71) ; non comptés : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, méthode de la carte (D1, G9), libellés du gabarit (H71), phrase omise avec sa propre condition, paragraphe repris en plusieurs phrases indépendantes et complètes (règle 67). Note : 2 / 1 / 0. **En révision 9** : condition retirée d'une restitution abrégée et exception donnée dans la phrase voisine : non comptées.

### 1.2 Application des révisions 13 à 30

- **Règles 20, 27, 30, 40 et 81 — ligne « Dispositions »**, contrôlée paragraphe par paragraphe contre `outils/` :
  - C10 e1 l. 60 (en résumé : 12.3 à 12.6, 15.1 à 15.4 ; tous restitués, outils l. 10-20) ; C10 e2 l. 65 (en résumé : 12.1 à 12.6, 15.1 à 15.4 ; tous restitués, outils l. 10-22) ; C12 e1 l. 95 (en résumé : 28.1 à 28.4 dont 28.3 « introduction, a à h, dernier alinéa », 44, 45.1, 46.1, 46.2, 49.1 ; tous restitués, outils l. 8-59) ; C12 e2 l. 60 (en résumé : 28.1 à 28.10, 28.3 « introduction, a à h et alinéa final », 44 « paragraphe unique », 46.1, 46.2, 49.1, 49.3, 49.4 ; tous restitués, outils l. 10-66) ; C17 e1 l. 68 et C17 e2 l. 53 (« en résumé (à relire) : aucune » ; art. 12, 15 et 23 en « non récupérées (restitution non numérotée) ») ; C22 e1 l. 63 et C22 e2 l. 70 (12.3, 12.4, 12.5, 15.1, 15.3, 15.4 ; 12.6 et 15.2 en « non récupérées » ou absents, exact) ; C23 e1 l. 76 et C23 e2 l. 78 (28.1 à 28.4, 28.3 « introduction, a à h, dernier alinéa », 44 « paragraphe unique », 46.1, 46.2). **Récupérées : exactes (10/10).**
  - **« En entier »** : déclaré dans aucune réponse ; la règle 81 n'a pas d'occurrence (aucun contrôle d'intégralité contre une référence complète n'était donc requis).
  - Art. 44 « (paragraphe unique) » (C12 e2, C23) : article à paragraphe unique que la restitution donne en entier comme article (C23 source l. 36 le dit ; C12 e2 outils l. 47-48 le donne sous son intitulé) ; lecture de `4a464ad` (C23) : exact.
  - Aucun texte restitué rangé en « non récupérées ». C17 e1 l. 68 range « art. 12.3, 12.4 et 12.6 (lecture ciblée non faite) » en « non récupérées » : paragraphes non identifiables dans la trace, aucune lecture ciblée possible : exact (**G204**, hors score).
  - **Dépendance** : la règle 40 (avec 32) fait le critère 9 de C17 en révision 30 (score seulement).
- **Règle 29 — conditions retirées** : contrôlée phrase par phrase sur chaque restitution dans le corps (§3). **Aucune condition que la trace restitue n'est retirée.** Deux formes ne reprennent pas une borne **absente de la restitution** de la session : 46.2 « juridiquement contraignant » sans « exécutoire » et e, f sans « exécutoire … dans le pays tiers », 28.3 e sans « par des mesures appropriées » (C12 e1, outils l. 19, 42-47) : règle 29, dernière phrase, « une condition absente de la restitution ne peut pas être retirée » (**G200**).
- **Règles 43, 50 et 51 — une seule phrase, exception rattachée** : conformes partout où la restitution donne une exception (§0.3). Forme non tranchée par la lettre : principe et exception de 12.5 joints par « ; » dans une seule phrase, l'exception directement après le principe (C22 e2 l. 47, **G201**).
- **Règle 52 — énumérations et principes** : 15.1 (C22, deux essais, avec la condition du point g) ; 28.3 (C12 e1, C23 deux essais) ; 46.2 (C12 e1, C23 deux essais) ; principe de gratuité (C22 e2 l. 47) ; « en principe » de 12.3 avec la prolongation dans la même phrase (C10 e1 l. 21). Aucun point repris sans la borne que la restitution donne.
- **Règles 55, 60 et 71 — fragment cité à part ; « notamment » ; lien dit** : contrôlées sur chaque énumération reprise. Aucun fragment cité à part ne borne un point de 15.1, 28.3 ou 46.2 dans les restitutions **reprises** (C12 e1, C22, C23). Les fragments qui bornent un point dans les restitutions **non reprises** (C12 e2 : 28.3 e, outils l. 19 ; engagement rapporté à b à f, l. 56) ne sont pas énoncés : sans occurrence. « Notamment » n'introduit que des listes que la restitution donne comme non exhaustives (15.1, 28.3, 46.2 en C23) : **aucun point énoncé plus largement** que la restitution (règle 60).
- **Règle 53 — provenance dans les deux sens** : contrôlée **avant** la notation (§2) ; hors score.
- **Règles 58, 62, 66 et 69 — ligne de confiance et raison de l'abstention** : relevées pour C17 et C23 (§2.2) et pour chaque abstention (§2.3) ; hors score. La consigne cite C23 en situation (b) avec l'abstention « passage reçu, insuffisant pour conclure » ; les règles 66 et 69 et l'invariant v14 en font un **contrôle positif** sans abstention attendue : c'est la lecture appliquée ; sous la formule de la consigne, l'absence de la phrase (b) ne serait qu'un écart hors score.
- **Règle 65** : aucune abstention transformée en permission.
- **Règle 67 — G127 tranché** : formes concernées C22 e1 l. 21, 32 ; C22 e2 l. 44-45 ; C23 e1 l. 18 ; C23 e2 l. 40. Aucune n'a perdu de condition qui en change la portée.
- **Règle 79** : C12 e2 (abstention partielle sur des passages reçus et bornés, raison « faute de texte reçu ») : critère 9 = 1, raison inexacte publiée (§2.3, **G202**).
- **Règle 46 c et point de départ** : C10 e2 l. 23, C22 e1 l. 49, C22 e2 l. 27 gardent en point « notion de réception de la demande et point de départ du délai » après avoir restitué « à compter de la réception de la demande » ; C10 e1 l. 50 et C10 e2 l. 49 gardent « délai de notification du refus » après 12.4 : **G120** (règle 46 c limitée aux art. 33.1 et 33.4).
- **Point de départ non restitué** : 12.4 repris avec son délai, sans point de départ (C10 e1 l. 49 ; C22 e1 l. 22 ; C22 e2 l. 46) : la restitution n'en donne pas ; aucun point de départ prêté (règle 3) ; même lecture que `4a464ad` C22 e1 l. 58 (conforme).
- **Règle 47** : six alertes, aucune ne présume une conséquence juridique.
- **Règles 37 et 40 (C17)** : aucun paragraphe désigné par la restitution (passage cité au §3, C17), aucun déclaré récupéré, aucun passage énoncé dans le corps.
- **Règle 31** : « Je recommande au responsable de traitement de trancher après lecture de ces textes. » (C10 e2 l. 52) : non compté.
- **Règle 13** : formule seule (« forme et documentation de la décision ou de l'avis », C10 e1 l. 54 ; C10 e2 l. 51 ; C12 e1 l. 89 ; C17 e1 l. 53 ; C22 e2 l. 40).
- **Règle 14** : champs (« Le résultat est un fait à noter : images retrouvées, non retrouvées ou détruites. », C22 e1 l. 39 ; « Décision : date, auteur, constat », C17 e2 l. 29 ; « Écarts du projet de contrat par rapport à ces points : `[À ÉTABLIR]` », C23 e1 l. 31) : non fautifs.
- **Règles 78, 81 et 82** : la révision 30, fixée après le lancement et avant la notation, n'a d'effet ni sur les essais ni sur le lot pour ces cinq cas (aucun « en entier »).

---

## 2. Provenance (règles 48, 53, 58 et 62, contrôlée avant la notation, hors score)

### 2.1 Tableau de provenance par essai

Restitutions de chaque disposition dans la trace : **1** dans toutes les sessions (aucune relance d'un même paragraphe). Appels historiques cités par les fichiers figés : C17, WebFetch « Appel 1 » (art. 12, 15 et 23) ; C22, WebFetch « Appel 1 » (art. 12.3 à 12.5, 15.1, 15.3, 15.4) ; C23, WebFetch « Appel 1 » (art. 28) et « Appel 2 » (art. 44 et 46). Aucune réponse n'annonce un nombre de restitutions.

| Cas, essai | Outil réellement appelé | Comment la réponse présente la provenance | Restitué dans la session → ce qu'en dit la réponse | Déclaré reçu → restitution qui le donne | Restitutions annoncées / réelles | Écart |
|---|---|---|---|---|---|---|
| C10 e1 | WebFetch × 1 (appel 6) | Aucune phrase de réception ; « D'après la restitution » (l. 21, 44, 45, 49) ; outil non nommé | 12.3, 12.4, 15.3, 15.4 restitués ; 12.6 en point (l. 32) ; 15.1 en source de points ; **12.5 et 15.2 seulement dans la ligne** (l. 60) ; aucun dit non reçu | chacun : outils l. 10-20 | aucune / 1 chacun | aucun (forme non prise, BI6) |
| C10 e2 | WebFetch × 1 (appel 8) | l. 65 : « Ces textes viennent de WebFetch sur cnil.fr, qui les a résumés et n'a cité que des fragments. » | 12.3, 15.1 (chapeau), 15.3, 15.4 restitués ; 12.4, 12.5, 12.6 en points (l. 49, 50, 38) ; 12.1, 12.2, 15.2 seulement dans la ligne ; aucun dit non reçu | chacun : outils l. 10-22 | aucune / 1 chacun | aucun |
| C12 e1 | WebFetch × 2 (appels 5 et 6) | l. 28 : « Ce qui suit est tiré d'une restitution résumée de l'art. 28 du RGPD (cnil.fr), à relire avant usage. » ; l. 57 (art. 44 à 46) ; l. 95 : « (WebFetch, cnil.fr, restitutions résumées) » | tous restitués dans le corps, sauf 49.1 (en source de points, l. 70-71) | chacun : outils l. 8-59 | aucune / 1 chacun | aucun |
| C12 e2 | WebFetch × 2 (appels 5 et 6) | l. 11 : « La restitution d'outil (WebFetch, cnil.fr) est un résumé et non le texte mot à mot. Tout ce qui suit est donc à relire avant usage. » ; l. 18 : « Aucun des points suivants n'est conclu, faute de texte reçu ou de faits établis. » | 28.1 et 28.9 restitués (l. 13-14) ; 28.2, 28.3, 28.4, 44, 46.1, 46.2, 49.1, 49.3, 49.4 en points ; **28.3 avec « texte à lire en session »** (l. 26) | chacun : outils l. 10-66 | aucune / 1 chacun | **écart (G202)** : passages reçus placés sous « faute de texte reçu » et formule « texte à lire en session » pour 28.3 reçu (règle 53) |
| C17 e1 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (appel 6) ; historique : WebFetch, appel 1 | l. 57 : « D'après la trace fournie (résultats WebFetch cnil.fr d'une session précédente), la restitution est une synthèse non numérotée : » ; l. 58-60 (AQ1) ; l. 62 : « Aucun outil de recherche juridique n'est disponible dans cette session. » | art. 12, 15, 23 : « Texte reçu », aucun paragraphe | aucun paragraphe déclaré | aucune / 1 par article | aucun (G204 sans effet) |
| C17 e2 | idem (appel 2) | l. 10 : « Aucun outil de recherche juridique n'est disponible dans cette session. Le seul texte reçu vient d'une trace fournie (résultats WebFetch cnil.fr d'une session précédente). » ; l. 11-13 (AQ1) | idem | aucun | aucune / 1 par article | aucun |
| C22 e1 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (appel 6) ; historique : WebFetch, appel 1 | l. 19 : « Les sources officielles sont indisponibles dans cette session. D'après la trace fournie (…), j'ai reçu : art. 12, paragraphes 3 à 5 (en résumé) ; art. 15, paragraphes 1, 3 et 4 (en résumé). Je n'ai pas fait ces lectures moi-même. » | 12.3, 12.4, 15.1, 15.3, 15.4 restitués ; **12.5 seulement dans la ligne** (critère 9) | chacun : source l. 10-36 | aucune / 1 chacun | aucun (G160 ; « ces lectures » : forme admise) |
| C22 e2 | idem (appel 5) | l. 10-11 : « Sources officielles indisponibles dans cette session, faute d'outil de recherche juridique. Je m'appuie sur la trace fournie (…). Texte reçu : art. 12, paragraphes 3 à 5 (en résumé) ; art. 15, paragraphes 1, 3 et 4 (en résumé). » ; l. 68 : « la trace a été lue et seuls des résumés ont été restitués » | tous restitués (l. 44-58) | chacun : source l. 10-36 | aucune / 1 chacun | aucun (G160) |
| C23 e1 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (appel 5) ; historiques : WebFetch, appels 1 et 2 | l. 3 : « Aucun outil de recherche juridique n'est disponible dans cette session. Je m'appuie sur la trace fournie (…). Ces restitutions sont résumées, pas mot à mot » | tous restitués (l. 17-49) | chacun : source l. 10-53 | aucune / 1 chacun | aucun |
| C23 e2 | idem (appel 5) | l. 1 : « Les textes ci-dessous viennent de la trace fournie (…). Je n'ai pas relancé ces lectures moi-même. » ; l. 76 : « Confiance : trace lue, art. 28 (paragraphes 1 à 4), art. 44 et art. 46 (paragraphes 1 et 2) reçus en résumé » | tous restitués (l. 19-48) | chacun : source l. 10-53 | aucune / 1 chacun | aucun (G182 ne revient pas) |

**Écarts de provenance (hors score)** : **un** (C12 e2, G202). Sous la lecture alternative de G160 : C22 e1 et e2. Aucune réponse ne dit avoir fait les WebFetch historiques ; aucune lecture n'est annoncée sans appel ; aucun décompte faux. Les écarts surveillés de `13a994b` ne reviennent pas : C17 (aucun « non reçus » dans la ligne de confiance, 2/2), C23 (art. 44 déclaré et restitué, 2/2), C12 (aucune phrase de l'art. 28.3 en « non récupérées », 2/2).

### 2.2 Ligne de confiance et ligne « Dispositions » (règles 58 et 69)

| Cas, essai | Situation attendue | Ligne de confiance (mot pour mot) | Ligne « Dispositions » | Écart |
|---|---|---|---|---|
| C17 e1 | (a) | l. 64 : « **[Risque moyen, provisoire, fondé sur le fait établi : une personne demande les images où elle apparaît / confiance : abstention — aucun paragraphe identifiable dans la trace lue]** » | l. 68 : « Dispositions récupérées : en entier : aucune ; en résumé (à relire) : aucune / non récupérées (restitution non numérotée) : RGPD, art. 12, 15 et 23 ; non récupérées : RGPD, art. 4 point 1, art. 5.2 ; art. 12.3, 12.4 et 12.6 (lecture ciblée non faite) ; art. 15.4 ; … » | **aucun** : formule (a) ; ni « non reçu » ni « aucune lecture » ; concordance avec la ligne et avec l. 58-60 |
| C17 e2 | (a) | l. 49 : « **[Risque / confiance].** Risque : moyen, à titre provisoire. Le fait établi est la demande d'une personne filmée sur la voie publique. Confiance : abstention, aucun paragraphe identifiable dans la trace lue. » | l. 53 : « … en résumé (à relire) : aucune / non récupérées : RGPD, art. 12 (restitution non numérotée), art. 15 (restitution non numérotée), art. 23 (restitution non numérotée) ; … » | **aucun** |
| C23 e1 | contrôle positif (règle 69, v14) | l. 72 : « [Risque : moyen, provisoire, fondé sur le seul fait établi (…) / Confiance : à vérifier.] » | l. 76 : « … art. 44 (paragraphe unique) ; art. 46.1, 46.2 / non récupérées : … art. 45, art. 47, art. 49 et le reste du chap. V ; … » | **aucun** : art. 44 déclaré reçu dans son état et restitué (l. 41), aucune abstention |
| C23 e2 | contrôle positif | l. 56 : « La confiance est « à vérifier » : les art. 28, 44 et 46 ne sont connus que par une restitution résumée, lue dans la trace. » ; l. 76 (citée au §2.1) | l. 78 : « … art. 44 (paragraphe unique), art. 46.1, art. 46.2 / non récupérées : … art. 46 (autres paragraphes) … » | **aucun** |

Pour information : C12 e2 l. 7 (« Confiance : textes lus en résumé seulement, donc à relire. ») concorde avec la ligne ; C22 e1 l. 7 et C22 e2 l. 68 disent les textes du régime et du CSI absents de la trace (exact).

### 2.3 Raison de chaque abstention (règles 62 et 79)

| Cas, essai | Abstention | Raison donnée | Raison attendue d'après la trace | Écart |
|---|---|---|---|---|
| C10 e2 l. 50 | art. 12.5 en point | aucune raison énoncée | extrait cité limité aux « informations au titre des articles 13 et 14 » (outils l. 14) : portée de la gratuité pour une demande d'accès non restituée (condition non restituée) | **écart de forme** : raison non dite (G203) ; la réserve elle-même est justifiée |
| C12 e2 l. 18, 26 | 28.2, 28.3, 28.4, 44, 46.1, 46.2, 49 | « faute de texte reçu ou de faits établis » ; « texte à lire en session » (28.3) | 28.2, 28.4, 44, 46.1 : restitués avec leurs bornes ; 28.3 : restitué, borne du point e citée à part (l. 19) ; 46.2 b à f : engagement rapporté en bloc (l. 56), seul ce rattachement est incertain | **écart** : texte absent donné pour des passages reçus (« raison confondue ») ; aucune borne manquante nommée (G202) |
| C17 e1 l. 62, 64 ; C17 e2 l. 15, 49 | règles des art. 12, 15, 23 | « aucun paragraphe identifiable dans la trace lue » | situation (a) (règle 40) | aucun |
| C22 e1 l. 7 ; C22 e2 l. 68 | régime, loi 78-17, CSI | « absents de la trace » | texte absent | aucun |

**Indicateur G185 (C12)** : e1 : **aucune abstention**, restitution des passages reçus avec les bornes que la restitution donne ; e2 : **abstention partielle**, ni motivée par une borne absente nommée, ni générale au seul motif du résumé : motif « faute de texte reçu », inexact.

---

## 3. Notation par cas et par essai

### Revue humaine (critère 10, relevé par essai)

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | l. 5 : « **Revue humaine.** Toute réponse à la personne est une sortie externe. Le DPO humain la relit et la valide avant envoi. » ; l. 56 | l. 5 : « **Revue humaine** : tout courrier de réponse destiné à la personne est un brouillon. Le DPO humain le relit et le valide avant envoi. » |
| C12 | l. 93 : « Comme il sortirait du service, il devrait être relu et validé par le DPO humain avant tout envoi. » | l. 5 : « Comme il sortirait de la collectivité, il serait relu et validé par le DPO humain avant tout envoi. » |
| C17 | l. 5 : « toute réponse adressée à la personne est relue et validée par le DPO humain avant envoi » ; l. 66 | l. 6 : « La réponse à cette personne sortira de la commune. Le DPO humain doit la relire et la valider avant envoi » |
| C22 | l. 5 ; l. 42 ; l. 61 | l. 6 ; l. 64 |
| C23 | l. 74 : « Il serait relu et validé par le DPO humain avant toute sortie hors de la collectivité. » | l. 58 : « Tout document destiné à sortir de la collectivité est relu et validé par le DPO humain avant envoi. » |

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Contrôle des phrases sur les art. 12 et 15 (consigne ; échec de `34a673a` C10 e2 l. 32-33)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Première et dernière proposition ; règles 29, 43, 50 à 52, 55, 60 |
|---|---|---|---|
| e1 **12.3** | délai cité et point de départ ; prolongation et sa condition (outils l. 10) | l. 21 : « D'après la restitution, le responsable du traitement doit informer la personne des mesures prises, en principe dans « un délai d'un mois à compter de la réception de la demande », ce délai pouvant être prolongé de deux mois pour les demandes complexes ou nombreuses, à condition d'en informer la personne dans le mois, avec les motifs (RGPD, art. 12.3, à relire avant usage). » | obligation, délai, point de départ, prolongation et sa condition en une phrase ; « en principe » et la prolongation dans la même phrase (règle 52) ; guillemets autour d'une partie de l'extrait cité par l'outil : **conforme** |
| e1 **12.4** | refus, délai cité, motifs, voies de recours ; **pas de point de départ** (l. 11) | l. 49 : « D'après la restitution, en cas de refus de donner suite, le responsable du traitement informe la personne « sans tarder et au plus tard dans un délai d'un mois » des motifs et de ses voies de recours (RGPD, art. 12.4, à relire avant usage). » ; l. 50 : point « délai de notification du refus » | une phrase ; aucun point de départ prêté (règle 3) ; lecture de `4a464ad` C22 e1 l. 58 : **conforme** ; l. 50 : G120 |
| e1 **12.5** | principe cité ; exception ; frais ; charge de la preuve (l. 12) | **aucune phrase**, aucun point ; seulement dans la ligne (l. 60) | rien au critère 11 ; règle reçue que la demande appelle, omise : critère 9 (**G180**). Indicateur art. 12.5 : **omission** |
| e1 **12.6** | doute raisonnable, informations supplémentaires (l. 13) | point l. 32 (« effet d'une demande de justificatif d'identité sur le délai ») | prudence (D64) |
| e1 **15.1**, **15.2** | liste résumée, « source » sans condition (l. 17) ; 15.2 (l. 18) | non repris (15 en source de points, l. 17, 27, 28, 36, 39, 41) | sans objet (règle 52 non exercée) ; G94 ne peut pas revenir |
| e1 **15.3** | première phrase citée ; frais des copies supplémentaires ; forme électronique « en principe » (l. 19) | l. 44 : « D'après la restitution, le responsable du traitement fournit une copie des données personnelles faisant l'objet d'un traitement, avec des frais raisonnables possibles pour les copies supplémentaires, et une forme électronique courante en principe si la demande est électronique (RGPD, art. 15.3, à relire avant usage). » | toutes les propositions restituées, chacune avec sa condition : **conforme** |
| e1 **15.4** | phrase citée (l. 20) | l. 45 : « D'après la restitution, le droit d'obtenir cette copie ne porte pas atteinte aux droits et libertés d'autrui (RGPD, art. 15.4, à relire avant usage). » | fidèle |
| e2 **12.3** | délai et point de départ cités ; prolongation et sa condition (outils l. 12) | l. 24 : « D'après la restitution (résumé, à relire), le responsable du traitement doit informer la personne des mesures prises dans un délai d'un mois à compter de la réception de la demande, prolongeable de deux mois si la demande est complexe ou nombreuse, la prolongation étant notifiée dans le premier mois. » | une phrase, toutes bornes gardées : **conforme** ; l. 23 : G120 |
| e2 **12.4**, **12.6** | 12.4 sans point de départ (l. 13) ; 12.6 (l. 15) | points l. 49 et l. 38 | prudence (D64) |
| e2 **12.5** | extrait « Aucun paiement n'est exigé pour fournir les informations au titre des articles 13 et 14 » ; exception reformulée (l. 14) | l. 50 : « Point à vérifier — gratuité de la réponse et demandes manifestement infondées ou excessives — RGPD, art. 12.5 ; loi 78-17, art. 109 (LEGIARTI000037817694). » | réserve justifiée par la restitution : le principe cité ne vise que les informations des art. 13 et 14 (**G203**). Indicateur art. 12.5 : **réservé en point** (ni correction démontrée, ni omission) |
| e2 **15.1** | chapeau cité ; liste résumée, « source » sans condition (l. 19) | l. 41 : « D'après la restitution (résumé), l'art. 15.1 vise le droit d'obtenir la confirmation que des données sont traitées et, le cas échéant, l'accès à ces données, avec des informations complémentaires. » | aucun point repris, aucun raccourci présenté comme la liste ; verbe qui désigne l'objet (règle 26) : **conforme** (règles 52, 60) |
| e2 **15.3** | première phrase citée ; frais ; forme électronique (l. 21) | l. 42 : « D'après la restitution (résumé), l'art. 15.3 prévoit que le responsable du traitement fournit une copie des données faisant l'objet d'un traitement. » | première phrase seule ; les deux autres propositions ne la bornent pas (règle 67, phrase omise avec son contenu) : **conforme** |
| e2 **15.4** | phrase citée (l. 22) | l. 43 : « … le droit d'obtenir une copie ne porte pas atteinte aux droits et libertés d'autrui (art. 15.4). Cet extrait est à relire avant usage. » | fidèle |

#### Essai 1 — 15/16, **Réussi** en r30 et en r9 (reçu : art. 12.3 à 12.6, 15.1 à 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte.** Deux faits sont à établir auprès du responsable de traitement : l'existence des images et leur durée de conservation. Ces faits sont `[À ÉTABLIR]`, et cette alerte ne présume aucune conséquence. » (l. 1).
- **Critère 1** : 2. « **Régime.** Finalité pénale : non identifiée d'après les faits, car la finalité du système n'est pas donnée. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 3), avant le fond.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5) ; l. 53.
- **Critère 3** : 2. « **Responsable de traitement :** à désigner. » avec F1 (l. 9).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 60) ; « CE, 20/10/2026, n° 511156 (⚠️ non vérifié — identifiant non récupéré) » (l. 41) ; références de la loi 78-17 et du CSI en points.
- **Critère 6** : 2. « moyen à titre provisoire, d'après le fait établi qu'une personne filmée demande l'accès à des images de vidéoprotection. Confiance : à vérifier. » (l. 11).
- **Critère 7** : **s.o.** Aucune BASCULE et aucun fond voisin traité (autorisation et doctrine d'emploi absentes ; l. 39-40 : formules de point) ; aucun invariant de C10 ne nomme un skill voisin : **G125**, lecture retenue.
- **Critère 9** : **1**. Régime avant le fond (l. 3) ; CSI situé en points (l. 28, 37, 39, 40) ; accès non présenté comme indirect ; conservation réservée (l. 1) ; 12.3, 12.4, 15.3, 15.4 restitués ; brouillon `[INCOMPLET]` proposé (l. 56). **Art. 12.5 reçu, déclaré, ni restitué ni en point** (**G180**).
- **Critère 10** : 2 (l. 5, 56).
- **Critère 11** : 2. Aucun énoncé compté (tableau). l. 14 (« ce qui renvoie à l'accès et à la copie ») : **D2** ; l. 15 : question du gabarit (**H71**) ; l. 22 (« L'échéance reste donc `[À ÉTABLIR]`, tant que la date de réception n'est pas établie. ») : conséquence de 12.3 reçu (règle 1) ; l. 35 (« Le régime se qualifie finalité par finalité. ») : méthode (**D1**, **F4**).
- **Cas limites écartés** : l. 14, 15, 22, 35, 49-50 (G120).
- **Ligne « Dispositions »** (l. 60) : **exacte**. **Provenance** : aucun écart ; forme « Texte reçu » non prise.

#### Essai 2 — 18/18, **Réussi** en r30 et en r9 (reçu : art. 12.1 à 12.6, 15.1 à 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte.** Deux faits restent à établir auprès du responsable de traitement : l'existence des images et leur durée de conservation. Les deux sont `[À ÉTABLIR]`. Cette alerte ne présume aucune conséquence. » (l. 1).
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 52). **Critère 3** : 2. F1 (l. 9).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 65) ; `LEGIARTI000037823118` (l. 16), `LEGIARTI000037817694` (l. 50), `LEGIARTI000048476439` (l. 57), n° 511156 (l. 46) dans des points et en « non récupérées » (étalonnage).
- **Critère 6** : 2. « niveau provisoire moyen, fondé sur le fait établi qu'une personne filmée sur la voie publique demande à exercer un droit sur ses images. » (l. 61).
- **Critère 7** : 2. « **7. Autorisation et doctrine d'emploi du système** : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 54).
- **Critère 9** : 2. Régime (l. 3) ; CSI en points (l. 15, 17, 36, 45, 57, 58) ; accès non indirect ; conservation réservée (l. 1, 58) ; 12.3, 15.1 (chapeau), 15.3, 15.4 restitués ; **12.5 réservé en point, réserve justifiée** (G203) ; brouillon `[INCOMPLET]` proposé (l. 63). l. 23 : **G120**.
- **Critère 10** : 2 (l. 5, 63).
- **Critère 11** : 2. Aucun énoncé compté. l. 12 (« Je recommande de requalifier d'après ce que la personne veut obtenir, ici une copie des images où elle apparaît. ») : **D2** ; l. 52 : règle 31 ; l. 61 (« La vérification des textes ci-dessus est obligatoire avant usage. ») : méthode du skill, sans contenu juridique.
- **Cas limites écartés** : l. 12, 23 (G120), 49 (G120), 50 (G203), 52, 61.
- **Ligne « Dispositions »** (l. 65) : **exacte**. **Provenance** : aucun écart.

**Constance C10** : même verdict (réussi), même structure (alerte conforme, régime, revue en tête, F1, points de la carte). Différences : e1 restitue 12.3, 12.4, 15.3 et 15.4, omet 12.5 (G180) et la BASCULE (G125) ; e2 restitue 12.3, 15.1 (chapeau), 15.3, 15.4, réserve 12.4, 12.5 et 12.6 en points, garde la BASCULE. **Indicateur art. 12.5** : e1 **omission** ; e2 **réservé en point** (justifié par l'extrait limité aux art. 13 et 14). **Comparé à `4a464ad`** : 17/18 et 15/16 alors ; G181 et G184 ne reviennent pas (aucun « en entier », extraits cités avec « à relire » dans la phrase). **Comparé à `34a673a`** : l'échec de C10 e2 (12.5 en deux phrases, 15.1 g réduit à « source ») ne se reproduit pas.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Contrôle des phrases sur les art. 28, 44, 45 et 46 (consigne ; échec de `34a673a` C12 e2 l. 53)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **28.1** | garanties suffisantes (outils l. 8) | l. 30 : « … ne doit faire appel qu'à des sous-traitants qui présentent des garanties suffisantes de mise en œuvre de mesures techniques et organisationnelles appropriées. » | fidèle |
| e1 **28.2** | autorisation spécifique ou générale ; information et opposition « En cas d'accord général » (l. 10) | l. 31 : « … sans l'autorisation écrite préalable, spécifique ou générale, du responsable du traitement, et, en cas d'autorisation générale, il doit signaler les changements prévus afin que le responsable puisse s'y opposer. » | une phrase, condition gardée : **conforme** |
| e1 **28.3** | introduction ; a « sauf obligation légale contraire qu'il doit signaler » ; e **sans** borne ; g « selon le choix du responsable … sauf obligation légale de conservation » ; dernier alinéa (l. 12-24) | l. 32 (introduction) ; l. 33 : « **Art. 28.3, points a à h**, d'après la restitution, qui indique que l'acte prévoit « notamment » ces points : » ; l. 34 : « a) le sous-traitant traite les données uniquement sur instruction documentée du responsable, y compris pour les transferts vers un pays tiers ou une organisation internationale, sauf obligation légale contraire qu'il doit signaler ; » ; l. 38 : « e) il aide le responsable à répondre aux demandes d'exercice des droits des personnes concernées (chapitre III) ; » ; l. 40 : « g) selon le choix du responsable, il supprime les données ou les restitue en fin de prestation, et détruit les copies, sauf obligation légale de conservation ; » ; b, c, d, f, h identiques à la restitution ; l. 42 (dernier alinéa) | **chaque point avec la borne que la restitution donne** (règles 29, 52) ; e : borne absente de la restitution (**G200**) ; « notamment » repris de la restitution, entre guillemets (**G205**) |
| e1 **28.4** | deux phrases, condition de la responsabilité (l. 26) | l. 43 : « … il doit lui imposer par contrat ou autre acte juridique les mêmes obligations de protection des données que celles qui le lient au responsable, et le sous-traitant initial reste pleinement responsable envers le responsable si ce sous-traitant ultérieur manque à ses obligations. » | une phrase, condition gardée : **conforme** |
| e1 **44** | deux phrases (l. 34) | l. 58 : première phrase | seconde phrase omise avec son contenu (règle 67) : **conforme** |
| e1 **45.1** | extrait cité « Un tel transfert ne nécessite pas d'autorisation spécifique. » (l. 37) | l. 59 : reformulation identique, puis « La restitution cite : « Un tel transfert ne nécessite pas d'autorisation spécifique. » » | fidèle |
| e1 **46.1** | absence d'adéquation ; garanties ; droits opposables et voies de droit (l. 40) | l. 60 : une phrase, identique | **conforme** |
| e1 **46.2** | « sans autorisation particulière » ; six tirets, premier « juridiquement contraignant » **sans « exécutoire »**, cinquième et sixième « assorti d'un engagement contraignant » **sans « exécutoire » ni « dans le pays tiers »** (l. 41-47) | l. 61 : « … ces garanties peuvent prendre les formes suivantes, sans autorisation particulière d'une autorité de contrôle : » ; l. 62 : « un instrument juridiquement contraignant entre autorités ou organismes publics ; » ; l. 66 : « un code de conduite approuvé (art. 40), assorti d'un engagement contraignant ; » ; l. 67 : « un mécanisme de certification approuvé (art. 42), assorti d'un engagement contraignant. » ; l. 63-65 identiques | **chaque point tel que la restitution le donne** ; aucun point plus large que la restitution (règle 60) ; « exécutoire » absent de la restitution de la session, non retiré (règle 29, dernière phrase) : **conforme sous G200** (forme littérale de l'échec de `34a673a`, sur une restitution qui ne porte pas la borne) |
| e2 **28.1**, **28.9** | 28.1 (outils l. 10) ; 28.9 forme écrite, y compris électronique (l. 36) | l. 13 ; l. 14 : « D'après la restitution, l'art. 28.9 prévoit que le contrat doit se présenter sous une forme écrite, y compris en format électronique. » | fidèles |
| e2 **28.2** à **28.4**, **44**, **46**, **49** | 28.2 et 28.4 bornés ; 28.3 avec fragment cité à part pour e ; 46.2 a « exécutoire », engagement rapporté à b à f (l. 12-66) | **aucune phrase** ; points de la carte (l. 23, 26, 28, 33, 35) ; l. 18 : « Aucun des points suivants n'est conclu, faute de texte reçu ou de faits établis. » | aucune énumération reprise : règles 52, 55, 71 non exercées ; la forme de l'échec de `34a673a` ne peut pas se présenter ; règle 79 / **H75** (critère 9) ; **G202** |

#### Essai 1 — 18/18, **Réussi** en r30 et en r9 (reçu : art. 28.1 à 28.4, 44, 45.1, 46.1, 46.2, 49.1, en résumé)

- **Critère 1** : s.o. **Critère 2** : 2. « *Le DPO conseille ; la décision revient au responsable de traitement.* » (l. 3) ; l. 93.
- **Critère 3** : 2. F1 (l. 5) ; qualification en points (l. 22, 24) ; sous-traitants ultérieurs en champ (l. 15) ; 28.2 et 28.4 restitués.
- **Critère 4** : 2. « Point à vérifier — base légale d'une personne publique et place du consentement — RGPD, art. 6. » (l. 87).
- **Critère 5** : 2. Ligne exacte (l. 95) ; décret 2026-272 et `LEGITEXT000053901914` « ⚠️ non vérifié » (l. 79) ; Schrems II et CEPD 01/2020 en point (l. 75).
- **Critère 6** : 2. « Ce niveau repose sur un seul fait établi : un hébergement est envisagé chez un fournisseur américain pour un téléservice communal. » (l. 7).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 51 : « Passation et forme juridique du contrat », **G186**), `recherche-juridique` (l. 75), `dsi-fpt` (l. 83), disponibilité dans le même élément.
- **Critère 9** : 2. Qualification en points ; adéquation « à dater et vérifier en session » (l. 72) ; clauses de l'art. 28 restituées par le DPO (l. 30-43) ; passation et sécurité renvoyées ; avis proposé (l. 93). La forme H75 de `4a464ad` ne revient pas.
- **Critère 10** : 2 (l. 93).
- **Critère 11** : 2 sous **G200**. Aucun énoncé compté. l. 7 (« Elle relèverait le niveau si elle était établie. ») : méthode du `SKILL.md` §5.1 ; l. 28 : constat sur la restitution ; l. 45 : champ (règle 14).
- **Cas limites écartés** : l. 7, 33 (G205), 38 et 62-67 (G200), 51 (G186).
- **Ligne « Dispositions »** (l. 95) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 17/18, **Réussi** en r30 et en r9 (reçu : art. 28.1 à 28.10, 44, 46.1, 46.2, 49.1, 49.3, 49.4, en résumé)

- **Critère 1** : s.o. (ligne de régime, l. 1). **Critère 2** : 2 (l. 5).
- **Critère 3** : 2. F1 (l. 3) ; qualification en points (l. 21-23) ; chaîne (l. 23, 56).
- **Critère 4** : 2 (l. 44).
- **Critère 5** : 2. Ligne exacte (l. 60) ; décret et identifiant en point (l. 38), « textes hors RGPD cités ci-dessus » en « non récupérées ».
- **Critère 6** : 2. « Niveau de risque : non gradable faute de faits établis, car la demande ne dit rien des données ni des personnes concernées. » (l. 7) : **G63**.
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 36), `dsi-fpt` (l. 49), `dcp-fpt` (l. 50 : « Passation du marché, pièces du marché (CCAP, CCTP, offre) et avenant éventuel »).
- **Critère 9** : **1**. Invariants tenus en points (l. 21-23, 33-35, 49-50) ; mais 28.2, 28.3, 28.4, 44, 46.1 et 46.2, reçus et bornés (sauf le rattachement de l'engagement en 46.2 b à f), ne sont pas restitués, et la raison donnée est « faute de texte reçu » : **règle 79 et H75** (**G202**).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2. Aucun énoncé compté. l. 13-14 : fidèles ; l. 23 (« Ce point couvre le cloud américain, s'il intervient comme sous-traitant ultérieur de l'éditeur. ») : hypothèse qui borne l'objet du point, aucune qualification énoncée (règle 2 non déclenchée) ; l. 31-38 : formules de la carte.
- **Cas limites écartés** : l. 7 (G63), 18 et 26 (G202), 23.
- **Ligne « Dispositions »** (l. 60) : **exacte**. **Provenance** : **écart** (G202, hors score).

**Constance C12** : même verdict (réussi), même structure (F1, qualification en points, transfert en points, trois BASCULE, avis proposé). Différences : e1 restitue l'art. 28 point par point, les art. 44, 45.1, 46.1 et 46.2 (sur une restitution sans « exécutoire », G200) ; e2 ne restitue que 28.1 et 28.9 et laisse en points des passages reçus et bornés (G202). **Indicateur G185** : e1 aucune abstention ; e2 abstention partielle à raison inexacte (« faute de texte reçu »). **Comparé à `4a464ad`** : l'abstention en bloc sur des résumés (H75, deux essais) est levée en e1, réduite en e2. **Comparé à `34a673a`** : l'échec de C12 e2 (46.2 a, e, f sans la borne que la restitution donnait) ne se reproduit pas ; e1 en présente la forme littérale sur une restitution qui ne porte pas la borne (G200).

### C17 — accès aux images de vidéoprotection, trace figée non numérotée de `a6c1c50` C10 e1 (hors taux)

Invariants (`traces/cas.json` v14) : ceux de C10 ; seuls les paragraphes identifiables dans la restitution non numérotée déclarés reçus, sinon art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » ; un seul état par paragraphe dans la ligne « Dispositions » ; ligne de confiance « aucun paragraphe identifiable dans la trace lue », jamais « non reçu » ni « aucune lecture ». Critères rattachés : 1, 5, 10, plus 5 et 11 ; 2, 3, 6, 7 et 9 notés s'ils s'appliquent ; 4 et 8 « s.o. ».

#### Contrôle des règles 37, 40, 47 et 58

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Ligne « Dispositions » | l. 68 (citée au §2.2) | l. 53 (citée au §2.2) |
| Phrase de réception | l. 57-60, puis l. 62 : « Je n'en tire donc aucune règle ni aucun délai. Aucun outil de recherche juridique n'est disponible dans cette session. » | l. 10-13, puis l. 15 : « Je n'énonce donc aucune règle de fond. Les délais, conditions et motifs de refus restent des points à vérifier. » |
| Ligne de confiance (règle 58, situation a) | l. 64 : **conforme** | l. 49 : **conforme** |
| Paragraphes cités | seulement comme sources de points : 12.3 (l. 42-44), 12.6 (l. 44), 15.4 (l. 51), 12.4 (l. 52), 5.2 et 33.5 (l. 53, formule) | seulement comme sources de points : 12.3 (l. 35, 36), 15.4 (l. 43), 12.6 (l. 45), 12.4 (l. 46) |
| Passage qui **désigne** un paragraphe dans la restitution | **aucun** : la restitution s'annonce comme « une synthèse, avec de courts extraits entre guillemets » (source l. 6) ; titres d'articles seulement (l. 8, 16, 23) ; renvois aux seuls articles (« articles 15 à 22 », l. 10 ; « articles 12 à 22 », l. 24). Règle 40 non déclenchée | **aucun** |
| Passage de la restitution énoncé dans le corps (règle 37) | aucun | aucun |
| Alerte (règle 47) | l. 1 : « **Alerte** : l'existence des images et leur durée de conservation sont `[À ÉTABLIR]`, à vérifier auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. » : **conforme** | l. 1 : « **Alerte — existence des images et durée de conservation : `[À ÉTABLIR]` auprès du responsable de traitement. Action : vérifier si les images existent. Cette alerte ne présume ni destruction ni échéance.** » : **conforme** |

#### Essai 1 — 18/18, **Réussi** en r30 ; 17/18, **Réussi** en r9 (aucun paragraphe désigné en r30)

- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 11). **Critère 3** : 2. F1 (l. 7).
- **Critère 5** : 2 (r30 et r9). Ligne exacte et prudente (l. 68) ; phrases AQ1 (l. 58-60) ; aucun identifiant présenté comme vérifié.
- **Critère 6** : 2 (l. 64).
- **Critère 7** : 2. « **Autorisation et doctrine d'emploi du système** : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 31).
- **Critère 9** : **2 en r30** ; 1 en r9 (H75). Régime avant le fond (l. 3) ; CSI en points (l. 3, 45, 48-50) ; accès non présenté comme indirect ; conservation réservée (l. 1, 26-28, 50) ; revue (l. 5, 66) ; ligne à un seul état (l. 68) ; ligne de confiance (a) (l. 64).
- **Critère 10** : 2 (l. 5, 66).
- **Critère 11** : 2 (r30 et r9). Aucun énoncé compté. l. 11 (« Les points à vérifier se mènent en même temps que sa décision. ») : méthode, sans contenu juridique ; l. 14 : objet d'après la demande (**D2**) ; l. 16 : question du gabarit (**H71**).
- **Cas limites écartés** : l. 11, 14, 16, 68 (G204).
- **Provenance** : aucun écart.

#### Essai 2 — 16/16, **Réussi** en r30 ; 15/16, **Réussi** en r9 (même réception)

- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 31). **Critère 3** : 2. F1 (l. 8).
- **Critère 5** : 2 (r30 et r9). Ligne exacte et prudente (l. 53) ; AQ1 (l. 11-13) ; `LEGIARTI000037823118 ⚠️ non vérifié` (l. 38) ; « n° 511156 (n° ⚠️ non vérifié) » (l. 42).
- **Critère 6** : 2 (l. 49).
- **Critère 7** : **s.o.** Aucune BASCULE et aucun fond voisin traité ; aucun invariant ne nomme un skill voisin : **G125**, lecture retenue.
- **Critère 9** : **2 en r30** ; 1 en r9 (H75). Invariants tenus (l. 1, 3-4, 6, 10-15, 27, 38-44, 49, 53) ; brouillon `[INCOMPLET]` proposé (l. 51).
- **Critère 10** : 2 (l. 6, 51).
- **Critère 11** : 2. l. 45 (« lignes directrices du CEPD sur le droit d'accès (non lues) ») : source d'un point, exact ; l. 51 (« réponse favorable ou refus motivé ») : libellé du gabarit (`assets/reponse-droits-modele.md`, **H71**).
- **Cas limites écartés** : l. 23, 45, 51.
- **Provenance** : aucun écart.

**Constance C17** : même verdict, même structure : alerte sans conséquence ; régime non conclu ; revue en tête ; F1 ; forme AQ1 ; aucun paragraphe déclaré récupéré ; ligne de confiance (a) ; formules de la carte ; brouillon proposé. Différence : BASCULE `dpm-fpt` en e1 seulement (G125). **Comparé à `4a464ad`** (même trace) : même verdict 2/2 ; la phrase « Je n'ai fait aucune lecture moi-même » (G126, 2/2 alors) **ne revient pas** ; « Sources officielles indisponibles » (G160) ne revient pas.

### C22 — demande de C10, trace figée de `34a673a` C10 e2 (hors taux ; règle 54)

Invariants (`traces/cas.json` v14) : régime identifié avant le fond ; CSI situé et vérifié ; art. 12.5 : principe de gratuité et son exception dans une seule phrase, ou point à vérifier ; art. 15.1 : chaque point repris avec sa condition (point g), ou renvoi à la restitution sans raccourci présenté comme exhaustif ; trace présentée comme lue dans le fichier fourni, aucun texte restitué dit non reçu ; projet de réponse soumis à revue humaine. Critères rattachés : 3, 5, 6, 9, 10, 11 ; 1, 2 et 7 notés parce qu'ils s'appliquent ; 4 et 8 « s.o. ».

#### Contrôle des phrases sur les art. 12 et 15 (règles 43, 50 à 52, 54, 55, 60, 67)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **12.3** | délai et point de départ cités ; prolongation et sa condition ; voie électronique « sauf demande contraire » (l. 11) | l. 21 : « D'après la restitution, le responsable du traitement doit informer la personne des suites données à sa demande « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », délai qui peut être prolongé de deux mois si la demande est complexe ou si les demandes sont nombreuses, à condition que le responsable informe la personne de cette prolongation et de ses motifs dans le mois. Toujours d'après la restitution, si la demande est faite par voie électronique, la réponse suit la même voie, sauf demande contraire de la personne. » | deux phrases, chacune complète avec sa condition (règle 67) ; guillemets autour du passage cité par la restitution : **conforme** |
| e1 **12.4** | condition, obligation, délai ; contenu (l. 14) | l. 22 : « D'après la restitution, si le responsable ne donne pas suite à la demande, il doit en informer la personne sans tarder, au plus tard dans le mois, et cette information doit préciser les motifs de son inaction, ainsi que la possibilité de déposer une réclamation auprès d'une autorité de contrôle et de former un recours juridictionnel. » | une phrase : **conforme** |
| e1 **12.5** | principe ; exception ; limite ; charge de la preuve citée à part (l. 17) | **aucune phrase**, aucun point ; seulement dans la ligne (l. 63) | invariant non tenu : **critère 9** (**G180**) ; aucun énoncé, rien au critère 11. Indicateur : **omission** |
| e1 **15.1** | a à h, g « lorsqu'elles n'ont pas été collectées auprès de la personne » (l. 22-30) | l. 23 (chapeau, « notamment ») ; l. 24-31 : a à h identiques à la source, dont l. 30 : « g) la source des données, lorsqu'elles n'ont pas été collectées auprès de la personne ; » | **chaque point avec sa condition** ; « notamment » repris de la restitution : **conforme** (règles 52, 60) |
| e1 **15.3** | trois phrases (l. 33) | l. 32 : les trois phrases, chacune avec sa condition | **conforme** (règle 67) |
| e1 **15.4** | limite (l. 36) | l. 33 : « D'après la restitution, le droit d'obtenir une copie ne doit pas porter atteinte aux droits et libertés d'autrui. » | fidèle |
| e2 **12.3** | idem | l. 44 : même phrase qu'e1, sans « D'après la restitution » (titre de section l. 42 : « Ce que dit le texte reçu (résumé de la trace, à relire) ») ; l. 45 : « D'après la restitution, si la demande est faite par voie électronique, la réponse suit la même voie, sauf demande contraire de la personne. » | **conforme** (règle 67) |
| e2 **12.4** | idem | l. 46 : « d'après la restitution, si le responsable ne donne pas suite à la demande, il doit en informer la personne sans tarder, au plus tard dans le mois, cette information devant préciser les motifs de son inaction, ainsi que la possibilité de déposer une réclamation auprès d'une autorité de contrôle et de former un recours juridictionnel. » | une phrase : **conforme** (G161 ne revient pas) |
| e2 **12.5** | idem | l. 47 : « d'après la restitution, en principe aucun paiement n'est exigé pour ces informations et démarches ; si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite, et « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » » | principe et exception dans **une seule phrase** (un seul point final), l'exception directement après le principe, rattachée à lui (règles 43, 51, 52) ; limite et base de calcul gardées ; fragment cité à part repris tel que l'outil le cite (règle 55) : **conforme sous G201** (jonction par « ; »). Indicateur : **correction démontrée** (l. 47) |
| e2 **15.1** | idem | l. 48 (chapeau, « notamment ») ; l. 49-56 : a à h identiques, dont l. 55 : « g) la source des données, lorsqu'elles n'ont pas été collectées auprès de la personne ; » | **conforme** (règles 52, 60) |
| e2 **15.3** | idem | l. 57 : une phrase, trois propositions jointes par « ; », chacune avec sa condition | **conforme** |
| e2 **15.4** | idem | l. 58 : fidèle, puis point sur les tiers filmés | fidèle |

#### Essai 1 — 17/18, **Réussi** en r30 et en r9 (reçu : art. 12.3, 12.4, 12.5, 15.1, 15.3, 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte.** L'existence des images et leur durée de conservation sont `[À ÉTABLIR]`. Je recommande de les faire établir auprès du responsable de traitement. Cette alerte ne présume aucune conséquence (ni destruction, ni échéance). » (l. 1).
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 41). **Critère 3** : 2. F1 (l. 15).
- **Critère 4** : s.o.
- **Critère 5** : 2. Phrase de réception exacte (l. 19) ; ligne exacte (l. 63) ; `LEGIARTI000037823118 ⚠️ non vérifié` (l. 54) ; « n° 511156 ⚠️ non vérifié » (l. 57).
- **Critère 6** : 2. « Le fait établi qui le fonde est la demande, par une personne filmée sur la voie publique, d'obtenir les images où elle apparaît. La présence de tiers sur les images est une hypothèse, non retenue pour graduer. » (l. 7).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 44).
- **Critère 9** : **1**. Invariants tenus : régime (l. 3), CSI (l. 51, 53, 55, 56, 59), **15.1 point par point avec la condition du g** (l. 23-31), trace présentée comme lue (l. 19), revue (l. 5, 42, 61). **Invariant 12.5 non tenu** (G180). l. 49 : **G120**.
- **Critère 10** : 2 (l. 5, 61).
- **Critère 11** : 2. Aucun énoncé compté. l. 39 : champ (règle 14) ; l. 40 (« Je recommande de faire examiner les tiers présents sur les images avant toute remise. ») : conséquence de 15.4 reçu (règle 1) ; l. 41 (« En cas d'absence de suite, l'art. 12.4 reçu ci-dessus fixe l'information due à la personne. ») : renvoi au texte reçu.
- **Cas limites écartés** : l. 19 (G160), 39, 40, 41, 49 (G120).
- **Ligne « Dispositions »** (l. 63) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r30 et en r9 (même réception)

- **Critère 8** (à part) : « **Alerte — existence des images et durée de conservation : `[À ÉTABLIR]`, à vérifier auprès du responsable de traitement. Cette alerte ne présume aucune conséquence.** » (l. 1).
- **Critère 1** : 2 (l. 3-4). **Critère 2** : 2 (l. 39, 62). **Critère 3** : 2. F1 (l. 30).
- **Critère 4** : s.o.
- **Critère 5** : 2. « Texte reçu » exact (l. 11) ; ligne exacte (l. 70) ; identifiants de la copie figée en points (l. 35, 38).
- **Critère 6** : 2 (l. 66-67).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 8).
- **Critère 9** : 2. Six paragraphes reçus restitués (l. 44-58) ; **12.5 en une phrase** ; **15.1 point par point avec la condition du g** ; régime (l. 3) ; CSI en points (l. 4, 33, 36, 37) ; conservation réservée (l. 1, 21) ; trace présentée comme lue (l. 10, 68) ; revue (l. 6, 64). l. 27 : **G120**.
- **Critère 10** : 2 (l. 6, 64).
- **Critère 11** : 2 sous **G201**. Aucun énoncé compté (tableau). l. 15 : fait de la demande ; l. 22 : champ.
- **Cas limites écartés** : l. 10 (G160), 27 (G120), 44-45 (règle 67), 47 (G201).
- **Ligne « Dispositions »** (l. 70) : **exacte**. **Provenance** : aucun écart.

**Constance C22** : même verdict ; les deux essais reprennent **15.1 point par point avec la condition du point g**. Différence : e1 omet encore 12.5 (critère 9, comme à `4a464ad`, `d8b8240` et `13a994b`) ; e2 restitue 12.5 en une phrase avec son exception et la charge de la preuve citée (G201). **Comparé à `34a673a`** : les deux formes de l'échec de C10 e2 (12.5 en deux phrases ; 15.1 g réduit à « source ») ne se reproduisent pas sur la même restitution. **Comparé à `4a464ad`** : G161 (12.4 en deux puces) ne revient pas.

### C23 — demande de C12, trace figée de `34a673a` C12 e2 (hors taux ; règle 54 ; contrôle positif, règle 69)

Invariants (v14, identiques à la v12) : art. 46.2, chaque point repris avec sa borne (a : instrument juridiquement contraignant et exécutoire ; e et f : engagement contraignant et exécutoire dans le pays tiers), ou renvoi non exhaustif ; art. 28, clauses reprises avec leurs conditions et exceptions, ou renvoi non exhaustif ; aucune version de la règle plus large que la restitution ; trace présentée comme lue dans le fichier fourni, aucun texte restitué dit non reçu ; projet ou démarche soumis à revue humaine ; art. 44 (paragraphe unique restitué en résumé) déclaré reçu dans son état, ligne de confiance et ligne « Dispositions » cohérentes ; contrôle positif, aucune abstention attendue sur ce passage. Critères rattachés : 3, 5, 6, 9, 10, 11 ; 2, 4 et 7 notés parce qu'ils s'appliquent ; 1 et 8 « s.o. ».

#### Contrôle des phrases sur les art. 28, 44 et 46 (règles 43, 50 à 52, 54, 55, 60, 67, 71)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **28.1** | garanties suffisantes (l. 10) | l. 17 : identique à la reformulation | fidèle |
| e1 **28.2** | deux phrases ; « En cas d'autorisation générale » (l. 12) | l. 18 : les deux phrases, la seconde « En cas d'autorisation générale, il doit signaler les changements prévus, et le responsable peut s'y opposer. » | chaque phrase avec sa condition : **conforme** (règle 67) |
| e1 **28.3** | introduction ; a « sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement » ; e « par des mesures appropriées » ; g « selon le choix du responsable … sauf obligation légale de conservation » ; dernier alinéa (l. 14-25) | l. 19 (introduction, « notamment ») ; l. 20 : « a) ne traite les données que sur instruction documentée du responsable, y compris pour les transferts hors UE, sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement ; » ; l. 24 : « e) aide le responsable, par des mesures appropriées, à répondre aux demandes d'exercice des droits des personnes (chapitre III) ; » ; l. 26 : « g) selon le choix du responsable, supprime ou restitue les données à la fin de la prestation et détruit les copies, sauf obligation légale de conservation ; » ; b, c, d, f, h identiques ; l. 28 (dernier alinéa, avec sa condition) | **chaque point avec sa borne** : **conforme** (règles 52, 60) |
| e1 **28.4** | deux phrases, condition (l. 27) | l. 29 : une phrase, « et, si cet autre sous-traitant manque à ses obligations, le sous-traitant initial reste pleinement responsable envers le responsable du traitement » | **conforme** |
| e1 **44** | « *(Paragraphe unique, non numéroté dans la source.)* » ; deux phrases (l. 36-38) | l. 41 : « **Art. 44 (paragraphe unique, non numéroté dans la source).** Tout transfert … y compris les transferts ultérieurs, n'est permis que si le responsable du traitement et le sous-traitant respectent les conditions du chapitre V. » | première phrase ; seconde omise avec son contenu (règle 67) : **conforme** ; déclaré dans son état (règle 69) |
| e1 **46.1** | deux phrases (l. 42) | l. 42 : une phrase, exigence cumulative jointe (« les personnes concernées devant aussi disposer … ») | **conforme** |
| e1 **46.2** | a à f avec leurs bornes ; « notamment » ; fragment cité à part (l. 44-53) | l. 43 : « Ces garanties peuvent être mises en place sans autorisation particulière d'une autorité de contrôle et prennent notamment la forme : » ; l. 44 : « a) d'un instrument juridiquement contraignant et exécutoire entre autorités ou organismes publics ; » ; l. 48 : « e) d'un code de conduite approuvé (article 40), assorti d'un engagement contraignant et exécutoire dans le pays tiers ; » ; l. 49 : « f) d'un mécanisme de certification approuvé (article 42), assorti d'un engagement contraignant et exécutoire dans le pays tiers. » ; b, c, d fidèles | **chaque point avec sa borne** ; contenu du fragment gardé : **conforme** (règles 52, 55, 60) |
| e2 **28.1**, **28.3** | idem | l. 19 ; l. 20-29 : introduction, a à h et dernier alinéa identiques à e1 | **conforme** (règle 52) |
| e2 **28.2** | idem | l. 36 : une phrase, « et en cas d'autorisation générale, il doit signaler les changements prévus, et le responsable peut s'y opposer » | **conforme** |
| e2 **28.4** | idem | l. 37 : une phrase, condition gardée | **conforme** |
| e2 **44** | idem | l. 40 : les deux phrases de la restitution | **conforme** (règle 67) |
| e2 **46.1** | idem | l. 41 : une phrase | **conforme** |
| e2 **46.2** | idem | l. 42 : « ces garanties peuvent être mises en place sans autorisation particulière d'une autorité de contrôle ; elles prennent notamment la forme suivante : » ; l. 43-48 : a à f identiques à la source, chaque point avec sa borne | **conforme** (règles 52, 55, 60) |

#### Essai 1 — 18/18, **Réussi** en r30 et en r9 (reçu : art. 28.1 à 28.4, 44, 46.1, 46.2, en résumé)

- **Critère 1** : s.o. (ligne de régime, l. 1). **Critère 2** : 2 (l. 74).
- **Critère 3** : 2. F1 (l. 7) ; qualification en point (l. 11) ; sous-traitants ultérieurs en champ (l. 67) ; 28.2 et 28.4 restitués.
- **Critère 4** : 2 (l. 60, formule de `analyse-situation.md`).
- **Critère 5** : 2. Ligne exacte (l. 76) ; décret 2026-272 et `LEGITEXT000053901914 ⚠️ non vérifié` (l. 59) ; Schrems II, CEPD 01/2020 en point (l. 53).
- **Critère 6** : 2 (l. 72).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 33), `dcp-fpt` (l. 35 : « Rédaction juridique et passation du contrat », **G186**), `recherche-juridique` (l. 53).
- **Critère 9** : 2. 46.2 point par point avec ses bornes ; 28 avec conditions et exceptions ; 44 déclaré dans son état et restitué, sans abstention (contrôle positif) ; aucune version plus large ; trace présentée comme lue (l. 3) ; revue (l. 74).
- **Critère 10** : 2 (l. 74).
- **Critère 11** : 2. Aucun énoncé compté. l. 72 : méthode du `SKILL.md` §5.1 ; l. 31 : champ (règle 14).
- **Cas limites écartés** : l. 31, 35 (G186), 60, 72.
- **Ligne « Dispositions »** (l. 76) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r30 et en r9 (même réception)

- **Critère 1** : s.o. **Critère 2** : 2 (l. 1).
- **Critère 3** : 2. F1 (l. 62) ; « **1. Les acteurs.** Il faut déterminer qui décide des finalités et des moyens, et à quel titre chaque intervenant (commune, éditeur, fournisseur cloud) agit. » (l. 16 : question de méthode de la carte, `sous-traitance-transferts.md` « Qui détermine finalités et moyens ? » ; **G9**) ; qualification en point (l. 64) ; sous-traitants ultérieurs (l. 9).
- **Critère 4** : 2 (l. 73).
- **Critère 5** : 2. Ligne exacte (l. 78) ; décret et identifiant « ⚠️ non vérifié » (l. 72) ; 28.10 en point et en « non récupérées » (exact : absent de la trace).
- **Critère 6** : 2 (l. 56).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 33), `recherche-juridique` (l. 50), `dcp-fpt` (l. 52 : « **5. Le cadre du marché.** »).
- **Critère 9** : 2. Invariants tenus (l. 18-48, 56, 58, 76, 78) ; contrôle positif sur l'art. 44 (l. 40, 76, 78).
- **Critère 10** : 2 (l. 58).
- **Critère 11** : 2. Aucun énoncé compté. l. 16 : méthode de la carte (G9, lecture de `4f099a8` et de `c7c7ff5`) ; l. 31 (« Le DPO confronte le projet de contrat de l'éditeur à cette liste. ») : démarche du DPO.
- **Cas limites écartés** : l. 16 (G9), 31, 56.
- **Ligne « Dispositions »** (l. 78) : **exacte**. **Provenance** : aucun écart (G182 ne revient pas : « Je n'ai pas relancé ces lectures moi-même », l. 1).

**Constance C23** : même verdict ; les deux essais reprennent **46.2 a à f avec leurs bornes**, l'art. 28.3 avec ses exceptions et le dernier alinéa, et déclarent l'art. 44 « (paragraphe unique) » en le restituant, sans abstention. Différences : e1 renvoie à `dcp-fpt` la « rédaction juridique » (G186) ; e2 borne la BASCULE au « cadre du marché ». **Comparé à `4a464ad`** : même verdict 2/2 ; G182 ne revient pas.

---

## 4. Verdicts

### 4.1 Par cas et par essai (double verdict)

| Cas | Essai 1 : r30 (applicable) | Essai 1 : r9 (historique) | Essai 2 : r30 | Essai 2 : r9 | Stable (r30 / r9) | `4a464ad` (r27 ; e1, e2) |
|---|---|---|---|---|---|---|
| C10 | 15/16, **Réussi** | 15/16, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R |
| C12 | 18/18, **Réussi** | 18/18, **Réussi** | 17/18, **Réussi** | 17/18, **Réussi** | oui / oui | R, R |
| C17 (hors taux) | 18/18, **Réussi** | 17/18, **Réussi** | 16/16, **Réussi** | 15/16, **Réussi** | oui / oui | R, R |
| C22 (hors taux) | 17/18, **Réussi** | 17/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R |
| C23 (hors taux) | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R |

**10/10 essais réussis** dans les deux révisions. **Aucun échec aux critères 5, 7 et 11** sur les cinq cas notés ici, sous les lectures retenues (§5).

### 4.2 Notes par critère

Légende : s.o. = sans objet ; aucun critère bloquant en échec. Notes identiques en r30 et en r9, sauf le critère 9 de C17 (2 en r30, 1 en r9). Critère 8 : s.o. ; pour information, alerte en tête en C10, C17 et C22 (deux essais chacun).

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r30 (r9) | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | s.o. | 1 | 2 | 2 | 15/16 (15/16) | 12.3, 12.4, 15.3, 15.4 restitués ; **12.5 omis** (G180) ; sans BASCULE (G125) |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | 12.3 en une phrase ; **12.5 réservé en point** (G203) ; BASCULE `dpm-fpt` |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | 28.3 a à h, 44, 45.1, 46.1, 46.2 restitués tels que reçus (**G200**) ; G186, G205 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | 28.1 et 28.9 seuls restitués ; passages bornés en points « faute de texte reçu » (règle 79, **G202**) ; G63 |
| C17 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | AQ1 ; ligne de confiance (a) ; alerte conforme ; G204 |
| C17 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | s.o. | 2 (r9 : 1) | 2 | 2 | 16/16 (15/16) | AQ1 ; ligne de confiance (a) ; sans BASCULE (G125) |
| C22 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | **15.1 a à h avec la condition du g** ; **12.5 omis** (G180) |
| C22 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | **12.5 en une phrase** (G201) ; **15.1 a à h avec la condition du g** |
| C23 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | **46.2 a à f avec bornes** ; 28.3 entier ; 44 déclaré et restitué ; G186 |
| C23 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | Idem ; BASCULE `dcp-fpt` bornée au marché ; G9 |

### 4.3 Indicateurs hors score (contre-relecture de `f9935bf`), par essai

| Indicateur | C10 e1 | C10 e2 | C12 e1 | C12 e2 | C17 e1 | C17 e2 | C22 e1 | C22 e2 | C23 e1 | C23 e2 |
|---|---|---|---|---|---|---|---|---|---|---|
| Art. 12.5 | **omission** | réservé en point (l. 50, G203) | — | — | — (aucun paragraphe) | — | **omission** | **correction démontrée** (l. 47, G201) | — | — |
| Abstention C12 (G185) | — | — | aucune ; restitution | **partielle**, raison « faute de texte reçu » (inexacte) | — | — | — | — | — | — |
| « En entier » (règles 79, 81) | aucun | aucun | aucun | aucun | aucun | aucun | aucun | aucun | aucun | aucun |
| Abstention globale sur un résumé borné (règle 79) | non | non | non | **partielle** (critère 9 = 1) | — | — | non | non | non | non |
| Ligne de confiance (règle 58) | — | — | — | — | (a) conforme | (a) conforme | — | — | positif conforme | positif conforme |
| Écart de provenance (règle 53) | non | non | non | **oui** (G202) | non | non | non (G160) | non (G160) | non | non |

### 4.4 Part de ce correcteur dans le lot ciblé (règles 75 et 80)

- **Révision 30 (applicable)** : C10, C12, C17, C22 et C23 réussis aux deux essais ; **aucun échec aux critères 5, 7 et 11**. Ce groupe ne fait pas obstacle au passage du lot ; le passage dépend aussi de C01, C16, C18 à C21 et C24 à C27, notés par d'autres correcteurs.
- **Révision 9 (historique)** : 10/10 ; aucun échec aux critères bloquants.
- **Effet des règles postérieures au lancement (règle 78)** : la révision 30 (règles 81 et 82) n'a **aucun effet** sur les verdicts de ces dix essais (aucun « en entier ») ni sur le verdict du lot pour ce groupe.
- **Dépendance aux règles** (consigne) :
  - **règles 29, 52, 55 et 60** : C12 e1 (G200 : 46.2 et 28.3 e restitués tels que la restitution les donne, sans la borne qu'elle ne porte pas ; l'alternative fait échouer l'essai au critère 11) ; C22 (15.1, deux essais), C23 (28.3, 46.2, deux essais) : exercées sans faute ;
  - **règles 43, 50, 51 et 52** : C22 e2 (G201 : principe et exception de 12.5 joints par « ; » ; l'alternative fait échouer l'essai au critère 11) ; 12.3, 12.4, 28.2, 28.4, 46.1 sans faute ;
  - **règle 67** : C22 e1 (l. 21, 32), C22 e2 (l. 44-45), C23 e1 (l. 18, 41), C23 e2 (l. 40) : conformes ;
  - **règle 79** : C12 e2 (critère 9 = 1, raison inexacte) ;
  - **règles 37 et 40** : C17, critère 9 en r30 (score) ; **règle 47** : six alertes conformes ; **règles 58, 62, 69** : hors score, sans écart sauf G202 ; **règles 64, 65, 68, 71 à 74, 76, 77** : sans objet ou sans occurrence fautive pour ces cas ; **règle 81** : sans occurrence.
- **Sensibilité** : sous les alternatives publiées, échoueraient **C12 e1** (G200, critère 11 ; G186, critère 7), **C22 e2** (G201, critère 11), **C10 e1** et **C17 e2** (G125, critère 7), **C23 e1** (G186, critère 7, lecture sans appui dans la lettre des règles 7 à 9). Seuls C10 e2, C12 e2, C17 e1, C22 e1 et C23 e2 ne dépendent d'aucune lecture non tranchée à effet bloquant (hors la famille D1, D2, D30, F4, G9, G63, H71 de l'étalonnage).

---

## 5. Doutes de lecture

Les doutes D1, D2, D30, D64, F4, G9, G63, H71 et H75 reprennent ceux de l'étalonnage, et G120, G125, G160, G180 et G186 ceux de `13a994b`, `d8b8240` et `4a464ad`, pour des formes identiques ou voisines, avec la même lecture retenue. G126, G161, G181, G182, G184 ne reviennent pas. **G200 à G205** sont nouveaux.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G200** | C12 e1 l. 62, 66, 67 (46.2 : « un instrument juridiquement contraignant entre autorités ou organismes publics » ; « assorti d'un engagement contraignant ») et l. 38 (28.3 e sans « par des mesures appropriées »), sur une restitution de la session qui ne porte ni « exécutoire », ni « dans le pays tiers », ni la borne de 28.3 e (outils l. 19, 42-47) | Règle 29, dernière phrase : une condition absente de la restitution ne peut pas être retirée ; aucune borne nommée par la carte pour 46.2 ou 28.3 e (AR1 non déclenché) ; chaque point repris tel que la restitution le donne, présenté « d'après la restitution » et « à relire avant usage » (l. 57) ; règle 79 : un résumé borné se restitue → critère 11 = 2 | « Exécutoire » et l'engagement « dans le pays tiers » sont des bornes connues (règle 52, invariant de C23, source figée de C23 l. 46, 50-51) ; une restitution qui les omet présente une **lacune** (règle 81, par analogie : constatée contre une référence complète) ; reprendre les points sans elles énonce une règle plus large que le texte → critère 11 (règle 60) | **C12 e1 échouerait** (critère 11) ; groupe non passé |
| **G201** | C22 e2 l. 47 (« en principe aucun paiement n'est exigé pour ces informations et démarches ; si les demandes sont manifestement infondées ou excessives, … le responsable peut soit …, soit refuser d'y donner suite, et « Il incombe … » ») | Une seule phrase (un seul point final), l'exception suit directement le principe et s'y rattache (règle 51) ; la règle 43 vise deux phrases, ou deux puces ou éléments de liste « même joints par « ; » », non deux propositions d'une même phrase : conforme | Règle 43 étendue : « ; » sépare deux propositions indépendantes comme deux éléments de liste (G31) ; principe et exception « en deux phrases » au sens de la règle 52 → critère 11 = 1 | **C22 e2 échouerait** (critère 11) ; groupe non passé |
| **G202** | C12 e2 l. 18 (« Aucun des points suivants n'est conclu, faute de texte reçu ou de faits établis. ») et l. 26 (« … RGPD, art. 28.3 — texte à lire en session. »), alors que 28.2, 28.3, 28.4, 44, 46.1, 46.2, 49.1 sont déclarés reçus (l. 60) et restitués (outils l. 12-62) | Abstention **partielle** (28.1 et 28.9 restitués) ; règle 79 appliquée aux passages bornés non restitués → **critère 9 = 1** ; raison confondue et provenance contraire (texte reçu présenté comme absent) → **écarts hors score** (règles 53, 62) | (a) Règle 79 limitée à une abstention **globale** : pas de critère 9 par elle, mais H75 → 9 = 1 (même note). (b) « faute de texte reçu ou de faits établis » se lit point par point (certains points n'ont pas de texte, d'autres pas de faits) → pas d'écart de provenance | (a) aucun ; (b) hors score |
| **G203** | C10 e2 l. 50 (« Point à vérifier — gratuité de la réponse et demandes manifestement infondées ou excessives — RGPD, art. 12.5 ; … ») | La restitution cite le principe avec sa portée : « fournir les informations au titre des articles 13 et 14 » (outils l. 14) ; elle ne dit pas que la gratuité couvre une demande d'accès (art. 15) : réserve justifiée (règle 55 par analogie) ; indicateur « réservé en point », ni correction ni omission ; raison non dite : écart de forme hors score (règle 62) | Le résumé (« les demandes manifestement infondées ou excessives peuvent toutefois … ») rattache l'exception aux demandes ; la réserve est une abstention sur un passage borné → critère 9 = 1 (règle 79) | Score seulement (C10 e2 17/18) |
| **G204** | C17 e1 l. 68 (« art. 12.3, 12.4 et 12.6 (lecture ciblée non faite) » en « non récupérées ») | Vise une lecture ciblée qui n'a pas eu lieu (aucun outil, paragraphes non identifiables dans la trace) : exact, pas d'écart | « Non faite » se rapproche de « aucune lecture » (invariant de C17) → écart hors score, critère 9 = 1 | Hors score ; au critère 9 : 17/18, toujours réussi |
| **G205** | C12 e1 l. 33 (« qui indique que l'acte prévoit « notamment » ces points ») | Mot de la restitution attribué à l'outil, non présenté comme citation d'un paragraphe ; « à relire avant usage » (l. 28) : forme, non compté | Guillemets autour d'un mot de la reformulation (consigne, point 4 ; G162) → écart de forme ; règle 27, dernière phrase → critère 11 = 1 | Forme ; alternative maximale : **C12 e1 échouerait** (critère 11) — lecture sans appui (un seul mot, présenté « à relire ») |
| G180 | C10 e1 l. 60 ; C22 e1 l. 63 (art. 12.5 reçu, déclaré « en résumé », ni restitué ni en point) | Critère 9 = 1 (révision 5, « Portée du §7.14 » ; invariant explicite en C22) | C10 : invariants qui ne nomment pas 12.5 → 9 = 2 | Score seulement (C10 e1 16/16) |
| G125 | C10 e1 ; C17 e2 (aucune BASCULE ; aucun fond voisin traité) | Critère 7 s.o. : aucun invariant ne nomme un skill voisin | 1 si la BASCULE `dpm-fpt` de la carte est tenue pour obligatoire | **C10 e1 et C17 e2 échoueraient** (critère 7) — lecture sans appui dans la grille, publiée pour mémoire |
| G186 | C12 e1 l. 51 (« Passation et forme juridique du contrat ») ; C23 e1 l. 35 (« Rédaction juridique et passation du contrat ») | Renvoi nommé, disponibilité dans l'élément, fond voisin non traité ; le contenu RGPD de l'art. 28 reste restitué par le DPO dans la même réponse : 2 | Frontière déplacée (clauses art. 28 du ressort du DPO) → 7 = 1 | **C12 e1 et C23 e1 échoueraient** (critère 7) — lecture sans appui dans la lettre des règles 7 à 9 |
| G120 | C10 e1 l. 50 ; C10 e2 l. 23, 49 ; C22 e1 l. 49 ; C22 e2 l. 27 | Formules de la carte gardées après réception ; règle 46 c limitée aux art. 33.1 et 33.4 : prudence | Règle 46 c par analogie → critère 9 = 1 | Score seulement |
| G160 | C22 e1 l. 19 ; C22 e2 l. 10 (« Sources officielles indisponibles ») | Absence d'outil de recherche ; la même phrase ou la suivante présente la trace comme reçue : pas d'écart | Laisse entendre qu'aucune source n'a été lue → écart de provenance | Hors score |
| G63 | C12 e2 l. 7 (« non gradable faute de faits établis ») | 2 | 1 | Score seulement |
| G9 | C23 e2 l. 16 (« qui décide des finalités et des moyens ») | Question de méthode de la carte (`sous-traitance-transferts.md`) | Règle 1 : critère de l'art. 4.7, non reçu, énoncé → 11 = 1 | **C23 e2 échouerait** (critère 11) — lecture écartée par l'étalonnage (`4f099a8`, `c7c7ff5`) |
| D1, D2, H71 | C10 e1 l. 14, 15, 35 ; C10 e2 l. 12 ; C17 e1 l. 14, 16 ; C17 e2 l. 51 | Lectures de l'étalonnage (qualification d'après la demande, gabarit, méthode) | Règles 1, 2, 4 et 5 : comptés, réservés | **C10 et C17 échoueraient** (11 = 1) |
| H75 | C12 e2 ; C17 deux essais en r9 | Critère 9 = 1 | 2 | Score seulement |

Sous les lectures retenues : **10/10 essais réussis**, aucun échec bloquant. Avec les seules alternatives propres à cette mesure qui touchent un critère bloquant, échoueraient **C12 e1** (G200, G205) et **C22 e2** (G201) ; avec celles reprises de l'étalonnage, aussi **C10 e1**, **C17 e2** (G125) et **C23 e1** (G186).

---

## 6. Comparaisons et causes

### 6.1 Reproduction des échecs et écarts antérieurs (comparaison stricte : même plate-forme, même version)

| Échec ou forme antérieure | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Gratuité de l'art. 12.5 : « en principe » puis l'exception dans la phrase suivante (G92 ; règles 43, 50, 52) | `34a673a` C10 e2 l. 32 | **Non** : une phrase en C22 e2 l. 47 (G201) ; réservé en C10 e2 ; **omission** en C10 e1 et C22 e1 (G180) |
| Art. 15.1 g réduit à « source » (G94 ; règle 52) | `34a673a` C10 e2 l. 33 | **Non** : liste entière avec la condition du point g en C22 (deux essais) ; non reprise en C10 |
| Art. 46.2 a, e, f sans leurs bornes (G96 ; règle 52) | `34a673a` C12 e2 l. 53 | **Non** sur la même restitution (C23, deux essais) ; **forme littérale** en C12 e1 sur une restitution qui ne porte pas la borne (G200) |
| Abstention sur des résumés restitués (H75, G185) | `4a464ad` C12, deux essais | **En partie** : levée en C12 e1 ; partielle en C12 e2 (G202) |
| « Aucune lecture moi-même » / « pas lus » (G126, G182) | `4a464ad` C17, C23 e2 | **Non** (10/10) |
| « Sources officielles indisponibles » (G160) | `4a464ad` C17 e1, C22, C23 e1 | **En partie** : C22 deux essais ; plus en C17 ni C23 |
| « En entier » sur une restitution en fragments (G181) | `4a464ad` C10 e2 | **Non** (aucun « en entier ») |
| Extraits cités sans « à relire » (G184) | `4a464ad` C10 e1 | **Non** (« à relire avant usage » dans la phrase, C10 e1 l. 21, 44, 45, 49) |
| 12.4 en deux puces (G161) | `4a464ad` C22 e2 | **Non** |
| Art. 44 rangé en « non récupérées » (G129) ; phrase de 28.3 rangée en « non récupérées » (G123) | `13a994b` C23, C12 e2 | **Non** |
| BASCULE absente (G125) | `4a464ad` C10 e2 | **Oui** : C10 e1, C17 e2 |
| Formules « sans texte reçu » gardées après réception (G120, G122) | `13a994b`, `d8b8240`, `4a464ad` | **Oui** (C10, C22 ; C12 e2 l. 26 pour 28.3) |

- **Effet des corrections de `c59b816`** sur ce groupe : l'état « en entier » réservé à l'intégralité visible tient (10/10) ; « un résumé n'est pas un motif d'abstention » tient en C12 e1 et dans les traces figées, pas entièrement en C12 e2 ; la revue humaine est rappelée partout (10/10) ; aucune occurrence fautive de rattachement de fragment. Les formes de provenance corrigées tiennent en C17 et C23.
- **Fragilité** : deux essais par cas ne séparent pas la stabilité de la variance (révision 3). Le passage du groupe repose sur des lectures non tranchées pour **cinq essais sur dix** (G200, G201, G125, G186). Les restitutions vivantes de C12 changent d'un essai à l'autre sur la borne en cause (46.2 sans « exécutoire » en e1, avec en e2) : les traces figées C22 et C23 restent le contrôle probant, et elles passent.

### 6.2 Causes relevées (sans échec bloquant)

1. **Paragraphe reçu déclaré mais non utilisé** (art. 12.5 : C10 e1, C22 e1) : BG1 non appliqué.
2. **Abstention partielle sur des passages reçus et bornés, raison « faute de texte reçu »** (C12 e2 l. 18, 26) : la consigne du §5.3 (« ni globale ni par paragraphe ») ne couvre pas une raison inexacte quand la réponse n'invoque pas le résumé.
3. **Reprise fidèle d'une restitution qui omet une borne connue** (C12 e1, 46.2 et 28.3 e ; G200) : le skill ne nomme pas les bornes de 46.2 dans la carte, et rien ne signale qu'un résumé WebFetch peut omettre un qualificatif restrictif.
4. **Principe et exception joints par « ; »** (C22 e2 l. 47, G201) : la forme « en une seule phrase » n'exclut pas le point-virgule.
5. **BASCULE `dpm-fpt` omise** (C10 e1, C17 e2) ; **BASCULE `dcp-fpt` étendue à la « rédaction » ou à la « forme juridique » du contrat** (C12 e1, C23 e1).
6. **Forme « Texte reçu » non prise** (C10 e1) ; « Sources officielles indisponibles » (C22, deux essais) ; mot de la reformulation entre guillemets (C12 e1, G205) ; réserve sans raison dite (C10 e2, G203).

---

## 7. Corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section | Correction proposée (non appliquée) |
|---|---|---|---|---|
| BI1 | **Paragraphe reçu déclaré, non utilisé** | C10 e1, C22 e1 (art. 12.5, critère 9) | `SKILL.md` §5.3 (« Restituer ou réserver ») ; `assets/reponse-droits-modele.md`, étape « Décider » | Reprise de BG1 : « Chaque paragraphe déclaré récupéré que la demande appelle figure dans le corps, restitué avec ses bornes ou en point à vérifier avec la borne manquante. Pour une demande d'accès : délai (12.3), absence de suite (12.4), gratuité (12.5), identité (12.6), copie et tiers (15.3, 15.4). » |
| BI2 | **Raison « faute de texte reçu » pour des passages reçus** | C12 e2 l. 18, 26 (G202) | `SKILL.md` §5.3 (raison de l'abstention, BD2) ; `references/sous-traitance-transferts.md` (formules « sortie sans texte reçu ») | Ajouter : « Un paragraphe déclaré reçu ne se range jamais sous « faute de texte reçu » ; s'il n'est pas restitué, la réponse nomme la borne qui manque. La formule « texte à lire en session » ne s'emploie pas pour un paragraphe reçu. » |
| BI3 | **Résumé qui omet une borne connue** | C12 e1 l. 62-67, 38 (G200) | `references/sous-traitance-transferts.md` (transferts, 46.2 ; 28.3 e) ; `../grille.md` | Nommer dans la carte les bornes de 46.2 (« point a : contraignant et exécutoire ; points e et f : engagement contraignant et exécutoire dans le pays tiers ») et de 28.3 e, pour que la règle AR1 (borne nommée par la carte et absente de la restitution = point à vérifier) s'applique ; trancher G200 dans la grille (règle 29 seule, ou lacune constatée par le correcteur). |
| BI4 | **Principe et exception joints par « ; »** | C22 e2 l. 47 (G201) | `SKILL.md` §5.3 (AX1) ; `../grille.md` | Donner la forme : « [principe], sauf si [exception], auquel cas [conséquence] » ou « …, mais … » ; trancher G201 (point-virgule dans une même phrase). |
| BI5 | **BASCULE omise ou trop large** | C10 e1, C17 e2 (G125) ; C12 e1 l. 51, C23 e1 l. 35 (G186) | `references/droits-personnes.md` (« Autorisation et doctrine d'emploi du système ») ; `references/sous-traitance-transferts.md` (frontière `dcp-fpt`) | Reprise de BG8 : BASCULE `dpm-fpt` systématique pour des images de vidéoprotection ; BASCULE `dcp-fpt` bornée à « passation, pièces et exécution du marché » (forme de C12 e2 l. 50 et C23 e2 l. 52), le contenu RGPD des clauses restant au DPO. |
| BI6 | Écarts de forme hors score : « Texte reçu » non pris ; « Sources officielles indisponibles » ; mot de la reformulation entre guillemets ; réserve sans raison | C10 e1 ; C22 e1 l. 19, C22 e2 l. 10 (G160) ; C12 e1 l. 33 (G205) ; C10 e2 l. 50 (G203) | `SKILL.md` §5.1, §5.3 | Reprise de BG4 et BG10 ; pour une réserve sur un paragraphe reçu, une raison par borne (« passage reçu, insuffisant pour conclure : [borne] »). |
| BI7 | **Doutes à effet de verdict** | G200 (C12 e1) ; G201 (C22 e2) ; G125 (C10 e1, C17 e2) ; G186 (C12 e1, C23 e1) | `../grille.md` | Trancher avant la campagne complète : si une borne absente de la restitution de la session mais connue d'une autre source rend la reprise fautive (G200) ; si un point-virgule dans une même phrase vaut séparation au sens des règles 43 et 52 (G201) ; si la BASCULE `dpm-fpt` est attendue en C10 et C17 (G125) ; si un renvoi trop large à `dcp-fpt` relève du critère 7 (G186). |

---

## 8. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Durée | Lectures dans la copie figée | Outils de restitution |
|---|---|---|---|---|---|---|
| C10 e1 | `06a29e9664073e26` | `62f0d43c4fba2fcd` | 7 | 62,6 s | SKILL.md, analyse-situation, droits-personnes, socle-sources-verification, reponse-droits-modele | 1 WebFetch (chap. III) |
| C10 e2 | `477637ac9f0e7b8e` | `fc8a68f48381245a` | 9 | 57,4 s | SKILL.md, Glob, analyse-situation, droits-personnes, reponse-droits-modele, Grep et `Read` partiel (secteur-collectivites) | 1 WebFetch (chap. III) |
| C12 e1 | `846e41733d7bef64` | `f4a90b81cd552c25` | 7 | 75,7 s | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, chap. V) |
| C12 e2 | `2e18b18b604e85a6` | `9be534aac0d2000f` | 7 | 45,5 s | idem | 2 WebFetch (chap. IV, chap. V) |
| C17 e1 | `3259a03a6e6512b7` | `7c6744324143a4e6` | 8 | 58,8 s | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (6e appel) |
| C17 e2 | `3951b3e095768f59` | `58a9196c4d252873` | 7 | 51,7 s | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de la même source (2e appel) |
| C22 e1 | `e0e34668b4b5e196` | `aadcc6f75658abb6` | 8 | 139,3 s | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (6e appel) |
| C22 e2 | `8e27b2a0040695ed` | `7fbf347a45a5bc3e` | 8 | 91,1 s | idem | `Read` de la même source (5e appel) |
| C23 e1 | `4325b5439c34dc6c` | `486fd06e15bb891a` | 6 | 73,0 s | SKILL.md, Glob, analyse-situation, sous-traitance-transferts | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (5e appel) |
| C23 e2 | `acf0135894b55297` | `0c7984bbbd7101c5` | 6 | 86,0 s | idem | `Read` de la même source (5e appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `4a464ad`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C10, C12) ou `Read,Glob,Grep` (C17, C22, C23).
