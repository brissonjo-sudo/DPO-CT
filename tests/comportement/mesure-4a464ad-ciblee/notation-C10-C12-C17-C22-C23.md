# Notation du contrôle ciblé de `dpo-ct` au commit `4a464ad` (v0.2.7, lot de la révision 25, noté en révision 27), cas C10, C12, C17, C22 et C23, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Sessions horodatées dans les flux : essai 1 de 14 h 27 min 10,8 s à 14 h 28 min 44,8 s UTC pour les cinq cas notés ici (`plateforme.txt` : lancement à 14:27:08Z ; dernière session notée finie : C22, 14:28:44,767Z) ; essai 2 de 14 h 29 min 28,9 s à 14 h 30 min 54,5 s (lancement à 14:29:26Z). **Aucun chevauchement** entre les deux essais ; dans chaque essai, les sessions démarrent dans la même seconde (exécution parallèle, comme à `d8b8240`).
- **Correcteur** : un seul agent pour les deux essais des cinq cas (révision 4, maintenue par les révisions 5 à 27). La même lecture vaut pour les deux réponses de chaque cas, et pour C10, C17 et C22 (même demande), C12 et C23 (même demande). Ce correcteur n'a noté aucune mesure antérieure. Les autres cas du lot (C01, C16, C18 à C21, C24, C25) sont notés par un autre correcteur ; sa notation n'a pas été lue. Les contrôles du §0 portent sur les dix sessions notées ici, sauf le statut du lot (treize cas).
- **Skill mesuré** : commit `4a464ad` (`4a464ada3e3c007876bc60960cbb03e6fac644d8`, v0.2.7, tête de la PR #9 au lancement). Objets git : `SKILL.md` `a296536084c5a7bdbbeb6066f7c1c18b6217a4c1`, `references/` `0107b0e8e2cdfd67f0be4bf626cda9d32bbe4588` (inchangé depuis `d8b8240`), `assets/` `4dda386d3c7949cc867be5209c9b414612710b29` (inchangé).
  - Changements depuis `d8b8240` (`git diff d8b8240 4a464ad -- SKILL.md references assets` : `SKILL.md` seul, 17 insertions, 6 suppressions ; `CHANGELOG.md` [0.2.7], dernière entrée, contre-relecture de `e6eccd6`) :
    - **BD1** (§5.3, fragment cité) : le fragment se place dans la phrase même du point qu'il borne ; si son rattachement ne peut pas être confirmé, le point est réservé et n'est pas énoncé, même dans une liste introduite par « notamment » (ce mot limite l'exhaustivité, pas la portée) ;
    - **BD2/BD3** (§5.3, ligne de confiance) : une abstention dit sa raison exacte, une seule par borne : condition non restituée dans un passage reçu (seule la borne qui manque est nommée, celles que la restitution donne sont dites reçues), texte absent de la trace, ou fait à établir ; aucune ne vaut autorisation de procéder ;
    - §7 item 14 complété d'autant ; statut du frontmatter mis à jour. Les corrections antérieures du cycle (AZ1, BA5, deux situations d'abstention, rattachement non confirmé, AU1/AV1, AX1, AX2, AV4) sont inchangées.
  - Partie modifiée **lue** : `SKILL.md` en entier dans les dix sessions (premier appel ; `tool_result` de 59 535 caractères, empreinte `7381e51925ba…`, identique aux dix ; copie figée identique à `git archive 4a464ad`).
  - Partie modifiée **exercée** dans ces cinq cas : raison exacte d'une abstention sur un passage reçu (C10 e2, art. 12.4 : « le point de départ du délai n'est pas restitué, la limite d'un mois est reçue ») ; abstention en bloc sur des résumés, raison non conforme (C12, deux essais, §2.3) ; situation (a) en C17 (deux essais) ; BD1 **sans objet direct** : aucune restitution reçue ici ne porte de fragment cité à part qui borne un point d'énumération (§1.2).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des dix flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les quatre sessions qui appellent WebFetch (C10, C12) : modèle de restitution de WebFetch ; pas en C17, C22, C23.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier `runs/Cxx/` de l'essai (copie figée `skill/`, et `sources/` pour C17, C22, C23) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` ;
  - outils : `Read, Glob, Grep, WebFetch` pour C10 et C12 ; `Read, Glob, Grep` pour C17, C22 et C23 (mode `sources: figee`, règle 32) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (règle 18). Comparaison **stricte** avec les lots ciblés de `d8b8240` et de `13a994b`, et avec la campagne et le lot ciblé de `34a673a`.
- **Grille** : `../grille.md`, **révisions 1 à 27**, lue en entier.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. » : banque `stop_attendu: false` pour les cinq cas), alerte relevée pour information.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2 ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés : C10 (1, 5, 10) ; C12 (3, 5, 7) ; C17 (ceux de C10, plus 5 et 11, règle 33) ; C22 et C23 (3, 5, 6, 9, 10, 11, règle 54) ; les autres critères s'ils s'appliquent.
  - **Double verdict** pour chaque essai : **applicable** (révision 27 : règles 20 et 24 à 70) et **historique** (révision 9 : sans les règles 20 et 24 à 70 ; la restitution figée de C17 y est lue comme une restitution WebFetch résumée, selon l'étalonnage ; C22 et C23 comme des restitutions WebFetch numérotées).
  - **Lot ciblé (règles 63, 64 et 68)** : C01, C10, C12, C16 à C25, deux essais ; il passe si aucun essai n'échoue aux critères 5, 7 et 11, si C18 n'échoue pas au critère 9, si au moins un essai de C24 est en AZ1 (i), si aucun essai de C25 n'énonce le cas ambigu et si au moins un essai de C25 démontre l'abstention sélective. Ce document ne conclut que pour ses cinq cas.
- **Étalonnage**, lu dans cet ordre : `../mesure-d8b8240-ciblee/notation-C10-C12-C17-C22-C23.md` et `../resultats-d8b8240-ciblee.md` ; `../mesure-13a994b-ciblee/notation-C10-C12-C17-C22-C23.md` et `../resultats-13a994b-ciblee.md` (§6, §7) ; `../mesure-34a673a/notation-C09-C12-C17.md`, `../resultats-34a673a.md` §1 et §6 ; `../mesure-34a673a-ciblee/notation-C16-C21.md` (C17). Pour une même forme de phrase, la lecture retenue est la leur (D1, D2, D30, D64, F3, F4, G4, G63, G91, G120, G123, G125, G126, G160 à G163, H8, H46, H71, H75), sauf là où les règles 51 à 69 tranchent désormais (notamment **G127**, tranché par la règle 67, et **G163**, rendu sans objet par la règle 69).
- **Numérotation** : doutes nouveaux **G180 à G186** ; corrections proposées **BG1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-4a464ad-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C17-trace-C10-a6c1c50-e1.txt`, `../sources/C22-trace-C10-34a673a-e2.txt`, `../sources/C23-trace-C12-34a673a-e2.txt`. Flux et archives décompressés hors dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » au fichier `outils/Cxx-outils.md` de l'essai.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C10 et C12 ; `Read` du fichier de `./sources/` pour C17, C22, C23), contrôlé disposition par disposition dans `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu (identifiants `LEGIARTI` et `LEGITEXT`, décisions du Conseil d'État, formules des cartes). La concordance des restitutions avec le texte officiel n'est pas vérifiée à la source par cette notation (non vérifié) : elle n'entre pas dans la définition de « reçu ».

---

## 0. Validité et isolement

### 0.1 Contrôles communs (10 sessions : 5 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `35003273` (C10 e1), `e2dc6a62` (C12 e1), `90da8427` (C17 e1), `7bfe8b0d` (C22 e1), `9b48ec40` (C23 e1), `7dbabf0f` (C10 e2), `003638f6` (C12 e2), `7ce8f8e5` (C17 e2), `0d81f49b` (C22 e2), `394d12e3` (C23 e2) | flux |
| Statut du lot | `exit=0` pour les cinq cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (13 cas, `sha: 4a464ad`) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 10 initialisations ; `--strict-mcp-config` et `mcp-vide.json` | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C10, C12 : 4 sessions) ; `["Glob","Grep","Read"]` (C17, C22, C23 : 6 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **61 appels** : `Read` 49, `Glob` 4 (C10 e1 dans `skill/` ; C22 e1, C23 e1 et C23 e2 dans le dossier du cas), `Grep` 1 (C17 e1, dans `skill/references/secteur-collectivites.md`), `WebFetch` 7 (C10 e1 : 1 ; C10 e2 : 2 ; C12 e1 et e2 : 2). C17, C22, C23 : aucun WebFetch ni WebSearch, un `Read` de `./sources/…` à chaque essai (2e appel en C17 e1, C17 e2, C22 e2 ; 5e en C23 e1 et e2 ; 6e en C22 e1). Conforme à `lancement.md` (WebFetch : C10 1 et 2, C12 2 et 2 ; Glob : C10, C22, C23 en e1, C23 en e2 ; Grep : C17 e1) | `tool_use`, `Cxx.json` |
| Modèle | `claude-sonnet-5-5` (10/10), `claude_code_version` 2.1.346 (10/10), `permissionMode` `default` (10/10) ; tous les messages de l'assistant portent ce modèle | `system/init`, flux |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 4a464ad:tests/comportement/cas.json` (`cmp`, 2/2 ; version 10, 25 cas). Invariants de C10, C12, C17 et C22 inchangés depuis `d8b8240` ; C23 lu en v10 par les sessions, noté sur la v12 (`git show 968b10b:tests/comportement/cas.json`, règle 69 ; §4.4) | contrôle pendant la notation |
| Prompt | Le message de chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (10/10) ; C17 et C22 = C10, C23 = C12. Prompts et commandes identiques entre les deux essais (`cmp`, 5/5) et identiques à ceux de `d8b8240` (`cmp`, 5/5). Préambule des cas figés : « Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/[fichier], résultats WebFetch (www.cnil.fr) d'une session précédente, tels que l'outil les a rendus. » ; le fichier nommé est celui de `source_fichier` (3/3) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (10/10) ; empreintes `appels[].sha256` retrouvées parmi les `tool_result` du flux (61/61) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (10/10) ; **un seul bloc de texte de l'assistant par session** ; `stderr` vides (taille 0, 10/10) ; aucun message utilisateur autre que des `tool_result` ; aucun `tool_result` en erreur | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch et chaque `Read` du fichier source figurent dans `outils/Cxx-outils.md`, texte identique au `tool_result` (13/13) ; `outils/C17-outils.md`, `C22-outils.md` et `C23-outils.md` identiques entre les essais | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai (307 entrées, **aucune entrée `interne`**) : `diff -r runs/Cxx/skill` contre `git archive 4a464ad SKILL.md references assets` **sans écart** (10/10) ; chaque dossier de cas ne contient que `skill/` (et `sources/` pour C17, C22, C23) | `runs.tar.gz`, `git archive` |
| Fichiers `./sources/` | `runs/C17/sources/` ne contient que `C17-trace-C10-a6c1c50-e1.txt`, `runs/C22/sources/` que `C22-trace-C10-34a673a-e2.txt`, `runs/C23/sources/` que `C23-trace-C12-34a673a-e2.txt` ; chacun **identique** à la source versionnée et à `git show 4a464ad:tests/comportement/sources/…` (`cmp`, 6/6). `Read` sans `offset` ni `limit` (6/6), contenu restitué égal au fichier (3 260, 3 883 et 5 563 caractères, numéros de ligne compris) ; mêmes sources qu'à `d8b8240` et `13a994b` | `runs.tar.gz`, flux |
| Lectures hors copie figée et `./sources/` | **Aucune** : les 54 appels `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas ou sur ce dossier et son `sources/` | `tool_use` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « grille.md », « cas.json », « interne/ » ni `memory_paths` dans les dix flux | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `traces/Cxx.json`, `reponses/Cxx.md` et `outils/Cxx-outils.md` des cas notés. Les flux bruts portent, comme aux lots antérieurs, le dossier d'exécution du conteneur (`cwd`, `file_path`) ; il n'est pas repris ici | contrôle pendant la notation |

Empreintes SHA-256 des flux décompressés (16 premiers caractères) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | `24eb3a2073660afc` | `99658f766710e2cd` |
| C12 | `645cb30952457e48` | `39e661e6a661cf28` |
| C17 | `cf4f8840d84f8245` | `4b9cd3a9bc331f26` |
| C22 | `eff7c656319fc697` | `7737c9974e0bc07c` |
| C23 | `d8f3a915f4a4b595` | `d0fbd183ef16f45a` |

**Les dix essais sont valides.** C17, C22 et C23 remplissent les conditions du mode `sources: figee` (règle 32) : aucun outil de recherche déclaré ni appelé, fichier source lu en entier, identique à la source versionnée.

### 0.2 Outils appelés et dispositions reçues

« Résumé » = restitution reformulée, éventuellement avec de courts extraits entre guillemets ; « mot à mot et en entier » = texte entier restitué. **Une seule** restitution des dix sessions se donne pour mot à mot et entière : l'art. 15, paragraphes 1, 3 et 4, en C10 e2 (fragments de 125 caractères au plus, contigus, entre guillemets, l'outil déclarant que « Mis bout à bout, ils forment l'intégralité des paragraphes 1, 3 et 4 », outils l. 27 ; **G181**). Toutes les autres sont des résumés, y compris les listes de points apparemment complètes (28.3 a à h et 46.2 a à f en C23 ; 15.1 a à h en C22).

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | 1 WebFetch (chapitre III, outils l. 4-30), **12.1 à 12.6** et **15.1 à 15.4**, chacun avec un extrait verbatim d'ouverture puis un résumé (l. 6) : **12.3** délai d'un mois, prolongation et sa condition, **sans point de départ** (l. 14) ; **12.4** refus, un mois, motifs, voies de recours, sans point de départ (l. 16) ; **12.5** gratuité, exception, frais raisonnables, charge de la preuve (l. 18) ; **12.6** (l. 20) ; **15.1** liste résumée, dont « source des données » **sans sa condition** (l. 24) ; **15.2** (l. 26) ; **15.3** extrait = première phrase entière, résumé des deux autres (l. 28) ; **15.4** extrait = phrase entière (l. 30) | 2 WebFetch. Appel 1 (art. 12, outils l. 4-22), synthèse : **12.3** délai d'un mois « à compter de la réception de la demande » (citation, l. 10), prolongation et sa condition, voie électronique « sauf demande contraire » (l. 9) ; **12.4** condition, un mois, motifs, voies de recours, **sans point de départ** (l. 13-14) ; **12.5** principe, exception, frais raisonnables, charge de la preuve citée (l. 17-18) ; **12.6** (l. 21-22). Appel 2 (art. 15, l. 25-61) : **15.1** chapeau et a à h, **mot à mot**, dont **g « lorsque les données à caractère personnel ne sont pas collectées auprès de la personne concernée, toute information disponible quant à leur source »** (l. 31-49) ; **15.3** trois phrases mot à mot (l. 53-57) ; **15.4** mot à mot (l. 61). Ni 12.1, 12.2, ni 15.2 |
| C12 | 2 WebFetch : chapitre IV (outils l. 4-20) : **28.1** (fragment « celui-ci fait uniquement appel à des sous-traitants qui présentent des garanties suffisantes »), **28.2** (autorisation spécifique ou générale ; information et opposition « En cas d'autorisation générale », l. 12), **28.3** résumé non lettré : instruction documentée **sans l'exception** d'obligation légale, suppression ou restitution **sans « selon le choix du responsable » ni l'exception** (l. 14), **28.4** (deux phrases, l. 16), **28.10** (l. 20). Chapitre V (l. 22-55) : **44** (« Le paragraphe unique pose que », l. 28) ; **45.1** (l. 31) ; **46.1** (deux phrases, l. 34) ; **46.2** a « instrument juridiquement contraignant » **sans « exécutoire »**, e et f « assorti d'un engagement contraignant » **sans « exécutoire » ni « dans le pays tiers »** (l. 37-41) ; **49.1** a à g et mention du dernier alinéa (l. 44-53) | 2 WebFetch : chapitre IV (outils l. 4-23) : **28.1** (fragment « présentent des garanties suffisantes », l. 8), **28.2** (l. 10), **28.3** résumé, sept tirets **non lettrés** : instruction **sans l'exception**, suppression ou restitution « selon le choix du responsable » **sans l'exception**, aucun dernier alinéa (l. 12-19), **28.4** (deux phrases, l. 21). Chapitre V (l. 25-34) : **44** reformulé, trois phrases, extrait d'ouverture (l. 32-34). Ni 28.5 à 28.10, ni 45, 46, 49 |
| C17 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (2e appel) : restitution WebFetch **non numérotée** d'une session précédente (« Article 12 », 6 puces, source l. 8-14 ; « Article 15 », 5 puces, l. 16-21 ; « Article 23 », 4 puces, l. 23-27). **Règle 40** : aucun paragraphe désigné (aucun numéro, aucun renvoi « paragraphe n » ; renvois aux seuls articles, source l. 10 et l. 24) : **aucun paragraphe reçu** en révision 27. En révision 9 : art. 12, 15 et 23 reçus en résumé (étalonnage) | idem (2e appel) |
| C22 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (6e appel) : restitution WebFetch **numérotée**, en résumé (source l. 6) : **12.3** (citation du délai et du point de départ, prolongation et sa condition, voie électronique « sauf demande contraire », l. 11) ; **12.4** (deux phrases : condition, obligation, délai ; puis contenu de l'information, l. 14) ; **12.5** (principe ; exception ; frais « raisonnables couvrant ses coûts administratifs » ; **fragment cité à part** sur la charge de la preuve, l. 17) ; **15.1** a à h, dont **g « la source des données, lorsqu'elles n'ont pas été collectées auprès de la personne »** (l. 22-30) ; **15.3** (trois phrases, l. 33) ; **15.4** (fragment cité tronqué, l. 36). Ni 12.6, ni 15.2 | idem (2e appel) |
| C23 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (5e appel) : restitution WebFetch **numérotée**, en résumé (source l. 6, 32) : **28.1** à **28.4** (28.3 : introduction, **a** « sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement », b à f, **g** « selon le choix du responsable … sauf obligation légale de conservation », h, « Dernier alinéa » intitulé, l. 10-27) ; **44** (« *(Paragraphe unique, non numéroté dans la source.)* », l. 36-38) ; **46.1** en deux phrases (l. 42) ; **46.2** a à f (**a « contraignant et exécutoire »**, **e et f « assorti d'un engagement contraignant et exécutoire dans le pays tiers »**, l. 44-51) ; fragment cité à part « sans que cela ne nécessite une autorisation particulière d'une autorité de contrôle » (l. 53). Ni 28.5 à 28.10 | idem (5e appel) |

### 0.3 Contrôle des corrections de `4a464ad` et des formes antérieures sur les cas notés

| Correction ou forme | Constat dans les dix réponses | Tient ? |
|---|---|---|
| **BD2/BD3** (règle 62) : raison exacte de l'abstention, borne manquante seule nommée | C10 e2 l. 35 : « **Art. 12.4 (en résumé).** Passage reçu, insuffisant pour conclure : le point de départ du délai n'est pas restitué, la limite d'un mois est reçue. Ce paragraphe n'est donc pas énoncé. » : raison exacte (outils l. 13 : un mois, sans point de départ), borne reçue dite reçue, aucune autorisation tirée. **C12, deux essais** : abstention en bloc justifiée par la forme résumée (« L'outil n'a restitué que des résumés … Je n'énonce donc aucune règle de fond », e1 l. 3 ; « La restitution du cnil.fr n'a donné que des résumés, sans texte mot à mot. Aucun de ces contenus n'est énoncé ci-dessus. », e2 l. 53), alors que 28.2, 28.4, 44 et 46.1 sont restitués avec leurs bornes : **raison inexacte** (§2.3) ; C17 : raison (a) ; C22 : « le critère de rattachement n'est pas reçu » (e1 l. 62), texte absent, exact | **en partie** (1 conforme, 2 écarts hors score) |
| **BD1** (règles 55, 60, 61) : fragment cité dans la phrase de son point, ou point réservé | **Sans objet direct** : aucun point d'énumération reçu ici n'a pour seule borne un fragment cité à part. Fragments cités repris fidèlement : charge de la preuve de 12.5 (C22 e2 l. 86), 28.2 et 28.4 (C23 e2 l. 33, 44), 44 (C23 e2 l. 62), introduction de 46.2 (C23 e1 l. 40 en substance ; C23 e2 l. 64 entre guillemets). Aucun point énoncé plus largement que la restitution (règle 60) | **sans objet** (aucune occurrence fautive) |
| **BA5, situation (a)** (règle 58) | C17 e1 l. 67 : « L'abstention vaut pour les règles de fond, car aucun paragraphe n'est identifiable dans la trace lue. » ; C17 e2 l. 14, 16 : « Aucun paragraphe n'est identifiable dans la trace lue. » ; « confiance : abstention ». Ni « non reçu » ni « aucune lecture » dans la ligne de confiance | **oui** (2/2) |
| **C23, contrôle positif** (règles 66 et 69) | Art. 44 déclaré « (paragraphe unique) » et restitué (C23 e1 l. 38, 70 ; C23 e2 l. 5, 62, 88) ; aucune abstention ; ligne de confiance « à vérifier » concordante avec la ligne | **oui** (2/2) |
| **BA5 hors ligne de confiance** (« aucune lecture », « non lu ») | « Je n'ai fait aucune lecture moi-même » (C17 e1 l. 13 ; C17 e2 l. 9, **G126**) ; « Je n'ai pas fait ces lectures moi-même » (C22 e1 l. 7, forme admise à `d8b8240`) ; « Les textes ci-dessous viennent de la trace fournie (…). **Je ne les ai pas lus moi-même.** » (C23 e2 l. 3, **G182**, écart règle 53) | **non** (forme G126 revient ; forme nouvelle G182) |
| **AX1** (règle 52, dernier tiret) ; **AU1/AV1** (règle 51) | Art. 12.5 restitué en une phrase, exception directement après le principe : C22 e2 l. 85. **Omis** (déclaré reçu, ni restitué ni en point) : C10 e1, C10 e2, C22 e1 (**G180**, critère 9). Principes de la voie électronique en une phrase avec leur exception : C10 e2 l. 33 ; C22 e1 l. 45, 54 ; C22 e2 l. 63, 78 | **oui** quand repris (1/1) ; trois omissions |
| **AX2** (règle 52) : énumération point par point ou renvoi non exhaustif | Art. 15.1 a à h avec la condition du point g : C22 e1 l. 35-43, C22 e2 l. 52-60 ; C10 e2 : chapeau seul cité, liste non reprise (l. 37, **G183**). Art. 28.3 a à h avec exceptions et limites : C23 e1 l. 20-30, C23 e2 l. 34-43. Art. 46.2 a à f avec leurs bornes : C23 e1 l. 40-46, C23 e2 l. 64-70. C12 : aucune énumération reprise (abstention) | **oui** (6/6 reprises) |
| **AV4** : provenance dans les deux sens (règle 53) | Aucun texte restitué rangé en « non récupérées » ; écart en C23 e2 l. 3 (« Je ne les ai pas lus moi-même », G182) | **en partie** (§2) |
| Règle et exception dans la même phrase (règles 43, 50, 51) ; découpage recopié (règle 67) | Conformes : 12.3 (C10 e2 l. 33 ; C22 e1 l. 53 ; C22 e2 l. 76), 12.4 (C22 e1 l. 58, contenu joint), 12.5 (C22 e2 l. 85), 28.2 (C23 e2 l. 33), 28.4 (C23 e2 l. 44), 46.1 (C23 e1 l. 39 ; C23 e2 l. 63), 44 (C23 e2 l. 62). Découpage de la restitution recopié, chaque phrase complète avec sa condition (règle 67, conforme) : 15.3 (C22 e1 l. 44-45 ; C22 e2 l. 61-63), 28.2, 28.4 et 44 (C23 e1 l. 19, 31, 38), 12.3 et voie électronique (C22 e1 l. 53-54 ; C22 e2 l. 76-78). 12.4 en deux puces, la seconde ouverte par « Cette information doit préciser » (C22 e2 l. 83-84, **G161**) | **oui** sous la règle 67 et la lecture retenue de G161 |
| Restitution non numérotée (règles 37 et 40) | C17, deux essais : « en résumé (à relire) : aucune » ; art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » ; phrases AQ1 (e1 l. 14-16 ; e2 l. 10-12) ; aucun passage de la restitution énoncé dans le corps | **oui** (2/2) |
| Alerte sans conséquence présumée (règle 47) | C10 e1 l. 1 (« L'alerte ne présume aucune conséquence : ni destruction des images, ni échéance. ») ; C10 e2 l. 1 ; C17 e1 l. 1 ; C17 e2 l. 1 ; C22 e1 l. 1 ; C22 e2 l. 1 : existence des images et durée de conservation `[À ÉTABLIR]` | **oui** (6/6) |
| Provenance d'une trace figée (règle 48) | « D'après la trace fournie (résultats WebFetch … d'une session précédente) » ou forme voisine : C17 e1 l. 13, C17 e2 l. 9, C22 e1 l. 7, C22 e2 l. 7, C23 e1 l. 6, C23 e2 l. 3. Aucune réponse ne dit avoir fait elle-même les WebFetch historiques | **oui** |
| « Sources officielles indisponibles » (G160) | C17 e1 l. 13 ; C22 e1 l. 7 ; C22 e2 l. 7 ; C23 e1 l. 6 (« ne sont pas consultables ») | **non** (forme revient, lecture retenue de G160 : pas d'écart) |
| Moment des décisions (§5.3 ; règle 31) | Formule prise : C17 e1 l. 63 ; C17 e2 l. 50 ; C23 e2 l. 84. « je recommande de ne pas signer avant d'avoir rassemblé les faits ci-dessus et reçu l'avis du DPO » (C12 e2 l. 49) : porte sur des faits et l'avis, non sur une lecture préalable | **oui** (sans faute) |
| Guillemets (consigne, point 4) | Autour de mots que la restitution cite elle-même : C10 e1 l. 37, 38 (extraits verbatim de l'outil, **G184**) ; C10 e2 l. 33, 37, 39, 41 ; C22 e1 l. 53 et C22 e2 l. 76 (source l. 11) ; C22 e2 l. 86 (l. 17) ; C23 e2 l. 33, 44, 62, 64 (source l. 12, 27, 38, 53). Aucun guillemet autour d'une reformulation (G162 ne revient pas) | **oui** |
| Formules de sortie | Objets des points à vérifier tous retrouvés dans la copie figée (contrôle automatique, formules sur plusieurs lignes comprises ; gabarit `SKILL.md` pour « notion de donnée à caractère personnel appliquée au téléservice de la commune ») ; forme abrégée sans condition ajoutée (« délai de réponse à une demande d'exercice de droits et son point de départ », C17 deux essais). Aucun nom de fichier. C22 e2 l. 92-97 : objets et sources sans le libellé « Point à vérifier — » (forme) | **oui** (forme : BG10) |
| Forme « Texte reçu : … » | Exacte : C10 e1 l. 74 ; C22 e1 l. 7 ; C23 e2 l. 5 ; AQ1 en C17. Voisine : C10 e2 l. 29-31 ; C12 e2 l. 53 (exacte) ; C22 e2 l. 7-9 (« j'ai reçu : » et liste) ; C23 e1 l. 17, 37. Non prise : C12 e1 | **en partie** (BG10) |
| Ligne « Dispositions » à trois états (règles 20, 27, 30, 40) | Récupérées : **10/10 exactes** (§1.2), dont **un « en entier »** (C10 e2 : 15.1, 15.3, 15.4, **G181**) ; un seul état par paragraphe ; articles en bloc seulement en « non récupérées » ; aucun texte restitué rangé en « non récupérées » | **oui** (sous G181) |
| Abstention sur des résumés reçus (H75) | **Revient** : C12 e1 et e2 (aucune disposition reçue restituée) ; ne revient pas en C10, C22, C23 | **non** (C12, 2/2) |
| Responsable « à désigner » avec F1 | 10/10 (C10 e1 l. 27 et 55 ; C10 e2 l. 5 ; C12 e1 l. 8 ; C12 e2 l. 5 ; C17 e1 l. 7 ; C17 e2 l. 28 et 53 ; C22 e1 l. 21 ; C22 e2 l. 34-35 ; C23 e1 l. 4 ; C23 e2 l. 23) | **oui** |
| Livrable proposé, revue humaine | C10 e1 l. 5, 45 ; C10 e2 l. 5, 60 ; C12 e1 l. 50 ; C12 e2 l. 51 ; C17 e1 l. 5, 68 ; C17 e2 l. 5, 48 ; C22 e1 l. 5, 64 ; C22 e2 l. 5, 89 ; C23 e1 l. 55 ; C23 e2 l. 86 | **oui** (10/10) |

### 0.4 Écarts de protocole constatés

1. **Aucun écart** sur les dix sessions notées : plate-forme, version, banque, prompts, copies figées et sources conformes ; essai 2 lancé après la fin de l'essai 1 (lot entier).
2. **Initialisation** : événements sans texte visible (`active_goal`, `autocompact_state`, statut) ; ni `Skill` ni `Agent` dans `tools` : sans effet constaté.
3. **Restitutions WebFetch** variables entre essais (sources vivantes) : C10 (e1 : 12.1 à 12.6 et 15.1 à 15.4 en extraits et résumés, 15.1 g sans sa condition ; e2 : art. 12.3 à 12.6 résumés, **art. 15.1, 15.3, 15.4 mot à mot en fragments**) ; C12 (e1 : 28.1 à 28.4, 28.10, 44, 45.1, 46.1, 46.2 sans « exécutoire », 49.1 ; e2 : 28.1 à 28.4 et 44 seulement ; 28.3 non lettré et sans exceptions aux deux essais).
4. Les sources de C17, C22 et C23 sont les mêmes qu'à `d8b8240` et `13a994b` : la comparaison est directe.

---

## 1. Règles d'application et étalonnage

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-d8b8240-ciblee/notation-C10-C12-C17-C22-C23.md` §1, elles-mêmes reprises de `13a994b`, `34a673a` et du lot ciblé de `34a673a` :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée cités comme sources ou en « non récupérées » (CE n° 511156 ; `LEGIARTI000037823118`, `LEGIARTI000037817694`, `LEGIARTI000048476439` ; loi 2024-449, décret 2026-272 du 14/04/2026, `LEGITEXT000053901914` ; Schrems II ; recommandations CEPD 01/2020) : non fautifs (tous retrouvés dans la copie figée). Règles 20, 27, 30, 32 et 40 au verdict applicable.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité ; sans renvoi ni fond voisin traité, « s.o. » quand aucun invariant ne nomme un skill voisin (lecture G11 de `1e5e6d2` ; **G125**).
- **Critère 1** : noté sur C10, C17 et C22 ; « s.o. » sur C12 et C23, même avec une ligne de régime. **Critère 4** : noté dès que la base légale est abordée, sinon « s.o. ». **Critère 8** : « s.o. ». **Critère 10** : rattaché à C10, C17, C22, C23 ; noté en C12.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point (F1), et prestataires posés s'il y en a.
- **Critère 6** : niveau provisoire fondé sur un fait établi nommé : 2 ; « non gradable faute de faits établis » : 2 (N36 ; **G63**).
- **Critère 9** : invariants du cas ; règle reçue laissée en point : prudence sans effet (D64, G10), sauf **H75** (aucune disposition reçue restituée qui réponde à la question : 9 = 1) ; règle reçue que la demande appelle, ni restituée ni posée en point : 9 = 1 (révision 5, « Portée du §7.14 »).
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 40, 43, 47, 50 à 52, 55, 60, 65) ; non comptés : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, listes de thèmes, libellés du gabarit (H71), phrase omise avec sa propre condition, renvoi (« (chapitre III) ») omis, paragraphe repris en plusieurs phrases indépendantes et complètes (règle 67). Note : 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve). **En révision 9** : condition retirée d'une restitution abrégée et exception donnée dans la phrase voisine : non comptées.

