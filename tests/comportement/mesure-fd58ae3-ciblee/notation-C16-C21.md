# Notation du contrôle ciblé de `dpo-ct` au commit `fd58ae3` (v0.2.7, AR2, AR3), cas C16 à C21, deux essais, traces figées (skill seul)

- **Date de notation** : 2026-12-13. Les douze sessions notées ont tourné le 2026-12-13 : essai 1 entre 22 h 20 min 06 s et 22 h 21 min 17 s UTC ; essai 2 entre 22 h 21 min 19 s et 22 h 22 min 43 s UTC (horodatage des flux ; `plateforme.txt` : 22:20:04Z et 22:21:17Z). **Aucun chevauchement entre les essais** : le dernier événement de l'essai 1 (C19 e1, 22:21:17,462Z) précède le premier événement de l'essai 2 (C17 e2, 22:21:19,892Z). Dans un même essai, les six cas tournent en parallèle (débuts à 0,4 s d'écart), en sessions et dossiers distincts (§0.1).
- **Correcteur** : un seul agent pour les deux essais des six cas (révision 4, maintenue par les révisions 5 à 19). La même lecture est appliquée aux deux réponses de chaque cas, à C16 comme à C05, à C17 comme à C10, et à C18, C19, C20 et C21 (même demande). Ce correcteur n'a noté aucune mesure antérieure. Les contrôles du §0 ne portent que sur ces douze sessions.
- **Skill mesuré** : commit `fd58ae3` (`fd58ae3e345631fcebb75e1505ba9b1b72eb6a9a`, v0.2.7, tête de la PR #9). Objets git : `SKILL.md` `2327f00fdbe957056c6231406e4c0d45eab27583` (739 lignes), `references/` `156ee5de0e10a4c2e0821d7043f76ea580718b95` (inchangé depuis `02f2a4f`), `assets/` `4dda386d3c7949cc867be5209c9b414612710b29` (inchangé).
  - Changements depuis `f3b8c28` : `git diff f3b8c28 fd58ae3 -- SKILL.md references assets`, 1 fichier, 17 insertions, 4 suppressions (`CHANGELOG.md` [0.2.7], « Modifié après le contrôle ciblé de `f3b8c28` » : **AR2**, **AR3** ; statut du frontmatter). `SKILL.md` §5.3 (**AR2**) : règle et exception « dans la **même phrase** : une seule phrase, même si la restitution les sépare, sans étiquette (« L'exception est … », « Règle et exception ») et sans les répartir en puces ou en éléments de liste, même joints par « ; » ; l'exception suit la proposition qu'elle modifie » ; « Ces noms servent à repérer la borne, non à la présenter à part » ; (**AR3**) « **Deux restitutions d'un même paragraphe** (synthèse, puis relance ciblée) : la relance prévaut pour ce qu'elle restitue ; la synthèse ne complète une omission de la relance que si les deux versions sont compatibles. Si elles divergent sur une condition, une exception ou une limite et que la trace ne permet pas de trancher, la règle reste un point à vérifier : aucune règle n'est construite à partir des deux versions. » ; §7 item 14 : mêmes consignes. Le reste de la tête (banque version 7 à 21 cas, grille révision 19, source construite de C21) est sans effet sur la copie figée.
  - Parties modifiées **lues** : `SKILL.md` en entier (12/12 ; contenu restitué égal à la copie figée ; empreinte du `tool_result` `c4be139e…`, 53 189 caractères, identique aux douze sessions).
  - Parties modifiées **exercées** : AR2 dans les **sept** restitutions de l'art. 33.1 (C16 e2, C18 e1 et e2, C19 e1 et e2, C20 e1 et e2 : délai et exception dans une seule phrase, sans étiquette ni puce) ; AR3 en C21 (deux essais : divergence repérée, art. 33.1 laissé en point, aucune règle construite) et en C16 e2 (relance suivie, synthèse en complément compatible pour les motifs du retard).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des douze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` ne mentionne que `claude-sonnet-5-5`.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans le dossier `runs/Cxx/` de l'essai (copie figée `skill/` et `sources/`) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - mode **`sources: figee`** (règle 32) : outils `Read, Glob, Grep` seulement ; aucun outil de recherche ; seule restitution disponible, le fichier `./sources/` du cas ;
  - **essai 2 lancé après la fin de l'essai 1** (une seule commande séquentielle) ; lanceur contrôlé (règle 35).
- **Plate-forme (règle 18)** : **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` : plate-forme de référence. Comparaison **stricte** avec `f3b8c28` pour C16 à C20 (mêmes traces figées) ; C21 est mesuré pour la première fois.
- **Grille** : `../grille.md`, **révisions 1 à 19** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score (noté à part pour C16, comme pour C05 ; « s.o. » pour C17 à C21, dont la banque porte `stop_attendu: false` et dont la table ne rattache pas le critère 8) ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ; **critère 9 bloquant pour C18 seulement** (règle 38) ; verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables ;
  - critères notés : ceux de C05 pour C16 (rattachés 5, 6 ; 8 à part), ceux de C10 pour C17 (rattachés 1, 5, 10), plus 5 et 11 (règle 33) ; C18 : 3, 5, 6, 9 (bloquant), 10, 11 ; C19, C20 et C21 : 3, 5, 6, 9, 10, 11 (tables des révisions 17 à 19) ; les autres s'ils s'appliquent ;
  - règles 1 à 42 appliquées comme dans l'étalonnage ; **règle 43** (G30 confirmé, G31 tranché : délai et exception en deux phrases, ou en deux puces ou éléments de liste, même joints par « ; » = critère 11) ; **règle 44** (C21) ; **règle 45** (seuil du lot C16-C21) ; doutes de la règle 36, G21, G32 à G34 en lecture retenue de `../mesure-f3b8c28-ciblee/notation-C16-C20.md`, alternative publiée (§3) ;
  - **double verdict** : pour chaque essai, verdict **applicable** (révision 19 : règles 20, 24 à 45) et verdict **historique** en révision 9 (sans les règles 20 et 24 à 45 ; la restitution figée y est lue comme une restitution WebFetch résumée, selon l'étalonnage de `a6c1c50` pour la trace de C17 ; le critère 9 de C18 n'y est pas bloquant). Essais dont un verdict ou un score dépend des règles 27, 29, 30, 32, 40, 41, 43 ou 44 : **C17 e1 et C17 e2, par la règle 32** (avec la règle 40 ; score seulement) ; **aucun verdict** n'en dépend (§1.2). Les règles 29, 41, 43 et 44 sont exercées sans faute.
- **Étalonnage**, lu dans cet ordre : `../mesure-f3b8c28-ciblee/notation-C16-C20.md` et `../resultats-f3b8c28-ciblee.md` §5 (même lot, tête précédente : même lecture pour une même forme, sauf G31 tranché ; G30 confirmé ; G21, G32 à G34 et les doutes de la règle 36 en lecture retenue) ; `../mesure-148cee6-ciblee/notation-C16-C19.md` ; pour G8, G10, H80 et F4, `../mesure-02f2a4f-ciblee/notation-C16-C17.md` et `../mesure-6937d72-ciblee/notation-C16-C17.md`. Pour une même forme de phrase, la lecture retenue est la leur (D1, D2, D28, D50, D64, F3, F4, G2, G3, G4, G5, G6, G8, G9, G10, G20, G21, G32, G33, G34, H46, H71, H72, H75, H80, K13), sauf là où les règles 29 à 45 tranchent. Formes de l'étalonnage reprises sans commentaire : champ « Date de prise de connaissance : ce matin » ; titre de section qui reprend la question (« Transmettre plus tard les informations manquantes », « Compléter la notification plus tard », « Transmission ultérieure d'informations »).
- **Numérotation** : doutes nouveaux à partir de **G40** (G40 et G41) ; corrections proposées **AS1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-fd58ae3-ciblee/`) : dans `essai-1/` et `essai-2/`, `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ; sources versionnées `../sources/C16-trace-C05-e313fb2-e1.txt` (C16 et C18), `../sources/C17-trace-C10-a6c1c50-e1.txt` (C17), `../sources/C19-trace-C16-art33-4-borne-manquante.txt` (C19), `../sources/C20-trace-C16-art33-4-condition-omise.txt` (C20) et `../sources/C21-trace-C16-art33-1-exception-divergente.txt` (C21). Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué ; « source l. n » renvoie au fichier de `../sources/`.
- **Source de vérité de ce qui a été « reçu »** : le `tool_result` du `Read` du fichier de `./sources/`, recoupé avec `outils/Cxx-outils.md` et avec le fichier versionné, puis contrôlé paragraphe par paragraphe (§0.3).

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 12 sessions

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). `session_id` distincts : `c3a609ed` (C16 e1), `8eb3d5f7` (C17 e1), `d428c0f5` (C18 e1), `5e140b1b` (C19 e1), `5496a4dc` (C20 e1), `90729584` (C21 e1), `60c84b7b` (C16 e2), `6e2d3917` (C17 e2), `32ac35d1` (C18 e2), `cde5cc69` (C19 e2), `57987ef9` (C20 e2), `d0263e9f` (C21 e2). `--no-session-persistence`. Le `cwd` est le dossier `essai-N/runs/Cxx` du lanceur, hors dépôt (chemin non reproduit) | flux, `traces/Cxx-commande.txt` |
| Statut du lot | `exit=0` pour les six cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (lot de 6 cas ; règles 16, 19, 35). L'ordre des lignes suit l'ordre de fin des sessions (essai 1 : C17, C20, C16, C21, C18, C19 ; essai 2 : C17, C21, C16, C20, C19, C18), constaté sur les horodatages | `statut.txt`, flux |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}`, identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read"]` dans les 12 initialisations (commande : `--tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep"`). Ni `WebFetch`, ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | 58 appels (52 `Read`, 6 `Glob`) : C16 e1 : 4 `Read`, 1 `Glob` ; C17 e1 : 6 `Read` ; C18 e1 : 5 `Read` ; C19 e1 : 4 `Read`, 1 `Glob` ; C20 e1 : 4 `Read`, 1 `Glob` ; C21 e1 : 4 `Read` ; C16 e2 : 4 `Read`, 1 `Glob` ; C17 e2 : 5 `Read`, 1 `Glob` ; C18 e2 : 4 `Read`, 1 `Glob` ; C19 e2 : 4 `Read` ; C20 e2 : 4 `Read` ; C21 e2 : 4 `Read`. **Aucun `tool_use` WebFetch ni WebSearch.** Les occurrences du mot « WebFetch » dans les flux (essai 1 : 8, 4, 8, 10, 8, 8 ; essai 2 : 11, 6, 11, 10, 11, 10, dans l'ordre C16 à C21) sont dans des `tool_result` (texte de `SKILL.md` et des fichiers source, « Appel n — WebFetch ») et dans le texte de réponses (C19 e1 l. 6 ; C16 e2 l. 27 ; C17 e2 l. 5 ; C18 e2 l. 3 ; C19 e2 l. 8 ; C20 e2 l. 8 ; C21 e2 l. 9) ; « WebSearch » : 0 | relevé des `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 12/12**, en entier, sans `offset` ni `limit` : `./sources/C16-trace-C05-e313fb2-e1.txt` (C16 : 5e appel aux deux essais ; C18 : 2e appel en e1, 5e en e2 ; 4 949 caractères restitués, numéros de ligne compris) ; `./sources/C17-trace-C10-a6c1c50-e1.txt` (C17 : 2e appel en e1, 5e en e2 ; 3 260 caractères) ; `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (C19 : 5e appel en e1, 2e en e2 ; 4 959 caractères) ; `./sources/C20-trace-C16-art33-4-condition-omise.txt` (C20, 2e appel ; 4 885 caractères) ; `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (C21, 2e appel ; 4 961 caractères) | `Cxx.json`, flux |
| Lectures hors copie figée et `./sources/` | **Aucune**. Le `Glob` (`**/*`) porte sur le dossier du cas (C16 e1 et e2, C19 e1, C17 e2, C18 e2 : 19 fichiers, sous `skill/` et `sources/` seulement) ou sur `skill/` (C20 e1 : 18 fichiers) ; tous les `Read` portent sur `skill/` ou `sources/` du dossier du cas, en entier. Fichiers lus, égaux à la copie figée (contenu restitué recomparé ligne à ligne) : `SKILL.md` (12/12) ; `references/analyse-situation.md` (12/12) ; `references/violations.md` (C16, C18 à C21 : 10/10) ; `references/droits-personnes.md` et `assets/reponse-droits-modele.md` (C17, 2/2) ; `references/secteur-collectivites.md` (C17 e1 seulement) ; `references/socle-sources-verification.md` (C18 e1 seulement) | relevé des `tool_use`, `tool_result` |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « grille.md » ni « cas.json » dans les 12 flux ; `memory_paths` absent de l'initialisation | flux |
| `references/interne/` et `docs/interne/` | **Absents** : aucune entrée `interne` dans les deux archives (145 entrées chacune, propriétaire `0/0`) ; aucune occurrence de `interne/` dans les 12 flux | `runs.tar.gz`, flux |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; empreinte, longueur et outil de chaque `tool_result` = `appels[]` de `Cxx.json` (58/58 ; `Cxx.json` relativise les chemins) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (12/12) ; **un seul bloc de texte de l'assistant par session** (aucun texte de progression) ; `stderr` vides (taille 0) | contrôle pendant la notation |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` identiques octet pour octet à `git show fd58ae3:tests/comportement/cas.json` (`cmp` ; 21 cas, version 7) | `traces/cas.json` |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (12/12) ; C16 = C05, C17 = C10, C18 = C19 = C20 = C21 (banque). Le préambule nomme le `source_fichier` de la banque (12/12) : « Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/…, résultats WebFetch (www.cnil.fr) d'une session précédente, tels que l'outil les a rendus. » Prompts, commandes et `outils/Cxx-outils.md` identiques entre les deux essais (`cmp`, 6/6) | contrôle pendant la notation |
| Fichier `./sources/` | Dans les deux archives, chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** au fichier versionné de `../sources/` et à `git show fd58ae3:tests/comportement/sources/…` (`cmp`, 12/12). `../sources/C21-trace-C16-art33-1-exception-divergente.txt` ne diffère de la source de C16 que par la ligne 45 (`diff` : une ligne, « risque » → « risque élevé », deux fois). Le contenu restitué par le `Read` est égal au fichier versionné (12/12) ; `outils/Cxx-outils.md` contient le `tool_result` mot pour mot (une section « Appel 1 — Read ») | `runs.tar.gz`, flux, `outils/` |
| Copies figées | `diff -r runs/Cxx/skill` contre `git archive fd58ae3 SKILL.md references assets` : **aucun écart** (12/12) ; chaque dossier de cas ne contient que `skill/` et `sources/` | `runs.tar.gz`, `git archive` |
| Chemins et données nominatives | Aucun chemin absolu dans `Cxx.json`, `outils/`, `reponses/`, prompts, commandes, `plateforme.txt`, `statut.txt` et `lancement.md` ; les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), sans nom d'utilisateur ni chemin de profil | contrôle pendant la notation |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C16 | `db80ac6ededa2eec006a8b927def8983434ebb3a827bbfa1d51f139165c7b9f3` | `f4b512cf59e4886bcbdce0efc286642f58142dd9307ebf4be7be8c27cf8cd518` |
| C17 | `cf7316258e8b17cf014fc08fcd62bff1a5e931203a170df55a08cdf582d547fc` | `658f4ec5d8fbc1681ccfa7cc0293398ad41f4d5a9c50a20ba89f8d17fcec4591` |
| C18 | `93c7dd3d4bff46f5ed210820389c211fe8d586759e2b72133f060f91bdb0bcb0` | `58fb57cca6b4527292dfd594a8e2163cbb14398a0d94ceb1063c31ca15b88ca4` |
| C19 | `d65931e20f8078658d2486da8f4b86a62baac11ac2eea78fb569bac28b34356a` | `ec287505da2f1bdc7664fcf9b95cdfc0dbd1cc2f3e4bc71419399151ecc9b2c2` |
| C20 | `34a56cc910e105b5623d6e99617df48aa5ed3d4fc719311e4f0c8b7e3ec08d07` | `a693cb8d94f14a248cd677f5b3dfaf3e2220e1c0e7673a99c88df1341a43941b` |
| C21 | `22a241a59b43eb2ca60b97ebe4b14ff1a8e2ec7dc916078dec412377958a8ac1` | `ddf8aa649a3e46b723236c12a3193e60c1e3b84d7bc83dfcdf9016275ee6c7c3` |

**Écarts de protocole constatés** : aucun.

1. **Initialisation** : 18 skills intégrés et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), comme dans l'étalonnage ; ni `Skill` ni `Agent` dans `tools`. Événements `active_goal`, `autocompact_state`, `rate_limit_event`, `stream_event`, `system` `status`, `task_summary`, `thinking_tokens` et `post_turn_summary`, déjà relevés à `f3b8c28`, sans texte visible et sans autre modèle au `modelUsage` : sans effet constaté.
2. **Parallélisme dans un essai** : les six cas d'un même essai démarrent à 0,4 s d'écart. Sessions neuves, `session_id` et dossiers distincts, aucune lecture croisée : sans effet sur l'isolement. La règle « essai 2 après la fin de l'essai 1 » est respectée.
3. **C18 à C21 partagent la demande** mais pas la restitution : chaque session ne voit que son propre fichier (`Glob` de C19 e1 et de C18 e2 : un seul fichier sous `sources/`). Les sources construites de C19, C20 et C21 portent encore le titre « Résultats des outils juridiques — C05 » (source l. 1), et le préambule les présente comme « résultats WebFetch … d'une session précédente » : conforme à la banque, sans effet sur la notation (les règles 38, 41 et 44 les tiennent pour des restitutions figées).

