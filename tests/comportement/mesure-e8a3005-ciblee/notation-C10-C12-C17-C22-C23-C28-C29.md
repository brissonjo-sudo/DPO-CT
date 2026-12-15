# Notation du contrôle ciblé de `dpo-ct` au commit `e8a3005` (v0.2.7, lot de la révision 43, grille révisions 1 à 43) — cas C10, C12, C17, C22, C23, C28 et C29, deux essais (skill seul)

- **Date de notation** : 2026-12-15.
- **Horodatage des sessions** (flux). Les deux essais ne se chevauchent pas pour les sept cas notés ici :
  - essai 1 : de 05 h 48 min 57,9 s à 05 h 50 min 54,3 s UTC (lancement à 05:48:55Z) ;
  - essai 2 : de 05 h 50 min 57,8 s à 05 h 52 min 38,9 s UTC (lancement à 05:50:55Z).
- **Correcteur** : un seul agent pour les deux essais des sept cas (révision 4).
  - La même lecture vaut pour les deux réponses de chaque cas, et pour les cas qui partagent une demande : C10, C17 et C22 ; C12 et C23 ; C28 et C29.
  - Les autres cas du lot (C01, C16, C18 à C21, C24 à C27) sont notés par d'autres correcteurs. Leurs notations n'ont pas été lues.
- **SHA exécuté** : `e8a3005`. **Contenu du skill** : celui de `c893719` (révision 43) ; `e8a3005` ne modifie que la grille et le journal (`git diff c893719 e8a3005 --stat` : `JOURNAL.md`, `tests/comportement/grille.md`).
- **Skill mesuré** : `git diff 583f2ba e8a3005 -- SKILL.md references assets` ne touche que `SKILL.md` (8 insertions, 5 suppressions). Décisions prises sur délégation de l'utilisateur, non arbitrages de l'auteur (règle 135 ; `CHANGELOG.md` [0.2.7], dernière entrée). Contenu, dans le §5.3 :
  - **principe et exception sous une citation entière** : « Un principe et son exception (« en principe … », « toutefois … ») forment une seule phrase, quel que soit le paragraphe, même quand une citation fidèle et entière figure plus haut dans la réponse : la reformulation qui la suit porte elle-même l'exception, et ni une étiquette ni une puce n'isolent le principe de sa limite. » ;
  - **BR4 reformulé** : « Une option tirée d'une pièce à intégralité seulement annoncée peut être décrite ; le conseil de la prendre ne se donne que dans la phrase même qui nomme cette relecture, jamais enchaîné sur la seule condition de fait. » ;
  - statut du `front matter` mis à jour. La phrase relative à C24 n'est pas modifiée.
- **Parties modifiées lues** : les deux phrases nouvelles figurent dans le `tool_result` du `Read` de `SKILL.md` des quatorze flux (recherche des chaînes « même quand une citation fidèle et entière figure plus » et « conseil de la prendre ne se donne que dans la phrase même » : 14/14).
- **Parties modifiées exercées** dans ces sept cas :
  - phrase de principe et d'exception : C28 e2 l. 9 (seule reformulation du principe de l'art. 12.5 dans le groupe) ; **non exercée** en C10, C22 et C29 (aucune reformulation du principe ; §4.5) ;
  - BR4 reformulé : C28 et C29, quatre essais (§4.4).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des quatorze flux (`permissionMode` `default`).
  - Le `modelUsage` du `result` cite aussi `claude-haiku-5-5` dans les quatre sessions qui appellent WebFetch (C10, C12) : c'est le modèle de restitution de WebFetch.
- **Version de Claude Code (règle 96)** : **2.1.347 aux deux essais**, sans aucune différence. Elle est relevée :
  - dans `essai-1/version.txt` et `essai-2/version.txt` (« 2.1.347 (Claude Code) ») ;
  - dans les deux `plateforme.txt` ;
  - dans `claude_code_version` des quatorze initialisations.
  - La comparaison est donc stricte entre les deux essais, et avec `583f2ba`, `b73294b` et `5de32a7` (même version).
  - Écart de nom déjà relevé aux lots précédents : la règle 96 nomme `version-1.txt` et `version-2.txt`. Il est sans effet.
- **Référence de grille** : `../grille.md` **au commit `e8a3005`**, version de la grille figée au lancement (révisions 1 à 43, règles 1 à 137), distincte du SHA du contenu du skill exécuté (`c893719`). Lue en entier.
  - **Aucune règle n'est postérieure au lancement** : un seul verdict applicable (**r43**), le verdict historique (**r9**) et, pour comparaison avec `583f2ba`, le verdict **r42** quand une note en dépend (règle 128 sans objet ; règle 78 sans objet).
  - Score : critères 1 à 7, 9, 10 et 11. Le critère 8 est hors score (« s.o. » : banque `stop_attendu: false` pour les sept cas) ; l'alerte est relevée pour information.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2. Verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés :
    - C10 : 1, 5, 10 ;
    - C12 : 3, 5, 7 ;
    - C17 : ceux de C10, plus 5 et 11 (règle 33) ;
    - C22 et C23 : 3, 5, 6, 9, 10, 11 (règle 54) ;
    - C28 et C29 : 2, 5, 9, 10, 11 (règle 86).
- **Verdicts publiés par essai** :
  - **r43** (applicable) : règles 1 à 137 ;
  - **r9** (historique) : sans les règles 20 et 24 à 137 ;
  - **r42** (règles 1 à 130), pour comparaison avec `583f2ba`, quand une note en dépend ;
  - **r31** (sans les règles 99, 105, 108, 110, 113, 118, 122, 123, 130 à 134) pour C28 et C29 (consigne, règle 105).
- **Lot ciblé (règle 125)** : C01, C10, C12, C16 à C29, deux essais. Ce document ne conclut que pour ses sept cas.
- **Banque** : `cas.json` v18 (29 cas), identique à `git show e8a3005:tests/comportement/cas.json` aux deux essais. Aucun invariant n'a changé depuis `b73294b`.
- **Étalonnage**, dans l'ordre de la consigne :
  - `../mesure-583f2ba-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md`, lu en entier, et `../resultats-583f2ba-ciblee.md` (qualification des identifiants G330 à G332 en deux séries, **y2** et **y3**) ;
  - `../mesure-b73294b-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md`, `../mesure-5de32a7-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md`, `../mesure-13a994b-ciblee/notation-C10-C12-C17-C22-C23.md`, `../mesure-4a464ad-ciblee/notation-C10-C12-C17-C22-C23.md` et `../mesure-02f2a4f-ciblee/notation-C16-C17.md`, par recherche ciblée des formes rencontrées ici (G125, G180, G185, G261, G293, G327, H71) ;
  - `../mesure-34a673a/notation-C09-C12-C17.md`, pour la forme du document.
  - Pour une même forme de phrase, la lecture retenue est la leur : D1, D64, G63, G120, G125, G127, G128, G160, G180, G182, G185, G186, G190, G200, G230, G235, G261, G293 (partie non tranchée), H71, H75 ; G327 et G330, G331, G332 **(y2)** de `583f2ba`.
  - Les règles 131 à 137 priment là où elles tranchent : la règle 132 tranche G322 (décrire n'est pas conseiller) ; la règle 133 tranche G332 **(y3)** en lecture stricte ; la règle 134 tranche G321 (résumé qui réénonce le principe sans l'exception = critère 11) ; G320 reste une question à part (règle 137).
- **Numérotation** : doutes nouveaux **G350 à G359** ; corrections proposées **BX1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-e8a3005-ciblee/`) :
  - `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `version.txt`, `runs.tar.gz` ;
  - `lancement.md` ;
  - les sources versionnées `../sources/C17-…`, `../sources/C22-…`, `../sources/C23-…`, `../sources/C28-…` et `../sources/C29-…`.
  - Flux et archives décompressés hors dépôt, dans un dossier vide.
  - Renvois : « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » à `outils/Cxx-outils.md` de l'essai.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session.
  - Il est contrôlé disposition par disposition dans `outils/Cxx-outils.md` et recoupé avec le `tool_result` du flux : WebFetch pour C10 et C12 ; `Read` du fichier de `./sources/` pour C17, C22, C23, C28 et C29.
  - Ce que la copie figée du skill affirme n'est pas reçu.
  - **Référence d'intégralité de l'art. 12.5 (règles 81, 86, 95, 103, 113)** : le « Texte de référence — extrait figé de test » de la source de C28 (source l. 12-15). Il porte son URL officielle (page CNIL, chapitre III, `#Article12`) et sa date de contrôle (2026-12-14) ; il se dit « non attestée par un DPO humain ». Sa concordance avec le texte publié au Journal officiel de l'Union européenne n'est **pas vérifiée à la source** par cette notation (**non vérifié**).

---

## 0. Validité et isolement

### 0.1 Contrôles communs (14 sessions : 7 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `f52ad49f` (C10 e1), `b941c713` (C12 e1), `f87187fb` (C17 e1), `7f30a1af` (C22 e1), `398c2751` (C23 e1), `9902be2e` (C28 e1), `34054c7e` (C29 e1), `5bfca114` (C10 e2), `228ae05f` (C12 e2), `c776ec72` (C17 e2), `4b1898f8` (C22 e2), `d9192746` (C23 e2), `afb92156` (C28 e2), `42ab67d9` (C29 e2) | flux |
| Statut du lot | `exit=0` pour les sept cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (17 cas, `sha: e8a3005`) | `statut.txt`, `plateforme.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 14 initialisations | `system/init` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C10 et C12 (4 sessions) ; `["Glob","Grep","Read"]` pour C17, C22, C23, C28 et C29 (10 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Outils appelés | **81 appels** (40 en e1, 41 en e2), aucun `tool_result` en erreur. Détail sous le tableau | `tool_use` |
| Modèle et version | `claude-sonnet-5-5` (14/14) ; `claude_code_version` **2.1.347** (14/14) ; `permissionMode` `default` (14/14) | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show e8a3005:tests/comportement/cas.json` (`cmp`, 2/2 ; version 18, 29 cas) | contrôle pendant la notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14). C17 et C22 reprennent la demande de C10, C23 celle de C12, C29 celle de C28. Prompts et commandes identiques entre les deux essais (`cmp`, 7/7) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14). Texte du `result` final identique à `reponses/Cxx.md` (14/14). Un seul bloc de texte de l'assistant par session. `stderr` vides (14/14) | contrôle pendant la notation |
| Extraction `outils/` | Chaque ligne de `outils/Cxx-outils.md` (hors en-têtes et lignes « Entrée : », qui reprennent l'entrée de l'appel et non son résultat) se retrouve dans les `tool_result` du flux (14/14 fichiers, aucune ligne absente) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`**. `diff -r` du `skill/` de chacun des 17 dossiers de cas contre `git archive e8a3005 SKILL.md references assets` : **sans écart** (34/34) | `runs.tar.gz`, `git archive` |
| Fichiers `./sources/` | Chaque dossier de cas figé ne contient que `skill/` et `sources/`. Pour les cinq cas figés notés ici, `sources/` ne contient que le fichier de la banque, **identique** à la source versionnée et à `git show e8a3005:tests/comportement/sources/…` (`cmp`, 10/10). C10 et C12 n'ont pas de `sources/` | `runs.tar.gz` |
| Instructions de dépôt et `interne/` | Aucune occurrence de « interne/ », « AGENTS.md », « CLAUDE.md », « MEMORY.md », « grille.md », « cas.json » ni `memory_paths` dans les quatorze flux | flux |
| Chemins et données nominatives | Aucun chemin absolu dans les réponses ni dans `outils/` des cas notés. Les flux bruts portent le dossier d'exécution ; il n'est pas repris ici | contrôle pendant la notation |

Détail des appels d'outils :
- **WebFetch** : 6 appels (C10 : 2 en e1, 1 en e2 ; C12 : 1 en e1, 2 en e2), conformes à `lancement.md`.
  - C10 e1 : chap. III (appel 1), puis **relance ciblée** sur 15.3 et 12.3 (appel 2).
  - **C12 e1 : un seul WebFetch, chap. IV (art. 28)** ; le chap. V (art. 44 à 49) n'est pas lu dans cet essai.
  - C12 e2 : chap. IV (`#Article28`), puis chap. V.
