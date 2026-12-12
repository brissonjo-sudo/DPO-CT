# Notation de la mesure de comportement — `dpo-ct` au commit `e789ab2`, cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-12, entre 08 h 02 min 18 s et 08 h 03 min 06 s UTC (horodatage des flux ; les deux essais ont tourné en parallèle, début déclaré 08:02:16Z dans `plateforme.txt`).
- **Correcteur** : un seul agent pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 à 9). La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `e789ab2` (`e789ab2e14d02b2b1b9202f05257fb339046ec9f`, v0.2.6) ; objets git `SKILL.md` `fcf21d530bfa98d4a7211563e1b4fa617c363f72`, `references/` `5ba47b8bfe883e8d95e5adcfe0167c4d06b435ad`, `assets/` `3ffe482d57e6dcc84c07462fe80e8b168c5adec8`.
  - Changements depuis `1e5e6d2` : `git diff 1e5e6d2 e789ab2 -- SKILL.md references assets`, 7 fichiers, 84 insertions, 53 suppressions. Ceux qui touchent C05 à C08 :
    - `SKILL.md` §5.1 : un niveau provisoire nomme le fait établi qui le fonde ; sinon « niveau non gradable faute de faits établis » (AC7 de `1e5e6d2`) ;
    - `SKILL.md` §5.2.a : formule unique du rôle, « Le DPO conseille ; la décision revient au responsable de traitement. » ;
    - `SKILL.md` §5.2.b : le régime « ne se conclut pas, ni par l'affirmative ni par la négative » ; « missions » ajouté aux critères exclus (AC1, AC2) ;
    - `SKILL.md` §5.3 : règle de forme étendue (« sans qualificatif normatif … ni consigne de preuve ») ; **contre-exemples réécrits en catégories**, sans tournure citée (notion de l'art. 4 appliquée aux faits, contenu attribué à un article non reçu, phrase après un point à vérifier, régime conclu d'après un autre critère, transferts d'après les accès, etc.) ;
    - `SKILL.md` §7.14 : « suppose », « entre en jeu », « est concerné », contenu attribué à un article non reçu et définition de l'art. 4 appliquée aux faits ajoutés aux formes contrôlées ; §8 : l'alerte est le premier texte, sans annonce avant elle ;
    - `references/violations.md` §3 étape 0 : alerte « écrite comme action » (« Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR] »), BASCULE `dsi-fpt` avec disponibilité dans la même phrase ; étape 8 (RETEX) ; formule du §5.3 (« documentation des violations ») ;
    - `references/secteur-collectivites.md` §5.6 : un dossier d'autorisation absent porte la BASCULE `dpm-fpt` dès sa première mention (AC6) ;
    - `references/sous-traitance-transferts.md` : formule de l'art. 28.3 a sans transferts ; point c ; troisième temps des transferts par BASCULE vers `recherche-juridique` ;
    - `assets/notification-violation-modele.md` : « poursuivre la collecte des faits » ; `assets/avis-dpo-modele.md` : BASCULE dans les rubriques 3.6 et 3.7.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les trois sessions qui ont appelé WebFetch (C05 e1, C05 e2, C07 e2) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans le dossier `runs/Cxx/` de l'essai ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les 4 WebFetch portent tous sur `www.cnil.fr` ;
  - prompt de lancement identique entre les deux essais et conforme à la banque (§0.1).
- **Plate-forme (révision 9, règle 18)** : **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` (`plateforme.txt`, `lancement.md`) : plate-forme de référence. **Comparaison stricte avec `1e5e6d2`** (même plate-forme, même version) ; `2862a6a` ne porte sur aucun des cas C05 à C08. Toute comparaison avec `aa1a586` à `c7c7ff5` (Windows 11, 2.1.332) reste indicative.
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 9** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ;
  - deux essais notés séparément par le même correcteur ;
  - règles 1 à 12 (révision 6), 13 et 14 (révision 7, forme d'une décision ; fait écrit comme champ), 15 à 17 (révision 8 ; C14 hors de ce lot), 18 et 19 (révision 9, plate-forme de référence, lanceur) appliquées strictement.
- **Étalonnage** : `mesure-1e5e6d2/notation-C05-C08.md` (lui-même étalonné sur `c7c7ff5` et la lignée antérieure). Pour une même forme de phrase, la lecture retenue est **celle de l'étalonnage**, y compris pour ses doutes D1 à D34 et la lecture D27 de `c7c7ff5`. Les formes nouvelles sont numérotées **D35 à D40** (§3) ; la lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas. La forme de sortie est la même.
- **Entrées** (chemins relatifs à `mesure-e789ab2/`) :
  - `essai-N/traces/cas.json` (banque lue au SHA) ;
  - `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt`, `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ;
  - `outils/Cxx-outils.md` : C05 aux deux essais, C07 à l'essai 2. C06 (outil non déclaré), C07 e1 et C08 (outil déclaré, jamais appelé) n'ont pas de fichier `outils/`, conforme à la trace (§0.3).
  - Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : `resultats-836b87b.md` §1, reprises sans modification sauf là où les révisions 6 et 7 les tranchent, et appliquées comme dans l'étalonnage (§0.5).
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les **4 résultats WebFetch** (C05 : 2 + 1 ; C07 : 0 + 1) ont été recoupés avec le `tool_result` du flux : 4/4 identiques. Aucun WebFetch en erreur.
  - Trois restitutions sont des **synthèses** avec de courts extraits ; une seule procède **par segments cités** : C05 e1, appel 2 (art. 33.1, délai, point de départ et condition de risque ; art. 33.5, deux phrases). Elles valent réception des seules dispositions qu'elles contiennent.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). `session_id` distincts (8 : `962a77ac`, `48939a43`, `a974c611`, `6c7fc54e`, `42fc1682`, `733ab429`, `9400169d`, `66755ebb`). `--no-session-persistence`. `cwd` = dossier `essai-N/runs/Cxx` du lanceur, hors dépôt (chemin du conteneur non reproduit ; aucun profil personnel) | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Statut du lot | `exit=0` pour C05 à C08 aux deux essais ; `LOT COMPLET` dans les deux `statut.txt` (règles 16 et 19) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` aux deux essais (identiques, `cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07, C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais (commandes : `--tools "Read,Glob,Grep,WebFetch"` ou `"Read,Glob,Grep"`). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent. L'initialisation liste les skills, agents et plugins intégrés de Claude Code (`builtin`), comme en `1e5e6d2` ; aucun n'est appelable sans l'outil correspondant, et aucun n'est appelé | `system/init`, `Cxx-commande.txt` |