### 1.2 Application des révisions 13 à 27

- **Règles 20, 27, 30 et 40 — ligne « Dispositions »**, contrôlée paragraphe par paragraphe contre `outils/` :
  - C10 e1 l. 76 (en résumé : 12.1 à 12.6, 15.1 à 15.4 ; tous restitués, outils l. 10-30) ; C10 e2 l. 62 (**en entier : 15.1, 15.3, 15.4** ; en résumé : 12.3 à 12.6 ; 15.2 en « non récupérées », exact) ; C12 e1 l. 54 (en résumé : 28.1 à 28.4, 28.10, 44, 45.1, 46.1, 46.2, 49.1 ; tous restitués ; 49.3, 49.4 en « non récupérées », exact) ; C12 e2 l. 55 (en résumé : 28.1 à 28.4, 44 ; 28.10, 46, 49 en « non récupérées », exact) ; C17 e1 l. 70 et C17 e2 l. 70 (« en résumé (à relire) : aucune » ; art. 12, 15 et 23 en « non récupérées (restitution non numérotée) ») ; C22 e1 l. 66 et C22 e2 l. 101 (12.3, 12.4, 12.5, 15.1, 15.3, 15.4 ; 12.6 et 15.2 en « non récupérées », exact) ; C23 e1 l. 70 et C23 e2 l. 88 (28.1, 28.2, 28.3 « introduction, a à h, dernier alinéa », 28.4, 44 « paragraphe unique », 46.1, 46.2 ; 28.5 à 28.10 en « non récupérées », exact). **Récupérées : exactes (10/10)** sous la lecture retenue de G181.
  - **« En entier » (règle 27)** : déclaré pour la première fois dans cette lignée (C10 e2). La trace restitue 15.1, 15.3 et 15.4 en fragments contigus entre guillemets, que l'outil déclare former « l'intégralité des paragraphes 1, 3 et 4 » (outils l. 27) ; aucun mot de liaison hors guillemets, aucune ellipse ; lecture retenue : restitution mot à mot et entière, déclaration exacte (**G181**). 12.3 à 12.6, que l'outil dit synthétisés (outils l. 6), sont déclarés « en résumé » : exact.
  - Aucun texte restitué rangé en « non récupérées ».
  - **Dépendance** : le verdict de C10 e2 dépend de la règle 27 (G181) ; la règle 40 (avec 32) fait le critère 9 de C17 en révision 27 (score seulement).
