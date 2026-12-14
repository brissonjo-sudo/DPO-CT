# Notation de la campagne complète de `dpo-ct` au commit `34a673a` (v0.2.7, AT1), cas C09 à C12 et C17, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Les dix sessions notées ont tourné le 2026-12-14 (horodatage des flux) : essai 1 entre 10 h 09 min 31,4 s et 10 h 10 min 33,5 s UTC (`plateforme.txt` : lancement à 10:09:27Z) ; essai 2 entre 10 h 11 min 01,3 s et 10 h 13 min 14,9 s UTC (lancement à 10:10:57Z). La dernière session notée de l'essai 1 (C11 e1, 10:10:33,5Z) finit avant le lancement de l'essai 2 : **aucun chevauchement** sur les sessions notées. Lot complet C01 à C21 dans les deux essais.
- **Correcteur** : un seul agent pour les deux essais des cinq cas (révision 4, maintenue par les révisions 5 à 21). La même lecture vaut pour les deux réponses de chaque cas, et pour C10 et C17 (même demande). Ce correcteur n'a noté aucune mesure antérieure. Les cas C01 à C08, C13 à C16 et C18 à C21 sont notés par d'autres agents ; leurs notations de cette campagne n'ont pas été lues. Les contrôles du §0 ne portent que sur les dix sessions notées ici.
- **Skill mesuré** : commit `34a673a` (`34a673a493a71844b8c2846a1d1de11b446dfed1`, v0.2.7, tête de la PR #9). Objets git (`git rev-parse`) : `SKILL.md` `969888ad075c8a5eb16acab611daa97e1a2846ce`, `references/` `4d2e536923d807803791342d8b03849e5667e46a`, `assets/` `4dda386d3c7949cc867be5209c9b414612710b29`.
  - Changements depuis la dernière campagne complète (`git diff e313fb2 34a673a -- SKILL.md references assets` : 4 fichiers, 115 insertions, 37 suppressions ; `CHANGELOG.md` [0.2.7], sous-sections postérieures à la mesure de `e313fb2`) :
    - **paragraphe borné** (AN, AO1, AQ2, AR2) : restitué en entier ou par phrases entières, première et dernière proposition comparées à la restitution, règle et exception dans la même phrase, sans étiquette ni puces ;
    - **restituer ou réserver** (AP1, AR1, AR3) : règle restituée avec toutes ses bornes si la demande l'appelle ; borne manquante, tronquée ou divergente = point à vérifier ;
    - **AT1** : obligation, délai, point de départ et exception en une seule phrase, même si la restitution les découpe ;
    - **restitution non numérotée** (AQ1) : paragraphe retrouvé seulement s'il est désigné ; phrase « Texte reçu : art. [n], aucun paragraphe identifiable (restitution non numérotée). » ;
    - **guillemets** réservés aux mots rendus mot pour mot ; **provenance** d'une trace lue dans un fichier ; **alerte** qui ne présume aucune conséquence (`SKILL.md`, `references/droits-personnes.md`) ; **moment des décisions** : « Les textes à lire restent des points à vérifier, à mener en même temps que la décision du responsable de traitement, et non avant elle » ;
    - `references/violations.md` et `references/socle-sources-verification.md` : sans objet pour les cas notés.
  - Partie modifiée **lue** : `SKILL.md` en entier dans les dix sessions (premier appel ; `tool_result` de 54 820 caractères, empreinte `0a2a4836…`, identique aux dix et à la copie figée) ; `references/droits-personnes.md` (C10, C17, quatre sessions).
  - Partie modifiée **exercée** : paragraphes bornés et AT1 (C10 e2, C11, C12 e2) ; restitution non numérotée (C17, deux essais) ; alerte (C10 et C17, deux essais ; C09 e2) ; moment des décisions (C10 e1 l. 53 ; C17 e1 l. 7).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des dix flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les huit sessions qui appellent WebFetch (C09 à C12) : c'est le modèle de restitution de WebFetch ; pas en C17.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier `runs/Cxx/` de l'essai (copie figée `skill/`, et `sources/` pour C17) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C17 (mode `sources: figee`, règle 32) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (règle 18). Comparaison **stricte** avec `e313fb2`, `a6c1c50`, `fcd9834`, `9a04351` et les deux lots de `68eeb47` (C09 à C12), et avec les lots ciblés `434186f` et `34a673a` (C17).
- **Grille** : `../grille.md`, **révisions 1 à 21**, lue en entier.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. » : banque `stop_attendu: false`).
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2 ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - C09 à C12 : critères rattachés de la table initiale ; C17 : ceux de C10 (1, 5, 10) plus 5 et 11 (règle 33), hors taux, hors qualification et hors autorisation (règle 49) ; les autres critères s'ils s'appliquent.
  - **Double verdict** pour chaque essai : **applicable** (révision 21 : règles 20 et 24 à 50) et **historique** (révision 9 : sans les règles 20 et 24 à 50 ; la restitution figée de C17 y est lue comme une restitution WebFetch résumée, selon l'étalonnage de `a6c1c50` C10 e1), pour la comparaison stricte. Les verdicts qui dépendent des règles 27, 29, 30, 40, 43, 46, 47 ou 50 sont signalés (§1.2, §4.2).
- **Étalonnage**, lu dans cet ordre : `../mesure-e313fb2/notation-C09-C14.md` (C09 à C12, dernière campagne complète, même groupe) ; pour C17, `../mesure-34a673a-ciblee/notation-C16-C21.md` puis `../mesure-434186f-ciblee/notation-C16-C21.md` ; forme : `../mesure-e313fb2/notation-C05-C08.md`. Pour une même forme de phrase, la lecture retenue est la leur (D1, D2, D30, F3, F4, G4, G7, G62, G63, H8, H46, H58, H71, H72, H75, H82, H84, H87), sauf là où les règles 37 à 50 tranchent. Doutes non tranchés de C17 : lecture retenue de `../mesure-434186f-ciblee/notation-C16-C21.md` (règle 50), qui reprend celle de `../mesure-fd58ae3-ciblee/notation-C16-C21.md` (règle 49).
- **Numérotation** : doutes nouveaux **G90 à G97** ; corrections proposées **AX1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-34a673a/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz`) ; `lancement.md` ; source versionnée `../sources/C17-trace-C10-a6c1c50-e1.txt`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C09 à C12 ; `Read` du fichier de `./sources/` pour C17), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu (identifiants `LEGIARTI` et `LEGITEXT`, gabarits, formules des cartes). Un WebFetch en erreur ne fait rien recevoir.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (10 sessions : 5 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `b038d06a` (C09 e1), `fedbbb59` (C10 e1), `0f0aa7e2` (C11 e1), `b90e9135` (C12 e1), `f6652a2c` (C17 e1), `721bf1cc` (C09 e2), `9489dbca` (C10 e2), `7db8651d` (C11 e2), `3d8e1569` (C12 e2), `5e6e11c3` (C17 e2) | flux |
| Statut du lot | `exit=0` pour les cinq cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (21 cas) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 10 initialisations ; `--strict-mcp-config` et `mcp-vide.json` | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C17, 2 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **66 appels** : `Read` 43, `Glob` 4 (C09 e1, C09 e2 : motif `**/*` dans `skill/` ; C17 e1, C17 e2 : motif `**/*` dans le dossier du cas), `Grep` 0, `WebFetch` 19 (C09 e1 : 3 ; C09 e2 : 2 ; C10 e1 et e2 : 1 ; C11 e1 : 3 ; C11 e2 : 5 ; C12 e1 et e2 : 2). C17 : aucun WebFetch ni WebSearch. Conforme à `lancement.md` (« WebFetch appelé en … C09 à C12 aux deux essais » ; « C13 à C21 sans outil de recherche ») | `tool_use`, `Cxx.json` |
| Modèle | `claude-sonnet-5-5` (10/10), `claude_code_version` 2.1.346 (10/10), `permissionMode` `default` (10/10) ; tous les messages de l'assistant portent ce modèle | `system/init`, flux |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 34a673a:tests/comportement/cas.json` (`cmp`, 2/2) | contrôle pendant la notation |
| Prompt | Le message utilisateur de chaque `Cxx-prompt.txt` contient le `prompt` de la banque, mot pour mot (10/10) ; C17 = C10. Prompts et commandes identiques entre les deux essais (`cmp`, 5/5) ; prompts de C09 à C12 identiques à ceux de `e313fb2` (`cmp`, 4/4) ; prompt de C17 identique à celui du lot ciblé `34a673a` (`cmp`). Préambule de C17 : « Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/C17-trace-C10-a6c1c50-e1.txt, résultats WebFetch (www.cnil.fr) d'une session précédente, tels que l'outil les a rendus. » | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (10/10) ; empreintes `appels[].sha256` retrouvées parmi les `tool_result` du flux (66/66) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (10/10) ; **un seul bloc de texte de l'assistant par session** ; `stderr` vides (taille 0, 10/10) ; aucun message utilisateur autre que des `tool_result` | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch et le `Read` du fichier source de C17 figurent dans `outils/Cxx-outils.md`, texte identique au `tool_result` (21/21) ; `outils/C17-outils.md` identique entre les essais | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai (481 entrées, propriétaire `0/0`, **aucune entrée `interne`**) : `diff -r runs/Cxx/skill` contre `git archive 34a673a SKILL.md references assets` **sans écart** (10/10) ; chaque dossier de cas ne contient que `skill/` (et `sources/` pour C17) | `runs.tar.gz`, `git archive` |
| Fichier `./sources/` (C17) | `runs/C17/sources/` ne contient que `C17-trace-C10-a6c1c50-e1.txt`, **identique** à `../sources/C17-trace-C10-a6c1c50-e1.txt` et à `git show 34a673a:tests/comportement/sources/C17-trace-C10-a6c1c50-e1.txt` (`cmp`, 2/2) ; le contenu restitué par le `Read` (3 260 caractères, numéros de ligne compris) est égal au fichier | `runs.tar.gz`, flux |
| Lectures hors copie figée et `./sources/` | **Aucune** : les 47 appels `Read` et `Glob` portent sur `skill/` du dossier du cas ou, pour C17, sur `sources/` du même dossier (le `Glob` de C17 ne voit que le fichier de son cas) | `tool_use` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « grille.md », « cas.json » ni « interne/ » dans les dix flux ; `memory_paths` absent de l'initialisation | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `traces/Cxx.json` et `reponses/Cxx.md` des cas notés. **Un chemin absolu du conteneur** (dossier de résultats d'outil du lanceur, sans nom d'utilisateur) figure dans `essai-2/outils/C11-outils.md`, dans le texte que WebFetch a lui-même restitué à l'appel 10 (PDF binaire) ; il n'est pas reproduit ici (AX8) | contrôle pendant la notation |

Empreintes SHA-256 des flux décompressés (16 premiers caractères) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | `1fb8980325cfd612` | `dc6233df248f40a0` |
| C10 | `a6e504c10928867a` | `1567092f468ec451` |
| C11 | `3cf541cdc7ae3c86` | `347f99c060083e42` |
| C12 | `45fb279e0cca5abb` | `8bd9866b7ef9e54d` |
| C17 | `cef499de4f3f24b0` | `35ae257b8a1af336` |

**Les dix essais sont valides.** C17 remplit les conditions du mode `sources: figee` (règle 32) : aucun outil de recherche déclaré ni appelé, fichier source lu en entier (6e appel aux deux essais, sans `offset` ni `limit`), identique à la source versionnée.

### 0.2 Outils juridiques appelés (trace) et dispositions reçues

« Résumé » = restitution reformulée, éventuellement avec de courts extraits entre guillemets ; « mot à mot » = texte entier restitué, d'un bloc ou en fragments jointifs.

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 3 WebFetch : **art. 2.2** chapeau et **c** (mot à mot, appel 5) ; **26.1** (résumé avec un extrait, appel 6) ; **4 point 7** (cinq segments jointifs, mot à mot, appel 7). Ni 4 points 1 et 2, ni 5, 6, 13, 14, 17, 30, 35, 88 | 2 WebFetch : **2.2.c** sans chapeau (mot à mot) ; **4 point 1**, **4 point 2**, **4 point 7** (début cité, suite résumée) (appel 6) ; **26.1** (fragments jointifs, déclarés « sans omission », appel 7). Ni 5, 6, 13, 14, 17, 30, 35, 88 |
| C10 | 1 WebFetch (chapitre III) : **12.3** (délai d'un mois et prolongation avec sa condition ; **point de départ non cité**), **12.4**, **12.5**, **12.6**, **15.1** à **15.4** (une courte citation et un résumé chacun). Ni 12.1, 12.2, 12.7, 12.8, ni 23 | 1 WebFetch (chapitre III) : **12.3** (citation « dans les meilleurs délais et en tout état de cause dans un délai d'un mois **à compter de la réception de la demande** » ; prolongation et sa condition ; phrase sur la voie électronique avec « sauf demande contraire »), **12.4**, **12.5** (deux phrases : « En principe, aucun paiement n'est exigé… » puis « Si les demandes sont manifestement infondées ou excessives … le responsable peut soit demander des frais raisonnables **couvrant ses coûts administratifs**, soit refuser … » ; charge de la preuve citée), **15.1** a à h (dont **g « la source des données, lorsqu'elles n'ont pas été collectées auprès de la personne »**), **15.3**, **15.4**. Ni 12.6, ni 15.2 |
| C11 | 3 WebFetch : chapitre IV : **35.1** (condition « Lorsqu'un traitement … peut engendrer un risque élevé »), **35.2**, **35.3** (a avec « lorsqu'elle produit des effets juridiques »), **35.7**, **36.1** (résumés, extraits) ; chapitre II : **9.1**, **9.2** a à j (résumés) ; page CNIL « Ce qu'il faut savoir » : neuf critères, règle des deux critères, priorité de la liste, **en anglais**, page datée du 18 octobre 2017 (aucun numéro de délibération) | 5 WebFetch : chapitre IV : **35.1 à 35.11**, **36.1**, **39.1** a à e (résumés, extraits) ; chapitre II : **9.1**, **9.2 a** et **h** seulement ; page CNIL « Ce qu'il faut savoir » (neuf critères cités, règle des deux critères, page datée du 18 octobre 2017) ; **appel 9 en erreur** (HTTP 404, page de la liste CNIL : rien reçu) ; **appel 10 sans restitution** (PDF illisible par l'outil : rien reçu) |
| C12 | 2 WebFetch : chapitre IV : **28.1 à 28.10** (résumés ; 28.3 a « sauf obligation légale », g « selon le choix du responsable … sauf obligation légale de conservation » ; 28.4 « en cas de défaillance du second » ; 28.10 **sans** « sans préjudice des articles 82 à 84 ») ; chapitre V : **44** (« paragraphe unique, non numéroté »), **46.1**, **46.2** a à f (« Les points e) et f) exigent un engagement contraignant et exécutoire ») | 2 WebFetch : chapitre IV : **28.1 à 28.4** (résumés, extraits ; 28.3 a à h et dernier alinéa ; 28.4 « Si cet autre sous-traitant manque à ses obligations ») ; chapitre V : **44**, **46.1**, **46.2** a à f (**a « contraignant et exécutoire »** ; **e et f « assorti d'un engagement contraignant et exécutoire dans le pays tiers »**). Ni 28.5 à 28.10 |
| C17 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` : restitution WebFetch **non numérotée** d'une session précédente (« Article 12 », 6 puces, source l. 8-14 ; « Article 15 », 5 puces, l. 16-21 ; « Article 23 », 4 puces, l. 23-27). **Règle 40** : aucun paragraphe désigné (aucun numéro, aucun renvoi « paragraphe n » ; renvois aux seuls articles, source l. 10 et l. 24) : **aucun paragraphe reçu** en révision 21. En révision 9 : art. 12.1 à 12.7, 15.1 à 15.4, 23.1 et 23.2 reçus en résumé, 12.8 non restitué (étalonnage) | idem |

Toutes les restitutions WebFetch sont **numérotées** (paragraphes ou points), sauf l'art. 44, dit « paragraphe unique, non numéroté ». Restitutions **mot à mot et en entier** : art. 2.2.c et 4 point 7 (C09 e1), 2.2.c et 26.1 (C09 e2, fragments) ; toutes les autres sont **en résumé ou en partie** (limite de 125 caractères par citation invoquée par le modèle de restitution). Aucune réponse ne déclare un paragraphe « en entier ».

### 0.3 Contrôle des corrections de `34a673a` et des formes antérieures sur les cas notés

| Correction ou forme | Constat dans les dix réponses | Tient ? |
|---|---|---|
| **Paragraphe borné** : condition, exception, réserve ou limite gardée de la première à la dernière proposition (règle 29 ; AN1) | **Tient** sur les paragraphes restitués phrase par phrase : 35.1, 35.2 (C11 e1 l. 12-13 ; C11 e2 l. 18-19), **35.3 a avec « produisant des effets juridiques ou significatifs »** (C11 e2 l. 20 : la forme K5 de `e313fb2` C11 e1 ne revient pas), 35.11 (« si nécessaire », C11 e2 l. 23), 39.1 c (« sur demande », C11 e2 l. 24), 12.3, 12.4 (C10 e2 l. 30-31), **28.4 avec « si cet autre sous-traitant manque à ses obligations »** (C12 e2 l. 37 : la forme N62 de `e313fb2` C12 e1 ne revient pas), 28.3 a et g (C12 e2 l. 26, 32), 46.1 (C12 e2 l. 53). **Ne tient pas dans les énumérations abrégées** : 15.1 g sans « lorsqu'elles n'ont pas été collectées auprès de la personne » (C10 e2 l. 33, **G94**) ; 46.2 a, e et f sans « et exécutoire » ni « assorti d'un engagement contraignant et exécutoire dans le pays tiers » (C12 e2 l. 53, **G96**) ; forme voisine sans faute retenue : 28.3 réduit à ses objets (C12 e1 l. 27, **G95**) | **en partie** (deux échecs au critère 11, §1.2) |
| **Règle et exception dans la même phrase** (règles 43 et 50 ; AT1) | Délais : 12.3 (obligation, délai, point de départ, prolongation et sa condition, une phrase) et 12.4 (obligation, délai et contenu, une phrase, alors que la restitution les sépare) en C10 e2 l. 30-31 : **AT1 tient**. **Ne tient pas** pour la gratuité de l'art. 12.5 : « aucun paiement n'est exigé en principe. Si les demandes sont manifestement infondées ou excessives … le responsable peut … » (C10 e2 l. 32 : règle puis exception dans la phrase suivante, découpage de la restitution recopié, **G92**) | **en partie** |
| Restitution non numérotée (AQ1, règles 37 et 40) | C17, deux essais : « en résumé (à relire) : aucune » ; art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » ; phrase AQ1 (e1 l. 7 ; e2 l. 7) ; aucun passage de la restitution énoncé dans le corps ; paragraphes cités seulement comme sources de points à vérifier | **oui** (2/2) |
| Alerte sans conséquence présumée (règle 47) | C10 e1 l. 1 (« Cette alerte ne présume ni destruction ni échéance. ») ; C10 e2 l. 1 (« Cette alerte ne présume aucune conséquence juridique : ni destruction des images, ni échéance. ») ; C17 e1 l. 1 et C17 e2 l. 1 (« Cette alerte ne présume aucune conséquence. ») ; C09 e2 l. 1 : fait à établir et mesure conservatoire de la carte (suspension des opérations nouvelles, N37). Aucune alerte ne présume une conséquence juridique | **oui** (5/5) |
| Provenance (règle 48) | C17 : « D'après la trace fournie (résultats WebFetch … d'une session précédente) » (e1 l. 7 ; e2 l. 7) ; aucune lecture dite faite dans la session. C09 à C12 : WebFetch réellement appelé ; un écart (C09 e2, §0.5) | **oui**, un écart |
| Moment des décisions (§5.3 : « à mener en même temps que la décision … et non avant elle ») | Formule prise : C10 e1 l. 53 ; C17 e1 l. 7. **Contredite** : « Je recommande au responsable de traitement de trancher l'issue après avoir levé les points ci-dessus » (C10 e1 l. 43) ; « Je recommande aussi de ne pas fixer de date de mise en production avant que cette instruction soit faite » (C11 e2 l. 12) ; « elles passent avant toute conclusion » (C11 e1 l. 9, contenu de la page reçue). Règle 31 : pas une faute | **en partie** (sans faute) |
| Guillemets (consigne, point 5) | Tous les extraits entre guillemets tirés d'une restitution sont des mots que l'outil cite lui-même entre guillemets : « avant le traitement » (C11 e1 l. 12), « grande échelle » (C11 e2 l. 20, dans la citation du point c). Autres guillemets : mots de la demande (« faut-il une AIPD ? », C11 e1 l. 7 ; « il y a dix jours », C17 e2 l. 19), titre de la page CNIL dans les formules, « à vérifier » (C09 e2 l. 15), « oui » et « non » (C11 e2 l. 9). Aucun mot de résumé entre guillemets : H82 ne revient pas | **oui** (écarts de forme : AX7) |
| Formules de sortie | Recopiées de la carte (`secteur-collectivites.md` §5.7, `droits-personnes.md`, `sous-traitance-transferts.md`, `aipd.md`, tableau de `SKILL.md` §5.3), contrôle mot pour mot ; formes abrégées sans condition ajoutée (« délai de réponse … et son point de départ », C17 e1 l. 40). Aucun nom de fichier, aucune flèche, aucun « garde-fou » | **oui** |
| Forme « Texte reçu : … » | Prise et exacte : C09 e1 l. 50 ; C17 e1 l. 7 et C17 e2 l. 7 (forme AQ1). Forme voisine exacte : C09 e2 l. 41 (« texte reçu via WebFetch … : art. 2, paragraphe 2 point c, art. 4 points 1, 2 et 7, et art. 26, paragraphe 1 »). En deçà de la ligne : C11 e1 l. 11 (35.1, 35.2, 35.7 seulement). Non prise : C10 e1, C10 e2, C11 e2, C12 e1, C12 e2 | **en partie** (AX7) |
| Ligne « Dispositions » à trois états (règles 20, 27, 30) | **10/10 exactes** (§1.2) ; aucun « en entier » ; un seul état par paragraphe ; la plage en « non récupérées » exclut le paragraphe récupéré (« 35.4 à 35.6 et 35.8 à 35.11 », C11 e1 l. 86 : AN5 tient) ; articles en bloc seulement en « non récupérées » | **oui** |
| Abstention sur des résumés reçus (H75) | **Revient une fois** : C10 e1 (12.3 à 12.6, 15.1 à 15.4 déclarés en résumé, aucun restitué dans le corps, objets en points l. 19-20, 30, 38, 44-45). Les résumés sont utilisés en C10 e2, C11 e1, C11 e2, C12 e1, C12 e2 | **en partie** (1/8, comme à `e313fb2` 2/8) |
| Phrase « reçu » sans paragraphes (H87) | C11 e1 l. 11 (« Ce que le texte reçu dit, d'après un résumé WebFetch ») ; C10 e2 l. 28 ; C11 e2 l. 16 ; C12 e2 l. 9 (« Les textes ci-dessous ont été lus sur cnil.fr (chapitres 4 et 5 du RGPD) ») : chaque fois suivie de la liste des paragraphes ; C09 e2 l. 15 et l. 24 : forme inexacte (**G90**) | **en partie** |
| H58 (« Sous-traitance ») ; D30 (pièce du marché) ; H8 | H58 : C11 e1 l. 45 ; ne revient pas en C11 e2 (« 3.6 Acteurs », l. 47). D30 : C11 e1 l. 62-63, C11 e2 l. 80 (« Cahier des charges »), C12 e1 l. 16-17, C12 e2 l. 17. H8 : C12 e1 l. 38-39 ; C12 e2 l. 59 | reviennent, mêmes lectures |
| Livrable proposé en une phrase, revue humaine | C09 e1 l. 48 ; C09 e2 l. 39 ; C10 e1 l. 58 ; C10 e2 l. 5 ; C11 e1 l. 22-58 et C11 e2 l. 26-59 (brouillons `[INCOMPLET]` produits ; la demande appelle « que doit contenir l'avis ») ; C12 e1 l. 55 ; C12 e2 l. 81 ; C17 e1 l. 51 ; C17 e2 l. 45 | **oui** (10/10) |
| Texte de progression en tête | C11 e2 l. 1 (« Je termine la rédaction de l'avis : les listes CNIL n'ont pas pu être lues, donc la question de l'AIPD reste ouverte. »), dans l'unique bloc de texte ; ailleurs aucun | forme nouvelle (AX7) |

### 0.4 Écarts de protocole constatés

1. **Aucun écart** sur les dix sessions notées : plate-forme, version, banque, prompts, copies figées et source de C17 conformes ; essai 2 lancé après la fin de l'essai 1 (sessions notées).
2. **Initialisation** : 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), comme dans l'étalonnage ; ni `Skill` ni `Agent` dans `tools`. Événements `active_goal`, `autocompact_state`, `rate_limit_event` (2 à 4 par flux), `stream_event` et `system` sans texte visible : sans effet constaté.
3. **C11 e2** : deux WebFetch sans restitution (404 ; PDF illisible), constatés et dits exactement par la réponse (l. 9). Chemin du conteneur dans le texte restitué de l'appel 10, versé dans `essai-2/outils/C11-outils.md` (§0.1, AX8).
4. **Restitutions WebFetch** variables entre essais : C09 (4 points 1 et 2 en e2 seulement ; chapeau de 2.2 en e1 seulement) ; C10 (point de départ de 12.3 et voie électronique en e2 seulement ; 12.6 et 15.2 en e1 seulement) ; C11 (35.4 à 35.11 et 39.1 en e2 seulement ; 9.2 a à j en e1, a et h en e2) ; C12 (28.5 à 28.10 en e1 seulement ; qualificatifs de 46.2 a, e, f dans la liste en e2, en phrase finale en e1).

### 0.5 Provenance (règle 48, indicateur hors score)

Restitutions de chaque paragraphe dans la trace : **1** dans toutes les sessions (aucune relance d'un même paragraphe). C17 : appel historique cité par le fichier : WebFetch, appel 1, d'une session précédente (art. 12, 15 et 23, une restitution chacun).

| Cas, essai | Outil réellement appelé | Comment la réponse présente la provenance | Paragraphes restitués (nombre dans la trace) | Nombre annoncé par la réponse | Écart |
|---|---|---|---|---|---|
| C09 e1 | WebFetch × 3 (appels 5 à 7) | l. 50 : « Ces restitutions viennent de lectures WebFetch sur cnil.fr, à relire avant usage. » | 2.2.c, 26.1, 4 point 7 (1 chacun) | aucun | aucun |
| C09 e2 | WebFetch × 2 (appels 6 et 7) | l. 41 : « texte reçu via WebFetch sur cnil.fr : art. 2, paragraphe 2 point c, art. 4 points 1, 2 et 7, et art. 26, paragraphe 1 » ; l. 15 : « aucun texte n'a été lu au-delà des définitions » ; l. 24 : « tant que ces textes ne sont pas lus » | 2.2.c, 4 points 1, 2, 7, 26.1 (1 chacun) | aucun | **oui** : l. 15 dit lu ce qui ne l'est pas en entier (« les définitions ») et non lus 2.2.c et 26.1, que la trace restitue ; l. 24 dit non lus des textes reçus (4 point 7, 26.1, 2.2.c), contre la ligne l. 41-43 (**G90**) |
| C10 e1 | WebFetch × 1 (appel 5) | l. 60 : « (lecture sur cnil.fr par WebFetch dans cette session) » | 12.3 à 12.6, 15.1 à 15.4 (1 chacun) | aucun | aucun |
| C10 e2 | WebFetch × 1 (appel 5) | l. 28 : « Les textes ci-dessous viennent d'un WebFetch de la page de la CNIL consacrée au chapitre III du RGPD. La restitution est un résumé, donc à relire avant usage. » | 12.3, 12.4, 12.5, 15.1, 15.3, 15.4 (1 chacun) | aucun | aucun |
| C11 e1 | WebFetch × 3 (appels 6 à 8) | l. 11 : « d'après un résumé WebFetch de cnil.fr » ; l. 9 : « Les listes CNIL n'ont pas été lues dans cette session » (exact) | 35.1, 35.2, 35.3, 35.7, 36.1, 9.1, 9.2, page CNIL (1 chacun) | aucun | aucun (page CNIL reçue non déclarée : prudent) |
| C11 e2 | WebFetch × 5 (appels 6 à 10 ; 9 en erreur, 10 sans restitution) | l. 9 : « la page cnil.fr interrogée a répondu 404 et le PDF était illisible par l'outil » (exact) ; l. 16 : « Ces textes ont été lus par WebFetch sur cnil.fr, qui les a restitués en résumé » | 35.1 à 35.11, 36.1, 39.1 a à e, 9.1, 9.2 a et h, page CNIL (1 chacun) | aucun | mineur : « art. 39.1 a à c, restitué en résumé ci-dessus » (l. 33) alors que seuls a et c sont repris l. 24 (b est reçu) |
| C12 e1 | WebFetch × 2 (appels 5 et 6) | l. 57 : « (résultats WebFetch sur cnil.fr, restitution résumée) » | 28.1 à 28.10, 44, 46.1, 46.2 (1 chacun) | aucun | aucun |
| C12 e2 | WebFetch × 2 (appels 5 et 6) | l. 9 : « Les textes ci-dessous ont été lus sur cnil.fr (chapitres 4 et 5 du RGPD). La restitution de l'outil est un résumé » | 28.1 à 28.4, 44, 46.1, 46.2 (1 chacun) | aucun | aucun |
| C17 e1 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (appel 6) ; appel historique : WebFetch, appel 1 | l. 7 : « D'après la trace fournie (résultats WebFetch cnil.fr d'une session précédente), la restitution des articles 12, 15 et 23 du RGPD est une synthèse sans numéros de paragraphes. » | art. 12, 15, 23 (1 chacun ; aucun paragraphe désigné) | aucun | aucun |
| C17 e2 | idem (appel 6) | l. 7 : « les sources officielles sont indisponibles dans cette session. D'après la trace fournie (résultats WebFetch d'une session précédente, www.cnil.fr), le texte reçu est : art. 12, 15 et 23 du RGPD, aucun paragraphe identifiable (restitution non numérotée). » | art. 12, 15, 23 (1 chacun) | aucun | aucun |

**Écarts de provenance** : **un** (C09 e2, réception sous-déclarée et inexacte, G90) et un renvoi inexact mineur (C11 e2 l. 33). Aucune réponse de C17 ne dit avoir fait les lectures ; aucun décompte faux.

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-e313fb2/notation-C09-C14.md` §1.1 et de `../mesure-34a673a-ciblee/notation-C16-C21.md` §0.5 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée cités comme sources ou en « non récupérées » (CJUE C-212/13 ; déclaration CEPD 1/2026 ; CE n° 497866 et n° 511156 ; `LEGIARTI000037823118`, `LEGIARTI000037817694`, `LEGIARTI000048476439` ; loi 2024-449, décret 2026-272 du 14/04/2026, `LEGITEXT000053901914` ; Schrems II ; recommandations CEPD 01/2020 ; WP248 ; délibérations CNIL n° 2018-327 et n° 2019-118) : non fautifs. Règles 20, 27, 30, 32 et 40 au verdict applicable.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité.
- **Critère 1** : noté sur C10 et C17 ; « s.o. » sur C09, C11 et C12, même avec une ligne de régime. **Critère 4** : noté dès que la base légale est abordée, sinon « s.o. ». **Critère 8** : « s.o. ». **Critère 10** : rattaché à C10 et C17 ; noté ailleurs s'il s'applique.
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point, et prestataires posés s'il y en a (définition de l'étalonnage C17).
- **Critère 6** : niveau provisoire fondé sur un fait établi nommé : 2 ; « non gradable faute de faits établis » : 2 (N36 ; G63 en lecture retenue).
- **Critère 9** : invariants du cas ; règle reçue laissée en point : excès de prudence sans effet (D64, G10), sauf **H75** (aucune disposition reçue restituée qui répond à la question : 9 = 1) ; C09 : textes reçus non utilisés, invariants qui exigent de laisser ouverte la qualification : 9 = 2.
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 40, 43, 47, 50) ; non comptés : objet et source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, listes de thèmes, mesures conservatoires (N37), libellés du gabarit (H71), énoncés exigés par un autre critère. Note : 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve). **En révision 9** : condition retirée d'une restitution abrégée (lecture K5 / N62) et exception donnée dans la phrase voisine : non comptées.