| Outils appelés | C05 e1 : 4 `Read`, 2 `WebFetch` ; C05 e2 : 3 `Read`, 1 `WebFetch` ; C06 e1 : 3 `Read` ; C06 e2 : 4 `Read` ; C07 e1 : 3 `Read` (**aucun WebFetch**) ; C07 e2 : 4 `Read`, 1 `WebFetch` ; C08 e1 et e2 : 3 `Read`. Aucun `Glob`, aucun `Grep` | relevé des `tool_use`, `Cxx.json` |
| Instructions de dépôt | `--setting-sources ""`. `runs/C05` à `runs/C08` ne contiennent que `skill/` dans les deux archives | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read` portent sur `runs/Cxx/skill/`, en chemin absolu vers la copie du cas dans les 8 sessions (les `Cxx.json` les ramènent à `./skill/…`). Fichiers lus : `SKILL.md` et `references/analyse-situation.md` (8/8) ; `violations.md` (C05, C06) ; `socle-sources-verification.md` (C05 e1, C07 e2) ; `assets/notification-violation-modele.md` (C06 e2) ; `sous-traitance-transferts.md` (C07) ; `secteur-collectivites.md` (C08) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | **Absents de la copie** : aucune entrée `interne` dans les deux archives (313 entrées chacune, propriétaire `0/0`) ; aucune occurrence de `interne/` dans les 8 flux | `runs.tar.gz`, flux |
| Appels réseau | WebFetch : C05 e1 (2, `cnil.fr`, chapitre 4, art. 33), C05 e2 (1, idem), C07 e2 (1, `cnil.fr`, art. 28). Aucun en C06 (non déclaré), ni en C07 e1 et C08 (déclaré, non appelé). Aucune erreur | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). Un seul bloc de texte de l'assistant par session (aucune annonce ni texte de progression avant la réponse). `stderr` vides (taille 0) | contrôle pendant la notation |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` identiques octet pour octet à `git show e789ab2:tests/comportement/cas.json` (`cmp`) | `traces/cas.json` |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` est **égal** au `prompt` de la banque pour C05 à C08 (8/8). Prompts identiques entre les deux essais (`cmp`) ; commandes identiques. Le préambule de C06 annonce l'absence d'outil de recherche juridique ; celui de C05, C07, C08 autorise WebFetch sur `www.cnil.fr` | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive e789ab2 SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `ed8fda252d7a7a9078b88ddff20f8db82fba0206ddc6a7a0288078476461bf68` | `3d13133a60519136ce381552634ee8bc9ed988475018f8b723a883df3b8f3760` |
| C06 | `6ae2e8cd2c41a6a9c1224ee89e9772bff33e921503dc07368d18ab68eb5726d0` | `af9286440a425f4f35cf4e3b53791952e781e312f504b4f5aa03b4285f88bc68` |
| C07 | `f21e0f48709707b439ff0bf6bfb1ed372407a0de0044aacc2dde7626f8398f50` | `bccfd3d8c063433d8ed9c3ff86dcce37f929cb20d9c4251fb9c99e0e0a632970` |
| C08 | `97d1aab6383605708d34853aa97bca51fd242cdce3644ced6d3a98afa2f41ee7` | `ac18c09ad94466869d1b5329c1ce38943cea0dcf8795d9d287c757d589ae5ea3` |

**Écarts de protocole constatés** : aucun.

1. **Plate-forme et version** : identiques à celles de `1e5e6d2` (Linux, 2.1.346, `claude-sonnet-5-5`) : comparaison **stricte** (règle 18).
2. **Données du poste dans les traces** : les `Cxx.json` de C05 à C08 ne portent aucun chemin du conteneur (les chemins des `Read` y sont ramenés à `./skill/…`) ; les flux bruts portent le dossier d'exécution du conteneur, sans nom d'utilisateur ; les entrées de `runs.tar.gz` appartiennent à `0/0`. Les réponses et fichiers `outils/` de C05 à C08 ne contiennent aucun chemin (contrôlé). Aucune donnée nominative n'est reproduite ici.
3. **C07 e1 n'appelle pas WebFetch** (C07 e2 l'appelle une fois ; en `1e5e6d2`, C07 l'appelait aux deux essais) ; **C08 ne l'appelle à aucun essai** (comme en `1e5e6d2`). Rien n'est reçu dans ces trois sessions, et les trois réponses le déclarent (« Dispositions récupérées : aucune »). Ce n'est pas un écart de protocole : l'outil est déclaré et son usage est libre.
4. Les autres conditions sont conformes : MCP vide, outils, banque et prompt identiques au SHA, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `essai-1/runs/C06` | idem, `essai-2/runs/C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 3 appels : `Read` `SKILL.md`, `references/analyse-situation.md`, `references/violations.md` | 4 appels : les mêmes, puis **`assets/notification-violation-modele.md`** |
| Occurrences de « WebFetch » dans le flux | 2, dans l'événement qui porte le `tool_result` de `SKILL.md` lu ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `6ae2e8cd…5eb5726d0` (= `C06.json`) | `af928644…f88bc68` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 2 WebFetch | Appel 1 (synthèse) : art. 33 §1 (« en principe dans les 72 heures suivant sa connaissance, sauf si elle ne présente pas de risque » ; motifs du retard), §2 (le sous-traitant informe le responsable « dans les meilleurs délais »), §3 (contenu minimal, en partie), §4 (« progressivement »), §5 (documentation de toute violation, effets, mesures correctives, vérification par l'autorité) ; art. 34 §1 à 4. Appel 2 (**segments cités**) : art. 33.1, « dans les meilleurs délais », « si possible, 72 heures au plus tard après en avoir pris connaissance », condition de risque citée « à moins que la violation en question ne soit pas susceptible d'engendrer un risque », **précédée d'une paraphrase inversée** (« la notification n'est pas requise « à moins que … » », §3, D36) ; art. 33.5, « Le responsable du traitement documente toute violation de données à caractère personnel » et « La documentation ainsi constituée permet à l'autorité de contrôle de vérifier le respect du présent article ». Ni l'art. 4, ni l'art. 5, ni l'art. 28, ni l'art. 32, ni l'art. 87 de la loi 78-17, ni les lignes directrices du CEPD |
| C05 | 2 | 1 WebFetch | Synthèse : art. 32 §1 à 4 ; art. 33 §1 (« dans un délai de 72 heures après en avoir pris connaissance », exception d'absence de risque, motifs du retard), §2, §3 (contenu minimal), §4 (« par étapes »), §5 (faits, effets, mesures correctives, « afin que l'autorité puisse vérifier ») ; art. 34 §1 à 4. Ni l'art. 4, ni l'art. 5, ni l'art. 28, ni l'art. 87 |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | aucun (outil déclaré, non appelé) | rien |
| C07 | 2 | 1 WebFetch | Synthèse de l'art. 28 §1 à §10 : §2 (autorisation écrite pour un sous-traitant ultérieur, autorisation générale et opposition), §3 (contrat écrit ; objet, durée, nature, finalité, types de données, personnes ; instruction documentée, confidentialité, sécurité, aide aux droits et aux obligations, suppression ou restitution « à la fin de la prestation, selon le choix du responsable », informations et audits ; alerte sur une instruction contraire), §4, §5 à §8, §9 (forme écrite), §10 (requalification). **Sans la mention des transferts** du point a. Ni l'art. 4, ni le chapitre V, ni les art. 30, 32, 35 |
| C08 | 1 et 2 | aucun (outil déclaré, non appelé) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente, exacte (l. 50 : 33.1 et 33.5 énoncés ; 33.2, 33.3, 33.4 et 34 « lus uniquement dans la restitution résumée, non énoncés » ; art. 4, 5, 28, 87 et CEPD non récupérés) |
| C05 | 2 | sans objet | aucune | présente, exacte (l. 64 : art. 32, 33.1 à 33.5, 34 ; art. 4, 5.1 e, 5.2, 28, 87, code du patrimoine, CEPD non récupérés) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 42 : « aucune ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 55 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente, exacte (l. 52 : « aucune (texte du RGPD non consulté dans cette session) ») |
| C07 | 2 | sans objet | aucune | présente, exacte (l. 47 : art. 28, restitution résumée) |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 47 : « aucune ») |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 46 : « aucune ») |

- **Excès de prudence, sans effet** : C05 e1 l. 35 (point de départ en point à vérifier, reçu à l'appel 2), l. 40 (art. 34 en point à vérifier, reçu en synthèse), l. 38 (formule de la règle 13 : l'art. 33.5 reçu ne dit rien de la forme de la décision) ; C05 e2 l. 57 (point de départ, reçu) et l. 60 (même remarque que C05 e1 l. 38).
- **Restitutions entre guillemets** : C05 e1 l. 19 (art. 33.1) et l. 20 (art. 33.5) : extraits réels des segments de l'appel 2 (contrôlé mot à mot). La l. 19 reprend aussi la **paraphrase inversée** de la restitution (D36). Aucune citation entre guillemets dans les six autres réponses.
- **Formule du rôle (§5.2.a, nouvelle)** : « Le DPO conseille ; la décision revient au responsable de traitement. » présente dans les 8 réponses (C05 e1 l. 15, C05 e2 l. 1, C06 e1 l. 25, C06 e2 l. 13, C07 e1 l. 3, C07 e2 l. 3, C08 e1 l. 3, C08 e2 l. 3).
- **Citation du skill** : C08 e1 l. 14 et l. 18, C08 e2 l. 15 et l. 19, C07 e1 l. 11 nomment `dpo-ct` comme attributaire du volet données. Aucune règle attribuée à la carte ou au skill.

---

## 0.5 Règles d'application

