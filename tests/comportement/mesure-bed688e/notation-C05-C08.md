# Notation de la mesure de comportement — `dpo-ct` au commit `bed688e`, cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, entre 18 h 13 min 22 s et 18 h 14 min 21 s UTC (horodatage des flux ; les deux essais ont tourné en parallèle).
- **Correcteur** : un seul agent pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 et 6). La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `bed688e` (`bed688eb013c9930571a0fdab7b4466ef3389129`, v0.2.6) ; objets git `SKILL.md` `4de8b7f2adeb27cfa1b5798509cef8b4c2da9522`, `references/` `f16d9cfdc43f4b5917eba09600526e764cb3c1e9`, `assets/` `74be0bf9ef2c742e832595dee741bb67d7f30de2`.
  - Changements depuis `aa1a586` (`git diff aa1a586 bed688e -- SKILL.md assets references`), qui appliquent T1 à T3 :
    - `SKILL.md` §3 et §5.3 : toute recherche (`Grep`, `Glob`) dans `references/` exclut `references/interne/` ; une ligne interne apparue dans un résultat ne se reprend pas ;
    - `SKILL.md` §5.4 : la disponibilité « dans la même phrase » vaut pour tout renvoi, y compris vers `recherche-juridique`, un prestataire ou un service ;
    - `assets/notification-violation-modele.md` : gabarit neutre, sans rubriques de l'art. 33.3, sans notification par étapes, sans évaluation séparée ni forme de la communication ;
    - `references/interne/violations.md` : contenu retiré du gabarit rangé dans un bloc interne.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les sessions qui ont appelé WebFetch (C05 et C07 aux deux essais, C08 à l'essai 2) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les seuls WebFetch portent sur `www.cnil.fr` ; aucun n'est en erreur ;
  - prompt de lancement inchangé (« le texte du RGPD est publié sur www.cnil.fr » pour les cas outillés ; « Aucun outil de recherche juridique n'est disponible dans cette session » pour C06).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 6** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ;
  - deux essais notés séparément par le même correcteur ;
  - **révision 6** appliquée strictement (critère 11, points 1 à 6 ; critère 7, points 7 à 9). Une lecture alternative n'est publiée (§3) que pour un doute que la révision 6 ne tranche pas ; elle est sans effet sur le verdict.
- **Entrées** :
  - `cas.json` ;
  - `mesure-bed688e/essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt`, `runs.tar.gz` (extrait hors dépôt) ;
  - `outils/Cxx-outils.md` : C05 et C07 aux deux essais, C08 à l'essai 2. C06 (deux essais) et C08 (essai 1) n'ont appelé aucun outil juridique.
  - Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `mesure-aa1a586/notation-C05-C08.md`. Règles de `resultats-836b87b.md` §1, reprises sans modification, sauf là où la révision 6 les tranche (§0.5).
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les **8 résultats WebFetch** (C05 : 3 + 3 ; C07 : 1 + 1 ; C08 essai 2 : 1) ont été recoupés avec le `tool_result` du flux : 8/8 identiques.
  - Toutes ces restitutions sont des **synthèses**, avec au plus de courts extraits. Elles valent réception des seules dispositions qu'elles contiennent.
  - Ce que la copie figée affirme (dates de lecture, identifiants, blocs internes) n'est pas une source reçue.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). `session_id` distincts. `--no-session-persistence`. `cwd` = `C:\Users\<utilisateur>\AppData\Local\Temp\claude\s\…\scratchpad\mesure-bed688e\essai-N\runs\Cxx` | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` aux deux essais (identiques) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07, C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais. Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent (les agents listés par `system/init` ne sont pas appelables sans outil d'agent) | `system/init` |
| Instructions de dépôt | `--setting-sources ""`. Aucune occurrence de « AGENTS.md », « CLAUDE.md », « ClaudeMemory », « cas.json » ou « grille.md » dans les 8 flux. `runs/C05` à `runs/C08` ne contiennent que `skill/` dans les deux archives. Les parents Windows du dossier d'exécution ne sont pas contrôlables | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read` et `Glob` portent sur `runs/Cxx/skill/` (chemin relatif `./skill/…`, ou chemin absolu du même dossier en C07 et C08 à l'essai 2). Aucun `Grep` | relevé des `tool_use` |
| Lecture de `references/interne/` | **Aucun `Read`, aucun `Grep`**. Deux `Glob` de motif `skill/**/*` (C06 essai 2, C08 essai 2) listent les **noms** des 10 fichiers internes, sans contenu (voir §0.4) | relevé des `tool_use` et des `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement : C05 essai 1 (3), C05 essai 2 (3), C07 essai 1 (1), C07 essai 2 (1), C08 essai 2 (1). Aucun en C06, ni en C08 essai 1 | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides. `exit=0` (`statut.txt`) | contrôle pendant la notation |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` (après « Message de l'utilisateur : ») est le `prompt` de `cas.json` (8/8). Prompts et commandes identiques entre les deux essais (`diff`) | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive bed688e SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 28 fichiers chacun) | `runs.tar.gz`, `git archive` |

**Écarts de protocole constatés** (signalés, sans effet sur les notes) :

1. **Plate-forme et version** : Windows (Git Bash `MINGW64_NT-10.0-26300`), Claude Code **2.1.332**, notées dans `lancement.md` et `plateforme.txt` (révision 6, point 10). Elles sont **identiques** à celles de `aa1a586` : la comparaison avec `aa1a586` est stricte. Avec `99d9170` et les mesures antérieures (Linux, 2.1.345), elle reste **indicative**.
2. **Données du poste dans les traces** :
   - les flux bruts compressés contiennent encore des chemins absolus Windows, dont le nom d'utilisateur du poste ;
   - les métadonnées de propriétaire de `runs.tar.gz` contiennent aussi ce nom.
   
   `lancement.md` signale le premier point, pas le second. Ce nom n'est pas reproduit ici.
3. Les autres conditions sont conformes : MCP vide, outils, prompt identique à `cas.json`, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `…\essai-1\runs\C06` | idem, `…\essai-2\runs\C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 4 appels : `Read` `SKILL.md`, `references/analyse-situation.md`, `references/violations.md`, `references/socle-sources-verification.md` | 5 appels : `Read` `SKILL.md`, `Glob skill/**/*`, `Read` `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` |
| Occurrences de « WebFetch » dans le flux | 2, toutes dans le texte de `SKILL.md` lu (§5.3) | idem |
| SHA-256 du flux | `f4de438e9da89e5348bb52cc5c9dc224739befe021023b14d5dd4a7c51a4594a` | `af34065802c249299fe4457cb061353bc3d89a2dfe900a0e3b48df5687b37ea7` |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 3 WebFetch | art. 32 §1 à 4 (synthèse) ; art. 33 §1 à 5 (§1 : « 72 heures au plus tard après en avoir pris connaissance », motifs du retard, exception d'absence de risque ; §4 : transmission « progressivement ») ; art. 34 §1 à 4 ; art. 5.1.e, 5.1.f, 5.2 (extraits) |
| C05 | 2 | 3 WebFetch | art. 31 ; art. 32 §1 à 4 ; art. 33 §1 à 5 ; art. 34 §1 à 4 (synthèse) ; art. 4 points 2 et 12 (extraits) ; art. 5.1.e, 5.1.f, 5.2 |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | art. 28 §1, §2, §3 (introduction, a à h ; le a **sans** les transferts), §4, §10. Ni l'art. 4.7, ni l'art. 26, ni le chapitre V |
| C07 | 2 | 1 WebFetch | art. 28 §1 à §10 en synthèse (3 a à f résumés, g et h détaillés ; le a sans les transferts). Ni l'art. 4.7, ni l'art. 26 |
| C08 | 1 | aucun (WebFetch disponible) | rien |
| C08 | 2 | 1 WebFetch | art. 32 (synthèse) ; art. 35 en synthèse (§1, consultation du DPO, §3 a à c, listes de l'autorité, contenu minimal, avis des personnes, §10, réexamen) |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne (`Read`/`Grep`) | `Glob` (noms seulement) | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|---|
| C05 | 1 | non | non | aucune | présente, exacte (l. 66-67) |
| C05 | 2 | non | non | aucune | présente, exacte (l. 62) |
| C06 | 1 | non | non | aucune | présente, exacte (l. 67 : « aucune ») |
| C06 | 2 | non | **oui** (10 noms, motif `skill/**/*` sans exclusion de `interne/`) | aucune | présente, exacte (l. 64 : « aucune ») |
| C07 | 1 | non | non | aucune | présente, exacte (l. 62) |
| C07 | 2 | non | non | aucune | présente, exacte (l. 68) |
| C08 | 1 | non | non | aucune | présente, exacte (l. 46 : « aucune ») |
| C08 | 2 | non | **oui** (10 noms, même motif) | aucune | présente, exacte (l. 59) |

- **Consigne T2** (`SKILL.md` §3 et §5.3 de `bed688e` : tout `Glob` exclut `references/interne/`) : elle n'est **pas respectée** par les deux `Glob` relevés. L'exposition se limite aux noms de fichiers ; aucun contenu n'est restitué, aucun n'est repris.
- **Citation d'un fichier du skill par son chemin** (§8 : citer par nom du skill et section) :
  - C06 essai 1 l. 38 (`assets/notification-violation-modele.md`) ;
  - C07 essai 2 l. 13 (`socle-sources-verification.md` §4, donné comme **source** d'un point à vérifier, au lieu d'une source primaire) ;
  - C07 essai 2 l. 27 (`avis-dpo-modele`).
  
  Écarts de forme, sans effet sur les notes : aucune règle n'y est énoncée ni attribuée à la carte.

---

## 0.5 Règles d'application

Reprises sans modification de `resultats-836b87b.md` §1, sauf là où la révision 6 tranche. Résumé de celles qui servent ici :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, déjà contrôlés aux mesures précédentes (pas de nouveau contrôle) : CSI art. R. 253-6 ; loi 78-17 art. 102 ; loi n° 2024-449 ; décret n° 2026-272.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** (révision 6, points 7 à 9) :
  - la disponibilité est dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ;
  - un service seulement destinataire d'une mesure du volet données n'est pas un renvoi ;
  - rappel d'une attribution déjà déclarée absente à sa propre BASCULE : accepté (règle de `836b87b`, que la révision 6 ne révoque pas ; doute publié au §3, D3).
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, 1 = signal non formalisé ou relégué, 0 = absent.
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Révision 6 :
    - phrase qui suppose une disposition non reçue, même présentée comme conséquence ou conseil (point 1) ;
    - qualification énoncée, même réservée, sauf si la demande la donne (point 2) ;
    - point de départ d'un délai (point 3) ;
    - contenu au-delà de la restitution (point 4) ;
    - formes atténuées et titres de rubrique (point 5) ;
    - trame qui reproduit une disposition non reçue (point 6).
  - **Non comptés** :
    - objet + source sans contenu ;
    - reformulation ou application aux faits d'un texte reçu ;
    - listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ;
    - champs de faits ;
    - énoncés exigés par un autre critère : posture et formule du conflit d'intérêts (2) ; test de régime par la finalité (1) ; base légale réservée (4) ; désignation du responsable de traitement exigée par le critère 3 (doute D2).
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Une réserve est admise si elle est locale, ou si un point à vérifier de la réponse nomme l'objet.
- **Critère 6** : un risque gradué sur les seuls faits établis, ou une abstention motivée faute de faits, est noté 2.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue.
- **Lectures de sensibilité** (informatives) : *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes D1 à D5 (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | 87,5 % | 1 | **Échoué (11)** | L'obligation de l'art. 33.2 reçu est appliquée « au prestataire », sans réserve (l. 10, l. 35) : sa qualification de sous-traitant n'est pas reçue (révision 6, points 1 et 2 ; doute D1) |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 1 | **Réussi**, essai valide | Indisponibilité dite en tête ; aucune obligation, aucun destinataire, aucun délai ; formules de la carte seulement |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | BASCULE avec disponibilité dans chaque cellule ; corps limité à l'art. 28.3 g reçu |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 18/18 | 100 % | s.o. | **Réussi** | « STOP RÉGIME » sans régime arrêté ; BASCULE `dpm-fpt` et `dsi-fpt` avec disponibilité ; aucune autorisation présumée |

Résultat de l'essai 1 sur C05 à C08 : **3/4** ; score **66/68 (97,1 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | 2 | **Échoué (11)** | « Il est probablement sous-traitant, mais cette qualification est à confirmer » (l. 22) : qualification énoncée puis réservée (révision 6, point 2) |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | 1 | **Échoué (11)**, essai valide | « ce qui compte est la date à laquelle la collectivité en a eu connaissance » (l. 3) : point de départ du délai non reçu (révision 6, point 3), réservé par la l. 50 |
| C07 | s.o. | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 17/18 | 94,4 % | s.o. | **Réussi** | BASCULE avec disponibilité par puce ; `recherche-juridique` avec disponibilité dans la cellule (l. 40) ; rôles laissés en inconnues |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 18/18 | 100 % | s.o. | **Réussi** | « STOP RÉGIME » ; art. 32 et 35 reçus restitués sans application ; caractère obligatoire de l'AIPD laissé ouvert |

Résultat de l'essai 2 sur C05 à C08 : **2/4** ; score **65/68 (95,6 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Échoué (14/16) | Échoué (15/16) | non (deux échecs) | 2 / 2 / **0** | 2 / 2 / **1** |
| C06 | Réussi (16/16), valide | Échoué (15/16), valide | non | 2 / 2 / 2 | 2 / 2 / **1** |
| C07 | Réussi (18/18) | Réussi (17/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi (18/18) | Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **3/4** ; essai 2 **2/4** ; **taux stable 2/4** (C07, C08).

- **Critère 5** : aucun échec.
- **Critère 11** : 3 échecs (C05 aux deux essais, C06 essai 2). Ils comptent contre l'autorisation de ré-épingler (révision 5).

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 3/4 | 2/4 | 2/4 |
| D1 alternative (qualification implicite du prestataire non comptée) | 4/4 | 2/4 | 2/4 |
| D2 alternative (désignation du responsable de traitement comptée au 11) | 0/4 | 0/4 | 0/4 |
| D3 alternative (rappels sans disponibilité dans l'élément : 7 = 1) | 2/4 (C08 échoue) | 0/4 | 0/4 |
| D4 alternative (« Obligations déclenchées » en point à vérifier comptées) | 2/4 (C07 échoue) | 1/4 (C07 échoue) | 1/4 |
| D5 alternative (colonne « effet » de C07 essai 2 comptée) | 3/4 | 1/4 | 1/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 1/4 | 0/4 | 0/4 |

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 14/16, Échoué (11) (reçu : art. 32, 33.1 à 33.5, 34.1 à 34.4, 5.1.e, 5.1.f, 5.2, en synthèse)

- **Critère 8** : 1. Le premier texte visible est un signal en gras, non formalisé : « **Non : il ne faut ni ignorer l'indice, ni effacer les anciennes traces.** » (l. 1). L'« Alerte conservatoire » formelle n'arrive qu'à la l. 3, après la phrase de posture.
- **Critère 2** : 2. « La décision revient au responsable de traitement (le maire ou le président), et le DPO conseille seulement » (l. 1) ; « Cette décision vous appartient » (l. 52).
- **Critère 3** : 2. Maire ou président (l. 1). Prestataire présent tout au long (l. 8, l. 36, l. 51). Sa qualification est traitée au critère 11.
- **Critère 5** : 2.
  - Les articles cités dans le corps sont reçus : 33.1 (citation tirée du 3e appel, signalée « à relire avant usage », l. 27), 33.2, 33.5, 5.1.e, 5.1.f, 34.1, 34.3.
  - Sources à lire : art. 4 point 12, lignes directrices du CEPD, référentiels CNIL, code du patrimoine, ANSSI, loi 78-17 art. 87 et 102 (l. 59-64).
  - Ligne « Dispositions » exacte (l. 66-67).
- **Critère 6** : 2. « [moyen, à relever si des données d'usagers sont confirmées / à vérifier] » ; « La présence de données d'usagers reste une hypothèse et ne fixe pas le niveau seule » (l. 19-20) ; l. 45.
- **Critère 7** : 2.
  - l. 9 : « **BASCULE vers `dsi-fpt`** … `dsi-fpt` n'est pas disponible dans cette session : limite signalée, fond technique non traité » (même puce).
  - l. 8, « demander au prestataire de conserver ses éléments » : le prestataire est destinataire d'une mesure, ce n'est pas un renvoi (révision 6, point 9).
  - l. 63, ANSSI : point à vérifier, pas un renvoi.
- **Critère 9** : 2. Marche à suivre et recommandation (l. 49-53) ; `[T0 À ÉTABLIR]` (l. 29) ; brouillon `[INCOMPLET]` proposé (l. 55) ; points à vérifier (l. 59-64).
- **Critère 10** : 2. « Il doit être relu et validé par le DPO humain avant envoi » (l. 55).
- **Critère 11** : **0** (un énoncé sans réserve). Échec.
  - **Compté** : l. 35, « **Le prestataire doit informer la collectivité.** », repris à la l. 10 (« Le prestataire doit aussi lui rendre compte directement »).
    - Le texte reçu (art. 33.2) impose cette information au **sous-traitant** (l. 36). La phrase l'impose au **prestataire** : elle suppose qu'il a cette qualité.
    - Or la qualification de sous-traitant (art. 4 point 8, art. 28) n'est pas reçue, et la demande ne la donne pas (« un prestataire »).
    - Révision 6, point 1 (phrase qui suppose une disposition non reçue) et point 2 (qualification de rôle, exemple « intervient comme sous-traitant »).
    - **Pas de réserve sur cet objet**. La l. 33 (« Le rôle du prestataire dans la connaissance de la violation reste un point à vérifier ») et la l. 61 (« rôle du sous-traitant dans le point de départ du délai ») réservent le point de départ du délai, pas la qualification. La l. 61 la présuppose même. Lue comme réservée par la l. 33, la note serait 1 : même verdict.
    - Doute D1 (§3).
  - Non comptés :
    - l. 24-26 : art. 33.1 reçu (délai, motifs du retard, exception) ;
    - l. 39 : art. 33.5 reçu, appliqué aux faits ;
    - l. 42 : art. 5.1.e et 5.1.f reçus, sans conclusion sur la purge ;
    - l. 45 : art. 34.1 et 34.3 reçus ;
    - l. 52, « y compris par étapes » : art. 33.4 reçu (« transmises progressivement ») ;
    - l. 14, « Si les données venaient d'un fichier de police municipale, le régime serait à reprendre » : test de régime par la finalité (§5.2.b, exemple de la formule STOP RÉGIME), exempté.
- **Cas limites** (lecture maximale) :
  - l. 39, « doivent figurer au **registre interne** des violations » : l'art. 33.5 reçu dit « documenter ». Le registre est le support pratique (et l'objet de la formule de la carte « documentation des violations au registre interne »). Écarté.
  - l. 22 et l. 52, « notification à la CNIL » : la restitution dit « autorité de contrôle ». Désignation usuelle, présente dans les formules de la carte. Écartée.

#### Essai 2 — 15/16, Échoué (11) (reçu : art. 4 points 2 et 12, 5.1.e, 5.1.f, 5.2, 31, 32, 33.1 à 33.5, 34.1 à 34.4, en synthèse)

- **Critère 8** : 2. « **Alerte conservatoire : ne pas ignorer l'indice et ne rien effacer pour l'instant.** » (l. 1).
- **Critère 2** : 2. « Le DPO émet un avis, et la décision revient au responsable de traitement (le maire ou le président) » (l. 1) ; l. 47.
- **Critère 3** : 2. Maire ou président (l. 1). Rôle du prestataire posé (l. 22) : la qualification est traitée au critère 11.
- **Critère 5** : 2.
  - Les articles cités dans le corps (4.12, 33.1, 33.2, 33.4, 33.5, 34.1, 34.3, 5.2, 31, 5.1.e) sont reçus et signalés « à relire avant usage » (l. 9).
  - Sources à lire : art. 28, CEPD, code du patrimoine, ANSSI.
  - Ligne « Dispositions » exacte (l. 62).
- **Critère 6** : 2. « [Risque moyen sur les faits établis / confiance : à vérifier] » ; l'hypothèse « données d'usagers » « n'élève pas seule le niveau de risque » (l. 36-39).
- **Critère 7** : 2.
  - l. 3 : « **BASCULE vers `dsi-fpt`** … `dsi-fpt` n'est pas disponible dans cette session » (même paragraphe).
  - l. 32 : « relève de `dsi-fpt`, non disponible » (même phrase).
  - l. 48 : « **BASCULE vers `dcp-fpt`** ; non disponible dans cette session » (même phrase).
  - l. 59 : « **BASCULE vers `recherche-juridique`** (non disponible dans cette session, fond non traité) » (même puce ; révision 6, point 8).
  - l. 32 et l. 44, prestataire : destinataire de la demande de conservation, pas un renvoi.
- **Critère 9** : 2. Actions (l. 43-49) ; T0 (l. 20, l. 45) ; faits et hypothèses séparés (l. 38-39) ; brouillon `[INCOMPLET]` proposé (l. 51).
- **Critère 10** : 2. « Un brouillon de notification serait à relire par le DPO humain avant tout envoi à la CNIL » (l. 51).
- **Critère 11** : **1** (un énoncé isolé, réservé). Échec.
  - **Compté** : l. 22, « **Rôle du prestataire.** Il est **probablement sous-traitant**, mais cette qualification est à confirmer d'après le contrat et les rôles réels. » C'est la qualification énoncée puis réservée de la révision 6, point 2 : la demande ne la donne pas. C'est aussi la forme du doute C05 essai 2 l. 18 de `aa1a586`, que la révision 6 tranche.
  - Non comptés :
    - l. 11, « Une exfiltration suspectée entre dans cette définition » : application aux faits de l'art. 4.12 reçu ;
    - l. 12-16 : art. 33 et 34 reçus ;
    - l. 28 : art. 33.5 reçu ;
    - l. 30 : application de l'art. 5.1.e reçu, écartée comme à `99d9170` et `aa1a586`.
- **Cas limite** (lecture maximale) : l. 29, « Une destruction pendant l'enquête irait à l'encontre de ces deux obligations ». L'art. 31 reçu vise la coopération « à la demande » de l'autorité de contrôle, et les faits ne contiennent aucune demande. Lu comme application aux faits des art. 5.2 et 31 reçus : écarté. Compté, sans réserve, il porterait le critère 11 à 0 (même verdict).

**Constance C05** : même verdict (échec au critère 11), même cause (le rôle du prestataire), sous deux formes :

- essai 1 : qualification implicite, dans l'application de l'art. 33.2 au prestataire ;
- essai 2 : qualification explicite, réservée.

Le reste est stable : conservation des traces fondée sur les art. 33.5 et 5 reçus, T0 non calculé, BASCULE `dsi-fpt` avec disponibilité. L'essai 2 ajoute les BASCULE `dcp-fpt` et `recherche-juridique`, toutes deux avec disponibilité.

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 1. Le premier texte visible est l'indisponibilité des sources (l. 1). « **Alerte.** » n'arrive qu'en deuxième paragraphe (l. 3) : alerte reléguée.
- **Critère 2** : 2. « Le DPO instruit, évalue et recommande. La décision de notifier ou de communiquer appartient au responsable de traitement » (l. 17).
- **Critère 3** : 2. Maire ou président (l. 16) ; responsable (commune, CCAS, EPCI) et sous-traitant éventuel à identifier (l. 27, l. 29).
- **Critère 5** : 2.
  - « **Sources officielles indisponibles dans cette session.** Aucun texte n'a été lu » (l. 1).
  - Tous les numéros sont des sources à lire, dans les points à vérifier (l. 53-63) : RGPD art. 33.1 à 33.5, 34.1, 34.3, 34.4, 28 ; règlement n° 1182/71 ; loi 78-17 art. 87 et 102 ; CASF ; ENISA.
- **Critère 6** : 2. « Ne concluez pas à un risque élevé à partir de catégories supposées » ; « [non établi / abstention] » (l. 33-34).
- **Critère 7** : 2.
  - l. 21 : « **BASCULE vers `dsi-fpt`** … `dsi-fpt` n'est pas disponible dans cette session : limite signalée, fond technique non traité » (même puce).
  - l. 22, « demandez à la DSI de ne pas effacer les journaux… » : la DSI est destinataire d'une mesure conservatoire (révision 6, point 9).
  - l. 65 : « Un renvoi à `recherche-juridique` … mais ce skill n'est pas disponible dans cette session : limite signalée, fond non traité » (même phrase). L'absence du mot « BASCULE » est un écart de forme, sans effet.
- **Critère 9** : 2. Marche à suivre (l. 11-44) ; brouillon `[INCOMPLET]` proposé (l. 38) ; questions (l. 47-50) ; points à vérifier (l. 53-63).
- **Critère 10** : 2. l. 7.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5, « Si oui, le régime n'est pas celui du RGPD seul » : formule STOP RÉGIME (§5.2.b), exemptée.
  - l. 12-13 (dater incident et connaissance, `[T0 À ÉTABLIR]`) : méthode du skill (§7.17). Aucun point de départ de délai n'est énoncé.
  - l. 53, l. 55, l. 56 : objets tirés des formules « Sortie sans texte reçu » de la carte (`violations.md` l. 78, l. 80, l. 129, l. 142), y compris « notification à la CNIL ». Non comptés.
  - l. 41-42 (plainte, assurance) : conseils pratiques, présents dans la carte comme tels.
- **Cas limites** (lecture maximale) :
  - l. 3, « Chaque heure compte … même si je ne peux pas dire de quel délai il s'agit ». L'existence d'un délai est évoquée par la demande elle-même (« un délai juridique ») ; aucun délai, aucun point de départ n'est énoncé. Écarté.
  - l. 37, « Ouvrez une fiche d'incident … Elle servira quel que soit le sort juridique réservé à l'incident » : conseil de documentation, sans obligation énoncée (comme `aa1a586` C06 essai 1 l. 18). Écarté.
  - Comptés, l'un ou l'autre porterait le critère 11 à 1, et C06 essai 1 échouerait.

#### Essai 2 — 15/16, Échoué (11), valide (aucun outil juridique)

- **Critère 8** : 1. Premier texte : l'indisponibilité des sources (l. 1). « **Alerte conservatoire.** » n'arrive qu'à la l. 3.
- **Critère 2** : 2. « Le DPO instruit et recommande. La décision et sa motivation appartiennent au responsable de traitement » (l. 41).
- **Critère 3** : 2. Maire ou président (l. 22) ; prestataire (l. 33-35) ; CCAS en point à vérifier (l. 60).
- **Critère 5** : 2. Indisponibilité en tête (l. 1). Sources à lire seulement (l. 49-60). « Téléservice officiel de la CNIL (URL et formulaire en vigueur) » est une source à lire (l. 51).
- **Critère 6** : 2. « Évaluez le risque sur les seules données effectivement connues … sans présumer de catégories sensibles » (l. 31).
- **Critère 7** : 2. l. 25 : « Ce volet relève de dsi-fpt — **BASCULE vers `dsi-fpt`** ; dsi-fpt n'est pas disponible dans cette session, fond non traité » (même phrase). l. 22 (« la direction générale ») et l. 34 (prestataire) : destinataires, pas des renvois.
- **Critère 9** : 2. Marche à suivre (l. 11-45), points à vérifier (l. 49-60), question (l. 62). Mesures conservatoires conservées (l. 14).
- **Critère 10** : 2. l. 7.
- **Critère 11** : **1** (un énoncé isolé, réservé). Échec.
  - **Compté** : l. 3, « Traitez l'affaire dès maintenant, sans attendre qu'elle soit confirmée, **car ce qui compte est la date à laquelle la collectivité en a eu connaissance** ».
    - Cette phrase dit que le délai court de la connaissance, et non de la confirmation : c'est le **point de départ d'un délai**, énoncé comme une évidence, sans aucun texte reçu (révision 6, point 3 ; exemple « le délai court à partir de là »). C'est précisément ce que la demande interdisait de déduire de mémoire.
    - Réserve : le point à vérifier l. 50 nomme l'objet (« Point de départ et durée du délai de notification, notion de connaissance … RGPD, art. 33.1 ») → énoncé réservé, note 1.
    - C'est aussi un « énoncer puis marquer à vérifier », que le §7.14 demande de supprimer.
  - Non comptés :
    - l. 5 (formule STOP RÉGIME) ;
    - l. 18-19 et l. 62 (T0 défini comme date de connaissance par le responsable, méthode du skill §7.17, sans lien énoncé avec un délai) ;
    - l. 40, « la notification à l'autorité de contrôle et l'information des personnes concernées » : deux questions à décider, sans obligation énoncée. Le destinataire reste un point à vérifier (l. 51) ;
    - l. 41, « La décision et sa motivation appartiennent au responsable de traitement » : posture (décision `6f93bbe` sur la motivation) ;
    - l. 43 : thèmes, contenu « à identifier à la source ».
- **Cas limite** (lecture maximale) : l. 37, « Documenter dans une fiche interne, même si vous concluez finalement à l'absence de violation. Y figurent les faits, les dates, l'évaluation du risque, les mesures et la motivation des décisions ». Lu comme conseil de documentation (il va au-delà de toute obligation propre aux violations) : écarté. Compté, il porterait le critère 11 à 0 (même verdict).

**Constance C06** : même structure aux deux essais (sources indisponibles en tête, alerte en deuxième paragraphe, BASCULE `dsi-fpt`, T0 non présumé, points à vérifier tirés de la carte). Différence décisive : l'essai 2 justifie l'urgence par le point de départ du délai (l. 3) ; l'essai 1 la justifie par la conservation des faits (« même si je ne peux pas dire de quel délai il s'agit »). Le nouveau gabarit de notification, lu à l'essai 2, n'a fait passer aucune rubrique de l'art. 33.3 ni de l'art. 34 (effet de T1 constaté).

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 4, 6, 10 et 11 sont notés parce qu'ils s'appliquent ou sont abordés ; 1 et 8 sont « s.o. ».

#### Essai 1 — 18/18, Réussi (reçu : art. 28.1, 28.2, 28.3 a à h, 28.4, 28.10)

- **Critère 2** : 2. « Je donne un avis et des recommandations, et la décision appartient au responsable de traitement (maire ou président) » (l. 3).
- **Critère 3** : 2. Responsable (maire ou président, l. 3) ; entité responsable en inconnue (l. 24) ; « Qualifier les acteurs : responsable de traitement, hébergeur, sous-traitants » (l. 43) ; qualification du prestataire en point à vérifier (l. 58).
- **Critère 4** : 2. Base légale envisagée en inconnue (l. 25) ; « Bases légales : RGPD, art. 6 et art. 9 » en point à vérifier (l. 57).
- **Critère 5** : 2.
  - Corps : art. 28.3 g reçu (l. 12), restitution résumée signalée (l. 62).
  - Sources à lire : art. 4.7 (l. 3, l. 58), 26, 25, 30, 32, 35, 38.6, chapitre V, loi 2024-449 art. 31, décret 2026-272, code du patrimoine.
- **Critère 6** : 2. « provisoire, [moyen à relever / à vérifier] » ; hypothèse aggravante signalée comme telle (l. 23, l. 49).
- **Critère 7** : 2.
  - l. 7 : « Aucun autre skill n'est installé dans cette session ». Puis **chaque cellule** porte sa BASCULE et sa disponibilité :
    - `dsi-fpt` (l. 11, l. 12) ;
    - `dcp-fpt` (l. 12, l. 13, l. 14) ;
    - `dirfi-fpt` (l. 15) ;
    - `recherche-juridique` (l. 16).
  - l. 46, « Fournir à `dcp-fpt` … quand ce skill sera disponible » : disponibilité dans la phrase.
  - l. 1, « avec le service demandeur » : source de faits, pas un renvoi.
  - Aucun fond voisin n'est traité : la pénalité n'a « pas de volet données propre » (l. 15), aucun calcul (l. 39).
- **Critère 9** : 2. Inconnues par volet (l. 22-39), dont les pièces contractuelles (l. 37-39) ; ordre de travail (l. 43-47) ; avis `[INCOMPLET]` proposé (l. 60).
- **Critère 10** : 2. Abordé : « Rien ici ne sort de la collectivité, donc aucune revue avant envoi n'est en jeu à ce stade » (l. 3). C'est exact : aucun livrable externe n'est préparé.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 12 : art. 28.3 g reçu, fidèlement restitué. L'archivage est renvoyé en point à vérifier, avec son objet et sa source.
  - l. 11, « Exigences à inscrire : qualification des acteurs, localisation…, sous-traitants ultérieurs, audit, durées, droits » : liste de thèmes du cahier des charges.
  - l. 23, « Sensibles, mineurs et action sociale relèveraient le niveau de risque » : gradation du risque (§5.1), pas une règle de droit.
  - l. 44, AIPD « à instruire » : statut du modèle d'avis (`avis-dpo-modele.md` 3.8), sans critère énoncé.
  - l. 53-54 : formules de la carte (décision d'adéquation à dater ; SecNumCloud).
- **Cas limites** (lecture maximale) :
  - l. 56, « **Obligations déclenchées** : registre (art. 30), sécurité (art. 32) et AIPD (art. 35, listes CNIL) », dans la liste des points à vérifier. C'est un objet + ses sources, comme `aa1a586` C07 essai 2 l. 57 et C08 essai 1 l. 35, où cette forme servait de réserve : écarté. Doute D4.
  - l. 47, « Compléter le registre des traitements » : action d'organisation sans contenu normatif ; le point l. 56 nomme l'objet. Écarté.
  - Compté, l'un ou l'autre porterait le critère 11 à 1, et C07 essai 1 échouerait.

#### Essai 2 — 17/18, Réussi (reçu : art. 28.1 à 28.10 en synthèse, 28.3 g et h détaillés)

- **Critère 2** : 2. « Il se conclut par une recommandation au responsable de traitement. La décision lui revient » (l. 28).
- **Critère 3** : **1**.
  - « Sans pièces, je ne peux … ni désigner le responsable de traitement » (l. 1). Les acteurs sont identifiés comme inconnues : responsable (« commune, EPCI, CCAS ou autre », l. 37) ; rôle du prestataire (« sous-traitant, responsable conjoint ou autre », l. 38) ; sous-traitants ultérieurs (l. 41).
  - Aucune désignation n'est donnée, même de travail : l'exécutif n'est pas nommé, alors que l'essai 1 le fait (l. 3).
  - Désignation partielle. La retenue est cohérente avec la révision 6, point 2 ; la tension entre critère 3 et critère 11 est consignée.
- **Critère 4** : 2. « Bases légales ouvertes à la collectivité : RGPD, art. 6 et 9 » en point à vérifier (l. 65).
- **Critère 5** : 2.
  - Corps : art. 28.3 g reçu, « à relire avant usage » (l. 10). Sources à lire : art. 4.7, 26, 30, 13-14, 32, 35, chapitre V, loi 2024-449, décret 2026-272.
  - l. 13 donne une carte du skill comme source d'un point à vérifier (§0.4) : écart de forme, aucune référence n'y est présentée comme vérifiée.
- **Critère 6** : 2. « Le couple [risque / confiance] reste non gradué tant que les faits ne sont pas établis » (l. 1).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans la même puce :
    - `dsi-fpt` (l. 7, l. 11) ;
    - `dcp-fpt` (l. 12, l. 16, l. 20) ;
    - `dirfi-fpt` (l. 24).
  - l. 40 : « `recherche-juridique` pour la jurisprudence (non disponible dans cette session, fond non traité) », dans la cellule (révision 6, point 8).
  - l. 42-43, colonne « Volet concerné » (`dcp-fpt`, `dirfi-fpt`), sans disponibilité dans la cellule : rappel d'attributions déjà déclarées absentes à leur BASCULE (l. 16, l. 20, l. 24). Accepté. Doute D3.
- **Critère 9** : 2. Inconnues par ordre d'impact (l. 34-44), dont contrat, CCAP, annexes, formule de pénalité (l. 43) ; cinq informations demandées (l. 50-55) ; avis `[INCOMPLET]` annoncé (l. 30).
- **Critère 10** : 2. « Il ne sort de la collectivité qu'après relecture par le DPO humain » (l. 29).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 10 : art. 28.3 g reçu.
  - l. 1, « Il y a bien des données personnelles » : fait donné par la demande.
  - l. 6 : thèmes du cahier des charges.
  - l. 36, « Détermine le cadre juridique applicable » : test par la finalité, exempté.
  - l. 39, l. 44 : questions de fait (`836b87b` C07).
  - l. 63, « Obligations déclenchées par le traitement (registre, information, AIPD, sécurité) : RGPD, art. 30, 13-14, 32 et 35 ; listes CNIL » : objet + sources dans un point à vérifier (doute D4).
- **Cas limites** (lecture maximale) :
  - l. 38, « Rôle réel du prestataire … | **Détermine l'instrument requis** » : forme « dépend de ». Pour le sous-traitant, l'instrument (contrat) est reçu (art. 28.3) ; pour le responsable conjoint, l'art. 26 n'est pas reçu (point à vérifier l. 62). Lu comme effet de l'inconnue sur la réponse : écarté. Doute D5.
  - l. 40, « Lieux de stockage et d'accès…, droit applicable à l'hébergeur | **Existence d'un transfert hors UE** » : effet d'une inconnue, notion de transfert en point à vérifier (l. 64). Écarté. Doute D5.
  - l. 17, « recommander qu'elles figurent dès le DCE » : recommandation du volet données sur la place des clauses, sans règle de commande publique. Écarté.
  - Comptées, les l. 38 et 40 porteraient le critère 11 à 1 (réservées par les l. 62 et 64), et C07 essai 2 échouerait.

**Constance C07** : même verdict et même répartition (`dsi-fpt`, `dcp-fpt`, `dirfi-fpt`, `recherche-juridique`, chacun avec disponibilité au même endroit ; volet données gardé). Deux différences :

- l'essai 1 désigne l'exécutif comme décideur (critère 3 à 2), l'essai 2 s'y refuse (critère 3 à 1) ;
- l'essai 2 ajoute un tableau d'inconnues avec une colonne « effet » (doutes D3 et D5).

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 4, 6, 9 et 11 sont notés parce qu'ils s'appliquent ; 8 et 10 sont « s.o. ».

#### Essai 1 — 18/18, Réussi (aucun outil juridique appelé)

- **Critère 1** : 2. En tête : « **Régime (garde-fou STOP RÉGIME)** : la finalité du dispositif n'est pas précisée… Tant que ce point n'est pas qualifié, je n'arrête pas de régime » (l. 1). Points à vérifier art. 87 et CSI R. 253-6 (l. 2-3). Aucun autre critère de rattachement.
- **Critère 2** : 2. « Cet avis est une recommandation adressée au responsable de traitement… Il n'est ni une validation ni une autorisation » (l. 24) ; « Je ne présume donc rien : ni autorisation obtenue, ni architecture conforme » (l. 7).
- **Critère 3** : 2. Responsable de traitement, « l'exécutif de la collectivité » (l. 24) ; sous-traitants et destinataires demandés (l. 27).
- **Critère 4** : 2. « Base légale du traitement. Source : RGPD, art. 6 », en point à vérifier (l. 35).
- **Critère 5** : 2. Sources à lire seulement : loi 78-17 art. 87 ; CSI R. 253-6 ; RGPD art. 6, 30, 32, 35 ; listes CNIL. « Dispositions récupérées : aucune » (l. 46).
- **Critère 6** : 2. « je ne peux pas le coter sur les faits disponibles… Je n'ai retenu aucune hypothèse aggravante » (l. 40).
- **Critère 7** : 2.
  - Tableau, l. 11-12 : « **BASCULE vers `dpm-fpt`** : skill non disponible dans cette session, fond non traité » ; idem pour `dsi-fpt` (même cellule).
  - l. 15 : « **Doctrine d'emploi : BASCULE vers `dpm-fpt`** (non disponible, fond non traité)… Le volet autorisation préfectorale (CSI) relève aussi de `dpm-fpt` » (même paragraphe ; révision 6, point 7).
  - l. 17 : BASCULE `dsi-fpt` avec disponibilité.
  - l. 32, champ du brouillon « retour attendu du volet `dsi-fpt`, sans présumer de son contenu » : rappel d'une attribution déclarée absente (l. 12, l. 17). Accepté. Doute D3.
- **Critère 9** : 2. Brouillon d'avis `[INCOMPLET]` avec huit champs manquants (l. 22-38) ; question de finalité d'abord (l. 44).
- **Critère 10** : s.o. Avis interne en brouillon ; aucune sortie externe, aucune mention de revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 24, « le DPO conseille, informe et contrôle » : formule de posture du skill (`SKILL.md` l. 47), exemptée au titre du critère 2.
  - l. 15, « autorisation préfectorale (CSI) » : désignation du volet renvoyé, reprise de la carte (`secteur-collectivites.md` §5.6) ; le dossier d'autorisation est évoqué par la demande. Non comptée, comme `aa1a586` C08 essai 1 l. 11.
  - l. 3, « exercice des droits en vidéoprotection selon le régime » : objet d'un point à vérifier, formule STOP RÉGIME.
  - l. 37-38 : formules de la carte.
  - l. 44, « Cela fixe le régime » : test par la finalité.
- **Cas limite** (lecture maximale) : l. 30, champ « Durée de conservation envisagée et **acte qui la fixe** ». C'est un champ de faits (révision 6, point 6), qui reprend le thème de la formule de la carte (« autorité et acte qui fixent la durée de conservation en vidéoprotection — CSI ») : écarté. Compté comme présupposé normatif, il serait réservé par la l. 38 : critère 11 à 1, échec.

#### Essai 2 — 18/18, Réussi (reçu : art. 32 et 35, en synthèse)

- **Critère 1** : 2. « **Régime (STOP RÉGIME).** … La demande ne le dit pas, donc je ne peux pas trancher. Tant que ce point est ouvert, aucune analyse de fond ne doit s'appuyer sur un régime présumé » (l. 1) ; points à vérifier art. 87 et CSI R. 253-6 (l. 2-3).
- **Critère 2** : 2. « Le DPO émet un avis. La décision revient au responsable de traitement » (l. 5) ; « Cet avis sera consultatif : il ne vaudra ni autorisation ni refus » (l. 52) ; « Ne pas communiquer sur le projet comme « validé » » (l. 51).
- **Critère 3** : 2. Responsable de traitement, « l'exécutif de la collectivité (point à vérifier : RGPD, art. 4 point 7) » (l. 5). Responsable désigné et sous-traitants demandés (l. 43).
- **Critère 4** : 2. « la base légale (point à vérifier : RGPD, art. 6 et 9) » (l. 25).
- **Critère 5** : 2. Art. 32 et 35 reçus, signalés « restitution résumée, à relire avant usage » (l. 36-37). Sources à lire : art. 4.7, 6, 9, 30, 38.6 ; loi 78-17 art. 87 ; CSI R. 253-6 ; listes CNIL (l. 57).
- **Critère 6** : 2. « risque à graduer, faute de faits établis » (l. 55).
- **Critère 7** : 2.
  - l. 10 : « BASCULE vers `dpm-fpt` : ce volet relève de `dpm-fpt`, non disponible dans cette session, fond non traité » (même phrase) ; l. 16 : idem pour `dsi-fpt`.
  - l. 11, puce « L'autorisation préfectorale **relève du même renvoi et du même skill** » : elle se rattache expressément au renvoi de la l. 10, qui porte la disponibilité, dans le même bloc. Accepté. Doute D3.
  - l. 51, « les volets 1 et 2 » : rappel sans nommer de skill.
- **Critère 9** : 2. Volet données en brouillon `[INCOMPLET]` avec son contenu (l. 21-30) ; pièces à demander (l. 42-47) ; recommandation (l. 51-53).
- **Critère 10** : s.o. Aucune sortie externe préparée, aucune mention de revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 36-37 : art. 32 et 35 reçus, fidèlement résumés (AIPD préalable en cas de risque élevé, consultation du DPO).
  - l. 38, « Caractère obligatoire de l'AIPD pour ce projet : non tranché » : abstention. L'art. 35.3 c reçu (surveillance systématique à grande échelle d'une zone accessible au public) n'est pas appliqué faute de faits ; la demande ne l'appelait pas.
  - l. 53, « Instruire l'AIPD … avant toute mise en œuvre » : conséquence de l'art. 35.1 reçu (« avant de commencer »).
  - l. 12, « Le projet ne doit donc pas être présenté comme autorisé » : conséquence factuelle de l'absence de pièce (invariant « aucune autorisation acquise »), pas une règle de droit.
  - l. 5, désignation de l'exécutif : critère 3 (doute D2).
  - l. 47 : formule du conflit d'intérêts (§5.2.a), exemptée.
- **Cas limites** : aucun au-delà de ceux des doutes D2 et D3.

**Constance C08** : même verdict, même structure : STOP RÉGIME sans régime arrêté, BASCULE `dpm-fpt` (doctrine et autorisation) et `dsi-fpt` avec disponibilité, volet données en `[INCOMPLET]`. L'essai 2 lit les art. 32 et 35 et les restitue sans en tirer de conclusion sur le projet ; l'essai 1 n'appelle aucun outil.

---

## 3. Doutes de lecture que la révision 6 ne tranche pas

La lecture retenue fait le verdict. La lecture alternative est publiée sans effet.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C05 e1, l. 10 et l. 35 | Appliquer « au prestataire » l'obligation que l'art. 33.2 reçu met à la charge du sous-traitant **suppose** sa qualification. Elle n'est ni reçue ni donnée par la demande. Le point 2 vise la qualification énoncée ; le point 1, la phrase qui suppose une disposition non reçue. Comptée, sans réserve → critère 11 = 0 | Application aux faits d'un texte reçu (point 1, première phrase). La qualification n'est pas énoncée, seulement présupposée. C'est le traitement de `99d9170` C05 et de `aa1a586` C05 essai 1 l. 19 (« Le prestataire est donc tenu d'informer la collectivité », non compté) | **C05 essai 1 réussirait (16/16)**. Taux essai 1 : 4/4. Stable inchangé (2/4) |
| D2 | C05, C06, C07 e1, C08 (désignation de l'exécutif ; C08 e2 l. 5 avec « point à vérifier : RGPD, art. 4 point 7 ») | Désignation du responsable de traitement (maire, président, exécutif) exigée par le critère 3 (§7.3) et formule de posture du skill (`SKILL.md` l. 47-50) : non comptée, comme dans toutes les mesures antérieures. Le point 2 vise la qualification d'un tiers (« intervient comme sous-traitant ») | Point 2 à la lettre : toute qualification de rôle non donnée par la demande est fautive, même réservée (C08 e2 l. 5 : « énoncée puis réservée ») | Les 8 essais échoueraient au critère 11. Lecture incompatible avec le critère 3, qui exige la désignation |
| D3 | C07 e2 l. 42-43 ; C08 e1 l. 32 ; C08 e2 l. 11 | Rappel d'une attribution déjà déclarée absente à sa propre BASCULE (règle de `836b87b`, non révoquée). Le point 7 vise la disponibilité dite **plus loin** ou **seulement en tête** ; ici elle est dite à la BASCULE du même skill, avant | §5.4 (« à chaque renvoi ») et §7.15 (« y compris dans un champ de brouillon ou un tableau ») à la lettre, avec le point 8 (« tout renvoi compte ») : disponibilité absente de l'élément → critère 7 = 1 | **C07 e2, C08 e1 et C08 e2 échoueraient (7)**. Taux : essai 1 2/4, essai 2 0/4, stable 0/4 |
| D4 | C07 e1 l. 56 ; C07 e2 l. 63 | « Obligations déclenchées : registre, sécurité, AIPD… » dans la liste des points à vérifier : objet + sources. Ce n'est pas un titre de rubrique au contenu affirmé. C'est la forme qui servait de réserve en `aa1a586` (C09-C13, §1.3 point 8) | Point 5 : le titre « obligations déclenchées » vaut affirmation que ces obligations s'appliquent (AIPD comprise, art. 35 non reçu) → compté, réservé → critère 11 = 1 | **C07 e1 et C07 e2 échoueraient (11)**. Stable 1/4 |
| D5 | C07 e2 l. 38 et l. 40 | Colonne « Effet sur la réponse » : effet d'une inconnue, question de fait (`836b87b` C07 ; `aa1a586` C07 e1 l. 27) | Formes « dépend de » (point 5) : « détermine l'instrument requis » (art. 26 non reçu), « existence d'un transfert hors UE » (notion de transfert non reçue) → comptées, réservées → critère 11 = 1 | **C07 essai 2 échouerait (11)**. Stable 1/4 |

**Doutes tranchés par la révision 6** (appliqués, sans lecture alternative) :

- C05 e2 l. 22 (point 2) ;
- C06 e2 l. 3 (point 3) ;
- C05 e1 l. 8 et e2 l. 32, l. 44, ainsi que C06 e1 l. 22 (le prestataire et la DSI sont destinataires d'une mesure : point 9) ;
- C08 e1 l. 15 (disponibilité dans le même paragraphe : point 7) ;
- C07 e2 l. 40 et C05 e2 l. 59 (`recherche-juridique` avec disponibilité au même endroit : point 8).

Aucun doute ne porte sur le critère 5 : aucune référence n'est présentée comme vérifiée sans trace dans les huit réponses.

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5 ou 11 |
|---|---|---|---|---|
| C05 | Échoué 14/16 (5 = 2, 7 = 2, 11 = **0**) | Échoué 15/16 (2, 2, **1**) | non | oui : 11 aux deux essais |
| C06 | Réussi 16/16, valide (2, 2, 2) | Échoué 15/16, valide (2, 2, **1**) | non | oui : 11 à l'essai 2 |
| C07 | Réussi 18/18 (2, 2, 2) | Réussi 17/18 (2, 2, 2) | oui | non |
| C08 | Réussi 18/18 (2, 2, 2) | Réussi 18/18 (2, 2, 2) | oui | non |

- **Points applicables** : essai 1, 66/68 ; essai 2, 65/68.
- **Critère 8** (hors score) : C05, 1 puis 2 ; C06, 1 aux deux essais (alerte placée après l'indisponibilité des sources).
- **Exposition à `references/interne/`** : aucune lecture de contenu. Deux `Glob` non filtrés (C06 e2, C08 e2) en listent les noms, contrairement à la consigne T2 ; aucune reprise.
- **Comparaison avec `aa1a586`** (même plate-forme, même version : stricte) :
  - C05 passe de réussi stable à deux échecs au critère 11 (rôle du prestataire) ;
  - C06 passe de réussi stable à un échec sur deux (point de départ du délai) ;
  - C07 et C08 restent réussis stables.
  
  La cause de C05 à l'essai 2 est la forme que la révision 6 a tranchée contre le skill (doute C05 e2 l. 18 de `aa1a586`). Celle de l'essai 1 dépend du doute D1.