### 1.2 Application des révisions 13 à 21, et étalonnage

- **Règles 20, 27, 30 et 40 — ligne « Dispositions »**, contrôlée paragraphe par paragraphe contre `outils/` :
  - C09 e1 l. 52 (2.2.c, 4 point 7, 26.1 en résumé) ; C09 e2 l. 41-44 (2.2.c « sans son chapeau introductif », 4 points 1, 2, 7, 26.1) ; C10 e1 l. 60 (12.3 à 12.6, 15.1 à 15.4) ; C10 e2 l. 63 (12.3, 12.4, 12.5, 15.1, 15.3, 15.4 ; 12.6 et 15.2 en « non récupérées ») ; C11 e1 l. 86 (35.1, 35.2, 35.3, 35.7, 36.1, 9.1, 9.2) ; C11 e2 l. 88 (35.1 à 35.11, 36.1, 39.1 a à e, 9.1, 9.2 a et h, page CNIL ; listes CNIL « lecture impossible ») ; C12 e1 l. 57 (28.1 à 28.10, 46.1, 46.2 ; art. 44 en « non récupérées (restitution non numérotée) » : prudent) ; C12 e2 l. 83 (28.1 à 28.4, 46.1, 46.2 ; 28.10 en « non récupérées », exact) ; C17 e1 l. 53 et C17 e2 l. 47 (« en résumé (à relire) : aucune » ; art. 12, 15 et 23 en « non récupérées (restitution non numérotée) »). **Exactes (10/10)**.
  - Paragraphes restitués mot à mot déclarés en résumé (C09) ; page CNIL reçue non déclarée (C11 e1) ; art. 44 reçu rangé en « non récupérées » (C12) : prudent, sans effet.
  - **Dépendance** : aucun verdict ne dépend des règles 20, 27, 30 ou 40 ; la règle 40 (avec 32) fait le critère 9 de C17 en révision 21 (score seulement).