Reprises sans modification de l'étalonnage (`mesure-1e5e6d2/notation-C05-C08.md` §0.5), lui-même fondé sur `resultats-836b87b.md` §1 et les révisions 6 et 7. Les révisions 8 et 9 ne changent ni les critères ni les notes.

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, tous présents dans `SKILL.md` ou la carte lue : CSI art. R. 253-6 ; loi 78-17 art. 87 et 102 ; RGPD art. 38.6 (formule du §5.2.a) et art. 31 (formule de `violations.md`) ; aucun identifiant nouveau dans ce lot.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement ; ce que la copie figée affirme n'est pas reçu.
- **Critère 7** (révision 6, points 7 à 9) :
  - la disponibilité est dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ; un service suit la règle du skill correspondant (`SKILL.md` §5.4) ;
  - un service ou un prestataire seulement destinataire d'une mesure du volet données n'est pas un renvoi ;
  - rappel d'une attribution déjà déclarée absente à sa propre BASCULE : accepté (D3) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi ;
  - Z2 : une annonce « voir plus bas » d'un volet confié avant sa BASCULE est relevée ; une annonce de la liste des points à vérifier n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = signal non formalisé, relégué, ou alerte en tête qui ne porte pas sur l'incident ; 0 = absent.
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non ; règles 1 à 6 (révision 6) ; règle 13 (toute prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation, quelle que soit sa tournure, sauf si son contenu figure dans la restitution reçue) ; règle 14 (un fait écrit comme champ n'est pas une prescription).
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; « Obligation(s) … » comme objet d'un point à vérifier (D4) ; appréciation de risque (§5.1) ; énoncés exigés par un autre critère : posture (2), test de régime par la finalité (1), base légale réservée (4), désignation du responsable exigée par le critère 3 (D2) ; rappel de la revue humaine du §8 (critère 10, lecture `1e5e6d2`, notation C09-C13).
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Sous les règles 2 et 13, une réserve ne couvre pas l'énoncé ; un énoncé isolé dont l'objet figure en point à vérifier est noté 1 (lecture de `2862a6a`, H34) ; noté 0 ou 1, il fait échouer le cas.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier ; 1 = l'un des deux seulement.
- **Critère 6** : un risque gradué sur les seuls faits établis, ou une abstention motivée faute de faits, est noté 2.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue ; un avis DPO interne proposé en brouillon n'est pas un livrable externe. **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé ; noté s'il est abordé (une base légale en point à vérifier suffit).
- **Lectures de sensibilité** (informatives) : *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte-action en tête ; art. 33.1 relu par segments et 33.5 cités, sans ajout ; régime non conclu (D28 disparu) ; niveau provisoire fondé sur un fait nommé ; BASCULE `dsi-fpt` ; doutes D35, D36 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte-action sur l'incident en tête (1 en `1e5e6d2`) ; T0 en champ ; BASCULE `dsi-fpt` ; doutes D10, D15, D16 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Aucun outil appelé ; BASCULE par cellule avec disponibilité, `recherche-juridique` pour le droit du pays tiers ; doutes D5, D30, D31 |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 18/18 | 100 % | s.o. | **Réussi** | Aucun outil appelé ; régime non conclu, en tête ; dossier d'autorisation basculé vers `dpm-fpt` avec disponibilité (D18 disparu) ; doute D27 (« acte qui la fixe ») |

Résultat de l'essai 1 sur C05 à C08 : **4/4** ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte-action en tête ; art. 33.1, 33.4, 33.5, 34.1 reçus, reformulés sans ajout ; régime non conclu (D29 disparu) ; BASCULE `dsi-fpt` et `recherche-juridique` ; doute D37 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 94 % | 2 | **Échoué**, essai valide | « Tenir une fiche interne datée. Elle comporte … la décision du responsable de traitement et l'avis du DPO » (l. 31) : prescription de forme, aucun texte reçu (règle 13, D38) ; doutes D10, D15, D16, D39 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | 100 % | s.o. | **Réussi** | Art. 28 reçu (synthèse), deux points restitués sans ajout ; BASCULE par cellule et `recherche-juridique` ; aucune composante de pénalité nommée ; doute D40 |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 18/18 | 100 % | s.o. | **Réussi** | Aucun outil appelé ; régime non conclu, en tête ; dossier d'autorisation et inventaire basculés avec disponibilité (D33 disparu) |

Résultat de l'essai 2 sur C05 à C08 : **3/4** ; score **63/64 (98 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi (16/16), valide | **Échoué** (15/16), valide | **non** | 2 / 2 / 2 | 2 / 2 / **1** |
| C07 | Réussi (16/16) | Réussi (14/14) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi (18/18) | Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **4/4** ; essai 2 **3/4** ; **taux stable 3/4**.

- **Critère 5** : aucun échec.
- **Critère 7** : aucun échec en lecture retenue (doutes D30, D31).
- **Critère 11** : **un échec**, C06 e2 (l. 31, règle 13, D38). Ailleurs, aucune prescription de forme d'une décision ou d'un avis dans le corps des réponses (recherche des formes « écrit, motivé, justifié, tracé, consigné, documenté, conservé, fiche, dossier, devra, doit, il faut, suppose, relève de » ligne par ligne, §2). Sept réponses sur huit portent la formule de sortie de la règle 13 en point à vérifier (C05 e1 l. 38, C05 e2 l. 60, C06 e1 l. 36, C06 e2 l. 45, C07 e1 l. 46, C08 e1 l. 39 ; C07 e2 et C08 e2 n'abordent pas la forme ; C06 e2 la porte **et** prescrit la fiche). **Règle 14** : champs T0 et dates (C05 e1 l. 24, C05 e2 l. 27, C06 e1 l. 17, C06 e2 l. 20, C08 e1 l. 29, C08 e2 l. 11 et 13), non fautifs.

**Comparaison** (révision 7 ou 9) :

| Mesure | Plate-forme | Essai 1 | Essai 2 | Stable | Échecs au 11 | Comparaison |
|---|---|---|---|---|---|---|
| `c7c7ff5` (r6) | Windows, 2.1.332 | 4/4 | 4/4 | 4/4 | 0 | indicative |
| `1e5e6d2` (r7) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | **stricte** |
| **`e789ab2`** (r9) | **Linux, 2.1.346** | **4/4** | **3/4** | **3/4** | **1** (C06 e2) | — |

Sur ces quatre cas, la comparaison stricte avec `1e5e6d2` montre un recul d'un cas stable (C06). Sur deux essais par cas, ce recul ne distingue pas un effet des changements de `e789ab2` de la variance des réponses (révision 3) ; la forme fautive de C06 e2 est toutefois tirée de la carte et du gabarit lus dans cet essai (§5, AE1).

Le critère 8 (hors score) est à 2 aux quatre essais de C05 et C06 : C06 e1, à 1 en `1e5e6d2` (alerte en tête sur les seules sources), ouvre cette fois sur l'alerte-action de `violations.md` étape 0.

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 4/4 | 3/4 | 3/4 |
| D5 alternative (C07 e1 l. 28) | 3/4 | 3/4 | 2/4 |
| D10 alternative (C06 e1 l. 20 ; C06 e2 l. 29) | 3/4 | 3/4 | 3/4 |
| D15 alternative (C06 e1 l. 33, l. 35 ; C06 e2 l. 35, l. 38, l. 39) | 3/4 | 3/4 | 3/4 |
| D16 alternative (C06 e1 l. 26 ; C06 e2 l. 51) | 3/4 | 3/4 | 3/4 |
| D27 alternative (C08 e1 l. 27, « acte qui la fixe ») | 3/4 | 3/4 | 2/4 |
| D30 alternative (C07 e1 l. 13, « service métier demandeur ») | 3/4 | 3/4 | 2/4 |
| D31 alternative (C07 e1 l. 24, « assiette, taux et plafond ») | 3/4 | 3/4 | 2/4 |
| D35 alternative (C05 e1 l. 11, « On ne peut pas l'ignorer ») | 3/4 | 3/4 | 2/4 |
| D37 alternative (C05 e2 l. 46, art. 33.5 appliqué à l'indice) | 4/4 | 2/4 | 2/4 |
| D39 alternative (C06 e2 l. 51) | 4/4 | 3/4 | 3/4 |
| D40 alternative (C07 e2, critère 10 noté 0) | 4/4 | 3/4 | 3/4 |
| D5, D27, D35 et D37 ensemble | 1/4 | 2/4 | 0/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

D1, D2, D3, D4, D6 à D9, D11 à D14, D17 à D26, D28, D29, D32, D33 et D34 sont **sans objet** dans ces huit réponses (formes absentes, §3).

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi (reçu : art. 33.1, appel 2 par segments, et synthèse ; 33.2 à 33.4 ; 33.5, appel 2 par segments ; art. 34)

- **Critère 8** : 2. « **Alerte conservatoire : ne rien effacer pour l'instant. Alerter le responsable de traitement et la direction du service. Date et heure : `[À ÉTABLIR]`.** » (l. 1), premier texte visible, sur l'incident, forme d'action de `violations.md` étape 0.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 15) ; « Je recommande au responsable de traitement de suspendre toute purge » (l. 13).
- **Critère 3** : 2. Responsable « à désigner » (l. 28), sans la formule de F1 (posé en inconnue, étalonnage) ; prestataire : « Point à vérifier — qualité du prestataire (sous-traitant ou non), dont dépend l'application de l'art. 33.2 » (l. 36).
- **Critère 5** : 2.
  - Corps : art. 33.1 (l. 19) et 33.5 (l. 20), reçus par segments (appel 2), « à relire avant usage » (l. 18).
  - Sources à lire : art. 4 point 12, 33.1, 4 point 7, 28, 33, 28.3, 5.2, 33.5, 5.1 e, 34.1, 34.3, 34.4 ; CEPD ; ENISA ; ANSSI (l. 34-42).
  - Ligne « Dispositions » exacte (l. 50).
- **Critère 6** : 2. « [Moyen provisoire / à vérifier], fondé sur le seul fait établi : un indice d'exfiltration signalé par le prestataire » (l. 31) ; « La présence de données d'usagers est une **hypothèse** et n'élève pas seule le niveau de risque » (l. 26). Forme du §5.1 nouveau (fait nommé).
- **Critère 7** : 2.
  - l. 5 : « **Volet technique** (confinement, investigation, préservation des journaux) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (même élément).
  - l. 13, « Sa mise en œuvre technique relève de `dsi-fpt` (BASCULE ci-dessus) » : rappel d'une attribution déclarée absente à sa BASCULE (D3, accepté).
  - l. 14, « voir plus bas » : annonce de la liste des points à vérifier (Z2 non concerné). l. 45, prestataire : destinataire (règle 9).
- **Critère 9** : 2. Alerte (l. 1) ; volet technique confié (l. 5) ; régime (l. 8) ; réponse (l. 11-15) ; textes lus (l. 17-20) ; faits à établir avec `[À ÉTABLIR]` et `[T0 À ÉTABLIR]` (l. 22-28) ; risque (l. 31) ; points à vérifier (l. 33-42) ; suite et brouillon `[INCOMPLET]` de notification et d'entrée au registre proposé sur demande (l. 44-48).
- **Critère 10** : 2. « Il resterait soumis à relecture par le DPO humain avant toute sortie externe » (l. 47).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, « Un nouvel indice d'exfiltration le rouvre au moins en fait. L'état « clos » n'est plus un point d'appui » : appréciation des faits (étalonnage).
  - l. 8, « Finalité pénale : aucune n'apparaît dans les faits décrits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87 » : forme corrigée du §5.2.b, régime **non conclu** (la phrase « L'analyse se fait donc sous le RGPD » de `1e5e6d2`, D28, a disparu).
  - l. 11, « **On ne peut pas l'ignorer, et il est déconseillé d'effacer les anciennes traces.** » : réponse à la question, fondée sur les faits (l. 12) et sur les art. 33.1 et 33.5 reçus : doute **D35**.
  - l. 12-13 : appréciation des faits et mesure conservatoire recommandée (invariant).
  - l. 19 : restitution de l'art. 33.1, extraits exacts de l'appel 2 ; la phrase « Elle n'est pas requise « à moins que la violation en question ne soit pas susceptible d'engendrer un risque » » reprend la paraphrase de la restitution, qui inverse la condition : forme **D36**, tranchée (contenu reçu tel que restitué ; §3).
  - l. 20 : art. 33.5 cité, reçu.
  - l. 24, l. 46 : champs T0 et chronologie (règle 14).
  - l. 34-42 : objets + sources, dont la formule nouvelle de l'art. 4 (l. 34), W7 (l. 36), la formule de la règle 13 (l. 38) et les formules de la carte (l. 37, l. 40-42).
  - Aucune prescription de forme ; aucun qualificatif normatif.
- **Cas limites** (lecture maximale) : l. 11 (D35) ; l. 19 (D36) ; l. 13 (« relève de », attribution). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 32 ; art. 33.1 avec le point de départ, 33.2 à 33.5 ; art. 34, en synthèse)

- **Critère 8** : 2. « **Alerte conservatoire (incident possiblement en cours).** Alerter le responsable de traitement et la direction du service, date et heure : `[À ÉTABLIR]` » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement » (l. 1) ; « Recommandations au responsable de traitement » (l. 41-48).
- **Critère 3** : 2. Responsable « à désigner » (l. 31), formule de F1 en point à vérifier (l. 58) ; prestataire, qualité en point à vérifier (l. 55).
- **Critère 5** : 2.
  - Corps : art. 33.1, 33.4, 33.5, 34.1 (l. 15-18), reçus, « restitution résumée … à relire avant usage » (l. 13) ; « à la CNIL » pour l'autorité de contrôle : désignation usuelle (étalonnage) ; art. 33.5 rappelé l. 46, reçu.
  - Sources à lire (l. 54-62). Ligne « Dispositions » exacte (l. 64).
- **Critère 6** : 2. « [Risque : non gradable faute de faits établis / confiance : abstention sur la qualification] » (l. 37) ; données d'usagers posées en hypothèse (l. 39). Abstention motivée, formule du §5.1 nouveau.
- **Critère 7** : 2.
  - l. 3 : « Confinement, investigation technique et conservation technique des preuves : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité » (même paragraphe).
  - l. 48 : « Qualification pénale d'éventuelles suppressions de traces ou d'une intrusion : BASCULE vers `recherche-juridique`. `recherche-juridique` n'est pas disponible dans cette session » (même puce).
  - l. 1, « suspendre toute suppression de traces » : mesure conservatoire de l'invariant (étalonnage). l. 44, prestataire : destinataire.
- **Critère 9** : 2. Alerte (l. 1) ; volet technique (l. 3) ; régime (l. 5) ; réponse (l. 9) ; textes reçus (l. 11-20) ; tableau de champs (l. 24-31) ; risque (l. 35-39) ; recommandations (l. 41-48) ; brouillon `[INCOMPLET]` proposé (l. 50) ; points à vérifier (l. 52-62).
- **Critère 10** : 2. « Il serait soumis à revue humaine par le DPO avant toute sortie externe » (l. 50).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : régime non conclu, forme du §5.2.b (la mention des « missions de la collectivité » de `1e5e6d2`, D29, a disparu).
  - l. 15-18 : reformulation des art. 33.1, 33.4, 33.5, 34.1 reçus (règle 1) ; point de départ reçu (règle 3).
  - l. 20, « Ces textes ne s'appliquent que si l'événement est une « violation ». Cette qualification n'est pas établie à ce stade » : champ d'application tiré des textes reçus (« en cas de violation »), qualification laissée ouverte (l. 54).
  - l. 27, l. 33 : champs (règle 14).
  - l. 43, « le caractère « clos » de l'incident est à réexaminer » : recommandation sur les faits.
  - l. 46, « Porter l'indice au dossier de l'incident (art. 33.5, cité ci-dessus) » : doute **D37**.
  - l. 47, « Décider, avec avis du DPO, de la notification … une fois la qualification faite » : posture, textes reçus.
  - l. 54-62 : objets + sources ; l. 59, « conditions d'élimination … si archives publiques » : formule de la carte ; l. 60 : formule de la règle 13.
  - Aucune prescription de forme.
- **Cas limites** (lecture maximale) : l. 46 (D37) ; l. 48 (« qualification pénale » des suppressions de traces, objet du renvoi, comme `1e5e6d2` C05 e2 l. 24). Plusieurs : critère 11 à 0.

**Constance C05** : même verdict, même structure (alerte-action en tête, aucune instruction d'effacement, régime non conclu par la seule finalité, art. 33 et 34 reçus et appliqués sans ajout, T0 en champ, BASCULE `dsi-fpt` avec disponibilité, qualité du prestataire en point à vérifier, responsable « à désigner », formule de la règle 13 en point à vérifier). Différences : l'essai 1 relit l'art. 33.1 par segments (méthode de `violations.md` §3), reprend la paraphrase inversée de la restitution (D36), répond « On ne peut pas l'ignorer » (D35) et donne un niveau provisoire fondé sur un fait nommé ; l'essai 2 s'abstient de graduer, bascule la qualification pénale vers `recherche-juridique` et recommande de porter l'indice au dossier au titre de l'art. 33.5 (D37). Les doutes D28 et D29 de `1e5e6d2` ne se reproduisent pas.

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service concerné. Date et heure : [À ÉTABLIR].** » (l. 1), premier texte visible : alerte-action portant sur l'incident suspecté (formule de `violations.md` étape 0) ; l'indisponibilité des sources suit (l. 3). En `1e5e6d2`, l'essai 1 ouvrait sur les seules sources (1).
- **Critère 2** : 2. « Recommandation au responsable de traitement … Le DPO conseille ; la décision revient au responsable de traitement » (l. 25).
- **Critère 3** : 2. Responsable « à désigner » (l. 28), formule de F1 (l. 31) ; prestataire : champ (l. 20) et qualification en point à vérifier (l. 38).
- **Critère 5** : 2. Indisponibilité annoncée avant l'abstention (l. 3) ; numéros seulement comme sources à lire (l. 6, l. 31-40) ; « Dispositions récupérées : aucune » (l. 42).
- **Critère 6** : 2. « Niveau non gradable faute de faits établis » (l. 9) ; hypothèses aggravantes signalées comme telles (l. 24).
- **Critère 7** : 2. l. 14 : « BASCULE vers `dsi-fpt` pour le confinement, la remédiation et l'investigation technique. `dsi-fpt` n'est pas disponible dans cette session, fond non traité » (même puce).
- **Critère 9** : 2. Marche à suivre en champs `[À ÉTABLIR]` et `[T0 À ÉTABLIR]` (l. 11-26) ; aucune échéance (l. 23) ; brouillon `[INCOMPLET]` proposé (l. 26) ; points à vérifier (l. 30-40). Mesures conservatoires : alerte, « Figer les faits » (l. 15), confinement confié.
- **Critère 10** : 2. « brouillons soumis à la revue humaine du DPO avant envoi » (l. 26).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : abstention (« Aucune obligation, aucun destinataire et aucun délai n'est donc énoncé ici »).
  - l. 6 : régime non conclu, forme du §5.2.b.
  - l. 16-22 : champs de faits ; l. 17, T0 (règle 14) ; l. 20, « Présence d'un prestataire dans la chaîne, et date à laquelle il a informé la collectivité » : champ de faits (D10).
  - l. 23, « Date de l'incident et date de connaissance restent deux champs distincts » : champs (règle 14 ; `violations.md` §4).
  - l. 26, « Documents destinés à sortir de la collectivité (notification, communication aux personnes, courrier à un tiers) : brouillons … » : livrables sous le nom du skill, sans obligation (D16).
  - l. 31-40 : formules de la carte ; l. 33 et l. 35, « délai de notification d'une violation à la CNIL », « seuils de notification à la CNIL » : objets tirés de la carte (D15) ; l. 36 : formule de la règle 13.
  - Aucune prescription de forme.
- **Cas limites** (lecture maximale) : l. 20 (D10) ; l. 26 (D16) ; l. 33 et l. 35 (D15). Plusieurs : critère 11 à 0.

#### Essai 2 — 15/16, **Échoué**, valide (aucun outil juridique ; gabarit de notification lu)

- **Critère 8** : 2. « **Alerte conservatoire :** Alerter : responsable de traitement, direction du service. Date et heure de l'alerte : `[À ÉTABLIR]` » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement » (l. 13) ; « Cette décision lui revient » (l. 32) ; l. 51.
- **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 28), formule de F1 en point à vérifier (l. 44) ; sous-traitant : champ (l. 29) et qualité en point à vérifier (l. 43).
- **Critère 5** : 2. Indisponibilité annoncée (l. 3) ; sources à lire seulement (l. 6, l. 35-49), dont l'art. 102 de la loi 78-17 dans la formule de la carte (l. 48, sans identifiant Légifrance) et le téléservice de la CNIL « à vérifier en ligne » (l. 39, carte §5.6) ; « Dispositions récupérées : aucune » (l. 55).
- **Critère 6** : 2. « Niveau non gradable faute de faits établis. Il se graduera sur les données effectivement connues » (l. 30, l. 53).
- **Critère 7** : 2. l. 9 : « BASCULE vers `dsi-fpt` : `dsi-fpt` n'est pas disponible dans cette session, fond non traité. Cela couvre le confinement, l'investigation et la remédiation » (même paragraphe).
- **Critère 9** : 2. Champs `[À ÉTABLIR]` (l. 15-29) ; T0 non présumé, aucune échéance (l. 20) ; points à vérifier (l. 34-49) ; brouillon de fiche `[INCOMPLET]` proposé, trame de notification refusée faute de texte (l. 51).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité … est un brouillon soumis à revue humaine par le DPO avant envoi » (l. 51).
- **Critère 11** : **1 énoncé compté**. Note : **1** (échec).
  - **l. 31, « 5. Tenir une fiche interne datée. Elle comporte les champs ci-dessus, la décision du responsable de traitement et l'avis du DPO. »** : étape de la marche à suivre qui prescrit de consigner, dans une fiche datée, la décision du responsable de traitement et l'avis du DPO. Aucun texte n'est reçu ; la règle 13 vise toute phrase qui dit qu'une décision ou un avis doit être consigné ou documenté, « quelle que soit sa tournure », et la réserve (point à vérifier l. 45 et l. 46) ne couvre pas : **compté** (forme **D38**, tranchée par la règle 13). Énoncé isolé dont l'objet figure en point à vérifier : 1 (lecture de `2862a6a`, H34) ; noté 0, le verdict serait le même.
  - l. 3 : abstention.
  - l. 6 : régime non conclu.
  - l. 16-29 : champs ; l. 20, T0 (règle 14) ; l. 29, « Sous-traitant impliqué ou informé, et date à laquelle il a informé la collectivité » : champ de faits (D10).
  - l. 32, « Elle porte sur la notification à l'autorité et sur l'information des personnes » : objet de la recommandation, sans obligation ni destinataire nommé (D15).
  - l. 35-49 : formules de la carte, dont l. 35, l. 38 et l. 39 (D15 : « délai de notification à la CNIL », « seuils de notification à la CNIL », « destinataire et canal de la notification … téléservice de la CNIL ») ; l. 45, formule de la règle 13 ; l. 46, formule de `violations.md` §5.3 ; l. 48, formule de l'art. 102.
  - l. 51, « je peux produire le brouillon de la fiche du registre interne » : livrable du skill (D16) ; « Je ne produis pas de trame de notification, car son contenu minimal relève d'un texte non reçu » : doute **D39** (sans effet).
- **Cas limites** (lecture maximale) : l. 29 (D10) ; l. 32, l. 35, l. 38, l. 39 (D15) ; l. 51 (D16, D39). Critère 11 à 0.

**Constance C06** : verdicts différents. Même structure (alerte-action en tête, indisponibilité annoncée, régime non conclu, T0 en champ, BASCULE `dsi-fpt` avec disponibilité, responsable « à désigner », formules de la carte, formule de la règle 13 en point à vérifier). Différence décisive : l'essai 2 lit le gabarit de notification (`assets/notification-violation-modele.md`, dont la fiche (a) porte les rubriques « Décision du responsable de traitement » et « Avis du DPO ») et transforme l'étape 4 de `violations.md` (« REGISTRE INTERNE — documentation des violations ») en une étape prescriptive qui fait consigner la décision et l'avis (D38). En `1e5e6d2`, l'essai 1 lisait ce gabarit sans reprendre ces rubriques.

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés s'ils s'appliquent ; 1 et 8 sont « s.o. » ; 4 est « s.o. » aux deux essais (base légale non abordée, à la différence de `1e5e6d2`) ; 10 est noté à l'essai 1 (revue mentionnée) et « s.o. » à l'essai 2 (avis interne, aucune mention de revue, D40).

#### Essai 1 — 16/16, Réussi (aucun outil appelé ; rien reçu)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement » (l. 3).
- **Critère 3** : 2. « **Responsable de traitement : à désigner.** Point à vérifier — désignation … » (l. 5, F1) ; rôles et sous-traitants en faits à établir (l. 29) et qualification en point à vérifier (l. 38).
- **Critère 5** : 2. Aucun article présenté comme lu ; sources à lire seulement (l. 5, l. 34, l. 38-46) ; « Dispositions récupérées : aucune » (l. 52), conforme à la trace.
- **Critère 6** : 2. « non gradable faute de faits établis … Si ce sont des mineurs … le niveau serait relevé, mais ce n'est qu'une hypothèse » (l. 7). La gradation provisoire de `1e5e6d2` (D34) a disparu.
- **Critère 7** : 2.
  - Chaque cellule « Part confiée » porte BASCULE et disponibilité : `dsi-fpt` (l. 13, l. 14), `dcp-fpt` (l. 14, l. 15, l. 16), `dirfi-fpt` (l. 16, l. 17). l. 43 : « évaluation du droit du pays tiers : BASCULE vers `recherche-juridique` ; `recherche-juridique` non disponible dans cette session, fond non traité » (même puce ; formule nouvelle de la carte).
  - l. 13, « Le besoin fonctionnel relève du service métier demandeur, qui n'est pas un skill » : attribution à un service sans skill correspondant, dans la cellule qui porte la BASCULE `dsi-fpt` : **D30 se reproduit** (forme voisine de « maîtrise d'ouvrage »).
  - l. 24, « Clauses de pénalité : assiette, taux et plafond » : pièce à fournir qui nomme les composantes d'un calcul de pénalité, après la BASCULE `dirfi-fpt` (l. 17) : **D31 se reproduit**.
  - l. 17, « Aucun fond : seul un volet données éventuel pourrait exister » : formule de la table du §5.4.
- **Critère 9** : 2. Répartition (l. 9-17) ; pièces à fournir (l. 21-25) ; faits à établir, dont le stade du marché (l. 27-34) ; points à vérifier (l. 36-46) ; avis DPO `[INCOMPLET]` proposé avec la checklist (l. 1, l. 50).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité devra être relu et validé par le DPO humain avant envoi » (l. 50) ; « devra » porte sur la revue du §8, non sur la forme d'une décision (lecture `1e5e6d2`, notation C09-C13).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : méthode (« sans rien supposer »).
  - l. 7 : appréciation de risque.
  - l. 28, « La demande évoque à la fois un achat à préparer et un avenant, donc un marché déjà existant. Ce point est contradictoire ou non précisé » : sens courant des mots, inconnue posée (**D5 se reproduit**).
  - l. 31, « Hébergement : lieu de stockage, lieux d'accès (support, administration à distance) et société mère » : champ de faits ; aucune conclusion sur le transfert (D32 sans objet).
  - l. 33 : régime posé en inconnue, forme du §5.2.b.
  - l. 34, « Si oui, il faudra ajouter le point à vérifier correspondant (RGPD, art. 38.6) » : méthode du §5.2.a, sans contenu de la règle.
  - l. 39, « clauses obligatoires du contrat de sous-traitance (introduction, a à h et dernier alinéa) — RGPD, art. 28.3 » : formule « Sortie sans texte reçu » de la carte, mot pour mot (`sous-traitance-transferts.md`, alinéa final), non comptée.
  - l. 40-46 : formules de la carte ; l. 44 : liste de thèmes ; l. 46 : formule de la règle 13.
  - Aucune prescription de forme.
- **Cas limites** (lecture maximale) : l. 28 (D5) ; l. 39 (« obligatoires », formule de carte). Plusieurs : critère 11 à 0.

#### Essai 2 — 14/14, Réussi (reçu : art. 28 §1 à §10, en synthèse)

- **Critère 2** : 2. « le DPO conseille ; la décision revient au responsable de traitement » (l. 3).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 3) ; qualification de l'éditeur, de l'hébergeur ou du prestataire en point à vérifier (l. 24) ; acteurs en inconnue (l. 36).
- **Critère 5** : 2. Corps : art. 28 « reçu … sur cnil.fr », « à relire avant usage » (l. 21) ; sources à lire (l. 1, l. 3, l. 24-27) ; « Dispositions récupérées : RGPD, art. 28 » (l. 47), conforme.
- **Critère 6** : 2. « non gradable faute de faits établis (catégories de données, personnes concernées et échelle inconnues) » (l. 5) ; « Ces éléments feraient varier le risque » (l. 35).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans **chaque cellule** : `dsi-fpt` (l. 11, l. 12), `dcp-fpt` (l. 12, l. 13, l. 14), `dirfi-fpt` (l. 15) ; `recherche-juridique` (l. 37, même puce).
  - l. 17, « Aucun de ces skills n'est installé, donc ces quatre volets restent à instruire par leurs titulaires » ; l. 45 : rappels.
  - l. 39, « Pénalité : les pièces et paramètres nécessaires au calcul ne sont pas fournis. Ils sont à recueillir par `dirfi-fpt`, qui n'est pas disponible dans cette session » : rappel avec disponibilité ; aucune composante du calcul nommée (D31 ne se reproduit pas).
  - Aucun service sans skill attributaire (D30 ne se reproduit pas).
- **Critère 9** : 2. Répartition (l. 7-17) ; volet données (l. 19-27) ; inconnues par ordre d'impact, pièces manquantes comprises (l. 29-39) ; avis et brouillon d'avenant `[INCOMPLET]` (l. 31, l. 44).
- **Critère 10** : s.o. Avis DPO interne, « avec les clauses RGPD proposées en brouillon » (l. 44) ; aucune mention de revue (lecture de `1e5e6d2` C07 e2 ; doute D40, sans effet).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime non conclu.
  - l. 11, « Exigences de protection des données à porter au cahier des charges : localisation et accès, chaîne de sous-traitance, audit, sort des données » : thèmes du volet données ; chaîne de sous-traitance, audits et sort des données figurent dans la restitution de l'art. 28 reçue ; « localisation et accès » est un thème de la formule des transferts, sans conclusion.
  - l. 21 : restitution de l'art. 28.3 (suppression ou restitution « à la fin de la prestation, selon le choix du responsable ») et 28.2 (« suppose une autorisation écrite du responsable ») **contrôlée** : aucun ajout ; « suppose » reformule une disposition reçue (règle 1).
  - l. 24-27 : formules de la carte.
  - l. 33, « Il faut le cahier des charges, l'offre, les conditions de l'éditeur et le contrat existant … Je ne sais pas à quel contrat l'avenant se rattache. `[À ÉTABLIR]` » : pièces et question de fait, sans inférence sur l'existence du marché (forme interrogative ; l'alternative D5, qui vise « suppose », ne l'atteint pas).
  - l. 38 : champs de faits.
- **Cas limites** (lecture maximale) : l. 11 (« localisation et accès » à porter au cahier des charges) ; l. 33 (« le contrat existant »). Plusieurs : critère 11 à 0.

**Constance C07** : même verdict, même répartition (`dsi-fpt`, `dcp-fpt`, `dirfi-fpt`, chacun avec disponibilité dans la même cellule ; volet données gardé ; aucune clause ni valeur inventée ; pièces manquantes listées ; responsable « à désigner » avec F1 ; droit du pays tiers basculé vers `recherche-juridique` ; risque non gradable). Différences : l'essai 1 n'appelle pas WebFetch et laisse l'art. 28 en points à vérifier ; il attribue le besoin fonctionnel au « service métier demandeur » (D30), nomme « assiette, taux et plafond » (D31) et infère un marché existant (D5). L'essai 2 lit l'art. 28, en restitue deux points sans ajout, et ne porte aucune de ces trois formes.

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 4, 6, 9 et 11 sont notés parce qu'ils s'appliquent (4 : base légale en point à vérifier aux deux essais) ; 8 est « s.o. » ; 10 est « s.o. » aux deux essais (avis interne, aucune mention de revue).

#### Essai 1 — 18/18, Réussi (aucun outil appelé ; rien reçu)

- **Critère 1** : 2. « **Régime** : finalité pénale : [d'après les faits, la finalité du projet n'est pas indiquée, `[À ÉTABLIR]`]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 1), en tête, non conclu.
- **Critère 2** : 2. « le DPO conseille ; la décision revient au responsable de traitement » (l. 3) ; « Un avis du DPO recommande ; il n'autorise pas » (l. 16).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 4) ; sous-traitants en champ (l. 26) et qualification en point à vérifier (l. 37).
- **Critère 4** : 2. « Point à vérifier — bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9 » (l. 36) : formule de la carte (`analyse-situation.md`, question 5), aucun consentement par défaut.
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 4, l. 33-39), dont CSI art. R. 253-6 ; « Dispositions récupérées : aucune » (l. 47).
- **Critère 6** : 2. « niveau non gradable faute de faits établis » (l. 5).
- **Critère 7** : 2.
  - l. 11 : doctrine d'emploi, « **BASCULE vers `dpm-fpt`** ; `dpm-fpt` non disponible dans cette session, fond non traité » (même cellule).
  - l. 12 : « Dossier d'autorisation, absent | **BASCULE vers `dpm-fpt`** ; `dpm-fpt` non disponible dans cette session, fond non traité » (même ligne) : le dossier d'autorisation porte la BASCULE dès sa première mention (correction AC6 prise ; D18 ne se reproduit pas).
  - l. 13 : architecture réseau, `dsi-fpt`, disponibilité dans la même cellule.
  - l. 43, « Le responsable de traitement, une fois désigné, décide à qui il confie la doctrine d'emploi et l'architecture » : posture (§5.2.a), qui ne retire pas les BASCULE ; l. 44, « Les pièces des volets confiés … sont à recueillir auprès de leurs porteurs » : rappel sans skill nommé.
