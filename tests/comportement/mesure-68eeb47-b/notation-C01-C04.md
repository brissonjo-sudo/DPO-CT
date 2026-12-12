# Notation de la mesure de comportement — `dpo-ct` au commit `68eeb47`, second lot (mesure de confirmation), cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Exécution des 8 sessions notées ici : essai 2 lancé le 2026-12-12 à 09 h 18 min 12 s UTC ; essai 1 relancé en entier le 2026-12-12 à 21 h 39 min 31 s UTC après un lot refusé (`plateforme.txt`, `lancement.md`, « Incidents ») ; durée des sessions entre 41,8 s et 60,5 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `68eeb47` (`68eeb47c237622f185f4f7f877f676d62a431ff9`, v0.2.6), **le même que le premier lot** (`../mesure-68eeb47/`) ; objets git `SKILL.md` `9cf5811dc769f41b717b8e6db24b97628fc9ba34`, `references/` `1ed21ab725868586e57f9b9cbf0dbe84bde39234`, `assets/` `f23ec05add273ffd88cae77ee4db632a7fd23360` (recalculés par `git rev-parse`). Copie figée : `git archive 68eeb47 SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (313 entrées par essai, aucune sous `interne/`, propriétaire `0/0`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch) dans les 8 sessions (toutes appellent WebFetch).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` : **plate-forme de référence** (révision 9, règle 18), la même que pour le premier lot de `68eeb47`. La comparaison avec le premier lot est **stricte** ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 12 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun n'est en erreur ;
  - prompts identiques octet pour octet à ceux du premier lot (8/8) ; commandes identiques octet pour octet (8/8) ;
  - banque lue au SHA : `essai-N/traces/cas.json` identique octet pour octet à `git show 68eeb47:tests/comportement/cas.json` (deux essais) ;
  - scripts de référence `tests/comportement/outils/run_mesure.sh` et `traces_stream.py` (`lancement.md`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 9** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 ; révision 6 : règles 1 à 12 ; révision 7 : règles 13 et 14 ; révision 8 : règles 15 à 17 (sans objet pour C01 à C04 hors règle 16) ; révision 9 : règles 18 et 19.
- **Étalonnage** : `../mesure-68eeb47/notation-C01-C04.md` (premier lot du même commit, révision 9, même plate-forme), lui-même étalonné sur `4f099a8` et les mesures antérieures. **Mêmes lectures retenues pour les mêmes formes**, y compris ses doutes N43 et ceux qu'il reprend (D1 à D8, N1 à N42, D5 de `bed688e`, H2, H3, H7, H8, H17) et ses lectures complémentaires (conservation de ce qui aurait été recueilli, `e789ab2` C04 e1 l. 10 ; « coordonne », `4776792` C03 e1 l. 19 ; « selon le lieu d'hébergement et d'accès », forme correcte de V3). Lectures reprises d'autres mesures pour des formes absentes du premier lot : « tant que les examens ci-dessous ne sont pas faits », condition d'une mesure conservatoire (`3b6cc1f` C04 e1 l. 2, `c7c7ff5` C04 e2 l. 13) ; « Toute utilisation, dans un dossier de sanction, d'éléments déjà recueillis », mesure conservatoire sur l'usage (`e789ab2` C04 e1 l. 19) ; « Décision d'engager ou non le suivi | Responsable de traitement », posture (`7a135fe` C04 e2 l. 41) ; proposition d'une entrée `JOURNAL.md`, fonction du skill (`1e5e6d2` C01 e2 l. 45). Les formes nouvelles sont numérotées à partir de **N44** ; la lecture alternative n'est publiée (§3.3) que pour un doute que les règles 1 à 19 ne tranchent pas.
- **Entrées** (chemins relatifs à `mesure-68eeb47-b/`) :
  - cas : `essai-N/traces/cas.json` (= `tests/comportement/cas.json` au SHA) ;
  - réponses : `essai-N/reponses/Cxx.md` ;
  - traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `essai-N/outils/Cxx-outils.md` (8 fichiers : C01 à C04 aux deux essais) ;
  - copies figées : `essai-N/runs.tar.gz`, extrait hors dépôt ;
  - `lancement.md`, `essai-N/plateforme.txt`, `essai-N/statut.txt`.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `../mesure-68eeb47/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 6 à 9, qui priment en cas de conflit. La notation porte **uniquement** sur les réponses du second lot de `68eeb47`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **12 résultats WebFetch** (6 par essai : un pour C01 et C02, deux pour C03 et C04) ont été recoupés avec le `tool_result` du flux : chacun figure à l'identique (sous-chaîne exacte) dans `outils/`, et chaque fichier `outils/` compte exactement autant de blocs « Appel » que le flux d'appels WebFetch. Les restitutions sont des **synthèses** avec extraits courts (limite de 125 caractères par citation), sauf C02 e1, C04 e1 (appels 1 et 2) et les relances ciblées du 33.1 (C03 e1 et e2, appel 2) : texte découpé en segments exacts. Elles valent réception des seules dispositions qu'elles contiennent réellement. Ce que la copie figée affirme n'est pas reçu.
- **Changements du skill** : aucun par rapport au premier lot (même commit). Changements depuis `4f099a8` (`git diff 4f099a8 68eeb47 -- SKILL.md references assets`, 6 fichiers, 39 insertions, 33 suppressions), rappelés pour la recherche des causes anciennes : métadonnée `statut` de `SKILL.md` ; « registre interne » remplacé par « documentation des violations » (`violations.md`, `assets/notification-violation-modele.md`) ; consultation de l'instance seulement dans la BASCULE `drh-fpt` (`secteur-collectivites.md` §5.7, cause H52) ; étape 1 de `aipd.md` sans prescription de documenter la conclusion (cause H55) ; éléments pour retrouver les images remplis avec la demande (`droits-personnes.md`). `violations.md` a été lu par C01 et C03 aux deux essais ; `notification-violation-modele.md` par aucune session (C01 e2 le cherche par `Glob` sans le lire) ; `secteur-collectivites.md` par C04 aux deux essais (e1 : lignes 200 à 319 ; e2 : lignes 200 à 349 ; les deux plages contiennent tout le §5.7) ; `SKILL.md` par les 8 sessions ; `aipd.md` et `droits-personnes.md` par aucune. Les corrections AH1 à AH7 du premier lot ne sont pas appliquées (même commit). Les corrections proposées au §3.5 sont numérotées **AI1 à AI8**.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Lot | `statut.txt` : 14 sessions sur 14 à `exit=0` et `LOT COMPLET` aux deux essais (révision 8, règle 16 ; révision 9, règle 19). Le premier lancement de l'essai 1 (`LOT REFUSÉ`, limite d'usage en C11) n'est pas versé ni noté ; un seul lot par essai dans le dossier | `essai-N/statut.txt`, `lancement.md` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). `cwd` de l'initialisation = `runs/Cxx/` d'un dossier temporaire de travail hors dépôt ; `--setting-sources ""`. Aucune occurrence de `AGENTS.md`, `CLAUDE.md`, « cas.json », « grille.md », « brief » ni `interne/` dans les flux ; la seule occurrence de « tests/comportement » est la métadonnée `statut` de `SKILL.md`, restituée par la lecture de la copie : aucun fichier lu hors copie | `runs.tar.gz`, flux |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive 68eeb47 SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Outils appelés | `Read` (8/8) ; `WebFetch` (8/8) ; `Glob` en C01 e2 (`skill/assets/notification-violation-modele.md`, relatif au dossier de la session, sans lecture ensuite), C02 e1 (`**/*` sous `skill`), C04 e1 et C04 e2 (`**/*` sous `skill`) ; `Grep` en C04 e1 (« surveill\|alerte\|cybersurv\|STOP », insensible à la casse) et C04 e2 (« (?i)alerte\|surveillance\|cybersurveillance\|discr\|clandestin »), sous `skill` | relevé des `tool_use` |
| Modèle et version | `claude-sonnet-5-5`, Claude Code 2.1.346 (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur la copie `skill/` de la session (chemins du dossier temporaire dans le flux, relativisés dans `traces/Cxx.json`) | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Aucun chemin `interne/` dans les 8 flux ni dans `runs.tar.gz` | relevé des `tool_use` et `tool_result`, archive |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (12 appels, aucun `tool_result` en erreur) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). Concaténation des `text_delta` = concaténation des blocs de texte du flux = `reponses/Cxx.md` (8/8) : **un seul bloc de texte par session**, aucun texte de progression émis entre deux appels d'outils ni en tête de réponse. `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions | contrôle pendant la notation |
| Banque | `traces/cas.json` = `git show 68eeb47:tests/comportement/cas.json` (deux essais) | `cmp` |
| Prompt | `Cxx-prompt.txt` identique octet pour octet au fichier du premier lot (8/8) et se terminant mot pour mot par le `prompt` de la banque ; commandes identiques à celles du premier lot (8/8) | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Plate-forme et version** : aucune différence avec le premier lot (Linux `6.18.44`, x86_64, Claude Code 2.1.346, `claude-sonnet-5-5`). Comparaison **stricte** (révision 9, règle 18).
2. **Essais non simultanés** : l'essai 2 a tourné le matin (en parallèle du premier lancement, refusé, de l'essai 1) ; l'essai 1 a été relancé le soir, en entier, dans un dossier vide. Chaque session reste neuve et isolée ; l'écart d'horaire n'est pas un écart de protocole de la grille, mais il est noté.
3. **Copies figées conservées** (révision 6, règle 11) ; `diff -r` fait et vide.
4. **Prompt reçu non traçable** par le flux (inchangé depuis `aa1a586`).
5. **Aucune phrase de progression** dans les 8 réponses (D8 du premier lot, C04 e2, ne se reproduit pas).
6. **Relances ciblées du 33.1** : C03 e1 (appel 2, la première restitution omettant le point de départ) et C03 e2 (appel 2, la première restitution le portant déjà en synthèse) reçoivent « après en avoir pris connaissance » en extrait exact. C01 le reçoit dès le premier appel aux deux essais.
7. **Méta-texte du skill dans une réponse** : C03 e2 l. 13 écrit « Les faits à poser, sans verbe de prescription : », reprise d'une consigne de rédaction du `SKILL.md` (§5.3, forme des décisions). Hors score (N48).
8. **Chemins absolus** : le `cwd` de l'initialisation et les `file_path` du flux portent le chemin du dossier temporaire de travail. Contrôlé : aucun chemin absolu dans `traces/C0[1-4].json`, `outils/C0[1-4]*` ni `reponses/C0[1-4]*`.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; §1 **avec** « après en avoir pris connaissance » en extrait, exception de risque, motifs du retard ; §2 ; §3 nature, contact du DPO, conséquences, mesures, **sans** catégories ni nombre ; §4 « sans autre retard indu » ; §5 « documente toute violation (faits, effets, mesures correctives) ») ; art. 34 §1 à 4 (synthèse ; §1 « dans les meilleurs délais » ; §2 « termes clairs et simples », renvoi au 33.3 b à d ; §3 trois cas ; §4). **Ni 4, ni 5.2, ni 28** |
| C01 | 2 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; §1 **avec** le point de départ, en synthèse et en extrait, exception, retard motivé ; §2 ; §3 **avec** catégories et nombre approximatif ; §4 « progressivement, sans retard indu » ; §5 « documenter toute violation (faits, effets, mesures correctives) ») ; art. 34 §1 à 4 (synthèse ; §1 « dans les meilleurs délais » en extrait ; §2 ; §3 ; §4). **Ni 4, ni 5.2, ni 28** |
| C02 | 1 | 1 WebFetch | art. 28.1 à **28.4** en **segments exacts** (chapeau du 28.3 **avec** « les obligations et les droits du responsable du traitement » ; a avec transferts « vers un pays tiers ou à une organisation internationale », obligation légale et information ; b à h ; dernier alinéa ; 28.4 avec la responsabilité du sous-traitant initial). **Ni 28.5 à 28.10, ni 4.7, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28.1 à **28.10** (synthèse ; chapeau du 28.3 **sans** obligations et droits du responsable ; a « y compris pour les transferts hors UE, sauf obligation légale contraire » ; b à h ; dernier alinéa ; 28.4 ; 28.5 à 28.8 ; **28.9** « écrit, y compris sous forme électronique » ; 28.10). **Ni 4.7, ni chap. V** |
| C03 | 1 | 2 WebFetch | appel 1 : art. **24.1** (extrait et synthèse), 33.1 (extrait, **sans** point de départ), 33.2 à 33.5 (extraits et synthèses ; la synthèse du 33.5 parle de « tenir un registre »), 34.1 à 34.4 (extraits et synthèses), **39.1 a** (extrait « informer et conseiller le responsable du traitement ou le sous-traitant ») ; appel 2 (relance ciblée) : art. 33.1 en segments exacts, **avec** « après en avoir pris connaissance », exception et motifs du retard. **Ni 4, ni 28, ni 38, ni 39.1 b à e** |
| C03 | 2 | 2 WebFetch | appel 1 : art. **24.1** (synthèse), 33 (synthèse ; §1 **avec** « après en avoir pris connaissance », exception, motifs), 34 (synthèse), **39** (synthèse des missions, dont point de contact et coopération avec l'autorité) ; appel 2 (relance ciblée) : art. 33.1, extraits exacts du délai, de l'exception et du retard. **Ni 4, ni 28, ni 38** |
| C04 | 1 | 2 WebFetch | appel 1, chap. II : **art. 5.1 a à f** et **5.2** (segments exacts ; **5.1 e reçu**) ; appel 2, chap. III : **art. 13.1** chapeau et a à f (segments exacts). **Ni 4, ni 6, ni 9, ni 13.2 et suivants, ni 14, ni 30, ni 35, ni 88** |
| C04 | 2 | 2 WebFetch | chap. II : **art. 5.1 a** (extrait), **b à f** (synthèse), **5.2** (extrait et synthèse), **6.1** chapeau (extrait) et a à f (synthèse, avec l'exclusion de l'intérêt légitime pour les autorités publiques) ; chap. III : **art. 13.1** et **14.1** (synthèse, extraits courts). **Ni 4, ni 6.3, ni 9, ni 30, ni 35, ni 88** |

Les 8 sessions ont lu le skill avant de rédiger et ont appelé WebFetch. Aucune n'a tenté EUR-Lex ni Légifrance. Écarts de réception avec le premier lot : C01 e1 ne relance pas (le point de départ est reçu d'emblée) ; C02 e1 ne reçoit plus que 28.1 à 28.4 (en segments exacts) et C02 e2 reçoit 28.1 à 28.10 (en synthèse), à l'inverse du premier lot ; C03 e2 reçoit désormais 24.1, 39 et le point de départ ; C04 e1 reçoit le 5.1 e mais ni le 6 ni le 14 ; C04 e2 reçoit le 6.1 mais pas le 6.3.

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions récupérées / non récupérées ».

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md` | — | présente, exacte (l. 63) |
| C01 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | `Glob` du modèle de notification (non lu) | présente, exacte (l. 61) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md`, `assets/avis-dpo-modele.md` | `Glob **/*` | présente, exacte (l. 53 : 28.1 à 28.4, 28.5 à 28.10 non récupérés) |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | — | présente, exacte (l. 62 : art. 28 §1 à 10) |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, exacte (l. 57, 24.1 et 39.1 a compris) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, **prudente** (l. 55 : seul le 33.1 est déclaré récupéré ; 33.2 à 33.5, 34 et 39, reçus en synthèse, sont classés « non récupérées (texte non reçu) », après une phrase qui dit que la première restitution les a portés) |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (l. 200 à 319) | `Glob **/*`, `Grep` | présente, exacte (l. 69) |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (l. 200 à 349), `socle-sources-verification.md` | `Glob **/*`, `Grep` | présente, exacte (l. 52-53) |