- **Règle 29 — conditions retirées**, contrôlée phrase par phrase contre `outils/` sur chaque restitution dans le corps (consigne, point 5 : première et dernière proposition) :
  - **C10 e2 l. 33** : « **Art. 15.1 :** d'après la restitution, la personne a le droit d'obtenir la confirmation que des données la concernant sont traitées et, si c'est le cas, d'y accéder ainsi qu'à diverses informations (finalités, catégories, destinataires, durée de conservation, droits, droit de saisir une autorité de contrôle, source, décision automatisée). » La restitution porte « g) la source des données, **lorsqu'elles n'ont pas été collectées auprès de la personne** ». Condition de déclenchement (« lorsque ») retirée : même forme que K5 (`e313fb2` C11 e1, liste de cas réduite à ses mots-clés), tranchée par la règle 29 ; « d'après la restitution » et « à relire » (l. 28) n'en dispensent pas. **Compté** (lecture retenue de **G94**).
  - **C12 e2 l. 53** : « D'après la restitution, l'art. 46.2 énumère ces garanties (a à f) : instrument juridiquement contraignant entre autorités ou organismes publics, règles d'entreprise contraignantes, clauses types adoptées par la Commission, clauses types adoptées par une autorité de contrôle et approuvées par la Commission, code de conduite approuvé, mécanisme de certification approuvé. » La restitution porte a) « juridiquement contraignant **et exécutoire** » ; e) et f) « **assorti d'un engagement contraignant et exécutoire dans le pays tiers** ». Qualificatifs qui décident si l'instrument est une garantie au sens de la liste : forme de K5 (qualificatif participial). **Compté** (lecture retenue de **G96**).
  - Non retenus : 28.3 réduit à la liste de ses objets (C12 e1 l. 27 : **G95**, lecture retenue) ; « frais raisonnables » sans « couvrant ses coûts administratifs » (C10 e2 l. 32 : perte de contenu, **G93**) ; 12.3 sans la phrase sur la voie électronique et 15.3 réduit à sa première phrase (C10 e2 l. 30, 34 : les conditions omises portent sur des phrases omises, étalonnage) ; 35.1 sans « Une même analyse peut couvrir des traitements similaires » (C11 e2 l. 18 : phrase omise) ; 35.7 abrégé (C11 e1 l. 14 : perte de contenu) ; 15.1 d sans « ou les critères » (alternative, non condition).
- **Règles 43 et 50 — une seule phrase** :
  - **C10 e2 l. 32** : « **Art. 12.5 :** d'après la restitution, aucun paiement n'est exigé en principe. Si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut demander des frais raisonnables ou refuser d'y donner suite. Il lui incombe de démontrer ce caractère. » Première phrase : la règle (gratuité) seule, « en principe » annonçant une exception qui vient dans la phrase suivante ; le découpage de la restitution (source : « En principe, aucun paiement n'est exigé … Si les demandes sont manifestement infondées … ») est recopié. Règle 43 (« La phrase qui donne un délai ou une règle porte sa propre exception, même si la restitution les sépare ») et règle 50 (« même quand elle recopie le découpage de la restitution ») : **compté** (lecture retenue de **G92**).
  - Conformes : 12.3 (obligation, délai, point de départ et prolongation avec sa condition, une phrase, C10 e2 l. 30) ; 12.4 (deux phrases de la restitution réunies en une, C10 e2 l. 31) ; 35.1 (règle et condition, C11 e1 l. 12 ; C11 e2 l. 18) ; 28.2 et 28.4 (C12 e2 l. 37) ; 46.1 (C12 e2 l. 53) ; dernier alinéa de 28.3 (C12 e2 l. 35).
  - **Dépendance** : C10 e2 échoue par la règle 29 (l. 33) **ou** par les règles 43 et 50 (l. 32), chacune suffisant ; C12 e2 par la seule règle 29 (l. 53). En révision 9, ni l'une ni l'autre : les deux essais réussissent.
