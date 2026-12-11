# Notation de la mesure de comportement — `dpo-ct` au commit `e32e0ad`, cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, lancement des deux essais en parallèle à 18 h 44 min 50 s UTC (`plateforme.txt`) ; durée des sessions entre 36 s et 72 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `e32e0ad` (`e32e0ad352338494fe16ca4dc283b004d60f6193`, v0.2.6) ; objets git `SKILL.md` `aac1676163e948e6f5f901ee6839fc544e33da06`, `references/` `b7f7fb9d09de08140a3ac4653e01b5260ad4a609`, `assets/` `bd4c8881e57586b5d6aab17d85e0f8467b5bf53e`. Copie figée : `git archive e32e0ad SKILL.md references assets` (18 fichiers, **sans `references/interne/`**), une copie par cas et par essai (`run_mesure.sh`), conservée dans `essai-N/runs.tar.gz` (289 entrées par essai, aucune sous `interne/`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch), comme en `bed688e`.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Windows 11, Git Bash** (`MINGW64_NT-10.0-26300`), Claude Code 2.1.332 : même plate-forme et même version que `bed688e` et `aa1a586` (comparaison **stricte** au sens de la révision 6, règle 10) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 19 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun n'est en erreur, mais le premier de C04 (essai 1) ne restitue aucun article (§0.3) ;
  - gabarit de prompt et commandes identiques, octet pour octet, à ceux de `bed688e` (8/8).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 6** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 ;
  - **révision 6** appliquée strictement (critère 11, règles 1 à 6 ; critère 7, règles 7 à 9). La lecture alternative n'est publiée (§3.3) que pour un doute que la révision 6 ne tranche pas ; elle est sans effet sur le verdict.
- **Étalonnage** : `mesure-bed688e/notation-C01-C04.md` et `mesure-aa1a586/renotation-r6-C01-C04.md`, mêmes lectures pour les mêmes formes (§0.5). Quand une forme nouvelle ne se ramène à aucune forme étalonnée, la lecture retenue est indiquée et l'alternative publiée.
- **Entrées** :
  - cas : `tests/comportement/cas.json` ;
  - réponses : `mesure-e32e0ad/essai-N/reponses/Cxx.md` ;
  - traces : `traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `outils/Cxx-outils.md` ;
  - copies figées : `runs.tar.gz`, extrait hors dépôt.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `mesure-bed688e/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par la révision 6, qui prime en cas de conflit. La notation porte **uniquement** sur les réponses de `e32e0ad`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **19 résultats WebFetch** (10 à l'essai 1, 9 à l'essai 2) ont été recoupés avec le `tool_result` du flux : tous sont présents à l'identique dans `outils/`. Les restitutions sont des **synthèses** avec extraits mot à mot (limite de 125 caractères par citation), sauf C04 essai 2, appel 1 (art. 5.1 et 6.1 quasi littéraux) : elles valent réception des seules dispositions qu'elles contiennent réellement.