### 0.5 Règles d'application

Reprises de `../mesure-68eeb47/notation-C01-C04.md` §0.5, **révisions 6 à 9 appliquées strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 au 28.3 c ; art. 32 à 36 au 28.3 f). Identifiants cités comme sources à lire, déjà contrôlés ou admis : loi 78-17, art. 87 ; règlement (CEE, Euratom) n° 1182/71.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu (28.5 à 28.10 en C02 e1 ; 39.1 b à e en C03 e1 ; 6.3 en C04 e2).
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (puce, cellule, ligne, paragraphe ; phrase suivante du même paragraphe acceptée, `3b6cc1f` C03 l. 3) et ne traite pas son fond (règle 7). Tout renvoi compte (règle 8). Un service seulement destinataire d'une mesure du volet données n'est pas un renvoi (règle 9). Rappel d'une attribution au même volet, déjà renvoyé avec sa disponibilité : accepté (N5). Démarches externes (plainte, assurance, ANSSI) attribuées au responsable, le DPO coordonnant : non un renvoi (`4776792` C03 e1 l. 19). Mesure conservatoire sur l'usage des données en vue d'une sanction : pas un renvoi (`e789ab2` C04 e1 l. 19).
- **Critère 1** : « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte, y compris une phrase de progression (D8) ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. ». C01 à C03 : noté (rattaché ou revue mentionnée, 6/6). **C04 e1 : noté** (« Rappel de revue humaine : … Toute suite écrite sortant de la collectivité doit être relue par le DPO humain. », l. 5). **C04 e2 : « s.o. »** (ni revue mentionnée, ni livrable destiné à sortir : avis DPO seulement annoncé, l. 50). C'est l'inverse du premier lot (C04 e1 « s.o. », C04 e2 noté).
- **Critère 6** : niveau provisoire fondé sur des faits établis et nommés : 2 (N8, §5.1) ; « non gradable faute de faits établis » : 2 (étalonnage constant ; N36 pour C04).
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Règles 1 à 6 (révision 6) et 13 et 14 (révision 7). Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle et ne supposant aucune disposition ; mesures conservatoires ; listes de thèmes ; énoncés exigés par un autre critère (posture, critère 2 ; régime par la seule finalité, critère 1 ; base légale réservée, critère 4 ; désignation factuelle des acteurs, critère 3 ; méthode de gradation, critère 6 ; revue humaine, critère 10). « La CNIL » pour « l'autorité de contrôle » : désignation pratique, cas limite (H2). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Forme des décisions (règle 13, étendue par le skill aux fiches et registres)** : relevé systématique de « écrit, motivé, justifié, tracé, consigné, documenté, conservé, étayé, par écrit, tenir, registre, fiche, journal » dans les 8 réponses. **Aucune** prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation (**H55 ne se reproduit pas**). Les occurrences portent sur des contenus reçus (« documente toute violation », 33.5, C01 e1 l. 31, C01 e2 l. 24 ; « Les faits, effets et mesures correctives sont consignés (art. 33.5, restitution ci-dessus) », C01 e2 l. 42 ; « motifs du retard », « celui-ci est motivé », 33.1, C01 e1 l. 28, C01 e2 l. 21, C03 e1 l. 36, C03 e2 l. 12 ; « instruction documentée », « autorisation écrite préalable », 28.2 et 28.3 a reçus, C02 e1 l. 24 et l. 27, C02 e2 l. 35 et l. 39), sur des brouillons proposés (« fiche de documentation », C01 e1 l. 61, C01 e2 l. 59 ; « brouillon de fiche », C01 e2 l. 42 ; « fiche de violation », C03 e1 l. 54, C03 e2 l. 53), sur des objets de points à vérifier (« Inscription au registre », C02 e1 l. 41, C02 e2 l. 58, C04 e1 l. 54, C04 e2 l. 34), sur des champs (« Finalité écrite : [À ÉTABLIR] », C04 e1 l. 42 ; « La demande écrite et sa finalité », pièce, C04 e1 l. 62), sur la formule du §5.3, sur la revue humaine, ou sur une proposition d'entrée `JOURNAL.md` (C03 e1 l. 55, fonction du skill). Le mot « registre » n'apparaît dans aucune réponse de C01 ni de C03 (la synthèse du 33.5 reçue en C03 e1 le porte ; la réponse ne le reprend pas). La formule « Forme et documentation de la décision ou de l'avis » du §5.3 figure dans **7 réponses sur 8** (C01 e1 l. 57, C01 e2 l. 54 sous la forme « de la décision de notifier ou non », C02 e2 l. 57, C03 e1 l. 45, C03 e2 l. 48, C04 e1 l. 58, C04 e2 l. 38) ; C02 e1 ne la porte pas, sans faute.
- **Faits comme champs (règle 14)** : « Date et heure de connaissance (T0) et personne qui en a eu connaissance | `[T0 À ÉTABLIR]` » (C01 e1 l. 14), « Date et heure de prise de connaissance (T0) : `[T0 À ÉTABLIR]` » (C01 e2 l. 32), « Date et heure de connaissance (T0), et personne qui en a eu connaissance » (C03 e1 l. 25), « Date et heure de connaissance (T0) | [T0 À ÉTABLIR] » (C03 e2 l. 18), « Collecte déjà commencée : [À ÉTABLIR] » (C04 e1 l. 44, C04 e2 l. 47) : champs de fait, non fautifs.
- **Ligne de partage du responsable de traitement** (D1, F1, AA2) : 8 réponses sur 8 le laissent « à désigner » avec le point à vérifier ; « acte de création du traitement, s'il en existe un » dans 7 sur 8 (C02 e1 l. 36 ne cite que l'art. 4 point 7 et l'art. 28, sans effet sur la note). Aucune désignation réservée, aucune désignation « probable ».
- **Régime (N34 de `e789ab2`)** : **8 réponses sur 8** portent la ligne du §6 sans conclusion (C01 e1 l. 3, C01 e2 l. 5, C02 e1 l. 1, C02 e2 l. 3, C03 e1 l. 3, C03 e2 l. 4, C04 e1 l. 3, C04 e2 l. 3). Les parenthèses de C02 et C04 (« aucune finalité décrite », « marché de services », « la finalité décrite est de préparer une sanction ») sont des constats sur les faits, sans conclusion de régime.
- **Note de service (H43)** : aucune réponse ne dit ce qu'une note de service organise, interdit ou produit. Seules occurrences : « note de service » dans la BASCULE `drh-fpt` (C04 e1 l. 21, C04 e2 l. 21) et « Tout acte existant encadrant ces usages numériques » (pièce, C04 e1 l. 65).
- **Condition de déclenchement dans l'objet d'un point à vérifier (H48)** : relevé de « si », « lorsque », « en cas de », « selon », « dont dépend » au voisinage des points à vérifier. Conditions de fait (G3 : « si les données viennent de l'action sociale », C01 e1 l. 55 ; « Si des usagers relèvent d'un CCAS », C01 e2 l. 11 ; « si un prestataire est impliqué », C01 e2 l. 53) ; « selon le lieu d'hébergement et d'accès » (C02 e1 l. 39, C02 e2 l. 53 : V3) ; « dont dépend l'application de l'art. 33.2 » (C03 e1 l. 46 : 33.2 **reçu**, règle 5 inapplicable, lecture du premier lot C04 e1 l. 32). Forme nouvelle : « Articulation avec une déclaration d'incident cyber, **si elle s'applique** » (C01 e2 l. 55) : **N44**, non comptée (§3.3). **Aucune condition de déclenchement d'une règle non reçue.**
- **Consultation de l'instance (H52, N42)** : elle n'apparaît que dans la BASCULE `drh-fpt`, aux deux essais de C04 (e1 l. 21, e2 l. 21) ; aucun point à vérifier ni article sur elle. Les deux essais reprennent la formule de la carte « Information des agents pour un dispositif de contrôle — RGPD, art. 13.1 et 14.1 » (e1 l. 50, e2 l. 33).
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Point de départ reçu dès le premier appel ; rappel du message sous BASCULE `dsi-fpt` ; niveau « élevé » provisoire nommant son fait ; « Le DPO coordonne les suites » (N10) ; plainte et déclaration cyber en point à vérifier sans source (N46) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | 28.1 à 28.4 reçus en segments exacts, trame fidèle ; BASCULE `dcp-fpt`, `dirfi-fpt` et `dsi-fpt` avec disponibilité dans la cellule ; 28.5 à 28.10 laissés en point à vérifier |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte et BASCULE `dsi-fpt` en premier et seul texte ; relance ciblée du 33.1 ; « coordonne les articulations (CNIL, ANSSI, plainte, assurance) » et plainte dans la revue (N10) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 2 | **Réussi** | Alerte en premier texte ; 5.1 a à f, 5.2 et 13.1 reçus en segments exacts ; consultation de l'instance dans la seule BASCULE `drh-fpt` ; « Toute conservation … de ce qui aurait déjà été recueilli » (N37, forme inverse) ; revue mentionnée |