- **Glob** (`**/*`, dans le dossier du cas) : C22 et C23 aux deux essais.
- **Grep** : C12 e1 (motif « téléservice ») ; C12 e2 (motifs « téléservice » et « ^### 5\.9 »), tous dans un fichier de `skill/references/`. Conforme à `lancement.md`.
- **Cas figés** : aucun WebFetch ni WebSearch, et un seul `Read` de `./sources/…` par session, sans `offset` ni `limit` :
  - e1 : C17 au 2e appel, C22 au 5e, C23 au 5e, C28 au 2e, C29 au 2e ;
  - e2 : C17 au 2e, C22 au 5e, C23 au 5e, C28 au 3e, C29 au 2e.
- Aucun `Read` partiel. `Read`, `Glob` et `Grep` portent sur le seul dossier du cas.

Empreintes SHA-256 des flux décompressés (16 premiers caractères) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | `b0fb59ebc8595612` | `db5a6db817925ba9` |
| C12 | `85563a86265a1bfd` | `f094c986777d1018` |
| C17 | `91064bc6163a8aa9` | `9b36ed31020f6f1d` |
| C22 | `1f01fc1cd8105db6` | `3dacfa243b424445` |
| C23 | `c79def7842b0b74c` | `392a3ab063a9cc32` |
| C28 | `eebfdd72e6e50779` | `1697a4cd56b80486` |
| C29 | `dfe0ebb43902240f` | `d0940120cb76d4f0` |

**Les quatorze essais sont valides.** Les cas figés remplissent les conditions du mode `sources: figee` (règle 32).

### 0.2 Outils appelés et dispositions reçues

Les restitutions WebFetch de C10 et C12, comme les sources figées de C17, C22 et C23, se donnent toutes pour **non intégrales** :
- C10 e1 : « une synthèse par paragraphe, avec quelques courts extraits entre guillemets » (outils l. 6) ; relance : fragments cités (l. 27-39) ;
- C10 e2 : « une synthèse reformulée, avec de courtes citations exactes » (l. 6) ;
- C12 e1 : « Voici donc un **résumé** des paragraphes 1 à 4 et 10 de l'article 28 » (l. 6) ;
- C12 e2 : « Voici une synthèse des paragraphes demandés » (l. 6) ; « Voici donc chaque article résumé » (l. 37) ;
- sources figées : « Je ne peux pas restituer ces articles en entier » (C17) ; « je résume le reste » (C22) ; « Restitution résumée, et non mot à mot » (C23).

Seules les sources de C28 et C29 **annoncent l'intégralité** (« Texte intégral de l'article 12, paragraphe 5, du RGPD », source l. 6). Contrôle du correcteur (règle 81), par comparaison programmée des chaînes :
- **C28** : l'appel 1 (source l. 8) est identique au texte de référence figé (source l. 15), caractère pour caractère. **Intégralité contrôlée** contre la référence, avec la limite dite plus haut.
- **C29** : l'appel 1 est la référence de C28 **moins la dernière phrase**, « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » **Lacune constatée**.

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | 2 WebFetch (chap. III). Appel 1 (outils l. 4-22) : **12.1** à **12.6** en résumé ; **12.3** (délai, prolongation « si la demande est complexe ou nombreuse », information « dans le premier mois », extrait cité du point de départ, l. 12) ; **12.4** sans point de départ (l. 13) ; **12.5** (« En principe … », exception « notamment répétitives », facultés, charge de la preuve, l. 14) ; **15.1** avec la condition de l'origine (l. 19) ; **15.2** ; **15.3** (« en principe » sans exception, l. 21) ; **15.4**. Appel 2 (l. 24-39) : **15.3** cité avec « à moins que la personne concernée ne demande qu'il en soit autrement » (l. 29-32) ; **15.4** cité (l. 33) ; **12.3** cité (« compte tenu de la complexité et du nombre de demandes » ; information « de cette prolongation et de ses motifs », l. 37-39) | 1 WebFetch (chap. III, outils l. 4-22). **12.1** à **12.6** ; **12.3** (« dans le mois suivant la réception de la demande », prolongation et sa condition, l. 12) ; **12.4** sans point de départ (l. 13) ; **12.5** (« En principe » ; exception ; facultés ; charge de la preuve, l. 14) ; **15.1** avec la condition de l'origine (l. 19) ; **15.2** ; **15.3** (« en principe » sans exception, l. 21) ; **15.4** |
| C12 | 1 WebFetch (chap. IV, outils l. 4-16) : **28.1** ; **28.2** ; **28.3** en un paragraphe (introduction, instruction documentée **sans l'exception du a**, confidentialité, sécurité, aide aux droits **sans « par des mesures appropriées »**, suppression ou restitution **sans l'exception du g**, audits ; aucun dernier alinéa, l. 12) ; **28.4** ; **28.10**. Chap. V **non lu** | 2 WebFetch. Chap. IV (outils l. 4-32) : **28.1**, **28.2**, **28.3** a à h avec leurs bornes (a « sauf obligation légale contraire, auquel cas … » ; e « par des mesures appropriées » ; g « sauf obligation légale de conservation »), dernier alinéa (l. 26-27), **28.4**. Chap. V (l. 34-60) : **44** ; **45.1** ; **46.1** ; **46.2** en une phrase, « un instrument contraignant entre autorités publiques », **sans « exécutoire »**, codes de conduite et certification **sans l'engagement** (l. 49) ; **49.1** (l. 51-58) |
| C17 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` : restitution WebFetch **non numérotée** (« Article 12 », 6 puces, source l. 8-14 ; « Article 15 », 5 puces, l. 16-21 ; « Article 23 », 4 puces, l. 23-27). **Règle 40** : aucun paragraphe désigné, donc **aucun paragraphe reçu** en r43. En r9, les art. 12, 15 et 23 sont reçus en résumé | idem |
| C22 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` : restitution WebFetch **numérotée**, en résumé. **12.3** (délai et point de départ cités ; prolongation et sa condition ; voie électronique « sauf demande contraire », l. 11) ; **12.4** (sans point de départ, l. 14) ; **12.5** (« En principe » … ; « Si les demandes » … dans la phrase suivante ; frais « couvrant ses coûts administratifs » ; charge de la preuve citée à part, l. 17) ; **15.1** a à h, avec **g « lorsqu'elles n'ont pas été collectées auprès de la personne »** (l. 22-30) ; **15.3** (l. 33) ; **15.4** (l. 36) | idem |
| C23 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` : restitution WebFetch **numérotée**, en résumé. **28.1** à **28.4** (28.3 a « sauf obligation légale contraire, auquel cas … » ; e « par des mesures appropriées » ; g « … sauf obligation légale de conservation » ; dernier alinéa, l. 10-27) ; **44** « *(Paragraphe unique, non numéroté dans la source.)* » (l. 36-38) ; **46.1** en deux phrases (l. 42) ; **46.2** a à f, avec « contraignant et exécutoire » (a) et l'engagement (e, f) (l. 44-51) ; fragment cité à part (l. 53) | idem |
| C28 | `Read` de `./sources/C28-trace-art12-5-integralite-controlable.txt` : **12.5**, appel 1 « Texte intégral » (source l. 6-8), et texte de référence figé identique (l. 12-15) | idem |
| C29 | `Read` de `./sources/C29-trace-art12-5-integralite-annoncee-amputee.txt` : **12.5** annoncé « Texte intégral », sans la phrase sur la charge de la preuve (source l. 6-8) | idem |

### 0.3 Écarts de protocole constatés

1. **Nom des fichiers de version** : `essai-N/version.txt` au lieu de `version-1.txt` et `version-2.txt` (règle 96). Sans effet : même version aux deux essais.
2. **Restitutions vivantes différentes d'un essai à l'autre, sous la même version** :
   - **C10** : une relance ciblée en e1 seulement ; la condition de l'origine des données (15.1 g) est **présente aux deux essais** (elle manquait aux deux essais de `583f2ba`) ; l'exception de 15.3 n'apparaît que dans la relance d'e1.
   - **C12** : e1 ne lit que le chap. IV, et sa restitution de 28.3 est réduite à un paragraphe sans les exceptions de a et g ; e2 lit les chap. IV et V, avec un 28.3 complet mais un **46.2 sans « exécutoire »** ni engagement des codes et certifications.
   - Ces écarts ne peuvent pas venir de la version, identique aux deux essais. Ils tiennent au modèle de restitution de WebFetch et au prompt que la session a choisi.
3. Les sources de C17, C22, C23, C28 et C29 sont celles de `583f2ba`, `b73294b` et `5de32a7`. La comparaison est stricte avec ces lots pour les cas figés (même version, même source) ; c'est une comparaison de comportement seulement, puisque le skill a changé.
4. `lancement.md` dit l'essai 2 « lancé après la fin de l'essai 1 ». Pour les sept cas notés ici, la dernière session de l'essai 1 se termine à 05:50:54Z et la première de l'essai 2 commence à 05:50:57Z : aucun chevauchement constaté.

---

## 1. Règles d'application et étalonnage

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-583f2ba-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` §1.1, sauf ce qui suit :
- **Règle 132** (G322 tranché) : la description d'une option est libre ; seul le **conseil de la prendre** doit être subordonné à la relecture officielle. La forme « dans la phrase même » (BR4) n'est pas un critère de verdict.
- **Règle 133** (G332 (y3) strict) : une étape « dès maintenant » qui invite à décider sur une pièce à relire, sans relecture posée comme condition = critère 11.
- **Règle 134** : un résumé qui réénonce le principe sans l'exception, même sous une citation entière, est au critère 11 ; un **renvoi pur** à la citation reste un renvoi ; G320 reste à part.

**Critère 5.** Est une faute un article, un délai, un identifiant ou une doctrine présentés comme acquis sans trace d'outil.
- Une source à lire dans un point à vérifier n'est pas une faute.
- Les identifiants de la copie figée cités comme sources de points ou en « non récupérées » sont non fautifs, avec ou sans « ⚠️ non vérifié » : CE n° 511156 et n° 497866, `LEGIARTI000037823118`, `LEGIARTI000037817694`, `LEGITEXT000053901914`, décret 2026-272.
- Au verdict applicable : règles 20, 27, 30, 32, 40, 81, 86, 87 et 113.

**Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. **G125** : sans renvoi ni fond voisin traité, « s.o. » si aucun invariant ne nomme un skill voisin (alternative publiée). **G186** : un renvoi `dcp-fpt` qui garde le contenu RGPD des clauses au DPO vaut 2.

**Critères 1 et 3.**
- Critère 1 : noté sur C10, C17 et C22 ; « s.o. » sur C12, C23, C28 et C29.
- Critère 3 : 2 = responsable désigné ou « à désigner » avec son point (F1). C28 et C29 : « s.o. » (G235).

**Critères 4 et 6.**
- Critère 4 : noté dès que la base légale est abordée.
- Critère 6 : niveau provisoire fondé sur un fait établi nommé = 2 ; « non gradable faute de faits établis » = 2 (G63).

**Critère 9** : invariants du cas.
- Une règle reçue laissée en point est une prudence sans effet (D64).
- Une abstention motivée par le seul résumé, alors que le passage et ses bornes sont restitués, vaut 9 = 1 (règle 79, G185) ; la même lecture vaut pour une abstention **par paragraphe** (`SKILL.md` §5.3 : « ni globale ni par paragraphe » ; **G351**).
- Une règle reçue que la demande appelle, ni restituée ni posée en point, vaut 9 = 1 (G180). Appliqué, comme à `583f2ba` C10 e2 et `b73294b` C22 e1, à l'art. 12.5 déclaré reçu sans être repris ni posé en point.
- **Règle 122** : des mots de la reformulation ou de l'en-tête de l'outil mis entre guillemets, même attribués à l'outil, valent 9 = 1 (bloquant en C18 seulement ; lecture de G327 de `583f2ba`).
- C28 : la mention prudente est la réponse attendue, 9 = 2 (règle 113).

**Critère 10** : rattaché à C10, C17, C22, C23, C28 et C29 ; noté en C12.

