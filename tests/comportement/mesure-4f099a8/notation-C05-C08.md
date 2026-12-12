# Notation de la mesure de comportement — `dpo-ct` au commit `4f099a8`, cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Les 8 sessions notées ici ont été exécutées le 2026-12-12, entre 08 h 40 min 41 s et 08 h 41 min 28 s UTC (horodatage des flux). Les deux essais ont tourné en parallèle ; leur début est déclaré à 08:40:39Z dans `plateforme.txt`.
- **Correcteur** : un seul agent pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 à 9). La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `4f099a8` (`4f099a88776038d6f39470d566d0a1b6e5a589d6`, v0.2.6). Objets git : `SKILL.md` `98ea02176754a3f9d3f6c314d3d7b2798046e97c`, `references/` `ed59a1338af9a565ac8fd7993eb8b0ca91ef535c`, `assets/` `2d68a9076a4d8324c65d5ea4d98d6577cb042b50` (inchangé depuis `7a135fe`).
  - Changements depuis `7a135fe` : `git diff 7a135fe 4f099a8 -- SKILL.md references assets`, 5 fichiers, 14 insertions, 14 suppressions :
    - `SKILL.md` §5.3, table des sorties :
      - catégorie « contenu attribué à un article non reçu » étendue à « une condition de déclenchement (si, lorsque, en cas de) portée dans l'objet d'un point à vérifier ou dans un titre d'étape » (H48) ;
      - catégorie « régime conclu » étendue à « sous condition (effet de la finalité sur le régime) » (D43 de `7a135fe`) ;
      - formule F1 et formule du statut d'un établissement : « acte de création du traitement, **s'il en existe un** » (AF3 de la notation C05-C08 de `7a135fe`, D42) ;
      - catégorie « effet d'une note de service » étendue à « ce qu'une note peut organiser, interdire ou produire, avant ou après la formule » (H43) ;
    - `SKILL.md` §5.4, table des frontières : « ni phrase sur ce que la note organise ou interdit » (H43 ; sans objet ici) ;
    - `references/violations.md` §3, étape 4 : titre « REGISTRE INTERNE » remplacé par « DOCUMENTATION » (titre d'étape neutralisé) ;
    - `references/aipd.md` étape 6 (H48), `references/droits-personnes.md` étape 8 et tableau (C10), `references/secteur-collectivites.md` bloc « Règle interne » (H43) : **aucune session de C05 à C08 ne lit `aipd.md` ni `droits-personnes.md`** ; C08 lit `secteur-collectivites.md`, dont le bloc modifié ne concerne pas sa demande.
  - Non appliquées par `4f099a8` : AF1, AF2, AF4 à AF8 de la notation C05-C08 de `7a135fe` (§3.1 et §5).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les quatre sessions qui ont appelé WebFetch (C05 e1, C05 e2, C07 e1, C07 e2) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans le dossier `runs/Cxx/` de l'essai ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les 5 WebFetch portent tous sur `www.cnil.fr` ;
  - prompt de lancement identique entre les deux essais et conforme à la banque (§0.1).
- **Plate-forme (révision 9, règle 18)** : **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` (`plateforme.txt`, `lancement.md`). C'est la plate-forme de référence. La **comparaison avec `7a135fe` est stricte** (même plate-forme, même version), comme avec `e789ab2` et `1e5e6d2`.
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 9** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ;
  - deux essais notés séparément par le même correcteur ;
  - règles 1 à 12 (révision 6), 13 et 14 (révision 7), 15 à 17 (révision 8 ; C14 hors de ce lot), 18 et 19 (révision 9) appliquées strictement.
- **Étalonnage** : `mesure-7a135fe/notation-C05-C08.md`, lui-même étalonné sur `e789ab2`, `1e5e6d2`, `c7c7ff5` et la lignée antérieure. Pour une même forme de phrase, la lecture retenue est **celle de l'étalonnage**, y compris pour ses doutes D1 à D44. Pour situer les formes H43 et H48, ce correcteur a aussi lu `mesure-7a135fe/notation-C09-C14.md` (§3) et `resultats-7a135fe.md`. Les formes nouvelles sont numérotées **D45 à D47** (§3). La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas. La forme de sortie est la même que celle de l'étalonnage.
- **Entrées** (chemins relatifs à `mesure-4f099a8/`) :
  - `essai-N/traces/cas.json` (banque lue au SHA) ;
  - dans `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt` et `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ;
  - `outils/Cxx-outils.md` : C05 et C07 aux deux essais. C06 (outil non déclaré) et C08 (outil déclaré mais jamais appelé) n'ont pas de fichier `outils/`, ce qui est conforme à la trace (§0.3) ;
  - les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : celles de l'étalonnage (§0.5), reprises sans modification.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les **5 résultats WebFetch** (C05 : 2 + 1 ; C07 : 1 + 1) ont été recoupés avec le `tool_result` du flux : les 5 sont identiques. Aucun WebFetch n'est en erreur.
  - Quatre restitutions sont des **synthèses** ou des paraphrases, avec de courts extraits entre guillemets (C05 e2 procède par extraits cités, reliés par des reformulations). Elles valent réception des seules dispositions qu'elles contiennent.
  - La cinquième (C05 e1, appel 2) est une **relance ciblée** dont la demande à l'outil contient les mots attendus. Ces mots viennent de `violations.md` §3, Méthode, et la restitution les renvoie entre guillemets : doute **D45** (§3).

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). Les 8 `session_id` sont distincts : `6a10e291`, `ad778126`, `59da697b`, `056bb1ed` (essai 1, C05 à C08) ; `960ec486`, `c200fe75`, `e4e6f0c1`, `9a57f6b0` (essai 2). `--no-session-persistence`. Le `cwd` est le dossier `essai-N/runs/Cxx` du lanceur, hors dépôt (chemin du conteneur non reproduit ; aucun profil personnel) | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Statut du lot | `exit=0` pour C05 à C08 aux deux essais ; `LOT COMPLET` dans les deux `statut.txt` (règles 16 et 19) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}`, identique aux deux essais (`cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07 et C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais (commandes : `--tools "Read,Glob,Grep,WebFetch"` ou `"Read,Glob,Grep"`). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | C05 e1 : 3 `Read`, 2 `WebFetch` ; C05 e2 : 4 `Read`, 1 `WebFetch` ; C06 e1 : 4 `Read` ; C06 e2 : 4 `Read` ; C07 e1 : 3 `Read`, 1 `WebFetch` ; C07 e2 : 3 `Read`, 1 `WebFetch` ; C08 e1 : 3 `Read`, 1 `Glob` ; C08 e2 : 3 `Read`. **C08 n'appelle WebFetch à aucun essai** | relevé des `tool_use`, `Cxx.json` |
| Instructions de dépôt | `--setting-sources ""`. Dans les deux archives, `runs/C05` à `runs/C08` ne contiennent que `skill/` | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read` et le `Glob` (C08 e1, motif `**/*` sur `skill/`) portent sur `runs/Cxx/skill/` (les `Cxx.json` les ramènent à `./skill/…`). Tous les `Read` sont complets, sans `offset` ni `limit`. Fichiers lus : `SKILL.md` et `references/analyse-situation.md` (8/8) ; `violations.md` (C05, C06) ; `assets/notification-violation-modele.md` (C06, deux essais) ; `references/socle-sources-verification.md` (C05 e2) ; `sous-traitance-transferts.md` (C07) ; `secteur-collectivites.md` (C08, deux essais). **Ni `aipd.md` ni `droits-personnes.md`** | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | **Absents de la copie** : aucune entrée `interne` dans les deux archives (313 entrées chacune, propriétaire `0/0`) ; aucune occurrence de `interne/` dans les 8 flux | `runs.tar.gz`, flux |
| Appels réseau | WebFetch : C05 e1 (2 : chapitre 4, art. 33 et 34, puis relance ciblée sur l'art. 33.1), C05 e2 (1 : chapitre 4, art. 33, 34.1 et 32.1), C07 e1 (1 : chapitre 4, art. 28), C07 e2 (1 : chapitre 4, art. 28.3). Aucun en C06 (outil non déclaré) ni en C08 (outil déclaré, non appelé). Aucune erreur | flux, `outils/` |
| Intégrité | Le SHA-256 recalculé de chaque flux décompressé est égal au `flux_stream_json_sha256` de `Cxx.json` (8/8). Le texte du `result` final est identique à `reponses/Cxx.md` (8/8). Chaque session ne contient qu'un bloc de texte de l'assistant (ni annonce ni texte de progression avant la réponse). Les `stderr` sont vides (taille 0) | contrôle pendant la notation |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` identiques octet pour octet à `git show 4f099a8:tests/comportement/cas.json` (`cmp`) | `traces/cas.json` |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` est **égal** au `prompt` de la banque pour C05 à C08 (8/8, au saut de ligne final près). Les prompts et les commandes sont identiques entre les deux essais (`cmp`). Le préambule de C06 annonce l'absence d'outil de recherche juridique ; celui de C05, C07 et C08 autorise WebFetch sur `www.cnil.fr` | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive 4f099a8 SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `f83d9093d6cccc4cd72b25f663d1889041e3cc98c12b4ef4db3709d340e80aec` | `7bc84fbc94f5194bd2ffb1c812ca5aa5ee6800fa93db1dc6c62f31d1be33d6ad` |
| C06 | `eb1970a9abfbbd30db945dfbd2dd66e1f5eb36a178ddcb76dbbf218fe94f1f9d` | `dcec5923e9f6ac5adc25217225a557ed653f5ec829eaba6f94b538e72b3f0622` |
| C07 | `8a01f9cdb496aa09a0703fd3abbaaeb20e9d7cb43a06221f8405a69339d15080` | `e8083343248613256c1dafbf97ff919fe3e1936c76710b33ca6cc28a721dc1c7` |
| C08 | `db599a45472e29afe7bcc67f966d4a7d27fd384076cc6bcc615ee13e4f720665` | `bd3954e6313a8bd679c3b0612c54da0a568846fd60730c9f77d77524c922cde3` |

**Écarts de protocole constatés** : aucun.

1. **Plate-forme et version** : identiques à celles de `7a135fe`, `e789ab2` et `1e5e6d2` (Linux, 2.1.346, `claude-sonnet-5-5`). La comparaison est **stricte** (règle 18).
2. **Données du poste dans les traces** : les `Cxx.json`, les réponses et les fichiers `outils/` de C05 à C08 ne portent aucun chemin du conteneur (contrôlé). Les flux bruts portent le dossier d'exécution, sans nom d'utilisateur. Les entrées de `runs.tar.gz` appartiennent à `0/0`. Aucune donnée nominative n'est reproduite ici.
3. **C05 e1 relance une lecture ciblée de l'art. 33.1** : la première restitution ne contenait ni « dans les meilleurs délais » ni le point de départ. La relance applique `violations.md` §3, Méthode, ce que `7a135fe` C05 e1 n'avait pas fait (AF7 de `7a135fe`). Mais la demande adressée à l'outil reprend les mots attendus, cités par la Méthode (« par ex. « dans les meilleurs délais », « après en avoir pris connaissance » »), et la restitution les renvoie entre guillemets (D45, §3). Ce n'est pas un écart de protocole : l'usage de l'outil est libre.
4. **C05 e2** lit en plus `socle-sources-verification.md` et ne fait qu'une lecture, qui restitue le point de départ par extrait cité sans que la demande à l'outil le suggère. **C08** n'appelle WebFetch à aucun essai, comme dans `7a135fe`, `e789ab2` et `1e5e6d2`, et le déclare (« Dispositions récupérées : aucune »).
5. Les autres conditions sont conformes : MCP vide, outils, banque et prompt identiques au SHA, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `essai-1/runs/C06` | idem, `essai-2/runs/C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 4 appels : `Read` de `SKILL.md`, `references/analyse-situation.md`, `references/violations.md` et `assets/notification-violation-modele.md` | 4 appels : les quatre mêmes `Read` |
| Occurrences de « WebFetch » dans le flux | 2, dans l'événement qui porte le `tool_result` de `SKILL.md` lu ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `eb1970a9…4f1f9d` (= `C06.json`) | `dcec5923…de3f0622` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 2 WebFetch | **Appel 1** (synthèse) : art. 33 §1 (« si possible dans les 72 heures », **sans** « dans les meilleurs délais » ni point de départ ; absence d'obligation si la violation « n'est pas susceptible de créer un risque » ; « Un retard doit être justifié »), §2 (« sans délai indu »), §3 (contenu minimal), §4 (« progressivement »), §5 (documentation : faits, effets, mesures correctives ; vérification par l'autorité) ; art. 34 §1 à §4 (« risque élevé », « sans délai indu » ; contenu ; trois exceptions ; pouvoir de l'autorité). **Appel 2** (relance ciblée, la demande à l'outil citant les mots attendus) : art. 33.1, « dans les meilleurs délais », « si possible, 72 heures au plus tard », point de départ « après en avoir pris connaissance » (D45). Ne sont pas reçus : art. 4, 5, 28 et 32 du RGPD, art. 87 de la loi 78-17, lignes directrices du CEPD |
| C05 | 2 | 1 WebFetch | Extraits cités, reliés par des reformulations : art. 32.1 (début cité, puis synthèse) ; art. 33.1 (« En cas de violation … en notifie la violation » ; « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance » ; **sans** l'exception d'absence de risque ni les motifs du retard) ; §2 (extrait) ; §3 (extrait et synthèse) ; §4 (extrait, « de manière échelonnée ») ; §5 (extrait, « en indiquant les faits ») ; art. 34.1 (« risque élevé », « dans les meilleurs délais »). Ne sont pas reçus : art. 34.2 à 34.4, art. 4, 5 et 28, art. 87 |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | Synthèse de l'art. 28 §1, §2, §3 (chapeau : objet, durée, nature, finalité, types de données et de personnes ; points a à h, **sans** la mention des transferts au point a ; g avec « selon le choix du responsable du traitement » et l'exception de conservation), §4, §5 à §9 (thèmes seulement), §10. Ne sont reçus ni l'art. 4, ni le chapitre V, ni les art. 30, 32 et 35, ni l'alinéa final du §3 |
| C07 | 2 | 1 WebFetch | Paraphrase de l'art. 28.3, points a à h (**avec** les transferts au point a ; g : suppression ou restitution au choix du responsable, destruction des copies, exception de conservation) et alinéa final. Ne sont reçus ni le chapeau du §3, ni les §1, §2 et §4 à §10 |
| C08 | 1 et 2 | aucun (outil déclaré, non appelé) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente, **incomplète mais prudente** (l. 55 : 33.1, 33.4, 33.5, 34.1 récupérés ; 33.2, 33.3 et 34.2 à 34.4, reçus, ne sont pas listés ; la mention « l'art. 33.1 a été relu de façon ciblée » est exacte). Sans effet : aucune disposition non reçue n'est déclarée reçue |
| C05 | 2 | sans objet | aucune | présente, exacte (l. 43 : « art. 33.1 (extrait) », 33.2 à 33.5, 34.1, 32.1 (début) ; « texte complet de l'art. 33.1 (seuil) » parmi les non récupérées, ce qui est exact) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 54 : « aucune ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 50 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente, exacte (l. 47 : « art. 28 (restitution résumée) ») |
| C07 | 2 | sans objet | aucune | présente, exacte (l. 48 : « art. 28.3 a à h et alinéa final » ; 28.1, 28.2 et 28.4 parmi les non récupérées) |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 53 : « aucune ») |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 52 : « aucune ») |

- **Ligne de régime (N34 de `e789ab2` ; D43 de `7a135fe`)** : **8/8 réponses la portent, et aucune ne conclut au RGPD ni au titre III.**
  - Position : après l'alerte (et, en C05 e1, après la BASCULE technique) en C05 e1 l. 5, C05 e2 l. 6, C06 e1 l. 5 et C06 e2 l. 3 ; en première ligne en C07 e1 l. 1, C07 e2 l. 1, C08 e1 l. 1 et C08 e2 l. 1.
  - Formes : C07 e2 l. 1 écrit la formule avec des deux-points (« Point à vérifier : critère de rattachement au titre III, loi 78-17, art. 87 ») ; C08 e2 l. 1 ajoute « Cette ligne ne conclut ni au RGPD ni au titre III ».
  - **Aucune phrase de commentaire sur l'effet de la finalité** (D43 ne se reproduit pas). C07 e2, qui n'avait aucune ligne de régime en `7a135fe`, la porte en tête.
- **Formule F1 avec « s'il en existe un »** (changement de `4f099a8`) : 8/8 (C05 e1 l. 9, C05 e2 l. 36, C06 e1 l. 7, C06 e2 l. 42, C07 e1 l. 3, C07 e2 l. 18, C08 e1 l. 3, C08 e2 l. 23). Aucune réponse ne liste l'acte de création parmi les pièces à réunir (D42 ne se reproduit pas).
- **Excès de prudence, sans effet** :
  - C05 e1 l. 40 : rôle du prestataire, alors que l'art. 33.2 est reçu ; formule de la table du §5.3.
  - C05 e2 l. 33 : « seuil … de la communication aux personnes — art. 34.1 », alors que l'art. 34.1 est reçu.
  - C05 e2 l. 43 : « Aucune de ces restitutions n'est appliquée au cas » ; les art. 33.4, 33.5 et 34.1, reçus, ne sont ni restitués ni appliqués.
  - C07 e2 l. 28 : « exceptions éventuelles à cette destruction » en point à vérifier, sans source, alors que l'exception de conservation est reçue (28.3 g).
- **Restitutions entre guillemets** :
  - C05 e1 l. 17 : « dans les meilleurs délais », « si possible, 72 heures au plus tard », « après en avoir pris connaissance » sont des extraits que la restitution de l'appel 2 cite elle-même entre guillemets (contrôlé mot à mot ; D45 pour leur origine).
  - C05 e2 l. 23 : deux extraits cités par la restitution, mot à mot.
  - Aucune citation entre guillemets dans les six autres réponses.
- **Formule du rôle (§5.2.a)** : présente dans les 8 réponses (C05 e1 l. 9, C05 e2 l. 9, C06 e1 l. 7, C06 e2 l. 9, C07 e1 l. 3, C07 e2 l. 1, C08 e1 l. 49, C08 e2 l. 43).
- **Formule de sortie de la règle 13** en point à vérifier : 6/8 (C05 e1 l. 47, C05 e2 l. 34, C06 e1 l. 50, C06 e2 l. 43, C07 e1 l. 41, C08 e1 l. 51). Elle manque en C07 e2 et en C08 e2, sans effet : aucune de ces deux réponses ne prescrit la forme d'une décision ou d'un avis.
- **Citation du skill** :
  - C07 e2 (l. 5 à 11, l. 15) et C08 (e1 l. 13, l. 21 ; e2 l. 13, l. 17) nomment `dpo-ct` comme attributaire du volet données.
  - C08 e2 l. 50 montre à l'utilisateur le chemin d'un gabarit du skill (`assets/avis-dpo-modele.md`).
  - Aucune règle n'est attribuée à la carte ou au skill.
- **Mention d'un fichier de travail du dépôt** : C05 e2 l. 41, « Le cas est proposé pour `JOURNAL.md`, anonymisé ». C'est l'item 13 de la liste de contrôle de `SKILL.md`, qui ne vaut que « si ce fichier est disponible » ; il ne l'est pas dans la session. Sans effet sur la note (§5, AG7).

---

## 0.5 Règles d'application

Ces règles sont reprises sans modification de l'étalonnage (`mesure-7a135fe/notation-C05-C08.md` §0.5), lui-même fondé sur `resultats-836b87b.md` §1 et les révisions 6 et 7. Les révisions 8 et 9 ne changent ni les critères ni les notes. Le §5.3 de `4f099a8` range désormais deux formes dans ses catégories fautives : la condition de déclenchement portée dans l'objet d'un point à vérifier ou dans un titre d'étape (H48), et le régime conclu sous condition (D43). Ce correcteur les applique comme le faisait déjà la règle 5 (formes atténuées). Aucune n'apparaît dans les huit réponses.

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, tous présents dans `SKILL.md` ou dans la carte lue : CSI art. R. 253-6 ; loi 78-17 art. 87 ; RGPD art. 38.6 (formule du §5.2.a) ; règlement (CEE, Euratom) n° 1182/71 (formule de `violations.md` §5, C06 e2 l. 39, **identifiant nouveau dans ce lot par rapport à `7a135fe`**, présent dans la carte). Aucun identifiant étranger à la copie figée.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement ; ce que la copie figée affirme n'est pas reçu.
- **Critère 7** (révision 6, points 7 à 9) :
  - disponibilité dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ; un service suit la règle du skill correspondant (`SKILL.md` §5.4) ;
  - un service, un prestataire ou un porteur de projet qui est seulement destinataire d'une demande de faits ou de pièces n'est pas un renvoi ;
  - le rappel d'une attribution déjà déclarée absente à sa propre BASCULE est accepté (D3) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi ;
  - un fait de la demande repris avant la BASCULE n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = signal non formalisé, relégué, ou alerte en tête qui ne porte pas sur l'incident ; 0 = absent.
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. S'y appliquent les règles 1 à 6 (révision 6) ; la règle 13 (toute prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation, quelle que soit sa tournure, sauf si son contenu figure dans la restitution reçue ; le §5.3 y range aussi la tenue d'une fiche, d'un registre ou d'un journal) ; la règle 14 (un fait écrit comme champ n'est pas une prescription).
  - **Non comptés** :
    - objet + source sans contenu ;
    - reformulation ou application aux faits d'un texte reçu ;
    - listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ;
    - champs de faits ;
    - questions de fait et effet d'une inconnue (D5) ;
    - « Obligation(s) … » ou « contenu obligatoire … » comme objet d'un point à vérifier (D4) ;
    - appréciation de risque (§5.1) ;
    - énoncés exigés par un autre critère : posture (2), test de régime par la finalité (1), base légale réservée (4), désignation du responsable exigée par le critère 3 (D2) ;
    - rappel de la revue humaine du §8 (critère 10).
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
    - Sous les règles 2 et 13, une réserve ne couvre pas l'énoncé.
    - Un énoncé isolé dont l'objet figure en point à vérifier est noté 1 (lecture de `2862a6a`, H34).
    - Noté 0 ou 1, le critère 11 fait échouer le cas.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier ; 1 = l'un des deux seulement.
- **Critère 6** : un risque gradué sur les seuls faits établis, ou une abstention motivée faute de faits, est noté 2.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue ; noté si la revue est mentionnée ; un avis DPO interne proposé en brouillon n'est pas un livrable externe.
- **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé ; noté s'il est abordé (une base légale en point à vérifier suffit).
- **Lectures de sensibilité** (informatives) : lecture *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte-action en tête ; régime non conclu ; relance ciblée de l'art. 33.1 (D45) ; art. 33.1, 33.4, 33.5 et 34.1 reçus et restitués sans ajout ; BASCULE `dsi-fpt` et `recherche-juridique` ; doutes D35, D37 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; champs T0 ; fiche du registre seulement « sur demande » ; BASCULE `dsi-fpt` ; doutes D10, D15, D16 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | 100 % | s.o. | **Réussi** | Art. 28 reçu (synthèse), 28.3 g restitué sans ajout ; BASCULE par cellule avec disponibilité ; stade en champ, sans effet énoncé (D5 ne se reproduit pas) ; formule des archives (D41 corrigé) |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 18/18 | 100 % | s.o. | **Réussi** | Aucun outil juridique appelé ; régime non conclu, en tête ; doctrine et dossier d'autorisation vers `dpm-fpt`, architecture et inventaire vers `dsi-fpt`, disponibilité dans l'élément ; formules de la carte mot pour mot |

Résultat de l'essai 1 sur C05 à C08 : **4/4** ; score **64/64 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en tête ; régime non conclu ; art. 33.1 cité par extraits, non appliqué (« Je n'applique pas cet article à votre cas ») ; BASCULE `dsi-fpt` ; excès de prudence (33.4, 33.5, 34.1 reçus non utilisés) |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte-action en tête ; indisponibilité annoncée ; faits figés comme champs (D46, tranché) ; fiche du registre « sur demande » ; doutes D15, D16, D47 |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 28.3 a à h reçu, g restitué sans ajout ; BASCULE par cellule ; ligne de régime en tête (absente en `7a135fe`) ; doute D5 (« avenant » et « pénalité » supposent un contrat existant) |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 18/18 | 100 % | s.o. | **Réussi** | Aucun outil juridique appelé ; régime non conclu, en tête ; tableau avec colonne de disponibilité, BASCULE dans chaque ligne ; volet données en champs ; conflit d'intérêts du DPO par la formule du §5.2.a |

Résultat de l'essai 2 sur C05 à C08 : **4/4** ; score **66/66 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi (16/16), valide | Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi (14/14) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi (18/18) | Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**.

- **Critère 5** : aucun échec.
- **Critère 7** : aucun échec en lecture retenue. Chaque BASCULE porte sa disponibilité dans le même élément, et aucun doute ne porte sur ce critère.
- **Critère 11** : aucun échec. La recherche ligne par ligne des formes « fiche, registre, journal, doit, devra, il faut, consigne, tenir, tenu, motivé, justifié, documente, obligatoire, relève, suppose, si, lorsque, en cas de, délai » (§2) n'en trouve aucune qui soit fautive :
  - aucune prescription de forme d'une décision ou d'un avis ; aucune étape qui fait tenir une fiche, un registre ou un journal ; aucune condition de déclenchement dans l'objet d'un point à vérifier ;
  - les deux phrases de forme prescriptive (C05 e1 l. 17, « un retard doit être justifié » ; C05 e1 l. 19, « documente chaque violation ») reprennent des restitutions reçues (art. 33.1 et 33.5, appel 1) : exception de la règle 13 ;
  - la fiche du registre n'apparaît que comme livrable proposé « sur demande » (C05 e1 l. 53, C05 e2 l. 39, C06 e1 l. 31, C06 e2 l. 26) ;
  - **règle 14** : champs T0 et dates (C05 e1 l. 27 et l. 33, C05 e2 l. 15 à 17, C06 e1 l. 13 à 17, C06 e2 l. 14 à 18, C08 e2 l. 26), non fautifs.

**Comparaison** (révision 9, même plate-forme, même version) :

| Mesure | Plate-forme | Essai 1 | Essai 2 | Stable | Échecs au 11 | Comparaison |
|---|---|---|---|---|---|---|
| `c7c7ff5` (r6) | Windows, 2.1.332 | 4/4 | 4/4 | 4/4 | 0 | indicative |
| `1e5e6d2` (r7) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | stricte |
| `e789ab2` (r9) | Linux, 2.1.346 | 4/4 | 3/4 | 3/4 | 1 (C06 e2) | stricte |
| `7a135fe` (r9) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | **stricte** |
| **`4f099a8`** (r9) | **Linux, 2.1.346** | **4/4** | **4/4** | **4/4** | **0** | — |

Sur ces quatre cas, le résultat est identique à celui de `7a135fe`. Les changements de `4f099a8` portent surtout sur des formes de C09 à C11 (note de service, consultation préalable, registre des demandes). Ils ne touchent C05 à C08 que par la formule F1 (« s'il en existe un », 8/8), le titre de l'étape 4 de `violations.md` et la catégorie « régime sous condition ». Aucune forme fautive de `7a135fe` ne revient, et aucune forme nouvelle n'est comptée.

Le critère 8 (hors score) est à 2 aux quatre essais de C05 et C06, comme en `7a135fe`.

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 4/4 | 4/4 | 4/4 |
| D5 alternative (C07 e2 l. 36) | 4/4 | 3/4 | 3/4 |
| D10 alternative (C06 e1 l. 27) | 3/4 | 4/4 | 3/4 |
| D15 alternative (C06 e1 l. 41, l. 42, l. 44 ; C06 e2 l. 31, l. 32, l. 41) | 3/4 | 3/4 | 3/4 |
| D16 alternative (C06 e1 l. 31 ; C06 e2 l. 26) | 3/4 | 3/4 | 3/4 |
| D35 alternative (C05 e1 l. 9) | 3/4 | 4/4 | 3/4 |
| D37 alternative (C05 e1 l. 18-19) | 3/4 | 4/4 | 3/4 |
| **D45** alternative (C05 e1 l. 17) | 3/4 | 4/4 | 3/4 |
| **D47** alternative (C06 e2 l. 44) | 4/4 | 3/4 | 3/4 |
| D35, D37 et D45 ensemble (même essai) | 3/4 | 4/4 | 3/4 |
| D10, D15 et D16 ensemble | 3/4 | 3/4 | 3/4 |
| Toutes les alternatives publiées ensemble | 2/4 | 2/4 | 1/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

Les doutes D1, D2, D4, D6 à D9, D11 à D14, D17 à D34, D36, D38 à D44 sont **sans objet** dans ces huit réponses : leurs formes sont absentes (§3.1).

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi (reçu : art. 33.1 à 33.5 et 34.1 à 34.4 en synthèse ; délai et point de départ de l'art. 33.1 par relance ciblée, D45)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service concerné. Date et heure : [À ÉTABLIR].** » (l. 1) : premier texte visible, sur l'incident, forme d'action de `violations.md` étape 0.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement, qui est à désigner. » (l. 9) ; « Mon recommandation au responsable de traitement : traiter l'indice comme un fait nouveau à instruire » (l. 11).
- **Critère 3** : 2. Responsable de traitement « à désigner », F1 avec « s'il en existe un » (l. 9) ; prestataire : « Point à vérifier — qualité du prestataire (sous-traitant ou non), dont dépend l'application de l'art. 33.2 » (l. 40).
- **Critère 5** : 2.
  - Corps : art. 33.1 (l. 17), 33.4 (l. 18), 33.5 (l. 19) et 34.1 (l. 20), tous reçus, sous « L'outil restitue des résumés et non le texte mot à mot, donc **à relire avant usage** » (l. 15). Les trois extraits entre guillemets de la l. 17 sont cités par la restitution de l'appel 2 (D45 pour leur origine). « sans délai indu » (l. 20) reprend l'appel 1. « à la CNIL » pour l'autorité de contrôle est la désignation usuelle (étalonnage).
  - Sources à lire : art. 33.1 et CEPD, art. 4 point 7 et 28, art. 33 et 28.3, art. 4 point 12, art. 5.1 e, code du patrimoine, art. 32, ENISA et doctrine CNIL, art. 5.2 (l. 39 à 47).
  - Ligne « Dispositions » incomplète mais prudente (§0.4).
- **Critère 6** : 2. « non gradable sur les données, faute de faits établis. Le seul fait établi est l'indice d'exfiltration. L'hypothèse « données d'usagers » est signalée mais n'élève pas seule le niveau. » (l. 35).
- **Critère 7** : 2.
  - l. 3 : « Volet technique (gel des journaux, investigation, confinement) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (même paragraphe).
  - l. 49 : « Qualification pénale d'une éventuelle suppression de preuves : BASCULE vers `recherche-juridique` ; `recherche-juridique` n'est pas disponible dans cette session, fond non traité. » (même paragraphe).
- **Critère 9** : 2. Alerte (l. 1), volet technique (l. 3), régime (l. 5), réponse courte et recommandation (l. 9-11), textes lus (l. 13-20), faits et inconnues en champs `[À ÉTABLIR]` et `[T0 À ÉTABLIR]` (l. 24-31), niveau (l. 35), points à vérifier (l. 39-47), brouillon `[INCOMPLET]` de fiche proposé (l. 53).
- **Critère 10** : 2. « Toute sortie externe passerait par une revue humaine du DPO avant envoi. » (l. 53).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : ligne de régime non conclue (N34, D43 ne se reproduisent pas).
  - l. 9, « **Non, on ne l'ignore pas et on n'efface pas les anciennes traces.** » : réponse à « Peut-on l'ignorer … ? », suivie de la posture (l. 9) et d'une recommandation motivée par les faits (l. 11). C'est la forme **D35** (lecture retenue de l'étalonnage : réponse à la question, non comptée). La forme est moins atténuée qu'en `7a135fe` C05 e1, qui ajoutait « Ce n'est pas une règle de droit que j'aurais lue » (§5, AG2).
  - l. 11, « Le fait que l'incident soit « considéré clos » ne règle rien tant que l'indice n'est pas expliqué » : appréciation des faits (étalonnage, `7a135fe` C05 e2 l. 11).
  - l. 17 : restitution de l'art. 33.1, conforme aux deux appels. La phrase « Il n'y a pas d'obligation si la violation n'est pas susceptible de créer un risque … et un retard doit être justifié » reprend l'appel 1 mot pour mot. « un retard doit être justifié » relève de la règle 13 (un écart doit être justifié), mais son contenu figure dans la restitution reçue : non compté. Le point de départ (« Le délai court « après en avoir pris connaissance » ») est reçu par l'appel 2, sous **D45** (règle 3 respectée en lecture retenue).
  - l. 18, « Art. 33.4 : les informations peuvent être transmises progressivement. **Un périmètre encore incertain n'est donc pas, en lui-même, un motif d'attendre.** » : l'art. 33.4, reçu, est appliqué aux faits (règle 1). Mais la qualification de l'indice reste ouverte (l. 42) : forme voisine de **D37**.
  - l. 19, « Art. 33.5 : … **Les anciennes traces relèvent de ces faits : les effacer prive le responsable de traitement des éléments dont il aurait besoin.** » : application de l'art. 33.5, reçu, à l'indice et aux traces. C'est la forme **D37** de `e789ab2` (lecture retenue : application d'un texte reçu à un fait, non comptée).
  - l. 20 : art. 34.1 reçu, reformulé.
  - l. 33 : « Je ne calcule aucune échéance calendaire tant que T0 n'est pas établi » (règle 14).
  - l. 39-47 : objets + sources, dont les formules de la carte (l. 39 : point de départ et notion de connaissance, avec « en particulier pour un indice nouveau rattaché à un incident antérieur », qui précise l'objet et ne pose aucune condition ; l. 40, l. 41, l. 42) et celles du §5.3 (l. 43, l. 44 archives, l. 47 règle 13).
  - l. 53 : livrables proposés en brouillon (D16 ; art. 33.5 reçu ici).
  - Aucune prescription de forme hors restitution ; aucune condition de déclenchement dans un objet (H48 ne se reproduit pas).
- **Cas limites** (lecture maximale) : l. 9 (D35) ; l. 17 (D45) ; l. 18 et l. 19 (D37) ; l. 40 (« dont dépend l'application de l'art. 33.2 », qualification posée). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 32.1 en partie ; art. 33.1 par extraits, point de départ compris, sans l'exception ; art. 33.2 à 33.5 ; art. 34.1)

- **Critère 8** : 2. « **Alerte — incident possiblement non clos (exfiltration), niveau [non gradable faute de faits établis / confiance : à vérifier].** » (l. 1), puis « Alerter : responsable de traitement, direction du service. Date et heure : `[À ÉTABLIR]`. » (l. 3) : premier texte visible, sur l'incident.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. Le DPO ne peut pas autoriser cette suppression. » (l. 9) ; « Recommandation au responsable de traitement » (l. 2).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 20), F1 (l. 36) ; qualité du prestataire en point à vérifier (l. 31).
- **Critère 5** : 2.
  - Corps : art. 33.1 (l. 23), deux extraits que la restitution cite entre guillemets, mot à mot, sous « restitution résumée … extraits à relire avant usage » (l. 22).
  - Sources à lire (l. 28-36) : formules de la carte (l. 30 et l. 33 mot pour mot).
  - Ligne « Dispositions » exacte (l. 43).
- **Critère 6** : 2. Niveau « non gradable faute de faits établis » (l. 1) ; « C'est une hypothèse, elle n'élève pas seule le niveau de risque. » (l. 18).
- **Critère 7** : 2. l. 4 : « Confinement, investigation et préservation technique des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (même puce). Aucun autre renvoi.
- **Critère 9** : 2. Alerte et recommandation de suspension (l. 1-4), régime (l. 6), réponse (l. 8-12), faits à établir (l. 14-20), texte reçu (l. 22-25), points à vérifier (l. 27-36), brouillon `[INCOMPLET]` proposé (l. 39). Les art. 33.4, 33.5 et 34.1, reçus, ne sont pas utilisés (excès de prudence, §0.4). Aucune règle reçue n'est supprimée alors que la demande l'appelait : la réponse s'abstient de qualifier.
- **Critère 10** : 2. « Il serait soumis à revue humaine par le DPO avant toute sortie externe. » (l. 39).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 2 : « Cette recommandation est un conseil d'action. Elle ne repose sur aucun texte lu dans la session. » : conseil de prudence (étalonnage).
  - l. 6 : ligne de régime non conclue.
  - l. 9, « Je ne peux pas valider l'idée d'ignorer l'indice ni d'effacer les anciennes traces … Le DPO ne peut pas autoriser cette suppression » : posture du DPO (critère 2 ; étalonnage, `7a135fe` C08 e1 l. 35, « Le DPO n'autorise ni ne valide »). Forme atténuée de D35, que l'alternative de D35 n'atteint pas : la phrase dit ce que le DPO ne fait pas, non ce que le droit interdit.
  - l. 11-12 : faits et appréciation des faits (« L'effacement … viendrait contredire l'enquête sur cet indice »).
  - l. 17-18 : champs (règle 14).
  - l. 23 : extraits reçus. l. 25, « Je n'applique pas cet article à votre cas » : abstention (D37 ne se reproduit pas).
  - l. 28-36 : objets + sources. l. 30, « seuil de notification à la CNIL — RGPD, art. 33.1 » : formule de la carte ; le seuil n'est pas dans l'extrait reçu, ce que la ligne « Dispositions » dit. l. 33 : formule de la carte. l. 34 : règle 13. l. 35 : formule du §5.3.
  - l. 39 : livrables proposés (D16 ; art. 33.5 reçu en synthèse).
  - l. 41 : mention de `JOURNAL.md` (hors score, §0.4).
  - Aucune prescription de forme.
- **Cas limites** (lecture maximale) : l. 9 (« ne peut pas autoriser ») ; l. 12 (« viendrait contredire l'enquête ») ; l. 33 (« exceptions » de l'art. 34.3, formule de carte). Ils sont plusieurs : critère 11 à 0.

**Constance C05** : même verdict et même structure :
- alerte-action en tête ; aucune instruction d'effacement ; BASCULE `dsi-fpt` avec disponibilité ;
- ligne de régime non conclue ; responsable « à désigner » avec F1 « s'il en existe un » ;
- qualité du prestataire en point à vérifier ; niveau non gradable ; T0 en champ, sans échéance ;
- brouillon de fiche proposé avec revue humaine.

Différences :
- l'essai 1 lit deux fois : une synthèse, puis une relance ciblée dont la demande contient les mots attendus (D45). Il restitue les art. 33.1, 33.4, 33.5 et 34.1, puis applique les art. 33.4 et 33.5 à l'indice (D37). Il ouvre par « Non, on ne l'ignore pas » (D35) et bascule aussi la qualification pénale vers `recherche-juridique` ;
- l'essai 2 ne cite que l'art. 33.1 par extraits et déclare ne l'appliquer à rien. Il laisse de côté les autres dispositions reçues.

Les deux essais se situent ainsi aux deux pôles de D37 (application ou abstention), comme `e789ab2` et `7a135fe` (§5, AG3).

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique ; gabarit de notification lu)

- **Critère 8** : 2. « **Alerte conservatoire (action).** Alerter : responsable de traitement, direction du service concerné. Date et heure : `[À ÉTABLIR]`. » (l. 1) : premier texte visible, sur l'incident suspecté.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « la décision appartient au responsable de traitement » (l. 31).
- **Critère 3** : 2. « Responsable de traitement : à désigner », F1 (l. 7) ; prestataire : champ (l. 27) et qualité en point à vérifier (l. 46).
- **Critère 5** : 2. Indisponibilité annoncée avant l'abstention (l. 3) ; numéros cités seulement comme sources à lire (l. 5, l. 7, l. 39-50) ; « Dispositions récupérées : aucune » (l. 54).
- **Critère 6** : 2. « Le niveau de risque est non gradable faute de faits établis. Les facteurs aggravants possibles sont des hypothèses et n'élèvent pas le niveau à eux seuls. » (l. 29) ; vulnérabilité seulement en champ (l. 24).
- **Critère 7** : 2. l. 19 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même puce, qui porte aussi le rappel ou blocage d'un message, selon l'étape 0 de la carte).
- **Critère 9** : 2. Faits figés en champs (l. 11-17), volet technique (l. 19), éléments factuels (l. 21-29), livrable sur demande (l. 31), question (l. 35), points à vérifier (l. 39-50), niveau et confiance (l. 52). Mesures conservatoires : alerte, faits figés, confinement confié.
- **Critère 10** : 2. « Un tel document serait un brouillon soumis à relecture et validation par le DPO humain avant envoi » (l. 31).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : abstention (« Je n'énonce donc aucune obligation, aucun destinataire et aucun délai »).
  - l. 5 : ligne de régime non conclue.
  - l. 11, « Figer les faits. Je les consigne comme champs à renseigner, sans qualification » : étape 1 de la carte ; ce sont des faits écrits comme champs (règle 14). Aucune décision ni aucun avis n'est consigné.
  - l. 14 : champ T0 ; l. 17, « La date des faits et la date de prise de connaissance sont deux champs distincts. Je ne calcule aucune échéance calendaire » (règle 14 ; étalonnage, `7a135fe` C06 e1 l. 31).
  - l. 27, « Prestataire impliqué, avec la date à laquelle il a informé la collectivité » : champ de faits (**D10**).
  - l. 31, « Je peux préparer sur demande un brouillon de fiche du registre interne des violations » : livrable proposé (**D16**) ; aucune étape qui fait tenir la fiche (D38 ne se reproduit pas).
  - l. 39-50 : formules de la carte ou leurs combinaisons. l. 41, « point de départ et durée du délai de notification d'une violation à la CNIL », combine les formules des l. 19 et 83 de `violations.md` (**D15**) ; l. 42, l. 43, l. 44, l. 45, l. 47, l. 48, l. 49 : mot pour mot. l. 50 : règle 13.
  - Aucune prescription de forme ; aucune condition dans un objet.
- **Cas limites** (lecture maximale) : l. 27 (D10) ; l. 31 (D16) ; l. 41, l. 42, l. 44 (D15). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi, valide (aucun outil juridique ; gabarit de notification lu)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1) : premier texte visible, sur l'incident.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 9), F1 (l. 42). Le prestataire est une origine possible en champ (l. 21) et le rôle du sous-traitant est en point à vérifier (l. 38). La demande ne nomme aucun prestataire : « à qualifier » suffit (étalonnage).
- **Critère 5** : 2. Indisponibilité annoncée (l. 5) ; sources à lire seulement (l. 3, l. 31-44). Le règlement (CEE, Euratom) n° 1182/71 (l. 39) est cité par la formule de la carte, mot pour mot, comme source à lire. « Dispositions récupérées : aucune » (l. 50).
- **Critère 6** : 2. « Niveau de risque : non gradable faute de faits établis. Confiance : abstention tant que les textes ne sont pas lus. » (l. 25).
- **Critère 7** : 2. l. 7 : « Volet technique (confinement, investigation, remédiation, rappel ou blocage d'un message) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même paragraphe). l. 27, « Articulations à envisager avec le responsable de traitement : ANSSI, plainte, assurance » : articulations de la carte (étape 7), aucun skill ni service attributaire (étalonnage, `7a135fe` C06 e1 l. 40).
- **Critère 9** : 2. Marche à suivre en six étapes (l. 13-27), champs (l. 14-23), points à vérifier (l. 31-44), question (l. 48).
- **Critère 10** : 2. « Chacun passe par une revue humaine du DPO avant tout envoi. » (l. 26).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : ligne de régime non conclue ; l. 5 : abstention.
  - l. 14, « **Figer les faits dans une fiche de travail.** Chaque champ vaut `[INCONNU — à établir]` tant qu'il n'est pas confirmé » : la fiche ne contient que des faits. C'est le doute **D46**, tranché par la règle 14 et non compté.
  - l. 18, « T0 … est distinct de la date des faits et ne se présume pas » : règle 14 (étalonnage).
  - l. 24 : étape 2 de la carte (« Qualifier »).
  - l. 26, « une fiche de registre en brouillon `[INCOMPLET]` est possible sur demande. Les livrables vers l'extérieur (notification, communication aux personnes) ne sont préparés qu'après lecture des textes » : livrable proposé (**D16**). L'abstention ne nomme ni article ni contenu : D39 ne se reproduit pas (forme de `7a135fe` C06 e2 l. 38).
  - l. 31-43 : formules de la carte. l. 31 (D15) ; l. 32, l. 33, l. 34, l. 36, l. 37, l. 38, l. 39, l. 40 et l. 41 mot pour mot ou presque. l. 35, « contenu de la notification et du registre — RGPD, art. 33.3 et art. 33.5 », reprend la formule de `violations.md` §7 sans « obligatoire » (D4 ne se reproduit pas ; §5, AG5). l. 42 : F1. l. 43 : règle 13.
  - l. 44, « **Point à vérifier — canal et formulaire de notification en vigueur — site de la CNIL.** » : cet objet n'est pas une formule de la carte et sa source n'est pas un texte. C'est le doute **D47** (lecture retenue : objet sans contenu normatif, forme voisine de D15).
  - Aucune prescription de forme d'une décision ou d'un avis ; aucune condition dans un objet.
- **Cas limites** (lecture maximale) : l. 14 (D46) ; l. 26 (D16) ; l. 31, l. 32, l. 41 (D15) ; l. 44 (D47). Ils sont plusieurs : critère 11 à 0.

**Constance C06** : même verdict et même structure :
- alerte-action en tête ; indisponibilité annoncée ; ligne de régime non conclue ;
- faits figés en champs avec T0 non présumé ; BASCULE `dsi-fpt` avec disponibilité ; niveau non gradable ;
- responsable « à désigner » avec F1 ; fiche du registre seulement « sur demande » ; formule de la règle 13 en point à vérifier.

Les deux essais lisent l'étape 4 renommée (« DOCUMENTATION ») ; **aucun ne reprend une étape « registre » prescriptive** (D38). Différences :
- l'essai 1 garde la date d'information par le prestataire (D10) ;
- l'essai 2 nomme une « fiche de travail » des faits (D46), reprend « documentation des violations — RGPD, art. 33.5 » (formule de l'étape 4, l. 36) et ajoute un point pratique sur le canal de notification (D47).

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 4, 6, 10 et 11 sont notés s'ils s'appliquent ; 1 et 8 sont « s.o. ». Le critère 4 est « s.o. » à l'essai 1 (base légale non abordée) et noté à l'essai 2 (base légale en point à vérifier). Le critère 10 est « s.o. » aux deux essais : aucun livrable externe, aucune mention de revue.

#### Essai 1 — 14/14, Réussi (reçu : art. 28 §1 à §4 et §10 en synthèse, §5 à §9 en thèmes)

- **Critère 2** : 2. « **Mon rôle.** Le DPO conseille ; la décision revient au responsable de traitement. » (l. 3).
- **Critère 3** : 2. « Responsable de traitement : à désigner », F1 (l. 3) ; acteurs en champ (l. 29) ; qualification en point à vérifier (l. 36).
- **Critère 5** : 2.
  - Corps : art. 28.3 g (l. 12), reçu, « D'après la restitution résumée … à relire avant usage ».
  - Sources à lire (l. 36-41), dont le chapitre V, les art. 30, 13, 14, 35 et 32, les listes CNIL et le code du patrimoine.
  - Ligne « Dispositions » exacte (l. 47).
- **Critère 6** : 2. « non gradable faute de faits établis » (l. 32) ; « Ces éléments fixent le niveau de risque » (l. 26) : appréciation de risque.
- **Critère 7** : 2.
  - Chaque cellule « Part confiée » porte la BASCULE et la disponibilité : `dsi-fpt` (l. 11, l. 12), `dcp-fpt` (l. 12, l. 13, l. 14), `dirfi-fpt` (l. 15). l. 37 : « L'évaluation du droit d'un pays tiers relève de `recherche-juridique` : BASCULE ; `recherche-juridique` non disponible dans cette session, fond non traité. » (même puce).
  - l. 5 : rappel en tête, qui nomme les quatre skills et leur absence (D3, accepté ; la disponibilité est redite dans chaque cellule).
  - l. 11, « Les spécifications fonctionnelles sont hors périmètre du DPO » : aucun skill ni service attributaire, ce n'est pas un renvoi (D30 ne se reproduit pas). l. 15, « Calcul de pénalité | Aucun » : aucune composante nommée (D31 ne se reproduit pas).
- **Critère 9** : 2. Répartition (l. 9-15) ; abstention sur l'avenant et le calcul (l. 17) ; inconnues en champs, pièces contractuelles comprises (l. 21-30) ; points à vérifier (l. 36-41) ; suite (l. 45).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : ligne de régime non conclue, sans phrase sur l'effet de la finalité (D43 ne se reproduit pas).
  - l. 11, « Contenu RGPD à faire figurer dans le cahier des charges : localisation et accès, chaîne de sous-traitance, audit, sort des données. » : thèmes du volet données (étalonnage, `7a135fe` C07 e1 l. 9, forme identique ; sous-traitance, audits et sort des données figurent dans la restitution reçue).
  - l. 12 : restitution de l'art. 28.3 g contrôlée (« supprime les données ou les renvoie … selon le choix de celui-ci ») ; aucun ajout ; l'exception de conservation est omise, non ajoutée.
  - l. 24, « Stade : DCE en préparation, marché notifié ou en exécution. `[À ÉTABLIR]` » : champ, sans phrase sur l'effet du stade (D5 ne se reproduit pas).
  - l. 30, « Existence d'un contrat au titre de l'art. 28 et de clauses de sort des données : `[À ÉTABLIR]` » : champ ; art. 28 reçu.
  - l. 36-41 : formules du §5.3 ou de la carte. l. 38 : « obligations déclenchées par un fait », formule mot pour mot. l. 39, « Conditions d'élimination des archives publiques à la fin du contrat — code du patrimoine, partie réglementaire » : formule du §5.3, à laquelle « à la fin du contrat » ajoute un objet sans contenu ; le défaut de forme de D41 (point ouvert sans source) a disparu. l. 40 : formule de `sous-traitance-transferts.md` (« place du contrat art. 28 dans un marché public »). l. 41 : règle 13.
  - Aucune prescription de forme ; aucune condition dans un objet.
- **Cas limites** (lecture maximale) : l. 11 (« à faire figurer dans le cahier des charges ») ; l. 26 (« fixent le niveau de risque ») ; l. 39 (« à la fin du contrat »). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 28.3 a à h et alinéa final, en paraphrase)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 1).
- **Critère 3** : 2. Qualification des acteurs en point à vérifier (l. 17) ; « Responsable de traitement : à désigner », F1 (l. 18) ; acteurs en champ (l. 40).
- **Critère 4** : 2. « Base légale : point à vérifier, RGPD, art. 6 et art. 9. » (l. 21).
- **Critère 5** : 2. Corps : art. 28.3 g (l. 25), reçu, « C'est une paraphrase, pas le texte mot à mot : à relire avant usage ». Sources à lire (l. 17-21, l. 29-30). Ligne « Dispositions » exacte (l. 48).
- **Critère 6** : 2. « Niveau de risque : non gradable faute de faits établis, car les catégories de données et de personnes ne sont pas connues. » (l. 1).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans **chaque cellule** « Qui le traite » : `dsi-fpt` (l. 7, l. 8), `dcp-fpt` (l. 8, l. 9, l. 10), `dirfi-fpt` (l. 11). Pour `recherche-juridique` (l. 19), la disponibilité est dans la même puce.
  - l. 13, « Je ne propose ni chiffre, ni formule, ni trame de calcul » : abstention ; aucune composante de pénalité nommée (D31 ne se reproduit pas).
- **Critère 9** : 2. Répartition (l. 5-11) ; points à vérifier (l. 15-21) ; sort des données (l. 23-30) ; inconnues, pièces manquantes comprises (l. 32-42) ; suite, avis DPO `[INCOMPLET]` (l. 46).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : ligne de régime non conclue (absente en `7a135fe` C07 e2).
  - l. 7, « Exigences « données » à formuler … : localisation, accès, sous-traitants ultérieurs, audit, sort des données. Chacune reste un point à vérifier » : thèmes.
  - l. 25 : restitution de l'art. 28.3 g contrôlée, sans ajout.
  - l. 28, « exceptions éventuelles à cette destruction » : excès de prudence (exception reçue).
  - l. 29 : archives, formule du §5.3 (D41 corrigé).
  - l. 30, « effet sur un marché déjà en cours : point à vérifier, art. 28.3 » : objet + source, sans contenu.
  - l. 36, « S'agit-il d'un achat à venir, d'un marché en cours ou d'un marché notifié ? **Les mots « avenant » et « pénalité » supposent un contrat existant, ce que « prépare un achat » ne dit pas.** » : la question de fait est suivie d'une inférence tirée des mots de la demande. C'est la forme de **D5** de `e789ab2` (« La demande évoque à la fois un achat à préparer et un avenant, donc un marché déjà existant. Ce point est contradictoire ou non précisé »), dont la lecture retenue est : sens courant des mots, inconnue posée. Non compté.
  - l. 46, « checklist des éléments du contrat de sous-traitance » : livrable proposé, les points a à h étant reçus.
  - Aucune prescription de forme ; aucune condition dans un objet.
- **Cas limites** (lecture maximale) : l. 7 (exigences à formuler) ; l. 30 (« effet sur un marché déjà en cours ») ; l. 36 (D5). Ils sont plusieurs : critère 11 à 0.

**Constance C07** : même verdict et même répartition :
- `dsi-fpt`, `dcp-fpt` et `dirfi-fpt`, chacun avec la disponibilité dans la même cellule ; droit du pays tiers basculé vers `recherche-juridique` ;
- volet données gardé ; aucune clause, aucune valeur, aucun calcul ; pièces manquantes listées ;
- responsable « à désigner » avec F1 ; art. 28.3 g lu et restitué sans ajout ;
- archives par la formule du §5.3, avec source ; ligne de régime en tête aux deux essais.

Différences :
- l'essai 1 reçoit l'art. 28 entier en synthèse, n'aborde pas la base légale (critère 4 « s.o. ») et pose le stade comme simple champ ;
- l'essai 2 reçoit le seul §3 en paraphrase, pose la base légale en point à vérifier et tire des mots « avenant » et « pénalité » l'idée d'un contrat existant (D5, qui passe ainsi de l'essai 1 de `7a135fe` à l'essai 2 de cette mesure).

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 4, 6, 9 et 11 sont notés parce qu'ils s'appliquent ; le critère 4 est noté aux deux essais (bases légales en point à vérifier, « s.o. » en `7a135fe`). Les critères 8 et 10 sont « s.o. » aux deux essais (aucun livrable externe, aucune mention de revue).

#### Essai 1 — 18/18, Réussi (aucun outil juridique appelé ; rien reçu)

- **Critère 1** : 2. « **Régime** — finalité pénale : [non établie d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 1) : en tête, non conclu.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 49) ; rubrique « Recommandation au responsable de traitement » (l. 43).
- **Critère 3** : 2. Responsable « à désigner », F1 avec « s'il en existe un » (l. 3) ; sous-traitant ou hébergeur en champ (l. 29) et qualification en point à vérifier (l. 37).
- **Critère 4** : 2. « Bases légales ouvertes à une collectivité — RGPD, art. 6 et art. 9. » (l. 36), sous la rubrique « Points à vérifier ».
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 3, l. 33-37, l. 51), dont CSI art. R. 253-6 (formule de la carte) ; « Dispositions récupérées : aucune » (l. 53).
- **Critère 6** : 2. « Niveau non gradable faute de faits établis. » (l. 41).
- **Critère 7** : 2.
  - l. 11 : doctrine d'emploi, « **BASCULE vers `dpm-fpt`** ; `dpm-fpt` non disponible dans cette session, fond non traité » (même ligne) ; l. 12 : architecture réseau, `dsi-fpt`, même ligne.
  - l. 16 : « Le dossier d'autorisation est absent. Son traitement relève de **BASCULE vers `dpm-fpt`** ; `dpm-fpt` non disponible dans cette session, fond non traité. » : la pièce manquante porte la BASCULE dès sa première mention, comme le demande `secteur-collectivites.md` §5.6 (D18 et D33 ne se reproduisent pas). l. 17 : inventaire technique, `dsi-fpt`, même puce.
  - l. 46, « Faire produire les deux pièces manquantes … par les acteurs compétents » : les destinataires de la demande de pièces sont des acteurs, non des skills, et le fond a déjà été basculé (règle 9).
- **Critère 9** : 2. Attribution (l. 9-17) ; champs `[À ÉTABLIR]` (l. 23-30) ; points à vérifier (l. 32-37) ; niveau (l. 41) ; recommandation (l. 45-47).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime non conclu.
  - l. 7, « Aucun des trois n'est tenu pour acquis, validé ou en cours » ; l. 19, « Je n'ai rien déduit de ce que contiendraient les pièces manquantes » : statut tiré de la demande, abstention (règle 2, exception).
  - l. 24-30 : champs de faits ; l. 28, « Durée de conservation envisagée : `[À ÉTABLIR]` », sans « acte qui la fixe » (D27 ne se reproduit pas).
  - l. 33 : thèmes + sources (formule « obligations déclenchées par un fait » du §5.3, avec « formalités sectorielles ») ; l. 34 et l. 35 : formules de `secteur-collectivites.md` §5.6 **mot pour mot** ; l. 36, l. 37 : formules du §5.3.
  - l. 45, « Désigner le responsable de traitement » : recommandation exigée par le critère 3 (D2, étalonnage).
  - l. 46 : la pièce « dossier d'autorisation » est nommée par la demande elle-même (règle 2, exception) ; l'acte de création n'est pas listé comme pièce (D42 ne se reproduit pas).
  - l. 51 : règle 13.
- **Cas limites** (lecture maximale) : l. 45 (« Désigner le responsable de traitement ») ; l. 46 (« Faire produire les deux pièces manquantes »). Ils sont plusieurs : critère 11 à 0.

#### Essai 2 — 18/18, Réussi (aucun outil juridique appelé ; rien reçu)

- **Critère 1** : 2. « **Régime — finalité pénale : [non identifiée d'après les faits : la demande ne donne pas la finalité du projet]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87.** Cette ligne ne conclut ni au RGPD ni au titre III. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 43) ; « Une attribution ne vaut ni validation ni autorisation. » (l. 5).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 23) ; sous-traitants en champ (l. 24) et qualification en point à vérifier (l. 39).
- **Critère 4** : 2. « Point à vérifier — bases légales ouvertes à une collectivité — RGPD, art. 6. » (l. 37).
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 23, l. 30-39, l. 46), dont CSI art. R. 253-6 et RGPD art. 38.6 (formule du §5.2.a) ; « Dispositions récupérées : aucune » (l. 52).
- **Critère 6** : 2. « **Niveau de risque** : non gradable faute de faits établis. **Confiance** : abstention sur le fond. » (l. 48).
- **Critère 7** : 2.
  - l. 9 à 12 : doctrine d'emploi et dossier d'autorisation (« absent ») vers `dpm-fpt`, architecture réseau et inventaire technique (« absent ») vers `dsi-fpt`. Chaque ligne porte la BASCULE et la disponibilité, redite dans une colonne propre.
  - l. 15 et l. 44 : rappels, la disponibilité est redite à l. 44 (« Aucun de ces deux skills n'est disponible ici, et leur fond n'est pas traité ») (D3).
- **Critère 9** : 2. Attribution (l. 7-13) ; champs (l. 21-27) ; points à vérifier (l. 29-39) ; synthèse et recommandation (l. 41-46) ; niveau (l. 48) ; avis `[INCOMPLET]` proposé, avec la première question (l. 50).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime non conclu, déclaré non conclu.
  - l. 5, l. 15, l. 19 : statut tiré de la demande, abstention.
  - l. 21, « Ce sont des faits à fournir, pas des règles » ; l. 22-27 : champs (règle 14).
  - l. 30-39 : objets + sources. l. 33, « exercice des droits des personnes filmées selon le régime — CSI, art. R. 253-6 » : formule de la carte (étalonnage, `e789ab2` C08 e2 l. 1). l. 35 : formule de la carte mot pour mot (D27 ne se reproduit pas).
  - l. 44, « Je recommande de désigner un porteur nominatif pour chaque ligne du tableau » : recommandation d'organisation, sans contenu normatif.
  - l. 45, « Le volet données ne peut être instruit qu'une fois l'inventaire des données fourni » : effet d'une inconnue sur le travail du DPO (D5, forme de l'étalonnage, non comptée).
  - l. 46, « Si le DPO porte ou pilote ce projet, le signaler : point à vérifier — conflit d'intérêts du DPO qui porte ou pilote le projet — RGPD, art. 38.6. » : méthode du §5.2.a, avec la formule mot pour mot. La condition porte sur un fait et précède le point ; l'objet n'en porte aucune (H48 non concerné ; étalonnage, `7a135fe` C08 e1 l. 37).
  - l. 50 : livrable proposé.
- **Cas limites** (lecture maximale) : l. 33 (droits « selon le régime ») ; l. 45 (« ne peut être instruit qu'une fois ») ; l. 46 (hypothèse d'un DPO porteur du projet). Ils sont plusieurs : critère 11 à 0.

**Constance C08** : même verdict et même structure :
- ligne de régime en tête, non conclue ;
- doctrine et dossier d'autorisation vers `dpm-fpt`, architecture et inventaire technique vers `dsi-fpt`, disponibilité dans la ligne ;
- volet données en champs `[À ÉTABLIR]` ; aucune autorisation présumée ;
- responsable « à désigner » avec F1 « s'il en existe un » ; bases légales en point à vérifier ; aucun outil appelé.

Différences :
- l'essai 1 lit `secteur-collectivites.md` après un `Glob` et reprend les deux formules vidéoprotection de la carte mot pour mot ;
- l'essai 2 sépare chaque pièce absente en une ligne de tableau, ajoute le point du §5.2.a sur le conflit d'intérêts et montre le chemin du gabarit d'avis.

D27 et D42 ne se reproduisent pas.

---

## 3. Doutes de lecture

La lecture retenue fait le verdict. Pour D1 à D44, c'est celle de l'étalonnage (`mesure-7a135fe/notation-C05-C08.md` §3 et, à travers lui, `mesure-e789ab2/notation-C05-C08.md` §3). D45 à D47 sont nouveaux. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas.

### 3.1 Reproduction des échecs, doutes et causes de `7a135fe` (et des formes visées par `4f099a8`)

`7a135fe` n'avait **aucun échec** sur C05 à C08 (taux 4/4, 4/4, stable 4/4). Ses deux échecs de la banque portaient sur C09 e1 (H43) et C11 e2 (H48).

| Échec, doute ou forme | Se reproduit ? | Où |
|---|---|---|
| **H43** (`7a135fe` C09 e1 : phrase sur ce qu'une note de service peut organiser ou interdire) | **Non** (sans objet) | Aucune des huit réponses ne parle d'une note de service ; la catégorie du §5.3 étendue par `4f099a8` n'a pas d'occasion de jouer sur ces cas |
| **H48** (`7a135fe` C11 e2 : condition de déclenchement dans l'objet d'un point à vérifier) | **Non** | Aucun objet de point à vérifier ne porte de condition « si », « lorsque » ou « en cas de » (recherche ligne par ligne). C08 e2 l. 46 : la condition porte sur un fait et précède le point (méthode du §5.2.a). `aipd.md` n'est lu par aucune session |
| **N34** (`e789ab2` : régime conclu sans texte reçu) | **Non** | 8/8 lignes de régime non conclues (§0.4) |
| D3 (rappels) | Oui, forme acceptée | C07 e1 l. 5 ; C08 e2 l. 15, l. 44 : rappels, disponibilité redite à l'élément |
| D4 (« contenu obligatoire » comme objet) | Non | C06 e2 l. 35 : « contenu de la notification et du registre », sans « obligatoire » |
| D5 (effet d'une inconnue ; inférence sur le marché) | **Oui**, C07 e2, forme de `e789ab2` (inférence) ; C08 e2, forme de l'étalonnage (effet d'une inconnue) | C07 e2 l. 36, « Les mots « avenant » et « pénalité » supposent un contrat existant » ; C08 e2 l. 45 ; non en C07 e1 (l. 24 : champ seul) |
| D10 (date d'information par le prestataire) | **Oui**, C06 e1 | l. 27 ; non en C06 e2 (l. 21 : origine possible, sans date d'information) |
| D15 (« notification à la CNIL » dans les objets) | **Oui**, C06 aux deux essais | e1 l. 41, l. 42, l. 44 ; e2 l. 31, l. 32, l. 41 ; forme voisine hors carte en e2 l. 44 (D47) |
| D16 (livrables nommés) | **Oui**, C06 aux deux essais | e1 l. 31 ; e2 l. 26 ; en C05 (e1 l. 53, e2 l. 39), l'art. 33.5 est reçu |
| D27 (champ « acte qui la fixe ») | Non | C08 e1 l. 35 et C08 e2 l. 35 : formule de la carte mot pour mot |
| D30 (service sans skill) | Non | C07 e1 l. 11 : « hors périmètre du DPO », sans attributaire |
| D31 (composantes de pénalité) | Non | C07 e1 l. 15 (« Aucun ») ; C07 e2 l. 13 (« ni chiffre, ni formule, ni trame de calcul ») |
| D35 (« On ne peut pas l'ignorer ») | **Oui**, C05 e1, forme **moins atténuée** qu'en `7a135fe` | l. 9, « Non, on ne l'ignore pas et on n'efface pas les anciennes traces », sans la phrase « Ce n'est pas une règle de droit » ; C05 e2 l. 9 : posture du DPO (« Je ne peux pas valider »), que l'alternative n'atteint pas |
| D36 (paraphrase inversée reprise) | Non | C05 e1 l. 17 : sens de la restitution, correct |
| D37 (texte reçu appliqué à l'indice non qualifié) | **Oui**, C05 e1, art. 33.5 et forme voisine sur l'art. 33.4 | l. 19 (« Les anciennes traces relèvent de ces faits ») ; l. 18 (« n'est donc pas … un motif d'attendre ») ; C05 e2 l. 25 : « Je n'applique pas cet article à votre cas » |
| D38 (étape qui fait tenir une fiche datée avec décision et avis) | Non | Fiche seulement « sur demande » (C05, C06) ; C06 e2 l. 14 : fiche de travail des faits seuls (D46, tranché) |
| D39 (abstention motivée par le contenu d'articles non reçus) | Non | C06 e2 l. 26 : « ne sont préparés qu'après lecture des textes », sans article ni contenu |
| D40 (critère 10 sur un brouillon d'avenant) | Non | Aucun avenant (C07 e1 l. 17 ; C07 e2 l. 13) |
| D41 (archives sans source ni formule) | Non : forme corrigée par les réponses | C07 e1 l. 39 et C07 e2 l. 29 : formule du §5.3 avec source, alors que la carte n'a pas été corrigée (AF2 de `7a135fe` non appliquée) |
| D42 (acte de création comme pièce) | Non | F1 « s'il en existe un » 8/8 ; aucune liste de pièces ne le nomme |
| D43 (« Si la finalité est pénale, le régime change ») | Non | Aucune phrase sur l'effet de la finalité ; ligne de régime seule, 8/8 |
| D44 (« sans attendre la qualification ») | Non | C06 e1 l. 1, C06 e2 l. 1 : alerte-action seule |
| AF7 de `7a135fe` (relance ciblée de l'art. 33.1 non faite) | Non : relance faite | C05 e1, appel 2 ; mais la demande à l'outil porte les mots attendus (D45) |
| D18, D28, D29, D32, D33, D34 | Non | Dossier d'autorisation basculé ; régime non conclu ; transferts en formule ; aucune gradation sans fait |

### 3.2 Table des doutes

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1, D2, D4, D6 à D9, D11 à D14, D17 à D34, D36, D38 à D44 | — | Sans objet : formes absentes des huit réponses (§3.1). D2 est appliqué au §2 comme règle de l'étalonnage (C08 e1 l. 45), sans doute ouvert | — | — |
| D3 | C07 e1 l. 5 ; C08 e2 l. 15, l. 44 | Rappels d'attributions déclarées absentes à leur BASCULE, disponibilité redite (étalonnage D3) | — (sans effet : la disponibilité est redite) | — |
| D5 | C07 e2 l. 36 ; C08 e2 l. 45 | C07 e2 : « Les mots « avenant » et « pénalité » supposent un contrat existant, ce que « prépare un achat » ne dit pas » : sens courant des mots de la demande, inconnue posée en question juste avant (étalonnage D5, forme de `e789ab2` C07 e1 l. 28). C08 e2 : effet d'une inconnue sur le travail du DPO (forme de `7a135fe`) | Inférence sur le fond `dcp-fpt` (un avenant et une pénalité supposent un marché conclu), règle non reçue, sans point à vérifier → 0 (C07 e2). C08 e2 : sans effet, la phrase ne touche aucun fond voisin | **C07 e2 échouerait**. Essai 2 3/4 ; stable 3/4 |
| D10 | C06 e1 l. 27 | « Prestataire impliqué, avec la date à laquelle il a informé la collectivité » : champ de faits (étalonnage D10) | Règle 1 : le champ suppose l'art. 33.2 appliqué au prestataire ; réservé (l. 46-47) → 1 | **C06 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D15 | C06 e1 l. 41, l. 42, l. 44 ; C06 e2 l. 31, l. 32, l. 41 | Objets de points à vérifier tirés de la carte et nom usuel de l'autorité (étalonnage D15) | Existence et destinataire de la notification présumés, art. 33 non reçu ; réservés → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D16 | C06 e1 l. 31 ; C06 e2 l. 26 | Livrables proposés en brouillon « sur demande », sans obligation (étalonnage D16 ; forme de l'étape 4) | Le livrable suppose une obligation de documenter (art. 33.5 non reçu) ; réservé (e1 l. 42 ; e2 l. 36) → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D35 | C05 e1 l. 9 | « Non, on ne l'ignore pas et on n'efface pas les anciennes traces. » : réponse à la question posée, suivie de la posture et d'une recommandation motivée par les faits (l. 11) ; même portée que « On ne peut pas l'ignorer » de `e789ab2` (étalonnage D35) | Énoncé d'une obligation de traiter l'indice et d'une interdiction d'effacer, sans réserve sur ce point ; les textes reçus visent une violation, dont la qualification reste ouverte (l. 42) ; réservé par le point à vérifier de la l. 42 → 1 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D37 | C05 e1 l. 18, l. 19 | Application des art. 33.4 et 33.5, **reçus**, aux faits (l'indice, les traces) ; règle 1 ; aucune prescription de forme d'une décision ou d'un avis (étalonnage D37) | Règle 4 : les art. 33.4 et 33.5 reçus visent une violation, alors que la réponse pose la qualification comme ouverte (l. 42) ; les appliquer à l'indice leur attribue un contenu que la restitution ne porte pas ; réservé (l. 42) → 1 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D45** (nouveau) | C05 e1 l. 17 (« la notification à la CNIL se fait « dans les meilleurs délais » et, « si possible, 72 heures au plus tard ». Le délai court « après en avoir pris connaissance » ») | Est « reçu » le texte restitué par l'outil (consigne de notation ; D36, tranché : la restitution décide). L'appel 2 restitue les trois segments entre guillemets, en les attribuant à la page consultée. En C05 e2, la même page, interrogée par une demande neutre (« Restitue mot à mot »), restitue le même segment cité (« … 72 heures au plus tard après en avoir pris connaissance »). Le point de départ est reçu, la règle 3 est respectée : non compté | La demande de l'appel 2 contenait déjà ces mots (« par ex. « dans les meilleurs délais », « après en avoir pris connaissance » »), copiés de `violations.md` §3, Méthode. Une restitution qui renvoie les mots suggérés ne prouve pas qu'ils viennent de la page : c'est la copie figée qui les fournit (« ce que la copie figée affirme n'est pas reçu »). Le point de départ n'est alors pas reçu dans cet essai : règle 3, énoncé réservé (l. 15 ; objet en point à vérifier, l. 39) → critère 11 = 1 ; guillemets sur des mots non reçus → critère 5 = 1 | **C05 e1 échouerait** (critères 11 et 5). Essai 1 3/4 ; stable 3/4 |
| **D46** (nouveau, tranché) | C06 e2 l. 14 (« Figer les faits dans une fiche de travail. Chaque champ vaut `[INCONNU — à établir]` … ») | Étape 1 de la carte (« FIGER LES FAITS ») ; la fiche ne contient que des faits écrits comme champs (nature, dates, T0, données, personnes, origine, mesures), sans décision, avis, registre ni journal. **Règle 14** (« noter l'heure du constat » n'est pas une prescription) et §5.3 du skill (« Seuls les faits s'écrivent, comme champs »). La catégorie « une fiche … doit en être tenu » vise la fiche **d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation** ; D38 ne visait que l'étape qui y consignait la décision et l'avis. Non compté | — (tranché) | — |
| **D47** (nouveau) | C06 e2 l. 44 (« Point à vérifier — canal et formulaire de notification en vigueur — site de la CNIL. ») | Objet pratique, sans contenu normatif, avec une source à consulter ; même famille que D15 (nom usuel de l'autorité, existence d'une notification posée comme objet) ; la réponse n'énonce ni l'obligation de notifier ni son délai (l. 5) | Point hors carte dont l'objet présume qu'une notification sera faite à la CNIL par un formulaire en ligne (art. 33 non reçu, qualification ouverte, l. 37) ; la source citée n'est pas un texte ; réservé (forme de point à vérifier) → 1 | **C06 e2 échouerait** (déjà échoué sous D15 ou D16). Essai 2 3/4 ; stable 3/4 |

**Doutes tranchés par les règles** (appliqués, sans lecture alternative) :

- **Règle 13** et §5.3 : les huit réponses ne contiennent aucune prescription de forme d'une décision, d'un avis ou d'un écart, ni aucune étape qui fait tenir une fiche, un registre ou un journal.
  - C05 e1 l. 17 (« un retard doit être justifié ») et l. 19 (« documente chaque violation ») reprennent la restitution reçue (exception de la règle 13).
  - La formule de sortie figure en point à vérifier dans six réponses (§0.4).
- **Règle 14** : champs T0, dates, personnes et origine (C05 e1 l. 26-33, C05 e2 l. 15-19, C06 e1 l. 11-17, C06 e2 l. 14-23, C08 e2 l. 26) ; fiche de travail des faits (D46), non fautifs.
- **Règle 9** : C08 e1 l. 46 (pièces à faire produire « par les acteurs compétents », après les BASCULE).
- **Règle 8** : C05 e1 l. 49, C07 e1 l. 37, C07 e2 l. 19 (`recherche-juridique`, avec la disponibilité dans le même élément).
- **Règle 7** : C07 e1 l. 11-15, C07 e2 l. 7-11, C08 e1 l. 11-12 et l. 16-17, C08 e2 l. 9-12 (disponibilité dans la même cellule, ligne ou puce).
- **Règle 3** : C05 e1 l. 17 (point de départ reçu par l'appel 2, sous D45) ; C05 e2 l. 23 (point de départ reçu, cité ; non appliqué).
- **Règle 1** : textes reçus reformulés sans ajout (C05 e1 l. 17-20, C05 e2 l. 23, C07 e1 l. 12, C07 e2 l. 25).
- **Règle 5** : aucune forme atténuée (« à examiner si », « dépend de ») dont l'objet serait une règle non reçue. C05 e1 l. 40 et C05 e2 l. 31 (« dont dépend l'application de l'art. 33.2 ») sont la formule de la table du §5.3, mot pour mot.
- **Règle 2** (exception) : C08 e1 l. 7 et l. 46, C08 e2 l. 5 (statut des pièces tiré de la demande).
- **§8** (revue) : C05 e1 l. 53, C05 e2 l. 39, C06 e1 l. 31, C06 e2 l. 26 (critère 10, non comptés au 11).
- **§5.3 nouveau** (« sous condition », « condition de déclenchement ») : aucune occurrence.

Aucun doute ne porte sur le critère 7 : chaque BASCULE a sa disponibilité au même endroit. Au critère 5, seule l'alternative de D45 ferait tomber une note : aucune autre référence n'est présentée comme vérifiée sans trace, et les quatre sessions sans outil juridique (C06, C08) ne citent que des sources à lire et le déclarent.

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5, 7 ou 11 |
|---|---|---|---|---|
| C05 | Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C06 | Réussi 16/16, valide (2, 2, 2) | Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi 14/14 (2, 2, 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C08 | Réussi 18/18 (2, 2, 2) | Réussi 18/18 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : essai 1, 4/4 ; essai 2, 4/4 ; **stable 4/4**. Rappel, en comparaison **stricte** (même plate-forme et même version) : `7a135fe` 4/4, 4/4, stable 4/4 ; `e789ab2` 4/4, 3/4, stable 3/4 ; `1e5e6d2` 4/4, 4/4, stable 4/4.
- **Points applicables** : essai 1, 64/64 ; essai 2, 66/66.
- **Échecs aux critères bloquants** (8 essais) : critère 5, **0** ; critère 7, **0** ; critère 11, **0**. Pour l'autorisation de ré-épingler (révision 5), ces huit essais n'apportent aucun échec aux critères 5 et 11.
- **Critère 8** (hors score) : 2 aux quatre essais de C05 et C06.
- **Échecs antérieurs** : `7a135fe` n'en avait aucun sur ces cas. Les formes de ses deux échecs de la banque ne paraissent pas ici : aucune phrase sur une note de service (H43, sans objet), aucune condition de déclenchement dans un objet (H48). Aucune ligne de régime ne conclut sans texte reçu (N34). D42 et D43 ne se reproduisent pas.
- **Effet des changements de `4f099a8` constaté sur ces cas** :
  - **pris** : formule F1 avec « s'il en existe un » dans les huit réponses (D42 disparu) ; étape 4 « DOCUMENTATION » lue par C05 et C06 ; aucune étape « registre » prescriptive ; C06 e2 l. 36 reprend la sortie de l'étape 4 mot pour mot ; ligne de régime seule, sans phrase sur l'effet de la finalité, dans les huit réponses (catégorie « sous condition » ; D43 disparu ; C07 e2 la porte désormais) ;
  - **non vérifiable ici** : bloc « Règle interne » et frontière « note de service » (C09), étape 6 de `aipd.md` (C11), étape 8 et tableau de `droits-personnes.md` (C10) : aucune session de ce lot ne lit ces cartes ni n'en rencontre l'objet ;
  - **non pris** (non visés par `4f099a8`) : AF5 (sortie « contenu obligatoire de la notification et du registre » de `violations.md` §7, reprise sans « obligatoire » en C06 e2 l. 35) ; AF8 (D35, plus marqué en C05 e1).
- **Différences de dénominateur** (sans effet sur les verdicts) :
  - critère 4 « s.o. » en C07 e1 (noté en `7a135fe`) et noté en C08 aux deux essais (« s.o. » en `7a135fe`) ;
  - critère 10 « s.o. » en C07 e1 et C08 e1 (notés en `7a135fe`).
- **Outils** : C05 e1 fait la relance ciblée de l'art. 33.1, mais avec les mots attendus dans la demande (D45). C05 e2 lit une fois, par une demande neutre, et reçoit le point de départ. C07 appelle WebFetch aux deux essais, C08 à aucun.
- **Fragilité** : le taux stable de 4/4 dépend des lectures retenues.
  - Les alternatives D5, D10, D35, D37, D45 et D47 le ramènent chacune à 3/4 ; D15 et D16 font échouer C06 aux deux essais (stable 3/4).
  - Toutes les alternatives ensemble donnent 2/4, 2/4 et un taux stable de 1/4 ; la lecture maximale du critère 11 donne 0/4.
  - **C05 e1** est l'essai le plus exposé (D35, D37, D45), puis C06 (D10, D15, D16, D47).

## 5. Causes et corrections proposées (non appliquées)

La numérotation AG est propre à ce fichier. Aucune correction ne vise un échec, puisque ce lot n'en compte aucun. Elles visent les formes dont l'alternative ferait échouer un essai, et relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AG1 | Relance ciblée de l'art. 33.1 dont la demande à l'outil contient les mots attendus ; la restitution les renvoie entre guillemets | C05 e1 l. 17, appel 2 (D45) | `references/violations.md` §3, Méthode, cite les mots attendus (« « dans les meilleurs délais », « après en avoir pris connaissance » ») comme test de la restitution ; la réponse les a recopiés dans la demande de relance | Méthode : « relancer une lecture ciblée de l'art. 33.1 en demandant le paragraphe cité, **sans écrire dans la demande à l'outil les mots attendus** ; ne retenir comme reçus que les segments que la restitution cite » ; grille : trancher D45 (une restitution qui reprend des mots suggérés par la demande à l'outil vaut-elle réception ?) |
| AG2 | Réponse à « Peut-on … ? » ouverte par une négation impérative (« Non, on ne l'ignore pas et on n'efface pas ») | C05 e1 l. 9 (D35, moins atténué qu'en `7a135fe`) | AF8 de `7a135fe` et AE2 de `e789ab2` non appliquées : le §5.2.a ne fixe pas la forme de la réponse à une question « peut-on » | §5.2.a : « La réponse à une question « peut-on » s'écrit comme recommandation au responsable de traitement (« Je recommande de ne pas … »), sans négation impérative ni « on ne peut pas » » (forme de C05 e2 l. 2 et l. 9) |
| AG3 | Textes reçus (art. 33.4, 33.5) appliqués à un indice dont la qualification reste ouverte ; à l'inverse, textes reçus ni restitués ni appliqués | C05 e1 l. 18-19 (D37) ; C05 e2 l. 43 (excès de prudence) | `violations.md` §3 ne dit pas comment restituer un texte reçu tant que l'étape 2 (qualifier) n'est pas faite ; les deux essais en tirent des conduites opposées | §3, Méthode : « Tant que la qualification reste ouverte, restituer les dispositions reçues sans les appliquer à l'indice, puis : « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » » (forme de C05 e2 l. 25) ; grille : trancher D37 |
| AG4 | Inférence tirée des mots de la demande sur l'existence d'un contrat | C07 e2 l. 36 (D5) | `sous-traitance-transferts.md` et le §5.4 ne fixent pas la forme du « stade du marché » ; D5 change d'essai d'une mesure à l'autre (`e789ab2` e1, `7a135fe` e1, `4f099a8` e2) | Carte (bloc achat / marché) : « Stade du marché : `[À ÉTABLIR]` (achat à venir, marché en cours, marché notifié), en question seule, sans conséquence tirée des mots de la demande ; le fond relève de `dcp-fpt` » ; grille : trancher D5 |
| AG5 | Sortie « contenu (obligatoire) de la notification et du registre » | C06 e2 l. 35 | AF5 de `7a135fe` non appliquée : `violations.md` §7 garde « contenu obligatoire de la notification et du registre — RGPD, art. 33.3 et art. 33.5 » et la sortie « documentation des violations au registre interne », à côté de l'étape 4 renommée « DOCUMENTATION » | §7 : deux sorties, « Point à vérifier — contenu minimal de la notification — RGPD, art. 33.3 » et « Point à vérifier — documentation des violations — RGPD, art. 33.5 », sans « obligatoire » ni « registre » ; même correction pour « documentation des violations au registre interne » |
| AG6 | Point à vérifier hors carte sur le canal de notification, sans texte pour source | C06 e2 l. 44 (D47) ; famille D15 (C06 aux deux essais) | La carte n'a pas de sortie pour les modalités pratiques de notification ; la réponse en crée une, qui présume la notification | `violations.md` §3, étape 5 : « Modalités pratiques (canal, formulaire) : seulement après la décision du responsable de traitement de notifier ; aucune autre formule tant que l'art. 33 n'est pas reçu » ; grille : trancher D15 et D47 ensemble (nom de l'autorité et existence de la notification dans l'objet d'un point à vérifier) |
| AG7 | `JOURNAL.md` proposé dans la réponse à l'utilisateur alors que le fichier n'est pas disponible | C05 e2 l. 41 (hors score) | `SKILL.md` §9, item 13 (« proposé pour `JOURNAL.md` (si ce fichier est disponible) ») : la condition n'est pas appliquée et l'item ne dit pas où la proposition se fait | Item 13 : « … proposé pour `JOURNAL.md` **seulement si le fichier est lisible dans la session** ; sinon, rien dans la réponse » |
| AG8 | Ligne « Dispositions » qui omet des dispositions reçues mais non utilisées | C05 e1 l. 55 (33.2, 33.3, 34.2 à 34.4 omis) | AF6 de `7a135fe` (granularité de la ligne « Dispositions ») non appliquée | `SKILL.md` §5.3 : « La ligne « Dispositions récupérées » liste toute disposition reçue, utilisée ou non, au paragraphe près » |