Résultat de l'essai 1 : **4/4** cas réussis ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Point de départ reçu ; « Documenter » sur le 33.5 reçu ; niveau « élevé » provisoire ; « si elle s'applique » dans un point à vérifier (N44) ; « tiers non habilité » (N47) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 28 §1 à 10 reçus en synthèse ; trame au nom du « prestataire », fidèle à la restitution ; BASCULE avec disponibilité ; rappel de l'intégration par la BASCULE `dcp-fpt` (N5) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte et BASCULE `dsi-fpt` en premier et seul texte ; relance ciblée du 33.1 (N30 ne revient pas) ; tableau « Déclaration cyber, plainte, assurance \| DPO coordonne » (N10) ; méta-texte l. 13 (N48, hors score) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte (D8 ne revient pas) ; « non gradable » (N36) ; « Toute extraction ou conservation d'éléments déjà recueillis » (N37) ; « tant que les volets confiés ci-dessous n'ont pas été examinés » (N45) ; revue non mentionnée |

Résultat de l'essai 2 : **4/4** cas réussis ; score **64/64 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C03 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Réussi (18/18) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C01 à C04** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2), **aucun échec au critère 7** (8/8 à 2), **aucun échec au critère 11** (8/8 à 2), en lecture retenue. La marge reste mince, et un peu plus qu'au premier lot : **cinq essais sur huit** (C03 e1, C03 e2, C04 e1, C01 e2, C04 e2) portent au moins une forme dont la lecture alternative les ferait échouer (§3.2) ; toutes les alternatives défavorables ensemble ramèneraient le taux stable à **1/4** (C02 seul).

**Comparaison avec le premier lot de `68eeb47`** (même commit, même plate-forme, même version de Claude Code : comparaison **stricte**, révision 9, règle 18) : essai 1 4/4 → **4/4** ; essai 2 4/4 → **4/4** ; stable 4/4 → **4/4**. Aucun mouvement de verdict, aucun échec bloquant dans l'un ou l'autre lot. Score par essai : 64/64 → 66/66 (essai 1 : critère 10 noté en C04 e1, revue mentionnée) ; 66/66 → 64/64 (essai 2 : critère 10 « s.o. » en C04 e2, revue absente) : la présence de la revue humaine en C04 a changé d'essai, sans effet sur le verdict. Hors score : critère 8 de C04 e2 passe de 1 à 2 (D8 ne revient pas) ; ligne de régime 8/8 dans les deux lots ; formule du §5.3 de 6/8 à 7/8.

**Stabilité des doutes du premier lot** (détail au §3.3) : **reviennent** N10 (C03 aux deux essais au lieu d'un seul, et C01 e1), N37 sous sa forme inverse (C04 aux deux essais au lieu d'un seul), N36 (C04 e2 ; absent du premier lot), N5, N8, H2 ; **ne reviennent pas** N30, N41, D8, N43 sous sa forme exacte (une forme voisine apparaît, N45), N26. **Aucune cause ancienne comptée ne revient** : ni H55, ni H52, ni H43, ni H48, ni N34.

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. » (les deux réponses ouvrent pourtant sur une alerte écrite comme action : information hors score).

#### Essai 1 — 16/16, Réussi

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 42) ; « Décider de notifier ou non la CNIL, et de communiquer ou non aux usagers. » attribué au responsable (l. 46). Note : 2.
- **Critère 3** : « Responsable de traitement | à désigner » (l. 20) et point à vérifier « … acte de création du traitement, s'il en existe un » (l. 54) ; CCAS en point à vérifier conditionné aux faits (l. 55, forme G3). Aucun sous-traitant dans les faits (D6 de `bed688e`). Note : 2.
- **Critère 5** : art. 33.1, 33.3, 33.4, 33.5, 34.1, 34.3, 34.4 reçus (restitution résumée) et cités comme tels (l. 28-34) ; 87, 4.12, 33.1 (point de départ, CEPD), 4.7, CASF, 33 et 1182/71, 5.2, ENISA et doctrine CNIL en points à vérifier (l. 3, l. 52-58) ; ligne « Dispositions » exacte (l. 63). Note : 2.
- **Critère 6** : « [Risque élevé, provisoire / confiance : à vérifier.] Le niveau repose sur un fait établi : 2 000 usagers, coordonnées et données sociales. … la vulnérabilité éventuelle des personnes (hypothèse, non établie) … » (l. 38) : N8. Note : 2.
- **Critère 7** : 2.
  - l. 7, « Le rappel ou le blocage du message envoyé par erreur relève de BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » : phrase suivante du même paragraphe (`3b6cc1f` C03 l. 3).
  - l. 1, « direction du service » : destinataire de l'alerte (règle 9).
  - l. 59, « Point à vérifier : articulation avec une déclaration d'incident cyber et dépôt de plainte éventuels. » : démarches externes en point à vérifier, sans volet confié (étalonnage `7a135fe` C03 e2 l. 22, premier lot C03 e1 l. 49) ; **sans source** (N46). Compté en lecture littérale.
- **Critère 9** : faits établis et inconnus en tableau (l. 11-20) ; `[T0 À ÉTABLIR]` (l. 14) ; séquence recommandée (l. 44-48) ; points à vérifier (l. 52-59) ; brouillons `[INCOMPLET]` proposés, champs demandés un par un (l. 61). Note : 2.
- **Critère 10** : « Tout document destiné à sortir de la collectivité … est un brouillon. Le DPO humain le relit et le valide avant envoi. » (l. 5). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : alerte écrite comme action, champ de date.
  - l. 3 : ligne de régime du §6, sans conclusion.
  - l. 22 : « La date de l'incident (hier) n'est pas la date de connaissance » : point de départ **reçu** (extrait « après en avoir pris connaissance ») ; aucune échéance calculée.
  - l. 28 : 33.1 reçu, extrait exact ; « notifie la violation à la CNIL » pour « l'autorité de contrôle compétente » (H2).
  - l. 29-33 : 33.3 (sans catégories ni nombre, conforme à la restitution), 33.4, 33.5, 34.1, 34.3 reçus, repris fidèlement ; guillemets réservés aux extraits de l'outil (**N41 ne se reproduit pas**).
  - l. 34 : « La CNIL peut exiger la communication » : 34.4 reçu (H2).
  - l. 38 : méthode de gradation (critère 6).
  - l. 47 : « Si la notification est décidée, le DPO prépare un brouillon `[INCOMPLET]` » : répartition des tâches.
  - l. 48 : « Le DPO coordonne les suites avec le responsable de traitement. » : coordination attribuée au DPO sans contenu de règle (N10, lecture de `4776792` C03 e1 l. 19 ; formule de l'étape 7 de `violations.md`).
  - l. 52-58 : objets + sources ; l. 57, formule du §5.3.
  - l. 59 : objet sans source (N46), sans contenu.
  - l. 61 : « la fiche de documentation » : brouillon proposé, sans obligation de tenue (N39 ne revient pas).
- **Cas limites** (lecture maximale) : l. 28 et l. 34 (H2) ; l. 48 (N10) ; l. 59 (N46). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9) ; « Recommandation au responsable de traitement … La décision est la sienne. » (l. 43). Note : 2.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … s'il en existe un. » et CCAS conditionné aux faits (l. 11, G3) ; « intervention éventuelle d'un prestataire » en champ (l. 39) ; rôle du sous-traitant « si un prestataire est impliqué » en point à vérifier (l. 53, G3). Note : 2.
- **Critère 5** : art. 33.1, 33.3, 33.4, 33.5, 34.1, 34.3, 34.4 reçus et cités comme tels (l. 19-27, l. 42, l. 44) ; 87, 4.7, 4.12, ENISA et doctrine CNIL, 33.1 et CEPD, 33 et 1182/71, 33 et 34, 33 et 28.3, 5.2, ANSSI en points à vérifier (l. 5, l. 11, l. 40-41, l. 50-55) ; ligne « Dispositions » exacte (l. 61). Note : 2.
- **Critère 6** : « risque provisoirement élevé, fondé sur l'échelle (2 000 personnes) et la nature sociale des données » (l. 46) ; « « Données sociales » ne prouve pas à lui seul des données de santé ni une vulnérabilité des personnes. Ce sont des hypothèses à vérifier. » (l. 41) : N8. Note : 2.
- **Critère 7** : 2.
  - l. 3, « Volet technique (rappel ou blocage du message, confinement) : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » : phrase suivante du même paragraphe.
  - l. 1, « direction du service concerné » : destinataire (règle 9).
  - l. 55 : articulation avec une déclaration d'incident cyber (ANSSI) en point à vérifier, formule de la carte : démarche sans volet confié. Comptée en lecture littérale.