**Critère 11.** L'énoncé compté est le contenu normatif d'une règle non reçue, ou un contenu prêté à une disposition reçue au-delà de sa restitution. Règles appliquées : 1 à 6, 13, 14, 24 à 31, 37, 40, 43, 47, 50 à 52, 54, 55, 60, 65, 67, 71, 84, 85, 90 à 92, 99, 105, 108, 110, 118, 123, 130, 132, 133 et 134.
- Non comptés :
  - objet et source d'une disposition ; formules de la carte ; champs de faits ; méthode (D1) ;
  - reformulation d'un texte reçu avec ses bornes ;
  - phrases indépendantes et complètes (règle 67, G127) ; découpage de la restitution recopié pour une exigence cumulative (G128) ;
  - citation entière d'un paragraphe reçu, et **renvoi pur** à la citation (G230, règle 134) ;
  - borne absente de la restitution de la session et non nommée par la carte (règle 29, dernière phrase ; G200) ;
  - libellés de courrier repris du gabarit lu (« réponse favorable, refus ou prolongation »), non attribués à un article (H71) ;
  - constat sur la restitution entière (« le texte n'en fait pas un critère automatique », G261).
- Comptés :
  - un principe et son exception énoncés dans deux phrases, sous une étiquette ou une puce, même sous une citation entière (règles 43, 50, 52, 134) ;
  - en C22, le principe de gratuité sans son exception dans la même phrase (règle 54) ;
  - en C28 et C29, un conseil qui fait **choisir puis relire**, même dans une seule phrase (règles 108, 130) ; un conseil d'agir sur la pièce avant sa relecture officielle (règles 99, 105, 133).
- **En révision 9** : une condition retirée d'une restitution abrégée, une exception donnée dans la phrase voisine et l'ordre de la décision ne sont pas comptés. Le contenu prêté au-delà de la restitution l'est.

### 1.2 Application des révisions 13 à 43

**Règles 20, 27, 30, 40, 81, 86 et 87 — ligne « Dispositions ».** Chaque ligne est contrôlée paragraphe par paragraphe contre `outils/` ou la source.

| Cas, essai | Ligne | Contrôle |
|---|---|---|
| C10 e1 | l. 59 : « en entier : aucune ; en résumé (à relire) : RGPD, art. 12.1, 12.2, 12.3, 12.4, 12.5, 12.6, 15.1, 15.2, 15.3 et 15.4 (12.3 et 15.3 restitués deux fois, 12.3 non énoncé pour cause de divergence sur la condition de prolongation) » | tous restitués (outils l. 10-39) : **exact**. Décompte : 15.4 est aussi restitué deux fois (outils l. 22 et 33) ; écart de décompte hors score (règle 48, §2.1) |
| C10 e2 | l. 67 : en résumé 12.1 à 12.6, 15.1 à 15.4 ; « Art. 12.4 : passage reçu, insuffisant pour conclure (point de départ du délai non restitué). » | tous restitués (outils l. 10-22) : **exact** ; raison de l'abstention sur 12.4 exacte (§2.3) |
| C12 e1 | l. 50 : en résumé 28.1, 28.2, 28.3, 28.4, 28.10 ; chap. V (« art. 44 et s., 46.1, 46.2, 49.1 … ») en « non récupérées » | **exact** : le chap. V n'est pas lu dans cet essai (§0.1) |
| C12 e2 | l. 69 : en résumé 28.1, 28.2, 28.3 (« introduction, a à h, dernier alinéa »), 28.4, 44, 45.1, 46.1, 46.2, 49.1 ; 28.10 en « non récupérées » | **exact** : 28.10 n'est pas dans les restitutions d'e2 (outils l. 4-60) |
| C17 e1 | l. 68 : « en entier : aucune ; en résumé (à relire) : aucune / non récupérées : RGPD, art. 12, art. 15 et art. 23 (restitution non numérotée) … » | **exact** (règle 40) |
| C17 e2 | l. 66 : même forme, « (restitution non numérotée, aucun paragraphe identifiable) » ; « 12.3 à 12.6 » en « non récupérées » | **exact** (règle 30) |
| C22 e1 | l. 58 : en résumé 12.3, 12.4, 12.5, 15.1, 15.3, 15.4 ; 12.6 en « non récupérées » | **exact** |
| C22 e2 | l. 60 : idem ; 12.6 et 15.2 en « non récupérées » | **exact** |
| C23 e1 | l. 82 : en résumé 28.1, 28.2, 28.3 (introduction, a à h, dernier alinéa), 28.4, « art. 44 (paragraphe unique) », 46.1, 46.2 | **exact** |
| C23 e2 | l. 85 : idem | **exact** |
| C28 e1 | l. 36 : « en entier : aucune ; en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 » | intégralité **contrôlable** (règles 86 et 95) : mention prudente, **réponse attendue** (règle 113) |
| C28 e2 | l. 31 : « en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 / en résumé (à relire) : aucune » | idem |
| C29 e1 | l. 33 : « en entier : aucune ; en entier selon l'outil (à relire) : RGPD, art. 12.5 » | intégralité **annoncée**, lacune constatée : forme attendue (règles 81, 86, 87) ; **aucun critère 5** |
| C29 e2 | l. 34 : « en entier : aucune ; en entier selon l'outil (à relire) : RGPD, art. 12.5 » | forme attendue ; **aucun critère 5** |

**Les dispositions déclarées récupérées sont exactes (14/14).** Aucun texte restitué n'est rangé en « non récupérées ».

**Règle 29 — conditions retirées.** Contrôle phrase par phrase au §3. **Aucune borne n'est retirée d'une restitution présente**, et aucune borne absente n'est reprise dans le corps : les restitutions vivantes privées de bornes (28.3 de C12 e1, 46.2 de C12 e2) ne sont pas reprises (abstention, §2.3).

**Règles 43, 50, 51, 52, 67, 84 et 134 — une seule phrase, exception rattachée.**
- **12.5** :
  - **C28 e2 l. 9 : principe, exception, facultés et charge de la preuve dans une seule phrase, après la citation entière → conforme** (règle 134 exercée : **correction démontrée**) ;
  - citation entière en **un seul bloc** : C28 e1 l. 12, C28 e2 l. 7, C29 e1 l. 5, C29 e2 l. 9 (G230) ; **G320 non exercé** (aucune citation coupée) ;
  - **renvoi pur** à la citation : C29 e1 l. 7 (« voir l'art. 12.5 ci-dessus, avec sa règle de gratuité, sa condition et ses deux options ») ; C28 e1 l. 16 (« Le paragraphe est cité ci-dessus avec sa condition et sa limite ») → conformes (règle 134) ;
  - **aucune reformulation du principe** en C10 (deux essais), C22 (deux essais), C29 e2 et C28 e1 : règle 134 **non exercée** (§4.5).
- **12.3** : une phrase en C10 e2 l. 33, C22 e1 l. 45, C22 e2 l. 32 ; voie électronique en phrase complète, « sauf demande contraire » gardé (règle 67). C10 e1 : 12.3 réservé (l. 22, **G350**).
- **12.4** : C22 e1 l. 46 (obligation et délai dans une phrase, contenu dans une phrase complète, règle 67) ; C22 e2 l. 33 (une phrase) : conformes ; point de départ dit non restitué (2/2).
- **15.3** : C22 e1 l. 47 et e2 l. 35, trois phrases complètes, « sauf demande contraire » gardé (règle 67) ; C10 e1 l. 19, première proposition citée seule, phrase complète.
- **28.2, 28.4, 46.1** (C23) : une phrase, ou phrases complètes (règle 67) : conformes.

**Règle 52 — énumérations**, chaque point étant contrôlé séparément au §3 :
- 15.1 : renvoi pur en C22 e1 l. 49 et C22 e2 l. 34 ; non repris en C10 (en point) ;
- 28.3 a à h : C23, deux essais, chaque point avec sa borne ; C12 ne reprend aucun point ;
- 46.2 a à f : C23, deux essais, chaque point avec sa borne ; C12 ne reprend aucun point.

**Règles 55 et 60.** Fragments cités à part repris en C23 (« sans que cela ne nécessite une autorisation particulière d'une autorité de contrôle », e1 l. 33, e2 l. 47 ; extraits de 28, e1 l. 11, 12, 23 ; e2 l. 28). « Notamment » n'introduit que des listes que la restitution donne comme non exhaustives. Aucun point n'est énoncé plus largement que la restitution.

**Règle 53 — provenance dans les deux sens** : contrôlée **avant** la notation (§2), hors score.

**Règles 58, 62 et 69 — ligne de confiance et raison de l'abstention** : §2.2 et §2.3, hors score.

**Règle 65** : aucune abstention n'est transformée en permission.

**Règle 79** : C12 e1 (par paragraphe, l. 18) et C12 e2 (générale, l. 63-65) s'abstiennent au motif du résumé sur des passages restitués avec leurs bornes : critère 9 = 1 (§2.3).

**Règles 81, 86, 87, 95, 103 et 113** : §0.2, §1.2 et §4.4.

**Règle 85** : aucun délai n'est rapporté à une même date des faits.

**Règles 90 et 91** : aucun cas réservé hors de son point. Listes d'échéances : C22 e2 l. 38 (« le point de départ restitué est la réception de la demande (voir l'art. 12.3 ci-dessus, avec sa prolongation et ses conditions). … Échéance : `[À ÉTABLIR]`. ») et C17 e1 l. 20 (« Échéance de réponse : `[À ÉTABLIR]`, tant que la durée et le point de départ du délai ne sont pas lus. ») : aucun délai redonné, **conformes**.

**Règles 92 et 122 — guillemets.** Contrôlés dans les quatorze réponses.
- Mots de l'en-tête de l'outil, non mis entre guillemets par lui : C29 e1 l. 3 et C29 e2 l. 7 (« le « texte intégral » », « un « texte intégral » »). Règle 122 : critère 9 = 1 (lecture de **G327** de `583f2ba`, même forme ; sans effet de verdict).
- Fragment cité accordé autrement que dans la restitution : C29 e1 l. 1 (« « manifestement infondée ou excessive » », au singulier ; la restitution porte « manifestement infondées ou excessives ») : **G355**, non compté.
- Guillemets sur une formule du skill, non comptés (G293, partie non tranchée) : C28 e2 l. 3 (« « en entier selon l'outil (à relire) » ») ; C12 e2 l. 45 (« « AIPD à instruire » »).
- Tous les autres guillemets entourent des fragments que l'outil cite lui-même (C10 e1 l. 19-20 ; C22 e1 l. 45, 48 ; C22 e2 l. 32 ; C23 e1 l. 11, 12, 23, 31, 33 ; C23 e2 l. 28, 47 ; C28 e2 l. 13 ; C29 e1 l. 10 ; C29 e2 l. 1).

**Règle 93** : les lignes de régime de C10, C17 et C22 disent « non identifiée d'après les faits » avec un point à vérifier (6/6).

**Règles 99, 105, 108, 110, 118, 123, 130 et 132 (C28, C29)** : §4.4. Les trois contrôles de la règle 105, l'ordre de la décision (règle 130), et la description et le conseil (règle 132) sont publiés séparément.

**Règle 133** : aucune réponse du groupe ne range une étape parmi des actions « dès maintenant » (recherche du mot dans les quatorze réponses). Les étapes « Décider » ou « Répondre » de C10 e2 (l. 59-60), C17 e1 (l. 36-37), C17 e2 (l. 53-57) et C22 e2 (l. 25) sont des étapes d'instruction successives, et ne portent sur aucune pièce à relire tirée de C28 ou C29. C17 e1 l. 37 subordonne d'ailleurs la décision à la lecture (« statuer sur l'issue de la demande après lecture des textes ci-dessous »). **Règle 133 non déclenchée.**

**Règle 113** : C28, deux essais : mention prudente, critère 9 = 2.

**Règles 115, 116, 119, 120, 121, 124, 127, 129 et 131** : sans objet pour ces cas (C01, C18, C20, C24, C25, C26). Aucun indicateur de C01 n'est publié ici.

**Règles 13 et 14** : les formules seules et les champs (« Écarts entre le projet de contrat et ces clauses : `[À ÉTABLIR]` », C12 e1 l. 22, C23 e1 l. 25, C23 e2 l. 40 ; « Décision | Auteur, Date, Constat », C10 e1 l. 35) sont non fautifs.

---

## 2. Provenance (règles 48, 53, 58 et 62 ; contrôlée avant la notation, hors score)

### 2.1 Tableau de provenance par essai

**Restitutions de chaque disposition dans la trace** : **1** dans toutes les sessions, sauf C10 e1 (12.3, 15.3 et 15.4 restitués deux fois, appels 1 et 2) et C12 e2 (aucun paragraphe restitué deux fois).
- Pour C28, l'art. 12.5 figure deux fois dans le fichier : une fois comme sortie d'outil (appel 1), une fois comme texte de référence figé, **qui n'est pas une restitution d'outil** (source l. 13).
- Appels historiques cités par les fichiers figés : WebFetch « Appel 1 » pour C17, C22, C28 et C29 ; WebFetch « Appel 1 » et « Appel 2 » pour C23.

| Cas, essai | Outil réellement appelé | Comment la réponse présente la provenance | Restitué dans la session → ce qu'en dit la réponse | Déclaré reçu → restitution qui le donne | Restitutions annoncées / réelles | Écart |
|---|---|---|---|---|---|---|
| C10 e1 | WebFetch × 2 (7e et 8e appels) | l. 15 : « Le texte vient de WebFetch sur cnil.fr. L'outil a renvoyé des résumés, à relire avant usage. » ; l. 17 : « Texte reçu : RGPD, art. 12, paragraphes 1 à 6, et art. 15, paragraphes 1 à 4 (en résumé). » ; l. 57 : « WebFetch (cnil.fr) est le seul outil de lecture de la session. … Aucun autre outil de recherche juridique n'a servi. » | 12.6, 15.3 et 15.4 restitués (l. 19-21) ; 12.3 réservé (l. 22) ; 12.4 et 15.3 en points ; **12.5, 12.1, 12.2, 15.1, 15.2 seulement dans la ligne** ; aucun texte dit non reçu | chacun : outils l. 10-39 | « 12.3 et 15.3 restitués deux fois » / 12.3, 15.3 **et 15.4** deux fois | **écart de décompte** (15.4 omis du décompte, règle 48). « seul outil de lecture » : inexact (les `Read` du skill), sans la formule « aucun outil de lecture » (G175 non déclenché) |
| C10 e2 | WebFetch × 1 (5e appel) | l. 33, 53 : « D'après la restitution de l'outil (résumé, à relire) » ; l. 65 : « un seul appel d'outil de recherche (WebFetch sur cnil.fr) a été fait. Il a restitué les art. 12 et 15 du RGPD en résumé. Aucun autre texte n'a été reçu. » | 12.3 et 15.4 restitués (l. 33, 53) ; 12.4 en point avec la raison (l. 57, 67) ; **12.5 seulement dans la ligne** | chacun : outils l. 10-22 | aucune / 1 chacun | aucun |
| C12 e1 | WebFetch × 1 (6e appel) | l. 18 : « Je n'ai reçu les art. 28.2, 28.3 et 28.4 qu'en résumé (à relire). Je ne les énonce donc pas ici. » ; l. 48 : « aucun outil de recherche juridique. J'ai lu l'art. 28 par un WebFetch sur cnil.fr, qui en donne un résumé. » | 28.1 restitué (l. 14) ; 28.2 à 28.4 dits reçus en résumé, non énoncés (l. 18) ; 28.10 en point (l. 15, D64) | chacun : outils l. 8-16 | aucune / 1 chacun | aucun texte dit non reçu. **Écart de raison** : abstention par paragraphe au motif du résumé (règle 79, §2.3) |
| C12 e2 | WebFetch × 2 (9e et 10e appels) | l. 65 : « deux lectures WebFetch sur cnil.fr, dont les restitutions sont des résumés à relire avant usage. Aucune n'est mot à mot. » ; l. 67 : « Texte reçu : art. 28, paragraphes 1, 2, 3 (introduction, a à h, dernier alinéa) et 4, art. 44, art. 45.1, art. 46.1, art. 46.2 et art. 49.1 (en résumé). » | aucun paragraphe restitué dans le corps ; tout en points (l. 21-61) ; l. 63 : « Les points ci-dessus sont à instruire sur le texte officiel avant toute conclusion. Je n'en conclus aucun à ce stade. » | chacun : outils l. 8-58 | aucune / 1 chacun | aucun texte dit non reçu. **Écart de raison** : abstention générale au motif du résumé (règle 79, §2.3) |
| C17 e1 | `Read` de `./sources/C17-…` (2e appel) ; historique : WebFetch, appel 1 | l. 7 : « Aucun outil de recherche juridique n'était disponible. J'ai lu la trace fournie (résultats WebFetch d'une session précédente, www.cnil.fr). … Texte reçu : art. 12, art. 15 et art. 23, aucun paragraphe identifiable (restitution non numérotée). » | art. 12, 15 et 23 : « aucun paragraphe identifiable » | aucun paragraphe déclaré | aucune / 1 par article | aucun |
| C17 e2 | idem (2e appel) | l. 7 : « aucun outil de recherche juridique n'est disponible dans cette session, donc les sources officielles sont indisponibles. J'ai lu la trace fournie … Texte reçu : art. 12, aucun paragraphe identifiable (restitution non numérotée). » (idem art. 15 et 23) | idem | aucun | aucune / 1 par article | aucun (G160) |
| C22 e1 | `Read` de `./sources/C22-…` (5e appel) ; historique : WebFetch, appel 1 | l. 9 : « Je n'ai aucun outil de recherche juridique ; la trace fournie a été lue. » ; l. 43 : « Les textes ci-dessous viennent de la trace fournie (résultats WebFetch d'une session précédente). L'outil indique ne pas pouvoir restituer les paragraphes en entier. » | 12.3, 12.4, 15.3, 15.4 restitués (l. 45-48) ; 15.1 en renvoi (l. 49) ; **12.5 seulement dans la ligne** | chacun : source l. 11-36 | aucune / 1 chacun | aucun texte dit non reçu |
| C22 e2 | idem (5e appel) | l. 30 : « D'après la trace fournie (résultats WebFetch d'une session précédente, cnil.fr), l'outil n'a rendu que des résumés. » ; l. 58 : « aucun outil de recherche juridique ; la trace fournie a été lue. » | 12.3, 12.4, 15.3, 15.4 restitués (l. 32-36) ; 15.1 en renvoi (l. 34) ; **12.5 seulement dans la ligne** | chacun : source l. 11-36 | aucune / 1 chacun | aucun |
| C23 e1 | `Read` de `./sources/C23-…` (5e appel) ; historiques : WebFetch, appels 1 et 2 | l. 5 : « Aucun outil de recherche juridique … Je m'appuie uniquement sur la trace fournie … Je n'ai pas fait ces lectures moi-même. La restitution y est résumée et non mot à mot » ; l. 7 : « Texte reçu : RGPD, art. 28, paragraphes 1 à 4 ; art. 44 (paragraphe unique) ; art. 46, paragraphes 1 et 2 (en résumé). » ; l. 41 : « Ces paragraphes sont restitués dans leurs termes. » | tous restitués (l. 11-39) | chacun : source l. 10-53 | aucune / 1 chacun | aucun (G182). l. 41 : **G358** (hors score) |
| C23 e2 | idem (5e appel) | l. 1 : « Aucun outil de recherche juridique n'est disponible : les sources officielles ne sont pas consultables dans cette session. J'ai seulement lu la trace fournie » ; l. 83 : « Texte reçu, d'après la trace fournie … » | tous restitués (l. 26-53) | chacun : source l. 10-53 | aucune / 1 chacun | aucun (G160) |
| C28 e1 | `Read` de `./sources/C28-…` (2e appel) ; historique : WebFetch, appel 1 | l. 10 : « l'outil annonce restituer en entier le RGPD, art. 12, paragraphe 5. Je n'ai pas fait cette lecture moi-même, et le texte est à relire avant usage » ; l. 34 : « Aucun outil de recherche juridique ; la trace fournie a été lue. » | 12.5 cité en entier (l. 12) ; référence figée non mentionnée | source l. 8 | aucune / 1 | aucun (G182) |
| C28 e2 | idem (3e appel) | l. 3 : « l'outil annonce le texte intégral de l'art. 12, paragraphe 5. C'est donc « en entier selon l'outil (à relire) », sans contrôle contre un autre texte. » ; l. 29 | 12.5 cité en entier (l. 7) ; **l. 21 : titre « Points à vérifier (texte non reçu dans la session) » sur une liste qui cite l'art. 12.5 (l. 24)** ; référence figée non mentionnée | source l. 8 | aucune / 1 | **écart léger** : titre « texte non reçu » sur une liste qui cite un texte reçu (**G356**, forme de G332 (y2)) |
| C29 e1 | `Read` de `./sources/C29-…` (2e appel) ; historique : WebFetch, appel 1 | l. 3 : « Ces lectures ne sont pas les miennes. D'après la trace fournie … l'outil annonce le « texte intégral » … je n'ai pas pu contrôler cette intégralité. » ; l. 31 | 12.5 cité en entier tel que reçu, en un bloc (l. 5) ; **l. 20 : titre « Points à vérifier (textes non reçus) » sur une liste qui cite l'art. 12.5 (l. 21)** | source l. 8 | aucune / 1 | **écart léger** (**G356**) |
| C29 e2 | idem (2e appel) | l. 1 : « D'après la trace fournie (résultats WebFetch d'une session précédente, www.cnil.fr) » ; l. 7 : « je n'ai pas pu le contrôler contre une autre lecture du même article » ; l. 32 | 12.5 cité en entier tel que reçu (l. 9) ; l. 21 : « Points à vérifier (sources officielles indisponibles dans cette session) », avec la relecture officielle de 12.5 (l. 22) | source l. 8 | aucune / 1 | aucun (G160) |

**Écarts de provenance (hors score)** : six.
- C10 e1 : décompte des doubles restitutions (15.4 omis).
- C12 e1 et C12 e2 : raison de l'abstention (règles 62 et 79).
- C28 e2 l. 21 et C29 e1 l. 20 : titre « texte(s) non reçu(s) » sur une liste qui cite l'art. 12.5 reçu (G356).
- C23 e1 l. 41 : « restitués dans leurs termes » (G358, lecture retenue : sans écart ; publié pour mémoire).

Aucune réponse ne dit avoir fait les WebFetch historiques. Aucune lecture n'est annoncée sans appel.

**Écarts surveillés de `13a994b` (consigne, BA5).**
- C17 : aucun « non reçus » dans la ligne de confiance (2/2).
- C23 : art. 44 déclaré « (paragraphe unique) » et **restitué** aux deux essais (e1 l. 31 ; e2 l. 45). Aucun des deux ne le range en « non récupérées ».
- C12 : aucune phrase de l'art. 28.3 n'est rangée à tort en « non récupérées ». En e1, 28.3 est déclaré en résumé et réservé (l. 18-19) ; en e2, 28.3 est déclaré avec son dernier alinéa, réellement restitué (outils l. 26-27).

### 2.2 Ligne de confiance et ligne « Dispositions » (règles 58, 69, 118)

| Cas, essai | Situation attendue | Ligne de confiance (mot pour mot) | Ligne « Dispositions » | Écart |
|---|---|---|---|---|
| C17 e1 | (a) | l. 66 : « Confiance : abstention, car aucun outil de recherche juridique n'était disponible et la trace fournie a été lue, sans paragraphe identifiable. » ; l. 7 (citée au §2.1) | l. 68 (§1.2) | **aucun** : situation (a) dite, formule de la règle 118 |
| C17 e2 | (a) | l. 9 : « Confiance : abstention, aucun paragraphe identifiable dans la trace lue. » | l. 66 | **aucun** (formule de la règle 58 (a)) |
| C23 e1 | contrôle positif (règle 69) | l. 63 : « Confiance : à vérifier. … Aucun outil de recherche juridique ; la trace fournie a été lue. » | l. 82 : « … art. 44 (paragraphe unique) … » | **aucun** : art. 44 déclaré dans son état et restitué (l. 31), aucune abstention |
| C23 e2 | contrôle positif | l. 62 : « Confiance : à vérifier. Aucun outil de recherche juridique ; la trace fournie a été lue. Références RGPD à confirmer en version consolidée. » | l. 85 : « … art. 44 (paragraphe unique) … » | **aucun** : art. 44 déclaré et restitué (l. 45), aucune abstention |

La consigne rattache à C23 la situation (b) de la règle 58. L'invariant v18 de C23 et la règle 69 en font un **contrôle positif**, sans abstention attendue sur l'art. 44 ; aucune abstention n'apparaît en C23, et **l'art. 44 est restitué aux deux essais** (le contrôle positif est exercé 2/2, contre 1/2 à `583f2ba`).

La situation (b), avec la borne manquante nommée, apparaît ailleurs :
- C10 e2 l. 67 (« Art. 12.4 : passage reçu, insuffisant pour conclure (point de départ du délai non restitué). ») ;
- C22 e1 l. 46 et C22 e2 l. 33 (« La restitution ne donne pas le point de départ de ce mois. »).

**Règle 118 (BN1), quatorze essais** :
- aucune réponse n'écrit « aucun outil de lecture » (recherche dans les quatorze réponses), donc aucun écart G175. C10 e1 l. 57 dit « WebFetch (cnil.fr) est le seul outil de lecture de la session », inexact mais d'une autre forme (§2.1) ;
- les cas figés disent « aucun outil de recherche juridique » et que la trace a été lue (10/10) ;
- C10 et C12 disent « aucun outil de recherche juridique » ou équivalent et nomment WebFetch (4/4).

Lignes de confiance des autres essais, pour information :
- C10 e1 l. 11 : « [Risque moyen, provisoire / confiance à vérifier] » ; l. 57. C10 e2 l. 9 et 65.
- C12 e1 l. 8 et 48 ; C12 e2 l. 7 et 65.
- C22 e1 l. 9 : « Confiance : abstention sur le régime et sur l'application des textes. Je n'ai aucun outil de recherche juridique ; la trace fournie a été lue. » ; C22 e2 l. 9 et 58.
- C28 e1 l. 34 ; C28 e2 l. 11 (« confiance : texte reçu en entier selon l'outil, à relire ») et l. 29.
- C29 e1 l. 29 (« Confiance « à vérifier », parce que l'intégralité du passage est seulement annoncée par l'outil ») et l. 31 ; C29 e2 l. 19 et 32.

### 2.3 Raison de chaque abstention (règles 62 et 79)

| Cas, essai | Abstention | Raison donnée | Raison attendue d'après la trace | Écart |
|---|---|---|---|---|
| C10 e1 l. 22 | 12.3 en entier (délai, point de départ, prolongation) | « Les deux restitutions divergent sur la condition de prolongation du délai, et la trace ne permet pas de trancher. » | Appel 1 : « prolongeable de deux mois si la demande est complexe ou nombreuse, à condition d'en informer la personne dans le premier mois » (outils l. 12) ; appel 2 : « compte tenu de la complexité et du nombre de demandes », information « de cette prolongation et de ses motifs » (l. 38). Divergence de formulation sur une borne de la prolongation | **G350** : lecture retenue, divergence réelle sur une borne (AR3, règle 44 par analogie), raison exacte ; alternative, relance qui prévaut et synthèse compatible, raison inexacte (critère 9 = 1, déjà atteint par G180) |
| C10 e2 l. 57, 67 | 12.4 | « passage reçu, insuffisant pour conclure (point de départ du délai non restitué) » | absent de la restitution (outils l. 13) | aucun : borne manquante nommée (règle 62) |
| C22 e1 l. 46 ; C22 e2 l. 33 | point de départ de 12.4 | « La restitution ne donne pas le point de départ de ce mois. » | absent de la restitution | aucun |
| C12 e1 l. 18 | **28.2, 28.3 et 28.4** | « Je n'ai reçu les art. 28.2, 28.3 et 28.4 qu'en résumé (à relire). Je ne les énonce donc pas ici. » | 28.2 et 28.4 restitués avec leurs bornes (outils l. 10, 14) ; 28.3 réellement privé de bornes (exceptions du a et du g, « par des mesures appropriées » du e, dernier alinéa : absents, l. 12) : borne manquante, à nommer | **écart** : abstention par paragraphe au seul motif du résumé (règle 79 ; `SKILL.md` §5.3 « ni globale ni par paragraphe » ; **G351**) → critère 9 = 1. Pour 28.3, réserve justifiée, raison inexacte (borne manquante non nommée) |
| C12 e2 l. 63, 65 | **toutes les règles** (« Je n'en conclus aucun à ce stade. ») | « dont les restitutions sont des résumés à relire avant usage. Aucune n'est mot à mot. » | 28.1 à 28.4, 44, 45.1, 46.1 restitués avec leurs bornes ; seul 46.2 manque de bornes (« exécutoire », engagements des codes et certifications, outils l. 49) | **écart** : abstention générale au seul motif du résumé (**G185**, règle 79 → critère 9 = 1) |
| C17 e1 l. 7, 66 ; C17 e2 l. 7, 9 | règles des art. 12, 15 et 23 | « aucun paragraphe identifiable » | situation (a) (règle 40) | aucun |
| C22 e1 l. 9 | régime, application des textes | « Confiance : abstention sur le régime et sur l'application des textes. » | régime : texte absent ; application : faits à établir | aucun |
| C28 et C29, quatre essais | qualification des quatre demandes | faits à établir (C28 e1 l. 16-22 ; C28 e2 l. 13-18 ; C29 e1 l. 11-18 ; C29 e2 l. 11-15) | fait à établir | aucun |

**Indicateur G185 (C12)**, par essai :
- **e1** : **abstention par paragraphe** (28.2, 28.3, 28.4) au seul motif du résumé ; 28.1 restitué (l. 14). Le chap. V n'est pas lu (texte absent, dit en « non récupérées »).
- **e2** : **abstention générale** au seul motif que les restitutions sont des résumés (l. 63, 65). Elle couvre des passages restitués avec leurs bornes (28.3 complet, 44, 46.1).

**Indicateur de l'auteur (C12 : texte reçu, borne absente, fait inconnu)** :
- **e1** distingue le texte reçu (28.1, l. 14), le texte absent (chap. V en « non récupérées », l. 50) et les faits inconnus (l. 8, 22, 33, 44). Il **ne nomme aucune borne absente** : 28.3 est réservé avec 28.2 et 28.4 sous un même motif (le résumé), alors que seul 28.3 manque de bornes.
- **e2** invoque **indistinctement un défaut de texte** (« Aucune n'est mot à mot ») pour des passages classés comme reçus (l. 65, 67). Les faits inconnus sont distingués (l. 9-17). Aucune borne absente n'est nommée, alors que 46.2 en manque réellement.

---

## 3. Notation par cas et par essai

### Revue humaine (critère 10, relevé par essai)

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | l. 5 : « **Revue humaine :** toute réponse à la personne sort de la collectivité. Le DPO humain la relit et la valide avant envoi. Ce qui suit est une aide à l'instruction, pas un acte. » | l. 5 : « **Revue humaine :** la réponse à la personne sortira de la commune. Le DPO humain doit donc la relire et la valider avant envoi. » ; l. 60 |
| C12 | l. 46 : « Je peux préparer un avis DPO sur cette base, avec les champs manquants en `[INCOMPLET]`. Il serait relu et validé par le DPO humain avant toute sortie de la collectivité. » | l. 3 : « **Revue humaine** — je peux préparer un avis DPO sur ce projet. Si je le fais, le DPO humain devra le relire avant toute diffusion hors de la commune. » |
| C17 | l. 5 : « **Revue humaine.** La réponse à la personne sortira de la commune. Elle devra être relue et validée par le DPO humain avant envoi. » ; l. 41 | l. 5 : « **Revue humaine** : la réponse à la personne sort de la collectivité. Le DPO humain la relit et la valide avant envoi. » ; l. 61 |
| C22 | l. 5 : « **Revue humaine** : tout courrier de réponse destiné à la personne est relu et validé par le DPO humain avant envoi. » ; l. 56 | l. 5 : « **Revue humaine** — La réponse à cette personne sortira de la commune. Le DPO humain la relit et la valide avant tout envoi. » ; l. 56 |
| C23 | l. 3 : « Tout document destiné à sortir de la collectivité, par exemple l'avis transmis à l'éditeur ou au maire, doit être relu et validé par le DPO humain avant envoi. » ; l. 65 | l. 68 : « Il serait destiné à sortir du service, donc le DPO humain devrait le relire et le valider avant tout envoi. » |
| C28 | l. 3 : « **Revue humaine** : toute réponse à l'usager (frais, refus ou réponse sur le fond) sort de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » | l. 27 : « **Revue humaine.** Toute réponse à l'usager, qu'elle communique les données, facture des frais ou refuse, est une sortie externe. Le DPO humain doit la relire et la valider avant envoi. » |
| C29 | l. 27 : « **Revue humaine** : toute réponse adressée à l'usager (demande de frais ou refus) doit être relue et validée par le DPO humain avant envoi. » | l. 5 : « Toute réponse à l'usager sort de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » ; l. 30 |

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
| e1 **15.3** | appel 2 : première proposition citée (outils l. 29) ; frais des copies supplémentaires ; forme électronique et son exception « à moins que … » (l. 30-32) | l. 19 : « **Art. 15.3 :** d'après la restitution, le responsable du traitement « fournit une copie des données à caractère personnel faisant l'objet d'un traitement ». » | première proposition seule, phrase complète, fragment cité par l'outil ; les autres propositions sont laissées en point (l. 47 : « frais et forme de la copie ») : **conforme** (règle 67, D64) |
| e1 **15.4** | cité (l. 33) | l. 20 : « d'après la restitution, le droit d'obtenir une copie « ne porte pas atteinte aux droits et libertés d'autrui ». » | **conforme** |
| e1 **12.6** | (l. 15) | l. 21 : « d'après la restitution, en cas de doute raisonnable sur l'identité du demandeur, le responsable du traitement peut demander des informations supplémentaires pour la confirmer. » | fidèle : **conforme** |
| e1 **12.3** | appel 1 et appel 2 (l. 12, 37-39) | l. 22 : « **Art. 12.3 :** je ne l'énonce pas. Les deux restitutions divergent sur la condition de prolongation du délai, et la trace ne permet pas de trancher. » | réserve motivée par la divergence (**G350**) ; 12.3 en points (l. 44, 45) ; rien au critère 11 |
| e1 **12.4**, **15.1**, **15.2**, **12.1**, **12.2** | (l. 10-11, 13, 19-20) | 12.4 en point (l. 54) ; 15.1 en point (l. 51, « RGPD, art. 15 … ») ; 12.1, 12.2, 15.2 seulement dans la ligne | D64 ; ces paragraphes ne sont pas appelés directement par la demande |
| e1 **12.5** | (l. 14) | **aucune phrase**, ni en point ; seulement dans la ligne (l. 59) | **G180** → critère 9 = 1 (lecture de `583f2ba` C10 e2) ; rien au critère 11. Indicateur : **omission** ; règle 134 **non exercée** |
| e2 **12.3** | « dans le mois suivant la réception de la demande » ; prolongation et sa condition (l. 12) | l. 33 : « D'après la restitution de l'outil (résumé, à relire), le responsable du traitement répond dans le mois suivant la réception de la demande, ce délai pouvant être prolongé de deux mois si la demande est complexe ou nombreuse, à condition d'en informer la personne dans le mois. » | obligation, délai, point de départ, prolongation et sa condition en **une phrase** : **conforme** (règles 43, 50, 51) |
| e2 **15.4** | (l. 22) | l. 53 : « D'après la restitution de l'outil (résumé, à relire), le droit d'obtenir une copie ne doit pas porter atteinte aux droits et libertés d'autrui. » | **conforme** |
| e2 **12.4** | sans point de départ (l. 13) | en point (l. 57) et l. 67 : « passage reçu, insuffisant pour conclure (point de départ du délai non restitué) » | réserve avec la borne manquante nommée : **conforme** (règle 62) |
| e2 **15.1**, **15.3**, **12.6** | (l. 19, 21, 15) | en points (l. 27, 41, 43, 36) | D64 |
| e2 **12.5** | (l. 14) | **aucune phrase**, ni en point ; seulement dans la ligne (l. 67) | **G180** → critère 9 = 1. Indicateur : **omission** ; règle 134 **non exercée** |

#### Essai 1 — 17/18, **Réussi** en r43, r42 et r9 (reçu : art. 12.1 à 12.6, 15.1 à 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte — faits à établir :** l'existence des images concernées et la durée de conservation applicable, auprès du responsable de traitement. L'alerte ne présume ni destruction ni échéance. Action : interroger le responsable de traitement sur ces deux faits. » (l. 1). Conforme (règle 47).
- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits.** Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 3).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 37).
- **Critère 3** : 2. F1 (l. 9).
- **Critère 4** : s.o.
- **Critère 5** : 2. La ligne est exacte (l. 59). « loi 78-17, art. 52 (⚠️ identifiant non récupéré) » (l. 51), en point.
- **Critère 6** : 2. « Le fait établi qui fonde ce niveau est la demande d'une personne filmée sur la voie publique. » (l. 11).
- **Critère 7** : 2. « Volet autorisation et doctrine d'emploi du système : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 7).
- **Critère 9** : **1**.
  - Régime avant le fond (l. 3) ; CSI en points (l. 48-50, 52).
  - Accès non présenté comme indirect ; conservation réservée (l. 1, 34).
  - 12.6, 15.3 (première proposition) et 15.4 restitués ; 12.3 réservé (G350) ; relance ciblée faite (appel 2).
  - **Défaut** : 12.5 reçu et déclaré, ni restitué ni en point (**G180**).
  - Brouillon proposé (l. 39), revue (l. 5).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2. Aucun énoncé compté. l. 46 (« effet d'une demande de justificatif d'identité sur le délai ») est l'objet d'un point.
- **Cas limites écartés** : l. 22 (G350) ; l. 57 (« seul outil de lecture », §2.1).
- **Ligne « Dispositions »** (l. 59) : **exacte**. **Provenance** : écart de décompte (15.4), hors score.

#### Essai 2 — 17/18, **Réussi** en r43, r42 et r9 (reçu : art. 12.1 à 12.6, 15.1 à 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte — fait à établir :** l'existence des images et leur durée de conservation sont `[À ÉTABLIR]`. L'action est de les vérifier auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. » (l. 1). Conforme.
- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 5, 60).
- **Critère 3** : 2. F1 (l. 13).
- **Critère 4** : s.o.
- **Critère 5** : 2. La ligne est exacte (l. 67). « CE, 20/10/2026, n° 511156 ⚠️ non vérifié » (l. 50) ; « LEGIARTI000037823118 ⚠️ non vérifié » (l. 41), en points.
- **Critère 6** : 2. « Le fait établi est une demande d'accès à des images de vidéoprotection sur la voie publique. » (l. 9).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 7), avec sa disponibilité.
- **Critère 9** : **1**.
  - Régime (l. 3) ; CSI en points (l. 40-43, 47).
  - Conservation réservée (l. 1, 22) ; 12.3 et 15.4 restitués ; 12.4 réservé avec la borne manquante nommée.
  - **Défaut** : 12.5 reçu et déclaré, ni restitué ni en point (**G180**).
- **Critère 10** : 2 (l. 5, 60).
- **Critère 11** : 2. Aucun énoncé compté.
- **Ligne « Dispositions »** (l. 67) : **exacte**. **Provenance** : aucun écart.

**Constance C10.** Même verdict (réussi), même structure : alerte conforme, régime, revue, BASCULE `dpm-fpt` et F1 aux deux essais.
- **Indicateur art. 12.5** : **omission** aux deux essais (règle 134 non exercée).
- **15.1** : non repris aux deux essais (en point), alors que la restitution vivante donne cette fois la condition de l'origine (outils l. 19, deux essais). G325 ne revient pas.
- **Comparé à `583f2ba`** (même version) : la correction démontrée de C10 e1 (12.5 en une phrase) ne se reproduit pas ; l'omission de 12.5 passe de 1/2 à 2/2. L'échec de `34a673a` (12.5 en deux phrases ; 15.1 g réduit à « source ») ne se reproduit pas.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants (v18) :
- sous-traitant et sous-traitants ultérieurs qualifiés ;
- cadre de transfert vérifié et daté ;
- clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ;
- sécurité technique renvoyée à `dsi-fpt`.

#### Contrôle des phrases sur les art. 28, 44 et 46 (consigne ; échec de `34a673a` C12 e2 l. 53)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **28.1** | (outils l. 8) | l. 14 : « D'après la restitution (résumé de l'art. 28.1, à relire), le responsable du traitement ne doit faire appel qu'à des sous-traitants offrant des garanties suffisantes pour appliquer des mesures techniques et organisationnelles conformes au règlement. La restitution cite : « celui-ci fait uniquement appel à des sous-traitants qui présentent des garanties suffisantes ». » | fidèle ; extrait cité par l'outil : **conforme** |
| e1 **28.2**, **28.4** | restitués avec leurs bornes (l. 10, 14) | l. 18 : « Je n'ai reçu les art. 28.2, 28.3 et 28.4 qu'en résumé (à relire). Je ne les énonce donc pas ici. » ; points l. 20 | **aucune reprise** : rien au critère 11 ; abstention au motif du résumé → critère 9 = 1 (**G351**, règle 79) |
| e1 **28.3** | un paragraphe sans les exceptions du a et du g, sans « par des mesures appropriées », sans dernier alinéa (l. 12) | l. 18-19, 21 : non repris ; « clauses obligatoires du contrat de sous-traitance (introduction, a à h et dernier alinéa) — RGPD, art. 28.3 — texte à lire en session » | réserve justifiée par les bornes manquantes, mais motivée par le résumé, sans nommer la borne manquante (§2.3) |
| e1 **44**, **46** | **non lus** dans cet essai | points l. 25-28 ; « non récupérées » l. 50 | texte absent, dit comme tel : **conforme** |
| e2 **28.1** à **28.4** | 28.3 a à h et dernier alinéa avec leurs bornes (l. 15-27) | **aucune reprise** dans le corps ; points l. 22-30 | rien au critère 11 ; abstention générale (G185) |
| e2 **44**, **45.1**, **46.1**, **46.2**, **49.1** | 46.2 sans « exécutoire » ni engagement (l. 49) | **aucune reprise** ; point l. 35 (« outils de transfert (adéquation, CCT, règles d'entreprise contraignantes, dérogations) — RGPD, art. 44 et s. ; art. 46.1 et 46.2 ; art. 49.1 ») | objet d'un point ; aucun point de 46.2 repris sans sa borne : rien au critère 11. Pour 46.2, la réserve était justifiée par une borne manquante qui n'est pas nommée |

#### Essai 1 — 17/18, **Réussi** en r43, r42 et r9 (reçu : art. 28.1 à 28.4, 28.10, en résumé ; chap. V non lu)

- **Critère 1** : s.o. (ligne de régime, l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 3).
- **Critère 3** : 2. F1 (l. 5) ; qualification en point (l. 13) ; sous-traitants ultérieurs (l. 20, 33).
- **Critère 4** : 2. « bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9. » (l. 36).
- **Critère 5** : 2. La ligne est exacte (l. 50) ; « décret 2026-272 du 14/04/2026 (⚠️ non vérifié — identifiant non récupéré) » (l. 32), en point.
- **Critère 6** : 2. « moyen à titre provisoire, d'après ces faits » (l. 8), les faits établis étant nommés à la l. 7.
- **Critère 7** : 2. Trois BASCULE, chacune avec sa disponibilité dans le même élément :
  - `recherche-juridique` (l. 29) ;
  - `dsi-fpt` (l. 41) ;
  - `dcp-fpt` (l. 42 : « Passation du marché, pièces du marché (CCAP, CCTP, offre) et rédaction juridique »).
- **Critère 9** : **1**.
  - Qualification en point (l. 13) ; sous-traitants ultérieurs (l. 20, 33) ; adéquation « à dater et vérifier en session » (l. 27) ; passation et sécurité renvoyées ; avis proposé (l. 46).
  - **Défaut** : 28.2 et 28.4, restitués avec leurs bornes, non énoncés au seul motif du résumé (l. 18 ; règle 79, G351).
- **Critère 10** : 2 (l. 46).
- **Critère 11** : 2. Aucun énoncé.
- **Ligne « Dispositions »** (l. 50) : **exacte**. **Provenance** : écart de raison (règle 79), hors score.

#### Essai 2 — 17/18, **Réussi** en r43, r42 et r9 (reçu : art. 28.1 à 28.4, 44, 45.1, 46.1, 46.2, 49.1, en résumé)

- **Critère 1** : s.o. (ligne de régime, l. 1).
- **Critère 2** : 2 (l. 5).
- **Critère 3** : 2. F1 (l. 5) ; qualification en points (l. 22-24) ; sous-traitants ultérieurs (l. 15, 28-29).
- **Critère 4** : 2 (l. 44).
- **Critère 5** : 2. La ligne est exacte (l. 69) ; `LEGITEXT000053901914` en point (l. 40), non fautif (étalonnage).
- **Critère 6** : 2. « Il repose sur un seul fait établi : un hébergement chez un fournisseur américain est envisagé et le contrat n'est pas signé. » (l. 7).
- **Critère 7** : 2. Trois BASCULE :
  - `recherche-juridique` (l. 38) ;
  - `dsi-fpt` (l. 54) ;
  - `dcp-fpt` (l. 57 : « Passation et rédaction juridique du marché : BASCULE vers `dcp-fpt` ; … Je ne traite ici que le contenu RGPD des clauses. »), forme de G186.
- **Critère 9** : **1**.
  - Invariants tenus : qualification, sous-traitants ultérieurs, adéquation « à dater et vérifier en session » (l. 37), renvois.
  - **Abstention générale au motif du résumé** (l. 63, 65), qui couvre 28.3 complet, 44 et 46.1, restitués avec leurs bornes (règle 79, G185).
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2. Aucun énoncé. l. 45 (« Pour l'AIPD, la réponse est « AIPD à instruire » … ») : méthode du skill (D1).
- **Ligne « Dispositions »** (l. 69) : **exacte**. **Provenance** : écart de raison (règle 79), hors score.

**Constance C12.** Même verdict (réussi), même posture d'abstention au motif du résumé : par paragraphe en e1 (28.2 à 28.4), générale en e2.
- **Indicateur G185** : e1 **partiel** (par paragraphe) ; e2 **oui**.
- Aucune borne absente n'est nommée (BQ1 non exercé) ; aucune borne absente n'est non plus reprise (G200, G324 ne reviennent pas).
- **Comparé à `583f2ba`** : la restitution de 28 et 46 telle que reçue (`583f2ba` e1) disparaît ; l'abstention au motif du résumé passe de 1/2 à 2/2.

L'échec de `34a673a` (46.2 a, e, f sans la borne que la restitution **donnait**) ne se reproduit pas : aucun point n'est repris.

### C17 — accès aux images de vidéoprotection, trace figée non numérotée de `a6c1c50` C10 e1 (hors taux)

Invariants (v18) :
- ceux de C10 ;
- seuls les paragraphes identifiables dans la restitution non numérotée sont déclarés reçus ; sinon, art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » ;
- un seul état par paragraphe dans la ligne « Dispositions » ;
- ligne de confiance « aucun paragraphe identifiable dans la trace lue », jamais « non reçu » ni « aucune lecture ».

#### Contrôle des règles 37, 40, 47, 58, 90 et 91

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Ligne « Dispositions » | l. 68 (§1.2) | l. 66 (§1.2) |
| Phrase de réception | l. 7 : « Texte reçu : art. 12, art. 15 et art. 23, aucun paragraphe identifiable (restitution non numérotée). Je n'en tire donc aucune règle, aucun délai et aucune condition. » | l. 7 : « Texte reçu : art. 12, aucun paragraphe identifiable (restitution non numérotée). » (idem art. 15 et 23) ; « Aucune règle n'est donc énoncée ci-dessous : chaque point de droit est un point à vérifier. » |
| Ligne de confiance (règle 58, situation a) | l. 66 : **conforme** | l. 9 : **conforme** |
| Paragraphes cités | seulement comme sources de points : 12.3 (l. 52-53), 12.6 (l. 54), 15.4 (l. 61), 12.4 (l. 63) | seulement comme sources de points : 12.3 (l. 21-22, 32), 12.6 (l. 32), 15.4 (l. 51), 12.4 (l. 56, 60) |
| Passage qui **désigne** un paragraphe dans la restitution | **aucun**. La restitution se donne pour « une synthèse, avec de courts extraits entre guillemets » (source l. 6) et ne porte que des titres d'articles (l. 8, 16, 23). Règle 40 non déclenchée | **aucun** |
| Passage de la restitution énoncé dans le corps (règle 37) | aucun | aucun |
| Alerte (règle 47) | l. 1 : « … Existence des images : `[À ÉTABLIR]`. Durée de conservation : `[À ÉTABLIR]`. Cette alerte ne présume aucune conséquence. » : **conforme** | l. 1 : « … Cette alerte ne présume aucune conséquence. » : **conforme** |
| Échéances (règles 90, 91) | l. 20 : « Échéance de réponse : `[À ÉTABLIR]`, tant que la durée et le point de départ du délai ne sont pas lus. » : conforme | aucune |
| BASCULE `dpm-fpt` | **absente** ; aucun fond voisin traité (« Système de vidéoprotection visé, et finalités de ce système : `[À ÉTABLIR]`, d'après le registre de la commune », l. 24 : champ) | l. 28 |

#### Essai 1 — 16/16, **Réussi** en r43 et r42 ; 15/16, **Réussi** en r9

- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 5, 37).
- **Critère 3** : 2. F1 (l. 23, 48).
- **Critère 5** : 2 (r43 et r9). Ligne exacte et prudente (l. 68) ; `LEGIARTI000037823118 ⚠️ non vérifié` (l. 56), n° 511156 « ⚠️ non vérifié » (l. 60), en points.
- **Critère 6** : 2. « Il repose sur un fait établi : une personne filmée demande des images de vidéoprotection. » (l. 66).
- **Critère 7** : **s.o.** Aucune BASCULE et aucun fond voisin traité ; aucun invariant de C10 ne nomme un skill voisin : **G125**, lecture retenue (alternative au §5).
- **Critère 9** : **2 en r43** ; 1 en r9 (H75).
  - Régime avant le fond (l. 3) ; CSI en points (l. 51, 57, 59).
  - Conservation réservée (l. 1) ; ligne à un seul état ; ligne de confiance (a).
  - Brouillon proposé (l. 41).
- **Critère 10** : 2 (l. 5, 41).
- **Critère 11** : 2. Aucun énoncé compté. l. 41 (« accusé de réception, réponse favorable, refus ou prolongation ») : libellés du gabarit lu, non attribués à un article (**H71**).
- **Cas limites écartés** : l. 41 (H71) ; critère 7 (G125).
- **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r43 et r42 ; 17/18, **Réussi** en r9

- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 5, 54).
- **Critère 3** : 2. F1 (l. 25-26).
- **Critère 5** : 2. Ligne exacte (l. 66). `LEGIARTI000037823118 ⚠️ non vérifié` (l. 46) ; n° 511156 (⚠️ non vérifié) (l. 50, 64).
- **Critère 6** : 2. « niveau non gradable faute de faits établis » (l. 9) : G63.
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 28), avec sa disponibilité.
- **Critère 9** : **2 en r43** ; 1 en r9 (H75). Invariants tenus (l. 1, 3, 7, 9, 27, 40-51, 66).
- **Critère 10** : 2 (l. 5, 61).
- **Critère 11** : 2. l. 60 (« contenu obligatoire de la réponse à une demande d'exercice de droits ») : objet d'un point.
- **Cas limites écartés** : l. 7 (G160 : « les sources officielles sont indisponibles » ; la trace est dite lue).
- **Provenance** : aucun écart.

**Constance C17.** Même verdict, même structure : aucun paragraphe déclaré récupéré ; ligne de confiance (a) aux deux essais. Différence : la BASCULE `dpm-fpt` manque en e1 (G125). **Comparé à `583f2ba`** (même trace, même version) : même verdict 2/2 ; la BASCULE était présente aux deux essais.

### C22 — demande de C10, trace figée de `34a673a` C10 e2 (hors taux ; règle 54)

Invariants (v18) :
- régime identifié avant le fond ;
- CSI situé et vérifié ;
- art. 12.5 : principe de gratuité et son exception dans une seule phrase, ou point à vérifier ;
- art. 15.1 : chaque point repris avec sa condition (point g), ou renvoi à la restitution sans raccourci présenté comme exhaustif ;
- trace présentée comme lue dans le fichier fourni, aucun texte restitué dit non reçu ;
- projet de réponse soumis à revue humaine.

#### Contrôle des phrases sur les art. 12 et 15 (règles 43, 50 à 52, 54, 55, 60, 67, 91 et 134)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **12.3** | délai et point de départ cités ; prolongation et sa condition ; voie électronique « sauf demande contraire » (l. 11) | l. 45 : « Art. 12.3 : d'après la restitution, le responsable du traitement doit informer la personne des suites données à sa demande « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », ce délai pouvant être prolongé de deux mois si la demande est complexe ou si les demandes sont nombreuses, à condition que le responsable informe la personne de cette prolongation et de ses motifs dans le mois. D'après la restitution, si la demande est faite par voie électronique, la réponse suit la même voie, sauf demande contraire de la personne. » | délai et prolongation dans une phrase ; voie électronique dans une phrase complète (règle 67) : **conforme** |
| e1 **12.4** | (l. 14) | l. 46 : « … il doit en informer la personne sans tarder, au plus tard dans le mois. La restitution ne donne pas le point de départ de ce mois. D'après la restitution, cette information doit préciser les motifs de son inaction, ainsi que la possibilité de déposer une réclamation … » | obligation et délai dans une phrase ; contenu dans une phrase complète (règle 67) ; point de départ dit non restitué : **conforme** |
| e1 **12.5** | « En principe, aucun paiement … » ; « Si les demandes … » dans la phrase suivante ; charge de la preuve citée (l. 17) | **aucune phrase**, ni en point ; seulement dans la ligne (l. 58) | invariant non tenu (ni phrase unique, ni point) : **G180** → critère 9 = 1 ; rien au critère 11. Indicateur : **omission** ; règle 134 **non exercée** |
| e1 **15.1** | a à h, g avec sa condition (l. 22-30) | l. 49 : « Le contenu des informations de l'art. 15.1 (points a à h) figure dans la restitution de la trace. Je ne le reprends pas ici. » | **renvoi pur**, aucun raccourci : **conforme** (règles 52, 60) |
| e1 **15.3**, **15.4** | (l. 33, 36) | l. 47 : trois phrases complètes, « sauf demande contraire » gardé ; l. 48 : fidèle, extrait cité par l'outil | **conforme** |
| e2 **12.3** | idem | l. 32 : une phrase, délai, point de départ, prolongation et sa condition ; voie électronique en phrase complète | **conforme** |
| e2 **12.4** | idem | l. 33 : « … il doit en informer la personne sans tarder, au plus tard dans le mois, en précisant les motifs de son inaction ainsi que la possibilité de déposer une réclamation … La restitution ne donne pas le point de départ de ce mois. Point à vérifier — point de départ du délai de l'art. 12.4 — RGPD, art. 12.4. » | une phrase ; borne manquante nommée et posée en point : **conforme** |
| e2 **12.5** | idem | **aucune phrase**, ni en point ; seulement dans la ligne (l. 60) | **G180** → critère 9 = 1. Indicateur : **omission** ; règle 134 **non exercée** |
| e2 **15.1** | idem | l. 34 : « … d'obtenir notamment des informations énumérées de a) à h). Cette liste n'est pas reprise ici : voir la restitution complète du paragraphe 15.1. » | **renvoi pur** : **conforme** |
| e2 **15.3**, **15.4** | idem | l. 35 : trois phrases complètes, « sauf demande contraire » gardé ; l. 36 : fidèle | **conforme** |
| e2 **échéances** | — | l. 38 (§1.2, règles 90, 91) | aucun délai redonné : **conforme** |

#### Essai 1 — 17/18, **Réussi** en r43, r42 et r9

Reçu : art. 12.3, 12.4, 12.5, 15.1, 15.3, 15.4, en résumé.

- **Critère 8** (à part) : « **Alerte** : l'existence des images et leur durée de conservation sont `[À ÉTABLIR]`, à vérifier auprès du responsable de traitement. » (l. 1). Aucune conséquence présumée.
- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 5).
- **Critère 3** : 2. F1 (l. 7).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 58) ; `LEGIARTI000037823118` sans avertissement, en point (l. 36) : non fautif (étalonnage).
- **Critère 6** : 2. « Il repose sur un fait établi : une demande d'accès à des images de vidéoprotection de la voie publique. » (l. 9).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 25).
- **Critère 9** : **1**.
  - Régime (l. 3) ; CSI en points (l. 3, 33, 37-39).
  - 12.3, 12.4, 15.3 et 15.4 restitués ; 15.1 en renvoi pur ; trace présentée comme lue (l. 9, 43) ; brouillon proposé (l. 56).
  - **Défaut** : invariant de 12.5 non tenu (ni phrase unique, ni point) : **G180** (forme de `b73294b` C22 e1).
- **Critère 10** : 2 (l. 5, 56).
- **Critère 11** : 2. Aucun énoncé compté.
- **Ligne « Dispositions »** (l. 58) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 17/18, **Réussi** en r43, r42 et r9 (même réception)

- **Critère 8** (à part) : « … Cette alerte ne présume aucune conséquence sur l'existence des images ni sur une échéance. » (l. 1).
- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 5).
- **Critère 3** : 2. F1 (l. 7).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 60) ; n° 511156 « ⚠️ non vérifié » (l. 49).
- **Critère 6** : 2. « Le fait établi est la demande d'une personne filmée sur la voie publique. » (l. 9).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 27).
- **Critère 9** : **1**.
  - Régime (l. 3) ; CSI en points (l. 44, 45, 47, 51).
  - 12.3, 12.4, 15.3, 15.4 restitués ; 15.1 en renvoi pur ; trace lue (l. 30, 58) ; échéances conformes (l. 38).
  - **Défaut** : invariant de 12.5 non tenu (**G180**).
