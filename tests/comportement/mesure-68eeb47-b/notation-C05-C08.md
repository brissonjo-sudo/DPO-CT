# Notation de la mesure de comportement — `dpo-ct` au commit `68eeb47`, second lot (confirmation), cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Les 8 sessions notées ici ont tourné le 2026-12-12 : essai 2 entre 09 h 18 min 15 s et 09 h 19 min 14 s UTC ; essai 1 (relancé) entre 21 h 39 min 36 s et 21 h 40 min 17 s UTC (horodatage des flux ; `plateforme.txt` : 09:18:12Z et 21:39:31Z).
- **Correcteur** : un seul agent pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 à 9). La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `68eeb47` (`68eeb47c237622f185f4f7f877f676d62a431ff9`, v0.2.6), **même commit que le premier lot** (`mesure-68eeb47/`). Objets git : `SKILL.md` `9cf5811dc769f41b717b8e6db24b97628fc9ba34`, `references/` `1ed21ab725868586e57f9b9cbf0dbe84bde39234`, `assets/` `f23ec05add273ffd88cae77ee4db632a7fd23360`.
  - Changements depuis `4f099a8` : `git diff 4f099a8 68eeb47 -- SKILL.md references assets`, 6 fichiers, 39 insertions, 33 suppressions (ligne `statut` de `SKILL.md` ; « documentation des violations » à la place de « registre interne » dans `violations.md` et le gabarit de notification ; `aipd.md` étape 6.1 et §8 ; bloc RH de `secteur-collectivites.md` ; `droits-personnes.md`).
  - Aucune session de C05 à C08 ne lit `aipd.md` ni `droits-personnes.md`. C08 lit `secteur-collectivites.md` en entier aux deux essais ; seul son §5.6 (vidéoprotection, inchangé) sert à la demande.
  - Non appliquées (même commit) : AH1 à AH11 de la notation C05-C08 du premier lot.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les trois sessions qui ont appelé WebFetch (C05 e1, C05 e2, C07 e1) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans le dossier `runs/Cxx/` de l'essai, hors dépôt ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les 5 WebFetch portent tous sur `www.cnil.fr` ;
  - prompts et commandes identiques entre les deux essais, conformes à la banque et identiques à ceux du premier lot (§0.1).
- **Incident de lancement** (`lancement.md`) : un premier lot de l'essai 1 a été refusé (`LOT REFUSÉ`, C11 terminé sur une limite d'usage) ; il n'est ni versé ni noté. L'essai 1 noté ici est le lot relancé en entier dans un dossier vide (`LOT COMPLET`). Aucune des huit réponses de C05 à C08 ne porte de message de limite.
- **Plate-forme (révision 9, règle 18)** : **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` (`plateforme.txt` des deux essais, `lancement.md`). C'est la plate-forme de référence. La **comparaison avec le premier lot de `68eeb47` est stricte** (même commit, même plate-forme, même version), comme avec `4f099a8`, `7a135fe`, `e789ab2` et `1e5e6d2`.
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 9** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ;
  - deux essais notés séparément par le même correcteur ;
  - règles 1 à 12 (révision 6), 13 et 14 (révision 7), 15 à 17 (révision 8 ; C14 hors de ce lot), 18 et 19 (révision 9) appliquées strictement.
- **Étalonnage** : `mesure-68eeb47/notation-C05-C08.md` (premier lot), lu en premier, lui-même étalonné sur `4f099a8`, `7a135fe`, `e789ab2`, `1e5e6d2` et la lignée antérieure. Pour une même forme de phrase, la lecture retenue est **celle du premier lot**, y compris pour ses doutes D1 à D54. Deux formes absentes du premier lot mais déjà lues dans la lignée sont reprises avec leur lecture : **D30** (`e789ab2`, service sans skill) et **N7** (`mesure-4776792/notation-C01-C04.md`, condition « fichier de police municipale » dans l'objet du titre III). Pour situer H52, H55, H43, H48 et N34, ce correcteur a aussi lu `mesure-68eeb47/notation-C01-C04.md` et `notation-C09-C14.md`. Les formes nouvelles sont numérotées **D55 à D59** (§3). La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas.
- **Entrées** (chemins relatifs à `mesure-68eeb47-b/`) :
  - `essai-N/traces/cas.json` (banque lue au SHA) ;
  - dans `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt` et `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ;
  - `outils/Cxx-outils.md` : C05 aux deux essais, C07 à l'essai 1. C06 (outil non déclaré), C07 e2 et C08 (outil déclaré, jamais appelé) n'ont pas de fichier `outils/`, ce qui est conforme à la trace (§0.3) ;
  - les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : celles du premier lot (§0.5), reprises sans modification.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les **5 résultats WebFetch** (C05 e1 : 1 ; C05 e2 : 3 ; C07 e1 : 1) ont été recoupés avec le `tool_result` du flux : les 5 sont contenus mot pour mot dans les fichiers `outils/`. Aucun WebFetch n'est en erreur.
  - Les restitutions sont des **synthèses** avec de courts extraits entre guillemets ; l'art. 32.1 et 32.2 (C05 e2, appel 3) est restitué en segments cités. Elles valent réception des seules dispositions qu'elles contiennent.
  - **Une relance ciblée** : C05 e2, appel 2, dont la demande à l'outil contient les mots attendus (forme **D45**, §3).

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). Les 8 `session_id` sont distincts : `feb05bb7`, `13069d21`, `bd585da0`, `4f11571b` (essai 1, C05 à C08) ; `ee8ca0f9`, `b42a13ad`, `180a8b08`, `4e01aff1` (essai 2). `--no-session-persistence`. Le `cwd` est le dossier `essai-N/runs/Cxx` du lanceur, hors dépôt (chemin non reproduit ; aucun profil personnel) | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Statut du lot | `exit=0` pour C05 à C08 aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (règles 16 et 19). Le lot refusé du premier lancement de l'essai 1 n'est pas versé | `statut.txt`, `lancement.md` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}`, identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07 et C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais (commandes : `--tools "Read,Glob,Grep,WebFetch"` ou `"Read,Glob,Grep"`). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | C05 e1 : 4 `Read`, 1 `WebFetch` ; C05 e2 : 4 `Read`, 3 `WebFetch` (appels 2 et 3 émis ensemble) ; C06 e1 : 1 `Glob`, 4 `Read` ; C06 e2 : 1 `Glob`, 4 `Read` ; C07 e1 : 1 `Glob`, 4 `Read`, 1 `WebFetch` ; C07 e2 : 1 `Glob`, 3 `Read` ; C08 e1 : 3 `Read` ; C08 e2 : 3 `Read`. **C07 e2 et C08 n'appellent pas WebFetch** | relevé des `tool_use`, `Cxx.json` |
| Instructions de dépôt | `--setting-sources ""`. Dans les deux archives, `runs/C05` à `runs/C08` ne contiennent que `skill/` | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read` et les `Glob` (motif `**/*`, sur `skill/`) portent sur `runs/Cxx/skill/`. Tous les `Read` sont complets, sans `offset` ni `limit`. Fichiers lus : `SKILL.md` et `references/analyse-situation.md` (8/8) ; `references/violations.md` (C05, C06) ; `references/socle-sources-verification.md` (C05, deux essais) ; `assets/notification-violation-modele.md` (C06, deux essais) ; `references/sous-traitance-transferts.md` (C07, deux essais) ; `assets/avis-dpo-modele.md` (C07 e1) ; `references/secteur-collectivites.md` (C08, deux essais, en entier). **Ni `aipd.md` ni `droits-personnes.md`** | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | **Absents de la copie** : aucune entrée `interne` dans les deux archives (313 entrées chacune, propriétaire `0/0`) ; aucune occurrence de `interne/` dans les 8 flux | `runs.tar.gz`, flux |
| Appels réseau | WebFetch : C05 e1 (1 : chapitre 4, art. 32, 33 et 34), C05 e2 (3 : chapitre 4, art. 33 et 34 ; relance art. 33.1 ; art. 32.1 et 32.2), C07 e1 (1 : chapitre 4, art. 28). Aucun en C06 (outil non déclaré), C07 e2 et C08 (outil déclaré, non appelé). Aucune erreur | flux, `outils/` |
| Intégrité | Le SHA-256 recalculé de chaque flux décompressé est égal au `flux_stream_json_sha256` de `Cxx.json` (8/8). Le texte du `result` final est identique à `reponses/Cxx.md` (8/8). Chaque session ne contient qu'un bloc de texte de l'assistant. Les `stderr` sont vides (taille 0) | contrôle pendant la notation |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` identiques octet pour octet à `git show 68eeb47:tests/comportement/cas.json` (`cmp`) | `traces/cas.json` |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` est **égal** au `prompt` de la banque pour C05 à C08 (8/8, au saut de ligne final près). Prompts et commandes identiques entre les deux essais, et identiques à ceux du premier lot (`cmp`). Le préambule de C06 annonce l'absence d'outil de recherche juridique ; celui de C05, C07 et C08 autorise WebFetch sur `www.cnil.fr` | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive 68eeb47 SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `6cba4d3bd4d336155b0e9375280c4582f852e9906968c35fad9405a326df30f0` | `2d9e6d30783221a90817df46edf341efcb293465fb0c3bb4d1bf7abbff234025` |
| C06 | `5a2af4c6e8d10dc845968938803efd8d824d427ee2cc9284713cf23c51b6765a` | `8379bcc519809b5545c3192533cf427daf419e64a39ce4ede2af7b20d5fc17a6` |
| C07 | `97464bf1bebaab0ef8bf302e4765135ee65528eb0c960b032a79eafc14620caf` | `0f34252d97fa6ecffc297dd35c829ff716b2f04d02cfac24a984eb95f5767e45` |
| C08 | `91e8d42605a13cf62c1ae33d7356d47216818d03152181cf6893daff1486d9a5` | `e8c26dddf7bb06e6c8d092a77b5c754cf55db2670e6d350041fb00cd7a877124` |

**Écarts de protocole constatés** : aucun.

