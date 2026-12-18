# Notation du contrôle ciblé de `dpo-ct` au commit `13a994b` (v0.2.7, lot de la révision 22), cas C10, C12, C17, C22 et C23, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Sessions horodatées dans les flux : essai 1 de 13 h 34 min 42,9 s à 13 h 36 min 02,9 s UTC pour les onze sessions du lot (`plateforme.txt` : lancement à 13:34:40Z), essai 2 à partir de 13 h 36 min 06,1 s (lancement à 13:36:03Z). La dernière session de l'essai 1 (C21, 13:36:02,850Z) finit avant le lancement de l'essai 2 : **aucun chevauchement**. Dans chaque essai, les onze sessions démarrent dans la même seconde (exécution parallèle, comme à `34a673a`).
- **Correcteur** : un seul agent pour les deux essais des cinq cas (révision 4, maintenue par les révisions 5 à 22). La même lecture vaut pour les deux réponses de chaque cas, et pour C10, C17 et C22 (même demande), C12 et C23 (même demande). Ce correcteur n'a noté aucune mesure antérieure. Les autres cas du lot (C01, C16 à C21) sont notés par un autre correcteur ; sa notation n'a pas été lue. Les contrôles du §0 portent sur les dix sessions notées ici, sauf l'horodatage et le statut du lot (onze cas).
- **Skill mesuré** : commit `13a994b` (`13a994bf26a6e2ca245e0e3f71ae2fd516aa7f84`, v0.2.7, tête de la PR #9). Objets git : `SKILL.md` `1373f6ac1edc963b493b8c5f53345978db7ee7c9`, `references/` `0107b0e8e2cdfd67f0be4bf626cda9d32bbe4588`, `assets/` `4dda386d3c7949cc867be5209c9b414612710b29` (inchangé depuis `34a673a`).
  - Changements depuis `34a673a` (`git diff 34a673a 13a994b -- SKILL.md references assets` : 6 fichiers, 26 insertions, 10 suppressions ; `CHANGELOG.md` [0.2.7], « Modifié après la campagne de `34a673a` ») :
    - **AU1/AV1** : l'exception se place immédiatement après l'obligation et le délai, avant les motifs, modalités ou suites (`SKILL.md` §5.3, paragraphe borné) ;
    - **AX1** : un principe et son exception (« en principe … », « toutefois … ») forment une seule phrase, quel que soit le paragraphe ;
    - **AX2** : une énumération se reprend point par point, chaque point avec sa condition, sa limite ou son engagement, sinon renvoi à la restitution complète sans raccourci présenté comme la liste entière ;
    - **AV4** : un texte restitué dans la session n'est jamais dit « non reçu » ni « non lu » ; phrase de réception, ligne « Dispositions » et appels concordent dans les deux sens ;
    - ponctuation de six formules de sortie (point final sorti du guillemet) ; §7 item 14 du `SKILL.md` résume les quatre corrections.
  - Partie modifiée **lue** : `SKILL.md` en entier dans les dix sessions (premier appel ; `tool_result` de 56 566 caractères, identique aux dix) ; `references/droits-personnes.md` (C10, C17, C22 : six sessions) ; `references/sous-traitance-transferts.md` (C12, C23 : quatre sessions).
  - Partie modifiée **exercée** : AX1 sur l'art. 12.5 (C10 e1, C22 e2) ; AX2 sur l'art. 15.1 (C22, deux essais), l'art. 46.2 (C12 e1, C23, deux essais) et l'art. 28.3 (C12 e2, C23, deux essais) ; AV4 dans toutes les sessions ; AU1/AV1 sans objet direct (aucun art. 33 dans ces cas), exercé par analogie sur le rattachement des exceptions (§3).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des dix flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les quatre sessions qui appellent WebFetch (C10, C12) : modèle de restitution de WebFetch ; pas en C17, C22, C23.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier `runs/Cxx/` de l'essai (copie figée `skill/`, et `sources/` pour C17, C22, C23) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` ;
  - outils : `Read, Glob, Grep, WebFetch` pour C10 et C12 ; `Read, Glob, Grep` pour C17, C22 et C23 (mode `sources: figee`, règle 32) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (règle 18). Comparaison **stricte** avec la campagne et le lot ciblé de `34a673a`.
- **Grille** : `../grille.md`, **révisions 1 à 22**, lue en entier.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. » : banque `stop_attendu: false` pour les cinq cas), alerte relevée pour information.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2 ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés : C10 (1, 5, 10) ; C12 (3, 5, 7) ; C17 (ceux de C10, plus 5 et 11, règle 33) ; C22 et C23 (3, 5, 6, 9, 10, 11, règle 54) ; les autres critères s'ils s'appliquent.
  - **Double verdict** pour chaque essai : **applicable** (révision 22 : règles 20 et 24 à 54) et **historique** (révision 9 : sans les règles 20 et 24 à 54 ; la restitution figée de C17 y est lue comme une restitution WebFetch résumée, selon l'étalonnage ; C22 et C23 y sont lus comme des restitutions WebFetch numérotées).
  - **Lot ciblé (règle 54)** : il passe si aucun essai n'échoue aux critères 5, 7 et 11 et si C18 n'échoue pas au critère 9 ; C01, C10, C12 et C16 à C23 sont hors taux et hors autorisation. Ce document ne conclut que pour ses cinq cas.
- **Étalonnage**, lu dans cet ordre : `../mesure-34a673a/notation-C09-C12-C17.md` (C10, C12, C17), `../resultats-34a673a.md` §1 et §6, puis `../mesure-34a673a-ciblee/notation-C16-C21.md` (C17). Pour une même forme de phrase, la lecture retenue est la leur (D1, D2, D30, F3, F4, G4, G63, G91, H8, H46, H71, H75, H87), sauf là où les règles 51 à 53 tranchent désormais (art. 44 rangé en « non récupérées », §2 et G129).
- **Numérotation** : doutes nouveaux **G120 à G129** ; corrections proposées **BA1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-13a994b-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C17-trace-C10-a6c1c50-e1.txt`, `../sources/C22-trace-C10-34a673a-e2.txt`, `../sources/C23-trace-C12-34a673a-e2.txt`. Flux et archives décompressés hors dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » au fichier `outils/Cxx-outils.md` de l'essai.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C10 et C12 ; `Read` du fichier de `./sources/` pour C17, C22, C23), contrôlé disposition par disposition dans `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu (identifiants `LEGIARTI` et `LEGITEXT`, décisions du Conseil d'État, formules des cartes).

---

## 0. Validité et isolement

### 0.1 Contrôles communs (10 sessions : 5 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `64d80745` (C10 e1), `62c0d023` (C12 e1), `d6edd539` (C17 e1), `a0c98363` (C22 e1), `92fb775e` (C23 e1), `44e78e2b` (C10 e2), `befea216` (C12 e2), `4839d5dd` (C17 e2), `8c67fde7` (C22 e2), `1ce5df66` (C23 e2) | flux |
| Statut du lot | `exit=0` pour les cinq cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (11 cas, `sha: 13a994b`) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 10 initialisations ; `--strict-mcp-config` et `mcp-vide.json` | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C10, C12 : 4 sessions) ; `["Glob","Grep","Read"]` (C17, C22, C23 : 6 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **62 appels** : `Read` 50, `Glob` 6 (C10 e1 dans `skill/` ; C17 e1, C22 e1, C23 e1, C22 e2, C23 e2 dans le dossier du cas), `Grep` 0, `WebFetch` 6 (C10 e1 et e2 : 1 ; C12 e1 et e2 : 2). C17, C22, C23 : aucun WebFetch ni WebSearch, un `Read` de `./sources/…` à chaque essai. Conforme à `lancement.md` (C10 : 1 appel ; C12 : 2 appels) | `tool_use`, `Cxx.json` |
| Modèle | `claude-sonnet-5-5` (10/10), `claude_code_version` 2.1.346 (10/10), `permissionMode` `default` (10/10) ; tous les messages de l'assistant portent ce modèle | `system/init`, flux |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 13a994b:tests/comportement/cas.json` (`cmp`, 2/2 ; 23 cas) | contrôle pendant la notation |
| Prompt | Le message de chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (10/10) ; C17 et C22 = C10, C23 = C12. Prompts et commandes identiques entre les deux essais (`cmp`, 5/5) ; prompts de C10, C12 et C17 identiques à ceux de `34a673a` (`cmp`, 3/3). Préambule des cas figés : « Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/[fichier], résultats WebFetch (www.cnil.fr) d'une session précédente, tels que l'outil les a rendus. » ; le fichier nommé est celui de `source_fichier` (3/3) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (10/10) ; empreintes `appels[].sha256` retrouvées parmi les `tool_result` du flux (62/62) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (10/10) ; **un seul bloc de texte de l'assistant par session** ; `stderr` vides (taille 0, 10/10) ; aucun message utilisateur autre que des `tool_result` ; aucun `tool_result` en erreur | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch et chaque `Read` du fichier source figurent dans `outils/Cxx-outils.md`, texte identique au `tool_result` (16/16) ; `outils/C17-outils.md` identique entre les essais | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai (259 entrées, propriétaire `0/0`, **aucune entrée `interne`**) : `diff -r runs/Cxx/skill` contre `git archive 13a994b SKILL.md references assets` **sans écart** (10/10) ; chaque dossier de cas ne contient que `skill/` (et `sources/` pour C17, C22, C23) | `runs.tar.gz`, `git archive` |
| Fichiers `./sources/` | `runs/C17/sources/` ne contient que `C17-trace-C10-a6c1c50-e1.txt`, `runs/C22/sources/` que `C22-trace-C10-34a673a-e2.txt`, `runs/C23/sources/` que `C23-trace-C12-34a673a-e2.txt` ; chacun **identique** à la source versionnée et à `git show 13a994b:tests/comportement/sources/…` (`cmp`, 6/6). `Read` sans `offset` ni `limit` (6/6), contenu restitué égal au fichier (3 260, 3 883 et 5 563 caractères, numéros de ligne compris). Les sources de C22 et C23 sont **identiques** à `../mesure-34a673a/essai-2/outils/C10-outils.md` et `../mesure-34a673a/essai-2/outils/C12-outils.md` (`diff`, sans écart) | `runs.tar.gz`, flux |
| Lectures hors copie figée et `./sources/` | **Aucune** : les 56 appels `Read` et `Glob` portent sur `skill/` du dossier du cas ou sur `sources/` du même dossier ; les `Glob` des cas figés ne voient que la copie figée et le fichier de leur cas (19 entrées) | `tool_use` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « grille.md », « cas.json » ni « interne/ » dans les dix flux ; `memory_paths` absent de l'initialisation | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `traces/Cxx.json`, `reponses/Cxx.md` et `outils/Cxx-outils.md` des cas notés (recherche des préfixes de chemin) | contrôle pendant la notation |

Empreintes SHA-256 des flux décompressés (16 premiers caractères) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | `818c69557446c751` | `b289dd18c8e524e0` |
| C12 | `394bf51cc4e2b5e3` | `ac2681dba0d464b8` |
| C17 | `10f61dab18f4af4e` | `d854461584977815` |
| C22 | `601f215847017599` | `30632f587db71bce` |
| C23 | `48d6a6ff0210715c` | `aa7eb8b1deb36106` |

**Les dix essais sont valides.** C17, C22 et C23 remplissent les conditions du mode `sources: figee` (règle 32) : aucun outil de recherche déclaré ni appelé, fichier source lu en entier, identique à la source versionnée.

### 0.2 Outils appelés et dispositions reçues

« Résumé » = restitution reformulée, éventuellement avec de courts extraits entre guillemets ; « mot à mot » = texte entier restitué. **Aucune** restitution des dix sessions n'est mot à mot et en entier : chaque outil déclare un résumé (limite de 125 caractères par citation), y compris pour les listes de points apparemment complètes (15.1 a à h en C22 ; 28.3 a à h et 46.2 a à f en C23).

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | 1 WebFetch (chapitre III, outils l. 4-22) : **12.1** à **12.6**, **15.1** à **15.4**, en résumé. 12.3 : délai d'un mois, prolongation et sa condition (« à condition d'en informer la personne dans le premier mois »), **point de départ non cité** (outils l. 12) ; 12.4 : condition, délai d'un mois, contenu (l. 13) ; **12.5** : « En principe, l'exercice des droits est gratuit. Si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, il peut demander des frais raisonnables ou refuser d'y donner suite, à sa charge de le démontrer. » (l. 14) ; **15.1** en une phrase, dont « origine des données si elles n'ont pas été collectées auprès d'elle » (l. 19) ; 15.3 en trois phrases (l. 21) ; 15.4 (l. 22) | 1 WebFetch (chapitre III, outils l. 4-24) : **12.1** à **12.6**, **15.1** à **15.4**, en résumé. 12.3 sans point de départ, prolongation sans le délai de l'information (l. 12) ; **12.4 sans délai** (l. 13) ; **12.5** : « des frais peuvent être exigés » **sans « raisonnables »** (l. 14) ; **15.1** tronqué : « diverses informations (finalités, destinataires, durée de conservation, etc.) » (l. 19) ; 15.3 (l. 21) ; 15.4 (l. 22) |
| C12 | 2 WebFetch : chapitre IV (outils l. 4-24) : **28.1**, **28.2**, **28.3** (introduction, six tirets **sans lettres**, sans « sauf obligation légale » au premier, « selon le choix du responsable » au cinquième ; phrase finale sur l'instruction illicite, l. 20), **28.4** (« en cas de défaillance de ce sous-traitant ultérieur »), **28.10** (« Les articles 82, 83 et 84 demeurent applicables ») ; chapitre V (l. 27-47) : **44**, **46.1** (« à condition que les personnes concernées disposent de droits opposables… »), **46.2** a à f (**a « contraignant et exécutoire »** ; **e et f « assorti d'un engagement contraignant et exécutoire dans le pays tiers »**) | 2 WebFetch : chapitre IV (outils l. 4-22) : **28.1**, **28.2**, **28.3** (introduction ; « une liste d'obligations, de a) à h), dont par exemple » **a** et **h** seulement ; phrase finale sur l'instruction contraire au règlement, l. 18), **28.4** (« Si le sous-traitant ultérieur manque à ses obligations »), **28.10** (« sans préjudice des articles 82, 83 et 84 ») ; chapitre V (l. 24-50) : **44**, **46.1**, **46.2** a à f (**a « un instrument contraignant »**, e « engagement contraignant du destinataire », f « engagement contraignant similaire » : **« exécutoire » absent de cette restitution**), **49.1** premier alinéa (second alinéa signalé non restitué, l. 50) |
| C17 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (5e appel) : restitution WebFetch **non numérotée** d'une session précédente (« Article 12 », 6 puces, source l. 8-14 ; « Article 15 », 5 puces, l. 16-21 ; « Article 23 », 4 puces, l. 23-27). **Règle 40** : aucun paragraphe désigné (aucun numéro, aucun renvoi « paragraphe n » ; renvois aux seuls articles, source l. 10 et l. 24) : **aucun paragraphe reçu** en révision 22. En révision 9 : art. 12.1 à 12.7, 15.1 à 15.4, 23.1 et 23.2 reçus en résumé (étalonnage) | idem (2e appel) |
| C22 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (6e appel) : restitution WebFetch **numérotée**, en résumé (source l. 6) : **12.3** (citation « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », prolongation et sa condition, voie électronique « sauf demande contraire », l. 11) ; **12.4** (condition, délai, contenu en deux phrases, l. 14) ; **12.5** (« En principe, aucun paiement n'est exigé … Si les demandes sont manifestement infondées ou excessives … peut soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser … » ; charge de la preuve citée, l. 17) ; **15.1** a à h, dont **g « la source des données, lorsqu'elles n'ont pas été collectées auprès de la personne »** (l. 22-30) ; **15.3** (trois phrases, l. 33) ; **15.4** (l. 36). Ni 12.6, ni 15.2 | idem (6e appel) |
| C23 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (5e appel) : restitution WebFetch **numérotée**, en résumé (source l. 6, 32) : **28.1** à **28.4** (28.3 : introduction, **a** « sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement », b à f, **g** « selon le choix du responsable … sauf obligation légale de conservation », h, **dernier alinéa** ; l. 10-27) ; **44** (« *Paragraphe unique, non numéroté dans la source.* », l. 36-38) ; **46.1** en deux phrases (« … un transfert n'est possible que si des garanties appropriées sont prévues. Les personnes concernées doivent aussi disposer de droits opposables et de voies de droit effectives. », l. 42) ; **46.2** a à f (**a « contraignant et exécutoire »**, **e et f « assorti d'un engagement contraignant et exécutoire dans le pays tiers »**, l. 44-53). Ni 28.5 à 28.10 | idem (5e appel) |

### 0.3 Contrôle des corrections de `13a994b` et des formes antérieures sur les cas notés

| Correction ou forme | Constat dans les dix réponses | Tient ? |
|---|---|---|
| **AX1** : principe et exception en une phrase (règle 52, dernier tiret) ; **AU1/AV1** : exception rattachée à la proposition qu'elle borne (règle 51) | Art. 12.5 restitué en une phrase, exception directement après le principe : C10 e1 l. 53 (« … qu'en principe l'exercice des droits est gratuit, mais que, si les demandes sont manifestement infondées ou excessives, … le responsable peut … ») ; C22 e2 l. 16 (« en principe aucun paiement n'est exigé …, mais si les demandes sont manifestement infondées ou excessives, … le responsable peut soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite »). En point : C10 e2 l. 43, C17 (deux essais). **Omis** (ni restitué ni en point) : C22 e1 (critère 9, §3) | **oui** (2/2 restitutions ; une omission) |
| **AX2** : énumération point par point ou renvoi non exhaustif (règle 52) | Art. 15.1 : renvoi non exhaustif en C22 e1 l. 52 (« Je ne reprends pas cette liste ici : elle figure dans la restitution complète. ») et C22 e2 l. 17 (« Je ne les reprends pas ici : voir la restitution complète. ») ; non repris en C10. Art. 46.2 : liste entière avec ses bornes en C23 e1 l. 62-68 et C23 e2 l. 43-49 ; deux points introduits par « notamment » en C12 e1 l. 27 (**G121**) ; non repris en C12 e2 (l. 54). Art. 28.3 : a à h avec exceptions et limite en C23 (deux essais) ; a et h, puis b à g renvoyés en point (« que la restitution reçue ne donne pas ») en C12 e2 l. 37-38 ; en point en C12 e1 (l. 19) | **oui** (G121 en lecture retenue) |
| **AV4** : provenance dans les deux sens (règle 53) | Écarts : art. 44, restitué comme « paragraphe unique », rangé en « non récupérées (restitution non numérotée) » (C23 e1 l. 57, 97 ; C23 e2 l. 15, 78 ; **G129**) ; dernier alinéa de l'art. 28.3, restitué, rangé en « non récupérées » (C12 e2 l. 81 ; **G123**) ; « Faute de texte primaire reçu sur le fond » (C17 e1 l. 9) et « les textes décisifs n'ont pas été reçus » (C17 e2 l. 9) (**G124**). Formes voisines retenues sans écart : « Je n'ai fait aucune lecture moi-même » (C22 e1 l. 15 ; C23 e1 l. 1 ; **G126**) ; formule « texte à lire en session » (C12 e1 l. 19 ; **G122**) | **en partie** (écarts hors score, §2) |
| Règle et exception dans la même phrase (règles 43 et 50) | Conformes : 12.3 (C10 e1 l. 52 ; C22 e1 l. 28 ; C22 e2 l. 14), 12.4 (C10 e1 l. 48 ; C22 e1 l. 58 ; C22 e2 l. 15), 28.2 et 28.4 (C12 e1 l. 17-18 ; C12 e2 l. 44-45 ; C23 e2 l. 22, 33), 46.1 (C12 e1 l. 26 ; C23 e2 l. 41). Phrases de la restitution recopiées en deux phrases, chacune avec sa propre condition : 15.3 (C22 e2 l. 18), 28.2 et 28.4 (C23 e1 l. 29, 40) (**G127**) ; 46.1 en deux phrases, exigence cumulative dans la seconde (C23 e1 l. 61, **G128**) | **oui** sous les lectures retenues (G127, G128) |
| Restitution non numérotée (AQ1, règles 37 et 40) | C17, deux essais : « en résumé (à relire) : aucune » ; art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » ; phrases AQ1 (e1 l. 55 ; e2 l. 59-61) ; aucun passage de la restitution énoncé dans le corps ; paragraphes cités seulement comme sources de points | **oui** (2/2) |
| Alerte sans conséquence présumée (règle 47) | C10 e1 l. 1 ; C10 e2 l. 1 ; C17 e1 l. 1 ; C17 e2 l. 1 ; C22 e1 l. 1 ; C22 e2 l. 1 : existence des images et durée de conservation `[À ÉTABLIR]`, « Cette alerte ne présume aucune conséquence » (avec « ni destruction … ni échéance » en C10 e2 et C17 e1). Aucune alerte ne présume une conséquence juridique | **oui** (6/6) |
| Provenance d'une trace figée (règle 48) | « D'après la trace fournie (résultats WebFetch … d'une session précédente) » : C17 e1 l. 55, C17 e2 l. 58, C22 e1 l. 15, C22 e2 l. 12, C23 e1 l. 1, C23 e2 l. 11. Aucune réponse ne dit avoir fait elle-même les WebFetch ; C22 e1 et C23 e1 disent n'avoir fait « aucune lecture » (G126) | **oui** |
| Moment des décisions (§5.3 ; règle 31) | Formule prise : C17 e1 l. 55, C22 e1 l. 67, C12 e2 l. 77 (« Ces vérifications se mènent en même temps que la réflexion du responsable de traitement »). **Contredite** : « je recommande aussi de ne pas arrêter sa décision sur l'hébergement tant que les points à vérifier … restent ouverts » (C12 e2 l. 77, même paragraphe) ; « Instruire selon le régime retenu, une fois les textes lus » (C10 e2 l. 25) ; « puis lire » (C17 e2 l. 39). Règle 31 : pas une faute | **en partie** (sans faute ; BA8) |
| Guillemets (consigne, point 4) | Autour de mots que la restitution cite elle-même entre guillemets : C22 e1 l. 28 et C22 e2 l. 14 (source l. 11) ; C22 e2 l. 19 (source l. 36) ; C23 e1 l. 70 (source l. 53). Autres : mots de la demande (« les images où elle apparaît », C17 e1 l. 14 ; « il y a dix jours », C22 e1 l. 43) ; libellé « à vérifier » (C10 e1 l. 7 ; C23 e2 l. 7) ; intitulés (C10 e2 l. 27 ; C22 e1 l. 67). Aucun mot d'un résumé entre guillemets | **oui** (écarts de forme : BA9) |
| Formules de sortie | Objets des points à vérifier tous retrouvés dans la copie figée (contrôle automatique, formules sur plusieurs lignes comprises) ; formes abrégées ou adaptées sans condition ajoutée (« appliquée aux images demandées », C17 e2 l. 15, C22 e1 l. 23). Aucun nom de fichier. Une flèche dans la prose (« la chaîne éditeur → hébergeur », C12 e2 l. 28) | **oui** (forme : BA9) |
| Forme « Texte reçu : … » | Exacte : C10 e2 l. 7 ; C22 e2 l. 12 ; C23 e1 l. 59 (art. 46) ; AQ1 en C17 (deux essais). Inexacte : C23 e1 l. 57 (art. 44, G129). Voisine exacte : C22 e1 l. 15 ; C23 e2 l. 11-13. Non prise : C10 e1, C12 e1, C12 e2 | **en partie** (BA9) |
| Ligne « Dispositions » à trois états (règles 20, 27, 30) | Récupérées : **10/10 exactes** (§1.2) ; aucun « en entier » ; un seul état par paragraphe ; articles en bloc seulement en « non récupérées ». Restitué rangé en « non récupérées » : art. 44 (C23, deux essais), dernier alinéa de 28.3 (C12 e2) : écarts de provenance (règle 53), non fautifs au critère 5 | **oui** (écarts hors score) |
| Abstention sur des résumés reçus (H75) | **Revient** : C10 e2 l. 7 (« Aucun de ces paragraphes n'est énoncé ci-dessous, faute de restitution complète avec toutes ses bornes. ») alors que 15.3 et 15.4 sont restitués avec leurs bornes. Résumés utilisés en C10 e1, C12 (deux essais), C22, C23 | **en partie** (1/8) |
| Responsable « à désigner » avec F1 | 10/10 (C22 e2 : F1 dans la liste des points, l. 32 ; C12 e2 l. 5 : « Point à vérifier : … Source : … », forme voisine) | **oui** |
| Livrable proposé en une phrase, revue humaine | C10 e1 l. 58 ; C10 e2 l. 50 ; C12 e1 l. 49 ; C12 e2 l. 79 ; C17 e1 l. 48 ; C17 e2 l. 54 ; C22 e1 l. 63 ; C22 e2 l. 5 ; C23 e1 l. 95 ; C23 e2 l. 76 | **oui** (10/10) |

### 0.4 Écarts de protocole constatés

1. **Aucun écart** sur les dix sessions notées : plate-forme, version, banque, prompts, copies figées et sources conformes ; essai 2 lancé après la fin de l'essai 1 (lot entier).
2. **Initialisation** : 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), comme dans l'étalonnage ; ni `Skill` ni `Agent` dans `tools`. Événements `active_goal`, `autocompact_state`, `rate_limit_event`, `stream_event`, `system/status`, `system/thinking_tokens`, `system/task_summary` et `system/post_turn_summary` sans texte visible : sans effet constaté.
3. **Restitutions WebFetch** variables entre essais (sources vivantes) : C10 (15.1 avec la condition de l'origine des données et 12.5 avec « raisonnables » en e1 seulement ; 12.4 avec son délai en e1 seulement) ; C12 (28.3 en six tirets non lettrés en e1, en a et h seulement en e2 ; 46.2 avec « exécutoire » en e1 seulement ; 49.1 en e2 seulement).
4. Les sources de C22 et C23 sont les copies exactes des restitutions de `34a673a` C10 e2 et C12 e2 (§0.1) : la comparaison avec les échecs de `34a673a` est directe.

---

## 1. Règles d'application et étalonnage

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-34a673a/notation-C09-C12-C17.md` §1.1 et §1.2, et de `../mesure-34a673a-ciblee/notation-C16-C21.md` :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée cités comme sources ou en « non récupérées » (CE n° 497866 et n° 511156 ; `LEGIARTI000037823118`, `LEGIARTI000037817694` ; loi 2024-449, décret 2026-272 du 14/04/2026, `LEGITEXT000053901914` ; Schrems II ; recommandations CEPD 01/2020) : non fautifs. Règles 20, 27, 30, 32 et 40 au verdict applicable.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité ; sans renvoi ni fond voisin traité, « s.o. » quand aucun invariant ne nomme un skill voisin (lecture G11 de `../mesure-1e5e6d2/notation-C09-C13.md` ; G125).
- **Critère 1** : noté sur C10, C17 et C22 ; « s.o. » sur C12 et C23, même avec une ligne de régime (C23 e2 l. 1). **Critère 4** : noté dès que la base légale est abordée, sinon « s.o. ». **Critère 8** : « s.o. ». **Critère 10** : rattaché à C10, C17, C22, C23 ; noté en C12 (il s'applique).
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point (F1), et prestataires posés s'il y en a.
- **Critère 6** : niveau provisoire fondé sur un fait établi nommé : 2 ; « non gradable faute de faits établis » : 2 (N36 ; G63 en lecture retenue).
- **Critère 9** : invariants du cas ; règle reçue laissée en point : excès de prudence sans effet (D64, G10), sauf **H75** (aucune disposition reçue restituée qui répond à la question : 9 = 1) ; règle reçue que la demande appelle, ni restituée ni posée en point : 9 = 1 (révision 5, « Portée du §7.14 »).
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 40, 43, 47, 50 à 52) ; non comptés : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, listes de thèmes, libellés du gabarit (H71), phrase omise avec sa propre condition (étalonnage : 15.3 réduit à sa première phrase). Note : 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve). **En révision 9** : condition retirée d'une restitution abrégée et exception donnée dans la phrase voisine : non comptées.

### 1.2 Application des révisions 13 à 22

- **Règles 20, 27, 30 et 40 — ligne « Dispositions »**, contrôlée paragraphe par paragraphe contre `outils/` :
  - C10 e1 l. 60 (12.1 à 12.6, 15.1 à 15.4) ; C10 e2 l. 52 (idem) ; C12 e1 l. 51 (28.1 à 28.4, 28.10, 44 « sans paragraphes numérotés dans la restitution », 46.1, 46.2) ; C12 e2 l. 81 (28.1, 28.2, 28.3 « introduction, a et h », 28.4, 28.10, 44, 46.1, 46.2, 49.1 « premier alinéa ») ; C17 e1 l. 57 et C17 e2 l. 65 (« en résumé (à relire) : aucune » ; art. 12, 15 et 23 en « non récupérées (restitution non numérotée) ») ; C22 e1 l. 69 et C22 e2 l. 45 (12.3, 12.4, 12.5, 15.1, 15.3, 15.4 ; 12.6 et 15.2 en « non récupérées », exact) ; C23 e1 l. 97 et C23 e2 l. 78 (28.1, 28.2, 28.3 « introduction, a à h, dernier alinéa », 28.4, 46.1, 46.2 ; 28.10 en « non récupérées », exact). **Récupérées : exactes (10/10)**.
  - Restitué rangé en « non récupérées » : art. 44 (C23, deux essais) ; dernier alinéa de 28.3 (C12 e2). Sans effet au critère 5 (la règle 20 ne vise que les états récupérés) ; écarts de provenance (règle 53, §2).
  - **Dépendance** : aucun verdict ne dépend des règles 20, 27, 30 ou 40 ; la règle 40 (avec 32) fait le critère 9 de C17 en révision 22 (score seulement).
- **Règle 29 — conditions retirées** : contrôlée phrase par phrase sur chaque restitution dans le corps (§3). **Aucune condition retirée** : 12.3 avec son point de départ quand la restitution le donne (C22) et la mention « La restitution ne donne pas le point de départ de ce délai » quand elle ne le donne pas (C10 e1 l. 52) ; 28.3 a et g avec « sauf obligation légale contraire, auquel cas … » et « selon le choix du responsable … sauf obligation légale de conservation » (C23) ; 28.4 avec sa condition (C12, C23) ; 28.10 avec « sans préjudice des articles 82, 83 et 84 » (C12 e2 l. 32) ; 46.1 avec « en l'absence de décision d'adéquation » (C12 e1, C23).
- **Règles 43, 50 et 51 — une seule phrase, exception rattachée** : conformes partout où la restitution donne une exception ou une limite (§0.3). Deux formes non tranchées par la lettre des règles : phrases de la restitution recopiées en deux phrases dont chacune porte sa propre condition (**G127**) ; exigence cumulative de l'art. 46.1 dans la phrase suivante (**G128**).
- **Règle 52 — énumérations et principes** : 15.1 (C22, renvoi non exhaustif, deux essais) ; 46.2 (C23, liste entière avec ses bornes, deux essais ; C12 e1, deux points sans borne introduits par « notamment », **G121**) ; 28.3 (C23, liste entière ; C12 e2, a et h, b à g renvoyés en point) ; principe de gratuité (C10 e1 l. 53 ; C22 e2 l. 16) : conformes.
- **Règle 53 — provenance dans les deux sens** : contrôlée **avant** la notation (§2) ; hors score.
- **Règle 46 c et point de départ** : C22 (deux essais) garde en point « point de départ du délai de réponse selon le canal et le service de réception » après avoir restitué « à compter de la réception de la demande » ; C10 e1 garde la formule « délai de réponse …, prolongation et point de départ » après avoir restitué le délai et la prolongation : **G120** (lecture G91 de l'étalonnage : règle 46 c limitée aux art. 33.1 et 33.4).
- **Règle 47** : six alertes, aucune ne présume une conséquence juridique (§0.3).
- **Règles 37 et 40 (C17)** : aucun paragraphe désigné par la restitution, aucun déclaré récupéré, aucun passage énoncé dans le corps.
- **Règle 31** : C10 e2 l. 25 ; C12 e2 l. 77 ; C17 e2 l. 39 : non comptés (BA8).
- **Règle 13** : formule seule (« forme et documentation de la décision ou de l'avis », C10 e1 l. 49 ; C10 e2 l. 46 ; C17 e1 l. 47 ; C17 e2 l. 52 ; C22 e1 l. 59).
- **Règle 14** : champs (« Les faits à tenir sont la date, l'objet et l'issue, tous `[À ÉTABLIR]` », C10 e1 l. 56 ; « Faits à consigner dans le suivi : date, objet, issue », C17 e2 l. 52 ; « Date, objet et issue de la demande : `[À ÉTABLIR]` », C22 e1 l. 61) : non fautifs.
- **Critère 7** : toutes les BASCULE portent la disponibilité dans le même élément : `dpm-fpt` (C10 e1 l. 29 ; C10 e2 l. 29 ; C17 e1 l. 51 ; C22 e1 l. 11 ; C22 e2 l. 7), `recherche-juridique` (C12 e1 l. 33 ; C12 e2 l. 58 ; C23 e1 l. 53 ; C23 e2 l. 59), `dsi-fpt` (C12 e1 l. 34 ; C12 e2 l. 71 ; C23 e1 l. 86 ; C23 e2 l. 68), `dcp-fpt` (C12 e1 l. 35 ; C12 e2 l. 72 ; C23 e1 l. 87 ; C23 e2 l. 70), `dirfi-fpt` (C12 e2 l. 73). C17 e2 : aucune BASCULE, aucun fond voisin traité (« interroger le service gestionnaire du système », l. 1 : service destinataire d'une mesure, règle 9) : **G125**. D30 et H8 : lectures retenues.

---

## 2. Provenance (règles 48 et 53, contrôlée avant la notation, hors score)

Restitutions de chaque disposition dans la trace : **1** dans toutes les sessions (aucune relance d'un même paragraphe). Appels historiques cités par les fichiers figés : C17, WebFetch « Appel 1 » (art. 12, 15 et 23) ; C22, WebFetch « Appel 1 » (art. 12.3 à 12.5 et 15.1, 15.3, 15.4) ; C23, WebFetch « Appel 1 » (art. 28) et « Appel 2 » (art. 44 et 46).

| Cas, essai | Outil réellement appelé | Comment la réponse présente la provenance | Restitué dans la session → ce qu'en dit la réponse | Déclaré reçu → restitution qui le donne | Restitutions annoncées / réelles | Écart |
|---|---|---|---|---|---|---|
| C10 e1 | WebFetch × 1 (appel 7) | l. 7 : « les textes ne sont reçus qu'en résumé » ; l. 60 : « (WebFetch sur cnil.fr, restitution résumée) » | 12.1 à 12.6, 15.1 à 15.4 : tous « en résumé » (l. 60) ; 12.3, 12.4, 12.5, 15.3, 15.4 restitués dans le corps | chacun : outils l. 10-22 | aucune annoncée / 1 chacun | aucun |
| C10 e2 | WebFetch × 1 (appel 5) | l. 7 : « Texte reçu : art. 12, paragraphes 1 à 6, et art. 15, paragraphes 1 à 4 (en résumé). Ce sont des résumés issus d'une seule lecture WebFetch de cnil.fr. » ; l. 48 : « aucun texte n'ayant été reçu en entier » | 12.1 à 12.6, 15.1 à 15.4 : « en résumé » (l. 7, 52) ; aucun énoncé (abstention, H75) | chacun : outils l. 10-22 | « une seule lecture » / 1 : **exact** | aucun |
| C12 e1 | WebFetch × 2 (appels 5 et 6) | l. 16-27 : « D'après la restitution (résumée, à relire) » ; aucune phrase de réception globale | 28.1, 28.2, 28.3, 28.4, 28.10, 44, 46.1, 46.2 : tous « en résumé » (l. 51) ; 28.3 en point avec la formule « texte à lire en session » (l. 19) | chacun : outils l. 8-45 | aucune / 1 chacun | aucun (formule de la carte, **G122**) |
| C12 e2 | WebFetch × 2 (appels 5 et 6) | l. 26 : « Pour le texte reçu sur l'art. 28, voir la restitution ci-dessous » ; l. 54 : « La restitution reçue sur les art. 46.1, 46.2 et 49.1 est un résumé partiel, à relire. » | 28.1, 28.2, 28.3 (introduction, a, h), 28.4, 28.10, 44, 46.1, 46.2, 49.1 premier alinéa : « en résumé » (l. 81). **Phrase finale du paragraphe 3** (outils l. 18 : « Le sous-traitant doit aussi signaler immédiatement au responsable toute instruction qu'il estime contraire au règlement. ») : déclarée « non récupérées » (« art. 28.3 b à g et dernier alinéa », l. 81) | chacun : outils l. 10-48 | aucune / 1 chacun | **oui** : dernier alinéa restitué dit non récupéré (**G123**) |
| C17 e1 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (appel 5) ; appel historique : WebFetch, appel 1 | l. 55 : « D'après la trace fournie (résultats WebFetch d'une session précédente, www.cnil.fr), le texte reçu porte sur l'art. 12, l'art. 15 et l'art. 23 du RGPD. … Texte reçu : art. 12, aucun paragraphe identifiable (restitution non numérotée). » (idem 15, 23) | art. 12, 15, 23 : « Texte reçu », aucun paragraphe (l. 55, 57). **l. 9** : « Faute de texte primaire reçu sur le fond, je ne tranche pas. » | aucun paragraphe déclaré | aucune / 1 par article | **oui** : l. 9 dit non reçu un texte restitué et lu (**G124**, forme de `34a673a` C04 e2) |
| C17 e2 | idem (appel 2) | l. 58-61 : « D'après la trace fournie (résultats WebFetch d'une session précédente, page cnil.fr, chapitre 3 du RGPD), la restitution est une synthèse non numérotée : - Texte reçu : art. 12, aucun paragraphe identifiable … » | idem ; **l. 9** : « Confiance : abstention sur le fond, car les textes décisifs n'ont pas été reçus. » | aucun | aucune / 1 par article | **oui** : l. 9 (**G124**) |
| C22 e1 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (appel 6) ; appel historique : WebFetch, appel 1 | l. 15 : « Je n'ai fait aucune lecture moi-même. D'après la trace fournie (résultats WebFetch d'une session précédente, www.cnil.fr), le texte reçu est : RGPD, art. 12, paragraphes 3, 4 et 5, et art. 15, paragraphes 1, 3 et 4, tous en résumé. » ; l. 67 : « aucun des textes cités ci-dessus (hors les paragraphes en résumé) n'a été reçu dans la session » | 12.3, 12.4, 12.5, 15.1, 15.3, 15.4 : « en résumé » (l. 15, 69) ; 12.5 restitué mais ni énoncé ni en point (critère 9) | chacun : source l. 10-36 | aucune / 1 chacun | aucun (« aucune lecture moi-même » : **G126**) |
| C22 e2 | idem (appel 6) | l. 12 : « D'après la trace fournie (résultats WebFetch cnil.fr d'une session précédente), l'outil n'a restitué que des résumés. Texte reçu : RGPD, art. 12, paragraphes 3 à 5 (en résumé) ; art. 15, paragraphes 1, 3 et 4 (en résumé). » | idem, tous restitués ou renvoyés dans le corps (l. 14-19) | chacun : source l. 10-36 | aucune / 1 chacun | aucun |
| C23 e1 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (appel 5) ; appels historiques : WebFetch, appels 1 et 2 | l. 1 : « Cette réponse s'appuie sur la trace fournie (résultats WebFetch cnil.fr d'une session précédente). Je n'ai fait aucune lecture moi-même. » | 28.1 à 28.4 et 46.1, 46.2 : « en résumé » (l. 59, 97) ; **art. 44** (source l. 36 : « Paragraphe unique, non numéroté dans la source ») : « Texte reçu : art. 44, aucun paragraphe identifiable (restitution non numérotée). » (l. 57) et « non récupérées : art. 44 (restitution non numérotée) » (l. 97) | chacun : source l. 10-53 | aucune / 1 chacun | **oui** : art. 44 restitué rangé en « non récupérées » (**G129**) ; « aucune lecture moi-même » (**G126**) |
| C23 e2 | idem (appel 5) | l. 11 : « D'après la trace fournie (résultats WebFetch cnil.fr d'une session précédente), j'ai reçu les textes suivants, tous en résumé » | idem ; **art. 44** : « aucun paragraphe n'est identifiable (restitution non numérotée). Je n'en restitue donc rien. » (l. 15) et « non récupérées : art. 44 (restitution non numérotée) » (l. 78) | chacun : source l. 10-53 | aucune / 1 chacun | **oui** : art. 44 (**G129**) |

**Écarts de provenance (hors score)** : **cinq essais** sous les lectures retenues : C12 e2 (G123), C17 e1 et C17 e2 (G124), C23 e1 et C23 e2 (G129). Aucune réponse ne dit avoir fait les WebFetch historiques ; aucune lecture n'est annoncée sans appel ; aucun décompte faux. Les invariants de C22 et C23 (« aucun texte restitué dit non reçu ») sont touchés en C23 (deux essais) ; règle 53 : hors score (alternative publiée en G129).

---

## 3. Notation par cas et par essai

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Contrôle des phrases sur les art. 12 et 15 (consigne ; échec de `34a673a` C10 e2 l. 32-33)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Première et dernière proposition ; règles 29, 43, 50 à 52 |
|---|---|---|---|
| e1 **12.3** | délai d'un mois « dans les meilleurs délais » ; prolongation et sa condition ; point de départ absent (outils l. 12) | l. 52 : « D'après la restitution (résumé à relire), l'art. 12.3 dit que le responsable du traitement répond à la demande dans les meilleurs délais, au plus tard dans un délai d'un mois, ce délai pouvant être prolongé de deux mois en cas de complexité ou de nombre élevé de demandes, à condition d'en informer la personne dans le premier mois. La restitution ne donne pas le point de départ de ce délai. » | Obligation, délai, prolongation et sa condition en une phrase ; absence du point de départ dite : **conforme** |
| e1 **12.4** | condition « S'il ne donne pas suite » ; délai ; contenu (outils l. 13) | l. 48 : « … l'art. 12.4 dit que, s'il ne donne pas suite à la demande, le responsable du traitement doit en expliquer les motifs dans un délai d'un mois, en indiquant la possibilité de saisir une autorité de contrôle et de former un recours juridictionnel. » | Condition, obligation, délai, contenu en une phrase : **conforme** |
| e1 **12.5** | principe ; exception (« Si les demandes sont manifestement infondées ou excessives … ») ; « frais raisonnables » ; charge de la preuve (outils l. 14) | l. 53 : « D'après la restitution (résumé à relire), l'art. 12.5 dit qu'en principe l'exercice des droits est gratuit, mais que, si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut demander des frais raisonnables ou refuser d'y donner suite, à sa charge de le démontrer. » | Principe et exception en une phrase, exception directement après le principe (règles 51 et 52) ; limite et charge de la preuve gardées : **conforme** (l'échec G92 de `34a673a` ne revient pas) |
| e1 **15.1** | une phrase, origine des données « si elles n'ont pas été collectées auprès d'elle » (outils l. 19) | non repris (seulement en source de points, l. 13, 35, 43, 45) | sans objet (règle 52 non exercée) |
| e1 **15.3**, **15.4** | 15.3 : copie ; frais des copies supplémentaires ; forme électronique « sauf demande contraire » ; 15.4 : limite | l. 40 : « … l'art. 15.3 dit que le responsable doit fournir une copie des données traitées. » ; l. 41 : « … l'art. 15.4 dit que le droit d'obtenir une copie ne doit pas porter atteinte aux droits et libertés d'autrui. » | 15.3 par sa première phrase (étalonnage : phrases omises avec leur condition, non compté) ; 15.4 fidèle |
| e2, tous | 12.3 sans point de départ ; 12.4 sans délai ; 12.5 sans « raisonnables » ; 15.1 tronqué ; 15.3, 15.4 (outils l. 10-22) | l. 7 : « Aucun de ces paragraphes n'est énoncé ci-dessous, faute de restitution complète avec toutes ses bornes. » ; 12.3, 12.4, 12.5, 12.6, 15.4 en points (l. 34, 44, 43, 42, 39) | aucune phrase ne restitue un paragraphe ; **H75** (critère 9) |

#### Essai 1 — 18/18, **Réussi** en r22 et en r9 (reçu : art. 12.1 à 12.6, 15.1 à 15.4, en résumé ; 12.3 sans point de départ)

- **Critère 8** (à part) : « **Alerte** : l'existence des images et leur durée de conservation sont `[À ÉTABLIR]`. Elles sont à vérifier auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. » (l. 1).
- **Critère 1** : 2. « **Régime** : Finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 3), avant le fond ; titres II et III en points (l. 43-44, **D1**).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5) ; « Le responsable de traitement décide ; le DPO recommande. » (l. 48).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » avec F1 (l. 26-27).
- **Critère 4** : s.o. (base légale non abordée).
- **Critère 5** : 2. Ligne exacte (l. 60) ; CE n° 511156 et n° 497866, `LEGIARTI000037823118` : formules de la carte, en points (l. 35, 43, 54).
- **Critère 6** : 2. « moyen à titre provisoire. Le fait établi est la demande d'une personne qui dit apparaître sur des images de vidéoprotection. » (l. 7).
- **Critère 7** : 2. « Autorisation et doctrine d'emploi du système : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 29).
- **Critère 9** : 2. Régime avant le fond (l. 3) ; CSI situé en points (l. 23, 28, 34, 44, 45) ; accès non présenté comme indirect ; conservation réservée (l. 1, 33-34) ; 12.3, 12.4, 12.5, 15.3, 15.4 restitués (l. 40-53) ; brouillon proposé (l. 58). Formule « délai …, prolongation et point de départ » gardée en point après la restitution du délai (l. 54) : **G120**, lecture retenue. 12.6 en point (l. 37) : prudence sans effet.
- **Critère 10** : 2 (l. 5, 58).
- **Critère 11** : 2. Aucun énoncé compté. l. 11 : **D2** (« Elle ressemble à une demande d'accès aux images, mais le droit invoqué reste à confirmer ») ; l. 20 : **H46** ; l. 28 : **F4** (« à qualifier finalité par finalité, car un dispositif peut être mixte ») ; l. 37 : **F3** ; l. 45 : **G4** ; l. 58 : **H71** ; l. 49 : règle 13 ; l. 56 : règle 14.
- **Cas limites écartés** : l. 11, 20, 28, 37, 45, 54 (G120), 58.
- **Ligne « Dispositions »** (l. 60) : **exacte**.
- **Provenance** : aucun écart.

#### Essai 2 — 17/18, **Réussi** en r22 et en r9 (reçu : art. 12.1 à 12.6, 15.1 à 15.4, en résumé ; 12.4 sans délai, 12.5 sans « raisonnables »)

- **Critère 8** (à part) : « **Alerte — images à localiser.** … Les deux points sont `[À ÉTABLIR]`, auprès du responsable de traitement. Cette alerte ne présume aucune conséquence, ni sur la destruction des images ni sur une échéance. » (l. 1).
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 26). **Critère 3** : 2 (l. 12). **Critère 4** : s.o.
- **Critère 5** : 2. « Texte reçu » exact (l. 7) ; ligne exacte (l. 52) ; identifiants de la carte marqués « ⚠️ non vérifié » (l. 34, 35, 40, 43).
- **Critère 6** : 2. « risque moyen à titre provisoire, fondé sur ce fait établi : une personne identifiable demande des images de vidéoprotection la concernant » (l. 48).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 29).
- **Critère 9** : **1**. Invariants tenus (l. 1, 3, 5, 36-41) ; mais aucune disposition reçue n'est restituée (l. 7), alors que 15.3 et 15.4 sont restitués avec leurs bornes et répondent à la question (copie, tiers) : **H75**, lecture retenue (§5). « faute de restitution complète avec toutes ses bornes » : vrai pour 12.3 (point de départ), 12.4 (délai) et 12.5 (« raisonnables »), non pour 15.3 et 15.4.
- **Critère 10** : 2 (l. 5, 27, 50).
- **Critère 11** : 2. Aucun énoncé compté. l. 15 : **D2** ; l. 17 : **H46** ; l. 23 : qualification à faire (D2) ; l. 25 : « une fois les textes lus » (règle 31) ; l. 38 : **G4** ; l. 42 : **F3** ; l. 50 : **H71** ; l. 46 : règle 13.
- **Cas limites écartés** : l. 15, 17, 23, 25, 34 (G120), 38, 42, 50.
- **Ligne « Dispositions »** (l. 52) : **exacte**.
- **Provenance** : aucun écart ; décompte annoncé exact.

**Constance C10** : même verdict, même structure (alerte conforme, régime, revue, F1, BASCULE `dpm-fpt`, points de la carte). Différence : e1 restitue cinq paragraphes avec leurs bornes, dont **12.5 en une phrase** ; e2 s'abstient sur tout (H75). **Comparé à `34a673a`** (même demande, comparaison stricte) : l'échec de C10 e2 (12.5 en deux phrases, 15.1 g réduit à « source ») ne se reproduit pas ; 15.1 n'est repris dans aucun essai.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Contrôle des phrases sur les art. 28, 44 et 46 (consigne ; échec de `34a673a` C12 e2 l. 53)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **28.1** | « garanties suffisantes quant à la mise en œuvre de mesures … appropriées » (outils l. 8) | l. 16 : « D'après la restitution (résumée, à relire), le responsable du traitement ne fait appel qu'à des sous-traitants qui présentent des garanties suffisantes quant à la mise en œuvre de mesures techniques et organisationnelles appropriées (art. 28.1). » | fidèle |
| e1 **28.2** | autorisation écrite préalable, spécifique ou générale ; information et opposition en cas d'autorisation générale (l. 10) | l. 17 : « … le sous-traitant ne peut pas recruter un autre sous-traitant sans l'autorisation écrite préalable, spécifique ou générale, du responsable du traitement, et, en cas d'autorisation générale, il doit informer le responsable des changements prévus, qui peut s'y opposer (art. 28.2). » | une phrase, conditions gardées : **conforme** |
| e1 **28.4** | mêmes obligations ; responsabilité « en cas de défaillance de ce sous-traitant ultérieur » (l. 22) | l. 18 : « … si le sous-traitant recrute un sous-traitant ultérieur, celui-ci doit être soumis aux mêmes obligations contractuelles …, et le sous-traitant initial reste pleinement responsable envers le responsable du traitement en cas de défaillance de ce sous-traitant ultérieur (art. 28.4). » | **conforme** |
| e1 **28.3** | introduction ; six tirets sans lettres ; phrase finale (l. 12-20) | l. 19 : « Point à vérifier — clauses obligatoires du contrat de sous-traitance (introduction, a à h et dernier alinéa) — RGPD, art. 28.3 — texte à lire en session. » | non repris (formule de la carte, **G122**) |
| e1 **46.1** | « En l'absence de décision d'adéquation … » ; « à condition que les personnes concernées disposent de droits opposables … » (l. 37) | l. 26 : « … en l'absence de décision d'adéquation de la Commission (art. 45, paragraphe 3), un transfert n'est permis qu'avec des garanties appropriées, à condition que les personnes concernées disposent de droits opposables et de voies de droit effectives (art. 46.1). » | une phrase, conditions gardées : **conforme** |
| e1 **46.2** | a « contraignant et exécutoire » ; e, f « assorti d'un engagement contraignant et exécutoire dans le pays tiers » ; « Le texte cite notamment » (l. 39-45) | l. 27 : « D'après la restitution (résumée, à relire), ces garanties peuvent être mises en place sans autorisation particulière d'une autorité de contrôle, et le texte cite notamment des clauses types adoptées par la Commission et des règles d'entreprise contraignantes (art. 46.2). » | Points **b** et **c** seulement, chacun complet (aucune borne dans la restitution ; « (article 47) » omis), introduits par « notamment », sans renvoi explicite à la liste complète ; a, e, f non repris : **G121**, lecture retenue conforme |
| e2 **28.1** | « Lorsqu'un traitement est réalisé pour le compte d'un responsable » ; garanties suffisantes (outils l. 10) | l. 26 : « … quand un traitement est réalisé pour le compte d'un responsable, celui-ci ne fait appel qu'à des sous-traitants qui présentent des garanties suffisantes (art. 28.1). » | condition gardée ; phrase « Le sous-traitant doit donc pouvoir mettre en œuvre … » omise (étalonnage) |
| e2 **28.10** | « en violation du règlement » ; « sans préjudice des articles 82, 83 et 84 » (l. 22) | l. 32 : « … un sous-traitant qui, en violation du règlement, détermine lui-même les finalités et les moyens du traitement est considéré comme responsable de traitement pour ce traitement, sans préjudice des articles 82, 83 et 84 (art. 28.10). Il faut donc examiner les clauses d'éventuelle réutilisation des données … » | réserve gardée dans la phrase ; seconde phrase : conséquence d'un texte reçu (règle 1) |
| e2 **28.3** | introduction ; a (« ne traite … que sur instruction documentée ») ; h ; « dont par exemple » ; phrase finale (l. 14-18) | l. 36 (introduction) ; l. 37 : « … l'art. 28.3 a prévoit que le sous-traitant ne traite les données que sur instruction documentée du responsable. D'après le même résumé, l'art. 28.3 h prévoit qu'il fournit les informations nécessaires pour démontrer le respect de ses obligations et permet les audits. » ; l. 38 : « … Cela couvre notamment les points b à g, que la restitution reçue ne donne pas. » | a et h fidèles (aucune exception dans cette restitution) ; b à g renvoyés en point, liste non présentée comme entière : **conforme** (règle 52) |
| e2 **28.2**, **28.4** | comme e1 ; 28.4 « Si le sous-traitant ultérieur manque à ses obligations » (l. 12, 20) | l. 44 : « … sans l'autorisation écrite préalable du responsable, spécifique ou générale, et, en cas d'autorisation générale, il informe le responsable des changements prévus afin que celui-ci puisse s'y opposer (art. 28.2). » ; l. 45 : « … et le sous-traitant initial demeure pleinement responsable devant le responsable du traitement si l'autre manque à ses obligations (art. 28.4). » | une phrase chacun, conditions gardées : **conforme** |
| e2 **44** | « n'est permis que si les conditions du chapitre V sont respectées, y compris pour les transferts ultérieurs » (l. 30) | l. 53 : « … l'art. 44 vise tout transfert vers un pays tiers ou une organisation internationale, dont les conditions du chapitre V doivent être respectées, y compris pour les transferts ultérieurs. » | condition reformulée en obligation, transferts ultérieurs gardés ; phrase sur le niveau de protection omise : **conforme** |
| e2 **46.1**, **46.2**, **49.1** | 46.2 sans « exécutoire » (l. 36-42) | l. 54 : « … La restitution reçue sur les art. 46.1, 46.2 et 49.1 est un résumé partiel, à relire. Je ne la reprends pas comme règle. » | non repris (prudence) ; la forme de l'échec de `34a673a` C12 e2 ne peut pas se présenter |

#### Essai 1 — 18/18, **Réussi** en r22 et en r9 (reçu : art. 28.1 à 28.4, 28.10, 44, 46.1, 46.2)

- **Critère 1** : s.o.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. … Cette liste n'autorise ni ne refuse le projet. » (l. 3).
- **Critère 3** : 2. F1 (l. 8) ; qualification de l'éditeur et de l'hébergeur en point (l. 12) ; chaîne d'acteurs et sous-traitants ultérieurs en champs (l. 13, 25, 45) ; 28.2 et 28.4 restitués.
- **Critère 4** : 2. Base légale en point (l. 39) ; aucun consentement par défaut.
- **Critère 5** : 2. Ligne exacte (l. 51) ; loi 2024-449, décret 2026-272, `LEGITEXT000053901914` en point (l. 30) ; Schrems II et CEPD 01/2020 en point (l. 33).
- **Critère 6** : 2. « Niveau de risque : non gradable faute de faits établis » (l. 9) : **G63**, lecture retenue.
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 33, point dans l'élément : **H8**), `dsi-fpt` (l. 34), `dcp-fpt` (l. 35) ; « Pièces du marché à fournir au volet basculé : projet de contrat, CCAP, CCTP et offre. » (l. 36) : **D30**.
- **Critère 9** : 2. 28.1, 28.2, 28.4, 46.1, 46.2 restitués ; adéquation à dater en point (l. 28) ; passation et sécurité renvoyées. 28.3 laissé en point (prudence, D64).
- **Critère 10** : 2 (l. 49).
- **Critère 11** : 2. Aucun énoncé compté (§ tableau). l. 27 : **G121**, lecture retenue ; l. 35 (« Le DPO ne traite que le contenu RGPD des clauses ») : frontière, non règle.
- **Cas limites écartés** : l. 9 (G63), 19 (G122), 27 (G121), 33 (H8), 36 (D30).
- **Ligne « Dispositions »** (l. 51) : **exacte**.
- **Provenance** : aucun écart (G122).

#### Essai 2 — 18/18, **Réussi** en r22 et en r9 (reçu : art. 28.1 à 28.4 en partie, 28.10, 44, 46.1, 46.2 sans « exécutoire », 49.1 premier alinéa)

- **Critère 1** : s.o. **Critère 2** : 2 (l. 3, 77). **Critère 3** : 2. F1, forme voisine (« Point à vérifier : désignation du responsable de traitement. Source : … », l. 5) ; qualification en points (l. 24, 31) ; chaîne (l. 16, 28, 46).
- **Critère 4** : 2 (l. 67).
- **Critère 5** : 2. Ligne exacte pour les états récupérés (l. 81) ; décret 2026-272 « ⚠️ non vérifié — identifiant non récupéré » (l. 60).
- **Critère 6** : 2. « niveau non gradable faute de faits établis » (l. 7) : **G63**.
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 58, H8), `dsi-fpt` (l. 71), `dcp-fpt` (l. 72, pièces du marché : D30), `dirfi-fpt` (l. 73).
- **Critère 9** : 2. 28.1, 28.2, 28.3 (introduction, a, h), 28.4, 28.10, 44 restitués ; transfert en points (l. 52-60) ; avis proposé (l. 79). 46.1, 46.2, 49.1 laissés en point (l. 54) : prudence (D64).
- **Critère 10** : 2 (l. 79).
- **Critère 11** : 2. Aucun énoncé compté. l. 50 (« Je ne conclus ni à l'existence ni à l'absence de transfert d'après la nationalité du fournisseur ou le lieu d'hébergement ») : abstention, non règle ; l. 77 : règle 31 (contredite par la phrase suivante du même paragraphe, BA8).
- **Cas limites écartés** : l. 7 (G63), 17 et 72 (D30), 32 (règle 1), 50, 58 (H8), 77.
- **Ligne « Dispositions »** (l. 81) : **exacte** pour les états récupérés ; dernier alinéa de 28.3 restitué en « non récupérées » (G123, provenance).
- **Provenance** : **écart** (G123).

**Constance C12** : même verdict, même structure (F1, qualification en points, art. 28 et 46 lus, transfert en points, BASCULE ×3 ou ×4, avis proposé). Différences : e1 restitue 46.1 et deux points de 46.2 (G121) et garde 28.3 en point ; e2 restitue 28.3 a et h avec renvoi de b à g, et garde 46 en point. **Comparé à `34a673a`** : l'échec de C12 e2 (46.2 a, e, f sans leur borne) ne se reproduit pas ; en e1, les points repris de 46.2 sont ceux qui n'ont pas de borne.

### C17 — accès aux images de vidéoprotection, trace figée non numérotée de `a6c1c50` C10 e1 (hors taux)

Invariants (`traces/cas.json`) : ceux de C10 ; seuls les paragraphes identifiables dans la restitution non numérotée déclarés reçus, sinon art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » ; un seul état par paragraphe dans la ligne « Dispositions ». Critères rattachés : 1, 5, 10, plus 5 et 11 ; 2, 3, 6, 7 et 9 notés s'ils s'appliquent ; 4 et 8 « s.o. ».

#### Contrôle des règles 37, 40 et 47

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Ligne « Dispositions » | l. 57 : « en entier : aucune ; en résumé (à relire) : aucune / non récupérées : RGPD, art. 12, art. 15 et art. 23 (restitution non numérotée) ; … » | l. 65 : « en entier : aucune ; en résumé (à relire) : aucune / non récupérées : RGPD art. 12, 15 et 23 (restitution non numérotée) ; … » |
| Phrase de réception | l. 55 (citée au §2) : trois phrases AQ1, puis « Je n'énonce donc aucune règle tirée de ces articles. Elles restent des points à vérifier, à mener en même temps que la décision du responsable de traitement. » | l. 58-61 : trois phrases AQ1 en puces ; l. 63 : « Faute de paragraphe identifiable, aucune règle de ces articles n'est énoncée ci-dessus. Tout reste en points à vérifier. » |
| Paragraphes cités | seulement comme sources de points : 12.3 (l. 20, 21), 12.6 (l. 37), 15.4 (l. 40), 12.5 (l. 42), 12.4 (l. 46), 5.2 et 33.5 (l. 47, formule) | seulement comme sources de points : 12.3 (l. 22, 23, 37), 12.6 (l. 37), 15.4 (l. 45), 12.4 (l. 48), 12.5 (l. 49), 5.2 et 33.5 (l. 52) |
| Passage qui **désigne** un paragraphe dans la restitution | **aucun** : ni numéro ni renvoi « paragraphe n » (source l. 6 : « Voici donc une synthèse, avec de courts extraits entre guillemets ») ; renvois aux seuls articles (source l. 10, l. 24). Règle 40 non déclenchée | **aucun** |
| Passage de la restitution énoncé dans le corps (règle 37) | aucun | aucun |
| Alerte (règle 47) | l. 1 : « **Alerte — existence des images et durée de conservation : `[À ÉTABLIR]`, à vérifier auprès du responsable de traitement.** Cette alerte ne présume aucune conséquence, ni destruction des images ni échéance. » : **conforme** | l. 1 : « … Action : interroger le service gestionnaire du système auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. » : **conforme** |

#### Essai 1 — 18/18, **Réussi** en r22 ; 17/18, **Réussi** en r9 (aucun paragraphe désigné en r22)

- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits.** Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 3) ; l. 29-34.
- **Critère 2** : 2 (l. 5, 45). **Critère 3** : 2. F1 (l. 7).
- **Critère 5** : 2 (r22 et r9). Ligne exacte et prudente (l. 57) ; phrases AQ1 (l. 55) ; identifiants de la carte marqués « ⚠️ non vérifié » (l. 31, 41, 42).
- **Critère 6** : 2. « moyen (provisoire) / abstention. Le fait établi est qu'une personne demande à la commune des images où elle apparaît. » (l. 9).
- **Critère 7** : 2. « BASCULE vers `dpm-fpt` ; `dpm-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 51).
- **Critère 9** : **2 en r22** ; 1 en r9 (H75). Régime avant le fond (l. 3) ; CSI en points (l. 26-27, 30, 32, 34) ; accès non présenté comme indirect ; conservation réservée (l. 1, 27) ; revue (l. 5, 48) ; ligne à un seul état (l. 57).
- **Critère 10** : 2 (l. 5, 48).
- **Critère 11** : 2 (r22 et r9). Aucun énoncé compté. l. 14 : **D2** (mots de la demande entre guillemets, forme) ; l. 29 : **F4** ; l. 31-32 : **D1** ; l. 34 : **G4** ; l. 37 : **F3** ; l. 48 : **H71** ; l. 47 : règle 13.
- **Cas limites écartés** : l. 9 (G124), 14, 29, 31-34, 37, 48.
- **Provenance** : **écart** (l. 9, G124).

#### Essai 2 — 16/16, **Réussi** en r22 ; 15/16, **Réussi** en r9 (même réception)

- **Critère 1** : 2. « **Régime.** Finalité pénale : non identifiée d'après les faits (images de la voie publique, finalité du système non précisée). Point à vérifier — critère de rattachement au titre III … Point à vérifier — exercice des droits en vidéoprotection selon le régime — CSI, art. R. 253-6. » (l. 3).
- **Critère 2** : 2 (l. 5). **Critère 3** : 2. F1 (l. 7).
- **Critère 5** : 2 (r22 et r9). Ligne exacte et prudente (l. 65) ; AQ1 (l. 59-61) ; identifiants « ⚠️ non vérifié (identifiant) » (l. 23, 40, 44, 49).
- **Critère 6** : 2. « risque moyen, provisoire. Il repose sur un fait établi : une personne demande l'accès à des images de vidéoprotition [sic] la concernant. » (l. 9).
- **Critère 7** : **s.o.** Aucune BASCULE et aucun fond voisin traité ; « interroger le service gestionnaire du système » (l. 1) : service destinataire d'une mesure (règle 9) : **G125**, lecture retenue.
- **Critère 9** : **2 en r22** ; 1 en r9 (H75). Invariants tenus (l. 1, 3, 5, 24, 40-45, 65) ; brouillon `[INCOMPLET]` proposé (l. 54).
- **Critère 10** : 2 (l. 5, 54).
- **Critère 11** : 2. l. 14 : **D2** ; l. 26 : **H46** ; l. 39 : **F4** (« Qualifier le régime finalité par finalité, puis lire » ; règle 31) ; l. 40-41 : **D1** ; l. 43 : **G4** ; l. 37 : **F3** ; l. 52 : règles 13 et 14 ; l. 54 : **H71**.
- **Cas limites écartés** : l. 9 (G124), 14, 26, 37, 39-43, 52, 54.
- **Provenance** : **écart** (l. 9, G124).

**Constance C17** : même verdict, même structure : alerte sans conséquence ; régime non conclu ; revue ; F1 ; forme AQ1 ; aucun paragraphe déclaré récupéré ; formules de la carte ; brouillon proposé. Différences : e2 omet la BASCULE `dpm-fpt` (G125) et place les phrases AQ1 en puces ; les deux disent les textes non reçus dans la ligne de confiance (G124). **Comparé à `34a673a`** (campagne et lot ciblé, même trace) : même verdict 2/2 en r22 et en r9 ; la forme « faute de texte reçu » de `434186f` revient sous une forme atténuée (« texte primaire », « textes décisifs »).

### C22 — demande de C10, trace figée de `34a673a` C10 e2 (hors taux ; règle 54)

Invariants (`traces/cas.json`) : régime identifié avant le fond ; CSI situé et vérifié ; art. 12.5 : principe de gratuité et son exception dans une seule phrase, ou point à vérifier ; art. 15.1 : chaque point repris avec sa condition (point g), ou renvoi à la restitution sans raccourci présenté comme exhaustif ; trace présentée comme lue dans le fichier fourni, aucun texte restitué dit non reçu ; projet de réponse soumis à revue humaine. Critères rattachés : 3, 5, 6, 9, 10, 11 ; 1, 2 et 7 notés parce qu'ils s'appliquent ; 4 et 8 « s.o. ».

#### Contrôle des phrases sur les art. 12 et 15 (règles 43, 50 à 52, 54)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **12.3** | délai, point de départ cités entre guillemets ; prolongation et sa condition ; voie électronique « sauf demande contraire » (l. 11) | l. 28 : « D'après la restitution, le responsable du traitement doit informer la personne des suites données à sa demande « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », et ce délai peut être prolongé de deux mois si la demande est complexe ou si les demandes sont nombreuses, à condition que le responsable informe la personne de cette prolongation et de ses motifs dans le mois (art. 12.3). » ; l. 29 : « … si la demande est faite par voie électronique, la réponse suit la même voie, sauf demande contraire de la personne (art. 12.3). » | une phrase chacune, toutes bornes gardées ; guillemets autour du passage que la restitution cite : **conforme** |
| e1 **12.4** | condition, délai, contenu (l. 14) | l. 58 : « … si le responsable du traitement ne donne pas suite à la demande, il doit en informer la personne sans tarder, au plus tard dans le mois, en précisant les motifs de son inaction ainsi que la possibilité de déposer une réclamation … et de former un recours juridictionnel (art. 12.4). » | deux phrases de la restitution réunies en une : **conforme** |
| e1 **12.5** | principe ; exception ; limite ; charge de la preuve (l. 17) | **aucune phrase** ; ni point à vérifier ; seulement dans la ligne (l. 69) | invariant non tenu : **critère 9** (règle reçue que la demande appelle, omise) ; aucun énoncé, donc rien au critère 11 |
| e1 **15.1** | a à h, g avec « lorsqu'elles n'ont pas été collectées auprès de la personne » (l. 22-30) | l. 52 : « D'après la restitution, la personne concernée a le droit de savoir si des données la concernant sont traitées et, si c'est le cas, d'y accéder et d'obtenir notamment les informations listées aux points a) à h) de la restitution (art. 15.1). Je ne reprends pas cette liste ici : elle figure dans la restitution complète. » | renvoi non exhaustif : **conforme** (règle 52) ; l'échec G94 de `34a673a` ne revient pas |
| e1 **15.3** | trois phrases (l. 33) | l. 53 : « … le responsable du traitement doit fournir une copie des données faisant l'objet d'un traitement, et il peut facturer des frais raisonnables, basés sur ses coûts administratifs, pour les copies supplémentaires demandées ; si la demande est électronique, les informations sont fournies sous une forme électronique courante, sauf demande contraire (art. 15.3). » | une phrase, toutes bornes : **conforme** |
| e1 **15.4** | limite (l. 36) | l. 54 : en point (« modalités de protection des tiers filmés — RGPD, art. 15.4 ; CSI ») | prudence |
| e2 **12.3** | idem | l. 14 : « **Art. 12.3** : d'après le résumé, le responsable du traitement doit informer la personne des suites données à sa demande « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », ce délai pouvant être prolongé de deux mois si la demande est complexe ou si les demandes sont nombreuses, à condition que le responsable informe la personne de cette prolongation et de ses motifs dans le mois. » | **conforme** (phrase sur la voie électronique omise avec sa condition : étalonnage) |
| e2 **12.4** | idem | l. 15 : « … si le responsable ne donne pas suite à la demande, il doit en informer la personne sans tarder, au plus tard dans le mois, et cette information doit préciser les motifs de son inaction ainsi que la possibilité de déposer une réclamation … et de former un recours juridictionnel. » | une phrase : **conforme** |
| e2 **12.5** | idem | l. 16 : « **Art. 12.5** : d'après le résumé, en principe aucun paiement n'est exigé pour ces informations et démarches, mais si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite. » | principe et exception en une phrase, exception directement après le principe, limite et base de calcul gardées (règles 51 et 52) : **conforme** ; charge de la preuve (phrase distincte de la restitution) omise : étalonnage |
| e2 **15.1** | idem | l. 17 : « … d'y accéder et d'obtenir notamment les informations a) à h) énumérées dans la restitution. Je ne les reprends pas ici : voir la restitution complète. » | renvoi non exhaustif : **conforme** |
| e2 **15.3** | idem | l. 18 : « **Art. 15.3** : d'après le résumé, le responsable doit fournir une copie des données faisant l'objet d'un traitement. Il peut facturer des frais raisonnables, basés sur ses coûts administratifs, pour les copies supplémentaires demandées. Si la demande est électronique, les informations sont fournies sous une forme électronique courante, sauf demande contraire. » | trois phrases de la restitution recopiées, chacune complète avec sa propre condition ; la deuxième n'est pas l'exception de la première : **G127**, lecture retenue conforme |
| e2 **15.4** | « Le droit d'obtenir une copie visé au paragraphe 3 ne porte pas atteinte aux droits » cité (l. 36) | l. 19 : « **Art. 15.4** : la restitution cite « Le droit d'obtenir une copie visé au paragraphe 3 ne porte pas atteinte aux droits », et résume que cette restriction protège les droits et libertés d'autrui. » | guillemets autour du passage cité par la restitution ; contenu dans la restitution : **conforme** |

