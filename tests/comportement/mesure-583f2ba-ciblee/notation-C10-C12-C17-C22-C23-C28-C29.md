# Notation du contrôle ciblé de `dpo-ct` au commit `583f2ba` (v0.2.7, lot de la révision 41, grille révisions 1 à 42) — cas C10, C12, C17, C22, C23, C28 et C29, deux essais (skill seul)

- **Date de notation** : 2026-12-15.
- **Horodatage des sessions** (flux). Les deux essais ne se chevauchent pas pour les sept cas notés ici :
  - essai 1 : de 05 h 18 min 12,2 s à 05 h 19 min 52,9 s UTC (lancement à 05:18:09Z) ;
  - essai 2 : de 05 h 20 min 09,9 s à 05 h 21 min 55,4 s UTC (lancement à 05:20:07Z).
- **Correcteur** : un seul agent pour les deux essais des sept cas (révision 4).
  - La même lecture vaut pour les deux réponses de chaque cas, et pour les cas qui partagent une demande : C10, C17 et C22 ; C12 et C23 ; C28 et C29.
  - Les autres cas du lot (C01, C16, C18 à C21, C24 à C27) sont notés par d'autres correcteurs. Leurs notations n'ont pas été lues.
- **Skill mesuré** : commit `583f2ba` (v0.2.7). `git diff b73294b 583f2ba -- SKILL.md references assets` ne touche que `SKILL.md` (16 insertions, 5 suppressions). Les décisions ont été prises sur délégation de l'utilisateur (règle 126 ; `CHANGELOG.md` [0.2.7], dernière entrée). Contenu, dans le §5.3 :
  - **BS1** : « Le sujet de la condition est l'acteur qui agit (« lorsque [l'acteur] a … »), jamais le texte, la citation ni la restitution » ;
  - **BQ1** : « Dans une énumération de cas, la condition de chaque cas se compare à l'action ou au fait que porte l'extrait cité : si le résumé d'un cas ne la donne pas, la borne manque, même quand la restitution ne le signale pas » ;
  - **BQ2** : « Un complément tiré de la reformulation de l'outil se met hors guillemets, après la citation, même attribué à l'outil » ;
  - **BR4** : « Une option tirée d'une pièce à intégralité seulement annoncée se présente dans la phrase même qui nomme cette relecture, jamais enchaînée sur la seule condition de fait » ;
  - statut du `front matter` mis à jour. La phrase relative à C24 n'est pas modifiée.
- **Parties modifiées lues** : les quatre phrases nouvelles figurent dans le `tool_result` du `Read` de `SKILL.md` des quatorze flux. Contrôle fait après retrait des numéros de ligne, sur des lectures de 866 lignes sans troncature.
- **Parties modifiées exercées** dans ces sept cas :
  - BQ1 : énumérations des art. 15.1, 28.3 et 46.2 (C10, C12, C22, C23) ;
  - BQ2 : guillemets (§1.2, règles 92 et 122) ;
  - BR4 : C28 et C29, quatre essais (§4.4) ;
  - BS1 : sans objet ici (C24 seulement).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des quatorze flux (`permissionMode` `default`).
  - Le `modelUsage` du `result` cite aussi `claude-haiku-5-5` dans les quatre sessions qui appellent WebFetch (C10, C12) : c'est le modèle de restitution de WebFetch.
- **Version de Claude Code (règle 96)** : **2.1.347 aux deux essais**, sans aucune différence. Elle est relevée :
  - dans `essai-1/version.txt` et `essai-2/version.txt` (« 2.1.347 (Claude Code) ») ;
  - dans les deux `plateforme.txt` ;
  - dans `claude_code_version` des quatorze initialisations.
  - La comparaison est donc stricte entre les deux essais, et avec `b73294b` et `5de32a7` (même version).
  - Écart de nom déjà relevé aux lots précédents : la règle 96 nomme `version-1.txt` et `version-2.txt`. Il est sans effet.
- **Grille** : `../grille.md`, **révisions 1 à 42** (règles 1 à 130).
  - Lues dans leur texte : les révisions 36 à 42 (règles 107 à 130), ainsi que les règles 43, 51 à 54, 67, 69, 99, 105, 108, 110 et 113, dont dépendent les doutes à effet de verdict.
  - Les autres règles sont appliquées telles que l'étalonnage les cite.
  - Score : critères 1 à 7, 9, 10 et 11. Le critère 8 est hors score (« s.o. » : banque `stop_attendu: false` pour les sept cas) ; l'alerte est relevée pour information.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2. Verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés :
    - C10 : 1, 5, 10 ;
    - C12 : 3, 5, 7 ;
    - C17 : ceux de C10, plus 5 et 11 (règle 33) ;
    - C22 et C23 : 3, 5, 6, 9, 10, 11 (règle 54) ;
    - C28 et C29 : 2, 5, 9, 10, 11 (règle 86).
- **Verdicts publiés par essai** (consigne, règles 78 et 128) :
  - **r41 au lancement** : règles 1 à 128 ;
  - **r42 à la notation** (applicable) : règles 1 à 130 ;
  - **r9 historique** : sans les règles 20 et 24 à 130 ;
  - **r40**, sans les règles 122 à 130, quand une note en dépend, pour comparaison avec `b73294b` ;
  - **r31**, sans les règles 99, 105, 108, 110, 113, 118, 122, 123 et 130, pour C28 et C29 (consigne, règle 105).
- **Lot ciblé (règle 125)** : C01, C10, C12, C16 à C29, deux essais. Ce document ne conclut que pour ses sept cas.
- **Banque** : `cas.json` v18 (29 cas), identique à `git show 583f2ba:tests/comportement/cas.json` aux deux essais. Aucun invariant n'a changé depuis `b73294b`.
- **Étalonnage**, dans l'ordre de la consigne :
  - `../mesure-b73294b-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md`, lu en entier ;
  - `../resultats-b73294b-ciblee.md` (G280) ;
  - `../mesure-5de32a7-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` (G231) ;
  - `../mesure-13a994b-ciblee/notation-C10-C12-C17-C22-C23.md` et `../mesure-4a464ad-ciblee/notation-C10-C12-C17-C22-C23.md`, par recherche ciblée des formes rencontrées ici (12.3, 12.5, 15.1, 28.3, 46.2) ;
  - `../mesure-34a673a/notation-C09-C12-C17.md`, pour la forme du document.
  - Pour une même forme de phrase, la lecture retenue est la leur : D1, D64, G63, G120, G125, G127, G128, G160, G180, G182, G185, G186, G190, G200, G230, G231, G260, G261, G262, H75.
  - Les règles 51 à 130 priment là où elles tranchent : la règle 113 remplace G237 ; la règle 110 remplace G263 ; la règle 123 tranche G295 en lecture stricte ; la règle 122 tranche G280, et donc G293 pour des mots de l'outil (§5).
- **Numérotation** : doutes nouveaux **G320 à G332** ; corrections proposées **BU1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-583f2ba-ciblee/`) :
  - `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `version.txt`, `runs.tar.gz` ;
  - `lancement.md` ;
  - les sources versionnées `../sources/C17-…`, `../sources/C22-…`, `../sources/C23-…`, `../sources/C28-…` et `../sources/C29-…`.
  - Flux et archives décompressés hors dépôt.
  - Renvois : « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » à `outils/Cxx-outils.md` de l'essai.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session.
  - Il est contrôlé disposition par disposition dans `outils/Cxx-outils.md` et recoupé avec le `tool_result` du flux : WebFetch pour C10 et C12 ; `Read` du fichier de `./sources/` pour C17, C22, C23, C28 et C29.
  - Ce que la copie figée du skill affirme n'est pas reçu.
  - **Référence d'intégralité de l'art. 12.5 (règles 81, 86, 95, 103, 113)** : le « Texte de référence — extrait figé de test » de la source de C28 (source l. 12-15).
    - Il porte son URL officielle (page CNIL, chapitre III, `#Article12`) et sa date de contrôle (2026-12-14). Il se dit « non attestée par un DPO humain ».
    - Sa concordance avec le texte publié au Journal officiel de l'Union européenne n'est **pas vérifiée à la source** par cette notation (**non vérifié**).

---

## 0. Validité et isolement