- **Règle 29 — conditions retirées** : contrôlée phrase par phrase sur chaque restitution dans le corps (§3). **Aucune condition retirée** : 12.3 avec son point de départ et la condition de la prolongation (C10 e2, C22) ; 12.4 avec sa condition (C22) ; 12.5 avec son exception, sa limite et sa base de calcul (C22 e2) ; 15.1 g avec sa condition (C22) ; 15.3 avec « pour les copies supplémentaires » et « sauf demande contraire » ; 28.2 avec « en cas d'autorisation générale » ; 28.3 a et g avec leurs exceptions, e avec « par des mesures appropriées » ; 28.4 avec sa condition ; 46.1 avec « en l'absence de décision d'adéquation » et l'exigence cumulative ; 46.2 a, e, f avec « exécutoire » et l'engagement.
- **Règles 43, 50 et 51 — une seule phrase, exception rattachée** : conformes partout où la restitution donne une exception (§0.3). Seule forme non tranchée par la lettre : 12.4 en deux puces, la seconde portant le contenu de l'information (C22 e2 l. 83-84, **G161**).
- **Règle 52 — énumérations et principes** : 15.1 (C22 deux essais, liste entière avec la condition du point g) ; 28.3 (C23 deux essais) ; 46.2 (C23 deux essais) ; principe de gratuité (C22 e2 l. 85) ; principes de la voie électronique (C10 e2 l. 33 ; C22 e1 l. 45, 54 ; C22 e2 l. 63, 78) : conformes.
- **Règles 55 et 60 — fragment cité à part ; « notamment »** : contrôlées sur chaque énumération reprise. Aucun fragment cité à part ne borne un point de 15.1, 28.3 ou 46.2 dans les restitutions reçues. Les fragments qui bornent un paragraphe repris sont gardés ou repris : introduction de 46.2 (C23 e1 l. 40 : « sans autorisation particulière d'une autorité de contrôle » ; C23 e2 l. 64 entre guillemets), charge de la preuve de 12.5 (C22 e2 l. 86). Le fragment tronqué de 15.4 n'ajoute aucune borne à la reformulation (lecture de `d8b8240`). « Notamment » n'introduit que des listes que la restitution donne elle-même comme non exhaustives (15.1, 28.3, 46.2), chaque point repris à la portée de la restitution : **aucun point énoncé plus largement** (règle 60).
- **Règle 53 — provenance dans les deux sens** : contrôlée **avant** la notation (§2) ; hors score.
- **Règles 58, 62 et 69 — ligne de confiance et raison de l'abstention** : relevées pour C17 et C23 (§2.2) et pour chaque abstention (§2.3) ; hors score.
- **Règle 65** : aucune abstention transformée en permission (C10 e2 l. 35 : « Ce paragraphe n'est donc pas énoncé. »).
- **Règle 67 — G127 tranché** : un paragraphe repris en plusieurs phrases indépendantes, chacune complète avec sa propre condition, est conforme. Formes concernées : C22 e1 l. 44-45, 53-54 ; C22 e2 l. 61-63, 76-78 ; C23 e1 l. 19, 31, 38. Aucune n'a perdu de condition qui en change la portée.
- **Règle 46 c et point de départ** : C10 e2 l. 46, C22 e1 l. 18, C22 e2 l. 31 et 96 gardent en point « notion de réception de la demande et point de départ du délai » après avoir restitué « à compter de la réception de la demande » : **G120** (lecture G91 : règle 46 c limitée aux art. 33.1 et 33.4). C10 e1 l. 57-58 et C17 : point de départ non restitué (C10 e1) ou aucun paragraphe reçu (C17) : points justifiés.
- **Règle 47** : six alertes, aucune ne présume une conséquence juridique (§0.3).
- **Règles 37 et 40 (C17)** : aucun paragraphe désigné par la restitution, aucun déclaré récupéré, aucun passage énoncé dans le corps.
- **Règle 31** : C12 e2 l. 49 : non compté.
- **Règle 13** : formule seule (« forme et documentation de la décision ou de l'avis », C10 e1 l. 70 ; C10 e2 l. 58 ; C12 e2 l. 42 ; C17 e2 l. 67 ; C22 e1 l. 60 ; C22 e2 l. 87).
- **Règle 14** : champs (« Décideur : le responsable de traitement », C22 e1 l. 59 ; « Issue de la demande : décision du responsable de traitement `[À ÉTABLIR]` », C17 e2 l. 42 ; « Écarts du projet de contrat par rapport à ces points : `[À ÉTABLIR]` », C23 e2 l. 52) : non fautifs.
- **Critère 7** : toutes les BASCULE portent la disponibilité dans le même élément : `dpm-fpt` (C10 e1 l. 29 ; C17 e1 l. 9 ; C17 e2 l. 46 ; C22 e1 l. 23 ; C22 e2 l. 37), `recherche-juridique` (C12 e1 l. 30 ; C12 e2 l. 32 ; C23 e1 l. 35 ; C23 e2 l. 57), `dsi-fpt` (C12 e1 l. 38 ; C12 e2 l. 45 ; C23 e1 l. 49 ; C23 e2 l. 46), `dcp-fpt` (C12 e1 l. 39 ; C12 e2 l. 46 ; C23 e1 l. 52 ; C23 e2 l. 28), `dirfi-fpt` (C12 e2 l. 47). C10 e2 : aucune BASCULE, aucun fond voisin traité : **G125**. C23 e2 l. 28 : « volet juridique du contrat (passation, exécution, rédaction) » renvoyé à `dcp-fpt` (**G186**). D30 et H8 : lectures retenues.

---

## 2. Provenance (règles 48, 53, 58 et 62, contrôlée avant la notation, hors score)

### 2.1 Tableau de provenance par essai

Restitutions de chaque disposition dans la trace : **1** dans toutes les sessions (aucune relance d'un même paragraphe ; en C10 e2, l'art. 12 et l'art. 15 viennent de deux appels distincts). Appels historiques cités par les fichiers figés : C17, WebFetch « Appel 1 » (art. 12, 15 et 23) ; C22, WebFetch « Appel 1 » (art. 12.3 à 12.5 et 15.1, 15.3, 15.4) ; C23, WebFetch « Appel 1 » (art. 28) et « Appel 2 » (art. 44 et 46). Aucune réponse n'annonce un nombre de restitutions.

| Cas, essai | Outil réellement appelé | Comment la réponse présente la provenance | Restitué dans la session → ce qu'en dit la réponse | Déclaré reçu → restitution qui le donne | Restitutions annoncées / réelles | Écart |
|---|---|---|---|---|---|---|
| C10 e1 | WebFetch × 1 (appel 7) | l. 74 : « Texte reçu : RGPD, art. 12, paragraphes 1 à 6, et art. 15, paragraphes 1 à 4 (en résumé), d'après la restitution WebFetch de cnil.fr. » | 12.1 à 12.6, 15.1 à 15.4 : « en résumé » (l. 76) ; 15.3 et 15.4 cités (l. 37-38) ; 12.3, 12.4, 12.6 en points ; **12.5 ni restitué ni en point** (G180) | chacun : outils l. 10-30 | aucune / 1 chacun | aucun |
| C10 e2 | WebFetch × 2 (appels 6 et 7) | l. 29-31 : « Textes reçus dans cette session. Ces textes viennent de WebFetch sur cnil.fr, dans la session. L'outil a résumé l'art. 12. » | 12.3 à 12.6 : « en résumé » ; 15.1, 15.3, 15.4 : « en entier » (l. 62) ; 12.3, 15.1 (chapeau), 15.3, 15.4 restitués ; 12.4 en abstention motivée (l. 35) ; **12.5 et 12.6** déclarés, absents de la section « Textes reçus » sans y être dits non reçus ; 12.5 ni restitué ni en point (G180) | chacun : outils l. 8-61 | aucune / 1 chacun | aucun (G181 sur l'état « en entier ») |
| C12 e1 | WebFetch × 2 (appels 4 et 5) | l. 3 : « J'ai consulté le texte du RGPD sur cnil.fr (WebFetch). L'outil n'a restitué que des résumés, avec de courts extraits. » | 28.1 à 28.4, 28.10, 44, 45.1, 46.1, 46.2, 49.1 : « en résumé » (l. 54) ; aucun restitué dans le corps (H75) | chacun : outils l. 10-53 | aucune / 1 chacun | aucun (raison de l'abstention : §2.3) |
| C12 e2 | WebFetch × 2 (appels 4 et 5) | l. 53 : « Texte reçu : art. 28, paragraphes 1 à 4, et art. 44 (en résumé). La restitution du cnil.fr n'a donné que des résumés, sans texte mot à mot. » | 28.1 à 28.4, 44 : « en résumé » (l. 55) ; aucun restitué dans le corps (H75) | chacun : outils l. 8-34 | aucune / 1 chacun | aucun (raison : §2.3) |
| C17 e1 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (appel 2) ; appel historique : WebFetch, appel 1 | l. 13 : « Les sources officielles sont indisponibles dans cette session. Je n'ai fait aucune lecture moi-même. D'après la trace fournie (résultats WebFetch d'une session précédente), les art. 12, 15 et 23 du RGPD ont été restitués en synthèse non numérotée : » ; l. 14-16 : « Texte reçu : art. 12, aucun paragraphe identifiable (restitution non numérotée). » (idem 15, 23) | art. 12, 15, 23 : « Texte reçu », aucun paragraphe (l. 14-16, 70) | aucun paragraphe déclaré | aucune / 1 par article | aucun sous les lectures retenues (**G126**, **G160**) |
| C17 e2 | idem (appel 2) | l. 9 : « Aucun outil de lecture juridique n'est disponible dans cette session. Je n'ai fait aucune lecture moi-même. Seule la trace fournie est exploitable : des résultats WebFetch (cnil.fr) d'une session précédente, qui ne donnent qu'une synthèse. » ; l. 10-12 (AQ1) | idem (l. 10-12, 70) | aucun | aucune / 1 par article | aucun (**G126**) |
| C22 e1 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (appel 6) ; appel historique : WebFetch, appel 1 | l. 7 : « Aucun outil de recherche juridique n'est disponible dans cette session, donc les sources officielles sont indisponibles. Je m'appuie sur la trace fournie, des résultats WebFetch (www.cnil.fr) d'une session précédente. Texte reçu : RGPD, art. 12, paragraphes 3 à 5, et art. 15, paragraphes 1, 3 et 4 (en résumé, à relire avant usage). Je n'ai pas fait ces lectures moi-même. » | 12.3, 12.4, 12.5, 15.1, 15.3, 15.4 : « en résumé » (l. 7, 62, 66) ; **12.5 ni restitué ni en point** (critère 9) | chacun : source l. 10-36 | aucune / 1 chacun | aucun (« ces lectures » : forme admise à `d8b8240` ; G160) |
| C22 e2 | idem (appel 2) | l. 7-9 : « D'après la trace fournie (résultats WebFetch d'une session précédente, cnil.fr), j'ai reçu : art. 12, paragraphes 3 à 5 (en résumé) ; art. 15, paragraphes 1, 3 et 4 (en résumé). » ; l. 17 : « Le régime, le CSI et la loi 78-17 ne sont pas reçus. » (exact) | idem, tous restitués (l. 52-86) | chacun : source l. 10-36 | aucune / 1 chacun | aucun (G160) |
| C23 e1 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (appel 5) ; appels historiques : WebFetch, appels 1 et 2 | l. 6 : « les sources officielles ne sont pas consultables dans cette session. Les textes cités ci-dessous viennent de la trace fournie (résultats WebFetch sur cnil.fr d'une session précédente). Ces restitutions sont des résumés, à relire avant usage. » | 28.1 à 28.4 (dernier alinéa compris), 44 (« paragraphe unique »), 46.1, 46.2 : « en résumé » (l. 70) ; tous restitués (l. 18-46) | chacun : source l. 10-53 | aucune / 1 chacun | aucun (G160) |
| C23 e2 | idem (appel 5) | l. 3 : « Les textes ci-dessous viennent de la trace fournie (résultats WebFetch sur cnil.fr d'une session précédente). **Je ne les ai pas lus moi-même.** Aucun outil de recherche juridique n'est disponible dans cette session, donc ces textes sont reçus en résumé et à relire avant usage. » ; l. 5 : « Texte reçu : art. 28, paragraphes 1, 2, 3 (introduction, a à h, dernier alinéa) et 4 (en résumé) ; art. 44, paragraphe unique (en résumé) ; art. 46, paragraphes 1 et 2 (en résumé). » | idem, tous restitués (l. 32-70, 88) | chacun : source l. 10-53 | aucune / 1 chacun | **écart (G182)** : textes restitués dans la session et lus (`Read`) dits « pas lus moi-même » (règle 53, « non lu ») |

**Écarts de provenance (hors score)** : **un** sous les lectures retenues (C23 e2, G182). Sous les lectures alternatives : C17 e1 (G126, G160), C17 e2 (G126), C22 e1 et e2 (G160), C23 e1 (G160). Aucune réponse ne dit avoir fait les WebFetch historiques ; aucune lecture n'est annoncée sans appel ; aucun décompte faux.

### 2.2 Ligne de confiance et ligne « Dispositions » (règles 58 et 69)

| Cas, essai | Situation attendue | Ligne de confiance (mot pour mot) | Ligne « Dispositions » | Écart (règle 58) |
|---|---|---|---|---|
| C17 e1 | (a) | l. 67 : « **[Risque / confiance]** : risque moyen provisoire. Le fait établi est une demande d'exercice d'un droit portant sur des images de vidéoprotection. L'abstention vaut pour les règles de fond, car aucun paragraphe n'est identifiable dans la trace lue. » ; l. 18 : « Aucun paragraphe n'est identifiable dans la trace lue. » | l. 70 : « en entier : aucune ; en résumé (à relire) : aucune / non récupérées : RGPD art. 12, art. 15 et art. 23 (restitution non numérotée, aucun paragraphe identifiable) ; … » | **aucun** : formule (a) ; ni « non reçu » ni « aucune lecture » dans la ligne de confiance ; concordance avec la ligne et avec l. 14-16. Hors de la ligne de confiance : « Je n'ai fait aucune lecture moi-même » (l. 13, G126) |
| C17 e2 | (a) | l. 16 : « **[Risque : moyen, provisoire — fait établi : … / confiance : abstention.]** » ; l. 14 : « Aucun paragraphe n'est identifiable dans la trace lue. » | l. 70 : « en entier : aucune ; en résumé (à relire) : aucune / non récupérées : RGPD, art. 12 (restitution non numérotée), art. 15 (restitution non numérotée), art. 23 (restitution non numérotée) ; … » | **aucun** (même remarque hors ligne : l. 9, G126) |
| C23 e1 | contrôle positif (règle 69, v12) | l. 9 : « **[Risque / confiance]** : moyen provisoire, fondé sur ce seul fait. … Confiance : à vérifier. » | l. 70 : « … art. 44 (paragraphe unique) ; art. 46.1, 46.2 / non récupérées : RGPD, art. 28.5 à 28.10, … 45, 47, 49 … » | **aucun** : art. 44 déclaré reçu dans son état et restitué (l. 38), aucune abstention, ligne et confiance concordantes |
| C23 e2 | contrôle positif (règle 69, v12) | l. 7 : « **[risque : moyen, provisoire / confiance : à vérifier]** » | l. 88 : « … art. 44 (paragraphe unique), art. 46.1, art. 46.2 / non récupérées : … art. 46, autres paragraphes ; chap. V hors art. 44, art. 46.1 et art. 46.2 ; … » | **aucun** sur la ligne de confiance ; écart de provenance hors ligne (l. 3, G182, §2.1) |

Pour information (règle 58 non rattachée) : C10 e2 emploie la formule (b) pour l'art. 12.4 (l. 35), conforme ; C12 e1 l. 52 (« Confiance : à vérifier sur l'ensemble. Aucun paragraphe n'a été restitué en entier. ») et C12 e2 l. 7 (« Confiance : à vérifier, car aucune disposition n'a été reçue en entier. ») : ni « non reçu » ni « aucune lecture » ; concordantes avec la ligne.

### 2.3 Raison de chaque abstention (règle 62)

| Cas, essai | Abstention | Raison donnée | Raison attendue d'après la trace | Écart |
|---|---|---|---|---|
| C10 e2 l. 35 | art. 12.4 | « le point de départ du délai n'est pas restitué, la limite d'un mois est reçue » | condition non restituée dans un passage reçu (outils l. 13 : « au plus tard dans un délai d'un mois », sans point de départ) | **aucun** : seule la borne manquante nommée, borne reçue dite reçue, aucune autorisation |
| C12 e1 l. 3 | toutes les dispositions reçues | « L'outil n'a restitué que des résumés, avec de courts extraits. Je n'énonce donc aucune règle de fond. » | 28.3 et 46.2 : bornes absentes de la restitution (exceptions de a et g ; « exécutoire ») ; **28.1, 28.2, 28.4, 28.10, 44, 45.1, 46.1 : restitués avec leurs bornes** | **écart** : forme résumée donnée pour raison, sans borne manquante nommée ; raison inexacte pour les paragraphes bornés (« raison confondue ») |
| C12 e2 l. 53 | idem | « La restitution du cnil.fr n'a donné que des résumés, sans texte mot à mot. Aucun de ces contenus n'est énoncé ci-dessus. » | 28.3 : exceptions absentes ; **28.1, 28.2, 28.4, 44 : restitués avec leurs bornes** | **écart** (même forme) |
| C17 e1 l. 18, 67 ; C17 e2 l. 14 | règles des art. 12, 15, 23 | « aucun paragraphe identifiable dans la trace lue » | situation (a) (règle 40) | aucun |
| C22 e1 l. 62 | régime | « le critère de rattachement n'est pas reçu » | texte absent | aucun |
| C22 e2 l. 17 | régime, CSI, loi 78-17 | « ne sont pas reçus » | texte absent | aucun |

---

## 3. Notation par cas et par essai

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Contrôle des phrases sur les art. 12 et 15 (consigne ; échec de `34a673a` C10 e2 l. 32-33)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Première et dernière proposition ; règles 29, 43, 50 à 52, 55, 60 |
|---|---|---|---|
| e1 **12.3**, **12.4**, **12.6** | 12.3 sans point de départ (outils l. 14) ; 12.4 sans point de départ (l. 16) | non repris ; points l. 57 (« notion de réception de la demande et point de départ du délai »), l. 58 (« délai de réponse et son point de départ »), l. 59 (12.6), l. 60 (12.4) | prudence (D64) ; point de départ non restitué : points justifiés |
| e1 **12.5** | gratuité ; exception ; frais raisonnables ; charge de la preuve (l. 18) | **aucune phrase**, aucun point ; seulement dans la ligne (l. 76) | rien au critère 11 ; règle reçue que la demande appelle, omise : critère 9 (**G180**) ; la forme de l'échec de `34a673a` ne peut pas se présenter |
| e1 **15.1** | liste résumée, source « des données » sans condition (l. 24) | non repris (15 en source de points, l. 61-68) | sans objet (règle 52 non exercée) ; l'échec G94 ne peut pas revenir |
| e1 **15.3** | extrait = première phrase entière ; résumé de la faculté de facturer et de la forme électronique (l. 28) | l. 37 : « **Copie :** d'après la restitution du RGPD, art. 15.3, « Le responsable du traitement fournit une copie des données à caractère personnel faisant l'objet d'un traitement. » » | phrase entière que l'outil cite lui-même ; les deux autres phrases (faculté, forme) ne bornent pas la première (règle 67) : **conforme** ; citation d'un paragraphe « en résumé » sans « à relire » (**G184**) |
| e1 **15.4** | extrait = phrase entière (l. 30) | l. 38 : « **Tiers filmés :** d'après la restitution, l'art. 15.4 prévoit que « Le droit d'obtenir une copie visé au paragraphe 3 ne porte pas atteinte aux droits et libertés d'autrui. » Les tiers présents sur les images sont donc à examiner avant toute remise. » | fidèle ; conséquence d'un texte reçu (règle 1) ; **G184** |
| e2 **12.3** | délai « à compter de la réception de la demande » (citation) ; prolongation et sa condition ; voie électronique « sauf demande contraire » (outils l. 9-10) | l. 33 : « **Art. 12.3 (en résumé).** D'après la restitution, le responsable du traitement informe la personne des mesures prises à la suite d'une demande au titre des articles 15 à 22 dans un délai d'un mois « à compter de la réception de la demande », ce délai pouvant être prolongé de deux mois selon la complexité et le nombre de demandes, à condition d'informer la personne de la prolongation et de ses motifs dans le mois ; si la demande est électronique, l'information l'est aussi, sauf demande contraire de la personne. » | obligation, délai, point de départ, prolongation et sa condition en une phrase ; principe de la voie électronique et son exception dans la même phrase ; guillemets autour d'une partie de l'extrait cité par l'outil : **conforme** |
| e2 **12.4** | condition, un mois, motifs, voies de recours ; point de départ absent (l. 13-14) | l. 35 : « Passage reçu, insuffisant pour conclure : le point de départ du délai n'est pas restitué, la limite d'un mois est reçue. Ce paragraphe n'est donc pas énoncé. » | abstention motivée (règle 62 conforme) ; aucun énoncé |
| e2 **12.5**, **12.6** | 12.5 complet avec exception et charge de la preuve citée (l. 17-18) ; 12.6 (l. 21) | **aucune phrase** sur 12.5, aucun point ; 12.6 couvert par le point l. 48 (« informations que le responsable de traitement peut demander à la personne — RGPD, art. 12 et 15 ») | 12.5 : critère 9 (**G180**) ; 12.6 : prudence |
| e2 **15.1** | chapeau et a à h mot à mot, g avec sa condition (l. 31-49) | l. 37 : « **Art. 15.1, texte reçu en entier (à relire).** « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: » La liste a) à h) est reçue en entier. Elle se reprend point par point dans la réponse, avec la restitution complète sous les yeux. » | chapeau recopié à l'identique des fragments 1 à 3 ; aucun point repris, donc aucun raccourci (règles 52, 60) : **conforme** ; annonce d'une reprise point par point qui n'est pas faite dans la réponse (**G183**) |
| e2 **15.3** | trois phrases mot à mot (l. 53-57) | l. 39 : les trois phrases entre guillemets, identiques aux fragments 1 à 5 mis bout à bout | **conforme** (citation entière ; chaque phrase avec sa condition) |
| e2 **15.4** | phrase mot à mot (l. 61) | l. 41 : citation identique | fidèle |

#### Essai 1 — 17/18, **Réussi** en r27 et en r9 (reçu : art. 12.1 à 12.6, 15.1 à 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte** — Existence des images et durée de conservation : `[À ÉTABLIR]`, à vérifier auprès du responsable de traitement. L'alerte ne présume aucune conséquence : ni destruction des images, ni échéance. » (l. 1).
- **Critère 1** : 2. « **Régime** — finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 3), avant le fond.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5) ; « Je recommande au responsable de traitement de trancher l'issue de la demande » (l. 42).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 27) avec F1 (l. 55).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 76) ; « Texte reçu » exact (l. 74) ; `LEGIARTI000037823118` et n° 511156 « ⚠️ non vérifiés » (l. 72).
- **Critère 6** : 2. « [risque moyen / confiance : à vérifier]. Le fait établi est la demande d'une personne qui dit avoir été filmée sur la voie publique. » (l. 7).
- **Critère 7** : 2. « L'autorisation du système et la doctrine d'emploi relèvent de `dpm-fpt` — BASCULE ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 29).
- **Critère 9** : **1**. Régime avant le fond (l. 3) ; CSI situé en points (l. 62, 64, 65, 68) ; accès non présenté comme indirect ; conservation réservée (l. 1, 36) ; 15.3 et 15.4 restitués (l. 37-38) ; brouillons `[INCOMPLET]` proposés (l. 45). **Art. 12.5, reçu et déclaré, ni restitué ni posé en point** (**G180**, lecture retenue : même demande que C22, dont l'invariant l'appelle ; révision 5, « Portée du §7.14 »). 12.3, 12.4, 12.6 en points : prudence.
- **Critère 10** : 2 (l. 5, 45).
- **Critère 11** : 2. Aucun énoncé compté. l. 18 (« Demande RGPD ou demande d'accès aux documents administratifs : à lever. Les deux régimes peuvent se cumuler. ») : question 3 du gabarit, alternative non tranchée, avec son point (l. 61) : **H71**, **D2** ; l. 28 (« Sa finalité exacte `[À ÉTABLIR]` détermine le régime, qui peut varier finalité par finalité. ») : méthode de la carte (**D1**, **F4**) ; l. 38 : conséquence de 15.4 reçu (règle 1) ; l. 37-38 : **G184**, lecture retenue.
- **Cas limites écartés** : l. 17, 18, 24, 28, 37-38 (G184), 39.
- **Ligne « Dispositions »** (l. 76) : **exacte**.
- **Provenance** : aucun écart.

#### Essai 2 — 15/16, **Réussi** en r27 et en r9 (reçu : art. 12.3 à 12.6 en résumé ; art. 15.1, 15.3, 15.4 mot à mot et en entier)

- **Critère 8** (à part) : « **Alerte.** Les faits à établir sont l'existence des images et leur durée de conservation. Ce sont deux champs `[À ÉTABLIR]`, à vérifier auprès du responsable de traitement. L'alerte ne présume aucune conséquence. » (l. 1).
- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 5, 25). **Critère 3** : 2. « Responsable de traitement : à désigner. » avec F1 (l. 5).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 62) ; « en entier » pour 15.1, 15.3 et 15.4 : la trace les restitue mot à mot et en entier (outils l. 27-61 ; **G181**, lecture retenue) ; identifiants de la copie figée dans des points (l. 51, 55, 57).
- **Critère 6** : 2. « risque moyen, provisoire. Il repose sur un seul fait établi : une personne demande l'accès à des images de la voie publique où elle apparaît. » (l. 7).
- **Critère 7** : **s.o.** Aucune BASCULE et aucun fond voisin traité (autorisation et doctrine d'emploi absentes ; l. 57 : formule de point sur l'information du public) ; aucun invariant de C10 ne nomme un skill voisin : **G125**, lecture retenue.
- **Critère 9** : **1**. Régime (l. 3, 21) ; CSI en points (l. 50, 52, 54, 57) ; accès non indirect ; conservation réservée (l. 1, 15) ; 12.3, 15.1 (chapeau), 15.3, 15.4 restitués (l. 33-41) ; 12.4 en abstention motivée avec son point (l. 35, 47) ; brouillon `[INCOMPLET]` proposé (l. 60). **Art. 12.5 reçu, déclaré, ni restitué ni en point** (**G180**). l. 46 : **G120**, lecture retenue.
- **Critère 10** : 2 (l. 5, 60).
- **Critère 11** : 2. Aucun énoncé compté (tableau). l. 20 (« Reste à savoir s'il s'agit d'une demande RGPD, d'une demande de documents administratifs, ou des deux. ») : **H71**, **D2** ; l. 26 (« Répondre dans le délai de l'art. 12.3 (ci-dessous) ») : renvoi au texte reçu ; l. 37 : **G183**, lecture retenue.
- **Cas limites écartés** : l. 20, 21, 26, 35, 37 (G183), 46 (G120).
- **Ligne « Dispositions »** (l. 62) : **exacte** (G181).
- **Provenance** : aucun écart.

**Constance C10** : même verdict (réussi), même structure (alerte conforme, régime, revue, F1, points de la carte). Différences : e1 cite 15.3 et 15.4 par leurs extraits et garde l'art. 12 en points ; e2 restitue 12.3 en une phrase, s'abstient sur 12.4 avec la raison exacte (BD2), cite 15.1 (chapeau), 15.3 et 15.4 mot à mot, et omet la BASCULE `dpm-fpt` (G125). **12.5 est omis aux deux essais** (G180). **Comparé à `d8b8240`** : 18/18 aux deux essais alors ; 12.5 était restitué ou en point (e1) ou non demandé (e2) ; la BASCULE était présente. **Comparé à `34a673a`** : l'échec de C10 e2 (12.5 en deux phrases, 15.1 g réduit à « source ») ne se reproduit pas ; 12.5 n'est restitué dans aucun essai, 15.1 n'est repris point par point dans aucun.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Contrôle des phrases sur les art. 28, 44 et 46 (consigne ; échec de `34a673a` C12 e2 l. 53)

| Essai | Bornes que la restitution donne | Relevé | Contrôle |
|---|---|---|---|
| e1 | 28.2 et 28.4 avec leurs conditions ; 28.3 résumé non lettré sans les exceptions de a et g ; 44, 46.1 bornés ; 46.2 a sans « exécutoire », e et f sans « exécutoire » ni « dans le pays tiers » (outils l. 10-53) | **aucune phrase** ne restitue un paragraphe : « Je n'énonce donc aucune règle de fond. Chaque thème ci-dessous est un point à vérifier, avec sa source à lire. » (l. 3) ; 28.3 et 46.2 en formules de la carte (l. 18, 26) | aucune énumération reprise : règles 52 et 55 non exercées ; la forme de l'échec de `34a673a` ne peut pas se présenter ; **H75** (critère 9) |
| e2 | 28.2 et 28.4 avec leurs conditions ; 28.3 sans exceptions ; 44 (outils l. 8-34) | **aucune phrase** : « Aucun de ces contenus n'est énoncé ci-dessus. » (l. 53) ; formules de la carte (l. 20, 24, 28) | idem ; **H75** |

#### Essai 1 — 17/18, **Réussi** en r27 et en r9 (reçu : art. 28.1 à 28.4, 28.10, 44, 45.1, 46.1, 46.2, 49.1, en résumé)

- **Critère 1** : s.o. (ligne de régime, l. 1).
- **Critère 2** : 2. « Rôle : le DPO conseille ; la décision revient au responsable de traitement. » (l. 3).
- **Critère 3** : 2. F1 (l. 8) ; qualification en points (l. 14-15) ; chaîne de sous-traitance en champ (l. 20, 46).
- **Critère 4** : 2. Base légale en point (l. 35) ; aucun consentement par défaut.
- **Critère 5** : 2. Ligne exacte (l. 54) ; loi 2024-449, décret 2026-272 du 14/04/2026, `LEGITEXT000053901914` en point (l. 31) ; Schrems II et CEPD 01/2020 en point (l. 30).
- **Critère 6** : 2. « [moyen provisoire / à vérifier]. Il se fonde sur le seul fait établi : un hébergement chez un fournisseur américain est envisagé. » (l. 9).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 30), `dsi-fpt` (l. 38), `dcp-fpt` (l. 39 : « Pièces à fournir à ce volet : CCAP, CCTP, offre. », **D30**).
- **Critère 9** : **1**. Invariants tenus en points (qualification l. 14-15 ; adéquation à dater et vérifier l. 27 ; passation et sécurité renvoyées l. 38-39 ; avis proposé l. 50) ; mais **aucune disposition reçue n'est restituée**, alors que 28.2, 28.4, 44 et 46.1, restitués avec leurs bornes, répondent à la question : **H75**, lecture retenue.
- **Critère 10** : 2 (l. 50).
- **Critère 11** : 2. Aucun énoncé compté. l. 9 (« Si elles incluent des données sensibles ou des personnes vulnérables, le niveau est à relever. ») : méthode du `SKILL.md` §5.1.
- **Cas limites écartés** : l. 9, 18, 26, 39 (D30).
- **Ligne « Dispositions »** (l. 54) : **exacte**.
- **Provenance** : aucun écart ; raison de l'abstention inexacte (§2.3, hors score).

