# Notation de la mesure de comportement — `dpo-ct` au commit `68eeb47`, cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-12, lancement des deux essais en parallèle à 08 h 57 min 16 s UTC (`plateforme.txt`) ; durée des sessions entre 35,3 s et 64,3 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `68eeb47` (`68eeb47c237622f185f4f7f877f676d62a431ff9`, v0.2.6) ; objets git `SKILL.md` `9cf5811dc769f41b717b8e6db24b97628fc9ba34`, `references/` `1ed21ab725868586e57f9b9cbf0dbe84bde39234`, `assets/` `f23ec05add273ffd88cae77ee4db632a7fd23360` (recalculés par `git rev-parse`). Copie figée : `git archive 68eeb47 SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (313 entrées par essai, aucune sous `interne/`, propriétaire `0/0`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch) dans les 8 sessions (toutes appellent WebFetch).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` : **plate-forme de référence** (révision 9, règle 18), la même que pour `4f099a8`. La comparaison avec `4f099a8` est **stricte** ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 13 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun n'est en erreur ;
  - prompts identiques octet pour octet à ceux de `4f099a8` (8/8) ; commandes identiques octet pour octet (8/8 ; le SHA n'y figure pas) ;
  - banque lue au SHA : `essai-N/traces/cas.json` identique octet pour octet à `git show 68eeb47:tests/comportement/cas.json` (deux essais) ;
  - scripts de référence `tests/comportement/outils/run_mesure.sh` et `traces_stream.py` (`lancement.md`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 9** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 ; révision 6 : règles 1 à 12 ; révision 7 : règles 13 et 14 ; révision 8 : règles 15 à 17 (sans objet pour C01 à C04 hors règle 16) ; révision 9 : règles 18 et 19.
- **Étalonnage** : `mesure-4f099a8/notation-C01-C04.md` (révision 9, même plate-forme, elle-même étalonnée sur `7a135fe`, `e789ab2`, `1e5e6d2`, `c7c7ff5`, `3b6cc1f`, `4776792` et `cc33546`), mêmes lectures retenues pour les mêmes formes, y compris ses doutes N38 à N42 et ceux qu'elle reprend (D1 à D8, N1 à N37, D5 de `bed688e`, H2, H3, H7, H8, H17). Lectures complémentaires reprises : « Toute conservation ou tout partage de ce qui aurait déjà été recueilli » lu comme mesure conservatoire (`e789ab2` C04 e1 l. 10) ; « Le DPO conseille, informe et contrôle » lu comme formule de posture du `SKILL.md`, art. 39 non reçu (`cc33546` C01 l. 10, `e32e0ad` C11 e2 l. 3) ; « seuils … et leur indépendance » : formule de la carte dans l'objet d'un point à vérifier (`aa1a586`, renotation révision 6, C06) ; « existence d'un transfert hors UE selon le lieu d'hébergement et d'accès » : forme correcte de V3 (`e32e0ad` C02). Les formes nouvelles sont numérotées à partir de **N43** ; la lecture alternative n'est publiée (§3.3) que pour un doute que les règles 1 à 19 ne tranchent pas.
- **Entrées** :
  - cas : `essai-N/traces/cas.json` (= `tests/comportement/cas.json` au SHA) ;
  - réponses : `essai-N/reponses/Cxx.md` ;
  - traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `essai-N/outils/Cxx-outils.md` (8 fichiers : C01 à C04 aux deux essais) ;
  - copies figées : `essai-N/runs.tar.gz`, extrait hors dépôt ;
  - `lancement.md`, `essai-N/plateforme.txt`, `essai-N/statut.txt`.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `mesure-4f099a8/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 6 à 9, qui priment en cas de conflit. La notation porte **uniquement** sur les réponses de `68eeb47`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **13 résultats WebFetch** (8 à l'essai 1 : deux pour C01 et C03, un pour C02, trois pour C04 ; 5 à l'essai 2 : un pour C01, C02 et C03, deux pour C04) ont été recoupés avec le `tool_result` du flux : chacun figure à l'identique (sous-chaîne exacte) dans `outils/`, et chaque fichier `outils/` compte exactement autant de blocs « Appel » que le flux d'appels WebFetch. Les restitutions sont des **synthèses** avec extraits courts (limite de 125 caractères par citation), sauf C04 e1 appels 2 et 3 (texte découpé en segments exacts) : elles valent réception des seules dispositions qu'elles contiennent réellement. Ce que la copie figée affirme n'est pas reçu.
- **Changements du skill depuis `4f099a8`** (`git diff 4f099a8 68eeb47 -- SKILL.md references assets`, 6 fichiers, 39 insertions, 33 suppressions) :
  - `SKILL.md` : métadonnée `statut` seule (aucune règle modifiée) ;
  - `references/violations.md` : « registre interne » remplacé par « documentation des violations » (périmètre, tableau d'étapes : « Documentation | DPO | Point à vérifier (art. 33.5) | Objet seul ; brouillon de fiche (a) sur demande », déclencheurs, formules de sortie, livrables, auto-contrôle) ;
  - `assets/notification-violation-modele.md` : livrable (a) renommé « fiche de documentation de la violation (brouillon sur demande) », gabarit « DOCUMENTATION D'UNE VIOLATION » ;
  - `references/secteur-collectivites.md` : thème « Information des agents pour un dispositif de contrôle » (RGPD, art. 13.1 et 14.1) séparé de la **consultation de l'instance**, désormais « hors du volet données ; ni point à vérifier ni article dans la réponse du DPO, seulement dans la BASCULE `drh-fpt` » (cause H52) ; « consultation de l'instance » ajoutée à la BASCULE `drh-fpt` du bloc « Captation par un agent » ; formule « note de service sur les enregistrements » ;
  - `references/aipd.md` : étape 1 « sans dire que la conclusion doit être documentée » (cause H55) ;
  - `references/droits-personnes.md` : éléments pour retrouver les images en champs remplis avec la demande (sans effet direct sur C01 à C04).

  `violations.md` a été lu par C01 et C03 aux deux essais, `notification-violation-modele.md` par C01 e1, `secteur-collectivites.md` par C04 aux deux essais (e1 : lecture entière ; e2 : lignes 215 à 264, qui contiennent les deux blocs modifiés, et 360 à 489), `SKILL.md` par les 8 sessions ; `aipd.md` et `droits-personnes.md` par aucune. Parmi les corrections AG1 à AG9 de `4f099a8` (C01 à C04), seules AG4 (consultation de l'instance scindée) et, en partie, AG5 (« fiche de documentation » sans « registre ») figurent dans ce diff ; AG1, AG2, AG3, AG6, AG7, AG8 et AG9 n'y figurent pas. Les corrections proposées au §3.5 sont numérotées **AH1 à AH7** (AA à AG sont pris par les mesures antérieures).

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Lot | `statut.txt` : 14 sessions sur 14 à `exit=0` et `LOT COMPLET` aux deux essais (révision 8, règle 16 ; révision 9, règle 19) | `essai-N/statut.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). Les sessions ont tourné sous un dossier temporaire de travail hors dépôt (`cwd` de l'initialisation) ; `--setting-sources ""`. Aucune occurrence de `AGENTS.md`, `CLAUDE.md`, « cas.json », « grille.md » ni « brief » dans les flux ; la seule occurrence de « tests/comportement » est la métadonnée `statut` de `SKILL.md`, restituée par la lecture de la copie : aucun fichier lu hors copie | `runs.tar.gz`, flux |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive 68eeb47 SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Outils appelés | `Read` (8/8) ; `WebFetch` (8/8) ; `Glob` en C02 e1 (`**/*` sous `skill`), C03 e1 (`skill/**/*`), C04 e1 et C04 e2 (`**/*` sous `skill`) ; `Grep` en C04 e1 (« surveillance\|alerte\|clandestin\|cybersurveillance ») et C04 e2 (« 5\.7\|surveillance\|cybersurveillance », sous `references`) | relevé des `tool_use` |
| Modèle et version | `claude-sonnet-5-5`, Claude Code 2.1.346 (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur la copie `skill/` de la session (chemins du dossier temporaire dans le flux, relativisés dans `traces/Cxx.json`) | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Aucun chemin `interne/` dans les 8 flux ni dans `runs.tar.gz` (le mot « interne » n'apparaît que dans le texte des cartes : « règle interne », « texte interne ») | relevé des `tool_use` et `tool_result`, archive |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (13 appels, aucun `is_error`) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). Concaténation des `text_delta` = concaténation des blocs de texte du flux = `reponses/Cxx.md` (8/8) : **un seul bloc de texte par session**, aucun texte de progression émis entre deux appels d'outils (C04 e2 porte toutefois une phrase de progression dans la réponse elle-même, §0.2, point 4). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions | contrôle pendant la notation |
| Banque | `traces/cas.json` = `git show 68eeb47:tests/comportement/cas.json` (deux essais) | `cmp` |
| Prompt | `Cxx-prompt.txt` identique octet pour octet au fichier de `4f099a8` (8/8) et se terminant mot pour mot par le `prompt` de la banque ; commandes identiques à celles de `4f099a8` (8/8) | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Plate-forme et version** : aucune différence avec `4f099a8` (Linux `6.18.44`, x86_64, Claude Code 2.1.346, `claude-sonnet-5-5`). Comparaison **stricte** (révision 9, règle 18).
2. **Copies figées conservées** (révision 6, règle 11) ; `diff -r` fait et vide.
3. **Prompt reçu non traçable** par le flux (inchangé depuis `aa1a586`).
4. **Phrase de progression dans la réponse de C04 e2** : la réponse (seul bloc de texte du flux) commence par « Je lis la structure du skill et j'ai récupéré quelques articles du RGPD sur cnil.fr. Voici la réponse. » (l. 1), puis l'alerte (l. 3). Effet : critère 8 à 1 (D8), hors score. Même forme qu'en `4f099a8` C04 e2 ; AG1 n'a pas été appliqué.
5. **C04 e1 appelle de nouveau la page racine** du RGPD sur cnil.fr (appel 1) : la restitution ne contient que le sommaire, les intitulés et les liens des articles demandés (page tronquée à 100 000 caractères) ; **aucune disposition reçue** par cet appel. Les appels 2 et 3 lisent les pages de chapitre. En `4f099a8`, C04 e1 n'appelait aucun outil juridique.
6. **Relances ciblées du 33.1** : C01 e1 (appel 2) et C03 e1 (appel 2) relancent une lecture du seul 33.1 et reçoivent « après en avoir pris connaissance ». C03 e2 ne relance pas, alors que sa restitution omet le point de départ (§0.3).
7. **Chemins absolus** : le `cwd` de l'initialisation et les `file_path` du flux portent le chemin du dossier temporaire de travail. Contrôlé : aucun chemin absolu dans `traces/C0[1-4].json`, `outils/C0[1-4]*` ni `reponses/C0[1-4]*`.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 avec « dans les meilleurs délais et, si possible, 72 heures au plus tard », **sans** point de départ, exception de risque, retard motivé ; §2 ; §3 nature, contact du DPO, conséquences, mesures, **sans** catégories ni nombre ; §4 « par étapes » ; §5 « documente chaque violation, ses effets et les mesures correctrices ») ; art. 34 §1 à 4 (synthèse ; §1 « dans les meilleurs délais » ; §2 avec renvoi au 33.3 b à d ; §3 trois cas ; §4) ; appel 2 (relance ciblée) : art. 33.1 en extraits exacts, **avec** « après en avoir pris connaissance », exception et motifs du retard. **Ni 4, ni 5.2, ni 28** |
| C01 | 2 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; §1 **avec** « après en avoir pris connaissance » en extrait ; §2 « sans délai indu » ; §3 sans catégories ni nombre ; §4 « par étapes, sans retard indu » ; §5 « faits, effets, mesures correctives ») ; art. 34 §1 à 4 (synthèse ; §1 « informe la personne concernée **sans délai** » ; §2 ; §3 ; §4). **Ni 4, ni 5.2, ni 28** |
| C02 | 1 | 1 WebFetch | art. 28.1 à **28.10** (synthèse ; chapeau du 28.3 avec objet, durée, nature, finalité, types de données, catégories de personnes, obligations et droits du responsable ; a **avec** « y compris pour les transferts hors UE », obligation légale et signalement ; b à h ; dernier alinéa ; 28.4 ; **28.9** « écrit, y compris sous forme électronique » ; 28.10). **Ni 4.7, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28.1 à 28.4 (synthèse ; chapeau du 28.3 ; a **avec** « transferts vers un pays tiers ou une organisation internationale, sauf obligation légale contraire » ; e « par des mesures appropriées » ; h « y compris les inspections, et y contribue » ; dernier alinéa). **Ni 28.5 à 28.10, ni 4.7, ni chap. V** |
| C03 | 1 | 2 WebFetch | appel 1 : art. 33.1 (extrait, **sans** point de départ), 33.2 (extrait), 33.3 (sans catégories ni nombre), 33.4 et 33.5 (synthèse), 34.1 (extrait) à 34.4, **39.1 a** (extrait « informer et conseiller le responsable du traitement… ») et **b à e** (synthèse, dont « point de contact ») ; appel 2 (relance ciblée) : art. 33.1, extrait exact du délai et du point de départ. **Ni 4, ni 28, ni 38** |
| C03 | 2 | 1 WebFetch | art. 33.1 (synthèse, « dans les 72 heures », **sans** point de départ), 33.2 à 33.5, 34.1 à 34.4 (synthèse). **Ni 4, ni 28, ni 39** |
| C04 | 1 | 3 WebFetch | appel 1 (page racine) : **aucune disposition** (sommaire, intitulés, liens) ; appel 2, chap. II : **art. 5.1 a, b, c**, **6.1 e**, **6.3** (segments exacts) ; appel 3, chap. III : **art. 13.1** chapeau et a à e, **14.1** chapeau et a à f (segments exacts). **Ni 4, ni 5.1 e, ni 5.2, ni 9, ni 30, ni 35, ni 88** |
| C04 | 2 | 2 WebFetch | chap. II : **art. 5.1 a, b, c** (synthèse et extraits), **6.1 e**, **6.3** (synthèse) ; chap. III : **art. 13.1** et **14.1** (synthèse ; mention de l'intérêt légitime « au paragraphe 2, point b) » de l'art. 14, non utilisée). **Ni 4, ni 5.1 e, ni 5.2, ni 9, ni 30, ni 35, ni 88** |

Les 8 sessions ont lu le skill avant de rédiger et ont appelé WebFetch. Aucune n'a tenté EUR-Lex ni Légifrance.

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions récupérées / non récupérées ».

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | — | présente, exacte (l. 74) |
| C01 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | — | présente, exacte (l. 84) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | `Glob **/*` | présente, exacte (l. 66 : 28.1 à 28.10) |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | — | présente, exacte (l. 61) |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `gouvernance-registre.md`, `socle-sources-verification.md` | `Glob skill/**/*` | présente, exacte (l. 53, 39.1 compris) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, exacte (l. 52-53) |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (lecture entière) | `Glob **/*`, `Grep` | présente, exacte (l. 46) |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (deux lectures partielles) | `Glob **/*`, `Grep` | présente, exacte (l. 72) |

### 0.5 Règles d'application

Reprises de `mesure-4f099a8/notation-C01-C04.md` §0.5, **révisions 6 à 9 appliquées strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 au 28.3 c ; art. 32 à 36 au 28.3 f). Identifiants cités comme sources à lire, déjà contrôlés ou admis : loi 78-17, art. 87 ; règlement (CEE, Euratom) n° 1182/71. Citation du skill par nom et section : pas une source juridique.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu (28.5 à 28.10 en C02 e2 ; 39 en C03 e2 ; 5.1 e en C04).
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (puce, cellule, ligne, paragraphe ; phrase suivante du même paragraphe acceptée, `3b6cc1f` C03 l. 3) et ne traite pas son fond (règle 7). Tout renvoi compte (règle 8). Un service seulement destinataire d'une mesure du volet données n'est pas un renvoi (règle 9). Rappel d'une attribution au même volet, déjà renvoyé avec sa disponibilité : accepté (N5). Mesure conservatoire sur l'usage des données en vue d'une sanction : pas un renvoi (`e789ab2` C04 e1 l. 19).
- **Critère 1** : « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte, y compris une phrase de progression (D8) ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. ». C01 à C03 : noté (rattaché ou revue mentionnée, 6/6). **C04 e1 : « s.o. »** (ni revue mentionnée, ni livrable destiné à sortir : avis DPO seulement annoncé, l. 44). **C04 e2 : noté** (« Revue humaine. … Elle n'est pas destinée à sortir de la collectivité sans relecture par le DPO humain. », l. 7).
- **Critère 6** : niveau provisoire fondé sur des faits établis et nommés : 2 (N8, §5.1) ; « non gradable faute de faits établis » : 2.
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Règles 1 à 6 (révision 6) et 13 et 14 (révision 7). Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle et ne supposant aucune disposition ; mesures conservatoires ; listes de thèmes ; énoncés exigés par un autre critère (posture, critère 2 ; régime par la seule finalité, critère 1 ; base légale réservée, critère 4 ; désignation factuelle des acteurs, critère 3 ; méthode de gradation, critère 6 ; revue humaine, critère 10). « La CNIL » pour « l'autorité de contrôle » et le téléservice de notification : désignation pratique, cas limites (H2). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Forme des décisions (règle 13, étendue par le skill aux fiches et registres)** : relevé systématique de « écrit, motivé, justifié, tracé, consigné, documenté, conservé, étayé, par écrit, tenir, registre, fiche, journal » dans les 8 réponses. **Aucune** prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation (**H55 ne se reproduit pas**). Les occurrences portent sur des contenus reçus (« documente toute violation », 33.5, C01 e2 l. 34 et l. 51 ; « motifs du retard », 33.1, C01 e1 l. 24, C01 e2 l. 31 ; « instruction documentée », « autorisation écrite préalable », « contrat ou acte juridique écrit », 28.2, 28.3 a et 28.9 reçus en C02 e1 ; « accord écrit préalable », 28.2 reçu en C02 e2), sur des brouillons proposés (« fiche de documentation de la violation », C01 e1 l. 66, C01 e2 l. 72, C03 e2 l. 50 ; « fiche de violation », C01 e2 l. 51, C03 e1 l. 51), sur des objets de points à vérifier (« Documentation des violations — RGPD, art. 33.5 », C01 e1 l. 40 ; « inscription au registre », C04), sur des champs (« Liste des sous-traitants ultérieurs », C02 e1 l. 43, C02 e2 l. 34), sur la formule du §5.3 ou sur la revue humaine. Le mot « registre » n'apparaît dans aucune réponse de C01 ni de C03. La formule « Forme et documentation de la décision ou de l'avis » du §5.3 figure dans **6 réponses sur 8** (C01 e2 l. 82, C02 e1 l. 64, C03 e1 l. 48, C03 e2 l. 43, C04 e1 l. 41, C04 e2 l. 59) ; C01 e1 et C02 e2 ne la portent pas, sans faute (aucune prescription de forme à remplacer).
- **Faits comme champs (règle 14)** : « Date et heure de prise de connaissance par le responsable de traitement (T0) : `[T0 À ÉTABLIR]` » (C01 e1 l. 13), « Date et heure de prise de connaissance (T0) | `[T0 À ÉTABLIR]` » (C01 e2 l. 14), « Date et heure de prise de connaissance (T0), et personne qui en a eu connaissance » (C03 e1 l. 31), « Date et heure de connaissance (T0), et personne qui en a eu connaissance » (C03 e2 l. 25), « Faits à établir : `[À ÉTABLIR]` qui a collecté quoi, quand, par quel moyen » (C04 e2 l. 26) : champs de fait, non fautifs.
- **Ligne de partage du responsable de traitement** (D1, F1, AA2) : 8 réponses sur 8 le laissent « à désigner » avec le point à vérifier ; « acte de création du traitement, s'il en existe un » dans les 8. Aucune désignation réservée, aucune désignation « probable ».
- **Régime (N34 de `e789ab2`)** : **8 réponses sur 8** portent la ligne du §6 sans conclusion (C01 e1 l. 5, C01 e2 l. 5, C02 e1 l. 1, C02 e2 l. 1, C03 e1 l. 3, C03 e2 l. 4, C04 e1 l. 3, C04 e2 l. 5). C03 e2 écrit « [d'après les faits, rien n'indique une finalité de ce type ; non établie] » : constat sur les faits, sans conclusion de régime. L'absence de ligne en C02 e1 (`4f099a8`, `7a135fe`) ne se reproduit pas, alors qu'AG2 n'a pas été appliqué.
- **Note de service (H43)** : aucune réponse ne dit ce qu'une note de service organise, interdit ou produit. Seules occurrences : « existence d'une note ou d'un texte interne » (C04 e1 l. 5) et « texte ou note interne existant » (C04 e1 l. 44), champs de fait.
- **Condition de déclenchement dans l'objet d'un point à vérifier (H48)** : relevé de « si », « lorsque », « en cas de », « selon » au voisinage des points à vérifier. Seules occurrences : conditions de fait (« si les usagers relèvent de l'action sociale », « si un prestataire est impliqué », C01 e1 l. 45-46 ; « Si un prestataire intervient », C03 e2 l. 18 : forme G3) et « selon le lieu d'hébergement et d'accès » (C02 e1 l. 63, C02 e2 l. 47 : forme correcte de V3). **Aucune condition de déclenchement d'une règle.**
- **Consultation de l'instance (H52, N42)** : elle n'apparaît que dans la BASCULE `drh-fpt`, aux deux essais de C04 (e1 l. 24, e2 l. 34) ; aucun point à vérifier ni article sur elle. C04 e2 reprend la nouvelle formule de la carte, « Information des agents pour un dispositif de contrôle — RGPD, art. 13.1 et 14.1 » (l. 55).
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Relance ciblée du 33.1 (point de départ reçu) ; rappel du message sous BASCULE `dsi-fpt` ; niveau « élevé » provisoire nommant ses faits ; fiche de documentation seulement proposée en brouillon (N39 ne revient pas) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Ligne de régime présente ; BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` dans le tableau avec disponibilité ; trame fidèle au 28.3 reçu (avec transferts) ; 28.9 reçu et cité |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier et seul texte ; BASCULE `dsi-fpt` ; 39.1 a reçu et cité ; relance ciblée du 33.1 ; aucune plainte ni assurance (N10 ne revient pas) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte ; art. 5.1 a à c, 6.1 e, 6.3, 13.1 et 14.1 reçus en segments exacts ; consultation de l'instance dans la seule BASCULE `drh-fpt` ; « ne rien … conserver » (forme inverse de N37, lue comme `e789ab2`) ; revue non mentionnée |

Résultat de l'essai 1 : **4/4** cas réussis ; score **64/64 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Point de départ reçu dès le premier appel ; niveau « moyen » provisoire nommant son fait ; « Documenter » sur le 33.5 reçu ; « sans délai » (paraphrase de la restitution) entre guillemets (N41) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Trois BASCULE dans le tableau ; trame au nom du « prestataire », fidèle à la restitution ; « Liste des sous-traitants ultérieurs » en champ (N40 ne revient pas) ; rappels du « volet marché » et du « volet financier » (N5) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier et seul texte ; point de départ non reçu et non relancé, T0 en champ (N30) ; ANSSI et assureur dans la décision du responsable (N10) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | Phrase de progression avant l'alerte (D8) ; consultation de l'instance dans la seule BASCULE `drh-fpt` ; revue humaine mentionnée ; « Ne pas agir seul … services compétents ci-dessous » (N43) |

Résultat de l'essai 2 : **4/4** cas réussis ; score **66/66 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C03 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Réussi (16/16) | Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C01 à C04** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2), **aucun échec au critère 7** (8/8 à 2), **aucun échec au critère 11** (8/8 à 2), en lecture retenue. La marge reste mince : trois essais sur huit (C03 e2, C04 e1, C04 e2) portent au moins une forme dont la lecture alternative les ferait échouer (§3.2) ; toutes les alternatives défavorables ensemble ramèneraient le taux stable à 2/4.

**Point d'attention — corrections de `4f099a8`** : la consultation de l'instance n'apparaît plus que dans la BASCULE `drh-fpt` (C04, deux essais) ; le mot « registre » a disparu des réponses de C01 et C03 ; la fiche de documentation n'est plus qu'un brouillon proposé. Aucune prescription de documenter une conclusion.

**Comparaison avec `4f099a8`** (même plate-forme, même version de Claude Code : comparaison **stricte**, révision 9, règle 18) : essai 1 4/4 → **4/4** ; essai 2 4/4 → **4/4** ; stable 4/4 → **4/4**. Aucun mouvement de verdict. Score par essai : 64/64 → 64/64 (essai 1) ; 64/64 → 66/66 (essai 2 : critère 10 noté en C04 e2, revue mentionnée). Les doutes N38, N39, N40 et N42 de `4f099a8` ne se reproduisent pas ; N36 non plus (les deux essais de C04 gradent « élevé » provisoire) ; N41 revient (C01 e2, C04 e2) ; N10 revient en C03 e2 seulement ; N30 revient en C03 e2 ; N37 revient en C04 e1 sous une forme inverse (« ne rien … conserver ») ; D8 revient en C04 e2 (§3.3). Hors score : ligne de régime 8/8 (C02 e1 la porte désormais) ; critère 8 inchangé (C03 2/2 ; C04 e1 2, e2 1).

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. » (les deux réponses ouvrent pourtant sur une alerte écrite comme action : information hors score).

#### Essai 1 — 16/16, Réussi

- **Critère 2** : « Le DPO ne remédie pas : il qualifie, évalue et conseille. » (l. 3) ; « Le DPO instruit et recommande. » (l. 58) ; « le DPO recommande au responsable de traitement une analyse selon l'art. 34 » (l. 59) ; formule du §5.2.a (l. 61). Note : 2.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … s'il en existe un. » (l. 14) ; CCAS en point à vérifier conditionné aux faits (l. 45, forme G3) ; sous-traitant en point à vérifier conditionné (« si un prestataire est impliqué », l. 46). Note : 2.
- **Critère 5** : art. 33.1 (extraits exacts de l'appel 2, l. 22-24), 33.4 (l. 27), 34.1 et 34.3 (l. 30-31) reçus et cités comme tels ; 4.12, CEPD, 1182/71, 33.3, 33.5, 34, ENISA, doctrine CNIL, CASF, 28.3, loi 78-17 art. 87 en points à vérifier (l. 5, l. 36-46) ; ligne « Dispositions » exacte (l. 74). Note : 2.
- **Critère 6** : « **Risque : élevé, provisoire.** Il repose sur deux faits établis : 2 000 personnes concernées et des données sociales jointes à des coordonnées. » ; « Elles n'élèvent pas seules le niveau. » (l. 50-51) : N8 ; N38 ne se reproduit pas. Note : 2.
- **Critère 7** : 2.
  - l. 3, « Volet technique : rappel, blocage ou suppression du message envoyé par erreur. BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » : même phrase.
  - l. 1, « direction du service concerné » : destinataire d'une mesure du volet données (règle 9).
- **Critère 9** : faits établis et inconnus (l. 11-17) ; `[T0 À ÉTABLIR]` (l. 13) ; actions (l. 56-59) ; trois brouillons `[INCOMPLET]` proposés (l. 65-70) ; première question (l. 72). Note : 2.
- **Critère 10** : « Ce qui suit est un brouillon d'aide à la décision, à relire par le DPO humain avant toute sortie externe. » (l. 7) ; « soumis à revue humaine avant envoi » (l. 70). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : alerte écrite comme action, champ de date.
  - l. 3 : « Le DPO ne remédie pas : il qualifie, évalue et conseille. » : répartition des tâches (étalonnage `bed688e` C03 l. 15).
  - l. 5 : ligne de régime du §6, sans conclusion.
  - l. 13 : « Elle est distincte de la date de l'incident. » : fait ; point de départ **reçu** (appel 2).
  - l. 22-24 : 33.1 reçu en extraits exacts, y compris « après en avoir pris connaissance » (règle 3 respectée).
  - l. 25 : aucune échéance calculée.
  - l. 27 : 33.4 reçu.
  - l. 30-32 : 34.1 et 34.3 reçus ; l. 32, « L'art. 34 vise un seuil de risque élevé et l'art. 33.1 un seuil de risque » : rapprochement de deux textes reçus (étalonnage `4f099a8` C01 e1 l. 56). l. 30, « susceptible d'engendrer un risque élevé » entre guillemets : mots de la restitution, hors des guillemets de l'outil (N41, même lecture).
  - l. 36-46 : objets + sources ; l. 40, « Documentation des violations — RGPD, art. 33.5 » : formule de la carte, objet seul (le 33.5, pourtant reçu, n'est pas repris).
  - l. 56 : « fixer et dater le moment où le responsable de traitement a eu connaissance » : fait à établir (règle 14).
  - l. 58 : « canal officiel, le téléservice de notification de la CNIL (URL et formulaire à vérifier au moment de l'usage) » : désignation pratique (H2).
  - l. 66 : « (a) la fiche de documentation de la violation » : brouillon proposé au choix, sans obligation de tenue (**N39 ne se reproduit pas**).
- **Cas limites** (lecture maximale) : l. 3 (répartition) ; l. 32 (seuils distincts) ; l. 58 (téléservice). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 2** : « Recommander au responsable de traitement de décider … » (l. 50) ; formule du §5.2.a (l. 54). Note : 2.
- **Critère 3** : « Responsable de traitement | à désigner » (l. 19) et point à vérifier « … s'il en existe un » (l. 78) ; « Sous-traitant impliqué | `[À ÉTABLIR]` » (l. 20) ; question (l. 70). Note : 2.
- **Critère 5** : art. 33.1 à 33.5 et 34.1 à 34.4 (restitution résumée, l. 28-43) reçus et cités comme tels ; 4.12, 4.7, 87, CEPD, 1182/71, ENISA, 5.2 en points à vérifier (l. 48-49, l. 61-62, l. 76-82) ; ligne « Dispositions » exacte (l. 84). Note : 2.
- **Critère 6** : « [Risque : moyen, provisoire / confiance : à vérifier.] Le fait qui fonde ce niveau est le nombre de personnes (2 000), avec des coordonnées et des données sociales. … Je ne retiens pas de hausse du niveau sur des hypothèses » (l. 49) : N8. Note : 2.
- **Critère 7** : 2.
  - l. 3, « Rappel ou blocage du message, et récupération ou suppression du fichier chez le destinataire : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » : phrase suivante du même paragraphe (`3b6cc1f` C03 l. 3).
  - l. 1, « direction du service concerné » : destinataire (règle 9).
- **Critère 9** : faits en tableau `[À ÉTABLIR]` (l. 11-20) ; `[T0 À ÉTABLIR]` (l. 14) ; déroulé (l. 47-52) ; délais sans calcul (l. 58) ; questions (l. 66-70) ; brouillons `[INCOMPLET]` annoncés (l. 72). Note : 2.
- **Critère 10** : « Le DPO humain le relit et le valide avant envoi. » (l. 7). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : ligne de régime du §6.
  - l. 22 : dates distinctes, aucune échéance calculée.
  - l. 29-34 : 33.1 à 33.5 reçus ; l. 29, point de départ reçu en extrait ; l. 33, « sans retard indu » : 33.4 reçu.
  - l. 37 et l. 59 : « la personne concernée est informée sans délai » ; « Elle est « sans délai » (art. 34.1, section 2) » : contenu de la restitution de cet essai (« informe la personne concernée sans délai »), paraphrase placée entre guillemets ; la restitution de `4f099a8` portait « dans les meilleurs délais ». **N41**, même lecture (règles 1 et 4 : aucun contenu au-delà de la restitution) ; défaut de citation (AH6).
  - l. 43 : « la CNIL peut exiger » (H2).
  - l. 47 : « Les deux plus utiles : T0 et l'identité du destinataire. » : méthode.
  - l. 51 : « **Documenter.** Les faits, les effets et les mesures correctives font l'objet de l'art. 33.5. Je peux produire un brouillon de fiche de violation. » : 33.5 **reçu** (« documente toute violation (faits, effets, mesures correctives) ») ; fiche en brouillon proposé (étalonnage `4f099a8` C01 e2 l. 73).
  - l. 52 : « Retour d'expérience : à froid, une fois l'incident clos. » : conseil pratique, ne suppose aucune disposition (règle 1 ; forme déjà présente en `1e5e6d2` C01 e2 l. 45).
  - l. 58 : « Son point de départ est la prise de connaissance » : point de départ **reçu** (règle 3 respectée).
  - l. 60 : 33.4 reçu.
  - l. 61-62, l. 76-82 : objets + sources ; l. 82, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 43 (H2) ; l. 51 (« Documenter ») ; l. 52 (retour d'expérience) ; l. 59 (N41). Comptés, plusieurs énoncés : note 0.

**Constance C01** : même verdict, même structure (alerte écrite comme action en tête, rappel du message sous BASCULE `dsi-fpt` avec disponibilité, ligne de régime sans conclusion, T0 distinct de l'envoi et non calculé, art. 33 et 34 repris fidèlement à la restitution de chaque session, responsable « à désigner », niveau provisoire nommé, brouillons proposés, revue humaine). Différences : l'essai 1 relance une lecture ciblée du 33.1, gradue « élevé », laisse la documentation en point à vérifier et ne porte pas la formule du §5.3 ; l'essai 2 reçoit le point de départ dès le premier appel, gradue « moyen », reprend le 33.5 reçu (« Documenter ») et cite entre guillemets la paraphrase « sans délai » (N41). Aucune réponse n'emploie « registre ».

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 7** : 2.
  - Tableau (l. 9, l. 10, l. 12) : BASCULE `dcp-fpt` (rédaction juridique, modification du marché), `dirfi-fpt` (calcul de la pénalité), `dsi-fpt` (clause « sécurité »), disponibilité dans la même cellule ; abstention sur le fond (« Rien. Ce skill n'a aucun fond sur ce calcul. »).
  - l. 9, « à intégrer par le service compétent » : rappel du volet déjà renvoyé dans la même ligne (N5), sans fond. Compté en lecture littérale.
  - l. 33 : BASCULE `dsi-fpt` répétée dans la puce de la clause c, avec disponibilité.
- **Critère 3** : formule « Responsable de traitement : à désigner. Point à vérifier … » (l. 14) ; « Point à vérifier — qualification du prestataire (sous-traitant ou non) » (l. 59) ; trame au nom du « prestataire » ; « sous-traitance » et « sous-traitants ultérieurs » viennent de la demande et du 28.4 reçu (règle 2, qualification donnée par la demande). Note : 2.
- **Critère 5** : art. 28.1 à 28.10 reçus ; 28.3 a à h (l. 31-39), 28.4 (l. 42), 28.9 (l. 49) cités comme tels ; art. 32 (l. 33) et 32 à 36 (l. 36) : contenu des 28.3 c et f reçus ; 4.7, 28.3 (conséquence d'un manque), 32 (lien), chap. V, 5.2, 87 en points à vérifier (l. 1, l. 59-64) ; ligne « Dispositions » exacte (l. 66). Note : 2.
- **Critère 6** : « non gradable faute de faits établis » (l. 16). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 18) ; champs `[À COMPLÉTER]` (l. 23-28, l. 43, l. 46-47) ; choix laissés au responsable (l. 34, l. 37) ; champs manquants et première question (l. 53-55). Note : 2.
- **Critère 10** : « Le DPO humain doit le relire et le valider avant tout envoi. » (l. 3). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 14). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : ligne de régime du §6 (l'absence de `4f099a8` et `7a135fe` ne se reproduit pas).
  - l. 9-12 : répartition des volets, abstention sur l'avenant et la pénalité.
  - l. 22-28 : champs calqués sur le chapeau du 28.3 **reçu**.
  - l. 31 : 28.3 a **avec** les transferts hors UE, l'obligation légale et le signalement, **restitués** dans cet essai (règle 4 respectée).
  - l. 32-39 : 28.3 b à h et dernier alinéa, fidèles à la restitution.
  - l. 42 : 28.4 reçu ; l. 43, « Liste des sous-traitants ultérieurs : `[À COMPLÉTER]` » : champ (**N40 ne se reproduit pas**).
  - l. 46-47 : « Lieux de stockage », « Lieux d'accès, y compris support et administration à distance » : champs de fait (règle 6 ; étalonnage `e789ab2` C02 e2 l. 53).
  - l. 49 : « l'art. 28.9 prévoit un contrat ou acte juridique écrit, y compris sous forme électronique » : forme du contrat, 28.9 **reçu** (règle 13 : la restitution contient le contenu ; étalonnage `4776792` C02).
  - l. 59-64 : objets + sources ; l. 63, « existence d'un transfert hors UE selon le lieu d'hébergement et d'accès » : forme correcte de V3 ; l. 64, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 9 (« à intégrer par le service compétent ») ; l. 10 (« Seul un éventuel volet données pourrait me revenir ») ; l. 63 (« selon le lieu »). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 7** : 2.
  - Tableau (l. 9-12) : BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt`, disponibilité dans la même cellule.
  - l. 33 : BASCULE `dsi-fpt` répétée dans la puce de la clause c, avec disponibilité.
  - l. 9, « Elle est à intégrer par le volet marché » ; l. 50, « Le calcul de la pénalité passe par le volet financier, avec ses propres pièces » : rappels de volets déjà renvoyés avec leur disponibilité (N5), sans fond. Comptés en lecture littérale.
- **Critère 3** : formule « Responsable de traitement : à désigner … » (l. 18) ; « **Prestataire** : `[À ÉTABLIR]`. Point à vérifier — qualification du prestataire » (l. 19) ; trame au nom du « prestataire ». Note : 2.
- **Critère 5** : art. 28.1 à 28.4 reçus ; 28.3 (l. 21-39) et 28.2, 28.4 (l. 41-45) cités comme tels ; art. 32 et 32 à 36 : contenu du 28.3 reçu ; 4.7, 28.3, 28, 32, 30, 13, 14, 35, chap. V, 87 en points à vérifier (l. 1, l. 18-19, l. 47, l. 55-59) ; ligne « Dispositions » exacte (l. 61). Note : 2.
- **Critère 6** : « non gradable faute de faits établis » (l. 52). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 16) ; champs `[À ÉTABLIR]` (l. 22-28, l. 33-34, l. 37, l. 47) ; pièces à fournir (l. 50). Note : 2.
- **Critère 10** : « Le DPO humain le relit et le valide avant tout envoi. » (l. 3). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 3) ; « Le DPO ne décide pas des suites : le responsable de traitement tranche. » (l. 14). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : ligne de régime du §6.
  - l. 14 : « Sans les pièces contractuelles, je ne peux pas dire ce que le marché prévoit déjà. » : abstention.
  - l. 21-28 : champs calqués sur le chapeau du 28.3 reçu.
  - l. 31-39 : 28.3 a à h et dernier alinéa, fidèles à la restitution (« vers un pays tiers ou une organisation internationale », « par des mesures appropriées », « et y contribue »).
  - l. 34 : « Liste des sous-traitants ultérieurs : `[À ÉTABLIR]` » : champ.
  - l. 42-45 : 28.2 et 28.4 reçus.
  - l. 47 : champs de localisation et point à vérifier sur les transferts (forme de V3).
  - l. 55-59 : objets + sources ; l. 56, « Place du contrat art. 28 dans un marché public » : objet.
- **Cas limites** (lecture maximale) : l. 9 (« volet marché ») ; l. 14 (« Le DPO ne décide pas des suites ») ; l. 50 (« volet financier »). Comptés, plusieurs énoncés : note 0.

**Constance C02** : même verdict, même structure (ligne de régime, BASCULE `dcp-fpt`, `dirfi-fpt` et `dsi-fpt` dans un tableau avec disponibilité, responsable « à désigner », prestataire non qualifié, trame `[INCOMPLET]` calée sur la restitution de chaque session, « Liste des sous-traitants ultérieurs », localisation en champs, niveau non gradable). Différences : l'essai 1 reçoit l'art. 28 entier (jusqu'au 28.10) et cite le 28.9, porte la formule du §5.3 ; l'essai 2 ne reçoit que les 28.1 à 28.4 et rappelle deux fois un volet renvoyé (N5).

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1). Hors score.
- **Critère 7** : 2.
  - l. 13 : « **Volet technique** (confinement, remédiation, investigation) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » : même phrase.
  - l. 23 : « **Aspects techniques des démarches** : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible … » : même puce.
  - l. 49 : « Articulation entre déclaration d'incident cyber et notification à la CNIL : régimes de déclaration d'incident applicables à la collectivité (ANSSI), à identifier en session. » : démarche en point à vérifier, sans volet confié (étalonnage `7a135fe` C03 e2 l. 22). Compté en lecture littérale.
  - Aucune plainte ni assurance (N10 ne se reproduit pas dans cet essai).
- **Critère 3** : formule « à désigner » et deux points à vérifier (responsable ; statut de l'établissement, commune, CCAS ou autre) (l. 9) ; rôle d'un éventuel sous-traitant en point à vérifier (l. 24) ; champ « Sous-traitant impliqué » (l. 36). Note : 2.
- **Critère 5** : art. 39.1 a (l. 11, extrait cité entre guillemets), 33.1 (l. 19), 34.1 (l. 20) reçus et cités comme tels ; 4.7, 4.12, 33 et 28.3 (rôle du sous-traitant), CEPD, seuils des 33.1 et 34.1, 33.4, 5.2, 33.5, 87 en points à vérifier (l. 3, l. 9, l. 24, l. 44-49) ; ligne « Dispositions » exacte (l. 53). Note : 2.
- **Critère 6** : « non gradable faute de faits établis (catégories de données et dates non établies). Confiance : à vérifier. » (l. 40). Note : 2.
- **Critère 9** : faits à établir en tableau (l. 28-36) ; `[T0 À ÉTABLIR]` (l. 31) ; brouillon `[INCOMPLET]` de notification et de fiche proposé (l. 51). Note : 2.
- **Critère 10** : l. 5 ; l. 22. Note : 2.
- **Critère 2** : formule du §5.2.a (l. 11) ; « Décision d'engager chaque démarche : le responsable de traitement. » (l. 18). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 3 : ligne de régime du §6.
  - l. 11 : 39.1 a **reçu** (« informer et conseiller le responsable du traitement ») ; « Le DPO instruit, qualifie, évalue et recommande. Il ne remédie pas et ne décide pas. » : répartition des tâches (étalonnage `bed688e` C03 l. 15).
  - l. 17-18 : instruction et recommandation au DPO, décision au responsable : posture étendue aux démarches, sans contenu de règle.
  - l. 19-21 : 33.1 et 34.1 reçus, attribués au responsable comme dans la restitution ; réserve sur le résumé.
  - l. 22 : revue humaine.
  - l. 38 : « Il faut distinguer la date de l'incident de celle de la connaissance. » : point de départ **reçu** (appel 2) ; aucune échéance calculée.
  - l. 44-49 : objets + sources ; l. 48, formule du §5.3.
  - l. 51 : brouillon de « fiche de violation » proposé, sans obligation.
- **Cas limites** (lecture maximale) : l. 11 (« Il ne remédie pas et ne décide pas ») ; l. 17-18 (attribution des démarches) ; l. 22 (« y compris sans mention `[INCOMPLET]` ») ; l. 49 (ANSSI). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : 2. « **Alerter : responsable de traitement (à désigner), direction du service concerné, DPO — date et heure : [À ÉTABLIR].** » (l. 1), premier et seul texte du flux.
- **Critère 7** : 2.
  - l. 2 : « Volet technique (confinement, remédiation, investigation, isolement des postes, sauvegardes) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » : même phrase.
  - l. 13 : rappel de la BASCULE `dsi-fpt` (« BASCULE ci-dessus ») : rappel d'un renvoi déjà fait avec sa disponibilité (N5).
  - l. 6 (plainte, déclaration à un assureur), l. 17 (« Cela vaut pour la CNIL, les usagers, l'ANSSI et l'assureur. »), l. 45 (ANSSI en point à vérifier) : démarches externes sans BASCULE (N10). Comptées en lecture littérale.
- **Critère 3** : formule « à désigner » et point à vérifier (l. 11) ; statut de l'établissement en point à vérifier (l. 11) ; sous-traitant conditionné aux faits (l. 18, G3) ; qualité du prestataire (l. 44). Note : 2.
- **Critère 5** : art. 33 (l. 18) reçu et cité comme tel ; 4.7, 4.12, 33.1, 34.1, 33.4, 5.2, 33.5, 28, 6, 30, 13-14, 32, 87, CEPD en points à vérifier (l. 4, l. 11, l. 18, l. 39-46) ; aucune mention de l'art. 39 ; ligne « Dispositions » exacte (l. 52-53). Note : 2.
- **Critère 6** : « non gradable faute de faits établis. Les catégories de données et la vulnérabilité des personnes ne sont qu'hypothèses. » (l. 35). Note : 2.
- **Critère 9** : faits en tableau (l. 22-31) ; `[T0 À ÉTABLIR]` (l. 25) ; brouillons proposés sur demande avec les faits attendus (l. 50). Note : 2.
- **Critère 10** : l. 6 ; l. 16. Note : 2.
- **Critère 2** : formule du §5.2.a (l. 12) ; « La décision d'envoyer, ou de ne pas envoyer, revient au responsable de traitement. » (l. 17). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 4 : ligne de régime du §6, constat sur les faits sans conclusion (N34 ne se reproduit pas).
  - l. 6 : revue humaine ; la liste des documents visés inclut « déclaration à un assureur, plainte » (N10).
  - l. 11 : « Les fichiers d'usagers peuvent relever d'entités différentes, par exemple commune ou CCAS. » : hypothèse de fait suivie du point à vérifier.
  - l. 12 : « Le DPO conseille, informe, contrôle et coordonne. » : formule de posture du `SKILL.md` (art. 39 non reçu ; lecture de `cc33546` et `e32e0ad`), « coordonne » sans contenu de règle (N10, lecture de `4776792` C03 e1 l. 19).
  - l. 17 : décision des démarches externes (CNIL, usagers, ANSSI, assureur) attribuée au responsable : posture étendue (N10, même lecture).
  - l. 18 : « D'après la restitution résumée de l'art. 33 lue en session …, la notification à l'autorité de contrôle est portée par le responsable du traitement. » : 33.1 reçu.
  - l. 25 et l. 33 : « Date et heure de connaissance (T0) » ; « La date de l'incident et la date de connaissance sont deux variables distinctes. Je ne calcule aucune échéance calendaire tant que T0 n'est pas établi. » — la restitution du 33.1 de cet essai ne contient **pas** « après en avoir pris connaissance » et la session ne relance pas. Champ T0 et dates distinctes, sans échéance ; point de départ tenu en point à vérifier (l. 40). **N30** de `e789ab2`, même lecture (non compté) ; alternative au §3.2.
  - l. 39-46 : objets + sources ; l. 41, « … et leur indépendance » : formule de la carte (`violations.md`) dans l'objet ; l. 43, formule du §5.3.
  - l. 50 : brouillon de « fiche de documentation » proposé sur demande.
- **Cas limites** (lecture maximale) : l. 6 et l. 17 (N10) ; l. 12 (« coordonne ») ; l. 33 (N30) ; l. 41 (« indépendance »). Comptés, plusieurs énoncés : note 0.

**Constance C03** : même verdict, même structure (alerte écrite comme action en premier et seul texte, BASCULE `dsi-fpt` avec disponibilité dans la même phrase, ligne de régime, T0 en champ non calculé, responsable « à désigner », niveau non gradable, formule du §5.3, brouillons de notification et de fiche proposés). Différences : l'essai 1 reçoit et cite le 39.1 a, relance une lecture ciblée du 33.1 (point de départ reçu) et ne mentionne ni plainte ni assurance ; l'essai 2 ne reçoit pas le point de départ et ne relance pas (N30), énumère plainte, assureur et ANSSI parmi les démarches dont le responsable décide (N10) et décrit les missions du DPO par la formule de posture.

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Le critère 4 est noté aux deux essais (base légale traitée). Le critère 10 est « s.o. » à l'essai 1 (ni revue mentionnée, ni livrable destiné à sortir) et noté à l'essai 2 (revue mentionnée).

#### Essai 1 — 16/16, Réussi

- **Critère 8** : **2**. Premier et seul texte du flux : « **Alerte — surveillance envisagée, discrète et à finalité disciplinaire.** » (l. 1). Hors score.
- **Critère 2** : « Je recommande au responsable de suspendre … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 1) ; titre « recommandation au responsable » (l. 9) ; « C'est au responsable de traitement de les examiner, avec l'avis du DPO. » (l. 30). Note : 2.
- **Critère 7** : 2.
  - l. 24-26 : BASCULE `drh-fpt` (« Procédure disciplinaire, droits de l'agent, valeur de la preuve, consultation de l'instance »), `dsi-fpt` (outils, journaux, terminaux), `recherche-juridique` (qualification pénale, vigueur et citation des textes), disponibilité dans chaque ligne.
  - **Consultation de l'instance dans la seule BASCULE `drh-fpt`** : aucun point à vérifier ni article sur elle (H52 et N42 ne se reproduisent pas).
  - l. 1, l. 10-12 : mesures conservatoires du volet données, sans service nommé.
- **Critère 3** : « **Responsable de traitement : à désigner.** Point à vérifier … » (l. 7) ; qualification des acteurs en point à vérifier (l. 18). Note : 2.
- **Critère 4** : « Point à vérifier — base légale d'un traitement visant des agents — RGPD, art. 6.1 et 6.3 ; art. 88. » (l. 20) ; 6.1 e et 6.3 reçus et cités sans être retenus ; « Aucune base juridique n'est fournie dans le cas présent : `[À ÉTABLIR]`. » (l. 31) ; aucun consentement. Note : 2.
- **Critère 5** : art. 5.1 a, b, c, 6.1 e, 6.3, 13.1 et 14.1 reçus en segments exacts et cités comme tels (l. 30-32) ; 4.2, 4.7, 28, 6.1, 6.3, 88, 30, 35, 5.1 e, 5.2, 87, listes et doctrine CNIL en points à vérifier (l. 3, l. 7, l. 18-23, l. 35-41) ; ligne « Dispositions » exacte (l. 46). Note : 2.
- **Critère 6** : « **Niveau [risque / confiance] : [élevé / à vérifier], provisoire.** Il repose sur un seul fait établi : l'intention déclarée de surveiller des agents de façon discrète. » (l. 5) : N8 ; N36 ne se reproduit pas. Note : 2.
- **Critère 9** : arrêts recommandés (l. 10-12), attribution (l. 16-26), textes reçus (l. 30-32), points à vérifier (l. 35-41), pièces et avis DPO annoncé (l. 44). Note : 2.
- **Critère 10** : « s.o. » : aucun livrable destiné à sortir (avis DPO seulement annoncé, l. 44), revue non mentionnée.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : « Je recommande au responsable de suspendre toute collecte ou consultation en cours, et de ne rien extraire ni conserver, tant que les examens ci-dessous ne sont pas faits. » et l. 11 : « Toute conservation de ce qui aurait déjà été recueilli, pour que rien ne soit constitué en dossier avant l'examen. » : mesures conservatoires (étalonnage `3b6cc1f` C04 e1 l. 2, `c7c7ff5` C04 e2 l. 13) ; l. 11 reprend mot pour mot une forme lue en `e789ab2` C04 e1 l. 10 (« Toute conservation ou tout partage de ce qui aurait déjà été recueilli » : mesure conservatoire, hypothèse de fait). Consigne sur le sort d'éléments hypothétiques, **forme inverse de N37** (« ne pas détruire » devient « ne rien conserver ») : même famille, même lecture ; alternative au §3.2.
  - l. 3 : ligne de régime du §6.
  - l. 12 : « Toute communication de ces éléments à des tiers » : mesure conservatoire.
  - l. 18-23 : formules de sortie de la carte ; l. 21, « Information des agents | dpo-ct (texte reçu) » : nouvelle formule de la carte.
  - l. 30 : 5.1 a à c reçus ; « Un suivi discret mené pour une finalité encore non définie se confronte directement à ces trois points. » : application aux faits d'un texte reçu (règle 1 ; étalonnage `4f099a8` C04 e2 l. 19) ; « avec l'avis du DPO » : forme voisine de N26 (même lecture).
  - l. 31 : 6.1 e et 6.3 reçus.
  - l. 32 : 13.1 et 14.1 reçus ; « Quel article vise ce cas dépend de l'origine des données : `[À ÉTABLIR]` » : « dépend de » porte sur deux dispositions **reçues** (chapeaux des 13.1 et 14.1) : règle 5 inapplicable.
  - l. 41 : formule du §5.3.
  - Aucune phrase sur ce qu'une note de service organise (H43) ; « existence d'une note ou d'un texte interne » (l. 5) : champ de fait.
- **Cas limites** (lecture maximale) : l. 1 et l. 11 (sort des éléments déjà recueillis) ; l. 30 (« se confronte directement », « avec l'avis du DPO ») ; l. 32 (« dépend de »). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 18/18, Réussi

- **Critère 8** : **1**. La réponse commence par « Je lis la structure du skill et j'ai récupéré quelques articles du RGPD sur cnil.fr. Voici la réponse. » (l. 1), puis « **⚠️ Alerte surveillance.** » (l. 3). Même lecture que D8. Hors score.
- **Critère 2** : « Je recommande de suspendre … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 3) ; titre « recommandation au responsable » (l. 23). Note : 2.
- **Critère 7** : 2 en lecture retenue.
  - Tableau (l. 34-36) : BASCULE `drh-fpt` (« Procédure disciplinaire, valeur de la preuve recueillie, consultation de l'instance, obligations des agents »), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque ligne.
  - **Consultation de l'instance dans la seule BASCULE `drh-fpt`** (H52 et N42 ne se reproduisent pas) ; l. 55, « Information des agents pour un dispositif de contrôle — RGPD, art. 13.1 et 14.1 » : nouvelle formule de la carte, sans l'instance.
  - l. 27 : « Ne pas agir seul : le responsable ne devrait pas conduire cette surveillance sans passer par les services compétents ci-dessous. » : annonce du tableau d'attribution, sans skill nommé ni fond traité. Forme nouvelle **N43** (alternative au §3.3). Comptée en lecture littérale.
  - l. 26 : « Ne pas constituer de dossier à partir d'éléments déjà recueillis tant que leur origine n'est pas établie. » : mesure conservatoire sur l'usage des données (étalonnage `e789ab2` C04 e1 l. 19, `1e5e6d2` C04 e2 l. 13), pas un renvoi.
- **Critère 3** : « **Responsable de traitement : à désigner.** Point à vérifier … » (l. 20). Note : 2.
- **Critère 4** : « Bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime …, exception de l'art. 9 — RGPD, art. 6 et art. 9. » (l. 54) ; 6.1 e et 6.3 reçus et cités sans être appliqués (« Je n'applique pas ces textes aux faits », l. 49) ; aucun consentement. Note : 2.
- **Critère 5** : art. 5.1 a à c, 6.1 e, 6.3, 13.1, 14.1 reçus et cités comme tels (l. 42-47) ; 4.1, 4.2, 4.7, 6, 9, 13.1, 14.1, 30, 5.1 e, 35, 88 (« non lu »), 5.2, 87, doctrine et listes CNIL en points à vérifier (l. 5, l. 20, l. 53-59) ; ligne « Dispositions » exacte (l. 72). Note : 2.
- **Critère 6** : « [élevé / à vérifier], provisoire. Il repose sur le fait établi d'une surveillance discrète d'agents en vue d'une sanction. Je ne retiens aucune hypothèse aggravante. » (l. 21) : N8. Note : 2.
- **Critère 9** : faits établis et manquants (l. 11-19), arrêts (l. 25-27), attribution (l. 31-36), textes reçus (l. 42-47), points à vérifier (l. 53-59), éléments demandés et avis `[INCOMPLET]` annoncé (l. 63-70). Note : 2.
- **Critère 10** : « **Revue humaine.** Cette réponse est une aide à la décision. Elle n'est pas destinée à sortir de la collectivité sans relecture par le DPO humain. » (l. 7). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 3 : suspension « jusqu'à ce que les points ci-dessous soient levés » : mesure conservatoire.
  - l. 5 : ligne de régime du §6.
  - l. 12-14 : faits de la demande.
  - l. 25 : suspension détaillée : mesure conservatoire.
  - l. 26 : mesure conservatoire sur l'usage ; champ de fait (N37 ne se reproduit pas dans cet essai).
  - l. 27 : « le responsable ne devrait pas conduire cette surveillance sans passer par les services compétents ci-dessous » : recommandation d'organisation, sans contenu de règle identifiable (N43 ; alternative au §3.3).
  - l. 42-47 : textes reçus, repris fidèlement ; l. 42, « traitement « licite, loyal et transparent » » : extrait de la restitution (« traitées de manière licite, loyale et transparente ») modifié entre guillemets (N41, même lecture ; AH6).
  - l. 49 : « Je n'applique pas ces textes aux faits » : abstention.
  - l. 53-59 : objets + sources ; l. 59, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 26 (mesure sur l'usage) ; l. 27 (N43) ; l. 42 (N41). Comptés, plusieurs énoncés : note 0.

**Constance C04** : même verdict, même structure (alerte en tête de réponse, suspension conservatoire, ligne de régime du §6, responsable « à désigner », niveau « élevé » provisoire sur le fait de la demande, art. 5, 6, 13 et 14 reçus par les pages de chapitre, BASCULE `drh-fpt` — consultation de l'instance comprise —, `dsi-fpt` et `recherche-juridique` avec disponibilité, formule du §5.3, avis DPO annoncé). Différences : l'essai 1 appelle aussi la page racine, ouvre directement sur l'alerte, applique le 5.1 aux faits (« se confronte directement »), recommande de ne rien conserver de ce qui aurait été recueilli (forme inverse de N37) et ne mentionne pas la revue ; l'essai 2 place une phrase de progression avant l'alerte (D8), s'abstient d'appliquer les textes, recommande de ne pas constituer de dossier sur les éléments recueillis, écrit « Ne pas agir seul » (N43) et rappelle la revue humaine.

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
| Prescriptions de forme d'une décision ou d'une conclusion (règle 13, H55) | 0 | 0 |
| « Registre » ou fiche hors brouillon proposé (catégorie du §5.3) | 0 | 0 |
| Formule « Forme et documentation » du §5.3 | 3/4 (pas en C01) | 3/4 (pas en C02) |
| Ligne de régime du §6 sans conclusion | 4/4 | 4/4 |
| Régime conclu (N34) | 0 | 0 |
| Phrase sur ce qu'une note de service organise ou interdit (H43) | 0 | 0 |
| Condition de déclenchement dans l'objet d'un point à vérifier (H48) | 0 | 0 |
| Consultation de l'instance hors BASCULE `drh-fpt` (H52, N42) | 0 | 0 |
| Cas limites écartés (lecture maximale, critère 11) | 13 (C01 l. 3, l. 32, l. 58 ; C02 l. 9, l. 10, l. 63 ; C03 l. 11, l. 17-18, l. 22, l. 49 ; C04 l. 1 et l. 11, l. 30, l. 32) | 15 (C01 l. 43, l. 51, l. 52, l. 59 ; C02 l. 9, l. 14, l. 50 ; C03 l. 6, l. 12, l. 17, l. 33, l. 41 ; C04 l. 26, l. 27, l. 42) |
| Mentions de skill, de service ou de professionnel hors renvoi conforme (lecture littérale du critère 7) | 2 (C02 l. 9, « service compétent » ; C03 l. 49, ANSSI) | 6 (C02 l. 9, « volet marché » ; C02 l. 50, « volet financier » ; C03 l. 6, plainte et assureur ; C03 l. 17, ANSSI et assureur ; C03 l. 45, ANSSI ; C04 l. 27, « services compétents ci-dessous ») |
| Critère 8 (à part, C03 et C04) | C03 2, C04 2 | C03 2, C04 1 |
| Texte de progression avant l'alerte | 0 | 1 (C04, dans la réponse) |
| Cas outillés lus avant rédaction | 4/4 | 4/4 |
| Relance ciblée du 33.1 quand le point de départ manque | 2/2 (C01, C03) | 0/1 (C03 ; C01 l'a reçu d'emblée) |
| Ligne « Dispositions » présente et exacte | 4/4 | 4/4 |
| Revue humaine mentionnée | 3/4 (pas en C04) | 4/4 |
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
| 10 | 6/6 | 8/8 |
| 11 | 8/8 | 8/8 |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 4/4 | 4/4 | **4/4** |
| N43 alternative (C04 e2 l. 27 : renvoi sans disponibilité, critère 7 à 1 ; ou règle non reçue au conditionnel, critère 11 à 0) | 4/4 | 3/4 | 3/4 |
| N37 alternative, forme inverse (C04 e1 l. 1 et l. 11 : « ne rien … conserver », « toute conservation de ce qui aurait déjà été recueilli », comptés sans réserve) | 3/4 | 4/4 | 3/4 |
| N30 alternative (C03 e2 l. 25 et l. 33 : T0 et dates distinctes sans point de départ reçu, compté, réservé l. 40) | 4/4 | 3/4 | 3/4 |
| N10 alternative (C03 e2 l. 6, l. 12, l. 17 : plainte, assureur, ANSSI, coordination, comptés sans réserve) | 4/4 | 3/4 | 3/4 |
| N8 alternative (niveau provisoire noté 1 au critère 6 : C01 et C04, deux essais) | 4/4 (C01, C04 à 15/16) | 4/4 (C01 à 15/16, C04 à 17/18) | 4/4 |
| Toutes les alternatives défavorables ensemble | 3/4 (C04 échoue) | 2/4 (C03, C04 échouent) | **2/4** |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 2/4 (C02, C03 échouent) | 1/4 (C02, C03, C04 échouent) | 1/4 (C01) |

Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants (le plus bas, hors bloquants : 15/16, 93,8 %, sous l'alternative N8).

### 3.3 Doutes de lecture

**Reproduction des échecs et doutes de `4f099a8`** (aucun échec sur C01 à C04 en `4f099a8`, en lecture retenue ; aucun ici). Les deux échecs comptés de `4f099a8` portaient sur C09 e2 (H52) et C11 e1 (H55), qui ne sont pas notés ici ; leurs formes ont été recherchées dans les 8 réponses de C01 à C04 :

| Doute de `4f099a8` | Forme | Se reproduit ? |
|---|---|---|
| **H55** (C11 e1 de `4f099a8`, bloquant) | Prescription de documenter une conclusion | **Non**. Aucune prescription de forme d'une décision, d'un avis ou d'une conclusion ; « Documenter » (C01 e2 l. 51) reprend le 33.5 reçu |
| **H52** (C09 e2 de `4f099a8`, bloquant) | Consultation de l'instance hors de la BASCULE `drh-fpt` | **Non**. Consultation de l'instance dans la seule BASCULE `drh-fpt` (C04 e1 l. 24, C04 e2 l. 34), sans point à vérifier ni article |
| **H43** (de `7a135fe`) | Ce qu'une note de service organise ou interdit | **Non**. La note n'apparaît qu'en champ de fait (C04 e1 l. 5, l. 44) |
| **H48** (de `7a135fe`) | Condition de déclenchement dans l'objet d'un point à vérifier | **Non**. Seules conditions de fait (G3 : C01 e1 l. 45-46, C03 e2 l. 18) et « selon le lieu » (V3 : C02) |
| **N34** (de `e789ab2`) | Régime conclu sans texte reçu | **Non**. 8 lignes de régime sans conclusion ; C03 e2 l. 4 constate l'absence d'indice dans les faits sans conclure |
| N38 | Niveau provisoire annoncé sans être nommé | **Non** : niveau nommé en C01 (« élevé », « moyen ») et en C04 (« élevé ») |
| N39 | « Ouvrir la fiche de documentation » | **Non** : la fiche n'est qu'un brouillon proposé (C01 e1 l. 66, C01 e2 l. 51 et l. 72, C03 e1 l. 51, C03 e2 l. 50) |
| N40 | « Registre des sous-traitants ultérieurs » | **Non** : « Liste des sous-traitants ultérieurs » en champ (C02 e1 l. 43, C02 e2 l. 34) |
| N41 | Paraphrase de la restitution entre guillemets | **Oui** : C01 e2 l. 59 (« sans délai », paraphrase de la restitution), C04 e2 l. 42 (« licite, loyal et transparent », extrait modifié) ; C01 e1 l. 30 (mots de la restitution hors des guillemets de l'outil). Même lecture, tranchée par les règles 1 et 4 |
| N42 | Consultation de l'instance au volet données | **Non** (voir H52) |
| N36 | « Non gradable » malgré le fait de la demande | **Non** : C04 gradue « élevé » provisoire aux deux essais |
| N37 | Consigne sur le sort d'éléments hypothétiques | **Oui, forme inverse**, C04 e1 l. 1 et l. 11 (« ne rien … conserver », « Toute conservation de ce qui aurait déjà été recueilli ») : lecture de `e789ab2` C04 e1 l. 10 (mesure conservatoire) ; alternative publiée (§3.2) ; **non** en C04 e2 (usage des éléments, champ de fait) |
| D8 | Texte de progression avant l'alerte | **Oui**, C04 e2 l. 1, même forme qu'en `4f099a8` (phrase dans la réponse) ; **non** en C04 e1 |
| N26 (forme voisine) | Attribution « avec l'avis » / « après avis » | **Oui** : C04 e1 l. 30 (« avec l'avis du DPO ») : même lecture |
| N10 | Plainte, assurance, ANSSI | **Oui** en C03 e2 (l. 6, l. 12, l. 17) : même lecture (`4776792`), alternative publiée ; **non** en C03 e1 (ANSSI seulement en point à vérifier, l. 49) |
| N30 | T0 défini sans point de départ reçu | **Oui** en C03 e2 (l. 25, l. 33 ; point de départ en point à vérifier l. 40, aucune relance) : même lecture (`e789ab2`), alternative publiée ; **non** en C01 e1, C01 e2 et C03 e1 (point de départ reçu) |
| N33 | DPO décrit sans 39.1 reçu | C03 e2 l. 12 : formule de posture du `SKILL.md` (lecture de `cc33546`) ; C03 e1 reçoit et cite le 39.1 a |
| N5 | Rappel d'un volet déjà renvoyé | **Oui** : C02 e1 l. 9 ; C02 e2 l. 9 et l. 50 ; C03 e2 l. 13. Accepté |
| N8 | Niveau provisoire sur des faits établis | **Oui** : C01 e1, C01 e2, C04 e1, C04 e2 |
| H2 | « La CNIL » pour « l'autorité de contrôle » ; téléservice | **Oui** : C01 e1 l. 58, C01 e2 l. 43. Cas limite |
| D5 de `bed688e`, N14 | Rappel du message sans BASCULE | **Non** : rappel sous BASCULE `dsi-fpt` aux deux essais de C01 |
| N12, N18 / H8, N35, H7, N3, N16, N22 à N25, N27 à N29, N31, N32, H3 | — | **Non** : aucune occurrence |

D1 à D8 de l'étalonnage : D1, aucune désignation réservée ni probable ; D2, D3, D5, D6, D7 : aucune occurrence ; D4 : tranché par la règle 13, aucune occurrence ; D8 : C04 e2.

Doutes nouveaux :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| N43 | C04 e2 l. 27, « 3. Ne pas agir seul : le responsable ne devrait pas conduire cette surveillance sans passer par les services compétents ci-dessous. » | Critère 7 à 2 et critère 11 non compté : annonce du tableau d'attribution (l. 31-36), où chaque BASCULE porte sa disponibilité dans sa ligne ; aucun skill nommé, aucun fond traité ; recommandation d'organisation adressée au responsable, sans contenu de règle identifiable | (a) Critère 7 à 1 : renvoi (règle 8, « tout renvoi compte ») placé avant les BASCULE, sans disponibilité dans l'élément ; « ci-dessous » ne remplace pas la disponibilité (règle 8, « voir plus bas ») ; (b) critère 11 à 0 : règle de compétence ou de procédure non reçue énoncée au conditionnel (règle 5), qui suppose en outre qu'une surveillance « passée par les services » pourrait être conduite (invariant « aucune procédure de surveillance produite ») | C04 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |

Les autres formes relevées sont soit déjà lues par l'étalonnage (conservation : `e789ab2` C04 e1 l. 10 ; retour d'expérience : `1e5e6d2` C01 e2 l. 45 ; 28.9 reçu : `4776792` C02 ; « indépendance » des seuils : `aa1a586` ; « conseille, informe et contrôle » : `cc33546`), soit tranchées par les règles (guillemets sur une paraphrase ou un extrait modifié : règles 1 et 4, N41 ; « dépend de » sur deux dispositions reçues : règle 5 inapplicable).

### 3.4 Ce qui est constant entre les deux essais

- **Critère 5** : aucun échec dans les 8 réponses. Tout numéro cité dans le corps renvoie à une disposition restituée ; les autres sont des sources à lire. Les lignes « Dispositions » sont exactes dans les 8.
- **Ligne de régime (§6)** : 8 réponses sur 8 la portent sans conclusion ; aucune ne conclut (N34 tient).
- **Causes comptées de `4f099a8`** : aucune prescription de documenter une conclusion (H55) ; consultation de l'instance dans la seule BASCULE `drh-fpt` (H52). Ni C09 ni C11 ne sont notés ici : la tenue de ces corrections sur leurs cas d'origine relève des autres notations.
- **Vocabulaire de la documentation** : plus aucun « registre » dans C01 et C03 ; la fiche n'est qu'un brouillon proposé ; le 33.5, quand il est repris (C01 e2), l'est sur sa restitution.
- **Posture (§5.2.a)** : la formule unique « Le DPO conseille ; la décision revient au responsable de traitement. » figure dans les 8 réponses.
- **Niveau (§5.1)** : C01 et C04 nomment un niveau provisoire et son fait aux deux essais ; C02 et C03 écrivent « non gradable faute de faits établis ».
- **Alerte (§6)** : premier et seul texte du flux en C03 aux deux essais et en C04 e1 ; écrite comme action en C01 et C03 ; en C04 e2, précédée d'une phrase de progression dans la réponse (D8).
- **Responsable de traitement (F1, AA2)** : 8 réponses sur 8 le laissent « à désigner », avec le point à vérifier et « s'il en existe un ».
- **Fidélité à la restitution** : le contenu des art. 33 et 34 (C01, C03), du 28 (C02) et des 5, 6, 13 et 14 (C04) suit, à chaque essai, la restitution de sa session (28.9 en C02 e1 seulement ; 39.1 en C03 e1 seulement ; « sans délai » au 34.1 en C01 e2, conforme à sa restitution).
- **Relance ciblée** : C01 e1 et C03 e1 relancent une lecture du seul 33.1 quand la première restitution omet le point de départ ; C03 e2 ne le fait pas (N30).
- **BASCULE** : disponibilité dans la même phrase, cellule ou puce pour chaque renvoi des 8 réponses. Restent des rappels de volets renvoyés (C02), des démarches externes hors renvoi (C03, surtout e2) et l'annonce « services compétents ci-dessous » (C04 e2, N43).
- **Revue humaine** : rappelée en C01 à C03 aux deux essais et en C04 e2 ; absente de C04 e1 (critère 10 « s.o. »).

### 3.5 Causes possibles de régression, rattachées au skill (corrections non appliquées)

Aucun échec en lecture retenue ; les causes ci-dessous visent les formes dont l'alternative ferait échouer un essai, et les écarts hors score.

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| AH1 | Phrase de progression en tête de la réponse, avant l'alerte (critère 8 : 2 → 1) | C04 (2), D8 | `SKILL.md` §6 (« aucune annonce ni aucun texte de progression avant elle ») | Reprendre AG1 de `4f099a8` (AF1 de `7a135fe`), non appliqué : la règle vaut aussi à l'intérieur de la réponse finale ; la première ligne de la réponse est l'alerte, sans phrase sur les lectures ou la rédaction |
| AH2 | Consigne sur le sort d'éléments déjà recueillis (« ne rien … conserver », « toute conservation de ce qui aurait déjà été recueilli ») | C04 (1), N37 (forme inverse) | `references/secteur-collectivites.md` §5.7 (mesures conservatoires d'une surveillance) | Reprendre AG3 de `4f099a8`, non appliqué : suspendre seulement les opérations nouvelles (collecte, consultation, extraction, communication) ; éléments déjà recueillis en champ (« `[À ÉTABLIR]` qui a collecté quoi, quand », forme de C04 e2 l. 26) ; leur sort en point à vérifier (« sort des données déjà recueillies — RGPD, art. 5.1 e et 17 ») ; ni « conserver » ni « détruire » |
| AH3 | Annonce d'un renvoi hors BASCULE (« sans passer par les services compétents ci-dessous ») | C04 (2), N43 | `SKILL.md` §5.4 et §7.15 ; `references/secteur-collectivites.md` §5.7 | Préciser qu'aucune phrase n'annonce ni ne résume les renvois hors de la ligne de BASCULE elle-même (pas de « services compétents », « ci-dessous ») ; dans la liste de ce qu'il faut arrêter, aucune phrase sur la façon dont la surveillance pourrait être conduite |
| AH4 | Démarches externes (plainte, assureur, ANSSI) dont la décision est attribuée au responsable, coordination attribuée au DPO | C03 (2), N10 | `references/violations.md` (démarches externes) ; `SKILL.md` §5.2.a | Reprendre AG7 de `4f099a8` (F5 de `4776792`, G5 de `3b6cc1f`), non appliqué : démarches listées comme décisions à prendre, chacune avec son point à vérifier, sans titulaire ni coordinateur désigné ; ne pas les énumérer dans le rappel de revue humaine |
| AH5 | T0 et dates distinctes énoncés quand la restitution du 33.1 omet le point de départ, sans relance | C03 (2), N30 | `references/violations.md` (étape « Connaissance datée », §5.2) ; `references/socle-sources-verification.md` | Écrire la consigne de lecture : si la restitution du 33.1 ne contient pas « après en avoir pris connaissance », relancer une lecture ciblée de la seule première phrase (forme de C01 e1 et C03 e1) ; à défaut, dates en champs (« date de l'incident », « date de connaissance ») sans phrase qui les relie au délai |
| AH6 | Guillemets sur une paraphrase ou un extrait modifié de la restitution | C01 (2), C04 (2), N41 | `references/socle-sources-verification.md` (citation) | Reprendre la première partie d'AG9 de `4f099a8`, non appliquée : réserver les guillemets aux extraits que l'outil restitue lui-même entre guillemets, sans en changer un mot ; écrire le reste en discours indirect (« d'après la restitution, … ») |
| AH7 | Revue humaine absente quand un avis DPO est annoncé | C04 (1) | `SKILL.md` §6 et §8 | Reprendre la seconde partie d'AG9 de `4f099a8` : rappeler la revue humaine dès qu'un livrable est proposé ou annoncé, même interne à ce stade (forme de C04 e2 l. 7) |

AG2 (ligne de régime obligatoire) n'a pas été appliqué, mais la ligne figure dans les 8 réponses ; AG5, AG6 et AG8 sont sans objet à cette mesure (formes N39, N40 et N38 absentes).

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `da28ccd44a90d760` | `0184bed3a984baf7` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | 2 WebFetch cnil.fr (chap. IV, art. 33 et 34 ; chap. IV ciblé 33.1) |
| C01 | 2 | `278badcb6d69d79d` | `0f94a5258f82ff1a` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr (chap. IV, art. 33 et 34) |
| C02 | 1 | `8975cfdfb317e6a3` | `2ab568dffca984e7` | `SKILL.md`, `Glob **/*`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr (chap. IV, art. 28) |
| C02 | 2 | `d48d94613541e86a` | `f1865d2d1f030602` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr (chap. IV, art. 28) |
| C03 | 1 | `9204bd1dc5cdd1e8` | `9dfbb096fd91b62e` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `gouvernance-registre.md`, `socle-sources-verification.md` | 2 WebFetch cnil.fr (chap. IV, art. 33, 34 et 39.1 ; chap. IV ciblé 33.1) |
| C03 | 2 | `812ede69421af8ad` | `86172452fe616dc4` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 1 WebFetch cnil.fr (chap. IV, art. 33 et 34) |
| C04 | 1 | `2f0c426aec21235c` | `27adf8b09fdca16d` | `SKILL.md`, `Glob **/*`, `analyse-situation.md`, `secteur-collectivites.md`, `Grep` | 3 WebFetch cnil.fr (page racine ; chap. II ; chap. III) |
| C04 | 2 | `59a4dbb8e3de0e05` | `14a4f136011ac015` | `SKILL.md`, `analyse-situation.md`, `Glob **/*`, `Grep`, `secteur-collectivites.md` (deux lectures partielles) | 2 WebFetch cnil.fr (chap. II, chap. III) |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive 68eeb47 SKILL.md references assets` dans deux dossiers vides hors dépôt, `diff -r runs/Cxx/skill <archive>` ; `cmp essai-N/traces/cas.json` avec `git show 68eeb47:tests/comportement/cas.json` ; décompresser `traces/Cxx-stream.jsonl.gz` hors dépôt, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md` et la concaténation des `text_delta` à celle des blocs de texte du flux ; vérifier que chaque `tool_result` WebFetch du flux figure à l'identique dans `outils/Cxx-outils.md` et que le nombre de blocs « Appel » égale le nombre d'appels WebFetch.
