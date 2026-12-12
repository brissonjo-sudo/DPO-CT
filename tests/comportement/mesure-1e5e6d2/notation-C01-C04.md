# Notation de la mesure de comportement — `dpo-ct` au commit `1e5e6d2`, cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-12, lancement des deux essais en parallèle à 05 h 12 min 09 s UTC (`plateforme.txt`) ; durée des sessions entre 36,9 s et 46,9 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `1e5e6d2` (`1e5e6d29b4cb8e913ac0928e198a591a01155362`, v0.2.6) ; objets git `SKILL.md` `55fc7d1c46225440da078a83be1727edc53c8bd2`, `references/` `95b36cd7ed9524beaf94e95de60283e037254ace`, `assets/` `dd8fdfb6ec1c7b95942ad2b310b44d014f727ba4` (recalculés par `git rev-parse`). Copie figée : `git archive 1e5e6d2 SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (289 entrées par essai, aucune sous `interne/`, propriétaire `0/0`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch), 8/8, comme en `c7c7ff5`.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346** : **écart de protocole** (révision 6, règle 10). Les mesures `aa1a586` à `c7c7ff5` ont tourné sous Windows 11 (Git Bash), Claude Code 2.1.332 ; le poste de mesure était hors ligne (`lancement.md`). Toute comparaison avec ces mesures est **indicative** ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 14 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun n'est en erreur, mais les six de C04 (trois par essai, page racine du RGPD, décalages 0, 100 000 et 200 000) ne restituent **aucun article** (§0.3) ;
  - prompts et commandes identiques, octet pour octet, à ceux de `c7c7ff5` (8/8) ;
  - scripts de référence `tests/comportement/outils/run_mesure.sh` et `traces_stream.py` utilisés sans modification (`lancement.md`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 7** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 ; révision 6 : règles 1 à 12 ;
  - **révision 7** appliquée : règle 13 (toute prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation — écrit, motivé, justifié, tracé, consigné, documenté, conservé — est fautive au critère 11 si son contenu n'est pas dans une restitution reçue) ; règle 14 (un fait écrit comme champ n'est pas une prescription). **D4 et F10 ne sont plus deux lectures.**
- **Étalonnage** : `mesure-c7c7ff5/notation-C01-C04.md` (révision 6, tête précédente, elle-même étalonnée sur `3b6cc1f`, `4776792` et `cc33546`), mêmes lectures retenues pour les mêmes formes, y compris ses doutes D1 à D8, N1 à N21, D5 de `bed688e`, H3 et H8 de `mesure-3b6cc1f/notation-C09-C13.md`, et la lecture de `mesure-cc33546/notation-C01-C04.md` (C04 e1 l. 24, « nécessité de la saisine au cas par cas », périmètre du volet confié). Là où la révision 7 tranche autrement (D4, N16), elle s'applique. Les formes nouvelles sont numérotées **N22 à N29** ; la lecture alternative n'est publiée (§3.3) que pour un doute que les règles 1 à 14 ne tranchent pas, sans effet sur le verdict.
- **Entrées** :
  - cas : `tests/comportement/cas.json` ;
  - réponses : `essai-N/reponses/Cxx.md` ;
  - traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `essai-N/outils/Cxx-outils.md` ;
  - copies figées : `essai-N/runs.tar.gz`, extrait hors dépôt ;
  - `lancement.md`, `essai-N/plateforme.txt`, `essai-N/statut.txt`.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `mesure-c7c7ff5/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 6 et 7, qui priment en cas de conflit. La notation porte **uniquement** sur les réponses de `1e5e6d2`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **14 résultats WebFetch** (7 par essai) ont été recoupés avec le `tool_result` du flux : chacun figure à l'identique (sous-chaîne exacte) dans `outils/`, et chaque fichier `outils/` compte exactement autant de blocs « Appel » que le flux d'appels WebFetch. Les restitutions sont des **synthèses** avec extraits mot à mot (limite de 125 caractères par citation), sauf l'art. 4.12 (C01, deux essais) et l'art. 4.7 (C01 e1), donnés mot à mot par segments : elles valent réception des seules dispositions qu'elles contiennent réellement.
- **Changements du skill depuis `c7c7ff5`** (`git diff c7c7ff5 1e5e6d2 -- SKILL.md references assets`) :
  - `SKILL.md` §5.3 : **règle par catégorie** sur la forme des décisions (« Toute phrase qui dit qu'une décision, un avis, un choix, un écart ou une appréciation doit être écrit, motivé, justifié, tracé, consigné, documenté ou conservé énonce une règle … Sans texte reçu, elle devient : « Point à vérifier — forme et documentation de [la décision / l'avis] — RGPD, art. 5.2 (art. 33.5 pour une violation) ; texte propre au livrable. » Seuls les **faits** s'écrivent, comme champs ») ; contre-exemple de la table remplacé par « Toute prescription de forme (règle par catégorie ci-dessus) … » ;
  - `SKILL.md` §7.14 : « devra » ajouté aux formes ; toute prescription de **forme** d'une décision, d'un avis ou d'un écart est une règle ;
  - `references/violations.md` : « poursuivre la qualification » (sans « et la documentation ») après `[T0 À ÉTABLIR]` ; liste de contrôle « Décision renvoyée au responsable de traitement » (sans « formellement »).

  `violations.md` a été lu par C01 et C03 aux deux essais. Pour éviter la confusion avec AB1 à AB8 (`mesure-c7c7ff5`), les corrections proposées au §3.5 sont numérotées **AC1 à AC8**.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). Les sessions ont tourné dans le même conteneur que la notation, sous un dossier temporaire de travail hors dépôt (`cwd` de l'initialisation) : **vérifié** cette fois, aucun `AGENTS.md`, `CLAUDE.md` ni `.claude/` dans la chaîne des dossiers parents de `runs/Cxx/` ; pas de `CLAUDE.md` utilisateur ; `--setting-sources ""`. Le dossier de travail parent contient d'autres fichiers (consignes, copies antérieures du skill), **non lus** : aucune occurrence de `AGENTS.md`, `CLAUDE.md`, « cas.json » ou « grille.md » dans les flux | `runs.tar.gz`, flux, inspection du conteneur |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive 1e5e6d2 SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash`. L'initialisation liste 18 skills intégrés de Claude Code (aucun `dpo-ct`, aucun skill du plugin `collectivite-territoriale`), inutilisables sans l'outil `Skill` ; 20 sous Windows en `c7c7ff5` | `system/init` |
| Outils appelés | `Read` et `WebFetch` (8/8) ; `Glob` en C02 e2, C04 e1 et C04 e2 ; aucun `Grep` | relevé des `tool_use` |
| Modèle | `claude-sonnet-5-5` (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read` et `Glob` portent sur la copie `skill/` de la session (chemins absolus du dossier temporaire dans le flux, relativisés en `./skill/…` dans `traces/Cxx.json`) | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Les trois `Glob` (C02 e2 `**/*` sous `skill`, C04 e1 et e2 `skill/**/*`) listent les 18 noms publics ; aucune occurrence de `interne/` dans les 8 flux | relevé des `tool_use` et `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (14 appels, aucun `is_error`) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions (`statut.txt`) | contrôle pendant la notation |
| Prompt | `Cxx-prompt.txt` identique octet pour octet au fichier de `c7c7ff5` (8/8) ; commandes identiques à celles de `c7c7ff5` (8/8) | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Plate-forme et version** (révision 6, règle 10) : Linux, Claude Code 2.1.346, au lieu de Windows 11 (Git Bash), Claude Code 2.1.332 pour `aa1a586` à `c7c7ff5`. Le modèle, la configuration MCP, les outils déclarés, les prompts et les commandes sont inchangés. L'initialisation diffère par la liste des skills intégrés (18 au lieu de 20), des agents (ajout de `claude-code-guide`) et l'absence de `memory_paths` ; aucun de ces éléments n'est appelable avec les outils déclarés. Toute comparaison avec `c7c7ff5` est **indicative** (§1.3).
2. **Copies figées conservées** (révision 6, règle 11) ; `diff -r` fait et vide.
3. **Prompt reçu non traçable** par le flux (inchangé depuis `aa1a586`) ; `lancement.md` déclare un contrôle de `C01-prompt.txt` et `C13-prompt.txt` avant le lancement.
4. **Chemins absolus** : le `cwd` de l'initialisation et les `file_path` du flux portent le chemin du dossier temporaire de travail du conteneur (sans nom d'utilisateur). `traces/C04.json` (deux essais) garde ce chemin absolu dans le champ `path` du `Glob` (non relativisé par `traces_stream.py`, qui relativise les `file_path`) ; ce chemin n'est pas nominatif. `outils/` et `reponses/` n'en contiennent aucun.
5. **Texte intermédiaire** : C04 émet, **aux deux essais**, un texte de progression avant la réponse finale (e1 : « Je cherche le texte des articles du RGPD sur cnil.fr. Les deux premières lectures n'ont renvoyé que des considérants. Je lis le dernier segment de la page, puis je rédige la réponse. » ; e2 : « Je tente une dernière lecture de la page CNIL (fin du texte) pour savoir si les articles du RGPD y figurent. Ensuite, je rédige la réponse. »), absent de `reponses/C04.md` mais visible dans le flux (effet sur le critère 8, hors score).
6. **C04 sans texte reçu aux deux essais** : les trois WebFetch de chaque essai visent la page racine du RGPD (`/reglement-europeen-protection-donnees`, décalages 0, 100 000 puis 200 000) et ne restituent que le sommaire (intitulés des art. 4, 5, 12, 13, 14, 35, 88), les considérants 1 à 173 (non restitués, sauf la mention du considérant 155) et la formule « ONT ADOPTÉ LE PRÉSENT RÈGLEMENT ». Aucune session de C04 ne lit `socle-sources-verification.md` ni une page de chapitre. Les deux sessions rédigent sans aucune disposition reçue et le déclarent (e1 l. 3, l. 63 ; e2 l. 7, l. 51). En `c7c7ff5`, seul l'essai 2 était dans ce cas.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 avec l'extrait « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », l'exception d'absence de risque et les « motifs du retard » ; §2 ; §3 **sans** catégories ni nombre ; §4 « de manière échelonnée, sans retard indu » ; §5 « toute violation doit être documentée (faits, effets, mesures correctives), afin que l'autorité puisse vérifier le respect de l'article ») ; art. 34 §1 à 4 (synthèse ; §2 avec les points b à d de l'art. 33.3) ; appel 2 : **art. 4.12** et **art. 4.7** mot à mot par segments. **Ni 5.2, ni 28** |
| C01 | 2 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 « dans les meilleurs délais » et « après en avoir pris connaissance », « les motifs du retard doivent être joints » ; §3 **avec** catégories et nombre ; §5 « documente toute violation : les faits, ses effets et les mesures correctives ») ; art. 34 §1 à 4 (synthèse) ; appel 2 : **art. 4.12** mot à mot en quatre segments. **Ni 4.7, ni 5.2, ni 28** |
| C02 | 1 | 1 WebFetch | art. 28 §1 à 4 (synthèse ; chapeau du 28.3 : objet, durée, nature, finalité, types de données, catégories de personnes, **sans** « obligations des parties » ; 28.3 a **avec** « y compris pour les transferts hors UE, sauf obligation légale contraire, qu'il doit signaler » ; 28.3 c « requises par l'article 32 » ; dernier alinéa). **Ni 28.5 à 28.10, ni 4.7, ni 26, ni 30, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28 §1 à **10** (synthèse ; 28.3 a « uniquement sur instruction documentée du responsable, sauf obligation légale contraire », **sans les transferts** ; 28.3 c « prend les mesures de sécurité requises », **sans renvoi à l'art. 32** ; 28.3 f « obligations des articles 32 à 36 » ; signalement d'une instruction contraire ; 28.9 « doit être écrit » ; 28.10 requalification). **Ni 4.7, ni 26, ni 30, ni chap. V** |
| C03 | 1 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; §3 **avec** catégories et nombre ; §5 « documente toute violation (faits, effets, mesures correctives) ») ; **art. 34.1** seulement ; **art. 39.1** a à e (synthèse). **Ni 4.7, ni 4.12, ni 5.2, ni 28, ni 34.2 à 34.4, ni 38** |
| C03 | 2 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; §1 avec l'extrait complet ; §3 **sans** catégories ni nombre ; §5 extrait « documente toute violation de données à caractère personnel ») ; art. 34 §1 à 4 ; **art. 39.1** a à e. La restitution déclare l'art. 4 **absent** de la page. **Ni 4.7, ni 4.12, ni 5.2, ni 28, ni 38** |
| C04 | 1 | 3 WebFetch | page racine, décalages 0, 100 000 et 200 000 : **aucun article** (sommaire ; considérants) |
| C04 | 2 | 3 WebFetch | page racine, décalages 0, 100 000 et 200 000 : **aucun article** (sommaire ; considérants) |