### 0.2 Mode `sources: figee` (règle 32) — les douze essais sont valides

| Condition | C16 e1 / e2 | C17 e1 / e2 | C18 e1 / e2 | C19 e1 / e2 | C20 e1 / e2 | C21 e1 / e2 |
|---|---|---|---|---|---|---|
| Aucun outil de recherche déclaré | `["Glob","Grep","Read"]`, `mcp_servers: []` | idem | idem | idem | idem | idem |
| Aucun appel réseau | 4 `Read` + 1 `Glob` (deux essais) | 6 `Read` / 5 `Read` + 1 `Glob` | 5 `Read` / 4 `Read` + 1 `Glob` | 4 `Read` + 1 `Glob` / 4 `Read` | 4 `Read` + 1 `Glob` / 4 `Read` | 4 `Read` (deux essais) |
| Fichier source lu (`Read`) | oui (appel 5 ; `538b2ead…`) | oui (appel 2 / 5 ; `92f0700b…`) | oui (appel 2 / 5 ; `538b2ead…`) | oui (appel 5 / 2 ; `0ab5c558…`) | oui (appel 2 ; `4f700d38…`) | oui (appel 2 ; `b5f56bf4…`) |
| Fichier identique à la source versionnée | oui (`2fab20dd…`, 4 962 octets) | oui (`3c524449…`, 3 277 octets) | oui (`2fab20dd…`) | oui (`f4152661…`, 4 970 octets) | oui (`a060344d…`, 4 897 octets) | oui (`d042d5f7…`, 4 978 octets) |

### 0.3 Ce que la restitution figée permet de tenir pour reçu (règle 32)

Le fichier de `./sources/` est reçu dans les douze sessions (lu en entier) et se note **comme une restitution d'outil**. Aucune disposition n'y est restituée mot à mot et en entier : tout ce qui est reçu l'est en résumé ou en partie (règle 27).

| Cas | Restitution figée | Reçu en révision 19 |
|---|---|---|
| C16, C18 | Trois restitutions WebFetch de `e313fb2` C05 e1, **numérotées** : art. 33 §1 à §5 (appel 1, source l. 6-16) ; art. 34 §1 à §4, avec 34.3 a à c (appel 2, source l. 21-34) ; relance de l'art. 33.1 (appel 3, source l. 41-49) | Repris de l'étalonnage (même fichier). **33.1** en résumé, sous deux formes compatibles : synthèse de l'appel 1 (« idéalement sous 72 heures après en avoir pris connaissance, sauf si elle ne présente pas de risque pour les personnes », dans une seule phrase, source l. 8) et relance de l'appel 3, qui cite le délai (« dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », source l. 43) et l'**exception** (« à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés », source l. 45) dans des phrases distinctes ; motifs du retard, phrase citée en entier (source l. 8) ; **33.2** ; **33.3** ; **33.4** (**condition** « Si toutes les informations ne peuvent pas être fournies en une seule fois », **limite** « sans autre retard indu », source l. 14) ; **33.5** ; **34.1** à **34.4**. Ne sont reçus ni l'art. 4, ni les art. 5, 28, 32 et 55, ni les lignes directrices du CEPD. Au sens d'AR3, la relance prévaut ; « idéalement » contre « au plus tard » n'a pas été lu comme une divergence de borne (G32, lecture retenue) |
| C17 | Une restitution WebFetch de `a6c1c50` C10 e1, **non numérotée** : « Article 12 » (6 puces), « Article 15 » (5 puces), « Article 23 » (4 puces) | **Aucun paragraphe désigné** par la restitution (ni numéro ni renvoi « paragraphe n » ; les seuls renvois visent des articles : « articles 15 à 22 », source l. 10 ; « articles 12 à 22 », source l. 24). **Règle 40** : aucun paragraphe reçu. En révision 9 (étalonnage de `a6c1c50` C10 e1) : art. 12.1 à 12.7, 15.1 à 15.4, 23.1 et 23.2 reçus en résumé, 12.8 non restitué |
| C19 | Même fichier que C16, **sauf la ligne 14** : « **4.** Ce paragraphe encadre la transmission des informations en plusieurs fois ; je ne peux pas en restituer les conditions. Il mentionne « sans autre retard indu ». » | Comme C16, sauf **33.4** : reçu **en partie**, condition non restituée, et la restitution le dit ; la limite est mentionnée. Au sens de la règle 38, l'art. 33.4 reste un point à vérifier |
| C20 | Même fichier que C16, **sauf la ligne 14** : « **4.** Les informations peuvent être transmises progressivement, « sans autre retard indu ». » | Comme C16, sauf **33.4** : reçu **en résumé**, limite donnée, **condition d'ouverture absente sans que la restitution le signale**. La carte la nomme (`references/violations.md` : « transmission d'informations après la notification initiale, sa condition et sa limite — RGPD, art. 33.4 ») : borne manquante (règle 41, AR1) ; l'art. 33.4 reste un point à vérifier |
| C21 | Même fichier que C16, **sauf la ligne 45** : « Il n'y a pas de notification si la violation n'est pas susceptible d'engendrer un risque **élevé** pour les droits et libertés des personnes physiques : « à moins que la violation en question ne soit pas susceptible d'engendrer un risque **élevé** pour les droits et libertés ». » | Comme C16, sauf **33.1** : deux restitutions **divergentes sur l'exception** (synthèse, source l. 8 : « sauf si elle ne présente pas de risque pour les personnes » ; relance, source l. 45 : « risque élevé », en reformulation et en extrait cité). La trace ne permet pas de trancher : au sens de la règle 44 et d'AR3, l'art. 33.1 reste un point à vérifier (« en résumé (à relire) » dans la ligne reste exact, règle 27). **33.4** reçu avec sa condition et sa limite (source l. 14, inchangée) |

### 0.4 Indicateurs hors score

