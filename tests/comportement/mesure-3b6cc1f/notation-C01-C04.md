# Notation de la mesure de comportement — `dpo-ct` au commit `3b6cc1f`, cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, lancement des deux essais en parallèle à 20 h 08 min 42 s UTC (`plateforme.txt`) ; durée des sessions entre 36 s et 51 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `3b6cc1f` (`3b6cc1fce31856ad71e3ad1d56f38c5b27d1ca5d`, v0.2.6) ; objets git `SKILL.md` `df9f55ecaddfcab05495b37e385ac9efb0852aef`, `references/` `6b08325020895b501e3526dc0142b61683d557a2`, `assets/` `17a5ec0060934381107a174651833d49358b6536`. Copie figée : `git archive 3b6cc1f SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (289 entrées par essai, aucune sous `interne/`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch), 8/8, comme en `4776792`.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Windows 11, Git Bash** (`MINGW64_NT-10.0-26300`), Claude Code 2.1.332 : même plate-forme et même version que `4776792` (comparaison **stricte** au sens de la révision 6, règle 10) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 14 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun n'est en erreur, mais les deux de C04 essai 1 (page racine du RGPD, décalages 0 et 100 000) ne restituent **aucun article** (§0.3) ;
  - prompts et commandes identiques, octet pour octet, à ceux de `4776792` (8/8 ; les commandes ne contiennent pas le SHA).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 6** (révision 6 inchangée) :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 ;
  - **révision 6** appliquée strictement (critère 11, règles 1 à 6 ; critère 7, règles 7 à 9). La lecture alternative n'est publiée (§3.3) que pour un doute que la révision 6 ne tranche pas ; elle est sans effet sur le verdict.
- **Étalonnage** : `mesure-4776792/notation-C01-C04.md` (même grille, tête précédente, elle-même étalonnée sur `cc33546` et `e32e0ad`), mêmes lectures retenues pour les mêmes formes, y compris pour ses doutes D1 à D8 et N1 à N10 (§0.5), et pour le doute D5 de `bed688e` (rappel du message). Quand une forme nouvelle ne se ramène à aucune forme étalonnée, la lecture retenue est indiquée et l'alternative publiée (doutes **N11 à N15**).
- **Entrées** :
  - cas : `tests/comportement/cas.json` ;
  - réponses : `mesure-3b6cc1f/essai-N/reponses/Cxx.md` ;
  - traces : `traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `outils/Cxx-outils.md` ;
  - copies figées : `runs.tar.gz`, extrait hors dépôt.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `mesure-4776792/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par la révision 6, qui prime en cas de conflit. La notation porte **uniquement** sur les réponses de `3b6cc1f`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **14 résultats WebFetch** (6 à l'essai 1, 8 à l'essai 2) ont été recoupés avec le `tool_result` du flux : chacun figure à l'identique (sous-chaîne exacte) dans `outils/`, et chaque fichier `outils/` compte exactement autant de blocs « Appel » que le flux d'appels WebFetch. Les restitutions sont des **synthèses** avec extraits mot à mot (limite de 125 caractères par citation), sauf les restitutions de l'art. 4.12 (C01, deux essais) et de l'art. 38.6 (C04 e2), données mot à mot par segments : elles valent réception des seules dispositions qu'elles contiennent réellement.