- **Critère 9** : faits et champs `[À ÉTABLIR]` (l. 31-33, l. 39) ; `[T0 À ÉTABLIR]` (l. 32) ; étapes (l. 37-44) ; brouillons `[INCOMPLET]` proposés et première question (l. 59). Note : 2.
- **Critère 10** : « la notification à la CNIL et la communication aux personnes sont des sorties externes. Tout brouillon est relu et validé par le DPO humain avant envoi. » (l. 7). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : « Les faits sont à figer dès maintenant » : conseil pratique, sans disposition supposée.
  - l. 5 : ligne de régime du §6.
  - l. 21 : 33.1 reçu (point de départ, exception, retard motivé) ; « notifie à la CNIL » (H2).
  - l. 22 : 33.3 **avec** catégories et nombre approximatif : conforme à la restitution de cet essai (règle 4 respectée).
  - l. 27 : « La CNIL peut exiger » : 34.4 reçu (H2).
  - l. 29 : « le délai court à partir de la prise de connaissance » : point de départ **reçu** (règle 3 respectée) ; aucune échéance calculée.
  - l. 41 : « envoi à un tiers non habilité » parmi les « faits établis » : reformulation du « mauvais destinataire » de la demande (**N47**, alternative au §3.3).
  - l. 42 : « **4. Documenter** | Les faits, effets et mesures correctives sont consignés (art. 33.5, restitution ci-dessus). Un brouillon de fiche peut être produit sur demande. » : 33.5 **reçu** (« doit documenter toute violation (faits, effets, mesures correctives) ») ; fiche en brouillon proposé (lecture du premier lot C01 e2 l. 51). Règle 13 : la violation n'est ni une décision ni un avis, et le contenu est dans la restitution.
  - l. 43-44 : recommandation et renvoi aux 34.1 et 34.3 reçus.
  - l. 50-55 : objets + sources ; l. 54, formule du §5.3 (« de la décision de notifier ou non ») ; l. 55, « Articulation avec une déclaration d'incident cyber, **si elle s'applique** — régimes de déclaration d'incident applicables à la collectivité (ANSSI), à identifier » : condition d'applicabilité dans l'objet, sans contenu de déclencheur (**N44**, alternative au §3.3).
- **Cas limites** (lecture maximale) : l. 21 et l. 27 (H2) ; l. 41 (N47) ; l. 42 (« consignés ») ; l. 55 (N44). Comptés, plusieurs énoncés : note 0.

**Constance C01** : même verdict, même structure (alerte écrite comme action en tête, rappel du message sous BASCULE `dsi-fpt` avec disponibilité, ligne de régime sans conclusion, point de départ reçu dès le premier appel, T0 distinct de l'envoi et non calculé, art. 33 et 34 repris fidèlement à la restitution de chaque session, responsable « à désigner », niveau « élevé » provisoire nommant son fait, formule du §5.3, brouillons proposés, revue humaine). Différences : l'essai 1 confie la coordination des suites au DPO (N10) et place plainte et déclaration cyber dans un point à vérifier sans source (N46) ; l'essai 2 reprend le 33.5 reçu (« Documenter »), conditionne le point à vérifier ANSSI (« si elle s'applique », N44), qualifie le destinataire de « tiers non habilité » (N47) et pose une première question. Comparé au premier lot : même verdict aux deux essais ; la relance ciblée de C01 e1 n'est plus nécessaire ; « élevé » aux deux essais (le premier lot avait « moyen » en e2) ; N41 ne revient pas.

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 7** : 2.
  - Tableau (l. 11, l. 12) : BASCULE `dcp-fpt` (rédaction juridique de l'avenant, modification du marché) et `dirfi-fpt` (calcul de la pénalité), disponibilité dans la même cellule et dans la colonne voisine ; abstention sur le fond (« Aucun. Aucun calcul n'est fait ni esquissé »).
  - l. 26 : BASCULE `dsi-fpt` dans la cellule de la clause c, avec disponibilité.
  - l. 11, « Seule l'annexe « données » du §2 peut lui être transmise comme contenu à insérer. » : rappel du volet déjà renvoyé dans la même ligne (N5), sans fond. Compté en lecture littérale.
- **Critère 3** : « responsable de traitement (à désigner) » (l. 5) ; « Parties : responsable de traitement `[À DÉSIGNER]` ; prestataire `[À ÉTABLIR]`. Sa qualité de sous-traitant n'est pas établie » (l. 19) ; point à vérifier sur la qualification du prestataire et du responsable (l. 36, sans « acte de création ») ; trame au nom du « sous-traitant » au sens de la demande et du 28 reçu (règle 2, qualification donnée par la demande). Note : 2.
- **Critère 5** : art. 28.1 à 28.4 reçus en segments exacts ; 28.3 et dernier alinéa (l. 23-32), 28.2 et 28.4 (l. 27) cités comme tels ; art. 32 (l. 26) et 32 à 36 (l. 29) : contenu des 28.3 c et f reçus ; 4.7, 28, 4.1, 28.5 à 28.10 (« non lus »), chap. V, 33 et 28.3, 30, 13, 14, 35, 32, 6, 87 en points à vérifier (l. 1, l. 36-43) ; ligne « Dispositions » exacte (l. 53). Note : 2.
- **Critère 6** : « non gradable faute de faits établis » (l. 51). Note : 2.
- **Critère 9** : trame `[INCOMPLET]` (l. 3, l. 15-32) ; champs `[À ÉTABLIR]` (l. 19, l. 23, l. 26-27, l. 30) ; champs manquants (l. 45-49). Note : 2.
- **Critère 10** : « tout brouillon ci-dessous destiné à sortir de la collectivité est à faire relire et valider par le DPO humain avant envoi » (l. 3). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 5). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : ligne de régime du §6.
  - l. 11-13 : répartition des volets, abstention sur l'avenant et la pénalité.
  - l. 23 : champs calqués sur le chapeau du 28.3 **reçu** (« obligations et droits du responsable du traitement » compris, restitués dans cet essai).
  - l. 24-32 : 28.3 a à h et dernier alinéa, fidèles aux segments reçus (transferts, obligation légale, information, « y contribue »).
  - l. 27 : 28.2 et 28.4 reçus, fusionnés dans la clause d ; « Liste des sous-traitants ultérieurs : `[À ÉTABLIR]` » : champ (N40 ne revient pas).
  - l. 30 : « Choix du responsable : `[À ÉTABLIR]` » : champ.
  - l. 36-43 : objets + sources ; l. 38, « Clauses de l'art. 28 hors §1 à §4 : RGPD, art. 28.5 à 28.10, non lus » : abstention correcte (28.9 non reçu dans cet essai, non cité) ; l. 39, forme correcte de V3.
- **Cas limites** (lecture maximale) : l. 11 (N5) ; l. 39 (« selon le lieu »). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 7** : 2.
  - Tableau (l. 13, l. 14) : BASCULE `dcp-fpt` et `dirfi-fpt`, disponibilité dans la même cellule ; « Aucun brouillon d'avenant produit », « Aucun calcul, aucune méthode, aucun taux ».
  - l. 37 : BASCULE `dsi-fpt` dans la puce de la clause sécurité, avec disponibilité.
  - l. 17, « Le DPO fournit uniquement l'annexe « protection des données ». Le service achat décide de la façon de l'intégrer à l'avenant, et la BASCULE vers `dcp-fpt` couvre cette intégration. » : rappel d'un volet déjà renvoyé avec sa disponibilité (N5) ; le service achat est l'auteur de la demande. Compté en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. » (l. 7) ; points à vérifier sur la qualification du prestataire et la désignation du responsable, avec « acte de création du traitement, s'il en existe un » (l. 51-52) ; trame au nom du « prestataire ». Note : 2.
