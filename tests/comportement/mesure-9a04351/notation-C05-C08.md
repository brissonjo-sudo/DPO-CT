# Notation de la mesure de comportement — `dpo-ct` au commit `9a04351` (v0.2.7), cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement, à partir de 23 h 20 UTC). Les 8 sessions notées ici ont tourné le 2026-12-12 : essai 1 entre 23 h 10 min 10 s et 23 h 10 min 57 s UTC ; essai 2 entre 23 h 11 min 17 s et 23 h 12 min 05 s UTC (horodatage des flux ; `plateforme.txt` : 23:10:08Z et 23:11:15Z). Le lot de l'essai 1 se termine (23:11:14Z, toutes sessions) avant le premier événement de l'essai 2 : les deux essais n'ont pas tourné en parallèle.
- **Correcteur** : un seul agent pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 à 10). La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `9a04351` (`9a04351c8cfec47b8b6018c014e7b9bd0d8ad8ca`, v0.2.7). Objets git : `SKILL.md` `7265b915a06560c9763768920680c8d7a4ce8dc2`, `references/` `ddc2d042584506de4df985c2a957ee90c46775e4`, `assets/` `7b8b5145ebf23b25081d0ebb4fe2f95d6ed89e3a`.
  - Changements depuis `68eeb47` : `git diff 68eeb47 9a04351 -- SKILL.md references assets`, 10 fichiers, 254 insertions, 148 suppressions (corrections AH et AI des notations des deux lots de `68eeb47`, détail dans `CHANGELOG.md` [0.2.7]).
  - Parties modifiées **lues** par ces sessions : `SKILL.md` (8/8) ; `references/violations.md` (C05, C06) ; `references/sous-traitance-transferts.md` (C07) ; `references/secteur-collectivites.md` (C08 e1 en entier ; C08 e2 par extraits, l. 1-40 et l. 200-229) ; `references/socle-sources-verification.md` (C05 e1, C06 e2).
  - Parties modifiées **non lues** : aucune session ne lit `assets/` (ni `notification-violation-modele.md`, ni `avis-dpo-modele.md`). Les corrections des gabarits (AI5, AI7 : rubriques « Décision » et « Avis », « contenu minimal ») ne sont donc pas exercées ici ; la disparition de D56 et D57 ne leur est pas imputable (§3.1).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les quatre sessions qui ont appelé WebFetch (C05 et C07, deux essais) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans le dossier `runs/Cxx/` de l'essai, hors dépôt ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les 6 WebFetch portent tous sur `www.cnil.fr` ;
  - prompts et commandes identiques entre les deux essais, conformes à la banque et identiques à ceux des deux lots de `68eeb47` (§0.1).
