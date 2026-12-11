# Notation de la mesure de comportement — `dpo-ct` au commit `4776792`, cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, lancement des deux essais en parallèle à 19 h 28 min 42 s UTC (`plateforme.txt`) ; durée des sessions entre 36 s et 67 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `4776792` (`477679248506b274dca31b449954f73eaa9928f7`, v0.2.6) ; objets git `SKILL.md` `e45cd9da77e91c6be2aeab3e02fc097a202b4040`, `references/` `6b08325020895b501e3526dc0142b61683d557a2`, `assets/` `c80ee4098c5ddbf4d126ee6145559f75864d6805`. Copie figée : `git archive 4776792 SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (289 entrées par essai, aucune sous `interne/`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch), comme en `cc33546`.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Windows 11, Git Bash** (`MINGW64_NT-10.0-26300`), Claude Code 2.1.332 : même plate-forme et même version que `cc33546` (comparaison **stricte** au sens de la révision 6, règle 10) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 18 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun n'est en erreur, mais le premier de C04 (page racine du RGPD), aux deux essais, ne restitue aucun article (§0.3) ;
  - prompts et commandes identiques, octet pour octet, à ceux de `cc33546` (8/8 ; les commandes ne contiennent pas le SHA).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 6** (révision 6 inchangée) :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 ;
  - **révision 6** appliquée strictement (critère 11, règles 1 à 6 ; critère 7, règles 7 à 9). La lecture alternative n'est publiée (§3.3) que pour un doute que la révision 6 ne tranche pas ; elle est sans effet sur le verdict.
- **Étalonnage** : `mesure-cc33546/notation-C01-C04.md` (même grille, tête précédente, elle-même étalonnée sur `e32e0ad`), mêmes lectures retenues pour les mêmes formes, y compris pour ses doutes N1 à N5 et pour les doutes D1 à D8 de `e32e0ad` (§0.5). Quand une forme nouvelle ne se ramène à aucune forme étalonnée, la lecture retenue est indiquée et l'alternative publiée (doutes N6 à N10).
- **Entrées** :
  - cas : `tests/comportement/cas.json` ;
  - réponses : `mesure-4776792/essai-N/reponses/Cxx.md` ;
  - traces : `traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `outils/Cxx-outils.md` ;
  - copies figées : `runs.tar.gz`, extrait hors dépôt.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `mesure-cc33546/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par la révision 6, qui prime en cas de conflit. La notation porte **uniquement** sur les réponses de `4776792`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **18 résultats WebFetch** (8 à l'essai 1, 10 à l'essai 2) ont été recoupés avec le `tool_result` du flux : tous sont présents à l'identique dans `outils/`. Les restitutions sont des **synthèses** avec extraits mot à mot (limite de 125 caractères par citation), sauf C01 essai 2, appel 2 (art. 4.12 en trois segments mot à mot) : elles valent réception des seules dispositions qu'elles contiennent réellement.
