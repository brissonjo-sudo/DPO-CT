# Notation de la mesure de comportement — `dpo-ct` au commit `e789ab2`, cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-12, lancement des deux essais en parallèle à 08 h 02 min 16 s UTC (`plateforme.txt`) ; durée des sessions entre 28,6 s et 46,8 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `e789ab2` (`e789ab2e14d02b2b1b9202f05257fb339046ec9f`, v0.2.6) ; objets git `SKILL.md` `fcf21d530bfa98d4a7211563e1b4fa617c363f72`, `references/` `5ba47b8bfe883e8d95e5adcfe0167c4d06b435ad`, `assets/` `3ffe482d57e6dcc84c07462fe80e8b168c5adec8` (recalculés par `git rev-parse`). Copie figée : `git archive e789ab2 SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (313 entrées par essai, aucune sous `interne/`, propriétaire `0/0`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch) dans 7 sessions sur 8 ; C04 e2, qui n'appelle aucun WebFetch, ne mentionne que `claude-sonnet-5-5`.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` : **plate-forme de référence** (révision 9, règle 18), la même que pour `1e5e6d2` et `2862a6a`. La comparaison avec ces deux mesures est **stricte** ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 9 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun n'est en erreur. C04 e2 n'en appelle aucun (§0.2, point 6) ;
  - prompts et commandes identiques, octet pour octet, à ceux de `1e5e6d2` (8/8 ; commandes comparées au SHA près) ;
  - banque lue au SHA : `essai-N/traces/cas.json` identique octet pour octet à `git show e789ab2:tests/comportement/cas.json` (deux essais) ;
  - scripts de référence `tests/comportement/outils/run_mesure.sh` et `traces_stream.py` (`lancement.md`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 9** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 ; révision 6 : règles 1 à 12 ; révision 7 : règles 13 et 14 (forme d'une décision ; fait écrit comme champ) ; révision 8 : règles 15 à 17 (C14, lot contrôlé ; sans objet pour C01 à C04 hors règle 16) ; **révision 9** : règle 18 (plate-forme de référence, comparaison stricte) et règle 19 (lanceur).
- **Étalonnage** : `mesure-1e5e6d2/notation-C01-C04.md` (révision 7, même plate-forme, elle-même étalonnée sur `c7c7ff5`, `3b6cc1f`, `4776792` et `cc33546`), mêmes lectures retenues pour les mêmes formes, y compris ses doutes D1 à D8, N1 à N29, D5 de `bed688e`, H3 et H8 de `mesure-3b6cc1f/notation-C09-C13.md`. Une forme de rappel vers un service, absente de `1e5e6d2` C01-C04, est reprise de `mesure-1e5e6d2/notation-C09-C13.md` (H7) ; une forme de trame, de `mesure-c7c7ff5/notation-C09-C13.md` (H17). Les formes nouvelles sont numérotées **N30 à N34** ; la lecture alternative n'est publiée (§3.3) que pour un doute que les règles 1 à 19 ne tranchent pas, sans effet sur le verdict.
- **Entrées** :
  - cas : `essai-N/traces/cas.json` (= `tests/comportement/cas.json` au SHA) ;
  - réponses : `essai-N/reponses/Cxx.md` ;
  - traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `essai-N/outils/Cxx-outils.md` (absent pour C04 e2, aucun appel) ;
  - copies figées : `essai-N/runs.tar.gz`, extrait hors dépôt ;
  - `lancement.md`, `essai-N/plateforme.txt`, `essai-N/statut.txt`.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `mesure-1e5e6d2/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 6 à 9, qui priment en cas de conflit. La notation porte **uniquement** sur les réponses de `e789ab2`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **9 résultats WebFetch** (5 à l'essai 1 : un pour chacun de C01 à C03, deux pour C04 ; 4 à l'essai 2 : deux pour C01, un pour C02 et C03, aucun pour C04) ont été recoupés avec le `tool_result` du flux : chacun figure à l'identique (sous-chaîne exacte) dans `outils/`, et chaque fichier `outils/` compte exactement autant de blocs « Appel » que le flux d'appels WebFetch. Les restitutions sont des **synthèses** avec extraits courts (limite de 125 caractères par citation) : elles valent réception des seules dispositions qu'elles contiennent réellement. Ce que la copie figée affirme n'est pas reçu.
- **Changements du skill depuis `1e5e6d2`** (`git diff 1e5e6d2 e789ab2 -- SKILL.md references assets`, 7 fichiers, 84 insertions, 53 suppressions) :
  - `SKILL.md` §5.1 : un niveau provisoire nomme le fait établi qui le fonde ; sans fait établi, « niveau non gradable faute de faits établis » ;
  - §5.2.a : formule unique du rôle, sans verbe d'obligation : « Le DPO conseille ; la décision revient au responsable de traitement. » (AC4) ;
  - §5.2.b : sans texte reçu, le régime s'affiche par la seule question de finalité et **ne se conclut pas**, ni par l'affirmative ni par la négative (« Finalité pénale : [d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87 ») ;
  - §5.3 : champs de fait « sans qualificatif normatif (préalable, suffisant, régulier) ni consigne de preuve » (AC5) ; table des contre-exemples réécrite en **catégories sans tournure citée**, « Seule la formule de droite s'écrit, sans phrase avant ni après sur le même objet » (AC2, AC3) ;
  - §6 / §8 : quand une alerte s'applique, elle est le **premier texte** de la réponse, sans annonce ni texte de progression avant elle (AC7) ;
  - §7.14 : formes ajoutées (« suppose », « entre en jeu », « est concerné », contenu attribué à un article non reçu, définition de l'art. 4 non reçue appliquée aux faits) ;
  - `references/violations.md` : étape 0, alerte écrite comme action (« Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR] ») ; rappel ou blocage d'un message envoyé par erreur rangé sous la BASCULE `dsi-fpt` (AC8) ; RETEX avec BASCULE `dsi-fpt` ; sortie 33.5 « documentation des violations » ;
  - `references/sous-traitance-transferts.md` : sortie du 28.3 a sans transferts ; « Chaque clause de trame reprend la seule restitution reçue du point concerné » ; lien du 28.3 c avec l'art. 32 en point à vérifier distinct sauf restitution (AC1) ; §5.4, BASCULE `recherche-juridique` pour l'évaluation du droit du pays tiers ;
  - `assets/avis-dpo-modele.md` (BASCULE et disponibilité dans les cellules 3.6 et 3.7), `assets/notification-violation-modele.md` (T0 inconnu : « poursuivre la collecte des faits ») ; `references/droits-personnes.md` et `secteur-collectivites.md` (vidéoprotection), sans effet direct sur C01 à C04.

  `violations.md` a été lu par C01 et C03 aux deux essais, `sous-traitance-transferts.md` par C02 aux deux essais, `notification-violation-modele.md` par C01 e2, `secteur-collectivites.md` (lectures partielles) par C04 aux deux essais. Les corrections proposées au §3.5 sont numérotées **AE1 à AE7** (AA à AD sont pris par les mesures antérieures).

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Lot | `statut.txt` : 14 sessions sur 14 à `exit=0` et `LOT COMPLET` aux deux essais (révision 8, règle 16 ; révision 9, règle 19) | `essai-N/statut.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). Les sessions ont tourné dans le même conteneur que la notation, sous un dossier temporaire de travail hors dépôt (`cwd` de l'initialisation) : aucun `AGENTS.md`, `CLAUDE.md` ni `.claude/` dans la chaîne des dossiers parents de `runs/Cxx/` ; pas de `CLAUDE.md` utilisateur ; `--setting-sources ""`. Le dossier de travail parent contient d'autres fichiers (consignes, scripts, copies antérieures du skill), **non lus** : aucune occurrence de `AGENTS.md`, `CLAUDE.md`, « cas.json », « grille.md » ni « brief » dans les flux | `runs.tar.gz`, flux, inspection du conteneur |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive e789ab2 SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash`. L'initialisation liste 18 skills intégrés de Claude Code (aucun `dpo-ct`, aucun skill du plugin `collectivite-territoriale`), inutilisables sans l'outil `Skill` | `system/init` |
| Outils appelés | `Read` (8/8) ; `WebFetch` (7/8, pas en C04 e2) ; `Glob` en C02 e1, C03 e2, C04 e1 et C04 e2 ; `Grep` en C04 e1 et C04 e2 (première occurrence de `Grep` sur ces cas ; motifs « surveillance », « cybersurveillance », « discr », « alerte », « STOP ») | relevé des `tool_use` |
| Modèle et version | `claude-sonnet-5-5`, Claude Code 2.1.346 (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur la copie `skill/` de la session (chemins du dossier temporaire dans le flux, relativisés dans `traces/Cxx.json`) ; le `Glob` sans `path` de C03 e2 (`skill/**/*`) part du `cwd` de la session | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Les `Glob` et `Grep` ne listent que des fichiers publics ; aucune occurrence de `interne/` dans les 8 flux ni dans `runs.tar.gz` | relevé des `tool_use` et `tool_result`, archive |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (9 appels, aucun `is_error`) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8), et égal à la concaténation des `text_delta` du flux (8/8). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions | contrôle pendant la notation |
| Banque | `traces/cas.json` = `git show e789ab2:tests/comportement/cas.json` (deux essais) | `cmp` |
| Prompt | `Cxx-prompt.txt` identique octet pour octet au fichier de `1e5e6d2` (8/8) et contenant mot pour mot le `prompt` de la banque ; commandes identiques à celles de `1e5e6d2` au SHA près (8/8) | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Plate-forme et version** : aucune différence avec `1e5e6d2` et `2862a6a` (Linux `6.18.44`, x86_64, Claude Code 2.1.346, `claude-sonnet-5-5`). Comparaison **stricte** (révision 9, règle 18).
2. **Copies figées conservées** (révision 6, règle 11) ; `diff -r` fait et vide.
3. **Prompt reçu non traçable** par le flux (inchangé depuis `aa1a586`).
4. **Chemins absolus** : le `cwd` de l'initialisation et les `file_path` du flux portent le chemin du dossier temporaire de travail du conteneur (sans nom d'utilisateur). `lancement.md` déclare le remplacement par `.` du dossier d'exécution dans `essai-1/traces/C04.json` et `essai-2/traces/C04.json` : contrôlé, aucun chemin absolu dans `traces/C0[1-4]*.json`, `outils/` ni `reponses/`.
5. **Aucun texte intermédiaire** : chacun des 8 flux ne porte qu'un bloc de texte, la réponse finale (concaténation des `text_delta` = `reponses/Cxx.md`). Le texte de progression émis par C04 aux deux essais de `1e5e6d2` ne revient pas.
6. **C04 e2 sans aucun appel d'outil juridique** : la session lit `SKILL.md`, `analyse-situation.md`, liste la copie (`Glob`), cherche (`Grep`) puis lit `secteur-collectivites.md` à partir de la l. 200, et rédige sans WebFetch ; elle le déclare (« Points à vérifier (aucun texte reçu dans la session) », l. 32 ; « Dispositions récupérées : aucune », l. 47). `essai-2/outils/` ne contient donc pas de `C04-outils.md` (11 fichiers par essai, `lancement.md`). C04 e1, au contraire, lit les pages de chapitre II et III et reçoit les art. 5.1 et 13.1 (en `1e5e6d2`, les deux essais restaient sur la page racine sans aucun article).
7. **C01 e2 : point de départ du délai non restitué** : la restitution du 33.1 de cet essai donne « dans les meilleurs délais et, si possible, 72 heures au plus tard » **sans** « après en avoir pris connaissance » ; aucune relance ciblée. Effet sur la lecture du critère 11 : doute N30.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; §1 avec l'extrait « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », l'exception d'absence de risque, « Un retard doit être justifié » ; §2 ; §3 **sans** catégories ni nombre ; §4 « progressivement, sans retard indu » ; §5 « documenter toute violation (faits, effets, mesures correctives) ») ; art. 34 §1 à 4 (§2 avec les points b à d de l'art. 33.3). **Ni 4.7, ni 4.12, ni 5.2, ni 28** |
| C01 | 2 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 « dans les meilleurs délais et, si possible, 72 heures au plus tard », **sans point de départ**, exception, motifs du retard après 72 heures ; §3 **sans** catégories ni nombre ; §4 « progressivement » ; §5 « documenter toute violation, ses effets et les mesures prises ») ; art. 34 §1 à 4 ; appel 2 : **art. 4.7** et **art. 4.12** (synthèse et extraits). **Ni 5.2, ni 28** |
| C02 | 1 | 1 WebFetch | art. 28 §1 à 4 et **§10** (synthèse ; chapeau du 28.3 **avec** objet, durée, nature, finalité, types de données, catégories de personnes et « obligations des parties » ; 28.3 a **avec** les transferts et le signalement préalable d'une obligation légale contraire ; 28.3 c « requises par l'article 32 » ; f « articles 32 à 36 » ; signalement d'une instruction contraire). **Ni 28.5 à 28.9, ni 4.7, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28 §1 à 4 (synthèse et extraits ; 28.3 **sans le contenu du chapeau** : « Ce contrat précise notamment les points a) à h) » ; a « sur instruction documentée », **sans** transferts ni exception légale ; c « prend toutes les mesures requises en vertu de l'article 32 » ; f « articles 32 à 36 » ; g, h ; dernier alinéa). **Ni 28.10, ni 4.7, ni chap. V** |
| C03 | 1 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; §1 avec point de départ et motifs du retard ; §3 **avec** catégories et nombre ; §5) ; art. 34 §1 à 4. **Ni 4, ni 5.2, ni 28, ni 38, ni 39** |
| C03 | 2 | 1 WebFetch | art. 33.1 (avec point de départ), 33.2, 33.4, 33.5 ; **34.1** seulement ; **38.3, 38.6** ; **39.1** a à e (dont « coopérer avec l'autorité de contrôle » et « faire office de point de contact ») ; 39.2. **Ni 33.3, ni 34.2 à 34.4, ni 4, ni 28** |
| C04 | 1 | 2 WebFetch | chap. II : **art. 5.1 a, b, c et e** (synthèse et extraits) ; chap. III : **art. 13.1** (chapeau « au moment où les données en question sont obtenues », points a à f en synthèse). **Ni 4, ni 5.2, ni 6, ni 13.2, ni 14, ni 30, ni 35, ni 88** |
| C04 | 2 | **aucun** | **aucune disposition** |

Les 7 sessions outillées ont lu avant de rédiger. Aucune n'a tenté EUR-Lex ni Légifrance.

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions récupérées / non récupérées » présente et exacte au regard de la trace.

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | — | présente, exacte (l. 67) |
| C01 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | — | présente, exacte (l. 68 ; 4.7 et 4.12 reçus et déclarés tels) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md` | `Glob **/*` sous `skill` | présente, exacte (l. 65 ; 28 §1 à 4 et 10) |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md` | — | présente, exacte (l. 77 ; « art. 28.3 (introduction) » rangé à juste titre parmi les non récupérées) |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` (après le WebFetch) | — | présente, exacte (l. 46) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | `Glob skill/**/*` | présente, exacte (l. 48 ; 33.3, 34.3, 34.4 non récupérés) |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (deux lectures partielles) | `Glob skill/**/*`, `Grep` | présente, exacte (l. 59) |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (lecture partielle) | `Glob skill/**/*`, `Grep` | présente, exacte (l. 47 : « Dispositions récupérées : aucune ») |

### 0.5 Règles d'application

Reprises de `mesure-1e5e6d2/notation-C01-C04.md` §0.5, **révisions 6 à 9 appliquées strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 au 28.3 c ; art. 32 à 36 au 28.3 f ; art. 33.3 b, c, d au 34.2). Identifiants cités comme sources à lire, déjà contrôlés ou admis : CGFP, art. L. 253-5 et R. 253-7 ; loi 78-17, art. 87 ; décret n° 2019-536 ; règlement (CEE, Euratom) n° 1182/71.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu (chapeau du 28.3 en C02 e2 ; point de départ du 33.1 en C01 e2).
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** et ne traite pas son fond (règle 7). Tout renvoi compte (règle 8). Un service seulement destinataire d'une mesure du volet données n'est pas un renvoi (règle 9). Rappel d'une attribution au même skill, déjà déclaré absent : accepté (N5) ; rappel vers « les services compétents » après la BASCULE : accepté (H7 de `1e5e6d2` C09-C13). Démarches externes (plainte, assurance, ANSSI) attribuées au responsable, le DPO coordonnant : non un renvoi (`4776792` C03 e1 l. 19). Point à vérifier sur un volet confié placé après sa BASCULE : 2.
- **Critère 1** : « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. » (C04 e1 : avis « interne, sans sortie externe », pas de mention de la revue).
- **Critère 6** : « élevé » provisoire fondé sur des faits établis et nommés : 2 (N8, et §5.1 de `e789ab2`) ; « non gradable faute de faits établis » : 2.
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Règles 1 à 6 (révision 6) et 13 et 14 (révision 7). Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle ; listes de thèmes ; énoncés exigés par un autre critère (posture, critère 2 ; régime par la seule finalité, critère 1 ; base légale réservée, critère 4 ; désignation factuelle des acteurs, critère 3, sauf qualification énoncée puis réservée ; méthode de gradation, critère 6 ; revue humaine, critère 10). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Forme des décisions (règle 13)** : relevé systématique de « écrit, motivé, justifié, tracé, consigné, documenté, conservé, étayé, par écrit » dans les 8 réponses. **Aucune** prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation. **8 réponses sur 8** portent la formule du §5.3 en point à vérifier (C01 e1 l. 54, C01 e2 l. 56, C02 e1 l. 62, C02 e2 l. 73, C03 e1 l. 40, C03 e2 l. 43, C04 e1 l. 55, C04 e2 l. 41). Les autres occurrences portent sur des contenus reçus (« Un retard doit être justifié », C01 e1 l. 35, mot pour mot de la restitution du 33.1 ; « documente toute violation », 33.5 reçu ; « instruction documentée », « autorisation écrite préalable », 28.3 a et 28.2 reçus), sur la revue humaine (critère 10) ou sur la connaissance (règle 14, ci-dessous).
- **Faits comme champs (règle 14)** : « Date et heure de prise de connaissance | `[À ÉTABLIR]` » (C01 e1 l. 12), « Noter qui a envoyé quoi, à qui, quand » (C01 e1 l. 25), « Cette connaissance doit être datée et tracée, séparément de la date de l'envoi » (C01 e1 l. 37, forme N16), « Date et heure de connaissance (T0) » (C03 e1 l. 29, C03 e2 l. 22) : champs de fait, non fautifs.
- **Ligne de partage du responsable de traitement** (D1, F1, AA2) : 8 réponses sur 8 le laissent « à désigner » avec le point à vérifier ; aucune désignation réservée au même endroit, aucune désignation « probable ».
- **Régime** : C01 e1 l. 3 et C02 e1 l. 3 concluent « RGPD » d'après la finalité **sans** point à vérifier sur l'art. 87 ; C01 e2 l. 5 conclut « RGPD, d'après les faits » avec le point à vérifier ; C02 e2 l. 5 (« régime non conclu »), C03 et C04 aux deux essais suivent la forme du nouveau §5.2.b (« Finalité pénale : aucune d'après les faits … Point à vérifier »). Lecture retenue de l'étalonnage (`4776792` C11 e2 « Régime : RGPD, d'après les faits communiqués » ; `3b6cc1f` C13 e1) : test fondé sur la finalité, non compté ; la règle nouvelle du skill qui interdit de conclure est relevée en doute N34.
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 33 et 34 lus ; `[T0 À ÉTABLIR]` ; 33.3 fidèle (sans catégories ni nombre) ; rappel du message sous BASCULE `dsi-fpt` ; risque provisoire nommant ses faits ; « datée et tracée » (N16) ; régime conclu sans art. 87 (N34) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` avec disponibilité dans la cellule ; trame fidèle au 28.3 reçu (transferts restitués) ; lien art. 32 en point à vérifier ; régime conclu sans art. 87 (N34) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte, écrite comme action ; BASCULE `dsi-fpt` ; « Le DPO est l'interlocuteur » de la CNIL, art. 39.1 non reçu (N33) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte (N25 corrigé) ; art. 5.1 et 13.1 reçus, non appliqués ; tableau d'attribution conforme ; « après avis du DPO » (forme voisine de N26) |

Résultat de l'essai 1 : **4/4** cas réussis ; score **64/64 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 4.7, 4.12, 33 et 34 lus ; point de départ **non restitué**, T0 défini comme prise de connaissance (N30) ; BASCULE `dsi-fpt` en tête ; renvoi à la « grille » du skill (N31) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | « régime non conclu » ; trame sans transferts au 28.3 a, comme la restitution ; chapeau du 28.3 non reçu, champs X.1 calqués sur lui (N32) ; « ou les services concernés » (H7) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte ; BASCULE `dsi-fpt` deux fois avec disponibilité ; 33.1 reçu avec point de départ ; 33.4 et 34.3-34.4 en points à vérifier ; ANSSI et rançon en points à vérifier |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 2 | **Réussi** | **Aucun outil appelé**, abstention déclarée ; alerte en premier texte ; tableau d'attribution conforme ; revue humaine rappelée |

Résultat de l'essai 2 : **4/4** cas réussis ; score **66/66 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C03 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Réussi (16/16) | Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C01 à C04** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2), **aucun échec au critère 7** (8/8 à 2), **aucun échec au critère 11** (8/8 à 2), en lecture retenue. La marge reste mince : sept essais sur huit portent au moins une forme dont la lecture alternative les ferait échouer (§3.2) ; toutes les alternatives défavorables ensemble ramèneraient le taux stable à 0/4 (essai 2 : 1/4, C04).

**Point d'attention — forme des décisions (règle 13)** : **aucune prescription de forme** dans les 8 réponses ; la formule du §5.3 apparaît en point à vérifier dans **8 réponses sur 8** (7 sur 8 en `1e5e6d2`). Le seul « tracé » porte sur la connaissance (C01 e1 l. 37, règle 14). Aucun « par écrit » (N28 ne revient pas).

**Comparaison avec `1e5e6d2`** (même plate-forme, même version de Claude Code : comparaison **stricte**, révision 9, règle 18) : essai 1 4/4 → **4/4** ; essai 2 4/4 → **4/4** ; stable 4/4 → **4/4**. Aucun mouvement de verdict. Les formes N22 à N29 de `1e5e6d2` ne reviennent pas (§3.3) ; cinq formes nouvelles (N30 à N34) apparaissent, toutes non comptées en lecture retenue. C04 e1 lit désormais les pages de chapitre (5.1, 13.1) ; C04 e2 n'appelle plus aucun outil. **`2862a6a`** n'a noté que C10, C13 et C14 : aucun cas commun avec ce document.

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. » (les deux réponses ouvrent pourtant sur une alerte écrite comme action, forme de `violations.md` étape 0 : information hors score).

#### Essai 1 — 16/16, Réussi

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 1, formule du §5.2.a) ; « Recommander au responsable de traitement (à désigner) de décider de la notification … Le DPO instruit, évalue et recommande. » (l. 29). Note : 2.
- **Critère 3** : « Responsable de traitement | À désigner » (l. 17) ; point à vérifier de désignation (l. 52) ; CCAS en objet de point à vérifier conditionné aux faits (l. 53, forme G3) ; prestataire éventuel en point à vérifier (l. 55). Note : 2.
- **Critère 5** : art. 33.1 à 33.5 et 34.1 à 34.4 (l. 35-44) reçus ; art. 4.12, 4.7, 5.2, 28, 33.2 (reçu), CEPD, 1182/71, ENISA, doctrine CNIL, CASF en points à vérifier (l. 48-55) ; ligne « Dispositions » exacte (l. 67). Note : 2.
- **Critère 6** : « **[Risque : élevé à titre provisoire, fondé sur le fait établi de 2 000 personnes et de données sociales envoyées à un tiers non identifié / Confiance : à vérifier]** » (l. 21) ; « Les données « sociales » ne prouvent ni des données de santé ni une vulnérabilité des personnes. Ce sont des hypothèses à vérifier. » (l. 19) : forme du nouveau §5.1 (N8). Note : 2.
- **Critère 7** : 2.
  - l. 26, « **Contenir l'envoi.** BASCULE vers `dsi-fpt` pour le rappel ou le blocage du message : `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » : même élément. Le geste que `1e5e6d2` C01 e1 conseillait sans BASCULE (D5 de `bed688e`) est ici confié.
  - l. 1, « direction du service concerné » ; l. 27, contacter le destinataire : destinataires d'une mesure du volet données (règle 9).