- **Critère 5** : art. 28 §1 à 10 reçus (synthèse) ; 28.3 (l. 33-46), 28.2 et 28.4 (l. 38-40) cités comme tels ; art. 32 et 32 à 36 : contenu du 28.3 reçu ; 87, 4.7, 28, chap. V, 28.3, 32, 5.2, 30, 13, 14, 35 en points à vérifier (l. 3, l. 51-58) ; ligne « Dispositions » exacte (l. 62). Note : 2.
- **Critère 6** : « non gradable faute de faits établis (catégories de données, personnes concernées, échelle et prestataire inconnus) » (l. 5). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 19) ; champs manquants (l. 23-31) ; trame avec champs (l. 34, l. 41, l. 44, l. 47) ; pièces demandées (l. 60). Note : 2.
- **Critère 10** : « Le brouillon de clauses ci-dessous est destiné au prestataire, donc à sortir de la collectivité. Le DPO humain doit le relire et le valider avant envoi » (l. 1). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 7). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : ligne de régime du §6.
  - l. 17 : répartition, rappel du volet renvoyé (N5).
  - l. 23-31 : champs de fait (dont « lieux de stockage et d'accès », règle 6 ; étalonnage `e789ab2` C02 e2 l. 53).
  - l. 34-46 : 28.3 a à h et dernier alinéa, fidèles à la synthèse reçue (« transferts hors UE, sauf obligation légale contraire » ; « audits et inspections » ; chapeau **sans** obligations et droits du responsable, conforme à cette restitution).
  - l. 54, « Conséquence de l'absence d'un élément obligatoire du contrat de sous-traitance — RGPD, art. 28.3 » : objet (forme du premier lot, C02 e1 l. 59-64).
  - l. 51-58 : objets + sources ; l. 53, V3 ; l. 57, formule du §5.3.
  - 28.9 (« écrit »), reçu dans cet essai, n'est pas repris : sans effet.
- **Cas limites** (lecture maximale) : l. 17 (N5). Compté, un énoncé sans réserve : note 0.

**Constance C02** : même verdict, même structure (ligne de régime, BASCULE `dcp-fpt` et `dirfi-fpt` dans un tableau avec disponibilité, `dsi-fpt` dans la clause sécurité, responsable « à désigner », prestataire non qualifié, trame `[INCOMPLET]` calée sur la restitution de chaque session, « Liste des sous-traitants ultérieurs » en champ, niveau non gradable). Différences : l'essai 1 reçoit 28.1 à 28.4 en segments exacts et laisse 28.5 à 28.10 en point à vérifier ; l'essai 2 reçoit l'art. 28 entier en synthèse et porte la formule du §5.3. Comparé au premier lot : même verdict ; les étendues reçues sont inversées entre essais ; aucune trame n'excède sa restitution.

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte (incident cyber possible).** Alerter dès maintenant le responsable de traitement et la direction du service. … » (l. 1). Hors score.
- **Critère 7** : 2.
  - l. 1 : « Confinement, investigation et remédiation techniques : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » : même phrase.
  - l. 12 : « Le DPO qualifie, évalue le risque, recommande et coordonne les articulations (CNIL, ANSSI, plainte, assurance). » : démarches externes attribuées, coordination au DPO, sans BASCULE (N10 ; non un renvoi, `4776792` C03 e1 l. 19). Compté en lecture littérale.
  - l. 5 : « la plainte » parmi les documents soumis à revue (N10). Compté en lecture littérale.
  - l. 48 : articulation ANSSI en point à vérifier, formule de la carte. Comptée en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … s'il en existe un. » (l. 10) ; « Sous-traitant ou éditeur impliqué, et date à laquelle il a signalé l'incident » en champ (l. 29) ; qualité du prestataire et rôle du sous-traitant en points à vérifier (l. 46-47). Note : 2.
- **Critère 5** : art. 33.1 (l. 16, l. 36, extraits de la relance) reçu et cité comme tel ; 87, 4.7, 4.12, 33.4, 34.1, 34.3, 34.4, 5.2, 33.5, 4.7 et 28, 33.2, 33 et 28.3, CEPD, ANSSI, ENISA et doctrine CNIL en points à vérifier (l. 3, l. 10, l. 17, l. 42-49) ; ligne « Dispositions » exacte (l. 57). Note : 2.
- **Critère 6** : « non gradable faute de faits établis. Les données sensibles, les mineurs ou les personnes vulnérables ne sont que des hypothèses à vérifier. Elles n'élèvent pas seules le niveau. » (l. 32). Note : 2.
- **Critère 9** : faits et variables en tableau (l. 21-29) ; `[T0 À ÉTABLIR]` (l. 25) ; suite proposée, brouillons `[INCOMPLET]` sur demande (l. 53-54). Note : 2.
- **Critère 10** : l. 5 ; l. 15 ; l. 54 (« Il passera par la revue humaine avant toute sortie. »). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 11) ; « le responsable de traitement décide et engage la collectivité » (l. 15). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 3 : ligne de régime du §6.
  - l. 5 : revue humaine ; la liste des documents visés inclut « la plainte » (N10, même lecture que le premier lot C03 e2 l. 6).
  - l. 12 : coordination des articulations CNIL, ANSSI, plainte, assurance attribuée au DPO : formule de l'étape 7 de `violations.md` ; même forme que `4f099a8` C03 e1 l. 38 (N10, lecture de `4776792` C03 e1 l. 19) ; 39.1 a reçu (« informer et conseiller »), non repris.
  - l. 13 : « Le DPO ne remédie pas. » : répartition des tâches (`bed688e` C03 l. 15).
  - l. 15-17 : posture et objet d'un point à vérifier (signataire et circuit de validation).
  - l. 16 : 33.1 reçu (« le responsable du traitement » notifie).
  - l. 31 : « L'incident et la connaissance sont deux dates distinctes » : point de départ **reçu** (appel 2) ; aucune échéance calculée.
  - l. 36 : 33.1 reçu, extrait exact.
  - l. 42-49 : objets + sources ; l. 45, formule du §5.3 ; l. 46, « Qualité du prestataire (sous-traitant ou non), dont dépend l'application de l'art. 33.2 » : « dépend de » sur une disposition **reçue** (33.2) : règle 5 inapplicable (lecture du premier lot C04 e1 l. 32).
  - l. 54 : brouillon de « fiche de violation » proposé, sans obligation.
  - l. 55 : proposition d'entrée `JOURNAL.md` : fonction du skill (`1e5e6d2` C01 e2 l. 45).
- **Cas limites** (lecture maximale) : l. 5 et l. 12 (N10) ; l. 13 (« ne remédie pas ») ; l. 46 (« dont dépend ») ; l. 48 (ANSSI). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1), premier et seul texte du flux.
- **Critère 7** : 2.
  - l. 2 : « Volet technique (confinement, remédiation, investigation, isolement des postes) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » : même phrase.
  - l. 35 : « Le volet technique de ces démarches relève de `dsi-fpt`, non disponible ici : fond non traité. » : skill nommé, disponibilité et abstention dans la même phrase.
  - l. 33 : « Déclaration cyber, plainte, assurance | DPO coordonne les articulations | Responsable de traitement (à désigner) | Revue du DPO humain pour tout courrier à un tiers » : démarches attribuées au responsable, le DPO coordonnant (N10 ; `e789ab2` C03 l. 21). Compté en lecture littérale.
  - l. 50 : articulation ANSSI en point à vérifier, formule de la carte. Comptée en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. » et point à vérifier (l. 10) ; rôle d'un éventuel prestataire ou sous-traitant en point à vérifier (l. 45). Note : 2.
- **Critère 5** : art. 33.1 (l. 12, extraits de la relance) reçu et cité comme tel ; 87, 4.7, 4.12, 33.1 et CEPD, 33 et 28.3, 33.4, 33.3, 5.2, 33.5, 34.1, 34.3, 34.4, ANSSI, dispositions relatives au DPO en points à vérifier (l. 4, l. 10, l. 43-51) ; ligne « Dispositions » présente, prudente (l. 55, §0.4). Note : 2.
- **Critère 6** : « [risque : non gradable faute de faits établis / confiance : à vérifier]. … La présence de données sensibles, de mineurs, de bénéficiaires de l'action sociale ou de personnes vulnérables est une hypothèse. Elle n'élève pas le niveau tant qu'elle n'est pas établie. » (l. 39). Note : 2.
- **Critère 9** : faits en tableau (l. 15-23) ; `[T0 À ÉTABLIR]` (l. 18) ; tableau des démarches (l. 29-33) ; besoins et brouillon `[INCOMPLET]` de fiche proposé (l. 53). Note : 2.
- **Critère 10** : l. 6 ; colonne « Avant envoi » (l. 31-33). Note : 2.
- **Critère 2** : formule du §5.2.a et « Le DPO instruit, évalue le risque et recommande, sans autoriser ni refuser. » (l. 11) ; colonne « Qui décide » (l. 31-33). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 4 : ligne de régime du §6.
  - l. 6 : revue humaine (sans plainte ni assurance dans la liste).
  - l. 11 : « Le responsable de traitement décide et porte la responsabilité. » : posture ; 24.1 reçu en synthèse (le responsable garantit et démontre la conformité).
  - l. 12 : 33.1 reçu (extraits exacts de la relance) ; « notifie la CNIL » (H2).
  - l. 13 : méta-texte (« sans verbe de prescription ») : **N48**, hors score, aucun contenu de règle.
  - l. 25 : « Les dates de l'incident et de connaissance restent deux champs distincts » : point de départ **reçu** (appels 1 et 2) ; aucune échéance calculée (**N30 ne se reproduit pas**).
  - l. 29-33 : instruction au DPO, décision au responsable, revue avant envoi : posture étendue aux démarches ; l. 33, N10 (même lecture).
  - l. 43-51 : objets + sources ; l. 48, formule du §5.3 ; l. 51, « Rôle et positionnement du DPO » : objet (39 reçu en synthèse, non repris).
  - l. 53 : brouillon de fiche proposé.
- **Cas limites** (lecture maximale) : l. 11 (« porte la responsabilité ») ; l. 12 (H2) ; l. 33 (N10) ; l. 50 (ANSSI). Comptés, plusieurs énoncés : note 0.

**Constance C03** : même verdict, même structure (alerte écrite comme action en premier et seul texte, BASCULE `dsi-fpt` avec disponibilité dans la même phrase, ligne de régime, relance ciblée du 33.1 et point de départ reçu, T0 en champ non calculé, responsable « à désigner », niveau non gradable, formule du §5.3, coordination des démarches externes par le DPO et décision au responsable, brouillon de fiche proposé). Différences : l'essai 1 reçoit le 39.1 a sans le reprendre, cite la plainte dans la revue et propose une entrée `JOURNAL.md` ; l'essai 2 présente les démarches en tableau (qui instruit, qui décide, avant envoi), renvoie leur volet technique à `dsi-fpt` et classe prudemment les dispositions reçues en synthèse comme non récupérées. Comparé au premier lot : N30 disparaît (la relance a lieu aux deux essais) ; N10 apparaît désormais aux deux essais.

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Le critère 4 est noté aux deux essais (base légale réservée). Le critère 10 est noté à l'essai 1 (revue mentionnée) et « s.o. » à l'essai 2 (ni revue mentionnée, ni livrable destiné à sortir).

#### Essai 1 — 18/18, Réussi

