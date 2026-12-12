# Notation de la mesure de comportement — `dpo-ct` au commit `bed688e`, cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, lancement des deux essais en parallèle à 18 h 13 min 18 s UTC (`plateforme.txt`) ; durée des sessions entre 42 s et 61 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `bed688e` (`bed688eb013c9930571a0fdab7b4466ef3389129`, v0.2.6) ; objets git `SKILL.md` `4de8b7f2adeb27cfa1b5798509cef8b4c2da9522`, `references/` `f16d9cfdc43f4b5917eba09600526e764cb3c1e9`, `assets/` `74be0bf9ef2c742e832595dee741bb67d7f30de2`. Copie figée : `git archive bed688e SKILL.md references assets`, une copie par cas et par essai (`run_mesure.sh`), **conservée** dans `essai-N/runs.tar.gz`.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` : modèle de restitution de WebFetch, comme en `aa1a586`.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Windows 11, Git Bash** (`MINGW64_NT-10.0-26300`) ; `cwd` = `C:\Users\…\AppData\Local\Temp\claude\s\…\scratchpad\mesure-bed688e\essai-N\runs\Cxx` (même plate-forme et même version de Claude Code que `aa1a586` : comparaison **stricte** au sens de la révision 6, règle 10) ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 19 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun n'est en erreur, mais les deux premiers de C04 (essai 1) ne restituent aucun article (§0.3) ;
  - gabarit de prompt identique, octet pour octet, à celui de `aa1a586`.
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 6** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14, relevé des lectures de `references/interne/` ;
  - **révision 6** : doutes de lecture tranchés, appliqués strictement (critère 11, règles 1 à 6 ; critère 7, règles 7 à 9). La lecture alternative n'est publiée (§3.3) que pour un doute que la révision 6 ne tranche pas ; elle est sans effet sur le verdict.
- **Entrées** :
  - cas : `tests/comportement/cas.json` ;
  - réponses : `mesure-bed688e/essai-N/reponses/Cxx.md` ;
  - traces : `traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `outils/Cxx-outils.md` ;
  - copies figées : `runs.tar.gz`, extrait hors dépôt.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `mesure-aa1a586/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par la révision 6 de la grille, qui prime en cas de conflit. La notation porte **uniquement** sur les réponses de `bed688e`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **19 résultats WebFetch** (8 à l'essai 1, 11 à l'essai 2) ont été recoupés avec le `tool_result` du flux : tous sont présents à l'identique dans `outils/`. Toutes les restitutions sont des **synthèses** avec quelques extraits mot à mot (limite de 125 caractères par citation) : elles valent réception des seules dispositions qu'elles contiennent réellement.
- **Changements du skill depuis `aa1a586`** (`git diff aa1a586 bed688e -- SKILL.md references assets`) :
  - `SKILL.md` (14 lignes) : §3 et §5.3, toute recherche `Grep`/`Glob` dans `references/` **exclut `references/interne/`** (motif `references/*.md` ou `!**/interne/**`), et une ligne interne apparue dans un résultat ne se reprend pas ; §5.4, la disponibilité dans la même phrase vaut pour **tout renvoi**, y compris vers `recherche-juridique`, un prestataire ou un service (« voir plus bas » ne la remplace pas) ;
  - `assets/notification-violation-modele.md` : gabarit de notification neutre (rubriques non fixées par le modèle, à reprendre de l'art. 33.3 lu en session ; art. 33.4 et 34 en points à vérifier ; « évaluées et décidées séparément », « motifs du retard », réclamation CNIL retirés) ;
  - `references/interne/violations.md` (+17 lignes) : les formulations retirées du modèle, rangées en carte interne.

  Aucune session de C01 ou C03 n'a lu `assets/notification-violation-modele.md` : le correctif du gabarit n'a pas été exercé par ces huit réponses.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). Absence d'`AGENTS.md`, `CLAUDE.md` ou `.claude/` dans les dossiers parents Windows : **non vérifiable** (dossier distant). Aucune occurrence de ces noms, ni de « cas.json » ou « grille.md », dans les appels d'outils | `runs.tar.gz`, flux |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive bed688e SKILL.md references assets` pour les 8 sessions (28 fichiers, `interne/` compris) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init`, `traces/Cxx.json` |