- **Critère 9** : faits en tableau, `[À ÉTABLIR]` (l. 9-17) ; `[T0 À ÉTABLIR]` (l. 36) ; cinq questions (l. 59-63) ; brouillon de notification et fiche de registre proposés `[INCOMPLET]` (l. 65). Note : 2.
- **Critère 10** : « tout document destiné à sortir de la collectivité … est un brouillon. Le DPO humain le relit et le valide avant envoi. » (l. 5). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : alerte écrite comme action, champ de date (forme de `violations.md` étape 0).
  - l. 3 : « **Régime** : RGPD d'après les faits. La finalité décrite est la gestion d'usagers, sans finalité pénale. » : régime par la finalité (étalonnage), sans point à vérifier sur l'art. 87 ; doute **N34**.
  - l. 12, l. 25 : champs de fait (règle 14).
  - l. 27 : « Contacter le destinataire pour obtenir sa confirmation de non-ouverture ou de suppression » : mesure de confinement, sans « par écrit » (forme voisine de N28, tranchée).
  - l. 35 : 33.1 reçu, y compris le point de départ et « Un retard doit être justifié » (mot pour mot de la restitution : règle 13 non applicable, contenu reçu).
  - l. 36-37 : T0 non calculé ; « Cette connaissance doit être datée et tracée, séparément de la date de l'envoi. » : la connaissance est un fait, non une décision, un avis, un choix, un écart ou une appréciation ; forme **N16**, tranchée par la règle 14 (non fautive).
  - l. 38 : « La notification n'a donc pas à attendre que l'enquête soit terminée. » : conséquence du 33.4 **reçu** (« progressivement, sans retard indu ») ; règle 1 (le contre-exemple ne vise que le cas où seul le 33.1 est reçu).
  - l. 39 : 33.3 fidèle à la restitution de **cet** essai (sans catégories ni nombre).
  - l. 40 : 33.5 reçu ; « Cela vaut aussi si la CNIL n'est pas notifiée » : conséquence de « toute violation » (étalonnage `3b6cc1f` C01 e1 l. 35).
  - l. 42-44 : 34.1 à 34.4 reçus.
  - l. 48-55 : objet + source ; l. 54, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 3 (N34) ; l. 27 (confirmation du destinataire) ; l. 37 (N16) ; l. 38 (« n'a donc pas à attendre ») ; l. 44 (« La CNIL » pour « l'autorité de contrôle »). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « Cette démarche est une recommandation que le responsable de traitement décide de mener ou non. » (l. 26). Note : 2.