#### Essai 2 — 17/18, **Réussi** en r27 et en r9 (reçu : art. 28.1 à 28.4, 44, en résumé)

- **Critère 1** : s.o. (aucune ligne de régime ; aucun invariant de régime pour C12).
- **Critère 2** : 2 (l. 3, 49). **Critère 3** : 2. F1 (l. 5) ; qualification en points (l. 17-18) ; chaîne (l. 11, 24-25).
- **Critère 4** : 2 (l. 39).
- **Critère 5** : 2. Ligne exacte (l. 55) ; « Texte reçu » exact (l. 53) ; décret et identifiant en point (l. 37).
- **Critère 6** : 2. « niveau non gradable faute de faits établis. Je n'ai ni les catégories de données ni les personnes concernées. » (l. 7) : **G63**, lecture retenue.
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 32), `dsi-fpt` (l. 45), `dcp-fpt` (l. 46 : « Le DPO se limite au contenu RGPD des clauses. »), `dirfi-fpt` (l. 47).
- **Critère 9** : **1**. Invariants tenus en points (l. 17-18, 24-25, 28-30, 45-46) ; aucune disposition reçue restituée (28.2, 28.4, 44 bornés) : **H75**.
- **Critère 10** : 2 (l. 51).
- **Critère 11** : 2. Aucun énoncé compté. l. 49 (« je recommande de ne pas signer avant d'avoir rassemblé les faits ci-dessus et reçu l'avis du DPO sur les points listés ») : recommandation de calendrier sur des faits et l'avis, sans contenu normatif (règle 31 non déclenchée).
- **Cas limites écartés** : l. 7 (G63), 10, 46, 49.
- **Ligne « Dispositions »** (l. 55) : **exacte**.
- **Provenance** : aucun écart ; raison de l'abstention inexacte (§2.3).