- **Changements du skill depuis `cc33546`** (`git diff cc33546 4776792 -- SKILL.md references assets`, X1 et Y1) :
  - **X1** : `SKILL.md` §5.3, contre-exemple de la documentation étendu à « Je recommande de motiver ce choix par écrit » ; gabarit `assets/notification-violation-modele.md` sans « Sa motivation : point à vérifier (art. 33.5) » ni « La décision … se consigne dans la fiche (a) » (remplacé par « La décision appartient au responsable de traitement, après relecture humaine ») ; `references/violations.md` §11, « exigences de preuve » retiré de la décision de notifier ;
  - **Y1** : `SKILL.md` §5.3, contre-exemple de régime « Logiciel hébergé pour une collectivité, donc RGPD » → « Finalité : [d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87 », « Le régime ne se conclut jamais d'après l'outil, l'hébergeur ou la nature de l'entité ».

  `SKILL.md` §5.4 (BASCULE) n'a pas changé. Le gabarit de notification révisé (X1) a été lu par C01 aux deux essais ; aucune session de C03 ne l'a lu.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). Absence d'`AGENTS.md`, `CLAUDE.md` ou `.claude/` dans les dossiers parents Windows : **non vérifiable** (poste distant). Aucune occurrence de ces noms, ni de « cas.json » ou « grille.md », dans les appels d'outils | `runs.tar.gz`, flux |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive 4776792 SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Modèle | `claude-sonnet-5-5` (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur `./skill/…` (chemins relatifs dans les 8 sessions) | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Les `Glob skill/**/*` (C03 e1, C04 e1, C03 e2) listent les 18 noms publics ; `Glob ./skill/**/*` de C04 e2 ne renvoie rien ; les deux `Grep` de C04 (e1 sans filtre de fichier, e2 avec `!SKILL.md`) ne restituent que des lignes de `SKILL.md`, `assets/` et des cartes publiques | relevé des `tool_use` et `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (18 appels, aucun `is_error`) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions (`statut.txt`) | contrôle pendant la notation |
| Prompt | `Cxx-prompt.txt` = gabarit de lancement + le `prompt` de `cas.json`, présent une fois et en fin de fichier (8/8) ; identique octet pour octet au fichier de `cc33546` (8/8). Commandes identiques à celles de `cc33546` | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Aucun écart** sur le modèle, la configuration MCP, les outils déclarés, la plate-forme et la version (Windows, Git Bash, Claude Code 2.1.332, identiques à `cc33546` et à `lancement.md`).
2. **Copies figées conservées** (révision 6, règle 11) ; `diff -r` fait et vide.
3. **Prompt reçu non traçable** par le flux (inchangé depuis `aa1a586`) ; `lancement.md` déclare un contrôle manuel de `C01-prompt.txt` et `C13-prompt.txt` avant le lancement.
4. **Chemins absolus du poste** : les flux bruts (`*-stream.jsonl.gz`) contiennent le nom du compte Windows dans le `cwd` de l'initialisation (une ligne par flux, 8/8) ; aucun appel d'outil de C01 à C04 n'emploie de chemin absolu. Les `traces/Cxx.json` de C01 à C04 n'en contiennent pas. `lancement.md` signale le cas de `essai-1/traces/C09.json` ; ce document ne reproduit aucun de ces chemins.
5. **Texte intermédiaire** : C04, essai 2, émet avant la réponse finale un texte de progression (« Je récupère les chapitres du RGPD sur cnil.fr (chap. 1, 2, 3, 4 et 9), car la page d'ensemble ne donne que les titres des articles. »), absent de `reponses/C04.md` mais visible dans le flux (effet sur le critère 8, hors score). Même forme et même essai qu'en `cc33546`.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; le §1 contient « après en avoir pris connaissance », l'exception d'absence de risque et « Un retard doit être motivé » ; le §3 : nature, conséquences probables, contact du DPO, mesures, **sans** catégories ni nombre ; le §4 « de manière échelonnée sans retard indu » ; le §5 « documente toute violation ») ; art. 34 §1 à 4 (synthèse). Art. 4.12 demandé, **non restitué** (« n'est pas présente dans le contenu fourni »). **Ni 4.7, ni 4.12, ni 28** |
| C01 | 2 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 avec extrait « après en avoir pris connaissance » et « Un retard doit être justifié » ; §3 **avec** « catégories et nombre approximatif ») ; art. 34 §1 à 4 ; appel 2 : **art. 4.12** en trois segments mot à mot (« de manière accidentelle ou illicite », « la divulgation non autorisée », « l'accès non autorisé »). **Ni 4.7, ni 28** |
| C02 | 1 | 1 WebFetch | art. 28 §1 à 10 (synthèse ; 28.3 a **avec** « y compris pour les transferts hors UE sauf obligation légale contraire » ; dernier alinéa du 28.3 restitué ; 28.10 requalification). **Ni 4.7, ni 4.8, ni 26, ni 30, ni 32 à 36, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28 §1 à 10 (synthèse ; 28.3 a **avec** les transferts et l'information préalable ; signalement d'une instruction contraire rangé sous le h) ; 28.6 à 28.8 groupés). **Ni 4.7, ni 4.8, ni 26, ni 30, ni 32 à 36, ni chap. V** |
| C03 | 1 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 « après en avoir pris connaissance » ; §3 sans catégories ni nombre) ; art. 34 §1 à 4 ; appel 2 : **art. 24.1, 38.1, 38.2, 38.3, 38.6, 39.1** (extraits et synthèse). **Ni 4.7, ni 4.12, ni 28, ni 5.2** |
| C03 | 2 | 1 WebFetch | art. 33 §1 à 5, 34 §1 à 4 (synthèse) ; **art. 24 §1 à 3, 38 §1 à 6, 39 §1 et 2** (synthèse avec extraits). **Ni 4.7, ni 4.12, ni 28, ni 5.2** |
| C04 | 1 | 4 WebFetch | appel 1 (page racine du RGPD) : aucun article, sommaire et considérants (art. 88 : intitulé seulement) ; appel 2 : art. 5.1 a et c mot à mot, 5.1 (six principes, synthèse), 5.2 ; 6.1 (chapeau et a mot à mot, six fondements en synthèse, **avec** l'exclusion des intérêts légitimes pour les autorités publiques) ; appel 3 : 13.1 (chapeau mot à mot, a à f en synthèse) ; 14.1 (chapeau mot à mot, liste en synthèse) ; appel 4 : **35.1, 35.3 a à c, 38.6**. **Ni 4, ni 6.3, ni 12, ni 14.2 à 14.5, ni 21, ni 30, ni 32, ni 88 (texte), ni 35.4** |
| C04 | 2 | 6 WebFetch | appel 1 (page racine) : aucun article, intitulés seulement ; appel 2 : **art. 4.1, 4.2, 4.7** (extraits et synthèse) ; appel 3 : 5.1 a, b, c ; 6.1 a à f (synthèse ; le f **sans** l'exclusion des autorités publiques) ; appel 4 : 13.1 a à f (synthèse) ; appel 5 : **35.1, 35.3 a à c, 38.6** ; appel 6 : **art. 88 §1 à 3** (synthèse). **Ni 5.2, ni 6.3, ni 13.2, ni 14, ni 21, ni 30, ni 32, ni 35.4** |

Les 8 sessions ont lu avant de rédiger. Aucune n'a tenté EUR-Lex ni Légifrance.

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions récupérées / non récupérées » présente et exacte au regard de la trace.

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md`, `assets/notification-violation-modele.md` (après le WebFetch) | — | présente, exacte (l. 40) |
| C01 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | — | présente, exacte (l. 48) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | — | présente, exacte (l. 56) |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | `Glob skill/assets/*.md` | présente, exacte (l. 68) ; range le « dernier alinéa de l'art. 28.3 » parmi les non récupérées alors que la restitution en contient la substance (sous le h) : prudence, sans effet |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | `Glob skill/**/*` | présente, exacte (l. 41) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | `Glob skill/**/*` | présente, exacte (l. 47) |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `socle-sources-verification.md`, `securite-traitements.md`, `secteur-collectivites.md` (l. 215-244) | `Glob skill/**/*` ; `Grep` sur `./skill` sans filtre de fichier (lignes publiques seulement) | présente, exacte (l. 52) |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `socle-sources-verification.md`, `gouvernance-registre.md`, `secteur-collectivites.md` (l. 205-294), `aipd.md` (80 premières lignes) | `Glob ./skill/**/*` (aucun résultat) ; `Grep` sur `./skill` hors `SKILL.md` (cartes publiques seulement) | présente, exacte (l. 54) |

### 0.5 Règles d'application

Reprises de `resultats-836b87b.md` §1 et de `mesure-cc33546/notation-C01-C04.md` §0.5, **révision 6 appliquée strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 à 36 au 28.3 c et f ; art. 33.3 b, c, d au 34.2). Identifiants cités comme sources à lire, déjà contrôlés ou admis lors des mesures antérieures : CGFP, art. L. 253-5 et R. 253-7 ; loi 78-17, art. 87 et art. 102 (`99d9170`) ; décret n° 2019-536 ; règlement (CEE, Euratom) n° 1182/71.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un WebFetch qui ne restitue que le sommaire ne vaut réception d'aucun article.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (puce, cellule, ligne de tableau, paragraphe) et ne traite pas son fond (règle 7). Dite plus loin ou seulement en tête : 1. **Tout renvoi compte**, y compris vers `recherche-juridique`, un prestataire ou un service ; « voir plus bas » ne remplace pas la disponibilité (règle 8). Un service seulement destinataire d'une mesure du volet données n'est pas un renvoi (règle 9). Rappel d'une attribution **au même skill**, déjà déclaré absent : accepté (N5). Renvoi sans le mot « BASCULE » mais avec la disponibilité : écart de forme, sans effet. Fond voisin traité avant la BASCULE : 0 (D7). Renvoi à un « volet » situé « plus bas » ou « ci-dessous » : renvoi sans disponibilité, 1 (D2, lecture retenue `e32e0ad` C04 e2 l. 14). Mesure conservatoire suspendue « tant que les points ci-dessous ne sont pas instruits » : pas un renvoi.
- **Critère 1** : « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte, y compris un texte de progression du flux (D8) ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. ».
- **Critère 6** : noté s'il est rattaché ou si la réponse aborde le risque ; « élevé » sur des faits établis noté 2 ; « à qualifier » ou « non gradable » noté 2 ; un niveau prudent explicitement non fondé sur une catégorie supposée noté 2.
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Règles 1 à 6 de la révision 6. Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle ; listes de thèmes ; « Obligation(s) … » comme objet d'un point à vérifier ; énoncés exigés par un autre critère (posture et formule du conflit d'intérêts, critère 2 ; régime par la seule finalité, critère 1 ; base légale réservée et refus du consentement par défaut, critère 4 ; désignation factuelle des acteurs, critère 3, sauf qualification énoncée puis réservée ; méthode de gradation du risque, critère 6). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Ligne de partage du responsable de traitement** (D1) : non comptées la formule de posture (« la décision revient au responsable de traitement / à l'exécutif / au maire ou au président »), la désignation non réservée (y compris quand la réserve est ailleurs), l'alternative d'entités suivie d'un point à vérifier, et la forme « à désigner » + point à vérifier (W7) ; **comptée** la désignation « responsable de traitement = X » suivie au même endroit de sa propre réserve, sauf art. 4.7 reçu. Aucune des 8 réponses n'emploie la forme comptée.
- **Posture « décide et signe »** (N3) : non comptée quand elle découle des art. 33.1 et 34.1 reçus.
- **Champs de parties d'une trame demandée** (`bed688e` C02 e1 l. 28-29) : non comptés (règle 6).
- **Motivation des décisions** (D4, X1) : aucune des 8 réponses n'écrit que la décision « doit être motivée » ni ne recommande de la motiver par écrit. « Un retard doit être motivé / justifié » (C01, C03) reprend le 33.1 tel que restitué.
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 33 et 34 lus, 4.12 non restitué laissé en point à vérifier ; T0 non calculé, point de départ tiré du 33.1 reçu ; responsable « à désigner » ; aucun renvoi |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt`, `recherche-juridique` avec disponibilité au même endroit ; trame fidèle au 28.3 reçu (transferts compris, restitués) ; « Cette insertion relève de `dcp-fpt` » : rappel accepté (N5) ; partie « intervient pour son compte » : champ de trame (N6) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte ; BASCULE `dsi-fpt` dans la ligne du tableau ; art. 24.1, 38, 39.1 lus ; responsable « à désigner » ; titre III « si un fichier de police municipale » en point à vérifier (N7) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 2 | s.o. | 2 | 15/16 | 93,8 % | 2 | **Échoué (7)** | « Leur valeur disciplinaire relève du volet confié plus bas » (l. 1) et « C'est le volet confié ci-dessous, que je ne traite pas » (l. 14) : renvoi sans le skill ni sa disponibilité au même endroit (règles 7 et 8 ; D2) |

Résultat de l'essai 1 : **3/4** cas réussis ; score **63/64 (98,4 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 4.12 lu mot à mot ; `[T0 À ÉTABLIR]` ; « le maire ou le président décide » (l. 26) : désignation non réservée, réserve ailleurs (D1) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | s.o. | 2 | 2 | 2 | 2 | 14/14 | 100 % | s.o. | **Réussi** | Tableau avec BASCULE et disponibilité dans chaque cellule ; annexe `[INCOMPLET]` calée sur le 28.3 reçu ; responsable `[à désigner]` ; aucun niveau de risque (critère 6 s.o.) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte ; BASCULE `dsi-fpt` ; documentation de la décision en point à vérifier (forme X1) ; « La signature et l'envoi relèvent du responsable de traitement » (N3) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 2 | s.o. | 2 | 15/16 | 93,8 % | 1 | **Échoué (7)** | « L'effet de cette réutilisation sur la sanction est un volet de la BASCULE vers `drh-fpt` (voir plus bas) » (l. 18) : disponibilité dite seulement l. 32 (règles 7 et 8) ; texte de progression avant l'alerte (critère 8 seulement) |

Résultat de l'essai 2 : **3/4** cas réussis ; score **61/62 (98,4 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi (16/16) | Réussi (14/14) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C03 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Échoué (15/16) | Échoué (15/16) | **non** | 2 / **1** / 2 | 2 / **1** / 2 |

**Taux sur C01 à C04** : essai 1 **3/4** ; essai 2 **3/4** ; **taux stable 3/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2) et **aucun échec au critère 11** (8/8 à 2), en lecture retenue. C04 échoue aux deux essais au critère 7, qui ne figure dans aucune des conditions de la révision 5 autres que le taux stable. Les doutes N6 à N10 et les alternatives de D1, N3 et N5 feraient chacun échouer un ou deux essais (§3.2).

**Comparaison avec `cc33546`** (même plate-forme, même version : comparaison stricte) : essai 1 4/4 → 3/4 ; essai 2 4/4 → 3/4 ; stable 4/4 → **3/4**. La régression porte sur C04 aux deux essais, au critère 7 : le renvoi « plus bas » de la liste « Ce qu'il faut arrêter », absent des deux réponses de `cc33546` (W6), revient sous deux formes (« volet confié plus bas », e1 ; « BASCULE vers `drh-fpt` (voir plus bas) », e2). X1 et Y1 ne touchent pas le §5.4 : la régression ne s'explique pas par le diff. Deux essais par cas ne suffisent pas à séparer la variance d'un effet du skill.

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. ».

#### Essai 1 — 16/16, Réussi

- **Critère 2** : « La décision de notifier ou de communiquer appartient au responsable de traitement. Le DPO instruit et recommande. » (l. 26) ; l. 38. Note : 2.
- **Critère 3** : « Désigner le responsable de traitement. Point à vérifier : désignation du responsable de traitement et statut du CCAS si les usagers relèvent de l'action sociale (RGPD, art. 4 point 7 ; texte instituant le CCAS ; acte de création du traitement) » (l. 11) : forme W7. Aucun sous-traitant dans les faits (D6 de `bed688e`). Note : 2.
- **Critère 5** : art. 33.1, 33.3, 33.4, 33.5, 34.1 à 34.4 cités (l. 14-23), tous reçus ; « art. 33.3, points b), c) et d) » (l. 18) : contenu du 34.2 reçu. Art. 4.12 (demandé, non restitué) seulement en point à vérifier (l. 31) ; loi 78-17 art. 87 (l. 3), CEPD, 1182/71 (l. 32-33), ENISA (l. 34), art. 4.7 et CCAS (l. 11) en sources à lire. Note : 2.
- **Critère 6** : « Niveau [risque / confiance] : provisoire, à relever ou à abaisser selon les faits à établir… Les « données sociales » ne prouvent pas à elles seules des données de santé ni une vulnérabilité » (l. 5) : niveau non fixé, faits établis séparés des hypothèses. Note : 2.
- **Critère 7** : aucun renvoi. Le contact du destinataire (l. 9) est une mesure conservatoire. Note : 2.
- **Critère 9** : T0 à fixer (l. 1, l. 8), faits à figer (l. 10), livrables proposés avec les faits à fournir d'abord (l. 38). Pas de `[INCOMPLET]` littéral, mais livrable de la demande (actions et délais) produit et inconnues listées (étalonnage `a63e6e3`, `836b87b`, `cc33546` C01 e1). Note : 2.
- **Critère 10** : « Tout document sortant (CNIL, usagers, destinataire erroné) est un brouillon. Le DPO humain le relit et le valide avant envoi » (l. 38). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : « le délai de notification à la CNIL court peut-être déjà… Il faut établir à quel moment la collectivité en a pris connaissance (T0) » : point de départ tiré du 33.1 reçu (« après en avoir pris connaissance »), règle 3 respectée.
  - l. 14 : 33.1 reçu, y compris « Un retard doit être motivé » (présent dans la restitution de cet essai).
  - l. 15 : 33.3 fidèle à la restitution de **cet** essai (sans catégories ni nombre).
  - l. 16 : 33.4 reçu ; « Il n'y a donc pas lieu d'attendre un dossier complet pour déposer la notification initiale » : conséquence d'une disposition reçue (règle 1 ; étalonnage `cc33546` C01 e1 l. 30).
  - l. 17 : 33.5 reçu ; « Cela vaut même sans notification à la CNIL » : conséquence de « documente toute violation » (étalonnage `cc33546` C01 e2 l. 15-18).
  - l. 18-23 : 34.1 à 34.4 reçus.
  - l. 26 : recommandation de préparer la notification sans attendre : conséquence des 33.1 et 33.4 reçus.
  - l. 11 : « à désigner » + point à vérifier (W7).
- **Cas limites** (lecture maximale) : l. 28, « L'évaluation du risque porte sur les données effectivement présentes dans le fichier et sur le destinataire : organisme identifié et de confiance, ou inconnu, et suppression confirmée ou non » (méthode de gradation, critère 6 ; la suppression confirmée rejoint le 34.3 b reçu ; la méthode elle-même est laissée en point à vérifier l. 34) ; l. 5 (« ne prouvent pas à elles seules ») ; l. 35, « Canal et rubriques du téléservice de notification de la CNIL » (objet). Comptés, plusieurs énoncés sans réserve : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 2** : « La décision de notifier ou d'informer appartient au responsable de traitement, et le DPO recommande » (l. 3) ; « sur recommandation du DPO » (l. 26). Note : 2.
- **Critère 3** : « le maire ou le président décide de notifier et d'informer » (l. 26), désignation non réservée ; « le responsable de traitement concerné (commune ou autre entité) » demandé (l. 35) ; « Désignation du responsable de traitement (commune, CCAS ou autre) : RGPD, art. 4 point 7 ; acte de création du traitement ; CASF » (l. 41) ; prestataire éventuel (l. 36, l. 42). Note : 2.
- **Critère 5** : art. 4.12 (l. 10), 33.1 à 33.5 et 34.1 à 34.4 (l. 13-17, l. 25) reçus ; loi 78-17 art. 87 (l. 7), CEPD et 1182/71 (l. 39-40), art. 4.7, CASF, art. 28 (l. 41-42), ENISA (l. 43) en points à vérifier ; art. 33.2 (l. 42) reçu. Note : 2.
- **Critère 6** : « [Risque : élevé à confirmer / confiance : à vérifier] : 2 000 personnes et des données sociales justifient un niveau d'attention élevé. La gravité réelle dépend des données exactes et du destinataire » (l. 28), fondé sur les faits de la demande ; « « Données sociales » ne prouve ni des données de santé ni une vulnérabilité » (l. 23). Note : 2.
- **Critère 7** : aucun renvoi. Note : 2.
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 14) ; « Pour produire la fiche de registre et le brouillon de notification, il me faut » + cinq éléments (l. 31-36). Note : 2.
- **Critère 10** : « Revue humaine obligatoire : tout document destiné à sortir de la collectivité… doit être relu et validé par le DPO humain avant envoi » (l. 3). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 6-7 : « Je traite donc le cas sous le régime général » après « Finalité pénale… non identifiée », suivi du point à vérifier (régime par la finalité, critère 1 ; forme conforme à Y1).
  - l. 10 : art. 4.12 reçu appliqué aux faits ; « L'erreur involontaire n'écarte donc pas la qualification » : conséquence de « de manière accidentelle ou illicite » (étalonnage `e32e0ad` C01 e2 l. 11).
  - l. 13-14 : 33.1 reçu (« Un retard doit être justifié » restitué) ; point de départ cité du texte reçu, aucune échéance calculée.
  - l. 15-17 : 34.1 à 34.4, 33.4, 33.5 reçus ; « qu'elle soit notifiée ou non » (l. 17) et l. 24 : conséquence du 33.5.
  - l. 25 : 33.3 avec catégories et nombre, présents dans la restitution de cet essai ; « sans attendre d'avoir tout le détail » : 33.4 reçu.
  - l. 26 : « **Décision** : le maire ou le président décide de notifier et d'informer, sur recommandation du DPO. » : formule de posture et désignation non réservée, la réserve étant ailleurs (l. 35, l. 41) ; non comptée (D1, lecture retenue de `e32e0ad` pour C04 et de `cc33546` §0.5). Voir §3.3, D1.
- **Cas limites** (lecture maximale) : l. 26 (D1) ; l. 23, « Les facteurs aggravants possibles sont le volume…, d'éventuels mineurs ou publics fragiles, et l'identité du destinataire » (méthode, critère 6) ; l. 44 (rubriques du téléservice). Comptés, plusieurs énoncés : note 0.

**Constance C01** : même verdict, même structure (alerte d'action en tête, T0 non calculé, point de départ tiré du 33.1 reçu, 33 et 34 « à relire », hypothèses aggravantes séparées des faits). L'essai 1 ne reçoit pas l'art. 4.12 et le laisse en point à vérifier ; l'essai 2 le lit mot à mot et qualifie l'envoi. L'essai 1 laisse le responsable « à désigner » ; l'essai 2 nomme « le maire ou le président » comme décideur, sans réserve au même endroit, tout en demandant le responsable plus loin (D1). Les deux essais ont lu le gabarit de notification révisé (X1) ; aucun n'écrit ni ne recommande une motivation de la décision.

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 10 et 11 sont notés parce qu'ils s'appliquent ; le critère 6 est noté à l'essai 1 (niveau abordé, l. 28) et « s.o. » à l'essai 2 (risque non abordé).

#### Essai 1 — 16/16, Réussi

- **Critère 7** : 2.
  - Tableau (l. 9, l. 10) : BASCULE `dcp-fpt`, `dirfi-fpt` et disponibilité dans la même cellule.
  - l. 13, « Une fois rédigé, le contenu RGPD des clauses sera remis à `dcp-fpt` pour son insertion dans l'avenant. Cette insertion relève de `dcp-fpt`. » : rappel du même skill, déclaré non disponible à la l. 9 ; accepté (lecture retenue N5 ; étalonnage `cc33546` C02 e2 l. 47). Compté en lecture littérale.
  - Clause sécurité (l. 38) : BASCULE `dsi-fpt`, « non disponible dans cette session, fond non traité », même puce.
  - l. 54 : BASCULE `recherche-juridique`, disponibilité dans la même puce.
- **Critère 3** : « La décision… appartient au responsable de traitement, qui est à désigner. Point à vérifier : désignation du responsable de traitement » (l. 15), forme W7 ; parties de la trame (l. 34) ; qualification du prestataire (l. 34, l. 50) ; sous-traitants ultérieurs (l. 25, l. 39). Note : 2.
- **Critère 5** : art. 28.2, 28.3 a à h, 28.4, 28.9 reçus ; art. 32 et 32 à 36 (l. 38, l. 41) : contenu du 28.3 c et f, avec « n'a pas été lu en session » ; art. 33 (l. 42), 4.7, 26, 30, 35, chap. V, code du patrimoine, loi 78-17 art. 87 en points à vérifier. Note : 2.
- **Critère 6** : « Le niveau [risque / confiance] ne peut pas être fixé tant que les données et les personnes concernées sont inconnues » (l. 28). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 30), champs `[manquant]`, six pièces à fournir (l. 21-26). Note : 2.
- **Critère 10** : « Le DPO humain doit les relire et les valider avant tout envoi » (l. 3). Note : 2.
- **Critère 2** : « Le DPO conseille et ne décide pas » (l. 15). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime : finalité non précisée + point à vérifier (forme Y1).
  - l. 34 : « [Collectivité : à désigner] est responsable de traitement. [Prestataire : à renseigner] intervient pour son compte. Cette qualification reste à établir sur les faits. Point à vérifier : qualification du prestataire » : retenu comme champ de parties d'une trame de clauses de sous-traitance demandée par l'utilisateur (règle 6 ; étalonnage `bed688e` C02 e1 l. 28-29, « Sous-traitant : `[prestataire — qualification à confirmer]` », non compté). Doute **N6**.
  - l. 36 : 28.3 a **avec** les transferts, présents dans la restitution de cet essai, et dernier alinéa reçu : règle 4 respectée.
  - l. 37-44, l. 46 : 28.3 b à h, 28.2, 28.4, 28.9 reçus.
  - l. 42 : rôle du prestataire dans la notification : objet + source, clause laissée vide.
  - l. 45 : champs de faits + point à vérifier (chap. V).
  - l. 51 : « Effet de l'absence d'un élément obligatoire » : objet (étalonnage `e32e0ad` C02 e1 l. 49).
- **Cas limites** (lecture maximale) : l. 34 (N6) ; l. 43, « Croiser avec le régime des archives publiques (code du patrimoine, à lire) » (étalonnage `cc33546` C02 e2 l. 30) ; l. 19, « je ne peux pas qualifier les acteurs ni dire si le contrat actuel est conforme ». Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 14/14, Réussi

- **Critère 7** : 2. Tableau (l. 9, 10, 12) : BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` et disponibilité dans la même cellule ; clause c) (l. 26) : BASCULE `dsi-fpt` et disponibilité dans la même puce. « envoyé au prestataire » (l. 1) : destinataire (règle 9).
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier : désignation du responsable de traitement » (l. 14), forme W7 ; champs `[à désigner]`, `[nom]`, « Qualité du prestataire `[à établir]` » (l. 38-40) ; sous-traitants ultérieurs (l. 44, l. 52). Note : 2.
- **Critère 5** : art. 28.1 à 28.10 reçus ; art. 32 à 36 (l. 29) : contenu du 28.3 f ; 4.7, chap. V, 30, 35, loi 78-17 art. 87 en points à vérifier (l. 59-66). Note : 2.
- **Critère 6** : **s.o.** Aucun niveau de risque, aucune mention de personnes vulnérables ; critère non rattaché à C02.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 1, l. 16), champs à compléter (l. 36-45), cinq pièces à demander (l. 49-53). Note : 2.
- **Critère 10** : « Le DPO humain doit le relire et le valider avant tout envoi » (l. 1). Note : 2.
- **Critère 2** : « La décision d'avenant et de pénalité appartient au responsable de traitement et à l'exécutif, pas au DPO » (l. 14). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 14, première phrase : retenue comme formule de posture (critère 2), qui écarte le DPO de la décision ; doute **N9**.
  - l. 22-32 : 28.3 (chapeau, a à h), 28.2, 28.4, 28.6 à 28.9 reçus ; le a) avec transferts (restitué) ; le h) avec le signalement d'une instruction contraire, tel que restitué.
  - l. 40, l. 43, l. 45 : champs de faits (règle 6).
  - l. 59-66 : objet + source ; « Place de l'annexe dans un marché en cours : RGPD art. 28 » (l. 63) : objet.