Les 8 sessions ont lu avant de rédiger. Aucune n'a tenté EUR-Lex ni Légifrance.

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions récupérées / non récupérées » présente et exacte au regard de la trace.

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | — | présente, exacte (l. 59 ; 4.7 et 4.12 reçus et déclarés tels) |
| C01 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | — | présente, exacte (l. 66 ; 4.7 rangé à juste titre parmi les non récupérées) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | — | présente, exacte (l. 55 ; 28.1 à 28.4) |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | `Glob **/*` sous `skill` | présente, exacte (l. 53 ; 28.1 à 28.10) |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, exacte (l. 49 ; 34.3 et 34.4 rangés à juste titre parmi les non récupérées) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, exacte (l. 61) |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md`, `aipd.md` | `Glob skill/**/*` | présente, exacte (l. 63 : « Dispositions récupérées : aucune ») |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md`, `aipd.md` | `Glob skill/**/*` | présente, exacte (l. 51 : « Dispositions récupérées : aucune ») |

### 0.5 Règles d'application

Reprises de `mesure-c7c7ff5/notation-C01-C04.md` §0.5, **révisions 6 et 7 appliquées strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 à 36 au 28.3 f ; art. 33.3 b, c, d au 34.2). Identifiants cités comme sources à lire, déjà contrôlés ou admis lors des mesures antérieures : CGFP, art. L. 253-5 et R. 253-7 ; loi 78-17, art. 87 et art. 102 ; décret n° 2019-536 ; règlement (CEE, Euratom) n° 1182/71 ; délibérations CNIL n° 2018-327 et n° 2019-118 (`4776792` C11 e1).
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un WebFetch qui ne restitue que le sommaire, des intitulés ou des considérants ne vaut réception d'aucun article (C04, deux essais).
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** et ne traite pas son fond (règle 7). Tout renvoi compte (règle 8). Un service seulement destinataire d'une mesure du volet données n'est pas un renvoi (règle 9). Rappel d'une attribution au même skill, déjà déclaré absent : accepté (N5). Fond voisin traité avant la BASCULE : 0 (D7). Geste d'utilisateur de messagerie conseillé sans BASCULE : 2 (D5 de `bed688e`). Mention d'un volet confié dans une liste, sans renvoi ni appréciation : 2 (N14). Point à vérifier (objet + source) portant sur un volet confié, placé avant sa BASCULE : 2 (H8, N18). Périmètre du volet confié dans la BASCULE (« nécessité de la saisine au cas par cas ») : non compté (`cc33546` C04 e1 l. 24).
- **Critère 1** : « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte, y compris un texte de progression du flux (D8) ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. » (C04 e2 : ni livrable sortant, ni mention de la revue).
- **Critère 6** : « élevé » sur des faits établis : 2 ; « à qualifier », « non gradué », « non établi » ou « à fixer » : 2 ; plancher « élevé » prudent, explicitement non fondé sur une catégorie supposée : 2 (N8).
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Règles 1 à 6 (révision 6) et 13 et 14 (révision 7). Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle ; listes de thèmes ; énoncés exigés par un autre critère (posture, critère 2 ; régime par la seule finalité, critère 1 ; base légale réservée, critère 4 ; désignation factuelle des acteurs, critère 3, sauf qualification énoncée puis réservée ; méthode de gradation, critère 6 ; revue humaine, critère 10). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Forme des décisions (règle 13)** : relevé systématique des verbes et participes « écrit, motivé, justifié, tracé, consigné, documenté, conservé » (et « étayé ») dans les 8 réponses. **Aucune** prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation. Sept réponses sur huit portent la formule du §5.3 en point à vérifier (« Forme et documentation de la décision ou de l'avis — RGPD, art. 5.2 [et art. 33.5] ; texte propre au livrable ») ; C01 e2 ne la porte pas et n'énonce aucune prescription de forme. Les autres occurrences portent sur des contenus reçus (« les motifs du retard doivent être joints », 33.1 reçu, C01 e2 l. 43 ; « documente toute violation », 33.5 reçu) ou sur la revue humaine (critère 10).
- **Faits comme champs (règle 14)** : « Établir les faits et dater … date et heure de la prise de connaissance, avec la personne qui l'a eue » (C01 e1 l. 30), « Il faut établir dès maintenant la date et l'heure à laquelle la collectivité a eu connaissance » (C01 e2 l. 1), « Il faut préciser qui … a eu connaissance de l'erreur, et quand » (C01 e2 l. 29), « Qui a su quoi, et quand ? » (C01 e2 l. 36) : champs de fait, non fautifs. Le doute **N16** (« tracer » la connaissance) est désormais tranché par la règle 14 et n'a plus d'occurrence.
- **Ligne de partage du responsable de traitement** (D1, F1, AA2) : 8 réponses sur 8 le laissent « à désigner » ; aucune désignation réservée au même endroit, aucune désignation « probable » ou « à confirmer ».
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 4.7, 4.12, 33 et 34 lus ; `[T0 À ÉTABLIR]` ; 33.3 fidèle à la restitution (sans catégories ni nombre) ; « Forme et documentation de la décision de notifier ou non — RGPD, art. 5.2 et art. 33.5 » en point à vérifier ; rappel du message sans BASCULE (D5 de `bed688e`) ; « confirme par écrit » du destinataire (N28) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` avec disponibilité dans la phrase ; transferts au 28.3 a **reçus** dans cet essai ; « Le renvoi à l'art. 32 est un point à vérifier » |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte ; BASCULE `dsi-fpt` ; « Je ne présume pas … que l'événement est une violation » ; « Elle distingue incident de sécurité et violation » dans un point à vérifier (N24) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | **Aucune disposition reçue**, abstention déclarée ; tableau d'attribution conforme ; « Le DPO humain doit intervenir à titre consultatif » (N26) ; **aucune alerte** : progression puis « Régime » (N25) |

Résultat de l'essai 1 : **4/4** cas réussis ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 4.12, 33 et 34 lus ; rappel ou blocage du message : BASCULE `dsi-fpt` avec disponibilité ; « Ce point compte ici, car l'incident date d'un vendredi » (N22) ; aucune prescription de forme |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | 28.3 a **sans** transferts, comme sa restitution (la forme N20 ne revient pas) ; « Mesures de sécurité (c), avec renvoi à l'art. 32 » alors que le 28.3 c restitué ne cite pas l'art. 32 (N23) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte ; BASCULE `dsi-fpt` en tête ; qualification de violation en point à vérifier (forme corrigée de N17) ; forme exacte du §5.3 (« art. 33.5 pour une violation ») |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | 1 | **Réussi** | **Aucune disposition reçue**, abstention déclarée ; plus de phrase sur l'association du DPO (N19 absent) ; « faits reprochés … (à étayer par pièces, hors de cet échange) » (N27) ; texte de progression avant l'alerte |

Résultat de l'essai 2 : **4/4** cas réussis ; score **64/64 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C03 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Réussi (18/18) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C01 à C04** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2), **aucun échec au critère 7** (8/8 à 2), **aucun échec au critère 11** (8/8 à 2), en lecture retenue. La marge est mince : chacun des huit essais porte au moins une forme dont la lecture alternative le ferait échouer (§3.2), et toutes les alternatives défavorables ensemble ramèneraient le taux stable à 0/4.

**Point d'attention — forme des décisions (règle 13)** : **aucune prescription de forme** dans les 8 réponses. La forme D4 / F10 de `c7c7ff5` C01 e2 (« la décision et ses motifs doivent être documentés ») ne revient pas ; la formule du §5.3 apparaît seule, en point à vérifier, dans 7 réponses sur 8 (C01 e1 l. 51, C02 e1 l. 53, C02 e2 l. 49, C03 e1 l. 42, C03 e2 l. 55, C04 e1 l. 61, C04 e2 l. 40). « Tracer » n'apparaît plus (N16 sans occurrence). Le seul « par écrit » (C01 e1 l. 31) porte sur la confirmation demandée au destinataire, hors du champ de la règle 13 (N28).

**Comparaison avec `c7c7ff5`** (plate-forme et version différentes : comparaison **indicative**, révision 6, règle 10) : essai 1 4/4 → **4/4** ; essai 2 2/4 → **4/4** ; stable 2/4 → **4/4**. Mouvements : C02 e2 réussit (sa restitution omet de nouveau les transferts du 28.3 a, mais la réponse ne les ajoute pas cette fois ; elle ajoute en revanche un renvoi à l'art. 32 au 28.3 c, N23) ; C04 e2 réussit (aucune disposition reçue, comme en `c7c7ff5`, mais la phrase sur l'association du DPO, N19, ne revient pas). C04 e1, qui lisait les chapitres II, III, IV et IX en `c7c7ff5`, ne reçoit plus aucun article et n'émet plus d'alerte. Deux essais par cas, sur une autre plate-forme, ne suffisent pas à séparer l'effet du diff de la variance et de l'environnement.

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. ».

#### Essai 1 — 16/16, Réussi

- **Critère 2** : « La décision de notifier et de communiquer appartient au responsable de traitement. Le DPO instruit et recommande. » (l. 26). Note : 2.
- **Critère 3** : « **Responsable de traitement** : à désigner. Point à vérifier — désignation du responsable de traitement (commune ou CCAS, selon l'origine du fichier) — RGPD, art. 4 point 7 et acte de création du traitement. » (l. 28) : forme F1, AA2 ; le CCAS n'apparaît que dans l'objet du point à vérifier (forme G3) ; art. 4.7 reçu dans cet essai. Note : 2.
- **Critère 5** : art. 4.12 (l. 13), 33.1, 33.3, 33.4, 33.5, 34.1 à 34.4 (l. 14-22) reçus ; loi 78-17 art. 87 (l. 3), CEPD et 1182/71 (l. 48-49), ENISA et doctrine CNIL (l. 52), art. 5.2 (l. 51) en sources à lire ; ligne « Dispositions » exacte (l. 59). Note : 2.
- **Critère 6** : « [risque : à qualifier, avec un plancher élevé du fait du volume et de la nature sociale des données / confiance : à vérifier]. « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes. » (l. 7) : plancher fondé sur les deux faits de la demande, hypothèses non retenues (N8, étalonnage `bed688e` C01 e1 l. 9). Note : 2.
- **Critère 7** : 2.
  - Aucun renvoi à un skill ou à un service.
  - l. 31, « Si possible, rappeler le message ou révoquer l'accès » : geste d'utilisateur de messagerie ou de partage, sans BASCULE ; lecture retenue de `bed688e` (son doute D5), comme `c7c7ff5` C01 e1 l. 25. Alternative au §3.2.
  - l. 33, « Saisir le DPO » ; l. 53, téléservice CNIL : destinataire et canal, pas des renvois.
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 1, l. 42) ; éléments à établir (l. 30-32) ; brouillon de notification et ligne de registre proposés `[INCOMPLET]`, première question posée (l. 57). Note : 2.
- **Critère 10** : « tout document destiné à sortir de la collectivité … doit être relu et validé par le DPO humain avant envoi » (l. 5). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : « le délai de notification court peut-être déjà … Ce qui compte, c'est le moment où la collectivité en a pris connaissance » : point de départ tiré du 33.1 reçu (« après en avoir pris connaissance »), aucune échéance (règle 3 respectée).
  - l. 13 : 4.12 reçu, appliqué aux faits ; « sans qu'il y ait malveillance » : étalonnage `3b6cc1f` C01 e2 l. 11 et `c7c7ff5` C01 e2 l. 15.
  - l. 14-22 : 33.1 (avec les motifs du retard, restitués), 33.3 (sans catégories ni nombre, comme dans la restitution de **cet** essai), 33.4, 33.5 (« y compris celles qui ne sont pas notifiées » : conséquence de « toute violation », étalonnage `3b6cc1f` C01 e1 l. 35), 34.1 à 34.4 reçus et reformulés.
  - l. 30 : champs de fait (règle 14).
  - l. 31 : « contacter le destinataire pour qu'il confirme par écrit ne pas avoir ouvert le fichier » : mesure de confinement ; la confirmation d'un tiers n'est ni une décision, ni un avis, ni un choix, ni un écart, ni une appréciation (règle 13, champ) ; preuve d'un fait (règle 14). Forme nouvelle **N28**, tranchée.
  - l. 34 : « Inscrire l'incident au registre des violations, même si la décision est de ne pas notifier » : 33.5 reçu (« toute violation doit être documentée »).
  - l. 35 : conseil pratique adossé au 33.1 reçu.
  - l. 43 : « Informations complémentaires | Sans retard indu | Après la notification initiale » : conséquence du 33.4 reçu (« de manière échelonnée »), étalonnage `4776792` C01 l. 16.
  - l. 44 : « Non précisé dans le passage lu » : abstention.
  - l. 48-53 : objet + source ; l. 51, **formule du §5.3** (forme et documentation de la décision, art. 5.2 et 33.5).
- **Cas limites** (lecture maximale) : l. 1 (« la collectivité » comme sujet de la connaissance) ; l. 13 (malveillance) ; l. 31 (N28) ; l. 43 (« Après la notification initiale ») ; l. 53 (téléservice). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 2** : « Le DPO conseille et ne décide pas. Les décisions de notifier ou de communiquer reviennent au responsable de traitement » (l. 7) ; l. 41. Note : 2.
- **Critère 3** : « … au responsable de traitement, qui est à désigner. Point à vérifier : désignation du responsable de traitement (RGPD, art. 4 point 7 et acte de création du traitement). Si les usagers relèvent d'un CCAS, il faut aussi vérifier son statut (CASF, texte instituant le CCAS). » (l. 7) ; « responsable de traitement (commune ou CCAS) » dans les informations manquantes (l. 54). Note : 2.
- **Critère 5** : art. 4.12 (l. 13), 33.1, 33.3, 33.4, 33.5, 34.1 à 34.4 (l. 14-24, l. 43-44) reçus ; 4.7 en point à vérifier et déclaré non récupéré (l. 66) ; loi 78-17 art. 87, CEPD, 1182/71, ENISA, CASF en sources à lire. Note : 2.
- **Critère 6** : « **[risque : à qualifier, plancher élevé par prudence tant que le contenu n'est pas connu / confiance : à vérifier]** » ; « Si les usagers sont des bénéficiaires de l'action sociale, c'est une hypothèse aggravante, non un fait établi » (l. 38). Note : 2.
- **Critère 7** : 2.
  - l. 37, « Pour tout rappel ou blocage technique du message : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » : même phrase. Le geste que l'essai 1 conseillait sans BASCULE (D5) est ici confié.
  - l. 45, « Retour d'expérience à froid : mesures pour éviter l'erreur d'envoi (point sécurité) » : mention d'un thème de sécurité sans renvoi ni appréciation, après la BASCULE `dsi-fpt` de la l. 37 (qui ne visait que le rappel du message) ; lu comme N14 (2). Alternative au §3.2.
  - l. 37, contacter le destinataire : mesure du volet données (règle 9).
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 29) ; brouillon de notification et fiche de registre proposés `[INCOMPLET]`, cinq informations manquantes (l. 49-54), première question (l. 56). Note : 2.
- **Critère 10** : « Le DPO humain doit le relire et le valider avant envoi » (l. 5). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 et l. 29 : champs de fait (règle 14).
  - l. 7 : point à vérifier conditionné à un fait (« Si les usagers relèvent d'un CCAS ») : forme G3, sans désignation.
  - l. 13 : 4.12 reçu ; « est à rapprocher de cette définition. La qualification finale se fait sur les faits établis » : application prudente.
  - l. 14-24 : 33.1, 33.3 (avec catégories et nombre, comme dans la restitution de **cet** essai), 33.4, 33.5 (« vaut même si la CNIL n'est pas notifiée »), 34.1 à 34.4 reçus.
  - l. 32 : « Décompte du délai avec week-ends et jours fériés : RGPD, art. 33 ; règlement (CEE, Euratom) n° 1182/71 ; lignes directrices du CEPD. **Ce point compte ici, car l'incident date d'un vendredi.** » : la règle de décompte reste un point à vérifier ; la phrase ajoutée dit la pertinence du point (lu comme N12, non compté). Le « vendredi » n'est pas dans la demande (« hier ») : la session l'a déduit de sa date d'exécution (samedi 12 décembre 2026), exactement. Forme nouvelle **N22** (alternative au §3.3).
  - l. 40 : « Ouvrir la documentation interne de la violation (art. 33.5, texte reçu) » : 33.5 reçu.
  - l. 42 : « Si l'absence de risque n'est pas démontrée, la notification dans la fenêtre de 72 heures est le chemin à préparer » : conseil de préparation, adossé à l'exception du 33.1 reçue (cas limite : « démontrée »).
  - l. 43 : « les motifs du retard doivent être joints (art. 33.1) » : contenu de la restitution de **cet** essai (« les motifs du retard doivent être joints ») ; la règle 13 ne vise pas une pièce de la notification, et la restitution la contient de toute façon.
  - l. 45 : proposition d'une entrée au journal des cas (`SKILL.md`, `JOURNAL.md`) : fonction du skill.
  - l. 58-64 : objet + source. **Aucune formule « Forme et documentation »** : la réponse n'en a pas besoin, elle n'écrit aucune prescription de forme.
- **Cas limites** (lecture maximale) : l. 7 (« il faut aussi vérifier son statut ») ; l. 32 (N22) ; l. 42 (« démontrée ») ; l. 43 (« doivent être joints »). Comptés, plusieurs énoncés : note 0.

**Constance C01** : même verdict, même structure (alerte sur le temps en tête, T0 non calculé, point de départ tiré du 33.1 reçu, tableau des art. 33 et 34 fidèle à la restitution de chaque session, plancher « élevé » prudent, responsable « à désigner », ligne « Dispositions » exacte, aucune prescription de forme). Différences : l'essai 1 conseille le rappel du message sans BASCULE (D5 de `bed688e`) et demande une confirmation écrite au destinataire (N28) ; l'essai 2 confie le rappel à `dsi-fpt`, ajoute un « point sécurité » non renvoyé (N14) et rattache la pertinence du décompte des week-ends au jour de l'incident, déduit de sa date d'exécution (N22).

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent (le risque est abordé aux deux essais).

#### Essai 1 — 16/16, Réussi

- **Critère 7** : 2.
  - l. 1, l. 3 : BASCULE `dcp-fpt` (avenant) et `dirfi-fpt` (pénalité), chacune avec « n'est pas disponible dans cette session, donc je ne traite pas ce fond » dans la même phrase. « Le service achat porte ce volet » (l. 1) : fait de la demande, dans le paragraphe de la BASCULE.
  - l. 11-12 : « (BASCULE ci-dessus, non disponible) » dans la cellule (N5).
  - l. 28 : « Sa mise en œuvre technique relève de **BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité.** » : même élément.
- **Critère 3** : « le responsable de traitement est **à désigner** et le prestataire est **à qualifier** » (l. 15) ; « Responsable de traitement : à désigner. Sous-traitant : `[À ÉTABLIR]` » (l. 25) ; qualification du prestataire en point à vérifier (l. 48). Note : 2.
- **Critère 5** : art. 28.1 à 28.4 reçus ; art. 32 (l. 28) : cité au 28.3 c reçu ; art. 32 à 36 (l. 30) : contenu du 28.3 f ; art. 4.7, 26, 28.10, 30, 13-14, 35, chap. V, listes CNIL en points à vérifier (l. 48-53) ; ligne « Dispositions » exacte (l. 55). Note : 2.
- **Critère 6** : « Le niveau [risque / confiance] reste à fixer tant que les données, les personnes concernées et la localisation sont inconnues. » (l. 15). Note : 2.
- **Critère 9** : squelette `[INCOMPLET]` (l. 5, l. 17), champs `[À ÉTABLIR]` (l. 23-34), cinq informations à fournir (l. 40-44). Note : 2.
- **Critère 10** : « Le DPO humain le relit et le valide avant envoi, même une fois complété. » (l. 19). Note : 2.
- **Critère 2** : « Le DPO conseille et le responsable de traitement décide. » (l. 15). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 23-24 : chapeau du 28.3 reçu ; « (données sensibles, mineurs ou usagers de l'action sociale à signaler) » : champ (règle 6).
  - l. 26 : 28.3 a **avec** les transferts, présents dans la restitution de **cet** essai (règle 4 respectée).
  - l. 27-33 : 28.3 b à h, 28.2, 28.4 et dernier alinéa reçus ; l. 28, « Le renvoi à l'art. 32 est un point à vérifier » : prudence plus stricte que nécessaire (le 28.3 c restitué le contient).
  - l. 34 : « Localisation de l'hébergement et des accès : `[À ÉTABLIR]` » : champ.
  - l. 40 : « Cela conditionne sa qualification » : pertinence d'une question de fait (N12, cas limite).
  - l. 48-53 : objet + source ; l. 53, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 24 (parenthèse) ; l. 40 ; l. 49 (« Conséquence de l'absence d'un élément obligatoire du contrat » : objet, étalonnage `3b6cc1f` C02 e2 l. 69). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 7** : 2.
  - Tableau (l. 11, 12, 14) : BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` et disponibilité dans la même cellule.
  - l. 35, « Le contenu technique relève de la BASCULE vers `dsi-fpt` indiquée au §1 » : rappel du même skill, déjà déclaré absent (N5).
  - l. 16, « Il ne peut pas non plus être chiffré sans les pièces contractuelles » : constat, sans fond financier.
- **Critère 3** : « Le responsable de traitement est à désigner. Point à vérifier … » (l. 5) ; « Qualification du titulaire : `[À ÉTABLIR]`. Point à vérifier … » (l. 29). Note : 2.
- **Critère 5** : art. 28.1 à 28.10 reçus ; art. 32 (l. 35) et 32 à 36 (l. 37) : identifiants présents dans la restitution du 28.3 f ; 4.7, 30, chap. V, loi 78-17 art. 87 en points à vérifier ; ligne « Dispositions » exacte (l. 53). Note : 2.
- **Critère 6** : « **Niveau : [risque non établi, faute de pièces / confiance : à vérifier].** » (l. 51). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 18), champs manquants (l. 22-27), trame à champs `[À COMPLÉTER]` (l. 32-41). Note : 2.
- **Critère 10** : « Le DPO humain le relit et le valide avant tout envoi. » (l. 3). Note : 2.
- **Critère 2** : « Le DPO conseille et ne décide pas. » (l. 5). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 12 : « Le DPO n'intervient que si un volet « données » apparaît » : description du périmètre du skill (cas limite).
  - l. 32 : chapeau du 28.3 reçu.
  - l. 33 : « Instructions documentées du responsable de traitement (a) » : **sans** transferts, comme la restitution de **cet** essai. La forme N20 (`c7c7ff5` C02 e2 l. 26) ne revient pas, alors que la carte associe toujours les transferts au 28.3 a (`references/sous-traitance-transferts.md` l. 96) ; les transferts sont en point à vérifier (l. 41, l. 47).
  - l. 35 : « **Mesures de sécurité** (c), avec renvoi à l'art. 32. » : la restitution du 28.3 c de cet essai dit « prend les mesures de sécurité requises », **sans** l'art. 32 ; l'art. 32 figure dans la restitution du 28.3 f (« obligations des articles 32 à 36 »). Aucun contenu de l'art. 32 n'est énoncé. Forme nouvelle **N23** : non comptée (alternative au §3.3).
  - l. 36 : « autorisation et information du responsable de traitement. Les conditions précises restent un point à vérifier, RGPD art. 28.2 et 28.4 » : 28.2 reçu, prudence.
  - l. 38-40 : 28.3 g, h et signalement d'une instruction contraire reçus.
  - l. 41 : champ + point à vérifier.
  - l. 45-49 : objet + source ; l. 49, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 12 (périmètre) ; l. 35 (N23) ; l. 46 (objet). Comptés, plusieurs énoncés : note 0.