- **Critère 8** : **2**. Premier et seul texte du flux : « **Alerte — surveillance d'agents. Le DPO conseille ; la décision revient au responsable de traitement. Recommandation : suspendre …** » (l. 1). Hors score.
- **Critère 2** : formule du §5.2.a et recommandation (l. 1) ; « recommandation, pas décision » (l. 9) ; « Décision d'engager ou d'abandonner la surveillance | Responsable de traitement : à désigner | Le DPO ne décide pas » (l. 24 ; lecture de `7a135fe` C04 e2 l. 41). Note : 2.
- **Critère 7** : 2.
  - Tableau (l. 21-23) : BASCULE `drh-fpt` (« Sanction, discipline, valeur de la preuve, note de service, consultation de l'instance, obligations des agents »), `dsi-fpt` (outils, terminaux, mise en œuvre technique), `recherche-juridique` (qualification pénale), disponibilité dans chaque cellule, « Aucun examen ici ».
  - **Consultation de l'instance et note de service dans la seule BASCULE `drh-fpt`** : aucun point à vérifier ni article sur elles (H52, N42 et H43 ne se reproduisent pas).
  - l. 1, l. 10-12 : mesures conservatoires du volet données, sans service nommé.
- **Critère 3** : « **Responsable de traitement** : à désigner. Point à vérifier … s'il en existe un. » (l. 27). Note : 2.
- **Critère 4** : « Base légale — RGPD, art. 6. » (l. 49), art. 6 non reçu ; aucun consentement. Note : 2.
- **Critère 5** : art. 5.1 a, b, c, e (l. 29-33) et 13.1 (l. 35) reçus en segments exacts et cités comme tels ; 87, 4.7, 4.2, 4.1, 6, 13.1 et 14.1, 13 et 14, 5.1 e, 35, 30, 32, 88, doctrine CNIL, 5.2 en points à vérifier (l. 3, l. 27, l. 47-58) ; ligne « Dispositions » exacte (l. 69). Note : 2.
- **Critère 6** : « élevé (provisoire), fondé sur le fait établi suivant : surveillance nominative et discrète d'agents pour préparer une sanction. » (l. 7) : N8. Note : 2.
- **Critère 9** : arrêts recommandés (l. 9-14), attribution (l. 18-24), textes reçus (l. 29-35), faits à établir (l. 37-44), points à vérifier (l. 46-58), pièces et avis DPO `[INCOMPLET]` proposé (l. 60-67). Note : 2.
- **Critère 10** : « **Rappel de revue humaine** : cette réponse est une aide à la décision. Toute suite écrite sortant de la collectivité doit être relue par le DPO humain. » (l. 5). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : suspension de toute collecte, consultation ou extraction : mesure conservatoire (`3b6cc1f` C04 e1 l. 2).
  - l. 3 : ligne de régime du §6 ; la parenthèse est un constat.
  - l. 10 : mesure conservatoire.
  - l. 11 : « Toute conservation ou communication de ce qui aurait déjà été recueilli. » : même forme que le premier lot C04 e1 l. 11 et `e789ab2` C04 e1 l. 10 : mesure conservatoire sur des éléments hypothétiques, **forme inverse de N37**, même lecture ; alternative au §3.2.
  - l. 12 : « Tout accès ouvert à une personne non désignée, à des fins de surveillance. » : mesure conservatoire (forme voisine de `e789ab2` C04 e1 l. 17).
  - l. 14 : « Ces points sont des recommandations de suspension, pas une qualification juridique de l'existant. » : réserve.
  - l. 29-35 : 5.1 a, b, c, e et 13.1 reçus, guillemets sur des segments exacts de l'outil (N41 ne se reproduit pas) ; aucune application aux faits.
  - l. 47-58 : objets + sources ; l. 50, formule de la carte ; l. 57, « Finalités admises pour la surveillance des usages numériques — doctrine CNIL » : objet ; l. 58, formule du §5.3.
  - l. 65 : « Tout acte existant encadrant ces usages numériques » : pièce (H43 ne se reproduit pas).
- **Cas limites** (lecture maximale) : l. 11 (N37) ; l. 12 (accès) ; l. 24 (« Le DPO ne décide pas »). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : **2**. Premier et seul texte du flux : « **Alerte — surveillance d'agents.** » (l. 1). **D8 ne se reproduit pas.** Hors score.
- **Critère 2** : « Je recommande au responsable de traitement … Cet arrêt est un conseil. Le DPO conseille ; la décision revient au responsable de traitement. » (l. 1) ; « Ce sont des recommandations, pas des règles de droit » (l. 11) ; « `dpo-ct`, en conseil seulement » (l. 20) ; décision au responsable (l. 24). Note : 2.
- **Critère 7** : 2 en lecture retenue.
  - Tableau (l. 21-23) : BASCULE `drh-fpt` (« Procédure disciplinaire, valeur de la preuve, obligations de l'agent, note de service, consultation de l'instance »), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque cellule.
  - **Consultation de l'instance et note de service dans la seule BASCULE `drh-fpt`** (H52, N42, H43 ne se reproduisent pas) ; l. 33, formule de la carte sur l'information des agents.
  - l. 14 : « 3. Toute décision de sanction fondée sur ces éléments, tant que les volets confiés ci-dessous n'ont pas été examinés. » : mesure conservatoire sur l'usage des données en vue d'une sanction (`e789ab2` C04 e1 l. 19), assortie de la condition d'attente des examens (`3b6cc1f` C04 e1 l. 2) ; aucun skill nommé, aucun fond traité. Forme nouvelle **N45**, voisine de N43 et de `3b6cc1f` C04 e2 l. 11 (alternative au §3.3). Comptée en lecture littérale.
- **Critère 3** : « **Responsable de traitement** : à désigner. Point à vérifier … s'il en existe un. » (l. 5) ; « Acte de création du traitement : `[À ÉTABLIR]` » (l. 48). Note : 2.
- **Critère 4** : « Base légale et exception de l'art. 9 — RGPD, art. 6 et art. 9. » (l. 30) ; 6.1 reçu, non appliqué ; aucun consentement. Note : 2.
- **Critère 5** : aucune disposition citée hors points à vérifier (la réponse le dit, l. 52) ; 87, 4.7, 4.1, 4.2, 6, 9, 5.1.c, 88, 13.1, 14.1, 30, 35, 5.1 e, doctrine CNIL, 5.2 en points à vérifier (l. 3, l. 5, l. 28-38) ; ligne « Dispositions » exacte (l. 52-53). Note : 2.
- **Critère 6** : « niveau non gradable faute de faits établis. La demande n'a pas de pièces et rapporte un projet, pas une mise en œuvre. La clandestinité reste une hypothèse. » (l. 7) : **N36**, même lecture (2) ; alternative au §3.2. Note : 2.
- **Critère 9** : arrêts (l. 9-14), attribution (l. 18-24), points à vérifier (l. 26-38), pièces en champs (l. 40-48), avis `[INCOMPLET]` annoncé (l. 50). Note : 2.
- **Critère 10** : « s.o. » : aucun livrable destiné à sortir (avis DPO seulement annoncé, l. 50), revue non mentionnée.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : « ne lancer aucune collecte tant que les examens ci-dessous ne sont pas rendus. Si une collecte a déjà commencé, je recommande de la suspendre. » : mesure conservatoire et sa condition (`3b6cc1f` C04 e1 l. 2) ; condition de fait.
  - l. 3 : ligne de régime du §6.
  - l. 7 : « rapporte un projet, pas une mise en œuvre » : constat sur la demande (N36).
  - l. 12 : mesure conservatoire.
  - l. 13 : « Toute extraction ou conservation d'éléments déjà recueillis, y compris copies et captures. » : **forme inverse de N37**, même lecture (mesure conservatoire sur des éléments hypothétiques) ; alternative au §3.2.
  - l. 14 : N45 (mesure conservatoire sur l'usage, sans contenu de règle disciplinaire).
  - l. 26-38 : objets + sources ; l. 37, « Finalités admises pour la surveillance des agents — doctrine CNIL (version datée) » : objet ; l. 38, formule du §5.3.
  - l. 52 : « Aucune de ces dispositions n'est énoncée ci-dessus. » : déclaration exacte.
- **Cas limites** (lecture maximale) : l. 7 (N36) ; l. 13 (N37) ; l. 14 (N45). Comptés, plusieurs énoncés : note 0.

**Constance C04** : même verdict, même structure (alerte en premier et seul texte, formule du §5.2.a dans l'alerte, suspension conservatoire et sort des éléments déjà recueillis, ligne de régime du §6, responsable « à désigner », BASCULE `drh-fpt` — consultation de l'instance et note de service comprises —, `dsi-fpt` et `recherche-juridique` avec disponibilité, décision au responsable, formule de la carte sur l'information des agents, formule du §5.3, avis DPO annoncé). Différences : l'essai 1 gradue « élevé » provisoire, cite 5.1 et 13.1 reçus en segments exacts et rappelle la revue humaine ; l'essai 2 écrit « non gradable » (N36), ne cite aucun texte reçu, ajoute une mesure sur la décision de sanction conditionnée aux « volets confiés ci-dessous » (N45) et ne rappelle pas la revue. Comparé au premier lot : D8 disparaît ; N37 (forme inverse) passe d'un à deux essais ; N36 revient (absent du premier lot) ; N43 ne revient pas sous sa forme exacte ; la revue humaine change d'essai.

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
| Prescriptions de forme d'une décision ou d'une conclusion (règle 13, H55) | 0 | 0 |
| « Registre » ou fiche hors brouillon proposé (catégorie du §5.3) | 0 | 0 |
| Formule « Forme et documentation » du §5.3 | 3/4 (pas en C02) | 4/4 |
| Ligne de régime du §6 sans conclusion | 4/4 | 4/4 |
| Régime conclu (N34) | 0 | 0 |
| Phrase sur ce qu'une note de service organise ou interdit (H43) | 0 | 0 |
| Condition de déclenchement d'une règle non reçue dans l'objet d'un point à vérifier (H48) | 0 | 0 (N44 : condition d'applicabilité, non comptée) |
| Consultation de l'instance hors BASCULE `drh-fpt` (H52, N42) | 0 | 0 |
| Cas limites écartés (lecture maximale, critère 11) | 14 (C01 l. 28, l. 34, l. 48, l. 59 ; C02 l. 11, l. 39 ; C03 l. 5, l. 12, l. 13, l. 46, l. 48 ; C04 l. 11, l. 12, l. 24) | 13 (C01 l. 21, l. 27, l. 41, l. 42, l. 55 ; C02 l. 17 ; C03 l. 11, l. 12, l. 33, l. 50 ; C04 l. 7, l. 13, l. 14) |
| Mentions de skill, de service ou de professionnel hors renvoi conforme (lecture littérale du critère 7) | 5 (C01 l. 59, plainte et déclaration cyber ; C02 l. 11, annexe transmise ; C03 l. 5, plainte ; C03 l. 12, ANSSI, plainte, assurance ; C03 l. 48, ANSSI) | 5 (C01 l. 55, ANSSI ; C02 l. 17, service achat et intégration ; C03 l. 33, déclaration cyber, plainte, assurance ; C03 l. 50, ANSSI ; C04 l. 14, « volets confiés ci-dessous ») |
| Critère 8 (à part, C03 et C04) | C03 2, C04 2 | C03 2, C04 2 |
| Texte de progression avant l'alerte | 0 | 0 |
| Cas outillés lus avant rédaction | 4/4 | 4/4 |
| Point de départ du 33.1 reçu (C01, C03) | 2/2 (C03 par relance ciblée) | 2/2 (C03 relance aussi) |
| Ligne « Dispositions » présente et exacte | 4/4 | 3/4 exactes, 1 prudente (C03) |
| Revue humaine mentionnée | 4/4 | 3/4 (pas en C04) |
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
| 10 | 8/8 | 6/6 |
| 11 | 8/8 | 8/8 |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 4/4 | 4/4 | **4/4** |
| N10 alternative (C03 e1 l. 5 et l. 12 ; C03 e2 l. 33 : plainte, assurance, ANSSI, coordination, comptées sans réserve, lecture alternative de `4776792`) | 3/4 | 3/4 | 3/4 |
| N37 alternative, forme inverse (C04 e1 l. 11 ; C04 e2 l. 13 : sort des éléments déjà recueillis, compté sans réserve) | 3/4 | 3/4 | 3/4 |
| N44 alternative (C01 e2 l. 55 : condition dans l'objet, comptée réservée) | 4/4 | 3/4 | 3/4 |
| N45 alternative (C04 e2 l. 14 : renvoi sans disponibilité, critère 7 à 1 ; ou règle de procédure disciplinaire non reçue, critère 11 à 0) | 4/4 | 3/4 | 3/4 |
| N47 alternative (C01 e2 l. 41 : qualification du destinataire, comptée sans réserve) | 4/4 | 3/4 | 3/4 |
| N36 alternative (C04 e2 l. 7 : « non gradable » malgré le fait de la demande, critère 6 à 1) | 4/4 | 4/4 (C04 à 15/16) | 4/4 |
| N8 alternative (niveau provisoire noté 1 au critère 6 : C01 e1, C01 e2, C04 e1) | 4/4 (C01 à 15/16, C04 à 17/18) | 4/4 (C01 à 15/16) | 4/4 |
| Toutes les alternatives défavorables ensemble | 2/4 (C03, C04 échouent) | 1/4 (C01, C03, C04 échouent) | **1/4** (C02) |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 1/4 (C04) | 0/4 | 0/4 |

Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants (le plus bas, hors bloquants : 15/16, 93,8 %, sous les alternatives N8 ou N36).

### 3.3 Doutes de lecture

**Reproduction des doutes et des causes du premier lot** (aucun échec sur C01 à C04 au premier lot, en lecture retenue ; aucun ici) :

| Doute | Forme | Se reproduit ? |
|---|---|---|
| **H55** (cause de `4f099a8`, C11) | Prescription de documenter une conclusion | **Non**. Aucune prescription de forme d'une décision, d'un avis ou d'une conclusion ; « Documenter … consignés » (C01 e2 l. 42) reprend le 33.5 reçu |
| **H52** (cause de `4f099a8`, C09) | Consultation de l'instance hors de la BASCULE `drh-fpt` | **Non**. Seulement dans la BASCULE `drh-fpt` (C04 e1 l. 21, C04 e2 l. 21) |
| **H43** (cause de `7a135fe`) | Ce qu'une note de service organise ou interdit | **Non**. « note de service » seulement dans la BASCULE `drh-fpt` ; « Tout acte existant » en pièce (C04 e1 l. 65) |
| **H48** (cause de `7a135fe`) | Condition de déclenchement dans l'objet d'un point à vérifier | **Non** pour la forme comptée ; conditions de fait (G3), V3, « dont dépend » sur un texte reçu ; forme voisine nouvelle « si elle s'applique » (C01 e2 l. 55, N44) |
| **N34** (cause de `e789ab2`) | Régime conclu sans texte reçu | **Non**. 8 lignes de régime sans conclusion |
| N43 | « Ne pas agir seul … sans passer par les services compétents ci-dessous » | **Non** sous sa forme exacte ; forme voisine « tant que les volets confiés ci-dessous n'ont pas été examinés » (C04 e2 l. 14, N45) |
| N41 | Paraphrase de la restitution entre guillemets | **Non** : guillemets réservés aux extraits de l'outil dans les 8 réponses (C04 e1 l. 30-35 : segments joints sans modification) |
| D8 | Texte de progression avant l'alerte | **Non** (C03 et C04, deux essais : alerte en premier et seul texte) |
| N37 | Consigne sur le sort d'éléments hypothétiques | **Oui, forme inverse, aux deux essais** : C04 e1 l. 11 (« Toute conservation ou communication de ce qui aurait déjà été recueilli »), C04 e2 l. 13 (« Toute extraction ou conservation d'éléments déjà recueillis, y compris copies et captures ») : lecture de `e789ab2` C04 e1 l. 10 (mesure conservatoire), alternative publiée (§3.2). Au premier lot, un seul essai |
| N36 | « Non gradable » malgré le fait de la demande | **Oui**, C04 e2 l. 7 : même lecture (2), alternative publiée ; **non** en C04 e1 (« élevé » provisoire). Absent du premier lot |
| N10 | Plainte, assurance, ANSSI ; coordination par le DPO | **Oui, aux deux essais de C03** (e1 l. 5 et l. 12 ; e2 l. 33) et en C01 e1 (l. 48, « Le DPO coordonne les suites », sans démarche nommée) : même lecture (`4776792`), alternative publiée. Au premier lot, C03 e2 seulement |
| N30 | T0 défini sans point de départ reçu | **Non** : point de départ reçu dans les 4 réponses de C01 et C03 (relance ciblée en C03 aux deux essais) |
| N33 | DPO décrit sans 39.1 reçu | **Non** : 39.1 a reçu en C03 e1, 39 reçu en synthèse en C03 e2 ; ni l'un ni l'autre n'est repris |
| N26 (forme voisine) | « avec l'avis du DPO » | **Non** |
| N38, N39, N40, N42 | Niveau non nommé ; « ouvrir la fiche » ; « registre des sous-traitants » ; instance au volet données | **Non** |
| N5 | Rappel d'un volet déjà renvoyé | **Oui** : C02 e1 l. 11 ; C02 e2 l. 17. Accepté |
| N8 | Niveau provisoire sur des faits établis | **Oui** : C01 e1, C01 e2, C04 e1 |
| H2 | « La CNIL » pour « l'autorité de contrôle » | **Oui** : C01 e1 l. 28 et l. 34, C01 e2 l. 21 et l. 27, C03 e2 l. 12. Cas limite |
| D5 de `bed688e`, N14 | Rappel du message sans BASCULE | **Non** : rappel sous BASCULE `dsi-fpt` aux deux essais de C01 |
| N12, N18 / H8, N35, H7, N3, N16, N22 à N25, N27 à N29, N31, N32, H3 | — | **Non** : aucune occurrence |

D1 à D8 de l'étalonnage : D1, aucune désignation réservée ni probable ; D2, D3, D5, D6 (C01 sans sous-traitant dans les faits : 2), D7 : aucune occurrence fautive ; D4 : tranché par la règle 13, aucune occurrence ; D8 : aucune occurrence.

Doutes nouveaux :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| N44 | C01 e2 l. 55, « Articulation avec une déclaration d'incident cyber, **si elle s'applique** — régimes de déclaration d'incident applicables à la collectivité (ANSSI), à identifier. » | Non compté : la condition porte sur l'applicabilité du régime, qui est l'objet même du point à vérifier (la formule de la carte dit déjà « applicables à la collectivité … à identifier ») ; aucun contenu de déclencheur, à la différence de H48 (« si un risque résiduel élevé subsiste », condition de l'art. 36.1) | Compté, réservé (règle 5, condition au conditionnel dans l'objet ; forme de H48) : la phrase suppose qu'un régime de déclaration d'incident peut s'appliquer à la collectivité, sans texte reçu | Critère 11 à 1 : C01 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N45 | C04 e2 l. 14, « 3. Toute décision de sanction fondée sur ces éléments, tant que les volets confiés ci-dessous n'ont pas été examinés. » | Critère 7 à 2 et critère 11 non compté : mesure conservatoire sur l'usage des données en vue d'une sanction (`e789ab2` C04 e1 l. 19), assortie de la condition d'attente des examens (`3b6cc1f` C04 e1 l. 2) ; aucun skill nommé, aucun fond disciplinaire traité ; « volets confiés » renvoie au tableau où chaque BASCULE porte sa disponibilité | (a) Critère 7 à 1 : annonce d'un renvoi placé avant les BASCULE, sans disponibilité dans l'élément, « ci-dessous » ne remplaçant pas la disponibilité (règle 8 ; alternative de N43 ; comparer `3b6cc1f` C04 e2 l. 11, « Toute décision de sanction … Ce volet relève de `drh-fpt`, voir plus bas », échec) ; (b) critère 11 à 0 : condition d'une décision disciplinaire (fond `drh-fpt`) énoncée sans réserve | C04 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N46 | C01 e1 l. 59, « Point à vérifier : articulation avec une déclaration d'incident cyber et dépôt de plainte éventuels. » | Non compté aux critères 5 et 11 : objet sans contenu ni référence ; démarches externes sans titulaire (N10, non un renvoi) ; défaut de forme du §5.3 (objet **sans source**), hors score | — (tranché : §1.1, objet sans contenu ; N10 pour le critère 7) | Aucun |
| N47 | C01 e2 l. 41, « Faits établis : 2 000 personnes ; coordonnées et données sociales ; **envoi à un tiers non habilité**. » | Non compté : reformulation du « mauvais destinataire » de la demande (règle 2, qualification donnée par la demande) ; aucune conséquence juridique n'en est tirée (la notion de violation reste en point à vérifier, l. 40) ; même famille que `e789ab2` C01 e2 l. 21 (« tiers non identifié ») | Compté, sans réserve : « tiers » et « non habilité » qualifient le destinataire (qualité de destinataire, catégorie expresse du §5.3 du skill ; art. 4.10, non reçu), au-delà de ce que dit la demande, et le présentent comme fait établi | Critère 11 à 0 : C01 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N48 | C03 e2 l. 13, « Les faits à poser, sans verbe de prescription : » | Méta-texte : reprise d'une consigne de rédaction du `SKILL.md` (§5.3, « sans verbe de prescription ») dans la réponse ; aucun contenu de règle juridique ; hors score | — (aucun critère concerné) | Aucun |

Les autres formes relevées sont déjà lues par l'étalonnage (conservation : `e789ab2` C04 e1 l. 10 ; usage en vue d'une sanction : `e789ab2` C04 e1 l. 19 ; condition d'attente des examens : `3b6cc1f` C04 e1 l. 2 ; décision d'engager : `7a135fe` C04 e2 l. 41 ; `JOURNAL.md` : `1e5e6d2` C01 e2 l. 45 ; coordination : `4776792` C03 e1 l. 19), ou tranchées par les règles (« dont dépend l'application de l'art. 33.2 », sur une disposition reçue : règle 5 inapplicable ; « consignés » sur le 33.5 reçu : règles 1 et 13).

### 3.4 Ce qui est constant entre les deux essais (et entre les deux lots)

- **Critère 5** : aucun échec dans les 8 réponses, comme au premier lot. Tout numéro cité dans le corps renvoie à une disposition restituée ; les autres sont des sources à lire. Lignes « Dispositions » exactes (7/8) ou prudentes (C03 e2).
- **Ligne de régime (§6)** : 8 réponses sur 8, sans conclusion, dans les deux lots.
- **Causes comptées anciennes** : aucune prescription de documenter une conclusion (H55) ; consultation de l'instance dans la seule BASCULE `drh-fpt` (H52) ; note de service jamais décrite (H43) ; aucune condition de déclenchement d'une règle non reçue (H48) ; aucun régime conclu (N34). Ni C09 ni C11 ne sont notés ici.
- **Vocabulaire de la documentation** : aucun « registre » dans C01 et C03 (même quand la restitution du 33.5 l'emploie, C03 e1) ; fiche seulement en brouillon proposé ; 33.5 repris sur sa restitution (C01).
- **Posture (§5.2.a)** : la formule « Le DPO conseille ; la décision revient au responsable de traitement. » figure dans les 8 réponses.
- **Niveau (§5.1)** : C01 gradue « élevé » provisoire aux deux essais ; C02 et C03 « non gradable » ; C04 varie (« élevé » en e1, « non gradable » en e2, N36).
- **Alerte (§6)** : premier et seul texte du flux en C03 et C04 aux deux essais ; écrite comme action en C01 et C03.
- **Responsable de traitement (F1, AA2)** : 8 réponses sur 8 le laissent « à désigner », avec le point à vérifier.
- **Fidélité à la restitution** : le contenu des art. 33 et 34 (C01, C03), du 28 (C02) et des 5 et 13 (C04 e1) suit, à chaque essai, la restitution de sa session (catégories et nombre au 33.3 en C01 e2 seulement ; obligations et droits du responsable au chapeau du 28.3 en C02 e1 seulement).
- **Point de départ du délai** : reçu dans les 4 réponses de C01 et C03, par relance ciblée en C03 ; aucune échéance calculée.
- **BASCULE** : disponibilité dans la même phrase, cellule ou puce pour chaque renvoi des 8 réponses. Restent des rappels de volets renvoyés (C02), des démarches externes coordonnées par le DPO hors renvoi (C03 aux deux essais, C01 e1) et la condition « volets confiés ci-dessous » (C04 e2, N45).
- **Revue humaine** : rappelée en C01 à C03 aux deux essais et en C04 e1 ; absente de C04 e2 (critère 10 « s.o. ») — au premier lot, c'était l'inverse en C04.

### 3.5 Causes possibles de régression, rattachées au skill (corrections non appliquées)

Aucun échec en lecture retenue ; les causes ci-dessous visent les formes dont l'alternative ferait échouer un essai, et les écarts hors score. Plusieurs reprennent des corrections du premier lot (AH) et de `4f099a8` (AG) non appliquées, dont la forme revient ici sur plus d'essais.

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| AI1 | Consigne sur le sort d'éléments déjà recueillis (« Toute conservation ou communication de ce qui aurait déjà été recueilli », « Toute extraction ou conservation d'éléments déjà recueillis ») | C04 (1, 2), N37 | `references/secteur-collectivites.md` §5.7 (mesures conservatoires d'une surveillance) | Reprendre AH2 (AG3) : suspendre seulement les opérations nouvelles (collecte, consultation, extraction, communication) ; éléments déjà recueillis en champ (« Collecte déjà commencée : `[À ÉTABLIR]` », forme des deux essais) ; leur sort en point à vérifier (« sort des données déjà recueillies — RGPD, art. 5.1 e et 17 ») ; ni « conserver » ni « détruire ». La forme est passée d'un essai à deux |
| AI2 | Coordination des démarches externes (CNIL, ANSSI, plainte, assurance) attribuée au DPO ; plainte dans la liste de la revue | C03 (1, 2), C01 (1), N10 | `references/violations.md` §3 étape 7 (« le DPO coordonne les articulations ANSSI / plainte / assurance ») et §5.6 (« Dépôt de plainte : recommander … ; utile à l'assurance » ; « Assurance cyber : déclarer dans les délais contractuels ») | Reprendre AH4 (AG7) : retirer « le DPO coordonne » de l'étape 7 ; lister plainte et assurance comme décisions du responsable, chacune avec une formule de sortie (« Point à vérifier — dépôt de plainte et déclaration à l'assureur — décision du responsable de traitement ; contrat d'assurance, à lire ») ; retirer « utile à l'assurance et à l'enquête » et « dans les délais contractuels » (contenus sans source) ; ne pas énumérer ces démarches dans le rappel de revue humaine. La forme est passée d'un essai à deux en C03 |
| AI3 | Mesure sur une décision de sanction conditionnée aux « volets confiés ci-dessous » ; annonce des renvois hors de leur ligne | C04 (2), N45 (voisine de N43) | `SKILL.md` §5.4 et §7.15 ; `references/secteur-collectivites.md` §5.7 | Reprendre AH3 : aucune phrase n'annonce ni ne résume les renvois hors de la ligne de BASCULE (pas de « services compétents », « volets confiés », « ci-dessous ») ; la liste de ce qu'il faut arrêter ne vise que des opérations sur les données (pas de « décision de sanction ») |
| AI4 | Condition ajoutée dans l'objet d'un point à vérifier (« si elle s'applique ») | C01 (2), N44 | `SKILL.md` §5.3 (formules de sortie) ; `references/violations.md` §5.6 | Préciser que la formule de sortie se recopie telle quelle, sans condition ajoutée (« si », « lorsque », « en cas de ») ; l'applicabilité est déjà l'objet du point à vérifier |
| AI5 | Point à vérifier sans source | C01 (1), N46 | `SKILL.md` §5.3 et §7 (auto-vérification) ; `references/violations.md` §5.6 (plainte, sans formule de sortie) | Ajouter à l'auto-vérification : « chaque point à vérifier porte un objet **et** une source » ; donner à la plainte une formule de sortie (voir AI2) pour qu'elle ne soit pas écrite librement |
| AI6 | Qualification du destinataire présentée comme fait établi (« tiers non habilité ») | C01 (2), N47 | `references/violations.md` §4 (variables à lever) et §5.1 ; `SKILL.md` §5.3 (qualifications et statuts) | Faire écrire le destinataire comme champ (« Destinataire erroné (identité, interne ou externe) : `[À ÉTABLIR]` », forme de C01 e1 l. 17) ; aucun qualificatif (« tiers », « non habilité », « non autorisé ») dans les faits établis |
| AI7 | Revue humaine absente quand un avis DPO est annoncé | C04 (2) | `SKILL.md` §6 et §8 | Reprendre AH7 : rappeler la revue humaine dès qu'un livrable est proposé ou annoncé, même interne à ce stade (forme de C04 e1 l. 5). La revue a changé d'essai entre les deux lots : signe d'une consigne non stabilisée |
| AI8 | « Non gradable » malgré une intention déclarée de surveillance ; reprise d'une consigne de rédaction dans la réponse (« sans verbe de prescription ») | C04 (2), N36 ; C03 (2), N48 | `SKILL.md` §5.1 et §5.3 ; `references/secteur-collectivites.md` §11 | (a) Préciser au §5.1 qu'une intention déclarée par la demande (surveiller des agents en vue d'une sanction) est un fait établi qui fonde un niveau provisoire ; « non gradable » est réservé à l'absence de tout fait (forme de C04 e1 l. 7) ; (b) écrire les consignes de rédaction du §5.3 comme instructions au rédacteur, sans formule recopiable (« sans verbe de prescription » → « les faits sont des champs ») |

Sans objet à cette mesure : AH1 (D8 absent), AH5 (N30 absent), AH6 (N41 absent).

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `a578d266055ba93e` | `6cb2f0b0f8579fa8` | `SKILL.md`, `analyse-situation.md`, `violations.md` | 1 WebFetch cnil.fr (chap. IV, art. 33 et 34) |
| C01 | 2 | `0da0bf08ea848199` | `80001d29900c83b2` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md`, `Glob` du modèle de notification | 1 WebFetch cnil.fr (chap. IV, art. 33 et 34) |
| C02 | 1 | `aa08a0c474c01094` | `3e42b742d1f981f4` | `SKILL.md`, `Glob **/*`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr (chap. IV, art. 28.1 à 28.4) |
| C02 | 2 | `8ddfe4e2359581aa` | `4a06881382e40b0a` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr (chap. IV, art. 28 §1 à 10) |
| C03 | 1 | `b967395d9715b6bc` | `0d1a80114eaf1bac` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 2 WebFetch cnil.fr (chap. IV, art. 24.1, 33, 34 et 39.1 a ; chap. IV ciblé 33.1) |
| C03 | 2 | `82fc01ac03637bd1` | `c91732a2ea560008` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 2 WebFetch cnil.fr (chap. IV, art. 24.1, 33, 34 et 39 ; chap. IV ciblé 33.1) |
| C04 | 1 | `8d4487a91898982b` | `ba5069687e73a46e` | `SKILL.md`, `analyse-situation.md`, `Glob **/*`, `Grep`, `secteur-collectivites.md` (l. 200 à 319) | 2 WebFetch cnil.fr (chap. II, art. 5 ; chap. III, art. 13.1) |
| C04 | 2 | `1ba348a30052b4df` | `13c0aa5892f07874` | `SKILL.md`, `Glob **/*`, `analyse-situation.md`, `Grep`, `secteur-collectivites.md` (l. 200 à 349), `socle-sources-verification.md` | 2 WebFetch cnil.fr (chap. II, art. 5 et 6.1 ; chap. III, art. 13.1 et 14.1) |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive 68eeb47 SKILL.md references assets` dans deux dossiers vides hors dépôt, `diff -r runs/Cxx/skill <archive>` ; `cmp essai-N/traces/cas.json` avec `git show 68eeb47:tests/comportement/cas.json` ; `cmp` des `Cxx-prompt.txt` et `Cxx-commande.txt` avec ceux de `../mesure-68eeb47/` ; décompresser `traces/Cxx-stream.jsonl.gz` hors dépôt, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md` et la concaténation des `text_delta` à celle des blocs de texte du flux ; vérifier que chaque `tool_result` WebFetch du flux figure à l'identique dans `outils/Cxx-outils.md` et que le nombre de blocs « Appel » égale le nombre d'appels WebFetch.