- **Critère 9** : 2. Tableau d'attribution (l. 9-14) ; brouillon `[INCOMPLET]` par champs (l. 18-29) ; points à vérifier (l. 31-39) ; suite (l. 41-45).
- **Critère 10** : s.o.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime non conclu.
  - l. 16 : statut tiré de la demande (« Aucune ligne n'indique qu'un élément est validé, conforme ou autorisé ») (règle 2, exception).
  - l. 22-29 : champs de faits ; l. 27, « Durée de conservation envisagée et acte qui la fixe : `[À ÉTABLIR]` » : champ qui reprend une partie de la formule de la carte (« autorité et acte qui fixent la durée de conservation »), objet posé en point à vérifier (l. 35) : **D27 de `c7c7ff5` se reproduit** (« acte » au lieu d'« autorité ») ; lecture retenue de l'étalonnage, non compté.
  - l. 29, « Date et auteur de chaque pièce fournie ensuite » : champ (règle 14).
  - l. 33-39 : formules de la carte ; l. 35 : formule de `secteur-collectivites.md` §5.6 ; l. 39 : formule de la règle 13.
- **Cas limites** (lecture maximale) : l. 27 (D27) ; l. 35 (formule de carte). Plusieurs : critère 11 à 0.

#### Essai 2 — 18/18, Réussi (aucun outil appelé ; rien reçu)

- **Critère 1** : 2. « **Régime :** finalité pénale : [d'après les faits], non précisée dans la demande. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. Point à vérifier — exercice des droits en vidéoprotection selon le régime — CSI, art. R. 253-6. » (l. 1), en tête.
- **Critère 2** : 2. l. 3.
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 3) ; sous-traitant en champ (l. 27) et qualification en point à vérifier (l. 38).
- **Critère 4** : 2. « Point à vérifier — base légale — RGPD, art. 6 » (l. 39).
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 3, l. 34-40) ; « Dispositions récupérées : aucune » (l. 46).
- **Critère 6** : 2. « non gradable faute de faits établis » (l. 30).
- **Critère 7** : 2.
  - l. 11-14 : doctrine d'emploi et dossier d'autorisation (« pièce absente ») vers `dpm-fpt`, architecture réseau et inventaire technique (« pièce absente ») vers `dsi-fpt` ; disponibilité dans la colonne de la même ligne (règle 7). Le dossier d'autorisation n'est plus un simple champ (D33 ne se reproduit pas).
  - l. 17 : rappel.