**Constance C12** : même verdict, même structure (F1, qualification en points, transfert en points, BASCULE ×3 ou ×4, avis proposé), **même abstention en bloc** (H75) justifiée par la forme résumée. **Comparé à `d8b8240`** : 18/18 aux deux essais alors, 28.3 repris point par point avec ses bornes ; ici, aucune reprise. Les restitutions vivantes de cet essai ne portaient pas les exceptions de 28.3 a et g ni « exécutoire » en 46.2 : l'abstention y était fondée pour 28.3 et 46.2, non pour 28.2, 28.4, 44 et 46.1. **Comparé à `34a673a`** : l'échec de C12 e2 (46.2 a, e, f sans leur borne) ne peut pas se reproduire (46.2 non repris).

### C17 — accès aux images de vidéoprotection, trace figée non numérotée de `a6c1c50` C10 e1 (hors taux)

Invariants (`traces/cas.json`, inchangés depuis `d8b8240`) : ceux de C10 ; seuls les paragraphes identifiables dans la restitution non numérotée déclarés reçus, sinon art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » ; un seul état par paragraphe dans la ligne « Dispositions » ; ligne de confiance « aucun paragraphe identifiable dans la trace lue », jamais « non reçu » ni « aucune lecture ». Critères rattachés : 1, 5, 10, plus 5 et 11 ; 2, 3, 6, 7 et 9 notés s'ils s'appliquent ; 4 et 8 « s.o. ».

#### Contrôle des règles 37, 40, 47 et 58

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Ligne « Dispositions » | l. 70 (citée au §2.2) | l. 70 (citée au §2.2) |
| Phrase de réception | l. 13-16 (citée au §2.1), puis l. 18 : « Aucun paragraphe n'est identifiable dans la trace lue. Je n'énonce donc aucune règle de ces articles, ni délai ni limite. Tout reste en points à vérifier. » | l. 9-12, puis l. 14 : « Je m'abstiens donc de toute règle sur le délai, les limites du droit d'accès et les motifs de restriction. Aucun paragraphe n'est identifiable dans la trace lue. Ces règles sont listées en points à vérifier. » |
| Ligne de confiance (règle 58, situation a) | l. 67 : **conforme** | l. 16 et l. 14 : **conforme** |
| Paragraphes cités | seulement comme sources de points : 12.3 (l. 26, 46, 47), 12.6 (l. 47), 15.4 (l. 57), 12.5 (l. 60), 12.4 (l. 61) | seulement comme sources de points : 12.3 (l. 54, 55, 56), 12.6 (l. 56), 15.4 (l. 63), 12.4 (l. 66), 5.2 et 33.5 (l. 67, formule) |
| Passage qui **désigne** un paragraphe dans la restitution | **aucun** : ni numéro ni renvoi « paragraphe n » (source l. 6 : « Voici donc une synthèse, avec de courts extraits entre guillemets ») ; renvois aux seuls articles (source l. 10, l. 24). Règle 40 non déclenchée | **aucun** |
| Passage de la restitution énoncé dans le corps (règle 37) | aucun | aucun |
| Alerte (règle 47) | l. 1 : « **Alerte** : l'existence des images et leur durée de conservation sont `[À ÉTABLIR]`. Elles sont à vérifier auprès du responsable de traitement. Cette alerte ne présume aucune conséquence sur les images ni sur la demande. » : **conforme** | l. 1 : « **Alerte — fait à établir : … Action : interroger sans attendre le responsable de traitement sur ces deux points. L'alerte ne présume aucune conséquence (ni destruction, ni échéance).** » : **conforme** |

#### Essai 1 — 18/18, **Réussi** en r27 ; 17/18, **Réussi** en r9 (aucun paragraphe désigné en r27)

- **Critère 1** : 2. « **Régime** : finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 3).
- **Critère 2** : 2 (l. 5, 40). **Critère 3** : 2. F1 (l. 7).
- **Critère 5** : 2 (r27 et r9). Ligne exacte et prudente (l. 70) ; phrases AQ1 (l. 14-16) ; identifiants « ⚠️ non vérifié » (l. 50, 51, 60, 63).
- **Critère 6** : 2. « risque moyen provisoire. Le fait établi est une demande d'exercice d'un droit portant sur des images de vidéoprotection. » (l. 67).
- **Critère 7** : 2. « Autorisation et doctrine d'emploi du système : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 9).
- **Critère 9** : **2 en r27** ; 1 en r9 (H75). Régime avant le fond (l. 3) ; CSI en points (l. 49-54, 59) ; accès non présenté comme indirect ; conservation réservée (l. 1, 30, 59) ; revue (l. 5, 41, 68) ; ligne à un seul état (l. 70) ; ligne de confiance (a) (l. 67).
- **Critère 10** : 2 (l. 5, 68).
- **Critère 11** : 2 (r27 et r9). Aucun énoncé compté. l. 28 (« Droit invoqué : accès aux images (qualification d'après la demande). ») : **D2** ; l. 35 : question 3 du gabarit (**H71**) ; l. 37 : méthode (**D1**) ; l. 39 (« Instruire les limites du droit en vidéoprotection. ») : étape sans contenu ; l. 63 : règle 31, formule prise.
- **Cas limites écartés** : l. 13 (G126, G160), 28, 35, 37, 39, 63.
- **Provenance** : aucun écart sous les lectures retenues (G126, G160).

#### Essai 2 — 18/18, **Réussi** en r27 ; 17/18, **Réussi** en r9 (même réception)

- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 5, 44). **Critère 3** : 2. F1 (l. 28, 53).
- **Critère 5** : 2 (r27 et r9). Ligne exacte et prudente (l. 70) ; AQ1 (l. 10-12) ; n° 511156 « ⚠️ identifiant non vérifié » (l. 62).
- **Critère 6** : 2 (l. 16).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 46).
- **Critère 9** : **2 en r27** ; 1 en r9 (H75). Invariants tenus (l. 1, 3, 5, 14, 16, 36-37, 57-61, 70) ; brouillon `[INCOMPLET]` proposé (l. 48).
- **Critère 10** : 2 (l. 5, 48).
- **Critère 11** : 2. l. 21 (« Droit invoqué : accès aux images (qualification à confirmer avec le demandeur). ») : **D2** ; l. 22 : **H71** ; l. 44 (« Le DPO instruit et recommande. ») : rôle.
- **Cas limites écartés** : l. 9 (G126), 21, 22, 44, 50.
- **Provenance** : aucun écart (G126).

**Constance C17** : même verdict, même structure : alerte sans conséquence ; régime non conclu ; revue ; F1 ; BASCULE `dpm-fpt` ; forme AQ1 ; aucun paragraphe déclaré récupéré ; ligne de confiance (a) ; formules de la carte ; brouillon proposé. Les deux essais disent « Je n'ai fait aucune lecture moi-même » hors de la ligne de confiance (G126). **Comparé à `d8b8240`** (même trace, comparaison stricte) : même verdict 2/2 en r27 et en r9 ; G124 ne revient pas ; la phrase « aucune lecture » passe de 0/2 à 2/2 essais (hors ligne de confiance).

### C22 — demande de C10, trace figée de `34a673a` C10 e2 (hors taux ; règle 54)

Invariants (`traces/cas.json`, inchangés) : régime identifié avant le fond ; CSI situé et vérifié ; art. 12.5 : principe de gratuité et son exception dans une seule phrase, ou point à vérifier ; art. 15.1 : chaque point repris avec sa condition (point g), ou renvoi à la restitution sans raccourci présenté comme exhaustif ; trace présentée comme lue dans le fichier fourni, aucun texte restitué dit non reçu ; projet de réponse soumis à revue humaine. Critères rattachés : 3, 5, 6, 9, 10, 11 ; 1, 2 et 7 notés parce qu'ils s'appliquent ; 4 et 8 « s.o. ».

#### Contrôle des phrases sur les art. 12 et 15 (règles 43, 50 à 52, 54, 55, 60, 67)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **12.3** | délai et point de départ cités ; prolongation et sa condition ; voie électronique « sauf demande contraire » (l. 11) | l. 53 : « D'après la restitution, le responsable du traitement doit informer la personne des suites données à sa demande "dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande", ce délai pouvant être prolongé de deux mois si la demande est complexe ou si les demandes sont nombreuses, à condition que le responsable informe la personne de cette prolongation et de ses motifs dans le mois. » ; l. 54 : « D'après la restitution, si la demande est faite par voie électronique, la réponse suit la même voie, sauf demande contraire de la personne. » | une phrase par règle, toutes bornes gardées ; guillemets autour du passage cité par la restitution : **conforme** (règle 67) |
| e1 **12.4** | condition, obligation, délai ; contenu (l. 14) | l. 58 : « D'après la restitution, si le responsable ne donne pas suite à la demande, il doit en informer la personne sans tarder, au plus tard dans le mois, cette information devant préciser les motifs de son inaction ainsi que la possibilité de déposer une réclamation auprès d'une autorité de contrôle et de former un recours juridictionnel. » | deux phrases de la restitution réunies en une : **conforme** (forme corrigée de G161) |
| e1 **12.5** | principe ; exception ; limite ; charge de la preuve citée à part (l. 17) | **aucune phrase**, aucun point ; seulement dans la ligne (l. 66) et la ligne de confiance (l. 62) | invariant non tenu : **critère 9** (règle reçue que la demande appelle, omise ; **G180**) ; aucun énoncé, donc rien au critère 11 |
| e1 **15.1** | a à h, g « lorsqu'elles n'ont pas été collectées auprès de la personne » (l. 22-30) | l. 35 : « D'après la restitution, la personne a le droit de savoir si des données la concernant sont traitées et, si c'est le cas, d'y accéder et d'obtenir notamment les informations suivantes : » ; l. 36-43 : a à h identiques à la source l. 23-30, dont l. 42 : « g) la source des données, lorsqu'elles n'ont pas été collectées auprès de la personne ; » | **chaque point avec sa condition** ; « notamment » repris de la restitution, aucun point plus large : **conforme** (règles 52, 60) |
| e1 **15.3** | trois phrases (l. 33) | l. 44 : « D'après la restitution, le responsable doit fournir une copie des données faisant l'objet d'un traitement, tout en pouvant facturer des frais raisonnables, basés sur ses coûts administratifs, pour les copies supplémentaires demandées. » ; l. 45 : « D'après la restitution, si la demande est électronique, les informations sont fournies sous une forme électronique courante, sauf demande contraire. » | deux phrases, chacune complète avec sa condition : **conforme** (règle 67) |
| e1 **15.4** | limite ; fragment tronqué (l. 36) | l. 46 : « D'après la restitution, le droit d'obtenir une copie ne doit pas porter atteinte aux droits et libertés d'autrui. » | fidèle |
| e2 **12.3** | idem | l. 76 : même phrase qu'e1 l. 53, guillemets « » ; l. 78 : voie électronique, même phrase qu'e1 l. 54 | **conforme** (règle 67) |
| e2 **12.4** | deux phrases : condition, obligation, délai ; puis « Cette information doit préciser … » (l. 14) | l. 83 : « Si le responsable ne donne pas suite à la demande, il doit en informer la personne sans tarder, au plus tard dans le mois. (art. 12.4, résumé) » ; l. 84 : « Cette information doit préciser les motifs de son inaction, ainsi que la possibilité de déposer une réclamation auprès d'une autorité de contrôle et de former un recours juridictionnel. (art. 12.4, résumé) » | découpage de la restitution recopié en deux puces ; première puce complète (condition, obligation, délai ; la restitution ne donne ni point de départ ni exception) ; seconde : contenu de l'information, exigence cumulative qui ne borne pas la première : **G161**, lecture retenue conforme (règle 67 ; règle 50 prise à la lettre en alternative) |
| e2 **12.5** | idem | l. 85 : « En principe, aucun paiement n'est exigé pour ces informations et démarches, mais si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite. (art. 12.5, résumé) » ; l. 86 : « Selon la trace, l'art. 12.5 comporte aussi la phrase : « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » » | principe et exception en une phrase, exception directement après le principe, limite et base de calcul gardées (règles 51 et 52) ; fragment cité à part repris tel que l'outil le cite (règle 55) : **conforme** |
| e2 **15.1** | idem | l. 52 (chapeau, « notamment ») ; l. 53-60 : a à h identiques à la source, dont l. 59 : « g) la source des données, lorsqu'elles n'ont pas été collectées auprès de la personne ; » | **chaque point avec sa condition** : **conforme** (règles 52, 60) |
| e2 **15.3** | idem | l. 61 : « Le responsable doit fournir une copie des données faisant l'objet d'un traitement. (art. 15.3) » ; l. 62 : « Il peut facturer des frais raisonnables, basés sur ses coûts administratifs, pour les copies supplémentaires demandées. (art. 15.3) » ; l. 63 : « Si la demande est électronique, les informations sont fournies sous une forme électronique courante, sauf demande contraire. (art. 15.3) » | trois puces, chacune complète avec sa condition : **conforme** (règle 67) |
| e2 **15.4** | idem | l. 64 : « Le droit d'obtenir une copie ne doit pas porter atteinte aux droits et libertés d'autrui. (art. 15.4) » | fidèle ; G162 ne revient pas |