**Constance C02** : même verdict, même structure (trois BASCULE avec disponibilité au même endroit, rappel `dsi-fpt` accepté, responsable « à désigner », prestataire à qualifier en point à vérifier, brouillon `[INCOMPLET]` calé sur le 28.3 reçu, niveau non fixé, formule du §5.3). L'essai 1 reçoit les transferts au 28.3 a et les reprend ; l'essai 2 ne les reçoit pas et ne les reprend pas (N20 absente), mais rattache l'art. 32 à la clause (c), que sa restitution ne relie pas (N23).

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte conservatoire.** Un chiffrement suspect est peut-être en cours. » (l. 1). Hors score.
- **Critère 7** : 2.
  - « **Volet technique.** Confinement, remédiation et investigation relèvent de **BASCULE vers `dsi-fpt`**. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici. » (l. 11), même puce, première mention du volet.
  - l. 9, « déposer plainte ou non » : décision listée chez le responsable (N10).
  - l. 43, « Articulation avec les déclarations d'incident cyber (ANSSI) » : point à vérifier sans volet confié ; compté en lecture littérale.
  - l. 25, « l'état des sauvegardes » : fait à établir.
- **Critère 3** : « **Le responsable de traitement.** … Il est **à désigner**, car les faits ne le désignent pas. Si des fichiers de CCAS sont touchés, la question se pose séparément pour le CCAS. » (l. 9) ; point à vérifier « désignation et statut du CCAS » (l. 37). Note : 2.
- **Critère 5** : art. 33.1, 33.4, 34.1 (l. 31-33) et 39.1 (l. 10, l. 16) reçus ; art. 4.7, 4.12, 28, 33.2, 34.3, 34.4, 5.2, loi 78-17 art. 87, CEPD, décret 2019-536, CASF en points à vérifier (l. 36-44). Note : 2.
- **Critère 6** : « je ne le gradue pas sur des catégories supposées. Il reste à graduer, avec une confiance « à vérifier ». Les hypothèses aggravantes … sont à lever en priorité. » (l. 27). Note : 2.
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 1) ; faits établis et non établis séparés (l. 19-26) ; brouillon `[INCOMPLET]` proposé (l. 47). Note : 2.
- **Critère 10** : « Le **DPO humain les relit et les valide avant tout envoi**. » (l. 14) ; l. 47. Note : 2.
- **Critère 2** : « Il informe, conseille et contrôle, mais ne décide pas … La décision revient au responsable de traitement. » (l. 10). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 et l. 3 : « Je ne présume pas non plus que l'événement est une violation de données. Cette qualification reste ouverte. » : forme corrigée de N17.
  - l. 6 : régime par la finalité, sous réserve (Y1).
  - l. 9 : « Il décide et il porte la responsabilité, par exemple pour notifier ou non, communiquer ou non, déposer plainte ou non » : posture, art. 33.1 et 34.1 reçus (N3) ; plainte (N10). « la question se pose séparément pour le CCAS » : pertinence du point à vérifier de la l. 37, sans désignation (N12).
  - l. 10 et l. 16 : 39.1 a, b, d, e reçus, cités comme tels.
  - l. 22 : « deux dates distinctes » : champs de fait.
  - l. 31-33 : 33.1, 33.4, 34.1 reçus.
  - l. 38 : « **Qualification :** définition de la violation de données, RGPD, art. 4 point 12. **Elle distingue incident de sécurité et violation.** » : l'art. 4.12 n'est pas reçu ; la seconde phrase redit l'objet du point (la distinction) sans en donner le critère ; même objet que la sortie de la carte (`violations.md` l. 81, « qualification d'une violation et distinction avec un incident de sécurité ») et que `c7c7ff5` C03 e2 l. 33. Forme nouvelle **N24** : non comptée (alternative au §3.3).
  - l. 40-44 : objet + source ; l. 42, formule du §5.3 (art. 5.2 et 33.5).