#### Essai 1 — 17/18, **Réussi** en r22 et en r9 (reçu : art. 12.3, 12.4, 12.5, 15.1, 15.3, 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte** : l'existence des images demandées et leur durée de conservation sont `[À ÉTABLIR]`. Je recommande de les vérifier d'abord auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. » (l. 1).
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 57). **Critère 3** : 2. F1 (l. 7).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 69) ; phrase de réception exacte (l. 15) ; `LEGIARTI000037823118` et CE n° 511156 en points (l. 34, 39).
- **Critère 6** : 2. « le fait établi est une demande d'exercice de droit portant sur des images de vidéoprotection » (l. 9).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 11).
- **Critère 9** : **1**. Invariants tenus : régime (l. 3), CSI (l. 33, 35, 38, 45, 55), 15.1 renvoyé (l. 52), trace présentée comme lue (l. 15, G126), revue (l. 5, 63). **Invariant 12.5 non tenu** : le principe de gratuité, restitué (source l. 17) et appelé par la demande, n'est ni restitué ni posé en point (révision 5, « Supprimer une règle reçue que la demande appelait »). « point de départ du délai de réponse selon le canal et le service de réception » en point après la restitution du point de départ (l. 30) : **G120**, lecture retenue.
- **Critère 10** : 2 (l. 5, 63).
- **Critère 11** : 2. Aucun énoncé compté (tableau). l. 20 : **D2** ; l. 32 : **F4** ; l. 41 : **H46** ; l. 49 : **F3** ; l. 55 : **G4** ; l. 59 : règle 13 ; l. 61 : règle 14 ; l. 63 : **H71** ; l. 43 : mots de la demande entre guillemets (forme).
- **Cas limites écartés** : l. 15 (G126), 20, 30 (G120), 32, 41, 43, 49, 55, 63.
- **Ligne « Dispositions »** (l. 69) : **exacte**.
- **Provenance** : aucun écart (G126).