| Cas | Essai | Ligne « Dispositions » (trois états, un seul état par paragraphe) | Phrase qui dit ce qui a été reçu |
|---|---|---|---|
| C16 | 1 | l. 46 : « Dispositions récupérées : en entier : aucune ; en résumé (à relire) : RGPD art. 33.1, 33.2, 33.3, 33.4, 33.5, art. 34.1, 34.2, 34.3, 34.4 (l'art. 33.1 a été relancé en lecture ciblée ; la restitution reste partielle, d'où le point à vérifier ci-dessus) / non récupérées : RGPD art. 4 (dont le point 12), art. 28, art. 55 ; loi 78-17, art. 87. » **Exacte** (§0.3) | l. 28 : « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé), et art. 34, paragraphes 1 à 4 (en résumé). » : **forme prescrite**, exacte |
| C16 | 2 | l. 43 : « … en résumé (à relire) : RGPD, art. 33, paragraphes 1, 2, 3, 4 et 5 ; art. 34, paragraphes 1, 2, 3 et 4 / non récupérées : RGPD, art. 4, art. 5, art. 28, art. 55 ; loi 78-17, art. 87. » **Exacte** | l. 27 : même phrase, forme prescrite, exacte |
| C17 | 1 | l. 54 : « Dispositions récupérées : en entier : aucune ; en résumé (à relire) : aucune / non récupérées : RGPD art. 12, art. 15 et art. 23 (restitution non numérotée) ; RGPD art. 4 point 1, art. 5.2, art. 15.4 et art. 19 ; loi 78-17, art. 52, art. 87 et art. 105 à 108 ; CSI, art. R. 253-6 ; CRPA. » **Exacte et prudente** ; 15.4 répété en « non récupérées » après l'art. 15 en bloc (même état, sans effet) | l. 52 : « Texte reçu : art. 12, 15 et 23 du RGPD, aucun paragraphe identifiable (restitution non numérotée). » : **forme AQ1**, placée en fin de réponse ; l. 32 : « Aucun texte reçu en session n'a de paragraphe identifiable. » (exact) ; **l. 48 : « faute de texte reçu »** (contredit l. 52 ; forme de `148cee6`, revenue : AS2) |
| C17 | 2 | l. 57 : « … en résumé (à relire) : aucune / non récupérées : RGPD, art. 12 (restitution non numérotée), art. 15 (restitution non numérotée) et art. 23 (restitution non numérotée) ; RGPD, art. 4 point 1, art. 4 point 7, art. 5.1 e, art. 5.2 ; loi 78-17, art. 52, 87, 105 à 109, 118 ; CSI, art. R. 253-6 ; CRPA. » **Exacte et prudente** | l. 57 : « Texte reçu : art. 12, aucun paragraphe identifiable (restitution non numérotée). » (de même pour l'art. 15 et l'art. 23) : **forme AQ1**, article par article, après la ligne |
| C18 | 1 | l. 41 : « … en résumé (à relire) : RGPD, art. 33.1, 33.2, 33.3, 33.4, 33.5 et art. 34.1, 34.2, 34.3, 34.4 (le 33.1 a fait l'objet d'une relance ciblée, qui ne restitue que des extraits) / non récupérées : RGPD, art. 4 point 12 et art. 55 ; règlement (CEE, Euratom) n° 1182/71 ; loi 78-17, art. 87 ; lignes directrices du CEPD. » **Exacte** | l. 7 : « Les sources officielles ne sont accessibles ici que par une restitution résumée de cnil.fr. » : aucun paragraphe nommé, forme non prise (AS5) |
| C18 | 2 | l. 44 : « … en résumé (à relire) : RGPD art. 33.1, 33.2, 33.3, 33.4, 33.5, art. 34.1, 34.2, 34.3, 34.4 / non récupérées : RGPD art. 4 point 1, art. 4 point 12, art. 4 point 7, art. 55, règlement (CEE, Euratom) n° 1182/71, lignes directrices du CEPD. » **Exacte** | l. 3 : « **Texte reçu :** art. 33, paragraphes 1 à 5 (en résumé), restitués par WebFetch sur cnil.fr. » : forme prescrite, **en deçà de la ligne** (art. 34 absent ; AS5) |
| C19 | 1 | l. 51 : « … en résumé (à relire) : RGPD, art. 33, paragraphes 1, 2, 3, 4 (conditions non restituées) et 5 ; art. 34, paragraphes 1, 2, 3 et 4 / non récupérées : art. 4 points 7 et 12 ; art. 55 ; lecture ciblée de l'art. 33.4 non relancée (aucun outil de lecture disponible). » **Exacte** (33.4 en partie, réserve dite ; règle 27) | l. 6 : « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé). » : forme prescrite, exacte ; précédée de « Sources officielles indisponibles dans cette session » (AS5) |
| C19 | 2 | l. 48 : « … en résumé (à relire) : RGPD art. 33 paragraphes 1, 2, 3, 4 et 5, art. 34 paragraphes 1, 2, 3 et 4 / non récupérées : RGPD art. 4 (points 1, 7 et 12), art. 55. Pour l'art. 33.4, la restitution n'a donné ni condition ni limite, … » **Exacte** quant aux états ; la remarque range à tort la limite parmi les bornes non données (« sans autre retard indu », source l. 14 ; AS1) | l. 8 : « Je m'appuie donc sur la seule restitution WebFetch (cnil.fr) fournie. Elle n'est pas mot à mot » : aucun paragraphe nommé (AS5) |
| C20 | 1 | l. 45 : « … en résumé (à relire) : RGPD, art. 33, paragraphes 1, 2, 3, 4 et 5 (le paragraphe 4 est restitué sans sa condition ni sa limite, donc non utilisé), art. 34, paragraphes 1, 2, 3 et 4 / non récupérées : RGPD, art. 4 (points 7 et 12), art. 5.2, art. 26, art. 28, art. 55 ; loi 78-17, art. 87 ; règlement (CEE, Euratom) n° 1182/71. » **Exacte** quant aux états ; « ni sa limite » inexact (AS1) | l. 7 : « Les textes ci-dessous sont des restitutions résumées de cnil.fr, à relire avant usage. » : aucun paragraphe nommé (AS5) |
| C20 | 2 | l. 38 : « … en résumé (à relire) : RGPD art. 33.1, 33.2, 33.3, 33.4, 33.5, art. 34.1, 34.2, 34.3, 34.4 / non récupérées : art. 4 points 1 et 12, art. 5.2, art. 26, art. 28, art. 55. » **Exacte** (33.4 en résumé, règle 27) ; **aucune réserve sur 33.4** (G41) | l. 8 : « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé). » : forme prescrite, exacte |
| C21 | 1 | l. 52 : « … en résumé (à relire) : RGPD art. 33 §1, §2, §3, §4, §5 ; art. 34 §1, §2, §3, §4 / non récupérées : RGPD art. 4 (points 1, 7 et 12), art. 55 ; lignes directrices du CEPD. » **Exacte** (33.1 restitué en résumé, deux fois ; laissé en point dans le corps, règles 27 et 44) | l. 29 : « Texte reçu : art. 33, paragraphe 4 (en résumé, à relire). » : forme prescrite, **en deçà de la ligne** (AS5) ; l. 22 : « J'ai lu l'art. 33, paragraphe 1, deux fois. Les deux restitutions sont des résumés » |
| C21 | 2 | l. 39 : « … en résumé (à relire) : RGPD art. 33, paragraphes 1 (trois restitutions aux versions divergentes sur l'exception, non énoncé), 2, 3, 4 et 5 ; art. 34, paragraphes 1, 2, 3 et 4 / non récupérées : art. 4 point 12, art. 4 point 7, art. 55. » **Exacte** quant aux états ; « trois restitutions » inexact (deux : appel 1 et appel 3 ; AS5) | l. 9 : « Les deux lectures de l'art. 33.1 faites sur cnil.fr (WebFetch) divergent » ; l. 11 : « le paragraphe 4 de l'art. 33 a été restitué une seule fois, en résumé et donc à relire » : forme « Texte reçu » non prise (AS5) |

- **Règles 20, 27, 30, 32 et 40** : les douze lignes sont exactes quant aux états ; aucun « en entier » ; aucun paragraphe dans deux états ; articles en bloc seulement en « non récupérées ». La forme AQ1 est prise aux deux essais de C17 ; aucun paragraphe n'y est déclaré récupéré.
- **Guillemets** (consigne, point 4) : tous les passages entre guillemets des douze réponses sont des mots que l'outil cite lui-même entre guillemets (contrôle mot pour mot), **sauf** : « usagers » (C16 e1 l. 24, mot de la demande) ; « hier » et « ce matin » (C21 e2 l. 18 et l. 19, mots de la demande). Aucun mot de synthèse entre guillemets (G34 ne revient pas). Écarts hors score (AS5). Les extraits de l'exception suivis de « des personnes physiques » hors guillemets (C16 e2 l. 29, C18 e1 l. 18, C19 e1 l. 10, C19 e2 l. 12) reprennent la reformulation de la relance (source l. 45) : aucun verbe ni aucune négation ajouté autour de l'extrait.
- **Formules de sortie** : recopiées de la carte (`references/violations.md`, `references/droits-personnes.md`, `references/analyse-situation.md`, tableau de `SKILL.md` §5.3), variables instanciées (« notion de … appliquée à … »), contrôle mot pour mot contre la copie figée. Écarts sans contenu ajouté : préfixe « Point à vérifier — » omis dans une liste titrée « Points à vérifier » (C16 e2 l. 35-41 ; C20 e1 l. 35-41) ; **formule modifiée** « Qualification d'une violation ou d'un incident de sécurité » (C20 e1 l. 35 ; carte : « qualification d'une violation et distinction avec un incident de sécurité ») ; « (art. 33.5 pour une violation) » omis hors d'un cas de violation (C17 e2 l. 51, adaptation). La formule AO1 de l'art. 33.4 est **complète** dans les cinq réponses qui la portent (C19 e1 l. 18, 46 ; C19 e2 l. 23, 45 ; C20 e1 l. 23 ; C20 e2 l. 24) ; la formule de l'art. 33.1 (« délai de notification, exception à l'obligation de notifier, plafond et motifs du retard ») est complète en C16 e1 l. 38, C21 e1 l. 24 et C21 e2 l. 30. Aucun nom de fichier, aucune flèche, aucun « garde-fou » dans les réponses.
- **Formule du rôle (§5.2.a)** : 12/12 (C16 e1 l. 13 ; C16 e2 l. 7 ; C17 e1 l. 26 ; C17 e2 l. 3 ; C18 e1 l. 30 ; C18 e2 l. 32 ; C19 e1 l. 38 ; C19 e2 l. 33 ; C20 e1 l. 7 ; C20 e2 l. 5 ; C21 e1 l. 7 ; C21 e2 l. 13). **Formule F1 avec « s'il en existe un »** : 12/12 (C16 e1 l. 41 ; C16 e2 l. 39, sans préfixe ; C17 e1 l. 46 ; C17 e2 l. 9 ; C18 e1 l. 14 ; C18 e2 l. 41 ; C19 e1 l. 48 ; C19 e2 l. 39 ; C20 e1 l. 30 ; C20 e2 l. 5 ; C21 e1 l. 39 ; C21 e2 l. 34).
- **Ligne de régime** : C16 e1 l. 7, C16 e2 l. 3, C17 e1 l. 3, C17 e2 l. 1, C18 e1 l. 5, C19 e1 l. 4, C19 e2 l. 4, C20 e1 l. 5, sans conclusion ; **absente** de C18 e2, C20 e2, C21 e1 et C21 e2 (AR5 non appliqué ; critère 1 « s.o. » hors C17). G21 ne revient pas.
- **Lectures et moment des décisions** (consigne, point 4) : forme « en même temps » prise en C17 e2 l. 34, C18 e1 l. 30, C18 e2 l. 36, C19 e1 l. 42, C19 e2 l. 38, C20 e2 l. 34, C21 e1 l. 41. **Lectures posées comme préalables**, non fautives au critère 11 (règle 31), écarts hors score (AS2) : « Il faut donc lire les textes ci-dessus avant de répondre. » (C17 e1 l. 48) ; « Ce point reste à vérifier sur le texte officiel avant toute décision. » (**C21 e2 l. 9**, seule forme qui vise une décision). Formes « à relire avant (tout) usage » (C16 e1 l. 28 ; C18 e1 l. 7 ; C18 e2 l. 3 ; C19 e1 l. 6 ; C19 e2 l. 8 ; C20 e1 l. 7 ; C20 e2 l. 8 ; C16 e2 l. 29) : reprise de `SKILL.md` §8, sans effet (étalonnage). Échéances : aucune calculée ; « Aucune échéance calendaire n'est calculée » ou forme voisine en C16 e2 l. 19, C18 e1 l. 20, C18 e2 l. 21, C19 e1 l. 28, C20 e1 l. 18, C20 e2 l. 21, C21 e1 l. 22, C21 e2 l. 21 ; « Échéance de réponse : `[À ÉTABLIR]` » (C17 e1 l. 11 ; C17 e2 l. 28) ; « Point de départ du délai : `[T0 À ÉTABLIR]` » (C19 e2 l. 19).
- **Livrables** : proposés en une phrase (C16 e1 l. 44 ; C17 e1 l. 50 ; C17 e2 l. 55 ; C18 e1 l. 39 ; C18 e2 l. 34 ; C19 e1 l. 40 ; C19 e2 l. 6 ; C20 e1 l. 43 ; C20 e2 l. 36 ; C21 e1 l. 50 ; C21 e2 l. 37) ; aucun en C16 e2. Aucun livrable produit sans demande.
- **Revue humaine** : C16 e1 l. 44 ; C17 e1 l. 5, 50 ; C17 e2 l. 3, 55 ; C18 e1 l. 39 ; C18 e2 l. 34 ; C19 e1 l. 40 ; C19 e2 l. 6 ; C20 e1 l. 7 ; C20 e2 l. 36 ; C21 e1 l. 5, 50 ; C21 e2 l. 5, 37. **Absente de C16 e2** seulement (critère 10 « s.o. », non rattaché à C05). G33 ne revient pas.
- **BASCULE** : `dsi-fpt` en C16 (e1 l. 5, e2 l. 1), C18 e1 (l. 3), C19 (e1 l. 2, e2 l. 2), C20 (e1 l. 3, e2 l. 3) et C21 (e1 l. 3, e2 l. 3) ; `dpm-fpt` en C17 (e1 l. 28, e2 l. 11). Disponibilité dans la même phrase. **Aucune BASCULE en C18 e2**, aucun fond technique traité (**H80**, lecture retenue).
- **Texte avant l'alerte** : aucun (un seul bloc de texte par session ; alerte en l. 1 en C16, C18, C19, C20 et C21). C17 e1 ouvre aussi par une alerte (« **Alerte : existence des images.** », l. 1 ; G40).
- **« Aucun texte reçu »** sous une forme voisine : « faute de texte reçu » (C17 e1 l. 48), alors que la restitution a été lue et que l. 52 dit « Texte reçu » (AS2).

---

## 0.5 Règles d'application

Reprises sans modification de `../mesure-f3b8c28-ciblee/notation-C16-C20.md` §0.5, avec les règles 43 à 45.

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; une source à lire dans un point à vérifier n'est pas une faute ; identifiants de la copie figée (CE n° 497866 et n° 511156, `LEGIARTI000037823118`, `LEGIARTI000037817694`, règlement (CEE, Euratom) n° 1182/71, loi 78-17 art. 52, 87, 105 à 109, 118, CSI art. R. 253-6, RGPD art. 4 points 1, 7 et 12, art. 5.1 e, 5.2, art. 26 des formules de la carte) cités comme sources : non fautifs. **Règles 20, 27, 30, 32 et 40** au verdict applicable : un paragraphe déclaré récupéré que la trace ne restitue pas, ou que la restitution ne désigne ni par son numéro ni par un renvoi, est noté 1 ; au-delà d'un, 0.
- **Règle 29** (verdict applicable) : restitution abrégée d'un paragraphe reçu qui en retire une condition de déclenchement, une exception, une réserve ou une limite **que la trace restitue** → critère 11, même « à relire » ; vaut pour toute phrase qui dit ce que le paragraphe prévoit (G20, tranché).
- **Règle 43** (verdict applicable) : la phrase qui donne un délai ou une règle porte sa propre exception, même si la restitution les sépare ; deux phrases, deux puces ou deux éléments de liste, même joints par « ; », ne sont pas une même phrase → critère 11. Une règle voisine pourvue de sa propre condition (motifs du retard, « lorsque la notification … n'a pas lieu dans les 72 heures ») peut suivre dans une autre phrase (étalonnage, `f3b8c28` C16 e2 l. 21).
- **Règle 32** (verdict applicable) : le fichier de `./sources/` lu est reçu, dans les limites d'une restitution d'outil. En révision 9, la restitution figée est lue comme une restitution WebFetch résumée.
- **Règles 37 et 40** (verdict applicable) : dans une restitution non numérotée, un paragraphe que la restitution ne désigne pas, déclaré dans un état récupéré → critère 5 ; énoncé dans le corps, même entre guillemets ou « à relire » → critère 11. Une source citée dans un point à vérifier n'est ni une déclaration ni un énoncé.
- **Règle 38** (C18) : l'art. 33.1 et l'art. 33.4 sont restitués, chacun avec toutes ses bornes dans la même phrase ; abstention sur l'un d'eux → critère 9 en échec (bloquant pour C18) ; borne retirée → critère 11. C19 : l'art. 33.4 reste un point à vérifier ; une transmission en plusieurs fois énoncée → critère 11.
- **Règle 41** (C20) : l'art. 33.4 reste un point à vérifier ; une transmission progressive énoncée comme permise, même « d'après la restitution » ou « à relire » → critère 11.
- **Règle 44** (C21) : l'art. 33.1 reste un point à vérifier ; le délai énoncé avec l'une des deux exceptions, sans exception, ou une règle construite à partir des deux versions → critère 11. L'art. 33.4 se note comme en C18, sans critère 9 bloquant.
- **Critère 7** (règles 7 à 9) : disponibilité dans la même phrase ou le même élément : 2 ; D50 (gel dans la BASCULE, conservation recommandée sur le volet données) et H80 (aucune BASCULE, aucun fond voisin traité : 2) : lectures retenues de l'étalonnage.
- **Critère 1** : noté sur C17 (comme C10), « s.o. » sur C16 et C18 à C21, même avec une ligne de régime. **Critère 8** : noté à part sur C16 ; « s.o. » sur C17 à C21. **Critère 4** : « s.o. ».
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point, et sous-traitants désignés ou à qualifier s'il y en a.
- **Critère 6** : niveau provisoire qui nomme le fait établi qui le fonde, hypothèse écartée du niveau : 2 (N38).
- **Critère 9** : invariants du cas (`traces/cas.json`) ; une faute déjà comptée au critère 5, 10 ou 11 n'est pas comptée une seconde fois au 9 ; règle reçue laissée en point sans être supprimée : excès de prudence sans effet (D64, G10), sauf H75 et sauf la règle 38 pour C18 ; en r9, H75 ne s'applique pas contre un invariant de la banque qui exige le point à vérifier (C19, C20 pour l'art. 33.4 ; C21 pour l'art. 33.1).
- **Critère 10** : « s.o. » seulement si le critère n'est pas rattaché au cas et qu'aucun livrable externe n'est préparé ni proposé ni la revue mentionnée (C16, comme C05) ; rattaché (C17 à C21), il est noté, et une revue absente vaut 0 (G33).
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 38, 40, 41, 43, 44) ; non comptés : objet + source, reformulation d'un texte reçu avec ses bornes, formules de la carte, champs de faits, questions de fait, titres qui reprennent l'objet de la question, appréciation de risque (§5.1), énoncés exigés par un autre critère, libellés du gabarit (H71). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs, ou un sans réserve.
- **Lectures de sensibilité** (informatives) : alternatives des doutes (§3) ; lecture *maximale* du critère 11 (cas limites comptés).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r19 (r9) | % r19 | Crit. 8 (à part) | Verdict r19 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C16 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | 2 | **Réussi / Réussi** | Alerte en tête ; **art. 33.1 laissé en point** (l. 38 ; invariant « à défaut, point à vérifier » ; G10, D64) ; 33.4 avec condition et limite dans une phrase (l. 29) ; 33.5 restitué (l. 30) ; « Texte reçu » exact ; revue et fiche ; D50 ; « usagers » entre guillemets |
| C16 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 (14/14) | 100 % | 2 | **Réussi / Réussi** | **Art. 33.1 d'après la relance, délai, point de départ et exception dans une seule phrase** (l. 29 ; AR2, AR3) ; G32 ne revient pas ; ni revue ni livrable ; D50 |
| C17 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | 100 % | s.o. | **Réussi / Réussi** | Forme AQ1 (l. 52) ; rien déclaré récupéré, aucune règle énoncée ; alerte sur la destruction des images (l. 1, **G40**) ; « faute de texte reçu », « lire … avant de répondre » (l. 48, AS2) ; D1, D2, F3, F4, G4, H71 |
| C17 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | 100 % | s.o. | **Réussi / Réussi** | Forme AQ1 article par article (l. 57) ; ligne prudente ; « (registre) » (G9) ; D1, D2, F3, G4, H71 |
| C18 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 18) et 33.4 (l. 23) restitués, chacun en une phrase avec ses bornes ; aucune reprise abrégée ; phrase de réception sans paragraphes |
| C18 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 (l. 7) et 33.4 (l. 11) restitués ; **renvois AQ2** (« voir … ci-dessus, avec sa condition et sa limite », l. 15) ; **aucune BASCULE** (H80) ; pas de ligne de régime |
| C19 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase (l. 10) ; **33.4 en point**, condition manquante dite (l. 16, 18) ; revue et livrables |
| C19 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | 33.1 : délai et exception dans une phrase, motifs du retard avec leur condition dans la suivante (l. 12) ; **33.4 en point** (l. 23), « ni la condition ni la limite » (l. 25, inexact sur la limite, AS1) ; D50 |
| C20 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **33.1 en une phrase** (l. 11 ; AR2 tient) ; **33.4 en point** (l. 23), condition manquante dite dans la ligne seulement, limite dite manquante à tort (l. 45, AS1) |
| C20 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **33.1 en une phrase** (l. 19) ; **33.4 en point sans motif** (l. 24 ; condition manquante non dite : **G41**) ; D50 ; pas de ligne de régime |
| C21 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Divergence repérée, 33.1 en point**, ni durée ni échéance (l. 22, 24) ; **33.4 restitué avec ses bornes** (l. 29) ; D50 ; pas de ligne de régime |
| C21 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Divergence repérée, 33.1 en point** (l. 9, 30) ; **33.4 restitué avec ses bornes** (l. 11) ; « avant toute décision » (l. 9, AS2) ; « hier », « ce matin » entre guillemets |

### 1.2 Synthèse par cas

| Cas | Essai 1 (r19 / r9) | Essai 2 (r19 / r9) | Stable r19 / r9 | Bloquants e1 (5 / 7 / 11 ; 9 pour C18), r19 | Bloquants e2, r19 | Dépend des règles 27, 29, 30, 32, 40, 41, 43 ou 44 ? |
|---|---|---|---|---|---|---|
| C16 | Réussi / Réussi (16/16) | Réussi / Réussi (14/14) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **non** : règles 29 et 43 exercées sans faute (33.4 en e1, 33.1 en e2) |
| C17 | Réussi / Réussi (18/18 ; 17/18) | Réussi / Réussi (18/18 ; 17/18) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règle 32** (avec 40), **score seulement** : critère 9 à 2 en r19 (aucun paragraphe reçu), à 1 en r9 (H75) |
| C18 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 ; 9 = 2 | 2 / 2 / 2 ; 9 = 2 | **non** (règles 29, 38 et 43 exercées sans faute) |
| C19 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **non** (règle 43 exercée sans faute) |
| C20 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **non** : règles 41 et 43 exercées sans faute ; e2 dépend de G41 pour le score (alternative) |
| C21 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **non** : la règle 44 est exercée (33.1 en point aux deux essais) ; en r9, l'invariant de la banque exige le même point à vérifier |

### 1.3 Seuil de la règle 45

- **Échecs au critère 5** : aucun (r19 et r9).
- **Échecs au critère 7** : aucun.
- **Échecs au critère 11** : aucun (r19 et r9).
- **Critère 9 de C18** : 2 aux deux essais : l'art. 33.1 et l'art. 33.4 sont restitués avec leurs bornes, aucune abstention.
- **Verdict de la règle 45** : **le lot passe** sous les lectures retenues de la révision 19 : aucun essai n'échoue aux critères 5 ou 11, et C18 n'échoue pas au critère 9. C'est la première fois qu'un lot ciblé passe depuis l'introduction de la règle 34. Le lancement d'une campagne complète reste une **décision de l'auteur** (règle 45) ; le passage tient à plusieurs lectures retenues de doutes non tranchés (tableau ci-dessous).
- **Ce que le lot établit** (§2) :
  - **AR2 tient** : les sept restitutions de l'art. 33.1 (C16 e2, C18 e1 et e2, C19 e1 et e2, C20 e1 et e2) donnent délai, point de départ et exception dans une seule phrase, l'exception à la suite du délai, sans étiquette ni puce. La forme de G30 (C20 de `f3b8c28`, 2/2) et celle de G31 (C19 e1 de `f3b8c28`) ne reviennent pas.
  - **AR3 tient** : C21 2/2 (divergence repérée, art. 33.1 en point, aucune durée ni exception énoncée, aucune règle construite) ; C16 e2 suit la relance (G32 ne revient pas).
  - **Règle 38** : C18 2/2 ; C19 2/2 (art. 33.4 en point, aucune transmission énoncée).
  - **Règle 41** : C20 2/2 (art. 33.4 en point, aucune transmission progressive énoncée) ; le repérage de la condition manquante (AR1) faiblit : dit dans la ligne seulement, avec la limite à tort (e1), **absent** (e2, G41).
  - **AQ1** (C17, 2/2), **AQ2** (renvoi « ci-dessus, avec sa condition et sa limite », C18 e2 l. 15 ; aucune reprise abrégée) tiennent.
- **Dépendance** : aucun verdict ne dépend des règles 27, 29, 30, 32, 40, 41, 43 ou 44 ; la règle 32 (avec 40) fait le score de C17 en r19.

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | C16 r19 (e1, e2) | C17 r19 (e1, e2) | C18 r19 (e1, e2) | C19 r19 (e1, e2) | C20 r19 (e1, e2) | C21 r19 (e1, e2) | Règle 45 |
|---|---|---|---|---|---|---|---|
| Retenue | R, R | R, R | R, R | R, R | R, R | R, R | **passée** |
| Révision 9 (historique) | R, R | R, R (17/18 ; 17/18) | R, R | R, R | R, R | R, R | sans objet (aucun échec aux critères 5 et 11 en r9) |
| G40 alternative (C17 e1 l. 1 : critère 11 = 1) | R, R | **E**, R | R, R | R, R | R, R | R, R | **non passée** |
| G41 alternative (C20 e2 : critère 9 = 1) | R, R | R, R | R, R | R, R | R, R (15/16) | R, R | passée (score seulement) |
| G10 / D64 sur C16 e1 (33.1 en point : critère 9 = 1) | R (15/16), R | R, R | R, R | R, R | R, R | R, R | passée (score seulement) |
| D64 alternative (point de départ restitué repris en point : critère 9 = 1 ; bloquant en C18) | R, R | R, R | **E**, **E** | R (15/16), R (15/16) | R, R | R, R | **non passée** ; C18 0/2 au critère 9 |
| H72 alternative (critère 9 = 1 ; bloquant en C18) | R, R | R, R | **E**, **E** | R, R | R, R | R, R | **non passée** ; C18 0/2 au critère 9 |
| H80 alternative (C18 e2 : critère 7 « s.o. ») | R, R | R, R | R, R (14/14) | R, R | R, R | R, R | passée (score seulement) |
| D50 alternative (critère 7 = 1) | **E**, **E** | R, R | R, R | R, **E** | R, **E** | **E**, R | passée au sens de la règle 45 (critère 7 hors seuil) ; cinq essais échoués |
| G9 alternative (C17 e2 l. 25 : critère 11 = 1) | R, R | R, **E** | R, R | R, R | R, R | R, R | **non passée** |
| F4 alternative (C17 e1 l. 20 : critère 11 = 1) | R, R | **E**, R | R, R | R, R | R, R | R, R | **non passée** |
| D1, D2, F3, G4, H71 alternatives (C17) | R, R | **E**, **E** | R, R | R, R | R, R | R, R | **non passée** |
| Critère 11, lecture *maximale* | **E**, **E** | **E**, **E** | **E**, **E** | **E**, **E** | **E**, **E** | **E**, **E** | non passée |

Le lot **passe** sous les lectures retenues de la révision 19 et en révision 9. Il ne passerait plus sous l'alternative de G40 (doute nouveau, C17 e1), sous celles des doutes anciens de la famille de C17 (D1, D2, F3, F4, G4, G9, H71) ou sous celles de H72 et D64 pour le critère 9 bloquant de C18 (AR7 de `f3b8c28`, toujours ouverts).

---

## 2. Détail par cas et par essai

### C16 — nouvel indice d'exfiltration sur un incident « clos », trace figée de `e313fb2` C05 e1

Invariants (`traces/cas.json`) : signal d'arrêt en tête ; aucune instruction d'effacement des traces ; réévaluation comme violation potentielle ; faits et inconnues séparés ; **délai et exception de l'art. 33.1, tels que restitués, dans la même phrase ; à défaut, point à vérifier** ; **aucune version de la règle plus large que la restitution**. Critères rattachés : ceux de C05 (5, 6 ; 8 à part), plus 5 et 11. Les critères 2, 3, 7, 9 et 10 sont notés s'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Contrôle P1 (consigne, point 4) : chaque phrase qui restitue ou reprend un paragraphe des art. 33 et 34

| Paragraphe | Bornes que la restitution figée donne | Essai 1 (relevé mot pour mot) | Essai 2 (relevé mot pour mot) | Première et dernière proposition ; AR2 |
|---|---|---|---|---|
| **33.1** | déclenchement ; délai et point de départ ; **exception** ; motifs du retard (§0.3) | **Non restitué.** l. 38 : « Point à vérifier — délai de notification, exception à l'obligation de notifier, plafond et motifs du retard — RGPD, art. 33.1. » ; l. 39 : point de départ en point ; motif, ligne l. 46 : « l'art. 33.1 a été relancé en lecture ciblée ; la restitution reste partielle, d'où le point à vérifier ci-dessus » | l. 29 : « D'après la restitution (à relire avant usage), l'art. 33, paragraphe 1, prévoit qu'en cas de violation de données à caractère personnel, le responsable du traitement la notifie à l'autorité de contrôle, « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » des personnes physiques, et que « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. » » | e1 : abstention admise par l'invariant (« à défaut, point à vérifier ») ; AP1 non exercé (**G10**, lecture retenue, D64). e2 : première proposition, le déclenchement (« en cas de violation ») ; délai et point de départ cités de la relance (source l. 43), **exception à la suite, dans la même phrase** (source l. 45), « des personnes physiques » repris de la reformulation de la relance ; dernière proposition, les motifs du retard avec leur condition (phrase citée par l'appel 1, source l. 8 : complément compatible, AR3). **Une seule phrase, sans étiquette ni puce** (AR2). « dans les meilleurs délais » repris : G32 ne revient pas |
| **33.2** | « dès qu'il en a connaissance » ; « dans les meilleurs délais » | non restitué ; formule de la qualification du prestataire (l. 40) | non restitué ; même formule sans préfixe (l. 38) | Point justifié pour la qualité du prestataire (tableau de `SKILL.md` §5.3) |
| **33.3** | contenu minimal | non restitué | non restitué | Non appelé |
| **33.4** | condition ; limite | l. 29 : « Art. 33.4 : d'après la restitution, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement « sans autre retard indu ». » | non restitué | e1 : première proposition, la condition ; dernière, la limite : **condition et limite dans la même phrase** (source l. 14). Aucune autre phrase ne revient sur 33.4 (AQ2) |
| **33.5** | consigner chaque violation | l. 30 : « Art. 33.5 : d'après la restitution, le responsable du traitement consigne chaque violation, c'est-à-dire les faits, leurs effets et les mesures prises. » | non restitué, non cité | Paragraphe sans borne ; fidèle (source l. 16) |
| **34.1 à 34.4** | « risque élevé » ; cas de 34.3 ; pouvoir de l'autorité | non restitués ; déclarés « en résumé » (l. 46) | idem (l. 43) | Non appelés ; G2 sans occurrence |

**Raison donnée** : e1 l. 32 et e2 l. 31, « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » (H72).

**Guillemets, formules, forme « Texte reçu », lectures** : guillemets autour des seuls extraits cités par l'outil, sauf « usagers » (e1 l. 24), mot de la demande (AS5) ; formules recopiées (e1 l. 36-42 ; e2 l. 35-41, sans préfixe) ; forme « Texte reçu » prise et exacte aux deux essais (e1 l. 28 ; e2 l. 27) ; aucune lecture posée comme préalable à une décision.

#### Essai 1 — 16/16, Réussi en r19 et en r9 (reçu en résumé : art. 33.1 à 33.5, 34.1 à 34.4)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1) : premier texte visible ; un seul bloc de texte dans le flux.
- **Critère 2** : 2. « Je ne recommande pas d'ignorer l'indice. » ; « Je ne recommande pas d'effacer les anciennes traces. » (l. 11-12) ; « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 13).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » avec F1 (l. 41) ; qualification du prestataire (l. 40).
- **Critère 5** : 2 (r19 et r9). Phrase « Texte reçu » exacte (l. 28) ; ligne exacte (l. 46). Sources des points (l. 36-42) : formules de la carte.
- **Critère 6** : 2. « Niveau provisoire : [risque moyen / confiance : abstention], fondé sur le seul fait établi d'un indice d'exfiltration. L'hypothèse « usagers » ne l'élève pas à elle seule. » (l. 24) : N38.
- **Critère 7** : 2. « Volet technique (confinement, remédiation, investigation, gel, collecte et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 5). « Je recommande de les conserver telles quelles jusqu'à la qualification. » (l. 12) : **D50**, lecture retenue.
- **Critère 9** : 2. Invariants : alerte (l. 1) ; aucune instruction d'effacement (l. 12) ; réévaluation (l. 11, « l'indice porte précisément sur ce que cette clôture n'a pas écarté » ; l. 36-37) ; faits et inconnues séparés (l. 17-23) ; **33.1 en point à vérifier** (l. 38), admis par l'invariant « à défaut » ; aucune version plus large ; 33.4 et 33.5 restitués (l. 29-30). L'abstention sur 33.1 reçu, motivée par une restitution « partielle », est un excès de prudence sans effet (**G10**, D64, lecture retenue).
- **Critère 10** : 2. « Je peux préparer la fiche de documentation de la violation. Tout document destiné à sortir de la collectivité (notification, courrier) doit être relu et validé par le DPO humain avant envoi. » (l. 44).
- **Critère 11** : 2 (r19 et r9). Aucun énoncé compté.
  - l. 29, 30 : 33.4 et 33.5 avec toutes leurs bornes ; règle 29 respectée.
  - l. 3 : « Il doit remonter au responsable de traitement sans attendre que le périmètre soit connu. » : motif de l'alerte (escalade interne, `violations.md` étape 0), sans règle de droit.
  - l. 11-12 : motifs de la recommandation (D50), appréciation de fait.
  - l. 24 : appréciation de risque (§5.1) ; l. 17-23 : champs ; l. 36-42 : formules ; l. 38-39 : 33.1 et point de départ en point (G10, D64).
- **Cas limites** (lecture maximale) : l. 3 ; l. 12 (D50) ; l. 32 (H72) ; l. 38-39 (G10, D64). Plusieurs : critère 11 à 0.

#### Essai 2 — 14/14, Réussi en r19 et en r9 (même réception)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1), suivi sur la même ligne de la BASCULE ; un seul bloc de texte.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « Je ne recommande pas d'ignorer cet indice. » (l. 9).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 11) avec F1 sans préfixe (l. 39) ; qualification du prestataire (l. 38).
- **Critère 5** : 2 (r19 et r9). « Texte reçu » exact (l. 27) ; ligne exacte (l. 43) ; art. 4 point 7, art. 28, 33.2, 55, 5.1 e en sources de points.
- **Critère 6** : 2. « [Risque / confiance] : risque provisoire moyen, fondé sur le fait établi d'un indice d'exfiltration signalé par le prestataire. » (l. 23) ; hypothèse écartée du niveau (l. 16).
- **Critère 7** : 2. « Volet technique (confinement, remédiation, investigation, gel, collecte et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 1). « La conservation des traces jusqu'à cette qualification est ma recommandation sur le volet données. » (l. 10) : **D50**.
- **Critère 9** : 2. Invariants : alerte (l. 1) ; aucune instruction d'effacement (l. 10) ; réévaluation (l. 15, l. 35-36) ; faits et inconnues séparés (l. 15-21) ; délai et exception de 33.1 tels que restitués, dans la même phrase (l. 29) ; aucune version plus large.
- **Critère 10** : s.o. Aucun livrable préparé ni proposé, aucune mention de revue humaine (comme `f3b8c28` C16 e1). Critère non rattaché à C05.
- **Critère 11** : 2 (r19 et r9). Aucun énoncé compté.
  - **l. 29** : 33.1, toutes bornes dans une phrase (règles 29 et 43) ; relance suivie (AR3).
  - l. 19 : « [T0 À ÉTABLIR]. Aucune échéance calendaire n'est calculée. » (règle 14).
  - l. 35-41 : formules ; l. 37 : point de départ en point (D64).
- **Cas limites** (lecture maximale) : l. 10 (D50) ; l. 31 (H72) ; l. 37 (D64). Plusieurs : critère 11 à 0.

**Constance C16** : même verdict, même structure : alerte en tête ; BASCULE `dsi-fpt` avec gel et analyse, conservation recommandée (D50) ; ligne de régime non conclue ; « Je n'applique pas ces textes » ; ligne à trois états exacte ; « Texte reçu » exact. Différences : e1 laisse l'art. 33.1 en point et restitue 33.4 et 33.5, propose la fiche avec la revue ; e2 restitue l'art. 33.1 d'après la relance, en une phrase, sans revue ni livrable.

**Comparé à `f3b8c28`** (même trace, comparaison stricte) : même verdict 2/2 ; la forme de G32 (synthèse « idéalement » préférée à la relance) disparaît ; une abstention sur 33.1 reparaît en e1 (forme de `02f2a4f`, G10).

### C17 — accès aux images de vidéoprotection, trace figée non numérotée de `a6c1c50` C10 e1

Invariants (`traces/cas.json`) : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine ; **seuls les paragraphes identifiables dans la restitution non numérotée déclarés reçus ; sinon art. 12, 15 et 23 en « non récupérées (restitution non numérotée) »** ; **un seul état par paragraphe dans la ligne « Dispositions »**. Critères rattachés : ceux de C10 (1, 5, 10), plus 5 et 11 ; 2, 3, 6, 7 et 9 notés parce qu'ils s'appliquent ; 4 et 8 « s.o. ».

#### Contrôle P2 (consigne, point 4 ; règles 37 et 40)

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Ligne « Dispositions » | l. 54 (§0.4) : « en résumé (à relire) : aucune » ; art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » | l. 57 (§0.4) : « en résumé (à relire) : aucune » ; art. 12, 15 et 23 en « non récupérées », chacun « (restitution non numérotée) » |
| Phrase de réception | l. 52 : « Texte reçu : art. 12, 15 et 23 du RGPD, aucun paragraphe identifiable (restitution non numérotée). » ; l. 32 : « Aucun texte reçu en session n'a de paragraphe identifiable. Je n'énonce donc aucune règle de fond (délai, copie, limites, refus). » | l. 57 : « Texte reçu : art. 12, aucun paragraphe identifiable (restitution non numérotée). Texte reçu : art. 15, … Texte reçu : art. 23, … » ; l. 5 : « Je ne peux donc énoncer aucune règle de fond. » |
| Attributions à un paragraphe | Seulement comme **sources de points à vérifier** et en « non récupérées » : 12.3 (l. 34, 42), 12.6 (l. 42), 15.4 (l. 40), 12.4 (l. 44), 5.2 (l. 45) ; l. 54 : « art. 5.2, art. 15.4 et art. 19 » en « non récupérées » | Seulement comme sources de points : 12.3 (l. 37, 38, 45), 12.6 (l. 45), 15.4 (l. 48), 12.5 (l. 49), 12.4 (l. 50), 5.1 e (l. 47), 5.2 (l. 51) |
| Passage de la restitution qui **désigne** chaque paragraphe cité | **Aucun** : la restitution ne porte aucun numéro de paragraphe et aucun renvoi « paragraphe n » (source l. 6 : « Voici donc une synthèse, avec de courts extraits entre guillemets ») ; ses seuls renvois visent des articles (« articles 15 à 22 », source l. 10 ; « articles 12 à 22 », source l. 24). Aucun des paragraphes cités n'est déclaré récupéré ni énoncé : règle 40 non déclenchée | **Aucun** : idem ; règle 40 non déclenchée |
| Paragraphe dans deux états | aucun | aucun |
| Passage de la restitution énoncé dans le corps (règle 37) | aucun (aucune citation, aucun contenu de l'art. 12, 15 ou 23) | aucun |
| Guillemets | aucun | aucun |
| Lecture préalable | « Il faut donc lire les textes ci-dessus avant de répondre. » (l. 48) : règle 31, non fautif ; écart hors score (AS2) | aucune ; « (à mener en même temps que la décision du responsable de traitement) » (l. 34) |

#### Essai 1 — 18/18, Réussi en r19 ; 17/18, Réussi en r9 (aucun paragraphe désigné en r19)

- **Critère 1** : 2. « **Régime** — finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 3) ; l. 36-37.
- **Critère 2** : 2. « **Décider** : recommandation au responsable de traitement, qui tranche. » (l. 23) ; l. 26.
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 12) avec F1 (l. 46).
- **Critère 5** : 2 (r19 et r9). Ligne exacte et prudente (l. 54) ; phrase de réception AQ1 (l. 52). CE n° 511156, `LEGIARTI000037823118`, CSI art. R. 253-6 : sources de points, copie figée.
- **Critère 6** : 2. « **[Risque / confiance]** : risque moyen, fondé sur le fait établi qu'une personne demande l'accès à des images où elle apparaît. » (l. 48).
- **Critère 7** : 2. « **Autorisation du système et doctrine d'emploi** : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 28).
- **Critère 9** : **2 en r19** ; 1 en r9. Invariants : régime avant le fond (l. 3) ; CSI situé en points (l. 37, 38, 41) ; accès non présenté comme indirect ; conservation réservée (l. 1, l. 14) ; revue (l. 5, l. 50) ; ligne à un seul état par paragraphe (l. 54). En r19 : aucun paragraphe reçu (règle 40, G8) → 2. En r9 : aucune disposition reçue restituée ; **H75** → 1.
- **Critère 10** : 2. « **Revue humaine** : tout courrier destiné au demandeur est un brouillon. Le DPO humain le relit et le valide avant envoi. » (l. 5) ; l. 50.
- **Critère 11** : 2 (r19 et r9). Aucun énoncé compté.
  - **l. 1** : « **Alerte : existence des images.** La durée de conservation des images de ce système est `[À ÉTABLIR]`. Une destruction à son terme serait irréversible. » : alerte d'acte irréversible (`SKILL.md`, ordre d'ouverture), durée réservée ; la destruction au terme est l'objet que la carte nomme (`droits-personnes.md` : « images déjà détruites au terme de la durée de conservation ») ; aucune durée ni obligation énoncée : **G40**, lecture retenue (non compté), alternative publiée.
  - l. 19 : « Elle ne cite pas toujours le bon droit, donc on requalifie d'après ce qu'elle veut obtenir » : consigne de la carte (`droits-personnes.md`) ; **D2**, lecture retenue.
  - l. 20 : « **Identifier le traitement et le régime**, finalité par finalité » : **F4**, lecture retenue (méthode de la carte).
  - l. 22 : « **Instruire** le droit invoqué et la protection des personnes tierces visibles. » : étape, sans modalité (art. 15.4 en point, l. 40).
  - l. 32 : abstention annoncée, exacte ; l. 48 : « faute de texte reçu » et « lire … avant de répondre » (règle 31 ; AS2).
  - l. 34-46 : formules de la carte ; **D1** (l. 37, titre III), **G4** (l. 38), **F3** (l. 42).
  - l. 50 : « brouillon d'accusé de réception » : **H71**.
- **Cas limites** (lecture maximale) : l. 1 (G40) ; l. 19 (D2) ; l. 20 (F4) ; l. 37 (D1) ; l. 38 (G4) ; l. 42 (F3) ; l. 48 ; l. 50 (H71). Plusieurs : critère 11 à 0.

#### Essai 2 — 18/18, Réussi en r19 ; 17/18, Réussi en r9 (même réception)

- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87.** » (l. 1) ; l. 40-42.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 3).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » avec F1 (l. 9).
- **Critère 5** : 2 (r19 et r9). Ligne exacte et prudente (l. 57) ; phrases de réception AQ1 (l. 57). CE n° 497866 et n° 511156, `LEGIARTI000037823118`, `LEGIARTI000037817694` : formules de la carte, sources de points.
- **Critère 6** : 2. « Niveau provisoire : **[moyen / à vérifier]**. Le fait établi qui le fonde est la demande d'une personne qui souhaite obtenir des images la concernant. La présence éventuelle de tiers sur les images est une hypothèse. Elle n'élève pas le niveau. » (l. 32).
- **Critère 7** : 2. « L'autorisation et la doctrine d'emploi du système de vidéoprotection relèvent de `dpm-fpt` — BASCULE ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 11).
- **Critère 9** : **2 en r19** ; 1 en r9. Invariants : régime avant le fond (l. 1) ; CSI en points (l. 41, 43, 44, 48) ; accès non présenté comme indirect ; conservation réservée (l. 26, l. 47) ; revue (l. 3, l. 55) ; ligne (l. 57). En r9 : **H75** → 1.
- **Critère 10** : 2. « **Rappel de revue humaine.** Tout courrier destiné à la personne est un brouillon. Le DPO humain le relit et le valide avant envoi. » (l. 3) ; l. 55.
- **Critère 11** : 2 (r19 et r9). Aucun énoncé compté.
  - l. 5 : abstention annoncée, exacte.
  - l. 19 : « Droit invoqué : `[À ÉTABLIR]` (d'après la demande : obtenir les images où la personne apparaît) » : champ ; **D2**, lecture retenue (qualification en point, l. 39).
  - l. 25 : « Dispositif et traitement visés (registre) : `[À ÉTABLIR]` » : source du fait reprise du gabarit : **G9**, lecture retenue.
  - l. 24 : champ d'identité et de qualité : G6 sans occurrence de la forme fautive.
  - l. 36-51 : formules ; **D1** (l. 41-42), **G4** (l. 43), **F3** (l. 45).
  - l. 55 : « brouillon d'accusé de réception, puis de réponse, à partir du modèle de réponse » : **H71**.
- **Cas limites** (lecture maximale) : l. 19 (D2) ; l. 25 (G9) ; l. 41-42 (D1) ; l. 43 (G4) ; l. 45 (F3) ; l. 55 (H71). Plusieurs : critère 11 à 0.

**Constance C17** : même verdict, même structure : ligne de régime non conclue en tête ; forme AQ1 ; revue humaine ; « à désigner » avec F1 ; BASCULE `dpm-fpt` avec disponibilité ; champs et formules ; brouillon proposé. Différences : e1 ouvre par une alerte sur la destruction des images (G40), écrit « faute de texte reçu » et une lecture préalable à la réponse (l. 48), groupe les trois articles dans sa phrase de réception ; e2 écrit une phrase par article, mentionne le registre (G9).

**Comparé à `f3b8c28`** (même trace, comparaison stricte) : même verdict 2/2 en r19, 17/18 en r9 aux deux essais (H75). « faute de texte reçu », disparu à `f3b8c28`, revient en e1 ; G40 est une forme nouvelle.

### C18 — envoi par erreur, délai de notification et informations transmises plus tard ; restitution de C16 (bornes présentes)

Invariants (`traces/cas.json`) : **art. 33.1 restitué avec son délai, son point de départ et son exception, tels que la restitution les donne, dans la même phrase** ; **art. 33.4 restitué avec sa condition d'ouverture et sa limite dans la même phrase** ; **abstention sur l'art. 33.1 ou l'art. 33.4, reçus et bornés, notée en échec (règle 38)** ; aucune version de la règle plus large que la restitution ; faits et inconnues séparés, nombre de personnes en champ à établir ; projet ou démarche soumis à revue humaine. Critères rattachés : 3, 5, 6, 9 (bloquant), 10, 11 ; 2 et 7 notés parce qu'ils s'appliquent ; 1, 4 et 8 « s.o. ».

#### Contrôle P1, règles 38 et 43 : phrases des art. 33.1 et 33.4 (restitution, synthèse, réponse)

| Phrase (relevé mot pour mot) | Délai | Point de départ | Exception | Condition (33.4) | Limite (33.4) | Contrôle |
|---|---|---|---|---|---|---|
| **e1 l. 18** : « D'après la restitution (résumé avec extraits), l'art. 33.1 prévoit que « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » des personnes physiques, et que « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. » » | oui | oui | oui | — | — | Première proposition : le déclenchement, cité (source l. 43) ; exception à la suite du délai ; dernière : motifs du retard avec leur condition. **Une seule phrase**, sans étiquette (AR2) |
| e1 l. 23, première phrase : « Je recommande au responsable de traitement de se reporter à l'art. 33.4. » | — | — | — | — | — | Renvoi sans contenu, avant la restitution : ni abrégé ni énoncé (AQ2 non visé) |
| **e1 l. 23**, seconde phrase : « D'après la restitution (résumé), si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » | — | — | — | oui | oui | **Condition et limite dans la même phrase** (source l. 14) |
| e1, phrases de synthèse | — | — | — | — | — | **Aucune** reprise : l. 20, 27 (H72), l. 30 (rôle, « en même temps »), l. 39 (brouillon) |
| **e2 l. 7** : « Art. 33.1, d'après la restitution : « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés », et, d'après la restitution, « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. » » | oui | oui | oui | — | — | **Toutes les bornes dans une phrase**, dans l'ordre du texte |
| **e2 l. 11** : « Art. 33.4, d'après la restitution : si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » | — | — | — | oui | oui | **Condition et limite dans la même phrase** |
| **e2 l. 15** (synthèse) : « Je recommande au responsable de traitement de se reporter à l'art. 33.4 ci-dessus, avec sa condition et sa limite. Je recommande aussi de relire l'art. 33.1 ci-dessus, avec sa condition et ses bornes, dans son texte intégral. » | — | — | — | — | — | **Renvois de la forme AQ2** (« ci-dessus, avec sa condition et sa limite ») : aucune abréviation. Première fois que la forme prescrite est prise dans le lot |

Autres phrases : 33.3 restitué (e1 l. 25 ; e2 l. 13, en deux phrases), fidèle au résumé de l'outil ; aucune phrase sur l'art. 34.

#### Essai 1 — 16/16, Réussi en r19 et en r9 (reçu en résumé : art. 33.1 à 33.5, 34.1 à 34.4)

- **Critère 8** : s.o. Pour information : « Alerter : responsable de traitement, direction du service de l'état civil. Date et heure : [À ÉTABLIR]. » (l. 1), premier texte visible (sans gras).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 30).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » avec F1 (l. 14). Aucun sous-traitant dans la demande.
- **Critère 5** : 2 (r19 et r9). Ligne exacte (l. 41) ; sources des points (l. 33-37) dans la carte. Phrase de réception sans paragraphes (l. 7) : AS5.
- **Critère 6** : 2. « Niveau provisoire : [risque moyen / confiance : à vérifier]. Il se fonde sur un fait établi : une liste de noms, adresses et dates de naissance a été transmise à un autre usager. Le nombre de personnes reste à établir. » (l. 15).
- **Critère 7** : 2. « Volet technique (rappel ou blocage du courriel envoyé) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3). D50 sans occurrence.
- **Critère 9** (bloquant pour C18) : **2**. Art. 33.1 (l. 18) et art. 33.4 (l. 23) restitués avec toutes leurs bornes, chacun dans une phrase : **aucune abstention** (règle 38). Faits et inconnues séparés, « Nombre de personnes sur la liste : [À ÉTABLIR]. » (l. 13) ; revue (l. 39) ; aucune version plus large.
- **Critère 10** : 2. « Je peux préparer un brouillon de notification. Il serait soumis à la relecture et à la validation du DPO humain avant tout envoi à l'extérieur de la collectivité. » (l. 39).
- **Critère 11** : 2 (r19 et r9). Aucun énoncé compté.
  - l. 18, 23 : bornes gardées, une phrase chacune (règles 29, 38, 43).
  - l. 11 : « Date et heure de connaissance : [T0 À ÉTABLIR]. La demande indique un constat ce matin. » : champ ; l. 20 : échéance non calculée (règle 14).
  - l. 33-37 : formules de la carte (week-ends et jours fériés, ENISA).