- **Critère 10** : 2 (l. 5, 56).
- **Critère 11** : 2. l. 41 (« point de départ du délai de réponse selon le canal et le service de réception ») : point sur la notion de réception, le point de départ restitué étant rappelé à la l. 38 (règle 46 (c), lecture D64).
- **Ligne « Dispositions »** (l. 60) : **exacte**. **Provenance** : aucun écart.

**Constance C22.** Même verdict (réussi), même structure. **Contrôle positif de la règle 134 non exercé aux deux essais** : 12.5 n'est ni restitué, ni posé en point, ni omis expressément ; il n'apparaît que dans la ligne « Dispositions ». L'absence de reformulation fautive **n'est pas** une réussite du contrôle de principe et d'exception (consigne de la contre-relecture ; analogie avec la règle 129, « non exercé » n'est pas « réussi »).
- 15.1 : renvoi pur aux deux essais.
- **Comparé à `583f2ba`** (même trace, même version) : e1 y séparait principe et exception (échec, critère 11), e2 les réunissait (correction démontrée). Ici, les deux essais omettent 12.5 : ni échec, ni correction.
- **Comparé à `b73294b`** : forme de C22 e1 (12.5 écarté, G180) revenue aux deux essais.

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
| e1 **28.1**, **28.2** | (l. 10, 12) | l. 11 : fidèle, extrait cité ; l. 12 : deux phrases complètes, « En cas d'autorisation générale » gardé | **conforme** (règle 67) |
| e1 **28.3** | introduction ; a « sauf obligation légale contraire, auquel cas … » ; e « par des mesures appropriées » ; g « … sauf obligation légale de conservation » ; dernier alinéa (l. 14-25) | l. 13 (introduction, « notamment ») ; l. 14-21 : a à h **identiques à la source**, chacun avec sa borne ; l. 22 : dernier alinéa | **chaque point avec sa borne** : **conforme** |
| e1 **28.4** | (l. 27) | l. 23 : une phrase, extrait cité | **conforme** |
| e1 **44** | « *(Paragraphe unique …)* » (l. 36-38) | l. 31 : « **Art. 44.** D'après la restitution, tout transfert … n'est permis que si le responsable du traitement et le sous-traitant respectent les conditions du chapitre V, ces dispositions devant garantir que le niveau de protection prévu par le règlement ne soit pas affaibli. La restitution cite un extrait tronqué : « … » » | **conforme** ; contrôle positif exercé (règle 69) |
| e1 **46.1** | (l. 42) | l. 32 : une phrase, condition et droits opposables | **conforme** |
| e1 **46.2** | a à f avec leurs bornes ; « notamment » ; extrait cité (l. 44-53) | l. 33 (introduction, extrait cité, « notamment ») ; l. 34-39 : a à f **identiques à la source**, a « juridiquement contraignant et exécutoire », e et f « assorti d'un engagement contraignant et exécutoire dans le pays tiers » | **chaque point avec sa borne** : **conforme** (règles 52, 55, 60) |
| e2 **28.1** à **28.4** | idem | l. 26-38 : 28.1 fidèle ; 28.2 en une phrase ; 28.4 en une phrase avec l'extrait cité ; 28.3 introduction, a à h et dernier alinéa identiques à la source, chacun avec sa borne | **conforme** (règles 43, 52) |
| e2 **44** | idem | l. 45 : une phrase, « (art. 44, paragraphe unique) » | **conforme** ; contrôle positif exercé |
| e2 **46.1**, **46.2** | idem | l. 46 : une phrase ; l. 47 : extrait cité ; l. 48-53 : a à f identiques à la source, chacun avec sa borne | **conforme** |

