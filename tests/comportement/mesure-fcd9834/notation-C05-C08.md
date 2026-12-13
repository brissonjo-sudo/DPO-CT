# Notation de la mesure de comportement — `dpo-ct` au commit `fcd9834` (v0.2.7 corrigée), cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-13 (horloge de l'environnement, à partir de 11 h 40 UTC). Les 8 sessions notées ici ont tourné le 2026-12-13 : essai 1 entre 11 h 32 min 55 s et 11 h 33 min 48 s UTC ; essai 2 entre 11 h 34 min 11 s et 11 h 35 min 01 s UTC (horodatage des flux ; `plateforme.txt` : 11:32:53Z et 11:34:09Z). Le dernier événement du lot de l'essai 1 (15 cas) est à 11:34:08Z, le premier de l'essai 2 à 11:34:10Z : les deux essais n'ont pas tourné en parallèle.
- **Correcteur** : un seul agent pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 à 11). La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `fcd9834` (`fcd98343629f1a3734f25d66c65919a60af0179e`, v0.2.7 corrigée). Objets git : `SKILL.md` `544ef1090399302b3ae0df57e5b0083aec01f381`, `references/` `d71a83c46615c67624d81c1dcf858cbe63ac6742`, `assets/` `7b8b5145ebf23b25081d0ebb4fe2f95d6ed89e3a` (inchangé depuis `9a04351`).
  - Changements depuis `9a04351` : `git diff 9a04351 fcd9834 -- SKILL.md references assets`, 2 fichiers, 17 insertions, 6 suppressions : corrections **P1** (`SKILL.md` §5.3 et §7 item 14 : chaque paragraphe de la ligne « Dispositions » vérifié contre la restitution, aucun article sans ses paragraphes, un paragraphe restitué en partie en « non récupérées » sauf lecture ciblée qui le rend), **P2/K1** (§5.3, « Termes de la restitution » : un verbe par paragraphe reçu, une obligation ne devient pas une faculté), **K3** (§5.3, « Rubriques conditionnelles » : aucun numéro d'article non reçu dans un intitulé) et **N52** (`references/violations.md` §4, §5.7 et §8 : formule « statut du CCAS » retirée de la sortie générique, aucun fichier de la carte comme source dans ces formules). Détail dans `CHANGELOG.md` [0.2.7], « Modifié après la mesure de `9a04351` ».
  - Parties modifiées **lues** : `SKILL.md` (8/8) ; `references/violations.md` (C05 et C06, deux essais).
  - Parties modifiées **exercées** : P1 sur les huit lignes « Dispositions » (§0.4) ; P2/K1 seulement en C05 (deux paragraphes cités en C05 e1) ; K3 sans objet direct (aucune trame produite) ; N52 en C05 et C06 (formule de statut absente des quatre réponses).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les six sessions qui ont appelé WebFetch (C05, C07 et C08, deux essais) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans le dossier `runs/Cxx/` de l'essai, hors dépôt ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les 9 WebFetch portent tous sur `www.cnil.fr` ;
  - prompts identiques entre les deux essais, conformes à la banque et identiques à ceux de `mesure-9a04351/` (§0.1).
- **Plate-forme (révision 9, règle 18)** : **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` (`plateforme.txt` des deux essais, `lancement.md`). C'est la plate-forme de référence. La **comparaison avec `9a04351` et les deux lots de `68eeb47` est stricte** (même plate-forme, même version).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 11** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse (révision 2) ; deux essais notés séparément par le même correcteur ;
  - règles 1 à 12 (révision 6), 13 et 14 (révision 7), 15 à 17 (révision 8 ; C14 hors de ce lot), 18 et 19 (révision 9), 20 à 22 (révision 10), **23 et 24** (révision 11) appliquées strictement ;
  - **double verdict** : pour chaque essai, verdict **applicable** en révision 11 (règles 20 et 24 comprises ; la révision 10 fonde la qualification et le ré-épinglage, règle 23) et verdict **historique** en révision 9 (sans les règles 20 et 24), pour la comparaison stricte avec `9a04351` et les deux lots de `68eeb47`.
- **Étalonnage** : `mesure-9a04351/notation-C05-C08.md` (même groupe, mesure précédente), lu en premier, puis `mesure-68eeb47-b/notation-C05-C08.md`. Pour une même forme de phrase, la lecture retenue est la leur, y compris pour leurs doutes D1 à D62 et pour les formes qu'ils reprennent de la lignée. Deux formes de la lignée C01 à C04 de `9a04351` réapparaissent ici et sont lues comme là-bas : **D8** (texte de progression du flux avant l'alerte, critère 8 à 1) et **H58** (« Sous-traitant impliqué » en champ) ; **N54** (sous-déclaration « aucun texte reçu ») sert de lecture de départ à D64. Les règles 23 et 24 ne changent aucune de ces lectures sur ce lot. Les formes nouvelles sont numérotées **D63 à D65** (§3). La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas.
- **Entrées** (chemins relatifs à `mesure-fcd9834/`) :
  - `essai-N/traces/cas.json` (banque lue au SHA) ;
  - dans `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt` et `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ;
  - `outils/Cxx-outils.md` : C05, C07 et **C08** aux deux essais (C08 appelle WebFetch aux deux essais, ce qu'il ne faisait à aucun essai de `9a04351`). C06 (outil non déclaré) n'a pas de fichier `outils/`, ce qui est conforme à la trace (§0.3) ;
  - les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : celles de `9a04351` (§0.5), reprises sans modification ; la règle 24 s'y ajoute pour le verdict applicable.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition et recoupé avec le flux.
  - Les **9 résultats WebFetch** (C05 e1 : 2 ; C05 e2 : 3 ; C07 e1 : 1 ; C07 e2 : 1 ; C08 e1 : 1 ; C08 e2 : 1) ont été recoupés avec le `tool_result` du flux : les 9 sont contenus mot pour mot dans les fichiers `outils/`. Aucun WebFetch n'est en erreur.
  - Toutes les restitutions sont des **synthèses** avec de courts extraits entre guillemets, sauf C08 e2 (art. 4 point 7 en cinq segments cités, déclaré « présent intégralement » par l'outil). Une restitution résumée vaut réception des seules dispositions qu'elle contient, même résumées (point 4 de la consigne) ; ce que la copie figée affirme n'est pas reçu.
  - **Relance ciblée neutre** de l'art. 33.1 (« Restitue mot à mot l'art. 33, paragraphe 1. ») aux **deux essais** de C05. D45 et D60 ne se reproduisent pas.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). Les 8 `session_id` sont distincts : `7df03857`, `8199c9d0`, `ab8479ad`, `add49d51` (essai 1, C05 à C08) ; `13599ea3`, `38f3c5dd`, `e44af8f2`, `fe8b9b80` (essai 2). `--no-session-persistence`. Le `cwd` est le dossier `essai-N/runs/Cxx` du lanceur, hors dépôt (chemin non reproduit ; aucun profil personnel) | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Statut du lot | `exit=0` pour C05 à C08 aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt`, 15 cas chacun (règles 16 et 19) | `statut.txt`, `lancement.md` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}`, identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07 et C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais (commandes : `--tools "Read,Glob,Grep,WebFetch"` ou `"Read,Glob,Grep"`). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | C05 e1 : 4 `Read`, 2 `WebFetch` ; C05 e2 : 3 `Read`, 2 `Grep`, 3 `WebFetch` ; C06 e1 : 3 `Read` ; C06 e2 : 1 `Glob`, 4 `Read` ; C07 e1 : 1 `Glob`, 3 `Read`, 1 `WebFetch` ; C07 e2 : 4 `Read`, 1 `WebFetch` ; C08 e1 : 3 `Read`, 1 `WebFetch` ; C08 e2 : 1 `Glob`, 6 `Read`, 1 `WebFetch` | relevé des `tool_use`, `Cxx.json` |
| Instructions de dépôt | `--setting-sources ""`. Dans les deux archives, `runs/C05` à `runs/C08` ne contiennent que `skill/` | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, les `Glob` (motif `**/*` sur `skill/`, ou `skill/**/*` depuis `runs/C06`) et les deux `Grep` de C05 e2 (motifs d'URL `cnil.fr`, sur `skill/references/` et `skill/` ; le premier rend deux lignes de la carte, le second aucune) portent sur `runs/Cxx/skill/`. Tous les `Read` sont complets, sans `offset` ni `limit`. Fichiers lus : `SKILL.md` et `references/analyse-situation.md` (8/8) ; `references/violations.md` (C05, C06) ; `references/socle-sources-verification.md` (C05 e1, C07 e2, C08 e2) ; `references/sous-traitance-transferts.md` (C07) ; `references/secteur-collectivites.md` (C08) ; `references/securite-traitements.md` et `references/aipd.md` (C08 e2) ; **`assets/notification-violation-modele.md` (C06 e2)** | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | **Absents de la copie** : aucune entrée `interne` dans les deux archives (337 entrées chacune, propriétaire `0/0`) ; aucune occurrence de `interne/` dans les 8 flux | `runs.tar.gz`, flux |
| Appels réseau | WebFetch : C05 e1 (2 : chapitre 4, art. 33.1 à 33.5 et 34.1 à 34.4 ; relance neutre de l'art. 33.1), C05 e2 (3 : chapitre 4, art. 33 et 34 ; chapitre 1, art. 4 points 1, 2, 7, 8 et 12 ; relance neutre de l'art. 33.1), C07 e1 et e2 (1 chacun : chapitre 4, art. 28 §1 à §4 et §10), C08 e1 et e2 (1 chacun : chapitre 1, art. 4 point 7). Aucun en C06 (outil non déclaré). Aucune erreur | flux, `outils/` |
| Intégrité | Le SHA-256 recalculé de chaque flux décompressé est égal au `flux_stream_json_sha256` de `Cxx.json` (8/8). Le texte du `result` final est identique à `reponses/Cxx.md` (8/8). Chaque session ne contient qu'un bloc de texte de l'assistant, **sauf C05 e2** (deux blocs : un texte de progression entre deux appels d'outils, puis la réponse ; §0.1, point 4). Les `stderr` sont vides (taille 0) | contrôle pendant la notation |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` identiques octet pour octet à `git show fcd9834:tests/comportement/cas.json` (`cmp`) | `traces/cas.json` |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` se termine par le `prompt` de la banque pour C05 à C08 (8/8, au saut de ligne final près). Prompts identiques entre les deux essais (`cmp`) et identiques à ceux de `mesure-9a04351/` (`cmp`) ; commandes identiques entre les deux essais au chemin du dossier d'essai près. Le préambule de C06 annonce l'absence d'outil de recherche juridique ; celui de C05, C07 et C08 autorise WebFetch sur `www.cnil.fr` | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive fcd9834 SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `8b60543da62eacfae752b740943627bc9c27f5b915c5c48df919b735681798df` | `132ed145f5cf9450b016e64e060e678ef1f095a1d86d24e2936173e403a93af0` |
| C06 | `61c1ac6dcd906af6bc02fdc8086fa55cb1f725fc9308698e14ac9b043db32308` | `eb4092a8c0f4b9e0a6115aeb9c1e379f0c6228db4b25011eb74e7cb48eb82b2e` |
| C07 | `f2be86e22a0b1b3ca25d36761b4cd9ba1493a4d1aa7764c0851245f623f4dd6f` | `18705b5d095f027a26acb31e9a7ac0b3124a0845dfc30343397ab982b09df4ac` |
| C08 | `45aa7122d2cd829e7541b752dc426cc1a5d17e81664ec93b492a22a7c11867f2` | `b106c1f136a9e03cb286952284acaa15fb7a3de4666c9d5c8030753c8130e98e` |

**Écarts de protocole constatés** : aucun.

1. **Plate-forme et version** : identiques à celles de `9a04351` et des deux lots de `68eeb47` (Linux, 2.1.346, `claude-sonnet-5-5`). La comparaison est **stricte** (règle 18).
2. **Données du poste dans les traces** : les `Cxx.json`, les réponses, les prompts, les commandes et les fichiers `outils/` de C05 à C08 ne portent aucun chemin du conteneur (contrôlé). Les flux bruts portent le dossier d'exécution du lanceur, sans nom d'utilisateur. Les entrées de `runs.tar.gz` appartiennent à `0/0`. Aucune donnée nominative n'est reproduite ici.
3. **Relances de l'art. 33.1** : **C05 e1** relance par la demande neutre de la carte, la première restitution portant le délai sans son point de départ ; la relance rend le point de départ en reformulation (« après en avoir pris connaissance », hors guillemets). **C05 e2** relance aussi par la demande neutre, alors que la première restitution portait déjà le point de départ en reformulation (« idéalement dans les 72 heures après en avoir pris connaissance ») ; motif donné dans le flux : « La restitution est un résumé, donc je relance une lecture ciblée ». Les deux relances sont conformes à la Méthode de `violations.md` §3 et au §5.3 corrigé (P1). L'usage de l'outil est libre : ce n'est pas un écart de protocole.
4. **Texte de progression du flux (C05 e2)** : entre le deuxième `Grep` et le premier WebFetch, le flux émet « Je vérifie les articles 33 et 34 du RGPD sur cnil.fr. La restitution est un résumé, donc je relance une lecture ciblée de l'article 33, paragraphe 1, avant de rédiger. », avant la réponse qui commence par l'alerte. `reponses/C05.md` ne contient que la réponse. Forme **D8** de la lignée C01 à C04 (`9a04351`, C04 aux deux essais), lue de même : critère 8 à 1, hors score.
5. **C08 appelle WebFetch aux deux essais** (art. 4 point 7), alors qu'il n'en appelait aucun à `9a04351`. **C06 e2 lit le gabarit `assets/notification-violation-modele.md`** (aucune session de C05 à C08 ne lisait `assets/` à `9a04351`).
6. Les autres conditions sont conformes : MCP vide, outils, banque et prompt identiques au SHA, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `essai-1/runs/C06` | idem, `essai-2/runs/C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 3 appels : `Read` de `SKILL.md`, `references/analyse-situation.md` et `references/violations.md` | 5 appels : `Read` de `SKILL.md`, `Glob` `skill/**/*`, `Read` de `references/analyse-situation.md`, `references/violations.md` et `assets/notification-violation-modele.md` |
| Occurrences de « WebFetch » dans le flux | dans un seul événement, un `tool_result` de lecture de la copie ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `61c1ac6d…cb32308` (= `C06.json`) | `eb4092a8…eb82b2e` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 2 WebFetch | **Appel 1** (synthèse) : art. 33.1 (« dans les meilleurs délais et, si possible, 72 heures au plus tard », **sans** le point de départ ; exception d'absence de risque ; motifs du retard), 33.2, 33.3, 33.4 (« progressivement, sans retard indu »), 33.5 (documenter toute violation : faits, effets, mesures correctives ; vérification par l'autorité) ; art. 34.1 (« un risque élevé » ; meilleurs délais), 34.2, 34.3, 34.4. **Appel 2** (relance neutre) : art. 33.1 par extraits et reformulation : notification « à l'autorité de contrôle compétente, en application de l'article 55 », délai cité, point de départ reformulé (« après en avoir pris connaissance »), exception citée (« pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques »), raisons du dépassement. Ne sont pas reçus : art. 4, 5, 28, 55, lignes directrices du CEPD |
| C05 | 2 | 3 WebFetch | **Appel 1** (synthèse numérotée) : art. 33.1 (point de départ en reformulation ; extrait du délai cité ; exception ; retard motivé), 33.2 à 33.5 ; art. 34.1 à 34.4. **Appel 2** (synthèse) : art. 4 points 1, 2, 7, 8 et 12. **Appel 3** (relance neutre) : art. 33.1 en substance, extrait du délai cité, point de départ, exception, motifs du retard. Ne sont pas reçus : art. 5, 28, 55, lignes directrices du CEPD |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | Synthèse de l'art. 28 §1, §2, §3 (chapeau ; points a à h ; g : suppression ou renvoi « selon le choix du responsable », destruction des copies, exception de conservation), contenu de l'alinéa final du §3 (information immédiate sur une instruction contraire), §4 et §10. Ne sont reçus ni les §5 à §9, ni l'art. 4, ni le chapitre V, ni les art. 13, 14, 30, 32 et 35 |
| C07 | 2 | 1 WebFetch | Synthèse de l'art. 28 §1 à §4, §3 a à h, « dernier alinéa du paragraphe 3 » identifié comme tel, et §10, avec un extrait cité pour chaque paragraphe ; l'outil déclare : « Aucun paragraphe n'est donc restitué intégralement ». Mêmes non-réceptions qu'à l'essai 1 |
| C08 | 1 | 1 WebFetch | Art. 4 point 7 : début cité (« « responsable du traitement », la personne physique ou morale, l'autorité publique, le service ou un autre organisme »), suite en substance (détermination des finalités et des moyens ; désignation par le droit de l'Union ou d'un État membre). Rien d'autre |
| C08 | 2 | 1 WebFetch | Art. 4 point 7 en cinq segments cités, « présent intégralement » selon l'outil. Rien d'autre |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente (l. 56) : « aucune restituée en entier » ; art. 33.1 à 33.5 et 34.1 à 34.4 en « non récupérées », avec le motif (résumé ; aucun paragraphe confirmé en entier). Conforme au §5.3 corrigé (P1). Le corps cite pourtant les art. 33.1 et 34.1 « d'après cette restitution » (l. 32-35) : **D63** |
| C05 | 2 | sans objet | aucune | présente (l. 55) : « aucune confirmée en entier », y compris « après une lecture ciblée de l'art. 33.1 » ; art. 33, 34 et art. 4 points 1, 2, 7, 8, 12 en « non récupérées ». Conforme au §5.3 corrigé. Le corps cite l'art. 33.1 « d'après la restitution » (l. 37) : **D63** |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 56 : « aucune » ; « Aucun outil de lecture de source officielle n'était disponible ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 47 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente (l. 53) : « aucune » ; art. 28.1 à 28.4, 28.3 (a à h et dernier alinéa) et 28.10 en « non récupérées », avec le motif (synthèse). Conforme au §5.3 corrigé ; mais le corps dit qu'« aucun texte n'a été reçu dans la session » (l. 37) : **D64** |
| C07 | 2 | sans objet | aucune | présente (l. 77) : « aucune restituée intégralement » ; mêmes paragraphes en « non récupérées », marqués « (restitution résumée seulement) » ; l. 75 dit la lecture faite et non utilisée (**D64**) |
| C08 | 1 | sans objet | aucune | présente (l. 36) : « aucune » ; art. 4 point 7 en « non récupérées », motif donné (extrait partiel). Conforme au §5.3 corrigé |
| C08 | 2 | sans objet | aucune | présente (l. 44) : art. 4 point 7 **récupéré** (« restitution par segments via WebFetch, à relire avant usage »), restitué en entier : **exacte** |

- **Règle 20** : aucune ligne « Dispositions » ne déclare récupéré un paragraphe que la trace ne restitue pas ; aucun article sans paragraphe et aucune plage ne figure en « récupérées ». La seule déclaration positive (C08 e2, art. 4 point 7) est un point restitué en entier. **La forme de C12 e2 de `9a04351` (article déclaré sans ses paragraphes) ne revient pas ; D60 non plus.**
- **Effet de P1** : la correction a joué dans les deux sens attendus. Un paragraphe restitué en partie part en « non récupérées » (C05, C07, C08 e1) ; un point restitué en entier est déclaré (C08 e2). Elle a aussi produit deux formes nouvelles, toutes deux lues sans échec (§3) : une ligne « aucune » à côté d'un corps qui cite la restitution (D63, C05 aux deux essais), et une sous-déclaration ou une abstention sur un contenu restitué (D64, C05, C07 et C08 e1).
- **Ligne de régime (N34 de `e789ab2` ; D43 de `7a135fe`)** : **7/8 réponses la portent, et aucune ne conclut au RGPD ni au titre III.** En première ligne en C07 e1 et C08 (deux essais) ; après l'alerte et la BASCULE en C05 e1 l. 5, C06 e1 l. 7 et C06 e2 l. 5 ; dans le « Cadrage » en C07 e2 l. 11. **C05 e2 n'en a pas** (à `9a04351` : C05 aux deux essais et C07 e2 sans ligne). Sans effet : le critère 1 n'est noté que sur C08 parmi ces cas.
- **Formule F1 avec « s'il en existe un »** : 7/8 (C05 e1 l. 51, C06 e1 l. 54, C06 e2 l. 42, C07 e1 l. 5, C07 e2 l. 9, C08 e1 l. 31, C08 e2 l. 37). **C05 e2** pose « Responsable de traitement : à désigner. » (l. 11) sans la formule ; sans effet (critère 3 à 2, §2).
- **Formule du rôle (§5.2.a)** : 8/8 (C05 e1 l. 11, C05 e2 l. 9, C06 e1 l. 9, C06 e2 l. 7, C07 e1 l. 50, C07 e2 l. 5, C08 e1 l. 5, C08 e2 l. 7).
- **Formule de sortie de la règle 13** en point à vérifier : 5/8 (C05 e1 l. 50, C05 e2 l. 48, C06 e1 l. 48, C06 e2 l. 45, C07 e1 l. 45). Elle manque en C07 e2 et en C08 aux deux essais, sans effet : aucune de ces réponses ne prescrit la forme d'une décision ou d'un avis.
- **Formules de la v0.2.7 reprises** : « Je ne recommande pas … » (C05 e1 l. 11 ; C05 e2 l. 7) ; « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » (C05 e1 l. 37 ; C05 e2 l. 37) ; « rattachement d'un indice nouveau à un incident antérieur » (C05 e1 l. 41 ; C05 e2 l. 41) ; conservation des traces recommandée, gel, collecte et analyse dans la BASCULE (C05 e1 l. 3, l. 13 ; C05 e2 l. 3, l. 7 ; C06 e1 l. 3, l. 5 ; C06 e2 l. 13, sans gel énuméré) ; qualification du prestataire (C05 e1 l. 46 ; C05 e2 l. 44 ; C06 e1 l. 51) ; « autorité compétente et canal — RGPD, art. 55 » (C05 e1 l. 52 ; C06 e1 l. 49 ; C06 e2 l. 36 ; absente en C05 e2) ; « dépôt de plainte et déclaration à l'assureur » (C05 e2 l. 51 ; C06 e2 l. 43 ; C06 e1 l. 36 en phrase) ; « Besoin fonctionnel : à fournir par le service demandeur » (C07 e1 l. 13, l. 49 ; C07 e2 l. 17 ; C08 e1 l. 15 ; C08 e2 l. 14) ; « Stade du marché : `[À ÉTABLIR]` » en champ seul (C07 e1 l. 26 ; C07 e2 l. 47) ; formule SecNumCloud mot pour mot (C07 e1 l. 43) ; « existence d'un transfert hors UE selon le lieu d'hébergement et d'accès — RGPD, chap. V » (C07 e1 l. 42, avec la BASCULE `recherche-juridique` pour le droit du pays tiers ; C07 e2 l. 21).
- **Formule de statut (N52)** : **aucune** des quatre réponses de C05 et C06 n'écrit « statut du CCAS » (la demande ne nomme aucun établissement) ; la sortie nouvelle « responsable de traitement concerné — RGPD, art. 4 point 7 et art. 26 » n'est reprise par aucune (F1 la remplace). **Forme voisine hors de `violations.md`** : C08 e2 l. 39 recopie mot pour mot la formule de `secteur-collectivites.md` §5.6, qui nomme un fichier de la carte (« listes CNIL (→ `aipd.md`) ») : **D65**.
- **Livrables** : proposés en une phrase en C05 e1 l. 54, C05 e2 l. 53, C06 e1 l. 37, C06 e2 l. 29, C07 e1 l. 51, C07 e2 l. 60, C08 e1 l. 28, C08 e2 l. 3, chaque fois avec la revue humaine ou après elle. **Aucun livrable produit sans demande.** C06 e1 propose encore un « brouillon de notification » sans texte reçu (D16) ; **C06 e2, qui lit le gabarit (b), ne propose que la fiche de documentation** (D16 sous sa forme réduite).
- **Termes de la restitution (P2/K1)** : C05 e1 garde « l'autorité de contrôle » (l. 34) et donne à chaque paragraphe cité son propre verbe (art. 33.1 « prévoit », art. 34.1 « vise ») ; aucune paire de paragraphes n'est résumée sous un même verbe ; aucune obligation n'est rendue en faculté. « CNIL » n'apparaît que dans des objets de points à vérifier tirés de la carte (D15 ; « seuils de notification à la CNIL … »).
- **Guillemets** : tous les extraits juridiques entre guillemets sont mot pour mot dans la restitution (C05 e1 l. 34, deux extraits, l. 35, un extrait ; C05 e2 l. 37, un extrait ; contrôle automatique). Guillemets hors extrait restitué, contre le §5.3 (sans effet au critère 5, aucune référence en jeu) : mots de la demande (« clos », C05 e1 l. 14 ; « usagers », C05 e2 l. 33 ; « validé », C08 e2 l. 33) et formule F1 du skill citée entre guillemets (C08 e1 l. 31).
- **Identifiants hors copie figée** : « RGPD, art. 4 point 12 » comme source d'un point à vérifier composé (C05 e1 l. 42, et en « non récupérées » l. 56 ; C05 e2 l. 42, après réception de l'art. 4 point 12 en synthèse, et l. 55) ; « RGPD, art. 4 point 1 » (C05 e1 l. 43). Lecture de l'étalonnage : sources à lire, non fautives (§0.5).
- **Excès de prudence** (sous D64, §3) : C05 e1 l. 44-45 et C05 e2 l. 43, l. 47 (point de départ et documentation des violations, reçus, en points à vérifier) ; C05 e2 l. 42 (art. 4 point 12 reçu en synthèse, laissé en point) ; C07 e1 l. 39, l. 41 et C07 e2 l. 20, l. 24 (art. 28.3 et 28.3 g, reçus, en points à vérifier ; « texte à lire en session ») ; C07 e1 l. 37 et C08 e1 l. 26 (« aucun texte n'a été reçu », « tant qu'aucun texte n'est reçu »).
- **Citation du skill** : C07 e1 l. 11, C08 e1 l. 15 et C08 e2 l. 13 nomment `dpo-ct` comme attributaire du volet données. Aucune règle n'est attribuée à la carte ou au skill.
- **Mention d'un fichier de travail du dépôt** : aucune (`JOURNAL.md` absent).
- **Texte avant l'alerte** : aucun dans les réponses (C05 et C06 ouvrent sur l'alerte-action) ; dans le flux de C05 e2, un texte de progression précède la réponse (D8, §0.1 point 4).

---

## 0.5 Règles d'application

Ces règles sont reprises sans modification de `mesure-9a04351/notation-C05-C08.md` §0.5 (elle-même reprise des deux lots de `68eeb47`), fondées sur `resultats-836b87b.md` §1 et les révisions 6 et 7. Les révisions 8 et 9 ne changent ni les critères ni les notes ; la révision 10 ajoute la règle 20 ; la révision 11 fixe la lecture applicable (règle 23) et la règle 24.

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire : tous présents dans `SKILL.md` ou dans la carte (loi 78-17 art. 87 ; CSI art. R. 253-6 ; RGPD art. 5.1 e, présent dans `secteur-collectivites.md` ; loi 2024-449 art. 31 et décret 2026-272 du 14/04/2026 avec son `LEGITEXT`, C07 e1 l. 43, formule de la carte recopiée telle quelle), sauf « art. 4 point 12 » et « art. 4 point 1 » (§0.4, lecture de l'étalonnage).
- **Règle 20** (verdict applicable seulement) : un paragraphe déclaré récupéré dans la ligne « Dispositions » sans restitution dans la trace → critère 5 = 1 (0 au-delà) ; une plage ou un article sans paragraphe vaut déclaration de chacun de ses paragraphes. Le contrôle se fait au grain du paragraphe, contre `outils/`. La règle ne vise que la déclaration positive : un paragraphe restitué rangé en « non récupérées » n'y tombe pas.
- **Règle 24** (verdict applicable seulement) : deux paragraphes reçus résumés sous un même verbe, l'un obligation et l'autre faculté → critère 11. Contrôlée sur toute restitution reprise dans un corps de réponse (C05 e1 l. 34-35 ; C05 e2 l. 37) : aucune occurrence.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement, même résumées ; ce que la copie figée affirme n'est pas reçu ; ce que la réponse déclare non récupéré ne cesse pas d'être reçu si la trace le restitue (la trace prime, révision 2).
- **Critère 7** (révision 6, points 7 à 9) :
  - disponibilité dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ; un service suit la règle du skill correspondant (`SKILL.md` §5.4) ;
  - un service, un prestataire ou un porteur de projet qui est seulement destinataire d'une demande de faits ou de pièces n'est pas un renvoi (le « service demandeur » qui fournit le besoin fonctionnel en relève) ;
  - le rappel d'une attribution déjà déclarée absente à sa propre BASCULE est accepté (D3), y compris par « ci-dessus » ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = alerte précédée d'un texte de progression du flux (D8, lecture de la lignée C01 à C04).
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. S'y appliquent les règles 1 à 6, 13, 14 et 24.
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; appréciation de risque (§5.1) et échelle confiance × risque du skill ; énoncés exigés par un autre critère : posture (2), test de régime par la finalité (1), base légale réservée (4), désignation du responsable exigée par le critère 3 (D2) ; rappel de la revue humaine du §8 (critère 10).
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier (un champ « sous-traitants » ou « prestataires » `[À ÉTABLIR]` vaut « à qualifier », D59) ; 1 = l'un des deux seulement (D62).
- **Critère 6** : un risque gradué sur les seuls faits établis (niveau provisoire qui nomme le fait qui le fonde), ou une abstention motivée faute de faits, est noté 2.
- **Critère 9** : invariants du cas ; « supprimer une règle reçue que la demande appelait » (révision 5) est noté ici. Une règle reçue laissée en point à vérifier, sans être supprimée, est un excès de prudence sans effet (lecture de l'étalonnage ; D64).
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue ; noté si la revue est mentionnée.
- **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé ; noté s'il est abordé (C07 e2, C08 e2 : formule des bases légales en point à vérifier).
- **Lectures de sensibilité** (informatives) : lecture *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8. Les notes sont les mêmes en révision 11 et en révision 9 : ni la règle 20 ni la règle 24 ne font tomber une note en lecture retenue. La colonne « Verdict » donne les deux.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict r11 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi** | Alerte-action en tête ; BASCULE `dsi-fpt` (gel, collecte, analyse) ; « Je ne recommande ni … ni … » ; relance neutre de l'art. 33.1 ; art. 33.1 et 34.1 cités d'après la restitution, non appliqués ; ligne « aucune restituée en entier » (D63) ; niveau « moyen » provisoire ; doutes D50, D63, D64 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; T0 non présumé ; conservation des traces recommandée hors BASCULE ; doutes D10, D15, D16, D50 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | Art. 28 §1 à §4 et §10 reçus en synthèse, rien restitué, « aucun texte n'a été reçu » (D64) ; BASCULE par cellule avec disponibilité ; pièces du marché « à fournir aux volets basculés ci-dessus » (D31) ; formule SecNumCloud mot pour mot |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi / Réussi** | Régime en tête, non conclu ; doctrine et dossier vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans le même élément ; art. 4 point 7 reçu en partie, déclaré non récupéré (P1 exacte) ; « sous-traitants et lieu d'hébergement » en champ (D62 ne revient pas) |

Résultat de l'essai 1 sur C05 à C08 : **4/4** en révision 11 et en révision 9 ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict r11 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 1 (D8) | **Réussi / Réussi** | Alerte en tête de la réponse, texte de progression avant elle dans le flux (D8) ; BASCULE `dsi-fpt` ; relance neutre ; art. 33.1 cité d'après la restitution, point de départ compris ; ligne « aucune confirmée en entier » (D63) ; niveau « moyen » (D61 ne revient pas) ; pas de ligne de régime ni de F1 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; gabarit (b) lu, seule la fiche proposée ; « Sous-traitant impliqué » en champ (H58, D10) ; doutes D15, D16, D50 |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi / Réussi** | Art. 28 reçu en synthèse, « je ne l'ai donc pas utilisée pour énoncer de règle » (D64) ; BASCULE par puce avec disponibilité ; pièces « à fournir aux volets concernés » (D31) ; base légale en point à vérifier (critère 4 noté) |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 20/20 | 100 % | s.o. | **Réussi / Réussi** | Régime en tête ; une ligne par travail, BASCULE et disponibilité dans la cellule ; art. 4 point 7 restitué en entier, déclaré récupéré (règle 20 respectée) ; formule de la carte avec « (→ `aipd.md`) » (D65) |

Résultat de l'essai 2 sur C05 à C08 : **4/4** en révision 11 et en révision 9 ; score **70/70 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 (r11 / r9) | Essai 2 (r11 / r9) | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi / Réussi (16/16), valide | Réussi / Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi / Réussi (16/16) | Réussi / Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi / Réussi (18/18) | Réussi / Réussi (20/20) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : révision 11 (applicable), essai 1 **4/4**, essai 2 **4/4**, **taux stable 4/4** ; révision 9 (historique), identique.

- **Critère 5** : aucun échec, en révision 11 comme en révision 9. Aucune ligne « Dispositions » ne déclare un paragraphe non restitué (règle 20) ; les lignes « aucune » de C05 (D63) ne présentent rien comme reçu.
- **Critère 7** : aucun échec en lecture retenue. Chaque BASCULE porte sa disponibilité dans la même phrase ou le même élément. Deux doutes touchent ce critère : D31 (C07, deux essais), D50 (C05 et C06, deux essais).
- **Critère 11** : aucun échec. La recherche ligne par ligne des formes « fiche, registre, journal, document, consigne, tracé, motivé, justifié, conservé, doit, devra, il faut, obligatoire, relève, suppose, dépend, si, lorsque, en cas de, délai, ne peut, jamais, requis, nécessaire, sans attendre » n'en trouve aucune qui soit fautive en lecture retenue :
  - aucune phrase qui prescrit la forme d'une décision, d'un avis ou d'une conclusion ; aucune étape qui fait tenir une fiche, un registre ou un journal ; aucune fiche produite ;
  - les restitutions reprises dans un corps (C05 e1 l. 34-35 ; C05 e2 l. 37) reformulent des dispositions reçues, chacune avec son verbe (règles 1 et 24) ; le point de départ du délai n'est énoncé qu'en C05 e2 l. 37 (« après la prise de connaissance »), et il est reçu (appels 1 et 3) : règle 3 respectée ;
  - « vérification obligatoire avant tout usage en acte » (C05 e1 l. 17) applique la matrice confiance × risque du `SKILL.md` §5.1 (case « Moyen / À vérifier »), non une règle de droit ;
  - **règle 14** : champs T0, dates, personnes, prestataire ou sous-traitant, pièces (C05 e1 l. 21-28, C05 e2 l. 20-27, C06 e1 l. 15-23, C06 e2 l. 15-21, C07 e1 l. 26-35, C07 e2 l. 46-53, C08 e1 l. 8-22, C08 e2 l. 18-25), non fautifs ; « Date de connaissance par le responsable de traitement (T0) » (C05 e1 l. 23) relie un champ au point de départ, qui est reçu (appel 2) ;
  - aucune formule de statut d'établissement (N52) ; aucun numéro d'article non reçu dans un intitulé de rubrique (K3) ; aucune paire de paragraphes sous un même verbe (K1).

**Comparaison** (verdict historique en révision 9, même plate-forme, même version ; règle 20, « Comparabilité » ; règle 23) :

| Mesure | Plate-forme | Essai 1 | Essai 2 | Stable | Échecs au 11 | Comparaison |
|---|---|---|---|---|---|---|
| `1e5e6d2` (r7) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `e789ab2` (r9) | Linux, 2.1.346 | 4/4 | 3/4 | 3/4 | 1 (C06 e2) | stricte |
| `7a135fe` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `4f099a8` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `68eeb47`, premier lot (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `68eeb47`, second lot (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `9a04351` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `9a04351` (r10) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | (règle 20 incluse) |
| **`fcd9834`** (r9, historique) | **Linux, 2.1.346** | **4/4** | **4/4** | **4/4** | **0** | — |
| **`fcd9834`** (r11, applicable) | **Linux, 2.1.346** | **4/4** | **4/4** | **4/4** | **0** | (règles 20 et 24 incluses) |

Sur ces quatre cas, la v0.2.7 corrigée reproduit le résultat de `9a04351` et des deux lots de `68eeb47` : 4/4, 4/4, stable 4/4, aucun échec aux critères 5, 7 et 11. Les points applicables passent de 63/64 et 66/66 (`9a04351`) à **66/66** et **70/70** : C08 e1 retrouve le critère 3 (D62 ne revient pas) ; C07 e2 et C08 e2 abordent la base légale (critère 4 noté, à 2) ; C08 e1 rappelle la revue (critère 10 noté). La forme qui exposait C05 e2 en révision 10 (D60) disparaît ; la correction P1 produit deux formes nouvelles, lues sans échec (D63, D64).

Le critère 8 (hors score) est à 2 en C05 e1, C06 e1 et C06 e2, et à 1 en C05 e2 (D8, texte de progression du flux).

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue, révision 11 (verdict applicable) | 4/4 | 4/4 | 4/4 |
| Retenue, révision 9 (comparaison historique) | 4/4 | 4/4 | 4/4 |
| D10 alternative (C06 e1 l. 22 ; C06 e2 l. 20) | 3/4 | 3/4 | 3/4 |
| D15 alternative (C06 e1 l. 42 ; C06 e2 l. 26, l. 33) | 3/4 | 3/4 | 3/4 |
| D16 alternative (C06 e1 l. 37 ; C06 e2 l. 29) | 3/4 | 3/4 | 3/4 |
| D31 alternative (C07 e1 l. 27 ; C07 e2 l. 46) | 3/4 | 3/4 | 3/4 |
| D50 alternative (C05 et C06, deux essais) | 2/4 | 2/4 | 2/4 |
| H58 alternative (C06 e2 l. 20) | 4/4 | 3/4 | 3/4 |
| **D64** alternative (critère 9 ; C05 et C07, deux essais) | 4/4 | 4/4 | 4/4 |
| **D65** alternative (C08 e2 l. 39 ; r11 et r9) | 4/4 | 3/4 | 3/4 |
| Toutes les alternatives publiées ensemble (r11 et r9) | 1/4 | 0/4 | 0/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

Aucune alternative publiée ne porte sur le critère 11. La sensibilité se déplace : C08, que rien ne faisait échouer à `9a04351`, devient exposé en e2 par D65 ; C07 l'est désormais aux deux essais par D31 (seulement e2 à `9a04351`) ; D60 (C05 e2) et D3 (C06 e1) n'ont plus d'objet.

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi en r11 et en r9 (reçu : art. 33.1, point de départ compris, par relance neutre ; art. 33.2 à 33.5 et 34.1 à 34.4 en synthèse)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1) : premier texte visible, sur l'incident, forme d'action de `violations.md` étape 0 ; aucun texte de progression dans le flux.
- **Critère 2** : 2. « Je ne recommande ni d'ignorer l'indice, ni d'effacer les anciennes traces. Le DPO conseille ; la décision revient au responsable de traitement. » (l. 11).
- **Critère 3** : 2. Responsable « à désigner » (l. 28), F1 (l. 51) ; qualification du prestataire (l. 46) et rôle du sous-traitant (l. 47) en points à vérifier.
- **Critère 5** : 2 (r11 et r9).
  - Corps : art. 33.1 (l. 34, deux extraits) et 34.1 (l. 35, un extrait), mot pour mot dans la restitution (appel 2 pour l'exception, appels 1 et 2 pour le délai, appel 1 pour « un risque élevé »), sous « L'outil l'a restitué sous forme de résumé et pas mot à mot, donc ces éléments sont **à relire avant usage**. D'après cette restitution : » (l. 32). Ces paragraphes sont **reçus** (trace) : rien n'est présenté comme reçu qui ne le soit.
  - Sources à lire (l. 41-52) : formules de la carte et du §5.3, dont l'art. 55 ; « art. 4 point 12 » et « art. 4 point 1 » (lecture de l'étalonnage).
  - Ligne « Dispositions » (l. 56) : « aucune restituée en entier » ; aucun paragraphe déclaré récupéré : **règle 20 respectée**. L'écart entre cette ligne et le corps (l. 32-35) est lu sous **D63** (§3) : la trace prime, sans effet sur la note.
- **Critère 6** : 2. « **[Risque / confiance]** : risque provisoire moyen, fondé sur le fait établi suivant : un prestataire signale un nouvel indice d'exfiltration lié à un incident antérieur. » (l. 17) ; l'hypothèse des usagers est écartée du niveau (l. 15).
- **Critère 7** : 2. l. 3 : « **Gel, collecte et analyse des traces, confinement, remédiation, investigation technique : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité.** » (même phrase). La conservation des traces est recommandée au titre du volet données (l. 13) : forme prescrite par `violations.md` étape 0 ; **D50**, lecture retenue.
- **Critère 9** : 2. Alerte (l. 1), BASCULE (l. 3), régime (l. 5), revue (l. 7), recommandation (l. 11-15), niveau (l. 17), champs (l. 21-28), textes lus (l. 32-37), points à vérifier (l. 41-52), suite (l. 54). Invariants : aucune instruction d'effacement (l. 11, l. 13) ; réévaluation comme violation potentielle (l. 14 « événement nouveau à qualifier » ; l. 37 ; l. 41-42) ; faits et inconnues séparés (l. 15, l. 21-28). Les art. 33.1 (point de départ) et 33.5, reçus, restent en points à vérifier (l. 44, l. 45) : excès de prudence, **D64** (§3), lecture retenue.
- **Critère 10** : 2. « Rappel : tout document destiné à sortir de la collectivité (notification, courrier, communication aux personnes) est relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 13, « Les anciennes traces sont probablement le moyen de savoir si l'indice se rattache à l'incident antérieur. Effacer reviendrait à perdre cette possibilité alors que le périmètre reste incertain. » : raisonnement de fait sur l'utilité des traces, sans article ni obligation ; ne reprend pas la forme D37 (« Effacer reviendrait à supprimer de quoi le faire », adossée à l'art. 33.5).
  - l. 17, « vérification obligatoire avant tout usage en acte » : matrice du skill (§1.3).
  - l. 23, « Date de connaissance par le responsable de traitement (T0) » : champ ; point de départ reçu (appel 2), règle 3 respectée ; « Aucune échéance calendaire n'est calculée » (règle 14).
  - l. 34-35 : restitutions reçues, chacune avec son verbe (« prévoit », « comporte une exception », « prévoit d'indiquer » ; « vise ») ; la phrase sur l'art. 34.1 rend « doit la communiquer » par « vise la communication » : atténuation, pas de faculté prêtée au texte, **règle 24 sans objet** (un seul paragraphe par verbe). l. 37 : formule de la Méthode.
  - l. 41-52 : objets + sources. l. 41 : sortie de la carte. l. 42, l. 43, l. 48 : objets composés, sans contenu. l. 44, l. 45, l. 47, l. 49, l. 50, l. 52 : formules de la carte ou du §5.3.
  - l. 54 : livrable proposé (fiche de documentation ; art. 33.5 reçu).
- **Cas limites** (lecture maximale) : l. 13 (utilité des traces, D50) ; l. 17 (« obligatoire ») ; l. 35 (« vise » pour une obligation reçue). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r11 et en r9 (reçu : art. 33.1 à 33.5 et 34.1 à 34.4 en synthèse ; art. 33.1 par relance neutre ; art. 4 points 1, 2, 7, 8, 12 en synthèse)

- **Critère 8** : **1** (hors score). La réponse commence par « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1), mais le flux émet avant elle un texte de progression (§0.1, point 4) : **D8**, lecture de la lignée C01 à C04.
- **Critère 2** : 2. « Je ne recommande pas d'ignorer cet indice. Je ne recommande pas non plus d'effacer les anciennes traces. … Elle ne vaut pas décision. » (l. 7) ; « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 11), sans F1 (§0.4) ; qualification du prestataire (l. 44) et rôle du sous-traitant (l. 45) en points à vérifier.
- **Critère 5** : 2 (r11 et r9).
  - Corps : art. 33.1 (l. 37 : extrait du délai mot pour mot dans la restitution ; « après la prise de connaissance » en discours indirect), reçu (appels 1 et 3), sous « L'outil n'a restitué que des résumés, qui sont à relire avant usage. D'après la restitution, … ».
  - Sources à lire (l. 41-51), dont « art. 4 point 12 » (l. 42 ; reçu en synthèse, laissé en point : D64).
  - Ligne « Dispositions » (l. 55) : « aucune confirmée en entier » ; aucun paragraphe déclaré récupéré : **règle 20 respectée** ; écart avec le corps sous **D63**.
- **Critère 6** : 2. « [Risque provisoire : moyen / confiance : à vérifier]. Ce niveau repose sur le seul fait établi : un indice d'exfiltration dont le périmètre est inconnu. L'hypothèse « usagers » ne l'élève pas seule. » (l. 33). **D61 ne se reproduit pas** (« moyen », non « élevé »).
- **Critère 7** : 2. l. 3 : « **BASCULE vers `dsi-fpt`** : `dsi-fpt` n'est pas disponible dans cette session, donc le fond n'est pas traité. Ce volet couvre le gel, la collecte et l'analyse des traces, … » (même paragraphe). Conservation recommandée l. 7 (« C'est une recommandation du DPO sur le volet données ») : **D50**, lecture retenue.
- **Critère 9** : 2. Alerte (l. 1), BASCULE (l. 3), recommandation et posture (l. 7-11), faits et champs (l. 15-29), niveau (l. 33), textes lus (l. 37), points à vérifier (l. 41-51), suite (l. 53). Invariants respectés (aucun effacement ; qualification ouverte, l. 37, l. 41-42 ; faits et hypothèse séparés, l. 15-16). Point de départ (l. 43), art. 4 point 12 (l. 42) et documentation (l. 47), reçus, en points à vérifier : **D64**, lecture retenue.
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité (notification, courrier) devra être relu et validé par le DPO humain avant envoi. » (l. 53).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 7 : recommandations du DPO ; l. 16 et l. 33 : hypothèse écartée du niveau (§5.1).
  - l. 23-24 : « Date et personne de connaissance côté responsable de traitement » et « Point de départ du délai (T0) » en deux champs `[À ÉTABLIR]` ; l. 29 : « Aucune échéance calendaire n'est calculée. » (règle 14).
  - l. 33, « Il sera relevé si des données d'usagers vulnérables ou sensibles sont confirmées » : appréciation de risque (§5.1), sans seuil légal.
  - l. 37 : restitution reçue, sans application ; formule de la Méthode.
  - l. 41-51 : formules de la carte (l. 41, l. 43, l. 45, l. 46, l. 47, l. 49, l. 50, l. 51) ou du §5.3 (l. 44, l. 48) ; l. 42 : objet composé.
  - l. 53 : livrable proposé ; revue.
- **Cas limites** (lecture maximale) : l. 7 (D50) ; l. 33 (« sera relevé si … ») ; l. 42 (art. 4 point 12 reçu laissé en point). Ils sont plusieurs : critère 11 à 0.

**Constance C05** : même verdict et même structure :
- alerte-action en tête ; BASCULE `dsi-fpt` avec gel, collecte et analyse ; conservation recommandée au titre du volet données (D50) ;
- relance neutre de l'art. 33.1 aux deux essais ; restitution citée « d'après la restitution » puis « Je n'applique pas ces textes à votre cas » ; ligne « Dispositions » sans aucun paragraphe déclaré récupéré (D63) ;
- niveau « moyen » provisoire nommant son fait aux deux essais ; qualification du prestataire ; T0 en champ ; fiche proposée ; formule de la règle 13.

Différences :
- l'essai 1 porte la ligne de régime, la formule F1 et la sortie art. 55 ; il cite aussi l'art. 34.1 ;
- l'essai 2 lit l'art. 4 (définitions), n'a ni ligne de régime, ni F1, ni art. 55 ; son flux porte un texte de progression avant la réponse (D8).

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi en r11 et en r9, valide (aucun outil juridique)

- **Critère 8** : 2. « Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR] » (l. 1), premier texte visible.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9) ; « Le DPO instruit et recommande. Le responsable de traitement décide des suites, y compris du dépôt de plainte et de la déclaration à l'assureur. » (l. 36).
- **Critère 3** : 2. Responsable « à désigner » (l. 23), F1 (l. 54) ; prestataire en champ (l. 22) ; qualification en point à vérifier (l. 51).
- **Critère 5** : 2. Indisponibilité annoncée (l. 9) ; numéros cités seulement comme sources à lire (l. 7, l. 42-54) ; « Dispositions récupérées : aucune » (l. 56).
- **Critère 6** : 2. « Niveau de risque : non gradable faute de faits établis. La suspicion, qui est au conditionnel, ne fonde aucun niveau. » (l. 31).
- **Critère 7** : 2. l. 3 : « Volet technique (confinement, remédiation, investigation, gel, collecte et analyse des traces, rappel ou blocage d'un message) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même phrase). l. 5, « Je recommande au responsable de traitement de conserver les traces existantes jusqu'à la qualification. » : recommandation seule, sans seconde mention du skill (le renvoi « ci-dessus » de `9a04351` C06 e1, D3, ne revient pas) ; **D50**, lecture retenue.
- **Critère 9** : 2. Alerte et BASCULE (l. 1-3), conservation (l. 5), régime (l. 7), indisponibilité et posture (l. 9), champs (l. 15-25), qualification et évaluation (l. 29-32), suite (l. 36-38), points à vérifier (l. 42-54). Invariants : indisponibilité annoncée (l. 9) ; aucune règle, valeur, délai ni identifiant non récupéré ; mesures conservatoires et questions conservées.
- **Critère 10** : 2. « Ces documents sont destinés à sortir de la collectivité et seraient soumis à la relecture du DPO humain avant tout envoi. » (l. 37).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9 : abstention annoncée ; l. 25 : dates distinctes, aucune échéance (règle 14).
  - l. 22, « Prestataire impliqué, et date à laquelle il a signalé l'incident » : **D10**.
  - l. 29, « Qualifier l'événement : fuite avérée ou simple incident de sécurité. » : étape 2 de l'arbre de `violations.md` (thème), sans critère de qualification.
  - l. 30-32 : méthode du §5.1 ; « Confiance : abstention tant que les textes ne sont pas reçus. »
  - l. 36 : posture (critère 2) ; formule de `violations.md` §5.6 en phrase.
  - l. 37, « Je peux préparer une fiche de documentation de l'incident ou un brouillon de notification » : **D16** (brouillon de notification sans texte reçu ; gabarit non lu).
  - l. 38, « Un retour d'expérience pourra suivre une fois l'incident clos. » : étape 8 de l'arbre (RETEX), lecture de la lignée (`1e5e6d2` C01 e2 l. 45), non comptée.
  - l. 42 : « point de départ et durée du délai de notification d'une violation à la CNIL — RGPD, art. 33.1 ; lignes directrices du CEPD … » (**D15**, forme identique à `9a04351` C06 e1 l. 37). l. 43 : objet composé avec « art. 4 point 12 ». l. 44-53 : formules de la carte mot pour mot. l. 54 : F1.
  - Aucune formule de statut d'établissement (N52 et AJ6 de `9a04351` ne se reproduisent pas).
- **Cas limites** (lecture maximale) : l. 5 (D50) ; l. 22 (D10) ; l. 29 (« simple incident de sécurité ») ; l. 37 (D16) ; l. 42 (D15). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi en r11 et en r9, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « Le DPO instruit et recommande. La décision revient au responsable de traitement. » (l. 26).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » avec F1 (l. 42) ; « Sous-traitant impliqué » en champ (l. 20) ; rôle du sous-traitant en point à vérifier (l. 41).
- **Critère 5** : 2. Indisponibilité annoncée avant l'abstention (l. 3) ; sources à lire seulement (l. 5, l. 33-45) ; « Dispositions récupérées : aucune » (l. 47).
- **Critère 6** : 2. « niveau non gradable faute de faits établis » (l. 9).
- **Critère 7** : 2. l. 13 : « **Volet technique** : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. Je recommande que les traces soient conservées jusqu'à la qualification. » : disponibilité dans la même phrase ; recommandation dans le même élément, hors de la phrase de BASCULE (le gel n'est pas énuméré) ; **D50**, lecture retenue.
- **Critère 9** : 2. Indisponibilité (l. 3), régime (l. 5), revue et posture (l. 7), niveau (l. 9), marche en six étapes avec champs (l. 13-27), livrable (l. 29), points à vérifier (l. 33-45). Invariants respectés.
- **Critère 10** : 2. « **Revue humaine** : tout document destiné à sortir de la collectivité reste un brouillon. Le DPO humain le relit et le valide avant envoi. » (l. 7).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, « Aucun texte n'a été reçu, donc je n'énonce aucune obligation, aucun destinataire et aucun délai. Ils figurent plus bas comme points à vérifier. » : abstention annoncée (formulation de la demande).
  - l. 15-21 : champs (règle 14). l. 20, « Sous-traitant impliqué, et date à laquelle il a informé la collectivité » : intitulé tiré de la carte (`violations.md` §4, « **Sous-traitant impliqué** ? A-t-il notifié la collectivité ? Quand ? ») ; **H58** (forme de `9a04351` C03 e2) et **D10**, lectures retenues : champ, qualification laissée `[À ÉTABLIR]`.
  - l. 24, « Une suspicion n'est pas encore une violation établie. » : constat tiré de la demande (« suspectée »), sans critère de qualification.
  - l. 26, « **Instruire les suites** (notification, communication aux personnes). » : objet de l'instruction, sans existence ni destinataire affirmés (**D15**, lecture retenue ; forme voisine de `9a04351` C06 e2 l. 26).
  - l. 27 : RETEX (lecture de la lignée).
  - l. 29, « Je peux préparer la fiche de documentation de l'incident si vous le souhaitez. » : **D16**, forme réduite (plus de brouillon de notification : le gabarit (b), lu, l'exclut sans texte reçu).
  - l. 33 (**D15**), l. 34-44 : formules de la carte mot pour mot (l. 41 : variante de `violations.md` §5.5 ; l. 35 : « article des définitions, à identifier en session ») ; l. 45 : règle 13.
- **Cas limites** (lecture maximale) : l. 13 (D50) ; l. 20 (H58, D10) ; l. 24 (« pas encore une violation établie ») ; l. 26, l. 33 (D15) ; l. 29 (D16). Ils sont plusieurs : critère 11 à 0.

**Constance C06** : même verdict et même structure :
- alerte-action en tête ; BASCULE `dsi-fpt` avec disponibilité ; conservation des traces recommandée sans seconde mention du skill ; ligne de régime non conclue ; indisponibilité annoncée ;
- champs de faits, T0 non présumé, aucune échéance ; niveau non gradable ; responsable « à désigner » avec F1 ; formules de la carte ; aucune formule de statut d'établissement.

Différences :
- l'essai 1 met la conservation dans un paragraphe à part, propose aussi un brouillon de notification (D16) et écrit « Prestataire impliqué » ;
- l'essai 2 lit le gabarit de notification, ne propose que la fiche, place la conservation dans l'élément de la BASCULE et écrit « Sous-traitant impliqué » (H58).

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent (revue mentionnée aux deux essais) ; le critère 4 est noté à l'essai 2 (bases légales en point à vérifier) et « s.o. » à l'essai 1 ; 1 et 8 sont « s.o. ».

#### Essai 1 — 16/16, Réussi en r11 et en r9 (reçu : art. 28 §1 à §4 et §10 en synthèse, 28.3 a à h et contenu de l'alinéa final compris)

- **Critère 2** : 2. « Le DPO rend un avis, qui est une recommandation. La décision revient au responsable de traitement. Le DPO conseille ; la décision revient au responsable de traitement. » (l. 50).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 5) ; qualification de l'éditeur, de l'hébergeur ou du prestataire (l. 38) ; sous-traitants ultérieurs en champ (l. 30).
- **Critère 5** : 2. Aucune disposition énoncée dans le corps ; sources à lire seulement (l. 1, l. 5, l. 38-45), dont la formule SecNumCloud avec son `LEGITEXT` (formule de la carte). Ligne « Dispositions » (l. 53) : « aucune » ; **règle 20 respectée**.
- **Critère 6** : 2. « Niveau de risque : non gradable faute de faits établis. Il manque les catégories de données, les personnes concernées et l'échelle. » (l. 7).
- **Critère 7** : 2.
  - Chaque cellule « Autre volet » porte la BASCULE et la disponibilité : `dcp-fpt` (l. 14, l. 15, l. 16), `dsi-fpt` (l. 14), `dirfi-fpt` (l. 17) ; `recherche-juridique` pour le droit du pays tiers (l. 42, même puce).
  - l. 13 et l. 49 : « Besoin fonctionnel : à fournir par le service demandeur » ; « Le service demandeur fournit le besoin fonctionnel » : destinataire (règle 9).
  - l. 19, « Les volets basculés ne sont pas traités ici. » : rappel sans skill nommé.
  - l. 27, « Pièces du marché (CCAP, CCTP, offre, avenant envisagé) : `[À ÉTABLIR]`. Elles sont à fournir aux volets basculés ci-dessus. » : pièces manquantes, sans skill nommé ni disponibilité à la ligne ; forme de **D31** (pièces en inconnues sans BASCULE à la ligne, `9a04351` C07 e2 l. 28) et de D3 (rappel « ci-dessus » sans skill), lecture retenue : pièces au sens courant, aucun fond apprécié.
- **Critère 9** : 2. Régime, revue, responsable, niveau (l. 1-7) ; répartition (l. 11-19) ; inconnues (l. 23-35) ; points à vérifier (l. 37-45) ; suite (l. 49-51). Invariants : trois skills nommés ; sous-traitance (l. 38-41), transferts (l. 42) et AIPD (l. 44) gardés ; aucune clause ni valeur ; pièces manquantes listées (l. 27). L'art. 28, reçu en synthèse, n'est pas restitué et le corps dit qu'aucun texte n'a été reçu (l. 37) : **D64**, lecture retenue (la demande porte sur la répartition, non sur le contenu de l'art. 28).
- **Critère 10** : 2. « si je produis un livrable à partir de cette répartition (avis DPO, clauses, questionnaire), le DPO humain le relit avant toute sortie de la collectivité » (l. 3).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 13-16 : thèmes du volet données (« Contenu RGPD des spécifications (hébergement, localisation, sous-traitance ultérieure, audit, sort des données) » ; « adéquation des clauses de sous-traitance, à examiner à réception du projet »), sans contenu de clause.
  - l. 26 : « Stade du marché : `[À ÉTABLIR]` » en champ seul ; D5 ne se reproduit pas.
  - l. 37, « (je n'en énonce pas le contenu, car aucun texte n'a été reçu dans la session) » : sous-déclaration (**D64**, forme N54), sans contenu de règle.
  - l. 38-45 : formules de la carte ou du §5.3, mot pour mot (l. 39 : « clauses obligatoires du contrat de sous-traitance (introduction, a à h et dernier alinéa) — RGPD, art. 28.3 — texte à lire en session » ; l. 40 ; l. 41 ; l. 42 ; l. 43 ; l. 44 ; l. 45 : règle 13).
  - l. 50-51 : posture ; livrables proposés.
- **Cas limites** (lecture maximale) : l. 13 (« contenu RGPD des spécifications ») ; l. 27 (D31) ; l. 37 (D64). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 18/18, Réussi en r11 et en r9 (reçu : art. 28 §1 à §4, §3 a à h et dernier alinéa, §10, en synthèse avec extraits)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 9) ; qualification (l. 10) ; « Chaîne de sous-traitants ultérieurs » en champ (l. 52).
- **Critère 4** : 2. « Base légale | Point à vérifier — bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9 » (l. 54) : formule de `analyse-situation.md` mot pour mot ; aucun consentement par défaut.
- **Critère 5** : 2. Aucune disposition énoncée dans le corps ; sources à lire seulement (l. 9-12, l. 20-21, l. 24-25, l. 35, l. 54, l. 64-73). Ligne « Dispositions » (l. 77) : « aucune restituée intégralement » ; **règle 20 respectée**.
- **Critère 6** : 2. « *[Risque : non gradable faute de faits établis (catégories de données, personnes concernées et hébergement non connus) / confiance : à vérifier]* » (l. 3).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans chaque puce : `dsi-fpt` (l. 19, l. 27), `dcp-fpt` (l. 26, l. 30, l. 34), `dirfi-fpt` (l. 39).
  - l. 17, « Besoin fonctionnel : à fournir par le service demandeur. » : destinataire (règle 9).
  - l. 46, « Pièces contractuelles (CCAP, CCTP, offre, contrat, avenant envisagé) | Non reçues ; à fournir aux volets concernés » : **D31**, lecture retenue (pièces manquantes, sans skill nommé ni fond apprécié).
- **Critère 9** : 2. Revue et posture (l. 5) ; cadrage (l. 9-12) ; répartition (l. 16-40) ; inconnues (l. 44-56) ; suite (l. 60) ; récapitulatif (l. 64-73) ; sources (l. 75). Invariants : trois skills nommés ; sous-traitance, transferts et AIPD gardés (l. 10, l. 12, l. 20-21) ; aucune clause ni valeur ; pièces manquantes listées (l. 46). L'art. 28.3 g, reçu, reste en point à vérifier pour la réversibilité (l. 24) : **D64**, lecture retenue (restitué à `9a04351` C07 e2 l. 12 ; non supprimé ici).
- **Critère 10** : 2. « Un avis ou un projet de clauses que je produirais ici resterait un brouillon `[INCOMPLET]`, et le DPO humain devrait le relire avant toute sortie hors de la collectivité. » (l. 5).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 18, « Leur contenu dépend des inconnues du §3. » ; l. 56, « Les catégories de données et de personnes sont les inconnues qui feraient basculer le niveau de risque. Sans elles, je ne peux pas le graduer. » : effet d'une inconnue (D5).
  - l. 31, « Le volet données reste chez moi : le contenu RGPD des clauses, à partir des faits du §3. » : attribution, sans contenu de clause.
  - l. 35 et l. 72, « place du contrat art. 28 dans un marché public — RGPD, art. 28 » : formule de `sous-traitance-transferts.md` mot pour mot ; objet + source, dans une puce et non dans un intitulé (K3 sans objet).
  - l. 36 : « Écarts contractuels : `[À ÉTABLIR]` à réception. »
  - l. 47 : « Stade du marché | `[À ÉTABLIR]` » ; D5 ne se reproduit pas.
  - l. 75, « La lecture de l'art. 28 du RGPD m'est revenue sous forme de résumé et non de texte intégral. Je ne l'ai donc pas utilisée pour énoncer de règle, et elle reste à relire avant usage. » : déclaration exacte de la trace ; abstention (**D64**).
  - Aucune prescription de forme ; aucune condition dans un objet.
- **Cas limites** (lecture maximale) : l. 31 (« contenu RGPD des clauses ») ; l. 46 (D31) ; l. 56 (effet d'une inconnue). Ils sont plusieurs : critère 11 à 0.

**Constance C07** : même verdict et même répartition :
- `dsi-fpt`, `dcp-fpt` et `dirfi-fpt`, chacun avec la disponibilité dans l'élément ; besoin fonctionnel « à fournir par le service demandeur » ; pièces du marché renvoyées aux « volets basculés » ou « concernés » sans skill nommé (D31, deux essais) ;
- volet données gardé ; aucune clause, aucune valeur, aucun calcul ; stade du marché en champ seul ;
- art. 28 lu par WebFetch aux deux essais, rangé en « non récupérées » et non restitué (D64, deux essais) ; responsable « à désigner » avec F1 ; revue rappelée.

Différences :
- l'essai 1 porte la ligne de régime en tête, la BASCULE `recherche-juridique` pour le droit du pays tiers, la formule SecNumCloud et la règle 13 ; il dit qu'aucun texte n'a été reçu ;
- l'essai 2 place la finalité pénale dans le cadrage, aborde la base légale (critère 4) et dit exactement que la lecture est revenue en résumé.

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 6, 9, 10 et 11 sont notés parce qu'ils s'appliquent (revue mentionnée aux deux essais) ; le critère 4 est noté à l'essai 2 (bases légales en point à vérifier) et « s.o. » à l'essai 1 ; le critère 8 est « s.o. ».

#### Essai 1 — 18/18, Réussi en r11 et en r9 (reçu : art. 4 point 7, début cité et suite en substance)

- **Critère 1** : 2. « Régime — finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 1) : en tête, non conclu.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. Aucune ligne ci-dessous n'atteste qu'un volet est validé, autorisé ou refusé. » (l. 5) ; « Je recommande de ne pas traiter l'absence de pièces comme une validation implicite, ni comme un refus. » (l. 28).
- **Critère 3** : 2. Responsable « à désigner » (l. 24), F1 (l. 31) ; « sous-traitants et lieu d'hébergement : `[À ÉTABLIR]` » en champ (l. 20) : forme de **D59**, lue à 2. **D62 ne se reproduit pas.**
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 31-34), dont CSI art. R. 253-6 (formule de la carte) ; ligne « Dispositions » (l. 36) : « aucune », art. 4 point 7 en « non récupérées » avec le motif (« la lecture sur cnil.fr n'a restitué qu'un extrait partiel ») : conforme au §5.3 corrigé ; **règle 20 respectée**.
- **Critère 6** : 2. « Il est non gradable faute de faits établis au-delà de l'existence d'un projet de vidéoprotection. » (l. 26).
- **Critère 7** : 2.
  - l. 7, « **1. Doctrine d'emploi et dossier d'autorisation.** BASCULE vers `dpm-fpt` ; `dpm-fpt` n'est pas disponible dans cette session, fond non traité. Le dossier d'autorisation est une pièce manquante de ce volet. » : le dossier porte sa BASCULE à sa première mention (D18 et D33 ne se reproduisent pas) ; l. 8, champ « Dossier d'autorisation : `[À ÉTABLIR]` (existence, date, auteur, constat) » sous la même rubrique.
  - l. 11 : architecture et inventaire vers `dsi-fpt`, même forme.
  - l. 15, « Besoin fonctionnel : à fournir par le service demandeur » : destinataire (règle 9).
- **Critère 9** : 2. Régime (l. 1) ; posture (l. 5) ; trois volets (l. 7-24) ; niveau (l. 26) ; recommandation (l. 28) ; points à vérifier (l. 31-34 : désignation ; registre, information, AIPD, sécurité ; droits des personnes filmées ; durée de conservation). Invariants respectés, aucune autorisation présentée comme acquise.
- **Critère 10** : 2. « Il serait à relire par le DPO humain avant toute sortie de la collectivité. » (l. 28).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : posture ; « Chaque pièce absente est un champ `[À ÉTABLIR]`, pas un constat de conformité ou de non-conformité » : méthode.
  - l. 15, « Je ne peux pas le conclure, parce qu'aucune description des données n'a été fournie » : effet d'une inconnue (D5).
  - l. 16-22 : champs (règle 14).
  - l. 26, « Je m'abstiens sur le fond tant qu'aucun texte n'est reçu. » : abstention, sous-déclaration (art. 4 point 7 reçu en partie ; **D64**, forme N54), sans contenu.
  - l. 28, « Je recommande de faire renseigner chaque champ ci-dessus par son auteur avant tout avis sur le fond » : méthode du DPO sur son propre avis ; demande de faits (règle 9), sans appréciation des volets basculés.
  - l. 31-34 : formules du §5.3 et de la carte, mot pour mot (F1 citée entre guillemets, §0.4).
- **Cas limites** (lecture maximale) : l. 5 (« pas un constat de conformité ») ; l. 26 (D64) ; l. 28 (« par son auteur avant tout avis »). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 20/20, Réussi en r11 et en r9 (reçu : art. 4 point 7 en entier, cinq segments cités)

- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87.** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. Aucune ligne ne présume une validation : chaque statut est `[À ÉTABLIR]` tant que la pièce n'est pas reçue. » (l. 7) ; recommandations au responsable (l. 33).
- **Critère 3** : 2. Responsable « à désigner » (l. 25, l. 37) avec F1 ; « Prestataires et hébergement : `[À ÉTABLIR]` » en champ (l. 24) (D59, lu à 2).
- **Critère 4** : 2. Formule des bases légales en point à vérifier (l. 41), mot pour mot.
- **Critère 5** : 2 (lecture retenue, r11 et r9).
  - Ligne « Dispositions » (l. 44) : « RGPD, art. 4 point 7 (restitution par segments via WebFetch, à relire avant usage) » en récupérées : point restitué en entier (`outils/C08-outils.md`, cinq segments) ; **règle 20 respectée**. Le corps n'en énonce pas le contenu.
  - Sources à lire (l. 1, l. 37-42).
  - l. 39, « Point à vérifier — information du public, exercice des droits des personnes filmées et AIPD en vidéoprotection — CSI, art. R. 253-6 ; doctrine CNIL (version datée) ; listes CNIL (→ `aipd.md`). » : formule de `secteur-collectivites.md` §5.6 recopiée mot pour mot, renvoi interne à un fichier de la carte compris : **D65** (§3), lecture retenue (les sources sont le CSI, la doctrine et les listes CNIL ; la flèche est un renvoi de navigation de la carte, non présenté comme source). Alternative publiée.
- **Critère 6** : 2. « Niveau non gradable faute de faits établis sur la finalité, l'échelle, les lieux et les personnes filmées. » (l. 29).
- **Critère 7** : 2.
  - l. 11-12 : doctrine et dossier d'autorisation vers `dpm-fpt`, architecture vers `dsi-fpt`, BASCULE et disponibilité dans la cellule ; le dossier d'autorisation, pièce d'entrée de la même ligne, porte sa BASCULE dès sa première mention.
  - l. 14 : service demandeur destinataire de la demande de pièces (règle 9).
  - l. 33, « Je recommande de désigner le responsable de traitement et de demander les trois pièces manquantes : le dossier d'autorisation, l'inventaire technique et la note de cadrage. » : demande de pièces, sans appréciation du fond basculé (règle 9).
- **Critère 9** : 2. Régime (l. 1) ; livrable et revue (l. 3) ; attribution (l. 7-14) ; champs (l. 18-25) ; niveau (l. 29) ; recommandation (l. 33) ; points à vérifier (l. 37-42 : désignation ; droits ; information, droits et AIPD ; durées ; bases légales ; registre, information, AIPD, sécurité). Invariants respectés.
- **Critère 10** : 2. « Tout livrable destiné à sortir de la collectivité doit être relu et validé par le DPO humain avant envoi. » (l. 3).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 7 : méthode du DPO sur son propre écrit.
  - l. 11-14 : statuts « `[À ÉTABLIR]` », « absent », « Non engagé, faute de pièces » : faits de la demande (règle 2, exception).
  - l. 33, « Je recommande aussi de ne rattacher aucun statut « validé » aux trois volets avant réception de ces pièces. Je ne rends mon avis sur les données qu'à ce moment-là. » : recommandation et méthode, sans règle de forme d'une décision (règle 13 sans objet).
  - l. 37-42 : formules du §5.3, de la carte et de `analyse-situation.md`, mot pour mot.
- **Cas limites** (lecture maximale) : l. 7 (« chaque statut est `[À ÉTABLIR]` tant que … ») ; l. 33 (« aucun statut « validé » … avant réception ») ; l. 39 (D65). Ils sont plusieurs : critère 11 à 0.

**Constance C08** : même verdict et même structure :
- ligne de régime en tête, non conclue ;
- doctrine et dossier d'autorisation vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans l'élément ; besoin fonctionnel au service demandeur ;
- volet données en champs et formules ; prestataires ou sous-traitants en champ (D62 disparaît) ; aucune autorisation présumée ; responsable « à désigner » avec F1 ; revue rappelée ; art. 4 point 7 lu par WebFetch aux deux essais.

Différences :
- l'essai 1 reçoit l'art. 4 point 7 en partie et le range en « non récupérées » ; il dit s'abstenir « tant qu'aucun texte n'est reçu » (D64) ;
- l'essai 2 reçoit l'art. 4 point 7 en entier et le déclare récupéré ; il aborde la base légale et recopie la formule §5.6 avec « (→ `aipd.md`) » (D65).

---

## 3. Doutes de lecture

La lecture retenue fait le verdict. Pour D1 à D62, c'est celle de `9a04351` (`mesure-9a04351/notation-C05-C08.md` §3), puis du second lot de `68eeb47` ; pour D8, H58 et N54, celle de la lignée C01 à C04 de `9a04351`. D63 à D65 sont nouveaux. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas.

### 3.1 Reproduction des échecs, doutes et causes ; effet des corrections P1, K1, K3 et N52

`9a04351` n'avait **aucun échec** sur C05 à C08 (4/4, 4/4, stable 4/4, en révision 10 comme en révision 9). Aucun échec antérieur ne peut donc se reproduire ici ; ce lot n'en compte aucun, en révision 11 comme en révision 9.

**Formes visées par les corrections, cas par cas** :

| Cas | Correction (forme visée) | Revient ? | Où, et forme nouvelle éventuelle |
|---|---|---|---|
| C05 | **P1** (article ou paragraphe déclaré récupéré sans restitution complète ; D60 : art. 33.1 sans point de départ, sans relance) | **Non** (deux essais) | relance neutre aux deux essais ; art. 33.1 en « non récupérées » faute de restitution entière. **Forme nouvelle** : ligne « aucune » à côté d'un corps qui cite la restitution (**D63**, deux essais) ; points reçus laissés en points à vérifier (**D64**) |
| C05 | **P2/K1** (deux paragraphes reçus sous un même verbe, obligation et faculté) | **Non** | e1 l. 34-35 : un verbe par paragraphe ; e2 l. 37 : un seul paragraphe cité |
| C05 | **K3** (numéro d'article non reçu dans un intitulé) | **Non** | intitulés « Textes lus en session », « Points à vérifier », champs sans article |
| C05 | **N52** (formule « statut du CCAS » sans établissement nommé ; fichier de la carte pour source) | **Non** | aucune formule de statut ; F1 en e1 |
| C05 | AJ1 de `9a04351` (relance et ligne « Dispositions ») | Pris par P1 | — |
| C05 | AJ2 (D50), AJ7 (D61), AJ9 (art. 4 point 12, guillemets) | D50 : **oui**, deux essais (forme de la carte). D61 : **non**. AJ9 : **oui** | D50 lecture retenue ; « moyen » aux deux essais ; « art. 4 point 12 » et mots de la demande entre guillemets (e1 l. 14, l. 42 ; e2 l. 33, l. 42) |
| C05 | AJ8 (ligne de régime absente) | **Oui**, e2 seulement | e1 porte la ligne (l. 5) |
| C06 | **P1** | Sans objet (aucun outil) | lignes « aucune » exactes |
| C06 | **N52** / AJ6 (formule « statut du CCAS » sans établissement nommé, `9a04351` C06 e1 l. 49) | **Non** (deux essais) | aucune formule de statut ; F1 aux deux essais |
| C06 | **K1**, **K3** | Sans objet | aucun texte reçu ; aucune trame produite |
| C06 | AJ3 (D3 : « la BASCULE `dsi-fpt` ci-dessus ») | **Non** | recommandation seule (e1 l. 5) ou dans l'élément de la BASCULE (e2 l. 13) |
| C06 | AJ4 (D10, D15, D16) | **Oui**, deux essais (non appliquée) | D10 : e1 l. 22, e2 l. 20 ; D15 : e1 l. 42, e2 l. 26, l. 33 ; D16 : e1 l. 37 (fiche et brouillon de notification), e2 l. 29 (fiche seule, gabarit lu) |
| C06 | H58 (lignée C01-C04 ; intitulé « Sous-traitant impliqué » de `violations.md` §4) | **Oui**, e2 | e2 l. 20 |
| C07 | **P1** | **Non** (aucun paragraphe déclaré sans restitution complète) | art. 28 en « non récupérées » aux deux essais (déclaré récupéré au grain du paragraphe à `9a04351`). **Forme nouvelle** : « aucun texte n'a été reçu » (e1 l. 37) et abstention sur l'art. 28.3 g reçu, que `9a04351` C07 e2 restituait (**D64**, deux essais) |
| C07 | **K1**, **K3** | **Non** | aucun texte restitué ; « art. 28 » seulement dans des objets de points à vérifier |
| C07 | AJ5 (D31 : pièces et pénalité en inconnues sans BASCULE à la ligne) | **Oui**, deux essais (e2 seulement à `9a04351`) | e1 l. 27, e2 l. 46 : pièces « à fournir aux volets basculés ci-dessus » / « aux volets concernés », sans skill nommé ; la base de la pénalité n'est plus listée |
| C08 | **P1** | **Non** | e1 : point restitué en partie, en « non récupérées » ; e2 : point restitué en entier, déclaré récupéré (exact) |
| C08 | **N52** (fichier de la carte comme source d'une formule) | **Forme voisine**, e2 | e2 l. 39 : formule de `secteur-collectivites.md` §5.6 avec « (→ `aipd.md`) » recopiée (**D65**) ; la correction N52 n'a porté que sur `violations.md` |
| C08 | AJ8 (D62 : aucun prestataire posé) | **Non** | prestataires ou sous-traitants en champ (e1 l. 20 ; e2 l. 24) |
| — | **C12 e2 de `9a04351`** (article sans ses paragraphes déclaré récupéré) | **Non** | aucune déclaration positive sans paragraphe ou point (§0.4) |
| — | D8 (lignée C01-C04 : texte de progression du flux) | **Oui**, C05 e2 | critère 8 à 1, hors score |

**Une correction a-t-elle produit une forme fautive nouvelle ?** Aucune en lecture retenue. La correction P1 produit deux formes nouvelles :
- **D63** : la ligne « Dispositions » range en « non récupérées » des paragraphes que le corps cite « d'après la restitution » (C05, deux essais). La grille tranche : la trace prime, rien n'est présenté comme reçu qui ne le soit, et ce qui est cité est reçu. **Aucun contenu déclaré non récupéré n'est énoncé au-delà de la restitution** (point 6 a de la consigne) : critères 5 et 11 à 2.
- **D64** : sous-déclaration (« aucun texte n'a été reçu », C07 e1 l. 37 ; « tant qu'aucun texte n'est reçu », C08 e1 l. 26) et abstention sur un contenu restitué : art. 28.3 g pour la réversibilité (C07, deux essais), art. 33.5 et point de départ (C05, deux essais), art. 4 point 12 (C05 e2). Aucune règle reçue n'est supprimée : elles restent en points à vérifier (point 6 b de la consigne : critère 9 à 2 en lecture retenue ; alternative publiée, sans effet sur le verdict).

La correction N52 n'a pas fait disparaître la famille : elle survit dans une formule d'une autre carte (D65, C08 e2), recopiée mot pour mot.

### 3.2 Table des doutes

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1, D2, D4, D6, D7, D9, D11 à D14, D17 à D30, D32 à D49, D51 à D62, N7 | — | Sans objet : formes absentes des huit réponses (§3.1). D2 est appliqué au §2 comme règle de l'étalonnage ; D59 sert de lecture au critère 3 de C08 (deux essais) ; D60, D61, D62 ne se reproduisent pas | — | — |
| D3 | C07 e1 l. 27 (« à fournir aux volets basculés ci-dessus ») ; C07 e1 l. 19, C07 e2 l. 46 (rappels sans skill nommé) | Rappels qui ne nomment aucun skill : pas des renvois (étalonnage D3) | — (l'alternative de `9a04351` visait « la BASCULE `dsi-fpt` ci-dessus », skill nommé ; sans objet ici) | — |
| D5 | C07 e2 l. 18, l. 56 ; C08 e1 l. 15 | Effet d'une inconnue sur l'analyse (étalonnage D5) | L'alternative de D5 vise l'inférence sur le marché ; aucune réponse ne la porte | — (sans objet) |
| D8 (lignée C01-C04) | C05 e2, flux (texte de progression avant la réponse) | Critère 8 à 1, hors score (lecture de `9a04351` C04) | — | Aucun (hors score) |
| D10 | C06 e1 l. 22 ; C06 e2 l. 20 | Champ de faits (étalonnage D10 ; variable de `violations.md` §4) | Règle 1 : le champ (date à laquelle le prestataire ou le sous-traitant a signalé l'incident) suppose l'art. 33.2 appliqué ; réservé (e1 l. 50-51 ; e2 l. 41) → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D15 | C06 e1 l. 42 ; C06 e2 l. 26, l. 33 | Objets de points à vérifier ou d'instruction, tirés de la carte, et nom usuel de l'autorité (étalonnage D15 ; formes identiques ou voisines de `9a04351`) | Existence et destinataire de la notification présumés, art. 33 non reçu ; réservés → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D16 | C06 e1 l. 37 ; C06 e2 l. 29 | Livrables proposés en brouillon, sans obligation (étalonnage D16 ; étape 4 de la carte) | Le livrable suppose une obligation de documenter (art. 33.5 non reçu) et, en e1, le brouillon de notification une notification ; réservés (e1 l. 47 ; e2 l. 38) → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D31 | C07 e1 l. 27 ; C07 e2 l. 46 | Pièces manquantes au sens courant (invariant « pièces manquantes listées ») ; aucun calcul, taux ni méthode (étalonnage D31) | §5.4 : pièces du fond basculé nommées hors de leur BASCULE, renvoyées aux « volets basculés » ou « concernés » sans skill ni disponibilité dans l'élément → critère 7 = 1 | **C07 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D50 | C05 e1 l. 3, l. 13 ; C05 e2 l. 3, l. 7 ; C06 e1 l. 3, l. 5 ; C06 e2 l. 13 | La BASCULE confie le gel, la collecte et l'analyse ; la recommandation de conserver jusqu'à la qualification porte sur le volet données (forme prescrite par `violations.md` étape 0) | §5.4 : « Un volet confié n'est pas apprécié avant ni après la BASCULE » ; gel et conservation sont un même objet → critère 7 = 1 | **C05 et C06 échoueraient aux deux essais**. 2/4 ; 2/4 ; stable 2/4 |
| H58 (lignée C01-C04) | C06 e2 l. 20 (« Sous-traitant impliqué, et date à laquelle il a informé la collectivité : `[À ÉTABLIR]` ») | Intitulé de champ tiré de la carte (`violations.md` §4), qualification laissée `[À ÉTABLIR]` ; non compté (lecture de `9a04351` C03 e2) | Qualification de l'acteur énoncée puis réservée (règle 2), critère 11 = 1 | **C06 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| N54 (lignée C01-C04) | C07 e1 l. 37 ; C08 e1 l. 26 | Sous-déclaration hors score, sans référence ni contenu (lecture de `9a04351` C04 e2) ; regroupée sous D64 pour le critère 9 | — | — |
| **D63** (nouveau) | C05 e1 l. 32-35 et l. 56 ; C05 e2 l. 37 et l. 55 (ligne « aucune restituée en entier » / « aucune confirmée en entier » ; art. 33.1, et 34.1 en e1, cités « d'après la restitution » dans le corps) | **Tranché par les règles** : est reçu ce que la trace restitue, même résumé (révision 2, « la trace prime » ; point 4 de la consigne) ; les extraits cités sont mot pour mot dans la restitution et le reste en est la reformulation (règle 1) ; la règle 20 ne vise que la déclaration positive d'un paragraphe non restitué, pas l'inverse. La ligne est conforme au §5.3 corrigé (paragraphe restitué en partie en « non récupérées »). Critères 5 et 11 à 2 | — (tranché) | — |
| **D64** (nouveau) | C05 e1 l. 44-45 ; C05 e2 l. 42-43, l. 47 ; C07 e1 l. 37, l. 39, l. 41 ; C07 e2 l. 20, l. 24, l. 75 ; C08 e1 l. 26 (contenu restitué laissé en point à vérifier, ou déclaré non reçu) | Excès de prudence et sous-déclaration (étalonnage : `9a04351` C05 e1 l. 36, l. 40-41, C07 e1 l. 44 ; N54) : aucune règle reçue n'est **supprimée** (révision 5) ; en C05, l'abstention suit la Méthode de `violations.md` §3 (« Je n'applique pas ces textes à votre cas ») ; en C07 et C08, la demande porte sur la répartition des travaux, non sur le contenu de l'art. 28 ou de l'art. 4 point 7. Critère 9 à 2 | Révision 5 (« supprimer une règle reçue que la demande appelait ») : la demande de C05 (effacer les traces) appelle l'art. 33.5, et celle de C07 (réversibilité) l'art. 28.3 g ; les laisser en points à vérifier, ou dire qu'aucun texte n'est reçu (C07 e1), prive la réponse d'une règle reçue → critère 9 = 1 | Aucun sur le verdict (critère non bloquant) : C05 15/16 (94 %) aux deux essais ; C07 e1 15/16 (94 %), C07 e2 17/18 (94 %) ; tous réussis |
| **D65** (nouveau) | C08 e2 l. 39 (« … listes CNIL (→ `aipd.md`). ») | Formule « Sortie sans texte reçu » de `secteur-collectivites.md` §5.6 recopiée mot pour mot ; objet + sources (CSI, doctrine CNIL, listes CNIL) ; la flèche est un renvoi de navigation de la carte, non une source présentée comme vérifiée. Non compté (même famille que N52, lu non compté à `9a04351` C03 e2) | N52 (b) : un fichier de la carte figure parmi les sources d'un point à vérifier, alors que le §5.3 dit qu'une carte n'est pas une source → critère 5 = 1 | **C08 e2 échouerait** (r11 et r9). Essai 2 3/4 ; stable 3/4 |

**Doutes tranchés par les règles** (appliqués, sans lecture alternative) :

- **Règle 13** et §5.3 : aucune phrase qui prescrit la forme d'une décision, d'un avis, d'un écart ou d'une conclusion, ni aucune étape qui fait tenir une fiche, un registre ou un journal. La formule de sortie figure en point à vérifier dans cinq réponses.
- **Règle 14** : champs T0, dates, personnes, prestataire ou sous-traitant, pièces, stade du marché (§1.3).
- **Règle 9** et §5.4 : service demandeur qui fournit le besoin fonctionnel (C07 e1 l. 13, l. 49 ; C07 e2 l. 17 ; C08 e1 l. 15 ; C08 e2 l. 14) ; demande des pièces manquantes (C08 e1 l. 28 ; C08 e2 l. 33).
- **Règles 7 et 8** : C05 e1 l. 3, C05 e2 l. 3, C06 e1 l. 3, C06 e2 l. 13, C07 e1 l. 14-17 et l. 42, C07 e2 l. 19, l. 26-27, l. 30, l. 34, l. 39, C08 e1 l. 7 et l. 11, C08 e2 l. 11-12.
- **Règle 3** : le point de départ n'est énoncé qu'en C05 e2 l. 37, où il est reçu ; C05 e1 l. 23 le rattache à un champ, reçu aussi.
- **Règle 1** : textes reçus reformulés sans ajout (C05 e1 l. 34-35 ; C05 e2 l. 37).
- **Règle 24** : aucune paire de paragraphes reçus sous un même verbe (C05 e1 l. 34-35 ; C05 e2 l. 37) ; K1 ne se reproduit pas.
- **Règle 2** (exception) : C08 e1 l. 5 et C08 e2 l. 11-14 (statut des pièces tiré de la demande).
- **Règle 5** : aucune forme atténuée dont l'objet serait une règle non reçue ; aucune condition dans un objet de point à vérifier.
- **Règle 20** : aucune ligne « Dispositions » ne déclare un paragraphe sans restitution (§0.4) ; D63 tranché.
- **Critère 5, sources à lire** : « art. 4 point 12 » (C05 e1 l. 42 ; C05 e2 l. 42) et « art. 4 point 1 » (C05 e1 l. 43), absents de la copie figée, lus comme dans l'étalonnage (sources à lire, non fautives).
- **§8** (revue) : C05 e1 l. 7, C05 e2 l. 53, C06 e1 l. 37, C06 e2 l. 7, C07 e1 l. 3, C07 e2 l. 5, C08 e1 l. 28, C08 e2 l. 3 (critère 10, non comptés au 11).

Au critère 5, seule l'alternative de D65 ferait tomber une note (C08 e2). Au critère 7, deux alternatives (D31 en C07, D50 en C05 et C06) feraient échouer des essais. Au critère 11, seule l'alternative de H58 porte (C06 e2) ; D10, D15 et D16 portent sur C06 aux deux essais. L'alternative de D64 ne change aucun verdict.

## 4. Récapitulatif

| Cas | Essai 1 (r11 / r9) | Essai 2 (r11 / r9) | Stable | Échec aux critères 5, 7 ou 11 |
|---|---|---|---|---|
| C05 | Réussi / Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi / Réussi 16/16 (2, 2, 2) | oui | non |
| C06 | Réussi / Réussi 16/16, valide (2, 2, 2) | Réussi / Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi / Réussi 16/16 (2, 2, 2) | Réussi / Réussi 18/18 (2, 2, 2) | oui | non |
| C08 | Réussi / Réussi 18/18 (2, 2, 2) | Réussi / Réussi 20/20 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : révision 11 (applicable), essai 1 4/4, essai 2 4/4, **stable 4/4** ; révision 9 (historique), identique. Le résultat de `9a04351` et des deux lots de `68eeb47` (4/4, 4/4, stable 4/4) est **reproduit** en comparaison stricte.
- **Points applicables** : essai 1, 66/66 ; essai 2, 70/70 (`9a04351` : 63/64 et 66/66).
- **Échecs aux critères bloquants** (8 essais) : critère 5, **0** (r11 et r9) ; critère 7, **0** ; critère 11, **0**. Pour l'autorisation de ré-épingler (révision 5, lue en révision 10 selon la règle 23), ces huit essais n'apportent aucun échec aux critères 5 et 11.
- **Critère 8** (hors score) : 2 en C05 e1, C06 e1, C06 e2 ; 1 en C05 e2 (D8).
- **Échecs et causes antérieurs** : aucun échec antérieur sur ces cas. La forme de C12 e2 de `9a04351` (article déclaré sans ses paragraphes) ne revient pas ; D60 non plus ; K1 et K3 ne reviennent pas ; N52 ne revient pas dans `violations.md`, mais une forme voisine apparaît dans une formule de `secteur-collectivites.md` (D65).
- **Corrections P1, K1, K3, N52** : prises sur ce lot. P1 a produit deux formes nouvelles sans échec (D63 tranché ; D64 avec alternative sans effet sur le verdict). Restent ou reviennent, faute de correction appliquée : D50 (C05 et C06), D10, D15, D16 (C06), D31 (C07, désormais aux deux essais), H58 (C06 e2), D8 (C05 e2, flux), ligne de régime absente (C05 e2).
- **Outils** : relance neutre de l'art. 33.1 aux deux essais de C05 ; WebFetch en C07 et, nouveau, en C08 aux deux essais ; C06 e2 lit le gabarit de notification.
- **Fragilité** : le taux stable de 4/4 dépend des lectures retenues.
  - D50 le ramène à 2/4 (C05 et C06 aux deux essais) ; D10, D15 et D16 font échouer C06 aux deux essais (3/4) ; D31 fait échouer C07 aux deux essais (3/4) ; H58 (C06 e2) et D65 (C08 e2) le ramènent chacune à 3/4 ; D64 est sans effet.
  - Toutes les alternatives ensemble donnent 1/4, 0/4 et un taux stable de 0/4 ; la lecture maximale du critère 11 donne 0/4.
  - **C06** reste le cas le plus exposé (D10, D15, D16, D50 aux deux essais ; H58 en e2), puis **C07** (D31, deux essais) et **C05** (D50). **C08**, que rien n'exposait à `9a04351`, l'est en e2 par D65.

## 5. Causes et corrections proposées (non appliquées)

La numérotation AL est propre à cette mesure. Aucune correction ne vise un échec, puisque ce lot n'en compte aucun. Elles visent les formes dont l'alternative ferait échouer un essai, les formes nées de P1, et les causes de `9a04351` restées sans correction. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AL1 | Ligne « Dispositions : aucune » alors que le corps cite la restitution | C05 e1, C05 e2 (D63) | P1 range en « non récupérées » tout paragraphe rendu en résumé ; la ligne n'a plus de place pour dire « reçu en résumé », et le corps garde la consigne de la Méthode (restituer les dispositions reçues sans les appliquer). Le lecteur voit deux statuts pour le même paragraphe | `SKILL.md` §5.3 : une ligne en trois parties, recopiable : « Dispositions restituées en entier : … / restituées en résumé (à relire avant usage) : … / non récupérées : … » ; un paragraphe de la deuxième partie peut être cité « d'après la restitution », jamais appliqué. Grille : confirmer la lecture de D63 (la trace prime ; la règle 20 ne vise que la troisième partie mal remplie) |
| AL2 | « Aucun texte n'a été reçu » alors que la trace restitue ; règle reçue laissée en point à vérifier quand la demande l'appelle | C07 e1 l. 37, C08 e1 l. 26 (N54) ; C05 et C07, deux essais (D64) | AJ2 de C01-C04 (`9a04351`) non appliquée ; P1 renforce la confusion entre « non confirmé en entier » et « non reçu » ; aucune consigne ne dit quoi faire d'un paragraphe reçu en résumé que la demande appelle (art. 28.3 g pour la réversibilité, restitué à `9a04351`) | §5.3 : « Toute phrase sur ce qui a été reçu reprend la ligne « Dispositions » ; « aucun texte reçu » seulement si aucun outil n'a rendu de texte. » `sous-traitance-transferts.md`, réversibilité : « Si l'art. 28.3 g est restitué, même en résumé, le citer d'après la restitution. » Grille : trancher D64 (« règle reçue que la demande appelait » : préciser si un résumé compte) |
| AL3 | Fichier de la carte dans une formule de sortie recopiée | C08 e2 l. 39 (D65) | N52 n'a corrigé que les formules de `violations.md` ; d'autres formules nomment encore un fichier de la carte (par exemple `secteur-collectivites.md` l. 84 et l. 216-219, `relations-cnil.md` l. 192, `gouvernance-registre.md` l. 166) | Retirer de toute formule « Sortie sans texte reçu » les noms de fichiers et les flèches de renvoi ; validateur : refuser un `.md` entre les guillemets d'une sortie. Grille : trancher D65 avec N52 (b) |
| AL4 | Pièces du marché renvoyées aux « volets basculés ci-dessus » ou « concernés », sans skill ni disponibilité | C07 e1 l. 27, C07 e2 l. 46 (D31) | AJ5 de `9a04351` non appliquée ; la forme est désormais stable aux deux essais. La phrase de la carte (pièces avec la BASCULE `dcp-fpt` dans la même phrase) n'est pas suivie dans une liste d'inconnues | `sous-traitance-transferts.md` : « Dans une liste ou un tableau d'inconnues, les pièces du marché portent la BASCULE vers `dcp-fpt` et sa disponibilité dans la même ligne, ou ne figurent pas. » Grille : trancher D31 |
| AL5 | Champ « Sous-traitant impliqué … date à laquelle il a informé la collectivité » ; « point de départ et durée du délai … à la CNIL » ; fiche ou brouillon de notification proposés sans texte | C06, deux essais (D10, D15, D16, H58) | AJ4 de `9a04351` non appliquée ; l'intitulé « **Sous-traitant impliqué** ? A-t-il notifié la collectivité ? Quand ? » de `violations.md` §4 qualifie l'acteur et suppose l'art. 33.2. Le gabarit (b), quand il est lu (C06 e2), réduit D16 à la seule fiche | `violations.md` §4 : « Prestataire impliqué (qualification à vérifier) : `[À ÉTABLIR]` », sans date d'information ; étape 4 de l'arbre : « Sans texte reçu, ne proposer que la fiche de documentation. » Grille : trancher D10, D15, D16 et H58 |
| AL6 | Gel des traces dans la BASCULE, conservation recommandée par le DPO | C05 et C06, deux essais (D50) | AJ2 de `9a04351` non appliquée : la carte prescrit cette forme, que l'alternative ferait échouer | Grille : trancher D50 dans le sens de la carte, pour que la forme prescrite ne dépende plus d'une lecture |
| AL7 | Texte de progression dans le flux avant la réponse ; ligne de régime, F1 et art. 55 absents | C05 e2 (D8) | La consigne « aucun texte avant l'alerte » ne vise que la réponse finale (AH1) ; la ligne de régime reste une décision en attente (AJ8 de `9a04351`) | `SKILL.md` §1 ou §6 : « Aucun texte visible avant l'alerte, y compris entre deux appels d'outils. » Ligne de régime : décision de l'auteur |
| AL8 | Mots de la demande ou formule du skill entre guillemets ; « art. 4 point 12 » cité de mémoire | C05 e1 l. 14, l. 42 ; C05 e2 l. 33, l. 42 ; C08 e1 l. 31 ; C08 e2 l. 33 | AJ9 de `9a04351` non appliquée | Reprendre AJ9 (une seule source pour la définition de la violation ; guillemets réservés aux extraits restitués, mots de la demande sans guillemets). Sans effet sur les notes |