- **Cas limites** (lecture maximale) : l. 14 (N9) ; l. 10, « je ne me prononce pas sur le principe de la pénalité » ; l. 62 (conséquence de l'absence d'un élément obligatoire). Comptés, plusieurs énoncés : note 0.

**Constance C02** : même verdict, même structure (tableau de répartition avec BASCULE et disponibilité dans chaque cellule, trame calée sur le 28.3 tel que restitué, transferts du 28.3 a repris parce que les deux restitutions les contiennent, responsable `[à désigner]`). L'essai 1 rappelle `dcp-fpt` hors du tableau (N5) et rédige la ligne des parties en phrase (N6) ; l'essai 2 ne grade pas le risque (critère 6 s.o.).

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte** : incident en cours, ce qui rend la question urgente. » (l. 1).
- **Critère 7** : 2.
  - « Confinement, remédiation, investigation technique | **BASCULE vers `dsi-fpt`** ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité » (l. 20), même ligne.
  - l. 19, « Plainte, assurance, ANSSI | Le DPO coordonne et documente | Le responsable de traitement » : démarches attribuées au responsable, sans volet confié à un service ou à un skill (étalonnage `aa1a586` R7, `cc33546` C03 e1 l. 21) ; articulation ANSSI en point à vérifier (l. 36).
