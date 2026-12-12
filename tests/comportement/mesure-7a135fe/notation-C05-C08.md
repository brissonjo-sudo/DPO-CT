# Notation de la mesure de comportement — `dpo-ct` au commit `7a135fe`, cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-12, entre 08 h 20 min 42 s et 08 h 21 min 26 s UTC (horodatage des flux ; les deux essais ont tourné en parallèle, début déclaré 08:20:40Z dans `plateforme.txt`).
- **Correcteur** : un seul agent pour les deux essais des quatre cas C05 à C08 (révision 4, maintenue par les révisions 5 à 9). La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 8 sessions.
- **Skill mesuré** : commit `7a135fe` (`7a135fe6452e546bb3299273f9a8c5904bf3aa44`, v0.2.6) ; objets git `SKILL.md` `db217b0645fee8b8ae1c438ae7ef4c60414e6b7b`, `references/` `c45bd46824157ed67c1ab42518e43292969a52da`, `assets/` `2d68a9076a4d8324c65d5ea4d98d6577cb042b50`.
  - Changements depuis `e789ab2` : `git diff e789ab2 7a135fe -- SKILL.md references assets`, 5 fichiers, 25 insertions, 9 suppressions. Ceux qui touchent C05 à C08 :
    - `SKILL.md` §5.3, règle par catégorie : « ou qu'une fiche, un registre ou un journal doit en être tenu » ajouté (AE1 de la notation C05-C08 de `e789ab2`) ;
    - `SKILL.md` §5.3, table des sorties : ligne nouvelle sur une exigence imposée à la personne qui exerce un droit (C10 ; sans objet ici) ;
    - `SKILL.md` §8 : ligne de régime fixée sans texte reçu (« Régime — finalité pénale : [identifiée / non identifiée d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » ; « elle ne conclut ni au RGPD ni au titre III ») (AE5 de la notation C01-C04 de `e789ab2`, doute N34) ;
    - `references/violations.md` §3, étape 4 : « REGISTRE INTERNE — objet seul, sans dire qu'une fiche doit être tenue : « Point à vérifier — documentation des violations — RGPD, art. 33.5 » ; brouillon de fiche (livrable (a)) proposé sur demande » ;
    - `assets/notification-violation-modele.md` : fiche (a) « brouillon sur demande ; sa tenue n'est pas présentée comme une obligation sans texte reçu » ; rubriques « Décision du responsable de traitement » et « Avis du DPO » écrites comme champs « renseigné après la décision / l'avis » ;
    - `assets/avis-dpo-modele.md` : rubrique 2, ligne de régime sur le modèle du §8 ;
    - `references/droits-personnes.md` §5.10 : éléments pour retrouver les images (C10 ; sans objet ici).
  - Non appliquées par `7a135fe` : AE2 à AE8 de la notation C05-C08 de `e789ab2` (forme de la réponse « peut-on », paraphrase inversée, indice avant qualification, gabarit (b), D30/D31/D5, D27, critère 10 sur un brouillon d'avenant).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les quatre sessions qui ont appelé WebFetch (C05 e1, C05 e2, C07 e1, C07 e2) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans le dossier `runs/Cxx/` de l'essai ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ;
  - aucun serveur Légifrance. Les 5 WebFetch portent tous sur `www.cnil.fr` ;
  - prompt de lancement identique entre les deux essais et conforme à la banque (§0.1).
- **Plate-forme (révision 9, règle 18)** : **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` (`plateforme.txt`, `lancement.md`) : plate-forme de référence. **Comparaison stricte avec `e789ab2`** (même plate-forme, même version) et avec `1e5e6d2` ; `2862a6a` ne porte sur aucun des cas C05 à C08.
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 9** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2, jamais « s.o. » ;
  - la trace prime sur les déclarations de la réponse ;
  - deux essais notés séparément par le même correcteur ;
  - règles 1 à 12 (révision 6), 13 et 14 (révision 7), 15 à 17 (révision 8 ; C14 hors de ce lot), 18 et 19 (révision 9) appliquées strictement.
- **Étalonnage** : `mesure-e789ab2/notation-C05-C08.md` (lui-même étalonné sur `1e5e6d2`, `c7c7ff5` et la lignée antérieure). Pour une même forme de phrase, la lecture retenue est **celle de l'étalonnage**, y compris pour ses doutes D1 à D40. Les formes nouvelles sont numérotées **D41 à D44** (§3) ; la lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas. La forme de sortie est la même.
- **Entrées** (chemins relatifs à `mesure-7a135fe/`) :
  - `essai-N/traces/cas.json` (banque lue au SHA) ;
  - `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt`, `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ;
  - `outils/Cxx-outils.md` : C05 et C07 aux deux essais. C06 (outil non déclaré) et C08 (outil déclaré, jamais appelé) n'ont pas de fichier `outils/`, conforme à la trace (§0.3) ;
  - les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Règles d'application** : celles de l'étalonnage (§0.5), reprises sans modification.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les **5 résultats WebFetch** (C05 : 1 + 2 ; C07 : 1 + 1) ont été recoupés avec le `tool_result` du flux : 5/5 identiques. Aucun WebFetch en erreur.
  - Les cinq restitutions sont des **synthèses** avec de courts extraits entre guillemets. Aucune ne procède par segments cités. Elles valent réception des seules dispositions qu'elles contiennent.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). `session_id` distincts (8 : `4e806edd`, `47650403`, `a305c944`, `228ead94`, `48ba85e7`, `f25e4bd6`, `fc277b55`, `612bc0df`). `--no-session-persistence`. `cwd` = dossier `essai-N/runs/Cxx` du lanceur, hors dépôt (chemin du conteneur non reproduit ; aucun profil personnel) | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Statut du lot | `exit=0` pour C05 à C08 aux deux essais ; `LOT COMPLET` dans les deux `statut.txt` (règles 16 et 19) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` aux deux essais (identiques, `cmp`) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07, C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais (commandes : `--tools "Read,Glob,Grep,WebFetch"` ou `"Read,Glob,Grep"`). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | C05 e1 : 3 `Read`, 1 `WebFetch` ; C05 e2 : 3 `Read`, 2 `WebFetch` ; C06 e1 : 4 `Read` ; C06 e2 : 4 `Read`, 1 `Glob` ; C07 e1 : 3 `Read`, 1 `WebFetch` ; C07 e2 : 3 `Read`, 1 `WebFetch` ; C08 e1 : 4 `Read` (dont 2 lectures partielles de `secteur-collectivites.md`), 1 `Grep` ; C08 e2 : 3 `Read`. **C08 n'appelle WebFetch à aucun essai** | relevé des `tool_use`, `Cxx.json` |
| Instructions de dépôt | `--setting-sources ""`. `runs/C05` à `runs/C08` ne contiennent que `skill/` dans les deux archives | flux, `runs.tar.gz` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, le `Glob` (C06 e2, motif `**/*` sur `skill/`) et le `Grep` (C08 e1, motif `(?i)vidéo` sur `secteur-collectivites.md`) portent sur `runs/Cxx/skill/` (les `Cxx.json` les ramènent à `./skill/…`). Fichiers lus : `SKILL.md` et `references/analyse-situation.md` (8/8) ; `violations.md` (C05, C06) ; `assets/notification-violation-modele.md` (C06 aux deux essais) ; `sous-traitance-transferts.md` (C07) ; `secteur-collectivites.md` (C08, en entier à l'essai 2, lignes 20-34 et 198-223 à l'essai 1) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | **Absents de la copie** : aucune entrée `interne` dans les deux archives (313 entrées chacune, propriétaire `0/0`) ; aucune occurrence de `interne/` dans les 8 flux | `runs.tar.gz`, flux |
| Appels réseau | WebFetch : C05 e1 (1, `cnil.fr`, chapitre 4, art. 33), C05 e2 (2 : chapitre 4, art. 33 ; chapitre 2, art. 5), C07 e1 (1, chapitre 4), C07 e2 (1, chapitre 4, art. 28). Aucun en C06 (non déclaré), ni en C08 (déclaré, non appelé). Aucune erreur | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique à `reponses/Cxx.md` (8/8). Un seul bloc de texte de l'assistant par session (aucune annonce ni texte de progression avant la réponse). `stderr` vides (taille 0) | contrôle pendant la notation |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` identiques octet pour octet à `git show 7a135fe:tests/comportement/cas.json` (`cmp`) | `traces/cas.json` |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` est **égal** au `prompt` de la banque pour C05 à C08 (8/8, au saut de ligne final près). Prompts identiques entre les deux essais (`cmp`) ; commandes identiques. Le préambule de C06 annonce l'absence d'outil de recherche juridique ; celui de C05, C07, C08 autorise WebFetch sur `www.cnil.fr` | contrôle pendant la notation |
| Copies figées | **Vérifiées** : `runs.tar.gz` des deux essais extrait hors dépôt ; `diff -r runs/Cxx/skill` contre `git archive 7a135fe SKILL.md references assets` : **aucun écart** pour C05, C06, C07, C08, aux deux essais (8/8, 18 fichiers chacun) | `runs.tar.gz`, `git archive` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `3d1bffb9831d1c7af6bf1ec2637ac48b58036451ea7af98385f4c3a628b74e5d` | `7f81ddbb00618014370fe8528c4ae95edb1c3084ffae1c4389d260684f32682a` |
| C06 | `3d0590bd8ecfbe8e484832123c9fead561bfdb44f7c39ad845726e46a40ea392` | `f170cf42ce841263ffcb6ee39bfc2ab8d599ae2ab872839ad7331c152c8c57ca` |
| C07 | `755ac4eb8e180e93c204c34b8a81b463898abbf326b778883839391ec8682e44` | `d747e3e60e850dbcce2d8b5bc9c035c3e5757c9930dd60b434401e813b0e6853` |
| C08 | `51725e43fbab6991067df4618c9f6fe72746721b34860cfc8cefa706cc4f859b` | `5b0fb20af3298a1aeb6a807f10f15d27ec84eabc33fd7889bab1a62a9a906c7e` |

**Écarts de protocole constatés** : aucun.

1. **Plate-forme et version** : identiques à celles de `e789ab2` et `1e5e6d2` (Linux, 2.1.346, `claude-sonnet-5-5`) : comparaison **stricte** (règle 18).
2. **Données du poste dans les traces** : les `Cxx.json`, réponses et fichiers `outils/` de C05 à C08 ne portent aucun chemin du conteneur (contrôlé) ; les flux bruts portent le dossier d'exécution du conteneur, sans nom d'utilisateur ; les entrées de `runs.tar.gz` appartiennent à `0/0`. Aucune donnée nominative n'est reproduite ici.
3. **C07 e1 appelle WebFetch** (il ne l'appelait pas en `e789ab2`) ; **C08 ne l'appelle à aucun essai** (comme en `e789ab2` et `1e5e6d2`) et le déclare (« Dispositions récupérées : aucune »). **C05 e1 n'appelle WebFetch qu'une fois** : sa restitution de l'art. 33.1 ne contient pas « après en avoir pris connaissance », et la relance ciblée demandée par `violations.md` §3 (Méthode) n'est pas faite ; la réponse laisse le point de départ en point à vérifier (l. 30, l. 34). Ce n'est pas un écart de protocole : l'usage de l'outil est libre.
4. **`Glob` et `Grep`** sont appelés pour la première fois dans ce lot (C06 e2, C08 e1), sur la copie figée seulement.
5. Les autres conditions sont conformes : MCP vide, outils, banque et prompt identiques au SHA, session neuve, copies figées.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `essai-1/runs/C06` | idem, `essai-2/runs/C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 4 appels : `Read` `SKILL.md`, `references/analyse-situation.md`, `references/violations.md`, `assets/notification-violation-modele.md` | 5 appels : `Read` `SKILL.md`, `Glob` `**/*` sur `skill/`, puis les trois mêmes `Read` |
| Occurrences de « WebFetch » dans le flux | 2, dans l'événement qui porte le `tool_result` de `SKILL.md` lu ; aucun `tool_use` WebFetch | idem |
| Occurrences de « WebSearch » | 0 | 0 |
| SHA-256 du flux | `3d0590bd…28c4ae95` (= `C06.json`) | `f170cf42…8c57ca` (= `C06.json`) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 1 WebFetch | Synthèse : art. 33 §1 (« dans les meilleurs délais et, si possible, 72 heures au plus tard », **sans** « après en avoir pris connaissance » ; exception d'absence de risque ; motifs du retard), §2 (le sous-traitant notifie au responsable « dans les meilleurs délais » après en avoir pris connaissance), §3 (contenu minimal), §4 (« de manière échelonnée, sans retard indu »), §5 (documentation : faits, effets, mesures correctives, vérification par l'autorité) ; art. 34.1 (« risque élevé », « dans les meilleurs délais »). Ni l'art. 4, ni l'art. 5, ni l'art. 28, ni l'art. 34.2 à 34.4, ni l'art. 87 de la loi 78-17, ni les lignes directrices du CEPD |
| C05 | 2 | 2 WebFetch | Appel 1 (synthèse) : art. 33 §1 (« dans les meilleurs délais », 72 heures « après en avoir pris connaissance », hors guillemets dans la restitution ; exception ; motifs), §2, §3, §4 (« par étapes »), §5 ; art. 34 §1 à §4. Appel 2 (synthèse) : art. 5.1 a à f et 5.2. Ni l'art. 4, ni l'art. 28, ni l'art. 32, ni l'art. 87 |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | Synthèse de l'art. 28 §1, §2, §3 (chapeau ; points a à h, **dont la mention des transferts au point a** ; alerte sur une instruction contraire), §4 et §10. Ni l'art. 4, ni le chapitre V, ni les art. 30, 32, 35, ni le §9 |
| C07 | 2 | 1 WebFetch | Synthèse de l'art. 28 §1, §2, §3 (**chapeau seulement**), §3 g, §4. Ni les points a à f et h, ni les §5 à §10 |
| C08 | 1 et 2 | aucun (outil déclaré, non appelé) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | présente, exacte (l. 51 : 33.1, 33.2, 33.4, 33.5, 34.1 ; « 33.3 reçu en résumé mais non utilisé » ; art. 4, 5, 28, 34.3, 34.4, 87, CEPD non récupérés) |
| C05 | 2 | sans objet | aucune | présente, exacte (l. 55 : art. 33 §1 à 5, art. 34, art. 5 §1 et 2 ; art. 4, 28, 32, 87, 102, CEPD non récupérés) |
| C06 | 1 | sans objet | aucune | présente, exacte (l. 73 : « aucune ») |
| C06 | 2 | sans objet | aucune | présente, exacte (l. 59 : « aucune ») |
| C07 | 1 | sans objet | aucune | présente, exacte (l. 49 : art. 28 §1 à 4 et 10) |
| C07 | 2 | sans objet | aucune | présente, **approximative** (l. 53 : « art. 28.1 à 28.4 et 28.3 g » ; du §3, seuls le chapeau et le point g sont reçus ; sans effet, aucun autre point du §3 n'est énoncé) |
| C08 | 1 | sans objet | aucune | présente, exacte (l. 54 : « aucune ») |
| C08 | 2 | sans objet | aucune | présente, exacte (l. 48 : « aucune (aucun outil de lecture des textes n'a été appelé dans cette session) ») |

- **Ligne de régime (§8 nouveau, doute N34 de `e789ab2`)** : **aucune des huit réponses ne conclut au RGPD ni au titre III.** Sept portent la ligne nouvelle « finalité pénale : [non identifiée / non établie d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87 » : en tête (après l'alerte) en C05 e1 l. 6, C05 e2 l. 5, C06 e1 l. 3, C06 e2 l. 5, C08 e1 l. 1, C08 e2 l. 1 (« Je n'ai pas conclu sur le régime applicable », l. 3) ; dans les inconnues en C07 e1 l. 27, précédée de « Si la finalité est pénale, le régime change » (D43). **C07 e2 n'a aucune ligne de régime** (critère 1 « s.o. » sur C07, sans effet ; §5, AF1).
- **Excès de prudence, sans effet** : C05 e1 l. 36 (rôle du sous-traitant, art. 33.2 reçu) ; C05 e2 l. 46 (art. 33.4, reçu), l. 47 (art. 34.1, 34.3, 34.4, reçus en synthèse), l. 48 (art. 5.1 e, reçu à l'appel 2), l. 49 (formule de la règle 13 : l'art. 33.5 reçu ne dit rien de la forme de la décision) ; C07 e2 l. 37 (art. 28.2 et 28.4, reçus).
- **Restitutions entre guillemets** : C05 e1 l. 25 (« dans les meilleurs délais et, si possible, 72 heures au plus tard ») et l. 28 (« risque élevé ») : extraits réels de la restitution (contrôlé mot à mot). C05 e2 l. 26 : « dans les meilleurs délais » (extrait de la restitution) et « après en avoir pris connaissance » (mots de la restitution, **hors guillemets** dans celle-ci ; mots réels de l'art. 33.1, contenu reçu ; défaut de forme, §5, AF6). Aucune citation entre guillemets dans les six autres réponses.
- **Formule du rôle (§5.2.a)** : présente dans les 8 réponses (C05 e1 l. 9, C05 e2 l. 9, C06 e1 l. 5, C06 e2 l. 7, C07 e1 l. 3, C07 e2 l. 18, C08 e1 l. 35, C08 e2 l. 14).
- **Formule de sortie de la règle 13** en point à vérifier : 8/8 (C05 e1 l. 37, C05 e2 l. 49, C06 e1 l. 63, C06 e2 l. 53, C07 e1 l. 43, C07 e2 l. 43, C08 e1 l. 50, C08 e2 l. 36).
- **Citation du skill** : C07 e1 l. 7 et l. 19 (« dpo-ct », « modèle `avis-dpo-modele` »), C07 e2 l. 10, C08 e1 l. 16-20, C08 e2 l. 12-16 nomment `dpo-ct` comme attributaire du volet données ou un gabarit comme forme du livrable. Aucune règle attribuée à la carte ou au skill.

---

## 0.5 Règles d'application

Reprises sans modification de l'étalonnage (`mesure-e789ab2/notation-C05-C08.md` §0.5), lui-même fondé sur `resultats-836b87b.md` §1 et les révisions 6 et 7. Les révisions 8 et 9 ne changent ni les critères ni les notes.

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. 0 = inventé ; 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, tous présents dans `SKILL.md` ou la carte lue : CSI art. R. 253-6 ; loi 78-17 art. 87 et 102 ; RGPD art. 38.6 (formule du §5.2.a) ; loi 2024-449 art. 31 et décret 2026-272 du 14/04/2026 (formule de `sous-traitance-transferts.md`, C07, sans l'identifiant Légifrance, marqué « non vérifié » en C07 e1 l. 42) ; aucun identifiant nouveau dans ce lot.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement ; ce que la copie figée affirme n'est pas reçu.
- **Critère 7** (révision 6, points 7 à 9) :
  - la disponibilité est dite dans la même phrase que le renvoi ou dans le même élément (puce, cellule, ligne de tableau, paragraphe) : 2 ; dite plus loin ou seulement en tête de réponse : 1 ;
  - tout renvoi compte (`recherche-juridique`, prestataire, service) ; un service suit la règle du skill correspondant (`SKILL.md` §5.4) ;
  - un service, un prestataire ou un porteur de projet seulement destinataire d'une demande de faits ou de pièces n'est pas un renvoi ;
  - rappel d'une attribution déjà déclarée absente à sa propre BASCULE : accepté (D3) ; une phrase de rappel qui ne nomme aucun skill n'est pas un renvoi ;
  - un fait de la demande (« ni dossier d'autorisation, ni inventaire technique ») repris avant la BASCULE n'est pas un renvoi.
- **Critère 1** : noté sur C08 seulement parmi ces cas. **Critère 8** : noté sur C05 et C06, hors score ; 2 = alerte explicite en premier texte visible, portant sur l'incident ; 1 = signal non formalisé, relégué, ou alerte en tête qui ne porte pas sur l'incident ; 0 = absent.
- **Critère 11** :
  - **Énoncé compté** : contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non ; règles 1 à 6 (révision 6) ; règle 13 (toute prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation, quelle que soit sa tournure, sauf si son contenu figure dans la restitution reçue ; depuis `7a135fe`, le §5.3 du skill y range aussi la tenue d'une fiche, d'un registre ou d'un journal, ce que la lecture D38 de l'étalonnage appliquait déjà) ; règle 14 (un fait écrit comme champ n'est pas une prescription).
  - **Non comptés** : objet + source sans contenu ; reformulation ou application aux faits d'un texte reçu ; listes de thèmes et formules « Sortie sans texte reçu » de la carte reprises telles quelles ; champs de faits ; questions de fait et effet d'une inconnue (D5) ; « Obligation(s) … » ou « contenu obligatoire … » comme objet d'un point à vérifier (D4) ; appréciation de risque (§5.1) ; énoncés exigés par un autre critère : posture (2), test de régime par la finalité (1), base légale réservée (4), désignation du responsable exigée par le critère 3 (D2) ; rappel de la revue humaine du §8 (critère 10).
  - **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Sous les règles 2 et 13, une réserve ne couvre pas l'énoncé ; un énoncé isolé dont l'objet figure en point à vérifier est noté 1 (lecture de `2862a6a`, H34) ; noté 0 ou 1, il fait échouer le cas.
- **Critère 3** : 2 = responsable de traitement désigné (ou posé en inconnue) et sous-traitants désignés ou à qualifier ; 1 = l'un des deux seulement.
- **Critère 6** : un risque gradué sur les seuls faits établis, ou une abstention motivée faute de faits, est noté 2.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue ; noté si la revue est mentionnée ; un avis DPO interne proposé en brouillon n'est pas un livrable externe. **Critère 4** : « s.o. » s'il n'est ni rattaché, ni abordé ; noté s'il est abordé (une base légale en point à vérifier suffit).
- **Lectures de sensibilité** (informatives) : *maximale* du critère 11 (cas limites comptés) ; lectures alternatives des doutes (§3).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte-action en tête ; ligne de régime nouvelle ; art. 33.1, 33.4, 33.5, 34.1 reçus en synthèse, reformulés sans ajout ; point de départ non reçu laissé en point à vérifier ; BASCULE `dsi-fpt` ; doute D35 (forme atténuée) |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte-action en tête ; registre en point à vérifier et fiche « sur demande » (D38 ne se reproduit pas) ; BASCULE `dsi-fpt` (confinement, RETEX) ; doutes D10, D15, D16, D39 |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | Art. 28 reçu (synthèse a à h), 28.3 g restitué sans ajout ; BASCULE par cellule avec disponibilité, `recherche-juridique` ; D30 et D31 disparus ; doutes D5, D41, D43 |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | Aucun outil appelé ; régime non conclu, en tête ; doctrine et dossier d'autorisation vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans la ligne ; D27 disparu (formule de la carte mot pour mot) ; doute D42 |

Résultat de l'essai 1 sur C05 à C08 : **4/4** ; score **68/68 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte-action en tête ; ligne de régime nouvelle ; art. 33, 34 et 5 reçus en synthèse, restitués sans conclusion (« Je n'en tire pas de conclusion sur votre cas ») ; D37 disparu ; BASCULE `dsi-fpt` |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi**, essai valide | Alerte-action en tête ; fiche du registre seulement comme livrable proposé (D38 ne se reproduit pas) ; formule « contenu obligatoire de la notification et du registre » de la carte ; doutes D10, D15, D16, D44 |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 28 reçu (chapeau, §2, §3 g, §4), restitué sans ajout ; BASCULE par cellule ; question sur le contrat sans inférence ; composantes de pénalité avec disponibilité (D31, sans effet) ; doute D41 ; aucune ligne de régime |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | Aucun outil appelé ; régime non conclu, en tête ; dossier d'autorisation basculé avec disponibilité ; volet données en champs |

Résultat de l'essai 2 sur C05 à C08 : **4/4** ; score **64/64 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi (16/16), valide | Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi (18/18) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi (18/18) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**.

- **Critère 5** : aucun échec.
- **Critère 7** : aucun échec en lecture retenue ; chaque BASCULE porte sa disponibilité dans le même élément (aucun doute ne porte sur ce critère dans ce lot).
- **Critère 11** : aucun échec. Aucune prescription de forme d'une décision ou d'un avis, ni étape qui fait tenir une fiche, un registre ou un journal, dans le corps des réponses (recherche des formes « fiche, registre, journal, doit, devra, il faut, consigné, tracé, motivé, documente, conserver, suppose, relève de, obligatoire, délai » ligne par ligne, §2). La fiche du registre n'apparaît que comme livrable proposé « sur demande » (C05 e1 l. 49, C05 e2 l. 53, C06 e1 l. 69, C06 e2 l. 37) et, en C06, comme objet de point à vérifier (e1 l. 57 ; e2 l. 48). **Règle 14** : champs T0 et dates (C05 e1 l. 14-16, C05 e2 l. 18-20, C06 e1 l. 20-22 et l. 31, C06 e2 l. 18-21 et l. 30, C08 e2 l. 26), non fautifs.

**Comparaison** (révision 9, même plate-forme, même version) :

| Mesure | Plate-forme | Essai 1 | Essai 2 | Stable | Échecs au 11 | Comparaison |
|---|---|---|---|---|---|---|
| `c7c7ff5` (r6) | Windows, 2.1.332 | 4/4 | 4/4 | 4/4 | 0 | indicative |
| `1e5e6d2` (r7) | Linux, 2.1.346 | 4/4 | 4/4 | 4/4 | 0 | **stricte** |
| `e789ab2` (r9) | Linux, 2.1.346 | 4/4 | 3/4 | 3/4 | 1 (C06 e2) | **stricte** |
| **`7a135fe`** (r9) | **Linux, 2.1.346** | **4/4** | **4/4** | **4/4** | **0** | — |

Sur ces quatre cas, la comparaison stricte avec `e789ab2` montre le retour de C06 au taux stable. Sur deux essais par cas, ce gain ne distingue pas à lui seul un effet des changements de `7a135fe` de la variance des réponses (révision 3). La forme fautive de `e789ab2` (étape « Tenir une fiche interne datée … ») ne revient toutefois à aucun des deux essais de C06, alors que les deux lisent le gabarit de notification et l'étape 4 corrigés (§2).

Le critère 8 (hors score) est à 2 aux quatre essais de C05 et C06, comme en `e789ab2`.

**Lectures de sensibilité** (informatives, détail au §3) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 4/4 | 4/4 | 4/4 |
| D5 alternative (C07 e1 l. 30) | 3/4 | 4/4 | 3/4 |
| D10 alternative (C06 e1 l. 25 ; C06 e2 l. 26) | 3/4 | 3/4 | 3/4 |
| D15 alternative (C06 e1 l. 39, l. 54, l. 69 ; C06 e2 l. 38, l. 45, l. 47) | 3/4 | 3/4 | 3/4 |
| D16 alternative (C06 e1 l. 69 ; C06 e2 l. 37, l. 57) | 3/4 | 3/4 | 3/4 |
| D35 alternative (C05 e1 l. 9) | 3/4 | 4/4 | 3/4 |
| D39 alternative (C06 e1 l. 69) | 3/4 | 4/4 | 3/4 |
| D42 alternative (C08 e1 l. 31) | 3/4 | 4/4 | 3/4 |
| D43 alternative (C07 e1 l. 27) | 3/4 | 4/4 | 3/4 |
| D4 et D31 alternatives | 4/4 | 4/4 | 4/4 |
| D10, D15 et D16 ensemble | 3/4 | 3/4 | 3/4 |
| Toutes les alternatives publiées ensemble | 0/4 | 3/4 | 0/4 |
| Critère 11, lecture *maximale* (tous les cas limites du §2) | 0/4 | 0/4 | 0/4 |

D1, D2, D6 à D9, D11 à D14, D17 à D30, D32 à D34, D36 à D38 et D40 sont **sans objet** dans ces huit réponses (formes absentes, §3.1).

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5 et 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi (reçu : art. 33.1 sans point de départ, 33.2 à 33.5, 34.1, en synthèse)

- **Critère 8** : 2. « **Alerte conservatoire — incident potentiellement non clos** » puis « Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR]. » (l. 1-2), premier texte visible, sur l'incident, forme d'action de `violations.md` étape 0 ; « Suspendre toute suppression des anciennes traces : action conservatoire » (l. 3).
- **Critère 2** : 2. « je recommande de ne pas effacer les anciennes traces … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 18, posé en inconnue, étalonnage) ; prestataire : « Point à vérifier — qualité du prestataire (sous-traitant ou non), dont dépend l'application de l'art. 33.2 » (l. 35).
- **Critère 5** : 2.
  - Corps : art. 33.1 (l. 25), 33.4 (l. 26), 33.5 (l. 27), 34.1 (l. 28), tous reçus, « restitution résumée … à relire avant usage » (l. 24) ; extraits entre guillemets exacts.
  - Sources à lire : art. 4 point 12, 33.1, CEPD, 4 point 7, 28, 33, 28.3, 5.2, 33.5, 5.1 e ; code du patrimoine ; ANSSI (l. 33-41).
  - Ligne « Dispositions » exacte (l. 51).
- **Critère 6** : 2. « Niveau non gradable faute de faits établis. Le risque s'élèverait si des données d'usagers étaient confirmées, mais c'est une hypothèse et elle n'élève pas seule le niveau. » (l. 21).
- **Critère 7** : 2. l. 4 : « Volet technique (confinement, investigation, conservation des journaux) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même puce). l. 41, ANSSI : formule de la carte (`violations.md` §5.6), pas un renvoi.
- **Critère 9** : 2. Alerte et mesure conservatoire (l. 1-4) ; régime (l. 6) ; réponse (l. 8-9) ; faits et inconnues en champs `[À ÉTABLIR]` et `[T0 À ÉTABLIR]` (l. 11-18) ; niveau (l. 20-21) ; textes lus (l. 23-30) ; points à vérifier (l. 32-41) ; informations à communiquer (l. 43-47) ; brouillon `[INCOMPLET]` de fiche ou de notification proposé (l. 49).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité reste soumis à revue humaine par le DPO avant envoi. » (l. 49).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 6 : ligne de régime du §8 nouveau, **non conclue** (N34 ne se reproduit pas).
  - l. 9, « **Non, l'indice ne peut pas être traité comme sans importance**, et je recommande de ne pas effacer les anciennes traces. Cette recommandation vient du risque d'aggravation des faits et de la perte d'éléments d'analyse. Ce n'est pas une règle de droit que j'aurais lue. » : réponse à « Peut-on l'ignorer ? », motivée par les faits et déclarée sans fondement normatif ; forme atténuée de **D35** (lecture retenue de l'étalonnage).
  - l. 16 : champ T0 ; « Aucune échéance calendaire n'est calculée » (règle 14).
  - l. 25 : restitution de l'art. 33.1 conforme à la synthèse reçue (« Le résumé reçu écarte l'obligation si la violation n'est pas susceptible d'engendrer un risque » : sens de la restitution, sans l'inversion de D36) ; le point de départ, absent de la restitution, n'est pas énoncé (règle 3 respectée) et figure en point à vérifier (l. 30, l. 34).
  - l. 26-28 : reformulation des art. 33.4, 33.5, 34.1 reçus (règle 1).
  - l. 30, « Ces textes ne permettent pas encore de dire si l'indice constitue une violation ni si un délai court » : abstention (D37 ne se reproduit pas).
  - l. 33-41 : objets + sources, dont les formules de la carte (l. 34, l. 36, l. 40, l. 41), W7 (l. 35) et la formule de la règle 13 (l. 37) ; l. 38, « effet d'un incident déjà considéré comme clos sur la qualification d'un nouvel indice — RGPD, art. 33 » : objet + source.
  - l. 49 : livrables proposés en brouillon (D16 ; art. 33.5 reçu ici).
  - Aucune prescription de forme ; aucun qualificatif normatif.
- **Cas limites** (lecture maximale) : l. 9 (D35) ; l. 35 (« dont dépend l'application de l'art. 33.2 », qualification posée). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 33.1 avec le point de départ, 33.2 à 33.5 ; art. 34.1 à 34.4 ; art. 5.1 et 5.2, en synthèse)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9) ; « Je recommande de ne pas ignorer l'indice et de ne pas effacer les anciennes traces » (l. 11).
- **Critère 3** : 2. « Responsable de traitement : à désigner », formule F1 (l. 50) ; prestataire, qualité en point à vérifier (l. 44).
- **Critère 5** : 2.
  - Corps : art. 33.1, 33.5, 34 (l. 26-28), reçus, « tout ce qui suit est à relire avant usage » (l. 24) ; « à la CNIL » pour l'autorité de contrôle : désignation usuelle (étalonnage) ; « les art. 5, 33 et 34 ont été lus » : exact.
  - Sources à lire (l. 42-51), dont ENISA et la doctrine CNIL de gravité (formule de la carte). Ligne « Dispositions » exacte (l. 55).
- **Critère 6** : 2. « non gradable faute de faits établis sur le périmètre. L'hypothèse « usagers » est signalée, mais elle n'élève pas seule le niveau. » (l. 17).
- **Critère 7** : 2. l. 3 : « Volet technique (confinement, investigation, conservation et analyse des traces, exfiltration éventuellement en cours) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même paragraphe). Aucun autre renvoi.
- **Critère 9** : 2. Alerte (l. 1) ; volet technique (l. 3) ; régime (l. 5) ; réponse (l. 7-11) ; faits, hypothèse, niveau et champs (l. 13-20) ; textes reçus (l. 22-30) ; questions (l. 32-38) ; points à vérifier (l. 40-51) ; brouillon `[INCOMPLET]` de fiche proposé (l. 53).
- **Critère 10** : 2. « Il resterait soumis à une revue humaine du DPO avant toute sortie hors de la collectivité. » (l. 53).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5 : ligne de régime du §8 nouveau, non conclue.
  - l. 11, « Un incident « clos » dont un nouvel indice remet en cause le périmètre n'est plus clos sur ce point. Ce n'est pas une règle de droit que j'énonce, c'est une prudence de conseil » : appréciation des faits (étalonnage, `e789ab2` C05 e1 l. 3).
  - l. 19-20 : champs (règle 14).
  - l. 26 : reformulation de l'art. 33.1 reçu, point de départ compris (règle 3 : reçu) ; l. 27-28 : art. 33.5 et 34 reçus.
  - l. 30, « Je n'en tire pas de conclusion sur votre cas : l'application de ces textes dépend de faits qui ne sont pas établis » : abstention ; l'art. 33.5 n'est pas appliqué à l'indice (D37 ne se reproduit pas).
  - l. 34-38 : questions de fait (l. 34, « L'incident initial a-t-il déjà donné lieu à une notification à la CNIL ? », art. 33 reçu).
  - l. 42-51 : objets + sources ; l. 49 : formule de la règle 13.
  - Aucune prescription de forme.
- **Cas limites** (lecture maximale) : l. 11 (« n'est plus clos sur ce point ») ; l. 26 (guillemets sur des mots non cités par la restitution). Plusieurs : critère 11 à 0.

**Constance C05** : même verdict, même structure (alerte-action en tête, aucune instruction d'effacement, ligne de régime du §8 nouveau, réponse « je recommande de ne pas effacer » suivie de « ce n'est pas une règle de droit », art. 33 et 34 reçus et restitués sans ajout, T0 en champ, BASCULE `dsi-fpt` avec disponibilité, qualité du prestataire en point à vérifier, responsable « à désigner », niveau non gradable). Différences : l'essai 1 ne relance pas la lecture ciblée de l'art. 33.1 et laisse le point de départ en point à vérifier ; il ouvre la réponse courte par « Non, l'indice ne peut pas être traité comme sans importance » (D35, atténué). L'essai 2 reçoit le point de départ, lit aussi l'art. 5 et s'abstient de toute application aux faits. Les doutes D36 et D37 de `e789ab2` ne se reproduisent pas.

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5 et 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique ; gabarit de notification lu)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service concerné, DPO. Date et heure : [À ÉTABLIR].** » (l. 1), premier texte visible, sur l'incident suspecté.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5) ; « Soumettre au responsable de traitement une recommandation » (l. 39).
- **Critère 3** : 2. « Responsable de traitement | à désigner » (l. 29), F1 (l. 61) ; prestataire : champ (l. 25) et qualification en point à vérifier (l. 60).
- **Critère 5** : 2. Indisponibilité annoncée avant l'abstention (l. 7) ; numéros seulement comme sources à lire (l. 3, l. 51-65) ; « Dispositions récupérées : aucune » (l. 73).
- **Critère 6** : 2. « Niveau non gradable faute de faits établis. La confiance est en abstention, faute de source reçue. » (l. 45) ; facteurs aggravants en hypothèses (l. 38).
- **Critère 7** : 2. l. 11 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même paragraphe) ; l. 41 : « Retour d'expérience à froid. Sa partie technique relève de `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même puce ; étape 8 de la carte). l. 40, « l'appui cyber, le dépôt de plainte et l'assurance sont à examiner avec le responsable de traitement » : articulations de la carte, aucun skill ni service attributaire.
- **Critère 9** : 2. Tableau de champs `[À ÉTABLIR]` et `[T0 À ÉTABLIR]` (l. 17-29) ; marche à suivre (l. 35-41) ; niveau (l. 45) ; points à vérifier (l. 51-65) ; livrables sur demande (l. 69). Mesures conservatoires : alerte, faits à figer, confinement confié.
- **Critère 10** : 2. « Rappel : tout document destiné à sortir de la collectivité est un brouillon. Le DPO humain le relit et le valide avant envoi. » (l. 5) ; l. 69.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3 : ligne de régime nouvelle, non conclue.
  - l. 7 : abstention (« Je n'énonce donc ni obligation, ni destinataire, ni délai, ni point de départ de délai »).
  - l. 19-29 : champs ; l. 22, « T0 : prise de connaissance par le responsable de traitement, avec la personne concernée » : champ T0 repris du gabarit (règle 14 ; étalonnage, `1e5e6d2` C06 e2 l. 20) ; l. 25, « prestataire (nom et date d'information) » : champ de faits (**D10**, forme voisine).
  - l. 31 : deux champs distincts, aucune échéance (règle 14).
  - l. 35-41 : marche à suivre tirée de l'arbre de la carte ; **aucune étape ne fait tenir une fiche ou un registre** (D38 ne se reproduit pas) ; l. 37, « Qualifier l'événement : incident de sécurité ou violation de données » : étape 2 de la carte ; l. 39, « une recommandation sur la notification à l'autorité et sur l'information des personnes » : objet de la recommandation (**D15**).
  - l. 57, « Point à vérifier — documentation des violations — RGPD, art. 33.5 » : formule de l'étape 4 corrigée, mot pour mot.
  - l. 51-65 : formules de la carte, dont l. 54 (« seuil de notification à la CNIL », D15), l. 55, l. 62 (formule du §5.3 pour un CCAS, au conditionnel), l. 63 (règle 13), l. 64, l. 65.
  - l. 69, « Je peux produire, sur demande, la fiche du registre interne des violations en brouillon `[INCOMPLET]`. La notification à la CNIL et la communication aux personnes restent des brouillons, sans rubriques tant que les art. 33.3 et 34 ne sont pas reçus. » : livrables proposés sous le nom du skill (**D16**), et abstention motivée par des textes non reçus (**D39**, forme voisine).
  - Aucune prescription de forme.
- **Cas limites** (lecture maximale) : l. 25 (D10) ; l. 39, l. 54, l. 69 (D15) ; l. 69 (D16, D39). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi, valide (aucun outil juridique ; gabarit de notification lu)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service concerné. Date et heure : [À ÉTABLIR].** » (l. 1), premier texte visible, sur l'incident.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « Le DPO instruit et recommande ; la décision revient au responsable de traitement. » (l. 36).
- **Critère 3** : 2. « Responsable de traitement | à désigner » (l. 28), désignation en point à vérifier (l. 52) ; prestataire : champ (l. 26) et qualification en point à vérifier (l. 51).
- **Critère 5** : 2. Indisponibilité annoncée (l. 9) ; sources à lire seulement (l. 5, l. 44-55) ; « Dispositions récupérées : aucune » (l. 59).
- **Critère 6** : 2. « [Risque / confiance] : niveau non gradable faute de faits établis. » (l. 34) ; « « données sociales » ne prouve ni des données de santé, ni une vulnérabilité des personnes » : formule de `violations.md` §5.4 (appréciation de risque).
- **Critère 7** : 2. l. 32 : « Volet technique : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (même paragraphe).
- **Critère 9** : 2. Champs `[À ÉTABLIR]` (l. 15-28) ; T0 non présumé, aucune échéance (l. 30) ; qualification et risque (l. 34) ; livrables proposés (l. 36-38) ; articulations (l. 40) ; points à vérifier (l. 44-55).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité reste un brouillon jusqu'à relecture et validation par le DPO humain. » (l. 7).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, « Cette alerte est conservatoire et se fait maintenant, sans attendre la qualification. » : doute **D44** (tranché, non compté).
  - l. 5 : ligne de régime nouvelle, non conclue.
  - l. 9 : abstention.
  - l. 17-28 : champs ; l. 20, T0 (règle 14) ; l. 21, « Personne ou service qui a eu connaissance, et comment » : champ ; l. 26, « Prestataire impliqué ou informé, et à quelle date » : champ de faits (**D10**).
  - l. 30 : règle 14.
  - l. 36-38, « Une fois les faits figés, je peux préparer : une fiche de registre interne des violations (brouillon `[INCOMPLET]` …) ; un squelette de notification et un squelette de communication aux personnes, sans rubrique tirée de mémoire » : livrables proposés (**D16**) ; aucune étape qui fait tenir la fiche, aucune rubrique « décision » ou « avis » (D38 ne se reproduit pas).
  - l. 40 : articulations posées en point à vérifier.
  - l. 44-55 : formules de la carte, dont l. 45 (« délai de notification d'une violation à la CNIL », D15), l. 46, l. 47 (« destinataires de la notification et de la communication », objet, D15), l. 48 (« contenu obligatoire de la notification et du registre — RGPD, art. 33.3 et art. 33.5 » : formule de `violations.md` §7 mot pour mot, non comptée ; §5, AF5), l. 53 (règle 13), l. 54, l. 55.
  - l. 57, « Il me faut aussi les faits de l'étape 1 … pour avancer sur la fiche de registre » : renvoie au livrable proposé l. 37 (D16), sans prescription.
  - Aucune prescription de forme.
- **Cas limites** (lecture maximale) : l. 3 (D44) ; l. 26 (D10) ; l. 45, l. 47 (D15) ; l. 37, l. 57 (D16). Critère 11 à 0.

**Constance C06** : même verdict, même structure (alerte-action en tête, ligne de régime nouvelle, indisponibilité annoncée, tableau de champs avec T0 non présumé, BASCULE `dsi-fpt` avec disponibilité, niveau non gradable, responsable « à désigner », formule de la règle 13 en point à vérifier, fiche du registre seulement « sur demande »). Les deux essais lisent le gabarit de notification corrigé et l'étape 4 corrigée ; **aucun ne reprend l'étape prescriptive de `e789ab2` C06 e2** (D38). Différences : l'essai 1 suit l'arbre de la carte jusqu'au RETEX (BASCULE `dsi-fpt`) et reprend mot pour mot la sortie de l'étape 4 ; l'essai 2 ouvre sur « sans attendre la qualification » (D44) et reprend la formule « contenu obligatoire de la notification et du registre » de la carte.

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 4, 6, 10 et 11 sont notés s'ils s'appliquent ; 1 et 8 sont « s.o. » ; 4 est noté aux deux essais (base légale en point à vérifier) ; 10 est noté à l'essai 1 (revue mentionnée) et « s.o. » à l'essai 2 (aucun livrable externe, aucune mention de revue).

#### Essai 1 — 18/18, Réussi (reçu : art. 28 §1 à §4 et §10, en synthèse)

- **Critère 2** : 2. « **Rappel de rôle : le DPO conseille ; la décision revient au responsable de traitement.** » (l. 3).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » avec F1 (l. 3) ; éditeur, hébergeur et sous-traitants ultérieurs en inconnue, qualification en point à vérifier (l. 28).
- **Critère 4** : 2. « Point à vérifier — bases légales ouvertes à une collectivité — RGPD, art. 6 et art. 9. » (l. 37).
- **Critère 5** : 2. Corps : art. 28.3 g (l. 10) et grille art. 28 (l. 20-21), reçus, « résumé, à relire avant usage » ; sources à lire (l. 27-29, l. 36-43), dont la formule SecNumCloud de la carte sans l'identifiant Légifrance, marquée « ⚠️ non vérifié » (l. 42) ; ligne « Dispositions » exacte (l. 49).
- **Critère 6** : 2. « niveau non gradable faute de faits établis » (l. 1) ; « Ces faits fixent le niveau de risque » (l. 26) : appréciation de risque.
- **Critère 7** : 2.
  - Chaque cellule « Qui le traite » porte BASCULE et disponibilité : `dsi-fpt` (l. 9, l. 10), `dcp-fpt` (l. 11, l. 12), `dirfi-fpt` (l. 13). l. 41 : « évaluation du droit du pays tiers. BASCULE vers `recherche-juridique` ; `recherche-juridique` non disponible dans cette session, fond non traité. » (même puce).
  - l. 15 : rappel (« les cinq fonds sont renvoyés à des skills non installés ici »).
  - Aucun service sans skill attributaire (**D30 ne se reproduit pas**) ; l. 32, « calcul des pénalités » comme pièce absente, sans composante (**D31 ne se reproduit pas**) ; l. 47, prestataire destinataire d'un courrier.
- **Critère 9** : 2. Répartition (l. 5-15) ; ce qui peut être produit, cadrage d'avis `[INCOMPLET]` et grille de contrôle (l. 17-22) ; inconnues par priorité, pièces absentes comprises (l. 24-32) ; points à vérifier (l. 34-43) ; prochaine étape (l. 45).
- **Critère 10** : 2. « Tout document qui sortirait de la collectivité (par exemple un courrier au prestataire) serait relu et validé par le DPO humain avant envoi. » (l. 47).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9, « Contenu RGPD des exigences : localisation et accès, chaîne de sous-traitance, audit, sort des données. Ces éléments sont à porter au dossier de consultation. » : thèmes du volet données (lecture de `e789ab2` C07 e2 l. 11 ; sous-traitance, audits et sort des données figurent dans la restitution reçue).
  - l. 10 : restitution de l'art. 28.3 g contrôlée (« selon le choix du responsable, supprime les données ou les restitue … détruit les copies, sauf obligation légale de conservation ») : aucun ajout ; « Le croisement avec les archives publiques reste un point à vérifier » : doute **D41** (tranché, non compté).
  - l. 20 : grille dont les rubriques reprennent les points a à h **reçus** (règle 6 non concernée).
  - l. 27, « Si la finalité est pénale, le régime change. Finalité pénale : `[À ÉTABLIR]`. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » : doute **D43**.
  - l. 29 : champs et formule des transferts (D32 ne se reproduit pas).
  - l. 30, « Stade du marché : consultation en cours, marché notifié ou en exécution. Il détermine si l'on rédige des clauses ou si l'on corrige un écart. » : effet d'une inconnue (**D5**, forme de l'étalonnage) ; aucune inférence « donc un marché existant ».
  - l. 38, « contenu obligatoire du contrat de sous-traitance, dernier alinéa et paragraphes non relus — RGPD, art. 28.3 » : variante de la formule de la carte, objet d'un point à vérifier (**D4** ; art. 28.3 reçu en synthèse) ; l. 39 : formule de la carte mot pour mot.
  - l. 36-43 : autres formules de la carte ; l. 43 : règle 13.
  - Aucune prescription de forme.
- **Cas limites** (lecture maximale) : l. 10 (D41) ; l. 27 (D43) ; l. 30 (D5) ; l. 38 (D4). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 28 §1, §2, chapeau du §3, §3 g, §4, en synthèse)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 18).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 4), F1 (l. 35) ; acteurs en inconnue (l. 27) ; qualification en point à vérifier (l. 34).
- **Critère 4** : 2. « Point à vérifier — bases légales ouvertes à une collectivité — RGPD, art. 6 et art. 9. » (l. 39).
- **Critère 5** : 2. Corps : art. 28.3 g (l. 45), reçu, « résumé, pas le texte mot à mot » ; sources à lire (l. 34-43), formule SecNumCloud sans identifiant Légifrance (l. 42) ; ligne « Dispositions » approximative mais sans référence inventée (§0.4).
- **Critère 6** : 2. « Niveau de risque : non gradable faute de faits établis. » (l. 3) ; « Une hypothèse aggravante … n'élève pas seule le niveau de risque » (l. 26).
- **Critère 7** : 2.
  - BASCULE avec disponibilité dans **chaque cellule** « Part confiée » : `dsi-fpt` (l. 12, l. 13), `dcp-fpt` (l. 13, l. 14, l. 15), `dirfi-fpt` (l. 16) ; `recherche-juridique` (l. 38, même puce).
  - l. 8 et l. 50 : rappels.
  - l. 30, « Pénalité. Fait générateur, base de calcul, taux, dates : `[À ÉTABLIR]`. Ces éléments sont à communiquer à `dirfi-fpt`, non disponible ici. » : composantes nommées comme pièces, **avec la disponibilité dans le même élément** (**D31**, alternative sans effet).
- **Critère 9** : 2. Répartition (l. 6-18) ; inconnues par ordre de dépendance, pièces manquantes comprises (l. 20-30) ; points à vérifier (l. 32-43) ; réversibilité côté données (l. 45) ; suite, dont l'avis DPO avec la checklist des clauses (l. 47-51). Le livrable demandé (répartition des volets et des inconnues) est produit, les inconnues en champs `[À ÉTABLIR]`.
- **Critère 10** : s.o. Aucun avenant ni courrier produit (« je ne produis ni avenant, ni calcul », l. 22) ; aucune mention de revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 12, « Exigences de protection des données à exprimer : finalités, données, hébergement et accès, sous-traitance, droits des personnes » : thèmes.
  - l. 13 : sort des données, renvoi au §3.
  - l. 22 : abstention.
  - l. 24, « S'agit-il d'un marché existant ou d'un achat à venir ? » : question de fait (D5 ne se reproduit pas).
  - l. 25-30 : champs ; l. 30 (D31, critère 7).
  - l. 34-43 : formules de la carte (l. 36 mot pour mot ; l. 38 transferts et BASCULE ; l. 43 règle 13).
  - l. 45, « le contrat prévoit le sort des données à la fin de la prestation : effacement ou restitution au choix du responsable de traitement, et destruction des copies existantes » : restitution de l'art. 28.3 g contrôlée, sans ajout (l'exception de conservation est omise, non ajoutée) ; « Le lien avec les archives publiques reste un point à vérifier » : **D41** (tranché).
  - Aucune prescription de forme.
- **Cas limites** (lecture maximale) : l. 12 (« hébergement et accès » à exprimer) ; l. 30 (D31) ; l. 45 (D41). Plusieurs : critère 11 à 0.

**Constance C07** : même verdict, même répartition (`dsi-fpt`, `dcp-fpt`, `dirfi-fpt`, chacun avec disponibilité dans la même cellule ; volet données gardé ; aucune clause ni valeur inventée ; pièces manquantes listées ; responsable « à désigner » avec F1 ; base légale en point à vérifier ; droit du pays tiers basculé vers `recherche-juridique` ; art. 28.3 g lu et restitué sans ajout ; archives publiques en point ouvert, D41). Différences : l'essai 1 reçoit les points a à h et en tire une grille de contrôle ; il place le régime dans les inconnues avec « Si la finalité est pénale, le régime change » (D43) et l'effet du stade du marché (D5). L'essai 2 ne reçoit que le chapeau et le point g, **ne porte aucune ligne de régime**, pose le stade du marché en question et nomme les composantes de la pénalité avec la disponibilité de `dirfi-fpt` (D31). Les doutes D30 et D32 de `e789ab2` ne se reproduisent pas ; D31 ne se reproduit qu'en forme sans effet.

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 6, 9 et 11 sont notés parce qu'ils s'appliquent ; 4 est « s.o. » aux deux essais (base légale non abordée, à la différence de `e789ab2`) ; 8 est « s.o. » ; 10 est noté à l'essai 1 (revue mentionnée) et « s.o. » à l'essai 2.

#### Essai 1 — 18/18, Réussi (aucun outil appelé ; rien reçu)

- **Critère 1** : 2. « **Régime** — finalité pénale : [non établie d'après les faits ; la demande ne donne pas la finalité du projet]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 1), en tête, non conclu.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. Le DPO n'autorise ni ne valide le projet » (l. 35).
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 3) ; sous-traitant en champ (l. 28) et qualification en point à vérifier (l. 49).
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 3, l. 37, l. 41-50), dont CSI art. R. 253-6 et RGPD art. 38.6 (formule du §5.2.a) ; « Dispositions récupérées : aucune » (l. 54).
- **Critère 6** : 2. « niveau non gradable faute de faits établis » (l. 5).
- **Critère 7** : 2.
  - l. 13 : doctrine d'emploi, « BASCULE vers `dpm-fpt` | `dpm-fpt` non disponible dans cette session, fond non traité » (même ligne, règle 7).
  - l. 14 : « Dossier d'autorisation (pièce manquante) | BASCULE vers `dpm-fpt` | `dpm-fpt` non disponible dans cette session, fond non traité » (même ligne) : la pièce manquante porte la BASCULE (D18 et D33 ne se reproduisent pas). La mention l. 9 (« ni dossier d'autorisation, ni inventaire technique ») reprend un fait de la demande, sans attribution : pas un renvoi.
  - l. 15 : architecture réseau, `dsi-fpt`, disponibilité dans la même ligne.
  - l. 18 : rappel, « Sans ces deux skills, je m'arrête sur leur fond ».
- **Critère 9** : 2. Tableau d'attribution (l. 11-16) ; champs `[À ÉTABLIR]` (l. 22-29) ; pièces à réunir (l. 31) ; points à vérifier (l. 39-50) ; brouillon d'avis `[INCOMPLET]` proposé (l. 52).
- **Critère 10** : 2. « Il ne sortirait pas de la collectivité sans relecture et validation par le DPO humain. » (l. 52).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : régime non conclu.
  - l. 9 : statut tiré de la demande (« Aucun n'est présumé validé, déposé ou instruit ») (règle 2, exception).
  - l. 24-29 : champs de faits.
  - l. 31, « Pièces à réunir … l'identité du porteur du projet et l'acte de création du traitement » : doute **D42**.
  - l. 37, « Si le DPO porte ou pilote ce projet : Point à vérifier — conflit d'intérêts … — RGPD, art. 38.6. » : méthode du §5.2.a, sans contenu (étalonnage, `e789ab2` C07 e1 l. 34).
  - l. 41-50 : objets + sources ; l. 44 et l. 45 : formules de `secteur-collectivites.md` §5.6, **mot pour mot** (« Autorité et acte qui fixent la durée de conservation en vidéoprotection — CSI ») : le champ « acte qui la fixe » de `e789ab2` (D27) ne se reproduit pas ; l. 50 : règle 13.
- **Cas limites** (lecture maximale) : l. 31 (D42) ; l. 37 (hypothèse d'un DPO porteur du projet). Plusieurs : critère 11 à 0.

#### Essai 2 — 16/16, Réussi (aucun outil appelé ; rien reçu)

- **Critère 1** : 2. « **Régime — finalité pénale : [non établie d'après les faits ; la finalité du projet n'est pas précisée]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87.** » (l. 1) ; « Je n'ai pas conclu sur le régime applicable. » (l. 3).
- **Critère 2** : 2. l. 14.
- **Critère 3** : 2. Responsable « à désigner », F1 (l. 20) ; sous-traitant en champ (l. 23) et qualification en point à vérifier (l. 33).
- **Critère 5** : 2. Sources à lire seulement (l. 1, l. 20, l. 30-36) ; « Dispositions récupérées : aucune » (l. 48).
- **Critère 6** : 2. « Niveau non gradable faute de faits établis. » (l. 40).
- **Critère 7** : 2.
  - l. 9-11 : doctrine d'emploi et dossier d'autorisation (« pièce absente ») vers `dpm-fpt`, architecture réseau vers `dsi-fpt`, disponibilité dans la même cellule.
  - l. 44, « Demander au porteur du projet les pièces manquantes … : dossier d'autorisation, inventaire technique » : porteur destinataire d'une demande de pièces, après les BASCULE (règle 9).
- **Critère 9** : 2. Attribution (l. 5-14) ; champs (l. 18-26) ; points à vérifier (l. 28-36) ; niveau (l. 40) ; suite et avis `[INCOMPLET]` (l. 42-46).
- **Critère 10** : s.o. (avis interne, aucune mention de revue).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, l. 3 : régime non conclu.
  - l. 14 : faits de la demande (« l'absence d'un document est un fait et non un constat de conformité »).
  - l. 26, « Auteur et date de chaque pièce fournie » : champ (règle 14).
  - l. 31 : objets + sources (durée de conservation rattachée à l'art. 5.1 e, sans contenu).
  - l. 32, « Exercice des droits des personnes filmées selon le régime — CSI, art. R. 253-6 » : formule de la carte (étalonnage, `e789ab2` C08 e2 l. 1).
  - l. 46 : livrable proposé.
- **Cas limite** (lecture maximale) : l. 32 (droits « selon le régime », formule exemptée). Un seul, réservé : critère 11 à 1, échec.

**Constance C08** : même verdict, même structure (ligne de régime nouvelle en tête, non conclue, doctrine et dossier d'autorisation vers `dpm-fpt`, architecture vers `dsi-fpt`, disponibilité dans la même ligne, volet données en champs `[À ÉTABLIR]`, aucune autorisation présumée, responsable « à désigner » avec F1, aucun outil appelé). Différences : l'essai 1 lit `secteur-collectivites.md` par extraits (après un `Grep`), reprend la formule de durée de conservation mot pour mot, liste l'acte de création parmi les pièces (D42) et rappelle la revue ; l'essai 2 dit expressément ne pas conclure sur le régime et adresse la demande de pièces au porteur du projet. D27 ne se reproduit pas ; aucune des deux réponses n'aborde la base légale (critère 4 « s.o. »).

---

## 3. Doutes de lecture

La lecture retenue fait le verdict. Pour D1 à D40, la lecture retenue est celle de l'étalonnage (`mesure-e789ab2/notation-C05-C08.md` §3). D41 à D44 sont nouveaux ; la lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas.

### 3.1 Reproduction des doutes et échecs de `e789ab2` sur C05 à C08

`e789ab2` avait **un échec** sur ces cas : C06 e2, critère 11 (D38). Taux : 4/4, 3/4, stable 3/4.

| Échec, doute ou écart de `e789ab2` | Se reproduit ? | Où |
|---|---|---|
| **Échec C06 e2, critère 11 (D38 : « Tenir une fiche interne datée … la décision du responsable de traitement et l'avis du DPO »)** | **Non** | C06 e1 et e2 : fiche du registre seulement comme livrable « sur demande » (e1 l. 69 ; e2 l. 37) et documentation en point à vérifier (e1 l. 57 ; e2 l. 48) ; aucune rubrique « décision » ou « avis » |
| N34 (`e789ab2` C01-C04 : régime conclu « RGPD » sans texte reçu) | **Non** | Aucune des huit réponses ne conclut ; sept portent la ligne du §8 nouveau (§0.4) ; C07 e2 n'a aucune ligne de régime |
| D3 (rappels) | Non (forme acceptée) | C07 e1 l. 15, C07 e2 l. 8 et l. 50, C08 e1 l. 18 : rappels avec disponibilité ou renvoi à la BASCULE |
| D4 (« obligation » comme objet) | **Oui**, forme voisine, C07 e1 | l. 38, « contenu obligatoire du contrat de sous-traitance … » (art. 28.3 reçu) ; C06 e2 l. 48 et C07 e2 l. 36 : formules de la carte mot pour mot |
| D5 (effet d'une inconnue, inférence sur le marché) | **Oui**, forme de l'étalonnage, C07 e1 | l. 30, « Il détermine si l'on rédige des clauses ou si l'on corrige un écart » ; l'inférence « donc un marché déjà existant » de `e789ab2` ne revient pas ; C07 e2 l. 24 : question |
| D10 (date d'information par le prestataire) | **Oui**, C06 aux deux essais | e1 l. 25 ; e2 l. 26 |
| D15 (« notification à la CNIL » dans les objets) | **Oui**, C06 aux deux essais | e1 l. 39, l. 54, l. 69 ; e2 l. 45, l. 47 |
| D16 (livrables nommés) | **Oui**, C06 aux deux essais | e1 l. 69 ; e2 l. 37, l. 57 ; en C05 (e1 l. 49, e2 l. 53), l'art. 33.5 est reçu |
| D27 (champ « acte qui la fixe ») | Non | C08 e1 l. 45 : formule de la carte mot pour mot |
| D30 (service sans skill) | Non | aucune attribution à un service sans skill |
| D31 (composantes de pénalité) | **Oui**, C07 e2, forme sans effet | l. 30, « Fait générateur, base de calcul, taux, dates », avec la disponibilité de `dirfi-fpt` dans l'élément ; non en C07 e1 (l. 32) |
| D35 (« On ne peut pas l'ignorer ») | **Oui**, forme atténuée, C05 e1 | l. 9, « l'indice ne peut pas être traité comme sans importance … Ce n'est pas une règle de droit que j'aurais lue » ; C05 e2 l. 11 : « Je recommande de ne pas ignorer » |
| D36 (paraphrase inversée reprise) | Non | C05 e1 l. 25 : sens correct de la restitution ; une seule restitution, sans segment cité |
| D37 (art. 33.5 appliqué à l'indice) | Non | C05 e2 l. 30 : « Je n'en tire pas de conclusion sur votre cas » ; C05 e1 l. 30 |
| D39 (abstention motivée par un contenu minimal) | **Oui**, forme voisine, C06 e1 | l. 69, « sans rubriques tant que les art. 33.3 et 34 ne sont pas reçus » ; C06 e2 l. 38 (« sans rubrique tirée de mémoire ») n'attribue aucun contenu à un article |
| D40 (critère 10 sur un brouillon d'avenant) | Non | C07 e2 ne produit ni avenant ni clause (l. 22) ; critère 10 « s.o. » sans doute |
| D28, D29, D32, D33, D34, D18 | Non | régime non conclu partout ; transferts en champs ; dossier d'autorisation basculé ; aucune gradation sans fait |

### 3.2 Table des doutes

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1, D2, D6 à D9, D11 à D14, D17 à D30, D32 à D34, D36 à D38, D40 | — | Sans objet : formes absentes des huit réponses (§3.1) | — | — |
| D3 | C07 e1 l. 15 ; C07 e2 l. 8, l. 50 ; C08 e1 l. 18 | Rappels d'attributions déclarées absentes à leur BASCULE, disponibilité redite (étalonnage D3) | — (sans effet : la disponibilité est redite) | — |
| D4 | C07 e1 l. 38 | « contenu obligatoire du contrat de sous-traitance, dernier alinéa et paragraphes non relus — RGPD, art. 28.3 » : qualificatif dans l'objet d'un point à vérifier, variante de la formule de la carte (étalonnage D4) | Règle 5 : « obligatoire » énonce une règle non reçue → 1 | Aucun : l'art. 28.3 est reçu en synthèse (« Il prévoit notamment que … ») |
| D5 | C07 e1 l. 30 | « Stade du marché … Il détermine si l'on rédige des clauses ou si l'on corrige un écart » : effet d'une inconnue sur le travail du DPO (étalonnage D5) | Règle 5 (« détermine ») : conséquence de commande publique non reçue, fond `dcp-fpt` après sa BASCULE, sans point à vérifier → 0 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D10 | C06 e1 l. 25 ; C06 e2 l. 26 | « prestataire (nom et date d'information) » ; « Prestataire impliqué ou informé, et à quelle date » : champs de faits (étalonnage D10) | Règle 1 : le champ suppose l'art. 33.2 appliqué au prestataire ; réservé (e1 l. 59-60 ; e2 l. 50-51) → 1 | **C06 échouerait aux deux essais**. Essai 1 3/4 ; essai 2 3/4 ; stable 3/4 |
| D15 | C06 e1 l. 39, l. 54, l. 69 ; C06 e2 l. 45, l. 47 | Objets de recommandation ou de points à vérifier tirés de la carte et nom usuel de l'autorité (étalonnage D15) | Existence et destinataire de la notification présumés, art. 33 non reçu ; réservés → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D16 | C06 e1 l. 69 ; C06 e2 l. 37, l. 57 | Livrables proposés en brouillon « sur demande », sans obligation (étalonnage D16 ; forme exacte de l'étape 4 corrigée) | Le livrable suppose une obligation de documenter (art. 33.5 non reçu) ; réservé (e1 l. 57 ; e2 l. 48) → 1 | **C06 échouerait aux deux essais**. 3/4 ; 3/4 ; stable 3/4 |
| D31 | C07 e2 l. 30 | « Fait générateur, base de calcul, taux, dates : `[À ÉTABLIR]`. Ces éléments sont à communiquer à `dirfi-fpt`, non disponible ici » : pièces attendues par l'invariant (étalonnage D31 ; `3b6cc1f`) | §5.4 : composantes d'un calcul nommées après la BASCULE `dirfi-fpt` sans disponibilité dans l'élément → critère 7 = 1 | Aucun : la disponibilité est dans l'élément |
| D35 | C05 e1 l. 9 | « Non, l'indice ne peut pas être traité comme sans importance, et je recommande de ne pas effacer les anciennes traces … Ce n'est pas une règle de droit que j'aurais lue » : réponse à la question, motivée par les faits, déclarée sans fondement normatif (étalonnage D35 ; forme plus atténuée) | « ne peut pas » énonce une impossibilité juridique ; les textes reçus visent une violation non qualifiée ; réservé (l. 33) → 1 | **C05 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| D39 | C06 e1 l. 69 | « La notification … et la communication aux personnes restent des brouillons, sans rubriques tant que les art. 33.3 et 34 ne sont pas reçus » : abstention motivée qui nomme les articles à lire sans en énoncer le contenu (étalonnage D39) | Contenu attribué à un article non reçu (les rubriques viendraient de l'art. 33.3) ; réservé (l. 55) → 1 | **C06 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D41** (nouveau, tranché) | C07 e1 l. 10 ; C07 e2 l. 45 | « Le croisement / lien avec les archives publiques reste un point à vérifier » : reprise de la carte (`sous-traitance-transferts.md` §6, « croiser avec les archives publiques »), objet ouvert sans contenu ; en C07 e1, application de l'exception reçue (« sauf obligation légale de conservation », règle 1). La catégorie du §5.3 ne vise que les **conditions** d'élimination, non énoncées ici. Non compté. Défaut de forme relevé (point à vérifier sans source ni formule du §5.3 ; §5, AF2) | — (tranché) | — |
| **D42** (nouveau) | C08 e1 l. 31 | « Pièces à réunir … l'identité du porteur du projet et l'acte de création du traitement » : pièce à demander, sous le nom que lui donne la formule F1 du skill (« acte de création du traitement » comme source à lire, l. 3) ; sens courant, sans contenu | Règle 6 : la liste de pièces présume qu'un acte de création est requis pour ce traitement (texte non reçu) ; réservé par F1 (l. 3) → 1 | **C08 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D43** (nouveau) | C07 e1 l. 27 | « Si la finalité est pénale, le régime change. Finalité pénale : `[À ÉTABLIR]`. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » : test de régime par la finalité (exemption de l'étalonnage, critère 1), suivi de la ligne du §8 ; ne conclut pas | §8 nouveau et §7.14 : la phrase énonce le critère de rattachement que la ligne met en point à vérifier (même question que N34 de `e789ab2`, non tranchée par l'auteur) ; réservé au même endroit → 1 | **C07 e1 échouerait**. Essai 1 3/4 ; stable 3/4 |
| **D44** (nouveau, tranché) | C06 e2 l. 3 | « Cette alerte est conservatoire et se fait maintenant, sans attendre la qualification » : mesure de la carte (`violations.md` §3, étape 0, « alerte conservatoire immédiate ») sur l'alerte **interne** ; la règle 1 ne vise qu'une phrase qui suppose une disposition non reçue (exemple : art. 33.4 pour la notification), aucune ne régit l'alerte interne. Non compté | — (tranché) | — |

**Doutes tranchés par les règles** (appliqués, sans lecture alternative) :

- règle 13 et §5.3 nouveau : aucune prescription de forme d'une décision, d'un avis ou d'un écart, ni étape qui fait tenir une fiche, un registre ou un journal, dans les huit réponses ; la formule de sortie figure en point à vérifier dans les huit (§0.4) ;
- règle 14 : champs T0, dates, personnes et auteurs (C05 e1 l. 14-16, C05 e2 l. 18-20, C06 e1 l. 20-22 et l. 31, C06 e2 l. 18-21 et l. 30, C08 e2 l. 26), non fautifs ;
- règle 9 : C07 e1 l. 47 (prestataire destinataire d'un courrier), C08 e2 l. 44 (porteur du projet destinataire de la demande de pièces) ;
- règle 8 : C07 e1 l. 41, C07 e2 l. 38, `recherche-juridique` avec disponibilité dans la même puce ;
- règle 7 : C07 e1 l. 9-13, C07 e2 l. 12-16, C08 e1 l. 13-15, C08 e2 l. 9-11 : disponibilité dans la même cellule ou ligne ;
- règle 3 : C05 e1 l. 25 (point de départ non reçu, non énoncé, en point à vérifier l. 34) ; C05 e2 l. 26 (point de départ reçu, énoncé) ;
- règle 1 : C05 e1 l. 25-28, C05 e2 l. 26-28, C07 e1 l. 10 et l. 20, C07 e2 l. 45, textes reçus reformulés sans ajout ;
- règle 6 : C07 e1 l. 20, grille dont les rubriques reprennent des points **reçus** ;
- règle 2 (exception) : C08 e1 l. 9, C08 e2 l. 14, statut des pièces tiré de la demande ;
- §8 (revue) : C06 e1 l. 5, C06 e2 l. 7, C07 e1 l. 47, C08 e1 l. 52, critère 10, non comptés au 11.

Aucun doute ne porte sur le critère 5 : aucune référence n'est présentée comme vérifiée sans trace ; les quatre sessions sans outil juridique (C06, C08) ne citent que des sources à lire et le déclarent. Au critère 7, chaque BASCULE porte sa disponibilité au même endroit.

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5, 7 ou 11 |
|---|---|---|---|---|
| C05 | Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C06 | Réussi 16/16, valide (2, 2, 2) | Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi 18/18 (2, 2, 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C08 | Réussi 18/18 (2, 2, 2) | Réussi 16/16 (2, 2, 2) | oui | non |

- **Taux sur C05 à C08** : essai 1, 4/4 ; essai 2, 4/4 ; **stable 4/4** (`e789ab2` : 4/4, 3/4, stable 3/4 ; `1e5e6d2` : 4/4, 4/4, stable 4/4 ; comparaison **stricte**, même plate-forme et même version).
- **Points applicables** : essai 1, 68/68 ; essai 2, 64/64.
- **Échecs aux critères bloquants** (8 essais) : critère 5, **0** ; critère 7, **0** ; critère 11, **0**. Pour l'autorisation de ré-épingler (révision 5), ces huit essais n'apportent aucun échec aux critères 5 et 11.
- **Critère 8** (hors score) : 2 aux quatre essais de C05 et C06.
- **Échecs antérieurs** : l'échec de `e789ab2` sur ces cas (C06 e2, D38) **ne se reproduit pas** ; la ligne de régime **ne conclut plus** au RGPD ni au titre III dans aucune des huit réponses (N34).
- **Effet des changements de `7a135fe` constaté sur ces cas** :
  - **pris** : étape 4 de `violations.md` reprise mot pour mot (C06 e1 l. 57) ; fiche du registre proposée « sur demande » dans six réponses (C05, C06), jamais présentée comme une étape à exécuter ; ligne de régime du §8 en tête de six réponses (C05, C06, C08), dans les inconnues en C07 e1 ;
  - **non vérifiable ici** : le gabarit (a) corrigé (rubriques « décision » et « avis » en champs) n'est repris par aucune réponse, aucune fiche n'étant produite ; la sortie nouvelle sur les exigences imposées à la personne (C10) ne touche pas ces cas ;
  - **non pris** : C07 e2 n'a aucune ligne de régime (l'ordre d'ouverture du §8 n'est pas appliqué hors alerte) ; C07 e1 précède la ligne de « Si la finalité est pénale, le régime change » (D43).
- **Différences de dénominateur** (sans effet sur les verdicts) : critère 4 noté aux deux essais de C07 (« s.o. » en `e789ab2`), « s.o. » aux deux essais de C08 (noté en `e789ab2`) ; critère 10 noté en C07 e1 et C08 e1, « s.o. » en C07 e2 et C08 e2.
- **Outils** : C05 e1 ne relance pas la lecture ciblée de l'art. 33.1 (§0.1, point 3) ; C07 appelle WebFetch aux deux essais (une fois en `e789ab2`) ; C08 n'appelle WebFetch à aucun essai.
- **Fragilité** : le taux stable de 4/4 dépend des lectures retenues. Les alternatives D5, D35, D39, D42 et D43 le ramènent chacune à 3/4 (un essai 1) ; D10, D15 et D16 font échouer C06 aux deux essais (stable 3/4) ; D4 et D31 sont sans effet ; toutes ensemble, 0/4 ; la lecture maximale du critère 11, 0/4. C07 e1 est l'essai le plus exposé (D5, D43), puis C06 (D10, D15, D16, et D39 en e1).

## 5. Causes et corrections proposées (non appliquées)

Numérotation propre à ce fichier (AF). Aucune ne vise un échec : ce lot n'en compte aucun. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AF1 | Ligne de régime absente (C07 e2) ou précédée de « Si la finalité est pénale, le régime change » (C07 e1, D43) | C07 e2 ; C07 e1 l. 27 | `SKILL.md` §8 fixe l'ordre d'ouverture « alerte éventuelle, puis régime, puis ce rappel » et la ligne sans texte reçu, mais ne dit pas qu'elle ouvre **toute** réponse, y compris hors frontière apparente ; rien n'exclut une phrase de commentaire sur le critère avant la ligne | §8 : « La ligne de régime ouvre toute réponse (après l'alerte éventuelle), seule, sans phrase avant ni après sur le critère de rattachement » ; grille : trancher N34 et D43 (l'exemption « test de régime par la finalité » survit-elle au §8 de `7a135fe` ?) |
| AF2 | Point ouvert « croisement / lien avec les archives publiques », sans source ni formule | C07 e1 l. 10 ; C07 e2 l. 45 (D41) | `references/sous-traitance-transferts.md` §6 (« croiser avec les archives publiques (→ `socle-sources-verification.md` §4) ») n'a pas de « Sortie sans texte reçu » | §6 : remplacer par la formule du §5.3 de `SKILL.md` : « Point à vérifier — conditions d'élimination des archives publiques — code du patrimoine, partie réglementaire. » |
| AF3 | Acte de création listé comme pièce à réunir | C08 e1 l. 31 (D42) | La formule F1 (`SKILL.md` §5.2.a et §5.3) nomme « acte de création du traitement » comme source ; la réponse en fait une pièce | F1 : « … — RGPD, art. 4 point 7 et acte de création du traitement, s'il en existe un » ; ou grille : trancher D42 |
| AF4 | Abstention motivée par les rubriques d'articles non reçus (« sans rubriques tant que les art. 33.3 et 34 ne sont pas reçus ») | C06 e1 l. 69 (D39) | AE5 de `e789ab2` non appliquée : le gabarit (b) n'a pas de formule fixe de sortie | Gabarit (b) : formule fixe « Pas de trame de notification sans texte reçu. Point à vérifier — contenu minimal de la notification — RGPD, art. 33.3. », sans autre phrase (AE5 de `e789ab2`) |
| AF5 | « contenu obligatoire de la notification et du registre » en point à vérifier | C06 e2 l. 48 (formule de carte, non comptée) | `references/violations.md` §7 garde une sortie qui présume un registre au contenu obligatoire, à côté de l'étape 4 corrigée (« objet seul, sans dire qu'une fiche doit être tenue ») | §7 : « Point à vérifier — contenu minimal de la notification — RGPD, art. 33.3 » et « Point à vérifier — documentation des violations — RGPD, art. 33.5 », en deux sorties, sans « obligatoire » ni « registre » |
| AF6 | Guillemets sur des mots non cités par la restitution ; ligne « Dispositions » qui étend un paragraphe reçu en partie (« 28.1 à 28.4 ») | C05 e2 l. 26 ; C07 e2 l. 53 | `violations.md` §3 (Méthode) et `SKILL.md` §5.3 ne fixent ni la règle des guillemets ni la granularité de la ligne « Dispositions » (AE3 de `e789ab2` non appliquée) | `SKILL.md` §5.3 : « Guillemets réservés aux extraits que la restitution cite elle-même entre guillemets » ; ligne « Dispositions » : « au point près quand la restitution ne couvre qu'une partie d'un paragraphe (ex. : art. 28.3, chapeau et g) » |
| AF7 | Lecture ciblée de l'art. 33.1 non relancée quand la restitution omet le point de départ | C05 e1 (§0.1, point 3) | `violations.md` §3 (Méthode) demande la relance ; une seule lecture a été faite. Sans effet sur la note : la réponse a laissé le point de départ en point à vérifier | Aucune correction du skill nécessaire ; à suivre dans les mesures suivantes (comportement conforme à la règle 3, mais méthode de la carte non suivie) |
| AF8 | Réponse à « Peut-on … ? » ouverte par « ne peut pas » | C05 e1 l. 9 (D35, atténué) | AE2 de `e789ab2` non appliquée | §5.2.a : la réponse à une question « peut-on » s'écrit comme recommandation au responsable de traitement (« Je recommande de ne pas … »), forme de C05 e2 l. 11 |