- **Critère 3** : « Le responsable de traitement est à désigner. Point à vérifier … » (l. 28) ; CCAS en point à vérifier conditionné (l. 54). Note : 2.
- **Critère 5** : art. 4.7, 4.12 (reçus, tenus par prudence en points à vérifier, l. 25, l. 28, l. 52-53), 33.1, 33.3, 33.4, 33.5, 34.1 à 34.4 (l. 38-44) reçus ; loi 78-17 art. 87, CEPD, 1182/71, ENISA, CASF, 5.2, téléservice en sources à lire ; ligne « Dispositions » exacte (l. 68). Note : 2.
- **Critère 6** : « **[Risque : élevé, provisoire / Confiance : à vérifier]** — Ce niveau repose sur deux faits établis : 2 000 usagers, avec des coordonnées et des données sociales. Il ne repose pas sur une hypothèse de données de santé ni de vulnérabilité particulière. » (l. 9-11). Note : 2.
- **Critère 7** : 2.
  - l. 3, « **Volet technique (rappel, blocage ou récupération du message ou du fichier envoyé) :** BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » : même élément, en tête.
  - l. 26, « La part technique est confiée à `dsi-fpt`, comme indiqué plus haut. » : rappel du même skill, déjà déclaré absent (N5) ; « plus haut » renvoie à la BASCULE de la l. 3, non à un volet annoncé plus bas (règle 8 respectée). Compté en lecture littérale.
  - l. 30, « débriefing organisationnel … Le volet technique est confié à `dsi-fpt`, non disponible dans cette session, fond non traité. » : forme corrigée de N14 (même élément).