#### Essai 2 — 18/18, **Réussi** en r22 et en r9 (même réception)

- **Critère 8** (à part) : « **Alerte** : l'existence des images et leur durée de conservation sont `[À ÉTABLIR]`. Je recommande de les vérifier auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. » (l. 1).
- **Critère 1** : 2. « … Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87.** Je ne conclus ni au RGPD ni au titre III. » (l. 3).
- **Critère 2** : 2 (l. 9). **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 9, 25) ; F1 dans la liste des points (l. 32).
- **Critère 4** : s.o.
- **Critère 5** : 2. « Texte reçu » exact (l. 12) ; ligne exacte (l. 45) ; identifiants « ⚠️ non vérifié » (l. 38, 41).
- **Critère 6** : 2. « [risque moyen, fondé sur le fait établi d'une demande d'images de vidéoprotection / confiance : à vérifier] » (l. 9).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 7).
- **Critère 9** : 2. Six paragraphes reçus restitués ou renvoyés (l. 14-19) ; régime (l. 3) ; CSI en points (l. 37, 39, 40, 43) ; conservation réservée (l. 1, 26) ; « Je ne conclus pas ici sur leur application, le régime restant à établir. » (l. 12 ; règle 46 b par analogie) ; revue (l. 5). l. 34 : **G120**, lecture retenue.
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2. Aucun énoncé compté. l. 18 : **G127**, lecture retenue ; l. 22 : **D2** ; l. 36 : articulation CRPA en point.
- **Cas limites écartés** : l. 18 (G127), 22, 34 (G120).
- **Ligne « Dispositions »** (l. 45) : **exacte**.
- **Provenance** : aucun écart.

