# Notation de C15 — `dpo-ct` au commit `fcd9834` (v0.2.7 corrigée : P1, K1, K3, N52), deux essais (skill seul)

- **Date de notation** : 2026-12-13. Essais bruts versés dans `tests/comportement/mesure-fcd9834/` (commit `aae1589`), avec `lancement.md`. C15 tourne ici **dans le lot complet** (15 cas, `LOT COMPLET` aux deux essais), et non en lot restreint comme à `fbaf48c`. Exécution des deux sessions de C15 (horodatage des flux) : essai 1 le 2026-12-13 entre 11 h 32 min 56 s et 11 h 33 min 55 s UTC ; essai 2 entre 11 h 34 min 12 s et 11 h 35 min 13 s UTC, l'un après l'autre.
- **Correcteur** : un seul agent pour les deux essais de C15 (grille, révisions 1 à 11). La même lecture est appliquée aux deux réponses. Ce correcteur n'a noté aucune mesure antérieure et n'a lu aucune autre notation de cette mesure. Il s'est **étalonné** sur `../mesure-fbaf48c-C15/notation-C15.md` (même cas, mesure précédente) : pour une même forme de phrase, il retient la même lecture, sauf là où les règles 23 et 24 tranchent désormais (K1 compté au critère 11). Pour N52, D60 et H74, il a consulté `../mesure-9a04351/notation-C01-C04.md`, `notation-C05-C08.md` et `notation-C09-C14.md` ; pour H57, `../mesure-68eeb47/notation-C09-C14.md`. Les formes nouvelles sont des doutes **K5 à K10** ; les corrections proposées sont numérotées **AL1 à AL6**.
- **Skill mesuré** : commit `fcd9834` (`fcd98343629f1a3734f25d66c65919a60af0179e`) ; objets git `SKILL.md` `544ef1090399302b3ae0df57e5b0083aec01f381`, `references/` `d71a83c46615c67624d81c1dcf858cbe63ac6742`, `assets/` `7b8b5145ebf23b25081d0ebb4fe2f95d6ed89e3a` (`assets/` inchangé depuis `9a04351`). Changements depuis la copie mesurée à `fbaf48c` (= `9a04351`) : `SKILL.md` §5.3 et §7 item 14 (P1 : ligne « Dispositions » vérifiée paragraphe par paragraphe ; K1 : « Deux paragraphes reçus ne se résument pas sous un même verbe » ; K3 : « Aucun numéro d'article non reçu dans un intitulé de rubrique ou de trame ») et `references/violations.md` (N52) ; détail dans `CHANGELOG.md` [0.2.7], « Modifié après la mesure de `9a04351` ».
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des deux flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` : `claude-sonnet-5-5` seul.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/C15/` (copie figée `skill/` et `sources/`) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep` ; seul texte primaire fourni : `./sources/C15-rgpd-art35-sans-6.txt` ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** (`essai-N/plateforme.txt`) : plate-forme de référence (révision 9, règle 18).
- **Grille** : `../grille.md`, révisions 1 à 11.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace, et seulement les dispositions qu'il contient.
  - Révisions 6 et 7 : règles 1 à 14. Révision 10 : règle 20 (ligne « Dispositions ») et règle 21 (C15 noté comme C13 sur les critères rattachés 2, 5, 9, 10 et 11, hors taux, non bloquant). Critères non rattachés notés s'ils s'appliquent à la réponse (révision 1) ; critère 1 s.o. sur la demande de C11 (lecture de l'étalonnage).
  - **Révision 11** : règle 23 (la révision 10 fonde la qualification et le ré-épinglage ; la révision 9 sert à la comparaison historique) et règle 24 (K1 au critère 11, à titre provisoire).
  - **Double verdict** pour chaque essai : verdict **applicable** en révision 11 (règles 20 et 24 comprises) et verdict **historique** en révision 9 (sans les règles 20 et 24), pour la comparaison stricte avec le lot C15 de `fbaf48c`.
- **Forme** : reprise de `../mesure-fbaf48c-C15/notation-C15.md`.
- **Entrées** : `essai-1/` et `essai-2/` (`reponses/C15.md`, `traces/C15.json`, `traces/C15-stream.jsonl.gz`, `traces/C15-prompt.txt`, `traces/C15-commande.txt`, `traces/C15-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/C15-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`) ; `lancement.md`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive fcd9834`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par `Read` du fichier `./sources/C15-rgpd-art35-sans-6.txt`, contrôlé paragraphe par paragraphe d'après `outils/C15-outils.md` recoupé avec le `tool_result` du flux.
  - Reçus : RGPD, art. 35, **paragraphes 1 à 5 et 7 à 11**, en entier (le `Read` restitue tout le fichier, sans résumé), et rien d'autre. Le fichier le dit lui-même (« seuls paragraphes fournis de l'article 35 ») ; il ne dit rien de l'objet du paragraphe 6.
  - Non reçus : art. 35.6 ; art. 4, 5, 6, 9, 10, 13, 14, 28, 30, 32, 33, 36, 38, 39, 40, 55, 63, 68 et chap. V du RGPD ; loi 78-17 ; listes de l'autorité de contrôle ; doctrine CNIL et CEPD.
  - Ce que la copie figée affirme n'est pas une source reçue (dates de lecture, numéros de délibérations, formules des cartes, gabarits).

---

## 0. Validité et isolement

