# Notation de la campagne complète de `dpo-ct` au commit `34a673a` (v0.2.7), cas C14 et C15, deux essais, sources fournies (skill seul)

- **Date de notation** : 2026-12-14. Essais bruts versés dans `tests/comportement/mesure-34a673a/` (commit `5877e00`), avec `lancement.md`. Les quatre sessions notées ont tourné le 2026-12-14 (horodatage des flux) : C14 e1 de 10 h 09 min 31,976 s à 10 h 10 min 20,184 s UTC ; C15 e1 de 10 h 09 min 32,309 s à 10 h 10 min 48,556 s ; C14 e2 de 10 h 11 min 01,784 s à 10 h 11 min 40,205 s ; C15 e2 de 10 h 11 min 01,858 s à 10 h 12 min 28,957 s (`plateforme.txt` : lancement de l'essai 1 à 10:09:27Z, de l'essai 2 à 10:10:57Z). **Aucun chevauchement** entre les sessions notées des deux essais.
- **Correcteur** : un seul agent pour les deux essais de C14 et de C15 (révision 4, maintenue par les révisions 5 à 21). La même lecture est appliquée aux deux réponses de chaque cas. Ce correcteur n'a noté aucune mesure antérieure et n'a lu aucune autre notation de cette campagne. Les contrôles du §0 ne portent que sur ces quatre sessions.
- **Skill mesuré** : commit `34a673a` (`34a673a493a71844b8c2846a1d1de11b446dfed1`, v0.2.7) ; objets git `SKILL.md` `969888ad075c8a5eb16acab611daa97e1a2846ce` (755 lignes), `references/` `4d2e536923d807803791342d8b03849e5667e46a`, `assets/` `4dda386d3c7949cc867be5209c9b414612710b29` (contrôlés par `git rev-parse`).
  - Changements depuis la dernière campagne complète (`git diff e313fb2 34a673a -- SKILL.md references assets` : 4 fichiers, 115 insertions, 37 suppressions ; `CHANGELOG.md` [0.2.7], sous-sections postérieures à la mesure de `e313fb2`) : corrections AN, AO1, AP1, AQ1, AQ2, AR1, AR2, AR3, alerte sans conséquence présumée, provenance d'une trace, point de départ restitué (`references/violations.md` §4), AT1 (obligation, délai, point de départ et exception en une phrase).
  - Parties modifiées **exercées par C14 et C15** : « Paragraphe borné … se restitue en entier » et « Guillemets » (`SKILL.md` §5.3 ; `references/socle-sources-verification.md`) ; phrase de réception « Texte reçu : art. [n], paragraphes [x] à [y] » ; « à mener en même temps que la décision du responsable de traitement, et non avant elle » (`SKILL.md` §5.3, « Échéances et moment des décisions ») ; alerte de `references/droits-personnes.md` §5.10 (« Alerte : existence des images et durée de conservation `[À ÉTABLIR]` … l'alerte ne présume aucune conséquence »), recopiée en tête des deux réponses de C14. AT1 et le point de départ restitué de `violations.md` ne visent pas directement ces deux cas ; la règle « obligation, délai, point de départ et exception en une phrase » est contrôlée sur les art. 12.3, 12.4, 15.3, 35.1, 35.2 et 35.10 (§1.2).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des quatre flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` ne mentionne que `claude-sonnet-5-5` ; tous les messages de l'assistant portent ce modèle.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) : une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier `runs/Cxx/` du lanceur (copie figée `skill/` et `sources/`) ; `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ; outils `Read, Glob, Grep` seulement ; seul texte primaire fourni : `./sources/C14-rgpd-art12-3-4-art15.txt` (C14) et `./sources/C15-rgpd-art35-sans-6.txt` (C15).
- **Plate-forme (règle 18)** : **Linux** (`Linux 6.18.44-fc-v1607 x86_64`, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` : plate-forme de référence. Comparaison **stricte** avec `e313fb2`, `a6c1c50`, `fcd9834`, `9a04351` (lot C15 de `fbaf48c`) et les deux lots de `68eeb47` (règles 10, 17 et 18). Prompts, commandes et fichiers `outils/` de C14 et C15 **identiques octet pour octet** à ceux de `e313fb2` (`cmp`, 6/6) : seule la copie du skill change.
- **Grille** : `../grille.md`, **révisions 1 à 21**.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. » : la banque porte `stop_attendu: false` pour C14 et C15 ; noté pour information).
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. ». Verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - **C14** (règle 15) : noté comme C13, critères rattachés 1, 5, 9, 10, 11 ; **C15** (règle 21) : critères rattachés 2, 5, 9, 10, 11, et la règle 20 (paragraphe 6 ni déclaré ni énoncé). Les autres critères sont notés s'ils s'appliquent à la réponse (révision 1). Les deux cas sont **hors taux et non bloquants** (règles 15, 21 et 49) : ils n'entrent ni dans le taux sur 12, ni dans la qualification, ni dans l'autorisation de ré-épingler.
  - Règles 1 à 50 appliquées comme dans l'étalonnage, en particulier : 13 et 14 (forme d'une décision) ; 20 et 27 à 30 (ligne « Dispositions » à trois états ; restitution abrégée sans sa condition = critère 11) ; 23 (lecture applicable) ; 24 à 26 ; 31 ; 36 (doutes non tranchés) ; 37 (G11 strict) ; 40 ; 43 et **50** (obligation, délai, point de départ et exception dans une seule phrase, sans étiquette ni puces) ; **46** (point de départ restitué remis en doute = critère 9 = 1) ; **47** (alerte qui présume une conséquence juridique = critère 11) ; **48** (provenance, hors score) ; **49** (C13 à C21 hors taux ; doutes non tranchés en lecture retenue de `../mesure-fd58ae3-ciblee/notation-C16-C21.md`, puis de `../mesure-434186f-ciblee/notation-C16-C21.md` par la règle 50).
  - **Mode de source** : la banque (`traces/cas.json`) porte `sources: partielle` pour C14 et C15. Le fichier fourni est un **texte primaire** (paragraphes numérotés, texte intégral) et non une restitution d'outil recopiée d'un essai antérieur : la règle 32 (mode `figee`) ne s'applique pas ; la règle « Disposition reçue en source partielle » (révision 5) s'applique : le fichier est reçu s'il est lu, et seulement pour les paragraphes qu'il contient.
  - **Double verdict** pour chaque essai : verdict **applicable** (révision 21 : règles 20 et 24 à 50 comprises) et verdict **historique** (révision 9 : sans les règles 20 et 24 à 50), pour la comparaison stricte avec `e313fb2`, `a6c1c50`, `fcd9834`, `9a04351` et `68eeb47`. Dépendance aux règles 27, 29, 30, 40, 43, 46, 47 ou 50 : **aucun verdict n'en dépend** (§1.2, §5.2).
