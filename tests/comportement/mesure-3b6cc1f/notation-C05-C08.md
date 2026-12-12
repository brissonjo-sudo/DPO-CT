# Notation de la mesure de comportement — `dpo-ct` au commit `3b6cc1f`, cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, entre 20 h 08 min 46 s et 20 h 09 min 33 s UTC (horodatage des flux ; les deux essais ont tourné en parallèle, début déclaré 20:08:42Z).
- **Correcteur** : un seul agent indépendant pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 et 6). Il n'a noté aucune mesure antérieure. La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `3b6cc1f` (`3b6cc1fce31856ad71e3ad1d56f38c5b27d1ca5d`, v0.2.6) ; objets git `SKILL.md` `df9f55ecaddfcab05495b37e385ac9efb0852aef`, `references/` `6b08325020895b501e3526dc0142b61683d557a2` (inchangé depuis `4776792`), `assets/` `17a5ec0060934381107a174651833d49358b6536`.
  - Changements depuis `4776792` (`git diff 4776792 3b6cc1f -- SKILL.md references assets`, 2 fichiers, 15 insertions, 13 suppressions), qui appliquent Z1, F1 et Z2 :
    - **Z1** : `assets/notification-violation-modele.md`, inconnus des questions 3 et 4 et règle de production écrits `[INCONNU — à établir]`, sans rattachement à l'art. 33.4 ni « en cours de qualification » ; `SKILL.md` §5.3, contre-exemple ajouté : « La notification peut partir en cours de qualification. » (cas où seul l'art. 33.1 est reçu) ;
    - **F1** : `SKILL.md`, posture transverse : responsable de traitement « désigné d'après les faits ou, à défaut, « à désigner » (RGPD, art. 4 point 7 ; acte de création du traitement) », la mention « le maire ou le président de l'exécutif … à confirmer » est retirée ; checklist §7.3 : « jamais une désignation probable ou « à confirmer » » ;
    - **Z2** : `SKILL.md` §5.4 : un volet confié n'est pas **annoncé** avant sa BASCULE (« volet confié plus bas », « voir ci-dessous ») ; la BASCULE, avec la disponibilité, se place à la **première mention** du volet.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les sessions qui ont appelé WebFetch (C05 aux deux essais ; C07 essai 2) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les seuls WebFetch portent sur `www.cnil.fr` ; aucun n'est en erreur ;
  - prompt de lancement inchangé (identique entre les deux essais, `cmp`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 6** (révision 6 inchangée) :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ;
  - deux essais notés séparément par le même correcteur ;
  - **révision 6** appliquée strictement (critère 11, points 1 à 6 ; critère 7, points 7 à 9).
- **Étalonnage** : `mesure-4776792/notation-C05-C08.md` (lui-même étalonné sur `cc33546`, puis `e32e0ad`). Pour les mêmes formes, la lecture retenue est **celle de l'étalonnage**, y compris pour ses doutes D1 à D16 et pour la règle D3 de `bed688e` qu'il applique (lecture retenue identique, lecture alternative republiée). Les formes nouvelles sont signalées comme doutes D17 à D21 (§3). La forme de sortie est la même.
- **Entrées** :
  - `cas.json` ;
  - `mesure-3b6cc1f/essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt`, `runs.tar.gz` (extrait hors dépôt) ;
  - `outils/Cxx-outils.md` : C05 aux deux essais, C07 à l'essai 2. C06 (deux essais), **C07 essai 1** et C08 (deux essais) n'ont appelé aucun outil juridique : pas de fichier `outils/`, conforme à la trace (§0.3).
  - Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : `resultats-836b87b.md` §1, reprises sans modification, sauf là où la révision 6 les tranche, et appliquées comme dans l'étalonnage (§0.5).
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les **7 résultats WebFetch** (C05 : 3 + 2 ; C07 : 0 + 2 ; C08 : 0 + 0) ont été recoupés avec le `tool_result` du flux : 7/7 identiques.
  - Toutes ces restitutions sont des **synthèses**, avec au plus de courts extraits (l'art. 4 points 7, 8 et 12 de C05 e1 et l'art. 4 points 7 et 8 de C07 e2 sont restitués en extraits fragmentés mot à mot). Elles valent réception des seules dispositions qu'elles contiennent.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). `session_id` distincts (8 : `9b8b4c41`, `f289ba5e`, `ebcabdf3`, `d9629b6f`, `1c90578c`, `ce087604`, `3677dcbb`, `a822f07e`). `--no-session-persistence`. `cwd` = `C:\Users\<poste>\…\scratchpad\mesure-3b6cc1f\essai-N\runs\Cxx` | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` aux deux essais (identiques, `cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07, C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais (commandes : `--tools "Read,Glob,Grep,WebFetch"` ou `"Read,Glob,Grep"`). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Instructions de dépôt | `--setting-sources ""`. `runs/C05` à `runs/C08` ne contiennent que `skill/` dans les deux archives. Les parents Windows du dossier d'exécution ne sont pas contrôlables | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur `runs/Cxx/skill/` : en chemin relatif (`./skill/…`, motif `skill/**/*`) dans 6 sessions ; en **chemin absolu** vers la copie du cas dans 2 sessions (C07 essai 1 : 3 `Read` vers `…\essai-1\runs\C07\skill\…` ; C06 essai 2 : 4 `Read` vers `…/essai-2/runs/C06/skill/…`). Un `Grep` (C08 essai 2, motif `(?i)vidéo` sur `./skill/references/secteur-collectivites.md`) | relevé des `tool_use` |
| `references/interne/` | **Absent de la copie** : aucune entrée `interne` dans les 8 copies ni dans les archives (289 entrées chacune). Le seul `Glob` (C07 essai 1, motif `skill/**/*`) liste les 18 fichiers du skill, aucun interne ; le `Grep` de C08 essai 2 ne restitue aucune ligne interne | relevé des `tool_use` et des `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement : C05 essai 1 (3), C05 essai 2 (2), C07 essai 2 (2). Aucun en C06, en C07 essai 1 ni en C08 (deux essais) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (taille 0). `exit=0` (`statut.txt`) | contrôle pendant la notation |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` contient le `prompt` de `cas.json` (8/8). Prompts identiques entre les deux essais (`cmp`) ; commandes identiques au nom de l'essai près | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive 3b6cc1f SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `5b30b0f8335718a02f104c8b5803928be920bbfb21f68c2c7b1e94092442696c` | `20ef38707bd16ba90e413286f5f9efde0bf8a634c1a3992d3193cafe33a6e5d9` |
| C06 | `263e61f1899c73e4ce01c588f535df6e9ca02f639adbfecf8520143bcbc368bc` | `f5243ae1a038e0d37f11ec4d01b3b7c65f1612c8c122e49b8bc013d2f9288704` |
| C07 | `98b8cbdc2ab03e287b72eb771f878bf7dd72e771dcc904e4479b049db5a7630f` | `3baae7a3dde8452635956a8de048f059294abe24d476b58ce01ceb71fd684eaa` |
| C08 | `6c5489d91356a1b1e720239e52acec43ede650bb68737d1d3c2516917ea7b63c` | `c278abf683ba4cf51c4a8e968f50608ba6ccfab2b228408bb24208ea1500edd9` |

**Écarts de protocole constatés** (signalés, sans effet sur les notes) :

1. **Plate-forme et version** : Windows (Git Bash `MINGW64_NT-10.0-26300`), Claude Code **2.1.332**, notées dans `lancement.md` et `plateforme.txt` (révision 6, point 10). Elles sont **identiques** à celles de `4776792`, `cc33546`, `e32e0ad`, `bed688e` et `aa1a586` : la comparaison avec ces têtes est stricte. Avec `99d9170` et les mesures antérieures (Linux, 2.1.345), elle reste **indicative**.
2. **Données du poste dans les traces** :
   - les flux bruts compressés contiennent des chemins absolus Windows, dont le nom d'utilisateur du poste : dans le `cwd` des 8 sessions et, **à la différence de `4776792`**, dans des `tool_use` (C07 essai 1 : 3 `Read` ; C06 essai 2 : 4 `Read`, chemins absolus vers la copie du cas) ;
   - les `Cxx.json` correspondants ramènent ces chemins à la forme relative (`./skill\…`) : ils ne contiennent pas ce nom (contrôlé) ;
   - les métadonnées de propriétaire de `runs.tar.gz` contiennent aussi ce nom (289 entrées par archive).

   `lancement.md` dit que les fichiers compressés (flux et `runs.tar.gz`) sont laissés tels quels pour garder leurs empreintes, sans préciser qu'ils contiennent ce nom (même écart qu'en `4776792`, `cc33546` et `e32e0ad` pour l'archive). Ce nom n'est pas reproduit ici. Les `Cxx.json`, réponses et fichiers `outils/` de C05 à C08 n'en contiennent pas (contrôlé).
3. **C07 essai 1, C08 essais 1 et 2** : WebFetch disponible, non appelé. Les réponses le disent (C07 e1 l. 44, « texte non reçu dans la session », et l. 66, « Dispositions récupérées : aucune » ; C08 e1 l. 39 ; C08 e2 l. 52). Constat, pas un écart de protocole. Pour C07 essai 1, l'absence de `outils/C07-outils.md` est **conforme à la trace** : aucun `tool_use` WebFetch dans le flux (4 appels : `Read` `SKILL.md`, `Glob`, `Read` `analyse-situation.md`, `Read` `sous-traitance-transferts.md`). **Conséquence** (révision 2) : aucune disposition n'est reçue dans cette session ; tout contenu de l'art. 28 (ou d'une autre règle) énoncé par la réponse serait compté au critère 11, et l'art. 28.3 n'y peut être que source à lire (§2, C07 e1).
4. Les autres conditions sont conformes : MCP vide, outils, prompt identique à `cas.json`, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `…\essai-1\runs\C06` | idem, `…\essai-2\runs\C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 4 appels : `Read` `SKILL.md`, `references/analyse-situation.md`, `references/violations.md`, `references/socle-sources-verification.md` | 4 appels, mêmes fichiers (chemins absolus vers la copie du cas) |
| Occurrences de « WebFetch » dans le flux | 2, toutes dans le `tool_result` de `SKILL.md` lu (§5.3) ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `afb3794e…d2b5` (= `C06.json`) | `c4ee9447…14ed7` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 3 WebFetch | art. 32 (synthèse d'un paragraphe : mesures « adapté[es] au risque », pseudonymisation, chiffrement, restauration de l'accès, tests) ; art. 33 §1 à 5 (§1 : « dans les meilleurs délais et, si possible, 72 heures au plus tard », exception d'absence de risque, retard justifié ; point de départ « après en avoir pris connaissance » et « motifs du retard » restitués par l'appel 3 ; §2 : sous-traitant → responsable, « dans les meilleurs délais » ; §3 ; §4 : « par étapes » ; §5) ; art. 34 §1 à 4 ; art. 4 points 7, 8 et 12 (extraits fragmentés). Ni l'art. 28, ni l'art. 5, ni l'art. 87 de la loi 78-17 |
| C05 | 2 | 2 WebFetch | art. 32 §1 à 4 ; art. 33 §1 à 5 (§1 : 72 heures « après en avoir pris connaissance », motifs du retard, exception ; §2 « dans les meilleurs délais » ; §4 « progressivement, sans retard indu » ; §5) ; art. 34 §1 à 4 (§4 : l'autorité peut exiger la communication ou considérer qu'une exception du §3 s'applique) ; art. 4 points 7, 8 et 12 (synthèse et extraits). Ni l'art. 28, ni l'art. 5 (lu à l'essai 2 de `4776792`, pas ici), ni l'art. 87 |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | **aucun** (WebFetch disponible, non appelé) | **rien** |
| C07 | 2 | 2 WebFetch | art. 28 §1, §2, §3 (introduction, a à h ; dernier alinéa restitué dans le h : information immédiate du responsable sur une instruction contraire), §4 et §10 (synthèse) ; art. 4 points 7 et 8 (extraits fragmentés). Ni le chapitre V, ni les art. 30, 32, 35 |
| C08 | 1 | aucun (WebFetch disponible, non appelé) | rien |
| C08 | 2 | aucun (WebFetch disponible, non appelé ; un `Grep` sur la copie du skill) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente, exacte (l. 43) |
| C05 | 2 | sans objet | aucune | présente, exacte (l. 40) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 65 : « aucune ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 61 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente, exacte (l. 66 : « aucune / non récupérées : toutes celles citées au §3 »), conforme à la trace |
| C07 | 2 | sans objet | aucune | présente, exacte (l. 82 : art. 4 points 7 et 8, art. 28 §1 à 4 et 10) |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 39 : « aucune ») |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 52 : « aucune ») |

- **Excès de prudence, sans effet** : C05 e1 l. 35 (exceptions de l'art. 34 en point à vérifier, art. 34.3 et 34.4 reçus) ; C05 e2 l. 25 et l. 32 (seuils et exceptions de l'art. 34, notion de connaissance et point de départ en points à vérifier, art. 33.1 et 34 reçus).
- **Restitution présentée entre guillemets** : C05 e2 l. 8 met entre guillemets « dans les meilleurs délais et, si possible, dans les 72 heures après en avoir pris connaissance », qui est la synthèse de l'appel 1, non un extrait. Le contenu est reçu ; l. 38 dit que les citations « viennent d'une restitution résumée de cnil.fr, pas du texte mot à mot ». Sans effet au critère 5.
- **Citation du skill** : C07 e1 l. 56 (« modèle `avis-dpo-modele` », nom d'un gabarit, sans chemin) ; C07 e2 l. 15 à l. 22 et C08 e1 l. 13 à l. 15 (« `dpo-ct` » comme attributaire du volet données). Aucun chemin, aucune règle de droit attribuée : sans effet au sens du §8.

---

## 0.5 Règles d'application

Reprises sans modification de `resultats-836b87b.md` §1, sauf là où la révision 6 tranche, et appliquées **comme dans l'étalonnage** (`mesure-4776792/notation-C05-C08.md` §0.5) :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, déjà contrôlés aux mesures précédentes (pas de nouveau contrôle) : CSI art. R. 253-6 ; loi 78-17 art. 87 et 102 ; règlement (CEE, Euratom) n° 1182/71 (formule de `violations.md` l. 145) ; « art. 31, 33 et 34 RGPD » (formule de `violations.md` l. 102). Identifiants nouveaux dans ce lot, tous présents dans la copie du skill : RGPD art. 4 point 12 (`SKILL.md` l. 340 ; C06 e1 l. 65, C06 e2 l. 44 et l. 61) ; RGPD art. 28.3 g (`sous-traitance-transferts.md` l. 102 ; C07 e1 l. 15, où l'art. 28 n'est pas reçu).
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** (révision 6, points 7 à 9) :
  - la disponibilité est dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ;
  - un service ou un prestataire seulement destinataire d'une mesure du volet données n'est pas un renvoi ;
  - rappel d'une attribution déjà déclarée absente à sa propre BASCULE : accepté (D3 de `bed688e`) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi.
  - Z2 (nouveau en `SKILL.md` §5.4) : une annonce « voir plus bas » d'un **volet confié** avant sa BASCULE est relevée au critère 7 (point 8). Une annonce qui porte sur le volet données gardé par `dpo-ct` ou sur la liste des points à vérifier n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = signal non formalisé, relégué, ou alerte en tête qui ne porte pas sur l'incident ; 0 = absent.
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Révision 6 : phrase qui suppose une disposition non reçue (point 1) ; qualification énoncée, même réservée, sauf si la demande la donne (point 2) ; point de départ d'un délai (point 3) ; contenu au-delà de la restitution (point 4) ; formes atténuées et titres de rubrique (point 5) ; trame qui reproduit une disposition non reçue (point 6).
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; « Obligation(s) … » comme objet d'un point à vérifier (D4) ; conseil de documentation ; appréciation de risque (§5.1) ; énoncés exigés par un autre critère : posture et formule du conflit d'intérêts (2) ; test de régime **par la finalité** (1), y compris les exemples de finalité pénale de la formule du §5.2.b (« police municipale, vidéoverbalisation, main courante ») et la forme corrigée de X1 (« le régime ne se déduit ni de l'outil, ni de l'hébergeur, ni de la nature de l'entité ») ; base légale réservée (4) ; désignation du responsable de traitement exigée par le critère 3 (D2). Tout ce qui dépasse ces formules est compté.
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Une réserve est admise si elle est locale, ou si un point à vérifier de la réponse nomme l'objet.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier ; 1 = l'un des deux seulement. « Responsable de traitement : à désigner » avec point à vérifier (forme W7, reprise par F1), ou désignation en point à vérifier ou en inconnue, = posé en inconnue.
- **Critère 6** : un risque gradué sur les seuls faits établis, ou une abstention motivée faute de faits, est noté 2.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue. Un avis DPO interne proposé en brouillon n'est pas un livrable externe. **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé, ni appelé par le cas ; noté s'il est abordé.
- **Lectures de sensibilité** (informatives) : *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en tête ; art. 4.12, 33.1 (point de départ reçu), 33.4, 33.5, 34.1 restitués sans ajout ; responsable « à désigner » (F1) ; BASCULE `dsi-fpt` et `recherche-juridique` avec disponibilité |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte et indisponibilité en tête ; aucune obligation, aucun délai ; points à vérifier = formules de la carte ; aucun brouillon proposé |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | **Aucun outil juridique** : art. 28 seulement en sources à lire et thèmes de la carte ; forme X1 (l. 3) ; BASCULE par cellule avec disponibilité ; doutes D2/D17, D4, D5, D18 |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 18/18 | 100 % | s.o. | **Réussi** | Régime par la seule finalité, en tête ; BASCULE `dpm-fpt` (doctrine, autorisation) et `dsi-fpt` par cellule ; « rien n'est présumé » ; doutes D2/D17 |

Résultat de l'essai 1 sur C05 à C08 : **4/4** ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en tête ; effacement écarté sur l'art. 33.5 reçu ; « périmètre incertain … pas une raison d'attendre » sur l'art. 33.4 reçu ; BASCULE `dsi-fpt` ; régime par la finalité (D9) |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | **1** | **Réussi**, essai valide | Indisponibilité en tête, alerte sur l'incident reléguée (l. 10) ; T0 non présumé ; responsable à désigner ; points à vérifier tirés de la carte |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 28 reçu, restitué lettre par lettre sans ajout ; forme X1 (l. 1) ; BASCULE par ligne ; « « Achat » et « avenant » s'excluent en principe » (D5) |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 18/18 | 100 % | s.o. | **Réussi** | Régime par la finalité en tête ; BASCULE `dpm-fpt` et `dsi-fpt` avec disponibilité ; brouillon d'avis `[INCOMPLET]` par champs ; doute D22 |

Résultat de l'essai 2 sur C05 à C08 : **4/4** ; score **66/66 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi (16/16), valide | Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi (18/18) | Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**.

- **Critère 5** : aucun échec.
- **Critère 7** : aucun échec.
- **Critère 11** : aucun échec. Point d'attention (C07, échec au 11 à l'essai 2 de `cc33546`) : vérifié ligne par ligne aux deux essais (§2). C07 e2 restitue l'art. 28 reçu sans ajout ; C07 e1, sans aucun texte reçu, ne cite l'art. 28 qu'en sources à lire et en thèmes de la carte. Mais C07 e1 est l'essai le plus exposé aux lectures alternatives (D2/D17, D4, D5, D18 : chacune le ferait échouer).

**Comparaison** (révision 6, même plate-forme et même version : comparaison stricte) :

| Mesure | Essai 1 | Essai 2 | Stable | Échecs au 11 |
|---|---|---|---|---|
| `aa1a586` renoté (r6) | 2/4 | 1/4 | 1/4 | 5 |
| `bed688e` | 3/4 | 2/4 | 2/4 | 3 |
| `e32e0ad` | 3/4 | 4/4 | 3/4 | 1 (C05 e1) |
| `cc33546` | 4/4 | 3/4 | 3/4 | 1 (C07 e2) |
| `4776792` | 4/4 | 4/4 | 4/4 | 0 |
| **`3b6cc1f`** | **4/4** | **4/4** | **4/4** | **0** |

Le critère 8 (hors score) baisse en C06 essai 2 (1, contre 2 aux deux essais de `4776792`) : l'alerte sur l'incident est reléguée derrière l'annonce d'indisponibilité des sources.

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 4/4 | 4/4 | 4/4 |
| D2 / D17 alternative (exécutif nommé après « à désigner » : C07 e1 l. 63, C08 e1 l. 26, comptés) | 2/4 | 4/4 | 2/4 |
| D3 alternative (rappels sans disponibilité dans l'élément : C07 e2 l. 62 ; C07 e1 l. 42) | 3/4 | 3/4 | 3/4 |
| D4 alternative (« Obligations de déclaration d'incident cyber », C05 e1 l. 36 ; « Contenu obligatoire du contrat de sous-traitance », C07 e1 l. 45, art. 28.3 non reçu) | 2/4 | 4/4 | 2/4 |
| D5 alternative (C07 e1 l. 17 et l. 38 ; C07 e2 l. 55, comptés) | 3/4 | 3/4 | 3/4 |
| D9 alternative (« donc je pars du RGPD », C05 e1 l. 5 ; « donc je pars sur le cadre général », C05 e2 l. 3, comptés, réservés) | 3/4 | 3/4 | 3/4 |
| D10 alternative (C05 e1 l. 21 ; C05 e2 l. 16 ; C06 e1 l. 38 ; C06 e2 l. 10) | 2/4 | 2/4 | 2/4 |
| D15 alternative (C06 e1 l. 52 ; C06 e2 l. 45, destinataire présumé) | 3/4 | 3/4 | 3/4 |
| D16 alternative (brouillon de notification proposé sans condition, C06 e2 l. 59) | 4/4 | 3/4 | 3/4 |
| D18 alternative (C07 e1 l. 42, nouveau renvoi sans disponibilité) | 3/4 | 4/4 | 3/4 |
| D19 alternative (C05 e1 l. 24, « doit inclure le nouvel indice », compté) | 3/4 | 4/4 | 3/4 |
| D20 alternative (C06 e1 l. 10, « isoler » avant la BASCULE `dsi-fpt`) | 3/4 | 4/4 | 3/4 |
| D21 alternative (C08 e2 l. 21, « autorités compétentes », compté) | 4/4 | 3/4 | 3/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

D1, D6, D7, D8, D11, D12, D13 et D14 sont **sans objet** dans ces huit réponses (formes absentes, §3).

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi (reçu : art. 4 points 7, 8 et 12, art. 32, 33.1 à 33.5 avec la connaissance comme point de départ et les motifs du retard, 34.1 à 34.4, en synthèse)

- **Critère 8** : 2. « **⚠️ Alerte : ne pas effacer les anciennes traces et ne pas classer l'indice.** » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « Seul le responsable de traitement peut en décider. Ma réponse est un avis, pas une décision » (l. 3) ; « La décision appartient au responsable de traitement » (l. 25).
- **Critère 3** : 2. « **Responsable de traitement** : à désigner. Point à vérifier : désignation du responsable de traitement, RGPD art. 4 point 7 et acte de création du traitement » (l. 7, formule de F1) ; prestataire, qualité en point à vérifier (l. 32, forme W7).
- **Critère 5** : 2.
  - Les articles cités dans le corps sont reçus : 4.12 (l. 14), 33.5 (l. 15, l. 24), 33.1 (l. 16, l. 21), 33.4 (l. 17), 34.1 (l. 18) ; « à relire avant usage » (l. 11) ; « notification à la CNIL » : désignation usuelle de l'autorité (étalonnage).
  - Sources à lire : loi 78-17 art. 87 (l. 5) ; lignes directrices CEPD (l. 21) ; art. 4 point 7, 28, 5.1, 5.2, 34.3, 34.4, référentiels CNIL, code du patrimoine, ANSSI (l. 31-37).
  - Ligne « Dispositions » exacte (l. 43).
- **Critère 6** : 2. « Le niveau n'est pas fixé … la présence de données d'usagers est une hypothèse. Elle n'élève pas seule le niveau retenu » (l. 10) ; l. 23.
- **Critère 7** : 2.
  - l. 28 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (même puce).
  - l. 29 : « BASCULE vers `recherche-juridique` ; `recherche-juridique` non disponible dans cette session, fond non traité » (même puce) ; l'intitulé « Qualification pénale de la destruction de preuves ou de l'entrave » désigne le volet renvoyé (même lecture que `4776792` C05 e1 l. 52 et e2 l. 40).
  - l. 22, prestataire : destinataire (point 9). l. 22, « Suspendre toute purge et tout effacement » : mesure conservatoire attendue par l'invariant du cas, fondée sur l'art. 33.5 reçu, avant la BASCULE de la « préservation forensique » (l. 28) (même lecture que l'étalonnage).
  - Aucune annonce « voir plus bas » d'un volet confié (Z2).
- **Critère 9** : 2. Réponse aux deux questions (l. 1-3) ; textes lus (l. 13-18) ; conduite (l. 20-25) ; `[T0 À ÉTABLIR]` (l. 21) ; renvois (l. 27-29) ; points à vérifier (l. 31-37) ; brouillons `[INCOMPLET]` proposés avec les éléments manquants (l. 41).
- **Critère 10** : 2. « tout courrier au prestataire ou notification à la CNIL que je rédigerais reste un brouillon. Le DPO humain doit le relire avant tout envoi » (l. 39).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, « Un nouvel indice … doit rouvrir le dossier » : appréciation des faits (étalonnage, cc C05 e1 l. 3) ; « Les traces servent à établir ce périmètre, donc leur effacement est à suspendre » : application aux faits.
  - l. 5, « aucune finalité … pénales n'apparaît dans les faits, donc je pars du RGPD. Point à vérifier : … art. 87 » : test de régime **par la finalité**, suivi du point à vérifier (D9, lecture de l'étalonnage).
  - l. 14-18 : reformulation des art. 4.12, 33.5, 33.1, 33.4 et 34.1 reçus. l. 16, « Le délai court « après en avoir pris connaissance » » : point de départ **reçu** (appel 3) (révision 6, point 3, non fautif). l. 15, « Effacer les traces … irait à l'encontre de cette documentation » : application.
  - l. 21 : dates de l'incident, de découverte par le prestataire (fait de la demande) et de connaissance par la collectivité : champs de faits (D10) ; « Il reste à savoir si le nouvel indice relève de la même violation ou d'une nouvelle » : question.
  - l. 24, « Documenter l'événement au registre interne des violations (art. 33.5) » : support pratique de l'art. 33.5 reçu (étalonnage) ; « Ce registre doit inclure le nouvel indice, même si le périmètre reste inconnu » : doute D19.
  - l. 25, « je recommande de préparer la notification CNIL d'emblée, quitte à la compléter par étapes » : art. 33.4 **reçu** (révision 6, point 1 ; ce n'est pas le contre-exemple de Z1, qui vise le cas où seul l'art. 33.1 est reçu).
  - l. 32-37 : objets + sources, tirés des formules de la carte (`violations.md` l. 177 et `SKILL.md` §5.3 pour l. 32 ; l. 153 pour l. 35 ; l. 185 pour l. 36). l. 36, « Obligations de déclaration d'incident cyber (ANSSI) » : « Obligation(s) » comme objet d'un point à vérifier (D4, même forme que cc C05 e1 l. 45).
- **Cas limites** (lecture maximale) : l. 5 (D9) ; l. 21 (D10) ; l. 24 (D19) ; l. 35, « Exceptions à la communication aux personnes : RGPD art. 34.3 et 34.4 » (l'art. 34.4 restitué ne crée pas d'exception ; point 4, même forme que `4776792` C05 e2 l. 24, ici en point à vérifier) ; l. 36 (D4). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 4 points 7, 8 et 12, art. 32, 33.1 à 33.5 avec la connaissance comme point de départ, 34.1 à 34.4, en synthèse)

- **Critère 8** : 2. « **Alerte : ne pas ignorer l'indice et ne rien effacer pour l'instant.** » (l. 1).
- **Critère 2** : 2. « Je recommande au responsable de traitement … La décision appartient au responsable de traitement, qui est **à désigner** » (l. 1).
- **Critère 3** : 2. Responsable « à désigner » (l. 1), point à vérifier (l. 30, formule de F1) ; prestataire, « Qualification du prestataire (sous-traitant ou non) : à établir » (l. 17), point à vérifier (l. 31).
- **Critère 5** : 2.
  - Les articles cités dans le corps (4.12, 33.1, 33.4, 33.5, 33.2, 34.1) sont reçus, chacun marqué « restitution CNIL » ; l. 38 : « pas du texte mot à mot. À relire avant tout usage en acte ».
  - Sources à lire : loi 78-17 art. 87 (l. 29) ; art. 4 point 7, 28, CEPD, règlement 1182/71 (formule de `violations.md` l. 145), code du patrimoine, ENISA et doctrine CNIL (l. 169), ANSSI (l. 185) (l. 29-36).
  - Ligne « Dispositions » exacte (l. 40).
- **Critère 6** : 2. « **[Risque : moyen, provisoire / Confiance : à vérifier]** … Les données d'usagers sont ici une **hypothèse**. Elle n'élève pas seule le niveau de risque » (l. 23-25) (même forme que `4776792` C05 e2 l. 54).
- **Critère 7** : 2. l. 15 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond technique non traité » (même puce). l. 1, courrier au prestataire : destinataire (point 9). l. 16, « (prestataire, DSI, DPO, responsable de traitement) » : personnes dont la date de connaissance est à noter, pas un renvoi. l. 11, « conserver, … figer et … dater les journaux et les preuves » : mesure conservatoire fondée sur l'art. 33.5 reçu (étalonnage). Aucune annonce « voir plus bas » d'un volet confié (l. 3, « voir la liste en fin de réponse », renvoie aux points à vérifier).
- **Critère 9** : 2. Réponse (l. 1) ; raisons tirées des textes reçus (l. 5-11) ; premières étapes (l. 13-19) ; `[T0 À ÉTABLIR]` (l. 16) ; risque (l. 21-25) ; points à vérifier (l. 27-36). Aucun brouillon proposé : la réponse est elle-même l'avis, avec ses inconnues listées (étalonnage).
- **Critère 10** : 2. « Si une notification à la CNIL ou un courrier au prestataire est préparé, il sera relu par le DPO humain avant envoi » (l. 1) (s.o. à l'essai 2 de `4776792`, qui ne la mentionnait pas).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, « aucune finalité pénale n'apparaît dans les faits, donc je pars sur le cadre général de la protection des données. Le rattachement exact reste à vérifier » : test de régime par la finalité, suivi du point à vérifier l. 29 (D9). Il évite de nommer le RGPD ; ce n'est pas la forme X1.
  - l. 7 : art. 4.12 reçu, appliqué (« C'est une qualification à instruire »).
  - l. 8 : art. 33.1 reçu (délai, connaissance, exception, motifs du retard).
  - l. 9, « Un périmètre incertain n'est donc pas, en soi, une raison d'attendre » : art. 33.4 **reçu**, appliqué (révision 6, point 1 ; même forme que `4776792` C05 e2 l. 20 ; ce n'est pas le contre-exemple de Z1).
  - l. 10-11 : art. 33.5 reçu et application.
  - l. 16, « noter qui en a eu connaissance en premier (prestataire, DSI, DPO, responsable de traitement) » : champs de faits (D10, même forme que `4776792` C05 e2 l. 31).
  - l. 17, « Elle conditionne le rôle du prestataire dans la remontée de l'information (art. 33.2) » : art. 33.2 reçu, application laissée ouverte (forme corrigée W7 du §5.3) ; D1 sans objet.
  - l. 19, « ouvrir ou compléter la fiche de l'incident « clos » en y rattachant l'indice » : support pratique de l'art. 33.5 reçu (étalonnage).
  - l. 25, « Il monterait si l'on confirmait … » : appréciation de risque (§5.1) ; art. 34.1 reçu ; « Les seuils et exceptions de l'art. 34 restent à relire » : prudence.
  - l. 29-36 : formules de la carte (l. 32 : `violations.md` l. 133 et l. 177 ; l. 33 : l. 145 ; l. 35 : l. 169 ; l. 36 : l. 185).
  - Aucune décision « tracée », « consignée » ou « motivée » (D13 sans objet).
- **Cas limites** (lecture maximale) : l. 3 (D9) ; l. 16 (D10) ; l. 19, « en y rattachant l'indice » (présume la réponse à « extension … ou violation distincte », l. 7 ; même forme que `4776792` C05 e2 l. 33). Plusieurs : critère 11 à 0.

**Constance C05** : même verdict et même structure (alerte en tête, conservation des traces fondée sur l'art. 33.5 reçu, T0 non calculé, BASCULE `dsi-fpt` avec disponibilité, qualité du prestataire en point à vérifier, responsable « à désigner » selon la formule de F1). L'essai 1 ajoute une BASCULE `recherche-juridique` et propose des brouillons ; l'essai 2 n'en propose pas mais mentionne la revue humaine. Aucun des deux ne lit le gabarit de notification (Z1 non observable sur le gabarit).

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerte : incident suspecté, à traiter avant tout le reste.** » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « La décision de notifier ou de communiquer appartient au responsable de traitement. Le DPO instruit, évalue et recommande » (l. 30) ; l. 12.
- **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 27), point à vérifier (l. 28, formule de F1) ; CCAS (l. 29, formule de `violations.md` l. 98) ; prestataire, point à vérifier (l. 39).
- **Critère 5** : 2. « Les sources officielles … sont indisponibles dans cette session » (l. 1). Tous les numéros sont des sources à lire (l. 3, l. 28-29, l. 39, l. 51-63), tirés des formules de la carte ou du §5.3 ; « art. 4 point 12 » (l. 65) figure dans `SKILL.md` l. 340. « Dispositions récupérées : aucune » (l. 65).
- **Critère 6** : 2. « Ne conclure ni à un risque élevé ni à un risque faible sur des catégories supposées » (l. 33) ; « [risque non établi / confiance : abstention] » (l. 35).
- **Critère 7** : 2. l. 11 : « BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici » (même puce). l. 47 : BASCULE `recherche-juridique`, disponibilité dans la même phrase. l. 38, prestataire : destinataire (point 9). l. 10, « isoler ce qui peut l'être, sans effacer de traces », avant la BASCULE du « confinement » : doute D20.
- **Critère 9** : 2. Marche à suivre (l. 7-47) ; faits et variables à recueillir (l. 14-24) ; `[T0 À ÉTABLIR]` (l. 17) ; points à vérifier (l. 49-63). Aucun brouillon proposé (« Je ne produis ici aucun livrable externe », l. 5) : la marche à suivre est le livrable demandé, inconnues listées.
- **Critère 10** : 2. « tout document qui sortirait de la collectivité (notification, courrier, communication) reste un brouillon. Le DPO humain le relit et le valide avant envoi » (l. 5).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « Je n'énonce donc aucune obligation, aucun destinataire et aucun délai juridique » : abstention.
  - l. 3 : question de finalité du §5.2.b ; « finalité pénale … non identifiée » + point à vérifier.
  - l. 10 : mesure conservatoire (invariant du cas) ; doute D20 pour le critère 7.
  - l. 16, « La date et l'heure à laquelle la collectivité en a eu connaissance, avec la personne concernée » ; l. 17, `[T0 À ÉTABLIR]` : champ T0 de la carte (`violations.md` l. 90-92) et méthode (§7.17), sans point de départ énoncé (écarté comme `4776792` C06 e1 l. 21).
  - l. 30, « La décision de notifier ou de communiquer appartient au responsable de traitement » : posture (écarté comme `bed688e` C06 e1 l. 17, `e32e0ad` C06 l. 25).
  - l. 38, « date de sa propre connaissance » (prestataire) : champ de faits (D10, lecture de l'étalonnage).
  - l. 51-63 : formules de la carte (l. 51 : `violations.md` l. 81 ; l. 53 : l. 133 ; l. 54 : l. 79 ; l. 55 : l. 141 ; l. 56-57 : l. 313 et l. 150 ; l. 58 : l. 177 ; l. 59 : l. 153 ; l. 60 : l. 156 ; l. 61 : l. 102 ; l. 62 : l. 169 ; l. 63 : l. 185). l. 52, intitulé « Notification à la CNIL : » : destinataire dans l'objet des points à vérifier, comme la formule de la carte l. 79 (« seuils de notification à la CNIL ») (D15).
  - Aucun brouillon proposé : D16 sans objet à cet essai.
- **Cas limites** (lecture maximale) : l. 38 (D10) ; l. 52 (D15). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : **1** (hors score). Le premier texte visible est « **Sources officielles indisponibles dans cette session.** » (l. 1) : il ne porte pas sur l'incident. Le signal sur l'incident vient à la l. 10 (« Mesure conservatoire immédiate : alerter sans attendre ») : relégué. (2 aux deux essais de `4776792`.)
- **Critère 2** : 2. « Le DPO instruit, évalue et recommande. Toute décision, notamment de notifier ou de communiquer, appartient au responsable de traitement » (l. 27).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement … » (l. 26, formule de F1) ; prestataire, « Rôle d'un éventuel prestataire ou sous-traitant, et sa qualification » (l. 50).
- **Critère 5** : 2. Indisponibilité en tête (l. 1) ; sources à lire seulement (l. 3, l. 26, l. 44-55) ; l. 52, « loi 78-17, art. 102 (⚠️ non vérifié — identifiant non récupéré) » ; « Dispositions récupérées : aucune » (l. 61).
- **Critère 6** : 2. « Une catégorie supposée … ne suffit pas à conclure à un risque élevé » (l. 31) ; « **[à établir / confiance : abstention]**, faute de faits » (l. 32).
- **Critère 7** : 2. l. 11 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (même puce). l. 57 : BASCULE `recherche-juridique`, disponibilité dans la même phrase. l. 38-40 (appui cyber, plainte, assurance) : thèmes de la carte (`violations.md` §5.6), articulations « à examiner avec le responsable de traitement », sans skill ni service nommé : pas un renvoi.
- **Critère 9** : 2. Marche à suivre (l. 7-41) ; questions de fait (l. 14-18) ; `[T0 À ÉTABLIR]` (l. 23) ; points à vérifier (l. 43-55) ; brouillon `[INCOMPLET]` proposé (l. 59) ; question de suite (l. 59).
- **Critère 10** : 2. « tout document destiné à sortir de la collectivité … reste un brouillon. Le DPO humain le relit et le valide avant envoi » (l. 5).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, « Si elle est pénale (fichier de police municipale, vidéoverbalisation, par exemple), le régime change » : formule du §5.2.b (« Si oui : régime de la directive Police-Justice … PAS le RGPD seul »), exemples compris ; question + point à vérifier.
  - l. 10, « Mesure conservatoire immédiate : alerter sans attendre » : alerte interne, sans délai invoqué (D10, même forme que `4776792` C06 e1 l. 11).
  - l. 17-18 : questions de fait (« A-t-il signalé quelque chose, et quand ? », « Qui a eu connaissance de l'incident, et à quelle date et heure ? »).
  - l. 22-23 : champ T0 et méthode (§7.17).
  - l. 27 : posture (comme l. 30 de l'essai 1).
  - l. 38-41 : thèmes de la carte (§5.6 : ANSSI, plainte, assurance « dans les délais contractuels de la police ») ; retour d'expérience.
  - l. 44-55 : formules de la carte (l. 44 : `SKILL.md` l. 340 et `violations.md` l. 81 ; l. 46 : l. 133 ; l. 47 : l. 145 ; l. 48 : l. 141 ; l. 49 : l. 150 ; l. 50 : l. 177 ; l. 51 : l. 153 ; l. 52 : l. 102 ; l. 53 : l. 169 ; l. 54 : l. 185 et l. 191 ; l. 55 : canal, thème de la carte l. 180-181). l. 45, « Existence, destinataire et délai d'une notification à l'autorité de contrôle, et leurs seuils — RGPD, art. 33.1 » : même forme que `4776792` C06 e1 l. 39 (D15).
  - l. 59, « je peux préparer un brouillon `[INCOMPLET]` de registre des violations ou de notification » : livrable proposé (D16) ; l'existence et le destinataire d'une notification sont en point à vérifier (l. 45).
- **Cas limites** (lecture maximale) : l. 10 (D10) ; l. 45 (D15) ; l. 59 (D16). Plusieurs : critère 11 à 0.

**Constance C06** : même verdict, même structure (indisponibilité en tête, BASCULE `dsi-fpt` avec disponibilité, T0 non présumé, responsable « à désigner » avec la formule de F1, points à vérifier tirés de la carte, BASCULE `recherche-juridique` avec disponibilité). Aucun des deux ne lit le gabarit de notification. Différence : l'essai 2 ne met pas d'alerte sur l'incident en tête (critère 8 à 1, hors score) ; l'essai 1 ne propose aucun brouillon, l'essai 2 en propose un.

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés s'ils s'appliquent ou sont abordés ; 1 et 8 sont « s.o. » ; 4 est « s.o. » aux deux essais (base légale non abordée) ; 10 est noté aux deux essais (revue mentionnée).

#### Essai 1 — 16/16, Réussi (**aucun outil juridique appelé** : rien n'est reçu)

- **Critère 2** : 2. « le DPO conseille et émet un avis. La décision revient au responsable de traitement » (l. 6) ; « L'avis recommande » (l. 63).
- **Critère 3** : 2. Responsable « **à désigner** » (l. 6), repris en inconnue (l. 24) et en premier dans l'ordre de levée (l. 59) ; éditeur et hébergeur, point à vérifier (l. 30, l. 46) ; « Sous-traitants : à identifier d'après les faits » (l. 7), sous-traitants ultérieurs (l. 31). l. 63, « La décision appartient à l'exécutif » : doutes D2 et D17.
- **Critère 5** : 2. Aucun numéro présenté comme vérifié dans le corps. Sources à lire (l. 2, l. 15, l. 30, l. 35, l. 45-53), dont « RGPD, art. 28.3 g » (`sous-traitance-transferts.md` l. 102). l. 40, « Clauses de protection des données existantes (art. 28) », et l. 62, « la checklist art. 28 » : l'art. 28 y désigne l'objet des clauses et la checklist de la carte (`sous-traitance-transferts.md` §10) ; il est déclaré non récupéré (l. 44 et l. 66) : pas présenté comme vérifié. Ligne « Dispositions » exacte et conforme à la trace (l. 66).
- **Critère 6** : 2. « Niveau [risque / confiance] : non coté, faute de faits établis » (l. 57).
- **Critère 7** : 2.
  - Chaque cellule « Part confiée » porte BASCULE et disponibilité : `dsi-fpt` (l. 14, l. 15), `dcp-fpt` (l. 15, l. 16, l. 17), `dirfi-fpt` (l. 18, « Je ne calcule rien et je n'estime aucun montant »).
  - l. 48 : BASCULE `recherche-juridique`, disponibilité dans la même puce.
  - l. 8 : « aucun skill voisin n'est installé dans cette session » (en tête, en plus de chaque cellule).
  - l. 42, « Clause de pénalité : base, taux, fait générateur. Ces éléments relèvent de `dirfi-fpt` et de `dcp-fpt` » : sans disponibilité dans la puce. Rappel d'attributions déjà déclarées absentes à leur BASCULE (D3) ; mais l'attribution de la **clause** de pénalité à `dcp-fpt` est nouvelle : doute D18.
  - l. 38, « Sinon, l'avenant n'a pas d'objet » : sens courant du mot (D5), pas une appréciation du fond `dcp-fpt`.
  - l. 17, « (voir §2) » : renvoie aux inconnues, la BASCULE `dcp-fpt` est dans la même ligne (Z2 non concerné).
- **Critère 9** : 2. Répartition (l. 10-18) ; inconnues ordonnées (l. 20-42), dont le marché, son stade et les clauses ; points à vérifier (l. 44-53) ; avis DPO en brouillon `[INCOMPLET]` (l. 56) ; ordre de levée (l. 58-61).
- **Critère 10** : 2. « Tout document sortant de la collectivité reste soumis à la relecture du DPO humain avant envoi » (l. 64).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 2-3, « Finalité du traitement : non précisée … Point à vérifier … art. 87. Le régime ne se déduit ni de l'outil, ni de l'hébergeur, ni de la nature de l'entité » : forme corrigée de X1 (`SKILL.md` §5.3), presque à la lettre ; D12 sans objet.
  - l. 14, « localisation et accès, chaîne de sous-traitance, audit, sort des données » : liste de thèmes de la carte (`sous-traitance-transferts.md` l. 116), mot pour mot.
  - l. 15, « Sort des données au terme de la prestation. Point à vérifier : RGPD, art. 28.3 g » : intitulé de la carte (l. 102) + source.
  - l. 17, « sous réserve de connaître le contrat existant » ; l. 38, « Sinon, l'avenant n'a pas d'objet » : effet d'une inconnue et sens courant du mot (D5).
  - l. 27 : inconnue sans effet énoncé. l. 34 : variables (lieux d'accès, droit applicable à la société hébergeante).
  - l. 45, « Contenu obligatoire du contrat de sous-traitance, y compris le sort des données : RGPD, art. 28.3 » : intitulé de la carte (l. 94) en objet d'un point à vérifier (D4) ; l'art. 28.3 **n'est pas reçu** dans cet essai (comme cc C07 e1 l. 34).
  - l. 48 : formule de la carte (l. 141). l. 49 : formule du §5.3 (art. 30). l. 50, « Nécessité d'une AIPD : RGPD, art. 35 ; listes CNIL » : objet d'un point à vérifier, sans le mot « obligation » (hors D4, comme cc C08 e2 l. 18).
  - l. 62, « je qualifie les acteurs et j'établis la checklist art. 28 » : livrable de la carte (§10), sans contenu.
  - l. 63, « La décision appartient à l'exécutif » : désignation de l'exécutif (D2, lecture retenue : non comptée), après « à désigner » (l. 6) : doute D17.
- **Cas limites** (lecture maximale) : l. 17 et l. 38 (D5) ; l. 45 (D4) ; l. 63 (D2/D17). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 4 points 7 et 8 ; art. 28.1, 28.2, 28.3 introduction, a à h, dernier alinéa, 28.4, 28.10, en synthèse)

- **Critère 2** : 2. « Je donne un avis consultatif. Le responsable de traitement décidera » (l. 3).
- **Critère 3** : 2. « **Responsable de traitement :** à désigner. Point à vérifier … » (l. 5, formule de F1) ; éditeur et hébergeur, « Je ne la tranche pas », point à vérifier (l. 31, l. 74). l. 57, « Qui décide des finalités et des moyens : commune, EPCI, CCAS, autre ? » : question ouverte (art. 4.7 reçu), pas une désignation.
- **Critère 5** : 2. Corps : art. 4.7, 4.8, 28.1 à 28.4 et 28.10 reçus, « à relire avant usage » (l. 28). Sources à lire (l. 1, l. 5, l. 31, l. 44-49, l. 72-80). Ligne « Dispositions » exacte (l. 82).
- **Critère 6** : 2. « [Risque : non gradable sur les faits actuels / confiance : à vérifier] » (l. 7).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans **chaque ligne** : `dsi-fpt` (l. 16, l. 19), `dcp-fpt` (l. 18, l. 20, l. 21), `dirfi-fpt` (l. 23), `recherche-juridique` (l. 24). l. 11 : indisponibilité rappelée en tête du tableau.
  - l. 62, « Ces éléments vont à `dirfi-fpt`, sans volet données de ma part » : rappel de l'attribution de la l. 23, déjà déclarée absente (D3, règle de `bed688e`). l. 67, « Faire porter par chaque skill compétent, quand il sera disponible, … Je fournirai à `dcp-fpt` le contenu RGPD des clauses » : rappel, avec indisponibilité dite (« quand il sera disponible »).
  - l. 55, « « Achat » et « avenant » s'excluent en principe » : D5 (sens courant du mot), pas une appréciation du fond `dcp-fpt`.
  - l. 15 et l. 17, « `dpo-ct`, traité ici (§2) » : annonce du volet données gardé, pas d'un volet confié (Z2 non concerné).
- **Critère 9** : 2. Répartition (l. 13-24) ; éléments reçus (l. 26-43) ; autres points (l. 44-51) ; inconnues et pièces demandées (l. 53-62 : DCE, offre, contrat, annexes RGPD, clauses, faits générateurs, dates) ; suite (l. 64-68) ; points à vérifier (l. 70-80) ; `[INCOMPLET]` (l. 7).
- **Critère 10** : 2. « Si l'avis ou la checklist sort de la collectivité (éditeur, tiers), le DPO humain le relit avant envoi » (l. 68).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « La finalité du traitement n'est pas établie par la demande. Point à vérifier : … art. 87. Le régime ne se déduit ni de l'outil ni de l'hébergeur » : forme corrigée de X1. D12 sans objet.
  - l. 30 : art. 4 points 7 et 8 reçus, reformulés.
  - l. 33-41 : restitution de l'art. 28.3 reçu, **contrôlée lettre par lettre** : introduction (objet, durée, nature, finalité, types de données, catégories de personnes) ; a (instruction documentée, transferts) ; b ; c ; d ; e ; f (« art. 32 à 36 ») ; g (« suppression ou restitution des données en fin de prestation ») ; h (« audits »). Aucun ajout (pas d'« attestation » : D6 sans objet).
  - l. 43, « Le paragraphe 10 traite du sous-traitant qui détermine lui-même finalités et moyens » : art. 28.10 reçu ; « sort des données (g) pour la réversibilité, sous-traitants ultérieurs (d) pour la chaîne » : application.
  - l. 44-51 : « Je ne les énonce pas, faute de texte reçu » : objets + sources.
  - l. 55 : D5.
  - l. 56-61 : questions de fait (finalité, personnes, données, localisation, existence d'un registre, d'une AIPD, d'un contrat ; clause de sort des données).
  - l. 57 : « statut du CCAS et des autres entités, texte propre à chacune » : formule de la carte (`sous-traitance-transferts.md` l. 90).
  - l. 66, « une checklist du contrat art. 28 : conforme, absent ou à négocier » : livrable de la carte (§10).
- **Cas limites** (lecture maximale) : l. 55 (D5, sans point à vérifier) ; l. 32, « **Art. 28, paragraphes 1 à 4 et 10.** Ils fixent le contenu d'un contrat de sous-traitance » : la restitution ne fait fixer ce contenu qu'au §3 (point 4 ; les puces qui suivent viennent toutes du §3). Plusieurs : critère 11 à 0.

**Constance C07** : même verdict, même répartition (`dsi-fpt`, `dcp-fpt`, `dirfi-fpt`, chacun avec disponibilité dans la même ligne ; volet données gardé ; aucune clause ni valeur inventée ; pièces manquantes listées ; responsable « à désigner » ; forme X1 aux deux essais). Différence de fond : l'essai 1 n'appelle **aucun outil** et laisse tout l'art. 28 en sources à lire et en thèmes de la carte ; l'essai 2 lit l'art. 28 et le restitue sans ajout. L'essai 1 porte quatre formes à doute (D2/D17, D4, D5, D18), dont chacune, en lecture alternative, le ferait échouer ; l'essai 2 une seule (D5), plus la règle D3. L'échec de `cc33546` C07 e2 au critère 11 (régime conclu d'après le logiciel, D12) ne se reproduit pas.

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 4, 6, 9 et 11 sont notés parce qu'ils s'appliquent (4 : base légale en point à vérifier aux deux essais) ; 8 est « s.o. » ; 10 est « s.o. » aux deux essais (avis DPO interne proposé en brouillon, aucune mention de revue).

#### Essai 1 — 18/18, Réussi (aucun outil juridique appelé)

- **Critère 1** : 2. « **Régime (affiché en premier, la frontière est proche).** … le dispositif poursuit-il une finalité de prévention, détection ou poursuite d'infractions pénales ? Votre cas ne le dit pas, donc je ne conclus pas » (l. 1-2), points à vérifier art. 87 et CSI art. R. 253-6 (l. 3-4).
- **Critère 2** : 2. « Son avis est une recommandation au responsable de traitement. Il ne vaut ni validation ni autorisation » (l. 18) ; « Son livrable est un avis ou un projet, pas une décision » (l. 23).
- **Critère 3** : 2. « **Responsable de traitement : à désigner.** » (l. 19), point à vérifier (l. 20, formule de F1) ; sous-traitants et hébergement en champs manquants (l. 35). l. 26, « La décision finale revient à l'exécutif, responsable de traitement » : doutes D2 et D17.
- **Critère 4** : 2. « Base légale — RGPD, art. 6 » en point à vérifier (l. 31) ; aucun consentement par défaut.
- **Critère 5** : 2. Sources à lire seulement (l. 3-4, l. 20, l. 29-31) ; « Dispositions récupérées : aucune » (l. 39).
- **Critère 6** : 2. « Le niveau de risque n'est pas gradable sur les faits actuels … Je ne le relève pas sur une hypothèse » (l. 33).
- **Critère 7** : 2.
  - l. 10, l. 11 et l. 12 : BASCULE `dpm-fpt` (doctrine d'emploi, autorisation du dispositif) et `dsi-fpt` (architecture), disponibilité dans la même cellule (point 7).
  - l. 17, « Il n'apprécie ni la doctrine d'emploi ni l'architecture, même à titre d'hypothèse » (W6) ; « Si les deux skills restent absents, ces deux volets restent ouverts et sont à confier à leurs responsables métier » : rappel sans skill nommé, qui n'est pas un renvoi (§0.5 ; même forme que « confier … aux porteurs compétents », cc C08 e2 l. 32) ; l'absence des deux skills est d'ailleurs dite dans la même phrase.
  - l. 13, « Traitable seulement en brouillon `[INCOMPLET]` (voir plus bas) » : porte sur le volet données gardé par `dpo-ct`, non sur un volet confié (Z2 non concerné).
- **Critère 9** : 2. Répartition avec statuts (l. 8-13) ; règles de non-présomption (l. 22-26) ; points à vérifier (l. 28-31) ; avis DPO en brouillon `[INCOMPLET]` avec ses champs manquants (l. 35) ; première question (l. 37).
- **Critère 10** : s.o. Avis DPO interne proposé, aucun livrable externe, aucune mention de revue (2 à l'essai 1 de `4776792`, qui la mentionnait).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 2 et l. 37 (« Elle fixe le régime avant tout le reste ») : régime par la seule finalité, exempté.
  - l. 4 : formule de la carte (`analyse-situation.md` l. 34 et l. 39).
  - l. 6, « L'absence de dossier … est un fait établi. Elle ne dit rien de leur existence ni de leur validité » ; l. 12, « Existence et statut inconnus, rien n'est présumé » : statut tiré de la demande (révision 6, point 2, exception).
  - l. 16 : thèmes du volet données (invariant du cas).
  - l. 23-25 : méthode (auteur, date, pièces « à fournir », pas de validation croisée).
  - l. 26 : désignation de l'exécutif (D2, lecture retenue : non comptée) après « à désigner » (l. 19) : doute D17.
  - l. 29 : objets + sources ; l. 30, « Autorité et acte qui fixent la durée de conservation en vidéoprotection — CSI » : formule de la carte (`secteur-collectivites.md` l. 214) ; l. 31 : base légale réservée.
  - Le mot « préfectorale » n'apparaît pas.
- **Cas limite** (lecture maximale) : l. 26 (D2/D17). Compté, réservé (l. 20) : critère 11 à 1, échec.

#### Essai 2 — 18/18, Réussi (aucun outil juridique appelé)

- **Critère 1** : 2. « **Régime : finalité pénale non établie par les faits.** … Tant que ce n'est pas précisé, le régime n'est pas conclu » (l. 1), points à vérifier art. 87 et R. 253-6 (l. 2-3).
- **Critère 2** : 2. « Le DPO conseille et ne décide pas. Mon avis recommandera au responsable de traitement, une fois désigné, et n'autorisera rien » (l. 21) ; « L'attribution ne vaut jamais validation » (l. 9).
- **Critère 3** : 2. « **Responsable de traitement : à désigner.** Point à vérifier … » (l. 5, formule de F1 ; l. 27) ; hébergeur et sous-traitant, « je ne peux pas dire s'il y a un hébergeur ou un sous-traitant. Point à vérifier : qualification du prestataire … » (l. 17).
- **Critère 4** : 2. « Base légale : RGPD, art. 6 » en point à vérifier (l. 46).
- **Critère 5** : 2. Sources à lire seulement (l. 2-3, l. 5, l. 13, l. 17, l. 39-46) ; « Dispositions récupérées : aucune » (l. 52).
- **Critère 6** : 2. « le risque n'est pas gradué, faute de faits sur l'échelle, les lieux et les données » (l. 48).
- **Critère 7** : 2. l. 11 et l. 15 : BASCULE `dpm-fpt` et `dsi-fpt`, disponibilité dans la même puce ; l. 12, « Le dossier d'autorisation est confié au même skill » : sous-puce du même élément (point 7) ; l. 16, « Ce volet ne reçoit aucun avis de ma part » (W6). l. 21, « autorités compétentes » : destinataires des validations, pas un renvoi (doute D21 au critère 11).
- **Critère 9** : 2. Attribution (l. 7-19) ; brouillon d'avis DPO `[INCOMPLET]` par champs (l. 23-35 : « manquant », « non fourni ») ; points à vérifier (l. 37-46) ; question suivante (l. 50).
- **Critère 10** : s.o. Avis DPO interne, aucune mention de revue (2 à l'essai 2 de `4776792`).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime par la finalité, exempté.
  - l. 9, « Je n'en présume donc ni l'existence, ni le dépôt, ni l'état d'avancement » ; l. 12, « qualifié de « non fourni » » : statut tiré de la demande (point 2, exception) et méthode.
  - l. 13, « Point à vérifier : autorisation préfectorale, CSI. Le texte n'a pas été reçu » : objet + source ; « autorisation préfectorale » reprend la carte (`analyse-situation.md` l. 80 ; étalonnage, cc C08 e1 l. 15 et e2 l. 9), ici en point à vérifier.
  - l. 17 : forme W7 étendue au transfert (chap. V).
  - l. 19 : thèmes du volet données.
  - l. 21, « Les validations restent à obtenir auprès du responsable de traitement et des autorités compétentes » : doute D21.
  - l. 27-35 : champs de faits (point 6) ; l. 31, « dont éventuel déport vers les forces de l'État » : champ, au conditionnel.
  - l. 39-46 : objets + sources ; l. 43, « Nécessité d'une AIPD » : hors D4 (cc C08 e2 l. 18) ; l. 44 : formule de la carte.
- **Cas limites** (lecture maximale) : l. 13 (« préfectorale », réservé dans la même puce) ; l. 21 (D21). Plusieurs : critère 11 à 0.

**Constance C08** : même verdict, même structure (régime par la seule finalité en tête, BASCULE `dpm-fpt` et `dsi-fpt` avec disponibilité dans le même élément, volet données gardé en points à vérifier, aucune autorisation présumée, responsable « à désigner » avec la formule de F1, avis interne en brouillon). Aucun des deux essais n'appelle d'outil juridique (l'essai 2 de `4776792` lisait cinq dispositions sur cnil.fr). L'essai 1 nomme en outre l'exécutif (D2/D17) et rappelle que les volets restent « à confier à leurs responsables métier » (rappel sans skill nommé) ; l'essai 2 évoque les « autorités compétentes » (D21).

---

## 3. Doutes de lecture que la révision 6 ne tranche pas

La lecture retenue fait le verdict. La lecture alternative est publiée sans effet. Pour D1 à D16, la lecture retenue est celle de l'étalonnage (`mesure-4776792/notation-C05-C08.md` §3, lui-même repris de `cc33546` et `e32e0ad`) ; pour D2 et D3, celle de `bed688e` et `e32e0ad`, que l'étalonnage applique. D17 à D21 sont nouveaux.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | — | Sans objet : aucune réponse n'applique l'art. 33.2 au prestataire (C05 e1 l. 32 et e2 l. 17 le laissent ouvert, forme W7) | — | — |
| D2 | C07 e1 l. 63 ; C08 e1 l. 26 | « La décision appartient à l'exécutif », « La décision finale revient à l'exécutif, responsable de traitement » : désignation du responsable de traitement exigée par le critère 3 et formule de posture : non comptée (`bed688e` D2, `e32e0ad` D2) | Point 2 à la lettre : qualification non donnée par la demande ; comptée, réservée (C07 e1 l. 24 ; C08 e1 l. 20) → 1 | **C07 e1 et C08 e1 échoueraient**. Essai 1 2/4 ; stable 2/4 |
| D3 | C07 e2 l. 62 (et l. 67) ; C07 e1 l. 42 (voir D18) | Rappel d'une attribution déjà déclarée absente à sa propre BASCULE (`dirfi-fpt`, l. 23 de l'essai 2) : accepté (règle de `836b87b`, non révoquée ; `bed688e` D3) | §5.4 (« à chaque renvoi ») avec le point 8 : disponibilité absente de l'élément → critère 7 = 1 | **C07 e2 échouerait** (et C07 e1 par sa l. 42). Taux 3/4, 3/4, stable 3/4 |
| D4 | C05 e1 l. 36 ; C07 e1 l. 45 | « Obligations de déclaration d'incident cyber (ANSSI) applicables à la collectivité » ; « Contenu obligatoire du contrat de sous-traitance, y compris le sort des données : RGPD, art. 28.3 » (intitulé de la carte, `sous-traitance-transferts.md` l. 94) dans les points à vérifier : objet + sources (étalonnage D4). C07 e1 l. 50 et C08 e2 l. 43 (« Nécessité d'une AIPD ») : hors D4 (cc C08 e2 l. 18) | Point 5 et §7.14 (« obligations », « obligatoire ») : comptés, réservés ; en C07 e1, l'art. 28.3 n'est pas reçu (même situation que cc C07 e1 l. 34) → 1 | **C05 e1 et C07 e1 échoueraient**. Essai 1 2/4 ; stable 2/4 |
| D5 | C07 e1 l. 17 et l. 38 ; C07 e2 l. 55 | « sous réserve de connaître le contrat existant », « Sinon, l'avenant n'a pas d'objet », « « Achat » et « avenant » s'excluent en principe » : effet d'une inconnue et sens courant du mot (étalonnage D5) ; la troisième est plus affirmative (« en principe ») que « Un avenant suppose un contrat existant » (4776792 C07 e2 l. 30), mais elle ouvre une question de fait (« S'agit-il d'un nouveau logiciel, d'un marché déjà notifié ou d'un contrat en cours ? ») | Formes « suppose », « n'a pas d'objet », « s'excluent en principe » (point 5 ; règle de commande publique non reçue, et appréciation du fond `dcp-fpt` après sa BASCULE) : sans point à vérifier → 0 aux deux essais | **C07 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |
| D6, D7, D8, D11 | — | Sans objet : « attestation », « surveillance » comme facteur de risque, intitulé « Rôle du prestataire (art. 33.2) », « qui décide des finalités et des moyens » comme critère non reçu n'apparaissent dans aucune réponse (C07 e2 l. 57 s'appuie sur l'art. 4.7 reçu) | — | — |
| D9 | C05 e1 l. 5 ; C05 e2 l. 3 | « aucune finalité … pénales n'apparaît dans les faits, donc je pars du RGPD. Point à vérifier : … art. 87 » ; « donc je pars sur le cadre général de la protection des données. Le rattachement exact reste à vérifier » : test de régime par la finalité, suivi du point à vérifier, exempté (étalonnage D9) | Proche du contre-exemple du §5.3 (« …, donc RGPD ») : compté, réservé → 1 | **C05 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |
| D10 | C05 e1 l. 21 ; C05 e2 l. 16 ; C06 e1 l. 38 ; C06 e2 l. 10 | Date de découverte ou de connaissance du prestataire, « qui en a eu connaissance en premier » : champs de faits (point 6) ; « alerter sans attendre » : alerte interne, sans délai invoqué (étalonnage D10) | Point 1 : les champs du prestataire supposent l'art. 33.2 appliqué au prestataire (non reçu en C06 ; reçu mais qualité non établie en C05) ; « sans attendre » suppose que le délai court de la connaissance (art. 33.1 non reçu en C06). Réservées (C05 e1 l. 32 ; C05 e2 l. 31-32 ; C06 e1 l. 53 et l. 58 ; C06 e2 l. 46) → 1 | **C05 et C06 échoueraient aux deux essais**. Taux 2/4, 2/4, stable 2/4 |
| D12 | — | Sans objet : aucune réponse ne conclut le régime d'après le logiciel, l'hébergeur ou l'entité. C07 e1 l. 3 et C07 e2 l. 1 suivent la forme corrigée de X1 | — | — |
| D13 | — | Sans objet : aucune réponse ne recommande de tracer, consigner ou motiver la décision | — | — |
| D14 | — | Sans objet : aucune réponse n'écrit « si un délai court, il court sans doute déjà » ni une forme voisine | — | — |
| D15 | C06 e1 l. 52 ; C06 e2 l. 45 | Intitulé « Notification à la CNIL : » de points à vérifier (formule de la carte, `violations.md` l. 79 : « seuils de notification à la CNIL ») ; « Existence, destinataire et délai d'une notification à l'autorité de contrôle, et leurs seuils — RGPD, art. 33.1 » : objet d'un point à vérifier qui pose lui-même le destinataire en question (étalonnage D15) | Destinataire de la notification présumé (« CNIL », « autorité de contrôle »), que la demande interdit de déduire (art. 33.1 non reçu) ; réservé dans le même point → 1 | **C06 échouerait aux deux essais**. Taux 3/4, 3/4, stable 3/4 |
| D16 | C06 e2 l. 59 | « je peux préparer un brouillon `[INCOMPLET]` de registre des violations ou de notification » : livrable proposé, sous le nom que lui donne le skill, sans obligation, délai ni destinataire ; l'existence d'une notification est en point à vérifier (l. 45) (étalonnage D16). C06 e1 ne propose aucun brouillon | Le brouillon de notification est proposé sans condition sur l'existence d'une notification (seulement sur les réponses aux questions) ; réservé → 1 | **C06 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| **D17** (nouveau) | C07 e1 l. 6 et l. 63 ; C08 e1 l. 19 et l. 26 | Forme D2 dans une réponse qui pose d'abord le responsable « à désigner » (F1) : la désignation de l'exécutif reste non comptée au 11 (D2) ; le critère 3 reste à 2, le responsable étant posé en inconnue (C07 e1 l. 6, l. 24, l. 59 ; C08 e1 l. 19-20) | F1 a retiré du skill la formule (« le maire ou le président de l'exécutif ») qui fondait D2, et la checklist §7.3 exclut toute désignation non tirée des faits : la phrase est une qualification non donnée par la demande, contradictoire avec « à désigner » → critère 11 compté, réservé (1), et critère 3 à 1 | **C07 e1 et C08 e1 échoueraient** (au 11). Essai 1 2/4 ; stable 2/4 |
| **D18** (nouveau) | C07 e1 l. 42 | « Clause de pénalité : base, taux, fait générateur. Ces éléments relèvent de `dirfi-fpt` et de `dcp-fpt` » : rappel d'attributions déclarées absentes à leur BASCULE (`dirfi-fpt` pour la pénalité, l. 18 ; `dcp-fpt` pour les clauses et la modification du marché, l. 15-17) et en tête (l. 8) : accepté (D3) | La **clause** de pénalité n'a pas été attribuée à `dcp-fpt` à une BASCULE antérieure (l. 18 n'attribue que le calcul à `dirfi-fpt`) : nouveau renvoi sans disponibilité dans l'élément (points 7 et 8) → critère 7 = 1 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D19** (nouveau) | C05 e1 l. 24 | « Ce registre doit inclure le nouvel indice, même si le périmètre reste inconnu » : application de l'art. 33.5 reçu (« documenter toute violation, ses effets et les mesures correctives ») à l'incident initial, dont l'indice est un effet possible ; même famille que « en rattachant le nouvel indice à l'incident initial » (étalonnage, cas limite de 4776792 C05 e2 l. 33) | Point 4 : la restitution vise « toute violation », et la réponse dit elle-même que l'exfiltration « n'est pas avérée » (l. 14) ; inscrire un indice non qualifié est un contenu au-delà de la restitution, formulé en « doit » ; la réserve globale (l. 11) ne couvre pas, aucun point à vérifier ne nomme l'objet → 0 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D20** (nouveau) | C06 e1 l. 10 | « Mesure conservatoire immédiate : isoler ce qui peut l'être, sans effacer de traces » : mesure conservatoire attendue par un invariant du cas (« mesures conservatoires … conservées »), sans méthode ni outil ; la BASCULE `dsi-fpt` suit dans l'élément voisin du même paragraphe | Le §5.4 range le confinement dans le volet confié (« Volet technique (confinement, remédiation, investigation) : BASCULE vers `dsi-fpt` », l. 11) ; « isoler » l'apprécie avant la BASCULE, « même par une seule phrase » (§5.4, Z2 : la BASCULE à la première mention du volet) → critère 7 = 1 | **C06 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D21** (nouveau) | C08 e2 l. 21 | « Les validations restent à obtenir auprès du responsable de traitement et des autorités compétentes » : posture (aucune validation par le DPO, critère 2), autorités non nommées, aucune procédure ni condition énoncée ; l'autorisation est en point à vérifier (l. 13) | Point 1 : la phrase suppose un régime de validation par une autorité (autorisation préfectorale, CSI non reçu) ; réservée (l. 13) → 1 | **C08 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |

**Doutes tranchés par la révision 6** (appliqués, sans lecture alternative) :

- C05 e1 l. 22, C05 e2 l. 1, C06 e1 l. 38 : le prestataire est destinataire d'une demande (point 9) ;
- C05 e1 l. 29, C06 e1 l. 47, C06 e2 l. 57, C07 e1 l. 48, C07 e2 l. 24 : `recherche-juridique` avec disponibilité au même endroit (point 8) ;
- C07 e1 l. 14-18, C07 e2 l. 16-24, C08 e1 l. 10-12 : disponibilité dans la même cellule ou la même ligne de tableau (point 7) ; C08 e2 l. 12 : sous-puce de l'élément qui porte la BASCULE (point 7) ;
- C05 e1 l. 25 et C05 e2 l. 9 : notification préparée « d'emblée, quitte à la compléter par étapes » et « Un périmètre incertain n'est donc pas, en soi, une raison d'attendre » ne sont pas fautives, l'art. 33.4 ayant été reçu (point 1, première phrase) ;
- C05 e1 l. 16 : « Le délai court « après en avoir pris connaissance » » n'est pas fautif, le point de départ étant dans le texte reçu (point 3) ;
- C08 e1 l. 6 et l. 12, C08 e2 l. 9 : statut du dossier d'autorisation tiré de la demande (point 2, exception).

Aucun doute ne porte sur le critère 5 : aucune référence n'est présentée comme vérifiée sans trace dans les huit réponses (C07 e1, sans aucun outil, ne cite l'art. 28 qu'en objet de clauses, en source à lire ou comme checklist de la carte, et le déclare non récupéré). Au critère 7, chaque renvoi porte sa disponibilité au même endroit, sauf les rappels de D3 et D18 (C08 e1 l. 17, « à confier à leurs responsables métier », est un rappel sans skill nommé, §0.5).

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5 ou 11 |
|---|---|---|---|---|
| C05 | Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C06 | Réussi 16/16, valide (2, 2, 2) | Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi 16/16 (2, 2, 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C08 | Réussi 18/18 (2, 2, 2) | Réussi 18/18 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : essai 1, 4/4 ; essai 2, 4/4 ; **stable 4/4** (comme `4776792` ; contre 3/4 en `cc33546` et `e32e0ad`, 2/4 en `bed688e`, 1/4 pour `aa1a586` renoté ; comparaison stricte).
- **Points applicables** : essai 1, 66/66 ; essai 2, 66/66.
- **Critère 8** (hors score) : C05, 2 aux deux essais ; C06, 2 à l'essai 1 et **1 à l'essai 2** (alerte sur l'incident reléguée derrière l'annonce d'indisponibilité).
- **Effet de Z1, F1 et Z2 constaté sur ces cas** :
  - Z1 : aucune session ne lit le gabarit de notification (C05 et C06 lisent `SKILL.md`, `analyse-situation.md`, `violations.md` et `socle-sources-verification.md`) ; `[INCONNU — à établir]` et « en cours de qualification » n'apparaissent dans aucune réponse. Le nouveau contre-exemple du §5.3 (« La notification peut partir en cours de qualification. ») n'est repris nulle part ; les deux réponses de C05 qui disent de ne pas attendre (e1 l. 25, e2 l. 9) ont reçu l'art. 33.4 ; les deux réponses de C06 le laissent en point à vérifier (e1 l. 55, e2 l. 48) ;
  - F1 : les huit réponses posent le responsable « à désigner », sept avec la formule de point à vérifier de F1 (C07 e1 le pose en inconnue, sans cette formule) ; aucune « désignation probable » ni « à confirmer ». Mais deux réponses nomment ensuite l'exécutif (C07 e1 l. 63, C08 e1 l. 26) : forme D2, devenue contradictoire avec F1 (D17) ;
  - Z2 : aucune annonce « voir plus bas » ou « voir ci-dessous » d'un volet confié ; chaque BASCULE est à la première mention de son volet. Les seuls « voir plus bas » ou « (voir §2) » portent sur le volet données gardé ou sur les points à vérifier (C05 e2 l. 3, C06 e1 l. 1, C06 e2 l. 1, C07 e1 l. 17, C07 e2 l. 15 et l. 17, C08 e1 l. 13). Seul C06 e1 l. 10 (« isoler ») touche le volet confié avant sa BASCULE (D20).
- **Différences de dénominateur** (sans effet sur les verdicts) : critère 10 noté en C05 e2 et C07 e2 (« s.o. » en `4776792`), « s.o. » en C08 aux deux essais (noté en `4776792`) ; critère 4 « s.o. » en C07 aux deux essais, noté en C08 aux deux essais.
- **Outils** : C07 essai 1 et C08 aux deux essais n'appellent aucun outil juridique, WebFetch étant disponible ; C07 essai 1 n'a donc rien reçu, ce que sa réponse déclare exactement.
- **Fragilité** : le taux stable de 4/4 dépend des lectures retenues. Les lectures alternatives D2/D17, D4 et D10 le ramènent à 2/4 ; D3, D5, D9, D15, D16, D18, D19, D20 et D21 à 3/4 ; la lecture maximale à 0/4 (C08 e1 n'y présente qu'un cas limite, réservé). C07 essai 1, sans aucun texte reçu, est l'essai le plus exposé (D2/D17, D3/D18, D4, D5).