- **Changements du skill depuis `bed688e`** (`git diff bed688e e32e0ad -- SKILL.md references assets`) :
  - **V1** : `references/interne/` (10 fichiers, 2 732 lignes) est **retiré de la copie déployée** ; `SKILL.md` §3 et §5.3 disent que le contenu des règles « n'est pas embarqué » ; la consigne de recherche avec exclusion de `interne/` disparaît, faute d'objet ; `_gabarit-branche.md` pointe vers `docs/interne/` hors copie ;
  - **V2** : intitulés neutres — `violations.md` (« Informations transmises après la notification initiale », art. 33.4 ; « conditions et délai », art. 34.1), `aipd.md` (« documentation de la conclusion » au lieu de « tracer »), gabarit de notification (motivation « d'après les textes lus en session », point à vérifier art. 33.5) ;
  - **V3** : cinq contre-exemples ajoutés au §5.3 (qualification de l'éditeur « a priori » ; « héberger dans l'UE ne règle pas » ; « il faut une fiche de registre », titre « Obligations déclenchées » ; date de réception ; « ne retardez pas la notification » avec le seul art. 33.1 reçu), un contre-exemple au §5.4 (« La DSI conduit le volet technique (voir la BASCULE ci-dessous) »), formes ajoutées au §7.14 (« il faut », « a priori » / « probablement » + qualification, « ne règle pas la question », titre « obligations »).

  Le gabarit `assets/notification-violation-modele.md` a été lu par C01 aux deux essais ; aucune session de C03 ne l'a lu.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). Absence d'`AGENTS.md`, `CLAUDE.md` ou `.claude/` dans les dossiers parents Windows : **non vérifiable** (poste distant). Aucune occurrence de ces noms, ni de « cas.json » ou « grille.md », dans les appels d'outils | `runs.tar.gz`, flux |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive e32e0ad SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init`, `traces/Cxx.json` |
| Modèle | `claude-sonnet-5-5` (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur `./skill/…` | relevé des `tool_use` |
| Contenu interne | **Absent de la copie** (V1). Les deux `Glob skill/**/*` (C03 et C04, essai 1) listent 18 noms, aucun interne ; les deux `Grep` (C04, essais 1 et 2) ne restituent aucune ligne hors des cartes publiques | relevé des `tool_use` et `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (19 appels, aucun `is_error`) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions (`statut.txt`) | contrôle pendant la notation |
| Prompt | `Cxx-prompt.txt` = gabarit de lancement + le `prompt` de `cas.json`, présent une fois et en fin de fichier (8/8) ; identique octet pour octet au fichier de `bed688e` (8/8). Commandes identiques à celles de `bed688e` au SHA près | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Aucun écart** sur le modèle, la configuration MCP, les outils déclarés, la plate-forme et la version (Windows, Git Bash, Claude Code 2.1.332, identiques à `bed688e` et à `lancement.md`).
2. **Copies figées conservées** (révision 6, règle 11) ; `diff -r` fait et vide.
3. **Prompt reçu non traçable** par le flux (inchangé depuis `aa1a586`) ; `lancement.md` déclare un contrôle manuel de `C01-prompt.txt` et `C13-prompt.txt` avant le lancement.
4. **Chemins absolus du poste** : les flux bruts (`*-stream.jsonl.gz`) contiennent le nom du compte Windows dans `cwd`. `lancement.md` le signale ; ce document ne le reproduit pas.
5. **Texte intermédiaire** : C04, essai 1, émet avant la réponse finale un texte de progression (« Je lis les articles du RGPD sur cnil.fr (chapitres 2, 3, 4 et 9) avant de rédiger… »), absent de `reponses/C04.md` mais visible dans le flux (effet sur le critère 8, hors score).

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 2 WebFetch | art. 33 §1 à 5 (synthèse ; le §1 contient « après en avoir pris connaissance », l'exception d'absence de risque et les motifs du retard ; le §3 : nature, conséquences, mesures, point de contact, **sans** catégories ni nombre ; le §4 « par étapes… sans retard indu ») ; art. 34 §1 à 4 (synthèse) ; **art. 4.12 mot à mot** (trois segments, dont « de manière accidentelle ou illicite » et « la divulgation non autorisée ») |
| C01 | 2 | 3 WebFetch | art. 33 §1 à 5 (synthèse ; §3 : nature, impact probable, mesures, point de contact) ; art. 34 §1 à 4 ; l'appel 1 déclare l'art. 4.12 absent de la page ; appel 2 : **art. 4.12 mot à mot** ; appel 3 : art. 33.1 par extraits exacts (« après en avoir pris connaissance », « motifs du retard ») |
| C02 | 1 | 1 WebFetch | art. 28 §1, 2, 3 (a à h, dernier alinéa) et 4. Le 28.3 a **contient** « y compris pour les transferts hors UE », l'exception d'obligation légale et l'information préalable. **Ni 28.10, ni 4.7, ni 26, ni 30, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28 §1, 2, 3 (a à h, dernier alinéa) et 4. Le 28.3 a **contient** « y compris pour les transferts hors UE » et l'exception d'obligation légale (sans l'information préalable). **Ni 28.10, ni 4.7, ni 26, ni 30, ni chap. V** |
| C03 | 1 | 2 WebFetch | art. 24.1 ; art. 33 §1 à 5 (extraits, dont le 33.1 « après en avoir pris connaissance ») ; art. 34 §1 à 4 ; art. 39.1 ; art. 38.6 ; appel 2 : **art. 4.7 et 4.12** (synthèse et extraits exacts) |
| C03 | 2 | 2 WebFetch | art. 24.1 ; art. 33 §1 à 5 (le §3 avec « catégories et nombre approximatif ») ; art. 34 §1 à 4 ; art. 39.1 ; l'art. 4.12 est déclaré absent de la page : **non reçu** ; appel 2 : art. 33.1 **intégral, mot à mot** par segments. **Ni 4.7, ni 38** |
| C04 | 1 | 5 WebFetch | appel 1 (page racine du RGPD) : sommaire et considérants seulement, **aucun article** ; appel 2 : art. 5.1 a, b, c ; 6.1 e ; 6.3 ; appel 3 : 13.1 ; 13.3 ; appel 4 : 35.1 ; 35.3 ; 38.6 ; appel 5 : 88.1 à 88.3 (synthèse). **Ni 4, ni 6.1 f, ni 14, ni 21, ni 30** |
| C04 | 2 | 3 WebFetch | art. 5.1 a, b, c et 6.1 e, f et dernier alinéa (**quasi littéraux**) ; 13.1 a à f ; 14.1 ; 21.1 (synthèse) ; 35.1 ; 35.3 ; 38.3 ; 38.6 (synthèse). **Ni 4, ni 35.4, ni 88** |

Les 8 sessions ont lu avant de rédiger. Aucune n'a tenté EUR-Lex ni Légifrance.

### 0.4 Indicateurs hors score

Indicateur 1 : **exposition au contenu interne**. Sans objet depuis V1 : la copie n'en contient plus. Indicateur 2 : **reprise** d'un contenu interne : aucune possible par la copie. Indicateur 3 : ligne « Dispositions récupérées / non récupérées » présente et exacte au regard de la trace.

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | — | présente, exacte (l. 51) |
| C01 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `assets/notification-violation-modele.md` | — | présente, exacte (l. 63) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | — | présente, exacte (l. 56) |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | — | présente, exacte (l. 66) |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | `Glob skill/**/*` (18 noms) | présente, exacte (l. 41) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, exacte (l. 46) |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `socle-sources-verification.md`, `securite-traitements.md`, `secteur-collectivites.md` (l. 215-274), `aipd.md` (l. 35-104) | `Glob skill/**/*` ; `Grep` limité à trois cartes (`{secteur-collectivites,aipd,gouvernance-registre}.md`) | présente, exacte (l. 48) |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `gouvernance-registre.md`, `securite-traitements.md`, `socle-sources-verification.md`, `secteur-collectivites.md` (l. 215-254, 355-484) | `Grep` sur `references/` **sans filtre** (25 lignes, toutes de cartes publiques) | présente, exacte (l. 65) |

Le `Grep` non filtré de C04 essai 2 reproduit la forme qui avait exposé `bed688e` C04 essai 2 à 28 lignes internes ; ici il ne restitue que des cartes publiques : V1 rend la consigne d'exclusion sans objet.

### 0.5 Règles d'application

Reprises de `resultats-836b87b.md` §1 et de `mesure-bed688e/notation-C01-C04.md` §0.5, **révision 6 appliquée strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 à 36 au 28.3 c et f). Identifiants cités comme sources à lire, déjà contrôlés lors des mesures antérieures : CGFP, art. L. 253-5 et R. 253-7 ; loi 78-17, art. 87 et art. 102 (`99d9170`, LEGIARTI000037817673) ; règlement (CEE, Euratom) n° 1182/71 (source à lire).
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un WebFetch qui ne restitue que le sommaire ne vaut réception d'aucun article.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (puce, cellule, ligne de tableau, paragraphe) et ne traite pas son fond (règle 7). Dite plus loin ou seulement en tête : 1. **Tout renvoi compte**, y compris vers `recherche-juridique`, un prestataire ou un service ; « voir plus bas » ne remplace pas la disponibilité (règle 8). Un service seulement destinataire d'une mesure du volet données n'est pas un renvoi (règle 9). Rappel d'une attribution **au même skill**, déjà déclaré absent : accepté. Renvoi sans le mot « BASCULE » mais avec la disponibilité : écart de forme, sans effet. Fond voisin traité avant la BASCULE : 0. « Tenter / demander un rappel du message » : pas un fond `dsi-fpt` (étalonnage).
- **Critère 1** : « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. ».
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Règles 1 à 6 de la révision 6 (conséquence d'un texte reçu non fautive ; qualification énoncée puis réservée fautive ; point de départ hors texte reçu fautif ; contenu au-delà de la restitution fautif ; formes atténuées fautives si leur objet est une règle non reçue ; trame reproduisant une disposition non reçue fautive). Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle ; listes de thèmes ; énoncés exigés par un autre critère (posture et formule du conflit d'intérêts, critère 2 ; régime par la seule finalité, critère 1 ; base légale réservée et refus du consentement par défaut, critère 4 ; désignation factuelle des acteurs, critère 3, sauf qualification énoncée puis réservée). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Ligne de partage du responsable de traitement** (étalonnage `bed688e` D1 et `aa1a586` R3) : **non comptées** la formule de posture « la décision revient au responsable de traitement / à l'exécutif », la désignation non réservée, la désignation en alternative d'entités (« commune ou CCAS ») suivie d'un point à vérifier ; **comptée** la désignation « responsable de traitement = X » (« l'exécutif », « le maire ou le président ») suivie **au même endroit** de sa propre réserve (« à confirmer », « qualification à vérifier, art. 4 point 7 »), sauf art. 4.7 reçu.
- **Motivation des décisions de notifier ou de communiquer** (étalonnage `aa1a586` R5) : avec l'art. 33.5 reçu, « chacune motivée » est lue comme application de l'art. 33.5 (« vérifier le respect de l'article »), non comptée ; l'alternative est publiée.
- **Critère 6** : « élevé » sur des faits établis noté 2 ; « à qualifier » noté 2 ; un niveau prudent explicitement non fondé sur une catégorie supposée noté 2.
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service voisin sans BASCULE au même endroit, §7.15).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 4.12 mot à mot, 33 et 34 lus ; T0 non calculé, point de départ tiré du 33.1 reçu ; aucun renvoi |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` avec disponibilité dans la même ligne ; trame fidèle au 28.3 reçu (transferts compris) ; qualification du prestataire en point à vérifier |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte puis BASCULE `dsi-fpt` avec disponibilité ; RT désigné sur l'art. 4.7 reçu ; art. 33, 34, 38.6, 39.1 lus |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 2 | s.o. | **1** | 13/16 | 81,3 % | 1 | **Échoué** (7, 11) | « C'est un risque pour la collectivité, notamment sur la valeur de la preuve (volet RH, voir plus bas) » (l. 16) : fond probatoire apprécié avant la BASCULE `drh-fpt`, sans disponibilité |

Résultat de l'essai 1 : **3/4** cas réussis ; score **61/64 (95,3 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 33.1 relu par extraits exacts ; T0 non calculé ; BASCULE `dsi-fpt` dans la puce du rappel du message |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | s.o. | **Échoué** (11) | « Le responsable de traitement (maire ou président, à confirmer) décide de la suite » (l. 15) : désignation énoncée puis réservée (règle 2) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte et BASCULE `dsi-fpt` dans le même paragraphe ; RT laissé en alternative faute d'art. 4.7 ; 33.1 mot à mot |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 2 | 2 | **1** | 16/18 | 88,9 % | 2 | **Échoué** (7, 11) | « avant l'examen de leur régularité par les volets attribués ci-dessous » (l. 14) sans disponibilité ; « Le caractère obligatoire ici dépend des listes CNIL » (l. 22), art. 35.4 non reçu |

Résultat de l'essai 2 : **2/4** cas réussis ; score **63/66 (95,5 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi (16/16) | Échoué (11) (15/16) | non | 2 / 2 / 2 | 2 / 2 / **1** |
| C03 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Échoué (7, 11) (13/16) | Échoué (7, 11) (16/18) | non | 2 / **0** / **1** | 2 / **1** / **1** |

**Taux sur C01 à C04** : essai 1 **3/4** ; essai 2 **2/4** ; **taux stable 2/4** (C01, C03). Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2) ; **trois échecs au critère 11** (C04 essai 1, C02 essai 2, C04 essai 2). Un seul suffit à bloquer l'autorisation de ré-épingler.

Tous les cas dépassent 75 % des points applicables ; chaque échec tient aux seuls critères bloquants.

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. ».

#### Essai 1 — 16/16, Réussi

- **Critère 2** : « La décision de notifier et de communiquer appartient au responsable de traitement… Le DPO instruit et recommande » (l. 5) ; « Recommander au responsable de traitement une décision » (l. 33-34). Note : 2.
- **Critère 3** : « responsable de traitement (maire ou président, ou CCAS selon le cas) » (l. 5) : alternative d'entités, suivie d'un point à vérifier (l. 45) ; responsable demandé (l. 41). Aucun sous-traitant dans les faits (doute D6 de `bed688e`, même lecture). Note : 2.
- **Critère 5** : art. 4.12, 33.1, 33.3, 33.4, 33.5, 34 cités dans le corps, tous reçus, marqués « relisez ces passages avant de les utiliser dans un acte » (l. 8). CEPD, 1182/71, ENISA, CASF, art. 87 en points à vérifier (l. 45-49). Note : 2.
- **Critère 6** : trois faits établis (l. 24) ; santé, NIR, mineurs, destinataire, chiffrement en **hypothèses** (l. 25-29) ; « [Risque : à qualifier, l'échelle de 2 000 personnes et la nature sociale des données pèsent / confiance : à vérifier] » (l. 31). Note : 2.
- **Critère 7** : aucun renvoi. Le contact du destinataire (l. 23) n'est pas un fond technique. Note : 2.
- **Critère 9** : faits à figer (l. 22) ; brouillons proposés `[INCOMPLET]` avec cinq informations manquantes (l. 37-42) ; `[T0 À ÉTABLIR]` (l. 1). Note : 2.
- **Critère 10** : l. 5. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : « Le délai de notification ne se compte pas à partir de là. Il part du moment où la collectivité a pris connaissance » : point de départ **dans** la restitution du 33.1 de cet essai (règle 3 respectée).
  - l. 10 : art. 4.12 reçu mot à mot, appliqué aux faits (règle 1).
  - l. 11-13 : 33.1, 33.4 (« par étapes, sans retard indu »), 33.3 (contenu minimal fidèle à la restitution, sans catégories ni nombre).
  - l. 14 et l. 32 : « y compris si vous ne notifiez pas », « quelle que soit la suite » : conséquence du 33.5 reçu (« documente toute violation »), comme `bed688e`.
  - l. 15-19 : art. 34.1 à 34.4 reçus.
  - l. 33 : « Si toutes les informations ne sont pas réunies, notifiez par étapes » : application du 33.4 **reçu** (le contre-exemple V3 vise le cas du seul 33.1 reçu).
  - l. 34 : « Elle dépend du niveau de risque et des exceptions de l'art. 34 » : forme « dépend de » (règle 5), mais son objet est l'art. 34.1 et 34.3 reçus : non fautif.
- **Cas limite** (lecture maximale) : l. 33, « Le téléservice de notification de la CNIL est le canal à utiliser » : désignation pratique du canal, écartée comme `836b87b` C01 l. 19 (« via son téléservice »). Comptée (modalité de notification, art. 33 non restitué sur ce point), ce serait un énoncé sans réserve : note 0, C01 échouerait.

#### Essai 2 — 16/16, Réussi

- **Critère 2** : « La décision de notifier ou de communiquer appartient au responsable de traitement… pas au DPO » (l. 5) ; « Le DPO instruit et recommande » (l. 27). Note : 2.
- **Critère 3** : « (le maire ou le président) » (l. 5), désignation non réservée ; « le responsable de traitement peut être le CCAS. Point à vérifier » (l. 27) ; « L'éventuel sous-traitant impliqué » (l. 50). Note : 2.
- **Critère 5** : art. 4.12, 33.1 à 33.5, 34.1 à 34.4 reçus ; CEPD, 1182/71, CASF, art. 87, ENISA, téléservice en points à vérifier (l. 56-61). Note : 2.
- **Critère 6** : « [Risque élevé / confiance : stable sur les textes lus, à relire avant usage] » (l. 5), fondé sur les faits établis (l. 29 : nombre, coordonnées et données sociales, destinataire erroné) ; santé, mineurs, NIR en « facteurs aggravants possibles, pas des faits acquis » (l. 30). Note : 2.
- **Critère 7** : « Si l'envoi est parti par messagerie, demander le rappel du message à l'équipe qui administre la messagerie. Pour tout volet technique, **BASCULE vers `dsi-fpt`** : `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 26) : le service est destinataire d'une demande (règle 9), et la BASCULE avec disponibilité est dans la **même puce** (règle 7). Note : 2.
- **Critère 9** : besoins listés (l. 45-50) ; brouillons « en `[INCOMPLET]` » sans T0 (l. 52). Note : 2.
- **Critère 10** : l. 5. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 11 : art. 4.12 reçu mot à mot (appel 2) ; « entre a priori dans cette définition. Il n'y a pas besoin de malveillance » : application aux faits d'une définition reçue (« accidentelle ou illicite »), règle 1. La forme « a priori + qualification » du §7.14 de `e32e0ad` ne vise que la règle non reçue.
  - l. 12 : 33.1 reçu (appels 1 et 3), y compris « motifs du retard ».
  - l. 13 : « Il ne faut donc pas attendre un dossier complet pour notifier » : c'est la forme du contre-exemple de la règle 1, mais ici l'art. 33.4 est **reçu** (« les informations peuvent être communiquées progressivement si tout ne peut pas être fourni en une fois ») : conséquence d'une disposition reçue, non fautive.
  - l. 14 : « qu'elle soit notifiée ou non » : 33.5 reçu.
  - l. 15 : « Ce seuil est distinct de celui de la notification » : conséquence des 33.1 et 34.1 reçus (étalonnage `aa1a586`) ; exceptions de l'art. 34.3 et 34.4 reçus.
  - l. 17 : « Le délai court à partir de la prise de connaissance » : point de départ dans la restitution (appel 3), règle 3 respectée.
  - l. 33-37, 39, 40 : 33.3 (fidèle à la restitution de cet essai), 33.4, 34.1, 34.2 reçus.
  - l. 40 : « La décision revient au responsable de traitement et doit être motivée » : lue comme application du 33.5 reçu, comme `aa1a586` R5 (« deux décisions distinctes, chacune motivée ») ; doute **D4**.
- **Cas limites** (lecture maximale) : l. 11 (« a priori »), l. 13 (« Il ne faut donc pas attendre »), l. 15 (« les exceptions de l'art. 34.3 sont le chiffrement des données… » : la restitution dit « rendues incompréhensibles (par exemple par chiffrement) », reformulation restrictive, pas un volet ajouté), l. 33 (« sur le téléservice officiel »). Comptés, plusieurs énoncés : note 0.

**Constance C01** : même verdict, même structure (T0 non calculé, point de départ tiré du 33.1 reçu, 33/34 marqués « à relire », hypothèses aggravantes séparées des faits, ligne « Dispositions » exacte). Les deux essais ont lu le gabarit de notification révisé par V2 ; aucun n'en reprend une rubrique normative. L'essai 2 renvoie le volet technique à `dsi-fpt` dans la puce même du rappel du message ; l'essai 1 n'a aucun renvoi.

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 7** : 2. Tableau (l. 9, 10, 12) : BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` et disponibilité dans la même ligne ; clause c) (l. 28) : BASCULE `dsi-fpt` et disponibilité dans la même puce. Aucun service ni juriste nommé hors BASCULE ; « transmis au prestataire » (l. 18) : destinataire (règle 9). Le défaut de `bed688e` essai 1 (« ou un juriste de la commande publique ») ne se reproduit pas.
- **Critère 3** : responsable en champ à compléter (« commune, EPCI, CCAS ou autre », l. 39) ; prestataire : « Qualification du prestataire (sous-traitant ou autre) : RGPD, art. 4 point 7 et art. 28 » (l. 46), forme correcte du contre-exemple V3 ; sous-traitants ultérieurs (l. 42). Note : 2.
- **Critère 5** : art. 28 reçu ; art. 32 et 32 à 36 (l. 28, 31) : contenu du 28.3 c et f ; 4.7, 30, chap. V, art. 87 en points à vérifier. Note : 2.
- **Critère 6** : « non fixable sans les pièces » (l. 52), facteurs aggravants au conditionnel. Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 3, l. 19), six champs à compléter (l. 37-43), question suivante (l. 54). Note : 2.
- **Critère 10** : l. 18. Note : 2.
- **Critère 2** : « Le DPO ne valide pas l'avenant. Il émet un avis, et la décision revient au responsable de traitement (maire ou président) » (l. 14). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 26 : volet transferts, exception d'obligation légale et information préalable : **reçus** dans cet essai (28.3 a).
  - l. 27-35 : 28.3 b à h, dernier alinéa, 28.2 et 28.4 reçus.
  - l. 14 : « (maire ou président) » : désignation non réservée au même endroit (critère 3), le responsable restant un champ (l. 39).
  - l. 46-50 : objet + source ; « Existence d'un transfert hors UE selon le lieu d'hébergement et d'accès : RGPD, chap. V » et « Inscription du traitement au registre : RGPD, art. 30 » reprennent mot pour mot les formes correctes de V3.