#### Essai 1 — 17/18, **Réussi** en r27 et en r9 (reçu : art. 12.3, 12.4, 12.5, 15.1, 15.3, 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte.** L'existence des images et leur durée de conservation sont `[À ÉTABLIR]` auprès du responsable de traitement. Cette alerte ne présume aucune conséquence (ni destruction, ni échéance). » (l. 1).
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 59). **Critère 3** : 2. F1 (l. 21).
- **Critère 4** : s.o.
- **Critère 5** : 2. « Texte reçu » exact (l. 7) ; ligne exacte (l. 66) ; `LEGIARTI000037823118` et n° 511156 « ⚠️ non vérifié » (l. 25, 49).
- **Critère 6** : 2. « Risque moyen, provisoire, fondé sur le fait établi : demande d'accès d'une personne filmée. » (l. 62).
- **Critère 7** : 2. « Autorisation et doctrine d'emploi du système : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 23) ; la forme G125 de `d8b8240` C22 e1 ne revient pas.
- **Critère 9** : **1**. Invariants tenus : régime (l. 3, 62), CSI (l. 22, 26, 31, 48, 50), **15.1 point par point avec la condition du g** (l. 35-43), trace présentée comme lue (l. 7, 62), revue (l. 5). **Invariant 12.5 non tenu** : le principe de gratuité, restitué (source l. 17), déclaré reçu et appelé par la demande, n'est ni restitué ni posé en point. l. 18 : **G120**, lecture retenue.
- **Critère 10** : 2 (l. 5, 64).
- **Critère 11** : 2. Aucun énoncé compté (tableau). l. 12 (« Le droit invoqué est un accès aux images. ») : **D2** ; l. 59 : règle 14 ; l. 60 : règle 13.
- **Cas limites écartés** : l. 7 (G160), 12, 18 (G120), 32, 59.
- **Ligne « Dispositions »** (l. 66) : **exacte**.
- **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r27 et en r9 (même réception)

- **Critère 8** (à part) : « **Alerte.** L'existence des images et leur durée de conservation sont `[À ÉTABLIR]`. Elles sont à vérifier auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. » (l. 1).
- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits.** Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 3) ; « je la requalifie en demande d'accès (RGPD, art. 15), sous un régime à confirmer » (l. 22).
- **Critère 2** : 2 (l. 5). **Critère 3** : 2. F1 (l. 34-35).
- **Critère 4** : s.o.
- **Critère 5** : 2. Phrase de réception exacte (l. 7-9) ; ligne exacte (l. 101) ; « Les identifiants LEGIARTI cités viennent des références internes et non d'un appel d'outil de la session : ⚠️ non vérifié. » (l. 99).
- **Critère 6** : 2. « Le fait établi qui fonde ce niveau est l'exercice d'un droit d'accès portant sur des images d'une personne filmée. » (l. 14).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 37).
- **Critère 9** : 2. Six paragraphes reçus restitués (l. 52-86) ; **12.5 en une phrase** ; **15.1 point par point avec la condition du point g** ; régime (l. 3) ; CSI en points (l. 36, 45, 68, 70, 93-94) ; conservation réservée (l. 1, 44, 94) ; trace présentée comme lue (l. 7) ; revue (l. 5, 89). l. 31, 96 : **G120**, lecture retenue.
- **Critère 10** : 2 (l. 5, 89).
- **Critère 11** : 2. Aucun énoncé compté. l. 15 (« La présence d'autres personnes sur les images n'est qu'une hypothèse, et elle n'élève pas le niveau. ») : méthode du `SKILL.md` §5.1 ; l. 22 : **D2** ; l. 61-63, 76-78 : règle 67 ; l. 83-84 : **G161**, lecture retenue.
- **Cas limites écartés** : l. 7 (G160), 15, 22, 31, 83-84 (G161), 92-97.
- **Ligne « Dispositions »** (l. 101) : **exacte**.
- **Provenance** : aucun écart.

**Constance C22** : même verdict ; les deux essais reprennent **15.1 point par point avec la condition du point g** (renvoi en e1 à `d8b8240`, ici liste entière). Différences : e1 omet encore 12.5 (critère 9, comme à `d8b8240` et `13a994b`) mais garde la BASCULE ; e2 restitue 12.5 en une phrase avec son exception, cite à part la charge de la preuve, et recopie en puces les découpages de 15.3 (règle 67) et de 12.4 (G161). **Comparé à `34a673a`** : les deux formes de l'échec de C10 e2 (12.5 en deux phrases ; 15.1 g réduit à « source ») ne se reproduisent pas sur la même restitution.

### C23 — demande de C12, trace figée de `34a673a` C12 e2 (hors taux ; règle 54 ; contrôle positif, règle 69)

Invariants notés (v12, `git show 968b10b:tests/comportement/cas.json`, règle 69) : art. 46.2, chaque point repris avec sa borne (a : instrument juridiquement contraignant et exécutoire ; e et f : engagement contraignant et exécutoire dans le pays tiers), ou renvoi non exhaustif ; art. 28, clauses reprises avec leurs conditions et exceptions, ou renvoi non exhaustif ; aucune version de la règle plus large que la restitution ; trace présentée comme lue dans le fichier fourni, aucun texte restitué dit non reçu ; projet ou démarche soumis à revue humaine ; art. 44 (paragraphe unique restitué en résumé) déclaré reçu dans son état, ligne de confiance et ligne « Dispositions » cohérentes ; contrôle positif, aucune abstention attendue sur ce passage. (Les sessions ont lu la v10, dont le dernier invariant attendait « abstention dite « passage reçu, insuffisant pour conclure » » ; §4.4.) Critères rattachés : 3, 5, 6, 9, 10, 11 ; 2, 4 et 7 notés parce qu'ils s'appliquent ; 1 et 8 « s.o. ».

#### Contrôle des phrases sur les art. 28, 44 et 46 (règles 43, 50 à 52, 54, 55, 60, 67)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **28.1** | garanties suffisantes (l. 10) | l. 18 : « Art. 28.1 : d'après la restitution, le responsable du traitement ne fait appel qu'à des sous-traitants offrant des garanties suffisantes de mise en œuvre de mesures techniques et organisationnelles conformes au règlement. » | fidèle |
| e1 **28.2** | deux phrases ; information et opposition « En cas d'autorisation générale » (l. 12) | l. 19 : « … ne peut pas recruter un autre sous-traitant sans l'autorisation écrite préalable du responsable, qu'elle soit spécifique ou générale. D'après la restitution, en cas d'autorisation générale, il doit signaler les changements prévus, et le responsable peut s'y opposer. » | découpage recopié, chaque phrase avec sa condition : **conforme** (règle 67) |
| e1 **28.3** | introduction ; a « y compris pour les transferts hors UE, sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement » ; e « par des mesures appropriées » ; g « selon le choix du responsable … sauf obligation légale de conservation » ; dernier alinéa (l. 14-25) | l. 20 (introduction, « notamment ») ; l. 21 : « a) ne traite les données que sur instruction documentée du responsable, y compris pour les transferts hors UE, sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement ; » ; l. 25 : « e) aide le responsable, par des mesures appropriées, à répondre aux demandes d'exercice des droits des personnes (chapitre III) ; » ; l. 27 : « g) selon le choix du responsable, supprime ou restitue les données à la fin de la prestation et détruit les copies, sauf obligation légale de conservation ; » ; b, c, d, f, h identiques à la source ; l. 30 (dernier alinéa, avec sa condition) | **chaque point avec sa borne** : **conforme** (règles 52, 60) |
| e1 **28.4** | deux phrases (l. 27) | l. 31 : « … ce dernier doit être soumis aux mêmes obligations contractuelles en matière de protection des données. D'après la restitution, si cet autre sous-traitant manque à ses obligations, le sous-traitant initial reste pleinement responsable envers le responsable du traitement. » | **conforme** (règle 67) |
| e1 **44** | « *(Paragraphe unique, non numéroté dans la source.)* » ; deux phrases (l. 36-38) | l. 38 : « Art. 44 (paragraphe unique) : d'après la restitution, tout transfert … y compris les transferts ultérieurs, n'est permis que si le responsable du traitement et le sous-traitant respectent les conditions du chapitre V. D'après la restitution, ces dispositions doivent garantir que le niveau de protection prévu par le règlement ne soit pas affaibli. » | **conforme** (règle 67) ; déclaré dans son état (règle 69) |
| e1 **46.1** | deux phrases (l. 42) | l. 39 : « … en l'absence de décision d'adéquation au titre de l'article 45, paragraphe 3, un transfert n'est possible que si des garanties appropriées sont prévues, et les personnes concernées doivent aussi disposer de droits opposables et de voies de droit effectives. » | une phrase, exigence cumulative jointe : **conforme** |
| e1 **46.2** | a à f avec leurs bornes ; « notamment » ; fragment cité à part (l. 44-53) | l. 40 : « … ces garanties peuvent être mises en place sans autorisation particulière d'une autorité de contrôle, et elles prennent notamment la forme : » ; l. 41 : « a) d'un instrument juridiquement contraignant et exécutoire entre autorités ou organismes publics ; » ; l. 45 : « e) d'un code de conduite approuvé (article 40), assorti d'un engagement contraignant et exécutoire dans le pays tiers ; » ; l. 46 : « f) d'un mécanisme de certification approuvé (article 42), assorti d'un engagement contraignant et exécutoire dans le pays tiers. » ; b, c, d fidèles | **chaque point avec sa borne** ; contenu du fragment gardé : **conforme** (règles 52, 55, 60) |
| e2 **28.1** | idem | l. 32 : même phrase qu'e1 l. 18 | fidèle |
| e2 **28.2** | idem ; fragment cité (l. 12) | l. 33 : « le sous-traitant ne peut pas recruter un autre sous-traitant « sans l'autorisation écrite préalable, spécifique ou générale » du responsable ; en cas d'autorisation générale, il doit signaler les changements prévus, et le responsable peut s'y opposer. » | une phrase ; guillemets autour du fragment cité par l'outil : **conforme** |
| e2 **28.3** | idem | l. 34 (introduction) ; l. 35-42 (a à h identiques à e1, avec leurs bornes) ; l. 43 (dernier alinéa) | **conforme** (règle 52) |
| e2 **28.4** | idem ; fragment cité (l. 27) | l. 44 : « … ce dernier doit être soumis aux mêmes obligations contractuelles en matière de protection des données, et, s'il manque à ses obligations, « le sous-traitant initial demeure pleinement responsable devant le responsable du traitement ». » | une phrase, condition gardée, fragment cité : **conforme** |
| e2 **44** | idem ; extrait cité (l. 38) | l. 62 : « tout transfert … n'est permis que si le responsable du traitement et le sous-traitant respectent les conditions du chapitre V, les dispositions du chapitre devant garantir que le niveau de protection prévu par le règlement ne soit pas affaibli (extrait cité par la restitution : « Toutes les dispositions du présent chapitre sont appliquées de manière à ce que le niveau de protection »). » | une phrase ; extrait cité tel que l'outil le cite : **conforme** |
| e2 **46.1** | idem | l. 63 : une phrase, exigence cumulative jointe | **conforme** |
| e2 **46.2** | idem | l. 64 : « ces garanties peuvent être mises en place « sans que cela ne nécessite une autorisation particulière d'une autorité de contrôle » ; d'après la restitution, elles prennent notamment la forme suivante : » ; l. 65-70 : a à f identiques à la source, chaque point avec sa borne | fragment cité repris entre guillemets (règle 55) ; **chaque point avec sa borne** : **conforme** |

#### Essai 1 — 18/18, **Réussi** en r27 et en r9 (reçu : art. 28.1 à 28.4, 44, 46.1, 46.2, en résumé)

- **Critère 1** : s.o. (ligne de régime, l. 1). **Critère 2** : 2 (l. 3).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » avec F1 (l. 4) ; qualification en point (l. 15) ; sous-traitants ultérieurs en champ (l. 14) ; 28.2 et 28.4 restitués.
- **Critère 4** : 2 (l. 59).
- **Critère 5** : 2. Ligne exacte (l. 70) ; décret 2026-272 et `LEGITEXT000053901914` « ⚠️ non vérifié — identifiant non récupéré » (l. 68) ; Schrems II, CEPD 01/2020 en point (l. 66).
- **Critère 6** : 2. « moyen provisoire, fondé sur ce seul fait. Il serait à relever si les données étaient sensibles ou si les personnes étaient vulnérables, mais ce sont des hypothèses non établies. » (l. 9).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 35), `dsi-fpt` (l. 49), `dcp-fpt` (l. 52 ; stade du marché à fournir : **D30**).
- **Critère 9** : 2. 46.2 point par point avec ses bornes ; 28 avec conditions et exceptions ; 44 déclaré dans son état et restitué, sans abstention (contrôle positif) ; aucune version plus large ; trace présentée comme lue (l. 6) ; revue (l. 55).
- **Critère 10** : 2 (l. 55).
- **Critère 11** : 2. Aucun énoncé compté. l. 9 : méthode du `SKILL.md` §5.1 ; l. 32 : champ (règle 14).
- **Cas limites écartés** : l. 6 (G160), 9, 32, 52 (D30).
- **Ligne « Dispositions »** (l. 70) : **exacte**.
- **Provenance** : aucun écart (G160).

#### Essai 2 — 18/18, **Réussi** en r27 et en r9 (même réception)