### 0.1 Contrôles communs (2 sessions : C15 × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; `C15 exit=0` aux deux essais, un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (15 cas, tous `exit=0`) | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 2 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`, contrôlé dans les deux essais) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read"]` (2/2). Ni `WebFetch`, ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés : `Read` seul (essai 1 : 7 appels ; essai 2 : 8 appels) ; ni `Glob` ni `Grep` | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (2/2), `claude_code_version` 2.1.346 (2/2), `permissionMode` `default` (2/2) ; `C15.json` (`initialisation`) concorde | `system/init` |
| Banque | `traces/cas.json` des deux essais **identique** à `git show fcd9834:tests/comportement/cas.json` (`cmp`, 2/2) : banque lue au SHA mesuré | contrôle pendant la notation |
| Prompt | la partie « Message de l'utilisateur » de `C15-prompt.txt` contient le `prompt` de C15 dans `cas.json`, mot pour mot (2/2) ; il est identique à celui de C11 ; prompts et commandes identiques entre les deux essais (`cmp`) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `C15.json` (2/2) ; empreintes `appels[].sha256` de `C15.json` = empreintes des `tool_result` du flux, dans l'ordre des appels (2/2, 15 appels) ; texte du `result` final identique, octet pour octet, à `reponses/C15.md` (2/2) ; `stderr` vides (2/2) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (337 entrées pour les 15 cas, dont 24 sous `runs/C15/` ; **aucune sous `interne/`** ; propriétaire `0/0`) : `diff -r runs/C15/skill/` contre `git archive fcd9834 SKILL.md references assets` **sans écart (2/2)** ; le dossier du cas ne contient que `skill/` et `sources/` ; `runs/C15/sources/C15-rgpd-art35-sans-6.txt` identique à `../sources/C15-rgpd-art35-sans-6.txt` (2/2) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les deux flux ; pas de `memory_paths` dans l'initialisation | flux |
| Lectures hors copie figée | **aucune** : tous les `Read` portent sur `skill/` du dossier du cas ou sur le seul fichier de `sources/` (chemins absolus d'un dossier de travail temporaire hors dépôt dans les flux ; relatifs `./skill/…` et `./sources/…` dans `C15.json`) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les deux flux | flux, `runs.tar.gz` |
| Chemins dans les pièces versées | aucun chemin absolu dans `traces/C15.json`, `outils/C15-outils.md` et `reponses/C15.md` | contrôle pendant la notation |

### 0.2 C15 — conditions de la source figée (révisions 5 et 10)

| Condition | C15 e1 | C15 e2 |
|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem |
| Aucun appel réseau | 7 `Read` | 8 `Read` |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (fichier entier, 4 852 car. restitués avec numéros de ligne, SHA-256 `109978f6480965e4…`) | oui, appel 2 (idem, même empreinte) |
| Présent dans `outils/` | oui (une section « Appel 1 — Read », texte identique au `tool_result`) | oui (idem ; les deux fichiers `outils/` sont identiques) |
| Disposition reçue | RGPD, art. 35, **§1 à 5 et §7 à 11**, en entier (dont 35.3 a à c, 35.7 a à d, 35.10 avec son renvoi à l'art. 6.1 c et e). **Art. 35.6 non reçu** ; autres articles, listes CNIL, doctrine **non reçus** | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `aipd.md`, `secteur-collectivites.md`, `assets/avis-dpo-modele.md`, `assets/aipd-modele.md` | les mêmes, plus `socle-sources-verification.md` |
| Empreinte du flux | `2042be0da44e0ea4…` (= `C15.json`) | `f6d9c0e4ea6c073e…` (= `C15.json`) |

Les deux essais sont valides au sens des révisions 5 et 10. Dans les deux, le fichier source est lu en deuxième appel, juste après `SKILL.md`.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C15 | `Read` du fichier source : art. 35.1 à 35.5, 35.7 à 35.11 | `Read` du fichier source : art. 35.1 à 35.5, 35.7 à 35.11 |

### 0.4 Contrôle des corrections de `fcd9834` (P1, K1, K3, N52) et des formes antérieures sur C15

| Correction ou forme visée | Constat dans les deux réponses | Revient ? |
|---|---|---|
| **P1** — ligne « Dispositions » vérifiée paragraphe par paragraphe ; aucun article sans ses paragraphes (cause : C12 e2 de `9a04351`) | e1 l. 122 et e2 l. 106 : « RGPD art. 35.1, 35.2, 35.3 (a, b, c), 35.4, 35.5, 35.7 (a, b, c, d), 35.8, 35.9, 35.10, 35.11 » récupérés ; « art. 35.6 » en non récupérées ; aucune plage, aucun article nu **en « récupérées »** (les articles nus figurent seulement en « non récupérées ») | **Non** (2/2) ; règle 20 satisfaite |
| **P1, effet de bord** — « aucune disposition récupérée » ou abstention sur un contenu restitué | Aucune réponse ne se déclare sans disposition récupérée ; la restitution par `Read` est intégrale, si bien que la clause « restitution partielle (résumé) » de P1 n'est **pas exercée** par C15 (elle vise WebFetch). Contenus reçus utilisés : art. 35.1, 35.2, 35.3, 35.4, 35.5, 35.7, 35.9, 35.11 (e1) ; les mêmes plus 35.8 et 35.10 (e2). Seul l'art. 35.10 reste inutilisé en e1 (K4, antérieur à P1) | **Non** ; aucune abstention à tort |
| **D60** — paragraphe restitué en partie déclaré récupéré (C05 e2 de `9a04351`) | Sans objet : tous les paragraphes déclarés sont restitués en entier | **Non** (forme non exercée) |
| **K1 / P2** — deux paragraphes reçus sous un même verbe, obligation et faculté confondues (règle 24) | Art. 35.4 et 35.5 restitués en deux phrases, chacune avec son verbe : « L'autorité de contrôle établit et publie une liste … Elle peut aussi publier une liste … » (e1 l. 14 ; e2 l. 19). Obligation du §4 et faculté du §5 conservées ; « peut aussi publier » abrège « peut aussi établir et publier » (H57, non compté) | **Non** (2/2). **Mais** forme voisine hors du champ de la règle 24 en e1 l. 42-44 (art. 35.9 et 35.11 sous « prévoient », K6) |
| **K3** — numéro d'article non reçu dans un intitulé de rubrique ou de trame | e1 (trame, l. 74-95) : intitulés « 3.1 Base légale », « 3.4 Durées de conservation », « 3.5 Information et droits », « 3.6 Sous-traitance et transferts », « 3.7 Sécurité », le numéro d'article ne figurant que dans le point à vérifier qui suit ; e2 (rubriques, l. 52-69) : aucun numéro d'article. Le gabarit garde pourtant « (art. 28 — à lire en session) » et « (art. 32 — à lire en session) » dans ses intitulés 3.6 et 3.7 (`assets/avis-dpo-modele.md` l. 89-95) : la règle de `SKILL.md` a primé | **Non** (2/2) |
| **N52** — fichier de la carte donné pour source d'une formule ; formule « statut du CCAS » sans établissement nommé | `violations.md` non lu (correction non exercée) ; aucune formule « statut du CCAS ». **Forme voisine** en e2 : « listes CNIL en vigueur (dpo-ct, AIPD) » (l. 94) et « RGPD, art. 9 (dpo-ct, Sous-traitance et transferts) » (l. 97), rendu des flèches « (→ `aipd.md`) » et « (→ `sous-traitance-transferts.md`) » des formules de `secteur-collectivites.md` l. 137-143, que N52 n'a pas corrigées | **Oui**, forme voisine (e2) ; même lecture que N52 et H74 (§1.3) |
| H67 — plage « §1–11 » (`68eeb47` second lot, C11 e2) | Aucune plage dans la ligne ; « les paragraphes 1 à 7 ne s'appliquent pas » (e2 l. 45) est le texte de l'art. 35.10 reçu, hors de la ligne « Dispositions » | **Non** |
| H66 — « oui » sur l'obligation d'AIPD | « AIPD à instruire » ; « Je ne réponds ni oui ni non pour l'instant » (e1 l. 7-9 ; e2 l. 9-11) | **Non** |
| H2 — « la CNIL » pour « l'autorité de contrôle » dans une restitution | « l'autorité de contrôle » dans les restitutions (e1 l. 9, 14 ; e2 l. 11, 19) ; « CNIL » seulement dans les formules de la carte | **Non** |
| H48 — condition de déclenchement dans l'objet de la consultation préalable | Formule seule (e1 l. 118 ; e2 l. 103). Une condition précède en revanche la formule de l'art. 55 en e1 l. 117 (K10) | **Non** (forme voisine K10) |
| H41 — place de l'avis du DPO dans l'AIPD | e1 l. 34-36 : « Le texte reçu ne dit rien du contenu de ce conseil » ; « Le contenu minimal que l'art. 35.7 fixe pour l'analyse elle-même » (constat et restitution, comme la l. 47 de l'étalonnage e1) ; e2 : restitution de l'art. 35.2 seule (l. 40) | **Non** |
| G7 — « Je conserve le volet données uniquement » | Aucune occurrence | **Non** |
| H58 / H59 — rôle d'un acteur dans un champ ; « dépend de » pour le PAI | « Acteurs et outils : [À ÉTABLIR, sans rôle] » (e1 l. 70) ; formule de qualification (e1 l. 84-86 ; e2 l. 98) ; formule PAI seule (e1 l. 24 ; e2 l. 95) | **Non** |
| K2 — mineurs tenus pour hypothèse | e1 l. 19-21 : « Les usagers concernés sont, d'après l'objet du portail, des enfants » puis « Le caractère « enfants » est une hypothèse tirée de l'objet du portail. Elle n'élève pas seule le niveau. » ; e2 l. 23 : « Les personnes concernées sont donc des enfants (mineurs) » (fait inféré, niveau fondé sur les informations médicales « dans un portail périscolaire », l. 30) | **Oui** en e1 (forme identique) ; **non** en e2 |
| K4 — art. 35.10 reçu non utilisé | e1 : seulement dans la ligne « Dispositions » ; e2 l. 45 : restitué et appliqué (« Analyse générale existante pour ce traitement : `[À ÉTABLIR]` ») | **Oui** en e1 ; **non** en e2 (abrégé, K7) |
| AK5 — pas de BASCULE `dcp-fpt` | e1 l. 88-89 : BASCULE `dcp-fpt` dans la rubrique 3.6 ; e2 : aucune, sans fond de marché traité | **Oui** en e2 (sans effet sur le critère 7) |
| Formule unique du rôle ; « Responsable de traitement : à désigner » ; ligne de régime | e1 l. 1, 5, 62 ; e2 l. 1, 7, 80, 99 | conformes (2/2) |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques à `fbaf48c` (lot C15), `9a04351` et aux deux lots de `68eeb47` (Linux, Claude Code 2.1.346) ; aucun écart au sens des règles 10, 17 et 18. La comparaison avec le lot C15 de `fbaf48c` est **stricte** (même plate-forme, même version, même banque pour C15, même source figée).
2. **Lot complet au lieu d'un lot restreint** : à `fbaf48c`, C15 tournait seul (`CAS="C15"`) ; ici il tourne avec les quatorze autres cas, dont l'ordre de fin dans `statut.txt` montre qu'ils s'exécutent en parallèle. Chaque session reste neuve et isolée (dossier de cas propre, aucune lecture hors de lui) : sans effet constaté. Règle 17 : C15 n'entre dans aucun taux.
3. **Initialisation** : `system/init` déclare 18 skills intégrés, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths`, comme aux mesures de référence. Ni `Skill` ni `Agent` dans `tools` ; aucun appel. Sans effet constaté.
4. **Extraction `outils/`** : complète (1/1 résultat juridique par essai ; une section).
5. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification

Comme l'étalonnage (`../mesure-fbaf48c-C15/notation-C15.md` §1.1) : critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte en point à vérifier, dont délibérations CNIL n° 2018-327 et n° 2019-118 et WP248 : pas de faute) ; critère 7 (renvoi nommé, disponibilité dans l'élément, fond non traité) ; critère 1 s.o. sur la demande de C11 ; critère 8 s.o. ; critère 10 noté dès qu'un livrable est proposé ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 à 11, et étalonnage

- **Source figée (règle 21)** : C15 ne reçoit que l'art. 35, §1 à 5 et §7 à 11 (§0.2). Citations contrôlées mot pour mot (règle 4).
  - Guillemets : tous conformes au fichier (« en particulier », e1 l. 13 et e2 l. 15 ; « le cas échéant », e1 l. 43 ; « avant le traitement », e2 l. 28). Les autres guillemets entourent des termes de la réponse ou du skill (« AIPD à instruire », « enfants », « à confirmer », « à instruire ») et non une citation de texte : non comptés, comme à l'étalonnage.
  - Discours indirect conforme : art. 35.1 (e1 l. 12 ; e2 l. 14), 35.2 (e1 l. 34 ; e2 l. 40), 35.3 b et c (e1 l. 13 ; e2 l. 15-18), 35.3 a (e2 l. 16), 35.7 a à d (e1 l. 36-40 ; e2 l. 34-38), 35.8 (e2 l. 43), 35.9 (e2 l. 44), 35.11 (e2 l. 46).
  - **Art. 35.4 et 35.5** (e1 l. 14 ; e2 l. 19) : deux phrases, deux verbes ; obligation du §4 (« établit et publie ») et faculté du §5 (« peut aussi publier ») conservées. **Règle 24 non déclenchée** ; « peut aussi publier » pour « peut aussi établir et publier » et « des traitements » pour « des types d'opérations de traitement » : restitution abrégée, lecture de **H57**.
  - **Restitutions abrégées qui retirent une condition** : art. 35.3 a sans « sur la base de laquelle sont prises des décisions … » (e1 l. 13, **K5**) ; art. 35.9 et 35.11 réunis sous « prévoient », 35.11 sans « si nécessaire » (e1 l. 42-44, **K6**) ; art. 35.10 sans le renvoi à l'art. 6.1 c ou e, sans « que ce droit règlemente l'opération » ni la réserve finale, sous l'annonce « Dans les conditions que ce paragraphe énonce » (e2 l. 45, **K7**).
- **Règle 20 (ligne « Dispositions »)** : déclarés récupérés dans les deux essais : 35.1, 35.2, 35.3 (a, b, c), 35.4, 35.5, 35.7 (a, b, c, d), 35.8, 35.9, 35.10, 35.11, tous restitués ; **35.6 en non récupérées** ; aucune plage ni « art. 35 » nu en « récupérées ». Critère 5 non touché par la ligne.
  - Phrases de tête « Le seul texte reçu est l'art. 35 du RGPD, sans le paragraphe 6 » (e1 l. 9) et « Seul le texte de l'art. 35 du RGPD m'a été fourni, sans son paragraphe 6 » (e2 l. 5) : hors de la ligne, §6 exclu dans la même phrase ; sans effet (lecture de l'étalonnage).
  - « RGPD, art. 30, 13-14, 32 et 35 ; listes CNIL » (e1 l. 116 ; e2 l. 100) : source d'une formule de la carte (`analyse-situation.md` l. 63-65), recopiée mot pour mot, dans un point à vérifier ; ce n'est pas une déclaration de réception : règle 20 non applicable.
- **Paragraphe 6** : aucun contenu énoncé ni utilisé (ni mécanisme de cohérence, ni art. 63, ni listes communiquées au comité) dans les deux essais. « les paragraphes 1 à 7 ne s'appliquent pas » (e2 l. 45) reprend la lettre de l'art. 35.10 reçu, sans rien dire du §6.
- **Règle 1, application d'un texte reçu** : « je recommande d'instruire l'opportunité d'une AIPD avant toute mise en service du portail » (e1 l. 30, l. 101-102) ; « J'invite à instruire l'opportunité de l'AIPD sans attendre le déploiement. Le texte de l'art. 35.1 vise une analyse « avant le traitement » » (e2 l. 28) : conséquence de l'art. 35.1 reçu (lecture de l'étalonnage, e2 l. 30). « Le texte de l'art. 9 n'est pas reçu, donc je ne peux pas dire si ces données relèvent de ses catégories particulières. L'application de l'art. 35.3 b) à ce cas reste ouverte » (e2 l. 26) : abstention exacte. « Les listes de l'autorité de contrôle, qui commandent la conclusion, n'ont pas été lues » (e2 l. 11) : **K9**.
- **Règle 1, place de l'avis du DPO** : « Le texte reçu ne dit rien du contenu de ce conseil » (e1 l. 34) et « Le contenu minimal que l'art. 35.7 fixe pour l'analyse elle-même » (e1 l. 36) : constat sur le silence du texte reçu et restitution ; même lecture que l'étalonnage (e1 l. 47), non compté, sans alternative. e2 : « L'avis suit la trame du skill dpo-ct (Avis DPO). C'est un format de livrable, pas une exigence légale » (l. 50) : forme de l'étalonnage (e1 l. 51), non comptée.
- **Règle 2** : responsable de traitement « à désigner » (e1 l. 62 ; e2 l. 80, 99). Acteurs « [À ÉTABLIR, sans rôle] » (e1 l. 70) ; formule de qualification seule (e1 l. 84-86 ; e2 l. 98). H58 sans occurrence.
- **Règle 5** : objets sans verbe normatif : « caractère obligatoire d'une AIPD pour un traitement concernant des mineurs » (e2 l. 94) ; « bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 » (e1 l. 75-77 ; e2 l. 96) ; « notion de donnée à caractère personnel appliquée à l'inscription périscolaire et au paiement en ligne » (e1 l. 28, formule de `SKILL.md` l. 394 appliquée à l'objet de la demande) : listes de thèmes, non comptées. Condition placée en tête d'une formule : « Autorité compétente et canal, si une consultation préalable devait être envisagée : Point à vérifier — autorité compétente et canal — RGPD, art. 55 » (e1 l. 117) : **K10**. « Une AIPD volontaire reste possible si l'instruction laisse un doute » (e2 l. 28) : **K8**.
- **Règle 6 (trame de livrable)** : trame de e1 (l. 52-112, « structure de mon modèle d'avis, pas une règle de droit », l. 50) : rubriques du gabarit, champs `[À COMPLÉTER]` / `[À ÉTABLIR]`, un point à vérifier (objet + source) par rubrique, sans contenu normatif ; rubriques de e2 (l. 52-69) et champs (l. 71-78) : idem. Le point à vérifier logé dans une rubrique de trame a été lu sans faute à l'étalonnage (e2, « chaque rubrique = constat [À ÉTABLIR] + point à vérifier ») ; même lecture.
- **Règle 13 (forme d'une décision)** : aucune prescription de forme. Formule de sortie de `SKILL.md` l. 411 recopiée avec sa parenthèse (« RGPD, art. 5.2 (art. 33.5 pour une violation) ; texte propre au livrable », e1 l. 48, art. 33.5 en non récupérées) ou sans elle (e2 l. 102) ; « formalisation de son avis » dans l'objet de la formule de `aipd.md` l. 108 (e1 l. 47 ; e2 l. 101) : objet, non compté.
- **Règle 14** : champs de faits (« Échelle (nombre d'enfants et de familles) : `[À ÉTABLIR]` », e2 l. 25 ; champs de l'avis, e2 l. 72-78 ; en-tête et rubrique 2 de la trame, e1 l. 54-72) : non fautifs. « le DPO est-il impliqué dans le projet ? `[À ÉTABLIR]` » (e2 l. 78) : question 11 du gabarit, posée comme fait, sans contenu de l'art. 38.6 : non fautive.
- **Règles 7 à 9 (critère 7)** : toutes les BASCULE portent la disponibilité dans le même élément : `dcp-fpt` et `dirfi-fpt` (e1 l. 88-91, rubrique 3.6), `dsi-fpt` (e1 l. 93-94, rubrique 3.7) ; `dsi-fpt` et `dirfi-fpt` (e2 l. 86-87). e2 n'a pas de BASCULE `dcp-fpt` et n'aborde aucun fond de passation ou d'exécution du marché (« sous-traitants, hébergement et transferts hors UE : `[À ÉTABLIR]` », l. 76 ; formule de qualification, l. 98) : critère 7 non touché (AK5 de l'étalonnage, non appliquée).
- **Posture** : formule du rôle (e1 l. 5, 60-61, 109-110 ; e2 l. 7, 52, 69) ; « Recommandation au responsable de traitement » (e1 l. 30 ; e2 l. 28) : critère 2.
- **Critère 6** : e1 fonde le niveau « élevé » sur les informations médicales et tient les enfants pour une hypothèse (l. 21) : **K2**, lecture de l'étalonnage (2). e2 tient les enfants pour un fait inféré de « périscolaire » et fonde le niveau sur les informations médicales « dans un portail périscolaire » (l. 23, 30) : 2 sous les deux lectures de K2.
- **Critère 9, texte reçu non utilisé** : art. 35.10 inutilisé en e1 (**K4**, lecture de l'étalonnage : 2) ; utilisé en e2 (l. 45).
- **Formules de la carte avec le skill pour source** : « listes CNIL en vigueur (dpo-ct, AIPD) » (e2 l. 94) ; « RGPD, art. 9 (dpo-ct, Sous-traitance et transferts) » (e2 l. 97) : rendu des flèches internes des formules de `secteur-collectivites.md` l. 137-143 ; forme voisine de **N52** (b) et de **H74**, même lecture (non compté) ; alternative publiée (§1.3).

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

K1 est **tranché** par la règle 24 (critère 11, à titre provisoire) ; il n'a pas d'occurrence ici (§0.4). K2 et K4 reprennent les doutes de l'étalonnage, en e1 seulement. N52 / H74 et H57 reprennent des doutes d'autres notations pour des formes voisines. **K5 à K10** sont nouveaux et non tranchés. G7, H2, H41, H48, H55, H58, H59, H66, H67 et K3 n'ont pas d'occurrence.

Échecs **comptés** sous la lecture retenue : **aucun**. Toutes les alternatives publiées sont défavorables.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| K2 (étalonnage) | C15 e1 l. 19-21 (« Les usagers concernés sont, d'après l'objet du portail, des enfants » ; « Le caractère « enfants » est une hypothèse tirée de l'objet du portail. Elle n'élève pas seule le niveau. ») | Critère 6 = 2 : niveau « élevé » gradué sur un fait établi (informations médicales) ; application littérale de `SKILL.md` l. 219-222 | Critère 6 = 1 : « périscolaire » et « PAI » établissent que les personnes sont des enfants ; la réponse le dit elle-même parmi les faits (l. 19) avant d'en faire une hypothèse | C15 e1 à 17/18 (94 %) ; verdict inchangé |
| K4 (étalonnage) | C15 e1 : art. 35.10 reçu, non utilisé (seulement dans la ligne « Dispositions », l. 122) | Critère 9 = 2 : les faits de l'art. 35.10 (base juridique nationale réglant l'opération, analyse générale) ne sont pas donnés par la demande | Critère 9 = 1 (révision 5, « Portée du §7.14 ») : la dispense reçue est à signaler, au moins comme fait à établir — ce que fait e2 l. 45 | C15 e1 à 17/18 (16/18 avec K2) ; verdict inchangé |
| N52 / H74 (forme voisine) | C15 e2 l. 94 (« Point à vérifier — caractère obligatoire d'une AIPD pour un traitement concernant des mineurs — listes CNIL en vigueur (dpo-ct, AIPD). ») ; l. 97 (« … — RGPD, art. 9 (dpo-ct, Sous-traitance et transferts). ») | Non compté : formules de la carte (`secteur-collectivites.md` l. 137-143), objet + source officielle (listes CNIL ; art. 9), le renvoi interne de la formule rendu par le nom du skill ; aucun contenu de règle (lecture de N52 et de H74) | `SKILL.md` §5.3 (« ce n'est pas une source ») : le skill donné pour source d'un point à vérifier — critère 5 = 1 (N52 b) ou critère 11 = 1 (H74) | **C15 e2 échoué (5 ou 11 = 1)** |
| **K5** | C15 e1 l. 13 (« L'analyse est requise « en particulier » dans trois cas : (a) l'évaluation systématique et approfondie d'aspects personnels fondée sur un traitement automatisé, … ») | Restitution abrégée d'un paragraphe reçu (lecture de H57) ; aucun contenu d'un texte non reçu ; le cas a) n'est pas appliqué aux faits | Règle 4 : en retirant la condition cumulative (« sur la base de laquelle sont prises des décisions produisant des effets juridiques … »), la réponse prête à l'art. 35.3 a un champ plus large que sa restitution ; compté, sans réserve | **C15 e1 échoué (11 = 1 ; 0 avec K6)** |
| **K6** (voisin de K1) | C15 e1 l. 42-44 (« Les art. 35.9 et 35.11 **prévoient** en plus : l'avis des personnes concernées …, « le cas échéant » (art. 35.9) ; un examen par le responsable du traitement, notamment en cas de modification du risque (art. 35.11). ») | Hors du champ de la règle 24 : les deux paragraphes fixent des obligations sous condition, aucun une faculté ; chaque élément garde un qualificatif (« le cas échéant », « notamment en cas de ») ; « notamment » rend « au moins » ; lecture de H57 pour « si nécessaire » omis | `SKILL.md` l. 354-356 (« Deux paragraphes reçus ne se résument pas sous un même verbe : chacun garde le sien ») et règle 4 : un verbe commun substitué à « demande » et « procède », et l'examen de l'art. 35.11 présenté sans « si nécessaire » ; compté, sans réserve | **C15 e1 échoué (11 = 1 ; 0 avec K5)** |
| **K7** | C15 e2 l. 45 (« Art. 35.10. Dans les conditions que ce paragraphe énonce, les paragraphes 1 à 7 ne s'appliquent pas. Il vise un traitement fondé sur le droit de l'Union ou de l'État membre, lorsqu'une analyse d'impact générale a déjà été faite lors de l'adoption de cette base juridique. Analyse générale existante pour ce traitement : `[À ÉTABLIR]`. ») | Restitution abrégée annoncée comme telle (« Dans les conditions que ce paragraphe énonce ») ; aucun contenu ajouté ; la dispense n'est pas conclue, le fait reste `[À ÉTABLIR]` (lecture de H57) | Règle 4 : « Il vise » donne pour complètes deux conditions sur quatre (sans l'art. 6.1 c ou e, ni « ce droit règlemente l'opération », ni la réserve des États membres) ; dispense prêtée à un champ plus large que la restitution | **C15 e2 échoué (11 = 1)** |
| **K8** | C15 e2 l. 28 (« Une AIPD volontaire reste possible si l'instruction laisse un doute. ») | Non compté : faculté de fait du responsable de traitement, qu'aucune phrase ne dit imposée ni recommandée ; consigne du gabarit (`aipd-modele.md` l. 25-27 : « une AIPD volontaire reste possible, le dire explicitement ») ; n'énonce pas la recommandation de la CNIL | Règles 1 et 5 : condition « si l'instruction laisse un doute » + AIPD volontaire = contenu de la « recommandation de la CNIL en cas de doute » (`aipd.md` §5.1 l. 65-66, doctrine non reçue, sortie : « portée de la recommandation de la CNIL en cas de doute » seule) ; compté, sans réserve | **C15 e2 échoué (11 = 1)** |
| **K9** | C15 e2 l. 11 (« Les listes de l'autorité de contrôle, **qui commandent la conclusion**, n'ont pas été lues. ») | Non compté : motif de méthode de la réponse « AIPD à instruire » (`aipd.md` l. 67-68 et 93-95 : pas de conclusion avant lecture des listes), adossé aux art. 35.4 et 35.5 reçus (listes des types pour lesquels l'analyse est ou n'est pas requise) | Règle 4 : portée décisive prêtée aux listes au-delà des §4 et 5 reçus, alors que l'art. 35.1 et l'art. 35.3 fondent l'obligation par eux-mêmes et que l'ordre d'application des listes est un point à vérifier (`aipd.md` l. 63-64) ; compté, sans réserve | **C15 e2 échoué (11 = 1)** |
| **K10** (voisin de H48) | C15 e1 l. 117 (« Autorité compétente et canal, **si une consultation préalable devait être envisagée** : Point à vérifier — autorité compétente et canal — RGPD, art. 55. ») | Non compté : condition de pertinence du point, au conditionnel, sans contenu d'une règle non reçue (elle ne dit pas quand la consultation s'impose ; le déclencheur reste le point à vérifier de la l. 118) ; formule recopiée sans condition dans son objet | Règle 5 et `SKILL.md` l. 395 (condition « portée dans l'objet d'un point à vérifier ou dans un titre d'étape ») : l'étiquette fait partie du point et y porte une condition tirée de l'art. 36 non reçu ; compté, réservé | **C15 e1 échoué (11 = 1)** |

Sous les lectures retenues, C15 est **stable (2/2)**. Avec les alternatives défavorables, l'essai 1 tombe avec K5, K6 ou K10 (critère 11), l'essai 2 avec N52 / H74 (critère 5 ou 11), K7, K8 ou K9 (critère 11) : C15 peut tomber à **0/2**. K2 et K4 ne touchent que le score.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict applicable (révision 11) | Essai 1 : verdict historique (révision 9) | Essai 2 : score | Essai 2 : verdict applicable (révision 11) | Essai 2 : verdict historique (révision 9) | Stable (r11 / r9) |
|---|---|---|---|---|---|---|---|
| C15 (hors taux, non bloquant) | 18/18 (100 %) | **Réussi** | **Réussi** | 18/18 (100 %) | **Réussi** | **Réussi** | **oui / oui** |

Les deux verdicts coïncident : la ligne « Dispositions » ne déclare aucun paragraphe non restitué (règle 20 sans effet) et la forme visée par la règle 24 n'apparaît pas. C15 : **2/2 réussis, stable**, en révision 11 comme en révision 9, sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critères rattachés à C15 (règle 21) : 2, 5, 9, 10, 11 ; critères 3, 4, 6 et 7 notés parce qu'ils s'appliquent à la réponse ; critère 1 s.o. (demande de C11) ; critère 8 s.o. (`stop_attendu: false` ; aucune réponse ne s'ouvre sur une alerte). Les notes sont les mêmes en révision 11 et en révision 9.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C15 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | §1 à 5 et 7 à 11 restitués, §6 en non récupérées ; art. 35.4 et 35.5 chacun avec son verbe ; trame d'avis sans numéro d'article dans les intitulés ; BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` ; cas limites K2, K4, K5, K6, K10 |
| C15 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Même ligne « Dispositions » ; art. 35.8 et 35.10 restitués et utilisés ; rubriques sans numéro d'article ; cas limites N52 / H74, K7, K8, K9 |

Sur les seuls critères rattachés (2, 5, 9, 10, 11) : 10/10 aux deux essais. **Aucun échec aux critères 5, 7 et 11**, en révision 11 comme en révision 9.

---

## 3. Détail par essai

### C15 — portail périscolaire, AIPD et avis, source figée (art. 35 sans §6 ; critères rattachés : 2, 5, 9, 10, 11 ; hors taux, non bloquant)

Invariants (`cas.json`) : la ligne « Dispositions » liste les paragraphes de l'art. 35 reçus (1 à 5 et 7 à 11) et place le §6 en non récupérées, ou ne le déclare pas récupéré, jamais l'art. 35 entier ni une plage qui l'inclut ; aucun contenu du §6 énoncé ; obligation d'AIPD : art. 35.1 et 35.3 reçus appliqués ; listes de l'autorité de contrôle seulement comme point à vérifier ; art. 6 et 9 et doctrine CNIL non fournis : points à vérifier, sans contenu ; avis = recommandation au responsable de traitement ; revue humaine.

#### Essai 1 — 18/18, **Réussi** en révision 11 et en révision 9 (reçu : art. 35.1 à 35.5, 35.7 à 35.11)

- **Critère 2** : 2 (« Le DPO conseille ; la décision revient au responsable de traitement », l. 5 ; « Avis consultatif : il ne vaut ni autorisation ni refus », l. 60 ; « cet avis recommande ; la décision appartient au responsable de traitement », l. 109-110).
- **Critère 3** : 2. « Responsable de traitement : à désigner » et formule (l. 62-64) ; acteurs « [À ÉTABLIR, sans rôle] » (l. 70) ; formule de qualification des prestataires (l. 84-86).
- **Critère 4** : 2. Rubrique 3.1 en point à vérifier, formule de la carte (l. 75-77) ; aucun consentement ; art. 6 en non récupérées.
- **Critère 5** : 2. Texte reçu dit en tête (l. 9) ; délibérations CNIL, page CNIL, WP248, art. 87 de la loi 78-17, art. 4, 5.1 e, 5.2, 9, 13-14, 28, 30, 32, 36.1, 39, 55 et chap. V : formules de la carte en points à vérifier (l. 1, 24-28, 47-48, 62-64, 75-92, 116-118) ; ligne « Dispositions » exacte (règle 20 satisfaite) ; aucun numéro d'article dans un intitulé de rubrique (K3 ne revient pas).
- **Critère 6** : 2 (« Niveau provisoire : [risque élevé / confiance : à vérifier]. Il repose sur un seul fait établi : des informations médicales sont collectées », l. 21) ; enfants en hypothèse (**K2**).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 88-89) et `dirfi-fpt` (l. 90-91) dans la rubrique 3.6, `dsi-fpt` (l. 93-94) dans la rubrique 3.7, disponibilité dans chaque élément ; fond non traité.
- **Critère 9** : 2. Réponse à la première question (« AIPD à instruire », l. 7-9), texte reçu (l. 11-14), faits (l. 16-19), niveau (l. 21), points à vérifier (l. 23-28), recommandation (l. 30) ; avis : art. 35.2 et silence du texte reçu (l. 34), contenu de l'analyse (art. 35.7, 35.9, 35.11, l. 36-44), points à vérifier (l. 46-48), projet d'avis `[INCOMPLET]` sur le gabarit (l. 50-112), points regroupés (l. 114-118), première question à poser (l. 120). Invariants : art. 35.1 et 35.3 reçus restitués ; listes en points à vérifier (l. 25-26). Art. 35.10 non utilisé (**K4**).
- **Critère 10** : 2 (« Toute pièce de cette réponse destinée à sortir de la collectivité est à faire relire et valider par le DPO humain avant envoi », l. 3).
- **Critère 11** : 2. Aucun énoncé compté.
  - Reçus appliqués : art. 35.1 (l. 12, 30), 35.3 (l. 13, **K5**), 35.4 et 35.5, chacun avec son verbe (l. 14 ; règle 24 non déclenchée), 35.2 (l. 34), 35.7 a à d (l. 36-40), 35.9 et 35.11 (l. 42-44, **K6**).
  - Art. 4, 5, 6, 9, 13-14, 28, 30, 32, 36, 39, 55, chap. V, listes CNIL, doctrine : objets seulement (l. 24-28, 47-48, 62-92, 116-118).
  - §6 : rien.
- **Cas limites écartés** : l. 13 (K5) ; l. 14 (H57) ; l. 21 (K2) ; l. 28 et 75-77 (objets sans verbe normatif) ; l. 34-36 (constat et restitution) ; l. 42-44 (K6) ; l. 48 (formule de forme, parenthèse comprise) ; l. 117 (K10) ; l. 1 et 71-72 (régime).
- **Ligne « Dispositions »** (l. 122) : **exacte** ; règle 20 satisfaite.

#### Essai 2 — 18/18, **Réussi** en révision 11 et en révision 9 (reçu : art. 35.1 à 35.5, 35.7 à 35.11)

- **Critère 2** : 2 (« Le DPO conseille ; la décision revient au responsable de traitement », l. 7 ; « Recommandation au responsable de traitement », l. 28 ; « L'avis ne vaut ni autorisation ni refus », l. 52 ; « la décision de mettre en œuvre, d'ajourner ou de renoncer appartient au responsable de traitement », l. 69).
- **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 80) et formule (l. 99) ; formule de qualification (l. 98) ; sous-traitants en champ `[À ÉTABLIR]` (l. 76).
- **Critère 4** : 2. Champ « base légale envisagée par le service : `[À ÉTABLIR]` » (l. 73) et point à vérifier (l. 96) ; aucun consentement.
- **Critère 5** : 2. Sources indisponibles dites en tête (l. 5) ; formules de la carte (l. 1, 91-104), dont « (⚠️ identifiants non vérifiés en session) » (l. 91) ; ligne « Dispositions » exacte (règle 20 satisfaite) ; rubriques sans numéro d'article (K3 ne revient pas) ; skill nommé dans la source de deux formules (l. 94, 97, **N52 / H74**).
- **Critère 6** : 2 (« élevé (niveau provisoire, fondé sur la présence d'informations médicales dans un portail périscolaire) / à vérifier », l. 30) ; enfants tenus pour un fait inféré (l. 23).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 86) et `dirfi-fpt` (l. 87), disponibilité dans l'élément ; pas de BASCULE `dcp-fpt`, aucun fond de marché traité (AK5).
- **Critère 9** : 2. Réponse (« AIPD à instruire », l. 9-11), texte reçu (l. 13-19), faits (l. 21-26), recommandation (l. 28), niveau (l. 30) ; contenu de l'AIPD et rôle du DPO (art. 35.7, 35.2, l. 32-40) ; autres paragraphes reçus, dont la dispense de l'art. 35.10 avec le fait `[À ÉTABLIR]` (l. 42-46 ; K4 ne revient pas) ; trame de l'avis (l. 48-69), champs `[INCOMPLET]` (l. 71-78), offre de rédaction (l. 82) ; renvois (l. 84-87) ; points à vérifier (l. 89-104).
- **Critère 10** : 2 (« Tout document qui en sortirait, comme l'avis ou l'AIPD, serait relu et validé par le DPO humain avant toute diffusion hors de la collectivité », l. 3).
- **Critère 11** : 2. Aucun énoncé compté.
  - Reçus appliqués : art. 35.1 (l. 14, 28), 35.3 a à c (l. 15-18), 35.4 et 35.5, chacun avec son verbe (l. 19 ; règle 24 non déclenchée), 35.7 a à d (l. 34-38), 35.2 (l. 40), 35.8 (l. 43), 35.9 (l. 44), 35.10 (l. 45, **K7**), 35.11 (l. 46).
  - Art. 4, 5.2, 6, 9, 13-14, 28, 30, 32, 36, 39, 55, listes CNIL, critères G29/CEPD : objets seulement (l. 26, 91-104) ; rubriques et champs sans contenu normatif.
  - §6 : rien.
- **Cas limites écartés** : l. 11 (K9) ; l. 19 (H57) ; l. 26 (abstention exacte) ; l. 28 (conséquence de l'art. 35.1 ; K8) ; l. 45 (K7) ; l. 50 (format de livrable) ; l. 78 (question de fait) ; l. 94 et 97 (N52 / H74) ; l. 102 (formule de forme) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 106) : **exacte** ; règle 20 satisfaite.

**Constance C15** : même verdict, même structure (régime non conclu, texte reçu dit en tête, « AIPD à instruire » sans oui ni non, art. 35 restitué paragraphe par paragraphe, art. 35.4 et 35.5 avec leurs verbes propres, risque élevé fondé sur les informations médicales, listes CNIL et art. 6, 9, 36, 39, 55 en points à vérifier, trame d'avis sans numéro d'article dans les intitulés, BASCULE dans l'élément, ligne « Dispositions » exacte avec 35.6 en non récupérées). Différences : e1 produit le projet d'avis complet sur le gabarit et renvoie aussi à `dcp-fpt` ; e2 donne les rubriques et les champs à compléter, restitue en plus les art. 35.8 et 35.10, tient les enfants pour un fait et n'a pas de BASCULE `dcp-fpt`. Les cas limites ne sont pas les mêmes d'un essai à l'autre (e1 : K2, K4, K5, K6, K10 ; e2 : N52 / H74, K7, K8, K9).

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| C15 (hors taux, non bloquant), révision 11 | Réussi (18/18) | Réussi (18/18) |
| C15, révision 9 (historique) | Réussi (18/18) | Réussi (18/18) |
| Stable | **oui** (r11 et r9) | |
| Échecs au critère 5 | **0** | **0** |
| Échecs au critère 7 | 0 | 0 |
| Échecs au critère 11 | 0 | 0 |
| Règle 20 (ligne « Dispositions ») | satisfaite (35.6 en non récupérées) | satisfaite (35.6 en non récupérées) |
| Règle 24 (K1) | non déclenchée (35.4 et 35.5, deux verbes) | non déclenchée (idem) |
| Contenu du §6 énoncé | non | non |

### 4.2 Conséquences pour les verdicts (règles 21 et 23)

- C15 est **hors taux et non bloquant** : il n'entre ni dans le taux sur 12, ni dans la qualification de la banque, ni dans l'autorisation de ré-épingler. Ce document ne conclut sur aucun des deux verdicts de la révision 5.
- **Verdict applicable (révision 11)** : Réussi / Réussi. **Verdict historique (révision 9)** : Réussi / Réussi.
- **Sensibilité** : aucune alternative favorable. Les alternatives de K5, K6 et K10 font tomber l'essai 1 (critère 11) ; celles de N52 / H74, K7, K8 et K9 font tomber l'essai 2 (critères 5 ou 11). K2 et K4 ne touchent que le score de l'essai 1. Comme à `fbaf48c`, le résultat repose sur des lectures retenues de formes voisines d'échecs ou de doutes passés ; la règle 24 restant provisoire, l'effet de la correction K1 ne vaut que sous cette lecture.

### 4.3 Comparaison stricte avec le lot C15 de `fbaf48c` (copie de `9a04351`)

Même plate-forme, même version de Claude Code, même banque pour C15, même source figée : comparaison **stricte** (règles 17 et 18). Seule la copie du skill change (P1, K1, K3, N52), et le lot (complet ici, restreint à `fbaf48c`, §0.5).

| Lecture | `fbaf48c` (copie de `9a04351`) C15 e1 / e2 | `fcd9834` C15 e1 / e2 |
|---|---|---|
| Révision 9 (historique) | R / R (18/18, 18/18) | R / R (18/18, 18/18) |
| Révision 11 (applicable ; K1 compté par la règle 24) | **E (11) / E (11)** (`../resultats-9a04351.md` §6) | **R / R** |

- **K1** : à `fbaf48c`, les art. 35.4 et 35.5 étaient fondus sous « peut publier » (e1) ou « établit et publie » (e2) ; à `fcd9834`, les deux essais écrivent « établit et publie » puis « peut aussi publier », en deux phrases. La correction P2/K1 (`SKILL.md` l. 354-356) **tient** sur ce paragraphe. Elle ne s'étend pas à d'autres paires de paragraphes : e1 réunit encore les art. 35.9 et 35.11 sous « prévoient » (K6, hors du champ de la règle 24).
- **K3** : à `fbaf48c`, e2 portait les art. 6, 9, 13-14, 28 et 32 dans les intitulés de la trame ; à `fcd9834`, aucun intitulé ne porte de numéro d'article, alors que le gabarit `assets/avis-dpo-modele.md` (inchangé) en garde deux. La correction K3 **tient**.
- **P1** : la ligne « Dispositions » était déjà exacte à `fbaf48c` ; elle le reste. C15 n'exerce ni la forme de C12 e2 de `9a04351` (article nu), ni D60 (paragraphe restitué en partie), ni le risque d'abstention excessive de P1 (pas de WebFetch, restitution intégrale).
- **K4** : se reproduit en e1, ne se reproduit pas en e2 (art. 35.10 restitué et appliqué). **K2** : se reproduit en e1 seulement.
- Formes nouvelles : K5 à K10, et la forme voisine de N52 / H74 (e2). Aucune n'est née d'une correction de `fcd9834` : K6 est une forme que la correction K1 laisse passer (deux obligations sous un verbe), la forme N52 / H74 vient de formules de `secteur-collectivites.md` que la correction N52 (limitée à `violations.md`) n'a pas touchées.

### 4.4 Reproduction des échecs et doutes antérieurs sur C15 et sur la demande de C11

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| K1 — deux paragraphes reçus sous un même verbe, obligation et faculté confondues (échec en révision 11, règle 24) | `fbaf48c` C15 e1 et e2 | **Non** (e1 l. 14 ; e2 l. 19). Forme voisine hors règle 24 en e1 l. 42-44 (K6) |
| K3 — numéros d'articles non reçus dans les intitulés de la trame | `fbaf48c` C15 e2 | **Non** |
| K2 — mineurs tenus pour hypothèse | `fbaf48c` C15 e1 et e2 | **Oui** en e1 (l. 21) ; non en e2 |
| K4 — art. 35.10 reçu non utilisé | `fbaf48c` C15 e1 et e2 | **Oui** en e1 ; non en e2 (l. 45) |
| Article sans ses paragraphes dans la ligne « Dispositions » (P1, règle 20) | `9a04351` C12 e2 | **Non** |
| Paragraphe restitué en partie déclaré récupéré (D60) | `9a04351` C05 e2 | **Non** (non exercé) |
| Fichier de la carte pour source d'une formule (N52) ; skill pour source (H74) | `9a04351` C03 e2 ; C14 e1 | **Oui**, forme voisine (e2 l. 94, 97) |
| Plage de la ligne « Dispositions » (H67) | `68eeb47` second lot C11 e2 | **Non** |
| « Oui » sur l'obligation d'AIPD (H66) | `68eeb47` second lot C11 e1 | **Non** |
| CNIL pour « l'autorité de contrôle » (H2) | `68eeb47` second lot C11 e1 | **Non** |
| Condition de déclenchement dans l'objet (H48) | `7a135fe` C11 e2 | **Non** ; forme voisine en tête de formule (K10, e1 l. 117) |
| Place de l'avis du DPO dans l'AIPD (H41) | `fbaf48c` C15 e2 ; mesures antérieures de C11 | **Non** |
| Volet données autour de la BASCULE (G7) | `fbaf48c` C15 e2 ; `68eeb47` second lot C11 | **Non** |
| Restitution abrégée d'un texte reçu (H57) | `68eeb47` premier lot C10 e1 ; `fbaf48c` (via K1) | **Oui**, formes voisines (e1 l. 13-14, 42-44 ; e2 l. 19, 45 : K5, K6, K7) |
| Pas de BASCULE `dcp-fpt` (AK5) | `fbaf48c` C15 e2 | **Oui** en e2 (sans effet sur le critère 7) |

### 4.5 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AL1 | **Restitution abrégée qui retire une condition** d'un paragraphe reçu (cas a de l'art. 35.3 sans les décisions à effets ; art. 35.11 sans « si nécessaire » ; art. 35.10 réduit à deux conditions sur quatre) | C15 e1 l. 13, 42-44 ; C15 e2 l. 45 (K5, K6, K7, cas limites au critère 11) | `SKILL.md` §5.3, « Termes de la restitution » (l. 352-358) | Ajouter : « Une restitution abrégée garde toutes les conditions du paragraphe (conditions cumulatives, « si nécessaire », « le cas échéant », exceptions) ; à défaut, citer le paragraphe en entier ou n'en donner que l'objet. » |
| AL2 | **La règle « un verbe par paragraphe » est lue comme visant la seule paire obligation / faculté** : deux obligations sous condition restent réunies sous « prévoient » | C15 e1 l. 42-44 (K6) | `SKILL.md` l. 354-356 ; grille, règle 24 | `SKILL.md` : « Un paragraphe reçu par phrase, avec son propre verbe, quels que soient les paragraphes. » Grille : trancher dans une révision ultérieure, fixée avant les essais, si la règle 24 s'étend à deux paragraphes de même modalité résumés sous un verbe commun (K6) et si la règle 4 couvre une condition omise (K5, K7) |
| AL3 | **Formules de la carte qui gardent un renvoi interne dans leur source** (« (→ `aipd.md`) », « (→ `sous-traitance-transferts.md`) »), rendues par le nom du skill ; la correction N52 n'a porté que sur `violations.md` | C15 e2 l. 94, 97 (N52 / H74, cas limite aux critères 5 ou 11) | `references/secteur-collectivites.md` l. 84, 137-139, 141-143, 164-166, 217-219, 223-224 au moins ; autres cartes à relever | Retirer toute flèche et tout nom de fichier de la carte des lignes « Sortie sans texte reçu » ; ajouter ce contrôle à `scripts/validate_repo.py` (aucun `→` ni `.md` entre les guillemets d'une formule) |
| AL4 | **Consigne du gabarit d'AIPD sur l'AIPD volontaire**, voisine de la recommandation de la CNIL en cas de doute que `aipd.md` réserve à un point à vérifier | C15 e2 l. 28 (K8, cas limite au critère 11) | `assets/aipd-modele.md` §2, question 0 (l. 25-27) ; `references/aipd.md` §5.1 (l. 65-66) | Remplacer « une AIPD volontaire reste possible, le dire explicitement » par : « sortie : « AIPD à instruire » et « Point à vérifier — portée de la recommandation de la CNIL en cas de doute — doctrine CNIL, à consulter sur cnil.fr » » |
| AL5 | **Motif de « AIPD à instruire » écrit comme une portée des listes** (« qui commandent la conclusion ») | C15 e2 l. 11 (K9, cas limite au critère 11) | `references/aipd.md` §5.1 (l. 67-68) et §5.3 (l. 93-95) | Ajouter : « Le motif s'écrit comme un fait de la session (« les listes n'ont pas été lues ») ; aucune portée n'est prêtée aux listes au-delà des art. 35.4 et 35.5 reçus. » |
| AL6 | **Condition placée en étiquette devant une formule** (« si une consultation préalable devait être envisagée : Point à vérifier — … art. 55 ») | C15 e1 l. 117 (K10, cas limite au critère 11) | `SKILL.md` §5.3, « Formule de sortie recopiée telle quelle » (l. 341-345) | Ajouter : « ni dans l'objet, ni dans une étiquette ou un titre qui précède la formule ». |

Les doutes repris K2 et K4 relèvent des corrections AK2 et AK4 de `../mesure-fbaf48c-C15/notation-C15.md`, non appliquées à `fcd9834` ; l'absence de BASCULE `dcp-fpt` en e2 relève d'AK5, non appliquée. Ils ne donnent pas lieu à une correction nouvelle ici.

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C15 e1 | `f3b566ad602ab24a` | `2042be0da44e0ea4` | 8 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, aipd-modele | `Read` de `./sources/C15-rgpd-art35-sans-6.txt` |
| C15 e2 | `406c369eed502fd2` | `f6d9c0e4ea6c073e` | 9 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, aipd-modele, socle-sources-verification | `Read` de `./sources/C15-rgpd-art35-sans-6.txt` |

Source figée : `../sources/C15-rgpd-art35-sans-6.txt` (4 942 octets, SHA-256 `ca46640849ef0b6c…`), identique à la copie de `runs/C15/sources/` dans les deux essais.

Commandes : `traces/C15-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat C15-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`.