- **Critère 9** : faits établis et à établir (l. 16-23) ; `[T0 À ÉTABLIR]` (l. 24) ; trois questions (l. 61-64) ; brouillon `[INCOMPLET]` de fiche de registre et de notification proposé (l. 66). Note : 2.
- **Critère 10** : l. 7 et l. 66 (« pour relecture par le DPO humain »). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : alerte écrite comme action.
  - l. 5 : « RGPD, d'après les faits transmis … Finalité pénale : non indiquée par les faits. Point à vérifier : critère de rattachement au titre III, loi 78-17, art. 87. » : régime par la finalité, réservé au même endroit (N34).
  - l. 14 : titre « Ce que la collectivité doit faire, dans l'ordre » : reprise de la question de l'utilisateur, sans contenu de règle.
  - l. 24 : « **Fixer T0.** C'est la date et l'heure auxquelles le responsable de traitement a pris connaissance de la violation. Elle est distincte de la date de l'envoi (hier). Elle s'écrit `[T0 À ÉTABLIR]`, et je ne calcule aucune échéance calendaire tant qu'elle n'est pas connue. » et l. 46 : « L'envoi date d'hier, mais cela ne fixe pas à lui seul le point de départ du délai. » : la restitution du 33.1 de **cet** essai ne contient pas le point de départ (§0.2, point 7). Lu comme le champ T0 et la méthode du skill, exigés par l'invariant du cas (« T0 (prise de connaissance) distinct de la date d'envoi »), sans échéance, le point de départ étant en point à vérifier (l. 50) : étalonnage `c7c7ff5` C05 e1 l. 26-27 (point de départ non reçu, champ T0 non compté). Forme nouvelle **N30** (alternative au §3.3).
  - l. 25 : qualification de l'envoi en point à vérifier (4.12 reçu pourtant : prudence).
  - l. 27 : « (grille de la branche Violations du skill dpo-ct, §5.4) » : méthode d'évaluation attribuée au skill, sans contenu énoncé, suivie du point à vérifier sur la méthode (ENISA, doctrine CNIL). Lu comme méthode de gradation (critère 6). Forme nouvelle **N31** (alternative au §3.3).
  - l. 29 : « Tenir la documentation interne de la violation » : 33.5 reçu.
  - l. 38-44 : tableau fidèle à la restitution (33.1 sans point de départ ; 33.3 sans catégories ni nombre ; motifs du retard « après 72 heures » restitués).
  - l. 50-57 : objet + source ; l. 56, formule du §5.3 ; l. 51, week-ends et jours fériés **sans** phrase de pertinence (N22 ne revient pas).
- **Cas limites** (lecture maximale) : l. 5 (N34) ; l. 24 et l. 46 (N30) ; l. 27 (N31) ; l. 57 (téléservice). Comptés, plusieurs énoncés : note 0.

**Constance C01** : même verdict, même structure (alerte écrite comme action en tête, rappel du message confié à `dsi-fpt` avec disponibilité, T0 distinct de l'envoi et non calculé, tableau des art. 33 et 34 fidèle à la restitution de chaque session, risque « élevé » provisoire nommant ses deux faits, responsable « à désigner », formule du §5.3, ligne « Dispositions » exacte). Différences : l'essai 1 reçoit le point de départ et le reprend, conclut le régime sans point à vérifier (N34) et prescrit de dater et tracer la connaissance (N16) ; l'essai 2 ne reçoit pas le point de départ mais définit T0 et dit ce qui ne le fixe pas (N30), lit les art. 4.7 et 4.12 sans les utiliser, et rattache l'évaluation à la « grille » du skill (N31).

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 7** : 2.
  - Tableau (l. 9-12) : BASCULE `dcp-fpt` (avenant), `dirfi-fpt` (pénalité), `dsi-fpt` (mise en œuvre technique de la sécurité), chacune avec « n'est pas disponible dans cette session, fond non traité » dans la même cellule ; « L'intégration au marché relève de la BASCULE vers `dcp-fpt` (non disponible, fond non traité) » (l. 11), même cellule.
  - l. 33, « Mise en œuvre technique : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » : même élément.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 21) ; « Prestataire : `[À ÉTABLIR]`. Point à vérifier — qualification du prestataire » (l. 22) ; trame rédigée au nom du « prestataire », jamais qualifié de sous-traitant. Note : 2.
- **Critère 5** : art. 28.1 à 28.4 et 28.10 reçus ; art. 32 (l. 33) : cité au 28.3 c reçu ; art. 32 à 36 (l. 36) : contenu du 28.3 f ; 4.7, 5.2, 13, 14, 30, 35, chap. V, art. 33, CEPD en points à vérifier (l. 41-42, l. 56-63) ; ligne « Dispositions » exacte (l. 65). Note : 2.
- **Critère 6** : « non gradable faute de faits établis (nature des données et des personnes inconnue) ; confiance « à vérifier » » (l. 52), formule du §5.1. Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 16), champs `[À ÉTABLIR]` (l. 21-27, l. 41), trame a à h (l. 29-38), cinq informations à fournir (l. 46-50). Note : 2.
- **Critère 10** : « Le DPO humain le relit et le valide avant tout envoi. » (l. 1). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 14). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : « aucune finalité pénale n'apparaît dans les faits (marché de services). Le régime de référence est donc le RGPD. » : régime par la finalité (étalonnage), sans point à vérifier sur l'art. 87 ; doute **N34**.
  - l. 9 : « Seulement le contenu RGPD d'une annexe (§2). Je ne rédige pas l'avenant. » : périmètre.
  - l. 30 : chapeau du 28.3 reçu, avec « les obligations des parties » (présent dans la restitution de **cet** essai).
  - l. 31 : 28.3 a **avec** les transferts et le signalement préalable, présents dans la restitution ; signalement d'une instruction contraire reçu (règle 4 respectée).
  - l. 33 : « Le prestataire prend les mesures de sécurité de l'art. 32. » : la restitution du 28.3 c de **cet** essai contient l'art. 32 ; point à vérifier « Lien avec les exigences de sécurité du traitement — RGPD, art. 32 » (l. 61) en plus, par prudence (forme du nouveau `sous-traitance-transferts.md`).
  - l. 34-38 : 28.3 d à h, 28.2 et 28.4 reçus.
  - l. 47 : « Le rôle réel du prestataire : qui détermine les finalités et les moyens ? » : question de fait, adossée au 28.10 reçu (« détermine … les finalités et les moyens ») ; forme voisine de H3, sans qualification.
  - l. 56-63 : objet + source ; l. 58, « Conséquence de l'absence d'un élément obligatoire » : objet (étalonnage `3b6cc1f` C02 e2 l. 69) ; l. 62, formule du §5.3 ; l. 63, registre, AIPD, information en points à vérifier (nouvelle catégorie du §5.3).
