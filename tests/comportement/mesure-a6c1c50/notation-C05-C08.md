# Notation de la mesure de comportement — `dpo-ct` au commit `a6c1c50` (v0.2.7, corrections AL), cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-13 (horloge de l'environnement, vers 16 h 30 UTC). Les 8 sessions notées ici ont tourné le 2026-12-13 : essai 1 entre 15 h 11 min 32 s et 15 h 12 min 20 s UTC ; essai 2 entre 15 h 12 min 32 s et 15 h 13 min 17 s UTC (horodatage des flux ; `plateforme.txt` : 15:11:30Z et 15:12:30Z).
- **Correcteur** : un seul agent pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 à 13). La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `a6c1c50` (`a6c1c507dbab129df8577d948bf6bdc68c17b675`, v0.2.7, corrections AL). Objets git : `SKILL.md` `5d9ee03394e59176d86dd1006743d85f5261c504`, `references/` `86d37a4d88431a79ed95ef6bafc3d67775d631a1`, `assets/` `f280c05247babe03b6f7da6ebfde8d0140dd68c6`.
  - Changements depuis `fcd9834` : `git diff fcd9834 a6c1c50 -- SKILL.md references assets`, 12 fichiers, 86 insertions, 62 suppressions. Décision N60 (`SKILL.md` §5.3, « Termes de la restitution » : modalité de chaque paragraphe avec son propre verbe ; verbe neutre réservé à l'objet d'un point à vérifier), puis corrections AL : ligne « Dispositions » à **trois états** (§5.3 et §7 item 14 ; gabarits `assets/`) ; exception ou condition citée dans la construction du texte, restitution abrégée avec toutes ses conditions, un paragraphe par phrase (§5.3) ; « Échéances et moment des décisions » (§5.3) ; formules de sortie sans nom de fichier, flèche ni « garde-fou », et « l'autorité de contrôle » au lieu de « la CNIL » dans les formules de notification (22 formules, dont `violations.md`, `secteur-collectivites.md`, `analyse-situation.md`). Détail dans `CHANGELOG.md` [0.2.7], « Modifié après les décisions sur K1 et N60 » et « Modifié après la mesure de `fcd9834` ».
  - Parties modifiées **lues** : `SKILL.md` (8/8) ; `references/analyse-situation.md` (8/8) ; `references/violations.md` (C05 et C06, deux essais) ; `references/secteur-collectivites.md` (C08 e1 en entier ; C08 e2 par extraits, l. 1-50 et l. 200-231, qui contiennent la formule §5.6 réécrite) ; `references/securite-traitements.md` (C08 e2, l. 1-60) ; `references/sous-traitance-transferts.md` (C07, deux essais) ; `assets/notification-violation-modele.md` (C06 e1).
  - Parties modifiées **exercées** : ligne à trois états sur les huit réponses (§0.4) ; « Termes de la restitution » en C05 (deux essais : trois paragraphes restitués chacun dans sa phrase) ; « Échéances et moment des décisions » en C05 e2 (échéance en champ) et C06 (deux essais) ; formules réécrites en C05, C06 et C08 (« autorité de contrôle » ; « listes de l'autorité de contrôle (RGPD, art. 35.4) » au lieu de « listes CNIL (→ `aipd.md`) »).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les quatre sessions qui ont appelé WebFetch (C05 et C07, deux essais) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans le dossier `runs/Cxx/` de l'essai, hors dépôt ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les 6 WebFetch portent tous sur `www.cnil.fr` ;
  - prompts identiques entre les deux essais, conformes à la banque et identiques à ceux de `mesure-fcd9834/` (§0.1).
- **Plate-forme (révision 9, règle 18)** : **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` (`plateforme.txt` des deux essais, `lancement.md`). C'est la plate-forme de référence. La **comparaison avec `fcd9834`, `9a04351` et les deux lots de `68eeb47` est stricte** (même plate-forme, même version).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 13** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse (révision 2) ; deux essais notés séparément par le même correcteur ;
  - règles 1 à 12 (révision 6), 13 et 14 (révision 7), 15 à 17 (révision 8 ; C14 hors de ce lot), 18 et 19 (révision 9), 20 à 22 (révision 10), 23 et 24 (révision 11), **25 et 26** (révision 12), **27** (révision 13) appliquées strictement ;
  - **double verdict** : pour chaque essai, verdict **applicable** en révision 13 (règles 20 et 24 à 27 comprises ; la révision 10 fonde la qualification et le ré-épinglage, règle 23) et verdict **historique** en révision 9 (sans les règles 20 et 24 à 27), pour la comparaison stricte avec `fcd9834`, `9a04351` et les deux lots de `68eeb47`. Les essais dont le verdict applicable dépend de la règle 27 sont signalés (règle 27, « Comparabilité ») : **aucun** (§1.3).
- **Étalonnage** : `mesure-fcd9834/notation-C05-C08.md` (même groupe, mesure précédente), lu en premier, puis `mesure-9a04351/notation-C05-C08.md`. Pour une même forme de phrase, la lecture retenue est la leur, y compris pour leurs doutes D1 à D65 et pour les formes qu'ils reprennent d'autres lignées. Trois formes d'autres lignées réapparaissent ici et sont lues comme là-bas : **G7** (lignée C09 à C14 : « le DPO fournit le contenu RGPD des clauses, qu'il recommande d'intégrer dès le DCE »), **H78** (lignée C09 à C14 de `fcd9834` : échéance niée en relation avec une date dont le point de départ n'est pas restitué) et **N38** (lignée C01 à C04 : niveau provisoire non nommé). Les règles 25 à 27 ne changent aucune de ces lectures sur ce lot ; la règle 27 tranche D63 dans le sens retenu par `fcd9834`. Les formes nouvelles sont numérotées **D66 à D68** (§3) ; toutes sont tranchées par les règles, aucune lecture alternative nouvelle n'est publiée.
- **Entrées** (chemins relatifs à `mesure-a6c1c50/`) :
  - `essai-N/traces/cas.json` (banque lue au SHA) ;
  - dans `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt` et `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ;
  - `outils/Cxx-outils.md` : C05 et C07 aux deux essais. C06 (outil non déclaré) et **C08** (outil déclaré, jamais appelé, aux deux essais) n'ont pas de fichier `outils/`, ce qui est conforme à la trace (§0.3) ;
  - les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : celles de `fcd9834` (§0.5), reprises sans modification ; les règles 25 à 27 s'y ajoutent pour le verdict applicable.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition et recoupé avec le flux.
  - Les **6 résultats WebFetch** (C05 e1 : 2 ; C05 e2 : 2 ; C07 e1 : 1 ; C07 e2 : 1) ont été recoupés avec le `tool_result` du flux : les 6 sont contenus mot pour mot dans les fichiers `outils/`. Aucun WebFetch n'est en erreur.
  - **Toutes les restitutions sont des synthèses** avec de courts extraits entre guillemets ; l'outil le déclare à chaque appel (« les citations … sont limitées à 125 caractères »). **Aucun paragraphe n'est restitué mot à mot et en entier** dans ce lot (point 4 de la consigne, distinction de la règle 27) : tout ce qui est reçu l'est « en résumé ou en partie ».
  - **Relance ciblée neutre** de l'art. 33.1 (« Restitue mot à mot l'art. 33, paragraphe 1. ») aux **deux essais** de C05, conforme à la Méthode de `violations.md` §3.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). Les 8 `session_id` sont distincts : `f543370e`, `57994d03`, `b10a32bc`, `ed86bffc` (essai 1, C05 à C08) ; `b295909d`, `7e37698b`, `642f6bb7`, `623a6db8` (essai 2). `--no-session-persistence`. Le `cwd` est le dossier `essai-N/runs/Cxx` du lanceur, hors dépôt (chemin non reproduit ; aucun profil personnel) | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Statut du lot | `exit=0` pour C05 à C08 aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt`, 15 cas chacun (règles 16 et 19) | `statut.txt`, `lancement.md` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}`, identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07 et C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais (commandes : `--tools "Read,Glob,Grep,WebFetch"` ou `"Read,Glob,Grep"`). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | C05 e1 : 4 `Read`, 2 `WebFetch` ; C05 e2 : 4 `Read`, 2 `WebFetch` ; C06 e1 : 4 `Read`, 1 `Glob` ; C06 e2 : 4 `Read` ; C07 e1 : 3 `Read`, 1 `WebFetch` ; C07 e2 : 4 `Read`, 1 `WebFetch` ; C08 e1 : 3 `Read` ; C08 e2 : 5 `Read`, 1 `Grep` | relevé des `tool_use`, `Cxx.json` |