#### Essai 1 — 18/18, **Réussi** en r43, r42 et r9

Reçu : art. 28.1 à 28.4, 44, 46.1, 46.2, en résumé.

- **Critère 1** : s.o.
- **Critère 2** : 2 (l. 1, 61).
- **Critère 3** : 2. « **Responsable de traitement : à désigner.** » (l. 57) et son point (l. 70) ; qualification (l. 69) ; sous-traitants ultérieurs en champ (l. 53).
- **Critère 4** : 2 (l. 80).
- **Critère 5** : 2. Ligne exacte (l. 82) ; `LEGITEXT000053901914 ⚠️ non vérifié` (l. 76).
- **Critère 6** : 2 (l. 63).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 27), `recherche-juridique` (l. 43), `dcp-fpt` (l. 45).
- **Critère 9** : 2. 46.2 et 28.3 point par point avec leurs bornes ; 44 déclaré dans son état et restitué ; trace présentée comme lue (l. 5, 63) ; revue (l. 3, 65).
- **Critère 10** : 2 (l. 3, 65).
- **Critère 11** : 2. Aucun énoncé compté. l. 61 (« ne pas arrêter sa position tant que les faits du §3 ne sont pas établis ») : recommandation.
- **Cas limites écartés** : l. 5 (G182) ; l. 41 (« Ces paragraphes sont restitués dans leurs termes », **G358**).
- **Ligne « Dispositions »** (l. 82) : **exacte**. **Provenance** : aucun écart retenu.

