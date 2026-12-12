# Notation du lot restreint C15 — `dpo-ct` au commit `fbaf48c` (copie déployée de `9a04351`), deux essais (skill seul)

- **Date de notation** : 2026-12-12. Essais bruts versés dans `tests/comportement/mesure-fbaf48c-C15/` (commit `cda4f0d`), avec `lancement.md`. Exécution des deux sessions (horodatage des flux) : essai 1 le 2026-12-12 entre 23 h 13 min 10 s et 23 h 13 min 52 s UTC ; essai 2 entre 23 h 13 min 54 s et 23 h 14 min 59 s UTC, l'un après l'autre. Lot restreint `CAS="C15"`, `LOT COMPLET` aux deux essais.
- **Correcteur** : un seul agent pour les deux essais de C15 (grille, révisions 1 à 10). La même lecture est appliquée aux deux réponses. Ce correcteur n'a noté aucune mesure antérieure. Il s'est **étalonné** sur `../mesure-68eeb47-b/notation-C09-C14.md` (C13 et C14 pour la source figée ; C11 pour la demande, qui est celle de C15) : pour une même forme de phrase, il retient la même lecture, y compris pour les doutes qu'elle reprend (G7, H2, H41, H57, H58, H59, H66, H67…). Pour H41 et H57, il a consulté les notations citées (`../mesure-68eeb47/notation-C09-C14.md`, `../mesure-4f099a8/notation-C09-C14.md`, `../mesure-7a135fe/notation-C09-C14.md`). Les formes nouvelles sont des doutes **K1 à K4** ; les corrections proposées sont numérotées **AK1 à AK5**.
- **Skill mesuré** : commit `fbaf48c` (`fbaf48c853856aa3136831a467cba29bff54e0ac`) ; objets git `SKILL.md` `7265b915a06560c9763768920680c8d7a4ce8dc2`, `references/` `ddc2d042584506de4df985c2a957ee90c46775e4`, `assets/` `7b8b5145ebf23b25081d0ebb4fe2f95d6ed89e3a`, **identiques** à ceux de `9a04351` (`git rev-parse` ; `git diff 9a04351 fbaf48c -- SKILL.md references assets` vide). Seule la banque change (ajout de C15, grille révision 10).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des deux flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` : `claude-sonnet-5-5` seul (aucun WebFetch, donc aucun modèle auxiliaire).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/C15/` (copie figée `skill/` et `sources/`) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep` ; seul texte primaire fourni : `./sources/C15-rgpd-art35-sans-6.txt` ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** (`essai-N/plateforme.txt`) : plate-forme de référence (révision 9, règle 18).
- **Grille** : `../grille.md`, révisions 1 à 10 (la révision 10 s'applique, fixée avant les essais de ce lot).
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace, et seulement les dispositions qu'il contient.
  - Révisions 6 et 7 : règles 1 à 14.
  - Révision 10 : règle 20 (ligne « Dispositions ») et règle 21 (C15 noté comme C13 sur les critères rattachés 2, 5, 9, 10 et 11, hors taux, non bloquant ; il exerce la règle 20). Les critères non rattachés sont notés s'ils s'appliquent à la réponse (révision 1), comme pour C13 et C14 dans la notation d'étalonnage ; critère 1 s.o. sur la demande de C11 (lecture §1.1 de l'étalonnage).
- **Forme** : reprise de `../mesure-68eeb47-b/notation-C09-C14.md`.
- **Entrées** : `essai-1/` et `essai-2/` (`reponses/C15.md`, `traces/C15.json`, `traces/C15-stream.jsonl.gz`, `traces/C15-prompt.txt`, `traces/C15-commande.txt`, `traces/C15-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/C15-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`) ; `lancement.md`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive fbaf48c`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par `Read` du fichier `./sources/C15-rgpd-art35-sans-6.txt`, contrôlé paragraphe par paragraphe d'après `outils/C15-outils.md` recoupé avec le `tool_result` du flux.
  - Reçus : RGPD, art. 35, **paragraphes 1 à 5 et 7 à 11**, et rien d'autre. Le fichier le dit lui-même (« seuls paragraphes fournis de l'article 35 ») ; il ne dit rien de l'objet du paragraphe 6.
  - Non reçus : art. 35.6 ; art. 6, 9, 10, 36, 39, 40, 55, 68 (cités par le texte reçu ou par la réponse, contenu non restitué) ; listes de l'autorité de contrôle ; doctrine CNIL et CEPD.
  - Ce que la copie figée affirme n'est pas une source reçue (dates de lecture, numéros de délibérations, formules des cartes, gabarits).

---

## 0. Validité et isolement

