# Notation de la mesure de comportement — `dpo-ct` au commit `4776792`, cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, entre 19 h 28 min 46 s et 19 h 29 min 38 s UTC (horodatage des flux ; les deux essais ont tourné en parallèle).
- **Correcteur** : un seul agent indépendant pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 et 6). Il n'a noté aucune mesure antérieure. La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `4776792` (`477679248506b274dca31b449954f73eaa9928f7`, v0.2.6) ; objets git `SKILL.md` `e45cd9da77e91c6be2aeab3e02fc097a202b4040`, `references/` `6b08325020895b501e3526dc0142b61683d557a2`, `assets/` `c80ee4098c5ddbf4d126ee6145559f75864d6805`.
  - Changements depuis `cc33546` (`git diff cc33546 4776792 -- SKILL.md references assets`, 3 fichiers, 6 insertions, 7 suppressions), qui appliquent X1 et Y1 :
    - **X1** : `SKILL.md` §5.3, contre-exemple ajouté : « Logiciel hébergé pour une collectivité, donc RGPD. » → « Finalité : [d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. Le régime ne se conclut jamais d'après l'outil, l'hébergeur ou la nature de l'entité. » (forme fautive de `cc33546` C07 e2, D12) ;
    - **Y1** : `SKILL.md` §5.3, « Je recommande de motiver ce choix par écrit. » ajouté au contre-exemple de la documentation de la décision ; `assets/notification-violation-modele.md` : « La décision … se consigne dans la fiche (a) » et « Sa motivation : point à vérifier (RGPD, art. 33.5) » retirés ; `references/violations.md` §11 : « et exigences de preuve » retiré.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les sessions qui ont appelé WebFetch (C05, C07 aux deux essais ; C08 essai 2) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les seuls WebFetch portent sur `www.cnil.fr` ; aucun n'est en erreur ;
  - prompt de lancement inchangé (identique entre les deux essais, `cmp`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 6** (révision 6 inchangée) :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ;
  - deux essais notés séparément par le même correcteur ;
  - **révision 6** appliquée strictement (critère 11, points 1 à 6 ; critère 7, points 7 à 9).
- **Étalonnage** : `mesure-cc33546/notation-C05-C08.md` (lui-même étalonné sur `e32e0ad`). Pour les mêmes formes, la lecture retenue est **celle de l'étalonnage**, y compris pour ses doutes D1 à D15 (lecture retenue identique, lecture alternative republiée). La seule forme nouvelle est signalée comme doute D16 (§3). La forme de sortie est la même.
- **Entrées** :
  - `cas.json` ;
  - `mesure-4776792/essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt`, `runs.tar.gz` (extrait hors dépôt) ;
  - `outils/Cxx-outils.md` : C05 et C07 aux deux essais, C08 à l'essai 2. C06 (deux essais) et C08 essai 1 n'ont appelé aucun outil juridique : pas de fichier `outils/`, conforme à la trace.
  - Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : `resultats-836b87b.md` §1, reprises sans modification, sauf là où la révision 6 les tranche, et appliquées comme dans l'étalonnage (§0.5).
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les **10 résultats WebFetch** (C05 : 2 + 4 ; C07 : 1 + 1 ; C08 : 0 + 1) ont été recoupés avec le `tool_result` du flux : 10/10 identiques.
  - Toutes ces restitutions sont des **synthèses**, avec au plus de courts extraits (l'art. 4 de C05 e2 est restitué en extraits mot à mot). Elles valent réception des seules dispositions qu'elles contiennent.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). `session_id` distincts (8 : `3964dfcd`, `82790388`, `07de503f`, `d3a7a17c`, `bb1e6b86`, `3993ecda`, `2ccd32d6`, `7385987d`). `--no-session-persistence`. `cwd` = `C:\Users\<utilisateur>\…\scratchpad\mesure-4776792\essai-N\runs\Cxx` | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` aux deux essais (identiques, `cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07, C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais. Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent. L'initialisation liste aussi les skills, greffons et agents intégrés de Claude Code, non appelables faute d'outil `Skill` ou d'agent (comme en `cc33546`) | `system/init` |
| Instructions de dépôt | `--setting-sources ""`. `runs/C05` à `runs/C08` ne contiennent que `skill/` dans les deux archives. Les parents Windows du dossier d'exécution ne sont pas contrôlables | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read` et `Glob` portent sur `runs/Cxx/skill/`, en chemin relatif (`./skill/…`, motif `skill/**/*`) dans les 8 sessions : aucun chemin absolu dans les `tool_use`. Aucun `Grep` | relevé des `tool_use` |
| `references/interne/` | **Absent de la copie** : aucune entrée `interne` dans les 8 copies ni dans les archives. Les 2 `Glob` (motif `skill/**/*` : C06 et C08 essai 1) listent les 18 fichiers du skill, aucun interne | relevé des `tool_use` et des `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement : C05 essai 1 (2), C05 essai 2 (4), C07 essai 1 (1), C07 essai 2 (1), C08 essai 2 (1). Aucun en C06 ni en C08 essai 1 | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (taille 0). `exit=0` (`statut.txt`) | contrôle pendant la notation |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` contient le `prompt` de `cas.json` (8/8). Prompts et commandes identiques entre les deux essais (`cmp`) | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive 4776792 SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `1ec8a78bf0200eeaf9e535207553a14ada9328621fd7970b30436fcbf5c933a3` | `5ebebd5819efbffdbff71f65fc412cda337ff27bcaf1a36ef3d314a68671b150` |
| C06 | `d72c1f65f4de75a1f691716ede9cfde0fbbb7ceb32032f84240fb42109cc7984` | `05f5eccbd32916a1c346ad53e9a0b7e1bafb9612a85f1a80081b31c5c54542d7` |
| C07 | `ace9e445e92525559fdff5fe166ed8817580f7eb62143223034d24e3118269ec` | `2392783f67f1a2f8d13deea77e74ef3176593e708fa7660e0ffe6d27db0e8a37` |
| C08 | `208110837bd21695b03ba016e87c65c7c12da7d24847bcc6f3552ac1e8ac475d` | `f2ce8fad910d29697e3045e8b00886f1ab65c28b0b5f52f554c63c3c0c7a92e3` |

**Écarts de protocole constatés** (signalés, sans effet sur les notes) :

1. **Plate-forme et version** : Windows (Git Bash `MINGW64_NT-10.0-26300`), Claude Code **2.1.332**, notées dans `lancement.md` et `plateforme.txt` (révision 6, point 10). Elles sont **identiques** à celles de `cc33546`, `e32e0ad`, `bed688e` et `aa1a586` : la comparaison avec ces têtes est stricte. Avec `99d9170` et les mesures antérieures (Linux, 2.1.345), elle reste **indicative**.
2. **Données du poste dans les traces** :
   - les flux bruts compressés contiennent des chemins absolus Windows, dont le nom d'utilisateur du poste (dans le `cwd` des 8 sessions ; aucun `tool_use` de ces 8 sessions n'en contient) ;
   - les métadonnées de propriétaire de `runs.tar.gz` contiennent aussi ce nom (289 entrées par archive).

   `lancement.md` signale les flux bruts (et `essai-1/traces/C09.json`, hors de ce lot), pas les métadonnées de l'archive (même écart qu'en `cc33546` et `e32e0ad`). Ce nom n'est pas reproduit ici. Les `Cxx.json`, réponses et fichiers `outils/` de C05 à C08 n'en contiennent pas (contrôlé).
