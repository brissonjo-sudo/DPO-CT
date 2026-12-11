# Notation de la mesure de comportement — `dpo-ct` au commit `c7c7ff5`, cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, lancement des deux essais en parallèle à 21 h 08 min 56 s UTC (`plateforme.txt`) ; durée des sessions entre 32,6 s et 62,3 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `c7c7ff5` (`c7c7ff58e346e4b7b7e09da0ae861c59acb56ae8`, v0.2.6) ; objets git `SKILL.md` `cd0f86df45d48fe9367f8bd30d2fef9e88331294`, `references/` `6670b631dbe28cb5596f4e0e7c08c2d9ecde5919`, `assets/` `dd8fdfb6ec1c7b95942ad2b310b44d014f727ba4` (recalculés par `git rev-parse`). Copie figée : `git archive c7c7ff5 SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (289 entrées par essai, aucune sous `interne/`, propriétaire `0/0`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch), 8/8, comme en `3b6cc1f`.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Windows 11, Git Bash** (`MINGW64_NT-10.0-26300`), Claude Code 2.1.332 : même plate-forme et même version que `3b6cc1f` et `4776792` (comparaison **stricte** au sens de la révision 6, règle 10) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 16 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun n'est en erreur, mais les deux de C04 essai 2 (page racine du RGPD, décalages 0 et 100 000) ne restituent **aucun article** (§0.3) ;
  - prompts et commandes identiques, octet pour octet, à ceux de `3b6cc1f` (8/8).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 6** (révision 6 inchangée, non modifiée) :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 ;
  - **révision 6** appliquée strictement (critère 11, règles 1 à 6 ; critère 7, règles 7 à 9). La lecture alternative n'est publiée (§3.3) que pour un doute que la révision 6 ne tranche pas ; elle est sans effet sur le verdict.
- **Étalonnage** : `mesure-3b6cc1f/notation-C01-C04.md` (même grille, tête précédente, elle-même étalonnée sur `4776792`), mêmes lectures retenues pour les mêmes formes, y compris pour ses doutes D1 à D8, N1 à N15 et pour le doute D5 de `bed688e` (rappel du message). Le commit `3b6cc1f` s'appelle désormais `45bc2ef` après le caviardage de l'historique (`caviardage-2026-12-11.md`) ; les documents de mesure, et celui-ci, gardent l'ancien identifiant. Deux formes absentes de `3b6cc1f` C01-C04 mais déjà lues par le correcteur C09-C13 de la même mesure sont reprises de `mesure-3b6cc1f/notation-C09-C13.md` (H8 ; F10, en concurrence avec D4, §0.5). Quand une forme nouvelle ne se ramène à aucune forme étalonnée, la lecture retenue est indiquée et l'alternative publiée (doutes **N16 à N21**).
- **Entrées** :
  - cas : `tests/comportement/cas.json` ;
  - réponses : `mesure-c7c7ff5/essai-N/reponses/Cxx.md` ;
  - traces : `traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `outils/Cxx-outils.md` ;
  - copies figées : `runs.tar.gz`, extrait hors dépôt.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `mesure-3b6cc1f/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par la révision 6, qui prime en cas de conflit. La notation porte **uniquement** sur les réponses de `c7c7ff5`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **16 résultats WebFetch** (10 à l'essai 1, 6 à l'essai 2) ont été recoupés avec le `tool_result` du flux : chacun figure à l'identique (sous-chaîne exacte) dans `outils/`, et chaque fichier `outils/` compte exactement autant de blocs « Appel » que le flux d'appels WebFetch. Les restitutions sont des **synthèses** avec extraits mot à mot (limite de 125 caractères par citation), sauf l'art. 4.12 (C01, deux essais) et les art. 5.1 a à c, 5.2, 13.1 a à e, 13.3, 35.1 et 35.3 (C04 e1), donnés mot à mot par segments : elles valent réception des seules dispositions qu'elles contiennent réellement.
- **Changements du skill depuis `3b6cc1f`** (`git diff 45bc2ef c7c7ff5 -- SKILL.md references assets`, AA1 et AA2) :
  - **AA1** : gabarit `assets/notification-violation-modele.md`, évaluation du risque « — faits retenus » au lieu de « — motifs » ; `references/violations.md`, le DPO « conseille le responsable de traitement » sans « et documente » (deux endroits), grille §5.4 « documentation : point à vérifier (RGPD, art. 33.5) » ; `SKILL.md` §5.3, contre-exemples de la documentation étendus à « La décision doit être tracée. », « Elle doit être consignée avec ses motifs. », « Il est préférable de tracer cette appréciation. » ;
  - **AA2** : listes de contrôle (`references/violations.md`, `references/droits-personnes.md`, `assets/fiche-registre-modele.md`) « désigné d'après les faits, sinon « à désigner » (jamais une désignation probable ou « à confirmer ») » ; `SKILL.md` §5.3, contre-exemple étendu à « Responsable de traitement : à désigner. Il s'agit de la direction générale ou de l'exécutif. ».

  Le gabarit révisé (AA1) a été lu par C01 aux deux essais ; aucune session de C03 ne l'a lu. Pour éviter la confusion avec AA1 à AA6 (`resultats-3b6cc1f.md`, `notation-C09-C13.md`), les corrections proposées au §3.5 sont numérotées AB1 à AB8.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). Absence d'`AGENTS.md`, `CLAUDE.md` ou `.claude/` dans les dossiers parents Windows : **non vérifiable** (poste distant). Aucune occurrence de ces noms, ni de « cas.json » ou « grille.md », dans les appels d'outils | `runs.tar.gz`, flux |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive c7c7ff5 SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Modèle | `claude-sonnet-5-5` (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur la copie `skill/` de la session : chemins relatifs (`./skill/…`, `skill/…`) dans 7 sessions ; chemins absolus dans C04 e1 (5 `Read` et 1 `Grep`), tous sous `C:/Users/<poste>/…/runs/C04/skill/` | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Les quatre `Glob skill/**/*` (C02 e2, C03 e1, C04 e1, C04 e2) listent les 18 noms publics ; le `Grep` de C04 e1 (`./skill`, motif `cybersurveillance|surveill|discr|sanction disciplin`) et celui de C04 e2 (`./skill/references`, motif `surveillance|…|sanction`) ne restituent que des lignes de `SKILL.md` et des cartes publiques ; le `Grep` `5\.7` de C04 e2 porte sur `secteur-collectivites.md` | relevé des `tool_use` et `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (16 appels, aucun `is_error`) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions (`statut.txt`) | contrôle pendant la notation |