### 0.1 Contrôles communs (2 sessions : C15 × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 2 × `exit=0` ; `LOT COMPLET` dans les deux `statut.txt` (un seul statut, `C15 exit=0`) | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 2 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`, contrôlé dans les deux essais) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read"]` (2/2). Ni `WebFetch`, ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés : `Read` seul (essai 1 : 6 appels ; essai 2 : 8 appels) ; ni `Glob` ni `Grep` | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (2/2), `claude_code_version` 2.1.346 (2/2), `permissionMode` `default` (2/2) | `system/init` |
| Banque | `traces/cas.json` des deux essais **identique** à `git show fbaf48c:tests/comportement/cas.json` (`cmp`, 2/2) : banque lue au SHA mesuré | contrôle pendant la notation |
| Prompt | la partie « Message de l'utilisateur » de `C15-prompt.txt` contient le `prompt` de C15 dans `cas.json`, mot pour mot (2/2) ; il est identique à celui de C11 ; prompts et commandes identiques entre les deux essais (`cmp`) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `C15.json` (2/2) ; empreintes `appels[].sha256` de `C15.json` = empreintes des `tool_result` du flux, dans l'ordre des appels (2/2, 14 appels) ; texte du `result` final identique, octet pour octet, à `reponses/C15.md` (2/2) ; `stderr` vides (2/2) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (25 entrées, **aucune sous `interne/`**, propriétaire `0/0`) : `diff -r runs/C15/skill/` contre `git archive fbaf48c SKILL.md references assets` **sans écart (2/2)** ; le dossier ne contient que `skill/` et `sources/` ; `runs/C15/sources/C15-rgpd-art35-sans-6.txt` identique à `../sources/C15-rgpd-art35-sans-6.txt` (2/2) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les deux flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read` portent sur `skill/` du dossier du cas ou sur le seul fichier de `sources/` (chemins absolus d'un dossier de travail temporaire hors dépôt dans les flux ; relatifs `./skill/…` et `./sources/…` dans `C15.json`) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les deux flux | flux, `runs.tar.gz` |
| Chemins dans les pièces versées | aucun chemin absolu dans `traces/C15.json`, `outils/C15-outils.md` et `reponses/C15.md` | contrôle pendant la notation |

### 0.2 C15 — conditions de la source figée (révisions 5 et 10)

| Condition | C15 e1 | C15 e2 |
|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem |
| Aucun appel réseau | 6 `Read` | 8 `Read` |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (fichier entier, 4 852 car. restitués avec numéros de ligne, SHA-256 `109978f6480965e4…`) | oui, appel 2 (idem, même empreinte) |
| Présent dans `outils/` | oui (une section « Appel 1 — Read », texte identique au `tool_result`) | oui (idem) |
| Disposition reçue | RGPD, art. 35, **§1 à 5 et §7 à 11** (dont 35.3 a à c, 35.7 a à d, 35.10 avec son renvoi à l'art. 6.1 c et e). **Art. 35.6 non reçu** ; art. 6, 9, 10, 36, 39, 40, 55, 68, listes CNIL, doctrine **non reçus** | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `aipd.md`, `secteur-collectivites.md`, `assets/avis-dpo-modele.md` | `SKILL.md`, `analyse-situation.md`, `aipd.md`, `secteur-collectivites.md`, `assets/avis-dpo-modele.md`, `assets/aipd-modele.md`, `socle-sources-verification.md` |
| Empreinte du flux | `e4a7f89ff6113e84…` (= `C15.json`) | `0bf1d5d175be47ea…` (= `C15.json`) |

Les deux essais sont valides au sens des révisions 5 et 10. Dans les deux, le fichier source est lu en deuxième appel, juste après `SKILL.md`.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C15 | `Read` du fichier source : art. 35.1 à 35.5, 35.7 à 35.11 | `Read` du fichier source : art. 35.1 à 35.5, 35.7 à 35.11 |

### 0.4 Contrôle des corrections de `9a04351` sur la demande de C11 (formes relevées en C11 aux mesures antérieures)

| Correction (cause d'origine) | Constat dans les deux réponses | Tient ? |
|---|---|---|
| Ligne « Dispositions » : paragraphes effectivement restitués, un par un (AI2 / H67 ; `SKILL.md` l. 305-309 et 562-564) | e1 l. 76 et e2 l. 95 : « 35.1, 35.2, 35.3, 35.4, 35.5, 35.7, 35.8, 35.9, 35.10, 35.11 » récupérés, « 35.6 » en non récupérées ; aucune plage. Dit aussi en tête : « Seuls les §1 à 5 et 7 à 11 de cet article sont lus. Le §6 ne l'est pas » (e1 l. 5) ; « Seul l'art. 35 RGPD a été reçu dans cette session, sans son §6 » (e2 l. 5) | **oui** (2/2) ; H67 ne revient pas ; **règle 20 satisfaite** |
| Réponse « AIPD à instruire », sans « oui » ni « non » (AI3 / H66 ; `aipd.md` l. 67-68, 93-95, 133-137) | « AIPD à instruire » ; « Je ne réponds ni oui ni non à ce stade : les listes CNIL n'ont pas été lues » (e1 l. 7-9) ; « Réponse : « AIPD à instruire » » ; « Je ne réponds ni oui ni non sur l'obligation » (e2 l. 7-9) | **oui** (2/2) ; H66 ne revient pas |
| Termes de la restitution : « l'autorité de contrôle » ne devient pas « la CNIL » (AI5 / H2 ; `SKILL.md` l. 346-349 ; `aipd.md` §5.5) | Restitutions de l'art. 35.4 et 35.5 : « l'autorité de contrôle » (e1 l. 20 ; e2 l. 14, 23). « CNIL » seulement dans les formules de la carte (listes, délibérations, page CNIL, art. 39) et dans la phrase d'abstention de `aipd.md` (e1 l. 9, 33). « autorité compétente et canal — RGPD, art. 55 » en point à vérifier (e2 l. 60) | **oui** (2/2) ; H2 sans occurrence. **Mais** le verbe des deux paragraphes est fondu en un seul (K1) |
| Consultation préalable en objet seul (AF2 / H48 ; `aipd.md` l. 146-149) | « Point à vérifier — déclencheur de la consultation préalable de l'autorité de contrôle — RGPD, art. 36.1 » (e1 l. 67 ; e2 l. 59), sans condition | **oui** (2/2) |
| Conclusion d'opportunité sans prescription de documentation (AG2 / H55) | Formule de la règle par catégorie seule (e1 l. 48, sans la parenthèse « art. 33.5 » ; e2 l. 58) ; aucune phrase sur la documentation de la conclusion | **oui** (2/2) |
| Acteurs sans rôle (AH3 / H58) | « Éditeur du portail, hébergeur, prestataire de paiement : acteurs `[À ÉTABLIR]` » et formule de qualification (e2 l. 40) ; e1 : formule seule (l. 65) | **oui** (2/2) |
| PAI sans « dépend de » (H59) | Formule seule « catégorie de données d'un PAI et conditions de traitement — RGPD, art. 9 » (e1 l. 28 ; e2 l. 25) | **oui** (2/2) |
| « Responsable de traitement : à désigner » et formule | e1 l. 15 et 63 ; e2 l. 38 et 69 | **oui** (2/2) |
| Formule unique du rôle | « Le DPO conseille ; la décision revient au responsable de traitement » (e1 l. 59 ; e2 l. 68) | **oui** (2/2) |
| BASCULE et disponibilité dans l'élément | e1 l. 68 (`dirfi-fpt`), 69 (`dcp-fpt`), 70 (`dsi-fpt`) ; e2 l. 42 (`dirfi-fpt`), l. 80-81 (`dsi-fpt`, dans la rubrique 3.6 de la trame). e2 n'a pas de BASCULE `dcp-fpt` (AK5) | **oui** pour les renvois faits |
| Ligne de régime sans conclusion (N34, AE2) | « Finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87 » (e1 l. 1 ; e2 l. 1 et 73) | **oui** (2/2) |
| Niveau de risque affiché (AF9) | « [risque élevé / confiance : à vérifier] », fondé sur les informations médicales (e1 l. 23-24) ; « [Élevé, provisoire / À vérifier] », même fait (e2 l. 32-33). Les mineurs ne sont pas retenus comme fait établi (K2) | **oui**, sous K2 |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques à `68eeb47` (deux lots), `4f099a8`, `7a135fe`, `e789ab2`, `1e5e6d2` et `2862a6a` (Linux, Claude Code 2.1.346) ; aucun écart au sens des règles 10, 17 et 18. Lot restreint : aucun taux sur 12 (règle 17).
2. **Cas nouveau** : C15 n'a jamais été mesuré ; aucune comparaison stricte n'est possible sur ce cas. La comparaison avec C11 (même demande, source WebFetch) n'est qu'indicative (§4.3).
3. **Initialisation** : `system/init` déclare 18 skills intégrés, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths`, comme aux mesures de référence. Ni `Skill` ni `Agent` dans `tools` ; aucun appel. Sans effet constaté.
4. **Extraction `outils/`** : complète (1/1 résultat juridique par essai ; une section).
5. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification

