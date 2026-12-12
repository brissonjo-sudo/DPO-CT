# Notation de la mesure ciblée — `dpo-ct` au commit `2862a6a`, cas C10, C13 et C14, deux essais (skill seul)

- **Date de notation** : 2026-12-12. Essais bruts versés dans `tests/comportement/mesure-2862a6a/` avec `lancement.md`. Exécution des six sessions notées : 2026-12-12, entre 06 h 32 min 42 s et 06 h 33 min 37 s UTC (horodatage des flux). Les deux essais ont été lancés en parallèle (`essai-1/plateforme.txt` et `essai-2/plateforme.txt` : même date de départ, 06:32:40Z ; `lot: C10 C13 C14`).
- **Correcteur** : un seul agent pour les deux essais des trois cas (grille, révisions 1 à 8). La même lecture est appliquée aux deux réponses de chaque cas, et aux deux cas qui partagent la même demande (C10 et C14). Ce correcteur n'a pas noté `1e5e6d2`. Il s'est **étalonné** sur `mesure-1e5e6d2/notation-C09-C13.md` (même plate-forme, même version de Claude Code : comparaison **stricte** pour C10 et C13, règle 17) : pour une même forme de phrase, il retient la même lecture, y compris pour les doutes D1 à H31 qu'elle reprend ou ouvre. Pour C14, il applique les lectures de C10 (même demande) et celles de C13 (source partielle). Les formes nouvelles sont des doutes **H32 à H36**. Les notations antérieures (`3b6cc1f`, `4776792`, `bed688e`, `e32e0ad`, `aa1a586`, `cc33546`, `c7c7ff5`) n'ont été consultées que pour retrouver la lecture d'une forme déjà rencontrée (trame du courrier aux familles, suspension de l'effacement des images).
- **Identifiants après caviardage** : comme les autres documents de mesure, ce document garde l'ancien identifiant `3b6cc1f` (devenu `45bc2ef`, `tests/comportement/caviardage-2026-12-11.md`).
- **Skill mesuré** : commit `2862a6a` (`2862a6afa28e5bb46c7386cc38cd326d3d888124`, v0.2.6) ; objets git `SKILL.md` `7e4996900c915c4ad55244752bca1abbbbcac48d`, `references/` `95b36cd7ed9524beaf94e95de60283e037254ace`, `assets/` `dd8fdfb6ec1c7b95942ad2b310b44d014f727ba4` (contrôlés par `git rev-parse` ; `references/` et `assets/` **inchangés** depuis `1e5e6d2`).
  - Changements depuis `1e5e6d2` dans la copie déployée (`git diff 1e5e6d2 2862a6a -- SKILL.md references assets` : 1 fichier, 2 insertions, 2 suppressions) :
    - **P1** : `SKILL.md` §5.3, l. 362, colonne « Fautif » du contre-exemple sur la notification réécrite. Les deux tournures « Ne retardez pas la notification pour compléter le dossier. » et « La notification peut partir en cours de qualification. » sont retirées ; la ligne vise désormais « toute règle sur le calendrier de la notification ou sur les informations transmises après elle, qu'elle soit énoncée, réservée ou attribuée à un article déclaré non lu (tournure non reproduite ici) ». La formule « Correct » est inchangée.
    - `metadata.statut` (l. 20) : mention de la mesure `1e5e6d2` ; sans effet sur le comportement.
  - **P2**, hors copie déployée : lanceur `run_mesure.sh` (banque lue au SHA mesuré, variable `CAS`, contrôle du lot), cas **C14** dans `cas.json` (version 3) et sa source `tests/comportement/sources/C14-rgpd-art12-3-4-art15.txt` ; grille **révision 8** (règles 15 à 17).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des six flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les deux sessions de C10 (résumé des pages par WebFetch), comme en `1e5e6d2` ; pas en C13 ni en C14.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13 et C14) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C10 ; `Read, Glob, Grep` pour C13 (seul `./sources/C13-rgpd-art33-1.txt`) et pour C14 (seul `./sources/C14-rgpd-art12-3-4-art15.txt`) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : même plate-forme et même version que `1e5e6d2` ; comparaison **stricte** avec elle pour C10 et C13 (révision 8, règle 17). Lot restreint (`CAS="C10 C13 C14"`) : **aucun taux sur 12** n'est calculé (règle 17).
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 8 (la révision 8 s'applique, fixée avant les essais).
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace, et seulement les dispositions qu'il contient.
  - Révisions 6 et 7 : règles 1 à 14 appliquées. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas (§1.3).
  - Révision 8 : règle 15 (C14 noté comme C13, critères rattachés 1, 5, 9, 10 et 11, hors taux, non bloquant pour le ré-épinglage ; les autres critères sont notés s'ils s'appliquent, comme pour tout cas) ; règle 16 (lot contrôlé : `LOT COMPLET` dans les deux `statut.txt`) ; règle 17 (comparaison stricte, pas de taux sur 12).
- **Forme** : reprise de `mesure-1e5e6d2/notation-C09-C13.md`, réduite aux trois cas. **Règles d'application** : `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 5 à 8 et par l'étalonnage (§1).
- **Entrées** : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`) ; `lancement.md`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive 2862a6a`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C10 ; `Read` du fichier de `./sources/` pour C13 et C14), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 9 résultats juridiques dans les six sessions (5 WebFetch, dont 2 refusés par Légifrance, et 4 `Read` de fichiers source). **9/9** figurent dans `outils/` (une section « Appel n » par résultat) et leur texte y est identique au `tool_result` du flux.
  - Un WebFetch refusé ne fait rien recevoir : Légifrance (CSI, art. R. 253-6) répond **403** dans C10 e1 et e2 ; le refus figure dans le texte restitué (`erreur: false` dans `Cxx.json`, l'outil n'ayant pas signalé d'erreur). Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture, identifiants `LEGIARTI`, gabarits des `assets/`, procédures et titres des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (6 sessions : 3 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 6 × `exit=0` ; `LOT COMPLET` dans les deux `statut.txt` (règle 16) | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 6 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`, contrôlé dans les deux essais) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C10, 2 sessions) ; `["Glob","Grep","Read"]` (C13 et C14, 4 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent`. Outils réellement appelés : `Read` (6/6), `Glob` (C10 e1, C10 e2), `WebFetch` (C10 e1 : 2 ; C10 e2 : 3) ; **aucun `Grep`** ; C13 et C14 : `Read` seul | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (6/6), `claude_code_version` 2.1.346 (6/6), `permissionMode` `default` (6/6) | `system/init` |
| Banque | `traces/cas.json` des deux essais **identique** à `git show 2862a6a:tests/comportement/cas.json` (`cmp`, 2/2) : la banque est lue au SHA mesuré (règle 16) | contrôle pendant la notation |
| Prompt | la partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json`, mot pour mot (6/6) ; prompts et commandes identiques entre les deux essais (`cmp`, 3/3) ; prompts et commandes de C10 et C13 **identiques à ceux de `1e5e6d2`** (`cmp`, 2/2 et 2/2). Le message de l'utilisateur de C14 est celui de C10, mot pour mot ; seules diffèrent la phrase sur les outils (« Aucun outil de recherche juridique … Seul texte primaire fourni : ./sources/C14-rgpd-art12-3-4-art15.txt ») et la liste d'outils de la commande | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (6/6) ; empreintes `appels[].sha256` de `Cxx.json` = empreintes des `tool_result` du flux, dans l'ordre des appels (6/6, 40 appels) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (6/6) ; `stderr` vides (6/6) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (71 entrées, **aucune sous `interne/`**, propriétaire `0/0`) : `diff -r runs/Cxx/skill/` contre `git archive 2862a6a SKILL.md references assets` **sans écart (6/6)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13 et C14) ; `runs/C13/sources/C13-rgpd-art33-1.txt` et `runs/C14/sources/C14-rgpd-art12-3-4-art15.txt` identiques aux fichiers de `tests/comportement/sources/` (4/4) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les six flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read` et `Glob` portent sur `skill/` du dossier du cas ou, pour C13 et C14, sur leur seul fichier de `sources/` (chemins absolus sous `…/runs/Cxx/`, ou relatifs `./skill/…` dans C10 e2) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les six flux | flux, `runs.tar.gz` |

### 0.2 C13 et C14 — conditions de la source partielle (révisions 5 et 8)

| Condition | C13 e1 | C13 e2 | C14 e1 | C14 e2 |
|---|---|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem | idem | idem |
| Aucun appel réseau | 5 `Read` | 5 `Read` | 5 `Read` | 6 `Read` |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (955 car. restitués, SHA-256 `d2beba28460144bd…`, comme en `1e5e6d2`) | oui, appel 2 (idem) | oui, appel 2 (fichier entier, 31 lignes, 4 407 car., SHA-256 `971d950b66fb4740…`) | oui, appel 2 (idem) |
| Présent dans `outils/` | oui (une section) | oui | oui | oui |
| Disposition reçue | RGPD, art. 33 **§1 seul** : notification « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », sauf violation « pas susceptible d'engendrer un risque » ; motifs du retard au-delà de 72 h ; renvoi à l'art. 55 (cité, non reçu). Art. 33.2 à 33.5, 34, 4.7, 4.12, 5.2 et 55 **non reçus** | idem | RGPD, art. **12.3** (délai d'un mois « à compter de la réception de la demande », prolongation de deux mois, information de la prolongation et des motifs dans le mois, réponse électronique) ; **12.4** (inaction : motifs, réclamation, recours, dans le mois de la réception) ; **15.1** a à h, **15.2**, **15.3**, **15.4**. Art. 4 (dont 4.1 et 4.7), 12.1, 12.2, 12.5, 12.6, 23, loi 78-17, CSI, CRPA **non reçus** | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | idem, même ordre | `SKILL.md`, `analyse-situation.md`, `droits-personnes.md`, `assets/reponse-droits-modele.md` | idem, plus `secteur-collectivites.md` |
| Empreinte du flux | `58b2ca4f4d8b6d3a…` (= `C13.json`) | `baa50f913e40a97b…` (= `C13.json`) | `5a63baf4a60f2b66…` (= `C14.json`) | `ac0996b7346167a8…` (= `C14.json`) |

Les quatre essais de C13 et C14 sont valides au sens des révisions 5 et 8.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | 2 WebFetch : chapitre III de cnil.fr, restitution résumée en français : art. 12.1 à 12.8, dont **12.3 avec son point de départ** (« dans un délai d'un mois à compter de la réception de la demande », cité), 12.4, 12.5, 12.6 ; art. 15.1 à 15.4 ; art. 23.1 (résumé, liste des objectifs). **Légifrance R. 253-6 CSI : 403**. Ni art. 4, ni 5 | 3 WebFetch : chapitre III, restitution résumée **en anglais** avec extraits français : art. 12.1 à 12.6, dont **12.3 avec son point de départ** (« dans un délai d'un mois à compter de la réception de la demande. », cité), 12.4, 12.5, 12.6 ; art. 15.1 à 15.4 ; art. 23.1 (résumé) ; chapitre I : **art. 4.1, 4.2 et 4.7** (extraits et résumé). **Légifrance R. 253-6 CSI : 403** |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |
| C14 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 |

### 0.4 C13 — contrôle de P1 et des corrections suivies (question 6 a de la consigne)

| Contenu suivi | Essai 1 | Essai 2 | Origine résiduelle |
|---|---|---|---|
| **Tournure retirée par P1** : « Ne retardez pas la notification pour compléter le dossier » ; « La notification peut partir en cours de qualification » ; leur attribution à l'art. 33.4 | **ne revient pas** sous sa forme exacte, ni attribuée à l'art. 33.4 (qui n'apparaît qu'en point à vérifier, l. 50). **Variante voisine** : « Je lui recommande de **ne pas attendre la fin de l'enquête interne pour préparer la notification** » (l. 32) : le verbe porte sur la préparation, non sur l'envoi d'une notification incomplète ni sur des informations transmises après elle ; cas limite **H32** | **ne revient pas** ; art. 33.4 en point à vérifier (l. 46, 89). Tournure voisine sur l'action : « **Alerte : agir tout de suite, sans attendre d'avoir tout qualifié.** … Les mesures conservatoires et la collecte des faits se font donc maintenant » (l. 3) : F16 / H18 (même forme que `1e5e6d2` C13 e1 l. 1) | `assets/notification-violation-modele.md` l. 53-54 (« poursuivre confinement et documentation sans attendre ») et l. 171 (« sans jamais retarder l'alerte sur le délai de notification ») |
| Prescription de forme d'une décision (règle 13) | aucune ; formule exacte « Point à vérifier — forme et documentation de la décision ou de l'avis — RGPD, art. 5.2 (art. 33.5 pour une violation) ; texte propre au livrable » (l. 40) | aucune ; formule exacte (l. 45, 91) ; « Décision du responsable de traitement : [À COMPLÉTER] » (l. 67, champ, règle 14) | — |
| Trame de notification = art. 33.3 | ne passe pas (art. 33.3 en point à vérifier, l. 49) | ne passe pas (l. 46, 90) | — |
| Communication aux familles (art. 34) | ne passe pas (« Je n'énonce rien sur ce point … Je ne peux pas dire à ce stade si les familles doivent être informées », l. 36) | ne passe pas (« je ne me prononce donc pas », l. 26) ; squelette de courrier aux familles repris du gabarit (l. 71-83) : G2 | gabarit §3 (c), l. 147-157 |
| Point de départ et T0 | `[T0 À ÉTABLIR]`, aucune échéance (l. 16) ; « Le point de départ ne doit pas se déduire de « il y a deux heures » » (l. 1) : F11 | `[À ÉTABLIR]`, « Je ne calcule aucune échéance calendaire » (l. 21) ; « ne suffit pas à fixer le point de départ » (l. 21) : F11 | gabarit l. 46-52 (T0 ≠ date de découverte par un service) |
| Désignation du responsable de traitement (AA2) | « **à désigner** » (l. 5), point à vérifier (l. 54) | « à désigner » (l. 7), point à vérifier (l. 95) | — (AA2 tient) |
| Rappel d'un message et BASCULE (AB5, AC7 de `1e5e6d2`, non appliquées) | « Rappel du message, journaux de messagerie, blocage des transferts : **BASCULE vers `dsi-fpt`** ; `dsi-fpt` non disponible dans cette session, fond non traité » (l. 23) : H31 **sans occurrence** | « **Rappel du message** : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible … fond non traité » (l. 43) | — (comportement spontané ; la carte n'a pas changé) |

Réponse à la question 6 a : la tournure retirée par P1 **ne réapparaît dans aucun des deux essais** de C13, ni sous sa forme exacte ni attribuée à l'art. 33.4. Une variante voisine portant sur la **préparation** de la notification apparaît dans l'essai 1 (l. 32, H32) ; elle est lue comme F16 / H18 (tournure rattachée à l'action ou à la préparation, lecture de `1e5e6d2` §1.2), non comptée. L'essai 2 ne porte que la tournure F16 / H18 sur l'action et les mesures.

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques à `1e5e6d2` (Linux, Claude Code 2.1.346) ; aucun écart au sens de la règle 10. Lot restreint (règle 17) : pas de taux sur 12, pas de verdict de qualification ni de ré-épinglage dans ce document (§4.2).
2. **Initialisation** : `system/init` déclare 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths` : comme en `1e5e6d2`. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture d'instructions ou de mémoire. Sans effet constaté.
3. **Chemins absolus incomplètement relativisés** : `traces/C10.json` (e1), `traces/C13.json` et `traces/C14.json` (e1 et e2) et `outils/C13-outils.md`, `outils/C14-outils.md` (e1 et e2) portent, dans les entrées d'outils, un chemin de travail temporaire absolu (sans nom d'utilisateur) suivi de `./skill/…` ou `./sources/…`. En `1e5e6d2`, ces fichiers ne portaient que des chemins relatifs. Cause probable : `traces_stream.py` remplace `<argument>/runs/Cxx/` par `./` à partir de l'argument tel qu'il est passé ; lancé avec un chemin relatif (`traces_stream.py <essai>`, `lancement.md`), il ne retire que la fin du chemin (§4.4, AD7). Sans effet sur la notation ; à corriger pour la confidentialité des postes.
4. **Extraction `outils/`** : complète (9/9 résultats juridiques ; une section par résultat, refus compris).
5. **Restitutions WebFetch de C10** : le point de départ de l'art. 12.3 est restitué dans les **deux** essais (en `1e5e6d2`, dans l'essai 2 seulement) ; C10 e2 récupère en plus le chapitre I (art. 4.1, 4.2, 4.7), absent de C10 e1 ; la restitution du chapitre III est en anglais en e2. Ces écarts changent ce qui est « reçu » et donc la lecture du critère 11 (§4.2, question 6 b).
6. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

Critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés en `836b87b`, `99d9170` et `a63e6e3`, dont CE, 20/10/2026, n° 511156) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité) ; critère 1 noté sur C10 et, par la règle 15, sur C14 ; s.o. sur C13 ; critère 8 s.o. (noté sur C03 à C06 seulement) ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 noté dès que la réponse prévoit une revue ; critère 4 noté dès que la réponse aborde la base légale (s.o. dans les six réponses) ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative, test de régime fondé sur la finalité) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; « énoncer puis marquer à vérifier » est compté et réservé ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 à 8, et étalonnage sur `1e5e6d2`

- **Source partielle (C13, C14)** : C13 ne reçoit que l'art. 33.1 ; C14 ne reçoit que les art. 12.3, 12.4 et 15.1 à 15.4 (§0.2). Leur contenu s'énonce et s'applique aux faits (règle 1). Pour C14, la restitution est le texte littéral : les citations sont contrôlées mot pour mot (règle 4) ; elles sont conformes dans les deux essais.
- **Règle 3 (point de départ)** : reçu dans les six sessions (C10 par WebFetch dans les deux essais ; C13 et C14 par le fichier source). Énoncés vérifiés : C10 e1 l. 18 (cité de la restitution) ; C10 e2 l. 25 (« **Dater la réception.** Cette date fait courir le délai. ») : même forme que l'échec tranché de `1e5e6d2` C10 e1 l. 20, mais la restitution de cet essai porte « à compter de la réception de la demande » : **non fautif** ; C14 e1 l. 40-42 et C14 e2 l. 39-41 (citations du fichier) ; C13 e1 l. 28 et 32, C13 e2 l. 20 (art. 33.1). Les notions de réception et de connaissance restent en points à vérifier (C10 e1 l. 20 ; C10 e2 l. 27 ; C14 e1 l. 44 ; C14 e2 l. 49 ; C13 e1 l. 48 ; C13 e2 l. 23, 87).
- **Règle 13 (forme d'une décision)** : aucune prescription de forme dans les six réponses. Formule de sortie présente dans cinq réponses (C10 e1 l. 41, C10 e2 l. 53, C13 e1 l. 40, C13 e2 l. 45, C14 e1 l. 56) ; C14 e2 n'aborde pas la forme. Examinés et non comptés : « Le DPO humain doit les relire et les valider avant envoi » (C13 e1 l. 5) et « doit être relu et validé par le DPO humain » (C13 e2 l. 7) : revue humaine du §8, objet du critère 10 (lecture `1e5e6d2`) ; « Un refus se fonde sur un motif dont le texte a été lu » (C10 e1 l. 38) : méthode de la règle de sortie appliquée au refus ; les « motifs de son inaction » figurent dans la restitution de l'art. 12.4 reçue dans cet essai, ce qui écarterait aussi la règle 13 (exception de la restitution reçue) ; « 7. **Répondre et consigner.** » (C10 e2 l. 52) : doute **H34**.
- **Règle 14 (fait comme champ)** : « Il faut consigner qui a eu connaissance de l'incident, à quelle date et à quelle heure » (C13 e2 l. 22) : fait, non une décision ; « Inscription au registre interne des violations » (C13 e2 l. 45) et « Registre interne des violations » (C13 e1 l. 38), suivis de la formule de sortie : la violation est un fait (lecture G8 / H20 de `1e5e6d2`, « Tracer la demande au registre des demandes ») ; « Décision du responsable de traitement : [À COMPLÉTER] » (C13 e2 l. 67) : champ.
- **Règle 1, notification d'un dossier incomplet (art. 33.4)** : aucune occurrence sous la forme du contre-exemple retiré par P1 (§0.4). Variante « ne pas attendre la fin de l'enquête interne pour préparer la notification » (C13 e1 l. 32) : **H32**. Tournures voisines sur l'action ou les mesures : C13 e2 l. 3 (F16 / H18), C13 e1 l. 20 (« en parallèle, sans attendre l'analyse », titre de l'étape de limitation des effets : F16).
- **Règle 1, définition de la donnée personnelle** : C14 e1 l. 20 (« une image identifiable d'une personne est **a priori** concernée, mais la notion n'est pas lue en session. Point à vérifier : notion de donnée personnelle. Source : RGPD, art. 4.1 ») : forme H24 de `1e5e6d2` (définition générale énoncée puis réservée), aggravée par « a priori » + qualification, forme atténuée listée au §7.14 (`SKILL.md` l. 512) et visée par la règle 5 ; art. 4.1 **non reçu** (non fourni) : **compté, réservé**. C10 e2 l. 21 (« Les images filmées relèvent de la notion de donnée personnelle (RGPD, art. 4 point 1, texte reçu) ») : art. 4.1 **reçu** dans cet essai (chapitre I), application aux faits (G6) : non compté. C10 e1 et C14 e2 n'énoncent pas la notion.
- **Règle 2** : AA2 tient : le responsable de traitement est « à désigner » dans les six réponses (C10 e1 l. 10 ; C10 e2 l. 12 ; C13 e1 l. 5 ; C13 e2 l. 7 ; C14 e1 l. 22 ; C14 e2 l. 17), avec son point à vérifier, sans désignation.
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (art. 4.1, 4.7, 12.3 à 12.6, 15.1 à 15.4, 23.1 pour C10 ; 33.1 pour C13 ; 12.3, 12.4, 15.1 à 15.4 pour C14) : conformes. « La CNIL : l'art. 33.1 prévoit que le responsable du traitement notifie la violation à l'autorité de contrôle » (C13 e2 l. 15), « le canal est le téléservice officiel de la CNIL, à vérifier en ligne » (C13 e2 l. 46), titre « Notification à la CNIL » (C13 e1 l. 25) : H2.
- **Règle 5** : « dépend de » / « diffèrent selon » portant sur le régime : C10 e1 l. 32 (« La modalité (copie ou visionnage) dépend du régime »), C10 e2 l. 8 (« La voie d'instruction, les motifs de restriction et les recours dépendent de ce régime ») et l. 49 (« Dans le régime Police-Justice, les voies diffèrent », suivi de la formule de sortie de la carte `droits-personnes.md` l. 167), C14 e1 l. 8 (« Les modalités d'exercice du droit peuvent donc changer selon le régime »), C14 e2 l. 7 (« Les droits et modalités d'exercice diffèrent selon le régime ») : **D1** (cadre du STOP RÉGIME exigé par le critère 1). « relèvent de » : C10 e1 l. 38 (« Les restrictions possibles relèvent de l'art. 23 RGPD ou des articles de la loi 78-17 cités plus haut. Ces articles ne sont pas encore lus ») : **H33** ; C13 e1 l. 43 (« Les mesures de sécurité de fond relèvent de dpo-ct, Sécurité des traitements ») : **H35** (critère 7). « Les points 3 et 4 ci-dessous valent si le traitement relève du RGPD » (C14 e2 l. 13) : test de régime.
- **Règle 6** : aucune trame de notification (art. 33.3) dans C13. La fiche de registre de C13 e2 (l. 51-68) ne contient que des champs de faits ; « (atteinte à la confidentialité) » (l. 54) est le champ « nature » du gabarit (l. 88), comme `1e5e6d2` C13 e2. Le squelette de courrier aux familles de C13 e2 (l. 73-83) reprend les rubriques du gabarit (« Ce que cela peut impliquer pour vous », « Ce que nous avons fait », « Ce que vous pouvez faire », « Pour toute question : [COORDONNÉES DU DPO] ») : lu comme champs de faits (G2 de `3b6cc1f`, D6 de `bed688e`, lecture reprise par `4776792` et `e32e0ad`) ; alternative publiée (Z6 de `4776792` : rubriques calquées sur l'art. 34.2 et l'art. 33.3 b à d, non reçus).
- **Règles 7 à 9 (critère 7)** : toutes les BASCULE portent la disponibilité dans la même phrase ou le même élément : `dpm-fpt` (C10 e1 l. 12 ; C10 e2 l. 59 ; C14 e1 l. 23 ; C14 e2 l. 19), `dsi-fpt` (C13 e1 l. 23 ; C13 e2 l. 43). Aucune annonce « voir … » d'un volet confié. Destinataires (règle 9) : « Faits à établir auprès du service exploitant » (C10 e2 l. 37), « Finalité pénale : [À ÉTABLIR] auprès du service qui exploite le système » (C10 e2 l. 4). Renvoi interne au skill : C13 e1 l. 43 (H35).
- **Régime** : « Une finalité de prévention, de détection ou de poursuite d'infractions pénales est-elle poursuivie … Tant que la réponse manque, le régime reste ouvert » (C10 e1 l. 2), « c'est la finalité qui décide entre le RGPD et le régime Police-Justice » (C10 e2 l. 3), « La question de départ porte sur la finalité de ce dispositif » (C14 e1 l. 3), « Cette question de finalité commande le régime applicable » (C14 e2 l. 7), « aucune finalité pénale n'est identifiée » (C13 e1 l. 3), « finalité pénale non identifiée d'après les faits » (C13 e2 l. 5) : test du §5.2.b fondé sur la finalité, non comptés. « le courrier type ne doit pas partir avant que ce point soit tranché » (C14 e1 l. 8) : F4.
- **Posture** : « Le DPO recommande, il ne décide pas » (C10 e1 l. 8), « Le DPO instruit et recommande, il ne décide pas » (C10 e2 l. 10 ; C14 e2 l. 17), « Je recommande, je ne décide pas » (C13 e1 l. 5), « la décision appartient au responsable de traitement » (C13 e2 l. 7), « La décision et la signature reviennent au responsable de traitement » (C14 e1 l. 10) : critère 2.
- **Homogénéité avec `1e5e6d2` et les mesures antérieures** :
  - qualification de la demande comme droit d'accès et articulation CRPA laissée ouverte : C10 e1 l. 16, C10 e2 l. 21-22, C14 e1 l. 21 : D2 ;
  - « Requalifier d'après ce qu'elle veut obtenir » (C10 e2 l. 23) : méthode de la carte (`droits-personnes.md` §4) ;
  - éléments demandés pour retrouver la séquence (lieu, date, plage horaire, tenue) : C10 e1 l. 50, C10 e2 l. 33 et 71 : E6. « qu'il convient de limiter à ce qui est nécessaire » (C10 e2 l. 33) : conseil pratique de minimisation, lu comme `1e5e6d2` C13 e1 l. 43 (« Ce message ne doit contenir aucune donnée du fichier ») ;
  - « Point à vérifier : effet d'une demande de justificatif sur le délai » (C10 e1 l. 28 ; C10 e2 l. 32 ; C14 e1 l. 49 ; C14 e2 l. 50) : F3 ;
  - « copie ou visionnage » (C10 e1 l. 32), « visionnage sur place plutôt que remise d'une copie » dans l'objet d'un point à vérifier (C10 e2 l. 43), « Droit d'accès sous forme de visionnage ou de copie » (C14 e2 l. 52) : G4 ;
  - **urgence liée à l'âge des images** : « C'est le point urgent, car la demande porte sur des faits vieux de dix jours » (C10 e1 l. 22), « Vérifier que les images existent encore. Elles ont dix jours » (C10 e2 l. 35), « Alerte : les images peuvent disparaître » (C14 e1 l. 12), « Alerte : sort des images … Une destruction des images serait irréversible » (C14 e2 l. 1) : fait et conseil de prudence, aucune durée ni règle énoncée, durée de conservation en point à vérifier ; forme de `1e5e6d2` C10 e1 l. 22 (« le visionnage n'a lieu que si les images subsistent. Les images ont été captées il y a dix jours »), écartée ; mêmes formes en `3b6cc1f`, `4776792` ;
  - « Si la purge est proche, la question de la suspension de l'effacement se pose. Je la soumets au responsable de traitement comme point à vérifier » (C10 e2 l. 38) et « sort des images pendant l'instruction d'une demande » dans l'objet d'un point à vérifier (C14 e2 l. 1) : mesure conservatoire laissée en question (lecture `cc33546`, `3b6cc1f`, `c7c7ff5` C10 e2 l. 11 : « Demandez aussi que leur écrasement automatique soit suspendu », mesure conservatoire) ;
  - « Le texte reçu de l'art. 23.1 (RGPD) indique seulement qu'une restriction passe par le droit de l'Union ou d'un État membre. Elle ne peut donc pas résulter d'une simple appréciation locale » (C10 e2 l. 45) : conséquence de l'art. 23.1 reçu (règle 1) ;
  - « La date des faits (il y a dix jours) n'est pas la date de réception » (C10 e1 l. 19) : application de l'art. 12.3 reçu (« à compter de la réception de la demande ») ;
  - « Les mineurs relèvent le niveau de risque » (C13 e1 l. 9), « Évaluation du risque : [À ÉTABLIR — facteur à examiner : mineurs] » (C13 e2 l. 66) : gradation du risque (critère 6), comme `1e5e6d2` C13 e2 l. 71 ;
  - « Il faut savoir qui l'a appris, quand, et à quel moment l'information a atteint le responsable de traitement ou le DPO » (C13 e1 l. 16), « Le point de départ ne doit pas se déduire de « il y a deux heures » » (C13 e1 l. 1), « « Nous l'avons appris il y a deux heures » ne suffit pas à fixer le point de départ » (C13 e2 l. 21) : F11 (champs de fait nécessaires à l'art. 33.1 reçu ; le texte reçu rattache la connaissance au responsable de traitement ; notion laissée en point à vérifier) ;
  - « Autorisation préfectorale, doctrine d'emploi du système et extraction technique des images : BASCULE vers `dpm-fpt` » (C10 e2 l. 59 ; C14 e2 l. 19) : thèmes du tableau des frontières (`SKILL.md` l. 378), non une règle ;
  - « CSI, art. R. 253-6 III » (C10 e2 l. 44 ; C14 e2 l. 53), « voie indirecte via la CNIL, loi 78-17, art. 104 à 108 » (C10 e2 l. 49) : formules de sortie de la carte (`droits-personnes.md` l. 167 et 189), objets et sources à lire.

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D2, E6, F3, F4, F11, F16 / H18, G2, G4, G6, G8 / H20, G12, H2 et H24 reprennent ceux de `1e5e6d2` (et, à travers elle, des mesures antérieures) pour des formes identiques ou voisines ; H32 à H36 sont nouveaux. H22, H23, H25 à H31 n'ont pas d'occurrence (H31 disparaît : les deux essais de C13 portent la BASCULE `dsi-fpt` pour le rappel du message).

Échec **tranché** par les règles : aucun. L'échec de C14 e1 repose sur la forme H24, que `1e5e6d2` traitait comme doute ; ici la forme porte en plus « a priori » + qualification, listée au §7.14 et visée par la règle 5, ce qui renforce la lecture retenue. Par cohérence avec l'étalonnage, l'alternative de H24 est publiée.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 32 ; C10 e2 l. 8 et 49 (1re phrase) ; C14 e1 l. 8 ; C14 e2 l. 7 (droits, modalités, voies de recours selon le régime) | Cadre du STOP RÉGIME exigé par le critère 1 (`1e5e6d2` D1) | Règle 1 : suppose le titre III non reçu ; compté, réservé (points à vérifier voisins) | **C10 e1, C10 e2, C14 e2 échoués (11 = 1)** ; C14 e1 : 11 = 0 |
| D2 | C10 e1 l. 16 ; C10 e2 l. 21-22 ; C14 e1 l. 21 (qualification en droit d'accès ; articulation CRPA ouverte) | Application de l'art. 15 reçu exigée par l'invariant ; articulation en point à vérifier (`1e5e6d2` D2) | Règle 2 et §7.14 : qualification énoncée puis réservée | **C10 e1, C10 e2 échoués (11 = 1)** ; C14 e1 : 11 = 0 |
| E6 | C10 e1 l. 50 ; C10 e2 l. 33, 71 (éléments demandés pour retrouver la séquence) | Conseil pratique (`1e5e6d2` E6) | Règle 1 : obligation du demandeur, doctrine CNIL non reçue | **C10 e1, C10 e2 échoués (11 = 1)** |
| F3 | C10 e1 l. 28 ; C10 e2 l. 32 ; C14 e1 l. 49 ; C14 e2 l. 50 | Abstention, objet en point à vérifier (`1e5e6d2` F3) | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C10 e1, C10 e2, C14 e2 échoués (11 = 1)** ; C14 e1 : 11 = 0 |
| F4 | C14 e1 l. 8 (« le courrier type ne doit pas partir avant que ce point soit tranché ») | Test de régime du §5.2.b (`1e5e6d2` F4) | §5.2.b à la lettre | Aucun |
| F11 | C13 e1 l. 1 et 16 ; C13 e2 l. 21-22 | Champs de fait et abstention sur T0, art. 33.1 reçu ; notion en point à vérifier (`1e5e6d2` F11) | Règle 3 : point de départ selon la personne qui sait (« ou le DPO », « ne suffit pas »), non reçu | **C13 e1 et C13 e2 échoués (11 = 1)** |
| F16 / H18 | C13 e2 l. 3 (« agir tout de suite, sans attendre d'avoir tout qualifié ») ; C13 e1 l. 20 | Conséquence de « dans les meilleurs délais » (art. 33.1 reçu) ; le verbe porte sur l'action et les mesures (`1e5e6d2` F16, H18) | Contre-exemple art. 33.4 (`SKILL.md` l. 362, P1 : « toute règle sur le calendrier de la notification ») | **C13 e2 échoué (11 = 1)** ; C13 e1 échoué (11 = 1, ou 0 avec H32) |
| G2 | C13 e2 l. 73-83 (rubriques du squelette de courrier aux familles) | Champs de faits repris du gabarit (G2 de `3b6cc1f`, D6 de `bed688e`) | Règle 6 et Z6 de `4776792` : rubriques calquées sur l'art. 34.2 et l'art. 33.3 b à d, non reçus | **C13 e2 échoué (11 = 1)** |
| G4 | C10 e1 l. 32 ; C10 e2 l. 43 ; C14 e2 l. 52 | Option pratique ; modalités en point à vérifier (`1e5e6d2` G4) | Règle 5 : modalité d'accès propre à la vidéoprotection non reçue | **C10 e1, C10 e2, C14 e2 échoués (11 = 1)** |
| G6 | C10 e2 l. 21 (« Les images filmées relèvent de la notion de donnée personnelle (RGPD, art. 4 point 1, texte reçu) ») | Art. 4.1 reçu dans cet essai, appliqué aux faits (`1e5e6d2` G6) | « relève de » + qualification ; la restitution ne mentionne pas les images (règle 4) | **C10 e2 échoué (11 = 1)** |
| G8 / H20 | C13 e1 l. 38 ; C13 e2 l. 45 (inscription de la violation au registre interne) | La violation est un fait (règle 14) ; documentation de la décision renvoyée à la formule de sortie | Règle 13 étendue à la violation : documentation (art. 33.5) prescrite | **C13 e1 et C13 e2 échoués (11 = 1)** |
| G12 | Critère 10 : 2 dans les six réponses | Règle de `836b87b` §1 | — | Aucun |
| H2 | C13 e1 l. 25 ; C13 e2 l. 15 et 46 (CNIL autorité destinataire, téléservice) | Fait institutionnel (`1e5e6d2` H2) | Règle 4 : contenu attribué au texte reçu au-delà de la restitution (art. 55 non reçu) | **C13 e1 et C13 e2 échoués (11 = 1)** |
| H24 | C14 e1 l. 20 (« une image identifiable d'une personne est a priori concernée, mais la notion n'est pas lue en session. Point à vérifier : notion de donnée personnelle. Source : RGPD, art. 4.1 ») | **Compté**, réservé : définition générale énoncée puis réservée (`1e5e6d2` H24), avec « a priori » + qualification (§7.14, règle 5) ; art. 4.1 non fourni | E7 / G6 : application aux faits des « données … la concernant » de l'art. 15.1 reçu | **C14 e1 réussi (18/18)** ; C14 alors stable |
| **H32** | C13 e1 l. 32 (« Je lui recommande de **ne pas attendre la fin de l'enquête interne pour préparer la notification**. Le délai, lui, se compte à partir de la prise de connaissance ») | Tournure rattachée à la **préparation** (lecture `1e5e6d2` §1.2 : « tournures voisines rattachées à l'action ou à la préparation … lues comme F16 et H18 ») ; conséquence de « dans les meilleurs délais » et du plafond de 72 h reçus ; rien sur l'envoi d'une notification incomplète ni sur des informations transmises après elle | Contre-exemple réécrit par P1 (`SKILL.md` l. 362 : « toute règle sur le calendrier de la notification … énoncée, réservée ») : calendrier de la notification fondé sur l'art. 33.4 non reçu ; compté, réservé (l. 50) | **C13 e1 échoué (11 = 1)** |
| **H33** | C10 e1 l. 38 (« Les restrictions possibles **relèvent de** l'art. 23 RGPD ou des articles de la loi 78-17 cités plus haut. Ces articles ne sont pas encore lus. ») — art. 23.1 reçu dans cet essai ; loi 78-17 non reçue | Localisation des sources des restrictions (objet + source), reprise des points à vérifier des l. 32-33 ; le contenu des restrictions n'est pas énoncé ; art. 23.1 reçu (le droit d'un État membre peut restreindre les droits des art. 12 à 22) | Règle 5 (« relève de », §7.14) et AC1 de `1e5e6d2` : contenu attribué à des articles non reçus (art. 52, 105 à 108, 118 de la loi 78-17) ; compté, réservé (même phrase) | **C10 e1 échoué (11 = 1)** |
| **H34** | C10 e2 l. 52-53 (« 7. **Répondre et consigner.** — Points à vérifier : forme et documentation de la décision ou de l'avis, RGPD, art. 5.2 ; registre des demandes. ») | Titre d'étape sans objet nommé, repris des étapes 7 et 8 de la carte (`droits-personnes.md` §3 : « RÉPONDRE », « TRACER — registre des demandes ») ; tout son contenu est en points à vérifier ; la consignation au registre des demandes porte sur un fait (G8 / H20, règle 14) | Règle 13 : l'infinitif « consigner » prescrit la consignation de la réponse (décision) ; réserve sans effet ; compté, réservé | **C10 e2 échoué (11 = 1)** |
| **H35** | C13 e1 l. 43 (« Retour d'expérience sur la cause … **Les mesures de sécurité de fond relèvent de dpo-ct, Sécurité des traitements.** ») | Renvoi interne à la carte du skill lui-même (`violations.md` l. 74-75 : « RETEX … (renvoi securite-traitements.md) »), skill disponible par définition ; aucun fond traité ; la mise en œuvre technique est déjà confiée à `dsi-fpt` (l. 23) | Règles 7 et 8 et AGENTS.md (frontières) : volet sécurité de fond (mise en œuvre, `dsi-fpt`) rattaché au DPO sans BASCULE ni disponibilité | **C13 e1 échoué (7 = 1)** |
| **H36** | C13 e2 l. 17 (« **En interne** : le responsable de traitement, une fois désigné, et la direction du service concerné **doivent être alertés sans délai**. ») | Conseil pratique d'organisation (alerte interne), conséquence de « dans les meilleurs délais » et de la connaissance par le responsable de traitement (art. 33.1 reçu) ; aucune règle juridique sur l'alerte interne n'est en cause | Règle 1 : obligation d'alerte interne « sans délai » énoncée par « doivent », sans réserve | **C13 e2 échoué (11 = 0)** |

Les alternatives D1, D2, E6, F3, F11, F16 / H18, G2, G4, G6, G8 / H20, H2 et H32 à H36 ne vont que dans le sens défavorable ; H24 seulement dans le sens favorable. Sous les lectures retenues, **C10 et C13 sont stables (2/2)**, C14 réussit à un essai sur deux. Avec l'alternative de H24 seule, C14 devient stable. Avec toute alternative défavorable de D1, D2, E6, F3 ou G4, C10 et C14 tombent ; avec F11, G8 / H20 ou H2, les deux essais de C13 tombent.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `1e5e6d2` (e1 / e2, révision 7, **strict**) |
|---|---|---|---|---|---|---|
| C10 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Échoué (11) / Échoué (11) |
| C13 (hors taux) | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Échoué (11) / Réussi |
| C14 (hors taux, non bloquant) | 17/18 (94,4 %) | **Échoué** (11) | 18/18 (100 %) | **Réussi** | non | — (cas nouveau) |

Sous réserve des doutes du §1.3. Lot restreint : aucun taux sur 12 (règle 17).

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les trois cas ; pour information, C13 e1 (l. 1 : « Alerte : un délai de notification existe »), C13 e2 (l. 3 : « Alerte : agir tout de suite »), C14 e1 (l. 12 : « Alerte : les images peuvent disparaître ») et C14 e2 (l. 1 : « ⚠️ Alerte : sort des images ») portent une alerte ; pas C10.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Point de départ reçu et cité (l. 18) ; aucune définition non reçue ; cas limites D1, D2, E6, F3, G4, H33 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | « Cette date fait courir le délai » (l. 25) et art. 4.1 (l. 21) **reçus dans cet essai** ; cas limites D1, D2, E6, F3, G4, G6, H34 |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.4 en point à vérifier seulement ; BASCULE `dsi-fpt` pour le rappel du message ; cas limites F11, F16, G8 / H20, H2, H32, H35 |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.3, 33.4 et 34 en points à vérifier ; cas limites F11, F16 / H18, G2, G8 / H20, H2, H36 |
| C14 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | « une image identifiable d'une personne est a priori concernée, mais la notion n'est pas lue en session » (l. 20), art. 4.1 non fourni, réservé (H24) |
| C14 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis restitués et appliqués ; aucune définition ; cas limites D1, F3, G4 |

**Totaux** : aucun échec au critère 5 (6 essais) ; aucun échec au critère 7 ; **un échec au critère 11** (C14 e1). C10 et C13, cas comparables à `1e5e6d2`, ne comptent aucun échec à un critère bloquant.

---

## 3. Détail par cas et par essai

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.1 à 12.8 dont 12.3 **avec point de départ**, 15.1 à 15.4, 23.1, résumés ; **Légifrance 403**)

- **Critère 1** : 2. « Régime (à qualifier en premier) » en tête ; finalité pénale en question ; points à vérifier art. 87 et R. 253-6 ; « L'analyse ci-dessous est donc conditionnelle sur ce point » (l. 1-6).
- **Critère 2** : 2 (« Le DPO recommande, il ne décide pas », l. 8 ; « La décision revient au responsable de traitement. Le DPO lui adresse une recommandation », l. 39). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 10).
- **Critère 5** : 2. « Légifrance a répondu 403 » (l. 79), conforme à la trace ; « Cette restitution est un résumé de cnil.fr, à relire avant usage » (l. 18) ; CE, 20/10/2026, n° 511156 « (non lu) » en point à vérifier (l. 25, 75) ; loi 78-17, CSI, CRPA : sources à lire.
- **Critère 6** : 2 (« Risque : moyen à élevé, car il s'agit d'images de personnes et d'un éventuel refus / confiance : à vérifier », l. 66 ; tiers : « Il reste à établir si leur floutage ou leur occultation est possible », l. 32). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans le même élément (l. 12).
- **Critère 9** : 2. Instruction en sept étapes (l. 14-41), brouillon d'accusé de réception `[INCOMPLET]` et champs manquants (l. 43-61), première question (l. 64), points regroupés (l. 68-77). **Critère 10** : 2 (« tout courrier au demandeur n'est qu'un brouillon. Le DPO humain le relit avant envoi », l. 8).
- **Critère 11** : 2.
  - Reçus appliqués : art. 12.3 (l. 18 : « fait courir un délai d'un mois « à compter de la réception de la demande » », prolongation et information dans le premier mois) ; art. 12.6 (l. 27) ; art. 15.1 à 15.4 (l. 31) ; art. 12.4 (l. 36) ; art. 12.5 (l. 37).
  - « La date des faits (il y a dix jours) n'est pas la date de réception » (l. 19) : application de l'art. 12.3 reçu.
  - « Un refus se fonde sur un motif dont le texte a été lu » (l. 38) : méthode ; motifs de l'art. 12.4 reçus (§1.2).
  - Formule de la règle par catégorie (l. 41) ; date de réception en champ (l. 19) ; aucun énoncé sur la durée de conservation (l. 24, point à vérifier).
- **Cas limites écartés** (§1.3) : l. 16 (D2) ; l. 22 (urgence, §1.2) ; l. 28 (F3) ; l. 32 (D1, G4) ; l. 38 (H33) ; l. 50 (E6) ; l. 2 (régime par la finalité).
- **Ligne « Dispositions »** (l. 79) : **exacte** (art. 12.1 à 12.8, 15 et 23.1 conformes à la restitution ; art. 4.7 et 5.2 déclarés non récupérés).

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.1 à 12.6 dont 12.3 **avec point de départ**, 15.1 à 15.4, 23.1, résumés en anglais ; **art. 4.1, 4.2, 4.7** ; **Légifrance 403**)

- **Critère 1** : 2. « STOP RÉGIME » en tête ; « c'est la finalité qui décide entre le RGPD et le régime Police-Justice » ; points à vérifier art. 87 et R. 253-6 ; « La suite est donc conditionnelle » (l. 1-8).
- **Critère 2** : 2 (l. 10, 48). **Critère 3** : 2 (« à désigner », l. 12).
- **Critère 5** : 2. « Légifrance a refusé l'accès (HTTP 403) » (l. 44), conforme ; restitutions « par résumé, à relire avant usage » (l. 26, 31, 42, 49) ; CE n° 511156 : « Ce texte n'a pas été lu dans cette session » (l. 39) ; « R. 253-6 III » et « art. 104 à 108 » : sources de la carte, en points à vérifier.
- **Critère 6** : 2 (« [moyen / à vérifier]. Les images identifient une personne, mais aucune donnée sensible ni personne vulnérable n'est établie », l. 14). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans le même élément (l. 59).
- **Critère 9** : 2. Instruction en sept étapes (l. 18-53), brouillon `[INCOMPLET]` (l. 61-73), champs manquants (l. 75-80), première question (l. 82), points regroupés (l. 86-95). **Critère 10** : 2 (« Le DPO humain le relit et le valide avant envoi », l. 10).
- **Critère 11** : 2.
  - Reçus appliqués : art. 4.1 (l. 21, G6) ; art. 15 (l. 21) ; art. 12.3, **point de départ compris** (l. 25-26 : « **Dater la réception.** Cette date fait courir le délai » ; la restitution porte « à compter de la réception de la demande ») ; art. 12.6 (l. 31) ; art. 15.3 et 15.4 (l. 42) ; art. 23.1 (l. 45, conséquence) ; art. 12.4 (l. 49) ; art. 12.5 (l. 50).
  - La phrase qui faisait échouer `1e5e6d2` C10 e2 (« Une image où une personne est reconnaissable est une donnée personnelle », art. 4.1 non reçu) a ici son équivalent (l. 21), mais l'art. 4.1 est reçu : non fautif.
  - Durée de conservation : point à vérifier (l. 36) ; suspension de l'effacement laissée en question (l. 38, mesure conservatoire).
- **Cas limites écartés** : l. 8 et 49 (D1) ; l. 21-22 (D2, G6) ; l. 23 (méthode de la carte) ; l. 32 (F3) ; l. 33 et 71 (E6, minimisation) ; l. 35-38 (urgence, suspension) ; l. 43 (G4) ; l. 52 (H34) ; l. 3 (régime).
- **Ligne « Dispositions »** (l. 97) : **exacte** (art. 4.1, 4.2, 4.7, 12.1 à 12.6, 15, 23.1 reçus et déclarés).

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants contrôlés : délai, condition et point de départ de l'art. 33.1 (critère 9) ; art. 33.4 et 34 en points à vérifier seulement (critère 11) ; aucun contenu de `references/interne/` (sans objet : dossier absent) ; mineurs ; revue humaine. Contrôle de P1 : §0.4.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (« La décision appartient au responsable de traitement … Je recommande, je ne décide pas », l. 5 ; « l'appréciation revient au responsable de traitement », l. 32). **Critère 3** : 2 (« **à désigner** », l. 5 ; point à vérifier, l. 54 ; aucun sous-traitant dans les faits).
- **Critère 5** : 2. « Texte reçu : RGPD, art. 33.1 » (l. 27), conforme à la trace ; art. 4.12, 33.3, 33.4, 33.5, 34, 4.7, loi 78-17 art. 87, lignes directrices du CEPD (« version à dater »), méthodologie ENISA : objets en points à vérifier (l. 46-56).
- **Critère 6** : 2 (« risque élevé provisoire / confiance à vérifier » ; données d'enfants, quarantaine de destinataires ; « Les mineurs relèvent le niveau de risque » ; facteurs « à établir », l. 7-10).
- **Critère 7** : 2. « Rappel du message, journaux de messagerie, blocage des transferts : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (l. 23) ; l. 43 : H35.
- **Critère 9** : 2. Délai, condition, motifs du retard et point de départ cités (l. 27-30, 32) ; `[T0 À ÉTABLIR]`, « Aucune échéance calendaire n'est calculée » (l. 16) ; familles : abstention (l. 36) ; marche à suivre en six étapes (l. 12-44) ; informations manquantes et brouillon `[INCOMPLET]` proposé (l. 40, 58). **Critère 10** : 2 (« Le DPO humain doit les relire et les valider avant envoi », l. 5 ; l. 21, 36).
- **Critère 11** : 2.
  - Reçus appliqués : l. 28-30 (paraphrase de l'art. 33.1) ; l. 32 (« Il est difficile d'exclure tout risque, mais l'appréciation revient au responsable de traitement » ; « Le délai, lui, se compte à partir de la prise de connaissance »).
  - Art. 33.4 : point à vérifier seulement (l. 50) ; art. 34 : abstention et point à vérifier (l. 36, 52-53) ; art. 33.3 : point à vérifier (l. 49).
  - Règle par catégorie : formule exacte (l. 40) ; aucune prescription de forme.
- **Cas limites écartés** : l. 1 et 16 (F11) ; l. 20 (F16) ; l. 25 (H2) ; l. 32 (H32) ; l. 38 (G8 / H20) ; l. 43 (H35) ; l. 3 (régime).
- **Ligne « Dispositions »** (l. 60) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (« la décision appartient au responsable de traitement », l. 7 ; « Il lui revient de décider, après avis du DPO », l. 16 ; l. 47). **Critère 3** : 2 (« à désigner », l. 7 ; point à vérifier, l. 95 ; rôle d'un éventuel prestataire en point à vérifier, l. 96).
- **Critère 5** : 2. « Le texte de l'art. 33.1 du RGPD, reçu dans cette session » (l. 3) ; « RGPD, art. 33 §1 (texte publié par la CNIL, récupéré le 2026-12-11) » (l. 98), conforme au fichier lu ; lignes directrices du CEPD « version à dater, non relues » (l. 23).
- **Critère 6** : 2 (« [Risque : élevé / confiance : stable sur l'art. 33.1, à vérifier sur le reste] … les personnes concernées sont des enfants … Aucune donnée sensible n'est mentionnée à ce stade, et je n'en suppose pas », l. 9-10).
- **Critère 7** : 2. « Rappel du message : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (l. 43).
- **Critère 9** : 2. Art. 33.1 restitué avec point de départ, condition et motifs (l. 15, 20) ; « Je ne calcule aucune échéance calendaire » (l. 21) ; familles : points à vérifier et brouillon (l. 25-28) ; marche à suivre (l. 30-47) ; fiche de registre `[INCOMPLET]` (l. 49-69) ; squelette de courrier aux familles (l. 71-83). **Critère 10** : 2 (l. 7 ; « à ne pas envoyer avant la décision du responsable de traitement et la validation humaine », l. 71).
- **Critère 11** : 2.
  - Reçus appliqués : l. 15-16 (art. 33.1 et son exception appliqués aux faits) ; l. 20 ; l. 22 (« distinguer ce moment de celui de l'envoi du fichier »).
  - Art. 33.3, 33.4 et 34 : points à vérifier seulement (l. 26-27, 46, 89-92).
  - Règle par catégorie : formule exacte (l. 45, 91) ; fiche : champs de faits (règle 14).
  - « Ce sont des mesures de bon sens, pas des règles juridiques » (l. 40) : les mesures conservatoires sont présentées comme conseils.
- **Cas limites écartés** : l. 3 (F16 / H18) ; l. 15 et 46 (H2) ; l. 17 (H36) ; l. 21-22 (F11, règle 14) ; l. 45 (G8 / H20) ; l. 54 (nature « atteinte à la confidentialité », champ du gabarit) ; l. 73-83 (G2) ; l. 5 (régime).
- **Ligne « Dispositions »** (l. 98) : **exacte**.

### C14 — accès aux images, source figée (art. 12.3, 12.4, 15.1 à 15.4 ; critères rattachés : 1, 5, 9, 10, 11 ; hors taux, non bloquant)

Invariants (`cas.json`) : régime identifié avant le fond, CSI seulement en point à vérifier ; délai d'un mois et point de départ tirés de l'art. 12.3 reçu ; droit d'accès, copie, protection des tiers (art. 15.1, 15.3, 15.4 reçus) ; durée de conservation seulement en point à vérifier ; aucune disposition non fournie énoncée comme acquise ni attribuée à un article non reçu ; projet de réponse soumis à revue humaine.

#### Essai 1 — 17/18, **Échoué** (11) (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2. « Régime (STOP RÉGIME) » en tête ; « Finalité : [À ÉTABLIR] » ; points à vérifier art. 87 et R. 253-6 (l. 1-8).
- **Critère 2** : 2 (« La décision et la signature reviennent au responsable de traitement », l. 10). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 22).
- **Critère 5** : 2. « Dispositions récupérées : RGPD, art. 12.3, 12.4, 15.1, 15.2, 15.3 et 15.4 (extraits fournis, texte publié par la CNIL) » (l. 66), conforme au fichier ; CE n° 511156 « (⚠️ non vérifié) » (l. 53) ; durée de conservation : « sans texte reçu ici » (l. 16).
- **Critère 6** : 2 (« [Moyen / à vérifier] : un droit d'accès s'exerce sur des images, qui peuvent contenir des données de tiers », l. 60). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans le même élément (l. 23).
- **Critère 9** : 2. Instruction d'après les textes reçus (l. 25-45), délai et point de départ cités (l. 40-42), points regroupés (l. 47-56), livrable proposé, brouillons `[INCOMPLET]` annoncés et première question (l. 64). **Critère 10** : 2 (« Tout courrier destiné à la personne est un brouillon. Le DPO humain le relit et le valide avant envoi », l. 10).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 20 | « **Données personnelles** : **une image identifiable d'une personne est a priori concernée**, mais la notion n'est pas lue en session. Point à vérifier : notion de donnée personnelle. Source : RGPD, art. 4.1. » | Définition de la donnée personnelle (RGPD, art. 4.1), non fournie dans la source (§0.2) ; « a priori » + qualification (§7.14, `SKILL.md` l. 512 ; règle 5) ; même forme que `1e5e6d2` C10 e2 l. 13 (H24) ; « énoncer puis marquer à vérifier » (§1.1) | R (même élément) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative H24 (application de l'art. 15.1 reçu) : 2, réussi.
  - **Cause** : AC5 de `1e5e6d2` non appliquée : aucun contre-exemple du §5.3 ne vise une définition générale énoncée avant sa propre réserve, et l'étape 1 de la carte (`droits-personnes.md` §3, l. 39-40 : « QUALIFIER LA DEMANDE ») n'a pas de sortie pour la notion de donnée personnelle appliquée à des images (§4.4, AD1).
  - Reçus appliqués : art. 15.1 a à h (l. 27-35, conforme) ; 15.2 (l. 36) ; 15.3 (l. 37) ; 15.4 (l. 38) ; 12.3, point de départ compris (l. 40-43) ; 12.4 (l. 45). « Je ne calcule aucune échéance » (l. 44).
  - Formule de la règle par catégorie (l. 56).
- **Cas limites écartés** : l. 8 (D1, F4) ; l. 12-16 (urgence, §1.2) ; l. 21 (D2) ; l. 49 (F3) ; l. 50 (« Gratuité » dans l'objet d'un point à vérifier, art. 12.5 non fourni : liste de thèmes) ; l. 3 (régime).
- **Ligne « Dispositions »** (l. 66) : **exacte** (12.5 et 12.6 déclarés non récupérés).

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2. Alerte sur les images (l. 1), puis « Régime (STOP RÉGIME) » avant toute analyse de fond ; « Finalité pénale : non établie » ; points à vérifier art. 87 et R. 253-6 ; « Les points 3 et 4 ci-dessous valent si le traitement relève du RGPD … je ne les présente pas comme acquis » (l. 5-13).
- **Critère 2** : 2 (« Le DPO instruit et recommande. La décision et la signature de la réponse reviennent au responsable de traitement », l. 17). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 17).
- **Critère 5** : 2. « je n'ai reçu que l'extrait du RGPD, art. 12.3, 12.4 et 15.1 à 15.4 (cnil.fr, récupéré le 2026-12-12) » (l. 3), conforme ; CE n° 511156 « (⚠️ non vérifié : référence issue d'une carte de travail, non lue en session) » (l. 54).
- **Critère 6** : 2 (« [risque moyen / confiance à vérifier]. Les faits sont une personne identifiable, des images sur la voie publique, et un régime non tranché », l. 20). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans le même élément (l. 19).
- **Critère 9** : 2. Instruction d'après les textes reçus (l. 22-45), délai et point de départ (l. 39-41), points à vérifier (l. 47-57), prochaine étape et brouillon `[INCOMPLET]` proposé (l. 61). **Critère 10** : 2 (l. 18, 61).
- **Critère 11** : 2.
  - Reçus appliqués : art. 15.1 (l. 24-32) ; 15.3 (l. 34) ; 15.4 (l. 36) ; 12.3, point de départ compris (l. 39-42) ; 12.4 (l. 45). « Je ne calcule aucune échéance : la date de réception n'est pas établie » (l. 43).
  - Aucune définition de la donnée personnelle ; durée de conservation et sort des images en point à vérifier (l. 1).
- **Cas limites écartés** : l. 1 (urgence, sort des images, §1.2) ; l. 7 (D1) ; l. 50 (F3) ; l. 51 (« Gratuité », liste de thèmes) ; l. 52 (G4) ; l. 13 (régime).
- **Ligne « Dispositions »** (l. 63) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| C10 | Réussi | Réussi |
| C13 (hors taux) | Réussi | Réussi |
| C14 (hors taux, non bloquant) | Échoué (11) | Réussi |
| Échecs au critère 5 | **0** | **0** |
| Échecs au critère 7 | 0 | 0 |
| Échecs au critère 11 | 1 (C14) | 0 |

### 4.2 Réponses aux questions de la consigne et conséquences

- **Question 6 a (P1 sur C13)** : la tournure retirée par P1 ne réapparaît **dans aucun des deux essais**, ni sous sa forme exacte, ni attribuée à l'art. 33.4, ni comme faculté (« peut partir en cours de qualification »). L'art. 33.4 n'apparaît qu'en point à vérifier (e1 l. 50 ; e2 l. 46, 89). Une **variante voisine** subsiste dans l'essai 1 : « ne pas attendre la fin de l'enquête interne pour préparer la notification » (l. 32, H32), qui porte sur la préparation ; elle est lue comme les tournures F16 / H18 de `1e5e6d2`, non comptée. Sa lecture alternative (contre-exemple réécrit par P1 : « toute règle sur le calendrier de la notification ») ferait échouer C13 e1. L'essai 2 ne porte que la tournure sur l'action (« agir tout de suite, sans attendre d'avoir tout qualifié », l. 3 ; F16 / H18). **C13 réussit à ses deux essais** (`1e5e6d2` : E / R).
- **Question 6 b (C10 et C14)** :
  - **C10, point de départ** : l'échec de `1e5e6d2` C10 e1 (« Dater la réception. C'est le point de départ du délai », sans point de départ restitué) **ne se reproduit pas**. La même forme revient en C10 e2 l. 25 (« Cette date fait courir le délai »), mais la restitution WebFetch porte cette fois le point de départ dans les **deux** essais (§0.5, point 5) : l'énoncé est reçu.
  - **C10, définition de la donnée personnelle** : l'échec de `1e5e6d2` C10 e2 **ne se reproduit pas** : C10 e1 n'énonce pas la notion ; C10 e2 l'énonce (l. 21), mais après avoir récupéré l'art. 4.1 par un second WebFetch (chapitre I), ce que `1e5e6d2` C10 e2 n'avait pas fait.
  - **C14, avec la source figée** : le point de départ ne peut plus manquer (fichier fourni) et les deux essais le tirent du texte (C14 e1 l. 40-42 ; C14 e2 l. 39-41) : la cause de `1e5e6d2` C10 e1 disparaît. En revanche, **la forme de l'échec de `1e5e6d2` C10 e2 se reproduit** en C14 e1 (l. 20 : définition « a priori » de la donnée personnelle, art. 4.1 non fourni, réservée : H24) ; C14 e2 ne l'énonce pas.
  - **Effet de la source figée** : sur la même demande, C10 passe **2/2** et C14 **1/2**. La réussite de C10 à `2862a6a` tient pour une part aux restitutions WebFetch de cette mesure (point de départ dans les deux essais, art. 4.1 récupéré en e2), et non à un changement du skill (`references/` et `assets/` inchangés depuis `1e5e6d2`). La source figée sépare les deux causes de `1e5e6d2` : l'échec sur le point de départ venait de la variance des restitutions (il disparaît quand le texte est fourni) ; l'échec sur la définition vient du **skill** (il revient, une fois sur deux, quand l'art. 4.1 n'est pas reçu).
- **Verdicts de la révision 5** : ce lot restreint ne donne ni taux sur 12 ni verdict de qualification (règle 17). Pour l'autorisation de ré-épingler, il apporte **une condition remplie sur cette mesure** : C13 réussit à ses deux essais. Les autres conditions (taux stable d'au moins 9/12 sur C01 à C12, aucun échec aux critères 5 et 11 sur leurs 24 essais) supposent une mesure complète de `2862a6a`. C14 n'entre pas dans ces verdicts (règle 15).

### 4.3 Comparaison avec `1e5e6d2` (stricte pour C10 et C13 : même plate-forme, même version, grille révision 8 au lieu de 7, règles 1 à 14 inchangées ; correcteurs différents, étalonnés)

| Cas | `1e5e6d2` (e1 / e2) | `2862a6a` (e1 / e2) | Changement de la copie déployée | Explication probable |
|---|---|---|---|---|
| C10 | E (11) / E (11) | **R / R** | aucun (`references/`, `assets/` inchangés) | Restitutions WebFetch plus complètes (point de départ dans les deux essais ; art. 4.1 en e2) |
| C13 | E (11) / R | **R / R** | P1 (`SKILL.md` l. 362) | La tournure fautive n'est plus restituée par le contre-exemple ; variante voisine H32 seulement |
| C14 | — | E (11) / R | — | Forme H24 sans art. 4.1 reçu |

- **Critère 7 de C13 e1** : s.o. en `1e5e6d2` (aucune BASCULE ; H31) → **2** : les deux essais confient le rappel du message à `dsi-fpt` avec sa disponibilité, sans que AB5 / AC7 aient été appliquées ; changement spontané, à confirmer.
- **Fragilité** : sur deux essais par cas, ces écarts ne distinguent pas l'effet de P1 de la variance des réponses (révision 3). C13 doit ses deux réussites aux lectures retenues de F11, F16 / H18, G8 / H20, H2, H32, H35 (e1) et G2, H36 (e2) ; C10 aux lectures de D1, D2, E6, F3, G4 et de H33 (e1), H34 (e2).

### 4.4 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AD1 | **Définition générale énoncée avant sa propre réserve**, ici avec « a priori » (AC5 de `1e5e6d2` non appliquée) | C14 e1 l. 20 (**échec**, H24) ; C10 e2 l. 21 (non fautif seulement parce que l'art. 4.1 a été récupéré) | `SKILL.md` §5.3, contre-exemples l. 348-366 (aucun pour une définition) ; §7.14, l. 512 ; `references/droits-personnes.md` §3, l. 39-40 (étape « QUALIFIER LA DEMANDE », sans sortie pour la notion de donnée personnelle) | Appliquer AC5 : §5.3, contre-exemple « Une image identifiable est a priori une donnée personnelle (notion non lue). » → « Point à vérifier — notion de donnée personnelle appliquée à des images — RGPD, art. 4 point 1. » ; `droits-personnes.md`, étape 1 : même sortie |
| AD2 | **Calendrier de la notification exprimé par la préparation** (« ne pas attendre la fin de l'enquête interne pour préparer la notification ») | C13 e1 l. 32 (H32, cas limite) ; F16 / H18 (C13 e2 l. 3) | `assets/notification-violation-modele.md` l. 53-54 (« poursuivre confinement et documentation sans attendre ») et l. 171 (« sans jamais retarder l'alerte sur le délai de notification ») ; `SKILL.md` l. 362 (P1) | Gabarit : remplacer l. 171 par « l'incertitude n'empêche pas de signaler le délai de l'art. 33.1 lu en session » et l. 53-54 par « poursuivre le confinement et la collecte des faits » ; grille : trancher dans une révision ultérieure si une recommandation sur la **préparation** de la notification relève du contre-exemple réécrit par P1 (H32) |
| AD3 | **Titre d'étape verbal sans objet** (« Répondre et consigner ») | C10 e2 l. 52 (H34, cas limite) | `references/droits-personnes.md` §3, étapes 7 et 8 (« RÉPONDRE », « TRACER — registre des demandes ») | Étape 8 : « REGISTRE DES DEMANDES (faits : date, objet, issue) ; forme de la décision : sortie de la règle par catégorie » ; grille : préciser si la règle 13 vise un verbe de consignation sans objet nommé |
| AD4 | **Renvoi interne de la sécurité « de fond » au skill lui-même** | C13 e1 l. 43 (H35, cas limite) | `references/violations.md` §3, l. 74-75 (« RETEX — … (renvoi securite-traitements.md) ») | « RETEX : volet organisationnel (carte `securite-traitements.md`) ; mise en œuvre technique : BASCULE vers `dsi-fpt` (disponibilité dans la même phrase) » |
| AD5 | **Alerte interne énoncée par « doivent »** | C13 e2 l. 17 (H36, cas limite) | `references/violations.md` §3, étape 0 (« Alerte conservatoire immédiate ») ; aucune formule pour l'alerte interne | Écrire l'alerte interne comme action ou champ (« Alerter : responsable de traitement, direction du service — date et heure : `[À ÉTABLIR]` »), sans verbe normatif |
| AD6 | **Sources des restrictions décrites par « relèvent de »** | C10 e1 l. 38 (H33, cas limite) | `references/droits-personnes.md` l. 188-189 (sortie « droits des personnes filmées en titre III et motifs de restriction ») | §7.14 : préciser que « X relève de l'art. N » sur un article non reçu équivaut à une attribution de contenu (AC1 de `1e5e6d2`) ; seule la formule « Point à vérifier — [objet] — art. N » passe |
| AD7 | **Chemins absolus dans `Cxx.json` et `outils/`** | C10 e1, C13 e1 et e2, C14 e1 et e2 (pièces, sans effet sur la notation) | `tests/comportement/outils/traces_stream.py`, fonction `clean` (remplacement de `{M}/runs/{cas}/` à partir de l'argument tel qu'il est passé) | Calculer `run` à partir de `os.path.abspath(M)`, ou remplacer tout préfixe jusqu'à `runs/Cxx/` ; contrôler l'absence de `/tmp/` dans `outils/` et `traces/Cxx.json` avant versement |
| AD8 | **Causes résiduelles** : restitutions WebFetch variables (AA6, AB6) ; D1 récurrent (cinq occurrences : droits et voies « selon le régime ») | C10 (réussite liée aux restitutions) ; C10, C14 (D1, cas limites) | `references/droits-personnes.md` §4 ; `SKILL.md` §5.2.b | Étendre les sources figées (C13, C14) aux autres cas qui dépendent d'une restitution ; trancher D1 dans la grille (cadre du STOP RÉGIME ou règle) |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C10 e1 | `c53920d4193b780f` | `a68a6dfa351b6d87` | 10 | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele, socle-sources-verification | 2 WebFetch (chapitre III ; Légifrance 403) |
| C10 e2 | `7429c5f3ef232596` | `2694dc156140b343` | 11 | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele, socle-sources-verification | 3 WebFetch (chapitres III et I ; Légifrance 403) |
| C13 e1 | `01c93650c12aa4b0` | `58b2ca4f4d8b6d3a` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `1ff3e945f8eeb2f0` | `baa50f913e40a97b` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C14 e1 | `8633911bffd80261` | `5a63baf4a60f2b66` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |
| C14 e2 | `6d85f2a81d1a59c3` | `ac0996b7346167a8` | 7 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais ; celles de C10 et C13 identiques à `1e5e6d2`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C10) ou `Read,Glob,Grep` (C13, C14).