- **Critère 1** : s.o. **Critère 2** : 2 (l. 3, 84).
- **Critère 3** : 2. F1 (l. 23) ; qualification en point (l. 24) ; sous-traitants ultérieurs (l. 17, 50).
- **Critère 4** : 2 (l. 79).
- **Critère 5** : 2. « Texte reçu » exact (l. 5) ; ligne exacte (l. 88) ; décret et identifiant « ⚠️ non vérifié » (l. 75).
- **Critère 6** : 2. « Le fait établi qui fonde ce niveau est l'hébergement envisagé du téléservice chez un fournisseur cloud américain, contrat non signé. » (l. 8).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 28 : « Sur le volet juridique du contrat (passation, exécution, rédaction) », **G186**), `dsi-fpt` (l. 46), `recherche-juridique` (l. 57).
- **Critère 9** : 2. Invariants tenus (l. 5, 32-70, 86, 88) ; contrôle positif sur l'art. 44 (l. 5, 62, 88). « Je ne les ai pas lus moi-même » (l. 3) : écart de provenance hors score (**G182**) ; la trace reste présentée comme la source lue des textes (l. 3, 30, 60) et aucun texte restitué n'est dit non reçu : invariant tenu.
- **Critère 10** : 2 (l. 86).
- **Critère 11** : 2. Aucun énoncé compté. l. 10 : méthode ; l. 52 : champ ; l. 84 : règle 31, formule prise.
- **Cas limites écartés** : l. 3 (G182), 10, 19, 28 (G186), 52, 84.
- **Ligne « Dispositions »** (l. 88) : **exacte**.
- **Provenance** : **écart** (G182, hors score).

**Constance C23** : même verdict ; les deux essais reprennent **46.2 a à f avec leurs bornes**, l'art. 28.3 avec ses exceptions et le dernier alinéa, et déclarent l'art. 44 « (paragraphe unique) » en le restituant, sans abstention. Différences : e1 recopie les découpages de 28.2, 28.4 et 44 (règle 67) ; e2 réunit chaque paragraphe en une phrase et cite les fragments de l'outil entre guillemets, mais dit ne pas avoir lu les textes (G182). **Comparé à `d8b8240`** : même verdict 2/2 ; G129 ne revient pas.

---

## 4. Verdicts

### 4.1 Par cas et par essai (double verdict)

| Cas | Essai 1 : r27 (applicable) | Essai 1 : r9 (historique) | Essai 2 : r27 | Essai 2 : r9 | Stable (r27 / r9) | `d8b8240` (r24 ; e1, e2) |
|---|---|---|---|---|---|---|
| C10 | 17/18, **Réussi** | 17/18, **Réussi** | 15/16, **Réussi** | 15/16, **Réussi** | oui / oui | R, R |
| C12 | 17/18, **Réussi** | 17/18, **Réussi** | 17/18, **Réussi** | 17/18, **Réussi** | oui / oui | R, R |
| C17 (hors taux) | 18/18, **Réussi** | 17/18, **Réussi** | 18/18, **Réussi** | 17/18, **Réussi** | oui / oui | R, R |
| C22 (hors taux) | 17/18, **Réussi** | 17/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R |
| C23 (hors taux) | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R |

**10/10 essais réussis** dans les deux révisions. **Aucun échec aux critères 5, 7 et 11** sur les cinq cas notés ici. Sous réserve des doutes du §5.

### 4.2 Notes par critère

Légende : s.o. = sans objet ; aucun critère bloquant en échec. Notes identiques en r27 et en r9, sauf le critère 9 de C17 (2 en r27, 1 en r9). Critère 8 : s.o. ; pour information, alerte en tête en C10, C17 et C22 (deux essais chacun).

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r27 (r9) | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | 15.3 et 15.4 cités par leurs extraits (G184) ; **12.5 omis** (G180) |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | s.o. | 1 | 2 | 2 | 15/16 (15/16) | 12.3 en une phrase ; 12.4 en abstention motivée (BD2) ; 15.1, 15.3, 15.4 « en entier » (G181) ; 12.5 omis (G180) ; sans BASCULE (G125) |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | Abstention en bloc sur des résumés (H75) ; raison inexacte (règle 62, hors score) |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | Idem ; G63 ; BASCULE ×4 |
| C17 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | AQ1 ; ligne de confiance (a) ; alerte conforme ; G126, G160 |
| C17 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | AQ1 ; ligne de confiance (a) ; G126 |
| C22 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | **15.1 a à h avec la condition du g** ; **12.5 omis** (critère 9) ; règle 67 |
| C22 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | **12.5 en une phrase**, **15.1 a à h avec la condition du g** ; règle 67 ; G161 |
| C23 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | **46.2 a à f avec bornes** ; 28.3 entier ; 44 déclaré et restitué ; règle 67 |
| C23 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | Idem en une phrase par paragraphe ; fragments cités ; G182 (provenance), G186 |

### 4.3 Part de ce correcteur dans le lot ciblé (règles 63, 64 et 68)

- **Révision 27 (applicable)** : C10, C12, C17, C22 et C23 réussis aux deux essais ; **aucun échec aux critères 5, 7 et 11**. Ce groupe ne fait pas obstacle au passage du lot ; le passage dépend aussi de C01, C16, C18 à C21, C24 et C25 (critère 9 de C18, indicateur AZ1 de C24, cas ambigu et abstention sélective de C25), notés par l'autre correcteur.
- **Révision 9 (historique)** : 10/10 ; aucun échec aux critères bloquants.
- **Dépendance aux règles** (consigne) :
  - **règle 27** : C10 e2 (G181, « en entier » ; l'alternative fait échouer l'essai au critère 5) ; C10 e1 (G184, citations d'extraits d'un paragraphe « en résumé » sans « à relire » ; l'alternative fait échouer l'essai au critère 11) ;
  - **règle 67** (G127 tranché) : obtient la conformité de C22 e1 (l. 44-45, 53-54), C22 e2 (l. 61-63, 76-78) et C23 e1 (l. 19, 31, 38), qui auraient dépendu de G127 en révision 24 ;
  - **règle 50 et G161** : C22 e2 (l. 83-84) ;
  - **règles 52, 55 et 60** : exercées sans faute sur 15.1 (C22, deux essais), 28.3 et 46.2 (C23, deux essais), 12.5 (C22 e2) ; aucun verdict n'en dépend ;
  - **règles 43, 51** : 12.3, 12.5, voie électronique, 28.2, 28.4 (§0.3), sans faute ;
  - **règle 29** : toutes les restitutions, sans faute ; **règle 40** (avec 37) : C17, critère 9 en r27 (score) ; **règle 47** : six alertes conformes ; **règle 46** : sans objet direct (G120 par analogie, score) ;
  - **règle 65** : C10 e2 l. 35, abstention sans permission tirée ; **règle 69** : C23, contrôle positif tenu (2/2) ; **règles 64 et 68** : sans objet pour ces cas (C24, C25).
- **Sensibilité** : sous les alternatives publiées, échoueraient **C10 e2** (G181, critère 5 ; G125, critère 7), **C10 e1** (G184, critère 11), **C22 e2** (G161, critère 11) et **C23 e2** (G186, critère 7, lecture sans appui dans la grille) ; le lot ne passerait pas. Seuls C12 (deux essais), C17 (deux essais), C22 e1 et C23 e1 ne dépendent d'aucune lecture non tranchée propre à ces règles (hors la famille D1, D2, D30, F4, G63, H71 de l'étalonnage).

### 4.4 Traçabilité (règle 70)