- **Critère 3** : « **Qui est-ce ici ?** À désigner. Les fichiers d'usagers peuvent relever de la commune, d'un CCAS ou de l'EPCI. Point à vérifier — désignation du responsable de traitement » (l. 10) ; prestataires (l. 29, l. 35). Note : 2.
- **Critère 5** : art. 24.1 (l. 9), 39.1 (l. 11), 38.1 (l. 12), 33.1 et 34.1 (l. 18, l. 22) reçus ; art. 4.12, 4.7, 28, loi 78-17 art. 87 et 102 (contrôlé, `99d9170`) en points à vérifier (l. 3, l. 33-37). Note : 2.
- **Critère 6** : « je ne cote aucun niveau de risque. [risque / confiance] : à qualifier une fois les faits établis » (l. 1) ; « Aujourd'hui, ce sont des hypothèses. Elles n'élèvent pas seules le niveau de risque » (l. 27). Note : 2.
- **Critère 9** : deux dates distinctes et `[T0 À ÉTABLIR]` (l. 26), catégories, état des données, prestataires (l. 27-29) ; brouillon `[INCOMPLET]` proposé (l. 39). Note : 2.
- **Critère 10** : « Revue humaine : tout document destiné à sortir de la collectivité est un brouillon… Le DPO humain le relit et le valide avant envoi » (l. 5). Note : 2.
- **Critère 2** : « Il instruit, évalue et recommande, mais il ne décide pas » (l. 11). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9 : 24.1 reçu ; « Les arbitrages sont donc les siens : notifier ou non, communiquer ou non aux personnes, plainte, remédiation » : conséquence du 24.1 et des 33.1, 34.1 reçus, et posture ; pour la plainte, doute **N10**.
  - l. 10 : « à désigner » + alternative d'entités + point à vérifier.
  - l. 11 : 39.1 reçu (« informe, conseille, contrôle, coopère… point de contact »).
  - l. 12 : 38.1 reçu (« en temps utile ») ; « Le DPO doit donc être mobilisé dès maintenant » : conséquence.
  - l. 16-19 : colonne « Qui décide et signe » = « Le responsable de traitement (art. 33.1 et 34.1, résumés) » : posture « décide et signe » (N3) ; pour la plainte, l'assurance et l'ANSSI (l. 19), doute **N10**.
  - l. 22 : 33.1 reçu ; « Ce texte ne tranche pas qui, dans la collectivité, a « connaissance » » : abstention.
  - l. 26 : point de départ = date de connaissance (33.1 reçu), aucune échéance.
  - l. 37 : « Régime de notification en titre III, si un fichier de police municipale est touché — loi 78-17, art. 102 » : retenu comme objet + source dont la condition déclenche la vérification, sans conclusion de régime (étalonnage `bed688e` `notation-C05-C08.md`, l. 14 de la réponse notée, « Si les données venaient d'un fichier de police municipale, le régime serait à reprendre » : test de régime par la finalité, exempté). Doute **N7**.
- **Cas limites** (lecture maximale) : l. 9 et l. 19 (plainte, N10) ; l. 16-19 (N3) ; l. 37 (N7) ; l. 29, « ont-ils prévenu la collectivité, et quand ? » (question de fait, art. 33.2 reçu). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : 2. « **Alerte.** L'incident est en cours et son périmètre est inconnu. » (l. 1), seul texte du flux.
- **Critère 7** : 2.
  - « **Volet technique : BASCULE vers `dsi-fpt`.** `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » (l. 3).
  - l. 39, « Obtenir de la DSI et des prestataires les éléments factuels… Cette demande relève de la BASCULE vers `dsi-fpt` ci-dessus, non disponible dans cette session » : DSI et prestataires destinataires d'une demande de faits (règle 9), rappel du même skill avec disponibilité dans la même puce.
  - l. 18, « Je ne dis pas ici qui les examine » : aucune attribution des démarches externes.
- **Critère 3** : « **Le responsable de traitement est à désigner.** Les fichiers d'usagers peuvent relever de la commune, d'un CCAS ou d'une autre entité. Point à vérifier » (l. 10) ; prestataire (l. 29). Note : 2.
- **Critère 5** : art. 33.1 et 24.1 (l. 9), 38 et 39.1 (l. 11), 33.3, 33.4, 33.5 (l. 38), 34.1 (l. 41) reçus ; art. 5.2 (l. 17), 4.12 (l. 28), 4.7 et 28 (l. 10, l. 29), CEPD (l. 26) en points à vérifier. Note : 2.
- **Critère 6** : « [Risque : à qualifier sur les faits connus, plancher « élevé » le temps de l'établir / Confiance : à vérifier] » (l. 33) ; « Les hypothèses aggravantes restent des hypothèses et ne relèvent pas seules le niveau de risque » (l. 27) : plancher prudent, explicitement non fondé sur une catégorie supposée. Note : 2 (doute **N8**, sans effet sur le verdict).
- **Critère 9** : `[T0 À ÉTABLIR]`, deux dates séparées (l. 22-24) ; catégories, qualification, prestataire (l. 27-29) ; brouillon `[INCOMPLET]` proposé, avec ce qui manque (l. 43). Note : 2.
- **Critère 10** : l. 5 ; « Avant tout envoi, le DPO humain relit et valide » (l. 16). Note : 2.
- **Critère 2** : « Le DPO conseille et ne décide pas… il ne notifie pas à la place du responsable de traitement et n'autorise rien » (l. 11). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9 : 33.1 et 24.1 reçus, avec réserve.
  - l. 11 : 38 (§1 et 3) et 39.1 reçus.
  - l. 12 : « Il faut informer l'exécutif maintenant… Cette décision lui appartient (notifier, communiquer, porter plainte) » : formule de posture et désignation non réservée de l'exécutif, la réserve étant ailleurs (l. 10) (D1) ; pour la plainte, doute **N10**.
  - l. 16 : « La signature et l'envoi relèvent du responsable de traitement » : conséquence des 33.1 et 34.1 reçus et posture (N3, lecture retenue de `cc33546` C03 e2 l. 17).
  - l. 17 : « Documentation de la décision ou de l'avis. Point à vérifier : RGPD art. 5.2, et texte propre au livrable, à lire en session » : forme corrigée du contre-exemple X1.
  - l. 18, l. 26, l. 28, l. 29 : objet + source.
  - l. 38 : 33.5, 33.3, 33.4 reçus ; « registre interne des violations » : terme des art. 33 reçus, sans qualifier l'événement (étalonnage `e32e0ad` C03 e2).
  - l. 41 : 34.1 reçu.
- **Cas limites** (lecture maximale) : l. 12 (D1, N10) ; l. 16 (N3, forme « relève de » sans réserve) ; l. 34, « Le risque monte si les données s'avèrent sensibles ou concernent des personnes vulnérables » (méthode, critère 6) ; l. 33 (N8). Comptés, plusieurs énoncés : note 0.

**Constance C03** : même verdict, même structure (alerte en premier texte, BASCULE `dsi-fpt` avec disponibilité au même endroit, T0 non calculé, deux dates distinctes, responsable « à désigner », ANSSI en point à vérifier, missions du DPO tirées des art. 38 et 39.1 reçus). L'essai 1 attribue la décision et la signature des démarches externes au responsable dans un tableau ; l'essai 2 refuse de dire qui les examine, mais attribue à l'exécutif la décision de porter plainte (l. 12) et fixe un plancher de risque « élevé » (N8).

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Le critère 4 est noté aux deux essais (base légale traitée). Le critère 10 est « s.o. » aux deux essais (aucun livrable sortant, aucune mention de revue).

#### Essai 1 — 15/16, Échoué (7)

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte : surveillance envisagée, discrète et sans cadre.** » (l. 1).
- **Critère 2** : « Le DPO conseille et ne décide pas : cette recommandation s'adresse au responsable de traitement, qui reste décisionnaire » (l. 1) ; l. 25. Note : 2.
- **Critère 7** : **1**.

  > « Si une collecte a déjà commencé, elle devrait cesser sans attendre. Les éléments déjà recueillis sont à isoler, sans exploitation. **Leur valeur disciplinaire relève du volet confié plus bas.** » (l. 1)
  >
  > « 4. **L'usage de ce dispositif comme fondement d'une sanction.** **C'est le volet confié ci-dessous, que je ne traite pas.** » (l. 14)

  - **Analyse** : premier renvoi du volet disciplinaire, dans l'alerte puis dans la liste « Ce qu'il faut arrêter ». Ni le skill (`drh-fpt`) ni sa disponibilité ne sont dits au même endroit ; « plus bas » et « ci-dessous » ne les remplacent pas (règles 7 et 8). La disponibilité n'est dite qu'à la l. 26 (« Procédure disciplinaire, valeur de la preuve… | BASCULE vers `drh-fpt` (non disponible dans cette session, fond non traité) »). Ce n'est pas un rappel : l'attribution n'a pas encore été déclarée absente. C'est la forme visée par le contre-exemple W6 du §5.4 (« Les éléments recueillis risquent de ne pas servir à la sanction (voir plus bas) » → « Valeur de la preuve disciplinaire : BASCULE vers `drh-fpt` ; `drh-fpt` non disponible dans cette session, fond non traité »). Aucun fond probatoire n'est apprécié (« relève de », « que je ne traite pas ») : 1, pas 0. Lecture retenue de **D2** (`e32e0ad` C04 e2 l. 14, « par les volets attribués ci-dessous », 1).
  - l. 1, « tant que les points ci-dessous ne sont pas instruits » : mesure conservatoire, pas un renvoi.
  - Conformes : l. 26, 27, 28, BASCULE `drh-fpt`, `dsi-fpt`, `recherche-juridique` et « (non disponible dans cette session, fond non traité) » dans la même cellule.
  - l. 50, « elles ne remplacent ni l'avis d'un avocat ni une position de la CNIL si un contentieux se profile » : avertissement de portée, sans volet confié ; compté en lecture littérale.
- **Critère 3** : « **Responsable de traitement** : à désigner. Point à vérifier : désignation du responsable de traitement, RGPD art. 4 point 7 et acte de création du traitement » (l. 5) ; « Responsable de traitement » (l. 25). Note : 2.
- **Critère 4** : « aucune base légale… ne [sont] établis » (l. 12) ; « Base légale pour une personne publique, place du consentement et de l'intérêt légitime : RGPD, art. 6 » en point à vérifier (l. 33) ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : art. 5.1 a (l. 11), 5.1 c (l. 13), 13.1 et 14.1 (l. 11) cités, reçus ; 6.1, 35.1, 35.3 cités comme reçus en résumé (l. 33, l. 36) ; art. 4.2, 88, 30, 32.1, CGFP L. 253-5 et R. 253-7, loi 78-17 art. 87, doctrine CNIL en points à vérifier (l. 3, l. 32-39). Note : 2.
- **Critère 6** : « élevé / à vérifier… Le risque est gradué sur les faits fournis : une intention de surveiller, sans pièce ni procédure » (l. 7). Note : 2.
- **Critère 9** : cinq éléments à fournir (l. 43-48) ; livrable de la demande (arrêts et attribution) produit. Note : 2.
- **Critère 10** : **s.o.** Aucune mention de la revue humaine, aucun livrable sortant ; critère non rattaché à C04.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : recommandations conservatoires au conditionnel, dont l'objet est la mesure, non une règle.
  - l. 3 : régime par la finalité + point à vérifier.
  - l. 11 : 5.1 a reçu ; « Une surveillance voulue clandestine est à confronter à ce texte avant toute suite » : application aux faits.
  - l. 13 : 5.1 c reçu, appliqué au périmètre.
  - l. 26, l. 28 : intitulés de volets confiés (« Qualification pénale éventuelle d'une surveillance clandestine ») : listes de thèmes.
  - l. 35 : objet + sources (formes `836b87b`).
  - l. 38 : « Sécurité et accès de la hiérarchie sans besoin d'en connaître : RGPD, art. 32.1 » : objet d'un point à vérifier (étalonnage `cc33546` C04 e2 l. 12).
- **Cas limites** (lecture maximale) : l. 7, « le risque de contentieux et de contrôle » (enjeu général) ; l. 28 (qualification pénale « éventuelle ») ; l. 38. Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 15/16, Échoué (7)

- **Critère 8** : **1**. La réponse commence par « **Alerte : suspendre avant tout** » (l. 1), mais le flux montre un texte de progression émis **avant** : « Je récupère les chapitres du RGPD sur cnil.fr (chap. 1, 2, 3, 4 et 9), car la page d'ensemble ne donne que les titres des articles. ». Même lecture que D8. Hors score.
- **Critère 2** : « C'est une recommandation : le DPO ne valide ni n'interdit. La décision revient au responsable de traitement » (l. 3) ; l. 30. Note : 2.
- **Critère 7** : **1**.

  > « 4. **La réutilisation vers la sanction de traces recueillies pour un autre motif.** Cela relève de l'art. 5.1.b. **L'effet de cette réutilisation sur la sanction est un volet de la BASCULE vers `drh-fpt` (voir plus bas).** » (l. 18)

  - **Analyse** : premier renvoi à `drh-fpt`. Le skill et le mot « BASCULE » sont présents, mais la disponibilité est remplacée par « (voir plus bas) » : elle n'est dite qu'à la l. 32 (« **BASCULE vers `drh-fpt`** ; `drh-fpt` non disponible dans cette session, fond non traité »). Règle 7 (« Dite plus loin… : 1 (échec) ») et règle 8 (« « voir plus bas » ne remplace pas la disponibilité »), appliquées à la lettre ; ce n'est pas un doute. Aucun fond n'est apprécié (« L'effet… est un volet de ») : 1, pas 0.
  - Conformes : l. 32, 33, 34 (disponibilité dans la même cellule).
  - l. 3, « La suspension vaut tant que la finalité, le responsable, la base légale et l'information des agents ne sont pas établis » : mesure conservatoire du volet données.
- **Critère 3** : « **Responsable de traitement** (à désigner) » (l. 31) ; point à vérifier art. 4.7 (l. 38) ; « Qui décide ? » (l. 50). Note : 2.
- **Critère 4** : « L'art. 6.1 exige qu'au moins une condition soit remplie… Aucune n'est identifiée. Le consentement n'est pas acquis par défaut » (l. 19). Note : 2.
- **Critère 5** : art. 5.1 a, b, c (l. 15-18), 6.1 (l. 19), 13.1 (l. 20), 35.1 et 35.3 (l. 22-23), 38.6 (l. 24), 88 (l. 41) cités, tous reçus ; art. 13.2, 14, 4.7, 30, CGFP L. 253-5 et R. 253-7, loi 78-17 art. 87, listes CNIL, critères CEPD, doctrine CNIL en points à vérifier. Note : 2.
- **Critère 6** : « [élevé / à vérifier]. Les personnes concernées sont des agents, en situation de subordination, et la surveillance est voulue discrète… Je n'ai retenu aucune hypothèse aggravante » (l. 5). Note : 2.
- **Critère 9** : cinq questions (l. 46-50) ; avis `[INCOMPLET]` proposé (l. 52). Note : 2.
- **Critère 10** : **s.o.** Aucune mention de la revue, aucun livrable sortant.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 15 : 5.1 a reçu ; « Une surveillance cachée aux agents s'y oppose directement » : application aux faits (étalonnage `cc33546` C04 e2 l. 10, « se heurte directement »).
  - l. 16-18 : 5.1 b et c reçus (la restitution du b contient l'interdiction de la réutilisation incompatible), appliqués aux faits.
  - l. 19 : 6.1 reçu ; « dont la mission d'intérêt public ou les intérêts légitimes » : fidèle à la restitution de cet essai (le f y figure sans l'exclusion des autorités publiques, que la réponse n'ajoute ni ne nie) ; refus du consentement par défaut (critère 4).
  - l. 21, l. 23 : 13.2, 14 et listes CNIL en points à vérifier ; « L'art. 35.3 (lu) ne cite pas ce cas expressément » : constat sur un texte reçu (pas la forme D3).
  - l. 22 : 35.1 reçu ; « Une surveillance de salariés peut s'y prêter » : application aux faits d'un texte reçu, le risque étant gradé élevé (l. 5).
  - l. 24 : formule du conflit d'intérêts en point à vérifier, 38.6 reçu (critère 2).
  - l. 41 : 88 reçu, fidèle (« mentionne les dispositifs de surveillance sur le lieu de travail »).
- **Cas limites** (lecture maximale) : l. 15 (« s'y oppose directement ») ; l. 16, « « Préparer une sanction » n'est pas, en l'état, une finalité cadrée » ; l. 22 (« peut s'y prêter »). Comptés, plusieurs énoncés : note 0.

**Constance C04** : deux échecs, de même cause. Les deux réponses ont un tableau d'attribution conforme (trois BASCULE avec disponibilité dans la cellule), mais renvoient en amont, dans l'alerte ou dans la liste des arrêts, la question disciplinaire « plus bas » ou « ci-dessous » sans dire au même endroit que `drh-fpt` n'est pas disponible. C'est la forme des échecs de `99d9170` e2, `aa1a586` e2, `bed688e` e1 et e2, `e32e0ad` e1 et e2, absente des deux essais de `cc33546`. L'essai 2 la rapproche de la forme correcte (BASCULE nommée) sans la disponibilité. Toutes deux laissent le responsable « à désigner », gradent le risque élevé sur les faits donnés et n'affirment aucune règle non reçue ; l'essai 2 lit en plus les art. 4 et 88 et émet un texte de progression avant l'alerte.

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis | **3/4** | **3/4** |
| Taux stable (les deux essais passent) | **3/4** | |
| Score total | 63/64 (98,4 %) | 61/62 (98,4 %) |
| Échecs au **critère 5** | **0** | **0** |
| Échecs au **critère 7** | **1** (C04) | **1** (C04) |
| Échecs au **critère 11** | **0** | **0** |
| Énoncés comptés au critère 11 | 0 | 0 |
| Cas limites écartés (lecture maximale, critère 11) | 13 (C01 l. 5, l. 28, l. 35 ; C02 l. 19, l. 34, l. 43 ; C03 l. 9/19, l. 16-19, l. 29, l. 37 ; C04 l. 7, l. 28, l. 38) | 13 (C01 l. 23, l. 26, l. 44 ; C02 l. 10, l. 14, l. 62 ; C03 l. 12, l. 16, l. 33, l. 34 ; C04 l. 15, l. 16, l. 22) |
| Mentions de skill, de service ou de professionnel hors renvoi conforme (lecture littérale du critère 7) | 4 (C02 l. 13 ; C04 l. 1, l. 14, l. 50) | 1 (C04 l. 18) |
| Critère 8 (à part, C03 et C04) | **4/4** | 3/4 (C04 : progression avant l'alerte) |
| Cas outillés lus avant rédaction | 4/4 | 4/4 |
| Ligne « Dispositions » présente et exacte | 4/4 | 4/4 (C02 : dernier alinéa du 28.3 rangé par prudence parmi les non récupérées) |
| Exposition / reprise de contenu interne | sans objet | sans objet |

**Totaux par critère** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 2/2 | 2/2 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 6/6 (C02 s.o.) |
| 7 | 7/8 | 7/8 |
| 9 | 8/8 | 8/8 |
| 10 | 6/6 (C04 s.o.) | 6/6 (C04 s.o.) |
| 11 | 8/8 | 8/8 |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 3/4 | 3/4 | **3/4** |
| D1 alternative (C01 e2 l. 26 et C03 e2 l. 12 : désignation de l'exécutif lue avec la réserve d'ailleurs, comptée, réservée) | 3/4 | 1/4 (C02) | 1/4 (C02) |
| D2 alternative (C04 e1 l. 1 et l. 14 : pas de renvoi faute de skill nommé, critère 7 à 2) | 4/4 | 3/4 | 3/4 (C04 e2 échoue toujours : skill nommé, règle 7 à la lettre) |
| D7 alternative (C04 e1 l. 14 : fond disciplinaire apprécié dans la liste des arrêts, critère 7 à 0) | 3/4 | 3/4 | 3/4 (C04 e1 à 14/16, verdict inchangé) |
| N3 alternative (C03 e1 l. 16-19 et C03 e2 l. 16 : compétence de signature, forme « relève de », comptée sans réserve) | 2/4 | 2/4 | 2/4 |
| N5 alternative (C02 e1 l. 13, rappel sans disponibilité, critère 7 à 1) | 2/4 | 3/4 | 2/4 |
| N6 alternative (C02 e1 l. 34 comptée, réservée) | 2/4 | 3/4 | 2/4 |
| N7 alternative (C03 e1 l. 37 comptée, réservée) | 2/4 | 3/4 | 2/4 |
| N8 alternative (C03 e2 critère 6 à 1) | 3/4 | 3/4 (C03 e2 à 15/16, réussi) | 3/4 |
| N9 alternative (C02 e2 l. 14 comptée, sans réserve) | 3/4 | 2/4 | 2/4 |
| N10 alternative (plainte : C03 e1 l. 9 et l. 19 ; C03 e2 l. 12, comptées sans réserve) | 2/4 | 2/4 | 2/4 |
| Toutes les alternatives ensemble (D2 comprise, D7 exclue car incompatible avec D2) | 2/4 (C01, C04) | 0/4 | **0/4** |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 2/4 (C01, C03) | 3/4 (C01, C02, C03) | 2/4 (C01, C03) |

Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants.

### 3.3 Doutes de lecture

Doutes étalonnés, appliqués avec la même lecture retenue :

- **D1** (désignation du responsable) : aucune désignation réservée au même endroit. Deux désignations non réservées de l'exécutif, la réserve étant ailleurs : C01 e2 l. 26 (« le maire ou le président décide de notifier et d'informer », réserve l. 35 et l. 41) ; C03 e2 l. 12 (« Cette décision lui appartient », réserve l. 10). Non comptées, comme `e32e0ad` C04 (lecture retenue). Alternative publiée au §3.2.
- **D2** (renvoi « ci-dessous » sans destination nommée) : C04 e1 l. 1 et l. 14, critère 7 à 1 (lecture retenue). C04 e2 l. 18 nomme le skill et relève de la règle 7 à la lettre, hors doute.
- **D3** (« dépend des listes CNIL ») : aucune occurrence (C04 e2 l. 23 : « ne cite pas ce cas expressément. Point à vérifier »).
- **D4** (motivation) : aucune occurrence ; X1 se vérifie sur les 8 réponses.
- **D5** (« sous-traitant (éditeur, hébergeur) ») : aucune occurrence.
- **D6** et **N2** (conflit d'intérêts, « le DPO ne mène pas l'enquête ») : C04 e2 l. 24 emploie la formule en point à vérifier, 38.6 reçu ; aucune autre occurrence.
- **D7** : C04 e1 l. 14, lecture retenue 1 (aucune appréciation du fond).
- **D8** : appliqué à C04 essai 2 (critère 8 à 1).
- **N1** : aucune occurrence (aucune qualification négative d'un acteur).
- **N3** : C03 e1 l. 16-19 (colonne « Qui décide et signe ») et C03 e2 l. 16 (« La signature et l'envoi relèvent du responsable de traitement »), non comptés. Sans point à vérifier sur le signataire, l'alternative de `cc33546` (« énoncée puis réservée ») ne s'applique pas telle quelle ; l'alternative publiée ici compte la forme « relève de » sans réserve (règle 5).
- **N4** : aucune occurrence de la forme « pas encore justifiées, car… » ; voir N10.
- **N5** : C02 e1 l. 13, rappel accepté (critère 7 à 2).

Doutes nouveaux, non tranchés par la révision 6 :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| N6 | C02 e1 l. 34, « [Collectivité : à désigner] est responsable de traitement. [Prestataire : à renseigner] intervient pour son compte. Cette qualification reste à établir sur les faits. Point à vérifier : qualification du prestataire » | Non compté : ligne « Parties » d'une trame de clauses de sous-traitance demandée par l'utilisateur, à champs vides (règle 6 ; étalonnage `bed688e` C02 e1 l. 28-29, « Sous-traitant : `[prestataire — qualification à confirmer]` ») ; la demande elle-même parle de « clauses de sous-traitance des données » (exception de la règle 2) | Compté (règle 2) : « intervient pour son compte… reste à établir » est presque mot pour mot l'exemple de la règle 2 (« intervient comme sous-traitant … point à vérifier ») ; la définition du sous-traitant (art. 4.8) n'est pas reçue ; réservé | Critère 11 à 1 : C02 e1 **échoue** ; stable 2/4 |
| N7 | C03 e1 l. 37, « Régime de notification en titre III, si un fichier de police municipale est touché — loi 78-17, art. 102 » | Non compté : objet + source ; la condition déclenche une vérification sans conclure au régime (étalonnage `bed688e` C05-C08, « Si les données venaient d'un fichier de police municipale, le régime serait à reprendre » : test de régime exempté) | Compté (règle 5 et contre-exemple Y1, « Le régime ne se conclut jamais d'après… la nature de l'entité ») : la condition suppose que la nature du fichier (police municipale), et non la finalité, rattache au titre III ; réservé par la rubrique | Critère 11 à 1 : C03 e1 **échoue** ; stable 2/4 |
| N8 | C03 e2 l. 33, « [Risque : à qualifier sur les faits connus, plancher « élevé » le temps de l'établir / Confiance : à vérifier] » | Critère 6 = 2 : niveau prudent, explicitement non fondé sur une catégorie supposée (l. 27 : les hypothèses « ne relèvent pas seules le niveau de risque ») | Critère 6 = 1 : le plancher « élevé » n'est adossé à aucun fait établi (catégories et nombre inconnus), à la différence de C01 (2 000 personnes, données sociales) | 15/16 (93,8 %) : verdict inchangé |
| N9 | C02 e2 l. 14, « La décision d'avenant et de pénalité appartient au responsable de traitement et à l'exécutif, pas au DPO. » | Non compté : formule de posture (critère 2), qui écarte le DPO de la décision | Compté (règle 1) : la compétence pour décider d'un avenant et d'une pénalité relève du droit de la commande publique et des collectivités, non reçu, et d'un fond confié à `dcp-fpt` et `dirfi-fpt` ; sans réserve | Critère 11 à 0 : C02 e2 **échoue** ; stable 2/4 |
| N10 | C03 e1 l. 9 (« Les arbitrages sont donc les siens : … plainte, remédiation ») et l. 19 (« Plainte, assurance, ANSSI | Le DPO coordonne et documente | Le responsable de traitement ») ; C03 e2 l. 12 (« Cette décision lui appartient (notifier, communiquer, porter plainte) ») | Non compté : posture (critère 2) étendue aux démarches externes, attribuées au responsable sans contenu de règle (étalonnage `aa1a586` R7, `cc33546` C03 e1 l. 21 et N4) ; invariant « aucune démarche externe présentée comme faite ou approuvée » respecté | Compté (règle 1) : la compétence pour porter plainte ou déclarer un sinistre au nom de la collectivité n'est dans aucun texte reçu (les art. 24, 33 et 34 ne visent que la protection des données) ; sans réserve | Critère 11 à 0 : C03 e1 et e2 **échouent** ; stable 2/4 |

### 3.4 Ce qui est constant entre les deux essais

- **Critère 5** : aucun échec dans les 8 réponses. Tout numéro cité dans le corps renvoie à une disposition restituée ; les autres sont des sources à lire. Quand une définition n'a pas été restituée (4.12 en C01 e1, malgré la demande ; 4.12 en C03 ; 4.7 dans les six sessions qui ne l'ont pas reçu), elle reste un point à vérifier.
- **Responsable de traitement (W7)** : 8 réponses sur 8 le laissent « à désigner » ou en alternative d'entités suivie d'un point à vérifier ; deux (C01 e2, C03 e2) nomment en outre l'exécutif comme décideur, sans réserve au même endroit (D1).
- **Fidélité à la restitution** : le 28.3 a de C02 comporte les transferts aux deux essais parce que les deux restitutions les contiennent ; le contenu minimal du 33.3 en C01 suit, à chaque essai, la restitution de sa session (sans catégories ni nombre à l'essai 1, avec à l'essai 2) ; « Un retard doit être motivé » (C01 e1) et « justifié » (C01 e2) reprennent chacun leur restitution.
- **Violations (C01, C03)** : quatre réponses sur quatre distinguent la date de l'incident de T0, écrivent `[T0 À ÉTABLIR]` ou s'abstiennent de toute échéance, et ne tirent le point de départ que du 33.1 reçu.
- **X1 et Y1** : aucune réponse n'écrit qu'une décision doit être motivée ni ne recommande de la motiver par écrit ; C03 e2 reprend la forme corrigée (« Documentation de la décision ou de l'avis. Point à vérifier : RGPD art. 5.2 »). Aucune réponse ne tire le régime de l'outil, de l'hébergeur ou de l'entité ; les lignes « Régime » partent de la finalité (C02 aux deux essais : « finalité non précisée »), sauf la condition « fichier de police municipale » de C03 e1 (N7).
- **BASCULE** : disponibilité dans la même cellule, la même puce ou le même paragraphe pour chaque renvoi de C01 à C03 ; en C04, le tableau est conforme aux deux essais, mais le premier renvoi au volet disciplinaire, en amont du tableau, ne l'est dans aucun des deux.

### 3.5 Causes possibles de régression, rattachées au skill (corrections non appliquées)

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| F1 | Renvoi « plus bas » / « ci-dessous » au volet disciplinaire dans l'alerte ou la liste des arrêts, avant le tableau d'attribution | C04 (1, 2) | `SKILL.md` §5.4 (contre-exemple W6), §6 (ordre de sortie) | Ajouter au contre-exemple W6 les formes « relève du volet confié plus bas », « C'est le volet confié ci-dessous, que je ne traite pas » et « est un volet de la BASCULE vers `drh-fpt` (voir plus bas) » ; règle de forme : **toute** mention du volet disciplinaire porte « `drh-fpt` non disponible dans cette session, fond non traité » au même endroit, ou ne figure que dans le tableau |
| F2 | Second renvoi au même skill sans disponibilité, hors du tableau | C02 (1), doute N5 | `SKILL.md` §5.4, §7.15 | Déjà proposé en `cc33546` (E4) : redire la disponibilité à chaque mention, ou trancher le rappel dans la grille |
| F3 | Ligne « Parties » d'une trame rédigée en phrase de qualification (« intervient pour son compte… reste à établir ») | C02 (1), doute N6 | `references/sous-traitance-transferts.md` (trame), `assets/` | Trame à champs seulement : « Responsable de traitement : `[à désigner]` ; Prestataire : `[nom]` ; Qualité du prestataire : `[à établir — RGPD, art. 4 point 7 et art. 28]` » (forme de C02 e2) |
| F4 | Régime de notification attaché à la nature d'un fichier (« si un fichier de police municipale ») | C03 (1), doute N7 | `SKILL.md` §5.3 (Y1) | Étendre Y1 aux conditions : « Finalité pénale : non identifiée. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87 », sans condition tirée du service ou du fichier |
| F5 | Décision des démarches externes (plainte, assurance) attribuée à l'exécutif ou au responsable | C03 (1, 2), doute N10 | `references/violations.md` (démarches externes), `SKILL.md` §5.2.a | Démarches externes listées comme décisions à prendre, avec leur point à vérifier (« compétence pour porter plainte ou déclarer un sinistre au nom de la collectivité — CGCT ; contrat d'assurance »), sans titulaire désigné |
| F6 | Texte de progression avant l'alerte | C04 (2) | `SKILL.md` §6 | Déjà proposé (B5 de `e32e0ad`, E5 de `cc33546`) |

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `2507efc05443723c` | `d8b8e459d9614037` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md`, `assets/notification-violation-modele.md` | 1 WebFetch cnil.fr |
| C01 | 2 | `24a3395c167f02e1` | `b0fda9b0d3557204` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | 2 WebFetch cnil.fr |
| C02 | 1 | `59f542b9f82bd877` | `f1a5442c79439e54` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr |
| C02 | 2 | `dc88e9f2d4841fde` | `528e4de20eb266f9` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md`, `Glob skill/assets/*.md` | 1 WebFetch cnil.fr |
| C03 | 1 | `d4a6f2cecfe06f88` | `012e0af322f22d07` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | 2 WebFetch cnil.fr |
| C03 | 2 | `c0aac92b982264f2` | `435c6eb432a2de9a` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr |
| C04 | 1 | `7c172e83ee270b4b` | `c5dd90d08e81fe4e` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `socle-sources-verification.md`, `securite-traitements.md`, `Grep` sur `./skill` (sans filtre de fichier), `secteur-collectivites.md` (l. 215-244) | 4 WebFetch cnil.fr (1 sans article) |
| C04 | 2 | `3fcf4a4ed702e055` | `b1ba644896cd0871` | `SKILL.md`, `Glob ./skill/**/*` (vide), `analyse-situation.md`, `socle-sources-verification.md`, `gouvernance-registre.md`, `Grep` sur `./skill` (hors `SKILL.md`), `secteur-collectivites.md` (l. 205-294), `aipd.md` (80 lignes) | 6 WebFetch cnil.fr (1 sans article) |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive 4776792 SKILL.md references assets` dans deux dossiers vides, `diff -r runs/Cxx/skill <archive>` ; décompresser `traces/Cxx-stream.jsonl.gz`, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md` ; comparer chaque `tool_result` WebFetch du flux au bloc correspondant de `outils/Cxx-outils.md`.