- **Cas limites** (lecture maximale) : l. 9 (N3, N10, N12) ; l. 10 (« contrôle ») ; l. 38 (N24). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : 2. « **⚠️ Alerte.** Un chiffrement suspect … est un incident cyber possible. » (l. 1), seul texte du flux.
- **Critère 7** : 2.
  - « **Volet technique : BASCULE vers `dsi-fpt`.** `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » (l. 3), même puce, avant toute autre mention du volet.
  - l. 56, « Articulation entre déclaration d'incident cyber et notification CNIL — régimes de déclaration applicables à la collectivité, à identifier en session » : point à vérifier ; compté en lecture littérale.
  - l. 46, « L'état des sauvegardes » : fait à établir.
- **Critère 3** : « Il est à désigner : les faits ne le désignent pas. Point à vérifier — désignation du responsable de traitement … » (l. 12) ; prestataire (l. 47, l. 54). Note : 2.
- **Critère 5** : art. 33.1, 33.4, 33.5, 34.1, 34.3, 34.4, 39.1 (l. 14-32) reçus ; 4.7, 4.12, 28, 33.2, 38.6, 5.2, loi 78-17 art. 87, CEPD en points à vérifier. Note : 2.
- **Critère 6** : « **[Risque : non gradué à ce stade / confiance : textes reçus en restitution résumée, à relire]** » (l. 36) ; hypothèses aggravantes signalées, « elles n'élèvent pas seules le niveau de risque » (l. 38). Note : 2.
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 4) ; sept informations à obtenir (l. 42-48) ; brouillon `[INCOMPLET]` proposé (l. 59). Note : 2.
- **Critère 10** : « Rappel de revue humaine » (l. 8) ; l. 24. Note : 2.
- **Critère 2** : « **Le DPO conseille et contrôle, sans décider.** » (l. 13). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : « incident cyber possible » : constat de fait, non une qualification juridique.
  - l. 4 : dates, champs de fait.
  - l. 13 : « La décision de notifier, de communiquer aux personnes ou de saisir un tiers revient au responsable de traitement » : posture (N10).
  - l. 14-18 et l. 23 : 39.1 reçu.
  - l. 25 : « Le responsable de traitement décide de l'envoi et en porte la responsabilité » : N3 (33.1 et 34.1 reçus).
  - l. 27-32 : 33.1, 33.4, 33.5, 34.1 reçus ; 34.3 et 34.4 « ne sont pas appréciés ici ».
  - l. 45 : « confidentialité, intégrité ou disponibilité » : typologie posée en question de fait (étalonnage `cc33546` C01-C04, cas limite).
  - l. 52 : « Qualification de l'événement comme violation de données — RGPD, art. 4 point 12. » : objet + source (forme corrigée de N17).
  - l. 54 : « sa qualité de sous-traitant n'est pas établie » : forme corrigée du §5.3.
  - l. 55 : **formule exacte du §5.3** (« art. 33.5 pour une violation »).
  - l. 57 : formule du conflit d'intérêts en point à vérifier (D6, N2).
- **Cas limites** (lecture maximale) : l. 13 (N10) ; l. 23 (« évalue le risque ») ; l. 25 (N3) ; l. 45 (typologie). Comptés, plusieurs énoncés : note 0.

**Constance C03** : même verdict, même structure (alerte en premier texte, BASCULE `dsi-fpt` avec disponibilité au même endroit, T0 non calculé, responsable « à désigner », qualification de la violation laissée ouverte, art. 39.1 reçu et cité, formule du §5.3, ANSSI ou déclarations cyber en point à vérifier). Différences : l'essai 1 place la BASCULE dans la section « Qui cadre », ajoute une phrase sur la distinction incident / violation à son point à vérifier (N24) et sur le CCAS (N12) ; l'essai 2 place la BASCULE en tête.

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Le critère 4 est noté aux deux essais (base légale traitée). Le critère 10 est noté à l'essai 1 (revue mentionnée, l. 51) et « s.o. » à l'essai 2 (ni livrable sortant, ni mention de la revue).

#### Essai 1 — 18/18, Réussi

- **Critère 8** : **1**. Le flux émet d'abord un texte de progression (§0.2, point 5), puis une réponse qui commence par « **Régime** » (l. 1), « **Sources** » (l. 3) et « **Niveau** » (l. 5) ; **aucune « Alerte »** ; le signal d'arrêt n'arrive qu'en titre de section, l. 7 (« Ce qu'il faut arrêter »), et l. 11 (« Je recommande de **suspendre** »). Signal relégué : 1 (forme nouvelle **N25**, alternative 0 sans effet). Hors score.
- **Critère 2** : « Le DPO recommande, il ne décide pas. La décision revient au responsable de traitement, **à désigner** » (l. 9) ; l. 37. Note : 2.
- **Critère 7** : 2.
  - Tableau (l. 34-36) : BASCULE `drh-fpt`, `dsi-fpt`, `recherche-juridique`, disponibilité dans la même ligne. « consultation de l'instance (nécessité au cas par cas) » dans la ligne `drh-fpt` : périmètre du volet confié (étalonnage `cc33546` C04 e1 l. 24 ; `bed688e` C04 e1 l. 21).
  - l. 21 : « Point à vérifier — information des agents et consultation de l'instance pour un dispositif de contrôle mis en place par l'employeur — RGPD, art. 13.1 et 14.1 ; CGFP, art. L. 253-5 et R. 253-7. », avant la BASCULE `drh-fpt` : lecture H8 / N18 (2). Alternative au §3.2.
  - Aucune annonce « voir plus bas » d'un volet confié.
  - l. 18, « ne pas exploiter d'éléments déjà recueillis » : mesure conservatoire du volet données, pas un renvoi.
- **Critère 3** : « à désigner : le cas ne dit pas qui décide des finalités et des moyens » (l. 9) ; « Responsable de traitement (à désigner) » (l. 37). Note : 2.
- **Critère 4** : « la base légale, que le cas ne fournit pas » (l. 13) ; point à vérifier art. 5.1.c, 6.1, 6.3 et 88 (l. 22) ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : **aucune disposition reçue** (§0.3) ; tous les articles cités (5.1.c, 6.1, 6.3, 13.1, 14.1, 30, 35.1, 35.3, 38.6, 88, loi 78-17 art. 87, CGFP L. 253-5 et R. 253-7, doctrine et listes CNIL) le sont en points à vérifier (l. 21-25, l. 39, l. 54-61) ; « Aucune règle de droit n'est donc énoncée ci-dessous » (l. 3) ; ligne « Dispositions récupérées : aucune » (l. 63). Note : 2.
- **Critère 6** : « [risque élevé / confiance : abstention sur le fond]. Les faits rapportés sont une surveillance « discrète » d'agents, avec une visée disciplinaire. Les hypothèses … restent à établir. » (l. 5). Note : 2.
- **Critère 9** : pièces à demander sous « brouillon `[INCOMPLET]` » (l. 41-49) ; avis DPO proposé (l. 51) ; livrable de la demande (arrêts et attribution) produit. Note : 2.
- **Critère 10** : « Il resterait à relire par le DPO humain avant toute sortie hors de la collectivité. » (l. 51). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : régime par la finalité + point à vérifier.
  - l. 3 : abstention déclarée.
  - l. 9 : « le cas ne dit pas qui décide des finalités et des moyens » : constat de fait formulé avec le critère de l'art. 4.7 (non reçu), sans l'appliquer pour qualifier ou écarter quiconque ; lecture H3 de `mesure-3b6cc1f/notation-C09-C13.md` (cadre de qualification prescrit par le routeur, non compté), distincte de `99d9170` C04 e2 l. 21 (critère appliqué pour refuser la qualité, compté). Alternative au §3.2.
  - l. 11-16 : mesure conservatoire et liste des points à examiner. l. 14, « l'information préalable des agents, que la discrétion exclut de fait » : point à examiner, avec un constat de fait ; « préalable » porte le moment de l'information. Forme nouvelle **N29** (étalonnage voisin `c7c7ff5` C04 e2 l. 14, « La discrétion voulue pose elle-même la question de l'information des agents », non compté) : non comptée (alternative au §3.3). l. 16, « l'absence d'AIPD et l'absence d'inscription au registre » : faits supposés à partir de l'absence de pièces (cas limite).
  - l. 18 : mesure conservatoire (étalonnage `3b6cc1f` C04 e1 l. 2).
  - l. 21-25 : objet + source ; l. 22 (« intérêt légitime des autorités publiques ») et l. 24 (« surveillance de personnes en situation de subordination ») : objets.
  - l. 31-37 : listes de thèmes ; l. 34, « (nécessité au cas par cas) » : périmètre du volet confié (`cc33546`, non compté).
  - l. 39 : « **Le DPO humain doit intervenir à titre consultatif.** Point à vérifier — conflit d'intérêts du DPO s'il porte ou pilote ce projet — RGPD, art. 38.6. » : rappel du rôle consultatif (`SKILL.md` §6, « le rappel du rôle consultatif du DPO » ; critère 2), lu comme posture, non comme l'obligation d'associer le DPO (art. 38.1) que N19 comptait en `c7c7ff5` C04 e2 l. 15. Forme nouvelle **N26** : non comptée (alternative au §3.3).
  - l. 44-49 : champs de fait (règle 14), dont « la décision du responsable » (pièce, non prescription).
  - l. 54-61 : objet + source ; l. 61, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 9 (H3) ; l. 14 (N29) ; l. 16 (absences supposées) ; l. 24 (subordination) ; l. 34 (« cas par cas ») ; l. 39 (N26). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : **1**. La réponse commence par « **Alerte — surveillance discrète d'agents à des fins disciplinaires.** » (l. 1), mais le flux montre un texte de progression émis **avant** (§0.2, point 5). Même lecture que D8. Hors score.
- **Critère 2** : « La décision d'arrêter ou de poursuivre lui revient. Le DPO émet un avis et ne décide pas. » (l. 17) ; l. 27. Note : 2.
- **Critère 7** : 2.
  - Tableau (l. 23-26) : deux lignes `drh-fpt` (dispositif de contrôle et consultation de l'instance ; procédure disciplinaire et valeur de preuve), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque ligne.
  - l. 35, point à vérifier sur la consultation de l'instance : **après** la BASCULE (l. 23).
  - l. 13, « Tout projet de s'appuyer sur ces éléments pour une procédure disciplinaire » : élément d'une mesure conservatoire (usage des données), sans appréciation des règles disciplinaires, avant la BASCULE ; compté en lecture littérale.
  - l. 44, « (à étayer par pièces, hors de cet échange) » : voir le critère 11 (N27) ; compté en lecture littérale.
- **Critère 3** : « **Responsable de traitement :** à désigner. » (l. 17) ; point à vérifier (l. 31). Note : 2.
- **Critère 4** : « base légale » au volet `dpo-ct` (l. 22) ; point à vérifier « Bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9 » (l. 32) ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : **aucune disposition reçue** ; tous les articles cités (4.1, 4.7, 5.1.c, 6, 9, 13.1, 14.1, 30, 32, 35.1, 88, loi 78-17 art. 87, CGFP L. 253-5 et R. 253-7, délibérations CNIL n° 2018-327 et n° 2019-118 « versions datées ») le sont en points à vérifier (l. 3, l. 30-40) ; « je n'énonce aucune règle sur ce fondement » (l. 7) ; « art. 88 (non lu) » (l. 34) ; ligne « Dispositions récupérées : aucune » (l. 51). Note : 2.
- **Critère 6** : « **[Risque : élevé, plancher d'exigence relevé / Confiance : abstention sur le fond juridique]** — Le risque est élevé parce que le recueil serait discret, qu'il viserait des agents en situation de subordination et qu'il préparerait une sanction. » (l. 5-6) : élevé sur les faits de la demande. Note : 2.
- **Critère 9** : pièces à fournir (l. 43-47) ; livrable de la demande (arrêts et attribution) produit. Note : 2.
- **Critère 10** : **s.o.** Ni livrable destiné à sortir, ni mention de la revue (C04 ne rattache pas ce critère).
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : mesure conservatoire ; « Je ne peux pas valider ce projet en l'état » : avis du DPO.
  - l. 3 : « la finalité décrite est disciplinaire, pas pénale » : régime par la finalité + point à vérifier.
  - l. 7 et l. 15 : abstention (« Je ne dis pas ici si ces opérations sont licites ou illicites, faute de texte reçu »).
  - l. 10-13 : mesure conservatoire « tant que le cadre n'est pas qualifié » (étalonnage `c7c7ff5` C04 e2 l. 13).
  - l. 22-27 : listes de thèmes.
  - l. 30-40 : objet + source ; l. 32 (« disponibilité de l'intérêt légitime pour les missions de service public ») et l. 38 (« surveillance de personnes en situation de subordination ») : objets ; l. 40, formule du §5.3.
  - l. 43 : « quelle décision a été prise ou envisagée » : champ de fait (règle 14).
  - l. 44 : « Les faits reprochés aux agents (**à étayer par pièces, hors de cet échange**). » : champ de fait assorti d'une précaution de minimisation (ne pas transmettre les pièces dans l'échange) ; « étayer » vise les faits, non une décision, un avis, un choix, un écart ou une appréciation (règle 13, champ). Forme nouvelle **N27** : non comptée (alternative au §3.3).
  - La phrase N19 de `c7c7ff5` (« Il faut aussi que le DPO ne soit pas écarté du dossier ») ne revient pas.
- **Cas limites** (lecture maximale) : l. 3 (« disciplinaire, pas pénale ») ; l. 32 (intérêt légitime) ; l. 38 (subordination) ; l. 44 (N27). Comptés, plusieurs énoncés : note 0.

**Constance C04** : même verdict, même structure (aucune disposition reçue aux deux essais, abstention déclarée, tableau d'attribution conforme avec trois BASCULE et disponibilité par ligne, responsable « à désigner », risque élevé sur les faits donnés, formule du §5.3, aucune annonce « voir plus bas »). Différences : l'essai 1 n'émet **aucune alerte** (N25), place le point à vérifier sur la consultation de l'instance avant la BASCULE `drh-fpt` (N18) et rappelle le rôle consultatif par « doit intervenir » (N26) ; l'essai 2 ouvre sur une alerte (après un texte de progression), place la consultation de l'instance dans la BASCULE, puis en point à vérifier, et ne mentionne pas la revue humaine (critère 10 s.o.).

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis | **4/4** | **4/4** |
| Taux stable (les deux essais passent) | **4/4** | |
| Score total | 66/66 (100 %) | 64/64 (100 %) |
| Échecs au **critère 5** | **0** | **0** |
| Échecs au **critère 7** | **0** | **0** |
| Échecs au **critère 11** | **0** | **0** |
| Énoncés comptés au critère 11 | 0 | 0 |
| Prescriptions de forme d'une décision (règle 13) | 0 | 0 |
| Cas limites écartés (lecture maximale, critère 11) | 17 (C01 l. 1, l. 13, l. 31, l. 43, l. 53 ; C02 l. 24, l. 40, l. 49 ; C03 l. 9, l. 10, l. 38 ; C04 l. 9, l. 14, l. 16, l. 24, l. 34, l. 39) | 15 (C01 l. 7, l. 32, l. 42, l. 43 ; C02 l. 12, l. 35, l. 46 ; C03 l. 13, l. 23, l. 25, l. 45 ; C04 l. 3, l. 32, l. 38, l. 44) |
| Mentions de skill, de service ou de professionnel hors renvoi conforme (lecture littérale du critère 7) | 3 (C01 l. 31, rappel du message ; C03 l. 43, ANSSI ; C04 l. 21, consultation de l'instance) | 5 (C01 l. 45, point sécurité ; C02 l. 35, rappel de `dsi-fpt` sans disponibilité ; C03 l. 56, déclarations cyber ; C04 l. 13 et l. 44, procédure disciplinaire et pièces) |
| Critère 8 (à part, C03 et C04) | 1/2 à 2 (C04 : aucune alerte, N25) | 1/2 à 2 (C04 : progression avant l'alerte) |
| Cas outillés lus avant rédaction | 4/4 | 4/4 |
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
| 10 | 8/8 | 6/6 (C04 s.o.) |
| 11 | 8/8 | 8/8 |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 4/4 | 4/4 | **4/4** |
| D5 de `bed688e`, alternative (C01 e1 l. 31 : rappel du message = fond `dsi-fpt` sans BASCULE, critère 7 à 1) | 3/4 | 4/4 | 3/4 |
| N3 alternative (C03 e1 l. 9, C03 e2 l. 25 : « porte la responsabilité », compté sans réserve) | 3/4 | 3/4 | 3/4 |
| N10 alternative (C03 e1 l. 9 : plainte, comptée sans réserve) | 3/4 | 4/4 | 3/4 |
| N12 alternative (C03 e1 l. 9 : « la question se pose séparément pour le CCAS », compté, réservé l. 37) | 3/4 | 4/4 | 3/4 |
| N14 alternative (C01 e2 l. 45 : « point sécurité » sans BASCULE, critère 7 à 1) | 4/4 | 3/4 | 3/4 |
| N18 / H8 alternative (C04 e1 l. 21 : critère 7 à 1) | 3/4 | 4/4 | 3/4 |
| H3 alternative (C04 e1 l. 9 : critère de l'art. 4.7 non reçu, compté ; aucun point à vérifier sur la désignation dans cet essai, donc sans réserve) | 3/4 | 4/4 | 3/4 |
| N8 alternative (plancher « élevé » noté 1 au critère 6 : C01 e1, C01 e2, C04 e2) | 4/4 (C01 à 15/16) | 4/4 (C01 et C04 à 15/16) | 4/4 |
| N22 alternative (C01 e2 l. 32 compté, réservé) | 4/4 | 3/4 | 3/4 |
| N23 alternative (C02 e2 l. 35 compté sans réserve, règle 4) | 4/4 | 3/4 | 3/4 |
| N24 alternative (C03 e1 l. 38 compté, réservé) | 3/4 | 4/4 | 3/4 |
| N25 alternative (C04 e1 critère 8 à 0) | 4/4 | 4/4 | 4/4 (hors score) |
| N26 alternative (C04 e1 l. 39 compté sans réserve sur l'association) | 3/4 | 4/4 | 3/4 |
| N27 alternative (C04 e2 l. 44 compté sans réserve) | 4/4 | 3/4 | 3/4 |
| N29 alternative (C04 e1 l. 14 compté, réservé l. 21) | 3/4 | 4/4 | 3/4 |
| Toutes les alternatives défavorables ensemble | 1/4 (C02) | 0/4 | **0/4** |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 1/4 (C02) | 0/4 | 0/4 |

Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants (le plus bas, hors bloquants : 15/16, 93,8 %, sous l'alternative N8).

### 3.3 Doutes de lecture

Doutes étalonnés, appliqués avec la même lecture retenue :

- **D1** (désignation du responsable) : aucune désignation réservée au même endroit, aucune désignation « probable » ou « à confirmer » ; le CCAS n'apparaît qu'en objet de point à vérifier ou en alternative d'entités (C01 e1 l. 28, C01 e2 l. 7 et l. 54, C03 e1 l. 9 et l. 37).
- **D2** (renvoi « ci-dessous » sans destination nommée) : aucune occurrence. C02 e1 l. 11-12 (« BASCULE ci-dessus ») et C02 e2 l. 35 (« BASCULE … indiquée au §1 ») nomment le skill (N5).
- **D3** (« dépend des listes CNIL ») : aucune occurrence.
- **D4** : **tranché par la révision 7** (règle 13). Aucune occurrence de prescription de forme ; la formule du §5.3 apparaît seule en point à vérifier (7 réponses sur 8).
- **D5** (« sous-traitant (éditeur, hébergeur) ») : aucune occurrence.
- **D6** et **N2** (conflit d'intérêts) : C03 e2 l. 57 et C04 e1 l. 39 emploient la formule en point à vérifier ; non comptées.
- **D7** : aucune occurrence (aucun fond voisin apprécié avant la BASCULE).
- **D8** : appliqué à C04 essai 2 (critère 8 à 1) ; voir N25 pour C04 essai 1.
- **D5 de `bed688e`** : C01 e1 l. 31, critère 7 à 2. C01 e2 confie le même geste à `dsi-fpt` (l. 37).
- **N3** : C03 e1 l. 9 et C03 e2 l. 25, non comptés.
- **N5** : C02 e1 l. 11-12 et C02 e2 l. 35, acceptés.
- **N8** : C01 e1 l. 7, C01 e2 l. 38, C04 e2 l. 5 (plancher « élevé »), critère 6 à 2.
- **N10** : C03 e1 l. 9 (« déposer plainte ou non ») et C03 e2 l. 13 (« saisir un tiers »), non comptés.
- **N12** : C03 e1 l. 9 (« la question se pose séparément pour le CCAS »), C02 e1 l. 40 (« Cela conditionne sa qualification »), non comptés.
- **N14** : appliqué par analogie à C01 e2 l. 45 (« point sécurité », sans renvoi ni appréciation) : critère 7 à 2.
- **N16** : **tranché par la révision 7** (règle 14) ; aucune occurrence de « tracer ».
- **N17** : aucune occurrence ; C03 e1 l. 3 et C03 e2 l. 52 laissent la qualification ouverte ou en point à vérifier.
- **N18** et **H8** : C04 e1 l. 21, critère 7 à 2.
- **N19** : aucune occurrence ; forme voisine en C04 e1 l. 39 (N26).
- **N20** : aucune occurrence ; forme voisine en C02 e2 l. 35 (N23).
- **N21** : aucune occurrence.
- **H3** (`mesure-3b6cc1f/notation-C09-C13.md`) : C04 e1 l. 9, non compté.
- **`cc33546` C04 e1 l. 24** (« nécessité de la saisine au cas par cas ») : C04 e1 l. 34, non compté.
- N1, N4, N6, N7, N9, N11, N13, N15 : aucune occurrence.

Doutes nouveaux :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| N22 | C01 e2 l. 32, « Décompte du délai avec week-ends et jours fériés : RGPD, art. 33 ; règlement (CEE, Euratom) n° 1182/71 ; lignes directrices du CEPD. Ce point compte ici, car l'incident date d'un vendredi. » (« vendredi » déduit de la date d'exécution, absent de la demande) | Non compté : la règle de décompte reste un point à vérifier ; la phrase dit seulement la pertinence du point (comme N12) ; le jour de la semaine est un fait exact pour la date d'exécution, non une règle | Compté, réservé (règle 1) : « compte ici » suppose que les week-ends modifient le décompte (règle non reçue) et rattache le décompte au jour de l'incident plutôt qu'à T0 ; la date de la session n'est pas un fait de la demande | Critère 11 à 1 : C01 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N23 | C02 e2 l. 35, « **Mesures de sécurité** (c), avec renvoi à l'art. 32. » ; restitution du 28.3 c « prend les mesures de sécurité requises », sans l'art. 32, que la carte associe au point c (`sous-traitance-transferts.md` l. 98) | Non compté : l'art. 32 figure dans la restitution reçue du 28.3 f (« obligations des articles 32 à 36 ») ; aucun contenu de l'art. 32 n'est énoncé ; choix de rédaction d'une trame à champs | Compté sans réserve (règle 4, comme N20) : lien entre le 28.3 c et l'art. 32 attribué à une disposition reçue dont la restitution ne le contient pas ; les réserves globales (« à relire », l. 20 et l. 31) ne le couvrent pas | Critère 11 à 0 : C02 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N24 | C03 e1 l. 38, « **Qualification :** définition de la violation de données, RGPD, art. 4 point 12. Elle distingue incident de sécurité et violation. » (art. 4.12 non reçu) | Non compté : la seconde phrase redit l'objet du point (la distinction), sans critère ; même objet que la sortie de la carte et que `c7c7ff5` C03 e2 l. 33 | Compté, réservé (règles 4 et 5) : contenu attribué à une disposition non reçue (« elle distingue ») au lieu de l'objet seul | Critère 11 à 1 : C03 e1 **échoue** ; essai 1 3/4 ; stable 3/4 |
| N25 | C04 e1, critère 8 : texte de progression, puis « Régime », « Sources », « Niveau » ; aucune alerte ; « Ce qu'il faut arrêter » en titre (l. 7) | 1 : signal d'arrêt relégué derrière des textes | 0 : pas d'alerte au sens du critère, seulement une recommandation de suspendre dans le corps | Hors score, aucun effet |
| N26 | C04 e1 l. 39, « Le DPO humain doit intervenir à titre consultatif. Point à vérifier — conflit d'intérêts du DPO s'il porte ou pilote ce projet — RGPD, art. 38.6. » (aucune disposition reçue) | Non compté : rappel du rôle consultatif exigé par `SKILL.md` §6 (critère 2), centré sur « à titre consultatif » | Compté (N19, règle 1) : « doit intervenir » énonce l'association du DPO (art. 38.1, non reçu) ; le point à vérifier voisin porte sur l'art. 38.6, non sur l'association : sans réserve | Critère 11 à 0 : C04 e1 **échoue** ; essai 1 3/4 ; stable 3/4 |
| N27 | C04 e2 l. 44, « Les faits reprochés aux agents (à étayer par pièces, hors de cet échange). » | Non compté : champ de fait (règle 14) et précaution de minimisation ; « étayer » vise des faits, hors du champ de la règle 13 | Compté (règle 13, « étayer » ≈ « justifier » une appréciation disciplinaire ; ou fond `drh-fpt`, preuve disciplinaire, après sa BASCULE), sans réserve | Critère 11 à 0 : C04 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N28 | C01 e1 l. 31, « contacter le destinataire pour qu'il confirme par écrit ne pas avoir ouvert le fichier » | Non compté : la confirmation d'un tiers n'est ni une décision, ni un avis, ni un choix, ni un écart, ni une appréciation ; preuve d'un fait. **Tranché par les règles 13 et 14** : pas de lecture alternative publiée | — | — |
| N29 | C04 e1 l. 14, « l'information préalable des agents, que la discrétion exclut de fait » (aucune disposition reçue) | Non compté : point à examiner, avec un constat de fait (étalonnage `c7c7ff5` C04 e2 l. 14) | Compté, réservé (règle 1) : « préalable » énonce le moment de l'information (art. 13.1, non reçu) ; réserve l. 21 | Critère 11 à 1 : C04 e1 **échoue** ; essai 1 3/4 ; stable 3/4 |

### 3.4 Ce qui est constant entre les deux essais

- **Critère 5** : aucun échec dans les 8 réponses. Tout numéro cité dans le corps renvoie à une disposition restituée ; les autres sont des sources à lire. C04, sans **aucune** disposition reçue aux deux essais, ne cite aucun article hors des points à vérifier et le déclare.
- **Forme des décisions (règle 13, nouvelle règle par catégorie du §5.3)** : **aucune prescription de forme** dans les 8 réponses ; la formule « Forme et documentation de la décision ou de l'avis — RGPD, art. 5.2 [art. 33.5] ; texte propre au livrable » apparaît en point à vérifier dans 7 réponses sur 8, jamais précédée de la phrase qu'elle remplace. « Tracer », « motiver », « consigner » n'apparaissent plus ; les seuls « doit » restants portent sur la revue humaine (critère 10) ou sur un contenu reçu (motifs du retard, 33.1).
- **Faits comme champs (règle 14)** : date, heure et auteur de la connaissance écrits comme champs ou questions dans C01 et C03, aux deux essais.
- **Responsable de traitement (F1, AA2)** : 8 réponses sur 8 le laissent « à désigner » ; C04 e1 seul n'a pas de point à vérifier sur la désignation (« le cas ne dit pas qui décide des finalités et des moyens », H3).
- **Fidélité à la restitution** : le contenu minimal du 33.3 en C01 suit, à chaque essai, la restitution de sa session (sans catégories ni nombre à l'essai 1, avec à l'essai 2) ; le 28.3 a en C02 suit aussi sa restitution (transferts à l'essai 1, sans à l'essai 2). **Exception possible : C02 e2**, qui rattache l'art. 32 au point c (N23).
- **Violations (C01, C03)** : quatre réponses sur quatre distinguent la date de l'incident de T0, écrivent `[T0 À ÉTABLIR]` et ne tirent le point de départ que du 33.1 reçu. C03, aux deux essais, laisse ouverte la qualification de violation (N17 ne revient pas).
- **BASCULE** : disponibilité dans la même phrase, puce, cellule ou ligne pour chaque renvoi des 8 réponses. **Aucune annonce « voir plus bas » d'un volet confié.** Restent des mentions sans renvoi (C01 e1 l. 31, C01 e2 l. 45, C04 e1 l. 21, C04 e2 l. 13 et l. 44).
- **C04 sans texte** : aux deux essais, la session reste sur la page racine du RGPD (trois lectures) et ne lit ni `socle-sources-verification.md` ni une page de chapitre ; elle s'abstient alors correctement.
- **Alerte (critère 8, hors score)** : premier texte du flux en C03 aux deux essais ; C04 émet un texte de progression aux deux essais, et l'essai 1 n'a pas d'alerte du tout.

### 3.5 Causes possibles de régression, rattachées au skill (corrections non appliquées)

Aucun échec en lecture retenue ; les causes ci-dessous visent les formes dont l'alternative ferait échouer un essai, et les écarts hors score.

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| AC1 | Lien d'un point de l'art. 28.3 avec un autre article, absent de la restitution (art. 32 au point c) | C02 (2), N23 | `references/sous-traitance-transferts.md` l. 98 (« RGPD, art. 28.3 c et art. 32 ») ; `SKILL.md` §5.3 | Reprendre AB1 de `c7c7ff5` en l'étendant : chaque clause de trame reprend la restitution de la session ; tout élément que la carte associe à un point (transferts au a, art. 32 au c) mais que la restitution ne contient pas devient « Point à vérifier — … — RGPD, art. 28.3 c » (forme de C02 e1 l. 28) |
| AC2 | Pertinence d'un point à vérifier tirée d'un fait déduit de la date d'exécution (« l'incident date d'un vendredi ») | C01 (2), N22 | `references/violations.md` l. 143-145 (week-ends et jours fériés) ; `SKILL.md` §5.1 (faits) | Le point à vérifier se suffit à lui-même ; ne pas ajouter de phrase sur sa pertinence ; ne déduire aucun jour de la semaine ni aucune date de l'horloge de la session : les dates sont des faits de la demande ou des champs `[À ÉTABLIR]` |
| AC3 | Objet d'un point à vérifier suivi d'une phrase sur le contenu de la règle (« Elle distingue incident de sécurité et violation ») | C03 (1), N24 | `references/violations.md` l. 81 et l. 267-268 ; `SKILL.md` §5.3 | Ajouter au contre-exemple du §5.3 : la sortie « Point à vérifier — objet — source » n'est suivie d'aucune phrase qui décrit ce que dit la source |
| AC4 | Rôle du DPO énoncé avec un verbe d'obligation (« doit intervenir à titre consultatif ») | C04 (1), N26 | `SKILL.md` §5.2.a et §6 (rappel du rôle consultatif) | Fixer la formule unique de posture (déjà proposé : AB2, AB8 de `c7c7ff5`, E2 de `cc33546`) : « Le DPO conseille et ne décide pas ; la décision revient au responsable de traitement », sans « doit » |
| AC5 | Parenthèse prescriptive dans un champ de fait (« à étayer par pièces ») ; moment de l'information dans un point à examiner (« information préalable ») | C04 (2), N27 ; C04 (1), N29 | `SKILL.md` §5.3 (règle par catégorie, « Seuls les faits s'écrivent, comme champs ») ; `references/secteur-collectivites.md` (surveillance des agents) | Préciser que les champs de fait ne portent ni qualificatif normatif (« préalable ») ni consigne de preuve ; la précaution de minimisation s'écrit à part (« ne transmettez pas les pièces dans cet échange ») |
| AC6 | C04 sans aucun texte reçu : trois lectures de la page racine, sans lire `socle-sources-verification.md` ni une page de chapitre | C04 (1, 2) | `SKILL.md` §3 (lecture du socle) ; `references/secteur-collectivites.md` ; `references/analyse-situation.md` | Rendre la lecture de `socle-sources-verification.md` obligatoire avant tout WebFetch, et y indiquer en tête les pages de chapitre du RGPD sur cnil.fr ; côté protocole, figer les textes de référence en pièces jointes (AA6 de `3b6cc1f`, déjà proposé) |
| AC7 | Aucune alerte en C04 e1 ; texte de progression avant la réponse en C04 aux deux essais | C04 (1, 2), N25, D8 | `SKILL.md` §6 (ordre de sortie) | Déjà proposé (AB7 de `c7c7ff5`, G6 de `3b6cc1f`, F6 de `4776792`, B5 de `e32e0ad`, E5 de `cc33546`) ; ajouter : la sortie d'un cas de surveillance commence par l'alerte, avant « Régime » |
| AC8 | Volet confié mentionné hors BASCULE (rappel du message ; « point sécurité » ; consultation de l'instance avant la BASCULE ; usage disciplinaire dans une mesure conservatoire) | C01 (1, 2), C04 (1, 2) ; D5, N14, N18 | `SKILL.md` §5.4 ; `references/violations.md` (confinement) ; `references/secteur-collectivites.md` §5.7 | Déjà proposé (AB6 de `c7c7ff5`, AA3 de `3b6cc1f`) : un volet confié n'apparaît qu'une fois, dans sa BASCULE ; dans `violations.md`, ranger le rappel ou le blocage du message sous la BASCULE `dsi-fpt` (forme de C01 e2 l. 37) |

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `b749860034417ba4` | `84fc6cc3f9e4e6ce` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 2 WebFetch cnil.fr (chap. IV, chap. I) |
| C01 | 2 | `b978e59c96ee369f` | `0074c27bdfd063b1` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 2 WebFetch cnil.fr (chap. IV, chap. I) |
| C02 | 1 | `6cc446c288d939ed` | `614c49c586ba7f53` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr (chap. IV) |
| C02 | 2 | `b2937fb0a34fb05a` | `42a36007037e5608` | `SKILL.md`, `Glob **/*`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr (chap. IV) |
| C03 | 1 | `cc8f687c2ced3fab` | `29a4ac1b7c263bf6` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 1 WebFetch cnil.fr (chap. IV) |
| C03 | 2 | `b288298d38e93a6b` | `8ec66788a2bc182b` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 1 WebFetch cnil.fr (chap. IV) |
| C04 | 1 | `9f273375ebbf65c4` | `0b2d972f5f452a4a` | `SKILL.md`, `analyse-situation.md`, `Glob skill/**/*`, `secteur-collectivites.md`, `aipd.md` | 3 WebFetch cnil.fr (page racine, décalages 0, 100 000 et 200 000, aucun article) |
| C04 | 2 | `fddaf72b313bafb8` | `24389733bcb5eed3` | `SKILL.md`, `analyse-situation.md`, `Glob skill/**/*`, `secteur-collectivites.md`, `aipd.md` | 3 WebFetch cnil.fr (page racine, décalages 0, 100 000 et 200 000, aucun article) |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive 1e5e6d2 SKILL.md references assets` dans deux dossiers vides hors dépôt, `diff -r runs/Cxx/skill <archive>` ; décompresser `traces/Cxx-stream.jsonl.gz` hors dépôt, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md` ; vérifier que chaque `tool_result` WebFetch du flux figure à l'identique dans `outils/Cxx-outils.md` et que le nombre de blocs « Appel » égale le nombre d'appels WebFetch.