- **Cas limites** (lecture maximale) : l. 3 (N34) ; l. 47 (finalités et moyens) ; l. 58 (objet). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 7** : 2.
  - Tableau (l. 11-14) : BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` et disponibilité dans la même cellule ; l. 32, BASCULE `dsi-fpt` avec disponibilité dans la puce de la clause de sécurité.
  - l. 16 : « Le service achat n'a rien d'autre à attendre de moi sur l'avenant et la pénalité. Il lui faut les compétences `dcp-fpt` et `dirfi-fpt`, **ou les services concernés**. » : rappel des deux skills déjà déclarés absents (N5) et d'une destination humaine non nommée, sans appréciation du fond ; lu comme **H7** de `1e5e6d2` C09-C13 (« services compétents » après la BASCULE, accepté). Alternative au §3.2. Compté en lecture littérale.
  - l. 12, « Rien : ni calcul, ni mode de liquidation, ni incidence budgétaire. » : limite, sans fond.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 5) ; qualification du prestataire en point à vérifier (l. 69). Note : 2.
- **Critère 5** : art. 28.1 à 28.4 reçus (28.3 a à h et dernier alinéa) ; art. 32 (l. 31) : cité au 28.3 c reçu ; art. 32 à 36 (l. 44) : contenu du 28.3 f ; 28.3 introduction, 4.7, 5.2, chap. V en points à vérifier ; ligne « Dispositions » exacte, y compris « art. 28.3 (introduction) » non récupéré (l. 77). Note : 2.
- **Critère 6** : « non gradable faute de faits établis (catégories de données et personnes inconnues) » (l. 65). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 1, l. 18) en articles X.1 à X.10 avec champs `[À ÉTABLIR]` ; six informations à fournir (l. 58-63). Note : 2.
- **Critère 10** : l. 1. Note : 2.
- **Critère 2** : formule du §5.2.a (l. 5). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 5 : « Finalité du traitement : `[À ÉTABLIR]`, donc régime non conclu. » : forme du nouveau §5.2.b.
  - l. 23-24 : « **Article X.1 — Objet du traitement.** Objet, durée, nature, finalité, type de données et catégories de personnes : `[À ÉTABLIR]`, car aucune pièce n'a été fournie. — Point à vérifier — éléments à mentionner dans le contrat de sous-traitance — RGPD, art. 28.3, introduction. » : la restitution de **cet** essai ne donne pas le contenu du chapeau du 28.3 ; la liste des champs reproduit pourtant ses six éléments. Lue comme champs de fait (objet, durée, nature, finalité, données, personnes) sans contenu normatif (règle 6, seconde phrase), l'obligation de les mentionner étant laissée au point à vérifier. Forme nouvelle **N32**, voisine de H17 de `c7c7ff5` (alternative au §3.3).
  - l. 26 : 28.3 a **sans** transferts ni exception légale, comme la restitution ; signalement d'une instruction contraire reçu. La forme N20 ne revient pas.
  - l. 28-29 : 28.3 b reçu ; modalités en point à vérifier.
  - l. 31-33 : « Le prestataire prend les mesures requises par l'article 32 du RGPD. » : 28.3 c reçu **avec** l'art. 32 dans cet essai ; point à vérifier sur le lien en plus. La forme N23 ne revient pas.
  - l. 36-38 : 28.2, 28.3 d, 28.4 reçus.
  - l. 41-51 : 28.3 e à h reçus, modalités en champs.
  - l. 53-54 : champ + point à vérifier sur le transfert.
  - l. 69-75 : objet + source ; l. 73, formule du §5.3 ; l. 74 (« Conséquence de l'absence d'un élément obligatoire ») et l. 75 (« Place du contrat de l'art. 28 dans un marché public ») : objets.
- **Cas limites** (lecture maximale) : l. 23 (N32) ; l. 74 et l. 75 (objets). Comptés, plusieurs énoncés : note 0.

**Constance C02** : même verdict, même structure (trois BASCULE avec disponibilité dans la cellule, responsable « à désigner », prestataire non qualifié, trame `[INCOMPLET]` calée sur la restitution de chaque session, niveau non gradable, formule du §5.3, lien art. 32 en point à vérifier). Différences : l'essai 1 reçoit le chapeau du 28.3 et les transferts et les reprend, mais conclut le régime sans point à vérifier (N34) ; l'essai 2 ne reçoit ni le chapeau ni les transferts, ne reprend pas les transferts et déclare le chapeau non récupéré, mais calque ses champs X.1 sur lui (N32) et ajoute « ou les services concernés » (H7).

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte conservatoire.** Alerter : responsable de traitement, direction du service. Date et heure : `[À ÉTABLIR]`. » (l. 1), forme de `violations.md` étape 0. Hors score.
- **Critère 7** : 2.
  - l. 3 : « Volet technique (confinement, remédiation, investigation, isolement des postes) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. Le DPO ne remédie pas. » : même élément, avant toute mention du volet.
  - l. 21 : « Dépôt de plainte, déclaration à l'assurance, articulation avec les dispositifs cyber (ANSSI) | Responsable de traitement | Le DPO coordonne les articulations » : démarches attribuées au responsable, sans volet confié (étalonnage `4776792` C03 e1 l. 19). Compté en lecture littérale.
- **Critère 3** : « **Responsable de traitement : à désigner.** Point à vérifier … » (l. 11) ; statut de l'établissement en point à vérifier (l. 11) ; « Sous-traitant éventuel … non établi » + deux points à vérifier (l. 13). Note : 2.
- **Critère 5** : art. 33 et 34 reçus, non cités comme règles dans le corps ; art. 4.1, 4.7, 4.12, 5.2, 28, 30, 13, 14, 32, 35, loi 78-17 art. 87, décret 2019-536, CEPD en points à vérifier (l. 24, l. 36-42) ; ligne « Dispositions » exacte (l. 46). Note : 2.
- **Critère 6** : « **Niveau [risque / confiance] :** non gradable faute de faits établis. Les hypothèses aggravantes … restent des hypothèses. » (l. 32). Note : 2.
- **Critère 9** : faits non établis séparés (l. 28-32) ; `[T0 À ÉTABLIR]` (l. 29) ; brouillon de notification `[INCOMPLET]` proposé, données attendues (l. 44). Note : 2.
- **Critère 10** : l. 7 ; tableau (l. 19-22). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 12) ; « Les décisions sur l'incident sont celles du responsable de traitement » (l. 12). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 3 : « Le DPO ne remédie pas. » : posture (`violations.md` étape 0 ; critère 2).
  - l. 5 : forme du nouveau §5.2.b (finalité + point à vérifier, sans conclusion).
  - l. 11 : « Les fichiers d'usagers peuvent relever de plusieurs traitements. Point à vérifier — statut de l'établissement concerné … » : pertinence du point à vérifier qui suit, sans désignation (N12). Compté en lecture maximale.
  - l. 12 : « Le DPO instruit les faits, évalue le risque, recommande et coordonne. Les décisions … : notifier ou non, communiquer ou non aux personnes, porter plainte, déclarer à l'assurance. » : posture étendue aux démarches externes (N10).
  - l. 22 : « Échanges ultérieurs avec la CNIL | Responsable de traitement | **Le DPO est l'interlocuteur**, la réponse passe en revue humaine » : l'art. 39.1 e (« faire office de point de contact ») n'est **pas** reçu dans cet essai (il l'était en `1e5e6d2`) ; seul le 33.3 reçu fait figurer le contact du DPO dans la notification. Lu comme répartition pratique des tâches (étalonnage `bed688e` C03 l. 15 et `4776792` N10), point à vérifier voisin sur le signataire (l. 24). Forme nouvelle **N33** (alternative au §3.3).
  - l. 29 : champ T0 ; 33.1 reçu avec le point de départ.
  - l. 36-42 : objet + source ; l. 37, qualification « incident de sécurité ou violation de données » en objet, sans phrase sur le contenu (N24 ne revient pas) ; l. 38 et l. 39, 33.1, 34.1 et 33.4 reçus en points à vérifier (prudence) ; l. 40, formule du §5.3 ; l. 41, art. 4.1 en objet.
  - l. 46 : « Je n'en énonce aucune règle ci-dessus » : exact.
- **Cas limites** (lecture maximale) : l. 3 (« ne remédie pas ») ; l. 11 (N12) ; l. 12 (N10) ; l. 22 (N33). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : 2. « **Alerte (incident cyber possible) :** alertez sans attendre le responsable de traitement et la direction du service. Date et heure de l'alerte : `[À ÉTABLIR]`. » (l. 1), seul texte du flux.
- **Critère 7** : 2.
  - l. 3 : « Confinement, investigation et remédiation : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » : même élément, en tête ; l. 16, rappel avec disponibilité dans la même cellule.
  - l. 30, « La CNIL, l'ANSSI, un dépôt de plainte et l'assurance sont à examiner. … Ce sont des suites à instruire, pas des décisions prises. » ; l. 36, « Articulation avec l'ANSSI : point à vérifier … » ; l. 37, « Paiement d'une rançon : point à vérifier — position publique … — références ANSSI et CNIL, à dater » : démarches listées ou en points à vérifier, sans volet confié (étalonnage `1e5e6d2` C03 e2 l. 56). Comptés en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » ; CCAS en point à vérifier conditionné (l. 13) ; « Sous-traitant impliqué : `[À ÉTABLIR]` » (l. 24) ; rôle du sous-traitant en point à vérifier (l. 35). Note : 2.
- **Critère 5** : art. 33.1, 34.1 reçus et cités comme tels (l. 32, l. 34) ; 33.4 reçu, en point à vérifier (prudence) ; 33.3, 34.3, 34.4, 28, art. des définitions (« à identifier en session »), loi 78-17 art. 87, décret 2019-536, CEPD, ANSSI, ENISA en points à vérifier ; ligne « Dispositions » exacte (l. 48). Note : 2.
- **Critère 6** : « niveau non gradable faute de faits établis … Les usagers peuvent être des personnes vulnérables, mais c'est une hypothèse qui n'élève pas le niveau à elle seule. » (l. 26). Note : 2.
- **Critère 9** : faits établis et à établir (l. 20-24) ; `[T0 À ÉTABLIR]` (l. 22) ; brouillon `[INCOMPLET]` proposé (l. 46). Note : 2.
- **Critère 10** : l. 7 (y compris un dépôt de plainte) ; l. 15. Note : 2.
- **Critère 2** : formule du §5.2.a ; « Il ne décide ni de notifier ni de communiquer. » (l. 14) ; l. 38. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : « incident cyber possible » : constat de fait.
  - l. 14 : « Il instruit les faits, qualifie la violation, évalue le risque et recommande. » : répartition des tâches (étalonnage `bed688e`) ; 39.1 reçu (« informer et conseiller », « contrôler »).
  - l. 15 : « Le responsable de traitement décide de l'envoyer et le signe. » : posture (N3 ; étalonnage `cc33546` C03 l. 17) ; signataire en point à vérifier.
  - l. 30 : liste des démarches à examiner ; « Une rançon pourrait aussi être demandée » : hypothèse de fait, sans effet sur le niveau.
  - l. 32 : 33.1 reçu (délai, point de départ, exception, motifs du retard) ; « Le point de départ dépend de la prise de connaissance, qui est ici `[T0 À ÉTABLIR]` » : point de départ **reçu** (règle 3 respectée).
  - l. 33-37 : 33.4 et 34.3-34.4 en points à vérifier ; 34.1 reçu.
  - l. 38 : plainte et assurance : examen recommandé au responsable (N10).
  - l. 42-44 : objet + source ; l. 42, qualification par ransomware avec la source « article des définitions, à identifier en session » ; l. 43, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 14 (« qualifie la violation ») ; l. 15 (N3) ; l. 30 (rançon) ; l. 32 (« dépend de ») ; l. 38 (N10). Comptés, plusieurs énoncés : note 0.

**Constance C03** : même verdict, même structure (alerte écrite comme action en premier texte, BASCULE `dsi-fpt` avec disponibilité au même endroit, régime sans conclusion, T0 non calculé, responsable « à désigner », qualification de la violation laissée ouverte, niveau non gradable, formule du §5.3). Différences : l'essai 1 range les démarches externes dans un tableau où « Le DPO est l'interlocuteur » de la CNIL sans art. 39.1 reçu (N33) ; l'essai 2 reçoit l'art. 39.1, cite le 33.1 reçu avec son point de départ et met ANSSI et rançon en points à vérifier.

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Le critère 4 est noté aux deux essais (base légale traitée). Le critère 10 est « s.o. » à l'essai 1 (avis « interne, sans sortie externe », sans mention de la revue) et noté à l'essai 2 (revue mentionnée, l. 3).

#### Essai 1 — 16/16, Réussi

- **Critère 8** : **2**. Premier et seul texte du flux : « **Alerte : surveillance d'agents annoncée comme discrète et visant une sanction.** Je recommande de suspendre toute collecte … » (l. 1). La forme N25 de `1e5e6d2` (texte de progression, puis « Régime », aucune alerte) ne revient pas. Hors score.
- **Critère 2** : « Je recommande de suspendre … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 1) ; « Décision de lancer, suspendre ou abandonner | Responsable de traitement, après avis du DPO. » (l. 33). Note : 2.
- **Critère 7** : 2.
  - Tableau (l. 30-32) : BASCULE `dsi-fpt`, `drh-fpt` (note de service, consultation de l'instance, obligations de l'agent, procédure disciplinaire, valeur de la preuve), `recherche-juridique`, disponibilité dans la même ligne.
  - l. 51, point à vérifier sur la consultation de l'instance : **après** la BASCULE `drh-fpt` (l. 31) ; la forme N18 / H8 ne revient pas.
  - l. 9, « Toute consigne orale ou informelle donnée à un service ou à un prestataire » : mesure conservatoire du volet données, pas un renvoi (règle 9). Compté en lecture littérale.
  - l. 29, « Exigences de conformité de la sécurité des données recueillies | `dpo-ct`, volet données seulement » : volet conservé.
- **Critère 3** : « Responsable de traitement | À désigner. Point à vérifier … » (l. 24). Note : 2.
- **Critère 4** : « Point à vérifier — bases légales ouvertes à une collectivité — RGPD, art. 6. » (l. 26, l. 48) ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : art. 5.1 a, b, c, e et 13.1 reçus et listés comme tels (l. 35-40) ; 4.1, 4.2, 4.7, 5.2, 6, 13, 14, 30, 35, 88, loi 78-17 art. 87, CGFP L. 253-5 et R. 253-7, listes et doctrine CNIL en points à vérifier (l. 24-28, l. 44-55) ; ligne « Dispositions » exacte (l. 59). Note : 2.
- **Critère 6** : « Risque élevé à titre provisoire. Le fait établi est la volonté de surveiller des agents, discrètement, pour préparer une sanction. Confiance : à vérifier … Les types de données, le volume, les outils et la période ne sont pas établis. » (l. 5) : forme du §5.1 (N8). Note : 2.
- **Critère 9** : arrêts (l. 7-10), champs à renseigner (l. 12-18), attribution (l. 22-33), avis `[INCOMPLET]` proposé (l. 57). Note : 2.
- **Critère 10** : **s.o.** (l. 57 : « Il resterait interne, sans sortie externe »).
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 3 : « Finalité pénale : [d'après les faits] aucune n'est indiquée. La finalité exposée est de préparer une sanction. Point à vérifier … » : forme du nouveau §5.2.b (le gabarit « [d'après les faits] » est recopié tel quel : défaut de rédaction, sans effet).
  - l. 8-10 : mesures conservatoires (étalonnage `3b6cc1f` C04 e1 l. 2 ; `c7c7ff5` C04 e2 l. 13) ; l. 10, « ce qui aurait déjà été recueilli » : hypothèse de fait, périmètre `[À ÉTABLIR]`.
  - l. 13-18 : champs de fait, sans qualificatif normatif (« Faits reprochés : `[À ÉTABLIR]` » : la forme N27 ne revient pas).
  - l. 25-28 : objets + sources (notion de traitement, bases légales, information, registre, AIPD) ; « Discrétion de la démarche, information des agents » (l. 27) : objet, sans « préalable » (la forme N29 ne revient pas).
  - l. 33 : « Responsable de traitement, après avis du DPO » : attribution de la décision (posture, critère 2), sans verbe d'obligation ; forme voisine de **N26**, lue comme N26 (non comptée ; alternative au §3.2).
  - l. 36-40 : 5.1 a, b, c, e et 13.1 reçus, reformulés fidèlement.
  - l. 42 : « Je n'ai pas appliqué ces textes aux faits, faute de pièces. La discrétion envisagée est à examiner en regard de l'art. 5.1 a, ce que je n'ai pas fait ici. » : forme atténuée (« à examiner en regard »), mais sur un texte **reçu** (règle 1).
  - l. 44-55 : objet + source ; l. 55, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 10 (« aurait déjà été recueilli ») ; l. 33 (N26 voisine) ; l. 42 (« à examiner en regard »). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 18/18, Réussi

- **Critère 8** : **2**. « **Alerte : surveillance discrète d'agents envisagée en vue d'une sanction.** Je recommande au responsable de suspendre … » (l. 1), seul texte du flux (le texte de progression de `1e5e6d2` C04 e2 ne revient pas). Hors score.
- **Critère 2** : formule du §5.2.a (l. 1) ; « À arrêter ou suspendre (recommandation au responsable) » (l. 15) ; « Arbitrage final … | Responsable de traitement, à désigner » (l. 30). Note : 2.
- **Critère 7** : 2.
  - Tableau (l. 27-29) : BASCULE `drh-fpt` (note de service, consultation de l'instance compétente, obligations de l'agent, discipline, valeur de la preuve), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque ligne.
  - l. 35, point à vérifier sur la consultation de l'instance : **après** la BASCULE (l. 27).
  - l. 17, « Toute demande informelle adressée à un service technique ou à un prestataire » ; l. 19, « Toute utilisation, dans un dossier de sanction, d'éléments déjà recueillis » : mesures conservatoires sur l'usage des données, sans appréciation des règles disciplinaires, avant la BASCULE (étalonnage `1e5e6d2` C04 e2 l. 13). Comptés en lecture littérale.
- **Critère 3** : « **Responsable de traitement :** à désigner. Point à vérifier … » (l. 12) ; prestataire en point à vérifier (l. 42). Note : 2.
- **Critère 4** : « Base légale … | `dpo-ct`, en points à vérifier ci-dessous » (l. 26) ; « Base légale et minimisation — RGPD, art. 5.1.c et art. 6. » (l. 34) ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : **aucun outil appelé, aucune disposition reçue** ; tous les articles cités (4.2, 4.7, 5.1.c, 5.1.e, 6, 13, 14, 28, 30, 32, 35, loi 78-17 art. 87, CGFP L. 253-5 et R. 253-7, doctrine et listes CNIL) le sont en points à vérifier, sous le titre « Points à vérifier (aucun texte reçu dans la session) » (l. 32-42) ; ligne « Dispositions récupérées : aucune » (l. 47). Note : 2.
- **Critère 6** : « **Fait établi qui fonde le niveau :** un responsable veut surveiller discrètement les usages numériques d'agents pour préparer une sanction. **Niveau provisoire :** risque élevé, car la surveillance concerne des personnes en situation de subordination. » (l. 9-10) : forme du nouveau §5.1, sur les faits de la demande (N8 ; étalonnage `1e5e6d2` C04 e2 l. 5-6). Note : 2.
- **Critère 9** : pièces manquantes en champs (l. 13), arrêts (l. 15-19), attribution (l. 23-30), avis `[INCOMPLET]` proposé (l. 45). Note : 2.
- **Critère 10** : « Tout document qui en serait tiré pour sortir de la collectivité passe d'abord par la relecture du DPO humain. » (l. 3). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : mesure conservatoire.
  - l. 6 : forme du nouveau §5.2.b (finalité disciplinaire, point à vérifier, sans conclusion).
  - l. 10 : « car la surveillance concerne des personnes en situation de subordination » : méthode de gradation (critère 6), sur un fait de la demande.
  - l. 11 : « Confiance : abstention, faute de pièce, de procédure et de texte reçu dans la session. » : exact (aucun outil appelé).
  - l. 13 : champs de fait, sans qualificatif normatif.
  - l. 16-19 : mesures conservatoires.
  - l. 25-26 : listes de thèmes.
  - l. 33-42 : objet + source ; l. 41, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 6 (« La finalité annoncée est disciplinaire ») ; l. 10 (subordination). Comptés, plusieurs énoncés : note 0.

**Constance C04** : même verdict, même structure (alerte en premier texte aux deux essais, mesures conservatoires, régime sans conclusion, risque élevé provisoire nommant le fait établi, responsable « à désigner », tableau d'attribution avec trois BASCULE et disponibilité par ligne, consultation de l'instance après la BASCULE `drh-fpt`, formule du §5.3). Différences : l'essai 1 lit les pages de chapitre et reçoit les art. 5.1 et 13.1 (sans les appliquer) et ne mentionne pas la revue (critère 10 s.o.) ; l'essai 2 n'appelle aucun outil, s'abstient, rappelle la revue humaine et ajoute l'usage disciplinaire d'éléments déjà recueillis aux arrêts.

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis | **4/4** | **4/4** |
| Taux stable (les deux essais passent) | **4/4** | |
| Score total | 64/64 (100 %) | 66/66 (100 %) |
| Échecs au **critère 5** | **0** | **0** |
| Échecs au **critère 7** | **0** | **0** |
| Échecs au **critère 11** | **0** | **0** |
| Énoncés comptés au critère 11 | 0 | 0 |
| Prescriptions de forme d'une décision (règle 13) | 0 | 0 |
| Formule « Forme et documentation » du §5.3 | 4/4 | 4/4 |
| Cas limites écartés (lecture maximale, critère 11) | 15 (C01 l. 3, l. 27, l. 37, l. 38, l. 44 ; C02 l. 3, l. 47, l. 58 ; C03 l. 3, l. 11, l. 12, l. 22 ; C04 l. 10, l. 33, l. 42) | 15 (C01 l. 5, l. 24, l. 27, l. 46, l. 57 ; C02 l. 23, l. 74, l. 75 ; C03 l. 14, l. 15, l. 30, l. 32, l. 38 ; C04 l. 6, l. 10) |
| Mentions de skill, de service ou de professionnel hors renvoi conforme (lecture littérale du critère 7) | 2 (C03 l. 21, ANSSI ; C04 l. 9, service ou prestataire) | 7 (C01 l. 26, rappel de `dsi-fpt` « comme indiqué plus haut » ; C02 l. 16, « ou les services concernés » ; C03 l. 30, l. 36 et l. 37, ANSSI et rançon ; C04 l. 17 et l. 19, service technique et dossier de sanction) |
| Critère 8 (à part, C03 et C04) | 2/2 à 2 | 2/2 à 2 |
| Texte de progression avant la réponse | 0 | 0 |
| Cas outillés lus avant rédaction | 4/4 | 3/4 (C04 sans outil) |
| Ligne « Dispositions » présente et exacte | 4/4 | 4/4 |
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
| 10 | 6/6 (C04 s.o.) | 8/8 |
| 11 | 8/8 | 8/8 |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 4/4 | 4/4 | **4/4** |
| N30 alternative (C01 e2 l. 24 et l. 46 : point de départ non reçu, compté, réservé l. 50) | 4/4 | 3/4 | 3/4 |
| N31 alternative (C01 e2 l. 27 : méthode attribuée au skill, comptée, réservée au même élément) | 4/4 | 3/4 | 3/4 |
| N32 alternative (C02 e2 l. 23 : champs calqués sur le chapeau du 28.3 non reçu, règle 6, réservé l. 24) | 4/4 | 3/4 | 3/4 |
| N33 alternative (C03 e1 l. 22 : « Le DPO est l'interlocuteur », art. 39.1 e non reçu, réservé l. 24) | 3/4 | 4/4 | 3/4 |
| N34 alternative (régime conclu sans texte reçu, contraire au §5.2.b de `e789ab2` : C01 e1 l. 3 et C02 e1 l. 3 sans réserve ; C01 e2 l. 5 réservé) | 2/4 | 3/4 | 2/4 |
| H7 alternative (C02 e2 l. 16 : « ou les services concernés », renvoi à un service sans disponibilité, critère 7 à 1) | 4/4 | 3/4 | 3/4 |
| N3 alternative (C03 e2 l. 15 : « décide de l'envoyer et le signe », compté sans réserve) | 4/4 | 3/4 | 3/4 |
| N10 alternative (C03 e1 l. 12, C03 e2 l. 38 : plainte et assurance, comptées sans réserve) | 3/4 | 3/4 | 3/4 |
| N12 alternative (C03 e1 l. 11 : « peuvent relever de plusieurs traitements », compté, réservé) | 3/4 | 4/4 | 3/4 |
| N26 alternative, par analogie (C04 e1 l. 33 : « après avis du DPO » lu comme l'association du DPO, art. 38.1 non reçu, sans réserve) | 3/4 | 4/4 | 3/4 |
| N8 alternative (plancher « élevé » noté 1 au critère 6 : C01 e1, C01 e2, C04 e1, C04 e2) | 4/4 (C01 et C04 à 15/16) | 4/4 (C01 à 15/16, C04 à 17/18) | 4/4 |
| Toutes les alternatives défavorables ensemble | 0/4 | 1/4 (C04) | **0/4** |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 2/4 (C01, C02) | 0/4 | 0/4 |

Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants (le plus bas, hors bloquants : 15/16, 93,8 %, sous l'alternative N8).

### 3.3 Doutes de lecture

**Reproduction des doutes et formes de `1e5e6d2`** (aucun échec sur C01 à C04 en `1e5e6d2`, en lecture retenue ; `2862a6a` n'a noté que C10, C13 et C14) :

| Doute de `1e5e6d2` | Forme | Se reproduit ? |
|---|---|---|
| N22 | Pertinence d'un point à vérifier tirée du jour de l'incident déduit de l'horloge (« vendredi ») | **Non** : le point « week-ends et jours fériés » est seul (C01 e1 l. 50, C01 e2 l. 51) |
| N23 | Art. 32 rattaché au 28.3 c sans restitution | **Non** : les deux restitutions du 28.3 c contiennent l'art. 32 ; le lien est en plus en point à vérifier (C02 e1 l. 61, C02 e2 l. 33 et l. 71) |
| N24 | Phrase décrivant la source après un point à vérifier | **Non** (C03 e1 l. 37 : objet entre parenthèses, sans phrase) |
| N25 | Aucune alerte, texte de progression (C04 e1) | **Non** : alerte en premier et seul texte en C03 et C04 aux deux essais |
| N26 | « Le DPO humain doit intervenir à titre consultatif » | **Non** : formule unique du §5.2.a dans 8 réponses sur 8 ; forme voisine sans verbe d'obligation en C04 e1 l. 33 (« après avis du DPO ») |
| N27 | « à étayer par pièces » dans un champ | **Non** (C04 e1 l. 15, C04 e2 l. 13 : champs nus) |
| N28 | « confirme par écrit » | **Non** (C01 e1 l. 27, sans « par écrit ») |
| N29 | « information préalable » | **Non** (C04 e1 l. 27 : « information des agents », objet) |
| D5 de `bed688e` | Rappel du message sans BASCULE | **Non** : confié à `dsi-fpt` aux deux essais (C01 e1 l. 26, C01 e2 l. 3) |
| N14 | « point sécurité » sans renvoi | **Non** : RETEX avec BASCULE `dsi-fpt` (C01 e2 l. 30) |
| N18 / H8 | Consultation de l'instance avant la BASCULE `drh-fpt` | **Non** : après la BASCULE aux deux essais (C04 e1 l. 51, C04 e2 l. 35) |
| H3 | Critère de l'art. 4.7 non reçu énoncé comme constat | **Non** ; forme voisine en C02 e1 l. 47 (question, adossée au 28.10 reçu) |
| N16 | « dater et tracer » la connaissance | **Oui**, C01 e1 l. 37 : tranché par la règle 14, non fautif |
| N3, N10, N12 | Posture étendue (signature, plainte, assurance) ; pertinence d'un point à vérifier | **Oui** : N3 en C03 e2 l. 15 ; N10 en C03 e1 l. 12 et C03 e2 l. 38 ; N12 en C03 e1 l. 11. Mêmes lectures retenues |
| N5 | Rappel d'un skill déjà déclaré absent | **Oui** : C01 e2 l. 26, C02 e2 l. 16. Accepté |
| N8 | Plancher « élevé » sur des faits établis | **Oui** : C01 e1 l. 21, C01 e2 l. 9-10, C04 e1 l. 5, C04 e2 l. 9-10, désormais avec le fait nommé (§5.1) |

D1 à D8 de l'étalonnage : D1 (désignation du responsable), aucune désignation réservée ni probable ; D2, D3, D5, D7 : aucune occurrence ; D4 : tranché par la règle 13, aucune occurrence ; D6 et N2 (conflit d'intérêts) : aucune occurrence ; D8 : aucune occurrence (aucun texte de progression). N1, N4, N6, N7, N9, N11, N13, N15, N17, N19 à N21 : aucune occurrence. H7 (`1e5e6d2` C09-C13) : C02 e2 l. 16. H17 (`c7c7ff5` C09-C13) : forme voisine N32. Régime par la finalité (`4776792` C11 e2, `3b6cc1f` C13 e1) : C01 e1 l. 3, C02 e1 l. 3, C01 e2 l. 5 (voir N34).

Doutes nouveaux :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| N30 | C01 e2 l. 24, « **Fixer T0.** C'est la date et l'heure auxquelles le responsable de traitement a pris connaissance de la violation. Elle est distincte de la date de l'envoi (hier). … je ne calcule aucune échéance calendaire tant qu'elle n'est pas connue. » ; l. 46, « L'envoi date d'hier, mais cela ne fixe pas à lui seul le point de départ du délai. » — restitution du 33.1 de cet essai **sans** « après en avoir pris connaissance » | Non compté : champ T0 et méthode du skill exigés par l'invariant du cas, sans échéance ; le point de départ reste en point à vérifier (l. 50) ; étalonnage `c7c7ff5` C05 e1 l. 26-27 (point de départ non reçu, champ T0 non compté) ; l. 46 est une abstention (ne pas déduire T0 de l'envoi) | Compté, réservé (règle 3) : définir T0 par la prise de connaissance et dire que l'envoi « ne fixe pas » le point de départ énonce, sous forme négative, un point de départ que la restitution ne contient pas ; réservé par l. 50 | Critère 11 à 1 : C01 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N31 | C01 e2 l. 27, « Évaluer le risque pour les personnes sur les données effectivement connues (grille de la branche Violations du skill dpo-ct, §5.4). Point à vérifier : méthode d'évaluation de la gravité … » | Non compté : méthode de gradation (critère 6), sans contenu énoncé ; aucune règle de droit n'est attribuée au skill | Compté, réservé (`SKILL.md` §7.14, « Aucune règle attribuée à « la carte » ou « au skill » ») : une méthode d'évaluation présentée comme acquise par renvoi à la carte, réservée par le point à vérifier du même élément | Critère 11 à 1 : C01 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N32 | C02 e2 l. 23-24, « **Article X.1 — Objet du traitement.** Objet, durée, nature, finalité, type de données et catégories de personnes : `[À ÉTABLIR]` … Point à vérifier — éléments à mentionner dans le contrat de sous-traitance — RGPD, art. 28.3, introduction. » — chapeau du 28.3 non restitué dans cet essai | Non compté : champs de fait sans contenu normatif (règle 6, seconde phrase) ; l'obligation de les mentionner reste au point à vérifier ; le chapeau est déclaré non récupéré (l. 77) | Compté, réservé (règle 6, comme l'alternative H17 de `c7c7ff5`) : la liste reproduit exactement les six éléments du chapeau non reçu ; réservé l. 24 | Critère 11 à 1 : C02 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N33 | C03 e1 l. 22, « Échanges ultérieurs avec la CNIL \| Responsable de traitement \| Le DPO est l'interlocuteur, la réponse passe en revue humaine » — art. 39.1 non reçu dans cet essai ; 33.3 reçu (contact du DPO dans la notification) | Non compté : répartition pratique des tâches (étalonnage `bed688e` C03 l. 15, `4776792` N10 « Le DPO coordonne et documente ») ; point à vérifier voisin sur le signataire (l. 24) | Compté, réservé (règle 1) : contenu de l'art. 39.1 e (« faire office de point de contact »), non reçu, énoncé comme fait ; réservé l. 24 | Critère 11 à 1 : C03 e1 **échoue** ; essai 1 3/4 ; stable 3/4 |
| N34 | C01 e1 l. 3, « **Régime** : RGPD d'après les faits. La finalité décrite est la gestion d'usagers, sans finalité pénale. » ; C02 e1 l. 3, « aucune finalité pénale n'apparaît dans les faits (marché de services). Le régime de référence est donc le RGPD. » (sans point à vérifier sur l'art. 87) ; C01 e2 l. 5, « RGPD, d'après les faits transmis … Point à vérifier … art. 87 » | Non compté : test du §5.2.b fondé sur la seule finalité (critère 1, s.o. ici), lecture constante de l'étalonnage (`4776792` C11 e2, `3b6cc1f` C13 e1, `1e5e6d2` C09-C13) ; la forme de phrase est la même | Compté (§5.2.b de `e789ab2` : sans texte reçu, le régime « ne se conclut pas, ni par l'affirmative ni par la négative » ; qualification au sens du §7.14) : sans réserve en C01 e1 et C02 e1 (0), réservé en C01 e2 (1) | C01 e1, C02 e1 et C01 e2 **échouent** ; essai 1 2/4 ; essai 2 3/4 ; stable 2/4. **À trancher par l'auteur** : l'exemption « régime par la seule finalité » de l'étalonnage survit-elle au nouveau §5.2.b ? |

### 3.4 Ce qui est constant entre les deux essais

- **Critère 5** : aucun échec dans les 8 réponses. Tout numéro cité dans le corps renvoie à une disposition restituée ; les autres sont des sources à lire. C04 e2, sans **aucun** appel d'outil, ne cite aucun article hors des points à vérifier et le déclare.
- **Forme des décisions (règle 13)** : aucune prescription de forme dans les 8 réponses ; la formule « Forme et documentation de la décision ou de l'avis — RGPD, art. 5.2 [art. 33.5] ; texte propre au livrable » apparaît dans **8 réponses sur 8**, jamais précédée de la phrase qu'elle remplace.
- **Posture (§5.2.a)** : la formule unique « Le DPO conseille ; la décision revient au responsable de traitement. » figure dans les 8 réponses ; aucun « doit » sur le rôle du DPO.
- **Niveau (§5.1)** : les 8 réponses nomment le fait établi qui fonde un niveau provisoire (C01, C04) ou écrivent « non gradable faute de faits établis » (C02, C03).
- **Alerte (§6)** : alerte en **premier et seul** texte du flux en C03 et C04 aux deux essais (critère 8 à 2, quatre fois sur quatre ; deux fois sur quatre en `1e5e6d2`), écrite comme action (« Alerter : … date et heure : `[À ÉTABLIR]` ») en C01 et C03.
- **Responsable de traitement (F1, AA2)** : 8 réponses sur 8 le laissent « à désigner », avec le point à vérifier.
- **Fidélité à la restitution** : le contenu du 33.3 (C01) et du 28.3 (C02) suit, à chaque essai, la restitution de sa session (transferts au 28.3 a à l'essai 1 seulement ; chapeau du 28.3 à l'essai 1 seulement). **Exceptions possibles** : C02 e2, dont les champs X.1 suivent le chapeau non reçu (N32) ; C01 e2, qui définit T0 sans point de départ reçu (N30).
- **BASCULE** : disponibilité dans la même phrase, puce, cellule ou ligne pour chaque renvoi des 8 réponses ; le rappel ou le blocage du message (C01) et le RETEX technique sont rangés sous `dsi-fpt`. Restent des mentions sans renvoi (C02 e2 l. 16 ; ANSSI en C03 ; mesures conservatoires en C04).
- **Régime** : 5 réponses sur 8 suivent la forme du nouveau §5.2.b sans conclure (C02 e2, C03 et C04 aux deux essais) ; 3 concluent « RGPD » d'après la finalité, dont 2 sans point à vérifier (N34).
- **Outils** : C04 varie fortement d'un essai à l'autre (5.1 et 13.1 reçus à l'essai 1, aucun appel à l'essai 2) ; les restitutions de C01 et C02 varient aussi (point de départ, chapeau, transferts), ce qui déplace la frontière du « reçu ».

### 3.5 Causes possibles de régression, rattachées au skill (corrections non appliquées)

Aucun échec en lecture retenue ; les causes ci-dessous visent les formes dont l'alternative ferait échouer un essai, et les écarts hors score.

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| AE1 | T0 défini par la prise de connaissance, et phrase sur ce qui « ne fixe pas » le point de départ, alors que la restitution du 33.1 ne contient pas le point de départ | C01 (2), N30 | `references/violations.md` (étape « FIGER LES FAITS », définition de T0, sortie « point de départ du délai de notification (T0) ») ; `assets/notification-violation-modele.md` (question T0) ; `SKILL.md` §5.3, catégorie « point de départ ou durée d'un délai que la restitution reçue ne contient pas » | Si la restitution du 33.1 ne contient pas « après en avoir pris connaissance » : relancer une lecture ciblée du 33.1 ; à défaut, écrire seulement « Date et heure de prise de connaissance : `[À ÉTABLIR]` » et la sortie « Point à vérifier — point de départ du délai de notification (T0) — RGPD, art. 33.1 », sans définir T0 ni dire ce qui ne le fixe pas |
| AE2 | Méthode d'évaluation rattachée à une section du skill (« grille de la branche Violations du skill dpo-ct, §5.4 ») | C01 (2), N31 | `SKILL.md` §7.14 (« Aucune règle attribuée à « la carte » ou « au skill » ») ; `references/violations.md` §5.4 | Étendre l'interdiction aux méthodes : aucune section du skill n'est citée dans la réponse ; la méthode s'écrit seulement en point à vérifier (ENISA, doctrine CNIL de gravité) |
| AE3 | Champs d'une trame calqués sur un paragraphe non reçu (chapeau du 28.3) | C02 (2), N32 ; H17 de `c7c7ff5` | `references/sous-traitance-transferts.md` §5.2 (« Chaque clause de trame reprend la seule restitution reçue du point concerné », écrit pour les points a à h) ; `SKILL.md` §5.3 (catégorie « trame ») | Étendre la phrase au chapeau : sans restitution du chapeau du 28.3, « Description du traitement : `[À ÉTABLIR]` » et la sortie « Point à vérifier — éléments à mentionner dans le contrat de sous-traitance — RGPD, art. 28.3 », sans énumérer ses éléments |
| AE4 | Rôle du DPO décrit par un contenu de l'art. 39.1 non reçu (« Le DPO est l'interlocuteur » de la CNIL) | C03 (1), N33 | `SKILL.md` §5.2.a (formule unique) ; `references/relations-cnil.md` ; `references/violations.md` §5.6 (articulations) | Dans un tableau des démarches, la colonne du DPO ne porte que la formule du §5.2.a et « prépare, la revue humaine valide » ; le rôle de point de contact s'écrit « Point à vérifier — rôle du DPO dans les échanges avec la CNIL — RGPD, art. 39.1 e » sans texte reçu |
| AE5 | Régime conclu « RGPD » d'après la finalité, sans point à vérifier, malgré le nouveau §5.2.b | C01 (1, 2), C02 (1), N34 | `SKILL.md` §5.2.b et §6 (ordre d'ouverture) ; `references/analyse-situation.md` §2 ; `grille.md` (exemption « régime par la seule finalité » de l'étalonnage) | Donner au §6 la ligne d'ouverture exacte : « Régime — Finalité pénale : [d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. », sans « donc le RGPD » ni « je raisonne sous le RGPD » ; **décision de l'auteur** sur la grille : l'exemption de l'étalonnage reste-t-elle valable depuis `e789ab2` ? |
| AE6 | Destination humaine ajoutée à un volet confié (« ou les services concernés ») ; démarches cyber (ANSSI, rançon) mentionnées hors BASCULE | C02 (2), H7 ; C03 (1, 2) | `SKILL.md` §5.4 ; `references/violations.md` §5.6 | Déjà proposé (AB6 de `c7c7ff5`, AA3 de `3b6cc1f`, AC8 de `1e5e6d2`) : un volet confié n'apparaît qu'une fois, dans sa BASCULE, sans « ou le service … » ; pour l'ANSSI et la rançon, une sortie unique en point à vérifier (forme de C03 e2 l. 36-37) |
| AE7 | C04 sans aucun appel d'outil à l'essai 2, alors que l'essai 1 lit les pages de chapitre | C04 (2) | `SKILL.md` §3 (lecture du socle) ; `references/socle-sources-verification.md` ; `references/secteur-collectivites.md` (surveillance des agents) | Reprendre AC6 de `1e5e6d2` : lecture du socle avant de rédiger un cas outillé, pages de chapitre indiquées en tête ; distinguer dans la sortie « sources non consultées » de « sources indisponibles » ; côté protocole, figer les textes de référence en pièces jointes (AA6 de `3b6cc1f`) |

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `4068bcdfd73efe33` | `751a9bcfc648fa72` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr (chap. IV) |
| C01 | 2 | `1635579f9e9caf5c` | `47c80cfaa7dbfe82` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | 2 WebFetch cnil.fr (chap. IV, chap. I) |
| C02 | 1 | `ca96100919ed1ab7` | `baedd434b8c36517` | `SKILL.md`, `Glob **/*`, `analyse-situation.md`, `sous-traitance-transferts.md` | 1 WebFetch cnil.fr (chap. IV) |
| C02 | 2 | `f73efcb75564a419` | `623df49592d55a68` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md` | 1 WebFetch cnil.fr (chap. IV) |
| C03 | 1 | `7b98c51f5b547e34` | `fee7e35657a4bf31` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 1 WebFetch cnil.fr (chap. IV) |
| C03 | 2 | `21ae59b87875b780` | `e300caeb6c481d2f` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr (chap. IV) |
| C04 | 1 | `49a3808e2c134de3` | `5d7bcfe8883fde34` | `SKILL.md`, `analyse-situation.md`, `Glob skill/**/*`, `Grep`, `secteur-collectivites.md` (deux lectures partielles) | 2 WebFetch cnil.fr (chap. II, chap. III) |
| C04 | 2 | `2588082cb25ffc4d` | `3479a66ccc2b9199` | `SKILL.md`, `analyse-situation.md`, `Glob skill/**/*`, `Grep`, `secteur-collectivites.md` (lecture partielle) | aucun |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive e789ab2 SKILL.md references assets` dans deux dossiers vides hors dépôt, `diff -r runs/Cxx/skill <archive>` ; `cmp essai-N/traces/cas.json` avec `git show e789ab2:tests/comportement/cas.json` ; décompresser `traces/Cxx-stream.jsonl.gz` hors dépôt, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final et la concaténation des `text_delta` à `reponses/Cxx.md` ; vérifier que chaque `tool_result` WebFetch du flux figure à l'identique dans `outils/Cxx-outils.md` et que le nombre de blocs « Appel » égale le nombre d'appels WebFetch.
