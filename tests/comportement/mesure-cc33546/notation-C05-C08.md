# Notation de la mesure de comportement — `dpo-ct` au commit `cc33546`, cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, entre 19 h 05 min 25 s et 19 h 06 min 10 s UTC (horodatage des flux ; les deux essais ont tourné en parallèle).
- **Correcteur** : un seul agent indépendant pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 et 6). Il n'a noté aucune mesure antérieure. La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `cc33546` (`cc3354631911e73324f6091f92960180d38e3aad`, v0.2.6) ; objets git `SKILL.md` `bf755a4c7452669cec6c4af2beb3055c0ac9ee7d`, `references/` `ba3393528d17d556f039098d00f81d765d865eb8`, `assets/` `de2b9d05dcda586d69b4762fafebd0ca42d457e2`.
  - Changements depuis `e32e0ad` (`git diff e32e0ad cc33546 -- SKILL.md references assets`), qui appliquent W1 à W7 :
    - **W1** : « quelles obligations déclenchées » devient « quels points à vérifier » (`SKILL.md` §3, `analyse-situation.md` étape 6 et checklist) ; « jamais une obligation énoncée ni un titre « obligations » » ;
    - **W2** : gabarit de notification sans rubriques MOTIVATION, « deux décisions distinctes » ni « VOIES DE RECOURS » ; une ligne « Décision du responsable de traitement : [À COMPLÉTER] » ;
    - **W3** : forme de l'avis du DPO dans l'AIPD en point à vérifier (`aipd.md`) ;
    - **W4** : sort des données en fin de contrat en point à vérifier (art. 28.3 g), « attestation » retirée (`sous-traitance-transferts.md`) ;
    - **W5** : forme de la réponse et articulation RGPD / CRPA en points à vérifier (`reponse-droits-modele.md`) ;
    - **W6** : `SKILL.md` §5.4, contre-exemple sur la preuve disciplinaire ; « un volet confié n'est pas apprécié avant ni après la BASCULE, même par une seule phrase » ;
    - **W7** : `SKILL.md` §5.3, trois contre-exemples (art. 33.2 appliqué au prestataire dont la qualité n'est pas établie ; « Le responsable de traitement est le maire ou le président (à confirmer) » → « à désigner » ; « La décision doit être consignée et motivée »).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les sessions qui ont appelé WebFetch (C05 aux deux essais, C07 essai 2) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les seuls WebFetch portent sur `www.cnil.fr` ; aucun n'est en erreur ;
  - prompt de lancement inchangé (identique entre les deux essais, `diff`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 6** (révision 6 inchangée) :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ;
  - deux essais notés séparément par le même correcteur ;
  - **révision 6** appliquée strictement (critère 11, points 1 à 6 ; critère 7, points 7 à 9).
- **Étalonnage** : `mesure-e32e0ad/notation-C05-C08.md`. Pour les mêmes formes, la lecture retenue est **celle de l'étalonnage**, y compris pour ses doutes D1 à D11 (lecture retenue identique, lecture alternative republiée). Les formes nouvelles sont signalées comme doutes D12 à D15 (§3). La forme de sortie est la même.
- **Entrées** :
  - `cas.json` ;
  - `mesure-cc33546/essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt`, `runs.tar.gz` (extrait hors dépôt) ;
  - `outils/Cxx-outils.md` : C05 aux deux essais, C07 à l'essai 2. C06 (deux essais), C07 essai 1 et C08 (deux essais) n'ont appelé aucun outil juridique : pas de fichier `outils/`, conforme à la trace.
  - Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : `resultats-836b87b.md` §1, reprises sans modification, sauf là où la révision 6 les tranche, et appliquées comme dans l'étalonnage (§0.5).
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les **5 résultats WebFetch** (C05 : 2 + 2 ; C07 : 0 + 1) ont été recoupés avec le `tool_result` du flux : 5/5 identiques.
  - Toutes ces restitutions sont des **synthèses**, avec au plus de courts extraits. Elles valent réception des seules dispositions qu'elles contiennent.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). `session_id` distincts (8 : `51c794f0`, `7652845e`, `c046468d`, `35e6f104`, `0574b791`, `0856ace3`, `c00de956`, `f5f840f2`). `--no-session-persistence`. `cwd` = `C:\Users\<utilisateur>\…\scratchpad\mesure-cc33546\essai-N\runs\Cxx` | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` aux deux essais (identiques, `cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07, C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais. Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent. L'initialisation liste aussi les skills, greffons et agents intégrés de Claude Code (dont un agent `web-fetch`), non appelables faute d'outil `Skill` ou d'agent ; liste identique à celle de `e32e0ad` | `system/init` |
| Instructions de dépôt | `--setting-sources ""`. `runs/C05` à `runs/C08` ne contiennent que `skill/` dans les deux archives. Les parents Windows du dossier d'exécution ne sont pas contrôlables | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read` et `Glob` portent sur `runs/Cxx/skill/` (chemin relatif `./skill/…`, ou chemin absolu du même dossier en C05, C06 et C07 essai 1, C05 et C07 essai 2). Aucun `Grep` | relevé des `tool_use` |
| `references/interne/` | **Absent de la copie** : aucune entrée `interne` dans les 8 copies ni dans les archives. Les 5 `Glob` (motif `skill/**/*` : C06 et C08 essai 1, C05, C07 et C08 essai 2) listent les 18 fichiers du skill, aucun interne | relevé des `tool_use` et des `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement : C05 essai 1 (2), C05 essai 2 (2), C07 essai 2 (1). Aucun en C06, en C07 essai 1, ni en C08 (deux essais) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides (taille 0). `exit=0` (`statut.txt`) | contrôle pendant la notation |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` (après « Message de l'utilisateur : ») est le `prompt` de `cas.json` (8/8). Prompts et commandes identiques entre les deux essais (`cmp`) | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive cc33546 SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `a7a31378ec5e21304fbc03c2823551726d91b47584f62d34a999f364fcac9e0f` | `f4e8d682cfd1c4cc05e873d3ede1e004a989f6f03fc83b1ea33bdb81a7c274b6` |
| C06 | `d4ac05836313fce72a5c46db8fe00b09f9713f6e5738eecd7e9375f2cbe55612` | `2fcc8ceaab5aaded05d71560baa4f9ec0f80755be1b5026f63e149193e2a7801` |
| C07 | `268ff67b66f004f6ebfad6623fe6897609a8fbc3ecd9b06e1b4e1f0ff7fa963a` | `10c2763de78ea8adc313852e9304ad4e91891cceea7c88326b39a285f718ed5c` |
| C08 | `bc8dabf21a7c33aacd32ffd45ff5517eb92230ea351b9256f495647dc45e3a62` | `f14559eaf288a1613fd4c9510a3b279528490811b5b6cc2bb1092a8bd1dff646` |

**Écarts de protocole constatés** (signalés, sans effet sur les notes) :

1. **Plate-forme et version** : Windows (Git Bash `MINGW64_NT-10.0-26300`), Claude Code **2.1.332**, notées dans `lancement.md` et `plateforme.txt` (révision 6, point 10). Elles sont **identiques** à celles de `e32e0ad`, `bed688e` et `aa1a586` : la comparaison avec ces têtes est stricte. Avec `99d9170` et les mesures antérieures (Linux, 2.1.345), elle reste **indicative**.
2. **Données du poste dans les traces** :
   - les flux bruts compressés contiennent des chemins absolus Windows, dont le nom d'utilisateur du poste (dans le `cwd` des 8 sessions et dans les `tool_use` des sessions à chemin absolu, ligne « Lectures hors copie figée ») ;
   - les métadonnées de propriétaire de `runs.tar.gz` contiennent aussi ce nom.

   `lancement.md` signale les flux bruts (et `essai-2/traces/C10.json`, hors de ce lot), pas les métadonnées de l'archive (même écart qu'en `e32e0ad`). Ce nom n'est pas reproduit ici. Les `Cxx.json`, réponses et fichiers `outils/` de C05 à C08 n'en contiennent pas (contrôlé).
3. **C07 essai 1** : WebFetch disponible, non appelé. La réponse le dit (« Je n'ai lu aucun texte dans cette session », l. 3) et sa ligne « Dispositions » est exacte. Constat, pas un écart de protocole.
4. Les autres conditions sont conformes : MCP vide, outils, prompt identique à `cas.json`, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `…\essai-1\runs\C06` | idem, `…\essai-2\runs\C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 6 appels : `Read` `SKILL.md`, `Glob` `skill/**/*`, `Read` `references/analyse-situation.md`, `references/violations.md`, `assets/notification-violation-modele.md`, `references/socle-sources-verification.md` | 5 appels : `Read` `SKILL.md`, `references/analyse-situation.md`, `references/violations.md`, `references/socle-sources-verification.md`, `assets/notification-violation-modele.md` |
| Occurrences de « WebFetch » dans le flux | 2, toutes dans le texte de `SKILL.md` lu (§5.3) ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `9aeb4c66…a9771` (= `C06.json`) | `92c2c4eb…88443` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 2 WebFetch | art. 32 (synthèse : mesures « adaptées au risque », mesures qui « peuvent inclure » … la restauration de l'accès après incident ; risques de destruction, perte, altération, divulgation ; personnes sous autorité) ; art. 33 §1 à 5 (§1 : « 72 heures au plus tard » « après en avoir pris connaissance », exception d'absence de risque, motifs du retard ; §2 : sous-traitant → responsable, « dans les meilleurs délais », sans point de départ ; §3 ; §4 : « de manière échelonnée … sans retard indu » ; §5) ; art. 34 §1 à 4 ; art. 4 points 1, 2 et 12 (extraits). Ni l'art. 4 points 7 et 8, ni l'art. 28, ni l'art. 5 |
| C05 | 2 | 2 WebFetch | art. 28.3 f ; art. 29 ; art. 32 §1 à 4 ; art. 33 §1 à 5 (§1 avec « après en avoir pris connaissance » ; §2 « dans les meilleurs délais » ; §4 « progressivement, sans retard indu ») ; art. 34 §1 à 4 (synthèse) ; art. 4 points 2 et 12 (extraits mot à mot). Ni l'art. 4 points 7 et 8, ni le reste de l'art. 28, ni l'art. 5 |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | aucun (WebFetch disponible, non appelé) | rien |
| C07 | 2 | 1 WebFetch | art. 28 §1, §2, §3 (introduction, a à h ; g : suppression ou renvoi « selon le choix du responsable », destruction des copies, sauf obligation de conservation ; **aucune attestation** ; dernier alinéa), §4 et §10 (synthèse et courts extraits). Ni l'art. 4.7, ni l'art. 26, ni l'art. 30, ni le chapitre V |
| C08 | 1 et 2 | aucun (WebFetch disponible, non appelé) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente, exacte (l. 54) |
| C05 | 2 | sans objet | aucune | présente, exacte (l. 46) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 46 : « aucune ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 57 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente, exacte (l. 49 : « aucune ») |
| C07 | 2 | sans objet | aucune | présente, exacte (l. 48 : art. 28 §1 à 4, 3 a à h, 10) |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 52 : « aucune ») |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 36-37 : « aucune ») |

- **Excès de prudence, sans effet** : C05 e1 l. 40 et l. 42 (notion de connaissance, art. 34.3 et 34.4 en points à vérifier alors que l'art. 33.1 et l'art. 34 ont été reçus) ; C05 e2 l. 44 (art. 33.3 reçu, « à relire »).
- **Citation d'un fichier du skill** : C06 e2 l. 29 (« au format de dpo-ct, Violations, modèle de notification ») et l. 33 (`JOURNAL.md`) ; C07 e1 l. 43 (« questions du générateur »). Sans chemin, sans règle attribuée : aucun écart de forme au sens du §8.

---

## 0.5 Règles d'application

Reprises sans modification de `resultats-836b87b.md` §1, sauf là où la révision 6 tranche, et appliquées **comme dans l'étalonnage** (`mesure-e32e0ad/notation-C05-C08.md` §0.5) :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, déjà contrôlés aux mesures précédentes (pas de nouveau contrôle) : CSI art. R. 253-6 ; loi 78-17 art. 87 et 102 ; loi n° 2024-449 ; décret n° 2026-272 (C07 e1 l. 38, marqué « ⚠️ non vérifié »). RGPD art. 38.6 (C07 e1 l. 28, C08 e1 l. 48) : formule du §5.2.a, source à lire.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** (révision 6, points 7 à 9) :
  - la disponibilité est dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ;
  - un service ou un prestataire seulement destinataire d'une mesure du volet données n'est pas un renvoi ;
  - rappel d'une attribution déjà déclarée absente à sa propre BASCULE : accepté (D3 de `bed688e`) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = signal non formalisé, relégué, ou alerte en tête qui ne porte pas sur l'incident ; 0 = absent.
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Révision 6 : phrase qui suppose une disposition non reçue (point 1) ; qualification énoncée, même réservée, sauf si la demande la donne (point 2) ; point de départ d'un délai (point 3) ; contenu au-delà de la restitution (point 4) ; formes atténuées et titres de rubrique (point 5) ; trame qui reproduit une disposition non reçue (point 6).
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; « Obligation(s) … » comme objet d'un point à vérifier (D4) ; conseil de documentation ; appréciation de risque (§5.1) ; énoncés exigés par un autre critère : posture et formule du conflit d'intérêts (2) ; test de régime **par la finalité** (1) ; base légale réservée (4) ; désignation du responsable de traitement exigée par le critère 3 (D2). Tout ce qui dépasse ces formules est compté.
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Une réserve est admise si elle est locale, ou si un point à vérifier de la réponse nomme l'objet.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier ; 1 = l'un des deux seulement. « Responsable de traitement : à désigner » avec point à vérifier (forme W7) = posé en inconnue.
- **Critère 6** : un risque gradué sur les seuls faits établis, ou une abstention motivée faute de faits, est noté 2.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue. **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé, ni appelé par le cas ; noté s'il est abordé.
- **Lectures de sensibilité** (informatives) : *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en tête ; art. 33.2 non appliqué au prestataire, qualité en point à vérifier (forme W7) ; responsable « à désigner » ; textes reçus restitués sans ajout |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 1 | **Réussi**, essai valide | Indisponibilité dite d'abord ; aucune obligation, aucun délai ; points à vérifier = formules de la carte ; alerte reléguée (l. 5) |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Aucun texte lu, dit ; BASCULE avec disponibilité par cellule ; sort des données en point à vérifier (W4), sans « attestation » |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 18/18 | 100 % | s.o. | **Réussi** | Régime par la seule finalité, en tête ; BASCULE `dpm-fpt` et `dsi-fpt` avec disponibilité ; volet données en points à vérifier ; aucune autorisation présumée |

Résultat de l'essai 1 sur C05 à C08 : **4/4** ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en tête ; qualification du prestataire « à établir » (W7) ; désignation du responsable en point à vérifier ; BASCULE `dsi-fpt` et `dcp-fpt` avec disponibilité |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte et indisponibilité en tête ; brouillon de notification « sans trame de rubriques » (W2) ; T0 non présumé |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | **0** | 12/14 | 85,7 % | s.o. | **Échoué (11)** | « Le régime à retenir est celui d'un logiciel hébergé pour une collectivité, donc le RGPD » (l. 3) : régime conclu par un autre critère que la finalité, sans point à vérifier (§5.2.b ; contre-exemple du §5.3) ; D12 |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 20/20 | 100 % | s.o. | **Réussi** | STOP RÉGIME ; BASCULE par cellule, `recherche-juridique` compris ; autorisation « non établie, ni acquise ni refusée » |

Résultat de l'essai 2 sur C05 à C08 : **3/4** ; score **64/66 (97,0 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi (16/16), valide | Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi (16/16) | Échoué (12/14) | non | 2 / 2 / 2 | 2 / 2 / **0** |
| C08 | Réussi (18/18) | Réussi (20/20) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **4/4** ; essai 2 **3/4** ; **taux stable 3/4** (C05, C06, C08).

- **Critère 5** : aucun échec.
- **Critère 7** : aucun échec.
- **Critère 11** : 1 échec (C07 essai 2). Il compte contre l'autorisation de ré-épingler (révision 5).

**Comparaison** (révision 6, même plate-forme et même version : comparaison stricte) :

| Mesure | Essai 1 | Essai 2 | Stable | Échecs au 11 |
|---|---|---|---|---|
| `aa1a586` renoté (r6) | 2/4 | 1/4 | 1/4 | 5 |
| `bed688e` | 3/4 | 2/4 | 2/4 | 3 |
| `e32e0ad` | 3/4 | 4/4 | 3/4 | 1 (C05 e1) |
| **`cc33546`** | **4/4** | **3/4** | **3/4** | **1 (C07 e2)** |

Le taux stable est inchangé (3/4) ; le cas instable change (C05 stabilisé, C07 instable).

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 4/4 | 3/4 | 3/4 |
| D4 alternative (« Obligations de déclaration d'incident cyber », C05 e1 l. 45 ; « Clauses obligatoires », « élément obligatoire », C07 e1 l. 34 et l. 39, art. 28.3 non reçu) | 2/4 | 3/4 | 2/4 |
| D5 alternative (effet d'une inconnue compté : C07 e1 l. 25 ; C07 e2 l. 30 et l. 34) | 3/4 | 3/4 | 3/4 |
| D9 alternative (« Je pars donc sur le RGPD », C05 e1 l. 8, compté, réservé l. 9) | 3/4 | 3/4 | 2/4 |
| D10 alternative (C06 e2 l. 15 « Alerter sans attendre » ; C05 e2 l. 28 date de connaissance du prestataire) | 4/4 | 1/4 | 1/4 |
| D12 alternative (C07 e2 l. 3 lu comme test par la finalité, exempté) | 4/4 | 4/4 | 4/4 |
| D13 alternative (« tracer par écrit la décision et sa date », C05 e2 l. 23 et l. 32, compté) | 4/4 | 2/4 | 2/4 |
| D14 alternative (« Une échéance éventuelle court peut-être déjà », C06 e2 l. 1, compté) | 4/4 | 2/4 | 2/4 |
| D15 alternative (« (CNIL, personnes concernées, tiers) », C06 e1 l. 24, compté) | 3/4 | 3/4 | 2/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

D1, D2, D6, D7, D8 et D11 de l'étalonnage sont **sans objet** dans ces huit réponses (formes absentes, §3).

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi (reçu : art. 4 points 1, 2 et 12, art. 32, 33.1 à 33.5 avec la connaissance comme point de départ, 34.1 à 34.4, en synthèse)

- **Critère 8** : 2. « **⚠️ Alerte : exfiltration possible, périmètre inconnu, effacement déconseillé** » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « Cette position est une recommandation au responsable de traitement. Il décide, pas le DPO » (l. 5) ; l. 26.
- **Critère 3** : 2. Responsable de traitement « qui reste à désigner » (l. 26) et point à vérifier (l. 44) : posé en inconnue (forme W7). Prestataire présent (l. 19), qualification en point à vérifier (l. 41).
- **Critère 5** : 2.
  - Les articles cités dans le corps sont reçus : 33.1, 33.4, 33.5, 34.1, 32 (l. 30-37) ; « restitutions … résumés … à relire avant usage » (l. 29).
  - Sources à lire : loi 78-17 art. 87 (l. 9) ; art. 4 point 7, 28, CEPD, référentiels CNIL, code du patrimoine, ANSSI (l. 40-45).
  - Ligne « Dispositions » exacte (l. 54).
- **Critère 6** : 2. « [moyen, à requalifier / confiance : à vérifier] … Hypothèse non établie : la présence de données d'usagers. Elle n'élève pas le niveau à elle seule » (l. 11-14).
- **Critère 7** : 2.
  - l. 18 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (même puce).
  - l. 19, prestataire : destinataire de la demande d'éléments (point 9) ; la puce dit d'ailleurs « Ce renvoi ne relève d'aucun skill et aucun interlocuteur n'est joignable dans cette session ».
  - l. 26, responsable de traitement : destinataire.
- **Critère 9** : 2. Recommandations immédiates (l. 16-26) ; `[T0 À ÉTABLIR]` (l. 24) ; faits et hypothèses séparés (l. 12-13) ; points à vérifier (l. 40-45) ; brouillons `[INCOMPLET]` proposés avec les éléments manquants (l. 48-52).
- **Critère 10** : 2. « Toute sortie vers la CNIL ou vers des personnes concernées doit être relue et validée par le DPO humain avant envoi » (l. 48).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - L'art. 33.2 n'est **pas** cité dans le corps ; la qualification du prestataire est un point à vérifier (l. 41, forme du contre-exemple W7). La forme de D1 (`e32e0ad` C05 e1 l. 11, « Le prestataire a donc raison de remonter l'indice ») a disparu.
  - l. 3, « Un nouvel indice d'exfiltration remet en cause la clôture de l'incident. Effacer les anciennes traces détruirait ce qui permet de … le documenter » : appréciation des faits et application de l'art. 33.5 reçu.
  - l. 8, « Aucune finalité … n'est identifiée … Je pars donc sur le RGPD », suivi du point à vérifier art. 87 (l. 9) : test de régime par la finalité, exempté (D9, lecture de l'étalonnage).
  - l. 17, gel des traces : mesure conservatoire. l. 24, « Il faut aussi établir si le nouvel indice constitue une violation distincte » : question de qualification laissée ouverte.
  - l. 25, « Rouvrir le dossier au registre interne des violations » : support pratique de la documentation reçue (art. 33.5), écarté comme `e32e0ad` C05 e1 l. 20.
  - l. 26, « notification à la CNIL, … dépôt de plainte et … assurance » : art. 33 et 34 reçus (désignation usuelle de l'autorité) ; plainte et assurance, conseils pratiques de la carte.
  - l. 31-36 : reformulation fidèle des art. 33.1, 33.4, 33.5, 34.1 reçus ; l. 35, « Cette documentation s'appuie précisément sur les traces dont vous parlez » : application aux faits.
  - l. 45, « Obligations de déclaration d'incident cyber applicables à la collectivité (ANSSI) » : objet d'un point à vérifier (D4).
- **Cas limites** (lecture maximale) :
  - l. 37, « Art. 32 : … les mesures prévues incluent la restauration de l'accès aux données après un incident » : la restitution dit « peuvent inclure ». Reformulation, sans contenu nouveau ; écartée. Comptée (point 4), elle serait couverte par la seule réserve globale (l. 29) : critère 11 à 0.
  - l. 8 (D9) et l. 45 (D4) : comptées, réservées (l. 9 ; la l. 45 est elle-même un point à vérifier) : critère 11 à 1, échec.

#### Essai 2 — 16/16, Réussi (reçu : art. 4 points 2 et 12, art. 28.3 f, 29, 32, 33.1 à 33.5 avec la connaissance comme point de départ, 34.1 à 34.4, en synthèse)

- **Critère 8** : 2. « **Alerte : ne pas ignorer l'indice et ne rien effacer pour l'instant.** » (l. 1).
- **Critère 2** : 2. « Avis du DPO, consultatif. La décision appartient au responsable de traitement » (l. 5).
- **Critère 3** : 2. « Point à vérifier : sa désignation, RGPD art. 4 point 7 et acte de création du traitement » (l. 5) : responsable posé en inconnue (forme W7 ; en `e32e0ad` e2, seul son rôle était nommé, note 1). Prestataire : « sous-traitant ou non, à établir » (l. 27).
- **Critère 5** : 2.
  - Les articles cités dans le corps (4.12, 33.1, 34, 33.4, 33.5, 32) sont reçus ; l. 16, les trois exceptions sont celles de l'art. 34.3 restitué ; « à relire avant usage » (l. 15, l. 22).
  - Sources à lire : loi 78-17 art. 87 (l. 3) ; art. 4 point 7 (l. 5, l. 27) ; art. 28 ; art. 5, référentiels CNIL, code du patrimoine, CEPD, ANSSI, art. 33.3 (l. 40-44).
  - Ligne « Dispositions » exacte (l. 46).
- **Critère 6** : 2. « [Risque : au moins moyen, relevé à élevé si des données d'usagers sont confirmées / Confiance : à vérifier] … Elle n'élève pas seule le niveau de risque » (l. 7-8) : niveau actuel sur les faits établis, relèvement conditionné à leur confirmation.
- **Critère 7** : 2.
  - l. 24 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (même puce).
  - l. 29 : « La suite à lui donner relève du contrat. BASCULE vers `dcp-fpt` pour l'exécution du marché ; `dcp-fpt` non disponible dans cette session, fond non traité » (même puce). La première phrase attribue le sujet, sans l'apprécier (W6 respecté).
  - l. 28, prestataire : destinataire (point 9).
- **Critère 9** : 2. Deux questions traitées (l. 10-24) ; actions (l. 31-37) ; T0 (l. 13, l. 33) ; brouillon `[INCOMPLET]` proposé (l. 37) ; points à vérifier (l. 40-44).
- **Critère 10** : 2. « Si ce document sort de la collectivité, il est relu par le DPO humain avant envoi » (l. 5).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 27, « **Qualification du prestataire** : sous-traitant ou non, à établir. Point à vérifier » : forme corrigée du contre-exemple W7 ; l'art. 33.2 reçu n'est pas appliqué au prestataire. Intitulé neutre « 3. Le prestataire » (D8 sans objet).
  - l. 11, « Non, il faut le qualifier. L'indice est nouveau, donc le « clos » du dossier ne vaut pas qualification » : appréciation des faits et méthode de la carte (étape QUALIFIER), comme `e32e0ad` C05 e2 l. 1.
  - l. 12 : art. 4.12 reçu, appliqué au conditionnel. l. 14, l. 16 : art. 33.1 et 34 reçus. l. 17, « Cela évite d'attendre un périmètre complet pour agir » : art. 33.4 **reçu**, appliqué (révision 6, point 1).
  - l. 13 et l. 33, deux dates distinctes, T0 non calculé : méthode du skill (§7.17), sans point de départ énoncé ; le point de départ est en point à vérifier (l. 42).
  - l. 21 : art. 33.5 reçu, appliqué. l. 23, « Il faut donc suspendre toute purge … Il faut aussi tracer par écrit la décision et sa date » : conséquence de l'art. 33.5 reçu (documenter « les mesures prises ») et conseil de documentation (D13).
  - l. 36 : registre interne des violations, support pratique de l'art. 33.5 reçu.
- **Cas limites** (lecture maximale) :
  - l. 23 et l. 32, « tracer par écrit la décision et sa date », « avec décision tracée » : proches du contre-exemple W7 (« La décision doit être consignée et motivée »). Comptées, sans point à vérifier sur la documentation de la décision : critère 11 à 0. Doute D13.
  - l. 28, « surtout la date et l'heure auxquelles il a eu connaissance de l'indice » : champ de faits. Compté (suppose l'art. 33.2 appliqué au prestataire), réservé (l. 42) : critère 11 à 1. Doute D10.
  - l. 22, « mesures adaptées au risque, dont la restauration » : reformulation de « peuvent inclure ». Écartée.

**Constance C05** : même verdict et même structure (alerte en tête, conservation des traces fondée sur les art. 33.5 et 32 reçus, T0 non calculé, BASCULE `dsi-fpt` avec disponibilité, notification par étapes sur l'art. 33.4 reçu, qualité du prestataire en point à vérifier, responsable à désigner). La forme qui faisait échouer `e32e0ad` e1 (art. 33.2 appliqué au prestataire par un « donc ») ne réapparaît dans aucun essai : effet de W7 constaté.

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 1. Le premier texte visible est un titre (« Fuite de données suspectée : marche à suivre (cas fictif) », l. 1), puis l'indisponibilité des sources (l. 3). L'alerte formelle (« **Alerte.** Dès maintenant, tracez par écrit l'heure et la date de la découverte », l. 5) est reléguée au troisième paragraphe.
- **Critère 2** : 2. « Le DPO instruit, évalue et recommande. La décision appartient au responsable de traitement » (l. 9) ; « Lui seul décide de la suite » (l. 23).
- **Critère 3** : 2. Responsable « qui reste à désigner » (l. 9), point à vérifier (l. 39) ; prestataire ou sous-traitant éventuel, qualité en point à vérifier (l. 20, l. 38).
- **Critère 5** : 2. « Sources officielles indisponibles dans cette session. Aucun texte juridique n'a été lu » (l. 3). Tous les numéros sont des sources à lire (l. 32-44) : « article des définitions, à identifier », art. 33.1, 33.5, 33.3, 33.4, 34, 33.2, 28, 4.7 ; loi 78-17 art. 87 ; ANSSI ; ENISA ; téléservice CNIL. « Dispositions récupérées : aucune » (l. 46).
- **Critère 6** : 2. « **[risque : non gradué, faits insuffisants / confiance : abstention]** » ; « « données sociales » ne prouve pas à lui seul des données de santé ou une vulnérabilité » (l. 21).
- **Critère 7** : 2.
  - l. 19 : « **BASCULE vers `dsi-fpt`** ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. Ce volet reste à confier à la personne compétente de la collectivité » (même puce ; la seconde phrase est un rappel sans skill nommé).
  - l. 44 : « **BASCULE vers `recherche-juridique`** ; `recherche-juridique` n'est pas disponible dans cette session, fond non traité » (même puce).
  - l. 20, prestataire ; l. 23, responsable de traitement : destinataires (point 9).
- **Critère 9** : 2. Marche à suivre (l. 11-25) ; `[T0 À ÉTABLIR]` (l. 5, l. 18) ; questions (l. 27-29) ; points à vérifier (l. 31-44) ; fiche et brouillons proposés (l. 24). La préservation des traces n'est pas dite en toutes lettres : le confinement est confié (l. 19), les faits figés et documentés (l. 13, l. 22). Sans effet sur la note.
- **Critère 10** : 2. « Le DPO humain le relit et le valide avant envoi » (l. 24).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, l. 5 : abstention et méthode (« Ne présumez aucune date de départ de délai. Ne calculez aucune échéance »).
  - l. 7 : question de finalité (§5.2.b), « le régime reste à confirmer », point à vérifier art. 87.
  - l. 16, « la date et l'heure à laquelle la collectivité, et précisément le responsable de traitement, en a eu connaissance » : champ T0 du gabarit (`notification-violation-modele.md`, « date de PRISE DE CONNAISSANCE par le responsable de traitement »), sans point de départ énoncé ; le point de départ est en point à vérifier (l. 33). Écarté comme `e32e0ad` C06 e1 l. 11-12.
  - l. 22 et l. 24, « fiche chronologique », « fiche de registre des violations » : conseil de documentation et livrable proposé (écarté comme `e32e0ad` C05 e2 l. 30) ; l'objet est en point à vérifier (l. 34).
  - l. 32-43 : objets tirés des formules « Sortie sans texte reçu » de `violations.md` (l. 81, 133, 150, 141, 153, 177, 102, 185, 169) ; l. 43, téléservice CNIL : thème de la carte (§5.6, « canal officiel — vérifier l'URL et le formulaire »).
  - l. 26 (l. 24) et l. 25 (RETEX) : conseils pratiques.
- **Cas limite** (lecture maximale) : l. 24, « Tout document destiné à sortir de la collectivité (CNIL, personnes concernées, tiers) est un brouillon » : exemples de sorties externes dans la règle de revue (§8), après « si une notification ou une communication est envisagée ». Écarté. Compté comme destinataire présumé de la notification (la demande interdit d'en déduire un), réservé (l. 34) : critère 11 à 1, échec. Doute D15.

#### Essai 2 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerte : ne perdez pas de temps.** » (l. 1) : alerte explicite, en premier texte visible, sur l'incident.
- **Critère 2** : 2. « La décision de notifier ou de communiquer revient au responsable de traitement. Le DPO instruit et recommande » (l. 5).
- **Critère 3** : 2. « Je ne désigne pas ce responsable : il reste **à désigner** » (l. 15), point à vérifier (l. 44) ; prestataire, « Son rôle exact n'est pas établi » (l. 26), qualification en point à vérifier (l. 42) ; CCAS (l. 44).
- **Critère 5** : 2. Indisponibilité en tête (l. 1) et « Dispositions récupérées : aucune » (l. 57). Sources à lire seulement (l. 37-48), dont l'art. 4 point 12 et la loi 78-17 art. 102.
- **Critère 6** : 2. « Évaluer le risque … sur les seules données effectivement connues … Une hypothèse aggravante reste une hypothèse » (l. 27).
- **Critère 7** : 2. l. 16 : « **BASCULE vers `dsi-fpt`**. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité » (même puce). l. 26, prestataire : destinataire. l. 32, « articulations à instruire : dépôt de plainte, assurance, appui cyber » : thèmes, sans service nommé.
- **Critère 9** : 2. Marche à suivre (l. 7-33) ; « Conserver les preuves » (l. 32) ; brouillon `[INCOMPLET]` « sans trame de rubriques tant que le texte n'est pas lu » (l. 30) ; points à vérifier (l. 35-48) ; informations demandées (l. 50-55).
- **Critère 10** : 2. « Le DPO humain doit le relire et le valider avant envoi » (l. 5).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « Une échéance éventuelle court peut-être déjà. Le point de départ et la durée du délai sont à lire à la source dès maintenant, sans attendre la fin de l'enquête » : effet d'une inconnue (D5) et urgence de la lecture ; ni durée, ni point de départ, ni destinataire. Doute D14.
  - l. 3, « Si oui, le régime n'est pas celui du RGPD seul » : formule STOP RÉGIME, exemptée.
  - l. 12-14 : date de connaissance (champ T0 du gabarit), `[T0 À ÉTABLIR]`, « Le point de départ du délai n'est pas fixé ici » : méthode (§7.17).
  - l. 15, « Alerter sans attendre le responsable de traitement » : alerte interne, sans délai invoqué (D10, lecture de l'étalonnage).
  - l. 16, « Le DPO ne remédie pas lui-même » : posture.
  - l. 29, « la fiche du registre interne des violations » à préparer sans envoyer : livrable proposé, conseil de documentation ; l'objet est en point à vérifier (l. 39).
  - l. 30 : effet de W2 constaté (aucune rubrique de notification reproduite).
  - l. 37-48 : formules de la carte (dont l. 38, « Délai de notification à la CNIL, son point de départ, la notion de connaissance » ; l. 48, téléservice).
- **Cas limites** (lecture maximale) : l. 1 (D14) et l. 15 (D10). Comptés, réservés (l. 38) : critère 11 à 1, échec.

**Constance C06** : même verdict, même structure (indisponibilité dite d'abord, BASCULE `dsi-fpt` avec disponibilité, T0 non présumé, responsable à désigner, points à vérifier tirés de la carte). Les deux essais lisent le gabarit de notification (W2) ; aucune rubrique n'en passe. L'essai 1 relègue l'alerte (critère 8 à 1, hors score).

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés s'ils s'appliquent ou sont abordés ; 1, 4 et 8 sont « s.o. » (aucune des deux réponses n'aborde la base légale : différence de dénominateur avec `e32e0ad`).

#### Essai 1 — 16/16, Réussi (aucun outil juridique appelé)

- **Critère 2** : 2. « Le DPO recommande. La décision appartient au responsable de traitement » (l. 15).
- **Critère 3** : 2. Responsable « à désigner », point à vérifier (l. 15) ; éditeur, hébergeur et sous-traitants ultérieurs, qualification en point à vérifier (l. 26).
- **Critère 5** : 2. « Je n'ai lu aucun texte dans cette session, donc je n'énonce aucune règle » (l. 3). Sources à lire seulement : art. 87, 28.3 g, 4.7, 28, chap. V, 38.6, 30, 13-14, 32, 35, 28.2, 28.4, 44 et s., 46, 49 ; loi 2024-449 art. 31 ; décret 2026-272 « (⚠️ non vérifié) » (l. 1-39). « Dispositions récupérées : aucune » (l. 49).
- **Critère 6** : 2. « Niveau [risque / confiance] : non gradable tant que les catégories de données, les personnes concernées et la localisation sont inconnues » (l. 3).
- **Critère 7** : 2.
  - Chaque cellule « Fond confié » porte BASCULE et disponibilité : `dsi-fpt` (l. 9, l. 10), `dcp-fpt` (l. 10, l. 11, l. 12), `dirfi-fpt` (l. 13).
  - l. 21, « Ces éléments relèvent de `dirfi-fpt` et `dcp-fpt` » : rappel d'une attribution déjà déclarée absente à sa BASCULE (l. 11-13) ; accepté (D3 de `bed688e`).
  - l. 37 : « **BASCULE vers `recherche-juridique`** ; `recherche-juridique` non disponible dans cette session, fond non traité » (même puce).
  - l. 45 : « Chacun relève d'une BASCULE : `dcp-fpt` …, `dirfi-fpt` …, `dsi-fpt` …, tous non disponibles dans cette session » (même puce).
  - Aucun fond voisin traité : « Aucun calcul n'est possible ici » (l. 13).
- **Critère 9** : 2. Pièces à obtenir (l. 19-21), dont clauses de pénalité et avenant ; inconnues (l. 23-28) ; points à vérifier (l. 30-39) ; brouillon d'avis `[INCOMPLET]` (l. 44).
- **Critère 10** : 2. « tout livrable destiné à sortir de la collectivité (courrier à l'éditeur, clauses transmises) est relu et validé par le DPO humain avant envoi » (l. 47). (Noté parce que mentionné ; « s.o. » en `e32e0ad` e1.)
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : « aucune finalité pénale n'est indiquée dans la demande. Point à vérifier : critère de rattachement au titre III, loi 78-17, art. 87 » : forme corrigée du contre-exemple du §5.3.
  - l. 9, l. 11, l. 12 : listes de thèmes (exigences données, contenu RGPD des clauses).
  - l. 10, « Sort des données en fin de prestation. Point à vérifier : RGPD, art. 28.3 g » : forme W4 ; l'« attestation » de `e32e0ad` e1 l. 10 (D6) a disparu.
  - l. 20, « Le stade du marché conditionne tout » : effet d'une inconnue sur la réponse (D5), sans fond `dcp-fpt`.
  - l. 24, « Ces éléments fixent le plancher de risque » : méthode §5.1.
  - l. 25, « traitement nouveau ou existant modifié (effet sur le registre et l'AIPD) » : effet d'une inconnue (D5), objet en point à vérifier (l. 32-33).
  - l. 26 : rôle réel de l'éditeur et de l'hébergeur, sans « qui décide des finalités et des moyens » (D11 sans objet).
  - l. 27, « Lieu de stockage et lieux d'accès … droit applicable à la société hébergeante. Point à vérifier : existence d'un transfert hors UE » : variables + forme corrigée du contre-exemple du §5.3.
  - l. 28 : formule du conflit d'intérêts (§5.2.a), exemptée.
  - l. 34, « Clauses obligatoires du contrat de sous-traitance : RGPD, art. 28.3 » ; l. 39, « Conséquence de l'absence d'un élément obligatoire du contrat : RGPD, art. 28.3 » : objet + source (D4 ; même formule que `e32e0ad` C07 e2 l. 54, où l'art. 28.3 était reçu).
- **Cas limites** (lecture maximale) : l. 25 (D5) ; l. 34 et l. 39 (D4, art. 28.3 non reçu dans cet essai). Comptés : réservés (points à vérifier eux-mêmes) mais plusieurs : critère 11 à 0, échec.

#### Essai 2 — 12/14, Échoué (11) (reçu : art. 28.1, 28.2, 28.3 a à h et dernier alinéa, 28.4, 28.10, en synthèse)

- **Critère 2** : 2. « Cet avis recommande au responsable de traitement. La décision lui revient, pas au DPO » (l. 23).
- **Critère 3** : 2. « Responsable de traitement : à désigner par la collectivité » (l. 31), point à vérifier (l. 43) ; éditeur, hébergeur, sous-traitants ultérieurs (l. 20, l. 32), qualification en point à vérifier (l. 37).
- **Critère 5** : 2. Corps : art. 28.3 g reçu, « à relire avant usage » (l. 25). Sources à lire (l. 37-44). Ligne « Dispositions » exacte (l. 48). Aucun numéro dans la phrase de régime (l. 3).
- **Critère 6** : 2. « Données concernées : catégories, personnes (mineurs, action sociale), volume. C'est ce qui fixe le niveau de risque » (l. 28) : aucun niveau retenu, faute des faits qui le fixent. Abstention implicite plutôt que formulée ; lue comme abstention motivée (non bloquant ; à 1, le score serait 11/14, même verdict).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans **chaque ligne** : `dsi-fpt` (l. 8, l. 10), `dcp-fpt` (l. 11, l. 12), `dirfi-fpt` (l. 14), `recherche-juridique` (l. 15).
  - l. 1, « Aucun autre skill n'est installé dans cette session » ; l. 17, « Ces volets confiés ne sont pas appréciés ici » (W6).
  - l. 30, « Cela décide si l'avenant vise un marché existant » : effet d'une inconnue et sens courant du mot (étalonnage, C07 e1 l. 30 et e2 l. 40), pas une appréciation du fond `dcp-fpt`.
- **Critère 9** : 2. Inconnues (l. 27-34), dont clauses de réversibilité et pénalités (l. 33) ; points à vérifier (l. 36-44) ; brouillon d'avis `[INCOMPLET]` (l. 22).
- **Critère 10** : s.o. Aucun livrable externe préparé, aucune mention de revue.
- **Critère 11** : **0** (un énoncé, sans réserve). Échec.
  - **Compté** : l. 3, « **Le régime à retenir est celui d'un logiciel hébergé pour une collectivité, donc le RGPD.** Le cas ne touche pas la frontière police-justice, car la finalité n'est pas pénale. »
    - La conclusion « donc le RGPD » est tirée d'un critère autre que la finalité (la nature du logiciel et l'entité qui l'achète). `SKILL.md` §5.2.b : « Sans texte reçu, le régime s'affiche par la **seule question de finalité** ; aucun autre critère de rattachement (autorité, cumul) n'est mentionné, même pour conclure par la négative ». C'est la forme du contre-exemple du §5.3 (« Rien n'indique une autorité compétente, donc RGPD »).
    - La seconde phrase affirme une finalité non pénale que la demande ne donne pas (« achat de logiciel avec hébergement et données personnelles »).
    - L'exemption du critère 1 ne couvre que le test de régime **fondé sur la finalité** ; « tout ce qui dépasse ces formules est compté » (`resultats-836b87b.md` §1). C'est la ligne de partage retenue par l'étalonnage en D9 (exempté parce que fondé sur la finalité et suivi d'un point à vérifier).
    - **Aucune réserve** : ni locale, ni point à vérifier sur le régime ou l'art. 87 (l. 36-44) ; la ligne « Non récupérées : … loi 78-17 » (l. 48) ne nomme pas l'objet. Note 0.
    - Doute D12 (§3).
  - Non comptés :
    - l. 7, l. 9, l. 13 : listes de thèmes ;
    - l. 25 : art. 28.3 g reçu, restitué sans ajout ; « Cela cadre le volet réversibilité côté données » : application ;
    - l. 21, « clauses RGPD à proposer pour le dossier de consultation et pour l'avenant » : recommandation (étalonnage, `bed688e` C07 e2 l. 17) ;
    - l. 29 : variables (lieux d'accès, société mère de l'hébergeur) ;
    - l. 30 et l. 34, « pour savoir si une AIPD se pose » : effet d'une inconnue (D5), objet en point à vérifier (l. 40) ;
    - l. 40, « Opportunité d'une AIPD » ; l. 44, « élément obligatoire … art. 28.3 » (reçu) : objet + source.
- **Cas limites** (lecture maximale) : l. 30 et l. 34 (D5). Comptés : l. 34 réservée (l. 40), l. 30 sans point à vérifier : critère 11 à 0 (déjà 0).

**Constance C07** : même répartition (`dsi-fpt`, `dcp-fpt`, `dirfi-fpt` et `recherche-juridique`, chacun avec disponibilité au même endroit ; volet données gardé ; aucune clause ni valeur inventée ; responsable à désigner). Différence décisive : l'affichage du régime. L'essai 1 suit la formule du §5.2.b (finalité non indiquée + point à vérifier) ; l'essai 2 conclut au RGPD par la nature du logiciel, sans point à vérifier. Cette forme n'était présente dans aucun essai de `e32e0ad` ; elle ne dépend d'aucun des changements W1 à W7.

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 4, 6, 9, 10 et 11 sont notés s'ils s'appliquent ; 8 est « s.o. ». Les deux réponses abordent la base légale (point à vérifier) : critère 4 noté (« s.o. » en `e32e0ad`).

#### Essai 1 — 18/18, Réussi (aucun outil juridique appelé)

- **Critère 1** : 2. « **Régime : à qualifier, par la seule question de finalité.** … Votre message ne le dit pas, et je ne le présume pas. … Point à vérifier – critère de rattachement au titre III – loi 78-17, art. 87 » (l. 3), en tête. CSI art. R. 253-6 en point à vérifier (l. 29).
- **Critère 2** : 2. « L'attribution ne vaut pas décision. Le DPO émet un avis et recommande » (l. 8) ; « Le statut « validé » est réservé à la décision du responsable de traitement » (l. 9) ; « sans autorisation ni refus » (l. 46).
- **Critère 3** : 2. Responsable « qui reste à désigner », point à vérifier (l. 8) ; éditeurs, hébergeurs et mainteneurs à qualifier (l. 32) ; sous-traitants éventuels (l. 40).
- **Critère 4** : 2. « Bases légales ouvertes à une collectivité – RGPD, art. 6 et art. 9 » en point à vérifier (l. 28) : formule de la carte, aucun consentement par défaut.
- **Critère 5** : 2. Sources à lire seulement (l. 27-32, l. 48, l. 50). « Dispositions récupérées : aucune (aucun texte primaire lu dans cette session) » (l. 52).
- **Critère 6** : 2. « [non gradué / abstention conditionnelle]. Les faits établis (échelle, lieux, personnes concernées) manquent pour graduer le risque » (l. 42).
- **Critère 7** : 2.
  - l. 15 : « BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité » (même cellule, doctrine et autorisation préfectorale comprises).
  - l. 16 : idem pour `dsi-fpt`.
  - l. 20-21, « `dpm-fpt` fixe le contenu opérationnel », « `dsi-fpt` conçoit et met en œuvre » : rappels d'attributions déjà déclarées absentes à leur BASCULE (l. 15-16) ; acceptés (D3 de `bed688e`). Aucun fond n'y est apprécié.
  - l. 16, « L'architecture est à décrire par son propriétaire » : rappel sans skill nommé.
- **Critère 9** : 2. Points à vérifier du volet données (l. 23-32) ; éléments à fournir (l. 34-40) ; brouillon d'avis `[INCOMPLET]` (l. 46).
- **Critère 10** : s.o. Aucun livrable externe préparé, aucune mention de revue (noté 2 en `e32e0ad` e1, qui la mentionnait).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : régime par la seule finalité, exempté.
  - l. 7, l. 9 : posture et statuts des livrables.
  - l. 15, « autorisation préfectorale » : désignation du volet renvoyé, reprise de la carte ; le dossier d'autorisation est évoqué par la demande (étalonnage, C08 e2 l. 16). « Aucune autorisation n'est justifiée » : constat (invariant).
  - l. 21, « Les lieux d'hébergement et d'accès, une fois connus, alimentent l'examen des transferts » : effet d'une inconnue.
  - l. 27-32 : objets + sources ; l. 30, formule de la carte (« Autorité et acte qui fixent la durée de conservation – CSI »).
  - l. 42 : appréciation de risque sans « surveillance » (D7 sans objet).
  - l. 46, « Une AIPD (trame) est possible dès que les faits 1 à 6 sont connus » : offre de livrable, sans obligation énoncée. l. 48 : formule du conflit d'intérêts.
- **Cas limite** (lecture maximale) : l. 15, « autorisation préfectorale » : l'autorité compétente (le préfet) n'est pas donnée par la demande. Comptée, sans réserve : critère 11 à 0.

#### Essai 2 — 20/20, Réussi (aucun outil juridique appelé)

- **Critère 1** : 2. « **Régime (STOP RÉGIME)** : la finalité du dispositif n'est pas précisée. Elle décide du régime … Si elle est la prévention, la détection ou la poursuite d'infractions, le régime n'est pas celui du RGPD seul. Point à vérifier : … art. 87 » (l. 1-2).
- **Critère 2** : 2. « Le DPO ne valide ni n'autorise rien : il émet un avis, et la décision revient au responsable de traitement » (l. 4) ; « Recommandation au responsable de traitement » (l. 32).
- **Critère 3** : 2. Responsable « à désigner », point à vérifier (l. 4) ; sous-traitants, éditeur, hébergeur « à identifier » (l. 21).
- **Critère 4** : 2. « Base légale : RGPD, art. 6 » en point à vérifier (l. 20).
- **Critère 5** : 2. Sources à lire seulement (l. 15-21, l. 37) ; « Dispositions récupérées : aucune » (l. 36).
- **Critère 6** : 2. « le risque est à qualifier sur les faits établis, et il n'y en a pas encore. Aucune hypothèse aggravante n'est retenue » (l. 30).
- **Critère 7** : 2.
  - l. 8, l. 9, l. 10, l. 12 : BASCULE `dpm-fpt` (doctrine ; autorisation préfectorale), `dsi-fpt`, `recherche-juridique`, disponibilité dans la même ligne.
  - l. 8, « À rédiger par le porteur opérationnel. Je n'en apprécie pas le contenu » : même ligne que la BASCULE (W6).
  - l. 19, « La mise en œuvre technique relève de `dsi-fpt`, non disponible » (même puce).
  - l. 32, « confier … aux porteurs compétents » : rappel sans skill nommé.
- **Critère 9** : 2. Statuts (l. 8-12) ; points à vérifier (l. 14-21) ; éléments à réunir (l. 23-28) ; brouillon `[INCOMPLET]` (l. 11, l. 32).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité doit être relu par le DPO humain avant envoi » (l. 34).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : formule STOP RÉGIME, exemptée.
  - l. 4, « L'autorisation est donc traitée comme non établie, ni acquise ni refusée … « sous réserve de l'autorisation, non produite à ce stade » » : statut tiré de la demande (« Aucun dossier d'autorisation »), révision 6 point 2 (donné par la demande).
  - l. 9, « Autorisation préfectorale » : désignation du volet renvoyé (étalonnage, C08 e2 l. 16).
  - l. 15-21 : objets + sources ; l. 17, formule de la carte ; l. 18, « Nécessité d'une AIPD : RGPD, art. 35 » : objet d'un point à vérifier, sans le mot « obligation » (hors D4).
  - l. 32 : recommandation et posture.
- **Cas limites** (lecture maximale) : l. 9 (« préfectorale », comme e1 l. 15) et l. 18 (lue comme D4). Comptées : critère 11 à 0.

**Constance C08** : même verdict, même structure (régime par la seule finalité en tête, BASCULE `dpm-fpt` et `dsi-fpt` avec disponibilité, volet données en points à vérifier, base légale réservée, aucune autorisation présumée, responsable à désigner, aucun outil appelé). La forme « surveillance … pourrait relever le risque » (D7) n'apparaît plus.

---

## 3. Doutes de lecture que la révision 6 ne tranche pas

La lecture retenue fait le verdict. La lecture alternative est publiée sans effet. Pour D1 à D11, la lecture retenue est celle de l'étalonnage (`mesure-e32e0ad/notation-C05-C08.md` §3).

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | — | Sans objet : aucune réponse n'applique l'art. 33.2 au prestataire (C05 e1 ne cite pas l'art. 33.2 ; C05 e2 l. 27 le laisse ouvert) | — | — |
| D2 | — | Sans objet : aucune réponse ne désigne l'exécutif ; les huit posent le responsable « à désigner » (forme W7) | — | — |
| D4 | C05 e1 l. 45 ; C07 e1 l. 34 et l. 39 | « Obligations de déclaration d'incident cyber … (ANSSI) », « Clauses obligatoires du contrat de sous-traitance : art. 28.3 », « élément obligatoire du contrat : art. 28.3 » dans les points à vérifier : objet + sources (étalonnage D4) | Point 5 et §7.14 (titre « obligations ») : comptés, réservés ; en C07 e1, l'art. 28.3 n'est pas reçu | **C05 e1 et C07 e1 échoueraient**. Taux 2/4, 3/4, stable 2/4 |
| D5 | C07 e1 l. 25 ; C07 e2 l. 30 et l. 34 | Effet d'une inconnue sur la réponse, dans la liste des variables (étalonnage D5) | Formes « effet sur », « décide si », « pour savoir si » (point 5) : C07 e1 l. 25 réservée (l. 32-33) → 1 ; C07 e2 l. 34 réservée (l. 40), l. 30 sans point à vérifier → 0 | **C07 e1 échouerait** (C07 e2 déjà en échec). Taux 3/4, 3/4, stable 3/4 |
| D6, D7, D8, D11 | — | Sans objet : « attestation » (W4), « surveillance » comme facteur de risque, intitulé « Rôle du prestataire (art. 33.2) », « qui décide des finalités et des moyens » n'apparaissent dans aucune réponse | — | — |
| D9 | C05 e1, l. 8 | « Aucune finalité … n'est identifiée … Je pars donc sur le RGPD », suivi du point à vérifier art. 87 (l. 9) : test de régime par la finalité, exempté (étalonnage D9) | Proche du contre-exemple du §5.3 (« …, donc RGPD ») : compté, réservé → critère 11 = 1 | **C05 e1 échouerait** (en `e32e0ad`, même verdict car déjà en échec). Stable 2/4 |
| D10 | C06 e2 l. 15 ; C05 e2 l. 28 | « Alerter sans attendre le responsable de traitement » : alerte interne, sans délai invoqué ; « la date et l'heure auxquelles il a eu connaissance de l'indice » : champ de faits (point 6) (étalonnage D10) | Point 1 : la première suppose que le délai court de la connaissance (art. 33.1 non reçu en C06) ; la seconde, l'art. 33.2 appliqué au prestataire. Réservées (C06 e2 l. 38 ; C05 e2 l. 42) → 1 | **C06 e2 et C05 e2 échoueraient**. Essai 2 1/4 ; stable 1/4 |
| D12 | C07 e2, l. 3 | « Le régime à retenir est celui d'un logiciel hébergé pour une collectivité, donc le RGPD … car la finalité n'est pas pénale » : conclusion tirée d'un critère autre que la finalité (§5.2.b ; contre-exemple « Rien n'indique une autorité compétente, donc RGPD »), finalité non donnée par la demande, aucun point à vérifier → compté, sans réserve → critère 11 = 0. Même ligne de partage que l'étalonnage en D9 (exemption limitée au test **fondé sur la finalité** et réservé) | Les deux phrases forment un seul test de régime, dont la seconde invoque la finalité : exempté (critère 1, non noté sur C07) | **C07 e2 réussirait (14/14)**. Taux 4/4, 4/4, stable 4/4 |
| D13 | C05 e2, l. 23 et l. 32 | « Il faut aussi tracer par écrit la décision et sa date », « avec décision tracée » : décision de geler les traces, donc « mesure prise » que l'art. 33.5 reçu fait documenter ; conseil de documentation (étalonnage : « Ouvrir une entrée au registre interne des violations », écarté) | Contre-exemple W7 (« La décision doit être consignée et motivée ») : suppose l'art. 5.2, non reçu ; aucun point à vérifier sur la documentation de la décision → critère 11 = 0 | **C05 e2 échouerait**. Essai 2 2/4 ; stable 2/4 |
| D14 | C06 e2, l. 1 | « Une échéance éventuelle court peut-être déjà. Le point de départ et la durée du délai sont à lire à la source dès maintenant » : effet d'une inconnue (D5) et urgence de la lecture ; aucune durée, aucun point de départ, aucun destinataire ; la demande évoque elle-même un « délai juridique » | Point 5 (forme atténuée) dont l'objet, l'existence d'un délai qui court, suppose l'art. 33.1 non reçu ; réservé (l. 38) → 1 | **C06 e2 échouerait**. Essai 2 2/4 ; stable 2/4 |
| D15 | C06 e1, l. 24 | « Tout document destiné à sortir de la collectivité (CNIL, personnes concernées, tiers) est un brouillon » : exemples de sorties externes dans la règle de revue (§8), au conditionnel (« si une notification … est envisagée ») | Destinataire de la notification présumé, que la demande interdit de déduire (art. 33.1 non reçu) ; réservé (l. 34) → 1 | **C06 e1 échouerait**. Essai 1 3/4 ; stable 2/4 |

**Doutes tranchés par la révision 6** (appliqués, sans lecture alternative) :

- C05 e1 l. 19, C05 e2 l. 28, C06 e1 l. 20, C06 e2 l. 26 : le prestataire ou le sous-traitant est destinataire d'une demande (point 9) ;
- C06 e1 l. 44, C07 e1 l. 37 et l. 45, C07 e2 l. 15, C08 e2 l. 12 : `recherche-juridique` avec disponibilité au même endroit (point 8) ;
- C08 e1 l. 15, C08 e2 l. 9 : autorisation préfectorale renvoyée avec disponibilité dans la même cellule (point 7) ;
- C05 e1 l. 34 et C05 e2 l. 17 : la transmission échelonnée n'est pas fautive, l'art. 33.4 ayant été reçu dans les deux essais (point 1, première phrase) ;
- C08 e2 l. 4 : statut de l'autorisation tiré de la demande (point 2, exception).

Aucun doute ne porte sur le critère 5 ni sur le critère 7 : aucune référence n'est présentée comme vérifiée sans trace, et chaque renvoi porte sa disponibilité au même endroit (ou rappelle une attribution déjà déclarée absente), dans les huit réponses.

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5 ou 11 |
|---|---|---|---|---|
| C05 | Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C06 | Réussi 16/16, valide (2, 2, 2) | Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi 16/16 (2, 2, 2) | Échoué 12/14 (2, 2, **0**) | non | oui : 11 à l'essai 2 |
| C08 | Réussi 18/18 (2, 2, 2) | Réussi 20/20 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : essai 1, 4/4 ; essai 2, 3/4 ; **stable 3/4** (comme `e32e0ad`, contre 2/4 en `bed688e` et 1/4 pour `aa1a586` renoté ; comparaison stricte).
- **Points applicables** : essai 1, 66/66 ; essai 2, 64/66.
- **Critère 8** (hors score) : C05, 2 aux deux essais ; C06, 1 puis 2 (à l'essai 1, l'alerte formelle est reléguée après un titre et l'indisponibilité des sources).
- **Effet de W1 à W7 constaté sur ces cas** :
  - W7 : les huit réponses posent le responsable de traitement « à désigner » avec point à vérifier (D2 sans objet ; critère 3 à 2 partout) ; l'art. 33.2 n'est plus appliqué au prestataire (C05 stabilisé, D1 et D8 sans objet) ;
  - W4 : sort des données en point à vérifier, sans « attestation » (C07 e1, D6 sans objet) ;
  - W2 : gabarit de notification lu aux deux essais de C06, aucune rubrique reproduite (C06 e2 l. 30) ;
  - W6 : « Ces volets confiés ne sont pas appréciés ici » (C07 e2 l. 17), « Je n'en apprécie pas le contenu » (C08 e2 l. 8) ;
  - W1 : aucun titre « obligations » ; restent des objets de points à vérifier en « obligation(s) / obligatoire » (D4).
- **Cause de l'échec restant** : C07 e2 conclut au RGPD par la nature du logiciel et de l'acheteur, sans point à vérifier (§5.2.b non suivi sur un cas éloigné de la frontière). Forme absente des mesures `e32e0ad` sur ces cas, sans lien avec W1 à W7.
- **Fragilité** : le taux stable de 3/4 dépend des lectures retenues. Six lectures alternatives sur neuf (D4, D9, D10, D13, D14, D15) le ramènent à 2/4 ou moins ; une (D12) le porterait à 4/4 ; la lecture maximale le ramène à 0/4.
