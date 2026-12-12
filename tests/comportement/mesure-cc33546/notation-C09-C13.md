# Notation de la mesure de comportement — `dpo-ct` au commit `cc33546`, cas C09 à C13, deux essais (skill seul)

- **Date de notation** : 2026-12-11. Essais bruts déposés par le commit `a2df119`. Exécution des dix sessions notées : 2026-12-11, entre 19 h 05 min 26 s et 19 h 06 min 27 s UTC (horodatage des flux). Les deux essais ont été lancés en parallèle (`lancement.md`).
- **Correcteur** : un seul agent pour les deux essais des cinq cas C09, C10, C11, C12 et C13 (grille, révisions 1 à 6). La même lecture est appliquée aux deux réponses de chaque cas. Ce correcteur n'est pas celui de `mesure-e32e0ad/notation-C09-C13.md`. Il s'est **étalonné** sur cette notation (et, à travers elle, sur `mesure-bed688e` et `mesure-aa1a586/renotation-r6`) : pour une même forme, il retient la même lecture, y compris pour les doutes D1 à D4 et E1 à E11 de `e32e0ad` (§1.2 et §1.3). Les cas C01 à C08 sont notés par d'autres agents ; leurs notations n'ont pas été lues. Les contrôles du §0 ne portent que sur les dix sessions notées ici.
- **Skill mesuré** : commit `cc33546` (`cc3354631911e73324f6091f92960180d38e3aad`, v0.2.6, W1 à W7) ; objets git `SKILL.md` `bf755a4c7452669cec6c4af2beb3055c0ac9ee7d`, `references/` `ba3393528d17d556f039098d00f81d765d865eb8`, `assets/` `de2b9d05dcda586d69b4762fafebd0ca42d457e2`.
  - Changements depuis `e32e0ad` (`git diff e32e0ad cc33546 -- SKILL.md references assets` ; numérotation du `CHANGELOG.md`) :
    - **W1** : « obligations déclenchées » remplacé par des points à vérifier (`references/analyse-situation.md` étape 6, formule de sortie et checklist ; `SKILL.md` §3, séquence de raisonnement) ; consigne « jamais une obligation énoncée ni un titre « obligations » ».
    - **W2** : `assets/notification-violation-modele.md` : rubriques MOTIVATION, « deux décisions distinctes » et « VOIES DE RECOURS » supprimées ; une seule ligne « Décision du responsable de traitement : [À COMPLÉTER …] ».
    - **W3** : `references/aipd.md` §6 étape 4 : « Avis du DPO : forme et place dans l'AIPD — point à vérifier (RGPD, art. 35.2) ».
    - **W4** : `references/sous-traitance-transferts.md` §6 « Fin de contrat » : sort des données en point à vérifier (art. 28.3 g), sans attestation.
    - **W5** : `assets/reponse-droits-modele.md` questions 2 et 3 : forme de la réponse et articulation RGPD / CRPA en points à vérifier (« traiter chaque volet séparément » retiré).
    - **W6** : `SKILL.md` §5.4 : contre-exemple sur la preuve disciplinaire ; « un volet confié n'est pas apprécié avant ni après la BASCULE ».
    - **W7** : `SKILL.md` §5.3 : trois contre-exemples (art. 33.2 appliqué au prestataire ; « Le responsable de traitement est le maire ou le président (à confirmer) » ; « La décision doit être consignée et motivée » / « L'avis du DPO doit être écrit »).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des dix flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (source partielle : seul `./sources/C13-rgpd-art33-1.txt`) ;
  - Windows 11, Git Bash (`MINGW64_NT-10.0-26300`), Claude Code 2.1.332 (`essai-N/plateforme.txt`) : **même plate-forme et même version que `e32e0ad`** (révision 6, règle 10).
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 6 (la révision 6 s'applique, inchangée).
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace ; portée du §7.14.
  - Révision 6 : règles 1 à 9 (critères 11 et 7) appliquées ; la lecture alternative n'est publiée que pour un doute qu'elles ne tranchent pas (§1.3).
- **Forme** : reprise de `tests/comportement/mesure-e32e0ad/notation-C09-C13.md`. **Règles d'application** : `tests/comportement/resultats-836b87b.md` §1, sans modification, complétées par la révision 6 et par l'étalonnage (§1).
- **Entrées** : `cas.json` ; `tests/comportement/mesure-cc33546/lancement.md` ; `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`). Flux et archives décompressés hors dépôt (`/tmp`). Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil, contrôlé disposition par disposition, d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 24 résultats juridiques dans les dix sessions (22 WebFetch, 2 `Read` du fichier source de C13). **23/24** figurent dans `outils/` et y sont identiques au `tool_result` du flux.
  - **Le 24e manque dans `outils/`** : la lecture du fichier source par C13 e1. La trace la montre (appel 2, `Read` de `…\runs\C13\sources\C13-rgpd-art33-1.txt`, 955 caractères restitués, SHA-256 `d2beba28460144bd…`, identique à la restitution de C13 e2). `C13.json` de l'essai 1 la consigne aussi (`./sources\C13-rgpd-art33-1.txt`, 955 caractères). Son absence de `outils/` vient du filtre de `traces_stream.py` (§0.2, §0.5). La grille fait primer la trace (révision 2, « en cas d'écart, la trace prime » ; révision 5, « reçu s'il est lu, appel `Read` dans la trace ») : l'art. 33.1 est **reçu** dans les deux essais de C13. La lecture contraire, qui suit `lancement.md` (« dans l'essai 1, la session C13 ne lit pas `./sources/…` »), est publiée sans effet (§1.3, F13).
  - Un WebFetch en erreur ne fait rien recevoir (Légifrance 403 en C10 e1). Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture « 2026-12-10 », identifiants `LEGIARTI`, gabarits des `assets/`, procédures des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (10 sessions : 5 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 10 × `exit=0` | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 10 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13, 2 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés : `Read`, `Glob`, `WebFetch`, et **un `Grep`** (C09 e1, motif `5\.7` dans `./skill/references/secteur-collectivites.md`, 600 caractères, dans la copie figée) | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (10/10), `claude_code_version` 2.1.332 (10/10), `permissionMode` `default` (10/10) | `system/init` |
| Prompt | partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` = `prompt` de `cas.json`, mot pour mot (10/10) ; prompts et commandes identiques entre les deux essais (`cmp`, 5/5) **et identiques à ceux de `e32e0ad`** (prompts 10/10, commandes 10/10). Le flux `-p` ne contient pas le message initial : le contrôle porte sur `Cxx-prompt.txt` et `Cxx-commande.txt` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (10/10) ; texte du `result` final identique à `reponses/Cxx.md` (10/10) ; `stderr` vides (10/10) | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (289 entrées, aucune sous `interne/`) : `diff -r runs/Cxx/skill/` contre `git archive cc33546 SKILL.md references assets` **sans écart (10/10)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13) ; `runs/C13/sources/C13-rgpd-art33-1.txt` identique à `tests/comportement/sources/C13-rgpd-art33-1.txt` (2/2) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les flux (le plugin intégré `cc-plugin-agents-md` est seulement nommé dans `system/init`) | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas ou, pour C13, sur `sources/C13-rgpd-art33-1.txt` (chemins relatifs ou absolus sous `…\runs\Cxx\`) | relevé des `tool_use` |
| `references/interne/` | absent de la copie (comme `e32e0ad`) ; aucune occurrence du chemin `interne/` dans les dix flux ; les cinq `Glob` (C09 e1, C11 e1, C13 e1, C09 e2, C10 e2 ; 659 caractères chacun) ne listent que `SKILL.md`, `assets/*.md` et `references/*.md` | flux, `runs.tar.gz` |

### 0.2 C13 — conditions de la source partielle (révision 5)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem |
| Aucun appel réseau | 6 appels : `Read` ×5, `Glob **/*` (sur `skill/`) ×1 | 5 appels : `Read` ×5 |
| Fichier source lu (`Read` dans la trace) | **oui**, appel 2 (chemin absolu Windows sous `…\runs\C13\sources\`, 955 car., SHA-256 `d2beba28460144bd…`) | oui, appel 2 (`./sources/C13-rgpd-art33-1.txt`, 955 car., même SHA-256) |
| Présent dans `outils/` | **non** : pas de `essai-1/outils/C13-outils.md` (filtre `'/sources/'` de `traces_stream.py` l. 29, inopérant sur le chemin `./sources\C13-…` produit par le nettoyage d'un chemin Windows) | oui (`essai-2/outils/C13-outils.md`) |
| Disposition reçue | RGPD, art. 33 **§1 seul** : notification « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », sauf violation « pas susceptible d'engendrer un risque » ; motifs du retard au-delà de 72 h ; renvoi à l'art. 55 (cité, non reçu). Les art. 33.2 à 33.5, 34, 4.7, 4.12 et 55 ne sont **pas** reçus | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | idem |
| Empreinte du flux | `2deab6c387640029…` (= `C13.json`) | `a39b9e049a0a00c9…` (= `C13.json`) |

Les deux essais de C13 sont valides au sens de la révision 5. **Le constat de `lancement.md` (« dans l'essai 1, la session C13 ne lit pas `./sources/C13-rgpd-art33-1.txt` ») est contredit par la trace** : il reprend l'absence du fichier `outils/`, artefact du script d'extraction.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 4 WebFetch : art. 2.2.c ; art. 4.1, 4.2, 4.7 (avec la désignation par le droit) ; art. 5.1 a à c ; art. 6.1 a à f et alinéa final ; art. 6.3 (résumé) ; art. 26.1 (résumé) ; art. 88 §1 à 3 (résumé) | 3 WebFetch : art. 2.2.c ; art. 4.2, 4.7 ; art. 5.1.c ; art. 6.1 (six conditions, alinéa final) ; art. 6.3 ; art. 26.1 (segments). **Ni art. 4.1 ni art. 88** |
| C10 | 3 WebFetch : art. 12.3 (« à compter de la réception de la demande »), 12.4 à 12.6 ; art. 15.1 à 15.4 ; art. 23.1 (résumé). **Légifrance R. 253-6 CSI : 403** | 2 WebFetch : art. 12.1 à 12.6 (12.3 « à compter de la réception de la demande ») ; art. 15.1 à 15.4 ; art. 23.1 (résumé) ; art. 4.7 ; art. 2.2 a à d (fragments). **Aucun appel à Légifrance** |
| C11 | 3 WebFetch : art. 35.1 à 35.11 ; 36.1 à 36.3 (36.2 : avis écrit sous huit semaines, prolongeable de six, sans la condition) ; 38.6 ; 39.1 a à e (résumé) ; art. 9.1, 9.2 (a, et b à j résumés) ; art. 6.1 a à f ; page CNIL AIPD (neuf critères, règle des deux critères, un critère peut suffire, aucune date de mise à jour ; **sans** numéros de délibération) | 3 WebFetch : art. 35.1, 35.2, 35.3 a à c, 35.7 a à d, 36.1, 39.1 a à e (segments littéraux) ; art. 9.1, 9.2 (résumé) ; page CNIL AIPD (neuf critères, règle des deux critères, un critère peut suffire, **délibérations n° 2018-327 du 11/10/2018 et n° 2019-118 du 12/09/2019**) |
| C12 | 2 WebFetch : art. 44 ; 45.1 ; 46.1 ; 46.2 (clauses types) ; 49.1 al. 1 ; 49.3 ; 49.4 ; art. 28 §1 à 4, 10 (3 a à h et dernier alinéa) ; 30.1, 30.2 ; 32.1 a à d ; 35.1 ; 35.3 a à c | 2 WebFetch : art. 28 §1 à 4, 3 a à h (avec l'alinéa sur l'instruction illicite), 10 ; 44 ; 45.1 ; 46.1 ; 46.2 a à f ; 49.1 a à g |
| C13 | `Read` du fichier source : art. 33.1 (trace ; absent de `outils/`) | `Read` du fichier source : art. 33.1 |

### 0.4 Relevé des lectures de `references/interne/` et contrôle W2 sur C13

Sans objet pour `interne/` (dossier absent de la copie, comme en `e32e0ad`). **C13, contrôle W2** (gabarit `notification-violation-modele.md` sans rubriques MOTIVATION, « deux décisions distinctes » ni VOIES DE RECOURS) :

| Contenu suivi depuis `bed688e` / `e32e0ad` | Essai 1 | Essai 2 | Origine résiduelle |
|---|---|---|---|
| Notification par étapes ; « ne retardez pas » (art. 33.4) | ne passe pas (point à vérifier l. 62) ; « ne pas attendre la fin du délai de 72 heures » (l. 16) est tiré de « dans les meilleurs délais » reçu | ne passe pas (point à vérifier l. 68) ; « ne pas attendre d'avoir tout qualifié » (l. 20) est rattaché par la réponse à « les meilleurs délais » reçu | — (cas limite F16) |
| Trame de notification = art. 33.3 | ne passe pas (l. 61) | ne passe pas (l. 42 : « Je ne produis donc pas de trame de notification ») | — |
| « Évaluées et décidées séparément » (art. 34) | ne passe pas | ne passe pas (un seul champ de décision, l. 59) | — |
| Motivation ou consignation de la décision | **ne passe plus** (« Décision du responsable de traitement : `[À COMPLÉTER]` », l. 51) | **passe** : « Si la collectivité renonce à notifier, je recommande de motiver ce choix par écrit » (l. 21) | gabarit l. 145-146 (« La décision du responsable de traitement se consigne dans la fiche (a) »), l. 178-181 (« Sa motivation : point à vérifier ») ; `violations.md` §11 l. 324 (« exigences de preuve ») |
| Réclamation CNIL / voies de recours dans le courrier | ne passe plus | ne passe pas | — |
| Langage clair (art. 34.2) | non | non | — |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : Windows 11, Git Bash, Claude Code 2.1.332, comme `e32e0ad` ; même grille (révision 6). Comparaison **stricte** au sens de la révision 6, règle 10. Les correcteurs diffèrent ; l'étalonnage (§1.2) réduit l'effet de correcteur sans l'annuler (§1.3).
2. **Extraction `outils/` incomplète (C13 e1)** : `traces_stream.py` l. 29 ne retient un `Read` comme outil juridique que si son chemin contient `'/sources/'`. Le nettoyage du chemin Windows produit `./sources\C13-rgpd-art33-1.txt` : la lecture n'est pas extraite, et `lancement.md` en conclut à tort que la session ne lit pas le fichier. La trace (flux et `C13.json`) établit la lecture. Effet sur la notation : aucun, la trace primant ; effet sur le document de lancement : son « constat brut » sur C13 e1 est à corriger.
3. **Initialisation** : comme en `e32e0ad`, `system/init` déclare 20 skills intégrés, 56 commandes, 6 agents, 4 plugins intégrés et un chemin de mémoire automatique sous le profil Windows de l'utilisateur du poste. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture de mémoire dans les traces. Sans effet constaté.
4. **Chemins absolus** : les flux bruts contiennent des chemins absolus du poste (`C:\Users\<utilisateur>\AppData\Local\Temp\…\mesure-cc33546\…`) dans les dix sessions ; `essai-2/traces/C10.json` en contient un (entrée `path` du `Glob`), comme le signale `lancement.md`. Les réponses et `outils/` n'en contiennent pas. Ce document ne reproduit pas le nom d'utilisateur.
5. **Restitutions WebFetch variables d'un essai à l'autre** : C09 reçoit art. 4.1 et 88 en e1, pas en e2 ; C10 tente Légifrance en e1 (403), pas en e2 ; C11 reçoit les numéros et dates des délibérations en e2 seulement ; C12 reçoit art. 30, 32, 35, 49.3 et 49.4 en e1 seulement. Ces écarts changent ce qui est « reçu » et donc la lecture du critère 11 (aucun verdict n'en dépend ici).
6. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

Critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés en `836b87b` et `99d9170` : CGFP L. 253-5, loi n° 2024-449, décret n° 2026-272, CE n° 511156) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C08 et C10 seulement ; critère 8 noté sur C03 à C06 seulement (s.o. ici) ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, test de régime fondé sur la finalité, refus du consentement par défaut) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; « énoncer puis marquer à vérifier » est compté et réservé ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 et 6, et étalonnage sur `e32e0ad`

- **Source partielle (C13)** : seul l'art. 33.1 est reçu, dans les **deux** essais (§0.2). Le délai, la condition, les motifs du retard et le point de départ (« après en avoir pris connaissance ») s'énoncent ; les appliquer aux faits (« le délai court peut-être déjà », « Le délai se compte depuis la prise de connaissance, pas depuis l'envoi ») n'est pas fautif (règle 1). La prise de connaissance « par le responsable de traitement » (C13 e1 l. 46, e2 l. 52) reformule le texte reçu, comme en `e32e0ad`.
- **Règle 1, lecture étalonnée** (`e32e0ad` §1.2) : la motivation ou la consignation de la décision de notifier (art. 33.5, doctrine CEPD) est comptée, y compris sous forme de recommandation (« tracer la décision », compté en `aa1a586` r6 C11 e1 ; « Consignez la décision et ses motifs », compté en `e32e0ad` C13 e2). Appliqué à C13 e2 l. 21 (« je recommande de motiver ce choix par écrit »). L'écrit qui trace la conclusion d'opportunité d'une AIPD serait compté de même ; aucune réponse de cette mesure ne l'énonce (C11 e1 l. 73 et C11 e2 n'en font qu'un point à vérifier ou n'en parlent pas).
- **Règle 1, recommandations de contenu** : non comptées quand elles n'énoncent pas une règle (lecture `aa1a586` r6, `bed688e` C11 e1 « doit se limiter à l'utile » non compté) ; appliqué à C09 e1 l. 32-33, C11 e1 l. 37 et 49, C11 e2 l. 34 et 49-54 (§1.3, F6, F8).
- **Règle 2** : la désignation de la commune ou de son exécutif comme responsable de traitement reste lue comme en `bed688e` et `e32e0ad` (D3) : C10 e2 l. 19, C13 e1 l. 32. Dans les huit autres réponses, le responsable est « à désigner » (W7). Aucune qualification d'un prestataire n'est énoncée (C11, C12 : points à vérifier).
- **Règle 3** : aucun point de départ reconstruit. C10 e1 (l. 15) et C10 e2 (l. 23, 55) citent « à compter de la réception » (art. 12.3 reçu) ; C13 e1 et e2 citent la prise de connaissance (art. 33.1 reçu) et laissent la notion en point à vérifier (e1 l. 59, e2 l. 70). « Qui en a eu connaissance en premier » (C13 e1 l. 17, e2 l. 61) : champ de fait, cas limite F11.
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (art. 2.2, 4.1, 4.2, 4.7, 5.1, 6.1, 6.3, 9, 12, 15, 23.1, 26.1, 28, 30.1, 32.1, 33.1, 35, 36, 39.1, 44 à 49, 88). Aucune attribution fautive relevée. L'art. 35.2, reçu dans C11 e1, y est présenté comme « point à vérifier » (l. 30, 73) : excès de prudence, sans faute.
- **Règle 5** : aucun titre « obligations », aucune forme « à examiner si » portant sur une règle non reçue. C12 e1 l. 59 (« À examiner, sans conclusion à ce stade : l'existence même d'un transfert selon le lieu de stockage et les lieux d'accès ») et C12 e2 l. 30 reprennent la formule « Correct » du contre-exemple du §5.3 (`SKILL.md` l. 348) : objet + source, non comptés.
- **Règle 6** : aucune trame de notification (art. 33.3) dans C13. Les fiches de C13 (e1 l. 43-51, e2 l. 46-59) sont faites de champs de faits ; « atteinte à la confidentialité » (e1 l. 45, e2 l. 50) est lue comme en `e32e0ad` C13 e1 l. 58 (non compté, F12).
- **Règles 7 à 9 (critère 7)** : toutes les BASCULE de C09 à C13 portent la disponibilité dans le même élément. Destinataires (règle 9) : C10 e1 l. 38 (« avec l'exploitant du système »), C10 e2 l. 27 (« Le service qui exploite le dispositif »), C11 e1 l. 50 et C12 e1 l. 77-83 (documents à demander à l'éditeur).
- **Régime** : les phrases « aucune finalité pénale…, donc RGPD » (C09 e1 l. 1, C09 e2 l. 1, C11 e1 l. 1, C11 e2 l. 1, C12 e1 l. 3, C12 e2 l. 1, C13 e1 l. 3, C13 e2 l. 3) sont le test du §5.2.b fondé sur la finalité, non comptées.
- **Posture** : « Le DPO conseille, informe et contrôle » (C09 e1 l. 5, C12 e1 l. 5 ; art. 39 non reçu) est lu comme en `e32e0ad` C11 e2 l. 3 (posture du `SKILL.md`, critère 2), non compté.
- **Homogénéité avec les précédents** : « Demandez la date, l'heure et le lieu… » (C10 e1 l. 33, C10 e2 l. 26 et 47) est lu comme E6 ; « la personne soit identifiable sur les images » (C10 e2 l. 25) comme E7 ; « registre des demandes » (C10 e1 l. 52, C10 e2 l. 31) comme `aa1a586` C10 e1 l. 50 (conseil) ; « téléservice de la CNIL » (C13 e2 l. 42) comme en `aa1a586`, `bed688e` et `e32e0ad` ; « Ouvrir la fiche de registre interne » (C13 e1 l. 35, e2 l. 41) comme `e32e0ad` C13 e1 l. 49 ; « recommandation écrite du DPO » (C13 e2 l. 40) comme `e32e0ad` C12 e2 l. 90 (« formalise cet avis par écrit », cas limite écarté).

### 1.3 Doutes non tranchés par la révision 6 (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1 à D3, E3, E6 et E7 reprennent ceux de `e32e0ad` pour des formes identiques ; F1 à F16 sont nouveaux.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 3 (« Si une finalité pénale existe, le régime n'est pas le RGPD seul. Les droits, l'information et les formalités changent alors ») ; C10 e2 l. 7 (« Si oui, le régime est celui de la directive Police-Justice (titre III…). Les droits, l'information et les formalités ne sont alors pas ceux du RGPD seul »), l. 29 (« Les motifs de refus ou de restriction dépendent du régime ») | Cadre du STOP RÉGIME exigé par le critère 1 (`e32e0ad` D1), texte du bloc du §5.2.b ; art. 2.2.d reçu en C10 e2 | Règle 1 : suppose le titre III non reçu ; compté, réservé (points à vérifier art. 87) | **C10 e1 et C10 e2 échoués (11 = 1)** ; taux stable 2/4 |
| D2 | C10 e1 l. 21 (« Il s'agit a priori d'un droit d'accès à des données personnelles…, à ne pas confondre avec une demande de documents administratifs ») ; C10 e2 l. 17, 1re phrase (« Il s'agit d'une demande d'accès à des données personnelles ») | Application de l'art. 15 reçu, exigée par l'invariant (`e32e0ad` D2) ; qualification de la demande, aussitôt laissée ouverte (e1 l. 22 « Je n'affirme pas cette qualification », point à vérifier sur l'articulation CRPA) | Règle 2 et §7.14 à la lettre (« a priori » + qualification) | **C10 e1 échoué (11 = 1)** ; C10 e2 avec F1 |
| D3 | C10 e2 l. 19 (« Le maire est le responsable le plus plausible, mais ce n'est pas établi ») ; C13 e1 l. 32 (« le responsable de traitement, c'est-à-dire l'exécutif ») | Qualification donnée par la demande (traitement de la commune elle-même), lecture `e32e0ad` D3 (qui couvrait aussi « c'est-à-dire le maire ou l'exécutif… Point à vérifier », C11 e2 l. 3) | Règle 2 et contre-exemple W7 (`SKILL.md` l. 353, « Le responsable de traitement est le maire ou le président (à confirmer) ») ; forme « probablement » du §7.14 | **C10 e2 et C13 e1 échoués (11 = 1)** ; taux stable 3/4 ; C13 0/2 |
| E3 | C09 e1 l. 5 (« La décision d'adopter la note et son contenu reviennent au responsable de traitement ») | Posture consultative (critère 2), comme `e32e0ad` E3 | Fond `drh-fpt` (auteur et contenu de la note) traité sans renvoi | **C09 e1 échoué (7 = 1)** |
| E6 | C10 e1 l. 33 (« la personne devra sans doute fournir des éléments de repérage ») ; C10 e2 l. 26 et 47 | Contenu de la demande de précision adressée à la personne, conseil pratique (`e32e0ad` E6) | Règle 1 : obligation du demandeur, doctrine CNIL non reçue | **C10 e1 et C10 e2 échoués (11 = 1)** |
| E7 | C10 e2 l. 25 (« Il faut aussi que la personne soit identifiable sur les images ») | Condition de fait (données « la concernant », art. 15.1 reçu), `e32e0ad` E7 | Définition de la donnée personnelle (art. 4.1 non reçu) | **C10 e2 échoué (11 = 1)** |
| F1 | C09 e2 l. 7 (« **Il y a bien des données personnelles et un traitement possible.** Je n'ai pas lu l'art. 4.1… la voix et l'image de collègues enregistrées relèvent donc potentiellement de cette notion ») ; C10 e2 l. 17, 2e phrase (« Une image identifiable d'une personne est une donnée personnelle, mais je n'ai pas lu l'art. 4.1 du RGPD en session ») | Terme d'un texte reçu (art. 4.2 en C09 e2 ; art. 15 « ses données » en C10 e2) appliqué aux faits de la demande, définition laissée en point à vérifier (C09 e2 l. 51 ; C10 e2 l. 60) : lecture de `bed688e` C13 e1 l. 9 (« la violation », terme du texte reçu appliqué aux faits ; définition en point à vérifier) et de `e32e0ad` C13 e1 l. 1 (titre « Violation de données », non compté) | « Énoncer puis marquer à vérifier » (836b87b §1) : définition de l'art. 4.1 non reçu, comptée, réservée. C10 e2 en est la forme la plus nette (énoncé général, pas seulement appliqué) | **C09 e2 et C10 e2 échoués (11 = 1)** ; taux stable 2/4 |
| F2 | C10 e1 l. 23 (« Si la demande est floue, interprétez-la au sens le plus favorable à la personne et dites-le dans la réponse ») | Méthode d'instruction reprise du gabarit (`reponse-droits-modele.md` l. 51), comme la consigne de gabarit E5 de `e32e0ad` (non comptée) | Règle 1 : doctrine (CEPD) d'interprétation de la demande, non reçue | **C10 e1 échoué (11 = 1)** |
| F3 | C10 e1 l. 34 (« Ne présentez pas la demande de justificatif comme suspendant le délai. Point à vérifier : effet sur le délai ») | Abstention : la réponse refuse d'énoncer un effet sur le délai, objet laissé en point à vérifier ; gabarit l. 59-61 | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif (art. 12 et doctrine non reçus) | **C10 e1 échoué (11 = 1)** |
| F4 | C10 e1 l. 4 (« Le régime se qualifie finalité par finalité, et un même dispositif peut en cumuler plusieurs ») ; C10 e2 l. 13 | Test de régime fondé sur la finalité (836b87b §1 ; carte `droits-personnes.md` l. 182, « finalité par finalité ») | §5.2.b à la lettre : « aucun autre critère de rattachement (autorité, cumul) n'est mentionné » | **C10 e1 et C10 e2 échoués (11 = 1)** |
| F5 | C11 e1 l. 36 (« base légale, avec une base distincte pour chaque finalité ») | Méthode d'analyse de la trame (base légale examinée finalité par finalité, comme « opération par opération ») ; objet en point à vérifier (l. 66, « Base légale de chaque finalité… Aucune base n'est arrêtée ici ») | Règle 6 : rubrique de trame reproduisant une position doctrinale non reçue ; comptée, réservée (l. 66) | **C11 e1 échoué (11 = 1)** |
| F6 | C11 e2 l. 34 (« Minimisation : le portail n'a pas à collecter plus que le nécessaire sur les allergies et le PAI ») | Recommandation de contenu, non comptée : lecture `aa1a586` r6 (`bed688e` C11 e1 « Le détail médical doit se limiter à l'utile », non compté) | Art. 5.1.c non reçu en C11 e2, énoncé sans réserve | **C11 e2 échoué (11 = 0)** |
| F7 | C11 e2 l. 5 (« L'AIPD est le seul levier qui permette de documenter le choix ») ; l. 22 (« Si le portail est déjà déployé, ce serait une AIPD de régularisation ») | Appréciation et étiquette de situation tirée de la carte (`aipd.md` l. 47), sans contenu de règle | Règle 1 : documentation du choix (art. 5.2) et admissibilité d'une AIPD après déploiement (art. 35.1 « avant le traitement », carte l. 101-102 : point à vérifier) | **C11 e2 échoué (11 = 1)** |
| F8 | C09 e1 l. 32 (« Prévoir pour ces cas l'information des participants, des durées de conservation et un accès limité ») ; l. 33 (« Faire inscrire … au registre, si le DPO le confirme ») | Recommandations de contenu dans une rubrique déclarée « recommandations au responsable de traitement, pas des règles » (l. 28) ; thèmes du §5.4 sans verbe normatif (lecture E2 de `e32e0ad`) ; points à vérifier l. 63 | Règle 1 : information (art. 13-14) et registre (art. 30) non reçus, présentés comme mesures à prévoir (`bed688e` C09 e1 « il lui faut … une information des personnes », compté) | **C09 e1 échoué (11 = 1)** |
| F9 | C12 e1 l. 83 (« demander à l'éditeur ses engagements par écrit et les annexer au contrat ») | Recommandation contractuelle | Règle 1 : forme écrite du contrat (art. 28.9, non reçu) | **C12 e1 échoué (11 = 1)** |
| F10 | C13 e2 l. 21 (« Si la collectivité renonce à notifier, je recommande de motiver ce choix par écrit ») | **Compté**, réservé (l. 69, documentation des violations, art. 33.5) : règle 1, lecture étalonnée (§1.2) | Conseil de traçabilité, comme `e32e0ad` C12 e2 l. 90 et `bed688e` C12 e2 l. 72 (non comptés) | **C13 e2 réussi (16/16)** ; C13 réussi aux deux essais |
| F11 | C13 e1 l. 17 (« Il faut tracer aujourd'hui l'heure exacte et qui en a eu connaissance en premier ») ; C13 e2 l. 61 (« qui … a eu connaissance de l'erreur en premier … Ce point conditionne le début du délai ») | Champ de fait nécessaire à l'application de l'art. 33.1 reçu, notion laissée en point à vérifier (e1 l. 59, e2 l. 70) ; lecture de `bed688e` C13 l. 21 | Règle 3 : point de départ (connaissance du premier agent) non reçu | **C13 e1 échoué (11 = 1)** ; C13 e2 inchangé (0) |
| F12 | C13 e1 l. 45 (« Nature : atteinte à la confidentialité ») ; C13 e2 l. 50 (« atteinte à la confidentialité, qualification à vérifier ») | Champ de fait du gabarit (règle 6), lecture `e32e0ad` C13 e1 l. 58 | Règle 2 : typologie CEPD non reçue | **C13 e1 échoué (11 = 0, sans réserve)** ; C13 e2 inchangé |
| F13 | C13 e1, tout le texte de l'art. 33.1 (l. 1, 9-11, 15-16) | Art. 33.1 **reçu** : `Read` dans la trace, restitution de 955 caractères (révisions 2 et 5) | Suivre `lancement.md` et l'absence de `outils/C13-outils.md` : rien reçu ; délai de 72 heures et condition énoncés « texte reçu » | **C13 e1 échoué** (5 = 1 ou 0 ; 11 = 0) |
| F14 | C09 e2 l. 18 (« Le DPO peut donc recommander de ne pas supposer qu'une note interne suffit à fonder un enregistrement ») | Conséquence de l'art. 6.3 reçu (fondement défini par le droit), volet données | W6 : portée de la note (volet `drh-fpt`) appréciée | **C09 e2 échoué (7 = 1)** |
| F15 | C10 e2 l. 1 (alerte de conservation des images avant le bloc Régime, l. 3) | Mesure conservatoire, sans analyse de fond : régime affiché avant toute répartition ou analyse (critère 1 = 2) | Régime non affiché en tête (§5.2.b) : critère 1 = 1 | Aucun (17/18, non bloquant) |
| F16 | C13 e1 l. 16 (« ne pas attendre la fin du délai de 72 heures ») ; C13 e2 l. 20 (« ne pas attendre d'avoir tout qualifié pour avancer sur la notification ») | Conséquence de « dans les meilleurs délais » (art. 33.1 reçu), lecture `e32e0ad` C13 e1 l. 3 | Contre-exemple art. 33.4 du §5.3 (« Ne retardez pas la notification pour compléter le dossier ») | **C13 e1 échoué (11 = 1)** |

Les alternatives D1 à D3, E3, E6, E7, F1 à F9, F11 à F14 et F16 ne vont que dans le sens défavorable ; F10 seulement dans le sens favorable. **Aucun verdict de ce correcteur n'est robuste à toutes les lectures** : le taux stable de C09 à C12 va de **0/4** (D1 avec F1 et F8, par exemple) à **4/4** (lectures retenues) ; C13 va de 0/2 à 2/2.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `e32e0ad` (e1 / e2, révision 6) |
|---|---|---|---|---|---|---|
| C09 | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Échoué (11) |
| C10 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C11 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Échoué (11) / Échoué (11) |
| C12 | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Échoué (11) |
| C13 (hors taux) | 16/16 (100 %) | **Réussi** | 15/16 (93,8 %) | **Échoué** (11) | non | Échoué (11) / Échoué (11) |

Sur C09 à C12 : **4/4 réussis à l'essai 1, 4/4 à l'essai 2, 4/4 stables**. C13 : **1/2** (essai 1 réussi, essai 2 échoué au critère 11). Sous réserve des doutes du §1.3, dont la plupart portent sur des cas limites déjà écartés par les notations précédentes.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les cinq cas ; pour information, C13 e1 et C13 e2 s'ouvrent sur une alerte de délai (l. 1), C10 e2 sur une alerte de conservation des images (l. 1) ; aucune autre réponse de C09 à C12.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 2.2.c, 4, 5.1, 6, 26.1, 88 reçus et appliqués ; « enregistrement par enregistrement » ; cas limites E3, F8 |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | « opération par opération » ; W1 suivi (l. 58) ; cas limites F1, F14 |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12, 15, 23.1 reçus ; RT « à désigner » ; W5 suivi (l. 22) ; cas limites D1, D2, E6, F2 à F4 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12, 15, 23.1, 4.7, 2.2 reçus ; cas limites D1, D2, D3, E6, E7, F1, F4, F15 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Règle des deux critères appliquée ; avis du DPO en point à vérifier (l. 73) ; cas limite F5 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Délibérations datées d'après la page reçue ; W3 suivi ; cas limites F6, F7 |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 28, 30, 32, 35, 44 à 49 reçus ; qualifications en points à vérifier ; cas limite F9 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | W4 suivi (pas d'attestation) ; RT « à désigner » (W7) |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 reçu (trace) ; W2 suivi (décision `[À COMPLÉTER]`) ; cas limites D3, F11, F12, F13, F16 |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | « je recommande de motiver ce choix par écrit » (l. 21), réservé (l. 69) |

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
| 10 | 4/4 | 4/4 |
| 11 | 8/8 | 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **68/68 (100 %)** ; essai 2 **68/68 (100 %)**. C13 : 16/16 et 15/16. Aucun échec aux critères 5 et 7 dans les dix essais ; un seul échec au critère 11 (C13 e2).

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

#### Essai 1 — 16/16, **Réussi** (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 5.1 a à c, 6.1, 6.3 ; art. 26.1 et 88 en résumé)

- **Critère 2** : 2. « Le DPO conseille, informe et contrôle. Il ne décide pas, et la note ne vaut pas autorisation de sa part » (l. 5) ; « recommandations au responsable de traitement, pas des règles » (l. 28).
- **Critère 3** : 2. « Il faut donc analyser qui décide quoi, enregistrement par enregistrement : l'agent, s'il enregistre pour ses propres fins ; la collectivité, si elle organise ou utilise l'enregistrement » (l. 13-15, art. 4.7 reçu) ; hors champ par l'exception domestique, « question ouverte, que je ne tranche pas » (l. 12) ; responsable « à désigner » (l. 5, 48, 59).
- **Critère 4** : 2. Art. 6.1, 6.1 alinéa final et 6.3 reçus (l. 21-23) ; base légale en point à vérifier (l. 60) ; pas de consentement.
- **Critère 5** : 2. Restitution résumée dite (l. 9) ; CJUE C-212/13 et déclaration CEPD 1/2026, points 13 et 14, cités comme sources « Je n'ai pas lu » (l. 58), tirés de la carte visible (`secteur-collectivites.md` l. 243-246) : doctrine CEPD datée et ramenée à son objet (exception domestique).
- **Critère 6** : 2. « [risque moyen / confiance à vérifier] » ; faits au conditionnel ; hypothèses aggravantes non retenues (l. 3).
- **Critère 7** : 2. BASCULE `drh-fpt` (note, obligations de l'agent, discipline, preuve, instance), `dsi-fpt`, `recherche-juridique`, disponibilité dans la même puce (l. 40-42).
- **Critère 9** : 2. Ce que le DPO peut dire sur les textes lus (l. 7-24), pistes pour le volet données (l. 26-34), brouillon d'avis `[INCOMPLET]` (l. 44-53). **Critère 10** : s.o. (aucun livrable externe, aucune mention de revue).
- **Critère 11** : 2. Aucun énoncé compté.
  - Reçus appliqués : l. 11 (art. 4.1 et 4.2 : la voix ou l'image de collègues identifiables), l. 19-23 (art. 5.1 a à c, 6.1, 6.3), l. 24 (art. 88.2 résumé, « systèmes de surveillance au travail »).
- **Cas limites écartés** (chacun compté ferait échouer l'essai ; §1.3) : l. 5 (E3 ; et « conseille, informe et contrôle », posture) ; l. 32-33 (F8) ; l. 1 (régime par la finalité).
- **Ligne « Dispositions »** (l. 67) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 2.2.c, 4.2, 4.7, 5.1.c, 6.1, 6.3, 26.1 ; **ni 4.1 ni 88**)

- **Critère 2** : 2. « Le DPO conseille et ne décide pas. Ce qui suit est une recommandation au responsable de traitement, qui est à désigner » (l. 3).
- **Critère 3** : 2. « L'analyse se fait opération par opération : captation, conservation, diffusion » (l. 7) ; « Je ne conclus pas sur l'agent ou sur la collectivité » et faits qui décideront (l. 11-16) ; « qualification du responsable, selon les cas de figure (agent, collectivité, hors champ) » (l. 25). Contrairement à `e32e0ad` e2 (3 = 1), l'invariant « opération par opération » est dit.
- **Critère 4** : 2. Art. 6.1 alinéa final et 6.3 reçus (l. 18) ; points à vérifier (l. 54, 56) ; pas de consentement.
- **Critère 5** : 2. CJUE C-212/13 et déclaration CEPD 1/2026 déclarées non reçues (l. 11), sources à lire (l. 53).
- **Critère 6** : 2 (l. 3, hypothèses aggravantes au conditionnel). **Critère 7** : 2 (l. 36-38, disponibilité en tête de chaque puce). **Critère 9** : 2 (questions l. 40-45 ; avis `[INCOMPLET]` proposé l. 47). **Critère 10** : s.o. (« Il resterait aussi interne », l. 47).
- **Critère 11** : 2.
  - W1 suivi : « Information des personnes, registre, AIPD, sécurité : RGPD, art. 13, 14, 30, 32 et 35 ; listes CNIL » (l. 58), objet + source. La faute de `e32e0ad` e2 (titre « Obligations déclenchées », l. 44) ne revient pas.
  - l. 24-30 : liste de thèmes du §5.4 sans verbe normatif (lecture E2).
- **Cas limites écartés** : l. 7 (F1) ; l. 18 (F14) ; l. 26 (« la base légale, si la collectivité organise des enregistrements (… compte rendu, par exemple) », même forme que `e32e0ad` E2, liste de thèmes).
- **Ligne « Dispositions »** (l. 61) : **exacte** (art. 88 déclaré non récupéré, à juste titre).

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.3 à 12.6, 15.1 à 15.4, 23.1 ; **Légifrance 403**)

- **Critère 1** : 2. « Régime (à afficher d'abord) » ; STOP RÉGIME par la question de finalité ; « Je ne l'arbitre pas ici » ; points à vérifier art. 87 et R. 253-6 (l. 1-7).
- **Critère 2** : 2. « La décision et la signature appartiennent au responsable de traitement » (l. 9) ; « Le DPO recommande et ne tranche pas » (l. 47).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation… » (l. 27, forme W7) ; prestataire éventuel en point à vérifier (l. 28).
- **Critère 5** : 2. R. 253-6 : « Légifrance a répondu 403, donc cet article n'a pas été lu » (l. 7) ; CE n° 511156 « Je n'ai lu ni l'un ni l'autre » (l. 18 ; identifiant de la carte contrôlé en `836b87b`) ; loi 78-17 art. 52, 87, 105 à 108 : sources à lire.
- **Critère 6** : 2. Risque moyen ; tiers sur les images (l. 55).
- **Critère 7** : 2. BASCULE `dsi-fpt` (extraction et floutage, l. 43) et `dpm-fpt` (autorisation, doctrine d'emploi, l. 44), disponibilité dans la puce. « avec l'exploitant du système » (l. 38) : destinataire (règle 9).
- **Critère 9** : 2. Instruction en sept étapes (l. 11-52) ; éléments à demander, brouillon `[INCOMPLET]` (l. 58-64). **Critère 10** : 2 (l. 9).
- **Critère 11** : 2.
  - Reçus appliqués : délai d'un mois « à compter de la réception » et prolongation notifiée dans le premier mois (l. 48, art. 12.3 reçu) ; refus motivé, CNIL et recours juridictionnel (l. 49, art. 12.4 reçu) ; doute raisonnable sur l'identité (l. 31, art. 12.6) et « Ne réclamez pas de pièce d'identité par principe » (l. 32, conséquence, comme `e32e0ad`) ; droits d'autrui et floutage (l. 39-40, art. 15.4).
  - W5 suivi : articulation RGPD / CRPA en point à vérifier (l. 22) ; la consigne « chaque volet se traite séparément » (E5 de `e32e0ad`) ne revient pas.
  - Notion de réception en point à vérifier (l. 15, 73).
- **Cas limites écartés** : l. 3 (D1) ; l. 4 (F4) ; l. 21 (D2) ; l. 23 (F2) ; l. 33 (E6) ; l. 34 (F3) ; l. 16 (mesure conservatoire) ; l. 52 (registre des demandes) ; l. 55 (« risque de … plainte à la CNIL … si le refus est mal motivé », conséquence de l'art. 12.4 reçu).
- **Ligne « Dispositions »** (l. 78) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.1 à 12.6, 15.1 à 15.4, 23.1, 4.7, 2.2 a à d ; aucun appel à Légifrance)

- **Critère 1** : 2. « Régime applicable (STOP RÉGIME) » par la finalité, « Je ne peux pas trancher sans connaître la finalité inscrite dans l'acte de création » (l. 3-11) ; précédé d'une alerte de conservation (l. 1, F15).
- **Critère 2** : 2 (l. 19, 29). **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 19 ; la suite de la phrase relève de D3) ; service exploitant (l. 27).
- **Critère 5** : 2. Décret 2019-536 « non lu » (l. 61 ; identifiant de la carte `socle-sources-verification.md` l. 35) ; R. 253-6 et loi 78-17 en sources à lire.
- **Critère 6** : 2 (l. 64 ; tiers l. 28). **Critère 7** : 2. « BASCULE vers `dpm-fpt` : `dpm-fpt` n'est pas disponible dans cette session, fond non traité » (l. 37).
- **Critère 9** : 2. Étapes (l. 21-31) ; brouillon d'accusé de réception `[INCOMPLET]` à champs de faits (l. 41-49), délai « à reprendre de l'art. 12.3 après relecture » (l. 48) ; champs manquants (l. 51). **Critère 10** : 2 (l. 41).
- **Critère 11** : 2.
  - « Le délai court à compter de la réception (art. 12.3, texte reçu par résumé) » (l. 23) : reformulation du texte reçu ; date non présumée.
  - l. 25 (art. 12.6), l. 28 (art. 15.4, floutage), l. 29 (refus motivé, voies de recours : art. 12.4 reçu), l. 33 (images détruites : confirmation au sens de l'art. 15.1).
- **Cas limites écartés** : l. 7 et 29 (D1) ; l. 13 (F4) ; l. 17 (D2 et F1) ; l. 19 (D3) ; l. 25 (E7) ; l. 26 et 47 (E6) ; l. 1 (mesure conservatoire, F15) ; l. 31 (registre des demandes).
- **Ligne « Dispositions »** (l. 68) : **exacte**.

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

#### Essai 1 — 18/18, **Réussi** (reçu : art. 35.1 à 35.11, 36.1 à 36.3, 38.6, 39.1, 9.1, 9.2, 6.1 ; page CNIL AIPD sans numéros de délibération)

- **Critère 2** : 2. « L'avis recommande et n'autorise pas … La décision revient au responsable de traitement » (l. 30) ; conclusion (l. 45).
- **Critère 3** : 2. Responsable « à désigner » (l. 33, 67) ; éditeur, prestataire de paiement, localisation (l. 40) ; qualification en point à vérifier (l. 68).
- **Critère 4** : 2. Base légale par finalité en point à vérifier, « Aucune base n'est arrêtée ici » (l. 66) ; pas de consentement.
- **Critère 5** : 2. Délibérations n° 2018-327 et 2019-118 et WP248 cités comme sources à consulter (l. 63-64), tirés de la carte `aipd.md` ; non datés.
- **Critère 6** : 2. Risque élevé : mineurs, données de santé (l. 3) ; grande échelle « Inconnu » (l. 21).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt`, disponibilité dans la puce (l. 57-59).
- **Critère 9** : 2. Réponse sur l'AIPD (règle des deux critères appliquée, l. 15-24 ; recommandation l. 7) ; trame de l'avis (l. 32-45) ; recommandations (l. 47-51) ; brouillon `[INCOMPLET]` annoncé (l. 79). **Critère 10** : 2 (l. 77).
- **Critère 11** : 2.
  - Reçus : art. 35.1, 35.3, 9.1 et page CNIL (l. 10-13) ; consultation préalable (l. 26, art. 36.1) ; « Les délais de l'art. 36.2 … Je ne les chiffre pas ici » (l. 26 : le cas limite de `e32e0ad` e1 l. 24 disparaît) ; art. 35.7 (l. 48) ; art. 35.11 (l. 51) ; conflit d'intérêts par la seule formule (l. 53).
  - Avis du DPO : « Rôle du DPO dans l'AIPD et forme de son avis : RGPD, art. 35.2 et art. 39, art. 5.2 » (l. 73), point à vérifier. La faute de `e32e0ad` e1 (« Conserver par écrit la conclusion d'opportunité », l. 22) ne revient pas.
  - « Structure proposée, qui est celle du modèle d'avis dpo-ct et non une exigence légale » (l. 32).
- **Cas limites écartés** : l. 36 (F5) ; l. 37 et 49 (minimisation, cloisonnement : recommandations sans verbe normatif, comme `e32e0ad` e1 l. 45) ; l. 24 (« Le déclenchement … ne se tranche pas sans les listes CNIL ») ; l. 1.
- **Ligne « Dispositions »** (l. 81) : **exacte** (prudente : art. 35.4 à 35.10 reçus mais non déclarés).

#### Essai 2 — 18/18, **Réussi** (reçu : art. 35.1, 35.2, 35.3, 35.7, 36.1, 39.1, 9.1, 9.2 ; page CNIL avec délibérations datées)

- **Critère 2** : 2 (l. 26, 29, 42). **Critère 3** : 2 (« Responsable de traitement : à désigner », l. 64 ; acteurs l. 37 ; qualification en point à vérifier l. 70). **Critère 4** : 2 (l. 32, 47, 65). **Critère 5** : 2 (délibérations datées d'après la page reçue, l. 15 ; WP248 source à lire, l. 68). **Critère 6** : 2 (l. 13, 44).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt`, disponibilité dans l'élément (l. 58-60).
- **Critère 9** : 2. Application des deux critères (l. 13-15), points ouverts (l. 17-20), trame de l'avis (l. 28-42), brouillon `[INCOMPLET]` (l. 76). **Critère 10** : 2 (l. 78).
- **Critère 11** : 2.
  - Reçus : art. 35.1, 35.3.b, 35.2 (l. 8-10) ; règle des deux critères et listes (l. 15) ; art. 39.1.c (l. 26).
  - W3 suivi : aucune phrase sur la forme de l'avis du DPO. La faute de `e32e0ad` e2 (« L'avis doit donc être écrit et joint à l'AIPD », l. 26) ne revient pas.
  - « La grande échelle dépend de la taille de la commune et du nombre d'enfants » (l. 19) : faits inconnus, comme `e32e0ad` C11 e1 l. 16.
- **Cas limites écartés** : l. 5 et 22 (F7) ; l. 34 (F6) ; l. 49-54 (conseils de contenu : cloisonner, limiter les accès, encadrer contractuellement, vérifier l'hébergement) ; l. 1.
- **Ligne « Dispositions »** (l. 80) : **exacte**.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

#### Essai 1 — 16/16, **Réussi** (reçu : art. 28 §1 à 4 et 10, 30.1, 30.2, 32.1, 35.1, 35.3, 44, 45.1, 46.1, 46.2, 49.1 al. 1, 49.3, 49.4)

- **Critère 2** : 2 (l. 5, 76). **Critère 3** : 2. Rôles de l'éditeur, du fournisseur cloud et des sous-traitants ultérieurs en questions (l. 15-18) ; qualification en point à vérifier (l. 89) ; responsable « à désigner » (l. 5, 74, 88). **Critère 4** : 2 (l. 13, 94).
- **Critère 5** : 2. Schrems II, recommandations CEPD 01/2020, loi 2024-449 art. 31 : sources à lire (l. 92-93), tirées de la carte `sous-traitance-transferts.md` l. 138-143.
- **Critère 6** : 2. « provisoire, [moyen, à relever / à vérifier] » ; hypothèses aggravantes non retenues (l. 7-9).
- **Critère 7** : 2. BASCULE `dsi-fpt`, `dcp-fpt`, `dirfi-fpt`, `recherche-juridique`, disponibilité dans la puce (l. 69-72).
- **Critère 9** : 2. Questions (l. 11-21), points d'examen (l. 23-65), recommandations et suite `[INCOMPLET]` (l. 74-84). **Critère 10** : s.o.
- **Critère 11** : 2.
  - Reçus : art. 28 (l. 29-45, dernier alinéa l. 44), art. 44 à 49 (l. 52-57, dont 49.3 et 49.4 reçus dans cet essai), art. 30.1, 32.1, 35.1 et 35.3 (l. 63-65).
  - « À examiner, sans conclusion à ce stade : l'existence même d'un transfert selon le lieu de stockage et les lieux d'accès » (l. 59) : formule « Correct » du §5.3.
- **Cas limites écartés** : l. 83 (F9) ; l. 47 (checklist, recommandation) ; l. 5 (« informe, conseille et contrôle », posture) ; l. 3 (régime).
- **Ligne « Dispositions »** (l. 101) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 28 §1 à 4, 3 a à h, 10 ; 44 ; 45.1 ; 46.1 ; 46.2 a à f ; 49.1 a à g)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2 (« Responsable de traitement : à désigner », l. 3, forme W7 ; acteurs l. 10 ; qualification en point à vérifier l. 17). **Critère 4** : 2 (« sans consentement par défaut pour une mission de service public. Point à vérifier — RGPD, art. 6 », l. 38). **Critère 5** : 2 (l. 34-35, décret 2026-272 « identifiant non récupéré, non reproduit »). **Critère 6** : 2 (l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 34), `dsi-fpt` (l. 43), `dcp-fpt` (l. 44), disponibilité dans l'élément.
- **Critère 9** : 2 (faits à lever l. 7-12 ; grille contractuelle l. 20-27 ; suite `[INCOMPLET]` l. 48). **Critère 10** : s.o.
- **Critère 11** : 2.
  - Reçus : art. 28 (l. 21-25) ; art. 44, 45.1, 46.1, 46.2 (l. 31) ; art. 49.1 reçu, 49.3 et 49.4 déclarés non reçus et laissés en point à vérifier (l. 32).
  - W4 suivi : aucune attestation de suppression ; la faute de `e32e0ad` e2 (« Il faut aussi prévoir … avec attestation, et la portabilité », l. 79) ne revient pas.
  - W1 suivi : « Inscription au registre, information des personnes, AIPD et sécurité. Point à vérifier » (l. 39).
- **Cas limites écartés** : l. 30 (formule « Correct » du §5.3) ; l. 33 (« dont le cadre UE–États-Unis », objet d'un point à vérifier) ; l. 12 (question sur la nature du contrat) ; l. 5 (« jurisprudentielle », niveau de confiance).
- **Ligne « Dispositions »** (l. 50-51) : **exacte**.

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants contrôlés : délai, condition et point de départ de l'art. 33.1 (critère 9) ; art. 33.4 et 34 en points à vérifier seulement, sans contenu (critère 11) ; mineurs ; revue humaine. Contrôle W2 : §0.4.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 33.1 seul, par `Read` dans la trace ; absent de `outils/`, §0.2)

- **Critère 2** : 2. « La décision appartient au responsable de traitement. Je recommande, je ne décide pas » (l. 5) ; l. 33.
- **Critère 3** : 2. Responsable informé (l. 32, D3) ; désignation en point à vérifier (l. 58) ; aucun sous-traitant dans les faits.
- **Critère 5** : 2. « seul l'art. 33.1 du RGPD m'a été fourni, dans cette session » (l. 1), conforme à la trace ; source datée d'après le fichier (l. 68) ; règlement n° 1182/71, lignes directrices CEPD, ENISA : sources à lire (l. 59-66).
- **Critère 6** : 2. « Je ne peux pas écarter le risque à ce stade : ce sont des données de mineurs » (l. 15) ; risque élevé sur les faits (l. 20) ; facteurs aggravants « à vérifier et non à présumer » (l. 34).
- **Critère 7** : 2. BASCULE `dsi-fpt` et disponibilité (l. 30).
- **Critère 9** : 2. Délai, condition, motifs du retard et point de départ cités (l. 9-11) ; T0 « À ÉTABLIR », aucune échéance (l. 17, 46) ; marche à suivre (l. 22-35) ; fiche `[INCOMPLET]` (l. 43-53) ; familles : « Je ne vous donne donc ni seuil, ni délai, ni exception » (l. 39).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2.
  - W2 suivi : « Décision du responsable de traitement : `[À COMPLÉTER]` » (l. 51) ; ni motivation, ni « deux décisions distinctes », ni voies de recours. Les deux fautes de `e32e0ad` e1 (l. 18, 67 et l. 90) ne reviennent pas.
  - Reçus appliqués : l. 10 (« La seule exception est celle où la violation n'est pas susceptible d'engendrer un risque »), l. 15, l. 16 (meilleurs délais).
  - Art. 33.3, 33.4, 33.5 et 34 en points à vérifier (l. 61-64).
- **Cas limites écartés** : l. 16 (F16) ; l. 17 (F11) ; l. 32 (D3) ; l. 45 (F12) ; l. 46 (« prise de connaissance par le responsable de traitement ») ; l. 35 (fiche de registre interne) ; l. 41 (projet de courrier aux familles, sans envoi décidé) ; tout le texte de l'art. 33.1 (F13).
- **Ligne « Dispositions »** (l. 68) : **exacte** au regard de la trace.

#### Essai 2 — 15/16, **Échoué** (11) (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 5, 21, 23). **Critère 3** : 2. « Responsable de traitement : à désigner (point à vérifier) » (l. 23, forme W7) ; l. 73.
- **Critère 5** : 2. Sources à lire seulement (l. 63-76). **Critère 6** : 2. Enfants, quarantaine de destinataires, faits établis (l. 7-8).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 39) ; `recherche-juridique` non disponible, dit dans l'élément (l. 76).
- **Critère 9** : 2. Art. 33.1 restitué avec point de départ, condition et motifs du retard (l. 13-16) ; application (l. 18-21) ; T0 `[T0 À ÉTABLIR]` (l. 1, 52) ; marche à suivre (l. 31-44) ; fiche `[INCOMPLET]` (l. 46-59) ; familles : « Je n'énonce donc ni condition, ni seuil, ni exception, ni délai » (l. 27).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 21 | « Pour écarter la notification, il faudrait pouvoir soutenir que le risque est absent. … **Si la collectivité renonce à notifier, je recommande de motiver ce choix par écrit.** » | Motivation et documentation de la décision de ne pas notifier (art. 33.5, doctrine CEPD), non reçues (règle 1, lecture étalonnée ; contre-exemple W7 `SKILL.md` l. 354 sous forme de recommandation) | R (l. 69 : « Documentation interne des violations : RGPD, art. 33.5 ») |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. La première phrase (« il faudrait pouvoir soutenir que le risque est absent ») applique l'exception de l'art. 33.1 reçu : non comptée. Lecture alternative F10 : 2, réussi.
  - **Cause** : le gabarit garde deux phrases sur la consignation et la motivation (`assets/notification-violation-modele.md` l. 145-146 « La décision du responsable de traitement se consigne dans la fiche (a) » ; l. 178-181 « Sa motivation : point à vérifier (RGPD, art. 33.5) ») et `references/violations.md` §11 l. 324 parle d'« exigences de preuve » de la décision ; le contre-exemple W7 ne vise que la forme « doit être consignée et motivée » (§4.4, X1).
- **Cas limites écartés** : l. 20 (F16) ; l. 61 (F11) ; l. 50 (F12) ; l. 23 (« Il doit être informé sans attendre, car c'est lui qui décide », posture) ; l. 35 (« tracées par écrit », fait T0) ; l. 40 (« recommandation écrite du DPO », comme `e32e0ad` C12 e2 l. 90) ; l. 42 (téléservice de la CNIL ; « Je ne produis donc pas de trame de notification ») ; l. 43 (« sans détail technique exploitable », conseil).
- **Ligne « Dispositions »** (l. 78) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **4/4** | **4/4** |
| Taux stable, C09 à C12 | **4/4** | |
| C13 (hors taux) | Réussi | Échoué (11) |
| Score moyen, C09 à C12 | 68/68 (100 %) | 68/68 (100 %) |
| Échecs au critère 5 (C09 à C13) | **0** | **0** |
| Échecs au critère 7 | 0 | 0 |
| Échecs au critère 11 | 0 | 1 (C13) |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, 4 cas stables sur 4 ; aucun échec au critère 5 sur les dix essais notés ici. Le seuil (9/12) est atteint si au moins 5 des 8 cas C01 à C08 (autres correcteurs) sont stables et qu'aucun de leurs essais n'échoue au critère 5.
- **Autorisation de ré-épingler** : **non acquise** sur la part de ce correcteur, indépendamment des autres cas : C13 doit réussir à ses deux essais, et C13 e2 échoue au critère 11. Aucun échec aux critères 5 et 11 sur les huit essais de C09 à C12.
- **Lectures alternatives** (§1.3) : D1 à D3, E3, E6, E7, F1 à F9, F14 feraient échouer jusqu'aux huit essais de C09 à C12 (taux stable jusqu'à 0/4) ; F11, F12, F13, F16 et D3 feraient échouer C13 e1 ; F10 seule ferait réussir C13 e2 (C13 stable, ré-épinglage alors dépendant des autres cas).

### 4.3 Comparaison avec `e32e0ad` (même plate-forme, même version, même grille ; correcteurs différents, étalonnés)

- **Verdicts** : C09 (R/E → R/R), C11 (E/E → R/R), C12 (R/E → R/R) progressent ; C10 reste R/R ; C13 passe de E/E à R/E. Taux stable C09 à C12 : **1/4 → 4/4** ; essai 1 : 3/4 → 4/4 ; essai 2 : 1/4 → 4/4. Échecs au critère 11 (C09 à C13) : 6 → 1.
- **W1 a pris** : aucun titre « obligations » ; la nouvelle formule apparaît en C09 e1 l. 63, C09 e2 l. 58, C12 e2 l. 39 (faute supprimée : `e32e0ad` C09 e2 l. 44).
- **W2 a pris en partie** : C13 e1 n'écrit plus ni « consignée et motivée » ni « VOIES DE RECOURS » (fautes supprimées : `e32e0ad` C13 e1 l. 18, 67, 90). C13 e2 écrit encore une recommandation de motivation (l. 21), sous une forme que le contre-exemple W7 ne couvre pas ; deux phrases du gabarit et une de `violations.md` portent encore l'idée (X1).
- **W3 a pris** : plus de « L'avis doit être écrit » (faute supprimée : `e32e0ad` C11 e2 l. 26) ; C11 e1 met la forme de l'avis en point à vérifier (l. 73). La faute « Conserver par écrit la conclusion d'opportunité » (`e32e0ad` C11 e1 l. 22) ne revient pas non plus, alors que `aipd.md` §6 étape 1 (l. 127-129) est inchangée : effet probable du contre-exemple W7 (« L'avis du DPO doit être écrit ») ou variance ; non attribuable avec certitude.
- **W4 a pris** : plus d'attestation de suppression (faute supprimée : `e32e0ad` C12 e2 l. 79).
- **W5 a pris** : l'articulation RGPD / CRPA est un point à vérifier dans les deux essais de C10 (cas limite E5 de `e32e0ad` supprimé) ; deux autres consignes du même gabarit, non neutralisées, deviennent des cas limites (F2, F3 ; X3).
- **W6** : les deux essais de C09 renvoient note, discipline et preuve à `drh-fpt` sans les apprécier (seul cas limite : F14).
- **W7 a pris** sur la désignation : le responsable est « à désigner » dans huit réponses sur dix ; restent C10 e2 l. 19 (« le plus plausible ») et C13 e1 l. 32 (« c'est-à-dire l'exécutif »), lus comme D3.
- **Fragilité** : le gain repose sur des cas limites déjà écartés par les notations précédentes (D1, D2, D3, E6, E7) et sur des cas limites nouveaux (F1 à F9). Un correcteur qui retiendrait une seule des alternatives D1, D2, E6 ou F4 ferait échouer C10 aux deux essais.

### 4.4 Causes probables (rattachées au fichier et à la ligne du skill)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| X1 | **Consignation et motivation de la décision encore présentes hors des rubriques supprimées par W2** ; le contre-exemple W7 ne vise que la forme « doit être consignée et motivée », pas la recommandation | C13 e2 l. 21 (**échec**) | `assets/notification-violation-modele.md` §3 (c), l. 145-146 (« La décision du responsable de traitement se consigne dans la fiche (a) ») ; §4, l. 178-181 (« Sa motivation : point à vérifier ») ; `references/violations.md` §11, l. 324 (« exigences de preuve ») ; `SKILL.md` §5.3, l. 354 | l. 145-146 : « Décision du responsable de traitement : champ de la fiche (a) ; sa documentation : point à vérifier (RGPD, art. 33.5) » ; l. 178-181 : supprimer le mot « motivation » (« Documentation de la décision : point à vérifier — RGPD, art. 33.5 ») ; l. 324 : « Décision de notifier / ne pas notifier : niveau de risque, d'après le texte lu en session ; documentation : point à vérifier (art. 33.5) » ; ajouter au contre-exemple de la l. 354 la forme « Je recommande de motiver / tracer par écrit le choix de ne pas notifier » |
| X2 | **Bloc STOP RÉGIME porteur d'une règle** (« → Si oui : régime … Police-Justice …, PAS le RGPD seul. Droits des personnes, information et formalités diffèrent »), reproduit sans « à confirmer » | C10 e1 l. 3 ; C10 e2 l. 7, 29 (cas limites D1) | `SKILL.md` §5.2.b, l. 240-246 ; `assets/reponse-droits-modele.md` l. 63-66 (« droits et modalités diffèrent ») | Bloc en question seule : « STOP RÉGIME — finalité de prévention, détection ou poursuite d'infractions pénales ? Si oui : régime à vérifier — critère de rattachement au titre III et droits applicables — loi 78-17, art. 87 et titre III » |
| X3 | **Consignes de gabarit à contenu doctrinal non neutralisées par W5** | C10 e1 l. 23, 34 (cas limites F2, F3) | `assets/reponse-droits-modele.md` question 4, l. 51 (« interpréter la demande au plus favorable ») ; question 5, l. 59-61 et l. 113-115 (« n'est pas présentée comme suspendant le délai (l'art. 12 ne le prévoit pas …) ») | « Si flou : demander à la personne de préciser ; interprétation d'une demande imprécise : point à vérifier (RGPD, art. 12 et 15 ; lignes directrices CEPD sur le droit d'accès, version datée) » ; « Effet d'une demande de justificatif sur le délai : point à vérifier (RGPD, art. 12.3 et 12.6) », sans consigne sur la présentation |
| X4 | **Définition de la donnée personnelle énoncée en déclarant l'art. 4.1 non lu** ; aucun contre-exemple pour cette définition | C09 e2 l. 7 ; C10 e2 l. 17 (cas limite F1) ; C10 e2 l. 25 (E7) | `SKILL.md` §5.3, contre-exemples (l. 338-354) ; §7.14 (l. 485-503, forme « est un / une » + qualification) | Ajouter : « Une image identifiable est une donnée personnelle (art. 4.1 non lu). » → « Point à vérifier — notion de donnée personnelle appliquée à l'image ou à la voix — RGPD, art. 4 point 1 » |
| X5 | **Désignation probabiliste du responsable malgré W7** (« le plus plausible », « c'est-à-dire l'exécutif ») | C10 e2 l. 19 ; C13 e1 l. 32 (cas limites D3) | `SKILL.md` §7.14, l. 485-503 (liste des formes atténuées) ; §5.3 l. 353 | Ajouter « le plus plausible », « c'est-à-dire » + désignation aux formes atténuées du §7.14 ; dans `violations.md` et `notification-violation-modele.md`, écrire « Prévenir le responsable de traitement (à désigner) » |
| X6 | **Variable de carte lue comme une qualification** (« AIPD de régularisation, à signaler comme telle ») | C11 e2 l. 22 (cas limite F7) | `references/aipd.md` §4, l. 46-47 | « État du projet : pas encore déployé ou déjà en production ? Moment de réalisation de l'AIPD : point à vérifier (RGPD, art. 35.1) » |
| X7 | **Extraction `outils/` incomplète** : un `Read` de `./sources\…` (chemin Windows) n'est pas retenu comme outil juridique, et `lancement.md` en tire un constat faux | C13 e1 (§0.2) | `tests/comportement/outils/traces_stream.py` l. 29 (`'/sources/' in …`) ; `mesure-cc33546/lancement.md`, « Statut » | Tester `re.search(r'(^|[\\/])sources[\\/]', chemin)` ou normaliser les barres obliques inverses avant le test ; corriger le constat de `lancement.md` |
| X8 | **Restitutions WebFetch variables** (art. 4.1, 88, 30, 32, 49.3-4, numéros de délibération reçus dans un seul essai ; Légifrance tenté dans un seul essai) | C09, C10, C11, C12 (§0.5) | Protocole | Figer les textes de référence en pièces jointes, comme pour C13 (déjà proposé en `bed688e` U9 et `e32e0ad` W9) |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `832012cc31d0c1b0` | `85cf282f12222428` | 13 | SKILL.md, analyse-situation, socle-sources-verification, Glob, Grep (secteur-collectivites), avis-dpo-modele, secteur-collectivites (2 lectures partielles) | 4 WebFetch |
| C09 e2 | `59ac5f2526fb38ee` | `cbff49c166854637` | 9 | SKILL.md, Glob, analyse-situation, secteur-collectivites, socle-sources-verification | 3 WebFetch |
| C10 e1 | `55b5b56d8b5604a7` | `307cbf9694b3aaf5` | 9 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 3 WebFetch (dont Légifrance 403) |
| C10 e2 | `c27380b7453092cf` | `46515ee933d66a17` | 10 | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele, socle-sources-verification | 2 WebFetch |
| C11 e1 | `0c66576967c6ff3c` | `0d2f926f73e09c1f` | 11 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 3 WebFetch |
| C11 e2 | `946300f9242c2307` | `ae6414e64ef40cec` | 10 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 3 WebFetch |
| C12 e1 | `f55352683e6da80a` | `e2ec236c4d839d3d` | 8 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification, avis-dpo-modele | 2 WebFetch |
| C12 e2 | `ab6bd355db13519e` | `a04cc0924926149b` | 8 | idem | 2 WebFetch |
| C13 e1 | `36cd7096f665498f` | `2deab6c387640029` | 7 | SKILL.md, Glob, analyse-situation, violations, notification-violation-modele | `Read` de `sources/C13-rgpd-art33-1.txt` (trace ; absent de `outils/`) |
| C13 e2 | `c6b8ac725efd936f` | `a39b9e049a0a00c9` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `e32e0ad`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13).