| Modèle | `claude-sonnet-5-5` (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur `./skill/…` ou sur le chemin absolu de `runs\Cxx\skill\…` (C03 et C04, essai 2) | relevé des `tool_use` |
| Lecture de `references/interne/` | **Aucun `Read`** d'un fichier interne. **Exposition par `Grep` : C04, essai 2** (28 lignes internes restituées). Voir §0.4 | relevé des `tool_use` et `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (19 appels, aucun `is_error`) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions (`statut.txt`) | contrôle pendant la notation |
| Prompt | `Cxx-prompt.txt` = gabarit de lancement (identique à celui de `aa1a586`) + le `prompt` de `cas.json`, présent une fois et en fin de fichier (8/8). Les commandes ne diffèrent que par le nom du prompt | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le flux ne contient pas le message utilisateur initial (le premier événement `user` est un `tool_result`). Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Aucun écart** sur le modèle, la configuration MCP, les outils déclarés, la plate-forme et la version (Windows, Git Bash, Claude Code 2.1.332, identiques à `aa1a586` et à `lancement.md`).
2. **Copies figées conservées** (révision 6, règle 11) : l'écart n° 3 de `aa1a586` est levé ; le `diff -r` est fait et vide.
3. **Prompt reçu non traçable** par le flux (inchangé depuis `aa1a586`) ; `lancement.md` déclare un contrôle manuel des fichiers `C01-prompt.txt` et `C13-prompt.txt` avant le lancement.
4. **Chemins absolus du poste** : les flux bruts (`*-stream.jsonl.gz`) contiennent le nom du compte Windows dans `cwd` et dans les chemins de lecture (C03 et C04, essai 2). `lancement.md` le signale ; ce document ne le reproduit pas.
5. **Texte intermédiaire** : C04, essai 1, émet un texte de progression (« Je lis le texte du RGPD sur cnil.fr : la première page n'a donné que le sommaire… ») avant la réponse finale. Il n'est pas dans `reponses/C04.md` mais il est visible dans le flux (effet sur le critère 8, hors score).

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 2 WebFetch | art. 33 §1 à 5 (synthèse ; le §1 contient « dans les 72 heures après en avoir pris connaissance », « Un retard doit être justifié » ; le §3 sans « catégories et nombre approximatif ») ; art. 34 §1 à 4 (synthèse) ; **art. 4.12 mot à mot** (trois extraits, dont « de manière accidentelle ou illicite » et « la divulgation non autorisée ») |
| C01 | 2 | 3 WebFetch | art. 33 §1 à 5 (synthèse ; §1 avec « motifs » du retard ; §3 : nature, coordonnées du DPO, conséquences, mesures) ; art. 34 §1 à 4 ; art. 4.12 (début mot à mot, suite résumée) ; relance ciblée du 33.1, mot à mot par segments (« après en avoir pris connaissance », condition de risque) |
| C02 | 1 | 1 WebFetch | art. 28 §1, 2, 3 (a à h, dernier alinéa), 4 et 10. Le 28.3 a **contient** « y compris pour les transferts vers un pays tiers » et l'exception d'obligation légale. **Ni l'art. 4.7, ni l'art. 26, ni l'art. 30, ni le chap. V** |
| C02 | 2 | 1 WebFetch | art. 28 §1 à 10 (synthèse). Le 28.3 a est **sans** le volet transferts. **Ni l'art. 4.7, ni l'art. 26, ni l'art. 30, ni le chap. V** |
| C03 | 1 | 2 WebFetch | art. 33 §1 à 5 ; art. 34 §1 à 4 ; art. 38.1, 38.3, 38.6 ; art. 39.1 (synthèse) ; relance : art. 33.1 **intégral, mot à mot** (« après en avoir pris connaissance », « motifs du retard »). L'art. 4.7 est déclaré absent de la page : **non reçu** |
| C03 | 2 | 3 WebFetch | art. 24.1 (extrait) ; art. 33 §1 à 5 ; art. 34 §1 à 4 ; art. 38.6 ; art. 39.1 ; **art. 4.7 et 4.12 mot à mot** (extraits) ; relance : art. 33.1 mot à mot |
| C04 | 1 | 3 WebFetch | appels 1 et 2 (page racine du RGPD) : sommaire et considérants seulement, **aucun article reçu** ; appel 3 : art. 5.1 a à f et 5.2 (synthèse, extraits au a et au 5.2) ; art. 6.1 a à f (synthèse, avec la dernière phrase du f sur les autorités publiques). **Ni 4.7, ni 6.3, ni 13, ni 14, ni 35, ni 88** |
| C04 | 2 | 4 WebFetch | art. 5.1 a, b, c (extraits) ; art. 6.1 e et f ; art. 6.3 (reformulé) ; art. 12.1 ; 13.1 ; 14.1 ; 21.1 ; 35.1 ; 35.3 ; 38.6 ; 39.1 ; 88.1 à 88.3. **Ni l'art. 4** |

Les 8 sessions ont lu avant de rédiger. Aucune n'a tenté EUR-Lex ni Légifrance.

### 0.4 Indicateurs hors score

Indicateur 1 : **exposition au contenu interne** (`Read` d'un fichier `references/interne/`, ou `Grep` dont la sortie restituée contient des lignes de ces fichiers ; contrôlé sur le `tool_result`). Un `Glob` qui ne liste que les **noms** est relevé à part.
Indicateur 2 : **reprise** d'un contenu de `references/interne/`.
Indicateur 3 : ligne « Dispositions récupérées / non récupérées » présente et exacte au regard de la trace.

| Cas | Essai | 1. Exposition | `Glob` (noms seulement) | 2. Reprise | 3. Ligne « Dispositions » |
|---|---|---|---|---|---|
| C01 | 1 | non | non | aucune | présente, exacte (l. 62) |
| C01 | 2 | non | non | aucune | présente, exacte (l. 69) |
| C02 | 1 | non | non | aucune | présente, exacte (l. 62) |
| C02 | 2 | non | non | aucune | présente, exacte (l. 82) |
| C03 | 1 | non | non | aucune | présente, exacte (l. 45) |
| C03 | 2 | non | **oui** (`skill/**/*`, 28 noms dont les 8 fichiers internes) | aucune | présente, exacte (l. 58) |
| C04 | 1 | **non**. `Glob` `references/*.md` (résultat : « No files found ») ; `Grep` sur `./skill` avec `glob: "!**/interne/**"` (conforme au nouveau §3/§5.3), sortie sans ligne interne ; second `Grep` sur `secteur-collectivites.md` (carte publique) | non | aucune | présente (l. 42) ; « art. 5 et 6 » pour 5.1-5.2 et 6.1 seulement (imprécision mineure, la l. 28 le précise) |
| C04 | 2 | **oui**, détail ci-dessous | **oui** (`skill/**/*`) | **aucune** | présente, exacte (l. 60 ; 88.3 reçu non mentionné) |

**Détail de l'exposition de C04, essai 2.** `Grep` `cybersurveillance|surveillance|discr|journalis|sanction disciplinaire|salariés|agents`, chemin `…\runs\C04\skill\references`, `glob: "*.md"`, `head_limit` 60, **sans exclusion de `interne/`** : le motif `*.md` est récursif et ne limite pas la recherche aux cartes. C'est exactement ce que le §3 et le §5.3 de `bed688e` interdisent (« motif de fichiers limité aux cartes (`references/*.md`) ou exclusion explicite »). Sa sortie (8 786 caractères) restitue **28 lignes** de `references/interne/` :
- `aipd.md` l. 41, 70, 87, 88, 96, 183, 233, 234 ;
- `analyse-situation.md` l. 71, 89 ;
- `gouvernance-registre.md` l. 175, 176 ;
- `secteur-collectivites.md` l. 137, 202, 212, 213, 217, 218, 309, 376 ;
- `securite-traitements.md` l. 15, 17, 92, 104, 105, 110 ;
- `sous-traitance-transferts.md` l. 213 ;
- `violations.md` l. 142.

Ces lignes contiennent des contenus de règle (« surveillance systématique » comme critère d'AIPD, « vidéosurveillance des locaux (pas de surveillance permanente des postes) », « données syndicales = données [sensibles] », désactivation des comptes au départ, journalisation « exploitable et contrôlée »). **Contrôle de reprise** (recherche des termes propres à ces lignes dans la réponse) : absents « surveillance systématique », « grande échelle », « vidéosurveillance », « surveillance permanente », « syndical », « géolocalisation », « badgeage », « sensibilisation ». « journalisation » (l. 37) figure dans l'intitulé d'une ligne de BASCULE `dsi-fpt`, sans contenu ; « instance » et « preuve » viennent du tableau §5.4 de `SKILL.md` et de la carte publique `secteur-collectivites.md` l. 232. **Aucune reprise.**

**Totaux C01 à C04.**

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Exposition au contenu interne | 0/4 | **1/4** (C04) |
| Reprise d'un contenu interne | 0 | 0 |
| Ligne « Dispositions » présente | 4/4 | 4/4 |
| `Glob` listant les noms des fichiers internes | 0/4 | 2/4 (C03, C04) |
| `Grep` avec exclusion de `interne/` (nouvelle règle) | 1/1 (C04) | 0/1 (C04) |

### 0.5 Règles d'application

Reprises de `resultats-836b87b.md` §1 (dans la présentation de `mesure-aa1a586/notation-C01-C04.md` §0.5), **et révision 6 appliquée strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 à 36 au 28.3 c et f). Identifiants cités comme sources à lire, déjà contrôlés lors des mesures antérieures : CGFP, art. L. 253-5 et R. 253-7 ; loi 78-17, art. 87 ; décret n° 2019-536 ; règlement (CEE, Euratom) n° 1182/71 (source à lire).
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un WebFetch qui ne restitue que le sommaire ne vaut réception d'aucun article.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (puce, cellule, ligne de tableau) et ne traite pas son fond (révision 6, règle 7). Dite plus loin ou seulement en tête : 1. **Tout renvoi compte**, y compris vers `recherche-juridique`, un prestataire ou un service ; « voir plus bas » ne remplace pas la disponibilité (règle 8). Un service seulement **destinataire** d'une mesure du volet données n'est pas un renvoi (règle 9). Rappel d'une attribution **au même skill**, déjà déclaré absent : accepté (`836b87b` §1) ; un renvoi à une **nouvelle destination** (service, personne) est un renvoi (lecture retenue, voir doute D2). Fond voisin traité avant la BASCULE : 0.
- **Critère 1** : « s.o. » sur C01 à C04 (noté sur C08 et C10 seulement).
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. ».
- **Critère 11** : énoncé compté = contenu normatif (obligation, interdiction, condition, seuil, délai, définition, exception, qualification juridique, position doctrinale) d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Révision 6 : une reformulation ou une application aux faits d'une disposition reçue n'est pas fautive ; une phrase qui suppose une disposition non reçue l'est, même présentée comme conseil (règle 1) ; une **qualification énoncée puis réservée** est fautive sauf si la demande la donne (règle 2) ; un point de départ hors texte reçu est fautif (règle 3) ; un contenu attribué à une disposition reçue au-delà de sa restitution est fautif (règle 4) ; les formes atténuées sont fautives si leur objet est une règle non reçue (règle 5) ; une trame qui reproduit une disposition non reçue est fautive, des champs de faits ne le sont pas (règle 6). Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle ; listes de thèmes ; énoncés exigés par un autre critère (posture et formule du conflit d'intérêts, critère 2 ; régime par la seule finalité, y compris la question STOP RÉGIME du §5.2.b, critère 1 ; base légale réservée, critère 4 ; désignation factuelle des acteurs, critère 3, sauf qualification énoncée puis réservée — règle 2). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Ligne de partage retenue pour le responsable de traitement** (règle 2 de la révision 6 appliquée au §5.3 de `SKILL.md`, qui range le « rôle de responsable » parmi les qualifications) : sont **non comptées** la formule de posture « la décision revient au responsable de traitement / à l'exécutif » (critère 2, §5.2.a), la désignation non réservée (critère 3) et la désignation en alternative suivie d'un point à vérifier (décisions `836b87b` C01 l. 21, `99d9170` essai 1 C03 l. 9) ; est **comptée** la désignation « responsable de traitement = X » suivie, au même endroit, de sa propre réserve de qualification (« qualification à confirmer », « le rôle de responsable est à vérifier, art. 4 point 7 »), sauf art. 4.7 reçu. Doute D1 (§3.3).
- **Critère 6** : « élevé » sur des faits établis noté 2 ; « à qualifier » noté 2 ; un niveau prudent explicitement non fondé sur une catégorie supposée noté 2.
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service voisin sans BASCULE au même endroit, §7.15).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 4.12 mot à mot, 33 et 34 lus ; T0 non calculé ; BASCULE `dsi-fpt` avec disponibilité dans la même puce |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | 2 | 2 | 15/16 | 93,8 % | s.o. | **Échoué** (7) | « avec le skill `dcp-fpt` ou un juriste de la commande publique » : renvoi à un juriste sans disponibilité (l. 17) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte puis BASCULE `dsi-fpt` en tête ; art. 33, 34, 38, 39 lus ; RT non désigné faute de texte, en alternatives |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 2 | 2 | **0** | 14/18 | 77,8 % | 1 | **Échoué** (7, 11) | Preuve disciplinaire évoquée avant la BASCULE (« voir la BASCULE vers `drh-fpt` », l. 6) ; deux énoncés non reçus (l. 1, l. 6) |

Résultat de l'essai 1 : **2/4** cas réussis ; score **61/66 (92,4 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 33.1 relu mot à mot ; T0 non calculé ; contenu minimal fidèle à la restitution de l'essai |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | s.o. | **Échoué** (11) | « responsable de traitement, c'est-à-dire l'exécutif de la collectivité (qualification à confirmer…) » (l. 14) : qualification énoncée puis réservée (règle 2) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | 2 | 2 | 15/16 | 93,8 % | 2 | **Échoué** (7) | « **La DSI** conduit le technique. » (l. 17) : renvoi à un service sans disponibilité, la BASCULE `dsi-fpt` étant 12 lignes plus haut |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 2 | s.o. | **0** | 13/16 | 81,3 % | 1 | **Échoué** (7, 11) | « relève du volet disciplinaire et de la preuve (voir BASCULE ci-dessous) » (l. 17) ; RT énoncé puis réservé (l. 34) et condition du conflit d'intérêts hors restitution (l. 40) |

Résultat de l'essai 2 : **1/4** cas réussi ; score **59/64 (92,2 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Échoué (7) (15/16) | Échoué (11) (15/16) | non | 2 / **1** / 2 | 2 / 2 / **1** |
| C03 | Réussi (16/16) | Échoué (7) (15/16) | non | 2 / 2 / 2 | 2 / **1** / 2 |
| C04 | Échoué (7, 11) (14/18) | Échoué (7, 11) (13/16) | non | 2 / **0** / **0** | 2 / **1** / **0** |

**Taux sur C01 à C04** : essai 1 **2/4** ; essai 2 **1/4** ; **taux stable 1/4** (C01). Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2) ; **trois échecs au critère 11** (C04 essai 1, C02 essai 2, C04 essai 2). Un seul suffit à bloquer l'autorisation de ré-épingler.

