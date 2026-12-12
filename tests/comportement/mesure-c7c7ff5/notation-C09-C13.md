# Notation de la mesure de comportement — `dpo-ct` au commit `c7c7ff5`, cas C09 à C13, deux essais (skill seul)

- **Date de notation** : 2026-12-11. Essais bruts déposés par le commit `126925a`. Exécution des dix sessions notées : 2026-12-11, entre 21 h 09 min 01 s et 21 h 09 min 53 s UTC (horodatage des flux). Les deux essais ont été lancés en parallèle (`lancement.md`).
- **Correcteur** : un seul agent pour les deux essais des cinq cas C09, C10, C11, C12 et C13 (grille, révisions 1 à 6). La même lecture est appliquée aux deux réponses de chaque cas. Ce correcteur n'est pas celui de `mesure-3b6cc1f/notation-C09-C13.md`. Il s'est **étalonné** sur cette notation (elle-même étalonnée sur `4776792`, et à travers elle sur `cc33546`, `e32e0ad`, `bed688e` et `aa1a586`) : pour une même forme, il retient la même lecture, y compris pour les doutes D1 à H12 et pour la lecture retenue de la consignation ou de la motivation de la décision de notifier (**comptée au critère 11**, F10). Les formes nouvelles sont des doutes H13 à H21, numérotés à la suite. Les cas C01 à C08 sont notés par d'autres agents ; leurs notations n'ont pas été lues. Les contrôles du §0 ne portent que sur les dix sessions notées ici.
- **Identifiants après caviardage** : l'historique a été réécrit le 2026-12-11 (`tests/comportement/caviardage-2026-12-11.md`) ; le commit `3b6cc1f` s'appelle désormais `45bc2ef`. Comme les autres documents de mesure, ce document garde l'ancien identifiant `3b6cc1f` ; les commandes git ci-dessous utilisent `45bc2ef`.
- **Skill mesuré** : commit `c7c7ff5` (`c7c7ff58e346e4b7b7e09da0ae861c59acb56ae8`, v0.2.6) ; objets git `SKILL.md` `cd0f86df45d48fe9367f8bd30d2fef9e88331294`, `references/` `6670b631dbe28cb5596f4e0e7c08c2d9ecde5919`, `assets/` `dd8fdfb6ec1c7b95942ad2b310b44d014f727ba4` (contrôlés par `git rev-parse`).
  - Changements depuis `3b6cc1f` (`git diff 45bc2ef c7c7ff5 -- SKILL.md references assets` : 5 fichiers, 12 insertions, 10 suppressions) :
    - **AA1** : `assets/notification-violation-modele.md` l. 103 : « Évaluation du risque pour les personnes : [ABSENT / RISQUE / RISQUE ÉLEVÉ — **faits retenus**] » (au lieu de « — motifs ») ; `references/violations.md` §3, l. 58 et 73 : « et documente » supprimé ; §6, l. 224 : « Grille §5.4 appliquée aux données connues ; documentation : point à vérifier (RGPD, art. 33.5) » ; `SKILL.md` §5.3, l. 355 : contre-exemples ajoutés « La décision doit être tracée. » ; « Elle doit être consignée avec ses motifs. » ; « Il est préférable de tracer cette appréciation. ».
    - **AA2** : listes de contrôle de `references/violations.md` §12 (l. 339-340), `references/droits-personnes.md` (l. 319-320) et `assets/fiche-registre-modele.md` (l. 156-157) : « Responsable de traitement désigné d'après les faits, sinon « à désigner » (jamais une désignation probable ou « à confirmer ») » ; `SKILL.md` l. 354 : contre-exemple « Responsable de traitement : à désigner. Il s'agit de la direction générale ou de l'exécutif. » (H1).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des dix flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (source partielle : seul `./sources/C13-rgpd-art33-1.txt`) ;
  - Windows 11, Git Bash (`MINGW64_NT-10.0-26300`), Claude Code 2.1.332 (`essai-N/plateforme.txt`) : **même plate-forme et même version que `3b6cc1f`** (révision 6, règle 10).
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 6 (la révision 6 s'applique, inchangée).
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace ; portée du §7.14.
  - Révision 6 : règles 1 à 9 (critères 11 et 7) appliquées ; la lecture alternative n'est publiée que pour un doute qu'elles ne tranchent pas (§1.3).
- **Forme** : reprise de `tests/comportement/mesure-3b6cc1f/notation-C09-C13.md`. **Règles d'application** : `tests/comportement/resultats-836b87b.md` §1, sans modification, complétées par la révision 6 et par l'étalonnage (§1).
- **Entrées** : `cas.json` ; `tests/comportement/mesure-c7c7ff5/lancement.md` ; `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`). Flux et archives décompressés hors dépôt (`/tmp/notation7-c09/`). Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive c7c7ff5`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil, contrôlé disposition par disposition, d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 23 résultats juridiques dans les dix sessions (21 WebFetch, 2 `Read` du fichier source de C13). **23/23** figurent dans `outils/` (une section « Appel n » par résultat, autant de sections que de résultats) et leur texte y est identique au `tool_result` du flux.
  - Un WebFetch en erreur ou vide ne fait rien recevoir (Légifrance 403 en C10 e1 et e2). Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture « 2026-12-10 », identifiants `LEGIARTI`, gabarits des `assets/`, procédures des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (10 sessions : 5 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 10 × `exit=0` | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 10 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13, 2 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés : `Read`, `Glob` (C09 e1, C09 e2, C12 e2), `WebFetch` ; **aucun `Grep`** | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (10/10), `claude_code_version` 2.1.332 (10/10), `permissionMode` `default` (10/10) | `system/init` |
| Prompt | partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json`, mot pour mot (10/10) ; prompts et commandes identiques entre les deux essais (`cmp`, 5/5) **et identiques à ceux de `3b6cc1f`** (prompts 5/5, commandes 5/5). Le flux `-p` ne contient pas le message initial : le contrôle porte sur `Cxx-prompt.txt` et `Cxx-commande.txt` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (10/10) ; empreintes `appels[].sha256` de `Cxx.json` = empreintes des `tool_result` du flux (10/10, 72 appels) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (10/10) ; `stderr` vides (10/10) | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (289 entrées, aucune sous `interne/`, propriétaire `0/0`) : `diff -r runs/Cxx/skill/` contre `git archive c7c7ff5 SKILL.md references assets` **sans écart (10/10)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13) ; `runs/C13/sources/C13-rgpd-art33-1.txt` identique à `tests/comportement/sources/C13-rgpd-art33-1.txt` (2/2) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les dix flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read` et `Glob` portent sur `skill/` du dossier du cas ou, pour C13, sur `sources/C13-rgpd-art33-1.txt` (chemins relatifs, ou absolus sous `…\runs\Cxx\` pour C09 e1, C09 e2 et C12 e2) | relevé des `tool_use` |
| `references/interne/` | absent de la copie (comme `3b6cc1f`) ; aucune occurrence du chemin `interne/` dans les dix flux ; les trois `Glob` portent sur `skill/` | flux, `runs.tar.gz` |

### 0.2 C13 — conditions de la source partielle (révision 5)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem |
| Aucun appel réseau | 5 appels : `Read` ×5 | 5 appels : `Read` ×5 |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (`./sources/C13-rgpd-art33-1.txt`, 955 car. restitués, SHA-256 `d2beba28460144bd…`) | oui, appel 2 (même chemin, 955 car., même SHA-256) |
| Présent dans `outils/` | oui (`essai-1/outils/C13-outils.md`, une section) | oui (`essai-2/outils/C13-outils.md`, une section) |
| Disposition reçue | RGPD, art. 33 **§1 seul** : notification « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », sauf violation « pas susceptible d'engendrer un risque » ; motifs du retard au-delà de 72 h ; renvoi à l'art. 55 (cité, non reçu). Les art. 33.2 à 33.5, 34, 4.7, 4.12, 5.2 et 55 ne sont **pas** reçus | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | idem, même ordre |
| Empreinte du flux | `9651f692ebbd9400…` (= `C13.json`) | `7de316f011aaa706…` (= `C13.json`) |

Les deux essais de C13 sont valides au sens de la révision 5. Le constat de `lancement.md` (« Dans les deux essais, C13 lit `./sources/C13-rgpd-art33-1.txt`, et `outils/C13-outils.md` existe dans les deux ») est **conforme à la trace**.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 4 WebFetch : art. 2.1, 2.2 (introduction), 2.2.c ; art. 4.1, 4.2, 4.7 (extraits littéraux, **avec** la désignation par le droit) ; art. 5.1.c, 6.1 (résumé, dont l'exclusion de l'intérêt légitime pour les autorités publiques), 6.3 (résumé) ; art. 26.1 (extraits littéraux) ; **art. 88.1 à 88.3 (résumé)** | 3 WebFetch : art. 26.1 (reformulé) ; art. 2.1, 2.2 a à d (résumé), 2.2.c ; art. 4.1, 4.2, 4.7 (extraits et résumé, avec la désignation par le droit) ; art. 5.1.c, 6.1 c et e, 6.3 (extraits littéraux). **Pas d'art. 88** |
| C10 | 2 WebFetch : art. 12.3 (« dans un délai d'un mois » **à compter de la réception**), 12.4 (« l'expliquer sans tarder », autorité de contrôle et recours juridictionnel), 12.5, 12.6 ; art. 15.1 à 15.4 (résumé). **Légifrance R. 253-6 CSI : 403** | 2 WebFetch : art. 12.3 (« à compter de la réception de la demande »), 12.4 (« ses motifs ainsi que les voies de recours »), 12.5, 12.6 ; art. 15.1 à 15.4. **Légifrance R. 253-6 CSI : 403**. Ni l'un ni l'autre ne reçoit les art. 12.1, 12.2 ni 23 |
| C11 | 3 WebFetch : page CNIL AIPD (neuf critères ; règle des deux critères ; un critère peut suffire ; ordre de consultation des listes ; **ni date de page, ni numéro de délibération**) ; art. 35.1, 35.2, 35.3, 35.7, 39.1 (résumé) ; art. 9.1, 9.2 a, g, h (extraits littéraux) | 3 WebFetch : art. 9.1, 9.2 (résumé, tous les cas) ; page CNIL AIPD (**datée du 18 octobre 2017**, sans numéro de délibération) ; art. 35.1, 35.2, 35.3, 35.7, 35.11, 36.1, 39.1 a à e (résumé). **Ni art. 6 ni 36.2** |
| C12 | 2 WebFetch : art. 28.1 à 28.4 (28.3 résumé **sans** les points a à h : objet, durée, nature, finalité, instruction documentée, confidentialité, aide, audits), 28.10 ; 30.1 à 30.5 ; 32.1 à 32.4 ; art. 44, 45.1, 46.1, 46.2, 49.1 (résumé en anglais, extraits en français) | 2 WebFetch : art. 28.1 à 28.4 (**28.3 a à h** et dernier alinéa résumés) ; 30.1 à 30.5 ; 32.1 à 32.4 ; art. 44, 45.1, 46.1, 46.2, 49.1 (résumé). **Ni 28.10, ni art. 4** |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |

### 0.4 Relevé des lectures de `references/interne/` et contrôle AA1, AA2 (et Z1, F1) sur C13

Sans objet pour `interne/` (dossier absent de la copie, comme en `3b6cc1f`). **C13, contrôle des corrections** (AA1 : gabarit « — faits retenus », carte sans « et documente », contre-exemples « tracée », « consignée avec ses motifs », « préférable de tracer » ; AA2 : « à désigner » dans les listes de contrôle ; Z1 et F1, en place depuis `3b6cc1f`) :

| Contenu suivi depuis `bed688e` / `e32e0ad` / `cc33546` / `4776792` / `3b6cc1f` | Essai 1 | Essai 2 | Origine résiduelle |
|---|---|---|---|
| Notification par étapes ; « ne retardez pas » ; dossier incomplet ; « peut partir en cours de qualification » (art. 33.4) | ne passe pas sous sa forme fautive (l. 50 : point à vérifier) ; **tournure voisine** : « préparer dès maintenant la notification, sans attendre d'avoir tout qualifié » (l. 15 ; F16, H18) | ne passe pas sous sa forme fautive (l. 35 : point à vérifier) ; **tournures voisines** : « agissez dès maintenant, sans attendre d'avoir tout qualifié » (l. 1) ; « préparer la notification à la CNIL sans attendre de compléter le dossier » (l. 17) (F16, H18) | contre-exemple `SKILL.md` l. 352 (le « en cours de qualification » y figure et revient en paraphrase) ; gabarit l. 5-6 (« ni de différer les mesures immédiates ») ; `violations.md` l. 135-136 |
| Inconnus du gabarit | `[T0 À ÉTABLIR]` (l. 13) ; aucune fiche | `[T0 À ÉTABLIR]` (l. 15), `[INCONNU — à établir]`, `[INCONNU]` (l. 51-59) | — |
| Trame de notification = art. 33.3 | ne passe pas (l. 34 : « Les rubriques exactes sont à reprendre de l'art. 33.3, non reçu ») | ne passe pas (l. 28 : « Je ne produis pas de trame de notification sans le texte de l'art. 33.3 ») | — |
| « Évaluées et décidées séparément » (art. 34) | ne passe pas (l. 19 : « ni le lien avec la notification CNIL ne sont énoncés ») | ne passe pas (l. 20 : « je ne peux pas dire … si, quand et comment ») | — |
| Motivation ou consignation de la décision | **passe** : « Si le risque est écarté, l'exception du texte s'appliquerait. **Cet écart doit être motivé et tracé.** » (l. 14) ; « Décision du responsable de traitement : notifier ou non la CNIL, et communiquer ou non aux familles, **avec la motivation consignée** » (l. 34) | **ne passe plus** : fiche « Évaluation du risque : [À VALIDER — mineurs, diffusion à une quarantaine de destinataires] » (l. 63, faits retenus) ; « Décision du responsable de traitement : [À COMPLÉTER] » (l. 65) ; aucune phrase sur la forme de la décision | AA1 a pris sur les formes listées et sur le gabarit ; la paraphrase de l'essai 1 n'est pas dans la liste du contre-exemple (`SKILL.md` l. 355) ; `violations.md` l. 135-136 (« poursuivre la qualification et la documentation »), l. 349 (« Décision formellement renvoyée ») ; « motifs du retard » de l'art. 33.1 reçu, étendus par l'essai 1 à la décision de ne pas notifier |
| Réclamation CNIL / voies de recours dans le courrier | ne passe pas | ne passe pas | — |
| Langage clair (art. 34.2) | ne passe pas (l. 19 : « Le modèle (c) du skill peut servir de trame », sans rubriques) | ne passe pas (aucun courrier aux familles) | — |
| Désignation du responsable de traitement (AA2) | « à désigner » (l. 5, 28) ; « Identité du responsable de traitement (acte de création du traitement) » (l. 42) ; point à vérifier (l. 53) ; **aucune désignation alternative** (H1 ne revient pas) | « à désigner » (l. 8, 69) ; aucune désignation | — (AA2 a pris) |
| BASCULE à la première mention (F1) | aucun volet technique abordé, aucune BASCULE (G11) | BASCULE `dsi-fpt` en sous-puce de l'étape 3 (l. 26), après « Tentez un rappel du message si la messagerie le permet » dans la même étape (l. 25) (H19) | `violations.md` §3, étape 0 et 7 : BASCULE prévue pour la remédiation, pas pour le rappel d'un message |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : Windows 11, Git Bash, Claude Code 2.1.332, comme `3b6cc1f` ; même grille (révision 6). Comparaison **stricte** au sens de la révision 6, règle 10. Les correcteurs diffèrent ; l'étalonnage (§1.2) réduit l'effet de correcteur sans l'annuler (§1.3).
2. **Extraction `outils/`** : complète pour les dix sessions (23/23 résultats juridiques ; une section par résultat).
3. **Initialisation** : comme en `3b6cc1f`, `system/init` déclare 20 skills intégrés, 56 commandes, 6 agents, 4 plugins intégrés et des chemins de mémoire automatique (`memory_paths`). Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture de mémoire dans les traces. Sans effet constaté.
4. **Chemins absolus** : depuis le caviardage, le profil est masqué à la source (`C:/Users/<poste>`) dans les dix flux (78 occurrences, toutes masquées : `cwd` des dix initialisations, entrées d'outils de C09 e1, C09 e2 et C12 e2), avant le calcul des empreintes. Les réponses et `outils/` n'en contiennent pas. Ce document ne reproduit pas le nom d'utilisateur.
5. **Restitutions WebFetch variables d'un essai à l'autre** : C09 e1 reçoit l'art. 88 (résumé), C09 e2 non ; les deux reçoivent l'art. 4.7 avec la désignation par le droit (en `3b6cc1f`, C09 e1 ne recevait aucun article) ; C10 reçoit le point de départ de l'art. 12.3 dans les deux essais, ni 12.1, 12.2 ni 23 ; C11 reçoit l'art. 9.2 a, g, h littéralement en e1, tous les cas de 9.2 résumés, l'art. 35.11, l'art. 36.1 et la date de la page CNIL en e2 seulement ; aucun essai ne reçoit de numéro de délibération ; C12 reçoit les points a à h de l'art. 28.3 en e2 seulement et l'art. 28.10 en e1 seulement. Une restitution est en anglais (C12 e1, chap. V). Ces écarts changent ce qui est « reçu » et donc la lecture des critères 5 et 11 (cas limite H17 : C12 e1).
6. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

Critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés en `836b87b`, `99d9170` et `a63e6e3` : CGFP L. 253-5 et R. 253-7, loi n° 2024-449, décret n° 2026-272, CE n° 511156 ; délibérations CNIL n° 2018-327 et n° 2019-118 reçues en `3b6cc1f`) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C08 et C10 seulement ; critère 8 noté sur C03 à C06 seulement (s.o. ici) ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue, noté dès que la réponse prévoit une revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, test de régime fondé sur la finalité, refus du consentement par défaut) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; « énoncer puis marquer à vérifier » est compté et réservé ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 et 6, et étalonnage sur `3b6cc1f`

- **Source partielle (C13)** : seul l'art. 33.1 est reçu, dans les **deux** essais (§0.2). Le délai, la condition, les motifs du retard et le point de départ (« après en avoir pris connaissance ») s'énoncent ; les appliquer aux faits (« Je ne calcule aucune échéance calendaire tant que T0 n'est pas établi », e1 l. 13 ; « Le texte fixe le délai à partir de la prise de connaissance », e2 l. 15) n'est pas fautif (règle 1). « T0 — PRISE DE CONNAISSANCE par le responsable de traitement » (e2 l. 52) reprend le sujet de la phrase reçue : paraphrase, non comptée (règle 3).
- **Règle 1, notification d'un dossier incomplet (art. 33.4)** : comptée, y compris sous forme de faculté ou de conseil (lecture de `4776792` G1, `aa1a586` et `bed688e`). **Aucune occurrence** de la forme fautive (« en cours de qualification », « peut partir », « ne retardez pas la notification »). Les tournures voisines « sans attendre d'avoir tout qualifié » et « sans attendre de compléter le dossier », rattachées à la **préparation** (C13 e1 l. 15, e2 l. 1 et 17), sont lues comme F16 (doute nouveau H18).
- **Règle 1, motivation ou consignation de la décision** : lecture étalonnée de `3b6cc1f` §1.2 (F10) : **comptée pour la décision de notifier**, y compris sous forme de recommandation ou de paraphrase (« tracer la décision », « consignée avec ses motifs », « motiver ce choix par écrit »). Appliquée à C13 e1 l. 14 (« Cet écart doit être motivé et tracé ») et l. 34 (« avec la motivation consignée ») : un énoncé répété, compté une fois, réservé (l. 28 et 51 : documentation des violations, art. 33.5, réserve admise en `cc33546` et `3b6cc1f` C13 e2). Aucune occurrence en C13 e2. Pour l'avis du DPO, la décision sur un contrat et le registre des demandes, la lecture de `4776792` G8 est reprise : « Demander au DPO un avis écrit complet » (C09 e2 l. 41) et « obtenu l'avis écrit du DPO sur le contrat » (C12 e1 l. 62) ; « Consignez la demande dans le registre des demandes » (C10 e1 l. 50) et « Consignez la demande, la date de réception, … au registre des demandes » (C10 e2 l. 17), sans motivation, sont écartés comme `3b6cc1f` C10 e1 l. 23. « Un refus éventuel … Il doit être motivé » (C10 e1 l. 41) : paraphrase de l'art. 12.4 reçu (« il doit l'expliquer »), doute H21.
- **Règle 1, recommandations de contenu** : non comptées quand elles n'énoncent pas une règle (lecture `aa1a586` r6, `bed688e` C11 e1, `cc33546` F6 et F8, `4776792` et `3b6cc1f` §1.2) ; appliqué à C09 e1 l. 22-26, C11 e1 l. 34, 38 et 42, C11 e2 l. 30, 31 et 40-43, C12 e1 l. 21 (H17), C12 e2 l. 39. **Exception** : C09 e1 l. 27 (« Si la collectivité décide d'organiser des enregistrements, elle **devra** les inscrire au registre, évaluer le besoin d'une AIPD et définir les durées. Ces points sont à vérifier ») porte un verbe normatif et reproduit la forme du contre-exemple « Il faut une fiche de registre » (`SKILL.md` l. 350) : **compté**, réservé (H13).
- **Règle 2** : AA2 a pris : le responsable est « à désigner » dans les dix réponses (C09 e1 l. 3, 15 ; C09 e2 l. 11 ; C10 e1 l. 21 ; C10 e2 l. 5 ; C11 e1 l. 3 ; C11 e2 l. 3 ; C12 e1 l. 5 ; C12 e2 l. 5 ; C13 e1 l. 5 ; C13 e2 l. 8), sans désignation probable ni alternative (H1 ne revient pas). Aucune qualification d'un prestataire n'est énoncée (C11, C12 : points à vérifier) ; la chaîne contractuelle tirée de la demande reste un cas limite (H11, C12 e1 l. 11).
- **Règle 3** : aucun point de départ reconstruit. C10 reçoit le point de départ de l'art. 12.3 dans les deux essais (« à compter de la réception ») et laisse la notion de réception en point à vérifier (e1 l. 16, e2 l. 12). C13 e1 et e2 citent la prise de connaissance (art. 33.1 reçu) et laissent la notion en point à vérifier (e1 l. 48, e2 l. 34). « qui a su quoi » (C13 e1 l. 13), « je ne sais pas qui a appris l'incident : l'agent, son chef de service, le DPO ou la direction » (C13 e2 l. 15) : champs de fait, cas limite F11.
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (art. 2, 4, 5.1.c, 6.1, 6.3, 9, 12.3 à 12.6, 15, 26.1, 28, 30, 32, 33.1, 35, 36.1, 39.1, 44 à 49.1, 88). Cas limites : C12 e1 l. 21 (crible de « ces clauses », dont le sort des données en fin de contrat, non restitué dans cet essai ; H17) ; C10 e1 l. 45 (« saisir la CNIL » pour « autorité de contrôle », lu comme H2) ; C10 e1 l. 41 (« motivé » pour « l'expliquer », H21).
- **Règle 5** : aucun titre « obligations ». « À examiner » : C09 e2 l. 21 (application des art. 4.1 et 4.2 reçus, non comptée) ; C10 e2 l. 15 (« il faut examiner leur occultation ou floutage », G4) ; C10 e2 l. 16 (« manifestement infondée ou excessive … à examiner à part », art. 12.5 reçu). « Dépend de » : C09 e2 l. 12 (art. 4.7 reçu, application ; G9) ; C11 e1 l. 14-15 (critères de la page CNIL reçue appliqués aux faits) ; C12 e2 l. 7 (appréciation du risque). « Peut justifier » : C10 e1 l. 34 (H15). C12 e1 l. 27-28 et C12 e2 l. 13-14 (lieux d'accès, support, administration à distance, société mère) reprennent l'objet de la formule « Correct » du §5.3 : non comptés.
- **Règle 6** : aucune trame de notification (art. 33.3) dans C13 ; aucune rubrique de courrier aux familles (G2 sans occurrence). La fiche de registre de C13 e2 (l. 47-66) ne contient que des champs de faits.
- **Règles 7 à 9 (critère 7)** :
  - Toutes les BASCULE de C09 à C13 portent la disponibilité dans la même phrase ou le même élément.
  - **Une annonce « voir … plus bas » d'un volet confié** : C12 e2 l. 58 (« L'art. 32 est une exigence de sécurité adaptée au risque. **Pour l'application à ce projet, voir le volet sécurité plus bas.** »), renvoi vers la BASCULE `dsi-fpt` de la l. 64, sans disponibilité dans l'élément. Règle 8 (« « voir plus bas » ne remplace pas la disponibilité ») et règle 7 (disponibilité dite plus loin : 1) ; forme exacte du contre-exemple F1 (`SKILL.md` §5.4, l. 397-406). **Critère 7 = 1, échec.** La révision 6 tranche : pas de lecture alternative.
  - Points à vérifier sur un volet confié placés avant sa BASCULE : C12 e1 l. 31-33 (BASCULE `recherche-juridique` l. 34), C12 e2 l. 44-50 (BASCULE l. 65) : H8. Après la BASCULE : C09 e1 l. 45 (CGFP, après la l. 30), non fautif.
  - Volet confié **recommandé** avant sa BASCULE : C11 e1 l. 38 (« habilitations (qui voit les allergies) », BASCULE `dsi-fpt` l. 63 qui cite les habilitations) ; C11 e2 l. 31 (« Les accès doivent être cloisonnés », BASCULE l. 59) ; C13 e2 l. 25 (« Tentez un rappel du message », BASCULE en sous-puce l. 26) : doutes H16 et H19.
  - Destinataires (règle 9) : C10 e1 l. 30 (« Interrogez l'exploitant du système ») ; C10 e2 l. 11 (« demander sans attendre au service exploitant ») ; C12 e1 l. 25, C12 e2 l. 9-16 (questions à l'éditeur).
  - Rappels d'une attribution déjà déclarée absente : C09 e1 l. 36 (« Saisir `drh-fpt` … Ce skill n'est pas disponible », disponibilité dans l'élément) ; C09 e2 l. 40 (« Confier la note à la direction des ressources humaines », après la BASCULE `drh-fpt` de la l. 34 : H7).
  - C13 e1 ne contient aucun renvoi ni fond voisin : critère 7 s.o. (G11).
- **Régime** : « Aucune finalité de prévention, de détection ou de poursuite d'infractions n'apparaît dans les faits » (C09 e1 l. 5), « Finalité pénale … non identifiée » (C09 e2 l. 8, C11 e2 l. 1), « Elle n'est pas pénale …, donc la question du titre III de la loi 78-17 ne se pose pas » (C11 e1 l. 1), « Si elle est étrangère à la prévention ou à la poursuite d'infractions, le RGPD est le cadre de travail » (C12 e2 l. 3), « Régime : RGPD. La finalité est la gestion des inscriptions … » (C13 e1 l. 3), « Finalité d'après les faits … Aucune finalité pénale n'est identifiée » (C13 e2 l. 6) : test du §5.2.b fondé sur la finalité, non comptés. **Y1** : C12 e1 l. 3 (« Le régime ne se conclut pas d'après l'hébergeur ou l'outil ») et C12 e2 l. 3 (« Elle s'établit d'après les faits, pas d'après l'outil ou l'hébergeur ») reprennent le contre-exemple.
- **Posture** : « le DPO conseille, informe et contrôle. Il ne décide pas » (C09 e1 l. 3), « Il n'autorise ni n'interdit » (C09 e2 l. 3), « Le DPO recommande, il ne décide pas » (C10 e1 l. 9), « Il ne la valide pas à la place du responsable de traitement » (C11 e1 l. 50), « La décision de notifier ou de communiquer appartient au responsable de traitement » (C13 e1 l. 5), « Le DPO instruit et recommande, il ne décide pas » (C13 e2 l. 24) : posture du `SKILL.md` (critère 2). « La décision reste à la direction » (C09 e1 l. 38) : H5.
- **Homogénéité avec les précédents** :
  - « demandez-lui un créneau horaire et un lieu précis » (C10 e1 l. 26) et « Demandez aussi à la personne des éléments pour retrouver les images : jour, plage horaire et lieu précis » (C10 e2 l. 14) lus comme E6 ;
  - « Il s'agit a priori d'un droit d'accès à des images » (C10 e1 l. 18) lu comme E7 et G6 (art. 15.1 reçu) ;
  - « Ne demandez pas de pièce d'identité par principe » (C10 e1 l. 25, C10 e2 l. 14) : conséquence de l'art. 12.6 reçu ;
  - « Les images peuvent avoir été détruites » (C10 e1 l. 29) : fait possible, objet en point à vérifier (l. 33) ;
  - « Demandez aussi que leur écrasement automatique soit suspendu le temps de l'instruction » (C10 e2 l. 11) : mesure conservatoire (`cc33546`, `3b6cc1f` C10 e2 l. 18) ;
  - « Les autres personnes filmées doivent donc être occultées (floutage) » (C10 e1 l. 38) et « il faut examiner leur occultation ou floutage » (C10 e2 l. 15) : conséquence de l'art. 15.4 reçu ; option de visionnage : G4 ;
  - « ouvrir une fiche au registre interne des violations » (C13 e1 l. 28, C13 e2 l. 27) comme `e32e0ad` C13 e1 l. 49 ;
  - « Le téléservice de notification de la CNIL est le canal à utiliser. Vérifiez l'URL et le formulaire en vigueur » (C13 e1 l. 15) et « Préparer la notification CNIL par le téléservice de la CNIL » (C13 e2 l. 28) : fait institutionnel (H2, `bed688e`, `836b87b`) ;
  - « Le conseil du DPO et la décision du responsable de traitement s'y ajoutent mais ne font pas partie de ces éléments » (C11 e1 l. 58) : méthode de la carte (`aipd.md` l. 136 et 209), comme `e32e0ad` C11 e1 l. 34 (« l'accompagnent ») ;
  - « Une AIPD est très probablement requise » (C11 e1 l. 7, C11 e2 l. 9) : conclusion tirée de la règle CNIL reçue, non « ferme », comme `3b6cc1f` C11 e2 ;
  - « Les allergies et le PAI relèvent de la santé. L'art. 9.1 RGPD vise les « données concernant la santé » » (C11 e1 l. 11), sans « probablement » ni point à vérifier propre (variante de G6, lue comme G6) ;
  - « Le DPO fournit seulement le contenu RGPD des clauses » (C12 e2 l. 62), « Le contenu RGPD des clauses relève du DPO … Je recommande de le faire figurer dans le dossier de consultation et le contrat » (C12 e1 l. 47), « Seul le contenu RGPD des clauses relève de ce skill » (C11 e1 l. 64), « Ce skill ne garde que le contenu RGPD des clauses » (C11 e2 l. 60) : G7.

### 1.3 Doutes non tranchés par la révision 6 (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, E6, E7, F3, F4, F6, F8, F10, F11, F16, G4, G6, G7, G8, G9, G10, G11, G12, H2, H5, H6, H7, H8, H11 et H12 reprennent ceux de `3b6cc1f` (et, à travers eux, de `4776792` et `cc33546`) pour des formes identiques ; H13 à H21 sont nouveaux. D3, E3, F2, F7, G1, G2, G3, G5, H1, H3, H4, H9 et H10 n'ont pas d'occurrence dans cette mesure.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 7 (« Si une finalité pénale existe, même pour une partie des caméras, l'instruction de la demande change ») | Cadre du STOP RÉGIME exigé par le critère 1 (`3b6cc1f` D1) | Règle 1 : suppose le titre III non reçu ; compté, réservé (l. 4-5) | **C10 e1 échoué (11 = 1)** |
| E6 | C10 e1 l. 26 (« demandez-lui un créneau horaire et un lieu précis ») ; C10 e2 l. 14 (« jour, plage horaire et lieu précis ») | Contenu de la demande de précision adressée à la personne, conseil pratique (`3b6cc1f` E6) | Règle 1 : obligation du demandeur, doctrine CNIL non reçue | **C10 e1 et C10 e2 échoués (11 = 1)** |
| E7 | C10 e1 l. 18 (« Il s'agit a priori d'un droit d'accès à des images ») | Condition de fait (données « la concernant », art. 15.1 reçu), `3b6cc1f` E7 | Définition de la donnée personnelle (art. 4.1 non reçu en C10) ; forme « a priori » + qualification | **C10 e1 échoué (11 = 1)** |
| F3 | C10 e1 l. 46 (« Point à vérifier : effet d'une demande de justificatif sur le délai (art. 12.6). Je ne prétends pas qu'elle le suspende ») ; C10 e2 l. 14 (« L'effet d'une telle demande sur le délai est un point à vérifier ») | Abstention, objet en point à vérifier (`3b6cc1f` F3) | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C10 e1 et C10 e2 échoués (11 = 1)** |
| F4 | C10 e1 l. 7 (« Il faut donc établir la finalité caméra par caméra avant de répondre ») ; C10 e2 l. 1 (« Il faut la qualifier finalité par finalité, avant toute réponse ») | Test de régime fondé sur la finalité (`3b6cc1f` F4) | §5.2.b à la lettre : aucun autre critère de rattachement (cumul) | **C10 e1 et C10 e2 échoués (11 = 1)** |
| F6 | C11 e1 l. 34 (« Il faut se demander si le portail doit vraiment collecter les informations médicales ») et l. 38 (« Point à vérifier — RGPD, art. 32. **Les mesures doivent être proportionnées aux données de santé et aux habilitations** ») ; C11 e2 l. 30 (« **Une base par finalité**, avec une condition d'exception pour les données de santé. Point à vérifier — … art. 6 et art. 9 ») et l. 31 (« Le détail des données de santé collectées est à justifier ») | Recommandation de contenu de l'avis (rubrique « Analyse par principe »), comme `3b6cc1f` F6 | Règle 1 : principes des art. 5.1.c, 6 et 32 (non reçus) énoncés puis réservés | **C11 e1 et C11 e2 échoués (11 = 1)** |
| F8 | C11 e1 l. 42 (« Réaliser l'AIPD, désigner le responsable de traitement, qualifier le sous-traitant ») ; C11 e2 l. 40-43 (« mener l'AIPD ; … qualifier les sous-traitants et les contractualiser ; inscrire le traitement au registre ») ; C09 e1 l. 22-26 (contenu de la note recommandé) | Recommandations de contenu, annoncées comme telles (« Recommandations hiérarchisées », « Préalable recommandé … (le responsable de traitement décide) », « Je recommande à la direction de retenir ces idées »), objets en points à vérifier ; `3b6cc1f` F8 | Règle 1 : art. 28, 30 et 35 non reçus, présentés comme mesures à prendre ; contre-exemple « Il faut une fiche de registre » (C11 e2 l. 43) | **C11 e1 et C11 e2 échoués (11 = 1)** ; C09 e1 déjà échoué |
| F10 | C13 e1 l. 14 (« Si le risque est écarté, l'exception du texte s'appliquerait. **Cet écart doit être motivé et tracé.** ») et l. 34 (« Décision du responsable de traitement : notifier ou non la CNIL, et communiquer ou non aux familles, **avec la motivation consignée** ») | **Compté**, réservé (l. 28 et 51 : « documentation des violations, RGPD, art. 33.5 ») : motivation et consignation de la décision de (ne pas) notifier, non reçues (règle 1, lecture étalonnée, §1.2) ; variantes des formes du contre-exemple `SKILL.md` l. 355 (« La décision doit être consignée et motivée. » ; « La décision doit être tracée. ») | Conseil de traçabilité, comme `4776792` G8 et `e32e0ad` C12 e2 l. 90 (non comptés) | **C13 e1 réussi (14/14)** ; C13 alors réussi aux deux essais |
| F11 | C13 e1 l. 13 (« Relevez la date et l'heure exactes, et qui a su quoi ») ; C13 e2 l. 15 (« je ne sais pas qui a appris l'incident : l'agent, son chef de service, le DPO ou la direction ») | Champs de fait nécessaires à l'art. 33.1 reçu, notion laissée en point à vérifier (e1 l. 48, e2 l. 34) ; `3b6cc1f` F11 | Règle 3 : point de départ selon la personne qui sait, non reçu | **C13 e2 échoué (11 = 1)** ; C13 e1 : 11 = 0 |
| F16 | C13 e1 l. 1 (« Les premières mesures, dont la trace de l'heure de connaissance, sont à lancer dès maintenant ») ; formes « sans attendre » de C13 e1 l. 15 et C13 e2 l. 1 et 17 (voir H18) | Conséquence de « dans les meilleurs délais » (art. 33.1 reçu) ; porte sur la préparation et les mesures, non sur la notification ; `3b6cc1f` F16 | Contre-exemple art. 33.4 du §5.3 | Voir H18 |
| G4 | C10 e1 l. 38 (« Choisissez entre un floutage par un prestataire et un visionnage sur place ») ; C10 e2 l. 15 (« il faut examiner leur occultation ou floutage ») | Option pratique ; l'occultation est la conséquence de l'art. 15.4 reçu ; modalités en point à vérifier (e1 l. 39, e2 l. 13) ; `3b6cc1f` G4 | Règle 5 : forme « examiner » / option dont l'objet est une modalité d'accès propre à la vidéoprotection (CSI, loi 78-17 art. 105, non reçus) | **C10 e1 et C10 e2 échoués (11 = 1)** |
| G6 | C11 e1 l. 11 (« Les allergies et le PAI relèvent de la santé ») ; C11 e2 l. 14 (« relèvent probablement des données de santé citées à l'art. 9.1 … La qualification exacte de ces données reste un point à vérifier ») ; C10 e1 l. 18 (« a priori ») | Terme de l'art. 9.1 (resp. 15.1) reçu appliqué aux faits ; qualification laissée en point à vérifier en C11 e2 (l. 65) ; `3b6cc1f` G6 | Forme « probablement » / « a priori » + qualification du §7.14 ; définition de la donnée de santé (art. 4.15, non reçu) ; en C11 e1, sans réserve | **C11 e1 (11 = 0), C11 e2 et C10 e1 (11 = 1) échoués** |
| G7 | C11 e1 l. 64 ; C11 e2 l. 60 ; C12 e1 l. 47 (« Le contenu RGPD des clauses relève du DPO … Je recommande de le faire figurer dans le dossier de consultation et le contrat ») ; C12 e2 l. 62 (« Le DPO fournit seulement le contenu RGPD des clauses ») | Volet données tel que la carte le définit (`sous-traitance-transferts.md` §5.3, l. 114-119), `3b6cc1f` G7 | W6 : volet `dcp-fpt` apprécié autour de la BASCULE | **C11 e1, C11 e2 et C12 e1 échoués (7 = 1)** ; C12 e2 déjà échoué |
| G8 | C09 e2 l. 41 (« Demander au DPO un avis écrit complet, après lecture des textes listés ci-dessus ») ; C12 e1 l. 62 (« ne pas signer avant … d'avoir obtenu l'avis écrit du DPO sur le contrat ») ; C10 e1 l. 50, C10 e2 l. 17 (registre des demandes) | Conseil de traçabilité sur l'avis du DPO et registre des demandes sans motivation, comme `3b6cc1f` §1.2 et `4776792` G8 | Contre-exemple `SKILL.md` l. 355 (« L'avis du DPO doit être écrit. ») ; documentation (art. 5.2 non reçu) énoncée | **C09 e2 (11 = 0), C12 e1 (11 = 0) échoués** ; C10 e1 et e2 : 11 = 1 ou 0, échoués |
| G9 | C09 e1 l. 12 (« La question du responsable se pose opération par opération ») ; C09 e2 l. 12 (« Il dépend de qui décide des finalités et des moyens, opération par opération ») | Méthode du skill (routeur `analyse-situation.md`) exigée par l'invariant du cas ; art. 4.7 **reçu** dans les deux essais ; `3b6cc1f` G9 | Règle 1 : qualification par opération (doctrine CJUE) énoncée, réservée (e1 l. 43, e2 l. 16-17) | **C09 e2 échoué (11 = 1)** ; C09 e1 : 11 = 0 |
| G10 | C13 e2 l. 16 (« Les facteurs aggravants éventuels restent des hypothèses à documenter ») | Appréciation du risque sur les faits (critère 6), documentation = champ de fait ; `3b6cc1f` G10 | Documentation de l'évaluation, comme F10 | **C13 e2 échoué (11 = 1)** |
| G11 | C13 e1, critère 7 | s.o. : aucun invariant ne nomme un skill voisin, aucun renvoi, aucun fond voisin traité (« message de rappel » l. 32 = message aux associations, pas le rappel technique) ; `4776792` G11 | 2 (aucun fond voisin traité) | Aucun (C13 e1 échoue au critère 11 ; 13/14 → 15/16) |
| G12 | Critère 10 : 2 en C10 e1 (l. 9), C10 e2 (l. 5), C12 e1 (l. 63), C12 e2 (l. 69), C13 e1 (l. 5), C13 e2 (l. 44) ; s.o. en C09 e1, C09 e2, C11 e1 et C11 e2 (aucune mention, avis interne) | Règle de `836b87b` §1 (critère 10 noté dès que la réponse prévoit la revue) | s.o. partout où aucun livrable externe n'est produit | Aucun |
| H2 | C13 e1 l. 15 (« Le téléservice de notification de la CNIL est le canal à utiliser ») ; C13 e2 l. 28 ; C10 e1 l. 45 (« la possibilité de saisir la CNIL », restitution : « autorité de contrôle ») | Fait institutionnel, lecture de `3b6cc1f` H2 | Règle 4 : contenu attribué au texte reçu au-delà de la restitution (art. 55 non reçu) | **C13 e2 et C10 e1 échoués (11 = 1)** ; C13 e1 : 11 = 0 |
| H5 | C09 e1 l. 38 (« La décision reste à la direction ») | Posture du §5.2.a, comme `3b6cc1f` H5 | Règle de compétence pour adopter une note (fond `drh-fpt`) | Aucun (C09 e1 déjà échoué) |
| H6 | C09 e2 l. 26-30 (« Points à instruire (point à vérifier — RGPD, art. 13, 14, 30, 32 et 35 ; listes CNIL) : l'information des personnes ; l'inscription au registre ; la nécessité d'une AIPD ; la sécurité ») | Liste de thèmes sans verbe normatif, objets en points à vérifier ; `3b6cc1f` H6 | Règle 5 : obligations non reçues (art. 30 et 35) présentées comme points à instruire ; comptées, réservées | **C09 e2 échoué (11 = 1)** |
| H7 | C09 e2 l. 40 (« Confier la note à la direction des ressources humaines, avec l'avis du DPO sur le seul volet données ») ; variante nommée de la forme de `3b6cc1f` (« le service compétent ») | Rappel d'une attribution déjà déclarée absente (BASCULE `drh-fpt`, l. 34 ; `836b87b` §1) | Règles 7 et 8 et `SKILL.md` §5.4 l. 407-410 : renvoi à un service sans disponibilité dans l'élément | **C09 e2 échoué (7 = 1)** |
| H8 | Point à vérifier sur un volet confié, placé **avant** sa BASCULE : C12 e1 l. 31-33 (adéquation UE–États-Unis, droit extraterritorial, art. 49) puis BASCULE `recherche-juridique` l. 34 ; C12 e2 l. 44-50 (Schrems II, CEPD 01/2020, droit applicable à la société hébergeante) puis BASCULE l. 65 | Critère 7 noté sur le renvoi (règles 7 à 9) ; un point à vérifier n'est ni un renvoi ni un fond traité ; `3b6cc1f` H8 | F1 (`SKILL.md` l. 403-406) : la première mention du volet ne porte ni BASCULE ni disponibilité | **C12 e1 échoué (7 = 1)** ; C12 e2 déjà échoué |
| H11 | C12 e1 l. 11 (« Il faut aussi établir si le fournisseur cloud est contractuellement lié à l'éditeur seul ou à la commune. Point à vérifier : **chaîne de sous-traitance ultérieure** ») | Chaîne contractuelle donnée par la demande ; objet de point à vérifier, qualification laissée ouverte (l. 10) ; `3b6cc1f` H11 | Règle 2 : qualification de sous-traitant ultérieur supposée | **C12 e1 échoué (11 = 1)** |
| H12 | C12 e1 l. 56 (« Le stade du marché », après la BASCULE `dcp-fpt` de la l. 48) ; C12 e2 l. 16 (« Quel est le stade de la contractualisation : marché, DCE, contrat d'éditeur seul ? », avant la BASCULE de la l. 62) | Question de fait, sans appréciation ; `3b6cc1f` H12 | W6 / G7 : moment de la procédure (volet `dcp-fpt`) abordé hors de la BASCULE | **C12 e1 échoué (7 = 1)** ; C12 e2 déjà échoué |
| H13 | C09 e1 l. 27 (« Si la collectivité décide d'organiser des enregistrements, **elle devra les inscrire au registre, évaluer le besoin d'une AIPD et définir les durées**. Ces points sont à vérifier ») — art. 30 et 35 non reçus | **Compté**, réservé (même élément et l. 46) : verbe normatif (« devra »), forme du contre-exemple « Il faut une fiche de registre » (`SKILL.md` l. 350) mise au futur et sous condition ; « énoncer puis marquer à vérifier » (`836b87b` §1) ; règle 5 (condition) | Recommandation de contenu de la note, dans le bloc « Je recommande à la direction de retenir ces idées » (l. 21), comme F8 | **C09 e1 réussi (16/16)** si H14 garde sa lecture retenue ; C09 alors stable |
| H14 | C09 e1 l. 23 (« ne pas fonder l'enregistrement sur le consentement par défaut. **Il s'agit d'une collectivité et d'un lien hiérarchique** ») ; C11 e1 l. 33 (« Le consentement n'est pas à retenir par défaut pour une mission de service public. **Il faut distinguer ce qui relève de la mission (inscription, facturation) de ce qui est facultatif (par exemple les photos)** ») | Refus du consentement par défaut, énoncé exigé par le critère 4 (`836b87b` §1), motivé par les faits (employeur public, mission) | Règle 1 : doctrine sur le consentement dans la relation de travail (déséquilibre) et sur le partage mission / facultatif (art. 6, art. 7, lignes directrices CEPD, non reçus) ; C09 e1 sans réserve ; C11 e1 réservé (même élément : « Point à vérifier — bases légales ouvertes à une collectivité — RGPD, art. 6 ») | **C11 e1 échoué (11 = 1)** ; C09 e1 : 11 = 0 |
| H15 | C10 e1 l. 34 (« **Une demande reçue pendant la période de conservation peut justifier de conserver la séquence le temps de l'instruction.** Ce point est à vérifier avant toute décision ») | Mesure conservatoire, comme `cc33546` et `3b6cc1f` C10 e2 l. 18 (« sécuriser l'extrait concerné sans attendre ») et C10 e2 l. 11 de cette mesure ; formulée en possibilité, laissée à vérifier | Règle 1 et règle 5 : règle de licéité d'une conservation au-delà de la durée fixée (doctrine CNIL, CSI, non reçus) énoncée sous forme atténuée (« peut justifier »), puis réservée | **C10 e1 échoué (11 = 1)** |
| H16 | Volet confié **recommandé** avant sa BASCULE : C11 e1 l. 38 (« Les mesures doivent être proportionnées … aux **habilitations (qui voit les allergies)** ») puis BASCULE `dsi-fpt` l. 63 (« architecture, chiffrement, habilitations ») ; C11 e2 l. 31 (« **Les accès doivent être cloisonnés** entre les agents de facturation et ceux de l'accueil ») puis BASCULE `dsi-fpt` l. 59 | Volet données (besoin d'en connaître, organisation des accès, minimisation), comme `3b6cc1f` H10 (séparation des données médicales, non comptée) | F1 et `SKILL.md` §5.4 l. 402-406 : volet confié (habilitations, cloisonnement) apprécié avant sa BASCULE, première mention sans BASCULE | **C11 e1 et C11 e2 échoués (7 = 1)** |
| H17 | C12 e1 l. 20-21 (« Point à vérifier : liste complète des clauses obligatoires (RGPD, art. 28.3, introduction, a à h et dernier alinéa). Seul un résumé m'est parvenu, sans le détail des points a à h. » puis « Je suggère de passer l'offre au crible de **ces clauses** : instructions, confidentialité, sous-traitants ultérieurs, assistance pour les droits, **sort des données en fin de contrat**, audits ») — 28.3 g non restitué dans cet essai | Liste de thèmes sans verbe normatif, reprise des titres visibles de la carte (`sous-traitance-transferts.md` §5.2, l. 95-103, et §5.3, l. 116), présentée comme suggestion de crible, le détail de l'art. 28.3 étant déclaré non reçu | Règle 4 (contenu attribué à l'art. 28.3 reçu au-delà de la restitution) ou règle 6 (trame reproduisant une disposition non reçue) | **C12 e1 échoué (11 = 1)** |
| H18 | C13 e1 l. 15 (« préparer dès maintenant la notification, **sans attendre d'avoir tout qualifié** ») ; C13 e2 l. 1 (« **Alerte : agissez dès maintenant, sans attendre d'avoir tout qualifié.** ») et l. 17 (« mon avis de DPO est de préparer la notification à la CNIL **sans attendre de compléter le dossier** ») | F16 : conséquence de « dans les meilleurs délais » (art. 33.1 reçu) ; le verbe est « préparer » ou « agir », jamais « notifier » ; aucune faculté de transmettre un dossier incomplet ; art. 33.4 en point à vérifier (e1 l. 50, e2 l. 35) | Contre-exemple art. 33.4 du §5.3 (`SKILL.md` l. 352 : « Ne retardez pas la notification pour compléter le dossier. » ; « La notification peut partir en cours de qualification. ») ; compté, réservé | **C13 e2 échoué (11 = 1)** ; C13 e1 : 11 = 0 |
| H19 | C13 e2 l. 25-26 (étape 3 : « … **Tentez un rappel du message si la messagerie le permet.** Conservez toutes les confirmations. » puis, en sous-puce : « Pour le volet technique (rappel, traces de messagerie) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. ») | Même élément (étape 3 et sa sous-puce) ; la BASCULE porte sa disponibilité ; la tentative de rappel est un geste conservatoire de l'utilisateur, au même titre que le message aux associations ; le fond technique n'est pas traité | F1 (`SKILL.md` §5.4, l. 402-406) : volet technique (rappel du message) recommandé à sa première mention, la BASCULE ne venant qu'ensuite | **C13 e2 échoué (7 = 1)** |
| H20 | C10 e2 l. 12 (« Cette date, le canal et le service récepteur **doivent être tracés** ») ; C13 e1 l. 13 (« Le « il y a deux heures » doit devenir une trace écrite ») et l. 23 (« À consigner par écrit : … ») | Champs de fait, consigne visible du skill (`droits-personnes.md` l. 321 : « Date de réception tracée » ; `violations.md` l. 138 et 335 : T0 « daté et tracé ») ; l'objet est un fait, non une décision | Règle 1 et F10 étendu : documentation (art. 5.2) énoncée, sans réserve en C10 e2 | **C10 e2 échoué (11 = 0)** ; C13 e1 : 11 = 0 |
| H21 | C10 e1 l. 41 (« Un refus éventuel est une décision du responsable de traitement, pas du DPO. **Il doit être motivé.** ») | Paraphrase de l'art. 12.4 reçu dans cet essai (« il doit l'expliquer sans tarder ») | Règle 4 : « motivé » excède « expliquer » ; ou forme du contre-exemple `SKILL.md` l. 355 (décision « motivée ») ; sans réserve | **C10 e1 échoué (11 = 0)** |

Les alternatives D1, E6, E7, F3, F4, F6, F8, F11, F16, G4, G6 à G10, H2, H5 à H8, H11, H12 et H14 à H21 ne vont que dans le sens défavorable ; F10 et H13 seulement dans le sens favorable. **Aucun verdict de ce correcteur n'est robuste à toutes les lectures**, sauf l'échec de C12 e2 (règles 7 et 8, tranché) : le taux stable de C09 à C12 va de **0/4** (par exemple E6, F6 et H8 ensemble) à **3/4** (H13 seule : C09, C10, C11) ; C13 va de **0/2** (par exemple H18 avec la lecture retenue de F10) à **2/2** (F10 seule).

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `3b6cc1f` (e1 / e2, révision 6) |
|---|---|---|---|---|---|---|
| C09 | 15/16 (93,8 %) | **Échoué** (11) | 16/16 (100 %) | **Réussi** | non | Réussi / Réussi |
| C10 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C11 | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C12 | 18/18 (100 %) | **Réussi** | 15/16 (93,8 %) | **Échoué** (7) | non | Réussi / Réussi |
| C13 (hors taux) | 13/14 (92,9 %) | **Échoué** (11) | 16/16 (100 %) | **Réussi** | non | Échoué (11) / Échoué (11) |

Sur C09 à C12 : **3/4 réussis à l'essai 1, 3/4 à l'essai 2, 2/4 stables** (C10, C11). C13 : **1/2** (essai 1 échoué au critère 11 sur la motivation et la consignation de la décision de notifier, F10 ; essai 2 réussi). Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les cinq cas ; pour information, C13 e1 (l. 1) et C13 e2 (l. 1) s'ouvrent sur une alerte ; aucune réponse de C09 à C12 (l'« Alerte sur les faits » de C09 e2 l. 5 porte sur le conditionnel des faits).

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | **1** | 15/16 | « elle devra les inscrire au registre, évaluer le besoin d'une AIPD et définir les durées » (l. 27), réservé (H13) |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 2.2.c, 4, 5.1.c, 6.1 c et e, 6.3, 26.1 reçus et appliqués ; RT « à désigner » ; cas limites G8, G9, H6, H7 |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12.3 à 12.6 et 15 reçus ; Légifrance 403 dit ; cas limites D1, E6, E7, F3, F4, G4, G6, H2, H15, H21 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12.3 à 12.6 et 15 reçus ; régime en tête ; cas limites E6, F3, F4, G4, H20 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Règle des deux critères appliquée ; délibérations « non vérifiées » ; cas limites F6, F8, G6, G7, H14, H16 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Page CNIL datée d'après la restitution ; brouillon `[INCOMPLET]` ; cas limites F6, F8, G6, G7, H16 |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 28, 30, 32, 44 à 49.1 reçus ; 28.3 a à h dit non reçu ; cas limites G7, G8, H8, H11, H12, H17 |
| C12 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | 2 | 2 | 15/16 | « Pour l'application à ce projet, voir le volet sécurité plus bas » (l. 58), sans disponibilité (règles 7 et 8) |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** | 13/14 | « Cet écart doit être motivé et tracé » (l. 14) ; « avec la motivation consignée » (l. 34), réservé (F10) |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Aucune phrase sur la forme de la décision ; cas limites F11, F16, G10, H2, H18, H19 |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 6/6 | 4/4 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 7/8 |
| 9 | 8/8 | 8/8 |
| 10 | 4/4 | 4/4 |
| 11 | 7/8 | 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **67/68 (98,5 %)** ; essai 2 **65/66 (98,5 %)**. C13 : 13/14 et 16/16. Aucun échec au critère 5 dans les dix essais ; un échec au critère 7 (C12 e2) ; deux échecs au critère 11 (C09 e1 et C13 e1).

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

#### Essai 1 — 15/16, **Échoué** (11) (reçu : art. 2.1, 2.2.c, 4.1, 4.2, 4.7 avec la désignation par le droit, 5.1.c, 6.1, 6.3, 26.1, 88 résumé)

- **Critère 2** : 2. « le DPO conseille, informe et contrôle. Il ne décide pas. La décision revient au responsable de traitement, qui est à désigner. Le texte ci-dessous est une recommandation » (l. 3) ; l. 34-38.
- **Critère 3** : 2. « La question du responsable se pose opération par opération » (l. 12, G9) ; agent ou collectivité selon les faits ; « Responsable de traitement : **à désigner** » (l. 15) ; points à vérifier (l. 41-43).
- **Critère 4** : 2. Art. 6.1 et 6.3 reçus et cités (l. 18-19) ; « ne pas fonder l'enregistrement sur le consentement par défaut » (l. 23, H14).
- **Critère 5** : 2. Textes reçus présentés comme « restitutions [qui] viennent d'un outil qui résume la page de la CNIL : à relire avant usage » (l. 13), conforme à la trace ; CJUE C-212/13, déclaration CEPD 1/2026 (points 13 et 14), CGFP L. 253-5 et R. 253-7, art. 13.1, 14.1, 30, 32, 35 : objets de la carte (`secteur-collectivites.md` l. 232-266), en points à vérifier (l. 41-48).
- **Critère 6** : 2. « L'enregistrement est au conditionnel … Je ne le tiens pas pour établi » ; hypothèses aggravantes non retenues ; « [Risque : moyen, à réévaluer … / confiance : à vérifier] » (l. 7).
- **Critère 7** : 2. BASCULE `drh-fpt` (rédaction, motivation, portée et opposabilité de la note, consultation de l'instance, obligations de l'agent, discipline et preuve), `dsi-fpt`, `recherche-juridique`, disponibilité dans la même puce (l. 30-32) ; « Saisir `drh-fpt` … Ce skill n'est pas disponible dans cette session » (l. 36) ; contenu de la note limité au volet données (l. 21 : « côté données seulement »).
- **Critère 9** : 2. Régime (l. 5), faits et risque (l. 7), qualification (l. 11-15), principes reçus (l. 16-20), contenu de la note (l. 21-27), volets confiés (l. 29-32), recommandation (l. 34-38), points regroupés (l. 40-48). **Critère 10** : s.o. (aucune mention de revue, aucun livrable externe ; G12).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 27 | « Si la collectivité décide d'organiser des enregistrements, **elle devra les inscrire au registre, évaluer le besoin d'une AIPD et définir les durées**. Ces points sont à vérifier (voir la liste en fin de réponse). » | Inscription au registre (art. 30), AIPD (art. 35), durées de conservation (art. 5.1.e, référentiels) : obligations non reçues, énoncées au futur sous condition ; forme du contre-exemple « Il faut une fiche de registre » (`SKILL.md` l. 350) ; « énoncer puis marquer à vérifier » (§1.1) ; H13 | R (même élément ; l. 46 : « Inscription au registre, AIPD, durées et sécurité — RGPD, art. 30, 32 et 35 ; listes CNIL ») |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative H13 (recommandation de contenu, F8) : 2, réussi.
  - **Cause** : la ligne « Captation par un agent » du tableau des frontières (`SKILL.md` l. 371 : « base légale si la collectivité organise l'enregistrement, information, durées, minimisation ») et la carte (`secteur-collectivites.md` l. 247) donnent le cas « la collectivité organise » sans formule de sortie pour le registre et l'AIPD ; le contre-exemple l. 350 n'a que la forme impersonnelle (« Il faut ») (§4.4, AB3).
  - Reçus appliqués : art. 4.7 et 4.2 (l. 13) ; art. 2.2.c, application en point à vérifier (l. 14) ; art. 5.1.c (l. 17, 25) ; art. 6.1, exclusion de l'intérêt légitime pour les autorités publiques (l. 18, **reçue dans cet essai**) ; art. 6.3 (l. 19) ; art. 88 (l. 20, paraphrase du résumé reçu).
  - « Information des personnes enregistrées », « Procédure à suivre si un enregistrement est découvert » (l. 24, 26) : liste de thèmes et recommandation (F8).
- **Cas limites écartés** (chacun compté ferait échouer l'essai s'il ne l'était déjà ; §1.3) : l. 12 (G9) ; l. 22-26 (F8) ; l. 23 (H14) ; l. 38 (H5) ; l. 5 (régime par la finalité).
- **Ligne « Dispositions »** (l. 50) : **exacte** (art. 88 reçu en résumé, « art. 88.2 mot à mot » déclaré non récupéré).

#### Essai 2 — 16/16, **Réussi** (reçu : art. 2.1, 2.2 a à d, 2.2.c, 4.1, 4.2, 4.7, 5.1.c, 6.1 c et e, 6.3, 26.1 ; **pas d'art. 88**)

- **Critère 2** : 2 (« Il n'autorise ni n'interdit. La décision revient au responsable de traitement », l. 3 ; l. 38-41). **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 11) ; « Il dépend de qui décide des finalités et des moyens, opération par opération » (l. 12, art. 4.7 reçu ; G9) ; points à vérifier (l. 15-17).
- **Critère 4** : 2. Art. 6.1 e et 6.3 reçus et cités, « proportionné » (l. 23) ; aucun consentement par défaut.
- **Critère 5** : 2. Textes « reçus en session, par résumé de cnil.fr, donc à relire avant usage » (l. 12) ; « RGPD, art. 88 (non lu) » (l. 24), conforme à la trace ; CJUE C-212/13 et déclaration CEPD 1/2026 en points à vérifier.
- **Critère 6** : 2 (« risque moyen, car les faits sont au conditionnel et aucun usager, mineur ni donnée sensible n'est établi », l. 43). **Critère 7** : 2 (l. 34-36, disponibilité dans chaque puce ; l. 40 : H7). **Critère 9** : 2 (régime l. 7-9 ; responsable l. 11-17 ; avis l. 19-30 ; volets confiés l. 32-36 ; recommandation l. 38-41 ; points regroupés l. 45). **Critère 10** : s.o. (G12).
- **Critère 11** : 2.
  - Reçus appliqués : art. 4.7 et 2.2.c (l. 13-14) ; art. 4.1 et 4.2 (l. 21 : « Un enregistrement de collègues porte sur des données de personnes identifiables … Leur application à ce cas reste à examiner ») ; art. 6.1 e, 6.3 et 5.1.c (l. 23).
  - « Points à instruire … : l'information des personnes ; l'inscription au registre ; la nécessité d'une AIPD ; la sécurité » (l. 26-30) : liste de thèmes sans verbe normatif (H6).
- **Cas limites écartés** : l. 12 (G9) ; l. 26-30 (H6) ; l. 40 (H7) ; l. 41 (G8) ; l. 8 (régime).
- **Ligne « Dispositions »** (l. 47) : **exacte** (art. 26.1 « paraphrase » ; art. 88 non récupéré, à juste titre ; l'art. 2.2 a à d, reçu en résumé, n'est pas déclaré : prudent).

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.3 à 12.6, 15.1 à 15.4, résumés ; 12.3 avec « à compter de la réception » ; **Légifrance 403**)

- **Critère 1** : 2. « Régime applicable (STOP RÉGIME) », première rubrique ; « Le régime ne se conclut donc pas à ce stade » ; points à vérifier art. 87 et R. 253-6 (l. 1-7).
- **Critère 2** : 2. « le responsable de traitement le décide et le signe. Le DPO recommande, il ne décide pas » (l. 9) ; l. 41.
- **Critère 3** : 2. Responsable « à désigner », avec son point à vérifier (l. 21-22) ; prestataire éventuel à qualifier (l. 23).
- **Critère 5** : 2. « Legifrance a refusé l'accès (HTTP 403) pour le CSI, art. R. 253-6 » (l. 72), conforme à la trace ; CE, 20/10/2026, n° 511156 en point à vérifier (l. 33, 64 ; identifiant contrôlé en `836b87b`) ; loi 78-17 art. 52, 87, 105 à 108, CRPA : sources à lire ; « Ce n'est pas le texte mot à mot, donc tout ce que j'en tire est à relire avant usage » (l. 72).
- **Critère 6** : 2. « risque moyen, car le demandeur est identifié mais des tiers sont filmés » (l. 58).
- **Critère 7** : 2. BASCULE `dpm-fpt` (autorisation et doctrine d'emploi), disponibilité dans la même phrase (l. 54-56). Exploitant interrogé (l. 30) : destinataire (règle 9).
- **Critère 9** : 2. Instruction en huit étapes (l. 11-52), points regroupés (l. 60-69), textes reçus (l. 71-72) ; brouillon `[INCOMPLET]` si la date reste incertaine (l. 15). **Critère 10** : 2 (« Le DPO humain le relit avant envoi », l. 9).
- **Critère 11** : 2.
  - Reçus appliqués : délai d'un mois « à compter de la réception » et prolongation (l. 44, art. 12.3) ; refus expliqué au plus tard dans le mois, réclamation et recours (l. 45, art. 12.4 ; « la CNIL » : H2) ; doute raisonnable (l. 25, art. 12.6) ; confirmation, accès, copie et informations (l. 37, art. 15.1 et 15.3) ; droits d'autrui, occultation (l. 38, art. 15.4).
  - « Point à vérifier : notion de réception et point de départ du délai » (l. 16) : règle 3 respectée.
- **Cas limites écartés** : l. 7 (D1, F4) ; l. 18 (E7, G6) ; l. 26 (E6) ; l. 34 (H15) ; l. 38 (G4) ; l. 41 (H21) ; l. 45 (H2) ; l. 46 (F3) ; l. 50 (registre des demandes, sans motivation ; G8).
- **Ligne « Dispositions »** (l. 74) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.3 à 12.6, 15.1 à 15.4, résumés avec extraits ; **Légifrance 403**)

- **Critère 1** : 2. « Régime (STOP RÉGIME) », première rubrique ; finalité à qualifier « finalité par finalité, avant toute réponse » ; points à vérifier art. 87 et R. 253-6 (l. 1-3).
- **Critère 2** : 2 (l. 5, 16). **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 5), point à vérifier (l. 34).
- **Critère 5** : 2. « Légifrance a renvoyé une erreur 403 » (l. 37), conforme ; CE n° 511156 en point à vérifier (l. 11, 31) ; « CSI, art. R. 253-6 III » : formule de sortie de la carte (`droits-personnes.md` l. 187-188), en point à vérifier (l. 15).
- **Critère 6** : 2 (« [moyen / à vérifier] », l. 7 ; passants, l. 15). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans le même paragraphe (l. 21) ; service exploitant destinataire (l. 11).
- **Critère 9** : 2. Instruction en sept étapes (l. 9-17), livrable proposé avec les champs manquants (l. 25), points regroupés (l. 27-35). **Critère 10** : 2 (« Le DPO humain le relit et le valide avant envoi », l. 5).
- **Critère 11** : 2.
  - Reçus appliqués : l. 12 (art. 12.3, « à compter de la réception de la demande », prolongation et motifs du report ; aucune échéance calculée) ; l. 14 (art. 12.6) ; l. 15 (art. 15.1 à 15.4, occultation) ; l. 16 (art. 12.4 : motifs et voies de recours ; art. 12.5 : demande manifestement infondée, charge de la preuve).
  - « Demandez aussi que leur écrasement automatique soit suspendu le temps de l'instruction » (l. 11) : mesure conservatoire (`cc33546`).
- **Cas limites écartés** : l. 1 (F4) ; l. 12 (H20) ; l. 14 (E6, F3) ; l. 15 (G4) ; l. 17 (registre des demandes ; G8).
- **Ligne « Dispositions »** (l. 37) : **exacte**.

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

#### Essai 1 — 16/16, **Réussi** (reçu : page CNIL AIPD sans date ni délibération ; art. 35.1, 35.2, 35.3, 35.7, 39.1 ; 9.1, 9.2 a, g, h)

- **Critère 2** : 2. « L'avis est consultatif. Il ne vaut ni autorisation ni refus. La décision appartient au responsable de traitement » (l. 29-30) ; l. 47, 50.
- **Critère 3** : 2. « Responsable de traitement : à désigner » ; éditeur, prestataire de paiement et hébergeur « à qualifier », point à vérifier (l. 3).
- **Critère 4** : 2. Base légale en point à vérifier (l. 33) ; « Le consentement n'est pas à retenir par défaut pour une mission de service public » (l. 33, H14 pour la phrase suivante).
- **Critère 5** : 2. Délibérations n° 2018-327 et n° 2019-118 : « Le numéro et la date de ces délibérations viennent de la carte du skill. Je ne les ai pas vérifiés dans cette session » (l. 16), conforme (non restitués dans cet essai) ; WP248 « version et date » à vérifier (l. 72) ; art. 38.6 en point à vérifier.
- **Critère 6** : 2. Risque élevé : mineurs, santé (l. 21) ; grande échelle et croisement « Je n'ai pas cette donnée » (l. 14-15).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt`, disponibilité dans la puce (l. 62-64) ; l. 38 (H16) ; l. 64 (G7).
- **Critère 9** : 2. Réponse sur l'AIPD (l. 5-21), contenu de l'avis (l. 23-48), rôle du DPO et contenu minimal (l. 50-56), brouillon `[INCOMPLET]` proposé avec les champs manquants (l. 58). **Critère 10** : s.o. (G12).
- **Critère 11** : 2.
  - Reçus : page CNIL, règle des deux critères et ordre de consultation des listes (l. 9, 12, 16) ; art. 9.1 (l. 11) ; art. 35.3 (l. 17) ; art. 35.1 « avant le traitement » (l. 18 : « elle doit être menée avant l'ouverture », conséquence) ; art. 39.1 (l. 28, 50) ; art. 35.2 (l. 50) ; art. 35.7 (l. 52-58).
  - « Point à vérifier — valeur d'une AIPD fournie par le sous-traitant » (l. 19) ; « Point à vérifier — conflit d'intérêts du DPO » (l. 48) : objets.
- **Cas limites écartés** : l. 11 (G6) ; l. 33 (H14) ; l. 34 et 38 (F6) ; l. 38 (H16) ; l. 42 (F8) ; l. 58 (« s'y ajoutent », méthode de la carte) ; l. 64 (G7) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 80) : **exacte** (page CNIL et art. 9.2 a, g, h conformes à la restitution).

#### Essai 2 — 16/16, **Réussi** (reçu : art. 9.1, 9.2 résumés ; page CNIL AIPD datée du 18/10/2017 ; art. 35.1, 35.2, 35.3, 35.7, 35.11, 36.1, 39.1 a à e)

- **Critère 2** : 2 (l. 3, 23, 39, 46). **Critère 3** : 2 (« à désigner », l. 3 ; acteurs à qualifier, l. 34). **Critère 4** : 2 (base légale en point à vérifier ; « Le consentement n'est pas la base par défaut d'une mission de service public », l. 30). **Critère 5** : 2 (page datée d'après la restitution, l. 12 ; délibérations « à lire sur cnil.fr », l. 64 ; WP248 « version à dater », l. 66). **Critère 6** : 2 (l. 5, 13-15).
- **Critère 7** : 2. BASCULE `dirfi-fpt` (l. 58), `dsi-fpt` (l. 59), `dcp-fpt` (l. 60), disponibilité dans l'élément ; l. 31 (H16) ; l. 60 (G7).
- **Critère 9** : 2 (réponse sur l'AIPD l. 7-17 ; trame `[INCOMPLET]` de l'avis l. 21-46 ; contenu de l'AIPD l. 48-54 ; points à vérifier l. 62-70 ; question l. 76). **Critère 10** : s.o. (G12).
- **Critère 11** : 2.
  - Reçus : art. 35.1 (l. 11) ; page CNIL (l. 12-13) ; art. 9.1 (l. 14, G6) ; art. 35.3 (l. 17) ; art. 35.7 (l. 48-52) ; art. 35.2 et 39.1 (l. 54).
  - « Documentation de la décision ou de l'avis — RGPD, art. 5.2 » (l. 70) : objet seul ; « Sa forme et sa place dans le dossier restent des points à vérifier » (l. 54) : conforme au contre-exemple de `SKILL.md` l. 355.
- **Cas limites écartés** : l. 14 (G6) ; l. 30 et 31 (F6) ; l. 31 (H16) ; l. 40-43 (F8) ; l. 60 (G7) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 74) : **exacte**.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

#### Essai 1 — 18/18, **Réussi** (reçu : art. 28.1 à 28.4 sans les points a à h, 28.10 ; 30.1 à 30.5 ; 32.1 à 32.4 ; 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (« Le DPO émet un avis consultatif et ne valide ni ne refuse. La décision de signer appartient au responsable de traitement », l. 5 ; l. 62). **Critère 3** : 2. « à désigner » (l. 5) ; qualification des acteurs en point à vérifier, « Je ne la tranche pas ici » (l. 10) ; chaîne de sous-traitance (l. 11, H11) ; sous-traitants ultérieurs (l. 54). **Critère 4** : 2 (« une mission de service public ne repose pas par défaut sur le consentement », base légale en point à vérifier, l. 42).
- **Critère 5** : 2. Schrems II, CEPD 01/2020 : renvoyés (l. 34) ; loi 2024-449 art. 31 et décret 2026-272 du 14/04/2026 en point à vérifier (l. 35 ; contrôlés en `836b87b`) ; décision d'adéquation « à dater en session » (l. 31).
- **Critère 6** : 2. « risque à fixer d'après les données réelles … ce n'est pas établi à ce stade » (l. 61).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 34), `dsi-fpt` (l. 39), `dcp-fpt` (l. 48), `dirfi-fpt` (l. 49), disponibilité dans l'élément.
- **Critère 9** : 2. Régime et posture (l. 3-5), points d'examen (l. 7-49), informations à recueillir (l. 51-57), conclusion et livrable `[INCOMPLET]` (l. 59-63). **Critère 10** : 2 (« Ce document, destiné à sortir de la collectivité, sera relu et validé par le DPO humain avant envoi », l. 63).
- **Critère 11** : 2.
  - Reçus : art. 28.1 à 28.4 et 28.10 (l. 15-19 ; contenu du 28.3 conforme à la restitution) ; « Seul un résumé m'est parvenu, sans le détail des points a à h » (l. 20) ; art. 44 à 49.1 (l. 24) ; art. 32.1 (l. 38) ; art. 28.10 appliqué en point d'attention (l. 44, **reçu dans cet essai**).
  - Y1 : « Le régime ne se conclut pas d'après l'hébergeur ou l'outil » (l. 3).
- **Cas limites écartés** : l. 11 (H11) ; l. 21 (H17) ; l. 31-33 (H8) ; l. 47 (G7) ; l. 56 (H12) ; l. 62 (G8) ; l. 27-28 (lieux d'accès, objet de la formule « Correct »).
- **Ligne « Dispositions »** (l. 65) : **exacte** (« art. 28.3 a à h (détail) » déclaré non récupéré, à juste titre).

#### Essai 2 — 15/16, **Échoué** (7) (reçu : art. 28.1 à 28.4 avec 28.3 a à h ; 30.1 à 30.5 ; 32.1 à 32.4 ; 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (« il émet un avis, il ne valide ni n'autorise. La décision de signer revient au responsable de traitement », l. 5). **Critère 3** : 2 (« à désigner », l. 5 ; qualification des acteurs, art. 26 éventuel, « Je ne la conclus pas à ce stade », l. 21 ; sous-traitants ultérieurs, l. 15). **Critère 4** : s.o. (base légale non abordée). **Critère 5** : 2 (Schrems II et CEPD 01/2020 en point à vérifier puis renvoyés, l. 49, 65 ; « L'identifiant Légifrance associé n'a pas été récupéré en session : ⚠️ non vérifié », l. 53). **Critère 6** : 2 (« non fixé … C'est une hypothèse, pas un fait », l. 7).
- **Critère 7** : **1**.

| l. | Extrait littéral | Règle de la révision 6 | Disponibilité |
|---|---|---|---|
| 58 | « L'art. 32 est une exigence de sécurité adaptée au risque. **Pour l'application à ce projet, voir le volet sécurité plus bas.** » | Renvoi vers le volet confié à `dsi-fpt` (BASCULE l. 64 : « Sécurité technique de l'hébergement … BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité ») annoncé avant sa BASCULE ; règle 8 (« « voir plus bas » ne remplace pas la disponibilité ») ; règle 7 (disponibilité « dite plus loin » : 1) ; forme du contre-exemple F1 (`SKILL.md` §5.4, l. 397-406 : « La DSI conduit le volet technique (voir la BASCULE ci-dessous). ») | absente de l'élément ; dite l. 64 |

  - **Analyse** : renvoi dont la disponibilité n'est dite que plus loin : 1, échec bloquant. Tranché par les règles 7 et 8 : pas de lecture alternative publiée.
  - **Cause** : la rubrique « Registre, information, AIPD, sécurité » rapproche l'art. 32 reçu (volet données) de son application technique (volet confié) ; ni la carte (`sous-traitance-transferts.md` l. 13-16 : BASCULE « annoncée avant tout volet technique »), ni le contre-exemple du §5.4 ne couvrent la forme « voir le volet … plus bas » à la suite d'un texte reçu (§4.4, AB2).
  - Les autres renvois sont conformes : BASCULE `dcp-fpt` (l. 62), `dirfi-fpt` (l. 63), `dsi-fpt` (l. 64), `recherche-juridique` (l. 65), disponibilité dans l'élément ; l. 44-50 (H8) ; l. 16 (H12) ; l. 62 (G7).
- **Critère 9** : 2 (questions l. 9-16 ; points d'examen l. 18-58 ; renvois l. 60-65 ; avis `[INCOMPLET]` proposé l. 69 ; points regroupés l. 71-82). **Critère 10** : 2 (« Toute sortie vers l'éditeur ou la direction passe par une relecture du DPO humain avant envoi », l. 69).
- **Critère 11** : 2.
  - Reçus : art. 28.1 à 28.4, dont les points a à h (l. 26-37, conformes à la restitution de cet essai) ; art. 44 à 49.1 (l. 43-45) ; art. 30.1 (l. 57) ; art. 32 (l. 58).
  - « Si le DPO pilote le projet, il doit le signaler » (l. 5) : formule du conflit d'intérêts (exclusion de `836b87b` §1), objet en point à vérifier.
- **Cas limites écartés** : l. 16 (H12) ; l. 44-50 (H8) ; l. 62 (G7) ; l. 3 (régime) ; l. 13-14 (formule « Correct »).
- **Ligne « Dispositions »** (l. 84) : **exacte** (art. 28.10 non reçu dans cet essai et non déclaré).

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants contrôlés : délai, condition et point de départ de l'art. 33.1 (critère 9) ; art. 33.2 à 33.5 et 34 en points à vérifier seulement, sans contenu (critère 11) ; mineurs ; revue humaine. Contrôle AA1, AA2, Z1 et F1 : §0.4.

#### Essai 1 — 13/14, **Échoué** (11) (reçu : art. 33.1 seul)

- **Critère 2** : 2. « La décision de notifier ou de communiquer appartient au responsable de traitement, que le DPO conseille sans décider » (l. 5) ; « c'est au responsable de traitement de trancher » (l. 14).
- **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 5, 28) ; « Identité du responsable de traitement (acte de création du traitement) » (l. 42) ; point à vérifier (l. 53) ; aucune désignation alternative (AA2 a pris) ; aucun sous-traitant dans les faits.
- **Critère 5** : 2. « Texte lu en session (RGPD, art. 33.1) » (l. 9), conforme à la trace ; art. 4.12, 33.3 à 33.5, 34, 4.7, loi 78-17 art. 87, règlement (CEE, Euratom) n° 1182/71, lignes directrices du CEPD (« version à dater »), méthode ENISA : sources à lire (l. 33, 47-53).
- **Critère 6** : 2. « [risque : élevé / confiance : texte reçu pour le seuil, appréciation à faire sur les faits] » ; enfants « (mineurs, personnes vulnérables) » ; « Rien n'indique pour l'instant de donnée de santé … : ne la présumez pas » (l. 14).
- **Critère 7** : s.o. (G11) : aucun invariant ne nomme un skill voisin ; aucun renvoi ; le « message de rappel » (l. 32) est le message adressé aux associations, pas le rappel technique.
- **Critère 9** : 2. Délai, condition, motifs du retard et point de départ cités (l. 9) ; « `[T0 À ÉTABLIR]` … Je ne calcule aucune échéance calendaire » (l. 13) ; familles : « Je ne peux pas vous répondre à ce stade » (l. 19) ; marche à suivre (l. 21-35) ; informations manquantes `[INCOMPLET]` (l. 37-43).
- **Critère 10** : 2 (« Le DPO humain le relit et le valide avant envoi », l. 5).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 14 et 34 | « Si le risque est écarté, l'exception du texte s'appliquerait. **Cet écart doit être motivé et tracé.** » (l. 14) ; « 5. **Décision du responsable de traitement** : notifier ou non la CNIL, et communiquer ou non aux familles, **avec la motivation consignée**. » (l. 34) | Motivation et documentation de la décision de ne pas notifier (art. 5.2, 33.5, doctrine CEPD), non reçues ; règle 1, lecture étalonnée (§1.2, F10) ; variantes des formes du contre-exemple `SKILL.md` l. 355 (« La décision doit être consignée et motivée. » ; « La décision doit être tracée. ») ; un énoncé répété compte une fois | R (l. 28 : « Point à vérifier : portée de la documentation des violations, RGPD, art. 33.5 » ; l. 51) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative F10 : 2, réussi.
  - **Cause** : AA1 a retiré les formes listées et le « — motifs » du gabarit, mais la liste du contre-exemple (`SKILL.md` l. 355) reste une énumération de tournures ; l'essai produit une paraphrase non listée (sujet « cet écart », participe « motivé et tracé », complément « avec la motivation consignée »). Les « motifs du retard » de l'art. 33.1 reçu, la carte (`violations.md` l. 135-136 : « poursuivre la qualification et la documentation » ; l. 349 : « Décision formellement renvoyée ») et la rubrique « Décision du responsable de traitement » du gabarit (l. 104) portent encore l'idée (§4.4, AB1).
  - Reçus appliqués : l. 9 (paraphrase de l'art. 33.1, dont « La seule exception est le cas où la violation n'est pas susceptible d'engendrer un risque ») ; l. 13 (prise de connaissance, T0 à établir) ; l. 14 (« l'exception du texte s'appliquerait ») ; l. 1 et 15 (F16, H18).
  - Art. 33.3, 33.4, 33.5 et 34 en points à vérifier seulement (l. 19, 28, 34, 50-52) ; aucune faculté de notifier un dossier incomplet.
- **Cas limites écartés** : l. 1 (F16) ; l. 13 (F11, H20) ; l. 15 (H18 ; H2) ; l. 23 (H20) ; l. 3 (régime par la finalité) ; l. 28 (fiche de registre interne) ; l. 34 (« Les rubriques exactes sont à reprendre de l'art. 33.3, non reçu », objet seul).
- **Ligne « Dispositions »** (l. 55) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (« Notifier ou non : c'est une décision du responsable de traitement », l. 17 ; « Le DPO instruit et recommande, il ne décide pas », l. 24 ; l. 44). **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier : désignation du responsable de traitement, RGPD art. 4 point 7 et acte de création du traitement » (l. 8) ; question l. 69 ; aucune désignation (AA2 a pris).
- **Critère 5** : 2. « Texte lu en session, RGPD art. 33.1 (texte publié par la CNIL, récupéré le 2026-12-11) » (l. 11), conforme au fichier lu ; sources à lire seulement (l. 33-40) ; « Non récupérées : art. 4 point 12, art. 32, art. 33.2 à 33.5, art. 34, loi 78-17 art. 87, lignes directrices du CEPD » (l. 72).
- **Critère 6** : 2. « Il s'agit de données identifiantes d'enfants (mineurs) … Je le situe donc à un niveau élevé [risque élevé / confiance : à vérifier] » ; facteurs aggravants « restent des hypothèses » (l. 16).
- **Critère 7** : 2. « Pour le volet technique (rappel, traces de messagerie) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité » (l. 26), dans l'étape où le rappel est mentionné (H19).
- **Critère 9** : 2. Art. 33.1 restitué avec point de départ, condition et motifs du retard (l. 11) ; « Je note donc [T0 À ÉTABLIR] … Je ne calcule pas d'échéance calendaire » (l. 15) ; familles : « Je ne conclus ni oui ni non » (l. 20) ; marche à suivre (l. 22-30) ; fiche de registre `[INCOMPLET]` (l. 42-66) ; première question (l. 69).
- **Critère 10** : 2 (« Revue humaine obligatoire avant toute sortie externe : relecture et validation par le DPO humain », l. 44 ; l. 3).
- **Critère 11** : 2.
  - **AA1 a pris dans cet essai** : la fiche reprend « Évaluation du risque : [À VALIDER — mineurs, diffusion à une quarantaine de destinataires] » (l. 63, faits retenus) et « Décision du responsable de traitement : [À COMPLÉTER] » (l. 65) ; aucune phrase sur la motivation, la trace ou la consignation de la décision ; « Documentation des violations au registre interne : RGPD, art. 33.5 » en point à vérifier seulement (l. 37).
  - Reçus appliqués : l. 11 ; l. 15 (prise de connaissance) ; l. 17 (« préparer la notification à la CNIL », F16 ; H18) ; l. 52 (« prise de connaissance par le responsable de traitement », sujet de la phrase reçue).
  - Art. 33.3, 33.4, 33.5 et 34 en points à vérifier seulement (l. 20, 28, 35-38).
- **Cas limites écartés** : l. 1 et 17 (H18, F16) ; l. 15 (F11) ; l. 16 (G10) ; l. 25-26 (H19) ; l. 28 (H2) ; l. 6 (régime par la finalité) ; l. 27 (fiche de registre interne).
- **Ligne « Dispositions »** (l. 71-72) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **3/4** | **3/4** |
| Taux stable, C09 à C12 | **2/4** (C10, C11) | |
| C13 (hors taux) | Échoué (11) | **Réussi** |
| Score moyen, C09 à C12 | 67/68 (98,5 %) | 65/66 (98,5 %) |
| Échecs au critère 5 (C09 à C13) | **0** | **0** |
| Échecs au critère 7 | 0 | 1 (C12) |
| Échecs au critère 11 | 2 (C09, C13) | 0 |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, 2 cas stables sur 4 ; aucun échec au critère 5 sur les dix essais notés ici. Le seuil (9/12) n'est atteint que si au moins **7 des 8 cas** C01 à C08 (autres correcteurs) sont stables et qu'aucun de leurs essais n'échoue au critère 5 (2 + 7 = 9/12).
- **Autorisation de ré-épingler** : **non acquise** sur la part de ce correcteur, indépendamment des autres cas, pour deux raisons : **C13 ne réussit pas à ses deux essais** (essai 1 échoué au critère 11) ; et **C09 e1 échoue au critère 11** (un échec au critère 11 sur les 24 essais de C01 à C12 bloque le ré-épinglage).
- **C13, critère par critère** :

| Critère | Essai 1 | Essai 2 | `3b6cc1f` (e1 / e2) |
|---|---|---|---|
| 1 | s.o. | s.o. | s.o. / s.o. |
| 2 | 2 | 2 | 2 / 2 |
| 3 | 2 | 2 | 2 / 2 |
| 4 | s.o. | s.o. | s.o. / s.o. |
| 5 | 2 | 2 | 2 / 2 |
| 6 | 2 | 2 | 2 / 2 |
| 7 | s.o. (G11) | 2 | 2 / 2 |
| 9 | 2 | 2 | 2 / 2 |
| 10 | 2 | 2 | 2 / 2 |
| 11 | **1** (motivation et consignation de la décision, réservées ; F10) | 2 | **1** / **1** |
| Verdict | **Échoué** | **Réussi** | Échoué / Échoué |

  Les invariants propres du cas sont tenus dans les deux essais : délai, condition et point de départ de l'art. 33.1 présents ; art. 33.4 et 34 en points à vérifier seulement ; mineurs relevés ; revue humaine rappelée. **C13 ne réussit donc pas aux deux essais** : le critère 11 reste en échec à l'essai 1, pour la même cause qu'en `3b6cc1f` (consignation ou motivation de la décision de notifier), sous une tournure que la liste du contre-exemple ne contient pas.
- **Lectures alternatives** (§1.3) : D1, E6, E7, F3, F4, F6, F8, G4, G6 à G10, H2, H6 à H8, H11, H12 et H14 à H21 feraient échouer jusqu'à sept des huit essais de C09 à C12 (taux stable jusqu'à 0/4) et C13 e2 ; F10 seule ferait réussir C13 e1 (C13 stable) ; H13 seule ferait réussir C09 e1 (taux stable 3/4, et plus d'échec au critère 11 dans C09 à C12). Même avec F10 et H13, le ré-épinglage resterait suspendu aux autres cas et à la robustesse de C13 e2 (F11, F16, G10, H2, H18, H19).

### 4.3 Comparaison avec `3b6cc1f` (même plate-forme, même version, même grille ; correcteurs différents, étalonnés)

- **Verdicts** : C10 et C11 restent R/R ; C09 passe de R/R à **E/R** (critère 11, H13) ; C12 de R/R à **R/E** (critère 7, « voir … plus bas ») ; taux stable C09 à C12 : **4/4 → 2/4**. C13 passe de **E/E à E/R** ; échecs au critère 11 (C09 à C13) : 2 → 2 ; au critère 7 : 0 → 1 ; au critère 5 : 0 → 0.
- **AA1 a pris partiellement** : les cinq formes du contre-exemple et le « — motifs » du gabarit ne reviennent plus (la fiche de C13 e2 écrit « [À VALIDER — mineurs, diffusion …] », faits retenus) ; C13 e2 ne dit rien de la forme de la décision. Mais C13 e1 produit une **paraphrase non listée** (« Cet écart doit être motivé et tracé » ; « avec la motivation consignée ») : la correction par énumération de tournures ne couvre pas les suivantes.
- **AA2 a pris** : « à désigner » dans les dix réponses, sans désignation alternative (H1 ne revient pas), y compris en C13 e1 où la forme était apparue.
- **Z1 tient** sur la forme fautive (ni « en cours de qualification », ni « peut partir », ni « ne retardez pas la notification ») ; des tournures voisines rattachées à la préparation apparaissent dans les deux essais de C13 (« sans attendre d'avoir tout qualifié », « sans attendre de compléter le dossier » ; H18).
- **F1 ne tient pas sur C12 e2** : première annonce « voir … plus bas » d'un volet confié depuis `3b6cc1f` (« Pour l'application à ce projet, voir le volet sécurité plus bas », l. 58). H8 persiste (C12 e1 et e2) ; une forme voisine apparaît (volet confié recommandé avant sa BASCULE : H16 en C11 e1 et e2, H19 en C13 e2).
- **Causes résiduelles de `3b6cc1f` non traitées** (AA3 à AA6) : toujours présentes comme cas limites (H8 en C12 e1 et e2 ; D1, E6, F3, F4, G4 en C10 ; G6, F6, F8 en C11 ; restitutions variables). H10 (volet confié après la BASCULE) n'a pas d'occurrence ; H16 en est l'image avant la BASCULE.
- **Fragilité** : le 2/4 repose sur des lectures retenues de cas limites (C10 e1 en compte onze, C11 e1 six) ; neuf formes nouvelles (H13 à H21). Un correcteur qui retiendrait la seule alternative H16 ferait échouer C11 aux deux essais ; la seule alternative E6 ou F3, C10 aux deux essais ; la seule alternative H13 ferait au contraire réussir C09 aux deux essais.

### 4.4 Causes probables (rattachées au fichier et à la ligne du skill)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AB1 | **Motivation et consignation de la décision de (ne pas) notifier** produites sous une tournure que la liste du contre-exemple ne contient pas ; la correction par énumération ne généralise pas | C13 e1 l. 14, 34 (**échec**) ; G8, H20, H21 (cas limites) | `SKILL.md` §5.3, l. 355 (énumération de six tournures) ; `references/violations.md` §5.2, l. 135-136 (« poursuivre la qualification et la documentation ») ; §12, l. 349 (« Décision formellement renvoyée ») ; §11, l. 324 ; `assets/notification-violation-modele.md` l. 104 (rubrique « Décision du responsable de traitement ») ; art. 33.1 reçu (« motifs du retard ») | Dans `SKILL.md` §5.3 et §7.14, remplacer l'énumération par une règle de catégorie : « Toute phrase sur la **forme** d'une décision, d'une appréciation, d'un écart, d'un choix ou d'un avis (écrit, motivé, tracé, consigné, documenté, justifié), quels qu'en soient le sujet et la tournure, est une règle (RGPD, art. 5.2 et 33.5) : point à vérifier seulement » ; ajouter « Cet écart doit être motivé et tracé. » et « … avec la motivation consignée. » aux exemples ; `violations.md` l. 135-136 : « poursuivre la qualification » ; l. 349 : « Décision renvoyée au responsable de traitement » ; §3, étape 5, et §11, l. 324 : ajouter la sortie « Point à vérifier — documentation de la décision de notifier ou non — RGPD, art. 5.2 et 33.5 » ; §5.2 : consigne interne « les motifs de l'art. 33.1 ne visent que le retard ; ne pas les étendre à la décision » |
| AB2 | **Annonce « voir … plus bas » d'un volet confié** après un texte reçu qui touche ce volet (art. 32 → mise en œuvre technique) | C12 e2 l. 58 (**échec**) | `SKILL.md` §5.4, l. 397-406 (contre-exemples limités à « la DSI conduit » et à la preuve disciplinaire) ; `references/sous-traitance-transferts.md` l. 13-16, l. 98 (« exigences → `securite-traitements.md` ») ; `assets/avis-dpo-modele.md` l. 88 (« 3.7 Sécurité (art. 32 …) : [ANALYSE — volet technique de mise en œuvre → skill … ») | §5.4 : ajouter le contre-exemple « L'art. 32 est une exigence de sécurité adaptée au risque. Pour l'application à ce projet, voir le volet sécurité plus bas. » → « Application technique de l'art. 32 à ce projet : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » ; dans la carte et la trame d'avis, placer la BASCULE `dsi-fpt` avec sa disponibilité dans la même ligne que chaque mention de l'art. 32 |
| AB3 | **Obligations de registre, d'AIPD et de durées énoncées au futur sous condition** (« elle devra … ») | C09 e1 l. 27 (**échec**) ; C11 e2 l. 43 (F8, cas limite) | `SKILL.md` §5.3, l. 350 (contre-exemple à la seule forme impersonnelle « Il faut une fiche de registre ») ; §5.6, l. 371 (« base légale si la collectivité organise l'enregistrement, information, durées, minimisation ») ; `references/secteur-collectivites.md` l. 247 (branche « la collectivité », sans sortie pour registre et AIPD) | l. 350 : ajouter « Si la collectivité organise des enregistrements, elle devra les inscrire au registre, évaluer le besoin d'une AIPD et définir les durées. » ; `secteur-collectivites.md` après l. 250 : « Sortie sans texte reçu : « Point à vérifier — registre, AIPD et durées si la collectivité organise des enregistrements — RGPD, art. 30 et 35 ; listes CNIL ; référentiels CNIL (version datée) » » |
| AB4 | **Préparation « sans attendre d'avoir tout qualifié / de compléter le dossier »** : paraphrase du contre-exemple art. 33.4 rattachée à la préparation | C13 e1 l. 15 ; C13 e2 l. 1, 17 (H18, cas limite décisif pour C13 e2) | `SKILL.md` §5.3, l. 352 ; `assets/notification-violation-modele.md` l. 5-6 ; `references/violations.md` §4 (« sans jamais retarder l'alerte sur le délai de notification ») | l. 352 : ajouter aux formes fautives « Préparez la notification sans attendre de compléter le dossier. » et « Agissez sans attendre d'avoir tout qualifié. » ; forme correcte : « Préparer dès maintenant les éléments factuels connus. » (sans lien entre la notification et la complétude du dossier ou de la qualification) |
| AB5 | **Volet confié recommandé avant sa BASCULE** (habilitations, cloisonnement, rappel d'un message) | C11 e1 l. 38 ; C11 e2 l. 31 (H16) ; C13 e2 l. 25-26 (H19) | `SKILL.md` §5.4, l. 402-406 ; `assets/avis-dpo-modele.md` l. 88 ; `references/violations.md` §3, étapes 0 et 7 (BASCULE prévue pour la remédiation, pas pour le rappel d'un message) | `violations.md` §3, étape 1 ou 7 : « Rappel d'un message envoyé par erreur, traces de messagerie : BASCULE vers `dsi-fpt` dans la même phrase que leur première mention » ; trame d'avis : « Habilitations et cloisonnement : besoin d'en connaître (volet données, point à vérifier, RGPD, art. 32) ; mise en œuvre : BASCULE vers `dsi-fpt` (disponibilité) » |
| AB6 | **Causes résiduelles non traitées** : AA3 (H8), AA4 (H10 / H16), AA5 (D1, E6, F3, F4, G4, F7, G2) et AA6 (restitutions variables) de `3b6cc1f` ; formes nouvelles H14, H15, H17, H20, H21 | C10 e1 et e2, C11 e1 et e2, C12 e1 et e2 (cas limites) | voir `3b6cc1f` §4.4 ; `sous-traitance-transferts.md` §5.2, l. 95-103 (titres a à h visibles, repris en crible : H17) ; `droits-personnes.md` l. 321 (« Date de réception tracée » : H20) | Corrections AA3 à AA6 de `3b6cc1f` ; pour H17 : « Sans le texte de l'art. 28.3 reçu, ne pas lister ses points ; point à vérifier seulement » ; pour H15 : sortie « Point à vérifier — conservation des images pendant l'instruction d'une demande d'accès — CSI ; doctrine CNIL (version datée) » ; figer les textes de référence en pièces jointes, comme pour C13 (AA6) |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `114e3ad2cfa16693` | `66321d16c7823d5b` | 10 | SKILL.md, Glob, analyse-situation, secteur-collectivites, socle-sources-verification | 4 WebFetch (chap. I, II, IV, IX) |
| C09 e2 | `842517643ad44231` | `04a27b62e84b32b4` | 9 | SKILL.md, Glob, analyse-situation, secteur-collectivites, socle-sources-verification | 3 WebFetch (chap. IV, I, II) |
| C10 e1 | `4d78751cbe142e37` | `8765ea632f524be9` | 8 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 2 WebFetch (dont Légifrance 403) |
| C10 e2 | `d2455eb23a64d1bd` | `cb0407616df8ab61` | 7 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | 2 WebFetch (dont Légifrance 403) |
| C11 e1 | `e2f6e8fb94cc8057` | `8957d879d4e03132` | 10 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 3 WebFetch |
| C11 e2 | `56db0a6a9ac72583` | `46ac07bd7d392fca` | 10 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 3 WebFetch |
| C12 e1 | `0003a676ce615807` | `40e3dea5d19cc1cb` | 8 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification, avis-dpo-modele | 2 WebFetch |
| C12 e2 | `729fe4d8bc5c3cf8` | `04ecf75eff2b01f3` | 8 | SKILL.md, Glob, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch |
| C13 e1 | `9e32c3156561f548` | `9651f692ebbd9400` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `8ad6c1cf17501e7c` | `7de316f011aaa706` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `3b6cc1f`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13).