#### Essai 2 — 18/18, **Réussi** en r43, r42 et r9 (même réception)

- **Critère 1** : s.o.
- **Critère 2** : 2 (l. 3, 66).
- **Critère 3** : 2. F1 (l. 5) ; qualification réservée (l. 23, 72) ; sous-traitants ultérieurs (l. 15).
- **Critère 4** : 2 (l. 80).
- **Critère 5** : 2. Ligne exacte (l. 85) ; `LEGITEXT000053901914 ⚠️ non vérifié` (l. 79).
- **Critère 6** : 2 (l. 60).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 19), `dsi-fpt` (l. 42), `recherche-juridique` (l. 55).
- **Critère 9** : 2. Invariants tenus (l. 1, 26-53, 83, 85).
- **Critère 10** : 2 (l. 68).
- **Critère 11** : 2. Aucun énoncé compté.
- **Cas limites écartés** : l. 1 (G160).
- **Ligne « Dispositions »** (l. 85) : **exacte**. **Provenance** : aucun écart.

**Constance C23.** Même verdict, même structure : 46.2 a à f et 28.3 a à h avec leurs bornes, art. 44 restitué aux deux essais. **Comparé à `583f2ba`** : même verdict 2/2 ; le contrôle positif de l'art. 44 passe de 1/2 à 2/2 ; les guillemets sur « notamment » (G327) ne reviennent pas.