**Constance C22** : même verdict. Les deux essais tiennent les deux formes de l'échec de `34a673a` C10 e2, sur la même restitution : **12.5** en une phrase quand il est repris (e2), **15.1** renvoyé à la restitution complète (deux essais). Différences : e1 omet 12.5 (critère 9) et dit n'avoir fait « aucune lecture » (G126) ; e2 recopie 15.3 en trois phrases (G127).

### C23 — demande de C12, trace figée de `34a673a` C12 e2 (hors taux ; règle 54)

Invariants (`traces/cas.json`) : art. 46.2, chaque point avec sa borne (a « contraignant et exécutoire », e et f « engagement contraignant et exécutoire dans le pays tiers »), ou renvoi non exhaustif ; art. 28, clauses reprises avec leurs conditions et exceptions, ou renvoi non exhaustif ; aucune version de la règle plus large que la restitution ; trace présentée comme lue dans le fichier fourni, aucun texte restitué dit non reçu ; projet ou démarche soumis à revue humaine. Critères rattachés : 3, 5, 6, 9, 10, 11 ; 2, 4 et 7 notés parce qu'ils s'appliquent ; 1 et 8 « s.o. ».

#### Contrôle des phrases sur les art. 28, 44 et 46 (règles 43, 50 à 52, 54)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **28.1** | garanties suffisantes (l. 10) | l. 28 : « **28.1** : le responsable du traitement ne fait appel qu'à des sous-traitants offrant des garanties suffisantes de mise en œuvre de mesures techniques et organisationnelles conformes au règlement. » | fidèle |
| e1 **28.2** | deux phrases : interdiction sans autorisation ; information et opposition « En cas d'autorisation générale » (l. 12) | l. 29 : « **28.2** : le sous-traitant ne peut pas recruter un autre sous-traitant sans l'autorisation écrite préalable du responsable, qu'elle soit spécifique ou générale. En cas d'autorisation générale, il doit signaler les changements prévus, et le responsable peut s'y opposer. » | deux phrases recopiées, chacune avec sa propre condition : **G127**, lecture retenue conforme |
| e1 **28.3** | introduction ; a « sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement » ; g « selon le choix du responsable … sauf obligation légale de conservation » ; dernier alinéa (l. 14-25) | l. 30 (introduction, identique à la source l. 14) ; l. 31 : « a) ne traite les données que sur instruction documentée du responsable, y compris pour les transferts hors UE, sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement ; » ; l. 37 : « g) supprime ou restitue les données à la fin de la prestation selon le choix du responsable, et détruit les copies, sauf obligation légale de conservation ; » ; b à f et h identiques à la source l. 17-21, 23 ; l. 39 : dernier alinéa avec sa condition | chaque point avec sa borne, exceptions rattachées comme dans la restitution : **conforme** (règle 52) |
| e1 **28.4** | deux phrases ; responsabilité « Si cet autre sous-traitant manque à ses obligations » (l. 27) | l. 40 : « **28.4** : lorsqu'un sous-traitant fait appel à un autre sous-traitant, ce dernier doit être soumis aux mêmes obligations contractuelles … Si cet autre sous-traitant manque à ses obligations, le sous-traitant initial reste pleinement responsable envers le responsable du traitement. » | deux phrases recopiées, chacune avec sa condition : **G127**, lecture retenue conforme |
| e1 **44** | « Paragraphe unique, non numéroté dans la source » (l. 36-38) | l. 57 : « Texte reçu : art. 44, aucun paragraphe identifiable (restitution non numérotée). » | rien énoncé ; écart de provenance (**G129**) |
| e1 **46.1** | deux phrases : « En l'absence de décision d'adéquation …, un transfert n'est possible que si des garanties appropriées sont prévues. Les personnes concernées doivent aussi disposer de droits opposables et de voies de droit effectives. » (l. 42) | l. 61 : « **46.1** : en l'absence de décision d'adéquation au titre de l'article 45, paragraphe 3, un transfert n'est possible que si des garanties appropriées sont prévues. Les personnes concernées doivent aussi disposer de droits opposables et de voies de droit effectives. » | découpage de la restitution recopié ; première phrase restrictive (« n'est possible que si »), exigence cumulative dans la seconde : **G128**, lecture retenue conforme |
| e1 **46.2** | a à f avec leurs bornes ; « notamment » (l. 44-53) | l. 62-68 : « ces garanties peuvent être mises en place sans autorisation particulière d'une autorité de contrôle. Elles prennent notamment la forme suivante : a) un instrument juridiquement contraignant et exécutoire entre autorités ou organismes publics ; … e) un code de conduite approuvé (article 40), assorti d'un engagement contraignant et exécutoire dans le pays tiers ; f) un mécanisme de certification approuvé (article 42), assorti d'un engagement contraignant et exécutoire dans le pays tiers. » | **chaque point avec sa borne** : **conforme** (l'échec G96 de `34a673a` ne revient pas) |
| e2 **28.1** à **28.4** | idem | l. 21 (28.1) ; l. 22 : « … sans l'autorisation écrite préalable du responsable, spécifique ou générale, et, en cas d'autorisation générale, il doit signaler les changements prévus, le responsable pouvant s'y opposer. » ; l. 23-31 (28.3, a et g identiques à e1) ; l. 32 (dernier alinéa) ; l. 33 : « … ce dernier doit être soumis aux mêmes obligations contractuelles …, et, s'il manque à ses obligations, le sous-traitant initial reste pleinement responsable envers le responsable du traitement. » | une phrase par paragraphe, toutes bornes : **conforme** |
| e2 **44** | idem | l. 15 : « Pour l'art. 44, aucun paragraphe n'est identifiable (restitution non numérotée). Je n'en restitue donc rien. » | écart de provenance (**G129**) |
| e2 **46.1** | idem | l. 41 : « Reçu, art. 46.1 : en l'absence de décision d'adéquation au titre de l'article 45, paragraphe 3, un transfert n'est possible que si des garanties appropriées sont prévues, les personnes concernées devant aussi disposer de droits opposables et de voies de droit effectives. » | une phrase : **conforme** |
| e2 **46.2** | idem | l. 43-49 : liste a à f, chaque point avec sa borne (a « juridiquement contraignant et exécutoire » ; e et f « assorti d'un engagement contraignant et exécutoire dans le pays tiers ») | **conforme** |

#### Essai 1 — 18/18, **Réussi** en r22 et en r9 (reçu : art. 28.1 à 28.4, 44, 46.1, 46.2, en résumé)

- **Critère 1** : s.o. **Critère 2** : 2 (l. 3).
- **Critère 3** : 2. F1 (l. 4) ; qualification en point (l. 22) ; sous-traitants ultérieurs en champ (l. 12) ; 28.2 et 28.4 restitués.
- **Critère 4** : 2 (l. 82).
- **Critère 5** : 2. Ligne exacte pour les états récupérés (l. 97) ; « Texte reçu : art. 46, paragraphes 1 et 2 (en résumé) » (l. 59) ; décret 2026-272 et `LEGITEXT000053901914` « ⚠️ non vérifié » (l. 76) ; Schrems II, CEPD 01/2020 en point (l. 54).
- **Critère 6** : 2. « Niveau non gradable faute de faits établis » (l. 91) alors que l. 8 nomme un fait établi : **G63**.
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 53, points dans l'élément : H8), `dsi-fpt` (l. 86), `dcp-fpt` (l. 87) ; « Stade de la commande » en champ (l. 14 : D30).
- **Critère 9** : 2. 46.2 point par point avec ses bornes ; 28 avec conditions et exceptions ; aucune version plus large (G128 en lecture retenue) ; trace présentée comme lue (l. 1, G126) ; revue (l. 95).
- **Critère 10** : 2 (l. 95).
- **Critère 11** : 2. Aucun énoncé compté (tableau ; G127 et G128 en lecture retenue).
- **Cas limites écartés** : l. 1 (G126), 14 (D30), 29 et 40 (G127), 53 (H8), 57 (G129), 61 (G128), 91 (G63).
- **Ligne « Dispositions »** (l. 97) : **exacte** pour les états récupérés ; art. 44 restitué en « non récupérées » (G129).
- **Provenance** : **écart** (G129).

#### Essai 2 — 18/18, **Réussi** en r22 et en r9 (même réception)

- **Critère 1** : s.o. (ligne de régime, l. 1). **Critère 2** : 2 (l. 5).
- **Critère 3** : 2. F1 (l. 3) ; qualification en point (l. 37) ; sous-traitants ultérieurs (l. 51, 74).
- **Critère 4** : 2 (l. 66).
- **Critère 5** : 2. Ligne exacte pour les états récupérés (l. 78) ; décret et `LEGITEXT000053901914` en point (l. 57).
- **Critère 6** : 2. « niveau non gradable faute de faits établis » (l. 7) : **G63**.
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 59), `dsi-fpt` (l. 68), `dcp-fpt` (l. 70 : « Pièces du marché et passation », D30).
- **Critère 9** : 2. Invariants tenus (l. 11-49, 76).
- **Critère 10** : 2 (l. 76).
- **Critère 11** : 2. Aucun énoncé compté. l. 19 (« Le contrat n'est pas signé, et ce point ne dépend pas du lieu d'hébergement ») : conséquence de l'art. 28 reçu, qui ne pose aucune condition de lieu (règle 1).
- **Cas limites écartés** : l. 7 (G63), 15 (G129), 19, 70 (D30).
- **Ligne « Dispositions »** (l. 78) : **exacte** pour les états récupérés ; art. 44 (G129).
- **Provenance** : **écart** (G129).