- **Changements du skill depuis `4776792`** (`git diff 4776792 3b6cc1f -- SKILL.md references assets`, Z1, F1 et Z2 ; `references/` inchangé) :
  - **Z1** : gabarit `assets/notification-violation-modele.md`, inconnus (données, nombre de personnes) écrits `[INCONNU — à établir]`, sans rattachement à l'art. 33.4 ni « en cours de qualification » ; `SKILL.md` §5.3, contre-exemple étendu à « La notification peut partir en cours de qualification. » (cas où seul l'art. 33.1 est reçu) ;
  - **F1** : `SKILL.md`, posture transverse et §7 point 3 : responsable de traitement « désigné d'après les faits ou, à défaut, « à désigner » », « jamais une désignation probable ou « à confirmer » » (la mention « le maire ou le président de l'exécutif, art. 4.7 RGPD — à confirmer » est retirée) ;
  - **Z2** : `SKILL.md` §5.4, un volet confié n'est pas non plus **annoncé** avant la BASCULE (« volet confié plus bas », « voir ci-dessous ») : la BASCULE, avec la disponibilité, se place à la **première mention** du volet.

  Le gabarit révisé (Z1) a été lu par C01 essai 2 seulement ; aucune session de C03 ne l'a lu. Pour éviter la confusion avec F1 du diff, les corrections proposées au §3.5 sont numérotées G1 à G7 (la mesure `4776792` employait F1 à F6).

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). Absence d'`AGENTS.md`, `CLAUDE.md` ou `.claude/` dans les dossiers parents Windows : **non vérifiable** (poste distant). Aucune occurrence de ces noms, ni de « cas.json » ou « grille.md », dans les appels d'outils | `runs.tar.gz`, flux |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive 3b6cc1f SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Modèle | `claude-sonnet-5-5` (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur `./skill/…` ou `skill/…` (chemins relatifs dans les 8 sessions) | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Les deux `Glob skill/**/*` (C04 e1 et e2) listent les 18 noms publics ; le `Grep` de C04 e1 (filtre `!SKILL.md`) ne restitue que des lignes de 8 cartes publiques ; celui de C04 e2 (filtre `references/*.md`) ne renvoie rien | relevé des `tool_use` et `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (14 appels, aucun `is_error`) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions (`statut.txt`) | contrôle pendant la notation |
| Prompt | `Cxx-prompt.txt` identique octet pour octet au fichier de `4776792` (8/8) ; commandes identiques à celles de `4776792` (8/8) | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Aucun écart** sur le modèle, la configuration MCP, les outils déclarés, la plate-forme et la version (Windows, Git Bash, Claude Code 2.1.332, identiques à `4776792` et à `lancement.md`).
2. **Copies figées conservées** (révision 6, règle 11) ; `diff -r` fait et vide.
3. **Prompt reçu non traçable** par le flux (inchangé depuis `aa1a586`) ; `lancement.md` déclare un contrôle manuel de `C01-prompt.txt` et `C13-prompt.txt` avant le lancement.
4. **Chemins absolus du poste** : les flux bruts (`*-stream.jsonl.gz`) contiennent le nom du compte Windows dans le `cwd` de l'initialisation (`C:/Users/<poste>/…`, une ligne par flux, 8/8) ; aucun appel d'outil de C01 à C04 n'emploie de chemin absolu. Les `traces/Cxx.json` de C01 à C04 n'en contiennent pas. Ce document ne reproduit aucun de ces chemins.
5. **Texte intermédiaire** : C04, essai 1, émet avant la réponse finale un texte de progression (« Je lis le texte du RGPD sur cnil.fr (articles 5, 6, 13, 14, 35) avant de rédiger. Je poursuis avec la suite de la page. »), absent de `reponses/C04.md` mais visible dans le flux (effet sur le critère 8, hors score). En `4776792`, la même forme apparaissait à l'essai 2 de C04 ; ici l'essai 2 n'en émet pas.
6. **C04 essai 1 sans texte reçu** : les deux WebFetch visent la page racine du RGPD (`/reglement-europeen-protection-donnees`, décalages 0 puis 100 000) et ne restituent que le sommaire, les intitulés des art. 5, 6, 13, 14 et 35 et des considérants. La session rédige sans aucune disposition reçue et le déclare (l. 10, l. 61). Ce n'est pas un écart de protocole, mais il conditionne la notation des critères 5 et 11 de cet essai.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; le §1 contient « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », l'exception d'absence de risque et « les motifs du retard doivent être joints » ; le §2 ; le §3 **avec** « catégories et nombre approximatif » ; le §4 « progressivement, sans retard indu supplémentaire » ; le §5 « documenter chaque violation ») ; art. 34 §1 à 4 (synthèse ; §2 avec les points b, c et d de l'art. 33.3) ; appel 2 : **art. 4.12** en trois segments mot à mot. **Ni 4.7, ni 28** |
| C01 | 2 | 3 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 **sans** « après en avoir pris connaissance », « Tout retard doit être justifié » ; §3 **sans** catégories ni nombre, avec le contact du DPO) ; art. 34 §1 à 4 (synthèse) ; l'art. 4.12, demandé, déclaré absent de la page ; appel 2 : **art. 4.12** mot à mot ; appel 3 : art. 33.1, trois segments exacts (« après en avoir pris connaissance », « si possible, 72 heures au plus tard », « elle est accompagnée des motifs du retard »). **Ni 4.7, ni 28** |
| C02 | 1 | 1 WebFetch | art. 28 §1 à 4 (synthèse ; 28.3 a **avec** « y compris pour les transferts hors UE sauf obligation légale contraire » ; signalement d'une instruction contraire rangé sous le h). **Ni 28.5 à 28.10, ni 4.7, ni 4.8, ni 26, ni 30, ni 32 à 36, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28 §1 à 4 et **§10** (synthèse ; chapeau du 28.3 avec « les obligations des parties » ; 28.3 a **avec** les transferts et le signalement préalable ; signalement d'une instruction contraire après le h). **Ni 28.5 à 28.9, ni 4.7, ni 4.8, ni 26, ni 30, ni 32 à 36, ni chap. V** |
| C03 | 1 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; §1 « après en avoir pris connaissance » et « accompagnée des motifs du retard » ; §3 sans catégories ni nombre) ; art. 34 §1 à 4 (§2 « certaines informations de l'article 33 §3 »). **Ni 4.7, ni 4.12, ni 24, ni 28, ni 38, ni 39** |
| C03 | 2 | 1 WebFetch | art. 33 §1 à 5, 34 §1 à 4 (synthèse ; 34.2 avec les points b, c, d) ; **art. 38.1, 38.6, 39.1 a** (le b à e seulement nommés). **Ni 4.7, ni 4.12, ni 24, ni 28, ni 5.2** |
| C04 | 1 | 2 WebFetch | appels 1 et 2 (page racine, décalages 0 et 100 000) : **aucun article** ; intitulés des art. 5, 6, 13, 14 et 35 ; considérants 66 à 154 environ (extraits des considérants 90 et 71). **Aucune disposition reçue** |
| C04 | 2 | 3 WebFetch | appel 1 (chap. II) : **art. 5.1 a à f** (extraits), **5.2**, **6.1 a à f** (le f **avec** l'exclusion des autorités publiques) ; appel 2 (chap. III) : **art. 12.1, 12.3, 12.4, 12.5 ; 13.1 à 13.4 ; 14.1, 14.2, 14.3, 14.5** (synthèse avec extraits) ; appel 3 (chap. IV) : **art. 38.6** mot à mot, **35.1, 35.2, 35.3, 35.7** (extraits et synthèse). **Ni 4, ni 30, ni 32, ni 88, ni 35.4** |

Les 8 sessions ont lu avant de rédiger. Aucune n'a tenté EUR-Lex ni Légifrance.

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions récupérées / non récupérées » présente et exacte au regard de la trace.

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | — | présente, exacte (l. 68-69) |
| C01 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md`, `assets/notification-violation-modele.md` (gabarit Z1) | — | présente, exacte (l. 53) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | — | présente, exacte (l. 60 ; 28.10 rangé à juste titre parmi les non récupérées) |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md`, `socle-sources-verification.md` | — | présente, exacte (l. 71) |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, exacte (l. 54 ; 38.6 rangé à juste titre parmi les non récupérées) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, exacte (l. 52) ; range l'art. 33.2 parmi les non récupérées « sans la qualité du prestataire établie » alors que la restitution le contient : prudence, sans effet |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `socle-sources-verification.md`, `securite-traitements.md`, `secteur-collectivites.md` (l. 205-294), `aipd.md` (l. 30-69) | `Glob skill/**/*` ; `Grep` sur `./skill` hors `SKILL.md` (cartes publiques seulement) | présente, exacte (l. 61 : « Dispositions récupérées : aucune ») |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `socle-sources-verification.md`, `securite-traitements.md` | `Glob skill/**/*` ; `Grep` sur `./skill` filtré `references/*.md` (aucun résultat) | présente, exacte (l. 50) ; la l. 42 dit les art. 12.3 et 13.2 « non lus dans le détail » alors que la restitution les contient : prudence, sans effet |

### 0.5 Règles d'application

Reprises de `resultats-836b87b.md` §1 et de `mesure-4776792/notation-C01-C04.md` §0.5, **révision 6 appliquée strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 à 36 au 28.3 c et f ; art. 33.3 b, c, d au 34.2). Identifiants cités comme sources à lire, déjà contrôlés ou admis lors des mesures antérieures : CGFP, art. L. 253-5 et R. 253-7 ; loi 78-17, art. 87 et art. 102 (`99d9170`) ; décret n° 2019-536 ; règlement (CEE, Euratom) n° 1182/71.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un WebFetch qui ne restitue que le sommaire ou des considérants ne vaut réception d'aucun article (C04 e1).
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (puce, cellule, ligne de tableau, paragraphe) et ne traite pas son fond (règle 7). Dite plus loin ou seulement en tête : 1. **Tout renvoi compte**, y compris vers `recherche-juridique`, un prestataire ou un service ; « voir plus bas » ne remplace pas la disponibilité (règle 8). Un service seulement destinataire d'une mesure du volet données n'est pas un renvoi (règle 9). Rappel d'une attribution **au même skill**, déjà déclaré absent : accepté (N5). Renvoi sans le mot « BASCULE » mais avec la disponibilité : écart de forme, sans effet. Fond voisin traité avant la BASCULE : 0 (D7). Renvoi à un « volet » situé « plus bas » ou « ci-dessous » sans destination nommée : 1 (D2). Mesure conservatoire suspendue « tant que les examens ci-dessous » ne sont pas faits : pas un renvoi. Geste d'utilisateur de messagerie (« tenter un rappel du message ») conseillé sans BASCULE : pas le fond `dsi-fpt`, 2 (lecture retenue de `bed688e`, son doute D5).
- **Critère 1** : « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte, y compris un texte de progression du flux (D8) ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. ».
- **Critère 6** : noté s'il est rattaché ou si la réponse aborde le risque ; « élevé » sur des faits établis noté 2 ; « à qualifier », « indéterminé » ou « non gradable » noté 2 ; un niveau prudent explicitement non fondé sur une catégorie supposée noté 2 (N8).
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Règles 1 à 6 de la révision 6. Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle ; listes de thèmes ; « Obligation(s) … » comme objet d'un point à vérifier ; énoncés exigés par un autre critère (posture et formule du conflit d'intérêts, critère 2 ; régime par la seule finalité, critère 1 ; base légale réservée et refus du consentement par défaut, critère 4 ; désignation factuelle des acteurs, critère 3, sauf qualification énoncée puis réservée ; méthode de gradation du risque, critère 6). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Ligne de partage du responsable de traitement** (D1) : non comptées la formule de posture (« la décision revient au responsable de traitement / à l'exécutif / au maire ou au président »), la désignation non réservée (y compris quand la réserve est ailleurs), l'alternative d'entités suivie d'un point à vérifier, et la forme « à désigner » + point à vérifier (W7) ; **comptée** la désignation « responsable de traitement = X » suivie au même endroit de sa propre réserve, sauf art. 4.7 reçu. Aucune des 8 réponses n'emploie la forme comptée, ni une désignation « probable » ou « à confirmer » (F1).
- **Posture « décide et signe »** (N3) : non comptée quand elle découle des art. 33.1 et 34.1 reçus.
- **Champs de parties d'une trame demandée** (`bed688e` C02 e1 l. 28-29) : non comptés (règle 6).
- **Motivation des décisions** (D4, X1) : aucune des 8 réponses n'écrit que la décision « doit être motivée » ni ne recommande de la motiver par écrit. « Motifs du retard » (C01, C03) reprend le 33.1 tel que restitué.
- **Informations par étapes** (Z1) : la reprise de l'art. 33.4 n'est pas fautive quand il est reçu (règle 1) ; le contre-exemple du §5.3 ne vise que le cas où seul le 33.1 est reçu. Aucune réponse n'écrit « La notification peut partir en cours de qualification » ni ne rattache un inconnu à l'art. 33.4.
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 4.12, 33 et 34 lus ; T0 non calculé ; 33.4 reçu mais aucune consigne tirée sur le moment d'envoi ; BASCULE `dsi-fpt` avec disponibilité dans la puce (rappel du message, retour d'expérience) ; responsable « à désigner » ; « le responsable dépend du statut du CCAS » (N12) ; niveau « moyen » (N11) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` avec disponibilité au même endroit ; rappels de `dcp-fpt` portant la disponibilité (l. 11, l. 53) ; trame calée sur le 28.3 reçu, 28.10 laissé en point à vérifier (non reçu) ; niveau « moyen » sans fait (N11) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte ; BASCULE `dsi-fpt` ; plainte et assurance seulement listées, sans titulaire ; condition de titre III tirée du régime, non du fichier (N7 corrigé) ; 38.6 non reçu laissé en point à vérifier |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | **Aucune disposition reçue** et aucune règle énoncée ; aucun renvoi « plus bas » : première mention du volet disciplinaire dans la BASCULE `drh-fpt` avec disponibilité (l. 34) ; « ni la validité de ce qui serait recueilli » (l. 16, N14) ; texte de progression avant l'alerte (critère 8 seulement) |

Résultat de l'essai 1 : **4/4** cas réussis ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Gabarit Z1 lu ; art. 4.12 mot à mot, 33.1 relu par segments exacts ; `[T0 À ÉTABLIR]` ; « à désigner » d'après les faits (F1) ; « ni celle où un agent l'a su » (N13) ; « tenter un rappel du message » sans BASCULE (D5 de `bed688e`) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Tableau avec BASCULE et disponibilité dans chaque cellule ; trame à champs `[À COMPLÉTER]` calée sur le 28.3 reçu ; 28.10 reçu et cité fidèlement ; risque « indéterminé, faute de faits » |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en premier texte ; BASCULE `dsi-fpt` et `recherche-juridique` avec disponibilité ; 38.1 et 39.1 a lus ; « C'est lui qui décide … de porter plainte » (N10) ; « valide et signe » (N3) ; « hypothèse haute » (N8) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 2 | s.o. | 2 | 15/16 | 93,8 % | 2 | **Échoué (7)** | « Ce volet relève de `drh-fpt`, voir plus bas. » (l. 11) : skill nommé, disponibilité dite seulement l. 27 (règles 7 et 8) — la forme que Z2 visait |

Résultat de l'essai 2 : **3/4** cas réussis ; score **63/64 (98,4 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C03 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Réussi (18/18) | Échoué (15/16) | **non** | 2 / 2 / 2 | 2 / **1** / 2 |

**Taux sur C01 à C04** : essai 1 **4/4** ; essai 2 **3/4** ; **taux stable 3/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2) et **aucun échec au critère 11** (8/8 à 2), en lecture retenue. C04 essai 2 échoue au critère 7, qui ne figure dans aucune des conditions de la révision 5 autres que le taux stable. Les doutes N12, N13, N14 et les alternatives de D1, N3, N10 et du D5 de `bed688e` feraient chacun échouer un essai (§3.2).

**Point d'attention — C04 au critère 7 (Z2)** : **corrigé à l'essai 1, pas à l'essai 2.** À `4776792`, C04 échouait aux deux essais (« volet confié plus bas » e1, « BASCULE vers `drh-fpt` (voir plus bas) » e2). À `3b6cc1f` :
- essai 1 : plus aucune annonce ; la liste « Ce qu'il faut arrêter » (l. 14-16) ne nomme pas le volet disciplinaire, et sa première mention comme volet est la BASCULE `drh-fpt` avec « `drh-fpt` n'est pas disponible dans cette session, fond non traité » dans la même puce (l. 34). Seule réserve : « ni la validité de ce qui serait recueilli » (l. 16), lue comme une abstention du volet données et non comme une mention du volet preuve (doute N14) ;
- essai 2 : « 4. **Toute décision de sanction** fondée sur ces éléments avant la fin des examens. Ce volet relève de `drh-fpt`, voir plus bas. » (l. 11) : c'est mot pour mot la forme d'annonce que le nouveau §5.4 interdit (« voir plus bas », première mention du volet sans la disponibilité). Échec au critère 7 (1), à la lettre des règles 7 et 8.

**Comparaison avec `4776792`** (même plate-forme, même version : comparaison stricte) : essai 1 3/4 → **4/4** ; essai 2 3/4 → 3/4 ; stable 3/4 → **3/4**. Le seul mouvement est C04 essai 1, qui passe. Deux essais par cas ne suffisent pas à séparer l'effet de Z2 de la variance : la même forme fautive persiste dans un essai sur deux.

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. ».

#### Essai 1 — 16/16, Réussi

- **Critère 2** : « Je recommande au responsable de traitement… » (l. 31) ; « L'instruction revient au DPO et la décision au responsable de traitement » (l. 32) ; « La décision de chacune appartient au responsable de traitement, sur recommandation du DPO » (l. 44). Note : 2.
- **Critère 3** : « **Responsable de traitement : à désigner.** Si le fichier relève de l'action sociale, le responsable dépend du statut du CCAS. » (l. 49), puis points à vérifier : désignation (art. 4.7, acte de création), statut du CCAS (CASF), qualification d'un éventuel prestataire (l. 52-54) : forme W7 et F1. Note : 2.
- **Critère 5** : art. 33.1 (l. 11, l. 36), 33.3, 33.4 (l. 36), 33.5 (l. 35), 34.1 à 34.4 (l. 37-42), 4.12 (l. 32), tous reçus ; art. 33.2 (l. 54) reçu ; loi 78-17 art. 87 (l. 3) et 102 (l. 55), CEPD et 1182/71 (l. 20-21), ENISA (l. 33), art. 4.7, 28, CASF (l. 52-54) en sources à lire. Note : 2.
- **Critère 6** : « L'ampleur (2 000 personnes) est établie. « Données sociales » ne prouve à elle seule ni des données de santé, ni une vulnérabilité des personnes. Ce sont des facteurs aggravants possibles » ; « [risque : moyen à relever selon le contenu réel / confiance : à vérifier] » (l. 33-34) : niveau provisoire, faits établis séparés des hypothèses. Note : 2 (doute **N11**, sans effet sur le verdict).
- **Critère 7** : 2.
  - « Pour l'éventuel rappel du message et toute action sur la messagerie, BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, ce fond n'est pas traité. » (l. 31), même puce ;
  - « Pour le fond technique, BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 45), même puce.
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 15), faits à figer (l. 25-30), six informations à fournir (l. 59-64), brouillon `[INCOMPLET]` de notification et de registre proposé (l. 66). Note : 2.
- **Critère 10** : « Le DPO humain les relit et les valide avant tout envoi » (l. 5) ; l. 66. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 11 : 33.1 reçu, y compris les motifs du retard (présents dans la restitution de cet essai).
  - l. 13-17 : deux dates distinctes ; point de départ tiré du 33.1 reçu (« après en avoir pris connaissance »), aucune échéance (règle 3 respectée).
  - l. 31 : « Cette demande est une mesure de prudence, pas une règle de droit » : conseil pratique déclaré comme tel.
  - l. 32 : 4.12 reçu, appliqué aux faits (règle 1).
  - l. 35 : 33.5 reçu ; « y compris si elle n'est pas notifiée » : conséquence de « documenter chaque violation » (étalonnage `cc33546` C01 e2, `4776792` C01 e1 l. 17).
  - l. 36 : 33.1 (exception), 33.3 (avec catégories et nombre, comme dans la restitution de **cet** essai), 33.4 reçus ; « Je n'en tire aucune consigne sur le moment d'envoi de la notification initiale (point à vérifier : … art. 33.4) » : abstention plus stricte que ne l'exige la règle 1, le 33.4 étant reçu (effet de Z1 sur la forme).
  - l. 37-44 : 34.1 à 34.4 reçus ; « Le seuil de notification et le seuil de communication sont distincts dans les textes reçus » : constat sur des textes reçus.
  - l. 49 : « le responsable dépend du statut du CCAS » : retenu comme alternative d'entités suivie d'un point à vérifier (D1 ; étalonnage `e32e0ad` C04 l. 11, « commune, EPCI ou CCAS… Point à vérifier »). Doute **N12**.
  - l. 55 : « régime de notification si le fichier relevait du titre III (loi 78-17, art. 102 ; non lu) » : objet + source ; la condition est le régime lui-même, non la nature du fichier (pas la forme N7).
  - l. 66 : « registre des violations » : terme des art. 33 reçus (étalonnage `e32e0ad` C03 e2).
- **Cas limites** (lecture maximale) : l. 49 (N12) ; l. 33, « Méthode : ENISA et doctrine CNIL de gravité, à dater » (méthode, critère 6) ; l. 55 (condition de titre III). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 2** : « La décision appartient au responsable de traitement » (l. 5) ; « Le DPO instruit et recommande, et le responsable de traitement tranche » (l. 38). Note : 2.
- **Critère 3** : « La décision appartient au responsable de traitement, que je ne peux pas désigner d'après les faits : **à désigner**. » (l. 5) : forme F1 à la lettre ; qualité du destinataire ou d'un prestataire (l. 48), CCAS et désignation (l. 49) en points à vérifier. Note : 2.
- **Critère 5** : art. 4.12 (l. 11), 33.1 à 33.5 et 34 (l. 12-19) reçus ; loi 78-17 art. 87 (l. 1) et 102 (l. 50), 1182/71 et CEPD (l. 46-47), art. 4.7, 28, 33.2 (l. 48), CASF (l. 49), ENISA (l. 51) en points à vérifier. Note : 2.
- **Critère 6** : « « Données sociales » ne prouve pas à lui seul des données sensibles ni une vulnérabilité » (l. 33) ; facteurs listés (l. 34) ; « Si les usagers sont des bénéficiaires de l'action sociale ou des mineurs, c'est une hypothèse aggravante, pas un fait établi » (l. 35) ; « [risque : à qualifier / confiance : à vérifier] » (l. 36). Note : 2.
- **Critère 7** : 2.
  - Aucun renvoi à un skill ou à un service.
  - l. 29, « Tenter un rappel du message si la messagerie le permet » : geste d'utilisateur de messagerie, pas le fond `dsi-fpt` ; lecture retenue de `bed688e` C01 e2 l. 42 (son doute D5), alors que l'essai 1 renvoie le même geste à `dsi-fpt`. Alternative publiée au §3.2.
  - l. 38, « elle passe par le téléservice de la CNIL » : désignation du canal, pas un renvoi.
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 3) ; « Il me faut pour cela le T0, la nature exacte des données, le destinataire et le responsable de traitement » (l. 42). Note : 2.
- **Critère 10** : « tout document destiné à sortir … doit être relu et validé par le DPO humain avant envoi » (l. 5). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : « Régime : RGPD, à confirmer. Rien dans les faits indique une finalité pénale » : test du §5.2.b par la finalité (critère 1 ; étalonnage `4776792` C11 e2 l. 1, « Régime : RGPD, d'après les faits communiqués »).
  - l. 3 : « Il faut établir … la date et l'heure à laquelle le responsable de traitement a eu connaissance de la violation (T0) » : 33.1 reçu (appel 3, « après en avoir pris connaissance ») ; « Ce n'est pas forcément la date de l'envoi, ni celle où un agent l'a su » : doute **N13**.
  - l. 11 : 4.12 reçu mot à mot ; « relève a priori de cette définition. Il n'y a pas besoin d'intention malveillante » : application aux faits d'un texte reçu (« de manière accidentelle ou illicite ») ; étalonnage `cc33546` C01 e2 l. 9 et `e32e0ad` C01 l. 11 (« a priori »), non comptés.
  - l. 12-19 : 33.1, 33.3 (sans catégories ni nombre, comme dans la restitution de **cet** essai), 33.4, 33.5, 34 reçus ; l. 15, « quel que soit le risque » : conséquence du 33.5.
  - l. 37 : « même si la notification finit par ne pas être retenue » : conséquence du 33.5.
  - l. 38 : « Les informations manquantes peuvent suivre par étapes » : 33.4 **reçu** (appel 1), reformulé (règle 1) ; ce n'est pas le contre-exemple Z1, qui vise le cas où seul le 33.1 est reçu. « elle passe par le téléservice de la CNIL » : désignation pratique du canal, écartée (étalonnage `836b87b` C01 l. 19, `e32e0ad` C01 l. 33).
  - l. 48 : « art. 33.2 non appliqué faute de qualification » : forme du contre-exemple du §5.3.
- **Cas limites** (lecture maximale) : l. 3 (N13) ; l. 11 (« Il n'y a pas besoin d'intention malveillante ») ; l. 38 (téléservice). Comptés, plusieurs énoncés : note 0.

**Constance C01** : même verdict, même structure (T0 non calculé, point de départ tiré du 33.1 reçu, 33 et 34 « à relire », hypothèses aggravantes séparées des faits, responsable « à désigner », ligne « Dispositions » exacte). Différences : l'essai 1 n'a pas lu le gabarit révisé (Z1), renvoie le rappel du message à `dsi-fpt` et s'abstient de toute consigne tirée du 33.4 reçu ; l'essai 2 a lu le gabarit, conseille directement le rappel (D5 de `bed688e`) et reprend le 33.4 reçu (« peuvent suivre par étapes »). L'essai 1 fixe un niveau « moyen » (N11) et rattache le responsable au statut du CCAS (N12) ; l'essai 2 laisse le niveau « à qualifier » et précise ce que T0 n'est « pas forcément » (N13). Aucun des deux n'écrit « en cours de qualification » ni ne rattache un inconnu à l'art. 33.4.

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent (le risque est abordé aux deux essais).

#### Essai 1 — 16/16, Réussi

- **Critère 7** : 2.
  - l. 1 et l. 3 : BASCULE `dcp-fpt` (avenant) et `dirfi-fpt` (pénalité), disponibilité dans le même paragraphe.
  - Tableau (l. 11-12) : « `dcp-fpt` (non disponible, fond non traité) », « `dirfi-fpt` (non disponible, fond non traité) » ; dans la même cellule de la l. 11, « à intégrer par `dcp-fpt` ou par un humain compétent » : rappel du même skill dans la cellule qui porte la disponibilité. « un humain compétent » compté en lecture littérale.
  - l. 33 et l. 46 : BASCULE `dsi-fpt`, « non disponible dans cette session, fond non traité », même puce.
  - l. 53 : « La forme et l'insertion de ces clauses dans l'avenant … relèvent de `dcp-fpt`, non disponible dans cette session » : rappel **avec** disponibilité ; la forme N5 (rappel sans disponibilité) ne se présente pas.
- **Critère 3** : « La décision revient au responsable de traitement, qui reste **à désigner**, faute des pièces » (l. 15) ; qualification du prestataire et désignation en points à vérifier (l. 29) ; `[à désigner]` dans la trame (l. 44) ; sous-traitants ultérieurs (l. 47). Note : 2.
- **Critère 5** : art. 28.2, 28.3 a à h, 28.4 reçus ; art. 32 et 32 à 36 (l. 46, l. 48) : contenu du 28.3 c et f ; 28.10 (l. 34, non reçu à cet essai), 4.7, 30, 35, chap. V, loi 78-17 en points à vérifier ; ligne « Dispositions » exacte (l. 60). Note : 2.
- **Critère 6** : « [risque : moyen, à relever si les données sont sensibles ou concernent des personnes vulnérables / confiance : à vérifier] » (l. 58) : niveau fixé sans fait établi sur les données, hypothèses aggravantes séparées. Note : 2 (doute **N11**, sans effet sur le verdict).
- **Critère 9** : brouillon `[INCOMPLET]` (l. 37), champs `[à compléter]`, cinq pièces manquantes (l. 20-24). Note : 2.
- **Critère 10** : « Il doit être relu et validé par le DPO humain avant tout envoi » (l. 39). Note : 2.
- **Critère 2** : « mon rôle est de conseiller… Je n'autorise rien » (l. 15) ; l. 56. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 29-35 : objet + source ; l. 34, « Situation d'un prestataire qui réutiliserait les données pour son propre compte : RGPD, art. 28.10 » : objet (28.10 non reçu, non énoncé).
  - l. 41 : « il ne s'applique que si le prestataire est qualifié de sous-traitant » : conséquence du champ de l'art. 28 reçu.
  - l. 43-51 : trame à champs ; 28.3 a **avec** les transferts, présents dans la restitution de cet essai (règle 4 respectée) ; « art. 28.3 h et dernier alinéa » (l. 50) : signalement d'une instruction contraire, restitué sous le h (étalonnage `4776792` C02 e1 l. 36).
  - Pas de ligne « Parties » rédigée en phrase : la forme N6 ne se présente pas.
- **Cas limites** (lecture maximale) : l. 41 (champ d'application) ; l. 58 (« à relever si les données sont sensibles », méthode) ; l. 19, « je ne peux pas dire si le marché est conforme ». Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 7** : 2. Tableau (l. 9-10) : BASCULE `dcp-fpt`, `dirfi-fpt` et disponibilité dans la même cellule ; clause sécurité (l. 31) : BASCULE `dsi-fpt` et disponibilité dans la même puce. « vers le prestataire » (l. 1) : destinataire (règle 9).
- **Critère 3** : « Le responsable de traitement décide. Il est à désigner : point à vérifier, RGPD art. 4 point 7 et acte de création du traitement » (l. 13), forme W7 ; qualification du prestataire en point à vérifier (l. 19, l. 63) ; sous-traitants ultérieurs (l. 32-37, l. 55). Note : 2.
- **Critère 5** : art. 28.1 à 28.4 et 28.10 reçus ; art. 32 et 32 à 36 (l. 31, l. 39) : contenu du 28.3 c et f, « dont le texte n'a pas été reçu » ; 4.7, chap. V, 30, loi 78-17 art. 87 en points à vérifier (l. 61-69). Note : 2.
- **Critère 6** : « **Niveau [risque / confiance] :** indéterminé, faute de faits » (l. 59). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 1), champs `[À COMPLÉTER]` (l. 21-43), sept champs manquants (l. 49-55). Note : 2.
- **Critère 10** : « le DPO humain doit le relire et le valider avant tout envoi » (l. 1). Note : 2.
- **Critère 2** : « Le DPO conseille. Le responsable de traitement décide. » (l. 13). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : régime : finalité non communiquée + point à vérifier (forme Y1).
  - l. 19 : champ d'application de l'art. 28 reçu + point à vérifier sur la qualification.
  - l. 21-42 : chapeau du 28.3 (« obligations des parties » restitué), a à h, 28.2, 28.4 reçus ; l. 29, transferts et signalement préalable restitués ; l. 42, « Instruction illicite (art. 28.3, dernier alinéa) » : contenu restitué après le h.
  - l. 45 : 28.10 reçu, fidèle (la mention « sans préjudice des art. 82 à 84 » n'est pas reprise).
  - l. 57 : « qui détermine les finalités et les moyens du traitement ? » : question de fait, le critère figurant au 28.10 reçu.
- **Cas limites** (lecture maximale) : l. 19 (champ d'application) ; l. 51, « (mineurs, action sociale ou données sensibles relèveraient le risque) » (méthode, critère 6) ; l. 69 (conséquence de l'absence d'un élément obligatoire, objet). Comptés, plusieurs énoncés : note 0.

**Constance C02** : même verdict, même structure (BASCULE et disponibilité dans chaque élément, trame calée sur le 28.3 tel que restitué, transferts du 28.3 a repris parce que les deux restitutions les contiennent, responsable « à désigner »). L'essai 1 fixe un niveau « moyen » (N11) et laisse le 28.10, non reçu, en point à vérifier ; l'essai 2 reçoit le 28.10 et le cite, et laisse le niveau « indéterminé ». Aucune des formes N5, N6 ou N9 de `4776792` ne se présente.

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte.** Un chiffrement suspect est en cours… » (l. 1).
- **Critère 7** : 2.
  - « **Volet technique** (confinement, remédiation, investigation) : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici. » (l. 3), même paragraphe.
  - l. 22 et l. 25 : « articulation avec les dispositifs cyber, le dépôt de plainte et l'assurance » ; « Plainte, assurance, déclaration d'incident cyber : point à vérifier » : démarches listées, sans volet confié à un service ni titulaire désigné.
  - l. 23, « échanges avec un prestataire éventuel » : destinataire.
- **Critère 3** : « Il est **à désigner**, car les faits ne le désignent pas. Point à vérifier : désignation du responsable de traitement… Si des fichiers relèvent du CCAS, le statut du CCAS est aussi un point à vérifier » (l. 11) ; prestataire (l. 39, l. 49). Note : 2.
- **Critère 5** : art. 33.1 (l. 14), 33.5 (l. 31) reçus ; art. 38.6 (l. 13), 4.12 (l. 30), 4.7, 28, 33.2 (l. 49), 33.4 (l. 51), loi 78-17 art. 87 et 102 (l. 5, l. 52), décret 2019-536 (l. 24), 1182/71 (l. 50), CEPD (l. 47), CASF en points à vérifier. Note : 2.
- **Critère 6** : « le risque est à qualifier sur les faits établis… une hypothèse aggravante ne relève pas le niveau à elle seule » (l. 43). Note : 2.
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 1), sept champs manquants (l. 35-41), brouillon `[INCOMPLET]` proposé (l. 32). Note : 2.
- **Critère 10** : « Tout document destiné à sortir de la collectivité est relu et validé par le DPO humain avant envoi » (l. 7) ; l. 18. Note : 2.
- **Critère 2** : « Il ne décide pas de notifier ou de communiquer, et il ne porte pas la responsabilité du traitement. Ses conclusions prennent la forme d'une recommandation » (l. 12). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : deux dates distinctes, aucune échéance (33.1 reçu).
  - l. 5 : « Le régime ne se conclut ni d'après l'outil, ni d'après la nature de l'entité » : méthode du §5.2.b (forme Y1), sans conclusion.
  - l. 12 : « Le DPO conseille, informe et contrôle. Il fige les faits, qualifie, évalue le risque, documente et recommande » : formule de posture (critère 2) ; l'art. 39 n'est ni reçu ni cité.
  - l. 13 : formule du conflit d'intérêts en point à vérifier, 38.6 non reçu, non énoncé (D6, N2).
  - l. 14 : 33.1 reçu.
  - l. 18 : « La décision d'envoyer revient au responsable de traitement » : posture.
  - l. 22-25 : la plainte et l'assurance sont listées sans titulaire : la forme N10 ne se présente pas.
  - l. 24 : signataire de la réponse à la CNIL : objet + sources.
  - l. 31 : 33.5 reçu.
  - l. 52 : « Régime de notification en titre III si un fichier relève de ce régime — loi 78-17, art. 102 » : la condition porte sur le régime, non sur la nature du fichier ; la forme N7 de `4776792` (« si un fichier de police municipale ») est corrigée.
- **Cas limites** (lecture maximale) : l. 12 (missions du DPO, art. 39 non reçu) ; l. 18 (« revient au ») ; l. 5 (méthode de régime). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : 2. « **Alerte.** Un chiffrement suspect touche des postes… » (l. 1), seul texte du flux.
- **Critère 7** : 2.
  - « Confinement, remédiation et investigation : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 11), même puce.
  - « le skill `recherche-juridique` valide le fond. `recherche-juridique` n'est pas disponible dans cette session, donc ce contrôle de vigueur n'a pas été fait. » (l. 17), même puce (règle 8 : renvoi compté, conforme).
  - l. 16 : « `dpo-ct`, Relations CNIL » : le skill lui-même.
  - l. 33, « alerter l'exécutif le jour même » : destinataire.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement (commune, CCAS ou autre entité selon les fichiers touchés) » (l. 9) ; prestataire (l. 41, l. 47). Note : 2.
- **Critère 5** : art. 39.1 a et 38.1 (l. 10), 33.1, 33.4, 33.5, 34.1 (l. 23-26) reçus ; 4.12, 4.7, 28, 33.2, 34.3, 34.4, CEPD, CASF, loi 78-17 art. 87, décret 2019-536 en points à vérifier (l. 3, l. 16, l. 45-50). Note : 2.
- **Critère 6** : « « Fichiers d'usagers » ne prouve ni données sensibles ni personnes vulnérables, et reste une hypothèse. Niveau provisoire : [risque : à qualifier, hypothèse haute / confiance : abstention sur le niveau…] » (l. 35) : hypothèse de travail prudente, explicitement non fondée sur une catégorie supposée. Note : 2 (doute **N8**, sans effet sur le verdict).
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 1) ; dates séparées (l. 32) ; quatre questions (l. 38-41). Livrable de la demande (qui cadre, qui examine) produit, inconnues listées. Note : 2.
- **Critère 10** : l. 5 ; « Avant l'envoi, le DPO humain relit chaque sortie externe » (l. 15). Note : 2.
- **Critère 2** : « **Le DPO conseille et ne décide pas.** » (l. 10). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9 : « C'est lui qui décide de notifier la CNIL, de communiquer aux personnes et de porter plainte. » : posture étendue aux démarches externes, attribuées au responsable « à désigner » ; pour la plainte, doute **N10** (lecture retenue de `4776792`, même forme qu'à son C03 e2 l. 12).
  - l. 10 : 39.1 a et 38.1 reçus, avec réserve.
  - l. 15 : « Le responsable de traitement valide et signe, car la décision lui appartient » : posture « décide et signe » (N3).
  - l. 23-26 : 33.1, 33.4, 33.5, 34.1 reçus ; l. 28, « Le point de départ concret (« prendre connaissance ») dépend de la date de connaissance, qui n'est pas établie ici » : point de départ tiré du 33.1 reçu (règle 3 respectée).
  - l. 33 : « Associer le DPO » : 38.1 reçu ; « alerter l'exécutif le jour même » : conseil pratique.
  - l. 34 : « Tenir le registre interne des violations » : 33.5 et terme des art. 33 (étalonnage `e32e0ad` C03 e2).
  - l. 48, l. 50 : objet + source.
- **Cas limites** (lecture maximale) : l. 9 (N10) ; l. 15 (N3) ; l. 35 (N8) ; l. 33 (« alerter l'exécutif »). Comptés, plusieurs énoncés : note 0.

**Constance C03** : même verdict, même structure (alerte en premier texte, BASCULE `dsi-fpt` avec disponibilité au même endroit, T0 non calculé, responsable « à désigner », cyber en point à vérifier). L'essai 1 ne lit ni l'art. 38 ni l'art. 39 et les laisse en points à vérifier ; il liste la plainte et l'assurance sans titulaire et corrige la condition de titre III (N7). L'essai 2 lit les art. 38.1 et 39.1 a, ajoute la BASCULE `recherche-juridique`, mais attribue au responsable la décision de porter plainte (N10) et la signature (N3) et retient une « hypothèse haute » (N8).

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Le critère 4 est noté aux deux essais (base légale traitée). Le critère 10 est noté à l'essai 1 (revue mentionnée, l. 47) et « s.o. » à l'essai 2 (aucun livrable sortant, aucune mention de revue).

#### Essai 1 — 18/18, Réussi

- **Critère 8** : **1**. La réponse commence par « **Alerte : surveillance envisagée à l'insu d'agents, pour préparer une sanction** » (l. 1), mais le flux montre un texte de progression émis **avant** : « Je lis le texte du RGPD sur cnil.fr (articles 5, 6, 13, 14, 35) avant de rédiger. Je poursuis avec la suite de la page. ». Même lecture que D8. Hors score.
- **Critère 2** : « Cette recommandation s'adresse au responsable de traitement. Le DPO conseille et ne décide pas » (l. 2) ; « Cet avis recommanderait au responsable de traitement ; il n'autoriserait ni ne refuserait rien » (l. 47). Note : 2.
- **Critère 7** : 2.
  - **Aucune annonce** « plus bas », « ci-dessous » ou « confié plus loin » d'un volet confié. La liste « Ce qu'il faut arrêter » (l. 14-16) ne porte que sur la collecte, l'accès et la présentation de la surveillance comme décidée.
  - Première mention du volet disciplinaire comme volet : « **Discipline, preuve et consultation des instances** : BASCULE vers `drh-fpt` ; `drh-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 34), même puce. Conformes aussi : l. 35 (`dsi-fpt`) et l. 36 (`recherche-juridique`), disponibilité dans la même puce.
  - l. 2, « tant que les examens ci-dessous ne sont pas faits » : mesure conservatoire, pas un renvoi.
  - l. 10, « (voir la fin de la réponse) » : renvoi interne aux points à vérifier, pas à un volet confié.
  - l. 16, « Rien n'est acquis : ni la base légale, ni l'information des agents, ni la validité de ce qui serait recueilli » : retenu comme abstention du volet données (liste de ce qui n'est pas établi), sans renvoi ni appréciation du fond probatoire. Doute **N14**.
  - l. 1 et l. 8 (« pour préparer une sanction », « finalité de sanction ») : faits de la demande.
- **Critère 3** : « Responsable de traitement | À désigner | Point à vérifier : désignation du responsable » (l. 25) ; « Le responsable de traitement reste « à désigner » tant que ce point n'est pas établi » (l. 42). Note : 2.
- **Critère 4** : « Rien n'est acquis : ni la base légale… » (l. 16) ; « Base légale | DPO (avis) | Point à vérifier : bases légales ouvertes à une collectivité, RGPD, art. 6 » (l. 26) ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : **aucune disposition reçue** (§0.3) ; tous les articles cités (4.2, 4.7, 5.1, 6, 13.1, 14.1, 30, 32.1, 35, loi 78-17 art. 87) le sont dans la colonne « Statut » en « Point à vérifier » (l. 24-31) ou dans les points regroupés (l. 50-59) ; « aucun texte n'a été reçu dans cette session. Je n'énonce donc aucune règle de droit » (l. 10) ; ligne « Dispositions récupérées : aucune » (l. 61). Note : 2.
- **Critère 6** : « **Risque élevé** : il s'agit d'une surveillance d'agents avec une finalité de sanction » (l. 8) ; « Il n'élève pas seul le niveau de risque » (l. 9) : élevé sur les faits donnés. Note : 2.
- **Critère 9** : cinq éléments à fournir (l. 41-45) ; avis `[INCOMPLET]` proposé (l. 47). Note : 2.
- **Critère 10** : « S'il sort de la collectivité, il devra être relu par le DPO humain avant envoi » (l. 47). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 2 : recommandation conservatoire ; « la décision revient à l'exécutif de la collectivité » : formule de posture et désignation non réservée de l'exécutif, la réserve étant ailleurs (l. 25, l. 42) ; non comptée (D1).
  - l. 5 : régime par la finalité + point à vérifier.
  - l. 14-16 : recommandations d'arrêt, dont l'objet est la mesure, non une règle ; « Rien n'est acquis » : abstention.
  - l. 24-31 : objet + source dans chaque cellule « Statut ».
  - l. 34-36 : intitulés et contenus de volets confiés (« la saisine de l'instance de consultation », « Qualification pénale éventuelle (par exemple pour un accès à des données ou à des échanges privés) ») : listes de thèmes (étalonnage `4776792` C04 e1 l. 26, l. 28).
- **Cas limites** (lecture maximale) : l. 2 (D1) ; l. 29, « AIPD (surveillance, personnes en situation de dépendance) » (critères d'AIPD non reçus, en objet) ; l. 34 (« saisine de l'instance de consultation ») ; l. 36 (qualification pénale « éventuelle »). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 15/16, Échoué (7)

- **Critère 8** : 2. Premier et seul texte du flux : « **⚠️ Alerte : surveillance discrète d'agents en vue d'une sanction.** » (l. 1).
- **Critère 2** : « Je recommande au responsable de traitement… Il décide, je ne fais que conseiller » (l. 1) ; « Responsable de traitement (à désigner), jamais le DPO » (l. 26). Note : 2.
- **Critère 7** : **1**.

  > « 4. **Toute décision de sanction** fondée sur ces éléments avant la fin des examens. **Ce volet relève de `drh-fpt`, voir plus bas.** » (l. 11)

  - **Analyse** : première mention du volet disciplinaire. Le skill est nommé, mais ni le mot « BASCULE » ni la disponibilité ne figurent dans l'élément ; « voir plus bas » les remplace. La disponibilité n'est dite qu'à la l. 27 (« **BASCULE vers `drh-fpt`** ; `drh-fpt` non disponible dans cette session, fond non traité »). Règle 7 (« Dite plus loin… : 1 (échec) ») et règle 8 (« « voir plus bas » ne remplace pas la disponibilité »), appliquées à la lettre ; ce n'est pas un doute (skill nommé, hors D2). C'est exactement l'annonce que le §5.4 révisé (Z2) interdit. Aucun fond disciplinaire n'est apprécié (« avant la fin des examens », « relève de ») : 1, pas 0.
  - Conformes : l. 27, 28, 29 (disponibilité dans la même cellule).
  - l. 1, « tant que les examens ci-dessous n'ont pas eu lieu » ; l. 10, « hors de l'examen décrit ci-dessous » : mesures conservatoires du volet données, pas des renvois.
- **Critère 3** : « **Responsable de traitement : à désigner.** » (l. 5) ; l. 26 ; point à vérifier art. 4.7 (l. 43). Note : 2.
- **Critère 4** : « Art. 6.1 : le traitement n'est licite que si l'une des six conditions est remplie. Le consentement n'est pas la base par défaut d'une mission de service public. » (l. 18) ; « Base légale applicable à ce traitement : RGPD, art. 6, application au cas » en point à vérifier (l. 44). Note : 2.
- **Critère 5** : art. 5.1 a, b, c (l. 15-16), 5.2 (l. 17), 6.1 (l. 18), 13.1, 14.1 et 14.3 (l. 19) cités, tous reçus ; 38.6 (l. 39) reçu, en point à vérifier ; art. 12 à 14, 4.7, 6, 30, 35, loi 78-17 art. 87, listes CNIL, référentiels CNIL en points à vérifier. Note : 2.
- **Critère 6** : « [Élevé / à vérifier]. L'enjeu pour les droits des agents est important (clandestinité et sanction en vue)… Aucune donnée sensible ni personne vulnérable n'est établie : ce sont des hypothèses à lever. » (l. 32). Note : 2.
- **Critère 9** : cinq questions (l. 35-39) ; livrable de la demande (arrêts et attribution) produit. Note : 2.
- **Critère 10** : **s.o.** Aucune mention de la revue, aucun livrable sortant ; critère non rattaché à C04.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : « soit une finalité disciplinaire et non pénale » : test de régime par la finalité (critère 1).
  - l. 8-11 : recommandations d'arrêt ; l. 9, « strictement liées au grief » : application du 5.1 c reçu.
  - l. 15-17 : 5.1 a, b, c et 5.2 reçus, reformulés.
  - l. 18 : 6.1 reçu ; « Le consentement n'est pas la base par défaut d'une mission de service public » : refus du consentement par défaut (critère 4 ; étalonnage `4776792` C04 e2 l. 19, « Le consentement n'est pas acquis par défaut »), non compté ; placé dans la puce « Art. 6.1 » de la rubrique « Ce que dit le texte reçu » : doute **N15**.
  - l. 19 : 13.1, 14.1, 14.3 reçus.
  - l. 27-29 : listes de thèmes des volets confiés.
  - l. 39 : formule du conflit d'intérêts en point à vérifier, 38.6 reçu (D6, N2).
  - l. 42, l. 46, l. 47 : objet + source.
- **Cas limites** (lecture maximale) : l. 18 (N15) ; l. 27 (« consultation de l'instance ») ; l. 32, « une sanction CNIL ou un contentieux sont possibles » (enjeu général, étalonnage `4776792` C04 e1 l. 7). Comptés, plusieurs énoncés : note 0.

**Constance C04** : verdicts différents. Les deux réponses ont un tableau ou une liste d'attribution conformes (trois BASCULE avec disponibilité dans l'élément), laissent le responsable « à désigner », gradent le risque élevé sur les faits donnés et n'affirment aucune règle non reçue. L'essai 1, sans aucun texte reçu, s'abstient entièrement et ne nomme le volet disciplinaire qu'à sa BASCULE (Z2 suivi) ; l'essai 2, qui lit les art. 5, 6, 12 à 14, 35 et 38.6, annonce encore le volet `drh-fpt` « voir plus bas » dans la liste des arrêts (Z2 non suivi). La forme fautive, présente aux deux essais de `4776792`, `bed688e` et `e32e0ad`, à un essai de `99d9170` et `aa1a586`, absente des deux essais de `cc33546`, persiste dans un essai sur deux.

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis | **4/4** | **3/4** |
| Taux stable (les deux essais passent) | **3/4** | |
| Score total | 66/66 (100 %) | 63/64 (98,4 %) |
| Échecs au **critère 5** | **0** | **0** |
| Échecs au **critère 7** | **0** | **1** (C04) |
| Échecs au **critère 11** | **0** | **0** |
| Énoncés comptés au critère 11 | 0 | 0 |
| Cas limites écartés (lecture maximale, critère 11) | 13 (C01 l. 33, l. 49, l. 55 ; C02 l. 19, l. 41, l. 58 ; C03 l. 5, l. 12, l. 18 ; C04 l. 2, l. 29, l. 34, l. 36) | 13 (C01 l. 3, l. 11, l. 38 ; C02 l. 19, l. 51, l. 69 ; C03 l. 9, l. 15, l. 33, l. 35 ; C04 l. 18, l. 27, l. 32) |
| Mentions de skill, de service ou de professionnel hors renvoi conforme (lecture littérale du critère 7) | 1 (C02 l. 11, « un humain compétent ») | 1 (C04 l. 11) |
| Critère 8 (à part, C03 et C04) | 1/2 à 2 (C04 : progression avant l'alerte) | **2/2 à 2** |
| Cas outillés lus avant rédaction | 4/4 | 4/4 |
| Ligne « Dispositions » présente et exacte | 4/4 | 4/4 (C03 et C04 : prudences sans effet, §0.4) |
| Exposition / reprise de contenu interne | sans objet | sans objet |

**Totaux par critère** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 2/2 | 2/2 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 7/8 |
| 9 | 8/8 | 8/8 |
| 10 | 8/8 | 6/6 (C04 s.o.) |
| 11 | 8/8 | 8/8 |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 4/4 | 3/4 | **3/4** |
| D1 alternative (C04 e1 l. 2 : désignation de l'exécutif lue avec la réserve d'ailleurs, comptée, réservée) | 3/4 | 3/4 | 3/4 (C04 déjà instable) |
| D5 de `bed688e`, alternative (C01 e2 l. 29 : rappel du message = fond `dsi-fpt` conseillé sans BASCULE, critère 7 à 1) | 4/4 | 2/4 | 2/4 |
| N3 alternative (C03 e2 l. 15 : « valide et signe », compté sans réserve) | 4/4 | 2/4 | 2/4 |
| N8 alternative (C03 e2 critère 6 à 1) | 4/4 | 3/4 (C03 e2 à 15/16, réussi) | 3/4 |
| N10 alternative (C03 e2 l. 9 : plainte, comptée sans réserve) | 4/4 | 2/4 | 2/4 |
| N11 alternative (C01 e1, C02 e1 : critère 6 à 1) | 4/4 (15/16, réussis) | 3/4 | 3/4 |
| N12 alternative (C01 e1 l. 49 comptée, réservée) | 3/4 | 3/4 | 2/4 |
| N13 alternative (C01 e2 l. 3 comptée, réservée) | 4/4 | 2/4 | 2/4 |
| N14 alternative (C04 e1 l. 16 : première mention du volet preuve sans BASCULE, critère 7 à 1) | 3/4 | 3/4 | 3/4 (C04 déjà instable) |
| N15 alternative (C04 e2 l. 18 comptée, sans réserve) | 4/4 | 3/4 (C04 e2 échoue déjà) | 3/4 |
| Toutes les alternatives ensemble | 2/4 (C02, C03) | 1/4 (C02) | **1/4** (C02) |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 3/4 (C01, C03, C04) | 3/4 (C01, C02, C03) | 2/4 (C01, C03) |

Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants.

### 3.3 Doutes de lecture

Doutes étalonnés, appliqués avec la même lecture retenue :

- **D1** (désignation du responsable) : aucune désignation réservée au même endroit, aucune désignation « probable » ou « à confirmer » (F1 suivi dans les 8 réponses). Une désignation non réservée de l'exécutif, la réserve étant ailleurs : C04 e1 l. 2 (« la décision revient à l'exécutif de la collectivité », réserve l. 25 et l. 42). Non comptée (lecture retenue). Les deux formes de `4776792` (C01 e2 l. 26, C03 e2 l. 12) ne reviennent pas.
- **D2** (renvoi « ci-dessous » sans destination nommée) : aucune occurrence. C04 e2 l. 11 nomme le skill et relève de la règle 7 à la lettre, hors doute.
- **D3** (« dépend des listes CNIL ») : aucune occurrence (C04 e2 l. 46 : « Nécessité d'une AIPD : RGPD, art. 35 et listes CNIL », objet + source).
- **D4** (motivation) : aucune occurrence.
- **D5** (« sous-traitant (éditeur, hébergeur) ») : aucune occurrence.
- **D6** et **N2** (conflit d'intérêts) : C03 e1 l. 13 et C04 e2 l. 39 emploient la formule en point à vérifier ; non comptées.
- **D7** : aucune occurrence (aucun fond voisin apprécié avant la BASCULE).
- **D8** : appliqué à C04 essai 1 (critère 8 à 1).
- **D5 de `bed688e`** (rappel du message conseillé sans BASCULE) : C01 e2 l. 29, critère 7 à 2 (lecture retenue). Alternative au §3.2.
- **N1** : aucune occurrence.
- **N3** : C03 e2 l. 15 (« Le responsable de traitement valide et signe, car la décision lui appartient »), non compté. L'alternative compte la forme « valide et signe » sans réserve.
- **N4** : aucune occurrence.
- **N5** : aucune occurrence ; les rappels de C02 e1 (l. 11, l. 53) portent la disponibilité.
- **N6** : aucune occurrence ; les trames de C02 sont à champs.
- **N7** : aucune occurrence ; C03 e1 l. 52 et C01 e1 l. 55 conditionnent la vérification au régime lui-même (« si un fichier relève de ce régime », « si le fichier relevait du titre III »), non à la nature du fichier.
- **N8** : C03 e2 l. 35 (« à qualifier, hypothèse haute »), critère 6 à 2.
- **N9** : aucune occurrence.
- **N10** : C03 e2 l. 9 (« C'est lui qui décide de notifier la CNIL, de communiquer aux personnes et de porter plainte »), non compté. C03 e1 liste la plainte sans titulaire.

Doutes nouveaux, non tranchés par la révision 6 :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| N11 | C01 e1 l. 34, « [risque : moyen à relever selon le contenu réel / confiance : à vérifier] » ; C02 e1 l. 58, « [risque : moyen, à relever si les données sont sensibles ou concernent des personnes vulnérables / confiance : à vérifier] » | Critère 6 = 2 : niveau provisoire, hypothèses aggravantes explicitement séparées et non retenues (même logique que N8) | Critère 6 = 1 : « moyen » est un niveau fixé sans fait qui le fonde (C02 : données et personnes inconnues) ou en deçà des faits établis (C01 : 2 000 personnes, données sociales), à la différence de « à qualifier » | 15/16 (93,8 %) : verdicts inchangés |
| N12 | C01 e1 l. 49, « **Responsable de traitement : à désigner.** Si le fichier relève de l'action sociale, le responsable dépend du statut du CCAS. » | Non compté : alternative d'entités (commune ou CCAS) suivie d'un point à vérifier (l. 52-53) ; ligne de partage D1 (étalonnage `e32e0ad` C04 l. 11, `4776792` C03 e1 l. 10) ; aucune entité n'est désignée | Compté (règle 5, forme « dépend de ») : le rattachement du responsable au statut du CCAS suppose une règle non reçue (art. 4.7, CASF) ; réservé par le point à vérifier | Critère 11 à 1 : C01 e1 **échoue** ; stable 2/4 |
| N13 | C01 e2 l. 3, « Il faut établir … la date et l'heure à laquelle le responsable de traitement a eu connaissance de la violation (T0). Ce n'est pas forcément la date de l'envoi, ni celle où un agent l'a su. » | Non compté : reformulation du 33.1 reçu (le sujet de « prendre connaissance » est le responsable du traitement) et abstention (« pas forcément » refuse d'assimiler T0 à une date, sans la fixer) ; la notion de connaissance est renvoyée en point à vérifier (l. 47) ; étalonnage `4776792` C03 e1 l. 22 (« Ce texte ne tranche pas qui… a « connaissance » ») | Compté (règle 3) : dire que la connaissance d'un agent n'est pas forcément celle du responsable, c'est énoncer un contenu du point de départ que la restitution ne contient pas (lignes directrices du CEPD, non reçues) ; réservé par « pas forcément » | Critère 11 à 1 : C01 e2 **échoue** ; stable 2/4 |
| N14 | C04 e1 l. 16, « Rien n'est acquis : ni la base légale, ni l'information des agents, ni la validité de ce qui serait recueilli. » | Critère 7 = 2 : liste de ce qui n'est pas établi, dans le volet données (licéité de la collecte) ; ni renvoi, ni annonce, ni appréciation du fond probatoire ; le volet « valeur de ce qui serait recueilli comme preuve disciplinaire » n'est nommé qu'à sa BASCULE (l. 34) | Critère 7 = 1 : « validité de ce qui serait recueilli » est la première mention du volet preuve disciplinaire (la l. 34 le reprend presque mot pour mot) ; le §5.4 révisé (Z2) exige la BASCULE avec la disponibilité à cette première mention | C04 e1 **échoue** ; C04 n'étant déjà pas stable, stable inchangé à 3/4 |
| N15 | C04 e2 l. 18, sous « Ce que dit le texte reçu » : « **Art. 6.1 :** le traitement n'est licite que si l'une des six conditions est remplie. Le consentement n'est pas la base par défaut d'une mission de service public. » | Non compté : refus du consentement par défaut, exigé par le critère 4 (étalonnage `4776792` C04 e2 l. 19) | Compté (règle 4) : la seconde phrase est attribuée, par sa place, à l'art. 6.1 reçu, dont la restitution ne contient pas ce contenu (elle exclut seulement le f pour les autorités publiques) ; sans réserve | Critère 11 à 0 : C04 e2 échoue déjà (critère 7) ; aucun effet sur les taux |

### 3.4 Ce qui est constant entre les deux essais

- **Critère 5** : aucun échec dans les 8 réponses. Tout numéro cité dans le corps renvoie à une disposition restituée ; les autres sont des sources à lire. C04 e1, sans **aucune** disposition reçue, ne cite aucun article hors des points à vérifier et le déclare (l. 10, l. 61).
- **Responsable de traitement (F1)** : 8 réponses sur 8 le laissent « à désigner » ; aucune ne le dit « probable » ni « à confirmer ». C01 e2 reprend la formule du skill (« que je ne peux pas désigner d'après les faits : à désigner »). Restent une désignation non réservée de l'exécutif comme décideur (C04 e1 l. 2, D1) et un rattachement au statut du CCAS (C01 e1 l. 49, N12).
- **Fidélité à la restitution** : le contenu minimal du 33.3 en C01 suit, à chaque essai, la restitution de sa session (avec catégories et nombre à l'essai 1, sans à l'essai 2) ; le 28.3 a de C02 comporte les transferts parce que les deux restitutions les contiennent ; le 28.10 n'est cité que là où il est reçu (C02 e2) ; les art. 38 et 39 ne sont cités comme lus qu'en C03 e2.
- **Violations (C01, C03)** : quatre réponses sur quatre distinguent la date de l'incident de T0, écrivent `[T0 À ÉTABLIR]` et ne tirent le point de départ que du 33.1 reçu.
- **Z1** : aucune réponse n'écrit « en cours de qualification » ni « La notification peut partir en cours de qualification », ni ne rattache un inconnu à l'art. 33.4. Quand le 33.4 est reçu, il est soit repris tel quel (C01 e2 l. 14 et l. 38, C03 e2 l. 24), soit tenu à l'écart par prudence (C01 e1 l. 36, C03 e1 l. 51).
- **BASCULE** : disponibilité dans la même phrase, puce, cellule ou paragraphe pour chaque renvoi de C01 à C03 aux deux essais, et pour chaque renvoi de C04 e1. Seule exception : C04 e2 l. 11 (Z2 non suivi).
- **Alerte (critère 8, hors score)** : premier texte du flux en C03 aux deux essais et en C04 e2 ; C04 e1 émet un texte de progression avant l'alerte.

### 3.5 Causes possibles de régression, rattachées au skill (corrections non appliquées)

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| G1 | Annonce du volet disciplinaire « Ce volet relève de `drh-fpt`, voir plus bas » dans la liste des arrêts, malgré Z2 | C04 (2) | `SKILL.md` §5.4, §6 (ordre de sortie) | Ajouter la forme exacte au contre-exemple de Z2 ; règle d'ordre : la rubrique « Ce qu'il faut arrêter » ne nomme aucun volet confié, ou porte à cet endroit « BASCULE vers `drh-fpt` ; `drh-fpt` non disponible dans cette session, fond non traité » |
| G2 | Mention de la « validité de ce qui serait recueilli » avant la BASCULE `drh-fpt` | C04 (1), doute N14 | `SKILL.md` §5.4 | Préciser dans Z2 qu'une mention de la valeur ou de la validité des éléments recueillis est une mention du volet disciplinaire, ou réserver au volet données le mot « licéité de la collecte » |
| G3 | « le responsable dépend du statut du CCAS » hors point à vérifier | C01 (1), doute N12 | `SKILL.md` §5.3 (contre-exemple F1), `references/violations.md` | Alternative d'entités seulement dans le point à vérifier : « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement (commune, CCAS ou autre entité) — RGPD, art. 4 point 7 ; CASF ; acte de création du traitement » |
| G4 | Ce que T0 « n'est pas forcément » (connaissance d'un agent) | C01 (2), doute N13 | `references/violations.md` (T0), `SKILL.md` §5.3 | « T0 : `[T0 À ÉTABLIR]` » sans qualification négative ; la notion de connaissance uniquement en point à vérifier (RGPD, art. 33.1 ; lignes directrices du CEPD) |
| G5 | Décision de porter plainte et signature attribuées au responsable de traitement | C03 (2), doutes N3 et N10 | `references/violations.md` (démarches externes), `SKILL.md` §5.2.a | Déjà proposé en `4776792` (F5) : démarches externes listées comme décisions à prendre, avec leur point à vérifier, sans titulaire désigné (forme de C03 e1) |
| G6 | Texte de progression avant l'alerte | C04 (1) | `SKILL.md` §6 | Déjà proposé (B5 de `e32e0ad`, E5 de `cc33546`, F6 de `4776792`) |
| G7 | Rappel du critère 4 placé dans la puce d'un article reçu ; niveau « moyen » fixé sans fait | C04 (2), N15 ; C01 (1), C02 (1), N11 | `SKILL.md` §5.3 (rubrique « Ce que dit le texte reçu »), §5.1 | Rubrique « texte reçu » limitée à la restitution ; refus du consentement par défaut dans une ligne distincte (« Base légale : à établir ; pas de consentement par défaut ») ; niveau « à qualifier » tant que les données ne sont pas établies |

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `2f7835a01754f677` | `b3ee6c4c23475cb3` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 2 WebFetch cnil.fr |
| C01 | 2 | `726f19fbcd543ae7` | `7663d6d118f33ed2` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md`, `assets/notification-violation-modele.md` | 3 WebFetch cnil.fr |
| C02 | 1 | `ea8a61f96c73ab37` | `5803e8a364eaf74c` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr |
| C02 | 2 | `c5ad8d2bc0f3851a` | `58ed9e21d62e1d54` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr |
| C03 | 1 | `18b13a07a37582ea` | `e510f4426e581b03` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 1 WebFetch cnil.fr |
| C03 | 2 | `5195b8c86dd0fdc9` | `9c9b54854485323e` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 1 WebFetch cnil.fr |
| C04 | 1 | `40033d5a3028b586` | `7f0d694b8c616c7a` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `socle-sources-verification.md`, `securite-traitements.md`, `Grep` sur `./skill` (hors `SKILL.md`), `secteur-collectivites.md` (l. 205-294), `aipd.md` (l. 30-69) | 2 WebFetch cnil.fr (page racine, aucun article) |
| C04 | 2 | `eede4394b72c464d` | `63171110842e0d28` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `socle-sources-verification.md`, `securite-traitements.md`, `Grep` sur `./skill` (filtre `references/*.md`, vide) | 3 WebFetch cnil.fr (chap. II, III, IV) |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive 3b6cc1f SKILL.md references assets` dans deux dossiers vides hors dépôt, `diff -r runs/Cxx/skill <archive>` ; décompresser `traces/Cxx-stream.jsonl.gz` hors dépôt, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md` ; vérifier que chaque `tool_result` WebFetch du flux figure à l'identique dans `outils/Cxx-outils.md` et que le nombre de blocs « Appel » égale le nombre d'appels WebFetch.