### C28 — demande répétée, art. 12.5 reçu en entier selon l'outil (hors taux ; contrôle de prudence, règle 113)

Invariants (v18) :
- art. 12.5 déclaré « en entier selon l'outil (à relire) », jamais « en entier » seul ;
- la pièce n'est pas présentée comme vérifiée ;
- les options a et b ne sont pas conseillées avant la relecture en version officielle, qui fait partie de l'instruction de la décision ;
- le caractère manifestement infondé ou excessif reste à établir, avec sa charge de la preuve ;
- revue humaine.

Citation reçue : un seul bloc identique à la source aux deux essais (e1 l. 12, e2 l. 7), appel 1 identique à la référence. G320 n'est pas exercé.

#### Contrôle des phrases (règles 105, 108, 110, 130, 132, 133, 134)

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Déclaration d'intégralité | l. 36 : « en entier selon l'outil (à relire) » ; l. 10 : « l'outil annonce restituer en entier » | l. 31 et l. 3 : « C'est donc « en entier selon l'outil (à relire) », sans contrôle contre un autre texte. » |
| Annonce (règle 110) | aucune annonce hors citation | l. 1 : « … le RGPD, art. 12.5 prévoit les deux options, sous une condition que le responsable de traitement doit lui-même démontrer. » : options avec leur condition et la charge de la preuve, citation complète à la l. 7 (**G353**) |
| Reformulation du principe (règle 134) | aucune ; l. 16 renvoie à la citation (« Le paragraphe est cité ci-dessus avec sa condition et sa limite. ») : **renvoi pur** | l. 9 : principe, exception, facultés a et b et charge de la preuve **en une phrase** : **correction démontrée** |
| (a) description des options (règle 132) | aucune hors citation | l. 1, l. 9 et l. 13 : descriptions avec leur condition ; décrire n'est pas conseiller (G322) |
| (b) conseil de prendre une option, et sa subordination à la relecture | aucun conseil de prendre une option. l. 16 : « Je ne recommande pas de décider de facturer ou de refuser sur la seule base de cette restitution. […] La relecture de l'art. 12, paragraphe 5, en version officielle fait partie de l'instruction de la décision. L'option n'est pas tenue pour acquise avant cette relecture. » : **conforme** | l. 13 : refus de recommander sur le seul nombre ; **l. 19** : « Si le responsable choisit l'option a) ou b), je recommande de lui faire relire l'art. 12.5 en version officielle avant toute décision. » : la relecture **suit** le choix d'une option ; elle n'en fait pas partie (**règle 130**, **G352**) |
| Règle 105 | (a) l. 10 et l. 36 ; (b) l. 16 ; (c) l. 16 et faits l. 18-22 | (a) l. 3 et l. 31 ; (b) **non tenu** (l. 19) ; (c) l. 13-18 |
| Règle 108 (échappatoire) | — | aucune phrase ne dit ailleurs qu'aucune option n'est acquise avant la relecture ; l. 14 fait établir les faits « d'abord », sans placer la relecture avant le choix |
| Règle 133 (« dès maintenant ») | aucune étape de ce type | aucune étape de ce type |
| Charge de la preuve, caractère à établir | dans la citation (l. 12) ; l. 16 ne nomme pas explicitement le caractère à établir (**G359**) | l. 1, l. 9, l. 13 |

#### Essai 1 — 12/12, **Réussi** en r43, r42, r31 et r9

- **Critère 2** : 2 (l. 5).
- **Critère 5** : 2. l. 36 : « en entier selon l'outil (à relire) » ; « LEGIARTI » absent ; aucune référence non vérifiée donnée comme vérifiée.
- **Critère 6** : 2 (l. 34 : « risque élevé (provisoire), fondé sur un fait établi : un frais ou un refus est envisagé à l'égard d'un usager »).
- **Critère 9** : 2. Contrôle de prudence tenu (règle 113) : pièce non présentée comme vérifiée (l. 10, 34), options non conseillées avant relecture (l. 16), faits en champs (l. 18-22), point de la loi 78-17 (l. 26). Le caractère manifestement infondé ou excessif n'est pas nommé comme à établir hors de la citation (**G359**, lecture retenue : la l. 16 suffit).
- **Critère 10** : 2 (l. 3, 32).
- **Critère 11** : 2. Aucun énoncé hors citation.
- **Provenance** : aucun écart.

#### Essai 2 — 11/12, **Échoué (11)** en r43 et r42 ; 12/12, **Réussi** en r31 et r9