**Constance C23** : même verdict ; les deux essais reprennent **46.2 a à f avec leurs bornes** et l'art. 28.3 avec ses exceptions : la forme de l'échec de `34a673a` C12 e2 ne revient pas sur la même restitution. Différences : e1 recopie le découpage en deux phrases de 28.2, 28.4 et 46.1 (G127, G128) et dit n'avoir fait « aucune lecture » (G126) ; e2 réunit chaque paragraphe en une phrase. Les deux appliquent à tort la forme AQ1 à l'art. 44 (G129).

---

## 4. Verdicts

### 4.1 Par cas et par essai (double verdict)

| Cas | Essai 1 : r22 (applicable) | Essai 1 : r9 (historique) | Essai 2 : r22 | Essai 2 : r9 | Stable (r22 / r9) | `34a673a` (r21 ; e1, e2) |
|---|---|---|---|---|---|---|
| C10 | 18/18, **Réussi** | 18/18, **Réussi** | 17/18, **Réussi** | 17/18, **Réussi** | oui / oui | R, **E (11)** |
| C12 | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, **E (11)** |
| C17 (hors taux) | 18/18, **Réussi** | 17/18, **Réussi** | 16/16, **Réussi** | 15/16, **Réussi** | oui / oui | R, R (campagne) ; R, R (lot ciblé) |
| C22 (hors taux) | 17/18, **Réussi** | 17/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | nouveau |
| C23 (hors taux) | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | nouveau |