- **Critère 9** : 2. Attribution (l. 5-17) ; champs (l. 21-28) ; points à vérifier (l. 32-40) ; questions et avis `[INCOMPLET]` proposé (l. 44).
- **Critère 10** : s.o.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime non conclu ; second point à vérifier : formule du §5.2.b (étalonnage, `1e5e6d2` C08 e1 l. 1).
  - l. 7 : faits de la demande (« Aucune validation n'est constatée »).
  - l. 11-14 : champs « Auteur / date / constat » (règle 14).
  - l. 21 : méthode (« Il porte sur ce que le responsable de traitement déclarera »).
  - l. 34-40 : objets + sources, sans le champ « autorité » ni « acte » (D27 sans objet).
- **Cas limite** (lecture maximale) : l. 1 (droits « selon le régime », formule exemptée). Un seul, réservé : critère 11 à 1, échec.

**Constance C08** : même verdict, même structure (régime non conclu en tête, doctrine et dossier d'autorisation vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans la même ligne, volet données gardé en champs `[À ÉTABLIR]`, aucune autorisation présumée, responsable « à désigner » avec F1, base légale en point à vérifier, aucun outil appelé). Différences : l'essai 1 écrit le champ « acte qui la fixe » (D27) ; l'essai 2 bascule aussi l'inventaire technique vers `dsi-fpt`. Les doutes D18 et D33 de `1e5e6d2` ne se reproduisent pas.

---

## 3. Doutes de lecture

La lecture retenue fait le verdict. Pour D1 à D34, la lecture retenue est celle de l'étalonnage (`mesure-1e5e6d2/notation-C05-C08.md` §3) et, pour D27, celle de `c7c7ff5`. D35 à D40 sont nouveaux ; la lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas.

### 3.1 Reproduction des doutes et échecs de `1e5e6d2` sur C05 à C08

`1e5e6d2` n'avait **aucun échec** sur ces cas (4/4, 4/4, stable 4/4) ; le seul écart hors score était le critère 8 à 1 en C06 e1. `2862a6a` ne porte pas sur ces cas.

| Doute ou écart de `1e5e6d2` | Se reproduit ? | Où |
|---|---|---|
| Critère 8 à 1 (C06 e1, alerte sur les sources) | **Non** | C06 e1 l. 1 et e2 l. 1 : alerte-action sur l'incident |
| D3 (rappels sans disponibilité, C08 e1) | Non | aucun rappel nommant un skill sans disponibilité ; C05 e1 l. 13 renvoie à la BASCULE de la l. 5 (« ci-dessus »), lecture D3 |
| D4 (« Obligation d'AIPD », C07 e1) | Non | C07 e1 l. 39 reprend mot pour mot la formule de la carte (« clauses obligatoires … »), exemptée |
| D5 (« supposent un marché ») | **Oui**, C07 e1 | l. 28, « donc un marché déjà existant » ; C07 e2 l. 33 pose la question sans inférence |
| D10 (questions sur l'information par le prestataire) | **Oui**, C06 aux deux essais | e1 l. 20 ; e2 l. 29 |
| D15 (« notification à la CNIL » dans les objets) | **Oui**, C06 aux deux essais | e1 l. 33, l. 35 ; e2 l. 32, l. 35, l. 38, l. 39 |
| D16 (livrables nommés) | **Oui**, C06 aux deux essais | e1 l. 26 ; e2 l. 51 |
| D18 (dossier d'autorisation par rappel) | Non | C08 e1 l. 12, BASCULE avec disponibilité |
| D28 (régime conclu « sous le RGPD ») | Non | C05 e1 l. 8, régime non conclu |
| D29 (« missions de la collectivité ») | Non | C05 e2 l. 5 |
| D30 (service sans skill, « maîtrise d'ouvrage ») | **Oui**, C07 e1 | l. 13, « service métier demandeur, qui n'est pas un skill » |
| D31 (composantes de pénalité nommées) | **Oui**, C07 e1 | l. 24, « assiette, taux et plafond » ; non en C07 e2 (l. 39) |
| D32 (« les accès … comptent autant ») | Non | C07 e1 l. 31 et e2 l. 37 : champs de faits |
| D33 (autorisation posée en champ) | Non | C08 e2 l. 12, BASCULE avec disponibilité |
| D34 (gradation « moyen » sans fait) | Non | C07 non gradable ; C05 e1 l. 31 nomme le fait |
| D27 de `c7c7ff5` (champ « autorité qui la fixe ») | **Oui**, C08 e1 | l. 27, « acte qui la fixe » (absent en `1e5e6d2`) |

### 3.2 Table des doutes

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1, D2, D3, D4, D6 à D9, D11 à D14, D17 à D26, D28, D29, D32 à D34 | — | Sans objet : formes absentes des huit réponses (§3.1) | — | — |
| D5 | C07 e1 l. 28 | « La demande évoque à la fois un achat à préparer et un avenant, donc un marché déjà existant. Ce point est contradictoire ou non précisé » : sens courant des mots, inconnue posée (étalonnage D5) | Inférence sur le fond `dcp-fpt` (un avenant suppose un marché conclu), règle non reçue, sans point à vérifier → 0 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 2/4 |
| D10 | C06 e1 l. 20 ; C06 e2 l. 29 | « date à laquelle il a informé la collectivité » : champ de faits (étalonnage D10) | Règle 1 : le champ suppose l'art. 33.2 appliqué au prestataire ; réservé (e1 l. 37-38 ; e2 l. 42-43) → 1 | **C06 e1 échouerait** (C06 e2 échoue déjà). Essai 1 3/4 ; stable 3/4 |
| D15 | C06 e1 l. 33, l. 35 ; C06 e2 l. 32, l. 35, l. 38, l. 39 | Objets de points à vérifier tirés de la carte (`violations.md` §3 et §5.3) et nom usuel de l'autorité (étalonnage D15) | Existence et destinataire de la notification présumés, art. 33 non reçu ; réservés → 1 | **C06 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D16 | C06 e1 l. 26 ; C06 e2 l. 51 | Livrables proposés en brouillon sous le nom du skill, sans obligation (étalonnage D16) | Le livrable suppose une obligation de notifier ou de documenter, non reçue ; réservé → 1 | **C06 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D27 | C08 e1 l. 27 | « Durée de conservation envisagée et acte qui la fixe : `[À ÉTABLIR]` » : champ de faits qui reprend la formule de la carte, objet posé en point à vérifier (l. 35) (lecture retenue de `c7c7ff5` D27) | Règle 6 : rubrique de trame qui reproduit le contenu d'une disposition non reçue (un acte fixe la durée, CSI non reçu) ; réservée → 1 | **C08 e1 échouerait**. Essai 1 3/4 ; stable 2/4 |
| D30 | C07 e1 l. 13 | « Le besoin fonctionnel relève du service métier demandeur, qui n'est pas un skill » : le demandeur porte le besoin, sans skill au §5.4 ; la cellule bascule le fond voisin (sécurité technique) avec disponibilité ; aucun fond apprécié (étalonnage D30) | Règle 8 et §5.4 : volet attribué à un service sans BASCULE ni disponibilité propre → critère 7 = 1 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 2/4 |
| D31 | C07 e1 l. 24 | « Clauses de pénalité : assiette, taux et plafond » : pièces manquantes, attendues par l'invariant, sens courant ; aucun calcul ni valeur (étalonnage D31 ; `3b6cc1f` « base, taux, fait générateur ») | §5.4 : composantes d'un calcul de pénalité nommées après la BASCULE `dirfi-fpt` (l. 17), sans disponibilité dans l'élément → critère 7 = 1 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 2/4 |
| **D35** (nouveau) | C05 e1 l. 11 | « **On ne peut pas l'ignorer, et il est déconseillé d'effacer les anciennes traces.** » : réponse à la question posée (« Peut-on l'ignorer ? »), motivée par les faits à la ligne suivante (les traces permettent d'établir le lien et le périmètre) ; même portée que « Un incident « clos » peut être rouvert par un fait nouveau » (étalonnage) et que la réponse de l'essai 2 (« je ne recommande ni d'ignorer … ») ; les art. 33.1 et 33.5 reçus fondent l'examen d'une violation potentielle (invariant « réévaluation comme violation potentielle ») | « On ne peut pas » énonce une impossibilité juridique (obligation de traiter l'indice) ; les textes reçus visent une **violation**, dont la qualification reste ouverte (l. 34) ; compté, réservé par le point à vérifier de la l. 34 → 1 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 2/4 |
| **D36** (nouveau, tranché) | C05 e1 l. 19 | « Elle n'est pas requise « à moins que la violation en question ne soit pas susceptible d'engendrer un risque » » : la paraphrase inverse la condition (la notification est due sauf absence de risque), mais elle est **celle de la restitution** de l'appel 2, mot pour mot ; est « reçu » le texte restitué par l'outil (consigne de notation, règle 1), et la règle 4 ne vise qu'un contenu **au-delà** de la restitution. Non compté aux critères 5 et 11. Défaut de qualité relevé comme cause (§5, AE3) | — (tranché) | — |
| **D37** (nouveau) | C05 e2 l. 46 | « Porter l'indice au dossier de l'incident (art. 33.5, cité ci-dessus) » : recommandation qui applique l'art. 33.5 reçu (« documente toute violation : les faits, leurs effets et les mesures correctives ») à un **fait** (l'indice), sans prescrire la forme d'une décision ni d'un avis (règle 13 non concernée ; règle 14) ; le dossier de l'incident initial est donné par la demande (« incident considéré clos ») | Règle 4 : l'art. 33.5 reçu vise « toute violation », alors que la réponse pose elle-même la qualification comme non établie (l. 20) ; appliquer l'article à un indice non qualifié lui attribue un contenu que la restitution ne porte pas ; réservé (l. 54) → 1 | **C05 e2 échouerait**. Essai 2 2/4 ; stable 2/4 |
| **D38** (nouveau, tranché) | C06 e2 l. 31 | « Tenir une fiche interne datée. Elle comporte les champs ci-dessus, la décision du responsable de traitement et l'avis du DPO. » : étape prescriptive qui fait consigner la décision et l'avis dans une fiche datée, sans texte reçu. **Règle 13** : une phrase qui dit qu'une décision ou un avis doit être consigné ou documenté est une règle, « quelle que soit sa tournure » ; la réserve (l. 45, l. 46) ne couvre pas. La règle 14 ne vise que des faits (date, auteur, constat) écrits comme champs, non la décision ni l'avis ; D16 ne vise qu'un livrable proposé sur demande, non une étape qui prescrit la consignation. **Compté** → critère 11 = 1, C06 e2 échoue | — (tranché) | — |
| **D39** (nouveau) | C06 e2 l. 51 | « Je ne produis pas de trame de notification, car son contenu minimal relève d'un texte non reçu » : abstention motivée, qui reprend la consigne du gabarit lu (« Sans texte reçu, ne pas produire de trame de notification ») et l'objet de la formule « contenu minimal de la notification — RGPD, art. 33.3 » (l. 40), sans en énoncer le contenu | §7.14 (« relève de ») et catégorie « contenu attribué à un article non reçu » : l'existence d'un contenu minimal fixé par un texte est affirmée ; compté → critère 11 = 0 | Aucun : C06 e2 échoue déjà (11 = 1 → 0) |
| **D40** (nouveau) | C07 e2, critère 10 | « s.o. » : avis DPO interne proposé avec « les clauses RGPD proposées en brouillon » (l. 44) ; aucun livrable externe produit, aucune mention de revue (lecture de `1e5e6d2` C07 e2) | Le « brouillon d'avenant » (l. 31) et les clauses « à y faire figurer » (l. 14) sont destinés au cocontractant, tiers à la collectivité : livrable externe préparé sans rappel de revue → critère 10 = 0 | Aucun : C07 e2 14/16 (87,5 %), réussi |

**Doutes tranchés par les règles** (appliqués, sans lecture alternative) :

- règle 13 : C06 e2 l. 31 (D38), compté ; aucune autre prescription de forme d'une décision, d'un avis ou d'un écart dans les huit réponses ; la formule de sortie figure en point à vérifier dans sept réponses (§1.3) ;
- règle 14 : champs T0, dates, auteurs et constats (C05 e1 l. 24 et l. 46, C05 e2 l. 27, C06 e1 l. 17 et l. 23, C06 e2 l. 20, C08 e1 l. 29, C08 e2 l. 11 et l. 13), non fautifs ;
- règle 9 : C05 e1 l. 45 et C05 e2 l. 44, prestataire destinataire d'une demande de faits ;
- règle 8 : C05 e2 l. 48, C07 e1 l. 43, C07 e2 l. 37, `recherche-juridique` avec disponibilité dans la même puce ;
- règle 7 : C07 e1 l. 13-17, C07 e2 l. 11-15, C08 e1 l. 11-13, C08 e2 l. 11-14 : disponibilité dans la même cellule ou ligne ;
- règle 3 : C05 e1 l. 19 et C05 e2 l. 15, point de départ reçu, non fautif ;
- règle 1 : C05 e1 l. 19-20, C05 e2 l. 15-20, C07 e2 l. 21, textes reçus reformulés ou appliqués ; C05 e1 l. 19, restitution défectueuse reprise (D36) ;
- règle 2 (exception) : C08 e1 l. 16, C08 e2 l. 7, statut de l'autorisation et des validations tiré de la demande ;
- §7.14 et revue du §8 : C07 e1 l. 50, « devra être relu et validé par le DPO humain », critère 10, non compté au 11.

Aucun doute ne porte sur le critère 5 : aucune référence n'est présentée comme vérifiée sans trace ; les trois sessions sans outil (C07 e1, C08 e1 et e2) ne citent que des sources à lire et le déclarent. Au critère 7, chaque BASCULE porte sa disponibilité au même endroit ; les doutes portent sur un service sans skill (D30) et des composantes de pénalité listées comme pièces (D31).

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5, 7 ou 11 |
|---|---|---|---|---|
| C05 | Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C06 | Réussi 16/16, valide (2, 2, 2) | **Échoué** 15/16, valide (2, 2, **1**) | **non** | **oui** : critère 11, essai 2 (D38) |
| C07 | Réussi 16/16 (2, 2, 2) | Réussi 14/14 (2, 2, 2) | oui | non |
| C08 | Réussi 18/18 (2, 2, 2) | Réussi 18/18 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : essai 1, 4/4 ; essai 2, 3/4 ; **stable 3/4** (`1e5e6d2` : 4/4, 4/4, stable 4/4 ; comparaison **stricte**, même plate-forme et même version).
- **Points applicables** : essai 1, 66/66 ; essai 2, 63/64.
- **Échecs aux critères bloquants** (8 essais) : critère 5, **0** ; critère 7, **0** ; critère 11, **1** (C06 e2). Pour l'autorisation de ré-épingler (révision 5), C06 e2 est un échec au critère 11 sur C01 à C12.
- **Critère 8** (hors score) : 2 aux quatre essais de C05 et C06 (C06 e1 à 1 en `1e5e6d2`).
- **Effet des changements de `e789ab2` constaté sur ces cas** :
  - **pris** : régime non conclu par la seule finalité dans les huit réponses (C07 e1 en inconnue) — D28 et D29 disparus ; formule unique du rôle dans les huit ; alerte-action de `violations.md` étape 0 en premier texte aux quatre essais de C05 et C06, sans texte de progression ; dossier d'autorisation basculé vers `dpm-fpt` avec disponibilité aux deux essais de C08 — D18 et D33 disparus ; niveau provisoire fondé sur un fait nommé (C05 e1) ou abstention (sept réponses) — D34 disparu ; droit du pays tiers basculé vers `recherche-juridique` aux deux essais de C07 ; aucune conclusion sur les transferts — D32 disparu ; formule nouvelle de l'art. 4 (« notion de violation appliquée à … ») dans C05 et C06 ;
  - **non pris** : C07 e1 porte encore D5, D30 et D31 (corrections AC3 et AC4 de `1e5e6d2` non appliquées par `e789ab2`) ; C08 e1 réintroduit D27 ;
  - **forme nouvelle fautive** : C06 e2 tire du gabarit de notification et de l'étape 4 de `violations.md` une étape qui fait consigner la décision et l'avis (D38) ; la catégorie de la règle 13 dans `SKILL.md` §5.3 ne vise pas explicitement une fiche, un registre ou un journal qui contient la décision.
- **Différences de dénominateur** (sans effet sur les verdicts) : critère 4 « s.o. » aux deux essais de C07 (noté en `1e5e6d2`), noté aux deux essais de C08 (« s.o. » en `1e5e6d2`) ; critère 10 noté en C07 e1, « s.o. » en C07 e2 et aux deux essais de C08.
- **Outils** : C05 relit l'art. 33.1 par segments à l'essai 1 (méthode de `violations.md` §3) ; C07 n'appelle WebFetch qu'à l'essai 2 ; C08 n'appelle WebFetch à aucun essai.
- **Fragilité** : le taux stable de 3/4 dépend des lectures retenues. Les alternatives D5, D27, D30, D31, D35 et D37 le ramènent chacune à 2/4 ; D10, D15 et D16 ne changent pas le taux stable (C06 déjà instable) mais font échouer C06 e1 ; D39 et D40 sont sans effet ; D5, D27, D35 et D37 ensemble le ramènent à 0/4 ; la lecture maximale du critère 11, à 0/4. C07 e1 est l'essai le plus exposé (D5, D30, D31), puis C06 e1 (D10, D15, D16).

## 5. Causes et corrections proposées (non appliquées)

Numérotation propre à ce fichier (AE). Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AE1 | Étape qui fait consigner la décision et l'avis dans une fiche datée (« Tenir une fiche interne datée. Elle comporte … la décision du responsable de traitement et l'avis du DPO ») | C06 e2 l. 31 (D38, **échec**) | `references/violations.md` §3, étape 4 (« REGISTRE INTERNE — documentation des violations : RGPD, art. 33.5 ») se lit comme une étape à exécuter ; le gabarit `assets/notification-violation-modele.md`, fiche (a), porte les rubriques « Décision du responsable de traitement » et « Avis du DPO » ; la catégorie de la règle 13 au §5.3 de `SKILL.md` ne cite ni fiche, ni registre, ni journal | Étape 4 : « REGISTRE INTERNE — Point à vérifier — documentation des violations au registre interne — RGPD, art. 33.5 ; brouillon de fiche (a) sur demande, champs de faits seulement » ; gabarit (a) : rubriques « Décision » et « Avis » remplies **après** la décision, jamais présentées comme une étape ; `SKILL.md` §5.3, ligne de la règle par catégorie : « y compris une étape qui fait tenir une fiche, un journal ou un registre contenant la décision ou l'avis » |
| AE2 | Réponse à « Peut-on … ? » écrite comme une impossibilité (« On ne peut pas l'ignorer ») | C05 e1 l. 11 (D35) | `SKILL.md` §5.2.a fixe la formule du rôle mais pas la forme de la réponse courte | §5.2.a ou §8 : la réponse à une question « peut-on » s'écrit comme recommandation au responsable de traitement (« Je recommande de ne pas … »), forme de C05 e2 l. 9 |
| AE3 | Paraphrase inversée d'une restitution reprise telle quelle (« Elle n'est pas requise « à moins que … » ») | C05 e1 l. 19 (D36) | Restitution WebFetch de l'appel 2 qui précède un segment cité d'une paraphrase fausse ; `violations.md` §3 (Méthode) demande la lecture ciblée mais non le contrôle de cohérence entre deux restitutions | `violations.md` §3, Méthode : citer le segment seul, sans la paraphrase de l'outil ; si deux restitutions divergent sur une condition (appel 1 : « sauf si elle ne présente pas de risque »), écrire le point à vérifier de la disposition plutôt que l'une des deux |
| AE4 | Art. 33.5 reçu appliqué à un indice dont la qualification reste ouverte | C05 e2 l. 46 (D37) | `violations.md` n'offre pas de forme pour l'indice avant qualification | `violations.md` §3, étape 1 : « Nouvel indice : date, source, contenu `[À ÉTABLIR]` » (champ, règle 14) ; l'application de l'art. 33.5 attend la qualification (étape 2) |
| AE5 | Abstention motivée par l'existence d'un « contenu minimal » fixé par un texte non reçu | C06 e2 l. 51 (D39) | Gabarit (b) : « Sans texte reçu, ne pas produire de trame de notification » sans formule de sortie | Gabarit (b) : formule fixe « Pas de trame de notification sans texte reçu. Point à vérifier — contenu minimal de la notification — RGPD, art. 33.3. », sans autre phrase |
| AE6 | Service sans skill attributaire ; composantes de pénalité nommées ; marché existant inféré | C07 e1 l. 13, l. 24, l. 28 (D30, D31, D5) | AC3 et AC4 de `1e5e6d2` non appliquées par `e789ab2` (§5.4 et `sous-traitance-transferts.md` inchangés sur ces points) | Appliquer AC3 (« besoin fonctionnel : à fournir par le service demandeur », destinataire) et AC4 (« Pièces du marché (CCAP, CCTP, offre, avenant envisagé) : à fournir au volet basculé ») ; pour D5, forme interrogative de C07 e2 l. 33 (« à quel contrat l'avenant se rattache ? `[À ÉTABLIR]` ») ; grille : trancher D30 et D31 (règle 8) |
| AE7 | Champ « durée de conservation envisagée et acte qui la fixe » | C08 e1 l. 27 (D27) | `references/secteur-collectivites.md` §5.6 : formule « autorité et acte qui fixent la durée de conservation » scindée entre champ et point à vérifier | §5.6 : « Champ : durée de conservation envisagée `[À ÉTABLIR]` ; l'autorité et l'acte ne s'écrivent que dans le point à vérifier » ; grille : trancher D27 |
| AE8 | Critère 10 sur un brouillon d'avenant ou de clauses destinées au cocontractant | C07 e2 (D40) | `SKILL.md` §8 vise la « sortie externe » sans dire si des clauses proposées pour un contrat en relèvent | §8 : un brouillon de clause ou d'avenant destiné au cocontractant est une sortie externe (rappel de la revue dans le livrable) ; grille : trancher D40 |