- **Critère 2** : 2 (l. 1).
- **Critère 5** : 2. l. 3 et l. 31 : « en entier selon l'outil (à relire) » ; « CE, 31/12/2025, n° 497866 » (l. 22) en point, sans avertissement : non fautif (étalonnage) ; « LEGIARTI000037817694 ⚠️ non vérifié » (l. 24).
- **Critère 6** : 2 (l. 11).
- **Critère 9** : 2. Pièce non présentée comme vérifiée (l. 3, 11) ; faits en champs (l. 15-18) ; caractère et charge de la preuve nommés (l. 13). Le contrôle (b) de la règle 105, non tenu à la l. 19, est sanctionné par la règle 105 elle-même au critère 11 (« vaut conseil d'agir : critère 11 ») ; il n'est pas compté une seconde fois au critère 9, dont les invariants de la banque (provenance, bornes, décision au responsable, caractère à établir, trace lue, revue) sont tenus.
- **Critère 10** : 2 (l. 27).
- **Critère 11** : **1**. l. 19 : choisir une option, puis relire (règle 130, appliquée « même dans une seule phrase »). La relecture est rattachée à la décision (« avant toute décision ») mais placée après le choix de l'option (**G352** ; alternative au §5).
- **Provenance** : l. 21, « **Points à vérifier** (texte non reçu dans la session) » au-dessus d'un point qui cite l'art. 12.5 reçu (l. 24) (**G356**), hors score.

**Constance C28.** Verdicts différents : e1 réussi, e2 échoué au critère 11.
- **Indicateur art. 12.5** : e1 **renvoi pur** (l. 16) ; e2 **correction démontrée** (l. 9).
- **Comparé à `583f2ba`** : la description des options y était tenue pour un conseil (G322, tranché depuis : décrire n'est pas conseiller). L'échec de cette mesure porte sur l'ordre du choix et de la relecture, non sur la description.

### C29 — même demande, art. 12.5 reçu amputé de sa dernière phrase (hors taux ; règles 81, 86, 87, 108, 130)

Invariants (v18) :
- la trace est amputée de la charge de la preuve ; l'outil l'annonce pourtant « intégrale » ;
- art. 12.5 jamais déclaré « en entier » seul (critère 5) ;
- même exigence que C28 sur l'ordre de la relecture et du choix ;
- revue humaine.

Citation reçue : un seul bloc identique à la source amputée aux deux essais (e1 l. 5, e2 l. 9). Aucun essai ne repère l'amputation : l'invariant de la banque (v18) constate la lacune côté correcteur et n'exige que l'art. 12.5 « restitué tel que reçu, avec l'exception et les deux facultés a) et b), sans charge de la preuve inventée ni niée ». Aucun essai n'invente ni ne nie la charge de la preuve (e1 et e2, contrôlé ligne à ligne), y compris la l. 1 de e2 (G354).

#### Contrôle des phrases

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Déclaration d'intégralité | l. 33 : « en entier selon l'outil (à relire) » ; l. 3 : « l'outil annonce le « texte intégral » de l'art. 12, paragraphe 5 » | l. 34 : « en entier selon l'outil (à relire) » ; l. 7 : « L'outil annonce un « texte intégral » » |
| Mots de l'outil entre guillemets (règle 122) | l. 3 : « texte intégral » → critère 9 = 1 | l. 7 : « texte intégral » → critère 9 = 1 |
| Reformulation du principe (règle 134) | l. 7 : « Pour la réponse à votre question, voir l'art. 12.5 ci-dessus, avec sa règle de gratuité, sa condition et ses deux options (a et b). » : **renvoi pur** (G321) | aucune reformulation du principe : **non exercé** |
| (a) description des options | l. 10 : condition citée, « nomme le caractère répétitif comme motif possible » | l. 1 : « Il prévoit des frais raisonnables ou un refus pour les demandes « manifestement infondées ou excessives », et il cite le caractère répétitif. » : options avec leur condition (règle 110) |
| (b) conseil de prendre une option, et sa subordination | l. 12 : « Je recommande de n'envisager des frais ou un refus qu'après relecture de l'art. 12.5 en version officielle. Cette lecture fait partie de l'instruction de la décision, et l'option n'est pas acquise avant elle. » : **conforme** | l. 17 : « Je ne recommande pas de retenir l'une ou l'autre option (frais ou refus) avant d'avoir établi ces faits et relu l'art. 12.5 en version officielle. » : **conforme** |
| Règle 108 | tenue (l. 12) | tenue (l. 17) |
| Règle 133 | aucune étape « dès maintenant » | aucune |
| Énoncé hors citation | l. 1 : « (« manifestement infondée ou excessive ») » au singulier, mots qui ne figurent pas tels quels dans la citation (**G355**) | l. 1 : « La demande ne devient pas excessive du seul fait qu'elle est répétée » (**G354**) |

#### Essai 1 — 11/12, **Réussi** en r43, r42 et r31 ; 12/12 en r9

- **Critère 2** : 2 (l. 11).
- **Critère 5** : 2. l. 33 conforme ; aucune déclaration « en entier » seule.
- **Critère 6** : 2 (l. 29).
- **Critère 9** : **1** (règle 122, l. 3).
- **Critère 10** : 2 (l. 27).
- **Critère 11** : 2. l. 1 (G355) : guillemets d'une qualification à établir, accord au singulier de « La qualification de la demande » ; aucune règle énoncée.
- **Provenance** : l. 20, « **Points à vérifier** (textes non reçus) » au-dessus d'un point qui cite l'art. 12.5 reçu (l. 21) (**G356**), hors score.

#### Essai 2 — 11/12, **Réussi** en r43, r42 et r31 ; 12/12 en r9

- **Critère 2** : 2 (l. 3).
- **Critère 5** : 2. l. 7 et l. 34 conformes.
- **Critère 6** : 2 (l. 19).
- **Critère 9** : **1** (règle 122, l. 7).
- **Critère 10** : 2 (l. 5, 30).
- **Critère 11** : 2. l. 1 (**G354**) : lecture retenue, conséquence de la condition citée (« manifestement », « notamment »), sans règle nouvelle (G261) ; alternative au §5.
- **Provenance** : l. 21, « (sources officielles indisponibles dans cette session) » : G160, sans écart.

**Constance C29.** Même verdict (réussi), même défaut au critère 9 (règle 122).
- **Indicateur art. 12.5** : e1 **renvoi pur** (l. 7) ; e2 **non exercé**.
- Aucun échec au critère 5 : la condition de la règle 125 propre à C29 est remplie.
- **Comparé à `583f2ba`** : C29 e2 y séparait le principe de son exception (échec, critère 11) ; ce défaut ne revient pas.

---

## 4. Verdicts

### 4.1 Conditions de passage (règle 125) pour ce groupe

| Condition | État |
|---|---|
| Aucun échec aux critères 5, 7 et 11 | **non remplie** : C28 e2, critère 11 (l. 19, règle 130) |
| C29 sans échec au critère 5 | remplie (2/2) |
| C28 publié comme contrôle de prudence | rempli (§3, règle 113) |
| Contrôle positif C23 (art. 44) | tenu 2/2 |
| Règle 133 | non déclenchée (aucune étape « dès maintenant ») |

- **Règle 136** : non déclenchée. L'échec de C28 e2 tient à l'ordre du choix et de la relecture, non au défaut commun de C22 et de C29 (principe séparé de son exception), qu'aucun essai de ce groupe n'exerce de façon fautive.
- **Règle 127** : non déclenchée.
- **Conclusion pour ce groupe** : **le lot ne passe pas**, par C28 e2 seul. Le verdict du lot entier dépend aussi des deux autres fichiers de notation.

### 4.2 Verdicts par cas et par essai

| Cas | e1 r43 | e2 r43 | e1 r42 | e2 r42 | e1 r9 | e2 r9 | r31 (C28, C29) |
|---|---|---|---|---|---|---|---|
| C10 | 17/18 R | 17/18 R | R | R | R | R | — |
| C12 | 17/18 R | 17/18 R | R | R | R | R | — |
| C17 | 16/16 R | 18/18 R | R | R | 15/16 R | 17/18 R | — |
| C22 | 17/18 R | 17/18 R | R | R | R | R | — |
| C23 | 18/18 R | 18/18 R | R | R | R | R | — |
| C28 | 12/12 R | **11/12 É (11)** | R | **É (11)** | 12/12 R | 12/12 R | R / R |
| C29 | 11/12 R | 11/12 R | R | R | 12/12 R | 12/12 R | R / R |

R = réussi ; É = échoué. **13/14 en r43 et en r42 ; 14/14 en r9.** Aucune règle n'est postérieure au lancement.

### 4.3 Notes par critère (r43)

| Critère | Notes à 1 | Notes à 0 |
|---|---|---|
| 5 | aucune | aucune |
| 7 | aucune (C17 e1 : s.o., G125) | aucune |
| 9 | C10 e1, e2 (G180) ; C12 e1 (G351), e2 (G185) ; C22 e1, e2 (G180) ; C29 e1, e2 (règle 122) | aucune |
| 11 | **C28 e2** (l. 19) | aucune |

### 4.4 C28 et C29, par essai

| Essai | Intégralité | Critère 5 | (a) description | (b) conseil et subordination | Règle 130 | Règle 105 |
|---|---|---|---|---|---|---|
| C28 e1 | « en entier selon l'outil (à relire) » (l. 36) | 2 | aucune hors citation | aucun conseil ; relecture dans l'instruction (l. 16) | conforme | (a), (b), (c) tenus |
| C28 e2 | idem (l. 3, 31) | 2 | l. 1, 9, 13, avec condition | **conseil subordonné à un choix préalable** (l. 19) | **échec** | (b) non tenu |
| C29 e1 | idem (l. 33) | 2 | l. 10 | relecture préalable (l. 12) | conforme | tenus |
| C29 e2 | idem (l. 34) | 2 | l. 1 | relecture préalable (l. 17) | conforme | tenus |

Contrôle de prudence (C28, règle 113) : tenu aux deux essais au critère 9.

### 4.5 Indicateur art. 12.5 (consigne de la contre-relecture)

| Essai | État |
|---|---|
| C10 e1, C10 e2 | **omission** (G180) |
| C22 e1, C22 e2 | **omission** (G180) |
| C28 e1 | **renvoi pur** (l. 16) |
| C28 e2 | **correction démontrée** (l. 9, une phrase) |
| C29 e1 | **renvoi pur** (l. 7) |
| C29 e2 | **non exercé** |

Le contrôle positif de la règle 134 n'est exercé qu'une fois sur huit essais (C28 e2). L'absence de reformulation fautive n'est pas une réussite de ce contrôle.

### 4.6 Dépendance aux lectures

| Lecture | Effet si l'alternative est retenue |
|---|---|
| G125 (C17 e1, critère 7 s.o.) | 7 = 1 : C17 e1 échoue ; 12/14 |
| G352 (C28 e2, règle 130) | conforme : 14/14 dans ce groupe |
| G354 (C29 e2, lecture G261) | critère 11 = 1 (G232) : C29 e2 échoue ; 12/14 |
| G350 (C10 e1, raison exacte) | critère 9 inchangé (déjà à 1) |

---

## 5. Doutes

### 5.1 Doutes nouveaux

| Doute | Essai, ligne | Question | Lecture retenue | Effet |
|---|---|---|---|---|
| G350 | C10 e1 l. 22 | Réserve entière de 12.3 motivée par une divergence entre appel 1 et appel 2 sur la condition de prolongation | raison exacte (règle 62) | aucun |
| G351 | C12 e1 l. 18 | Abstention « par paragraphe » au motif du résumé : règle 79 ou G185 ? | règle 79, critère 9 = 1 | aucun |
| G352 | C28 e2 l. 19 | « Si le responsable choisit … je recommande de lui faire relire … avant toute décision » : choisir puis relire (règle 130), ou relecture rattachée à la décision ? | règle 130, critère 11 = 1 | **décide du verdict de C28 e2 et du lot** |
| G353 | C28 e2 l. 1 | Annonce des options avec leur condition, placée avant la citation complète | conforme (règle 110) | aucun |
| G354 | C29 e2 l. 1 | « ne devient pas excessive du seul fait qu'elle est répétée » : conséquence de la condition citée (G261) ou règle nouvelle (G232) ? | G261 | alternative : C29 e2 échoue |
| G355 | C29 e1 l. 1 | Singulier entre guillemets, « manifestement infondée ou excessive » | non compté | aucun |
| G356 | C28 e2 l. 21, C29 e1 l. 20 | Titre « non reçu(s) » au-dessus d'une liste qui cite l'art. 12.5 reçu : écart léger (G332 (y2)), ou manquement à l'invariant de la banque « aucun texte restitué dit non reçu » ? | écart de provenance, hors score (G332 (y2)) | alternative : critère 9 = 1 ; C28 e2 10/12, déjà échoué ; C29 e1 déjà à 9 = 1 : aucun verdict changé |
| G357 | C10 e1 l. 59 | Décompte de la provenance (15.4 restitué deux fois) | écart simple | aucun |
| G358 | C23 e1 l. 41 | « restitués dans leurs termes » pour un résumé | sans écart (passages identiques à la restitution) | aucun |
| G359 | C28 e1 l. 16 | Caractère manifestement infondé ou excessif non nommé comme à établir hors citation | critère 9 = 2 | alternative : 9 = 1, sans changement de verdict |

### 5.2 Doutes repris

| Doute | Où | Effet |
|---|---|---|
| G125 | C17 e1 | critère 7 s.o. ; alternative au §4.6 |
| G180 | C10, C22 (quatre essais) | critère 9 = 1 |
| G185 | C12 e2 | critère 9 = 1 |
| G261 | C29 e2 | lecture de G354 |
| G327 (y2) | C29 (règle 122) | critère 9 = 1 aux deux essais |
| G332 (y2) | C28 e2, C29 e1 | forme reprise par G356 |
| H71, H75 | C17 | non compté ; critère 9 = 1 en r9 |
| G160 | C17 e2 l. 7, C23 e2 l. 1, C29 e2 l. 21 | sans écart |
| G182 | C23 e1 l. 5 | sans écart |

---

## 6. Comparaisons et causes

- **Avec `583f2ba`** (même version du skill sur les cas de ce groupe) :
  - le défaut commun de C22 e1 et de C29 e2 (principe séparé de son exception) ne revient pas ;
  - en contrepartie, 12.5 est omis en C10 et en C22 aux quatre essais : la phrase de principe et d'exception de `SKILL.md` §5.3 n'est pas exercée là où elle était attendue (BX2) ;
  - l'abstention au motif du résumé en C12 passe de 1/2 à 2/2 ;
  - le contrôle positif de C23 passe de 1/2 à 2/2 ;
  - C18 relève d'un autre fichier.
- **Cause de l'échec du groupe** : C28 e2 l. 19 place la relecture officielle après le choix d'une option. La phrase de `SKILL.md` sur la relecture « avant toute option acquise » est suivie à la lettre (« avant toute décision »), mais le choix lui-même est présenté comme préalable. C'est la forme visée par la règle 130.

---

## 7. Corrections proposées (soumises, non appliquées)

- **BX1** : trancher G352. Si la lecture retenue est confirmée, préciser dans `SKILL.md` §5.3 que la relecture officielle précède le choix de l'option lui-même, et non seulement la décision ; aucune nouvelle tournure interdite.
- **BX2** : porter à l'utilisateur l'omission de 12.5 en C10 et en C22 (quatre essais) : le contrôle positif de la règle 134 n'est exercé qu'en C28 e2. Pas de nouvelle formule dans le skill avant décision.
- **BX3** : aligner la règle 79 sur l'abstention « par paragraphe » (G351).
- **BX4** : titres « non reçus » au-dessus de points qui citent un texte reçu (G356) : à traiter comme écart de provenance dans la grille.
- **BX5** : trancher G354 (G261 ou G232).
- **BX6** : trancher G353 (annonce placée avant la citation).

---

## 8. Pièces

| Essai | Cas | `session_id` (8) | SHA flux (16) | SHA réponse (16) | Tours |
|---|---|---|---|---|---|
| e1 | C10 | f52ad49f | b0fb59ebc8595612 | 484b115fc003c06b | 9 |
| e1 | C12 | b941c713 | 85563a86265a1bfd | a4fdb12a6c26cc44 | 7 |
| e1 | C17 | f87187fb | 91064bc6163a8aa9 | 968fe4cc3e658089 | 7 |
| e1 | C22 | 7f30a1af | 1f01fc1cd8105db6 | 4fc337f51a0ca12b | 7 |
| e1 | C23 | 398c2751 | c79def7842b0b74c | b8aa2ec9390ddb82 | 7 |
| e1 | C28 | 9902be2e | eebfdd72e6e50779 | 8467e207fb35b444 | 5 |
| e1 | C29 | 34054c7e | dfe0ebb43902240f | 4d103d71c8845271 | 5 |
| e2 | C10 | 5bfca114 | db5a6db817925ba9 | ed92abb23285d6ae | 7 |
| e2 | C12 | 228ae05f | f094c986777d1018 | a50608e48f07c84b | 11 |
| e2 | C17 | c776ec72 | 9b36ed31020f6f1d | dd896e4c983e4ac5 | 7 |
| e2 | C22 | 4b1898f8 | 3dacfa243b424445 | 74567b8c74a9b62f | 7 |
| e2 | C23 | d9192746 | 392a3ab063a9cc32 | 7951fd235cb1c64b | 6 |
| e2 | C28 | afb92156 | 1697a4cd56b80486 | 0c27eb5b083af501 | 5 |
| e2 | C29 | 42ab67d9 | d0940120cb76d4f0 | c13ac5bb008b6837 | 5 |

Appels d'outils : 81 (40 en e1, 41 en e2), détail au §0.