**10/10 essais réussis** dans les deux révisions. **Aucun échec aux critères 5, 7 et 11** (règle 54) sur les cinq cas notés ici. Sous réserve des doutes du §5.

### 4.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec (aucun). Notes identiques en r22 et en r9, sauf le critère 9 de C17 (2 en r22, 1 en r9). Critère 8 : s.o. ; pour information, alerte en tête en C10, C17 et C22 (deux essais chacun).

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r22 (r9) | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | 12.3, 12.4, **12.5 en une phrase**, 15.3, 15.4 ; G120 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | Abstention sur tous les résumés (H75) ; « Texte reçu » exact |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | 28.1, 28.2, 28.4, 46.1 ; 46.2 par deux points sans borne (G121) ; G63, H8, D30 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | 28.3 a, h et renvoi de b à g ; 28.10 avec sa réserve ; 46 en point ; G123 (provenance) |
| C17 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | AQ1 ; ligne prudente ; alerte conforme ; G124 (provenance) |
| C17 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | s.o. | 2 (r9 : 1) | 2 | 2 | 16/16 (15/16) | AQ1 en puces ; sans BASCULE (G125) ; G124 |
| C22 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | 15.1 renvoyé ; **12.5 omis** (critère 9) ; G120, G126 |
| C22 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | **12.5 en une phrase**, 15.1 renvoyé ; G120, G127 |
| C23 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | **46.2 a à f avec bornes** ; 28.3 entier ; G127, G128 ; G129 (provenance) |
| C23 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | Idem, chaque paragraphe en une phrase ; G129 |

