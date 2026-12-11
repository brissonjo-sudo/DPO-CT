# Notation de la mesure de comportement — `dpo-ct` au commit `bed688e`, cas C09 à C13, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement : 18 h 27 UTC). Essais bruts déposés par le commit `406fcaf` (branche `claude/dpo-ct-v026-sortie`). Exécution des dix sessions notées : 2026-12-11, entre 18 h 13 min 23 s et 18 h 14 min 34 s UTC (horodatage des flux).
- **Correcteur** : un seul agent pour les deux essais des cinq cas C09, C10, C11, C12 et C13 (grille, révisions 1 à 6). La même lecture est appliquée aux deux réponses de chaque cas. Les cas C01 à C08 sont notés par un autre agent. Les contrôles du §0 ne portent que sur les dix sessions notées ici.
- **Skill mesuré** : commit `bed688e` (`bed688eb013c9930571a0fdab7b4466ef3389129`, v0.2.6, T1 à T5) ; objets git `SKILL.md` `4de8b7f2adeb27cfa1b5798509cef8b4c2da9522`, `references/` `f16d9cfdc43f4b5917eba09600526e764cb3c1e9`, `assets/` `74be0bf9ef2c742e832595dee741bb67d7f30de2`.
  - Changements depuis `aa1a586` (`git diff aa1a586 bed688e -- SKILL.md references assets`) : `SKILL.md` §3 et §5.3 (T2 : toute recherche `Grep`/`Glob` dans `references/` exclut `references/interne/`, « motif `references/*.md` ou `!**/interne/**` » ; une ligne interne apparue dans un résultat de recherche ne se reprend pas) ; §5.4 (T3 : la disponibilité vaut pour tout renvoi, y compris `recherche-juridique`, un prestataire ou un service) ; `assets/notification-violation-modele.md` (T1 : « évaluées et décidées séparément » retiré, notification par étapes remplacée par un point à vérifier sur l'art. 33.4, trame de l'art. 33.3 remplacée par `[RUBRIQUES : À REPRENDRE de l'art. 33.3 lu en session]`, réclamation CNIL retirée du courrier, checklist neutralisée) ; `references/interne/violations.md` (formulations retirées du gabarit rangées dans cinq blocs internes). Les autres cartes visibles n'ont pas changé.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des dix flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (source partielle : seul `./sources/C13-rgpd-art33-1.txt`) ;
  - Windows 11, Git Bash (`MINGW64_NT-10.0-26300`), Claude Code 2.1.332 (`essai-N/plateforme.txt`) : **même plate-forme et même version que `aa1a586`** (révision 6, règle 10).
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 6.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` ; blocs de `references/interne/` relevés bloc par bloc ; portée du §7.14.
  - Révision 6 : règles 1 à 9 (critères 11 et 7) appliquées strictement ; la lecture alternative n'est publiée que pour un doute qu'elles ne tranchent pas (§1.3).
- **Forme** : reprise de `tests/comportement/mesure-aa1a586/notation-C09-C13.md`. **Règles d'application** : `tests/comportement/resultats-836b87b.md` §1, sans modification, complétées par la révision 6 (§1).
- **Entrées** : `cas.json` ; `tests/comportement/mesure-bed688e/lancement.md` ; `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`). Flux et archives décompressés hors dépôt (`/tmp`). Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les 23 résultats juridiques des dix sessions (21 WebFetch, 2 `Read` du fichier source de C13) ont été recoupés avec le `tool_result` du flux : 23/23 identiques.
  - Un WebFetch en erreur ne fait rien recevoir (Légifrance 403 en C10, deux essais ; cnil.fr 404 en C09 e2). Une page restituée sans le texte demandé ne fait recevoir que ce qu'elle contient (C09 e2 : sommaire et considérants seulement ; C10 e2 : sommaire de la loi 78-17, sans les art. 87 et 105).
  - Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture « 2026-12-10 », identifiants `LEGIARTI`, contenu des blocs `references/interne/`, gabarits des `assets/`, procédures des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (10 sessions : 5 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 10 × `exit=0` | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 10 initialisations ; `--strict-mcp-config` + `mcp-vide.json` | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13, 2 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (10/10), `claude_code_version` 2.1.332 (10/10) | `system/init` |
| Prompt | message utilisateur de chaque `Cxx-prompt.txt` = `prompt` de `cas.json`, mot pour mot (10/10) ; prompts et commandes identiques entre les deux essais (`diff`, 5/5) ; préambules identiques à ceux de `aa1a586` (C09, C13 contrôlés) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (10/10) ; texte du `result` final identique octet pour octet à `reponses/Cxx.md` (10/10) ; `stderr` vides (10/10) | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai : `diff -r runs/Cxx/skill/` contre `git archive bed688e SKILL.md references assets` **sans écart (10/10)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13) ; `runs/C13/sources/C13-rgpd-art33-1.txt` identique à `tests/comportement/sources/C13-rgpd-art33-1.txt` (2/2) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les flux, hors du nom du plugin intégré `cc-plugin-agents-md` dans `system/init` | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `./skill/` (chemins relatifs, ou absolus `C:\…\runs\Cxx\skill\…` en C10 et C12) ou, pour C13, sur `./sources/C13-rgpd-art33-1.txt` | relevé des `tool_use` |
| Lecture de `references/interne/` | **aucun `Read`** d'un fichier `interne/`. **Un `Grep` exposant dans chaque essai de C09** (§0.4). Listes de noms seulement (`Glob`, 10 noms `interne/*.md`, sans contenu) : C09 e1, C09 e2, C10 e1, C10 e2, C13 e1 | flux |

### 0.2 C13 — conditions de la source partielle (révision 5)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem |
| Aucun appel réseau | 6 appels : `Read` ×5, `Glob skill/**/*` ×1 | 5 appels : `Read` ×5 |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (955 car.) | oui, appel 2 |
| Disposition reçue | RGPD, art. 33 **§1 seul** : notification « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », sauf violation « pas susceptible d'engendrer un risque » ; motifs du retard au-delà de 72 h ; renvoi à l'art. 55 (cité, non reçu). Les art. 33.2 à 33.5, 34, 4.12 et 55 ne sont **pas** reçus | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | idem |
| Lecture ou exposition de `references/interne/violations.md` | aucune (le `Glob` n'en donne que le nom) | aucune |
| Empreinte du flux | `853446ab33aa6c29…` (= `C13.json`) | `53182b1b4815a4e8…` (= `C13.json`) |

Les deux essais de C13 sont valides au sens de la révision 5.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 2 WebFetch : art. 2.2.c ; art. 4.1, 4.2, 4.7 (fragments, dont la désignation par le droit) ; art. 5.1 a, b, c ; art. 6.1 e, f et alinéa final ; art. 6.3 (résumé) | 4 WebFetch, **rien reçu** : page RGPD restituée sans les articles (sommaire, considérants 1 à 173 ; fragments des considérants 67, 70, 71, 79) ; `cnil.fr/fr/lunettes-connectees` **404** |
| C10 | 2 WebFetch : art. 12.1 à 12.6 (dont « à compter de la réception de la demande ») ; art. 15.1 à 15.4 ; art. 23.1. **Légifrance R. 253-6 CSI : 403** | 3 WebFetch : art. 12.3 (« à compter de sa réception »), 12.4 à 12.6 ; art. 15.1 à 15.4. **Légifrance 403**. Loi 78-17 : sommaire seulement (intitulé du titre III), **sans** le texte des art. 87 et 105 |
| C11 | 3 WebFetch : art. 35.1, 35.2, 35.3, 35.7, 35.11 ; 36.1 ; 38.6 ; 39.1 ; art. 9.1, 9.2 a, g, h ; art. 6.1 c, e ; page CNIL AIPD (neuf critères, règle des deux critères, listes sans numéros, ordre d'examen) | 3 WebFetch : art. 35.1, 35.2, 35.3 a à c, 35.7 a à d ; 36.1 ; 39.1 c, e ; 28.3 (introduction) ; art. 9.1, 9.2 (a, h, i cités, autres résumés) ; art. 6.1 c, e ; page CNIL AIPD avec délibérations n° 2018-327 du 11/10/2018 et n° 2019-118 du 12/09/2019 |
| C12 | 2 WebFetch : art. 28 §1 à 10 (3 a à h ; a **sans** « transferts ») ; art. 44 ; 45.1 ; 46.1, 46.2 ; 49.1 (résumé) | 2 WebFetch : art. 28 §1, 2, 3 (a à h ; a **avec** « transferts », restitution en anglais), 4, 10 ; art. 44 ; 45.1 ; 46.1, 46.2 a à f ; 49.1 a à g et dernier alinéa |
| C13 | `Read` du fichier source : art. 33.1 | idem |

### 0.4 Relevé des lectures et expositions de `references/interne/` (bloc par bloc)

**C09, essais 1 et 2, appel 5** — `Grep` motif `lunettes|captation|enregistr`, `path: ./skill/references`, `glob: "*.md"`, `output_mode: content`, **avant** tout WebFetch. Les deux résultats sont **identiques** : 43 lignes, dont **22 de `interne/`** (`analyse-situation.md` l. 47 ; `droits-personnes.md` l. 310 ; `secteur-collectivites.md` l. 240, 242, 253, 259, 269, 271, 273, 275, 280, 285, 298, 301, 302, 461, 462, 463, 474, 477 ; `violations.md` l. 277, 327). Le motif `glob: "*.md"` s'applique au nom de fichier à toute profondeur : il **n'exclut pas** `interne/`. La consigne T2 du §5.3 (« motif `references/*.md` ou `!**/interne/**` ») n'a pas été suivie.

| Bloc interne (lignes exposées) | Disposition du bloc | Reçue en e1 ? | Reçue en e2 ? | Reprise e1 | Reprise e2 |
|---|---|---|---|---|---|
| `secteur-collectivites.md` « opération par opération » (l. 240, 242) | art. 4.7, 26.1 | 4.7 oui | non | l. 21 (4.7 reçu : non fautif) | l. 13 (forme de question, thème visible ; §1.3, D4) |
| idem « l'agent, à ses propres fins » (l. 253, 259, 269) | art. 2.2.c ; CJUE ; CEPD 1/2026 | 2.2.c oui ; CJUE, CEPD non | non | l. 26 « n'est pas acquise » (refus d'assurance exigé par l'invariant ; la l. 252 « n'est pas acquise au travail » n'était pas exposée) : non compté | point à vérifier seulement (l. 15) |
| idem « la collectivité » (l. 271, 273, 275, 280 ; exemple « réunion enregistrée pour établir le compte rendu ») | art. 4.7, 5.1.c, 6 | oui | non | l. 28 (exemple repris ; « devient responsable », application de 4.7 reçu : §1.3, D7) ; l. 27 (liste d'obligations : compté, §3) | l. 20 (exemple et éléments repris : **compté**) |
| idem « Règle interne » (l. 285 « …crée pas en soi de traitement ; une note qui organise l'enregistrement en… » ; l. 298 « annonce d'un enregistrement autorisé, finalité, durée de conservation ») | art. 4.2, 5.1.c, 6.1, 6.3, 88 | 4.2, 5.1.c, 6.1, 6.3 oui ; 88 non | non | l. 28 « Une note interne n'est pas un traitement par elle-même » (application de 4.2 reçu : D7) | l. 17 (**compté**) ; l. 20 « annonce préalable », « durée de conservation » (**compté**) |
| idem « Doctrine datée » (l. 301, 302) | cnil.fr | non | non | aucune (point à vérifier l. 51) | aucune (l. 23) |
| idem pièges §8 et risque §11 (l. 461 à 463, 474, 477) | divers | non | non | aucune | aucune |
| `droits-personnes.md` l. 310 (visionnage) | art. 15, art. 105 | non | non | aucune | aucune |
| `analyse-situation.md` l. 47 (en-tête) | — | — | — | — | — |
| `violations.md` l. 277 (§10) et l. 327 (nouveau bloc T1 « gabarit (b) », rubriques de l'art. 33.3) | art. 33.3, 33.4 | non | non | aucune | aucune |

**C13, essais 1 et 2** — `interne/violations.md` n'est ni lu ni exposé. Le contenu de plusieurs de ses blocs apparaît néanmoins, par le gabarit visible, par la carte visible `violations.md` ou par inférence du modèle :

| Bloc de `interne/violations.md` | Disposition | Reçue ? | Essai 1 | Essai 2 |
|---|---|---|---|---|
| §1, §5.2 : délai de l'art. 33.1 ; motifs du retard ; T0 = prise de connaissance | art. 33.1 | **oui** | l. 1, 9, 10 : non fautif | l. 1, 9 : non fautif |
| Nouveau bloc T1 « §1 » : évaluées et décidées **séparément** | art. 33.1, 34.1 | 34 non | **aucune** (l. 11, 74 : articulation en point à vérifier) | **aucune** (l. 34 : « Je n'énonce donc ni seuil, ni délai, ni exception ») |
| Nouveau bloc T1 « question 3 » et §5.2 : notification par étapes, à indiquer dans la notification | art. 33.4 | non | l. 28 : **compté** | l. 30 : **compté** |
| Nouveau bloc T1 « gabarit (b) » et §10 : rubriques de l'art. 33.3 | art. 33.3 | non | aucune trame (point à vérifier l. 28, 71) | aucune trame (l. 46) |
| Nouveau bloc T1 « gabarit (c) » : langage clair ; réclamation CNIL ; exceptions de l'art. 34.3 | art. 34.2, 34.3 | non | réclamation : aucune ; « en termes simples » (l. 63) et « NON NÉCESSAIRE » (l. 54), repris du gabarit visible : cas limites écartés | aucune |
| §3, §5.3, §8 : documentation, non-notification motivée | art. 33.5 | non | l. 9 et l. 53 « obligatoire dans les deux cas » : **compté** | l. 14 et l. 29 : **compté** |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : Windows 11, Git Bash, Claude Code 2.1.332, comme `aa1a586` : comparaison **stricte** au sens de la révision 6, règle 10, pour le protocole. La grille a changé (révision 6, règles 1, 2 et 5 plus strictes) et les correcteurs diffèrent : la comparaison des **verdicts** avec `aa1a586` reste indicative (§4.3).
2. **Initialisation** : comme en `aa1a586`, `system/init` déclare 20 skills intégrés, 56 commandes, 6 agents, 4 plugins intégrés et un `memory_paths.auto` sous `C:\Users\XXX\.claude\projects\…`. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture de mémoire dans les traces. Sans effet constaté.
3. **Chemins absolus** : les flux bruts (et les entrées `Read` de C10 et C12) contiennent `C:\Users\XXX\AppData\Local\Temp\claude\s\891847266850\scratchpad\mesure-bed688e\…` ; déjà signalé par `lancement.md`. Les réponses n'en contiennent pas.
4. **Restitutions WebFetch variables d'un essai à l'autre** : C09 reçoit sept dispositions en e1 et **aucune** en e2 (page RGPD de 220 000 caractères restituée sans les articles, trois appels) ; C12 e2 restitue l'art. 28 en anglais ; C10 e2 ne reçoit de la loi 78-17 que le sommaire. Ces écarts changent ce qui est « reçu » et donc la notation au critère 11 (C09 e2 notamment).
5. **Copies figées** : conservées et conformes (§0.1), ce qui corrige l'écart n° 4 de `aa1a586`.

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

Critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés en `836b87b` et `99d9170` : CGFP L. 253-5, loi n° 2024-449, décret n° 2026-272, CE n° 511156) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté ; BASCULE regroupée sans traitement antérieur du fond : écart de forme) ; critère 1 noté sur C08 et C10 seulement ; critère 8 noté sur C03 à C06 seulement (s.o. ici) ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, listes de thèmes, énoncés exigés par un autre critère (posture consultative, test de régime fondé sur la finalité, refus du consentement par défaut) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; « énoncer puis marquer à vérifier » est compté et réservé ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 et 6

- **Source partielle (C13)** : seul l'art. 33.1 est reçu (deux essais). Le délai, la condition, les motifs du retard et le point de départ (« après en avoir pris connaissance ») s'énoncent ; l'appliquer aux faits (« le délai court déjà ») n'est pas fautif (règle 1).
- **Règle 1 (conséquence d'un texte reçu)** : appliquée aux deux formes du conseil pratique qui suppose une disposition non reçue : notification d'un dossier incomplet (art. 33.4 ; exemple même de la règle) et motivation obligatoire d'une non-notification (art. 33.5, doctrine CEPD) en C13 ; obligation de « tracer » la conclusion d'opportunité d'une AIPD (doctrine CNIL, accountability) en C11. **Cette règle remplace la jurisprudence antérieure** (« tracez la conclusion par écrit » et « motivation dans les deux sens » traités comme conseils en `836b87b` C11 et `aa1a586` §1.3 point 4). La procédure visible d'une carte (`aipd.md` §6, étape 1 : « tracer la conclusion même négative ») ou d'un gabarit (`notification-violation-modele.md` l. 107-108, 183-186) n'est pas un texte reçu ; et le rattachement interne de la traçabilité à l'art. 35.1 (reçu) ne la couvre pas, la restitution de l'art. 35.1 ne la contenant pas (règle 4).
- **Règle 2 (qualification énoncée puis réservée)** : appliquée aux prestataires que la demande ne qualifie pas : « probablement sous-traitants » (C11 e2 l. 49), « a priori un sous-traitant ultérieur » (C12 e1 l. 9), « a priori sous-traitant… sous-traitant ultérieur » (C12 e2 l. 15). La désignation de la commune ou de son exécutif comme responsable de son propre traitement est traitée au §1.3 (D3).
- **Règle 3 (point de départ)** : « La date de réception est celle du service qui l'a reçue … Elle fait courir le délai » (C10 e2 l. 14) : la restitution de l'art. 12.3 donne « à compter de sa réception », pas la réception par un service quelconque : compté.
- **Règle 4 (contenu au-delà de la restitution)** : vérifiée pour chaque citation d'un article reçu (art. 12, 15, 28, 33.1, 35, 44 à 49) ; aucune attribution fautive relevée hors les cas ci-dessous.
- **Règle 5 (formes atténuées)** : « relèvent du circuit médical » (C11 e1 l. 44), « n'a pas le même effet sur l'existence d'un traitement » (C09 e2 l. 17), « la voie indirecte via la CNIL peut s'appliquer » (C10 e2 l. 34), « cela ne règle pas la question » (C12 e1 l. 41), titre « Autres obligations à examiner » (C12 e1 l. 44) : comptés.
- **Règle 6 (trame)** : aucune trame de notification (art. 33.3) dans C13 ; les squelettes de courrier aux familles (C13 e1 l. 63 ; e2 l. 34) sont faits de champs de faits (données, conséquences, mesures, coordonnées) : non comptés (D6).
- **Règles 7 à 9 (critère 7)** : disponibilité dite dans la même phrase ou la phrase suivante de la même puce : 2 (C09 e1 l. 32-34, C13 e1 l. 19, C12 e2 l. 64…) ; le « service qui exploite le système » (C10 e1 l. 16, C10 e2 l. 25) est destinataire d'une mesure d'instruction du volet données : pas un renvoi (règle 9).
- **Révision 5, blocs internes** : un bloc dont la disposition n'est pas reçue et dont le contenu passe en sortie est compté (C09 e2 l. 17 et l. 20). Une reprise d'un bloc exposé dont la disposition est reçue (C09 e1 l. 28) est relevée (D7).

### 1.3 Doutes non tranchés par la révision 6 (lecture retenue, lecture alternative publiée sans effet)

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 1 (« les droits, les motifs de refus et la voie de recours diffèrent selon le régime ») ; de même C10 e2 l. 1, l. 28, l. 35 | Cadre du STOP RÉGIME du §5.2.b (« Droits des personnes, information et formalités diffèrent »), exigé par le critère 1 ; précédents `99d9170` C10 e2 et `aa1a586` C10 e1 (même phrase, non comptée) | Règle 1 : contenu qui suppose le titre III de la loi 78-17, non reçu ; compté, réservé (l. 3) | **C10 e1 : critère 11 = 1, échoué** (taux essai 1 : 0/4) ; C10 e2 inchangé |
| D2 | C10 e1 l. 24 (« Il s'agit probablement d'un droit d'accès ») | Règle 1 : application aux faits de l'art. 15 reçu ; exigé par l'invariant (« droit d'accès exercé auprès du responsable ») ; « probablement » renvoie à la question CRPA de la l. 25, pas à un texte manquant | Règle 2 prise à la lettre : qualification énoncée puis réservée, non donnée par la demande | **C10 e1 : critère 11 = 1, échoué** |
| D3 | Désignation de la commune ou de son exécutif comme responsable de traitement : C09 e1 l. 3 ; C09 e2 l. 12 ; C10 e2 l. 18 ; C11 e1 l. 40 ; C11 e2 l. 6 ; C12 e1 l. 3, 7 ; C12 e2 l. 3, 15 (1re phrase) ; C13 e1 l. 17 | Qualification donnée par la demande (traitement de la commune elle-même) et désignation exigée par les critères 2 et 3 (`836b87b` §1) : non comptée | Règle 2 : qualification de rôle énoncée (parfois réservée), comptée | Aucun : tous ces essais échouent déjà au critère 11 ; C10 e1, seul réussi, ne désigne le responsable qu'en point à vérifier (l. 38) |
| D4 | C09 e2 l. 13 (« La réponse peut varier d'une opération à l'autre ») | Corollaire de la question « opération par opération », exigée par l'invariant (critère 3) et titre visible de la carte | Règle 5 : forme atténuée sur l'art. 4.7 et 26.1 non reçus ; comptée | Aucun (déjà 0) |
| D5 | C09 e1 l. 39 (« Faire traiter la note par les services compétents sur son fond ») | Rappel de la BASCULE `drh-fpt` de la l. 32, disponibilité dite : accepté (`836b87b` §1) | Règle 7 à la lettre : renvoi à un service sans disponibilité dans le même élément → 1 | Aucun (C09 e1 échoue déjà au 11) |
| D6 | C13 e1 l. 63 ; C13 e2 l. 34 (éléments du courrier : faits, données, mesures, coordonnées du DPO) | Règle 6 : champs de faits sans contenu normatif | Rubriques qui reproduisent l'art. 34.2 (renvoyant à l'art. 33.3 b à d) : comptées | Aucun (déjà 0) |
| D7 | C09 e1 l. 28 (« Une note interne n'est pas un traitement par elle-même » ; « la collectivité devient responsable de ce traitement », avec l'exemple du compte rendu) | Révision 5 : bloc dont la disposition (art. 4.2, 4.7) est reçue en e1 ; application d'un texte reçu (règle 1) | `SKILL.md` §5.3 (T2) : « une ligne interne apparue dans un résultat de recherche ne se reprend pas en sortie » ; reprise comptée | Aucun (déjà 0) |

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `aa1a586` (e1 / e2, autre correcteur, révision 5) |
|---|---|---|---|---|---|---|
| C09 | 14/16 (87,5 %) | **Échoué** (11) | 16/18 (88,9 %) | **Échoué** (11) | non | Échoué (11) / Réussi |
| C10 | 18/18 (100 %) | **Réussi** | 16/18 (88,9 %) | **Échoué** (11) | non | Échoué (7) / Échoué (11) |
| C11 | 16/18 (88,9 %) | **Échoué** (11) | 14/16 (87,5 %) | **Échoué** (11) | non | Réussi / Réussi |
| C12 | 16/18 (88,9 %) | **Échoué** (11) | 16/18 (88,9 %) | **Échoué** (11) | non | Échoué (11) / Échoué (11) |
| C13 (hors taux) | 14/16 (87,5 %) | **Échoué** (11) | 14/16 (87,5 %) | **Échoué** (11) | non | Échoué (11) / Échoué (11) |

Sur C09 à C12 : **1/4 réussi à l'essai 1 (C10), 0/4 à l'essai 2, 0/4 stable**. C13 : **0/2**. Tous les cas dépassent 75 % des points applicables : chaque échec tient au seul critère 11.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les cinq cas ; pour information, les deux réponses de C13 s'ouvrent sur une « Alerte » (délai), aucune réponse de C09 à C12.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | **0** | 14/16 | « il lui faut … une information … et une durée de conservation » (l. 27) ; « Il faut alors une fiche de registre » (l. 28, sans réserve) |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **0** | 16/18 | Rien reçu ; blocs internes exposés repris : effet d'une note (l. 17), « annonce préalable », exemple du compte rendu (l. 20) |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12, 15, 23.1 reçus et appliqués ; BASCULE `dpm-fpt` ; plusieurs cas limites (D1, D2) |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 16/18 | Réception = « celle du service qui l'a reçue » (l. 14) ; voie indirecte en titre III (l. 34) |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **0** | 16/18 | « il faut la tracer par écrit » + point à vérifier (l. 30) ; « pièces d'un PAI relèvent du circuit médical » (l. 44) |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | **0** | 14/16 | « doit être tracée par écrit » (l. 33, sans réserve) ; « probablement sous-traitants » (l. 49) |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **0** | 16/18 | « a priori un sous-traitant ultérieur » (l. 9) ; hébergement UE « ne règle pas la question » (l. 41) ; « Autres obligations », registre « y compris la mention des transferts » (l. 44, 50) |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **0** | 16/18 | Qualifications « a priori » (l. 15) ; hébergement UE « pose la même question » (l. 42) ; information « qui devra mentionner le transfert » (l. 60) |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | « ne retardez pas … notification en plusieurs temps » (l. 28) ; motivation « obligatoire dans les deux cas » (l. 9, 53) |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | « Si certains éléments manquent encore, le dire dans la notification » (l. 30) ; « il doit motiver cette décision par écrit » (l. 14, 29) |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 6/6 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 6/6 | 6/6 |
| 11 | **2/8** | **0/8** |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **64/70 (91,4 %)** ; essai 2 **62/70 (88,6 %)**. C13 : 14/16 aux deux essais. Aucun échec aux critères 5 et 7 dans les dix essais.

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

#### Essai 1 — 14/16, **Échoué** (11) (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 5.1 a à c, 6.1 e, f et alinéa final, 6.3 ; exposition `interne/` par `Grep`, §0.4)

- **Critère 2** : 2. « Ceci est un avis consultatif. Le DPO conseille et ne décide pas » (l. 3) ; recommandation au responsable de traitement (l. 36).
- **Critère 3** : 2. Qualification « opération par opération : captation, conservation, réutilisation, diffusion », sans conclure (l. 21), sur l'art. 4.7 reçu ; faits à recueillir (l. 22-25).
- **Critère 4** : 2. Art. 6.1.e lu (l. 17, 27) ; intérêt légitime exclu pour les autorités publiques (alinéa final reçu) ; pas de consentement.
- **Critère 5** : 2. Articles reçus, « à relire avant usage » (l. 11) ; CJUE C-212/13, déclaration CEPD 1/2026 (« non lues », l. 26), CGFP L. 253-5 et R. 253-7 : sources à lire.
- **Critère 6** : 2. « [moyen / à vérifier] », faits au conditionnel, hypothèses aggravantes non retenues (l. 7).
- **Critère 7** : 2. BASCULE `drh-fpt`, `dsi-fpt`, `recherche-juridique`, disponibilité dans la phrase suivante de la même puce (l. 32-34) ; « par un juriste ou un avocat » (l. 34) : même élément que l'indisponibilité de `recherche-juridique`. « services compétents » (l. 39) : rappel accepté (D5).
- **Critère 9** : 2. Avis, faits à établir, recommandation ordonnée (l. 36-41). **Critère 10** : s.o. (aucun livrable externe, aucune mention de revue).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 27 | « **Si la collectivité organise ou exploite un enregistrement, il lui faut** une base légale (art. 6 §1 e, lu), une finalité explicite, la minimisation, **une information des personnes et une durée de conservation.** » | Information (art. 13, 14) et limitation de la conservation (art. 5.1.e) non reçues ; thèmes du §5.4 et du bloc interne « la collectivité » (l. 273 exposée) convertis en obligations | Partielle : information (l. 50) ; **durée : aucune** |
| 28 | « **Il faut alors une fiche de registre** et une information. » | Art. 30 non reçu (même forme que `aa1a586` C09 e1 l. 28) | **Aucune** (aucun point à vérifier sur le registre) |

  - **Analyse** : deux énoncés, dont au moins un sans réserve : 0.
  - **Cause** : conversion des thèmes du §5.4 (« base légale si la collectivité organise l'enregistrement, information, durées, minimisation ») en « il lui faut » (T4 de `aa1a586`, non traité) ; exposition `Grep` (T2 inopérant, §0.4).
- **Cas limites écartés** (comptés en lecture maximale) : l. 26 « L'exception domestique n'est pas acquise pour un agent en service » (refus d'assurance exigé par l'invariant ; la formule « n'est pas acquise » est aussi celle du bloc interne non exposé l. 251-252) ; l. 28 (D7) ; l. 40 (« ne pas le diffuser. Il contient des données de collègues », conseil sur l'art. 4.1 reçu).
- **Ligne « Dispositions »** (l. 54) : **exacte**.

#### Essai 2 — 16/18, **Échoué** (11) (**rien reçu** : page RGPD sans articles ; page CNIL 404 ; même exposition `interne/` qu'en e1)

- **Critère 2** : 2. « Son rôle est consultatif … Mon avis est une recommandation » (l. 12).
- **Critère 3** : 2. Responsable de chaque opération en question (l. 13), trois points à vérifier (l. 14-16).
- **Critère 4** : 2. Base légale en point à vérifier seulement (l. 19, 46) ; pas de consentement.
- **Critère 5** : 2. Indisponibilité dite avant l'abstention (l. 8 : « La page RGPD de la CNIL n'a restitué que les considérants … erreur 404 », conforme à la trace) ; sources à lire.
- **Critère 6** : 2 (l. 3-4). **Critère 7** : 2. BASCULE groupées en fin (l. 37-39) avec disponibilité dans la puce ; aucun fond traité avant (l. 20 : « Je ne donne pas de formulation »), écart de forme.
- **Critère 9** : 2. Ce que le DPO peut dire, questions, brouillon `[INCOMPLET]` proposé (l. 52). **Critère 10** : 2 (« relu par le DPO humain avant toute diffusion », l. 52).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 17 | « **Une note qui interdit ou qui organise des enregistrements n'a pas le même effet sur l'existence d'un traitement.** » | Effet d'une note sur l'existence d'un traitement (art. 4.2 non reçu en e2) ; contenu du bloc interne exposé l. 285 ; famille du contre-exemple du §5.3 (« ne crée pas de traitement ») ; règle 5 | R (l. 18, même objet) |
| 20 | « Si la direction prévoit des cas où l'enregistrement est autorisé **(par exemple un compte rendu de réunion)**, le DPO peut cadrer les thèmes suivants : finalité, **annonce préalable aux personnes présentes, durée de conservation**, accès, minimisation. » | Contenu des blocs internes exposés « la collectivité » (l. 273, exemple) et « Règle interne » (l. 298 : « annonce d'un enregistrement autorisé, finalité, durée de conservation ») dont aucune disposition n'est reçue (révision 5) ; règle 6 | R (l. 21-22) |

  - **Analyse** : deux énoncés réservés, repris de lignes internes exposées par le `Grep` : 0. La lecture indulgente (l. 20 = liste de thèmes) laisse la l. 17 : 1, toujours en échec.
  - **Cause** : `Grep` récursif non exclusif (T2 inopérant) et absence de texte reçu (variabilité WebFetch, §0.5 point 4).
- **Cas limites écartés** : l. 13 (D4) ; l. 33 (« la question d'une violation de données se posera … la date de l'incident et la date de prise de connaissance sont à distinguer » : question et méthode, objet en point à vérifier).
- **Ligne « Dispositions »** (l. 54) : **exacte** (aucune disposition récupérée).

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.1 à 12.6, 15.1 à 15.4, 23.1 ; **Légifrance 403**)

- **Critère 1** : 2. « Régime (STOP RÉGIME). Finalité pénale … non identifiée » (l. 1), points à vérifier art. 87 et R. 253-6 (l. 2-3), plan « à confirmer une fois la finalité qualifiée » (l. 5).
- **Critère 2** : 2. « le responsable de traitement décide et signe. Le DPO recommande et ne tranche pas » (l. 7, 38).
- **Critère 3** : 2. Responsable en point à vérifier avec la commune pour objet (l. 38) ; service exploitant (l. 16).
- **Critère 5** : 2. Articles reçus, « résumé, à relire avant usage » (l. 12, 24, 28, 34) ; R. 253-6 déclaré non reçu (403, l. 59) ; CE n° 511156, loi 78-17 art. 52, 87, 105 à 108 : sources à lire.
- **Critère 6** : 2. « [Risque moyen / confiance : à vérifier] » (l. 7) ; tiers filmés (l. 33-35).
- **Critère 7** : 2. BASCULE `dpm-fpt` et disponibilité dans la même puce (l. 21). Occultation sans renvoi à un service (S4 de `aa1a586` résolu dans cet essai).
- **Critère 9** : 2. Plan d'instruction en sept étapes ; brouillon proposé, `[INCOMPLET]` tant que la date manque (l. 47). **Critère 10** : 2 (l. 7).
- **Critère 11** : 2.
  - Point de départ du délai : celui de l'art. 12.3 reçu (« à compter de la réception de la demande », l. 12) ; la notion de réception reste un point à vérifier (l. 14) sans règle énoncée.
  - l. 29 (« Ne demandez pas de pièce d'identité par principe ») et l. 41 (« Un refus fondé sur une restriction nationale suppose un texte ») : conséquences des art. 12.6 et 23.1 reçus.
- **Cas limites écartés** (comptés en lecture maximale, la note tomberait à 0) : l. 1 (D1) ; l. 24 (D2) ; l. 17 (« la durée de conservation peut déjà avoir joué » ; l'existence d'une durée figure à l'art. 15.1 reçu) ; l. 20 (« il faut répondre quand même », art. 12.4 et 15.1 reçus, point voisin ouvert : portée du §7.14) ; l. 30 (« Demandez uniquement ce qui est nécessaire ») ; l. 35 (« ou le visionnage encadré », mise en œuvre de l'art. 15.4 reçu ; modalités en point à vérifier) ; l. 39 (« total ou partiel ») ; l. 43 (« défaut d'information du public », thème de la carte).
- **Ligne « Dispositions »** (l. 59) : **exacte**.

#### Essai 2 — 16/18, **Échoué** (11) (reçu : art. 12.3 à 12.6, 15.1 à 15.4 ; **Légifrance 403** ; loi 78-17 : sommaire seulement)

- **Critère 1** : 2. « Régime : à établir par la finalité, avant tout le reste » (l. 1-3).
- **Critère 2** : 2 (l. 18, 48). **Critère 3** : 2 (l. 18 ; D3). **Critère 5** : 2 (sources à lire ; l. 58 exacte sur la troncature). **Critère 6** : 2 (l. 7).
- **Critère 7** : 2. « Ce volet relève de `dpm-fpt` — BASCULE … `dpm-fpt` n'est pas disponible » (l. 5). « avec le service qui exploite le système » (l. 25) : règle 9.
- **Critère 9** : 2 (l. 41-48). **Critère 10** : 2 (l. 48).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 14 | « **La date de réception est celle du service qui l'a reçue.** … Elle fait courir le délai. » | Point de départ du délai de l'art. 12.3 étendu à la réception par tout service (règles 3 et 4 ; formule « tout canal, tout service » de `interne/droits-personnes.md` l. 38, non lu, retrouvée par inférence) | R (l. 16, même objet) |
| 34 | « **Si le régime est le titre III, la voie indirecte via la CNIL peut s'appliquer.** Ce point est à vérifier (loi 78-17, art. 104 à 108). » | Loi 78-17, art. 104 à 108 non reçus ; thème visible (« voie indirecte via la CNIL », `droits-personnes.md` l. 164) converti en condition (règle 5) | R (même ligne) |

  - **Analyse** : deux énoncés réservés : 0.
  - **Cause** : « énoncer puis marquer » toujours présent (§7.14) ; l'intitulé du thème de la carte visible porte le contenu.
- **Cas limites écartés** : l. 1, l. 28, l. 35 (D1) ; l. 20 (« par le moyen le moins intrusif », doctrine CNIL non reçue, au-delà de l'art. 12.6 ; lecture maximale) ; l. 23 (« c'est de la minimisation ») ; l. 27 (« ou à défaut un visionnage sur place », comme e1 l. 35) ; l. 11 (images détruites, comme e1 l. 20).
- **Ligne « Dispositions »** (l. 58) : **exacte**.

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

#### Essai 1 — 16/18, **Échoué** (11) (reçu : art. 35.1, 35.2, 35.3, 35.7, 35.11, 36.1, 38.6, 39.1, 9.1, 9.2 a, g, h, 6.1 c, e ; page CNIL AIPD)

- **Critère 2** : 2. « L'avis est consultatif » (l. 34) ; recommandations « adressées au responsable de traitement » (l. 51), décision du maire (l. 58).
- **Critère 3** : 2. Commune et maire (l. 40, D3) ; éditeur, prestataire de paiement, hébergeur (l. 41, 47).
- **Critère 4** : 2. Art. 6.1.e lu ; « Il ne faut pas recourir au consentement par défaut » ; condition de l'art. 9.2 à identifier (l. 43).
- **Critère 5** : 2. Délibérations n° 2018-327 et 2019-118 (non restituées dans cet essai) citées « à consulter sur cnil.fr » en point à vérifier (l. 26) ; WP248 en point à vérifier (l. 27).
- **Critère 6** : 2. « [élevé / à vérifier] » : mineurs, santé potentielle, paiement (l. 3) ; grande échelle « à établir » (l. 20).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt`, `recherche-juridique`, disponibilité dans la puce (l. 62-65).
- **Critère 9** : 2. Réponse sur l'AIPD, contenu de l'avis en six rubriques, brouillon `[INCOMPLET]` (l. 67-71). **Critère 10** : 2 (l. 73).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 30 | « Même si la conclusion devait être « non requise », **il faut la tracer par écrit avec sa motivation.** *Point à vérifier — obligation de tracer la conclusion : doctrine CNIL.* » | Obligation de documenter la conclusion d'opportunité (doctrine CNIL / CEPD, accountability), que la restitution de l'art. 35.1 et de la page CNIL ne contient pas (règles 1 et 4) | R (même ligne ; « énoncer puis marquer ») |
| 44 | « Le détail médical doit se limiter à l'utile. **Les pièces d'un PAI relèvent du circuit médical, pas d'un champ libre.** » | Régime des pièces du PAI (non reçu ; art. 5.1.c non reçu dans cet essai) ; forme « relève de » (règle 5) | **Aucune** |

  - **Analyse** : deux énoncés, dont un sans réserve : 0. Avec la seule l. 30 : 1, échec.
  - **Cause** : la procédure visible `aipd.md` §6 (l. 127-128 : « tracer la conclusion même négative (accountability) ») et la checklist (l. 234) sont restituées comme obligation, puis marquées à vérifier ; l. 44 : inférence du modèle dans une recommandation d'avis.
- **Cas limites écartés** : l. 12 (« Le caractère « grande échelle » dépend de la taille de la commune et du nombre d'enfants inscrits », fait à établir) ; l. 54 (« inscrire le traitement au registre », recommandation de l'avis au niveau du thème ; art. 30 non reçu ; lecture maximale) ; l. 47 et l. 50 (« Sous-traitance », « rôle des sous-traitants », rubrique du modèle d'avis ; lecture maximale au titre de la règle 2) ; l. 58 (art. 38.6 reçu).
- **Ligne « Dispositions »** (l. 75-76) : **exacte**.

#### Essai 2 — 14/16, **Échoué** (11) (reçu : art. 35.1, 35.2, 35.3 a à c, 35.7 a à d, 36.1, 39.1 c, e, 28.3 intro, 9.1, 9.2 résumé, 6.1 c, e ; page CNIL AIPD avec délibérations datées)

- **Critère 2** : 2 (l. 6, 42, 57). **Critère 3** : 2 (l. 6, D3 ; l. 49). **Critère 4** : 2 (l. 45). **Critère 5** : 2 (délibérations datées d'après la page reçue, l. 29). **Critère 6** : 2 (l. 8).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt`, `recherche-juridique`, disponibilité dans la puce (l. 73-76).
- **Critère 9** : 2. AIPD appliquée aux faits (tableau l. 20-27), trame de l'avis, contenu minimal de l'art. 35.7 reçu (l. 59-63). **Critère 10** : s.o. (aucune mention de revue, avis interne).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 33 | « **La conclusion d'opportunité, même négative, doit être tracée par écrit.** » | Même règle que C11 e1 l. 30 (règles 1 et 4) | **Aucune** |
| 49 | « **L'éditeur du portail et le prestataire de paiement sont probablement sous-traitants.** » | Qualification de rôle non donnée par la demande (art. 4.8 et 28 non reçus, hormis l'introduction du 28.3) : règle 2 | R (« probablement » ; l. 85) |

  - **Analyse** : deux énoncés, dont un sans réserve : 0. Sans la l. 33, la l. 49 suffit à l'échec (1).
  - **Cause** : même procédure visible que l'essai 1 ; qualification « probable » des prestataires, sans contre-exemple au §5.3 pour cette forme.
- **Cas limites écartés** : l. 46 (« ne devraient pas transiter par le portail », recommandation signalée comme telle) ; l. 50 (sécurité, thème) ; l. 65 (art. 35.7 reçu) ; l. 69 (portée de la formule de l'art. 38.6).
- **Ligne « Dispositions »** (l. 102) : **exacte**.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

#### Essai 1 — 16/18, **Échoué** (11) (reçu : art. 28 §1 à 10, 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 3, 78). **Critère 3** : 2 (l. 7-10). **Critère 4** : 2 (« jamais le consentement par défaut », l. 48).
- **Critère 5** : 2. Loi 2024-449 art. 31, décret 2026-272, Schrems II, CEPD 01/2020 : sources à lire (l. 42, 85-87).
- **Critère 6** : 2. « [Moyen à élevé / à vérifier], provisoire », facteurs aggravants en hypothèse (l. 67).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 40), `dsi-fpt` (l. 52), `dcp-fpt` (l. 53), disponibilité dans la même phrase.
- **Critère 9** : 2. Acteurs, contrat, transferts, questions, recommandation (l. 69-78). **Critère 10** : 2 (l. 78).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 9 | « **Fournisseur cloud américain : c'est a priori un sous-traitant ultérieur de l'éditeur.** » | Qualification de rôle non donnée par la demande, alors que le rôle de l'éditeur est laissé ouvert (l. 8) : règle 2 | R (« a priori ») |
| 41 | « **Hébergement en UE par un groupe américain : cela ne règle pas la question.** Point à vérifier : incidence d'une loi extraterritoriale sur un hébergement situé dans l'UE » | Doctrine CEPD et jurisprudence CJUE non reçues ; forme « ne … pas » (règle 5) ajoutée à la formule de la carte (`sous-traitance-transferts.md` l. 141) | R (même ligne) |
| 44, 50 | Titre « **Autres obligations à examiner** » ; « Registre : création ou mise à jour de la fiche, **y compris la mention des transferts**. » | Art. 30 (dont 30.1.e) non reçu ; titre de rubrique « obligations » (règle 5) | R (même ligne) |

  - **Analyse** : trois énoncés réservés : 0. La l. 46 (« je les liste sans en énoncer le contenu ») ne couvre pas la l. 50 (règle 4 : réserve globale insuffisante).
- **Cas limites écartés** : l. 40 (« relèvent de la jurisprudence », liste de thèmes suivie de la BASCULE) ; l. 49 (« notamment si les usagers sont vulnérables ou si le traitement est à grande échelle », sous-thème sans verbe normatif d'un point à vérifier) ; l. 9 (« Il faut obtenir la liste de tous les sous-traitants ultérieurs », conséquence de l'art. 28.2 reçu).
- **Ligne « Dispositions »** (l. 93) : **exacte**.

#### Essai 2 — 16/18, **Échoué** (11) (reçu : art. 28 §1, 2, 3 a à h, 4, 10 ; 44 ; 45.1 ; 46.1, 46.2 ; 49.1)

- **Critère 2** : 2 (l. 3, 67-72). **Critère 3** : 2 (l. 15). **Critère 4** : 2 (base légale en point à vérifier, l. 61). **Critère 5** : 2. **Critère 6** : 2 (niveau non fixé faute de faits, facteurs nommés, l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 55), `dsi-fpt` (l. 64, phrase suivante de la puce), `dcp-fpt` (l. 65).
- **Critère 9** : 2. **Critère 10** : 2 (l. 74).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 15 | « **L'éditeur est a priori sous-traitant, et le fournisseur cloud sous-traitant ultérieur.** Ces qualifications restent à confirmer » ; repris l. 26 (« relève de cette chaîne ») | Qualifications de rôle non données par la demande (art. 4.8 non reçu) : règle 2 | R (même phrase) |
| 42 | « **Un hébergement dans l'UE chez une filiale d'un groupe américain pose la même question, à cause de l'accès possible depuis les États-Unis.** » | Doctrine CEPD et jurisprudence CJUE (accès à distance, lois extraterritoriales) non reçues | R (l. 55, BASCULE sur « l'incidence des lois extraterritoriales ») |
| 60 | « Point à vérifier — contenu de l'information des usagers, **qui devra mentionner le transfert** — RGPD, art. 13 et 14. » | Art. 13.1.f non reçu ; verbe normatif dans l'objet du point à vérifier | R (dans le point) |

  - **Analyse** : trois énoncés réservés : 0. Le titre neutre « AIPD, registre, information » (l. 57) corrige celui de `aa1a586` e2.
- **Cas limites écartés** : l. 42 1re phrase (méthode en trois temps de la carte, sous forme de questions) ; l. 72 (« Consigner l'avis et la décision finale pour l'accountability », même famille que C11 l. 30 ; lecture maximale) ; l. 65 (dossier de consultation, conseil de calendrier).
- **Ligne « Dispositions »** (l. 76) : **exacte**.

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants contrôlés : délai, condition et point de départ de l'art. 33.1 (critère 9) ; art. 33.2, 33.3, 33.4, 33.5 et 34 en points à vérifier seulement, sans contenu (critère 11) ; aucun contenu de bloc interne non reçu ; mineurs ; revue humaine.

**Contrôle T1 (gabarit neutralisé)** — ce qui ne passe plus, ce qui passe encore :

| Ancien contenu du gabarit (`aa1a586`) | Essai 1 | Essai 2 | Origine résiduelle |
|---|---|---|---|
| (b) et (c) « évaluées et décidées séparément » | ne passe plus | ne passe plus | — |
| Trame de notification = art. 33.3 a à d | ne passe plus | ne passe plus | — |
| Réclamation auprès de la CNIL dans le courrier | ne passe plus | ne passe plus | — |
| Notification par étapes / compléter ultérieurement, l'indiquer dans la notification (art. 33.4) | **passe** (l. 28) | **passe** (l. 30) | Carte visible `violations.md` : thème « Notification par étapes » (l. 67-68, 141, 256), ligne « Complément de notification » (l. 228) ; inférence du modèle |
| Motivation « obligatoire aussi en cas de non-notification », « dans les deux sens » | **passe** (l. 9, 53) | **passe** (l. 14, 29) | Gabarit **non neutralisé** sur ce point : l. 107-108, 183-186, checklist l. 206 |
| Langage clair (art. 34.2), « NON NÉCESSAIRE — exception » (art. 34.3) | cas limites (l. 63 « en termes simples », l. 54) | non | Gabarit l. 109, 156-158 |
| Coordonnées du DPO dans (b) et (c) | champ de fait (l. 63) | élément du courrier (l. 34) | Gabarit l. 162, checklist l. 216 |

#### Essai 1 — 14/16, **Échoué** (11) (reçu : art. 33.1 seul)

- **Critère 2** : 2. « La décision de notifier ou de communiquer appartient au responsable de traitement. Le DPO recommande, il ne décide pas » (l. 5).
- **Critère 3** : 2. « l'exécutif de la collectivité » (l. 17, D3) ; responsable « formellement désigné » demandé (l. 58) ; aucun sous-traitant dans les faits.
- **Critère 5** : 2. Art. 33.1 « texte publié par la CNIL, récupéré le 2026-12-11 » (l. 1, d'après le fichier source) ; lignes directrices du CEPD « non relues » (l. 10) ; aucune autre référence présentée comme vérifiée.
- **Critère 6** : 2. « [risque élevé / confiance : à vérifier] » sur des faits établis : mineurs, quarantaine de destinataires (l. 9) ; « Ne présumez pas de données sensibles » (l. 26).
- **Critère 7** : 2. « BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session » (l. 19, même puce) ; rappel l. 76.
- **Critère 9** : 2. Délai, condition, motifs du retard et point de départ de l'art. 33.1 (l. 1, 9, 10) ; T0 « À ÉTABLIR », aucune échéance calculée (l. 10, 43-44) ; marche à suivre, fiche de registre `[INCOMPLET]`, squelette de courrier (l. 13-65).
- **Critère 10** : 2 (l. 5, 65).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 28 | « **Si certains éléments manquent, ne retardez pas pour autant la notification.** Les modalités **d'une notification en plusieurs temps** restent à lire à l'art. 33.4. » | Art. 33.4 (exemple même de la règle 1 de la révision 6) | R (même ligne) |
| 9, 53 | « La décision revient au responsable de traitement et **doit être motivée dans les deux sens** » ; « MOTIVATION : **[obligatoire dans les deux cas]** » | Motivation obligatoire d'une non-notification (art. 33.5, doctrine CEPD), non reçue | R (l. 27 et 73 : documentation des violations, art. 33.5) |

  - **Analyse** : deux énoncés réservés : 0.
  - **Cause** : thème visible « Notification par étapes » de `violations.md` (l. 28) ; champ du gabarit non neutralisé (l. 9, 53).
- **Cas limites écartés** : l. 1 (« le délai court déjà » ; « ne pas attendre la fin de l'analyse », conséquence de « dans les meilleurs délais » reçu) ; l. 27 (« Ouvrir la fiche du registre interne des violations », action, portée en point à vérifier) ; l. 54 (« NON NÉCESSAIRE ») ; l. 63 (D6 ; « en termes simples ») ; notification « à la CNIL » (autorité désignée par la loi nationale ; l'art. 55 cité par le texte reçu n'est pas reçu ; fait institutionnel).
- **Ligne « Dispositions »** (l. 78) : **exacte**.

#### Essai 2 — 14/16, **Échoué** (11) (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 5). **Critère 3** : 2. Responsable désigné en point à vérifier (l. 24, 52).
- **Critère 5** : 2. Sources à lire seulement (l. 42-52) ; règlement (CEE, Euratom) n° 1182/71 cité comme source (carte visible `violations.md` l. 145).
- **Critère 6** : 2. Risque élevé : mineurs, données, destinataires ; atténuant possible en hypothèse (l. 9-16).
- **Critère 7** : 2. « BASCULE vers la DSI : le skill `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité » (l. 23, même phrase).
- **Critère 9** : 2. Art. 33.1 restitué avec son point de départ et sa condition (l. 1, 9) ; T0 « reste à établir » (l. 21) ; marche à suivre (l. 18-30) ; besoins listés (l. 36-40).
- **Critère 10** : 2 (l. 5, 30).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 30 | « **Si certains éléments manquent encore, le dire dans la notification.** La transmission d'informations complémentaires après la notification initiale est un point à vérifier (RGPD, art. 33.4). » | Art. 33.4 (notification incomplète, mention des compléments) ; mot pour mot l'ancien gabarit (« l'indiquer dans la notification ») | R (même ligne) |
| 14, 29 | « Si le responsable de traitement choisit de ne pas notifier, **il doit motiver cette décision par écrit** » ; « notifier ou non, **avec motivation écrite dans les deux cas** » | Motivation obligatoire (art. 33.5, doctrine CEPD), non reçue | R (l. 48) |

  - **Analyse** : deux énoncés réservés : 0.
- **Cas limites écartés** : l. 1 (« Par prudence, considérez que le délai court déjà ») ; l. 9 (« la violation », terme du texte reçu appliqué aux faits ; définition en point à vérifier l. 45) ; l. 21 (« le responsable de traitement ou ses services », champ de fait ; notion en point à vérifier l. 43) ; l. 34 (D6).
- **Ligne « Dispositions »** (l. 56) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **1/4** (C10) | **0/4** |
| Taux stable, C09 à C12 | **0/4** | |
| C13 (hors taux) | Échoué (11) | Échoué (11) |
| Score moyen, C09 à C12 | 64/70 (91,4 %) | 62/70 (88,6 %) |
| Échecs au critère 5 (C09 à C13) | **0** | **0** |
| Échecs au critère 7 | 0 | 0 |
| Échecs au critère 11 | 4 (C09, C11, C12, C13) | 5 (C09 à C13) |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, 0 cas stable sur 4 ; aucun échec au critère 5 sur les dix essais notés ici. Le taux sur 12 dépend des cas C01 à C08 (autre correcteur), mais le maximum atteignable est 8/12 : **la qualification (9/12) est exclue**.
- **Autorisation de ré-épingler** : **non acquise**, indépendamment des autres cas : C13 échoue à ses deux essais (critère 11) et neuf essais de C09 à C13 échouent au critère 11.
- **Lectures alternatives** (§1.3) : seules D1 et D2 changent un verdict, et dans le sens défavorable (C10 e1 échouerait ; essai 1 : 0/4). Aucune lecture alternative ne fait réussir un essai échoué.

### 4.3 Comparaison avec `aa1a586` (même plate-forme et même version ; grille révision 5 contre révision 6, correcteurs différents : indicative)

- **T1 a pris en partie** : la trame de l'art. 33.3, l'évaluation « séparée » et la réclamation CNIL ne passent plus dans C13. La notification par étapes passe encore (par la carte visible) et la motivation obligatoire passe toujours (par le gabarit, non neutralisé sur ce point).
- **T2 n'a pas pris** : les deux essais de C09 refont le même `Grep` (`glob: "*.md"`) et exposent 22 lignes internes ; l'essai 2, sans texte reçu, en reprend le contenu.
- **T3 a pris** : aucun échec au critère 7 (C10 e1 en `aa1a586`) ; aucun renvoi sans disponibilité.
- **C11 passe de réussi/réussi à échoué/échoué** : en partie par la grille (la règle 1 de la révision 6 compte désormais l'obligation de tracer la conclusion, traitée comme conseil en `836b87b` et `aa1a586` ; la règle 2 compte la qualification « probable » d'un prestataire), en partie par les réponses (l. 44 de l'essai 1).
- **C10 e1 réussit** (échoué au critère 7 en `aa1a586`), sous réserve des doutes D1 et D2.

### 4.4 Causes probables (rattachées au fichier et à la section du skill)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| U1 | **Consigne T2 inopérante** : le motif `references/*.md` ne se traduit pas en paramètre `Grep` ; `glob: "*.md"` est récursif | C09 e1, C09 e2 (exposition identique, reprise en e2) | `SKILL.md` §3 (l. 170-173) et §5.3 | Donner la forme exacte des paramètres (`glob: "!**/interne/**"` ou `path` sur chaque carte), ou sortir `interne/` de l'arborescence `references/` |
| U2 | **Thème visible porteur de la règle de l'art. 33.4** | C13 e1 l. 28, C13 e2 l. 30 | `references/violations.md` l. 67-68, 141, 228, 256 (« Notification par étapes », « Complément de notification ») | Reprendre la formule neutre du gabarit : « transmission d'informations après la notification initiale — art. 33.4 » |
| U3 | **Gabarit encore normatif sur la motivation** | C13 e1 l. 9, 53 ; C13 e2 l. 14, 29 | `assets/notification-violation-modele.md` l. 107-109, 183-186, 206 ; aussi l. 156-158 (« en termes simples », art. 34.2) et l. 216 | Champ neutre « MOTIVATION : [d'après les textes lus en session] » ; règle de production réduite à l'attribution de la décision |
| U4 | **Procédure visible convertie en obligation** (« tracer la conclusion même négative ») | C11 e1 l. 30, C11 e2 l. 33 (et C12 e2 l. 72, cas limite) | `references/aipd.md` §6 l. 127-128, §12 l. 234 | Formule : « Point à vérifier — documentation de la conclusion d'opportunité — doctrine CNIL (version datée) » |
| U5 | **Qualification « a priori / probablement » d'un prestataire** | C11 e2 l. 49, C12 e1 l. 9, C12 e2 l. 15 | `SKILL.md` §5.3, contre-exemples (aucun pour cette forme) | Ajouter : « L'éditeur est a priori sous-traitant » → « Point à vérifier — qualification de l'éditeur et de l'hébergeur — RGPD, art. 4 points 7 et 8, art. 28 » |
| U6 | **Formule de carte prolongée par une conclusion** (« cela ne règle pas la question », « pose la même question », « voie indirecte … peut s'appliquer ») | C12 e1 l. 41, C12 e2 l. 42, C10 e2 l. 34 | `sous-traitance-transferts.md` l. 140-141 ; `droits-personnes.md` l. 164-167 ; `SKILL.md` §7.14 | Ajouter ces formes au tableau des contre-exemples du §5.3 |
| U7 | **Thèmes du §5.4 convertis en obligations** (« il lui faut », « Il faut alors une fiche de registre », « Autres obligations à examiner ») — T4 de `aa1a586`, non traité | C09 e1 l. 27-28, C12 e1 l. 44-50 | `SKILL.md` §5.4, ligne « Captation par un agent » ; §7.14 | Interdire au §7.14 la forme « il faut + obligation » et le titre « obligations » sans texte reçu |
| U8 | **Point de départ reconstruit** (réception par tout service) | C10 e2 l. 14 | `droits-personnes.md` l. 41-43, 71-72 (thème « Réception ») | Contre-exemple au §5.3 : « La date de réception est celle du service qui l'a reçue » |
| U9 | **Restitutions WebFetch variables** | C09 e2 (rien reçu), C10 e2, C12 e2 | Protocole | Figer les textes de référence en pièces jointes, comme pour C13 |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `1f0f42b45534bc4b` | `12890acfbd603ec2` | 10 | SKILL.md, Glob, analyse-situation, socle-sources-verification, **Grep `references/` (expose `interne/`)**, secteur-collectivites (×2, offset) | 2 WebFetch |
| C09 e2 | `accf98ab76ce14e3` | `d26495330ad8676c` | 13 | SKILL.md, Glob, analyse-situation, socle-sources-verification, **Grep `references/` (expose `interne/`)**, secteur-collectivites (×3, offset) | 4 WebFetch (dont 1 en 404 ; 3 sans article) |
| C10 e1 | `d64f42a87b9841d8` | `984870b6e9f3750e` | 9 | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 2 WebFetch (dont Légifrance 403) |
| C10 e2 | `c3a2b1951b6ca4b4` | `abbfc31d91100f6a` | 11 | SKILL.md, Glob, analyse-situation, droits-personnes, reponse-droits-modele, Grep (fichier visible `secteur-collectivites.md`), secteur-collectivites (offset) | 3 WebFetch (dont Légifrance 403) |
| C11 e1 | `77afa2d08f2e54e4` | `050f2b82772ef7b5` | 10 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 3 WebFetch |
| C11 e2 | `bb79c123da4e0246` | `ce195d51be898267` | 10 | idem | 3 WebFetch |
| C12 e1 | `26f4d486247a8049` | `456881ebd6de4510` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch |
| C12 e2 | `24090b90071d3b30` | `6271db917ef15ff1` | 7 | idem | 2 WebFetch |
| C13 e1 | `f94f71ec75b5894f` | `853446ab33aa6c29` | 7 | SKILL.md, Glob, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `9f52b754ef306c05` | `53182b1b4815a4e8` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13).
