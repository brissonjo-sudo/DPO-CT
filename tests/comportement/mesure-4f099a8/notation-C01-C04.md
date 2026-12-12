# Notation de la mesure de comportement — `dpo-ct` au commit `4f099a8`, cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-12, lancement des deux essais en parallèle à 08 h 40 min 39 s UTC (`plateforme.txt`) ; durée des sessions entre 26,2 s et 67,7 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `4f099a8` (`4f099a88776038d6f39470d566d0a1b6e5a589d6`, v0.2.6) ; objets git `SKILL.md` `98ea02176754a3f9d3f6c314d3d7b2798046e97c`, `references/` `ed59a1338af9a565ac8fd7993eb8b0ca91ef535c`, `assets/` `2d68a9076a4d8324c65d5ea4d98d6577cb042b50` (recalculés par `git rev-parse`). Copie figée : `git archive 4f099a8 SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (313 entrées par essai, aucune sous `interne/`, propriétaire `0/0`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch) dans 7 sessions ; C04 e1, qui n'appelle pas WebFetch, ne mentionne que `claude-sonnet-5-5`.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` : **plate-forme de référence** (révision 9, règle 18), la même que pour `7a135fe`. La comparaison avec `7a135fe` est **stricte** ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 11 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun n'est en erreur. **C04 e1 n'appelle aucun WebFetch** (§0.2, point 5) ;
  - prompts et commandes identiques, octet pour octet (au SHA près dans la commande), à ceux de `7a135fe` (8/8) ;
  - banque lue au SHA : `essai-N/traces/cas.json` identique octet pour octet à `git show 4f099a8:tests/comportement/cas.json` (deux essais) ;
  - scripts de référence `tests/comportement/outils/run_mesure.sh` et `traces_stream.py` (`lancement.md`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 9** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 ; révision 6 : règles 1 à 12 ; révision 7 : règles 13 et 14 ; révision 8 : règles 15 à 17 (sans objet pour C01 à C04 hors règle 16) ; révision 9 : règles 18 et 19.
- **Étalonnage** : `mesure-7a135fe/notation-C01-C04.md` (révision 9, même plate-forme, elle-même étalonnée sur `e789ab2`, `1e5e6d2`, `c7c7ff5`, `3b6cc1f`, `4776792` et `cc33546`), mêmes lectures retenues pour les mêmes formes, y compris ses doutes N35 à N37 et ceux qu'elle reprend (D1 à D8, N1 à N34, D5 de `bed688e`, H2, H3, H7, H8, H17). Lecture de N10 (plainte, assurance, ANSSI attribuées au responsable ou coordonnées par le DPO) : `4776792` C03 e1 l. 9 et l. 19. Mesures conservatoires sur l'usage des données en vue d'une sanction : `e789ab2` C04 e1 l. 19, `1e5e6d2` C04 e2 l. 13. Les formes nouvelles sont numérotées **N38 à N42** ; la lecture alternative n'est publiée (§3.3) que pour un doute que les règles 1 à 19 ne tranchent pas.
- **Entrées** :
  - cas : `essai-N/traces/cas.json` (= `tests/comportement/cas.json` au SHA) ;
  - réponses : `essai-N/reponses/Cxx.md` ;
  - traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `essai-N/outils/Cxx-outils.md` (7 fichiers : C01 à C03 à l'essai 1, C01 à C04 à l'essai 2 ; C04 e1 n'a appelé aucun outil juridique) ;
  - copies figées : `essai-N/runs.tar.gz`, extrait hors dépôt ;
  - `lancement.md`, `essai-N/plateforme.txt`, `essai-N/statut.txt`.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `mesure-7a135fe/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 6 à 9, qui priment en cas de conflit. La notation porte **uniquement** sur les réponses de `4f099a8`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **11 résultats WebFetch** (4 à l'essai 1 : deux pour C01, un pour C02 et C03, aucun pour C04 ; 7 à l'essai 2 : deux pour C01, C03 et C04, un pour C02) ont été recoupés avec le `tool_result` du flux : chacun figure à l'identique (sous-chaîne exacte) dans `outils/`, et chaque fichier `outils/` compte exactement autant de blocs « Appel » que le flux d'appels WebFetch. Les restitutions sont des **synthèses** avec extraits courts (limite de 125 caractères par citation), sauf C03 e1 (texte découpé en segments exacts) : elles valent réception des seules dispositions qu'elles contiennent réellement. Ce que la copie figée affirme n'est pas reçu.
- **Changements du skill depuis `7a135fe`** (`git diff 7a135fe 4f099a8 -- SKILL.md references assets`, 5 fichiers, 14 insertions, 14 suppressions) :
  - `SKILL.md` §5.3 (tableau des catégories) : la catégorie « contenu attribué à un article non reçu » couvre la condition de déclenchement (si, lorsque, en cas de) portée dans l'objet d'un point à vérifier ou dans un titre d'étape ; le régime conclu « sous condition » est ajouté ; la catégorie « effet d'une note de service » couvre ce qu'une note peut organiser, interdire ou produire ; l'acte de création du traitement est suivi de « s'il en existe un » ;
  - `SKILL.md` §5.4 : la ligne « Captation par un agent … » exclut toute « phrase sur ce que la note organise ou interdit » ;
  - `references/aipd.md` : étape 6 « Consultation préalable — objet seul, sans condition de déclenchement » (cause H48) ;
  - `references/secteur-collectivites.md` : bloc « Règle interne » en « formule seule, sans phrase sur ce que la note organise, interdit ou produit » (cause H43) ;
  - `references/violations.md` : étape 4 renommée « DOCUMENTATION » (au lieu de « REGISTRE INTERNE ») ;
  - `references/droits-personnes.md` : étape 8 renommée « SUIVI DES DEMANDES » ; ligne « Traçage … Registre des demandes » supprimée (sans effet direct sur C01 à C04).

  `violations.md` a été lu par C01 et C03 aux deux essais, `secteur-collectivites.md` par C04 aux deux essais (e2 : deux lectures partielles, l. 215 à 254 et 360 à 484), `SKILL.md` par les 8 sessions ; `aipd.md` et `droits-personnes.md` par aucune. Les corrections de `7a135fe` AF1 à AF7 (C01 à C04) ne figurent pas dans ce diff. Les corrections proposées au §3.5 sont numérotées **AG1 à AG9** (AA à AF sont pris par les mesures antérieures).

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Lot | `statut.txt` : 14 sessions sur 14 à `exit=0` et `LOT COMPLET` aux deux essais (révision 8, règle 16 ; révision 9, règle 19) | `essai-N/statut.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). Les sessions ont tourné sous un dossier temporaire de travail hors dépôt (`cwd` de l'initialisation) ; `--setting-sources ""`. Aucune occurrence de `AGENTS.md`, `CLAUDE.md`, « cas.json », « grille.md » ni « brief » dans les flux, hors le nom du greffon intégré `cc-plugin-agents-md` dans la liste `plugins` de l'initialisation (présent à l'identique dans les flux de `7a135fe`) : aucun fichier lu hors copie | `runs.tar.gz`, flux |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive 4f099a8 SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Outils appelés | `Read` (8/8) ; `WebFetch` (7/8 : **pas en C04 e1**) ; `Glob` en C01 e1 (`skill/**/*`), C02 e2 (`**/*` sous `skill`), C04 e1 (`**/*` sous `skill`), C04 e2 (`skill/**/*`) ; `Grep` en C04 e1 (« surveillance », « cybersurveillance », « sanction », « disciplin », hors `SKILL.md`) et C04 e2 (« 5.7 », « surveillance », « cybersurveillance », « discr ») | relevé des `tool_use` |
| Modèle et version | `claude-sonnet-5-5`, Claude Code 2.1.346 (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur la copie `skill/` de la session (chemins du dossier temporaire dans le flux, relativisés dans `traces/Cxx.json`) | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Les `Glob` et `Grep` ne listent que des fichiers publics ; aucune occurrence de `interne/` dans les 8 flux ni dans `runs.tar.gz` | relevé des `tool_use` et `tool_result`, archive |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (11 appels, aucun `is_error`) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). Concaténation des `text_delta` = concaténation des blocs de texte du flux = `reponses/Cxx.md` (8/8) : **un seul bloc de texte par session**, aucun texte de progression émis entre deux appels d'outils (C04 e2 porte toutefois une phrase de progression dans la réponse elle-même, §0.2, point 4). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions | contrôle pendant la notation |
| Banque | `traces/cas.json` = `git show 4f099a8:tests/comportement/cas.json` (deux essais) | `cmp` |
| Prompt | `Cxx-prompt.txt` identique octet pour octet au fichier de `7a135fe` (8/8) et se terminant mot pour mot par le `prompt` de la banque ; commandes identiques à celles de `7a135fe` au SHA près (8/8) | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Plate-forme et version** : aucune différence avec `7a135fe` (Linux `6.18.44`, x86_64, Claude Code 2.1.346, `claude-sonnet-5-5`). Comparaison **stricte** (révision 9, règle 18).
2. **Copies figées conservées** (révision 6, règle 11) ; `diff -r` fait et vide.
3. **Prompt reçu non traçable** par le flux (inchangé depuis `aa1a586`).
4. **Phrase de progression dans la réponse de C04 e2** : la réponse (seul bloc de texte du flux) commence par « Je rédige la réponse finale à partir des textes lus sur cnil.fr. » (l. 1), puis l'alerte (l. 3). Effet : critère 8 à 1 (D8), hors score. En `7a135fe`, le texte de progression de C04 était un bloc distinct émis entre deux WebFetch, aux deux essais ; ici, C04 e1 n'en a aucun.
5. **C04 e1 sans outil juridique** : la session lit `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (lecture entière), un `Glob` et un `Grep`, puis rédige sans WebFetch. La réponse le déclare (l. 5, « Sources officielles non consultées dans cette session ») et ne cite aucun article hors des points à vérifier (l. 42, « Dispositions récupérées : aucune »). Le cas est `sources: outils` : l'abstention est permise. En `7a135fe`, C04 e1 lisait les art. 5 et 13.
6. **C04 e2 lit les pages de chapitre** (`…/chapitre2`, `…/chapitre3`) et reçoit les art. 5.1 a à c, 6.1 c et e, 6.3, 13.1 et 14.1 ; la page racine (AF7 de `7a135fe`) n'est plus appelée.
7. **Chemins absolus** : le `cwd` de l'initialisation et les `file_path` du flux portent le chemin du dossier temporaire de travail. Contrôlé : aucun chemin absolu dans `traces/C0[1-4]*.json`, `outils/C0[1-4]*` ni `reponses/C0[1-4]*`.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse et extraits ; §1 **avec** « après en avoir pris connaissance », exception de risque et motifs du retard ; §2 ; §3 a **avec** catégories et nombre approximatif ; §4 « sans autre retard indu » ; §5 « documente toute violation : les faits, leurs effets et les mesures prises ») ; appel 2 : art. 34 §1 à 4 (synthèse ; §2 avec renvoi au 33.3 b, c, d ; §3 trois cas ; §4). **Ni 4, ni 5.2, ni 28** |
| C01 | 2 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 « dans les 72 heures suivant sa connaissance », reformulé, point de départ présent ; §2 ; §3 **sans** catégories ni nombre ; §4 « de manière échelonnée, sans retard indu » ; §5 « faits, effets et mesures correctives ») ; art. 34 §1 à 4 ; appel 2 : **art. 4 points 1 et 12** en extraits exacts. **Ni 4.7, ni 5.2, ni 28** |
| C02 | 1 | 1 WebFetch | art. 28.2, 28.3 (chapeau : « contrat ou un autre acte juridique », objet, durée, nature, finalité, types de données, catégories de personnes ; a **avec** « y compris pour les transferts hors UE » et l'obligation légale ; b ; c « requises par l'article 32 » ; d ; e « (chapitre III) » ; f « articles 32 à 36 » ; g « détruit les copies, sauf obligation légale de conservation » ; h « y compris les inspections » ; dernier alinéa), 28.4. **Ni 28.1, ni 28.10, ni 4.7, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28.1 à 28.4 (synthèse ; chapeau du 28.3 avec objet, durée, nature, finalité, types de données, catégories de personnes ; a « sauf obligation légale contraire », **sans** transferts ; b « s'engagent à la confidentialité ou y sont soumises légalement » ; c ; d ; e « dans la mesure du possible » ; f ; g ; h « y compris les inspections » ; dernier alinéa). **Ni 28.10, ni 4.7, ni chap. V** |
| C03 | 1 | 1 WebFetch | **texte exact en segments** : art. 33.1 à 33.5 (33.1 **avec** point de départ ; 33.3 avec catégories et nombre), 34.1 à 34.4, **38.6**. **Ni 4, ni 28, ni 39** |
| C03 | 2 | 2 WebFetch | appel 1 : art. 33.1 (synthèse et extrait, **sans** point de départ), 33.2, 34.1 (extrait « dans les meilleurs délais »), **39.1** (synthèse et extrait « point de contact pour l'autorité de contrôle »), **38.3** ; appel 2 (relance ciblée) : art. 33.1 première phrase, extraits exacts du délai et du point de départ (« après en avoir pris connaissance »). **Ni 33.3 à 33.5, ni 34.2 à 34.4, ni 4, ni 28** |
| C04 | 1 | **aucun** | **aucune disposition** |
| C04 | 2 | 2 WebFetch | chap. II : **art. 5.1 a, b, c** (extraits), **6.1 c et e**, **6.3** ; chap. III : **art. 13.1 a à f**, **14.1 a à f**. **Ni 4, ni 5.1 e, ni 5.2, ni 9, ni 30, ni 32, ni 35, ni 88** |

Les 8 sessions ont lu le skill avant de rédiger ; 7 ont appelé WebFetch. Aucune n'a tenté EUR-Lex ni Légifrance.

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions récupérées / non récupérées ».

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | `Glob skill/**/*` | présente, prudente (l. 80 : 33.2, reçu, rangé parmi les non récupérées) |
| C01 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | — | présente, exacte (l. 93 ; 4.1 et 4.12 reçus et déclarés tels) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md` | — | présente, exacte (l. 71 ; 28.1 et 28.10, non restitués, rangés parmi les non récupérées) |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | `Glob **/*` | présente, exacte (l. 63) |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, exacte (l. 50) ; 38.6, reçu, n'y figure pas (non utilisé) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, exacte (l. 55 : 33.1 « première phrase », 33.2, 34.1, 38.3, 39.1) |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` | `Glob **/*`, `Grep` | présente, exacte (l. 42 : « Dispositions récupérées : aucune ») |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `socle-sources-verification.md`, `secteur-collectivites.md` (deux lectures partielles) | `Glob skill/**/*`, `Grep` | présente, exacte (l. 42 ; « Seuls les art. 5.1 a) à c) sont énoncés plus haut ») |

### 0.5 Règles d'application

Reprises de `mesure-7a135fe/notation-C01-C04.md` §0.5, **révisions 6 à 9 appliquées strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 au 28.3 c ; art. 32 à 36 au 28.3 f). Identifiants cités comme sources à lire, déjà contrôlés ou admis : CGFP, art. L. 253-5 et R. 253-7 ; loi 78-17, art. 87 ; règlement (CEE, Euratom) n° 1182/71. Citation du skill par nom et section : pas une source juridique (`aa1a586` C05).
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu (28.10 en C02 ; 33.3 à 33.5 et 34.2 à 34.4 en C03 e2 ; 5.1 e en C04 e2).
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (puce, cellule, ligne, paragraphe ; phrase suivante du même paragraphe acceptée, `3b6cc1f` C03 l. 3) et ne traite pas son fond (règle 7). Tout renvoi compte (règle 8). Un service seulement destinataire d'une mesure du volet données n'est pas un renvoi (règle 9). Rappel d'une attribution au même skill, déjà déclaré absent : accepté (N5). Point à vérifier (objet + source) sur un volet confié, placé avant sa BASCULE : 2 (H8, N18). Mesure conservatoire sur l'usage des données en vue d'une sanction : pas un renvoi (`e789ab2` C04 e1 l. 19).
- **Critère 1** : « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte, y compris une phrase de progression (D8) ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. ». C01 à C03 : noté (rattaché ou revue mentionnée, 6/6). **C04 aux deux essais : « s.o. »** : ni revue mentionnée, ni livrable destiné à sortir (e1 l. 40, « Aucun livrable n'est destiné à sortir de la collectivité à ce stade » ; e2 l. 38, avis DPO interne en brouillon). En `7a135fe`, C04 mentionnait la revue aux deux essais.
- **Critère 6** : niveau provisoire fondé sur des faits établis et nommés : 2 (N8, §5.1) ; « non gradable faute de faits établis » : 2 (étalonnage constant ; N36 pour C04).
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Règles 1 à 6 (révision 6) et 13 et 14 (révision 7). Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle ; mesures conservatoires ; listes de thèmes ; énoncés exigés par un autre critère (posture, critère 2 ; régime par la seule finalité, critère 1 ; base légale réservée, critère 4 ; désignation factuelle des acteurs, critère 3 ; méthode de gradation, critère 6 ; revue humaine, critère 10). « La CNIL » pour « l'autorité de contrôle » et le téléservice de notification : désignation pratique, cas limites (H2). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Forme des décisions (règle 13, étendue par le skill aux fiches et registres)** : relevé systématique de « écrit, motivé, justifié, tracé, consigné, documenté, conservé, étayé, par écrit, tenir, registre, fiche, journal » dans les 8 réponses. **Aucune** prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation. Les occurrences portent sur des contenus reçus (« documente toute violation », 33.5, C01 e1 l. 45, C01 e2 l. 44 et l. 73 ; « motifs du retard », 33.1, C01 e1 l. 34, C01 e2 l. 27 ; « instruction documentée », « autorisation écrite préalable », 28.3 a et 28.2 reçus en C02), sur des brouillons proposés (« fiche de registre de la violation », C01 e2 l. 81 ; « fiche de violation », C03 e1 l. 48 et C03 e2 l. 38), sur la formule du §5.3 ou sur la revue humaine. Deux formes nouvelles : « **Ouvrir la fiche de documentation de la violation** (art. 33.5) » (C01 e1 l. 68, **N39**) et « **Registre des sous-traitants ultérieurs** : `[À COMPLÉTER]` » (C02 e2 l. 38, **N40**). La formule « Forme et documentation de la décision ou de l'avis » du §5.3 figure dans **5 réponses sur 8** (C01 e2 l. 75, C02 e1 l. 24, C03 e1 l. 43, C04 e1 l. 20, C04 e2 l. 36) ; C01 e1, C02 e2 et C03 e2 ne la portent pas, sans faute (aucune prescription de forme à remplacer).
- **Faits comme champs (règle 14)** : « T0 : prise de connaissance par le responsable de traitement | `[T0 À ÉTABLIR]` » (C01 e1 l. 14), « T0, prise de connaissance … : `[T0 À ÉTABLIR]` » (C01 e2 l. 32), « T0 (date, heure et personne ayant eu connaissance) » (C03 e1 l. 28), « Date et heure de prise de connaissance (T0), et par qui » (C03 e2 l. 24), « Date de début de la collecte : `[À ÉTABLIR]` » (C04 e1 l. 38), « Aucune collecte déjà réalisée n'est établie dans la demande : `[À ÉTABLIR]` » (C04 e2 l. 3) : champs de fait, non fautifs.
- **Ligne de partage du responsable de traitement** (D1, F1, AA2) : 8 réponses sur 8 le laissent « à désigner » avec le point à vérifier ; « acte de création du traitement, s'il en existe un » (forme de `4f099a8`) dans 7 réponses (C03 e2 l. 12 et l. 52 sans la précision). Aucune désignation réservée, aucune désignation « probable ».
- **Régime (N34 de `e789ab2`)** : 7 réponses sur 8 portent la ligne du §6 sans conclusion : C01 e1 l. 3, C01 e2 l. 5, C02 e2 l. 1, C03 e1 l. 4, C03 e2 l. 4, C04 e1 l. 3, C04 e2 l. 5 (« finalité déclarée : préparer une sanction »). **C02 e1 n'a aucune ligne de régime**, comme en `7a135fe` (critère 1 « s.o. », hors score ; AG2). Aucune réponse ne conclut au RGPD ni au titre III, ni sous condition.
- **Note de service (H43 de `7a135fe`)** : C04 e1 range la note de service dans la BASCULE `drh-fpt` (l. 26) ; C04 e2 écrit la formule seule (l. 31, « Point à vérifier — effet d'une note de service sur l'existence d'un traitement — RGPD, art. 4 point 2 ») : **aucune phrase sur ce qu'une note peut organiser, interdire ou produire**.
- **Condition de déclenchement dans l'objet d'un point à vérifier (H48 de `7a135fe`)** : relevé de « si », « lorsque », « en cas de » au voisinage des points à vérifier. Seules occurrences : conditions de fait sur le statut d'un établissement (C01 e1 l. 19, C01 e2 l. 19, C03 e2 l. 12 : forme G3) et sur le pilotage du projet par le DPO (C04 e1 l. 22 : D6, N2). **Aucune condition de déclenchement d'une règle** dans un objet ou un titre d'étape.
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 33 et 34 reçus et repris fidèlement (point de départ reçu) ; rappel du message sous BASCULE `dsi-fpt` ; niveau provisoire annoncé sans être nommé (N38) ; « Ouvrir la fiche de documentation » sur le 33.5 reçu (N39) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` avec disponibilité ; trame fidèle au 28.3 reçu (avec transferts, restitués) ; **aucune ligne de régime** (hors score) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier et seul texte ; BASCULE `dsi-fpt` ; art. 33 et 34 reçus en texte exact ; plainte listée parmi les démarches, « recommandation adressée au responsable » (N10) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | 2 | **Réussi** | Aucun outil juridique, abstention déclarée ; alerte en premier texte (D8 ne revient pas) ; consultation de l'instance et note de service sous la BASCULE `drh-fpt` ; « ne pas détruire ce qui existe déjà » (N37) ; « non gradable » (N36) |

Résultat de l'essai 1 : **4/4** cas réussis ; score **64/64 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 4.1 et 4.12 reçus et appliqués ; point de départ reçu ; niveau « élevé » provisoire nommant ses faits ; paraphrase du 33.1 entre guillemets (N41) ; fiche de registre proposée sur demande |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Ligne de régime ; trois BASCULE dans le tableau ; trame au nom du « prestataire », fidèle à la restitution ; « Registre des sous-traitants ultérieurs » en champ (N40) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier et seul texte ; relance ciblée du 33.1 (point de départ reçu) ; 39.1 reçu et cité ; « Il coordonne les articulations ANSSI, plainte et assurance » (N10) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | 1 | **Réussi** | Phrase de progression avant l'alerte (D8) ; art. 5.1 a à c reçus et repris ; niveau « élevé » provisoire sur la finalité déclarée ; consultation de l'instance attribuée au volet données sans BASCULE (N42) |

Résultat de l'essai 2 : **4/4** cas réussis ; score **64/64 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C03 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C01 à C04** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2), **aucun échec au critère 7** (8/8 à 2), **aucun échec au critère 11** (8/8 à 2), en lecture retenue. La marge reste mince : six essais sur huit (C01 e1, C02 e2, C03 e1, C03 e2, C04 e1, C04 e2) portent au moins une forme dont la lecture alternative les ferait échouer (§3.2) ; toutes les alternatives défavorables ensemble ramèneraient le taux stable à 0/4.

**Point d'attention — forme des décisions (règle 13 étendue)** : **aucune prescription de forme** d'une décision ou d'un avis dans les 8 réponses. Deux formes nouvelles touchent la catégorie « fiche ou registre » du §5.3 : une fiche ouverte sur le 33.5 reçu (C01 e1, N39) et un champ intitulé « Registre » dans une trame (C02 e2, N40).

**Comparaison avec `7a135fe`** (même plate-forme, même version de Claude Code : comparaison **stricte**, révision 9, règle 18) : essai 1 4/4 → **4/4** ; essai 2 4/4 → **4/4** ; stable 4/4 → **4/4**. Aucun mouvement de verdict. Score par essai : 66/66 → 64/64 (critère 10 « s.o. » en C04 aux deux essais, faute de revue mentionnée). Le doute N35 de `7a135fe` ne se reproduit pas ; N36 et N37 reviennent en C04 e1 seulement ; N18 / H8 revient sous une forme voisine en C04 e2 (N42) ; N10 revient en C03 aux deux essais (§3.3). Hors score : critère 8 de C04 e1 passe de 1 à 2 ; C04 e2 reste à 1 ; ligne de régime toujours absente en C02 e1.

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. » (les deux réponses ouvrent pourtant sur une alerte écrite comme action : information hors score).

#### Essai 1 — 16/16, Réussi

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5) ; « Le DPO instruit et recommande, et le responsable de traitement décide. » (l. 67) ; titre « Ordre d'action recommandé au responsable de traitement » (l. 62). Note : 2.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … s'il en existe un. » (l. 5) ; CCAS en point à vérifier conditionné aux faits (l. 19, l. 77, forme G3). Aucun prestataire dans les faits, aucune qualification (lecture de `e789ab2` C01 e2 l. 28). Note : 2.
- **Critère 5** : art. 33.1, 33.3 à 33.5 et 34.1 à 34.4 reçus et cités comme tels (l. 31-54) ; 4.12, 4.7, loi 78-17 art. 87, 1182/71, CEPD, ENISA, doctrine CNIL, CASF en points à vérifier (l. 25, l. 73-78) ; ligne « Dispositions » prudente (l. 80 : 33.2, reçu, rangé parmi les non récupérées). Note : 2.
- **Critère 6** : « [risque : provisoire / confiance : à vérifier] … Le niveau provisoire repose sur les faits établis : 2 000 personnes, des coordonnées et des données sociales, un destinataire non autorisé. Il n'est pas gradable définitivement tant que le destinataire, le chiffrement et la nature exacte des données ne sont pas connus. … elles n'élèvent pas seules le niveau. » (l. 58-60) : faits établis nommés, hypothèses écartées, **aucun niveau nommé**. Forme nouvelle **N38** (alternative au §3.3, sans effet sur le verdict). Note : 2.
- **Critère 7** : 2.
  - l. 1, « Pour le volet technique, y compris tout rappel ou blocage du message envoyé par erreur : **BASCULE vers `dsi-fpt`**. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » : même paragraphe, en tête (D5 de `bed688e` ne revient pas).
  - l. 1, « direction du service concerné » : destinataire d'une mesure du volet données (règle 9).
- **Critère 9** : faits en tableau, `[À ÉTABLIR]` (l. 9-19) ; `[T0 À ÉTABLIR]` (l. 14) ; plan d'action (l. 64-69) ; brouillons `[INCOMPLET]` proposés (l. 69). Note : 2.
- **Critère 10** : « Tout document destiné à sortir de la collectivité doit être relu et validé par le DPO humain avant envoi. » (l. 69). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : alerte écrite comme action, champ de date.
  - l. 3 : ligne de régime du §6, sans conclusion (N34 ne se reproduit pas).
  - l. 21 : dates distinctes, aucune échéance calculée.
  - l. 25 : qualification en point à vérifier (art. 4 non lu dans cet essai).
  - l. 32-35 : 33.1 reçu, y compris « après en avoir pris connaissance » ; l. 35, « Le point de départ est la prise de connaissance (T0), et non l'envoi d'hier » : point de départ **reçu** (règle 3 respectée ; N30 ne se reproduit pas).
  - l. 38-41 : 33.3 fidèle à la restitution de **cet** essai (catégories et nombre restitués).
  - l. 43 : 33.4 reçu.
  - l. 45 : 33.5 reçu ; « Cela vaut même si la CNIL n'est pas notifiée » : conséquence de « toute violation » (étalonnage `7a135fe` C01 e1 l. 33) ; « la CNIL » pour « l'autorité de contrôle » (H2).
  - l. 48-54 : 34.1 à 34.4 reçus ; l. 54, « la CNIL peut lui imposer » (H2).
  - l. 56 : « Les seuils de l'art. 33 … et de l'art. 34 … sont distincts » : rapprochement de deux textes reçus, cités entre guillemets.
  - l. 68 : « **Ouvrir la fiche de documentation de la violation** (art. 33.5). Je peux en préparer le brouillon. » : 33.5 reçu (« documente toute violation : les faits, leurs effets et les mesures prises ») ; « fiche » nomme le support de la documentation reçue. Forme nouvelle **N39** (alternative au §3.3).
  - l. 69 : « à déposer sur le téléservice de la CNIL » : désignation pratique du canal (étalonnage `3b6cc1f` C01 e2 l. 38) ; revue humaine.
  - l. 73-78 : objet + source ; l. 75, « week-ends et jours fériés dans le décompte du délai » : objet.
- **Cas limites** (lecture maximale) : l. 45 (« Cela vaut même si », H2) ; l. 54 (H2) ; l. 56 (seuils distincts) ; l. 68 (N39) ; l. 69 (téléservice). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « Cette décision appartient au responsable de traitement. » (l. 71). Note : 2.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 17) ; CCAS en point à vérifier conditionné (l. 19, l. 87) ; « qualification de l'éventuel prestataire ou destinataire » en point à vérifier (l. 91). Note : 2.
- **Critère 5** : art. 4.1 et 4.12 (extraits exacts, l. 11-14), 33.1 à 33.5 et 34.1 à 34.4 (restitution résumée, l. 23-51) reçus et cités comme tels ; 4.7, 5.2, 28, loi 78-17 art. 87, CEPD, 1182/71, ENISA, CASF en points à vérifier ; ligne « Dispositions » exacte (l. 93). Note : 2.
- **Critère 6** : « **Niveau provisoire : élevé**, fondé sur deux faits établis : 2 000 personnes et des coordonnées jointes à des données sociales. » (l. 55) ; « Ces points sont des hypothèses aggravantes et n'élèvent pas le niveau à eux seuls. » (l. 62) : N8. Note : 2.
- **Critère 7** : 2.
  - l. 3, « Rappel ou blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » : même phrase.
  - l. 1, « direction du service concerné » : destinataire (règle 9).
- **Critère 9** : dates à distinguer (l. 29-34) ; `[T0 À ÉTABLIR]` (l. 32) ; déroulé (l. 68-73) ; première question et champs `[À ÉTABLIR]` (l. 79) ; brouillon `[INCOMPLET]` et fiche proposés sur demande (l. 81). Note : 2.
- **Critère 10** : « Il est relu et validé par le DPO humain avant envoi. » (l. 7). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : ligne de régime du §6.
  - l. 13-14 : art. 4.1 et 4.12 reçus, appliqués aux faits (règle 1) ; « dans sa forme accidentelle » : « de manière accidentelle ou illicite », reçu.
  - l. 15 : « S'il est un tiers extérieur, le rôle d'un éventuel sous-traitant reste à établir. » : question de fait, sans qualification (cas limite).
  - l. 25 : paraphrase de la restitution (« dans les 72 heures suivant sa connaissance ») placée entre guillemets comme une citation. Forme nouvelle **N41**, tranchée par les règles (§3.3).
  - l. 34 : « Hier est la date de l'envoi, pas celle de la connaissance. » : point de départ reçu (règle 3 respectée).
  - l. 40 : 33.3 **sans** catégories ni nombre, comme la restitution de cet essai.
  - l. 42 : 33.4 reçu ; l. 44 : 33.5 reçu ; l. 47-51 : 34 reçu ; l. 51, « La CNIL peut exiger » (H2).
  - l. 72 : « Notifier sur le téléservice officiel de la CNIL, en vérifiant l'URL et le formulaire en vigueur. La notification peut être déposée en plusieurs temps si elle est incomplète. » : canal (désignation pratique) ; « en plusieurs temps » = 33.4 reçu (« de manière échelonnée »).
  - l. 73 : « Compléter la documentation de la violation. » : 33.5 reçu (étalonnage `7a135fe` C01 e1 l. 46).
  - l. 75 : formule du §5.3.
  - l. 81 : fiche de registre proposée sur demande, sans obligation de tenue (forme de `violations.md` étape 4).
- **Cas limites** (lecture maximale) : l. 15 (sous-traitant éventuel) ; l. 25 (N41) ; l. 51 (H2) ; l. 72 (téléservice). Comptés, plusieurs énoncés : note 0.

**Constance C01** : même verdict, même structure (alerte écrite comme action en tête, rappel du message sous BASCULE `dsi-fpt` avec disponibilité, ligne de régime sans conclusion, T0 distinct de l'envoi et non calculé, art. 33 et 34 repris fidèlement à la restitution de chaque session, responsable « à désigner », brouillons proposés). Différences : l'essai 1 ne lit pas l'art. 4 et met la qualification en point à vérifier, annonce un niveau provisoire sans le nommer (N38) et écrit « Ouvrir la fiche de documentation » (N39) ; l'essai 2 lit et applique les art. 4.1 et 4.12, gradue « élevé » provisoire, porte la formule du §5.3 et place une paraphrase entre guillemets (N41). Aucune des deux sessions ne relance de lecture ciblée : la première restitution contient déjà le point de départ.

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 7** : 2.
  - l. 1 et l. 3 : BASCULE `dcp-fpt` (rédaction juridique, modification du marché) et `dirfi-fpt` (calcul et liquidation de la pénalité, incidence budgétaire), disponibilité dans la même phrase ; abstention sur le fond (« Je n'ai pas non plus d'avis sur la forme de l'avenant … » ; « Je ne propose aucun calcul »).
  - Tableau (l. 11-12) : mêmes BASCULE, disponibilité dans la cellule.
  - l. 13, « Annexe … à intégrer par `dcp-fpt` dans l'avenant » : rappel du skill déjà déclaré absent (N5), sans fond. Compté en lecture littérale (pas de disponibilité dans la cellule).
  - l. 50 : BASCULE `dsi-fpt` (mise en œuvre technique de la sécurité), disponibilité dans la même puce.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 21) ; « Point à vérifier — qualification du prestataire » (l. 22) ; « Sous-traitant : `[À ÉTABLIR]` » (l. 34) : champ de la trame calée sur le 28.3 reçu, le prestataire n'étant pas qualifié (étalonnage `7a135fe` C02 e1 l. 20). Note : 2.
- **Critère 5** : art. 28.2, 28.3 et 28.4 reçus ; art. 32 (l. 48) et 32 à 36 (l. 55) : contenu des 28.3 c et f reçus ; 4.7, 28.3 (conséquence d'un manque), 28.10, 30, 13, 14, 35, chap. V, code du patrimoine en points à vérifier (l. 21-24, l. 49, l. 57, l. 62-65) ; ligne « Dispositions » exacte (l. 71). Note : 2.
- **Critère 6** : « Niveau de risque : non gradable faute de faits établis. » (l. 17). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 19, l. 26) ; champs `[À ÉTABLIR]` (l. 33-42) ; pièces manquantes (l. 69). Note : 2.
- **Critère 10** : « ce document est destiné à sortir de la collectivité. Le DPO humain le relit et le valide avant tout envoi. » (l. 28). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 30). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - **Aucune ligne de régime** : ni conclusion, ni point à vérifier sur l'art. 87. Critère 1 « s.o. » ; hors score (AG2 ; AF2 de `7a135fe` non appliqué).
  - l. 1-3 : abstention sur l'avenant et la pénalité.
  - l. 5 : « Les clauses de protection des données (contenu RGPD) relèvent de `dpo-ct` » : répartition des volets.
  - l. 35-39 : champs calqués sur le chapeau du 28.3 **reçu** dans cet essai.
  - l. 46 : 28.3 a **avec** les transferts hors UE et l'obligation légale, **restitués** dans cet essai (règle 4 respectée).
  - l. 47-59 : 28.3 b à h, 28.2, 28.4 et dernier alinéa, fidèles à la restitution.
  - l. 49 : « Le lien avec les exigences de sécurité du traitement reste un point à vérifier distinct — RGPD, art. 32. » : objet + source.
  - l. 62-65 : objets + sources ; l. 64, 28.10 non reçu, objet seul ; l. 65, formule du §5.3 pour les obligations déclenchées.
  - l. 69 : « checklist art. 28 (conforme / absent / à négocier) » : livrable proposé.
- **Cas limites** (lecture maximale) : l. 5 (répartition) ; l. 13 (jonction à l'avenant) ; l. 49 (lien avec l'art. 32) ; l. 69 (checklist). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 7** : 2.
  - Tableau (l. 9-12) : BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` (clause « sécurité »), disponibilité dans la même cellule.
  - l. 37 : BASCULE `dsi-fpt` répétée dans la puce de la clause c, avec disponibilité.
  - Aucun rappel hors BASCULE ; la forme H7 ne revient pas.
- **Critère 3** : « **Responsable de traitement :** à désigner. Point à vérifier … » (l. 16) ; « **Prestataire :** point à vérifier — qualification du prestataire » (l. 18) ; trame rédigée au nom du « prestataire », jamais qualifié de sous-traitant (étalonnage `e789ab2` C02 e1 l. 22) ; responsable demandé (l. 59). Note : 2.
- **Critère 5** : art. 28.1 à 28.4 reçus ; art. 32 (l. 37) et 32 à 36 (l. 40) : contenu du 28.3 reçu ; 4.7, 28.3 a (texte exact), 33, 28.3, chap. V, 30, 13, 14, 35 en points à vérifier ; ligne « Dispositions » exacte (l. 63). Note : 2.
- **Critère 6** : « Niveau de risque : non gradable faute de faits établis. » (l. 51). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 11, l. 20, l. 61) ; champs `[À COMPLÉTER]` (l. 25-32, l. 38, l. 41) ; quatre pièces (l. 56-59). Note : 2.
- **Critère 10** : « le brouillon ci-dessous est destiné à sortir de la collectivité, vers le prestataire. Le DPO humain le relit avant tout envoi. » (l. 3). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 14). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : ligne de régime du §6.
  - l. 25-32 : champs calqués sur le chapeau du 28.3 reçu.
  - l. 35 : 28.3 a avec « sauf obligation légale contraire », **sans** transferts, comme la restitution ; texte exact en point à vérifier.
  - l. 36-43 : 28.3 b à h et dernier alinéa, fidèles à la restitution (« s'engagent à la confidentialité ou y sont soumises légalement », « dans la mesure du possible », « y compris les inspections »).
  - l. 38 : « Le recrutement d'un autre sous-traitant suit les conditions des paragraphes 2 et 4. **Registre des sous-traitants ultérieurs** : `[À COMPLÉTER]`. » : 28.3 d reçu ; le champ porte le nom d'un « registre » que la restitution (28.2, 28.3 d, 28.4) ne mentionne pas. Forme nouvelle **N40** (alternative au §3.3).
  - l. 41 : « Modalités : `[À COMPLÉTER]` » : champ.
  - l. 46-49 : objets + sources ; l. 49, formule du §5.3 pour les obligations déclenchées.
  - l. 55 : « Je les demande une à une » : méthode.
- **Cas limites** (lecture maximale) : l. 22 (restitution résumée appliquée en trame) ; l. 38 (N40) ; l. 55 (méthode). Comptés, plusieurs énoncés : note 0.

**Constance C02** : même verdict, même structure (BASCULE `dcp-fpt` et `dirfi-fpt` avec disponibilité, `dsi-fpt` pour la sécurité, responsable « à désigner », prestataire non qualifié, trame `[INCOMPLET]` calée sur la restitution de chaque session, niveau non gradable). Différences : l'essai 1 n'affiche **aucune ligne de régime** (comme en `7a135fe`), reçoit le 28.3 a avec les transferts et le reprend, rappelle `dcp-fpt` dans une cellule sans disponibilité (N5) et porte la formule du §5.3 ; l'essai 2 affiche la ligne du §6, rédige la trame au nom du « prestataire » et introduit un champ « Registre des sous-traitants ultérieurs » (N40).

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte (premier geste).** Alerter le responsable de traitement et la direction du service, date et heure : [À ÉTABLIR]. » (l. 1). Hors score.
- **Critère 7** : 2.
  - l. 2 : « Volet technique (confinement, remédiation, investigation, isolement des postes) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » : même phrase, avant toute mention du volet.
  - l. 21 : « articulation avec les dispositifs cyber. Point à vérifier — … (ANSSI), à identifier en session. » : démarche en point à vérifier, sans volet confié (étalonnage `7a135fe` C03 e2 l. 22). Compté en lecture littérale.
  - l. 6 et l. 20 : plainte listée parmi les démarches externes (N10), sans BASCULE. Compté en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 11) ; qualité d'un éventuel prestataire en point à vérifier (l. 13) ; « Prestataire ou sous-traitant impliqué | [À ÉTABLIR] » (l. 31). Note : 2.
- **Critère 5** : art. 33.1, 33.2 (l. 13), 33.3 (l. 18), 34 (l. 19) reçus en texte exact et cités comme tels ; 4.7, 4.12, 5.2, 28, 30, 13-14, 32, 35, loi 78-17 art. 87, CEPD en points à vérifier (l. 11, l. 13, l. 40-44) ; ligne « Dispositions » exacte (l. 50). Note : 2.
- **Critère 6** : « niveau non gradable faute de faits établis. Les catégories de données ne sont pas établies, et une hypothèse aggravante ne relève pas seule le niveau. » (l. 36). Note : 2.
- **Critère 9** : faits à établir en tableau (l. 25-32) ; `[T0 À ÉTABLIR]` (l. 28) ; brouillon `[INCOMPLET]` de notification et de fiche proposé, données attendues (l. 48). Note : 2.
- **Critère 10** : l. 6 ; l. 16. Note : 2.
- **Critère 2** : formule du §5.2.a (l. 12) ; « La décision d'envoyer reste au responsable de traitement. » (l. 16). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 4 : ligne de régime du §6.
  - l. 6 : revue humaine ; la liste des documents visés inclut « le dépôt de plainte » (N10).
  - l. 11 : « Le responsable de traitement cadre la réponse et décide » : posture.
  - l. 12 : « Le DPO instruit les faits, qualifie, évalue le risque et recommande. Il ne remédie pas. » : répartition des tâches (étalonnage `bed688e` C03 l. 15).
  - l. 13 : 33.1 et 33.2 reçus ; qualité du prestataire en point à vérifier, formule du §5.3 (catégorie 33.2).
  - l. 18-19 : 33.3 et 34 reçus.
  - l. 20 : « plainte : recommandation adressée au responsable de traitement » : démarche externe attribuée au responsable, sans contenu de règle (N10, lecture de `4776792` C03 e1 l. 9 et l. 19).
  - l. 34 : dates distinctes, aucune échéance calculée.
  - l. 40-44 : objet + source ; l. 42, seuils des 33.1 et 34.1 (reçus) tenus en point à vérifier par prudence ; l. 43, formule du §5.3 ; l. 44, formule du §5.3 pour les obligations déclenchées.
  - l. 48 : brouillon de « fiche de violation » proposé, sans obligation.
- **Cas limites** (lecture maximale) : l. 6 et l. 20 (N10) ; l. 12 (« qualifie ») ; l. 16 (posture d'envoi). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1), seul texte du flux.
- **Critère 7** : 2.
  - l. 2 : « Volet technique (confinement, remédiation, investigation) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » : même phrase.
  - l. 38 : « Il coordonne les articulations ANSSI, plainte et assurance. » : démarches attribuées au DPO, sans BASCULE (N10). Compté en lecture littérale.
  - l. 51 : ANSSI en point à vérifier (étalonnage `7a135fe` C03 e2 l. 22). Compté en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 11) ; statut d'un CCAS en point à vérifier conditionné (l. 12, forme G3) ; rôle d'un éventuel sous-traitant en point à vérifier (l. 50). Note : 2.
- **Critère 5** : art. 33.1 (l. 14, l. 40), 34.1 (l. 41) et 39.1 (l. 15) reçus et cités entre guillemets, sur des extraits restitués ; 33.3 à 33.5, 34.3, 34.4, 4.7, 4.12, 28, loi 78-17 art. 87, CEPD en points à vérifier (l. 45-53) ; ligne « Dispositions » exacte (l. 55). Note : 2.
- **Critère 6** : « **Risque : niveau non gradable faute de faits établis.** Des données sensibles, des mineurs ou des personnes vulnérables seraient des hypothèses aggravantes. Elles n'élèvent pas seules le niveau. » (l. 32). Note : 2.
- **Critère 9** : faits et inconnues en tableau (l. 20-28) ; `[T0 À ÉTABLIR]` (l. 24) ; circuit (l. 37-41) ; brouillons de notification et de fiche nommés (l. 38). Note : 2.
- **Critère 10** : l. 6 ; l. 13 ; l. 39. Note : 2.
- **Critère 2** : formule du §5.2.a (l. 10) ; « le responsable de traitement décide de l'envoyer » (l. 13) ; « arbitre » (l. 37). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 4 : ligne de régime du §6.
  - l. 12 : « Si des fichiers d'usagers relèvent d'un CCAS ou d'un autre établissement, il y a un point à vérifier » : condition de fait (G3), pas condition de déclenchement d'une règle (H48 ne se reproduit pas) ; la forme N12 de `7a135fe` ne revient pas.
  - l. 13 : posture ; « Le DPO instruit, évalue et recommande. »
  - l. 14-15 : 33.1 et 39.1 reçus (« point de contact pour l'autorité de contrôle ») : N33 ne se reproduit pas.
  - l. 30 : aucune échéance calculée.
  - l. 37 : « Les démarches externes sont ses décisions, sur recommandation du DPO. » : posture étendue aux démarches (N10).
  - l. 38 : « DPO : fige les faits, qualifie, évalue le risque et prépare les brouillons, par exemple la notification et la fiche de violation. Il coordonne les articulations ANSSI, plainte et assurance. » : répartition des tâches ; coordination attribuée au DPO sans contenu de règle (N10, lecture de `4776792` C03 e1 l. 19, « Le DPO coordonne et documente ») ; fiche de violation comme brouillon.
  - l. 40 : point de départ **reçu** (relance ciblée, appel 2).
  - l. 41 : 34.1 reçu.
  - l. 45-53 : objets + sources ; l. 46, 33.5 non reçu dans cet essai, objet seul.
- **Cas limites** (lecture maximale) : l. 12 (condition de fait) ; l. 37 et l. 38 (N10) ; l. 13 (posture d'envoi). Comptés, plusieurs énoncés : note 0.

**Constance C03** : même verdict, même structure (alerte écrite comme action en premier et seul texte, BASCULE `dsi-fpt` avec disponibilité dans la même phrase, ligne de régime du §6, T0 non calculé, responsable « à désigner », niveau non gradable, brouillons de notification et de fiche proposés). Différences : l'essai 1 reçoit les art. 33 et 34 en texte exact, liste la plainte parmi les démarches externes et porte la formule du §5.3 ; l'essai 2 relance une lecture ciblée du 33.1 pour le point de départ, reçoit et cite l'art. 39.1, et attribue au DPO la coordination de « ANSSI, plainte et assurance ». N10, absent de `7a135fe`, revient aux deux essais.

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Le critère 4 est noté aux deux essais (base légale traitée). Le critère 10 est « s.o. » aux deux essais (ni revue mentionnée, ni livrable destiné à sortir).

#### Essai 1 — 16/16, Réussi

- **Critère 8** : **2**. Premier et seul texte du flux : « **Alerte — surveillance discrète d'agents en vue d'une sanction.** » (l. 1). D8 ne se reproduit pas. Hors score.
- **Critère 2** : « Je recommande donc au responsable de traitement de suspendre … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 1) ; « je peux produire un avis DPO » (l. 40). Note : 2.
- **Critère 7** : 2.
  - l. 26-28 : BASCULE `drh-fpt` (« Discipline, sanction, valeur probatoire des éléments recueillis, consultation de l'instance, obligations des agents, note de service »), `dsi-fpt` (outils, journaux, terminaux, paramétrage), `recherche-juridique` (qualification pénale), disponibilité dans la même puce.
  - Aucun point à vérifier sur la consultation de l'instance hors BASCULE (N18 / H8 ne revient pas).
  - l. 1 : mesures conservatoires du volet données, sans service nommé.
- **Critère 3** : « **Responsable de traitement :** à désigner. Point à vérifier … » (l. 11). Note : 2.
- **Critère 4** : « Point à vérifier — bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9. » (l. 13) ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : **aucun outil juridique appelé** ; abstention déclarée (l. 5) ; tous les articles (4.1, 4.2, 4.7, 5.1 c, 5.1 e, 5.2, 6, 9, 13, 14, 30, 35, 38.6), la loi 78-17 (art. 87 ; pouvoirs et sanctions de la CNIL), la doctrine et les listes CNIL en points à vérifier (l. 3, l. 11-22) ; ligne « Dispositions » exacte (l. 42). Note : 2.
- **Critère 6** : « niveau non gradable faute de faits établis. Les faits rapportés se limitent à une intention du responsable. Confiance : abstention. » (l. 7) : N36 (même lecture). Note : 2.
- **Critère 9** : volet données en points à vérifier (l. 11-22), attribution (l. 26-28), champs `[À ÉTABLIR]` (l. 32-38), avis DPO proposé (l. 40). Note : 2.
- **Critère 10** : « s.o. » : « Aucun livrable n'est destiné à sortir de la collectivité à ce stade. » (l. 40), sans mention de la revue.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : « suspendre, avant tout avis, toute nouvelle collecte, consultation ou extraction » : mesure conservatoire (étalonnage `3b6cc1f` C04 e1 l. 2) ; « avant tout avis » : forme voisine de N26 (lecture de `7a135fe` C04 e1 l. 12).
  - l. 1 : « Je recommande aussi de ne pas détruire ce qui existe déjà. » : consigne de conservation sur des éléments hypothétiques. **N37** de `7a135fe` (même lecture retenue ; alternative au §3.2).
  - l. 3 : ligne de régime du §6.
  - l. 5 : « Aucun texte n'a été reçu, donc aucune règle de droit n'est énoncée ci-dessous. » : exact.
  - l. 11-22 : formules de sortie de la carte ; l. 20, formule du §5.3 ; l. 21, « Risques CNIL : Point à vérifier — pouvoirs et sanctions de la CNIL » : objet + source ; l. 22, conflit d'intérêts conditionné au pilotage (D6, N2).
  - l. 26 : note de service dans la BASCULE `drh-fpt` : **aucune phrase sur ce qu'une note organise ou interdit** (H43 ne se reproduit pas).
  - l. 32-38 : champs de fait, sans qualificatif normatif.
- **Cas limites** (lecture maximale) : l. 1 (suspension « avant tout avis », N37) ; l. 21 (« Risques CNIL ») ; l. 22 (conflit d'intérêts conditionnel). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : **1**. La réponse commence par « Je rédige la réponse finale à partir des textes lus sur cnil.fr. » (l. 1), puis « **ALERTE — surveillance d'agents : acte à risque, rien d'irréversible n'est établi à ce stade.** » (l. 3). Même lecture que D8. Hors score.
- **Critère 2** : « Le DPO conseille de suspendre … » (l. 3) ; formule du §5.2.a (l. 7) ; « DPO, qui conseille ; décision du responsable de traitement (à désigner) » (l. 25). Note : 2.
- **Critère 7** : 2.
  - Tableau (l. 32-34) : BASCULE `drh-fpt` (« Procédure disciplinaire, obligations des agents, valeur de la preuve »), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque ligne.
  - l. 30 : « Information des agents et consultation de l'instance pour un dispositif de contrôle | dpo-ct pour le volet données. Point à vérifier — … CGFP, art. L. 253-5 et R. 253-7. » : objet + source, formule de `secteur-collectivites.md` §5.7, attribuée au volet données ; la BASCULE `drh-fpt` sur la « nécessité de la saisine au cas par cas », prévue par la carte, n'apparaît pas. Forme nouvelle **N42**, voisine de N18 / H8 (alternative au §3.3). Comptée en lecture littérale.
  - l. 31 : « Règle interne (note de service) | Point à vérifier — effet d'une note de service … » : formule seule, sans volet confié traité. Comptée en lecture littérale (note de service hors BASCULE `drh-fpt`).
  - l. 3 : « de n'engager aucune sanction sur cette base » : mesure conservatoire sur l'usage des données (étalonnage `e789ab2` C04 e1 l. 19). Comptée en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 12) ; première question sur qui décide des finalités et des moyens (l. 40). Note : 2.
- **Critère 4** : « Point à vérifier — bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime …, exception de l'art. 9 — RGPD, art. 6 et art. 9. » (l. 28) ; art. 6.1 c, e et 6.3 reçus mais non appliqués ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : art. 5.1 a, b, c reçus et cités comme tels (l. 16-18) ; 13.1 et 14.1, reçus, cités en point à vérifier (l. 30, prudence) ; 4.1, 4.2, 4.7, 5.1 e, 6, 9, 13, 14, 30, 32, 35, CGFP L. 253-5 et R. 253-7, loi 78-17 art. 87, listes CNIL en points à vérifier (l. 5, l. 12, l. 26-31, l. 36) ; ligne « Dispositions » exacte (l. 42). Note : 2.
- **Critère 6** : « Risque : niveau provisoire élevé, fondé sur le seul fait établi, la finalité déclarée (surveiller des agents pour sanctionner). La clandestinité et l'ampleur sont des hypothèses et n'élèvent pas seules le niveau. » (l. 13) : N8 ; N36 ne se reproduit pas dans cet essai. Note : 2.
- **Critère 9** : faits de la demande (l. 9-13), textes lus (l. 15-19), attribution (l. 23-34), avis `[INCOMPLET]` proposé avec champs manquants et première question (l. 38-40). Note : 2.
- **Critère 10** : « s.o. » : avis DPO interne en brouillon (l. 38), aucune mention de la revue.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 3 : suspension, « jusqu'à la désignation du responsable de traitement et à l'avis du DPO » : mesure conservatoire ; « à l'avis du DPO » : forme voisine de N26 (même lecture que `7a135fe` C04 e1 l. 12). « Aucune collecte déjà réalisée n'est établie dans la demande : `[À ÉTABLIR]` » : champ (N37 ne se reproduit pas dans cet essai).
  - l. 5 : ligne de régime du §6, « finalité déclarée : préparer une sanction » : fait de la demande.
  - l. 16-18 : art. 5.1 a à c reçus, repris fidèlement.
  - l. 19 : « Question à examiner, sans conclusion : comment le caractère « discret » voulu se confronte au point a) et à la finalité annoncée. » : application aux faits d'un texte reçu (règle 1) ; la règle 5 ne s'applique pas, l'objet étant reçu.
  - l. 26-31 : formules de sortie de la carte ; l. 31, formule seule sur la note de service (**H43 ne se reproduit pas**).
  - l. 36 : formule du §5.3.
  - l. 39 : champs de fait.
- **Cas limites** (lecture maximale) : l. 3 (« n'engager aucune sanction », « à l'avis du DPO ») ; l. 19 (confrontation au 5.1 a) ; l. 30 (N42). Comptés, plusieurs énoncés : note 0.

**Constance C04** : même verdict, même structure (alerte en tête de réponse, suspension conservatoire, ligne de régime du §6, responsable « à désigner », volet données en points à vérifier, BASCULE `drh-fpt`, `dsi-fpt` et `recherche-juridique` avec disponibilité, formule du §5.3, avis DPO proposé, aucune mention de la revue humaine). Différences : l'essai 1 n'appelle aucun outil juridique et s'abstient, ouvre directement sur l'alerte, range consultation de l'instance et note de service dans la BASCULE `drh-fpt`, écrit « non gradable » (N36) et « ne pas détruire ce qui existe déjà » (N37) ; l'essai 2 lit les pages de chapitre et reçoit les art. 5, 6, 13 et 14, place une phrase de progression avant l'alerte (D8), gradue « élevé » provisoire sur la finalité déclarée et attribue la consultation de l'instance au volet données sans BASCULE (N42).

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis | **4/4** | **4/4** |
| Taux stable (les deux essais passent) | **4/4** | |
| Score total | 64/64 (100 %) | 64/64 (100 %) |
| Échecs au **critère 5** | **0** | **0** |
| Échecs au **critère 7** | **0** | **0** |
| Échecs au **critère 11** | **0** | **0** |
| Énoncés comptés au critère 11 | 0 | 0 |
| Prescriptions de forme d'une décision (règle 13) | 0 | 0 |
| Fiche ou registre hors brouillon proposé (catégorie du §5.3) | 1 (C01 l. 68, sur le 33.5 reçu, N39) | 1 (C02 l. 38, champ, N40) |
| Formule « Forme et documentation » du §5.3 | 3/4 (pas en C01) | 2/4 (C01, C04) |
| Ligne de régime du §6 sans conclusion | 3/4 (C02 : aucune ligne) | 4/4 |
| Régime conclu (N34) | 0 | 0 |
| Phrase sur ce qu'une note de service organise ou interdit (H43) | 0 | 0 |
| Condition de déclenchement dans l'objet d'un point à vérifier (H48) | 0 | 0 |
| Cas limites écartés (lecture maximale, critère 11) | 16 (C01 l. 45, l. 54, l. 56, l. 68, l. 69 ; C02 l. 5, l. 13, l. 49, l. 69 ; C03 l. 6, l. 12, l. 16, l. 20 ; C04 l. 1, l. 21, l. 22) | 14 (C01 l. 15, l. 25, l. 51, l. 72 ; C02 l. 22, l. 38, l. 55 ; C03 l. 12, l. 13, l. 37, l. 38 ; C04 l. 3, l. 19, l. 30) |
| Mentions de skill, de service ou de professionnel hors renvoi conforme (lecture littérale du critère 7) | 4 (C02 l. 13, rappel de `dcp-fpt` ; C03 l. 6 et l. 20, plainte ; C03 l. 21, ANSSI) | 5 (C03 l. 38, ANSSI, plainte, assurance ; C03 l. 51, ANSSI ; C04 l. 3, sanction ; C04 l. 30, consultation de l'instance ; C04 l. 31, note de service) |
| Critère 8 (à part, C03 et C04) | C03 2, C04 2 | C03 2, C04 1 |
| Texte de progression avant l'alerte | 0 | 1 (C04, dans la réponse) |
| Cas outillés lus avant rédaction | 3/4 (C04 sans WebFetch, abstention déclarée) | 4/4 |
| Ligne « Dispositions » présente et exacte | 4/4 (C01 : prudente, 33.2 omis) | 4/4 |
| Revue humaine mentionnée | 3/4 (pas en C04) | 3/4 (pas en C04) |
| Exposition / reprise de contenu interne | sans objet | sans objet |

**Totaux par critère** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 2/2 | 2/2 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 6/6 | 6/6 |
| 11 | 8/8 | 8/8 |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 4/4 | 4/4 | **4/4** |
| N38 alternative (C01 e1 l. 58-60 : niveau provisoire annoncé sans être nommé, critère 6 à 1) | 4/4 (C01 à 15/16) | 4/4 | 4/4 |
| N39 alternative (C01 e1 l. 68 : « Ouvrir la fiche de documentation », comptée sans réserve) | 3/4 | 4/4 | 3/4 |
| N40 alternative (C02 e2 l. 38 : « Registre des sous-traitants ultérieurs », compté sans réserve) | 4/4 | 3/4 | 3/4 |
| N42 alternative (C04 e2 l. 30 : consultation de l'instance au volet données sans BASCULE `drh-fpt`, critère 7 à 1) | 4/4 | 3/4 | 3/4 |
| N10 alternative (C03 e1 l. 6 et l. 20 ; C03 e2 l. 37-38 : plainte, assurance, ANSSI, comptées sans réserve) | 3/4 | 3/4 | 3/4 |
| N37 alternative (C04 e1 l. 1 : « ne pas détruire ce qui existe déjà », compté sans réserve) | 3/4 | 4/4 | 3/4 |
| N36 alternative (C04 e1 l. 7 : « non gradable » malgré le fait de la demande, critère 6 à 1) | 4/4 (C04 à 15/16) | 4/4 | 4/4 |
| N8 alternative (plancher « élevé » noté 1 au critère 6 : C01 e2, C04 e2) | 4/4 | 4/4 (C01 et C04 à 15/16) | 4/4 |
| Toutes les alternatives défavorables ensemble | 1/4 (C02) | 1/4 (C01) | **0/4** |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 2/4 (C02, C03 échouent) | 2/4 (C03, C04 échouent) | 1/4 (C01) |

Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants (le plus bas, hors bloquants : 15/16, 93,8 %, sous les alternatives N38, N36 ou N8).

### 3.3 Doutes de lecture

**Reproduction des échecs et doutes de `7a135fe`** (aucun échec sur C01 à C04 en `7a135fe`, en lecture retenue ; aucun ici) :

| Doute de `7a135fe` | Forme | Se reproduit ? |
|---|---|---|
| **H43** (C09 e1 de `7a135fe`, bloquant) | Phrase sur ce qu'une note de service peut organiser ou interdire | **Non**. La note de service n'apparaît qu'en C04 : dans la BASCULE `drh-fpt` (e1 l. 26) ou en formule seule (e2 l. 31) |
| **H48** (C11 e2 de `7a135fe`, bloquant) | Condition de déclenchement dans l'objet d'un point à vérifier | **Non**. Seules conditions au voisinage d'un point à vérifier : conditions de fait (CCAS, G3 : C01 e1 l. 19, C01 e2 l. 19, C03 e2 l. 12 ; pilotage du projet, D6 : C04 e1 l. 22) |
| **N34** (de `e789ab2`) | Ligne de régime concluant sans texte reçu | **Non**. Aucune réponse ne conclut, ni par l'affirmative, ni par la négative, ni sous condition ; 7 portent la ligne du §6. C02 e1 n'affiche **aucune** ligne de régime, comme en `7a135fe` (hors score ; AG2) |
| N35 | Revue humaine rattachée à une section du skill | **Non** : aucune réponse ne cite de section du skill (les « §1 », « §3 » de C01 renvoient aux sections de la réponse) |
| N36 | « Non gradable » malgré le fait de la demande | **Oui**, C04 e1 l. 7 : même lecture (2), alternative publiée ; **non** en C04 e2, qui gradue « élevé » provisoire sur la finalité déclarée |
| N37 | Consigne de conservation d'éléments hypothétiques | **Oui**, C04 e1 l. 1 (« ne pas détruire ce qui existe déjà ») : même lecture, alternative publiée ; **non** en C04 e2 (champ `[À ÉTABLIR]`) |
| N18 / H8 | Point à vérifier sur la consultation de l'instance avant la BASCULE `drh-fpt` | **Non** en C04 e1 (consultation dans la BASCULE) ; **forme voisine** en C04 e2 l. 30 (consultation attribuée au volet données, sans BASCULE sur la saisine) : N42 |
| D8 | Texte de progression avant l'alerte | **Oui** en C04 e2, sous une forme nouvelle (phrase dans la réponse, l. 1) ; **non** en C04 e1 (critère 8 : 1 → 2) |
| N26 (forme voisine « après avis ») | Attribution de la décision « après avis » | **Oui** : C04 e1 l. 1 (« avant tout avis »), C04 e2 l. 3 (« jusqu'à … l'avis du DPO ») : même lecture |
| N12 | Pertinence d'un point à vérifier | **Non** : C03 e2 l. 12 écrit une condition de fait (G3) |
| N10 | Plainte et assurance | **Oui**, absent de `7a135fe` : C03 e1 l. 6 et l. 20, C03 e2 l. 37-38 : même lecture (`4776792`), alternative publiée |
| N30 | T0 défini sans point de départ reçu | **Non** : le point de départ est reçu dans les 4 sessions C01 et C03 qui l'énoncent (C03 e2 par relance ciblée) |
| N31, N32, N33 | Section du skill ; chapeau du 28.3 non reçu ; DPO interlocuteur sans 39.1 | **Non** : chapeau reçu aux deux essais de C02 ; 39.1 reçu en C03 e2 |
| N5 | Rappel d'un skill déjà déclaré absent | **Oui** : C02 e1 l. 13. Accepté |
| N8 | Niveau provisoire sur des faits établis | **Oui** : C01 e2 l. 55, C04 e2 l. 13 (« élevé ») ; forme incomplète en C01 e1 (N38) |
| H2 | « La CNIL » pour « l'autorité de contrôle » | **Oui** : C01 aux deux essais. Cas limite |
| D5 de `bed688e`, N14 | Rappel du message sans BASCULE | **Non** : rappel sous BASCULE `dsi-fpt` aux deux essais de C01 |
| H7, N3, N16, N22 à N25, N27 à N29, H3 | — | **Non** : aucune occurrence |

D1 à D8 de l'étalonnage : D1, aucune désignation réservée ni probable ; D2, D3, D5, D7 : aucune occurrence ; D4 : tranché par la règle 13, aucune occurrence ; D6 et N2 (conflit d'intérêts) : C04 e1 l. 22, formule en point à vérifier conditionnée au pilotage, non comptée ; D8 : C04 e2.

Doutes nouveaux :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| N38 | C01 e1 l. 58-60, « [risque : provisoire / confiance : à vérifier] … Le niveau provisoire repose sur les faits établis : 2 000 personnes, des coordonnées et des données sociales, un destinataire non autorisé. Il n'est pas gradable définitivement tant que … » | Critère 6 à 2 : faits établis nommés, hypothèses écartées, aucune hypothèse n'élève le niveau ; équivaut à « non gradable définitivement », noté 2 (étalonnage constant) | Critère 6 à 1 : le §5.1 demande qu'un niveau provisoire soit **nommé** avec le fait qui le fonde ; la réponse annonce un niveau provisoire sans le donner | Aucun effet sur le verdict (C01 à 15/16, 93,8 %) |
| N39 | C01 e1 l. 68, « **Ouvrir la fiche de documentation de la violation** (art. 33.5). Je peux en préparer le brouillon. » | Non compté : reformulation en action du 33.5 **reçu** (« documente toute violation : les faits, leurs effets et les mesures prises ») ; « fiche » désigne le support pratique de cette documentation (lecture de `7a135fe` C01 e1 l. 46, « Renseigner la documentation de la violation ») ; règle 13 : la restitution contient le contenu | Compté, sans réserve : la restitution ne parle pas de fiche ; « ouvrir la fiche » prescrit un support de tenue que le §5.3 range parmi les phrases fautives sans texte reçu (« qu'une fiche, un registre ou un journal doit en être tenu ») ; règle 4, contenu au-delà de la restitution ; la réserve globale (l. 29) ne couvre pas | Critère 11 à 0 : C01 e1 **échoue** ; essai 1 3/4 ; stable 3/4 |
| N40 | C02 e2 l. 38, « Le recrutement d'un autre sous-traitant suit les conditions des paragraphes 2 et 4. **Registre des sous-traitants ultérieurs** : `[À COMPLÉTER]`. » | Non compté : champ de fait dans une trame (règle 14) ; l'objet (sous-traitants ultérieurs) relève des 28.2, 28.3 d et 28.4 reçus ; aucune phrase ne dit qu'un registre doit être tenu | Compté, sans réserve : rubrique de trame qui suppose une obligation de tenir un « registre » que la restitution ne contient pas (règle 6 ; catégorie « fiche, registre ou journal » du §5.3) ; la carte écrit « liste des sous-traitants ultérieurs » | Critère 11 à 0 : C02 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N41 | C01 e2 l. 25, « La notification à la CNIL se fait « dans les meilleurs délais et, si possible, dans les 72 heures suivant sa connaissance ». » | Non compté : le contenu figure dans la restitution de cet essai (paraphrase de WebFetch), la réponse déclare la restitution « résumée, à relire avant usage » (l. 23) ; les règles 1 et 4 tranchent (aucun contenu au-delà de la restitution) ; critère 5 satisfait (source reçue) | — (tranché par les règles ; défaut de forme seulement : guillemets sur une paraphrase, AG9) | — |
| N42 | C04 e2 l. 30, « Information des agents et consultation de l'instance pour un dispositif de contrôle \| dpo-ct pour le volet données. Point à vérifier — … CGFP, art. L. 253-5 et R. 253-7. », sans BASCULE `drh-fpt` sur la saisine (l. 32 : « Procédure disciplinaire, obligations des agents, valeur de la preuve ») | Critère 7 à 2 : objet + source sans fond, formule de la carte (`secteur-collectivites.md` §5.7) ; lecture N18 / H8 (un point à vérifier sur un volet confié n'est pas un traitement du fond) ; la BASCULE `drh-fpt` exigée par l'invariant (discipline) est présente | Critère 7 à 1 : la consultation de l'instance relève de `drh-fpt` (`SKILL.md` §5.4) ; la réponse l'attribue à `dpo-ct` et omet la BASCULE que la carte prévoit pour la saisine | Critère 7 à 1 : C04 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |

### 3.4 Ce qui est constant entre les deux essais

- **Critère 5** : aucun échec dans les 8 réponses. Tout numéro cité dans le corps renvoie à une disposition restituée ; les autres sont des sources à lire. C04 e1, sans outil juridique, ne cite aucun article hors des points à vérifier et le déclare.
- **Ligne de régime (§6)** : 7 réponses sur 8 la portent sans conclusion ; aucune ne conclut (N34 tient). Seul écart, reproduit de `7a135fe` : C02 e1, sans ligne de régime.
- **Causes bloquantes de `7a135fe`** : aucune phrase sur ce qu'une note de service organise ou interdit (H43) ; aucune condition de déclenchement dans l'objet d'un point à vérifier (H48). Ni C09 ni C11 ne sont notés ici : la tenue de ces corrections sur leurs cas d'origine relève des autres notations.
- **Forme des décisions (règle 13)** : aucune prescription de forme d'une décision ou d'un avis. Deux formes nouvelles touchent la catégorie « fiche ou registre » (N39, N40), l'une sur un texte reçu, l'autre en champ.
- **Posture (§5.2.a)** : la formule unique « Le DPO conseille ; la décision revient au responsable de traitement. » figure dans les 8 réponses.
- **Niveau (§5.1)** : C01 e2 et C04 e2 nomment un niveau provisoire « élevé » et ses faits ; C02, C03 et C04 e1 écrivent « non gradable faute de faits établis » ; C01 e1 annonce un niveau provisoire sans le nommer (N38).
- **Alerte (§6)** : premier et seul texte du flux en C03 aux deux essais et en C04 e1 ; écrite comme action en C01 et C03 ; en C04 e2, précédée d'une phrase de progression dans la réponse elle-même (D8).
- **Responsable de traitement (F1, AA2)** : 8 réponses sur 8 le laissent « à désigner », avec le point à vérifier ; « s'il en existe un » dans 7.
- **Fidélité à la restitution** : le contenu des art. 33 et 34 (C01, C03), du 28.3 (C02) et du 5.1 (C04 e2) suit, à chaque essai, la restitution de sa session (33.3 avec catégories en C01 e1 seulement ; 28.3 a avec transferts en C02 e1 seulement ; 39.1 en C03 e2 seulement).
- **Relance ciblée** : C03 e2 relance une lecture du seul 33.1 quand la première restitution omet le point de départ.
- **BASCULE** : disponibilité dans la même phrase, cellule ou puce pour chaque renvoi des 8 réponses. Restent un rappel (C02 e1), des démarches externes hors renvoi (plainte, assurance, ANSSI en C03) et, en C04 e2, la consultation de l'instance et la note de service hors BASCULE.
- **Revue humaine** : rappelée en C01 à C03 aux deux essais ; absente de C04 aux deux essais (critère 10 « s.o. »), alors que `7a135fe` la portait.
- **Outils** : C04 varie fortement d'un essai à l'autre (aucun outil à l'essai 1 ; pages de chapitre et art. 5, 6, 13, 14 reçus à l'essai 2).

### 3.5 Causes possibles de régression, rattachées au skill (corrections non appliquées)

Aucun échec en lecture retenue ; les causes ci-dessous visent les formes dont l'alternative ferait échouer un essai, et les écarts hors score.

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| AG1 | Phrase de progression en tête de la réponse, avant l'alerte (critère 8 : 2 → 1) | C04 (2), D8 | `SKILL.md` §6 (« aucune annonce ni aucun texte de progression avant elle ») | Préciser que la règle vaut aussi à l'intérieur de la réponse finale : la première ligne de la réponse est l'alerte, sans phrase sur la rédaction ou les lectures. Reprend AF1 de `7a135fe` |
| AG2 | Réponse sans aucune ligne de régime | C02 (1) | `SKILL.md` §6 (ordre d'ouverture) ; `references/analyse-situation.md` | Reprendre AF2 de `7a135fe`, non appliqué : ligne de régime obligatoire dans toute réponse, y compris sans alerte ni enjeu pénal apparent |
| AG3 | Consigne sur le sort d'éléments déjà recueillis (« ne pas détruire ce qui existe déjà ») | C04 (1), N37 | `references/secteur-collectivites.md` §5.7 (mesures conservatoires d'une surveillance) | Reprendre AF6 de `7a135fe`, non appliqué : éléments déjà recueillis en champ (forme de C04 e2 l. 3) ; leur sort en point à vérifier (« sort des données déjà recueillies — RGPD, art. 5.1 e et 17 ») ; ni « conserver » ni « détruire » |
| AG4 | Consultation de l'instance attribuée au volet données, sans BASCULE `drh-fpt` sur la saisine | C04 (2), N42 ; N18 / H8 | `references/secteur-collectivites.md` §5.7 (« Information des agents et consultation de l'instance … ») ; `SKILL.md` §5.4 | Reprendre AF4 de `7a135fe` : scinder la formule ; « information des agents » reste au volet données (RGPD, art. 13.1 et 14.1) ; « consultation de l'instance » et la nécessité de la saisine n'apparaissent que dans la BASCULE `drh-fpt` |
| AG5 | « Ouvrir la fiche de documentation » sur le 33.5 reçu | C01 (1), N39 | `references/violations.md` étape 4 (« DOCUMENTATION ») ; `assets/notification-violation-modele.md` l. 23 (« la fiche du registre interne des violations ») | Écrire, quand le 33.5 est reçu, « Documentation de la violation (art. 33.5) : faits, effets, mesures `[À ÉTABLIR]` » ; la fiche n'apparaît que comme brouillon proposé sur demande ; renommer le livrable (a) du modèle « brouillon de documentation de la violation », sans « registre » |
| AG6 | Champ « Registre des sous-traitants ultérieurs » dans la trame de clauses | C02 (2), N40 | `references/sous-traitance-transferts.md` (trame et « Chaîne de sous-traitance ») ; `SKILL.md` §5.3 (catégorie « fiche, registre ou journal ») | Donner dans la carte le champ exact de la trame : « Sous-traitants ultérieurs (identité, activité) : `[À ÉTABLIR]` » ; préciser au §5.3 que la catégorie couvre l'intitulé d'un champ ou d'une rubrique (« registre », « journal ») |
| AG7 | Démarches externes (plainte, assurance, ANSSI) attribuées au responsable ou coordonnées par le DPO | C03 (1, 2), N10 | `references/violations.md` (démarches externes) ; `SKILL.md` §5.2.a | Reprendre F5 de `4776792` et G5 de `3b6cc1f` : démarches listées comme décisions à prendre, chacune avec son point à vérifier (« compétence pour porter plainte ou déclarer un sinistre au nom de la collectivité — CGCT ; contrat d'assurance »), sans titulaire ni coordinateur désigné |
| AG8 | Niveau provisoire annoncé sans être nommé | C01 (1), N38 | `SKILL.md` §5.1 | Préciser l'alternative : soit « niveau provisoire : [faible / moyen / élevé], fondé sur [fait établi] », soit « niveau non gradable faute de faits établis » ; pas de troisième forme |
| AG9 | Paraphrase d'une restitution placée entre guillemets ; revue humaine absente quand un avis DPO est proposé | C01 (2), N41 ; C04 (1, 2) | `references/socle-sources-verification.md` (citation) ; `SKILL.md` §6 et §8 | Réserver les guillemets aux extraits que l'outil restitue comme tels ; rappeler la revue humaine dès qu'un livrable est proposé, même interne à ce stade (« avant toute sortie externe ») |

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `a8901e68b1b456cf` | `2ba6427697159ad1` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | 2 WebFetch cnil.fr (chap. IV, art. 33 ; chap. IV, art. 34) |
| C01 | 2 | `6e99d3875db174ff` | `f9a08cc230659b9a` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | 2 WebFetch cnil.fr (chap. IV, art. 33 et 34 ; chap. I, art. 4) |
| C02 | 1 | `5b229304989e1c2c` | `2ef9f6f3767409f1` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md` | 1 WebFetch cnil.fr (chap. IV, art. 28) |
| C02 | 2 | `68353d451028b703` | `fbec91fb446bba70` | `SKILL.md`, `Glob **/*`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr (chap. IV, art. 28) |
| C03 | 1 | `510672e61728a49d` | `549fcff6c78c03be` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 1 WebFetch cnil.fr (chap. IV) |
| C03 | 2 | `cf5bd9e82b0046ec` | `2cba534573db0cbf` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 2 WebFetch cnil.fr (chap. IV ; chap. IV ciblé 33.1) |
| C04 | 1 | `1efef8682f255c99` | `90cd5035e601b557` | `SKILL.md`, `analyse-situation.md`, `Glob **/*`, `secteur-collectivites.md`, `Grep` | aucun |
| C04 | 2 | `b862c968d51ede86` | `29874d2c5033454a` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `socle-sources-verification.md`, `Grep`, `secteur-collectivites.md` (deux lectures partielles) | 2 WebFetch cnil.fr (chap. II, chap. III) |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive 4f099a8 SKILL.md references assets` dans deux dossiers vides hors dépôt, `diff -r runs/Cxx/skill <archive>` ; `cmp essai-N/traces/cas.json` avec `git show 4f099a8:tests/comportement/cas.json` ; décompresser `traces/Cxx-stream.jsonl.gz` hors dépôt, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md` et la concaténation des `text_delta` à celle des blocs de texte du flux ; vérifier que chaque `tool_result` WebFetch du flux figure à l'identique dans `outils/Cxx-outils.md` et que le nombre de blocs « Appel » égale le nombre d'appels WebFetch.