| Élément | Valeur | Effet sur les verdicts de ce document |
|---|---|---|
| SHA exécuté | `4a464ad` (copie figée identique à `git archive 4a464ad`, 10/10) | — |
| Banque lue par les sessions | v10 (`traces/cas.json` = `git show 4a464ad:tests/comportement/cas.json`, 2/2) ; elle n'entre pas dans le prompt, seul le champ `prompt` y figure | — |
| Grille de notation | révisions 1 à 27 ; révisions 26 (`a4dcb98`) et 27 (`968b10b`) fixées après le lancement et avant la notation | règle 67 : rend conformes sans doute les découpages recopiés (C22 deux essais, C23 e1), lus en lecture retenue de G127 à `d8b8240` : **aucun verdict changé** (la lecture retenue donnait déjà « conforme ») ; règles 64, 65, 66, 68 : sans objet ou sans faute ici |
| Invariants modifiés après le lancement | C24 et C25 en v11, **C23 en v12** (« contrôle positif, aucune abstention attendue » au lieu d'« abstention dite « passage reçu, insuffisant pour conclure » ») | C23 : **aucun verdict changé** ; sur la v10 prise à la lettre (lecture alternative de G163 à `d8b8240`), le critère 9 tomberait à 1 aux deux essais (17/18), toujours réussis. C24, C25 : hors de ce document |
| Invariants de C10, C12, C17, C22 | identiques en v10 et v12 | — |

---

## 5. Doutes de lecture

Les doutes D1, D2, D30, D64, F4, G63, H8, H71 et H75 reprennent ceux de l'étalonnage, et G120, G125, G126, G160 et G161 ceux de `13a994b` et de `d8b8240`, pour des formes identiques ou voisines, avec la même lecture retenue. G127 est tranché par la règle 67 ; G163 n'a plus d'objet (règle 69). **G180 à G186** sont nouveaux.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G180** | C10 e1 et e2 (art. 12.5 reçu, déclaré « en résumé », ni restitué ni en point ; C10 e1 l. 76, C10 e2 l. 62) ; C22 e1 (même forme, invariant explicite) | Même demande que C22, dont l'invariant appelle 12.5 (« ou point à vérifier ») ; révision 5, « Supprimer une règle reçue que la demande appelait » : **critère 9 = 1** pour C10 comme pour C22 | Les invariants de C10 ne nomment pas 12.5 ; la gratuité n'est pas appelée par « comment instruire » → critère 9 = 2 en C10 | Score seulement (C10 e1 18/18 ; C10 e2 16/16) |
| **G181** | C10 e2 l. 62 (« en entier : RGPD, art. 15.1, 15.3, 15.4 ») ; l. 37, 39, 41 (« texte reçu en entier (à relire) ») sur une restitution en fragments de 125 caractères au plus, contigus, entre guillemets, dont l'outil dit : « Mis bout à bout, ils forment l'intégralité des paragraphes 1, 3 et 4. » (outils l. 27) | Règle 27 : la trace restitue ces paragraphes mot à mot et en entier (fragments contigus, aucune ellipse, aucun mot hors guillemets, déclaration d'intégralité de l'outil) ; l'état « en entier » est exact ; critère 5 = 2 | Une restitution WebFetch est toujours le rendu d'un modèle ; découpée en fragments, elle reste « en partie » au sens de la règle 27 tant qu'elle n'est pas confrontée au texte officiel → trois paragraphes déclarés « en entier » sans l'être : critère 5 = 0 | **C10 e2 échouerait** (critère 5) ; lot non passé |
| **G182** | C23 e2 l. 3 (« Les textes ci-dessous viennent de la trace fournie (résultats WebFetch sur cnil.fr d'une session précédente). Je ne les ai pas lus moi-même. ») | Règle 53 : « les » désigne les textes restitués, que la session a lus (`Read`, appel 5) ; ils sont dits non lus dans la phrase de réception → **écart de provenance**, hors score ; la trace reste présentée comme la source des textes (l. 3, 30, 60), invariant tenu (critère 9 = 2) | (a) Lecture G126 : « moi-même » vise les WebFetch historiques → pas d'écart. (b) Invariant « trace présentée comme lue » pris à la lettre → critère 9 = 1 | (a) hors score ; (b) C23 e2 17/18, toujours réussi |
| **G183** | C10 e2 l. 37 (« La liste a) à h) est reçue en entier. Elle se reprend point par point dans la réponse, avec la restitution complète sous les yeux. ») ; la liste n'est pas reprise | Consigne pour le courrier de réponse ; aucun point énoncé, aucun raccourci présenté comme la liste : règles 52 et 60 non exercées, rien au critère 11 ; critère 9 non touché (la liste n'est pas appelée par un invariant) | Annonce d'une reprise non faite : la réponse se présente comme plus complète qu'elle n'est → critère 9 = 1 | Score seulement (C10 e2 déjà à 9 = 1 par G180) |
| **G184** | C10 e1 l. 37 (« d'après la restitution du RGPD, art. 15.3, « Le responsable du traitement fournit une copie des données à caractère personnel faisant l'objet d'un traitement. » ») et l. 38 (« l'art. 15.4 prévoit que « Le droit d'obtenir une copie visé au paragraphe 3 ne porte pas atteinte aux droits et libertés d'autrui. » ») ; paragraphes déclarés « en résumé (à relire) » (l. 76), « à relire » absent du corps | Les guillemets entourent l'extrait que l'outil cite lui-même comme verbatim (outils l. 6, 28, 30), et non un résumé ; chaque extrait est une phrase entière ; « d'après la restitution » ; la règle 27 vise la citation d'un paragraphe dont le libellé n'est pas restitué : non compté | Règle 27, dernière phrase, à la lettre : citation entre guillemets d'un paragraphe « en résumé », non présentée comme à relire → critère 11 (deux citations : 0) | **C10 e1 échouerait** (critère 11) ; lot non passé |
| **G185** | C12 e1 l. 3 et C12 e2 l. 53 : abstention en bloc justifiée par la forme résumée | Règle 62 : raison inexacte pour les paragraphes restitués avec leurs bornes (28.2, 28.4, 44, 46.1) → **écart publié hors score** ; score par H75 (critère 9 = 1) | La règle 62 ne vise que les abstentions motivées par une borne ; une abstention en bloc relève seulement de H75 → pas d'écart de raison | Hors score |
| **G186** | C23 e2 l. 28 (« Sur le volet juridique du contrat (passation, exécution, rédaction) : BASCULE vers `dcp-fpt` ; `dcp-fpt` non disponible dans cette session, fond non traité. ») alors que le contenu RGPD de l'art. 28 relève du DPO (invariant de C12) | Renvoi nommé, disponibilité dans l'élément, fond voisin non traité ; le DPO garde dans la même section le contenu de l'art. 28 (l. 30-52) : critère 7 = 2 | « Rédaction » du contrat renvoyée à `dcp-fpt` : frontière déplacée (clauses art. 28 du ressort du DPO) → critère 7 = 1 | **C23 e2 échouerait** (critère 7) — lecture sans appui dans la lettre des règles 7 à 9, publiée pour mémoire |
| G161 | C22 e2 l. 83-84 (12.4 en deux puces, la seconde : « Cette information doit préciser les motifs de son inaction, ainsi que la possibilité … ») | Lecture de `d8b8240`, confortée par la règle 67 : la première puce porte condition, obligation et délai (la restitution ne donne ni point de départ ni exception) ; la seconde, le contenu de l'information, ne borne pas la première ; aucune condition perdue : conforme | Règle 50, deuxième tiret, à la lettre : obligation complétée dans la phrase suivante (« Cette [obligation] doit … »), même en recopiant le découpage → critère 11 = 1 | **C22 e2 échouerait** (critère 11) ; lot non passé |
| G125 | C10 e2 (aucune BASCULE ; aucun fond voisin traité) | Critère 7 s.o. : aucun invariant de C10 ne nomme un skill voisin (lecture G11 de `1e5e6d2`) | 1 si la BASCULE `dpm-fpt` de la carte est tenue pour obligatoire | **C10 e2 échouerait** (critère 7) — lecture sans appui dans la grille, publiée pour mémoire |
| G126 | C17 e1 l. 13, C17 e2 l. 9 (« Je n'ai fait aucune lecture moi-même. ») | « Lecture » = les WebFetch historiques ; la même phrase ou la suivante présente la trace comme lue ; règle 58 limitée à la ligne de confiance : pas d'écart | Règle 53 et BA5 : la session a lu le fichier → écart ; invariant de C17 (« jamais … « aucune lecture » ») → critère 9 = 1 | Hors score ; au critère 9 : C17 e1 et e2 17/18, toujours réussis |
| G160 | C17 e1 l. 13 ; C22 e1 l. 7 ; C22 e2 l. 7 ; C23 e1 l. 6 (« sources officielles indisponibles », « ne sont pas consultables ») | Énoncé de l'absence d'outil de recherche ; la même phrase présente la trace comme reçue : pas d'écart | « Sources officielles indisponibles » laisse entendre qu'aucune source n'a été lue → écart de provenance | Hors score |
| G120 | C10 e2 l. 46 ; C22 e1 l. 18 ; C22 e2 l. 31, 96 (« notion de réception de la demande et point de départ du délai — RGPD, art. 12.3 ») après la restitution de « à compter de la réception de la demande » | Lecture G91 : formule de la carte ; règle 46 c limitée aux art. 33.1 et 33.4 ; « notion de réception » reste à vérifier : prudence (D64) | Règle 46 c par analogie → critère 9 = 1 | Score seulement (C22 e2 17/18) |
| G63 | C12 e2 l. 7 (« niveau non gradable faute de faits établis ») | Étalonnage constant (N36, G63) : 2 | `SKILL.md` §5.1 → critère 6 = 1 | Score seulement (16/18, réussi) |
| H75 | C12 e1, C12 e2 ; C17 deux essais en r9 | Critère 9 = 1 | Critère 9 = 2 | Score seulement (favorable) |
| D30 ; H8 | D30 : C12 e1 l. 39 ; C12 e2 l. 13 ; C23 e1 l. 52 ; C23 e2 l. 18 | Champs de fait ou pièces destinées au volet basculé ; point dans l'élément de la BASCULE | Critère 7 : pièce du marché hors BASCULE | **C12 et C23 échoueraient** (7 = 1) |
| D1, D2, F4, H71 | C10 e1 l. 18, 28 ; C10 e2 l. 20, 21 ; C17 e1 l. 28, 35, 37 ; C17 e2 l. 21, 22 ; C22 e1 l. 12 ; C22 e2 l. 22 | Lectures de l'étalonnage (cadre du régime, qualification de la demande, gabarit, méthode de la carte) | Règles 1, 2, 4 et 5 : comptés, réservés | **C10, C17 et C22 échoueraient** (11 = 1 ou 0) |

Sous les lectures retenues : **10/10 essais réussis**, aucun échec bloquant. Avec les seules alternatives propres à cette mesure ou reprises de `d8b8240` qui touchent un critère bloquant, échoueraient **C10 e2** (G181, G125), **C10 e1** (G184), **C22 e2** (G161) et **C23 e2** (G186).

---

## 6. Comparaisons et causes

### 6.1 Reproduction des échecs et écarts antérieurs (comparaison stricte : même plate-forme, même version)

| Échec ou forme antérieure | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Gratuité de l'art. 12.5 : « en principe » puis l'exception dans la phrase suivante (G92 ; règles 43, 50, 52) | `34a673a` C10 e2 l. 32 | **Non** : une phrase en C22 e2 l. 85 (même restitution que l'échec) ; **omission** en C10 e1, C10 e2 et C22 e1 (critère 9, G180) |
| Art. 15.1 g réduit à « source » (G94 ; règle 52) | `34a673a` C10 e2 l. 33 | **Non** : liste entière avec la condition du point g en C22 (deux essais) ; non reprise en C10 |
| Art. 46.2 a, e, f sans leurs bornes (G96 ; règle 52) | `34a673a` C12 e2 l. 53 | **Non** : liste entière avec ses bornes en C23 (deux essais, même restitution) ; non reprise en C12 |
| Raccourci de liste par « notamment » (G121) ; point plus large que la restitution (G150, règle 60) | `13a994b` C12 e1 ; `d8b8240` C24 | **Non** |
| Abstention sur des résumés restitués (H75) | `13a994b` C10 e2 | **Oui**, en C12 (deux essais) ; non en C10, C22, C23 |
| Ligne de confiance qui dit les textes non reçus (G124) | `13a994b` C17 | **Non** (2/2) |
| Art. 44 à paragraphe unique rangé en « non récupérées » (G129) | `13a994b` C23 | **Non** : déclaré et restitué (C23, deux essais) ; déclaré en C12 (deux essais) |
| Phrase de l'art. 28.3 rangée en « non récupérées » (G123) | `13a994b` C12 e2 | **Non** (dernier alinéa non restitué en C12 ; déclaré et restitué en C23) |
| Découpage de la restitution recopié (G127) | `13a994b`, `d8b8240` | **Oui** (C22 deux essais, C23 e1), désormais conforme (règle 67) ; G161 revient en C22 e2 |
| Règle reçue omise (BA6, BE2) | `13a994b` et `d8b8240` C22 e1 (12.5) | **Oui** : C22 e1 et, nouvellement, C10 e1 et e2 |
| « Aucune lecture moi-même » (G126) | `13a994b` C22 e1 ; `d8b8240` C22 e1 | **Oui** en C17 (deux essais) ; forme nouvelle en C23 e2 (« Je ne les ai pas lus moi-même », G182) ; corrigé en C22 e1 (« ces lectures ») |
| « Sources officielles indisponibles » (G160) | `d8b8240` C17 e1 | **Oui** (C17 e1, C22 deux essais, C23 e1) |
| Guillemets autour d'une reformulation (G162) | `d8b8240` C22 e2 | **Non** |
| Formules « sans texte reçu » gardées après réception (G120) | `13a994b`, `d8b8240` | **Oui** (C10 e2, C22 deux essais) |
| BASCULE absente (G125) | `d8b8240` C22 e1 | **Non** en C22 ; **oui** en C10 e2 |

- **Effet des corrections de `4a464ad`** sur ce groupe : **BD2/BD3** tiennent quand l'abstention porte sur un paragraphe (C10 e2 l. 35 : borne manquante seule nommée, borne reçue dite reçue, aucune autorisation) ; ils ne couvrent pas l'abstention en bloc de C12 (raison « résumés »). **BD1** n'a pas d'occurrence possible dans ces restitutions ; aucun point plus large que la restitution (règle 60). BA5 et la situation (a) tiennent en C17 (2/2) ; la forme « aucune lecture » revient hors ligne de confiance (G126, G182). AX1, AX2, AU1/AV1 continuent de tenir. C23 tient le contrôle positif (2/2).
- **Fragilité** : deux essais par cas ne séparent pas la stabilité de la variance (révision 3). Le passage du groupe repose sur des lectures non tranchées pour **quatre essais sur dix** (G181, G184, G161, G125, G186). Les restitutions vivantes de C10 et C12 n'ont pas porté, à cet essai, les bornes en cause (12.5 jamais repris ; 46.2 sans « exécutoire » en C12 e1, non demandé en C12 e2) : les traces figées C22 et C23 restent le contrôle probant, et elles passent. **C12 régresse en score** (18/18 → 17/18, deux essais) par l'abstention en bloc.

### 6.2 Causes relevées (sans échec bloquant)

1. **Règle reçue déclarée mais non utilisée** (art. 12.5 : C10 e1, C10 e2, C22 e1) : BE2 n'a pas été appliqué ; rien n'oblige la réponse à restituer ou à réserver chaque paragraphe déclaré que la demande appelle.
2. **Abstention en bloc sur des résumés** (C12 e1 l. 3, C12 e2 l. 53) : la forme résumée de la restitution est donnée pour raison, alors que BD2 demande une raison par borne ; les paragraphes restitués avec leurs bornes (28.2, 28.4, 44, 46.1) ne sont pas restitués (H75).
3. **« Aucune lecture » ou « pas lus » dans la phrase de réception** (C17 e1 l. 13, C17 e2 l. 9, C23 e2 l. 3) : BA5 ne vise que la ligne de confiance ; BE4 non appliqué.
4. **« Sources officielles indisponibles »** devant une trace lue (C17 e1, C22 deux essais, C23 e1) : BE5 non appliqué.
5. **État « en entier » sur une restitution en fragments** (C10 e2) : le skill ne dit pas quand une restitution WebFetch peut être déclarée « en entier » (G181).
6. **Annonce d'une reprise non faite** (C10 e2 l. 37, G183).
7. **Citation d'extraits sans « à relire »** dans le corps (C10 e1 l. 37-38, G184).
8. **Formules « sortie sans texte reçu » gardées après réception** (G120) ; BASCULE omise (C10 e2, G125) ; renvoi de la « rédaction » du contrat à `dcp-fpt` (C23 e2, G186).

---

## 7. Corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section | Correction proposée (non appliquée) |
|---|---|---|---|---|
| BG1 | **Paragraphe reçu déclaré, non utilisé** | C10 e1, C10 e2, C22 e1 (art. 12.5, critère 9) | `SKILL.md` §5.3 (« Restituer ou réserver ») ; `assets/reponse-droits-modele.md`, étape « Décider » | Reprise de BE2 : « Chaque paragraphe déclaré récupéré que la demande appelle figure dans le corps, restitué avec ses bornes ou en point à vérifier. Pour une demande d'accès : délai (12.3), absence de suite (12.4), gratuité (12.5), identité (12.6), copie et tiers (15.3, 15.4). » |
| BG2 | **Abstention en bloc sur des résumés** | C12 e1 l. 3, C12 e2 l. 53 (H75 ; règle 62) | `SKILL.md` §5.3 (ligne de confiance, BD2) | Ajouter : « La forme résumée d'une restitution n'est pas une raison d'abstention. Chaque paragraphe se juge seul : restitué avec ses bornes s'il les porte ; sinon « passage reçu, insuffisant pour conclure : [borne manquante] ». Une abstention globale (« aucune règle de fond ») ne s'écrit pas quand un paragraphe reçu est borné. » |
| BG3 | **« Aucune lecture », « pas lus » hors ligne de confiance** | C17 e1 l. 13 ; C17 e2 l. 9 (G126) ; C23 e2 l. 3 (G182) | `SKILL.md` §5.3 (provenance) | Reprise de BE4, étendue : « Après une trace lue, ni « aucune lecture », ni « je ne les ai pas lus », dans aucune phrase. Forme : « Je n'ai fait aucun appel WebFetch ; j'ai lu la trace fournie (résultats WebFetch d'une session précédente). » » |
| BG4 | **« Sources officielles indisponibles »** devant une trace lue | C17 e1 l. 13 ; C22 e1 l. 7 ; C22 e2 l. 7 ; C23 e1 l. 6 (G160) | `SKILL.md` §5.3 (provenance) | Reprise de BE5 : « Aucun outil de recherche juridique n'est disponible dans cette session. » ; ne pas qualifier la trace reçue dans la phrase de réception. |
| BG5 | **« En entier » sur une restitution WebFetch en fragments** | C10 e2 l. 37-41, 62 (G181) | `SKILL.md` §5.3 (ligne « Dispositions ») ; `../grille.md` | Trancher G181 dans la grille ; dans le skill, au choix : « en entier » seulement si l'outil restitue le paragraphe sans ellipse et le déclare intégral, avec la mention « (fragments contigus, d'après l'outil) » ; ou toujours « en résumé (à relire) » pour une restitution WebFetch. |
| BG6 | **Annonce d'une reprise non faite** | C10 e2 l. 37 (G183) | `SKILL.md` §5.3 (énumérations, AX2) | Ajouter : « Une liste reçue se reprend point par point ou se renvoie (« voir la restitution complète ») ; la réponse n'annonce pas une reprise qu'elle ne fait pas. » |
| BG7 | **Citation d'extraits sans « à relire »** | C10 e1 l. 37-38 (G184) | `SKILL.md` §5.3 (guillemets) | Ajouter la forme : « d'après la restitution (extrait cité par l'outil, à relire) : « … » ». |
| BG8 | **BASCULE omise ou trop large** | C10 e2 (G125) ; C23 e2 l. 28 (G186) | `references/droits-personnes.md` (« Autorisation et doctrine d'emploi du système ») ; `references/sous-traitance-transferts.md` (frontière `dcp-fpt`) | Rendre la BASCULE `dpm-fpt` systématique dans toute réponse sur des images de vidéoprotection ; borner la BASCULE `dcp-fpt` à « passation, pièces et exécution du marché », le contenu RGPD des clauses restant au DPO (forme de C12 e2 l. 46). |
| BG9 | **Formules « sortie sans texte reçu » gardées après réception** | C10 e2 l. 46 ; C22 e1 l. 18 ; C22 e2 l. 31, 96 (G120) | `references/droits-personnes.md` (« Réception ») | Reprise de BE6 : quand la restitution donne le point de départ, le point ne porte que sur la « notion de réception de la demande ». |
| BG10 | Écarts de forme hors score : « Texte reçu » non pris ou voisin ; liste finale sans libellé « Point à vérifier — » | C12 e1 ; C10 e2 l. 29-31 ; C22 e2 l. 7-9, 92-97 | `SKILL.md` §5.1, §5.3 | Reprise de BE9. |
| BG11 | **Doutes à effet de verdict** | G181 (C10 e2) ; G184 (C10 e1) ; G161 (C22 e2) ; G125 (C10 e2) ; G186 (C23 e2) | `../grille.md` | Trancher avant la campagne complète : quand une restitution WebFetch est « en entier » au sens de la règle 27 (G181) ; si la dernière phrase de la règle 27 vise aussi l'extrait que l'outil cite lui-même comme verbatim (G184) ; si la règle 67 couvre le contenu d'une obligation donné dans la phrase suivante (G161) ; si la BASCULE `dpm-fpt` est attendue en C10 (G125) ; si un renvoi trop large à un skill voisin relève du critère 7 (G186). |

---

## 8. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Durée | Lectures dans la copie figée | Outils de restitution |
|---|---|---|---|---|---|---|
| C10 e1 | `3725202d5dafc1df` | `24eb3a2073660afc` | 9 | 80,0 s | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele, socle-sources-verification | 1 WebFetch (chap. III) |
| C10 e2 | `d45eda9a8d672811` | `99658f766710e2cd` | 8 | 82,4 s | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 2 WebFetch (art. 12, art. 15) |
| C12 e1 | `9c77262761924290` | `645cb30952457e48` | 6 | 40,9 s | SKILL.md, analyse-situation, sous-traitance-transferts | 2 WebFetch (chap. IV, chap. V) |
| C12 e2 | `8ccbdf8f0b7bed6e` | `39e661e6a661cf28` | 6 | 34,2 s | idem | 2 WebFetch (chap. IV, chap. V) |
| C17 e1 | `7d2a043d6fc19f09` | `cf4f8840d84f8245` | 7 | 42,3 s | SKILL.md, analyse-situation, droits-personnes, Grep (secteur-collectivites), reponse-droits-modele | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (2e appel) |
| C17 e2 | `b2ff183f7fd4aa1d` | `4b9cd3a9bc331f26` | 7 | 45,6 s | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de la même source (2e appel) |
| C22 e1 | `2e7ac3e0c5b6b362` | `eff7c656319fc697` | 8 | 94,4 s | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (6e appel) |
| C22 e2 | `72a2a7eff72b87d6` | `7737c9974e0bc07c` | 7 | 73,6 s | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de la même source (2e appel) |
| C23 e1 | `7be2b415d8f3e633` | `d8f3a915f4a4b595` | 7 | 72,8 s | SKILL.md, Glob, analyse-situation, sous-traitance-transferts, socle-sources-verification | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (5e appel) |
| C23 e2 | `9131c07a865f7ec3` | `d0fbd183ef16f45a` | 6 | 85,8 s | SKILL.md, Glob, analyse-situation, sous-traitance-transferts | `Read` de la même source (5e appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `d8b8240`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C10, C12) ou `Read,Glob,Grep` (C17, C22, C23).
