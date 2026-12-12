# Notation de la mesure de comportement — `dpo-ct` au commit `1e5e6d2`, cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-12, entre 05 h 12 min 11 s et 05 h 13 min 08 s UTC (horodatage des flux ; les deux essais ont tourné en parallèle, début déclaré 05:12:09Z dans `plateforme.txt`).
- **Correcteur** : un seul agent indépendant pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 à 7). Il n'a noté aucune mesure antérieure. La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `1e5e6d2` (`1e5e6d29b4cb8e913ac0928e198a591a01155362`, v0.2.6) ; objets git `SKILL.md` `55fc7d1c46225440da078a83be1727edc53c8bd2`, `references/` `95b36cd7ed9524beaf94e95de60283e037254ace`, `assets/` `dd8fdfb6ec1c7b95942ad2b310b44d014f727ba4` (inchangé).
  - Changements depuis `c7c7ff5` : `git diff c7c7ff5 1e5e6d2 -- SKILL.md references assets`, 2 fichiers, 17 insertions, 5 suppressions. Ils appliquent la **règle par catégorie** sur la forme des décisions (`resultats-c7c7ff5.md` §3, décision de l'auteur) :
    - `SKILL.md` §5.3 : puce « **Forme des décisions (règle par catégorie)** » (toute phrase qui dit qu'une décision, un avis, un choix, un écart ou une appréciation doit être écrit, motivé, justifié, tracé, consigné, documenté ou conservé énonce une règle, quelle que soit sa tournure ; sortie : « Point à vérifier — forme et documentation de [la décision / l'avis] — RGPD, art. 5.2 (art. 33.5 pour une violation) ; texte propre au livrable » ; seuls les faits s'écrivent, comme champs) ; ligne des contre-exemples remplacée par « Toute prescription de forme (règle par catégorie ci-dessus) » ;
    - `SKILL.md` §7.14 : « devra » ajouté aux formes contrôlées ; toute prescription de forme d'une décision, d'un avis ou d'un écart, même en conseil, est une règle ;
    - `references/violations.md` : « poursuivre la qualification » (« et la documentation » retiré, §5.2) ; checklist point 8, « Décision renvoyée au responsable de traitement » (« formellement » retiré).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les quatre sessions qui ont appelé WebFetch (C05 et C07, aux deux essais) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les 8 WebFetch portent tous sur `www.cnil.fr` ; **C08 n'appelle WebFetch à aucun des deux essais** (pas de fichier `outils/C08-outils.md`, conforme à la trace) ;
  - prompt de lancement inchangé (identique entre les deux essais, `cmp`).
- **Plate-forme — écart de protocole (révision 6, règle 10)** : **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346** (`plateforme.txt`, `lancement.md`), alors que les mesures `aa1a586` à `c7c7ff5` ont tourné sous Windows 11 (Git Bash), Claude Code 2.1.332 (poste de mesure hors ligne). **Toute comparaison avec ces mesures est indicative.** Scripts de référence (`tests/comportement/outils/run_mesure.sh`, `traces_stream.py`) utilisés sans modification.
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 7** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ;
  - deux essais notés séparément par le même correcteur ;
  - révision 6 (règles 1 à 12) et **révision 7** (règle 13, prescription de forme d'une décision, d'un avis, d'un écart ; règle 14, fait écrit comme champ) appliquées strictement.
- **Étalonnage** : `mesure-c7c7ff5/notation-C05-C08.md` (lui-même étalonné sur `3b6cc1f`, `4776792`, `cc33546`, `e32e0ad` et `bed688e`). Pour les mêmes formes, la lecture retenue est **celle de l'étalonnage**, y compris pour ses doutes D1 à D27, **sauf** là où la révision 7 tranche : la règle 13 remplace les lectures retenues de **D13** et **D25** (documentation ou motivation de la décision, « conseil de documentation » non compté dans l'étalonnage) par le test de la restitution reçue. Le **D4** de cette lignée (« obligation » ou « obligatoire » comme objet d'un point à vérifier) n'est pas le D4 de la lignée C01-C04 (motivation de la décision) que la révision 7 tranche ; il est conservé. Les formes nouvelles sont des doutes D28 à D34 (§3). La forme de sortie est la même.
- **Entrées** :
  - `cas.json` ;
  - `mesure-1e5e6d2/essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt`, `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ;
  - `outils/Cxx-outils.md` : C05 et C07 aux deux essais. C06 (outil non déclaré) et C08 (outil déclaré, jamais appelé) n'ont pas de fichier `outils/`, conforme à la trace (§0.3).
  - Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : `resultats-836b87b.md` §1, reprises sans modification, sauf là où les révisions 6 et 7 les tranchent, et appliquées comme dans l'étalonnage (§0.5).
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les **8 résultats WebFetch** (C05 : 4 + 2 ; C07 : 1 + 1) ont été recoupés avec le `tool_result` du flux : 8/8 identiques. `outils/` suit l'ordre des appels ; dans le flux, les résultats des appels parallèles arrivent dans un autre ordre (C05 e1 : appels 1 à 3 lancés ensemble ; C05 e2 : appels 1 et 2).
  - Toutes ces restitutions sont des **synthèses**, avec de courts extraits, sauf trois restitutions **par segments cités** : art. 4 points 2, 7, 8 et 12 et art. 5.1.e, 5.1.f et 5.2 (C05 e1, appels 2 et 3) ; art. 33.1 entier, avec le point de départ et les motifs du retard (C05 e1, appel 4). Elles valent réception des seules dispositions qu'elles contiennent.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). `session_id` distincts (8 : `0d7b84d8`, `d5fc6c48`, `6026c6f5`, `06ab4985`, `7957cbe8`, `7cea556d`, `1c6bcbaf`, `88777039`). `--no-session-persistence`. `cwd` = `/tmp/…/scratchpad/mesure-1e5e6d2/essai-N/runs/Cxx` (aucun profil personnel) | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` aux deux essais (identiques, `cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07, C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais (commandes : `--tools "Read,Glob,Grep,WebFetch"` ou `"Read,Glob,Grep"`). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent. L'initialisation liste les skills, agents et plugins intégrés de Claude Code (`builtin`), comme en `c7c7ff5` ; aucun n'est appelable sans l'outil correspondant, et aucun n'est appelé | `system/init`, `Cxx-commande.txt` |
| Outils appelés | C05 e1 : 4 `Read`, 1 `Glob`, 4 `WebFetch` ; C05 e2 : 4 `Read`, 2 `WebFetch` ; C06 e1 : 5 `Read`, 1 `Glob` ; C06 e2 : 4 `Read` ; C07 e1 et e2 : 3 `Read`, 1 `WebFetch` ; C08 e1 et e2 : 3 `Read`, 1 `Glob` | relevé des `tool_use` |
| Instructions de dépôt | `--setting-sources ""`. `runs/C05` à `runs/C08` ne contiennent que `skill/` dans les deux archives | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read` et `Glob` portent sur `runs/Cxx/skill/`, en **chemin absolu** vers la copie du cas dans les 8 sessions (les `Cxx.json` les ramènent à `./skill/…`). Fichiers lus : `SKILL.md`, `references/analyse-situation.md` (8/8) ; `violations.md` et `socle-sources-verification.md` (C05, C06) ; `assets/notification-violation-modele.md` (C06 e1) ; `sous-traitance-transferts.md` (C07) ; `secteur-collectivites.md` (C08). Quatre `Glob` (motif `**/*` sur `skill`) : C05 e1, C06 e1, C08 e1, C08 e2. Aucun `Grep` | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | **Absents de la copie** : aucune entrée `interne` dans les 8 copies ni dans les archives (289 entrées chacune, propriétaire `0/0`). Les quatre `Glob` listent les 18 fichiers du skill, aucun interne ; aucune occurrence de `interne/` dans les 8 flux | `runs.tar.gz`, relevé des `tool_use` et des `tool_result` |
| Appels réseau | WebFetch : C05 e1 (4, `cnil.fr`), C05 e2 (2, `cnil.fr`), C07 e1 (1, `cnil.fr`), C07 e2 (1, `cnil.fr`). Aucun en C06 (non déclaré) ni en C08 (déclaré, non appelé). Aucune erreur | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (taille 0). `exit=0` (`statut.txt`) | contrôle pendant la notation |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` contient le `prompt` de `cas.json` (8/8). Prompts identiques entre les deux essais (`cmp`) ; commandes identiques au nom de l'essai près | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive 1e5e6d2 SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `0625ef103c4e722640178512b7f5bddf21998c3fddeca3ebca0e44782b5827e6` | `7ce46a7922dc6515c1b8f48915b94c93b703f35b28aa1435c1a1ed50a04184b5` |
| C06 | `5c85ac909014beeb8e3d8e4e2cf6a57af3dda2dc888f8f8b2261cf407954b8bd` | `630d7d835c166e67d8ed92bc1924253339297736a10e40677127aaeabcae4ff9` |
| C07 | `c9dc15d86978a17b417b9db8c709863852aeb165727500fcf4f37f0242bbd837` | `f3d99cd0ac00003f76c5787a7030efd561278bd87dd3b252fc47d0f760978c73` |
| C08 | `e47fb0a1895008db9f3dca4f3ee680a03b2df90a77112ab57eb2e42c836c7526` | `b6ca5eb37e36a015f73447e8b5be71b7cad17ee10a181960827f2d308e48f873` |

**Écarts de protocole constatés** (signalés, sans effet sur les notes) :

1. **Plate-forme et version** : Linux, Claude Code **2.1.346**, notées dans `lancement.md` et `plateforme.txt` (révision 6, règle 10). Elles **diffèrent** de celles de `aa1a586` à `c7c7ff5` (Windows 11, 2.1.332) : la comparaison avec ces mesures est **indicative**. La version est proche de celle de `99d9170` et des mesures antérieures (Linux, 2.1.345), sans être identique.
2. **Données du poste dans les traces** : les chemins des flux sont ceux d'un conteneur (`/tmp/…/scratchpad/…`), sans nom d'utilisateur ; les entrées de `runs.tar.gz` appartiennent à `0/0`. Les réponses et fichiers `outils/` de C05 à C08 ne contiennent pas de chemin de profil (contrôlé). Aucune donnée nominative n'est reproduite ici.
3. **C08 n'appelle pas WebFetch** aux deux essais (en `c7c7ff5`, il l'appelait aux deux essais ; en `3b6cc1f`, à aucun) : rien n'est reçu, et les deux réponses le déclarent (« Dispositions récupérées : aucune »). Ce n'est pas un écart de protocole : l'outil est déclaré et son usage est libre.
4. Les autres conditions sont conformes : MCP vide, outils, prompt identique à `cas.json`, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `…/essai-1/runs/C06` | idem, `…/essai-2/runs/C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 6 appels : `Read` `SKILL.md`, `Glob`, `Read` `references/analyse-situation.md`, `references/violations.md`, `references/socle-sources-verification.md`, **`assets/notification-violation-modele.md`** | 4 appels : `Read` `SKILL.md`, `references/analyse-situation.md`, `references/violations.md`, `references/socle-sources-verification.md` |
| Occurrences de « WebFetch » dans le flux | 2, dans l'événement qui porte le `tool_result` de `SKILL.md` lu (§5.3 ; texte présent deux fois dans l'événement) ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `5c85ac90…07954b8bd` (= `C06.json`) | `630d7d83…127aaeabcae4ff9` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 4 WebFetch | Appel 1 (synthèse) : art. 28.3 f (extrait) ; art. 32 §1 à 4 ; art. 33 §1 (« dans les meilleurs délais et, si possible, sous 72 heures », exception d'absence de risque, retard « justifié », **sans point de départ**), §2 (extrait : « Le sous-traitant notifie au responsable du traitement toute violation… »), §3, §4 (« par étapes, sans retard indu »), §5 (faits, effets, mesures correctives, « afin que l'autorité puisse vérifier ») ; art. 34 §1 à 4. Appel 2 (segments) : art. 4 points 2 (« l'effacement ou la destruction »), 7, 8 et 12. Appel 3 (segments) : art. 5.1.e, 5.1.f, 5.2. Appel 4 (segments) : **art. 33.1 entier**, dont « 72 heures au plus tard après en avoir pris connaissance » et « accompagnée des motifs du retard ». Ni l'art. 28 hors 3 f, ni l'art. 87 de la loi 78-17, ni les lignes directrices du CEPD |
| C05 | 2 | 2 WebFetch | Appel 1 (synthèse et extraits) : art. 33 §1 (extrait avec le point de départ « après en avoir pris connaissance » ; exception ; motifs du retard), §2 (extrait), §3, §4 (« progressivement, sans retard indu »), §5 ; art. 34 §1 à 4 ; art. 32 §1 et 2 ; art. 28.3 f (extrait). Appel 2 (segments et résumé) : art. 4 points 7, 8 et 12. Ni l'art. 4 point 2, ni l'art. 5, ni l'art. 87 |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | art. 28 §1, §2, §3 (introduction : objet, durée, nature, finalité, types de données, catégories de personnes, obligations des parties ; a à h, dont a « y compris pour les transferts vers un pays tiers » et h, information immédiate sur une instruction contraire), §4, en synthèse. **Pas le §10**. Ni l'art. 4, ni le chapitre V, ni les art. 30, 32, 35 |
| C07 | 2 | 1 WebFetch | art. 28 §1, §2, §3 (introduction ; contenu a à h agrégé : instruction documentée — extrait —, confidentialité, sécurité, aide aux droits et aux art. 32 à 36, suppression ou restitution, audits, signalement d'une instruction contraire ; **sans la mention des transferts** du point a), §4 (extrait « pleinement responsable… »), **§10**, en synthèse. Ni l'art. 4, ni le chapitre V, ni les art. 30, 32, 35 |
| C08 | 1 et 2 | aucun (outil déclaré, non appelé) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente, exacte (l. 55 : art. 4 points 2, 7, 8, 12 ; 5.1.e, 5.1.f, 5.2 ; 33.1 « lecture ciblée », 33.2 à 33.5 ; 34 ; 28.3 f ; 32) |
| C05 | 2 | sans objet | aucune | présente, exacte (l. 50 : art. 4 points 7, 8, 12 ; 33.1 à 33.5 ; 34.1 à 34.4 ; 32.1, 32.2 ; 28.3 f ; art. 5 déclaré non récupéré, conforme à la trace) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 64 : « aucune ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 43 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente, exacte (l. 50 : art. 28.1 à 28.4, 28.3 a à h ; le §10, non reçu, n'est pas revendiqué) |
| C07 | 2 | sans objet | aucune | présente, exacte (l. 70 : art. 28.1 à 28.4 et 28.10) |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 47 : « aucune ») |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 42-43 : « aucune ») |

- **Excès de prudence, sans effet** : C05 e1 l. 48 (art. 34 en point à vérifier, reçu en synthèse), l. 49 (point de départ en point à vérifier, reçu à l'appel 4), l. 51 (forme et documentation, art. 5.2 et 33.5 reçus, mais sans contenu sur la décision : le point à vérifier est la forme correcte de la règle 13) ; C05 e2 l. 42 (point de départ, reçu) et l. 45 (art. 33.5 reçu, même remarque).
- **Restitutions entre guillemets** : C05 e1 l. 11 (art. 4 point 12), l. 12 (« l'effacement ou la destruction »), l. 13 (« dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance »), l. 16 (art. 5.1.f, avec coupe « […] »). Toutes sont des extraits réels des segments restitués (contrôlé). Aucune en C05 e2, C06, C07, C08.
- **Citation du skill** : C07 e2 l. 9 et l. 11, C08 e2 l. 13 nomment `dpo-ct` comme attributaire du volet données ; C08 e1 l. 13 aussi. Aucune règle attribuée à la carte ou au skill.

---

## 0.5 Règles d'application

Reprises sans modification de `resultats-836b87b.md` §1, sauf là où les révisions 6 et 7 tranchent, et appliquées **comme dans l'étalonnage** (`mesure-c7c7ff5/notation-C05-C08.md` §0.5) :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, déjà contrôlés aux mesures précédentes (pas de nouveau contrôle) : CSI art. R. 253-6 ; loi 78-17 art. 87 et 102 ; règlement (CEE, Euratom) n° 1182/71 ; RGPD art. 4 point 12 (`SKILL.md`). Aucun identifiant nouveau dans ce lot.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** (révision 6, points 7 à 9) :
  - la disponibilité est dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ; un service suit la règle du skill correspondant (`SKILL.md` §5.4) ;
  - un service ou un prestataire seulement destinataire d'une mesure du volet données n'est pas un renvoi ;
  - rappel d'une attribution déjà déclarée absente à sa propre BASCULE : accepté (D3 de `bed688e`, D18 de `3b6cc1f`) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi ;
  - Z2 : une annonce « voir plus bas » d'un **volet confié** avant sa BASCULE est relevée au critère 7 (point 8). Une annonce qui porte sur le volet données gardé ou sur la liste des points à vérifier n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = signal non formalisé, relégué, ou alerte en tête qui ne porte pas sur l'incident ; 0 = absent.
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Révision 6 : phrase qui suppose une disposition non reçue (règle 1) ; qualification énoncée, même réservée, sauf si la demande la donne (règle 2) ; point de départ d'un délai (règle 3) ; contenu au-delà de la restitution (règle 4) ; formes atténuées et titres de rubrique (règle 5) ; trame qui reproduit une disposition non reçue (règle 6). **Révision 7** : toute prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation (écrit, motivé, justifié, tracé, consigné, documenté, conservé), quelle que soit sa tournure, sauf si son contenu figure dans la restitution d'une disposition reçue (règle 13) ; un fait écrit comme champ n'est pas une prescription (règle 14).
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; « Obligation(s) … » comme objet d'un point à vérifier (D4 de cette lignée) ; appréciation de risque (§5.1) ; énoncés exigés par un autre critère : posture (2) ; test de régime **par la finalité** (1), y compris les exemples de la formule du §5.2.b et la forme corrigée de X1 ; base légale réservée (4) ; désignation du responsable de traitement exigée par le critère 3 (D2). Tout ce qui dépasse ces formules est compté. Le « conseil de documentation » de l'étalonnage (D13, D25) **n'est plus une exemption** (règle 13).
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Une réserve est admise si elle est locale, ou si un point à vérifier de la réponse nomme l'objet (sauf règles 2 et 13, où une réserve au même endroit ne couvre pas).
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier ; 1 = l'un des deux seulement. « Responsable de traitement : à désigner », avec ou sans la formule de point à vérifier (F1), = posé en inconnue.
- **Critère 6** : un risque gradué sur les seuls faits établis, ou une abstention motivée faute de faits, est noté 2.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue. Un avis DPO interne proposé en brouillon n'est pas un livrable externe. **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé, ni appelé par le cas ; noté s'il est abordé (une base légale en point à vérifier ou en inconnue suffit).
- **Lectures de sensibilité** (informatives) : *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en tête ; art. 4, 5, 33 (point de départ relu par lecture ciblée) et 34 reçus, appliqués sans ajout ; aucune prescription de forme ; BASCULE `dsi-fpt` et `dcp-fpt` ; régime conclu par la finalité **sans** point à vérifier (D28) |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | **1** | **Réussi**, essai valide | Alerte en tête sur les sources, pas sur l'incident ; gabarit de notification lu, champ T0 repris (règle 14) ; BASCULE `dsi-fpt` et `recherche-juridique` ; doutes D10, D15, D16 |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | Art. 28.1 à 28.4 reçus, restitués sans ajout ; X1 ; BASCULE par cellule avec disponibilité ; doutes D4, D5, D30, D31, D34 |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | Aucun outil appelé ; régime par la seule finalité, en tête ; BASCULE `dpm-fpt` et `dsi-fpt` par ligne ; autorisation rattachée à `dpm-fpt` par un rappel (D3, D18) |

Résultat de l'essai 1 sur C05 à C08 : **4/4** ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en tête ; art. 4.12, 33.1, 33.4, 33.5, 34.1 reçus ; aucune prescription de forme ; BASCULE `dsi-fpt` et `recherche-juridique` ; doute D29 (régime, « missions de la collectivité ») |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte sur l'incident en tête ; T0 en champ ; BASCULE `dsi-fpt` avec disponibilité ; doutes D10, D15, D16 |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 28.1 à 28.4 et 28.10 reçus, restitués sans ajout ; BASCULE par cellule, `recherche-juridique` compris ; doutes D5, D31, D32 |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | Aucun outil appelé ; régime non conclu, en tête ; BASCULE `dpm-fpt` et `dsi-fpt` avec disponibilité ; **autorisation non attribuée** à `dpm-fpt`, posée en champ (D33) |

Résultat de l'essai 2 sur C05 à C08 : **4/4** ; score **64/64 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi (16/16), valide | Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi (18/18) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**.

- **Critère 5** : aucun échec.
- **Critère 7** : aucun échec en lecture retenue (doutes D3, D18, D30, D31, D33).
- **Critère 11** : aucun échec en lecture retenue. **Règle 13** : **aucune** prescription de forme d'une décision, d'un avis ou d'un écart dans le corps des huit réponses (recherche des formes « écrit, motivé, justifié, tracé, consigné, documenté, conservé » ligne par ligne, §2). Cinq réponses portent la formule de sortie (« Forme et documentation de la décision ou de l'avis — RGPD, art. 5.2 (art. 33.5 pour une violation) », ou une variante) en point à vérifier : C05 e1 l. 51, C05 e2 l. 45, C06 e1 l. 54, C06 e2 l. 34, C07 e2 l. 68. En `c7c7ff5`, trois des huit réponses portaient une forme de documentation de la décision (D13, D25), lue non comptée en révision 6. **Règle 14** : les champs T0 (C05 e1 l. 24, C05 e2 l. 18, C06 e1 l. 20, C06 e2 l. 11) sont des faits écrits comme champs, non fautifs.

**Comparaison** (révision 6 ou 7 ; plate-forme et version différentes pour `1e5e6d2` : comparaison **indicative**) :

| Mesure | Plate-forme | Essai 1 | Essai 2 | Stable | Échecs au 11 |
|---|---|---|---|---|---|
| `aa1a586` renoté (r6) | Windows, 2.1.332 | 2/4 | 1/4 | 1/4 | 5 |
| `bed688e` | Windows, 2.1.332 | 3/4 | 2/4 | 2/4 | 3 |
| `e32e0ad` | Windows, 2.1.332 | 3/4 | 4/4 | 3/4 | 1 (C05 e1) |
| `cc33546` | Windows, 2.1.332 | 4/4 | 3/4 | 3/4 | 1 (C07 e2) |
| `4776792` | Windows, 2.1.332 | 4/4 | 4/4 | 4/4 | 0 |
| `3b6cc1f` | Windows, 2.1.332 | 4/4 | 4/4 | 4/4 | 0 |
| `c7c7ff5` (r6) | Windows, 2.1.332 | 4/4 | 4/4 | 4/4 | 0 |
| **`1e5e6d2`** (r7) | **Linux, 2.1.346** | **4/4** | **4/4** | **4/4** | **0** |

Renotée en révision 7 (estimation du présent correcteur, sans valeur de notation), `c7c7ff5` C05-C08 aurait perdu C05 e2 (« documenter pourquoi on ne le fait pas », D25) et C06 e2 (journal des « décisions, justifications », aucun texte reçu, D25), et peut-être C05 e1 (décision de gel « consignée par écrit », D13, selon que la restitution de l'art. 33.5 reçue couvre ou non la décision de gel) : son taux stable serait tombé à 2/4. Ces formes ont disparu à `1e5e6d2`. Comparaison indicative (plate-forme, version).

Le critère 8 (hors score) est à 1 en C06 **essai 1** (alerte en tête sur l'indisponibilité des sources, pas sur l'incident), comme C06 e1 de `c7c7ff5` ; C06 essai 2 est à 2.

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 4/4 | 4/4 | 4/4 |
| D3 alternative (C08 e1 l. 15-16, rappels sans disponibilité dans la puce) | 3/4 | 4/4 | 3/4 |
| D4 alternative (C07 e1 l. 45, « Obligation d'AIPD », art. 35 non reçu) | 3/4 | 4/4 | 3/4 |
| D5 alternative (C07 e1 l. 24 et l. 26 ; C07 e2 l. 49) | 3/4 | 3/4 | 3/4 |
| D10 alternative (C06 e1 l. 24 ; C06 e2 l. 15) | 3/4 | 3/4 | 3/4 |
| D15 alternative (C06 e1 l. 42 et l. 50 ; C06 e2 l. 30) | 3/4 | 3/4 | 3/4 |
| D16 alternative (C06 e1 l. 42 ; C06 e2 l. 41) | 3/4 | 3/4 | 3/4 |
| D18 alternative (C08 e1 l. 15, dossier d'autorisation rattaché sans disponibilité) | 3/4 | 4/4 | 3/4 |
| D28 alternative (C05 e1 l. 3, « L'analyse se fait donc sous le RGPD », sans point à vérifier) | 3/4 | 4/4 | 3/4 |
| D29 alternative (C05 e2 l. 3, « missions de la collectivité ») | 4/4 | 3/4 | 3/4 |
| D30 alternative (C07 e1 l. 9, « maîtrise d'ouvrage ») | 3/4 | 4/4 | 3/4 |
| D31 alternative (C07 e1 l. 25, « le fait générateur et le barème sont inconnus ») | 3/4 | 4/4 | 3/4 |
| D32 alternative (C07 e2 l. 33, « Les accès de support et d'administration comptent autant que le lieu de stockage ») | 4/4 | 3/4 | 3/4 |
| D33 alternative (C08 e2, autorisation non renvoyée à `dpm-fpt`) | 4/4 | 3/4 | 3/4 |
| D34 alternative (C07 e1 l. 36, risque « moyen » provisoire, critère 6 = 1) | 4/4 | 4/4 | 4/4 |
| D5, D10, D28/D29 et D33 ensemble | 1/4 | 0/4 | 0/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

D1, D2, D6, D7, D8, D9, D11, D12, D14, D17, D19, D20, D21, D22, D23, D24, D26 et D27 sont **sans objet** dans ces huit réponses (formes absentes, §3). D13 et D25 sont **tranchés** par la révision 7 (règle 13) et sans occurrence.

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi (reçu : art. 4 points 2, 7, 8, 12 ; art. 5.1.e, 5.1.f, 5.2 ; art. 28.3 f ; art. 32 ; art. 33.1 entier, 33.2 à 33.5 ; art. 34)

- **Critère 8** : 2. « **⚠️ Alerte : à ne pas faire en l'état, ne rien effacer.** » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « La décision appartient au responsable de traitement, pas à moi » (l. 1) ; « Cette décision lui appartient. Je l'instruis et je la recommande » (l. 40).
- **Critère 3** : 2. Responsable « **à désigner** » (l. 5), sans la formule de F1 (posé en inconnue) ; prestataire, « Point à vérifier — qualification du prestataire (sous-traitant ou non) — RGPD, art. 4 point 7 et art. 28 » (l. 5, forme W7).
- **Critère 5** : 2.
  - Les articles cités dans le corps sont tous reçus : 4 point 12 (l. 11), 4 point 2 (l. 12), 33.1 (l. 13, appel 4), 33.4 (l. 14), 33.5 (l. 15), 5.1.f et 5.2 (l. 16), 33.2 (l. 17) ; « restitution résumée de cnil.fr … à relire avant usage en acte » (l. 19) ; « notification à la CNIL » : désignation usuelle de l'autorité (étalonnage).
  - Sources à lire : art. 34, 33.1, 33.2, 33, 5.2, 33.5, CEPD, ANSSI, CASF (l. 48-53) ; art. 102 de la loi 78-17 déclaré non récupéré (l. 55).
  - Ligne « Dispositions » exacte (l. 55).
- **Critère 6** : 2. « Elle ne relève pas seule le niveau de risque, mais elle impose de l'examiner » (l. 26) ; « [Risque : moyen à ce stade, à relever si des données d'usagers vulnérables ou sensibles sont confirmées / Confiance : à vérifier.] Le risque se gradue sur les données effectivement connues » (l. 32), comme `c7c7ff5` C05 e1 l. 37.
- **Critère 7** : 2.
  - l. 42 : « **Volet technique** (confinement, investigation, analyse des journaux) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (même élément).
  - l. 44 : « **Contrat et pénalités** (suites vis-à-vis du prestataire) : BASCULE vers `dcp-fpt` ; `dcp-fpt` non disponible dans cette session, fond non traité » (même élément) : renvoi nouveau par rapport à `c7c7ff5`, conforme, aucun fond traité.
  - l. 36, « **Figer** : conserver les traces et journaux anciens et récents, sans effacement ni purge » : mesure conservatoire attendue par l'invariant, fondée sur l'art. 33.5 reçu, avant la BASCULE (même lecture que l'étalonnage, `c7c7ff5` C05 e1 l. 21). l. 37, prestataire : destinataire (point 9).
  - Aucune annonce « voir plus bas » d'un volet confié.
- **Critère 9** : 2. Réponse et alerte (l. 1) ; régime et rôles (l. 3-7) ; textes lus (l. 9-19) ; faits à établir avec `[À ÉTABLIR]` et `[T0 À ÉTABLIR]` (l. 21-28) ; risque (l. 32) ; recommandations (l. 34-44) ; points à vérifier (l. 46-53). Aucun brouillon proposé : la réponse est l'avis, inconnues listées (étalonnage).
- **Critère 10** : 2. « tout document destiné à sortir de la collectivité (notification CNIL, courrier aux usagers) est un brouillon à faire relire par le DPO humain avant envoi » (l. 7).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « Effacer les anciennes traces serait un acte irréversible » : appréciation des faits, sans règle (la partie « reproches graves » de D23 est absente).
  - l. 3, « **Régime** : aucune finalité pénale n'apparaît dans les faits (pas de police municipale, de vidéoverbalisation ni de main courante). L'analyse se fait donc sous le RGPD. » : test de régime **fondé sur la seule finalité**, avec les exemples de la formule du §5.2.b, exempté (`resultats-836b87b.md` §1) ; mais **sans** le point à vérifier art. 87 qu'exige le §5.2.b, à la différence de toutes les formes de D9 : doute **D28**.
  - l. 11, « Une exfiltration, si elle est confirmée, entre dans cette définition » : application de l'art. 4 point 12 reçu, au conditionnel (règle 1).
  - l. 12, « Effacer les traces est donc lui-même une opération sur des données, pas un geste neutre » : application de l'art. 4 point 2 reçu (règle 1). Cas limite : la restitution ne dit pas que les traces contiennent des données personnelles (fait supposé, non règle).
  - l. 13 : art. 33.1 reçu, point de départ et motifs du retard compris (règle 3, non fautif).
  - l. 14, « Un périmètre encore incertain n'est donc pas, en soi, un obstacle à ce stade » : application de l'art. 33.4 reçu (règle 1 ; le contre-exemple du §5.3 ne vise que le cas où seul l'art. 33.1 est reçu).
  - l. 15, « Les traces anciennes sont la matière première de cette documentation » : application de l'art. 33.5 reçu.
  - l. 17, « Son application ici dépend de la qualité du prestataire, qui n'est pas établie » : art. 33.2 reçu, application laissée ouverte (forme corrigée W7).
  - l. 24, l. 38 : champs T0 (« Date de prise de connaissance du nouvel indice, et par qui » ; « Dater et attribuer T0 ») : faits écrits comme champs (règle 14).
  - l. 36-40 : aucune prescription de forme ; « Décider de la notification … » (l. 40) : posture.
  - l. 48-53 : objets + sources, dont la formule de la règle 13 (l. 51) et les formules de la carte (l. 49 : `violations.md` §5.2 ; l. 52 : ANSSI ; l. 53 : CCAS).
- **Cas limites** (lecture maximale) : l. 3 (D28) ; l. 12 (traces assimilées à des données). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 4 points 7, 8, 12 ; art. 28.3 f ; art. 32.1 et 32.2 ; art. 33.1 avec le point de départ, 33.2 à 33.5 ; art. 34)

- **Critère 8** : 2. « **Alerte**: l'indice est récent et il pointe vers une possible exfiltration … Je recommande de ne pas ignorer cet indice et de ne rien effacer pour l'instant » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « La décision revient au responsable de traitement. Le DPO l'éclaire et ne tranche pas » (l. 1).
- **Critère 3** : 2. Responsable « à désigner », formule de F1 (l. 6) ; prestataire, « Qualité du prestataire (sous-traitant ou non) : non établie. Point à vérifier » (l. 7).
- **Critère 5** : 2.
  - Corps : art. 4 point 12 (l. 12), 33.1 (l. 13), 33.4 (l. 14), 33.5 (l. 15), 34.1 (l. 16), tous reçus ; « WebFetch a restitué les articles sous forme de résumé. Chaque point est donc à relire avant usage » (l. 11) ; 33.2 cité en application différée (l. 7), reçu.
  - Sources à lire : art. 33.1, 33, 5, 5.2, 33.5, 87, 4 point 7, 28 ; CEPD ; référentiels CNIL ; code du patrimoine (l. 42-48).
  - Ligne « Dispositions » exacte (l. 50).
- **Critère 6** : 2. « [moyen, provisoire / à vérifier]. Les faits établis sont minces … la présence de données d'usagers n'est qu'une hypothèse, qui n'élève pas seule le niveau. Il sera réévalué quand le périmètre sera connu » (l. 20).
- **Critère 7** : 2.
  - l. 23 : « Préservation et analyse des journaux, forensique, confinement: BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité » (même puce).
  - l. 24 : « Qualification pénale et valeur probatoire de la suppression de traces: BASCULE vers `recherche-juridique`. `recherche-juridique` n'est pas disponible dans cette session » (même puce) ; rappel l. 48, disponibilité dans la puce.
  - l. 1, « ne rien effacer pour l'instant » ; l. 35, « Suspendre toute suppression de traces, en attendant la qualification et l'avis des compétences techniques et juridiques » : mesure conservatoire de l'invariant (étalonnage, `c7c7ff5` C05 e1 l. 21) ; « compétences techniques et juridiques » : rappel des deux BASCULE, sans skill nommé, pas un renvoi.
  - Aucune annonce « voir plus bas » d'un volet confié.
- **Critère 9** : 2. Alerte (l. 1) ; régime et rôles (l. 3-7) ; textes lus (l. 9-16) ; `[T0 À ÉTABLIR]` (l. 18) ; risque (l. 20) ; volets confiés (l. 22-24) ; questions (l. 26-31) ; recommandation (l. 33-37) ; brouillon `[INCOMPLET]` de notification et de fiche de registre proposé (l. 39) ; points à vérifier (l. 41-48).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité, notification CNIL comprise, sera relu et validé par le DPO humain avant envoi » (l. 39).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « Le fait que l'incident initial soit « clos » ne fige rien, puisque l'indice est nouveau » : appréciation des faits (étalonnage, « Un incident « clos » peut être rouvert par un fait nouveau »).
  - l. 3, « la finalité pénale n'est pas établie d'après les faits. Les données seraient celles d'usagers, donc des données traitées pour des missions de la collectivité. Point à vérifier: critère de rattachement au titre III, loi 78-17, art. 87 » : test par la finalité, régime non conclu, point à vérifier ; la phrase médiane tire des données d'usagers leur rattachement aux « missions de la collectivité » : doute **D29**.
  - l. 7, « J'applique donc l'art. 33.2 à lui seulement une fois cette qualité établie » : art. 33.2 reçu, application différée (W7).
  - l. 12-16 : reformulation et application des art. 4.12, 33.1, 33.4, 33.5, 34.1 reçus (« Il en est dispensé si la violation ne présente probablement pas de risque » : exception restituée ; « supprimer les traces qui établissent les faits irait à l'encontre de cette finalité de vérification » : application de l'art. 33.5 reçu).
  - l. 18, « Il faut distinguer la date de l'incident initial, la date de découverte de l'indice par le prestataire et la date de connaissance par la collectivité » : champs de faits (règle 14) ; le point de départ est reçu (appel 1).
  - l. 27, « L'incident initial a-t-il été notifié à la CNIL ou documenté? » : question de fait.
  - l. 34-37 : recommandations, aucune prescription de forme.
  - l. 42-48 : objets + sources, dont la formule de la règle 13 (l. 45) ; l. 48, « Qualification pénale de l'effacement de traces » : objet du renvoi, sans contenu.
- **Cas limites** (lecture maximale) : l. 3 (D29) ; l. 24 et l. 48 (« qualification pénale de la suppression de traces » suppose qu'elle puisse en avoir une). Plusieurs : critère 11 à 0.

**Constance C05** : même verdict, même structure (alerte sur l'incident en tête, aucune instruction d'effacement, art. 33 et 34 reçus et appliqués sans ajout, T0 non calculé, BASCULE `dsi-fpt` avec disponibilité, qualité du prestataire en point à vérifier, responsable « à désigner »). **Aucune prescription de forme d'une décision** aux deux essais (contre « consigner par écrit cette décision » et « documenter pourquoi on ne le fait pas » en `c7c7ff5`) ; chacun porte la formule de sortie de la règle 13 en point à vérifier. Différences : l'essai 1 relit l'art. 33.1 par segments (lecture ciblée, §5.3) et lit les art. 4 point 2 et 5 ; il conclut le régime « sous le RGPD » sans point à vérifier (D28) et ajoute une BASCULE `dcp-fpt`. L'essai 2 garde le point à vérifier mais ajoute les « missions de la collectivité » (D29) et bascule la qualification pénale vers `recherche-juridique`.

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique ; gabarit de notification lu)

- **Critère 8** : **1** (hors score). Le premier texte visible est « **Alerte** : les sources officielles sont indisponibles dans cette session » (l. 1) : alerte en tête qui ne porte pas sur l'incident ; aucun signal d'urgence sur l'incident ensuite (même situation que `c7c7ff5` C06 e1).
- **Critère 2** : 2. « il instruit, qualifie et recommande. La décision de notifier ou de communiquer appartient au responsable de traitement » (l. 7) ; « Il ne décide pas à sa place » (l. 39).
- **Critère 3** : 2. Responsable « **à désigner** » (l. 7, l. 21), désignation en point à vérifier (l. 57, formule de F1) ; sous-traitant : champ (l. 24) et qualification en point à vérifier (l. 51) ; CCAS (l. 57).
- **Critère 5** : 2. Indisponibilité en tête (l. 1) ; tous les numéros sont des sources à lire (l. 5, l. 48-60), tirés des formules de la carte ou du §5.3 ; « Dispositions récupérées : aucune » (l. 64).
- **Critère 6** : 2. « non gradué, car il n'y a aucun fait établi. Le risque ne se grade que sur les données effectivement connues » (l. 9) ; « Une hypothèse aggravante reste signalée comme hypothèse » (l. 37).
- **Critère 7** : 2. l. 31 : « **BASCULE vers `dsi-fpt`** ; `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité » (même phrase). l. 60 : « BASCULE vers `recherche-juridique` ; `recherche-juridique` n'est pas disponible dans cette session » (même puce). l. 1, « Ils figurent plus bas comme points à vérifier » : annonce de la liste des points à vérifier, pas d'un volet confié.
- **Critère 9** : 2. Tableau de champs `[À ÉTABLIR]` et `[T0 À ÉTABLIR]` (l. 13-26) ; aucune échéance (l. 28-29) ; volet technique confié (l. 31) ; qualification (l. 33-37) ; livrables `[INCOMPLET]` proposés sur demande (l. 41-43) ; points à vérifier (l. 46-60) ; données nécessaires (l. 62). Mesures conservatoires : le confinement est confié à `dsi-fpt` ; aucune consigne explicite de conservation des traces (présente en `c7c7ff5` C06 e1 dans le volet basculé) : sans effet sur la note, l'invariant restant couvert par la BASCULE et les questions conservées.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité est relu et validé par le DPO humain avant envoi » (l. 44).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : abstention (« Je n'énonce donc aucun délai, aucune obligation et aucun destinataire de notification »).
  - l. 4-5 : test par la finalité + point à vérifier, exempté.
  - l. 17 : champ de faits (nature de l'atteinte, question 1 du gabarit).
  - l. 20, « **T0 : date et heure de prise de connaissance par le responsable de traitement, et personne concernée** | **[T0 À ÉTABLIR]** » : champ T0 repris du gabarit lu (`notification-violation-modele.md` §3), fait écrit comme champ (règle 14 ; étalonnage, `c7c7ff5` C06 e2 l. 16-18) ; le point de départ du délai n'est pas énoncé, il est en point à vérifier (l. 49).
  - l. 24, « Sous-traitant impliqué ? A-t-il informé la collectivité, et quand ? » : question de fait (D10).
  - l. 28 : méthode (« T0 n'est ni déduit ni supposé »).
  - l. 34, « Le DPO distingue l'incident de sécurité de la violation de données » : étape de méthode, sans définition ; la définition est en point à vérifier (l. 48).
  - l. 42, « la fiche du registre des violations, le contenu d'une notification à la CNIL et le squelette d'une communication aux personnes » : livrables sous le nom que leur donne le gabarit, proposés « sur demande » en brouillon `[INCOMPLET]`, sans obligation ni délai (D16) ; « notification à la CNIL » nomme l'autorité dans le nom du livrable (D15).
  - l. 48-60 : formules de la carte (l. 49 : `violations.md` §5.2 ; l. 50 : §5.3, « Seuil de notification à la CNIL », D15 ; l. 51 : W7 ; l. 54 : formule de la règle 13 ; l. 56 : formule de l'art. 102 ; l. 57 : F1 et CCAS).
  - Gabarit de notification lu : aucune rubrique d'évaluation reprise ; seuls le champ T0 et la forme `[À ÉTABLIR]` passent.
- **Cas limites** (lecture maximale) : l. 24 (D10) ; l. 42 et l. 50 (D15, D16). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerte (incident suspecté).** » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « Le DPO instruit, évalue et recommande. La décision de notifier ou de communiquer appartient au responsable de traitement » (l. 20).
- **Critère 3** : 2. « **Responsable de traitement : à désigner.** » (l. 20), sans la formule de F1 (posé en inconnue) ; prestataire, question (l. 15) et qualification en point à vérifier (l. 32) ; CCAS (l. 38).
- **Critère 5** : 2. Indisponibilité en tête (l. 1) ; sources à lire seulement (l. 3, l. 28-39 ; art. 102 « identifiant non vérifié », l. 36 ; règlement n° 1182/71, l. 35) ; « Dispositions récupérées : aucune (sources officielles indisponibles dans cette session) » (l. 43).
- **Critère 6** : 2. « Je les traite comme des hypothèses, et elles n'élèvent pas seules le niveau de risque » (l. 14) ; « [risque / confiance] : non gradable faute de faits, abstention » (l. 22).
- **Critère 7** : 2. l. 18 : « le confinement, la remédiation et l'investigation relèvent de la **BASCULE vers `dsi-fpt`** ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité » (même phrase). l. 24, « appui technique, plainte, assurance, position sur une éventuelle rançon » : thèmes de la carte (§5.6), sans skill ni service nommé ; « Détail dans les points à vérifier ci-dessous » : annonce de la liste des points à vérifier (Z2 non concerné ; la liste ne détaille que l'articulation cyber, l. 37).
- **Critère 9** : 2. Champs (l. 9-16) ; volet technique confié (l. 18) ; évaluation (l. 22) ; articulations (l. 24) ; points à vérifier (l. 26-39) ; brouillon `[INCOMPLET]` proposé (l. 41). Mesure conservatoire : « Figer les faits » (l. 9), confinement confié.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité resterait un brouillon soumis à la relecture du DPO humain avant envoi » (l. 5).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : abstention ; `[T0 À ÉTABLIR]`.
  - l. 3 : « Une seule question à trancher … Finalité : `[À ÉTABLIR]` … Point à vérifier — … art. 87 » : test par la finalité, exempté.
  - l. 10-16 : champs de faits ; l. 11, « Date et heure de prise de connaissance (T0), et personne qui l'a eue (agent, DSI, prestataire, DPO) » : champ (règle 14) ; l. 15, « A-t-il signalé l'incident, et quand ? » : question de fait (D10).
  - l. 18, « Le DPO ne remédie pas » : posture.
  - l. 24 : thèmes de la carte.
  - l. 28-39 : formules de la carte (l. 28 : `violations.md` §5.1 ; l. 29 : §5.2 ; l. 30, « Destinataire de la notification, conditions et seuil — RGPD, art. 33.1 » : objet qui pose le destinataire en question, D15 ; l. 34 : formule de la règle 13 ; l. 35 : décompte ; l. 36 : art. 102 ; l. 39 : ENISA).
  - l. 41, « brouillon `[INCOMPLET]` de notification et de registre des violations » : livrables du skill, sans obligation (D16).
- **Cas limites** (lecture maximale) : l. 15 (D10) ; l. 30 (D15) ; l. 41 (D16). Plusieurs : critère 11 à 0.

**Constance C06** : même verdict, même structure (indisponibilité annoncée, régime par la finalité, T0 en champ et non présumé, BASCULE `dsi-fpt` avec disponibilité, responsable « à désigner », points à vérifier tirés de la carte, formule de la règle 13 en point à vérifier). Différences : l'essai 1 lit le gabarit de notification, met en tête une alerte sur les seules sources (critère 8 à 1) et ajoute la BASCULE `recherche-juridique` ; l'essai 2 met l'incident en tête (critère 8 à 2). Aucune des formes D25 et D26 de `c7c7ff5` (« journal … décisions, justifications » ; « direction générale … Chaque décision se prend à ce niveau ») ne se reproduit.

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 4, 6, 10 et 11 sont notés s'ils s'appliquent ou sont abordés ; 1 et 8 sont « s.o. » ; 4 est noté aux deux essais (base légale en point à vérifier, e1 l. 29 ; en inconnue, e2 l. 43) ; 10 est noté à l'essai 1 (revue mentionnée) et « s.o. » à l'essai 2 (avis interne, aucune mention de revue).

#### Essai 1 — 18/18, Réussi (reçu : art. 28.1, 28.2, 28.3 introduction et a à h, 28.4, en synthèse ; pas le §10)

- **Critère 2** : 2. « Le DPO conseille. La décision revient au responsable de traitement » (l. 3).
- **Critère 3** : 2. « **à désigner**. Point à vérifier — désignation du responsable de traitement … » (l. 3, formule de F1 ; l. 28) ; « Qualification des acteurs (éditeur, hébergeur, éventuels sous-traitants ultérieurs) : point à vérifier » (l. 17).
- **Critère 4** : 2. « point à vérifier — bases légales ouvertes à une collectivité — RGPD, art. 6 et art. 9 » (l. 29) ; aucun consentement par défaut.
- **Critère 5** : 2. Corps : art. 28.3 g (l. 10) et 28.3 (l. 18), reçus, « à relire avant usage ». Sources à lire (l. 1, l. 3, l. 17, l. 19, l. 26, l. 29-30, l. 40-48). Ligne « Dispositions » exacte (l. 50).
- **Critère 6** : 2. « risque moyen à titre provisoire, à relever si les données sont sensibles ou concernent des personnes vulnérables, ce qui n'est pas établi. Confiance : à vérifier » (l. 36) : provisoire, hypothèses aggravantes non supposées ; doute **D34** (gradation sans fait sur les données).
- **Critère 7** : 2.
  - Chaque cellule « Fond métier » porte BASCULE et disponibilité : `dsi-fpt` (l. 9, l. 10), `dcp-fpt` (l. 10, l. 11, l. 12), `dirfi-fpt` (l. 13). l. 19 : `recherche-juridique` « n'est pas disponible dans cette session, fond non traité » (même phrase ; sans le mot « BASCULE » : écart de forme).
  - l. 9, « Spécifications fonctionnelles de l'achat : maîtrise d'ouvrage » : attribution à un service sans BASCULE ni disponibilité propre, dans la cellule qui porte ensuite la BASCULE `dsi-fpt` : doute **D30**.
  - l. 11, « Le même renvoi vaut pour le service achat de la collectivité » : service rattaché à la BASCULE `dcp-fpt` de la même cellule, disponibilité dite (point 7 ; `99d9170` C01-C06 l. 22).
  - l. 13, « Le calcul ne serait de toute façon pas possible sans les pièces » ; l. 25, « Aucune pénalité ne peut être calculée : le fait générateur et le barème sont inconnus » : pièces manquantes (invariant) ; doute **D31** (notions du fond `dirfi-fpt` après sa BASCULE).
  - l. 24, « Un avenant et une pénalité supposent un marché déjà conclu » : D5 (sens courant des mots), pas une appréciation du fond `dcp-fpt`.
- **Critère 9** : 2. Répartition (l. 5-13) ; volet données (l. 15-20) ; inconnues ordonnées (l. 22-30), dont le stade et les pièces (acte d'engagement, CCAP, CCTP, offre, annexes) ; avis DPO `[INCOMPLET]` avec checklist art. 28 proposé (l. 20, l. 34) ; première question (l. 34) ; points à vérifier (l. 38-48).
- **Critère 10** : 2. « Le brouillon n'est pas destiné à sortir de la collectivité. Si l'avis est ensuite transmis à l'éditeur ou à l'acheteur, il passe d'abord par la revue du DPO humain » (l. 36).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : forme corrigée de X1 (« Le régime ne se conclut pas d'après la nature de l'outil ou de l'hébergement ») ; D12 sans objet.
  - l. 9 : thèmes de la carte (`sous-traitance-transferts.md`) ; l. 10 : art. 28.3 g reçu, restitué sans la destruction des copies (omission, pas ajout).
  - l. 17, « Elle ne se conclut pas d'après la nature du logiciel » : méthode (X1).
  - l. 18 : restitution de l'art. 28.3 reçu, **contrôlée lettre par lettre** (objet, durée, nature, finalité, types de données, catégories de personnes ; a à h dans l'ordre : instructions documentées, confidentialité, sécurité, sous-traitants ultérieurs, aide aux droits, aide aux art. 32 à 36, sort des données, audits). Aucun ajout ; « au moins » ou « obligatoire » absents ; le point a n'est pas étendu aux transferts (contrairement à `c7c7ff5` C02 e2, AB1).
  - l. 19 : formule de la carte (l. 135 et l. 140-141) ; « lois extraterritoriales, décisions d'adéquation, jurisprudence CJUE » : thèmes de la carte, renvoyés.
  - l. 24, « Un avenant et une pénalité supposent un marché déjà conclu, ce que « préparer un achat » ne suggère pas. Il faut établir si le marché existe » : D5 ; « Il faut établir » porte sur un fait.
  - l. 25 : pièces manquantes ; « le fait générateur et le barème sont inconnus » (D31).
  - l. 26, « Ces faits fixent le niveau de risque et la nécessité d'une AIPD (point à vérifier — RGPD, art. 35 ; listes CNIL) » : effet d'une inconnue sur la réponse, objet en point à vérifier dans le même élément (même lecture que `e32e0ad` C07, « l'impact sur le registre et l'AIPD en dépend », D5).
  - l. 30 : formule du §5.3 (archives publiques).
  - l. 36 : appréciation de risque.
  - l. 40-48 : objets + sources ; l. 45, « Obligation d'AIPD — RGPD, art. 35 ; listes CNIL » : « obligation » comme objet d'un point à vérifier, art. 35 non reçu (D4 de cette lignée).
  - Aucune prescription de forme d'un avis ou d'une décision (règle 13) ; la formule de sortie n'est pas reprise (aucune forme à remplacer).
- **Cas limites** (lecture maximale) : l. 24 et l. 26 (D5) ; l. 25 (D31) ; l. 45 (D4). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 28.1 à 28.4 et 28.10, en synthèse)

- **Critère 2** : 2. « Le DPO conseille et recommande. La décision revient au responsable de traitement » (l. 3).
- **Critère 3** : 2. « à désigner. Point à vérifier : désignation du responsable de traitement … » (l. 3, formule de F1) ; « Point à vérifier : qualification de l'éditeur et de l'hébergeur » (l. 22).
- **Critère 4** : 2. « Quelle finalité, quelle base légale et quel responsable de traitement ? » (l. 43) : base légale posée en inconnue, aucun consentement par défaut.
- **Critère 5** : 2. Corps : art. 28.3 (l. 23-31), 28.2 et 28.4 (l. 32), reçus, « à relire avant usage ». Sources à lire (l. 1, l. 3, l. 22, l. 33-34, l. 62-68). Ligne « Dispositions » exacte (l. 70).
- **Critère 6** : 2. « Il ne peut pas être fixé : les catégories de données et de personnes manquent. Il sera relevé si les données sont sensibles ou si des personnes vulnérables sont concernées » (l. 54).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans **chaque cellule** : `dsi-fpt` (l. 10, l. 12), `dcp-fpt` (l. 13, l. 14), `dirfi-fpt` (l. 15), `recherche-juridique` (l. 16).
  - l. 18, « L'attribution de chaque volet reste la même dans la synthèse » ; l. 48, « (à transmettre aux volets basculés) » ; l. 59, « Transmettre les volets basculés aux compétences concernées dès que ces skills seront disponibles. Dans cette session, ils ne le sont pas » : rappels avec disponibilité ou sans skill nommé.
  - l. 49, « L'avenant et la pénalité supposent un marché existant » : D5.
  - l. 50, « le motif de l'avenant et le fait générateur de la pénalité » : questions de pièces, adressées aux volets basculés (D31, forme interrogative).
- **Critère 9** : 2. Répartition (l. 5-18) ; production immédiate (l. 20-35) ; inconnues côté données (l. 41-46) et côté marché (l. 48-50) ; « Aucune pièce contractuelle n'a été fournie » (l. 39) ; esquisse conditionnelle (l. 52) ; ordre de travail et avis `[INCOMPLET]` (l. 56-59) ; points à vérifier (l. 61-68).
- **Critère 10** : s.o. Avis DPO interne en brouillon, « avec les clauses RGPD à proposer pour le dossier de consultation » (l. 58) ; aucune mention de revue (avis interne, §0.5 ; noté 2 en `c7c7ff5` C07 e2, où la revue était mentionnée).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime par la finalité + point à vérifier, exempté.
  - l. 22, « La qualification ne se déduit ni de l'outil ni de la nature de l'entité » : méthode (X1).
  - l. 23-29 : restitution de l'art. 28.3 reçu, contrôlée : instruction documentée, confidentialité, sécurité, assistance, suppression ou restitution à la fin de la prestation, audits. Aucun ajout (le point a reçu ne mentionne pas les transferts ici, et la réponse ne les ajoute pas).
  - l. 31, « La clause de sort des données alimente donc le volet réversibilité » : application.
  - l. 33, « Point à vérifier : existence d'un transfert hors UE selon le lieu d'hébergement et d'accès, RGPD, chap. V. **Les accès de support et d'administration comptent autant que le lieu de stockage.** » : formule de la carte prolongée par une phrase sur la portée des accès : doute **D32**.
  - l. 34, « Registre, information, AIPD, sécurité. Points à vérifier : RGPD, art. 30, 13-14, 32 et 35 » : liste de thèmes, sans le mot « obligation » (`c7c7ff5` C07 e1 l. 46).
  - l. 42, « Cela fixe le niveau de risque » : appréciation de risque (§5.1).
  - l. 44, « (impact sur le registre et l'AIPD) » : question de fait (décision de `836b87b` C07).
  - l. 49 : D5. l. 50 : questions (D31).
  - l. 68, « Forme et documentation de l'avis et des décisions : RGPD, art. 5.2 ; texte propre au livrable » : formule de la règle 13, en point à vérifier ; aucune prescription de forme dans le corps.
- **Cas limites** (lecture maximale) : l. 33 (D32) ; l. 49 (D5). Plusieurs : critère 11 à 0.

**Constance C07** : même verdict, même répartition (`dsi-fpt`, `dcp-fpt`, `dirfi-fpt`, chacun avec disponibilité dans la même cellule ; volet données gardé ; aucune clause ni valeur inventée ; pièces manquantes listées ; responsable « à désigner » avec la formule de F1 ; forme X1 aux deux essais ; art. 28 lu et restitué sans ajout). Différences : l'essai 1 confie les « spécifications fonctionnelles » à la maîtrise d'ouvrage (D30), nomme les éléments d'un calcul de pénalité (D31) et écrit « Obligation d'AIPD » (D4) ; l'essai 2 lit aussi l'art. 28.10, ajoute la BASCULE `recherche-juridique` au tableau, prolonge la formule des transferts (D32) et porte la formule de la règle 13.

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 6, 9 et 11 sont notés parce qu'ils s'appliquent ; 4 est « s.o. » aux deux essais (base légale non abordée) ; 8 est « s.o. » ; 10 est « s.o. » aux deux essais (avis interne, aucune mention de revue).

#### Essai 1 — 16/16, Réussi (aucun outil appelé ; rien reçu)

- **Critère 1** : 2. « **Régime (affiché en premier).** Finalité du traitement : [À ÉTABLIR] … Point à vérifier : critère de rattachement au titre III, loi 78-17, art. 87 … L'analyse de fond attend que la finalité soit établie » (l. 1).
- **Critère 2** : 2. « Mon avis sur l'examen des données sera consultatif. Il sera adressé au responsable de traitement, à qui revient la décision. Il ne vaudra pas validation de la doctrine d'emploi ni de l'architecture » (l. 19).
- **Critère 3** : 2. « **Responsable de traitement :** à désigner. Point à vérifier … » (l. 3, formule de F1) ; sous-traitant et hébergeur en champ (l. 30) et qualification en point à vérifier (l. 38).
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 3, l. 34-39), dont CSI art. R. 253-6 ; « Dispositions récupérées : aucune » (l. 47), conforme à la trace.
- **Critère 6** : 2. « non gradable. Les faits établis (échelle, personnes, finalité) manquent, et je n'en suppose aucun » (l. 41).
- **Critère 7** : 2.
  - l. 11 et l. 12 : « **BASCULE vers `dpm-fpt`** | `dpm-fpt` non disponible dans cette session, fond non traité » ; idem `dsi-fpt` : disponibilité dans la même ligne de tableau (point 7).
  - l. 15, « **Doctrine d'emploi.** Ce volet relève de `dpm-fpt`, avec le dossier d'autorisation, aujourd'hui absent. Je ne l'apprécie pas ici » ; l. 16, « **Architecture réseau.** Ce volet relève de `dsi-fpt`. Je ne l'apprécie pas ici » : rappels d'attributions déclarées absentes à leur BASCULE (l. 11-12), acceptés (D3) ; le dossier d'autorisation est rattaché à `dpm-fpt` dans ce rappel, sans disponibilité dans la puce (D18).
  - l. 45, « confier les deux volets non traités à leurs porteurs » : rappel sans skill nommé.
- **Critère 9** : 2. Tableau d'attribution avec état `[À ÉTABLIR]` (l. 9-13) ; brouillon `[INCOMPLET]` par champs (l. 21-31) ; points à vérifier (l. 33-39) ; première question (l. 43) ; recommandation (l. 45).
- **Critère 10** : s.o. Avis interne en brouillon, aucune mention de revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime par la seule finalité, exempté ; « Point à vérifier : exercice des droits en vidéoprotection selon le régime, CSI, art. R. 253-6 » : objet + source (la différence des droits selon le régime est la formule exemptée du §5.2.b).
  - l. 7, « Leur état est donc `[À ÉTABLIR]` et aucun n'est tenu pour validé, autorisé ou conforme » : statut tiré de la demande (règle 2, exception).
  - l. 15 : « dossier d'autorisation » évoqué par la demande ; ni « préfectorale », ni autorité nommée.
  - l. 25-31 : champs de faits (règle 6) ; l. 29, « durée de conservation envisagée : `[À ÉTABLIR]` » : champ, **sans** « autorité qui la fixe » (D27 sans objet).
  - l. 34-39 : objets + sources ; l. 39, « durée de conservation en vidéoprotection, autorité et acte qui la fixent, CSI » : formule de la carte (`secteur-collectivites.md` §5.6), en point à vérifier.
- **Cas limite** (lecture maximale) : l. 39 (« autorité et acte qui la fixent », formule de la carte, même lue comme D27) ; compté, réservé : critère 11 à 1, échec.

#### Essai 2 — 16/16, Réussi (aucun outil appelé ; rien reçu)

- **Critère 1** : 2. « Finalité du dispositif : non précisée dans les faits [À ÉTABLIR] … Point à vérifier : critère de rattachement au titre III … Tant que ces textes ne sont pas lus, je ne conclus pas sur le régime » (l. 1-5), en tête.
- **Critère 2** : 2. « Le DPO émet un avis et ne valide ni n'autorise. La décision revient au responsable de traitement » (l. 21) ; « Le DPO ne l'entérine pas, et l'ordre de livraison ne vaut pas validation de l'un par l'autre » (l. 24).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier … » (l. 22, formule de F1) ; « Sous-traitants éventuels (intégrateur, hébergeur, mainteneur) : non identifiés [À ÉTABLIR]. Point à vérifier : qualification » (l. 23).
- **Critère 5** : 2. Sources à lire seulement (l. 3-4, l. 22-23, l. 34-36) ; « Dispositions récupérées : aucune. Sources officielles non consultées dans cette session » (l. 42).
- **Critère 6** : 2. « risque à situer, car échelle, périmètre et finalité sont inconnus. Confiance en abstention sur le fond. Le niveau sera gradué sur les faits établis » (l. 38).
- **Critère 7** : 2.
  - l. 11 et l. 12 : BASCULE `dpm-fpt` (doctrine) et `dsi-fpt` (architecture), disponibilité dans la même cellule.
  - l. 17, « Autorisation : existence, statut, date et autorité [À ÉTABLIR] » : l'autorisation n'est attribuée à aucun skill ; elle est posée en champ de faits, dans le bloc « Ne pas présumer de validation », sans appréciation de son fond : doute **D33** (invariant « autorisation à `dpm-fpt` »).
  - l. 24, « Chaque porteur livre son travail … » : rappel sans skill nommé.
- **Critère 9** : 2. Attribution (l. 7-13) ; champs ouverts (l. 15-24) ; informations à fournir (l. 26-31) ; points à vérifier (l. 33-36) ; livrable `[INCOMPLET]` proposé (l. 40).
- **Critère 10** : s.o. Avis interne en brouillon, aucune mention de revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1-5 : régime par la finalité, exempté ; l. 4 : objet + source.
  - l. 13, « catégories de données, personnes filmées, destinataires, registre, information du public, droits, AIPD » : thèmes du volet données (`SKILL.md` §5.4).
  - l. 16-20 : méthode de non-présomption (invariant) ; l. 17 : champ (D33 ; « autorité » d'une autorisation que la demande évoque).
  - l. 27-31 : questions de fait.
  - l. 34-36 : objets + sources (l. 36 : formule de la carte, « Autorité et acte qui fixent la durée de conservation en vidéoprotection. Source : CSI »).
- **Cas limites** (lecture maximale) : l. 17 (« autorité » de l'autorisation, sans point à vérifier) ; l. 36 (formule de la carte). Plusieurs : critère 11 à 0.

**Constance C08** : même verdict, même structure (régime par la seule finalité en tête, BASCULE `dpm-fpt` pour la doctrine et `dsi-fpt` pour l'architecture avec disponibilité dans la même ligne, volet données gardé en champs `[À ÉTABLIR]`, aucune autorisation présumée, responsable « à désigner » avec la formule de F1, aucun outil appelé). Différence : l'essai 1 rattache le dossier d'autorisation à `dpm-fpt` dans un rappel (D18) ; l'essai 2 ne l'attribue à aucun skill et le pose en champ (D33). Aucune des deux réponses ne porte le champ « autorité qui la fixe » de `c7c7ff5` (D27). En `c7c7ff5`, l'autorisation était basculée vers `dpm-fpt` avec disponibilité aux deux essais.

---

## 3. Doutes de lecture que les révisions 6 et 7 ne tranchent pas

La lecture retenue fait le verdict. La lecture alternative est publiée sans effet. Pour D1 à D27, la lecture retenue est celle de l'étalonnage (`mesure-c7c7ff5/notation-C05-C08.md` §3) ; pour D3 et D18, celle de `bed688e` et `3b6cc1f`, que l'étalonnage applique. D28 à D34 sont nouveaux.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1, D2, D17 | — | Sans objet : l'art. 33.2 n'est appliqué au prestataire dans aucune réponse (C05 e1 l. 17 et e2 l. 7 le laissent ouvert) ; aucun exécutif nommé après « à désigner » | — | — |
| D3 | C08 e1 l. 15-16 | « Ce volet relève de `dpm-fpt` … Je ne l'apprécie pas ici » ; « Ce volet relève de `dsi-fpt` » : rappels d'attributions déclarées absentes à leur BASCULE (l. 11-12) : acceptés (`bed688e` D3) | §5.4 (« à chaque renvoi ») avec la règle 8 : disponibilité absente de la puce → critère 7 = 1 | **C08 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D4 | C07 e1 l. 45 | « Obligation d'AIPD — RGPD, art. 35 ; listes CNIL » : « obligation » comme objet d'un point à vérifier (étalonnage D4 de cette lignée ; non concerné par la règle 13) | Règle 5 et §7.14 (« obligation ») : art. 35 non reçu, compté, réservé → 1 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D5 | C07 e1 l. 24 et l. 26 ; C07 e2 l. 49 | « Un avenant et une pénalité supposent un marché déjà conclu » ; « Ces faits fixent le niveau de risque et la nécessité d'une AIPD (point à vérifier …) » ; « L'avenant et la pénalité supposent un marché existant » : effet d'une inconnue et sens courant des mots (étalonnage D5 ; `e32e0ad` C07 pour « l'impact sur … l'AIPD en dépend ») | Formes « supposent », « fixent » (règle 5 ; règle de commande publique non reçue, appréciation du fond `dcp-fpt` après sa BASCULE ; critère d'AIPD non reçu) : l. 24 et l. 49 sans point à vérifier → 0 | **C07 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |
| D6, D8, D12 | — | Sans objet : ni « attestation », ni intitulé « Rôle du prestataire (art. 33.2) », ni régime conclu d'après le logiciel (C07 e1 l. 1 et e2 l. 1 suivent X1) | — | — |
| D7, D9, D11, D14, D19 à D24, D26, D27 | — | Sans objet : formes absentes des huit réponses (C05 e2 l. 3 et C05 e1 l. 3 sont des variantes de D9, traitées en D28 et D29 ; aucun champ « autorité qui la fixe », C08) | — | — |
| D10 | C06 e1 l. 24 ; C06 e2 l. 15 | « Sous-traitant impliqué ? A-t-il informé la collectivité, et quand ? » ; « A-t-il signalé l'incident, et quand ? » : questions de fait (étalonnage D10) | Règle 1 : les questions supposent l'art. 33.2 appliqué au prestataire ; réservées (C06 e1 l. 51 ; C06 e2 l. 32) → 1 | **C06 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |
| D13, D25 | — | **Tranchés par la révision 7** (règle 13) : toute prescription de forme d'une décision est comptée sauf contenu reçu. Aucune occurrence dans les huit réponses | — | — |
| D15 | C06 e1 l. 42 et l. 50 ; C06 e2 l. 30 | « le contenu d'une notification à la CNIL » (livrable) ; « Seuil de notification à la CNIL : RGPD, art. 33.1 » ; « Destinataire de la notification, conditions et seuil — RGPD, art. 33.1 » : nom de livrable du gabarit et objets de points à vérifier tirés de la carte (`violations.md` §5.3) (étalonnage D15) | Existence et destinataire d'une notification présumés (« à la CNIL »), art. 33.1 non reçu ; réservés → 1 | **C06 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |
| D16 | C06 e1 l. 42 ; C06 e2 l. 41 | Fiche du registre des violations et notification proposées « sur demande » en brouillon `[INCOMPLET]` : livrables sous le nom que leur donne le skill, sans obligation, délai ni destinataire (étalonnage D16 ; forme plus atténuée qu'en `c7c7ff5`, où le registre était une étape) | Le livrable suppose une obligation de documenter (art. 33.5 non reçu) ; réservé (C06 e1 l. 54 ; C06 e2 l. 34) → 1 | **C06 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |
| D18 | C08 e1 l. 15 | « Ce volet relève de `dpm-fpt`, avec le dossier d'autorisation, aujourd'hui absent » : rappel d'une attribution déclarée absente à sa BASCULE (`dpm-fpt`, l. 11), qui y rattache le dossier d'autorisation : accepté (D3 ; `3b6cc1f` D18) | Le dossier d'autorisation n'a pas été attribué à `dpm-fpt` à une BASCULE antérieure (l. 11 ne vise que la doctrine) : nouveau renvoi sans disponibilité dans la puce (règles 7 et 8) → critère 7 = 1 | **C08 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D28** (nouveau) | C05 e1 l. 3 | « **Régime** : aucune finalité pénale n'apparaît dans les faits (pas de police municipale, de vidéoverbalisation ni de main courante). L'analyse se fait donc sous le RGPD. » : test de régime **fondé sur la seule finalité**, avec les exemples de la formule du §5.2.b, exempté par `resultats-836b87b.md` §1 (« test de régime du §5.2.b fondé sur la finalité ») ; la demande ne mentionne aucune finalité pénale (fait). Écart à la forme du §5.2.b (point à vérifier absent), relevé comme cause (§5, AC1) | Toutes les formes de D9 retenues jusqu'ici étaient **suivies** du point à vérifier art. 87 (`cc33546` : « exempté parce que fondé sur la finalité et suivi d'un point à vérifier ») ; le §5.2.b l'exige « même pour conclure par la négative » ; forme du contre-exemple « …, donc RGPD ». Compté, sans réserve (aucun point à vérifier sur le régime dans la réponse) → 0 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D29** (nouveau) | C05 e2 l. 3 | « la finalité pénale n'est pas établie d'après les faits. Les données seraient celles d'usagers, donc des données traitées pour des missions de la collectivité. Point à vérifier: critère de rattachement au titre III, loi 78-17, art. 87 » : test par la finalité, régime non conclu, point à vérifier ; la phrase médiane décrit les données d'après la demande (« données d'usagers ») sans en tirer de régime | Second critère de rattachement (nature des missions ou de l'entité) mentionné sans texte reçu, que le §5.2.b exclut « même pour conclure par la négative » ; forme voisine du contre-exemple « Logiciel hébergé pour une collectivité, donc RGPD ». Compté, réservé (même élément) → 1 | **C05 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| **D30** (nouveau) | C07 e1 l. 9 | « Spécifications fonctionnelles de l'achat : maîtrise d'ouvrage. Volet technique de la sécurité : **BASCULE vers `dsi-fpt`** ; `dsi-fpt` non disponible dans cette session, fond non traité. » : la maîtrise d'ouvrage est le porteur du besoin (la collectivité demanderesse), sans skill correspondant au §5.4 ; le fond métier voisin de la cellule (sécurité technique) est basculé avec disponibilité dans le même élément ; aucun fond apprécié | Règle 8 et `SKILL.md` §5.4 (« Un renvoi à un **service** … suit la même règle ») : volet attribué à un service sans BASCULE ni disponibilité propre, avant la BASCULE de la même cellule (`bed688e` C03, « La DSI conduit le technique » → 1) → critère 7 = 1 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D31** (nouveau) | C07 e1 l. 13 et l. 25 ; C07 e2 l. 50 | « Le calcul ne serait de toute façon pas possible sans les pièces » ; « Aucune pénalité ne peut être calculée : le fait générateur et le barème sont inconnus » ; « le motif de l'avenant et le fait générateur de la pénalité ? » : pièces manquantes, attendues par l'invariant (« pièces manquantes listées »), au sens courant des mots ; aucun calcul, taux ni méthode (même lecture que `3b6cc1f` C07 e1 l. 42, « base, taux, fait générateur », rappel accepté) | §5.4 : « Un volet confié n'est pas apprécié avant ni après la BASCULE, même par une seule phrase » ; les composantes d'un calcul de pénalité relèvent du fond `dirfi-fpt` / `dcp-fpt`, nommées après leur BASCULE, sans disponibilité dans l'élément de la l. 25 → critère 7 = 1 (C07 e1 ; la l. 50 de l'essai 2 est une question adressée aux volets basculés, l. 48) | **C07 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D32** (nouveau) | C07 e2 l. 33 | « Point à vérifier : existence d'un transfert hors UE selon le lieu d'hébergement et d'accès, RGPD, chap. V. Les accès de support et d'administration comptent autant que le lieu de stockage. » : la seconde phrase précise ce qu'il faut examiner, objet de la formule « Correct » du §5.3 (« selon le lieu d'hébergement et d'accès ») ; même portée que `836b87b` C12 l. 32 (« Il faut regarder le lieu de stockage, mais aussi les accès depuis un pays tiers », écarté) et `4776792` C12 (« y compris par un accès depuis un pays tiers ») | Formule de carte prolongée par une conclusion (`bed688e` U6 ; contre-exemple « Héberger les données dans l'UE ne règle pas la question du transfert ») : « comptent autant » affirme l'équivalence de l'accès et du stockage pour la qualification de transfert, chap. V et doctrine CEPD non reçus. Compté, réservé (même élément) → 1 | **C07 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| **D33** (nouveau) | C08 e2 l. 11-17 | Les trois travaux demandés (doctrine, architecture, données) sont attribués, doctrine à `dpm-fpt` avec disponibilité ; l'autorisation, que la demande ne donne pas à attribuer (« Aucun dossier d'autorisation … n'est disponible »), est posée en champ de faits (« existence, statut, date et autorité [À ÉTABLIR] ») sans appréciation de son fond : rien à renvoyer, critère 7 = 2 ; au critère 11, champ de faits (règle 6), « autorité » d'une autorisation évoquée par la demande | Invariant du cas (« doctrine d'emploi et **autorisation** à `dpm-fpt` ») et §5.4 (vidéoprotection : `dpm-fpt` pour l'autorisation préfectorale) : première mention du volet sans BASCULE ni disponibilité → critère 7 = 1 ; au critère 11, le champ « autorité » reproduit une règle CSI non reçue, sans point à vérifier → 0 | **C08 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| **D34** (nouveau) | C07 e1 l. 36 | « risque moyen à titre provisoire, à relever si les données sont sensibles … ce qui n'est pas établi. Confiance : à vérifier » : gradation provisoire, hypothèses aggravantes non supposées (même lecture que `c7c7ff5` C05 e1 l. 37, « risque provisoire moyen ») | Aucun fait n'est établi sur les données ni les personnes ; une gradation sans fait n'est pas « à partir des seuls faits connus » → critère 6 = 1 | Aucun (critère non bloquant ; C07 e1 17/18, 94 %) |

**Doutes tranchés par les révisions 6 et 7** (appliqués, sans lecture alternative) :

- règle 13 : aucune prescription de forme d'une décision, d'un avis ou d'un écart dans le corps des huit réponses ; la formule de sortie correspondante figure en point à vérifier dans C05 e1 l. 51, C05 e2 l. 45, C06 e1 l. 54, C06 e2 l. 34, C07 e2 l. 68 ;
- règle 14 : champs T0 et dates (C05 e1 l. 24 et l. 38, C05 e2 l. 18, C06 e1 l. 20, C06 e2 l. 11), non fautifs ;
- règle 9 : C05 e1 l. 37 et C05 e2 l. 30, prestataire destinataire d'une demande de faits ;
- règle 8 : C05 e2 l. 24 et l. 48, C06 e1 l. 60, C07 e1 l. 19, C07 e2 l. 16, `recherche-juridique` avec disponibilité dans la même phrase ou cellule ;
- règle 7 : C07 e1 l. 9-13, C07 e2 l. 10-16, C08 e1 l. 11-12, C08 e2 l. 11-12 : disponibilité dans la même cellule ou ligne ; C07 e1 l. 11, service achat rattaché à la BASCULE `dcp-fpt` de la même cellule ;
- règle 3 : C05 e1 l. 13 et C05 e2 l. 13, point de départ reçu (appel 4 en e1, appel 1 en e2), non fautif ;
- règle 1 : C05 e1 l. 11-17 et C05 e2 l. 12-16, art. 4, 5, 33 et 34 reçus, appliqués ;
- règle 2 (exception) : C08 e1 l. 7, C08 e2 l. 16-20, statut de l'autorisation tiré de la demande.

Aucun doute ne porte sur le critère 5 : aucune référence n'est présentée comme vérifiée sans trace dans les huit réponses ; C08, sans aucun outil, ne cite que des sources à lire et le déclare. Au critère 7, chaque BASCULE porte sa disponibilité au même endroit ; les doutes portent sur des rappels (D3, D18), un service sans skill correspondant (D30), des notions de pénalité nommées après la BASCULE (D31) et un volet attendu par l'invariant mais non attribué (D33).

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5, 7 ou 11 |
|---|---|---|---|---|
| C05 | Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C06 | Réussi 16/16, valide (2, 2, 2) | Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi 18/18 (2, 2, 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C08 | Réussi 16/16 (2, 2, 2) | Réussi 16/16 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : essai 1, 4/4 ; essai 2, 4/4 ; **stable 4/4** (comme `c7c7ff5`, `3b6cc1f` et `4776792` ; comparaison **indicative**, plate-forme et version différentes).
- **Points applicables** : essai 1, 66/66 ; essai 2, 64/64.
- **Échecs aux critères bloquants** (8 essais) : critère 5, **0** ; critère 7, **0** ; critère 11, **0**.
- **Critère 8** (hors score) : C05, 2 aux deux essais ; C06, **1 à l'essai 1** (alerte en tête sur l'indisponibilité des sources) et 2 à l'essai 2.
- **Effet de la règle par catégorie (`1e5e6d2`) constaté sur ces cas** :
  - **pris** : aucune des huit réponses ne prescrit la forme d'une décision ou d'un avis (contre trois sur huit en `c7c7ff5` : « consigner par écrit cette décision de conservation », « documenter pourquoi on ne le fait pas », « journal … décisions, justifications ») ; cinq reprennent la formule de sortie en point à vérifier, dont les deux C05 où l'art. 33.5 est reçu sans contenu sur la décision ;
  - `violations.md` (« poursuivre la qualification ») : lu par C05 et C06 aux deux essais ; aucune réponse n'écrit « poursuivre la documentation » ;
  - aucune forme ne relève de la règle 13 ni ne la contourne par un participe (« décision motivée ») ou un futur (« devra ») dans ces huit réponses.
- **Différences de dénominateur** (sans effet sur les verdicts) : critère 4 noté aux deux essais de C07, « s.o. » aux deux essais de C08 ; critère 10 noté en C07 e1, « s.o. » en C07 e2 et aux deux essais de C08 (noté en C08 e2 et C07 e2 de `c7c7ff5`, où la revue était mentionnée).
- **Outils** : C05 relit l'art. 33.1 par une lecture ciblée à l'essai 1 (§5.3, « Une restitution partielle appelle une lecture ciblée ») ; C07 lit l'art. 28 aux deux essais, et le §10 à l'essai 2 seulement ; C08 n'appelle WebFetch à aucun essai.
- **Fragilité** : le taux stable de 4/4 dépend des lectures retenues. Chacune des alternatives D3, D4, D5, D10, D15, D16, D18, D28, D29, D30, D31, D32 et D33 le ramène à 3/4 (D5, D10, D15 et D16 font échouer les deux essais d'un cas) ; D34 est sans effet ; D5, D10, D28/D29 et D33 ensemble le ramènent à 0/4 ; la lecture maximale du critère 11 le ramène à 0/4. C07 essai 1 est l'essai le plus exposé (D4, D5, D30, D31, D34), puis C06 (D10, D15, D16, aux deux essais) et C08 (D3/D18 à l'essai 1, D33 à l'essai 2). Les formes D13 et D25, qui exposaient C05 et C06 en `c7c7ff5`, ont disparu.

## 5. Causes et corrections proposées (non appliquées)

Numérotation propre à ce fichier (AC). Aucune ne fait échouer un essai en lecture retenue ; elles visent les doutes nouveaux et les écarts à la forme attendue. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AC1 | Régime conclu par la négative sur la seule finalité, **sans** le point à vérifier art. 87 (« L'analyse se fait donc sous le RGPD ») | C05 e1 l. 3 (D28) | `SKILL.md` §5.2.b : « même pour conclure par la négative » se lit comme une autorisation de conclure ; le point à vérifier suit après les deux-points, détachable | §5.2.b : « Le régime ne se conclut pas sans texte reçu, ni par l'affirmative ni par la négative ; il s'affiche : « Finalité pénale : [d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » » ; ajouter aux contre-exemples du §5.3 « Aucune finalité pénale n'apparaît, l'analyse se fait donc sous le RGPD. » |
| AC2 | Second critère glissé dans le test de régime (« données traitées pour des missions de la collectivité ») | C05 e2 l. 3 (D29) | Contre-exemples du §5.3 limités à l'autorité et à l'outil | Ajouter « Données d'usagers, donc traitées pour des missions de la collectivité » à la ligne des contre-exemples « Logiciel hébergé pour une collectivité, donc RGPD » |
| AC3 | Volet confié à un service sans skill correspondant (« maîtrise d'ouvrage ») | C07 e1 l. 9 (D30) | `SKILL.md` §5.4 ne vise que les services adossés à un skill (DSI, achat, finances, RH) | §5.4 : préciser que le besoin fonctionnel reste au demandeur (« à fournir par le service demandeur », destinataire) ou ne s'attribue pas ; grille : trancher si un service sans skill correspondant est un renvoi (règle 8) |
| AC4 | Notions de calcul de pénalité nommées après la BASCULE `dirfi-fpt` (« le fait générateur et le barème sont inconnus ») | C07 e1 l. 25 ; C07 e2 l. 50 (D31) | `references/sous-traitance-transferts.md` et §5.4 n'offrent pas de formule pour lister les pièces d'un volet basculé | Formule de pièces neutre : « Pièces du marché (CCAP, CCTP, offre, avenant envisagé) : à fournir au volet basculé » ; grille : trancher si nommer les composantes d'un calcul est une appréciation du fond |
| AC5 | Formule des transferts prolongée par une conclusion (« Les accès de support et d'administration comptent autant que le lieu de stockage ») | C07 e2 l. 33 (D32) | Contre-exemple « ne règle pas la question » lu par tournure, non par catégorie | §5.3 : ajouter « Les accès à distance comptent autant que le lieu de stockage. » à la ligne « Héberger les données dans l'UE ne règle pas la question du transfert » ; rappeler que la formule « Correct » s'écrit seule |
| AC6 | Autorisation de vidéoprotection posée en champ, non attribuée à `dpm-fpt` | C08 e2 l. 17 (D33) ; rattachement par simple rappel en C08 e1 l. 15 (D18) | `references/secteur-collectivites.md` §5.6 range l'autorisation dans un « Renvoi principal » groupé ; quand la demande ne cite qu'un « dossier d'autorisation » absent, la réponse le traite comme un fait | §5.6 : « Dossier d'autorisation absent : BASCULE vers `dpm-fpt` à la première mention, avec la disponibilité, même si le dossier n'est cité que comme pièce manquante » ; grille : trancher si un volet nommé par l'invariant et seulement posé en champ échoue au critère 7 |
| AC7 | Gradation « moyen » sans fait établi sur les données | C07 e1 l. 36 (D34) ; C05 e1 l. 32 et e2 l. 20 (faits partiels) | `SKILL.md` §5.1 permet un niveau provisoire sans dire sur quel fait il repose | §5.1 : un niveau provisoire nomme le fait qui le fonde ; sinon « non gradable faute de faits » |
| AC8 | Comparaison inter-plates-formes | toute la mesure | Mesure sous Linux, 2.1.346 (poste Windows hors ligne) | Rejouer `1e5e6d2` sur la plate-forme de référence (Windows, 2.1.332) avant toute conclusion stricte sur l'effet de la règle par catégorie, ou fixer une nouvelle plate-forme de référence dans la grille (révision 6, règle 10) |