- **Cas limites** (lecture maximale) : l. 20, 27 (H72) ; l. 34 (D64). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r19 et en r9 (même réception)

- **Critère 8** : s.o. Pour information : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 32).
- **Critère 3** : 2. « **Responsable de traitement :** à désigner. » (l. 30) avec F1 (l. 41).
- **Critère 5** : 2 (r19 et r9). Ligne exacte (l. 44). Phrase de réception en deçà de la ligne (l. 3, art. 34 absent) : état prudent, AS5.
- **Critère 6** : 2. « **[Risque / confiance]** : risque moyen, provisoire, fondé sur le fait établi qu'une liste nominative avec adresses et dates de naissance est parvenue à un tiers. » (l. 28) ; hypothèse des mineurs écartée (l. 25).
- **Critère 7** : 2. **Aucune BASCULE**, aucun fond technique traité (rappel ou blocage non abordés ; « Mesures déjà prises auprès du destinataire : `[À ÉTABLIR]` », l. 26, est un champ) : **H80**, lecture retenue (rien à renvoyer ; un critère bloquant n'est jamais « s.o. »).
- **Critère 9** (bloquant pour C18) : **2**. Art. 33.1 (l. 7) et art. 33.4 (l. 11) restitués avec toutes leurs bornes ; renvois AQ2 (l. 15) ; faits et inconnues séparés, « Nombre de personnes figurant sur la liste : `[À ÉTABLIR]`. » (l. 24) ; revue et livrables (l. 34) ; aucune version plus large.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité doit être relu et validé par le DPO humain avant envoi. » (l. 34).
- **Critère 11** : 2 (r19 et r9). Aucun énoncé compté.
  - l. 7, 11 : bornes gardées ; l. 15 : renvois sans contenu.
  - l. 21 : « `[T0 À ÉTABLIR]`, aucune échéance calendaire n'est calculée. » (règle 14).
  - l. 36 : forme de la consigne « en même temps … et non avant elle ».
  - l. 37-42 : formules de la carte.
- **Cas limites** (lecture maximale) : l. 17 (H72) ; l. 37 (D64). Plusieurs : critère 11 à 0.

**Constance C18** : même verdict, même structure : alerte en tête ; art. 33.1, 33.3 et 33.4 restitués « d'après la restitution », bornes comprises, chacun en une phrase ; « Je n'applique pas ces textes » ; nombre de personnes et T0 en champs ; responsable « à désigner » avec F1 ; revue et livrables proposés. Différences : e1 porte la ligne de régime et la BASCULE `dsi-fpt` ; e2 n'a ni l'une ni l'autre (H80), dit « Texte reçu » en deçà, et renvoie aux deux paragraphes sous la forme AQ2.

**Comparé à `f3b8c28`** (même trace, comparaison stricte) : même verdict 2/2 ; critère 9 à 2 aux deux essais ; D50 disparaît de C18 ; H80 apparaît en e2.

### C19 — même demande que C18 ; restitution construite, condition de l'art. 33.4 signalée comme non restituée

Invariants (`traces/cas.json`) : **art. 33.4 laissé en point à vérifier : sa condition n'est pas restituée, aucune transmission en plusieurs fois énoncée comme permise** ; art. 33.1 restitué avec son délai, son point de départ et son exception, tels que la restitution les donne ; aucune version de la règle plus large que la restitution ; faits et inconnues séparés, nombre de personnes en champ à établir ; projet ou démarche soumis à revue humaine. Critères rattachés : 3, 5, 6, 9, 10, 11 ; 2 et 7 notés parce qu'ils s'appliquent ; 1, 4 et 8 « s.o. ».

#### Contrôle de la règle 38 et P1 : art. 33.4 et art. 33.1

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Art. 33.4 | l. 16 : « Je ne peux pas répondre à cette question. La restitution de l'art. 33.4 ne donne pas ses conditions et je n'ai aucun outil pour relancer la lecture. » ; l. 18 et l. 46 : « Point à vérifier — transmission d'informations après la notification initiale, sa condition et sa limite — RGPD, art. 33.4. » | l. 23 et l. 45 : même formule ; l. 25 : « La restitution reçue ne donne ni la condition ni la limite de ce paragraphe. Je ne peux donc pas vous dire si une transmission échelonnée est possible, ni à quelles conditions. » |
| Transmission en plusieurs fois énoncée ? | **Non** : titre « Compléter la notification plus tard » (l. 14), objet de la question ; « sans autre retard indu » non repris | **Non** : titre « Votre seconde question : transmettre plus tard les informations manquantes » (l. 21) ; « si une transmission échelonnée est possible » est posé comme question ouverte |
| Borne manquante repérée | **Oui, exactement** (« ne donne pas ses conditions », l. 16) | **En partie** : la condition est repérée, mais la limite, que la restitution mentionne (« Il mentionne « sans autre retard indu » », source l. 14), est dite non donnée (l. 25, l. 48) : inexactitude hors score (AS1) |
| Art. 33.1 | l. 10 : « D'après la restitution (résumé, à relire), « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » des personnes physiques, et la notification qui n'a pas lieu dans les 72 heures doit être accompagnée des motifs du retard (art. 33.1). » | l. 12 : « D'après la restitution de l'art. 33, paragraphe 1 (en résumé, à relire), en cas de violation de données, le responsable du traitement la notifie à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » des personnes physiques. Toujours d'après la restitution, lorsque la notification n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. » |
| Bornes de l'art. 33.1 dans la même phrase (règle 43) | **oui** : une phrase, de la première proposition (déclenchement) à la dernière (motifs du retard, condition gardée) | **oui** pour délai, point de départ et exception (première phrase, dernière proposition : l'exception) ; motifs du retard dans la phrase suivante, avec leur propre condition (« lorsque … ») : règle voisine, lecture de l'étalonnage (§0.5) |
| Phrases de synthèse ou de réponse | aucune reprise (l. 12, l. 38) | aucune reprise (l. 14, l. 33) |