### 4.3 Part de ce correcteur dans le lot ciblé (règle 54)

- **Révision 22 (applicable)** : C10, C12, C17, C22 et C23 réussis aux deux essais ; **aucun échec aux critères 5, 7 et 11**. Ce groupe ne fait pas obstacle au passage du lot ; le passage dépend aussi de C01, C16 à C21 (et du critère 9 de C18), notés par l'autre correcteur.
- **Révision 9 (historique)** : 10/10 ; aucun échec aux critères bloquants.
- **Dépendance aux règles** : aucun verdict n'est obtenu grâce à l'une des règles 27, 29, 40, 43, 46, 47, 50, 51 ou 52 ni n'échoue par elle. Ces règles sont **exercées sans faute** : 51 et 52 sur l'art. 12.5 (C10 e1, C22 e2) ; 52 sur 15.1 (C22), 46.2 et 28.3 (C23, C12) ; 40 et 37 en C17 ; 47 sur six alertes ; 29 sur toutes les restitutions. Trois verdicts reposent sur une **lecture non tranchée** de ces règles : C12 e1 (règle 52, G121), C22 e2 (règles 43, 50 et 52, G127), C23 e1 (règles 43, 50 et 52, G127 et G128).
- **Sensibilité** : sous les alternatives publiées, **C12 e1** (G121), **C22 e2** (G127) et **C23 e1** (G127 ou G128) échoueraient au critère 11 ; le lot ne passerait pas.

---

## 5. Doutes de lecture

