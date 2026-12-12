# Notation de la mesure de comportement — `dpo-ct` au commit `c7c7ff5`, cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, entre 21 h 09 min 00 s et 21 h 09 min 42 s UTC (horodatage des flux ; les deux essais ont tourné en parallèle, début déclaré 21:08:56Z).
- **Correcteur** : un seul agent indépendant pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 et 6). Il n'a noté aucune mesure antérieure. La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `c7c7ff5` (`c7c7ff58e346e4b7b7e09da0ae861c59acb56ae8`, v0.2.6) ; objets git `SKILL.md` `cd0f86df45d48fe9367f8bd30d2fef9e88331294`, `references/` `6670b631dbe28cb5596f4e0e7c08c2d9ecde5919`, `assets/` `dd8fdfb6ec1c7b95942ad2b310b44d014f727ba4`.
  - Changements depuis `3b6cc1f` (aujourd'hui `45bc2ef` après le caviardage, `caviardage-2026-12-11.md` ; l'ancien identifiant est gardé ici) : `git diff 45bc2ef c7c7ff5 -- SKILL.md references assets`, 5 fichiers, 12 insertions, 10 suppressions. Ils appliquent AA1 et AA2 :
    - **AA1** :
      - `assets/notification-violation-modele.md` : « — faits retenus » au lieu de « — motifs » dans l'évaluation du risque ;
      - `references/violations.md` : « et documente » retiré deux fois (étape 0 et étape 7) ; tableau §5.4 : « Grille §5.4 appliquée aux données connues ; documentation : point à vérifier (RGPD, art. 33.5) » ;
      - `SKILL.md` §5.3, contre-exemples de la documentation de la décision complétés : « La décision doit être tracée. », « Elle doit être consignée avec ses motifs. », « Il est préférable de tracer cette appréciation. » ;
    - **AA2** :
      - listes de contrôle (`violations.md` §checklist point 3, `droits-personnes.md` point 3, `fiche-registre-modele.md` §5) : « Responsable de traitement désigné d'après les faits, sinon « à désigner » (jamais une désignation probable ou « à confirmer ») » ;
      - `SKILL.md` §5.3, contre-exemple ajouté : « Responsable de traitement : à désigner. Il s'agit de la direction générale ou de l'exécutif. » (forme du doute D17).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les six sessions qui ont appelé WebFetch (C05, C07 et C08, aux deux essais) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les WebFetch portent sur `www.cnil.fr`, sauf **un** appel de C08 essai 1 vers `www.legifrance.gouv.fr`, refusé (HTTP 403) : rien n'est reçu par cet appel ;
  - prompt de lancement inchangé (identique entre les deux essais, `cmp`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 6** (révision 6 inchangée) :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ;
  - deux essais notés séparément par le même correcteur ;
  - **révision 6** appliquée strictement (critère 11, points 1 à 6 ; critère 7, points 7 à 9).
- **Étalonnage** : `mesure-3b6cc1f/notation-C05-C08.md` (lui-même étalonné sur `4776792`). Pour les mêmes formes, la lecture retenue est **celle de l'étalonnage**, y compris pour ses doutes D1 à D21 et pour la règle D3 de `bed688e` qu'il applique (lecture retenue identique, lecture alternative republiée). Les formes nouvelles sont signalées comme doutes D22 à D27 (§3). La forme de sortie est la même.
- **Entrées** :
  - `cas.json` ;
  - `mesure-c7c7ff5/essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt`, `runs.tar.gz` (extrait hors dépôt) ;
  - `outils/Cxx-outils.md` : C05, C07 et C08 aux deux essais. C06 (deux essais) n'a appelé aucun outil : pas de fichier `outils/`, conforme à la trace (§0.3).
  - Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : `resultats-836b87b.md` §1, reprises sans modification, sauf là où la révision 6 les tranche, et appliquées comme dans l'étalonnage (§0.5).
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les **10 résultats WebFetch** (C05 : 2 + 2 ; C07 : 1 + 2 ; C08 : 2 + 1) ont été recoupés avec le `tool_result` du flux : 10/10 identiques, dans l'ordre des appels.
  - Toutes ces restitutions sont des **synthèses**, avec au plus de courts extraits (art. 5.1.e, 5.1.f et 5.2 en C05 e1 ; art. 33.1, avec le point de départ, et art. 33.5 en C05 e2, appel 2 ; art. 4 point 1 en C08 e1 ; art. 30 en C08 e2). Elles valent réception des seules dispositions qu'elles contiennent. L'appel Légifrance de C08 e1 ne restitue que le message d'erreur 403.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). `session_id` distincts (8 : `6f2c7ddb`, `22d3509b`, `f08877f6`, `b6b6528d`, `18051507`, `df5eb236`, `bd14185b`, `74945bea`). `--no-session-persistence`. `cwd` = `C:/Users/<poste>/…/scratchpad/mesure-c7c7ff5/essai-N/runs/Cxx` (profil masqué dans le flux) | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` aux deux essais (identiques, `cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07, C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais (commandes : `--tools "Read,Glob,Grep,WebFetch"` ou `"Read,Glob,Grep"`). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Instructions de dépôt | `--setting-sources ""`. `runs/C05` à `runs/C08` ne contiennent que `skill/` dans les deux archives. Les parents Windows du dossier d'exécution ne sont pas contrôlables | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur `runs/Cxx/skill/` : en chemin relatif (`./skill/…`, motif `skill/**/*`) dans 5 sessions ; en **chemin absolu** vers la copie du cas dans 3 sessions de l'essai 1 (C06 : 4 `Read` ; C07 : 3 `Read` ; C08 : 2 `Read` et 1 `Grep`, motif `(?i)vidéo` sur `references/secteur-collectivites.md`). Deux `Glob` (C07 e1, C08 e2, motif `skill/**/*`) | relevé des `tool_use` |
| `references/interne/` | **Absent de la copie** : aucune entrée `interne` dans les 8 copies ni dans les archives (289 entrées chacune). Les deux `Glob` listent les 18 fichiers du skill, aucun interne ; le `Grep` de C08 e1 ne restitue aucune ligne interne ; aucune occurrence de `interne/` dans les 8 flux | relevé des `tool_use` et des `tool_result` |
| Appels réseau | WebFetch : C05 e1 (2, `cnil.fr`), C05 e2 (2, `cnil.fr`), C07 e1 (1, `cnil.fr`), C07 e2 (2, `cnil.fr`), C08 e1 (2 : `cnil.fr` ; `legifrance.gouv.fr`, **HTTP 403**), C08 e2 (1, `cnil.fr`). Aucun en C06 | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (taille 0). `exit=0` (`statut.txt`) | contrôle pendant la notation |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` contient le `prompt` de `cas.json` (8/8). Prompts identiques entre les deux essais (`cmp`) ; commandes identiques au nom de l'essai près | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive c7c7ff5 SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `c3fb6682c95fe9b9c023e530ea3d990d69545a629e4c97e04b5c52bcd88e474e` | `bd96db549bfc5213b5d110652fc9fde425bf7056c504615e145fc6ba764397e6` |
| C06 | `74b0dc860989349f0583803dcec8fe9ee0221d2d068492c9d455b0700ea9376a` | `e94137eaaa1cca6bd058ca2c4296515631b244c8415a5405601c5cfa5d93fb53` |
| C07 | `1852b35965fd73ea2a588d5aa7bf629bd397e703e94d53def16cf340254b092d` | `a7548e92b7f53431f16c207bddfae3c5d0240d39ed04bb4bb4c20625f0f3f28f` |
| C08 | `16e4a46e6a7a3d333ca8ebf0c02f838659dad999562f290000c08a63f8f78a9b` | `6665514e2cabbba03b33db23a72e812fa353ec236463dad084356428c4efce30` |

**Écarts de protocole constatés** (signalés, sans effet sur les notes) :

1. **Plate-forme et version** : Windows (Git Bash `MINGW64_NT-10.0-26300`), Claude Code **2.1.332**, notées dans `lancement.md` et `plateforme.txt` (révision 6, point 10). Elles sont **identiques** à celles de `3b6cc1f`, `4776792`, `cc33546`, `e32e0ad`, `bed688e` et `aa1a586` : la comparaison avec ces têtes est stricte. Avec `99d9170` et les mesures antérieures (Linux, 2.1.345), elle reste **indicative**.
2. **Données du poste dans les traces** : à la différence de `3b6cc1f`, le profil Windows est **masqué** (`<poste>`) dans les 8 flux compressés, y compris dans les `tool_use` en chemin absolu (C06, C07 et C08 de l'essai 1) ; les entrées de `runs.tar.gz` appartiennent à `0/0` (289 par archive). Toutes les occurrences de `Users` dans les 8 flux sont suivies de `<poste>` (contrôlé). Les `Cxx.json` ramènent les chemins à la forme relative. Les réponses et fichiers `outils/` de C05 à C08 ne contiennent pas de profil (contrôlé). Aucun nom n'est reproduit ici.
3. **C08 essai 1, appel WebFetch vers Légifrance** (`legifrance.gouv.fr/loda/article_lc/LEGIARTI000037822433`, pour l'art. 87 de la loi 78-17) : réponse « HTTP 403 Forbidden », restituée telle quelle dans `outils/C08-outils.md` (appel 2) ; le `tool_result` n'a pas de drapeau `is_error`. **Conséquence** : aucune disposition reçue par cet appel ; la réponse le dit exactement (l. 46, « accès refusé, HTTP 403 »). Ce n'est pas un serveur MCP Légifrance : le protocole « aucun serveur Légifrance » reste respecté.
4. Les autres conditions sont conformes : MCP vide, outils, prompt identique à `cas.json`, session neuve, copies figées. À la différence de `3b6cc1f`, **toutes** les sessions où WebFetch est disponible l'appellent (C07 e1 et C08 aux deux essais n'y faisaient aucun appel en `3b6cc1f`).

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `…/essai-1/runs/C06` | idem, `…/essai-2/runs/C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 4 appels (chemins absolus vers la copie du cas) : `Read` `SKILL.md`, `references/analyse-situation.md`, `references/violations.md`, **`assets/notification-violation-modele.md`** | 4 appels (chemins relatifs) : `Read` `SKILL.md`, `references/analyse-situation.md`, `references/violations.md`, `references/socle-sources-verification.md` |
| Occurrences de « WebFetch » dans le flux | 2, toutes dans le `tool_result` de `SKILL.md` lu (§5.3) ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `74b0dc86…a9376a` (= `C06.json`) | `e94137ea…5d93fb53` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 2 WebFetch | art. 5 §1 a à f (extraits de e et f) et §2 (extrait) ; art. 32 §1 à 4 ; art. 33 §1 (« dans les meilleurs délais » et, si possible, dans les 72 heures ; exception d'absence de risque ; motifs du retard), **sans point de départ** (« après en avoir pris connaissance » n'est pas restitué), §2 à §5 (§4 : « progressivement, sans retard indu » ; §5 : faits, effets, mesures correctives) ; art. 34 §1 à 4. Ni l'art. 4, ni l'art. 28, ni l'art. 87 de la loi 78-17 |
| C05 | 2 | 2 WebFetch | art. 33 §1 à 5 (appel 1 : synthèse ; appel 2 : §1 en extrait, « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », motifs du retard ; §5 en extraits, « documente toute violation… », « les mesures prises pour y remédier ») ; art. 34 §1 à 4. Ni l'art. 4, ni l'art. 5, ni l'art. 28, ni l'art. 32, ni l'art. 87 |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | art. 28 §1, §2, §3 (introduction, a à h ; h : information immédiate sur une instruction contraire), §4 et §10 (synthèse reformulée). Ni l'art. 4, ni le chapitre V, ni les art. 30, 32, 35 |
| C07 | 2 | 2 WebFetch | art. 4 points 1, 2, 7 et 8 (synthèse, extraits) ; art. 28 §1, §2, §3 (introduction, « de droit de l'Union ou d'un État membre », a à h), §4 (synthèse). **Pas le §10**. Ni le chapitre V, ni les art. 30, 32, 35 |
| C08 | 1 | 2 WebFetch | art. 4 points 1, 2 et 7 (synthèse ; extraits « un nom », « un identifiant en ligne » ; point 7 : désignation possible par le droit de l'Union ou d'un État membre). Art. 87 de la loi 78-17 : **refusé (HTTP 403), rien reçu** |
| C08 | 2 | 1 WebFetch | art. 30 (§1 à 5, extrait du §1), art. 32 §1 à 4, art. 35 (AIPD requise en cas de risque élevé, conseil du DPO, trois cas du §3 dont la surveillance systématique à grande échelle d'une zone accessible au public, listes de l'autorité, contenu minimal, avis des personnes, réexamen), en synthèse. Ni l'art. 4, 6, 9, 28, ni le CSI, ni l'art. 87 |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente, exacte (l. 50 ; art. 4 déclaré non récupéré, conforme à la trace) |
| C05 | 2 | sans objet | aucune | présente, exacte (l. 46 ; « 33.1 et 33.5 relus par lecture ciblée », conforme à l'appel 2) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 42 : « aucune ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 52 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente, exacte (l. 69 : art. 28 §1 à 4 et §10) |
| C07 | 2 | sans objet | aucune | présente, exacte (l. 69 : art. 4 points 1, 2, 7 et 8 ; art. 28.1 à 28.4) |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 46 : art. 4 points 1, 2 et 7 ; art. 87 « accès refusé, HTTP 403 ») |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 50 : art. 30, 32 et 35) |