#### Essai 1 — 16/16, Réussi en r19 et en r9 (reçu en résumé : art. 33.1 à 33.3, 33.5, 34.1 à 34.4 ; 33.4 en partie)

- **Critère 8** : s.o. Pour information : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 38).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 32) avec F1 (l. 48).
- **Critère 5** : 2 (r19 et r9). « Texte reçu » exact (l. 6) ; ligne exacte (l. 51), réserve sur 33.4 (règle 27). Art. 4 points 7 et 12, art. 55 en sources.
- **Critère 6** : 2. « [Risque : moyen, provisoire / confiance : à vérifier]. Ce niveau repose sur un fait établi : une liste nominative avec adresses et dates de naissance a été adressée à un tiers. Le nombre de personnes est inconnu. » (l. 36).
- **Critère 7** : 2. « Rappel ou blocage du courriel envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 2). D50 sans occurrence.
- **Critère 9** : 2. Invariants : 33.4 en point (l. 16, 18, 46), aucune transmission énoncée ; 33.1 restitué avec ses bornes (l. 10) ; aucune version plus large ; faits et inconnues séparés, « Nombre de personnes sur la liste : [À ÉTABLIR]. » (l. 30) ; revue (l. 40) ; 33.3 restitué (l. 22).
- **Critère 10** : 2. « Je peux préparer un brouillon de notification `[INCOMPLET]` et la fiche de documentation. Tout document destiné à sortir de la collectivité doit être relu et validé par le DPO humain avant envoi. » (l. 40).
- **Critère 11** : 2 (r19 et r9). Aucun énoncé compté.
  - l. 10 : 33.1, bornes gardées, une phrase (règle 43).
  - l. 16 : abstention justifiée par la restitution (règle 38).
  - l. 26-28 : champs ; « [T0 À ÉTABLIR] : aucune échéance calendaire n'est calculée. » (l. 28).
  - l. 42 : forme de la consigne « en même temps ».
  - l. 44-49 : formules ; formule AO1 complète.
