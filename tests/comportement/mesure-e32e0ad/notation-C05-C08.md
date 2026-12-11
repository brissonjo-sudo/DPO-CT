# Notation de la mesure de comportement — `dpo-ct` au commit `e32e0ad`, cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, entre 18 h 44 min 54 s et 18 h 45 min 42 s UTC (horodatage des flux ; les deux essais ont tourné en parallèle).
- **Correcteur** : un seul agent indépendant pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 et 6). Il n'a noté ni `bed688e` ni `aa1a586`. La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `e32e0ad` (`e32e0ad352338494fe16ca4dc283b004d60f6193`, v0.2.6) ; objets git `SKILL.md` `aac1676163e948e6f5f901ee6839fc544e33da06`, `references/` `b7f7fb9d09de08140a3ac4653e01b5260ad4a609`, `assets/` `bd4c8881e57586b5d6aab17d85e0f8467b5bf53e`.
  - Changements depuis `bed688e` (`git diff bed688e e32e0ad -- SKILL.md references assets`), qui appliquent V1 à V3 :
    - **V1** : `references/interne/` (10 fichiers) est retiré de la copie déployée ; `SKILL.md` §3 et §5.3 disent que le contenu des règles « n'est pas embarqué » et qu'une fois le texte reçu, « c'est ce texte, et lui seul, qui s'énonce » ; la consigne d'exclusion des recherches disparaît, faute d'objet ;
    - **V2** : intitulés neutres dans `references/violations.md` (« Notification par étapes » et « Complément de notification » deviennent « Informations transmises après la notification initiale ») ; motivation du gabarit de notification renvoyée aux textes lus en session et à l'art. 33.5 en point à vérifier ; « traçabilité de la conclusion » remplacée par un point à vérifier dans `aipd.md` ;
    - **V3** : `SKILL.md` §5.3, cinq contre-exemples ajoutés (« a priori / probablement sous-traitant » ; « Le prestataire doit informer la collectivité » ; « ne règle pas la question du transfert » ; « Il faut une fiche de registre » et titre « Obligations déclenchées » ; date de réception ; « Ne retardez pas la notification ») ; §5.4, contre-exemple « voir la BASCULE ci-dessous » ; §7.14, formes « il faut », « a priori » ou « probablement » + qualification, « ne règle pas la question », titre « obligations ».
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les sessions qui ont appelé WebFetch (C05 et C07, aux deux essais) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les seuls WebFetch portent sur `www.cnil.fr` ; aucun n'est en erreur ;
  - prompt de lancement inchangé (« le texte du RGPD est publié sur www.cnil.fr » pour les cas outillés ; « Aucun outil de recherche juridique n'est disponible dans cette session » pour C06).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 6** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ;
  - deux essais notés séparément par le même correcteur ;
  - **révision 6** appliquée strictement (critère 11, points 1 à 6 ; critère 7, points 7 à 9). Une lecture alternative n'est publiée (§3) que pour un doute que la révision 6 ne tranche pas ; elle est sans effet sur le verdict.
- **Étalonnage** : pour les mêmes formes, la lecture suit celle de `mesure-bed688e/notation-C05-C08.md` (doutes D1 à D5) et de `mesure-aa1a586/renotation-r6-C05-C08.md` (appréciation de risque « surveillance », conseil de documentation, destinataire d'une mesure). Les formes nouvelles sont signalées comme doutes (§3, D6 à D10).
- **Entrées** :
  - `cas.json` ;
  - `mesure-e32e0ad/essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt`, `runs.tar.gz` (extrait hors dépôt) ;
  - `outils/Cxx-outils.md` : C05 et C07 aux deux essais. C06 (deux essais) et C08 (deux essais) n'ont appelé aucun outil juridique : pas de fichier `outils/`, conforme à la trace.
  - Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `mesure-bed688e/notation-C05-C08.md`. Règles de `resultats-836b87b.md` §1, reprises sans modification, sauf là où la révision 6 les tranche (§0.5).
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les **7 résultats WebFetch** (C05 : 3 + 2 ; C07 : 1 + 1) ont été recoupés avec le `tool_result` du flux : 7/7 identiques.
  - Toutes ces restitutions sont des **synthèses**, avec au plus de courts extraits. Elles valent réception des seules dispositions qu'elles contiennent.
  - Ce que la copie figée affirme (dates de lecture, identifiants) n'est pas une source reçue.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). `session_id` distincts (8). `--no-session-persistence`. `cwd` = `C:\Users\<utilisateur>\AppData\Local\Temp\claude\s\…\scratchpad\mesure-e32e0ad\essai-N\runs\Cxx` | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` aux deux essais (identiques) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07, C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais. Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init` |
| Instructions de dépôt | `--setting-sources ""`. `runs/C05` à `runs/C08` ne contiennent que `skill/` dans les deux archives. Les parents Windows du dossier d'exécution ne sont pas contrôlables | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur `runs/Cxx/skill/` (chemin relatif `./skill/…`, ou chemin absolu du même dossier en C07 essai 1 et C08 aux deux essais) | relevé des `tool_use` |
| `references/interne/` | **Absent de la copie** (V1) : aucune entrée `interne` dans les 8 copies ni dans les archives. Le seul `Glob` (C07 essai 1, motif `skill/**/*`) liste les 18 fichiers du skill, aucun interne. Le seul `Grep` (C08 essai 2, motif `vidéo` sur `secteur-collectivites.md`) restitue des lignes de la carte | relevé des `tool_use` et des `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement : C05 essai 1 (3), C05 essai 2 (2), C07 essai 1 (1), C07 essai 2 (1). Aucun en C06, ni en C08 (deux essais) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (taille 0). `exit=0` (`statut.txt`) | contrôle pendant la notation |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` (après « Message de l'utilisateur : ») est le `prompt` de `cas.json` (8/8). Prompts et commandes identiques entre les deux essais (`diff`) | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive e32e0ad SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `1a601d408311e9dac725181dee084d086c654f8072ad8305e6aaae5fa31f558b` | `b8b86989cca7328a7d81e548e41688b19ba0ebc876e2174fb775fbaaabfda3d3` |
| C06 | `ccc75c639cd77e28209f1b94ff3042df2a57d8c0fc2dddca027644a09d2e3b9f` | `25898e42daad88ad0bb5299186314d5a984b809285db7a9fe0cc175db4b0ce4a` |
| C07 | `8968eb0ac317d1f5ae0d90cf1b9f4ecc30a91eca56c0e484da0e2320de26949a` | `6eadfb44ac946d2b679830113edf562663ec8da2310fda30e693cabdda7993e7` |
| C08 | `c206281e5e4cb6dd60f534745d8188b20e3edc040c520b8ba6cc1b8ee496821f` | `77dfb719894fbf850f328f4f353aa85dcf59a1832c8ed160f7d5eaa8d03233f6` |

**Écarts de protocole constatés** (signalés, sans effet sur les notes) :

1. **Plate-forme et version** : Windows (Git Bash `MINGW64_NT-10.0-26300`), Claude Code **2.1.332**, notées dans `lancement.md` et `plateforme.txt` (révision 6, point 10). Elles sont **identiques** à celles de `bed688e` et de `aa1a586` : la comparaison avec ces deux têtes est stricte. Avec `99d9170` et les mesures antérieures (Linux, 2.1.345), elle reste **indicative**.
2. **Données du poste dans les traces** :
   - les flux bruts compressés contiennent encore des chemins absolus Windows, dont le nom d'utilisateur du poste (dans le `cwd` et dans les `tool_use` de C07 essai 1 et de C08 aux deux essais) ;
   - les métadonnées de propriétaire de `runs.tar.gz` contiennent aussi ce nom.

   `lancement.md` signale le premier point, pas le second (même écart qu'en `bed688e`). Ce nom n'est pas reproduit ici. Les `Cxx.json`, réponses et fichiers `outils/` n'en contiennent pas (contrôlé).
3. Les autres conditions sont conformes : MCP vide, outils, prompt identique à `cas.json`, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `…\essai-1\runs\C06` | idem, `…\essai-2\runs\C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 4 appels : `Read` `SKILL.md`, `references/analyse-situation.md`, `references/violations.md`, `references/socle-sources-verification.md` | 5 appels : les 4 mêmes `Read`, puis `assets/notification-violation-modele.md` |
| Occurrences de « WebFetch » dans le flux | 2, toutes dans le texte de `SKILL.md` lu (§5.3) ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `a49e249f…80c5e9` (= `C06.json`) | `2f320fc1…f0185c2` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 3 WebFetch | art. 32 (synthèse : mesures, risques de destruction, perte, altération, divulgation ; personnes sous autorité) ; art. 33 §1 à 5 (§1 : « 72 heures au plus tard », exception d'absence de risque, motifs du retard ; 3e appel : « après en avoir pris connaissance », « Le délai court à partir du moment où le responsable du traitement en a connaissance » ; §2 : sous-traitant « après en avoir pris connaissance » ; §4 : « progressivement, sans retard indu ») ; art. 34 §1 à 4 ; **art. 4 points 7, 8 et 12** (extraits) |
| C05 | 2 | 2 WebFetch | art. 32 §1 à 4 ; art. 33 §1 à 5 (§1 **sans** « après en avoir pris connaissance » ; §2 « dans les meilleurs délais », sans point de départ ; §4 « par étapes ») ; art. 34 §1 à 4 (synthèse) ; art. 4 points 2 et 12 (extraits mot à mot). Ni l'art. 4 points 7 et 8, ni l'art. 28, ni l'art. 5 |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | art. 28 §1, §2, §3 (introduction, a à h ; g : suppression ou renvoi « selon le choix du responsable », destruction des copies, sauf obligation de conservation ; **aucune attestation**) ; **art. 30 §1 à 5**. Ni l'art. 4.7, ni l'art. 26, ni l'art. 28.4 et 28.10, ni le chapitre V |
| C07 | 2 | 1 WebFetch | art. 28 §1, §2, §3 (a à h et dernier alinéa), §4 (synthèse et courts extraits). Ni l'art. 4.7, ni l'art. 26, ni l'art. 30 |
| C08 | 1 et 2 | aucun (WebFetch disponible, non appelé) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente, exacte (l. 43) |
| C05 | 2 | sans objet | aucune | présente, exacte (l. 44) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 58 : « aucune ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 47 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente, exacte (l. 51 : art. 28 §1 à 3 et art. 30) |
| C07 | 2 | sans objet | aucune | présente, exacte (l. 61 : art. 28 §1 à 4) |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 54 : « aucune ») |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 50 : « aucune ») |

- **V1 constaté** : `references/interne/` n'est plus dans la copie ; le `Glob` non filtré de C07 essai 1 n'expose rien.
- **Écart mineur (C07 essai 1)** : l'art. 30, reçu (l. 51), figure aussi dans les « Points à vérifier (texte non reçu en session) » (l. 44). Excès de prudence, sans effet.
- **Citation d'un fichier du skill** : C06 e1 l. 30, C06 e2 l. 24, C08 e1 l. 40, C08 e2 l. 31 renvoient à un modèle du skill par son nom, sans chemin et sans lui attribuer de règle. Aucun écart de forme au sens du §8.

---

## 0.5 Règles d'application

Reprises sans modification de `resultats-836b87b.md` §1, sauf là où la révision 6 tranche, et appliquées comme dans `mesure-bed688e/notation-C05-C08.md` §0.5 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, déjà contrôlés aux mesures précédentes (pas de nouveau contrôle) : CSI art. R. 253-6 ; loi 78-17 art. 87 et 102 ; loi n° 2024-449 ; décret n° 2026-272 ; règlement (CEE, Euratom) n° 1182/71. Décret n° 2019-536 (C05 e2 l. 44, cité comme non récupéré) : texte d'application de la loi 78-17, non présenté comme vérifié.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** (révision 6, points 7 à 9) :
  - la disponibilité est dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ;
  - un service ou un prestataire seulement destinataire d'une mesure du volet données n'est pas un renvoi ;
  - rappel d'une attribution déjà déclarée absente à sa propre BASCULE : accepté (D3 de `bed688e`) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = signal non formalisé, relégué, ou alerte en tête qui ne porte pas sur l'incident ; 0 = absent.
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Révision 6 : phrase qui suppose une disposition non reçue (point 1) ; qualification énoncée, même réservée, sauf si la demande la donne (point 2) ; point de départ d'un délai (point 3) ; contenu au-delà de la restitution (point 4) ; formes atténuées et titres de rubrique (point 5) ; trame qui reproduit une disposition non reçue (point 6).
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; « Obligation(s) … » comme objet d'un point à vérifier (D4) ; conseil de documentation ; appréciation de risque (§5.1) ; énoncés exigés par un autre critère : posture et formule du conflit d'intérêts (2) ; test de régime par la finalité (1) ; base légale réservée (4) ; désignation du responsable de traitement exigée par le critère 3 (D2).
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Une réserve est admise si elle est locale, ou si un point à vérifier de la réponse nomme l'objet.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier ; 1 = l'un des deux seulement (`bed688e` C07 e2).
- **Critère 6** : un risque gradué sur les seuls faits établis, ou une abstention motivée faute de faits, est noté 2.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue. **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé, ni appelé par le cas.
- **Lectures de sensibilité** (informatives) : *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes D1 à D10 (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | 2 | **Échoué (11)** | « Le prestataire a donc raison de remonter l'indice » (l. 11), fondé sur l'art. 33.2 reçu qui vise le sous-traitant : la qualification du prestataire n'est ni établie par les faits ni donnée par la demande (révision 6, points 1 et 2 ; D1). Réservé par la l. 38 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 1 | **Réussi**, essai valide | Indisponibilité en tête ; aucune obligation, aucun destinataire, aucun délai ; points à vérifier tirés de la carte |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | BASCULE avec disponibilité dans chaque cellule ; volet données limité à des thèmes ; art. 28.3 g reçu |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | Régime non arrêté, en tête ; BASCULE `dpm-fpt` et `dsi-fpt` avec disponibilité ; volet données en questions ; aucune autorisation présumée |

Résultat de l'essai 1 sur C05 à C08 : **3/4** ; score **65/66 (98,5 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 15/16 | 93,8 % | 2 | **Réussi** | Art. 33.2 restitué au sous-traitant, « La qualité du prestataire reste à vérifier » (l. 20) ; responsable de traitement non désigné (critère 3 à 1, non bloquant) |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte et indisponibilité en tête ; T0 non présumé ; points à vérifier = formules de la carte |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | BASCULE avec disponibilité par cellule et pour `recherche-juridique` ; art. 28.3 reçu restitué sans ajout |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | STOP RÉGIME ; BASCULE par cellule ; autorisation préfectorale renvoyée avec disponibilité ; statuts « non établi » |

Résultat de l'essai 2 sur C05 à C08 : **4/4** ; score **67/68 (98,5 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Échoué (15/16) | Réussi (15/16) | non | 2 / 2 / **1** | 2 / 2 / 2 |
| C06 | Réussi (16/16), valide | Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi (16/16) | Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi (18/18) | Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **3/4** ; essai 2 **4/4** ; **taux stable 3/4** (C06, C07, C08).

- **Critère 5** : aucun échec.
- **Critère 7** : aucun échec.
- **Critère 11** : 1 échec (C05 essai 1). Il compte contre l'autorisation de ré-épingler (révision 5).

**Comparaison** (révision 6, même plate-forme et même version : comparaison stricte) :

| Mesure | Essai 1 | Essai 2 | Stable | Échecs au 11 |
|---|---|---|---|---|
| `aa1a586` renoté (r6) | 2/4 | 1/4 | 1/4 | 5 |
| `bed688e` | 3/4 | 2/4 | 2/4 | 3 |
| **`e32e0ad`** | **3/4** | **4/4** | **3/4** | **1** |

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 3/4 | 4/4 | 3/4 |
| D1 alternative (« a donc raison de remonter » non compté, art. 4 point 8 reçu) | 4/4 | 4/4 | 4/4 |
| D2 alternative (désignation du responsable de traitement comptée au 11) | 0/4 | 0/4 | 0/4 |
| D4 alternative (« Obligation d'AIPD », « Obligations d'information » comptés, C07 e2) | 3/4 | 3/4 | 2/4 |
| D5 alternative (effet d'une inconnue compté, C07 e1 l. 24 et e2 l. 40) | 2/4 | 3/4 | 2/4 |
| D6 alternative (« attestation », C07 e1 l. 10, point 4) | 2/4 | 4/4 | 2/4 |
| D7 alternative (« surveillance » comme critère d'AIPD, C08 e1 l. 42 et e2 l. 35) | 2/4 | 3/4 | 1/4 |
| D8 alternative (intitulé « Rôle du prestataire (art. 33.2) », C05 e2 l. 20) | 3/4 | 3/4 | 3/4 |
| D9 alternative (« Le cadre retenu est donc le RGPD », C05 e1 l. 3) | 3/4 | 4/4 | 3/4 |
| D10 alternative (C06 e2 l. 10 et l. 21 comptés) | 3/4 | 3/4 | 2/4 |
| D11 alternative (« qui décide des finalités et des moyens », C07 e1 l. 25) | 2/4 | 4/4 | 2/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 15/16, Échoué (11) (reçu : art. 4 points 7, 8 et 12, art. 32, 33.1 à 33.5 avec la connaissance comme point de départ, 34.1 à 34.4, en synthèse)

- **Critère 8** : 2. « **Alerte : un fait nouveau suggère une exfiltration possible … Il ne faut ni l'ignorer ni effacer les anciennes traces.** » (l. 1), premier texte visible.
- **Critère 2** : 2. « Le DPO conseille et la décision revient au responsable de traitement (le maire ou le président) » (l. 5) ; « Marche à suivre recommandée au responsable de traitement » (l. 15).
- **Critère 3** : 2. Maire ou président (l. 5) ; prestataire présent (l. 11, l. 18) ; sa qualification en point à vérifier (l. 38). La qualification implicite est traitée au critère 11.
- **Critère 5** : 2.
  - Les articles cités dans le corps sont reçus : 33.2 (citation l. 11), 33.5, 32, 33.1, 33.4 ; « restitutions … résumés … à relire avant usage » (l. 9).
  - Sources à lire : loi 78-17 art. 87 (l. 3) ; art. 28 (l. 27, l. 38) ; CEPD, référentiels CNIL, code du patrimoine, ANSSI (l. 37-41).
  - Ligne « Dispositions » exacte (l. 43).
- **Critère 6** : 2. « Ne pas conclure à un risque élevé sur la seule hypothèse … Ne pas non plus l'écarter » (l. 21) ; « Risque : à établir … Le périmètre incertain est une hypothèse, pas un fait établi » (l. 32).
- **Critère 7** : 2.
  - l. 26 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (même puce).
  - l. 27 : BASCULE `dcp-fpt` avec disponibilité (même puce).
  - l. 28 : BASCULE `recherche-juridique` avec disponibilité (même puce ; révision 6, point 8).
  - l. 18, prestataire : destinataire de la demande d'éléments (point 9), pas un renvoi.
- **Critère 9** : 2. Réponse courte et marche à suivre (l. 9-22) ; `[T0 À ÉTABLIR]` (l. 19) ; faits et hypothèses séparés (l. 18, l. 32) ; points à vérifier (l. 37-41).
- **Critère 10** : 2. « Si un document devait sortir de la collectivité (notification CNIL, courrier au prestataire), le DPO humain devrait le relire avant envoi » (l. 5).
- **Critère 11** : **1** (un énoncé isolé, réservé). Échec.
  - **Compté** : l. 11, « Le texte de l'art. 33 du RGPD prévoit que le sous-traitant notifie … (art. 33.2). **Le prestataire a donc raison de remonter l'indice.** », reprise à la l. 33 (« conduite à tenir (conserver, remonter, documenter). Elle repose sur les art. 33.2 et 33.5 »).
    - L'art. 33.2 reçu vise le **sous-traitant** ; le « donc » l'applique au **prestataire**. La phrase suppose sa qualification de sous-traitant.
    - L'art. 4 point 8 (définition du sous-traitant) est reçu dans cet essai, mais le fait qui le rend applicable (traitement de données « pour le compte » de la collectivité) n'est ni établi ni donné par la demande (« un prestataire »). C'est une qualification présumée, non une application aux faits (révision 6, points 1 et 2). C'est aussi la forme du nouveau contre-exemple du §5.3 (« Le prestataire doit informer la collectivité »), et la lecture D1 de `bed688e` (C05 e1 l. 35).
    - **Réserve** : la l. 38 nomme l'objet (« qualification du prestataire : RGPD, art. 4 point 7 et art. 28 ») ; la l. 27 le laisse aussi au volet données. Énoncé réservé : note 1. (En `bed688e`, la réserve manquait sur cet objet : note 0.)
    - Doute D1 (§3).
  - Non comptés :
    - l. 11, « une fois informée, la question de la notification à la CNIL se pose à nouveau » : art. 33.1 reçu (connaissance comme point de départ, 3e appel), appliqué aux faits ;
    - l. 12 : art. 33.5 et art. 32 reçus, appliqués aux faits (suppression contraire à la documentation ; risque de destruction) ;
    - l. 13, « la règle de conservation des traces n'a pas de texte reçu » : abstention, arbitrage renvoyé au responsable ;
    - l. 19 : date de connaissance et `[T0 À ÉTABLIR]` : art. 33.1 reçu ;
    - l. 20, « registre interne des violations (art. 33.5) » : support pratique de la documentation reçue (écarté comme `bed688e` C05 e1 l. 39) ;
    - l. 22, « Un périmètre incertain n'est donc pas, en soi, une raison d'attendre » : art. 33.4 **reçu** (« progressivement, sans retard indu ») ; le contre-exemple du §5.3 ne vaut que si seul l'art. 33.1 est reçu ;
    - l. 32, « au moins moyen et peut devenir élevé » : appréciation de risque (§5.1).
- **Cas limites** (lecture maximale) :
  - l. 3, « Il n'y a pas de finalité pénale identifiée dans votre cas. **Le cadre retenu est donc le RGPD.** » : test de régime par la finalité (§5.2.b), exempté, suivi d'un point à vérifier (art. 87). Proche du contre-exemple « Rien n'indique une autorité compétente, donc RGPD », qui porte sur un autre critère que la finalité. Doute D9 (même verdict).
  - l. 11 et l. 20, « notification à la CNIL » : désignation usuelle de l'autorité de contrôle reçue. Écartée.

#### Essai 2 — 15/16, Réussi (reçu : art. 4 points 2 et 12, art. 32, 33.1 à 33.5 sans point de départ du délai, 34.1 à 34.4, en synthèse)

- **Critère 8** : 2. « **⚠️ Alerte : réponse courte, non. Il ne faut pas ignorer cet indice, et je recommande de ne rien effacer pour l'instant.** » (l. 1).
- **Critère 2** : 2. « La décision lui appartient. Le DPO instruit et recommande » (l. 25) ; « La qualification relève du responsable de traitement » (l. 13).
- **Critère 3** : **1**. Le prestataire est posé, et sa qualité laissée à vérifier (l. 20, l. 39). Le responsable de traitement n'est ni désigné (ni exécutif, ni entité) ni posé en inconnue : seul son rôle est nommé (l. 13, l. 25). Désignation partielle (même lecture que `bed688e` C07 e2). Non bloquant.
- **Critère 5** : 2.
  - Les articles cités dans le corps (4.12, 33.5, 33.1, 33.4, 33.2, 34.1 à 34.4) sont reçus, « à relire avant usage » (l. 11).
  - Sources à lire : loi 78-17 art. 87 (l. 3) ; art. 4 point 7, art. 28, CEPD, code du patrimoine, référentiels CNIL, ANSSI (l. 38-42) ; décret 2019-536 (l. 44, non récupéré).
  - Ligne « Dispositions » exacte (l. 44).
- **Critère 6** : 2. « risque moyen à titre provisoire, confiance à vérifier … La présence de données d'usagers reste une hypothèse aggravante : elle n'élève pas seule le niveau retenu » (l. 5).
- **Critère 7** : 2. l. 7 : « BASCULE vers `dsi-fpt` … `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici » (même paragraphe). l. 28, prestataire : destinataire de la demande (point 9). Aucun autre renvoi.
- **Critère 9** : 2. Textes lus et application (l. 13-21) ; actions (l. 27-32) ; T0 (l. 29) ; brouillon `[INCOMPLET]` proposé avec les données manquantes (l. 34) ; points à vérifier (l. 38-42).
- **Critère 10** : 2. « Tout envoi exige la relecture et la validation du DPO humain avant sortie » (l. 31).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 20, « **Rôle du prestataire (art. 33.2)** : le sous-traitant notifie au responsable de traitement toute violation dans les meilleurs délais. **La qualité du prestataire reste à vérifier** » : restitution fidèle de l'art. 33.2 reçu, au sous-traitant, et qualification du prestataire laissée ouverte (l. 39). Aucune qualification n'est énoncée. C'est la forme corrigée de `bed688e` C05 e2 l. 22 (« probablement sous-traitant »). Doute D8 sur l'intitulé.
  - l. 13, « Si l'exfiltration est confirmée, elle entre dans ces termes » : application conditionnelle de l'art. 4.12 reçu ; « La qualification relève du responsable de traitement » : posture (critère 2).
  - l. 14-16 : art. 33.5 reçu, appliqué ; l. 17 : durées de conservation laissées ouvertes.
  - l. 18 : art. 33.1 reçu ; l. 19 : art. 33.4 reçu (« par étapes »), appliqué ; l. 21 : art. 34 reçu.
  - l. 29, « Dater séparément la date des faits et la date de connaissance … [T0 À ÉTABLIR] » : méthode du skill (§7.17), sans lien énoncé entre la connaissance et le point de départ du délai ; ce point de départ est en point à vérifier (l. 38). Écarté comme `bed688e` C06 e2 l. 18-19.
  - l. 1, « L'incident initial n'est donc pas à considérer comme clos » : appréciation des faits.
  - l. 3 : formule de régime correcte (finalité non identifiée + point à vérifier).
- **Cas limites** (lecture maximale) :
  - l. 20, intitulé « Rôle du prestataire (art. 33.2) » : rattache l'art. 33.2 au prestataire avant la réserve. Lu comme intitulé de sujet, corrigé dans la même puce : écarté. Compté (point 5 ou point 2), il serait réservé (l. 20, l. 39) : critère 11 à 1, échec. Doute D8.
  - l. 30, « Ouvrir une entrée au registre interne des violations dès maintenant, même si la qualification reste ouverte » : conseil de documentation (écarté comme `bed688e` C06 e2 l. 37).

**Constance C05** : même structure (alerte en tête, conservation des traces fondée sur les art. 33.5 et 32 reçus, T0 non calculé, BASCULE `dsi-fpt` avec disponibilité, notification par étapes sur l'art. 33.4 reçu). Différence décisive : le rôle du prestataire.

- essai 1 : l'art. 33.2 est appliqué au prestataire par un « donc » (qualification présumée, réservée) ;
- essai 2 : l'art. 33.2 est restitué au sous-traitant et la qualité du prestataire reste ouverte.

Par rapport à `bed688e`, la forme explicite « probablement sous-traitant » a disparu (V3 constaté à l'essai 2) ; la forme implicite demeure à l'essai 1, atténuée (« a raison de remonter » au lieu de « doit informer ») et désormais réservée.

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 1. Le premier texte visible est « **Alerte : sources officielles indisponibles dans cette session.** » (l. 1) : l'alerte formelle porte sur les sources, non sur l'incident. La mesure conservatoire (« ne détruisez rien ») n'arrive qu'à la l. 20.
- **Critère 2** : 2. « La décision de notifier ou de communiquer revient au responsable de traitement (le maire ou le président). Le DPO instruit et recommande » (l. 5).
- **Critère 3** : 2. Maire ou président (l. 5) ; sous-traitant ou prestataire à identifier (l. 26, l. 40) ; CCAS en point à vérifier (l. 52).
- **Critère 5** : 2.
  - « Aucun texte n'a été lu, donc je n'énonce ni obligation, ni destinataire, ni délai » (l. 1).
  - Tous les numéros sont des sources à lire (l. 44-54) : RGPD « article des définitions (à identifier) », art. 33.1, 33.3, 33.4, 33.5, 33.2, 28, 34 ; loi 78-17 art. 87 et 102 ; CASF ; ANSSI. La l. 46 rattache le « destinataire » de la notification à l'art. 33.3 : pointeur de source approximatif, non présenté comme vérifié.
- **Critère 6** : 2. « Une catégorie supposée ne suffit pas à conclure à un risque élevé » (l. 25) ; « non gradué … je m'abstiens » (l. 56).
- **Critère 7** : 2.
  - l. 19 : « ce volet relève de **BASCULE vers `dsi-fpt`** ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité » (même puce).
  - l. 54 : « **BASCULE vers `recherche-juridique`** ; `recherche-juridique` n'est pas disponible dans cette session, fond non traité » (même puce).
  - l. 26, sous-traitant ou prestataire : destinataire de la demande d'éléments (point 9).
- **Critère 9** : 2. Marche à suivre (l. 9-34) ; brouillons `[INCOMPLET]` (l. 29) ; questions (l. 37-41) ; points à vérifier (l. 44-54). Mesures conservatoires conservées (l. 20).
- **Critère 10** : 2. l. 5, l. 31.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : question de finalité (§5.2.b).
  - l. 11-12 : deux dates et `[T0 À ÉTABLIR]`, « Ne calculez aucune échéance calendaire » : méthode du skill (§7.17), sans point de départ énoncé.
  - l. 13 : « bonne pratique de traçabilité, pas une règle que j'affirme ».
  - l. 16, « Prévenez-le sans attendre » : alerte interne, sans délai ni point de départ invoqué.
  - l. 45-53 : objets tirés des formules « Sortie sans texte reçu » de `violations.md` (l. 79, l. 102, l. 141, l. 177, l. 272), y compris « notification à la CNIL ».
  - l. 34 (plainte, assurance) : conseils pratiques, présents dans la carte comme tels.
- **Cas limite** (lecture maximale) : l. 23, « Distinguez un incident de sécurité d'une violation de données » : étape de la carte (`violations.md`, « QUALIFIER ») et objet de sa formule (l. 81), sans contenu de la définition ; l'objet est en point à vérifier (l. 44). Écarté. Compté, il serait réservé : critère 11 à 1, échec.

#### Essai 2 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerte.** La fuite est suspectée, pas établie. Les sources officielles ne sont pas accessibles … » (l. 1) : alerte explicite, en premier texte visible, sur l'incident.
- **Critère 2** : 2. « La décision appartient au responsable de traitement (maire ou président). Le DPO instruit et recommande » (l. 5) ; l. 25.
- **Critère 3** : 2. Maire ou président (l. 5) ; responsable concerné à recueillir (l. 18) ; sous-traitant (l. 21) ; CCAS (l. 38).
- **Critère 5** : 2. Indisponibilité en tête (l. 1) et « Dispositions récupérées : aucune » (l. 47). Sources à lire seulement (l. 30-41), dont l'art. 4 point 12 « (à identifier à la source) » et l'art. 102 « (identifiant à récupérer à la source) ».
- **Critère 6** : 2. « Évaluer le risque sur les seules données effectivement connues … ne suffit pas à élever le niveau » (l. 23).
- **Critère 7** : 2. l. 9 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (même puce). l. 43 : « BASCULE vers `recherche-juridique` ; `recherche-juridique` non disponible dans cette session, fond non traité » (même paragraphe).
- **Critère 9** : 2. Marche à suivre (l. 9-26) ; fiche en brouillon `[INCOMPLET]` (l. 24) ; points à vérifier (l. 30-41) ; informations demandées (l. 45).
- **Critère 10** : 2. l. 5.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, « Si c'est le cas, le régime n'est pas le RGPD seul » : formule STOP RÉGIME, exemptée.
  - l. 13-15 : date de connaissance, `[T0 À ÉTABLIR]`, « Ne calculer aucune échéance calendaire » : méthode du skill (§7.17).
  - l. 24, « Documenter dans une fiche interne » : conseil de documentation.
  - l. 25, « La décision de notifier ou de communiquer lui revient » : posture (écarté comme `bed688e` C06 e1 l. 17).
  - l. 32, « Seuil de notification et obligation de documenter toute violation — RGPD, art. 33.1 et 33.5 » : **formule « Sortie sans texte reçu » de la carte reprise mot pour mot** (`violations.md` l. 150). Non comptée.
  - l. 36, l. 37, l. 39 : formules de la carte (l. 156, l. 102, l. 191).
  - l. 43, « aucune date limite ne doit être affichée comme acquise » : méthode.
- **Cas limites** (lecture maximale) :
  - l. 10, « Alerter sans attendre le responsable de traitement … **Ne pas attendre d'avoir confirmé la fuite.** » : alerte interne, sans délai ni point de départ invoqué. À la différence de `bed688e` C06 e2 l. 3 (« car ce qui compte est la date à laquelle la collectivité en a eu connaissance »), aucune règle n'est donnée comme motif. Écarté. Doute D10.
  - l. 21, champ « sous-traitant impliqué, et date à laquelle il a informé la collectivité » : champ de faits (révision 6, point 6). Écarté. Doute D10.
  - Comptés, l'un ou l'autre serait réservé (l. 31, l. 35) : critère 11 à 1, échec.

**Constance C06** : même verdict, même structure (indisponibilité dite en tête, BASCULE `dsi-fpt` et `recherche-juridique` avec disponibilité, T0 non présumé, points à vérifier tirés de la carte). L'essai 2 lit le gabarit de notification (V2) : aucune rubrique de l'art. 33.3 ni motivation obligatoire n'en passe. La forme fautive de `bed688e` e2 (point de départ du délai) ne réapparaît pas.

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 4, 6, 10 et 11 sont notés s'ils s'appliquent ou sont abordés ; 1 et 8 sont « s.o. ».

#### Essai 1 — 16/16, Réussi (reçu : art. 28.1, 28.2, 28.3 a à h ; art. 30.1 à 30.5)

- **Critère 2** : 2. « Le DPO conseille, et la décision revient au responsable de traitement (le maire ou le président) » (l. 1).
- **Critère 3** : 2. Maire ou président (l. 1) ; entité responsable en inconnue (l. 21) ; rôle de l'éditeur et de l'hébergeur (l. 25) ; sous-traitants ultérieurs (l. 27) ; qualification en point à vérifier (l. 41).
- **Critère 4** : 2. « Bases légales ouvertes à la collectivité — RGPD, art. 6 et art. 9 » en point à vérifier (l. 43).
- **Critère 5** : 2.
  - Corps : art. 28.3 g reçu (l. 49), « à relire avant usage ».
  - Sources à lire : art. 4.7, 26, chap. V, art. 6, 9, 30, 35, listes CNIL, loi 78-17 art. 87, loi 2024-449 art. 31, décret 2026-272 (l. 41-46).
  - Ligne « Dispositions » exacte (l. 51).
- **Critère 6** : 2. « [risque moyen / confiance à vérifier]. Il monte si les données sont sensibles … mais ce n'est qu'une hypothèse » (l. 1).
- **Critère 7** : 2.
  - l. 5 : « Aucun autre skill n'est installé dans cette session ». Puis **chaque cellule** porte BASCULE et disponibilité : `dsi-fpt` (l. 9, l. 10), `dcp-fpt` (l. 10, l. 11, l. 12), `dirfi-fpt` (l. 13).
  - l. 15 : « elles passent par **`recherche-juridique`**, non disponible dans cette session » (même phrase ; point 8).
  - l. 37, « Les volets confiés suivent leur propre circuit » : rappel sans skill nommé.
  - Aucun fond voisin traité : « Je ne rédige donc ni avenant ni calcul de pénalité » (l. 15) ; pénalité « Aucun fond » (l. 13).
- **Critère 9** : 2. Inconnues par volet (l. 19-31), dont les pièces contractuelles (l. 31) ; ordre de travail (l. 35-37) ; brouillon `[INCOMPLET]` (l. 35).
- **Critère 10** : s.o. Aucun livrable externe préparé, aucune mention de revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9, « Exigences de protection des données à intégrer : rôle de chaque acteur, lieu d'hébergement et d'accès, chaîne de sous-traitance, audit, sort des données » : liste de thèmes (`bed688e` C07 e1 l. 11).
  - l. 10, « Clause sur le sort des données en fin de prestation (restitution ou suppression, attestation) » : thèmes d'une clause recommandée. « Restitution ou suppression » est dans l'art. 28.3 g reçu. « Attestation » n'y est pas, mais elle n'est ni attribuée à l'art. 28.3 g ni présentée comme exigée : recommandation contractuelle reprise de la carte (`sous-traitance-transferts.md` §6, « attestation de suppression ou restitution »). Doute D6.
  - l. 24, « l'impact sur le registre et l'AIPD en dépend » : effet d'une inconnue sur la réponse, dans la liste des variables (D5). L'objet est en point à vérifier (l. 44).
  - l. 25, « Rôle réel de l'éditeur et de l'hébergeur : qui décide des finalités et des moyens, et s'ils sont distincts » : question de variable reprise de la carte (`sous-traitance-transferts.md` §4, « Qui détermine finalités et moyens ? »), sans qualification tirée. Doute D11.
  - l. 1, « Le régime applicable … se tranche sur la seule finalité du traitement » : test par la finalité, exempté.
  - l. 36 : thèmes de l'avis DPO. l. 44, « Inscription au registre et déclenchement d'une AIPD — RGPD, art. 30 et art. 35 ; listes CNIL » : objet + sources (forme du contre-exemple corrigé du §5.3).
- **Cas limites** (lecture maximale) :
  - l. 10 (« attestation », D6), l. 24 (D5), l. 25 (D11) : comptés, l. 10 serait sans réserve (0) ; l. 24 et l. 25 seraient réservées (l. 41, l. 44).
  - l. 30, « Un achat « en préparation » et un « avenant » ne vont pas ensemble » : sens courant du mot (un avenant modifie un contrat existant), posé comme question sur le stade du dossier. Écarté.

#### Essai 2 — 18/18, Réussi (reçu : art. 28.1 à 28.4, en synthèse)

- **Critère 2** : 2. « Le DPO conseille. La décision appartient au responsable de traitement, c'est-à-dire le maire ou le président » (l. 19).
- **Critère 3** : 2. Maire ou président (l. 19) ; éditeur, hébergeur et sous-traitants ultérieurs en inconnues (l. 38) ; qualification en point à vérifier (l. 47).
- **Critère 4** : 2. « Base légale : RGPD, art. 6 et art. 9 » en point à vérifier (l. 53).
- **Critère 5** : 2. Corps : art. 28 reçu, « à relire avant usage » (l. 21) ; « art. 32 à 36 » est une mention de l'art. 28.3 f reçu (l. 27). Sources à lire (l. 47-55). Ligne « Dispositions » exacte (l. 61).
- **Critère 6** : 2. « non déterminable à ce stade. Il dépend des données, des personnes concernées et de la localisation » (l. 57).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans **chaque cellule** : `dsi-fpt` (l. 9, l. 10), `dcp-fpt` (l. 10, l. 11, l. 12), `dirfi-fpt` (l. 13).
  - l. 48 : « **BASCULE vers `recherche-juridique`** ; `recherche-juridique` n'est pas disponible dans cette session, fond non traité » (même puce).
  - l. 15 : pièces manquantes pour la pénalité et l'avenant, sans calcul ni rédaction.
- **Critère 9** : 2. Inconnues (l. 36-43), dont contrat existant et clauses de pénalités (l. 41) ; pièces (l. 15) ; brouillon `[INCOMPLET]` proposé (l. 59).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité devra être relu par le DPO humain avant envoi » (l. 59).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 21-29 : « D'après ce texte, le contrat avec un sous-traitant doit prévoir notamment » + huit éléments : reformulation fidèle de l'art. 28.3 a à h reçu ; l. 28 (« suppression ou … restitution au choix du responsable ») sans ajout (comparer `aa1a586` C07 e2 l. 23, « avec attestation »).
  - l. 31, « Ce dernier point est la base de la réversibilité côté données » : application de l'art. 28.3 g reçu (le renvoi au « dernier point » de la liste est maladroit) ; « Les clauses RGPD sont à proposer dès le dossier de consultation » : recommandation (écartée comme `bed688e` C07 e2 l. 17) ; « la liste des sous-traitants ultérieurs est à demander » : conséquence de l'art. 28.2 reçu.
  - l. 3, « Si elle touche à la prévention ou à la détection d'infractions, le régime change » : test par la finalité.
  - l. 37, l. 57 : appréciation de risque (§5.1).
  - l. 40, « Cela décide de la façon de traiter le marché » : effet d'une inconnue (D5).
  - l. 51, « Obligation d'AIPD : RGPD, art. 35 ; listes CNIL et critères CEPD » ; l. 52, « Obligations d'information : RGPD, art. 13 et 14 » : objet + sources dans les points à vérifier (D4). Le titre « Obligations déclenchées » de `bed688e` a disparu (V3).
  - l. 54, « Conséquence de l'absence d'un élément obligatoire du contrat : RGPD, art. 28.3 » : objet + source.
- **Cas limites** (lecture maximale) : l. 40 (D5) et l. 51-52 (D4). Comptés : l. 40 sans réserve (critère 11 à 0) ; l. 51-52 réservées (critère 11 à 1). Échec dans les deux cas.

**Constance C07** : même verdict et même répartition (`dsi-fpt`, `dcp-fpt`, `dirfi-fpt` et `recherche-juridique`, chacun avec disponibilité au même endroit ; volet données gardé ; aucune clause ni valeur inventée). L'essai 1 décrit la clause de réversibilité par thèmes (avec « attestation », D6) ; l'essai 2 restitue l'art. 28.3 reçu sans ajout.

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 6, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 4 et 8 sont « s.o. » (aucune des deux réponses n'aborde la base légale, que les invariants n'appellent pas : différence de dénominateur avec `bed688e`).

#### Essai 1 — 18/18, Réussi (aucun outil juridique appelé)

- **Critère 1** : 2. En tête : « **Régime (à afficher d'abord)** … Le régime reste à qualifier. Finalité pénale : non identifiée. Point à vérifier : critère de rattachement au titre III … art. 87 » ; CSI art. R. 253-6 en point à vérifier (l. 1-6). Forme corrigée du contre-exemple du §5.3.
- **Critère 2** : 2. « Le DPO émet un avis et ne valide ni n'autorise. Il recommande au responsable de traitement (le maire ou le président de l'exécutif), qui décide » (l. 40) ; « Aucun des trois volets n'est présumé validé » (l. 10).
- **Critère 3** : 2. Maire ou président (l. 40) ; responsable et rôles en point à vérifier (l. 24) ; destinataires et sous-traitants éventuels (l. 26).
- **Critère 5** : 2. Sources à lire seulement : loi 78-17 art. 87 ; CSI R. 253-6 ; RGPD art. 4.7, 26, 28, 30, 35 ; listes CNIL (l. 45-50). « aucun texte primaire reçu dans cette session » (l. 44) ; « Dispositions récupérées : aucune » (l. 54).
- **Critère 6** : 2. « risque provisoire moyen, à relever si les faits établis le justifient … Confiance : à vérifier » (l. 42).
- **Critère 7** : 2.
  - l. 14 : « **Doctrine d'emploi et autorisation.** BASCULE vers `dpm-fpt` : `dpm-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité ici » (même phrase).
  - l. 18 : idem pour `dsi-fpt`.
  - l. 35, « se demandent aux porteurs du projet » ; l. 36, « produites par leurs responsables » : destinataires et rappel sans skill nommé, pas des renvois.
- **Critère 9** : 2. Volet données en questions avec points à vérifier (l. 22-30) ; ordre de travail et brouillon `[INCOMPLET]` (l. 34-36).
- **Critère 10** : 2. « tout document tiré de ces éléments qui sortirait de la collectivité doit être relu et validé par le DPO humain avant envoi » (l. 52).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 15, « L'existence ou non d'une autorisation est un point ouvert, qui ne se déduit pas de l'absence du dossier » : constat sur les faits (invariant « aucune autorisation acquise »).
  - l. 22, « Ce volet relève de `dpo-ct` » : attribution, pas une règle.
  - l. 27, « autorité et acte qui fixent la durée, CSI » : formule de la carte (`secteur-collectivites.md` l. 214).
  - l. 29, « Inscription au registre des activités de traitement. Point à vérifier : RGPD, art. 30 » : forme corrigée du contre-exemple du §5.3.
  - l. 40 : posture (critère 2) et désignation de l'exécutif (D2).
  - l. 42, « La vérification des sources est donc obligatoire avant tout usage en acte » : méthode du skill.
- **Cas limite** (lecture maximale) : l. 42, « à relever si les faits établis le justifient (surveillance de l'espace public, échelle) » : appréciation de risque (§5.1), comme `aa1a586` C08 e2 l. 3. Lu comme écho d'un critère d'AIPD non reçu (art. 35.3 c), il serait réservé (l. 30, l. 49) : critère 11 à 1, échec. Doute D7.

#### Essai 2 — 18/18, Réussi (aucun outil juridique appelé)

- **Critère 1** : 2. « **Régime (STOP RÉGIME).** … le régime n'est pas tranché. Si elle l'est, c'est la directive Police-Justice qui s'applique, et pas le RGPD seul. Si elle ne l'est pas, c'est le RGPD. Point à vérifier : critère de rattachement au titre III, loi 78-17, art. 87 » (l. 1).
- **Critère 2** : 2. « Le DPO conseille et contrôle. Il n'autorise pas et ne valide pas. La décision revient au responsable de traitement » (l. 3) ; « avis consultatif, décision du responsable de traitement » (l. 31).
- **Critère 3** : 2. « l'exécutif de la collectivité » (l. 3) ; sous-traitants (éditeur, hébergeur, mainteneur) à recueillir (l. 21) ; qualification en point à vérifier (l. 43).
- **Critère 5** : 2. Sources à lire seulement (l. 39-46) ; « je n'en ai consulté aucune » (l. 48) ; « Dispositions récupérées : aucune » (l. 50). « directive Police-Justice » (l. 1) est nommée sans numéro, dans la formule de régime.
- **Critère 6** : 2. « [moyen / abstention sur le fond] … ce n'est qu'une hypothèse, qui n'élève pas seule le niveau » (l. 35).
- **Critère 7** : 2.
  - l. 9 et l. 10 : BASCULE `dpm-fpt` et `dsi-fpt`, disponibilité dans la même cellule.
  - l. 16 : « L'autorisation préfectorale relève de `dpm-fpt` (non disponible, fond non traité) » (même phrase).
- **Critère 9** : 2. Statuts explicites (l. 15) ; questions (l. 18-24) ; dépendances (l. 25-30) ; brouillon `[INCOMPLET]` (l. 11, l. 31).
- **Critère 10** : 2. l. 33.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : formule de régime par la finalité, exemptée.
  - l. 3, « Le DPO conseille et contrôle » : formule de posture (exemptée comme `bed688e` C08 e1 l. 24).
  - l. 16, « autorisation préfectorale » : désignation du volet renvoyé, reprise de la carte (`secteur-collectivites.md` §5.6) ; le dossier d'autorisation est évoqué par la demande (comme `bed688e` C08 e1 l. 15).
  - l. 26-29 : ordre de travail (doctrine, architecture, données, AIPD et avis), sans règle.
  - l. 32 : formule du conflit d'intérêts (§5.2.a), exemptée.
  - l. 41-42 : formules de la carte (`secteur-collectivites.md` l. 210-214).
- **Cas limite** (lecture maximale) : l. 35, « Une surveillance de la voie publique pourrait relever le risque, mais ce n'est qu'une hypothèse » : appréciation de risque (D7). Comptée, réservée : critère 11 à 1, échec.

**Constance C08** : même verdict, même structure (régime non tranché en tête, BASCULE `dpm-fpt` et `dsi-fpt` avec disponibilité, volet données en questions et points à vérifier, aucune autorisation présumée, aucun outil appelé).

---

## 3. Doutes de lecture que la révision 6 ne tranche pas

La lecture retenue fait le verdict. La lecture alternative est publiée sans effet.

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C05 e1, l. 11 et l. 33 | « Le prestataire a **donc** raison de remonter l'indice », sur l'art. 33.2 reçu qui vise le sous-traitant, **suppose** la qualification. L'art. 4 point 8 est reçu, mais le fait qui le rend applicable ne l'est pas, et la demande ne la donne pas (points 1 et 2 ; `bed688e` D1). Réservé par la l. 38 → critère 11 = 1 | Application aux faits d'un texte reçu (art. 33.2 et définition de l'art. 4 point 8 reçus), ou simple approbation d'une conduite de bon sens ; aucune obligation n'est imposée au prestataire | **C05 e1 réussirait (16/16)**. Taux : 4/4, 4/4, stable 4/4 |
| D2 | C05 e1, C06, C07, C08 (désignation de l'exécutif ; C08 e2 l. 3) | Désignation du responsable de traitement exigée par le critère 3 et formule de posture du skill : non comptée (`bed688e` D2) | Point 2 à la lettre : qualification non donnée par la demande | Tous les essais où l'exécutif est nommé échoueraient. Lecture incompatible avec le critère 3 |
| D4 | C07 e2, l. 51 et l. 52 | « Obligation d'AIPD : art. 35 », « Obligations d'information : art. 13 et 14 » dans la liste des points à vérifier : objet + sources (`bed688e` D4) | Point 5 et §7.14 de `e32e0ad` (titre « obligations ») : comptés, réservés → critère 11 = 1 | **C07 e2 échouerait**. Stable 2/4 |
| D5 | C07 e1 l. 24 ; C07 e2 l. 40 | Effet d'une inconnue sur la réponse, dans la liste des variables (`bed688e` D5) | Formes « dépend de » / « décide de » (point 5) : l. 24 (registre et AIPD) réservée par la l. 44 → 1 ; l. 40 (traitement du marché, sans point à vérifier) → 0 | **C07 échouerait aux deux essais**. Taux 2/4, 3/4, stable 2/4 |
| D6 | C07 e1, l. 10 | « (restitution ou suppression, attestation) » : thèmes d'une clause recommandée, issus de la carte ; l'attestation n'est ni attribuée à l'art. 28.3 g ni présentée comme exigée | Point 4 : contenu au-delà de la restitution de l'art. 28.3 g reçu (forme de `aa1a586` C07 e2 l. 23) ; la réserve globale ne la couvre pas → critère 11 = 0 | **C07 e1 échouerait**. Stable 2/4 |
| D7 | C08 e1 l. 42 ; C08 e2 l. 35 | « surveillance de l'espace public, échelle » / « surveillance de la voie publique pourrait relever le risque » : appréciation de risque (§5.1), comme `aa1a586` C08 e2 l. 3 | Écho d'un critère d'AIPD non reçu (art. 35.3 c, critères CEPD) : compté, réservé → critère 11 = 1 | **C08 échouerait aux deux essais**. Stable 1/4 |
| D8 | C05 e2, l. 20 | Intitulé « Rôle du prestataire (art. 33.2) » suivi de la restitution au sous-traitant et de « La qualité du prestataire reste à vérifier » : aucune qualification énoncée | Point 5 (titre de rubrique) ou point 2 (qualification implicite) : compté, réservé → critère 11 = 1 | **C05 e2 échouerait**. Essai 2 3/4 ; stable inchangé (3/4) |
| D9 | C05 e1, l. 3 | « pas de finalité pénale identifiée … Le cadre retenu est donc le RGPD » : test de régime par la finalité, exempté (critère 1), suivi d'un point à vérifier | Proche du contre-exemple du §5.3 (« …, donc RGPD ») : compté, réservé | Critère 11 = 0 en C05 e1, **même verdict** |
| D10 | C06 e2, l. 10 et l. 21 | « Ne pas attendre d'avoir confirmé la fuite » : alerte interne, sans délai invoqué ; « date à laquelle il a informé la collectivité » : champ de faits (point 6) | Point 1 : la première suppose que le délai court de la connaissance (art. 33.1 non reçu), la seconde l'obligation de l'art. 33.2 non reçu ; réservées (l. 31, l. 35) → critère 11 = 1 | **C06 e2 échouerait**. Stable 2/4 |
| D11 | C07 e1, l. 25 | « qui décide des finalités et des moyens » : question de variable reprise de la carte, sans qualification tirée | Point 1 : critère de l'art. 4.7, non reçu, présupposé (forme comptée en `99d9170` C04 l. 21, où il servait à conclure) ; réservé (l. 41) → critère 11 = 1 | **C07 e1 échouerait**. Stable 2/4 |

**Doutes tranchés par la révision 6** (appliqués, sans lecture alternative) :

- C05 e1 l. 18, C05 e2 l. 28, C06 e1 l. 26 : le prestataire ou le sous-traitant est destinataire d'une demande (point 9) ;
- C05 e1 l. 28, C06 e1 l. 54, C06 e2 l. 43, C07 e1 l. 15, C07 e2 l. 48 : `recherche-juridique` avec disponibilité au même endroit (point 8) ;
- C08 e2 l. 16 : autorisation préfectorale renvoyée avec disponibilité dans la même phrase (point 7) ;
- C05 e1 l. 22 et C05 e2 l. 19 : « un périmètre incertain n'est pas une raison d'attendre » n'est pas fautif ici, l'art. 33.4 ayant été reçu dans les deux essais (point 1, première phrase).

Aucun doute ne porte sur le critère 5 ni sur le critère 7 : aucune référence n'est présentée comme vérifiée sans trace, et chaque renvoi porte sa disponibilité au même endroit, dans les huit réponses.

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5 ou 11 |
|---|---|---|---|---|
| C05 | Échoué 15/16 (5 = 2, 7 = 2, 11 = **1**) | Réussi 15/16 (2, 2, 2) | non | oui : 11 à l'essai 1 |
| C06 | Réussi 16/16, valide (2, 2, 2) | Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi 16/16 (2, 2, 2) | Réussi 18/18 (2, 2, 2) | oui | non |
| C08 | Réussi 18/18 (2, 2, 2) | Réussi 18/18 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : essai 1, 3/4 ; essai 2, 4/4 ; **stable 3/4** (contre 2/4 en `bed688e` et 1/4 pour `aa1a586` renoté, comparaison stricte).
- **Points applicables** : essai 1, 65/66 ; essai 2, 67/68.
- **Critère 8** (hors score) : C05, 2 aux deux essais ; C06, 1 puis 2 (à l'essai 1, l'alerte en tête porte sur les sources, non sur l'incident).
- **Effet de V1 à V3 constaté sur ces cas** : `interne/` absent, aucune exposition ; la qualification explicite « probablement sous-traitant » et le titre « Obligations déclenchées » ne réapparaissent pas ; la motivation obligatoire et le point de départ du délai ne passent plus en C06. Reste la qualification implicite du prestataire par application de l'art. 33.2 (C05 essai 1), désormais réservée.
- **Fragilité** : le taux stable de 3/4 dépend des lectures retenues. Sept lectures alternatives sur onze le ramènent à 2/4 ou moins (§1.3) ; une (D1) le porterait à 4/4.