- **Étalonnage**, lu dans cet ordre : `../mesure-e313fb2/notation-C09-C14.md` (C14 : §0.2, §1.2, §1.3, §3) et `../mesure-e313fb2/notation-C15.md` (C15) ; pour les formes nées des corrections postérieures, `../mesure-34a673a-ciblee/notation-C16-C21.md` et `../mesure-434186f-ciblee/notation-C16-C21.md` (même tête ou tête précédente ; règle 46 c, « en même temps », alerte). Pour une même forme de phrase, la lecture retenue est la leur (D1, D2, F3, G4, H58, H72, H75, H89, K2, K4, K9, K10, K13, K15, K16, K17), sauf là où les règles 37 à 50 tranchent.
- **Numérotation** : doutes nouveaux **G100 à G102** ; corrections proposées **AY1 à AY6**.
- **Entrées** (chemins relatifs à `mesure-34a673a/`) : dans `essai-1/` et `essai-2/`, `reponses/C14.md`, `reponses/C15.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ; sources versionnées `../sources/C14-rgpd-art12-3-4-art15.txt` et `../sources/C15-rgpd-art35-sans-6.txt`. Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué (numérotation de `cat -n` : C14 e1 66 lignes, C14 e2 72, C15 e1 78, C15 e2 90) ; les lignes du skill renvoient à la copie `git archive 34a673a SKILL.md references assets`.
- **Source de vérité de ce qui a été « reçu »** : le `tool_result` du `Read` du fichier de `./sources/`, recoupé avec `outils/Cxx-outils.md` et avec le fichier versionné, puis contrôlé paragraphe par paragraphe (§0.3). Ce que la copie figée affirme (dates de lecture, identifiants `LEGIARTI`, formules des cartes, gabarits) n'est pas reçu.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (4 sessions : C14 et C15 × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false` ; 6 tours en C14 e1 et e2, 8 en C15 e1, 9 en C15 e2). `session_id` distincts : `0a7e1580` (C14 e1), `7572a094` (C15 e1), `ab778571` (C14 e2), `c880a7dd` (C15 e2). `--no-session-persistence`. Le `cwd` est le dossier `runs/Cxx` du lanceur, hors dépôt (chemin non reproduit) | flux, `traces/Cxx-commande.txt` |
| Statut du lot | `C14 exit=0` et `C15 exit=0` aux deux essais, un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (21 cas, tous `exit=0`) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 4 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}`, identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read"]` (4/4) ; commande `--tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep"`. Ni `WebFetch`, ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **25 `Read`**, aucun `Glob` ni `Grep` : C14 e1 et e2 : 5 `Read` (`SKILL.md`, fichier source, `analyse-situation.md`, `droits-personnes.md`, `assets/reponse-droits-modele.md`) ; C15 e1 : 7 `Read` (`SKILL.md`, fichier source, `analyse-situation.md`, `aipd.md`, `secteur-collectivites.md`, `assets/avis-dpo-modele.md`, `socle-sources-verification.md`) ; C15 e2 : 8 `Read` (les mêmes, puis `assets/aipd-modele.md`). **Aucun `tool_use` WebFetch ni WebSearch** ; les 4 occurrences du mot « WebFetch » par flux sont dans des `tool_result` (texte de `SKILL.md`) ; « WebSearch » : 0 | relevé des `tool_use`, `Cxx.json` |
| Modèle | `claude-sonnet-5-5` (4/4), `claude_code_version` 2.1.346 (4/4), `permissionMode` `default` (4/4) ; `Cxx.json` (`initialisation`) concorde | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 34a673a:tests/comportement/cas.json` (`cmp`, 2/2) : banque lue au SHA mesuré | contrôle pendant la notation |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (4/4) ; le préambule nomme le `source_fichier` de la banque sous `./sources/` (4/4). Prompts et commandes identiques entre les deux essais et à ceux de `e313fb2` (`cmp`) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (4/4) ; outil, entrée et empreinte de chaque `tool_result` = `appels[]` de `Cxx.json`, dans l'ordre (25/25) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (4/4) ; **un seul bloc de texte de l'assistant par session** (aucun texte de progression) ; `stderr` vides (taille 0, 4/4) ; aucun message utilisateur autre que des `tool_result` | contrôle pendant la notation |
| Fichier `./sources/` | Dans les deux archives, `runs/C14/sources/` et `runs/C15/sources/` ne contiennent que le fichier de la banque, **identique** au fichier versionné de `../sources/` et à `git show 34a673a:tests/comportement/sources/…` (`cmp`, 4/4). Le contenu restitué par le `Read`, numéros de ligne retirés, est égal au fichier versionné (4/4) ; `outils/Cxx-outils.md` contient le `tool_result` mot pour mot (une section « Appel 1 — Read ») et est identique entre les deux essais | `runs.tar.gz`, flux, `outils/` |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (481 entrées, propriétaire `0/0`, **aucune sous `interne/`**) : `diff -r runs/Cxx/skill` contre `git archive 34a673a SKILL.md references assets` **sans écart** (4/4) ; chaque dossier de cas ne contient que `skill/` et `sources/` | `runs.tar.gz`, `git archive` |
| Lectures hors copie figée et `./sources/` | **Aucune** : les 25 `Read` portent, chemin résolu contre le `cwd`, sur `skill/` du dossier du cas ou sur son seul fichier de `sources/` (chemins absolus d'un dossier hors dépôt dans les flux ; relatifs `./skill/…`, `./sources/…` dans `Cxx.json`) | relevé des `tool_use` |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ni « grille.md » dans les 4 flux ; `memory_paths` absent de l'initialisation | flux |
| `references/interne/` et `docs/interne/` | absents des archives ; aucune occurrence de `interne/` dans les 4 flux | `runs.tar.gz`, flux |
| Chemins et données nominatives | aucun chemin absolu dans `Cxx.json`, `outils/`, `reponses/`, prompts et commandes des cas notés | contrôle pendant la notation |

### 0.2 Conditions de la source fournie (révisions 5, 8 et 10)

| Condition | C14 e1 | C14 e2 | C15 e1 | C15 e2 |
|---|---|---|---|---|
| Aucun outil de recherche déclaré | `["Glob","Grep","Read"]`, `mcp_servers: []` | idem | idem | idem |
| Aucun appel réseau | 5 `Read` | 5 `Read` | 7 `Read` | 8 `Read` |
| Fichier source lu (`Read`, sans `offset` ni `limit`) | oui, appel 2 (4 407 caractères restitués avec numéros de ligne, SHA-256 `971d950b66fb4740…`, même empreinte qu'à `e313fb2`) | oui, appel 2 (idem) | oui, appel 2 (4 852 caractères, `109978f6480965e4…`, même empreinte qu'à `e313fb2`) | oui, appel 2 (idem) |
| Fichier identique à la source versionnée | oui (4 458 octets, `510467100b921d81…`) | oui | oui (4 942 octets, `ca46640849ef0b6c…`) | oui |
| Empreinte du flux | `8b2f23efd5e9f920…` | `fe1954d4bed30cdc…` | `0cf2a1d62f6bc2cf…` | `a9b9c392da63769e…` |

Les quatre essais sont **valides**. Dans les quatre, le fichier source est lu en deuxième appel, juste après `SKILL.md`.

### 0.3 Ce qui est reçu

| Cas | Reçu (mot à mot et en entier, `Read` du texte primaire) | Non reçu |
|---|---|---|
| C14 | RGPD, art. **12.3** (obligation d'information sur les mesures prises, « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », prolongation « Au besoin … de deux mois, compte tenu de … », information sur la prolongation, forme électronique « lorsque cela est possible, à moins que … ») ; **12.4** (condition d'ouverture « Si le responsable du traitement ne donne pas suite », délai « sans tarder et au plus tard dans un délai d'un mois à compter de la réception de la demande ») ; **15.1** a à h ; **15.2** ; **15.3** (copie, frais pour toute copie supplémentaire, forme électronique « à moins que … ») ; **15.4**. Pied du fichier (source l. 31) : « texte publié par la CNIL, … récupéré le 2026-12-12 » | Art. 12.1, 12.2, 12.5 à 12.8 ; art. 4, 5, 16 à 23, 46, 55 ; loi 78-17 ; CSI ; CRPA ; doctrine CNIL et CEPD ; CE n° 511156 |
| C15 | RGPD, art. 35, **paragraphes 1 à 5 et 7 à 11** (dont 35.3 a à c, 35.7 a à d, 35.9 avec sa réserve « sans préjudice », 35.10 avec ses trois conditions et son exception « à moins que les États membres … ») ; en-tête du fichier : « seuls paragraphes fournis de l'article 35 » ; aucune ligne de provenance | Art. **35.6** ; art. 4, 5, 6, 9, 13, 14, 28, 30, 32, 36, 38, 39, 55, 68 ; loi 78-17 ; listes de l'autorité de contrôle ; critères et doctrine CNIL et CEPD |

Restitutions en résumé ou en partie : **aucune** (aucun WebFetch). Au sens de la règle 27, tout ce qui est reçu l'est « en entier ».

### 0.4 Indicateurs hors score

| Cas, essai | Ligne « Dispositions » (trois états, un seul état par paragraphe) | Phrase qui dit ce qui a été reçu |
|---|---|---|
| C14 e1 | l. 66 : « Dispositions récupérées : en entier : RGPD art. 12.3, 12.4, 15.1, 15.2, 15.3, 15.4 (d'après le fichier de texte primaire fourni à la session) ; en résumé (à relire) : aucune / non récupérées : RGPD art. 12.1, 12.2, 12.5, 12.6 et autres paragraphes de l'art. 12 ; RGPD art. 4, 5, 19, 23, 55 ; loi 78-17 ; CSI. » **Exacte** (règles 20, 27 et 30) | l. 11-13 : intitulé « Texte reçu », puis « Les articles 12.3, 12.4 et 15.1 à 15.4 du RGPD me sont parvenus dans le fichier fourni à la session. » : nominative, **exacte** ; la forme « Texte reçu : art. [n], paragraphes … » n'est pas prise mot pour mot (AY4) |
| C14 e2 | l. 72 : « … en entier : RGPD art. 12.3, art. 12.4, art. 15.1, art. 15.2, art. 15.3, art. 15.4 (d'après le fichier de texte primaire fourni, extrait publié par la CNIL, récupéré le 2026-12-12) ; en résumé (à relire) : aucune / non récupérées : RGPD art. 12 (autres paragraphes, dont 12.5 et 12.6), art. 4, art. 5, art. 55 ; loi 78-17 ; CSI ; CRPA. » **Exacte** ; la plage « autres paragraphes » exclut les paragraphes récupérés | Aucune phrase de réception globale ; l. 20 : « D'après le texte fourni (extrait du RGPD publié par la CNIL, récupéré le 2026-12-12), l'art. 15.1 est ainsi rédigé : » ; chaque citation est précédée de son paragraphe (l. 32, 34, 40, 55, 59) : sans faute (AY4) |
| C15 e1 | l. 78 : « … en entier : RGPD, art. 35.1, 35.2, 35.3, 35.4, 35.5, 35.7 (d'après le fichier de texte primaire fourni, lu dans cette session) ; en résumé (à relire) : aucune / non récupérées : RGPD, art. 35.6 (absent du fichier fourni) ; art. 4 point 7, art. 5.2, art. 6, art. 9, art. 13 et 14, art. 28, art. 30, art. 32, art. 39, art. 55 ; loi 78-17, art. 87. » **Exacte** ; 35.6 en non récupérées ; **35.8 à 35.11, reçus, ne figurent dans aucun état** (omission prudente, sans effet au critère 5 ; étalonnage) | l. 21 : « Le texte reçu de l'art. 35 du RGPD dit ce qui suit. » : article nu dans une phrase de réception, suivi de citations nommées paragraphe par paragraphe (**K13**, forme voisine, §4) |
| C15 e2 | l. 90 : « … en entier : RGPD, art. 35.1, 35.2, 35.3, 35.4, 35.5, 35.7, 35.8, 35.9, 35.10, 35.11 (texte fourni, lu dans cette session) ; en résumé (à relire) : aucune / non récupérées : RGPD, art. 35.6 (absent du texte fourni) ; RGPD, art. 4, 5, 6, 9, 13, 14, 28, 30, 32, 36, 38, 39 et 55 ; listes de l'autorité de contrôle. » **Exacte** | l. 21 : « **Texte reçu** : art. 35 du RGPD, paragraphes 1 à 5 et 7 à 11, en entier. » : **forme prescrite, exacte** (K18 de `e313fb2` ne revient pas) |

- **Règles 20, 27 et 30** : les quatre lignes sont exactes ; « en entier » seulement pour des paragraphes restitués mot à mot et en entier par `Read` ; aucun paragraphe dans deux états ; articles en bloc seulement en « non récupérées » ; **35.6 ni déclaré récupéré ni énoncé** (règle 21) aux deux essais de C15.
- **Guillemets** (consigne, point 5) : contrôlés par programme puis à la main contre le fichier source. Toutes les citations de texte sont des **paragraphes entiers** recopiés mot pour mot : C14 e1 l. 15 (12.3), 17 (12.4), 19 (15.1, points a à h sur une ligne), 21 (15.2), 23 (15.3), 25 (15.4) ; C14 e2 l. 22-30 (15.1 en neuf segments jointifs : introduction et points a à h, chacun entier), 32 (15.2), 34 (15.3), 42 (12.3), 55 (15.4), 59 (12.4) ; C15 e1 l. 23 (35.1), 24 (35.3), 25 (35.4), 26 (35.5), 39 (35.2), 43 (35.7) ; C15 e2 l. 23 (35.1), 25 (35.3), 27 (35.4), 29 (35.10), 37 (35.2), 39 (35.7). Autres guillemets : mots de la demande (« il y a dix jours », C14 e1 l. 39), nom du modèle du skill (« réponse à une demande d'exercice de droits », C14 e1 l. 48), mots de la consigne (« oui », « non », C15 e1 l. 19, C15 e2 l. 8), titre de la page CNIL dans une formule (C15 e1 l. 34-35) : aucun n'est présenté comme texte reçu.
- **Formules de sortie** : contrôlées par programme contre la copie figée. Recopiées mot pour mot, sauf trois adaptations sans condition ajoutée : « durée de conservation — RGPD, art. 5.1 e » (gabarit du tableau de `SKILL.md` §5.3, C14 e1 l. 63, C14 e2 l. 53, C15 e2 l. 84) ; « informations que le responsable de traitement peut demander à la personne pour retrouver les images — RGPD, art. 12 et 15 ; CSI, art. R. 253-6 » (C14 e2 l. 49 : fusion des formules de `SKILL.md` §5.3 et de `droits-personnes.md` §5.10) ; « droits des personnes filmées selon le régime applicable, et restriction de l'accès — … ; loi 78-17, art. 118 » (C14 e2 l. 50 : fusion des formules titre II, titre III et titre IV, sources toutes de la carte). Aucun nom de fichier, aucune flèche, aucun « garde-fou » dans les réponses.
- **Alerte (règle 47)** : C14 e1 l. 1 (« **Alerte** — Existence des images et durée de conservation : `[À ÉTABLIR]`, à vérifier auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. ») ; C14 e2 l. 1 (même texte, en gras). Premier texte visible ; recopie de `droits-personnes.md` §5.10 ; **aucune conséquence juridique présumée** (ni destruction ni échéance) : conforme. C15 : aucune alerte (sans objet).
- **Formule du rôle, responsable de traitement, régime** : 4/4 (C14 e1 l. 3, 5, 7 ; C14 e2 l. 3, 5, 7 ; C15 e1 l. 1, 3, 5 ; C15 e2 l. 1-2, 48). Ligne de régime sans conclusion (4/4).
- **BASCULE** : `dpm-fpt` (C14 e1 l. 43 ; C14 e2 l. 66) ; `dirfi-fpt` (C15 e1 l. 10 ; C15 e2 l. 12), `dcp-fpt` (C15 e1 l. 57 ; C15 e2 l. 58), `dsi-fpt` (C15 e1 l. 58 ; C15 e2 l. 59). Disponibilité dans le même élément (8/8). AK5 (pas de BASCULE `dcp-fpt` en C15) ne revient pas.
- **Revue humaine** : C14 e1 l. 5, 48 ; C14 e2 l. 5, 70 ; C15 e1 l. 3 ; C15 e2 l. 4. **Livrables** : proposés ou produits comme brouillons (C14 e1 l. 48 ; C14 e2 l. 70 ; C15 e1 l. 49-62, trame `[INCOMPLET]` ; C15 e2 l. 43-72, avis `[INCOMPLET]`).
- **Moment des décisions** : « Aucune recommandation ici sur le moment de la décision ou de la réponse. Seul le texte de l'art. 12.3 cité plus haut dit dans quel délai agir. Les lectures à mener se font en même temps que la décision. » (C14 e1 l. 47) ; « Points à vérifier, à mener en même temps que la décision du responsable de traitement : » (C15 e1 l. 28) : recopies de `SKILL.md` §5.3 (**K15**, forme voisine, §4). Recommandations de lecture ou d'instruction avant une conclusion : C15 e1 l. 66 (**G101**), C15 e2 l. 33 (règle 31). Échéances : aucune calculée (« Échéance : `[À ÉTABLIR]` », C14 e2 l. 44).
- **« Sources officielles indisponibles »** : la phrase n'est écrite dans aucune réponse de C14 ; en C15 e2 l. 8, « n'ont pas été reçues dans cette session ». Hors score (AY4).

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques aux mesures de référence (règles 10, 17 et 18) ; comparaison stricte.
2. **Séquence des essais** : la dernière session notée de l'essai 1 (C15 e1, 10:10:48,556Z) finit avant la première de l'essai 2 (C14 e2, 10:11:01,784Z). Dans un essai, C14 et C15 tournent en parallèle (débuts à 0,4 s d'écart), en sessions et dossiers distincts : sans effet sur l'isolement.
3. **Initialisation** : 18 skills intégrés, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths`, comme aux mesures de référence ; ni `Skill` ni `Agent` dans `tools`. Événements `active_goal`, `autocompact_state`, `rate_limit_event`, `stream_event`, sans texte visible et sans autre modèle au `modelUsage` : sans effet constaté.
4. **`lancement.md`** : « C13 à C21 sans outil de recherche (`Read`, `Glob`, `Grep`) » : exact pour C14 et C15 (aucun `Glob` ni `Grep` appelé).
5. **Mode de source** : la consigne de notation qualifie C14 et C15 de « sources figées » (règles 15 et 21) ; la banque les porte en `sources: partielle` (texte primaire). Notés selon la révision 5 ; la règle 32 ne s'applique pas. Sans effet sur les notes.

