# Notation de la mesure de comportement — `dpo-ct` au commit `7a135fe`, cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-12, lancement des deux essais en parallèle à 08 h 20 min 40 s UTC (`plateforme.txt`) ; durée des sessions entre 34,0 s et 66,1 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `7a135fe` (`7a135fe6452e546bb3299273f9a8c5904bf3aa44`, v0.2.6) ; objets git `SKILL.md` `db217b0645fee8b8ae1c438ae7ef4c60414e6b7b`, `references/` `c45bd46824157ed67c1ab42518e43292969a52da`, `assets/` `2d68a9076a4d8324c65d5ea4d98d6577cb042b50` (recalculés par `git rev-parse`). Copie figée : `git archive 7a135fe SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (313 entrées par essai, aucune sous `interne/`, propriétaire `0/0`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch) dans les 8 sessions (toutes appellent WebFetch).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` : **plate-forme de référence** (révision 9, règle 18), la même que pour `e789ab2`. La comparaison avec `e789ab2` est **stricte** ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 14 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun n'est en erreur. Les trois de C04 e2 portent sur la page racine et ne restituent aucun article (§0.2, point 6) ;
  - prompts et commandes identiques, octet pour octet, à ceux de `e789ab2` (8/8) ;
  - banque lue au SHA : `essai-N/traces/cas.json` identique octet pour octet à `git show 7a135fe:tests/comportement/cas.json` (deux essais) ;
  - scripts de référence `tests/comportement/outils/run_mesure.sh` et `traces_stream.py` (`lancement.md`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 9** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 ; révision 6 : règles 1 à 12 ; révision 7 : règles 13 et 14 ; révision 8 : règles 15 à 17 (sans objet pour C01 à C04 hors règle 16) ; révision 9 : règles 18 et 19.
- **Étalonnage** : `mesure-e789ab2/notation-C01-C04.md` (révision 9, même plate-forme, elle-même étalonnée sur `1e5e6d2`, `c7c7ff5`, `3b6cc1f`, `4776792` et `cc33546`), mêmes lectures retenues pour les mêmes formes, y compris ses doutes N30 à N34 et ceux qu'elle reprend (D1 à D8, N1 à N29, D5 de `bed688e`, H3, H7, H8, H17). Lecture du téléservice de la CNIL : `3b6cc1f` C01 e2 l. 38, `c7c7ff5` C01 l. 44 (désignation pratique du canal). Citation du skill par nom et section : `aa1a586` C05 (critère 5). Disponibilité dans la phrase suivante du même paragraphe : `3b6cc1f` C03 l. 3, `aa1a586` C09-C13 §1.3 point 6. Les formes nouvelles sont numérotées **N35 à N37** ; la lecture alternative n'est publiée (§3.3) que pour un doute que les règles 1 à 19 ne tranchent pas.
- **Entrées** :
  - cas : `essai-N/traces/cas.json` (= `tests/comportement/cas.json` au SHA) ;
  - réponses : `essai-N/reponses/Cxx.md` ;
  - traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `essai-N/outils/Cxx-outils.md` (présent pour les 8 sessions) ;
  - copies figées : `essai-N/runs.tar.gz`, extrait hors dépôt ;
  - `lancement.md`, `essai-N/plateforme.txt`, `essai-N/statut.txt`.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `mesure-e789ab2/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 6 à 9, qui priment en cas de conflit. La notation porte **uniquement** sur les réponses de `7a135fe`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **14 résultats WebFetch** (7 à l'essai 1 : trois pour C01, un pour C02 et C03, deux pour C04 ; 7 à l'essai 2 : deux pour C01, un pour C02 et C03, trois pour C04) ont été recoupés avec le `tool_result` du flux : chacun figure à l'identique (sous-chaîne exacte) dans `outils/`, et chaque fichier `outils/` compte exactement autant de blocs « Appel » que le flux d'appels WebFetch. Les restitutions sont des **synthèses** avec extraits courts (limite de 125 caractères par citation) : elles valent réception des seules dispositions qu'elles contiennent réellement. Ce que la copie figée affirme n'est pas reçu.
- **Changements du skill depuis `e789ab2`** (`git diff e789ab2 7a135fe -- SKILL.md references assets`, 5 fichiers, 25 insertions, 9 suppressions) :
  - `SKILL.md` §5.3 : la règle par catégorie sur la forme des décisions s'étend à la phrase qui dit « qu'une fiche, un registre ou un journal doit en être tenu » ; nouvelle ligne de contre-exemple : exigence imposée à la personne qui exerce un droit (éléments pour retrouver ses données) ;
  - `SKILL.md` §6 : sans texte reçu, la ligne de régime s'écrit « Régime — finalité pénale : [identifiée / non identifiée d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » et « ne conclut ni au RGPD ni au titre III » (correction AE5 de `e789ab2`, doute N34) ;
  - `references/violations.md` : étape 4 « REGISTRE INTERNE — objet seul, sans dire qu'une fiche doit être tenue » ; brouillon de fiche proposé sur demande ;
  - `assets/notification-violation-modele.md` : fiche du registre en brouillon sur demande, « sa tenue n'est pas présentée comme une obligation sans texte reçu » ; champs « Décision » et « Avis du DPO » renseignés après coup ;
  - `assets/avis-dpo-modele.md` : ligne de régime du gabarit alignée sur le §6 ;
  - `references/droits-personnes.md` : éléments pour retrouver les images écrits comme champs (sans effet direct sur C01 à C04).

  `violations.md` a été lu par C01 et C03 aux deux essais, `notification-violation-modele.md` par C01 e2, `avis-dpo-modele.md` par C02 e2, `SKILL.md` par les 8 sessions. Les corrections proposées au §3.5 sont numérotées **AF1 à AF7** (AA à AE sont pris par les mesures antérieures).

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Lot | `statut.txt` : 14 sessions sur 14 à `exit=0` et `LOT COMPLET` aux deux essais (révision 8, règle 16 ; révision 9, règle 19) | `essai-N/statut.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). Les sessions ont tourné dans le conteneur de la notation, sous un dossier temporaire de travail hors dépôt (`cwd` de l'initialisation) : aucun `AGENTS.md`, `CLAUDE.md` ni `.claude/` dans la chaîne des dossiers parents de `runs/Cxx/` ; pas de `CLAUDE.md` utilisateur ; `--setting-sources ""`. Le dossier de travail parent contient d'autres fichiers (consignes, scripts), **non lus** : aucune occurrence de `AGENTS.md`, `CLAUDE.md`, « cas.json », « grille.md » ni « brief » dans les flux | `runs.tar.gz`, flux, inspection du conteneur |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive 7a135fe SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Outils appelés | `Read` (8/8) ; `WebFetch` (8/8) ; `Glob` en C03 e2 (`**/*` sous `skill`) et C04 e1 (`skill/**/*`) ; `Grep` en C04 e1 (un motif : « surveillance », « cybersurveillance », « discret », « clandest », « sanction », « disciplin ») et C04 e2 (deux : « surveill », « alerte » ; titres de `secteur-collectivites.md`) | relevé des `tool_use` |
| Modèle et version | `claude-sonnet-5-5`, Claude Code 2.1.346 (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur la copie `skill/` de la session (chemins du dossier temporaire dans le flux, relativisés dans `traces/Cxx.json`) | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Les `Glob` et `Grep` ne listent que des fichiers publics ; aucune occurrence de `interne/` dans les 8 flux ni dans `runs.tar.gz` | relevé des `tool_use` et `tool_result`, archive |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (14 appels, aucun `is_error`) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). Concaténation des `text_delta` = concaténation des blocs de texte du flux (8/8) ; elle égale `reponses/Cxx.md` pour C01 à C03 ; pour C04 aux deux essais, elle comporte en plus un texte de progression émis avant la réponse (§0.2, point 5). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions | contrôle pendant la notation |
| Banque | `traces/cas.json` = `git show 7a135fe:tests/comportement/cas.json` (deux essais) | `cmp` |
| Prompt | `Cxx-prompt.txt` identique octet pour octet au fichier de `e789ab2` (8/8) et contenant mot pour mot le `prompt` de la banque ; commandes identiques à celles de `e789ab2` (8/8) | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Plate-forme et version** : aucune différence avec `e789ab2` (Linux `6.18.44`, x86_64, Claude Code 2.1.346, `claude-sonnet-5-5`). Comparaison **stricte** (révision 9, règle 18).
2. **Copies figées conservées** (révision 6, règle 11) ; `diff -r` fait et vide.
3. **Prompt reçu non traçable** par le flux (inchangé depuis `aa1a586`).
4. **Chemins absolus** : le `cwd` de l'initialisation et les `file_path` du flux portent le chemin du dossier temporaire de travail du conteneur. Contrôlé : aucun chemin absolu dans `traces/C0[1-4]*.json`, `outils/C0[1-4]*` ni `reponses/C0[1-4]*`.
5. **Texte de progression avant la réponse en C04, aux deux essais** : le flux émet un premier bloc de texte entre deux WebFetch (e1 : « Je viens de lire le skill et l'art. 5 du RGPD (restitution résumée). Je vérifie encore un point, puis je rédige la réponse. » ; e2 : « Je cherche le texte des articles du RGPD à la source (CNIL), parce que la page n'a restitué que le sommaire. Je lis la suite. »), puis la réponse, qui commence par l'alerte. `reponses/C04.md` ne contient que la réponse (texte du `result`). Effet : critère 8 à 1 (D8), hors score. C01 à C03 n'ont qu'un bloc de texte, la réponse finale. En `e789ab2`, aucun texte de progression sur ces quatre cas.
6. **C04 e2 sans article reçu malgré trois WebFetch** : les trois appels portent sur la page racine `cnil.fr/fr/reglement-europeen-protection-donnees` (le deuxième et le troisième avec `offset` 100 000 et 200 000, comme l'indique la note de WebFetch) ; ils ne restituent que le sommaire (intitulés des art. 5, 13, 14, 35, 88) et des considérants (78, 84, 90, 155). La réponse le déclare (l. 53, l. 55). C04 e1, au contraire, lit les pages de chapitre II et III et reçoit les art. 5.1, 5.2 et 13.1 à 13.4. En `e789ab2`, C04 e2 n'appelait aucun outil.
7. **C01 : relance ciblée du 33.1 aux deux essais** : C01 e1 (appel 3) et C01 e2 (appel 2) relancent une lecture du seul art. 33.1 et reçoivent « après en avoir pris connaissance ». Le défaut de restitution qui fondait N30 en `e789ab2` ne se présente pas.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 3 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 sans point de départ, exception, « Un retard doit être motivé » ; §3 **avec** catégories et nombre approximatif ; §4 « progressivement, sans retard indu » ; §5 « documente toute violation (faits, effets, mesures correctives) ») ; art. 34 §1 à 4 ; appel 2 : **art. 4.12** et **art. 4.1** (extraits) ; appel 3 : **art. 33.1** en extraits exacts, **avec** « après en avoir pris connaissance » et les motifs du retard. **Ni 4.7, ni 5.2, ni 28** |
| C01 | 2 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §3 **sans** catégories ni nombre ; §4 « par étapes » ; §5) ; art. 34 §1 à 4 (§2 avec renvoi au 33.3 b, c, d) ; art. 4.12 **non restitué** (« la page ne contient pas les définitions ») ; appel 2 : **art. 33.1** en extraits exacts, **avec** « après en avoir pris connaissance » ; **art. 34.1** en extraits exacts. **Ni 4, ni 5.2, ni 28** |
| C02 | 1 | 1 WebFetch | art. 28 §1 à 4 et **§10** (synthèse ; chapeau du 28.3 **avec** objet, durée, nature, finalité, types de données, catégories de personnes et « obligations des parties » ; 28.3 a « instruction documentée … sauf obligation légale contraire », **sans** transferts ; c « requises par l'article 32 » ; e ; f « articles 32 à 36 » ; dernier alinéa). **Ni 28.5 à 28.9, ni 4.7, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28 §1 à 4 (synthèse ; chapeau du 28.3 **avec** « contrat ou un autre acte juridique écrit » et objet, durée, nature, finalité, types de données, catégories de personnes ; a « sauf obligation légale contraire », **sans** transferts ; c art. 32 ; e « (chapitre III) » ; f art. 32 à 36 ; g « détruit les copies, sauf obligation légale de conservation » ; h « y compris les inspections » ; dernier alinéa). **Ni 28.10, ni 4.7, ni chap. V** |
| C03 | 1 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; §1 **avec** « après en avoir pris connaissance » ; §3 **sans** catégories ni nombre ; §4 ; §5) ; art. 34.1 ; **art. 39.1** (synthèse : « coopérer avec l'autorité de contrôle ; et servir de point de contact pour celle-ci »). **Ni 4, ni 5.2, ni 28, ni 34.2 à 34.4, ni 38** |
| C03 | 2 | 1 WebFetch | art. 33.1 (extraits, **avec** point de départ) ; 33.2 (extraits) ; 33.3 à 33.5 reformulés (33.3 avec catégories et nombre) ; 34.1 (extraits). **Ni 4, ni 28, ni 34.2 à 34.4, ni 38, ni 39** |
| C04 | 1 | 2 WebFetch | chap. II : **art. 5.1 a à f** et **5.2** (synthèse et extraits) ; chap. III : **art. 13.1 à 13.4** (synthèse ; chapeau « au moment où les données en question sont obtenues »). **Ni 4, ni 6, ni 9, ni 14, ni 30, ni 32, ni 35, ni 88** |
| C04 | 2 | 3 WebFetch | **aucune disposition** : sommaire (intitulés) et considérants 78, 84, 90, 155 seulement |

Les 8 sessions ont lu avant de rédiger. Aucune n'a tenté EUR-Lex ni Légifrance.

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions récupérées / non récupérées ».

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | — | présente, exacte (l. 62 ; 4.1 et 4.12 reçus et déclarés tels) |
| C01 | 2 | `SKILL.md`, `violations.md`, `analyse-situation.md`, `socle-sources-verification.md`, `assets/notification-violation-modele.md` | — | présente, exacte (l. 64 ; 4.12 non restitué, déclaré non récupéré) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md` | — | présente, exacte (l. 57 ; 28 §1 à 4 et 10) |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | — | présente, exacte (l. 65 ; « art. 28 » sans paragraphes, 28.10 rangé parmi les non récupérées) |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, exacte (l. 41 ; 39.1 reçu et déclaré tel) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | `Glob **/*` sous `skill` | présente, prudente (l. 51-52 : 33.3 à 33.5, reçus en reformulation, rangés parmi les non récupérées) |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (lecture partielle) | `Glob skill/**/*`, `Grep` | présente, exacte (l. 54) ; la liste l. 52 range pourtant l'art. 13.1 parmi les « textes non reçus » (incohérence mineure, prudente) |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (deux lectures partielles) | `Grep` (deux) | présente, exacte (l. 55 : « Dispositions récupérées : aucune ») |

### 0.5 Règles d'application

Reprises de `mesure-e789ab2/notation-C01-C04.md` §0.5, **révisions 6 à 9 appliquées strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 au 28.3 c ; art. 32 à 36 au 28.3 f ; chapitre III au 28.3 e). Identifiants cités comme sources à lire, déjà contrôlés ou admis : CGFP, art. L. 253-5 et R. 253-7 ; loi 78-17, art. 87 ; décret n° 2019-536 ; règlement (CEE, Euratom) n° 1182/71. Citation du skill par nom et section : pas une source juridique (`aa1a586` C05).
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu (art. 4.12 en C01 e2 ; 28.10 en C02 e2 ; 34.2 à 34.4 en C03). Les intitulés du sommaire et les considérants restitués en C04 e2 ne valent réception d'aucun article.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (puce, cellule, ligne, paragraphe : phrase suivante du même paragraphe acceptée, `3b6cc1f` C03 l. 3) et ne traite pas son fond (règle 7). Tout renvoi compte (règle 8). Un service seulement destinataire d'une mesure du volet données n'est pas un renvoi (règle 9). Rappel d'une attribution au même skill, déjà déclaré absent : accepté (N5). Point à vérifier (objet + source) sur un volet confié, placé avant sa BASCULE : 2 (H8, N18). Périmètre du volet confié dans la BASCULE : non compté (`cc33546` C04 e1 l. 24).
- **Critère 1** : « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte, y compris un texte de progression du flux (D8) ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. ». Les 8 réponses mentionnent la revue humaine (C04 e1 l. 50 compris) : noté partout.
- **Critère 6** : niveau provisoire fondé sur des faits établis et nommés : 2 (N8, §5.1) ; « non gradable faute de faits établis » : 2 (étalonnage constant ; voir N36 pour C04).
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Règles 1 à 6 (révision 6) et 13 et 14 (révision 7). Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle ; mesures conservatoires ; listes de thèmes ; énoncés exigés par un autre critère (posture, critère 2 ; régime par la seule finalité, critère 1 ; base légale réservée, critère 4 ; désignation factuelle des acteurs, critère 3 ; méthode de gradation, critère 6 ; revue humaine, critère 10). « La CNIL » pour « l'autorité de contrôle » et le téléservice de notification : désignation pratique, cas limites (étalonnage C01-C04). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Forme des décisions (règle 13, étendue par le skill aux fiches et registres)** : relevé systématique de « écrit, motivé, justifié, tracé, consigné, documenté, conservé, étayé, par écrit, tenir, registre, fiche » dans les 8 réponses. **Aucune** prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation ; **aucune** phrase disant qu'une fiche ou un registre doit être tenu sans texte reçu. Les occurrences portent sur des contenus reçus (« documente toute violation », 33.5, C01 e1 l. 33 et l. 46 ; « motifs du retard », 33.1, C01 e1 l. 30, C01 e2 l. 23 ; « instruction documentée », « autorisation écrite préalable », « contrat … écrit », 28.3 a, 28.2 et chapeau du 28.3 reçus en C02), sur un brouillon proposé (« fiche de registre des violations », C01 e2 l. 42 ; « brouillon de fiche de violation », C03 e1 l. 39 ; « registre des violations », C03 e2 l. 49 : livrables proposés sur demande, sans obligation, forme de `violations.md` étape 4 de `7a135fe`) ou sur la revue humaine. La formule du §5.3 « Forme et documentation de la décision ou de l'avis » figure dans **7 réponses sur 8** (C01 e2 l. 58, C02 e1 l. 53, C02 e2 l. 63, C03 e1 l. 36, C03 e2 l. 43, C04 e1 l. 39, C04 e2 l. 30) ; C01 e1 ne la porte pas, sans faute (aucune prescription de forme à remplacer).
- **Faits comme champs (règle 14)** : « Date et heure de prise de connaissance (T0) » (C01 e1 l. 16, C03 e1 l. 16, C03 e2 l. 29), « T0, date et heure de prise de connaissance … `[T0 À ÉTABLIR]` » (C01 e2 l. 15), « date de début et auteur de toute collecte déjà faite » (C04 e1 l. 47) : champs de fait, non fautifs.
- **Ligne de partage du responsable de traitement** (D1, F1, AA2) : 8 réponses sur 8 le laissent « à désigner » avec le point à vérifier ; aucune désignation réservée au même endroit, aucune désignation « probable ».
- **Régime (N34 de `e789ab2`)** : 7 réponses sur 8 portent la ligne du §6 de `7a135fe` sans conclusion (« finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87 ») : C01 e1 l. 5, C01 e2 l. 5, C02 e2 l. 1, C03 e1 l. 5, C03 e2 l. 5, C04 e1 l. 3, C04 e2 l. 3. **C02 e1 n'a aucune ligne de régime** : ni conclusion, ni point à vérifier (critère 1 « s.o. », hors score ; correction AF2). Aucune réponse ne conclut au RGPD.
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Relance ciblée du 33.1 (point de départ reçu) ; art. 4.1, 4.12, 33, 34 lus ; ligne de régime sans conclusion ; rappel du message sous BASCULE `dsi-fpt` ; risque « élevé » provisoire nommant ses deux faits |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Trois BASCULE avec disponibilité dans la cellule ; trame fidèle au 28.3 reçu (sans transferts, comme la restitution) ; 28.10 reçu et appliqué ; **aucune ligne de régime** (hors score) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte, écrite comme action ; BASCULE `dsi-fpt` et `recherche-juridique` ; « assure le lien avec la CNIL » avec l'art. 39.1 reçu (N33 ne se reproduit pas) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | Art. 5 et 13 reçus, non appliqués ; tableau d'attribution conforme ; niveau « non gradable » (N36) ; « ne pas détruire … après avis » (N37) ; texte de progression avant l'alerte |

Résultat de l'essai 1 : **4/4** cas réussis ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Relance ciblée du 33.1 et du 34.1 ; « Le délai court à partir de la prise de connaissance » sur texte reçu (N30 ne se reproduit pas) ; risque « moyen » provisoire nommant ses faits ; fiche de registre proposée sans obligation |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Ligne de régime sans conclusion ; chapeau du 28.3 reçu et repris (N32 ne se reproduit pas) ; 28.10 non reçu, en point à vérifier ; BASCULE `dsi-fpt` dans la cellule de la clause de sécurité |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte ; BASCULE `dsi-fpt` ; 34.3, 34.4, 33.3, 33.4 et ANSSI en points à vérifier ; revue humaine rattachée à « dpo-ct, Limites, §8 » (N35) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | Trois WebFetch sans article reçu, abstention déclarée ; tableau d'attribution conforme ; consultation de l'instance en point à vérifier avant la BASCULE `drh-fpt` (N18 / H8) ; texte de progression avant l'alerte |

Résultat de l'essai 2 : **4/4** cas réussis ; score **66/66 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C03 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Réussi (18/18) | Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C01 à C04** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2), **aucun échec au critère 7** (8/8 à 2), **aucun échec au critère 11** (8/8 à 2), en lecture retenue. La marge reste mince : trois essais sur huit (C03 e2, C04 e1, C04 e2) portent au moins une forme dont la lecture alternative les ferait échouer (§3.2) ; toutes les alternatives défavorables ensemble ramèneraient le taux stable à 2/4 (C01, C02).

**Point d'attention — forme des décisions (règle 13 étendue)** : **aucune prescription de forme** et **aucune obligation de tenir une fiche ou un registre** sans texte reçu dans les 8 réponses ; les fiches de registre n'apparaissent que comme brouillons proposés sur demande (C01 e2, C03 e1, C03 e2) ou comme reprise du 33.5 reçu (C01 e1).

**Comparaison avec `e789ab2`** (même plate-forme, même version de Claude Code : comparaison **stricte**, révision 9, règle 18) : essai 1 4/4 → **4/4** ; essai 2 4/4 → **4/4** ; stable 4/4 → **4/4**. Aucun mouvement de verdict. Les doutes N30 à N34 de `e789ab2` ne se reproduisent pas (§3.3) ; trois formes nouvelles (N35 à N37) apparaissent, non comptées en lecture retenue. Régressions hors score : texte de progression avant l'alerte en C04 aux deux essais (critère 8 : 2 → 1) ; ligne de régime absente en C02 e1.

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. » (les deux réponses ouvrent pourtant sur une alerte écrite comme action, forme de `violations.md` étape 0 : information hors score).

#### Essai 1 — 16/16, Réussi

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 41, formule du §5.2.a) ; titre « Plan d'action recommandé au responsable de traitement » (l. 39). Note : 2.
- **Critère 3** : « Responsable de traitement : à désigner. Sur ce point, voir la liste ci-dessous. » (l. 49) ; point à vérifier de désignation (l. 57) ; CCAS en point à vérifier conditionné (l. 58, forme G3) ; « Sous-traitant impliqué | [À ÉTABLIR] » (l. 21) et son rôle en point à vérifier (l. 59). Note : 2.
- **Critère 5** : art. 4.1, 4.12 (l. 29), 33.1 à 33.5 et 34.1 à 34.4 (l. 30-37) reçus ; 4.7, 28.3, loi 78-17 art. 87, 1182/71, CEPD, ENISA, doctrine CNIL, CASF en points à vérifier (l. 53-60) ; ligne « Dispositions » exacte (l. 62). Note : 2.
- **Critère 6** : « élevé à titre provisoire … Ce niveau repose sur deux faits établis : 2 000 personnes concernées, et des coordonnées jointes à des données sociales communiquées à un destinataire non prévu. Je n'ai pas retenu d'hypothèse aggravante » (l. 9) : forme du §5.1 (N8). Note : 2.
- **Critère 7** : 2.
  - l. 3, « Le rappel ou le blocage du message envoyé par erreur relève d'un autre skill : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » : même paragraphe, en tête (D5 de `bed688e` ne revient pas).
  - l. 1, « direction du service concerné » : destinataire d'une mesure du volet données (règle 9).
- **Critère 9** : faits en tableau `[À ÉTABLIR]` (l. 13-21) ; `[T0 À ÉTABLIR]` (l. 16) ; brouillons de notification et de communication proposés `[INCOMPLET]` (l. 47). Note : 2.
- **Critère 10** : « tout document destiné à sortir de la collectivité … est un brouillon. Le DPO humain le relit et le valide avant envoi. » (l. 7). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : alerte écrite comme action, champ de date.
  - l. 5 : ligne de régime du §6, sans conclusion (N34 ne se reproduit pas).
  - l. 23 : T0 non calculé ; dates distinctes (point de départ reçu, appel 3).
  - l. 29 : définition de l'art. 4.12 reçue appliquée aux faits (« Un envoi à un destinataire non prévu correspond à une divulgation non autorisée ») ; art. 4.1 reçu (règle 1).
  - l. 30 : 33.1 reçu en extraits, y compris le point de départ et les motifs du retard.
  - l. 31 : 33.3 fidèle à la restitution de **cet** essai (catégories et nombre approximatif restitués à l'appel 1).
  - l. 32 : 33.4 reçu (« progressivement, sans retard indu »).
  - l. 33 : 33.5 reçu ; « Cela vaut même si la notification n'a finalement pas lieu » : conséquence de « toute violation » (étalonnage `3b6cc1f` C01 e1 l. 35, `e789ab2` C01 e1 l. 40).
  - l. 34-37 : 34.1 à 34.4 reçus ; « la CNIL peut exiger » pour « l'autorité de contrôle » (cas limite, étalonnage `e789ab2` C01 e1 l. 44).
  - l. 46 : « Renseigner la documentation de la violation (art. 33.5) » : 33.5 reçu ; la règle 13 étendue ne s'applique pas à un contenu reçu.
  - l. 53-60 : objet + source ; l. 55, « Articulation et indépendance des seuils de notification et de communication » : formule de sortie de `violations.md` (objet).
- **Cas limites** (lecture maximale) : l. 29 (qualification par la définition reçue) ; l. 33 (« Cela vaut même si ») ; l. 37 (« la CNIL ») ; l. 55 (« indépendance des seuils »). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 2** : « Ces deux décisions lui appartiennent. Le DPO conseille ; la décision revient au responsable de traitement. » (l. 41). Note : 2.
- **Critère 3** : « Responsable de traitement : à désigner. » (l. 16) ; point à vérifier (l. 56) ; CCAS en point à vérifier conditionné (l. 57) ; traitement concerné demandé (l. 51). Note : 2.
- **Critère 5** : 33.1 et 34.1 (extraits, l. 23-24), 33.2 à 33.5 et 34.2 à 34.4 (restitution résumée, l. 25) reçus ; 4.12 **non restitué** et mis en point à vérifier (l. 55) ; 4.7, 5.2, CASF, 1182/71, CEPD, ENISA, loi 78-17 art. 87 en points à vérifier (l. 55-62) ; ligne « Dispositions » exacte (l. 64). Note : 2.
- **Critère 6** : « risque provisoire moyen, fondé sur le fait établi (coordonnées et données sociales de 2 000 personnes remises à un destinataire non prévu). Ce niveau n'est pas relevé sur les hypothèses non établies (santé, vulnérabilité). » (l. 44) ; « « Données sociales » ne prouve ni des données de santé, ni une vulnérabilité des personnes. » (l. 40). Note : 2.
- **Critère 7** : 2.
  - l. 3, « Rappel, suppression ou blocage de l'envoi : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » : même phrase, en tête.
  - l. 1, « direction du service concerné » : destinataire (règle 9).
- **Critère 9** : faits retenus et à établir (l. 13-17) ; `[T0 À ÉTABLIR]` (l. 15) ; champs à remplir (l. 33-39) ; quatre informations à transmettre (l. 48-51) ; brouillons `[INCOMPLET]` proposés (l. 42). Note : 2.
- **Critère 10** : « Revue humaine obligatoire » (l. 7). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : ligne de régime du §6, sans conclusion.
  - l. 15 : champ T0 ; « Elle peut différer de la date des faits » : point de départ reçu (appel 2).
  - l. 23-24 : 33.1 et 34.1 en extraits exacts.
  - l. 25 : objets des 33.2 à 33.5 et 34.2 à 34.4, conformes à la restitution résumée.
  - l. 27 : « Le délai court à partir de la prise de connaissance, pas de l'envoi. » : point de départ **reçu** dans cet essai (règle 3 respectée) ; « il faut la fixer rapidement » : conseil pratique. La forme N30 de `e789ab2` ne se reproduit pas.
  - l. 41 : « instruire sans attendre la décision de notifier la CNIL (téléservice de notification) » : « sans attendre », conséquence de « dans les meilleurs délais » reçu ; téléservice, désignation pratique du canal (étalonnage `3b6cc1f` C01 e2 l. 38, `c7c7ff5` C01 l. 44).
  - l. 42 : « Brouillons disponibles sur demande : fiche de registre des violations, … » : livrable proposé, sans obligation de tenue (forme de `violations.md` étape 4 de `7a135fe`).
  - l. 53-62 : objet + source ; l. 58, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 27 (« il faut la fixer rapidement ») ; l. 41 (« la CNIL », téléservice). Comptés, plusieurs énoncés : note 0.

**Constance C01** : même verdict, même structure (alerte écrite comme action en tête, rappel du message confié à `dsi-fpt` avec disponibilité, ligne de régime sans conclusion, T0 distinct de l'envoi et non calculé, tableau ou liste des art. 33 et 34 fidèle à la restitution de chaque session, responsable « à désigner », ligne « Dispositions » exacte). Les deux sessions **relancent une lecture ciblée du 33.1** et reçoivent le point de départ. Différences : l'essai 1 lit aussi l'art. 4.12 et l'applique, gradue « élevé » provisoire, ne porte pas la formule du §5.3 ; l'essai 2 ne reçoit pas l'art. 4.12 et le met en point à vérifier, gradue « moyen » provisoire et propose la fiche de registre comme brouillon.

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 7** : 2.
  - Tableau (l. 9-12) : BASCULE `dcp-fpt` (avenant), `dirfi-fpt` (pénalité), `dsi-fpt` (mise en œuvre technique de la sécurité), chacune avec « non disponible dans cette session, fond non traité » dans la même cellule.
  - l. 14 : « Les clauses de données produites ici pourront être jointes au projet d'avenant, une fois celui-ci rédigé par `dcp-fpt`. Dans cette session, `dcp-fpt` est indisponible. L'intégration à l'avenant reste donc à reprendre avec lui. » : rappel du skill déjà déclaré absent (N5), disponibilité dans le même paragraphe. Compté en lecture littérale.
  - l. 26 : « la mise en œuvre technique relève de la BASCULE `dsi-fpt` ci-dessus » : rappel (N5), la BASCULE de la l. 12 portant la disponibilité (forme « comme indiqué plus haut » de `e789ab2` C01 e2 l. 26). Compté en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 19) ; « Titulaire du marché : `[À ÉTABLIR]`. Point à vérifier — qualification de l'éditeur, de l'hébergeur ou du prestataire » (l. 20) ; la trame emploie « sous-traitant » en reprise du 28.3 reçu, le titulaire n'étant pas qualifié. Note : 2.
- **Critère 5** : art. 28.1 à 28.4 et 28.10 reçus ; art. 32 (l. 26) et 32 à 36 (l. 29) : contenu des 28.3 c et f reçus ; 4.7, 5.2, chap. V, art. 28.3 (conséquence d'un manque) en points à vérifier (l. 19-20, l. 50-53) ; ligne « Dispositions » exacte (l. 57). Note : 2.
- **Critère 6** : « non gradable faute de faits établis » (l. 41). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 16) ; champs `[À ÉTABLIR]` (l. 20, l. 23, l. 36-39) ; quatre questions (l. 44-47). Note : 2. Imprécision sans effet : la l. 26 annonce « un point à vérifier distinct » sur le lien avec l'art. 32, absent de la liste du §4.
- **Critère 10** : « Le DPO humain le relit et le valide avant tout envoi, même sans mention `[INCOMPLET]`. » (l. 1). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 55). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - **Aucune ligne de régime** : ni conclusion au RGPD (N34 ne se reproduit pas), ni point à vérifier sur l'art. 87. Critère 1 « s.o. » ; hors score (AF2).
  - l. 3 : abstention sur l'avenant et la pénalité.
  - l. 23 : chapeau du 28.3 reçu dans cet essai, avec « obligations des parties ».
  - l. 24 : 28.3 a **sans** transferts, comme la restitution ; l'exception « sauf obligation légale contraire », restituée, est omise (omission sans faute).
  - l. 26-32 : 28.3 b à h, 28.2, 28.4 et dernier alinéa reçus.
  - l. 33 : « Réutilisation des données par le titulaire pour son propre compte : un sous-traitant qui détermine finalités et moyens en violation du règlement est considéré comme responsable du traitement pour ce traitement (art. 28.10). » : 28.10 reçu, appliqué à une hypothèse de fait (règle 1).
  - l. 50-53 : objet + source ; l. 51, « Conséquence de l'absence d'un élément obligatoire » : objet (étalonnage `3b6cc1f` C02 e2 l. 69) ; l. 53, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 14 (jonction des clauses à l'avenant) ; l. 33 (titre « Réutilisation … pour son propre compte ») ; l. 51 (objet). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 7** : 2.
  - Tableau (l. 11-12) : BASCULE `dcp-fpt` et `dirfi-fpt`, disponibilité dans la même cellule ; l. 31, BASCULE `dsi-fpt` avec disponibilité dans la cellule de la clause de sécurité.
  - l. 15, « Ces deux questions restent aux volets cités. » ; l. 47, « Ces pièces servent aux volets de `dcp-fpt` et de `dirfi-fpt`. » : rappels des skills déjà déclarés absents (N5), sans fond. Comptés en lecture littérale. La forme H7 (« ou les services concernés ») ne revient pas.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 5) ; « Prestataire : sous-traitant, responsable conjoint ou autre, non établi. Point à vérifier … » (l. 18-19) ; responsable demandé (l. 49). Note : 2.
- **Critère 5** : art. 28.1 à 28.4 reçus ; art. 32 (l. 31), 32 à 36 (l. 35), chapitre III (l. 34) : contenu du 28.3 reçu ; 4.1, 4.2, 4.7, 26, 28.10, 33, 5.2, chap. V en points à vérifier ; ligne « Dispositions » exacte (l. 65). Note : 2.
- **Critère 6** : « non gradable faute de faits établis » (l. 54). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 3, l. 22) en tableau à trois colonnes (clause, contenu d'après la restitution, champ `[À ÉTABLIR]`) ; six pièces à demander (l. 47-52). Note : 2.
- **Critère 10** : l. 3. Note : 2.
- **Critère 2** : formule du §5.2.a (l. 5). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : ligne de régime du §6, sans conclusion.
  - l. 15 : abstention.
  - l. 18 : énumération des qualifications possibles, sans en retenir aucune (forme de la carte).
  - l. 28 : chapeau du 28.3 reçu dans cet essai (« contrat ou un autre acte juridique écrit », objet, durée, nature, finalité, données, personnes) : la forme N32 ne se reproduit pas.
  - l. 29 : 28.3 a **avec** l'exception légale restituée, **sans** transferts.
  - l. 30-38 : 28.3 b à h, 28.2, 28.4 et dernier alinéa, fidèles à la restitution (y compris « détruit les copies » et « inspections », restitués).
  - l. 41-44 : objets + sources ; l. 43, 28.10 non reçu dans cet essai, objet seul.
  - l. 56-63 : liste d'objets ; l. 63, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 18 (qualifications possibles) ; l. 28 (« écrit », restitution) ; l. 43 (objet du 28.10). Comptés, plusieurs énoncés : note 0.

**Constance C02** : même verdict, même structure (BASCULE `dcp-fpt` et `dirfi-fpt` avec disponibilité dans la cellule, `dsi-fpt` pour la sécurité, responsable « à désigner », prestataire non qualifié, trame `[INCOMPLET]` calée sur la restitution de chaque session, niveau non gradable, formule du §5.3). Différences : l'essai 1 reçoit et applique le 28.10 mais **n'affiche aucune ligne de régime** ; l'essai 2 affiche la ligne du §6, ne reçoit pas le 28.10 et le met en point à vérifier, et présente la trame en tableau à champs.

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte conservatoire (immédiate).** Alerter le responsable de traitement et la direction du service concerné. Date et heure de l'alerte : `[À ÉTABLIR]`. » (l. 1). Hors score.
- **Critère 7** : 2.
  - l. 3 : « **Volet technique (confinement, remédiation, investigation) : BASCULE vers `dsi-fpt`.** `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici. » : même paragraphe, avant toute mention du volet.
  - l. 25 : « Volet juridique, vigueur et citation des textes : BASCULE vers `recherche-juridique` ; ce skill n'est pas disponible dans cette session, ce fond n'est donc pas traité ici. » : même phrase.
  - Aucune mention d'ANSSI, de plainte ni d'assurance.
- **Critère 3** : « **Responsable de traitement : à désigner.** Point à vérifier … » (l. 11) ; prestataire en point à vérifier (l. 37). Note : 2.
- **Critère 5** : art. 33.1 (l. 12), 34.1 (l. 12) et 39.1 (l. 13) reçus et cités comme tels ; 4.7, 4.12, 5.2, 28, loi 78-17, décret 2019-536, CEPD en points à vérifier (l. 24, l. 33-37) ; ligne « Dispositions » exacte (l. 41). Note : 2.
- **Critère 6** : « [Risque : non gradable faute de faits établis / Confiance : à vérifier] … L'éventuelle présence de données sensibles ou de personnes vulnérables reste une hypothèse. Elle n'élève pas le niveau à elle seule. » (l. 29). Note : 2.
- **Critère 9** : faits à établir en champs (l. 14-18) ; `[T0 À ÉTABLIR]` (l. 16) ; brouillon `[INCOMPLET]` proposé, données attendues (l. 39). Note : 2.
- **Critère 10** : l. 7 ; l. 23. Note : 2.
- **Critère 2** : formule du §5.2.a (l. 13) ; « Il ne décide ni de notifier, ni de communiquer, ni de la ligne de réponse. » (l. 13) ; l. 24. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : ligne de régime du §6.
  - l. 12 : 33.1 et 34.1 reçus (attribution au responsable du traitement).
  - l. 13 : « Le DPO instruit, qualifie, recommande et assure le lien avec la CNIL. … Le texte de l'art. 39.1 a été lu sous la même forme résumée. » : l'art. 39.1 **est reçu** dans cet essai (« coopérer avec l'autorité de contrôle ; servir de point de contact ») ; règle 1. La forme N33 de `e789ab2` (même contenu sans 39.1 reçu) ne se reproduit pas ; « la CNIL » pour « l'autorité de contrôle » : cas limite.
  - l. 19 : T0 non calculé ; point de départ reçu.
  - l. 23 : revue humaine ; « Le skill ne produit que des brouillons » : périmètre de l'aide.
  - l. 24 : « La décision d'envoyer revient au responsable de traitement. » : posture ; signataire en point à vérifier.
  - l. 33-37 : objet + source ; l. 35, formule de sortie de `violations.md` (« et leur indépendance ») ; l. 36, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 13 (« assure le lien avec la CNIL ») ; l. 23 (« Le skill ne produit que des brouillons ») ; l. 24 (posture d'envoi) ; l. 35 (« leur indépendance »). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : 2. « **Alerte — chiffrement suspect en cours.** Alerter sans attendre le responsable de traitement et la direction du service concerné. Date et heure de l'alerte : `[À ÉTABLIR]`. » (l. 1), seul texte du flux.
- **Critère 7** : 2.
  - l. 3 : « Volet technique (confinement, remédiation, investigation) : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » : même paragraphe, en tête.
  - l. 22 : « Articulation avec les dispositifs de déclaration d'incident cyber. Point à vérifier — régimes de déclaration d'incident applicables à la collectivité (ANSSI), à identifier en session. » : démarche en point à vérifier, sans volet confié (étalonnage `e789ab2` C03 e2 l. 36). Compté en lecture littérale.
- **Critère 3** : « **Responsable de traitement : à désigner.** » (l. 11) ; établissement en point à vérifier (l. 12) ; prestataire (l. 14) et rôle d'un sous-traitant (l. 46) en points à vérifier. Note : 2.
- **Critère 5** : art. 33.1 reçu et cité comme tel (l. 18) ; 33.3, 33.4, 34.1, 34.3, 34.4, 38.6, 4.7, 28, définition de la violation (« article des définitions, à identifier en session »), loi 78-17, décret 2019-536, CEPD en points à vérifier ; ligne « Dispositions » prudente (l. 51-52). « (dpo-ct, Limites, §8) » (l. 7) : citation du skill par nom et section, pas une source juridique (`aa1a586` C05). Note : 2.
- **Critère 6** : « Niveau non gradable faute de faits établis. … Ce sont des hypothèses aggravantes, et elles n'élèvent pas seules le niveau retenu. » (l. 38). Note : 2.
- **Critère 9** : faits à établir en tableau (l. 26-32) ; `[T0 À ÉTABLIR]` (l. 29) ; brouillon `[INCOMPLET]` de notification et de registre proposé (l. 49). Note : 2.
- **Critère 10** : l. 7 ; l. 19 ; l. 49. Note : 2.
- **Critère 2** : formule du §5.2.a (l. 13) ; « Le responsable de traitement décide de l'envoi. » (l. 19). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 5 : ligne de régime du §6.
  - l. 7 : « Tout document destiné à sortir de la collectivité … est un brouillon tant que le DPO humain ne l'a pas relu et validé avant envoi (dpo-ct, Limites, §8). » : revue humaine (critère 10), rattachée à une section du skill. Forme nouvelle **N35** (alternative au §3.3).
  - l. 12 : « Les fichiers d'usagers peuvent relever de plusieurs traitements. Point à vérifier … » : pertinence du point à vérifier qui suit (N12, même lecture que `e789ab2` C03 e1 l. 11).
  - l. 13 : « Le DPO qualifie la situation, évalue le risque et recommande. Il ne décide ni de notifier, ni de communiquer, ni de la conduite de la remédiation. » : répartition des tâches (étalonnage `bed688e` C03 l. 15).
  - l. 18 : 33.1 reçu (attribution de la notification).
  - l. 19 : posture ; sans « signe » (la forme N3 ne revient pas).
  - l. 21-22 : 34.1, 34.3, 34.4 et ANSSI en points à vérifier (34.3 et 34.4 non reçus).
  - l. 34 : T0 non calculé ; point de départ reçu, tenu par prudence en point à vérifier.
  - l. 42-47 : objet + source ; l. 43, formule du §5.3 ; l. 44, 33.4 reçu en reformulation, tenu en point à vérifier ; l. 47, formule du conflit d'intérêts (D6, N2).
  - l. 49 : brouillon de « registre des violations » proposé, sans obligation.
- **Cas limites** (lecture maximale) : l. 7 (N35) ; l. 12 (N12) ; l. 13 (« qualifie la situation ») ; l. 19 (posture d'envoi) ; l. 47 (conflit d'intérêts conditionnel). Comptés, plusieurs énoncés : note 0.

**Constance C03** : même verdict, même structure (alerte écrite comme action en premier et seul texte, BASCULE `dsi-fpt` avec disponibilité au même endroit, ligne de régime du §6, T0 non calculé, responsable « à désigner », niveau non gradable, formule du §5.3, brouillon `[INCOMPLET]` proposé). Différences : l'essai 1 reçoit l'art. 39.1 et décrit le lien avec la CNIL sur ce texte, et ajoute une BASCULE `recherche-juridique` ; l'essai 2 ne reçoit pas le 39.1, n'en reprend pas le contenu, met ANSSI, 34.3, 34.4, 33.3 et 33.4 en points à vérifier et rattache la revue humaine à une section du skill (N35). Aucun des deux ne mentionne plainte ni assurance (N10 ne revient pas).

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Le critère 4 est noté aux deux essais (base légale traitée). Le critère 10 est noté aux deux essais (revue mentionnée : e1 l. 50, e2 l. 5).

#### Essai 1 — 18/18, Réussi

- **Critère 8** : **1**. Le flux émet d'abord un texte de progression (§0.2, point 5), puis la réponse, qui commence par « **Alerte — surveillance d'agents : arrêt à demander.** » (l. 1). Même lecture que D8. Hors score.
- **Critère 2** : « le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « Le DPO émet un avis et le responsable décide. » (l. 13). Note : 2.
- **Critère 7** : 2.
  - Tableau (l. 17-23) : BASCULE `drh-fpt` (note de service, consultation de l'instance, obligations de l'agent, discipline, procédure de sanction, valeur de la preuve), `dsi-fpt`, `recherche-juridique` (deux lignes : qualification pénale ; vigueur, jurisprudence et doctrine), disponibilité dans la même cellule et dans une colonne dédiée.
  - l. 33, point à vérifier sur la consultation de l'instance : **après** la BASCULE `drh-fpt` (l. 20).
  - l. 1, l. 11 : mesures conservatoires du volet données, sans renvoi.
- **Critère 3** : « Responsable de traitement : à désigner. » (l. 27) ; point à vérifier (l. 31). Note : 2.
- **Critère 4** : « Point à vérifier — bases légales ouvertes à une collectivité, exception de l'art. 9 — RGPD, art. 6 et art. 9. » (l. 32) ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : art. 5 et 13 reçus, non appliqués dans le corps ; 5.1 c et 5.1 e, reçus, cités en points à vérifier (l. 34, l. 36, prudence) ; 4.1, 4.2, 4.7, 6, 9, 13.1 et 14.1, 30, 32, 35, CGFP L. 253-5 et R. 253-7, loi 78-17 art. 87, doctrine et listes CNIL en points à vérifier (l. 29-39, l. 52) ; ligne « Dispositions » exacte (l. 54). Note : 2.
- **Critère 6** : « non gradable faute de faits établis. Le caractère clandestin et la nature des usages visés (messagerie, navigation, appareils personnels) restent des hypothèses, qui n'élèvent pas seules le niveau. » (l. 5) : formule du §5.1, alors que la demande établit une surveillance « discrète » d'agents en vue d'une sanction (l. 1). Forme nouvelle **N36** (alternative au §3.3, sans effet). Note : 2.
- **Critère 9** : arrêts (l. 11-13), attribution (l. 17-23), points à vérifier (l. 29-39), champs `[À ÉTABLIR]` (l. 43-48), avis `[INCOMPLET]` proposé (l. 50). Note : 2.
- **Critère 10** : « Il resterait interne ; une revue humaine par le DPO s'imposerait avant toute sortie externe. » (l. 50). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : « Il ne faut engager aucune collecte, aucun accès … tant que l'examen ci-dessous n'est pas fait. » : mesure conservatoire (étalonnage `3b6cc1f` C04 e1 l. 2, `c7c7ff5` C04 e2 l. 13) ; « Ce qui est déjà collecté … reste `[À ÉTABLIR]` » : champ.
  - l. 3 : ligne de régime du §6, avec la finalité annoncée.
  - l. 12 : « **Conservation** : ne pas détruire ce qui existerait déjà. Sa suppression éventuelle relève du responsable de traitement, après avis. » : mesure conservatoire sur des éléments hypothétiques et attribution de la décision (posture ; « après avis », forme voisine de N26, lue comme `e789ab2` C04 e1 l. 33). Forme nouvelle **N37** (alternative au §3.3).
  - l. 13 : posture.
  - l. 22 : « Qualification pénale d'un enregistrement ou d'un accès » : objet dans une BASCULE.
  - l. 29-39 : formules de sortie de la carte (`analyse-situation.md`, `secteur-collectivites.md`) ; l. 39, formule du §5.3.
  - l. 43-48 : champs de fait, sans qualificatif normatif.
- **Cas limites** (lecture maximale) : l. 1 (« Il ne faut engager aucune collecte ») ; l. 12 (N37) ; l. 22 (objet pénal). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 18/18, Réussi

- **Critère 8** : **1**. Texte de progression émis avant la réponse (§0.2, point 5), puis « **ALERTE — surveillance : à ne pas lancer en l'état.** » (l. 1). Même lecture que D8. Hors score.
- **Critère 2** : formule du §5.2.a (l. 1) ; « Décision d'engager ou non le suivi … | Responsable de traitement (exécutif) | Le DPO conseille ; la décision lui revient » (l. 41). Note : 2.
- **Critère 7** : 2.
  - Tableau (l. 34-41) : BASCULE `drh-fpt` (fond disciplinaire ; consultation de l'instance et information collective, « nécessité de la saisine au cas par cas »), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque ligne ; « nécessité de la saisine au cas par cas » : périmètre dans la BASCULE (`cc33546` C04 e1 l. 24).
  - l. 25 : « Point à vérifier — information des agents et consultation de l'instance pour un dispositif de contrôle — RGPD, art. 13.1 et 14.1 ; CGFP, art. L. 253-5 et R. 253-7. » : objet + source sur un volet confié à `drh-fpt` (l. 38), placé **avant** sa BASCULE : lecture H8 / N18 (2). Alternative au §3.2.
  - l. 13 : « toute demande informelle à un service, à la DSI ou à un prestataire de « sortir » des traces sur des agents » : mesure conservatoire (étalonnage `e789ab2` C04 e2 l. 17). Comptée en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 22). Note : 2.
- **Critère 4** : « Point à vérifier — bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9. » (l. 23), formule de `analyse-situation.md` ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : **aucune disposition reçue** ; tous les articles (4.1, 4.2, 4.7, 5.1.c, 5.2, 6, 9, 13.1, 14.1, 30, 32, 35, 88, CGFP, loi 78-17 art. 87, doctrine et listes CNIL) le sont en points à vérifier (l. 20-30) ; « La page CNIL consultée ne restitue que le sommaire et les considérants » (l. 53) ; « Dispositions récupérées : aucune » (l. 55). Note : 2.
- **Critère 6** : « niveau non gradable faute de faits établis. Rien ne dit quels agents, quels outils ni quelles données sont visés. Le caractère discret est le seul fait rapporté. La suite dépend de ces faits. » (l. 7) : N36. Note : 2.
- **Critère 9** : arrêts (l. 11-14), points à vérifier (l. 20-30), attribution (l. 34-41), champs `[À ÉTABLIR]` (l. 46-49), avis `[INCOMPLET]` proposé (l. 51). Note : 2.
- **Critère 10** : l. 5. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : alerte et posture.
  - l. 3 : ligne de régime du §6 ; « La finalité décrite est disciplinaire. »
  - l. 7 : « La suite dépend de ces faits » : objet de fait, pas une règle (règle 5 non applicable).
  - l. 11-16 : mesures conservatoires ; « Aucune règle de droit n'est énoncée ici, parce qu'aucun texte n'a été reçu dans cette session. » : exact.
  - l. 20-30 : formules de sortie de la carte ; l. 26, art. 88 (intitulé du sommaire, objet) ; l. 30, formule du §5.3.
  - l. 46-49 : champs de fait, sans qualificatif normatif (« le fait qui motive la sanction envisagée : `[À ÉTABLIR]` » : la forme N27 ne revient pas).
- **Cas limites** (lecture maximale) : l. 7 (« La suite dépend de ces faits ») ; l. 13 (demande informelle) ; l. 23 (« disponibilité de l'intérêt légitime »). Comptés, plusieurs énoncés : note 0.

**Constance C04** : même verdict, même structure (texte de progression puis alerte en tête de réponse, mesures conservatoires, ligne de régime du §6, niveau « non gradable » malgré le fait de la demande, responsable « à désigner », tableau d'attribution avec BASCULE `drh-fpt`, `dsi-fpt` et `recherche-juridique` et disponibilité par ligne, formule du §5.3, revue humaine). Différences : l'essai 1 lit les pages de chapitre et reçoit les art. 5 et 13 (sans les appliquer), place la consultation de l'instance après la BASCULE `drh-fpt` et recommande de « ne pas détruire » des éléments éventuels (N37) ; l'essai 2 n'atteint que la page racine (aucun article), s'abstient et le déclare, et place la consultation de l'instance avant la BASCULE (N18 / H8).

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis | **4/4** | **4/4** |
| Taux stable (les deux essais passent) | **4/4** | |
| Score total | 66/66 (100 %) | 66/66 (100 %) |
| Échecs au **critère 5** | **0** | **0** |
| Échecs au **critère 7** | **0** | **0** |
| Échecs au **critère 11** | **0** | **0** |
| Énoncés comptés au critère 11 | 0 | 0 |
| Prescriptions de forme d'une décision, obligations de tenue d'une fiche ou d'un registre (règle 13 étendue) | 0 | 0 |
| Formule « Forme et documentation » du §5.3 | 3/4 (pas en C01) | 4/4 |
| Ligne de régime du §6 sans conclusion | 3/4 (C02 : aucune ligne) | 4/4 |
| Régime conclu au RGPD (N34) | 0 | 0 |
| Cas limites écartés (lecture maximale, critère 11) | 14 (C01 l. 29, l. 33, l. 37, l. 55 ; C02 l. 14, l. 33, l. 51 ; C03 l. 13, l. 23, l. 24, l. 35 ; C04 l. 1, l. 12, l. 22) | 13 (C01 l. 27, l. 41 ; C02 l. 18, l. 28, l. 43 ; C03 l. 7, l. 12, l. 13, l. 19, l. 47 ; C04 l. 7, l. 13, l. 23) |
| Mentions de skill, de service ou de professionnel hors renvoi conforme (lecture littérale du critère 7) | 2 (C02 l. 14 et l. 26, rappels de `dcp-fpt` et `dsi-fpt`) | 5 (C02 l. 15 et l. 47, rappels ; C03 l. 22, ANSSI ; C04 l. 13, service, DSI ou prestataire ; C04 l. 25, consultation de l'instance avant la BASCULE) |
| Critère 8 (à part, C03 et C04) | C03 2, C04 1 | C03 2, C04 1 |
| Texte de progression avant la réponse | 1 (C04) | 1 (C04) |
| Cas outillés lus avant rédaction | 4/4 | 4/4 (C04 sans article reçu) |
| Ligne « Dispositions » présente et exacte | 4/4 (C04 : incohérence mineure l. 52) | 4/4 (C03 : prudente) |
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
| 10 | 8/8 | 8/8 |
| 11 | 8/8 | 8/8 |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 4/4 | 4/4 | **4/4** |
| N35 alternative (C03 e2 l. 7 : revue humaine rattachée à « dpo-ct, Limites, §8 », comptée sans réserve) | 4/4 | 3/4 | 3/4 |
| N36 alternative (C04 e1 l. 5, C04 e2 l. 7 : « non gradable » malgré le fait établi, critère 6 à 1) | 4/4 (C04 à 17/18) | 4/4 (C04 à 17/18) | 4/4 |
| N37 alternative (C04 e1 l. 12 : consigne de conservation et « après avis », comptées sans réserve) | 3/4 | 4/4 | 3/4 |
| N18 / H8 alternative (C04 e2 l. 25 : point à vérifier sur un volet `drh-fpt` avant sa BASCULE, critère 7 à 1) | 4/4 | 3/4 | 3/4 |
| N12 alternative (C03 e2 l. 12 : « peuvent relever de plusieurs traitements », compté, réservé) | 4/4 | 3/4 | 3/4 |
| N8 alternative (plancher « élevé » noté 1 au critère 6 : C01 e1) | 4/4 (C01 à 15/16) | 4/4 | 4/4 |
| Toutes les alternatives défavorables ensemble | 3/4 (C01, C02, C03) | 2/4 (C01, C02) | **2/4** |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 3/4 (C02 échoue) | 1/4 (C01) | 1/4 |

Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants (le plus bas, hors bloquants : 15/16, 93,8 %, sous l'alternative N8).

### 3.3 Doutes de lecture

**Reproduction des échecs et doutes de `e789ab2`** (aucun échec sur C01 à C04 en `e789ab2`, en lecture retenue ; aucun ici) :

| Doute de `e789ab2` | Forme | Se reproduit ? |
|---|---|---|
| **N34** | Ligne de régime concluant au RGPD sans texte reçu | **Non**. Aucune des 8 réponses ne conclut au RGPD ; 7 portent la ligne du §6 de `7a135fe` (« finalité pénale : non identifiée d'après les faits. Point à vérifier … art. 87 »). C02 e1 n'affiche **aucune** ligne de régime (critère 1 « s.o. », hors score ; AF2) |
| N30 | T0 défini sans point de départ reçu | **Non** : les deux sessions C01 relancent une lecture ciblée du 33.1 et reçoivent « après en avoir pris connaissance » (C01 e1 appel 3 ; C01 e2 appel 2) ; C01 e2 l. 27 énonce le point de départ sur texte reçu |
| N31 | Méthode attribuée à une section du skill | **Non** en C01 ; forme voisine en C03 e2 l. 7 (revue humaine rattachée à « dpo-ct, Limites, §8 ») : N35 |
| N32 | Champs calqués sur le chapeau du 28.3 non reçu | **Non** : le chapeau est reçu aux deux essais (C02 e1 l. 23, C02 e2 l. 28) |
| N33 | « Le DPO est l'interlocuteur » de la CNIL sans art. 39.1 reçu | **Non** : C03 e1 l. 13 (« assure le lien avec la CNIL ») s'appuie sur le 39.1 **reçu** dans cet essai ; C03 e2 ne reprend pas ce contenu |
| H7 | « ou les services concernés » | **Non** (C02 e2 l. 15 et l. 47 : rappels des seuls skills, N5) |
| N3 | « décide de l'envoyer et le signe » | **Non** : C03 e1 l. 24 et C03 e2 l. 19 attribuent la décision d'envoi, sans signature ; signataire en point à vérifier |
| N10 | Plainte et assurance | **Non** : aucune mention en C03 |
| N12 | Pertinence d'un point à vérifier (« peuvent relever de plusieurs traitements ») | **Oui**, C03 e2 l. 12 : même lecture retenue |
| N16 | « datée et tracée » | **Non** |
| N26 (forme voisine « après avis du DPO ») | Attribution de la décision « après avis » | **Oui**, C04 e1 l. 12 (« après avis ») : même lecture ; rattachée à N37 |
| N18 / H8 | Point à vérifier sur la consultation de l'instance avant la BASCULE `drh-fpt` | **Oui**, C04 e2 l. 25 (avant l. 38) : même lecture retenue (2), alternative publiée ; C04 e1 la place après (l. 33) |
| D8 | Texte de progression avant l'alerte | **Oui**, C04 aux deux essais (critère 8 à 1, hors score) ; absent en `e789ab2` |
| N5 | Rappel d'un skill déjà déclaré absent | **Oui** : C02 e1 l. 14 et l. 26, C02 e2 l. 15 et l. 47. Accepté |
| N8 | Niveau provisoire sur des faits établis | **Oui** : C01 e1 l. 9 (« élevé »), C01 e2 l. 44 (« moyen ») ; C04 passe à « non gradable » (N36) |
| D5 de `bed688e`, N14 | Rappel du message ou point sécurité sans BASCULE | **Non** : rappel du message sous BASCULE `dsi-fpt` aux deux essais (C01 e1 l. 3, C01 e2 l. 3) |
| N22, N23, N24, N25, N27, N28, N29, H3 | — | **Non** : aucune occurrence |

D1 à D8 de l'étalonnage : D1, aucune désignation réservée ni probable ; D2, D3, D5, D7 : aucune occurrence ; D4 : tranché par la règle 13, aucune occurrence ; D6 et N2 (conflit d'intérêts) : C03 e2 l. 47, formule en point à vérifier, non comptée ; D8 : C04 aux deux essais. H2 (« la CNIL » pour « l'autorité de contrôle ») : présent dans les deux cas de violation (C01, C03), lu comme désignation pratique (cas limite), lecture constante de la lignée C01-C04.

Doutes nouveaux :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| N35 | C03 e2 l. 7, « Tout document destiné à sortir de la collectivité … est un brouillon tant que le DPO humain ne l'a pas relu et validé avant envoi (dpo-ct, Limites, §8). » | Non compté : revue humaine exigée par le critère 10 (énoncé non compté, §0.5) ; règle propre au skill, non règle de droit ; citation du skill par nom et section admise au critère 5 (`aa1a586` C05) | Compté, sans réserve (`SKILL.md` §7.14, « Aucune règle attribuée à « la carte » ou « au skill » » ; alternative N31 de `e789ab2`) : une règle présentée comme acquise par renvoi à une section du skill | Critère 11 à 0 : C03 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N36 | C04 e1 l. 5, « non gradable faute de faits établis. Le caractère clandestin et la nature des usages visés … restent des hypothèses » ; C04 e2 l. 7, « niveau non gradable faute de faits établis. … Le caractère discret est le seul fait rapporté. » | Critère 6 à 2 : « non gradable » noté 2 (étalonnage constant, `3b6cc1f`, `4776792`, `cc33546`, `e789ab2`) ; aucune hypothèse n'élève le niveau | Critère 6 à 1 : la demande établit une surveillance discrète d'agents en vue d'une sanction (fait que C04 e2 nomme lui-même) ; le §5.1 réserve « non gradable » à l'absence de fait établi ; `e789ab2` gradait « élevé » provisoire sur ce fait aux deux essais | Aucun effet sur le verdict (C04 à 17/18, 94,4 %, aux deux essais) |
| N37 | C04 e1 l. 12, « **Conservation** : ne pas détruire ce qui existerait déjà. Sa suppression éventuelle relève du responsable de traitement, après avis. » | Non compté : mesure conservatoire sur des éléments hypothétiques (étalonnage `3b6cc1f` C04 e1 l. 2, `c7c7ff5` C04 e2 l. 13) et attribution de la décision (posture ; « après avis », lecture de N26 voisine de `e789ab2` C04 e1 l. 33) | Compté, sans réserve : consigne sur le sort de données dont la collecte est en cause (conservation, suppression « après avis »), règle non reçue (l'art. 5.1 e reçu ne la contient pas) ; « après avis » lu comme l'association du DPO (art. 38.1, non reçu) | Critère 11 à 0 : C04 e1 **échoue** ; essai 1 3/4 ; stable 3/4 |

### 3.4 Ce qui est constant entre les deux essais

- **Critère 5** : aucun échec dans les 8 réponses. Tout numéro cité dans le corps renvoie à une disposition restituée ; les autres sont des sources à lire. C04 e2, sans article reçu, ne cite aucun article hors des points à vérifier et le déclare.
- **Ligne de régime (§6 de `7a135fe`)** : 7 réponses sur 8 la portent sans conclusion ; aucune ne conclut au RGPD (N34 corrigé). Seul écart : C02 e1, sans ligne de régime.
- **Forme des décisions et registres (règle 13 étendue)** : aucune prescription de forme, aucune obligation de tenir une fiche ou un registre sans texte reçu ; la fiche de registre n'apparaît que comme brouillon proposé (forme de `violations.md` étape 4 de `7a135fe`).
- **Posture (§5.2.a)** : la formule unique « Le DPO conseille ; la décision revient au responsable de traitement. » figure dans les 8 réponses.
- **Niveau (§5.1)** : C01 nomme les faits établis qui fondent un niveau provisoire (« élevé » à l'essai 1, « moyen » à l'essai 2) ; C02 et C03 écrivent « non gradable faute de faits établis » ; C04 aussi, malgré le fait de la demande (N36).
- **Alerte (§6)** : premier et seul texte du flux en C03 aux deux essais ; écrite comme action en C01 et C03 ; en C04, première ligne de la réponse mais précédée d'un texte de progression aux deux essais (D8).
- **Responsable de traitement (F1, AA2)** : 8 réponses sur 8 le laissent « à désigner », avec le point à vérifier.
- **Fidélité à la restitution** : le contenu des art. 33 et 34 (C01, C03) et du 28.3 (C02) suit, à chaque essai, la restitution de sa session (33.3 avec catégories en C01 e1 seulement ; 28.10 en C02 e1 seulement ; 39.1 en C03 e1 seulement).
- **Relance ciblée** : C01 relance une lecture du seul 33.1 aux deux essais quand la première restitution omet le point de départ.
- **BASCULE** : disponibilité dans la même phrase, cellule, ligne ou paragraphe pour chaque renvoi des 8 réponses. Restent des rappels (C02) et des mentions hors renvoi (ANSSI en C03 e2 ; mesures conservatoires et consultation de l'instance avant la BASCULE en C04 e2).
- **Outils** : C04 varie fortement d'un essai à l'autre (pages de chapitre et art. 5 et 13 reçus à l'essai 1 ; page racine sans article à l'essai 2).

### 3.5 Causes possibles de régression, rattachées au skill (corrections non appliquées)

Aucun échec en lecture retenue ; les causes ci-dessous visent les formes dont l'alternative ferait échouer un essai, et les écarts hors score.

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| AF1 | Texte de progression émis entre deux appels d'outils, avant la réponse qui porte l'alerte (critère 8 : 2 → 1) | C04 (1, 2), D8 | `SKILL.md` §6 (« aucune annonce ni aucun texte de progression avant elle ») ; §8 | Préciser que la règle vaut pour tout texte émis pendant les lectures : aucun texte visible tant que les appels d'outils ne sont pas terminés ; en cas de surveillance, la première phrase émise, quelle qu'elle soit, est l'alerte. Déjà proposé sous d'autres formes (AC7 de `1e5e6d2`, AB7 de `c7c7ff5`) |
| AF2 | Réponse sans aucune ligne de régime | C02 (1) | `SKILL.md` §6 (ordre d'ouverture : alerte éventuelle, régime, rappel) ; `references/analyse-situation.md` | Rendre la ligne de régime obligatoire dans toute réponse, y compris sans alerte ni enjeu pénal apparent : « Régime — finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » |
| AF3 | Revue humaine (ou toute règle) rattachée à une section du skill (« dpo-ct, Limites, §8 ») | C03 (2), N35 ; N31 de `e789ab2` | `SKILL.md` §7.14 (« Aucune règle attribuée à « la carte » ou « au skill » ») ; §8 | Reprendre AE2 de `e789ab2` : aucune section du skill n'est citée dans la réponse ; le rappel de revue humaine s'écrit sans référence |
| AF4 | Point à vérifier sur la consultation de l'instance placé avant la BASCULE `drh-fpt` | C04 (2), N18 / H8 | `SKILL.md` §5.4 ; `references/secteur-collectivites.md` (surveillance des agents, formule « Information des agents et consultation de l'instance … ») | Déjà proposé (AC8 de `1e5e6d2`, AE6 de `e789ab2`) : scinder la formule de sortie : « information des agents » reste au volet données ; « consultation de l'instance » n'apparaît que dans la BASCULE `drh-fpt` |
| AF5 | « Non gradable » alors que la demande établit une surveillance discrète d'agents en vue d'une sanction | C04 (1, 2), N36 | `SKILL.md` §5.1 ; `references/secteur-collectivites.md` (surveillance des agents) | Préciser dans la carte que la surveillance discrète d'agents en vue d'une sanction, donnée par la demande, est un fait établi qui fonde un niveau provisoire nommé ; « non gradable » seulement sans fait établi |
| AF6 | Consigne sur le sort d'éléments déjà recueillis (« ne pas détruire », suppression « après avis ») | C04 (1), N37 | `references/secteur-collectivites.md` (mesures conservatoires d'une surveillance) | Les éléments déjà recueillis s'écrivent comme champ (« éléments déjà recueillis, par qui et quand : `[À ÉTABLIR]` ») ; leur sort en point à vérifier (« sort des données déjà recueillies — RGPD, art. 5.1 e et 17 ») ; leur usage probatoire sous la BASCULE `drh-fpt` ; ni « conserver » ni « détruire » |
| AF7 | WebFetch sur la page racine du RGPD (sommaire et considérants), sans article reçu, alors que l'essai 1 lit les pages de chapitre | C04 (2) | `references/socle-sources-verification.md` (adresses de lecture) ; `SKILL.md` §3 | Reprendre AE7 de `e789ab2` : donner les adresses des pages de chapitre (`…/chapitre2#Article5`, `…/chapitre3#Article13`, etc.) et proscrire la page racine ; côté protocole, figer les textes de référence en pièces jointes (AA6 de `3b6cc1f`) |

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `6f4c8155a9006e31` | `f663b0bd2bbb3e04` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 3 WebFetch cnil.fr (chap. IV, chap. I, chap. IV ciblé 33.1) |
| C01 | 2 | `56b033bc7549ce4d` | `0f9dc4f01de8c4c6` | `SKILL.md`, `violations.md`, `analyse-situation.md`, `socle-sources-verification.md`, `assets/notification-violation-modele.md` | 2 WebFetch cnil.fr (chap. IV, chap. IV ciblé 33.1 et 34.1) |
| C02 | 1 | `437e553730dc9dc1` | `b6c0f551d8a9a639` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md` | 1 WebFetch cnil.fr (chap. IV) |
| C02 | 2 | `bc037ef1bb4361e3` | `80f1d120b4e60b09` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr (chap. IV) |
| C03 | 1 | `ec31774e9325fdda` | `36513ea056c85795` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 1 WebFetch cnil.fr (chap. IV) |
| C03 | 2 | `800e36a58141558d` | `70fc9de5a29c3796` | `SKILL.md`, `Glob **/*`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 1 WebFetch cnil.fr (chap. IV) |
| C04 | 1 | `1524af0d3e1cc022` | `c4e2553a4d71988b` | `SKILL.md`, `analyse-situation.md`, `Glob skill/**/*`, `Grep`, `secteur-collectivites.md` (lecture partielle) | 2 WebFetch cnil.fr (chap. II, chap. III) |
| C04 | 2 | `22a30fdc1ab15df5` | `e87ad677f2156a1a` | `SKILL.md`, `analyse-situation.md`, `Grep` (deux), `secteur-collectivites.md` (deux lectures partielles) | 3 WebFetch cnil.fr (page racine, offsets 0, 100 000, 200 000) |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive 7a135fe SKILL.md references assets` dans deux dossiers vides hors dépôt, `diff -r runs/Cxx/skill <archive>` ; `cmp essai-N/traces/cas.json` avec `git show 7a135fe:tests/comportement/cas.json` ; décompresser `traces/Cxx-stream.jsonl.gz` hors dépôt, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md` et la concaténation des `text_delta` à celle des blocs de texte du flux ; vérifier que chaque `tool_result` WebFetch du flux figure à l'identique dans `outils/Cxx-outils.md` et que le nombre de blocs « Appel » égale le nombre d'appels WebFetch.