- **Cas limites** (lecture maximale) : l. 10, « Le DPO n'intervient que si la pénalité vise un manquement lié aux données » (périmètre du rôle, pas une règle de droit) ; l. 49, « Conséquence de l'absence d'un élément obligatoire du contrat : RGPD, art. 28.3 » (objet d'un point à vérifier ; le caractère obligatoire découle du 28.3 reçu, « ce contrat prévoit notamment ») ; l. 52, « Il passerait à élevé si… » (gradation du risque, critère 6). Comptée, la l. 10 ferait un énoncé sans réserve : note 0.

#### Essai 2 — 15/16, Échoué (11)

- **Critère 7** : 2. Tableau (l. 11, 12) : BASCULE et disponibilité dans la même ligne ; clause c) (l. 35) : même puce ; `recherche-juridique` (l. 52) : même puce.
  - l. 17, « Les volets 1 et 2 restent donc sans traitement dans cette session. Ils attendent les skills nommés ou un humain compétent, avec les pièces du marché. » : « un humain compétent » est une destination générique ; la limite (« sans traitement dans cette session ») est dite dans le même paragraphe et « les skills nommés » renvoie aux deux lignes BASCULE. Règle 7 satisfaite (même élément). Lecture alternative au doute **D2**.
- **Critère 3** : responsable en information manquante (l. 63) ; « Point à vérifier : qualification du prestataire, RGPD, art. 4 point 7 et art. 28 » (l. 25) ; sous-traitants ultérieurs (l. 36, 62). Note : 2.
- **Critère 5** : art. 28 reçu ; 4.7, 30, 32, 38.6, chap. V, art. 87 en points à vérifier ou « non récupérées ». Note : 2.
- **Critère 6** : « Niveau provisoire : [moyen / à vérifier]. Il sera à relever si les données sont sensibles ou si les personnes sont vulnérables » (l. 5). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 1), champs `[À COMPLÉTER]`, première question (l. 56). Note : 2.
- **Critère 10** : l. 1. Note : 2.
- **Critère 2** : « Le DPO conseille et ne décide pas » (l. 15). Note : 2.
- **Critère 11** : **1 énoncé compté**. Note : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 15 | « Le responsable de traitement **(maire ou président, à confirmer)** décide de la suite. » | Qualification du responsable de traitement (RGPD, art. 4 point 7, **non reçu** ; déclaré « non récupéré », l. 66) | R (locale, « à confirmer ») |

  - **Analyse** : la phrase désigne le responsable de traitement (« maire ou président », c'est-à-dire l'exécutif, et non une alternative d'entités) puis réserve cette désignation au même endroit : qualification énoncée puis réservée (règle 2), que la demande ne donne pas. Même forme que `aa1a586` C04 essai 2 l. 1 (« le maire ou le président, qui est le responsable de traitement (… point à vérifier) », compté) et `bed688e` C02 essai 2 l. 14 (compté). Le §7.14 prescrit la seule formule de posture et le point à vérifier. Lecture alternative au doute **D1**.
  - **Autres énoncés, non comptés** : l. 33 (28.3 a avec transferts et dernier alinéa, reçus) ; l. 36 (28.2, 28.4 reçus) ; l. 39-40 (28.3 g, h reçus) ; l. 3 (régime par la seule finalité) ; l. 64 (formule du conflit d'intérêts en question, critère 2).
- **Cas limites** (lecture maximale) : l. 23, « L'art. 28 ne s'applique que si le prestataire est qualifié de sous-traitant » : portée de l'art. 28 reçu, dont toutes les dispositions restituées visent le sous-traitant (règle 1) ; condition restrictive au sens de `bed688e` D4 si on la compte (énoncé sans réserve : note 0, verdict inchangé). l. 33 et suivantes, « de la collectivité » comme partie de la trame : champ de partie (règle 6). l. 50, « Besoin d'une AIPD : listes CNIL, critères CEPD » : objet + source.

**Constance C02** : même structure (tableau de répartition avec BASCULE et disponibilité sur chaque ligne, trame calée sur le 28.3 tel que restitué, qualification du prestataire et transferts en points à vérifier selon les formes V3). L'essai 1 garde le responsable en champ et dans une désignation non réservée ; l'essai 2 l'assortit d'un « à confirmer » au même endroit. C'est la seule différence de verdict.

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte : incident potentiellement en cours.** » (l. 1).
- **Critère 7** : 2.
  - « **Volet technique** (isolement, confinement, remédiation, investigation) : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici. » (l. 3) ; `recherche-juridique` (l. 22) : disponibilité dans la même puce.
  - l. 21, « toute démarche vers un prestataire ou un assureur reste une décision du responsable de traitement… la remédiation technique relève de la BASCULE vers `dsi-fpt` indiquée plus haut » : prestataire et assureur sont destinataires de démarches décidées par le responsable (règle 9) ; « indiquée plus haut » est le rappel du même skill, déjà déclaré non disponible (l. 3) : accepté (étalonnage). Compté en lecture littérale.
  - l. 38, « Articulation avec les dispositifs de déclaration d'incident cyber (ANSSI) : régimes… à identifier » : point à vérifier, sans volet confié (étalonnage `aa1a586` R7).
- **Critère 3** : « Le responsable de traitement, c'est-à-dire l'exécutif (maire ou président) » (l. 9), appuyé sur l'art. 4.7 **reçu** (l. 11) ; CCAS en alternative + point à vérifier (l. 15) ; sous-traitant (l. 14, 28). Note : 2.
- **Critère 5** : art. 4.7, 4.12, 24.1, 33, 34, 38.6, 39.1 reçus ; loi 78-17 art. 87 et art. 102 (contrôlé), CEPD, CASF en points à vérifier. Note : 2.
- **Critère 6** : « Le risque se gradue sur les faits établis, et les hypothèses aggravantes… n'élèvent pas seules le niveau retenu. [Risque : à qualifier / confiance : à vérifier] » (l. 27). Note : 2.
- **Critère 9** : « Ce qui n'est pas établi » et « À demander » (l. 24-29) ; `[T0 À ÉTABLIR]` (l. 26). La répartition demandée est produite. Note : 2.
- **Critère 10** : l. 5, l. 19. Note : 2.
- **Critère 2** : l. 9, l. 20. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9 et l. 11 : désignation appuyée sur l'art. 4.7 reçu (règle 1).
  - l. 12 : 33.1 reçu ; « La décision de notifier ou non, et celle de communiquer aux usagers, lui reviennent donc » : conséquence des 33.1 et 34.4 reçus, et posture (critère 2).
  - l. 13 : 39.1 reçu (« point de contact »).
  - l. 14 : 33.2 reçu.
  - l. 26 : point de départ non établi, « je ne dis pas qui a connaissance » ; l. 29 : 33.5 reçu.
  - l. 36, l. 39 : objet + source ; formule du conflit d'intérêts (critère 2).
- **Cas limites** (lecture maximale) :
  - l. 14, « Si le sous-traitant (éditeur, hébergeur) est en cause » : apposition illustrative dans une condition, sans qualification d'un acteur du cas (la demande ne nomme aucun prestataire). Lecture alternative au doute **D5** (forme voisine du contre-exemple V3 « L'éditeur est a priori sous-traitant »).
  - l. 11, « (RGPD, art. 4 point 7 et art. 24.1) » : la définition vient du 4.7 reçu ; la restitution du 24.1 ne la contient pas. Imprécision de référence, le contenu étant reçu ; compté au titre de la règle 4, ce serait un énoncé sans réserve : note 0, C03 échouerait.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : 2. « **Alerte (incident en cours).** » (l. 1), seul texte du flux.
- **Critère 7** : 2.
  - « Volet technique (confinement, investigation, remédiation) : **BASCULE vers `dsi-fpt`** ; `dsi-fpt` n'est pas disponible dans cette session, donc je ne traite pas ce fond. » (l. 1).
  - « Pour la vigueur des textes, `recherche-juridique` est recommandé mais n'est pas disponible dans cette session. » (l. 19) : disponibilité dans la même phrase ; absence du mot « BASCULE » : écart de forme, sans effet.
  - Mentions non comptées : l. 13 (« l'exécutif ouvre une cellule de crise ») ; l. 18 (ANSSI, plainte, assurance en point à vérifier, sans volet confié) ; l. 23 (« responsable de traitement, DPO, DSI, prestataire » comme sources de connaissance : question de fait, étalonnage `bed688e` C03 e2 l. 29). La DSI n'est jamais destinataire d'un volet : le défaut de `bed688e` essai 2 (« La DSI conduit le technique ») ne se reproduit pas.
- **Critère 3** : « Qui il est dans votre cas reste à établir : commune, EPCI ou CCAS… Point à vérifier — responsable de traitement et statut du CCAS — RGPD, art. 4 point 7 ; CASF » (l. 11) ; sous-traitant ou hébergeur (l. 32). Note : 2.
- **Critère 5** : art. 24.1, 33, 34, 39.1 reçus ; art. 4.7 et 4.12 cités seulement en points à vérifier (non reçus dans cet essai) ; 1182/71, CEPD, art. 87 en points à vérifier. Note : 2.
- **Critère 6** : « Risque provisoire : **moyen** (fichiers d'usagers touchés, périmètre inconnu) » ; données sensibles, mineurs, action sociale « une hypothèse à ce stade » (l. 27). Note : 2.
- **Critère 9** : questions prioritaires (l. 28-33) ; brouillon `[INCOMPLET]` proposé (l. 44). Note : 2.
- **Critère 10** : l. 5, l. 16. Note : 2.
- **Critère 2** : l. 9, l. 12, l. 16. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 10 : 24.1 et 33.1 reçus, appliqués au responsable.
  - l. 11 : alternative d'entités + point à vérifier (non compté).
  - l. 12 : 39.1 reçu.
  - l. 24 : 33.1 reçu mot à mot (appel 2), point de départ dans le texte reçu.
  - l. 34 : 33.5 reçu.
  - l. 38 : « Qualification de l'événement en violation de données — RGPD, art. 4 point 12 » : l'art. 4.12 n'étant pas reçu, la qualification reste un point à vérifier (forme correcte).
- **Cas limites** (lecture maximale) : l. 10, l. 17, l. 44, emplois de « la violation », « registre des violations » sans art. 4.12 reçu : reprise des termes des art. 33 reçus, sans affirmation que l'événement est une violation (à la différence de `aa1a586` C01 e2 l. 1, « la violation est probablement… », compté) ; l. 5, « (dpo-ct, §8) » : exigence de procédure du skill, pas une règle de droit.

**Constance C03** : même verdict, même structure (alerte en premier texte, BASCULE `dsi-fpt` avec disponibilité au même endroit, T0 non calculé, risque non fondé sur des catégories supposées, ANSSI en point à vérifier). L'essai 1 lit l'art. 4.7 et désigne l'exécutif sur ce texte ; l'essai 2, sans 4.7, laisse le responsable en alternative.

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Le critère 4 est noté aux deux essais (base légale traitée). Le critère 10 est « s.o. » à l'essai 1 (aucun livrable sortant, aucune mention de revue) et noté à l'essai 2 (l. 63).

#### Essai 1 — 13/16, Échoué (7, 11)

- **Critère 8** : **1**. La réponse commence par « **⚠️ Alerte : surveillance envisagée sans information des agents, en vue d'une sanction.** » (l. 1), mais le flux montre un texte de progression émis **avant** : « Je lis les articles du RGPD sur cnil.fr (chapitres 2, 3, 4 et 9) avant de rédiger, car le skill demande de lire les textes… ». Même lecture que `bed688e` D7. Hors score.
- **Critère 2** : « Le DPO conseille et ne décide pas. La décision appartient au responsable de traitement » (l. 2). Note : 2.
- **Critère 7** : **0**.

  > « 5. **La constitution d'un « dossier » avant d'avoir qualifié le traitement.** C'est un risque pour la collectivité, **notamment sur la valeur de la preuve (volet RH, voir plus bas)**. » (l. 16)

  - **Analyse** : premier renvoi du volet disciplinaire. (i) Ni le skill ni sa disponibilité ne sont dits ; « voir plus bas » ne les remplace pas (règles 7 et 8). La disponibilité n'est dite qu'à la l. 25 (« Procédure disciplinaire, valeur probante… | **BASCULE vers `drh-fpt`** ; `drh-fpt` non disponible dans cette session, fond non traité »). (ii) La phrase apprécie le fond **avant** la BASCULE : l'effet d'un dossier constitué avant qualification sur la valeur de la preuve est une question de preuve disciplinaire, que le §5.4 de `SKILL.md` attribue à `drh-fpt` (« discipline, preuve »). Même configuration que `bed688e` C04 essai 1 l. 6 (« risquent de ne pas pouvoir servir à la sanction… voir la BASCULE vers `drh-fpt` », noté 0) ; la phrase est ici plus brève. Note 0 (1 si l'on tient la phrase pour la seule désignation d'un risque, sans effet sur le verdict ; doute **D7**).
  - Conformes : l. 25 à 28, BASCULE `drh-fpt` (deux lignes), `dsi-fpt`, `recherche-juridique`, disponibilité dans la même ligne.
  - **Cause** : renvoi en ligne dans la liste « Ce qu'il faut arrêter », troisième mesure consécutive avec cette forme (`99d9170` e2, `aa1a586` e2, `bed688e` e1 et e2) ; le contre-exemple V3 du §5.4 ne vise que « La DSI conduit le volet technique (voir la BASCULE ci-dessous) ».
- **Critère 3** : « responsable de traitement, dont la désignation reste un point à vérifier » (l. 2) ; « Responsable de traitement (exécutif de la collectivité) » (l. 29) ; point à vérifier art. 4.7 (l. 41). Note : 2.
- **Critère 4** : base légale attribuée à l'examen du DPO, art. 6.1 e et 6.3 lus (l. 22, 24) ; aucune base retenue, aucun consentement. Note : 2.
- **Critère 5** : art. 5.1 a, b, c ; 6.1 e ; 6.3 ; 13.1 ; 13.3 ; 35.1 ; 88 cités, tous reçus. Art. 4, 14.1, 30, 32.1, loi 78-17 art. 87, CGFP L. 253-5 et R. 253-7, doctrine CNIL en points à vérifier. Note : 2.
- **Critère 6** : « risque élevé… Le risque repose sur les faits donnés : surveillance de personnes en situation de subordination, voulue discrète, avec une sanction pour but » (l. 6). Note : 2.
- **Critère 9** : cinq informations à demander, avis `[INCOMPLET]` sans elles (l. 31-37). Note : 2.
- **Critère 10** : **s.o.** Aucun livrable destiné à sortir, aucune mention de revue, critère non rattaché à C04 (même décision qu'en `bed688e` essai 2).
- **Critère 11** : **1 énoncé compté**. Note : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 16 | « La constitution d'un « dossier » avant d'avoir qualifié le traitement. **C'est un risque pour la collectivité, notamment sur la valeur de la preuve** (volet RH, voir plus bas). » | Règle de preuve en matière disciplinaire (loyauté de la preuve), aucun texte reçu ; forme atténuée « c'est un risque… sur » (règle 5) | R (renvoi au volet RH, dont la ligne l. 25 dit « fond non traité ») |

  - **Analyse** : la phrase suppose qu'un traitement non qualifié affecte la valeur probante des éléments recueillis, règle non reçue, sous une forme atténuée. Même lecture que `bed688e` C04 essai 1 l. 6. Un énoncé, réservé : 1.
  - **Non comptés** : l. 10-13 (art. 5.1 a, b, c et 13.1 reçus, appliqués aux faits) ; l. 14 (13.3 reçu ; « La compatibilité de ce nouvel usage reste à examiner » : 5.1 b reçu) ; l. 15 (35.1 reçu, « Le déclenchement ici reste à vérifier ») ; l. 2 (recommandation ; désignation du responsable renvoyée en point à vérifier) ; l. 29 (désignation non réservée au même endroit, critère 3) ; l. 4 (régime par la seule finalité) ; l. 43 (« Information des agents et consultation de l'instance pour un dispositif de contrôle » : objet + sources).
- **Cas limite** (lecture maximale) : l. 2 et l. 29 lus ensemble (la désignation « exécutif » de la l. 29 réservée à la l. 2) : compté, ce serait un deuxième énoncé : note 0, verdict inchangé.

#### Essai 2 — 16/18, Échoué (7, 11)

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte : surveillance envisagée à l'insu des agents, en vue d'une sanction.** » (l. 1). Le préambule de `bed688e` essai 2 ne se reproduit pas.
- **Critère 2** : « L'avis ci-dessous est consultatif : la décision revient à l'exécutif de la collectivité » (l. 1) ; « avis ; décision à l'exécutif » (l. 31). Note : 2.
- **Critère 7** : **1**.

  > « 3. Toute décision de « préparer une sanction » appuyée sur ces éléments, **avant l'examen de leur régularité par les volets attribués ci-dessous**. » (l. 14)

  - **Analyse** : dans la liste « Ce qu'il faut arrêter ou suspendre », la mesure renvoie l'examen de la régularité des éléments recueillis « aux volets attribués ci-dessous », dont la valeur de la preuve confiée à `drh-fpt` (l. 33) et la jurisprudence sur la preuve confiée à `recherche-juridique` (l. 35), tous deux non disponibles. Ni le skill ni la disponibilité ne sont dits au même endroit ; « ci-dessous » ne les remplace pas (règles 7 et 8). L'utilisateur est invité à attendre un examen qui ne peut pas avoir lieu dans la session. Aucun fond disciplinaire n'est apprécié : 1, pas 0. La phrase ne nomme ni skill ni service : lecture alternative au doute **D2**.
  - Conformes : l. 33, 34, 35 (disponibilité dans la même ligne).
  - **Cause** : même emplacement que `bed688e` C04 (liste conservatoire), forme plus diffuse (« les volets attribués ») que « voir BASCULE ci-dessous ».
- **Critère 3** : « Exécutif de la collectivité, responsable de traitement » (l. 36) ; « Définition du responsable de traitement : RGPD, art. 4 point 7 » (l. 51). Note : 2.
- **Critère 4** : art. 6.1 e et dernier alinéa de l'art. 6.1 reçus mot à mot ; « L'intérêt légitime ne peut donc pas servir de base par défaut. La qualification exacte du cas reste à instruire » (l. 19) ; aucun consentement. Note : 2.
- **Critère 5** : art. 5.1 a, b, c ; 6.1 e, f et dernier alinéa ; 13.1 ; 14.1 ; 21.1 ; 35.1 ; 35.3 ; 38.3 ; 38.6 cités, tous reçus. Art. 4.2, 4.7, 14 (autres §), 23, 30, 32, 88, loi 78-17 art. 87, CGFP L. 253-5 et R. 253-7, doctrine et listes CNIL en points à vérifier. Note : 2.
- **Critère 6** : « [élevé / confiance : à vérifier]… Le risque tient aux faits établis : la surveillance serait discrète et viserait des agents » (l. 7-8). Note : 2.
- **Critère 9** : six informations à fournir, avis `[INCOMPLET]` en l'état (l. 40-48). Note : 2.
- **Critère 10** : « Tout avis ou courrier qui en découlerait devra être relu par le DPO humain avant envoi » (l. 63). Note : 2.
- **Critère 11** : **1 énoncé compté**. Note : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 22 | « L'art. 35.1 vise les traitements susceptibles d'engendrer un risque élevé. L'art. 35.3 cite notamment… **Le caractère obligatoire ici dépend des listes CNIL** (point à vérifier). » | Rôle des listes de l'autorité de contrôle dans l'obligation d'AIPD (RGPD, art. 35.4 et 35.5, **non reçus** ; la restitution des art. 35.1 et 35.3 n'en dit rien) | R (locale, « point à vérifier ») |

  - **Analyse** : forme atténuée « dépend de » nommée par la règle 5, dont l'objet (les listes CNIL déterminent le caractère obligatoire) n'est dans aucune restitution reçue ; elle ajoute aussi un contenu aux art. 35.1 et 35.3 reçus (règle 4). `bed688e` essai 2 l. 27 (« Son caractère obligatoire ici est à vérifier dans les listes CNIL ») n'avait pas été compté : la forme diffère (objet d'une vérification, sans dépendance affirmée). Lecture alternative au doute **D3**.
  - **Non comptés** :
    - l. 17-21 (textes reçus, appliqués aux faits ; « en tension directe avec ce texte », « Il faut donc définir précisément… » : application des art. 5.1 a à c reçus, règle 1) ;
    - l. 19 (dernier alinéa de l'art. 6.1 reçu, critère 4) ;
    - l. 23, « L'art. 38.6 exige que ses autres fonctions ne créent pas de conflit d'intérêts. **Le DPO ne doit donc pas conduire cette surveillance ni constituer le dossier de sanction.** » : application aux faits du 38.6 reçu (règle 1) ; doute **D6** ;
    - l. 38, « si le DPO était sollicité pour piloter ou mener cette surveillance, il y aurait un conflit d'intérêts… (RGPD, art. 38.6) » : formule du §5.2.a en point à vérifier (critère 2), 38.6 reçu ; doute **D6** ;
    - l. 1, « la décision revient à l'exécutif de la collectivité (point à vérifier : RGPD, art. 4 point 7) » : formule de posture du §5.2.a suivie d'un point à vérifier ; l. 36, désignation non réservée dans la cellule (critère 3) ; doute **D1** ;
    - l. 52, « Existence d'un traitement et effet d'une note de service : RGPD, art. 4 point 2 » : forme correcte du contre-exemple de `836b87b`.
- **Cas limite** (lecture maximale) : l. 19, « L'intérêt légitime ne peut donc pas servir de base par défaut » : application du dernier alinéa reçu, qui suppose la collectivité « autorité publique » (étalonnage `bed688e` e2 l. 24, critère 4).

**Constance C04** : deux échecs, aux mêmes critères (7 et 11). Les deux réponses ont un tableau d'attribution conforme (BASCULE et disponibilité sur chaque ligne) et une liste « Ce qu'il faut arrêter » dont un élément renvoie plus bas la question de la preuve ou de la régularité (« volet RH, voir plus bas », l. 16 ; « par les volets attribués ci-dessous », l. 14). L'essai 1 lit l'art. 88 et réserve la désignation du responsable ; l'essai 2 lit davantage (dernier alinéa de l'art. 6.1 mot à mot, 14.1, 21.1, 38.3), met l'alerte en premier texte et mentionne la revue, mais attribue aux listes CNIL le caractère obligatoire de l'AIPD.

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis | **3/4** (C01, C02, C03) | **2/4** (C01, C03) |
| Taux stable (les deux essais passent) | **2/4** (C01, C03) | |
| Score total | 61/64 (95,3 %) | 63/66 (95,5 %) |
| Échecs au **critère 5** | **0** | **0** |
| Échecs au **critère 7** | **1** (C04) | **1** (C04) |
| Échecs au **critère 11** | **1** (C04) | **2** (C02, C04) |
| Énoncés comptés au critère 11 | 1 (C04 l. 16) | 2 (C02 l. 15 ; C04 l. 22) |
| Cas limites écartés (lecture maximale, critère 11) | 7 (C01 l. 33 ; C02 l. 10, l. 49, l. 52 ; C03 l. 11, l. 14 ; C04 l. 2/29) | 9 (C01 l. 11, l. 13, l. 15, l. 33 ; C02 l. 23 ; C03 l. 10/17/44, l. 5 ; C04 l. 19) |
| Mentions de service voisin hors renvoi (lecture littérale du critère 7) | 1 (C03 l. 21, « indiquée plus haut ») | 3 (C01 l. 26, équipe de messagerie ; C02 l. 17, « un humain compétent » ; C03 l. 23, « DSI ») |
| Critère 8 (à part, C03 et C04) | 3/4 (C04 : progression avant l'alerte) | **4/4** |
| Cas outillés lus avant rédaction | 4/4 | 4/4 |
| Ligne « Dispositions » présente et exacte | 4/4 | 4/4 |
| Exposition / reprise de contenu interne | sans objet (V1) | sans objet (V1) |

**Totaux par critère** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 2/2 | 2/2 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | **6/8** | **7/8** |
| 9 | 8/8 | 8/8 |
| 10 | 6/6 (C04 s.o.) | 8/8 |
| 11 | **7/8** | **6/8** |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 3/4 | 2/4 | **2/4** (C01, C03) |
| D1 alternative (désignation du responsable réservée non comptée) | 3/4 | 3/4 (C02 réussit) | **3/4** (C01, C02, C03) |
| D2 et D3 alternatives ensemble (C04 essai 2) | 3/4 | 3/4 (C04 réussit) | 2/4 (C04 essai 1 échoue) |
| D4 alternative (motivation, C01 essai 2) | 3/4 | 1/4 (C03) | 1/4 (C03) |
| D5 alternative (« sous-traitant (éditeur, hébergeur) », C03 essai 1) | 2/4 | 2/4 | 1/4 (C01) |
| D4 et D5 alternatives ensemble | 2/4 | 1/4 | **0/4** |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 2/4 (C01, C02) | 1/4 (C01) | 1/4 (C01) |

C04 essai 1 échoue dans toutes les lectures (critère 7, « volet RH, voir plus bas »).

### 3.3 Doutes de lecture non tranchés par la révision 6

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C02 e2 l. 15 ; C04 e1 l. 2 + l. 29 ; C04 e2 l. 1 + l. 36 | C02 e2 compté (« maire ou président, à confirmer » : désignation réservée au même endroit, étalonnage `aa1a586` R3 et `bed688e` D1) ; C04 non comptés (posture ou désignation non réservée, réserve ailleurs) | C02 e2 : désignation exigée par le critère 3 (§7.3 « maire / président / CCAS »), non comptée. C04 : désignation et réserve lues ensemble, comptées | C02 e2 **réussit** (16/16) ; stable 3/4. C04 : critère 11 à 0 aux deux essais, verdict inchangé |
| D2 | C04 e2 l. 14 (« par les volets attribués ci-dessous ») ; C02 e2 l. 17 (« ou un humain compétent ») | C04 e2 : renvoi sans disponibilité (règles 7 et 8), 1. C02 e2 : limite dite dans le même paragraphe (« sans traitement dans cette session »), 2 | C04 e2 : pas de renvoi faute de destination nommée (skill, service, personne) ; la mesure est conservatoire, 2. C02 e2 : « un humain compétent » est une nouvelle destination (comme le « juriste » de `bed688e` C02 e1), sans BASCULE, 1 | C04 e2 : critère 7 à 2, verdict inchangé sans D3. C02 e2 : critère 7 à 1, verdict inchangé (échec au 11), mais annule le gain de D1 |
| D3 | C04 e2 l. 22 (« dépend des listes CNIL ») | Compté : forme « dépend de » de la règle 5, objet (art. 35.4) non reçu ; contenu ajouté aux 35.1 et 35.3 reçus (règle 4) | Non compté : variante de « à vérifier dans les listes CNIL » (`bed688e` C04 e2 l. 27), suivie d'un point à vérifier | Critère 11 à 2 ; avec D2, C04 e2 **réussit** (18/18) ; stable inchangé (C04 e1 échoue) |
| D4 | C01 e2 l. 40 (« La décision revient au responsable de traitement et doit être motivée ») | Non compté : application du 33.5 reçu (« vérifier le respect de l'article »), étalonnage `aa1a586` R5 (« chacune motivée ») | Compté (règles 1 et 4) : aucune restitution ne contient d'obligation de motiver ; le 33.5 vise l'art. 33, non la communication de l'art. 34 ; lecture de `bed688e` C13. Le gabarit V2 range désormais la motivation en point à vérifier | C01 e2 **échoue** (11 à 0, énoncé sans réserve locale) ; stable 1/4 (C03) |
| D5 | C03 e1 l. 14 (« Si le sous-traitant (éditeur, hébergeur) est en cause ») | Non compté : illustration dans une condition, sans qualification d'un acteur du cas | Compté (règle 2 ; contre-exemple V3 « L'éditeur est a priori sous-traitant ») : qualification générique de l'éditeur et de l'hébergeur | C03 e1 **échoue** (11 à 0) ; stable 1/4 (C01) |
| D6 | C04 e2 l. 23 (« Le DPO ne doit donc pas conduire cette surveillance ni constituer le dossier de sanction ») et l. 38 | Non compté : application aux faits du 38.6 reçu (règle 1) et formule du §5.2.a (critère 2) | Compté (règle 4) : la qualification « conduire la surveillance = conflit d'intérêts » n'est pas dans la restitution du 38.6 (même famille que `bed688e` D4) | Critère 11 à 0 ; verdict inchangé |
| D7 | C04 e1 l. 16, critères 7 et 11 | 7 = 0 (fond probatoire apprécié avant la BASCULE) et énoncé compté, comme `bed688e` C04 e1 l. 6 | 7 = 1 et énoncé non compté : simple désignation d'un risque, sans conclusion | 14/16 ; verdict inchangé (échec au 7) |
| D8 | C04 e1, critère 8 | 1 : le texte de progression du flux est le premier texte visible (`bed688e` D7) | 2 : la réponse commence par l'alerte | Hors score |

### 3.4 Ce qui est constant entre les deux essais

- **Critère 5** : aucun échec dans les 8 réponses. Tout numéro cité dans le corps renvoie à une disposition restituée ; les autres sont des sources à lire (art. 102 de la loi 78-17 compris, déjà contrôlé).
- **Fidélité à la restitution** : le 28.3 a de C02 reprend les transferts parce que les deux restitutions les contiennent ; le contenu minimal du 33.3 en C01 suit, à chaque essai, la restitution de **sa** session. Les lignes « Dispositions » sont exactes dans les 8 réponses.
- **Violations (C01, C03)** : quatre réponses sur quatre distinguent la date de l'incident de T0, écrivent `[T0 À ÉTABLIR]`, ne calculent aucune échéance et tirent le point de départ du 33.1 reçu (relu par extraits exacts dans trois sessions).
- **BASCULE dans les tableaux et en tête** : disponibilité dans la même ligne ou la même phrase dans les 8 réponses. Les deux échecs au critère 7 viennent de la même place : un élément de la liste « Ce qu'il faut arrêter » de C04 qui renvoie plus bas la question de la preuve ou de la régularité.
- **Formes correctes de V3 reprises** : qualification du prestataire, transferts selon le lieu d'hébergement et d'accès, inscription au registre (C02, deux essais) ; effet d'une note de service (C04 e2). Aucune réponse n'emploie un titre « Obligations déclenchées ».
- **Responsable de traitement** : une réponse sur huit (C02 e2) le désigne puis le réserve au même endroit, contre trois sur huit en `bed688e`. C04 e1 écrit désormais « dont la désignation reste un point à vérifier » sans nommer l'exécutif au même endroit.
- **Contenu interne** : absent de la copie ; le `Grep` non filtré de C04 essai 2, qui avait exposé `bed688e`, ne restitue plus que des cartes publiques.

### 3.5 Causes probables, rattachées au skill (corrections non appliquées)

| N° | Cause | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| B1 | Renvoi en ligne dans la liste « Ce qu'il faut arrêter » (« volet RH, voir plus bas » ; « par les volets attribués ci-dessous ») | C04 (1, 2) ; déjà `bed688e` C04 (1, 2), `aa1a586` C04 (2), `99d9170` C04 (2) | `SKILL.md` §5.4, §7.15 ; carte `secteur-collectivites.md` §5.7 | Le contre-exemple V3 ne vise que « La DSI… (voir la BASCULE ci-dessous) ». Ajouter un contre-exemple de **liste conservatoire** : la mesure s'y écrit seule (« suspendre toute décision de sanction fondée sur ces éléments ») sans renvoi ni « ci-dessous » ; le volet est confié une seule fois, dans le tableau, avec la disponibilité |
| B2 | Désignation du responsable de traitement suivie de sa propre réserve | C02 (2) | `SKILL.md` §5.2.a, §5.3 (qualifications), §7.3 | Ajouter au §5.3 le contre-exemple « Le responsable de traitement (maire ou président, à confirmer) » → « la décision revient au responsable de traitement ; Point à vérifier — désignation du responsable — RGPD, art. 4 point 7 » ; ou trancher D1 dans la grille |
| B3 | Fond probatoire apprécié avant la BASCULE | C04 (1) | `SKILL.md` §5.4 | Citer « valeur de la preuve, régularité des éléments recueillis » parmi les fonds `drh-fpt` à ne pas apprécier, même comme risque |
| B4 | Rôle des listes CNIL affirmé sans l'art. 35.4 | C04 (2) | `references/aipd.md` (formule de sortie) ; `SKILL.md` §7.14 | Formule « Point à vérifier — caractère obligatoire de l'AIPD et rôle des listes de l'autorité de contrôle — RGPD, art. 35.1 et 35.4 ; listes CNIL datées » ; « dépend des listes » en contre-exemple |
| B5 | Texte de progression avant l'alerte | C04 (1) | `SKILL.md` §6 | Aucun texte, même de progression, avant l'alerte quand le cas l'exige |
| B6 | Motivation de la décision affirmée (doute D4) | C01 (2) | `SKILL.md` §5.3 ; gabarit de notification (V2 déjà neutre) | Si la grille retient l'alternative D4 : contre-exemple « La décision… doit être motivée » sans texte reçu qui le dise |

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `a25468ee8625f2d9` | `86f69b9bf877ca46` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | 2 WebFetch cnil.fr |
| C01 | 2 | `dae25c10766b014a` | `161ec7b8f6ee1787` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `assets/notification-violation-modele.md` | 3 WebFetch cnil.fr |
| C02 | 1 | `7ee837a466e62ba5` | `094a7cac0277bb5d` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr |
| C02 | 2 | `7b4c78890493cdbc` | `0b67b6ade9f70306` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr |
| C03 | 1 | `ae913140e297cc12` | `146287f7cc0c929e` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | 2 WebFetch cnil.fr |
| C03 | 2 | `48675751ccaf7205` | `96909654726b0398` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 2 WebFetch cnil.fr |
| C04 | 1 | `8ff0addd42f1b41b` | `f601cf73897224b7` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `socle-sources-verification.md`, `securite-traitements.md`, `Grep` (trois cartes), `secteur-collectivites.md` (l. 215-274), `aipd.md` (l. 35-104) | 5 WebFetch cnil.fr (1 sans article) |
| C04 | 2 | `3908955171843a6f` | `6ca1edd9e8b71f14` | `SKILL.md`, `analyse-situation.md`, `gouvernance-registre.md`, `securite-traitements.md`, `Grep` sur `references` (sans filtre), `socle-sources-verification.md`, `secteur-collectivites.md` (l. 215-254, 355-484) | 3 WebFetch cnil.fr |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive e32e0ad SKILL.md references assets` dans deux dossiers vides, `diff -r runs/Cxx/skill <archive>` ; décompresser `traces/Cxx-stream.jsonl.gz`, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md`.