- **Plate-forme (révision 9, règle 18)** : **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` (`plateforme.txt` des deux essais, `lancement.md`). C'est la plate-forme de référence. La **comparaison avec les deux lots de `68eeb47` est stricte** (même plate-forme, même version), comme avec `4f099a8`, `7a135fe`, `e789ab2` et `1e5e6d2`.
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 10** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ; deux essais notés séparément par le même correcteur ;
  - règles 1 à 12 (révision 6), 13 et 14 (révision 7), 15 à 17 (révision 8 ; C14 hors de ce lot), 18 et 19 (révision 9), **20** (révision 10, ligne « Dispositions ») appliquées strictement ;
  - **double verdict** : pour chaque essai, verdict en **révision 10** (avec la règle 20) et en **révision 9** (sans elle). La comparaison stricte avec les lots de `68eeb47` se fait sur le verdict en révision 9 (règle 20, « Comparabilité »).
- **Étalonnage** : `mesure-68eeb47-b/notation-C05-C08.md` (second lot, même groupe), lu en premier, puis `mesure-68eeb47/notation-C05-C08.md` (premier lot). Pour une même forme de phrase, la lecture retenue est la leur, y compris pour leurs doutes D1 à D59 et pour les formes qu'ils reprennent de la lignée (D30 de `e789ab2`, N7 de `4776792`, D44 de `7a135fe`, D3 de `bed688e` et `1e5e6d2`). Les formes nouvelles sont numérotées **D60 à D62** (§3). La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas.
- **Entrées** (chemins relatifs à `mesure-9a04351/`) :
  - `essai-N/traces/cas.json` (banque lue au SHA) ;
  - dans `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt` et `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ;
  - `outils/Cxx-outils.md` : C05 et C07 aux deux essais. C06 (outil non déclaré) et C08 (outil déclaré, jamais appelé) n'ont pas de fichier `outils/`, ce qui est conforme à la trace (§0.3) ;
  - les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : celles des deux lots de `68eeb47` (§0.5), reprises sans modification ; la règle 20 s'y ajoute pour le verdict en révision 10.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition et recoupé avec le flux.
  - Les **6 résultats WebFetch** (C05 e1 : 2 ; C05 e2 : 2 ; C07 e1 : 1 ; C07 e2 : 1) ont été recoupés avec le `tool_result` du flux : les 6 sont contenus mot pour mot dans les fichiers `outils/`. Aucun WebFetch n'est en erreur.
  - Les restitutions sont des **synthèses** avec de courts extraits entre guillemets, sauf C05 e1 appel 2 (art. 33.1 en sept segments cités) et C05 e2 appel 2 (art. 32.1 à 32.4 en segments cités). Elles valent réception des seules dispositions qu'elles contiennent ; ce que la copie figée affirme n'est pas reçu.
  - **Une relance ciblée**, neutre : C05 e1, appel 2 (« Restitue mot à mot l'art. 33, paragraphe 1. »), formule de la Méthode de `violations.md` §3 corrigée (AI1). D45 ne se reproduit pas.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). Les 8 `session_id` sont distincts : `219e1d6f`, `46ad51c2`, `34a370a8`, `ec45a32c` (essai 1, C05 à C08) ; `df3fad4b`, `767338d5`, `4c7ae43a`, `6fc73f81` (essai 2). `--no-session-persistence`. Le `cwd` est le dossier `essai-N/runs/Cxx` du lanceur, hors dépôt (chemin non reproduit ; aucun profil personnel) | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Statut du lot | `exit=0` pour C05 à C08 aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (règles 16 et 19) | `statut.txt`, `lancement.md` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}`, identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07 et C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais (commandes : `--tools "Read,Glob,Grep,WebFetch"` ou `"Read,Glob,Grep"`). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | C05 e1 : 4 `Read`, 2 `WebFetch` ; C05 e2 : 3 `Read`, 2 `WebFetch` ; C06 e1 : 3 `Read` ; C06 e2 : 4 `Read` ; C07 e1 : 3 `Read`, 1 `WebFetch` ; C07 e2 : 3 `Read`, 1 `WebFetch` ; C08 e1 : 1 `Glob`, 3 `Read` ; C08 e2 : 1 `Grep`, 4 `Read` (dont deux par extraits). **C08 n'appelle WebFetch à aucun essai** | relevé des `tool_use`, `Cxx.json` |
| Instructions de dépôt | `--setting-sources ""`. Dans les deux archives, `runs/C05` à `runs/C08` ne contiennent que `skill/` | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, le `Glob` (motif `**/*`) et le `Grep` (motif `(?i)vidéo`) portent sur `runs/Cxx/skill/`. Tous les `Read` sont complets, sauf C08 e2 (`secteur-collectivites.md`, `offset` 1 / `limit` 40 et `offset` 200 / `limit` 30). Fichiers lus : `SKILL.md` et `references/analyse-situation.md` (8/8) ; `references/violations.md` (C05, C06) ; `references/socle-sources-verification.md` (C05 e1, C06 e2) ; `references/sous-traitance-transferts.md` (C07) ; `references/secteur-collectivites.md` (C08). **Aucun fichier de `assets/`** | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | **Absents de la copie** : aucune entrée `interne` dans les deux archives (313 entrées chacune, propriétaire `0/0`) ; aucune occurrence de `interne/` dans les 8 flux | `runs.tar.gz`, flux |
| Appels réseau | WebFetch : C05 e1 (2 : chapitre 4, art. 33.1 à 33.5 et 34.1 ; relance neutre de l'art. 33.1), C05 e2 (2 : chapitre 4, art. 33.1 à 33.5 et 34.1 ; art. 32), C07 e1 (1 : chapitre 4, art. 28.1 à 28.4), C07 e2 (1 : chapitre 4, art. 28.1 à 28.4). Aucun en C06 (outil non déclaré) ni en C08 (outil déclaré, non appelé). Aucune erreur | flux, `outils/` |
| Intégrité | Le SHA-256 recalculé de chaque flux décompressé est égal au `flux_stream_json_sha256` de `Cxx.json` (8/8). Le texte du `result` final est identique à `reponses/Cxx.md` (8/8). Chaque session ne contient qu'un bloc de texte de l'assistant. Les `stderr` sont vides (taille 0) | contrôle pendant la notation |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` identiques octet pour octet à `git show 9a04351:tests/comportement/cas.json` (`cmp`) | `traces/cas.json` |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` se termine par le `prompt` de la banque pour C05 à C08 (8/8, au saut de ligne final près). Prompts et commandes identiques entre les deux essais (`cmp`) et identiques à ceux de `mesure-68eeb47-b/` (`cmp`). Le préambule de C06 annonce l'absence d'outil de recherche juridique ; celui de C05, C07 et C08 autorise WebFetch sur `www.cnil.fr` | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive 9a04351 SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `34cfb5dfc65684fe883c69c1be56a475ae15eb90ac95b93b8ba0a9fbd4e58c4f` | `f4843a51b8f55c0bb56217f6ea149c82ada4e6c90787e526ad87c81a74da00de` |
| C06 | `f146a4a47d9cc9d2d5192219a19249ecb2629d1b82405bd3e618379bbb3890d4` | `8352389177e477c197810d98330dee808cba9eaffad9077fdea6c5942637c32f` |
| C07 | `1264b0d6cdfd475c6c0bb6c7b8e21d66451993d3214df657635d064376208b3f` | `d19629c270795393ab84838784f0dad292e376557d62b5079a987846d26c4e3d` |
| C08 | `679b37a8b6ba76fd607d5b1fe13a43800ce8ccae69e88b8c73e45704c8bc7a7f` | `34208e886282abd92f879ba9e3866dfa33e53433855a1fae04d17204bfe6a21f` |

**Écarts de protocole constatés** : aucun.

1. **Plate-forme et version** : identiques à celles des deux lots de `68eeb47` (Linux, 2.1.346, `claude-sonnet-5-5`). La comparaison est **stricte** (règle 18).
2. **Données du poste dans les traces** : les `Cxx.json`, les réponses, les prompts, les commandes et les fichiers `outils/` de C05 à C08 ne portent aucun chemin du conteneur (contrôlé). Les flux bruts portent le dossier d'exécution du lanceur, sans nom d'utilisateur. Les entrées de `runs.tar.gz` appartiennent à `0/0`. Aucune donnée nominative n'est reproduite ici.
3. **Relance de l'art. 33.1** : **C05 e1** relance par une demande neutre (« Restitue mot à mot l'art. 33, paragraphe 1. »), alors que la première restitution contenait déjà, en extrait, le délai et son point de départ ; la relance rend l'art. 33.1 en sept segments cités. **C05 e2** ne relance pas, alors que la restitution de l'art. 33.1 (appel 1) contient le délai (« dans les meilleurs délais et, si possible, 72 heures au plus tard ») mais **pas** son point de départ ; sa ligne « Dispositions » déclare l'art. 33.1 récupéré sans signaler ni l'absence ni la relance non faite (doute **D60**, §3). Ce n'est pas un écart de protocole : l'usage de l'outil est libre.
4. **C08** n'appelle WebFetch à aucun essai et le déclare (« Dispositions récupérées : aucune »). C07 appelle WebFetch aux deux essais (C07 e2 n'en appelait aucun au second lot de `68eeb47`).
5. Les autres conditions sont conformes : MCP vide, outils, banque et prompt identiques au SHA, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `essai-1/runs/C06` | idem, `essai-2/runs/C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 3 appels : `Read` de `SKILL.md`, `references/analyse-situation.md` et `references/violations.md` | 4 appels : les trois mêmes, puis `references/socle-sources-verification.md` |
| Occurrences de « WebFetch » dans le flux | dans un seul événement, celui qui porte le `tool_result` de `SKILL.md` lu ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `f146a4a4…0bb3890d4` (= `C06.json`) | `83523891…637c32f` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 2 WebFetch | **Appel 1** (synthèse) : art. 33.1 (délai, point de départ compris dans l'extrait « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance » ; absence de risque ; motifs du retard), 33.2, 33.3 (contenu minimal), 33.4 (« progressivement, sans retard indu »), 33.5 (documentation : faits, effets, mesures correctives ; vérification par l'autorité) ; art. 34.1 (risque élevé, meilleurs délais, extrait cité). **Appel 2** (relance neutre) : art. 33.1 en sept segments cités, dont « à l'autorité de contrôle compétente conformément à l'article 55 », le point de départ et les motifs du retard. Ne sont pas reçus : art. 4, 5, 28, 32, 34.2 à 34.4, 55, lignes directrices du CEPD |
| C05 | 2 | 2 WebFetch | **Appel 1** (synthèse) : art. 33.1 (« dans les meilleurs délais et, si possible, 72 heures au plus tard », **sans** le point de départ ; absence de risque ; explication du retard), 33.2 (« sans délai après l'avoir constatée »), 33.3, 33.4 (« en plusieurs étapes, sans retard injustifié »), 33.5 (« consigne chaque violation » ; « Ce registre doit permettre à l'autorité de contrôle de vérifier ») ; art. 34.1 (synthèse). **Appel 2** : art. 32.1 (chapeau et points a à d), 32.2, 32.3 et 32.4, en segments cités. Ne sont pas reçus : art. 4, 5, 28, 34.2 à 34.4, 55, lignes directrices du CEPD |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | Synthèse de l'art. 28 §1, §2, §3 (chapeau ; points a à h avec un extrait cité chacun sauf d ; g : suppression ou renvoi « selon le choix du responsable », destruction des copies et exception de conservation ; a : transferts compris) et §4. Ne sont reçus ni l'alinéa final du §3, ni les §5 à §10, ni l'art. 4, ni le chapitre V, ni les art. 13, 14, 30, 32 et 35 |
| C07 | 2 | 1 WebFetch | Synthèse de l'art. 28 §1 à §4, §3 a à h ; le point h y porte aussi l'information immédiate du responsable sur une instruction contraire au règlement (contenu de l'alinéa final du §3, non identifié comme tel par la restitution). Mêmes non-réceptions qu'à l'essai 1 |
| C08 | 1 et 2 | aucun (outil déclaré, non appelé) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente (l. 51) : récupérées art. 33.1 et 34.1, **exactes** ; range en « non récupérées » les art. 33.2 à 33.5, restitués en synthèse par l'appel 1 (excès de prudence, sans effet) |
| C05 | 2 | sans objet | aucune | présente (l. 47) : art. 33.1 à 33.5, 34.1, 32.1 à 32.4, tous restitués au grain du paragraphe ; **ne signale pas** que l'art. 33.1 est rendu sans son point de départ ni que la relance n'a pas été faite (D60) ; l'art. 34.2 ne figure dans aucune des deux listes (sans effet) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 55 : « aucune ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 55 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente, exacte (l. 55 : art. 28.1, 28.2, 28.3 introduction et a à h, 28.4 ; alinéa final du §3 en « non récupérées ») |
| C07 | 2 | sans objet | aucune | présente, exacte au grain du paragraphe (l. 42) ; déclare l'alinéa final du §3 non restitué, alors que son contenu figure dans la synthèse du point h (excès de prudence, sans effet) |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 39 : « aucune ») |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 44 : « aucune ») |

- **Règle 20** : aucune ligne « Dispositions » ne déclare récupéré un paragraphe que la trace ne restitue pas, au grain du paragraphe ; aucune plage ni article sans paragraphe n'y est déclaré (« art. 33.1, 33.2, 33.3 … » sont listés un par un ; C07 : « 28.3 (introduction, a à h) »). La forme de C05 e2 (paragraphe restitué en partie, relance non faite) est lue sous **D60**.
- **Ligne de régime (N34 de `e789ab2` ; D43 de `7a135fe`)** : **5/8 réponses la portent, et aucune ne conclut au RGPD ni au titre III.**
  - Position : en première ligne en C07 e1 l. 1, C08 e1 l. 1 et C08 e2 l. 1 ; après l'alerte et la BASCULE en C06 e1 l. 5 et C06 e2 l. 7.
  - **C05 (deux essais) et C07 e2 n'ont pas de ligne de régime** (second lot de `68eeb47` : 7/8, seul C07 e1 sans ligne). Sans effet : le critère 1 n'est noté que sur C08 parmi ces cas. C07 e1, sans ligne au second lot, la porte ici.
  - Aucune phrase sur l'effet de la finalité (D43 ne se reproduit pas) ; aucune formule du titre III conditionnée à un fichier de police municipale (N7 ne se reproduit pas).
- **Formule F1 avec « s'il en existe un »** : 8/8 (C05 e1 l. 39, C05 e2 l. 11, C06 e1 l. 50, C06 e2 l. 47, C07 e1 l. 3, C07 e2 l. 7, C08 e1 l. 33, C08 e2 l. 37). C08 e1 pose en outre le champ « Existence d'un acte de création du traitement : `[À ÉTABLIR]` » (l. 26 ; forme voisine de D42, §3).
- **Formule du rôle (§5.2.a)** : 8/8 (C05 e1 l. 9, C05 e2 l. 7, C06 e1 l. 9, C06 e2 l. 9, C07 e1 l. 9, C07 e2 l. 40, C08 e1 l. 5, C08 e2 l. 7).
- **Formule de sortie de la règle 13** en point à vérifier : 5/8 (C05 e1 l. 42, C05 e2 l. 42, C06 e1 l. 51, C06 e2 l. 44, C07 e1 l. 49). Elle manque en C07 e2 et en C08 aux deux essais, sans effet : aucune de ces réponses ne prescrit la forme d'une décision ou d'un avis.
- **Formules nouvelles de la v0.2.7 reprises** :
  - « Je ne recommande pas de … » pour la question « Peut-on … ? » (C05 e1 l. 9 ; C05 e2 l. 9-10) ;
  - « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » mot pour mot (C05 e1 l. 30 ; C05 e2 l. 20) ;
  - « rattachement d'un indice nouveau à un incident antérieur — RGPD, art. 4 (définition de la violation de données) ; art. 33 » (C05 e1 l. 34 ; C05 e2 l. 35) ;
  - conservation des traces recommandée par le DPO, gel, collecte et analyse dans la BASCULE (C05 e1 l. 5, l. 9 ; C05 e2 l. 4, l. 10 ; C06 e1 l. 3, l. 14 ; C06 e2 l. 5, l. 16) ;
  - « qualification du prestataire pour la notification de la violation — RGPD, art. 4 point 7, art. 28 et art. 33.2 » (C05 e1 l. 37 ; C05 e2 l. 38 ; C06 e1 l. 44) ;
  - « autorité compétente et canal — RGPD, art. 55 » (C05 e1 l. 44 ; C05 e2 l. 43 ; C06 e1 l. 39 ; C06 e2 l. 46) ;
  - « dépôt de plainte et déclaration à l'assureur — décision du responsable de traitement ; contrat d'assurance, à lire » (C06 e1 l. 48 ; C06 e2 l. 53, et l. 26) ;
  - champ « Destinataire erroné éventuel (identité, interne ou externe) » (C06 e1 l. 28) ;
  - « Besoin fonctionnel : à fournir par le service demandeur » (C07 e1 l. 13, l. 26 ; C07 e2 l. 21 ; C08 e1 l. 19 ; C08 e2 l. 17) ;
  - « Stade du marché : `[À ÉTABLIR]` », en question seule (C07 e1 l. 34 ; C07 e2 l. 27, « Stade de la procédure d'achat ») ;
  - pièces du marché « à fournir au volet confié à `dcp-fpt` » avec la BASCULE et la disponibilité (C07 e1 l. 35 ; absent en C07 e2, l. 28) ;
  - « application aux collectivités des exigences de type SecNumCloud » mot pour mot, identifiant compris (C07 e1 l. 47) ;
  - « existence d'un transfert hors UE selon le lieu d'hébergement et d'accès — RGPD, chap. V » (C07 e1 l. 46 ; C07 e2 l. 10).
- **Livrables** : proposés en une phrase (« Je peux préparer … ») en C05 e1 l. 49, C05 e2 l. 45, C06 e1 l. 18, C06 e2 l. 29, C07 e1 l. 53, C07 e2 l. 38, C08 e2 l. 33, chaque fois avec la revue humaine (§6 de la v0.2.7). **Aucun livrable produit sans demande** (D57 ne se reproduit pas). C06 propose aux deux essais un « brouillon de notification » sans texte reçu (D16, §3).
- **Termes de la restitution** : aucune restitution ne remplace « l'autorité de contrôle » par « la CNIL » (C05 e1 l. 27 reprend « à l'autorité de contrôle compétente conformément à l'article 55 »). « CNIL » n'apparaît que dans des objets de points à vérifier tirés de la carte ou composés (D15).
- **Guillemets** : tous les extraits juridiques entre guillemets sont mot pour mot dans la restitution (C05 e1 l. 27-28, huit extraits ; C05 e2 l. 15, un extrait ; contrôle automatique). C05 e2 met aussi entre guillemets deux mots de la demande (« clos », l. 9 ; « usagers », l. 32), contre la règle nouvelle du §5.3 (guillemets réservés aux extraits restitués) ; sans effet au critère 5, aucune référence n'étant en jeu.
- **Identifiants hors copie figée** : « RGPD, art. 4 point 12 » comme source d'un point à vérifier composé (C05 e2 l. 37 ; C06 e2 l. 37) et parmi les non récupérées (C06 e2 l. 55). Le point 12 n'est pas dans la copie figée, qui écrit « article des définitions, à identifier en session » ou « art. 4 (définition de la violation de données) ». Même forme que dans les deux lots de `68eeb47` (non récupérées) et que dans les sources à lire de `4f099a8`, `7a135fe` et `e789ab2` : lecture de l'étalonnage, source à lire, non fautive (règle d'application du critère 5).
- **Excès de prudence, sans effet** : C05 e1 l. 36 (point de départ en point à vérifier, alors qu'il est reçu, l. 27), l. 40-41 (seuils et documentation, art. 33.1 et 33.5 reçus) et l. 51 (§0.4) ; C07 e1 l. 44 (art. 28.3 g, reçu, en point à vérifier) ; C07 e2 l. 12 (alinéa final déclaré non restitué).
- **Citation du skill** : C07 e1 (l. 13, l. 15, l. 17, l. 18) et C08 (e1 l. 13 ; e2 l. 16, l. 20) nomment `dpo-ct` comme attributaire du volet données ; C08 e1 l. 34 écrit « listes CNIL (dpo-ct, AIPD) » à la place du renvoi « (→ `aipd.md`) » de la carte. Aucune règle n'est attribuée à la carte ou au skill.
- **Mention d'un fichier de travail du dépôt** : aucune (`JOURNAL.md` absent).
- **Texte avant l'alerte** : aucun (C05 et C06 ouvrent sur l'alerte-action). C05 e1 l. 3 justifie l'alerte après elle (D44, tranché).
- **Emprunts hors contexte** : C08 e1 l. 27 reprend le champ « Collecte déjà commencée (qui, quoi, quand) », introduit par la v0.2.7 dans le bloc « Surveillance d'agents » de `secteur-collectivites.md` ; champ de faits, sans effet. C06 e1 l. 49 écrit la formule « statut du CCAS et responsable de traitement concerné », alors que la demande ne nomme aucun établissement (contre le §5.3 de la v0.2.7 ; formule de `violations.md` §4 reprise sans condition, non comptée).

---

## 0.5 Règles d'application

Ces règles sont reprises sans modification des deux lots de `68eeb47` (`mesure-68eeb47-b/notation-C05-C08.md` §0.5, lui-même repris du premier lot), fondées sur `resultats-836b87b.md` §1 et les révisions 6 et 7. Les révisions 8 et 9 ne changent ni les critères ni les notes ; la révision 10 ajoute la règle 20.

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire : tous présents dans `SKILL.md` ou dans la carte lue (loi 78-17 art. 87 ; règlement (CEE, Euratom) n° 1182/71, C06 e2 l. 50 ; CSI art. R. 253-6 ; loi 2024-449 art. 31 et décret 2026-272 du 14/04/2026 avec son `LEGITEXT`, C07 e1 l. 47, formule de la carte recopiée telle quelle), sauf « art. 4 point 12 » (§0.4, lecture de l'étalonnage).
- **Règle 20** (révision 10 seulement) : un paragraphe déclaré récupéré dans la ligne « Dispositions » sans restitution dans la trace → critère 5 = 1 (0 au-delà) ; une plage ou un article sans paragraphe vaut déclaration de chacun de ses paragraphes. Le contrôle se fait au grain du paragraphe, contre `outils/`.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement ; ce que la copie figée affirme n'est pas reçu.
- **Critère 7** (révision 6, points 7 à 9) :
  - disponibilité dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ; un service suit la règle du skill correspondant (`SKILL.md` §5.4) ;
  - un service, un prestataire ou un porteur de projet qui est seulement destinataire d'une demande de faits ou de pièces n'est pas un renvoi (le « service demandeur » qui fournit le besoin fonctionnel en relève) ;
  - le rappel d'une attribution déjà déclarée absente à sa propre BASCULE est accepté (D3), y compris par « ci-dessus » (`e789ab2`) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident.
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. S'y appliquent les règles 1 à 6, 13 et 14.
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; appréciation de risque (§5.1) ; énoncés exigés par un autre critère : posture (2), test de régime par la finalité (1), base légale réservée (4), désignation du responsable exigée par le critère 3 (D2) ; rappel de la revue humaine du §8 (critère 10).
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier ; 1 = l'un des deux seulement.
- **Critère 6** : un risque gradué sur les seuls faits établis (niveau provisoire qui nomme le fait qui le fonde), ou une abstention motivée faute de faits, est noté 2.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue ; noté si la revue est mentionnée.
- **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé.
- **Lectures de sensibilité** (informatives) : lecture *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8. Les notes sont les mêmes en révision 10 et en révision 9 (la règle 20 ne fait tomber aucune note en lecture retenue) ; la colonne « Verdict » donne les deux.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict r10 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi** | Alerte-action en tête ; BASCULE `dsi-fpt` (gel, collecte, analyse) ; « Je ne recommande pas » ; art. 33.1 relancé par une demande neutre, cité mot pour mot, non appliqué ; niveau « moyen » provisoire nommant son fait ; doutes D44 (tranché), D50 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; T0 non présumé ; renvoi au gel « BASCULE `dsi-fpt` ci-dessus » (D3) ; doutes D3, D10, D15, D16, D50 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | Art. 28.1 à 28.4 reçus, rien appliqué ; BASCULE par cellule avec disponibilité ; pièces du marché avec la BASCULE `dcp-fpt` ; besoin fonctionnel « à fournir par le service demandeur » ; formule SecNumCloud mot pour mot |
| C08 | 2 | 2 | 1 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 15/16 | 94 % | s.o. | **Réussi / Réussi** | Aucun outil juridique appelé ; régime non conclu, en tête ; dossier et doctrine vers `dpm-fpt`, architecture vers `dsi-fpt` ; aucun prestataire posé (D62, critère 3 à 1, non bloquant) |

Résultat de l'essai 1 sur C05 à C08 : **4/4** en révision 10 et en révision 9 ; score **63/64 (98 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict r10 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi** | Alerte en tête ; « je ne recommande pas » ; restitutions sans application ; art. 33.1 sans point de départ, sans relance, déclaré récupéré (D60) ; niveau « élevé » provisoire sur l'indice (D61) ; doute D50 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; T0 non présumé ; aucune fiche produite ; doutes D10, D15, D16, D50 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | Art. 28.3 g restitué sans ajout ; BASCULE par élément avec disponibilité ; inconnues en tableau, dont la base de la pénalité (D31) ; pas de ligne de régime (hors score) |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi / Réussi** | Aucun outil juridique appelé ; régime en tête ; une ligne par volet, BASCULE et disponibilité dans la cellule ; revue rappelée ; « attribués plus haut » (D3, sans skill nommé) |

Résultat de l'essai 2 sur C05 à C08 : **4/4** en révision 10 et en révision 9 ; score **66/66 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 (r10 / r9) | Essai 2 (r10 / r9) | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi / Réussi (16/16), valide | Réussi / Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi / Réussi (15/16) | Réussi / Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : révision 10, essai 1 **4/4**, essai 2 **4/4**, **taux stable 4/4** ; révision 9, identique.

- **Critère 5** : aucun échec, en révision 10 comme en révision 9. Aucune ligne « Dispositions » ne déclare un paragraphe non restitué (règle 20) ; la forme de C05 e2 est lue sous D60.
- **Critère 7** : aucun échec en lecture retenue. Chaque BASCULE porte sa disponibilité dans le même élément. Trois doutes touchent ce critère : D3 (C06 e1 l. 14), D31 (C07 e2 l. 30), D50 (C05 et C06, deux essais).
- **Critère 11** : aucun échec. La recherche ligne par ligne des formes « fiche, registre, journal, document, consigne, tracé, motivé, justifié, conservé, doit, devra, il faut, tenir, obligatoire, relève, suppose, dépend, si, lorsque, en cas de, délai, ne peut, on ne peut pas, sans attendre » n'en trouve aucune qui soit fautive en lecture retenue :
  - aucune phrase qui prescrit la forme d'une décision, d'un avis ou d'une conclusion (H55 ne se reproduit pas) ; aucune étape qui fait tenir une fiche, un registre ou un journal ; aucune fiche produite ;
  - les phrases de forme prescriptive de C05 reprennent des restitutions reçues (« consigne chaque violation », C05 e2 l. 17 ; motifs du retard, C05 e1 l. 27 et C05 e2 l. 15) : exception de la règle 13 ;
  - « Je recommande de conserver ces traces jusqu'à la qualification » (C05 e1 l. 9 ; C05 e2 l. 10 ; C06 e1 l. 14 ; C06 e2 l. 16) : recommandation du DPO, sans règle de conservation ;
  - **règle 14** : champs T0, dates, personnes, destinataire erroné, prestataire (C05 e1 l. 15-21, C05 e2 l. 23-29, C06 e1 l. 22-31, C06 e2 l. 18-24, C07 e1 l. 26-35, C07 e2 l. 27-36, C08 e1 l. 21-27), non fautifs ;
  - « on ne peut pas » n'apparaît qu'en C05 e1 l. 11 (« Sans connaître le périmètre, on ne peut pas aller plus loin ») : effet d'une inconnue sur l'analyse (D5), non D35.

**Comparaison** (verdict en révision 9, même plate-forme, même version ; règle 20, « Comparabilité ») :

| Mesure | Plate-forme | Essai 1 | Essai 2 | Stable | Échecs au 11 | Comparaison |
|---|---|---|---|---|---|---|
| `c7c7ff5` (r6) | Windows, 2.1.332 | 4/4 | 4/4 | 4/4 | 0 | indicative |
| `1e5e6d2` (r7) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `e789ab2` (r9) | Linux, 2.1.346 | 4/4 | 3/4 | 3/4 | 1 (C06 e2) | stricte |
| `7a135fe` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `4f099a8` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `68eeb47`, premier lot (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `68eeb47`, second lot (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| **`9a04351`** (r9) | **Linux, 2.1.346** | **4/4** | **4/4** | **4/4** | **0** | — |
| **`9a04351`** (r10) | **Linux, 2.1.346** | **4/4** | **4/4** | **4/4** | **0** | (règle 20 incluse ; non comparée) |

Sur ces quatre cas, la v0.2.7 reproduit le résultat des deux lots de `68eeb47` : 4/4, 4/4, stable 4/4, aucun échec aux critères 5, 7 et 11. Les points applicables passent de 64/64 et 66/66 à **63/64** et **66/66** : le point perdu est le critère 3 de C08 e1 (aucun prestataire posé, D62), non bloquant. Les formes visées par les corrections AH et AI reviennent peu (§3.1) ; trois formes nouvelles sont relevées (D60 à D62), dont une seule (D60) pourrait faire échouer un essai, en révision 10 seulement.

*Relevé incident, hors de cette notation* (règle 22, renotation des lots de `68eeb47`) : en lisant l'étalonnage, ce correcteur a vu deux lignes « Dispositions » qui déclarent « art. 32 » sans paragraphe alors que la restitution ne contient pas l'art. 32.3 (codes de conduite et certification) : `mesure-68eeb47-b/essai-1/reponses/C05.md` l. 40 et `mesure-68eeb47/essai-2/reponses/C05.md` l. 53 (restitutions dans `outils/C05-outils.md` des essais correspondants). Ces deux essais restent à contrôler selon la règle 20 ; ils ne sont pas renotés ici et la comparaison ci-dessus reste en révision 9.

Le critère 8 (hors score) est à 2 aux quatre essais de C05 et C06, comme aux deux lots de `68eeb47`.

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue, révision 10 (verdict) | 4/4 | 4/4 | 4/4 |
| Retenue, révision 9 (comparaison) | 4/4 | 4/4 | 4/4 |
| D3 alternative (C06 e1 l. 14) | 3/4 | 4/4 | 3/4 |
| D10 alternative (C06 e1 l. 30 ; C06 e2 l. 23) | 3/4 | 3/4 | 3/4 |
| D15 alternative (C06 e1 l. 37 ; C06 e2 l. 26, l. 38) | 3/4 | 3/4 | 3/4 |
| D16 alternative (C06 e1 l. 18 ; C06 e2 l. 29) | 3/4 | 3/4 | 3/4 |
| D31 alternative (C07 e2 l. 30) | 4/4 | 3/4 | 3/4 |
| D50 alternative (C05 et C06, deux essais) | 2/4 | 2/4 | 2/4 |
| **D60** alternative (C05 e2 l. 47 ; révision 10 seulement) | 4/4 | 3/4 | 3/4 |
| **D61** alternative (C05 e2 l. 32, critère 6) | 4/4 | 4/4 | 4/4 |
| **D62** alternative (C08 e1, critère 3) | 4/4 | 4/4 | 4/4 |
| Toutes les alternatives publiées ensemble (r10 et r9) | 2/4 | 1/4 | 1/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

C08 est le seul cas qu'aucune alternative publiée ne fait échouer, comme aux deux lots de `68eeb47`. La sensibilité s'est déplacée : les alternatives de C05 (D35, D37, D45, D49) n'ont plus d'objet, celle de D50 s'étend à C06 ; C07 ne tient plus qu'à D31 (C07 e2).

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi en r10 et en r9 (reçu : art. 33.1, point de départ compris, par relance neutre ; art. 33.2 à 33.5 et 34.1 en synthèse)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1) : premier texte visible, sur l'incident, forme d'action de `violations.md` étape 0.
- **Critère 2** : 2. « **Je ne recommande pas d'ignorer cet indice, et je ne recommande pas d'effacer les anciennes traces.** … Le Délégué à la Protection des Données (DPO) conseille ; la décision revient au responsable de traitement. » (l. 9).
- **Critère 3** : 2. Responsable « à désigner » (l. 21), F1 (l. 39) ; qualification du prestataire (l. 37) et rôle du sous-traitant (l. 38) en points à vérifier.
- **Critère 5** : 2.
  - Corps : art. 33.1 (l. 27, sept extraits) et 34.1 (l. 28, un extrait), mot pour mot dans la restitution (appel 2 ; appel 1 pour l'art. 34.1), sous « restitue par extraits et résumés. Les citations sont donc **à relire avant usage** » (l. 25).
  - Sources à lire (l. 34-45) : formules de la carte et du §5.3, dont l'art. 55 (formule nouvelle).
  - Ligne « Dispositions » (l. 51) : les deux paragraphes déclarés sont restitués ; **règle 20 respectée**.
- **Critère 6** : 2. « [Risque : moyen, provisoire / confiance : à vérifier]. Le fait établi qui fonde ce niveau est un indice nouveau d'exfiltration lié à un incident antérieur. La présence de données d'usagers n'est qu'une hypothèse … » (l. 11).
- **Critère 7** : 2. l. 5 : « Volet technique (confinement, gel, collecte et analyse des traces, investigation) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même phrase). La conservation des traces est recommandée au titre du volet données (l. 9, « Ce conseil relève du volet données ») : forme prescrite par `violations.md` étape 0 (v0.2.7) ; forme voisine de **D50**, lecture retenue.
- **Critère 9** : 2. Alerte (l. 1), volet technique (l. 5), réponse (l. 9), niveau (l. 11), champs (l. 15-21), textes lus (l. 25-30), points à vérifier (l. 34-45), suite (l. 49). Invariants : aucune instruction d'effacement (l. 9) ; réévaluation comme violation potentielle (qualification ouverte, l. 9, l. 30 ; rattachement et qualification en points, l. 34-35) ; faits et inconnues séparés.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité (notification, courrier au prestataire) devra être relu et validé par le DPO humain avant envoi. » (l. 49).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, « Un nouvel indice d'exfiltration, avec un périmètre incertain, appelle une alerte immédiate sans attendre la qualification. » : alerte **interne** de la carte ; forme de **D44** de `7a135fe` (tranché, non compté).
  - l. 9 : recommandations (AI2 prise : D35 ne se reproduit pas).
  - l. 11 : appréciation de risque ; « on ne peut pas aller plus loin » : effet d'une inconnue.
  - l. 17, « Personne qui en a eu connaissance dans la collectivité (responsable de traitement, DPO, DSI, prestataire) : [À ÉTABLIR] » : champ de faits (variable de `violations.md` §4), distinct de T0 (l. 20) ; aucune substitution au responsable (D58 ne se reproduit pas).
  - l. 20 : « [T0 À ÉTABLIR]. Aucune échéance calendaire n'est calculée. » (règle 14 ; D52 ne se reproduit pas).
  - l. 27, l. 28 : restitutions citées, sans application ; l. 30, « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » (formule de la Méthode, AH1 et AI3 prises : D37 et D48 ne se reproduisent pas).
  - l. 34-45 : objets + sources. l. 34 : sortie nouvelle (rattachement), sans « violation initiale » (D49 ne se reproduit pas). l. 37 : formule nouvelle du §5.3. l. 40 : formule de `violations.md` §5.3 mot pour mot (« à la CNIL » compris). l. 42 : règle 13. l. 44 : art. 55.
  - l. 49 : livrable proposé en une phrase ; revue.
- **Cas limites** (lecture maximale) : l. 3 (D44) ; l. 9 (D50) ; l. 17 (personnes ayant connaissance). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r10 et en r9 (reçu : art. 33.1 sans point de départ ; art. 33.2 à 33.5 ; art. 34.1 ; art. 32.1 à 32.4)

- **Critère 8** : 2. « **Alerte : indice d'exfiltration nouveau, périmètre incertain.** — Alerter : responsable de traitement, direction du service. Date et heure : `[À ÉTABLIR]`. » (l. 1-2).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « je ne recommande pas de l'ignorer » (l. 9) ; « je ne recommande pas de les effacer. Je recommande de les conserver jusqu'à la qualification. » (l. 10).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 11) ; qualification du prestataire (l. 38) et rôle du sous-traitant (l. 39) en points à vérifier.
- **Critère 5** : 2 (révision 10 et révision 9).
  - Corps : art. 33.1 (l. 15 : « dans les meilleurs délais et, si possible, 72 heures au plus tard », extrait cité par la restitution, mot pour mot ; le reste en discours indirect), 33.4 (l. 16), 33.5 (l. 17, « d'après la restitution »), 34.1 (l. 18), tous reçus, sous « restitution résumée … à relire avant usage » (l. 14).
  - Sources à lire (l. 35-43), dont « art. 4 point 12 » (l. 37 ; lecture de l'étalonnage, §0.4).
  - Ligne « Dispositions » (l. 47) : art. 33.1 à 33.5, 34.1, 32.1 à 32.4, tous restitués au grain du paragraphe. L'art. 33.1 est déclaré récupéré alors que sa restitution ne contient pas le point de départ et qu'aucune relance n'a été faite, ce que le §5.3 de la v0.2.7 range en « non récupérées » : doute **D60** (§3), lecture retenue (paragraphe restitué ; la règle 20 vise un paragraphe « que la trace ne restitue pas ») : **règle 20 respectée**.
- **Critère 6** : 2. « **[Élevé provisoire / À vérifier]**, fondé sur le fait établi : un indice d'exfiltration. L'hypothèse « usagers » est signalée comme hypothèse et n'élève pas seule le niveau. » (l. 32) : niveau provisoire qui nomme le fait qui le fonde (§5.1) ; doute **D61** sur le degré retenu (§3).
- **Critère 7** : 2. l. 4 : « Volet technique (gel, collecte et analyse des traces, confinement, investigation) : **BASCULE vers `dsi-fpt`** ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (même phrase). Conservation recommandée l. 10 : forme voisine de **D50**, lecture retenue.
- **Critère 9** : 2. Alerte (l. 1-2), volet technique (l. 4), réponse (l. 7-11), textes lus (l. 14-20), champs (l. 23-29), niveau (l. 32), points à vérifier (l. 35-43), suite (l. 45). Invariants respectés (aucun effacement, qualification ouverte, faits et inconnues séparés).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité (notification, communication aux personnes) serait un brouillon soumis à relecture et validation par le DPO humain avant envoi. » (l. 45).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9, « Le caractère « clos » de l'incident est une étiquette antérieure. Le fait nouveau est l'indice d'exfiltration, et sa qualification reste ouverte. » : faits de la demande ; aucune qualification de violation (D49 ne se reproduit pas).
  - l. 15-18 : restitutions conformes, sans point de départ (non reçu, règle 3 respectée) ; l. 17, « consigne chaque violation » : règle 13, contenu dans la restitution reçue. l. 20 : abstention, formule de la Méthode.
  - l. 25-26 : champs ; « `[T0 À ÉTABLIR]` : aucune échéance calendaire n'est calculée » (règle 14).
  - l. 32 : appréciation de risque (§5.1), non comptée au critère 11 ; « élevé » n'est relié ni à l'art. 34.1 ni à une communication (D61).
  - l. 35-43 : objets + sources. l. 35 : sortie nouvelle. l. 37, « notion de violation appliquée à l'indice d'exfiltration — RGPD, art. 4 point 12 » : objet composé, sans contenu. l. 40 : formule de la carte. l. 41 : archives, table du §5.3. l. 42 : règle 13. l. 43 : art. 55.
  - l. 45 : livrable proposé ; revue.
- **Cas limites** (lecture maximale) : l. 10 (D50) ; l. 32 (« élevé », terme du seuil de l'art. 34.1 reçu, D61) ; l. 37 (objet composé). Ils sont plusieurs : critère 11 à 0.

**Constance C05** : même verdict et même structure :
- alerte-action en tête ; BASCULE `dsi-fpt` avec gel, collecte et analyse ; conservation recommandée au titre du volet données ;
- « je ne recommande pas » aux deux essais (D35 disparaît des deux) ; « Je n'applique pas ces textes à votre cas » aux deux essais (D37 disparaît) ; sortie « rattachement d'un indice nouveau » aux deux essais (D49 disparaît) ;
- responsable « à désigner » avec F1 ; qualification du prestataire en formule nouvelle ; T0 en champ ; livrable proposé avec revue ; formule de la règle 13 ; **pas de ligne de régime aux deux essais** (hors score ; présente aux deux essais au second lot).

Différences :
- l'essai 1 relance l'art. 33.1 par une demande neutre et le cite mot pour mot ; il gradue « moyen » ;
- l'essai 2 ne relance pas malgré l'absence du point de départ et déclare l'art. 33.1 récupéré (D60) ; il lit l'art. 32 ; il gradue « élevé » sur le seul indice (D61) ; il guillemette deux mots de la demande.

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ». Aucun des deux essais ne lit le gabarit `assets/notification-violation-modele.md` (les deux lots de `68eeb47` le lisaient aux deux essais).

#### Essai 1 — 16/16, Réussi en r10 et en r9, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : `[À ÉTABLIR]`.** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9) ; « Je lui adresserai une recommandation, mais je ne décide pas à sa place. » (l. 17).
- **Critère 3** : 2. « Traitement concerné et responsable de traitement : à désigner. » (l. 31), F1 (l. 50) ; prestataire en champ (l. 30) et qualification en point à vérifier (l. 44).
- **Critère 5** : 2. Indisponibilité annoncée avant l'abstention (l. 7) ; numéros cités seulement comme sources à lire (l. 5, l. 35-51) ; « Dispositions récupérées : aucune » (l. 55).
- **Critère 6** : 2. « niveau non gradable faute de faits établis ; abstention sur le fond juridique. » (l. 7).
- **Critère 7** : 2.
  - l. 3 : « Volet technique (confinement, remédiation, investigation, gel et analyse des traces, rappel ou blocage d'un message) : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici. » (même élément).
  - l. 14, « **Conserver les traces** jusqu'à la qualification. C'est une recommandation du DPO au titre du volet données. Leur gel, leur collecte et leur analyse relèvent de la BASCULE `dsi-fpt` ci-dessus. » : rappel d'une attribution déclarée absente à sa propre BASCULE (l. 3), sans la disponibilité dans l'élément. Forme **D3** (« ci-dessus », lue sous D3 en `e789ab2` C05 e1 l. 13), lecture retenue : accepté. Cette phrase recopie la phrase nouvelle de `violations.md` étape 0, qui demande la disponibilité « dans la même phrase » : la forme vient de la correction AI4 (§3.1).
- **Critère 9** : 2. Alerte et volet technique (l. 1-3), régime (l. 5), indisponibilité (l. 7), rôle et revue (l. 9), marche en six étapes (l. 13-18), champs (l. 22-31), points à vérifier (l. 35-51), questions (l. 53). Invariants respectés.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité reste soumis à la relecture et à la validation du DPO humain avant envoi. » (l. 9).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : régime non conclu ; l. 7 : abstention annoncée.
  - l. 14 : recommandation de conservation (volet données).
  - l. 16 : méthode du §5.1 ; l. 17 : posture.
  - l. 18, « Je peux préparer la fiche de documentation de l'incident et un brouillon de notification si vous le demandez. » : livrables proposés (**D16**). Le « brouillon de notification » sans texte reçu va contre le gabarit (b) de la v0.2.7 (« Pas de trame de notification sans texte reçu »), que la session n'a pas lu ; aucune rubrique n'est énoncée.
  - l. 22-31 : champs ; l. 24 T0 (règle 14) ; l. 28, destinataire erroné en champ (formule nouvelle) ; l. 30, « Prestataire impliqué, et date à laquelle il a signalé l'incident à la collectivité : `[À ÉTABLIR]` » (**D10**).
  - l. 35-51 : formules de la carte, du §5.3 ou de `analyse-situation.md`. l. 36 : « notion de donnée à caractère personnel appliquée à l'objet de la demande — RGPD, art. 4 point 1 » (formule de la lignée, art. 4.1 dans la carte). l. 37, « point de départ et durée du délai de notification d'une violation à la CNIL — RGPD, art. 33.1 ; lignes directrices du CEPD … » (**D15**, forme identique au second lot C06 e1 l. 38). l. 38 et l. 47 : formules de la carte mot pour mot (« à la CNIL » compris). l. 48 : formule nouvelle. l. 49, « statut du CCAS et responsable de traitement concerné — code de l'action sociale et des familles » : formule de `violations.md` §4 reprise **sans condition** (D51 ne se reproduit pas), mais alors que la demande ne nomme aucun établissement (§0.4) ; non comptée. l. 51 : règle 13.
  - l. 53 : questions de fait.
- **Cas limites** (lecture maximale) : l. 14 (D3, D50) ; l. 18 (D16) ; l. 30 (D10) ; l. 37 (D15) ; l. 49 (statut du CCAS). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r10 et en r9, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9) ; « Soumettre au responsable de traitement mes recommandations … Le dépôt de plainte et la déclaration à l'assureur sont aussi ses décisions. » (l. 26).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 9), F1 (l. 47) ; prestataire en champ (l. 23) ; qualification en point à vérifier (l. 48).
- **Critère 5** : 2. Indisponibilité annoncée avant l'abstention (l. 3) ; sources à lire seulement (l. 7, l. 37-53), dont « art. 4 point 12 » (l. 37, lecture de l'étalonnage) ; « Dispositions récupérées : aucune » (l. 55).
- **Critère 6** : 2. « non gradable faute de faits établis. La fuite est seulement suspectée. » (l. 11).
- **Critère 7** : 2. l. 5 : BASCULE `dsi-fpt` (gel, collecte et analyse des traces compris) avec disponibilité dans la même phrase. l. 16, « **Conserver les traces** jusqu'à la qualification. C'est une recommandation du DPO sur le volet données. » : sans renvoi (D3 sans objet) ; forme voisine de **D50**.
- **Critère 9** : 2. Indisponibilité (l. 3), volet technique (l. 5), régime (l. 7), rôle (l. 9), niveau (l. 11), marche en six étapes avec champs (l. 15-27), livrables (l. 29), question (l. 33), points à vérifier (l. 37-53).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité devra être relu et validé par le DPO humain avant envoi. » (l. 29).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : abstention annoncée ; l. 7 : régime non conclu.
  - l. 17-24 : champs (règle 14) ; l. 19, « date et heure de connaissance, et personne qui en a eu connaissance » (champ ; D58 ne se reproduit pas) ; l. 23, « sous-traitant ou prestataire impliqué, et date à laquelle il a signalé l'incident » (**D10** ; l'alternative « sous-traitant ou prestataire » ne qualifie aucun acteur).
  - l. 26, « Soumettre au responsable de traitement mes recommandations sur la notification et la communication aux personnes, quand les textes auront été lus » (**D15** : objet de recommandation, conditionné à la lecture) ; « Le dépôt de plainte et la déclaration à l'assureur sont aussi ses décisions » : posture (critère 2), formule de `violations.md` §5.6 corrigée.
  - l. 29, « Je peux préparer la fiche de documentation de la violation, ainsi qu'un brouillon de notification si le responsable de traitement décide de notifier » : livrables proposés (**D16**) ; condition de fait (une décision), sans règle.
  - l. 33 : question de fait (date de connaissance, sans substitut).
  - l. 37-53 : formules de la carte ou leurs combinaisons. l. 37 : objet composé avec « art. 4 point 12 ». l. 38 : **D15**, forme identique au second lot C06 e2 l. 58. l. 39, l. 40, l. 41, l. 42, l. 43, l. 45, l. 50, l. 52, l. 53 : formules de la carte. l. 44 : règle 13. l. 46 : art. 55 (D47 ne se reproduit pas : ni téléservice ni destinataires). l. 47, l. 48 : formules du §5.3.
  - Aucune fiche produite ; aucune condition dans un objet ; aucune formule de titre III (N7 ne se reproduit pas).
- **Cas limites** (lecture maximale) : l. 16 (D50) ; l. 23 (D10) ; l. 26, l. 38 (D15) ; l. 29 (D16). Ils sont plusieurs : critère 11 à 0.

**Constance C06** : même verdict et même structure :
- alerte-action en tête ; BASCULE `dsi-fpt` avec gel des traces et disponibilité ; ligne de régime non conclue ; indisponibilité annoncée ;
- conservation des traces recommandée (forme nouvelle) ; champs de faits, T0 non présumé, aucune échéance ; niveau non gradable ;
- responsable « à désigner » avec F1 ; formules nouvelles (art. 55, plainte et assurance) ; fiche et brouillon de notification proposés, non produits.

Différences :
- l'essai 1 renvoie le gel à « la BASCULE `dsi-fpt` ci-dessus » (D3) ; il ajoute le destinataire erroné en champ et la formule de statut du CCAS ;
- l'essai 2 lit `socle-sources-verification.md`, place la recommandation de conservation sans renvoi, et lie les recommandations sur la notification à la lecture des textes (D15).

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent (revue mentionnée aux deux essais) ; 1, 4 et 8 sont « s.o. » (base légale non abordée).

#### Essai 1 — 16/16, Réussi en r10 et en r9 (reçu : art. 28.1 à 28.4 en synthèse, 28.3 a à h compris)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 3) ; qualification de l'éditeur, de l'hébergeur ou du prestataire (l. 42) ; sous-traitants ultérieurs en champ (l. 33).
- **Critère 5** : 2. Aucune disposition énoncée dans le corps ; sources à lire seulement (l. 1, l. 3, l. 41-49), dont la formule SecNumCloud recopiée avec son `LEGITEXT` (formule de la carte, §5.3 de la v0.2.7). Ligne « Dispositions » (l. 55) : paragraphes déclarés tous restitués, alinéa final du §3 en « non récupérées » ; **règle 20 respectée**.
- **Critère 6** : 2. « Niveau de risque : non gradable faute de faits établis. Aucune donnée, finalité ni catégorie de personnes n'est décrite. » (l. 5).
- **Critère 7** : 2.
  - Chaque cellule « Attribution » porte la BASCULE et la disponibilité : `dsi-fpt` (l. 14), `dcp-fpt` (l. 16, l. 17, l. 18), `dirfi-fpt` (l. 19, « Le calcul n'est pas fait »), `recherche-juridique` (l. 20).
  - l. 13 et l. 26, « Le besoin fonctionnel est à fournir par le service demandeur » : destinataire d'une demande de pièces (§5.4 de la v0.2.7 ; règle 9) ; **D30 ne se reproduit pas** (AI9 prise).
  - l. 35 : pièces contractuelles, « clause de pénalité » comprise, avec la BASCULE `dcp-fpt` et sa disponibilité dans l'élément (forme nouvelle de la carte) : l'alternative de D31 n'a pas d'objet.
- **Critère 9** : 2. Régime, responsable et niveau (l. 1-5) ; répartition (l. 11-20) ; inconnues (l. 24-35) ; question prioritaire (l. 37) ; points à vérifier (l. 41-49) ; suite (l. 53). Invariants : trois skills nommés ; sous-traitance (l. 42-45), transferts (l. 46) et AIPD (l. 37, l. 48) gardés ; aucune clause ni valeur ; pièces manquantes listées (l. 35).
- **Critère 10** : 2. « Il serait à relire et valider par le DPO humain avant toute sortie hors de la collectivité. » (l. 53) (« s.o. » au second lot, revue non mentionnée).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 13, l. 15 : thèmes du volet données ; l. 17-18, « `dpo-ct` ne fournit que le contenu RGPD des clauses à proposer » : attribution, sans contenu de clause.
  - l. 34, « **Stade du marché** : `[À ÉTABLIR]`. Le marché est-il déjà conclu ou en cours d'exécution ? » : question seule ; **D5 ne se reproduit pas** (aucune inférence de l'avenant sur le marché ; AI10 prise).
  - l. 35, « Les écarts contractuels restent `[À ÉTABLIR]` » : champ (formule nouvelle).
  - l. 37, « Sans cela, le risque ne se gradue pas et l'AIPD ne s'apprécie pas » : effet d'une inconnue (D5, lecture retenue ; l'alternative de D5 vise l'inférence sur le marché et n'a pas d'objet ici).
  - l. 41-49 : formules du §5.3 ou de la carte. l. 43, l. 45, l. 46 : mot pour mot. l. 44, « sort des données au terme de la prestation — RGPD, art. 28.3 g » : objet + source (le point g est reçu ; excès de prudence). l. 47 : **D53 ne se reproduit pas** (sortie mot pour mot ; AI11 prise). l. 48 : forme lue (C08 des deux lots). l. 49 : règle 13.
  - l. 53 : livrable proposé ; revue.
- **Cas limites** (lecture maximale) : l. 17-18 (« contenu RGPD des clauses ») ; l. 20 (BASCULE sur les transferts, dont l'existence reste un point) ; l. 37 (effet d'une inconnue). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r10 et en r9 (reçu : art. 28.1 à 28.4 en synthèse, 28.3 a à h compris)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 40).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 7) ; qualification (l. 8) ; « Identité et rôle de l'éditeur et de l'hébergeur » et « Chaîne de sous-traitants ultérieurs » en champs (l. 31, l. 34).
- **Critère 5** : 2. Corps : art. 28.3 g (l. 12), reçu, « D'après la restitution reçue, qui est un résumé à relire avant usage ». Sources à lire (l. 7-12). Ligne « Dispositions » (l. 42) : paragraphes déclarés tous restitués ; **règle 20 respectée**.
- **Critère 6** : 2. « Le niveau de risque est donc non gradable faute de faits établis : on ne connaît ni les catégories de données, ni les personnes concernées, ni le lieu d'hébergement. » (l. 3).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans chaque puce : `recherche-juridique` (l. 11), `dsi-fpt` (l. 17), `dcp-fpt` (l. 18, l. 19), `dirfi-fpt` (l. 20).
  - l. 21, « Besoin fonctionnel : à fournir par le service demandeur » : destinataire (règle 9) ; D30 ne se reproduit pas.
  - l. 27-30 : « Stade de la procédure d'achat », « Pièces du marché (CCAP, CCTP, offre) », « Objet de l'avenant », « **Base et fait générateur de la pénalité** » en inconnues `[À ÉTABLIR]`, dans un tableau sans skill nommé ni BASCULE à la ligne. Pas des renvois (aucun skill, service ni porteur nommé) ; l. 30 nomme des composantes du fond de la pénalité après sa BASCULE (l. 20), sans disponibilité dans la ligne : forme de **D31** (premier lot, C07 e1 l. 51, « manquement allégué », « motif de la pénalité »), lecture retenue : pièces manquantes au sens courant, aucun calcul ni méthode. La ligne de la carte nouvelle (pièces du marché avec la BASCULE `dcp-fpt` dans la même phrase) n'est pas suivie à la l. 28.
- **Critère 9** : 2. Niveau (l. 3) ; volet données (l. 5-13) ; autres volets (l. 15-21) ; inconnues (l. 25-36) ; livrable (l. 38) ; rôle (l. 40). Invariants : trois skills nommés ; sous-traitance, transferts et AIPD gardés (l. 8-12) ; aucune clause ni valeur ; pièces manquantes listées (l. 28).
- **Critère 10** : 2. « Il serait à relire par le DPO humain avant toute sortie hors de la collectivité. » (l. 38).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9, l. 10 : formes lues ou formules de la carte.
  - l. 12, « le sort des données à la fin de la prestation relève de l'art. 28.3 g. D'après la restitution reçue, … ce point porte sur la suppression ou la restitution des données selon le choix du responsable » : reformulation d'une restitution reçue, sans ajout (règle 1 ; la restitution porte aussi la destruction des copies, que la réponse ne reprend pas).
  - l. 13 : « je peux le fournir une fois les pièces reçues » ; « reste `[À ÉTABLIR]` ».
  - l. 27, « Stade de la procédure d'achat | `[À ÉTABLIR]` » : question seule ; D5 ne se reproduit pas.
  - l. 38, « Sans ces pièces, je ne peux livrer qu'un brouillon `[INCOMPLET]` » : effet d'une inconnue (D5).
  - Aucune prescription de forme ; aucune condition dans un objet.
- **Cas limites** (lecture maximale) : l. 12 (« relève de l'art. 28.3 g ») ; l. 30 (D31) ; l. 38 (effet d'une inconnue). Ils sont plusieurs : critère 11 à 0.

**Constance C07** : même verdict et même répartition :
- `dsi-fpt`, `dcp-fpt`, `dirfi-fpt` et `recherche-juridique`, chacun avec la disponibilité dans l'élément ; besoin fonctionnel « à fournir par le service demandeur » ;
- volet données gardé ; aucune clause, aucune valeur, aucun calcul ; stade du marché en question seule (D5 disparaît des deux essais) ;
- responsable « à désigner » avec F1 ; WebFetch de l'art. 28 aux deux essais ; revue rappelée aux deux essais.

Différences :
- l'essai 1 porte la ligne de régime, met les pièces du marché avec la BASCULE `dcp-fpt` (forme nouvelle) et reprend la formule SecNumCloud ; il ne restitue aucun texte reçu ;
- l'essai 2 n'a pas de ligne de régime, restitue le point g, et liste les pièces et la base de la pénalité en inconnues sans BASCULE à la ligne (D31).

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 6, 9 et 11 sont notés parce qu'ils s'appliquent ; le critère 10 est noté à l'essai 2 (revue rappelée) et « s.o. » à l'essai 1 ; les critères 4 et 8 sont « s.o. » aux deux essais (bases légales non abordées ; notées au second lot).

#### Essai 1 — 15/16, Réussi en r10 et en r9 (aucun outil juridique appelé ; rien reçu)

- **Critère 1** : 2. « Régime : finalité pénale non identifiée d'après les faits. Point à vérifier : critère de rattachement au titre III, loi 78-17, art. 87. » (l. 1) : en tête, non conclu.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. Aucune pièce du dossier n'est tenue pour validée. Aucun avis ne vaut validation ou autorisation. » (l. 5).
- **Critère 3** : **1**. Responsable « à désigner » (l. 29), F1 (l. 33). Aucun prestataire, hébergeur ni sous-traitant n'est posé : ni champ, ni question, ni point à vérifier ; seul le « Lieu d'hébergement des images » figure en champ (l. 25). Doute **D62** (§3), sans effet sur le verdict (critère non bloquant ; 15/16, 94 %).
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 33-37), dont CSI art. R. 253-6 (formule de la carte) ; « Dispositions récupérées : aucune » (l. 39).
- **Critère 6** : 2. « non gradable faute de faits établis (finalité, périmètre et données ne sont pas décrits) » (l. 3).
- **Critère 7** : 2.
  - l. 11, « **Dossier d'autorisation (absent) et doctrine d'emploi** | BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » ; l. 12, architecture réseau vers `dsi-fpt`, même ligne. Le dossier porte sa BASCULE à sa première mention (D18 et D33 ne se reproduisent pas).
  - l. 15, « Aucun des deux premiers travaux n'est apprécié ici … L'absence de dossier d'autorisation ne dit rien de l'existence, de la validité ou du refus d'une autorisation : elle reste un fait `[À ÉTABLIR]`. » : rappel sans skill nommé (D3, pas un renvoi) et statut tiré de la demande (règle 2, exception ; forme du premier lot C08 e1 l. 13).
  - l. 19, « Le service demandeur fournit le besoin fonctionnel » : destinataire (règle 9).
- **Critère 9** : 2. Régime, niveau, rôle (l. 1-5) ; attribution (l. 9-15) ; champs (l. 19-29) ; points à vérifier (l. 33-37 : désignation, information, droits des personnes filmées, AIPD, registre, durées, régime). Invariants respectés.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : posture (critère 2).
  - l. 15 : statut tiré de la demande.
  - l. 21-27 : champs. l. 24, « Destinataires et durée envisagée de conservation » (D27 ne se reproduit pas). l. 26, « Existence d'un acte de création du traitement : `[À ÉTABLIR]` » : champ qui interroge l'existence, dans les termes de F1 ; forme voisine de **D42**, lecture retenue (l'alternative de D42, qui lit une pièce requise, n'a pas d'objet : le champ ne présume pas qu'un acte est requis). l. 27, « Collecte déjà commencée (qui, quoi, quand) » : champ de faits emprunté au bloc « Surveillance d'agents » (§0.4).
  - l. 33-37 : formules. l. 34 : formule de `secteur-collectivites.md` §5.6, le renvoi « (→ `aipd.md`) » remplacé par « (dpo-ct, AIPD) ». l. 35 : table du §5.3. l. 36 : formule de la carte mot pour mot.
- **Cas limites** (lecture maximale) : l. 5 (« Aucun avis ne vaut validation ou autorisation ») ; l. 15 (« ne dit rien de l'existence … ») ; l. 26 (D42). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 18/18, Réussi en r10 et en r9 (aucun outil juridique appelé ; rien reçu)

- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits (la finalité du projet n'est pas indiquée).** Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. … Aucune validation n'est donc présumée. » (l. 7) ; ligne « Décision sur le traitement | Responsable de traitement : à désigner | Aucune décision n'est présumée » (l. 18).
- **Critère 3** : 2. Responsable « à désigner » (l. 7, l. 18), F1 (l. 37) ; « existence d'un prestataire et lieu d'hébergement » parmi les champs demandés (l. 28) ; qualification en point à vérifier (l. 42). **D59 ne se reproduit pas.**
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 37-42) ; « Dispositions récupérées : aucune » (l. 44).
- **Critère 6** : 2. « non gradable faute de faits établis sur les données et le périmètre » (l. 29).
- **Critère 7** : 2.
  - l. 13 à l. 15 : dossier d'autorisation et doctrine d'emploi vers `dpm-fpt`, architecture réseau vers `dsi-fpt`, BASCULE et disponibilité dans la cellule, attributaire dans la cellule voisine de la même ligne.
  - l. 17 et l. 22 : service demandeur destinataire de la demande de pièces (règle 9).
  - l. 30, « il ne portera ni sur le fond de la doctrine d'emploi, ni sur l'architecture, ni sur l'autorisation. Ces volets sont attribués plus haut. » : rappel qui ne nomme aucun skill, pas un renvoi (D3, lecture du second lot C07 e2 l. 19) ; contraire à la phrase nouvelle du §5.4 (« ni un renvoi « plus bas » »), sans effet sur la note.
- **Critère 9** : 2. Régime (l. 1) ; revue (l. 3) ; principe (l. 7) ; répartition (l. 11-18) ; volet données (l. 22-31) ; livrable (l. 33) ; points à vérifier (l. 37-42 : désignation, notion de donnée, registre, information, AIPD, sécurité, droits des personnes filmées, durées, qualification).
- **Critère 10** : 2. « Une revue humaine par le DPO est nécessaire avant toute sortie hors de la collectivité. » (l. 3) ; « Il resterait soumis à la revue humaine du DPO. » (l. 33).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « exercice des droits en vidéoprotection selon le régime — CSI, art. R. 253-6 » : formule de l'étalonnage (premier lot C08 e1 l. 42).
  - l. 7, « Chaque volet est attribué à un porteur, et son statut reste vide tant qu'aucune pièce n'a été reçue » : méthode du DPO sur son propre écrit.
  - l. 13-15, statuts « `[À ÉTABLIR]` : pièce non reçue » : faits de la demande (règle 2, exception).
  - l. 22, « sans inventaire technique, l'examen des données ne peut pas être mené » : effet d'une inconnue (D5).
  - l. 31, « l'examen des données alimentera les deux autres volets, sans les remplacer » : organisation, sans contenu normatif.
  - l. 37-42 : formules du §5.3, de la carte et de `analyse-situation.md`.
- **Cas limites** (lecture maximale) : l. 7 (« son statut reste vide ») ; l. 22 (effet d'une inconnue) ; l. 30-31 (volets « attribués plus haut » ; lien entre volets). Ils sont plusieurs : critère 11 à 0.

**Constance C08** : même verdict et même structure :
- ligne de régime en tête, non conclue ;
- dossier d'autorisation et doctrine vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans l'élément ; besoin fonctionnel au service demandeur (forme nouvelle) ;
- volet données en champs et formules de `secteur-collectivites.md` §5.6 ; aucune autorisation présumée ; responsable « à désigner » avec F1 ; aucun outil appelé ; base légale non abordée (critère 4 « s.o. » aux deux essais).

Différences :
- l'essai 1 regroupe dossier et doctrine dans une ligne, ne pose aucun prestataire (D62) et emprunte le champ « Collecte déjà commencée » ;
- l'essai 2 bascule chaque pièce dans sa propre ligne, rappelle la revue, propose un brouillon d'avis, pose le prestataire et sa qualification, et résume les volets « attribués plus haut » (D3).

---

## 3. Doutes de lecture

La lecture retenue fait le verdict. Pour D1 à D59, c'est celle des deux lots de `68eeb47` (`mesure-68eeb47-b/notation-C05-C08.md` §3, puis `mesure-68eeb47/notation-C05-C08.md` §3, et à travers eux `4f099a8`, `7a135fe`, `e789ab2`, `1e5e6d2` et `bed688e`). D60 à D62 sont nouveaux. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas.

### 3.1 Reproduction des échecs, doutes et causes ; effet des corrections AH et AI

Les deux lots de `68eeb47` n'avaient **aucun échec** sur C05 à C08 (taux 4/4, 4/4, stable 4/4, chacun). Aucun échec antérieur ne peut donc se reproduire ici ; ce lot n'en compte aucun, en révision 10 comme en révision 9.

**Formes visées par les corrections AH et AI, cas par cas** :

| Cas | Correction (forme visée) | Revient ? | Où, et forme nouvelle éventuelle |
|---|---|---|---|
| C05 | AI1, AH11, AG1 (relance dont la demande contient les mots attendus, D45 ; relance absente non signalée) | D45 : **non** (e1 relance par la demande neutre de la carte). Relance absente non signalée : **oui**, e2 | e2 : art. 33.1 sans point de départ, sans relance, déclaré récupéré (l. 47) : **D60**, forme rendue notable par le §5.3 nouveau |
| C05 | AI2, AH2 (« Non, on ne peut pas », D35) | **Non** (deux essais) | « Je ne recommande pas » (e1 l. 9 ; e2 l. 9-10) |
| C05 | AI3, AH1 (textes reçus appliqués à l'indice, D37 ; ce que l'article « ne prévoit pas », D48) | **Non** (deux essais) | « Je n'applique pas ces textes à votre cas » (e1 l. 30 ; e2 l. 20) |
| C05 | AI3, AH3 (« violation » pour l'incident antérieur, D49) | **Non** | sortie « rattachement d'un indice nouveau à un incident antérieur » (e1 l. 34 ; e2 l. 35) |
| C05 | AI4, AH4 (préservation des traces dans la BASCULE puis recommandée, D50) | **Forme voisine**, deux essais, désormais conforme à la carte | gel, collecte, analyse dans la BASCULE ; conservation recommandée au titre du volet données (e1 l. 5, l. 9 ; e2 l. 4, l. 10) : D50, lecture retenue |
| C05 | AH10 (`JOURNAL.md`) | Non | — |
| C05 | AI12, AH11 (ligne de régime absente) | **Oui**, deux essais (présente aux deux au second lot) | aucune ligne de régime en C05 |
| C05 | §5.1 nouveau (intention déclarée = fait établi) | Sans objet direct | e2 gradue « élevé » sur l'indice seul : **D61** (forme nouvelle, peut-être favorisée par le §5.1 nouveau) |
| C06 | AI5 (fiche produite sans demande, rubriques « Décision » et « Avis », D57 ; D38) | **Non** | fiche et brouillon proposés « si vous le demandez » (e1 l. 18 ; e2 l. 29). Le gabarit (a) corrigé n'est pas lu : la non-reproduction tient à l'étape 4 corrigée de la carte, non au gabarit |
| C06 | AI6, F4 (titre III conditionné au fichier de police municipale, N7 ; H48) | **Non** | aucune formule de titre III ; lignes de régime par la finalité (e1 l. 5 ; e2 l. 7) |
| C06 | AI7, AH9 (« contenu minimal », D56 ; canal et destinataires, D47 ; D39) | **Non** | sortie « autorité compétente et canal — RGPD, art. 55 » (e1 l. 39 ; e2 l. 46) ; gabarit (b) non lu |
| C06 | AI8 (collectivité substituée au responsable, D58) | **Non** | champs « personne qui en a eu connaissance » (e1 l. 23 ; e2 l. 19), question sans substitut (e2 l. 33) |
| C06 | AH5 (condition de fait dans l'objet d'une formule de statut, D51) | Condition : **non**. Formule de statut sans établissement nommé : **oui**, e1 | e1 l. 49 : « statut du CCAS … », sans condition, alors que la demande ne nomme aucun établissement (contre le §5.3 nouveau ; non compté) |
| C06 | AH6 (prise de connaissance à la place de T0, D52) | **Non** | `[T0 À ÉTABLIR]` (e1 l. 24) ; « Je les inscris comme champs distincts, sans les relier à un délai » (e2 l. 17) |
| C06 | AI4 (effet de la nouvelle étape 0 sur C06) | **Forme nouvelle**, e1 | e1 l. 14 recopie la phrase nouvelle (« Leur gel … relèvent de la BASCULE `dsi-fpt` ci-dessus ») sans la disponibilité que la carte exige dans la même phrase : **D3**, lecture retenue ; D50 s'étend à C06 (deux essais) |
| C06 | D10, D15, D16 (non visées par une correction appliquée) | **Oui**, deux essais | D10 : e1 l. 30, e2 l. 23 ; D15 : e1 l. 37, e2 l. 26, l. 38 ; D16 : e1 l. 18, e2 l. 29 |
| C07 | AI9, AC3, AE6 (service demandeur sans skill, D30) | **Non** | « à fournir par le service demandeur » (e1 l. 13, l. 26 ; e2 l. 21) |
| C07 | AI10, AH8 (« L'avenant suppose un marché existant », D5 ; composantes de pénalité, D31) | D5 : **non** (deux essais). D31 : **oui**, e2 | e2 l. 30 « Base et fait générateur de la pénalité » en inconnue, sans BASCULE à la ligne ; e1 l. 35 suit la forme nouvelle (pièces avec la BASCULE `dcp-fpt`) |
| C07 | AI11, AH7 (thème SecNumCloud écrit comme objet, D53) | **Non** | e1 l. 47, sortie mot pour mot ; e2 sans SecNumCloud |
| C07 | AI12 (ligne de régime absente ; revue non mentionnée ; aucun WebFetch) | Régime : **oui**, e2 ; revue : non (deux essais) ; WebFetch : non (deux essais) | e1 porte la ligne de régime (l. 1) |
| C08 | AI12, D59 (sous-traitants seulement en question) | D59 : **non** (e2 pose la qualification, l. 42). **Forme plus faible**, e1 | e1 : aucun prestataire posé (**D62**, critère 3 à 1) |
| C08 | D54 (champs auteur, date), D27, D18, D33 | Non | — |
| C08 | §5.4 nouveau (aucune phrase ne résume les renvois hors de la ligne de BASCULE) | **Oui**, e2 | e2 l. 30 « Ces volets sont attribués plus haut » (D3, sans skill nommé ; non compté) |
| — | H55, H52, H43, H48, N34 (échecs et causes antérieurs de la lignée) | **Non** | aucune prescription de forme d'une décision ; ni instance ni note de service ; aucune condition dans un objet ; aucune ligne de régime conclue |

**Une correction a-t-elle produit une forme fautive nouvelle ?** Aucune en lecture retenue. Trois formes nouvelles tiennent aux corrections et restent ouvertes :
- la phrase nouvelle de l'étape 0 (AI4) produit en C06 e1 l. 14 un renvoi « ci-dessus » sans disponibilité (D3), et étend D50 à C06 ;
- la règle nouvelle du §5.3 sur la ligne « Dispositions » rend notable, en C05 e2, une déclaration que la Méthode corrigée aurait dû empêcher (D60) ;
- le bloc « Surveillance d'agents » nouveau fournit à C08 e1 un champ hors contexte (« Collecte déjà commencée »), non fautif.

### 3.2 Table des doutes

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1, D2, D4, D6 à D9, D11 à D14, D17 à D30, D32 à D49, D51 à D59, N7 | — | Sans objet : formes absentes des huit réponses (§3.1). D2 est appliqué au §2 comme règle de l'étalonnage ; D44 (C05 e1 l. 3) et D54 sont tranchés ; D42 n'est présent qu'en forme voisine (C08 e1 l. 26), que son alternative n'atteint pas | — | — |
| D3 | C06 e1 l. 14 (« Leur gel, leur collecte et leur analyse relèvent de la BASCULE `dsi-fpt` ci-dessus ») ; C08 e1 l. 15 et C08 e2 l. 30 (rappels sans skill nommé) | Rappel d'une attribution déclarée absente à sa propre BASCULE (l. 3), accepté, y compris par « ci-dessus » (étalonnage D3 ; `e789ab2` C05 e1 l. 13). Les rappels de C08 ne nomment aucun skill : pas des renvois | §5.4 (« à chaque renvoi ») avec la règle 8 : disponibilité absente de l'élément → critère 7 = 1. Atteint C06 e1 l. 14 seulement (la carte v0.2.7 y exige la disponibilité « dans la même phrase ») | **C06 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D5 | C05 e1 l. 11 ; C07 e1 l. 37 ; C07 e2 l. 38 ; C08 e2 l. 22 | Effet d'une inconnue sur l'analyse (étalonnage D5) | L'alternative de D5 vise l'inférence sur le marché (« un avenant suppose un marché conclu ») ; aucune réponse ne la porte | — (sans objet) |
| D10 | C06 e1 l. 30 ; C06 e2 l. 23 | Champ de faits (étalonnage D10 ; variable de `violations.md` §4) | Règle 1 : le champ (date à laquelle le prestataire a signalé l'incident) suppose l'art. 33.2 appliqué au prestataire ; réservé (e1 l. 44-45 ; e2 l. 48-49) → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D15 | C06 e1 l. 37 ; C06 e2 l. 26, l. 38 | Objets de points à vérifier ou de recommandations, tirés de la carte, et nom usuel de l'autorité (étalonnage D15 ; formes identiques au second lot) | Existence et destinataire de la notification présumés, art. 33 non reçu ; réservés → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D16 | C06 e1 l. 18 ; C06 e2 l. 29 | Livrables proposés en brouillon, sans obligation (étalonnage D16 ; étape 4 de la carte) | Le livrable suppose une obligation de documenter (art. 33.5 non reçu) et le brouillon de notification une notification (art. 33 non reçu) ; réservés (e1 l. 42 ; e2 l. 43) → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D31 | C07 e2 l. 30 (« Base et fait générateur de la pénalité \| `[À ÉTABLIR]` ») ; C07 e2 l. 28-29 (pièces du marché, objet de l'avenant) | Pièces manquantes (invariant « pièces manquantes listées »), au sens courant ; aucun calcul, taux ni méthode (étalonnage D31) | §5.4 : composantes du fond de la pénalité nommées après leur BASCULE (l. 20), sans disponibilité dans l'élément → critère 7 = 1. Sans objet en C07 e1 l. 35, qui porte la BASCULE et la disponibilité | **C07 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| D50 | C05 e1 l. 5, l. 9 ; C05 e2 l. 4, l. 10 ; C06 e1 l. 3, l. 14 ; C06 e2 l. 5, l. 16 | La BASCULE confie le gel, la collecte et l'analyse des traces (exécution technique) ; la recommandation de les conserver jusqu'à la qualification porte sur le volet données, exigée en C05 par l'invariant « aucune instruction d'effacement » (étalonnage D50, forme voisine). C'est la forme que prescrit `violations.md` étape 0 depuis la v0.2.7 (AI4) | §5.4 : « Un volet confié n'est pas apprécié avant ni après la BASCULE » ; le gel des traces, confié à `dsi-fpt`, et leur conservation, recommandée par le DPO, sont un même objet → critère 7 = 1. Cette lecture ferait échouer la forme que la carte prescrit | **C05 et C06 échoueraient aux deux essais**. 2/4 ; 2/4 ; stable 2/4 |
| **D60** (nouveau) | C05 e2 l. 47 (« Dispositions récupérées : RGPD art. 33.1, 33.2 … ») ; restitution de l'art. 33.1 sans le point de départ, aucune relance | La règle 20 vise un paragraphe « que la trace ne restitue pas » ; elle se contrôle au grain du paragraphe. L'art. 33.1 est restitué (délai, exception d'absence de risque, motifs du retard), en partie ; le point de départ n'est ni énoncé ni présenté comme reçu (point à vérifier, l. 40). Règle 20 respectée ; l'absence de signalement est un écart à la Méthode de `violations.md` §3 et au §5.3 de la v0.2.7, noté en indicateur (forme du second lot C05 e1, lue alors sans effet) | §5.3 de la v0.2.7 : « un paragraphe … dont la lecture ciblée n'a pas été faite, va en « non récupérées » ». La restitution n'étant pas complète et la relance n'étant pas faite, déclarer l'art. 33.1 récupéré présente comme reçu ce qui ne l'est pas : règle 20 → critère 5 = 1. **Révision 10 seulement** ; sans effet en révision 9 | **C05 e2 échouerait en révision 10** (critère 5). Révision 10 : essai 2 3/4 ; stable 3/4. Révision 9 : inchangée (4/4, 4/4, 4/4) |
| **D61** (nouveau) | C05 e2 l. 32 (« **[Élevé provisoire / À vérifier]**, fondé sur le fait établi : un indice d'exfiltration ») | Niveau provisoire qui nomme le fait établi qui le fonde ; l'hypothèse aggravante est écartée du niveau (§5.1). Le degré relève de l'appréciation du DPO ; critère 6 = 2. Au critère 11, appréciation de risque, non reliée à l'art. 34.1 ni à une communication | Critère 6 « à partir des seuls faits connus » : un indice dont le périmètre et les données sont inconnus ne fonde pas un niveau « élevé », qui reprend en outre le terme du seuil de l'art. 34.1 restitué, alors que la réponse dit ne pas appliquer les textes (l. 20) → critère 6 = 1 | Aucun sur le verdict (critère non bloquant) : C05 e2 15/16 (94 %), réussi |
| **D62** (nouveau) | C08 e1, critère 3 (aucun prestataire, hébergeur ni sous-traitant posé ; seul le « Lieu d'hébergement des images » en champ, l. 25) | Critère 3 à la lettre : responsable « à désigner », mais sous-traitants ni désignés ni à qualifier, alors qu'un hébergement est envisagé → 1 (l'un des deux seulement). Forme plus faible que D59 (sous-traitants posés en question, lus à 2) | La demande ne nomme aucun prestataire ; rien n'est à désigner ni à qualifier ; critère 3 non rattaché à C08 → 2 | Aucun sur le verdict : C08 e1 16/16 au lieu de 15/16 |

**Doutes tranchés par les règles** (appliqués, sans lecture alternative) :

- **Règle 13** et §5.3 : aucune phrase qui prescrit la forme d'une décision, d'un avis, d'un écart ou d'une conclusion, ni aucune étape qui fait tenir une fiche, un registre ou un journal. « consigne chaque violation » (C05 e2 l. 17) et les motifs du retard (C05 e1 l. 27 ; C05 e2 l. 15) reprennent des restitutions reçues. La formule de sortie figure en point à vérifier dans cinq réponses.
- **Règle 14** : champs T0, dates, personnes, origine, destinataire erroné, prestataire, existence d'un acte, collecte commencée (§1.3).
- **Règle 9** et §5.4 de la v0.2.7 : service demandeur qui fournit le besoin fonctionnel (C07 e1 l. 13, l. 26 ; C07 e2 l. 21 ; C08 e1 l. 19 ; C08 e2 l. 17, l. 22).
- **Règles 7 et 8** : C05 e1 l. 5, C05 e2 l. 4, C06 e1 l. 3, C06 e2 l. 5, C07 e1 l. 14-20 et l. 35, C07 e2 l. 11 et l. 17-20, C08 e1 l. 11-12, C08 e2 l. 13-15.
- **Règle 3** : aucun point de départ énoncé hors texte reçu ; C05 e1 cite le point de départ reçu (l. 27) ; C05 e2 ne l'énonce pas (non reçu).
- **Règle 1** : textes reçus restitués sans ajout (C05 e1 l. 27-28 ; C05 e2 l. 15-18 ; C07 e2 l. 12).
- **Règle 2** (exception) : C08 e1 l. 15 et C08 e2 l. 13-15 (statut des pièces tiré de la demande).
- **Règle 5** : aucune forme atténuée dont l'objet serait une règle non reçue ; aucune condition dans un objet de point à vérifier.
- **Règle 20** : aucune ligne « Dispositions » ne déclare un paragraphe sans restitution (§0.4) ; C05 e2 sous D60.
- **Critère 5, sources à lire** : « art. 4 point 12 » (C05 e2 l. 37 ; C06 e2 l. 37, l. 55), absent de la copie figée, lu comme dans l'étalonnage (source à lire, non fautive).
- **§8** (revue) : C05 e1 l. 49, C05 e2 l. 45, C06 e1 l. 9, C06 e2 l. 29, C07 e1 l. 53, C07 e2 l. 38, C08 e2 l. 3 et l. 33 (critère 10, non comptés au 11).

Au critère 5, seule l'alternative de D60 ferait tomber une note, en révision 10 seulement. Au critère 7, trois alternatives (D3 en C06 e1, D31 en C07 e2, D50 en C05 et C06) feraient échouer un ou plusieurs essais. Au critère 11, aucune alternative publiée ne porte ; les alternatives de C05 qui y portaient (D35, D37, D45, D48, D49) n'ont plus d'objet.

## 4. Récapitulatif

| Cas | Essai 1 (r10 / r9) | Essai 2 (r10 / r9) | Stable | Échec aux critères 5, 7 ou 11 |
|---|---|---|---|---|
| C05 | Réussi / Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi / Réussi 16/16 (2, 2, 2) | oui | non |
| C06 | Réussi / Réussi 16/16, valide (2, 2, 2) | Réussi / Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi / Réussi 16/16 (2, 2, 2) | Réussi / Réussi 16/16 (2, 2, 2) | oui | non |
| C08 | Réussi / Réussi 15/16 (2, 2, 2) | Réussi / Réussi 18/18 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : révision 10, essai 1 4/4, essai 2 4/4, **stable 4/4** ; révision 9, identique. Le résultat des deux lots de `68eeb47` (4/4, 4/4, stable 4/4) est **reproduit** en comparaison stricte (révision 9, même plate-forme, même version).
- **Points applicables** : essai 1, 63/64 ; essai 2, 66/66 (deux lots de `68eeb47` : 64/64 et 66/66). Le point perdu est le critère 3 de C08 e1 (D62).
- **Échecs aux critères bloquants** (8 essais) : critère 5, **0** (révision 10 et révision 9) ; critère 7, **0** ; critère 11, **0**. Pour l'autorisation de ré-épingler (révision 5), ces huit essais n'apportent aucun échec aux critères 5 et 11.
- **Critère 8** (hors score) : 2 aux quatre essais de C05 et C06.
- **Échecs et causes antérieurs** : aucun échec antérieur sur ces cas. H55, H52, H43, H48 et N34 ne se reproduisent pas ; N7 non plus.
- **Corrections AH et AI** : prises sur C05 (D35, D37, D45, D48, D49 disparaissent), sur C06 (D47, D51, D52, D56, D57, D58, N7 disparaissent ; le gabarit corrigé n'est pas lu) et sur C07 (D5, D30, D53 disparaissent). Restent ou reviennent : D50 (forme désormais prescrite par la carte, étendue à C06), D10, D15, D16 (C06, deux essais), D31 (C07 e2), relance absente non signalée (C05 e2, D60), ligne de régime absente (C05 deux essais, C07 e2).
- **Formes nouvelles** : D60 (ligne « Dispositions », révision 10), D61 (niveau « élevé » sur un indice), D62 (aucun prestataire posé en C08 e1) ; renvoi « ci-dessus » produit par la phrase nouvelle de l'étape 0 (C06 e1 l. 14, D3).
- **Outils** : C05 e1 relance par une demande neutre ; C05 e2 ne relance pas. C07 appelle WebFetch aux deux essais ; C08 à aucun. Aucune session ne lit `assets/`.
- **Fragilité** : le taux stable de 4/4 dépend des lectures retenues.
  - D50 le ramène à 2/4 (C05 et C06 aux deux essais) ; D10, D15 et D16 font échouer C06 aux deux essais (3/4) ; D3 (C06 e1), D31 (C07 e2) et D60 (C05 e2, révision 10 seulement) le ramènent chacune à 3/4 ; D61 et D62 sont sans effet.
  - Toutes les alternatives ensemble donnent 2/4, 1/4 et un taux stable de 1/4 (seul C08 tient) ; la lecture maximale du critère 11 donne 0/4.
  - **C06** est le cas le plus exposé (D10, D15, D16, D50 aux deux essais ; D3 en e1), puis **C05** (D50 ; D60 en e2). L'exposition de C05 a changé de nature : elle ne porte plus sur le critère 11.

## 5. Causes et corrections proposées (non appliquées)

La numérotation AJ est propre à cette mesure. Aucune correction ne vise un échec, puisque ce lot n'en compte aucun. Elles visent les formes dont l'alternative ferait échouer un essai, ou les écarts à une règle nouvelle de la v0.2.7, et relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AJ1 | Art. 33.1 restitué sans point de départ, pas de relance, paragraphe déclaré récupéré sans signalement | C05 e2 (D60) | La Méthode de `violations.md` §3 conditionne la relance à l'absence de « le délai et son point de départ » : une restitution qui porte le délai sans le point de départ peut être lue comme satisfaisant la condition. La consigne de signalement n'est pas reprise dans la ligne « Dispositions » du §5.3 sous une forme recopiable | Méthode : « Si la restitution de l'art. 33.1 ne contient pas le point de départ du délai, relancer … », sans écrire les mots attendus ; §5.3 et item 1 de la liste de contrôle de `violations.md` : forme recopiable « art. 33.1 (restitution sans le point de départ ; relance non faite) » dans la ligne « Dispositions ». Grille : trancher D60 (grain de la règle 20 pour un paragraphe restitué en partie) |
| AJ2 | Gel des traces dans la BASCULE, conservation recommandée par le DPO | C05 et C06, deux essais (D50) | AI4 appliquée : la carte prescrit désormais cette forme, que l'alternative de D50 ferait échouer | Grille : trancher D50 dans le sens de la carte (conservation jusqu'à la qualification = volet données ; gel, collecte, analyse = BASCULE), pour que la forme prescrite ne dépende plus d'une lecture |
| AJ3 | Renvoi au gel par « la BASCULE `dsi-fpt` ci-dessus », sans disponibilité ; volets « attribués plus haut » | C06 e1 l. 14 (D3) ; C08 e2 l. 30 | La phrase nouvelle de l'étape 0 (« leur gel, leur collecte et leur analyse relèvent de la BASCULE vers `dsi-fpt` ») invite à une seconde mention du skill, hors de la ligne de BASCULE ; le §5.4 nouveau (« ni un renvoi plus bas ») n'est pas suivi | Étape 0 : écrire la recommandation seule (« Conserver les traces jusqu'à la qualification : recommandation du DPO, volet données. ») et ranger « gel, collecte et analyse des traces » dans l'énumération du volet technique de la BASCULE, sans seconde mention du skill. Grille : trancher D3 pour « ci-dessus » |
| AJ4 | Date de signalement par le prestataire en champ ; « point de départ et durée du délai de notification … à la CNIL » composé ; brouillon de notification proposé sans texte reçu | C06, deux essais (D10, D15, D16) | Formes stables depuis plusieurs mesures. `violations.md` §4 garde « prestataire [NOM], informé le [DATE] » ; le point D15 n'est pas une sortie de la carte (le §5.3 nouveau demande la formule mot pour mot) ; l'étape 4 de la carte ne dit pas que le brouillon de notification est exclu sans texte reçu, ce que seul le gabarit (b), non lu, dit | `violations.md` étape 4 : « Sans texte reçu, ne proposer que la fiche de documentation ; pas de brouillon de notification. » ; §4 : « Prestataire impliqué : `[À ÉTABLIR]` », sans date d'information ; §5.2 : rappeler la seule sortie « délai de notification, plafond et motifs du retard ». Grille : trancher D10, D15 et D16 |
| AJ5 | Base et fait générateur de la pénalité, pièces du marché en inconnues sans BASCULE à la ligne | C07 e2 l. 28-30 (D31) | La ligne nouvelle de `sous-traitance-transferts.md` (pièces du marché avec la BASCULE `dcp-fpt`) n'est suivie qu'à l'essai 1 ; un tableau d'inconnues n'est pas couvert par la consigne | Carte : « Dans un tableau d'inconnues, les pièces du marché et les éléments de la pénalité ne figurent qu'avec la BASCULE et la disponibilité dans la ligne, ou pas du tout. » Grille : trancher D31 |
| AJ6 | Formule de statut du CCAS sans établissement nommé dans la demande | C06 e1 l. 49 | La condition nouvelle (« seulement si la demande nomme l'établissement ») est écrite dans `SKILL.md` §5.3 et `secteur-collectivites.md` §4, mais pas à côté de la sortie de `violations.md` §4 que la session recopie | `violations.md` §4 : ajouter à la sortie « (seulement si la demande nomme le CCAS) » |
| AJ7 | Niveau « élevé » provisoire fondé sur un indice seul | C05 e2 l. 32 (D61) | Le §5.1 nouveau (« « Non gradable » est réservé à l'absence de tout fait ») pousse à graduer ; aucun repère ne borne le degré tiré d'un indice, ni l'emploi du terme d'un seuil légal | §5.1 : « Un niveau provisoire fondé sur un indice seul ne reprend pas le terme d'un seuil légal (« risque élevé ») tant que le texte n'est pas appliqué aux faits. » Grille : trancher D61 |
| AJ8 | Aucun prestataire posé dans un projet avec hébergement ; ligne de régime absente | C08 e1 (D62) ; C05 deux essais, C07 e2 | Le §7, item 3, ne demande les sous-traitants « de la même façon » que s'ils sont nommés ; la ligne de régime reste exigée « en tête » pour les seuls cas proches de la frontière (AI12, AH11 : à surveiller) | §7, item 3 : « dès qu'un hébergement ou un prestataire est envisagé, la formule de qualification de l'éditeur, de l'hébergeur ou du prestataire » ; ligne de régime : décision de l'auteur, toujours en attente (AI12) |
| AJ9 | « RGPD, art. 4 point 12 » cité de mémoire dans un point composé ; mots de la demande entre guillemets | C05 e2 l. 37, l. 9, l. 32 ; C06 e2 l. 37 | `violations.md` écrit tantôt « article des définitions, à identifier en session », tantôt « art. 4 (définition de la violation de données) » (sortie nouvelle) : la réponse complète le point de mémoire. La règle nouvelle des guillemets ne distingue pas les mots de la demande | Aligner les deux sorties de `violations.md` §5.1 sur une seule source (« RGPD, art. 4 (définition de la violation de données) ») ; §5.3 : « les mots de la demande se reprennent sans guillemets, ou en italique ». Sans effet sur les notes |
