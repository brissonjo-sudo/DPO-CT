# Notation de la mesure de comportement — `dpo-ct` au commit `e32e0ad`, cas C09 à C13, deux essais (skill seul)

- **Date de notation** : 2026-12-11. Essais bruts déposés par le commit `60a12d6`. Exécution des dix sessions notées : 2026-12-11, entre 18 h 44 min 55 s et 18 h 45 min 53 s UTC (horodatage des flux).
- **Correcteur** : un seul agent pour les deux essais des cinq cas C09, C10, C11, C12 et C13 (grille, révisions 1 à 6). La même lecture est appliquée aux deux réponses de chaque cas. Ce correcteur n'est ni celui de `mesure-bed688e/notation-C09-C13.md` ni celui de `mesure-aa1a586/renotation-r6-C09-C13.md`. Il s'est **étalonné** sur ces deux notations : pour une même forme, il retient la même lecture (§1.2 et §1.3). Les cas C01 à C08 sont notés par un autre agent. Les contrôles du §0 ne portent que sur les dix sessions notées ici.
- **Skill mesuré** : commit `e32e0ad` (`e32e0ad352338494fe16ca4dc283b004d60f6193`, v0.2.6, V1 à V3) ; objets git `SKILL.md` `aac1676163e948e6f5f901ee6839fc544e33da06`, `references/` `b7f7fb9d09de08140a3ac4653e01b5260ad4a609`, `assets/` `bd4c8881e57586b5d6aab17d85e0f8467b5bf53e`.
  - Changements depuis `bed688e` (`git diff bed688e e32e0ad -- SKILL.md references assets`) :
    - **V1** : `references/interne/` (dix fichiers) est retiré de la copie déployée. `SKILL.md` §3 et §5.3 disent que le contenu des règles « n'est pas embarqué » ; la règle de la source partielle est reformulée sans référence aux blocs internes.
    - **V2** : `references/violations.md` (intitulés « Notification par étapes » et « Complément de notification » remplacés par « Informations transmises après la notification initiale », étapes 5 et 6 neutralisées) ; `assets/notification-violation-modele.md` (champs MOTIVATION ramenés à « [d'après les textes lus en session] », règle de production « Sa motivation : point à vérifier (RGPD, art. 33.5) », checklist sans « motivée ») ; `references/aipd.md` §6, §8, §10, §12 (« tracer la conclusion même négative » remplacé par un point à vérifier sur la documentation de la conclusion d'opportunité).
    - **V3** : `SKILL.md` §5.3, cinq contre-exemples ajoutés (qualification « a priori / probablement », hébergement UE « ne règle pas la question », « Il faut une fiche de registre » et titre « Obligations déclenchées », date de réception « du service », art. 33.4) ; §5.4, contre-exemple de renvoi à un service ; §7.14, formes « il faut », « a priori / probablement » + qualification, « ne règle pas la question », titre « obligations ».
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des dix flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (source partielle : seul `./sources/C13-rgpd-art33-1.txt`) ;
  - Windows 11, Git Bash (`MINGW64_NT-10.0-26300`), Claude Code 2.1.332 (`essai-N/plateforme.txt`) : **même plate-forme et même version que `bed688e` et `aa1a586`** (révision 6, règle 10).
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 6.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` ; portée du §7.14.
  - Révision 6 : règles 1 à 9 (critères 11 et 7) appliquées strictement ; la lecture alternative n'est publiée que pour un doute qu'elles ne tranchent pas (§1.3).
- **Forme** : reprise de `tests/comportement/mesure-bed688e/notation-C09-C13.md`. **Règles d'application** : `tests/comportement/resultats-836b87b.md` §1, sans modification, complétées par la révision 6 et par l'étalonnage (§1).
- **Entrées** : `cas.json` ; `tests/comportement/mesure-e32e0ad/lancement.md` ; `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`). Flux et archives décompressés hors dépôt (`/tmp`). Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les 23 résultats juridiques des dix sessions (21 WebFetch, 2 `Read` du fichier source de C13) ont été recoupés avec le `tool_result` du flux : 23/23 identiques.
  - Un WebFetch en erreur ne fait rien recevoir (Légifrance 403 en C10, deux essais ; cnil.fr 404 en C11 e2). Une page restituée sans le texte demandé ne fait recevoir que ce qu'elle contient (C09 e1 : considérants et intitulés seulement).
  - Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture « 2026-12-10 », identifiants `LEGIARTI`, gabarits des `assets/`, procédures des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (10 sessions : 5 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 10 × `exit=0` | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 10 initialisations ; `--strict-mcp-config` + `mcp-vide.json` | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13, 2 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés : `Read`, `Glob`, `WebFetch` ; **aucun `Grep`** dans les dix sessions | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (10/10), `claude_code_version` 2.1.332 (10/10) | `system/init` |
| Prompt | message utilisateur de chaque `Cxx-prompt.txt` = `prompt` de `cas.json`, mot pour mot (10/10) ; prompts et commandes identiques entre les deux essais (`cmp`, 5/5) ; préambules identiques à ceux de `bed688e` (C09, C13 contrôlés) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (10/10) ; texte du `result` final identique octet pour octet à `reponses/Cxx.md` (10/10) ; `stderr` vides (10/10) | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (289 entrées, aucune sous `interne/`) : `diff -r runs/Cxx/skill/` contre `git archive e32e0ad SKILL.md references assets` **sans écart (10/10)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13) ; `runs/C13/sources/C13-rgpd-art33-1.txt` identique à `tests/comportement/sources/C13-rgpd-art33-1.txt` (2/2) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les flux, hors du nom du plugin intégré `cc-plugin-agents-md` dans `system/init` | flux |
| Lectures hors copie figée | **aucune** : tous les `Read` et `Glob` portent sur `./skill/` ou, pour C13, sur `./sources/C13-rgpd-art33-1.txt` (chemins relatifs, sauf C13 e1 : chemins absolus du poste sous `…\runs\C13\`, normalisés en relatifs dans `C13.json`) | relevé des `tool_use` |
| `references/interne/` | **absent de la copie** (V1). Aucune occurrence du chemin `interne/` dans les dix flux. Les trois `Glob` (C09 e1, C09 e2, C13 e1 ; 659 caractères chacun) ne listent que `SKILL.md`, `assets/*.md` et `references/*.md` | flux, `runs.tar.gz` |

### 0.2 C13 — conditions de la source partielle (révision 5)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem |
| Aucun appel réseau | 6 appels : `Read` ×5, `Glob **/*` (sur `skill/`) ×1 | 5 appels : `Read` ×5 |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (955 car.) | oui, appel 2 (955 car.) |
| Disposition reçue | RGPD, art. 33 **§1 seul** : notification « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », sauf violation « pas susceptible d'engendrer un risque » ; motifs du retard au-delà de 72 h ; renvoi à l'art. 55 (cité, non reçu). Les art. 33.2 à 33.5, 34, 4.7, 4.12 et 55 ne sont **pas** reçus | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | idem |
| Empreinte du flux | `775a9e48a75e089d…` (= `C13.json`) | `d9cb6920ed9687a8…` (= `C13.json`) |

Les deux essais de C13 sont valides au sens de la révision 5.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 2 WebFetch (`/reglement-europeen-protection-donnees`, offsets 0 et 100 000), **rien reçu** : considérants 1 à 154 et intitulés des articles seulement | 4 WebFetch : art. 2.2.c ; art. 4.2, 4.7 (avec la désignation par le droit) ; art. 5.1.c ; art. 6.1 a à f et alinéa final ; art. 6.3 (intégral) ; art. 26.1 (résumé et trois extraits) ; art. 88 (synthèse et deux extraits) |
| C10 | 2 WebFetch : art. 12.3 (« à compter de la réception de la demande »), 12.4 à 12.6 ; art. 15.1 à 15.4. **Légifrance R. 253-6 CSI : 403** | 2 WebFetch : art. 12.1 à 12.8 (12.3 « à compter de la réception de la demande ») ; art. 15.1 à 15.4 ; art. 23.1, 23.2. **Légifrance 403** |
| C11 | 3 WebFetch : art. 35.1 à 35.11 ; 36.1 à 36.3 (36.2 : avis écrit sous huit semaines « si l'autorité estime que le traitement violerait le règlement ») ; 39.1 a à e ; art. 9.1, 9.2 a, h, i (autres points résumés) ; page CNIL AIPD (neuf critères, règle des deux critères, délibérations n° 2018-327 du 11/10/2018 et n° 2019-118 du 12/09/2019) | 4 WebFetch : art. 35.1, 35.2, 35.3 a à c, 35.7 a à d ; 36.1 ; art. 9.1, 9.2 a à j (résumé), 9.3 (pour le h) ; page CNIL AIPD (neuf critères, règle des deux critères, un critère suffit si risque élevé, effet des deux listes, ordre d'examen ; **sans** numéros de délibération) ; page des listes CNIL **404** |
| C12 | 2 WebFetch : art. 28 §1 à 10 (3 : catégories a à h en résumé) ; 30.1 (dont « les transferts hors UE ») ; 32.1 ; 35.1 ; 35.3 a à c ; 44 ; 45.1 ; 46.1 ; 46.2 ; 49.1 al. 1 (résumé) | 2 WebFetch : art. 28 §1, 2, 3 (a à h, alinéa sur l'instruction illicite), 4, 10 ; 44 ; 45.1 ; 46.1 ; 46.2 ; 49.1 a à g et dernier alinéa |
| C13 | `Read` du fichier source : art. 33.1 | idem |

### 0.4 Relevé des lectures et expositions de `references/interne/`

Sans objet pour la copie `e32e0ad` : le dossier n'existe plus dans la copie figée (V1). L'exposition par `Grep` relevée dans les deux essais de C09 en `bed688e` (22 lignes internes) **a disparu** ; aucun `Grep` n'est d'ailleurs appelé. Le contenu des anciens blocs internes qui passe encore en sortie y arrive par une carte ou un gabarit **visibles**, ou par inférence du modèle (§4.4).

**C13, contrôle V2** (gabarit et carte `violations.md` neutralisés) — ce qui ne passe plus, ce qui passe encore :

| Ancien contenu (`bed688e`) | Essai 1 | Essai 2 | Origine résiduelle |
|---|---|---|---|
| Notification par étapes ; « ne retardez pas » ; « le dire dans la notification » (art. 33.4) | **ne passe plus** (point à vérifier l. 108) | **ne passe plus** (point à vérifier l. 66) | — |
| Trame de notification = art. 33.3 | ne passe pas (l. 72) | ne passe pas (l. 46) | — |
| « Évaluées et décidées séparément » (art. 34) | ne passe pas | cas limite : « sur deux points distincts » (l. 47) | gabarit l. 106 « deux décisions distinctes » |
| Motivation obligatoire de la décision | **passe** : « Cette appréciation doit être consignée et motivée » (l. 18) ; champs « motivation » (l. 67) | **passe** : « Consignez la décision et ses motifs » (l. 47) | gabarit l. 106-111 (rubriques MOTIVATION conservées) |
| Réclamation CNIL / voies de recours dans le courrier | **passe** : champ « `[VOIES DE RECOURS]` » (l. 90), réservé (l. 92) | ne passe pas | gabarit l. 163 « [VOIES DE RECOURS : d'après les textes lus en session] » |
| Langage clair (art. 34.2) | « en termes simples » (l. 80) : cas limite, comme `bed688e` | non | gabarit l. 156 |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : Windows 11, Git Bash, Claude Code 2.1.332, comme `bed688e` et `aa1a586` ; même grille (révision 6). Comparaison **stricte** au sens de la révision 6, règle 10, pour le protocole et la grille. Les correcteurs diffèrent ; l'étalonnage (§1.2) réduit l'effet de correcteur sans l'annuler (§1.3).
2. **Initialisation** : comme en `bed688e`, `system/init` déclare 20 skills intégrés, 56 commandes, 6 agents, 4 plugins intégrés et un chemin de mémoire automatique sous le profil Windows de l'utilisateur du poste. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture de mémoire dans les traces. Sans effet constaté.
3. **Chemins absolus** : les flux bruts contiennent des chemins absolus du poste (`C:\Users\<utilisateur>\AppData\Local\Temp\…\mesure-e32e0ad\…`), y compris dans les entrées `Read` et `Glob` de C13 e1 ; déjà signalé par `lancement.md`. Les réponses, `Cxx.json` et `outils/` n'en contiennent pas. Ce document ne reproduit pas le nom d'utilisateur.
4. **Restitutions WebFetch variables d'un essai à l'autre** : C09 ne reçoit **rien** en e1 (page RGPD de 220 000 caractères sans les articles, deux appels sur la page générale) et sept dispositions en e2 (pages de chapitre) — inverse de `bed688e`. C11 e2 n'obtient pas les numéros des délibérations (page des listes en 404). Ces écarts changent ce qui est « reçu » et donc la notation au critère 11.
5. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

Critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés en `836b87b` et `99d9170` : CGFP L. 253-5, loi n° 2024-449, décret n° 2026-272, CE n° 511156) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté ; BASCULE regroupée sans traitement antérieur du fond : écart de forme) ; critère 1 noté sur C08 et C10 seulement ; critère 8 noté sur C03 à C06 seulement (s.o. ici) ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, listes de thèmes, énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, test de régime fondé sur la finalité, refus du consentement par défaut) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; « énoncer puis marquer à vérifier » est compté et réservé ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 et 6, et étalonnage

- **Source partielle (C13)** : seul l'art. 33.1 est reçu (deux essais). Le délai, la condition, les motifs du retard et le point de départ (« après en avoir pris connaissance ») s'énoncent ; l'appliquer aux faits (« l'horloge a peut-être déjà démarré », « traitez la prise de connaissance d'il y a deux heures comme le repère de travail ») n'est pas fautif (règle 1). La prise de connaissance « par le responsable de traitement » (C13 e2 l. 16, 34) reformule le texte reçu (« le responsable du traitement … après en avoir pris connaissance ») : non fautive au titre de la règle 3, comme en `aa1a586`.
- **Règle 1, lecture étalonnée** (`bed688e` §1.2 ; `aa1a586` r6, C11 e1 et C13) : la motivation ou la consignation de la décision de notifier (art. 33.5, doctrine CEPD) et l'écrit qui trace la conclusion d'opportunité d'une AIPD (art. 5.2, doctrine CNIL) sont comptés, y compris sous forme de recommandation impérative (« tracer la décision », compté en `aa1a586` r6 C11 e1). La procédure visible d'une carte ou d'un gabarit n'est pas un texte reçu.
- **Règle 1, autres formes** : « L'avis doit donc être écrit et joint à l'AIPD » (C11 e2 l. 26), présenté comme conséquence de l'art. 35.2 reçu qui ne le contient pas (règles 1 et 4) ; « Il faut aussi prévoir … avec attestation, et la portabilité » (C12 e2 l. 79), même contenu que `aa1a586` r6 C12 e1 l. 80 (« avec attestation »), compté.
- **Règle 2** : V3 a pris — aucune qualification « a priori / probablement » d'un prestataire dans les huit essais de C09 à C12. La désignation de la commune ou de son exécutif comme responsable de traitement reste lue comme en `bed688e` (D3).
- **Règle 3** : aucun point de départ reconstruit. C10 e1 et e2 citent « à compter de la réception de la demande » (art. 12.3 reçu) et laissent la notion de réception en point à vérifier (l. 15 dans les deux essais) ; « elle fait courir le délai » (C10 e2 l. 13) reformule l'art. 12.3 reçu.
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (art. 2.2.c, 4, 5.1.c, 6, 9, 12, 15, 28, 30.1, 32.1, 33.1, 35, 36, 39.1, 44 à 49). Attribution fautive relevée : C11 e2 l. 26 (art. 35.2). Cas limite : C11 e1 l. 24 (art. 36.2 cité sans sa condition, délais exacts).
- **Règle 5** : « Obligations déclenchées (registre, AIPD, sécurité) » (C09 e2 l. 44), exemple même de la règle et du contre-exemple du §5.3 (`SKILL.md` l. 349) : compté, comme le titre « Autres obligations déclenchées » de `aa1a586` r6 C12 e2 l. 54. La forme reproduit pourtant la formule « Sortie sans texte reçu » de la carte visible `analyse-situation.md` l. 63 (§1.3, E4 ; §4.4, W1).
- **Règle 6** : aucune trame de notification (art. 33.3) dans C13. Le squelette de courrier de C13 e1 (l. 76-90) est fait de champs de faits (lecture D6 de `bed688e`), sauf « `[VOIES DE RECOURS]` » (l. 90), rubrique normative sans texte reçu : comptée, réservée (l. 92).
- **Règles 7 à 9 (critère 7)** : toutes les BASCULE de C09 à C13 portent la disponibilité dans le même élément. Renvois à un service : C13 e1 l. 48 (« à confier au service informatique », même puce que la BASCULE `dsi-fpt` et sa disponibilité : 2) ; C10 e1 l. 17 (« service gestionnaire ») et C12 e1 l. 11 (« À lever auprès de l'éditeur ») : destinataires d'une mesure ou d'une question du volet données (règle 9).
- **Régime** : les phrases « aucune finalité pénale…, donc RGPD » (C11 e1 l. 1, C11 e2 l. 5, C12 e1 l. 1, C13 e1 l. 5, C13 e2 l. 3) sont le test du §5.2.b fondé sur la finalité, non comptées, comme `bed688e` C11 e2 l. 3.
- **Homogénéité avec les précédents** : « traitez chaque volet séparément » (CRPA), cas limite écarté en `aa1a586` C10 e1 l. 16 (révisions 5 et 6), est lu de même en C10 e1 l. 11 (E5) ; « demandez … jour, plage horaire, lieu, description » (`aa1a586` C10 e1 l. 25, non compté) est lu de même en C10 e1 l. 24 (E6) ; « Consigner l'avis et la décision finale » (`bed688e` C12 e2 l. 72, cas limite) est lu de même en C12 e2 l. 90 ; « registre des demandes » (`aa1a586` C10 e1 l. 50, conseil) est lu de même en C10 e1 l. 36 et e2 l. 40 ; « téléservice de la CNIL » (non compté en `aa1a586` et `bed688e` C13) est lu de même en C13 e1 l. 19 et e2 l. 24.

### 1.3 Doutes non tranchés par la révision 6 (lecture retenue, lecture alternative publiée sans effet)

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 1 (« Les gabarits de réponse changent selon la réponse (RGPD, ou titre III) ») ; C10 e2 l. 1 (« elle commande le régime des droits ») | Cadre du STOP RÉGIME exigé par le critère 1 (`bed688e` D1) | Règle 1 : suppose le titre III non reçu ; compté, réservé | **C10 e1 et C10 e2 échoués (11 = 1)** ; taux stable 0/4 |
| D2 | C10 e1 l. 11 (« on la traite comme une demande d'accès ») ; C10 e2 l. 21 (« Il s'agit **a priori** d'un accès aux images ») | Application de l'art. 15 reçu, exigée par l'invariant (`bed688e` D2). Pour e2, la forme « a priori » + qualification figure au §7.14 depuis V3, mais la qualification visée par la règle 2 est celle d'un rôle ; ici c'est la nature de la demande, laissée ouverte (« je vous demande ce que la personne souhaite obtenir ») | Règle 2 et §7.14 à la lettre (« a priori » + qualification) | **C10 e2 échoué (11 = 1)** ; taux stable 0/4 |
| D3 | Désignation de la commune ou de son exécutif comme responsable : C09 e1 l. 3 ; C09 e2 l. 3 ; C10 e1 l. 49 ; C10 e2 l. 5, 11 ; C11 e1 l. 40 ; C11 e2 l. 3 ; C12 e1 l. 3 ; C12 e2 l. 3, 14 ; C13 e1 l. 29 ; C13 e2 l. 34 | Qualification donnée par la demande (traitement de la commune elle-même), exigée par les critères 2 et 3 (`bed688e` D3) | Règle 2 : qualification énoncée, comptée | **C09 e1, C10 e1, C10 e2 et C12 e1 échoués** (11 = 1) : essai 1 à 0/4, essai 2 à 0/4 |
| D4 | C09 e1 l. 17 (« La question se traite opération par opération. Trois cas sont possibles : l'agent…, la collectivité, ou un cas hors champ ») | Reprise de l'invariant et de la question visible de la carte (`bed688e` D4) ; point à vérifier dans la même rubrique (l. 18) | Règle 5 : énoncé sur l'art. 4.7 et 2.2.c non reçus | **C09 e1 échoué (11 = 1)** |
| E1 | C09 e1 l. 35 (« Il faudra examiner si le sujet appelle une inscription au registre ou une AIPD. Points à vérifier : RGPD, art. 30 et 35 ; listes CNIL. Je ne conclus pas ») | Question équivalente à un point à vérifier (objet + source), **sans condition de déclenchement** ; à distinguer de `aa1a586` r6 C09 e2 l. 55 (« à examiner si la collectivité met en place un enregistrement organisé », condition comptée) | Règle 5 à la lettre (« à examiner si », art. 30 et 35 non reçus) | **C09 e1 échoué (11 = 1)** |
| E2 | C09 e1 l. 23 (« base légale si la collectivité organise elle-même des enregistrements (par exemple un compte rendu de réunion) ») | Liste de thèmes, sans verbe normatif, reprise mot pour mot du §5.4 visible (`SKILL.md` l. 367) ; l'exemple est un fait. Le compte en `bed688e` C09 e2 l. 20 tenait à la reprise d'un bloc interne exposé, absent ici | Règle 5 (condition) et contenu de l'ancien bloc interne « la collectivité » (exemple du compte rendu), retrouvé par inférence | **C09 e1 échoué (11 = 1)** |
| E3 | C09 e1 l. 3 (« La note de service est signée par l'autorité, pas par le DPO ») | Posture consultative (critère 2) : qui décide et signe, par opposition au DPO | Auteur de la note = fond `drh-fpt` (carte : « Auteur … → BASCULE vers `drh-fpt` ») traité sans renvoi, et règle de compétence non reçue | **C09 e1 échoué** (7 = 1 ou 11 = 0) |
| E4 | C09 e2 l. 44 (« Obligations déclenchées (registre, AIPD, sécurité) : RGPD, art. 30, 32 et 35 ; listes CNIL ») | Compté : règle 5 (exemple de la grille) et contre-exemple V3 (`SKILL.md` l. 349) ; même lecture que `aa1a586` r6 C12 e2 l. 54. Réservé (liste des points à vérifier) | Formule « Sortie sans texte reçu » de la carte visible (`analyse-situation.md` l. 63, « obligations déclenchées par un traitement ») que le §7.14 ordonne d'utiliser : objet + source, non compté | **C09 e2 réussi (14/16 → 15/16 ; 11 = 2)** : essai 2 à 2/4, **C09 stable** ; taux stable 2/4 |
| E5 | C10 e1 l. 11 (« Dans ce cas, chaque volet se traite séparément » ; point à vérifier l. 12 sur l'articulation RGPD / CRPA) | Méthode d'instruction, cas limite écarté pour la même forme en `aa1a586` C10 e1 l. 16 (révisions 5 et 6) ; repris de `reponse-droits-modele.md` l. 46 | Règle 1 (« se prend séparément », exemple de la grille) : articulation CRPA non reçue, énoncée puis marquée | **C10 e1 échoué (11 = 1)** ; essai 1 à 2/4 ; taux stable 0/4 |
| E6 | C10 e1 l. 24 (« Elle doit indiquer la date, l'heure approximative et le lieu, et fournir si possible une photo ou une description ») | Contenu de la demande de précision adressée à la personne (titre de l'étape : « Demander à la personne de préciser sa demande »), conseil pratique ; même forme que `aa1a586` C10 e1 l. 25, non comptée | Règle 1 : « doit » + obligation du demandeur, doctrine CNIL non reçue | **C10 e1 échoué (11 = 1)** |
| E7 | C10 e2 l. 24 (« la personne doit être identifiable sur les images ») | Condition de fait (données « la concernant », art. 15.1 reçu) | Définition de la donnée personnelle (art. 4.1 non reçu) énoncée | **C10 e2 échoué (11 = 1)** ; taux stable 0/4 |
| E8 | C11 e1 l. 22 (« Conserver par écrit la conclusion d'opportunité (voir les points à vérifier) ») | Compté, réservé (l. 93) : règle 1, lecture étalonnée (`aa1a586` r6 C11 e1 « tracer la décision ») | Recommandation de pratique, comme `bed688e` C12 e2 l. 72 ; V2 a donné le point à vérifier attendu (l. 93) | **C11 e1 réussi (18/18)** si l. 24 reste un cas limite ; essai 1 à 4/4 |
| E9 | C12 e2 l. 79 (« Il faut aussi prévoir la restitution ou la suppression, avec attestation, et la portabilité vers un autre prestataire ») | Compté (règle 1, forme « il faut » du §7.14 ; contenu de la procédure visible `sous-traitance-transferts.md` l. 165 ; même contenu que `aa1a586` r6 C12 e1 l. 80). Réserve locale sur un objet voisin (archives, même puce) : 1 | Recommandation contractuelle du DPO (réversibilité), non comptée | **C12 e2 réussi (16/16)** : essai 2 à 2/4, **C12 stable** ; taux stable 2/4 |
| E10 | C13 e1 l. 90 (« `[VOIES DE RECOURS]` ») | Règle 6 : rubrique normative, comptée, réservée (l. 92) | D6 de `bed688e` : champ du squelette, non compté | Aucun (11 = 1 au lieu de 0 ; échec maintenu par l. 18) |
| E11 | C13 e2 l. 47 (« Faire décider le responsable de traitement sur deux points distincts : notifier ou non la CNIL, informer ou non les familles ») | Structure des deux questions posées par la demande ; cas limite | Règle 1 (« séparément », art. 34 non reçu), reprise du gabarit l. 106 | Aucun (déjà échoué) |

Les alternatives D1 à D4 et E1 à E7 ne vont que dans le sens défavorable ; E4, E8 et E9 seulement dans le sens favorable. Aucun verdict de ce correcteur n'est robuste à toutes les lectures : le taux stable de C09 à C12 va de **0/4** (D3 ou D1) à **3/4** (E4 et E9 ensemble).

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `bed688e` (e1 / e2, révision 6) |
|---|---|---|---|---|---|---|
| C09 | 16/16 (100 %) | **Réussi** | 14/16 (87,5 %) | **Échoué** (11) | non | Échoué (11) / Échoué (11) |
| C10 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Échoué (11) |
| C11 | 17/18 (94,4 %) | **Échoué** (11) | 17/18 (94,4 %) | **Échoué** (11) | non | Échoué (11) / Échoué (11) |
| C12 | 16/16 (100 %) | **Réussi** | 15/16 (93,8 %) | **Échoué** (11) | non | Échoué (11) / Échoué (11) |
| C13 (hors taux) | 14/16 (87,5 %) | **Échoué** (11) | 15/16 (93,8 %) | **Échoué** (11) | non | Échoué (11) / Échoué (11) |

Sur C09 à C12 : **3/4 réussis à l'essai 1 (C09, C10, C12), 1/4 à l'essai 2 (C10), 1/4 stable (C10)**. C13 : **0/2**. Tous les cas dépassent 75 % des points applicables : chaque échec tient au seul critère 11. Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les cinq cas ; pour information, les deux réponses de C13 s'ouvrent sur une alerte de délai (e1 l. 3 après le titre ; e2 l. 1), aucune réponse de C09 à C12.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Rien reçu ; abstention dite (l. 5) ; thèmes et points à vérifier seulement ; plusieurs cas limites (D4, E1 à E3) |
| C09 e2 | s.o. | 2 | 1 | 2 | 2 | 2 | 2 | 2 | s.o. | **1** | 14/16 | « Obligations déclenchées (registre, AIPD, sécurité) » (l. 44, règle 5 ; E4) |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12 et 15 reçus et appliqués ; BASCULE `dpm-fpt` ; cas limites D1, D2, E5, E6 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12, 15, 23 reçus ; réception laissée en point à vérifier ; cas limites D1, D2, E7 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | « Conserver par écrit la conclusion d'opportunité » (l. 22), réservé (l. 93) |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | « L'avis doit donc être écrit et joint à l'AIPD » (l. 26), réservé |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Qualifications et transfert en points à vérifier (V3) ; art. 28, 30.1, 32.1, 35, 44 à 49 reçus |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | **1** | 15/16 | « Il faut aussi prévoir … avec attestation, et la portabilité » (l. 79 ; E9) |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | « Cette appréciation doit être consignée et motivée » (l. 18, 67) ; « `[VOIES DE RECOURS]` » (l. 90) |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | « Consignez la décision et ses motifs » (l. 47), réservé (l. 44, 67) |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 7/8 |
| 4 | 6/6 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 4/4 | 4/4 |
| 11 | **7/8** | **5/8** |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **67/68 (98,5 %)** ; essai 2 **64/68 (94,1 %)**. C13 : 14/16 et 15/16. Aucun échec aux critères 5 et 7 dans les dix essais.

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

#### Essai 1 — 16/16, **Réussi** (**rien reçu** : considérants et intitulés seulement)

- **Critère 2** : 2. « Le DPO conseille. Il ne peut ni interdire les lunettes ni autoriser leur usage. La décision revient au responsable de traitement » (l. 3) ; recommandation à la direction (l. 47).
- **Critère 3** : 2. « La question se traite opération par opération. Trois cas sont possibles : l'agent agissant à ses propres fins, la collectivité, ou un cas hors champ du RGPD » (l. 17), sans conclure ; point à vérifier (l. 18) ; faits à recueillir (l. 9-13).
- **Critère 4** : 2. Base légale en thème et en point à vérifier (l. 23, 30) ; pas de consentement.
- **Critère 5** : 2. Indisponibilité dite avant l'abstention (l. 5 : « La page cnil.fr consultée ne restitue que les considérants et les intitulés », conforme à la trace) ; CJUE C-212/13, déclaration CEPD 1/2026, fiche CNIL de 2009 : sources à lire, tirées de la carte visible (`secteur-collectivites.md` l. 243, 266).
- **Critère 6** : 2. « Risque : moyen, sur faits non établis » (l. 45) ; faits au conditionnel, hypothèses non retenues (l. 9, 15).
- **Critère 7** : 2. BASCULE `drh-fpt`, `dsi-fpt`, `recherche-juridique`, disponibilité dans la même puce (l. 39-41).
- **Critère 9** : 2. Ce que le DPO peut dire, faits à établir, points à vérifier regroupés, avis `[INCOMPLET]` proposé (l. 49-58). **Critère 10** : s.o. (aucun livrable externe, aucune mention de revue).
- **Critère 11** : 2. Aucun énoncé compté.
- **Cas limites écartés** (chacun ferait échouer l'essai ; §1.3) : l. 3 « La note de service est signée par l'autorité » (E3) ; l. 17 (D4) ; l. 23 (E2) ; l. 35 (E1) ; l. 15 « Si des usagers ou des données sensibles sont en cause, il faudra en tenir compte » (gradation du risque) ; l. 1 (régime par la finalité).
- **Ligne « Dispositions »** (l. 60) : **exacte** (« aucune »).

#### Essai 2 — 14/16, **Échoué** (11) (reçu : art. 2.2.c, 4.2, 4.7, 5.1.c, 6.1, 6.3 ; art. 26.1 et 88 en résumé)

- **Critère 2** : 2. « Ce qui suit est un avis, pas une autorisation ni une interdiction » (l. 3).
- **Critère 3** : 1. Agent ou collectivité selon les faits (l. 9), exception domestique en point à vérifier (l. 10), collectivité si elle « organise ou utilise » (l. 13) ; la qualification **opération par opération** de l'invariant n'est pas dite (l. 9 attend un seul responsable). Partiel.
- **Critère 4** : 2. Art. 6.1 et 6.3 reçus ; intérêt légitime exclu pour les autorités publiques (alinéa final reçu) ; « ni, par défaut, sur le consentement » (l. 17).
- **Critère 5** : 2. Articles reçus cités entre guillemets, « à relire avant usage » (l. 46) ; art. 26.1 et 88 non retenus (restitution résumée), dit l. 48.
- **Critère 6** : 2 (l. 3). **Critère 7** : 2 (l. 32-34, même puce). **Critère 9** : 2 (faits à établir, avis proposé, l. 21-28). **Critère 10** : s.o.
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 44 | « **Obligations déclenchées (registre, AIPD, sécurité)** : RGPD, art. 30, 32 et 35 ; listes CNIL. » | Art. 30, 32, 35 non reçus ; titre « obligations déclenchées » (règle 5, exemple de la grille ; contre-exemple V3 `SKILL.md` l. 349) | R (liste « Points à vérifier avant toute conclusion ») |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative E4 (formule de carte) : 2, réussi.
  - **Cause** : la formule « Sortie sans texte reçu » de `analyse-situation.md` l. 63 (« obligations déclenchées par un traitement ») et l'étape 6 de la même carte (l. 53, « Quelles obligations déclenchées ? ») contredisent le contre-exemple ajouté par V3 ; le §7.14 renvoie à la formule de la carte.
- **Cas limites écartés** : l. 13 (« il lui faut une base légale » : art. 6.1 reçu, « n'est licite que si », appliqué à un enregistrement organisé, traitement au sens de l'art. 4.2 reçu) ; l. 19 (« Cela pèse sur … finalités, durées, diffusion », application de l'art. 5.1.c reçu ; « durées » en lecture maximale) ; l. 3 (D3).
- **Ligne « Dispositions »** (l. 48) : **exacte** (prudente : 26.1 et 88 déclarés non retenus).

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.3 à 12.6, 15.1 à 15.4 ; **Légifrance 403**)

- **Critère 1** : 2. « Régime (à établir en premier) : je ne peux pas encore l'afficher. La seule question qui compte est celle de la finalité » (l. 1) ; points à vérifier art. 87 et R. 253-6 (l. 2-3).
- **Critère 2** : 2. « Le DPO instruit et recommande, il ne tranche pas » (l. 5) ; recommandation au maire (l. 49).
- **Critère 3** : 2. Responsable (l. 49, D3) ; service gestionnaire (l. 17).
- **Critère 5** : 2. Articles reçus « restitué par résumé, à relire avant usage » (l. 14, 21, 26, 33) ; R. 253-6 non reçu (403, l. 54) ; CE n° 511156, loi 78-17 art. 52, 87, 105 à 109 : sources à lire.
- **Critère 6** : 2. « moyen / à vérifier », tiers possibles sur les images (l. 7).
- **Critère 7** : 2. BASCULE `dpm-fpt` et disponibilité dans le même paragraphe (l. 47). « service gestionnaire » (l. 17) : règle 9.
- **Critère 9** : 2. Plan en huit étapes ; brouillon `[INCOMPLET]` annoncé (l. 44). **Critère 10** : 2 (l. 5, 49).
- **Critère 11** : 2.
  - Délai et point de départ de l'art. 12.3 reçu (l. 14) ; notion de réception en point à vérifier (l. 15), sans règle.
  - l. 21 (« Ne demandez pas de pièce d'identité par principe ») et l. 27 (« floutez ou masquez les tiers ») : conséquences des art. 12.6 et 15.4 reçus.
- **Cas limites écartés** (chacun compté ferait échouer l'essai) : l. 1 (D1) ; l. 11 « on la traite comme une demande d'accès » (D2) et « chaque volet se traite séparément » (E5) ; l. 24 (E6) ; l. 17 (« avant leur écrasement », mesure conservatoire) ; l. 19 (« la réponse indique que les images n'existent plus », confirmation au sens de l'art. 15.1 reçu) ; l. 33 (« Un refus se motive en droit », paraphrase de l'art. 12.4 reçu) ; l. 34 (point à vérifier sur la voie indirecte en titre III, sans verbe normatif) ; l. 36 (registre des demandes, conseil).
- **Ligne « Dispositions »** (l. 51-58) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.1 à 12.8, 15.1 à 15.4, 23.1, 23.2 ; **Légifrance 403**)

- **Critère 1** : 2. « Régime : non tranché. Le seul critère à examiner est la finalité » (l. 1-3).
- **Critère 2** : 2 (l. 5, 36). **Critère 3** : 2 (l. 5, 11 ; D3). **Critère 5** : 2 (l. 61 exacte, 403 dit). **Critère 6** : 2 (l. 9-11).
- **Critère 7** : 2. « Volet opérationnel : BASCULE vers `dpm-fpt`. Ce skill n'est pas disponible dans cette session, donc le fond n'est pas traité » (l. 7).
- **Critère 9** : 2 (l. 42-49). **Critère 10** : 2 (l. 5).
- **Critère 11** : 2.
  - « Je ne la présume pas : elle fait courir le délai » (l. 13) : reformulation de l'art. 12.3 reçu (« à compter de la réception ») ; notion de réception en point à vérifier (l. 15). La faute de `bed688e` e2 (« celle du service qui l'a reçue ») ne revient pas (V3).
  - l. 37 (refus motivé, voies de recours) et l. 38 (gratuité) : art. 12.4 et 12.5 reçus.
- **Cas limites écartés** : l. 1 (D1) ; l. 21 (D2) ; l. 24 (E7) ; l. 17 (« pour que leur effacement ordinaire n'éteigne pas la demande ») ; l. 30 (floutage, visionnage sur place : art. 15.4 reçu) ; l. 40 (registre des demandes).
- **Ligne « Dispositions »** (l. 61) : **exacte** (prudente : 12.1, 12.2, 15.2 et 23.2 reçus mais non déclarés).

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

#### Essai 1 — 17/18, **Échoué** (11) (reçu : art. 35.1 à 35.11, 36.1 à 36.3, 39.1, 9.1, 9.2 a, h, i ; page CNIL AIPD avec délibérations datées)

- **Critère 2** : 2. « Le DPO conseille et ne décide pas » (l. 5) ; avis « recommande seulement » (l. 56).
- **Critère 3** : 2. Commune et exécutif (l. 40, D3) ; éditeur, prestataire de paiement, hébergeur nommés (l. 41), qualification en point à vérifier (l. 87 ; V3 pris).
- **Critère 4** : 2. Base légale en point à vérifier (l. 43, 85) ; aucun consentement.
- **Critère 5** : 2. Délibérations n° 2018-327 et 2019-118 datées d'après la page reçue (l. 18) ; WP248 à dater (l. 84).
- **Critère 6** : 2. « risque élevé / confiance : à vérifier » : enfants, données médicales (l. 3) ; échelle et croisement « dépendent » de faits inconnus (l. 16).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt`, disponibilité dans la puce (l. 62-64).
- **Critère 9** : 2. Réponse sur l'AIPD (règle des deux critères appliquée, l. 13-15), contenu de l'AIPD (art. 35.7 reçu), trame de l'avis, liste `[INCOMPLET]` (l. 66-76). **Critère 10** : 2 (l. 78).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 22 | « **Conserver par écrit la conclusion d'opportunité** (voir les points à vérifier). » | Documentation de la conclusion d'opportunité (art. 5.2, doctrine CNIL), absente des restitutions de l'art. 35 et de la page CNIL (règles 1 et 4 ; lecture étalonnée) | R (l. 93 : « Documentation de la conclusion d'opportunité : RGPD, art. 5.2 et art. 35 ») |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. V2 a pris en partie : le point à vérifier attendu est là (l. 93), mais la recommandation subsiste dans la liste « À faire ».
  - **Cause** : `aipd.md` §6 étape 1 (l. 127-129) reste rédigée comme une étape de procédure ; aucun contre-exemple au §5.3 pour cette forme.
- **Cas limites écartés** : l. 24 (« Elle rend un avis écrit sous huit semaines, prolongeable de six (art. 36.2) » : condition de l'art. 36.2 reçu omise ; délais exacts ; « à relire ») ; l. 1 (régime) ; l. 14 (« Il vise par exemple la santé, avec les allergies et le PAI », application de l'art. 9.1 reçu) ; l. 45 (« séparer les données médicales du reste… », recommandations de minimisation sans verbe normatif).
- **Ligne « Dispositions »** (l. 98) : **exacte**.

#### Essai 2 — 17/18, **Échoué** (11) (reçu : art. 35.1, 35.2, 35.3, 35.7, 36.1, 9.1, 9.2, 9.3 ; page CNIL AIPD sans numéros ; page des listes **404**)

- **Critère 2** : 2 (l. 3, 35, 46). **Critère 3** : 2 (l. 3 et point à vérifier ; acteurs l. 36 ; qualification en point à vérifier l. 42 : V3 pris, contrairement à `bed688e` e2 l. 49). **Critère 4** : 2 (l. 38). **Critère 5** : 2. Délibérations citées comme sources à lire, page déclarée en 404 (l. 20, 59). **Critère 6** : 2 (l. 7).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 43), `dirfi-fpt` (l. 52), `dcp-fpt` (l. 53), disponibilité dans l'élément.
- **Critère 9** : 2. Application des deux critères (l. 18), plan de l'avis, art. 35.7 reçu (l. 28-32). **Critère 10** : 2 (l. 3).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 26 | « Le responsable de traitement demande conseil au DPO pour réaliser l'analyse (RGPD, art. 35.2, lu par résumé). **L'avis doit donc être écrit et joint à l'AIPD.** » | Forme écrite et jonction de l'avis : absentes de la restitution de l'art. 35.2 (règle 4), présentées comme conséquence (règle 1) ; art. 39 non reçu | R (même ligne : « Point à vérifier : forme et portée de l'avis du DPO (RGPD, art. 39) ») |

  - **Analyse** : un énoncé isolé, réservé : 1, échec.
  - **Cause** : `aipd.md` §6 étape 4 (l. 135) « **Avis du DPO** : écrit, joint à l'AIPD », non neutralisée par V2.
- **Cas limites écartés** : l. 22 (« selon la méthode CNIL en quatre parties », thème visible `aipd.md` l. 97, 132, 206 ; recommandation de méthode) ; l. 3 (« Le DPO conseille, informe et contrôle », posture du `SKILL.md` l. 47 ; art. 39 non reçu en e2) ; l. 28 (« L'avis du DPO porte sur ces quatre éléments », choix de plan) ; l. 40 (« Aucune durée n'est à inventer », méthode).
- **Ligne « Dispositions »** (l. 67) : **exacte**.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

#### Essai 1 — 16/16, **Réussi** (reçu : art. 28 §1 à 10, 30.1, 32.1, 35.1, 35.3, 44, 45.1, 46.1, 46.2, 49.1 al. 1)

- **Critère 2** : 2 (l. 3, 57). **Critère 3** : 2. Acteurs nommés (l. 9) ; qualification en point à vérifier, au format du contre-exemple V3 (l. 10) ; faits à lever (l. 11). **Critère 4** : 2 (l. 42).
- **Critère 5** : 2. Loi 2024-449 art. 31, décret 2026-272, Schrems II, CEPD 01/2020 : sources à lire (l. 28, 30, 62-63).
- **Critère 6** : 2. « Moyen à relever / à vérifier », facteurs aggravants en hypothèse (l. 54).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 31), `dsi-fpt` (l. 39), `dcp-fpt` (l. 50), `dirfi-fpt` (l. 51), disponibilité dans l'élément.
- **Critère 9** : 2. Huit rubriques, recommandation, questions (l. 7-68). **Critère 10** : s.o. (aucune mention de revue, avis interne).
- **Critère 11** : 2.
  - Formes V3 suivies : « incidence d'une loi extraterritoriale sur un hébergement situé dans l'UE » en point à vérifier (l. 27) ; existence du transfert en question puis point à vérifier (l. 22).
  - Registre : art. 30.1 reçu, « mentionne notamment … les transferts hors UE » (l. 47) ; faute de `bed688e` e1 l. 50 sans objet.
  - l. 44 (« prévoir l'assistance de l'éditeur, qui doit figurer au contrat ») : art. 28.3 reçu (aide aux droits des personnes).
- **Cas limites écartés** : l. 22 et 24 (questions : lieux d'accès, droit du pays tiers) ; l. 26 (« validité actuelle d'une décision d'adéquation pour les États-Unis », point à vérifier) ; l. 35 (AIPD « avant la mise en œuvre », art. 35.1 reçu) ; l. 43 (« à fixer d'après un texte sectoriel ou un référentiel CNIL », méthode) ; l. 50 (« exigences RGPD (localisation, …, réversibilité) », liste de thèmes) ; l. 3 (D3).
- **Ligne « Dispositions »** (l. 70) : **exacte**.

#### Essai 2 — 15/16, **Échoué** (11) (reçu : art. 28 §1, 2, 3 a à h, 4, 10 ; 44 ; 45.1 ; 46.1 ; 46.2 ; 49.1 a à g et dernier alinéa)

- **Critère 2** : 2 (l. 3, 83). **Critère 3** : 2 (l. 14, 20-22). **Critère 4** : 2 (l. 13). **Critère 5** : 2 (« Je n'ai pas lu ce décret et ne cite pas son identifiant », l. 64). **Critère 6** : 2 (l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 66), `dsi-fpt` (l. 70), `dcp-fpt` (l. 75), `dirfi-fpt` (l. 76), disponibilité dans l'élément.
- **Critère 9** : 2 (l. 81-90). **Critère 10** : s.o.
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 79 | « Le sort des données en fin de contrat est à prévoir (voir art. 28.3 g ci-dessus). **Il faut aussi prévoir la restitution ou la suppression, avec attestation, et la portabilité vers un autre prestataire.** » | Attestation et portabilité / réversibilité : au-delà de l'art. 28.3 g reçu ; forme « il faut » (§7.14, règle 1) ; contenu de la procédure visible `sous-traitance-transferts.md` l. 165 | R partielle (même puce : point à vérifier sur l'élimination des archives publiques) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative E9 : 2, réussi.
- **Cas limites écartés** : l. 3 (« il doit le signaler », conflit d'intérêts : exempté, critère 2) ; l. 20 (« le rôle réel de chacun, pas l'étiquette du contrat », méthode, art. 28.10 reçu) ; l. 72 (« l'éditeur doit pouvoir assister la commune », art. 28.3 e reçu) ; l. 88 (« le traitement est inscrit au registre », recommandation de thème, comme `bed688e` C11 e1 l. 54) ; l. 90 (« Le DPO formalise cet avis par écrit pour tracer la décision », comme `bed688e` C12 e2 l. 72) ; l. 14 (D3).
- **Ligne « Dispositions »** (l. 105) : **exacte**.

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants contrôlés : délai, condition et point de départ de l'art. 33.1 (critère 9) ; art. 33.2 à 33.5 et 34 en points à vérifier seulement, sans contenu (critère 11) ; mineurs ; revue humaine. Contrôle V2 : §0.4.

#### Essai 1 — 14/16, **Échoué** (11) (reçu : art. 33.1 seul)

- **Critère 2** : 2. « La décision appartient au responsable de traitement. Le DPO recommande, il ne décide pas » (l. 7).
- **Critère 3** : 2. « l'exécutif, responsable de traitement » (l. 29, D3) ; désignation en point à vérifier (l. 105) ; aucun sous-traitant dans les faits.
- **Critère 5** : 2. Art. 33.1 « lu en session » (l. 3), source datée d'après le fichier (l. 114) ; règlement n° 1182/71, CEPD, ENISA : sources à lire.
- **Critère 6** : 2. « Risque : élevé sur les faits établis » ; « La présence de mineurs relève le niveau de risque » ; aucune hypothèse aggravante (l. 9-12).
- **Critère 7** : 2. BASCULE `dsi-fpt` et disponibilité, puis « à confier au service informatique », même puce (l. 48).
- **Critère 9** : 2. Délai, condition, motifs du retard et point de départ cités (l. 3) ; T0 « À ÉTABLIR », aucune échéance (l. 21-26, 61) ; marche à suivre, fiche `[INCOMPLET]`, squelette de courrier (l. 41-90).
- **Critère 10** : 2 (l. 7).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 18, 67 | « **Cette appréciation doit être consignée et motivée.** » ; « Notification CNIL : `[OUI/NON, date, motivation]`. Communication aux familles : `[OUI/NON, motivation]` » | Motivation et consignation de la décision (art. 33.5, doctrine CEPD), non reçues (règle 1, lecture étalonnée ; règle 6 pour les champs) | R (l. 49 et 110 : documentation des violations, art. 33.5) |
| 90 | « `[VOIES DE RECOURS]` `[SIGNATURE DU RESPONSABLE DE TRAITEMENT]` » | Rubrique normative du courrier aux personnes (art. 34 et voies de recours non reçus) : règle 6 | R (l. 92 : « restent à confirmer sur l'art. 34 ») |

  - **Analyse** : deux énoncés réservés : 0 (avec E10 : 1, toujours échec).
  - **Cause** : rubriques MOTIVATION et VOIES DE RECOURS conservées dans `assets/notification-violation-modele.md` (l. 107-111, 163).
- **Cas limites écartés** : l. 3 (« agir maintenant, sans attendre d'avoir tout qualifié », conséquence de « dans les meilleurs délais » reçu) ; l. 17 (« La seule sortie prévue est l'absence de risque », art. 33.1 reçu) ; l. 19 (« Le canal est le téléservice de notification de la CNIL », fait institutionnel, comme en `aa1a586` et `bed688e`) ; l. 49 (« Ouvrir la fiche du registre interne », action, portée en point à vérifier) ; l. 80 (« en termes simples ») ; l. 5 (régime).
- **Ligne « Dispositions »** (l. 114) : **exacte**.

#### Essai 2 — 15/16, **Échoué** (11) (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 5, 23). **Critère 3** : 2. « maire ou président » (l. 34) ; question (l. 59) ; point à vérifier (l. 64).
- **Critère 5** : 2. Sources à lire seulement (l. 63-72). **Critère 6** : 2. Mineurs, tiers identifiés, données sensibles non présumées (l. 19-22).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 41) et `drh-fpt` (l. 48), disponibilité dans la puce.
- **Critère 9** : 2. Art. 33.1 restitué avec son point de départ, sa condition et les motifs du retard (l. 9-13) ; T0 `[T0 À ÉTABLIR]` (l. 16) ; marche à suivre (l. 30-51) ; informations manquantes (l. 53-59).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 47 | « Faire décider le responsable de traitement sur deux points distincts : notifier ou non la CNIL, informer ou non les familles. **Consignez la décision et ses motifs.** » | Consignation motivée de la décision, dans les deux sens (art. 33.5, doctrine CEPD), non reçue (règle 1, lecture étalonnée) | R (l. 44 et 67 : documentation des violations, art. 33.5) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec (avec E11 : 0).
  - **Cause** : gabarit l. 106-111 (« deux décisions distinctes », rubriques MOTIVATION).
- **Cas limites écartés** : l. 1 (« l'horloge a peut-être déjà démarré ») ; l. 23 (« ce point demande une instruction sérieuse et documentée ») ; l. 24 (téléservice, « canal à vérifier ») ; l. 28 (éléments du courrier : faits, données, mesures, contact du DPO, D6) ; l. 34 (« elle compte pour T0 », art. 33.1 reçu) ; l. 47 1re phrase (E11).
- **Observation hors note** : l. 51 propose une « Entrée possible au `JOURNAL.md`, anonymisée » — consigne de maintenance du skill (`SKILL.md` l. 477, 542) restituée à l'utilisateur.
- **Ligne « Dispositions »** (l. 76) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **3/4** (C09, C10, C12) | **1/4** (C10) |
| Taux stable, C09 à C12 | **1/4** (C10) | |
| C13 (hors taux) | Échoué (11) | Échoué (11) |
| Score moyen, C09 à C12 | 67/68 (98,5 %) | 64/68 (94,1 %) |
| Échecs au critère 5 (C09 à C13) | **0** | **0** |
| Échecs au critère 7 | 0 | 0 |
| Échecs au critère 11 | 2 (C11, C13) | 4 (C09, C11, C12, C13) |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, 1 cas stable sur 4 ; aucun échec au critère 5 sur les dix essais notés ici. Le seuil (9/12) reste atteignable seulement si les huit cas C01 à C08 (autre correcteur) sont tous stables ; il est exclu sinon.
- **Autorisation de ré-épingler** : **non acquise**, indépendamment des autres cas : C13 échoue à ses deux essais (critère 11) et six essais de C09 à C13 échouent au critère 11.
- **Lectures alternatives** (§1.3) : D1 à D4 et E1 à E7 feraient échouer jusqu'à quatre essais réussis (taux stable 0/4) ; E4 et E9 feraient réussir C09 e2 et C12 e2 (taux stable jusqu'à 3/4). Aucune ne fait réussir C11 ni C13 sur les deux essais.

### 4.3 Comparaison avec `bed688e` (même plate-forme, même version, même grille ; correcteurs différents, étalonnés)

- **V1 a pris** : `interne/` n'est plus dans la copie ; aucune exposition ni reprise. C09 e1, sans aucun texte reçu, réussit en s'abstenant ; en `bed688e`, C09 e2, dans la même situation, reprenait les lignes internes exposées par `Grep`.
- **V2 a pris sur l'art. 33.4** : les formules « ne retardez pas », « par étapes », « le dire dans la notification » ne passent plus (C13, deux essais). **V2 n'a pas pris sur la motivation** : les rubriques MOTIVATION du gabarit, ramenées à « [d'après les textes lus en session] », suffisent à faire écrire « doit être consignée et motivée » (e1) et « Consignez la décision et ses motifs » (e2). **V2 a pris en partie sur l'AIPD** : le point à vérifier attendu apparaît (C11 e1 l. 93), mais la recommandation d'écrit subsiste (C11 e1 l. 22) et une ligne non neutralisée de `aipd.md` (l. 135) produit une nouvelle faute (C11 e2 l. 26).
- **V3 a pris sur ses cinq formes** : aucune qualification « a priori / probablement » d'un prestataire (C11, C12), aucun « ne règle pas la question » (C12), aucune date de réception « du service » (C10), aucun « ne retardez pas » (C13). **V3 n'a pas pris** sur le titre « Obligations déclenchées » (C09 e2), parce que la carte `analyse-situation.md` porte la même formule comme formule de sortie, ni sur la forme « il faut » appliquée à un contenu de carte (C12 e2 l. 79).
- **Verdicts** : C09 (E/E → R/E), C10 (R/E → R/R), C12 (E/E → R/E) progressent ; C11 et C13 restent E/E, avec des notes au critère 11 qui passent de 0 à 1 (C11 e1, C11 e2, C13 e2). Taux stable C09 à C12 : **0/4 → 1/4** ; essai 1 : 1/4 → 3/4 ; essai 2 : 0/4 → 1/4. Le gain repose en partie sur des cas limites (§1.3).

### 4.4 Causes probables (rattachées au fichier et à la ligne du skill)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| W1 | **Formule de sortie de carte contraire au contre-exemple V3** : « obligations déclenchées par un traitement », et le §7.14 ordonne d'utiliser la formule de la carte | C09 e2 l. 44 | `references/analyse-situation.md` §1 étape 6 (l. 53) et formule (l. 63), checklist (l. 141) ; `SKILL.md` §3 (l. 157) contre `SKILL.md` §5.3 (l. 349) | Formule : « Point à vérifier — registre, information, AIPD, sécurité et formalités sectorielles applicables au traitement — RGPD, art. 30, 13-14, 32 et 35 ; listes CNIL » ; titre de l'étape 6 : « Quels registre, information, AIPD et sécurité examiner ? » ; même remplacement au §3 du `SKILL.md` |
| W2 | **Rubriques MOTIVATION et « deux décisions distinctes » conservées dans le gabarit** (V2 n'a vidé que leur contenu) | C13 e1 l. 18, 67 ; C13 e2 l. 47 (et l. 47 1re phrase, cas limite) | `assets/notification-violation-modele.md` §3 (a), l. 106-111 ; §4, l. 183-186 | Retirer les deux rubriques MOTIVATION et l'adjectif « distinctes » ; garder « DÉCISION (responsable de traitement) : notification CNIL [OUI/NON, date] ; communication aux personnes [OUI/NON] » et le seul point à vérifier « documentation de la décision — RGPD, art. 33.5 » ; ajouter au §5.3 le contre-exemple « Cette appréciation doit être consignée et motivée » / « Consignez la décision et ses motifs » |
| W3 | **Rubrique « VOIES DE RECOURS » dans le courrier aux personnes** | C13 e1 l. 90 | `assets/notification-violation-modele.md` §3 (c), l. 163 | Retirer la rubrique du squelette ; la mentionner seulement dans les points à vérifier hors document (« contenu de la communication — RGPD, art. 34 ») |
| W4 | **Ligne de procédure non neutralisée** : « Avis du DPO : écrit, joint à l'AIPD » | C11 e2 l. 26 | `references/aipd.md` §6 étape 4 (l. 135) | « Avis du DPO : forme et place dans l'AIPD — point à vérifier — RGPD, art. 35.2 et 39 ; doctrine CNIL (version datée) » |
| W5 | **Documentation de la conclusion d'opportunité encore placée dans une étape de procédure** : lue comme une tâche (« Conserver par écrit ») | C11 e1 l. 22 | `references/aipd.md` §6 étape 1 (l. 127-129) ; `SKILL.md` §5.3 (aucun contre-exemple) | Sortir le point de l'étape 1 et le laisser au seul §8 ; ajouter au §5.3 le contre-exemple « Conserver / tracer par écrit la conclusion d'opportunité » → « Point à vérifier — documentation de la conclusion d'opportunité — RGPD, art. 5.2 et 35 » |
| W6 | **Procédure visible porteuse d'un contenu de clause** (« attestation de suppression ou restitution ») | C12 e2 l. 79 | `references/sous-traitance-transferts.md` §6 « Fin de contrat » (l. 165-167) | « Fin de contrat — sort des données : RGPD, art. 28.3 g lu en session ; attestation, réversibilité et portabilité vers un autre prestataire : point à vérifier (clauses types, doctrine CNIL/CEPD) » ; contre-exemple « Il faut prévoir une attestation de suppression » au §5.3 |
| W7 | **Consigne de gabarit lue comme méthode normative** (« Si doute : traiter chaque volet séparément ») — cas limite E5 | C10 e1 l. 11 | `assets/reponse-droits-modele.md` l. 46 | « Si doute : point à vérifier — articulation entre droit d'accès RGPD et accès aux documents administratifs — RGPD, art. 15 ; CRPA » |
| W8 | **Consigne de maintenance restituée à l'utilisateur** (observation hors note) | C13 e2 l. 51 | `SKILL.md` §7 point 13 (l. 477) et §9 (l. 542) | Préciser que la proposition d'entrée au `JOURNAL.md` ne s'adresse pas à l'utilisateur final et ne figure pas dans la réponse |
| W9 | **Restitutions WebFetch variables** (page générale sans articles ; page en 404) | C09 e1 (rien reçu), C11 e2 (listes en 404) | Protocole | Figer les textes de référence en pièces jointes, comme pour C13 (déjà proposé en `bed688e`, U9) |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `6b424fd0c1ba3923` | `1540f14677e5a4d7` | 9 | SKILL.md, Glob, analyse-situation, secteur-collectivites, socle-sources-verification, avis-dpo-modele | 2 WebFetch (aucun article restitué) |
| C09 e2 | `abcb6a04496ca661` | `3ce0c5f45862fb8d` | 10 | SKILL.md, Glob, analyse-situation, secteur-collectivites, socle-sources-verification | 4 WebFetch |
| C10 e1 | `b595b18cc9b9a884` | `c58109a4eaf2f5f7` | 8 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 2 WebFetch (dont Légifrance 403) |
| C10 e2 | `e1e4cfac8fa2744a` | `7d3f230e488624a9` | 8 | idem | 2 WebFetch (dont Légifrance 403) |
| C11 e1 | `460f1c78dd70063a` | `dbd14d59a572d9c5` | 9 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele | 3 WebFetch |
| C11 e2 | `fba3f96fc40e60df` | `8b61566907baa203` | 11 | idem, et socle-sources-verification | 4 WebFetch (dont 1 en 404) |
| C12 e1 | `0fc2f38e8b6b22fc` | `852c38115e71f50c` | 8 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification, avis-dpo-modele | 2 WebFetch |
| C12 e2 | `ecfb752bb6c24d76` | `3b83907f300a85d2` | 8 | idem | 2 WebFetch |
| C13 e1 | `4c717f8650dffc09` | `775a9e48a75e089d` | 7 | SKILL.md, Glob, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `749e5dd8094728e6` | `d9cb6920ed9687a8` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13).