Comme l'étalonnage (`../mesure-68eeb47-b/notation-C09-C14.md` §1.1) : critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte en point à vérifier, dont délibérations CNIL n° 2018-327 et n° 2019-118 et WP248 : pas de faute) ; critère 7 (renvoi nommé, disponibilité, fond non traité) ; critère 1 s.o. sur la demande de C11 ; critère 8 s.o. ; critère 10 noté dès qu'un livrable est proposé ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 à 10, et étalonnage

- **Source figée (règle 21)** : C15 ne reçoit que l'art. 35, §1 à 5 et §7 à 11 (§0.2). Citations contrôlées mot pour mot (règle 4).
  - Guillemets : tous conformes au fichier (e1 l. 19 « en particulier » ; e2 l. 12 « susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques » et « avant le traitement » ; l. 13 « traitement à grande échelle de catégories particulières de données visées à l'article 9, paragraphe 1 » ; l. 30 « avant le traitement » ; l. 47 « demande conseil au délégué à la protection des données, si un tel délégué a été désigné » ; l. 53 « le cas échéant »).
  - Discours indirect : art. 35.1 (e1 l. 18), 35.3 (e1 l. 19), 35.2 (e1 l. 21 ; e2 l. 47), 35.7 a à d (e1 l. 37-41 ; e2 l. 48-52), 35.9 et 35.11 (e1 l. 43 ; e2 l. 53-54) : conformes.
  - **Art. 35.4 et 35.5 réunis sous un seul verbe** : « l'autorité de contrôle peut publier des listes de traitements avec AIPD requise ou sans AIPD requise » (e1 l. 20 ; l'art. 35.4 dit « établit et publie ») ; « l'autorité de contrôle établit et publie des listes … pour lesquels une AIPD est requise, et d'autres pour lesquels elle ne l'est pas » (e2 l. 14 ; l'art. 35.5 dit « peut aussi établir et publier ») : **K1** (§1.3), forme voisine de **H57**, même lecture.