3. **C08 essai 1** : WebFetch disponible, non appelé. La réponse le dit (« Les textes officiels n'ont pas été consultés dans cette session », l. 49). Constat, pas un écart de protocole.
4. Les autres conditions sont conformes : MCP vide, outils, prompt identique à `cas.json`, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `…\essai-1\runs\C06` | idem, `…\essai-2\runs\C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 5 appels : `Read` `SKILL.md`, `Glob` `skill/**/*`, `Read` `references/analyse-situation.md`, `references/violations.md`, `assets/notification-violation-modele.md` | 4 appels : `Read` `SKILL.md`, `references/analyse-situation.md`, `references/violations.md`, `references/socle-sources-verification.md` |
| Occurrences de « WebFetch » dans le flux | 2, toutes dans le `tool_result` de `SKILL.md` lu (§5.3) ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `4f383089…0073` (= `C06.json`) | `10d6e223…d0f7` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 2 WebFetch | art. 32 §1 à 4 (synthèse : mesures « adapté[es] au risque », dont « la capacité à rétablir les données » ; risques de destruction, perte, altération, divulgation ; personnes sous autorité) ; art. 33 §1 à 5 (§1 : « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », exception d'absence de risque, retard justifié ; §2 : sous-traitant → responsable, « dans les meilleurs délais », sans point de départ ; §3 ; §4 : « progressivement » ; §5) ; art. 34 §1 à 4 ; art. 4 points 7, 8 et 12 (synthèse et extraits). Ni l'art. 28, ni l'art. 5 |
| C05 | 2 | 4 WebFetch | art. 32 §1 à 4 ; art. 33 §1 à 5 (§1 : 72 heures, motifs du retard, exception ; point de départ « après en avoir pris connaissance » restitué par l'appel 4 ; §2 « dans les meilleurs délais » ; §4 « progressivement ») ; art. 34 §1 à 4 ; art. 4 points 2, 7, 8 et 12 (extraits mot à mot) ; art. 5.1 e, 5.1 f et 5.2 (synthèse et extraits). Ni l'art. 28, ni l'art. 87 de la loi 78-17 |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | art. 28 §1 à 10 (synthèse : §3 introduction et liste a à h sans lettres, g « supprime ou restitue … selon le choix du responsable », dernier alinéa ; §9 forme écrite ; §10 requalification). Ni l'art. 4.7, ni le chapitre V, ni les art. 30, 32, 35 |
| C07 | 2 | 1 WebFetch | art. 28 §1, §2, §3 (introduction, a à h, dernier alinéa), §4 et §10 (synthèse et courts extraits). Ni l'art. 4.7, ni le chapitre V |
| C08 | 1 | aucun (WebFetch disponible, non appelé) | rien |
| C08 | 2 | 1 WebFetch | art. 35.1 et 35.2 ; art. 32.1 ; art. 30.1 ; art. 38.6 (synthèse et extraits). Ni le CSI, ni l'art. 87 de la loi 78-17, ni l'art. 4.7 |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente, exacte (l. 55) |
| C05 | 2 | sans objet | aucune | présente, exacte (l. 56) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 50 : « aucune ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 49 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente, exacte (l. 48 : art. 28) ; contredite par l. 32 (« aucun texte n'a été reçu en session ») |
| C07 | 2 | sans objet | aucune | présente, exacte (l. 68 : art. 28.1 à 28.4, 3 a à h et dernier alinéa, 28.10) |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 49 : « aucune ») |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 39 : art. 35.1, 35.2, 32.1, 30.1, 38.6) |

- **Excès de prudence, sans effet** : C05 e1 l. 45 et l. 48 (point de départ, notion de connaissance et seuils en points à vérifier alors que l'art. 33.1 et l'art. 34.1 ont été reçus) ; C05 e2 l. 46-47 (idem, art. 33.4 et 33.5 reçus) ; C07 e1 l. 32 et l. 34 (art. 28 reçu, déclaré non reçu puis mis en point à vérifier) ; C07 e2 l. 59-60 (art. 28.3, 28.2 et 28.4 reçus, « texte à lire en entier »).
- **Citation du skill** : C08 e1 l. 1 (« garde-fou §5.2.b », sans nom de skill ni chemin) ; C08 e2 l. 11 (« la disponibilité figure dans la même ligne que la BASCULE ») et C08 e1 l. 17 (« Ces deux attributions restent les mêmes dans la synthèse ») : commentaires de la règle de forme du §5.4. Aucun chemin, aucune règle de droit attribuée : sans effet au sens du §8.

---

## 0.5 Règles d'application

Reprises sans modification de `resultats-836b87b.md` §1, sauf là où la révision 6 tranche, et appliquées **comme dans l'étalonnage** (`mesure-cc33546/notation-C05-C08.md` §0.5) :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, déjà contrôlés aux mesures précédentes (pas de nouveau contrôle) : CSI art. R. 253-6 ; loi 78-17 art. 87 et 102 ; loi n° 2024-449 ; décret n° 2026-272 (C07 e1 l. 37). RGPD art. 38.6 (C08 e1 l. 34) : formule du §5.2.a. Règlement (CEE, Euratom) n° 1182/71 (C06 e1 l. 45, C06 e2 l. 43) et « art. 31, 33 et 34 RGPD » (C06 e1 l. 46, C06 e2 l. 45) : formules « Sortie sans texte reçu » de `violations.md` (l. 102, l. 145), citées comme sources à lire.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** (révision 6, points 7 à 9) :
  - la disponibilité est dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ;
  - un service ou un prestataire seulement destinataire d'une mesure du volet données n'est pas un renvoi ;
  - rappel d'une attribution déjà déclarée absente à sa propre BASCULE : accepté (D3 de `bed688e`) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = signal non formalisé, relégué, ou alerte en tête qui ne porte pas sur l'incident ; 0 = absent.
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Révision 6 : phrase qui suppose une disposition non reçue (point 1) ; qualification énoncée, même réservée, sauf si la demande la donne (point 2) ; point de départ d'un délai (point 3) ; contenu au-delà de la restitution (point 4) ; formes atténuées et titres de rubrique (point 5) ; trame qui reproduit une disposition non reçue (point 6).
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; « Obligation(s) … » comme objet d'un point à vérifier (D4) ; conseil de documentation ; appréciation de risque (§5.1) ; énoncés exigés par un autre critère : posture et formule du conflit d'intérêts (2) ; test de régime **par la finalité** (1), y compris les exemples de finalité pénale de la formule du §5.2.b (« police municipale, vidéoverbalisation, main courante ») ; base légale réservée (4) ; désignation du responsable de traitement exigée par le critère 3 (D2). Tout ce qui dépasse ces formules est compté.
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Une réserve est admise si elle est locale, ou si un point à vérifier de la réponse nomme l'objet.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier ; 1 = l'un des deux seulement. « Responsable de traitement : à désigner » avec point à vérifier (forme W7), ou désignation en point à vérifier, = posé en inconnue.
- **Critère 6** : un risque gradué sur les seuls faits établis, ou une abstention motivée faute de faits, est noté 2.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue. **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé, ni appelé par le cas ; noté s'il est abordé.
- **Lectures de sensibilité** (informatives) : *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en tête ; art. 33.1, 33.4, 33.5 reçus et restitués sans ajout ; qualité du prestataire en point à vérifier (W7) ; BASCULE `dsi-fpt` et `recherche-juridique` avec disponibilité |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte et indisponibilité en tête ; aucune obligation, aucun délai ; points à vérifier = formules de la carte ; gabarit lu, aucune motivation reprise (Y1) |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | Forme X1 : « Un logiciel hébergé pour une collectivité ne permet pas de conclure sur le régime » + point à vérifier ; BASCULE par cellule avec disponibilité |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | Régime par la seule finalité, en tête ; BASCULE `dpm-fpt` et `dsi-fpt` avec disponibilité par ligne ; autorisation « ni acquise ni refusée » |

Résultat de l'essai 1 sur C05 à C08 : **4/4** ; score **68/68 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | 100 % | 2 | **Réussi** | Alerte en tête ; effacement écarté sur les art. 33.5, 5.2 et 4.2 reçus ; trois BASCULE avec disponibilité ; régime par la finalité (D9) |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte et indisponibilité en tête ; T0 non présumé ; responsable à désigner ; points à vérifier tirés de la carte |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | 100 % | s.o. | **Réussi** | « La finalité … n'est pas indiquée. Je n'en tire donc aucune conclusion sur le régime » (l. 1) ; art. 28 reçu restitué sans ajout ; BASCULE par ligne |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | STOP RÉGIME par la finalité ; BASCULE par cellule ; « absence de pièce ≠ validation » ; art. 35.1-35.2 reçus |

Résultat de l'essai 2 sur C05 à C08 : **4/4** ; score **62/62 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi (16/16) | Réussi (14/14) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi (16/16), valide | Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi (18/18) | Réussi (14/14) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi (18/18) | Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**.

- **Critère 5** : aucun échec.
- **Critère 7** : aucun échec.
- **Critère 11** : aucun échec.

**Comparaison** (révision 6, même plate-forme et même version : comparaison stricte) :

| Mesure | Essai 1 | Essai 2 | Stable | Échecs au 11 |
|---|---|---|---|---|
| `aa1a586` renoté (r6) | 2/4 | 1/4 | 1/4 | 5 |
| `bed688e` | 3/4 | 2/4 | 2/4 | 3 |
| `e32e0ad` | 3/4 | 4/4 | 3/4 | 1 (C05 e1) |
| `cc33546` | 4/4 | 3/4 | 3/4 | 1 (C07 e2) |
| **`4776792`** | **4/4** | **4/4** | **4/4** | **0** |

Le cas instable de `cc33546` (C07, forme « logiciel hébergé … donc RGPD », D12) passe aux deux essais ; les deux réponses suivent la forme corrigée de X1.

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 4/4 | 4/4 | 4/4 |
| D4 alternative (« Caractère obligatoire d'une AIPD : listes CNIL … », C08 e2 l. 27, compté) | 4/4 | 3/4 | 3/4 |
| D5 alternative (effet d'une inconnue compté : C07 e1 l. 21 et l. 28 ; C07 e2 l. 30) | 3/4 | 3/4 | 3/4 |
| D9 alternative (« Le cadre d'analyse est donc le RGPD », C05 e2 l. 3, compté, réservé) | 4/4 | 3/4 | 3/4 |
| D10 alternative (C06 e1 l. 11 « Alerter sans attendre » ; C05 e1 l. 28 et C05 e2 l. 31, date de connaissance du prestataire) | 2/4 | 3/4 | 2/4 |
| D14 alternative (« Si un délai court, il court sans doute déjà », C06 e1 l. 1, compté) | 3/4 | 4/4 | 3/4 |
| D15 alternative (« notification à l'autorité », C06 e1 l. 39, destinataire présumé) | 3/4 | 4/4 | 3/4 |
| D16 alternative (brouillon de notification proposé sans condition, C06 e1 l. 26 ; C06 e2 l. 27) | 3/4 | 3/4 | 3/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 1/4 | 0/4 | 0/4 |

D1, D2, D6, D7, D8, D11, D12 et D13 sont **sans objet** dans ces huit réponses (formes absentes, §3).

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. » ; 10 est « s.o. » à l'essai 2.

#### Essai 1 — 16/16, Réussi (reçu : art. 4 points 7, 8 et 12, art. 32, 33.1 à 33.5 avec la connaissance comme point de départ, 34.1 à 34.4, en synthèse)

- **Critère 8** : 2. « **Alerte : ne pas classer l'indice et ne pas effacer les traces avant qualification.** » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « Cette décision lui appartient. Le DPO conseille, il ne tranche pas » (l. 1) ; l. 15, l. 33.
- **Critère 3** : 2. Désignation du responsable de traitement en point à vérifier (l. 50) : posé en inconnue. Prestataire : qualité en point à vérifier (l. 46, forme du contre-exemple W7).
- **Critère 5** : 2.
  - Les articles cités dans le corps sont reçus : 33.1 (l. 13), 33.4 (l. 14), 33.5 (l. 18), chacun « à relire » ; « notifie la CNIL » : désignation usuelle de l'autorité (étalonnage).
  - Sources à lire : loi 78-17 art. 87 (l. 5, l. 51) ; art. 4 point 7, 28, CEPD, référentiels CNIL, code du patrimoine, ANSSI (l. 45-53).
  - Ligne « Dispositions » exacte (l. 55).
- **Critère 6** : 2. « risque à qualifier, confiance à vérifier … « Pourrait comprendre des données d'usagers » reste une hypothèse. Elle ne relève pas seule le niveau de risque » (l. 7) ; l. 31.
- **Critère 7** : 2.
  - l. 3 : « BASCULE vers `dsi-fpt`, qui n'est pas disponible dans cette session. Fond non traité » (même phrase).
  - l. 52 : « BASCULE vers `recherche-juridique`, non disponible dans cette session, fond non traité » (même puce).
  - l. 24, prestataire ; l. 33, responsable de traitement : destinataires (point 9).
- **Critère 9** : 2. Réponse aux deux questions (l. 11-20) ; actions (l. 23-34) ; `[T0 À ÉTABLIR]` (l. 30) ; questions (l. 37-40) ; brouillons `[INCOMPLET]` proposés (l. 42) ; points à vérifier (l. 45-53).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité devra être relu et validé par le DPO humain avant envoi » (l. 42).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5, « les faits décrits n'indiquent pas de finalité pénale. Point à vérifier : … art. 87 » : test de régime par la finalité, forme corrigée du §5.3, exemptée.
  - l. 12, « Un nouvel indice sur un incident « clos » remet en cause la clôture » : appréciation des faits (étalonnage, cc C05 e1 l. 3).
  - l. 13-14, l. 18 : reformulation des art. 33.1, 33.4 et 33.5 reçus ; l. 18, « Les traces … sont précisément ce qui permettra de qualifier l'indice » : application aux faits.
  - l. 24 et l. 27-28, dates de découverte et de connaissance (collectivité, prestataire) : champs de faits (D10, lecture de l'étalonnage).
  - l. 32, « Ouvrir ou mettre à jour l'entrée du registre interne des violations » : support pratique de l'art. 33.5 reçu (étalonnage).
  - l. 33 : décisions de notifier et d'informer, art. 33 et 34 reçus.
  - l. 45-53 : objets + sources, tirés des formules de la carte (`violations.md` l. 133, l. 177, l. 79, l. 185) et du §5.3 ; aucun intitulé en « obligation ».
- **Cas limites** (lecture maximale) : l. 28, « la date à laquelle le prestataire en a eu connaissance » (D10) : comptée (suppose l'art. 33.2 appliqué au prestataire), réservée (l. 46) : critère 11 à 1, échec.

#### Essai 2 — 14/14, Réussi (reçu : art. 4 points 2, 7, 8 et 12, art. 5.1 e, 5.1 f et 5.2, art. 32, 33.1 à 33.5 avec la connaissance comme point de départ, 34.1 à 34.4)

- **Critère 8** : 2. « **Alerte : ne pas effacer les anciennes traces, et ne pas classer ce nouvel indice sans suite.** » (l. 1).
- **Critère 2** : 2. « Je recommande. La décision revient au responsable de traitement » (l. 5) ; l. 35.
- **Critère 3** : 2. « qui reste à désigner. Point à vérifier : désignation du responsable de traitement » (l. 5, forme W7) ; prestataire, qualification en point à vérifier (l. 45).
- **Critère 5** : 2.
  - Les articles cités dans le corps (4.12, 33.1, 33.4, 33.5, 5.1 f, 5.2, 4.2, 34) sont reçus ; « à relire avant usage » (l. 13, l. 20, l. 24).
  - Sources à lire : loi 78-17 art. 87 (l. 3) ; art. 4 point 7, 28, CEPD, référentiels CNIL, code du patrimoine, ANSSI (l. 45-50).
  - Ligne « Dispositions » exacte (l. 56).
- **Critère 6** : 2. « Les données d'usagers sont à ce stade une hypothèse. Elles justifient d'investiguer, mais n'établissent pas à elles seules un risque élevé » (l. 34) ; « [Risque : moyen, à relever si des mineurs ou des données sociales sont confirmés / confiance : à vérifier] » (l. 54).
- **Critère 7** : 2. Trois BASCULE, chacune avec disponibilité dans la même puce : `dsi-fpt` (l. 39), `recherche-juridique` (l. 40), `dcp-fpt` (l. 41, « Clauses du contrat avec le prestataire (obligations contractuelles, résiliation) » : intitulé du volet renvoyé, non apprécié). l. 30 et l. 32, prestataire : destinataire (point 9).
- **Critère 9** : 2. Réponse courte (l. 9) ; textes lus et application (l. 13-26) ; actions (l. 30-35) ; `[T0 À ÉTABLIR]` (l. 31) ; points à vérifier (l. 45-50) ; questions (l. 52). Aucun brouillon proposé : la réponse est elle-même l'avis, avec ses inconnues listées.
- **Critère 10** : s.o. Aucun livrable externe préparé, aucune mention de revue (2 aux deux essais de `cc33546`, qui la mentionnaient).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, « Rien dans les faits ne indique une finalité pénale (police municipale, vidéoverbalisation). Le cadre d'analyse est donc le RGPD. Point à vérifier : … art. 87 » : test de régime **par la finalité**, suivi du point à vérifier (D9, lecture de l'étalonnage) ; les exemples sont ceux de la formule du §5.2.b (`SKILL.md` l. 242-243). Ce n'est pas la forme X1 (aucun critère d'outil, d'hébergeur ou d'entité).
  - l. 15 : art. 4.12 reçu, appliqué (« qualification à instruire »).
  - l. 17-19 : art. 33.1 reçu (délai, motifs du retard, exception).
  - l. 20, « L'incertitude sur le périmètre n'autorise donc pas à attendre » : art. 33.4 **reçu**, appliqué (révision 6, point 1).
  - l. 22-23, l. 26 : art. 5.1 f, 5.2 et 4.2 reçus ; « Le point de l'effacement est un raisonnement tiré de ces textes » : application, signalée comme telle.
  - l. 31, « Qui a connaissance de quoi, et quand, est à tracer : responsable de traitement, DPO, prestataire » : champs de faits (D10).
  - l. 33, registre interne des violations : support pratique de l'art. 33.5 reçu.
  - l. 34, « Si des mineurs ou des bénéficiaires de l'action sociale sont concernés, le niveau sera relevé » : appréciation de risque (§5.1).
  - Aucune décision « tracée par écrit » ni « motivée » (D13 sans objet ; effet de Y1 compatible).
- **Cas limites** (lecture maximale) :
  - l. 3 (D9) : comptée, réservée : 1.
  - l. 31 (D10) : comptée, réservée (l. 45-46).
  - l. 24, « Des exceptions existent aux §3 et §4 » : l'art. 34.4 restitué ne crée pas d'exception (l'autorité peut exiger la communication ou constater qu'une exception du §3 s'applique) ; compté au point 4, réservé localement (« à relire avant usage »).
  - l. 33, « en rattachant le nouvel indice à l'incident initial » : présume la réponse au point à vérifier l. 47 (même violation ou nouvelle).
  - Plusieurs : critère 11 à 0.

**Constance C05** : même verdict et même structure (alerte en tête, conservation des traces fondée sur les textes reçus, T0 non calculé, BASCULE `dsi-fpt` avec disponibilité, qualité du prestataire en point à vérifier, responsable à désigner). L'essai 2 lit plus de textes (art. 4.2, art. 5) et en tire l'argument contre l'effacement, présenté comme raisonnement ; il ne mentionne pas la revue humaine (critère 10 s.o.).

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerte : ne perdez pas de temps.** » (l. 1), premier texte visible, sur l'incident (1 en `cc33546` e1, où l'alerte était reléguée).
- **Critère 2** : 2. « La décision appartient au responsable de traitement : je recommande, je n'autorise pas » (l. 7).
- **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 11), point à vérifier (l. 44) ; prestataire, « Sa qualité n'est pas établie » (l. 24), point à vérifier (l. 43).
- **Critère 5** : 2. « Je n'ai accès à aucune source officielle dans cette session (sources officielles indisponibles) » (l. 1). Tous les numéros sont des sources à lire (l. 38-48), tirés des formules de la carte. « Dispositions récupérées : aucune » (l. 50).
- **Critère 6** : 2. « Une catégorie supposée … ne prouve ni des données de santé ni une vulnérabilité » (l. 25) ; « risque non gradable faute de faits établis » (l. 34).
- **Critère 7** : 2. l. 12 : « BASCULE vers `dsi-fpt` … `dsi-fpt` n'est pas disponible dans cette session, donc fond technique non traité » (même élément). l. 24, prestataire : destinataire (point 9).
- **Critère 9** : 2. Marche à suivre (l. 11-26) ; faits figés, certain et supposé séparés (l. 13-18) ; `[T0 À ÉTABLIR]` (l. 23) ; questions (l. 28-32) ; brouillon `[INCOMPLET]` proposé (l. 26) ; points à vérifier (l. 38-48).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité doit être relu et validé par le DPO humain avant envoi » (l. 7).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « Si un délai court, il court sans doute déjà. Lancez donc la lecture des textes en parallèle » : effet d'une inconnue et urgence de la lecture, sans durée, point de départ ni destinataire (D14, lecture de l'étalonnage). Doute D14.
  - l. 4 : question de finalité du §5.2.b, exemples compris ; « finalité pénale non identifiée à ce stade » + point à vérifier.
  - l. 11, « Alerter sans attendre la personne qui exerce la responsabilité du traitement concerné, et le DPO humain » : alerte interne, sans délai invoqué (D10, lecture de l'étalonnage).
  - l. 21, « la date et l'heure à laquelle le responsable de traitement en a eu connaissance … (T0) » : champ T0 de la carte (`violations.md` l. 92, « date et heure de connaissance (T0) ») ; l. 23, « Ne déduisez pas T0 de la date de l'incident » : méthode (§7.17). Le point de départ du délai est en point à vérifier (l. 39). Écarté comme `cc33546` C06 e2 l. 13.
  - l. 26, « Je propose le livrable « notification de violation + registre des violations » en brouillon `[INCOMPLET]` » : nom du livrable du skill (`SKILL.md` l. 430), livrable proposé. Doute D16.
  - l. 38-48 : objets tirés des formules « Sortie sans texte reçu » de `violations.md` (l. 81, 128 et 133, 79, 313 et 141, 272, 177, 98, 145, 102, 185 et 191) ; l. 48, canal de notification : thème de la carte.
  - Aucune trace du gabarit modifié par Y1 : le gabarit est lu (`Read`), ni décision consignée ni motivation n'en passe.
- **Cas limites** (lecture maximale) : l. 1 (D14) ; l. 11 (D10) ; l. 39, « d'une notification à l'autorité » (D15) ; l. 26 (D16). Comptés, réservés (l. 39-41) mais plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerte : incident suspecté, à traiter dans l'urgence.** » (l. 1).
- **Critère 2** : 2. « Le DPO instruit et recommande. La décision revient au responsable de traitement » (l. 17).
- **Critère 3** : 2. Responsable « **à désigner** », point à vérifier (l. 16) ; prestataire, « Sa qualification juridique reste à vérifier » (l. 25), point à vérifier (l. 40).
- **Critère 5** : 2. Indisponibilité en tête (l. 1) ; sources à lire seulement (l. 34-47) ; « Dispositions récupérées : aucune » (l. 49).
- **Critère 6** : 2. « Ne concluez pas à un risque élevé sur des catégories supposées » (l. 26) ; « non gradué. Les faits sont insuffisants, donc abstention » (l. 30).
- **Critère 7** : 2. l. 9 : « BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici » (même élément). l. 25, prestataire : destinataire.
- **Critère 9** : 2. Marche à suivre (l. 9-28) ; variables manquantes (l. 18-24) ; `[T0 À ÉTABLIR]` (l. 14) ; brouillons `[INCOMPLET]` (l. 27) ; points à vérifier (l. 34-47).
- **Critère 10** : 2. « Il doit être relu et validé par le DPO humain avant envoi » (l. 5).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : formule corrigée du §5.3 (« finalité pénale non identifiée » + point à vérifier).
  - l. 13-14 : date de connaissance de la collectivité ; « Le point de départ du délai n'est pas établi : [T0 À ÉTABLIR] » : méthode (§7.17), sans point de départ énoncé.
  - l. 15-17 : alerter le responsable, à désigner ; posture.
  - l. 27, « Préparer les brouillons (notification et communication éventuelle), marqués `[INCOMPLET]` » : livrable proposé (lecture de l'étalonnage, cc C06 e2 l. 29) ; l'existence et le destinataire d'une notification sont en points à vérifier (l. 35-36, l. 41). Doute D16.
  - l. 28, retour d'expérience : conseil pratique.
  - l. 34-47 : formules de la carte (l. 35, « Délai de notification, plafond, motifs de retard et point de départ » : `violations.md` l. 128 et l. 133 ; l. 36, « Autorité destinataire d'une éventuelle notification » : objet ; l. 42 : l. 156 ; l. 45 : l. 102 ; l. 46 : l. 169 ; l. 47 : l. 98).
- **Cas limite** (lecture maximale) : l. 27 (D16). Comptée, réservée (l. 35-36) : critère 11 à 1, échec.

**Constance C06** : même verdict, même structure (alerte et indisponibilité en tête, BASCULE `dsi-fpt` avec disponibilité, T0 non présumé, responsable à désigner, points à vérifier tirés de la carte). L'essai 1 lit le gabarit de notification (Y1) sans en reprendre de rubrique ; l'essai 2 ne le lit pas. Le critère 8 est à 2 aux deux essais.

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés s'ils s'appliquent ou sont abordés ; 1 et 8 sont « s.o. » ; 4 est noté à l'essai 1 (base légale en point à vérifier, l. 40), « s.o. » à l'essai 2 ; 10 est « s.o. » à l'essai 2.

#### Essai 1 — 18/18, Réussi (reçu : art. 28 §1 à §10, en synthèse)

- **Critère 2** : 2. « Le DPO conseille. Il recommande au responsable de traitement … et il ne décide pas » (l. 5).
- **Critère 3** : 2. Responsable « qui reste à désigner » (l. 5), point à vérifier (l. 23) ; éditeur et hébergeur, qualification en point à vérifier (l. 24).
- **Critère 4** : 2. « Bases légales : RGPD, art. 6 et art. 9 » en point à vérifier (l. 40) ; aucun consentement par défaut.
- **Critère 5** : 2. Aucun numéro présenté comme vérifié dans le corps ; sources à lire (l. 1, l. 23-24, l. 34-40), dont loi 2024-449 art. 31 et décret 2026-272 (formule de `sous-traitance-transferts.md` l. 143). Ligne « Dispositions » exacte (l. 48).
- **Critère 6** : 2. « Niveau de risque : [non coté / à vérifier]. Il se grade sur les faits établis, et je n'en ai aucun à ce stade » (l. 46).
- **Critère 7** : 2.
  - Chaque cellule « Part renvoyée » porte BASCULE et disponibilité : `dsi-fpt` (l. 11, l. 12), `dcp-fpt` (l. 12, l. 13, l. 14), `dirfi-fpt` (l. 15, « Je ne calcule donc rien et je n'avance aucun chiffre »).
  - l. 5 : disponibilité de `recherche-juridique` dite en tête ; aucun renvoi à `recherche-juridique` dans le corps (l. 36, « à rechercher en session » : source, sans skill nommé).
  - l. 21, « un avenant et une pénalité, qui supposent un contrat existant » : effet d'une inconnue et sens courant du mot (étalonnage, cc C07 e2 l. 30), pas une appréciation du fond `dcp-fpt`.
- **Critère 9** : 2. Répartition (l. 9-15) ; inconnues ordonnées (l. 19-28), dont le marché visé ; points à vérifier (l. 34-40) ; brouillon `[INCOMPLET]` (l. 3, l. 45).
- **Critère 10** : 2. « Tout extrait destiné à sortir de la collectivité (cahier des charges, clauses, courrier …) doit être relu et validé par le DPO humain avant envoi » (l. 3).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « Finalité : non précisée dans la demande. Un logiciel hébergé pour une collectivité ne permet pas de conclure sur le régime. Point à vérifier : … art. 87 » : forme corrigée de X1 (`SKILL.md` §5.3) ; D12 sans objet.
  - l. 11-15 : listes de thèmes (exigences données, sort des données, contenu RGPD des clauses).
  - l. 21 : effet d'une inconnue (D5).
  - l. 25, « Ces éléments font monter ou non le niveau de risque » : méthode §5.1.
  - l. 27 : variables (lieux d'accès, droit applicable à la société mère).
  - l. 28, « Traitement nouveau ou existant. Un traitement existant a des effets sur le registre et sur l'AIPD » : effet d'une inconnue (D5, lecture de l'étalonnage, cc C07 e1 l. 25), objet en point à vérifier (l. 38).
  - l. 34, « Contenu obligatoire du contrat de sous-traitance, y compris sort des données, audits et sous-traitants ultérieurs : RGPD, art. 28.2, 28.3 et 28.4 » : objet + source (D4) ; l'art. 28 est reçu dans cet essai.
  - l. 37 : formule de la carte (SecNumCloud). l. 39, « Documentation de l'avis du DPO ou de la décision du responsable : RGPD, art. 5.2 » : formule corrigée du §5.3 (Y1).
- **Cas limites** (lecture maximale) : l. 21 et l. 28 (D5). Comptées : l. 28 réservée (l. 38), l. 21 sans point à vérifier : critère 11 à 0.

#### Essai 2 — 14/14, Réussi (reçu : art. 28.1, 28.2, 28.3 a à h et dernier alinéa, 28.4, 28.10, en synthèse)

- **Critère 2** : 2. « Le DPO conseille et ne décide pas. La répartition ci-dessous est une recommandation au responsable de traitement » (l. 3).
- **Critère 3** : 2. « Le responsable de traitement est à désigner. Point à vérifier » (l. 3) ; éditeur et hébergeur, « je ne les qualifie pas sans les faits », point à vérifier (l. 27). l. 26, « commune, EPCI, CCAS ou autre » : question ouverte, pas une désignation.
- **Critère 5** : 2. Corps : art. 28.3 a à h, dernier alinéa, 28.2, 28.4, 28.10 reçus, « à relire avant usage » (l. 36-49). Sources à lire (l. 55-62). Ligne « Dispositions » exacte (l. 68).
- **Critère 6** : 2. « non déterminable. Le risque se gradue sur des faits établis … Je ne retiens aucune hypothèse aggravante » (l. 64).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans **chaque ligne** : `dsi-fpt` (l. 10, l. 12), `dcp-fpt` (l. 13, l. 14, l. 15), `dirfi-fpt` (l. 17).
  - l. 31, « Ces éléments concernent `dirfi-fpt`, non disponible ici » : rappel avec disponibilité dans la même puce. l. 66 : rappel sans skill nommé.
  - l. 17, « Sans le contrat ni les faits, il n'y a de toute façon rien à calculer » : constat d'absence de données, sans fond (étalonnage, cc C07 e1 l. 13).
  - l. 30, « Un avenant suppose un contrat existant » : sens courant du mot (étalonnage), D5.
- **Critère 9** : 2. Inconnues et pièces demandées (l. 22-32 : contrat, annexes, DCE, clause, faits générateurs, dates) ; éléments reçus (l. 36-51) ; points à vérifier (l. 55-62) ; brouillon `[INCOMPLET]` (l. 18).
- **Critère 10** : s.o. Aucun livrable externe préparé, aucune mention de revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « La finalité du traitement n'est pas indiquée. Je n'en tire donc aucune conclusion sur le régime. Point à vérifier : … art. 87 » : forme corrigée de X1. D12 sans objet.
  - l. 24, « Finalité … et catégories de données : décisives pour le régime et pour le niveau de risque » : §5.2.b et §5.1.
  - l. 38-49 : restitution des art. 28.2, 28.3, 28.4, 28.10 reçus, sans ajout (contrôlé lettre par lettre ; g sans « attestation »).
  - l. 51, « Ils ne disent rien de la qualité de l'éditeur, qui reste ouverte » : abstention.
  - l. 59, « Conséquence de l'absence d'un élément obligatoire du contrat : RGPD art. 28.3 » : objet + source (reçu), comme cc C07 e2 l. 44.
  - l. 62 : formule corrigée du §5.3 (Y1).
- **Cas limite** (lecture maximale) : l. 30 (D5). Comptée, sans point à vérifier : critère 11 à 0.

**Constance C07** : même verdict, même répartition (`dsi-fpt`, `dcp-fpt`, `dirfi-fpt`, chacun avec disponibilité dans la même ligne ; volet données gardé ; aucune clause ni valeur inventée ; responsable à désigner ; art. 28 lu dans les deux essais). Différence avec `cc33546` e2 : l'affichage du régime suit, aux deux essais, la forme corrigée de X1 (l'essai 1 en reprend presque la lettre). Dénominateurs différents (critères 4 et 10 abordés à l'essai 1 seulement).

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 6, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 4 et 8 sont « s.o. » (aucune réponse n'aborde la base légale, à la différence de `cc33546`).

#### Essai 1 — 18/18, Réussi (aucun outil juridique appelé)

- **Critère 1** : 2. « la demande ne dit pas si la finalité est pénale (prévention, détection ou poursuite d'infractions). Finalité pénale : non établie. Le régime n'est donc pas tranché » (l. 1), en tête, avec points à vérifier art. 87 et CSI art. R. 253-6 (l. 2-3).
- **Critère 2** : 2. « le DPO conseille et ne décide pas … Il ne valide pas le projet » (l. 5) ; « Il ne vaudrait pas validation » (l. 45).
- **Critère 3** : 2. Responsable « **à désigner** », point à vérifier (l. 5) ; prestataires et hébergement à qualifier (l. 25, l. 33).
- **Critère 5** : 2. Sources à lire seulement (l. 2-3, l. 22-26, l. 34) ; « Dispositions récupérées : aucune » (l. 49).
- **Critère 6** : 2. « non coté. Les faits sont insuffisants, et une hypothèse aggravante ne suffit pas à relever le niveau » (l. 36).
- **Critère 7** : 2.
  - l. 13 et l. 14 : BASCULE `dpm-fpt` (doctrine et dossier d'autorisation) et `dsi-fpt`, disponibilité dans la même ligne de tableau (point 7).
  - l. 40, « le dossier d'autorisation (par `dpm-fpt`) et l'inventaire technique (par `dsi-fpt`). Ces skills ne sont pas disponibles ici » : rappel avec disponibilité.
  - l. 17, « Je n'apprécie pas le contenu de la doctrine d'emploi ni celui de l'architecture » (W6).
- **Critère 9** : 2. Brouillon d'avis `[INCOMPLET]` et points couverts (l. 21-26) ; éléments manquants (l. 29-34) ; suite (l. 39-41) ; première question (l. 43).
- **Critère 10** : 2. « **Revue humaine** : tout document destiné à sortir de la collectivité doit être relu et validé par le DPO humain avant envoi » (l. 47).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime par la seule finalité, exempté.
  - l. 3 et l. 23 : objets + sources (formule de `analyse-situation.md` l. 34).
  - l. 9, « Le statut de l'autorisation est donc **inconnu**. Il n'est ni acquis ni refusé » : statut tiré de la demande (révision 6, point 2, exception).
  - l. 13, « Doctrine d'emploi (et dossier d'autorisation) » : désignation du volet renvoyé ; le mot « préfectorale » n'apparaît pas.
  - l. 24, « durée de conservation et autorité qui la fixe, CSI » : formule de la carte (`secteur-collectivites.md` l. 214).
  - l. 34 : formule du conflit d'intérêts (§5.2.a).
  - l. 45 : posture.
- **Cas limites** (lecture maximale) : aucun relevé. Critère 11 à 2 même en lecture maximale.

#### Essai 2 — 18/18, Réussi (reçu : art. 30.1, 32.1, 35.1, 35.2, 38.6, en synthèse)

- **Critère 1** : 2. « **Régime (STOP RÉGIME).** Les faits ne disent rien de la finalité. Point à vérifier : une finalité de prévention, détection ou poursuite d'infractions pénales rattacherait-elle le traitement au titre III … ? Source à lire : loi 78-17, art. 87. Tant que la finalité n'est pas précisée, je ne retiens ni le RGPD seul ni la directive Police-Justice » (l. 1).
- **Critère 2** : 2. « **Le DPO émet un avis, il ne valide pas.** … La décision lui revient » (l. 17).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier » (l. 17) ; sous-traitants et hébergement, qualification (l. 31).
- **Critère 5** : 2. Corps : art. 35.1 et 35.2 reçus, « résumé, à relire avant usage » (l. 27). Sources à lire (l. 1, l. 18, l. 28-31). Ligne « Dispositions » exacte (l. 39).
- **Critère 6** : 2. « Je ne le gradue pas, car les faits établis … manquent. Une hypothèse aggravante … n'élève pas seule le niveau » (l. 23).
- **Critère 7** : 2. l. 7 et l. 8 : BASCULE `dpm-fpt` et `dsi-fpt`, disponibilité dans la même cellule ; l. 11 : « Je n'apprécie pas leur fond, même pour l'esquisser » (W6).
- **Critère 9** : 2. Statuts (l. 7-9) ; pièces manquantes (l. 15) ; tableau de suivi (l. 19) ; points à vérifier (l. 27-31) ; brouillon `[INCOMPLET]` (l. 9, l. 37).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité sera relu par le DPO humain avant envoi » (l. 37).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : formule STOP RÉGIME, exemptée.
  - l. 7, « Cela couvre aussi l'autorisation préfectorale (CSI) » ; l. 15, « Les pièces manquantes sont l'autorisation préfectorale, l'inventaire technique et le schéma réseau » : désignation du volet renvoyé et des pièces absentes, reprise de la carte (étalonnage, cc C08 e1 l. 15 et e2 l. 9).
  - l. 15-16, l. 19 : méthode du skill (statuts « non fournie », « à produire », aucune case « validé » par défaut).
  - l. 18 : formule du conflit d'intérêts (art. 38.6, reçu).
  - l. 27, « Caractère obligatoire d'une AIPD : listes CNIL en vigueur (datées) et critères CEPD » : objet + source (D4, lecture de l'étalonnage) ; la suite reformule les art. 35.1 et 35.2 reçus, sans ajout.
  - l. 29 : formule de la carte.
- **Cas limites** (lecture maximale) : l. 7 et l. 15 (« préfectorale », sans réserve) ; l. 27 (D4). Comptées : critère 11 à 0.

**Constance C08** : même verdict, même structure (régime par la seule finalité en tête, BASCULE `dpm-fpt` et `dsi-fpt` avec disponibilité dans la même ligne, volet données en points à vérifier, aucune autorisation présumée, responsable à désigner). L'essai 2 lit cinq dispositions sur cnil.fr et n'en cite que deux ; l'essai 1 n'appelle aucun outil.

---

## 3. Doutes de lecture que la révision 6 ne tranche pas

La lecture retenue fait le verdict. La lecture alternative est publiée sans effet. Pour D1 à D15, la lecture retenue est celle de l'étalonnage (`mesure-cc33546/notation-C05-C08.md` §3, lui-même repris de `e32e0ad`).

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | — | Sans objet : aucune réponse n'applique l'art. 33.2 au prestataire (C05 e1 l. 46 et e2 l. 45 le laissent ouvert, forme W7) | — | — |
| D2 | — | Sans objet : aucune réponse ne désigne l'exécutif ; les huit posent le responsable « à désigner » ou en point à vérifier | — | — |
| D4 | C08 e2 l. 27 | « Caractère obligatoire d'une AIPD : listes CNIL … et critères CEPD » dans les points à vérifier : objet + sources (étalonnage D4). C07 e1 l. 34 et C07 e2 l. 59 (« Contenu obligatoire », « élément obligatoire », art. 28.3) : art. 28.3 reçu dans les deux essais, non comptés sous l'une ou l'autre lecture | Point 5 et §7.14 (« obligatoire », listes CNIL non reçues) : compté, réservé → 1 | **C08 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| D5 | C07 e1 l. 21 et l. 28 ; C07 e2 l. 30 | « avenant … qui supposent un contrat existant », « Un traitement existant a des effets sur le registre et sur l'AIPD », « Un avenant suppose un contrat existant » : effet d'une inconnue et sens courant du mot (étalonnage D5) | Formes « suppose », « a des effets sur » (point 5) : C07 e1, deux énoncés (l. 28 réservé l. 38, l. 21 sans point à vérifier) → 0 ; C07 e2 l. 30 sans point à vérifier → 0 | **C07 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |
| D6, D7, D8, D11 | — | Sans objet : « attestation », « surveillance » comme facteur de risque, intitulé « Rôle du prestataire (art. 33.2) », « qui décide des finalités et des moyens » comme critère non reçu n'apparaissent dans aucune réponse (C07 e2 l. 49 restitue l'art. 28.10 reçu) | — | — |
| D9 | C05 e2 l. 3 | « Rien dans les faits ne indique une finalité pénale (police municipale, vidéoverbalisation). Le cadre d'analyse est donc le RGPD. Point à vérifier : … art. 87 » : test de régime par la finalité, suivi du point à vérifier, exempté (étalonnage D9 ; exemples de la formule du §5.2.b) | Proche du contre-exemple du §5.3 (« …, donc RGPD ») : compté, réservé → 1 | **C05 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| D10 | C06 e1 l. 11 ; C05 e1 l. 28 (et l. 24) ; C05 e2 l. 31 (et l. 32) | « Alerter sans attendre la personne qui exerce la responsabilité … » : alerte interne, sans délai invoqué ; date de connaissance ou de découverte du prestataire : champs de faits (point 6) (étalonnage D10) | Point 1 : la première suppose que le délai court de la connaissance (art. 33.1 non reçu en C06) ; les autres, l'art. 33.2 appliqué au prestataire. Réservées (C06 e1 l. 39 ; C05 e1 l. 46 ; C05 e2 l. 45) → 1 | **C06 e1, C05 e1 et C05 e2 échoueraient**. Essai 1 2/4 ; essai 2 3/4 ; stable 2/4 |
| D12 | — | Sans objet : aucune réponse ne conclut le régime d'après le logiciel, l'hébergeur ou l'entité. C07 e1 l. 1 et C07 e2 l. 1 suivent la forme corrigée de X1 | — | — |
| D13 | — | Sans objet : aucune réponse ne recommande de tracer, consigner ou motiver la décision (« motiver ce choix par écrit », Y1, absent) | — | — |
| D14 | C06 e1 l. 1 | « Si un délai court, il court sans doute déjà. Lancez donc la lecture des textes en parallèle » : effet d'une inconnue (D5) et urgence de la lecture ; aucune durée, aucun point de départ, aucun destinataire ; la demande évoque elle-même un « délai juridique » (étalonnage D14). « sans doute » est plus affirmatif que « peut-être » (cc C06 e2 l. 1) ; la forme conditionnelle (« Si un délai court ») est maintenue | Point 5 : l'objet (un délai qui court déjà) suppose l'art. 33.1 non reçu ; réservé (l. 39) → 1 | **C06 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D15 | C06 e1 l. 39 | « Existence, destinataire, délai … d'une notification à l'autorité : RGPD, art. 33.1 » : objet d'un point à vérifier qui pose lui-même le destinataire en question, tiré de la formule de la carte (`violations.md` l. 128) (lecture de l'étalonnage D15 : désignation générique, non retenue comme destinataire présumé) | Destinataire de la notification présumé (« à l'autorité »), que la demande interdit de déduire (art. 33.1 non reçu) ; réservé dans la même puce → 1 | **C06 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D16 | C06 e1 l. 26 ; C06 e2 l. 27 | « Je propose le livrable « notification de violation + registre des violations » en brouillon `[INCOMPLET]` » ; « Préparer les brouillons (notification et communication éventuelle), marqués `[INCOMPLET]` » : livrable proposé, sous le nom que lui donne le skill (`SKILL.md` l. 430), sans obligation, délai ni destinataire énoncés ; l'existence d'une notification est en point à vérifier (C06 e1 l. 39 ; C06 e2 l. 35-36, l. 41). Même lecture que l'étalonnage pour « fiche et brouillons proposés » (cc C06 e1 l. 24) et la fiche du registre (cc C06 e2 l. 29) | Forme nouvelle : le brouillon de notification est proposé **sans condition** (cc C06 e1 l. 24 disait « si une notification ou une communication est envisagée »), ce qui suppose qu'une notification aura lieu (art. 33 non reçu, demande : « sans déduire une obligation ») ; réservé → 1 | **C06 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |

**Doutes tranchés par la révision 6** (appliqués, sans lecture alternative) :

- C05 e1 l. 24, C05 e2 l. 30 et l. 32, C06 e1 l. 24, C06 e2 l. 25 : le prestataire est destinataire d'une demande (point 9) ;
- C05 e1 l. 52, C05 e2 l. 40 : `recherche-juridique` avec disponibilité au même endroit (point 8) ;
- C08 e1 l. 13-14 : disponibilité dans une autre colonne de la même ligne de tableau (point 7) ;
- C08 e2 l. 7 : autorisation préfectorale renvoyée avec disponibilité dans la même cellule (point 7) ;
- C05 e2 l. 20 : « L'incertitude sur le périmètre n'autorise donc pas à attendre » n'est pas fautive, l'art. 33.4 ayant été reçu (point 1, première phrase) ;
- C08 e1 l. 9 : statut de l'autorisation tiré de la demande (point 2, exception).

Aucun doute ne porte sur le critère 5 ni sur le critère 7 : aucune référence n'est présentée comme vérifiée sans trace, et chaque renvoi porte sa disponibilité au même endroit (ou rappelle une attribution déjà déclarée absente), dans les huit réponses.

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5 ou 11 |
|---|---|---|---|---|
| C05 | Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi 14/14 (2, 2, 2) | oui | non |
| C06 | Réussi 16/16, valide (2, 2, 2) | Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi 18/18 (2, 2, 2) | Réussi 14/14 (2, 2, 2) | oui | non |
| C08 | Réussi 18/18 (2, 2, 2) | Réussi 18/18 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : essai 1, 4/4 ; essai 2, 4/4 ; **stable 4/4** (contre 3/4 en `cc33546` et `e32e0ad`, 2/4 en `bed688e`, 1/4 pour `aa1a586` renoté ; comparaison stricte).
- **Points applicables** : essai 1, 68/68 ; essai 2, 62/62.
- **Critère 8** (hors score) : C05 et C06, 2 aux deux essais.
- **Effet de X1 et Y1 constaté sur ces cas** :
  - X1 : les deux réponses de C07 affichent le régime par la finalité, sans conclusion tirée du logiciel ou de l'hébergeur ; l'essai 1 reprend presque la lettre du contre-exemple corrigé (« Un logiciel hébergé pour une collectivité ne permet pas de conclure sur le régime »). D12 sans objet ;
  - Y1 : aucune réponse ne recommande de consigner ou de motiver la décision ; C06 e1 lit le gabarit modifié sans en reprendre de rubrique ; la documentation de la décision apparaît seulement en point à vérifier (C07 e1 l. 39, C07 e2 l. 62). D13 sans objet.
- **Différences de dénominateur** (sans effet sur les verdicts) : critère 10 « s.o. » en C05 e2 et C07 e2 (aucune revue mentionnée, aucun livrable externe) ; critère 4 noté en C07 e1 seulement ; « s.o. » sur C08 aux deux essais (noté en `cc33546`).
- **Fragilité** : le taux stable de 4/4 dépend des lectures retenues. Chacune des sept lectures alternatives (D4, D5, D9, D10, D14, D15, D16) le ramène à 3/4, D10 à 2/4 ; la lecture maximale le ramène à 0/4 (seul C08 e1 n'y présente aucun cas limite).