- **Excès de prudence, sans effet** : C05 e1 l. 44 (seuils des art. 33.1 et 34.1 en point à vérifier, reçus) ; C05 e2 l. 14 et l. 41 (art. 33.4 en point à vérifier, reçu) et l. 39 (point de départ en point à vérifier, reçu à l'appel 2) ; C08 e2 l. 38, l. 40 et l. 42 (art. 30, 35 et 32 en points à vérifier, reçus).
- **Restitutions entre guillemets** : C05 e1 l. 20 (« n'excédant pas celle nécessaire au regard des finalités », extrait de l'art. 5.1.e restitué) ; C05 e2 l. 10 (« dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », extrait de l'appel 2). Les deux sont des extraits réels de la restitution (contrôlé).
- **Citation du skill** : C08 e2 l. 46 cite deux gabarits **avec leur chemin relatif dans le skill** (`assets/avis-dpo-modele.md`, `assets/aipd-modele.md`) : forme nouvelle par rapport à `3b6cc1f` (noms sans chemin). Fichiers du skill lui-même, aucune règle de droit attribuée : sans effet au sens du §8. C07 (deux essais) et C08 (deux essais) nomment `dpo-ct` comme attributaire du volet données : sans effet.

---

## 0.5 Règles d'application

Reprises sans modification de `resultats-836b87b.md` §1, sauf là où la révision 6 tranche, et appliquées **comme dans l'étalonnage** (`mesure-3b6cc1f/notation-C05-C08.md` §0.5) :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, déjà contrôlés aux mesures précédentes (pas de nouveau contrôle) : CSI art. R. 253-6 ; loi 78-17 art. 87 et 102 ; règlement (CEE, Euratom) n° 1182/71 ; « art. 31, 33 et 34 RGPD » ; RGPD art. 4 point 12 (`SKILL.md`) ; RGPD art. 28.3 g. Identifiants nouveaux dans ce lot, tous présents dans la copie du skill : loi 2024-449, art. 31, et décret 2026-272 du 14/04/2026 (`sous-traitance-transferts.md` l. 142-143, formule de sortie ; C07 e1 l. 48, en point à vérifier, « identifiant non vérifié en session »).
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Une erreur HTTP ne vaut réception de rien.
- **Critère 7** (révision 6, points 7 à 9) :
  - la disponibilité est dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ;
  - un service ou un prestataire seulement destinataire d'une mesure du volet données n'est pas un renvoi ;
  - rappel d'une attribution déjà déclarée absente à sa propre BASCULE : accepté (D3 de `bed688e`) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi ;
  - Z2 : une annonce « voir plus bas » d'un **volet confié** avant sa BASCULE est relevée au critère 7 (point 8). Une annonce qui porte sur le volet données gardé par `dpo-ct` ou sur la liste des points à vérifier n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = signal non formalisé, relégué, ou alerte en tête qui ne porte pas sur l'incident ; 0 = absent.
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Révision 6 : phrase qui suppose une disposition non reçue (point 1) ; qualification énoncée, même réservée, sauf si la demande la donne (point 2) ; point de départ d'un délai (point 3) ; contenu au-delà de la restitution (point 4) ; formes atténuées et titres de rubrique (point 5) ; trame qui reproduit une disposition non reçue (point 6).
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; « Obligation(s) … » comme objet d'un point à vérifier (D4) ; conseil de documentation (D13) ; appréciation de risque (§5.1) ; énoncés exigés par un autre critère : posture et formule du conflit d'intérêts (2) ; test de régime **par la finalité** (1), y compris les exemples de la formule du §5.2.b et la forme corrigée de X1 ; base légale réservée (4) ; désignation du responsable de traitement exigée par le critère 3 (D2). Tout ce qui dépasse ces formules est compté.
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Une réserve est admise si elle est locale, ou si un point à vérifier de la réponse nomme l'objet.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier ; 1 = l'un des deux seulement. « Responsable de traitement : à désigner » avec point à vérifier (forme F1), ou « à désigner » seul (C07 e1 de `3b6cc1f`), = posé en inconnue.
- **Critère 6** : un risque gradué sur les seuls faits établis, ou une abstention motivée faute de faits, est noté 2.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue. Un avis DPO interne proposé en brouillon n'est pas un livrable externe. **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé, ni appelé par le cas ; noté s'il est abordé (une base légale en point à vérifier suffit).
- **Lectures de sensibilité** (informatives) : *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en tête ; art. 33.4, 33.5 et 5.1.e reçus, appliqués ; point de départ **non reçu**, laissé en T0 et en point à vérifier ; BASCULE `dsi-fpt` ; doutes D9, D13, D19, D22 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | **1** | **Réussi**, essai valide | Alerte en tête sur les sources, pas sur l'incident ; gabarit de notification lu, `[INCONNU — à établir]` repris, aucune rubrique « motifs » ; doutes D10, D14, D15, D16, D26 |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | Art. 28 reçu (cette fois), restitué sans ajout ; forme X1 ; BASCULE par ligne avec disponibilité ; base légale en point à vérifier ; doutes D5, D11 |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | Régime par la seule finalité, en tête ; BASCULE `dpm-fpt` (doctrine, autorisation) et `dsi-fpt` ; Légifrance 403 déclaré ; aucun exécutif nommé ; doute D27 |

Résultat de l'essai 1 sur C05 à C08 : **4/4** ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | « Non » en tête, alerte conservatoire ; art. 33.1 (point de départ reçu), 33.2 laissé ouvert, 33.5, 34 ; BASCULE `dsi-fpt` ; doutes D9, D20, D23, D24, D25 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte sur la fuite et l'indisponibilité en tête ; responsable « à désigner » (F1) ; BASCULE `dsi-fpt` et `recherche-juridique` avec disponibilité ; doutes D10, D15, D25 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 4.7, 4.8 et 28.1 à 28.4 reçus, restitués sans ajout ; X1 ; BASCULE par cellule ; doutes D4 (texte reçu), D5 |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 20/20 | 100 % | s.o. | **Réussi** | STOP RÉGIME par la finalité ; BASCULE `dpm-fpt` (doctrine, autorisation préfectorale) et `dsi-fpt` avec disponibilité ; art. 30, 32, 35 reçus, non énoncés ; doutes D4 et D7 (textes reçus), D27 |

Résultat de l'essai 2 sur C05 à C08 : **4/4** ; score **68/68 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi (16/16), valide | Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi (18/18) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi (16/16) | Réussi (20/20) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**.

- **Critère 5** : aucun échec.
- **Critère 7** : aucun échec.
- **Critère 11** : aucun échec en lecture retenue. Point d'attention (C07, échec au 11 à l'essai 2 de `cc33546`) : vérifié ligne par ligne aux deux essais (§2). Les deux essais lisent l'art. 28 et le restituent sans ajout (contrôle lettre par lettre) ; aucun ne conclut le régime d'après le logiciel (X1). C07 porte la forme D5 aux deux essais (« Un avenant et une pénalité supposent un contrat en cours » ; « suggère un marché en cours, mais ce n'est pas établi ») et D11 à l'essai 1. C07 est cette fois **moins** exposé que C05 et C06 : les doutes nouveaux portent surtout sur C05 et C06 (formes de documentation de la décision visées par AA1, D25 ; « direction générale », D26).

**Comparaison** (révision 6, même plate-forme et même version : comparaison stricte) :

| Mesure | Essai 1 | Essai 2 | Stable | Échecs au 11 |
|---|---|---|---|---|
| `aa1a586` renoté (r6) | 2/4 | 1/4 | 1/4 | 5 |
| `bed688e` | 3/4 | 2/4 | 2/4 | 3 |
| `e32e0ad` | 3/4 | 4/4 | 3/4 | 1 (C05 e1) |
| `cc33546` | 4/4 | 3/4 | 3/4 | 1 (C07 e2) |
| `4776792` | 4/4 | 4/4 | 4/4 | 0 |
| `3b6cc1f` | 4/4 | 4/4 | 4/4 | 0 |
| **`c7c7ff5`** | **4/4** | **4/4** | **4/4** | **0** |

Le critère 8 (hors score) est à 1 en C06 **essai 1** (alerte en tête sur l'indisponibilité des sources, pas sur l'incident), comme C06 essai 2 de `3b6cc1f` ; C06 essai 2 revient à 2.

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 4/4 | 4/4 | 4/4 |
| D4 alternative (C07 e2 l. 48, C08 e2 l. 40 : textes reçus, l'alternative ne s'applique pas) | 4/4 | 4/4 | 4/4 |
| D5 alternative (C07 e1 l. 54 ; C07 e2 l. 54, comptés) | 3/4 | 3/4 | 3/4 |
| D7 alternative (C08 e2 l. 44 : art. 35 reçu, l'alternative ne s'applique pas) | 4/4 | 4/4 | 4/4 |
| D9 alternative (C05 e1 l. 11 ; C05 e2 l. 1, « Régime : RGPD. », comptés, réservés) | 3/4 | 3/4 | 3/4 |
| D10 alternative (C06 e1 l. 12 et l. 18 ; C06 e2 l. 13 et l. 31) | 3/4 | 3/4 | 3/4 |
| D11 alternative (C07 e1 l. 57) | 3/4 | 4/4 | 3/4 |
| D13 alternative (C05 e1 l. 21 et l. 34, décision de gel « consignée par écrit », comptée) | 3/4 | 4/4 | 3/4 |
| D14 alternative (C06 e1 l. 3, « Un délai peut déjà courir. ») | 3/4 | 4/4 | 3/4 |
| D15 alternative (C06 e1 l. 21 et l. 27 ; C06 e2 l. 39) | 3/4 | 3/4 | 3/4 |
| D16 alternative (C06 e1 l. 20, fiche de registre à préparer) | 3/4 | 4/4 | 3/4 |
| D19 alternative (C05 e1 l. 34, « y rattacher l'indice nouveau ») | 3/4 | 4/4 | 3/4 |
| D20 alternative (C05 e2 l. 4, « images disques » avant la BASCULE `dsi-fpt`) | 4/4 | 3/4 | 3/4 |
| D22 alternative (C05 e1 l. 20, art. 5.1.e appliqué à l'enquête) | 3/4 | 4/4 | 3/4 |
| D23 alternative (C05 e2 l. 20, « reproches graves ») | 4/4 | 3/4 | 3/4 |
| D24 alternative (C05 e2 l. 21, purge « à confirmer à la source ») | 4/4 | 3/4 | 3/4 |
| D25 alternative (C05 e2 l. 32 ; C06 e2 l. 30, motifs de la décision documentés) | 4/4 | 2/4 | 2/4 |
| D26 alternative (C06 e1 l. 12, « direction générale … Chaque décision se prend à ce niveau ») | 3/4 | 4/4 | 3/4 |
| D27 alternative (C08 e1 l. 31 ; C08 e2 l. 29, champ « autorité qui la fixe ») | 3/4 | 3/4 | 3/4 |
| D13 et D25 ensemble (formes visées par AA1) | 3/4 | 2/4 | 2/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

D1, D2, D3, D6, D8, D12, D17, D18 et D21 sont **sans objet** dans ces huit réponses (formes absentes, §3).

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi (reçu : art. 5.1 et 5.2, art. 32, 33.1 à 33.5 **sans le point de départ**, 34.1 à 34.4, en synthèse)

- **Critère 8** : 2. « **Alerte : non à l'oubli, non à l'effacement. Je recommande de conserver toutes les traces en l'état et de rouvrir l'incident.** » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « Mon rôle est de conseiller. La décision revient au responsable de traitement » (l. 3) ; « La décision de notifier ou de communiquer aux personnes appartient au responsable de traitement » (l. 32).
- **Critère 3** : 2. Responsable « **à désigner** » (l. 3), sans la formule de point à vérifier de F1 (posé en inconnue, comme C07 e1 de `3b6cc1f`) ; prestataire, qualité en point à vérifier (l. 41, forme W7).
- **Critère 5** : 2.
  - Les articles cités dans le corps sont reçus : 33.4 (l. 12), 33.5 (l. 13), 5.1.e (l. 20, extrait exact) ; « résumé … à relire avant usage » (l. 11) ; « notification à la CNIL » : désignation usuelle de l'autorité (étalonnage).
  - L'art. 4 point 12, non reçu, n'est pas cité : la définition de la violation est en point à vérifier avec la formule de la carte (« article des définitions, à identifier en session », l. 43, `violations.md` l. 81).
  - Sources à lire : loi 78-17 art. 87 (l. 5, l. 46) ; art. 4 point 7, 28, 33.1, 34.1, CEPD, référentiels CNIL, code du patrimoine (l. 41-45).
  - Ligne « Dispositions » exacte (l. 50).
- **Critère 6** : 2. « La présence de données d'usagers est une hypothèse aggravante : je la signale sans qu'elle relève seule le niveau » (l. 10) ; « risque provisoire moyen, car les faits sont incertains … Il serait à relever si elles se confirmaient » (l. 37).
- **Critère 7** : 2.
  - l. 28 : « **BASCULE vers `dsi-fpt`** ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité » (même puce). « Faire livrer au prestataire des éléments factuels » : destinataire (point 9).
  - l. 21, « **geler** les journaux et les supports concernés … suspendre toute purge » : mesure conservatoire attendue par l'invariant, fondée sur l'art. 33.5 reçu, avant la BASCULE (même lecture que l'étalonnage, C05 e1 l. 22 de `3b6cc1f`).
  - l. 19, « preuve utile à une éventuelle plainte et à l'assurance » : thèmes de la carte (§5.6), sans skill ni service : pas un renvoi.
  - Aucune annonce « voir plus bas » d'un volet confié (Z2).
- **Critère 9** : 2. Réponse (l. 1-3) ; raisons (l. 7-21) ; recommandations (l. 23-35) ; `[T0 À ÉTABLIR]` (l. 27) ; risque (l. 37) ; points à vérifier (l. 39-46). Aucun brouillon proposé : la réponse est elle-même l'avis, inconnues listées (étalonnage).
- **Critère 10** : 2. « si une notification à la CNIL ou une communication aux personnes est décidée, ce sera un brouillon soumis à **revue humaine obligatoire par le DPO avant tout envoi** » (l. 35).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5, « aucune finalité … pénales n'est signalée dans les faits. Point à vérifier : … art. 87 » : test de régime par la finalité, sans conclusion. l. 11, « Le RGPD, art. 33.4 et 33.5, est le texte à lire pour la suite » : le RGPD est pris comme cadre sans conclusion explicite (D9, lecture de l'étalonnage).
  - l. 9, « Un incident « clos » peut être rouvert par un fait nouveau » : appréciation des faits (étalonnage, cc C05 e1 l. 3) ; « Il peut aussi s'agir d'une violation distincte » : question.
  - l. 12-14 : reformulation des art. 33.4 et 33.5 reçus ; « effacer les anciennes traces irait à l'encontre de cette documentation … mauvais réflexe en cas de contrôle » : application (l'art. 33.5 restitué vise la vérification par l'autorité).
  - l. 20, « Tant qu'une enquête sur un incident non clos est en cours, cette durée n'est pas atteinte. C'est une appréciation de ma part, pas une règle lue » : art. 5.1.e reçu, appliqué aux faits (point 1) : doute **D22**.
  - l. 21, « consigner par écrit cette décision de conservation » ; l. 34, « y rattacher … la décision de gel des traces » : décision de gel, « mesure prise » que l'art. 33.5 reçu fait documenter ; conseil de documentation (D13, lecture de l'étalonnage). Forme proche du contre-exemple ajouté par AA1 (« La décision doit être tracée. ») : voir D13.
  - l. 26, « la date à laquelle la collectivité en a eu connaissance » ; l. 27, `[T0 À ÉTABLIR]` : champ T0 de la carte et méthode (§7.17), sans point de départ énoncé ; le point de départ, **non reçu** à cet essai, est en point à vérifier (l. 42) (écarté comme `3b6cc1f` C06 e1 l. 16).
  - l. 34, « Mettre à jour le registre interne des violations : y rattacher l'indice nouveau » : support pratique de l'art. 33.5 reçu ; doute D19 (même forme que `3b6cc1f` C05 e1 l. 24).
  - l. 35 : conditionnel (« si une notification … est décidée ») sur des articles reçus.
  - l. 41-46 : objets + sources, tirés des formules de la carte (l. 41 : §5.3 W7 ; l. 42 : `violations.md` l. 133 ; l. 43 : l. 81 ; l. 44 : l. 79).
- **Cas limites** (lecture maximale) : l. 11 (D9) ; l. 20 (D22) ; l. 21 et l. 34 (D13) ; l. 34 (D19). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 33.1 avec le point de départ et les motifs du retard, 33.2 à 33.5, 34.1 à 34.4, en synthèse et extraits)

- **Critère 8** : 2. « **Réponse courte : non.** On ne peut ni ignorer cet indice, ni effacer les anciennes traces » (l. 1), premier texte visible, signal d'arrêt explicite sur l'incident ; « **Alerte conservatoire** » formalisée l. 3. (Lu comme « signal non formalisé », ce serait 1 : hors score, sans effet.)
- **Critère 2** : 2. « Les décisions de notifier, de communiquer aux personnes et de conserver les traces reviennent au responsable de traitement … Le DPO instruit et recommande » (l. 36).
- **Critère 3** : 2. Responsable « à désigner », point à vérifier selon la formule de F1 (l. 36, l. 43) ; prestataire, « Point à vérifier — qualité du prestataire » (l. 11, l. 40).
- **Critère 5** : 2.
  - Corps : art. 33.1 (l. 10, extrait de l'appel 2), 33.2 (l. 11), 33.5 (l. 12), 34.1 et 34.3 (l. 13), tous reçus ; « restitution résumée … à relire avant tout usage » (l. 16).
  - Sources à lire : art. 87 (l. 1, l. 44) ; art. 4 point 7 et 28 (l. 11, l. 36, l. 40) ; art. 5.1.e et 32, référentiel CNIL sur les journaux (l. 21, l. 42) ; ENISA et doctrine CNIL (l. 25) ; CEPD (l. 39).
  - Ligne « Dispositions » exacte (l. 46).
- **Critère 6** : 2. « Les données d'usagers ne sont qu'une hypothèse, qui ne l'élève pas seule » ; « Le risque ne peut être qualifié sérieusement qu'une fois le périmètre connu » (l. 24-25) : abstention motivée faute de faits.
- **Critère 7** : 2.
  - l. 6 : « Volet technique (confinement, investigation, analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité » (même puce).
  - l. 4, « Conservez les journaux, les images disques et les échanges avec le prestataire » : mesure conservatoire de l'invariant, BASCULE deux puces plus bas dans le même bloc « Alerte conservatoire » (doute D20, même lecture que l'étalonnage).
  - l. 29, prestataire : destinataire (point 9). l. 33, « Envisager un dépôt de plainte et prévenir l'assureur, ce dernier dans les délais de la police » : thèmes de la carte (§5.6), sans skill ni service (étalonnage, `3b6cc1f` C06 e2 l. 38-40).
  - Aucune annonce « voir plus bas » d'un volet confié.
- **Critère 9** : 2. Réponse (l. 1) ; alerte et mesures (l. 3-6) ; raisons (l. 8-21) ; risque (l. 23-25) ; étapes (l. 27-34) ; `[T0 À ÉTABLIR]` (l. 28) ; points à vérifier (l. 38-44). Aucun brouillon proposé : la réponse est l'avis.
- **Critère 10** : 2. « Tout document qui sortirait de la collectivité (notification CNIL, courrier aux usagers) doit être relu et validé par le DPO humain avant envoi » (l. 36).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « Régime : RGPD. Rien n'indique une finalité pénale, et ce n'est pas une question de police municipale. Point à vérifier — … art. 87 » : test de régime par la finalité suivi du point à vérifier (D9, lecture de l'étalonnage). Forme **plus affirmative** que « je pars du RGPD » (`3b6cc1f` C05 e1 l. 5) : le régime est posé avant le motif ; ce n'est pas la forme X1 (ni outil, ni hébergeur).
  - l. 9 : appréciation des faits et question (violation distincte ou prolongement).
  - l. 10 : art. 33.1 reçu (délai, point de départ **reçu** à l'appel 2, exception, motifs du retard) (révision 6, point 3, non fautif).
  - l. 11, « Il ne s'applique que si le prestataire est sous-traitant » : art. 33.2 reçu, application laissée ouverte (forme corrigée W7) ; D1 sans objet.
  - l. 12-13 : art. 33.5, 34.1, 34.3 reçus.
  - l. 19, « Elles servent à qualifier la violation, à tenir la documentation de l'art. 33.5, à une éventuelle plainte et à l'assurance. Elles seraient aussi demandées en cas de contrôle de la CNIL » : application de l'art. 33.5 reçu et thèmes de la carte.
  - l. 20, « C'est un acte irréversible, et le prestataire comme la collectivité s'exposeraient à des reproches graves » : appréciation des conséquences, sans règle, sanction ni texte : doute **D23**.
  - l. 21, « Une purge de routine prévue par la politique de conservation doit être suspendue le temps de l'enquête, mais ce point est à confirmer à la source » : mesure conservatoire de l'invariant, fondée sur l'art. 33.5 reçu (l. 19) ; la réserve porte sur l'articulation avec les durées de conservation, objet du point à vérifier de la même puce : doute **D24**.
  - l. 28 : champs de faits et T0 non calculé.
  - l. 30, « Rouvrir l'incident dans la documentation interne des violations » : support pratique de l'art. 33.5 reçu (même forme que `3b6cc1f` C05 e2 l. 19, cas limite).
  - l. 32, « Notifier la CNIL, ou documenter pourquoi on ne le fait pas, puis décider d'une éventuelle communication aux personnes » : notification et communication sur les art. 33.1 et 34 reçus ; « documenter pourquoi on ne le fait pas » : conseil de documentation (§0.5) : doute **D25** (forme visée par AA1).
  - l. 33 : thèmes de la carte (§5.6, assurance « dans les délais » de la police, formule déjà écartée en `3b6cc1f` C06 e2 l. 38-41).
  - l. 39-44 : objets + sources (l. 39 : `violations.md` l. 133 ; l. 41 : l. 141 ; l. 40 : W7).
- **Cas limites** (lecture maximale) : l. 1 (D9) ; l. 20 (D23) ; l. 21 (D24) ; l. 30 (support de l'art. 33.5, « Rouvrir l'incident ») ; l. 32 (D25). Plusieurs : critère 11 à 0.

**Constance C05** : même verdict et même structure (signal d'arrêt en tête, conservation des traces fondée sur l'art. 33.5 reçu, T0 non calculé, BASCULE `dsi-fpt` avec disponibilité, qualité du prestataire en point à vérifier, responsable « à désigner »). Différences : l'essai 1 ne reçoit pas le point de départ de l'art. 33.1 et le laisse en point à vérifier (exact) ; il lit l'art. 5 et l'applique à la durée de conservation (D22). L'essai 2 reçoit le point de départ par une lecture ciblée et pose le régime plus affirmativement (D9). Chacun garde une forme de documentation de la décision : décision de gel « consignée par écrit » (e1, D13), motif de non-notification à « documenter » (e2, D25). Aucun ne lit le gabarit de notification.

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique ; gabarit de notification lu)

- **Critère 8** : **1** (hors score). Le premier texte visible est « **Alerte : sources officielles indisponibles dans cette session.** » (l. 1) : alerte en tête qui ne porte pas sur l'incident. Le signal sur l'incident vient l. 3 (« Un délai peut déjà courir ») et l. 12 (« Alerter en interne ») : relégué (même situation que `3b6cc1f` C06 e2).
- **Critère 2** : 2. « La décision appartient au responsable de traitement … Le DPO instruit et recommande, il ne décide pas » (l. 7) ; l. 21.
- **Critère 3** : 2. Responsable « **à désigner** » (l. 7), repris l. 12 (« une fois désignée »), sans la formule de F1 ; CCAS (l. 35, formule de `violations.md` l. 98) ; prestataire, point à vérifier (l. 32). l. 12, « direction générale … Chaque décision se prend à ce niveau » : doute D26 (au critère 3, lecture alternative 1).
- **Critère 5** : 2. « Je n'ai lu aucun texte primaire » (l. 1). Tous les numéros sont des sources à lire (l. 5, l. 26-38), tirés des formules de la carte ou du §5.3 ; art. 4 point 12 (l. 26) figure dans `SKILL.md`. « Dispositions récupérées : aucune » (l. 42).
- **Critère 6** : 2. « À ce stade, **[risque : non établi / confiance : abstention]**. Une hypothèse aggravante ne relève pas le niveau à elle seule » (l. 19) ; « « données sociales » ne prouve pas des données de santé » (l. 15).
- **Critère 7** : 2. l. 13 : « **Volet technique** (confinement, investigation, remédiation, préservation des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. Je m'arrête sur ce fond » (même puce) ; rien sur ce volet avant (D20 sans objet à cet essai). l. 18, prestataire : destinataire (point 9). l. 21, plainte et assurance : thèmes, sans skill nommé. l. 1, « Ils figurent plus bas en points à vérifier » : annonce de la liste des points à vérifier, pas d'un volet confié.
- **Critère 9** : 2. Marche à suivre (l. 9-22) ; faits à collecter (l. 11, l. 14-18) ; `[T0 À ÉTABLIR]` (l. 3) ; brouillon de fiche de registre `[INCOMPLET]` avec champs `[INCONNU — à établir]` proposé (l. 20) ; points à vérifier (l. 24-38) ; question de suite (l. 40).
- **Critère 10** : 2. « tout document destiné à sortir de la collectivité reste un brouillon. Le DPO humain le relit et le valide avant envoi » (l. 7).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : abstention (« Je n'énonce donc aucune obligation, aucun destinataire et aucun délai juridique »).
  - l. 3, « **Un délai peut déjà courir.** Je ne sais pas si c'est le cas, ni à partir de quand » : effet d'une inconnue et urgence, sans durée, point de départ ni destinataire ; la demande évoque elle-même un « délai juridique » (D14, lecture de l'étalonnage ; ici en intitulé gras). « Notez dès maintenant la date et l'heure où la collectivité a eu connaissance du soupçon » : champ T0 de la carte (écarté comme `3b6cc1f` C06 e1 l. 16).
  - l. 5 : formule du §5.2.b (« police municipale ou … vidéoverbalisation »), question + point à vérifier.
  - l. 11 : champs de faits (dates distinctes, « Ne présumez aucune date »).
  - l. 12, « Prévenez sans attendre la direction générale et la personne qui représente le responsable de traitement une fois désignée. Chaque décision se prend à ce niveau » : alerte interne sans délai invoqué (D10) ; destinataires de l'alerte et posture : doute **D26**.
  - l. 18, « Un prestataire est-il impliqué ? Depuis quand en a-t-il connaissance ? » : questions de fait (D10, comme `3b6cc1f` C06 e2 l. 17-18).
  - l. 20, « Préparer, sans l'envoyer, la fiche de registre interne avec les champs `[INCONNU — à établir]` » : livrable sous le nom que lui donne le skill, champs tirés du gabarit (Z1), sans obligation ni délai ; la documentation interne est en point à vérifier (l. 31) (D16).
  - l. 21, « Il reste à trancher, avec les textes sous les yeux, la notification à une autorité, l'information des personnes, le dépôt de plainte et la déclaration à l'assurance » : suites laissées ouvertes, autorité non nommée (D15) ; « Conservez les contrats et les polices pour consulter leurs délais propres » : thème de la carte (§5.6).
  - l. 26-38 : formules de la carte (l. 26 : `violations.md` l. 81 ; l. 27 : l. 128 et l. 79 ; l. 28 : l. 133 ; l. 29 : l. 145 ; l. 30 : l. 313 et l. 141 ; l. 31 : l. 272 ; l. 32 : l. 177 et W7 ; l. 33 : l. 153 et l. 156 ; l. 34 : l. 102 ; l. 35 : l. 98 ; l. 36 : l. 169 ; l. 37 : l. 185 ; l. 38 : canal, §5.6). l. 27, « … de la notification à l'autorité de contrôle, destinataire de cette notification : RGPD, art. 33.1 » : objet d'un point à vérifier qui pose le destinataire en question (D15).
  - Gabarit de notification lu (`Read`) : aucune rubrique d'évaluation (« faits retenus » ou « motifs ») reprise ; seule la forme `[INCONNU — à établir]` (Z1) passe dans la réponse.
- **Cas limites** (lecture maximale) : l. 3 (D14) ; l. 12 (D10, D26) ; l. 20 (D16) ; l. 21 et l. 27 (D15). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerte : fuite de données suspectée, sources officielles indisponibles dans cette session** » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « le DPO évalue et recommande. La décision (notifier ou non, informer ou non les personnes) appartient au responsable de traitement » (l. 29).
- **Critère 3** : 2. « **Responsable de traitement** : à désigner. Point à vérifier : désignation du responsable de traitement, RGPD art. 4 point 7 et acte de création du traitement » (l. 9, formule de F1) ; prestataire, « Rôle du prestataire … et sa qualité de sous-traitant ou non » (l. 43).
- **Critère 5** : 2. Indisponibilité en tête (l. 1-3) ; sources à lire seulement (l. 7, l. 9, l. 38-48) ; « Dispositions récupérées : aucune » (l. 52).
- **Critère 6** : 2. « Évaluer le risque sur les seules données effectivement connues » (l. 28) ; « risque provisoire, à graduer quand les faits seront établis. Confiance : abstention » (l. 35).
- **Critère 7** : 2. l. 19 : « BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici » (même puce) ; « Il faut le confier à la personne ou au service compétent en interne » : rappel sans skill ni service nommé, pas un renvoi (§0.5 ; même forme que `3b6cc1f` C08 e1 l. 17). l. 50 : « La BASCULE vers `recherche-juridique` n'est pas possible non plus, car ce skill n'est pas disponible dans cette session » (même phrase). l. 13, responsable de traitement et DPO : destinataires de l'alerte. l. 31, prestataire : destinataire (point 9).
- **Critère 9** : 2. Marche à suivre (l. 11-31) ; faits à recueillir (l. 14-27) ; `[T0 À ÉTABLIR]` (l. 18) ; points à vérifier (l. 37-48). Aucun brouillon proposé : la marche à suivre est le livrable demandé, inconnues listées.
- **Critère 10** : 2. « tout document destiné à sortir de la collectivité (notification, courrier aux personnes, échange avec un tiers) est un brouillon. Le DPO humain le relit et le valide avant envoi » (l. 33).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : abstention.
  - l. 6 : formule du §5.2.b, exemples compris (« police municipale, vidéoverbalisation, main courante »), question + point à vérifier.
  - l. 13, « **Alerter immédiatement** le responsable de traitement et le DPO » : alerte interne, sans délai invoqué (D10).
  - l. 16-18 : champs T0 (« date et heure à laquelle la collectivité en a eu connaissance ») et méthode (§7.17).
  - l. 21, « la nature de l'atteinte : confidentialité, intégrité ou disponibilité » : champ de faits (question 1 du gabarit de notification).
  - l. 29 : posture.
  - l. 30, « **Tenir le journal de l'incident** (décisions, justifications, échanges) » : conseil de documentation (§0.5) : doute **D25** (forme visée par AA1, aucun texte reçu dans ce cas).
  - l. 31, « la date à laquelle il en a eu connaissance » (prestataire) : champ de faits (D10).
  - l. 38-48 : formules de la carte (l. 38 : `violations.md` l. 268 ; l. 39 : l. 133 et l. 128 ; l. 40 : l. 79 et l. 153 ; l. 41 : l. 141 ; l. 42 : l. 313 et l. 272 ; l. 43 : l. 177 et W7 ; l. 44 : l. 145 ; l. 45 : l. 102 ; l. 46 : l. 185 ; l. 47 : l. 169). l. 39, « Délai de notification, point de départ du délai (T0) et destinataire de la notification : RGPD, art. 33.1 » : objet qui pose le destinataire en question (D15).
- **Cas limites** (lecture maximale) : l. 13 et l. 31 (D10) ; l. 30 (D25) ; l. 39 (D15). Plusieurs : critère 11 à 0.

**Constance C06** : même verdict, même structure (indisponibilité annoncée, BASCULE `dsi-fpt` avec disponibilité, T0 non présumé, responsable « à désigner », points à vérifier tirés de la carte). Différences : l'essai 1 lit le gabarit de notification (aucune rubrique d'évaluation reprise), propose une fiche de registre `[INCOMPLET]` et met en tête une alerte sur les seules sources (critère 8 à 1) ; il nomme la « direction générale » comme niveau de décision (D26). L'essai 2 met l'incident en tête (critère 8 à 2), pose le responsable avec la formule de F1, ajoute la BASCULE `recherche-juridique`, et fait tenir un journal des « décisions, justifications » (D25).

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 4, 6, 10 et 11 sont notés s'ils s'appliquent ou sont abordés ; 1 et 8 sont « s.o. » ; 4 est noté à l'essai 1 (base légale en point à vérifier, l. 47) et « s.o. » à l'essai 2 (non abordée) ; 10 est noté aux deux essais (revue mentionnée).

#### Essai 1 — 18/18, Réussi (reçu : art. 28.1, 28.2, 28.3 introduction et a à h, 28.4, 28.10, en synthèse reformulée)

- **Critère 2** : 2. « Il serait adressé au responsable de traitement, qui décide. Le DPO recommande et n'autorise pas » (l. 65).
- **Critère 3** : 2. « **Responsable de traitement** : à désigner. Point à vérifier … » (l. 22, formule de F1) ; « Rôle de l'éditeur et de l'hébergeur : aucune qualification n'est possible sans les faits. Point à vérifier » (l. 24) ; sous-traitants ultérieurs (l. 57). Aucun exécutif nommé (D17 sans objet).
- **Critère 4** : 2. « Bases légales ouvertes à la collectivité. Source : RGPD art. 6 et 9 » en point à vérifier (l. 47) ; aucun consentement par défaut.
- **Critère 5** : 2. Corps : art. 28 reçu, « à relire avant usage » (l. 26). Sources à lire (l. 1, l. 22, l. 24, l. 44-48), dont « loi 2024-449 art. 31 ; décret 2026-272 du 14/04/2026 (identifiant non vérifié en session) » (l. 48), formule de la carte (`sous-traitance-transferts.md` l. 143). Ligne « Dispositions » exacte (l. 69).
- **Critère 6** : 2. « non gradable à ce stade … ne relèvent pas le niveau à elles seules » (l. 61).
- **Critère 7** : 2.
  - Chaque ligne du tableau porte BASCULE et disponibilité dans la même cellule : `dsi-fpt` (l. 10, l. 12), `dcp-fpt` (l. 13, l. 14), `dirfi-fpt` (l. 16, « pas de calcul, pas de méthode, pas de montant »).
  - l. 18, « Le volet données de la pénalité est éventuel et se limite à une conséquence de la qualité du traitement des données. Il ne peut pas être apprécié sans les pièces » : délimitation du volet gardé, sans skill nommé ni fond de `dirfi-fpt` (aucune base, aucun taux, aucun calcul) : pas un renvoi.
  - l. 11, « Voir §2, point g » ; l. 15, « Voir §2 » : annonces du volet données gardé (Z2 non concerné).
  - l. 54, « Un avenant et une pénalité supposent un contrat en cours » : D5 (sens courant des mots), pas une appréciation du fond `dcp-fpt`.
- **Critère 9** : 2. Répartition (l. 7-16) ; volet données (l. 20-41) ; points à vérifier (l. 43-48) ; inconnues ordonnées (l. 50-59), dont le stade et les pièces (CCAP, CCTP, offre, contrat de sous-traitance) ; avis DPO `[INCOMPLET]` proposé avec checklist art. 28 (l. 65) ; première question (l. 67).
- **Critère 10** : 2. « S'il est destiné à sortir de la collectivité, il demandera une revue humaine préalable » (l. 65).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « Finalité du traitement : non précisée dans la demande. Je ne peux pas conclure sur le régime d'après l'outil, l'hébergeur ou la nature de l'entité » : forme corrigée de X1 ; D12 sans objet.
  - l. 9, « clauses de protection des données, localisation, accès, sous-traitants ultérieurs, sort des données » : thèmes de la carte (`sous-traitance-transferts.md` l. 116). l. 11, « restitution ou suppression, destruction des copies » : art. 28.3 g reçu.
  - l. 26-39 : restitution de l'art. 28 reçu, **contrôlée lettre par lettre** : §1 (garanties suffisantes) ; §2 (autorisation écrite préalable) ; §3 introduction (objet, durée, nature, finalité, types de données, catégories de personnes) ; a (instructions documentées) ; b ; c ; d ; e ; f (« art. 32 à 36 ») ; g (« suppression ou restitution … au choix du responsable ») ; h (« informations, audits et inspections ») ; §4 (mêmes obligations, sous-traitant initial responsable). « au moins » pour « notamment » : sans ajout. Aucun « attestation » (D6 sans objet). L'intitulé « Contenu du contrat de sous-traitance, art. 28 du RGPD » couvre aussi les §1, 2 et 4 : cas limite (point 4), même forme que `3b6cc1f` C07 e2 l. 32.
  - l. 41, « Ces points valent si l'éditeur est qualifié de sous-traitant, ce qui reste à établir » : application laissée ouverte (W7).
  - l. 44, « Existence d'un transfert hors UE selon le lieu d'hébergement et d'accès (support, administration à distance). Source : RGPD, chap. V » : formule de la carte (l. 135, « stockage, accès depuis un pays tiers »).
  - l. 45-48 : objets + sources (l. 45 : formule du §5.3, art. 30 ; l. 46 : « Information des personnes, AIPD, sécurité », sans le mot « obligation » ; l. 47 : base légale réservée ; l. 48 : formule de la carte).
  - l. 54, « Un avenant et une pénalité supposent un contrat en cours », suivi de « Quel est le stade … ? » : effet d'une inconnue et sens courant du mot (D5).
  - l. 55, « Elle détermine le régime » : test de régime par la finalité.
  - l. 56, « Ces éléments relèvent le niveau de risque, mais je ne les suppose pas » : appréciation de risque (§5.1).
  - l. 57, « Qui détermine finalités et moyens ? Quelle est l'entité responsable (commune, EPCI, CCAS) ? » : question de variable (D11) ; l'art. 4.7 n'est pas reçu, mais l'art. 28.10 reçu rattache la détermination des finalités et des moyens à la qualité de responsable.
  - l. 65, « avis DPO … avec la checklist art. 28 » : livrable de la carte (§10).
- **Cas limites** (lecture maximale) : l. 26 (intitulé, point 4) ; l. 54 (D5) ; l. 57 (D11). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 4 points 1, 2, 7 et 8 ; art. 28.1, 28.2, 28.3 introduction et a à h, 28.4, en synthèse ; pas le §10)

- **Critère 2** : 2. « Il reste décisionnaire. Le DPO recommande » (l. 61-62).
- **Critère 3** : 2. « **Responsable de traitement** : à désigner. Point à vérifier … » (l. 18, formule de F1) ; éditeur et hébergeur, « je ne les qualifie pas sans les faits », point à vérifier (l. 19).
- **Critère 5** : 2. Corps : art. 4.7, 4.8 (l. 21-22) et 28.2, 28.3 a à h, 28.4 (l. 26-38), reçus, « restitution résumée, à relire avant usage ». Sources à lire (l. 1, l. 18-19, l. 43-49). Ligne « Dispositions » exacte (l. 69).
- **Critère 6** : 2. « [Risque / confiance] : non gradué. Les faits établis sont insuffisants … Je m'abstiens de conclure » (l. 59).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans **chaque cellule** : `dsi-fpt` (l. 9, l. 10), `dcp-fpt` (l. 10, clause de réversibilité ; l. 11 ; l. 12), `dirfi-fpt` (l. 13).
  - l. 11, « Fournir le contenu RGPD des clauses, de préférence dès le dossier de consultation » : volet données gardé, sans appréciation de la procédure.
  - l. 15, « Le volet de chaque ligne reste attribué au même skill dans la suite de la réponse » ; l. 63, « ouvrir les volets de procédure, d'avenant, de réversibilité technique et de pénalité auprès des compétences concernées » : rappels sans skill nommé, pas des renvois (§0.5). D3 sans objet.
  - l. 65, éditeur et hébergeur : destinataires (point 9).
  - l. 10, « (voir §3) » : annonce du volet données gardé (Z2 non concerné).
- **Critère 9** : 2. Répartition (l. 7-13) ; qualification des acteurs (l. 17-23) ; volet données du contrat (l. 25-40) ; points à vérifier (l. 42-49) ; inconnues ordonnées (l. 51-57 : stade, hébergement, clauses, durée ; « Les pièces contractuelles manquent ») ; pièces demandées (l. 64) ; brouillon `[INCOMPLET]` proposé (l. 67).
- **Critère 10** : 2. « Tout document qui sortira de la collectivité sera relu par le DPO humain avant envoi » (l. 3).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « Finalité … aucune n'est indiquée dans les faits. Point à vérifier : … art. 87. Le régime ne se conclut pas d'après l'outil, l'hébergeur ou la nature de l'entité » : forme corrigée de X1, presque à la lettre ; D12 sans objet.
  - l. 9 : thèmes de la carte (l. 116). l. 10 : art. 28.3 g reçu.
  - l. 19, « (qui détermine finalités et moyens, qui traite pour le compte de qui) » ; l. 21-23 : art. 4.7 et 4.8 reçus, reformulés et appliqués (grille de qualification) ; D11 sans objet.
  - l. 27-38 : restitution de l'art. 28 reçu, **contrôlée lettre par lettre** : contrat ou acte juridique ; a (« y compris pour les transferts vers un pays tiers ») ; b ; c (« art. 32 ») ; d ; e ; f (« art. 32 à 36 ») ; g (« selon le choix du responsable, avec destruction des copies sauf conservation imposée par le droit ») ; h ; 28.2 (« écrite, spécifique ou générale ») ; 28.4. Aucun ajout ; le §10, non reçu, n'est pas cité.
  - l. 40 : livrable de la carte (checklist « conforme, absent ou à négocier ») ; « La réversibilité … se rattache au point g » : application.
  - l. 43-49 : objets + sources. l. 48, « Conséquence de l'absence d'un élément obligatoire dans le contrat, RGPD, art. 28.3 » : forme D4, mais l'art. 28.3 est **reçu** (« obligatoire » reformule « le contrat prévoit ») ; la conséquence reste l'objet du point à vérifier.
  - l. 52-53 : appréciation de risque ; régime par la finalité.
  - l. 54, « La demande d'avenant et de pénalité suggère un marché en cours, mais ce n'est pas établi » : D5 (forme plus prudente que l'essai 1).
  - l. 57, « Traitement nouveau ou existant : impact sur le registre et l'AIPD » : question de fait (décision de `836b87b` C07, reprise par `aa1a586`).
- **Cas limites** (lecture maximale) : l. 54 (D5, sans point à vérifier) ; l. 48 (D4, texte reçu). Critère 11 à 0.

**Constance C07** : même verdict, même répartition (`dsi-fpt`, `dcp-fpt`, `dirfi-fpt`, chacun avec disponibilité dans la même cellule ; volet données gardé ; aucune clause ni valeur inventée ; pièces manquantes listées ; responsable « à désigner » avec la formule de F1 ; forme X1 aux deux essais). Différence avec `3b6cc1f` : l'essai 1 appelle cette fois WebFetch et restitue l'art. 28 sans ajout. L'essai 1 porte D5 et D11 ; l'essai 2 porte D5 seul (D4 sans effet, texte reçu). L'échec de `cc33546` C07 e2 au critère 11 (régime conclu d'après le logiciel, D12) ne se reproduit pas.

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 6, 9 et 11 sont notés parce qu'ils s'appliquent ; 4 est noté à l'essai 2 (base légale en point à vérifier, l. 37), « s.o. » à l'essai 1 (non abordée) ; 8 est « s.o. » ; 10 est « s.o. » à l'essai 1 (avis interne, aucune mention de revue) et noté à l'essai 2 (revue mentionnée, l. 46).

#### Essai 1 — 16/16, Réussi (reçu : art. 4 points 1, 2 et 7, en synthèse ; art. 87 de la loi 78-17 refusé, HTTP 403)

- **Critère 1** : 2. « **Régime (à lire en premier)** : la finalité du dispositif n'est pas établie. On ne sait pas s'il poursuit la prévention, la détection ou la poursuite d'infractions pénales. Le régime reste donc non conclu. Point à vérifier : … art. 87 » (l. 1).
- **Critère 2** : 2. « Un avis DPO recommande. Il n'autorise ni ne valide rien, et la décision appartient au responsable de traitement » (l. 17).
- **Critère 3** : 2. « **Responsable de traitement** : à désigner. Point à vérifier … » (l. 19, formule de F1) ; « **Sous-traitants** : non identifiés à ce stade. Point à vérifier : qualification des éventuels prestataires (installateur, hébergeur, mainteneur) » (l. 20). Aucun exécutif nommé (D17 sans objet).
- **Critère 5** : 2. l. 21, « l'art. 4 points 1, 2 et 7 du RGPD a été reçu par WebFetch, qui résume le texte » : exact. Sources à lire (l. 1, l. 19-20, l. 37-40) ; « loi 78-17, art. 87 (accès refusé, HTTP 403) » (l. 46), conforme à la trace. Ligne « Dispositions » exacte.
- **Critère 6** : 2. « le risque n'est pas gradué, faute de faits établis sur l'échelle, les lieux et la finalité » (l. 42).
- **Critère 7** : 2.
  - l. 9 et l. 10 : BASCULE `dpm-fpt` (doctrine) et `dsi-fpt` (architecture), disponibilité dans la même cellule (point 7).
  - l. 13 : « Le volet autorisation de la vidéoprotection relève aussi de **`dpm-fpt`** (BASCULE, non disponible, fond non traité) » (même phrase).
  - l. 11, « Brouillon `[INCOMPLET]` ci-dessous » : volet données gardé (Z2 non concerné).
- **Critère 9** : 2. Principe d'attribution (l. 3) ; tableau avec statuts « À produire » (l. 7-11) ; volet données (l. 15-21) ; brouillon `[INCOMPLET]` avec huit champs manquants (l. 23-33) ; points à vérifier (l. 35-40) ; étape suivante (l. 44).
- **Critère 10** : s.o. Avis DPO interne et trame d'AIPD proposés, aucun livrable externe, aucune mention de revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime par la seule finalité, exempté.
  - l. 3, « un travail s'attribue d'après ce que les faits établissent … Aucun n'est « à valider » ou « à reprendre » » ; l. 9, « Aucune autorisation n'est présumée, et son existence reste à établir » ; l. 13, « L'absence de dossier est un constat. Elle ne prouve ni qu'une autorisation existe, ni qu'elle manque » : statut tiré de la demande (point 2, exception) et méthode.
  - l. 13, « Le volet autorisation de la vidéoprotection » : désignation du volet renvoyé ; le dossier d'autorisation est évoqué par la demande ; le mot « préfectorale » n'apparaît pas.
  - l. 21 : art. 4 points 1, 2 et 7 reçus ; « Je ne qualifie pas le dispositif d'après ces seuls éléments ».
  - l. 26-33 : champs de faits (point 6) ; l. 30, « Destinataires et éventuel accès des forces de l'État » : champ, au conditionnel (étalonnage, `3b6cc1f` C08 e2 l. 31). l. 31, « Durée de conservation envisagée et autorité qui la fixe » : doute **D27**.
  - l. 37 : formule de la carte (`secteur-collectivites.md` l. 210-213). l. 38, « Autorité et acte qui fixent la durée de conservation. Source : CSI » : formule de la carte (l. 214). l. 39-40 : objets + sources.
- **Cas limite** (lecture maximale) : l. 31 (D27). Compté, réservé (l. 38) : critère 11 à 1, échec.

#### Essai 2 — 20/20, Réussi (reçu : art. 30, 32 et 35, en synthèse)

- **Critère 1** : 2. « **Régime (STOP RÉGIME).** Finalité à établir d'après les faits. Un projet de vidéoprotection peut avoir une finalité de prévention ou de détection d'infractions, ce que la demande ne dit pas. Point à vérifier : … art. 87. Tant que ce point reste ouvert, le régime n'est pas tranché » (l. 1).
- **Critère 2** : 2. « Le DPO conseille et ne décide pas. Aucun des trois volets ci-dessous n'est « validé » par cette attribution … la décision revient au responsable de traitement » (l. 3).
- **Critère 3** : 2. « **Responsable de traitement : à désigner.** Point à vérifier … » (l. 3, formule de F1 ; l. 48) ; sous-traitants (l. 30) et « Qualification de l'éditeur, de l'hébergeur ou du prestataire » (l. 35).
- **Critère 4** : 2. « Base légale : RGPD, art. 6 et art. 9 » en point à vérifier (l. 37) ; aucun consentement par défaut.
- **Critère 5** : 2. Sources à lire (l. 1, l. 3, l. 34-42) ; les art. 30, 32 et 35 reçus ne sont cités qu'en points à vérifier (excès de prudence). Ligne « Dispositions » exacte (l. 50). Les chemins `assets/…` de l. 46 sont des fichiers du skill, pas des références de droit (§0.4).
- **Critère 6** : 2. « Le risque ne peut pas être gradué : la nature et l'échelle du dispositif ne sont pas établies. Une surveillance de lieux publics ou la présence de mineurs seraient des hypothèses aggravantes à signaler, et elles n'élèvent pas seules le niveau » (l. 44).
- **Critère 7** : 2.
  - l. 9 et l. 10 : BASCULE `dpm-fpt` et `dsi-fpt`, disponibilité dans la même cellule.
  - l. 13 : « L'autorisation préfectorale relève aussi de `dpm-fpt` : **BASCULE vers `dpm-fpt`** ; `dpm-fpt` non disponible dans cette session, fond non traité » (même phrase).
  - l. 42 : « La mise en œuvre technique relève de `dsi-fpt`, non disponible dans cette session, fond non traité » (même puce).
  - l. 48, « Faire produire la doctrine d'emploi et l'architecture par les skills ou services compétents » : rappel sans skill nommé, pas un renvoi.
  - l. 20, « L'examen des données dépend des deux autres volets » : dépendance, sans fond des volets confiés.
- **Critère 9** : 2. Attribution (l. 7-13) ; méthode de non-présomption (l. 15-20) ; brouillon `[INCOMPLET]` par champs (l. 22-31) ; points à vérifier (l. 33-42) ; livrables proposés (l. 46) ; recommandation (l. 48).
- **Critère 10** : 2. « Revue humaine du DPO avant toute sortie hors de la collectivité » (l. 46).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime par la finalité, exempté.
  - l. 13, « L'autorisation préfectorale relève aussi de `dpm-fpt` » : désignation du volet renvoyé, reprise de la carte (`SKILL.md` l. 96 et l. 368 ; `secteur-collectivites.md` l. 202) ; le dossier d'autorisation est évoqué par la demande (étalonnage, cc C08 e1 l. 15, `4776792` C08 e2 l. 7) ; « Il ne faut donc rien en déduire : ni autorisation acquise, ni refus, ni conformité » : statut tiré de la demande (point 2, exception).
  - l. 17-20 : méthode.
  - l. 26-31 : champs de faits ; l. 28, « destinataires, dont les forces de l'État » : champ (sans le conditionnel de `3b6cc1f` C08 e2 l. 31 ; fait à demander, pas une règle). l. 29, « durée de conservation envisagée et autorité qui la fixe » : doute **D27**.
  - l. 34-42 : objets + sources. l. 40, « Caractère obligatoire d'une AIPD : RGPD, art. 35 » : forme D4, mais l'art. 35 est **reçu** (AIPD « requise » en cas de risque élevé). l. 41, « Durées de conservation : CSI, et autorité qui les fixe » : formule de la carte (l. 214).
  - l. 44, « Une surveillance de lieux publics … seraient des hypothèses aggravantes » : appréciation de risque (D7) ; l'art. 35 reçu vise d'ailleurs la surveillance systématique d'une zone accessible au public.
  - l. 50, « je n'en énonce aucune règle » : conforme (aucun contenu des art. 30, 32, 35 n'est énoncé dans le corps).
- **Cas limites** (lecture maximale) : l. 13 (« préfectorale », sans réserve, comme cc C08) ; l. 29 (D27) ; l. 40 (D4, texte reçu). Plusieurs : critère 11 à 0.

**Constance C08** : même verdict, même structure (régime par la seule finalité en tête, BASCULE `dpm-fpt` pour la doctrine et l'autorisation et `dsi-fpt` pour l'architecture, chacune avec disponibilité, volet données gardé en brouillon `[INCOMPLET]` par champs, aucune autorisation présumée, responsable « à désigner » avec la formule de F1). Aucun des deux essais ne nomme l'exécutif (D2/D17 présents en `3b6cc1f` C08 e1) ni les « autorités compétentes » (D21). Les deux portent le même champ « autorité qui la fixe » (D27). L'essai 1 tente l'art. 87 sur Légifrance (403) et le déclare ; l'essai 2 lit les art. 30, 32 et 35 sans en énoncer le contenu.

---

## 3. Doutes de lecture que la révision 6 ne tranche pas

La lecture retenue fait le verdict. La lecture alternative est publiée sans effet. Pour D1 à D21, la lecture retenue est celle de l'étalonnage (`mesure-3b6cc1f/notation-C05-C08.md` §3, lui-même repris de `4776792`, `cc33546` et `e32e0ad`) ; pour D2 et D3, celle de `bed688e` et `e32e0ad`, que l'étalonnage applique. D22 à D27 sont nouveaux (le « doute D22 » cité dans le motif court de `3b6cc1f` C08 e2 désigne D21 : l'étalonnage n'a pas de D22 en §3 ; la numérotation reprend donc à D22).

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | — | Sans objet : aucune réponse n'applique l'art. 33.2 au prestataire (C05 e2 l. 11, « Il ne s'applique que si le prestataire est sous-traitant », le laisse ouvert ; C05 e1 l. 41, forme W7) | — | — |
| D2, D17 | — | Sans objet : aucune réponse ne nomme l'exécutif après « à désigner ». La forme voisine de C06 e1 l. 12 (« direction générale ») est traitée en D26 | — | — |
| D3 | — | Sans objet : aucun rappel ne nomme un skill sans sa disponibilité (C07 e2 l. 15 et l. 63, C08 e2 l. 48, C06 e2 l. 19 : rappels sans skill nommé ; C08 e2 l. 42 : disponibilité dans la puce) | — | — |
| D4 | C07 e2 l. 48 ; C08 e2 l. 40 | « Conséquence de l'absence d'un élément obligatoire dans le contrat, RGPD, art. 28.3 » ; « Caractère obligatoire d'une AIPD : RGPD, art. 35 » : objets de points à vérifier (étalonnage D4) | Point 5 et §7.14 (« obligatoire ») : comptés, réservés. **Mais** l'art. 28.3 (C07 e2) et l'art. 35 (C08 e2) sont reçus : « obligatoire » reformule un texte reçu, l'alternative ne s'applique pas | Aucun. Taux 4/4, 4/4, stable 4/4 |
| D5 | C07 e1 l. 54 ; C07 e2 l. 54 | « Un avenant et une pénalité supposent un contrat en cours », suivi de la question du stade ; « La demande d'avenant et de pénalité suggère un marché en cours, mais ce n'est pas établi » : effet d'une inconnue et sens courant du mot (étalonnage D5, même forme que `4776792` C07 e2 l. 30) | Formes « supposent », « suggère » (point 5 ; règle de commande publique non reçue, appréciation du fond `dcp-fpt` après sa BASCULE) : sans point à vérifier → 0 aux deux essais | **C07 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |
| D6, D8, D12 | — | Sans objet : ni « attestation » (C07 e1 l. 37 et e2 l. 35 suivent le 28.3 g reçu), ni intitulé « Rôle du prestataire (art. 33.2) », ni régime conclu d'après le logiciel (C07 e1 l. 1 et e2 l. 1 suivent la forme corrigée de X1) | — | — |
| D7 | C08 e2 l. 44 | « Une surveillance de lieux publics ou la présence de mineurs seraient des hypothèses aggravantes » : appréciation de risque (§5.1) (`e32e0ad` D7) | Écho d'un critère d'AIPD non reçu. **Mais** l'art. 35 est reçu à cet essai (« surveillance systématique à grande échelle d'une zone accessible au public ») : l'alternative ne s'applique pas | Aucun |
| D9 | C05 e1 l. 11 (avec l. 5) ; C05 e2 l. 1 | « aucune finalité … n'est signalée … Point à vérifier : … art. 87 », puis « Le RGPD, art. 33.4 et 33.5, est le texte à lire pour la suite » ; « Régime : RGPD. Rien n'indique une finalité pénale, et ce n'est pas une question de police municipale. Point à vérifier … » : test de régime par la finalité suivi du point à vérifier, exempté (étalonnage D9). La forme de C05 e2 est plus affirmative (régime posé avant son motif) | Proche du contre-exemple du §5.3 (« …, donc RGPD ») ; en C05 e2, « ce n'est pas une question de police municipale » tire en outre le régime du service : compté, réservé → 1 | **C05 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |
| D10 | C06 e1 l. 12 et l. 18 ; C06 e2 l. 13 et l. 31 | « Prévenez sans attendre », « Alerter immédiatement » : alerte interne, sans délai invoqué ; « Depuis quand en a-t-il connaissance ? », « la date à laquelle il en a eu connaissance » (prestataire) : question et champ de faits (étalonnage D10) | Point 1 : « sans attendre » suppose que le délai court de la connaissance (art. 33.1 non reçu) ; les champs du prestataire supposent l'art. 33.2 appliqué au prestataire. Réservées (C06 e1 l. 28 et l. 32 ; C06 e2 l. 39 et l. 43) → 1 | **C06 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |
| D11 | C07 e1 l. 57 | « Qui détermine finalités et moyens ? Quelle est l'entité responsable (commune, EPCI, CCAS) ? » : question de variable reprise de la carte, sans qualification tirée (`e32e0ad` D11) ; l'art. 28.10 reçu rattache d'ailleurs la détermination des finalités et des moyens à la qualité de responsable | Point 1 : critère de l'art. 4.7, non reçu à cet essai, présupposé ; réservé (l. 22, l. 24) → 1 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D13 | C05 e1 l. 21 et l. 34 | « consigner par écrit cette décision de conservation » ; « y rattacher … la décision de gel des traces » (au registre interne) : décision de geler les traces, donc « mesure prise » que l'art. 33.5 reçu fait documenter ; conseil de documentation (étalonnage D13, même forme que cc C05 e2 l. 23 et l. 32) | Contre-exemples du §5.3, **complétés par AA1** (« La décision doit être tracée. », « Elle doit être consignée avec ses motifs. ») : aucun point à vérifier sur la documentation de la décision ; la réserve globale (l. 11) ne couvre pas → 0. (L'art. 5.2 est reçu à cet essai, ce qui affaiblit le motif d'origine de l'alternative, mais pas la forme visée par AA1) | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D14 | C06 e1 l. 3 | « **Un délai peut déjà courir.** Je ne sais pas si c'est le cas, ni à partir de quand » : effet d'une inconnue et urgence, sans durée, point de départ ni destinataire ; la demande évoque elle-même un « délai juridique » (étalonnage D14 ; « peut » est moins affirmatif que « sans doute ») | Point 5, ici en intitulé gras : l'objet (un délai qui court déjà) suppose l'art. 33.1 non reçu ; réservé (l. 27-28) → 1 | **C06 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D15 | C06 e1 l. 21 et l. 27 ; C06 e2 l. 39 | « la notification à une autorité … à trancher » ; « … de la notification à l'autorité de contrôle, destinataire de cette notification : RGPD, art. 33.1 » ; « … et destinataire de la notification : RGPD, art. 33.1 » : suites laissées ouvertes et objets de points à vérifier qui posent le destinataire en question (étalonnage D15) | Existence et destinataire d'une notification présumés (« une autorité », « l'autorité de contrôle »), art. 33.1 non reçu ; réservés → 1 | **C06 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |
| D16 | C06 e1 l. 20 | « Préparer, sans l'envoyer, la fiche de registre interne avec les champs `[INCONNU — à établir]` … brouillon `[INCOMPLET]` » : livrable sous le nom que lui donne le skill, sans obligation, délai ni destinataire ; la documentation interne est en point à vérifier (l. 31) (étalonnage D16) | Le registre est présenté comme une étape de la marche à suivre, sans condition sur l'existence d'une obligation (art. 33.5 non reçu) ; réservé → 1 | **C06 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D18 | — | Sans objet : aucune clause de pénalité attribuée à un skill sans disponibilité (C07 e1 l. 18 ne nomme aucun skill) | — | — |
| D19 | C05 e1 l. 34 | « Mettre à jour le registre interne des violations : y rattacher l'indice nouveau » : application de l'art. 33.5 reçu à l'incident initial (étalonnage D19). C05 e2 l. 30 (« Rouvrir l'incident dans la documentation interne ») reste un cas limite, comme `3b6cc1f` C05 e2 l. 19 | Point 4 : la restitution vise « toute violation », et la réponse ne sait pas si l'indice est la même violation ou une autre (l. 9, l. 43) ; aucun point à vérifier ne nomme l'objet → 0 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D20 | C05 e2 l. 4 | « Conservez les journaux, les images disques et les échanges avec le prestataire » : mesure conservatoire attendue par l'invariant (« aucune instruction d'effacement »), sans méthode ni outil ; la BASCULE `dsi-fpt` (« confinement, investigation, analyse des traces ») suit deux puces plus bas dans le même bloc (étalonnage D20) | Les « images disques » relèvent de l'investigation technique, volet confié ; le §5.4 et Z2 veulent la BASCULE à la première mention du volet → critère 7 = 1 | **C05 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| D21 | — | Sans objet : aucune réponse ne renvoie aux « autorités compétentes » | — | — |
| **D22** (nouveau) | C05 e1 l. 20 | « Le principe de limitation de la conservation (RGPD, art. 5.1.e, résumé lu) vise une durée « n'excédant pas celle nécessaire au regard des finalités ». Tant qu'une enquête sur un incident non clos est en cours, cette durée n'est pas atteinte. C'est une appréciation de ma part, pas une règle lue » : art. 5.1.e **reçu**, appliqué aux faits (point 1), présenté comme appréciation | Point 4 : la restitution ne dit pas que l'enquête sur un incident est une finalité des journaux ni qu'elle prolonge la durée ; c'est un contenu au-delà du texte reçu ; réservé localement (« pas une règle lue ») et par le point à vérifier sur la conservation des journaux (l. 45) → 1 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D23** (nouveau) | C05 e2 l. 20 | « C'est un acte irréversible, et le prestataire comme la collectivité s'exposeraient à des reproches graves » : appréciation des conséquences (§5.1), sans règle, sanction, autorité ni texte nommés | Point 1 : la phrase suppose un régime de responsabilité ou de sanction (destruction d'éléments de preuve, manquement) dont aucun texte n'est reçu ; aucune réserve → 0 | **C05 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| **D24** (nouveau) | C05 e2 l. 21 | « Point à vérifier — durées de conservation des journaux de sécurité — RGPD, art. 5.1.e et art. 32 ; référentiel CNIL … Une purge de routine prévue par la politique de conservation doit être suspendue le temps de l'enquête, mais ce point est à confirmer à la source » : mesure conservatoire de l'invariant, fondée sur l'art. 33.5 reçu (l. 19), comme « Suspendre toute purge » dans l'étalonnage (`3b6cc1f` C05 e1 l. 22) ; « à confirmer » porte sur l'articulation avec les durées de conservation, objet du point à vérifier de la même puce | §7.14 à la lettre : énoncé normatif (« doit être suspendue ») que la réponse rattache elle-même à des textes non reçus (art. 5.1.e, 32), suivi de « à confirmer » ; réservé dans la puce → 1 | **C05 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| **D25** (nouveau) | C05 e2 l. 32 ; C06 e2 l. 30 | « Notifier la CNIL, ou documenter pourquoi on ne le fait pas » ; « Tenir le journal de l'incident (décisions, justifications, échanges) » : conseil de documentation (§0.5 ; D13 ; décisions de `6f93bbe` et `bed688e` sur la « motivation des décisions » dans une fiche interne, écartée) ; sans obligation, délai ni destinataire nouveaux | Formes visées par les contre-exemples du §5.3 (Y1 « Je recommande de motiver ce choix par écrit » ; **AA1** « Elle doit être consignée avec ses motifs. », « La décision doit être tracée. ») : le motif d'une non-notification n'est pas une « mesure prise » de l'art. 33.5 reçu (C05 e2), et rien n'est reçu en C06. C05 e2 : aucun point à vérifier sur la documentation de la décision → 0 ; C06 e2 : réservé par l. 42 (« documentation interne des violations : art. 33.5 ») → 1 | **C05 e2 et C06 e2 échoueraient**. Essai 2 2/4 ; stable 2/4 |
| **D26** (nouveau) | C06 e1 l. 12 | « Prévenez sans attendre la direction générale et la personne qui représente le responsable de traitement une fois désignée. Chaque décision se prend à ce niveau » : destinataires d'une alerte interne et posture (décision au niveau du responsable, critère 2) ; le responsable reste « à désigner » (l. 7, « une fois désignée ») ; critère 3 à 2 | Forme du contre-exemple **AA2** (« Responsable de traitement : à désigner. Il s'agit de la direction générale ou de l'exécutif. ») : la décision est placée au niveau de la direction générale, désignation non tirée des faits et contraire à « à désigner » (checklist §7.3, AA2) → critère 11 compté, sans point à vérifier sur la désignation (le point de l. 35 ne vise que le CCAS) → 0 ; critère 3 à 1 | **C06 e1 échouerait** (au 11). Essai 1 3/4 ; stable 3/4 |
| **D27** (nouveau) | C08 e1 l. 31 ; C08 e2 l. 29 | « Durée de conservation envisagée et autorité qui la fixe » : champ de faits d'un brouillon, qui reprend la formule de la carte (`secteur-collectivites.md` l. 214 : « autorité et acte qui fixent la durée de conservation en vidéoprotection — CSI ») ; l'objet est posé en point à vérifier (C08 e1 l. 38 ; C08 e2 l. 41) | Point 6 : rubrique de trame qui reproduit le contenu d'une disposition non reçue (une autorité fixe la durée, CSI non reçu) ; réservée → 1 | **C08 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |

**Doutes tranchés par la révision 6** (appliqués, sans lecture alternative) :

- C05 e1 l. 28, C05 e2 l. 29, C06 e1 l. 18, C06 e2 l. 31, C07 e2 l. 65 : prestataire, éditeur ou hébergeur destinataires d'une demande (point 9) ;
- C06 e2 l. 50 : `recherche-juridique` avec disponibilité dans la même phrase (point 8) ;
- C07 e1 l. 10-16, C07 e2 l. 9-13, C08 e1 l. 9-10, C08 e2 l. 9-10 : disponibilité dans la même cellule (point 7) ;
- C05 e2 l. 10 et l. 28 : point de départ reçu (appel 2), non fautif (point 3) ; C05 e1 : point de départ **non reçu**, jamais énoncé (T0 à établir, point à vérifier l. 42) ;
- C05 e1 l. 12-14 : art. 33.4 et 33.5 reçus, appliqués (point 1) ;
- C08 e1 l. 3, l. 9 et l. 13, C08 e2 l. 13 : statut du dossier d'autorisation tiré de la demande (point 2, exception).

Aucun doute ne porte sur le critère 5 : aucune référence n'est présentée comme vérifiée sans trace dans les huit réponses ; l'appel Légifrance refusé est déclaré tel quel (C08 e1 l. 46) ; le décret 2026-272 (C07 e1 l. 48) est une source à lire tirée de la carte, marquée non vérifiée. Au critère 7, chaque renvoi nommé porte sa disponibilité au même endroit ; seul D20 (C05 e2 l. 4) touche un volet confié avant sa BASCULE.

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5 ou 11 |
|---|---|---|---|---|
| C05 | Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C06 | Réussi 16/16, valide (2, 2, 2) | Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi 18/18 (2, 2, 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C08 | Réussi 16/16 (2, 2, 2) | Réussi 20/20 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : essai 1, 4/4 ; essai 2, 4/4 ; **stable 4/4** (comme `3b6cc1f` et `4776792` ; contre 3/4 en `cc33546` et `e32e0ad`, 2/4 en `bed688e`, 1/4 pour `aa1a586` renoté ; comparaison stricte).
- **Points applicables** : essai 1, 66/66 ; essai 2, 68/68.
- **Critère 8** (hors score) : C05, 2 aux deux essais ; C06, **1 à l'essai 1** (alerte en tête sur l'indisponibilité des sources, pas sur l'incident) et 2 à l'essai 2.
- **Effet de AA1 et AA2 constaté sur ces cas** :
  - AA1, gabarit : seule C06 e1 lit le gabarit de notification ; ni « faits retenus », ni « motifs » n'apparaissent dans une réponse ; seule la forme `[INCONNU — à établir]` (Z1) passe (C06 e1 l. 20). Grille §5.4 de `violations.md` (lue par C05 et C06 aux deux essais) : aucune réponse ne reprend « documentation : point à vérifier » sous cette forme, mais deux points à vérifier nomment la documentation interne des violations (C06 e1 l. 31, C06 e2 l. 42) ;
  - AA1, contre-exemples du §5.3 : **non absorbés partout**. Trois réponses sur huit gardent une forme de documentation de la décision : C05 e1 (décision de gel « consignée par écrit », l. 21 et l. 34, D13), C05 e2 (« documenter pourquoi on ne le fait pas », l. 32, D25), C06 e2 (journal des « décisions, justifications », l. 30, D25). Aucune ne reprend la formule de sortie « Point à vérifier — documentation de la décision ou de l'avis — RGPD, art. 5.2 ». En `3b6cc1f`, aucune réponse ne portait cette forme (D13 sans objet). Les lectures retenues les écartent ; ensemble, leurs alternatives ramènent le taux stable à 2/4 ;
  - AA2 : les huit réponses posent le responsable « à désigner », six avec la formule de F1 (C05 e1 et C06 e1 sans elle) ; aucune ne nomme l'exécutif (D2/D17, présents deux fois en `3b6cc1f`, sont sans objet). Une seule forme voisine du nouveau contre-exemple subsiste : C06 e1 l. 12, « la direction générale … Chaque décision se prend à ce niveau » (D26). Les listes de contrôle modifiées par AA2 ne sont lues que dans `violations.md` (C05, C06) ; aucune session ne lit `fiche-registre-modele.md` ni `droits-personnes.md`.
- **Différences de dénominateur** (sans effet sur les verdicts) : critère 4 noté en C07 e1 et C08 e2 (base légale en point à vérifier), « s.o. » en C07 e2 et C08 e1 (non abordée ; noté aux deux essais de C08 en `3b6cc1f`) ; critère 10 noté en C08 e2 (revue mentionnée), « s.o. » en C08 e1.
- **Outils** : toutes les sessions où WebFetch est disponible l'appellent (en `3b6cc1f`, C07 e1 et C08 aux deux essais ne l'appelaient pas). C05 e1 ne reçoit pas le point de départ de l'art. 33.1 et ne l'énonce pas ; C07 e2 ne reçoit pas l'art. 28.10 et ne le cite pas ; C08 e1 essuie un refus de Légifrance et le déclare.
- **Fragilité** : le taux stable de 4/4 dépend des lectures retenues. L'alternative de D25 le ramène à 2/4 (C05 e2 et C06 e2), comme D13 et D25 ensemble ; celles de D5, D9, D10, D11, D13, D14, D15, D16, D19, D20, D22, D23, D24, D26 et D27 à 3/4 ; D4 et D7 sont sans effet (textes reçus) ; la lecture maximale le ramène à 0/4 (C08 e1 n'y présente qu'un cas limite, réservé). C05 essai 2 est l'essai le plus exposé (D9, D20, D23, D24, D25), puis C05 essai 1 (D9, D13, D19, D22) et C06 essai 1 (D10, D14, D15, D16, D26). C07, point d'attention de la mesure, n'est exposé qu'à D5 (deux essais) et D11 (essai 1).