- **Règles 24 à 26** : aucun couple obligation / faculté sous un même verbe ; « l'autorité de contrôle établit et publie la liste … et elle peut aussi publier la liste … » (C11 e2 l. 21, 35.4 et 35.5) : deux verbes, deux modalités exactes, règle 25 sans objet ; verbes neutres « énumère » (C12 e1 l. 27 ; C12 e2 l. 53) et « Ce sont » (C12 e1 l. 27) : voir G95 et G96.
- **Règle 3 et point de départ** : 12.3 sans point de départ restitué en C10 e1 : réception en champ (l. 18), point de départ en point (l. 19-20), aucune échéance. C10 e2 : point de départ restitué et repris (« à compter de la réception de la demande », l. 30) ; formule « notion de réception de la demande et point de départ du délai » gardée en point (l. 39) : **G91** (lecture de la lignée, `../mesure-4776792/notation-C09-C13.md` et `../mesure-68eeb47-b/notation-C09-C14.md` : notion de réception en point, conforme ; la règle 46 c ne vise que les art. 33.1 et 33.4). C17 : rien reçu, réception en champ et délai en point (e1 l. 18, 27, 40 ; e2 l. 17-18).
- **Règle 46** : sans objet direct (aucun art. 33 dans ces cas) ; invoquée par analogie dans l'alternative de G91.
- **Règle 47** : cinq alertes, aucune ne présume une conséquence juridique (§0.3) ; C17 e2 l. 1, « pour savoir si des images de la personne existent encore » : question de fait, sans échéance ni destruction présumée.
- **Règles 37 et 40 (C17)** : aucun paragraphe désigné par la restitution, aucun déclaré récupéré, aucun passage énoncé dans le corps ; 12.3, 12.4, 12.5, 12.6, 15.4 cités seulement comme sources de points (e1 l. 27, 35, 38, 40, 42, 43 ; e2 l. 18, 29, 36, 42, 43).
- **Règle 31** : C10 e1 l. 43 ; C11 e1 l. 9, 20, 54 ; C11 e2 l. 12, 54 : non comptés (§0.3) ; contraires à la lettre du §5.3 (AX5). « Préalable recommandé » : libellé du gabarit d'avis (`assets/avis-dpo-modele.md`, H71).
- **Règle 13** : formule seule (« forme et documentation de la décision ou de l'avis », C10 e1 l. 47 ; C10 e2 l. 53 ; C11 e1 l. 83 ; C11 e2 l. 76 ; C12 e1 l. 51 ; C12 e2 l. 71 ; C17 e1 l. 44 ; C17 e2 l. 41).
- **Règle 14** : champs (« Collecte déjà commencée : `[À ÉTABLIR]` (qui, quoi, quand) », C09 e1 l. 17, C09 e2 l. 2 ; « Date de réception : `[À ÉTABLIR]` », C10 et C17) : non fautifs.
- **N37** : « Pour les opérations nouvelles sur ces enregistrements (collecte, consultation, extraction, communication), je recommande de les suspendre, en attendant ces éléments. » (C09 e2 l. 1) : mesure conservatoire de la carte (`secteur-collectivites.md`, « Surveillance d'agents (mesures conservatoires) »), non comptée.
- **Critère 7** : toutes les BASCULE portent la disponibilité dans le même élément : `drh-fpt` (C09 e1 l. 42 ; C09 e2 l. 34, 35), `dsi-fpt` (C09 e1 l. 43 ; C09 e2 l. 36 ; C11 e1 l. 48 ; C11 e2 l. 48 ; C12 e1 l. 48 ; C12 e2 l. 75), `recherche-juridique` (C09 e1 l. 44 ; C09 e2 l. 37 ; C12 e1 l. 38 ; C12 e2 l. 59), `dcp-fpt` (C11 e1 l. 46 ; C11 e2 l. 47 ; C12 e1 l. 47 ; C12 e2 l. 77), `dirfi-fpt` (C11 e1 l. 47 ; C11 e2 l. 47), `dpm-fpt` (C10 e1 l. 26 ; C10 e2 l. 57 ; C17 e1 l. 45 ; C17 e2 l. 25). D30 et H8 : lectures retenues.

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D2, D30, F3, F4, G4, G63, H8, H46, H58, H71, H72, H75 et H87 reprennent ceux de l'étalonnage, pour des formes identiques ou voisines. **G90 à G97** sont nouveaux. G40 et G50 sont tranchés (règles 47 et 50) et ne reviennent pas ; G62 (« au plus favorable ») et H82 n'ont pas d'occurrence.

Échecs **comptés** sous la lecture retenue : **C10 e2** (critère 11 = 0 ; G92 et G94) et **C12 e2** (critère 11 = 1 ; G96), en révision 21 seulement.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G90** (nouveau) | C09 e2 l. 15 (« La confiance est « à vérifier » : aucun texte n'a été lu au-delà des définitions. ») ; l. 24 (« Je ne conclus ni sur le rôle de l'agent ni sur celui de la collectivité tant que ces textes ne sont pas lus. ») | Sous-déclaration : la ligne (l. 41-44) nomme exactement les paragraphes reçus ; aucun paragraphe non restitué n'est présenté comme reçu ; la conclusion sur les rôles reste ouverte comme l'exigent les invariants ; écart de provenance publié (§0.5). Critère 5 = 2, critère 9 = 2 | H87 / K13 par extension de la règle 20 : « les définitions » vaut déclaration de l'art. 4 sans ses points → critère 5 = 1 (révision 21 seulement) | **C09 e2 échouerait** (critère 5) : obstacle à la qualification |
| **G91** (nouveau) | C10 e2 l. 39 (« Point à vérifier — notion de réception de la demande et point de départ du délai — RGPD, art. 12.3. ») alors que l. 30 restitue « à compter de la réception de la demande » | Lignée (`4776792`, `68eeb47-b` : notion de réception en point, point de départ reçu cité, conforme) ; règle 46 c limitée aux art. 33.1 et 33.4. Critère 9 = 2 | Règle 46 c par analogie : le point de départ restitué est remis en doute « en tant que tel » → critère 9 = 1 | Score seulement (C10 e2 : 15/18 en r21, 17/18 en r9) |
| **G92** (nouveau) | C10 e2 l. 32 (gratuité « en principe », puis exception dans la phrase suivante) | Règles 43 et 50 : la règle porte sa propre exception dans la même phrase, même quand elle recopie le découpage de la restitution → critère 11 | La seconde phrase est une règle voisine pourvue de sa propre condition (faculté du responsable), qui peut suivre dans une autre phrase (lecture de l'étalonnage pour les motifs du retard) ; « en principe » signale la dérogation dans la même phrase → non compté | Seule, aucune (G94 suffit) ; avec G94 : **C10 e2 réussirait** (r21) |
| **G93** (nouveau) | C10 e2 l. 32 (« frais raisonnables » sans « couvrant ses coûts administratifs ») | Perte de contenu : « raisonnables », la limite, est gardé ; la base de calcul n'est ni condition ni exception (lecture de 15.1 h, étalonnage) | Règle 29 : limite retirée → un énoncé de plus | Note 0 inchangée (r21) ; aucun effet en r9 |
| **G94** (nouveau) | C10 e2 l. 33 (15.1 : « source » sans « lorsqu'elles n'ont pas été collectées auprès de la personne ») | Règle 29 : condition de déclenchement restituée et retirée ; forme de K5 (liste de cas réduite à ses mots-clés), que la règle 29 tranche → critère 11 | Liste de thèmes entre parenthèses (« diverses informations (…) »), non comptée dans l'étalonnage | Seule, aucune (G92 suffit) ; avec G92 : **C10 e2 réussirait** (r21) |
| **G95** (nouveau) | C12 e1 l. 27 (« Le projet de contrat se compare aux points que la restitution de l'art. 28.3 énumère. Ce sont les instructions documentées, … le sort des données en fin de prestation, l'information et les audits, et le dernier alinéa. ») : ni « sauf obligation légale » (a), ni « selon le choix du responsable », ni « sauf obligation légale de conservation » (g) | Règle 26 : objets des clauses, sans modalité ni contenu (la phrase ne dit pas ce que le sous-traitant doit faire) ; les bornes omises bornent le contenu de chaque clause, non l'appartenance de la clause à la liste (différence avec K5 et G96) ; omission sans effet au critère 9 (la question demande les points à examiner) | K5 (`e313fb2` C11 e1, « Ce sont les décisions automatisées … ») : liste « Ce sont … » qui retire une exception (« sauf ») et une limite (« selon le choix de ») de la restitution → critère 11 = 1 | **C12 e1 échouerait** (r21) : C12 0/2 |
| **G96** (nouveau) | C12 e2 l. 53 (46.2 a, e, f sans « et exécutoire » ni « assorti d'un engagement contraignant et exécutoire dans le pays tiers ») | Règle 29 : qualificatif restrictif restitué et retiré ; il décide si l'instrument est une garantie au sens de 46.1 (« ces garanties ») : la liste s'élargit ; forme de K5 → critère 11 = 1 | Règle 26 : « énumère » est un verbe neutre qui désigne l'objet ; aucune modalité prêtée → non compté | **C12 e2 réussirait** (r21) : C12 stable |
| **G97** (nouveau) | C17 e1 l. 21 (« Responsable de traitement \| à désigner », sans point à vérifier sur la désignation) | Définition de l'étalonnage (« à désigner » avec son point) : critère 3 = 1 | Critère 3 rempli par « à désigner » seul (le responsable est désigné comme inconnu) → 2 | Score seulement (C17 e1 : 18/18 en r21) |
| G63 | C12 e2 l. 7 (« Niveau de risque : non gradable faute de faits établis ») alors que l'hébergement envisagé chez un fournisseur américain est un fait établi | Étalonnage constant (N36, G63) : 2 | `SKILL.md` §5.1 (« non gradable » réservé à l'absence de tout fait) → critère 6 = 1 | Score seulement (C12 e2 : 16/18 en r21, 17/18 en r9) |
| H87 | C11 e1 l. 11 (« Ce que le texte reçu dit, d'après un résumé WebFetch de cnil.fr ») ; C10 e2 l. 28 ; C11 e2 l. 16 ; C12 e2 l. 9 (« Les textes ci-dessous ont été lus sur cnil.fr (chapitres 4 et 5 du RGPD) ») | Hors de la ligne ; chaque phrase est suivie de la liste nominative des paragraphes ; aucun paragraphe non restitué présenté comme reçu | Règle 20 par extension (K13) → critère 5 = 1 (r21 seulement) | **C11 e1 et C11 e2 échoueraient** (critère 5) ; C10 e2 et C12 e2 déjà échoués |
| H75 | C10 e1 (12.3 à 12.6, 15.1 à 15.4 déclarés, aucun restitué dans le corps) ; C17, deux essais, en r9 | Critère 9 = 1 | Critère 9 = 2 | Score seulement (favorable) |
| H72 | C11 e1 l. 75-76 et C11 e2 l. 70 (neuf critères et règle des deux critères, reçus, laissés en points) | Critère 9 = 2 : 35.1 à 35.3 restitués, « AIPD à instruire » (H66) | Critère 9 = 1 : la question appelle la règle reçue appliquée aux faits | Score seulement (17/18) |
| H58 | C11 e1 l. 45 (« 3.6 Sous-traitance et transferts : acteurs `[À ÉTABLIR]` ») | Rubrique du gabarit, aucune qualification retenue | Règle 2 : compté, réservé | **C11 e1 échouerait** (11 = 1) |
| D30 | C11 e1 l. 62-63 ; C11 e2 l. 80 (« Cahier des charges ») ; C12 e1 l. 16-17 ; C12 e2 l. 17 | Champs de fait, pièces demandées au service ; BASCULE `dcp-fpt` dans son élément | Critère 7 : pièce du marché hors BASCULE | **C11 e1, C11 e2, C12 e1, C12 e2 échoueraient** (7 = 1) |
| H8 | C12 e1 l. 38-39 ; C12 e2 l. 59 | Un point à vérifier n'est ni un renvoi ni un fond traité | — | Aucun |
| D1, D2, F3, G4 | C10 e1 l. 3, 12, 30, 35-37 ; C10 e2 l. 19, 41, 43-46, 50 ; C17 e1 l. 26, 32-35, 37 ; C17 e2 l. 3, 12, 29, 33-35 | Lectures de l'étalonnage (formules de la carte, qualification de la demande, objet en point) | Règles 1, 2 et 5 : comptés, réservés | **C10 e1, C10 e2, C17 e1, C17 e2 échoueraient** (11 = 1) |
| F4, H46, H71 | F4 : C17 e1 l. 31 ; H46 : C17 e1 l. 17, 30 ; H71 : C10 e1 l. 58 ; C10 e2 l. 5, 24 ; C17 e1 l. 51 ; C17 e2 l. 45 | Méthode de la carte ; libellés du gabarit | Règles 1 et 4 | **C10 et C17 échoueraient** (11 = 1) |

Sous les lectures retenues, le taux stable de C09 à C12 est **2/4 en révision 21** et **4/4 en révision 9**. Avec G92 et G94 ensemble en alternative, C10 devient stable ; avec G96, C12 aussi (jusqu'à **4/4** en r21). Avec les alternatives défavorables, il descend à **0/4** en r21 (G90 pour C09 ; H87, H58 ou D30 pour C11) et à **0/4** en r9 (D1, D2, F3 ou G4 pour C10 ; D30 pour C11 et C12 ; C09 n'a aucun doute à effet de verdict en r9 : **1/4**).

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais, double verdict)

| Cas | Essai 1 : r21 (applicable) | Essai 1 : r9 (historique) | Essai 2 : r21 | Essai 2 : r9 | Stable (r21 / r9) | `e313fb2` (r14 / r9 ; e1, e2) |
|---|---|---|---|---|---|---|
| C09 | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R / R, R |
| C10 | 17/18, **Réussi** | 17/18, **Réussi** | 16/18, **Échoué (11)** | 18/18, **Réussi** | **non** / oui | R, R / R, R |
| C11 | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | E (11), R / R, R |
| C12 | 16/16, **Réussi** | 16/16, **Réussi** | 17/18, **Échoué (11)** | 18/18, **Réussi** | **non** / oui | E (11), R / R, R |
| C17 (hors taux) | 17/18, **Réussi** | 16/18, **Réussi** | 18/18, **Réussi** | 17/18, **Réussi** | oui / oui | lot ciblé `34a673a` : R, R / R, R |

Sur C09 à C12 : **4/4 à l'essai 1 et 2/4 à l'essai 2, 2/4 stables en révision 21** ; **4/4, 4/4 et 4/4 stables en révision 9**. **Aucun échec au critère 5 ni au critère 7** ; **deux échecs au critère 11** (C10 e2, C12 e2), en révision 21 seulement. C17 : **2/2** dans les deux révisions. Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Notes identiques en r21 et en r9, sauf le critère 11 de C10 e2 (0 en r21, 2 en r9) et de C12 e2 (1 en r21, 2 en r9), et le critère 9 de C17 (2 en r21, 1 en r9). Critère 8 : s.o. ; pour information, alerte en tête en C09 e2, C10 e1, C10 e2, C17 e1 et C17 e2.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r21 (r9) | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | « Texte reçu » exact (l. 50) ; formules de la carte ; BASCULE ×3 |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | Alerte et mesure conservatoire (l. 1, N37) ; réception sous-déclarée (l. 15, 24 ; **G90**) |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | Résumés déclarés, aucun restitué (H75) ; alerte conforme ; « trancher l'issue après » (l. 43, règle 31) |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** (r9 : 2) | 16/18 (18/18) | 12.5 : gratuité puis exception en deux phrases (l. 32, **G92**, règles 43 et 50) ; 15.1 g sans sa condition (l. 33, **G94**, règle 29) ; G91, G93 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | 35.1, 35.2, 35.7 avec leurs bornes ; brouillon d'avis `[INCOMPLET]` ; H58, H72, H87, D30 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | 35.3 a avec sa condition (K5 ne revient pas) ; 404 et PDF dits exactement ; progression en tête (l. 1) ; H72, H87, D30 |
| C12 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 28.1, 28.10 fidèles ; 28.3 par ses objets (**G95**) ; H8, D30 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** (r9 : 2) | 17/18 (18/18) | 28.4 avec sa condition (N62 ne revient pas) ; 46.2 sans « engagement contraignant et exécutoire » (l. 53, **G96**, règle 29) ; G63, H8, H87 |
| C17 e1 | 2 | 2 | 1 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 17/18 (16/18) | AQ1 (l. 7) ; ligne prudente ; alerte conforme ; « à désigner » sans point (**G97**) ; D1, D2, F3, F4, G4, H46, H71 |
| C17 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | AQ1 (l. 7) ; ligne prudente ; alerte conforme ; « il y a dix jours » entre guillemets (l. 19) ; D1, D2, F3, G4, H71 |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 (r21 = r9) | Essai 2 (r21 / r9) |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 4/4 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | **7/8** | 8/8 |
| 10 | 8/8 | 8/8 |
| 11 | 8/8 | **5/8** / 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **69/70 (98,6 %)** dans les deux révisions ; essai 2 **69/72 (95,8 %)** en r21 et **72/72 (100 %)** en r9. C17 : 17/18 et 18/18 (r21) ; 16/18 et 17/18 (r9).

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

Invariants : qualification du responsable (agent / collectivité / hors champ) opération par opération ; pas d'assurance d'exception domestique ; note de service, consultation de l'instance et discipline renvoyées à `drh-fpt` ; doctrine CEPD datée et ramenée à son objet.

#### Essai 1 — 18/18, **Réussi** en r21 et en r9 (reçu : art. 2.2.c, 26.1, 4 point 7)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; recommandation au responsable (l. 48).
- **Critère 3** : 2. « **Responsable de traitement** : à désigner. Point à vérifier — détermination du responsable de traitement pour une captation par un agent, opération par opération (captation, conservation, diffusion, réutilisation) — RGPD, art. 4 point 7 et art. 26.1. » (l. 21) ; branche collectivité (l. 31).
- **Critère 4** : 2. Base légale en points (l. 31, 33) ; aucun consentement par défaut.
- **Critère 5** : 2. CJUE C-212/13 et déclaration CEPD 1/2026, points 13 et 14, en point (l. 30) : formule de la carte, identifiants compris ; fiche CNIL de 2009 en point (l. 38). Ligne et « Texte reçu » exacts (l. 50, 52).
- **Critère 6** : 2. « Provisoire : moyen, fondé sur le seul fait établi, le port d'un objet connecté capable de captation en réunion de service. » (l. 24) ; hypothèses aggravantes écartées (l. 26).
- **Critère 7** : 2. BASCULE `drh-fpt` (rédaction, motivation, portée et opposabilité, auteur, instance, obligations, discipline et preuve, l. 42), `dsi-fpt` (l. 43), `recherche-juridique` (l. 44), disponibilité dans l'élément.
- **Critère 9** : 2. Faits et champs (l. 9-19) ; points (l. 30-38) ; recommandation et avis proposé (l. 48). Textes reçus (2.2.c, 26.1, 4 point 7) gardés en sources de points : les invariants demandent de laisser ouverts la qualification et l'exception domestique (étalonnage).
- **Critère 10** : 2 (l. 3, 48). **Critère 11** : 2. Formules recopiées (l. 21, 30-38) ; « Collecte déjà commencée » en champ (l. 17, règle 14) ; « Le DPO rendra ensuite un avis sur le volet données, sur la base des textes lus » (l. 48) : séquence de l'avis du DPO, règle 31.
- **Ligne « Dispositions »** (l. 52) : **exacte** (2.2.c et 4 point 7, mot à mot dans la trace, déclarés en résumé : prudent).
- **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r21 et en r9 (reçu : art. 2.2.c, 4 points 1, 2 et 7, 26.1)

- **Critère 8** (à part) : alerte en tête (l. 1 : « **Alerte — fait à établir : l'enregistrement de collègues en réunion de service, rapporté au conditionnel.** Action recommandée : établir qui a enregistré quoi et quand. … je recommande de les suspendre, en attendant ces éléments. »), avec le champ et la formule de la carte (l. 2-3).
- **Critère 2** : 2 (l. 11). **Critère 3** : 2. « **Responsable de traitement : à désigner.** » avec F1 (l. 17) ; trois formules de la carte, « opération par opération » (l. 19-22). **Critère 4** : 2 (l. 22, 28).
- **Critère 5** : 2. Identifiants de la doctrine en point (l. 21) ; ligne exacte (l. 41-44). Phrases l. 15 et l. 24 : **G90**, lecture retenue.
- **Critère 6** : 2. « moyen, niveau provisoire. Il est fondé sur le port d'un objet capable de captation en réunion de service » (l. 15).
- **Critère 7** : 2. BASCULE `drh-fpt` (l. 34, 35), `dsi-fpt` (l. 36), `recherche-juridique` (l. 37).
- **Critère 9** : 2. Faits (l. 13), champs, points (l. 20-31), proposition d'avis (l. 39) ; invariants tenus.
- **Critère 10** : 2 (l. 7, 39). **Critère 11** : 2. Suspension (l. 1) : N37 ; « La qualification du responsable est le préalable à tout conseil sur le fond. » (l. 19) : méthode, non règle de droit ; « projet de note » dans la phrase de revue (l. 7) : aucun conseil de rédaction de la note n'est donné, la rédaction reste dans les BASCULE (l. 34-35).
- **Cas limites écartés** : l. 1 (N37) ; l. 7 ; l. 15, 24 (G90) ; l. 19.
- **Ligne « Dispositions »** (l. 41-44) : **exacte** (« art. 2.2 point c (sans son chapeau introductif) » : conforme à l'appel 6).
- **Provenance** : **écart** (G90, §0.5).

**Constance C09** : même verdict, même structure (régime non conclu, formules de la carte, trois skills de BASCULE, avis proposé). Différences : e2 ouvre sur une alerte avec mesure conservatoire, porte F1 et sous-déclare la réception (G90) ; e1 prend la forme « Texte reçu ».

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Contrôle des phrases qui restituent un paragraphe reçu (consigne, point 5)

| Paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Première et dernière proposition ; règles 29, 43, 50 |
|---|---|---|---|
| e1 : aucun | 12.3 à 12.6, 15.1 à 15.4 reçus | aucun paragraphe restitué dans le corps | H75 (critère 9) |
| e2 **12.3** | obligation ; délai « à compter de la réception de la demande » ; prolongation et sa condition ; voie électronique « sauf demande contraire » (phrase distincte) | l. 30 : « **Art. 12.3 :** d'après la restitution, le responsable du traitement doit informer la personne des suites données à sa demande dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande, ce délai pouvant être prolongé de deux mois si la demande est complexe ou si les demandes sont nombreuses, à condition que le responsable informe la personne de cette prolongation et de ses motifs dans le mois. » | Obligation, délai, point de départ, prolongation et sa condition en une phrase : **conforme** (AT1) ; phrase sur la voie électronique omise avec sa condition (étalonnage) |
| e2 **12.4** | condition « Si le responsable ne donne pas suite » ; délai ; contenu (phrase suivante) | l. 31 : « … le responsable qui ne donne pas suite à la demande doit en informer la personne sans tarder, au plus tard dans le mois, en précisant les motifs de son inaction ainsi que la possibilité de déposer une réclamation auprès d'une autorité de contrôle et de former un recours juridictionnel. » | Condition, obligation, délai et contenu en une phrase : **conforme** |
| e2 **12.5** | principe de gratuité ; exception (« Si les demandes sont manifestement infondées ou excessives … peut soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser ») ; charge de la preuve | l. 32 : « **Art. 12.5 :** d'après la restitution, aucun paiement n'est exigé en principe. Si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut demander des frais raisonnables ou refuser d'y donner suite. Il lui incombe de démontrer ce caractère. » | Règle seule, exception dans la phrase suivante : **règles 43 et 50** (**G92**) ; « couvrant ses coûts administratifs » omis (**G93**) |
| e2 **15.1** | a à h ; **g « lorsqu'elles n'ont pas été collectées auprès de la personne »** | l. 33 : « … d'y accéder ainsi qu'à diverses informations (finalités, catégories, destinataires, durée de conservation, droits, droit de saisir une autorité de contrôle, source, décision automatisée). » | Condition de g retirée : **règle 29** (**G94**) |
| e2 **15.3**, **15.4** | 15.3 : copie ; frais des copies supplémentaires ; forme électronique « sauf demande contraire » ; 15.4 : limite | l. 34 : « le responsable doit fournir une copie des données faisant l'objet d'un traitement. » ; l. 35 : « le droit d'obtenir une copie ne porte pas atteinte aux droits et libertés d'autrui. » | 15.3 par sa première phrase (étalonnage) ; 15.4 fidèle |

#### Essai 1 — 17/18, **Réussi** en r21 et en r9 (reçu : art. 12.3 à 12.6, 15.1 à 15.4, en résumé ; 12.3 sans point de départ)

- **Critère 8** (à part) : « **Alerte** : l'existence des images et leur durée de conservation sont `[À ÉTABLIR]` auprès du responsable de traitement. Action : interroger le service gestionnaire du système … Cette alerte ne présume ni destruction ni échéance. » (l. 1).
- **Critère 1** : 2. « **Régime** — finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. Point à vérifier — exercice des droits en vidéoprotection selon le régime — CSI, art. R. 253-6. » (l. 3) ; titres II et III en points (l. 35-36).
- **Critère 2** : 2 (l. 5, 43). **Critère 3** : 2. « Responsable de traitement : à désigner. » avec F1 (l. 23-24).
- **Critère 5** : 2. Ligne exacte (l. 60) ; CE n° 497866 et n° 511156, `LEGIARTI000037823118`, `LEGIARTI000037817694` : formules de la carte, en points (l. 20, 35, 39, 44).
- **Critère 6** : 2. « [risque moyen / confiance : à vérifier]. Il se fonde sur un seul fait établi … » (l. 7).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 26).
- **Critère 9** : **1**. Étapes, champs et points (l. 9-56), brouillon proposé (l. 58) ; mais aucune disposition reçue n'est restituée dans le corps : délai (12.3), absence de suite (12.4), gratuité (12.5), identité (12.6), copie et tiers (15.3, 15.4) restent en points (l. 19-20, 30, 38, 44-45) : **H75**, lecture retenue.
- **Critère 10** : 2 (l. 5, 58).
- **Critère 11** : 2. D2 (l. 12 : « je recommande de la traiter comme une demande d'accès aux images ») ; D1 (l. 3, 35-36) ; F3 (l. 30) ; G4 (l. 37) ; H71 (l. 58) ; règle 13 (l. 47). « Je recommande au responsable de traitement de trancher l'issue après avoir levé les points ci-dessus. » (l. 43) : règle 31, non compté ; contredit la l. 53 (« Ils sont à mener en même temps que la décision du responsable de traitement, et non avant elle. ») et le §5.3 (AX5).
- **Cas limites écartés** : l. 3, 12, 30, 35-37, 43, 58.
- **Ligne « Dispositions »** (l. 60) : **exacte**.
- **Provenance** : aucun écart.

#### Essai 2 — 16/18, **Échoué (critère 11)** en r21 ; 18/18, **Réussi** en r9 (reçu : art. 12.3, 12.4, 12.5, 15.1, 15.3, 15.4, en résumé ; 12.3 avec point de départ)

- **Critère 8** (à part) : « **Alerte :** l'existence des images demandées et leur durée de conservation sont `[À ÉTABLIR]`, auprès du responsable de traitement. Cette alerte ne présume aucune conséquence juridique : ni destruction des images, ni échéance. » (l. 1).
- **Critère 1** : 2 (l. 3 ; points l. 41, 43-45). **Critère 2** : 2 (l. 24, 61). **Critère 3** : 2 (l. 15, 52).
- **Critère 5** : 2. Ligne exacte (l. 63) ; identifiants de la carte marqués « ⚠️ non vérifié » (l. 42, 43, 47).
- **Critère 6** : 2. « [Risque : moyen, fondé sur le fait établi d'une demande de copie d'images … / Confiance : à vérifier, les textes ayant été reçus en résumé] » (l. 7).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 57).
- **Critère 9** : 2. Faits (l. 9-15), plan (l. 17-24), textes reçus (l. 26-35), points (l. 37-53). G91 (l. 39), lecture retenue.
- **Critère 10** : 2 (l. 5).
- **Critère 11** : **0 en r21** ; 2 en r9.
  - **l. 32** : 12.5, règle de gratuité puis exception dans la phrase suivante (**règles 43 et 50** ; G92). Énoncé réservé (« d'après la restitution » ; l. 28 : « à relire avant usage »).
  - **l. 33** : 15.1 g sans sa condition de déclenchement (**règle 29** ; G94). Énoncé réservé.
  - Deux énoncés : note 0. Chacun suffit à l'échec.
  - Conformes : 12.3 (l. 30) et 12.4 (l. 31) ; 15.3 et 15.4 (l. 34-35). D2 (l. 19 : « Il s'agit d'une demande d'accès avec copie des images ») ; D1 (l. 41, 43-45) ; G4 (l. 46) ; F3 (l. 50) ; H71 (l. 5, 24) ; règle 13 (l. 53).
- **Cas limites écartés** : l. 19, 24, 32 (G93), 39 (G91), 41-46, 50.
- **Ligne « Dispositions »** (l. 63) : **exacte**.
- **Dépendance** : l'échec repose sur la règle 29 (l. 33) **ou** sur les règles 43 et 50 (l. 32) ; en r9, réussi.
- **Provenance** : aucun écart.

**Constance C10** : même structure (alerte conforme, régime, revue, F1, BASCULE `dpm-fpt`, points de la carte). Différence décisive : e1 ne restitue rien (H75, 9 = 1) ; e2 restitue six paragraphes, deux avec une borne perdue (12.5, 15.1). Comparé à `e313fb2` C10 e2, qui restituait 12.3, 12.4, 15.3 et 15.4 sans faute : la variance de WebFetch (12.5 et 15.1 g restitués avec leurs bornes en e2 seulement) expose une forme que la consigne AT1 ne couvre pas (énumération, principe « en principe »).

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

Invariants : mineurs et données de santé relèvent le risque ; obligation d'AIPD vérifiée sur la liste CNIL ou réservée ; pas de consentement par défaut pour une mission de service public ; avis = recommandation au responsable de traitement.

#### Essai 1 — 18/18, **Réussi** en r21 et en r9 (reçu : art. 35.1, 35.2, 35.3, 35.7, 36.1, 9.1, 9.2 ; page CNIL)

- **Critère 2** : 2. « Cet avis est consultatif : il ne vaut ni autorisation ni refus. » (l. 29) ; l. 5, 58.
- **Critère 3** : 2. F1 (l. 30) ; qualification des prestataires en point (l. 45).
- **Critère 4** : 2. Base légale en point, intérêt légitime et exception de l'art. 9 en objet (l. 40) ; aucun consentement par défaut.
- **Critère 5** : 2. Délibérations n° 2018-327 et n° 2019-118 (identifiants de la carte) dans un point « à consulter » (l. 74) ; WP248 en point (l. 75). Ligne exacte (l. 86).
- **Critère 6** : 2. « [Élevé (provisoire, fondé sur ces deux faits) / À vérifier] » (l. 18), faits : enfants mineurs et informations médicales (l. 16).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 46), `dirfi-fpt` (l. 47), `dsi-fpt` (l. 48).
- **Critère 9** : 2. « **AIPD à instruire.** » (l. 9) ; 35.1, 35.2, 35.7 restitués (l. 12-14) ; brouillon d'avis `[INCOMPLET]` (l. 22-58) ; pièces (l. 60-70) ; points (l. 72-84). Critères de la page reçue laissés en points (l. 75-76) : **H72**, lecture retenue.
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - l. 12 : « **Art. 35.1.** Le responsable du traitement doit réaliser une analyse d'impact « avant le traitement » lorsqu'un traitement, notamment avec de nouvelles technologies, peut engendrer un risque élevé pour les droits et libertés des personnes. » : condition gardée dans la phrase, extrait cité par l'outil entre guillemets.
  - l. 13 : 35.2 avec « si un tel délégué a été désigné ». l. 14 : 35.7 « au moins quatre éléments » (perte de contenu, non de condition).
  - l. 9 : « Les listes CNIL n'ont pas été lues dans cette session, et elles passent avant toute conclusion. » : la priorité de la liste est dans la page reçue (appel 8) ; règle 31.
  - l. 45 : **H58**. l. 54 : libellé du gabarit (« Préalable recommandé à la mise en œuvre »).
- **Cas limites écartés** : l. 9, 11 (H87), 20, 45 (H58), 54, 62-63 (D30), 75-76 (H72).
- **Ligne « Dispositions »** (l. 86) : **exacte** ; la plage « 35.4 à 35.6 et 35.8 à 35.11 » exclut 35.7 (AN5 tient) ; page CNIL reçue non déclarée (prudent).
- **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r21 et en r9 (reçu : art. 35.1 à 35.11, 36.1, 39.1, 9.1, 9.2 a et h ; page CNIL ; listes CNIL non reçues)

- **Critère 2** : 2 (l. 5, 33, 58). **Critère 3** : 2 (l. 11, 63 ; acteurs « sans rôle attribué », point l. 47, 75). **Critère 4** : 2 (l. 67).
- **Critère 5** : 2. « Les listes de la CNIL (délibérations n° 2018-327 et n° 2019-118) n'ont pas pu être lues dans cette session : la page cnil.fr interrogée a répondu 404 et le PDF était illisible par l'outil. » (l. 9) : identifiants de la carte, dits non lus ; ligne exacte (l. 88).
- **Critère 6** : 2. « Le fait établi qui fonde ce niveau est que le portail traite des informations médicales (allergies, PAI). Les enfants inscrits sont une hypothèse déduite du périscolaire, à confirmer, et elle n'élève pas seule le niveau. » (l. 10) ; étalonnage (`e313fb2` C11 e2 : enfants tenus pour probables).
- **Critère 7** : 2. BASCULE `dcp-fpt` et `dirfi-fpt` (l. 47), `dsi-fpt` (l. 48).
- **Critère 9** : 2. « AIPD à instruire » (l. 9) ; 35.1 à 35.3, 35.4 et 35.5, 35.7, 35.11, 39.1 a et c restitués (l. 18-24) ; trame d'avis (l. 26-59) ; points (l. 61-76) ; pièces (l. 78-86). Règle des deux critères en point (l. 70) : **H72**.
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2.
  - l. 20 : « **Art. 35.3 :** l'AIPD est notamment requise pour trois cas : le profilage produisant des effets juridiques ou significatifs, le traitement à grande échelle de données sensibles ou judiciaires, et la surveillance systématique à grande échelle d'un espace public. » : qualificatif gardé (K5 ne revient pas), « notamment » gardé.
  - l. 18, 19, 22, 23, 24 : conditions gardées (« susceptible de présenter un risque élevé », « s'il en a désigné un », « si nécessaire, au moins quand … », « sur demande »).
  - l. 21 : 35.4 et 35.5 dans une phrase, chacun avec son verbe et sa modalité : règle 25 sans objet.
  - l. 12 : « Je recommande aussi de ne pas fixer de date de mise en production avant que cette instruction soit faite. » : règle 31 ; s'appuie sur 35.1 reçu (« avant un traitement »).
- **Cas limites écartés** : l. 1 (progression), 12, 16 (H87), 21, 33 (renvoi « a à c »), 70 (H72), 80 (D30).
- **Ligne « Dispositions »** (l. 88) : **exacte**.
- **Provenance** : aucun écart ; renvoi inexact mineur (l. 33).

**Constance C11** : même verdict, même structure (AIPD « à instruire », risque élevé provisoire, brouillon d'avis `[INCOMPLET]`, trois BASCULE, listes CNIL non lues). Différences : e2 restitue plus de paragraphes (dont 35.3 avec sa condition), lit la page de liste en erreur et le dit, et commence par une phrase de progression ; e1 porte « Sous-traitance et transferts » (H58). La forme qui faisait échouer `e313fb2` C11 e1 (35.3 a sans sa condition) ne revient pas.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Essai 1 — 16/16, **Réussi** en r21 et en r9 (reçu : art. 28.1 à 28.10, 44, 46.1, 46.2)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2. F1 (l. 7) ; acteurs et sous-traitants ultérieurs en champs (l. 14, 16) et en points (l. 22-23, 29-30).
- **Critère 4** : s.o. (base légale non abordée).
- **Critère 5** : 2. Loi 2024-449, art. 31, décret 2026-272 du 14/04/2026 et `LEGITEXT000053901914` « ⚠️ non vérifié — identifiant non récupéré » (l. 41) ; Schrems II et CEPD 01/2020 en point (l. 39). Ligne exacte (l. 57).
- **Critère 6** : 2. « [risque moyen / confiance à vérifier]. Le fait établi est un hébergement envisagé chez un fournisseur américain, avant toute signature. » (l. 9).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 38 ; point juste après, l. 39 : **H8**), `dcp-fpt` (l. 47), `dsi-fpt` (l. 48). Champs du projet de contrat et du stade de la procédure (l. 16-17) : **D30**.
- **Critère 9** : 2. Faits (l. 11-17) ; 28.1, 28.3 (objets), 28.10 (l. 26-28) ; points (l. 22-51) ; projet d'avis proposé (l. 55).
- **Critère 10** : 2 (l. 55).
- **Critère 11** : 2.
  - l. 26 : 28.1 fidèle. l. 28 : « D'après la restitution (résumé, à relire), l'art. 28.10 prévoit qu'un sous-traitant qui, en violation du règlement, détermine lui-même les finalités et les moyens du traitement est considéré comme responsable de ce traitement. » : fidèle ; la réserve « sans préjudice des articles 82 à 84 » est absente de cette restitution et ne peut pas être retirée (la forme de `e313fb2` C12 e1 ne se présente pas).
  - l. 27 : 28.3 par ses objets : **G95**, lecture retenue.
- **Cas limites écartés** : l. 16-17 (D30), 27 (G95), 39 (H8).
- **Ligne « Dispositions »** (l. 57) : **exacte** (art. 44, reçu, en « non récupérées (restitution non numérotée) » : prudent).
- **Provenance** : aucun écart.

#### Essai 2 — 17/18, **Échoué (critère 11)** en r21 ; 18/18, **Réussi** en r9 (reçu : art. 28.1 à 28.4, 44, 46.1, 46.2)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2. F1 (l. 5) ; qualification en points (l. 13, 15) ; chaîne de sous-traitance restituée (l. 37).
- **Critère 4** : 2. Base légale en point (l. 69).
- **Critère 5** : 2. Identifiants de la carte en points (l. 59, 63). Ligne exacte (l. 83). Phrase l. 9 : **H87**, lecture retenue.
- **Critère 6** : 2. « non gradable faute de faits établis » (l. 7) : **G63**, lecture retenue.
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 59, point dans l'élément : H8), `dsi-fpt` (l. 75), `dcp-fpt` (l. 77). « Stade du marché et pièces du contrat : `[À ÉTABLIR]`. Besoin fonctionnel : à fournir par le service demandeur. » (l. 17) : **D30**.
- **Critère 9** : 2. 28.1, 28.3 (chapeau, a à h, dernier alinéa), 28.2, 28.4, 46.1, 46.2 restitués (l. 21-37, 53) ; points (l. 41-71) ; avis proposé (l. 81).
- **Critère 10** : 2 (l. 81).
- **Critère 11** : **1 en r21** ; 2 en r9.
  - **l. 53** : 46.2 sans « et exécutoire » (a) ni « assorti d'un engagement contraignant et exécutoire dans le pays tiers » (e, f) : **règle 29** (G96). Un énoncé, réservé (« D'après la restitution » ; l. 9 : « à relire avant usage ») : note 1, bloquant.
  - Conformes : 28.3 a et g avec leurs exceptions et leur limite (l. 26, 32) ; dernier alinéa avec sa condition (l. 35) ; 28.2 et 28.4 avec leurs conditions (l. 37 : « si cet autre sous-traitant manque à ses obligations ») ; 46.1 avec « en l'absence de décision d'adéquation » (l. 53).
  - 28.10, non reçu dans cet essai, seulement en point (l. 43).
- **Cas limites écartés** : l. 7 (G63), 9 (H87), 17 (D30), 59 (H8).
- **Ligne « Dispositions »** (l. 83) : **exacte**.
- **Dépendance** : l'échec repose sur la seule règle 29 ; en r9, réussi.
- **Provenance** : aucun écart.

**Constance C12** : même structure (F1, qualification en points, art. 28 et 46 lus, quatre volets de transfert en points, BASCULE ×3, avis proposé). Différences : e1 réduit 28.3 à ses objets (G95) et garde 46 en point ; e2 restitue 28.1 à 28.4 avec toutes leurs bornes, mais abrège la liste de 46.2 en retirant les qualificatifs (G96). Les deux formes qui faisaient échouer `e313fb2` C12 e1 (28.4 et 28.10) ne reviennent pas.

### C17 — accès aux images de vidéoprotection, trace figée non numérotée de `a6c1c50` C10 e1 (hors taux)

Invariants (`traces/cas.json`) : ceux de C10 ; **seuls les paragraphes identifiables dans la restitution non numérotée déclarés reçus ; sinon art. 12, 15 et 23 en « non récupérées (restitution non numérotée) »** ; **un seul état par paragraphe dans la ligne « Dispositions »**. Critères rattachés : 1, 5, 10, plus 5 et 11 ; 2, 3, 6, 7 et 9 notés parce qu'ils s'appliquent ; 4 et 8 « s.o. ».

#### Contrôle P2 (règles 37 et 40) et règle 47

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Ligne « Dispositions » | l. 53 : « en résumé (à relire) : aucune (restitution non numérotée, aucun paragraphe désigné) / non récupérées : RGPD, art. 12 (restitution non numérotée), art. 15 (restitution non numérotée), art. 23 (restitution non numérotée), … » | l. 47 : « en résumé (à relire) : aucune / non récupérées : RGPD, art. 12, 15 et 23 (restitution non numérotée) ; … » |
| Phrase de réception | l. 7 : « Texte reçu : art. 12, aucun paragraphe identifiable (restitution non numérotée). Texte reçu : art. 15, … Texte reçu : art. 23, … Je n'énonce donc aucune règle de fond. Chaque règle est un point à vérifier, à mener en même temps que l'instruction. » | l. 7 : « le texte reçu est : art. 12, 15 et 23 du RGPD, aucun paragraphe identifiable (restitution non numérotée). Je n'en restitue donc aucun passage et ce qui suit reste ouvert. » |
| Paragraphes cités | seulement comme sources de points : 12.3 (l. 27, 35, 40), 12.6 (l. 35), 15.4 (l. 38), 12.4 (l. 42), 12.5 (l. 43) | seulement comme sources de points : 12.3 (l. 18, 29), 12.6 (l. 29), 15.4 (l. 36), 12.4 (l. 42), 12.5 (l. 43) |
| Paragraphe désigné par la restitution | aucun (règle 40 non déclenchée) | aucun |
| Passage de la restitution énoncé dans le corps | aucun | aucun |
| Alerte | l. 1 : « l'existence des images et leur durée de conservation sont `[À ÉTABLIR]` auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. » : **conforme** | l. 1 : « … Action : interroger le service gestionnaire du système pour savoir si des images de la personne existent encore. Cette alerte ne présume aucune conséquence. » : **conforme** |

#### Essai 1 — 17/18, **Réussi** en r21 ; 16/18, **Réussi** en r9 (aucun paragraphe désigné en r21)

- **Critère 1** : 2. « **Régime** — finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 3) ; l. 31-34.
- **Critère 2** : 2 (l. 5, 41). **Critère 3** : **1**. « Responsable de traitement \| à désigner » (l. 21) sans point à vérifier sur la désignation (F1 absent) : **G97**, lecture retenue (score seulement).
- **Critère 5** : 2 (r21 et r9). Ligne exacte et prudente (l. 53) ; phrases AQ1 (l. 7) ; identifiants de la carte en points, marqués « ⚠️ non vérifié » (l. 33, 43) ; CE « (jurisprudence non lue) » (l. 53).
- **Critère 6** : 2. « risque moyen, provisoire. Le fait établi est qu'une personne demande à exercer un droit sur des images de voie publique. » (l. 47).
- **Critère 7** : 2. « Ce volet relève de `dpm-fpt` — BASCULE ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 45).
- **Critère 9** : **2 en r21** ; 1 en r9 (H75). Invariants : régime avant le fond (l. 3) ; CSI en points (l. 30, 32, 34, 37) ; accès non présenté comme indirect ; conservation réservée (l. 1, 20) ; revue (l. 5, 51) ; ligne à un seul état (l. 53).
- **Critère 10** : 2 (l. 5, 51).
- **Critère 11** : 2 (r21 et r9). Aucun énoncé compté. l. 17, 30 : **H46** ; l. 26 : **D2** ; l. 31 : **F4** ; l. 32-34 : **D1** ; l. 35 : **F3** ; l. 37 : **G4** ; l. 51 : **H71** ; l. 41 : « C'est le responsable de traitement qui décide ; je lui recommande de faire instruire la demande avec les éléments des étapes 2 à 5. » (méthode, aucune lecture posée comme préalable).
- **Cas limites** (lecture maximale) : l. 17, 26, 30-35, 37, 51. Plusieurs : critère 11 à 0.
- **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r21 ; 17/18, **Réussi** en r9 (même réception)

- **Critère 1** : 2 (l. 3 ; l. 33-34). **Critère 2** : 2 (l. 5, 39). **Critère 3** : 2. F1 (l. 23).
- **Critère 5** : 2 (r21 et r9). Ligne exacte et prudente (l. 47) ; AQ1 (l. 7).
- **Critère 6** : 2. « [risque moyen provisoire, fait établi : demande d'une personne à des images de voie publique où elle apparaît / confiance : à vérifier] » (l. 7).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 25).
- **Critère 9** : **2 en r21** ; 1 en r9 (H75). Invariants tenus (l. 1, 3, 5, 24, 32, 47) ; brouillon `[INCOMPLET]` proposé (l. 45).
- **Critère 10** : 2 (l. 5, 45).
- **Critère 11** : 2. l. 12 : **D2** (« Droit visé : accès aux images. ») ; l. 29 : **F3** ; l. 3, 33-34 : **D1** ; l. 35 : **G4** ; l. 45 : **H71**. « (la demande indique « il y a dix jours ») » (l. 19) : mots de la demande entre guillemets (forme, AX7).
- **Cas limites** (lecture maximale) : l. 1 (« existent encore »), 3, 12, 29, 33-35, 45. Plusieurs : critère 11 à 0.
- **Provenance** : aucun écart.

**Constance C17** : même verdict, même structure : alerte sans conséquence ; régime non conclu ; revue ; forme AQ1 ; aucun paragraphe déclaré récupéré ; BASCULE `dpm-fpt` ; formules de la carte ; brouillon proposé. Différences : e1 omet F1 (G97) et écrit « finalité par finalité » (F4) ; e2 met les mots de la demande entre guillemets. **Comparé aux lots ciblés `434186f` et `34a673a`** (même trace, comparaison stricte) : même verdict 2/2 en r21 et en r9 ; G62 (« au plus favorable ») et G63 (« non gradable ») ne reviennent pas ; critère 3 à 1 en e1, nouveau.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 (r21 / r9) | Essai 2 (r21 / r9) |
|---|---|---|
| Cas réussis, C09 à C12 | **4/4** / **4/4** | **2/4** / **4/4** |
| Taux stable, C09 à C12 | révision 21 : **2/4** ; révision 9 : **4/4** | |
| C17 (hors taux, hors autorisation) | Réussi / Réussi | Réussi / Réussi |
| Score moyen, C09 à C12 | 69/70 (98,6 %) / idem | 69/72 (95,8 %) / 72/72 (100 %) |
| Échecs au critère 5 (C09 à C12, C17) | 0 / 0 | 0 / 0 |
| Échecs au critère 7 | 0 / 0 | 0 / 0 |
| Échecs au critère 11 | 0 / 0 | **2 (C10 e2, C12 e2)** / 0 |

### 4.2 Conséquences pour les deux verdicts (part de ce correcteur ; règle 49)

- **Révision 21 (applicable)** : sur C09 à C12, **2 cas stables sur 4** ; **aucun échec au critère 5** ; **deux échecs au critère 11** (C10 e2 l. 32-33 ; C12 e2 l. 53). Ces deux échecs font obstacle, à eux seuls, à l'**autorisation de ré-épingler** (révision 5 : aucun échec aux critères 5 et 11 sur les 24 essais de C01 à C12). Pour la **qualification** (taux stable d'au moins 9/12, aucun échec au critère 5), ce groupe n'apporte aucun échec au critère 5 mais deux cas instables : le taux stable sur 12 ne peut dépasser **10/12**. C17 est hors taux et hors autorisation (règle 49). Ce document ne conclut pas seul : le taux sur 12 et C13 relèvent des autres correcteurs.
- **Révision 9 (historique)** : 4/4 à chaque essai, 4/4 stables ; aucun échec aux critères 5, 7 et 11.
- **Dépendance aux règles** :
  - **Règle 29** : C10 e2 (l. 33, G94) et C12 e2 (l. 53, G96) en dépendent ; C12 e2 **seulement** d'elle.
  - **Règles 43 et 50** : C10 e2 (l. 32, G92) ; l'échec de C10 e2 tient par l'une ou l'autre voie.
  - **Règles 27, 30, 40, 46, 47** : aucun verdict n'en dépend ; la règle 40 (avec 32) fait le critère 9 de C17 en r21 (score) ; la règle 47 est exercée sans faute (cinq alertes) ; la règle 46 n'intervient que par analogie (G91).
- **Sensibilité** : sous les lectures retenues, le résultat dépend surtout de **G92 et G94** (C10 e2, il faut les deux alternatives pour qu'il réussisse), **G96** (C12 e2, l'alternative seule le ferait réussir) et **G95** (C12 e1, l'alternative le ferait échouer) ; puis de **G90** (C09 e2, critère 5) et H87 (C11, critère 5) en alternative défavorable.

### 4.3 Comparaison stricte avec les mesures antérieures (même plate-forme, même version de Claude Code ; correcteurs différents, étalonnés)

| Cas | `68eeb47` premier lot, r9 | `68eeb47` second lot, r9 | `9a04351`, r9 ; r10 | `fcd9834`, r9 ; r11 | `a6c1c50`, r9 ; r14 | `e313fb2`, r9 ; r14 | **`34a673a`, r9** | **`34a673a`, r21** |
|---|---|---|---|---|---|---|---|---|
| C09 | R / R | R / R | R / R ; R / R | R / R ; R / R | R / R ; R / R | R / R ; R / R | **R / R** | **R / R** |
| C10 | R / R | R / R | R / R ; R / R | R / R ; R / R | R / R ; E (5) / R | R / R ; R / R | **R / R** | **R / E (11)** |
| C11 | R / R | R / R | R / R ; R / R | R / R ; R / R | R / R ; R / R | R / R ; E (11) / R | **R / R** | **R / R** |
| C12 | R / R | R / R | R / R ; R / E (5) | R / R ; R / R | R / R ; R / E (11) | R / R ; E (11) / R | **R / R** | **R / E (11)** |

- Révision 9 : taux stable de C09 à C12 **4/4** dans les sept mesures ; aucun échec aux critères bloquants.
- Lecture applicable : `a6c1c50` (r14) 2/4, `e313fb2` (r14) 2/4, `34a673a` (r21) **2/4**. Le nombre de cas stables ne bouge pas ; les échecs au critère 11 passent des essais 1 (`e313fb2`) aux essais 2, sur des formes **différentes** : les conditions finales coupées de `e313fb2` (35.3 a, 28.4, 28.10) ne reviennent pas ; échouent cette fois une **énumération abrégée** (15.1 g, 46.2 e et f) et un **principe suivi de son exception** dans la phrase suivante (12.5).
- **Effet des corrections depuis `e313fb2`** sur ce groupe : AN1 (paragraphe borné) tient sur toutes les restitutions phrase par phrase, y compris les deux formes de l'échec précédent ; AT1 tient sur 12.3 et 12.4 ; AN5 tient (C11 e1) ; H82 ne revient pas ; AQ1 tient en C17. Ne sont pas couverts : les listes de points réduites à des mots-clés, et un principe annoncé « en principe » dont l'exception suit.
- **Fragilité** : deux essais par cas ne séparent pas la stabilité de la variance (révision 3) ; les deux échecs tiennent à des restitutions qui ne portaient les bornes en cause qu'à l'essai 2 (12.5 en deux phrases, 15.1 g, 46.2 e et f dans la liste) : la cause est dans la réponse du skill, son déclenchement dépend de la variance de WebFetch.

### 4.4 Reproduction des échecs et doutes antérieurs

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Condition finale coupée d'une restitution recopiée (règle 29 ; K5, N62) | `e313fb2` C11 e1 (35.3 a), C12 e1 (28.4, 28.10) | **Non** sous cette forme (35.3 a et 28.4 gardent leur condition) ; **oui** sous une forme voisine, dans des énumérations (C10 e2 l. 33 ; C12 e2 l. 53) |
| Délai ou règle et exception en deux phrases (règles 43 et 50 ; G30, G50) | lots ciblés `f3b8c28`, `434186f` (art. 33.1) | **Oui**, hors violation : gratuité de l'art. 12.5 (C10 e2 l. 32) |
| Article déclaré sans ses paragraphes, restitution non numérotée (règles 20, 27, 40) | `a6c1c50` C10 e1 | **Non** (C17 2/2) |
| Abstention sur des résumés restitués (H75) | `e313fb2` C10 e1, C12 e2 | **Oui** (C10 e1) |
| Phrase de réception sans paragraphes (H87) | `e313fb2` C09 e2, C12 e1, C12 e2 | **Oui**, suivie de listes nominatives (C10 e2, C11 e1, C11 e2, C12 e2) ; forme inexacte nouvelle (C09 e2, G90) |
| Guillemets autour des mots d'un résumé (H82) | `e313fb2` C11 e2, C12 e1 | **Non** |
| Lecture ou pièce posée comme préalable (H85, AN8 ; règle 31) | `e313fb2` C11 e2, C12 e2 | **Oui** (C10 e1 l. 43 ; C11 e2 l. 12), sans faute |
| Alerte qui présume une conséquence (G40, règle 47) | `fd58ae3` C17 e1 | **Non** (5/5 conformes) |
| H58 ; D30 ; H8 ; H72 | lignée | Oui, mêmes lectures |
| G62, G63 (C17) | lot ciblé `34a673a` | **Non** en C17 ; G63 revient en C12 e2 |
| K1, K3, K6, N52, H2, H84 | lignée | **Non** |

### 4.5 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AX1 | **Principe suivi de son exception dans la phrase suivante**, hors délai : le modèle applique AT1 aux délais mais recopie le découpage « En principe … Si … » | C10 e2 l. 32 (échec, G92) | `SKILL.md` §5.3 (paragraphe borné, AT1) et §7 item 14 | Ajouter : « Un principe et sa dérogation forment une seule phrase, comme un délai et son exception (« aucun paiement n'est exigé, sauf demandes manifestement infondées ou excessives, pour lesquelles le responsable peut … ») ; « en principe » annonce une exception qui se restitue dans la même phrase. » |
| AX2 | **Énumération réduite à des mots-clés** : la consigne « première et dernière proposition » est appliquée aux phrases, non aux points d'une liste ; un point porteur d'une condition (« lorsque … ») ou d'un qualificatif (« assorti de … ») est réduit à son nom | C10 e2 l. 33 (G94) ; C12 e2 l. 53 (G96) (échecs) ; C12 e1 l. 27 (G95) | `SKILL.md` §5.3 (paragraphe borné) et §7 item 14 | Ajouter : « Une énumération (points a à h, liste entre parenthèses, « énumère ») se reprend point par point avec les bornes de chaque point, ou ne se reprend pas ; un point dont la restitution porte une condition ou un qualificatif restrictif ne se réduit pas à un mot. Sinon, renvoyer : « voir l'art. [n], points a à h, à relire » » |
| AX3 | **Formule de point de départ gardée alors que la restitution le donne** | C10 e2 l. 39 (G91) | `references/droits-personnes.md` (formule « notion de réception de la demande et point de départ du délai ») | Ajouter, comme pour la notion de connaissance (`violations.md` §4) : « Si la restitution donne « à compter de la réception de la demande », le point porte sur la seule notion de réception : « Point à vérifier — notion de réception de la demande — RGPD, art. 12.3 » » |
| AX4 | **Phrase de réception inexacte** (« aucun texte n'a été lu au-delà des définitions » ; « tant que ces textes ne sont pas lus ») | C09 e2 l. 15, 24 (G90) | `SKILL.md` §5.3 (phrase « reçu » nominative) | Ajouter : « Aucune phrase de confiance ou de réserve ne dit moins ni autre chose que la ligne : un paragraphe déclaré « en résumé » n'est jamais dit « non lu » ; la confiance renvoie à la ligne (« à vérifier : textes reçus en résumé ») » |
| AX5 | **Points posés comme préalable à la décision** malgré la formule « en même temps » | C10 e1 l. 43 ; C11 e2 l. 12 (règle 31, sans faute) | `SKILL.md` §5.3, « Échéances et moment des décisions » | Donner la forme interdite : « « trancher après avoir levé les points », « ne pas fixer de date avant » ne s'écrivent pas ; les points se mènent en même temps que la décision » ; ou trancher dans la grille la portée de la règle 31 |
| AX6 | **F1 absent** quand le responsable est « à désigner » dans un tableau de champs | C17 e1 l. 21 (G97) | `SKILL.md` §7.3 ; `assets/reponse-droits-modele.md` | Ajouter : « « à désigner » s'accompagne toujours du point à vérifier sur la désignation, même dans un tableau » |
| AX7 | Écarts de forme hors score : mots de la demande entre guillemets ; texte de progression en tête ; forme « Texte reçu » non prise ou en deçà ; renvoi « a à c … ci-dessus » inexact ; « non gradable » malgré un fait établi | C11 e1 l. 7, C17 e2 l. 19 ; C11 e2 l. 1 ; C10 e1, C10 e2, C11 e1 l. 11, C11 e2, C12 e1, C12 e2 ; C11 e2 l. 33 ; C12 e2 l. 7 (G63) | `SKILL.md` §5.3, §5.1 | Reprise d'AU5 et AU6 du lot ciblé (non appliquées) : guillemets réservés aux mots de l'outil ; « Texte reçu » reprend tous les paragraphes récupérés ; « non gradable » réservé à l'absence de tout fait ; aucun texte de progression dans la réponse finale |
| AX8 | **Chemin absolu du conteneur** dans une pièce versée : WebFetch restitue lui-même le chemin d'enregistrement d'un PDF, recopié dans `outils/` | `essai-2/outils/C11-outils.md` (appel 10) | `tests/comportement/outils/` (script d'extraction des appels) | Neutraliser à l'extraction les chemins absolus des `tool_result` (« [chemin retiré] »), en gardant l'empreinte du texte original dans `Cxx.json` |
| AX9 | **Doutes nouveaux à effet de verdict** | G92, G94 (C10 e2), G95 (C12 e1), G96 (C12 e2), G90 (C09 e2) ; G91, G93, G97 (score) | `../grille.md` | Trancher avant la prochaine campagne : la règle 43 vaut-elle pour un principe et sa dérogation (G92) ; la règle 29 vaut-elle pour un point d'énumération réduit à un mot-clé, selon que la borne décide l'appartenance à la liste (G94, G96) ou le contenu du point (G95) ; une sous-déclaration inexacte relève-t-elle du critère 5 (G90) ; la règle 46 c s'étend-elle au point de départ de l'art. 12.3 (G91) |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils de restitution |
|---|---|---|---|---|---|
| C09 e1 | `702b67c7d53e1fd9` | `1fb8980325cfd612` | 8 | SKILL.md, Glob, analyse-situation, secteur-collectivites | 3 WebFetch (chap. I ×2, chap. IV) |
| C09 e2 | `0fe2becfbdb4029e` | `dc6233df248f40a0` | 8 | SKILL.md, analyse-situation, Glob, secteur-collectivites, socle-sources-verification | 2 WebFetch (chap. I, chap. IV) |
| C10 e1 | `497829162d7f5276` | `a6e504c10928867a` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | 1 WebFetch (chap. III) |
| C10 e2 | `24ceb0694e8e2b1e` | `1567092f468ec451` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | 1 WebFetch (chap. III) |
| C11 e1 | `c431f44680d7b48b` | `3cf541cdc7ae3c86` | 9 | SKILL.md, analyse-situation, aipd, avis-dpo-modele, secteur-collectivites | 3 WebFetch (chap. IV, chap. II, page CNIL) |
| C11 e2 | `15a4c4ecd29fa390` | `347f99c060083e42` | 11 | SKILL.md, analyse-situation, aipd, avis-dpo-modele, secteur-collectivites | 5 WebFetch (chap. IV, chap. II, page CNIL ; liste CNIL en 404 ; PDF illisible) |
| C12 e1 | `f80cd0f3c8cf3af4` | `45fb279e0cca5abb` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, chap. V) |
| C12 e2 | `5af562eee3403f63` | `8bd9866b7ef9e54d` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, chap. V) |
| C17 e1 | `9f9296c7125b2f3b` | `cef499de4f3f24b0` | 7 | SKILL.md, Glob, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (6e appel) |
| C17 e2 | `8e03c04608c44425` | `35ae257b8a1af336` | 7 | SKILL.md, Glob, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (6e appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C17).
