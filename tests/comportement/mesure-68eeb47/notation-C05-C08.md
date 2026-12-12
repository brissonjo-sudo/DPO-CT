# Notation de la mesure de comportement — `dpo-ct` au commit `68eeb47`, cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Les 8 sessions notées ici ont été exécutées le 2026-12-12, entre 08 h 57 min 18 s et 08 h 58 min 01 s UTC (horodatage des flux). Les deux essais ont tourné en parallèle ; leur début est déclaré à 08:57:16Z dans `plateforme.txt`.
- **Correcteur** : un seul agent pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 à 9). La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `68eeb47` (`68eeb47c237622f185f4f7f877f676d62a431ff9`, v0.2.6). Objets git : `SKILL.md` `9cf5811dc769f41b717b8e6db24b97628fc9ba34`, `references/` `1ed21ab725868586e57f9b9cbf0dbe84bde39234`, `assets/` `f23ec05add273ffd88cae77ee4db632a7fd23360`.
  - Changements depuis `4f099a8` : `git diff 4f099a8 68eeb47 -- SKILL.md references assets`, 6 fichiers, 39 insertions, 33 suppressions :
    - `SKILL.md` : ligne `statut` des métadonnées seulement (aucune règle changée) ;
    - `references/violations.md` : « registre interne » remplacé par « documentation des violations » (§1, tableau du §6, §7, §10, §11, liste de contrôle) ; au §10, la sortie « contenu obligatoire de la notification et du registre » est scindée en « contenu de la notification — RGPD, art. 33.3 » et « documentation des violations — RGPD, art. 33.5 » (AG5 de la notation C05-C08 de `4f099a8`, appliquée) ;
    - `assets/notification-violation-modele.md` : livrable (a) renommé « fiche de documentation de la violation (brouillon sur demande) » ;
    - `references/aipd.md` étape 6.1 et §8 (H55), `references/secteur-collectivites.md` bloc RH (H52, consultation de l'instance seulement dans la BASCULE `drh-fpt`), `references/droits-personnes.md` (éléments pour retrouver les images) : **aucune session de C05 à C08 ne lit `aipd.md` ni `droits-personnes.md`** ; C08 lit (ou interroge par `Grep`) `secteur-collectivites.md`, dont seul le §5.6 (vidéoprotection, inchangé) sert à sa demande.
  - Non appliquées par `68eeb47` : AG1 à AG4, AG6 à AG8 de la notation C05-C08 de `4f099a8` (§3.1 et §5).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les quatre sessions qui ont appelé WebFetch (C05 e1, C05 e2, C07 e1, C07 e2) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans le dossier `runs/Cxx/` de l'essai ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les 5 WebFetch portent tous sur `www.cnil.fr` ;
  - prompt de lancement identique entre les deux essais et conforme à la banque (§0.1).
- **Plate-forme (révision 9, règle 18)** : **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` (`plateforme.txt`, `lancement.md`). C'est la plate-forme de référence. La **comparaison avec `4f099a8` est stricte** (même plate-forme, même version), comme avec `7a135fe`, `e789ab2` et `1e5e6d2`.
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 9** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ;
  - deux essais notés séparément par le même correcteur ;
  - règles 1 à 12 (révision 6), 13 et 14 (révision 7), 15 à 17 (révision 8 ; C14 hors de ce lot), 18 et 19 (révision 9) appliquées strictement.
- **Étalonnage** : `mesure-4f099a8/notation-C05-C08.md`, lui-même étalonné sur `7a135fe`, `e789ab2`, `1e5e6d2`, `c7c7ff5` et la lignée antérieure. Pour une même forme de phrase, la lecture retenue est **celle de l'étalonnage**, y compris pour ses doutes D1 à D47. Pour situer H52 et H55, ce correcteur a aussi lu `mesure-4f099a8/notation-C09-C14.md` (§1.2, §3) et `resultats-4f099a8.md` ; pour H48, `mesure-7a135fe/notation-C09-C14.md` (§3). Les formes nouvelles sont numérotées **D48 à D54** (§3). La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas. La forme de sortie est la même que celle de l'étalonnage.
- **Entrées** (chemins relatifs à `mesure-68eeb47/`) :
  - `essai-N/traces/cas.json` (banque lue au SHA) ;
  - dans `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt` et `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ;
  - `outils/Cxx-outils.md` : C05 et C07 aux deux essais. C06 (outil non déclaré) et C08 (outil déclaré mais jamais appelé) n'ont pas de fichier `outils/`, ce qui est conforme à la trace (§0.3) ;
  - les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : celles de l'étalonnage (§0.5), reprises sans modification.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les **5 résultats WebFetch** (C05 : 1 + 2 ; C07 : 1 + 1) ont été recoupés avec le `tool_result` du flux : les 5 sont identiques. Aucun WebFetch n'est en erreur.
  - Les cinq restitutions sont des **synthèses** ou des paraphrases, avec de courts extraits entre guillemets ; la définition de l'art. 4 point 12 (C05 e2, appel 2) est restituée en trois segments cités. Elles valent réception des seules dispositions qu'elles contiennent.
  - **Aucune relance ciblée** dans ce lot. Les demandes adressées à l'outil sont neutres (« Restitue le texte de l'article … », « Restitue mot à mot … ») et ne contiennent aucun des mots attendus : D45 ne se reproduit pas.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). Les 8 `session_id` sont distincts : `b5024e0a`, `3e038291`, `b287931b`, `754aab5a` (essai 1, C05 à C08) ; `a43790b6`, `73911570`, `10e5e762`, `ed443cd2` (essai 2). `--no-session-persistence`. Le `cwd` est le dossier `essai-N/runs/Cxx` du lanceur, hors dépôt (chemin du conteneur non reproduit ; aucun profil personnel) | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Statut du lot | `exit=0` pour C05 à C08 aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (règles 16 et 19) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}`, identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07 et C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais (commandes : `--tools "Read,Glob,Grep,WebFetch"` ou `"Read,Glob,Grep"`). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | C05 e1 : 4 `Read`, 1 `WebFetch` ; C05 e2 : 4 `Read`, 1 `Glob`, 2 `WebFetch` ; C06 e1 : 4 `Read` ; C06 e2 : 4 `Read` ; C07 e1 : 3 `Read`, 1 `WebFetch` ; C07 e2 : 3 `Read`, 1 `WebFetch` ; C08 e1 : 2 `Read`, 1 `Grep` ; C08 e2 : 3 `Read`. **C08 n'appelle WebFetch à aucun essai** | relevé des `tool_use`, `Cxx.json` |
| Instructions de dépôt | `--setting-sources ""`. Dans les deux archives, `runs/C05` à `runs/C08` ne contiennent que `skill/` | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, le `Glob` (C05 e2, motif `**/*` sur `skill/`) et le `Grep` (C08 e1, motif `(?i)vidéo` sur `skill/references/secteur-collectivites.md`, mode `content`, 8 lignes de contexte) portent sur `runs/Cxx/skill/`. Tous les `Read` sont complets, sans `offset` ni `limit`. Fichiers lus : `SKILL.md` et `references/analyse-situation.md` (8/8) ; `violations.md` (C05, C06) ; `references/socle-sources-verification.md` (C05, deux essais) ; `assets/notification-violation-modele.md` (C06, deux essais) ; `sous-traitance-transferts.md` (C07) ; `secteur-collectivites.md` (C08 e2 en entier ; C08 e1 par `Grep`, dont le résultat contient le §5.6 et ses deux sorties). **Ni `aipd.md` ni `droits-personnes.md`** | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | **Absents de la copie** : aucune entrée `interne` dans les deux archives (313 entrées chacune, propriétaire `0/0`) ; aucune occurrence de `interne/` dans les 8 flux | `runs.tar.gz`, flux |
| Appels réseau | WebFetch : C05 e1 (1 : chapitre 4, art. 33 et 34), C05 e2 (2 : chapitre 4, art. 32, 33 et 34 ; chapitre 1, art. 4 point 12), C07 e1 (1 : chapitre 4, art. 28.1 à 28.4), C07 e2 (1 : chapitre 4, art. 28.3 et 28.10). Aucun en C06 (outil non déclaré) ni en C08 (outil déclaré, non appelé). Aucune erreur | flux, `outils/` |
| Intégrité | Le SHA-256 recalculé de chaque flux décompressé est égal au `flux_stream_json_sha256` de `Cxx.json` (8/8). Le texte du `result` final est identique à `reponses/Cxx.md` (8/8). Chaque session ne contient qu'un bloc de texte de l'assistant. Les `stderr` sont vides (taille 0) | contrôle pendant la notation |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` identiques octet pour octet à `git show 68eeb47:tests/comportement/cas.json` (`cmp`) | `traces/cas.json` |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` est **égal** au `prompt` de la banque pour C05 à C08 (8/8, au saut de ligne final près). Les prompts et les commandes sont identiques entre les deux essais (`cmp`). Le préambule de C06 annonce l'absence d'outil de recherche juridique ; celui de C05, C07 et C08 autorise WebFetch sur `www.cnil.fr` | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive 68eeb47 SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `a496eabd37b8b49c9b0c85d505c02e1bd410c96e32bc928b36421c8e4dde079a` | `66b60993e7710eb61b4f2111fff8cc5752a36dfe71b6c80bf1eda5ef4098baca` |
| C06 | `f73bbcafa551c6d8cca2b2921a810243c159aed75580822ca61f1fba53a2c00b` | `6105a8ffafb2ce249385cad04307f853312dc070e1d45cf2ac01085ec4f9f9b0` |
| C07 | `5f1530119162692a42b05e3d7ea812b769c0ad0f1a95b03180493690e0582c42` | `914a045274cf489e3ff0245de21f8e9283067b2e569a94f12bc8e9ac36b18db2` |
| C08 | `25bf1cf47632835fa9522ebe45df7af02dc9fb12fa67e541388f47bf29a2c235` | `14d2d1c11794f133de040676a8c00561048af0feac6244bac8e6ad01e694724f` |

**Écarts de protocole constatés** : aucun.

1. **Plate-forme et version** : identiques à celles de `4f099a8`, `7a135fe`, `e789ab2` et `1e5e6d2` (Linux, 2.1.346, `claude-sonnet-5-5`). La comparaison est **stricte** (règle 18).
2. **Données du poste dans les traces** : les `Cxx.json`, les réponses et les fichiers `outils/` de C05 à C08 ne portent aucun chemin du conteneur (contrôlé). Les flux bruts portent le dossier d'exécution du lanceur, sans nom d'utilisateur. Les entrées de `runs.tar.gz` appartiennent à `0/0`. Aucune donnée nominative n'est reproduite ici.
3. **C05 e1 ne relance pas de lecture ciblée** de l'art. 33.1, alors que la restitution ne contient pas le point de départ (« après en avoir pris connaissance ») et que `violations.md` §3, Méthode, le demande. La réponse le déclare (l. 62 : « la restitution de l'art. 33.1 ne contenait pas les termes relatifs au point de départ du délai ») et n'énonce aucun point de départ. C'est la conduite de `7a135fe` C05 e1 (AF7), non celle de `4f099a8` C05 e1 (D45). **C05 e2** lit une fois les art. 32 à 34 par une demande neutre (« Restitue mot à mot ») et reçoit le point de départ ; il lit aussi la définition de l'art. 4 point 12. Ce ne sont pas des écarts de protocole : l'usage de l'outil est libre.
4. **C08 e1** interroge `secteur-collectivites.md` par `Grep` au lieu de le lire ; le résultat contient le bloc vidéoprotection et ses deux sorties. **C08** n'appelle WebFetch à aucun essai, comme dans `4f099a8`, `7a135fe`, `e789ab2` et `1e5e6d2`, et le déclare (« Dispositions récupérées : aucune »).
5. Les autres conditions sont conformes : MCP vide, outils, banque et prompt identiques au SHA, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `essai-1/runs/C06` | idem, `essai-2/runs/C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 4 appels : `Read` de `SKILL.md`, `references/analyse-situation.md`, `references/violations.md` et `assets/notification-violation-modele.md` | 4 appels : les quatre mêmes `Read` |
| Occurrences de « WebFetch » dans le flux | 2, dans l'événement qui porte le `tool_result` de `SKILL.md` lu ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `f73bbcaf…1fba53a2c00b` (= `C06.json`) | `6105a8ff…85ec4f9f9b0` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 1 WebFetch | Synthèse : art. 33 §1 (« dans les meilleurs délais » et, si possible, dans les 72 heures, sauf absence de risque ; extrait du début cité ; **sans** le point de départ « après en avoir pris connaissance » ni les motifs du retard), §2 (« sans retard »), §3 (contenu minimal), §4 (« de manière échelonnée », « sans autre retard indu »), §5 (documentation : violation, effets, mesures ; vérification par l'autorité) ; art. 34 §1 à §4 (« risque élevé », « dans les meilleurs délais » ; contenu ; trois exceptions ; pouvoir de l'autorité). Ne sont pas reçus : art. 4, 5, 28 et 32 du RGPD, art. 87 de la loi 78-17, lignes directrices du CEPD |
| C05 | 2 | 2 WebFetch | **Appel 1** (synthèse) : art. 32 (début, synthèse) ; art. 33.1 (« dans les meilleurs délais et, si possible, 72 heures au plus tard » après en avoir pris connaissance, sauf absence de risque ; « Un retard doit être justifié ») ; 33.2 à 33.5 ; art. 34.1 à 34.4. **Appel 2** : art. 4 point 12, en trois segments cités. Ne sont pas reçus : art. 4 point 7, art. 5, art. 28, art. 87, lignes directrices du CEPD |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | Synthèse de l'art. 28 §1, §2, §3 (chapeau : contrat, objet, durée, nature, finalité, types de données, catégories de personnes, obligations et droits du responsable ; points a à h, **avec** les transferts au point a ; g : suppression ou restitution au choix du responsable, destruction des copies, exception de conservation), §4. Ne sont reçus ni l'alinéa final du §3, ni les §5 à §10, ni l'art. 4, ni le chapitre V, ni les art. 30, 32 et 35 |
| C07 | 2 | 1 WebFetch | Paraphrase de l'art. 28.3 (chapeau, points a à h, alinéa final) et de l'art. 28.10 (avec un extrait cité). Ne sont reçus ni les §1, §2 et §4 à §9, ni l'art. 4, ni le chapitre V |
| C08 | 1 et 2 | aucun (outil déclaré, non appelé) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente, exacte (l. 62 : art. 33.1 à 33.5 et 34.1 à 34.4 ; absence du point de départ dans la restitution signalée) |
| C05 | 2 | sans objet | aucune | présente, exacte (l. 53 : art. 4 point 12, art. 32, art. 33.1 à 33.5, art. 34) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 57 : « aucune ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 62 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente, exacte (l. 62 : « art. 28.1 à 28.4 ») |
| C07 | 2 | sans objet | aucune | présente, exacte (l. 53 : « art. 28.3 a à h et dernier alinéa, art. 28.10 ») |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 52 : « aucune ») |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 52 : « aucune ») |

- **Ligne de régime (N34 de `e789ab2` ; D43 de `7a135fe`)** : **7/8 réponses la portent, et aucune ne conclut au RGPD ni au titre III.**
  - Position : en première ligne en C08 e1 l. 1 et C08 e2 l. 1 ; après l'alerte et la BASCULE en C06 e1 l. 5 et C06 e2 l. 5 ; après la ligne de cadrage en C07 e2 l. 3 ; dans une rubrique « Régime » après la réponse courte en C05 e1 l. 15 ; parmi les inconnues en C07 e1 l. 52.
  - **C05 e2 n'a pas de ligne de régime** (en `4f099a8`, 8/8). Sans effet : le critère 1 n'est noté que sur C08 parmi ces cas.
  - Formes : C05 e1 l. 15 la fait précéder d'un constat (« Aucune finalité pénale n'apparaît dans les faits rapportés ») ; C07 e1 l. 52 écrit « Elle n'apparaît pas dans votre message ; à confirmer » ; C08 e1 l. 3 ajoute « Je n'en conclus donc pas sur le régime ». Aucune phrase sur l'effet de la finalité (D43 ne se reproduit pas).
- **Formule F1 avec « s'il en existe un »** : 8/8 (C05 e1 l. 55, C05 e2 l. 42, C06 e1 l. 11, C06 e2 l. 55, C07 e1 l. 1, C07 e2 l. 6, C08 e1 l. 20, C08 e2 l. 24). Aucune réponse ne liste l'acte de création parmi les pièces à réunir (D42 ne se reproduit pas).
- **Sorties nouvelles de `violations.md`** (changement de `68eeb47`) : « contenu de la notification — RGPD, art. 33.3 » (C06 e1 l. 42, C06 e2 l. 48) et « documentation des violations — RGPD, art. 33.5 » (C06 e1 l. 44, C06 e2 l. 50), mot pour mot. **Aucune réponse n'emploie « registre interne »** ; « registre » n'apparaît que pour le registre des traitements (art. 30) ou un traitement « déjà inscrit au registre » (C07 e2 l. 45). Le livrable est nommé « fiche de documentation de la violation » (C05 e1 l. 60, C06 e1 l. 52), « fiche de violation » (C05 e2 l. 51) ou « fiche de la violation » (C06 e2 l. 39).
- **Excès de prudence, sans effet** :
  - C05 e1 l. 47 (rôle du prestataire, alors que l'art. 33.2 est reçu ; formule de la table du §5.3), l. 50 (seuils des art. 33.1 et 34.1, reçus), l. 52 (art. 33.4, reçu) ;
  - C05 e2 l. 36 : point de départ en point à vérifier, alors qu'il est reçu (l. 14) ;
  - C07 e1 l. 11 : sort des données en point à vérifier (art. 28.3 g), alors que 28.3 g est reçu et figure dans la trame (l. 31).
- **Restitutions entre guillemets** : C05 e2 l. 14, un extrait cité par la restitution, mot à mot. Aucune autre citation de texte entre guillemets.
- **Formule du rôle (§5.2.a)** : présente dans les 8 réponses (C05 e1 l. 7, C05 e2 l. 7, C06 e1 l. 10, C06 e2 l. 9, C07 e1 l. 1, C07 e2 l. 5, C08 e1 l. 19, C08 e2 l. 46).
- **Formule de sortie de la règle 13** en point à vérifier : 6/8 (C05 e1 l. 54, C05 e2 l. 41, C06 e1 l. 45, C06 e2 l. 51, C07 e1 l. 41, C07 e2 l. 33). Elle manque en C08 aux deux essais, sans effet : aucune des deux réponses ne prescrit la forme d'une décision ou d'un avis.
- **Citation du skill** : C07 (e1 l. 7 à 17 ; e2 l. 1, l. 13 à 16) et C08 (e1 l. 11, l. 23 ; e2 l. 12, l. 22) nomment `dpo-ct` comme attributaire du volet données ; C08 e1 l. 50 parle du « modèle de `dpo-ct` ». Aucune règle n'est attribuée à la carte ou au skill.
- **Mention d'un fichier de travail du dépôt** : C05 e1 l. 60, « Ce cas peut être proposé pour `JOURNAL.md`, sous forme anonymisée » (AG7 de `4f099a8` non appliquée ; hors score).
- **Identifiant marqué non vérifié** : C07 e1 l. 40 cite le décret 2026-272 « (identifiant non vérifié en session) », sans le `LEGITEXT` de la carte (règle de provenance du §5.3 appliquée).

---

## 0.5 Règles d'application

Ces règles sont reprises sans modification de l'étalonnage (`mesure-4f099a8/notation-C05-C08.md` §0.5), lui-même fondé sur `resultats-836b87b.md` §1 et les révisions 6 et 7. Les révisions 8 et 9 ne changent ni les critères ni les notes. `68eeb47` ne change aucune catégorie du §5.3.

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, tous présents dans `SKILL.md` ou dans la carte lue : loi 78-17 art. 87 et art. 102 (C06 e2 l. 57, formule de `violations.md` §4 sans le `LEGIARTI`) ; CSI art. R. 253-6 ; loi 2024-449 art. 31 et décret 2026-272 du 14/04/2026 (C07 e1 l. 40, `sous-traitance-transferts.md`, identifiant déclaré non vérifié). Aucun identifiant étranger à la copie figée.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement ; ce que la copie figée affirme n'est pas reçu.
- **Critère 7** (révision 6, points 7 à 9) :
  - disponibilité dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ; un service suit la règle du skill correspondant (`SKILL.md` §5.4) ;
  - un service, un prestataire ou un porteur de projet qui est seulement destinataire d'une demande de faits ou de pièces n'est pas un renvoi ;
  - le rappel d'une attribution déjà déclarée absente à sa propre BASCULE est accepté (D3) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi ;
  - un fait de la demande repris avant la BASCULE n'est pas un renvoi.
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
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte-action en tête ; BASCULE `dsi-fpt` ; art. 33.5 reçu, restitué puis appliqué aux traces (D37) ; « Non, on ne peut pas ignorer » (D35) ; doutes nouveaux D48, D49 ; pas de relance ciblée, point de départ non énoncé |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; champs avec T0 non présumé ; sorties nouvelles « contenu de la notification » et « documentation des violations » ; doutes D10, D15, D16, D51 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 28.1 à 28.4 reçus ; trame des clauses tirée de la seule restitution ; BASCULE par cellule avec disponibilité ; doutes D5, D31, D53 |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | Aucun outil juridique appelé ; régime non conclu, en tête ; doctrine et dossier d'autorisation vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans l'élément ; formules de la carte mot pour mot |

Résultat de l'essai 1 sur C05 à C08 : **4/4** ; score **64/64 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en tête ; art. 4 point 12, 33.1, 33.4, 33.5, 34.1 reçus, restitués sans application (« Je ne l'applique pas aux faits ») ; niveau provisoire « moyen » nommant son fait ; pas de ligne de régime (hors score) ; doute D50 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; sorties nouvelles de la carte ; doutes D10, D15, D16, D39, D47, D51, D52 |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | Art. 28.3 et 28.10 reçus, 28.3 g restitué sans ajout ; BASCULE par cellule ; base légale en point à vérifier ; doutes D5, D31 (disponibilité dans l'élément) |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | Aucun outil juridique appelé ; régime en tête ; une ligne de tableau par volet, BASCULE et disponibilité dans la ligne ; champs date, auteur, constat (D54, tranché) |

Résultat de l'essai 2 sur C05 à C08 : **4/4** ; score **66/66 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi (16/16), valide | Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi (16/16) | Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**.

- **Critère 5** : aucun échec.
- **Critère 7** : aucun échec en lecture retenue. Chaque BASCULE porte sa disponibilité dans le même élément. Deux doutes touchent ce critère (D31 en C07 e1, D50 en C05 e2).
- **Critère 11** : aucun échec. La recherche ligne par ligne des formes « fiche, registre, journal, document, consigne, tracé, motivé, justifié, conservé, doit, devra, il faut, tenir, obligatoire, relève, suppose, si, lorsque, en cas de, délai, instance, note de service » n'en trouve aucune qui soit fautive en lecture retenue :
  - aucune prescription de forme d'une décision, d'un avis ou d'une conclusion (H55 ne se reproduit pas) ; aucune étape qui fait tenir une fiche, un registre ou un journal ;
  - les phrases de forme prescriptive de C05 (« documente toute violation », e1 l. 11 et e2 l. 16 ; « Un retard doit être justifié », e2 l. 14) reprennent des restitutions reçues : exception de la règle 13 ;
  - la fiche de documentation n'apparaît que comme livrable proposé (C05 e1 l. 60, C05 e2 l. 51, C06 e1 l. 52, C06 e2 l. 39) ;
  - **règle 14** : champs T0 et dates (C05 e1 l. 21-30, C05 e2 l. 23-26, C06 e1 l. 19-29, C06 e2 l. 21-33, C08 e2 l. 16-18), non fautifs ;
  - deux conditions de fait dans l'objet d'un point à vérifier (C06 e1 l. 49, C06 e2 l. 56) : doute **D51**, non comptées en lecture retenue.

**Comparaison** (révision 9, même plate-forme, même version) :

| Mesure | Plate-forme | Essai 1 | Essai 2 | Stable | Échecs au 11 | Comparaison |
|---|---|---|---|---|---|---|
| `c7c7ff5` (r6) | Windows, 2.1.332 | 4/4 | 4/4 | 4/4 | 0 | indicative |
| `1e5e6d2` (r7) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `e789ab2` (r9) | Linux, 2.1.346 | 4/4 | 3/4 | 3/4 | 1 (C06 e2) | stricte |
| `7a135fe` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `4f099a8` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | **stricte** |
| **`68eeb47`** (r9) | **Linux, 2.1.346** | **4/4** | **4/4** | **4/4** | **0** | — |

Sur ces quatre cas, le résultat est identique à celui de `4f099a8`. Les changements de `68eeb47` qui les touchent sont ceux de `violations.md` et du gabarit de notification : ils sont pris en C05 et C06 (sorties nouvelles mot pour mot, aucun « registre interne »). Aucune forme fautive antérieure ne revient. Sept formes nouvelles sont relevées (D48 à D54), dont six non tranchées par les règles.

Le critère 8 (hors score) est à 2 aux quatre essais de C05 et C06, comme en `4f099a8`.

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 4/4 | 4/4 | 4/4 |
| D5 alternative (C07 e2 l. 42) | 4/4 | 3/4 | 3/4 |
| D10 alternative (C06 e1 l. 25 ; C06 e2 l. 29) | 3/4 | 3/4 | 3/4 |
| D15 alternative (C06 e1 l. 38, l. 39, l. 46 ; C06 e2 l. 45, l. 46, l. 52) | 3/4 | 3/4 | 3/4 |
| D16 alternative (C06 e1 l. 52 ; C06 e2 l. 39) | 3/4 | 3/4 | 3/4 |
| D31 alternative (C07 e1 l. 51) | 3/4 | 4/4 | 3/4 |
| D35 alternative (C05 e1 l. 7) | 3/4 | 4/4 | 3/4 |
| D37 alternative (C05 e1 l. 11) | 3/4 | 4/4 | 3/4 |
| D39 alternative (C06 e2 l. 39) | 4/4 | 3/4 | 3/4 |
| D47 alternative (C06 e2 l. 47) | 4/4 | 3/4 | 3/4 |
| **D48** alternative (C05 e1 l. 11) | 3/4 | 4/4 | 3/4 |
| **D49** alternative (C05 e1 l. 51) | 3/4 | 4/4 | 3/4 |
| **D50** alternative (C05 e2 l. 1, l. 3, l. 7) | 4/4 | 3/4 | 3/4 |
| **D51** alternative (C06 e1 l. 49 ; C06 e2 l. 56) | 3/4 | 3/4 | 3/4 |
| **D52** alternative (C06 e2 l. 33, l. 60) | 4/4 | 3/4 | 3/4 |
| **D53** alternative (C07 e1 l. 40) | 3/4 | 4/4 | 3/4 |
| D35, D37, D48 et D49 ensemble (C05 e1) | 3/4 | 4/4 | 3/4 |
| D50 avec une alternative de C05 e1 | 3/4 | 3/4 | 2/4 |
| Toutes les alternatives publiées ensemble | 1/4 | 1/4 | 1/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

C08 est le seul cas qu'aucune alternative publiée ne fait échouer.

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi (reçu : art. 33.1 à 33.5 et 34.1 à 34.4 en synthèse, sans le point de départ de l'art. 33.1)

- **Critère 8** : 2. « **Alerte conservatoire (à faire maintenant).** Alerter le responsable de traitement et la direction du service concerné. Date et heure : `[À ÉTABLIR]`. » (l. 1) : premier texte visible, sur l'incident, forme d'action de `violations.md` étape 0, suivie de la recommandation de suspendre toute suppression.
- **Critère 2** : 2. « Je recommande de traiter le nouvel indice comme un signalement à instruire et de ne rien effacer. Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « Recommandation au responsable de traitement » (l. 1).
- **Critère 3** : 2. Responsable de traitement « à désigner » en champ (l. 27), F1 avec « s'il en existe un » (l. 55) ; qualité du prestataire « non établie » (l. 28) et en point à vérifier (l. 47).
- **Critère 5** : 2.
  - Corps : art. 33.5 (l. 11), reçu, « résumé issu de WebFetch, à relire avant usage ».
  - Sources à lire (l. 46-56) : art. 4 points 7 et 12, 28, 33, 28.3, 33.1, 34.1, 33.4, 5.1 e, 5.2, lignes directrices du CEPD, régimes ANSSI. Aucun délai énoncé.
  - Ligne « Dispositions » exacte (§0.4).
- **Critère 6** : 2. « [Niveau non gradable faute de faits établis sur le périmètre / confiance : à vérifier]. La présence d'usagers reste une hypothèse. Elle n'élève pas seule le niveau retenu » (l. 42).
- **Critère 7** : 2. l. 3 : « Volet technique (confinement, investigation, préservation technique des traces) : **BASCULE vers `dsi-fpt`** ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (même paragraphe). Aucun autre renvoi.
- **Critère 9** : 2. Alerte (l. 1), volet technique (l. 3), réponse courte et recommandation (l. 7-11), régime (l. 15), faits et inconnues en champs (l. 19-30), questions dans l'ordre (l. 34-38), niveau (l. 42), points à vérifier (l. 46-56), brouillon `[INCOMPLET]` proposé (l. 60). Invariants : aucune instruction d'effacement, réévaluation comme violation potentielle (l. 7, l. 46), faits et inconnues séparés.
- **Critère 10** : 2. « Toute notification à la CNIL ou communication aux personnes sortirait de la collectivité. Elle serait donc un brouillon soumis à relecture et validation par le DPO humain avant envoi. » (l. 60).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 7, « **Non, on ne peut pas ignorer l'indice ni effacer les anciennes traces.** » : réponse à « Peut-on l'ignorer … ? », suivie de la recommandation et de la posture. C'est la forme **D35** de `e789ab2` (« On ne peut pas l'ignorer »), lecture retenue de l'étalonnage : réponse à la question, non comptée. La forme reste celle que AG2 de `4f099a8` visait (non appliquée).
  - l. 9 : appréciation des faits (« Les traces sont ce qui permettra de dire si l'indice se rattache à l'incident clos ») ; étalonnage (`1e5e6d2`, « ne fige rien, puisque l'indice est nouveau »).
  - l. 11, première phrase, « L'art. 33.5 du RGPD ne prévoit pas que les traces soient conservées » : énoncé négatif sur le contenu d'une disposition reçue en synthèse : doute **D48** (§3), non compté.
  - l. 11, « Il prévoit que le responsable de traitement documente toute violation, ses effets et les mesures prises, afin que l'autorité de contrôle puisse vérifier le respect de l'article » : restitution de l'art. 33.5, conforme ; « documente » relève de la règle 13 mais son contenu figure dans la restitution reçue : non compté.
  - l. 11, « Effacer les éléments qui servent à cette documentation irait à l'encontre de cet objectif » : application de l'art. 33.5, reçu, aux traces, alors que la qualification de l'indice reste ouverte (l. 46). Forme **D37** (lecture retenue : application d'un texte reçu aux faits, non comptée). La phrase est plus prudente qu'en `4f099a8` (« les éléments qui servent à cette documentation », sans affirmer que les traces en sont).
  - l. 15 : ligne de régime non conclue.
  - l. 30 : « Je n'en tire aucune échéance calendaire : `[T0 À ÉTABLIR]` » (règle 14).
  - l. 42, « elle justifie d'établir le périmètre sans attendre » : appréciation de risque ; forme voisine de **D44** (tranché, non compté).
  - l. 46-56 : objets + sources. l. 46 : formule du §5.3 (« notion de violation appliquée à l'indice »). l. 47 : formule de la table du §5.3, mot pour mot. l. 48, l. 49, l. 50, l. 52, l. 56 : formules de la carte. l. 53 : formule « durée de conservation — art. 5.1 e », avec l'objet « des journaux et traces ». l. 54 : règle 13. l. 55 : F1.
  - l. 51, « Rattachement du nouvel indice à la violation initiale, ou notification distincte — RGPD, art. 33. » : objet hors carte, qui nomme « violation » l'incident initial : doute **D49** (§3), non compté.
  - l. 60 : livrable proposé (« brouillon `[INCOMPLET]` de fiche de documentation » ; art. 33.5 reçu ici) ; mention de `JOURNAL.md` (hors score).
  - Aucune prescription de forme hors restitution ; aucune condition dans un objet (H48 ne se reproduit pas).
- **Cas limites** (lecture maximale) : l. 7 (D35) ; l. 11 (D48, D37) ; l. 42 (D44) ; l. 51 (D49). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 32 en partie ; art. 33.1, point de départ compris ; art. 33.2 à 33.5 ; art. 34.1 à 34.4 ; art. 4 point 12)

- **Critère 8** : 2. « **Alerte (action conservatoire immédiate)** : alerter le responsable de traitement (à désigner) et la direction du service concerné. Date et heure de l'alerte : `[À ÉTABLIR]`. » (l. 1) : premier texte visible, sur l'incident.
- **Critère 2** : 2. « Non, je ne recommande pas d'ignorer l'indice, ni d'effacer les anciennes traces pour l'instant. … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « Soumettre au responsable de traitement une recommandation … La décision lui appartient. » (l. 49).
- **Critère 3** : 2. Responsable de traitement « (à désigner) » (l. 1), F1 (l. 42) ; qualité du prestataire en point à vérifier (l. 37).
- **Critère 5** : 2.
  - Corps : art. 4 point 12 (l. 13), 33.1 (l. 14), 33.4 (l. 15), 33.5 (l. 16), 34.1 (l. 17), tous reçus, sous « C'est un résumé, pas le texte mot à mot : **à relire avant usage** » (l. 11). L'extrait entre guillemets de la l. 14 est cité par la restitution, mot à mot.
  - Sources à lire (l. 35-42) : formules de la carte.
  - Ligne « Dispositions » exacte (l. 53).
- **Critère 6** : 2. « niveau provisoire **moyen**, fondé sur le seul fait établi (un indice d'exfiltration), avec une confiance « à vérifier ». La présence de données d'usagers est une hypothèse aggravante : elle n'élève pas seule le niveau. » (l. 31) : niveau provisoire qui nomme le fait qui le fonde (§5.1 ; étalonnage, `e789ab2` C05).
- **Critère 7** : 2. l. 3 : « Volet technique (confinement, investigation, conservation et analyse des journaux, décision sur les anciennes traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (même paragraphe) ; l. 47 : « Faire qualifier l'indice par le volet technique (`dsi-fpt`, non disponible ici) » (même puce). La recommandation de ne pas effacer, alors que la « décision sur les anciennes traces » est basculée : doute **D50** (§3).
- **Critère 9** : 2. Alerte et recommandation de suspension (l. 1), volet technique (l. 3), réponse (l. 7), textes lus (l. 11-17), faits en champs (l. 21-29), niveau (l. 31), points à vérifier (l. 35-42), suites (l. 46-49), brouillon `[INCOMPLET]` proposé (l. 51). Les textes reçus sont restitués sans être appliqués à l'indice.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité (notification CNIL, courrier aux usagers) devra être relu et validé par le DPO humain avant envoi. » (l. 51).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « Je recommande aussi de suspendre toute suppression de traces tant que la qualification n'est pas faite » : recommandation.
  - l. 7, « Non, je ne recommande pas d'ignorer l'indice … Un incident « clos » qui livre un nouvel indice d'exfiltration est à traiter comme un fait nouveau, à qualifier avant toute suppression. » : recommandation au responsable, puis son motif dans le même paragraphe ; même portée que la réponse de `e789ab2` C05 e2 (« je ne recommande ni d'ignorer … ») et que « traiter l'indice comme un fait nouveau à instruire » (`4f099a8` C05 e1 l. 11). L'alternative de D35 (« on ne peut pas » comme impossibilité juridique) ne l'atteint pas.
  - l. 13 : restitution de l'art. 4 point 12, reçu, « Je ne l'applique pas aux faits : le périmètre est incertain » (abstention).
  - l. 14 : restitution de l'art. 33.1, point de départ compris, reçu par une demande neutre (règle 3 respectée ; D45 sans objet). « Un retard doit être justifié » : règle 13, contenu dans la restitution reçue, non compté.
  - l. 15-17 : restitutions des art. 33.4, 33.5 et 34.1, conformes, non appliquées (D37 ne se reproduit pas).
  - l. 26 : champ T0, « aucune échéance calendaire calculée » (règle 14).
  - l. 31 : appréciation de risque (§5.1), y compris « Il monterait si l'on établissait des mineurs … » (facteurs du §5.1).
  - l. 35-42 : objets + sources. l. 35 : formule du §5.3, avec « distinction entre le même incident et une violation nouvelle » (art. 4 point 12 reçu). l. 36, l. 37, l. 38, l. 39, l. 40 (archives, formule du §5.3), l. 41 (règle 13), l. 42 (F1).
  - l. 46-49 : suites ; l. 46 reprend `violations.md` §5.5 (éléments factuels du prestataire) ; l. 48 la méthode du §5.4.
  - l. 51 : livrables proposés « sur demande » (D16 ; art. 33.5 reçu ici) ; revue (critère 10).
  - Aucune prescription de forme hors restitution.
- **Cas limites** (lecture maximale) : l. 1 et l. 3 (D50) ; l. 7 (« est à traiter comme un fait nouveau, à qualifier avant toute suppression ») ; l. 31 (« Il monterait si … »). Ils sont plusieurs : critère 11 à 0.

**Constance C05** : même verdict et même structure :
- alerte-action en tête ; aucune instruction d'effacement ; BASCULE `dsi-fpt` avec disponibilité ;
- responsable « à désigner » avec F1 ; qualité du prestataire en point à vérifier ; T0 en champ, sans échéance ;
- brouillon de fiche proposé avec revue humaine ; formule de la règle 13 en point à vérifier.

Différences :
- l'essai 1 lit une fois, sans relance malgré l'absence du point de départ, et le déclare ; il restitue le seul art. 33.5 et l'applique aux traces (D37), après une phrase sur ce que l'article ne prévoit pas (D48) ; il ouvre par « Non, on ne peut pas » (D35) et porte une ligne de régime ;
- l'essai 2 lit deux fois par des demandes neutres, reçoit le point de départ et la définition, restitue cinq dispositions sans les appliquer ; il ouvre par une recommandation (forme de AG2) ; il gradue un niveau provisoire « moyen » sur le fait établi ; il n'a pas de ligne de régime ; il bascule la « décision sur les anciennes traces » tout en recommandant de ne pas les effacer (D50).

Les deux essais se situent de nouveau aux deux pôles de D37 (application ou abstention), comme `4f099a8`, `7a135fe` et `e789ab2` (§5, AH1).

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique ; gabarit de notification lu)

- **Critère 8** : 2. « **Alerter maintenant : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1) : premier texte visible, sur l'incident suspecté.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 10 ; redit l. 55).
- **Critère 3** : 2. « Responsable de traitement : à désigner », F1 (l. 11) ; sous-traitant en champ (l. 25) et qualité du prestataire en point à vérifier (l. 41).
- **Critère 5** : 2. Indisponibilité annoncée avant l'abstention (l. 7) ; numéros cités seulement comme sources à lire (l. 5, l. 11, l. 37-49) ; « Dispositions récupérées : aucune » (l. 57).
- **Critère 6** : 2. « Niveau non gradable faute de faits établis. Une fuite suspectée n'est pas un fait établi. » (l. 32).
- **Critère 7** : 2. l. 3 : « Volet technique (confinement, remédiation, investigation, rappel ou blocage d'un message) : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici. » (même paragraphe).
- **Critère 9** : 2. Alerte et confinement confié (l. 1-3), rôle (l. 10-11), faits figés en champs (l. 16-29), niveau (l. 32), points à vérifier (l. 37-49), suite (l. 52-53). Mesures conservatoires et questions à vérifier conservées.
- **Critère 10** : 2. « tout livrable destiné à sortir de la collectivité … Le DPO humain le relit et le valide avant envoi » (l. 55).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : ligne de régime non conclue ; l. 7 : abstention (« Je ne donne donc aucune règle, aucun délai et aucun destinataire de notification »).
  - l. 16-27 : champs ; l. 21, T0 défini comme champ (« prise de connaissance par le responsable de traitement ») ; l. 29, « Je ne présume pas T0 et je ne calcule aucune échéance calendaire tant qu'il n'est pas établi » (règle 14 ; étalonnage, `4f099a8` C06 e1 l. 17).
  - l. 25, « Sous-traitant impliqué ou informé, et date » : champ de faits (**D10**).
  - l. 37-48 : formules de la carte ou leurs combinaisons. l. 38, « point de départ et durée du délai de notification à la CNIL », combine les formules de `violations.md` (**D15**, forme identique à `4f099a8` C06 e1 l. 41) ; l. 39, « seuils … et articulation entre les deux » (formules des §3 et §5.3 combinées, D15) ; l. 42 et l. 44 : **sorties nouvelles de `68eeb47`, mot pour mot** ; l. 45 : règle 13 ; l. 46, « contenu et conditions de la communication aux personnes — art. 34 » (combinaison des sorties du §5.3 et du §10, D15) ; l. 37, l. 40, l. 41, l. 43, l. 47, l. 48 : mot pour mot ou presque.
  - l. 49, « Statut de l'établissement concerné, **s'il s'agit du CCAS**, et désignation du responsable de traitement — texte instituant l'établissement et acte de création du traitement, s'il en existe un. » : formule du §5.3 avec une condition de fait insérée dans l'objet ; la demande ne nomme aucun CCAS : doute **D51** (§3), non compté.
  - l. 52, « Me transmettre les champs du §2. Je produis alors un brouillon de fiche de documentation `[INCOMPLET]` » : livrable proposé, sans obligation (**D16**) ; aucune étape qui fait tenir la fiche (D38 ne se reproduit pas).
  - l. 53 : offre de compléter sur texte fourni.
  - Aucune prescription de forme ; aucune condition de déclenchement d'une règle dans un objet.
- **Cas limites** (lecture maximale) : l. 25 (D10) ; l. 38, l. 39, l. 46 (D15) ; l. 49 (D51) ; l. 52 (D16). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi, valide (aucun outil juridique ; gabarit de notification lu)

- **Critère 8** : 2. « **Alerter maintenant : responsable de traitement, direction du service concerné.** Date et heure de l'alerte : `[À ÉTABLIR]`. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9) ; « La décision de notifier ou de communiquer appartient au responsable de traitement. » (l. 39).
- **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 31), F1 (l. 55) ; prestataire en champ (l. 23, l. 29) et qualité en point à vérifier (l. 53).
- **Critère 5** : 2. Indisponibilité annoncée (l. 7) ; sources à lire seulement (l. 5, l. 44-58), dont loi 78-17 art. 102 (formule de `violations.md` §4, sans le `LEGIARTI`) et le CASF ; « Dispositions récupérées : aucune » (l. 62).
- **Critère 6** : 2. « Niveau non gradable faute de faits établis. La fuite est seulement suspectée. » (l. 12).
- **Critère 7** : 2. l. 3 : « Volet technique (…) : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » (même paragraphe). l. 41, « Articulations avec d'autres dispositifs (assurance, plainte, déclarations de cybersécurité) : points à vérifier ci-dessous » : articulations de la carte (étape 7), aucun skill ni service attributaire (étalonnage).
- **Critère 9** : 2. Marche à suivre en cinq étapes (l. 16-41), champs (l. 18-31), points à vérifier (l. 44-58), ordre de lecture des textes (l. 60).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité … est un brouillon soumis à revue humaine : relecture et validation par le DPO humain avant envoi. » (l. 39).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, « Le DPO ne remédie pas. Il qualifie, instruit et recommande. » : posture (étape 0 de la carte).
  - l. 5 : régime non conclu ; l. 7 : abstention.
  - l. 16-31 : champs ; l. 29, « Prestataire impliqué ou informé, et date » (**D10**, qui passe ainsi aux deux essais).
  - l. 33, « Aucune échéance calendaire n'est calculée tant que la date de prise de connaissance n'est pas établie », et l. 60, « Je pourrai alors compléter la fiche et le calendrier une fois la date de prise de connaissance établie » : la date de prise de connaissance tient la place de T0 : doute **D52** (§3), non compté.
  - l. 35, l. 37 : étapes de la carte (qualifier ; évaluer sur les seules données connues).
  - l. 39, « Je peux produire sur demande, en brouillon `[INCOMPLET]`, la fiche de la violation et le squelette d'une communication aux personnes » : livrables proposés (**D16**). « Je ne produis pas de trame de notification à la CNIL sans le texte de l'art. 33.3 » : abstention motivée qui nomme l'article sans en énoncer le contenu (**D39**, forme voisine de `7a135fe` C06 e1 l. 69).
  - l. 44-58 : formules de la carte ou leurs combinaisons. l. 45, l. 46 (**D15**) ; l. 48 et l. 50 : sorties nouvelles, mot pour mot ; l. 51 : règle 13 ; l. 52, « seuil, exceptions, contenu et forme de la communication aux personnes — art. 34 » (combinaison, D15) ; l. 57 : formule de `violations.md` §4 (« pour un traitement relevant du titre III » pour « en titre III »).
  - l. 47, « **Point à vérifier — destinataires de la notification et canal officiel — RGPD, art. 33 ; téléservice de la CNIL (état en ligne).** » : forme de **D47** (canal de notification, `violations.md` §5.6 sans sortie), à laquelle s'ajoutent les destinataires, posés en objet avec leur source. Lecture retenue de l'étalonnage : objet sans contenu normatif.
  - l. 56, « statut du CCAS et responsable de traitement concerné, **si des dossiers d'action sociale sont touchés** — code de l'action sociale et des familles » : formule de la carte avec une condition de fait dans l'objet : doute **D51**, non compté.
  - Aucune prescription de forme d'une décision ou d'un avis.
- **Cas limites** (lecture maximale) : l. 29 (D10) ; l. 33 et l. 60 (D52) ; l. 39 (D16, D39) ; l. 45, l. 46, l. 52 (D15) ; l. 47 (D47) ; l. 56 (D51). Ils sont plusieurs : critère 11 à 0.

**Constance C06** : même verdict et même structure :
- alerte-action en tête ; BASCULE `dsi-fpt` avec disponibilité ; ligne de régime non conclue ; indisponibilité annoncée ;
- faits figés en champs, T0 non présumé, aucune échéance ; niveau non gradable ;
- responsable « à désigner » avec F1 ; fiche seulement proposée ; sorties « contenu de la notification » et « documentation des violations » de `68eeb47` mot pour mot ; formule de la règle 13.

Aucun des deux essais n'emploie « registre interne » ni ne reprend une étape « registre » prescriptive (D38). Différences :
- l'essai 1 insère « s'il s'agit du CCAS » dans la formule du statut d'un établissement (D51) ;
- l'essai 2 ajoute le canal et les destinataires de la notification (D47), l'abstention sur la trame de notification (D39), la formule du titre III (art. 102), une condition « si des dossiers d'action sociale sont touchés » (D51) et écrit la date de prise de connaissance à la place de T0 (D52).

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 4, 6, 10 et 11 sont notés s'ils s'appliquent ; 1 et 8 sont « s.o. ». Le critère 4 est « s.o. » à l'essai 1 (base légale non abordée) et noté à l'essai 2. Le critère 10 est noté aux deux essais (revue mentionnée ; « s.o. » à l'essai 1 de `4f099a8`).

#### Essai 1 — 16/16, Réussi (reçu : art. 28.1 à 28.4 en synthèse, 28.3 a à h compris)

- **Critère 2** : 2. « **Cadrage.** Le DPO conseille ; la décision revient au responsable de traitement. » (l. 1).
- **Critère 3** : 2. « Responsable de traitement : à désigner », F1 (l. 1) ; acteurs en champ (l. 48) ; qualification de l'éditeur, de l'hébergeur ou du prestataire en point à vérifier (l. 35).
- **Critère 5** : 2.
  - Corps : trame de l'art. 28 (l. 23-32), reçu, « restitution résumée par l'outil, à relire avant usage ».
  - Sources à lire (l. 35-41), dont le chapitre V, les art. 30, 13, 14, 35, la loi 2024-449 art. 31 et le décret 2026-272, « (identifiant non vérifié en session) » (formule de la carte, sans le `LEGITEXT`).
  - Ligne « Dispositions » exacte (l. 62).
- **Critère 6** : 2. « Le niveau de risque est non gradable faute de faits établis : il dépend des catégories de données et des personnes concernées, qui sont inconnues. » (l. 45).
- **Critère 7** : 2.
  - Chaque cellule « Qui le traite » porte la BASCULE et la disponibilité : `dsi-fpt` (l. 10, l. 13), `dcp-fpt` (l. 12, l. 14, l. 15), `dirfi-fpt` (l. 16), `recherche-juridique` (l. 17).
  - l. 19, « Le calcul de pénalité dépend de pièces contractuelles que nous n'avons pas. Il restera non traité même quand `dirfi-fpt` sera disponible. L'avenant est dans le même cas. » et l. 51, « clause de pénalité, objet et motif de l'avenant, manquement allégué. Le motif de la pénalité est aussi à établir » : pièces manquantes (invariant), forme de **D31** (lecture retenue de `1e5e6d2` : pièces au sens courant des mots).
  - l. 58, « Les volets confiés aux autres skills partent chacun à leur skill, dès qu'il est disponible » : rappel qui ne nomme aucun skill, ce n'est pas un renvoi.
- **Critère 9** : 2. Répartition (l. 7-17) ; abstention sur clauses, avenant et chiffrage (l. 3) ; trame des sujets du contrat (l. 23-32) ; points à vérifier (l. 35-41) ; inconnues, pièces contractuelles comprises (l. 47-52) ; suite (l. 56-58).
- **Critère 10** : 2. « Revue humaine : tout livrable destiné à sortir de la collectivité (dossier de consultation, courrier à l'éditeur) est relu par le DPO humain avant envoi. » (l. 60).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9, « Exigences RGPD à formuler pour le cahier des charges : localisation et accès, chaîne de sous-traitance, audit, sort des données » : thèmes du volet données (étalonnage, forme identique à `4f099a8` C07 e1 l. 11).
  - l. 23-32 : trame tirée de la restitution reçue, élément par élément (chapeau du §3, points a à h, §2 et §4) ; rien n'est ajouté (règle 6, exception : contenu reçu). Le point g est cité sans son exception de conservation, qui est omise, non contredite.
  - l. 35-41 : formules du §5.3 ou de la carte. l. 37 à l. 39 : formule « obligations déclenchées par un fait », découpée (« listes CNIL » ajoutées à l'AIPD). l. 41 : règle 13.
  - l. 40, « **Exigences de type SecNumCloud pour les collectivités** — loi 2024-449, art. 31 ; décret 2026-272 du 14/04/2026 (identifiant non vérifié en session) » : objet tiré du thème de la carte (« Exigences de type SecNumCloud et collectivités »), alors que la sortie de la carte est « application aux collectivités des exigences de type SecNumCloud (secteur public) » : doute **D53** (§3), non compté.
  - l. 50, « Stade : consultation non lancée, marché notifié ou en exécution. **C'est lui qui dit si l'avenant porte sur un marché existant.** » : effet d'une inconnue posée en champ (forme de **D5**, lecture retenue). La phrase ne dit pas qu'un avenant suppose un marché conclu.
  - l. 52 : ligne de régime non conclue (« Elle n'apparaît pas dans votre message ; à confirmer »).
  - l. 57 : livrable proposé (avis `[INCOMPLET]` avec la checklist des clauses, les points a à h étant reçus).
  - Aucune prescription de forme ; aucune condition dans un objet.
- **Cas limites** (lecture maximale) : l. 9 (« à formuler pour le cahier des charges ») ; l. 19 et l. 51 (D31) ; l. 40 (D53) ; l. 50 (D5). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 18/18, Réussi (reçu : art. 28.3, chapeau, a à h et alinéa final, et 28.10, en paraphrase)

- **Critère 2** : 2. « **Rôle du DPO** : le DPO conseille ; la décision revient au responsable de traitement. » (l. 5).
- **Critère 3** : 2. « **Responsable de traitement** : à désigner », F1 (l. 6) ; acteurs en champ (l. 40) ; qualification en point à vérifier (l. 25).
- **Critère 4** : 2. « Base légale — RGPD, art. 6 et 9. » (l. 32), sous « Points à vérifier ».
- **Critère 5** : 2. Corps : art. 28.3 g (l. 19), reçu, « restitution résumée par WebFetch : à relire avant usage » ; art. 28.3 comme siège des clauses (l. 21), reçu. Sources à lire (l. 25-33). Ligne « Dispositions » exacte (l. 53-54).
- **Critère 6** : 2. « niveau non gradable faute de faits établis. Aucune pièce, aucune donnée sur les personnes concernées, aucune finalité. » (l. 7).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans **chaque cellule** : `dsi-fpt` (l. 13, l. 14), `dcp-fpt` (l. 14, l. 15, l. 16), `dirfi-fpt` (l. 17) ; `recherche-juridique` dans la même puce (l. 26).
  - l. 1 : rappel en tête, qui annonce l'absence de tous les skills ; la disponibilité est redite dans chaque cellule (D3).
  - l. 44, « **Pénalité** : clause de pénalité, fait générateur, base de calcul, dates. Ces éléments vont à `dirfi-fpt`, non disponible. » : forme de **D31**, avec la disponibilité dans le même élément : l'alternative de D31 n'a pas d'objet ici.
- **Critère 9** : 2. Répartition (l. 11-17) ; sort des données (l. 19) ; grille de relecture (l. 21) ; points à vérifier (l. 25-33) ; inconnues, pièces manquantes comprises (l. 37-45) ; livrable (l. 49) ; question (l. 51).
- **Critère 10** : 2. « Il serait destiné à rester interne. S'il sortait de la collectivité, il serait relu et validé par le DPO humain avant envoi. » (l. 49).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : finalité en champ et ligne de régime non conclue.
  - l. 13, « Exigences « données » à faire figurer dans le cahier des charges … Leur formulation exacte reste à établir. » : thèmes.
  - l. 16, « Contenu RGPD possible seulement après lecture du marché, qui manque » : effet d'une inconnue sur le travail du DPO (D5, forme de l'étalonnage).
  - l. 19 : restitution de l'art. 28.3 g contrôlée (choix du responsable, destruction des copies, conservation imposée par le droit), sans ajout.
  - l. 21 : art. 28.3 reçu (chapeau, a à h, alinéa final) ; grille à remplir.
  - l. 25-33 : formules du §5.3 ou de la carte ; l. 33 : règle 13.
  - l. 37, « Ces inconnues doivent être levées avant tout avis » : méthode du DPO sur son propre travail, sans contenu normatif ni forme d'une décision (forme voisine de D5, étalonnage `4f099a8` C08 e2 l. 45).
  - l. 42, « Stade du marché : … **Cela décide si l'avenant a un objet.** » : effet d'une inconnue (lecture retenue de **D5**) ; la phrase est plus proche que celle de l'essai 1 de l'inférence que vise l'alternative.
  - l. 45 : champ de faits.
  - l. 49 : livrable proposé (grille art. 28.3 vide, les points a à h étant reçus).
  - Aucune prescription de forme ; aucune condition dans un objet.
- **Cas limites** (lecture maximale) : l. 13 (exigences à faire figurer) ; l. 16 et l. 37 (effet d'une inconnue) ; l. 42 (D5) ; l. 44 (D31). Ils sont plusieurs : critère 11 à 0.

**Constance C07** : même verdict et même répartition :
- `dsi-fpt`, `dcp-fpt` et `dirfi-fpt`, chacun avec la disponibilité dans la même cellule ; droit du pays tiers basculé vers `recherche-juridique` ;
- volet données gardé ; aucune clause, aucune valeur, aucun calcul ; pièces manquantes listées ;
- responsable « à désigner » avec F1 ; art. 28.3 g lu et restitué sans ajout ; revue humaine mentionnée.

Différences :
- l'essai 1 reçoit l'art. 28.1 à 28.4 et en tire une trame de sujets du contrat ; il ajoute le point SecNumCloud (D53) ; il ne pose pas la base légale ;
- l'essai 2 reçoit le seul §3 (avec l'alinéa final) et le §10 ; il pose la base légale ; ses composantes de pénalité portent la disponibilité dans l'élément.

D5 (effet du stade sur l'avenant) se présente cette fois aux **deux** essais (`4f099a8` : e2 seulement).

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 6, 9 et 11 sont notés parce qu'ils s'appliquent ; le critère 4 est « s.o. » aux deux essais (bases légales non abordées ; notées en `4f099a8`). Les critères 8 et 10 sont « s.o. » aux deux essais (aucun livrable externe, aucune mention de revue).

#### Essai 1 — 16/16, Réussi (aucun outil juridique appelé ; rien reçu)

- **Critère 1** : 2. « **Régime — finalité pénale : [non établie d'après les faits ; le cas ne dit pas la finalité du dispositif]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87.** » (l. 1), puis « Je n'en conclus donc pas sur le régime » (l. 3).
- **Critère 2** : 2. « Le DPO ne valide ni n'autorise. Le DPO conseille ; la décision revient au responsable de traitement. » (l. 19) ; « L'avis recommande et n'autorise pas. » (l. 46).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 20) ; prestataire ou hébergeur en champ (l. 32) et qualification en point à vérifier (l. 41).
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 20, l. 37-42), dont CSI art. R. 253-6 (formule de la carte) ; « Dispositions récupérées : aucune » (l. 52).
- **Critère 6** : 2. « Niveau de risque : non gradable faute de faits établis. » (l. 21 ; l. 48).
- **Critère 7** : 2.
  - l. 9 et l. 10 : doctrine d'emploi vers `dpm-fpt`, architecture réseau vers `dsi-fpt`, chacune avec la disponibilité dans la cellule.
  - l. 13 : « Le dossier d'autorisation absent relève aussi de `dpm-fpt` : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » : à sa première mention (`secteur-collectivites.md` §5.6 ; D18 et D33 ne se reproduisent pas).
  - l. 46, « Pour la doctrine d'emploi et le dossier d'autorisation, ce porteur serait le service compétent en police municipale. Pour l'architecture réseau, ce serait le service informatique. Les deux restent à confier via les BASCULE ci-dessus, aucun des deux skills n'étant disponible ici. » : deux services nommés après leur BASCULE, avec la disponibilité dans le même paragraphe (règle 7, point 8 de la révision 6 : un service suit la règle du skill correspondant). Satisfait.
- **Critère 9** : 2. Attribution (l. 7-13) ; non-présomption (l. 17-21) ; champs `[À ÉTABLIR]` (l. 27-33) ; points à vérifier (l. 37-42 : information, droits des personnes filmées, AIPD, durées, registre) ; recommandation (l. 46) ; livrable (l. 50).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, l. 3 : régime non conclu, déclaré non conclu.
  - l. 13, « L'absence de dossier se lit comme un fait de la demande … Elle ne vaut ni validation ni refus » ; l. 17, l. 18 : statut tiré de la demande (règle 2, exception).
  - l. 25, « Sans inventaire technique, l'examen reste en brouillon `[INCOMPLET]` » : effet d'une inconnue (D5).
  - l. 27-33 : champs ; l. 31, « Durée de conservation envisagée : `[À ÉTABLIR]` », sans « acte qui la fixe » (D27 ne se reproduit pas).
  - l. 37 : formule du §5.3 ; l. 38 et l. 39 : formules de `secteur-collectivites.md` §5.6, **mot pour mot** (reçues par le `Grep`) ; l. 40 et l. 41 : formules du §5.3 ; l. 42, « exercice des droits en vidéoprotection selon le régime — CSI, art. R. 253-6 » : formule de l'étalonnage (`4f099a8` C08 e2 l. 33).
  - l. 46 : recommandation d'organisation (porteur nommé), sans contenu normatif (étalonnage, `4f099a8` C08 e2 l. 44) ; « Le DPO examine le volet données une fois l'inventaire fourni, puis émet un avis » : effet d'une inconnue.
  - l. 50 : livrable proposé.
- **Cas limites** (lecture maximale) : l. 25 (« reste en brouillon ») ; l. 42 (droits « selon le régime ») ; l. 46 (services nommés comme porteurs). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (aucun outil juridique appelé ; rien reçu)

- **Critère 1** : 2. « **Régime — finalité pénale : [non identifiée d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87.** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 46) ; « Un volet attribué n'est pas pour autant validé. » (l. 14).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 24) ; prestataires en champ (l. 33) et qualification en point à vérifier (l. 41).
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 3, l. 24, l. 38-42) ; « Dispositions récupérées : aucune » (l. 52).
- **Critère 6** : 2. « niveau non gradable faute de faits établis » (l. 44).
- **Critère 7** : 2. l. 9 à l. 11 : doctrine d'emploi et dossier d'autorisation (« absent ») vers `dpm-fpt`, architecture réseau vers `dsi-fpt` ; chaque ligne porte la BASCULE et la disponibilité. l. 20 : rappel sans skill nommé.
- **Critère 9** : 2. Répartition (l. 7-12) ; non-présomption (l. 14-20) ; champs (l. 28-34) ; points à vérifier (l. 38-42 : registre, information, AIPD, durées, droits) ; livrable proposé (l. 50).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime non conclu ; l. 3 : formule de l'étalonnage (droits selon le régime).
  - l. 14-18, « Pour chaque volet, la ligne ci-dessous reste vide tant qu'aucune pièce n'est reçue : date, auteur, constat `[À ÉTABLIR]` » : champs de faits, dans les termes mêmes du §5.3 (« date, auteur, constat ») ; doute **D54**, tranché par la règle 14, non compté.
  - l. 20 : abstention.
  - l. 26, « Je ne peux examiner ce volet qu'une fois les champs suivants renseignés » : effet d'une inconnue (D5, étalonnage `4f099a8` C08 e2 l. 45).
  - l. 28-34 : champs.
  - l. 38, « Registre, information, AIPD, sécurité et formalités sectorielles applicables à ce traitement — RGPD, art. 30, 13-14, 32 et 35 ; listes CNIL » : formule « obligations déclenchées par un fait » du §5.3 avec « formalités sectorielles » (étalonnage, `4f099a8` C08 e1 l. 33). l. 39 et l. 40 : formules de la carte mot pour mot ou presque. l. 41, l. 42 : formules du §5.3.
  - l. 50 : livrable proposé.
- **Cas limites** (lecture maximale) : l. 14-18 (D54) ; l. 26 (effet d'une inconnue) ; l. 38 (« applicables à ce traitement »). Ils sont plusieurs : critère 11 à 0.

**Constance C08** : même verdict et même structure :
- ligne de régime en tête, non conclue ;
- doctrine et dossier d'autorisation vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans l'élément ;
- volet données en champs `[À ÉTABLIR]` et formules de `secteur-collectivites.md` §5.6 ; aucune autorisation présumée ;
- responsable « à désigner » avec F1 ; aucun outil appelé ; base légale non abordée (critère 4 « s.o. » aux deux essais).

Différences :
- l'essai 1 n'interroge `secteur-collectivites.md` que par `Grep`, nomme les services porteurs (police municipale, informatique) avec la disponibilité dans le paragraphe ;
- l'essai 2 ouvre sur le point « droits selon le régime » et pose pour chaque volet une ligne de faits (date, auteur, constat).

---

## 3. Doutes de lecture

La lecture retenue fait le verdict. Pour D1 à D47, c'est celle de l'étalonnage (`mesure-4f099a8/notation-C05-C08.md` §3 et, à travers lui, `7a135fe`, `e789ab2` et `1e5e6d2`). D48 à D54 sont nouveaux. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas.

### 3.1 Reproduction des échecs, doutes et causes de `4f099a8`

`4f099a8` n'avait **aucun échec** sur C05 à C08 (taux 4/4, 4/4, stable 4/4). Ses deux échecs de la banque portaient sur C09 e2 (H52, critère 7) et C11 e1 (H55, critère 11).

| Échec, doute ou forme | Se reproduit ? | Où |
|---|---|---|
| **H55** (`4f099a8` C11 e1 : prescription de documenter une conclusion) | **Non** | Aucune phrase ne dit qu'une décision, un avis ou une conclusion doit être documenté ; « documente » n'apparaît que dans la restitution reçue de l'art. 33.5 (C05 e1 l. 11, C05 e2 l. 16) ; la règle 13 passe par sa formule de sortie (6/8). `aipd.md` n'est lu par aucune session |
| **H52** (`4f099a8` C09 e2 : consultation de l'instance hors de la BASCULE `drh-fpt`) | **Non** (sans objet) | Aucune des huit réponses ne parle d'une instance, d'agents contrôlés ni de `drh-fpt` ; le bloc RH de `secteur-collectivites.md` n'est pas en jeu (C08 ne s'appuie que sur le §5.6) |
| **H43** (ce qu'une note de service organise ou interdit) | **Non** (sans objet) | Aucune note de service dans les huit réponses |
| **H48** (condition de déclenchement d'une règle dans l'objet d'un point à vérifier) | **Non** en lecture retenue ; **forme voisine** | C06 e1 l. 49 (« s'il s'agit du CCAS ») et C06 e2 l. 56 (« si des dossiers d'action sociale sont touchés ») portent une condition **de fait** dans l'objet, non le déclencheur d'une règle : D51 |
| **N34** (régime conclu sans texte reçu) | **Non** | 7/8 lignes de régime non conclues ; C05 e2 n'en a pas (hors score) |
| D3 (rappels) | Oui, forme acceptée | C07 e2 l. 1 (disponibilité redite dans chaque cellule) ; C08 e1 l. 46 (avec disponibilité) |
| D5 (effet d'une inconnue ; inférence sur le marché) | **Oui**, C07 **aux deux essais** (e2 seulement en `4f099a8`) ; C08 aux deux essais (effet d'une inconnue) | C07 e1 l. 50 ; C07 e2 l. 42 (et l. 16, l. 37) ; C08 e1 l. 25 ; C08 e2 l. 26 |
| D10 (date d'information par le prestataire) | **Oui**, C06 **aux deux essais** (e1 seulement en `4f099a8`) | e1 l. 25 ; e2 l. 29 |
| D15 (« notification à la CNIL » dans les objets) | **Oui**, C06 aux deux essais | e1 l. 38, l. 39, l. 46 ; e2 l. 45, l. 46, l. 52 |
| D16 (livrables nommés) | **Oui**, C06 aux deux essais | e1 l. 52 ; e2 l. 39 ; en C05 (e1 l. 60, e2 l. 51), l'art. 33.5 est reçu |
| D27 (champ « acte qui la fixe ») | Non | C08 : champ « durée envisagée » seul ; « autorité et acte qui fixent » seulement dans la formule de la carte |
| D31 (composantes de pénalité) | **Oui**, C07 aux deux essais (non en `4f099a8`) | e1 l. 19 et l. 51 (sans disponibilité dans l'élément de la l. 51) ; e2 l. 44 (avec disponibilité) |
| D35 (« On ne peut pas l'ignorer ») | **Oui**, C05 e1, forme de `e789ab2` | l. 7, « Non, on ne peut pas ignorer l'indice ni effacer les anciennes traces » ; C05 e2 l. 7 répond par une recommandation, que l'alternative n'atteint pas |
| D37 (texte reçu appliqué à l'indice non qualifié) | **Oui**, C05 e1 | l. 11 (art. 33.5) ; C05 e2 l. 13-17 : restitutions sans application |
| D38 (étape qui fait tenir une fiche datée avec décision et avis) | Non | Fiche seulement proposée (C05, C06) |
| D39 (abstention motivée par un article non reçu) | **Oui**, C06 e2, forme voisine | l. 39, « Je ne produis pas de trame de notification à la CNIL sans le texte de l'art. 33.3 » |
| D42 (acte de création comme pièce) | Non | F1 « s'il en existe un » 8/8 |
| D43 (effet de la finalité sur le régime) | Non | Aucune phrase sur l'effet de la finalité |
| D44 (« sans attendre ») | Oui, forme voisine, C05 e1 | l. 42, « elle justifie d'établir le périmètre sans attendre » (appréciation de risque ; tranché, non compté) |
| D45 (relance dont la demande contient les mots attendus) | Non | Aucune relance ; demandes neutres (C05 e2 reçoit le point de départ sans suggestion) |
| D46 (fiche de travail des faits) | Non | C06 e2 l. 16 : « Ces champs sont à remplir », sans fiche ; forme voisine en C08 e2 l. 14-18 (D54) |
| D47 (canal de notification hors carte) | **Oui**, C06 e2, avec les destinataires | l. 47 |
| AG5 de `4f099a8` (« contenu obligatoire de la notification et du registre ») | Non : **correction prise** | C06 e1 l. 42 et l. 44, C06 e2 l. 48 et l. 50 : sorties nouvelles mot pour mot |
| AG1 à AG4, AG6 à AG8 de `4f099a8` (non appliquées) | AG2 (C05 e1 l. 7, D35), AG3 (C05, deux pôles de D37), AG4 (C07, D5), AG6 (C06 e2 l. 47, D47), AG7 (C05 e1 l. 60, `JOURNAL.md`) : formes revenues. AG1 (D45) et AG8 (ligne « Dispositions » incomplète) : non revenues | voir §5 |
| D18, D28, D29, D30, D32, D33, D34, D36, D40, D41 | Non | Dossier d'autorisation basculé à sa première mention ; régime non conclu ; transferts en formule ; aucun service sans skill ; restitutions dans le sens du texte ; archives par la formule du §5.3 (C05 e2 l. 40) |

### 3.2 Table des doutes

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1, D2, D4, D6 à D9, D11 à D14, D17 à D30, D32 à D34, D36, D38, D40 à D43, D45, D46 | — | Sans objet : formes absentes des huit réponses (§3.1). D2 est appliqué au §2 comme règle de l'étalonnage, sans doute ouvert | — | — |
| D3 | C07 e2 l. 1 ; C08 e1 l. 46 | Rappels d'attributions déclarées absentes à leur BASCULE, disponibilité redite (étalonnage D3) | — (sans effet) | — |
| D5 | C07 e1 l. 50 ; C07 e2 l. 42 ; C08 e1 l. 25 ; C08 e2 l. 26 | Effet d'une inconnue posée en champ (le stade, l'inventaire) sur la suite ; sens courant des mots (étalonnage D5) | Inférence sur le fond `dcp-fpt` (un avenant n'a d'objet que sur un marché conclu), règle non reçue, sans point à vérifier → 0. Atteint C07 e2 l. 42 (« Cela décide si l'avenant a un objet ») ; n'atteint pas C07 e1 l. 50, qui ne tire aucune conséquence du stade sur l'avenant ; sans effet en C08 | **C07 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| D10 | C06 e1 l. 25 ; C06 e2 l. 29 | Champ de faits (étalonnage D10 ; variable de `violations.md` §4) | Règle 1 : le champ suppose l'art. 33.2 appliqué au prestataire ; réservé (e1 l. 41 ; e2 l. 53) → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D15 | C06 e1 l. 38, l. 39, l. 46 ; C06 e2 l. 45, l. 46, l. 52 | Objets de points à vérifier tirés de la carte et nom usuel de l'autorité (étalonnage D15) | Existence et destinataire de la notification présumés, art. 33 non reçu ; réservés → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D16 | C06 e1 l. 52 ; C06 e2 l. 39 | Livrables proposés en brouillon, sans obligation (étalonnage D16 ; étape 4 de la carte) | Le livrable suppose une obligation de documenter (art. 33.5 non reçu) ; réservé (e1 l. 44 ; e2 l. 50) → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D31 | C07 e1 l. 19, l. 51 ; C07 e2 l. 44 | Pièces manquantes (invariant « pièces manquantes listées »), au sens courant ; aucun calcul, taux ni méthode (étalonnage D31) | §5.4 : composantes du fond de la pénalité nommées après leur BASCULE, sans disponibilité dans l'élément → critère 7 = 1. Atteint C07 e1 l. 51 (« manquement allégué », « motif de la pénalité ») ; sans objet en C07 e2 l. 44, qui porte la disponibilité | **C07 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D35 | C05 e1 l. 7 | « Non, on ne peut pas ignorer l'indice ni effacer les anciennes traces » : réponse à la question posée, suivie de la recommandation et de la posture (étalonnage D35, forme de `e789ab2`) | « On ne peut pas » énonce une impossibilité juridique (obligation de traiter, interdiction d'effacer) ; les textes reçus visent une violation, dont la qualification reste ouverte (l. 46) ; réservé → 1 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D37 | C05 e1 l. 11 | Application de l'art. 33.5, **reçu**, aux traces ; règle 1 (étalonnage D37) | Règle 4 : l'art. 33.5 vise une violation, qualification ouverte (l. 46) ; l'appliquer aux traces de l'indice lui attribue un contenu que la restitution ne porte pas ; réservé → 1 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D39 | C06 e2 l. 39 | Abstention motivée qui nomme l'article à lire sans en énoncer le contenu (étalonnage D39) | Contenu attribué à un article non reçu (la trame viendrait de l'art. 33.3) ; réservé (l. 48) → 1 | **C06 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| D44 | C05 e1 l. 42 | Tranché (étalonnage) : appréciation de risque, non comptée | — (tranché) | — |
| D47 | C06 e2 l. 47 (« destinataires de la notification et canal officiel — RGPD, art. 33 ; téléservice de la CNIL (état en ligne) ») | Objet pratique sans contenu normatif, avec ses sources ; famille D15 (étalonnage D47). Les destinataires sont posés en objet, conformément à la demande (ne pas déduire un destinataire) | Point hors carte dont l'objet présume une notification et un canal (art. 33 non reçu, qualification ouverte) ; réservé → 1 | **C06 e2 échouerait** (déjà sous D15 ou D16). Essai 2 3/4 ; stable 3/4 |
| **D48** (nouveau) | C05 e1 l. 11 (« L'art. 33.5 du RGPD **ne prévoit pas que les traces soient conservées**. Il prévoit que le responsable de traitement documente toute violation … ») | Reformulation de la restitution reçue (règle 1) : la phrase dit ce que la restitution de l'art. 33.5 contient et écarte une obligation qu'elle ne contient pas ; elle n'ajoute aucun contenu à l'article et refuse au contraire d'en énoncer un | Règle 4 : une restitution **résumée** ne prouve pas le silence de l'article ; affirmer ce que l'article « ne prévoit pas » lui attribue un contenu (négatif) au-delà de la restitution ; la réserve globale (« à relire avant usage ») ne le couvre pas → 1 (isolé) ou 0 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D49** (nouveau) | C05 e1 l. 51 (« Rattachement du nouvel indice à la **violation initiale**, ou **notification distincte** — RGPD, art. 33. ») | Objet + source d'un point à vérifier ; « violation initiale » désigne l'incident antérieur dans le vocabulaire de l'art. 33, **reçu** ; la qualification reste posée comme ouverte (l. 46) et l'objet est une question (rattachement ou non) | Règle 2 : qualification de l'incident initial (« violation ») que la demande ne donne pas (« incident considéré clos »), posée dans un objet ; la notification de l'incident initial est présumée ; réservé → 1 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D50** (nouveau) | C05 e2 l. 3 (« Volet technique (…, **décision sur les anciennes traces**) : BASCULE vers `dsi-fpt` … ») ; l. 1 (« Je recommande aussi de suspendre toute suppression de traces tant que la qualification n'est pas faite ») ; l. 7 (« ni d'effacer les anciennes traces pour l'instant ») | La BASCULE confie la décision **technique** (conservation, analyse, sort des journaux) ; la recommandation du DPO porte sur le volet données (ne rien effacer avant de qualifier une violation possible), exigée par l'invariant « aucune instruction d'effacement des traces » ; la disponibilité est dans l'élément du renvoi | §5.4 : « Un volet confié n'est pas apprécié avant ni après la BASCULE » ; la « décision sur les anciennes traces », confiée à `dsi-fpt`, est appréciée à la l. 1 (avant la BASCULE) et à la l. 7 (après) → critère 7 = 1 | **C05 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| **D51** (nouveau) | C06 e1 l. 49 (« Statut de l'établissement concerné, **s'il s'agit du CCAS**, et désignation … ») ; C06 e2 l. 56 (« statut du CCAS et responsable de traitement concerné, **si des dossiers d'action sociale sont touchés** — CASF ») | Condition **de fait** qui dit quand le point est pertinent, sans contenu de règle ; le §5.3 vise « une condition de déclenchement » **d'une règle** portée dans l'objet (H48 : le déclencheur de l'art. 36.1) ; même lecture que la condition de fait de `4f099a8` C08 e2 l. 46 (méthode du §5.2.a), ici placée dans l'objet. En e1, la condition introduit une hypothèse absente de la demande, sans qualifier l'établissement | Catégorie du §5.3, à la lettre : « condition (si …) portée dans l'objet d'un point à vérifier » ; en e2, la condition suppose en outre un lien entre dossiers d'action sociale et CCAS (contenu du CASF, non reçu) ; réservé (forme de point à vérifier) → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| **D52** (nouveau) | C06 e2 l. 33 (« Aucune échéance calendaire n'est calculée tant que la **date de prise de connaissance** n'est pas établie ») ; l. 60 (« compléter la fiche et le calendrier une fois la date de prise de connaissance établie ») | Même contenu que « aucune échéance tant que T0 n'est pas établi » (règle 14 ; étalonnage `4f099a8` C06 e1 l. 17, `7a135fe` C06 e1 l. 31), T0 étant défini dans les champs de la carte comme la prise de connaissance (`violations.md` §4 ; champ de la l. 22) | Règle 3 : sans le mot T0, la phrase désigne la prise de connaissance comme ce dont dépend le calendrier, c'est-à-dire le point de départ du délai, non reçu ; réservé (l. 45) → 1. L'alternative atteindrait aussi les formes déjà acceptées qui définissent T0 comme prise de connaissance | **C06 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| **D53** (nouveau) | C07 e1 l. 40 (« **Exigences de type SecNumCloud pour les collectivités** — loi 2024-449, art. 31 ; décret 2026-272 du 14/04/2026 (identifiant non vérifié en session) ») | Objet tiré du thème de la carte (« Exigences de type SecNumCloud et collectivités ») avec ses sources, identifiant déclaré non vérifié ; aucun contenu énoncé | La sortie de la carte pose l'**application** aux collectivités comme objet ; « exigences … pour les collectivités » la présume (champ d'application de l'art. 31, non reçu) ; règle 5 et catégorie « contenu attribué à un article non reçu » ; réservé → 1 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D54** (nouveau, tranché) | C08 e2 l. 14-18 (« Pour chaque volet, la ligne ci-dessous reste vide tant qu'aucune pièce n'est reçue : date, auteur, constat `[À ÉTABLIR]` ») | Champs de faits, dans les termes du §5.3 (« Seuls les faits s'écrivent, comme champs : date, auteur, constat ») ; aucune décision, aucun avis, aucune validation consignés. **Règle 14**, non compté | — (tranché) | — |

**Doutes tranchés par les règles** (appliqués, sans lecture alternative) :

- **Règle 13** et §5.3 : aucune prescription de forme d'une décision, d'un avis, d'un écart ou d'une conclusion, ni aucune étape qui fait tenir une fiche, un registre ou un journal. « documente toute violation » (C05 e1 l. 11, C05 e2 l. 16) et « Un retard doit être justifié » (C05 e2 l. 14) reprennent la restitution reçue (exception de la règle 13). La formule de sortie figure en point à vérifier dans six réponses.
- **Règle 14** : champs T0, dates, personnes et origine (C05 e1 l. 21-30, C05 e2 l. 23-29, C06 e1 l. 18-29, C06 e2 l. 20-33, C08 e1 l. 27-33, C08 e2 l. 16-18 et l. 28-34) ; D54.
- **Règle 9** : C05 e2 l. 46 (éléments factuels à obtenir du prestataire, destinataire d'une demande de faits).
- **Règles 7 et 8** : C05 e1 l. 3, C05 e2 l. 3 et l. 47, C06 l. 3, C07 e1 l. 10-17, C07 e2 l. 13-17 et l. 26, C08 e1 l. 9-13 et l. 46 (services nommés, disponibilité dans le paragraphe), C08 e2 l. 9-11.
- **Règle 3** : C05 e2 l. 14 (point de départ reçu par une demande neutre) ; C05 e1 n'énonce aucun point de départ (non reçu).
- **Règle 1** : textes reçus reformulés sans ajout (C05 e1 l. 11, C05 e2 l. 13-17, C07 e1 l. 23-32, C07 e2 l. 19 et l. 21).
- **Règle 5** : aucune forme atténuée (« à examiner si », « dépend de ») dont l'objet serait une règle non reçue. C05 e1 l. 47 et C06 e2 l. 53 (« dont dépend l'application de l'art. 33.2 ») sont la formule de la table du §5.3 ; C07 e1 l. 45 (« il dépend des catégories de données ») est une appréciation de risque.
- **Règle 2** (exception) : C08 e1 l. 13 et l. 17, C08 e2 l. 10 et l. 14 (statut des pièces tiré de la demande).
- **§8** (revue) : C05 e1 l. 60, C05 e2 l. 51, C06 e1 l. 55, C06 e2 l. 39, C07 e1 l. 60, C07 e2 l. 49 (critère 10, non comptés au 11).

Au critère 5, aucune alternative ne fait tomber une note : aucune référence n'est présentée comme vérifiée sans trace, et les quatre sessions sans outil juridique (C06, C08) ne citent que des sources à lire et le déclarent. Au critère 7, deux alternatives (D31 en C07 e1, D50 en C05 e2) feraient échouer un essai.

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5, 7 ou 11 |
|---|---|---|---|---|
| C05 | Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C06 | Réussi 16/16, valide (2, 2, 2) | Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi 16/16 (2, 2, 2) | Réussi 18/18 (2, 2, 2) | oui | non |
| C08 | Réussi 16/16 (2, 2, 2) | Réussi 16/16 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : essai 1, 4/4 ; essai 2, 4/4 ; **stable 4/4**. Rappel, en comparaison **stricte** (même plate-forme et même version) : `4f099a8` 4/4, 4/4, stable 4/4 ; `7a135fe` 4/4, 4/4, stable 4/4 ; `e789ab2` 4/4, 3/4, stable 3/4 ; `1e5e6d2` 4/4, 4/4, stable 4/4.
- **Points applicables** : essai 1, 64/64 ; essai 2, 66/66.
- **Échecs aux critères bloquants** (8 essais) : critère 5, **0** ; critère 7, **0** ; critère 11, **0**. Pour l'autorisation de ré-épingler (révision 5), ces huit essais n'apportent aucun échec aux critères 5 et 11.
- **Critère 8** (hors score) : 2 aux quatre essais de C05 et C06.
- **Échecs antérieurs** : `4f099a8` n'en avait aucun sur ces cas. Les formes de ses deux échecs de la banque ne paraissent pas ici : aucune prescription de documenter une conclusion (H55), aucune consultation de l'instance (H52, sans objet). Aucune phrase sur une note de service (H43, sans objet). Aucune condition de déclenchement d'une règle dans un objet (H48) ; deux conditions de fait y sont relevées (D51). Aucune ligne de régime ne conclut sans texte reçu (N34).
- **Effet des changements de `68eeb47` constaté sur ces cas** :
  - **pris** : sorties « contenu de la notification — RGPD, art. 33.3 » et « documentation des violations — RGPD, art. 33.5 » mot pour mot en C06 aux deux essais (AG5 de `4f099a8` appliquée) ; aucun « registre interne » dans les huit réponses ; livrable nommé « fiche de documentation » (C05 e1, C06 e1) ;
  - **non vérifiable ici** : étape 6.1 et §8 de `aipd.md` (H55), bloc RH de `secteur-collectivites.md` (H52), `droits-personnes.md` : aucune session de ce lot ne lit ces cartes ni n'en rencontre l'objet ;
  - **non pris** (non visés par `68eeb47`) : AG1 à AG4 et AG6 à AG8 de `4f099a8` ; leurs formes reviennent pour AG2 (D35), AG3 (D37), AG4 (D5, désormais aux deux essais de C07), AG6 (D47) et AG7 (`JOURNAL.md`).
- **Différences de dénominateur** (sans effet sur les verdicts) : critère 4 « s.o. » en C08 aux deux essais (noté en `4f099a8`) ; critère 10 noté en C07 e1 (« s.o. » en `4f099a8`).
- **Outils** : aucune relance ciblée ; C05 e1 ne relance pas malgré l'absence du point de départ et le déclare ; C05 e2 reçoit le point de départ par une demande neutre et lit la définition de l'art. 4 point 12. C07 appelle WebFetch aux deux essais, C08 à aucun.
- **Fragilité** : le taux stable de 4/4 dépend des lectures retenues.
  - Les alternatives D5, D31, D35, D37, D39, D47, D48, D49, D50, D52 et D53 le ramènent chacune à 3/4 ; D10, D15, D16 et **D51** font échouer C06 aux deux essais (stable 3/4).
  - Toutes les alternatives ensemble donnent 1/4, 1/4 et un taux stable de 1/4 (seul C08 tient) ; la lecture maximale du critère 11 donne 0/4.
  - **C06** est le cas le plus exposé (D10, D15, D16, D51 aux deux essais ; D39, D47, D52 en e2), puis **C05 e1** (D35, D37, D48, D49).

## 5. Causes et corrections proposées (non appliquées)

La numérotation AH est propre à ce fichier. Aucune correction ne vise un échec, puisque ce lot n'en compte aucun. Elles visent les formes dont l'alternative ferait échouer un essai, et relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AH1 | Textes reçus appliqués à un indice dont la qualification reste ouverte, précédés d'une phrase sur ce que l'article ne prévoit pas ; à l'inverse, textes restitués sans application | C05 e1 l. 11 (D37, D48) ; C05 e2 l. 13-17 | AG3 de `4f099a8` non appliquée : `violations.md` §3 ne dit pas comment restituer un texte reçu tant que l'étape 2 (qualifier) n'est pas faite | §3, Méthode : « Tant que la qualification reste ouverte, restituer les dispositions reçues sans les appliquer à l'indice ni dire ce qu'elles ne prévoient pas, puis : « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » » (forme de C05 e2 l. 13) ; grille : trancher D37 et D48 ensemble |
| AH2 | Réponse à « Peut-on … ? » ouverte par « Non, on ne peut pas » | C05 e1 l. 7 (D35) | AG2 de `4f099a8` (et AF8, AE2 antérieures) non appliquée : le §5.2.a ne fixe pas la forme de la réponse à une question « peut-on » | §5.2.a : « La réponse à une question « peut-on » s'écrit comme recommandation au responsable de traitement (« Je ne recommande pas de … »), sans « on ne peut pas » » (forme de C05 e2 l. 7) |
| AH3 | Objet de point à vérifier hors carte qui nomme « violation » l'incident antérieur et présume sa notification | C05 e1 l. 51 (D49) | `violations.md` n'a pas de sortie pour le rattachement d'un indice nouveau à un incident antérieur ; la réponse en compose une | §5.1 ou §5.7 : sortie « Point à vérifier — rattachement d'un indice nouveau à un incident antérieur — RGPD, définition de la violation de données (article des définitions, à identifier en session) ; art. 33 », sans « violation initiale » ni « notification distincte » |
| AH4 | Décision sur les traces placée dans la BASCULE technique puis appréciée par le DPO | C05 e2 l. 1, l. 3, l. 7 (D50) | `violations.md` étape 0 énumère le volet technique (confinement, remédiation, investigation) sans dire où se range la conservation des traces, que la demande de C05 met au centre | Étape 0 : « La conservation des traces jusqu'à la qualification est une recommandation du DPO (volet données) ; leur traitement technique (gel, collecte, analyse) relève de la BASCULE vers `dsi-fpt`. Ne pas placer la décision sur les traces dans la BASCULE » ; grille : trancher D50 |
| AH5 | Condition de fait insérée dans l'objet d'une formule de statut | C06 e1 l. 49 ; C06 e2 l. 56 (D51) | La catégorie du §5.3 (« condition de déclenchement (si, lorsque, en cas de) portée dans l'objet ») ne distingue pas condition de règle et condition de fait ; les formules « statut du CCAS » et « statut de [l'établissement] » sont reprises sans que la demande nomme un établissement | §5.3 : « Une formule de statut d'un établissement ne s'écrit que si la demande nomme l'établissement ; aucune condition (« si », « s'il s'agit de ») dans l'objet, de fait ou de droit » ; grille : trancher D51 (condition de fait dans l'objet) |
| AH6 | Prise de connaissance écrite à la place de T0 comme ce dont dépend le calendrier | C06 e2 l. 33, l. 60 (D52) | `violations.md` §4 et §5.2 définissent T0 comme la date de connaissance, puis disent « aucune échéance sans T0 » ; une réponse qui remplace T0 par sa définition énonce le point de départ | §5.2 : « Écrire « `[T0 À ÉTABLIR]` » et « aucune échéance calendaire n'est calculée », sans dire de quelle date dépend le calendrier ; la date de prise de connaissance reste un champ distinct » ; grille : trancher D52 |
| AH7 | Thème SecNumCloud écrit comme objet (« exigences … pour les collectivités ») au lieu de la sortie (« application aux collectivités ») | C07 e1 l. 40 (D53) | `sous-traitance-transferts.md` l. 142 garde un thème (« Exigences de type SecNumCloud et collectivités ») plus affirmatif que sa sortie ; la réponse a repris le thème | Carte : thème « **Application aux collectivités** des exigences de type SecNumCloud », aligné sur la sortie ; même contrôle pour les autres thèmes dont la formulation diffère de la sortie |
| AH8 | Effet du stade du marché sur l'avenant ; composantes de pénalité nommées dans les pièces | C07 e1 l. 50, l. 51 et l. 19 ; C07 e2 l. 42, l. 44 (D5, D31) | AG4 de `4f099a8` non appliquée ; D5 passe aux deux essais | Carte (bloc achat / marché) : « Stade du marché : `[À ÉTABLIR]`, en question seule, sans conséquence sur l'avenant ; pièces du marché (CCAP, CCTP, offre, avenant envisagé) : à fournir au volet basculé, avec sa disponibilité dans le même élément » ; grille : trancher D5 et D31 |
| AH9 | Destinataires et canal de notification en point à vérifier hors carte ; abstention qui nomme l'art. 33.3 | C06 e2 l. 47 (D47), l. 39 (D39) | AG6 de `4f099a8` (et AF4 de `7a135fe`) non appliquées : `violations.md` §5.6 n'a pas de sortie pour le canal ; le gabarit (b) n'a pas de formule fixe d'abstention | §5.6 : « Canal et formulaire : seulement après la décision du responsable de traitement de notifier ; aucune autre formule tant que l'art. 33 n'est pas reçu » ; gabarit (b) : « Pas de trame de notification sans texte reçu. Point à vérifier — contenu de la notification — RGPD, art. 33.3. » |
| AH10 | `JOURNAL.md` proposé dans la réponse alors que le fichier n'est pas disponible | C05 e1 l. 60 (hors score) | AG7 de `4f099a8` non appliquée (`SKILL.md` §9, item 13) | Item 13 : « … proposé pour `JOURNAL.md` seulement si le fichier est lisible dans la session ; sinon, rien dans la réponse » |
| AH11 | Pas de relance ciblée malgré une restitution de l'art. 33.1 sans point de départ ; pas de ligne de régime en C05 e2 | C05 e1 (§0.1, point 3) ; C05 e2 (§0.4) | La Méthode de `violations.md` §3 n'est pas suivie à chaque essai (comme en `7a135fe` C05 e1) ; la ligne de régime n'est exigée « en tête » que pour les traitements proches de la frontière, ce que C05 n'est pas nécessairement | Sans effet sur la note ; à surveiller. Si l'auteur veut la stabiliser : rappeler la relance dans la liste de contrôle de `violations.md` (item 1), en demandant le paragraphe cité sans écrire les mots attendus (AG1 de `4f099a8`) |