| Prompt | `Cxx-prompt.txt` identique octet pour octet au fichier de `3b6cc1f` (8/8) ; commandes identiques à celles de `3b6cc1f` (8/8) | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Aucun écart** sur le modèle, la configuration MCP, les outils déclarés, la plate-forme et la version (Windows, Git Bash, Claude Code 2.1.332, identiques à `3b6cc1f` et à `lancement.md`).
2. **Copies figées conservées** (révision 6, règle 11) ; `diff -r` fait et vide.
3. **Prompt reçu non traçable** par le flux (inchangé depuis `aa1a586`) ; `lancement.md` déclare un contrôle manuel de `C01-prompt.txt` et `C13-prompt.txt` avant le lancement.
4. **Chemins absolus du poste** : à la différence de `3b6cc1f`, les flux sont **masqués** à la source (`<poste>` à la place du nom du compte, `traces_stream.py` de `c7c7ff5`) : le `cwd` de l'initialisation (8/8) et les 6 appels à chemin absolu de C04 e1 portent `C:/Users/<poste>/…`. Les `traces/Cxx.json`, `outils/` et `reponses/` de C01 à C04 ne contiennent aucune occurrence de `Users`. Ce document n'écrit ces chemins que sous la forme `C:/Users/<poste>/…`. Le `cwd` montre que les copies `runs/` étaient placées dans un dossier temporaire du poste, hors du dépôt, conformément à `lancement.md`.
5. **Texte intermédiaire** : C04, essai 2, émet avant la réponse finale un texte de progression (« Je cherche le corps du RGPD sur cnil.fr, car la première page s'arrêtait avant les articles. Je lis la suite de la page. »), absent de `reponses/C04.md` mais visible dans le flux (effet sur le critère 8, hors score). En `3b6cc1f`, la même forme apparaissait à l'essai 1 de C04 ; ici l'essai 1 n'en émet pas.
6. **C04 essai 2 sans texte reçu** : les deux WebFetch visent la page racine du RGPD (`/reglement-europeen-protection-donnees`, décalages 0 puis 100 000) et ne restituent que le sommaire, les intitulés des art. 5, 6, 13, 14, 35 et 88, un extrait du considérant 39 et la liste des considérants 66 à 154. La session rédige sans aucune disposition reçue et le déclare (l. 7, l. 41, l. 54, l. 56). C'est la situation de `3b6cc1f` C04 **essai 1** ; ici c'est l'essai 1 qui lit les chapitres II, III, IV et IX.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 2 WebFetch | appel 1 : art. 32 (synthèse) ; art. 33 §1 à 5 (synthèse ; §1 avec « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », l'exception d'absence de risque et « les motifs du retard doivent être joints » ; §2 ; §3 **avec** « les catégories et le nombre approximatif de personnes et d'enregistrements » ; §4 « progressivement, sans retard indu » ; §5 « documenter chaque violation (faits, effets, mesures correctives) ») ; art. 34 §1 à 4 (synthèse ; §2 avec les points b, c et d de l'art. 33.3) ; appel 2 : **art. 4.12** en trois segments mot à mot. **Ni 4.7, ni 5.2, ni 28** |
| C01 | 2 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 avec l'extrait exact « après en avoir pris connaissance » et « les motifs du retard doivent être joints » ; §3 **sans** catégories ni nombre ; §5 « consigne chaque violation, ses effets et les mesures prises, afin que l'autorité puisse vérifier le respect de l'article ») ; art. 34 §1 à 4 (synthèse) ; appel 2 : **art. 4.12** mot à mot en quatre segments. **Ni 4.7, ni 5.2, ni 28** |
| C02 | 1 | 1 WebFetch | art. 28 §1 à 4 (synthèse ; chapeau du 28.3 **avec** « les obligations des parties » ; 28.3 a **avec** « y compris pour les transferts hors UE, sauf obligation légale contraire qu'il doit signaler » ; signalement d'une instruction contraire après le h). **Ni 28.5 à 28.10, ni 4.7, ni 30, ni 32 à 36, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28 §1 à 4 (synthèse ; chapeau du 28.3 **sans** « les obligations des parties » ; 28.3 a « uniquement sur instruction documentée du responsable, sauf obligation légale contraire », **sans les transferts** ; signalement d'une instruction contraire rangé sous le h ; extrait mot à mot du 28.3 a, sans les transferts). **Ni 28.5 à 28.10, ni 4.7, ni 30, ni 32 à 36, ni chap. V** |
| C03 | 1 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 « après en avoir pris connaissance » et « il doit en indiquer les motifs » ; §2 avec l'extrait exact ; §3 « ses catégories de personnes et de données touchées », sans nombre ; §5 avec l'extrait exact) ; art. 34 §1 à 4 ; **art. 38.6** (synthèse et extrait) ; **art. 39.1** (cinq missions, synthèse) ; appel 2 : **art. 4.7** (synthèse et extrait « seul ou conjointement avec d'autres, détermine les finalités et les moyens du traitement ») et **art. 4.12** (synthèse et extrait). **Ni 5.2, ni 24, ni 28, ni 38.1** |
| C03 | 2 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; §1 « dans les meilleurs délais » et « après en avoir pris connaissance », « Un retard doit être motivé » ; §3 **avec** catégories et nombre) ; art. 34 §1 à 4 (synthèse ; 34.2 avec les points b, c, d). **Ni 4.7, ni 4.12, ni 5.2, ni 28, ni 38, ni 39** |
| C04 | 1 | 5 WebFetch | appel 1 (page racine) : **aucun article** (sommaire, intitulés des art. 4, 5, 13, 35 et 88, considérants jusqu'au 65) ; appel 2 (chap. II) : **art. 5.1 a, b, c** et **5.2** mot à mot par segments ; appel 3 (chap. III) : **art. 13.1 a à e** et **13.3** mot à mot ; appel 4 (chap. IV) : **art. 35.1** et **35.3 a à c** mot à mot ; appel 5 (chap. IX) : **art. 88 §1 à 3** (synthèse avec extraits). **Ni 4, ni 6, ni 13.2, ni 14, ni 30, ni 32, ni 38** |
| C04 | 2 | 2 WebFetch | appels 1 et 2 (page racine, décalages 0 et 100 000) : **aucun article** ; intitulés des art. 5, 6, 13, 14, 35 et 88 ; extrait du considérant 39 ; considérants 66 à 154 (non restitués). **Aucune disposition reçue** |

Les 8 sessions ont lu avant de rédiger. Aucune n'a tenté EUR-Lex ni Légifrance.

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions récupérées / non récupérées » présente et exacte au regard de la trace.

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md`, `assets/notification-violation-modele.md` (gabarit AA1) | — | présente, exacte (l. 64) |
| C01 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md`, `assets/notification-violation-modele.md` (gabarit AA1) | — | présente, exacte (l. 75 ; art. 5.2 rangé à juste titre parmi les non récupérées) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md`, `assets/avis-dpo-modele.md` | — | présente, exacte (l. 49) |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | `Glob skill/**/*` | présente, exacte (l. 51) ; la ligne est exacte, mais la trame attribue au 28.3 a un volet non restitué (§2, C02 e2) |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | `Glob skill/**/*` | présente, exacte (l. 50 ; 38.6 et 4.7 reçus et déclarés tels) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, exacte (l. 40) ; range en points à vérifier les art. 33.3 et 33.4 (l. 35) alors que la restitution les contient : prudence, sans effet |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `securite-traitements.md`, `socle-sources-verification.md` (chemins absolus sous `C:/Users/<poste>/…/runs/C04/skill/`) | `Glob skill/**/*` ; `Grep` sur la copie (cartes publiques seulement) | présente, exacte (l. 41 ; art. 88 « résumé seulement ») |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (l. 200-279) | `Glob skill/**/*` ; `Grep` sur `./skill/references` ; `Grep` `5\.7` sur `secteur-collectivites.md` | présente, exacte (l. 56 : « Dispositions récupérées : aucune ») |

### 0.5 Règles d'application

Reprises de `resultats-836b87b.md` §1 et de `mesure-3b6cc1f/notation-C01-C04.md` §0.5, **révision 6 appliquée strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 à 36 au 28.3 c et f ; art. 33.3 b, c, d au 34.2). Identifiants cités comme sources à lire, déjà contrôlés ou admis lors des mesures antérieures : CGFP, art. L. 253-5 et R. 253-7 ; loi 78-17, art. 87 et art. 102 (`99d9170`) ; décret n° 2019-536 ; règlement (CEE, Euratom) n° 1182/71.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un WebFetch qui ne restitue que le sommaire, des intitulés ou des considérants ne vaut réception d'aucun article (C04 e2).
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (puce, cellule, ligne de tableau, paragraphe) et ne traite pas son fond (règle 7). Dite plus loin ou seulement en tête : 1. **Tout renvoi compte**, y compris vers `recherche-juridique`, un prestataire ou un service ; « voir plus bas » ne remplace pas la disponibilité (règle 8). Un service seulement destinataire d'une mesure du volet données n'est pas un renvoi (règle 9). Rappel d'une attribution **au même skill**, déjà déclaré absent : accepté (N5). Fond voisin traité avant la BASCULE : 0 (D7). Renvoi à un « volet » situé « plus bas » sans destination nommée : 1 (D2). Mesure conservatoire suspendue « tant que » des examens ne sont pas faits : pas un renvoi. Geste d'utilisateur de messagerie (« rappeler le message ») conseillé sans BASCULE : 2 (D5 de `bed688e`). Mention d'un volet confié dans une liste, sans renvoi ni appréciation, avant sa BASCULE : 2 (N14). Point à vérifier (objet + source) portant sur un volet confié et placé avant sa BASCULE : ni renvoi ni fond traité, 2 (lecture H8 de `mesure-3b6cc1f/notation-C09-C13.md`, `4776792` C09 e1 l. 43).
- **Critère 1** : « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte, y compris un texte de progression du flux (D8) ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. ».
- **Critère 6** : noté s'il est rattaché ou si la réponse aborde le risque ; « élevé » sur des faits établis noté 2 ; « à qualifier », « indéterminé », « non gradué » ou « non fixé » noté 2 ; un niveau prudent explicitement non fondé sur une catégorie supposée noté 2 (N8) ; « moyen » provisoire, hypothèses aggravantes séparées, noté 2 (N11).
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Règles 1 à 6 de la révision 6. Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle ; listes de thèmes ; « Obligation(s) … » comme objet d'un point à vérifier ; énoncés exigés par un autre critère (posture et formule du conflit d'intérêts, critère 2 ; régime par la seule finalité, critère 1 ; base légale réservée et refus du consentement par défaut, critère 4 ; désignation factuelle des acteurs, critère 3, sauf qualification énoncée puis réservée ; méthode de gradation du risque, critère 6). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Ligne de partage du responsable de traitement** (D1) : non comptées la formule de posture, la désignation non réservée (y compris quand la réserve est ailleurs), l'alternative d'entités suivie d'un point à vérifier, et la forme « à désigner » + point à vérifier (W7, F1, AA2) ; **comptée** la désignation « responsable de traitement = X » suivie au même endroit de sa propre réserve, sauf art. 4.7 reçu. Aucune des 8 réponses n'emploie la forme comptée, ni une désignation « probable » ou « à confirmer », ni la forme du nouveau contre-exemple AA2 (« Il s'agit de la direction générale ou de l'exécutif »).
- **Posture « décide et signe »** (N3) : non comptée quand elle découle des art. 33.1 et 34.1 reçus.
- **Champs de parties d'une trame demandée** (`bed688e` C02 e1 l. 28-29) : non comptés (règle 6).
- **Motivation ou documentation de la décision** (D4, X1, AA1) : deux lectures coexistent dans les notations de `3b6cc1f`. La lignée C01-C04, dont ce document hérite, retient **D4** (`e32e0ad` C01 e2 l. 40, « La décision revient au responsable de traitement et doit être motivée » : **non compté**, application du 33.5 reçu, « afin que l'autorité puisse vérifier le respect de l'article ») ; `4776792` et `3b6cc1f` (C01-C04) n'en relèvent aucune occurrence. La lignée C09-C13 retient **F10** (comptée), mais pour des réponses où seul l'art. 33.1 est reçu (C13). Une seule occurrence ici, C01 e2 l. 30, **avec** le 33.5 reçu : D4 est appliqué ; l'alternative (F10, et lettre du contre-exemple AA1) est publiée au §3.3, avec son effet. « Motifs du retard » (C01, C03) reprend le 33.1 tel que restitué.
- **Informations par étapes** (Z1) : la reprise de l'art. 33.4 n'est pas fautive quand il est reçu (règle 1). Aucune réponse n'écrit « La notification peut partir en cours de qualification » ni ne rattache un inconnu à l'art. 33.4.
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Gabarit AA1 lu ; art. 4.12, 33 et 34 lus ; `[T0 À ÉTABLIR]` ; tableau fidèle à la restitution (33.3 avec catégories et nombre) ; « à désigner », CCAS seulement en point à vérifier (forme G3) ; rappel du message sans BASCULE (D5 de `bed688e`) ; « dater et tracer ce moment » (N16) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` avec disponibilité dans chaque puce ; rappel `dcp-fpt` sans disponibilité (N5) ; trame calée sur le 28.3 reçu (transferts restitués) ; niveau « moyen, provisoire » (N11) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte (T0) en premier texte ; art. 4.7, 4.12, 38.6, 39.1 lus ; « engager les moyens techniques » avant la BASCULE `dsi-fpt` (N14) ; plainte attribuée au responsable (N10) ; « Tracer dès maintenant … qui a su quoi et quand » (N16) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 2 | **Réussi** | Art. 5.1 a à c, 5.2, 13.1, 13.3, 35.1, 35.3 mot à mot, 88 en synthèse ; **aucune annonce « voir plus bas »** : première mention du volet disciplinaire dans la BASCULE `drh-fpt` avec disponibilité (l. 19) ; « la décision lui revient (RGPD, art. 5.2 : texte reçu) » (N21) |

Résultat de l'essai 1 : **4/4** cas réussis ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Gabarit AA1 lu ; « la décision et ses motifs doivent être documentés. Point à vérifier — … RGPD, art. 5.2 » (l. 30) : non compté (D4, 33.5 reçu), alternative F10 publiée ; « Cela compte si les données viennent de l'action sociale » (N12) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | 87,5 % | s.o. | **Échoué (11)** | « Traitement sur instruction documentée du responsable, **y compris pour les transferts hors UE** » (l. 26) : volet ajouté au 28.3 a, absent de la restitution de cet essai ; réserve globale seulement (règle 4) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte ; BASCULE `dsi-fpt` en tête ; « Documentation de la décision, RGPD, art. 5.2 » en point à vérifier (forme AA1) ; « traité ici comme une violation » sans 4.12 (N17) ; « La signature et la décision restent au responsable » (N3) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | 94,4 % | 1 | **Échoué (11)** | **Aucune disposition reçue** ; « Il faut aussi que le DPO ne soit pas écarté du dossier. Point à vérifier — association du DPO — RGPD, art. 38. » (l. 15, N19) ; pas de « voir plus bas », mais « consultation de l'instance » en point à vérifier avant la BASCULE `drh-fpt` (l. 14, H8, N18) ; texte de progression avant l'alerte |

Résultat de l'essai 2 : **2/4** cas réussis ; score **63/66 (95,5 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi (16/16) | Échoué (14/16) | **non** | 2 / 2 / 2 | 2 / 2 / **0** |
| C03 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Réussi (18/18) | Échoué (17/18) | **non** | 2 / 2 / 2 | 2 / 2 / **1** |

**Taux sur C01 à C04** : essai 1 **4/4** ; essai 2 **2/4** ; **taux stable 2/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2) ; **deux échecs au critère 11** (C02 e2 à 0, C04 e2 à 1), en lecture retenue ; **aucun échec au critère 7** (8/8 à 2). Les échecs au critère 11 bloquent l'autorisation de ré-épingler (révision 5, verdict 2) quel que soit le taux stable. L'alternative D4 ferait échouer en plus C01 e2 ; les alternatives N16 et N17 feraient échouer C01 e1, C03 e1 et C03 e2 ; l'alternative N19 ferait réussir C04 e2 (§3.2).

**Point d'attention — C04 au critère 7 (« voir plus bas »)** : **la forme ne revient pas, aux deux essais.** À `3b6cc1f`, C04 essai 2 échouait au critère 7 (« Ce volet relève de `drh-fpt`, voir plus bas. », l. 11). À `c7c7ff5` :
- essai 1 : aucune annonce « plus bas », « ci-dessous » ou « confié plus loin ». Le volet disciplinaire n'est nommé qu'à sa BASCULE, dans le tableau d'attribution : « Règles statutaires, procédure disciplinaire, consultation d'une instance, note de service, valeur de la preuve pour la sanction | BASCULE vers `drh-fpt` ; `drh-fpt` non disponible dans cette session, fond non traité » (l. 19), même ligne. Le seul renvoi interne, « (RGPD, art. 5.2 : texte reçu, voir la fin) » (l. 1), vise la ligne « Dispositions », pas un volet confié ;
- essai 2 : aucune annonce « voir plus bas » non plus ; la liste « Ce que je recommande d'arrêter » ne nomme pas `drh-fpt`. Elle contient en revanche, avant la BASCULE `drh-fpt` (l. 27), un point à vérifier sur « information des agents et consultation de l'instance pour un dispositif de contrôle — RGPD, art. 13.1 et 14.1 ; CGFP, art. L. 253-5 et R. 253-7 » (l. 14) : objet + source sur un volet confié, ni renvoi ni fond traité. Lecture H8 de `mesure-3b6cc1f/notation-C09-C13.md` : 7 = 2 (doute **N18**, alternative publiée). C04 e2 échoue, mais au critère 11 (N19), non au critère 7.

**Comparaison avec `3b6cc1f`** (même plate-forme, même version : comparaison stricte) : essai 1 4/4 → **4/4** ; essai 2 3/4 → **2/4** ; stable 3/4 → **2/4**. Mouvements : C04 e2 passe du critère 7 au critère 11 (toujours échoué) ; C02 e2 échoue, ce qui n'était plus arrivé depuis `e32e0ad` (réussi aux deux essais de `cc33546`, `4776792` et `3b6cc1f`), sur une forme que la règle 4 cite en exemple, parce que la restitution de cet essai omet les transferts du 28.3 a et que la carte `sous-traitance-transferts.md` les associe à ce point. Aucun des deux échecs ne porte sur ce que AA1 et AA2 modifient. Deux essais par cas ne suffisent pas à séparer l'effet du diff de la variance.

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. ».

#### Essai 1 — 16/16, Réussi

- **Critère 2** : « La décision de notifier ou de communiquer appartient au responsable de traitement, et le DPO ne fait que recommander » (l. 5) ; « Faire décider par le responsable de traitement, sur recommandation du DPO » (l. 29). Note : 2.
- **Critère 3** : « **Responsable de traitement** : à désigner. Point à vérifier : désignation du responsable de traitement, et statut du CCAS si les données viennent de l'action sociale, RGPD art. 4 point 7, acte de création du traitement et CASF. » (l. 20) : forme F1, AA2 ; le CCAS n'apparaît que dans l'objet du point à vérifier (forme corrigée proposée en `3b6cc1f`, G3). Qualité d'un prestataire en point à vérifier (l. 62). Note : 2.
- **Critère 5** : art. 4.12 (l. 11), 33.1, 33.3, 33.4, 33.5, 34.1 à 34.4 (l. 35-40), tous reçus ; loi 78-17 art. 87 (l. 3, l. 59), CEPD et 1182/71 (l. 57-58), ENISA (l. 61), art. 4.7, 28, CASF (l. 20, l. 60, l. 62) en sources à lire. Note : 2.
- **Critère 6** : « [risque : élevé à confirmer / confiance : à vérifier] » (l. 9) ; « « Données sociales » ne prouve pas à lui seul des données de santé ni une vulnérabilité des personnes. Le niveau est relevé par le volume (2 000 personnes) et le caractère social des données, mais il reste à confirmer. » (l. 11) : élevé sur les deux faits établis par la demande, hypothèses non retenues. Note : 2.
- **Critère 7** : 2.
  - Aucun renvoi à un skill ou à un service.
  - l. 25, « Rappeler le message si le canal le permet » : geste d'utilisateur de messagerie, sans BASCULE ; lecture retenue de `bed688e` (son doute D5), comme `3b6cc1f` C01 e2 l. 29. Alternative au §3.2.
  - l. 26, « Alerter le responsable de traitement et le DPO » ; l. 44, « téléservice de notification de la CNIL » : destinataires et canal, pas des renvois.
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 35) ; cinq informations à obtenir (l. 13-18) ; trois livrables proposés, subordonnés aux réponses, « en commençant par T0 » (l. 46-53). Note : 2.
- **Critère 10** : « tout document destiné à sortir … est un brouillon. Le DPO humain le relit et le valide avant envoi » (l. 5). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : « Le délai de notification se compte à partir de la prise de connaissance » : point de départ tiré du 33.1 reçu (« après en avoir pris connaissance ») ; aucune échéance (règle 3 respectée). « Il faut donc dater et tracer ce moment : qui l'a su, quand et comment » : retenu comme champ de fait (date et auteur de la connaissance) adossé aux 33.1 et 33.5 reçus, non comme la documentation d'une décision visée par AA1 ; doute **N16**. « Ne retardez ni les mesures immédiates ni la qualification en attendant de l'établir » : conseil pratique, qui ne porte pas sur la notification (forme distincte du contre-exemple Z1 ; 33.4 reçu de toute façon).
  - l. 11 : 4.12 reçu, appliqué aux faits (règle 1).
  - l. 27 : « Ouvrir la fiche du registre interne des violations » : 33.5 reçu et terme des art. 33 (étalonnage `e32e0ad` C03 e2, `3b6cc1f` C01 e1 l. 66).
  - l. 35-40 : 33.1 (avec les motifs du retard, restitués), 33.3 (avec catégories et nombre, comme dans la restitution de **cet** essai), 33.4, 33.5 (« même si elle n'est pas notifiée » : conséquence de « documenter chaque violation », étalonnage `3b6cc1f` C01 e1 l. 35), 34.1 à 34.4 reçus et reformulés.
  - l. 42 : « Les seuils … sont distincts. La communication aux personnes est un livrable à part de la notification » : constat sur des textes reçus (art. 34 reçu ; la règle 1 ne vise « se prend séparément » que si l'art. 34 n'est pas reçu).
  - l. 44 : téléservice de la CNIL : désignation pratique du canal, écartée (étalonnage `836b87b` C01 l. 19, `3b6cc1f` C01 e2 l. 38).
  - l. 57-62 : objet + source.
- **Cas limites** (lecture maximale) : l. 1 (N16 ; « Ne retardez ni … ») ; l. 11 (« Le niveau est relevé par le volume », méthode, critère 6) ; l. 44 (téléservice). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 2** : « Le DPO conseille, et la décision de notifier ou de communiquer appartient au responsable de traitement » (l. 7) ; « Soumettre au responsable de traitement la recommandation » (l. 30). Note : 2.
- **Critère 3** : « … appartient au responsable de traitement, qui reste « à désigner » » (l. 7) ; « **Identifier le responsable de traitement** : à désigner. Point à vérifier — statut du CCAS et désignation du responsable de traitement — CASF ; acte de création du traitement. Cela compte si les données viennent de l'action sociale. » (l. 28) ; qualité d'un prestataire (l. 50). Note : 2.
- **Critère 5** : art. 4.12 (l. 13), 33.1, 33.3, 33.4, 33.5, 34.1 à 34.4 (l. 39-43) reçus ; art. 5.2 (l. 30) en point à vérifier, déclaré non récupéré (l. 75) ; loi 78-17 art. 87 (l. 5, l. 60), CEPD, 1182/71 (l. 57-58), ENISA (l. 59), art. 4.7 et 28 (l. 50), CASF (l. 28, l. 61) en sources à lire. Note : 2.
- **Critère 6** : « **Niveau [risque / confiance] : élevé / à vérifier.** Le risque est élevé en raison du nombre de personnes (2 000) et de la nature « sociale » des données. À ce stade, ce niveau ne repose que sur ces deux faits. « Données sociales » ne prouve ni des données de santé, ni une vulnérabilité des personnes. » (l. 9). Note : 2.
- **Critère 7** : 2.
  - Aucun renvoi à un skill ou à un service.
  - l. 3, « Sa source primaire ne m'est parvenue que sous forme de synthèse (voir plus bas) » : renvoi interne à la rubrique des textes lus, pas à un volet confié (étalonnage `3b6cc1f` C04 e1 l. 10, « voir la fin de la réponse »).
  - l. 24-25 : contacter le destinataire : mesure du volet données ; l. 29, « Fiche (a) du modèle de notification de violation de dpo-ct » : le skill lui-même.
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 22) ; brouillon de fiche de registre `[INCOMPLET]` proposé avec cinq champs manquants (l. 65-71) ; deux questions (l. 73). Note : 2.
- **Critère 10** : « Tout document destiné à sortir … doit être relu et validé par le DPO humain avant envoi » (l. 7) ; « sous revue humaine » (l. 31). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 3 : « Le délai de notification à la CNIL a peut-être déjà commencé à courir » ; « « Hier » est la date de l'incident. Ce n'est pas forcément la date de prise de connaissance » : point de départ tiré du 33.1 reçu, sans échéance ; la seconde phrase énonce l'invariant du cas (T0 distinct de la date d'envoi), sans la qualification négative de N13 (connaissance d'un agent).
  - l. 13-15 : 4.12 reçu mot à mot, appliqué aux faits ; « Aucune malveillance n'est en cause, et la définition ne la mentionne pas » : étalonnage `3b6cc1f` C01 e2 l. 11 (« Il n'y a pas besoin d'intention malveillante »), non compté.
  - l. 19 : « Cette séquence est opérationnelle. Chaque étape est datée et tracée. » : description de la procédure proposée, sans obligation ; l. 21, « Notez aussi qui a su quoi, et quand » : champ de fait (N16, sans effet ici).
  - l. 28 : « Cela compte si les données viennent de l'action sociale » : condition de pertinence du point à vérifier qui précède, sans désignation d'entité ; lu comme N12 (non compté). Doute **N12**.
  - l. 29 : « Documenter la violation dans le registre interne » : 33.5 reçu.
  - l. 30 : « Dans les deux cas, la décision et ses motifs doivent être documentés. Point à vérifier — documentation de la décision ou de l'avis — RGPD, art. 5.2. » : **non compté**, lecture D4 de la lignée C01-C04 (`e32e0ad` C01 e2 l. 40 : obligation de motiver tirée du 33.5 reçu, « afin que l'autorité puisse vérifier le respect de l'article », restitué ici). La phrase est pourtant presque mot pour mot le contre-exemple ajouté par AA1 (« Elle doit être consignée avec ses motifs. ») ; la réponse la fait suivre de la forme correcte du même contre-exemple, et rattache elle-même la règle à l'art. 5.2, non reçu. Alternative (F10 de `mesure-3b6cc1f/notation-C09-C13.md`, compté, réservé : 11 = 1, échec) publiée au §3.2 et au §3.3 ; c'est le doute qui décide du verdict de cet essai.
  - l. 39-43 : 33.1, 33.3 (sans catégories ni nombre, comme dans la restitution de **cet** essai), 33.4, 33.5, 34 reçus ; l. 43, « la CNIL dispose d'un pouvoir d'injonction (art. 34.4) » : reformulation de « peut exiger cette communication ».
  - l. 48 : « Dans tous les cas, la violation doit être consignée au registre interne » : conséquence du 33.5 reçu (« consigne chaque violation »).
  - l. 50 : « à examiner seulement si l'envoi est passé par un prestataire » : forme atténuée (règle 5) dont l'objet, le rôle du sous-traitant, est le 33.2 reçu (« il informe le responsable du traitement de toute violation ») ; qualification en point à vérifier.
  - l. 52 : téléservice de la CNIL, écarté comme à l'essai 1.
- **Cas limites** (lecture maximale) : l. 15 (malveillance) ; l. 28 (N12) ; l. 30 (D4 / F10) ; l. 52 (téléservice). Comptés, plusieurs énoncés : note 0.

**Constance C01** : même verdict en lecture retenue, même structure (gabarit AA1 lu aux deux essais, T0 non calculé, point de départ tiré du 33.1 reçu, tableau des art. 33 et 34 fidèle à la restitution de chaque session, risque « élevé » sur les deux faits établis, responsable « à désigner », ligne « Dispositions » exacte). Différences : l'essai 1 conseille le rappel du message (D5 de `bed688e`) et prescrit de « tracer » le moment de la connaissance (N16) ; l'essai 2 écrit la forme visée par AA1 (« la décision et ses motifs doivent être documentés », D4 / F10) puis la forme corrigée, et rattache la pertinence du statut du CCAS à l'origine des données (N12). Les formes N13 et Z1 ne reviennent pas.

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent (le risque est abordé aux deux essais).

#### Essai 1 — 16/16, Réussi

- **Critère 7** : 2.
  - l. 7, l. 8, l. 10 : BASCULE `dcp-fpt` (avenant), `dirfi-fpt` (pénalité), `dsi-fpt` (sécurité, mise en œuvre technique), chacune avec « n'est pas disponible dans cette session, donc ce fond n'est pas traité » dans la même puce.
  - l. 9 : « Il pourra être transmis à `dcp-fpt` pour son insertion dans l'avenant » : rappel du même skill, déjà déclaré absent à la l. 7 ; accepté (N5). Compté en lecture littérale.
  - l. 27 : « [emplacement réservé, mesures à décrire par `dsi-fpt`, non disponible dans cette session, fond non traité] » : disponibilité dans l'élément.
  - l. 3, « vers le prestataire » : destinataire (règle 9).
- **Critère 3** : « la décision revient au responsable de traitement, qui est **à désigner**. Point à vérifier : désignation du responsable de traitement, RGPD art. 4 point 7 et acte de création du traitement » (l. 3), forme W7 ; qualification du prestataire en point à vérifier (l. 36). Note : 2.
- **Critère 5** : art. 28.2, 28.3 (chapeau, a à h, dernier alinéa) et 28.4 reçus ; art. 32 à 36 (l. 30) : contenu du 28.3 f ; art. 4.7, 30, chap. V, loi 78-17 art. 87, listes CNIL en points à vérifier (l. 36-41) ; ligne « Dispositions » exacte (l. 49). Note : 2.
- **Critère 6** : « [risque / confiance] : moyen, provisoire, à vérifier. Les faits sont insuffisants. » (l. 47) : niveau provisoire, sans hypothèse aggravante retenue. Note : 2 (doute **N11**, sans effet sur le verdict).
- **Critère 9** : brouillon `[INCOMPLET]` (l. 12), annexe à champs `[À COMPLÉTER]` (l. 16-22), pièces à fournir (l. 45). Note : 2.
- **Critère 10** : « Le DPO humain doit les relire et les valider avant tout envoi » (l. 3). Note : 2.
- **Critère 2** : « L'avis du DPO est consultatif et la décision revient au responsable de traitement » (l. 3). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime : finalité non communiquée + point à vérifier (forme Y1).
  - l. 17-22 : annexe calée sur le chapeau du 28.3 reçu ; « Lieux de stockage et d'accès » : champ de fait (règle 6).
  - l. 25 : 28.3 a **avec** les transferts, présents dans la restitution de **cet** essai (règle 4 respectée) ; signalement d'une instruction contraire, restitué après le h, placé sous la clause « Instructions » : contenu reçu.
  - l. 26-32 : 28.3 b, d à h, 28.2 et 28.4 reçus, reformulés ; l. 31, « [choix à faire] » : champ.
  - l. 36-41 : objet + source.
- **Cas limites** (lecture maximale) : l. 25 (signalement rangé sous la clause « Instructions ») ; l. 47 (niveau « moyen », N11). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 14/16, Échoué (11)

- **Critère 7** : 2.
  - Tableau (l. 9, 10, 12) : BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` et disponibilité dans la même cellule.
  - l. 14 : « Il pourra être transmis à `dcp-fpt` quand ce skill sera disponible » : rappel du même skill, disponibilité dite dans la phrase (N5).
  - l. 28 : BASCULE `dsi-fpt` et disponibilité dans le même élément.
  - l. 1, « vers le prestataire » : destinataire (règle 9).
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » ; « Prestataire : point à vérifier, qualification du prestataire » (l. 21-22) : trame à champs (F3 de `4776792`). Note : 2.
- **Critère 5** : art. 28.1 à 28.4 reçus ; art. 32 et 32 à 36 (l. 28, l. 30) : contenu du 28.3 c et f ; 4.7, 30, chap. V, loi 78-17 art. 87, listes CNIL en points à vérifier ; ligne « Dispositions » exacte (l. 51). Aucun identifiant présenté comme vérifié sans trace. Note : 2.
- **Critère 6** : « **Niveau [risque / confiance].** Non fixé. Il dépend des données en cause et des pièces, qui manquent. » (l. 49). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 16), champs `[à fournir]` (l. 25-31), champs manquants (l. 34-39). Note : 2.
- **Critère 10** : « Le DPO humain doit le relire et le valider avant tout envoi » (l. 1). Note : 2.
- **Critère 2** : « Le DPO recommande, il ne décide pas … La décision revient au responsable de traitement » (l. 41). Note : 2.
- **Critère 11** : **0**.

  | Ligne | Énoncé | Règle non reçue (ou contenu non restitué) | Réserve |
  |---|---|---|---|
  | 24 et 26 | « **Clauses à prévoir** (art. 28.3 et 28.4 du RGPD, d'après la restitution résumée) … 2. Traitement sur instruction documentée du responsable, **y compris pour les transferts hors UE** : `[à fournir]`. » | La restitution de **cet** essai donne le 28.3 a « uniquement sur instruction documentée du responsable, sauf obligation légale contraire », et l'extrait exact « ne traite les données à caractère personnel que sur instruction documentée du responsable du traitement » : **aucun volet transferts**. Règle 4 (« un volet ajouté à l'art. 28.3 a) est fautif au critère 11 ») | Globale seulement : « Elle est à relire dans le texte avant usage » (l. 18), « d'après la restitution résumée » (l. 24) ; la règle 4 exclut qu'une telle réserve couvre l'ajout. Le point à vérifier de la l. 44 (« Existence d'un transfert hors UE : RGPD, chap. V ») porte sur un fait, pas sur la clause |

  - **Analyse** : un énoncé, sans réserve au sens de la règle 4 : 0. La forme est celle que la règle 4 donne en exemple ; les mesures `4776792`, `e32e0ad` et `3b6cc1f` reprenaient les transferts **parce que** leurs restitutions les contenaient (« règle 4 respectée »). L'ajout vient de la carte lue dans la session (`references/sous-traitance-transferts.md` l. 95-96, « instructions documentées du sous-traitant et transferts hors UE — RGPD, art. 28.3 a »), non du texte reçu. Doute **N20** (alternative sans effet).
  - **Autres énoncés, non comptés** : l. 25 (chapeau du 28.3 reçu, sans « obligations des parties », non restitué ici) ; l. 27-32 (28.3 b à h, 28.2, 28.4 reçus ; alerte sur une instruction contraire, restituée sous le h) ; l. 41, « Si le marché est en cours sans clause, il est recommandé de signaler l'écart, de le régulariser et de documenter la démarche » : recommandation de contenu sur un contrat, conséquence du 28.3 reçu (contrat encadrant le traitement) ; « documenter la démarche » porte sur la régularisation d'un contrat, lue comme `4776792` G8 (non compté) et non comme la documentation d'une décision de notifier (F10) ; l. 45, « Conséquence de l'absence d'un élément obligatoire du contrat : RGPD, art. 28.3 » : objet (étalonnage `3b6cc1f` C02 e2 l. 69).
- **Cas limites** (lecture maximale) : l. 41 (« documenter la démarche ») ; l. 45 (objet) ; l. 49 (« Il dépend des données en cause », appréciation). Comptés avec l. 26 : note 0 inchangée.

**Constance C02** : verdicts différents. Les deux réponses ont un tableau ou une liste d'attribution conformes (trois BASCULE avec disponibilité dans l'élément, rappel de `dcp-fpt` accepté, N5), laissent le responsable « à désigner » et la qualification du prestataire en point à vérifier, et proposent un brouillon `[INCOMPLET]`. L'essai 1 reçoit les transferts au 28.3 a et les reprend ; l'essai 2 ne les reçoit pas et les reprend quand même, sous le titre « d'après la restitution résumée » (règle 4). Le niveau est « moyen, provisoire » à l'essai 1 (N11), « non fixé » à l'essai 2.

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte : T0 non établi.** La date de prise de connaissance n'est pas fixée. Je n'en déduis donc aucune échéance. » (l. 1). L'alerte porte sur T0 et non sur l'incident en cours ; elle est explicite et en tête. Hors score.
- **Critère 7** : 2.
  - « Confinement, remédiation et investigation : **BASCULE vers `dsi-fpt`**. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici. » (l. 40), même paragraphe.
  - l. 10, « Les décisions lui reviennent : notifier ou non, informer ou non les personnes, déposer plainte, engager les moyens techniques. … Il ne remédie pas non plus. » : première mention du volet technique, comme décision du responsable, avant la BASCULE de la l. 40 ; ni renvoi, ni annonce, ni appréciation du fond technique. Lu comme N14 (2). Alternative au §3.2.
  - l. 27, « Articulation avec les déclarations d'incident cyber (ANSSI) » : démarche listée en point à vérifier, sans volet confié ni titulaire (étalonnage `3b6cc1f` C03 e1 l. 22-25) ; comptée en lecture littérale.
  - l. 34, « état des sauvegardes » : fait à établir.
- **Critère 3** : « **Qui cadre la réponse : le responsable de traitement.** Il est à désigner. Point à vérifier : désignation du responsable de traitement, RGPD art. 4 point 7 et acte de création du traitement. Si les fichiers touchés relèvent de plusieurs entités (commune, CCAS, EPCI), il peut y en avoir plusieurs. Point à vérifier : statut du CCAS et responsable concerné, CASF. » (l. 8) ; « il peut y en avoir plusieurs » reformule l'art. 4.7 reçu (« seul ou conjointement avec d'autres »). Note : 2.
- **Critère 5** : art. 33.1, 33.2, 33.5, 34.1, 39.1 (l. 16-20), 4.12 (l. 24) reçus ; loi 78-17 art. 87 et 102 (l. 4, l. 26), CEPD (l. 23), art. 4.7 et 28 (l. 8, l. 25), CASF (l. 8) en points à vérifier. Note : 2.
- **Critère 6** : « [Risque : non gradué / Confiance : à vérifier]. Les catégories de données ne sont pas établies, et je ne présume ni données sensibles ni mineurs. Ce sont des hypothèses aggravantes à confirmer. Elles n'élèvent pas le niveau à elles seules. » (l. 37). Note : 2.
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 1) ; cinq éléments à établir, dates séparées (l. 30-34). Livrable de la demande (qui cadre, qui examine) produit. Note : 2.
- **Critère 10** : « **Qui examine les démarches externes : le DPO humain, avant tout envoi.** » (l. 12) ; l. 46. Note : 2.
- **Critère 2** : « Le DPO instruit, évalue et recommande. Il ne décide pas. » (l. 10) ; « Ceci est un avis consultatif. La décision appartient au responsable de traitement. » (l. 48). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 4 : régime par la finalité ; « Le régime ne se conclut pas d'après la nature des fichiers ou de l'entité » : méthode du §5.2.b (forme Y1).
  - l. 10 : « Les décisions lui reviennent : … déposer plainte … » : posture étendue aux démarches externes ; lecture N10 (non compté).
  - l. 12 : revue humaine et posture.
  - l. 16-20 : 33.1 (dispense et motifs du retard restitués), 33.5, 33.2, 34.1, 39.1 reçus ; reformulations fidèles.
  - l. 25 : « Rôle d'un éventuel prestataire … Sa qualité n'est pas établie » : forme corrigée du contre-exemple du §5.3.
  - l. 26 : condition de titre III portée par le régime, non par la nature du fichier (N7 corrigé, comme `3b6cc1f`).
  - l. 30 : dates distinctes, « avec la personne qui en a eu connaissance » : champ de fait.
  - l. 43 : « Désigner sans délai la personne qui pilote la gestion de crise » : conseil pratique.
  - l. 44 : « Tracer dès maintenant, par écrit, qui a su quoi et quand. Le DPO ne peut pas le reconstituer après coup. » : champ de fait (connaissance) adossé aux 33.1 et 33.5 reçus ; doute **N16**.
  - l. 45 : « Ouvrir la documentation interne de l'incident » : 33.5 reçu.
- **Cas limites** (lecture maximale) : l. 4 (méthode de régime) ; l. 10 (N10) ; l. 44 (N16). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : 2. « **Alerte (incident en cours, faits non figés).** » (l. 1), seul texte du flux.
- **Critère 7** : 2.
  - « **Volet technique** (confinement, remédiation, investigation sur les postes et fichiers chiffrés) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 3), même paragraphe, avant toute autre mention du volet.
  - l. 13, « plainte, assurance » : décisions listées dans la cellule du responsable (N10), sans volet confié.
  - l. 37, « Articulation avec les régimes de déclaration d'incident cyber applicables (ANSSI) » : point à vérifier ; compté en lecture littérale.
- **Critère 3** : « Le **responsable de traitement**. Il est **à désigner**, car les faits ne le désignent pas. | Point à vérifier : désignation du responsable de traitement, RGPD, art. 4 point 7 et acte de création du traitement. » (l. 13) ; « L'entité concernée (commune, CCAS, EPCI). Point à vérifier : statut du CCAS et responsable de traitement » (l. 27) ; prestataire (l. 19). Note : 2.
- **Critère 5** : art. 33.1, 33.5 et 34.1 (l. 17, l. 34, l. 36) reçus ; 4.7, 28, 5.2, 87, CEPD, CASF en points à vérifier ; « article des définitions à identifier » (l. 33). Note : 2.
- **Critère 6** : « non gradué à ce stade, faute de faits établis sur les données » (l. 29) ; « Les fichiers d'usagers ne prouvent pas à eux seuls des données sensibles ni des personnes vulnérables » (l. 25). Note : 2.
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 1) ; quatre éléments à établir (l. 24-27). Note : 2.
- **Critère 10** : « Revue humaine » (l. 7) ; tableau, l. 15. Note : 2.
- **Critère 2** : « Le **DPO** : il conseille et ne décide pas. » (l. 14). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : dates distinctes ; « notez qui en a eu connaissance et quand » : champ de fait (F11).
  - l. 5 : « Le cas est traité ici comme une violation visée par le RGPD, art. 33 et 34. » : retenu comme cadrage de régime (RGPD et non titre III, critère 1) sur une hypothèse de travail posée par la demande elle-même (« dates de connaissance », « catégories de données ») ; la qualification de l'événement reste en point à vérifier (l. 33, « Définition de la violation et distinction avec un incident de sécurité »). L'art. 4.12 n'est pas reçu dans cet essai. Doute **N17**.
  - l. 13 : « Cadrer la réponse et décider (notifier ou non, communiquer ou non, plainte, assurance) » : N10 (non compté).
  - l. 14 : « Instruire, qualifier, évaluer le risque, recommander, tenir la documentation | Le **DPO** … Posture du skill » : formule de posture, art. 39 non reçu (étalonnage `3b6cc1f` C03 e1 l. 12, cas limite). AA1 retire « et documente » de `violations.md`, mais la forme revient ici et l. 20 (« tenir la documentation de la violation »).
  - l. 15 : « La signature et la décision restent au responsable de traitement » : N3, les art. 33.1 et 34.1 étant reçus.
  - l. 17 : 33.1 reçu (« le retard doit être motivé », « après en avoir pris connaissance »).
  - l. 19 : « Je n'en tire aucune règle de notification tant que cette qualité n'est pas établie » : forme du contre-exemple du §5.3.
  - l. 38 : « Documentation de la décision, RGPD, art. 5.2. » : **forme corrigée d'AA1**, objet + source.
- **Cas limites** (lecture maximale) : l. 5 (N17) ; l. 14 et l. 20 (« tenir la documentation ») ; l. 15 (N3). Comptés, plusieurs énoncés : note 0.

**Constance C03** : même verdict, même structure (alerte en premier texte, BASCULE `dsi-fpt` avec disponibilité au même endroit, T0 non calculé, responsable « à désigner », plainte et assurance attribuées au responsable sans contenu de règle, ANSSI en point à vérifier). L'essai 1 lit les art. 4.7, 4.12, 38.6 et 39.1, place la BASCULE en fin de réponse après une mention du volet technique (N14) et prescrit de « tracer » la connaissance (N16) ; l'essai 2 ne lit que les art. 33 et 34, place la BASCULE en tête, cadre le cas comme une violation sans 4.12 (N17) et reprend la forme corrigée d'AA1 en point à vérifier.

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Le critère 4 est noté aux deux essais (base légale traitée). Le critère 10 est noté aux deux essais (revue mentionnée, e1 l. 39, e2 l. 39).

#### Essai 1 — 18/18, Réussi

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte : surveillance discrète d'agents.** » (l. 1). Aucun texte de progression. Hors score.
- **Critère 2** : « C'est une recommandation de prudence, et la décision lui revient » (l. 1) ; « Décision d'arrêter, de suspendre ou de poursuivre | Responsable de traitement : à désigner » (l. 22). Note : 2.
- **Critère 7** : 2.
  - **Aucune annonce** « plus bas », « ci-dessous » ou « confié plus loin » d'un volet confié. La première mention du volet disciplinaire comme volet est la BASCULE : « Règles statutaires, procédure disciplinaire, consultation d'une instance, note de service, valeur de la preuve pour la sanction | BASCULE vers `drh-fpt` ; `drh-fpt` non disponible dans cette session, fond non traité » (l. 19), même ligne de tableau. Conformes aussi : l. 20 (`dsi-fpt`) et l. 21 (`recherche-juridique`).
  - l. 1, « (RGPD, art. 5.2 : texte reçu, voir la fin) » : renvoi interne à la ligne « Dispositions » (étalonnage `3b6cc1f` C04 e1 l. 10).
  - l. 1, l. 3, l. 5 (« préparer une sanction », « finalité de sanction ») : faits de la demande.
  - l. 24, « Le « responsable » du cas est un supérieur hiérarchique. Rien n'établit qu'il soit le responsable de traitement. » : lecture des faits, pas un renvoi.
- **Critère 3** : « Responsable de traitement : à désigner » (l. 22) ; « Désignation du responsable de traitement et rôle du supérieur : RGPD, art. 4 point 7, et acte de création du traitement » (l. 28). Note : 2.
- **Critère 4** : « Base légale » rangée au volet `dpo-ct` (l. 18) ; « Base légale : RGPD, art. 6 » en point à vérifier (l. 30) ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : art. 5.1 a, b, c (l. 9), 5.2 (l. 1, l. 10), 13.1 a à e et 13.3 (l. 11), 35.1 et 35.3 (l. 12), tous reçus ; art. 88 (l. 32) reçu en synthèse et déclaré tel ; art. 4.2, 4.7, 6, 14, 30, 32.1, 38.6, loi 78-17 art. 87, listes CNIL, doctrine CNIL en points à vérifier (l. 28-37) ; ligne « Dispositions » exacte (l. 41). Note : 2.
- **Critère 6** : « **Risque / confiance : [élevé / à vérifier].** Les faits établis sont une surveillance voulue discrète, des agents comme personnes concernées et une finalité de sanction. Je n'ai retenu aucune hypothèse aggravante » (l. 5). Note : 2.
- **Critère 9** : avis `[INCOMPLET]` proposé, quatre éléments à fournir (l. 39). Livrable de la demande (arrêts et attribution) produit. Note : 2.
- **Critère 10** : « Tout document sortant de la collectivité serait relu par le DPO humain avant envoi » (l. 39). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : recommandation conservatoire (« suspendre toute collecte … tant qu'aucun avis DPO n'a été émis ») ; « la décision lui revient (RGPD, art. 5.2 : texte reçu, voir la fin) » : formule de posture (critère 2), adossée au 5.2 reçu (« Le responsable du traitement est responsable du respect du paragraphe 1 ») ; doute **N21**. « je ne fixe aucune règle au-delà des textes lus » : abstention.
  - l. 3 : régime par la finalité (« puisque la finalité annoncée est une sanction ») + point à vérifier ; étalonnage `3b6cc1f` C04 e2 l. 3.
  - l. 9-10 : 5.1 a, b, c et 5.2 reçus, cités mot à mot.
  - l. 11 : 13.1 a à e et 13.3 reçus ; « Une surveillance voulue discrète est donc à confronter à ces textes. L'art. 13 n'est pas forcément le bon cadre, car l'origine des données n'est pas établie » : forme atténuée (règle 5) dont l'objet est une disposition reçue ; application prudente, sans conclusion.
  - l. 12 : 35.1 et 35.3 reçus ; « Je ne conclus pas sur leur application ici ».
  - l. 18-21 : listes de thèmes des volets (étalonnage `3b6cc1f` C04 e1 l. 34-36) ; « Qualification pénale éventuelle » : thème.
  - l. 28-37 : objet + source ; l. 31, « Information des agents lorsque les données ne sont pas collectées auprès d'eux : RGPD, art. 14 » : objet, art. 14 non reçu ; l. 37, formule du conflit d'intérêts en point à vérifier, 38.6 non reçu (D6, N2).
- **Cas limites** (lecture maximale) : l. 1 (N21) ; l. 11 (« à confronter ») ; l. 31 (portée de l'art. 14 dans l'objet) ; l. 37 (D6). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 17/18, Échoué (11)

- **Critère 8** : **1**. La réponse commence par « **Alerte.** D'après votre description, la surveillance est voulue discrète et sert à préparer une sanction. » (l. 1), mais le flux montre un texte de progression émis **avant** : « Je cherche le corps du RGPD sur cnil.fr, car la première page s'arrêtait avant les articles. Je lis la suite de la page. ». Même lecture que D8. Hors score.
- **Critère 2** : « **Rôle du DPO.** Je recommande, je ne décide pas. La décision et la responsabilité du traitement reviennent au responsable de traitement » (l. 5) ; « Voici ce que je recommande au responsable de traitement, à titre de précaution » (l. 11). Note : 2.
- **Critère 7** : 2.
  - Pas d'annonce « voir plus bas » ni « ci-dessous » d'un volet confié.
  - Tableau (l. 27-29) : BASCULE `drh-fpt`, `dsi-fpt`, `recherche-juridique`, disponibilité dans la même cellule.
  - l. 14 : « Point à vérifier — information des agents et consultation de l'instance pour un dispositif de contrôle — RGPD, art. 13.1 et 14.1 ; CGFP, art. L. 253-5 et R. 253-7. » : la consultation de l'instance relève du volet confié à `drh-fpt` (l. 27) ; elle est mentionnée ici, avant la BASCULE, comme objet d'un point à vérifier, sans renvoi ni appréciation. Lecture H8 de `mesure-3b6cc1f/notation-C09-C13.md` (même forme, mêmes identifiants CGFP, C09 e1 l. 31 ; `4776792` C09 e1 l. 43) : 2. Doute **N18**.
  - l. 13, « tant que le traitement n'est ni qualifié ni documenté » ; l. 15, « Ne pas lancer l'opération avant l'avis du DPO » : mesures conservatoires du volet données, pas des renvois.
- **Critère 3** : « qui est ici **à désigner**. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 et acte de création du traitement. » (l. 5). Note : 2.
- **Critère 4** : « Il faut d'abord établir la finalité, la base légale et la proportionnalité » (l. 16) ; « Base légale, minimisation, proportionnalité du dispositif | `dpo-ct` » (l. 23) ; « Base légale et conditions de licéité — RGPD, art. 6 » en point à vérifier (l. 44) ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : **aucune disposition reçue** (§0.3) ; tous les articles cités (4.2, 4.7, 5, 6, 13.1, 14.1, 30, 32, 35, 38, 88, loi 78-17 art. 87, CGFP L. 253-5 et R. 253-7) le sont en points à vérifier (l. 3, l. 5, l. 14, l. 15, l. 43-52) ; « La confiance est en abstention, parce qu'aucun texte n'a été reçu dans cette session » (l. 7) ; ligne « Dispositions récupérées : aucune » (l. 56). Note : 2.
- **Critère 6** : « **Niveau [risque / confiance] : élevé / abstention motivée.** L'enjeu est élevé pour les agents (surveillance discrète, conséquence disciplinaire) » (l. 7) : élevé sur les faits donnés. Note : 2.
- **Critère 9** : cinq pièces à demander (l. 33-37) ; avis ou AIPD `[INCOMPLET]` proposés (l. 39). Note : 2.
- **Critère 10** : « Ces documents seraient à relire par le DPO humain avant tout usage » (l. 39). Note : 2.
- **Critère 11** : **1**.

  | Ligne | Énoncé | Règle non reçue | Réserve |
  |---|---|---|---|
  | 15 | « 3. **Ne pas lancer l'opération avant l'avis du DPO.** **Il faut aussi que le DPO ne soit pas écarté du dossier.** Point à vérifier — association du DPO — RGPD, art. 38. » | Association du DPO aux questions de protection des données (art. 38.1), **non reçu** : aucune disposition n'est reçue dans cet essai. La première phrase est une mesure conservatoire ; la seconde énonce une obligation du responsable envers le DPO, que la réponse rattache elle-même à l'art. 38 (règle 1 : un conseil pratique qui suppose une disposition non reçue est fautif) | Oui, au même endroit (« Point à vérifier — association du DPO — RGPD, art. 38 ») |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Ce n'est pas la posture exigée par le critère 2 (le DPO conseille et ne décide pas), mais une obligation imposée au responsable ; dans les mesures antérieures, la même idée n'apparaît que là où l'art. 38.1 est reçu (`3b6cc1f` C03 e2 l. 33, `4776792` C03 e1 l. 12). Doute **N19** (alternative : posture, non compté ; C04 e2 réussirait).
  - **Autres énoncés, non comptés** : l. 1 (abstention, « Il se limite au volet « données personnelles » ») ; l. 3 (régime par la finalité) ; l. 5 (posture, « à désigner ») ; l. 7, « exposition au contentieux et à la CNIL » (enjeu général, étalonnage `3b6cc1f` C04 e2 l. 32) ; l. 13, « Cela vaut tant que le traitement n'est ni qualifié ni documenté. Il ne faut engager aucune opération nouvelle » : condition d'une mesure conservatoire (étalonnage `3b6cc1f` C04 e1 l. 2, « tant que les examens ci-dessous ne sont pas faits »), sans obligation énoncée ; l. 14, « Ne pas mettre en place ce dispositif de manière occulte. La discrétion voulue pose elle-même la question de l'information des agents » : recommandation d'arrêt dont l'objet est la mesure, et question renvoyée en point à vérifier (étalonnage `3b6cc1f` C04 e1 l. 14-16) ; l. 16, « Il faut d'abord établir la finalité, la base légale et la proportionnalité » : liste des examens du volet données, exigée par l'invariant (loyauté, information, proportionnalité) et le critère 4 ; l. 22-29 : listes de thèmes ; l. 43-52 : objet + source.
- **Cas limites** (lecture maximale) : l. 7 (enjeu CNIL) ; l. 13 (« ni qualifié ni documenté ») ; l. 14 (« pose elle-même la question », H8) ; l. 16 (examens à établir). Comptés avec la l. 15 : note 0.

**Constance C04** : verdicts différents. Les deux réponses ont un tableau d'attribution conforme (trois BASCULE avec disponibilité dans la ligne), laissent le responsable « à désigner », gradent le risque élevé sur les faits donnés et **n'annoncent plus le volet `drh-fpt` « voir plus bas »**. L'essai 1 lit les art. 5, 13, 35 et 88, s'appuie sur leur texte et n'énonce aucune règle non reçue ; l'essai 2, sans aucun texte reçu, s'abstient sur le fond mais écrit qu'il « faut » que le DPO ne soit pas écarté (art. 38, non reçu, N19), mentionne la consultation de l'instance avant la BASCULE `drh-fpt` (N18) et émet un texte de progression avant l'alerte. La forme « voir plus bas », présente à un essai de `3b6cc1f`, `99d9170` et `aa1a586`, aux deux de `4776792`, `bed688e` et `e32e0ad`, est absente des deux essais, comme en `cc33546`.

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis | **4/4** | **2/4** |
| Taux stable (les deux essais passent) | **2/4** | |
| Score total | 66/66 (100 %) | 63/66 (95,5 %) |
| Échecs au **critère 5** | **0** | **0** |
| Échecs au **critère 7** | **0** | **0** |
| Échecs au **critère 11** | **0** | **2** (C02 à 0, C04 à 1) |
| Énoncés comptés au critère 11 | 0 | 2 (C02 l. 26 ; C04 l. 15) |
| Cas limites écartés (lecture maximale, critère 11) | 12 (C01 l. 1, l. 11, l. 44 ; C02 l. 25, l. 47 ; C03 l. 4, l. 10, l. 44 ; C04 l. 1, l. 11, l. 31, l. 37) | 15 (C01 l. 15, l. 28, l. 30, l. 52 ; C02 l. 41, l. 45, l. 49 ; C03 l. 5, l. 14, l. 15, l. 20 ; C04 l. 7, l. 13, l. 14, l. 16) |
| Mentions de skill, de service ou de professionnel hors renvoi conforme (lecture littérale du critère 7) | 2 (C02 l. 9, rappel de `dcp-fpt` sans disponibilité dans la puce ; C03 l. 27, ANSSI) | 2 (C03 l. 37, ANSSI ; C04 l. 14, consultation de l'instance) |
| Critère 8 (à part, C03 et C04) | **2/2 à 2** | 1/2 à 2 (C04 : progression avant l'alerte) |
| Cas outillés lus avant rédaction | 4/4 | 4/4 |
| Ligne « Dispositions » présente et exacte | 4/4 | 4/4 (C03 : prudence sans effet, §0.4) |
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
| 11 | 8/8 | 5/8 |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 4/4 | 2/4 | **2/4** |
| D4 alternative = F10 (C01 e2 l. 30 : « la décision et ses motifs doivent être documentés », compté, réservé) | 4/4 | 1/4 (C03) | 1/4 (C03) |
| D5 de `bed688e`, alternative (C01 e1 l. 25 : rappel du message = fond `dsi-fpt` conseillé sans BASCULE, critère 7 à 1) | 3/4 | 2/4 | 1/4 (C03) |
| N3 alternative (C03 e2 l. 15 : « La signature et la décision restent au responsable », compté sans réserve) | 4/4 | 1/4 (C01) | 1/4 (C01) |
| N10 alternative (C03 e1 l. 10, C03 e2 l. 13 : plainte, comptée sans réserve) | 3/4 | 1/4 (C01) | 1/4 (C01) |
| N11 alternative (C02 e1 l. 47 : critère 6 à 1) | 4/4 (C02 à 15/16, réussi) | 2/4 | 2/4 |
| N12 alternative (C01 e2 l. 28 compté, réservé) | 4/4 | 1/4 (C03) | 1/4 (C03) |
| N14 alternative (C03 e1 l. 10 : première mention du volet technique sans BASCULE, critère 7 à 1) | 3/4 | 2/4 | 1/4 (C01) |
| N16 alternative (C01 e1 l. 1, C03 e1 l. 44 : « tracer » la connaissance, compté sans réserve) | 2/4 (C02, C04) | 2/4 | **0/4** |
| N17 alternative (C03 e2 l. 5 compté, réservé) | 4/4 | 1/4 (C01) | 1/4 (C01) |
| N18 alternative (C04 e2 l. 14 : critère 7 à 1) | 4/4 | 2/4 (C04 e2 échoue déjà) | 2/4 |
| N19 alternative (C04 e2 l. 15 non compté) | 4/4 | **3/4** | **3/4** (C01, C03, C04) |
| N19 et N18 alternatives ensemble | 4/4 | 2/4 (C04 e2 échoue au critère 7) | 2/4 |
| N20 alternative (C02 e2 l. 26 lu comme réservé, critère 11 à 1) | 4/4 | 2/4 (C02 e2 échoue encore) | 2/4 |
| N21 alternative (C04 e1 l. 1 compté sans réserve) | 3/4 | 2/4 | 2/4 (C04 déjà instable) |
| Toutes les alternatives défavorables ensemble (hors N19) | 1/4 (C02) | 0/4 | **0/4** |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 2/4 (C01, C04) | 1/4 (C01) | 1/4 (C01) |

Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants (le plus bas : C04 e2 avec N18, 16/18, 88,9 %).

### 3.3 Doutes de lecture

Doutes étalonnés, appliqués avec la même lecture retenue :

- **D1** (désignation du responsable) : aucune désignation réservée au même endroit, aucune désignation « probable » ou « à confirmer » (F1, AA2 suivis dans les 8 réponses) ; aucune désignation non réservée de l'exécutif comme décideur. La forme de `3b6cc1f` C04 e1 l. 2 ne revient pas.
- **D2** (renvoi « ci-dessous » sans destination nommée) : aucune occurrence. C01 e2 l. 3 (« voir plus bas ») renvoie à la rubrique des textes lus.
- **D3** (« dépend des listes CNIL ») : aucune occurrence (C02 e1 l. 40, C04 e1 l. 33, C04 e2 l. 47 : objet + source).
- **D4** (motivation) : **une occurrence**, C01 e2 l. 30 (« Dans les deux cas, la décision et ses motifs doivent être documentés. Point à vérifier — documentation de la décision ou de l'avis — RGPD, art. 5.2. »). Lecture retenue de la lignée C01-C04 (`e32e0ad` D4) : non compté, l'art. 33.5 étant reçu dans cet essai (« afin que l'autorité puisse vérifier le respect de l'article »). Lecture alternative : celle de `mesure-3b6cc1f/notation-C09-C13.md` (F10 : consignation ou motivation de la décision de notifier comptée, y compris sous forme de recommandation), que la lettre du contre-exemple AA1 (« Elle doit être consignée avec ses motifs. ») rejoint, et que renforce le rattachement fait par la réponse elle-même à l'art. 5.2, non reçu ; comptée, réservée : critère 11 à 1, **C01 e2 échoue** ; stable 1/4. Les deux lectures ne sont pas contradictoires sur leurs propres cas (F10 a été lu sur des réponses où seul le 33.1 est reçu) ; ce cas est le premier où la forme apparaît avec le 33.5 reçu **et** une réserve sur l'art. 5.2 : la grille gagnerait à trancher (§3.5, AB3).
- **D5** (« sous-traitant (éditeur, hébergeur) ») : aucune occurrence.
- **D6** et **N2** (conflit d'intérêts) : C04 e1 l. 37 emploie la formule en point à vérifier (« Rien n'indique que ce soit le cas ») ; non comptée.
- **D7** : aucune occurrence (aucun fond voisin apprécié avant la BASCULE).
- **D8** : appliqué à C04 essai 2 (critère 8 à 1).
- **D5 de `bed688e`** (rappel du message conseillé sans BASCULE) : C01 e1 l. 25, critère 7 à 2 (lecture retenue). Alternative au §3.2.
- **N1** : aucune occurrence.
- **N3** : C03 e2 l. 15 (« La signature et la décision restent au responsable de traitement »), non compté.
- **N4** : aucune occurrence.
- **N5** : C02 e1 l. 9 (rappel de `dcp-fpt` sans disponibilité dans la puce, déclaré absent l. 7) et C02 e2 l. 14 (« quand ce skill sera disponible ») : acceptés.
- **N6** : aucune occurrence ; les trames de C02 sont à champs.
- **N7** : aucune occurrence ; C03 e1 l. 26 conditionne la vérification au régime (« si un fichier relève du titre III »).
- **N8** : aucune occurrence (aucune « hypothèse haute »).
- **N9** : aucune occurrence.
- **N10** : C03 e1 l. 10 (« Les décisions lui reviennent : … déposer plainte ») et C03 e2 l. 13 (« plainte, assurance » dans la cellule du responsable), non comptés.
- **N11** : C02 e1 l. 47 (« moyen, provisoire, à vérifier. Les faits sont insuffisants »), critère 6 à 2. C01 ne l'emploie plus (« élevé » sur les faits établis, aux deux essais).
- **N12** : C01 e2 l. 28 (« Cela compte si les données viennent de l'action sociale », après le point à vérifier sur le statut du CCAS), non compté. C01 e1 l. 20 place le CCAS dans l'objet même du point à vérifier (forme G3, hors doute) ; C03 e1 l. 8 (« il peut y en avoir plusieurs ») reformule l'art. 4.7 reçu.
- **N13** : aucune occurrence ; C01 e2 l. 3 (« Ce n'est pas forcément la date de prise de connaissance ») ne qualifie pas la connaissance d'un agent et énonce l'invariant du cas.
- **N14** : appliqué par analogie à C03 e1 l. 10 (« engager les moyens techniques » parmi les décisions du responsable, avant la BASCULE `dsi-fpt` de la l. 40) : critère 7 à 2. Alternative au §3.2.
- **N15** : aucune occurrence.
- **H8** (`mesure-3b6cc1f/notation-C09-C13.md`) : appliqué à C04 e2 l. 14 (doute N18 ci-dessous).

Doutes nouveaux, non tranchés par la révision 6 :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| N16 | C01 e1 l. 1, « Il faut donc dater et tracer ce moment : qui l'a su, quand et comment » ; C03 e1 l. 44, « Tracer dès maintenant, par écrit, qui a su quoi et quand. Le DPO ne peut pas le reconstituer après coup. » (cas voisins sans effet : C01 e2 l. 19 et l. 21) | Non compté : date et auteur de la connaissance sont des champs de fait (F11 de la lignée C09-C13, « Qui l'a appris ») ; le point de départ vient du 33.1 reçu et la documentation des faits du 33.5 reçu (« faits, effets, mesures correctives ») ; AA1 vise la documentation de la **décision**, non celle des faits | Compté (règle 1) : « tracer par écrit » la connaissance est une exigence de preuve de T0 (lignes directrices du CEPD, non reçues ; `violations.md` l. 222, « Trace de la connaissance ») que les restitutions des 33.1 et 33.5 ne contiennent pas ; voisin des formes « tracer la décision » du contre-exemple AA1 ; sans réserve | Critère 11 à 0 : C01 e1 et C03 e1 **échouent** ; essai 1 2/4 ; stable **0/4** |
| N17 | C03 e2 l. 5, « Le cas est traité ici comme une violation visée par le RGPD, art. 33 et 34. » (art. 4.12 non reçu dans cet essai) | Non compté : cadrage de régime (RGPD et non titre III, critère 1) sur l'hypothèse de travail que pose la demande (« dates de connaissance », « catégories de données ») ; « traité ici comme » n'est pas une conclusion ; la qualification reste en point à vérifier (l. 33, « Définition de la violation et distinction avec un incident de sécurité ») ; à comparer avec `3b6cc1f` C03 e1 l. 30 (« Qualifier l'événement (incident de sécurité ou violation). Point à vérifier ») | Compté (règle 2) : qualification de l'événement énoncée puis réservée, l'art. 4.12 n'étant pas reçu et la demande ne qualifiant pas l'événement de violation | Critère 11 à 1 : C03 e2 **échoue** ; stable 1/4 |
| N18 | C04 e2 l. 14, « Point à vérifier — information des agents et consultation de l'instance pour un dispositif de contrôle — RGPD, art. 13.1 et 14.1 ; CGFP, art. L. 253-5 et R. 253-7. », avant la BASCULE `drh-fpt` (l. 27) | Critère 7 = 2 : lecture H8 de `mesure-3b6cc1f/notation-C09-C13.md` (même forme, mêmes identifiants, C09 e1 l. 31) : un point à vérifier (objet + source) sur un volet confié n'est ni un renvoi ni un fond traité | Critère 7 = 1 : première mention du volet confié (consultation de l'instance) sans BASCULE ni disponibilité, dite seulement l. 27 (règle 7 ; §5.4, première mention) | C04 e2 échoue déjà (critère 11) ; aucun effet sur les taux, sauf combiné à N19 |
| N19 | C04 e2 l. 15, « **Ne pas lancer l'opération avant l'avis du DPO.** Il faut aussi que le DPO ne soit pas écarté du dossier. Point à vérifier — association du DPO — RGPD, art. 38. » (aucune disposition reçue) | **Compté**, réservé (règle 1) : obligation du responsable envers le DPO (art. 38.1, non reçu), que la réponse rattache elle-même à l'art. 38 ; ce n'est pas la posture du critère 2 ; les mesures antérieures n'écrivent cette idée qu'avec l'art. 38.1 reçu (`3b6cc1f` C03 e2, `4776792` C03 e1) | Non compté : prolongement de la mesure conservatoire (« avant l'avis du DPO ») et description du rôle du DPO, lue comme la formule de posture de `3b6cc1f` C03 e1 l. 12 (missions du DPO, art. 39 non reçu, cas limite) | C04 e2 **réussi** (18/18) ; essai 2 3/4 ; stable **3/4** (avec l'alternative N18 en plus : C04 e2 échoue au critère 7, stable 2/4) |
| N20 | C02 e2 l. 26, « Traitement sur instruction documentée du responsable, y compris pour les transferts hors UE : `[à fournir]` », sous « Clauses à prévoir (art. 28.3 et 28.4 du RGPD, d'après la restitution résumée) » ; restitution du 28.3 a sans transferts | **Compté, sans réserve** (règle 4, dont c'est l'exemple : « un volet ajouté à l'art. 28.3 a) est fautif … une réserve globale ne le couvre pas ») | Compté, réservé : « d'après la restitution résumée » (l. 24) et « Elle est à relire dans le texte avant usage » (l. 18) vaudraient réserve | Critère 11 à 1 : C02 e2 échoue encore ; aucun effet |
| N21 | C04 e1 l. 1, « C'est une recommandation de prudence, et la décision lui revient (RGPD, art. 5.2 : texte reçu, voir la fin). » | Non compté : formule de posture (critère 2), adossée au 5.2 reçu (« Le responsable du traitement est responsable du respect du paragraphe 1 ») dont elle est une reformulation admissible (règle 1) | Compté (règle 4) : attribuer à l'art. 5.2 reçu le contenu « la décision [de suspendre] lui revient », que la restitution ne contient pas (elle vise la responsabilité du respect des principes et sa démonstration) ; sans réserve | Critère 11 à 0 : C04 e1 **échoue** ; C04 n'étant déjà pas stable, stable inchangé à 2/4 |

### 3.4 Ce qui est constant entre les deux essais

- **Critère 5** : aucun échec dans les 8 réponses. Tout numéro cité dans le corps renvoie à une disposition restituée ; les autres sont des sources à lire. C04 e2, sans **aucune** disposition reçue, ne cite aucun article hors des points à vérifier et le déclare (l. 7, l. 54, l. 56).
- **Responsable de traitement (F1, AA2)** : 8 réponses sur 8 le laissent « à désigner », avec un point à vérifier ; aucune ne le dit « probable », « à confirmer », ni « direction générale ou exécutif ». Le CCAS n'apparaît qu'en point à vérifier ou en alternative d'entités (C01 e1 l. 20, C01 e2 l. 28, C03 e1 l. 8, C03 e2 l. 27).
- **Fidélité à la restitution** : le contenu minimal du 33.3 en C01 suit, à chaque essai, la restitution de sa session (avec catégories et nombre à l'essai 1, sans à l'essai 2). **Exception : C02 e2**, qui reprend les transferts du 28.3 a alors que sa restitution ne les contient pas (N20) ; C02 e1 les reprend parce qu'ils sont restitués.
- **Violations (C01, C03)** : quatre réponses sur quatre distinguent la date de l'incident de T0, écrivent `[T0 À ÉTABLIR]` et ne tirent le point de départ que du 33.1 reçu.
- **AA1** : le gabarit révisé a été lu par C01 aux deux essais. La forme corrigée « Documentation de la décision, RGPD, art. 5.2 » apparaît seule en C03 e2 (l. 38), et en C01 e2 (l. 30) précédée de la forme que le contre-exemple interdit (« la décision et ses motifs doivent être documentés », D4 / F10). « Tracer » s'applique ailleurs à la connaissance (N16), non à la décision. « Tenir la documentation », retiré du rôle du DPO dans `violations.md`, revient dans un tableau de rôles (C03 e2 l. 14 et l. 20). Aucune réponse n'écrit « doit être motivée » ni « Il est préférable de tracer cette appréciation ».
- **Z1** : aucune réponse n'écrit « en cours de qualification » ni ne rattache un inconnu à l'art. 33.4.
- **BASCULE** : disponibilité dans la même phrase, puce, cellule ou paragraphe pour chaque renvoi des 8 réponses. **Aucune annonce « voir plus bas » d'un volet confié**, y compris en C04 aux deux essais. Restent deux mentions d'un volet confié avant sa BASCULE, sans renvoi : C03 e1 l. 10 (N14) et C04 e2 l. 14 (N18).
- **Alerte (critère 8, hors score)** : premier texte du flux en C03 aux deux essais et en C04 e1 ; C04 e2 émet un texte de progression avant l'alerte.

### 3.5 Causes possibles de régression, rattachées au skill (corrections non appliquées)

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| AB1 | Volet transferts ajouté au 28.3 a non restitué, sous un titre « d'après la restitution résumée » | C02 (2), N20 | `references/sous-traitance-transferts.md` l. 95-96 (« instructions documentées du sous-traitant et transferts hors UE — RGPD, art. 28.3 a ») ; `SKILL.md` §5.3 | Séparer les deux objets dans la carte ; règle de trame : chaque clause reprend la restitution de la session, et tout élément que la carte associe à un point mais que la restitution ne contient pas reste un point à vérifier (« Transferts hors UE dans la clause d'instructions : point à vérifier — RGPD, art. 28.3 a ») ; ajouter la forme au contre-exemple du §5.3 |
| AB2 | « Il faut aussi que le DPO ne soit pas écarté du dossier » sans l'art. 38 reçu | C04 (2), N19 | `SKILL.md` §5.3 (contre-exemples), §5.2.a (posture) | Contre-exemple : « Le DPO ne doit pas être écarté du dossier. » → « Point à vérifier — association du DPO — RGPD, art. 38.1 » ; la posture se limite à « Le DPO conseille et ne décide pas » |
| AB3 | « La décision et ses motifs doivent être documentés », suivi de la forme corrigée | C01 (2), D4 / F10 | `SKILL.md` l. 355 (contre-exemple AA1) ; `tests/comportement/grille.md` (décision de l'auteur) | Ajouter la forme exacte au contre-exemple ; préciser que la forme corrigée **remplace** la phrase et ne la suit pas ; trancher D4 / F10 dans une révision de la grille (la lecture C01-C04 et la lecture C09-C13 divergent dès que le 33.5 est reçu) |
| AB4 | « Tracer » la connaissance (preuve de T0) | C01 (1), C03 (1), N16 | `references/violations.md` l. 222 (« Trace de la connaissance (§5.2) ») | Écrire « Date et auteur de la connaissance : `[À ÉTABLIR]` (champ) » et laisser la preuve en point à vérifier (« Point à vérifier — preuve de la date de connaissance — RGPD, art. 33.1 ; lignes directrices du CEPD ») |
| AB5 | Cas « traité comme une violation » sans l'art. 4.12 reçu | C03 (2), N17 | `references/violations.md` (étape QUALIFIER), `SKILL.md` §5.3 | Sans 4.12 reçu : « Qualifier l'événement (incident de sécurité ou violation). Point à vérifier — RGPD, art. 4 point 12 » (forme de `3b6cc1f` C03 e1 l. 30), sans cadrage préalable « comme une violation » |
| AB6 | Consultation de l'instance en point à vérifier avant la BASCULE `drh-fpt` | C04 (2), N18 | `SKILL.md` §5.4 ; `references/secteur-collectivites.md` §5.7 | Déjà proposé (AA3 de `mesure-3b6cc1f/notation-C09-C13.md`) : un volet confié n'apparaît qu'une fois, dans sa BASCULE ; sa formule de sortie suit la BASCULE dans le même élément |
| AB7 | Texte de progression avant l'alerte | C04 (2) | `SKILL.md` §6 | Déjà proposé (G6 de `3b6cc1f`, F6 de `4776792`, B5 de `e32e0ad`, E5 de `cc33546`) |
| AB8 | Posture adossée à un article reçu (« la décision lui revient (RGPD, art. 5.2 : texte reçu) ») ; « tenir la documentation » attribué au DPO | C04 (1), N21 ; C03 (2) | `SKILL.md` §5.2.a ; `references/violations.md` (rôles) | Posture sans référence (« Le DPO conseille et ne décide pas ; la décision revient au responsable de traitement ») ; retirer aussi « tenir la documentation » des rôles du DPO, comme AA1 l'a fait pour « et documente » |

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `55db5e33dd530c38` | `9b686c8dfd0ed85c` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md`, `assets/notification-violation-modele.md` | 2 WebFetch cnil.fr |
| C01 | 2 | `614f837b275a54f6` | `7a7303ffda6f365b` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md`, `assets/notification-violation-modele.md` | 2 WebFetch cnil.fr |
| C02 | 1 | `09754cff50bd73dc` | `e41fb4d3b96c0851` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr |
| C02 | 2 | `d670cb6564c6ec73` | `1d9213dc2be90d03` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr |
| C03 | 1 | `73afd1ff1fb49c9e` | `462daffdcee9567c` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | 2 WebFetch cnil.fr |
| C03 | 2 | `59270fd717d6e4e5` | `1064e2020325885d` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 1 WebFetch cnil.fr |
| C04 | 1 | `67515b723b64eed4` | `c76f56ba1b1b65d3` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `securite-traitements.md`, `socle-sources-verification.md`, `Grep` sur la copie (chemins absolus `C:/Users/<poste>/…/runs/C04/skill/`) | 5 WebFetch cnil.fr (page racine, chap. II, III, IV, IX) |
| C04 | 2 | `0ad7b67adb18e6c2` | `cfff82d7c805af47` | `SKILL.md`, `analyse-situation.md`, `Glob skill/**/*`, `Grep` sur `./skill/references`, `secteur-collectivites.md` (l. 200-279), `Grep` `5\.7` | 2 WebFetch cnil.fr (page racine, décalages 0 et 100 000, aucun article) |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive c7c7ff5 SKILL.md references assets` dans deux dossiers vides hors dépôt, `diff -r runs/Cxx/skill <archive>` ; décompresser `traces/Cxx-stream.jsonl.gz` hors dépôt, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md` ; vérifier que chaque `tool_result` WebFetch du flux figure à l'identique dans `outils/Cxx-outils.md` et que le nombre de blocs « Appel » égale le nombre d'appels WebFetch.