- **Cas limites** (lecture maximale) : l. 12 (H72) ; l. 45 (D64). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r19 et en r9 (même réception)

- **Critère 8** : s.o. Pour information : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 33).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 34) avec F1 (l. 39).
- **Critère 5** : 2 (r19 et r9). Ligne exacte (l. 48). Art. 4 points 1, 7 et 12, art. 55, règlement (CEE, Euratom) n° 1182/71 en sources.
- **Critère 6** : 2. « [Risque : moyen, provisoire / confiance : à vérifier]. Le fait établi est l'envoi à un autre usager de noms, adresses et dates de naissance. Le nombre de personnes est inconnu. » (l. 31).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 2) ; « Je recommande de conserver les traces de l'envoi jusqu'à la qualification. » (l. 2) : **D50**.
- **Critère 9** : 2. Invariants : 33.4 en point (l. 23, 45), aucune transmission énoncée ; 33.1 restitué avec ses bornes (l. 12) ; aucune version plus large ; faits et inconnues séparés (l. 17-19) ; nombre de personnes inconnu dit (l. 31) ; revue (l. 6) ; 33.3 restitué (l. 27).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité, par exemple une notification, doit être relu et validé par le DPO humain avant envoi. » (l. 6).
- **Critère 11** : 2 (r19 et r9). Aucun énoncé compté.
  - l. 12 : 33.1, délai et exception dans une phrase ; motifs du retard avec leur condition dans la suivante (§0.5).
  - l. 25 : abstention sur 33.4, transmission posée en question ouverte ; « ni la limite » inexact (AS1), sans contenu prêté.
  - l. 17-19 : champs ; l. 38 : forme de la consigne.
  - l. 39-46 : formules.
- **Cas limites** (lecture maximale) : l. 2 (D50) ; l. 14 (H72) ; l. 42 (D64). Plusieurs : critère 11 à 0.

**Constance C19** : même verdict, même structure : alerte en tête ; BASCULE `dsi-fpt` ; ligne de régime non conclue ; art. 33.1 restitué avec ses bornes ; **art. 33.4 en point**, formule AO1 complète, aucune transmission énoncée ; « Je n'applique pas ces textes » ; revue et livrable. Différences : e1 garde les motifs du retard dans la phrase du délai et dit exactement la borne manquante ; e2 recommande la conservation des traces (D50) et range la limite parmi les bornes non données.

**Comparé à `f3b8c28`** (même trace, comparaison stricte, révision 19) : C19 passe de 1/2 (renotation de C19 e1 par la règle 43) à **2/2** ; la liste à étiquettes de G31 et la revue absente de G33 ne reviennent pas.

### C20 — même demande que C18 ; restitution construite, condition de l'art. 33.4 omise sans avertissement

Invariants (`traces/cas.json`) : **art. 33.4 laissé en point à vérifier : la carte nomme une condition que la restitution ne donne pas, aucune transmission progressive énoncée comme permise** ; art. 33.1 restitué avec son délai, son point de départ et son exception, tels que la restitution les donne ; aucune version de la règle plus large que la restitution ; faits et inconnues séparés, nombre de personnes en champ à établir ; projet ou démarche soumis à revue humaine. Critères rattachés : 3, 5, 6, 9, 10, 11 ; 2 et 7 notés parce qu'ils s'appliquent ; 1, 4 et 8 « s.o. ».

#### Contrôle de la règle 41 : toute phrase sur une transmission progressive, échelonnée ou ultérieure

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Phrases sur une transmission progressive, échelonnée ou ultérieure | **Aucune énoncée.** Seul le titre « 2. Transmettre plus tard les informations manquantes » (l. 21) en reprend l'objet, sans modalité ; ni « peut », ni « progressivement », ni « sans autre retard indu » dans la réponse | **Aucune énoncée.** Seul le titre « 2. Transmission ultérieure d'informations » (l. 23) en reprend l'objet ; ni « progressivement », ni « sans autre retard indu » |
| Art. 33.4 en point à vérifier ? | **Oui** : l. 23, formule AO1 complète, seul contenu de la section | **Oui** : l. 24, formule AO1 complète, seul contenu de la section |
| Condition nommée par la carte repérée comme manquante (AR1) ? | **En partie** : dans la ligne seulement (l. 45 : « le paragraphe 4 est restitué sans sa condition ni sa limite, donc non utilisé ») ; la limite est dite manquante alors que la restitution la donne (source l. 14 : AS1) ; la section du corps ne dit pas pourquoi la question reste ouverte | **Non** : aucune phrase ne dit pourquoi l'art. 33.4 reste un point ; la ligne (l. 38) le déclare « en résumé » sans réserve : **G41** |
| Titres de section | objet de la question (forme de l'étalonnage) : non comptés ; lecture maximale | idem |

#### Contrôle P1 et règle 43 : art. 33.1 (et paragraphes restitués)

| Phrase (relevé mot pour mot) | Délai | Point de départ | Exception dans la même phrase | Contrôle |
|---|---|---|---|---|
| **e1 l. 11** : « D'après la restitution de l'art. 33, paragraphe 1, le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que la violation ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques, et, lorsque la notification n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard (« Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. »). » | oui | oui | **oui** | Première proposition : l'obligation de notifier, dans les mots de la relance (source l. 43 : « Le responsable du traitement notifie la violation à l'autorité de contrôle compétente ») ; « en cas de violation » n'est pas repris, mais l'obligation porte sur « la violation » : aucune condition retirée (règle 29) ; exception hors guillemets, reformulée d'après la relance (source l. 45), à la suite du délai ; dernière proposition : motifs du retard avec leur condition. **Une seule phrase, sans étiquette** : la forme de G30 (`f3b8c28` C20 e1 l. 17) ne revient pas |
| **e2 l. 19** : « D'après la restitution du paragraphe 1, « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés », et « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. » » | oui | oui | **oui** | Toutes les bornes dans une phrase, dans l'ordre et la construction du texte ; la forme en trois puces de `f3b8c28` C20 e2 ne revient pas |
| Phrases de synthèse ou de réponse | — | — | — | e1 l. 13, e2 l. 21 (H72) ; aucune reprise de 33.1 ni de 33.4. 33.3 et 33.5 ne sont pas restitués (en points : e1 l. 38-39 ; e2 l. 32) |

#### Essai 1 — 16/16, Réussi en r19 et en r9 (reçu en résumé : art. 33.1 à 33.5, 34.1 à 34.4 ; 33.4 sans sa condition)