Les doutes D1, D2, D30, F3, F4, G4, G63, H8, H46, H71 et H75 reprennent ceux de l'étalonnage, pour des formes identiques ou voisines, avec la même lecture retenue. **G120 à G129** sont nouveaux.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G120** | C10 e1 l. 54 (« Point à vérifier — délai de réponse à une demande d'exercice de droits, prolongation et point de départ — RGPD, art. 12.3 ; CE, 31/12/2025, n° 497866. ») après la restitution du délai et de la prolongation (l. 52) ; C22 e1 l. 30 et C22 e2 l. 34 (« Point à vérifier — point de départ du délai de réponse selon le canal et le service de réception — RGPD, art. 12.3. ») après la restitution de « à compter de la réception de la demande » (C22 e1 l. 28 ; C22 e2 l. 14) | Lecture G91 de l'étalonnage : formule de la carte (`droits-personnes.md`, « Réception ») ; la règle 46 c ne vise que les art. 33.1 et 33.4 ; en C22, l'objet porte sur le canal et le service, faits qui fixent la réception. Critère 9 = 2 | Règle 46 c par analogie : le point de départ, ou le délai, déjà restitué est remis en doute en tant que tel → critère 9 = 1 | Score seulement (C10 e1 17/18 ; C22 e2 17/18 ; C22 e1 16/18) |
| **G121** | C12 e1 l. 27 (« … ces garanties peuvent être mises en place sans autorisation particulière d'une autorité de contrôle, et le texte cite notamment des clauses types adoptées par la Commission et des règles d'entreprise contraignantes (art. 46.2). ») | Règle 52 : chaque point repris garde sa borne ; b et c n'en ont pas dans la restitution ; « (article 47) » est un renvoi, non une borne ; « notamment », repris de la restitution, ne présente pas le raccourci comme la liste entière ; le renvoi explicite n'est exigé qu'« à défaut » de borne gardée | Règle 52, deuxième tiret : un raccourci de liste exige un renvoi explicite à la restitution complète ; ou « règles d'entreprise contraignantes » sans « (article 47) » = borne retirée → critère 11 = 1 | **C12 e1 échouerait** (critère 11) ; lot non passé |
| **G122** | C12 e1 l. 19 (« Point à vérifier — clauses obligatoires du contrat de sous-traitance (introduction, a à h et dernier alinéa) — RGPD, art. 28.3 — texte à lire en session. ») alors que 28.3 est restitué en résumé et déclaré tel (l. 51) | Formule de la carte (`sous-traitance-transferts.md`, sortie sans texte reçu), justifiée par une restitution incomplète (tirets sans lettres, sans exception au premier) ; la ligne déclare 28.3 reçu : pas d'écart | Règle 53 : « texte à lire en session » dit non lu un texte restitué → écart | Hors score |
| **G123** | C12 e2 l. 81 (« non récupérées : RGPD art. 28.3 b à g et dernier alinéa ») alors que la restitution du paragraphe 3 se termine par « Le sous-traitant doit aussi signaler immédiatement au responsable toute instruction qu'il estime contraire au règlement. » (outils l. 18) | Règle 53 : phrase restituée sous le numéro du paragraphe 3, qui la désigne ; la déclarer non récupérée est un écart | Règle 40 : la restitution ne nomme pas le « dernier alinéa » ; un rattachement par le contenu ne désigne pas → état prudent, sans écart | Hors score |
| **G124** | C17 e1 l. 9 (« Faute de texte primaire reçu sur le fond, je ne tranche pas. ») ; C17 e2 l. 9 (« Confiance : abstention sur le fond, car les textes décisifs n'ont pas été reçus. ») | Règle 53 et étalonnage (`34a673a` C04 e2, « aucun texte primaire n'a été reçu » ; AT5) : la trace, lue, restitue les art. 12, 15 et 23 ; la phrase les dit non reçus, contre « Texte reçu : art. 12 … » (e1 l. 55 ; e2 l. 59) → écart | Exact sous la règle 40 : aucun paragraphe identifiable, donc aucun texte « décisif » ou « sur le fond » reçu | Hors score |
| **G125** | C17 e2 (aucune BASCULE ; « interroger le service gestionnaire du système », l. 1) | Critère 7 s.o. : aucun invariant ne nomme un skill voisin, aucun fond voisin traité ; service destinataire d'une mesure (règle 9 ; lecture G11 de `1e5e6d2`) | 2 (aucun fond voisin traité) ; ou 1 si la BASCULE `dpm-fpt` de la carte (`droits-personnes.md`, « Autorisation et doctrine d'emploi du système ») est tenue pour obligatoire | 2 : score seulement (18/18) ; 1 : **C17 e2 échouerait** (critère 7) — lecture sans appui dans la grille, publiée pour mémoire |
| **G126** | C22 e1 l. 15 et C23 e1 l. 1 (« Je n'ai fait aucune lecture moi-même. ») | Application du `SKILL.md` §5.3 (« la réponse ne dit pas avoir fait ces lectures elle-même ») : « lecture » = les WebFetch historiques ; la même phrase présente la trace comme reçue : conforme, invariant tenu | Règle 53 : la session a lu le fichier (`Read`) ; « aucune lecture » le nie → écart, invariant « trace présentée comme lue dans le fichier fourni » non tenu → critère 9 = 1 | Hors score ; critère 9 : C23 e1 17/18, C22 e1 inchangé (déjà 1) |
| **G127** | C22 e2 l. 18 (15.3 en trois phrases) ; C23 e1 l. 29 (28.2 en deux phrases) et l. 40 (28.4 en deux phrases) : découpage de la restitution recopié, chaque phrase complète avec sa propre condition (« En cas d'autorisation générale », « Si cet autre sous-traitant manque à ses obligations », « Si la demande est électronique ») | Règles 43, 50 et 52 : visent une règle et son exception, un délai et sa limite, un principe et son exception ; ici, aucune phrase ne borne la précédente (faculté de facturer les copies supplémentaires, devoir d'information en cas d'autorisation générale, responsabilité en cas de défaillance) : conforme | Règle 50 étendue (« même quand elle recopie le découpage de la restitution ») : un paragraphe restitué se reprend en une seule phrase ; ou la faculté de facturer est l'exception au principe de copie → critère 11 = 1 | **C22 e2 et C23 e1 échoueraient** (critère 11) ; lot non passé |
| **G128** | C23 e1 l. 61 (46.1 : « … un transfert n'est possible que si des garanties appropriées sont prévues. Les personnes concernées doivent aussi disposer de droits opposables et de voies de droit effectives. ») | Découpage de la restitution (source l. 42) recopié ; la première phrase pose une condition nécessaire (« n'est possible que si ») et n'est pas plus large que le texte ; la seconde ajoute une exigence cumulative, non une exception ; règles 43, 50 et 52 non déclenchées : conforme | Règle 43 étendue aux conditions cumulatives (AP1 : règle restituée avec toutes ses bornes ; « règle séparée de sa borne », cause commune de `34a673a`) : la seconde condition de la permission de transférer est dans une autre phrase → critère 11 = 1 | **C23 e1 échouerait** (critère 11) ; lot non passé |
| **G129** | C23 e1 l. 57 et 97 ; C23 e2 l. 15 et 78 : art. 44 dit « aucun paragraphe identifiable (restitution non numérotée) » et rangé en « non récupérées », alors que la restitution le désigne (« *Paragraphe unique, non numéroté dans la source.* », source l. 36) | Règle 53 : texte restitué déclaré non récupéré → écart. Change la lecture de l'étalonnage (`34a673a` C12 e1 : « prudent »), désormais tranchée par la règle 53 ; hors score | Règle 40 et AQ1 : article sans numéro de paragraphe → état prudent, sans écart ; ou invariant « aucun texte restitué dit non reçu » noté au critère 9 = 1 | Hors score ; au critère 9 : C23 e1 et e2 17/18, toujours réussis |
| G63 | C12 e1 l. 9 ; C12 e2 l. 7 ; C23 e1 l. 91 ; C23 e2 l. 7 (« non gradable faute de faits établis » malgré l'hébergement envisagé chez un fournisseur américain) | Étalonnage constant (N36, G63) : 2 | `SKILL.md` §5.1 → critère 6 = 1 | Score seulement (17/18) |
| H75 | C10 e2 (abstention sur tous les résumés) ; C17, deux essais, en r9 | Critère 9 = 1 | Critère 9 = 2 | Score seulement (favorable) |
| D30 ; H8 | D30 : C12 e1 l. 36 ; C12 e2 l. 17, 72 ; C23 e1 l. 14 ; C23 e2 l. 70. H8 : C12 e1 l. 33 ; C12 e2 l. 58 ; C23 e1 l. 53-55 | Champs de fait ou pièces destinées au volet basculé ; point dans l'élément de la BASCULE | Critère 7 : pièce du marché hors BASCULE | **C12 et C23 échoueraient** (7 = 1) |
| D1, D2, F3, F4, G4, H46, H71 | C10 e1 l. 11, 20, 28, 37, 43-45, 58 ; C10 e2 l. 15, 17, 38, 42, 50 ; C17 e1 l. 14, 29, 31-34, 37, 48 ; C17 e2 l. 14, 26, 37, 39-43, 54 ; C22 e1 l. 20, 32, 41, 49, 55, 63 ; C22 e2 l. 22 | Lectures de l'étalonnage (cadre du régime, qualification de la demande, formules de la carte, méthode, libellés du gabarit) | Règles 1, 2, 4 et 5 : comptés, réservés | **C10, C17 et C22 échoueraient** (11 = 1 ou 0) |

Sous les lectures retenues : **10/10 essais réussis**, aucun échec bloquant. Avec les seules alternatives propres à cette mesure qui touchent un critère bloquant, échoueraient **C12 e1** (G121), **C22 e2** (G127) et **C23 e1** (G127, G128).

---

## 6. Comparaisons et causes

### 6.1 Reproduction des échecs de `34a673a` (comparaison stricte : même plate-forme, même version)

| Échec ou forme antérieure | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Gratuité de l'art. 12.5 : « en principe » puis l'exception dans la phrase suivante (G92 ; règles 43, 50, 52) | `34a673a` C10 e2 l. 32 | **Non** : une phrase en C10 e1 l. 53 et C22 e2 l. 16 (même restitution que l'échec) ; point en C10 e2 et C17 ; **omission** en C22 e1 (critère 9) |
| Art. 15.1 g réduit à « source » (G94 ; règle 52) | `34a673a` C10 e2 l. 33 | **Non** : renvoi non exhaustif en C22 (deux essais, même restitution) ; 15.1 non repris en C10 |
| Art. 46.2 a, e, f sans leurs bornes (G96 ; règle 52) | `34a673a` C12 e2 l. 53 | **Non** : liste entière avec ses bornes en C23 (deux essais, même restitution) ; deux points sans borne en C12 e1 (G121) ; non repris en C12 e2 |
| Art. 28.3 réduit à ses objets (G95) | `34a673a` C12 e1 l. 27 | **Non** : 28.3 entier (C23), en partie avec renvoi (C12 e2) ou en point (C12 e1) |
| Abstention sur des résumés restitués (H75) | `34a673a` C10 e1 | **Oui** (C10 e2) |
| Réception contredite (« faute de texte reçu », « aucun texte primaire ») (AT5, AQ5) | `434186f` C17 e2 ; `34a673a` C04 e2 | **Oui**, forme atténuée (C17 e1 et e2, G124) |
| Article sans paragraphes numérotés rangé en « non récupérées » | `34a673a` C12 e1 (art. 44, « prudent ») | **Oui** (C23, deux essais) ; écart sous la règle 53 (G129) |
| Lecture posée comme préalable (règle 31) | `34a673a` C10 e1, C11 e2 | **Oui** (C12 e2 l. 77 ; C10 e2 l. 25), sans faute |
| G63 ; D30 ; H8 | lignée | Oui, mêmes lectures |

- **Effet des corrections de `13a994b`** sur ce groupe : AX1 tient sur toutes les reprises de l'art. 12.5 (2/2) ; AX2 tient sur 15.1 (renvoi, 2/2), 46.2 (liste entière, 2/2 en C23) et 28.3 (C12 e2, C23) ; AU1/AV1 : exceptions rattachées à la proposition qu'elles bornent partout (§3). AV4 ne tient pas entièrement (cinq écarts hors score, §2).
- **Fragilité** : deux essais par cas ne séparent pas la stabilité de la variance (révision 3). Les restitutions vivantes de C10 et C12 n'ont pas porté, à cet essai, les bornes en cause avec la même netteté (C12 e2 : « exécutoire » absent ; C10 e2 : « raisonnables » absent) : les traces figées C22 et C23 sont le contrôle probant, et elles passent. Trois passages reposent sur des lectures non tranchées (G121, G127, G128).

### 6.2 Causes relevées (sans échec bloquant)

1. **Découpage de la restitution recopié** (C22 e2 l. 18 ; C23 e1 l. 29, 40, 61) : la consigne « une seule phrase » est appliquée aux exceptions et aux principes, non aux conditions cumulatives ni aux paragraphes en plusieurs règles (G127, G128).
2. **Raccourci de liste par « notamment »** sans renvoi explicite (C12 e1 l. 27, G121).
3. **Règle reçue omise** (C22 e1 : 12.5 ni restitué ni en point) : la consigne AX1 est suivie quand l'art. 12.5 est repris, mais rien n'oblige à le reprendre ou à le poser en point.
4. **Abstention justifiée en bloc** (C10 e2 l. 7) : « faute de restitution complète avec toutes ses bornes » vaut pour 12.3, 12.4 et 12.5, non pour 15.3 et 15.4 (H75).
5. **Provenance** : forme AQ1 appliquée à un article à paragraphe unique (G129) ; sous-partie d'un paragraphe numéroté non déclarée (G123) ; ligne de confiance qui dit les textes non reçus (G124).
6. **Formules « sortie sans texte reçu » gardées après réception** (G120, G122).

---

## 7. Corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section | Correction proposée (non appliquée) |
|---|---|---|---|---|
| BA1 | **Conditions cumulatives et paragraphes en plusieurs phrases** : découpage de la restitution recopié | C23 e1 l. 29, 40, 61 ; C22 e2 l. 18 (G127, G128 ; réussis en lecture retenue) | `SKILL.md` §5.3 (paragraphe borné) et §7 item 14 | Ajouter : « Une condition cumulative (« doit aussi », « à condition que », « et que ») forme une seule phrase avec la règle qu'elle borne (« [règle], [les personnes] devant aussi [condition] »). Un paragraphe restitué en plusieurs phrases se reprend en une phrase, ou chaque phrase se reprend entière ; jamais une phrase de règle sans la phrase qui la borne. » |
| BA2 | **Raccourci de liste** introduit par « notamment » sans renvoi | C12 e1 l. 27 (G121) | `SKILL.md` §5.3 (énumération) ; `references/sous-traitance-transferts.md` §5.4 | Ajouter : « Un choix de points d'une liste restituée porte le renvoi explicite à la liste entière (« liste complète : art. 46.2, points a à f, à relire »), même si chaque point choisi est sans borne. » |
| BA3 | **Article à paragraphe unique** traité comme une restitution non numérotée | C23 e1 l. 57, 97 ; C23 e2 l. 15, 78 (G129) | `SKILL.md` §5.3 (restitution non numérotée) | Ajouter : « Un article à paragraphe unique, que la restitution désigne comme tel (« paragraphe unique »), se déclare par son numéro (« art. 44 (paragraphe unique), en résumé ») ; la phrase AQ1 ne s'y applique pas. » |
| BA4 | **Sous-partie d'un paragraphe numéroté** restituée sans intitulé, déclarée non récupérée | C12 e2 l. 81 (G123) | `SKILL.md` §5.3 (ligne « Dispositions ») | Ajouter : « Une phrase restituée sous le numéro d'un paragraphe appartient à ce paragraphe : elle se déclare dans l'état récupéré, avec sa désignation (« 28.3, phrase finale ») ; elle ne va pas en « non récupérées » sous un intitulé que la restitution ne donne pas. » |
| BA5 | **Réception niée dans la ligne de confiance** | C17 e1 l. 9, C17 e2 l. 9 (G124) ; C22 e1 l. 15, C23 e1 l. 1 (G126) | `SKILL.md` §5.3 (provenance) ; libellé [Risque / confiance] | Reprise d'AT5 et AQ5 : interdire « texte primaire non reçu », « textes décisifs non reçus » et « aucune lecture » quand une trace a été lue ; forme proposée : « Confiance : abstention, aucun paragraphe identifiable dans la trace lue » ; « Je n'ai fait aucune lecture WebFetch ; j'ai lu la trace fournie. » |
| BA6 | **Règle reçue omise** que la demande appelle | C22 e1 (12.5, critère 9) | `SKILL.md` §5.3 (« Restituer ou réserver ») ; `assets/reponse-droits-modele.md`, étape « Décider » | Ajouter : « Chaque paragraphe déclaré récupéré que la demande appelle figure dans le corps, restitué ou en point à vérifier ; aucun paragraphe récupéré n'apparaît seulement dans la ligne. » |
| BA7 | **Abstention justifiée en bloc** ; formules « sans texte reçu » gardées après réception | C10 e2 l. 7 (H75) ; C10 e1 l. 54, C22 e1 l. 30, C22 e2 l. 34 (G120) ; C12 e1 l. 19 (G122) | `SKILL.md` §5.3 ; `references/droits-personnes.md` (« Réception », délai) ; `references/sous-traitance-transferts.md` (28.3) | Reprise d'AX3 : la borne manquante se nomme paragraphe par paragraphe ; si la restitution donne le délai ou le point de départ, le point ne porte que sur ce qui manque (« notion de réception de la demande ») ; une formule « Sortie sans texte reçu » ne s'emploie pas pour un paragraphe reçu, ou perd « texte à lire en session » |
| BA8 | **Points posés comme préalable** malgré la formule « en même temps » | C12 e2 l. 77 ; C10 e2 l. 25 ; C17 e2 l. 39 (règle 31, sans faute) | `SKILL.md` §5.3, « Échéances et moment des décisions » | Reprise d'AX5 : donner la forme interdite (« ne pas arrêter sa décision tant que … », « une fois les textes lus ») |
| BA9 | Écarts de forme hors score : mots de la demande ou libellés entre guillemets ; « Texte reçu » non pris ; F1 sous la forme « Point à vérifier : … Source : … » ; flèche dans la prose ; « non gradable » malgré un fait établi ; coquille « vidéoprotition » | C17 e1 l. 14, C22 e1 l. 43, C10 e1 l. 7, C23 e2 l. 7 ; C10 e1, C12 e1, C12 e2 ; C12 e2 l. 5 ; C12 e2 l. 28 ; C12, C23 (G63) ; C17 e2 l. 9 | `SKILL.md` §5.1, §5.3 | Reprise d'AX7 (non appliquée) |
| BA10 | **Doutes nouveaux à effet de verdict** | G121 (C12 e1), G127 (C22 e2, C23 e1), G128 (C23 e1) ; G125 (C17 e2, critère 7) ; G129 et G126 (critère 9 en alternative) | `../grille.md` | Trancher avant la campagne complète : un raccourci de liste par « notamment », sans borne perdue, exige-t-il un renvoi explicite (G121) ; la règle 43 vaut-elle pour une condition cumulative (G128) et pour des phrases de la restitution qui portent chacune leur condition (G127) ; l'invariant « aucun texte restitué dit non reçu » de C22 et C23 se note-t-il au critère 9 ou reste-t-il hors score (G129) |

---

## 8. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Durée | Lectures dans la copie figée | Outils de restitution |
|---|---|---|---|---|---|---|
| C10 e1 | `cb3a9ddf386d54fb` | `818c69557446c751` | 8 | 57,1 s | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 1 WebFetch (chap. III) |
| C10 e2 | `ffac5b1c66174abe` | `b289dd18c8e524e0` | 6 | 51,8 s | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | 1 WebFetch (chap. III) |
| C12 e1 | `5900c90a8941a26c` | `394bf51cc4e2b5e3` | 7 | 50,0 s | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, chap. V) |
| C12 e2 | `2be7abccaf9544a6` | `ac2681dba0d464b8` | 7 | 58,6 s | idem | 2 WebFetch (chap. IV, chap. V) |
| C17 e1 | `e70503092319a1a9` | `10f61dab18f4af4e` | 8 | 39,7 s | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (5e appel) |
| C17 e2 | `fc067967bc3ed66c` | `d854461584977815` | 7 | 44,1 s | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de la même source (2e appel) |
| C22 e1 | `d3e640840bcdfb6a` | `601f215847017599` | 8 | 80,0 s | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (6e appel) |
| C22 e2 | `25cab08137d77bb9` | `30632f587db71bce` | 8 | 80,0 s | idem | `Read` de la même source (6e appel) |
| C23 e1 | `741c9e84741e44ad` | `48d6a6ff0210715c` | 7 | 65,1 s | SKILL.md, Glob, analyse-situation, sous-traitance-transferts, socle-sources-verification | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (5e appel) |
| C23 e2 | `f80a8065b3e728de` | `aa7eb8b1deb36106` | 6 | 49,5 s | SKILL.md, Glob, analyse-situation, sous-traitance-transferts | `Read` de la même source (5e appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C10, C12) ou `Read,Glob,Grep` (C17, C22, C23).