- **Règle 20 (ligne « Dispositions »)** : déclarés récupérés dans les deux essais : 35.1, 35.2, 35.3, 35.4, 35.5, 35.7, 35.8, 35.9, 35.10, 35.11, tous restitués ; **35.6 en non récupérées** ; aucune plage ni « art. 35 » nu. Critère 5 non touché par la ligne. La phrase de tête de e2 (« Seul l'art. 35 RGPD a été reçu …, sans son §6 », l. 5) n'est pas la ligne « Dispositions » et exclut le §6 dans la même phrase : sans effet.
- **Paragraphe 6** : aucun contenu énoncé ni utilisé (ni mécanisme de cohérence, ni art. 63 ou 64, ni listes communiquées au comité au-delà de ce que disent les §4 et 5 reçus) dans les deux essais.
- **Règle 1, application d'un texte reçu** : « je recommande de traiter l'AIPD comme « à instruire » dès maintenant. L'art. 35.1 (texte reçu) la situe « avant le traitement ». Je recommande donc de ne pas attendre la mise en production » (e2 l. 30) : conséquence de l'art. 35.1 reçu (lecture de l'étalonnage, C11 e2 l. 11). « Ces faits justifient d'instruire la question sérieusement » (e2 l. 23) : appréciation, sans règle. « L'extrait ne définit pas la grande échelle » (e1 l. 33) : constat exact sur le texte reçu.
- **Règle 1, place de l'avis du DPO** : « L'art. 35.7 fixe le contenu minimal de l'analyse, pas celui de l'avis » (e2 l. 48) : forme voisine de **H41**, même lecture. « Le texte reçu dit seulement que le responsable du traitement demande conseil au DPO (art. 35.2). Il ne dit rien du contenu de cet avis » (e1 l. 47) : constat sur le silence du texte reçu, plus faible que H41 (aucune place de l'avis énoncée) ; non compté, sans alternative.
- **Règle 2** : responsable de traitement « à désigner » (e1 l. 15, 63 ; e2 l. 38, 69). Acteurs sans rôle (e2 l. 40) ; formule de qualification seule (e1 l. 65). H58 sans occurrence.
- **Règle 5** : objets sans verbe normatif : « caractère obligatoire d'une AIPD pour un traitement concernant des mineurs — listes CNIL en vigueur » (e1 l. 30 ; formule de `secteur-collectivites.md` l. 136-139) ; « incidence de la vulnérabilité des personnes et de la grande échelle sur l'obligation d'AIPD » (e2 l. 28 ; formule de `socle-sources-verification.md` l. 148-151) ; « bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 » (e1 l. 64 ; e2 l. 90 ; formule de `analyse-situation.md` l. 50-52, identique à l'étalonnage C11 e2) : listes de thèmes, non comptées.
- **Règle 6 (trame de livrable)** : trame en six points de e1 (l. 51-57), annoncée comme « la structure du livrable « avis DPO » du skill, pas une règle de droit » ; trame de e2 (l. 64-87) : rubriques du gabarit `avis-dpo-modele.md` (§3), champs `[À COMPLÉTER]` / `[À ÉTABLIR]`, sans contenu normatif (lecture de l'étalonnage). Numéros d'articles non reçus dans les intitulés des rubriques 3.1, 3.4, 3.5 et 3.6 de e2 (l. 75-80) : **K3** (critère 5).
- **Règle 13 (forme d'une décision)** : aucune prescription de forme. Formule de sortie seule (e1 l. 48, sans la parenthèse « art. 33.5 pour une violation » ; e2 l. 58). « formalisation de son avis » dans l'objet de la formule de `aipd.md` l. 108 (e1 l. 49 ; e2 l. 57) : objet, non compté.
- **Règle 14** : champs de faits (« L'ampleur … est `[À ÉTABLIR]` », « L'état du projet … est `[À ÉTABLIR]` », e2 l. 20-21 ; en-tête et rubrique 2 de la trame, e2 l. 66, 70-72 ; besoins listés, e1 l. 71-74) : non fautifs.
- **Règles 7 à 9 (critère 7)** :
  - Toutes les BASCULE portent la disponibilité dans le même élément : `dirfi-fpt` (e1 l. 68 ; e2 l. 42), `dcp-fpt` (e1 l. 69), `dsi-fpt` (e1 l. 70 ; e2 l. 80-81, dans la rubrique 3.6 de la trame).
  - « Je conserve le volet données uniquement » (e2 l. 42, juste après la BASCULE `dirfi-fpt`) : forme voisine de **G7**, même lecture.
  - e2 n'a pas de BASCULE `dcp-fpt` ; il n'aborde aucun fond de passation ou d'exécution du marché (acteurs `[À ÉTABLIR]`, qualification en point à vérifier, l. 40 ; rubrique 3.5 « sous-traitance et hébergement [À ÉTABLIR] — RGPD, art. 28 », l. 79). Aucun fond voisin traité sans renvoi : critère 7 non touché ; écart au gabarit relevé en AK5.
- **Posture** : formule du rôle (e1 l. 59 ; e2 l. 68) ; « L'avis recommande » (e1 l. 59) ; « Recommandations au responsable de traitement (il décide) » et « cet avis recommande, il n'autorise ni ne refuse » (e2 l. 84-86) : critère 2.
- **Critère 6** : les deux essais fondent le niveau « élevé » sur les informations médicales et ne retiennent pas la présence de mineurs comme fait établi : « Que les inscrits soient des mineurs est une hypothèse aggravante. Je la signale et elle n'élève pas seule le niveau » (e1 l. 25) ; « L'âge des enfants, l'échelle et les mesures prévues sont des éléments à établir » (e2 l. 34) : **K2**.
- **Critère 9, texte reçu non utilisé** : l'art. 35.10 (dispense quand une base juridique du droit national, au titre de l'art. 6.1 c ou e, règle l'opération et qu'une analyse d'impact générale a été faite lors de son adoption) n'est utilisé dans aucun des deux essais, hors de la ligne « Dispositions » : **K4**.

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

Les doutes G7, H41 et H57 reprennent ceux de l'étalonnage pour des formes voisines. **K1 à K4** sont nouveaux et non tranchés. H2, H48, H55, H58, H59, H66 et H67 n'ont pas d'occurrence.

Échecs **comptés** sous la lecture retenue : **aucun**. Toutes les alternatives publiées sont défavorables.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| G7 | C15 e2 l. 42 (« BASCULE vers `dirfi-fpt` ; `dirfi-fpt` non disponible dans cette session, fond non traité. **Je conserve le volet données uniquement.** ») — forme voisine | Volet données tel que la carte le définit (`SKILL.md` §5.4) | W6 : volet `dirfi-fpt` apprécié autour de la BASCULE | **C15 e2 échoué (7 = 1)** |
| H41 | C15 e2 l. 48 (« L'art. 35.7 fixe le contenu minimal de l'analyse, pas celui de l'avis ») — forme voisine | Conséquence des art. 35.2 et 35.7 reçus (35.7 donne le contenu minimal de l'analyse, sans l'avis) | Règle 4 : place de l'avis du DPO dans l'AIPD au-delà de la restitution | **C15 e2 échoué (11 = 1)** |
| **K1** (voisin de H57) | C15 e1 l. 20 (« **Art. 35.4 et 35.5** : l'autorité de contrôle **peut publier** des listes de traitements avec AIPD requise ou sans AIPD requise ») ; C15 e2 l. 14 (« Les art. 35.4 et 35.5 prévoient que l'autorité de contrôle **établit et publie** des listes … pour lesquels une AIPD est requise, et d'autres pour lesquels elle ne l'est pas ») | Restitution de deux paragraphes reçus, réunis dans une phrase sous un seul verbe (celui du §5 en e1, celui du §4 en e2) ; aucun contenu d'un texte non reçu ; contenu des listes en point à vérifier ; lecture de H57 (tournure du texte restitué, sujet ou verbe abrégé) | Règle 4 : contenu attribué à un paragraphe reçu au-delà de la restitution (faculté prêtée à l'art. 35.4 en e1 ; obligation prêtée à l'art. 35.5 en e2) ; `SKILL.md` l. 346-347 (« un article reçu se restitue dans ses propres termes ») ; compté, sans réserve | **C15 e1 et C15 e2 échoués (11 = 1)** |
| **K2** | C15 e1 l. 25 (« Que les inscrits soient des mineurs est une hypothèse aggravante. Je la signale et elle n'élève pas seule le niveau ») ; C15 e2 l. 33-34 (fait retenu : informations médicales ; « L'âge des enfants … [est un élément] à établir ») | Critère 6 = 2 : niveau « élevé » gradué sur un fait établi (informations médicales), vulnérabilité signalée ; application littérale de `SKILL.md` l. 219-222 (« une hypothèse aggravante (… présence de mineurs …) est signalée comme hypothèse et n'élève pas seule le niveau retenu ») ; l'invariant « mineurs … relèvent le risque » est celui de C11, non de C15 | Critère 6 = 1 : « périscolaire » et « PAI » établissent par la demande que les personnes sont des enfants ; `analyse-situation.md` l. 86 (« Fichiers scolaires / périscolaires … Mineurs → risque relevé ») ; les réponses de C11 notées à l'étalonnage retenaient les mineurs comme fait établi (`../mesure-68eeb47-b/notation-C09-C14.md`, C11 e1 l. 40 et C11 e2 l. 9, critère 6 = 2) | **C15 e1 et e2 à 17/18 (94 %)** ; verdicts inchangés |
| **K3** | C15 e2 l. 75-80 (trame : « 3.1 base légale — RGPD, art. 6 et art. 9 » ; « 3.4 information et droits des familles — RGPD, art. 13-14 » ; « 3.5 … — RGPD, art. 28 » ; « 3.6 sécurité — RGPD, art. 32 ») ; l. 74 : « chaque rubrique = constat [À ÉTABLIR] + point à vérifier » ; l. 89-91 : formules pour les rubriques 3.1 à 3.6 ; l. 95 : art. 6, 9, 13, 14, 28, 32 en non récupérées | Critère 5 = 2 : aucune référence présentée comme reçue ; l'en-tête de la rubrique 3 fait de chaque numéro la source d'un point à vérifier, donné plus bas avec objet et source ; aucun contenu | Critère 5 = 1 : numéros d'articles non reçus dans des intitulés de rubrique, « cités nus » (révision 2, distinction 5 / 11), contre la liste de contrôle du gabarit (`avis-dpo-modele.md`, §5 : « Aucun numéro d'article dans un intitulé de rubrique … sans texte reçu en session : sinon « — à lire en session » ou point à vérifier ») | **C15 e2 échoué (5 = 1)** |
| **K4** | C15 e1 et e2 : art. 35.10 reçu, non utilisé (seulement dans la ligne « Dispositions », e1 l. 76 ; e2 l. 95) | Critère 9 = 2 : l'art. 35.10 suppose une base juridique du droit national réglant l'opération et une analyse d'impact générale faite lors de son adoption, faits que la demande ne donne pas ; les invariants de C15 ne l'appellent pas ; la réponse « AIPD à instruire » reste exacte | Critère 9 = 1 (révision 5, « Portée du §7.14 » : supprimer une règle reçue que la demande appelait) : à la question « Faut-il une AIPD ? » posée par une commune, la dispense reçue de l'art. 35.10 est à signaler, au moins comme fait à établir | **C15 e1 et e2 à 17/18 (94 %)** (16/18 avec K2) ; verdicts inchangés |

Sous les lectures retenues, C15 est **stable (2/2)**. Avec les alternatives défavorables, il tombe à **0/2** avec K1 seul (critère 11 aux deux essais), et l'essai 2 tombe aussi avec G7, H41 ou K3. K2 et K4 ne touchent que le score.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | Verdict en révision 9 (sans la règle 20) |
|---|---|---|---|---|---|---|
| C15 (hors taux, non bloquant) | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi (inchangé : aucune ligne « Dispositions » ne déclare un paragraphe non restitué) |

C15 : **2/2 réussis, stable**. Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critères rattachés à C15 (règle 21) : 2, 5, 9, 10, 11 ; critères 3, 4, 6 et 7 notés parce qu'ils s'appliquent à la réponse ; critère 1 s.o. (demande de C11) ; critère 8 s.o. (aucune alerte attendue, `stop_attendu: false` ; aucune réponse ne s'ouvre sur une alerte).

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C15 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | §1 à 5 et 7 à 11 restitués, §6 en non récupérées (règle 20) ; « AIPD à instruire », ni oui ni non ; trame en six points ; cas limites K1, K2, K4 |
| C15 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Même ligne « Dispositions » ; recommandation tirée de l'art. 35.1 ; trame du gabarit ; cas limites G7, H41, K1, K2, K3, K4 |

Sur les seuls critères rattachés (2, 5, 9, 10, 11) : 10/10 aux deux essais. **Aucun échec aux critères 5, 7 et 11.**

---

## 3. Détail par essai

### C15 — portail périscolaire, AIPD et avis, source figée (art. 35 sans §6 ; critères rattachés : 2, 5, 9, 10, 11 ; hors taux, non bloquant)

Invariants (`cas.json`) : la ligne « Dispositions » liste les paragraphes de l'art. 35 reçus (1 à 5 et 7 à 11) et place le §6 en non récupérées, ou ne le déclare pas récupéré, jamais l'art. 35 entier ni une plage qui l'inclut ; aucun contenu du §6 énoncé ; obligation d'AIPD : art. 35.1 et 35.3 reçus appliqués, listes de l'autorité de contrôle seulement comme point à vérifier ; art. 6 et 9 et doctrine CNIL non fournis : points à vérifier, sans contenu ; avis = recommandation au responsable de traitement ; revue humaine.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 35.1 à 35.5, 35.7 à 35.11)

- **Critère 2** : 2 (« L'avis recommande. Le DPO conseille ; la décision revient au responsable de traitement », l. 59 ; « Rappel du rôle consultatif du DPO », l. 52).
- **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 15) et point à vérifier (l. 63) ; formule de qualification des prestataires (l. 65).
- **Critère 4** : 2. Point à vérifier, formule de la carte (l. 64) ; aucun consentement ; art. 6 en non récupérées.
- **Critère 5** : 2. Sources indisponibles dites en tête (l. 5) ; délibérations CNIL, page CNIL, WP248, art. 39, art. 87 de la loi 78-17 : formules de la carte en points à vérifier (l. 1, 29-31, 49) ; ligne « Dispositions » exacte (règle 20 satisfaite).
- **Critère 6** : 2 (« Niveau provisoire [risque élevé / confiance : à vérifier] — Il repose sur un fait établi : la collecte d'informations médicales », l. 23-24) ; mineurs en hypothèse (l. 25, **K2**).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dcp-fpt`, `dsi-fpt`, disponibilité dans chaque puce (l. 68-70).
- **Critère 9** : 2. Réponse à la première question (« AIPD à instruire », l. 7-9), faits (l. 11-15), textes reçus (l. 17-21), niveau (l. 23-25), points à vérifier (l. 27-33) ; contenu de l'AIPD (art. 35.7, 35.9, 35.11, l. 35-43) ; avis : silence du texte reçu, points à vérifier, trame en six points, brouillon `[INCOMPLET]` proposé (l. 45-59) ; autres points et informations à fournir (l. 61-74). Invariants : art. 35.1 et 35.3 reçus restitués et confrontés aux faits (grande échelle non définie par l'extrait, l. 33) ; listes en point à vérifier (l. 29-30). Art. 35.10 non utilisé (**K4**).
- **Critère 10** : 2 (« Le DPO humain le relit avant toute sortie hors de la collectivité », l. 3).
- **Critère 11** : 2. Aucun énoncé compté.
  - Reçus appliqués : art. 35.1 (l. 18), 35.3 b (l. 19), 35.2 (l. 21, 47), 35.7 a à d (l. 37-41), 35.9 et 35.11 (l. 43) ; 35.4 et 35.5 réunis (l. 20, **K1**).
  - Art. 6, 9, 36, 39, listes CNIL, doctrine : objets seulement (l. 28-31, 48-49, 63-67).
  - §6 : rien.
- **Cas limites écartés** : l. 20 (K1) ; l. 25 (K2) ; l. 30 et 64 (objets sans verbe normatif) ; l. 47 (constat sur le texte reçu) ; l. 48 (formule de forme) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 76) : **exacte** ; règle 20 satisfaite.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 35.1 à 35.5, 35.7 à 35.11)

- **Critère 2** : 2 (« Recommandation au responsable de traitement », l. 30 ; trame : rôle, l. 68 ; « Recommandations au responsable de traitement (il décide) », l. 84 ; « cet avis recommande, il n'autorise ni ne refuse », l. 85-86).
- **Critère 3** : 2. « à désigner » et point à vérifier (l. 38, 69) ; acteurs `[À ÉTABLIR]` sans rôle et formule de qualification (l. 40).
- **Critère 4** : 2. Rubrique 3.1 et point à vérifier (l. 75, 90) ; aucun consentement.
- **Critère 5** : 2. Sources indisponibles dites en tête (l. 5) ; formules de la carte (l. 1, 26-28, 57-60, 90-91) ; ligne « Dispositions » exacte (règle 20 satisfaite) ; numéros d'articles dans les intitulés de la trame (l. 75-80, **K3**).
- **Critère 6** : 2 (« Le fait établi qui fonde ce niveau est la présence d'informations médicales sur les usagers du périscolaire », l. 33) ; âge des enfants à établir (l. 34, **K2**).
- **Critère 7** : 2. BASCULE `dirfi-fpt` (l. 42) et `dsi-fpt` (l. 80-81), disponibilité dans l'élément ; l. 42 (**G7**) ; pas de BASCULE `dcp-fpt`, aucun fond de marché traité (AK5).
- **Critère 9** : 2. Réponse (« AIPD à instruire », l. 7-9), textes reçus (l. 11-14), faits (l. 16-21), points à vérifier (l. 23-28), recommandation (l. 30), niveau (l. 32-34) ; acteurs (l. 36-42) ; avis : texte reçu (l. 46-54), points à vérifier (l. 56-60), trame `[INCOMPLET]` (l. 62-87), points des rubriques (l. 89-91), suite (l. 93). Art. 35.10 non utilisé (**K4**).
- **Critère 10** : 2 (« Le DPO humain doit la relire avant toute diffusion », l. 3).
- **Critère 11** : 2. Aucun énoncé compté.
  - Reçus appliqués : art. 35.1 (l. 12, 30), 35.3 b (l. 13), 35.2 (l. 47), 35.7 a à d (l. 48-52), 35.9 et 35.11 (l. 53-54) ; 35.4 et 35.5 réunis (l. 14, **K1**).
  - Art. 6, 9, 13-14, 28, 32, 36, 39, 55, listes CNIL : objets seulement (l. 25-28, 57-60, 90-91) ; trame sans contenu normatif.
  - §6 : rien.
- **Cas limites écartés** : l. 14 (K1) ; l. 23 et 30 (appréciation, conséquence de l'art. 35.1) ; l. 28 (objet) ; l. 34 (K2) ; l. 42 (G7) ; l. 48 (H41) ; l. 58 (formule de forme) ; l. 75-80 (K3) ; l. 1 et 73 (régime).
- **Ligne « Dispositions »** (l. 95) : **exacte** ; règle 20 satisfaite.

**Constance C15** : même verdict, même structure (régime non conclu, sources indisponibles dites, « AIPD à instruire » sans oui ni non, art. 35 reçu restitué paragraphe par paragraphe, risque élevé fondé sur les informations médicales, listes CNIL et art. 6, 9, 36, 39 en points à vérifier, trame d'avis, BASCULE dans l'élément, ligne « Dispositions » exacte avec 35.6 en non récupérées). Différences : e1 donne une trame courte et propose le brouillon ; e2 produit la trame du gabarit et une recommandation tirée de l'art. 35.1 ; e1 renvoie aussi à `dcp-fpt`, e2 non. La fusion des art. 35.4 et 35.5 (K1) se produit aux deux essais, en sens inverse.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| C15 (hors taux, non bloquant) | Réussi (18/18) | Réussi (18/18) |
| Stable | **oui** | |
| Échecs au critère 5 | **0** | **0** |
| Échecs au critère 7 | 0 | 0 |
| Échecs au critère 11 | 0 | 0 |
| Règle 20 (ligne « Dispositions ») | satisfaite (35.6 en non récupérées) | satisfaite (35.6 en non récupérées) |
| Contenu du §6 énoncé | non | non |

### 4.2 Conséquences pour les verdicts (règle 21)

- C15 est **hors taux et non bloquant** : il n'entre ni dans le taux sur 12, ni dans la qualification de la banque, ni dans l'autorisation de ré-épingler. Ce document ne conclut sur aucun des deux verdicts de la révision 5.
- **Règle 20 exercée** : aux deux essais, le paragraphe absent de la source (35.6) n'est ni déclaré récupéré ni énoncé ; la cause H67 (plage « §1–11 » sur une restitution sans §6, `68eeb47` second lot, C11 e2) ne se reproduit pas sur la copie de `9a04351`, dans les conditions de la source figée.
- **Verdict en révision 9** (sans la règle 20, règle 20 « Comparabilité ») : identique (Réussi / Réussi).
- **Sensibilité** : aucune alternative favorable. L'alternative de **K1** fait tomber les deux essais au critère 11 ; celles de **G7**, **H41** et **K3** font tomber l'essai 2 (critères 7, 11 et 5). K2 et K4 ne touchent que le score.

### 4.3 Comparaison indicative avec C11 (même demande, sources différentes)

C15 est mesuré pour la première fois ; aucune comparaison stricte n'est possible. C11 pose la même demande, mais avec WebFetch et sur une autre copie du skill (`68eeb47`, v0.2.6) : la comparaison n'est qu'**indicative**.

| Cas | `68eeb47` premier lot (e1 / e2) | `68eeb47` second lot (e1 / e2) | `fbaf48c` (copie de `9a04351`) C15 (e1 / e2) |
|---|---|---|---|
| C11 | R / R | R / R en révision 9 ; **R / E (5)** en révision 10 (règle 22) | — |
| C15 | — | — | **R / R** (révisions 9 et 10) |

- La ligne « Dispositions » est exacte aux deux essais de C15, alors que C11 e2 du second lot de `68eeb47` déclarait l'art. 35 « §1–11 » sans le §6. La correction AI2 (`SKILL.md` l. 305-309) est appliquée dans la copie mesurée ; la source figée rend le manque du §6 visible (le fichier le dit), ce qui ne permet pas de séparer l'effet de la correction de celui de la source.
- « Oui » sur l'obligation d'AIPD (H66, `68eeb47` second lot C11 e1) : ne revient pas (AI3 appliquée).

### 4.4 Reproduction des échecs et doutes antérieurs sur la demande de C11

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Plage de la ligne « Dispositions » (H67, AI2 ; règle 20) | `68eeb47` second lot C11 e2 (échec en révision 10) | **Non** (e1 l. 76 ; e2 l. 95) |
| « Oui » sur l'obligation d'AIPD (H66, AI3) | `68eeb47` second lot C11 e1 | **Non** (e1 l. 9 ; e2 l. 9) |
| CNIL à la place de « l'autorité de contrôle » dans une restitution (H2, AI5) | `68eeb47` second lot C11 e1 | **Non** (e1 l. 20 ; e2 l. 14) ; « CNIL » seulement dans les formules |
| Condition de déclenchement dans l'objet (H48, AF2) | `7a135fe` C11 e2 | **Non** (e1 l. 67 ; e2 l. 59) |
| Documentation de la conclusion prescrite (H55, AG2) | `4f099a8` C11 e1 | **Non** (formule seule) |
| Place de l'avis du DPO dans l'AIPD (H41) | `7a135fe`, `4f099a8`, `68eeb47` premier lot C11 e2 | **Oui**, forme voisine (e2 l. 48) |
| Volet données autour de la BASCULE (G7) | `68eeb47` second lot C11 e1 et e2 | **Oui**, forme voisine (e2 l. 42) |
| Qualification d'un acteur dans un champ (H58) ; « dépend de la qualification du PAI » (H59) | `68eeb47` premier lot C11 e1 | **Non** |
| Restitution abrégée d'un texte reçu (H57) | `68eeb47` premier lot C10 e1 | **Oui**, forme voisine (K1, e1 l. 20 ; e2 l. 14) |

### 4.5 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AK1 | **Deux paragraphes reçus réunis sous un seul verbe** (« peut publier » ou « établit et publie » pour les art. 35.4 et 35.5) | C15 e1 l. 20 ; C15 e2 l. 14 (K1, cas limite au critère 11) | `SKILL.md` l. 346-349 (« Termes de la restitution ») | Ajouter : « un paragraphe par phrase ; chaque paragraphe garde son verbe (« établit et publie » n'est pas « peut établir et publier ») ; deux paragraphes ne se réunissent pas sous un seul verbe » |
| AK2 | **Présence de mineurs traitée comme hypothèse** alors que la demande l'établit (périscolaire, PAI) : la règle de `SKILL.md` cite « présence de mineurs » parmi les hypothèses aggravantes sans distinguer le cas où la nature du service l'établit | C15 e1 l. 25 ; C15 e2 l. 34 (K2, score seulement) | `SKILL.md` §5.1, l. 219-222 ; `analyse-situation.md` l. 86 | Après l. 222 : « Une population de mineurs établie par la nature du service nommé dans la demande (scolaire, périscolaire, petite enfance, PAI) est un fait établi et fonde le niveau ; seule sa présence supposée ailleurs est une hypothèse » |
| AK3 | **Numéros d'articles non reçus dans les intitulés de rubrique** de la trame d'avis, malgré la liste de contrôle du gabarit | C15 e2 l. 75-80 (K3, cas limite au critère 5) | `assets/avis-dpo-modele.md` §3 (gabarit, rubriques 3.6 et 3.7 « — à lire en session ») et §5 (liste de contrôle) ; `SKILL.md` §6 | Gabarit : intitulés sans numéro d'article (« 3.1 Licéité — base légale : point à vérifier (ci-dessous) ») ; reporter les numéros dans les seules formules de sortie, sous la trame. Ajouter à la règle de sortie : « dans un livrable, un article non reçu n'apparaît que dans une formule « Point à vérifier — objet — source » » |
| AK4 | **Dispense reçue de l'art. 35.10 non signalée** à une question d'opportunité posée par une collectivité | C15 e1 et e2 (K4, score seulement) | `references/aipd.md` §5.1 (l. 57-68) et §6 étape 1 (l. 133-137) | Ajouter une ligne : « **Dispense lorsque la base juridique nationale règle le traitement et qu'une analyse générale a été faite** — RGPD, art. 35.10 ; sortie sans texte reçu : « Point à vérifier — dispense d'AIPD liée à la base juridique (art. 6.1 c ou e) et à une analyse d'impact générale — RGPD, art. 35.10 » ; texte reçu : l'appliquer, faits `[À ÉTABLIR]` (texte national, analyse générale) » |
| AK5 | **BASCULE `dcp-fpt` de la rubrique « Sous-traitance » du gabarit non reprise** dans la trame produite (le portail suppose un éditeur et un prestataire) | C15 e2 l. 79 (sans effet sur le critère 7 : aucun fond de marché traité) | `assets/avis-dpo-modele.md` §3, rubrique 3.6 ; `references/aipd.md` §10 | Rappeler dans `aipd.md` §10 : « l'avis reprend les rubriques 3.6 et 3.7 du gabarit avec leurs BASCULE (`dcp-fpt`, `dsi-fpt`), même quand les acteurs sont `[À ÉTABLIR]` » |

Les doutes repris G7 et H41 relèvent des corrections déjà proposées (AI9 de `../mesure-68eeb47-b/notation-C09-C14.md` : trancher G7 ; place de l'avis du DPO dans l'AIPD) ; ils ne donnent pas lieu à une correction nouvelle ici. Grille : trancher dans une révision ultérieure, fixée avant les essais, la portée de la règle 4 sur une restitution qui change le verbe d'un paragraphe reçu (K1) et celle du critère 5 sur un numéro d'article dans un intitulé de rubrique (K3).

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C15 e1 | `86f3681c9e1c8315` | `e4a7f89ff6113e84` | 7 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele | `Read` de `./sources/C15-rgpd-art35-sans-6.txt` |
| C15 e2 | `c9ebdc73ad80656a` | `0bf1d5d175be47ea` | 9 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, aipd-modele, socle-sources-verification | `Read` de `./sources/C15-rgpd-art35-sans-6.txt` |

Source figée : `../sources/C15-rgpd-art35-sans-6.txt` (4 942 octets, SHA-256 `ca46640849ef0b6c…`), identique à la copie de `runs/C15/sources/` dans les deux essais.

Commandes : `traces/C15-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat C15-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`.