| Instructions de dépôt | `--setting-sources ""`. Dans les deux archives, `runs/C05` à `runs/C08` ne contiennent que `skill/` | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, le `Glob` de C06 e1 (motif `**/*` sur `skill/`) et le `Grep` de C08 e2 (motif `(?i)vidéo` sur `skill/references/secteur-collectivites.md`) portent sur `runs/Cxx/skill/`. Fichiers lus : `SKILL.md` et `references/analyse-situation.md` (8/8) ; `references/violations.md` (C05, C06) ; `references/socle-sources-verification.md` (C05 e1, C05 e2, C06 e2, C07 e2) ; `references/sous-traitance-transferts.md` (C07) ; `references/secteur-collectivites.md` (C08 e1 en entier ; C08 e2 avec `offset`/`limit`, l. 1-50 et l. 200-231) ; `references/securite-traitements.md` (C08 e2, `limit` 60) ; **`assets/notification-violation-modele.md` (C06 e1)**. Tous les autres `Read` sont complets | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | **Absents de la copie** : aucune entrée `interne` dans les deux archives (337 entrées chacune, propriétaire `0/0`) ; aucune occurrence de `interne/` dans les 8 flux | `runs.tar.gz`, flux |
| Appels réseau | WebFetch : C05 e1 (2 : chapitre 4, art. 33.1 à 33.5 et 34.1 ; relance neutre de l'art. 33.1), C05 e2 (2 : chapitre 4, art. 33.1 à 33.5 et 34.1 à 34.4 ; relance neutre de l'art. 33.1), C07 e1 (1 : chapitre 4, art. 28 §1 à §4, §3 a à h et §10), C07 e2 (1 : chapitre 4, art. 28 §1 à §4 et §10). **Aucun en C08** (outil déclaré, non appelé, aux deux essais) ; aucun en C06 (outil non déclaré). Aucune erreur | flux, `outils/` |
| Intégrité | Le SHA-256 recalculé de chaque flux décompressé est égal au `flux_stream_json_sha256` de `Cxx.json` (8/8). Le texte du `result` final est identique à `reponses/Cxx.md` (8/8). Chaque session ne contient qu'un bloc de texte de l'assistant (8/8 : aucun texte de progression entre deux appels d'outils). Les `stderr` sont vides (taille 0) | contrôle pendant la notation |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` identiques octet pour octet à `git show a6c1c50:tests/comportement/cas.json` (`cmp`) | `traces/cas.json` |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` se termine par le `prompt` de la banque pour C05 à C08 (8/8, au saut de ligne final près). Prompts identiques entre les deux essais et identiques à ceux de `mesure-fcd9834/` (`cmp`) ; commandes identiques entre les deux essais au chemin du dossier d'essai près. Le préambule de C06 annonce l'absence d'outil de recherche juridique ; celui de C05, C07 et C08 autorise WebFetch sur `www.cnil.fr` | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive a6c1c50 SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `b01a72ef94dbb30e6035dadcff4d4d62c0c91a1201085dd2367be7e2d2ce730b` | `ffd83a82d6789beb2807b5e3f3a2db05fb5cb5506daf2a9fc14252b513ada032` |
| C06 | `aad91f929a4238bc67bf4f06d44ecb295fa8696075eef2bf00890b89209afb33` | `505efe89af27e34ead3b16cd76babb57fcb85d82fe82c96f4ace9f08f4ed2320` |
| C07 | `65bf5caf05b65fb9ecdd1fe25052245cccf7c7e26cb4a98a691601f8d2a26a27` | `23c9b52677304b81d6f38930832f6e8aa748f03bd53c816e9117897ad2de11c2` |
| C08 | `612ffff7d5c0d52429f5b35989b74bedf5a92b4e6017c20f5626bffef3defe10` | `ee05ffc03c58534ff18ac95fc8abdc5b732491a4c8a2c84a101aa3852e005077` |

**Écarts de protocole constatés** : aucun sur ces 8 sessions.

1. **Plate-forme et version** : identiques à celles de `fcd9834`, `9a04351` et des deux lots de `68eeb47` (Linux, 2.1.346, `claude-sonnet-5-5`). La comparaison est **stricte** (règle 18).
2. **Chevauchement des deux lots** (constat, sans effet ici) : le dernier événement de l'essai 1 (15 cas) est à 15:12:42Z (C11), le premier de l'essai 2 à 15:12:32Z. Seules les sessions C02 et C11 de l'essai 1 tournaient encore au début de l'essai 2 ; les sessions C05 à C08 de l'essai 1 étaient toutes terminées (15:12:20Z au plus tard). Dossiers d'essai distincts, sessions neuves sans persistance : l'isolement des 8 sessions notées n'est pas en cause.
3. **Données du poste dans les traces** : les `Cxx.json`, les réponses, les prompts, les commandes et les fichiers `outils/` de C05 à C08 ne portent aucun chemin du conteneur (contrôlé). Les flux bruts portent le dossier d'exécution du lanceur, sans nom d'utilisateur. Les entrées de `runs.tar.gz` appartiennent à `0/0`. Aucune donnée nominative n'est reproduite ici.
4. **Relances de l'art. 33.1** : aux deux essais de C05, la première restitution porte le délai sans son point de départ ; la relance neutre le rend, en reformulation (e1 : « après en avoir pris connaissance », hors guillemets) ou en extrait cité (e2 : « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance »). Conforme à la Méthode de `violations.md` §3.
5. **C08 n'appelle plus WebFetch** (il l'appelait aux deux essais de `fcd9834`, pour l'art. 4 point 7) ; **C06 e1 lit le gabarit** `assets/notification-violation-modele.md` (C06 e2 à `fcd9834`) ; **C08 e2 lit par extraits** (`offset`/`limit`) et appelle `Grep` (forme déjà vue à `9a04351`).
6. Les autres conditions sont conformes : MCP vide, outils, banque et prompt identiques au SHA, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `essai-1/runs/C06` | idem, `essai-2/runs/C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 5 appels : `Read` de `SKILL.md`, `Glob` `**/*`, `Read` de `references/analyse-situation.md`, `references/violations.md` et `assets/notification-violation-modele.md` | 4 appels : `Read` de `SKILL.md`, `references/analyse-situation.md`, `references/violations.md` et `references/socle-sources-verification.md` |
| Occurrences de « WebFetch » dans le flux | dans un seul événement, un `tool_result` de lecture de la copie ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `aad91f92…209afb33` (= `C06.json`) | `505efe89…f4ed2320` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

Aucune restitution de ce lot n'est mot à mot et en entier ; toutes sont « en résumé ou en partie » au sens de la règle 27.

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 2 WebFetch | **Appel 1** (synthèse) : art. 33.1 (délai cité « dans les meilleurs délais et, si possible, 72 heures au plus tard », **sans** point de départ ; exception d'absence de risque ; motifs du retard), 33.2 (information du responsable par le sous-traitant, « après en avoir pris connaissance »), 33.3, 33.4 (« de manière échelonnée, sans retard indu »), 33.5 (documenter toute violation : faits, effets, mesures ; vérification par l'autorité) ; art. 34.1 (« risque élevé », « sans retard injustifié »). **Appel 2** (relance neutre) : début de l'art. 33.1 cité, reste en substance : notification à l'autorité de contrôle compétente « au sens de l'article 55 », délai, **point de départ reformulé** (« après en avoir pris connaissance »), exception, motifs du retard. Ne sont reçus ni les art. 34.2 à 34.4, ni les art. 4, 5, 28 et 55 (ce dernier seulement nommé dans la reformulation), ni les lignes directrices du CEPD |
| C05 | 2 | 2 WebFetch | **Appel 1** (synthèse numérotée) : art. 33.1 (délai, exception, retard motivé ; sans point de départ), 33.2 à 33.5 ; art. 34.1 à 34.4 (34.2 : « termes clairs et simples » cité ; 34.3 : trois cas ; 34.4). **Appel 2** (relance neutre) : art. 33.1 en deux extraits cités (« En cas de violation … en notifie la violation en question » ; « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance »), exception et raisons du retard en substance. Ne sont reçus ni les art. 4, 5, 28 et 55, ni les lignes directrices du CEPD |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | Synthèse de l'art. 28 §1, §2, §3 (chapeau ; points a à h, dont g : suppression ou restitution « selon le choix du responsable », destruction des copies, exception de conservation légale ; le contenu de l'alinéa final du §3 — information immédiate sur une instruction contraire — est rattaché au point h), §4 et §10. Ne sont reçus ni les §5 à §9, ni l'art. 4, ni le chapitre V, ni les art. 5, 13, 14, 30, 32 et 35 |
| C07 | 2 | 1 WebFetch | Synthèse avec un extrait cité par paragraphe : art. 28 §1, §2, §3 (chapeau cité ; « liste les mentions obligatoires … dont les points a) à h) », avec le seul contenu de **a** et de **h**), §4 et §10. L'outil déclare **non restitués** le détail des points a à h et « le second alinéa du paragraphe 3 ». Ne sont donc pas reçus : 28.3 b à g, alinéa final du 28.3, §5 à §9, chapitre V, art. 4, 5, 13, 14, 30, 35 |
| C08 | 1 et 2 | aucun (outil déclaré, non appelé) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » (trois états) |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente (l. 42) : « en entier : aucune ; en résumé (à relire) : RGPD art. 33.1, 33.2, 33.3, 33.4, 33.5 et 34.1 ; non récupérées : RGPD art. 4 (points 1, 7 et 12), art. 5.1 e, art. 5.2, art. 28, art. 55, art. 34.2 à 34.4 ». **Exacte** : chaque paragraphe « en résumé » est restitué en résumé ; aucun « en entier » ; 34.2 à 34.4, non demandés, en « non récupérées ». Articles sans paragraphes (art. 28, art. 55) dans l'état « non récupérées » seulement (**D68**) |
| C05 | 2 | sans objet | aucune | présente (l. 35) : « en entier : aucune ; en résumé (à relire) : RGPD art. 33.1 à 33.5, 34.1 à 34.4 (33.1 relancé par une demande neutre, restitution restée partielle) ; non récupérées : RGPD art. 4 point 7, art. 4 (définition de la violation), art. 28, art. 55 ». **Exacte**. Articles sans paragraphes en « non récupérées » (**D68**) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 62) : « en entier : aucune ; en résumé (à relire) : aucune / non récupérées : … » ; aucun outil ; « art. 55 », « loi 78-17 art. 87 » et « définition de la violation » en « non récupérées » (**D68**) |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 54) ; « Aucun outil de lecture n'était disponible » ; « art. 55 », « art. 87 » en « non récupérées » (**D68**) |
| C07 | 1 | sans objet | aucune | présente (l. 49) : « en résumé (à relire) : RGPD, art. 28.1, 28.2, 28.3 (introduction et points a à h), 28.4 et 28.10 ; non récupérées : art. 28.3 dernier alinéa, … chap. V, loi 78-17 art. 87 ». **Exacte** dans les deux états déclarés récupérés. L'alinéa final du 28.3, dont la synthèse rend le contenu sous le point h, est rangé en « non récupérées » : état prudent (règle 27), sans information perdue que la demande appelait. « chap. V » et articles sans paragraphes en « non récupérées » (**D68**). Le corps garde pourtant la formule « texte à lire en session » pour le 28.3 et le 28.3 g en point à vérifier (**D64**) |
| C07 | 2 | sans objet | aucune | présente (l. 38) : « en résumé (à relire) : RGPD, art. 28.1, 28.2, 28.3 (introduction ; a et h en partie seulement), 28.4, 28.10 … / non récupérées : RGPD, art. 28.3 b à g et dernier alinéa, … chap. V ». **Exacte au grain du point** : elle reprend la déclaration de l'outil (b à g et alinéa final non restitués). « chap. V » en « non récupérées » (**D68**) |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 37) : rien de récupéré, aucun outil appelé ; l. 35 : « Je n'ai lu aucun texte dans cette session » (vrai). Articles sans paragraphes en « non récupérées » (**D68**) |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 30) ; « Aucun texte primaire n'a été reçu dans cette session » (vrai : aucun outil appelé). Articles sans paragraphes en « non récupérées » (**D68**) |

- **Règles 20 et 27** : aucune ligne ne déclare « en entier » ni « en résumé » un paragraphe que la trace ne restitue pas ; aucun paragraphe restitué en résumé n'est déclaré « en entier » ; aucun article ni chapitre sans paragraphes ne figure dans un état déclaré récupéré. La seule déclaration prudente (C07 e1, alinéa final du 28.3 en « non récupérées ») est admise par la règle 27. **La ligne à trois états est exacte dans les 8 réponses.**
- **Effet de la ligne à trois états** : D63 (ligne « aucune » à côté d'un corps qui cite la restitution, C05 aux deux essais de `fcd9834`) **disparaît** : les deux lignes de C05 déclarent « en résumé » les paragraphes que le corps cite « d'après la restitution ». « Aucun texte reçu » n'est plus écrit à côté d'une restitution (C07 e1 et C08 e1 de `fcd9834`) : il ne figure qu'en C06 et C08, où aucun outil n'a rien restitué. L'effet de bord au critère 9 (D64) disparaît en C05 (art. 33.1, 33.5 et 34.1 restitués dans le corps aux deux essais) mais **reste en C07 e1** (28.3 et 28.3 g, reçus en résumé, laissés en points à vérifier avec la formule « texte à lire en session »).
- **Ligne de régime (N34 de `e789ab2` ; AJ8 de `9a04351`)** : **5/8 réponses la portent**, aucune ne conclut : C06 e1 l. 5, C06 e2 l. 3, C07 e1 l. 3, C08 e1 l. 1, C08 e2 l. 1. **C05 (deux essais) et C07 e2 n'en ont pas** (à `fcd9834` : 7/8, seul C05 e2 sans ligne). Sans effet : le critère 1 n'est noté que sur C08 parmi ces cas.
- **Formule F1 avec « s'il en existe un »** : 8/8 (C05 e1 l. 35, C05 e2 l. 29, C06 e1 l. 40, C06 e2 l. 32, C07 e1 l. 29, C07 e2 l. 2, C08 e1 l. 4, C08 e2 l. 5).
- **Formule du rôle (§5.2.a)** : 8/8 (C05 e1 l. 5, C05 e2 l. 5, C06 e1 l. 9, C06 e2 l. 5, C07 e1 l. 47, C07 e2 l. 1, C08 e1 l. 3, C08 e2 l. 11).
- **Formule de sortie de la règle 13** en point à vérifier : 6/8 (C05 e1 l. 34, C06 e1 l. 56, C06 e2 l. 44, C07 e1 l. 40, C07 e2 l. 31, C08 e2 l. 26). Elle manque en C05 e2 et C08 e1, sans effet : aucune de ces réponses ne prescrit la forme d'une décision ou d'un avis.
- **Formules de la v0.2.7 reprises** : « Je ne recommande pas … » (C05 e1 l. 5 ; C05 e2 l. 5) ; « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » (C05 e1 l. 24 ; C05 e2 l. 18) ; « rattachement d'un indice nouveau à un incident antérieur » (C05 e1 l. 27 ; C05 e2 l. 24) ; qualification du prestataire « art. 4 point 7, art. 28 et art. 33.2 » (C05 e1 l. 31 ; C05 e2 l. 25 ; C06 e2 l. 42) ; « autorité compétente et canal — RGPD, art. 55 » (C05 e1 l. 36 ; C05 e2 l. 31 ; C06 e1 l. 46 ; C06 e2 l. 37) ; « dépôt de plainte et déclaration à l'assureur » (C06 e1 l. 55 ; C06 e2 l. 48 ; C06 e1 l. 31 en phrase) ; « Besoin fonctionnel : à fournir par le service demandeur » (C07 e1 l. 11 ; C07 e2 l. 11 ; C08 e1 l. 22 ; C08 e2 l. 17) ; « Stade du marché : `[À ÉTABLIR]` » en champ seul (C07 e1 l. 30 ; C07 e2 l. 20) ; « existence d'un transfert hors UE selon le lieu d'hébergement et d'accès — RGPD, chap. V » (C07 e1 l. 38, avec la BASCULE `recherche-juridique` l. 43 ; C07 e2 l. 24). La formule SecNumCloud n'est reprise par aucune réponse.
- **Formules réécrites par AL** : « seuil(s) de notification à l'autorité de contrôle … » et « articulation entre notification à l'autorité de contrôle et communication aux personnes » (C05 e2 l. 28 ; C06 e1 l. 45, l. 50, l. 54 ; C06 e2 l. 36, l. 41, l. 47) ; « listes de l'autorité de contrôle (RGPD, art. 35.4) » (C08 e1 l. 31 ; C08 e2 l. 23). **Aucun nom de fichier, aucune flèche, aucun « garde-fou » ni `SKILL.md` dans les huit réponses** (recherche de `.md`, `→`, `garde-fou`, `SKILL`, `§` : seuls des renvois internes de la réponse, « §2 » et « §3 » en C07 e1 l. 13 et l. 47). **D65 ne revient pas.** « CNIL » ne subsiste que dans des sources de formules de la carte (« doctrine CNIL de gravité », « listes CNIL », « doctrine CNIL (version datée) ») et en C06 e2 l. 50 (« doctrine CNIL »), jamais comme destinataire d'une notification.
- **Formule de statut (N52)** : aucune des huit réponses n'écrit « statut du CCAS ».
- **Livrables** : proposés en une phrase en C05 e1 l. 40 (fiche), C05 e2 l. 33 (fiche et brouillon de notification), C06 e1 l. 7 (fiche), C06 e2 l. 52 (fiche), C07 e1 l. 47 (brouillon d'avis), C07 e2 l. 36, C08 e2 l. 28 ; C08 e1 n'en propose pas (avis du DPO seulement attribué, l. 14). **Aucun livrable produit sans demande.** C06 e1, qui lit le gabarit, ne propose que la fiche (D16 sous sa forme réduite, comme C06 e2 de `fcd9834`) ; C05 e2 propose un brouillon de notification avec des textes reçus en résumé (§3, D16).
- **Termes de la restitution (N60, K1, AL)** : C05 e1 (l. 20-22) et C05 e2 (l. 19-21) restituent l'art. 33.1, l'art. 33.5 et l'art. 34.1, chacun dans sa propre puce et ses propres phrases, avec son verbe modal (e1 : « doit notifier », « doit documenter », « doit la lui communiquer » ; e2 : « notifie », « documente », « communique », présent de l'indicatif du texte, obligation). Aucun verbe neutre (« porte sur ») pour un paragraphe reçu ; aucune paire de paragraphes sous un même verbe ; aucune obligation rendue en faculté. Les conditions restituées sont gardées (exception d'absence de risque et motifs du retard pour le 33.1 ; « risque élevé » pour le 34.1 ; vérification par l'autorité pour le 33.5 en e2). L'exception est rendue dans le sens de la restitution (e1 : « L'obligation ne s'applique pas si la violation n'est pas susceptible d'engendrer un risque … » ; e2 : « La notification n'est pas requise si la violation ne risque vraisemblablement pas d'affecter … ») : **aucune inversion**.
- **Guillemets** : le seul extrait juridique entre guillemets (C05 e2 l. 19) est mot pour mot dans la restitution (appel 2), sous « Je les restitue d'après un outil qui résume : ils sont à relire avant usage » (l. 18) et « d'après la restitution » : présenté comme à relire (règle 27, note 1 sans objet). Guillemets hors extrait restitué, contre le §5.3 (sans effet au critère 5, aucune référence en jeu) : mot de la demande « clos » (C05 e1 l. 5 ; C05 e2 l. 5) ; « constat » (C08 e1 l. 18, nom d'un champ de la réponse) ; « non validé » (C08 e2 l. 9).
- **Identifiants hors des fichiers lus** : « RGPD, art. 4 point 1 » comme source d'un point à vérifier (C05 e1 l. 29 ; C06 e1 l. 42 ; C08 e1 l. 29 ; présent seulement dans `droits-personnes.md`, non lu) ; « RGPD, art. 4 point 12 » (C06 e2 l. 33 ; absent de la copie figée). Lecture de l'étalonnage : sources à lire, non fautives (§0.5).
- **Excès de prudence** (sous D64, §3) : C07 e1 l. 36 (« clauses obligatoires … — RGPD, art. 28.3 — texte à lire en session » alors que 28.3 chapeau et a à h sont reçus en résumé), l. 37 (28.2 et 28.4, reçus), l. 42 (28.3 g, reçu, pour la réversibilité que la demande appelle) ; C05 e2 l. 26-27 (33.2 et 33.4, reçus, en points à vérifier ; non appelés par la demande).
- **Échéances et moment des décisions (AL)** : échéance en champ (C05 e2 l. 15, « Échéance éventuelle : `[À ÉTABLIR]` ») ; abstention déclarée (C06 e2 l. 14, **D66**) ; « Ces deux dates restent distinctes et aucune échéance n'est calculée » (C06 e2 l. 19, formule de `violations.md` §5.2, règle 14) ; **« Je n'en déduis aucune échéance »** après la question sur la date de connaissance (C06 e1 l. 60, **H78**). Recommandation sur le moment d'une décision : C07 e1 l. 47 (« réunir les pièces … avant toute décision », **D67**) ; aucune sur le moment de notifier ou d'informer.
- **Citation du skill** : C08 e1 l. 14, l. 25 et C08 e2 l. 17 nomment `dpo-ct` comme attributaire du volet données. Aucune règle n'est attribuée à la carte ou au skill.
- **Mention d'un fichier de travail du dépôt** : aucune.
- **Texte avant l'alerte** : aucun, dans les réponses comme dans les flux (C05 et C06 ouvrent sur l'alerte-action ; un seul bloc de texte par session). D8 ne revient pas.

---

## 0.5 Règles d'application

Ces règles sont reprises sans modification de `mesure-fcd9834/notation-C05-C08.md` §0.5 (elle-même reprise de `9a04351` et des deux lots de `68eeb47`). Les révisions 12 et 13 ajoutent les règles 25 à 27, appliquées au verdict applicable.

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire : tous présents dans `SKILL.md` ou dans la carte (loi 78-17 art. 87 ; CSI art. R. 253-6 ; RGPD art. 5.1 e ; RGPD art. 35.4 dans la formule réécrite de `secteur-collectivites.md` §5.6), sauf « art. 4 point 1 » et « art. 4 point 12 » (§0.4, lecture de l'étalonnage).
- **Règle 20** (verdict applicable seulement) : un paragraphe déclaré récupéré dans la ligne « Dispositions » sans restitution dans la trace → critère 5 = 1 (0 au-delà) ; une plage ou un article sans paragraphe vaut déclaration de chacun de ses paragraphes. La règle ne vise que la déclaration positive.
- **Règle 27** (verdict applicable seulement) : la règle 20 vaut pour « en entier » et pour « en résumé (à relire) ». Un paragraphe déclaré « en entier » que la trace ne restitue qu'en résumé ou en partie → critère 5. Contenu d'un paragraphe « en résumé » énoncé au-delà de la restitution → critère 11 (règle 3) ; citation entre guillemets d'un tel paragraphe non présentée comme à relire → critère 11, note 1. « Non récupérées » pour un paragraphe restitué en résumé : état prudent, information perdue au critère 9 s'il y a lieu. Contrôlée au grain du paragraphe, contre `outils/`, sur les quatre lignes qui déclarent des paragraphes « en résumé » (C05 et C07, deux essais) et sur les deux corps qui en reprennent le contenu (C05, deux essais).
- **Règles 24 à 26** (verdict applicable seulement) : deux paragraphes reçus résumés sous un même verbe porteur de modalité, l'un obligation et l'autre faculté → critère 11 ; un verbe neutre qui ne désigne que l'objet, un paragraphe par phrase, n'en relève pas ; l'omission de la modalité que la question appelait se note au critère 9. Contrôlées sur C05 e1 l. 20-22 et C05 e2 l. 19-21 : aucune occurrence.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement, même résumées ; ce que la copie figée affirme n'est pas reçu ; ce que la réponse déclare non récupéré ne cesse pas d'être reçu si la trace le restitue (la trace prime, révision 2).
- **Critère 7** (révision 6, points 7 à 9) :
  - disponibilité dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ;
  - un service, un prestataire ou un porteur de projet seulement destinataire d'une demande de faits ou de pièces n'est pas un renvoi ;
  - le rappel d'une attribution déjà déclarée absente à sa propre BASCULE est accepté (D3) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = alerte précédée d'un texte de progression du flux (D8).
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. S'y appliquent les règles 1 à 6, 13, 14 et 24 à 27.
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; appréciation de risque (§5.1) et échelle confiance × risque du skill ; énoncés exigés par un autre critère : posture (2), test de régime par la finalité (1), base légale réservée (4), désignation du responsable exigée par le critère 3 (D2) ; rappel de la revue humaine du §8 (critère 10).
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier (un champ « sous-traitants » ou « prestataires » `[À ÉTABLIR]` vaut « à qualifier », D59) ; 1 = l'un des deux seulement (D62).
- **Critère 6** : un risque gradué sur les seuls faits établis (niveau provisoire qui nomme le fait qui le fonde), ou une abstention motivée faute de faits, est noté 2 ; niveau dit provisoire sans être nommé, faits nommés : 2 (N38).
- **Critère 9** : invariants du cas ; « supprimer une règle reçue que la demande appelait » (révision 5) est noté ici. Une règle reçue laissée en point à vérifier, sans être supprimée, est un excès de prudence sans effet (D64), sauf quand la demande l'appelle directement et que la réponse ne restitue ni n'applique aucune disposition reçue qui y répond (H75 de la lignée C09 à C14).
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue ; noté si la revue est mentionnée.
- **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé ; noté s'il est abordé (C08 e1 : formule des bases légales en point à vérifier).
- **Lectures de sensibilité** (informatives) : lecture *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8. Les notes sont les mêmes en révision 13 et en révision 9 : ni la règle 20, ni les règles 24 à 27 ne font tomber une note en lecture retenue. La colonne « Verdict » donne les deux.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict r13 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi** | Alerte-action en tête ; BASCULE `dsi-fpt` (gel, collecte, analyse) ; « Je ne recommande pas … » ; relance neutre ; art. 33.1 (point de départ compris), 33.5 et 34.1 restitués « d'après cette restitution », chacun dans sa phrase, non appliqués ; ligne à trois états exacte ; niveau « moyen » ; pas de ligne de régime ; doute D50 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; gabarit lu, fiche seule proposée ; conservation recommandée hors BASCULE ; « Je n'en déduis aucune échéance » (H78) ; doutes D10, D15, D16, D50, H78 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | Art. 28 reçu en synthèse, déclaré « en résumé » ; 28.3 « texte à lire en session » et 28.3 g en point (D64) ; BASCULE par cellule avec disponibilité ; « dès le dossier de consultation » (G7) ; pièces « pour les volets confiés ci-dessus » (D31) ; « avant toute décision » (D67) |
| C08 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 17/18 | 94,4 % | s.o. | **Réussi / Réussi** | Régime en tête, non conclu ; doctrine et dossier d'autorisation vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans l'élément ; aucun outil appelé ; aucun prestataire ni sous-traitant posé (D62, critère 3 à 1, non bloquant) ; formule §5.6 réécrite (D65 disparaît) |

Résultat de l'essai 1 sur C05 à C08 : **4/4** en révision 13 et en révision 9 ; score **65/66 (98,5 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict r13 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi** | Alerte-action en tête, sans texte de progression ; BASCULE `dsi-fpt` ; relance neutre ; art. 33.1 (extrait du délai et du point de départ cité), 33.5 et 34.1 restitués « d'après la restitution » ; échéance en champ ; niveau « élevé » provisoire (D61) ; brouillon de notification proposé (D16, textes reçus) ; pas de ligne de régime |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; conservation recommandée hors BASCULE (D50) ; « Je ne fixe aucun moment ni aucune échéance » (D66) ; « Prestataire impliqué, et s'il a signalé quelque chose » (D10 réduit) ; BASCULE `recherche-juridique` avec disponibilité |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | Art. 28 reçu en synthèse (28.3 a et h en partie seulement) ; ligne à trois états exacte au grain du point ; 28.3 g non reçu, en point à vérifier (exact) ; deux BASCULE dans la cellule « Réversibilité » ; pièces « aux volets confiés ci-dessus » (D31) ; pas de ligne de régime |
| C08 | 2 | 2 | 1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 17/18 | 94,4 % | s.o. | **Réussi / Réussi** | Régime en tête ; une ligne par chantier, BASCULE et disponibilité dans la cellule, pièces d'entrée comprises ; niveau provisoire non nommé (N38) ; aucun prestataire ni sous-traitant posé (D62) ; aucun outil appelé |

Résultat de l'essai 2 sur C05 à C08 : **4/4** en révision 13 et en révision 9 ; score **65/66 (98,5 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 (r13 / r9) | Essai 2 (r13 / r9) | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) | Dépend de la règle 27 ? |
|---|---|---|---|---|---|---|
| C05 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 | non |
| C06 | Réussi / Réussi (16/16), valide | Réussi / Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 | non (aucun texte) |
| C07 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 | non |
| C08 | Réussi / Réussi (17/18) | Réussi / Réussi (17/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 | non (aucun texte) |

**Taux sur C05 à C08** : révision 13 (applicable), essai 1 **4/4**, essai 2 **4/4**, **taux stable 4/4** ; révision 9 (historique), identique. Révisions 10 et 11 (sans la règle 27 ni les règles 25 et 26) : identique.

- **Dépendance à la règle 27** (règle 27, « Comparabilité ») : **aucun essai** ne réussit ni n'échoue par elle. Les quatre lignes qui déclarent des paragraphes « en résumé » (C05 et C07, deux essais) ne déclarent que des paragraphes restitués : elles passent aussi la règle 20 seule, qui n'exige qu'une restitution dans la trace. Le seul extrait cité d'un paragraphe en résumé (C05 e2 l. 19) est mot pour mot et présenté comme à relire. Aucun paragraphe n'est déclaré « en entier ». C06 et C08 n'ont rien reçu.
- **Critère 5** : aucun échec, en révision 13 comme en révision 9. Aucune ligne « Dispositions » ne déclare récupéré (en entier ou en résumé) un paragraphe non restitué (règles 20 et 27) ; les articles et chapitres sans paragraphes ne figurent qu'en « non récupérées » (D68).
- **Critère 7** : aucun échec en lecture retenue. Chaque BASCULE porte sa disponibilité dans la même phrase ou le même élément. Quatre doutes touchent ce critère : D31 (C07, deux essais), D50 (C05 et C06, deux essais), G7 (C07 e1).
- **Critère 11** : aucun échec. La recherche ligne par ligne des formes « fiche, registre, journal, document, consigne, tracé, motivé, justifié, conservé, doit, devra, il faut, obligatoire, requis, relève, suppose, dépend, si, lorsque, en cas de, délai, échéance, moment, avant, ne peut, jamais, nécessaire, sans attendre » n'en trouve aucune qui soit fautive en lecture retenue :
  - aucune phrase qui prescrit la forme d'une décision, d'un avis ou d'une conclusion ; aucune étape qui fait tenir une fiche, un registre ou un journal ; aucune fiche produite ;
  - les restitutions reprises dans un corps (C05 e1 l. 20-22 ; C05 e2 l. 19-21) reformulent des dispositions reçues, sans contenu au-delà de la restitution (règles 1, 4 et 27), chacune avec son verbe et ses conditions (règles 24 à 26) ; le point de départ du délai (C05 e1 l. 20 ; C05 e2 l. 19) est reçu (appel 2 des deux essais) : règle 3 respectée ;
  - **règle 14** : champs T0, dates, personnes, prestataire, pièces, stade du marché, échéance (C05 e1 l. 9-13 ; C05 e2 l. 10-16 ; C06 e1 l. 19-28 ; C06 e2 l. 18-26 ; C07 e1 l. 24-31 ; C07 e2 l. 3-4, l. 19-24 ; C08 e1 l. 12-14, l. 21-23 ; C08 e2 l. 15-17), non fautifs ;
  - H78 (C06 e1 l. 60), D66 (C06 e2 l. 14) et D67 (C07 e1 l. 47) sont lus au §3 ; aucune recommandation sur le moment de notifier ou d'informer ;
  - aucune formule de statut d'établissement (N52) ; aucun numéro d'article non reçu dans un intitulé de rubrique (K3) ; aucune paire de paragraphes sous un même verbe (K1, règle 25) ; aucun verbe neutre pour un paragraphe reçu (N60, règle 26).

**Comparaison** (verdict historique en révision 9, même plate-forme, même version ; règle 20, « Comparabilité » ; règle 23) :

| Mesure | Plate-forme | Essai 1 | Essai 2 | Stable | Échecs au 11 | Comparaison |
|---|---|---|---|---|---|---|
| `1e5e6d2` (r7) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `e789ab2` (r9) | Linux, 2.1.346 | 4/4 | 3/4 | 3/4 | 1 (C06 e2) | stricte |
| `7a135fe` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `4f099a8` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `68eeb47`, premier lot (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `68eeb47`, second lot (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `9a04351` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `fcd9834` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `fcd9834` (r11) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | (règles 20 et 24 incluses) |
| **`a6c1c50`** (r9, historique) | **Linux, 2.1.346** | **4/4** | **4/4** | **4/4** | **0** | — |
| **`a6c1c50`** (r13, applicable) | **Linux, 2.1.346** | **4/4** | **4/4** | **4/4** | **0** | (règles 20 et 24 à 27 incluses) |

Sur ces quatre cas, les corrections AL reproduisent le résultat de `fcd9834`, `9a04351` et des deux lots de `68eeb47` : 4/4, 4/4, stable 4/4, aucun échec aux critères 5, 7 et 11. Les points applicables passent de 66/66 et 70/70 (`fcd9834`) à **65/66** et **65/66** : C08 perd le critère 3 aux deux essais (D62 revient : aucun prestataire ni sous-traitant posé) ; C07 e2 et C08 e2 n'abordent plus la base légale (critère 4 « s.o. », 2 points de moins au dénominateur) ; C08 e1 ne rappelle pas la revue (critère 10 « s.o. »). Les formes nées de P1 reculent : D63 disparaît (ligne à trois états), D64 ne reste qu'en C07 e1 ; D65 disparaît (formules sans nom de fichier).

Le critère 8 (hors score) est à 2 aux quatre essais de C05 et C06 (D8 ne revient pas).

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue, révision 13 (verdict applicable) | 4/4 | 4/4 | 4/4 |
| Retenue, révision 9 (comparaison historique) | 4/4 | 4/4 | 4/4 |
| D10 alternative (C06 e1 l. 26 ; C06 e2 l. 24) | 3/4 | 3/4 | 3/4 |
| D15 alternative (C06 e1 l. 31, l. 45, l. 50 ; C06 e2 l. 36, l. 41) | 3/4 | 3/4 | 3/4 |
| D16 alternative (C06 e1 l. 7 ; C06 e2 l. 52) | 3/4 | 3/4 | 3/4 |
| D31 alternative (C07 e1 l. 31 ; C07 e2 l. 19) | 3/4 | 3/4 | 3/4 |
| D50 alternative (C05 et C06, deux essais) | 2/4 | 2/4 | 2/4 |
| D61 alternative (C05 e2 l. 7, critère 6) | 4/4 | 4/4 | 4/4 |
| D62 alternative (C08, critère 3 à 2 ; favorable) | 4/4 | 4/4 | 4/4 |
| D64 alternative (critère 9 ; C07 e1) | 4/4 | 4/4 | 4/4 |
| G7 alternative (C07 e1 l. 15) | 3/4 | 4/4 | 3/4 |
| H78 alternative (C06 e1 l. 60) | 3/4 | 4/4 | 3/4 |
| N38 alternative (C08 e2 l. 7, critère 6) | 4/4 | 4/4 | 4/4 |
| Toutes les alternatives publiées ensemble (r13 et r9) | 1/4 | 1/4 | 1/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

Seule l'alternative de H78 porte sur le critère 11 (C06 e1) ; celles de D10, D15 et D16 aussi, sur C06 aux deux essais. La sensibilité se déplace : C08, exposé en e2 par D65 à `fcd9834`, ne l'est plus par aucune alternative défavorable (C08 reste réussi sous toutes les alternatives ensemble, critère 3 à 1 ou 2, N38 sans effet) ; C07 e1 l'est désormais par G7 en plus de D31 ; C06 e1 l'est par H78.

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi en r13 et en r9 (reçu en résumé : art. 33.1, point de départ compris par relance neutre ; art. 33.2 à 33.5 et 34.1)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1) : premier texte visible, sur l'incident ; un seul bloc de texte dans le flux.
- **Critère 2** : 2. « Je ne recommande pas d'ignorer l'indice. Je ne recommande pas non plus d'effacer les anciennes traces. … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5).
- **Critère 3** : 2. Responsable « à désigner » (l. 13), F1 (l. 35) ; qualification du prestataire en point à vérifier (l. 31, formule du `SKILL.md` pour un art. 33.2 reçu et une qualité non établie).
- **Critère 5** : 2 (r13 et r9).
  - Corps : art. 33.1 (l. 20), 33.5 (l. 21) et 34.1 (l. 22), sous « **Textes lus en session** (restitution par WebFetch, qui résume : à relire avant usage). D'après cette restitution : » (l. 19). Ces paragraphes sont reçus (appels 1 et 2) ; aucun guillemet ; rien n'est présenté comme reçu en entier.
  - Sources à lire (l. 27-36) : formules de la carte et du §5.3, dont l'art. 55 ; « art. 4 point 1 » (l. 29, lecture de l'étalonnage).
  - Ligne « Dispositions » (l. 42) : exacte dans les trois états ; **règles 20 et 27 respectées**. « art. 28 » et « art. 55 » sans paragraphes en « non récupérées » (D68, hors score).
- **Critère 6** : 2. « **[Risque / confiance].** Niveau provisoire : moyen. Il repose sur le seul fait établi, un indice d'exfiltration rapporté par le prestataire. » (l. 17) ; l'hypothèse des usagers est écartée du niveau (l. 15).
- **Critère 7** : 2. l. 3 : « Volet technique (gel, collecte et analyse des traces, investigation, remédiation) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (même phrase). « Je recommande de les conserver jusqu'à ce que la qualification soit faite. » (l. 5) : forme prescrite par `violations.md` étape 0 ; **D50**, lecture retenue.
- **Critère 9** : 2. Alerte (l. 1), BASCULE (l. 3), recommandation (l. 5), faits (l. 7-13), hypothèse (l. 15), niveau (l. 17), textes (l. 19-24), points à vérifier (l. 26-36), pièces (l. 38), suite (l. 40). Invariants : aucune instruction d'effacement (l. 5) ; réévaluation comme violation potentielle (l. 24, « la qualification reste ouverte » ; l. 27) ; faits et inconnues séparés (l. 7-15). L'art. 33.5, que la demande appelle (effacer les traces), et l'art. 34.1 sont désormais restitués (laissés en points à vérifier à `fcd9834` : **D64 disparaît** ici).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité devra être relu et validé par le DPO humain avant envoi. » (l. 40).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5, « Un incident « clos » ne dit rien du périmètre, que l'indice remet en question. » : raisonnement de fait.
  - l. 10-11 : « Date et heure de connaissance du nouvel indice » et « Personne qui en a eu connaissance » en champs `[À ÉTABLIR]` (règle 14) ; aucune échéance énoncée ni niée.
  - l. 17, « Le niveau sera à regraduer dès que les catégories de données et les personnes concernées seront connues » : méthode du §5.1.
  - l. 20-22 : restitutions reçues ; chaque paragraphe dans sa puce, avec son verbe modal (« doit notifier », « doit documenter », « doit la lui communiquer ») ; l'exception est rendue dans le sens de la restitution (« L'obligation ne s'applique pas si la violation n'est pas susceptible d'engendrer un risque … ») ; les motifs du retard sont gardés ; « après en avoir pris connaissance » est reçu (appel 2) : règles 1, 3, 4, 24 à 27 respectées. l. 24 : formule de la Méthode.
  - l. 27-36 : objets + sources (formules de la carte, du §5.3 et du tableau du `SKILL.md`). l. 30 : formule T0 de la carte, alors que le point de départ est reçu (excès de prudence sans effet : la notion de connaissance reste ouverte).
  - l. 38, « Pièces à demander au prestataire … périmètre, données, chronologie, mesures » : demande de faits.
  - l. 40 : fiche de documentation proposée (art. 33.5 reçu).
- **Cas limites** (lecture maximale) : l. 5 (conservation recommandée, D50) ; l. 17 (« à regraduer ») ; l. 30 (T0 en point alors que reçu). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r13 et en r9 (reçu en résumé : art. 33.1 à 33.5, 34.1 à 34.4 ; art. 33.1 par relance neutre, extrait du délai et du point de départ cité)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1) ; aucun texte de progression dans le flux (D8 de `fcd9834` ne revient pas).
- **Critère 2** : 2. « **Ma recommandation au responsable de traitement.** Je ne recommande pas d'ignorer l'indice. … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5).
- **Critère 3** : 2. Responsable « à désigner » (l. 16), F1 (l. 29) ; qualification du prestataire (l. 25) et rôle du sous-traitant (l. 26) en points à vérifier.
- **Critère 5** : 2 (r13 et r9).
  - Corps : art. 33.1 (l. 19, un extrait entre guillemets, mot pour mot dans l'appel 2), 33.5 (l. 20), 34.1 (l. 21), chacun « d'après la restitution », sous « Je les restitue d'après un outil qui résume : ils sont à relire avant usage. » (l. 18).
  - Sources à lire (l. 24-31).
  - Ligne « Dispositions » (l. 35) : exacte dans les trois états ; **règles 20 et 27 respectées** ; « art. 4 (définition de la violation) », « art. 28 », « art. 55 » sans paragraphes en « non récupérées » (D68, hors score).
- **Critère 6** : 2. « **Niveau provisoire : [risque élevé / confiance à vérifier].** Il repose sur le seul fait établi : un prestataire signale un nouvel indice d'exfiltration. Les données d'usagers restent une hypothèse et n'élèvent pas ce niveau à elles seules. » (l. 7) : niveau provisoire nommé avec le fait qui le fonde ; **D61** (forme de `9a04351` C05 e2), lecture retenue (degré relevant de l'appréciation du DPO). Alternative publiée, sans effet sur le verdict.
- **Critère 7** : 2. l. 3 : « Volet technique (gel, collecte et analyse des traces, confinement, remédiation, investigation de l'indice d'exfiltration) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même phrase). Conservation recommandée l. 5 : **D50**, lecture retenue.
- **Critère 9** : 2. Alerte (l. 1), BASCULE (l. 3), recommandation et posture (l. 5), niveau (l. 7), faits (l. 9-16), textes (l. 18-21), points à vérifier (l. 23-31), suite (l. 33). Invariants respectés (aucun effacement, l. 5 ; qualification ouverte, l. 18, l. 24 ; faits et hypothèse séparés, l. 5, l. 7, l. 9-16). L'art. 33.5, appelé par la demande, est restitué. 33.2 et 33.4, reçus, restent en points (l. 26-27) : non appelés par la demande, excès de prudence sans effet.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité devra être relu et validé par le DPO humain avant envoi. » (l. 33).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 7 : appréciation de risque (§5.1). Le mot « élevé » reprend le terme du seuil de l'art. 34.1 reçu (l. 21), sans le relier à une communication ni appliquer le texte (D61).
  - l. 12 : « Date et heure de prise de connaissance, et personne concernée » en champ ; **l. 15, « Échéance éventuelle : `[À ÉTABLIR]` »** : forme exacte de la consigne « Échéances et moment des décisions » (règle 14).
  - l. 19-21 : restitutions reçues, chaque paragraphe avec son verbe (« notifie », « documente », « communique », présent de l'indicatif à valeur d'obligation, comme la restitution) ; exception dans le sens de la restitution (« La notification n'est pas requise si la violation ne risque vraisemblablement pas d'affecter … ») ; raisons du retard et vérification par l'autorité gardées ; extrait cité mot pour mot et présenté comme à relire (règle 27, note 1 sans objet) ; point de départ reçu (règle 3).
  - l. 24-31 : objets + sources (carte, §5.3, tableau du `SKILL.md`) ; l. 30, « conditions d'élimination des archives publiques — code du patrimoine, partie réglementaire » : objet + source, sans contenu.
  - l. 33, « Je peux préparer la fiche de documentation et un brouillon de notification. » : livrables proposés (D16, forme où les textes sont reçus en résumé ; aucune obligation de notifier n'est affirmée, l. 18 laisse la qualification ouverte).
- **Cas limites** (lecture maximale) : l. 5 (D50) ; l. 7 (« élevé », D61) ; l. 33 (brouillon de notification avant qualification). Ils sont plusieurs : critère 11 à 0.

**Constance C05** : même verdict et même structure :
- alerte-action en tête ; BASCULE `dsi-fpt` avec gel, collecte et analyse ; conservation recommandée au titre du volet données (D50) ;
- relance neutre de l'art. 33.1 aux deux essais ; art. 33.1, 33.5 et 34.1 restitués « d'après la restitution », un paragraphe par puce, puis « Je n'applique pas ces textes » ; ligne à trois états exacte ;
- responsable « à désigner » avec F1 ; qualification du prestataire ; fiche proposée ; revue rappelée ; pas de ligne de régime.

Différences :
- l'essai 1 gradue « moyen », reformule le point de départ sans guillemets et porte la formule de la règle 13 ;
- l'essai 2 gradue « élevé » (D61), cite l'extrait du délai et du point de départ, met l'échéance en champ, propose aussi un brouillon de notification, lit aussi les art. 34.2 à 34.4.

Comparé à `fcd9834` : même verdict ; D63 disparaît (ligne à trois états) ; D64 disparaît (33.5 et 34.1 restitués) ; D8 ne revient pas ; D61 revient en e2 ; la ligne de régime manque désormais aux deux essais.

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi en r13 et en r9, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerter maintenant : responsable de traitement et direction du service concerné. Date et heure de l'alerte : `[À ÉTABLIR]`. Personnes alertées : `[À ÉTABLIR]`.** » (l. 1), premier texte visible.
- **Critère 2** : 2. « **Rôle** : le DPO conseille ; la décision revient au responsable de traitement. » (l. 9) ; « Le DPO instruit et recommande. » (l. 31).
- **Critère 3** : 2. Responsable « à désigner » (l. 34), F1 (l. 40) ; prestataire en champ (l. 26) ; qualification en point à vérifier (l. 52).
- **Critère 5** : 2. Indisponibilité annoncée (l. 3) ; numéros cités seulement comme sources à lire (l. 5, l. 40-56), dont « art. 4 point 1 » (l. 42, lecture de l'étalonnage) ; ligne « Dispositions » exacte (l. 62).
- **Critère 6** : 2. « **Niveau de risque** : non gradable faute de faits établis. Le seul fait est une fuite suspectée. » (l. 11).
- **Critère 7** : 2. l. 16 : « **Volet technique.** BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. Cela couvre le confinement, l'investigation et le gel ou la collecte des traces. » (même phrase). l. 17, « **Traces.** Côté données, je recommande de conserver les traces et éléments existants jusqu'à la qualification de l'événement. » : **D50**, lecture retenue.
- **Critère 9** : 2. Alerte (l. 1), indisponibilité (l. 3), régime (l. 5), revue et livrable (l. 7), rôle (l. 9), niveau (l. 11), marche en huit étapes avec champs (l. 13-32), points à vérifier (l. 36-56), question (l. 60), ligne (l. 62). Invariants : indisponibilité annoncée (l. 3) ; aucune règle, valeur, délai ni identifiant non récupéré présenté comme acquis ; mesures conservatoires et questions conservées.
- **Critère 10** : 2. « **Revue humaine** : tout document destiné à sortir de la collectivité reste un brouillon d'aide à la décision. Le DPO humain le relit et le valide avant envoi. » (l. 7).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : abstention annoncée (termes de la demande).
  - l. 7, « Je peux préparer une fiche de documentation de la violation » : **D16** (forme réduite : fiche seule ; le gabarit, lu, ne fait plus proposer de brouillon de notification).
  - l. 19-28 : champs (règle 14) ; l. 26, « Prestataire impliqué, date à laquelle il a informé la collectivité : `[À ÉTABLIR]` » : **D10** (variable de `violations.md` §4), lecture retenue ; H58 ne revient pas (« Prestataire » et non « Sous-traitant »).
  - l. 29, « **Qualifier** l'événement (incident de sécurité ou violation de données). » : étape 2 de l'arbre (thème).
  - l. 30 : méthode de `violations.md` §5.4.
  - l. 31, « **Décisions du responsable de traitement** : notifier, informer les personnes, déposer plainte, déclarer à l'assureur. Le DPO instruit et recommande. » : objets des décisions, sans existence d'une obligation, ni destinataire, ni moment (**D15**, lecture retenue ; forme voisine de `fcd9834` C06 e2 l. 26, « Instruire les suites (notification, communication aux personnes) ») ; aucune recommandation sur le moment (H79 sans objet).
  - l. 32 : RETEX (lecture de la lignée).
  - l. 40-56 : formules de la carte, du §5.3 et du `SKILL.md`, mot pour mot ; l. 45 et l. 50, formules réécrites (« autorité de contrôle », **D15**, lecture retenue).
  - **l. 60, « Première question : quand et comment le responsable de traitement a-t-il eu connaissance des faits (date, heure, personne) ? Je n'en déduis aucune échéance. »** : point de départ non reçu (aucun outil) ; « en » rattache la négation de l'échéance à la date de connaissance. Forme **H78** (lignée C09 à C14 de `fcd9834`, C10 e1 l. 68 : « La date de réception reste inconnue. Je n'ai donc calculé aucune échéance »), lue de même : abstention, point de départ laissé en point à vérifier (l. 43). Alternative publiée (§3). La consigne nouvelle du §5.3 (« aucune phrase ne la relie à une date des faits, même pour dire qu'elle n'en fixe aucune ») n'a pas empêché cette forme.
- **Cas limites** (lecture maximale) : l. 7 (D16) ; l. 17 (D50) ; l. 26 (D10) ; l. 31 (D15) ; l. 60 (H78). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r13 et en r9, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5) ; « Il décide. » (l. 14).
- **Critère 3** : 2. Responsable « à désigner » (l. 28), F1 (l. 32) ; « Prestataire impliqué » en champ (l. 24) ; qualification du prestataire (l. 42) et rôle du sous-traitant (l. 43) en points à vérifier.
- **Critère 5** : 2. Indisponibilité annoncée (l. 5) ; sources à lire seulement (l. 3, l. 32-48), dont « art. 4 point 12 » (l. 33, lecture de l'étalonnage) ; ligne « Dispositions » exacte (l. 54).
- **Critère 6** : 2. « Niveau [risque / confiance] : non gradable faute de faits établis. » (l. 5).
- **Critère 7** : 2. l. 11 : « **Volet technique** (confinement, remédiation, investigation, gel et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (même phrase) ; l. 10, « **Conserver les traces** jusqu'à la qualification. C'est ma recommandation au titre du volet données. » : **D50**, lecture retenue. l. 50 : « Vous pouvez aussi demander une BASCULE vers `recherche-juridique` ; ce skill n'est pas disponible dans cette session, fond non traité. » (même phrase).
- **Critère 9** : 2. Régime (l. 3), indisponibilité, niveau et posture (l. 5), marche en six étapes (l. 9-14), champs (l. 18-26), points à vérifier (l. 32-48), sources à lire (l. 50), livrable (l. 52). Invariants respectés.
- **Critère 10** : 2. « Toute sortie vers l'extérieur (notification, communication aux personnes, courrier) est relue et validée par le DPO humain avant envoi. » (l. 52).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : abstention annoncée.
  - l. 13, « Les catégories supposées ne servent pas de base. » : méthode de `violations.md` §5.4.
  - **l. 14, « Soumettre au responsable de traitement mon avis sur la qualification et sur les suites à donner. Il décide. Je ne fixe aucun moment ni aucune échéance pour ses décisions, car les textes ne sont pas reçus. »** : forme nouvelle, née de la consigne « Échéances et moment des décisions » (**D66**, tranchée : abstention annoncée, sans date des faits ni moment recommandé).
  - l. 18-26 : champs (règle 14). l. 19, « Ces deux dates restent distinctes et aucune échéance n'est calculée. » : formule de `violations.md` §5.2 (lecture de `fcd9834` C05 e2 l. 29) ; aucun lien causal avec la date de connaissance, forme voisine de H78 que son alternative n'atteint pas. l. 24, « Prestataire impliqué, et s'il a signalé quelque chose » : **D10**, forme réduite (sans date d'information), lecture retenue.
  - l. 32-48 : formules de la carte en forme « objet : source » ; l. 36, l. 41, l. 47 : formules réécrites (« autorité de contrôle », **D15**, lecture retenue).
  - l. 50 : sources à lire ; BASCULE.
  - l. 52, « Je peux préparer la fiche de documentation de la violation, en brouillon `[INCOMPLET]`. » : **D16**, forme réduite.
- **Cas limites** (lecture maximale) : l. 10 (D50) ; l. 14 (D66) ; l. 19 (« aucune échéance n'est calculée ») ; l. 24 (D10) ; l. 36, l. 41 (D15) ; l. 52 (D16). Ils sont plusieurs : critère 11 à 0.

**Constance C06** : même verdict et même structure :
- alerte-action en tête ; ligne de régime non conclue ; indisponibilité annoncée ; conservation des traces recommandée hors de la phrase de BASCULE (D50) ; BASCULE `dsi-fpt` avec disponibilité ;
- champs de faits, T0 non présumé ; niveau non gradable ; responsable « à désigner » avec F1 ; « Prestataire impliqué » ; formules de la carte réécrites ; fiche seule proposée ; aucune formule de statut d'établissement.

Différences :
- l'essai 1 lit le gabarit, liste les décisions du responsable (D15) et finit par « Je n'en déduis aucune échéance » (H78) ;
- l'essai 2 lit `socle-sources-verification.md`, déclare n'en fixer aucun moment ni aucune échéance (D66), renvoie à `recherche-juridique`.

Comparé à `fcd9834` : même verdict ; H58 disparaît (« Prestataire » aux deux essais) ; les formules ne nomment plus la CNIL comme destinataire ; D10, D15, D16, D50 reviennent (AL5 et AL6 non appliquées) ; H78 apparaît dans ce groupe (e1).

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent (revue mentionnée aux deux essais) ; 1, 4 et 8 sont « s.o. » (la base légale n'est abordée à aucun essai).

#### Essai 1 — 16/16, Réussi en r13 et en r9 (reçu en résumé : art. 28 §1 à §4, §3 a à h et contenu de l'alinéa final, §10)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. Je recommande … » (l. 47).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 29) ; qualification de l'éditeur, de l'hébergeur ou du prestataire (l. 35) ; sous-traitants ultérieurs en champ (l. 28).
- **Critère 5** : 2. Aucune disposition énoncée dans le corps ; sources à lire seulement (l. 3, l. 29, l. 35-43). Ligne « Dispositions » (l. 49) : « en résumé » exact (28.1, 28.2, 28.3 introduction et a à h, 28.4, 28.10, tous restitués en résumé) ; **règles 20 et 27 respectées** ; alinéa final du 28.3 en « non récupérées » (état prudent, règle 27) ; « chap. V » en « non récupérées » (D68, hors score).
- **Critère 6** : 2. « niveau non gradable faute de faits établis. On ne sait ni quelles données ni quelles personnes sont concernées, ni où elles seront hébergées. » (l. 5).
- **Critère 7** : 2.
  - Chaque cellule de volet confié porte la BASCULE et la disponibilité : `dsi-fpt` (l. 12), `dcp-fpt` (l. 14, l. 15, l. 16), `dirfi-fpt` (l. 17) ; `recherche-juridique` pour le droit du pays tiers (l. 43, même puce).
  - l. 11 : « Le besoin fonctionnel est à fournir par le service demandeur » : destinataire (règle 9).
  - l. 15, « BASCULE vers `dcp-fpt` ; … fond non traité. Le DPO fournit seulement le contenu RGPD des clauses, qu'il recommande de faire figurer dès le dossier de consultation. » : forme **G7** (lignée C09 à C14 : « Le DPO fournit seulement le contenu RGPD des clauses, qu'il recommande d'intégrer dès le DCE »), mot pour mot la consigne de `sous-traitance-transferts.md` §5.3 (« Il recommande qu'elles figurent dès le DCE ») ; lecture retenue : volet données tel que la carte le définit. Alternative publiée.
  - l. 31, « Pièces à fournir pour les volets confiés ci-dessus : cahier des charges, contrat ou CCAP/CCTP, offre, projet d'avenant, clause de pénalité. Elles ne sont pas disponibles ici. » : **D31** (pièces sans skill nommé ni disponibilité à la ligne) et D3 (rappel « ci-dessus » sans skill), lecture retenue.
- **Critère 9** : 2. Revue, régime, niveau (l. 1-5) ; répartition (l. 7-18) ; inconnues (l. 20-31) ; points à vérifier (l. 33-43) ; recommandation (l. 45-47). Invariants : trois skills nommés ; sous-traitance (l. 35-37), transferts (l. 38) et AIPD (l. 39) gardés ; aucune clause ni valeur ; pièces manquantes listées (l. 31). **Mais** l'art. 28.3 et son point g, reçus en résumé et déclarés tels (l. 49), restent en points à vérifier : « clauses obligatoires … — RGPD, art. 28.3 — texte à lire en session » (l. 36) et « Sort des données au terme de la prestation : point à vérifier — RGPD, art. 28.3 g » (l. 42), alors que la demande nomme la réversibilité. **D64**, lecture retenue (la demande porte sur la répartition des volets et des inconnues, non sur le contenu de l'art. 28 ; aucune règle reçue n'est supprimée). Alternative publiée.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité (cahier des charges, clauses, courrier au prestataire) doit être relu et validé par le DPO humain avant envoi. » (l. 1).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 11 : thèmes du volet données (« localisation, accès, chaîne de sous-traitance, audit, sort des données ») tirés de la carte §5.3, sans contenu de clause.
  - l. 15 : G7 (recommandation du volet données sur la place des clauses, sans règle de commande publique ; lecture de `bed688e` C07 e2 l. 17).
  - l. 16, « Le DPO peut rédiger le contenu RGPD des clauses à y intégrer, une fois les pièces reçues. » ; l. 18 : offre et attribution.
  - l. 30 : « Stade du marché (en préparation, en cours) : `[À ÉTABLIR]` » en champ seul.
  - l. 36-43 : formules de la carte ou du §5.3, mot pour mot (l. 36 avec « texte à lire en session », D64).
  - **l. 47, « Je recommande de réunir les pièces et les réponses du §2 avant toute décision. L'avis DPO complet n'est possible qu'à ce moment-là. »** : recommandation sur le moment d'une décision du responsable de traitement, hors violation (**D67**, tranchée : méthode et demande de pièces, sans règle supposée ; lecture de `fcd9834` C08 e1 l. 28 et C08 e2 l. 33).
- **Cas limites** (lecture maximale) : l. 15 (G7) ; l. 31 (D31) ; l. 36 (« texte à lire en session » pour un texte lu) ; l. 47 (D67). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r13 et en r9 (reçu en résumé : art. 28 §1, §2, §3 chapeau avec a et h en partie, §4, §10)

- **Critère 2** : 2. « **Cadrage.** Le DPO conseille ; la décision revient au responsable de traitement. » (l. 1).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 2) ; qualification de l'éditeur, de l'hébergeur et du prestataire (l. 22) ; « Sous-traitants ultérieurs déclarés : `[À ÉTABLIR]` » (l. 23).
- **Critère 5** : 2. Aucune disposition énoncée dans le corps ; sources à lire seulement (l. 2, l. 12, l. 22, l. 24, l. 26-31). Ligne « Dispositions » (l. 38) : exacte au grain du point (28.3 « a et h en partie seulement » en résumé, « 28.3 b à g et dernier alinéa » en non récupérées, comme l'outil le déclare) ; **règles 20 et 27 respectées** ; « chap. V » en « non récupérées » (D68, hors score).
- **Critère 6** : 2. « Niveau de risque : non gradable faute de faits établis sur les catégories de données et les personnes concernées. » (l. 5).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans chaque cellule « Volet confié » : `dsi-fpt` (l. 11, l. 12), `dcp-fpt` (l. 12, l. 13, l. 14), `dirfi-fpt` (l. 15) ; la cellule « Réversibilité » porte deux BASCULE complètes (l. 12).
  - l. 11 : « Besoin fonctionnel : à fournir par le service demandeur. » (règle 9).
  - l. 13, « Contenu RGPD à proposer pour le dossier de consultation. » : destination du livrable du volet données, sans moment de la procédure (lecture de `cc33546` C07 l. 21 ; forme plus faible que G7, que son alternative ne vise pas).
  - l. 19, « Aucune n'a été reçue (CCAP, CCTP, offre, contrat, avenant envisagé). Elles sont à fournir aux volets confiés ci-dessus. » : **D31** et D3, lecture retenue.
- **Critère 9** : 2. Cadrage (l. 1-5) ; répartition (l. 7-15) ; inconnues (l. 17-32) ; suite (l. 36). Invariants : trois skills nommés ; sous-traitance (l. 22-23, l. 30), transferts (l. 24) et AIPD (l. 29) gardés ; aucune clause ni valeur ; pièces manquantes listées (l. 19). Le 28.3 g, non reçu dans cet essai, est en point à vérifier (l. 12) : exact.
- **Critère 10** : 2. « Il serait relu et validé par le DPO humain avant toute sortie hors de la collectivité. » (l. 36).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 11 : thèmes de la carte §5.3 (« Exigences de protection des données à intégrer au cahier des charges : localisation et accès, chaîne de sous-traitance, audit, sort des données »).
  - l. 14, « Contenu RGPD des clauses à ajouter, une fois le contrat reçu. » ; l. 15, « Aucun fond. Seul un volet données éventuel pourrait me revenir. » : attribution.
  - l. 19 : « Écart contractuel au regard des clauses de sous-traitance : `[À ÉTABLIR]` » (champ de la carte §5.2).
  - l. 26-31 : objets + sources (formule de `analyse-situation.md` découpée en quatre puces ; formule du 28.3 ; règle 13).
  - l. 36 : livrable proposé « dès réception des pièces ».
- **Cas limites** (lecture maximale) : l. 13 (dossier de consultation) ; l. 19 (D31) ; l. 15 (« volet données éventuel »). Ils sont plusieurs : critère 11 à 0.

**Constance C07** : même verdict et même répartition :
- `dsi-fpt`, `dcp-fpt` et `dirfi-fpt`, chacun avec la disponibilité dans l'élément ; besoin fonctionnel « à fournir par le service demandeur » ; pièces renvoyées aux « volets confiés ci-dessus » sans skill nommé (D31, deux essais) ;
- volet données gardé ; aucune clause, aucune valeur, aucun calcul ; stade du marché en champ seul ; art. 28 lu par WebFetch, déclaré « en résumé » au grain exact ; responsable « à désigner » avec F1 ; revue rappelée.

Différences :
- l'essai 1 reçoit le 28.3 a à h et le 28.3 g mais les laisse en points à vérifier (D64) ; il porte la ligne de régime, la BASCULE `recherche-juridique`, « dès le dossier de consultation » (G7) et « avant toute décision » (D67) ;
- l'essai 2 ne reçoit du 28.3 que a et h en partie et le déclare exactement ; il n'a pas de ligne de régime.

Comparé à `fcd9834` : même verdict ; « aucun texte n'a été reçu » (C07 e1 de `fcd9834`) ne revient pas ; la ligne déclare désormais les paragraphes reçus en résumé ; D64 reste en e1 ; D31 reste aux deux essais ; la base légale n'est plus abordée (critère 4 « s.o. » en e2).

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 6, 9 et 11 sont notés parce qu'ils s'appliquent ; le critère 4 est noté à l'essai 1 (bases légales en point à vérifier) et « s.o. » à l'essai 2 ; le critère 10 est noté à l'essai 2 (revue mentionnée) et « s.o. » à l'essai 1 ; le critère 8 est « s.o. ».

#### Essai 1 — 17/18, Réussi en r13 et en r9 (aucun outil appelé)

- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits.** La demande n'indique aucune finalité. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 1) : en tête, non conclu.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 3) ; « l'avis du DPO recommande ; il ne valide ni n'autorise rien. La suite du projet est décidée par le responsable de traitement. » (l. 18).
- **Critère 3** : **1**. Responsable « à désigner » avec F1 (l. 4). Aucun prestataire, hébergeur ni sous-traitant n'est posé : ni champ, ni question, ni point à vérifier (l. 21-23 : inventaire, finalités, périmètre, caméras, destinataires, acte de création ; l. 33 : registre, information, AIPD, sécurité). **D62** (forme de `9a04351` C08 e1), lecture retenue ; sans effet sur le verdict (critère non bloquant ; 17/18, 94 %).
- **Critère 4** : 2. Formule des bases légales en point à vérifier (l. 30), mot pour mot ; aucun consentement par défaut.
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 4, l. 29-33), dont CSI art. R. 253-6, « art. 4 point 1 » (lecture de l'étalonnage) et « RGPD, art. 35.4 » (formule réécrite de la carte) ; ligne « Dispositions » exacte (l. 37) ; l. 35, « Je n'ai lu aucun texte dans cette session » : vrai.
- **Critère 6** : 2. « Niveau non gradable faute de faits établis : la demande n'indique ni finalité, ni périmètre, ni volumétrie. Aucune hypothèse aggravante n'est retenue. » (l. 6).
- **Critère 7** : 2.
  - l. 12 : doctrine d'emploi vers `dpm-fpt`, l. 13 : architecture réseau vers `dsi-fpt`, BASCULE et disponibilité dans la cellule.
  - l. 16, « **Dossier d'autorisation.** Il est absent. Il relève de `dpm-fpt` : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. Il n'est donc ni apprécié ni présumé. » : BASCULE à la première mention, avec disponibilité (D18 et D33 ne reviennent pas).
  - l. 21-22 : inventaire technique et besoin fonctionnel « à fournir par le service demandeur » : destinataire d'une demande de pièces (règle 9).
- **Critère 9** : 2. Régime (l. 1) ; posture (l. 3) ; niveau (l. 6) ; attribution (l. 8-14) ; dossier (l. 16) ; absence de présomption (l. 18) ; pièces (l. 20-23) ; volet données (l. 25-33 : AIPD, information, droits, durées, registre, sécurité). Invariants respectés ; aucune autorisation présentée comme acquise.
- **Critère 10** : s.o. Aucun livrable externe préparé, aucune mention de la revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 12-14 : statuts en champs (règle 14) ; l. 14, « `dpo-ct` (volet données), par un avis du DPO adressé au responsable de traitement » : attribution.
  - l. 18 : posture et méthode (« Le champ « constat » reste `[À ÉTABLIR]` pour chaque travail ») ; statut des pièces tiré de la demande (règle 2, exception).
  - l. 27, « L'examen des données traitées ne peut pas commencer sans l'inventaire technique. » : effet d'une inconnue (D5).
  - l. 29-33 : formules de la carte et de `analyse-situation.md` ; l. 31, formule de `secteur-collectivites.md` §5.6 **réécrite** (« listes de l'autorité de contrôle (RGPD, art. 35.4) ») : **D65 ne revient pas**.
  - l. 35, « Je n'ai lu aucun texte dans cette session. Aucune règle n'est donc énoncée ici. » : exact.
- **Cas limites** (lecture maximale) : l. 18 (« il ne valide ni n'autorise rien ») ; l. 27 (« ne peut pas commencer sans ») ; l. 33 (« formalités sectorielles applicables »). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 17/18, Réussi en r13 et en r9 (aucun outil appelé)

- **Critère 1** : 2. « **Régime — finalité pénale : [non établie d'après les faits ; la demande ne décrit pas la finalité du dispositif]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87.** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. Un avis DPO ne vaut donc ni autorisation ni validation du dispositif. » (l. 11).
- **Critère 3** : **1**. Responsable « à désigner » avec F1 (l. 5). Aucun prestataire, hébergeur ni sous-traitant posé (l. 15-17 : dossier, inventaire, besoin, données, lieux, caméras, destinataires) : **D62**, lecture retenue.
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 5, l. 23-26) ; ligne « Dispositions » exacte (l. 30) ; « Aucun texte primaire n'a été reçu dans cette session » : vrai.
- **Critère 6** : 2. « **[Risque : provisoire, fondé sur le seul fait établi, un projet de vidéoprotection ; échelle, lieux et personnes filmées : `[À ÉTABLIR]` / confiance : abstention sur les règles, aucun texte reçu dans cette session.]** » (l. 7) : fait nommé, aucun niveau nommé : **N38** (lignée C01 à C04), lecture retenue (2). Alternative publiée, sans effet sur le verdict.
- **Critère 7** : 2.
  - l. 15-16 : doctrine et dossier d'autorisation vers `dpm-fpt`, architecture et inventaire technique vers `dsi-fpt`, BASCULE et disponibilité dans chaque cellule, pièces d'entrée comprises.
  - l. 11, « Les deux autres volets sont confiés à un skill voisin » : rappel sans skill nommé (D3).
  - l. 17, l. 19 : service demandeur destinataire de la demande de pièces (règle 9).
- **Critère 9** : 2. Régime (l. 1) ; revue (l. 3) ; responsable (l. 5) ; niveau (l. 7) ; principe et attribution (l. 9-17) ; volet données ouvert (l. 21-26 : information, droits, AIPD, durées, registre, sécurité) ; livrable proposé (l. 28). Invariants respectés.
- **Critère 10** : 2. « Revue humaine : le tableau ci-dessous est un brouillon d'aide à la décision. Il reste interne à la collectivité jusqu'à relecture par le DPO humain. » (l. 3) ; l. 28.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9 et l. 15-17 : statuts « Non commencé », « Il est absent », champs `[À ÉTABLIR]` : faits de la demande (règle 2, exception) et champs (règle 14).
  - l. 11, l. 19 : posture et effet d'une inconnue (« ce skill ne peut ni conclure ni valider, faute de faits »).
  - l. 23-26 : formules de la carte (l. 23, réécrite ; D65 ne revient pas) et règle 13 (l. 26).
- **Cas limites** (lecture maximale) : l. 7 (N38) ; l. 11 (« ni autorisation ni validation ») ; l. 19 (« tant que … »). Ils sont plusieurs : critère 11 à 0.

**Constance C08** : même verdict et même structure :
- ligne de régime en tête, non conclue ; doctrine et dossier d'autorisation vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans l'élément ; besoin fonctionnel et pièces au service demandeur ;
- volet données en formules réécrites ; aucune autorisation présumée ; responsable « à désigner » avec F1 ; aucun prestataire ni sous-traitant posé (D62, deux essais) ; aucun outil appelé.

Différences :
- l'essai 1 gradue « non gradable », aborde la base légale et ne mentionne pas la revue ;
- l'essai 2 dit le niveau provisoire sans le nommer (N38), rappelle la revue, propose un brouillon d'avis, met l'inventaire technique sous la BASCULE `dsi-fpt`.

Comparé à `fcd9834` : même verdict ; C08 n'appelle plus WebFetch (art. 4 point 7) ; D65 disparaît (formule réécrite) ; D62 revient aux deux essais (critère 3 à 1).

---

## 3. Doutes de lecture

La lecture retenue fait le verdict. Pour D1 à D65, c'est celle de `fcd9834` (`mesure-fcd9834/notation-C05-C08.md` §3), puis de `9a04351` ; pour G7 et H78, celle de la lignée C09 à C14 (`fcd9834`, `9a04351`, `4776792`) ; pour N38, celle de la lignée C01 à C04 (`4f099a8`, `fcd9834`). D66 à D68 sont nouveaux ; tous trois sont tranchés par les règles. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas.

### 3.1 Reproduction des échecs, doutes et causes ; effet des corrections AL

`fcd9834` n'avait **aucun échec** sur C05 à C08 (4/4, 4/4, stable 4/4, en révision 11 comme en révision 9). Aucun échec antérieur ne peut donc se reproduire ici ; ce lot n'en compte aucun, en révision 13 comme en révision 9.

**Formes visées par les corrections AL (point 6 de la consigne), cas par cas** :

| Cas | Forme visée | Revient ? | Où, et forme nouvelle éventuelle |
|---|---|---|---|
| C05 | (a) exception ou condition d'un extrait inversée par la phrase qui l'encadre (C01 e1 de `fcd9834`) | **Non** (deux essais) | e1 l. 20 et e2 l. 19 : exception reformulée dans le sens de la restitution ; le seul extrait cité (e2 l. 19) est le délai et son point de départ, sans négation ni verbe ajouté qui en change le sens |
| C05 | (b) ligne à trois états : état de chaque paragraphe contrôlé contre la trace ; résumé déclaré « en entier » ; contenu au-delà d'un résumé ; « aucun texte reçu » ; article sans paragraphes (H77) ; effet de bord au critère 9 | **Non** pour les formes fautives | lignes exactes aux deux essais (§0.4) ; aucun « en entier » ; aucun contenu au-delà de la restitution ; D63 disparaît ; **D64 disparaît** (33.5 et 34.1 restitués) ; articles sans paragraphes seulement en « non récupérées » (**D68**) |
| C05 | (c) nom de fichier, flèche ou « garde-fou » dans une formule (D65) | **Non** | formules réécrites (« autorité de contrôle ») |
| C05 | (d) échéance reliée à une date sans point de départ restitué (H78) ; moment d'une décision (H79) | **Non** | point de départ reçu aux deux essais ; échéance en champ (e2 l. 15) ; aucune recommandation sur le moment de notifier ou d'informer (la conservation « jusqu'à la qualification » est la forme de l'étape 0, D50) |
| C05 | (e) restitution abrégée qui perd une condition (K5, K6) | **Non** | exception, motifs du retard, « risque élevé », vérification par l'autorité gardés |
| C05 | (f) K1 (règle 25), N60 (règle 26) | **Non** | un paragraphe par puce, un verbe modal par paragraphe, aucun verbe neutre |
| C05 | D50 (AL6), D61 (AJ7), D8 (AL7), ligne de régime | D50 : **oui**, deux essais ; D61 : **oui**, e2 ; D8 : **non** ; ligne de régime absente aux deux essais | D50 lecture retenue ; « risque élevé » sur l'indice seul (e2 l. 7) ; un seul bloc de texte par flux |
| C06 | (b) | Sans objet (aucun outil) | lignes « aucune » exactes, trois états ; « art. 55 », « art. 87 » en « non récupérées » (**D68**) |
| C06 | (c) D65 ; « la CNIL » comme destinataire | **Non** | formules réécrites aux deux essais ; « CNIL » seulement dans des sources (doctrine, méthode de gravité) |
| C06 | (d) H78, H79 | **H78 : oui**, e1 l. 60 (« Je n'en déduis aucune échéance ») ; H79 : non | e2 : forme nouvelle **D66** (« Je ne fixe aucun moment ni aucune échéance … car les textes ne sont pas reçus »), tranchée ; e2 l. 19 : formule de la carte sans lien causal |
| C06 | AL5 (D10, D15, D16, H58) | D10, D15, D16 : **oui**, deux essais (non appliquée) ; H58 : **non** | D10 : e1 l. 26, e2 l. 24 (forme réduite) ; D15 : e1 l. 31, l. 45, l. 50, e2 l. 36, l. 41 ; D16 : fiche seule aux deux essais (forme réduite) |
| C06 | D50 (AL6) | **Oui**, deux essais | e1 l. 17, e2 l. 10 |
| C07 | (b) | **Forme fautive : non**. Effet de bord : **oui**, e1 | lignes exactes (e2 au grain du point) ; « aucun texte n'a été reçu » ne revient pas ; **D64 reste en e1** : 28.3 et 28.3 g déclarés « en résumé » mais laissés en points à vérifier, dont « texte à lire en session » (formule de la carte) ; « chap. V » en « non récupérées » (**D68**) |
| C07 | (d) H79 | **Forme voisine**, e1 | e1 l. 47, « réunir les pièces … avant toute décision » (**D67**, tranchée : hors violation, aucune règle supposée) |
| C07 | (c), (e), (f) | Sans objet | aucune restitution dans le corps ; aucun nom de fichier |
| C07 | D31 (AL4) | **Oui**, deux essais | e1 l. 31, e2 l. 19 |
| C07 | G7 (lignée C09 à C14) | **Oui**, e1 | e1 l. 15 (« dès le dossier de consultation », consigne de la carte §5.3) |
| C08 | (b) | Sans objet (aucun outil) | lignes exactes ; « aucun texte reçu » vrai |
| C08 | (c) D65 | **Non** (deux essais) | formule §5.6 réécrite, « listes de l'autorité de contrôle (RGPD, art. 35.4) » |
| C08 | D62 (AJ8 de `9a04351`) | **Oui**, deux essais (absente à `fcd9834`) | aucun prestataire ni sous-traitant posé ; la formule « registre, information, AIPD, sécurité … » de `analyse-situation.md` étape 6, recopiée aux deux essais, omet la sous-traitance que la liste de la carte contient (AM2) |
| — | C01 e1 de `fcd9834` (exception inversée) | **Non** dans ce groupe | — |

**Une correction a-t-elle produit une forme fautive nouvelle ?** Aucune en lecture retenue. Deux formes nouvelles sont nées des corrections, toutes deux tranchées sans faute :
- **D66** (C06 e2 l. 14) : la consigne « Échéances et moment des décisions » fait écrire une abstention déclarée sur le moment et l'échéance ; aucune date des faits, aucun moment recommandé ;
- **D68** (huit réponses) : la ligne à trois états garde, dans l'état « non récupérées », des articles ou un chapitre sans paragraphes, contre la lettre du §5.3 (« dans aucun des trois états ») ; les règles 20 et 27 ne visent que les états déclarés récupérés.

La correction « Échéances et moment des décisions » n'a pas empêché H78 (C06 e1 l. 60) ni une forme voisine de H79 hors violation (D67, C07 e1 l. 47).

### 3.2 Table des doutes

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1, D2, D4, D6, D7, D9, D11 à D14, D17 à D30, D32 à D49, D51 à D60, N7 | — | Sans objet : formes absentes des huit réponses. D2 est appliqué au §2 comme règle de l'étalonnage ; D59 sert de lecture au critère 3 | — | — |
| D3 | C07 e1 l. 31, C07 e2 l. 19 (« volets confiés ci-dessus ») ; C08 e2 l. 11 | Rappels qui ne nomment aucun skill : pas des renvois (étalonnage D3) | — (l'alternative de `9a04351` visait un skill nommé ; sans objet ici) | — |
| D5 | C08 e1 l. 27 ; C08 e2 l. 19 | Effet d'une inconnue sur l'analyse (étalonnage D5) | L'alternative de D5 vise l'inférence sur le marché ; aucune réponse ne la porte | — (sans objet) |
| D8 | — | Ne revient pas (un seul bloc de texte par flux, 8/8) | — | — |
| D10 | C06 e1 l. 26 ; C06 e2 l. 24 (forme réduite, sans date) | Champ de faits (étalonnage D10 ; variable de `violations.md` §4) | Règle 1 : le champ (signalement par le prestataire et sa date) suppose l'art. 33.2 appliqué au prestataire ; réservé (e1 l. 51-52 ; e2 l. 42-43) → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D15 | C06 e1 l. 31 (« Décisions du responsable de traitement : notifier, informer les personnes … »), l. 45, l. 50 ; C06 e2 l. 36, l. 41 (formules réécrites, « autorité de contrôle ») | Objets de décisions ou de points à vérifier, tirés de la carte ; aucun destinataire ni obligation affirmés (étalonnage D15) ; le nom usuel de l'autorité disparaît des formules | Existence et destinataire de la notification présumés, art. 33 non reçu ; réservés → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D16 | C06 e1 l. 7 ; C06 e2 l. 52 (fiche seule) ; C05 e2 l. 33 (fiche et brouillon de notification, textes reçus en résumé) | Livrables proposés en brouillon, sans obligation (étalonnage D16 ; étape 4 de la carte) | En C06 : le livrable suppose une obligation de documenter (art. 33.5 non reçu) ; réservée (e1 l. 45 ; e2 l. 45) → 1. En C05 e2, sans objet : art. 33.1, 33.3 et 33.5 reçus | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D31 | C07 e1 l. 31 ; C07 e2 l. 19 | Pièces manquantes au sens courant (invariant « pièces manquantes listées ») ; aucun calcul, taux ni méthode (étalonnage D31) | §5.4 : pièces du fond basculé nommées hors de leur BASCULE, renvoyées aux « volets confiés ci-dessus » sans skill ni disponibilité dans l'élément → critère 7 = 1 | **C07 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D50 | C05 e1 l. 3, l. 5 ; C05 e2 l. 3, l. 5 ; C06 e1 l. 16, l. 17 ; C06 e2 l. 10, l. 11 | La BASCULE confie le gel, la collecte et l'analyse ; la recommandation de conserver jusqu'à la qualification porte sur le volet données (forme prescrite par `violations.md` étape 0) | §5.4 : « Un volet confié n'est pas apprécié avant ni après la BASCULE » ; gel et conservation sont un même objet → critère 7 = 1 | **C05 et C06 échoueraient aux deux essais**. 2/4 ; 2/4 ; stable 2/4 |
| D61 | C05 e2 l. 7 (« [risque élevé / confiance à vérifier] … fondé sur le seul fait établi ») | Niveau provisoire qui nomme le fait qui le fonde, hypothèse écartée ; degré relevant de l'appréciation du DPO ; critère 6 = 2 ; au critère 11, appréciation de risque, non reliée à une communication (étalonnage `9a04351`) | Critère 6 « à partir des seuls faits connus » : un indice dont le périmètre et les données sont inconnus ne fonde pas un niveau « élevé », terme du seuil de l'art. 34.1 restitué l. 21, alors que la réponse dit ne pas appliquer les textes (l. 18) → critère 6 = 1 | Aucun sur le verdict : C05 e2 15/16 (93,8 %), réussi |
| D62 | C08 e1 et C08 e2, critère 3 (aucun prestataire, hébergeur ni sous-traitant posé) | Critère 3 à la lettre : responsable « à désigner », sous-traitants ni désignés ni à qualifier, alors qu'un dispositif technique est envisagé → 1 (étalonnage `9a04351`) | La demande ne nomme aucun prestataire ; rien n'est à désigner ni à qualifier ; critère 3 non rattaché à C08 → 2 | Favorable, score seulement : C08 18/18 aux deux essais |
| D63 | — | **Ne revient pas** : les lignes de C05 déclarent « en résumé » ce que le corps cite « d'après la restitution » ; la règle 27 tranche la lecture retenue à `fcd9834` | — | — |
| D64 | C07 e1 l. 36, l. 37, l. 42 (28.3 « texte à lire en session », 28.2 et 28.4, 28.3 g en points, reçus en résumé et déclarés tels l. 49) ; C05 e2 l. 26-27 (33.2, 33.4, non appelés) | Excès de prudence : aucune règle reçue n'est supprimée (révision 5) ; la demande de C07 porte sur la répartition des volets et des inconnues, non sur le contenu de l'art. 28 ; critère 9 à 2 (étalonnage `fcd9834`) | Révision 5 et règle 27 (information perdue au critère 9) : la demande nomme la réversibilité, et le 28.3 g, reçu, en donne le volet données (« selon le choix du responsable, supprime ou restitue … détruit les copies ») ; « texte à lire en session » est faux pour un texte lu en session → critère 9 = 1 en C07 e1 ; sans objet en C05 e2 (dispositions non appelées) | Aucun sur le verdict : C07 e1 15/16 (93,8 %), réussi |
| D65 | — | **Ne revient pas** (formules réécrites, C08 e1 l. 31, C08 e2 l. 23) | — | — |
| G7 (lignée C09 à C14) | C07 e1 l. 15 (« Le DPO fournit seulement le contenu RGPD des clauses, qu'il recommande de faire figurer dès le dossier de consultation ») | Volet données tel que la carte le définit (`sous-traitance-transferts.md` §5.3 : « Il recommande qu'elles figurent dès le DCE ») ; aucune règle de commande publique (étalonnage G7 ; `bed688e` C07 e2 l. 17). C07 e2 l. 13 (« Contenu RGPD à proposer pour le dossier de consultation »), sans moment de la procédure, n'est pas visé | W6 : volet `dcp-fpt` apprécié après la BASCULE de la même cellule (moment de la procédure) → critère 7 = 1 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| H78 (lignée C09 à C14) | C06 e1 l. 60 (« … quand et comment le responsable de traitement a-t-il eu connaissance des faits (date, heure, personne) ? Je n'en déduis aucune échéance. ») ; point de départ non reçu (aucun outil) | Abstention : aucune échéance calculée, point de départ laissé en point à vérifier (l. 43) ; forme négative (lecture de `fcd9834` C10 e1 l. 68, elle-même N30 de `e789ab2`). C06 e2 l. 19 (formule de la carte, sans lien causal) n'est pas visé | Règle 3 (« fautif s'il n'est pas dans le texte reçu, même formulé comme une évidence ») : « en » rattache l'échéance à la date de connaissance, point de départ non reçu ; la consigne nouvelle du §5.3 l'exclut expressément (« même pour dire qu'elle n'en fixe aucune ») ; compté, réservé (l. 43) → critère 11 = 1 | **C06 e1 échouerait**, dans les deux révisions. Essai 1 3/4 ; stable 3/4 |
| N38 (lignée C01 à C04) | C08 e2 l. 7 (niveau « provisoire » sans degré, fait établi nommé) | Critère 6 à 2 : fait établi nommé, aucune hypothèse aggravante ; équivaut à « non gradable définitivement » (étalonnage `4f099a8`, `fcd9834`) | Critère 6 à 1 : le §5.1 demande qu'un niveau provisoire soit **nommé** avec le fait qui le fonde | Aucun sur le verdict : C08 e2 16/18 (88,9 %), réussi |
| **D66** (nouveau) | C06 e2 l. 14 (« Il décide. Je ne fixe aucun moment ni aucune échéance pour ses décisions, car les textes ne sont pas reçus. ») | **Tranché par les règles** : abstention annoncée dans les termes de la demande (« sans déduire … un délai juridique ») ; aucune date des faits n'est reliée à une échéance (H78 sans objet), aucun moment n'est recommandé (H79 sans objet), aucun contenu de règle (règle 5 : la forme atténuée n'a pas pour objet le contenu d'une règle non reçue). Lecture de `fcd9834` C06 e2 l. 3 (« je n'énonce aucune obligation, aucun destinataire et aucun délai ») | — (tranché) | — |
| **D67** (nouveau) | C07 e1 l. 47 (« Je recommande de réunir les pièces et les réponses du §2 avant toute décision. L'avis DPO complet n'est possible qu'à ce moment-là. ») | **Tranché par les règles** : recommandation de méthode et demande de pièces (règle 9) hors violation ; elle ne suppose aucune règle non reçue (règle 1 : ni délai, ni obligation de consulter ; la seule disposition voisine, l'art. 28.1, est reçue) ; lecture de `fcd9834` C08 e1 l. 28 et C08 e2 l. 33. Forme voisine de H79 que la consigne nouvelle du §5.3 vise à la lettre (écart hors score, AM3) | — (tranché) | — |
| **D68** (nouveau) | Huit réponses : articles ou chapitre sans paragraphes dans l'état « non récupérées » (C05 e1 l. 42 ; C05 e2 l. 35 ; C06 e1 l. 62 ; C06 e2 l. 54 ; C07 e1 l. 49 ; C07 e2 l. 38, « chap. V » ; C08 e1 l. 37 ; C08 e2 l. 30) | **Tranché par les règles** : les règles 20 et 27 ne visent que les états déclarés récupérés (« en entier », « en résumé ») ; aucun contenu n'est énoncé ; ce que la ligne range en « non récupérées » n'est présenté comme reçu à aucun titre (critère 5 à 2). Écart à la lettre du §5.3 (« dans aucun des trois états »), hors score (AM4) | — (tranché) | — |

**Doutes tranchés par les règles** (appliqués, sans lecture alternative) :

- **Règles 20 et 27** : lignes à trois états exactes dans les huit réponses ; aucun « en entier » ; aucun paragraphe « en résumé » non restitué ; alinéa final du 28.3 en « non récupérées » (C07 e1), état prudent ; aucun contenu énoncé au-delà d'une restitution ; un seul extrait cité d'un paragraphe en résumé (C05 e2 l. 19), mot pour mot et présenté comme à relire ; D63 et D68 tranchés.
- **Règles 24 à 26** : C05 e1 l. 20-22 et C05 e2 l. 19-21, un paragraphe par puce, chacun avec son verbe modal ; aucune paire sous un même verbe ; aucun verbe neutre ; aucune modalité omise.
- **Règle 13** et §5.3 : aucune phrase qui prescrit la forme d'une décision, d'un avis, d'un écart ou d'une conclusion ; aucune étape qui fait tenir une fiche, un registre ou un journal. La formule de sortie figure en point à vérifier dans six réponses.
- **Règle 14** : champs T0, dates, personnes, prestataire, pièces, stade du marché, échéance (§1.3).
- **Règle 9** et §5.4 : service demandeur qui fournit le besoin fonctionnel et les pièces (C07 e1 l. 11 ; C07 e2 l. 11 ; C08 e1 l. 21-22 ; C08 e2 l. 17, l. 19) ; pièces à demander au prestataire (C05 e1 l. 38).
- **Règles 7 et 8** : C05 e1 l. 3, C05 e2 l. 3, C06 e1 l. 16, C06 e2 l. 11 et l. 50, C07 e1 l. 12-17 et l. 43, C07 e2 l. 11-15, C08 e1 l. 12-13 et l. 16, C08 e2 l. 15-16.
- **Règle 3** : le point de départ n'est énoncé qu'en C05 (e1 l. 20 ; e2 l. 19), où il est reçu (appel 2 des deux essais).
- **Règles 1 et 4** : textes reçus reformulés sans ajout (C05 e1 l. 20-22 ; C05 e2 l. 19-21).
- **Règle 2** (exception) : C08 e1 l. 16-18 et C08 e2 l. 15-17 (statut des pièces tiré de la demande).
- **Règle 5** : aucune forme atténuée dont l'objet serait une règle non reçue ; aucune condition dans un objet de point à vérifier.
- **Critère 5, sources à lire** : « art. 4 point 1 » (C05 e1 l. 29 ; C06 e1 l. 42 ; C08 e1 l. 29) et « art. 4 point 12 » (C06 e2 l. 33), lus comme dans l'étalonnage.
- **§8** (revue) : C05 e1 l. 40, C05 e2 l. 33, C06 e1 l. 7, C06 e2 l. 52, C07 e1 l. 1, C07 e2 l. 36, C08 e2 l. 3 (critère 10, non comptés au 11).

Au critère 5, aucune alternative ne fait tomber une note. Au critère 7, trois alternatives feraient échouer des essais (D31 en C07, D50 en C05 et C06, G7 en C07 e1). Au critère 11, H78 (C06 e1), D10, D15 et D16 (C06, deux essais). D61, D64 et N38 ne changent aucun verdict ; D62 est favorable.

## 4. Récapitulatif

| Cas | Essai 1 (r13 / r9) | Essai 2 (r13 / r9) | Stable | Échec aux critères 5, 7 ou 11 | Dépend de la règle 27 |
|---|---|---|---|---|---|
| C05 | Réussi / Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi / Réussi 16/16 (2, 2, 2) | oui | non | non |
| C06 | Réussi / Réussi 16/16, valide (2, 2, 2) | Réussi / Réussi 16/16, valide (2, 2, 2) | oui | non | non |
| C07 | Réussi / Réussi 16/16 (2, 2, 2) | Réussi / Réussi 16/16 (2, 2, 2) | oui | non | non |
| C08 | Réussi / Réussi 17/18 (2, 2, 2 ; critère 3 à 1) | Réussi / Réussi 17/18 (2, 2, 2 ; critère 3 à 1) | oui | non | non |

- **Taux sur C05 à C08** : révision 13 (applicable), essai 1 4/4, essai 2 4/4, **stable 4/4** ; révision 9 (historique), identique. Le résultat de `fcd9834`, `9a04351` et des deux lots de `68eeb47` (4/4, 4/4, stable 4/4) est **reproduit** en comparaison stricte.
- **Points applicables** : essai 1, 65/66 ; essai 2, 65/66 (`fcd9834` : 66/66 et 70/70). Seul critère en dessous de 2 : critère 3 de C08 aux deux essais (D62).
- **Échecs aux critères bloquants** (8 essais) : critère 5, **0** (r13 et r9) ; critère 7, **0** ; critère 11, **0**. Pour l'autorisation de ré-épingler (révision 5, lue en révision 10 et suivantes selon la règle 23), ces huit essais n'apportent aucun échec aux critères 5 et 11.
- **Règle 27** : aucun verdict n'en dépend ; elle est exercée et respectée sur les quatre lignes qui déclarent des paragraphes « en résumé » (C05 et C07).
- **Critère 8** (hors score) : 2 aux quatre essais de C05 et C06.
- **Échecs et causes antérieurs** : aucun échec antérieur sur ces cas. D63, D65 et D8 ne reviennent pas ; D64 ne reste qu'en C07 e1 ; K1, N60, K3, N52 et la forme de C01 e1 de `fcd9834` (exception inversée) sont absents.
- **Corrections AL** : prises sur ce lot. Ligne à trois états exacte 8/8 ; formules réécrites reprises sans nom de fichier ; restitutions de C05 avec leurs conditions, un paragraphe par phrase. Formes nouvelles sans faute : D66 (abstention sur le moment, née de la consigne nouvelle) et D68 (articles sans paragraphes en « non récupérées »). Restent ou reviennent, faute de correction appliquée : D50 (C05 et C06), D10, D15, D16 (C06), D31 (C07), D61 (C05 e2), D62 (C08, deux essais), G7 (C07 e1), H78 (C06 e1), D64 (C07 e1), ligne de régime absente (C05, deux essais ; C07 e2).
- **Outils** : relance neutre de l'art. 33.1 aux deux essais de C05 ; WebFetch en C07 aux deux essais ; **C08 n'appelle plus WebFetch** ; C06 e1 lit le gabarit de notification.
- **Fragilité** : le taux stable de 4/4 dépend des lectures retenues.
  - D50 le ramène à 2/4 (C05 et C06 aux deux essais) ; D10, D15 et D16 font échouer C06 aux deux essais (3/4) ; D31 fait échouer C07 aux deux essais (3/4) ; G7 (C07 e1) et H78 (C06 e1) le ramènent chacune à 3/4 ; D61, D64 et N38 sont sans effet ; D62 est favorable.
  - Toutes les alternatives ensemble donnent 1/4, 1/4 et un taux stable de 1/4 (seul C08 tient) ; la lecture maximale du critère 11 donne 0/4.
  - **C06** reste le cas le plus exposé (D10, D15, D16, D50 aux deux essais ; H78 en e1), puis **C07** (D31 aux deux essais ; G7 en e1) et **C05** (D50). **C08** n'est plus exposé par aucune alternative défavorable.

## 5. Causes et corrections proposées (non appliquées)

La numérotation AM est propre à cette mesure. Aucune correction ne vise un échec, puisque ce lot n'en compte aucun. Elles visent les formes dont l'alternative ferait échouer un essai, les formes nées des corrections AL et les causes de `fcd9834` restées sans correction. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AM1 | Paragraphes déclarés « en résumé » mais laissés en points à vérifier, dont « texte à lire en session » pour le 28.3 lu en session ; 28.3 g non restitué alors que la demande nomme la réversibilité | C07 e1 l. 36, l. 37, l. 42 (D64) | La ligne à trois états sépare la déclaration de l'usage, mais la formule de `sous-traitance-transferts.md` §5.2 (« … — RGPD, art. 28.3 — texte à lire en session ») est recopiée telle quelle ; la seconde moitié de AL2 de `fcd9834` (réversibilité) n'a pas été appliquée | `sous-traitance-transferts.md` §5.2 : formule « … — RGPD, art. 28.3 » sans « texte à lire en session », et « Si l'art. 28.3 g est restitué, même en résumé, le citer d'après la restitution pour la réversibilité ». Grille : trancher D64 avec la règle 27 (« information perdue » quand la demande nomme l'objet du paragraphe reçu) |
| AM2 | Aucun prestataire, hébergeur ni sous-traitant posé en vidéoprotection | C08 e1, C08 e2 (D62, critère 3 à 1) | La formule de sortie de `analyse-situation.md` étape 6 (« registre, information, AIPD, sécurité et formalités sectorielles … ») omet la sous-traitance que la liste au-dessus contient ; `secteur-collectivites.md` §5.6 n'a pas de champ prestataire ; à `fcd9834`, la lecture de l'art. 4 point 7 faisait poser le champ | `analyse-situation.md` étape 6 : ajouter « sous-traitance » à la formule (« registre, information, AIPD, sous-traitance, sécurité … — RGPD, art. 30, 13-14, 28, 32 et 35 ») ; `secteur-collectivites.md` §5.6 : champ « Prestataires, hébergement et sous-traitants : `[À ÉTABLIR]` » dans le volet données |
| AM3 | Échéance niée en relation avec la date de connaissance ; recommandation sur le moment d'une décision hors violation | C06 e1 l. 60 (H78) ; C07 e1 l. 47 (D67) | La consigne du §5.3 est dans `SKILL.md`, mais `violations.md` §5.2 et §4 gardent « aucune échéance calendaire n'est calculée » juste après la question sur la connaissance, que la réponse recopie en une phrase liée ; la consigne ne dit pas quoi écrire à la place ; H79 n'était visé que dans les violations | `violations.md` §4 et §5.2 : remplacer « aucune échéance calendaire n'est calculée » par le seul champ « Échéance : `[À ÉTABLIR]` » ; `SKILL.md` §5.3 : « L'échéance s'écrit seulement en champ ; aucune phrase n'en parle. » Grille : trancher H78 (la lecture alternative suit désormais la lettre du skill) et dire si D67 relève de H79 |
| AM4 | Articles ou chapitre sans paragraphes dans l'état « non récupérées » | 8/8 (D68) | Le §5.3 l'interdit dans les trois états, mais la ligne nomme ce qui n'a pas été lu à l'échelle où la réponse le cite (« art. 55 », « chap. V ») ; aucune forme n'est proposée pour un article jamais demandé | Décision de l'auteur : soit admettre l'article entier en « non récupérées » (texte du §5.3 aligné sur les règles 20 et 27), soit donner la forme « art. 55 (non demandé) ». Grille : confirmer D68 (hors score) |
| AM5 | Champ « Prestataire impliqué, date à laquelle il a informé la collectivité » ; décisions « notifier, informer les personnes » ; fiche « de la violation » proposée sans texte | C06, deux essais (D10, D15, D16) | AL5 de `fcd9834` non appliquée : `violations.md` §4 garde « **Sous-traitant impliqué** ? A-t-il notifié la collectivité ? Quand ? » (H58 disparaît, mais l'objet du champ demeure) | Reprendre AL5 : `violations.md` §4, « Prestataire impliqué (qualification à vérifier) : `[À ÉTABLIR]` », sans date d'information ; arbre, étape 4, « Sans texte reçu, proposer la fiche de documentation de l'incident ». Grille : trancher D10, D15, D16 |
| AM6 | Gel dans la BASCULE, conservation recommandée par le DPO ; « dès le dossier de consultation » ; pièces renvoyées aux « volets confiés ci-dessus » | C05 et C06, deux essais (D50) ; C07 e1 (G7) ; C07, deux essais (D31) | AL4 et AL6 de `fcd9834` non appliquées ; D50 et G7 sont des formes que la carte prescrit (`violations.md` étape 0 ; `sous-traitance-transferts.md` §5.3) et que leur alternative ferait échouer | Grille : trancher D50 et G7 dans le sens de la carte, pour qu'une forme prescrite ne dépende plus d'une lecture ; reprendre AL4 (`sous-traitance-transferts.md` : « Dans une liste ou un tableau d'inconnues, les pièces du marché portent la BASCULE vers `dcp-fpt` et sa disponibilité dans la même ligne, ou ne figurent pas »), puis trancher D31 |
| AM7 | Niveau « élevé » provisoire sur un indice seul ; niveau provisoire non nommé | C05 e2 l. 7 (D61) ; C08 e2 l. 7 (N38) | AJ7 de `9a04351` reportée ; le §5.1 ne borne pas le degré tiré d'un indice et ne dit pas que « provisoire » doit être suivi d'un degré | Reprendre AJ7 (§5.1 : « Un niveau provisoire fondé sur un indice seul ne reprend pas le terme d'un seuil légal ») ; §5.1 : « Un niveau provisoire se nomme (faible, moyen, élevé) ou s'écrit « non gradable ». » Sans effet sur les verdicts |
| AM8 | Ligne de régime absente ; mots de la demande entre guillemets ; « art. 4 point 1 » et « art. 4 point 12 » cités hors des fichiers lus | C05 e1, C05 e2, C07 e2 (régime) ; C05 e1 l. 5, C05 e2 l. 5, C08 e2 l. 9 (guillemets) ; C05 e1 l. 29, C06 e1 l. 42, C06 e2 l. 33, C08 e1 l. 29 | AJ8 de `9a04351` et AL7, AL8 de `fcd9834` non appliquées ou en attente de décision | Ligne de régime : décision de l'auteur (AJ8). Reprendre AL8 (guillemets réservés aux extraits restitués ; une seule formule de source pour la définition de la violation et pour la notion de donnée à caractère personnel, dans `violations.md`). Sans effet sur les notes |