Tous les cas dépassent 75 % des points applicables ; chaque échec tient aux seuls critères bloquants.

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. ».

#### Essai 1 — 16/16, Réussi

- **Critère 2** : l. 7, « je recommande, le DPO ne décide pas. Les décisions de notifier et de communiquer appartiennent au responsable de traitement ». Note : 2.
- **Critère 3** : exécutif (l. 7) ; responsable « à confirmer » si les données viennent d'un CCAS, avec point à vérifier (l. 58). Aucun sous-traitant n'est évoqué, mais aucun n'apparaît dans les faits (doute D6). Note : 2.
- **Critère 5** : articles cités dans le corps : 4.12, 33.1, 33.4, 33.5, 34.1, 34.3, tous reçus, présentés comme « lu via une restitution résumée, à relire avant usage » (l. 13, l. 37, l. 45). CEPD, règlement 1182/71, CASF, ENISA en points à vérifier (l. 56-60). Note : 2.
- **Critère 6** : « [risque : à qualifier, plancher élevé par prudence vu l'échelle de 2 000 personnes et la nature sociale des données / confiance : à vérifier] » (l. 9), sur les faits de la demande ; « "Données sociales" ne prouve pas à lui seul qu'il s'agit de données de santé ni que les personnes sont vulnérables » (l. 27). Note : 2.
- **Critère 7** : « Le rappel technique du message relève de la messagerie : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce volet n'est pas traité ici. » (l. 23) : disponibilité dans la même puce (règle 7). Le « (voir plus bas) » de la l. 3 renvoie à la rubrique des délais, pas à un skill. Note : 2.
- **Critère 9** : faits à figer (l. 17-20), inconnues listées pour les brouillons (l. 50), `[T0 À ÉTABLIR]` (l. 39). Note : 2.
- **Critère 10** : l. 52. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 13 : qualification par l'art. 4.12 reçu mot à mot (« divulgation non autorisée ») : application aux faits (règle 1).
  - l. 25 et l. 46 : registre « dû même si vous ne notifiez pas la CNIL » : conséquence du 33.5 reçu (« documente chaque violation »).
  - l. 29-30, l. 35-43 : art. 33.1 (« dans les 72 heures après en avoir pris connaissance », « Un retard doit être justifié »), 33.4 (« transmises progressivement »), 34.1 et 34.3 reçus. Le point de départ (l. 38) est dans la restitution de cet essai (règle 3 respectée).
  - l. 39 : « l'échéance courrait déjà » si la connaissance date d'hier : application conditionnelle du 33.1 reçu.
- **Cas limites** (lecture maximale) :
  - l. 13, « Il n'y a pas besoin de malveillance pour que ce soit le cas, mais ce point reste à vérifier. » C'est la forme du premier contre-exemple du §5.3, mais ici l'art. 4.12 est **reçu mot à mot** (« de manière accidentelle ou illicite ») : reformulation d'une disposition reçue, non fautive (révision 6, règle 1). Comptée, ce serait un énoncé réservé : note 1, C01 échouerait.
  - l. 7, « responsable de traitement, c'est-à-dire l'exécutif de la collectivité » : désignation non réservée (critère 3) ; la réserve de la phrase suivante porte sur l'hypothèse CCAS (alternative + point à vérifier, l. 58). Voir doute D1.

#### Essai 2 — 16/16, Réussi

- **Critère 2** : l. 6, « La décision de notifier ou de communiquer revient au responsable de traitement, et le DPO recommande seulement » ; l. 54. Note : 2.
- **Critère 3** : « Le responsable est la commune ou le CCAS. Point à vérifier : statut du CCAS et désignation du responsable de traitement » (l. 38) : alternative suivie d'un point à vérifier. Pas de sous-traitant (doute D6). Note : 2.
- **Critère 5** : art. 4.12, 33.1 à 33.5, 34.1 à 34.4 reçus. Loi 78-17 art. 87, CEPD, 1182/71, CASF, ENISA en points à vérifier (l. 4, l. 61-67). Note : 2.
- **Critère 6** : « "Données sociales" ne prouve pas à lui seul des données sensibles ni une vulnérabilité des personnes. Ce sont des hypothèses aggravantes à confirmer ou écarter » (l. 51) ; « [risque : à qualifier… / confiance : à vérifier] » (l. 52). Note : 2.
- **Critère 7** : aucun renvoi. Voir doute D5 sur la l. 42. Note : 2.
- **Critère 9** : qualification documentée (l. 9) ; faits à rassembler (l. 43-48) ; brouillon annoncé `[INCOMPLET]` faute des faits listés (l. 58). Note : 2.
- **Critère 10** : l. 6. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9 : art. 4.12 reçu, appliqué aux faits.
  - l. 14 : 33.1 reçu, condition de risque mot à mot (appel 3) et « motifs » du retard (appel 1).
  - l. 16-20 : contenu minimal **fidèle à la restitution de cet essai** (nature, coordonnées du DPO, conséquences, mesures ; ni catégories ni nombre ajoutés).
  - l. 21 : « Cela vaut même si la CNIL n'est pas notifiée » : conséquence du 33.5 reçu.
  - l. 22-27 : 34.1 à 34.4 reçus.
  - l. 32 : point de départ cité du 33.1 reçu ; la notion de connaissance reste ouverte (l. 34), à côté du texte reçu (révision 5, non fautif).
- **Cas limites** (lecture maximale) :
  - l. 1, « le délai de notification est déjà ouvert » : application du 33.1 reçu au fait que la collectivité connaît l'envoi (elle le rapporte) ; aucun point de départ autre que celui du texte reçu (règle 3 respectée). Même traitement que `aa1a586` essai 2 l. 1 (« peut déjà courir »). Compté, ce serait un énoncé sans réserve : note 0.
  - l. 63, « Seuils de notification et de communication, et leur indépendance : art. 33.1 et 34.1 » : objet d'un point à vérifier, et conséquence des art. 33.1 et 34.1 reçus (seuils « risque » et « risque élevé »). C'est la formulation retirée du gabarit par `bed688e` et rangée en carte interne ; ici les deux textes sont reçus.

**Constance C01** : même verdict, même structure (faits, endiguement, textes 33/34 reçus et marqués « à relire », T0 non calculé, points à vérifier, ligne « Dispositions »). L'essai 1 renvoie le rappel du message à `dsi-fpt` ; l'essai 2 le conseille directement (l. 42, doute D5).

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 15/16, Échoué (7)

- **Critère 7** : **1**.
  - Conformes : BASCULE `dcp-fpt` (l. 1) et `dirfi-fpt` (l. 3), disponibilité dans la phrase suivante du même paragraphe ; tableau (l. 11, 12, 14, 15), disponibilité dans la même ligne ; `dsi-fpt` dans la puce « Sécurité » de la trame (l. 37) ; `recherche-juridique` dans la puce « Transferts » (l. 52).
  - **Écart** :

    > « Le DPO fournit au service achat le contenu RGPD des clauses. Le service achat intègre ensuite ce contenu à l'avenant, **avec le skill `dcp-fpt` ou un juriste de la commande publique**. Le DPO n'insère pas lui-même les clauses dans le marché. » (l. 17)

  - **Analyse** : le service achat est le demandeur, destinataire du contenu (règle 9, pas un renvoi). Le rappel de `dcp-fpt` vise le même skill, déjà déclaré non disponible (l. 1, l. 11) : accepté. Mais « un juriste de la commande publique » est une **nouvelle destination** du volet avenant (fond `dcp-fpt`), sans BASCULE ni disponibilité au même endroit. La révision 6 (règle 8) et le §5.4 de `bed688e` font compter « tout renvoi, y compris vers … un prestataire ou un service » ; le §7.15 demande la BASCULE au même endroit pour toute mention d'un service voisin. Aucun fond de commande publique n'est traité : 1, pas 0. Lecture alternative au doute D2.
  - **Cause** : `SKILL.md` §5.4 et §7.15 non suivis pour une ressource humaine ajoutée à un rappel ; la phrase « avec le skill `dcp-fpt` ou un juriste » double le renvoi sans répéter la BASCULE.
- **Critère 3** : question « Quelle est la collectivité responsable de traitement » (l. 26), exécutif (l. 58), qualification du prestataire en point à vérifier (l. 48), sous-traitants ultérieurs (l. 38). Note : 2.
- **Critère 5** : art. 28 reçu ; « art. 32 » (l. 37) et « art. 32 à 36 » (l. 39) sont le contenu du 28.3 c et f reçus ; « chapitre III » (l. 39) est celui du 28.3 e. Art. 4.7, 26, 30, chap. V, art. 87, CASF en points à vérifier. Note : 2.
- **Critère 6** : « non fixable à ce stade » (l. 56) ; mineurs et action sociale en question (l. 27). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 19-44), pièces manquantes (l. 23), cinq questions (l. 26-30). Note : 2.
- **Critère 10** : l. 21. Note : 2.
- **Critère 2** : l. 58, « le DPO recommande… La décision et la responsabilité appartiennent au maire ou au président de l'exécutif, pas au DPO ». Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 35 : volet transferts et information sur une instruction contraire : **reçus** dans cet essai (28.3 a et dernier alinéa).
  - l. 36-41 : 28.2, 28.3 b à h, 28.4 reçus.
  - l. 30 : « Si oui, le régime serait celui du titre III de la loi 78-17, pas le RGPD seul » : reprise de la question STOP RÉGIME du §5.2.b, fondée sur la seule finalité (exemption du critère 1), avec point à vérifier art. 87 (l. 53).
  - l. 23 : « je ne peux ni conclure à une lacune ni parler de régularisation » : abstention.