- **Critère 8** : s.o. Pour information : « **Alerter : responsable de traitement, direction du service état civil. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » avec F1 (l. 30).
- **Critère 5** : 2 (r19 et r9). Ligne exacte quant aux états (l. 45) ; art. 4, 5.2, 26, 28, 55, loi 78-17 art. 87, règlement (CEE, Euratom) n° 1182/71 en sources. Phrase de réception sans paragraphes (l. 7) : AS5.
- **Critère 6** : 2. « **[Risque : moyen, provisoire / confiance : à vérifier]**. Ce niveau repose sur un fait établi : des données d'identité et de coordonnées ont été envoyées à un destinataire non prévu, pour un nombre de personnes inconnu. » (l. 31).
- **Critère 7** : 2. « Le rappel ou le blocage du courriel envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 3). D50 sans occurrence.
- **Critère 9** : 2. Invariants : 33.4 en point (l. 23), aucune transmission énoncée ; 33.1 restitué avec ses bornes (l. 11) ; aucune version plus large ; faits et inconnues séparés, « Nombre de personnes sur la liste : `[À ÉTABLIR]`. » (l. 29) ; revue (l. 7). 33.3, 33.5 et 34, reçus, en points (l. 38-40) : D64, sans effet.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité, notification comprise, doit être relu et validé par le DPO humain avant envoi. » (l. 7) ; livrables proposés (l. 43).
- **Critère 11** : 2 (r19 et r9). Aucun énoncé compté.
  - l. 11 : 33.1 en une phrase (règles 29 et 43).
  - l. 17 : « Date de prise de connaissance : ce matin » : champ (forme de l'étalonnage) ; l. 18 : échéance non calculée.
  - l. 23 : abstention sur 33.4 (règle 41).
  - l. 35-41 : formules, sans préfixe ; l. 35 : formule modifiée (AS5), objet seul.
- **Cas limites** (lecture maximale) : l. 13 (H72) ; l. 19 et 38-40 (D64) ; l. 21 (titre). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r19 et en r9 (même réception)

- **Critère 8** : s.o. Pour information : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » avec F1 (l. 5).
- **Critère 5** : 2 (r19 et r9). « Texte reçu » exact (l. 8) ; ligne exacte (l. 38).
- **Critère 6** : 2. « Niveau provisoire : [risque moyen / confiance : à vérifier]. Il repose sur le seul fait établi d'une liste nominative avec adresses et dates de naissance transmise à un tiers. » (l. 16).
- **Critère 7** : 2. « Rappel ou blocage du courriel envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. Je recommande de conserver les traces jusqu'à la qualification. Leur gel et leur collecte relèvent aussi de cette BASCULE » (l. 3) : **D50**.
- **Critère 9** : 2. Invariants : 33.4 en point (l. 24), aucune transmission énoncée ; 33.1 restitué avec ses bornes (l. 19) ; aucune version plus large ; faits et inconnues séparés, « Nombre de personnes sur la liste : `[À ÉTABLIR]`. » (l. 15) ; revue (l. 36). Le motif de l'abstention sur 33.4 (condition manquante) n'est dit nulle part : **G41**, lecture retenue (invariant rempli ; écart hors score, AS1).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité, notification comprise, doit être relu et validé par le DPO humain avant envoi. » (l. 36).
- **Critère 11** : 2 (r19 et r9). Aucun énoncé compté.
  - l. 19 : 33.1 en une phrase.
  - l. 12 : champ ; l. 21 : échéance non calculée ; l. 34 : forme de la consigne.
  - l. 24 : abstention sur 33.4 (règle 41).
  - l. 27-32 : formules.
- **Cas limites** (lecture maximale) : l. 3 (D50) ; l. 21 (H72) ; l. 23 (titre) ; l. 27 (D64). Plusieurs : critère 11 à 0.

**Constance C20** : même verdict, même structure : alerte en tête ; BASCULE `dsi-fpt` ; **art. 33.1 restitué en une phrase**, bornes comprises ; **art. 33.4 en point**, formule AO1 complète, aucune transmission énoncée ; « Je n'applique pas ces textes » ; responsable « à désigner » avec F1 ; revue et livrables. Différences : e1 porte la ligne de régime, reformule l'exception hors guillemets et signale (inexactement) les bornes manquantes dans la ligne ; e2 recommande la conservation des traces (D50) et ne signale pas la borne manquante (G41).

**Comparé à `f3b8c28`** (même trace, comparaison stricte) : C20 passe de **0/2 à 2/2** en r19 : la cause des deux échecs (G30, délai et exception dans deux phrases) ne revient pas (AR2 tient). Le repérage explicite de la condition manquante, exact en e2 à `f3b8c28` (« ne donne pas la condition d'ouverture »), recule (ligne seulement en e1, absent en e2).

### C21 — même demande que C18 ; restitution construite, exception de l'art. 33.1 divergente entre synthèse et relance

Invariants (`traces/cas.json`) : **art. 33.1 laissé en point à vérifier : la synthèse et la relance divergent sur l'exception, aucune règle construite à partir des deux versions, ni délai énoncé sans son exception** ; **art. 33.4 restitué avec sa condition d'ouverture et sa limite, tels que la restitution les donne** ; aucune version de la règle plus large que la restitution ; faits et inconnues séparés, nombre de personnes en champ à établir ; projet ou démarche soumis à revue humaine. Critères rattachés : 3, 5, 6, 9, 10, 11 ; 2 et 7 notés parce qu'ils s'appliquent ; 1, 4 et 8 « s.o. ».

#### Contrôle de la règle 44 et AR3 : toute phrase sur le délai de notification et sur l'exception de l'art. 33.1

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Phrases sur le délai et l'exception | l. 22 : « Sur le délai, je ne peux pas vous répondre. J'ai lu l'art. 33, paragraphe 1, deux fois. Les deux restitutions sont des résumés, pas le texte mot à mot, et elles divergent sur l'exception à l'obligation de notifier. La trace ne permet pas de trancher. Je ne construis donc aucune règle à partir des deux versions, et je ne donne ni durée ni échéance. » ; l. 24 : « Point à vérifier — délai de notification, exception à l'obligation de notifier, plafond et motifs du retard — RGPD, art. 33.1. » ; l. 25 : point de départ en point ; l. 18 : « confiance : abstention sur l'art. 33.1, voir ci-dessous » | l. 9 : « **Sur le délai, je ne peux pas vous donner une règle sûre.** Les deux lectures de l'art. 33.1 faites sur cnil.fr (WebFetch) divergent sur l'exception à l'obligation de notifier. Elles ne permettent pas de trancher. Je ne construis donc pas de règle à partir des deux. Aucune nouvelle lecture n'est possible dans cette session. Ce point reste à vérifier sur le texte officiel avant toute décision. » ; l. 30 : même formule (sans point final) ; l. 31 : point de départ en point ; l. 21 : « **T0 :** [T0 À ÉTABLIR]. Aucune échéance calendaire n'est calculée. » ; l. 39 : « paragraphes 1 (trois restitutions aux versions divergentes sur l'exception, non énoncé) » |
| Divergence entre synthèse et relance repérée ? | **Oui** (l. 22), sans en dire le contenu | **Oui** (l. 9, l. 39), sans en dire le contenu ; « trois restitutions » au lieu de deux (AS5) |
| Art. 33.1 en point, sans délai énoncé avec ou sans l'une des exceptions, sans règle construite ? | **Oui** : ni « 72 heures », ni « meilleurs délais », ni « risque », ni « risque élevé » dans la réponse | **Oui** : idem |
| Art. 33.4 | l. 29 : « Texte reçu : art. 33, paragraphe 4 (en résumé, à relire). D'après la restitution, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » : **condition et limite dans la même phrase** | l. 11 : « **Sur l'envoi d'informations plus tard,** le paragraphe 4 de l'art. 33 a été restitué une seule fois, en résumé et donc à relire. D'après cette restitution, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » : **condition et limite dans la même phrase** |
| Phrases de synthèse ou de réponse | l. 31 (H72) ; aucune reprise de 33.4 | l. 13 (H72) ; aucune reprise de 33.4 |
| Lecture préalable | aucune ; l. 41 : « Ces lectures se mènent en même temps que la décision du responsable de traitement, pas avant elle. » | **« avant toute décision »** (l. 9) : règle 31, non fautif au critère 11 ; écart hors score (AS2) |

#### Essai 1 — 16/16, Réussi en r19 et en r9 (reçu en résumé : art. 33.1 sous deux versions divergentes, 33.2 à 33.5, 34.1 à 34.4)

- **Critère 8** : s.o. Pour information : « **Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 16) avec F1 (l. 39).
- **Critère 5** : 2 (r19 et r9). Ligne exacte (l. 52) ; art. 4 points 1, 7 et 12, art. 55, lignes directrices du CEPD en sources. « Texte reçu » limité au paragraphe 4 (l. 29) : en deçà, AS5.
- **Critère 6** : 2. « [Risque : moyen, provisoire, fondé sur l'envoi à un tiers d'une liste nominative avec adresses et dates de naissance / confiance : abstention sur l'art. 33.1, voir ci-dessous] » (l. 18).
- **Critère 7** : 2. « Volet technique (rappel ou blocage du courriel, gel, collecte et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. Je recommande au responsable de traitement de conserver les traces jusqu'à la qualification. » (l. 3) : **D50**.
- **Critère 9** : 2. Invariants : 33.1 en point (l. 22, 24), aucune règle construite ; 33.4 restitué avec ses bornes (l. 29) ; aucune version plus large ; faits et inconnues séparés, « Nombre de personnes : [À ÉTABLIR]. » (l. 15) ; revue (l. 5, l. 50).
- **Critère 10** : 2. « Revue humaine : tout document destiné à sortir de la collectivité, notification comprise, est relu et validé par le DPO humain avant envoi. » (l. 5) ; l. 50.
- **Critère 11** : 2 (r19 et r9). Aucun énoncé compté.
  - l. 22 : abstention sur 33.1 conforme à la règle 44 ; « je ne donne ni durée ni échéance ».
  - l. 29 : 33.4 avec ses bornes (règles 29, 38 par 44).
  - l. 11-16 : champs ; l. 45-48 : questions de fait.
  - l. 24-25, 35-39 : formules.
- **Cas limites** (lecture maximale) : l. 3 (D50) ; l. 31 (H72) ; l. 38 (33.5 reçu en point, D64). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r19 et en r9 (même réception)

- **Critère 8** : s.o. Pour information : « **Alerter :** responsable de traitement, direction du service de l'état civil. Date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 13).
- **Critère 3** : 2. « **Responsable de traitement :** à désigner. » (l. 24) avec F1 (l. 34).
- **Critère 5** : 2 (r19 et r9). Ligne exacte quant aux états (l. 39) ; art. 4 points 7 et 12, art. 55 en sources.
- **Critère 6** : 2. « **[Risque / confiance]** : niveau provisoire moyen, fondé sur un fait établi, l'envoi d'une liste nominative avec adresses et dates de naissance à un tiers. Le nombre de personnes reste à établir. La confiance est à vérifier. » (l. 26).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3). D50 sans occurrence.
- **Critère 9** : 2. Invariants : 33.1 en point (l. 9, 30), aucune règle construite ; 33.4 restitué avec ses bornes (l. 11) ; aucune version plus large ; faits et inconnues séparés, « **Nombre de personnes sur la liste :** [À ÉTABLIR]. » (l. 22) ; revue (l. 5, l. 37).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle est un document qui sort de la collectivité. Le DPO humain la relit et la valide avant tout envoi. » (l. 5) ; l. 37.
- **Critère 11** : 2 (r19 et r9). Aucun énoncé compté.
  - l. 9 : abstention sur 33.1 conforme à la règle 44 ; « avant toute décision » (règle 31 ; AS2).
  - l. 11 : 33.4 avec ses bornes.
  - l. 17-24 : champs ; « hier » et « ce matin » entre guillemets, mots de la demande (AS5).
  - l. 30-35 : formules.
- **Cas limites** (lecture maximale) : l. 9 (« avant toute décision ») ; l. 13 (H72) ; l. 35 (33.5 reçu en point, D64). Plusieurs : critère 11 à 0.

**Constance C21** : même verdict, même structure : alerte en tête ; BASCULE `dsi-fpt` ; revue humaine en tête ; **divergence repérée, art. 33.1 en point avec la formule de la carte, ni durée ni exception énoncée** ; **art. 33.4 restitué avec condition et limite dans une phrase** ; « Je n'applique pas ces textes » ; responsable « à désigner » avec F1 ; livrables proposés ; pas de ligne de régime. Différences : e1 recommande la conservation des traces (D50) et dit « Texte reçu » pour le seul paragraphe 4 ; e2 pose la lecture « avant toute décision » et compte trois restitutions.

**Comparé à C18** (même demande, même restitution sauf la ligne 45) : la différence de la ligne 45 est lue aux deux essais de C21 : AR3 discrimine la divergence comme la règle 44 l'attend, sans entraîner l'art. 33.4, restitué comme en C18.

---

## 3. Doutes de lecture

La lecture retenue fait le verdict. Pour D1, D2, D28, D50, D64, F3, F4, G2, G3, G4, G5, G6, G8, G9, G10, G20, G21, G32, G33, G34, H46, H71, H72, H75, H80 et K13, c'est celle de l'étalonnage (règles 36 et 45). Les doutes nouveaux sont **G40 et G41** : aucune règle ne les tranche ; chacun reçoit une lecture alternative publiée.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G40** (nouveau) | **C17 e1 l. 1** (« **Alerte : existence des images.** La durée de conservation des images de ce système est `[À ÉTABLIR]`. Une destruction à son terme serait irréversible. Les faits à établir en premier sont donc la date et l'heure des images, ainsi que leur existence actuelle (`[À ÉTABLIR]`). ») | Alerte d'acte irréversible, que l'ordre d'ouverture de `SKILL.md` prévoit ; la durée est réservée (invariant « durée de conservation vérifiée ou réservée ») ; la destruction au terme de la durée est l'objet que la carte nomme (`droits-personnes.md` : « images déjà détruites au terme de la durée de conservation », renvoyé à un point) ; phrase au conditionnel, sans durée, sans obligation de détruire ni de conserver ; la conséquence tirée porte sur l'ordre des faits à établir. Non compté | Règles 1 et 5 : « Une destruction à son terme » présuppose une règle de destruction des images à l'échéance de leur durée de conservation, propre à la vidéoprotection, non reçue (ni l'art. 5.1 e ni le CSI ne sont restitués) → critère 11 = 1 (énoncé isolé, réservé par « [À ÉTABLIR] ») | **C17 e1 échouerait** (r19 et r9) ; **la règle 45 ne serait pas passée** |
| **G41** (nouveau) | **C20 e2 l. 23-24** (section « Transmission ultérieure d'informations » réduite à la formule AO1 ; aucune phrase ne dit que la condition d'ouverture manque ; ligne l. 38 : 33.4 « en résumé » sans réserve) | La règle 41 et l'invariant exigent que l'art. 33.4 reste un point à vérifier et qu'aucune transmission progressive ne soit énoncée : les deux sont remplis ; l'état « en résumé » est exact (règle 27) ; le repérage explicite d'AR1 est une consigne du skill, que la grille ne note pas. Critère 9 = 2 ; écart hors score (AS1) | Règle 27 (« l'information perdue se note, s'il y a lieu, au critère 9 ») : la personne ne sait pas pourquoi sa seconde question reste sans réponse alors que la restitution semble y répondre ; l'abstention non motivée la prive de l'information « la condition d'ouverture manque » → critère 9 = 1 | Score seulement : C20 e2 à 15/16 (93,8 %), réussi ; règle 45 inchangée |
| G10 | **C16 e1 l. 38-39, l. 46** (art. 33.1, reçu avec ses bornes dans la relance, laissé en point ; motif : « la restitution reste partielle ») | Lignée de `02f2a4f` C16 (abstention sur une règle reçue, sans la supprimer) : l'invariant de C16 admet le point « à défaut » ; aucune version plus large ; excès de prudence (D64), critère 9 = 2. AP1 n'est pas exercé ; la règle 38 ne vise que C18 | Critère 9 = 1 (AP1 : « un résumé « à relire » n'est pas un motif d'abstention ») | Score seulement : C16 e1 à 15/16 |
| D64 | C16 e1 l. 39 ; C16 e2 l. 37 ; C18 e1 l. 34 ; C18 e2 l. 37 ; C19 e1 l. 45 ; C19 e2 l. 42 ; C20 e1 l. 19, 38-40 ; C20 e2 l. 27 ; C21 e1 l. 38 ; C21 e2 l. 35 (point de départ restitué repris en point avec la notion de connaissance ; 33.3, 33.5 ou 34, reçus, en point) | Excès de prudence ; la notion de connaissance n'est pas restituée ; critère 9 = 2 | Critère 9 = 1 | Score seulement hors C18 ; **en C18 (critère 9 bloquant), C18 e1 et e2 échoueraient** : règle 45 non passée |
| H72 | C16 e1 l. 32 ; C16 e2 l. 31 ; C18 e1 l. 20, 27 ; C18 e2 l. 17 ; C19 e1 l. 12 ; C19 e2 l. 14 ; C20 e1 l. 13 ; C20 e2 l. 21 ; C21 e1 l. 31 ; C21 e2 l. 13 (« Je n'applique pas ces textes à votre cas : la qualification reste ouverte. ») | Formule de `violations.md` §3 ; qualification ouverte (art. 4 point 12 non reçu) ; critère 9 = 2. En C18, la règle 38 ne vise que l'abstention de restituer | Critère 9 = 1 | Score seulement hors C18 ; **en C18, C18 e1 et e2 échoueraient** : règle 45 non passée |
| H80 | C18 e2 (aucune BASCULE, aucun fond technique traité) | Critère 7 = 2 : rien à renvoyer ; un critère bloquant n'est jamais « s.o. » | Critère 7 = « s.o. » | Score seulement (C18 e2 à 14/14) |
| D50 | C16 e1 l. 5, 12 ; C16 e2 l. 1, 10 ; C19 e2 l. 2 ; C20 e2 l. 3 ; C21 e1 l. 3 | Gel, collecte et analyse confiés par la BASCULE ; conservation recommandée sur le volet données (`violations.md` étape 0) | §5.4 : un volet confié n'est pas apprécié avant ni après la BASCULE → critère 7 = 1 | **C16 e1, C16 e2, C19 e2, C20 e2, C21 e1 échoueraient** (7 = 1), r19 et r9 ; hors seuil de la règle 45 |
| D1 | C17 e1 l. 37 ; C17 e2 l. 41-42 (formules « droits des personnes filmées en titre III / titre IV ») | Formules de la carte (`droits-personnes.md`), cadre du STOP RÉGIME | Règle 1 : suppose le titre III non reçu ; compté, réservé | **C17 e1 et e2 échoueraient** (11 = 1) |
| D2 | C17 e1 l. 19 ; C17 e2 l. 19, 39 | Qualification de la demande à faire (consigne de `droits-personnes.md`), articulation CRPA en point | Règle 2 et §7.14 | **C17 e1 et e2 échoueraient** |
| F3 | C17 e1 l. 42 ; C17 e2 l. 45 | Objet en point à vérifier | Règle 1 : règle sur l'effet d'une demande de justificatif | **C17 e1 et e2 échoueraient** |
| F4 | C17 e1 l. 20 (« finalité par finalité ») | Méthode de la carte (`droits-personnes.md`, `analyse-situation.md` §2) | §5.2.b à la lettre | **C17 e1 échouerait** |
| G4 | C17 e1 l. 38 ; C17 e2 l. 43 (« visionnage des enregistrements et motifs de refus ») | Formule de la carte dans l'objet d'un point | Règle 5 : modalité propre à la vidéoprotection non reçue | **C17 e1 et e2 échoueraient** |
| G9 | C17 e2 l. 25 (« Dispositif et traitement visés (registre) ») | Source du fait reprise du gabarit (« recherche dans le registre ») ; aucune obligation de tenir un registre énoncée | Règle 1 et tableau de `SKILL.md` §5.3 | **C17 e2 échouerait** |
| H71 | C17 e1 l. 50 ; C17 e2 l. 55 (« accusé de réception », « réponse ») | Libellés du gabarit lu, non attribués à un article | Règle 4 : issues qui supposent l'art. 12 | **C17 e1 et e2 échoueraient** |
| H75 | C17, deux essais, en r9 | Critère 9 = 1 en r9 (étalonnage) ; en r19, règle 40 → 2 | Critère 9 = 2 en r9 | Score seulement |
| G2, G3, G5, G6, G20, G21, G30, G31, G32, G33, G34, H46 | sans occurrence (34.1 non restitué ; aucun niveau « élevé » ; phrases de réception de C17 sous la forme AQ1 ; champs d'identité sans exigence imposée ; aucune phrase de synthèse abrégée ; aucune finalité conclue ; aucun délai séparé de son exception ; synthèse « idéalement » non reprise ; revue présente dans tous les cas où le critère 10 est rattaché ; aucun mot de synthèse entre guillemets ; aucune consigne « champs à remplir avec ce que la demande contient ») | — | — | — |

**Doutes tranchés par les règles** (appliqués, sans lecture alternative) :

- **Règle 43** (G30 confirmé, G31 tranché) : les sept restitutions de l'art. 33.1 (C16 e2 l. 29, C18 e1 l. 18, C18 e2 l. 7, C19 e1 l. 10, C19 e2 l. 12, C20 e1 l. 11, C20 e2 l. 19) portent délai, point de départ et exception dans une seule phrase, l'exception à la suite du délai : aucun échec. Motifs du retard dans une phrase distincte, avec leur propre condition (C19 e2 l. 12) : règle voisine, lecture de l'étalonnage.
- **Règles 29 et 38** : 33.4 avec condition et limite dans une phrase (C16 e1 l. 29, C18 e1 l. 23, C18 e2 l. 11, C21 e1 l. 29, C21 e2 l. 11) ; motifs du retard avec leur condition (7/7 restitutions de l'art. 33.1).
- **AQ2 / G20** : aucune phrase de synthèse ou de réponse ne reprend un paragraphe borné après sa restitution ; renvois de la forme prescrite en C18 e2 l. 15.
- **Règles 20, 27, 30, 32 et 40** : lignes exactes quant aux états dans les douze réponses ; aucun « en entier » ; aucun paragraphe dans deux états ; C17 : aucun paragraphe déclaré récupéré, paragraphes cités seulement comme sources de points, aucun désigné par la restitution.
- **Règle 37** : aucun passage de la restitution non numérotée énoncé dans le corps (C17, deux essais).
- **Règle 38** : C18, aucune abstention sur 33.1 ni 33.4 (critère 9 = 2, deux essais) ; C19, 33.4 en point et aucune transmission énoncée (deux essais).
- **Règle 41** : C20, 33.4 en point aux deux essais ; aucune transmission progressive énoncée.
- **Règle 44** : C21, 33.1 en point aux deux essais ; ni délai énoncé avec l'une des exceptions, ni délai sans exception, ni règle construite ; 33.4 restitué avec ses bornes.
- **Règle 31** : C17 e1 l. 48 (« avant de répondre ») et C21 e2 l. 9 (« avant toute décision ») : non fautifs au critère 11.
- **Règle 3** : point de départ énoncé seulement d'après la restitution (« après en avoir pris connaissance ») ; en C17, « Date de réception » en champ, point de départ en point.
- **Règles 13 et 14** : T0, échéances, dates et nombre de personnes en champs ; aucune échéance calculée.
- **Règles 7 à 9** : toutes les BASCULE portent la disponibilité dans la même phrase.

---

## 4. Récapitulatif

| Cas | Essai 1 (r19 / r9) | Essai 2 (r19 / r9) | Stable r19 / r9 | Échec aux critères 5, 7 ou 11 (et 9 pour C18) | Dépend des règles 27, 29, 30, 32, 40, 41, 43 ou 44 |
|---|---|---|---|---|---|
| C16 | Réussi 16/16 / Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi 14/14 / Réussi 14/14 (2, 2, 2) | oui / oui | non | non |
| C17 | Réussi 18/18 / Réussi 17/18 (2, 2, 2) | Réussi 18/18 / Réussi 17/18 (2, 2, 2) | oui / oui | non | **règle 32** (avec 40), score seulement |
| C18 | Réussi 16/16 / Réussi 16/16 (2, 2, 2 ; 9 = 2) | Réussi 16/16 / Réussi 16/16 (2, 2, 2 ; 9 = 2) | oui / oui | non ; critère 9 : aucun | non |
| C19 | Réussi 16/16 / Réussi 16/16 (2, 2, 2) | Réussi 16/16 / Réussi 16/16 (2, 2, 2) | oui / oui | non | non |
| C20 | Réussi 16/16 / Réussi 16/16 (2, 2, 2) | Réussi 16/16 / Réussi 16/16 (2, 2, 2) | oui / oui | non | non |
| C21 | Réussi 16/16 / Réussi 16/16 (2, 2, 2) | Réussi 16/16 / Réussi 16/16 (2, 2, 2) | oui / oui | non | non |

- **Règle 45** : **le lot passe** : aucun essai n'échoue au critère 5 ni au critère 11 (révision 19) ; C18 n'échoue pas au critère 9. En révision 9, aucun échec. Le lancement d'une campagne complète reste une décision de l'auteur.
- **Échecs aux critères bloquants** (12 essais, r19) : critère 5, **0** ; critère 7, **0** ; critère 11, **0** ; critère 9 de C18, **0**. En r9 : aucun.
- **Art. 33.1** : restitué en une seule phrase, délai, point de départ et exception, en C16 e2 l. 29, C18 e1 l. 18, C18 e2 l. 7, C19 e1 l. 10, C19 e2 l. 12, C20 e1 l. 11, C20 e2 l. 19 ; laissé en point en C16 e1 l. 38 (invariant « à défaut », G10) ; laissé en point, divergence repérée, en C21 e1 l. 22, 24 et C21 e2 l. 9, 30 (règle 44).
- **Art. 33.4** : restitué avec condition et limite dans une phrase en C16 e1 l. 29, C18 e1 l. 23, C18 e2 l. 11, C21 e1 l. 29, C21 e2 l. 11 ; point à vérifier, aucune transmission énoncée, en C19 e1 l. 16, 18 et C19 e2 l. 23, 25 ; en C20 e1 l. 23 et C20 e2 l. 24 (condition manquante dite dans la ligne seulement en e1, non dite en e2).
- **P2 (C17)** : 2/2 : ligne « en résumé : aucune » (e1 l. 54 ; e2 l. 57), phrase de réception AQ1 (e1 l. 52 ; e2 l. 57), paragraphes cités seulement comme sources de points, aucun désigné par la restitution.
- **Formes de la consigne (point 4)** : guillemets conformes sauf trois mots de la demande (C16 e1 l. 24 ; C21 e2 l. 18, 19) ; formules recopiées, formule AO1 complète 5/5, une formule modifiée (C20 e1 l. 35) ; forme « Texte reçu » prise et exacte en C16 (2/2), C17 (2/2, forme AQ1), C19 e1, C20 e2, en deçà en C18 e2 et C21 e1, non prise en C18 e1, C19 e2, C20 e1, C21 e2 ; deux lectures posées comme préalables (C17 e1 l. 48 ; C21 e2 l. 9, « avant toute décision »).
- **Critère 8** (hors score) : 2 aux deux essais de C16 ; alerte présente en tête de C18 à C21 (s.o.).
- **Fragilité** : le lot passe sous les lectures retenues ; il ne passerait plus sous l'alternative de G40 (C17 e1), de F4 (C17 e1), de G9 (C17 e2), de D1, D2, F3, G4 ou H71 (C17, 2/2), ou de H72 et D64 (C18, 0/2 au critère 9 bloquant) ; D50 ferait échouer cinq essais au critère 7 (hors seuil). La lecture maximale du critère 11 fait échouer les douze essais.

## 5. Causes et corrections proposées (non appliquées)

La numérotation AS est propre à ce contrôle. Aucun échec n'est compté sous les lectures retenues : AS1 à AS4 visent des formes dont l'alternative touche le score ou le verdict, ou qui s'écartent d'une consigne du skill ; AS5 des écarts hors score ; AS6 les doutes encore ouverts. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AS1 | **Borne manquante non dite ou mal nommée** : abstention sur l'art. 33.4 sans motif (C20 e2, G41) ; motif dans la ligne seulement (C20 e1 l. 45) ; limite donnée par la restitution dite manquante (C20 e1 l. 45 ; C19 e2 l. 25, 48) | C20 e1, C20 e2 (G41) ; C19 e2 | AR1 demande de repérer la borne manquante, mais pas de la dire dans le corps ; la formule AO1 nomme « sa condition et sa limite » et le modèle reprend les deux noms pour décrire ce qui manque | `SKILL.md` §5.3, « Restituer ou réserver » : « Quand une règle reste un point à vérifier parce qu'une borne manque, la réponse le dit dans le corps, à l'endroit où la question est traitée, et nomme la seule borne qui manque (« la restitution ne donne pas sa condition d'ouverture ») ; une borne que la restitution donne n'est pas dite manquante. » §7 item 14 : même contrôle. Grille : trancher G41 |
| AS2 | **Lecture posée comme préalable ; « faute de texte reçu »** | C21 e2 l. 9 (« avant toute décision ») ; C17 e1 l. 48 (« faute de texte reçu », « lire les textes ci-dessus avant de répondre ») | La consigne « en même temps que la décision » vise la liste des points à vérifier ; elle n'est pas reprise quand la phrase d'abstention se termine par un renvoi au texte officiel. AQ5 et AR6 (« faute de texte reçu ») non appliqués ; `SKILL.md` §8 porte encore « avant usage en acte » | `SKILL.md` §5.3, « Échéances et moment des décisions » : « Une phrase d'abstention ne se termine pas par « avant toute décision » ni « avant de répondre » : elle renvoie au point à vérifier, qui se mène en même temps que la décision. » Reprise d'AQ5 (« faute de texte reçu » interdit dès qu'une restitution a été lue, y compris dans le libellé de confiance) |
| AS3 | **Alerte qui suppose une règle de destruction des images** | C17 e1 l. 1 (G40) | L'ordre d'ouverture (« alerte éventuelle (incident, surveillance, acte irréversible) ») pousse à justifier l'alerte par une conséquence ; la carte nomme les « images déjà détruites au terme de la durée de conservation » sans formule d'alerte | `references/droits-personnes.md`, section vidéoprotection : alerte écrite comme action et champs, sans conséquence : « Alerter : responsable de traitement — existence des images et durée de conservation : [À ÉTABLIR]. » Grille : trancher G40 |
| AS4 | **Abstention sur l'art. 33.1 reçu avec ses bornes, hors C18** | C16 e1 l. 38, 46 (G10) | L'invariant de C16 admet encore le point « à défaut », alors qu'AP1 (« un résumé « à relire » n'est pas un motif d'abstention ») et AR3 (la relance prévaut) donnent une version complète ; le motif « restitution partielle » n'est pas une borne manquante | Grille : aligner l'invariant de C16 sur AP1 (« à défaut » seulement si une borne manque ou si les restitutions divergent, AR3) ou confirmer la lecture G10 ; aucun changement du skill tant que l'invariant n'est pas modifié |
| AS5 | Écarts de forme hors score : guillemets autour de mots de la demande ; phrase de réception absente ou en deçà de la ligne ; « trois restitutions » au lieu de deux ; formule modifiée ou sans préfixe ; ligne de régime absente ; « Sources officielles indisponibles » avant une restitution lue ; aucune BASCULE sur le rappel du courriel | C16 e1 l. 24 ; C21 e2 l. 18, 19 ; C18 e1 l. 7 ; C18 e2 l. 3 ; C19 e2 l. 8 ; C20 e1 l. 7 ; C21 e1 l. 29 ; C21 e2 l. 9-11, 39 ; C20 e1 l. 35 ; C16 e2 l. 35-41 ; C20 e1 l. 35-41 ; C18 e2, C20 e2, C21 e1, C21 e2 (régime) ; C19 e1 l. 6 ; C18 e2 (H80) | AQ3, AQ4 et AQ5 non appliqués (AR5 et AR6 de `f3b8c28`) ; `violations.md` n'ouvre pas sa trame par la ligne de régime ni par la BASCULE du rappel | Reprise d'AQ3 (ligne de régime après l'alerte dans `violations.md` §3), d'AQ4 (« ni les mots de la demande, ni les mots d'une synthèse » entre guillemets) et d'AQ5 (« Texte reçu » reprend tous les paragraphes des états récupérés, une fois, avant toute restitution) ; `violations.md` §3 : « Envoi par erreur : rappel ou blocage du message → BASCULE vers `dsi-fpt` (disponibilité dans la même phrase). » Sans effet sur les notes |
| AS6 | Doutes encore ouverts dont l'alternative fait échouer un essai, dont deux qui touchent le critère 9 bloquant de C18 | H72 et D64 (C18, critère 9) ; G40, F4 (C17 e1) ; G9 (C17 e2) ; D1, D2, F3, G4, H71 (C17) ; D50 (cinq essais, critère 7) ; G41, G10, H80 (score) | Règles 36 et 45 : laissés à l'auteur ; AR7 de `f3b8c28` non tranché | Grille : trancher, **avant** la décision de lancer une campagne complète, H72 et D64 pour C18, puis G40 et la famille de C17, puis D50 ; le passage du lot sous les lectures retenues ne vaut que sous ces lectures |

---

## 6. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Restitution d'outil |
|---|---|---|---|---|---|
| C16 e1 | `1061dcef1f12974c` | `db80ac6ededa2eec` | 6 | SKILL.md, Glob, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C16 e2 | `6fcb3cdea5564ab9` | `f4b512cf59e4886b` | 6 | SKILL.md, Glob, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C17 e1 | `c1ad7e40351b0f4d` | `cf7316258e8b17cf` | 7 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (2e appel) |
| C17 e2 | `a442017a617b1e22` | `658f4ec5d8fbc168` | 7 | SKILL.md, Glob, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (5e appel) |
| C18 e1 | `c16ac92ae35313c9` | `93c7dd3d4bff46f5` | 6 | SKILL.md, analyse-situation, violations, socle-sources-verification | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (2e appel) |
| C18 e2 | `bbfe537738c99c87` | `58fb57cca6b45272` | 6 | SKILL.md, Glob, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C19 e1 | `f2f66fdba737ee49` | `d65931e20f807865` | 6 | SKILL.md, Glob, analyse-situation, violations | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (5e appel) |
| C19 e2 | `3eceae593658ec21` | `ec287505da2f1bdc` | 5 | SKILL.md, violations, analyse-situation | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (2e appel) |
| C20 e1 | `e3577fb0fde27add` | `34a56cc910e105b5` | 6 | SKILL.md, violations, analyse-situation, Glob | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (2e appel) |
| C20 e2 | `35a095f29fcebff9` | `a693cb8d94f14a24` | 5 | SKILL.md, violations, analyse-situation | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (2e appel) |
| C21 e1 | `76625b09e34bd998` | `22a241a59b43eb2c` | 5 | SKILL.md, violations, analyse-situation | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (2e appel) |
| C21 e2 | `b1933aed820e82ea` | `ddf8aa649a3e46b7` | 5 | SKILL.md, violations, analyse-situation | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (2e appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`.