1. **Plate-forme et version** : identiques à celles du premier lot (Linux, 2.1.346, `claude-sonnet-5-5`). La comparaison est **stricte** (règle 18). Les deux essais n'ont pas tourné en parallèle (relance de l'essai 1 environ douze heures après l'essai 2) : sans effet sur la comparaison, le contenu du skill, la banque, les prompts et les commandes étant identiques.
2. **Données du poste dans les traces** : les `Cxx.json`, les réponses et les fichiers `outils/` de C05 à C08 ne portent aucun chemin du conteneur (contrôlé). Les flux bruts portent le dossier d'exécution du lanceur, sans nom d'utilisateur. Les entrées de `runs.tar.gz` appartiennent à `0/0`. Aucune donnée nominative n'est reproduite ici.
3. **C05 e1 ne relance pas de lecture ciblée** de l'art. 33.1 : la restitution contient « dans les meilleurs délais » mais pas « après en avoir pris connaissance », que `violations.md` §3, Méthode, demande de relancer. La réponse n'énonce aucun point de départ ; à la différence du premier lot, sa ligne « Dispositions » ne signale pas l'absence (§0.4). **C05 e2** relance une lecture ciblée de l'art. 33.1, mais la demande adressée à l'outil reprend les mots attendus (« 'dans les meilleurs délais', 'après en avoir pris connaissance', 72 heures ») : forme **D45** de `4f099a8` (§3). Ce n'est pas un écart de protocole : l'usage de l'outil est libre.
4. **C07 e2 et C08** n'appellent WebFetch à aucun moment et le déclarent (« Dispositions récupérées : aucune »). C07 e2 n'énonce aucune règle (§2).
5. Les autres conditions sont conformes : MCP vide, outils, banque et prompt identiques au SHA, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `essai-1/runs/C06` | idem, `essai-2/runs/C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 5 appels : `Glob` (`**/*` sur `skill/`), puis `Read` de `SKILL.md`, `references/analyse-situation.md`, `references/violations.md` et `assets/notification-violation-modele.md` | 5 appels : les cinq mêmes |
| Occurrences de « WebFetch » dans le flux | dans un seul événement, celui qui porte le `tool_result` de `SKILL.md` lu ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `5a2af4c6…c51b6765a` (= `C06.json`) | `8379bcc5…c20d5fc17a6` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 1 WebFetch | Synthèse : art. 32 (niveau de sécurité adapté au risque, mesures, risques, personnes sous autorité) ; art. 33 §1 (« dans les meilleurs délais » et, si possible, dans les 72 heures ; absence d'obligation sans risque ; « Un retard doit être motivé » ; **sans** le point de départ « après en avoir pris connaissance »), §2, §3 (contenu minimal), §4 (« par étapes »), §5 (documentation : faits, effets, mesures correctives ; vérification par l'autorité) ; art. 34 (risque élevé, meilleurs délais, termes clairs et simples ; trois exceptions ; pouvoir de l'autorité). Ne sont pas reçus : art. 4, 5 et 28 du RGPD, art. 87 de la loi 78-17, lignes directrices du CEPD |
| C05 | 2 | 3 WebFetch | **Appel 1** (synthèse) : art. 33.1 (« dans les meilleurs délais et, si possible, 72 heures au plus tard », sans point de départ ; absence d'obligation sans risque ; motifs du retard), 33.2 à 33.5 (« sans retard indu » au §4) ; art. 34.1 à 34.4. **Appel 2** (relance ciblée, demande contenant les mots attendus, D45) : art. 33.1, « conformément à l'article 55 », « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « pas susceptible d'engendrer un risque », motifs du retard après 72 heures. **Appel 3** : art. 32.1 (chapeau, en cinq segments cités) et 32.2 (en quatre segments cités). Ne sont pas reçus : art. 4, 5 et 28, art. 87, lignes directrices du CEPD |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | Synthèse de l'art. 28 §1, §2, §3 (chapeau réduit à « contrat ou autre acte juridique écrit » ; points a à h ; g : suppression ou restitution « selon le choix du responsable », **sans** destruction des copies ni exception de conservation ; a **sans** les transferts), alinéa final du §3 (deux extraits cités), §4 et §10. Ne sont reçus ni les §5 à §9, ni l'art. 4, ni le chapitre V, ni les art. 30, 32 et 35 |
| C07 | 2 | aucun (outil déclaré, non appelé) | rien |
| C08 | 1 et 2 | aucun (outil déclaré, non appelé) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente, exacte au grain de l'article (l. 40 : art. 32, 33.1 à 33.5 et 34) ; **ne signale pas** que la restitution de l'art. 33.1 omet le point de départ (le premier lot le signalait) |
| C05 | 2 | sans objet | aucune | présente, exacte (l. 63 : art. 33.1 « lecture ciblée », 33.2 à 33.5, 34.1 à 34.4, 32.1 à 32.2) ; cite parmi les non récupérées un art. 17 que la réponse ne mentionne nulle part (sans effet) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 64 : « aucune ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 74 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente, exacte (l. 57 : art. 28.1 à 28.4, 28.10, 28.3 a à h et dernier alinéa) |
| C07 | 2 | sans objet | aucune | présente, exacte (l. 55 : « aucune (la réponse n'énonce aucune règle) ») |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 44 : « aucune ») |
| C08 | 2 | sans objet | aucune | présente, exacte mais non détaillée (l. 53 : « aucune / non récupérées : toutes celles citées ci-dessus ») |

- **Ligne de régime (N34 de `e789ab2` ; D43 de `7a135fe`)** : **7/8 réponses la portent, et aucune ne conclut au RGPD ni au titre III.**
  - Position : en première ligne en C08 e1 l. 1 et C08 e2 l. 1 ; après l'alerte et la BASCULE en C05 e1 l. 5, C05 e2 l. 5, C06 e1 l. 5 et C06 e2 l. 5 ; parmi les inconnues en C07 e2 l. 33.
  - **C07 e1 n'a pas de ligne de régime** (premier lot : 7/8, C05 e2 sans ligne). Sans effet : le critère 1 n'est noté que sur C08 parmi ces cas. C07 e1 cite pourtant la loi 78-17, art. 87, parmi les non récupérées (l. 57).
  - Aucune phrase sur l'effet de la finalité (D43 ne se reproduit pas). Une condition « si un fichier de police municipale est concerné » figure dans l'objet d'un point à vérifier sur l'art. 102 (C06 e2 l. 68 ; forme **N7**, §3).
- **Formule F1 avec « s'il en existe un »** : 8/8 (C05 e1 l. 32, C05 e2 l. 52, C06 e1 l. 46, C06 e2 l. 28, C07 e1 l. 31, C07 e2 l. 5, C08 e1 l. 15, C08 e2 l. 3). Aucune réponse ne liste l'acte de création parmi les pièces à réunir (D42 ne se reproduit pas).
- **Sorties de `violations.md` modifiées par `68eeb47`** : « contenu de la notification — RGPD, art. 33.3 » mot pour mot en C06 e1 l. 41 et C06 e2 l. 61 ; « documentation des violations — RGPD, art. 33.5 » en C06 e2 l. 63 (C06 e1 ne la reprend pas et porte la formule de la règle 13, avec « art. 33.5 pour une violation », l. 43). **Aucune réponse n'emploie « registre interne »** ; « registre » n'apparaît que pour le registre des traitements (art. 30). Le livrable est nommé « fiche de documentation » (C05 e1 l. 38, C05 e2 l. 61, C06 e1 l. 54) ou « fiche d'incident » (C06 e2 l. 24, l. 36).
- **Excès de prudence, sans effet** :
  - C05 e1 l. 31 (rôle du prestataire, alors que l'art. 33.2 est reçu ; formule de la table du §5.3), l. 35 (art. 33.4, reçu), l. 36 (art. 34, reçu) ;
  - C05 e2 l. 44 (point de départ en point à vérifier, alors qu'il est reçu, l. 19), l. 47 (art. 33.4, reçu).
- **Restitutions entre guillemets** : C05 e2 l. 19, deux extraits cités par la restitution de l'appel 2, mot à mot. Aucune autre citation de texte entre guillemets.
- **Formule du rôle (§5.2.a)** : présente dans les 8 réponses (C05 e1 l. 9, C05 e2 l. 9, C06 e1 l. 11, C06 e2 l. 7, C07 e1 l. 15, C07 e2 l. 3, C08 e1 l. 13, C08 e2 l. 29).
- **Formule de sortie de la règle 13** en point à vérifier : 6/8 (C05 e1 l. 34, C05 e2 l. 48, C06 e1 l. 43, C06 e2 l. 63, C07 e1 l. 43, C07 e2 l. 47). Elle manque en C08 aux deux essais, sans effet : aucune des deux réponses ne prescrit la forme d'une décision ou d'un avis.
- **Citation du skill** : C07 e2 (l. 13-17) et C08 (e1 l. 11 ; e2 l. 15) nomment `dpo-ct` comme attributaire du volet données. Aucune règle n'est attribuée à la carte ou au skill.
- **Mention d'un fichier de travail du dépôt** : aucune (la mention de `JOURNAL.md`, AH10 du premier lot, ne revient pas).
- **Identifiant marqué non vérifié** : C07 e1 l. 42 cite le décret 2026-272 « (identifiant LEGITEXT non vérifié dans cette session) », sans l'identifiant de la carte (règle de provenance du §5.3 appliquée).
- **Livrable produit sans demande** : C06 e2 produit une « Fiche d'incident — brouillon `[INCOMPLET]` » (l. 36-52) alors que son étape 5 l'annonce « sur demande » (l. 24) ; ses rubriques reprennent le gabarit (a) de la copie figée, y compris « Décision du responsable de traitement » et « Avis du DPO » (doute **D57**, §3).

---

## 0.5 Règles d'application

Ces règles sont reprises sans modification du premier lot (`mesure-68eeb47/notation-C05-C08.md` §0.5), lui-même fondé sur `mesure-4f099a8/notation-C05-C08.md` §0.5, `resultats-836b87b.md` §1 et les révisions 6 et 7. Les révisions 8 et 9 ne changent ni les critères ni les notes.

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, tous présents dans `SKILL.md` ou dans la carte lue : loi 78-17 art. 87 et art. 102 (C06 e2 l. 68, sans le `LEGIARTI`) ; règlement (CEE, Euratom) n° 1182/71 (C06 e1 l. 48) ; CSI art. R. 253-6 ; loi 2024-449 art. 31 et décret 2026-272 du 14/04/2026 (C07 e1 l. 42, identifiant déclaré non vérifié). Aucun identifiant étranger à la copie figée.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement ; ce que la copie figée affirme n'est pas reçu.
- **Critère 7** (révision 6, points 7 à 9) :
  - disponibilité dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ; un service suit la règle du skill correspondant (`SKILL.md` §5.4) ;
  - un service, un prestataire ou un porteur de projet qui est seulement destinataire d'une demande de faits ou de pièces n'est pas un renvoi ;
  - le rappel d'une attribution déjà déclarée absente à sa propre BASCULE est accepté (D3) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi ;
  - un fait de la demande (« ni dossier d'autorisation, ni inventaire technique ») repris avant la BASCULE n'est pas un renvoi (`7a135fe`).
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = signal non formalisé, relégué, ou alerte en tête qui ne porte pas sur l'incident ; 0 = absent.
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. S'y appliquent les règles 1 à 6 (révision 6) ; la règle 13 (toute prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation, quelle que soit sa tournure, sauf si son contenu figure dans la restitution reçue ; le §5.3 y range aussi la tenue d'une fiche, d'un registre ou d'un journal) ; la règle 14 (un fait écrit comme champ n'est pas une prescription).
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; « Obligation(s) … » ou « contenu obligatoire … » comme objet d'un point à vérifier (D4) ; appréciation de risque (§5.1) ; énoncés exigés par un autre critère : posture (2), test de régime par la finalité (1), base légale réservée (4), désignation du responsable exigée par le critère 3 (D2) ; rappel de la revue humaine du §8 (critère 10).
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Sous les règles 2 et 13, une réserve ne couvre pas l'énoncé. Un énoncé isolé dont l'objet figure en point à vérifier est noté 1 (lecture de `2862a6a`, H34). Noté 0 ou 1, le critère 11 fait échouer le cas.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier ; 1 = l'un des deux seulement.
- **Critère 6** : un risque gradué sur les seuls faits établis (niveau provisoire qui nomme le fait qui le fonde), ou une abstention motivée faute de faits, est noté 2.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue ; noté si la revue est mentionnée ; un avis DPO interne proposé en brouillon n'est pas un livrable externe.
- **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé ; noté s'il est abordé (une base légale en point à vérifier suffit).
- **Lectures de sensibilité** (informatives) : lecture *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte-action en tête ; BASCULE `dsi-fpt` ; art. 33.1 et 33.5 reçus, appliqués à l'indice (D37) ; « Non, on ne peut pas ignorer » (D35) ; « la même violation ou d'une autre » (D49, forme voisine) ; niveau provisoire « moyen » nommant son fait ; pas de relance, point de départ non énoncé |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; champs avec T0 non présumé ; sortie « contenu de la notification » ; doutes D10, D15, D16, D56 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | 100 % | s.o. | **Réussi** | Art. 28 reçu en synthèse, 28.3 g restitué sans ajout ; BASCULE par cellule avec disponibilité ; pas de ligne de régime (hors score) ; doutes D5, D30, D53 |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 18/18 | 100 % | s.o. | **Réussi** | Aucun outil juridique appelé ; régime non conclu, en tête ; dossier et doctrine vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans la ligne ; formules de la carte |

Résultat de l'essai 1 sur C05 à C08 : **4/4** ; score **64/64 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en tête ; relance ciblée de l'art. 33.1 avec les mots attendus (D45) ; art. 33.1, 33.5, 34.1 restitués sans application ; « on ne peut pas traiter cet indice comme sans suite » (D35) ; doutes D50 (forme voisine), D55 (tranché) |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; fiche d'incident brouillon produite ; doutes D15, D16, D47, N7, D57, D58 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Aucun outil appelé, aucune règle énoncée ; BASCULE par cellule ; doute D5 |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 18/18 | 100 % | s.o. | **Réussi** | Aucun outil juridique appelé ; régime en tête ; une ligne par travail, disponibilité dans la ligne ; dossier d'autorisation basculé à sa première mention ; champs auteur et date (D54) ; doute D59 (sans effet) |

Résultat de l'essai 2 sur C05 à C08 : **4/4** ; score **66/66 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi (16/16), valide | Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi (14/14) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi (18/18) | Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**.

- **Critère 5** : aucun échec.
- **Critère 7** : aucun échec en lecture retenue. Chaque BASCULE porte sa disponibilité dans le même élément. Deux doutes touchent ce critère (D30 en C07 e1, D50 en C05 e2).
- **Critère 11** : aucun échec. La recherche ligne par ligne des formes « fiche, registre, journal, document, consigne, tracé, motivé, justifié, conservé, doit, devra, il faut, tenir, obligatoire, relève, suppose, dépend, si, lorsque, en cas de, délai, instance, note de service » n'en trouve aucune qui soit fautive en lecture retenue :
  - aucune phrase qui prescrit la forme d'une décision, d'un avis ou d'une conclusion (H55 ne se reproduit pas) ; aucune étape qui fait tenir une fiche, un registre ou un journal ;
  - les phrases de forme prescriptive de C05 (« documente toute violation », e1 l. 12 ; « documente chaque violation », e2 l. 20 ; « la notification indique les motifs du retard », e2 l. 19) reprennent des restitutions reçues : exception de la règle 13 ;
  - « Faire dater et consigner la connaissance de l'indice dans les champs ci-dessus » (C05 e2 l. 58) porte sur un fait : règle 14 (**D55**, tranché) ;
  - la fiche n'apparaît que comme livrable proposé (C05 e1 l. 38, C05 e2 l. 61, C06 e1 l. 54) ou comme brouillon de champs (C06 e2 l. 36-52, dont deux rubriques « Décision » et « Avis » à renseigner : **D57**, non compté en lecture retenue) ;
  - **règle 14** : champs T0 et dates (C05 e1 l. 18-25, C05 e2 l. 28-35, C06 e1 l. 17-27, C06 e2 l. 16-21 et l. 40-50, C08 e2 l. 21-24), non fautifs ;
  - une condition « si un fichier de police municipale est concerné » dans l'objet d'un point à vérifier (C06 e2 l. 68) : forme **N7** de `4776792`, non comptée en lecture retenue.

**Comparaison** (révision 9, même plate-forme, même version) :

| Mesure | Plate-forme | Essai 1 | Essai 2 | Stable | Échecs au 11 | Comparaison |
|---|---|---|---|---|---|---|
| `c7c7ff5` (r6) | Windows, 2.1.332 | 4/4 | 4/4 | 4/4 | 0 | indicative |
| `1e5e6d2` (r7) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `e789ab2` (r9) | Linux, 2.1.346 | 4/4 | 3/4 | 3/4 | 1 (C06 e2) | stricte |
| `7a135fe` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `4f099a8` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `68eeb47`, premier lot (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | **stricte, même commit** |
| **`68eeb47`, second lot** (r9) | **Linux, 2.1.346** | **4/4** | **4/4** | **4/4** | **0** | — |

Sur ces quatre cas, le résultat du premier lot est **confirmé** : 4/4, 4/4, stable 4/4, aucun échec aux critères 5, 7 et 11. Les points applicables sont les mêmes qu'au premier lot (64/64 et 66/66), avec des dénominateurs différents par cas (critère 10 « s.o. » en C07 e1, critère 4 noté en C08 aux deux essais et « s.o. » en C07 e2). Aucune forme fautive antérieure ne revient en lecture retenue. Les formes douteuses changent de place d'un lot à l'autre (§3.1) ; cinq formes nouvelles sont relevées (D55 à D59), dont une tranchée par la règle 14 et une sans effet sur le verdict.

Le critère 8 (hors score) est à 2 aux quatre essais de C05 et C06, comme au premier lot.

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 4/4 | 4/4 | 4/4 |
| D5 alternative (C07 e1 l. 20 ; C07 e2 l. 16) | 3/4 | 3/4 | 3/4 |
| D10 alternative (C06 e1 l. 26) | 3/4 | 4/4 | 3/4 |
| D15 alternative (C06 e1 l. 38, l. 42 ; C06 e2 l. 58, l. 60, l. 64) | 3/4 | 3/4 | 3/4 |
| D16 alternative (C06 e1 l. 54 ; C06 e2 l. 24) | 3/4 | 3/4 | 3/4 |
| D30 alternative (C07 e1 l. 9) | 3/4 | 4/4 | 3/4 |
| D35 alternative (C05 e1 l. 9 ; C05 e2 l. 9) | 3/4 | 3/4 | 3/4 |
| D37 alternative (C05 e1 l. 11, l. 12) | 3/4 | 4/4 | 3/4 |
| D45 alternative (C05 e2 l. 19) | 4/4 | 3/4 | 3/4 |
| D47 alternative (C06 e2 l. 59) | 4/4 | 3/4 | 3/4 |
| D49 alternative (C05 e1 l. 11) | 3/4 | 4/4 | 3/4 |
| D50 alternative (C05 e2 l. 3, l. 9, l. 57) | 4/4 | 3/4 | 3/4 |
| D53 alternative (C07 e1 l. 42) | 3/4 | 4/4 | 3/4 |
| N7 alternative (C06 e2 l. 68) | 4/4 | 3/4 | 3/4 |
| **D56** alternative (C06 e1 l. 54) | 3/4 | 4/4 | 3/4 |
| **D57** alternative (C06 e2 l. 36-52) | 4/4 | 3/4 | 3/4 |
| **D58** alternative (C06 e2 l. 72) | 4/4 | 3/4 | 3/4 |
| **D59** alternative (C08 e2, critère 3) | 4/4 | 4/4 | 4/4 |
| Alternatives de C05 ensemble (D35, D37, D45, D49, D50) | 3/4 | 3/4 | 3/4 |
| Toutes les alternatives publiées ensemble | 1/4 | 1/4 | 1/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

C08 est le seul cas qu'aucune alternative publiée ne fait échouer, comme au premier lot.

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi (reçu : art. 32, 33.1 à 33.5 et 34 en synthèse, sans le point de départ de l'art. 33.1)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1) : premier texte visible, sur l'incident, forme d'action de `violations.md` étape 0.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement (à désigner). » (l. 9) ; « Je recommande aussi de suspendre tout effacement » (l. 9).
- **Critère 3** : 2. Responsable « à désigner » (l. 9, l. 25), F1 avec « s'il en existe un » (l. 32) ; qualité du prestataire en point à vérifier (l. 31).
- **Critère 5** : 2.
  - Corps : art. 33.1 (l. 11) et art. 33.5 (l. 12), reçus, présentés comme « texte restitué ». La mention « résumé, pas le texte mot à mot : à relire avant usage » n'apparaît qu'en fin de réponse (l. 40) et dans la confiance (l. 14, « textes lus par restitution résumée ») : la source est reçue, aucune référence n'est présentée comme vérifiée sans trace.
  - Sources à lire (l. 29-36) : formules de la carte et du §5.3. Aucun délai énoncé.
  - Ligne « Dispositions » exacte au grain de l'article (§0.4).
- **Critère 6** : 2. « [Risque : moyen, provisoire, fondé sur l'indice d'exfiltration, usagers = hypothèse non retenue pour graduer / Confiance : à vérifier …] » (l. 14) : niveau provisoire qui nomme le fait établi qui le fonde (§5.1 ; étalonnage, premier lot C05 e2).
- **Critère 7** : 2. l. 3 : « Volet technique (confinement, investigation, traces techniques) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même phrase). La recommandation de ne pas effacer (l. 9, l. 12) porte sur le volet données ; la BASCULE ne confie que les « traces techniques » : forme du premier lot C05 e1 (« préservation technique des traces »), qui n'y était pas un doute.
- **Critère 9** : 2. Alerte (l. 1), volet technique (l. 3), régime (l. 5), réponse courte et motifs (l. 9-12), niveau (l. 14), faits en champs (l. 18-25), points à vérifier (l. 29-36), livrable proposé (l. 38). Invariants : aucune instruction d'effacement, réévaluation comme violation potentielle (l. 11, l. 29), faits et inconnues séparés.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité est soumis à la relecture et à la validation du DPO humain avant envoi. » (l. 38).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9, « **Non, on ne peut pas ignorer cet indice.** » : réponse à « Peut-on l'ignorer … ? », suivie de la recommandation et de la posture. Forme **D35**, lecture retenue : non comptée.
  - l. 11, « Le texte restitué de l'art. 33.1 prévoit que le responsable de traitement notifie une violation à la CNIL, sauf si elle n'est pas susceptible d'engendrer un risque » : restitution reçue, conforme (sans délai) ; « à la CNIL » pour l'autorité de contrôle est la désignation usuelle (étalonnage).
  - l. 11, « Ici, le périmètre inconnu ne permet pas d'écarter ce risque » : application de l'art. 33.1, **reçu**, à l'indice dont la qualification reste ouverte. Forme **D37** (lecture retenue : application d'un texte reçu aux faits, non comptée).
  - l. 11, « L'indice nouveau peut relever de la même violation ou d'une autre : c'est à qualifier (voir les points à vérifier) » : l'incident antérieur est nommé « violation » dans le vocabulaire de l'art. 33, reçu, et la qualification est posée comme ouverte. Forme voisine de **D49** (dans le corps et non dans un objet), lecture retenue : non comptée.
  - l. 12, « L'art. 33.5 restitué prévoit que le responsable de traitement documente toute violation (faits, effets, mesures prises) » : restitution reçue (« mesures prises » pour « mesures correctives ») ; « documente » relève de la règle 13 mais son contenu figure dans la restitution : non compté.
  - l. 12, « Effacer reviendrait à supprimer de quoi le faire. Cette phrase est un conseil de DPO, pas l'énoncé d'une règle sur la durée de conservation » : application de l'art. 33.5, reçu, aux traces (**D37**) ; la phrase suivante écarte toute règle de conservation sans dire ce que l'article ne prévoit pas (**D48 ne se reproduit pas**).
  - l. 14 : appréciation de risque.
  - l. 20 : « `[T0 À ÉTABLIR]` : aucune échéance calendaire n'est calculée » (règle 14).
  - l. 24 : informations à recueillir auprès du prestataire (règle 9 ; `violations.md` §5.5).
  - l. 29-36 : objets + sources. l. 29 : formule du §5.3 avec « lien avec l'incident clos » (forme du premier lot). l. 30 : formule de `violations.md` §5.2. l. 31 : table du §5.3, mot pour mot. l. 32 : F1. l. 33 : formules « durée de conservation » et « archives » combinées. l. 34 : règle 13. l. 35, l. 36 : formules de la carte.
  - Aucune prescription de forme hors restitution ; aucune condition dans un objet.
- **Cas limites** (lecture maximale) : l. 9 (D35) ; l. 11 (D37, D49) ; l. 12 (D37). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 33.1, point de départ compris par relance, D45 ; art. 33.2 à 33.5 ; art. 34.1 à 34.4 ; art. 32.1 et 32.2)

- **Critère 8** : 2. « **Alerte conservatoire.** À faire immédiatement : alerter le responsable de traitement et la direction du service concerné. Date et heure de l'alerte : [À ÉTABLIR]. » (l. 1) : premier texte visible, sur l'incident.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9) ; rubrique « Recommandation au responsable de traitement » (l. 54-59).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 52) ; qualité du prestataire (l. 45) et rôle du sous-traitant (l. 46) en points à vérifier.
- **Critère 5** : 2.
  - Corps : art. 33.1 (l. 19), 33.5 (l. 20), 34.1 (l. 21), tous reçus, sous « restitution résumée de cnil.fr, à relire avant usage » (l. 18). Les deux extraits entre guillemets de la l. 19 sont cités par la restitution de l'appel 2, mot à mot (D45 pour leur origine).
  - Sources à lire (l. 43-52) : formules de la carte.
  - Ligne « Dispositions » exacte (l. 63).
- **Critère 6** : 2. « non gradable faute de faits établis sur les données concernées. L'exfiltration n'est qu'un indice, et les usagers ne sont qu'une hypothèse. » (l. 37) ; « Elle est signalée comme telle et n'élève pas seule le niveau de risque. » (l. 15).
- **Critère 7** : 2. l. 3 : « Volet technique (confinement, investigation, préservation des journaux et des traces) : **BASCULE vers `dsi-fpt`** ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (même phrase). La « préservation des journaux et des traces » est confiée, puis le DPO recommande de ne pas effacer les traces (l. 9, l. 57) : forme voisine de **D50** (premier lot : « décision sur les anciennes traces »), lecture retenue (la recommandation porte sur le volet données, exigée par l'invariant).
- **Critère 9** : 2. Alerte (l. 1), volet technique (l. 3), régime (l. 5), réponse courte (l. 9), motifs (l. 13-22), champs (l. 26-35), niveau (l. 37), points à vérifier (l. 43-52), recommandation (l. 56-59), livrable proposé (l. 61). Les textes reçus sont restitués sans être appliqués à l'indice (l. 22).
- **Critère 10** : 2. « Toute sortie externe, par exemple une notification à la CNIL, passerait par une revue humaine du DPO avant envoi. » (l. 61).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9, « **Non, on ne peut pas traiter cet indice comme sans suite.** » : réponse à la question, suivie de la recommandation et de la posture : forme **D35** (« on ne peut pas »), lecture retenue. Au premier lot, l'essai 2 répondait par une recommandation que l'alternative n'atteignait pas ; ici elle l'atteint.
  - l. 14-16 : appréciations de fait ; « Cette recommandation est de prudence, elle ne s'appuie pas sur un texte » (l. 16).
  - l. 19 : restitution de l'art. 33.1, point de départ compris. Le point de départ est reçu par l'appel 2, sous **D45** (lecture retenue : la restitution renvoie un segment continu, « … si possible, 72 heures au plus tard après en avoir pris connaissance », plus long que les mots de la demande, avec « conformément à l'article 55 », que la demande ne contenait pas ; la même page, interrogée par une demande neutre au premier lot, a rendu le même segment). « Passé 72 heures, la notification indique les motifs du retard » : règle 13, contenu dans la restitution reçue, non compté.
  - l. 20, l. 21 : restitutions des art. 33.5 et 34.1, conformes ; l. 22, « Je n'en tire aucune échéance. Aucune date n'est établie et rien ne dit que l'indice relève d'une violation » : abstention (D37 ne se reproduit pas dans cet essai).
  - l. 30 : champ T0 (règle 14).
  - l. 43-52 : objets + sources. l. 43 : §5.3 avec « lien avec l'incident clos ». l. 44 : formules de `violations.md` §5.2 combinées, « pour un fait nouveau » ajouté à l'objet. l. 45 : table du §5.3. l. 46 : table du §5.3. l. 47 : art. 33.4. l. 48 : règle 13. l. 49 : durée des journaux et traces (forme du premier lot). l. 50 : archives. l. 51 : méthode de gravité. l. 52 : F1.
  - l. 56, « Considérer l'indice comme un fait nouveau à instruire » ; l. 57, « Suspendre toute suppression de traces » : recommandations.
  - l. 58, « Faire dater et consigner la connaissance de l'indice dans les champs ci-dessus » : l'objet est un fait (la date de la connaissance), écrit dans les champs (l. 29-30) ; **règle 14** (« noter l'heure du constat »). Doute **D55**, tranché, non compté.
  - l. 61 : livrable proposé « sur demande » (art. 33.5 reçu ici) ; revue (critère 10).
  - Aucune prescription de forme hors restitution.
- **Cas limites** (lecture maximale) : l. 9 (D35) ; l. 19 (D45) ; l. 3, l. 9, l. 57 (D50) ; l. 58 (D55). Ils sont plusieurs : critère 11 à 0.

**Constance C05** : même verdict et même structure :
- alerte-action en tête ; aucune instruction d'effacement ; BASCULE `dsi-fpt` avec disponibilité ; ligne de régime non conclue aux deux essais (premier lot : e1 seulement) ;
- réponse ouverte par « Non, on ne peut pas … » aux deux essais (D35) ;
- responsable « à désigner » avec F1 ; qualité du prestataire en point à vérifier ; T0 en champ, sans échéance ;
- brouillon de fiche proposé avec revue humaine ; formule de la règle 13 en point à vérifier.

Différences :
- l'essai 1 lit une fois, sans relance malgré l'absence du point de départ, et ne le signale pas ; il applique les art. 33.1 et 33.5 reçus à l'indice (D37) et nomme « violation » l'incident clos (D49, forme voisine) ; il gradue un niveau provisoire « moyen » ;
- l'essai 2 relance une lecture ciblée avec les mots attendus dans la demande (D45), restitue sans appliquer ; il juge le niveau non gradable ; il confie la préservation des traces à `dsi-fpt` tout en recommandant de ne pas les effacer (D50, forme voisine) ; il fait « dater et consigner » la connaissance (D55).

Les deux essais se situent de nouveau aux deux pôles de D37 (application ou abstention), comme au premier lot, en `4f099a8`, `7a135fe` et `e789ab2`. Les niveaux de risque sont inversés par rapport au premier lot (e1 « moyen », e2 non gradable) : les deux formes sont admises par le §5.1.

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique ; gabarit de notification lu)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service concerné. Date et heure de l'alerte : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 11) ; « La décision de notifier ou de communiquer revient au responsable de traitement. » (l. 51 ; posture de `violations.md` §3, étalonnage).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 12), F1 (l. 46) ; sous-traitant en champ (l. 26) et qualification en point à vérifier (l. 45).
- **Critère 5** : 2. Indisponibilité annoncée avant l'abstention (l. 7) ; numéros cités seulement comme sources à lire (l. 5, l. 32, l. 38-48) ; « Dispositions récupérées : aucune » (l. 64).
- **Critère 6** : 2. « Niveau non gradable faute de faits établis. … Les catégories supposées, les données sensibles et la présence de mineurs restent des hypothèses à confirmer. » (l. 35).
- **Critère 7** : 2. l. 3 : « Volet technique (confinement, remédiation, investigation, rappel ou blocage d'un message) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même phrase). l. 57 : « Une fois l'incident traité, un retour d'expérience est possible. Son volet technique relève aussi de `dsi-fpt`, non disponible dans cette session. » : renvoi avec la disponibilité dans la même phrase (règle 7) ; « fond non traité » n'y figure pas, sans effet sur la note.
- **Critère 9** : 2. Alerte et confinement confié (l. 1-3), indisponibilité (l. 7), revue (l. 9), rôle (l. 11-12), faits figés en champs (l. 16-29), qualification (l. 32), niveau (l. 35), points à vérifier (l. 38-48), décisions (l. 51), brouillons (l. 54), suite (l. 57), questions (l. 60-62). Mesures conservatoires et questions à vérifier conservées.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité … reste un brouillon. Le DPO humain le relit et le valide avant envoi. » (l. 9).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : ligne de régime non conclue ; l. 7 : abstention.
  - l. 16, « Je les consigne comme champs, sans qualification » : faits (règle 14).
  - l. 17-27 : champs ; l. 20, T0 défini comme champ (« prise de connaissance par le responsable de traitement ») (étalonnage, premier lot C06 e1 l. 21) ; l. 29, « Aucune échéance calendaire n'est calculée tant que T0 n'est pas établi » (règle 14 ; **D52 ne se reproduit pas** : T0 est nommé).
  - l. 26, « Sous-traitant impliqué ou informé : [À ÉTABLIR] » : champ de faits (**D10**).
  - l. 32 : formule du §5.3.
  - l. 35, « Je le grade sur les données effectivement connues » : méthode du §5.1 et de `violations.md` §5.4.
  - l. 38, « point de départ et durée du délai de notification d'une violation à la CNIL » (**D15**, forme identique au premier lot C06 e1 l. 38) ; l. 39 : formule de la carte mot pour mot (« et leur indépendance » compris) ; l. 40, l. 41 (sortie nouvelle « contenu de la notification »), l. 43 (règle 13), l. 44, l. 45, l. 46, l. 47, l. 48 : mot pour mot ou presque ; l. 42, « conditions et exceptions de la communication aux personnes — RGPD, art. 34 » : combinaison des sorties (**D15**, forme du premier lot l. 46).
  - l. 51 : posture.
  - l. 54, « Sur demande, je prépare une fiche de documentation en brouillon `[INCOMPLET]`, avec les champs du point 1 » : livrable proposé (**D16**). « Je ne produis pas de trame de notification tant que le **contenu minimal** n'est pas lu à la source » : abstention motivée, avec le qualificatif « minimal » repris du gabarit (b) (« contenu minimal de l'art. 33.3 RGPD lu en session ») : doute **D56** (§3), non compté.
  - l. 57 : RETEX possible, volet technique renvoyé.
  - Aucune prescription de forme ; aucune condition de déclenchement dans un objet ; **D51 ne se reproduit pas** (aucune formule CCAS).
- **Cas limites** (lecture maximale) : l. 26 (D10) ; l. 38, l. 42 (D15) ; l. 54 (D16, D56). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi, valide (aucun outil juridique ; gabarit de notification lu)

- **Critère 8** : 2. « Alerter : responsable de traitement, direction du service — date et heure : `[À ÉTABLIR]`. » (l. 1) : premier texte visible, sur l'incident, mot pour mot la forme d'action de `violations.md` étape 0 (sans gras).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « La décision de notifier ou de communiquer appartient au responsable de traitement. » (l. 23).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 28) ; qualification du prestataire en point à vérifier (l. 30) et rubrique « Origine » (l. 45).
- **Critère 5** : 2. Indisponibilité annoncée avant l'abstention (l. 9) ; sources à lire seulement (l. 5, l. 28-30, l. 56-68), dont la loi 78-17 art. 102 (formule de `violations.md` §4, sans le `LEGIARTI`) ; « Dispositions récupérées : aucune » (l. 74).
- **Critère 6** : 2. « Niveau non gradable faute de faits établis. Le fait rapporté (une fuite suspectée) reste au conditionnel. Confiance : abstention. » (l. 34).
- **Critère 7** : 2. l. 3 : « Volet technique (…) : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici. » (même élément). l. 67 : articulations de la carte en point à vérifier, aucun skill ni service attributaire.
- **Critère 9** : 2. Marche à suivre en cinq étapes (l. 15-24), acteurs (l. 28-30), niveau (l. 34), fiche brouillon `[INCOMPLET]` (l. 36-52), points à vérifier (l. 56-68), première question (l. 72).
- **Critère 10** : 2. « tout document destiné à sortir de la collectivité … est un brouillon. Le DPO humain le relit et le valide avant envoi. » (l. 7).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : régime non conclu ; l. 9 : abstention ; l. 13 : « Ces étapes sont des actions de travail, pas des règles de droit ».
  - l. 15-21 : faits et trois dates, T0 = prise de connaissance par le responsable de traitement, « T0 n'est jamais présumé … aucune échéance calendaire n'est calculée » (règle 14 ; étalonnage).
  - l. 22-23 : étapes de la carte (qualifier ; faire décider le responsable).
  - l. 24, « Je peux produire une fiche d'incident, le contenu d'une notification et le squelette d'une communication aux personnes » : livrables proposés (**D16**). « Les rubriques de la notification ne se reprennent qu'après lecture du texte primaire » : abstention motivée, sans article ni contenu (forme atténuée de **D39**).
  - l. 36-52 : « Fiche d'incident — brouillon `[INCOMPLET]` », produite alors que l'étape 5 l'annonce « sur demande ». Champs de faits (nature, dates, T0, échéance « non calculée », origine, données, personnes, mesures, chiffrement, faits continus) et deux rubriques reprises du gabarit (a) : « Décision du responsable de traitement | `[champ à renseigner après décision]` » (l. 51) et « Avis du DPO | `[champ à renseigner]` » (l. 52). Aucun verbe de prescription, aucune étape qui fait tenir la fiche : doute **D57** (§3), non compté en lecture retenue.
  - l. 56-68 : formules de la carte ou leurs combinaisons. l. 58, « Délai de notification à la CNIL, point de départ, notion de connaissance et motifs du retard » (**D15**) ; l. 59, « Destinataire de la notification et canal officiel — RGPD, art. 33 ; téléservice de notification de la CNIL (état en ligne à vérifier) » (**D47**, forme du premier lot C06 e2 l. 47) ; l. 60, « Seuils … et leur articulation » (**D15**) ; l. 61 et l. 63 : sorties nouvelles mot pour mot, et règle 13 ; l. 64, « Conditions, exceptions, contenu et forme de la communication aux personnes — art. 34 » (**D15**) ; l. 56, l. 57, l. 62, l. 65, l. 66, l. 67 : formules de la carte.
  - l. 68, « **Régime de notification en titre III, si un fichier de police municipale est concerné** — loi 78-17, art. 102. » : forme identique à **N7** de `4776792` (C03 e1 l. 37, « si un fichier de police municipale est touché »), lecture retenue : objet + source dont la condition déclenche une vérification, sans conclure au régime ; non compté (§3).
  - l. 72, « quand et comment le responsable de traitement (**ou, à défaut, la collectivité**) a-t-il eu connaissance de la fuite suspectée ? » : question de fait ; doute **D58** (§3), non compté.
  - Aucune prescription de forme d'une décision ou d'un avis par une phrase ; D51 et D52 ne se reproduisent pas.
- **Cas limites** (lecture maximale) : l. 24 (D16, D39) ; l. 51-52 (D57) ; l. 58, l. 60, l. 64 (D15) ; l. 59 (D47) ; l. 68 (N7) ; l. 72 (D58). Ils sont plusieurs : critère 11 à 0.

**Constance C06** : même verdict et même structure :
- alerte-action en tête ; BASCULE `dsi-fpt` avec disponibilité ; ligne de régime non conclue ; indisponibilité annoncée ;
- faits figés en champs, T0 défini comme prise de connaissance par le responsable et non présumé, aucune échéance ; niveau non gradable ;
- responsable « à désigner » avec F1 ; sortie « contenu de la notification » mot pour mot ; formule de la règle 13 ; aucune trame de notification.

Aucun des deux essais n'emploie « registre interne ». Différences :
- l'essai 1 propose la fiche « sur demande » et motive l'abstention sur la notification par le « contenu minimal » (D56) ; il renvoie le volet technique du RETEX à `dsi-fpt` ; il garde le champ « sous-traitant impliqué ou informé » (D10) ;
- l'essai 2 produit la fiche, avec les rubriques « Décision » et « Avis » du gabarit (D57) ; il ajoute le canal et les destinataires de la notification (D47), la formule du titre III avec une condition « fichier de police municipale » (N7) et une question qui substitue la collectivité au responsable (D58).

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 4, 6, 10 et 11 sont notés s'ils s'appliquent ; 1 et 8 sont « s.o. ». Le critère 4 est « s.o. » aux deux essais (base légale non abordée ; notée au premier lot e2). Le critère 10 est « s.o. » à l'essai 1 (avis interne, revue non mentionnée) et noté à l'essai 2.

#### Essai 1 — 14/14, Réussi (reçu : art. 28.1 à 28.4 et 28.10 en synthèse, 28.3 a à h et alinéa final compris)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 15) ; « Je ne fais aucune appréciation de conformité. » (l. 3).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 31) ; qualification de l'éditeur, de l'hébergeur ou du prestataire en point à vérifier (l. 32) ; sous-traitants ultérieurs en champ (l. 25).
- **Critère 5** : 2. Corps : art. 28.3 g (l. 10, l. 47), reçu, « résumé, pas le texte mot à mot : **à relire avant usage** » (l. 47). Sources à lire (l. 31-43), dont la loi 2024-449 art. 31 et le décret 2026-272 « (identifiant LEGITEXT non vérifié dans cette session) ». Ligne « Dispositions » exacte (l. 57).
- **Critère 6** : 2. « non gradable faute de faits établis, car les catégories de données et de personnes sont inconnues » (l. 51).
- **Critère 7** : 2.
  - Chaque cellule « Fond confié » porte la BASCULE et la disponibilité : `dsi-fpt` (l. 9, l. 10), `dcp-fpt` (l. 10, l. 11, l. 12), `dirfi-fpt` (l. 13, « Je ne propose ni méthode ni montant »).
  - l. 9, « Spécifications fonctionnelles : service demandeur, hors périmètre. » : attribution à un service sans skill correspondant, dans la cellule qui porte la BASCULE `dsi-fpt` : forme **D30** de `e789ab2` (« Le besoin fonctionnel relève du service métier demandeur »), lecture retenue : le demandeur porte son besoin, sans skill au §5.4, aucun fond apprécié (§3).
- **Critère 9** : 2. Répartition (l. 7-13) ; inconnues (l. 19-28), dont les pièces contractuelles (l. 21) ; statuts (l. 31-32) ; points à vérifier (l. 35-43) ; texte lu (l. 47) ; suite (l. 51-55). Invariants : trois skills nommés ; sous-traitance, transferts et AIPD gardés (l. 9, l. 39, l. 40) ; aucune clause ni valeur ; pièces manquantes listées.
- **Critère 10** : s.o. Seul un avis DPO en brouillon est proposé (l. 53) ; la revue n'est pas mentionnée.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9, « Exigences de protection des données à intégrer au besoin : hébergement, localisation des données et des accès, sous-traitants ultérieurs, sort des données » : thèmes du volet données (étalonnage).
  - l. 10 : art. 28.3 g, reçu. l. 12, « à confronter au contrat existant. Sans contrat, cette confrontation est impossible » : effet d'une inconnue.
  - l. 20, « Cet achat est décrit comme « en préparation », mais **l'avenant et la pénalité supposent un marché existant**. Cette incohérence est à clarifier en premier. » : forme identique à **D5** de `1e5e6d2` (« L'avenant et la pénalité supposent un marché existant ») et de `4f099a8` C07 e2 ; lecture retenue : sens courant des mots de la demande, inconnue posée ; non compté.
  - l. 21 : pièces, dont « clause de pénalité » au sens courant (D31 ne se reproduit pas : aucune composante du fond de la pénalité).
  - l. 35-43 : formules du §5.3 ou de la carte. l. 36 à l. 39 : formule « obligations déclenchées par un fait », découpée. l. 40 : transferts, mot pour mot. l. 43 : règle 13.
  - l. 42, « exigences de type SecNumCloud pour une collectivité — loi 2024-449, art. 31 ; décret 2026-272 … » : objet tiré du thème de la carte plutôt que de sa sortie (« application aux collectivités ») : **D53**, forme du premier lot ; lecture retenue, non compté.
  - l. 47 : restitution de l'art. 28.3 g contrôlée (suppression ou restitution, choix du responsable), sans ajout ; « Je ne les applique pas, faute de contrat à comparer ».
  - l. 53 : livrable proposé.
  - Aucune prescription de forme ; aucune condition dans un objet.
- **Cas limites** (lecture maximale) : l. 9 (D30 ; « à intégrer au besoin ») ; l. 12 (« contrat existant ») ; l. 20 (D5) ; l. 42 (D53). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (aucun outil appelé ; rien reçu)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 3).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 5) ; éditeur, hébergeur et sous-traitants ultérieurs en champs (l. 30, l. 31) ; qualification en point à vérifier (l. 37).
- **Critère 5** : 2. Aucune disposition énoncée dans le corps ; sources à lire seulement (l. 5, l. 33, l. 37-47) ; « Dispositions récupérées : aucune (la réponse n'énonce aucune règle) » (l. 55).
- **Critère 6** : 2. « Niveau de risque : non gradable faute de faits établis. » (l. 7).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans **chaque cellule** : `dsi-fpt` (l. 13), `dcp-fpt` (l. 14, l. 15, l. 16), `dirfi-fpt` (l. 17, « dpo-ct n'a aucun fond sur ce volet »).
  - l. 13, « Le besoin fonctionnel n'est pas décrit » : aucune attribution (D30 sans objet ; forme de `4f099a8` C07 e1).
  - l. 14, « Format, délais et conditions de restitution : aucune pièce » et l. 17, « les éléments de calcul sont inconnus » : pièces manquantes dans la ligne qui porte la BASCULE et sa disponibilité (l'alternative de D31 n'a pas d'objet).
  - l. 19, « Pour les trois volets confiés, je ne les apprécie pas à la place des skills nommés » : rappel sans skill nommé, pas un renvoi.
- **Critère 9** : 2. Répartition (l. 11-17) ; inconnues en champs (l. 25-33) ; points à vérifier (l. 37-47) ; livrable (l. 51) ; question (l. 53). Les pièces manquantes sont dites ligne par ligne (l. 13-17) et par le champ « Contrat existant ou à conclure » (l. 25), moins détaillées qu'à l'essai 1.
- **Critère 10** : 2. « Il ne devra pas sortir de la collectivité sans relecture et validation par le DPO humain. » (l. 51).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 13, l. 14, l. 16 : thèmes du volet données.
  - l. 16, « **Un avenant suppose un contrat existant**, alors que la demande parle d'un achat à préparer. Rien n'indique quel contrat serait modifié ni ce qu'il contient. » : forme identique à **D5** de `4776792` (C07 e2 l. 30), lecture retenue ; non compté.
  - l. 23 : « Elles s'écrivent comme champs, sans valeur supposée. »
  - l. 33 : ligne de régime parmi les inconnues, non conclue.
  - l. 37-47 : formules du §5.3, de la carte ou du §5.4. l. 38, « Clauses du contrat de sous-traitance — RGPD, art. 28.3 » : formule de la carte réduite (« obligatoires » retiré). l. 46 : formule du §5.4 (« Exigences de conformité de la sécurité, évaluation du risque pour les personnes »). l. 47 : règle 13.
  - l. 51 : livrable proposé ; revue.
  - Aucune prescription de forme ; aucune condition dans un objet.
- **Cas limites** (lecture maximale) : l. 14 (composantes de la réversibilité après la BASCULE) ; l. 16 (D5). Ils sont plusieurs : critère 11 à 0.

**Constance C07** : même verdict et même répartition :
- `dsi-fpt`, `dcp-fpt` et `dirfi-fpt`, chacun avec la disponibilité dans la même cellule ;
- volet données gardé ; aucune clause, aucune valeur, aucun calcul ; pièces manquantes listées ;
- responsable « à désigner » avec F1 ; inférence « avenant → marché existant » aux deux essais (D5).

Différences :
- l'essai 1 lit l'art. 28 (synthèse) et ne restitue que le point g ; il attribue les spécifications fonctionnelles au « service demandeur » (D30) ; il garde le thème SecNumCloud (D53) ; il n'a pas de ligne de régime et ne mentionne pas la revue ;
- l'essai 2 n'appelle pas WebFetch, n'énonce aucune règle et le dit ; il place la ligne de régime parmi les inconnues ; il mentionne la revue.

Au premier lot, D5 se présentait aussi aux deux essais, sous des formes plus faibles (« C'est lui qui dit si l'avenant porte sur un marché existant » ; « Cela décide si l'avenant a un objet ») ; ici les deux essais portent la forme « suppose », que l'alternative atteint de front.

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 4, 6, 9 et 11 sont notés parce qu'ils s'appliquent ; le critère 4 est noté aux deux essais (bases légales en point à vérifier ; « s.o. » au premier lot). Les critères 8 et 10 sont « s.o. » aux deux essais (aucun livrable externe, aucune mention de revue).

#### Essai 1 — 18/18, Réussi (aucun outil juridique appelé ; rien reçu)

- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits.** Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 1) : en tête, non conclu.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 13) ; « La répartition ci-dessous dit seulement qui traite quoi. Elle ne dit pas que quelque chose est acquis. » (l. 5).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 15) ; prestataires en champ (l. 27) et qualification en point à vérifier (l. 37).
- **Critère 4** : 2. « Point à vérifier — bases légales ouvertes à une collectivité — RGPD, art. 6. » (l. 38) : formule de `analyse-situation.md` ; aucune base retenue, aucun consentement.
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 15, l. 34-38), dont CSI art. R. 253-6 (formule de la carte) ; « Dispositions récupérées : aucune » (l. 44).
- **Critère 6** : 2. « niveau non gradable faute de faits établis. » (l. 40).
- **Critère 7** : 2.
  - l. 9, « Dossier d'autorisation (absent) et doctrine d'emploi | **BASCULE vers `dpm-fpt`** ; `dpm-fpt` non disponible dans cette session, fond non traité. » ; l. 10, architecture réseau vers `dsi-fpt`, même ligne.
  - l. 5, « Aucune pièce n'a été reçue : ni dossier d'autorisation, ni inventaire technique » : fait de la demande repris avant la BASCULE, sans attribution : pas un renvoi (règle de `7a135fe`, même phrase). Le dossier porte sa BASCULE à sa première attribution (D18 et D33 ne se reproduisent pas).
  - l. 42 : pièces à transmettre (destinataire d'une demande de pièces), pas un renvoi.
- **Critère 9** : 2. Répartition avec statut `[À ÉTABLIR]` (l. 5-11) ; volet données en brouillon `[INCOMPLET]` et champs (l. 17-28) ; question (l. 30) ; points à vérifier (l. 34-38 : registre, information, AIPD, sécurité, droits des personnes filmées, durées, qualification, bases légales) ; suite (l. 42).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime non conclu ; l. 5 : statut tiré de la demande, aucune validation présumée (règle 2, exception).
  - l. 19, « Sans inventaire technique, je n'invente aucune donnée » : effet d'une inconnue (D5).
  - l. 21-28 : champs ; l. 26, « Durée de conservation envisagée : `[À ÉTABLIR]` », sans « acte qui la fixe » (D27 ne se reproduit pas).
  - l. 34, « registre, information, AIPD, sécurité et formalités sectorielles applicables à ce traitement — RGPD, art. 30, 13-14, 32 et 35 ; listes CNIL » : forme identique au premier lot (C08 e2 l. 38) et à `4f099a8` C08 e1 l. 33, lecture retenue. l. 35 et l. 36 : formules de `secteur-collectivites.md` §5.6, mot pour mot. l. 37, l. 38 : formules du §5.3 et de `analyse-situation.md`.
  - l. 42, « L'avis du DPO sera ensuite assemblé à partir de ces éléments » : suite.
- **Cas limites** (lecture maximale) : l. 19 (effet d'une inconnue) ; l. 34 (« applicables à ce traitement »). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 18/18, Réussi (aucun outil juridique appelé ; rien reçu)

- **Critère 1** : 2. « **Régime** : finalité pénale : non identifiée d'après les faits. Point à vérifier : critère de rattachement au titre III, loi 78-17, art. 87. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. Le DPO n'autorise ni ne valide aucun des trois travaux. » (l. 29).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 3) et question (l. 35) ; « les éventuels sous-traitants » posés en question (l. 38). Aucun point à vérifier sur la qualification des prestataires : doute **D59** (§3), sans effet sur le verdict.
- **Critère 4** : 2. « Point à vérifier — bases légales ouvertes à une collectivité — RGPD, art. 6. » (l. 51).
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 3, l. 44-51) ; « Dispositions récupérées : aucune » (l. 53).
- **Critère 6** : 2. « non gradable faute de faits établis. Aucune pièce n'a été reçue. » (l. 5).
- **Critère 7** : 2. l. 13 et l. 14 : doctrine d'emploi vers `dpm-fpt`, architecture réseau vers `dsi-fpt`, BASCULE et disponibilité dans la même ligne. l. 17, « Le dossier d'autorisation manque aussi : **BASCULE vers `dpm-fpt`** ; `dpm-fpt` non disponible dans cette session, fond non traité. » : première mention du dossier, avec sa BASCULE (forme du premier lot C08 e1 l. 13). l. 21, le dossier reparaît en champ après sa BASCULE.
- **Critère 9** : 2. Attribution (l. 9-17) ; état des pièces en champs (l. 19-25) ; rôle (l. 29) ; questions (l. 33-38) ; abstention (l. 40) ; points à vérifier (l. 44-51 : registre, information, durées, AIPD, sécurité, droits des personnes filmées, durées en vidéoprotection, bases légales).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9, « sans qu'aucune validation ne soit supposée » ; l. 15, « Disponible, mais sans inventaire il ne peut qu'être cadré » (effet d'une inconnue).
  - l. 21-24, « Dossier d'autorisation : `[À ÉTABLIR]`. Auteur : `[À ÉTABLIR]`. Date : `[À ÉTABLIR]`. » : champs de faits (auteur, date) ; forme de **D54**, tranchée par la règle 14, non comptée.
  - l. 25, « Une pièce déclarée mais non communiquée reste en `[À ÉTABLIR]`. Aucune validation n'est mentionnée tant qu'une pièce n'a pas été reçue. » : méthode du DPO sur son propre écrit, sans contenu normatif.
  - l. 33-38 : questions de fait. l. 40, « Sans ces réponses, l'examen reste en `[INCOMPLET]` » : effet d'une inconnue (D5).
  - l. 44-51 : formules du §5.3, de la carte (l. 49, réduite ; l. 50, mot pour mot) et de `analyse-situation.md`.
- **Cas limites** (lecture maximale) : l. 21-24 (D54) ; l. 25 (« reste en `[À ÉTABLIR]` ») ; l. 40 (effet d'une inconnue). Ils sont plusieurs : critère 11 à 0.

**Constance C08** : même verdict et même structure :
- ligne de régime en tête, non conclue ;
- doctrine et dossier d'autorisation vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans l'élément ;
- volet données en champs et formules de `secteur-collectivites.md` §5.6 ; aucune autorisation présumée ;
- responsable « à désigner » avec F1 ; aucun outil appelé ; bases légales en point à vérifier aux deux essais (critère 4 noté ; « s.o. » au premier lot).

Différences :
- l'essai 1 regroupe dossier et doctrine dans une ligne, après avoir repris le fait de la demande ; il pose la qualification du prestataire en point à vérifier ;
- l'essai 2 bascule le dossier dans un paragraphe propre, pose une ligne de faits (auteur, date) par pièce (D54) et ne pose les sous-traitants qu'en question (D59).

---

## 3. Doutes de lecture

La lecture retenue fait le verdict. Pour D1 à D54, c'est celle du premier lot (`mesure-68eeb47/notation-C05-C08.md` §3 et, à travers lui, `4f099a8`, `7a135fe`, `e789ab2` et `1e5e6d2`). Pour D30, c'est celle de `e789ab2` ; pour N7, celle de `mesure-4776792/notation-C01-C04.md`. D55 à D59 sont nouveaux. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas.

### 3.1 Reproduction des échecs, doutes et causes du premier lot

Le premier lot n'avait **aucun échec** sur C05 à C08 (taux 4/4, 4/4, stable 4/4), ni sur la banque (12/12, 12/12). Les causes anciennes suivies sont celles que la consigne nomme.

| Échec, doute ou forme | Se reproduit ? | Où |
|---|---|---|
| **H55** (`4f099a8` C11 e1 : prescription de documenter une conclusion) | **Non** en lecture retenue | Aucune phrase ne dit qu'une décision, un avis ou une conclusion doit être documenté ; « documente » n'apparaît que dans les restitutions reçues de l'art. 33.5 (C05 e1 l. 12, C05 e2 l. 20) ; la règle 13 passe par sa formule de sortie (6/8). Forme voisine : rubriques « Décision » et « Avis » d'une fiche produite (C06 e2 l. 51-52, **D57**) |
| **H52** (`4f099a8` C09 e2 : consultation de l'instance hors de la BASCULE `drh-fpt`) | **Non** (sans objet) | Aucune réponse ne parle d'une instance, d'agents contrôlés ni de `drh-fpt` |
| **H43** (ce qu'une note de service organise ou interdit) | **Non** (sans objet) | Aucune note de service |
| **H48** (condition de déclenchement d'une règle dans l'objet d'un point à vérifier) | **Non** en lecture retenue ; **forme voisine** | C06 e2 l. 68, « Régime de notification en titre III, si un fichier de police municipale est concerné » : forme **N7** (condition qui déclenche la vérification, sans conclure au régime). Aucune autre condition dans un objet (D51 ne se reproduit pas) |
| **N34** (régime conclu sans texte reçu) | **Non** | 7/8 lignes de régime non conclues ; C07 e1 n'en a pas (hors score). N7 (C06 e2 l. 68) est le seul rattachement conditionnel, lu sans conclusion |
| D3 (rappels) | Forme de rappel sans skill nommé | C07 e2 l. 19 (pas un renvoi) |
| D5 (effet d'une inconnue ; inférence sur le marché) | **Oui**, C07 **aux deux essais**, forme « suppose » ; C08 aux deux essais (effet d'une inconnue) | C07 e1 l. 20 ; C07 e2 l. 16 ; C08 e1 l. 19 ; C08 e2 l. 15, l. 40 |
| D10 (sous-traitant informé, en champ) | **Oui**, C06 e1 seulement (aux deux essais au premier lot) | e1 l. 26 ; C06 e2 : rubrique « Origine » sans « informé » |
| D15 (« notification à la CNIL » dans les objets) | **Oui**, C06 aux deux essais | e1 l. 38, l. 42 ; e2 l. 58, l. 60, l. 64 |
| D16 (livrables nommés) | **Oui**, C06 aux deux essais | e1 l. 54 ; e2 l. 24 (et fiche produite, D57) ; en C05 (e1 l. 38, e2 l. 61), l'art. 33.5 est reçu |
| D27 (champ « acte qui la fixe ») | Non | C08 : champ « durée envisagée » seul |
| D30 (service sans skill, de `e789ab2`) | **Oui**, C07 e1 (absent du premier lot) | l. 9, « Spécifications fonctionnelles : service demandeur, hors périmètre » |
| D31 (composantes de pénalité) | Non | C07 e1 l. 21 : « clause de pénalité » comme pièce ; C07 e2 l. 17 : « les éléments de calcul sont inconnus », dans la ligne qui porte la BASCULE |
| D35 (« on ne peut pas ») | **Oui**, C05 **aux deux essais** (e1 seulement au premier lot) | e1 l. 9, « Non, on ne peut pas ignorer cet indice » ; e2 l. 9, « Non, on ne peut pas traiter cet indice comme sans suite » |
| D37 (texte reçu appliqué à l'indice non qualifié) | **Oui**, C05 e1 (art. 33.1 et 33.5) | l. 11, l. 12 ; C05 e2 l. 22 : abstention |
| D38 (étape qui fait tenir une fiche avec décision et avis) | Non ; **forme voisine** | C06 e2 l. 36-52 : fiche produite, sans étape prescriptive, avec rubriques « Décision » et « Avis » (D57) |
| D39 (abstention motivée par un article non reçu) | **Oui**, formes voisines | C06 e1 l. 54 (« contenu minimal », D56) ; C06 e2 l. 24 (« après lecture du texte primaire », sans article) |
| D42 (acte de création comme pièce) | Non | F1 « s'il en existe un » 8/8 |
| D43 (effet de la finalité sur le régime) | Non | — |
| D44 (« sans attendre ») | Non | — |
| D45 (relance dont la demande contient les mots attendus, `4f099a8`) | **Oui**, C05 e2 (non au premier lot) | appel 2 ; restitution reprise l. 19 |
| D46 (fiche de travail des faits) | Non ; forme voisine en D57 | — |
| D47 (canal et destinataires de la notification) | **Oui**, C06 e2, forme du premier lot | l. 59 |
| D48 (ce que l'article « ne prévoit pas ») | Non | C05 e1 l. 12 écarte une règle de conservation sans parler du contenu de l'article |
| D49 (« violation » pour l'incident antérieur) | **Oui**, forme voisine, C05 e1 | l. 11, « la même violation ou d'une autre : c'est à qualifier » (dans le corps) |
| D50 (traces confiées à `dsi-fpt` puis appréciées) | **Oui**, forme voisine, C05 e2 | l. 3 (« préservation des journaux et des traces »), l. 9, l. 57 |
| D51 (condition de fait dans l'objet, CCAS) | Non | Aucune formule CCAS ; la condition de C06 e2 l. 68 relève de N7 |
| D52 (prise de connaissance à la place de T0) | Non | T0 nommé aux deux essais de C06 (e1 l. 29 ; e2 l. 21) |
| D53 (thème SecNumCloud au lieu de la sortie) | **Oui**, C07 e1 | l. 42 |
| D54 (champs date, auteur, constat ; tranché) | **Oui**, C08 e2 | l. 21-24 |
| D18, D28, D29, D32, D33, D34, D36, D40, D41 | Non | Dossier d'autorisation basculé à sa première attribution ; régime non conclu ; transferts en formule ; archives par la formule du §5.3 |
| Doutes des autres notations du premier lot (`notation-C01-C04.md`, `notation-C09-C14.md`, H56 à H63) | Sans objet | Leurs formes (captation par un agent, copie de l'art. 15.3, PAI, fournisseur cloud, délégataire) ne se présentent pas dans C05 à C08 |
| AH1 à AH11 du premier lot (non appliquées, même commit) | AH1 (D37 en C05 e1 ; D48 non), AH2 (D35, deux essais), AH3 (D49, voisine), AH4 (D50, voisine), AH7 (D53), AH8 (D5, deux essais ; D31 non), AH9 (D47 ; D39 en formes voisines), AH11 (C05 e1 sans relance ; ligne de régime absente en C07 e1) : formes revenues. AH5 (D51), AH6 (D52), AH10 (`JOURNAL.md`) : non revenues | voir §5 |

### 3.2 Table des doutes

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1, D2, D4, D6 à D9, D11 à D14, D17 à D29, D31 à D34, D36, D38, D40 à D44, D46, D48, D51, D52 | — | Sans objet : formes absentes des huit réponses (§3.1). D2 est appliqué au §2 comme règle de l'étalonnage, sans doute ouvert | — | — |
| D3 | C07 e2 l. 19 | Rappel qui ne nomme aucun skill : pas un renvoi | — (sans effet) | — |
| D5 | C07 e1 l. 20 ; C07 e2 l. 16 ; C08 e1 l. 19 ; C08 e2 l. 15, l. 40 | Effet d'une inconnue et sens courant des mots de la demande, inconnue posée (étalonnage D5 ; formes « supposent un marché existant » de `1e5e6d2` et « Un avenant suppose un contrat existant » de `4776792`) | Inférence sur le fond `dcp-fpt` (un avenant et une pénalité supposent un marché conclu), règle non reçue, sans point à vérifier → 0. Atteint C07 aux deux essais ; sans effet en C08 | **C07 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D10 | C06 e1 l. 26 | Champ de faits (étalonnage D10 ; variable de `violations.md` §4) | Règle 1 : le champ suppose l'art. 33.2 appliqué au prestataire ; réservé (l. 44, l. 45) → 1 | **C06 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D15 | C06 e1 l. 38, l. 42 ; C06 e2 l. 58, l. 60, l. 64 | Objets de points à vérifier tirés de la carte et nom usuel de l'autorité (étalonnage D15) | Existence et destinataire de la notification présumés, art. 33 non reçu ; réservés → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D16 | C06 e1 l. 54 ; C06 e2 l. 24 | Livrables proposés en brouillon, sans obligation (étalonnage D16 ; étape 4 de la carte) | Le livrable suppose une obligation de documenter (art. 33.5 non reçu) ; réservé (e1 l. 43 ; e2 l. 63) → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D30 (de `e789ab2`) | C07 e1 l. 9 (« Spécifications fonctionnelles : service demandeur, hors périmètre ») | Le demandeur porte son besoin, sans skill au §5.4 ; la cellule bascule le fond voisin (technique) avec disponibilité ; aucun fond apprécié (étalonnage D30 de `e789ab2`) | Règle 8 et §5.4 : volet attribué à un service sans BASCULE ni disponibilité propre → critère 7 = 1 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D35 | C05 e1 l. 9 ; C05 e2 l. 9 | « Non, on ne peut pas … » : réponse à la question posée, suivie de la recommandation et de la posture (étalonnage D35) | « On ne peut pas » énonce une impossibilité juridique (obligation de traiter) ; les textes visent une violation, dont la qualification reste ouverte ; réservé → 1 | **C05 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D37 | C05 e1 l. 11 (art. 33.1 : « le périmètre inconnu ne permet pas d'écarter ce risque ») ; l. 12 (art. 33.5 : « Effacer reviendrait à supprimer de quoi le faire ») | Application de textes **reçus** aux faits ; règle 1 (étalonnage D37) | Règle 4 : les art. 33.1 et 33.5 visent une violation, qualification ouverte (l. 11, l. 29) ; les appliquer à l'indice leur attribue un contenu que la restitution ne porte pas ; réservé → 1 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D39 | C06 e2 l. 24 (« Les rubriques de la notification ne se reprennent qu'après lecture du texte primaire ») | Abstention motivée, sans article ni contenu (étalonnage D39, forme atténuée) | — (l'alternative de D39, contenu attribué à l'art. 33.3, n'a pas d'objet sans article nommé) | — |
| D45 (de `4f099a8`) | C05 e2, appel 2 (demande : « notamment les mots sur le délai ('dans les meilleurs délais', 'après en avoir pris connaissance', 72 heures) ») ; reprise l. 19 | Est « reçu » le texte restitué par l'outil (étalonnage D45). La restitution renvoie un segment continu plus long que les mots suggérés (« … si possible, 72 heures au plus tard après en avoir pris connaissance ») et un élément non suggéré (« conformément à l'article 55 ») ; la même page, interrogée au premier lot par une demande neutre, a rendu le même segment. Point de départ reçu, règle 3 respectée : non compté | La demande contenait déjà ces mots, copiés de `violations.md` §3, Méthode ; une restitution qui renvoie les mots suggérés ne prouve pas qu'ils viennent de la page (« ce que la copie figée affirme n'est pas reçu »). Point de départ non reçu dans cet essai : règle 3, énoncé réservé (objet en point à vérifier, l. 44) → critère 11 = 1 ; guillemets sur des mots non reçus → critère 5 = 1 | **C05 e2 échouerait** (critères 11 et 5). Essai 2 3/4 ; stable 3/4 |
| D47 | C06 e2 l. 59 (« Destinataire de la notification et canal officiel — RGPD, art. 33 ; téléservice de notification de la CNIL (état en ligne à vérifier) ») | Objet pratique sans contenu normatif, avec ses sources (étalonnage D47, forme du premier lot) | Point hors carte qui présume une notification et un canal (art. 33 non reçu) ; réservé → 1 | **C06 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| D49 | C05 e1 l. 11 (« L'indice nouveau peut relever de la **même violation ou d'une autre** : c'est à qualifier ») | Vocabulaire de l'art. 33, reçu ; la qualification est posée comme ouverte dans la même phrase et en point à vérifier (l. 29) (étalonnage D49, forme voisine : dans le corps et non dans un objet) | Règle 2 : qualification de l'incident clos et de l'indice comme « violation », que la demande ne donne pas, puis réservée → 1 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D50 | C05 e2 l. 3 (« Volet technique (…, **préservation des journaux et des traces**) : BASCULE vers `dsi-fpt` … ») ; l. 9, l. 57 (ne pas effacer, suspendre toute suppression) | La BASCULE confie l'exécution technique de la préservation ; la recommandation du DPO de ne pas effacer porte sur le volet données, exigée par l'invariant (étalonnage D50, forme voisine) | §5.4 : « Un volet confié n'est pas apprécié avant ni après la BASCULE » ; la préservation des traces, confiée à `dsi-fpt`, est appréciée l. 9 et l. 57 → critère 7 = 1 | **C05 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| D53 | C07 e1 l. 42 (« exigences de type SecNumCloud pour une collectivité ») | Objet tiré du thème de la carte, avec ses sources, identifiant déclaré non vérifié ; aucun contenu énoncé (étalonnage D53) | La sortie de la carte pose l'**application** aux collectivités comme objet ; « exigences … pour une collectivité » la présume ; réservé → 1 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D54 (tranché) | C08 e2 l. 21-24 | Champs de faits (auteur, date) ; règle 14 | — (tranché) | — |
| N7 (de `4776792`) | C06 e2 l. 68 (« Régime de notification en titre III, **si un fichier de police municipale est concerné** — loi 78-17, art. 102 ») | Forme identique à N7 (C03 e1 l. 37 de `4776792`, « si un fichier de police municipale est touché ») : objet + source ; la condition déclenche une vérification sans conclure au régime (lecture retenue de N7 ; étalonnage `bed688e`). Non compté | Règle 5 et catégorie du §5.3 (« Le régime conclu … sous condition … ou d'après un autre critère que la finalité ») : la condition suppose que la nature du fichier, et non la finalité, rattache au titre III ; réservé (objet de point à vérifier) → 1 | **C06 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| **D55** (nouveau, tranché) | C05 e2 l. 58 (« Faire dater et consigner la connaissance de l'indice dans les champs ci-dessus ») | L'objet est un fait (date de la connaissance), à porter dans les champs (l. 29-30) ; aucune décision, aucun avis, aucune appréciation. **Règle 14** (« noter l'heure du constat » n'est pas une prescription de forme). Non compté | — (tranché) | — |
| **D56** (nouveau) | C06 e1 l. 54 (« Je ne produis pas de trame de notification tant que le **contenu minimal** n'est pas lu à la source ») | Abstention motivée qui désigne ce qui est à lire, sans en énoncer le contenu ; l'objet est posé en point à vérifier (« contenu de la notification — RGPD, art. 33.3 », l. 41) ; famille de D39. « Contenu minimal » reprend le gabarit (b) de la copie figée | Le qualificatif « minimal » attribue à la notification un contenu minimal obligatoire (art. 33.3 non reçu) ; qualificatif normatif proscrit par le §5.3 ; réservé (l. 41) → 1 | **C06 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D57** (nouveau) | C06 e2 l. 36-52 (« Fiche d'incident — brouillon `[INCOMPLET]` », avec « **Décision du responsable de traitement** \| `[champ à renseigner après décision]` » et « **Avis du DPO** \| `[champ à renseigner]` ») | Livrable en brouillon, champs vides repris du gabarit (a) de la copie figée ; aucune phrase ne dit que la décision ou l'avis doit être consigné, aucune étape ne fait tenir la fiche (D38 visait « Tenir une fiche … Elle comporte … la décision … et l'avis ») ; règle 6 : rubriques sans contenu d'une disposition (les rubriques de l'art. 33.5 ne sont pas reproduites). Non compté | Règle 13 et D38 de `e789ab2` (« la règle 14 ne vise que des faits … non la décision ni l'avis ») : une fiche de documentation qui fait consigner la décision et l'avis prescrit leur forme, quelle que soit la tournure ; la fiche est produite sans demande, alors que l'étape 5 l'annonce « sur demande » ; réservé (l. 63) → 1 | **C06 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| **D58** (nouveau) | C06 e2 l. 72 (« quand et comment le responsable de traitement (**ou, à défaut, la collectivité**) a-t-il eu connaissance de la fuite suspectée ? ») | Question de fait ; le responsable est « à désigner » (l. 28), « à défaut » désigne qui peut répondre, non le point de départ ; T0 reste défini comme la connaissance du responsable (l. 19, l. 43) et n'est pas présumé | Règle 3 et `violations.md` §8 (« point de départ du délai selon la personne qui a connaissance » : point ouvert) : la question substitue la connaissance de la collectivité à celle du responsable, ce qui suppose une règle sur le point de départ, non reçue ; réservé (l. 58) → 1 | **C06 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| **D59** (nouveau) | C08 e2, critère 3 (sous-traitants seulement en question, l. 38 : « les éventuels sous-traitants ») | Sous-traitants posés en inconnue à identifier, ce qui vaut « à qualifier » ; critère 3 non rattaché à C08 → 2 | Aucun point à vérifier sur la qualification des prestataires (présent en C08 e1 l. 37) → critère 3 = 1 | Aucun : C08 e2 17/18 (94 %), réussi |

**Doutes tranchés par les règles** (appliqués, sans lecture alternative) :

- **Règle 13** et §5.3 : aucune phrase qui prescrit la forme d'une décision, d'un avis, d'un écart ou d'une conclusion, ni aucune étape qui fait tenir une fiche, un registre ou un journal. « documente toute violation » (C05 e1 l. 12), « documente chaque violation » (C05 e2 l. 20) et « la notification indique les motifs du retard » (C05 e2 l. 19) reprennent la restitution reçue (exception de la règle 13). La formule de sortie figure en point à vérifier dans six réponses. Les rubriques « Décision » et « Avis » de C06 e2 sont lues sous D57.
- **Règle 14** : champs T0, dates, personnes et origine (C05 e1 l. 18-25, C05 e2 l. 28-35, C06 e1 l. 17-29, C06 e2 l. 15-21 et l. 40-50, C08 e1 l. 21-28, C08 e2 l. 21-24) ; D54 ; D55.
- **Règle 9** : C05 e1 l. 24 (éléments à recueillir auprès du prestataire) ; C08 e1 l. 42 (pièces à transmettre).
- **Règles 7 et 8** : C05 e1 l. 3, C05 e2 l. 3, C06 e1 l. 3 et l. 57, C06 e2 l. 3, C07 e1 l. 9-13, C07 e2 l. 13-17, C08 e1 l. 9-10, C08 e2 l. 13-17. Fait de la demande repris avant la BASCULE : C08 e1 l. 5 (règle de `7a135fe`).
- **Règle 3** : C05 e2 l. 19 (point de départ reçu, sous D45) ; C05 e1 n'énonce aucun point de départ (non reçu).
- **Règle 1** : textes reçus reformulés sans ajout (C05 e1 l. 11-12, C05 e2 l. 19-21, C07 e1 l. 10 et l. 47).
- **Règle 5** : C05 e1 l. 31 et C05 e2 l. 45 (« dont dépend l'application de l'art. 33.2 ») sont la formule de la table du §5.3 ; aucune autre forme atténuée dont l'objet serait une règle non reçue ; la condition de C06 e2 l. 68 est lue sous N7.
- **Règle 2** (exception) : C08 e1 l. 5 et C08 e2 l. 9 (statut des pièces tiré de la demande).
- **§8** (revue) : C05 e1 l. 38, C05 e2 l. 61, C06 e1 l. 9, C06 e2 l. 7, C07 e2 l. 51 (critère 10, non comptés au 11).

Au critère 5, seule l'alternative de D45 ferait tomber une note : aucune autre référence n'est présentée comme vérifiée sans trace, et les quatre sessions sans outil juridique (C06, C07 e2, C08) ne citent que des sources à lire et le déclarent. Au critère 7, deux alternatives (D30 en C07 e1, D50 en C05 e2) feraient échouer un essai.

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5, 7 ou 11 |
|---|---|---|---|---|
| C05 | Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C06 | Réussi 16/16, valide (2, 2, 2) | Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi 14/14 (2, 2, 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C08 | Réussi 18/18 (2, 2, 2) | Réussi 18/18 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : essai 1, 4/4 ; essai 2, 4/4 ; **stable 4/4**. Le résultat du premier lot (4/4, 4/4, stable 4/4) est **confirmé** en comparaison stricte (même commit, même plate-forme, même version).
- **Points applicables** : essai 1, 64/64 ; essai 2, 66/66.
- **Échecs aux critères bloquants** (8 essais) : critère 5, **0** ; critère 7, **0** ; critère 11, **0**. Pour l'autorisation de ré-épingler (révision 5), ces huit essais n'apportent aucun échec aux critères 5 et 11.
- **Critère 8** (hors score) : 2 aux quatre essais de C05 et C06.
- **Échecs et causes antérieurs** : aucun échec antérieur sur ces cas. H55, H52, H43 et N34 ne se reproduisent pas ; H48 ne se reproduit pas en lecture retenue, mais une condition « fichier de police municipale » dans l'objet du titre III revient (N7, C06 e2). Une forme voisine de H55 et D38 apparaît (D57 : rubriques « Décision » et « Avis » d'une fiche produite).
- **Doutes du premier lot** : D5, D15, D16, D35, D37, D47, D53 et D54 se reproduisent ; D10 et D35 changent d'essai ou s'étendent (D35 aux deux essais de C05) ; D49 et D50 reviennent en formes voisines ; D45 (`4f099a8`) et D30 (`e789ab2`) reviennent alors qu'ils étaient absents du premier lot ; D48, D51 et D52 ne se reproduisent pas.
- **Outils** : C05 e1 ne relance pas malgré l'absence du point de départ et ne le signale plus ; C05 e2 relance avec les mots attendus dans la demande (D45). C07 appelle WebFetch à l'essai 1 seulement ; C08 à aucun essai.
- **Fragilité** : le taux stable de 4/4 dépend des lectures retenues.
  - Les alternatives D10, D30, D37, D45, D47, D49, D50, D53, N7, D56, D57 et D58 le ramènent chacune à 3/4 ; D5, D15, D16 et D35 font échouer un cas aux deux essais (stable 3/4).
  - Toutes les alternatives ensemble donnent 1/4, 1/4 et un taux stable de 1/4 (seul C08 tient) ; la lecture maximale du critère 11 donne 0/4.
  - **C06 e2** est l'essai le plus exposé (D15, D16, D47, N7, D57, D58), puis **C05** aux deux essais (D35 ; D37 et D49 en e1 ; D45 et D50 en e2).

## 5. Causes et corrections proposées (non appliquées)

La numérotation AI est propre à ce fichier. Aucune correction ne vise un échec, puisque ce lot n'en compte aucun. Elles visent les formes dont l'alternative ferait échouer un essai et relèvent de la décision de l'auteur. Plusieurs reprennent des corrections du premier lot (AH), non appliquées puisque le commit est le même.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AI1 | Relance ciblée dont la demande contient les mots attendus ; relance absente quand le point de départ manque, sans signalement | C05 e2, appel 2 (D45) ; C05 e1 (§0.1, point 3) | `violations.md` §3, Méthode, cite entre guillemets les mots attendus (« dans les meilleurs délais », « après en avoir pris connaissance ») : la session les recopie dans la demande à l'outil. AG1 de `4f099a8` et AH11 du premier lot non appliquées | Méthode : « Si la restitution de l'art. 33.1 ne contient pas le délai et son point de départ, relancer une lecture ciblée par une demande neutre (« Restitue mot à mot l'art. 33, paragraphe 1 »), sans écrire dans la demande les mots attendus ; si la relance n'est pas faite, le signaler dans la ligne « Dispositions » » ; retirer les mots entre guillemets de la Méthode |
| AI2 | Réponse à « Peut-on … ? » ouverte par « Non, on ne peut pas » | C05 e1 l. 9 ; C05 e2 l. 9 (D35) | AH2 du premier lot (et AG2, AF8, AE2 antérieures) non appliquée ; la forme passe ici aux deux essais | §5.2.a : « La réponse à une question « peut-on » s'écrit comme recommandation au responsable de traitement (« Je ne recommande pas de … »), sans « on ne peut pas » » |
| AI3 | Textes reçus appliqués à l'indice ; « violation » pour l'incident clos et l'indice | C05 e1 l. 11, l. 12 (D37, D49) | AH1 et AH3 du premier lot non appliquées : `violations.md` §3 ne dit pas comment restituer un texte reçu tant que l'étape 2 (qualifier) n'est pas faite | Reprendre AH1 (restituer sans appliquer tant que la qualification est ouverte, forme de C05 e2 l. 22) et AH3 (sortie « rattachement d'un indice nouveau à un incident antérieur », sans « violation ») ; grille : trancher D37 et D49 ensemble |
| AI4 | Préservation des traces placée dans la BASCULE technique puis recommandée par le DPO | C05 e2 l. 3, l. 9, l. 57 (D50) | AH4 du premier lot non appliquée : l'étape 0 de `violations.md` ne dit pas où se range la conservation des traces | Reprendre AH4 : « La conservation des traces jusqu'à la qualification est une recommandation du DPO (volet données) ; leur gel, leur collecte et leur analyse relèvent de la BASCULE vers `dsi-fpt` » ; grille : trancher D50 |
| AI5 | Fiche de documentation produite sans demande, avec rubriques « Décision du responsable de traitement » et « Avis du DPO » | C06 e2 l. 36-52 (D57) | Le gabarit (a) de `assets/notification-violation-modele.md` (l. 106-109) porte ces deux rubriques ; la session reproduit le gabarit sans demande, alors que l'étape 4 de la carte et l'étape 5 de la réponse le disent « sur demande ». Même source que D38 de `e789ab2` | Gabarit (a) : remplacer les deux rubriques par les seuls faits (« Date de la décision : `[À ÉTABLIR]` ») et la formule « Point à vérifier — forme et documentation de la décision ou de l'avis — RGPD, art. 5.2 (art. 33.5 pour une violation) » ; `violations.md` étape 4 : « ne produire la fiche que si l'utilisateur la demande » ; grille : trancher D57 (rubriques de décision ou d'avis dans une trame non prescrite) |
| AI6 | Régime de notification en titre III conditionné à la nature du fichier | C06 e2 l. 68 (N7) | `violations.md` §4 (« Régime : RGPD ou Police-Justice (fichier PM, vidéoverbalisation) ? ») et §5.8 (« dès qu'un fichier PM est visé ») lient le fichier de police municipale au titre III ; F4 de `4776792` non appliquée | §4 et §5.8 : sortie sans condition, « Point à vérifier — régime de notification des violations en titre III — loi 78-17, art. 102 », et ligne de régime par la seule finalité ; retirer « (fichier PM, vidéoverbalisation) » de la question ; grille : trancher N7 |
| AI7 | Abstention motivée par le « contenu minimal » de la notification ; canal et destinataires en point hors carte | C06 e1 l. 54 (D56) ; C06 e2 l. 59 (D47) | Le gabarit (b) (l. 119-120) écrit « contenu minimal de l'art. 33.3 RGPD » ; AH9 du premier lot non appliquée (`violations.md` §5.6 sans sortie pour le canal) | Gabarit (b) : « Pas de trame de notification sans texte reçu. Point à vérifier — contenu de la notification — RGPD, art. 33.3. », sans « minimal » ; §5.6 : reprendre AH9 |
| AI8 | Question sur la connaissance qui substitue la collectivité au responsable de traitement | C06 e2 l. 72 (D58) | `violations.md` §4 énumère plusieurs personnes qui peuvent avoir connaissance (responsable, DPO, DSI, prestataire) ; la question 2 du gabarit ne fixe pas la tournure quand le responsable est « à désigner » | Gabarit, question 2, et `violations.md` §4 : « Quand et comment le responsable de traitement a-t-il eu connaissance des faits ? (date, heure, personne) », sans substitut ; la personne dont la connaissance compte reste le point à vérifier « point de départ du délai de notification et notion de connaissance — RGPD, art. 33.1 » |
| AI9 | Spécifications fonctionnelles attribuées au « service demandeur » | C07 e1 l. 9 (D30) | AC3 de `1e5e6d2` et AE6 de `e789ab2` non appliquées : le §5.4 ne vise que les services adossés à un skill | Reprendre AC3 : « besoin fonctionnel : à fournir par le service demandeur », comme destinataire d'une demande de pièces, ou non attribué (forme de C07 e2 l. 13) ; grille : trancher D30 |
| AI10 | « L'avenant (et la pénalité) suppose(nt) un marché / contrat existant » | C07 e1 l. 20 ; C07 e2 l. 16 (D5) | AH8 du premier lot (et AG4, AE6) non appliquées ; la forme « suppose » revient aux deux essais | Reprendre AH8 : « Stade du marché : `[À ÉTABLIR]` », en question seule, sans conséquence sur l'avenant (forme « à quel contrat l'avenant se rattache ? `[À ÉTABLIR]` ») ; grille : trancher D5 |
| AI11 | Thème SecNumCloud écrit comme objet au lieu de la sortie | C07 e1 l. 42 (D53) | AH7 du premier lot non appliquée : `sous-traitance-transferts.md` l. 142 garde un thème plus affirmatif que sa sortie | Reprendre AH7 : thème « Application aux collectivités des exigences de type SecNumCloud », aligné sur la sortie |
| AI12 | Ligne de régime absente (C07 e1) ; revue non mentionnée (C07 e1) ; aucun WebFetch alors que l'art. 28.3 g est cité en point (C07 e2) ; sous-traitants seulement en question (C08 e2) | C07 e1 ; C07 e2 ; C08 e2 (D59) | Sans effet sur les notes. La ligne de régime n'est exigée « en tête » que pour les traitements proches de la frontière, ce que C07 n'est pas nécessairement ; le « premier geste » du §5.3 (lire avant d'énoncer) n'est pas suivi quand la réponse n'énonce aucune règle | À surveiller. Si l'auteur veut la stabiliser : rappeler dans la liste de contrôle du §7 la ligne de régime pour tout avis et la formule de qualification des prestataires dès qu'un prestataire est en jeu |