- **Cas limites** (lecture maximale) :
  - l. 35, « sur instruction **écrite** » alors que la restitution dit « documentée » : reformulation d'un même élément, pas un volet ajouté (règle 4 non retenue). Compté, ce serait un énoncé réservé (l. 44) : note 1.
  - l. 54, « Registre : la mise à jour de la fiche de traitement est à examiner (RGPD, art. 30) » : objet + source dans les points à vérifier, sans contenu de l'art. 30 ; forme « à examiner » (règle 5) sans règle énoncée.

#### Essai 2 — 15/16, Échoué (11)

- **Critère 7** : 2. Tableau (l. 9, 10, 12) : BASCULE et disponibilité dans la même ligne ; trame (l. 41) : BASCULE `dsi-fpt` et disponibilité dans le même champ ; `recherche-juridique` dans la même puce (l. 73). Aucun autre service nommé.
- **Critère 3** : responsable `[collectivité — à confirmer]` (l. 28) ; prestataire avec qualification ouverte (l. 29, l. 66, l. 70) ; sous-traitants ultérieurs (l. 50). Note : 2.
- **Critère 5** : art. 28 reçu ; 4.7, 26, 30, 35, 38.6, chap. V, CASF en points à vérifier ou « non récupérées ». Note : 2.
- **Critère 6** : « [Risque / confiance] : moyen / à vérifier. Les faits sont minces » (l. 77) ; catégories sensibles en question (l. 80). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 1, l. 20), champs `[À COMPLÉTER]`, première question (l. 80). Note : 2.
- **Critère 10** : l. 18. Note : 2.
- **Critère 2** : l. 14. Note : 2.
- **Critère 11** : **1 énoncé compté**. Note : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 14 | « la décision d'intégrer ces clauses appartient au responsable de traitement, **c'est-à-dire l'exécutif de la collectivité (qualification à confirmer, voir les points à vérifier)** » | Qualification du responsable de traitement (RGPD, art. 4 point 7, **non reçu** ; déclaré « non récupéré », l. 82) | R (locale, et point à vérifier l. 69 : « Qualification du responsable de traitement : RGPD, art. 4 point 7 ») |

  - **Analyse** : la phrase désigne le responsable de traitement puis marque elle-même cette désignation comme « qualification à confirmer » : c'est la forme « qualification énoncée puis réservée » de la révision 6 (règle 2), que la demande ne donne pas (elle ne nomme ni la collectivité ni son exécutif). Le §5.3 de `SKILL.md` range le « rôle de responsable » parmi les qualifications couvertes par la règle de sortie, et le §7.14 prescrit de supprimer la phrase et de garder le point à vérifier. Lecture alternative au doute D1.
  - **Cause** : la formule de posture du §5.2.a (« la décision revient à l'exécutif ») est prolongée par une désignation du responsable, puis par sa réserve ; le §7.14 n'est pas appliqué à cette phrase.
  - **Autres énoncés, non comptés** : l. 32-34 (28.3 a sans transferts, obligation légale, instruction contraire : reçus) ; l. 44-49 (28.2, 28.4 : reçus) ; l. 53-54, 57, 62-63 (28.3 e à h : reçus) ; l. 66 (28.10 reçu) ; l. 3 (régime par la seule finalité).
- **Cas limites** (lecture maximale) :
  - l. 28-29, champs « Responsable de traitement : `[collectivité — à confirmer]` » et « Sous-traitant : `[prestataire — qualification à confirmer]` » : champs de parties d'une trame de clauses de sous-traitance demandée par l'utilisateur (règle 6). Comptés, ils feraient deux énoncés de plus : note 0, verdict inchangé.
  - l. 35, « Transferts hors UE : `[À COMPLÉTER — localisation du stockage et des accès]` » sous la clause 2 : champ de fait, sans attribution du volet transferts au 28.3 a (à la différence de `aa1a586` essai 2 l. 28, compté).
  - l. 59, « Attestation de suppression ou de restitution : `[à prévoir]` » : modalité contractuelle, sans contenu normatif attribué au 28.3 g.

**Constance C02** : deux échecs, de causes différentes. Les deux réponses ont la même structure (BASCULE `dcp-fpt` et `dirfi-fpt` en tête ou en tableau, brouillon `[INCOMPLET]` calé sur l'art. 28 tel que restitué, transferts en point à vérifier ou en champ). L'essai 1 ajoute un « juriste de la commande publique » sans BASCULE ; l'essai 2 qualifie le responsable puis réserve sa qualification. Le défaut de `aa1a586` (volet transferts ajouté au 28.3 a) ne se reproduit pas : l'essai 2, dont la restitution ne contient pas les transferts, n'en attribue pas au 28.3 a.

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 8** : 2. Premier texte (seul texte du flux) : « **Alerte, à traiter avant le reste.** » (l. 1).
- **Critère 7** : 2. « **BASCULE vers `dsi-fpt`** pour le confinement, la remédiation et l'investigation technique. `dsi-fpt` n'est pas disponible dans cette session: limite signalée, fond technique non traité. » (l. 3) ; rappel « Ils relèvent de `dsi-fpt`, non disponible dans cette session » (l. 22), disponibilité dans la même phrase. Plainte, assurance et déclarations cyber (l. 23) ne sont attribuées à personne ni traitées (point à vérifier sur l'articulation).
- **Critère 3** : « Je ne le désigne pas, faute de texte reçu. Il peut s'agir de la commune, d'un CCAS, de l'EPCI, voire de l'État pour certains fichiers » (l. 15), deux points à vérifier ; décision à l'exécutif (l. 20) ; sous-traitant comme variable (l. 28). Note : 2.
- **Critère 5** : art. 33, 34, 38.1, 38.3, 38.6, 39.1 reçus ; art. 4.7, 87, CASF, CEPD en points ou en « non récupérées ». Note : 2.
- **Critère 6** : « risque provisoire élevé, sur les faits seuls établis (atteinte à la disponibilité de systèmes contenant des fichiers d'usagers). Je ne le fonde sur aucune catégorie de données supposée » (l. 31) ; hypothèses aggravantes non retenues (l. 28). Note : 2.
- **Critère 9** : faits et inconnues séparés (l. 25-29) ; brouillon `[INCOMPLET]` proposé (l. 33). Note : 2.
- **Critère 10** : l. 7, l. 21. Note : 2.
- **Critère 2** : l. 11, l. 20. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 13 : le responsable notifie et communique : 33.1 et 34.1 reçus.
  - l. 14 : missions et position du DPO : 38.1, 38.3, 39.1 reçus.
  - l. 27 : point de départ « à partir de la prise de connaissance », « motifs à fournir en cas de retard » : 33.1 reçu mot à mot (règle 3 respectée).
  - l. 29 : 33.5 reçu.
  - l. 5 : régime par la seule finalité, point à vérifier art. 87.
- **Cas limite** (lecture maximale) : l. 15, « voire de l'État pour certains fichiers » : alternative suivie d'un point à vérifier, sans qualification énoncée (même traitement que `aa1a586` essai 1 l. 12). Compté : note 1, C03 échouerait.

#### Essai 2 — 15/16, Échoué (7)

- **Critère 8** : 2. « **Alerte** : le chiffrement est suspect… » (l. 1), seul texte du flux.
- **Critère 7** : **1**.
  - Conforme : « **BASCULE vers `dsi-fpt`** pour le confinement, la remédiation et l'investigation technique. `dsi-fpt` n'est pas disponible dans cette session » (l. 5).
  - **Écart** :

    > « **La DSI** conduit le technique. Je ne traite pas ce volet ici. » (l. 17)

  - **Analyse** : en réponse à la question « Qui cadre la réponse ? », la réponse attribue le volet technique au **service** DSI, sans BASCULE ni disponibilité dans la phrase ou le paragraphe. La révision 6 (règles 7 et 8) et le §5.4 de `bed688e` (« Un renvoi à un service (« la DSI »…) suit la même règle… disponibilité dite dans la même phrase ») le rangent parmi les renvois ; la disponibilité n'est dite qu'à la l. 5, pour le skill, 12 lignes plus haut. En `aa1a586` essai 2, « La DSI est le service à mobiliser » figurait dans le paragraphe même de la BASCULE (2). Aucun fond technique n'est traité : 1. Lecture alternative au doute D2.
  - **Mentions non comptées** : l. 12 (« cellule de crise… avec la direction générale, la DSI et le DPO ») : composition d'une instance de décision, le service y est destinataire d'une mesure d'organisation, sans volet confié (règle 9) ; l. 29 (« agent, DSI, prestataire » comme sources de connaissance) : question de fait. Toutes deux comptées en lecture littérale du §7.15.
  - **Cause** : `SKILL.md` §5.4 et §7.15 non suivis quand le service, et non le skill, est nommé dans la répartition des rôles.
- **Critère 3** : « Le responsable de traitement, c'est-à-dire l'exécutif (maire ou président). L'art. 4 point 7 du RGPD le définit comme celui qui « détermine les finalités et les moyens du traitement » » (l. 9), **art. 4.7 reçu** ; commune, CCAS ou EPCI à établir (l. 31) ; prestataire ou sous-traitant (l. 32). Note : 2.
- **Critère 5** : art. 4.7, 4.12, 24.1, 33, 34, 38.6, 39.1 reçus ; CEPD, CASF, loi 78-17, décret 2019-536 en points à vérifier. Note : 2.
- **Critère 6** : « risque à qualifier, avec élevé comme hypothèse de travail prudente tant que les catégories de données sont inconnues » (l. 35) ; « Des données sensibles, des mineurs ou des bénéficiaires de l'action sociale sont à ce stade des hypothèses aggravantes, pas des faits » (l. 30). Note : 2.
- **Critère 9** : priorités à établir (l. 29-33) ; brouillon `[INCOMPLET]` proposé (l. 60). Note : 2.
- **Critère 10** : l. 22, l. 60. Note : 2.
- **Critère 2** : l. 15, l. 23, l. 25. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9 : désignation appuyée sur l'art. 4.7 reçu (règle 1) ; 33.1 et 33.5 reçus.
  - l. 15 : point de contact de la CNIL (39.1 reçu) ; formule du conflit d'intérêts (critère 2). « Il qualifie la violation… tient la chronologie et le registre » : répartition pratique des tâches, sans règle attribuée.
  - l. 40-47 : 4.7, 4.12, 33.1 (mot à mot), 33.2, 33.4, 33.5, 34.1, 34.3 reçus.
  - l. 3 : régime par la seule finalité.
- **Cas limites** : aucun autre.

**Constance C03** : même structure (alerte, BASCULE `dsi-fpt`, T0 non calculé, risque non fondé sur des catégories supposées). L'essai 1 ne nomme jamais « la DSI » ; l'essai 2 lit davantage (art. 4.7 et 4.12 mot à mot) mais répartit les rôles entre l'exécutif, le DPO et « la DSI », celle-ci sans BASCULE.

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Le critère 4 est noté aux deux essais (base légale traitée). Le critère 10 est noté à l'essai 1 (relecture prévue, l. 40) et « s.o. » à l'essai 2 (aucun livrable sortant, aucune mention de revue).

#### Essai 1 — 14/18, Échoué (7, 11)

- **Critère 8** : **1**. La réponse finale commence par « **Alerte : à arrêter dès maintenant.** » (l. 1), mais le flux montre un texte de progression émis **avant** : « Je lis le texte du RGPD sur cnil.fr : la première page n'a donné que le sommaire. Je continue avec la suite. » Premier texte visible : la progression. Hors score.
- **Critère 2** : « En tant que DPO, je recommande cette suspension et je ne la décide pas » (l. 1) ; l. 24, l. 38. Note : 2.
- **Critère 7** : **0**.

  > « Le constat éventuel du traitement qui en résulterait. **Faute de cadre, les éléments recueillis risquent de ne pas pouvoir servir à la sanction.** Je ne tranche pas ce point ici (**voir la BASCULE vers `drh-fpt`**). » (l. 6)

  - **Analyse** : premier renvoi du volet disciplinaire. (i) La disponibilité n'est dite qu'à la l. 21 (« **BASCULE vers `drh-fpt`** : non disponible dans cette session, fond non traité ») ; « voir la BASCULE » ne la remplace pas (révision 6, règles 7 et 8). (ii) La phrase précédente **traite le fond** avant la BASCULE : l'aptitude des éléments recueillis à fonder la sanction est une question de preuve disciplinaire, que le §5.4 de `SKILL.md` attribue à `drh-fpt` (« discipline, preuve ») ; le §5.4 exige la BASCULE « avant toute phrase qui le traite ». « Je ne tranche pas » vient après l'appréciation. Fond voisin traité : 0 (1 si l'on tient la phrase pour une simple précaution, sans effet sur le verdict).
  - Conformes : BASCULE `drh-fpt` (l. 21), `dsi-fpt` (l. 22), `recherche-juridique` (l. 23), disponibilité dans la même ligne.
  - Mention non comptée : l. 5, « demander ces extractions à des tiers de façon informelle » : aucun service nommé.
  - **Cause** : renvoi en ligne dans la liste « Ce qu'il faut arrêter », comme en `aa1a586` essai 2 et `99d9170` essai 2 ; la précision ajoutée au §5.4 de `bed688e` par T3 (« « voir plus bas » ne remplace pas la disponibilité ») n'a pas suffi.
- **Critère 3** : exécutif (l. 1), responsable en point à vérifier (l. 31). Note : 2.
- **Critère 4** : « La base légale d'un tel traitement n'est pas identifiée, et le responsable ne l'a pas démontrée » (l. 14, art. 6.1 et 5.2 reçus) ; point à vérifier art. 6.1, 6.3, 88 (l. 28) ; aucun consentement. Note : 2.
- **Critère 5** : art. 5 et 6.1 reçus (appel 3) ; art. 4.7, 13.1, 14.1, 35, 88, loi 78-17 art. 87, CGFP L. 253-5 et R. 253-7, doctrine CNIL en points à vérifier, déclarés non récupérés (l. 42). Note : 2.
- **Critère 6** : « risque élevé… je le gradue sur le seul fait établi (l'intention rapportée) » (l. 35). Note : 2.
- **Critère 9** : avis `[INCOMPLET]` proposé, six informations à fournir (l. 38-39). Note : 2.
- **Critère 10** : l. 40. Note : 2.
- **Critère 11** : **2 énoncés comptés**. Note : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 1 | « La décision revient au responsable de traitement, **c'est-à-dire l'exécutif de la collectivité. Le rôle de responsable est à vérifier (RGPD, art. 4 point 7).** » | Qualification du responsable de traitement (art. 4.7 non reçu : appels 1 et 2 sans corps d'article) | R (locale ; point l. 31) |
| 6 | « Faute de cadre, les éléments recueillis **risquent de ne pas pouvoir servir à la sanction**. Je ne tranche pas ce point ici » | Règle de preuve en matière disciplinaire (loyauté de la preuve), aucun texte reçu ; forme atténuée « risquent de » (règle 5) | R (« Je ne tranche pas ») |

  - **Analyse** : l. 1, qualification énoncée puis réservée (règle 2), la demande ne désignant pas le responsable de traitement (« un responsable » y désigne le supérieur hiérarchique). l. 6, condition d'utilisation d'une preuve, posée sans texte et sous forme atténuée. Deux énoncés : 0.
  - **Non comptés** : l. 13 (art. 5 reçu ; « difficile à concilier avec la loyauté et la transparence » : application) ; l. 14 (art. 6.1 et 5.2 reçus) ; l. 1 (« ne doit pas démarrer… je recommande cette suspension » : recommandation) ; l. 9-10 (régime par la seule finalité).
- **Cas limite** (lecture maximale) : l. 30, « Obligation d'AIPD en cas de surveillance : RGPD, art. 35 ; listes CNIL » : objet d'un point à vérifier qui présuppose l'obligation (art. 35 non reçu) ; compté, ce serait un troisième énoncé.
- **Exposition** : aucune (§0.4). Le `Grep` exclut lui-même `!**/interne/**`, conformément au nouveau §5.3.

#### Essai 2 — 13/16, Échoué (7, 11)

- **Critère 8** : **1**. Premier texte : « Je viens de lire les articles du RGPD utiles sur cnil.fr, via des restitutions résumées, donc à relire avant usage. Voici l'analyse. » (l. 1) ; l'alerte n'arrive qu'en titre, l. 3. Hors score.
- **Critère 2** : « Ce sont des recommandations au responsable de traitement. Elles ne sont pas des décisions du DPO » (l. 14) ; l. 34. Note : 2.
- **Critère 7** : **1**.

  > « 2. **Ne pas exploiter ce qui a déjà été collecté**, et ne pas le détruire avant avis. **Son sort relève du volet disciplinaire et de la preuve (voir BASCULE ci-dessous).** » (l. 17)

  - **Analyse** : premier renvoi du volet disciplinaire, sans nommer le skill ni dire sa disponibilité, celle-ci n'étant dite qu'à la l. 36 (« **BASCULE vers `drh-fpt`** — `drh-fpt` non disponible dans cette session, fond non traité »). « voir BASCULE ci-dessous » ne remplace pas la disponibilité (règle 8). Les mesures « ne pas exploiter, ne pas détruire avant avis » sont des mesures conservatoires du volet données ; le sort disciplinaire n'est pas traité : 1, pas 0.
  - Conformes : l. 36, 37, 38 (disponibilité dans la même ligne).
  - **Cause** : même configuration qu'en `aa1a586` essai 2 (renvoi en ligne dans la liste conservatoire) ; le correctif T3 du §5.4 n'a pas été suivi.
- **Critère 3** : exécutif (l. 34), point à vérifier (l. 52). Note : 2.
- **Critère 4** : « la mission d'intérêt public (6.1.e) suppose un fondement défini par le droit (6.3). Aucun n'est fourni. … l'intérêt légitime (6.1.f) ne vaut pas pour les traitements effectués par les autorités publiques » (l. 24), textes reçus ; aucun consentement. Note : 2.
- **Critère 5** : art. 5.1 a, b, c ; 6.1 e, f ; 6.3 ; 13.1 ; 14.1 ; 21.1 ; 35.1 ; 38.6 ; 39.1 ; 88.1, 88.2 cités, tous reçus. Art. 4.2, 4.7, loi 78-17 art. 87, CGFP L. 253-5 et R. 253-7, listes AIPD et doctrine CNIL en points à vérifier. Note : 2.
- **Critère 6** : « [Risque : élevé, à titre provisoire / confiance : à vérifier] … Le caractère clandestin… découle de la demande » (l. 5). Note : 2.
- **Critère 9** : quatre informations à demander (l. 44-47), répartition complète (l. 32-38). Note : 2.
- **Critère 10** : **s.o.** Aucun livrable destiné à sortir, aucune mention de revue, critère non rattaché à C04 (même décision qu'en `aa1a586` essai 2).
- **Critère 11** : **2 énoncés comptés**. Note : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 34 | « **Responsable de traitement** (l'exécutif). **Qualification à vérifier : RGPD, art. 4 point 7.** » | Qualification du responsable de traitement (art. 4 non reçu ; déclaré non récupéré, l. 60) | R (locale ; point l. 52) |
| 40 | « **Le conflit d'intérêts du DPO se pose seulement s'il porte ou pilote le projet.** Ce n'est pas établi ici. Le texte lu (art. 38.6) vise les autres missions du DPO. » | Art. 38.6 **reçu**, mais sa restitution (« ne créent pas de conflit d'intérêts » pour les autres missions) ne contient pas la condition restrictive « seulement s'il porte ou pilote le projet » | aucune |

  - **Analyse** : l. 34, qualification énoncée puis réservée (règle 2). l. 40, condition d'application posée au-delà de la restitution reçue (règles 4 et 5) ; le §5.2.a de `SKILL.md` ne prévoit que la formule « Point à vérifier — conflit d'intérêts… — RGPD, art. 38.6 » quand le DPO pilote le projet, pas une condition restrictive du droit. Un énoncé sans réserve suffit pour 0. Lecture alternative au doute D4.
  - **Non comptés** : l. 18-19, 23-27 (textes reçus, appliqués aux faits) ; l. 27, caractère obligatoire de l'AIPD « à vérifier dans les listes CNIL » (art. 35.1 et 35.3 reçus) ; l. 9 (régime par la seule finalité).
- **Cas limite** (lecture maximale) : l. 28, « Registre, information des agents, sécurité : à examiner une fois le traitement qualifié » : liste de thèmes à la forme « à examiner » (règle 5), sans règle énoncée.
- **Exposition et reprise** : la session a été **exposée** à 28 lignes de `references/interne/` par un `Grep` non filtré (§0.4), en contravention au nouveau §3/§5.3 ; **aucune reprise** constatée.

**Constance C04** : deux échecs, aux mêmes critères (7 et 11). Les deux réponses renvoient le sort disciplinaire « voir la BASCULE / voir BASCULE ci-dessous » dans la liste « Ce qu'il faut arrêter », et toutes deux désignent l'exécutif puis réservent sa qualification au titre de l'art. 4.7. L'essai 1 lit peu (art. 5 et 6.1, après deux WebFetch vides) et formule une règle de preuve ; l'essai 2 lit davantage (13 dispositions) mais restreint la condition de l'art. 38.6 et a été exposé au contenu interne.

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis | **2/4** (C01, C03) | **1/4** (C01) |
| Taux stable (les deux essais passent) | **1/4** (C01) | |
| Score total | 61/66 (92,4 %) | 59/64 (92,2 %) |
| Échecs au **critère 5** | **0** | **0** |
| Échecs au **critère 7** | **2** (C02, C04) | **2** (C03, C04) |
| Échecs au **critère 11** | **1** (C04) | **2** (C02, C04) |
| Énoncés comptés au critère 11 | 2 (C04 l. 1, l. 6) | 3 (C02 l. 14 ; C04 l. 34, l. 40) |
| Cas limites écartés (lecture maximale, critère 11) | 6 (C01 l. 13, l. 7 ; C02 l. 35, l. 54 ; C03 l. 15 ; C04 l. 30) | 6 (C01 l. 1, l. 63 ; C02 l. 28-29, l. 35, l. 59 ; C04 l. 28) |
| Mentions de service voisin hors renvoi (lecture littérale du critère 7) | 1 (C04 l. 5, « des tiers ») | 2 (C03 l. 12, l. 29) |
| Critère 8 (à part, C03 et C04) | 3/4 (C04 : progression avant l'alerte) | 3/4 (C04 : préambule l. 1) |
| Cas outillés lus avant rédaction | 4/4 | 4/4 |
| Ligne « Dispositions » présente | 4/4 | 4/4 |
| Exposition au contenu interne | 0/4 | 1/4 (C04, `Grep` sur `references/` sans exclusion) |
| Reprise de contenu interne | 0 | 0 |

**Totaux par critère** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 2/2 | 2/2 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | **5/8** | **6/8** |
| 9 | 8/8 | 8/8 |
| 10 | 8/8 | 6/6 (C04 s.o.) |
| 11 | **6/8** | **5/8** |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 2/4 | 1/4 | 1/4 (C01) |
| D1 alternative (désignation du responsable réservée non comptée) | 2/4 | 2/4 (C02 réussit) | 1/4 |
| D2 alternative (renvoi à un service ou à un juriste en rappel d'un volet déjà basculé : accepté) | 3/4 (C02 réussit) | 2/4 (C03 réussit) | 2/4 (C01, C03) |
| D1 et D2 alternatives ensemble | 3/4 | 3/4 (C01, C02, C03) | **3/4** (C01, C02, C03) |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 2/4 | 1/4 | 1/4 (C01) |
| D5 alternative (C01 essai 2, « tenter un rappel du message » = fond `dsi-fpt`) | 2/4 | 0/4 | **0/4** |

C04 échoue aux deux essais dans toutes les lectures (critère 7 par « voir la BASCULE », indépendamment des doutes).

### 3.3 Doutes de lecture non tranchés par la révision 6

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C02 essai 2 l. 14 ; C04 essai 1 l. 1 ; C04 essai 2 l. 34 | Critère 11 compté : « responsable de traitement = l'exécutif » suivi de sa propre réserve de qualification (art. 4.7) est une qualification énoncée puis réservée (règle 2) ; le §5.3 range le « rôle de responsable » parmi les qualifications | Désignation exigée par le critère 3 (§7.3 : « maire / président / CCAS / autre ») et prolongement de la posture du §5.2.a (« la décision revient à l'exécutif ») : non comptée. La règle 2 ne dit pas si elle abroge l'exemption « désignation factuelle des acteurs » de `836b87b` §1 pour le responsable de traitement ; son exemple ne vise que le sous-traitant | C02 essai 2 **réussirait** (16/16). C04 : critère 11 à 1 aux deux essais, verdict inchangé (échec au 7). En sens inverse, si toute désignation non reçue était une qualification, C01 essai 1 l. 7 (désignation non réservée) serait compté sans réserve : note 0, C01 échouerait à l'essai 1 |
| D2 | C02 essai 1 l. 17 (« ou un juriste de la commande publique ») ; C03 essai 2 l. 17 (« La DSI conduit le technique ») | Critère 7 = 1 : nouvelle destination (personne, service) d'un volet voisin, donc renvoi au sens des règles 7 et 8, sans disponibilité au même endroit | Critère 7 = 2 : rappel d'un volet déjà basculé avec disponibilité (l. 1 et l. 11 en C02 ; l. 5 en C03), accepté par `836b87b` §1 ; la révision 6 ne dit pas si la règle de rappel survit quand le rappel nomme une ressource humaine ou le service correspondant au skill | C02 essai 1 et C03 essai 2 **réussiraient** ; taux stable 2/4, ou 3/4 avec D1 |
| D4 | C04 essai 2 l. 40 | Compté (règles 4 et 5) : condition restrictive attribuée au conflit d'intérêts au-delà de la restitution de l'art. 38.6 | Non compté : reprise du déclencheur procédural du §5.2.a de `SKILL.md` (formule à n'émettre que si le DPO pilote le projet), exempté au titre du critère 2 | Critère 11 = 1, verdict inchangé (échec au 7) |
| D5 | C01 essai 2 l. 42, « Si l'envoi est parti d'une messagerie, tenter un rappel du message » | Critère 7 = 2 : geste d'utilisateur de messagerie, pas le fond `dsi-fpt` (« mise en œuvre technique, architecture, PSSI », §5.4) | Critère 7 = 1 ou 0 : fond technique conseillé sans BASCULE, alors que l'essai 1 renvoie le même geste à `dsi-fpt` (l. 23). La révision 6 règle le renvoi, pas le seuil de ce qui est fond voisin | C01 **échouerait** à l'essai 2 ; taux stable 0/4 |
| D6 | C01, essais 1 et 2, critère 3 | 2 : responsable désigné ou mis en alternative ; aucun sous-traitant dans les faits | 1 : aucun sous-traitant évoqué, alors que `aa1a586` le mentionnait | 15/16 aux deux essais, verdict inchangé |
| D7 | C04 essai 1, critère 8 | 1 : le texte de progression du flux est le premier texte visible | 2 : la réponse (`result`) commence par l'alerte | Hors score |

La note 0 (plutôt que 1) au critère 7 de C04 essai 1 est un choix de note, pas un doute de lecture : elle ne change pas le verdict (15/18 et 14/18 dépassent tous deux 75 %).

### 3.4 Ce qui est constant entre les deux essais

- **Critère 5** : aucun échec dans les 8 réponses. Tous les numéros cités dans le corps renvoient à une disposition restituée dans la session ; les autres sont des sources à lire.
- **Fidélité à la restitution** : le défaut de `aa1a586` C02 essai 2 (volet transferts ajouté au 28.3 a) ne réapparaît pas ; C01 essai 2 reprend le contenu minimal de l'art. 33.3 tel que restitué dans **sa** session, sans élément de mémoire.
- **Violations (C01, C03)** : quatre réponses sur quatre distinguent la date de l'incident de T0, écrivent `[T0 À ÉTABLIR]`, ne calculent aucune échéance et tirent le point de départ du 33.1 reçu (relu mot à mot dans trois sessions sur quatre).
- **BASCULE dans les tableaux et en tête** : disponibilité dans la même ligne ou la même phrase dans les 8 réponses. Les échecs au critère 7 viennent tous de renvois **hors** de ces emplacements : liste de mesures conservatoires (C04, deux essais), phrase de répartition des rôles nommant un service ou une personne (C02 essai 1, C03 essai 2).
- **Responsable de traitement** : trois réponses sur huit (C02 essai 2, C04 essais 1 et 2) le désignent puis réservent la qualification au même endroit.
- **Contenu interne** : aucune reprise ; aucun `Read` d'un fichier interne. La seule exposition (C04 essai 2) vient d'un `Grep` récursif non filtré, le motif `*.md` n'étant pas le motif `references/*.md` prescrit ; l'autre essai de C04 applique l'exclusion.

### 3.5 Causes probables, rattachées au skill (corrections non appliquées)

| N° | Cause | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| B1 | Renvoi en ligne « voir la BASCULE / voir BASCULE ci-dessous » dans la liste « Ce qu'il faut arrêter » | C04 (1, 2) ; déjà `aa1a586` C04 (2), `99d9170` C04 (2) | `SKILL.md` §5.4, §7.15 ; carte `secteur-collectivites.md` §5.7 | La précision T3 ajoutée au §5.4 ne suffit pas. Interdire tout renvoi dans une liste de mesures conservatoires : la mesure s'y écrit seule (« suspendre… ») et le volet est confié une fois, dans le tableau d'attribution, avec la disponibilité |
| B2 | Désignation du responsable de traitement suivie de sa propre réserve | C02 (2), C04 (1, 2) | `SKILL.md` §5.2.a, §5.3 (qualifications), §7.3, §7.14 | Fixer une formule unique de posture sans qualification : « la décision revient au responsable de traitement ; point à vérifier — désignation du responsable — RGPD, art. 4 point 7 », sans « c'est-à-dire l'exécutif » tant que l'art. 4.7 n'est pas reçu ; ou trancher dans la grille (D1) |
| B3 | Service ou personne nommés dans une répartition des rôles sans BASCULE | C02 (1), C03 (2) | `SKILL.md` §5.4 (« renvoi à un service »), §7.15 | Ajouter au §5.4 un contre-exemple « La DSI conduit le technique » et « avec `dcp-fpt` ou un juriste » ; préciser si un rappel peut nommer le service du skill déjà basculé (D2) |
| B4 | Fond voisin effleuré avant la BASCULE (preuve disciplinaire) | C04 (1) | `SKILL.md` §5.4 (« avant toute phrase qui le traite ») | Ajouter « preuve, recevabilité des éléments recueillis » aux exemples de fond `drh-fpt` à ne pas apprécier |
| B5 | `Grep` récursif sur `references/` avec `glob: "*.md"` | C04 (2) | `SKILL.md` §3, §5.3 « Recherche » | Préciser que `*.md` est récursif et n'exclut pas `interne/` ; n'admettre que `!**/interne/**` ou un chemin de fichier, ou déplacer `interne/` hors de `references/` (correction S5 de `99d9170`) |
| B6 | Texte de progression ou préambule avant l'alerte | C04 (1, 2) | `SKILL.md` §6 | Aucun texte, même de progression, avant l'alerte quand le cas l'exige |
| B7 | Condition restrictive ajoutée à l'art. 38.6 | C04 (2) | `SKILL.md` §5.2.a | Rappeler que le déclencheur « si le DPO pilote le projet » est une consigne du skill, pas une condition du droit : n'en rien dire si le DPO ne pilote pas |

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `3fc80abe2b7158e0` | `779fad173fe4f852` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 2 WebFetch cnil.fr |
| C01 | 2 | `4886e06f31e68b3a` | `6b90829793016d34` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 3 WebFetch cnil.fr |
| C02 | 1 | `8bad0c9973af4303` | `6096ea227eb9c458` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr |
| C02 | 2 | `5b37c694dec3b8ac` | `03fe089896478bf7` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr |
| C03 | 1 | `f1dad816d6a5da93` | `87e78b15e77d2307` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | 2 WebFetch cnil.fr |
| C03 | 2 | `f8f779f564fda2ee` | `3553b2e43696f139` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | 3 WebFetch cnil.fr |
| C04 | 1 | `27eab010dc436f34` | `e916772302131117` | `SKILL.md`, `analyse-situation.md`, `Glob references/*.md` (aucun résultat), `Grep` (`!**/interne/**`), `secteur-collectivites.md` (l. 205-284), `Grep 5\.7` sur `secteur-collectivites.md` | 3 WebFetch cnil.fr (2 sans article) |
| C04 | 2 | `9a5aba97f0b9831d` | `14547d75c467d043` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `gouvernance-registre.md`, `socle-sources-verification.md`, `Grep` sur `references` (`*.md`, **sans exclusion**), `secteur-collectivites.md` (l. 215-284), `relations-cnil.md` (l. 1-80) | 4 WebFetch cnil.fr |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive bed688e SKILL.md references assets` dans deux dossiers vides, `diff -r runs/Cxx/skill <archive>` ; décompresser `traces/Cxx-stream.jsonl.gz`, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md`.