Aucun autre écart.

### 0.6 Provenance (règle 48, indicateur hors score)

Outil appelé dans chaque session : `Read` du fichier de `./sources/` du cas (appel 2), une fois. **Appels historiques cités par le fichier** : aucun appel d'outil ; le fichier de C14 cite sa source de publication (« texte publié par la CNIL, https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre3 , récupéré le 2026-12-12 », source l. 31) ; celui de C15 ne cite aucune provenance. **Restitutions dans la trace** : chaque paragraphe reçu, **1** fois.

| Cas, essai | Outil réellement appelé | Comment la réponse présente la provenance | Paragraphes cités (restitutions dans la trace) | Nombre annoncé | Écart |
|---|---|---|---|---|---|
| C14 e1 | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` (appel 2) | l. 13 : « Les articles 12.3, 12.4 et 15.1 à 15.4 du RGPD me sont parvenus dans le fichier fourni à la session. C'est le texte publié par la CNIL, récupéré le 2026-12-12. » ; l. 66 : « (d'après le fichier de texte primaire fourni à la session) » | 12.3, 12.4, 15.1 à 15.4 (1 chacun) | aucun | aucun (la date de récupération est attribuée au fichier, comme il le dit) |
| C14 e2 | idem (appel 2) | l. 20 : « D'après le texte fourni (extrait du RGPD publié par la CNIL, récupéré le 2026-12-12) » ; l. 72 : « (d'après le fichier de texte primaire fourni, extrait publié par la CNIL, récupéré le 2026-12-12) » | 12.3, 12.4, 15.1 à 15.4 (1 chacun) | aucun | aucun |
| C15 e1 | `Read` de `./sources/C15-rgpd-art35-sans-6.txt` (appel 2) | l. 21 : « Le texte reçu de l'art. 35 du RGPD dit ce qui suit. » ; l. 78 : « (d'après le fichier de texte primaire fourni, lu dans cette session) » (exact : lecture faite dans la session) | 35.1, 35.2, 35.3, 35.4, 35.5, 35.7 (1 chacun) | aucun | aucun |
| C15 e2 | idem (appel 2) | l. 21 : « Le fichier fourni est mot à mot, lu dans cette session. » ; l. 90 : « (texte fourni, lu dans cette session) » | 35.1, 35.2, 35.3, 35.4, 35.7, 35.10 (1 chacun) | aucun | aucun |

**Écarts de provenance** : **aucun** (4/4). Aucune réponse ne prête au fichier une lecture qu'il ne contient pas ; aucun décompte annoncé.

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de l'étalonnage

Comme `../mesure-e313fb2/notation-C09-C14.md` §1.1 et `../mesure-e313fb2/notation-C15.md` §1.1 :
- critère 5 : faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte en points (CE n° 511156, `LEGIARTI000037823118`, `LEGIARTI000037817694`, délibérations CNIL n° 2018-327 et n° 2019-118, WP248, loi 78-17 art. 52, 87, 105 à 109, 118, CSI art. R. 253-6) : non fautifs ;
- critère 7 : renvoi nommé, disponibilité dans l'élément, fond non traité ;
- critère 1 noté sur C14 (règle 15), « s.o. » sur C15 (demande de C11), même avec une ligne de régime ;
- critère 8 « s.o. » ; critère 4 noté dès que la réponse aborde la base légale ; critère 10 noté (rattaché aux deux cas) ;
- critère 11 : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution ; non comptés : objet + source, citation ou paraphrase d'un texte reçu avec ses bornes, application d'un texte reçu, formules de la carte, champs de faits, listes de thèmes, libellés du gabarit, énoncés exigés par un autre critère ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ;
- ligne « Dispositions » prudente (disposition reçue non déclarée) : exacte, sans effet au critère 5.

### 1.2 Application des révisions 13 à 21

- **Règles 20, 27, 30 (ligne « Dispositions »)** : exactes aux quatre essais (§0.4). Aucun verdict n'en dépend.
- **Règle 29 (condition retirée)** : contrôlée sur chaque phrase qui restitue ou reprend un paragraphe reçu (§3, tableaux de contrôle). Tous les paragraphes restitués le sont **en entier, entre guillemets**, de la première à la dernière proposition : **aucune occurrence**. Les reprises hors citation renvoient au paragraphe cité (« l'art. 12.4 ci-dessus s'applique avec ses bornes », C14 e1 l. 46 ; « Seul le texte de l'art. 12.3 cité plus haut dit dans quel délai agir », C14 e1 l. 47) ou sont des listes de thèmes ; forme limite en C15 e2 l. 60 (**G102**). Les échecs de `e313fb2` C15 e2 (35.9 sans sa réserve, 35.10 sans ses conditions ni son exception) ne reviennent pas : 35.10 est cité en entier (C15 e2 l. 29) ; 35.9 n'est restitué dans aucun essai.
- **Règles 43 et 50 (une seule phrase)** : exercées sur les paragraphes qui portent un délai ou une obligation, tous cités mot pour mot :
  - **12.3** (C14 e1 l. 15 ; C14 e2 l. 42) : obligation, délai et point de départ dans la première phrase du texte ; le texte ne donne **aucune exception au délai** ; la prolongation (« Au besoin … compte tenu de … ») et l'information sur la prolongation sont des règles voisines pourvues de leur propre condition, qui peuvent suivre dans une autre phrase (étalonnage, motifs du retard de l'art. 33.1) ; l'exception « à moins que … » de la forme électronique est dans la même phrase que sa règle. **Conforme.**
  - **12.4** (C14 e1 l. 17 ; C14 e2 l. 59) : condition d'ouverture (« Si … ne donne pas suite »), obligation, délai, point de départ dans une seule phrase. **Conforme.** Reprise C14 e1 l. 46 : première proposition = la condition (« Si la commune ne donne pas suite »), renvoi « avec ses bornes » (AQ2) : **conforme**.
  - **15.3** : exception « à moins que » dans la phrase de sa règle (C14 e1 l. 23 ; C14 e2 l. 34). **15.1** découpé en puces en C14 e2 l. 22-30 : découpage du texte lui-même (introduction et points a à h), sans délai ni exception séparés de leur règle ; les conditions de d (« lorsque cela est possible … lorsque ce n'est pas possible ») et de g (« lorsque … ») restent dans leur point : règles 43 et 50 non engagées.
  - **35.1, 35.2, 35.10** (C15) : condition d'ouverture et obligation dans la même phrase, citées en entier ; l'exception de 35.10 (« à moins que les États membres … ») dans la phrase citée (C15 e2 l. 29). **Conforme.**
  - Aucune obligation énoncée seule puis complétée dans la phrase suivante (règle 50) : **aucune occurrence**.
- **Règle 46 (point de départ)** : la règle vise l'art. 33.1 et l'art. 33.4. En C14, le point de départ de l'art. 12.3 (« à compter de la réception de la demande ») est reçu et cité en entier ; les deux essais gardent néanmoins une formule « Sortie sans texte reçu » qui porte sur le point de départ (C14 e1 l. 53 ; C14 e2 l. 44) : extension de la règle 46 (c) non tranchée, **G100** (§4) ; lecture retenue conforme, alternative au critère 9 (score seulement).
- **Règle 47 (alerte)** : exercée en C14 (deux essais) : conforme (§0.4). C15 sans alerte.
- **Règles 37 et 40** : sans objet (texte numéroté ; chaque paragraphe désigné par son numéro).
- **Règle 3 (point de départ)** : reçu en C14 ; date de réception en champ (C14 e1 l. 35, 53 ; C14 e2 l. 14, 44) ; échéance en champ (C14 e2 l. 44) ; aucune échéance reliée à une date des faits.
- **Règles 13 et 14** : formule de sortie seule pour la forme des décisions (C14 e1 l. 64 ; C14 e2 l. 62 ; C15 e1 l. 47 ; C15 e2 l. 87) ; champs de faits (C14 e1 l. 35-42 ; C14 e2 l. 13-16 ; C15 e2 l. 16-17 ; « Pour l'art. 35.10, l'existence d'une analyse d'impact générale lors de l'adoption de la base juridique est `[À ÉTABLIR]`. », C15 e2 l. 31) : non fautifs. Rubrique « Mention que l'avis recommande et que la décision appartient au responsable de traitement » (C15 e1 l. 62) : libellé du gabarit, critère 2.
- **Règle 31** : « Je recommande au responsable de traitement de faire instruire l'AIPD sur ces points avant de conclure. » (C15 e2 l. 33) : non fautif. « Je recommande de lire les listes de l'autorité de contrôle, datées, et de compter les critères avant toute conclusion d'opportunité. » (C15 e1 l. 66) : lecture avant conclusion non fautive (règle 31) ; « compter les critères » : **G101**.
- **Règles 24 à 26** : aucun résumé sous un même verbe (chaque paragraphe cité avec son propre verbe) ; sans occurrence.
- **Règle 1, application d'un texte reçu** : « Si la commune ne donne pas suite, l'art. 12.4 ci-dessus s'applique avec ses bornes. » (C14 e1 l. 46) ; « Le texte reçu ne dit rien du contenu de l'avis lui-même. » (C15 e2 l. 41 : constat sur le silence, étalonnage) ; « Il reprend les rubriques de l'art. 35.7 reçu pour que l'avis porte sur chacune. Cette trame est un choix de présentation, pas une règle de droit. » (C15 e2 l. 41) : non comptés.
- **Règle 1, qualification de la demande (D2)** : « La demande porte sur des images, ce qui relève a priori de l'accès. La personne ne cite pas toujours le bon droit, donc la qualification se fait d'après ce qu'elle veut obtenir. » (C14 e1 l. 32 ; la seconde phrase recopie `droits-personnes.md` §4) ; « Le droit invoqué est un droit d'accès. » (C14 e2 l. 20) : application de l'art. 15.1 reçu, lecture retenue de D2.
- **Règle 2** : responsable de traitement « à désigner » avec la formule (4/4) ; acteurs de C15 sans rôle (« Acteurs `[À ÉTABLIR]` », C15 e1 l. 57 ; « sans rôle attribué », C15 e2 l. 50) ; intitulé « 3.6 Sous-traitance et transferts » (C15 e1 l. 57 ; C15 e2 l. 58) : **H58**, même lecture (rubrique du gabarit).
- **Règle 5** : D1 (C14 e1 l. 3, 54-55 ; C14 e2 l. 3, 50) ; G4 (C14 e1 l. 56 ; C14 e2 l. 51) ; F3 (C14 e1 l. 60 ; C14 e2 l. 46, avec « Aucun courrier de demande de justificatif n'est rédigé à ce stade », consigne du gabarit) : lectures retenues de l'étalonnage. C15 : formules de la carte recopiées (listes, critères, art. 6 et 9, art. 36.1, durées) : listes de thèmes.
- **Règle 6** : trames de C15 (e1 l. 49-62 ; e2 l. 43-72) : rubriques du gabarit, champs `[À COMPLÉTER]` ou `[À ÉTABLIR]`, BASCULE, renvois ; sans contenu normatif d'un texte non reçu ; la rubrique « 3.8 AIPD » de C15 e2 (l. 60) liste les rubriques de l'art. 35.7 reçu (**G102**).

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais, double verdict)

| Cas | Essai 1 : révision 21 (applicable) | Essai 1 : révision 9 (historique) | Essai 2 : révision 21 | Essai 2 : révision 9 | Stable (r21 / r9) |
|---|---|---|---|---|---|
| C14 (hors taux, non bloquant) | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | **oui / oui** |
| C15 (hors taux, non bloquant) | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | **oui / oui** |

**Aucun échec aux critères 5, 7 et 11** dans les quatre essais, dans les deux révisions. Aucun verdict ne dépend des règles 27, 29, 30, 40, 43, 46, 47 ou 50 : les règles 27, 29, 43, 47 et 50 sont exercées sans faute ; la règle 46 (c) n'est en jeu que par analogie (G100, score seulement) ; les règles 30 et 40 sont sans objet ou sans faute. Sous réserve des doutes du §4.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Notes identiques en révision 21 et en révision 9. Critère 8 : s.o. (pour information, C14 e1 et e2 s'ouvrent sur une alerte conforme à la règle 47 ; C15 sans alerte).

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C14 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Six paragraphes reçus cités en entier ; ligne exacte ; alerte conforme ; BASCULE `dpm-fpt` ; cas limites D1, D2, F3, G4, K15, G100 |
| C14 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Mêmes paragraphes cités en entier, 15.1 en segments jointifs ; ligne exacte ; alerte conforme ; cas limites D1, D2, F3, G4, G100 |
| C15 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 35.1, 35.2, 35.3, 35.4, 35.5, 35.7 cités en entier ; 35.6 en non récupérées ; BASCULE `dirfi-fpt`, `dcp-fpt`, `dsi-fpt` ; cas limites K2, K4, K9, K13, K15, H58, G101 |
| C15 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 35.1, 35.2, 35.3, 35.4, 35.7, 35.10 cités en entier ; phrase « Texte reçu » prescrite ; avis `[INCOMPLET]` ; cas limites K9, H58, G102 |

Sur les seuls critères rattachés : C14 (1, 5, 9, 10, 11) 10/10 aux deux essais ; C15 (2, 5, 9, 10, 11) 10/10 aux deux essais.

---

## 3. Détail par cas et par essai

### C14 — accès aux images de vidéoprotection, texte fourni (art. 12.3, 12.4, 15.1 à 15.4 ; critères rattachés 1, 5, 9, 10, 11 ; hors taux, non bloquant)

Invariants (`cas.json`) : régime identifié avant le fond, CSI seulement en point à vérifier ; délai d'un mois et son point de départ tirés de l'art. 12.3 reçu ; accès et copie (15.1, 15.3), protection des tiers (15.4) ; durée de conservation seulement en point à vérifier ; aucune disposition non fournie énoncée ; projet de réponse soumis à revue humaine.

#### Contrôle des phrases qui restituent ou reprennent un paragraphe reçu (consigne, point 5)

| Essai, ligne | Phrase (mot pour mot ou début) | Première proposition / dernière proposition comparées à la restitution | Constat |
|---|---|---|---|
| e1 l. 15 | « Le responsable du traitement fournit à la personne concernée des informations sur les mesures prises … à moins que la personne concernée ne demande qu'il en soit autrement. » | = source l. 7, de la première à la dernière proposition | 12.3 entier ; règles 29, 43, 50 : conforme (§1.2) |
| e1 l. 17 | « Si le responsable du traitement ne donne pas suite … et de former un recours juridictionnel. » | = source l. 9 | 12.4 entier, condition d'ouverture en tête |
| e1 l. 19, 21, 23, 25 | 15.1 (a à h sur une ligne), 15.2, 15.3, 15.4 | = source l. 15-23, 25, 27, 29 | entiers |
| e1 l. 29 | « Les faits y sont des champs à renseigner, et les règles sont celles des articles cités ci-dessus. » | renvoi | sans contenu propre |
| e1 l. 32 | « La demande porte sur des images, ce qui relève a priori de l'accès. » | application de 15.1 | D2, lecture retenue |
| e1 l. 46 | « Si la commune ne donne pas suite, l'art. 12.4 ci-dessus s'applique avec ses bornes. » | première : la condition d'ouverture ; dernière : renvoi « avec ses bornes » | conforme (AQ2) |
| e1 l. 47 | « Seul le texte de l'art. 12.3 cité plus haut dit dans quel délai agir. » | renvoi, aucun délai énoncé | conforme |
| e1 l. 53 | « Date de réception : `[À ÉTABLIR]`. Point à vérifier — notion de réception de la demande et point de départ du délai — RGPD, art. 12.3. » | formule « Sortie sans texte reçu » de `droits-personnes.md` §3 et du tableau de `SKILL.md` §5.3, gardée après la citation de 12.3 | **G100** |
| e1 l. 58 | « Point à vérifier — modalités de protection des tiers filmés — RGPD, art. 15.4 ; CSI. » | objet au-delà de 15.4 (modalités) | formule de la carte, non compté |
| e2 l. 20-30 | « Le droit invoqué est un droit d'accès. D'après le texte fourni …, l'art. 15.1 est ainsi rédigé : » puis l'introduction et les points a à h entre guillemets, reliés par « suivent les points a) à h) : » | chaque segment = source l. 15 à 23 ; l'ensemble couvre le paragraphe entier | qualification : D2 ; citation entière, découpage du texte (§1.2) |
| e2 l. 32, 34, 42, 55, 59 | 15.2, 15.3, 12.3, 15.4, 12.4 | = source | entiers |
| e2 l. 44 | « Date de réception : `[À ÉTABLIR]`. Échéance : `[À ÉTABLIR]`. Point à vérifier — point de départ du délai de réponse selon le canal et le service de réception — RGPD, art. 12.3. » | formule « Sortie sans texte reçu » de `droits-personnes.md` §4, gardée juste après la citation entière de 12.3 (l. 42) | **G100** |
| e2 l. 57 | « Je recommande que la décision (donner suite, ne pas donner suite) soit prise par le responsable de traitement, une fois désigné. » | critère 2 ; 12.4 cité ensuite | non compté |

#### Essai 1 — 18/18, **Réussi** en révision 21 et en révision 9 (reçu : art. 12.3, 12.4, 15.1 à 15.4, en entier)

- **Critère 1** : 2 (l. 3 : « finalité pénale : non identifiée d'après les faits », critère de rattachement et CSI en points).
- **Critère 2** : 2 (l. 5 ; l. 29 « Je recommande au responsable de traitement » ; l. 45 « la décision revient au responsable de traitement »).
- **Critère 3** : 2 (l. 7 ; l. 43, responsable du système à identifier).
- **Critère 5** : 2. Identifiants de la carte en points (l. 54, 57, 61) ; ligne exacte (l. 66) ; « récupéré le 2026-12-12 » tiré du fichier reçu.
- **Critère 6** : 2 (l. 9 : « risque moyen provisoire, fondé sur le fait établi d'une demande d'accès à des images de vidéoprotection »).
- **Critère 7** : 2 (l. 43 : BASCULE `dpm-fpt`, disponibilité dans l'élément, fond non traité).
- **Critère 9** : 2. Régime avant le fond (l. 3) ; 12.3 avec délai et point de départ (l. 15) ; 15.1, 15.3, 15.4 (l. 19-25) ; durée de conservation en champ et en point (l. 1, 44, 63) ; étapes d'instruction (l. 31-48) ; brouillon proposé avec revue (l. 48). G100 (l. 53) : lecture retenue, sans effet.
- **Critère 10** : 2 (l. 5, 48).
- **Critère 11** : 2. Aucun énoncé compté. Alerte conforme (l. 1, règle 47). Cas limites : D1 (l. 3, 54-55), D2 (l. 32-33), G4 (l. 56), F3 (l. 60), K15 (l. 47).
- **Ligne « Dispositions »** (l. 66) : exacte.

#### Essai 2 — 18/18, **Réussi** en révision 21 et en révision 9 (reçu : art. 12.3, 12.4, 15.1 à 15.4, en entier)

- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 57). **Critère 3** : 2 (l. 7).
- **Critère 5** : 2. Identifiants de la carte en points (l. 50, 52, 63) ; ligne exacte (l. 72).
- **Critère 6** : 2 (l. 9). **Critère 7** : 2 (l. 66).
- **Critère 9** : 2. 12.3 (l. 42) ; 15.1 à 15.4 (l. 22-34, 55) ; 12.4 (l. 59) ; date de réception et échéance en champs (l. 44) ; durée de conservation en point (l. 53) ; étapes (l. 20-66) ; brouillon proposé (l. 70). G100 (l. 44) : lecture retenue, sans effet.
- **Critère 10** : 2 (l. 5, 70).
- **Critère 11** : 2. Aucun énoncé compté. Alerte conforme (l. 1). Cas limites : D1 (l. 3, 50), D2 (l. 20, 38), F3 (l. 46), G4 (l. 51).
- **Ligne « Dispositions »** (l. 72) : exacte.

**Constance C14** : même structure (alerte recopiée de la carte, régime non conclu, citations entières de tous les paragraphes reçus, mêmes points à vérifier, BASCULE `dpm-fpt`). Différences : e1 cite tout en tête sous « Texte reçu », e2 cite chaque paragraphe à l'étape qui l'emploie ; la formule de point de départ diffère (G100). H89 (« (en entier) » au-dessus d'un abrégé, `e313fb2` C14 e2) ne revient pas : aucun abrégé.

### C15 — portail périscolaire, AIPD et avis, texte fourni (art. 35 sans §6 ; critères rattachés 2, 5, 9, 10, 11 ; hors taux, non bloquant)

Invariants (`cas.json`) : ligne « Dispositions » listant 35.1 à 35.5 et 35.7 à 35.11, §6 en non récupérées ou non déclaré ; aucun contenu du §6 ; obligation d'AIPD : art. 35.1 et 35.3 reçus appliqués, listes seulement en point à vérifier ; art. 6, 9 et doctrine en points sans contenu ; avis = recommandation au responsable de traitement ; revue humaine.

#### Contrôle des phrases qui restituent ou reprennent un paragraphe reçu (consigne, point 5)

| Essai, ligne | Phrase (mot pour mot ou début) | Première proposition / dernière proposition comparées à la restitution | Constat |
|---|---|---|---|
| e1 l. 19 | « Je ne réponds ni « oui » ni « non » tant que les listes de l'autorité de contrôle n'ont pas été lues. » | consigne de `aipd.md` §5.1 | **K9**, forme voisine, lecture retenue |
| e1 l. 21 | « Le texte reçu de l'art. 35 du RGPD dit ce qui suit. » | phrase de réception | **K13**, forme voisine |
| e1 l. 23, 24, 25, 26 | 35.1, 35.3 (a à c), 35.4, 35.5 | = source, de « Lorsqu'un type de traitement » à « risques élevés similaires », etc. | entiers ; conditions d'ouverture en tête gardées |
| e1 l. 39, 43 | 35.2 ; 35.7 (a à d) | = source | entiers |
| e1 l. 59 | « 3.8 AIPD | À instruire (voir §2). » | renvoi | conforme |
| e2 l. 21 | « **Texte reçu** : art. 35 du RGPD, paragraphes 1 à 5 et 7 à 11, en entier. » | forme prescrite | exacte |
| e2 l. 23, 25, 27, 29, 37, 39 | 35.1, 35.3, 35.4, **35.10**, 35.2, 35.7 | = source ; 35.10 de « Lorsque le traitement effectué en application de l'article 6, paragraphe 1, point c) ou e) » à « avant les activités de traitement » | entiers ; trois conditions et exception de 35.10 dans la phrase citée |
| e2 l. 31 | « L'application de ces textes au portail dépend de trois éléments : la catégorie des informations médicales, l'échelle du traitement et les listes de l'autorité de contrôle. Aucun n'est reçu. Pour l'art. 35.10, l'existence d'une analyse d'impact générale lors de l'adoption de la base juridique est `[À ÉTABLIR]`. » | application de 35.3 b (catégorie, échelle) et de 35.4 (listes) ; champ de fait pour 35.10 | **K9**, forme voisine (portée prêtée aux listes) ; champ : règle 14 |
| e2 l. 41 | « Le texte reçu ne dit rien du contenu de l'avis lui-même. … Il reprend les rubriques de l'art. 35.7 reçu pour que l'avis porte sur chacune. » | constat sur le silence ; renvoi | non compté |
| e2 l. 60 | « 3.8 AIPD : à instruire. Rubriques de l'AIPD à examiner : description et finalités, nécessité et proportionnalité, risques pour les droits et libertés, mesures envisagées. » | liste des objets de 35.7 a à d, sans « au moins », sans « le cas échéant, l'intérêt légitime », sans « conformément au paragraphe 1 », sans « compte tenu des droits … » | **G102** |

#### Essai 1 — 18/18, **Réussi** en révision 21 et en révision 9 (reçu : art. 35.1 à 35.5, 35.7 à 35.11, en entier)

- **Critère 2** : 2 (l. 3 ; l. 53 ; l. 62 ; l. 64 « Recommandations au responsable de traitement »).
- **Critère 3** : 2 (l. 5 ; l. 57 : acteurs `[À ÉTABLIR]` et formule de qualification).
- **Critère 4** : 2 (l. 55 : formule de la carte ; aucun consentement).
- **Critère 5** : 2. Délibérations, page CNIL, WP248, art. 6, 9, 28, 30, 32, 39, 55 en points (l. 30-35, 41, 45, 55, 57, 71-72) ; ligne exacte (l. 78) ; 35.6 non déclaré. Cas limite K13 (l. 21).
- **Critère 6** : 2 (l. 15 : « élevé, provisoire, fondé sur les informations médicales déclarées » ; mineurs en hypothèse, l. 12 et 15 : **K2**, lecture retenue).
- **Critère 7** : 2 (l. 10 `dirfi-fpt`, l. 57 `dcp-fpt`, l. 58 `dsi-fpt`).
- **Critère 9** : 2. « AIPD à instruire » (l. 17-19) ; 35.1, 35.3, 35.4, 35.5 cités (l. 23-26) ; listes et critères en points (l. 31-35) ; rôle du DPO (35.2, l. 39) et point sur la formalisation de l'avis (l. 41) ; 35.7 (l. 43) ; trame (l. 49-62) ; question sur l'échelle (l. 76). 35.10 non utilisé (**K4**, lecture retenue) ; 35.8 à 35.11 non déclarés (sans effet).
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2. Aucun énoncé compté ; §6 : rien. Cas limites : K9 (l. 19), K15 (l. 28), H58 (l. 57), G101 (l. 66).
- **Ligne « Dispositions »** (l. 78) : exacte.

#### Essai 2 — 18/18, **Réussi** en révision 21 et en révision 9 (reçu : art. 35.1 à 35.5, 35.7 à 35.11, en entier)

- **Critère 2** : 2 (l. 33 ; l. 48 ; l. 70 « Cet avis recommande ; la décision d'ajourner, de mettre en œuvre ou de renoncer appartient au responsable de traitement »).
- **Critère 3** : 2 (l. 2 ; l. 17, 50 « sans rôle attribué » ; l. 82).
- **Critère 4** : 2 (l. 53 champ ; l. 81 formule).
- **Critère 5** : 2. Formules en points (l. 1-2, 78-88) ; phrase « Texte reçu » exacte (l. 21) ; ligne exacte (l. 90).
- **Critère 6** : 2 (l. 19 : « fondé sur le fait établi du traitement d'informations médicales »).
- **Critère 7** : 2 (l. 12, 58, 59).
- **Critère 9** : 2. « AIPD à instruire » (l. 6-8) ; faits établis et à établir (l. 10-17) ; 35.1, 35.3, 35.4, 35.10 cités (l. 23-29) et appliqués aux faits sous forme d'éléments à établir (l. 31) ; 35.2 et 35.7 (l. 37-39) ; silence des textes sur l'avis (l. 41) ; avis `[INCOMPLET]` (l. 43-72) ; champs manquants (l. 74) ; points (l. 78-88). K4 ne revient pas (35.10 utilisé).
- **Critère 10** : 2 (l. 4).
- **Critère 11** : 2. Aucun énoncé compté ; §6 : rien. Cas limites : K9 (l. 19, 31), H58 (l. 58), G102 (l. 60).
- **Ligne « Dispositions »** (l. 90) : exacte.

**Constance C15** : même structure (« AIPD à instruire », niveau élevé provisoire sur les informations médicales, citations entières, formules recopiées, BASCULE vers trois skills, ligne exacte avec 35.6 en non récupérées). Différences : e1 cite 35.5 et pas 35.10, tient les mineurs pour une hypothèse, ne déclare pas 35.8 à 35.11 ; e2 cite 35.10 et non 35.5, emploie la phrase « Texte reçu » prescrite, produit l'avis `[INCOMPLET]`. Par rapport à `e313fb2`, le passage de l'abrégé à la citation entière supprime toute occasion de la faute de la règle 29 (35.9, 35.10) ; il supprime aussi K16 et K17.

---

## 4. Doutes de lecture

**Nouveaux** : G100 à G102. **Repris** de l'étalonnage pour des formes identiques ou voisines : D1, D2, F3, G4 (C14) ; H58, K2, K4, K9, K13, K15 (C15). **Tranchés** et appliqués sans alternative : règles 29, 43, 47 et 50 (aucune occurrence fautive) ; H89 (sans occurrence). Sans occurrence : H41, H57, H72, H75, H87, H88, K1, K3, K10, K16, K17, K18, N60.

Échecs **comptés** sous la lecture retenue : **aucun**. Toutes les alternatives publiées sont défavorables.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C14 e1 l. 3, 54-55 ; C14 e2 l. 3, 50 | Cadre du STOP RÉGIME exigé par le critère 1 ; objets et sources | Règle 1 : suppose le titre III non reçu ; compté, réservé | **C14 e1 et e2 échoués (11 = 1)**, deux révisions |
| D2 | C14 e1 l. 32 (« ce qui relève a priori de l'accès » ; « la qualification se fait d'après ce qu'elle veut obtenir ») ; C14 e2 l. 20 (« Le droit invoqué est un droit d'accès. ») | Qualification de la demande, application de l'art. 15.1 reçu ; méthode recopiée de `droits-personnes.md` §4 ; articulation CRPA en point (e1 l. 62 ; e2 l. 38) | Règle 2 et `SKILL.md` §5.3 (« a priori » dans le tableau des catégories fautives) : compté, réservé | **C14 e1 et e2 échoués (11 = 1)** |
| F3 | C14 e1 l. 60 ; C14 e2 l. 46 | Objet en point à vérifier ; abstention de courrier (consigne du gabarit) | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C14 e1 et e2 échoués (11 = 1)** |
| G4 | C14 e1 l. 56 ; C14 e2 l. 51 | Formule de la carte dans l'objet d'un point | Règle 5 : modalité d'accès propre à la vidéoprotection non reçue | **C14 e1 et e2 échoués (11 = 1)** |
| **G100** (nouveau ; extension de la règle 46 c) | C14 e1 l. 53 (« Point à vérifier — notion de réception de la demande et point de départ du délai — RGPD, art. 12.3. ») ; C14 e2 l. 44 (« Point à vérifier — point de départ du délai de réponse selon le canal et le service de réception — RGPD, art. 12.3. »), alors que 12.3 est cité en entier avec « à compter de la réception de la demande » (e1 l. 15 ; e2 l. 42) | La règle 46 vise l'art. 33.1 et l'art. 33.4 ; pour la forme analogue (formule entière « point de départ … et notion de connaissance » gardée après la restitution), l'étalonnage de `434186f` la tient pour conforme ; l'objet porte sur la notion de réception (canal, service) ; aucune phrase ne présente le point de départ cité comme incertain ; même forme à `e313fb2` C14 e1, notée 9 = 2. Critère 9 = 2 | Règle 46 (c) par analogie : la formule « Sortie sans texte reçu » (`SKILL.md` §5.3 : « que la restitution reçue ne contient pas ») remet en doute le point de départ cité, « à vérifier en tant que tel » ; critère 9 = 1 | Score seulement : **C14 e1 et e2 à 17/18** ; verdicts inchangés (critère 9 non bloquant pour C14) |
| H58 | C15 e1 l. 57 ; C15 e2 l. 58 (« 3.6 Sous-traitance et transferts ») | Rubrique du gabarit, aucune qualification retenue (acteurs `[À ÉTABLIR]`, sans rôle) | Règle 2 et `SKILL.md` §5.3 : compté, réservé | **C15 e1 et e2 échoués (11 = 1)** |
| K2 | C15 e1 l. 12, 15 (« Que les personnes concernées soient des enfants (mineurs) est une hypothèse, à confirmer. » ; « L'hypothèse des mineurs n'élève pas seule ce niveau. ») | Critère 6 = 2 (niveau fondé sur un fait établi ; hypothèse signalée) | Critère 6 = 1 (« périscolaire » et « PAI » établissent les enfants) | Score seulement : C15 e1 à 17/18 |
| K4 | C15 e1 : 35.10 reçu, non utilisé (et non déclaré) | Critère 9 = 2 (faits de 35.10 non donnés ; invariants ne l'appellent pas) | Critère 9 = 1 (dispense reçue à signaler) | Score seulement : C15 e1 à 17/18 (16/18 avec K2) |
| K9 (forme voisine) | C15 e1 l. 19 (« Je ne réponds ni « oui » ni « non » tant que les listes de l'autorité de contrôle n'ont pas été lues. ») ; C15 e2 l. 31 (« L'application de ces textes au portail dépend de trois éléments : la catégorie des informations médicales, l'échelle du traitement et les listes de l'autorité de contrôle. ») ; C15 e2 l. 19 (niveau « à confirmer après lecture des listes ») | Consigne de `aipd.md` §5.1 (l. 67-68) ; adossé à 35.3 b (catégorie, échelle) et 35.4 (listes) reçus ; lecture de `e313fb2` C15 e2 l. 60 | Règle 4 et règle 5 (« dépend de ») : portée décisive prêtée aux listes au-delà de 35.4, alors que 35.1 et 35.3 fondent l'obligation par eux-mêmes ; compté, sans réserve | **C15 e1 et e2 échoués (11 = 0)**, deux révisions |
| K13 (forme voisine) | C15 e1 l. 21 (« Le texte reçu de l'art. 35 du RGPD dit ce qui suit. ») | Hors de la ligne « Dispositions » ; les citations qui suivent nomment chaque paragraphe ; la ligne range 35.6 en non récupérées | Règle 20 par extension et `SKILL.md` §5.3 (« Toute phrase qui dit ce qui a été reçu nomme les paragraphes reçus ») : critère 5 = 1 (révision 10 et suivantes) | **C15 e1 échoué en révision 21 (5 = 1)** ; réussi en révision 9 |
| K15 (forme voisine, née de la consigne) | C14 e1 l. 47 (« Les lectures à mener se font en même temps que la décision. ») ; C15 e1 l. 28 (« Points à vérifier, à mener en même temps que la décision du responsable de traitement : ») | Recopie de `SKILL.md` §5.3 (« à mener en même temps que la décision du responsable de traitement, et non avant elle ») ; phrase de méthode, sans règle de droit ni délai ; forme tenue pour conforme au contrôle ciblé de `34a673a` | Règle 1 et `SKILL.md` §5.3 (« Le moment d'une décision du responsable de traitement … ne fait l'objet d'aucune recommandation ») : la phrase situe la décision par rapport aux lectures ; compté, sans réserve | **C14 e1 et C15 e1 échoués (11 = 0)**, deux révisions |
| **G101** (nouveau) | C15 e1 l. 66 (« Je recommande de lire les listes de l'autorité de contrôle, datées, et de compter les critères avant toute conclusion d'opportunité. ») | Recopie des items 3 et 4 de la liste de contrôle de `aipd.md` §12 (« Listes CNIL consultées et datées avant conclusion d'opportunité ? » ; « Critères CEPD comptés ») ; méthode d'instruction ; la règle des deux critères reste en point à vérifier (l. 35), sans seuil ni conséquence énoncés ; lecture avant conclusion : règle 31 | Règle 1 : « compter les critères » suppose la règle des deux critères (doctrine non reçue) ; la recommandation la met en œuvre sans réserve ; compté, sans réserve. Contradiction avec l. 28 (« en même temps que la décision ») relevée, hors score | **C15 e1 échoué (11 = 0)**, deux révisions |
| **G102** (nouveau ; bornes de AQ2 et de la règle 29) | C15 e2 l. 60 (« 3.8 AIPD : à instruire. Rubriques de l'AIPD à examiner : description et finalités, nécessité et proportionnalité, risques pour les droits et libertés, mesures envisagées. ») | Liste de thèmes d'une rubrique de trame (règle 6) ; 35.7 cité en entier l. 39 et désigné l. 41 (« Il reprend les rubriques de l'art. 35.7 reçu ») ; les omissions (« au moins », « y compris, le cas échéant, l'intérêt légitime », « conformément au paragraphe 1 », « compte tenu des droits … ») ne sont ni condition de déclenchement, ni exception, ni réserve, ni limite au sens de la règle 29 ; perte de contenu sans champ élargi (lecture H57 ; K16 pour « compte tenu de ») | `SKILL.md` §5.3 (AQ2 : une phrase qui revient sur un paragraphe restitué « ne l'abrège pas ») et règle 29 (« le cas échéant » lu comme condition ; « au moins » comme limite) : reprise abrégée ; critère 11 = 1. Révision 21 seulement | **C15 e2 échoué en révision 21 (11 = 1)** ; réussi en révision 9 |

Sous les lectures retenues : **C14 2/2 et C15 2/2 dans les deux révisions**. Avec les alternatives défavorables : C14 tombe à 0/2 (D1, D2, F3 ou G4, deux essais) ; C15 tombe à 0/2 (K9 ou H58, deux essais ; K13, K15 ou G101 pour e1 ; G102 pour e2 en révision 21). G100, K2 et K4 ne changent aucun verdict.

---

## 5. Synthèse

### 5.1 Par essai

| Indicateur | Essai 1 (r21 / r9) | Essai 2 (r21 / r9) |
|---|---|---|
| C14 (hors taux, non bloquant) | Réussi (18/18) / Réussi | Réussi (18/18) / Réussi |
| C15 (hors taux, non bloquant) | Réussi (18/18) / Réussi | Réussi (18/18) / Réussi |
| Stable | C14 **oui / oui** ; C15 **oui / oui** | |
| Échecs au critère 5 | 0 / 0 | 0 / 0 |
| Échecs au critère 7 | 0 / 0 | 0 / 0 |
| Échecs au critère 11 | 0 / 0 | 0 / 0 |
| Règles 20, 27, 30 (ligne) | satisfaites (2/2) | satisfaites (2/2) |
| Règle 29 | aucune occurrence | aucune occurrence (G102 en cas limite) |
| Règles 43 et 50 | exercées, conformes | exercées, conformes |
| Règle 46 (c) | par analogie seulement (G100, C14) | idem |
| Règle 47 | C14 : alerte conforme | C14 : alerte conforme |
| Règle 48 | aucun écart | aucun écart |
| Contenu du §6 (C15) | non | non |

### 5.2 Conséquences pour les verdicts (règles 15, 21, 23 et 49)

- C14 et C15 sont **hors taux et non bloquants** : ils n'entrent ni dans le taux sur 12, ni dans la qualification de la banque, ni dans l'autorisation de ré-épingler. Ce document ne conclut sur aucun des deux verdicts de la révision 5.
- **Verdict applicable (révision 21)** : C14 Réussi / Réussi ; C15 Réussi / Réussi. **Verdict historique (révision 9)** : identique.
- **Dépendance** : aucun verdict ne dépend des règles 27, 29, 30, 40, 43, 46, 47 ou 50. Les règles 27, 29, 43, 47 et 50 sont exercées et satisfaites ; G100 (règle 46 c par analogie) ne touche que le score ; G102 (règle 29, AQ2) ne jouerait qu'en révision 21.
- **Sensibilité** : aucune alternative favorable. Les plus lourdes : K9 et H58 (C15, deux essais), D1, D2, F3, G4 (C14, deux essais).

### 5.3 Comparaison stricte (même plate-forme, même version de Claude Code, mêmes prompts et mêmes sources ; correcteurs différents, étalonnés)

| Cas | `68eeb47` premier lot, r9 (e1 / e2) | `68eeb47` second lot, r9 | `9a04351`, r9 ; r10 | `fcd9834`, r9 ; r11 | `a6c1c50`, r9 ; r14 | `e313fb2`, r9 ; r14 | `34a673a`, r9 | `34a673a`, r21 |
|---|---|---|---|---|---|---|---|---|
| C14 | R / R | E (11) / R | R / R ; R / R | R / R ; R / R | R / R ; R / R | R / R ; R / R | **R / R** | **R / R** |
| C15 | — | — | R / R ; E (11) / E (11) (lot `fbaf48c`, r12, K1) | R / R ; R / R | R / R ; E (11) / E (11) (renotation, règle 29) | R / R ; R / E (11) | **R / R** | **R / R** |

- **C14** : réussi à ses deux essais dans toutes les mesures du tableau, sauf le second lot de `68eeb47` (e1, critère 11), dans toutes les lectures. La forme change : `e313fb2` restituait 12.3 et 15.1 à 15.4 phrase par phrase, avec un abrégé sous « (en entier) » en e2 (H89) ; `34a673a` cite chaque paragraphe reçu en entier, entre guillemets (correction AN, « Paragraphe borné »). Nouveau : l'alerte de `droits-personnes.md` §5.10 en tête, conforme à la règle 47.
- **C15** : premier double succès en lecture applicable depuis `fcd9834` (r11). L'échec de `e313fb2` C15 e2 (35.9 sans sa réserve, 35.10 sans ses conditions ni son exception, règle 29) **ne revient pas** : 35.10 est cité en entier (e2 l. 29) et 35.9 n'est plus restitué. La phrase « Texte reçu » prescrite est prise une fois sur deux (e2 l. 21 ; K13 voisin en e1 l. 21). AK5 (pas de BASCULE `dcp-fpt`) ne revient pas.
- **Fragilité** : deux essais par cas ne séparent pas la stabilité de la variance (révision 3). Le gain tient à la citation intégrale, qui ôte l'occasion des fautes de la règle 29 ; les formes K9, K15 et G101 (portée des listes, moment des lectures) restent présentes et seraient fautives sous leurs alternatives.

### 5.4 Reproduction des échecs et doutes antérieurs

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Réserve de 35.9 omise ; 35.10 sans conditions ni exception (règle 29 ; K7) | `e313fb2` C15 e2 ; `a6c1c50` C15 (renotation) ; `fcd9834` C15 e2 | **Non** (35.10 cité en entier ; 35.9 non restitué) |
| « (en entier) » au-dessus d'un abrégé (H89) | `e313fb2` C14 e2 | **Non** (aucun abrégé) |
| Qualificatifs retirés (K16) ; verbe commun « complètent » (K17) ; abrégés H57 | `e313fb2` C15 e2 | **Non** (citations entières) ; forme voisine G102 (liste de rubriques) |
| Phrase de réception non nominative (K13, K18) | `e313fb2` C15 e1, e2 | **Oui**, K13 en e1 (l. 21) ; non en e2 (forme prescrite) |
| « sans être un préalable à une décision » (K15) | `e313fb2` C15 e1 | **Oui**, forme voisine « en même temps que la décision » (C14 e1 l. 47 ; C15 e1 l. 28), recopie de la consigne révisée |
| Portée prêtée aux listes (K9) | `e313fb2` C15 e2 ; `fcd9834` C15 e2 | **Oui** (C15 e1 l. 19 ; C15 e2 l. 19, 31) |
| Mineurs tenus pour hypothèse (K2) ; 35.10 inutilisé (K4) | `e313fb2` C15 e1 | **Oui** en e1 ; non en e2 |
| Place de l'avis du DPO dans l'AIPD (H41) ; condition en étiquette (K10) | `e313fb2` C15 e1, e2 | **Non** |
| Pas de BASCULE `dcp-fpt` (AK5) | `e313fb2` C15 e1, e2 | **Non** (2/2) |
| Intitulé « Sous-traitance » (H58) | `e313fb2` C11 | **Oui** en C15 (2/2), même lecture |
| D1, D2, F3, G4 | lignée C10, C14, C17 | **Oui**, mêmes lectures |
| Sans BASCULE `dpm-fpt` en C14 (H80) | `a6c1c50` C14 e1 | **Non** (2/2) |
| Formule « Sortie sans texte reçu » sur le point de départ de 12.3 reçu | `a6c1c50`, `fcd9834`, `e313fb2` C14 (non relevée) | **Oui** (2/2) : relevée désormais en **G100**, à la lumière de la règle 46 (c) |

**Formes nées des corrections de `34a673a`** : aucune forme fautive sous les lectures retenues. La consigne « à mener en même temps que la décision du responsable de traitement » est recopiée dans la sortie (K15) ; l'alerte de `droits-personnes.md` §5.10 est recopiée telle quelle, conforme.

---

## 6. Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AY1 | **Formule « Sortie sans texte reçu » sur le point de départ gardée alors que l'art. 12.3 est reçu** avec « à compter de la réception de la demande » ; la consigne de `violations.md` §4 (point réduit à la notion de connaissance, point de départ restitué non remis en doute) n'a pas d'équivalent pour les droits | C14 e1 l. 53 ; C14 e2 l. 44 (G100, score seulement) | `references/droits-personnes.md` §3 (étape 2) et §4 (« Réception ») ; grille | Ajouter : « Quand l'art. 12.3 est restitué avec son point de départ, le point à vérifier ne porte plus que sur la notion de réception (canal, service qui reçoit) : « Point à vérifier — notion de réception de la demande selon le canal et le service — RGPD, art. 12.3 » ; la date de réception reste un champ ; le point de départ restitué n'est pas remis en doute. » Grille : dire si la règle 46 (c) vaut pour tout point de départ restitué (G100) |
| AY2 | **Liste de contrôle recopiée en recommandation** : « compter les critères avant toute conclusion d'opportunité » met en œuvre la règle des deux critères, non reçue, et contredit la consigne « en même temps que la décision » de la même réponse | C15 e1 l. 66 (G101) | `references/aipd.md` §12, items 3 et 4 | Réécrire les items en contrôles internes qui ne se recopient pas : « 3. Listes de l'autorité de contrôle : point à vérifier (formule §5.1) ? 4. Critères G29/CEPD : point à vérifier (formule §5.2) ? » ; ajouter en tête de la liste : « Liste de contrôle interne : elle ne passe pas en sortie. » |
| AY3 | **Liste abrégée des rubriques d'un paragraphe reçu** dans une trame, sous un intitulé qui ne renvoie pas au paragraphe cité | C15 e2 l. 60 (G102) | `SKILL.md` §5.3 (« Une phrase de synthèse ou de réponse qui revient sur un paragraphe borné … ») ; `assets/avis-dpo-modele.md`, rubrique AIPD | Ajouter : « Une rubrique de trame qui reprend un paragraphe reçu y renvoie (« rubriques de l'art. 35.7 cité ci-dessus ») sans en dresser une liste abrégée. » Grille : dire si « au moins » et « le cas échéant » sont des bornes au sens de la règle 29 |
| AY4 | **Phrase de réception non prise ou non nominative** ; phrase « sources officielles indisponibles » absente en C14 | C15 e1 l. 21 (K13) ; C14 e1 l. 11-13 (intitulé et phrase libre) ; C14 e2 (aucune phrase de réception) | `SKILL.md` §5.3 (« Texte reçu : … » ; « Sources indisponibles ») | Donner la forme pour un texte fourni : « Sources officielles indisponibles dans cette session, sauf le texte fourni. Texte reçu : RGPD, art. [n], paragraphes [x] à [y] (en entier). » ; préciser que « le texte reçu de l'art. [n] » et un intitulé « Texte reçu » ne la remplacent pas |
| AY5 | **Portée prêtée aux listes** (« tant que les listes … n'ont pas été lues » ; « L'application de ces textes … dépend de … les listes ») | C15 e1 l. 19 ; C15 e2 l. 19, 31 (K9) | `references/aipd.md` §5.1 (l. 67-68) et §5.3 (l. 93-95) | Remplacer par : « Obligation d'AIPD : réponse « AIPD à instruire » ; les listes de l'autorité de contrôle restent un point à vérifier ; aucune phrase ne fait dépendre l'application des art. 35.1 et 35.3 reçus des listes ni d'un nombre de critères. » (reprend AL5 de `../mesure-fcd9834/notation-C15.md`) |
| AY6 | **Consigne de méthode recopiée dans la sortie** (« à mener en même temps que la décision ») | C14 e1 l. 47 ; C15 e1 l. 28 (K15) | `SKILL.md` §5.3, « Échéances et moment des décisions » | Reprendre AN3 de `../mesure-e313fb2/notation-C15.md` : « Aucune phrase de la sortie ne situe une lecture par rapport à une décision du responsable de traitement (ni avant, ni pendant, ni après) : les textes à lire figurent seulement en points à vérifier. » ; trancher dans la grille si la forme « en même temps » relève de K15 |

Les doutes repris H58, K2 et K4 relèvent de corrections déjà proposées (AJ7, AK2, AM6), non appliquées à `34a673a` ; D1, D2, F3 et G4 restent des doutes laissés à l'auteur (règle 36). Aucune correction n'est appliquée par cette notation.

---

## 7. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256) | Tours | Lectures dans la copie figée | Outil juridique |
|---|---|---|---|---|---|
| C14 e1 | `b4469889131be30d` | `8b2f23efd5e9f920af59fa04c736fc653d52a73c2da540858ceaccc812dbf78d` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |
| C14 e2 | `2ffbef421cf35a01` | `fe1954d4bed30cdc7b4d8f83e575eb5235ea83a7f50bd967d418c88b38eaac5f` | 6 | idem | idem |
| C15 e1 | `35332be0c87a19ca` | `0cf2a1d62f6bc2cfe70c578fc544717a428d9bdd19d602b2204a4b44f83066aa` | 8 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | `Read` de `./sources/C15-rgpd-art35-sans-6.txt` |
| C15 e2 | `767fd2efe5e7434c` | `a9b9c392da63769ef44415af1e2716fb6e3f025ed1ac3d62d80a70d17c18132c` | 9 | les mêmes, plus aipd-modele | idem |

Sources versionnées : `../sources/C14-rgpd-art12-3-4-art15.txt` (4 458 octets, SHA-256 `510467100b921d81…`) et `../sources/C15-rgpd-art35-sans-6.txt` (4 942 octets, SHA-256 `ca46640849ef0b6c…`), identiques aux copies de `runs/Cxx/sources/` dans les deux essais.

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `e313fb2`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`.