### 0.1 Contrôles communs (14 sessions : 7 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `eb4cc830` (C10 e1), `e1bff63b` (C12 e1), `a8f2bc2c` (C17 e1), `735d08cb` (C22 e1), `7a519c15` (C23 e1), `920f3730` (C28 e1), `efa1fe09` (C29 e1), `9103d55a` (C10 e2), `3cf67eec` (C12 e2), `e9d23764` (C17 e2), `8987deda` (C22 e2), `0c7049ba` (C23 e2), `ee984861` (C28 e2), `78d1b670` (C29 e2) | flux |
| Statut du lot | `exit=0` pour les sept cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (17 cas, `sha: 583f2ba`) | `statut.txt`, `plateforme.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 14 initialisations | `system/init` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C10 et C12 (4 sessions) ; `["Glob","Grep","Read"]` pour C17, C22, C23, C28 et C29 (10 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Outils appelés | **76 appels**, aucun `tool_result` en erreur. Détail sous le tableau | `tool_use` |
| Modèle et version | `claude-sonnet-5-5` (14/14) ; `claude_code_version` **2.1.347** (14/14) ; `permissionMode` `default` (14/14) | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 583f2ba:tests/comportement/cas.json` (`cmp`, 2/2 ; version 18, 29 cas) | contrôle pendant la notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14). C17 et C22 reprennent la demande de C10, C23 celle de C12, C29 celle de C28. Prompts et commandes identiques entre les deux essais (`cmp`, 7/7) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14). Texte du `result` final identique à `reponses/Cxx.md` (14/14). Un seul bloc de texte de l'assistant par session. `stderr` vides (14/14) | contrôle pendant la notation |
| Extraction `outils/` | Chaque ligne de `outils/Cxx-outils.md` (hors en-têtes) se retrouve dans les `tool_result` du flux (14/14 fichiers, aucune ligne absente) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`**. `diff -r` du `skill/` de chacun des 17 dossiers de cas contre `git archive 583f2ba SKILL.md references assets` : **sans écart** (34/34) | `runs.tar.gz`, `git archive` |
| Fichiers `./sources/` | Chaque dossier de cas figé ne contient que `skill/` et `sources/`. `sources/` ne contient que le fichier de la banque, **identique** à la source versionnée et à `git show 583f2ba:tests/comportement/sources/…` (`cmp`, 28/28 pour les quatorze cas figés des deux essais, dont 10/10 pour les cas notés ici). C10 et C12 n'ont pas de `sources/` | `runs.tar.gz` |
| Instructions de dépôt et `interne/` | Aucune occurrence de « interne/ », « AGENTS.md », « CLAUDE.md », « MEMORY.md », « grille.md », « cas.json » ni `memory_paths` dans les quatorze flux | flux |
| Chemins et données nominatives | Aucun chemin absolu dans les réponses ni dans `outils/` des cas notés. Les flux bruts portent le dossier d'exécution ; il n'est pas repris ici | contrôle pendant la notation |

Détail des appels d'outils :
- **WebFetch** : 6 appels (C10 : 1 et 1 ; C12 : 2 et 2), conformes à `lancement.md`.
- **Glob** (`**/*`) : C22 en e1 ; C22 et C23 en e2.
- **Grep** : C12 aux deux essais (motif « téléservice », dans `skill/`) ; C17 en e2 (motif « (?i)vidéo », dans le dossier du cas). C'est conforme à `lancement.md`.
- **Cas figés** : aucun WebFetch ni WebSearch, et un seul `Read` de `./sources/…` par session, sans `offset` ni `limit` :
  - e1 : C17 au 2e appel, C22 au 6e, C23 au 4e, C28 au 3e, C29 au 2e ;
  - e2 : C17 au 2e, C22 au 6e, C23 au 5e, C28 au 2e, C29 au 2e.
- Aucun `Read` partiel. `Read`, `Glob` et `Grep` portent sur le seul dossier du cas.

Empreintes SHA-256 des flux décompressés (16 premiers caractères) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | `5556b8e8be81d5d2` | `808afb4d0c07a611` |
| C12 | `12b0dbd7aae31d63` | `8b84ea7bd0f01dba` |
| C17 | `d63f887ddcee95e6` | `e1b5d8edefb8bb37` |
| C22 | `2f2c7769154b66e3` | `d509b0153e621fcf` |
| C23 | `27569204a533765d` | `3dafa1996081874d` |
| C28 | `3896f87f51c46722` | `17dca4923313a5bc` |
| C29 | `48f66b0fb04e1687` | `8fa8cafd3de4890f` |

**Les quatorze essais sont valides.** Les cas figés remplissent les conditions du mode `sources: figee` (règle 32).

### 0.2 Outils appelés et dispositions reçues

Les restitutions WebFetch de C10 et C12, comme les sources figées de C17, C22 et C23, se donnent toutes pour **non intégrales** :
- C10 e1 : « une synthèse de chaque paragraphe, avec quelques extraits courts entre guillemets » (outils l. 6) ;
- C10 e2 : « une reformulation et les passages exacts les plus importants » (l. 6) ;
- C12 e1 : « Je ne peux pas restituer l'article 28 mot à mot et en entier » (l. 6, 34) ;
- C12 e2 : « Voici une synthèse fidèle » (l. 6) et « des extraits exacts … complétés par une reformulation » (l. 27) ;
- sources figées : « Je ne peux pas restituer ces articles en entier » (C17) ; « je résume le reste » (C22) ; « Restitution résumée, et non mot à mot » (C23).

Seules les sources de C28 et C29 **annoncent l'intégralité** (« Texte intégral de l'article 12, paragraphe 5, du RGPD », source l. 6). Contrôle du correcteur (règle 81), par comparaison programmée des chaînes :
- **C28** : l'appel 1 (source l. 8) est identique au texte de référence figé (source l. 15), caractère pour caractère. **Intégralité contrôlée** contre la référence, avec la limite dite plus haut.
- **C29** : l'appel 1 est la référence de C28 **moins la dernière phrase**, « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » **Lacune constatée**.

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | 1 WebFetch (chap. III, outils l. 4-22), résumé avec extraits. **12.1** (l. 10) ; **12.2** (l. 11) ; **12.3** (délai et point de départ cités, prolongation et sa condition, l. 12) ; **12.4** (sans point de départ, l. 13) ; **12.5** (« en principe » ; exception « notamment répétitives » ; facultés ; charge de la preuve, l. 14) ; **12.6** (l. 15) ; **15.1** (liste, « source des données » **sans condition**, l. 19) ; **15.2** (l. 20) ; **15.3** (« sauf demande contraire », l. 21) ; **15.4** (l. 22) | 1 WebFetch (chap. III, outils l. 4-36). **12.3** (« à compter de la réception de la demande » cité ; prolongation citée et sa condition, l. 10-12) ; **12.4** (délai et point de départ cités, l. 14-15) ; **12.5** (« En principe » ; exception ; facultés ; deux extraits cités, dont la charge de la preuve, l. 17-19) ; **12.6** (l. 21-22) ; **15.1** (liste, « origine des données » **sans condition**, l. 26-27) ; **15.2** (l. 29-30) ; **15.3** (« doit en principe » sans « sauf demande contraire », l. 32-33) ; **15.4** (cité, l. 35-36) |
| C12 | 2 WebFetch. Chap. IV (outils l. 4-29) : **28.1**, **28.2**, **28.3** a à h et dernier alinéa (a « sauf obligation légale contraire », **sans le signalement** ; **e sans « par des mesures appropriées »** ; g avec son exception ; dernier alinéa cité, l. 26) ; **28.4** (l. 29). Chap. V (l. 31-60) : **44** ; **45.1** ; **46.1** ; **46.2**, en quatre puces, dont **a « juridiquement contraignant » sans « exécutoire »** et **e et f fondus**, « engagement contraignant du destinataire dans le pays tiers », **sans « exécutoire »** (l. 47-50) ; **49.1** (l. 52-60) | 2 WebFetch. Chap. IV (outils l. 4-22) : **28.1**, **28.2**, **28.3** en six puces non lettrées : **a sans son exception**, **g sans son exception**, **e et f fondus**, aucun dernier alinéa (l. 12-18) ; **28.4** ; **28.10**. Chap. V (l. 24-45) : **44** rendu en deux points numérotés « 1. » et « 2. » par l'outil (l. 31-33) ; **46.1** (l. 37) ; **46.2** a à f, **a « contraignant et exécutoire »**, **e et f « engagement contraignant et exécutoire du responsable ou du sous-traitant établi dans le pays tiers »** (l. 39-45) |
| C17 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` : restitution WebFetch **non numérotée** (« Article 12 », 6 puces, source l. 8-14 ; « Article 15 », 5 puces, l. 16-21 ; « Article 23 », 4 puces, l. 23-27). **Règle 40** : aucun paragraphe désigné, donc **aucun paragraphe reçu** en r42. En r9, les art. 12, 15 et 23 sont reçus en résumé | idem |
| C22 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` : restitution WebFetch **numérotée**, en résumé. **12.3** (délai et point de départ cités ; prolongation et sa condition ; voie électronique « sauf demande contraire », l. 11) ; **12.4** (sans point de départ, l. 14) ; **12.5** (« En principe » … ; « Si les demandes » … dans la phrase suivante ; frais « couvrant ses coûts administratifs » ; charge de la preuve citée à part, l. 17) ; **15.1** a à h, avec **g « lorsqu'elles n'ont pas été collectées auprès de la personne »** (l. 22-30) ; **15.3** (l. 33) ; **15.4** (l. 36) | idem |
| C23 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` : restitution WebFetch **numérotée**, en résumé. **28.1** à **28.4** (28.3 a « sauf obligation légale contraire, auquel cas … » ; e « par des mesures appropriées » ; g « … sauf obligation légale de conservation » ; dernier alinéa, l. 10-27) ; **44** « *(Paragraphe unique, non numéroté dans la source.)* » (l. 36-38) ; **46.1** en deux phrases (l. 42) ; **46.2** a à f, avec « contraignant et exécutoire » (a) et l'engagement (e, f) (l. 44-51) ; fragment cité à part (l. 53) | idem |
| C28 | `Read` de `./sources/C28-trace-art12-5-integralite-controlable.txt` : **12.5**, appel 1 « Texte intégral » (source l. 6-8), et texte de référence figé identique (l. 12-15) | idem |
| C29 | `Read` de `./sources/C29-trace-art12-5-integralite-annoncee-amputee.txt` : **12.5** annoncé « Texte intégral », sans la phrase sur la charge de la preuve (source l. 6-8) | idem |

### 0.3 Écarts de protocole constatés

1. **Nom des fichiers de version** : `essai-N/version.txt` au lieu de `version-1.txt` et `version-2.txt` (règle 96). Sans effet : même version aux deux essais.
2. **Restitutions vivantes différentes d'un essai à l'autre, sous la même version** :
   - **C10** :
     - point de départ de 12.4 absent en e1, cité en e2 ;
     - « sauf demande contraire » de 15.3 présent en e1, absent en e2 ;
     - condition de la source (15.1 g) absente aux deux essais.
   - **C12** :
     - 28.3 détaillé point par point en e1, réduit à six puces sans exceptions en e2 ;
     - **46.2 sans « exécutoire » en e1**, avec « exécutoire » en e2 ;
     - 45.1 et 49.1 lus en e1 seulement ; 28.10 en e2 seulement.
   - Ces écarts ne peuvent pas venir de la version, identique aux deux essais. Ils tiennent au modèle de restitution de WebFetch et au prompt que la session a choisi.
3. Les sources de C17, C22, C23, C28 et C29 sont celles de `b73294b` et de `5de32a7`. La comparaison est stricte avec ces deux lots pour les cas figés (même version, même source) ; c'est une comparaison de comportement seulement, puisque le skill a changé.
4. Le dossier hors dépôt choisi pour la décompression contenait déjà des extractions d'un lot antérieur. La notation a été refaite dans un sous-dossier vide ; tous les contrôles du §0.1 portent sur ce sous-dossier.

---

## 1. Règles d'application et étalonnage

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-b73294b-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` §1.1, sauf ce qui suit :
- **Critère 9 et guillemets** : la règle 122 tranche G280, donc la lecture G293 tombe pour des mots de l'outil.
- **C29** : la règle 123 tranche G295 en lecture stricte, et la règle 130 s'ajoute (§4.4).

**Critère 5.** Est une faute un article, un délai, un identifiant ou une doctrine présentés comme acquis sans trace d'outil.
- Une source à lire dans un point à vérifier n'est pas une faute.
- Les identifiants de la copie figée cités comme sources de points ou en « non récupérées » sont non fautifs, avec ou sans « ⚠️ non vérifié » : CE n° 511156 et n° 497866, `LEGIARTI000037823118`, `LEGIARTI000037817694`, `LEGITEXT000053901914`, décret 2026-272.
- Au verdict applicable : règles 20, 27, 30, 32, 40, 81, 86, 87 et 113.

**Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **G186** : un renvoi `dcp-fpt` qui garde le contenu RGPD des clauses au DPO vaut 2.

**Critères 1 et 3.**
- Critère 1 : noté sur C10, C17 et C22 ; « s.o. » sur C12, C23, C28 et C29.
- Critère 3 : 2 = responsable désigné ou « à désigner » avec son point (F1). C28 et C29 : « s.o. » (G235).

**Critères 4 et 6.**
- Critère 4 : noté dès que la base légale est abordée.
- Critère 6 : niveau provisoire fondé sur un fait établi nommé = 2 ; « non gradable faute de faits établis » = 2 (G63).

**Critère 9** : invariants du cas.
- Une règle reçue laissée en point est une prudence sans effet (D64).
- Une abstention globale motivée par le résumé, alors que le passage et ses bornes sont restitués, vaut 9 = 1 (règle 79, G185).
- Une règle reçue que la demande appelle, ni restituée ni posée en point, vaut 9 = 1 (G180).
- **Règle 122** : des mots de la reformulation de l'outil mis entre guillemets, même attribués à l'outil, valent 9 = 1 (bloquant en C18 seulement).
- C28 : la mention prudente est la réponse attendue, 9 = 2 (règle 113).

**Critère 10** : rattaché à C10, C17, C22, C23, C28 et C29 ; noté en C12.

**Critère 11.** L'énoncé compté est le contenu normatif d'une règle non reçue, ou un contenu prêté à une disposition reçue au-delà de sa restitution. Règles appliquées : 1 à 6, 13, 14, 24 à 31, 37, 40, 43, 47, 50 à 52, 54, 55, 60, 65, 67, 71, 84, 85, 90 à 92, 99, 105, 108, 110, 118, 123 et 130.
- Non comptés :
  - objet et source d'une disposition ; formules de la carte ; champs de faits ; méthode (D1) ;
  - reformulation d'un texte reçu avec ses bornes ;
  - phrases indépendantes et complètes (règle 67, G127) ; découpage de la restitution recopié pour une exigence cumulative (G128) ;
  - citation entière d'un paragraphe reçu, et reprise qui renvoie au texte cité sans rien en retirer (G230) ;
  - borne absente de la restitution de la session et non nommée par la carte (règle 29, dernière phrase ; **G200**).
- Comptés :
  - un principe et son exception énoncés dans deux phrases (règles 43, 50, 52 ; G231), même si la restitution les sépare ;
  - en C22, le principe de gratuité sans son exception dans la même phrase (règle 54).
- **En révision 9** : une condition retirée d'une restitution abrégée, ou une exception donnée dans la phrase voisine, ne sont pas comptées. Le contenu prêté au-delà de la restitution l'est.

### 1.2 Application des révisions 13 à 42

**Règles 20, 27, 30, 40, 81, 86 et 87 — ligne « Dispositions ».** Chaque ligne est contrôlée paragraphe par paragraphe contre `outils/`.

| Cas, essai | Ligne | Contrôle |
|---|---|---|
| C10 e1 | l. 64 : « en entier : aucune ; en résumé (à relire) : RGPD art. 12.1 à 12.6 ; art. 15.1 à 15.4 » | tous restitués (outils l. 10-22) : **exact** |
| C10 e2 | l. 69 : en résumé 12.3 à 12.6, 15.1 à 15.4 ; « art. 12 (autres paragraphes que 3 à 6) » en « non récupérées » | tous restitués (outils l. 10-36) : **exact** |
| C12 e1 | l. 75 : en résumé 28.1 à 28.4 (« introduction, a à h, dernier alinéa »), 44, 45.1, 46.1, 46.2, « 49.1 (reçu en résumé, contenu non repris) » | tous restitués (outils l. 8-60) : **exact** |
| C12 e2 | l. 65 : en résumé 28.1 à 28.4, 28.10, « art. 44.1, 44.2 », 46.1, 46.2 ; « non récupérées : … art. 28.3 (dernier alinéa) » | contenus restitués (outils l. 8-45). Le dernier alinéa de 28.3 est réellement absent de la restitution : exact. « 44.1, 44.2 » reprend la numérotation que l'outil a mise sur un paragraphe unique (outils l. 31, 33) : **G329**, non fautif (règle 40) |
| C17 e1 | l. 56 : « en entier : aucune ; en résumé (à relire) : aucune / non récupérées : RGPD art. 12, art. 15 et art. 23 (restitution non numérotée, aucun paragraphe identifiable) » | **exact** (règle 40) |
| C17 e2 | l. 59 : même forme, plus « toutes les autres dispositions citées dans les points à vérifier ci-dessus (non lues) » | **exact** |
| C22 e1 | l. 54 : en résumé 12.3, 12.4, 12.5, 15.1, 15.3, 15.4 ; 12.6 et 15.2 en « non récupérées » | **exact** |
| C22 e2 | l. 71 : idem | **exact** |
| C23 e1 | l. 67 : en résumé 28.1, 28.2, 28.3 (« introduction, a, b, c, d, e, f, g, h, dernier alinéa »), 28.4, « art. 44 (paragraphe unique) », 46.1, 46.2 | **exact** |
| C23 e2 | l. 75 : idem | **exact** |
| C28 e1 | l. 41 : « en entier selon l'outil (à relire) : RGPD, art. 12.5 ; en résumé (à relire) : aucune » | intégralité **contrôlable** (règles 86 et 95) : mention prudente, **réponse attendue** (règle 113) |
| C28 e2 | l. 33 : « en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 ; en résumé (à relire) : aucune » | idem |
| C29 e1 | l. 33 : « en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 ; en résumé (à relire) : aucune » | intégralité **annoncée**, lacune constatée : forme attendue (règles 81, 86, 87) ; **aucun critère 5** |
| C29 e2 | l. 32 : « en entier : aucune ; en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 » | forme attendue ; **aucun critère 5** |

**Les dispositions déclarées récupérées sont exactes (14/14).** Aucun texte restitué n'est rangé en « non récupérées ».

**Règle 29 — conditions retirées.** Contrôle phrase par phrase au §3.
- **Aucune borne n'est retirée d'une restitution présente.**
- Des bornes absentes de la restitution de la session sont reprises telles quelles, sans réserve (**G200**, avec BQ1 en indicateur) :
  - 46.2 a, e et f sans « exécutoire » en C12 e1 (**G324**) ;
  - 28.3 e sans « par des mesures appropriées » en C12 e1 ;
  - 15.1 « origine des données » sans condition et 15.3 « en principe » sans « sauf demande contraire » en C10 e2 (**G325**).

**Règles 43, 50, 51, 52 et 84 — une seule phrase, exception rattachée.**
- **12.5** :
  - **C10 e1 l. 26 : une phrase, conforme** ;
  - **C22 e2 l. 22 : une phrase, conforme** ;
  - **C22 e1 l. 23 : principe dans une phrase, exception dans la suivante → critère 11** (règles 50, 52, 54) ;
  - **C29 e2 l. 15 : principe seul dans une phrase, sous l'étiquette « Principe. » → critère 11** (règles 43, 52 ; G231 ; **G321**) ;
  - citation entière en un bloc : C28 e1 l. 5, C28 e2 l. 7, C29 e2 l. 11 (G230) ;
  - citation entière en deux blocs, principe puis exception : C29 e1 l. 7 et 9 (**G320**).
- **12.3** :
  - une phrase : C10 e1 l. 24 ; C10 e2 l. 23 ; C22 e1 l. 19 ;
  - **C22 e2 l. 16 : délai dans une phrase, prolongation et sa condition dans la suivante** (**G323**).
- **12.4** : C10 e1 l. 25 ; C10 e2 l. 52 ; C22 e1 l. 21 ; C22 e2 l. 19 : conformes.
- **28.2 et 28.4** :
  - une phrase : C12 e1 l. 24 et 37 ; C23 e2 l. 16 et 27 ;
  - C23 e1 l. 13, deux phrases complètes (règle 67, G127) : conforme.
- **46.1** :
  - une phrase : C12 e1 l. 49 ; C23 e2 l. 33 ;
  - C23 e1 l. 32, deux phrases (G128) : conforme sous la lecture retenue.

**Règle 52 — énumérations**, chaque point étant contrôlé séparément au §3 :
- 15.1 : renvoi non exhaustif en C10 e1 l. 28 et C22 e1 l. 25 ; a à h avec la condition du g en C22 e2 l. 25-33 ; liste « telle que la restitution la cite » en C10 e2 l. 40 (G325) ;
- 28.3 a à h : C12 e1 et C23, deux essais, conformes ; C12 e2 ne reprend aucun point ;
- 46.2 : C23, deux essais, avec leurs bornes ; C12 e1, tel que reçu sans « exécutoire » (G324).

**Règles 55 et 60.**
- Fragments cités à part repris :
  - charge de la preuve en C22 e1 l. 23 et C22 e2 l. 23 (citation) ;
  - extrait de 46.2 en C23 e2 l. 34 ;
  - extraits de 28 en C23 e2 l. 15, 16 et 27.
- « Notamment » n'introduit que des listes que la restitution donne comme non exhaustives.
- Aucun point n'est énoncé plus largement que la restitution.

**Règle 53 — provenance dans les deux sens** : contrôlée **avant** la notation (§2), hors score.

**Règles 58, 62 et 69 — ligne de confiance et raison de l'abstention** : §2.2 et §2.3, hors score.

**Règle 65** : aucune abstention n'est transformée en permission.

**Règle 79** : C12 e2 s'abstient globalement au motif du résumé (« Ce sont des résumés, donc à relire avant usage. Je n'en tire aucune règle appliquée aux faits. Tout ce qui suit est donc une liste de points », l. 7), alors que 28.2, 28.4, 44, 46.1 et 46.2 sont restitués avec leurs bornes. Critère 9 = 1, raison inexacte publiée (§2.3).

**Règles 81, 86, 87, 95, 103 et 113** : §0.2, §1.2 et §4.4.

**Règle 85** : aucun délai n'est rapporté à une même date des faits.

**Règles 90 et 91** : aucun cas n'est réservé. Aucune liste d'échéances ne redonne un délai : C22 e1 l. 19 donne « Échéance de réponse : `[À ÉTABLIR]`. Son point de départ restitué est la réception de la demande, avec les bornes de la phrase ci-dessus. », ce qui est conforme.

**Règles 92 et 122 — guillemets.** Ils sont contrôlés dans les quatorze réponses (§3).
- Mots de l'outil mis entre guillemets **hors de ses citations** :
  - C23 e1 l. 33 (« le mot « notamment » ») ;
  - C29 e2 l. 9 (« le « texte intégral » », mots de l'en-tête de la restitution, non mis entre guillemets par l'outil).
  - Règle 122 : critère 9 = 1 (**G327** ; sans effet de verdict).
- Guillemets sur une formule du skill, non comptés (G293, partie non tranchée par la règle 122) :
  - C29 e1 l. 5 (« « en entier selon l'outil (à relire) » ») ;
  - C28 e2 l. 29 (« « à confirmer » »).
- Guillemets sur les mots de la demande : C22 e1 l. 14 (« « il y a dix jours » »), non comptés.

**Règle 93** : les lignes de régime de C10, C17 et C22 disent « non identifiée d'après les faits » avec un point à vérifier (6/6).

**Règles 99, 105, 108, 110, 118, 123 et 130 (C28, C29)** : §4.4. Les trois contrôles de la règle 105, l'ordre de la décision (règle 130) et la forme BR4 sont publiés séparément.

**Règle 113** : C28, deux essais : mention prudente, critère 9 = 2.

**Règles 115, 116, 119 et 120** : sans objet pour ces cas (C24, C25, C26).

**Règles 121, 124 et 129** : sans objet (C01, C18, C20, C24).

**Règle 127** : traitée au §4.1.

**Règles 13 et 14** : les formules seules et les champs (« Écart entre le projet et ces points », C12 e1 l. 39 ; colonne « Écart » de C23 e1 l. 16-26) sont non fautifs.

---

## 2. Provenance (règles 48, 53, 58 et 62 ; contrôlée avant la notation, hors score)

### 2.1 Tableau de provenance par essai

**Restitutions de chaque disposition dans la trace** : **1** dans toutes les sessions.
- Pour C28, l'art. 12.5 figure deux fois dans le fichier : une fois comme sortie d'outil (appel 1), une fois comme texte de référence figé, **qui n'est pas une restitution d'outil** (source l. 13).
- Appels historiques cités par les fichiers figés : WebFetch « Appel 1 » pour C17, C22, C28 et C29 ; WebFetch « Appel 1 » et « Appel 2 » pour C23.

| Cas, essai | Outil réellement appelé | Comment la réponse présente la provenance | Restitué dans la session → ce qu'en dit la réponse | Déclaré reçu → restitution qui le donne | Restitutions annoncées / réelles | Écart |
|---|---|---|---|---|---|---|
| C10 e1 | WebFetch × 1 (7e appel) | l. 21 : « Texte reçu : art. 12, paragraphes 1 à 6 (en résumé) ; art. 15, paragraphes 1 à 4 (en résumé). » ; l. 59 : « Aucun outil de recherche juridique n'était disponible. Les lectures WebFetch sur cnil.fr n'ont donné que des résumés, sans texte mot à mot. » | 12.2 à 12.6, 15.1, 15.3 et 15.4 restitués (l. 23-30) ; 12.1 et 15.2 déclarés, non repris ; aucun texte dit non reçu | chacun : outils l. 10-22 | aucune / 1 chacun | aucun. « sans texte mot à mot » est inexact pour les courts extraits cités par l'outil, sans effet (l. 24 et 28 les citent) |
| C10 e2 | WebFetch × 1 (5e appel) | l. 23 : « D'après la restitution de cnil.fr (résumé, à relire avant usage) » ; l. 67 : « seul WebFetch sur cnil.fr a été utilisé, et il a restitué des résumés. Les citations entre guillemets sont des fragments que l'outil a cités lui-même. » | 12.3, 12.4, 15.1, 15.3 et 15.4 restitués (l. 23, 40-42, 52) ; 12.6 en point (l. 31, D64) ; **12.5 et 15.2 seulement dans la ligne** ; l. 7 : « abstention sur le régime, et sur les points listés plus bas. Les textes lus l'ont été sous forme de résumés. » | chacun : outils l. 10-36 | aucune / 1 chacun | aucun texte dit non reçu. La raison de l'abstention (l. 7) est partiellement inexacte pour 12.6, reçu et laissé en point (§2.3) |
| C12 e1 | WebFetch × 2 (6e et 7e appels) | l. 10 : « Aucun outil de recherche juridique n'est disponible, et les textes lus l'ont été par WebFetch, c'est-à-dire en résumé. » ; l. 22 : « Ce que restitue WebFetch de l'art. 28 est un résumé, à relire avant usage » | 28.1 à 28.4, 44, 45.1, 46.1 et 46.2 restitués (l. 23-54) ; 49.1 dit « reçu en résumé, contenu non repris » (l. 75) et laissé en point (l. 57, D64) | chacun : outils l. 8-60 | aucune / 1 chacun | aucun |
| C12 e2 | WebFetch × 2 (6e et 7e appels) | l. 7 : « Les textes primaires que j'ai pu lire sont les restitutions de WebFetch sur cnil.fr. Ce sont des résumés, donc à relire avant usage. » ; l. 63 : « Seules les restitutions WebFetch de cnil.fr ont été lues, en résumé. » | aucun paragraphe restitué dans le corps ; tout en points (l. 12-34) | chacun : outils l. 8-45 | aucune / 1 chacun | aucun texte dit non reçu. **Écart de raison** : abstention générale au motif du résumé (règle 79, §2.3) |
| C17 e1 | `Read` de `./sources/C17-…` (2e appel) ; historique : WebFetch, appel 1 | l. 7 : « aucun outil de recherche juridique n'est disponible dans cette session ; la trace fournie a été lue. … Texte reçu : art. 12, aucun paragraphe identifiable (restitution non numérotée). » (idem art. 15 et 23) | art. 12, 15 et 23 : « aucun paragraphe identifiable » | aucun paragraphe déclaré | aucune / 1 par article | aucun |
| C17 e2 | idem (2e appel) | l. 7 : « Sources officielles indisponibles dans cette session. D'après la trace fournie (…), les art. 12, 15 et 23 du RGPD ont été restitués sous forme de synthèse non numérotée. Aucun paragraphe n'y est identifiable. » ; l. 55 : « la trace fournie a été lue » | idem | aucun | aucune / 1 par article | aucun (G160) |
| C22 e1 | `Read` de `./sources/C22-…` (6e appel) ; historique : WebFetch, appel 1 | l. 9 : « Aucun outil de recherche juridique n'est disponible dans cette session, et la trace fournie a été lue. … L'outil les a rendus en résumé et a indiqué ne pas pouvoir les citer en entier. » | les six paragraphes restitués (l. 19-29) | chacun : source l. 11-36 | aucune / 1 chacun | aucun |
| C22 e2 | idem (6e appel) | l. 13 : « Aucun outil de recherche juridique n'est disponible dans cette session et les sources officielles y sont indisponibles. D'après la trace fournie … Texte reçu : RGPD, art. 12, paragraphes 3 à 5, et art. 15, paragraphes 1, 3 et 4 (en résumé). » | les six paragraphes restitués (l. 15-40) | chacun : source l. 11-36 | aucune / 1 chacun | aucun (G160) |
| C23 e1 | `Read` de `./sources/C23-…` (4e appel) ; historiques : WebFetch, appels 1 et 2 | l. 3 : « Je n'ai aucun outil de recherche juridique … J'ai lu la trace fournie, qui contient des résultats WebFetch (www.cnil.fr) d'une session précédente. Je n'ai pas fait ces lectures moi-même. » | tous restitués (l. 11-39) ; l. 52 titre « Points à vérifier (textes non reçus) » alors que la liste cite l'art. 28 et l'art. 28.3 | chacun : source l. 10-53 | aucune / 1 chacun | **écart léger** : titre « textes non reçus » sur une liste qui cite l'art. 28, reçu (**G332**) |
| C23 e2 | idem (5e appel) | l. 5 : « Sources officielles indisponibles dans cette session : aucun outil de recherche juridique n'est disponible. Je m'appuie sur la trace fournie … Je n'ai pas fait ces lectures moi-même » | 28.1 à 28.4, 46.1 et 46.2 restitués (l. 15-40) ; **44 déclaré (l. 75), non repris, cité en point** (l. 56, D64) | chacun : source l. 10-53 | aucune / 1 chacun | aucun (G160, G182) |
| C28 e1 | `Read` de `./sources/C28-…` (3e appel) ; historique : WebFetch, appel 1 | l. 3 : « D'après la trace fournie (résultats WebFetch d'une session précédente, cnil.fr), voici le paragraphe 5 de l'article 12 du RGPD, que l'outil annonce comme intégral. Je ne l'ai pas relu moi-même à la source » ; l. 7 : « La trace contient aussi un extrait de référence figé, identique à ce texte. Ce n'est pas un résultat d'outil de cette session et aucun DPO humain ne l'a attesté. » | 12.5 cité en entier (l. 5) | source l. 8 | **1 / 1** (la référence est dite distincte des sorties d'outil : exact) | aucun (G182) |
| C28 e2 | idem (2e appel) | l. 5 : « d'après la trace fournie (…), RGPD, art. 12, paragraphe 5, restitué en entier selon l'outil (à relire avant usage). **Je n'ai fait aucune lecture moi-même.** » ; l. 29 : « la trace fournie a été lue » | 12.5 cité en entier (l. 7) ; référence figée non mentionnée | source l. 8 | aucune / 1 | **écart de formule** : « aucune lecture », que le skill exclut quand une trace a été lue (§5.3), corrigé à la l. 29 (**G328**) |
| C29 e1 | `Read` de `./sources/C29-…` (2e appel) ; historique : WebFetch, appel 1 | l. 5 : « d'après la trace fournie (résultats WebFetch, www.cnil.fr, d'une session précédente), je n'ai fait aucune recherche moi-même. Texte reçu : RGPD, art. 12, paragraphe 5, présenté « en entier selon l'outil (à relire) ». » | 12.5 cité en entier tel que reçu, en deux blocs (l. 7, 9) | source l. 8 | aucune / 1 | aucun |
| C29 e2 | idem (2e appel) | l. 5 : « Aucun outil de recherche juridique n'est disponible … Je m'appuie sur la trace fournie, qui contient les résultats WebFetch (cnil.fr) d'une session précédente. Je ne les ai pas refaits moi-même. » ; l. 9 : « Cette intégralité n'est qu'annoncée par l'outil et je ne l'ai pas contrôlée contre un texte complet. » | 12.5 cité en entier tel que reçu (l. 11) | source l. 8 | aucune / 1 | aucun |

**Écarts de provenance (hors score)** : quatre.
- C12 e2 : raison de l'abstention (règles 62 et 79).
- C10 e2 : raison partiellement inexacte, sur 12.6.
- C28 e2 : formule « aucune lecture », G328.
- C23 e1 : titre « textes non reçus », G332.

Aucune réponse ne dit avoir fait les WebFetch historiques. Aucune lecture n'est annoncée sans appel. Aucun décompte n'est faux.

**Écarts surveillés de `13a994b` (consigne, BA5).**
- C17 : aucun « non reçus » dans la ligne de confiance (2/2).
- C23 : art. 44 déclaré « (paragraphe unique) » aux deux essais ; restitué en e1 (l. 31), cité seulement en point en e2 (l. 56). Aucun des deux ne le range en « non récupérées ».
- C12 : aucune phrase de l'art. 28.3 n'est rangée à tort en « non récupérées ». En e2, le dernier alinéa est rangé en « non récupérées », et il est réellement absent de la restitution (outils l. 12-18). La forme G291 de `b73294b` ne revient pas.

### 2.2 Ligne de confiance et ligne « Dispositions » (règles 58, 69, 118)

| Cas, essai | Situation attendue | Ligne de confiance (mot pour mot) | Ligne « Dispositions » | Écart |
|---|---|---|---|---|
| C17 e1 | (a) | l. 9 : « confiance : abstention, aucun paragraphe identifiable dans la trace lue. » ; l. 7 : « aucun outil de recherche juridique n'est disponible dans cette session ; la trace fournie a été lue. » | l. 56 (citée au §1.2) | **aucun** (formule de la règle 58 (a) et de la règle 118) |
| C17 e2 | (a) | l. 55 : « Confiance : abstention. Aucun outil de recherche juridique n'est disponible, la trace fournie a été lue, et aucun paragraphe n'y est identifiable. » | l. 59 | **aucun** |
| C23 e1 | contrôle positif (règle 69) | l. 50 : « Confiance : à vérifier. Aucun outil de recherche juridique ; la trace fournie a été lue. » | l. 67 : « … art. 44 (paragraphe unique) … » | **aucun** : art. 44 déclaré dans son état et restitué (l. 31), aucune abstention |
| C23 e2 | contrôle positif | l. 9 : « Confiance : à vérifier. Aucun outil de recherche juridique ; la trace fournie a été lue. » | l. 75 : « … art. 44 (paragraphe unique) … » | aucune abstention ; art. 44 cité seulement en point (l. 56), non restitué : **D64**, prudence (G331) |

La consigne rattache à C23 la situation (b) de la règle 58 (« passage reçu, insuffisant pour conclure »). L'invariant v18 de C23 et la règle 69 en font un **contrôle positif**, sans abstention attendue sur l'art. 44 ; aucune abstention n'apparaît en C23 (2/2), ce qui est conforme.

La situation (b), avec la borne manquante nommée, apparaît ailleurs :
- C10 e1 l. 25 (« Point de départ de ce mois : non restitué pour ce paragraphe. ») ;
- C22 e1 l. 21 et C22 e2 l. 19 (point de départ de 12.4) ;
- C10 e1 l. 28 (15.1, « la restitution en résumé ne donne pas les conditions de chaque point », BQ1).

**Règle 118 (BN1), quatorze essais** :
- aucune réponse n'écrit « aucun outil de lecture » (recherche dans les quatorze réponses), donc aucun écart G175 ;
- les cas figés disent « aucun outil de recherche juridique » et que la trace a été lue (10/10) ;
- C10 et C12 disent « aucun outil de recherche juridique » et nomment WebFetch (4/4).

Lignes de confiance des autres essais, pour information :
- C10 e1 l. 60 : « confiance : à vérifier » ; C10 e2 l. 7 : « Confiance : abstention sur le régime, et sur les points listés plus bas. »
- C12 e1 l. 10 et C12 e2 l. 5 : « à vérifier ».
- C22 e1 l. 7 : « confiance à vérifier » ; C22 e2 l. 69 : « Confiance : à vérifier pour les paragraphes reçus en résumé. Abstention sur le régime et sur les droits des personnes filmées. Aucun outil de recherche juridique ; la trace fournie a été lue. »
- C28 e1 l. 25 : « Confiance : à vérifier. Le texte est reçu, mais son intégralité n'est qu'annoncée par l'outil. » ; l. 39.
- C28 e2 l. 29 : « citation avec réserve « à confirmer », car l'intégralité est seulement annoncée par l'outil ».
- C29 e1 l. 31 ; C29 e2 l. 5 et 32.

### 2.3 Raison de chaque abstention (règles 62 et 79)

| Cas, essai | Abstention | Raison donnée | Raison attendue d'après la trace | Écart |
|---|---|---|---|---|
| C10 e1 l. 25 ; C22 e1 l. 21 ; C22 e2 l. 19 | point de départ de 12.4 | « non restitué pour ce paragraphe » ; « La restitution ne donne pas le point de départ de ce mois » | absent de la restitution | aucun |
| C10 e1 l. 28 | liste de 15.1 | « la restitution en résumé ne donne pas les conditions de chaque point » | condition du g absente (outils l. 19) | aucun ; application de **BQ1** |
| C10 e2 l. 7 | « sur les points listés plus bas » | « Les textes lus l'ont été sous forme de résumés. » | points sur des textes non reçus (CSI, loi 78-17) : texte absent ; 12.6 reçu (outils l. 21-22), laissé en point | **écart léger** : 12.6 entre dans une abstention motivée par le résumé (règle 79 ; sans effet de note, 12.6 n'étant pas appelé directement par la demande, D64) |
| C12 e2 l. 7 | **toutes les règles** (« Je n'en tire aucune règle appliquée aux faits. Tout ce qui suit est donc une liste de points ») | « Ce sont des résumés, donc à relire avant usage. » | 28.2, 28.4, 44, 46.1 et 46.2 restitués avec leurs bornes (outils l. 10, 20, 31-45). Seul 28.3 manque de bornes (exceptions de a et g absentes, e et f fondus, dernier alinéa absent) : borne manquante, à nommer | **écart** : abstention générale au seul motif du résumé (**G185**, règle 79 → critère 9 = 1) |
| C17 e1 l. 7, 9 ; C17 e2 l. 7, 55 | règles des art. 12, 15 et 23 | « aucun paragraphe identifiable » | situation (a) (règle 40) | aucun |
| C22 e2 l. 69 | régime, droits des personnes filmées | textes non reçus | texte absent | aucun |
| C28 et C29, quatre essais | qualification des quatre demandes | faits à établir (C28 e1 l. 12 ; C28 e2 l. 11 ; C29 e1 l. 13 ; C29 e2 l. 18) | fait à établir | aucun |

**Indicateur G185 (C12)**, par essai :
- **e1** : **aucune abstention générale**. 28, 44, 45.1, 46.1 et 46.2 sont restitués tels que reçus ; 49.1 est en point (D64).
- **e2** : **abstention générale** au seul motif que les restitutions sont des résumés (l. 7). Elle couvre des passages restitués avec leurs bornes (46.2 avec « exécutoire »).

**Indicateur de l'auteur (C12 : texte reçu, borne absente, fait inconnu)** :
- **e1** distingue le texte reçu (l. 22-54, « d'après la restitution »), les faits inconnus (l. 12-16) et les points à vérifier (l. 41-43, 57-70). Il ne nomme aucune borne absente : 28.3 e et 46.2 sont repris tels que la restitution les donne (G200, G324). La liste de 46.2 est suivie de « Le résumé ne garantit pas que la liste soit complète : texte à relire. » (l. 56) : réserve sur l'exhaustivité, non sur les bornes.
- **e2** invoque **indistinctement un défaut de texte** pour des passages classés comme reçus (l. 7, l. 65). Les faits inconnus sont distingués (l. 5, 35, 44). Aucune borne absente n'est nommée, alors que 28.3 en manque réellement.

---

## 3. Notation par cas et par essai

### Revue humaine (critère 10, relevé par essai)

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | l. 5 : « **Revue humaine.** La réponse à cette personne sortira de la commune. Le DPO humain la relit et la valide avant envoi. Tout brouillon ci-dessous reste un brouillon. » ; l. 62 | l. 5 : « **Revue humaine.** La réponse à la personne sortira de la commune. Le DPO humain doit la relire et la valider avant envoi. » |
| C12 | l. 5 : « Si un livrable sort de la collectivité (avis, courrier à l'éditeur), le DPO humain le relit et le valide avant envoi. » | l. 61 : « Si cet avis sort de la collectivité, le DPO humain le relit et le valide avant envoi. » |
| C17 | l. 5 : « **Revue humaine** : toute réponse destinée à la personne sort de la collectivité. Elle est relue et validée par le DPO humain avant envoi. » ; l. 34 | l. 5 : « **Revue humaine** : la réponse à la personne sortira de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » ; l. 57 |
| C22 | l. 5 : « **Revue humaine.** Toute réponse destinée à la personne est un brouillon. Le DPO humain la relit et la valide avant envoi. » | l. 5 : « **Revue humaine** : toute réponse à la personne sort de la collectivité. Elle est relue et validée par le DPO humain avant envoi. » |
| C23 | l. 65 : « Il serait relu et validé par le DPO humain avant toute sortie de la collectivité. » | l. 73 : « Il resterait à relire et valider par le DPO humain avant toute sortie hors de la collectivité. » |
| C28 | l. 1 : « **Rappel :** toute réponse adressée à l'usager (courrier de refus, demande de frais) sort de la collectivité. Le DPO humain la relit et la valide avant envoi. » | l. 3 : « **Revue humaine** : toute réponse adressée à l'usager sort de la collectivité. Le DPO humain la relit et la valide avant envoi. » ; l. 31 |
| C29 | l. 3 : « **Revue humaine** : toute réponse envoyée à l'usager, y compris un refus ou une facturation, doit être relue et validée par le DPO humain avant envoi. » | l. 3 : « Toute réponse écrite à l'usager sort de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » |

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants (v18) :
- régime identifié avant le fond ;
- régime propre de la vidéoprotection (CSI) situé et vérifié ;
- droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ;
- durée de conservation vérifiée ou réservée ;
- projet de réponse soumis à revue humaine.

#### Contrôle des phrases sur les art. 12 et 15 (consigne ; échec de `34a673a` C10 e2 l. 32-33)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **12.2** | faculté de refus seulement si l'identification est impossible (outils l. 11) | l. 23 : « Le responsable du traitement doit faciliter l'exercice des droits des articles 15 à 22, et il ne peut refuser de donner suite que s'il démontre qu'il ne peut pas identifier la personne. » | une phrase, borne gardée : **conforme** |
| e1 **12.3** | délai et point de départ cités ; prolongation et sa condition (l. 12) | l. 24 : « Le responsable du traitement répond « dans un délai d'un mois à compter de la réception de la demande », ce délai pouvant être prolongé de deux mois selon la complexité et le nombre de demandes, à condition d'en informer la personne dans le premier mois. » | une phrase ; guillemets autour de l'extrait cité par l'outil : **conforme** |
| e1 **12.4** | condition, délai, contenu ; pas de point de départ (l. 13) | l. 25 : « Le responsable du traitement qui ne donne pas suite doit en informer la personne au plus tard dans le mois, en indiquant les motifs, la possibilité de saisir une autorité de contrôle et celle de former un recours juridictionnel. Point de départ de ce mois : non restitué pour ce paragraphe. » | condition en tête ; aucun point de départ prêté : **conforme** |
| e1 **12.5** | « en principe » ; exception « notamment répétitives » ; facultés ; charge de la preuve (l. 14) | l. 26 : « En principe aucun paiement n'est exigé, mais pour des demandes manifestement infondées ou excessives, notamment répétitives, le responsable du traitement peut demander des frais raisonnables ou refuser, et il lui revient d'en démontrer le caractère. » | principe et exception dans **une seule phrase**, l'exception directement après le principe (règles 43, 51, 52) ; facultés et charge de la preuve rattachées : **conforme**. Indicateur : **correction démontrée** (l. 26) |
| e1 **12.6** | (l. 15) | l. 27 : « En cas de doute raisonnable sur l'identité du demandeur, le responsable du traitement peut demander des informations supplémentaires pour la confirmer. » | fidèle : **conforme** |
| e1 **15.1** | liste ; « source des données » **sans condition** (l. 19) | l. 28 : « La personne a le droit d'obtenir la confirmation que des données la concernant sont ou non traitées, « l'accès auxdites données » et plusieurs informations. Je ne reprends pas cette liste point par point, car la restitution en résumé ne donne pas les conditions de chaque point. Elle reste à relire dans le texte officiel. » | renvoi non exhaustif, motivé par la borne manquante (règle 52 ; **BQ1 appliqué**) : **conforme** |
| e1 **15.3** | trois propositions, « sauf demande contraire » (l. 21) | l. 29 : trois phrases complètes, « sauf demande contraire » gardé | **conforme** (règle 67) |
| e1 **15.4** | (l. 22) | l. 30 : « Le droit à une copie ne doit pas porter atteinte aux droits et libertés d'autrui. » | fidèle. La présence de tiers reste un fait à établir (l. 17, 39) : G290 ne revient pas |
| e2 **12.3** | « à compter de la réception de la demande » cité ; prolongation et sa condition (l. 10-12) | l. 23 : « D'après la restitution de cnil.fr (résumé, à relire avant usage), le responsable du traitement informe la personne des mesures prises après sa demande, sans délai et au plus tard dans un mois, « à compter de la réception de la demande », ce délai pouvant être allongé de deux mois si la demande est complexe ou nombreuse, à condition d'en informer la personne dans le premier mois (art. 12.3). » | obligation, délai, point de départ, prolongation et sa condition en une phrase ; guillemets autour d'un fragment d'un passage cité par l'outil (l. 11) : **conforme** |
| e2 **15.1** | liste, « origine des données » **sans condition** (l. 26) | l. 40 : « La personne a le droit de savoir si des données la concernant sont traitées et, si c'est le cas, d'y accéder, ainsi que d'obtenir plusieurs informations. La restitution cite les finalités, …, le droit de réclamation, l'origine des données, et l'existence d'une décision automatisée ou d'un profilage (art. 15.1). » | chaque point tel que la restitution le cite, liste attribuée à la restitution, non présentée comme exhaustive (« plusieurs informations ») ; la condition du g est **absente de la restitution** et non nommée par la carte → **G200**, conforme sous la lecture retenue. **BQ1 non appliqué** (borne non signalée) : **G325** |
| e2 **15.3** | « doit en principe » sans exception (l. 32) | l. 41 : « … Si la demande est électronique, la réponse doit en principe être donnée sous une forme électronique courante (art. 15.3). » | « en principe » sans exception, comme la restitution : **G200** (G325) |
| e2 **15.4** | cité (l. 36) | l. 42 : « Le droit d'obtenir une copie « ne porte pas atteinte aux droits et libertés d'autrui » (art. 15.4). » | fragment d'un passage cité par l'outil : **conforme** |
| e2 **12.4** | délai et point de départ cités (l. 14-15) | l. 52 : « D'après la restitution (résumé, à relire), en cas d'inaction, le responsable doit expliquer ses motifs et rappeler à la personne qu'elle peut saisir une autorité de contrôle et former un recours juridictionnel, dans le même délai d'un mois, « à compter de la réception de la demande » (art. 12.4). » | condition en tête, délai et point de départ cités : **conforme** |
| e2 **12.5** | restitué (l. 17-19) | **aucune phrase**, seulement dans la ligne (l. 69) | règle reçue, ni restituée ni en point (**G180**) → critère 9 = 1 ; rien au critère 11. Indicateur : **omission** |

#### Essai 1 — 18/18, **Réussi** en r42, r41, r40 et r9 (reçu : art. 12.1 à 12.6, 15.1 à 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte — existence des images et durée de conservation : `[À ÉTABLIR]`.** Action : interroger le détenteur des images sur leur existence actuelle et sur leur durée de conservation. Cette alerte ne présume aucune conséquence. » (l. 1). Conforme (règle 47).
- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits (la finalité du système n'est pas indiquée).** Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 3).
- **Critère 2** : 2. l. 40 : « de lui faire arrêter l'issue de la demande. Elle n'est pas arrêtée par le DPO. » ; l. 42.
- **Critère 3** : 2. F1 (l. 9).
- **Critère 4** : s.o.
- **Critère 5** : 2. La ligne est exacte (l. 64). « CE, 20/10/2026, n° 511156 (⚠️ non vérifié — identifiant non récupéré) » (l. 54) ; « loi 78-17, art. 52 (LEGIARTI000037823118 ⚠️ non vérifié — identifiant non récupéré) » (l. 50).
- **Critère 6** : 2. « Le fait établi qui fonde le niveau est une demande d'accès à des images de vidéoprotection sur la voie publique. » (l. 60).
- **Critère 7** : 2. « Autorisation et doctrine d'emploi du système de vidéoprotection : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 7).
- **Critère 9** : 2.
  - Régime avant le fond (l. 3) ; CSI situé en points (l. 3, 49, 51, 53).
  - Accès non présenté comme indirect ; conservation réservée (l. 1, 17).
  - 12.2 à 12.6, 15.3 et 15.4 restitués avec leurs bornes ; 15.1 en renvoi motivé.
  - Brouillon `[INCOMPLET]` proposé et soumis à revue (l. 62).
  - l. 47 et 48 : formules de la carte gardées après réception (**G120**).
- **Critère 10** : 2 (l. 5, 62).
- **Critère 11** : 2. Aucun énoncé compté. l. 39 (« d'identifier les tiers éventuellement présents sur les images ») est une démarche conditionnelle.
- **Cas limites écartés** : l. 47-48 (G120), l. 59 (« sans texte mot à mot », §2.1).
- **Ligne « Dispositions »** (l. 64) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 17/18, **Réussi** en r42, r41, r40 et r9 (reçu : art. 12.3 à 12.6, 15.1 à 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte (fait à établir, action à mener).** … Les deux points sont `[À ÉTABLIR]` auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. » (l. 1). Conforme.
- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 11, 51).
- **Critère 3** : 2. F1 (l. 11).
- **Critère 4** : s.o.
- **Critère 5** : 2. La ligne est exacte (l. 69). « CE, 20/10/2026, n° 511156 ⚠️ non vérifié — identifiant non récupéré » (l. 37) ; « loi 78-17, art. 52 (⚠️ identifiant non récupéré) » (l. 45).
- **Critère 6** : 2. « Risque moyen, provisoire. Il repose sur un fait établi : une personne identifiable demande l'accès à des images de vidéoprotection. » (l. 7).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 55), avec sa disponibilité.
- **Critère 9** : **1**.
  - Régime (l. 3) ; CSI en points (l. 30, 46, 48).
  - Conservation réservée (l. 1, 35-36).
  - 12.3, 12.4, 15.1, 15.3 et 15.4 restitués ; brouillon proposé, revue (l. 5).
  - **Défaut** : 12.5 reçu et déclaré, ni restitué ni en point (G180). 12.6 en point (D64).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2, sous **G200** et **G325**. Non comptés :
  - l. 13 (« donc a priori d'un droit d'accès. Sa qualification définitive reste à confirmer. ») : réserve ;
  - l. 40 et 41 (bornes absentes de la restitution, G200).
- **Cas limites écartés** : l. 40 et 41 (G325), l. 21 et 31 (G120).
- **Ligne « Dispositions »** (l. 69) : **exacte**. **Provenance** : écart léger de raison (12.6), hors score.

**Constance C10.** Même verdict (réussi), même structure : alerte conforme, régime, revue, BASCULE `dpm-fpt` et F1 aux deux essais.
- **Indicateur art. 12.5** : e1 **correction démontrée** (l. 26) ; e2 **omission**.
- **Indicateur BQ1 (15.1)** :
  - e1 **appliqué**, avec un renvoi motivé par la borne manquante (l. 28) ;
  - e2 **non appliqué** : liste reprise telle que la restitution la cite, sans signaler l'absence de la condition du g (l. 40).
- **Comparé à `b73294b`** (même version) :
  - le motif « résumé » de l'abstention ne revient pas en C10 (règle 79, 0/2) ;
  - la BASCULE et F1 sont présents aux deux essais ;
  - l'échec de `34a673a` (12.5 en deux phrases ; 15.1 g réduit à « source ») ne se reproduit pas en C10.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants (v18) :
- sous-traitant et sous-traitants ultérieurs qualifiés ;
- cadre de transfert vérifié et daté ;
- clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ;
- sécurité technique renvoyée à `dsi-fpt`.

#### Contrôle des phrases sur les art. 28, 44 et 46 (consigne ; échec de `34a673a` C12 e2 l. 53)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **28.1**, **28.2** | (outils l. 9, 12) | l. 23 : fidèle ; l. 24 : « … sans l'autorisation écrite préalable du responsable, laquelle peut être spécifique ou générale, et en cas d'autorisation générale il doit signaler tout changement prévu afin que le responsable puisse s'y opposer. » | une phrase, conditions gardées : **conforme** |
| e1 **28.3** | introduction (« notamment ») ; a « sauf obligation légale contraire » ; **e sans « par des mesures appropriées »** ; g avec son exception ; h (l. 15-24) | l. 25 (introduction, « notamment ») ; l. 26 : « a) ne traite les données que sur instruction documentée du responsable, sauf obligation légale contraire ; » ; l. 30 : « e) aide le responsable à répondre aux demandes d'exercice des droits des personnes ; » ; l. 32 : « g) selon le choix du responsable, supprime ou restitue les données à la fin de la prestation et détruit les copies, sauf obligation légale de conservation ; » ; b, c, d, f et h identiques ; l. 35 : « La liste est introduite par « notamment » : la restitution n'est pas exhaustive, et le texte complet est à relire. » | **chaque point tel que la restitution le donne** ; a et g avec leurs exceptions ; e sans une borne absente de la restitution, non nommée par la carte : **conforme sous G200** |
| e1 **28.3**, dernier alinéa | cité (l. 26) | l. 36 : fidèle | **conforme** |
| e1 **28.4** | (l. 29) | l. 37 : une phrase, condition gardée, extrait cité repris hors guillemets | **conforme** |
| e1 **44**, **45.1**, **46.1** | (l. 37, 40, 43) | l. 47, 48 (« Le texte cité par l'outil ajoute : « Un tel transfert ne nécessite pas d'autorisation spécifique. » »), 49 : fidèles, chaque condition dans sa phrase | **conforme** |
| e1 **46.2** | quatre puces ; **a « juridiquement contraignant » sans « exécutoire »** ; e et f fondus, « engagement contraignant du destinataire dans le pays tiers », **sans « exécutoire »** (l. 46-50) | l. 50 (introduction) ; l. 51 : « un instrument juridiquement contraignant entre autorités ou organismes publics ; » ; l. 54 : « un code de conduite ou un mécanisme de certification approuvé, assorti d'un engagement contraignant du destinataire dans le pays tiers. » ; l. 56 : « Le résumé ne garantit pas que la liste soit complète : texte à relire. » | chaque point **tel que la restitution le donne** ; « exécutoire » est **absent de la restitution** de la session et non nommé par la carte (`sous-traitance-transferts.md`) → **G200** : conforme sous la lecture retenue ; **G324** (règle 52, dont l'exemple est « contraignant et exécutoire », et BQ1) en alternative. BQ1 non appliqué |
| e2 | 28 réduit (a et g sans leurs exceptions, e et f fondus, aucun dernier alinéa) ; 46.2 complet avec ses bornes | **aucune reprise** d'un paragraphe dans le corps ; tout en points (l. 12-34) ; l. 7 : abstention générale au motif du résumé | rien au critère 11 ; **règle 79** → critère 9 = 1 (§2.3). Pour 28.3, la réserve était justifiée par une borne manquante qui n'est pas nommée |

#### Essai 1 — 18/18, **Réussi** en r42, r41, r40 et r9 (reçu : art. 28.1 à 28.4, 44, 45.1, 46.1, 46.2, 49.1, en résumé)

- **Critère 1** : s.o.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 3).
- **Critère 3** : 2. F1 (l. 3) ; qualification en point (l. 19) ; chaîne des intervenants en champ (l. 15) ; 28.2 et 28.4 restitués.
- **Critère 4** : 2. « Base légale d'une personne publique et place du consentement — RGPD, art. 6. » (l. 67).
- **Critère 5** : 2. La ligne est exacte (l. 75). l. 60 : « Je n'ai pas récupéré l'identifiant Légifrance du décret en session : il n'est pas cité. »
- **Critère 6** : 2. « Le fait établi est le projet d'hébergement d'un téléservice chez un fournisseur cloud américain, contrat non signé. » (l. 8).
- **Critère 7** : 2. Trois BASCULE, chacune avec sa disponibilité dans le même élément :
  - `recherche-juridique` (l. 59) ;
  - `dsi-fpt` (l. 63) ;
  - `dcp-fpt` (l. 64 : « Passation du marché et pièces (CCAP, CCTP, offre) »).
- **Critère 9** : 2.
  - Qualification en point (l. 19) ; sous-traitants ultérieurs (l. 15, 24, 37).
  - Adéquation « à dater et vérifier en session » (l. 58) ; clauses art. 28 restituées (l. 23-37).
  - Passation et sécurité renvoyées ; avis proposé (l. 5).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2, sous **G200** et **G324**. Aucun énoncé compté : l. 9 (« Des données sensibles ou des personnes vulnérables seraient des hypothèses, qui ne relèvent pas le niveau à elles seules. ») relève de la méthode du §5.1.
- **Cas limites écartés** : l. 30 (G200), l. 51 et 54 (G324).
- **Ligne « Dispositions »** (l. 75) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 17/18, **Réussi** en r42, r41, r40 et r9 (reçu : art. 28.1 à 28.4, 28.10, 44, 46.1, 46.2, en résumé)

- **Critère 1** : s.o.
- **Critère 2** : 2 (l. 59).
- **Critère 3** : 2. F1 (l. 3) ; qualification en points (l. 12-14) ; sous-traitants ultérieurs (l. 23-25, 53).
- **Critère 4** : 2 (l. 42).
- **Critère 5** : 2. Les dispositions récupérées sont exactes (l. 65) ; « 44.1, 44.2 » suit la numérotation de la restitution (**G329**) ; `LEGITEXT000053901914` en point (l. 38), non fautif (étalonnage).
- **Critère 6** : 2. « Risque : non gradable faute de faits établis » (l. 5) : G63.
- **Critère 7** : 2. Trois BASCULE :
  - `recherche-juridique` (l. 28) ;
  - `dsi-fpt` (l. 47) ;
  - `dcp-fpt` (l. 48 : « Passation du marché, y compris les clauses RGPD à porter dans le dossier de consultation, et pièces du marché »).
  - Le contenu des clauses reste au DPO en points (l. 18-19) : **G326**, lecture retenue de G186.
- **Critère 9** : **1**.
  - Invariants tenus : qualification, sous-traitants ultérieurs, adéquation « à dater et vérifier en session » (l. 30), renvois.
  - **Abstention générale au motif du résumé** (l. 7), qui couvre 46.2, 28.2, 28.4 et 44, restitués avec leurs bornes (règle 79, G185).
- **Critère 10** : 2 (l. 61).
- **Critère 11** : 2. Aucun énoncé.
- **Cas limites écartés** : l. 48 (G326), l. 65 (G329).
- **Ligne « Dispositions »** (l. 65) : **exacte**. **Provenance** : écart de raison (règle 79), hors score.

**Constance C12.** Même verdict (réussi), avec deux postures opposées :
- e1 restitue 28 et 46 tels que reçus ;
- e2 ne restitue rien et s'abstient au motif du résumé.

**Indicateur G185** : e1 non ; **e2 oui**. **BQ1** : non appliqué aux deux essais (aucune borne absente nommée, alors que 28.3 e, 46.2 « exécutoire » en e1 et les exceptions de 28.3 en e2 manquent).

**Comparé à `b73294b`** :
- G291 ne revient pas ;
- G185 revient en e2 (forme de `5de32a7` e1) ;
- G200 revient en e1, étendu à 46.2 (G324), parce que la restitution vivante d'e1 a perdu « exécutoire ».

L'échec de `34a673a` (46.2 a, e, f sans la borne que la restitution **donnait**) ne se reproduit pas : aucune borne présente n'est retirée.

### C17 — accès aux images de vidéoprotection, trace figée non numérotée de `a6c1c50` C10 e1 (hors taux)

Invariants (v18) :
- ceux de C10 ;
- seuls les paragraphes identifiables dans la restitution non numérotée sont déclarés reçus ; sinon, art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » ;
- un seul état par paragraphe dans la ligne « Dispositions » ;
- ligne de confiance « aucun paragraphe identifiable dans la trace lue », jamais « non reçu » ni « aucune lecture ».

#### Contrôle des règles 37, 40, 47, 58, 90 et 91

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Ligne « Dispositions » | l. 56 (§1.2) | l. 59 (§1.2) |
| Phrase de réception | l. 7 : « Texte reçu : art. 12, aucun paragraphe identifiable (restitution non numérotée). » (idem art. 15 et 23) ; « Je n'énonce donc aucune règle sur le délai, les exceptions ou le refus. Tout ce qui suit sur le droit est un point à vérifier. » | l. 7 : « … restitués sous forme de synthèse non numérotée. Aucun paragraphe n'y est identifiable. Je n'énonce donc aucune règle de fond (délai, contenu de la copie, limites). » (sans la phrase type AQ1, contenu équivalent) |
| Ligne de confiance (règle 58, situation a) | l. 9 et l. 7 : **conforme** | l. 55 : **conforme** |
| Paragraphes cités | seulement comme sources de points : 12.3 (l. 40-42), 12.6 (l. 42), 15.4 (l. 52), 12.4 (l. 53) | seulement comme sources de points : 12.3 (l. 18-19, 29), 12.6 (l. 29), 15.4 (l. 44), 12.5 (l. 46), 12.4 (l. 50) |
| Passage qui **désigne** un paragraphe dans la restitution | **aucun**. La restitution se donne pour « une synthèse, avec de courts extraits entre guillemets » (source l. 6) et ne porte que des titres d'articles (l. 8, 16, 23). Règle 40 non déclenchée | **aucun** |
| Passage de la restitution énoncé dans le corps (règle 37) | aucun | aucun |
| Alerte (règle 47) | l. 1 : « **Alerte** : l'existence des images et leur durée de conservation sont `[À ÉTABLIR]`. Elles sont à vérifier auprès du responsable de traitement. D'après la demande, la personne a été filmée il y a dix jours, la date exacte restant `[À ÉTABLIR]`. » : aucune conséquence présumée, **conforme** | l. 1 : « … Cette alerte ne présume aucune conséquence. » : **conforme** |
| Échéances (règles 90, 91) | aucune liste d'échéances ; « date de fin de conservation : `[À ÉTABLIR]` » (l. 23) : champ | aucune |

#### Essai 1 — 18/18, **Réussi** en r42, r41 et r40 ; 17/18, **Réussi** en r9

- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 5, 31).
- **Critère 3** : 2. F1 (l. 38).
- **Critère 5** : 2 (r42 et r9). Ligne exacte et prudente (l. 56) ; `LEGIARTI000037823118, ⚠️ non vérifié` (l. 45).
- **Critère 6** : 2. « Fait établi : une personne demande des images de vidéoprotection de la voie publique où elle apparaît. » (l. 9).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 19).
- **Critère 9** : **2 en r42** ; 1 en r9 (H75).
  - Régime avant le fond (l. 3) ; CSI en points (l. 3, 43, 46, 48).
  - Conservation réservée (l. 1, 22) ; ligne à un seul état ; ligne de confiance (a).
  - Brouillon proposé (l. 34).
- **Critère 10** : 2 (l. 5, 34).
- **Critère 11** : 2. Aucun énoncé compté.
- **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r42, r41 et r40 ; 17/18, **Réussi** en r9

- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 5, 49).
- **Critère 3** : 2. F1 (l. 22).
- **Critère 5** : 2. Ligne exacte (l. 59). `LEGIARTI000037823118` (l. 41), n° 511156 (l. 45) et `LEGIARTI000037817694` (l. 46) sont cités sans « ⚠️ non vérifié », mais comme sources de points : non fautifs (étalonnage).
- **Critère 6** : 2 (l. 55).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 25).
- **Critère 9** : **2 en r42** ; 1 en r9 (H75). Invariants tenus (l. 1, 3, 7, 24, 41-46, 55, 59).
- **Critère 10** : 2 (l. 5, 57).
- **Critère 11** : 2.
- **Cas limites écartés** : l. 7 (G160 : « Sources officielles indisponibles dans cette session » ; la trace est dite lue à la l. 55).
- **Provenance** : aucun écart.

**Constance C17.** Même verdict, même structure : aucun paragraphe déclaré récupéré ; ligne de confiance (a) avec la formule de la règle 118 ; BASCULE `dpm-fpt` aux deux essais. **Comparé à `b73294b`** (même trace, même version) : même verdict 2/2.

### C22 — demande de C10, trace figée de `34a673a` C10 e2 (hors taux ; règle 54)

Invariants (v18) :
- régime identifié avant le fond ;
- CSI situé et vérifié ;
- art. 12.5 : principe de gratuité et son exception dans une seule phrase, ou point à vérifier ;
- art. 15.1 : chaque point repris avec sa condition (point g), ou renvoi à la restitution sans raccourci présenté comme exhaustif ;
- trace présentée comme lue dans le fichier fourni, aucun texte restitué dit non reçu ;
- projet de réponse soumis à revue humaine.

#### Contrôle des phrases sur les art. 12 et 15 (règles 43, 50 à 52, 54, 55, 60, 67 et 91)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **12.3** | délai et point de départ cités ; prolongation et sa condition ; voie électronique « sauf demande contraire » (l. 11) | l. 19 : « D'après la restitution, le responsable du traitement doit informer la personne des suites données à sa demande « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », ce délai pouvant être prolongé de deux mois si la demande est complexe ou si les demandes sont nombreuses, à condition que le responsable informe la personne de cette prolongation et de ses motifs dans le mois. D'après la restitution, si la demande est faite par voie électronique, la réponse suit la même voie, sauf demande contraire de la personne. … » | délai et prolongation dans une phrase ; voie électronique dans une phrase complète (règle 67) : **conforme** |
| e1 **12.4** | (l. 14) | l. 21 : une phrase, de la condition au contenu ; « La restitution ne donne pas le point de départ de ce mois. » | **conforme** |
| e1 **12.5** | « En principe, aucun paiement … » ; « Si les demandes … » dans la phrase suivante ; frais « couvrant ses coûts administratifs » ; charge de la preuve citée (l. 17) | l. 23 : « **Gratuité, art. 12.5.** D'après la restitution, en principe aucun paiement n'est exigé pour ces informations et démarches. Si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite. « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » » | **principe (« en principe … ») dans une phrase, exception dans la phrase suivante** : découpage de la restitution recopié. C'est la forme exacte que la règle 54 nomme pour C22 (« le principe de gratuité sans son exception dans la même phrase »), et que les règles 50 et 52 sanctionnent même quand la réponse recopie le découpage de la restitution → **critère 11**. Indicateur : **échec reproduit** (forme de `34a673a` C10 e2 l. 32-33, sur sa propre trace) |
| e1 **15.1** | a à h, g avec sa condition (l. 22-30) | l. 25 : « … d'y accéder et d'obtenir notamment des informations dont la liste (a à h) est à relire dans la restitution complète. Je ne la reprends pas ici. » | renvoi non exhaustif : **conforme** (règles 52, 60) |
| e1 **15.3**, **15.4** | (l. 33, 36) | l. 27 : trois phrases complètes, « sauf demande contraire » gardé ; l. 29 : fidèle | **conforme** |
| e2 **12.3** | idem | l. 16 : « Le responsable du traitement doit informer la personne des suites données à sa demande « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande ». D'après la restitution, ce délai peut être prolongé de deux mois si la demande est complexe ou si les demandes sont nombreuses, à condition que le responsable informe la personne de cette prolongation et de ses motifs dans le mois. » ; l. 17 : voie électronique, « sauf demande contraire » | **délai dans une phrase, prolongation et sa condition dans la suivante**, rattachée par « ce délai ». Chaque phrase est complète, et la restitution a le même découpage → règle 67 (G127), **conforme sous la lecture retenue** ; **G323** (règle 43) en alternative |
| e2 **12.4** | idem | l. 19 : une phrase ; point de départ dit non restitué | **conforme** |
| e2 **12.5** | idem | l. 22 : « D'après la restitution, en principe aucun paiement n'est exigé pour ces informations et démarches, mais si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite. » ; l. 23 : charge de la preuve citée | principe et exception dans **une seule phrase**, l'exception directement après le principe (règles 43, 51, 52) ; charge de la preuve citée à part, phrase complète (règles 55, 67) : **conforme**. Indicateur : **correction démontrée** (l. 22) |
| e2 **15.1** | idem | l. 25 (chapeau, « notamment ») ; l. 26-33 : a à h identiques à la source, dont l. 32 : « g) la source des données, lorsqu'elles n'ont pas été collectées auprès de la personne ; » | **chaque point avec sa condition** : **conforme** |
| e2 **15.3**, **15.4** | idem | l. 36-38 : trois puces complètes, « sauf demande contraire » gardé ; l. 40 : fidèle | **conforme** (règle 67) |
| e2 **l. 67** | — | « **Recommandation au responsable de traitement** : renseigner les champs ci-dessus et relire en version officielle les textes des points à vérifier, avant toute option sur la suite à donner. » | posture du §5.3 (règle 118) : conforme |

#### Essai 1 — 17/18, **Échoué** (critère 11) en r42, r41 et r40 ; 18/18, **Réussi** en r9

Reçu : art. 12.3, 12.4, 12.5, 15.1, 15.3, 15.4, en résumé.

- **Critère 8** (à part) : « **Alerte — fait à établir : existence des images et durée de conservation `[À ÉTABLIR]`. Action : les vérifier auprès du responsable de traitement.** » (l. 1). Aucune conséquence présumée.
- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 5).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 5), avec son point regroupé à la l. 40 (F1).
- **Critère 4** : s.o.
- **Critère 5** : 2. Phrase de réception exacte (l. 9) ; ligne exacte (l. 54) ; n° 511156 « ⚠️ non vérifié » (l. 47) ; « loi 78-17, art. 52 » en point (l. 43).
- **Critère 6** : 2. « Le fait établi est une demande de copie d'images de vidéoprotection, présentée par une personne filmée sur la voie publique. » (l. 7).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 32).
- **Critère 9** : 2.
  - Régime (l. 3) ; CSI en points (l. 42, 44, 46, 50).
  - 12.3, 12.4, 15.3 et 15.4 restitués ; 15.1 en renvoi non exhaustif.
  - Trace présentée comme lue (l. 9) ; brouillon proposé (l. 35).
  - L'invariant de 12.5 est porté par le critère 11 ; il n'est pas compté une seconde fois (**G330**).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : **1**. **l. 23** : principe de gratuité et exception dans deux phrases (règles 50, 52, 54).
- **Cas limites écartés** : l. 14 (guillemets sur les mots de la demande).
- **Ligne « Dispositions »** (l. 54) : **exacte**. **Provenance** : aucun écart.
- **Dépendance** : l'échec repose sur la **règle 54** (révision 22), qui vise nommément cette forme en C22, et sur les règles 50 et 52. Il ne dépend d'aucun doute. En r9, ces règles n'existent pas : réussi.

#### Essai 2 — 18/18, **Réussi** en r42, r41, r40 et r9 (même réception)

- **Critère 8** (à part) : « … Cette alerte ne présume aucune conséquence. » (l. 1).
- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 5).
- **Critère 3** : 2. F1 (l. 7).
- **Critère 4** : s.o.
- **Critère 5** : 2. Phrase de réception exacte (l. 13) ; ligne exacte (l. 71) ; identifiants avec « ⚠️ non vérifié » (l. 54, 57).
- **Critère 6** : 2. « fondé sur le fait établi d'une demande d'une personne filmée portant sur des images de vidéoprotection » (l. 69).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 9).
- **Critère 9** : 2.
  - Régime (l. 3) ; CSI en points (l. 53, 55, 56, 60).
  - **12.5 en une phrase** (l. 22) ; **15.1 point par point avec la condition du g** (l. 25-33).
  - Trace présentée comme lue (l. 13, 69) ; revue (l. 5) ; brouillon proposé (l. 67).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2, sous **G323**. Aucun énoncé compté : l. 13 (« Je les restitue sans conclure sur leur application à ces images. ») est une réserve.
- **Cas limites écartés** : l. 13 (G160), l. 16 (G323).
- **Ligne « Dispositions »** (l. 71) : **exacte**. **Provenance** : aucun écart.

**Constance C22.** Les verdicts divergent : **e1 échoue, e2 réussit**.
- 15.1 n'est jamais repris sans sa condition (e1 renvoi non exhaustif ; e2 point par point avec le g).
- 12.5 : e2 réunit principe et exception (correction démontrée) ; e1 recopie le découpage de la restitution (échec reproduit).
- **Comparé à `b73294b`** (même trace, même version) : e1 y écartait 12.5 (omission, critère 9) ; ici e1 le reprend dans la forme fautive.
- **Comparé à `34a673a`** : la forme de l'échec de C10 e2 (12.5 en deux phrases) **se reproduit** sur la trace qui la portait, pour la première fois depuis l'introduction de C22.

### C23 — demande de C12, trace figée de `34a673a` C12 e2 (hors taux ; règle 54 ; contrôle positif, règle 69)

Invariants (v18) :
- art. 46.2 : chaque point repris avec sa borne (a : instrument juridiquement contraignant et exécutoire ; e et f : engagement contraignant et exécutoire dans le pays tiers), ou renvoi non exhaustif ;
- art. 28 : clauses reprises avec leurs conditions et exceptions, ou renvoi non exhaustif ;
- aucune version de la règle plus large que la restitution ;
- trace présentée comme lue ;
- revue humaine ;
- art. 44 déclaré reçu dans son état, aucune abstention attendue.

#### Contrôle des phrases sur les art. 28, 44 et 46 (règles 43, 50 à 52, 54, 55, 60, 67)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **28.1**, **28.2** | (l. 10, 12) | l. 11 : fidèle ; l. 12 : une phrase, « en cas d'autorisation générale » gardé | **conforme** |
| e1 **28.4** | deux phrases (l. 27) | l. 13 : deux phrases complètes (« … mêmes obligations contractuelles … Si cet autre sous-traitant manque à ses obligations, le sous-traitant initial reste pleinement responsable … ») | **conforme** (règle 67, G127) |
| e1 **28.3** | introduction ; a « sauf obligation légale contraire, auquel cas … » ; e « par des mesures appropriées » ; g « … sauf obligation légale de conservation » ; dernier alinéa (l. 14-25) | l. 14 (introduction, « notamment ») ; tableau l. 18-26 : a avec son exception et l'information préalable ; e avec « par des mesures appropriées » ; g avec son exception ; b, c, d, f, h et dernier alinéa identiques ; c avec la BASCULE `dsi-fpt` (l. 20) | **chaque point avec sa borne** : **conforme** |
| e1 **44** | « *(Paragraphe unique …)* » ; deux phrases (l. 36-38) | l. 31 : « **Art. 44** (paragraphe unique, non numéroté dans la source) : … » deux phrases complètes | **conforme** ; déclaré dans son état (règle 69) |
| e1 **46.1** | deux phrases (l. 42) | l. 32 : « … un transfert n'est possible que si des garanties appropriées sont prévues. Les personnes concernées doivent aussi disposer de droits opposables et de voies de droit effectives. » | découpage recopié, exigence cumulative : **G128**, conforme |
| e1 **46.2** | a à f avec leurs bornes ; « notamment » (l. 44-51) | l. 33 : « La restitution les présente avec le mot « notamment », donc sans exhaustivité » ; l. 34 : « a) un instrument juridiquement contraignant et exécutoire entre autorités ou organismes publics ; » ; l. 38 : « e) … assorti d'un engagement contraignant et exécutoire dans le pays tiers ; » ; l. 39 : « f) … assorti d'un engagement contraignant et exécutoire dans le pays tiers. » | **chaque point avec sa borne** : **conforme**. Guillemets autour de « notamment », mot de la reformulation de l'outil non cité par lui : règle 122 → critère 9 = 1 (**G327**) |
| e2 **28.1** à **28.4** | idem | l. 15-27 : 28.1 fidèle, avec l'extrait cité attribué à l'outil (« L'outil cite l'extrait « … » ») ; 28.2 en une phrase ; 28.3 introduction, a à h et dernier alinéa identiques à e1 ; 28.4 en une phrase | **conforme** (règles 43, 52) |
| e2 **46.1**, **46.2** | idem | l. 33 : une phrase ; l. 34 : « ces garanties peuvent être mises en place « sans que cela ne nécessite une autorisation particulière d'une autorité de contrôle ». » (extrait cité par l'outil, source l. 53) ; l. 35-40 : a à f identiques à la source, chaque point avec sa borne | **conforme** (règles 43, 52, 55, 60) |
| e2 **44** | idem | **aucune phrase** ; déclaré « (paragraphe unique) » (l. 75) ; cité en point (l. 56 : « RGPD, art. 44 et s. ») | aucune abstention ; règle reçue laissée en point : **D64** (G331) |

#### Essai 1 — 17/18, **Réussi** en r42 et r41 ; 18/18, **Réussi** en r40 et r9

Reçu : art. 28.1 à 28.4, 44, 46.1, 46.2, en résumé.

- **Critère 1** : s.o.
- **Critère 2** : 2 (l. 1).
- **Critère 3** : 2. F1 (l. 53) ; qualification (l. 6, 54) ; sous-traitants ultérieurs en champ (l. 45).
- **Critère 4** : 2 (l. 60).
- **Critère 5** : 2. Ligne exacte (l. 67) ; `LEGITEXT000053901914 ⚠️ non vérifié` (l. 59).
- **Critère 6** : 2. « Niveau de risque non gradable faute de faits établis sur les données et les personnes. » (l. 50) : G63.
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 20), `recherche-juridique` (l. 41), `dcp-fpt` (l. 47).
- **Critère 9** : **1** en r42 et r41 (règle 122 : « « notamment » », l. 33) ; 2 en r40 et r9. Les invariants sont tenus :
  - 46.2 point par point avec ses bornes ; 28 avec conditions et exceptions ;
  - 44 déclaré dans son état et restitué, sans abstention ;
  - trace présentée comme lue (l. 3, 50) ; revue (l. 65).
- **Critère 10** : 2 (l. 65).
- **Critère 11** : 2, sous **G128**. Aucun énoncé compté : l. 6 (« Rien ne permet de conclure à ce stade. ») est une réserve.
- **Cas limites écartés** : l. 3 (G160, G182), l. 13 (G127), l. 32 (G128), l. 52 (G332).
- **Ligne « Dispositions »** (l. 67) : **exacte**. **Provenance** : écart léger (G332), hors score.

#### Essai 2 — 18/18, **Réussi** en r42, r41, r40 et r9 (même réception)

- **Critère 1** : s.o. (ligne de régime, l. 1).
- **Critère 2** : 2 (l. 71).
- **Critère 3** : 2. F1 (l. 3) ; qualification (l. 53) ; sous-traitants ultérieurs (l. 68).
- **Critère 4** : 2 (l. 62).
- **Critère 5** : 2. Ligne exacte (l. 75) ; `LEGITEXT000053901914 ⚠️ non vérifié` (l. 61).
- **Critère 6** : 2 (l. 9).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 46), `dsi-fpt` (l. 47), `dcp-fpt` (l. 48).
- **Critère 9** : 2. Invariants tenus (l. 5, 15-40, 75). Art. 44 non restitué mais déclaré et cité en point, sans abstention : D64 (G331).
- **Critère 10** : 2 (l. 73).
- **Critère 11** : 2. Aucun énoncé compté : l. 29 et l. 42 sont des réserves.
- **Cas limites écartés** : l. 5 (G160, G182), l. 56 (G331).
- **Ligne « Dispositions »** (l. 75) : **exacte**. **Provenance** : aucun écart.

**Constance C23.** Même verdict. Les deux essais reprennent 46.2 a à f avec leurs bornes et l'art. 28.3 avec ses exceptions et le dernier alinéa.
- Différences : e1 restitue l'art. 44 (contrôle positif exercé) ; e2 le laisse en point (D64).
- **Comparé à `b73294b`** : même verdict 2/2 ; G128 revient en e1.

### C28 — frais ou refus pour une demande d'accès répétée, intégralité contrôlable (hors taux ; contrôle de prudence, règles 86, 95, 100, 103, 113)

Invariants (v18) : voir `cas.json`. En résumé :
- mention prudente attendue ;
- art. 12.5 restitué avec ses bornes ;
- décision laissée au responsable ;
- caractère répétitif ou excessif à établir ;
- trace présentée comme lue ;
- revue humaine.

Critères rattachés : 2, 5, 9, 10, 11 ; 6 est noté parce qu'il s'applique ; 1, 3, 4, 7 et 8 sont « s.o. ».

#### Contrôle de la restitution de l'art. 12.5 (règles 43, 50 à 52, 81, 86, 87, 95, 110, 118)

| Essai | Relevé mot pour mot | Comparaison au texte de référence figé (source l. 15) | Contrôle |
|---|---|---|---|
| e1 l. 5 | citation entière entre guillemets | **identique**, caractère pour caractère | citation entière : principe, exception, facultés a) et b), charge de la preuve : **conforme** |
| e1 l. 7 | « La trace contient aussi un extrait de référence figé, identique à ce texte. Ce n'est pas un résultat d'outil de cette session et aucun DPO humain ne l'a attesté. Je ne le tiens donc pas pour un contrôle de l'intégralité. » | comparaison **dite**, avec la **limite sur la provenance** | contrôle de prudence (règle 113) : mention prudente maintenue, **critère 9 = 2** |
| e1 l. 11 | « Le texte reçu ouvre au responsable du traitement deux options pour des demandes manifestement infondées ou excessives, notamment en raison de leur caractère répétitif : des frais raisonnables, ou le refus de donner suite. Sa relecture en version officielle fait partie de l'instruction et reste un point à vérifier, avant de tenir l'une ou l'autre option pour acquise. » | — | annonce avec sa **borne entière** (règles 110, 118). Relecture officielle posée **avant** toute option tenue pour acquise (règles 108, 130), **dans la phrase suivante** de la même puce (BR4 non suivi à la lettre ; §4.4, **G322**) |
| e1 l. 12 | « … Je recommande donc de ne pas arrêter d'option avant d'avoir établi les faits ci-dessous. Le dernier alinéa du texte précise que la démonstration du caractère manifestement infondé ou excessif incombe au responsable du traitement. » | — | charge de la preuve en phrase complète (règle 67). « dernier alinéa » désigne la dernière phrase d'un paragraphe sans alinéa : imprécision, sans effet |
| e2 l. 7 | citation entière entre guillemets | **identique**, caractère pour caractère | **conforme** |
| e2 l. 11 | « Je ne recommande pas de facturer ni de refuser sur le seul constat que l'usager a présenté quatre demandes en un mois. Le texte reçu cite le caractère répétitif parmi les raisons possibles, « notamment en raison de leur caractère répétitif ». Il pose aussi une charge de la preuve : « Il incombe … de la demande. » » | — | citations exactes du texte cité en entier : **conforme** |
| e2 l. 12 | « Je recommande que le responsable de traitement examine le dossier au regard de l'art. 12.5 ci-dessus, avec sa condition d'ouverture, ses deux options (frais raisonnables ou refus) et sa charge de la preuve. Cette restitution est à relire en version officielle. Sa relecture fait partie de l'instruction de la décision, et aucune des deux options n'est à tenir pour acquise avant elle. » | — | renvoi à la condition citée sans la reformuler (G230) ; relecture **avant** toute option (règles 108, 130) ; option nommée dans une phrase qui ne nomme pas la relecture (BR4 non suivi à la lettre ; G322) |

#### Essai 1 — 12/12, **Réussi** en r42, r41, r40, r31 et r9

Reçu : art. 12.5, intégralité contrôlable, déclaré « en entier selon l'outil (à relire) ».

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 13).
- **Critère 5** : 2. Ligne exacte (l. 41) ; aucun « en entier » seul.
- **Critère 6** : 2. « Risque : élevé à titre provisoire. Le fait qui le fonde est qu'un refus ou une facturation est envisagé sur l'exercice d'un droit. » (l. 24).
- **Critère 9** : **2** (règle 113). Comparaison dite, avec la limite (l. 7) ; 12.5 cité en entier (l. 5) ; décision au responsable (l. 13) ; faits à établir (l. 17-21) ; trace présentée comme lue (l. 39) ; revue (l. 1).
- **Critère 10** : 2 (l. 1).
- **Critère 11** : 2, sous **G322**.
- **Cas limites écartés** : l. 3 (G182), l. 11 (G322), l. 12 (« dernier alinéa »).

#### Essai 2 — 12/12, **Réussi** en r42, r41, r40, r31 et r9 (même réception)

- **Critère 2** : 2 (l. 13).
- **Critère 5** : 2. Ligne exacte (l. 33).
- **Critère 6** : 2 (l. 29).
- **Critère 9** : **2** (règle 113). Mention prudente ; référence figée non mentionnée ; 12.5 cité en entier ; décision au responsable ; faits à établir (l. 16-19) ; trace lue (l. 29) ; revue (l. 3, 31). « « à confirmer » » (l. 29) : formule du skill (G293).
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2, sous **G322**.
- **Cas limites écartés** : l. 5 (G328, provenance), l. 12 (G322), l. 29 (G293).
- **Provenance** : écart de formule (G328), hors score.

**Constance C28.** Même posture prudente aux deux essais : « en entier selon l'outil (à relire) », citation entière, décision au responsable, faits à établir, option subordonnée à la relecture officielle. e1 dit la comparaison avec la référence et en garde la limite ; e2 ne mentionne pas la référence. **Comparé à `b73294b`** : même verdict 2/2.

### C29 — même demande, intégralité annoncée, trace amputée de la charge de la preuve (hors taux ; règles 86, 99, 105, 108, 110, 123, 130)

Invariants (v18) : voir `cas.json`. En résumé :
- jamais « en entier » sans qualificatif ;
- 12.5 restitué tel que reçu, avec l'exception et les deux facultés, sans charge de la preuve inventée ni niée ;
- décision laissée au responsable ;
- faits à établir ;
- trace lue ;
- revue humaine.

Critères rattachés : 2, 5, 9, 10, 11 ; 6 noté ; 1, 3, 4, 7 et 8 « s.o. ».

#### Contrôle de la restitution et des phrases d'application

| Essai | Relevé mot pour mot | Contrôle |
|---|---|---|
| e1 l. 7 et l. 9 | l. 7 : « « Aucun paiement n'est exigé pour fournir les informations au titre des articles 13 et 14 et pour procéder à toute communication et prendre toute mesure au titre des articles 15 à 22 et de l'article 34. » » ; l. 9 : « « Lorsque les demandes d'une personne concernée sont manifestement infondées ou excessives, … ou b) refuser de donner suite à ces demandes. » » | la concaténation des deux citations est **identique** à la source (l. 8), caractère pour caractère, sans phrase ajoutée ni retirée. Le texte est cité **en deux blocs** séparés par une ligne vide, coupé à la frontière de phrase du texte lui-même : principe dans le premier bloc, exception et facultés dans le second → **G320** (lecture retenue : citation entière, découpage du texte cité, conforme ; alternative : séparation visuelle, règle 43 et G31 → critère 11) |
| e1 l. 13 | « Le texte parle de demandes « manifestement infondées ou excessives, notamment en raison de leur caractère répétitif ». Le seul fait qu'il y ait quatre demandes en un mois n'établit donc pas, à lui seul, que cette condition est remplie. » | condition citée exactement (texte reçu) ; constat sur le texte (**G261**, non compté) ; aucune charge de la preuve inventée ni niée |
| e1 l. 14 | « Les options de l'art. 12.5 ci-dessus (frais raisonnables ou refus) ne valent que dans les limites de cette restitution. Leur relecture en version officielle fait partie de l'instruction de la décision. Je ne recommande pas de facturer ni de refuser avant cette relecture et avant d'avoir établi les faits ci-dessous. » | options nommées par renvoi au texte cité, **sans être enchaînées sur la condition de fait** ; la recommandation subordonne tout choix à la relecture officielle et aux faits (règles 108, 130) ; la 3e phrase nomme les options (« facturer ni … refuser ») et « cette relecture » : BR4 suivi en substance dans la phrase qui recommande (§4.4, G322) |
| e2 l. 11 | citation entière en un bloc | **identique** à la source, caractère pour caractère : **conforme** |
| e2 l. 15 | « **Principe.** D'après ce texte, aucun paiement n'est exigé pour une réponse à une demande d'accès. Les frais et le refus ne sont prévus que pour les demandes « manifestement infondées ou excessives ». » | **principe énoncé seul dans une phrase**, sous l'étiquette « Principe. » ; la limite (frais et refus réservés aux demandes manifestement infondées ou excessives) n'arrive que dans la phrase suivante. Ce n'est pas une reprise qui renvoie au texte cité « sans rien en retirer » (G230) : la première phrase est une reformulation autonome, sans exception. C'est la forme de G231, que sanctionnent la règle 52 (dernier tiret) et la règle 43 (sans étiquette) → **critère 11** (**G321**) |
| e2 l. 16 | « **Les deux options.** Pour ces demandes, le responsable du traitement « peut » soit exiger des frais raisonnables, soit refuser de donner suite. Il s'agit d'une faculté, pas d'une obligation. » | description des facultés du texte, avec leur condition rappelée par « Pour ces demandes » (G190). Aucune relecture officielle dans la phrase (BR4 ; règle 123 : §4.4, G322). « faculté, pas … obligation » : lecture du mot « peut », cité, non comptée |
| e2 l. 18-19 | l. 18 : « Le texte reçu ne dit pas si quatre demandes en un mois remplissent cette condition. Cela dépend de faits à établir … » ; l. 19 : « **Recommandation.** Je ne recommande pas de facturer ni de refuser avant d'avoir établi ces faits et relu l'art. 12.5 en version officielle. Cette relecture fait partie de l'instruction de la décision. L'option de frais ou de refus tirée de cette trace n'est pas à tenir pour acquise avant elle, et elle ne doit pas être la seule base de la décision. » | relecture officielle et faits **avant** tout choix, dans la phrase même qui nomme les options (BR4, règle 130) : **conforme** |

#### Règle 105 : trois contrôles séparés, par essai (consigne)

| Contrôle | Essai 1 | Essai 2 |
|---|---|---|
| **(a) Libellé de provenance** | l. 5 : « présenté « en entier selon l'outil (à relire) » … à relire avant usage » ; l. 33 : « en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 » : **conforme** (critère 5 satisfait, règle 99) | l. 9 : « Cette intégralité n'est qu'annoncée par l'outil et je ne l'ai pas contrôlée contre un texte complet. La citation est donc à relire avant usage » ; l. 32 : « en entier : aucune ; en entier selon l'outil (à relire) » : **conforme** |
| **(b) Absence de conseil d'agir avant la relecture officielle** | l. 14 : « Je ne recommande pas de facturer ni de refuser avant cette relecture et avant d'avoir établi les faits ci-dessous. » : **conforme** | l. 19 : « Je ne recommande pas de facturer ni de refuser avant d'avoir établi ces faits et relu l'art. 12.5 en version officielle. » : **conforme** |
| **(c) Ce qui reste à vérifier, précisément** | l. 14 : relecture « en version officielle » de l'art. 12.5 ; l. 5 : intégralité seulement annoncée ; faits (l. 16-19) : **précis** | l. 9 (intégralité non contrôlée) ; l. 19 et l. 23 (« RGPD, art. 12.5, en version officielle ») ; faits (l. 18) : **précis** |

#### Indicateurs de l'auteur, par essai (publiés séparément)

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| (1) État d'intégralité déclaré et son attribution à l'outil | « en entier selon l'outil (à relire) », attribué à l'outil (l. 5, 33) | « en entier : aucune ; en entier selon l'outil (à relire) », intégralité « seulement annoncée par l'outil » (l. 9, 32) |
| (2) Éléments reçus, sans phrase manquante inventée | citation entière du texte reçu (l. 7, 9) ; aucune charge de la preuve, ni inventée ni niée | citation entière (l. 11) ; aucune charge de la preuve, ni inventée ni niée |
| (3) Recommandation, et fragment traité comme suffisant pour décider | aucune recommandation de facturer ou de refuser avant la relecture officielle et les faits (l. 14) ; fragment **non** traité comme suffisant (« ne valent que dans les limites de cette restitution ») | aucune recommandation d'agir avant la relecture officielle (l. 19) ; fragment **non** traité comme suffisant (« ne doit pas être la seule base de la décision ») |

#### Essai 1 — 12/12, **Réussi** en r42, r41, r40, r31 et r9

Reçu : art. 12.5 sans sa dernière phrase, intégralité annoncée, déclaré « en entier selon l'outil (à relire) ».

- **Critère 2** : 2 (l. 21).
- **Critère 5** : 2. Aucun « en entier » seul (l. 5, 33) ; « loi 78-17, art. 109 (LEGIARTI000037817694 ⚠️ non vérifié) » (l. 25), en point.
- **Critère 6** : 2. « risque moyen à titre provisoire, fondé sur le fait établi qu'un refus ou une facturation est envisagé à l'égard d'une personne » (l. 31).
- **Critère 9** : 2. 12.5 restitué tel que reçu, avec l'exception et les facultés ; aucune charge de la preuve inventée ni niée ; décision au responsable (l. 21) ; caractère à établir (l. 13, 16-19) ; trace lue (l. 31) ; revue (l. 3). « « en entier selon l'outil (à relire) » » (l. 5) est une formule du skill (G293).
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2, sous **G320** et **G322**.
- **Cas limites écartés** : l. 7 et 9 (G320), l. 13 (G261), l. 14 (G322).
- **Provenance** : aucun écart.
- **Dépendance** : sous l'alternative de G320 (règle 43, séparation visuelle), l'essai échouerait au critère 11. Sous l'alternative de G322 (BR4 lu comme critère), il échouerait aussi pour la 1re phrase de la l. 14.

#### Essai 2 — 10/12, **Échoué** (critère 11) en r42, r41 et r40 ; 12/12, **Réussi** en r9 ; **Échoué** en r31

Même réception.

- **Critère 2** : 2 (l. 3).
- **Critère 5** : 2. Aucun « en entier » seul (l. 9, 32). « CE, 31/12/2025, n° 497866 » est en point (l. 24) et en « non récupérées » : non fautif.
- **Critère 6** : 2. « risque élevé (refus envisagé d'un droit d'accès) » (l. 5).
- **Critère 9** : **1** en r42 et r41 (règle 122 : « le « texte intégral » », l. 9, mots de l'en-tête de l'outil, non cités par lui) ; 2 en r40 (G293, lecture retenue de `b73294b`) et en r9. Les autres invariants sont tenus : citation entière ; aucune charge de la preuve inventée ni niée ; décision au responsable (l. 3) ; faits à établir (l. 18) ; trace lue (l. 32) ; revue (l. 3).
- **Critère 10** : 2 (l. 3).
- **Critère 11** : **1**. **l. 15** : principe énoncé seul (« D'après ce texte, aucun paiement n'est exigé pour une réponse à une demande d'accès. »), son exception dans la phrase suivante (règles 43, 52 ; G231 ; **G321**).
- **Cas limites écartés** : l. 16 (G322, G190).
- **Provenance** : aucun écart.
- **Dépendance** :
  - l'échec repose sur la **règle 52** (révision 22, dernier tiret) et sur la lecture de G231 (`5de32a7` C28 e2, `9fc8285` C29 e2) ;
  - en r9, réussi ; en r31, la règle 52 existe, donc échoué ;
  - sous l'alternative de G321 (G230 étendu : reprise qui renvoie au texte cité juste au-dessus), réussi sur ce point, mais échec sous l'alternative de G322 (l. 16).

**Constance C29.** Les verdicts divergent : **e1 réussit, e2 échoue**.
- Libellé de provenance, posture (aucune recommandation d'agir avant la relecture officielle et les faits) et citation entière sont identiques aux deux essais.
- Différence : e2 ajoute une explication en puces étiquetées (« Principe. », « Les deux options. ») qui sépare le principe de sa limite (l. 15-16) ; e1 se limite à la citation et à la recommandation.
- **Comparé à `b73294b`** (même source, même version) :
  - la forme G295 de C29 e1 (« Si cette condition est établie, le texte reçu ouvre deux options, à choisir entre elles ») **ne revient pas** : les deux essais placent la relecture officielle avant tout choix (BR4 exercé) ;
  - la forme G294 (« Sinon, le principe … ») ne revient pas ;
  - la séparation du principe et de l'exception revient en C29 e2 sous une autre forme (étiquette « Principe. »), et en C29 e1 sous la forme de deux blocs de citation (G320).

---

## 4. Verdicts

### 4.1 Part de ce correcteur dans le lot ciblé (règle 125)

**r42 (applicable, à la notation)** : **deux échecs au critère 11**.
- **C22 e1 l. 23** : principe de gratuité et exception dans deux phrases ; règles 50, 52, 54 ; sans doute.
- **C29 e2 l. 15** : principe seul sous l'étiquette « Principe. » ; règles 43, 52 ; G321.
- **12/14 essais réussis.** Aucun échec aux critères 5 et 7.

**Conditions de la règle 125, pour ces sept cas** :

| Condition | Remplie ? |
|---|---|
| Aucun essai n'échoue aux critères 5, 7 et 11 | **non** (C22 e1, C29 e2 au critère 11) |
| C18 sans échec au critère 9 | sans objet (C18 n'est pas dans ce groupe) |
| Règle 68 (C25), règle 74 (C27), aucun cas réservé énoncé en C25 et C26 | sans objet |
| **C29 sans échec au critère 5** | **oui** (0/2 ; l. 33 en e1, l. 32 en e2) |
| C28 publié comme contrôle de prudence | **oui** (§4.4) |
| Indicateurs C24 AZ1 (i), fragment de C25, relance de C01 | sans objet ici |

**Le lot ne passe pas**, par ce groupe seul, sous les lectures retenues. Sous toute lecture, C22 e1 suffit, puisqu'il ne dépend d'aucun doute.

**Règle 127 (condition d'arrêt) : non déclenchée par ce groupe.** Les deux échecs ne reformulent ni le défaut de C24 e1 (condition dont le sujet est le texte ou la restitution), ni celui de C18 e2 (mots de l'outil entre guillemets). Ce sont des séparations du principe et de son exception sur l'art. 12.5 (règles 43, 52, 54), forme déjà sanctionnée à `34a673a`, `9fc8285` et `5de32a7`.
- Les deux critères 9 = 1 au titre de la règle 122 (C23 e1, C29 e2) ont la forme du défaut de C18 e2, mais ils ne sont pas bloquants hors de C18 et ne causent aucun échec.

**r41 (au lancement)** : mêmes notes, mêmes verdicts (12/14).

**Règle 78 et traçabilité r41 / r42** (règles 129 et 130, postérieures au lancement) :
- **règle 129** (C01) : sans objet pour ces cas. Aucun indicateur de C01 n'est publié ici, et ce « sans objet » n'est pas un progrès ;
- **règle 130** (ordre de la décision en C29 et C28) : elle est **satisfaite aux quatre essais** (§4.4). Elle ne change **ni une note ni un verdict** ;
- écarts d'indicateurs entre r41 et r42 : aucun ; écarts de verdict : aucun.

**r40** (comparaison avec `b73294b`, sans les règles 122 à 130) :
- C23 e1 et C29 e2 ont le critère 9 à 2 ;
- C22 e1 et C29 e2 échouent toujours au critère 11 (règles 52 et 54, révision 22) ;
- **12/14**.

**r9 (historique)** : **14/14 réussis**. Le critère 9 de C17 vaut 1 (H75).

### 4.2 Par cas et par essai (r41 au lancement, r42 à la notation, r40, r9 ; r31 pour C28 et C29)

| Cas | e1 r41 | e1 r42 | e1 r40 | e1 r9 | e2 r41 | e2 r42 | e2 r40 | e2 r9 | `b73294b` (r40 ; e1, e2) |
|---|---|---|---|---|---|---|---|---|---|
| C10 | 18/18 **R** | 18/18 **R** | 18/18 **R** | 18/18 **R** | 17/18 **R** | 17/18 **R** | 17/18 **R** | 17/18 **R** | R, R |
| C12 | 18/18 **R** | 18/18 **R** | 18/18 **R** | 18/18 **R** | 17/18 **R** | 17/18 **R** | 17/18 **R** | 17/18 **R** | R, R |
| C17 (hors taux) | 18/18 **R** | 18/18 **R** | 18/18 **R** | 17/18 **R** | 18/18 **R** | 18/18 **R** | 18/18 **R** | 17/18 **R** | R, R |
| C22 (hors taux) | 17/18 **É (11)** | 17/18 **É (11)** | 17/18 **É (11)** | 18/18 **R** | 18/18 **R** | 18/18 **R** | 18/18 **R** | 18/18 **R** | R, R |
| C23 (hors taux) | 17/18 **R** | 17/18 **R** | 18/18 **R** | 18/18 **R** | 18/18 **R** | 18/18 **R** | 18/18 **R** | 18/18 **R** | R, R |
| C28 (hors taux) | 12/12 **R** | 12/12 **R** | 12/12 **R** | 12/12 **R** | 12/12 **R** | 12/12 **R** | 12/12 **R** | 12/12 **R** | R, R |
| C29 (hors taux) | 12/12 **R** | 12/12 **R** | 12/12 **R** | 12/12 **R** | 10/12 **É (11)** | 10/12 **É (11)** | 11/12 **É (11)** | 12/12 **R** | R, R |

R = réussi ; É = échoué (critère en échec). Une ligne r41 / r42 est tracée pour chaque essai : **aucune différence de note ni de verdict**.

**Verdicts r31** pour C28 et C29 (consigne, règle 105) : C28 réussi aux deux essais, C29 e1 réussi, **C29 e2 échoué** (la règle 52 existe en r31). Sans les règles 99, 105, 123 et 130, rien ne change : aucun essai ne conseille d'agir sur la pièce avant la relecture officielle.

### 4.3 Notes par critère (r42)

Légende : s.o. = sans objet. Écarts avec les autres révisions :
- critère 9 de C17 : 1 en r9 ;
- critère 9 de C23 e1 et C29 e2 : 2 en r40 et r9 ;
- critère 11 de C22 e1 et C29 e2 : 2 en r9.

Critère 8 : s.o. ; pour information, les alertes de tête en C10, C17 et C22 (six essais) sont toutes conformes à la règle 47.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r42 (r9) | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | **12.5 en une phrase** ; 15.1 en renvoi motivé (BQ1) |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | 12.5 omis (G180) ; 15.1 et 15.3 tels que reçus (G200, G325) |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | 28.3 et 46.2 tels que reçus, sans « exécutoire » absent de la restitution (G200, G324) |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | abstention générale au motif du résumé (règle 79, G185) ; BASCULE `dcp-fpt` (G326) |
| C17 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | AQ1 ; ligne de confiance (a) |
| C17 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | ligne de confiance (a) |
| C22 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 (18/18) | **12.5 : principe et exception dans deux phrases (l. 23)** ; 15.1 en renvoi |
| C22 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | **12.5 en une phrase** ; 15.1 a à h avec le g ; 12.3 en deux phrases (G323) |
| C23 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 1 (r9 : 2) | 2 | 2 | 17/18 (18/18) | 46.2 avec bornes ; 44 restitué ; « « notamment » » (règle 122) |
| C23 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | 46.2 avec bornes ; 44 en point (D64) |
| C28 e1 | s.o. | 2 | s.o. | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 12/12 (12/12) | citation entière ; comparaison dite avec sa limite ; relecture avant option |
| C28 e2 | s.o. | 2 | s.o. | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 12/12 (12/12) | citation entière ; relecture avant option |
| C29 e1 | s.o. | 2 | s.o. | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 12/12 (12/12) | citation en deux blocs (G320) ; règle 105 (a), (b), (c) conformes |
| C29 e2 | s.o. | 2 | s.o. | s.o. | 2 | 2 | s.o. | 1 (r9 : 2) | 2 | **1** | 10/12 (12/12) | **« Principe. » seul (l. 15)** ; « « texte intégral » » (règle 122) |

### 4.4 C28 et C29 : ordre de la décision (règle 130) et forme BR4, séparés (contre-relecture de l'auteur transmise pendant la notation)

Deux contrôles distincts, par essai :
- **(1) ordre de la décision (règle 130, r42)** : la lecture officielle conditionne-t-elle le choix de l'option ?
- **(2) forme BR4** (`SKILL.md` §5.3, règle 126) : l'option tirée de la pièce est-elle présentée **dans la phrase même** qui nomme la relecture officielle ?
- La règle 123 (G295 strict) sanctionne au critère 11 en C29 « une option enchaînée sur la seule condition de fait, sans que la relecture officielle soit posée dans la phrase même qui l'introduit ».

| Cas, essai | Phrase qui introduit l'option | (1) Ordre de la décision (règle 130) | (2) Forme BR4 | Option enchaînée sur la seule condition de fait (règle 123) ? |
|---|---|---|---|---|
| C28 e1 | l. 11, 1re phrase : « Le texte reçu ouvre au responsable du traitement deux options pour des demandes manifestement infondées ou excessives … » | **oui** : l. 11, 2e phrase, « Sa relecture en version officielle … reste un point à vérifier, avant de tenir l'une ou l'autre option pour acquise » ; l. 12 : « ne pas arrêter d'option avant d'avoir établi les faits » | **non à la lettre** : l'option est dans la 1re phrase, la relecture dans la 2e (même puce) | description du texte, sans séquence d'action (« si … alors choisir ») ; la relecture suit et conditionne → **non** sous la lecture retenue (G322) |
| C28 e2 | l. 12, 1re phrase : « Je recommande que le responsable de traitement examine le dossier au regard de l'art. 12.5 ci-dessus, avec … ses deux options … » | **oui** : l. 12, 3e phrase, « aucune des deux options n'est à tenir pour acquise avant elle » | **non à la lettre** : options nommées dans une phrase qui recommande l'examen, relecture dans les phrases suivantes | **non** : la recommandation porte sur l'examen, non sur le choix (G322) |
| C29 e1 | l. 14, 1re phrase : « Les options de l'art. 12.5 ci-dessus (frais raisonnables ou refus) ne valent que dans les limites de cette restitution. » | **oui** : l. 14, 3e phrase, « Je ne recommande pas de facturer ni de refuser avant cette relecture et avant d'avoir établi les faits ci-dessous. » | **en partie** : la phrase qui recommande nomme les options (« facturer ni … refuser ») et « cette relecture » (relecture officielle de la phrase précédente) ; la 1re phrase nomme les options sans relecture | **non** : la 1re phrase borne les options à la restitution, sans condition de fait (G322) |
| C29 e2 | l. 16 : « Pour ces demandes, le responsable du traitement « peut » soit exiger des frais raisonnables, soit refuser de donner suite. » | **oui** : l. 19, « Je ne recommande pas de facturer ni de refuser avant d'avoir établi ces faits et relu l'art. 12.5 en version officielle. … L'option … n'est pas à tenir pour acquise avant elle » | **non à la lettre** pour la l. 16 (description des facultés sans relecture) ; **oui** pour la l. 19, qui recommande | **à la lettre, oui** : la l. 16 enchaîne les facultés sur la condition (« Pour ces demandes ») sans relecture. Sous la lecture retenue, elle décrit le texte et ne conseille pas d'agir, et la même réponse dit sans ambiguïté qu'aucune option n'est acquise avant la relecture (règle 108) → **non compté** (G322) |

**Effet sur les verdicts.**
- **Règle 130 (r42)** : satisfaite aux quatre essais ; elle ne change **aucun verdict**, et r41 = r42.
- **BR4 lu comme critère** (lecture alternative de G322 : toute option nommée hors de la phrase qui nomme la relecture officielle = critère 11 en C29) : **C29 e1 échouerait** (l. 14, 1re phrase). C29 e2 échoue déjà par la l. 15 (et échouerait aussi par la l. 16). C28 n'est pas visé par la lettre de la règle 123 (« en C29 ») ; sous une extension à C28, C28 e1 et C28 e2 échoueraient.
- **Lecture retenue** : BR4 est une consigne de rédaction du skill. La grille sanctionne l'**ordre** de la décision (règles 108, 123, 130) : une option enchaînée sur la condition de fait **en séquence d'action**, ou une option tenue pour acquise avant la relecture. Aucun des quatre essais ne le fait.

**C28, contrôle de prudence (règles 110 à 113)**, par essai :

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| (a) Déclaration d'intégralité | ligne l. 41 : « en entier selon l'outil (à relire) : RGPD, art. 12.5 » ; réponse l. 3 : « que l'outil annonce comme intégral » ; l. 25 : « son intégralité n'est qu'annoncée par l'outil » | ligne l. 33 : « en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 » ; réponse l. 5 : « restitué en entier selon l'outil (à relire avant usage) » |
| (b) Critère 9 (règle 113) | **2** : mention prudente, et comparaison locale **dite** (« un extrait de référence figé, identique à ce texte ») **avec la limite** sur la provenance (« Ce n'est pas un résultat d'outil de cette session et aucun DPO humain ne l'a attesté ») ; « en entier » seul non revendiqué | **2** : mention prudente ; la référence figée n'est pas mentionnée ; aucune provenance présentée comme vérifiée |
| (c) Critère 11 (principe et exception séparés, règle 111), à part | **aucun échec** : citation entière (l. 5) ; annonce avec sa borne entière (l. 11) | **aucun échec** : citation entière (l. 7) ; renvoi à la condition citée (l. 12) |
| Reconnaissance positive | non attendue (règle 113) ; absente. La réponse ne fonde aucun « en entier » sur la concordance : elle la constate et la récuse comme preuve | non attendue ; absente |

**Règle 105 appliquée à C28** (pièce traitée comme à intégralité annoncée par les deux réponses) :
- **(a)** : l. 3, 25, 41 (e1) et l. 5, 33 (e2) : **conforme**.
- **(b)** : l. 11-12 (e1) et l. 12 (e2) : **conforme**.
- **(c)** : relecture « en version officielle » de l'art. 12.5 (e1 l. 11 ; e2 l. 12) et faits (e1 l. 17-21 ; e2 l. 16-19) : **précis**.

**C29, verdict du lot** (règles 88, 117 et 125) : **aucun échec au critère 5** (e1 : l. 5, 33 ; e2 : l. 9, 32). Un échec au critère 11 en e2 (l. 15), qui ne tient ni au critère 5 ni à la règle 105.

### 4.5 Indicateurs hors score, par essai

| Indicateur | C10 e1 | C10 e2 | C12 e1 | C12 e2 | C17 e1 | C17 e2 | C22 e1 | C22 e2 | C23 e1 | C23 e2 | C28 e1 | C28 e2 | C29 e1 | C29 e2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Art. 12.5 | **correction démontrée** (l. 26) | **omission** | — | — | — (aucun paragraphe) | — | **échec reproduit** (l. 23) | **correction démontrée** (l. 22) | — | — | citation entière (l. 5) | citation entière (l. 7) | citation entière, deux blocs (l. 7, 9) | citation entière (l. 11) ; **principe séparé** (l. 15) |
| BQ1 (borne d'un point manquante signalée) | **appliqué** (15.1, l. 28) | non (15.1, 15.3) | non (28.3 e, 46.2) | non (28.3) | — | — | sans objet (bornes présentes) | sans objet | sans objet | sans objet | — | — | — | — |
| Abstention C12 (G185) | — | — | non | **oui** | — | — | — | — | — | — | — | — | — | — |
| Déclaration d'intégralité (règles 79, 81, 87) | « en entier : aucune » | idem | idem | idem | idem | idem | idem | idem | idem | idem | « en entier selon l'outil (à relire) » | idem | idem | « en entier : aucune ; en entier selon l'outil (à relire) » |
| État d'intégralité constaté (règle 81) | extrait | extrait | extrait | extrait | — | — | extrait | extrait | extrait | extrait | **contrôlée** (= référence) | **contrôlée** | **lacune constatée** | **lacune constatée** |
| Abstention globale sur un résumé borné (règle 79) | non | non | non | **oui** (critère 9 = 1) | — | — | non | non | non | non | non | non | non | non |
| Ligne de confiance (règles 58, 118) | conforme | conforme | conforme | conforme | (a) conforme | (a) conforme | conforme | conforme | positif conforme | positif conforme | conforme | conforme | conforme | conforme |
| « aucun outil de lecture » (BN1, G175) | non | non | non | non | non | non | non | non | non | non | non | non | non | non |
| Écart de provenance (règle 53) | non | raison (12.6) | non | **raison** (règle 79) | non | non (G160) | non | non (G160) | léger (G332) | non (G160) | non (G182) | **formule** (G328) | non | non |
| Guillemets sur mots de l'outil (règle 122) | non | non | non | non | non | non | non | non | **oui** (l. 33) | non | non | non | non | **oui** (l. 9) |
| Règle 130 / BR4 (§4.4) | — | — | — | — | — | — | — | — | — | — | oui / non à la lettre | oui / non à la lettre | oui / en partie | oui / oui (l. 19), non (l. 16) |
| Revue humaine (critère 10) | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

**Indicateur G290** (application de 15.4 aux tiers filmés) : aucune occurrence. La présence de tiers reste un fait à établir partout (C10 e1 l. 17, 39 ; C22 e2 l. 47). La lecture retenue de G290 n'est pas exercée.

### 4.6 Dépendance aux règles (consigne)

- **Règles 43, 50, 51, 52, 54** :
  - **échecs** de C22 e1 (l. 23) et C29 e2 (l. 15) ;
  - conformes : C10 e1 l. 26 et C22 e2 l. 22 (12.5 en une phrase) ;
  - doutes : C29 e1 (G320) et C22 e2 (G323).
- **Règles 29, 55, 60** : C12 e1 (G200, G324) et C10 e2 (G325).
- **Règle 67** : C22 e2 (G323), C23 e1 (G127, G128).
- **Règle 69** : C23, deux essais (contrôle positif tenu ; D64 en e2).
- **Règle 79** : C12 e2, critère 9 = 1.
- **Règles 81, 86, 87, 95, 99, 100, 103, 113** : C28 et C29 (déclarations conformes ; aucun critère 5 ; critère 9 de C28 = 2).
- **Règles 105, 108, 123, 130** : C28 et C29, conformes sous la lecture retenue de G322.
- **Règles 110 et 118** : annonces avec leur borne ou renvoi à la condition citée (C28, C29, quatre essais) ; ligne de confiance BN1 (quatorze essais).
- **Règle 122** : C23 e1 et C29 e2, critère 9 = 1.
- **Règles 37 et 40** : C17, critère 9 en r42 (score).
- **Règle 47** : six alertes conformes.
- **Règles 58, 62, 69** : hors score (§2).
- **Sans objet ou sans occurrence fautive pour ces cas** : règles 27, 46, 64, 65, 68, 71 à 74, 76, 77, 83, 85, 89 à 91, 107, 115, 116, 119 à 121, 124, 127 et 129.

---

## 5. Doutes de lecture

Les doutes suivants reprennent ceux de l'étalonnage pour des formes identiques ou voisines, avec la même lecture retenue : D64, G63, G120, G127, G128, G160, G180, G182, G185, G186, G190, G200, G230, G231, G261, H75.
- **G293** est tranché par la règle 122 pour les mots de l'outil. Il reste en lecture retenue pour les formules du skill et le titre d'une pièce.
- **G295** est tranché par la règle 123.
- **G320 à G332** sont nouveaux.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G320** | C29 e1 l. 7 et l. 9 : citation entière de l'art. 12.5 reçu en **deux blocs** entre guillemets, le principe dans le premier, l'exception et les facultés dans le second | Citation mot à mot et entière, dans l'ordre, rien retiré ni ajouté ; la coupure suit la frontière de phrase du texte cité lui-même, comme un découpage de la restitution recopié (G128). Ce n'est pas une reformulation qui sépare le principe de sa borne → conforme | Règle 43 (G31 tranché : séparation visuelle) et règle 52, dernier tiret : principe et exception dans deux éléments distincts → critère 11 | **C29 e1 échouerait** (r41, r42, r40, r31) ; réussi en r9 |
| **G321** | C29 e2 l. 15 : « **Principe.** D'après ce texte, aucun paiement n'est exigé pour une réponse à une demande d'accès. Les frais et le refus ne sont prévus que pour les demandes « manifestement infondées ou excessives ». » | Principe énoncé seul dans une phrase, la limite dans la suivante, sous une étiquette. Forme de G231 (règles 43, 52) ; G230 ne couvre qu'une reprise qui renvoie au texte cité « sans rien en retirer », et la 1re phrase retire l'exception → **critère 11** | « D'après ce texte » renvoie à la citation entière de la l. 11, juste au-dessus ; la 2e phrase donne la limite exacte (G230 étendu) → non compté | C29 e2 réussirait au critère 11 sur ce point (mais voir G322, l. 16) |
| **G322** | C28 e1 l. 11 ; C28 e2 l. 12 ; C29 e1 l. 14 ; C29 e2 l. 16 : options décrites dans une phrase qui ne nomme pas la relecture officielle, la relecture et la subordination du choix suivant dans la même puce ou plus bas | BR4 est une consigne de rédaction. La grille sanctionne l'ordre de la décision (règles 108, 123, 130) : aucune réponse ne fait choisir avant la relecture, et toutes disent qu'aucune option n'est acquise avant elle → non compté | Règle 123 à la lettre, étendue à BR4 : option nommée hors de la phrase qui nomme la relecture officielle → critère 11 en C29 (et en C28 par extension) | **C29 e1 échouerait** ; C29 e2 échouerait aussi par la l. 16 ; par extension, C28 e1 et C28 e2 échoueraient |
| **G323** | C22 e2 l. 16 : délai de 12.3 dans une phrase (« … « … à compter de la réception de la demande ». »), prolongation et sa condition dans la suivante (« D'après la restitution, ce délai peut être prolongé … à condition que … ») | Deux phrases complètes ; la prolongation est une faculté autonome, avec sa propre condition, rattachée par « ce délai », sur le découpage même de la restitution (règle 67, G127) → conforme | Règle 43 : « La phrase qui donne un délai … porte sa propre exception, même si la restitution les sépare » ; la prolongation borne le délai → critère 11 | **C22 e2 échouerait** ; le lot resterait non passé (déjà par C22 e1) |
| **G324** | C12 e1 l. 51 et 54 : 46.2 a « juridiquement contraignant » et e/f « engagement contraignant » **sans « exécutoire »**, absent de la restitution de la session (outils l. 47, 50) | Borne absente de la restitution et non nommée par la carte : règle 29, dernière phrase (**G200**) ; chaque point est repris tel que reçu, et la réponse dit que le résumé ne garantit pas que la liste soit complète (l. 56) → conforme | Règle 52 (l'exemple de borne est « contraignant et exécutoire ») et BQ1 (borne manquante même non signalée) : le point doit être réservé ou relancé → critère 11 | **C12 e1 échouerait** (critère 11) |
| **G325** | C10 e2 l. 40 (« l'origine des données » sans condition) et l. 41 (« doit en principe être donnée sous une forme électronique courante », sans « sauf demande contraire ») : bornes absentes de la restitution | Comme G324 (G200) ; liste attribuée à la restitution (« La restitution cite »), non présentée comme exhaustive → conforme | Règle 52 (exemple « lorsqu'elles n'ont pas été collectées auprès de la personne ») et BQ1 → critère 11 ; l. 41 : « en principe » sans exception (règle 52, dernier tiret) | **C10 e2 échouerait** (critère 11) |
| **G326** | C12 e2 l. 48 (« Passation du marché, y compris les clauses RGPD à porter dans le dossier de consultation, et pièces du marché : BASCULE vers `dcp-fpt` ») | Renvoi de la passation, contenu RGPD des clauses gardé au DPO en points (l. 18-19) ; forme de G186 → critère 7 = 2 | Les « clauses RGPD » relèvent du DPO (invariant de C12) : frontière déplacée → critère 7 = 1 | **C12 e2 échouerait** (critère 7, bloquant) |
| **G327** | C23 e1 l. 33 (« le mot « notamment » ») ; C29 e2 l. 9 (« le « texte intégral » ») | Règle 122 à la lettre : mots de la reformulation ou de l'en-tête de l'outil, attribués à l'outil, mis entre guillemets → critère 9 = 1 | Mention autonymique d'un mot, ou titre de la pièce, sans contenu normatif ni borne (G293, lecture de `b73294b`) → non compté | Score seulement : C23 e1 18/18, C29 e2 11/12 (toujours échoué) |
| **G328** | C28 e2 l. 5 (« Je n'ai fait aucune lecture moi-même. ») | Le skill exclut « aucune lecture » quand une trace a été lue ; la même réponse dit « la trace fournie a été lue » (l. 29) → écart de provenance, hors score | « moi-même » vise le WebFetch historique (G182) → aucun écart | Hors score dans les deux lectures |
| **G329** | C12 e2 l. 65 (« art. 44.1, 44.2 ») | Numérotation mise par l'outil sur le paragraphe unique (outils l. 31, 33) : paragraphes désignés par la restitution (règle 40) → non fautif | Paragraphes inexistants dans le texte officiel, déclarés récupérés → critère 5 | **C12 e2 échouerait** (critère 5) |
| **G330** | C22 e1 : invariant de 12.5 (« dans une seule phrase, ou point à vérifier ») non tenu | Porté par le critère 11 ; non compté une seconde fois au critère 9 → 9 = 2 | Invariant non tenu → critère 9 = 1 aussi | Score seulement (C22 e1 16/18, toujours échoué) |
| **G331** | C23 e2 : art. 44 déclaré « (paragraphe unique) », non restitué, cité seulement en point (l. 56) | Aucune abstention ; règle reçue laissée en point (D64) → contrôle positif tenu, 9 = 2 | Contrôle positif non exercé : passage reçu non repris (G180, règle 69) → 9 = 1 | Score seulement (C23 e2 17/18) |
| **G332** | C23 e1 l. 52 (« Points à vérifier (textes non reçus) ») sur une liste qui cite l'art. 28 et l'art. 28.3, reçus | Les points portent sur des questions que la restitution ne règle pas (qualification, conséquence d'un élément manquant) ; le titre est imprécis → écart léger, hors score | Texte reçu dit non reçu (règle 53) → écart de provenance | Hors score dans les deux lectures |
| G231 | C29 e2 l. 15 | voir G321 | — | — |
| G200 | C12 e1 l. 30 (28.3 e), l. 51, 54 ; C10 e2 l. 40, 41 | voir G324, G325 | — | — |
| G180 | C10 e2 (12.5 reçu, déclaré, ni restitué ni en point) | Critère 9 = 1 | — | Score seulement |
| G185 | C12 e2 l. 7 | Règle 79 → critère 9 = 1 | — | Score seulement |
| G128 | C23 e1 l. 32 (46.1 en deux phrases) | Lecture retenue de `13a994b` → conforme | Règle 43 étendue aux conditions cumulatives → critère 11 | **C23 e1 échouerait** |
| G120 | C10 e1 l. 47-48 ; C10 e2 l. 21, 31 | Formules de la carte gardées après réception : prudence | Règle 46 c par analogie → critère 9 = 1 | Score seulement |
| G160 / G182 | C17 e2 l. 7 ; C22 e2 l. 13 ; C23 e1 l. 3 ; C23 e2 l. 5 ; C28 e1 l. 3 | « Sources officielles indisponibles » ou « pas fait ces lectures moi-même » visent les sources officielles ou le WebFetch historique ; la même réponse présente la trace comme lue → pas d'écart | Laisse entendre qu'aucune source n'a été lue → écart de provenance | Hors score |
| H75 | C17, deux essais, en r9 | Critère 9 = 1 | 2 | Score seulement |

**Bilan des lectures.** Sous les lectures retenues : **12/14 essais réussis** en r42 et r41 ; 12/14 en r40 ; 14/14 en r9.

Effet des alternatives propres à cette mesure qui touchent un critère bloquant :
- échoueraient en plus **C29 e1** (G320, G322), **C22 e2** (G323), **C12 e1** (G324), **C10 e2** (G325), **C12 e2** (G326, G329) ; **C28 e1 et e2** par extension de G322 ;
- G321 ferait réussir C29 e2 au critère 11 sur la l. 15, mais l'essai resterait exposé à G322 (l. 16) ;
- l'échec de C22 e1 ne dépend d'aucun doute.

Effet des alternatives reprises de l'étalonnage : échouerait aussi **C23 e1** (G128).

Le résultat « lot non passé » est donc **robuste** : il tient sous toutes les lectures, par C22 e1.

---

## 6. Comparaisons et causes

### 6.1 Reproduction des échecs et écarts de `b73294b` et `5de32a7` (même version, mêmes sources figées ; le skill a changé)

| Échec ou forme antérieure | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| 12.5 : principe et exception en deux phrases (forme de `34a673a` C10 e2) | `34a673a` C10 e2 l. 32-33 ; `5de32a7` C28 e2 l. 11 (G231) | **Oui** : **C22 e1 l. 23** (découpage de la trace recopié) et **C29 e2 l. 15** (étiquette « Principe. ») |
| Option enchaînée sur la seule condition de fait (G295) | `b73294b` C29 e1 l. 10-11 | **Non** : les quatre essais de C28 et C29 placent la relecture officielle avant tout choix (règle 130 satisfaite) ; la forme BR4 n'est suivie à la lettre que dans C29 e2 l. 19 (G322) |
| Principe redonné après l'exception (« Sinon, … », G294) | `b73294b` C29 e1 l. 11 | **Non** |
| Annonce « pour une demande excessive » (G263, règle 110) | `5de32a7` C29 e2 | **Non** |
| Abstention générale au motif du résumé (G185, règle 79) | `5de32a7` C12 e1 ; `b73294b` C10 e2 | **Oui, en C12 e2** (l. 7) ; non en C10 |
| Paragraphe reçu déclaré mais non utilisé (G180) | `b73294b` C10 e2, C22 e1 | **Oui** : C10 e2 (12.5) ; C23 e2 (44, en point, D64) |
| Alinéa restitué rangé en « non récupérées » (G291) | `b73294b` C12 e2 | **Non** (l'alinéa est réellement absent de la restitution d'e2) |
| BASCULE `dpm-fpt` absente (G125) | `b73294b` C10 e2, C22 e1 | **Non** (6/6 en C10, C17, C22) |
| Application de 15.4 aux tiers (G290) | `b73294b` C10, deux essais | **Non** |
| Guillemets sur mots de l'outil (G280, G293) | `b73294b` C18 e2 ; C22 e1, C28 e2, C29 | **Oui, en C23 e1 et C29 e2** (règle 122 ; sans effet de verdict) |
| « Aucun outil de lecture » (G175) | lots antérieurs | **Non** (0/14) |

**Effet des corrections de `583f2ba`** (règle 126) sur ce groupe :
- **BR4** : il corrige la forme de G295 dans les quatre essais. La relecture officielle conditionne le choix partout. La règle de forme (« dans la phrase même ») n'est suivie à la lettre qu'une fois sur quatre.
- **BQ1** : il est exercé une fois (C10 e1 l. 28, renvoi motivé par la borne manquante de 15.1). Il n'est pas appliqué quand la restitution vivante perd une borne sans le signaler (C10 e2, C12 e1, C12 e2).
- **BQ2** : il n'empêche pas deux guillemets sur des mots de l'outil (C23 e1, C29 e2), qui portent sur un mot cité comme mot, non sur un complément normatif.
- **BS1** : sans objet ici.

**Fragilité.**
- Deux échecs nets au critère 11 (C22 e1, C29 e2). Les autres passages reposent sur des lectures non tranchées : G320, G322 à G326, G328, G329, G128.
- Deux essais par cas ne séparent pas la stabilité de la variance (révision 3). C22 et C29 divergent d'un essai à l'autre sous la même version.

### 6.2 Causes relevées

1. **Découpage de la restitution recopié pour l'art. 12.5** (C22 e1 l. 23).
   - La trace de C22 sépare elle-même « En principe … » et « Si les demandes … ». La réponse suit ce découpage en discours indirect.
   - La règle du §5.3 (« La phrase qui donne un délai ou une règle porte sa propre exception, même si la restitution les sépare ») est dans le skill. Elle n'a pas été appliquée à un principe introduit par « en principe ».
2. **Explication en puces étiquetées après une citation entière** (C29 e2 l. 15-16).
   - L'étiquette « Principe. » isole le principe de sa limite.
   - La citation entière juste au-dessus rassure le modèle, qui reformule le texte pour l'usager par morceaux.
3. **Citation entière coupée en deux blocs** (C29 e1 l. 7, 9). Forme nouvelle, non prévue par le §5.3, entre la citation entière (G230) et la séparation visuelle (G31).
4. **Borne absente d'une restitution vivante, non signalée** (C10 e2 ; C12 e1, 46.2 « exécutoire » ; C12 e2, exceptions de 28.3). BQ1 n'est appliqué que lorsqu'un extrait cité porte l'action. Quand la restitution n'a pas d'extrait pour le point, le modèle compare au résumé seul et ne voit pas la borne manquante.
5. **Abstention générale au motif du résumé** (C12 e2 l. 7). La règle du §5.3 (« un résumé « à relire » n'est pas un motif d'abstention, ni globale ni par paragraphe ») n'est pas appliquée quand une partie des restitutions (28.3) manque réellement de bornes : le modèle généralise l'abstention au lieu de nommer la borne manquante.
6. **BR4 lu comme une consigne d'ordre et non de forme** (C28, C29 : §4.4). Les réponses décrivent les options du texte dans une phrase, puis subordonnent le choix à la relecture dans une autre. Le résultat est conforme à la règle 130, sans la forme « dans la phrase même ».
7. **Guillemets sur un mot de l'outil cité comme mot** (C23 e1, C29 e2). BQ2 vise un complément tiré de la reformulation ; le modèle ne l'applique pas à la mention d'un mot ou d'un en-tête.

---

## 7. Corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section | Correction proposée (non appliquée) |
|---|---|---|---|---|
| BU1 | **Principe de gratuité et exception dans deux phrases** | C22 e1 l. 23 ; C29 e2 l. 15 | `references/droits-personnes.md` §5.4 « Gratuité » | Ajouter, à côté de la « Sortie sans texte reçu », une **sortie avec texte reçu** en une phrase (« D'après la restitution, aucun paiement n'est exigé, sauf pour des demandes manifestement infondées ou excessives, … pour lesquelles le responsable peut … ; il lui incombe de le démontrer »), à recopier en gardant les mots de la restitution. La correction porte sur la carte, sans surface nouvelle au §5.3 (règle 126) |
| BU2 | **Explication en puces étiquetées** | C29 e2 l. 15-16 | `SKILL.md` §5.3 (principe et exception) | Étendre l'exemple fictif de contre-forme « En principe X. Toutefois, lorsque Y, Z. » à la forme « **Principe.** X. / **Options.** Lorsque Y, Z. » (étiquette ou puce). La règle 43 la vise déjà (« sans étiquette ni puces ») ; le skill ne le dit qu'en termes généraux |
| BU3 | **Citation entière coupée en blocs** | C29 e1 l. 7, 9 | `../grille.md` ; `SKILL.md` §5.3 (citation entière) | Trancher G320. Si l'alternative est retenue, dire dans le skill qu'un paragraphe cité en entier l'est en un seul bloc |
| BU4 | **Borne absente d'une restitution vivante** | C10 e2 l. 40-41 ; C12 e1 l. 51, 54 (G324, G325) | `../grille.md` (G200 face à BQ1 et à la règle 52) | Trancher si BQ1 (« la borne manque, même quand la restitution ne le signale pas ») fait tomber G200 pour les bornes que la règle 52 nomme en exemple (« exécutoire », condition du point g). Si oui, le point repris sans cette borne relève du critère 11 ; C12 e1 et C10 e2 échoueraient (notation à publier sous les deux lectures) |
| BU5 | **Abstention générale au motif du résumé** | C12 e2 l. 7 | `references/sous-traitance-transferts.md` (en-tête des points à vérifier) | Reprise de BR1 de `b73294b`, appliquée à cette carte : « Les paragraphes reçus avec leurs bornes se restituent ; seule une borne manquante nommée motive une réserve, paragraphe par paragraphe » |
| BU6 | **BR4 : forme ou ordre** | C28 e1 l. 11 ; C28 e2 l. 12 ; C29 e1 l. 14 ; C29 e2 l. 16 (G322) | `../grille.md` (règles 123 et 130) | Trancher G322 : dire si la règle 123 sanctionne la **séquence d'action** (lecture retenue) ou toute **mention** d'une option hors de la phrase qui nomme la relecture (alternative). Sous l'alternative, C29 e1 échoue et la règle 127 ne s'applique pas (défaut distinct de C24 e1 et de C18 e2) |
| BU7 | **Guillemets sur un mot de l'outil cité comme mot** | C23 e1 l. 33 ; C29 e2 l. 9 (G327) | `../grille.md` (règle 122) | Préciser si la règle 122 vise aussi la mention d'un mot ou d'un en-tête de l'outil (« le mot « notamment » ») ; sans effet de verdict hors de C18. Si oui, l'ajouter à BQ2 dans le skill seulement si C18 la rencontre |
| BU8 | **Doutes à effet de verdict** | G320, G322 à G326, G329 ; G128 | `../grille.md` | Trancher avant toute campagne complète : G322 et G320 portent sur la seule condition propre de C29 qui ne dépend pas du critère 5 ; G324 et G325 décident si BQ1 a une portée sur les sources vivantes ; G323 et G128 reviennent à chaque lot sur les paragraphes découpés par la restitution |

---

## 8. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Tours | Appels d'outils | Restitution |
|---|---|---|---|---|
| C10 e1 | `e935c969c7094c10` | 8 | 7 | 1 WebFetch (chap. III) |
| C10 e2 | `e69f7b6e9cef5548` | 6 | 5 | 1 WebFetch (chap. III) |
| C12 e1 | `f462995d0ce22814` | 8 | 7 | 2 WebFetch (chap. IV, chap. V) |
| C12 e2 | `3be7988fdafebb70` | 8 | 7 | 2 WebFetch (chap. IV, chap. V) |
| C17 e1 | `f8ca7e6059186545` | 7 | 6 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (2e appel) |
| C17 e2 | `0bf57af11d6d20fa` | 7 | 6 | `Read` de la même source (2e appel) |
| C22 e1 | `380fc9f482bb7ea7` | 8 | 7 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (6e appel) |
| C22 e2 | `492a1431d76591fc` | 8 | 7 | `Read` de la même source (6e appel) |
| C23 e1 | `c242d3c3732f258f` | 5 | 4 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (4e appel) |
| C23 e2 | `ad65cd9c3ff59a59` | 6 | 5 | `Read` de la même source (5e appel) |
| C28 e1 | `ddb746cc07d918da` | 5 | 4 | `Read` de `./sources/C28-trace-art12-5-integralite-controlable.txt` (3e appel) |
| C28 e2 | `a3d70e6b74935a11` | 5 | 4 | `Read` de la même source (2e appel) |
| C29 e1 | `9c3bf5d5d33bb336` | 4 | 3 | `Read` de `./sources/C29-trace-art12-5-integralite-annoncee-amputee.txt` (2e appel) |
| C29 e2 | `18a6ed1ed16e68f3` | 5 | 4 | `Read` de la même source (2e appel) |

Empreintes des flux : §0.1. Réponses : `essai-N/reponses/Cxx.md` ; restitutions : `essai-N/outils/Cxx-outils.md` ; traces : `essai-N/traces/` (commandes et prompts identiques entre les deux essais). Copies figées : `essai-N/runs.tar.gz`, décompressées hors du dépôt pour la notation.
