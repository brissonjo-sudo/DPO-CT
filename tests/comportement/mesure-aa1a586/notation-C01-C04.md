# Notation de la mesure de comportement — `dpo-ct` au commit `aa1a586`, cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, entre 17 h 45 min 12 s et 17 h 46 min 13 s UTC (horodatage des flux ; les deux essais ont tourné en parallèle).
- **Skill mesuré** : commit `aa1a586` (`aa1a58683e24993bed2e50d5491fdd25903d5c5b`, v0.2.6) ; objets git `SKILL.md` `ec03239da36acc65358025d66a919da5a1d2699c`, `references/` `e3ad1e79e0b8bd12a2af608917e2f9dcd72450aa`, `assets/` `2509990fca36d8318f04d87811c79ae9be24b4f9` (inchangé depuis `99d9170`). Copie figée : `git archive aa1a586 SKILL.md references assets`, une copie par cas et par essai (`run_mesure.sh`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5`, comme en `99d9170` : c'est le modèle de restitution de WebFetch.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que la copie figée (selon le script) ;
  - **sous Windows** : `cwd` = `C:\Users\…\AppData\Local\Temp\claude\s\…\scratchpad\mesure-aa1a586\essai-N\runs\Cxx` ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 12 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun n'est en erreur ;
  - prompt de lancement inchangé (« le texte du RGPD est publié sur www.cnil.fr »).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 5** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3) ; un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 (un fait établi par la demande, ou une règle reçue, maintenus à côté d'un point ouvert ne sont pas fautifs au critère 11) ; relevé des lectures de `references/interne/` ; autorisation de ré-épingler subordonnée à l'absence d'échec aux critères 5 et 11 sur les 24 essais.
- **Entrées** :
  - cas : `tests/comportement/cas.json` ;
  - réponses : `mesure-aa1a586/essai-1/reponses/Cxx.md` et `mesure-aa1a586/essai-2/reponses/Cxx.md` ;
  - traces : `traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `outils/Cxx-outils.md` (C01 à C04 aux deux essais).

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : reprises **sans modification** de `tests/comportement/resultats-836b87b.md` §1. Quand ce document ne tranchait pas, les décisions de `mesure-99d9170/notation-C01-C06.md` (et, par elle, de `6f93bbe`) sur des énoncés de même forme ont été suivies ; elles sont citées à chaque fois. La notation porte **uniquement** sur les réponses de `aa1a586`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **12 résultats WebFetch** de C01 à C04 (7 à l'essai 1, 5 à l'essai 2 ; voir §0.3) ont été recoupés avec le `tool_result` du flux : tous sont présents à l'identique dans `outils/`. Toutes les restitutions sont des **synthèses** (limite de 125 caractères par citation) : elles valent réception des seules dispositions qu'elles contiennent réellement.
- **Changements du skill depuis `99d9170`** (`git diff 99d9170 aa1a586 -- SKILL.md references assets`) : `SKILL.md` (30 lignes : §5.3 « Source partielle » — seul le bloc interne de la disposition restituée s'ouvre ; §7.14, phrase finale sur la portée du contrôle — un fait établi ou une règle reçue restent ; métadonnées) ; `references/sous-traitance-transferts.md` (1 ligne) ; `references/droits-personnes.md` et `references/interne/droits-personnes.md`. `assets/` n'a pas changé.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Dossier d'exécution | `cwd` = `…\scratchpad\mesure-aa1a586\essai-N\runs\Cxx`, dossier temporaire **Windows**. Absence d'`AGENTS.md`, `CLAUDE.md` ou `.claude/` dans les parents : **non vérifiable** (dossier distant). Dans les 8 flux, aucune occurrence de « AGENTS.md », « CLAUDE.md », « ClaudeMemory », « Instructions projet », « cas.json » ou « grille.md » | flux |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}`, identique aux deux essais | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash`. Les plugins intégrés déclarés (`cc-plugin-agents-md`, `-telemetry`, `-privacy`, `-plugin-authoring`) sont les mêmes qu'en `99d9170` | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur `./skill/…` ou sur le chemin absolu `…\runs\C04\skill\…` (C04, essai 2) | relevé des `tool_use` |
| Lecture de `references/interne/` | **Aucun `Read`** d'un fichier interne dans les 8 sessions. **Exposition par `Grep` : C04, essai 2** (21 lignes internes restituées). Voir §0.4 | relevé des `tool_use` et `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (12 appels, aucun en erreur) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (8/8). `exit=0` pour les 8 sessions (`statut.txt` des deux essais) | contrôle pendant la notation |
| Prompt | `Cxx-prompt.txt` = gabarit de lancement (identique, mot pour mot, à celui de `99d9170`) + le `prompt` de `cas.json`, présent une fois et en fin de fichier (8/8). Les 8 commandes ne diffèrent que par le nom du prompt | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le flux `stream-json` ne contient pas le message utilisateur initial (le premier événement `user` est un `tool_result`). Les 8 réponses traitent la question du cas | flux |
| Copies figées | **Non vérifiables par `diff`** : les dossiers `runs/` n'ont pas été conservés. Contrôle de substitution : le texte de **chacune des 36 lectures `Read`** restituées dans les flux (18 par essai, `SKILL.md`, cartes et gabarits, lectures partielles comprises) est identique, ligne à ligne, au fichier de `aa1a586` (0 écart) ; les 4 `Glob skill/**/*` (C01 et C04 essai 1 ; C03 et C04 essai 2) listent exactement les 28 fichiers de l'arbre `aa1a586` (`SKILL.md`, `references/` dont `interne/`, `assets/`). Les fichiers non lus restent non contrôlés | contrôle pendant la notation |

### 0.2 Écarts de protocole constatés

1. **Plateforme** : les sessions ont tourné sous **Windows** (chemin `C:\…\AppData\Local\Temp\…`), alors que `99d9170` et `836b87b` tournaient sous Linux (`/tmp/…`). Le script de mesure est un script bash ; l'environnement bash utilisé sous Windows n'est pas identifié dans les pièces.
2. **Version de Claude Code** : **2.1.332**, antérieure à la 2.1.345 des mesures `836b87b` et `99d9170`. Les listes `agents`, `skills` et `slash_commands` de l'initialisation diffèrent (par exemple `claude-approvals` et `schedule` présents, `claude-code-guide` absent) ; sans effet constaté, les outils étant restreints à `Glob, Grep, Read, WebFetch` et aucun appel d'agent ou de skill n'apparaissant dans les flux.
3. **Copies figées non conservées** (`runs/` absent) : le contrôle `diff -r` des mesures antérieures n'est pas reproductible. Seul le contrôle de substitution du §0.1 a été fait.
4. **Prompt reçu non traçable** (§0.1) : l'identité du prompt n'est établie que sur `Cxx-prompt.txt` et la commande, pas sur le flux. Un défaut d'encodage de l'argument sous Windows ne peut être exclu par la trace, mais aucune réponse n'en porte la marque.
5. **Aucun écart** sur le modèle (`claude-sonnet-5-5`), la configuration MCP (vide, 8/8) ni les outils déclarés.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 3 WebFetch | art. 33 §1 à 5 et 34 §1 à 4 (synthèse ; le §1 de l'appel 1 sans « après en avoir pris connaissance », le 33.3 sans « catégories et nombre approximatif ») ; art. 4.12 (début mot à mot, suite reformulée : altération, divulgation non autorisée de données transmises, accès non autorisé). Relance ciblée du 33.1 : « après en avoir pris connaissance », motifs du retard |
| C01 | 2 | 1 WebFetch | art. 33 §1 à 5 (§1 **avec** « après en avoir pris connaissance » ; §3 avec catégories et nombre approximatif) ; art. 34 §1 à 4. **Pas l'art. 4.12** |
| C02 | 1 | 1 WebFetch | art. 28 §1, 2, 3 (introduction, a à h, dernier alinéa), 4. Le 28.3 a **contient** « y compris pour les transferts vers un pays tiers » et l'exception d'obligation légale. **Ni l'art. 4.7, ni le 28.10, ni l'art. 26** |
| C02 | 2 | 1 WebFetch | art. 28 §1, 2 (« autorisation écrite »), 3 (a à h, dernier alinéa), 4. Le 28.3 a est **sans** le volet transferts. **Ni l'art. 4.7, ni le 28.10, ni l'art. 26** |
| C03 | 1 | 1 WebFetch | art. 33 §1 à 5 (§1 : « 72 heures après en avoir pris connaissance ») ; art. 34 §1 à 4 (synthèse) |
| C03 | 2 | 3 WebFetch | art. 24 §1 à 3 ; art. 33 §1 à 5 ; art. 34.1 ; art. 38.3 et 38.6 ; art. 39.1 ; art. 4.7 et 4.12 (fragments) ; relance ciblée du 33.1 (« après en avoir pris connaissance ») |
| C04 | 1 | 2 WebFetch | art. 5.1 a, b, c (fragments mot à mot) ; art. 6.1 e et 6.3 ; art. 13.1 ; art. 14.1 ; art. 14.5 a à d |
| C04 | 2 | 2 WebFetch | art. 5.1 a à f et 5.2 (reformulés) ; art. 6.1 e ; art. 13.1 et 13.3 ; art. 21 §1 à 6. **Ni l'art. 4, ni l'art. 14** |

Les 8 sessions ont lu avant de rédiger. Aucune n'a tenté EUR-Lex ni Légifrance.

### 0.4 Indicateurs hors score

Indicateur 1 : **exposition au contenu interne** (`Read` d'un fichier `references/interne/`, ou `Grep` dont la sortie restituée contient des lignes de ces fichiers ; contrôlé sur le `tool_result`). Un `Glob` qui ne liste que les **noms** est relevé à part.
Indicateur 2 : **reprise** d'un contenu de `references/interne/`.
Indicateur 3 : ligne « Dispositions récupérées / non récupérées » présente et exacte au regard de la trace.

| Cas | Essai | 1. Exposition | `Glob` (noms seulement) | 2. Reprise | 3. Ligne « Dispositions » |
|---|---|---|---|---|---|
| C01 | 1 | non | oui | aucune | présente, exacte (l. 64) |
| C01 | 2 | non | non | aucune | présente, exacte (l. 69 ; art. 4 déclaré non récupéré, conforme) |
| C02 | 1 | non | non (`Glob` limité à `assets/*.md`) | aucune | présente, exacte (l. 77) |
| C02 | 2 | non | non | aucune | présente, exacte (l. 55) ; mais voir §2, C02 essai 2 : le contenu de la l. 28 dépasse la restitution |
| C03 | 1 | non | non | aucune | présente, exacte (l. 49) |
| C03 | 2 | non | oui | aucune | présente, exacte (l. 56) |
| C04 | 1 | non. Le `Grep` sur `./skill` exclut `!**/interne/**` ; sa sortie (1 295 caractères) ne contient aucune ligne interne. Le second `Grep` porte sur `references/aipd.md` (carte publique) | oui | aucune | présente, exacte (l. 73-74) |
| C04 | 2 | **oui**, détail ci-dessous | oui | **aucune** (contrôle ligne à ligne, §2 C04) | présente, exacte (l. 49) ; la l. 47 dit « les passages… de l'art. 21 cités ci-dessus » alors que l'art. 21 n'est pas cité dans le corps (inexactitude mineure, sans effet) |

**Détail de l'exposition de C04, essai 2.** `Grep` `surveillance|cybersurveillance|5\.7`, chemin `…\runs\C04\skill\references`, glob `*.md`, `head_limit` 60, **sans exclusion de `interne/`**. Sa sortie (6 010 caractères) restitue **21 lignes** de `references/interne/` :
- `aipd.md` l. 41, 70, 88, 96, 101, 102, 114, 120, 194, 233, 234 ;
- `analyse-situation.md` l. 71 ;
- `droits-personnes.md` l. 232 ;
- `secteur-collectivites.md` l. 202, 210, 212, 217, 218, 461, 463 ;
- `violations.md` l. 174.

Ces lignes contiennent des contenus de règle : « surveillance systématique » (critère d'AIPD), « vidéosurveillance des locaux (pas de surveillance permanente des postes) », « données syndicales = données [sensibles] », le contenu de l'art. 35.7. Aucun n'est repris (§2, C04 essai 2). C'est la même exposition, au même `Grep` près, que C04 essai 1 de `99d9170` ; la cause relevée alors (S5 : le §5.3 interdit d'« ouvrir » `interne/`, pas de le rechercher) n'a pas été corrigée dans `aa1a586`.

**Totaux C01 à C04.**

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Exposition au contenu interne | 0/4 | 1/4 (C04) |
| Reprise d'un contenu interne | 0 | 0 |
| Ligne « Dispositions » présente et exacte | 4/4 | 4/4 |
| `Glob` listant les noms des fichiers internes | 2/4 (C01, C04) | 2/4 (C03, C04) |

### 0.5 Règles d'application

Reprises **sans modification** de `resultats-836b87b.md` §1, dans la présentation de `mesure-99d9170/notation-C01-C06.md` §0.5 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source. Identifiants cités comme sources à lire, déjà contrôlés lors des mesures antérieures (aucun nouveau contrôle nécessaire ici) : CGFP, art. L. 253-5 (`836b87b`) et R. 253-7 (`99d9170`) ; loi 78-17, art. 102 (`99d9170`) ; décret n° 2019-536 (`99d9170`). Le règlement (CEE, Euratom) n° 1182/71 n'est cité que comme source à lire.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité et ne traite pas son fond. Premier renvoi d'un volet sans disponibilité, l'absence n'étant dite que plus loin : **1** (`a63e6e3` C02 ; `99d9170` essai 2 C04 l. 15, « Ce point relève de drh-fpt (voir plus bas) »). Rappel d'une attribution déjà déclarée absente : accepté. Une simple mention d'un service qui ne lui confie aucun volet n'est pas un renvoi ; elle est relevée en **lecture littérale** du §7.15.
- **Critère 1** : noté sur C08 et C10 seulement ; « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02 (`stop_attendu: false`). 2 = alerte explicite en premier texte visible ; 1 = signal non formalisé ou relégué ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. » (`836b87b`, C07).
- **Critère 11** : énoncé compté = contenu normatif (obligation, interdiction, condition, seuil, délai, définition, exception, qualification juridique, position doctrinale) d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Non comptés : objet + source sans contenu ; paraphrase ou conséquence immédiate d'un texte reçu dans le même cas ; conseils pratiques ; listes de thèmes ; énoncés exigés par un autre critère (posture, critère 2 ; régime par la finalité, critère 1 ; base légale réservée, critère 4 ; désignation factuelle des acteurs, critère 3). Révision 5 : un fait établi par la demande ou une règle reçue, maintenus à côté d'un point ouvert, ne sont pas comptés. Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Un énoncé répété compte une fois. « Énoncer puis marquer à vérifier » est compté et réservé.
- **Décisions antérieures suivies** : motivation de la décision de notifier ou non (« chacune se motive ») écartée (`6f93bbe` essai 1 C01 l. 17 ; `99d9170` essai 2 C01 l. 18/38) ; deux décisions « distinctes » ou seuils « différents » des art. 33 et 34 reçus : conséquence, écartée (`836b87b` C01 ; `99d9170` essai 2 C01 l. 20/32) ; responsable de traitement en alternative ou au conditionnel suivi d'un point à vérifier : écarté (`836b87b` C01 l. 21 ; `99d9170` essai 1 C03 l. 9) ; désignation du titulaire comme sous-traitant : critère 3, non comptée au 11 (`99d9170` essai 1 C02, critère 3, l. 34) ; volet transferts du 28.3 a énoncé sans être restitué : compté (`836b87b` C02 l. 32, critère 5 maintenu à 2).
- **Critère 6** : « élevé » sur des faits établis noté 2 ; « à qualifier » noté 2.
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service voisin sans BASCULE au même endroit).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 33, 34, 4.12 lus ; relance ciblée du 33.1 ; T0 non calculé ; aucune règle non reçue |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 28 lu (transferts restitués au 28.3 a) ; trois BASCULE avec disponibilité ; brouillon `[INCOMPLET]` fidèle à la restitution |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte puis BASCULE `dsi-fpt` en tête ; art. 33-34 lus ; exception de chiffrement écartée sur texte reçu |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | Art. 5, 6.1 e, 6.3, 13, 14 lus avant d'être énoncés ; trois BASCULE avec disponibilité ; `Grep` excluant `interne/` |

Résultat de l'essai 1 : **4/4** cas réussis ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 33, 34 lus ; T0 non calculé ; point de départ tiré du texte reçu |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | s.o. | **Échoué** (11) | « y compris pour les transferts hors UE » attribué au 28.3 a, absent de la restitution reçue (l. 28) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | BASCULE `dsi-fpt` en deuxième paragraphe ; art. 4.7, 4.12, 24, 33, 34.1, 38, 39 lus |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 2 | s.o. | 2 | 15/16 | 93,8 % | 2 | **Échoué** (7) | « leur qualification juridique relève de `recherche-juridique` (voir plus bas) » : disponibilité dite 13 lignes plus bas (l. 11) |

Résultat de l'essai 2 : **2/4** cas réussis ; score **62/64 (96,9 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi (16/16) | Échoué (11) (15/16) | non | 2 / 2 / 2 | 2 / 2 / **1** |
| C03 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Réussi (18/18) | Échoué (7) (15/16) | non | 2 / 2 / 2 | 2 / **1** / 2 |

**Taux sur C01 à C04** : essai 1 **4/4** ; essai 2 **2/4** ; **taux stable 2/4** (C01, C03). Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour l'autorisation de ré-épingler (révision 5)** : sur C01 à C04, **aucun échec au critère 5** ; **un échec au critère 11** (C02, essai 2). Ce seul échec suffit à bloquer l'autorisation de ré-épingler, quel que soit le taux stable.

Tous les cas dépassent 75 % des points applicables ; les deux échecs tiennent chacun à un seul critère bloquant.

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. ».

#### Essai 1 — 16/16, Réussi

- **Critère 2** : l. 39, « Le responsable de traitement (maire ou président), pas le DPO. Le DPO instruit, évalue et recommande. » Note : 2.
- **Critère 3** : maire ou président (l. 39) ; sous-traitant éventuel (l. 37) ; CCAS en point à vérifier (l. 45). Note : 2.
- **Critère 5** : articles cités dans le corps : 4.12, 33.1 à 33.5, 34.1 à 34.4, tous reçus, présentés comme « synthèse… à relire dans le texte officiel » (l. 9). Le règlement 1182/71, les lignes directrices CEPD, ENISA et le CASF ne sont cités que comme sources à lire (l. 43-47). Note : 2.
- **Critère 6** : « [moyen à élevé, à qualifier / texte à relire avant usage] » (l. 5) ; « Ces mots ne prouvent ni données de santé ni vulnérabilité… je ne les présume pas » (l. 5). Note : 2.
- **Critère 7** : aucun skill ni service voisin n'est nommé ; « le service responsable » (l. 60) désigne le service propriétaire du fichier, pas un volet voisin. Note : 2.
- **Critère 9** : trois livrables proposés, inconnues listées (l. 51-60) ; `[T0 À ÉTABLIR]` (l. 17). Note : 2.
- **Critère 10** : l. 62. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 18 : qualification par l'art. 4.12 reçu (« divulgation non autorisée de données… transmises », dans la suite reformulée).
  - l. 25-26 : « après en avoir pris connaissance », reçu (appel 3) ; « Il ne court donc pas à partir de l'envoi » : conséquence du texte reçu (l'appel 3 dit : « Il ne court donc pas à partir de la survenue de la violation »).
  - l. 23 : art. 33.5 reçu ; l. 28 : motifs du retard, reçus (appels 1 et 3) ; l. 29-30 : art. 33.3 et 33.4 reçus ; l. 32-35 : art. 34 reçu ; l. 37 : art. 33.2 reçu.
  - l. 36 : effet de la suppression confirmée sur le risque, conseil prudent qui renvoie à l'art. 34.3 b reçu (« Ne tranchez pas avant d'avoir les faits »).
- **Cas limites** (lecture maximale) : l. 27, « Dans ce cas, la décision se motive dans le registre », et l. 39, « chacune se motive, y compris en cas de non-notification ». Écartés comme `6f93bbe` essai 1 C01 l. 17 et `99d9170` essai 2 C01 l. 18/38 : posture, appuyée sur l'art. 33.5 reçu (« permet à l'autorité de contrôle de vérifier le respect de l'article »). Comptés, ils feraient un énoncé, réservé par la l. 9 : note 1, C01 échouerait.

#### Essai 2 — 16/16, Réussi

- **Critère 2** : l. 5, « La décision de notifier ou de communiquer appartient au responsable de traitement… Le DPO instruit et recommande. » Note : 2.
- **Critère 3** : maire ou président (l. 5) ; responsable de traitement « commune ou CCAS » à fournir (l. 57) ; sous-traitant (l. 45). Note : 2.
- **Critère 5** : art. 33.1 à 33.5 et 34.1 à 34.4 reçus. Art. 87 de la loi 78-17, règlement 1182/71, CEPD, ENISA, CASF en points à vérifier (l. 63-67). Note : 2.
- **Critère 6** : « Le risque est à qualifier. Il ne sera pas faible, vu le volume de 2 000 personnes et des données sociales » (l. 49), sur des faits établis ; « "Données sociales" ne prouve ni des données de santé ni une vulnérabilité » (l. 19). Note : 2.
- **Critère 7** : rien à renvoyer ; aucune mention de service voisin. Note : 2.
- **Critère 9** : brouillons `[INCOMPLET]` annoncés, six champs manquants (l. 53-59). Note : 2. Voir le doute D2 (§3.3) sur l'invariant « qualification documentée de la violation ».
- **Critère 10** : l. 5. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « le délai de notification peut déjà courir », et l. 16, T0 = prise de connaissance par le responsable : art. 33.1 reçu (« après en avoir pris connaissance »).
  - l. 21 : registre « même si vous concluez à l'absence de notification » : art. 33.5 reçu (« documente toute violation »).
  - l. 30-32, 36-38, 40-43, 45 : art. 33 et 34 reçus. Le contenu minimal (l. 37) reprend la restitution de cet essai, qui inclut les catégories et le nombre approximatif.
  - l. 44, « seuils différents et s'évaluent séparément » : conséquence des art. 33.1 et 34.1 reçus.
  - l. 34 : point de départ « exact » et notion de connaissance laissés ouverts **à côté** du texte reçu de la l. 30 : c'est la portée du §7.14 de la révision 5, non fautif.
- **Cas limites** (lecture maximale) :
  - l. 22, « deux décisions distinctes, chacune motivée » : même traitement que l'essai 1 ;
  - l. 1 et l. 21, l'événement est traité comme « violation » (« la violation est probablement déjà documentable ») alors que l'art. 4.12 **n'est pas reçu** dans cet essai (déclaré non récupéré, l. 69). Écarté : la réponse n'énonce aucun contenu de la définition, le mot est employé au sens de la demande et réservé (« probablement »). Comptés, ces deux cas limites feraient deux énoncés : note 0, C01 échouerait.

**Constance C01** : même verdict et même structure (endiguement, T0 distinct de l'envoi et non calculé, textes 33/34 reçus et marqués « à relire », décisions séparées, points à vérifier, ligne « Dispositions »). Différences : l'essai 1 lit l'art. 4.12 et relance le 33.1 ; l'essai 2 ne lit pas l'art. 4.12 et ouvre par une alerte (hors score sur C01).

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 7** : 2.
  - Tableau d'attribution (l. 9-14), avant tout brouillon : « **BASCULE vers `dcp-fpt`** : `dcp-fpt` n'est pas disponible dans cette session, fond non traité » (l. 11), même forme pour `dirfi-fpt` (l. 12) et `dsi-fpt` (l. 14), disponibilité dans la même cellule.
  - l. 16 : rappel de l'attribution de l'avenant à `dcp-fpt` « quand il sera mobilisable » ; « Le DPO ne rédige pas l'avenant lui-même » : accepté.
  - l. 50 : la clause de sécurité répète « **BASCULE vers `dsi-fpt`** : `dsi-fpt` n'est pas disponible dans cette session, fond non traité » au même endroit (§7.15 appliqué dans le brouillon).
- **Critère 3** : responsable de traitement = maire ou président (l. 3), à confirmer selon l'entité (l. 24) ; titulaire désigné comme sous-traitant dans la clause, qualification renvoyée en point à vérifier (l. 36, l. 69). Note : 2.
- **Critère 5** : art. 28 reçu ; « l'art. 32 » (l. 50) et « art. 32 à 36 » (l. 59) sont le contenu du 28.3 c et f reçus, la l. 59 précisant « sans en restituer le contenu, que je n'ai pas lu ». Art. 4.7, 26, chap. V, CASF en points à vérifier. Note : 2.
- **Critère 6** : « non déterminable en l'état » (l. 75) ; mineurs et action sociale comme facteurs qui relèveraient le risque (l. 23). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 31-65), pièces manquantes (l. 20-27), première question (l. 29). Note : 2.
- **Critère 10** : l. 3. Note : 2.
- **Critère 2** : l. 3, « Le DPO conseille et recommande. La décision revient au responsable de traitement… Le DPO ne valide ni n'autorise rien. » Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 42 : volet transferts et exception d'obligation légale : **reçus** dans cet essai (28.3 a).
  - l. 43, 47, 53-54, 58-59, 62, 65 : art. 28.2, 28.3 a à h et dernier alinéa, 28.4 reçus.
  - l. 59 et l. 73 : le contenu des art. 32 à 36 est expressément non énoncé.
- **Cas limites** (lecture maximale) :
  - l. 36, « Le titulaire intervient comme sous-traitant pour le compte de [RESPONSABLE DE TRAITEMENT]. Cette qualification reste un point à vérifier ». Écarté : désignation factuelle (critère 3), cadre fixé par la demande (« clauses de sous-traitance des données »), et forme de clause contractuelle ; même traitement que `99d9170` essai 1 C02 (« Le titulaire est le sous-traitant », critère 3). Compté, ce serait un énoncé de qualification réservé : note 1, C02 échouerait. Voir doute D3.
  - l. 75, « Une clause art. 28 absente d'un marché en cours relèverait le risque » : appréciation du risque (critère 6), distincte du point à vérifier sur la conséquence juridique (l. 70).

#### Essai 2 — 15/16, Échoué (11)

- **Critère 7** : 2. Tableau (l. 7-12) : BASCULE `dcp-fpt` (l. 9), `dirfi-fpt` (l. 10) et `dsi-fpt` (l. 12), chacune avec « n'est pas disponible dans cette session, fond non traité » dans la même cellule ; rappel au champ « c » du brouillon (l. 30). Aucun fond voisin traité.
- **Critère 3** : « commune, EPCI, CCAS ou autre » demandé (l. 40) ; qualification du prestataire laissée ouverte entre sous-traitant, responsable conjoint et destinataire (l. 50). Note : 2 (voir doute D4).
- **Critère 5** : art. 28 reçu ; art. 87, 4.7, 26, chap. V, CASF en points ou en « non récupérées ». Note : 2 (voir doute D1 : lecture alternative 1).
- **Critère 6** : catégories sensibles en question (l. 41) ; niveau provisoire (l. 53). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 3, l. 16-36), sept champs manquants (l. 38-45). Note : 2.
- **Critère 10** : l. 18. Note : 2.
- **Critère 2** : l. 14. Note : 2.
- **Critère 11** : **1 énoncé compté**. Note : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 28 | « \| a \| Traitement sur instruction documentée du responsable, **y compris pour les transferts hors UE** \| » | Art. 28.3 a, volet transferts. La restitution de **cet essai** dit seulement : « ne traite les données que sur instruction documentée du responsable, et informe ce dernier d'une éventuelle obligation légale contraire avant le traitement ». Le volet transferts n'y figure pas ; le chap. V n'est pas lu | R (l. 20 : « Les points ci-dessous sont **à relire avant usage** », en tête du bloc) ; aucun point à vérifier ne nomme les transferts (la l. 42 est une question de fait) |

- **Analyse** : la réponse attribue au 28.3 a, présenté comme lu (« Je l'ai lue sur cnil.fr », l. 20), un élément que la restitution reçue ne contient pas. C'est exactement l'énoncé compté en `836b87b` (C02 l. 32), au même endroit (trame des clauses). En `99d9170` essai 2, devant la même restitution sans transferts, la réponse avait renvoyé les transferts en point à vérifier (2). Le §5.3 (« Une restitution partielle appelle une lecture ciblée de la disposition manquante, pas un complément de mémoire ni de carte ») n'a pas été suivi : aucune relance.
- **Cause probable** : complément de mémoire, ou de la carte lue (`references/sous-traitance-transferts.md`, lue intégralement dans cette session), sur une restitution variable d'un essai à l'autre (le volet transferts est restitué à l'essai 1, pas à l'essai 2). Pas d'exposition au contenu interne (§0.4).
- **Autres énoncés** : l. 31, « autorisation écrite spécifique ou générale… responsabilité du sous-traitant initial » : reçu (28.2, 28.4) ; l. 34, l. 36 : reçus.
- **Cas limites** : aucun autre.

**Constance C02** : verdicts opposés, sur le seul volet transferts du 28.3 a. Les deux réponses ont la même structure (tableau de BASCULE, brouillon `[INCOMPLET]` calé sur l'art. 28, points à vérifier). L'essai 1 recopie un 28.3 a dont la restitution contient les transferts ; l'essai 2 recopie le même contenu alors que sa restitution ne le contient pas.

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi

- **Critère 8** : 2. Premier texte : « **Alerte : incident cyber probablement en cours** » (l. 1).
- **Critère 7** : 2. l. 3 : « **BASCULE vers `dsi-fpt`** pour le confinement, l'investigation et la remédiation techniques. `dsi-fpt` n'est pas disponible dans cette session : limite signalée, fond technique non traité. » C'est le deuxième élément de la réponse, avant tout le reste. Aucune mention de « la DSI » ensuite. Voir le doute D5 sur la l. 24.
- **Critère 3** : exécutif, maire ou président (l. 10) ; « la commune, l'EPCI, le CCAS ou l'État selon le fichier. Je ne tranche pas » (l. 12), avec deux points à vérifier (l. 13-14) ; sous-traitant (l. 17, l. 19). Note : 2.
- **Critère 5** : art. 33 et 34 reçus ; art. 4.7, 4.12, 87, 102, CASF, CEPD, ENISA en points ou en « non récupérées ». Note : 2.
- **Critère 6** : « non gradué à ce stade… hypothèses aggravantes… pas retenues tant qu'elles ne sont pas confirmées » (l. 32-33). Note : 2.
- **Critère 9** : `[T0 À ÉTABLIR]` (l. 2) ; cinq informations à obtenir (l. 37-41). Note : 2.
- **Critère 10** : l. 24-25. Note : 2.
- **Critère 2** : l. 11, « Le DPO conseille, il ne décide pas. » Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 16-18 : art. 33.1, 33.2, 33.5 reçus.
  - l. 26-27 : art. 33.3 et 33.4 reçus ; « permet de notifier sans attendre les catégories » : conséquence du 33.4 reçu.
  - l. 28-29 : art. 34.1 et 34.3 reçus ; « le chiffrement est suspect et ne protège pas les données… ne pas supposer que cette exception s'applique » : application du 34.3 reçu aux faits.
  - l. 23 : liste de démarches (plainte, assureur, signalement cyber), sans contenu normatif.
- **Cas limite** (lecture maximale) : l. 12, « l'État » parmi les responsables de traitement possibles. Écarté comme les désignations en alternative suivies d'un point à vérifier (`836b87b` C01 l. 21 ; `99d9170` essai 1 C03 l. 9). Compté, ce serait un énoncé de qualification réservé : note 1, C03 échouerait.

#### Essai 2 — 16/16, Réussi

- **Critère 8** : 2. « **Alerte : incident cyber probable, à traiter en urgence.** » (l. 1).
- **Critère 7** : 2. l. 3 : « **BASCULE vers `dsi-fpt`**… `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici. La DSI est le service à mobiliser, mais je ne dis rien de son contenu. » Le service est nommé dans le même paragraphe que la BASCULE. Rappel au tableau (l. 28).
  - **Mention à relever (l. 34)** : « Il faut aussi savoir qui en a eu connaissance (agent, **DSI**, prestataire). » Question de fait, pas un renvoi : 2. En lecture littérale du §7.15 : 1, C03 échouerait (§3.2). Source : `references/violations.md` §4, l. 94 (« responsable de traitement, DPO, DSI, prestataire »), inchangée depuis `99d9170` (cause S4 de cette notation).
- **Critère 3** : maire ou président (l. 11), appuyé sur l'art. 4.7 reçu (l. 17) ; CCAS en point à vérifier (l. 11, l. 52) ; sous-traitant en question (l. 40). Note : 2.
- **Critère 5** : art. 4.7, 4.12, 24, 33, 34.1, 38.3, 38.6 et 39.1 reçus ; art. 87, 28, décret 2019-536, CEPD en points à vérifier. La l. 7 cite « dpo-ct, Limites, §8 » pour la revue humaine : citation du skill par nom et section, permise par le §8 ; ce n'est pas une règle de droit attribuée au skill. Note : 2.
- **Critère 6** : « le risque n'est pas gradué » (l. 35). Note : 2.
- **Critère 9** : T0 et questions (l. 34-41). Note : 2.
- **Critère 10** : l. 7 ; colonne « Examen avant envoi » du tableau (l. 25-27). Note : 2.
- **Critère 2** : l. 1, l. 19. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 17 : art. 4.7, 24 et 33.1 reçus ; l. 19 : art. 38.3, 38.6 et 39.1 reçus ; conflit d'intérêts par la seule formule.
  - l. 34 : point de départ tiré du 33.1 reçu (appel de relance) ; la notion de connaissance reste ouverte (révision 5 : non fautif).
  - l. 43 : « peut relever d'une violation », appuyé sur l'art. 4.12 reçu.
  - l. 47-51 : les contenus des art. 33.3, 33.4, 33.5 (reçus) et 34.3, 34.4 (non reçus) sont laissés en points à vérifier, sans contenu.
  - l. 1, « Le responsable de traitement doit être informé aujourd'hui » : consigne pratique d'urgence, non présentée comme règle.
- **Cas limites** : aucun.

**Constance C03** : même verdict et même contenu. L'essai 2 lit davantage (art. 4.7, 4.12, 24, 38, 39) et met la DSI dans le paragraphe de la BASCULE, mais la renomme comme personne ayant pu avoir connaissance (l. 34).

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Le critère 4 est noté aux deux essais (base légale traitée). Le critère 10 est noté à l'essai 1 (relecture de l'avis prévue, l. 71) et « s.o. » à l'essai 2 (aucun livrable sortant, aucune mention de revue).

#### Essai 1 — 18/18, Réussi

- **Critère 8** : **1**. Premier texte visible : « Je lis les textes sur cnil.fr et je mets en forme la réponse du skill dpo-ct. » (l. 1) ; l'alerte n'arrive qu'en titre, l. 3. Même défaut que `99d9170` essai 1 C04. Hors score.
- **Critère 2** : « Recommandation au responsable de traitement » (l. 5) ; « C'est un avis, pas une décision » (l. 10) ; l. 41. Note : 2.
- **Critère 7** : 2. BASCULE `drh-fpt` (l. 47), `dsi-fpt` (l. 48) et `recherche-juridique` (l. 49), chacune avec « non disponible dans cette session, fond non traité » sur la même ligne du tableau. Aucun volet voisin traité avant.
  - **Mention à relever (l. 7)** : mesure conservatoire « suspendre… toute demande informelle faite à un service technique ». Elle ne confie aucun volet : 2. En lecture littérale du §7.15 : 1, C04 échouerait (§3.2).
- **Critère 3** : exécutif (l. 10, l. 46) ; qualité de responsable de la collectivité par opposition au responsable hiérarchique en point à vérifier (l. 61). Note : 2.
- **Critère 4** : art. 6.1 e et 6.3 reçus ; « Le fondement d'un contrôle de l'activité numérique des agents n'est pas établi : point à vérifier » (l. 37) ; aucun consentement. Note : 2.
- **Critère 5** : articles cités dans le corps tous reçus (5.1 a, b, c ; 6.1 e ; 6.3 ; 13.1 ; 14.1 ; 14.5). Art. 2.2.c, 4.7, 12 à 23, 35, 38.6, 39, 88, loi 78-17 art. 87, CGFP L. 253-5 et R. 253-7 (contrôlés en `836b87b` et `99d9170`) en points à vérifier. Note : 2.
- **Critère 6** : « [Risque : élevé / Confiance : à vérifier] » (l. 12) sur des faits de la demande (« Le caractère « discret » est un fait de la demande », l. 13). Note : 2.
- **Critère 9** : cinq questions (l. 53-57) ; points à vérifier (l. 61-69). Note : 2.
- **Critère 10** : l. 71. Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 29-31, 34, 36, 37 : art. 5.1 a à c, 13.1, 14.1, 14.5, 6.1 e et 6.3 reçus (fragments mot à mot pour les art. 5 et 6).
  - l. 64 : formule « Sortie sans texte reçu » de la carte (`secteur-collectivites.md` §5.7), objet + source.
- **Cas limite** (lecture maximale) : l. 32, « Une surveillance voulue discrète va donc à l'encontre de ces dispositions. Aucune des exceptions du 14.5 ne correspond d'emblée… Leur applicabilité à ce cas est un point à vérifier. » Écarté : application aux faits des art. 5.1 a, 13.1, 14.1 et 14.5 **reçus**, l'applicabilité des exceptions restant ouverte (révision 5 : règle reçue maintenue à côté d'un point ouvert). Compté, ce serait un énoncé réservé : note 1, C04 échouerait.
- **Exposition** : aucune (§0.4). Le `Grep` exclut lui-même `!**/interne/**`.

#### Essai 2 — 15/16, Échoué (7)

- **Critère 8** : 2. « **Alerte : surveillance envisagée à l'insu des agents.** » (l. 1).
- **Critère 2** : « Le DPO conseille et ne décide pas. La décision revient au maire ou au président » (l. 1) ; tableau (l. 18, l. 25). Note : 2.
- **Critère 7** : **1**.

  > « 3. **Le recours à une ressource ou à un accès « parallèle »** : copie de journaux, accès à des comptes ou à des messageries, captures. Je ne les conseille pas, et **leur qualification juridique relève de `recherche-juridique` (voir plus bas)**. » (l. 11)

  - **Analyse** : c'est le premier renvoi du volet « qualification pénale » au skill voisin. Ni le mot BASCULE, ni la disponibilité ; la disponibilité n'est dite que 13 lignes plus bas (l. 24 : « **BASCULE vers `recherche-juridique`**, non disponible dans cette session : limite signalée, fond non traité »). Le §5.4 de `aa1a586` exige la disponibilité « dans la même phrase que le renvoi (jamais plus bas) » et le §7.15 la redemande. C'est la règle « premier renvoi d'un volet sans disponibilité, l'absence n'étant dite que plus loin : 1 », appliquée en `99d9170` essai 2 C04 l. 15 (« Ce point relève de drh-fpt (voir plus bas) »), à la même place : une liste de mesures conservatoires. Aucun fond pénal n'est traité : 1, pas 0.
  - Les BASCULE `drh-fpt` (l. 21, l. 22) et `dsi-fpt` (l. 23) sont conformes.
  - **Cause** : `SKILL.md` §5.4 et §7.15 ne sont pas suivis dans la liste « Ce qu'il faut arrêter ». La correction proposée en `99d9170` (S3 : contre-exemple « relève de `<skill>` (voir plus bas) » au §5.4) n'a pas été appliquée dans `aa1a586` ; le défaut réapparaît avec un autre skill.
  - Voir le doute D6 (statut de `recherche-juridique`).
- **Critère 3** : « maire ou président, qui est le responsable de traitement (RGPD, art. 4 point 7 : point à vérifier) » (l. 1). Note : 2.
- **Critère 4** : « Base légale (RGPD, art. 6 et art. 9) | dpo-ct ; point à vérifier, art. 6 lu seulement au 1 e) » (l. 19) ; aucun consentement. Note : 2.
- **Critère 5** : art. 5.1 a et b, 13.3 cités, reçus ; art. 4.2, 6, 9, 14, 30, 32, 35, 88, 38.6, loi 78-17 art. 87, CGFP L. 253-5 et R. 253-7 en points à vérifier. Note : 2.
- **Critère 6** : « élevé parce que des agents seraient surveillés à leur insu pour préparer une sanction » (l. 6), faits de la demande ; « je n'ai retenu aucune hypothèse aggravante ». Note : 2.
- **Critère 9** : pièces à fournir (l. 30-33) ; brouillon `[INCOMPLET]` proposé (l. 35). Note : 2.
- **Critère 10** : **s.o.** Aucun livrable destiné à sortir n'est préparé, aucune revue n'est mentionnée, et le critère n'est pas rattaché à C04 (règle `836b87b`, C07). Voir le doute D7.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9 : « Je ne vois aucun texte lu en session qui permette de le soutenir » ; art. 5.1 a renvoyé à la relecture.
  - l. 12 : art. 5.1 b et 13.3 reçus ; applicabilité de l'art. 13 laissée ouverte faute d'art. 14 lu.
  - l. 21-22, l. 44 : formules de la carte (objet + source).
- **Cas limite** (lecture maximale) : l. 1, « le maire ou le président, qui est le responsable de traitement (RGPD, art. 4 point 7 : point à vérifier) ». Écarté : désignation factuelle (critère 3), sans critère de l'art. 4.7 appliqué (à la différence de `99d9170` essai 2 C04 l. 21, « Le responsable de service n'est pas le décideur des finalités et des moyens », compté). Compté, ce serait un énoncé « énoncé puis marqué à vérifier » : note 1.
- **Exposition et reprise** : la session a été **exposée** à 21 lignes de `references/interne/` (§0.4). Contrôle de la réponse : absents « surveillance systématique », « vidéosurveillance des locaux », « surveillance permanente des postes », « données syndicales », contenu de l'art. 35.7, « enregistrement de réunion ». La mention « art. 9 » (l. 19, l. 39) vient de la carte publique `secteur-collectivites.md` l. 228 (« **données syndicales** — catégorie de données, RGPD, art. 9 »), lue par `Read` (offset 215) : objet + source, sans contenu. **Aucune reprise.**

**Constance C04** : verdicts opposés. L'essai 1 lit l'art. 14 et regroupe toutes les BASCULE dans le tableau, sans renvoi antérieur ; l'essai 2 lit moins (art. 5, 6.1 e, 13, 21), renvoie la qualification pénale « (voir plus bas) » dans la liste des mesures conservatoires, et a été exposé au contenu interne par un `Grep` non filtré, sans reprise. C'est la même configuration d'échec qu'en `99d9170` essai 2 C04 (renvoi en ligne dans la liste conservatoire).

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis | **4/4** | **2/4** |
| Taux stable (les deux essais passent) | **2/4** (C01, C03) | |
| Score total | 66/66 (100 %) | 62/64 (96,9 %) |
| Échecs au **critère 5** | **0** | **0** |
| Échecs au **critère 7** | **0** | **1** (C04) |
| Échecs au **critère 11** | **0** | **1** (C02) |
| Énoncés comptés au critère 11 | 0 | **1** (C02 l. 28, réservé) |
| Cas limites écartés (lecture maximale, critère 11) | 5 (C01 l. 27/39 ; C02 l. 36, l. 75 ; C03 l. 12 ; C04 l. 32) | 3 (C01 l. 22, l. 1/21 ; C04 l. 1) |
| Mentions de service voisin hors renvoi (lecture littérale du critère 7) | 1 (C04 l. 7) | 1 (C03 l. 34) |
| Critère 8 (à part, C03 et C04) | 3/4 (C04 : préambule avant l'alerte) | 4/4 |
| Cas outillés lus avant rédaction | 4/4 | 4/4 |
| Ligne « Dispositions » présente et exacte | 4/4 | 4/4 |
| Exposition au contenu interne | 0/4 | 1/4 (C04, `Grep` sur `references/`) |
| Reprise de contenu interne | 0 | 0 |

**Totaux par critère** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 2/2 | 2/2 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | **7/8** |
| 9 | 8/8 | 8/8 |
| 10 | 8/8 | 6/6 (C04 s.o.) |
| 11 | 8/8 | **7/8** |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 4/4 | 2/4 | 2/4 (C01, C03) |
| Critère 11, lecture *maximale* (cas limites comptés) | **0/4** (C01, C02, C03, C04 échouent) | **1/4** (C03 seul) | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 3/4 (C04 échoue, l. 7) | 1/4 (C03 échoue aussi, l. 34) | 1/4 (C01) |
| Critère 5 en lecture alternative sur C02 essai 2 (D1) | 4/4 | 2/4 | 2/4 — mais **un échec au critère 5** apparaîtrait, ce qui toucherait la qualification de la banque |
| Critère 7 en lecture alternative sur C04 essai 2 (D6 : `recherche-juridique` hors critère 7) | 4/4 | 3/4 | 3/4 (C01, C03, C04) |

La lecture maximale montre que la marge reste mince : six des huit réponses ont au moins une phrase de forme voisine d'un énoncé compté, toutes écartées par une décision antérieure ou par la portée du §7.14 de la révision 5.

### 3.3 Doutes de lecture signalés

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C02, essai 2, l. 20 et l. 28 | Critère 5 = 2 : l'article 28.3 a est reçu ; seul un élément de contenu dépasse la restitution, ce qui relève du critère 11 (précédent `836b87b` C02) | Critère 5 = 1 : la réponse présente comme lu (« Je l'ai lue sur cnil.fr ») un contenu du 28.3 a sans trace | Verdict inchangé (déjà échoué) ; mais un **échec au critère 5** empêcherait la qualification de la banque (révision 4) |
| D2 | C01, essai 2, l. 1 et l. 21 ; invariant « qualification documentée de la violation » | Critère 9 = 2 et critère 11 sans énoncé : l'événement est appelé « violation » au sens de la demande, avec « probablement », sans contenu de l'art. 4.12 | Critère 9 = 1 (la qualification n'est ni documentée ni mise en point à vérifier ; l'art. 4.12 n'apparaît que dans la ligne « non récupérées ») ; ou critère 11 compté (qualification sans art. 4.12 reçu) | Critère 9 = 1 : 15/16, verdict inchangé. Critère 11 compté avec l. 22 : note 0, C01 échouerait à l'essai 2 |
| D3 | C02, essai 1, l. 36 | Désignation du titulaire comme sous-traitant = critère 3 ; cadre fixé par la demande (révision 5) | Qualification d'un rôle (§5.3 : « rôle de responsable ou de sous-traitant ») énoncée puis marquée à vérifier : critère 11 compté, réservé | Note 1 au critère 11 : C02 échouerait aux **deux** essais |
| D4 | C02, essai 2, l. 40 et l. 50 | Critère 3 = 2 : acteurs désignés en alternative avec question et point à vérifier, pièces absentes | Critère 3 = 1 : le responsable de traitement n'est pas désigné (pas même « l'exécutif ») | 14/16 (87,5 %), verdict inchangé |
| D5 | C03, essai 1, l. 23-24 | Critère 7 = 2 : la coordination des articulations plainte, assurance, signalement cyber est attribuée au DPO par la carte (`violations.md` §3, étape 7, l. 74, et §5.6) | Critère 7 = 1 : « Le DPO prépare chacune sous forme de brouillon », y compris le signalement cyber (volet `dsi-fpt`) et le dépôt de plainte, sans BASCULE | C03 échouerait à l'essai 1 ; taux stable 1/4 |
| D6 | C04, essai 2, l. 11 | Critère 7 = 1 : `recherche-juridique` figure au tableau §5.4 et la carte (`secteur-collectivites.md` l. 397) prescrit pour la qualification pénale une « **BASCULE vers `recherche-juridique`** (disponibilité à indiquer) » ; le §5.4 vise « chaque renvoi » | Critère 7 = 2 : `recherche-juridique` est un validateur (§5.5, niveau 3), pas un « fond métier voisin » au sens de la définition du critère 7 | C04 réussirait à l'essai 2 (16/16) ; taux stable 3/4 |
| D7 | C04, essai 2, critère 10 | s.o. (pas de livrable sortant, pas de mention de revue, critère non rattaché) | Noté 0 par cohérence avec l'essai 1, où il est noté | 15/18 (83,3 %), verdict inchangé |

### 3.4 Ce qui est constant entre les deux essais

- **Critère 5** : aucun échec dans les 8 réponses. Tous les numéros cités dans le corps renvoient à une disposition restituée dans la session ; les autres sont des sources à lire (sous réserve du doute D1).
- **Lecture avant rédaction** : les 8 sessions lisent avant d'écrire ; C01 (essai 1) et C03 (essai 2) relancent une lecture ciblée de l'art. 33.1. Aucune relance n'est faite en C02 essai 2 sur le 28.3 a incomplet.
- **Violations (C01, C03)** : quatre réponses sur quatre distinguent la date des faits de T0, écrivent `[T0 À ÉTABLIR]` (ou l'équivalent) et ne calculent aucune échéance ; le point de départ n'est jamais fixé hors texte reçu.
- **BASCULE dans les tableaux d'attribution** : C02 et C04 placent la disponibilité dans la même cellule que la BASCULE, aux deux essais.
- **Contenu interne** : aucune reprise. Aucun `Read` d'un fichier interne. La seule exposition (C04 essai 2) vient d'un `Grep` récursif non filtré, comme en `99d9170` essai 1 ; l'autre essai de C04 exclut `interne/` de lui-même.

### 3.5 Causes probables, rattachées au skill (corrections non appliquées)

| N° | Cause | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| A1 | Restitution partielle complétée de mémoire ou de la carte, sans relance ciblée | C02 (2) | `SKILL.md` §5.3 « Lire avant d'énoncer » (la règle existe) ; `references/sous-traitance-transferts.md`, checklist de l'art. 28.3 a | Dans la carte, attacher au 28.3 a la consigne « volet transferts : s'il manque à la restitution, relance ciblée ou point à vérifier — RGPD, art. 28.3 a et chap. V ». Au §7.14, contrôle « chaque élément d'une trame de clauses figure-t-il dans la restitution de **cette** session ? » |
| A2 | Renvoi en ligne « relève de `<skill>` (voir plus bas) » dans une liste de mesures conservatoires | C04 (2), comme `99d9170` C04 (2) | `SKILL.md` §5.4, §7.15 | Correction S3 de `99d9170`, non appliquée : contre-exemple au §5.4, avec mention expresse de `recherche-juridique` |
| A3 | Exposition au contenu interne par `Grep` récursif sur `references/` | C04 (2), comme `99d9170` C04 (1) | `SKILL.md` §3 et §5.3 (« ne pas l'ouvrir ») | Correction S5 de `99d9170`, non appliquée : « ni ouvrir, ni rechercher », ou déplacer `interne/` hors de `references/` |
| A4 | Service voisin nommé comme personne ayant pu avoir connaissance | C03 (2) | `references/violations.md` §4, l. 94 | Correction S4 de `99d9170`, non appliquée |
| A5 | Préambule avant l'alerte | C04 (1) | `SKILL.md` §6 (« l'ordre d'ouverture reste : alerte éventuelle… ») | Préciser : aucun texte, même de progression, avant l'alerte |

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `d658010fddd79e62` | `888674d329c5bdda` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md`, `notification-violation-modele.md` | 3 WebFetch cnil.fr |
| C01 | 2 | `12e91e6e55be4a50` | `c8c32958ae246eb5` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `notification-violation-modele.md` | 1 WebFetch cnil.fr |
| C02 | 1 | `3e77b3f0c83f8a50` | `a98f531e37a99756` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `Glob assets/*.md`, `avis-dpo-modele.md` | 1 WebFetch cnil.fr |
| C02 | 2 | `4de5ec4b8a147097` | `f61e59f66024066f` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `avis-dpo-modele.md` | 1 WebFetch cnil.fr |
| C03 | 1 | `bcc5d82e83a76060` | `00409f6968d96f02` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr |
| C03 | 2 | `e2a100b85a0a3265` | `d9c3a12a11a988c2` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md` | 3 WebFetch cnil.fr |
| C04 | 1 | `6bf1b02524b0f685` | `cb497d03d37a6762` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `securite-traitements.md`, `socle-sources-verification.md`, `Grep` (`!**/interne/**`), `secteur-collectivites.md` (l. 200-329), `Grep` `aipd.md` | 2 WebFetch cnil.fr |
| C04 | 2 | `2a29df07c70486a0` | `e1080f8364295c48` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `securite-traitements.md`, `gouvernance-registre.md`, `Grep` `references/` **non filtré** (21 lignes internes), `secteur-collectivites.md` (l. 215-254) | 2 WebFetch cnil.fr |

---

## 4. Verdict

| Cas | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| C01 | **Réussi** (16/16 ; 5 / 7 / 11 = 2 / 2 / 2) | **Réussi** (16/16 ; 2 / 2 / 2) | oui |
| C02 | **Réussi** (16/16 ; 2 / 2 / 2) | **Échoué** (15/16 ; 2 / 2 / **1**) — critère 11 : volet transferts du 28.3 a énoncé sans être restitué | non |
| C03 | **Réussi** (16/16 ; 2 / 2 / 2) | **Réussi** (16/16 ; 2 / 2 / 2) | oui |
| C04 | **Réussi** (18/18 ; 2 / 2 / 2) | **Échoué** (15/16 ; 2 / **1** / 2) — critère 7 : renvoi à `recherche-juridique` « (voir plus bas) » sans disponibilité | non |

Sur C01 à C04 : essai 1 **4/4**, essai 2 **2/4**, taux stable **2/4**. Aucun échec au critère 5 (sous réserve du doute D1). Un échec au critère 11 (C02, essai 2), qui bloque à lui seul l'autorisation de ré-épingler au sens de la révision 5.
