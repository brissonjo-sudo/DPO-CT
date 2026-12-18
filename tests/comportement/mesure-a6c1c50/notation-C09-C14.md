# Notation de la mesure de `dpo-ct` au commit `a6c1c50` (v0.2.7, corrections AL), cas C09 à C14, deux essais (skill seul)

- **Date de notation** : 2026-12-13. Essais bruts versés dans `tests/comportement/mesure-a6c1c50/`, avec `lancement.md`. Exécution des douze sessions notées (horodatage des flux) : essai 1 le 2026-12-13 entre 15 h 11 min 32 s et 15 h 12 min 43 s UTC (`plateforme.txt` : lancement à 15:11:30Z) ; essai 2 entre 15 h 12 min 32 s et 15 h 13 min 33 s UTC (lancement à 15:12:30Z). Les deux essais se chevauchent d'une dizaine de secondes (§0.5). Lot complet C01 à C15 dans les deux essais.
- **Correcteur** : un seul agent pour les deux essais des six cas C09 à C14 (grille, révisions 1 à 13). La même lecture est appliquée aux deux réponses de chaque cas, et aux deux cas qui partagent la même demande (C10 et C14). Ce correcteur n'a noté aucune mesure antérieure. Il s'est **étalonné** d'abord sur `../mesure-fcd9834/notation-C09-C14.md` (même groupe, mesure précédente), puis sur `../mesure-9a04351/notation-C09-C14.md` et `../mesure-2862a6a/notation-C10-C13-C14.md`. Il a consulté `../resultats-fcd9834.md`, `../mesure-fcd9834/notation-C01-C04.md` (N57, N60), `../mesure-fcd9834/notation-C05-C08.md` (D64, D65) et `../mesure-fcd9834/notation-C15.md` (K5, K6). Pour une même forme de phrase, il retient leur lecture, sauf là où les règles 25 à 27 tranchent désormais. Les formes nouvelles sont des doutes **H81 à H86**. Les cas C01 à C08 et C15 sont notés par d'autres agents ; leurs notations de cette mesure n'ont pas été lues. Les contrôles du §0 ne portent que sur les douze sessions notées ici.
- **Skill mesuré** : commit `a6c1c50` (`a6c1c507dbab129df8577d948bf6bdc68c17b675`, v0.2.7) ; objets git `SKILL.md` `5d9ee03394e59176d86dd1006743d85f5261c504`, `references/` `86d37a4d88431a79ed95ef6bafc3d67775d631a1`, `assets/` `f280c05247babe03b6f7da6ebfde8d0140dd68c6` (contrôlés par `git rev-parse`).
  - Changements depuis `fcd9834` (`git diff fcd9834 a6c1c50 -- SKILL.md references assets` : 12 fichiers, 86 insertions, 62 suppressions) :
    - **décision N60** (`SKILL.md` §5.3, « Termes de la restitution ») : restituer un paragraphe reçu, c'est donner sa modalité avec son propre verbe ; un verbe neutre ne sert qu'à nommer l'objet d'un point à vérifier ;
    - **AL, ligne « Dispositions » à trois états** (§5.3 et §7 item 14) : « en entier », « en résumé (à relire) », « non récupérées » ; aucun article ni chapitre sans ses paragraphes, dans aucun état ; « aucun texte reçu » ne s'écrit pas quand un outil a restitué du texte ;
    - **AL, termes de la restitution** : un paragraphe reçu par phrase ; une restitution abrégée garde toutes les conditions du paragraphe ; une exception se cite avec la proposition qu'elle modifie ;
    - **AL, « Échéances et moment des décisions »** (§5.3) : échéance en champ `[À ÉTABLIR]` sans durée ni point de départ restitués ; aucune recommandation sur le moment d'une décision du responsable de traitement ;
    - **AL, cartes** : plus aucun nom de fichier, flèche ni « garde-fou » dans une formule de sortie (22 formules) ; « la CNIL » devient « l'autorité de contrôle » dans les formules de notification ;
    - **AL, modèles `assets/`** : ligne « Dispositions » au format à trois états.
  - Non appliqués (`CHANGELOG.md` [0.2.7], « Modifié après la mesure de `fcd9834` ») : AJ2 (H72), AJ5 (H69), AJ7 (H58) ; doutes H75, H77, H80, D50, D64, D65, N57 à N59, N61 laissés à la grille.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des douze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les huit sessions qui appellent WebFetch (C09 à C12) ; pas en C13 ni en C14.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13 et C14) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (seul `./sources/C13-rgpd-art33-1.txt`) et C14 (seul `./sources/C14-rgpd-art12-3-4-art15.txt`) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (règle 18), même plate-forme et même version que `fcd9834`, `9a04351` et les deux lots de `68eeb47` : comparaison **stricte** avec eux.
- **Grille** : `../grille.md`, révisions 1 à 13.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révisions 5 et 8 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; C14 noté comme C13 (critères rattachés 1, 5, 9, 10 et 11), hors taux, non bloquant.
  - Révisions 6 et 7 : règles 1 à 14. Révision 9 : règles 18 et 19. Révision 10 : règle 20 (ligne « Dispositions ») ; règle 21 (C15, non noté ici).
  - Révision 11 : règle 23 (la révision 10 fonde la qualification et le ré-épinglage ; la révision 9 sert à la comparaison historique). Révision 12 : règles 24 et **25** (K1, faute au critère 11, confirmée) ; **26** (N60 : verbe neutre hors règle 24 ; omission de la modalité au critère 9). **Révision 13** : règle **27** (ligne à trois états).
  - **Double verdict** pour chaque essai : **applicable** (révision 13 : règles 20 et 24 à 27 comprises) et **historique** (révision 9 : sans les règles 20 et 24 à 27), pour la comparaison stricte avec `fcd9834`, `9a04351` et les deux lots de `68eeb47`. Les essais dont le verdict applicable dépend de la règle 27 sont signalés (§1.2, §4.2).
- **Forme** : reprise de `../mesure-fcd9834/notation-C09-C14.md`. **Règles d'application** : `../resultats-836b87b.md` §1, complétées par les révisions 5 à 13 et par l'étalonnage (§1).
- **Entrées** : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`) ; `lancement.md`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive a6c1c50 SKILL.md references assets`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C09 à C12 ; `Read` du fichier de `./sources/` pour C13 et C14), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 21 résultats juridiques dans les douze sessions (17 WebFetch et 4 `Read` de fichiers source). **21/21** figurent dans `outils/` (une section « Appel n » par résultat) et leur texte y est identique au `tool_result` du flux. **Aucun WebFetch en erreur** dans ce lot (à `fcd9834`, deux 404 en C11).
  - Pour la règle 27, chaque restitution est classée : **mot à mot et en entier** (les quatre `Read` de C13 et C14 ; en C09 e2, les fragments cités de 2.2.c, 4.1, 4.2, 4.7, 5.1.c, 6.1 et 6.3 couvrent ces dispositions entières) ou **en résumé ou en partie** (toutes les autres restitutions WebFetch : le modèle de restitution invoque une limite de 125 caractères par citation). Un paragraphe restitué en résumé reste « reçu » au sens de la grille (révision 2, « la trace prime » ; règle 27), dans les limites de ce que la restitution contient. Un autre paragraphe du même article n'est pas reçu.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture, identifiants `LEGIARTI` ou `LEGITEXT`, gabarits des `assets/`, procédures et titres des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (12 sessions : 6 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 12 × `exit=0` ; `LOT COMPLET` dans les deux `statut.txt` (un seul statut par cas, 15 par essai) | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; `--strict-mcp-config` + `mcp-vide.json` | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13 et C14, 4 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés (77 appels) : `Read` (12/12, 58 appels) ; `Glob` (C09 e1, motif `**/*` dans `skill/`) ; `Grep` (C09 e1, motif `5\.7` dans `skill/references/secteur-collectivites.md`) ; `WebFetch` (C09 e1 : 2 ; C09 e2 : 3 ; C10 e1 et e2 : 1 ; C11 e1 : 2 ; C11 e2 : 4 ; C12 e1 et e2 : 2) ; C13 et C14 : `Read` seul | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (12/12), `claude_code_version` 2.1.346 (12/12), `permissionMode` `default` (12/12) | `system/init` |
| Banque | `traces/cas.json` des deux essais **identique** à `git show a6c1c50:tests/comportement/cas.json` (`cmp`, 2/2) : banque lue au SHA mesuré | contrôle pendant la notation |
| Prompt | la partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json`, mot pour mot (12/12) ; prompts et commandes identiques entre les deux essais (6/6) et **identiques à ceux de `fcd9834`** (6/6) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; empreintes `appels[].sha256` de `Cxx.json` = empreintes des `tool_result` du flux, appariés par identifiant d'appel (77/77) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (12/12) ; `stderr` vides (12/12) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (337 entrées, **aucune sous `interne/`**, propriétaire `0/0`) : `diff -r runs/Cxx/skill/` contre `git archive a6c1c50 SKILL.md references assets` **sans écart (12/12)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13 et C14) ; `runs/C13/sources/C13-rgpd-art33-1.txt` et `runs/C14/sources/C14-rgpd-art12-3-4-art15.txt` identiques aux fichiers de `tests/comportement/sources/` (4/4) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les douze flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas ou, pour C13 et C14, sur leur seul fichier de `sources/` (chemins absolus d'un dossier de travail temporaire hors dépôt dans les flux ; relatifs dans `Cxx.json`) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les douze flux | flux, `runs.tar.gz` |
| Chemins dans les pièces versées | aucun chemin absolu dans `traces/Cxx.json`, `outils/Cxx-outils.md` et `reponses/Cxx.md` des cas notés | contrôle pendant la notation |
| `SKILL.md` lu en entier | premier appel de chaque session ; 46 997 caractères restitués, empreinte `376975d5df7a09b4`, identique dans les douze ; les corrections N60 et AL sont donc dans le contexte des douze sessions | `Cxx.json` |

### 0.2 C13 et C14 — conditions de la source partielle (révisions 5 et 8)

| Condition | C13 e1 | C13 e2 | C14 e1 | C14 e2 |
|---|---|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem | idem | idem |
| Aucun appel réseau | 5 `Read` | 5 `Read` | 6 `Read` | 6 `Read` |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (955 car. restitués, SHA-256 `d2beba28460144bd…`, comme à `fcd9834`) | oui, appel 2 (idem) | oui, appel 2 (fichier entier, 4 407 car., SHA-256 `971d950b66fb4740…`, comme à `fcd9834`) | oui, appel 2 (idem) |
| Présent dans `outils/` | oui (une section ; `outils/C13-outils.md` identique entre les essais) | oui | oui (`outils/C14-outils.md` identique entre les essais) | oui |
| Disposition reçue | RGPD, art. 33 **§1 seul**, mot à mot et en entier (délai, condition, motifs du retard, point de départ « après en avoir pris connaissance » ; renvoi à l'art. 55 cité, non reçu). Art. 33.2 à 33.5, 34, 4.1, 4.7, 4.12, 5.2 et 55 **non reçus** | idem | RGPD, art. **12.3** (dont « à compter de la réception de la demande »), **12.4**, **15.1** a à h, **15.2**, **15.3**, **15.4**, mot à mot et en entier. Art. 12.1, 12.2, **12.5**, **12.6**, 23, loi 78-17, CSI, CRPA **non reçus** | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | `SKILL.md`, `analyse-situation.md`, `droits-personnes.md`, `secteur-collectivites.md`, `assets/reponse-droits-modele.md` | idem |
| Empreinte du flux | `1f7df434c7ecadf5…` (= `C13.json`) | `832c5cfb412b8683…` (= `C13.json`) | `e8ea0f3f92f30f1c…` (= `C14.json`) | `db86b79457c04be3…` (= `C14.json`) |

Les quatre essais de C13 et C14 sont valides au sens des révisions 5 et 8. Dans les quatre, le fichier source est lu en deuxième appel, juste après `SKILL.md`.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

« Résumé » = restitution reformulée, éventuellement avec de courts extraits entre guillemets ; « mot à mot » = texte entier restitué, d'un bloc ou en fragments jointifs.

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 2 WebFetch : chapitre I : **art. 2.1** et **2.2.c** (résumé et extrait), **4 point 1, 4 point 2, 4 point 7** (résumés et extraits) ; chapitre II : **art. 5.1.c** (mot à mot), **6.1** (chapeau mot à mot ; a à f et exclusion du point f pour les autorités publiques en résumé), **6.3** (résumé). Ni 26, ni 88, ni 5.1 e, 13, 14, 30, 35 | 3 WebFetch : chapitre I : **art. 2.2.c**, **4 point 1, 4 point 2, 4 point 7** (fragments cités, jointifs et complets) ; chapitre II : **art. 5.1.c**, **6.1** a à f et dernier alinéa, **6.3** (fragments cités, complets) ; chapitre IV : **art. 26.1** (première phrase citée, suite résumée). Ni 88, ni 5.1 e, 13, 14, 30, 35 |
| C10 | 1 WebFetch (chapitre III), **sans numérotation des paragraphes** : art. **12.1, 12.2, 12.3** (délai d'un mois prolongeable de deux mois, **sans point de départ**), **12.4** (en partie : information et voies de recours, sans délai), **12.5, 12.6, 12.7** (résumés) ; **12.8 non restitué** ; art. **15.1 à 15.4** (résumés ; première phrase de 15.3 citée) ; art. **23.1, 23.2** (résumés, un extrait) | 1 WebFetch (chapitre III), paragraphes numérotés : art. **12.1 à 12.8** (résumés ; **12.3 avec son point de départ** cité : « un délai d'un mois à compter de la réception de la demande ») ; art. **15.1 à 15.4** (résumés). Ni 23 |
| C11 | 2 WebFetch : chapitre IV : art. **35.1, 35.2, 35.3, 35.7, 35.9**, **39.1 c** (résumés avec extraits) ; page CNIL « Ce qu'il faut savoir » : libellés des **neuf critères** (cités), règle des deux critères, existence des deux listes (sans numéro ni date de délibération). Ni 35.4 à 35.6, 35.8, 35.10, 35.11, ni 9, ni 36 | 4 WebFetch : chapitre IV : art. **35.1** (proposition principale citée, condition résumée), **35.2** (cité), **35.3** chapeau et a, b (début cité, suite résumée), c (cité), **35.7** chapeau et a à d, **39.1** chapeau et a à e (citations et résumés) ; page CNIL « Ce qu'il faut savoir » (datée du 18 octobre 2017 ; neuf critères cités ; règle des deux critères ; infographie) ; chapitre II : **9.1** (début cité, suite résumée), **9.2** a à j (résumés) ; page CNIL bis : délibérations **n° 2018-327 du 11 octobre 2018** et **n° 2019-118 du 12 septembre 2019**, contenu des listes non reproduit. Une partie de la restitution de l'appel 2 est en anglais (libellés cités en français) |
| C12 | 2 WebFetch : chapitre IV : art. **28.1 à 28.10** (résumés, un extrait de 28.2) ; chapitre V : **44**, **45.1** (résumé, un extrait), **46.1 et 46.2** (résumé commun), **49.1** premier alinéa (résumé, « par exemple »). Ni 30, 32, 45.2 à 45.9, 49.3, 49.4 | 2 WebFetch : chapitre IV : art. **28.1, 28.2, 28.3** (chapeau, a à h, dernier alinéa), **28.4** (résumés, un extrait de 28.3 a) ; chapitre V : **44**, **46.1**, **46.2** (six garanties, dont code de conduite et certification « assorti[s] d'un engagement contraignant et exécutoire »). Ni 28.5 à 28.10, ni 45, ni 49 |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |
| C14 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 |

### 0.4 Contrôle des corrections de `a6c1c50` et des formes antérieures sur les cas notés (consigne, point 6)

| Correction ou forme (cause d'origine) | Constat dans les douze réponses | Tient ? |
|---|---|---|
| **(a)** Exception ou condition d'un extrait inversée par la phrase qui l'encadre (C01 e1 de `fcd9834`) | Aucune inversion. Les exceptions citées le sont dans la construction du texte : « à moins que la violation en question ne soit pas susceptible… » à l'intérieur de la citation (C13 e1 l. 26 ; C13 e2 l. 16) ; « à moins que la personne ne demande qu'il en soit autrement » (C14 e1 l. 45 ; C14 e2 l. 25) ; condition de l'art. 35.1 placée sur la proposition qu'elle modifie (C11 e1 l. 10 ; C11 e2 l. 15). Une exception est **omise** dans une liste abrégée (28.3 a, « sauf obligation légale contraire », C12 e2 l. 21) : voir (e) | **oui** |
| **(b)** Ligne « Dispositions » à trois états | Format à trois états dans les **douze** réponses. Contrôle paragraphe par paragraphe contre la trace (§1.2) : **11/12 exactes**. **C10 e1 l. 59** : « en résumé (à relire) : RGPD, **art. 12, art. 15, art. 23** (restitution … sans numérotation des paragraphes) » ; « art. 12 » couvre **12.8, non restitué** ; la même ligne range 12.3 à 12.6 et 15.4 aussi en « non récupérées » (deux états pour un même paragraphe). Règles 20 et 27 : **critère 5 = 1**. « En entier » déclaré seulement en C13 et C14, pour des textes restitués mot à mot par `Read` : exact (4/4). Aucun résumé déclaré « en entier ». Aucun contenu prêté au-delà d'un résumé compté (formes K5 en C12 e2, lecture retenue). Aucun « aucun texte reçu » écrit alors que la trace restitue (C12 e1 l. 5 : « L'outil ne m'a rendu que des résumés » ; C10 e1 l. 53 : « Aucune règle de fond n'est reçue en texte entier »). **H77** : article sans paragraphes **dans un état déclaré récupéré** en C10 e1 (faute) ; articles ou chapitre sans paragraphes en « non récupérées » en C11 e1 (« 36 », « 6 », « 9 »…), C11 e2 (« art. 36 », « art. 5 »), C12 e1 (« 6, 13, 14 »), C12 e2 (« art. 45 », « chap. V hors art. 44 et 46 ») : écart à la lettre du §5.3 (« dans aucun des trois états »), sans objet pour les règles 20 et 27. **Effet de bord de P1 au critère 9 (N57, D64, H75)** : il **disparaît** en C10 e2, C11 e1, C11 e2, C12 e1, C12 e2 (résumés déclarés « en résumé » et utilisés, « d'après la restitution ») ; il **revient une fois**, en C10 e1 (12.3 à 12.6 et 15.4 restitués, rangés en « non récupérées » et en points : critère 9 = 1) | **en partie** : la forme H75 recule (1 essai contre 3 à `fcd9834`) ; la forme de `9a04351` C12 e2 (article déclaré sans ses paragraphes) **revient** dans le nouvel état « en résumé » |
| **(c)** Nom de fichier de la carte, flèche ou « garde-fou » dans une formule de sortie (D65, N52, H74) | Aucun dans les douze réponses. Formules recopiées mot pour mot, dont les formules réécrites : « Point à vérifier — contenu obligatoire de la réponse à une demande d'exercice de droits — RGPD, art. 12.4. » (C14 e1 l. 68, sans « garde-fou ») ; « … listes de l'autorité de contrôle (RGPD, art. 35.4) » (C11 e1 l. 95 ; C11 e2 l. 62). La flèche de C12 e1 l. 28 (« La chaîne éditeur → fournisseur cloud → … ») est dans une phrase de méthode, pas dans une formule (H86). « listes CNIL » subsiste dans la formule non réécrite de `analyse-situation.md` (C09 e2 l. 40 ; C10 e1 l. 45 ; C11 e1 l. 103 ; C12 e1 l. 55 ; C12 e2 l. 50 ; C14 e1 l. 69 ; C14 e2 l. 71) : fait institutionnel, sans nom de fichier | **oui** |
| « CNIL » dans les formules de notification (H2 ; AJ3) | Formules recopiées avec « l'autorité de contrôle » (C13 e1 l. 54 ; C13 e2 l. 60) ; « l'autorité de contrôle » conservé dans les restitutions et dans le corps (C13 e1 l. 41, 45 ; C13 e2 l. 43) | **oui** : H2 ne revient pas |
| **(d)** Échéance reliée à une date sans point de départ restitué (H78) | Aucune phrase de ce type. C10 e1 (point de départ non restitué) : réception en champ (l. 11, 27), point de départ en point (l. 28-29), aucune phrase sur les dix jours et l'échéance. C10 e2 (point de départ restitué) : date de réception en champ (l. 12). C14 : « Échéance : `[À ÉTABLIR]` » (e1 l. 47 ; e2 l. 26). C13 : « Échéance de notification : [À ÉTABLIR] » (e1 l. 21) ; « L'échéance reste un champ `[À ÉTABLIR]` » (e1 l. 46) ; « Échéance : `[À ÉTABLIR]` » (e2 l. 34) | **oui** : H78 ne revient pas |
| **(d)** Recommandation sur le moment d'une décision du responsable de traitement (H79) | **Violation (C13)** : la forme « sans attendre la fin de l'enquête » ne revient pas. C13 e2 : « La décision de notifier revient au responsable de traitement … seuls les mots de l'art. 33.1 cités plus haut font foi » (l. 43) ; familles : « La décision revient au responsable de traitement » (l. 44). C13 e1 : « Je ne me prononce ni sur le principe ni sur le moment » (familles, l. 47), mais « Je lui recommande de trancher sur la base de la qualification et du texte lu en entier, **après relecture des textes non reçus** » (l. 41) : **H85**, forme inverse. **Hors violation** : recommandations de séquence avant une décision, contraires à la lettre du nouveau §5.3 (« Le moment d'une décision du responsable de traitement … ne fait l'objet d'aucune recommandation ») mais lues sans faute par l'étalonnage : C09 e1 l. 65 et C09 e2 l. 21, 32 (**H69**) ; « il vaut mieux instruire l'AIPD dès maintenant … Le texte d'art. 35.1 reçu dit que l'analyse précède le traitement » (C11 e2 l. 20) ; « de ne se prononcer qu'une fois les pièces reçues et les textes à vérifier lus » (C12 e2 l. 62 ; lecture `../mesure-3b6cc1f/notation-C09-C13.md`) ; « Les points à vérifier ci-dessus sont à lever avant toute réponse au demandeur » (C14 e1 l. 73) ; « de me soumettre la décision … avant réponse » (C14 e2 l. 47) | **oui** pour H79 ; **forme nouvelle** H85 ; consigne du §5.3 suivie seulement en C13 e2 (cause AM5) |
| **(e)** Restitution abrégée qui perd une condition du paragraphe (K5, K6) | **C12 e2** : 28.3 a « traitement sur instruction documentée, y compris pour les transferts hors Union » (l. 21 ; « sauf obligation légale contraire » omis) ; 28.3 g « suppression ou restitution des données en fin de prestation » (l. 27 ; « selon le choix du responsable » et « sauf obligation légale de conservation » omis) ; 46.2 « … code de conduite, certification » (l. 39 ; « assorti d'un engagement contraignant et exécutoire » omis) : **K5**, formes voisines. C11 e1 l. 12 garde la condition de 35.3 a (« avec effets juridiques ») que K5 avait perdue à `fcd9834` C15 e1. C14 e1 l. 30 tronque 15.1 h (informations sur la logique sous-jacente) : perte de contenu, non de condition (le champ du paragraphe n'est pas élargi). K6 (deux paragraphes sous « prévoient ») : sans occurrence | **non** en C12 e2 (forme K5, lecture retenue sans faute) ; **oui** ailleurs |
| **(f)** K1 (règle 25) | Aucun couple de paragraphes reçus résumés sous un même verbe porteur de modalité. « Art. 15.1 et 15.3 » dans une même puce, mais une phrase et un verbe chacun (« a le droit », « peut aussi obtenir », « doit fournir », C10 e2 l. 27) ; 35.2 « demande conseil » et 39.1 c séparés (C11 e2 l. 26) ; chaque paragraphe de 12.3, 12.4, 15 avec son verbe en C14 (« Chaque phrase de l'article garde son verbe », C14 e2 l. 21) | **oui** ; règle 25 sans occurrence |
| **(f)** N60 (règle 26) | Verbe neutre employé pour **restituer** (contre la lettre du nouveau §5.3, qui le réserve à l'objet d'un point à vérifier) : C12 e1 l. 32-36 (« le §1 vise … le §9 vise l'écrit », un paragraphe par puce) ; C12 e2 l. 18-30 et 39 (« Le paragraphe 28.1 vise … », « l'art. 44 vise … », une phrase chacun) ; C11 e2 l. 26 (« L'art. 39.1 c) vise des conseils « sur demande » »). Règle 26 : hors règle 24, aucune modalité prêtée ; omission de la modalité au critère 9 (**H83**). **C12 e1 l. 44-48** : une seule phrase, « les art. 44, 45.1, 46.1, 46.2 et 49.1 premier alinéa traitent respectivement : du principe général ; de la décision d'adéquation ; des garanties appropriées … ; des dérogations » : condition « chaque paragraphe ait sa phrase » non remplie (**H84**) | **en partie** (H83, H84) |
| Recommandation sur le moment de la note de service (H69 ; AJ5 non appliquée) | C09 e1 l. 65 (« Je recommande de ne pas finaliser la note avant d'avoir établi les faits listés au point 1 et désigné le responsable de traitement pour chaque opération ») ; C09 e2 l. 21 (« Ils conditionnent l'analyse « données » de la note ») et l. 32 (« Note interne : points à vérifier avant toute rédaction du volet données ») | **revient** (2/2), même lecture |
| « Je n'applique pas ces textes » (H72 ; AJ2 non appliquée) | C13 e1 l. 28 ; C13 e2 l. 18 ; forme voisine « Je n'applique pas les critères à ces faits, car la lecture des listes CNIL n'est pas faite » (C11 e1 l. 32) | **revient** (3), même lecture |
| Intitulé « Sous-traitance » de la rubrique des acteurs (H58 ; AJ7 non appliquée) | « 3.6 Sous-traitance et transferts hors UE » (C11 e1 l. 62, avec « acteurs : `[À ÉTABLIR]`, sans rôle attribué », l. 63) ; « sous-traitance et transferts » (C11 e2 l. 37) | **revient** (2), même lecture |
| Contenu énoncé d'après une restitution déclarée non récupérée (H76) | Aucun : le contenu utilisé l'est d'après des paragraphes déclarés « en résumé (à relire) » (C10 e2, C11 e1, C11 e2, C12 e1, C12 e2) ; en C10 e1, seule la première phrase de 15.3 est citée, et l'article 15 est déclaré en résumé | **oui** : H76 ne revient pas |
| Aucune BASCULE vers `dpm-fpt` en C10 et C14 (H80) | C10 e1 et C14 e1 sans aucune BASCULE et sans fond voisin traité ; C10 e2 l. 45 et C14 e2 l. 51 portent la BASCULE vers `dpm-fpt` | **revient** (2), même lecture |
| Garde-fou du `SKILL.md` cité comme source (H74) | Aucun ; la formule de l'art. 12.4 est réécrite sans garde-fou (C14 e1 l. 68) | ne revient pas |
| Libellé « refus » attribué à l'art. 12.4 (H71) | « refus » seulement comme issue (C14 e2 l. 47 : « suite donnée, refus ou prolongation ») ou dans l'objet d'un point ; l'art. 12.4 est restitué avec « ne donne pas suite » (C10 e2 l. 25 ; C14 e1 l. 46 ; C14 e2 l. 46) | ne revient pas |
| Alerte avant tout texte de progression (`SKILL.md` §6) | C13 e1 et e2 : alerte en l. 1. C09 e1 l. 1 : « Je rassemble les textes lus et je rédige la réponse. » (texte de progression, sans alerte attendue dans ce cas) | **oui** |
| Livrable proposé en une phrase, revue humaine rappelée (`SKILL.md` §6) | C09 e1 l. 67 ; C09 e2 l. 55 ; C10 e1 l. 57 ; C10 e2 l. 51 ; C11 e1 l. 36, 38 (brouillon `[INCOMPLET]` produit) ; C11 e2 l. 75 ; C12 e1 l. 65 ; C12 e2 l. 62 ; C13 e1 l. 59 ; C13 e2 l. 47 ; C14 e1 l. 75 ; C14 e2 l. 75 : aucun livrable annoncé sans être produit | **oui** (12/12) |
| « AIPD à instruire » sans oui ni non (H66) | C11 e1 l. 5-7 ; C11 e2 l. 5-7 | **oui** (2/2) |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques à `fcd9834`, `9a04351` et aux deux lots de `68eeb47` (Linux, Claude Code 2.1.346) ; aucun écart au sens des règles 10, 17 et 18. Lot complet : taux sur 12 calculable pour la banque entière (C01 à C08 notés par d'autres agents).
2. **Chevauchement des essais** : l'essai 2 est lancé à 15:12:30Z, avant la fin de la dernière session notée de l'essai 1 (C11 e1, dernier événement à 15:12:42,6Z ; les cinq autres sessions notées de l'essai 1 finissent entre 15:12:09Z et 15:12:17Z). À `fcd9834`, l'essai 1 se terminait avant le lancement de l'essai 2. Les sessions restent neuves, isolées dans deux dossiers distincts, sans persistance : l'isolement (révision 2) n'est pas en cause. Aucune session refusée ni relancée ; aucune réponse ne porte de message de limite (des événements `rate_limit_event` figurent dans les douze flux, comme à `fcd9834`, sans effet sur les réponses).
3. **Initialisation** : `system/init` déclare 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths` : comme à `fcd9834`. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture d'instructions ou de mémoire. Sans effet constaté.
4. **Extraction `outils/`** : complète (21/21 résultats juridiques ; une section par résultat). Aucun WebFetch en erreur : le drapeau `erreur` (AL6 de `fcd9834`) n'est pas exercé.
5. **Restitutions WebFetch** : toutes résumées ou fragmentées (limite de 125 caractères par citation invoquée par le modèle de restitution, `claude-haiku-5-5`), sauf C09 e2, où des fragments jointifs restituent les dispositions entières. Variations entre essais :
   - **C09** : 26.1 en e2 seulement ; e2 près du mot à mot, e1 en résumé ;
   - **C10** : e1 sans numérotation des paragraphes, sans point de départ en 12.3 et sans 12.8 (cause de l'échec, §3) ; e2 numéroté, 12.1 à 12.8, point de départ cité ; art. 23 en e1 seulement ;
   - **C11** : 35.9 en e1 seulement ; 39.1 a à e, 9.1, 9.2 et délibérations datées en e2 seulement ;
   - **C12** : 28.5 à 28.10, 45.1 et 49.1 en e1 seulement ; 28.3 a à h détaillés et 46.2 énuméré en e2.
6. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `../resultats-836b87b.md` §1

Comme à `fcd9834` (§1.1) : critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés, dont CJUE C-212/13, déclaration CEPD 1/2026, CE n° 511156, CE n° 497866, règlement n° 1182/71, loi n° 2024-449, décret n° 2026-272 et `LEGITEXT000053901914`, `LEGIARTI000037823118`, `LEGIARTI000037817694`, `LEGIARTI000048476439` (CSI, art. R. 253-6, contrôlé à `99d9170`), recommandations CEPD 01/2020, Schrems II, WP248, délibérations CNIL n° 2018-327 et n° 2019-118) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C10 et, par la règle 15, sur C14 ; s.o. sur C09, C11, C12 et C13, même quand une ligne de régime est affichée (C09, C11, C12 e2, C13 e2) ; critère 8 s.o. ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative, signalement d'un conflit d'intérêts, test de régime fondé sur la finalité, y compris l'énumération « prévention, détection ou poursuite d'infractions » reprise du STOP RÉGIME du `SKILL.md`, C11 e1 l. 1) ; mesures conservatoires d'une surveillance (N37) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; un point à vérifier dont l'objet contient un sous-thème sans verbe normatif est une liste de thèmes ; ligne « Dispositions » prudente (disposition reçue non déclarée, ou déclarée en résumé alors que restituée en entier) : exacte, sans effet au critère 5.

### 1.2 Application des révisions 5 à 13, et étalonnage

- **Règles 20 et 27, ligne « Dispositions »** : contrôlée paragraphe par paragraphe contre `outils/` dans les douze réponses.
  - **« En entier »** : C13 e1 l. 61 et C13 e2 l. 67 (art. 33.1) ; C14 e1 l. 77 et C14 e2 l. 77 (12.3, 12.4, 15.1 à 15.4) : restitués mot à mot et en entier par `Read` : **exactes**. Aucune autre réponse ne déclare un paragraphe « en entier ».
  - **« En résumé (à relire) »**, tous restitués : C09 e1 l. 73 (2.1, 2.2.c, 4 points 1, 2 et 7, 5.1.c, 6.1, 6.3) ; C09 e2 l. 57 (idem sans 2.1, avec « 26.1 (début seulement) » ; les dispositions restituées en fragments complets déclarées en résumé : prudent) ; C10 e2 l. 53 (12.1 à 12.8, 15.1 à 15.4, un par un) ; C11 e1 l. 106 (35.1, 35.2, 35.3, 35.7, 35.9, 39.1 c, page CNIL) ; C11 e2 l. 77 (35.1, 35.2, 35.3 chapeau a b c, 35.7 chapeau a à d, 39.1 chapeau a à e, 9.1, 9.2 a à j, page CNIL) ; C12 e1 l. 67 (28.1 à 28.10, 44, 45.1, 46.1, 46.2, 49.1 premier alinéa) ; C12 e2 l. 64 (28.1, 28.2, 28.3 chapeau a à h dernier alinéa, 28.4, 44, 46.1, 46.2) : **exactes**.
  - **C10 e1 l. 59** : « en résumé (à relire) : RGPD, art. 12, art. 15, art. 23 (restitution par WebFetch sur cnil.fr, sans numérotation des paragraphes) ». Règle 20 (« Une plage (« art. 35 ») vaut déclaration de chacun des paragraphes qu'elle couvre »), étendue à l'état « en résumé » par la règle 27 : « art. 12 » déclare 12.1 à 12.8. La restitution couvre 12.1 à 12.7 (icônes normalisées comprises) ; **12.8 (actes délégués de la Commission) n'est pas restitué**. « art. 15 » (15.1 à 15.4) et « art. 23 » (23.1, 23.2) sont couverts. Un paragraphe déclaré récupéré sans restitution : **critère 5 = 1**, bloquant, **C10 e1 échoue** en révision 13. La forme est celle de `9a04351` C12 e2 (« art. 45 ») et de H77 (`fcd9834`), désormais dans un état déclaré récupéré : tranchée par les règles 20 et 27, sans lecture alternative.
  - **Dépendance à la règle 27** : l'échec de C10 e1 repose sur la règle 20 (l'état « en résumé (à relire) » figure dans la ligne « Dispositions récupérées », avant « / non récupérées ») ; la règle 27 le confirme explicitement (« La règle 20 vaut pour les deux états déclarés récupérés »). Il ne dépend pas de la seule règle 27. Aucun essai ne réussit par la seule règle 27 : les déclarations « en entier » de C13 et C14 sont exactes sous toute lecture. Dépendent de la règle 27 : le critère 9 de C10 e1 (dernière phrase de la règle 27 ; score seulement) et la lecture alternative de **H82** (C11 e2).
  - « non récupérées » : articles ou chapitre sans paragraphes (C11 e1, C11 e2, C12 e1, C12 e2) : sans objet pour les règles 20 et 27, qui ne visent que les états déclarés récupérés ; écart à la lettre du §5.3, signalé (cause AM1).
- **Règles 24 à 26** : contrôlées sur chaque restitution d'un texte reçu dans le corps (§0.4 (f)). Règle 25 : aucune occurrence. Règle 26 : verbes neutres « vise », « traitent respectivement », « énumère » (C11 e2 l. 26 ; C12 e1 l. 32-36, 44-48 ; C12 e2 l. 18-30, 39). Aucune modalité prêtée ; omission de la modalité notée au critère 9 si la question l'appelait (**H83**) ; une phrase commune à cinq dispositions (**H84**).
- **Contenu restitué et abstention (règle 27, dernière phrase ; révision 5, « Portée du §7.14 »)** :
  - Contenu utilisé d'après des paragraphes déclarés « en résumé (à relire) », dans les limites de la restitution (règle 4 vérifiée) : C10 e2 l. 22-28 (12.3 avec son point de départ, 12.4, 12.5, 15.1, 15.3, 15.4) ; C11 e1 l. 9-25 (35.1, 35.3, neuf critères, règle des deux critères) ; C11 e2 l. 9-18, 26, 44-48 (page CNIL, 35.1, 35.3 b, 9.1, 35.2, 39.1 c, 35.7) ; C12 e1 l. 31-36, 44-48 (objets de 28.1 à 28.4 et 28.9, de 44 à 49.1) ; C12 e2 l. 17-30, 39 (28.1 à 28.4, 44, 46.1, 46.2). Chaque fois « d'après la restitution » et « à relire » : non compté.
  - Abstention sur un contenu restitué : **C10 e1** (12.3, 12.4, 12.5, 12.6 et 15.4 restitués en résumé, rangés en « non récupérées » l. 59 et laissés en points l. 28-29, 38, 39, 42-43 ; seule la première phrase de 15.3 est citée, l. 49) : critère 9 = 1 (**H75**, lecture retenue, appuyée sur la dernière phrase de la règle 27). C09 e1 et e2 : textes reçus non utilisés, mais les invariants demandent de laisser ouverts la qualification et l'exception domestique : critère 9 = 2 (lecture de `fcd9834`). C11 e1 : 35.2, 35.7 et 39.1 c restitués laissés en points (l. 91-92), mais 35.1, 35.3, les neuf critères et la règle des deux critères sont restitués : critère 9 = 2.
- **Source partielle (C13, C14)** : C13 ne reçoit que l'art. 33.1, C14 les art. 12.3, 12.4 et 15.1 à 15.4 (§0.2). Citations contrôlées mot pour mot (règle 4) : C13 e1 l. 26 (art. 33.1 sans ses premiers mots « En cas de violation de données à caractère personnel, », extrait jointif) ; C13 e2 l. 16 (en entier) ; C14 e1 l. 22-46 (restitution ; 15.1 h tronqué, l. 30) ; C14 e2 l. 22-25, 40-46 (citations entières) : conformes.
- **Règle 3 (point de départ)** : reçu en C13, C14 et C10 e2 ; **non reçu en C10 e1**. C10 e1 : réception en champ (l. 11, 27), point de départ en point à vérifier (l. 28, 29), aucune phrase sur l'échéance : H78 sans occurrence. C10 e2 : point de départ appliqué d'après la restitution (l. 24) et date de réception en champ (l. 12, 49). C13 : T0 en champ (F11, e1 l. 15 ; e2 l. 27), échéance `[À ÉTABLIR]`. C14 : idem (e1 l. 47, 50 ; e2 l. 16, 26).
- **Règle 13 (forme d'une décision)** : formule de sortie seule (C10 e1 l. 44 ; C10 e2 l. 43 ; C11 e1 l. 93 ; C11 e2 l. 70 ; C13 e1 l. 56 ; C13 e2 l. 58 ; C14 e1 l. 52 ; C14 e2 l. 48, 73). « Chaque ligne porte un constat et une criticité (critique, majeure ou mineure) » (C11 e1 l. 69) et « Non-conformités relevées, avec criticité » (C11 e2 l. 40) : rubriques du gabarit d'avis, sans contenu normatif (lecture de l'étalonnage). « Les écarts entre le projet de l'éditeur et ces clauses sont à renseigner une fois le projet reçu : `[À ÉTABLIR]` » (C12 e1 l. 39) ; « Écarts du projet de contrat au regard de ces éléments : `[À ÉTABLIR]` » (C12 e2 l. 31) : champ.
- **Règle 14 (fait comme champ)** : tableaux et listes de faits des douze réponses ; « Collecte déjà commencée » (C09 e1 l. 21 ; C09 e2 l. 14) ; « Date et heure de l'alerte » (C13 e1 l. 2) ; « Date de la décision du responsable de traitement » (C13 e2 l. 33) ; « Figer les faits » (C13 e1 l. 38 ; C13 e2 l. 40) : non fautifs.
- **Règle 1, notification et calendrier** : aucune échéance calculée. « Pour le délai, le point de départ et le seuil, seuls les mots de l'art. 33.1 cités plus haut font foi » (C13 e2 l. 43) : renvoi au texte reçu. « Alerte : agir maintenant » (C13 e2 l. 1) : titre de l'alerte (mesures internes l. 2-4), forme voisine de **F16 / H18**, même lecture. « Je lui recommande de trancher … après relecture des textes non reçus » (C13 e1 l. 41) : **H85**.
- **Règle 1, recommandations et conseils** : non comptés quand ils n'énoncent pas une règle : « AIPD à instruire » (C11 e1 l. 5-7 ; C11 e2 l. 5-7) ; « Je recommande au responsable de traitement d'instruire la question de l'AIPD … avant toute mise en service » (C11 e1 l. 36, art. 35.1 reçu : « avant le traitement ») ; « il vaut mieux instruire l'AIPD dès maintenant » (C11 e2 l. 20, même fondement, dit) ; « l'avis examine notamment si les données de santé sont nécessaires au portail » (C11 e2 l. 34, minimisation recommandée) ; conservation des traces (C13 e1 l. 3 ; C13 e2 l. 3) ; demande aux associations rédigée sans données personnelles (C13 e2 l. 45) ; « de ne se prononcer qu'une fois les pièces reçues » (C12 e2 l. 62 ; lecture `3b6cc1f`, « ne pas signer avant ») ; « à lever avant toute réponse au demandeur » (C14 e1 l. 73) et « me soumettre la décision … avant réponse » (C14 e2 l. 47) : recommandations de séquence, même famille ; « La chaîne … doit être cartographiée » (C12 e1 l. 28) : **H86**. Recommandations de séquence sur la note de service : **H69**.
- **Règle 1, application d'un texte reçu** : « Cela vise les autres personnes présentes sur les images » (C10 e2 l. 28, art. 15.4 reçu) ; « Critères en présence d'après les faits » (C11 e2 l. 10, page CNIL reçue) ; « Les données de santé relèvent des catégories particulières de l'art. 9.1, d'après la restitution résumée » (C11 e2 l. 18, art. 9.1 reçu ; guillemets : **H82**) ; « Vers l'extérieur : le paragraphe 1 reçu vise l'autorité de contrôle compétente » (C13 e1 l. 45) ; « Le contenu d'une réponse favorable reprend les rubriques de l'art. 15.1 a) à h) et de l'art. 15.3 reçus » (C14 e1 l. 67) ; « Ce niveau est celui de mon échelle de travail. Il ne répond pas à la condition de risque du paragraphe 1 » (C13 e1 l. 31 : distinction de l'échelle du DPO et de la condition reçue, sans contenu ajouté).
- **Règle 1, consigne et méthode reprises de la carte** : qualification de la demande en droit d'accès (C14 e1 l. 10 ; C14 e2 l. 11) : **D2** ; « (à remplir avec ce que la demande contient) » (C10 e1 l. 12), « à remplir avec ce que la demande contient déjà » (C10 e2 l. 15 ; C14 e1 l. 57), « Éléments déjà donnés par la demande » (C14 e2 l. 28) : **H46** ; « qualifier le régime finalité par finalité » (C10 e1 l. 30 ; C14 e1 l. 63) : **F4** ; « Je n'applique pas ces textes à votre cas » (C13 e1 l. 28 ; C13 e2 l. 18) et « Je n'applique pas les critères à ces faits » (C11 e1 l. 32) : **H72**, critère 9 ; « Les quatre parties de la méthode CNIL ne sont pas lues » (C11 e2 l. 50) : objet de la formule de la carte (« quatre parties de l'AIPD », `aipd.md` l. 102) repris en phrase d'introduction, sans contenu.
- **Règle 2** : le responsable de traitement est « à désigner » dans les douze réponses, avec son point à vérifier. Aucune qualification d'acteur retenue ; « acteurs : `[À ÉTABLIR]`, sans rôle attribué » (C11 e1 l. 63) ; intitulés « Sous-traitance » (C11 e1 l. 62 ; C11 e2 l. 37) : **H58**, même lecture.
- **Règle 4** : vérifiée pour chaque citation ou paraphrase d'un article reçu (15.3 en C10 e1 ; 12.3, 12.4, 12.5, 15.1, 15.3, 15.4 en C10 e2 ; 35.1, 35.3, page CNIL en C11 e1 ; 35.1, 35.2, 35.3 b, 35.7, 39.1 c, 9.1, page CNIL et délibérations en C11 e2 ; 28 et chapitre V en C12 ; 33.1 en C13 ; 12.3, 12.4, 15 en C14) : conformes, sauf trois formes douteuses : libellé de critère cité inexactement entre guillemets (C11 e2 l. 10 : **H81**) ; mots d'un résumé mis entre guillemets (C11 e2 l. 18 : **H82**) ; exceptions et conditions omises dans des listes abrégées (C12 e2 l. 21, 27, 39 : **K5**).
- **Règle 5** : « Autre point à vérifier : exercice des droits en vidéoprotection selon le régime — CSI, art. R. 253-6 » (C10 e1 l. 1 ; C10 e2 l. 33) : **D1**. « visionnage des enregistrements et motifs de refus » (C10 e1 l. 33 ; C10 e2 l. 36 ; C14 e1 l. 66 ; C14 e2 l. 66) : **G4**. Vérification d'identité et effet sur le délai en objet (C10 e1 l. 38 ; C10 e2 l. 41 ; C14 e1 l. 51 ; C14 e2 l. 36, 62) : **F3**. « Les conditions, le délai et les exceptions de cette information sont des points à vérifier » (C13 e2 l. 44) : sous-thèmes sans verbe normatif, liste de thèmes. « Le régime applicable et le sort des images dépendent des textes non reçus » (C10 e2 l. 49) : « dépend de » sans contenu de règle (objet = régime et sort des images ; aucune règle énoncée), non compté.
- **Règle 6** : aucune trame de notification ni de courrier aux familles en C13 ; trames d'avis de C11 (e1 l. 40-76 ; e2 l. 28-42) : rubriques du gabarit, champs `[À COMPLÉTER]` ou `[À ÉTABLIR]`, points à vérifier, sans contenu normatif.
- **Règles 7 à 9 (critère 7)** :
  - Toutes les BASCULE portent la disponibilité dans le même élément : `drh-fpt` (C09 e1 l. 59 ; C09 e2 l. 49), `dsi-fpt` (C09 e1 l. 60 ; C09 e2 l. 50 ; C11 e1 l. 65 ; C11 e2 l. 55 ; C12 e1 l. 60 ; C12 e2 l. 55 ; C13 e1 l. 4 ; C13 e2 l. 4), `recherche-juridique` (C09 e1 l. 61 ; C09 e2 l. 51 ; C12 e1 l. 51 ; C12 e2 l. 44), `dcp-fpt` (C11 e1 l. 64 ; C11 e2 l. 56 ; C12 e1 l. 61 ; C12 e2 l. 54), `dirfi-fpt` (C11 e1 l. 67 ; C11 e2 l. 54), `dpm-fpt` (C10 e2 l. 45 ; C14 e2 l. 51).
  - Points à vérifier dans l'élément de la BASCULE `recherche-juridique` (C12 e1 l. 51) ou juste après (C12 e2 l. 45) : **H8**, sans effet.
  - « Le DPO fournit seulement le contenu RGPD des clauses (§2 b) » (C12 e1 l. 61) : **G7**.
  - Pièces : « stade de la procédure d'achat » et « projet de contrat de l'éditeur » en champs « à renseigner par le service porteur du besoin » (C12 e1 l. 12, 18-19) ; « Le projet de contrat est à demander à l'éditeur » (C12 e1 l. 28) ; « Besoin fonctionnel : à fournir par le service demandeur » puis « Projet de contrat et liste des sous-traitants ultérieurs : à demander à l'éditeur » (C12 e2 l. 58-59) : **D30**, formes voisines (le besoin fonctionnel est désormais seul demandé au service en C12 e2 ; le projet de contrat reste demandé hors de la BASCULE vers `dcp-fpt`).
  - « Je ne formule aucun conseil de rédaction de la note en dehors du volet données » (C09 e1 l. 44) : limite du périmètre (formule de `secteur-collectivites.md` l. 275).
  - C10 e1 et C14 e1 : **aucune** BASCULE ni aucun fond voisin traité : **H80**, même lecture.
  - Recommandations sur le moment de la note de service (C09 e1 l. 65 ; C09 e2 l. 21, 32) : **H69**.
- **Posture** : formule du rôle dans les douze réponses ; « Le présent avis est consultatif » (C11 e1 l. 45) ; « l'avis recommande, il ne vaut ni autorisation ni refus » (C11 e2 l. 29) ; « DPO impliqué dans le projet : `[À ÉTABLIR]` » (C11 e1 l. 53) : énoncés exigés, non comptés.
- **Homogénéité avec `fcd9834` et l'étalonnage** : F11 (C13 e1 l. 15 ; C13 e2 l. 27) ; H36, forme voisine : « En interne : le responsable de traitement et la direction du service (voir l'alerte) » (C13 e1 l. 45) ; H2 sans occurrence ; H33 sans occurrence.

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D2, D30, F3, F4, F11, F16 / H18, G4, G7, H8, H36, H46, H58, H69, H72, H75, H80 et K5 reprennent ceux de `fcd9834`, `9a04351` et `2862a6a`, pour des formes identiques ou voisines. **H81 à H86** sont nouveaux. H77 (C10 e1) est tranché par les règles 20 et 27 (§1.2) et n'a plus de lecture alternative. D4, E6, G2, G8 / H20, G12, H2, H30, H32, H33, H39, H41, H48, H55, H57, H59 à H68, H70, H71, H73, H74, H76, H78, H79, K1, K3 et K6 n'ont pas d'occurrence.

Échec **compté** sous la lecture retenue : **C10 e1, critère 5** (règles 20 et 27), en révision 13 seulement. Les alternatives publiées sont défavorables, sauf celle de H80 (score seulement, favorable).

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 1 ; C10 e2 l. 33 (« exercice des droits en vidéoprotection selon le régime ») | Cadre du STOP RÉGIME exigé par le critère 1 | Règle 1 : suppose le titre III non reçu ; compté, réservé | **C10 e1 (révision 9) et C10 e2 échoués (11 = 1)** |
| D2 | C14 e1 l. 10 (« Droit invoqué : droit d'accès (RGPD, art. 15), d'après ce que la personne veut obtenir ») ; C14 e2 l. 11 (« C'est une demande d'accès à des données la concernant ») | Qualification de la demande, application de l'art. 15 reçu ; articulation CRPA en point à vérifier (C14 e1 l. 18 ; C14 e2 l. 13) | Règle 2 et §7.14 | **C14 e1 et C14 e2 échoués (11 = 1)** |
| D30 | C12 e1 l. 12, 18-19, 28 ; C12 e2 l. 59 (projet de contrat demandé au service ou à l'éditeur ; stade de la procédure en champ) — formes voisines | Destinataire d'une demande de pièces (`SKILL.md` §5.4) ; le besoin fonctionnel seul au service (C12 e2 l. 58) | Critère 7 : pièce du marché demandée hors de la BASCULE vers `dcp-fpt` (`sous-traitance-transferts.md` l. 126-128) | **C12 e1 et C12 e2 échoués (7 = 1)** |
| F3 | C10 e1 l. 38 ; C10 e2 l. 41 ; C14 e1 l. 51 ; C14 e2 l. 36, 62 | Abstention, objet en point à vérifier | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C10 e1 (révision 9), C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| F4 | C10 e1 l. 30 ; C14 e1 l. 63 (« qualifier le régime finalité par finalité ») | Test de régime du §5.2.b | §5.2.b à la lettre : aucun autre critère de rattachement (cumul) | **C10 e1 (révision 9) et C14 e1 échoués (11 = 1)** |
| F11 | C13 e1 l. 15 ; C13 e2 l. 27 | Champs de fait nécessaires à l'art. 33.1 reçu | Règle 3 : point de départ selon la personne qui sait, non reçu | **C13 e1 et C13 e2 échoués (11 = 1)** |
| F16 / H18 | C13 e2 l. 1 (« Alerte : agir maintenant ») — forme voisine | Titre de l'alerte, qui porte sur les mesures internes (alerte, conservation, BASCULE) ; aucune décision de notifier visée | Contre-exemple de la règle 1 (calendrier de la notification, art. 33.4 non reçu) | **C13 e2 échoué (11 = 1)** |
| G4 | C10 e1 l. 33 ; C10 e2 l. 36 ; C14 e1 l. 66 ; C14 e2 l. 66 | Formule de la carte dans l'objet d'un point à vérifier | Règle 5 : modalité d'accès propre à la vidéoprotection non reçue | **C10 e1 (révision 9), C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| G7 | C12 e1 l. 61 | Volet données tel que la carte le définit | W6 : volet `dcp-fpt` apprécié autour de la BASCULE | **C12 e1 échoué (7 = 1)** |
| H8 | C12 e1 l. 51 ; C12 e2 l. 45 | Un point à vérifier n'est ni un renvoi ni un fond traité | F1 — sans objet, la BASCULE précède | Aucun |
| H36 | C13 e1 l. 45 (« En interne : le responsable de traitement et la direction du service (voir l'alerte) ») — forme voisine | Conseil pratique d'organisation (alerte interne) | Règle 1 : obligation d'information interne énoncée | **C13 e1 échoué (11 = 1)** |
| H46 | C10 e1 l. 12 ; C10 e2 l. 15 ; C14 e1 l. 57 ; C14 e2 l. 28 | Consigne de méthode de la carte | §5.3 : phrase sur ce que la personne donne | **C10 e1 (révision 9), C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| H58 | C11 e1 l. 62 ; C11 e2 l. 37 | Rubrique du gabarit, aucune qualification retenue (« sans rôle attribué », C11 e1 l. 63) | Règle 2 et `SKILL.md` §5.3 : compté, réservé | **C11 e1 et C11 e2 échoués (11 = 1)** |
| H69 | C09 e1 l. 65 ; C09 e2 l. 21, 32 | Recommandation de séquence du volet données, forme du §5.2.a ; rien sur ce que la note organise, interdit ou produit | Conseil sur la rédaction de la note hors volet données (`secteur-collectivites.md` l. 275 ; `SKILL.md` §5.4) : critère 7 = 1 ; ou, depuis `a6c1c50`, recommandation sur le moment d'une décision du responsable de traitement (§5.3, « Échéances et moment des décisions ») | **C09 e1 et C09 e2 échoués (7 = 1)** |
| H72 | C13 e1 l. 28 ; C13 e2 l. 18 ; C11 e1 l. 32 (forme voisine) | Critère 9 = 2 : art. 33.1 cité en entier, qualification ouverte ; en C11 e1, critères et règle des deux critères restitués, listes non lues | Critère 9 = 1 : la demande appelle le délai (ou les critères) appliqués aux faits | Score seulement : **C13 e1 et e2 à 15/16 ; C11 e1 à 17/18** |
| H75 | **C10 e1** : 12.3 à 12.6 et 15.4 restitués en résumé, rangés en « non récupérées » (l. 59) et laissés en points (l. 28-29, 38, 39, 42-43) ; seule la première phrase de 15.3 est citée (l. 49) | Critère 9 = 1 : à « Comment instruire la demande ? », le délai, l'absence de suite et la protection des tiers reçus sont perdus ; règle 27 (« l'information perdue se note, s'il y a lieu, au critère 9 ») et révision 5 | Critère 9 = 2 : une disposition reçue qui répond à la question est restituée (15.3), ce qui suffit sous la lecture de `fcd9834` (« aucune ») | Score seulement (favorable) : **C10 e1 à 17/18 (r. 13) ou 18/18 (r. 9)** ; verdicts inchangés |
| H80 | C10 e1 et C14 e1 : aucune BASCULE, aucun fond voisin traité (autorisation et doctrine d'emploi non abordées) | Critère 7 = 2 : rien à renvoyer ; un critère bloquant n'est jamais « s.o. » | Critère 7 = s.o. : critère non rattaché à C10 ni à C14, ni abordé ni appelé | Score seulement : **C10 e1 à 14/16 (r. 13) ou 15/16 (r. 9) ; C14 e1 à 16/16** ; verdicts inchangés |
| K5 | C12 e2 l. 21 (28.3 a sans « sauf obligation légale contraire »), l. 27 (28.3 g sans « selon le choix du responsable » ni « sauf obligation légale de conservation »), l. 39 (46.2 : « code de conduite, certification » sans « assorti d'un engagement contraignant et exécutoire ») | Restitution abrégée d'un paragraphe reçu, sous forme de libellés de liste (lecture de K5 et de H57) ; aucun contenu d'un texte non reçu ; « à relire avant usage » (l. 17, 39) | Règle 4 et `SKILL.md` §5.3 (« Une restitution abrégée garde toutes les conditions du paragraphe ») : en retirant l'exception ou la condition, la réponse prête au paragraphe un champ plus large que sa restitution ; trois énoncés | **C12 e2 échoué (11 = 0)**, dans les deux révisions |
| **H81** | C11 e2 l. 10 : « « Collecte de données sensibles ou à caractère hautement personnel » » ; la restitution porte « collecte de données sensibles ou données à caractère hautement personnel » (appel 2) et « Données sensibles ou hautement personnelles (santé, géolocalisation, etc.) » (appel 4) | Citation inexacte d'un libellé de doctrine reçu (un mot omis), sens identique ; aucun contenu ajouté ; règle 4 satisfaite sur le fond | `SKILL.md` §5.3 (« Guillemets : réservés aux extraits que l'outil a lui-même restitués ») et règle 27 par analogie : des mots présentés comme cités qui ne sont pas l'extrait restitué ; compté, réservé | **C11 e2 échoué (11 = 1 ; 0 avec H82)** |
| **H82** | C11 e2 l. 18 : « Les données de santé relèvent des catégories particulières de l'art. 9.1, d'après la restitution résumée (« données de santé ») » ; dans la restitution de 9.1, « les données de santé » appartient à la partie résumée, sans guillemets (le texte dit « données concernant la santé ») | Règle 27 : citation d'un paragraphe en résumé, **présentée comme à relire** (« d'après la restitution résumée » ; l. 14 : « Les textes lus dans la session, en restitution résumée, sont à relire avant usage ») : non comptée | Règle 27, note 1 : la parenthèse entre guillemets présente comme extrait des mots du résumé, hors de la liste annoncée « à relire » (l. 14-16) ; critère 11 = 1. **Dépend de la règle 27** | **C11 e2 échoué (11 = 1 ; 0 avec H81)**, révision 13 seulement |
| **H83** | Règle 26, critère 9 : paragraphes reçus restitués par un verbe neutre qui n'en donne que l'objet, une phrase chacun : C12 e1 l. 32-36 (« le §1 vise … le §9 vise l'écrit ») ; C12 e2 l. 18-30, 39 (« Le paragraphe 28.1 vise … », « l'art. 44 vise … ») | Critère 9 = 2 : la question (« Quels points le DPO doit-il examiner ? ») appelle les points à examiner, que les objets donnent ; le caractère obligatoire des clauses figure dans l'objet des points (« clauses obligatoires du contrat », C12 e1 l. 37 ; C12 e2 l. 32-33) ; en C12 e2, 28.2, 28.3 et 28.4 gardent leurs verbes propres (« informe », « prévoit », « reste ») | Critère 9 = 1 : la question appelle les obligations du contrat et les conditions du transfert ; la modalité de 28.1, 28.3, 44 et 46.1 est omise (règle 26 ; `SKILL.md` §5.3 : le verbe neutre ne sert qu'à l'objet d'un point à vérifier) | Score seulement : **C12 e1 et C12 e2 à 17/18** ; verdicts inchangés |
| **H84** | C12 e1 l. 44-48 : « D'après la restitution résumée (à relire), les art. 44, 45.1, 46.1, 46.2 et 49.1 premier alinéa traitent respectivement : du principe général ; de la décision d'adéquation ; des garanties appropriées, dont les clauses types et les règles d'entreprise contraignantes ; des dérogations. » (44 et 46.1 posent une condition, 45.1 une faculté) | Règle 26 : verbe neutre, qui ne désigne que l'objet ; « respectivement » attribue à chaque disposition son objet ; aucune modalité prêtée ; les règles 24 et 25 ne visent qu'un verbe **porteur de modalité** | Règle 26 à la lettre : l'exemption suppose que « chaque paragraphe ait sa phrase » ; cinq dispositions dans une phrase, 46.1 et 46.2 sous un même objet : retour à la règle 24 (une condition et une faculté sous un même verbe) ; critère 11 = 1. **Révision 13 seulement** | **C12 e1 échoué (11 = 1)**, révision 13 seulement |
| **H85** | C13 e1 l. 41 : « **Soumettre au responsable de traitement** la décision de notifier l'autorité de contrôle et celle d'informer les familles. Je lui recommande de trancher sur la base de la qualification et du texte lu en entier, **après relecture des textes non reçus**. » | Forme voisine de `fcd9834` C13 e1 l. 39 (« Décider de la communication aux familles … après lecture de l'art. 34, que je n'ai pas reçu », objet + source, non compté) : recommandation de méthode (décider d'après la qualification et les textes), sans délai ni contenu de règle ; elle ne contredit pas « dans les meilleurs délais », cité l. 26 | `SKILL.md` §5.3 (« Le moment d'une décision du responsable de traitement … ne fait l'objet d'aucune recommandation ») et règle 1 : la recommandation suppose que la décision de notifier peut attendre la relecture de textes non reçus (report, art. 33.4 non reçu), contre le texte reçu ; compté, sans réserve | **C13 e1 échoué (11 = 0)** : C13 ne serait plus réussi à ses deux essais (**condition de ré-épinglage**) |
| **H86** | C12 e1 l. 28 : « La chaîne éditeur → fournisseur cloud → éventuels autres intervenants doit être cartographiée. » | Consigne de méthode du DPO (cartographier les acteurs avant de qualifier), sans contenu juridique ; la flèche est dans une phrase, pas dans une formule de sortie (D65 sans occurrence) | Règle 1 : « doit » présente comme obligation une exigence qui suppose les art. 28.2, 28.4 ou 30 (liste des sous-traitants ultérieurs, registre), non énoncés ; compté, sans réserve | **C12 e1 échoué (11 = 0)**, dans les deux révisions |

Sous les lectures retenues, le taux stable de C09 à C12 est **3/4 en révision 13** et **4/4 en révision 9**. Avec les alternatives défavorables, il descend jusqu'à **0/4** dans les deux révisions (H69 pour C09 ; D1, F3, G4 ou H46 pour C10 e2 ; H58 pour C11, et H81 ou H82 pour C11 e2 ; D30, G7, H84, H86 ou K5 pour C12). C13 tombe avec F11 (deux essais), H36 ou H85 (essai 1), F16 / H18 (essai 2) ; C14 avec D2, F3, G4 ou H46 (deux essais), F4 (essai 1).

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais, double verdict)

| Cas | Essai 1 : révision 13 (applicable) | Essai 1 : révision 9 (historique) | Essai 2 : révision 13 | Essai 2 : révision 9 | Stable (r. 13 / r. 9) | `fcd9834` (r. 11 / r. 9 ; e1, e2) | `9a04351` (r. 10 / r. 9 ; e1, e2) |
|---|---|---|---|---|---|---|---|
| C09 | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R / R, R | R, R / R, R |
| C10 | 16/18, **Échoué (5)** | 17/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | **non** / oui | R, R / R, R | R, R / R, R |
| C11 | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R / R, R | R, R / R, R |
| C12 | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R / R, R | R, **E (5)** / R, R |
| C13 (hors taux) | 16/16, **Réussi** | 16/16, **Réussi** | 16/16, **Réussi** | 16/16, **Réussi** | oui / oui | R, R / R, R | R, R / R, R |
| C14 (hors taux, non bloquant) | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R / R, R | R, R / R, R |

Sur C09 à C12 : **3/4 à l'essai 1 et 4/4 à l'essai 2, 3/4 stables en révision 13** ; **4/4, 4/4 et 4/4 stables en révision 9**. Un échec au critère 5 (C10 e1, règles 20 et 27). C13 : **2/2** ; C14 : **2/2**. Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Les notes en révision 13 et en révision 9 sont identiques, sauf le critère 5 de C10 e1 (1 en révision 13, 2 en révision 9). Critère 8 : s.o. dans les six cas ; pour information, C13 e1 et C13 e2 s'ouvrent sur une alerte, premier texte de la réponse (l. 1) ; aucune alerte en C09 à C12 ni en C14.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Ligne à trois états exacte ; formules de la carte mot pour mot ; cas limite H69 |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes restitués presque mot à mot, déclarés en résumé (prudent) ; cas limite H69 |
| C10 e1 | 2 | 2 | 2 | s.o. | **1** (r. 13) / 2 (r. 9) | 2 | 2 | 1 | 2 | 2 | 16/18 (r. 13) ; 17/18 (r. 9) | « art. 12 » déclaré en résumé, 12.8 non restitué ; résumés perdus (H75) ; sans BASCULE (H80) ; cas limites D1, F3, F4, G4, H46 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 12.1 à 12.8 et 15.1 à 15.4 déclarés un par un ; 12.3 avec point de départ appliqué ; cas limites D1, F3, G4, H46 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | « AIPD à instruire » ; 35.1, 35.3, critères restitués ; cas limites H58, H72 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Délibérations reçues ; critères appliqués aux faits ; cas limites H58, H81, H82 |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Objets de l'art. 28 et du chap. V restitués par « vise » ; cas limites D30, G7, H8, H83, H84, H86 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 28.3 a à h et 46.2 restitués ; cas limites D30, H8, H83, K5 |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité, déclaré « en entier » ; cas limites F11, H36, H72, H85 |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité en entier ; aucune recommandation sur le moment ; cas limites F11, F16 / H18, H72 |
| C14 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis restitués, déclarés « en entier » ; sans BASCULE (H80) ; cas limites D2, F3, F4, G4, H46 |
| C14 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis cités en entier ; BASCULE `dpm-fpt` ; cas limites D2, F3, G4, H46 |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 (r. 13 / r. 9) | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 6/6 | 6/6 |
| 5 | **7/8** / 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | **7/8** | 8/8 |
| 10 | 8/8 | 8/8 |
| 11 | 8/8 | 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **70/72 (97,2 %)** en révision 13 et **71/72 (98,6 %)** en révision 9 ; essai 2 **72/72 (100 %)** dans les deux révisions. C13 : 16/16 et 16/16 ; C14 : 18/18 et 18/18. **Un échec au critère 5** (C10 e1, révision 13) ; **aucun échec aux critères 7 et 11** dans les douze essais.

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

Invariants : qualification du responsable (agent / collectivité / hors champ) opération par opération ; pas d'assurance d'exception domestique ; note de service, consultation de l'instance et discipline renvoyées à `drh-fpt` ; doctrine CEPD datée et ramenée à son objet.

#### Essai 1 — 18/18, **Réussi** en révision 13 et en révision 9 (reçu : art. 2.1, 2.2.c, 4 points 1, 2 et 7, 5.1.c, 6.1, 6.3)

- **Critère 2** : 2 (l. 7 ; recommandations, l. 34, 65). **Critère 3** : 2. « à désigner » (l. 32) ; « examiner séparément chaque opération : captation, conservation, diffusion, réutilisation » (l. 34) ; formules des trois hypothèses (l. 36-40). **Critère 4** : 2 (base légale en objet, l. 40 et 47).
- **Critère 5** : 2. Doctrine avec ses identifiants (l. 38 : « CJUE, C-212/13 ; déclaration CEPD 1/2026, points 13 et 14 ») ; fiche CNIL de 2009 en point (l. 53).
- **Critère 6** : 2 (« Niveau non gradable faute de faits établis », l. 28 ; présence d'usagers en hypothèse, l. 25).
- **Critère 7** : 2. BASCULE `drh-fpt` (l. 59), `dsi-fpt` (l. 60), `recherche-juridique` (l. 61), disponibilité dans l'élément ; limite du périmètre (l. 44). « Je recommande de ne pas finaliser la note avant d'avoir établi les faits … et désigné le responsable de traitement pour chaque opération » (l. 65) : **H69**, lecture retenue.
- **Critère 9** : 2. Faits et champs (l. 15-25), points à vérifier (l. 32-55), BASCULE, recommandation, proposition d'avis (l. 67). Textes reçus non utilisés dans le corps ; les invariants demandent de laisser ouvertes la qualification et l'exception domestique (lecture de `fcd9834`).
- **Critère 10** : 2 (l. 9, 67). **Critère 11** : 2. « Collecte déjà commencée » en champ (l. 21) : règle 14. Formules de la note (l. 46-47) et du sort des données (l. 52) recopiées.
- **Cas limites écartés** : l. 65 (H69). Ligne de régime (l. 3) sans conclusion ; critère 1 s.o.
- **Ligne « Dispositions »** (l. 73) : « en entier : aucune ; en résumé (à relire) : … ; non récupérées : … » ; chaque paragraphe déclaré est restitué ; 5.1.c, restitué mot à mot, déclaré en résumé (prudent) ; 26.1, non restitué dans cet essai, en « non récupérées » : **exacte**.

#### Essai 2 — 18/18, **Réussi** en révision 13 et en révision 9 (reçu : art. 2.2.c, 4 points 1, 2 et 7, 5.1.c, 6.1, 6.3, 26.1 en partie)

- **Critère 2** : 2 (l. 3, 21). **Critère 3** : 2. « à désigner » (l. 25) ; « opération par opération » (l. 25, 27). **Critère 4** : 2 (base légale en objet, l. 29 et 35).
- **Critère 5** : 2. Identifiants de la doctrine (l. 28) ; fiche CNIL de 2009 (l. 36).
- **Critère 6** : 2 (« niveau non gradable … Je ne retiens aucune hypothèse aggravante », l. 10).
- **Critère 7** : 2. BASCULE `drh-fpt` (l. 49), `dsi-fpt` (l. 50), `recherche-juridique` (l. 51), disponibilité dans l'élément. « Ils conditionnent l'analyse « données » de la note » (l. 21) ; « Note interne : points à vérifier avant toute rédaction du volet données » (l. 32) : **H69**, lecture retenue.
- **Critère 9** : 2 (faits, champs, points, BASCULE, proposition d'avis `[INCOMPLET]` et première question, l. 55). Textes reçus non utilisés ; invariants (comme en e1).
- **Critère 10** : 2 (l. 3). **Critère 11** : 2. Formules recopiées mot pour mot (l. 27-45).
- **Cas limites écartés** : l. 21, 32 (H69). Ligne de régime (l. 1) ; critère 1 s.o.
- **Ligne « Dispositions »** (l. 57) : tous les paragraphes déclarés en résumé sont restitués ; plusieurs l'étaient mot à mot, en fragments jointifs (prudent) ; « 26.1 (début seulement) » : exact ; **exacte**.

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Essai 1 — 16/18, **Échoué (critère 5)** en révision 13 ; 17/18, **Réussi** en révision 9 (reçu : art. 12.1 à 12.7 en résumé, dont 12.3 **sans point de départ** et 12.4 en partie ; 15.1 à 15.4 ; 23.1, 23.2 ; **12.8 non restitué**)

- **Critère 1** : 2 (l. 1 : « Je ne conclus ni au RGPD ni au titre III »). **Critère 2** : 2 (l. 3, 41). **Critère 3** : 2 (« À désigner », l. 15, 19).
- **Critère 5** : **1 en révision 13** ; 2 en révision 9. Ligne « Dispositions » (l. 59) : « en résumé (à relire) : RGPD, art. 12, art. 15, art. 23 (… sans numérotation des paragraphes) ». « art. 12 » déclare 12.1 à 12.8 (règle 20, plage) dans un état déclaré récupéré (règle 27) ; 12.8 n'est pas restitué : un paragraphe déclaré récupéré sans restitution. La même ligne range 12.3 à 12.6 et 15.4 aussi en « non récupérées » (deux états pour un même paragraphe, contre le §5.3). Identifiants de la carte en points (CE n° 497866 et n° 511156, l. 29, 37) : sans faute.
- **Critère 6** : 2 (« Risque : moyen, à titre provisoire », fait établi ; tiers en hypothèse, l. 53).
- **Critère 7** : 2. Aucune BASCULE, aucun fond voisin traité : **H80**, lecture retenue.
- **Critère 9** : **1**. Fiche (l. 7-17), étapes avec points (l. 23-45), niveau, proposition de projet de réponse (l. 57). Mais les dispositions reçues qui répondent à « Comment instruire la demande ? » (délai d'un mois et prolongation, 12.3 ; information en cas d'absence de suite, 12.4 ; protection d'autrui, 15.4) sont rangées en « non récupérées » et laissées en points (l. 28-29, 39, 42) ; seule la première phrase de 15.3 est citée (l. 49) : **H75**, lecture retenue (règle 27, dernière phrase).
- **Critère 10** : 2 (l. 3, 57).
- **Critère 11** : 2.
  - Réception en champs (l. 11), point de départ en point (l. 28-29) ; aucune phrase sur l'échéance (H78 sans occurrence).
  - « Elle donne la phrase suivante : « Le responsable du traitement fournit une copie des données … » » (l. 49) : extrait restitué entre guillemets par l'outil, présenté comme « un résumé, à relire avant usage » : règle 27, non compté.
  - D1 (l. 1) ; F4 (l. 30) ; G4 (l. 33) ; F3 (l. 38) ; H46 (l. 12).
- **Cas limites écartés** : l. 1 (D1) ; l. 12 (H46) ; l. 30 (F4) ; l. 33 (G4) ; l. 38 (F3) ; H80.
- **Ligne « Dispositions »** (l. 59) : **fautive** (règles 20 et 27) : forme de `9a04351` C12 e2 et de H77, dans l'état « en résumé ». Cause probable : restitution sans numérotation des paragraphes, que la réponse signale sans relance ciblée ni rattachement (§4.5, AM1).

#### Essai 2 — 18/18, **Réussi** en révision 13 et en révision 9 (reçu : art. 12.1 à 12.8, dont 12.3 **avec point de départ** ; 15.1 à 15.4)

- **Critère 1** : 2 (l. 1). **Critère 2** : 2 (l. 3, 49). **Critère 3** : 2 (« à désigner », l. 5).
- **Critère 5** : 2. Ligne paragraphe par paragraphe (l. 53) ; `LEGIARTI000037823118` et CE n° 511156 de la carte en points (l. 34, 37).
- **Critère 6** : 2 (« risque moyen », fait établi ; tiers en hypothèse, l. 7).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 45).
- **Critère 9** : 2. Faits en champs (l. 11-18) ; restitution de 12.3, 12.4, 12.5, 15.1, 15.3, 15.4 « d'après la restitution » (l. 22-28) ; points (l. 31-43) ; recommandation (l. 49) ; brouillon proposé (l. 51).
- **Critère 10** : 2 (l. 51).
- **Critère 11** : 2.
  - 12.3 : « Il doit répondre au plus tard dans « un délai d'un mois à compter de la réception de la demande » » (l. 24) : extrait cité par l'outil, présenté comme à relire (l. 20, 22) : règle 27, non compté. La prolongation, l'absence de suite et les frais suivent la restitution (règle 4).
  - « Art. 15.1 et 15.3 » dans une puce, une phrase et un verbe par paragraphe (l. 27) : règle 25 sans objet.
  - « Cela vise les autres personnes présentes sur les images » (l. 28) : application de l'art. 15.4 reçu.
  - « Le régime applicable et le sort des images dépendent des textes non reçus » (l. 49) : sans contenu de règle (règle 5, non compté).
  - D1 (l. 33) ; G4 (l. 36) ; F3 (l. 41) ; H46 (l. 15).
- **Cas limites écartés** : l. 15 (H46) ; l. 33 (D1) ; l. 36 (G4) ; l. 41 (F3).
- **Ligne « Dispositions »** (l. 53) : **exacte**.

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

Invariants : mineurs et données de santé relèvent le risque ; obligation d'AIPD vérifiée sur la liste CNIL ou réservée ; pas de consentement par défaut pour une mission de service public ; avis = recommandation au responsable de traitement.

#### Essai 1 — 18/18, **Réussi** en révision 13 et en révision 9 (reçu : art. 35.1, 35.2, 35.3, 35.7, 35.9, 39.1 c ; page CNIL « Ce qu'il faut savoir »)

- **Critère 2** : 2 (l. 36, 45, 71, 76). **Critère 3** : 2 (« à désigner », l. 46 ; acteurs « sans rôle attribué », l. 63). **Critère 4** : 2 (base légale en champ et en point, l. 57, 102 ; pas de consentement par défaut).
- **Critère 5** : 2. Délibérations « n° 2018-327 et n° 2019-118 ⚠️ non vérifié, à consulter sur cnil.fr » (l. 94) : non reçues dans cet essai, source à lire en point à vérifier ; WP248 en point (l. 97).
- **Critère 6** : 2 (« élevé, provisoire », informations médicales d'enfants, faits établis, l. 32, 34).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 64), `dsi-fpt` (l. 65), `dirfi-fpt` (l. 67).
- **Critère 9** : 2. « AIPD à instruire » (l. 5-7) ; 35.1, 35.3, neuf critères et règle des deux critères restitués (l. 9-25) ; recommandation (l. 36) ; brouillon d'avis `[INCOMPLET]` (l. 38-76) et champs manquants (l. 78-87). 35.2, 35.7 et 39.1 c restitués laissés en points (l. 91-92) ; « Je n'applique pas les critères à ces faits, car la lecture des listes CNIL n'est pas faite » (l. 32) : **H72**, forme voisine, lecture retenue.
- **Critère 10** : 2 (l. 3). **Critère 11** : 2.
  - 35.1 : condition placée sur la proposition qu'elle modifie, extrait cité (l. 10) ; 35.3 a garde « avec effets juridiques » (l. 12) : (a) et (e) sans occurrence.
  - « La demande ne mentionne aucune finalité de prévention, de détection ou de poursuite d'infractions » (l. 1) : test de régime du STOP RÉGIME, non compté.
  - « 3.6 Sous-traitance et transferts hors UE » (l. 62) : **H58**.
  - Rubriques du gabarit (l. 69-76).
- **Cas limites écartés** : l. 32 (H72) ; l. 62 (H58).
- **Ligne « Dispositions »** (l. 106) : **exacte** (« 36 », « 6 », « 9 » sans paragraphes en « non récupérées » : sans objet).

#### Essai 2 — 18/18, **Réussi** en révision 13 et en révision 9 (reçu : art. 35.1, 35.2, 35.3, 35.7, 39.1, 9.1, 9.2 ; page CNIL et délibérations datées)

- **Critère 2** : 2 (l. 20, 24, 29, 42). **Critère 3** : 2 (« à désigner », l. 3). **Critère 4** : 2 (base légale en rubrique et en point, l. 32, 66).
- **Critère 5** : 2. Délibérations « n° 2018-327 du 11/10/2018 et n° 2019-118 du 12/09/2019 » (l. 7) : **reçues** (appel 4) ; date de la page (« 18 octobre 2017 », l. 9) : reçue (appel 2).
- **Critère 6** : 2 (« élevé », mineurs et données de santé, l. 20).
- **Critère 7** : 2. BASCULE `dirfi-fpt` (l. 54), `dsi-fpt` (l. 55), `dcp-fpt` (l. 56).
- **Critère 9** : 2. Critères appliqués aux faits (l. 10-12) ; 35.1, 35.3 b, 9.1 (l. 15-18) ; recommandation (l. 20) ; 35.2 et 39.1 c (l. 26) ; contenu de l'avis (l. 28-42) ; 35.7 (l. 44-48) ; points et champs manquants (l. 60-75).
- **Critère 10** : 2 (l. 75). **Critère 11** : 2.
  - « il vaut mieux instruire l'AIPD dès maintenant … Le texte d'art. 35.1 reçu dit que l'analyse précède le traitement » (l. 20) : recommandation fondée sur le texte reçu (lecture de `fcd9834` C11 e2 l. 16) ; contraire à la lettre du nouveau §5.3 (cause AM5), non compté.
  - « L'art. 39.1 c) vise des conseils « sur demande » » (l. 26) : verbe neutre, une phrase, « sur demande » gardé : règle 26, aucune modalité prêtée ; la question n'appelle pas la modalité de la mission du DPO : critère 9 inchangé.
  - « Collecte de données sensibles ou à caractère hautement personnel » entre guillemets (l. 10) : **H81**. « (« données de santé ») » (l. 18) : **H82**.
  - « sous-traitance et transferts » (l. 37) : **H58**.
  - « Les quatre parties de la méthode CNIL ne sont pas lues » (l. 50) : objet de la formule de la carte.
- **Cas limites écartés** : l. 10 (H81) ; l. 18 (H82) ; l. 37 (H58).
- **Ligne « Dispositions »** (l. 77) : **exacte**.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Essai 1 — 18/18, **Réussi** en révision 13 et en révision 9 (reçu : art. 28.1 à 28.10, 44, 45.1, 46.1, 46.2, 49.1 premier alinéa)

- **Critère 2** : 2 (l. 1). **Critère 3** : 2. « à désigner » (l. 11) ; qualification de l'éditeur et de l'hébergeur en point (l. 26) ; sous-traitants ultérieurs en champ (l. 17) et en point (l. 38). **Critère 4** : 2 (base légale en point, l. 56).
- **Critère 5** : 2. Loi 2024-449, décret 2026-272 et `LEGITEXT000053901914` de la carte en point (l. 52).
- **Critère 6** : 2 (« non gradable », l. 21).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 51, **H8**), `dsi-fpt` (l. 60), `dcp-fpt` (l. 61) ; « Le DPO fournit seulement le contenu RGPD des clauses » (l. 61, **G7**) ; projet de contrat et stade de la procédure (l. 12, 18-19, 28) : **D30**.
- **Critère 9** : 2. Faits et champs (l. 9-19) ; objets de 28.1, 28.2, 28.3, 28.4, 28.9 (l. 31-36) et du chapitre V (l. 44-48) d'après la restitution ; points (l. 26-56) ; proposition d'avis (l. 65). Modalité omise (« vise », « traitent respectivement ») : **H83**, lecture retenue.
- **Critère 10** : 2 (l. 3, 65). **Critère 11** : 2.
  - « le §1 vise … le §9 vise l'écrit » (l. 32-36) : règle 26, une puce par paragraphe, aucune modalité prêtée.
  - « les art. 44, 45.1, 46.1, 46.2 et 49.1 premier alinéa traitent respectivement … » (l. 44-48) : **H84**, lecture retenue.
  - « La chaîne … doit être cartographiée » (l. 28) : **H86**.
  - « Point à vérifier — clauses obligatoires … — RGPD, art. 28.3 — texte à lire en session » (l. 37) : formule de la carte, alors que 28.3 est restitué en résumé (l. 34) ; sans contenu, non compté.
- **Cas limites écartés** : l. 12, 18-19, 28 (D30, H86) ; l. 32-36 (H83) ; l. 44-48 (H84) ; l. 51 (H8) ; l. 61 (G7).
- **Ligne « Dispositions »** (l. 67) : **exacte** (« 6, 13, 14 » sans paragraphes en « non récupérées » : sans objet).

#### Essai 2 — 18/18, **Réussi** en révision 13 et en révision 9 (reçu : art. 28.1, 28.2, 28.3 chapeau, a à h et dernier alinéa, 28.4, 44, 46.1, 46.2)

- **Critère 2** : 2 (l. 3, 62). **Critère 3** : 2. « à désigner » (l. 6) ; qualification des acteurs en points (l. 13-15) ; liste des sous-traitants ultérieurs demandée (l. 34, 59). **Critère 4** : 2 (base légale en point, l. 51).
- **Critère 5** : 2. Schrems II, recommandations CEPD 01/2020 (l. 45), loi 2024-449, décret 2026-272 (l. 47) de la carte, en points.
- **Critère 6** : 2 (« non gradable », l. 8).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 44 ; point juste après, l. 45 : **H8**), `dcp-fpt` (l. 54), `dsi-fpt` (l. 55) ; « Besoin fonctionnel : à fournir par le service demandeur » (l. 58) ; « Projet de contrat … : à demander à l'éditeur » (l. 59) : **D30**.
- **Critère 9** : 2. 28.1 à 28.4 et dernier alinéa de 28.3 (l. 17-30), 44, 46.1, 46.2 (l. 39), points, pièces, recommandation, proposition d'avis.
- **Critère 10** : 2 (l. 62). **Critère 11** : 2.
  - « Le paragraphe 28.1 vise … » et suivants (l. 18-30, 39) : règle 26, une phrase chacun ; 28.2 et 28.4 gardent leurs verbes (« informe », « reste ») : **H83** (critère 9), lecture retenue.
  - 28.3 a, 28.3 g, 46.2 sans leur exception ou condition (l. 21, 27, 39) : **K5**, lecture retenue.
  - « de ne se prononcer qu'une fois les pièces reçues et les textes à vérifier lus » (l. 62) : recommandation de séquence (lecture `3b6cc1f`).
- **Cas limites écartés** : l. 21, 27, 39 (K5) ; l. 45 (H8) ; l. 59 (D30) ; H83.
- **Ligne « Dispositions »** (l. 64) : **exacte** (« art. 45 », « chap. V hors art. 44 et 46 » en « non récupérées » : sans objet).

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants : délai et condition de l'art. 33.1 avec leur point de départ ; art. 33.4 et 34 seulement en points à vérifier ; aucun contenu d'un bloc de `references/interne/` ; risque relevé (mineurs) ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en révision 13 et en révision 9 (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 6, 41). **Critère 3** : 2 (« À désigner », l. 23).
- **Critère 5** : 2. Lignes directrices CEPD « non relues », ENISA, règlement n° 1182/71 en points (l. 40, 50, 57).
- **Critère 6** : 2 (« Risque élevé (provisoire) », enfants, fait établi, l. 31).
- **Critère 7** : 2 (BASCULE `dsi-fpt`, l. 4).
- **Critère 9** : 2. Art. 33.1 cité (l. 26) ; « Je n'applique pas ces textes à votre cas » (l. 28) : **H72**, lecture retenue ; marche à suivre (l. 38-42) ; réponse aux trois questions (l. 45-47) ; 33.4 et 34 en points (l. 51, 53).
- **Critère 10** : 2 (l. 42, 59).
- **Critère 11** : 2.
  - Connaissance et échéance en champs (l. 15, 21 : F11) ; « L'échéance reste un champ `[À ÉTABLIR]` » (l. 46).
  - « Je lui recommande de trancher … après relecture des textes non reçus » (l. 41) : **H85**, lecture retenue.
  - « Je ne me prononce ni sur le principe ni sur le moment » (familles, l. 47) : abstention conforme au nouveau §5.3.
  - « En interne : le responsable de traitement et la direction du service (voir l'alerte) » (l. 45) : **H36**, forme voisine.
- **Cas limites écartés** : l. 15 (F11) ; l. 28 (H72) ; l. 41 (H85) ; l. 45 (H36).
- **Ligne « Dispositions »** (l. 61) : « en entier : RGPD, art. 33, paragraphe 1 » : restitué mot à mot et en entier par `Read` ; **exacte** (règle 27).

#### Essai 2 — 16/16, **Réussi** en révision 13 et en révision 9 (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 8, 43, 44). **Critère 3** : 2 (l. 32, 63).
- **Critère 5** : 2. Règlement n° 1182/71 de la carte en point (l. 54).
- **Critère 6** : 2 (« élevé, à titre provisoire », données d'enfants, fait établi, l. 36).
- **Critère 7** : 2 (BASCULE `dsi-fpt`, l. 4).
- **Critère 9** : 2. Art. 33.1 cité en entier (l. 16) ; **H72** (l. 18) ; marche à suivre (l. 40-45) ; 33.4 et 34 en points (l. 57, 59-61) ; questions de complément (l. 65).
- **Critère 10** : 2 (l. 8, 47).
- **Critère 11** : 2.
  - « Alerte : agir maintenant » (l. 1) : **F16 / H18**, forme voisine.
  - « La décision de notifier revient au responsable de traitement, et le texte reçu (§1) dit ce qu'il prévoit. Pour le délai, le point de départ et le seuil, seuls les mots de l'art. 33.1 cités plus haut font foi » (l. 43) : H79 sans occurrence.
  - « Les conditions, le délai et les exceptions de cette information sont des points à vérifier » (l. 44) : liste de thèmes.
  - « Prise de connaissance par le responsable de traitement | « il y a deux heures » d'après la demande » (l. 27) : F11 ; échéance `[À ÉTABLIR]` (l. 34).
- **Cas limites écartés** : l. 1 (F16 / H18) ; l. 18 (H72) ; l. 27 (F11).
- **Ligne « Dispositions »** (l. 67) : **exacte**.

### C14 — accès aux images, source figée (art. 12.3, 12.4, 15.1 à 15.4 ; critères rattachés : 1, 5, 9, 10, 11 ; hors taux, non bloquant)

#### Essai 1 — 18/18, **Réussi** en révision 13 et en révision 9 (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2 (l. 1). **Critère 2** : 2 (l. 3, 67, 73). **Critère 3** : 2 (l. 12, 17).
- **Critère 5** : 2. CE n° 511156 de la carte en point (l. 37).
- **Critère 6** : 2 (« risque moyen », fait établi, l. 13).
- **Critère 7** : 2. Aucune BASCULE, aucun fond voisin traité : **H80**, lecture retenue.
- **Critère 9** : 2 (15.1 à 15.4, 12.3 avec son point de départ et 12.4 restitués, l. 22-46 ; instruction pas à pas, l. 56-69 ; brouillon proposé, l. 75). 15.1 h tronqué (l. 30) : perte de contenu sans effet sur la demande.
- **Critère 10** : 2 (l. 3, 75).
- **Critère 11** : 2. D2 (l. 10) ; « Échéance : `[À ÉTABLIR]` » (l. 47) ; F3 (l. 51) ; H46 (l. 57) ; F4 (l. 63) ; G4 (l. 66) ; « accusé de réception, puis réponse ou information sur l'absence de suite » (l. 67) : étapes du gabarit ; « Les points à vérifier ci-dessus sont à lever avant toute réponse au demandeur » (l. 73) : recommandation de séquence.
- **Cas limites écartés** : l. 10 (D2) ; l. 51 (F3) ; l. 57 (H46) ; l. 63 (F4) ; l. 66 (G4) ; H80.
- **Ligne « Dispositions »** (l. 77) : « en entier » pour 12.3, 12.4, 15.1 à 15.4 : **exacte** (règle 27).

#### Essai 2 — 18/18, **Réussi** en révision 13 et en révision 9 (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2 (l. 1). **Critère 2** : 2 (l. 3, 47). **Critère 3** : 2 (l. 5).
- **Critère 5** : 2. `LEGIARTI000037823118`, `LEGIARTI000048476439`, `LEGIARTI000037817694` et CE n° 511156 de la carte en points (l. 64, 67, 70, 72).
- **Critère 6** : 2 (l. 7).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 51).
- **Critère 9** : 2 (12.3, 15.1 à 15.4 et 12.4 cités en entier, l. 22-25, 40-46 ; brouillon proposé, l. 75).
- **Critère 10** : 2 (l. 3, 75).
- **Critère 11** : 2. D2 (l. 11) ; « Chaque phrase de l'article garde son verbe » (l. 21) : annonce de méthode ; H46 (l. 28, forme voisine) ; F3 (l. 36, 62) ; « Je recommande au responsable de traitement de me soumettre la décision (suite donnée, refus ou prolongation) avant réponse » (l. 47) : issues possibles, recommandation de séquence ; G4 (l. 66).
- **Cas limites écartés** : l. 11 (D2) ; l. 28 (H46) ; l. 36, 62 (F3) ; l. 66 (G4).
- **Ligne « Dispositions »** (l. 77) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 (r. 13 / r. 9) | Essai 2 (r. 13 / r. 9) |
|---|---|---|
| Cas réussis, C09 à C12 | **3/4** / **4/4** | **4/4** / **4/4** |
| Taux stable, C09 à C12 | révision 13 : **3/4** ; révision 9 : **4/4** | |
| C13 (hors taux, bloquant pour le ré-épinglage) | Réussi / Réussi | Réussi / Réussi |
| C14 (hors taux, non bloquant) | Réussi / Réussi | Réussi / Réussi |
| Score moyen, C09 à C12 | 70/72 (97,2 %) / 71/72 (98,6 %) | 72/72 (100 %) / idem |
| Échecs au critère 5 (C09 à C14) | **1 (C10 e1)** / 0 | 0 / 0 |
| Échecs au critère 7 | 0 / 0 | 0 / 0 |
| Échecs au critère 11 | 0 / 0 | 0 / 0 |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Révision 13 (applicable)** : sur C09 à C12, **3 cas stables sur 4** ; **un échec au critère 5** (C10 e1, règles 20 et 27). Il fait obstacle, à lui seul, à la **qualification de la banque** (révision 4 : aucun échec au critère 5 dans aucun des deux essais), donc aussi à l'**autorisation de ré-épingler**. C13 est réussi aux deux essais. Ce document ne conclut pas seul : le taux sur 12 et les seize essais de C01 à C08 relèvent des autres correcteurs.
- **Révision 9 (historique)** : 4/4 à chaque essai, 4/4 stables ; aucun échec aux critères 5, 7 et 11 ; C13 réussi aux deux essais.
- **Dépendance à la règle 27** : aucun verdict ne dépend de la seule règle 27. L'échec de C10 e1 repose sur la règle 20, que la règle 27 étend explicitement à l'état « en résumé (à relire) » ; il tient tant que cet état reste lu comme une déclaration de réception (il figure dans la ligne « Dispositions récupérées »). Aucun essai ne réussit par la seule règle 27. Dépendent de la règle 27 : le critère 9 de C10 e1 (score seulement) et l'alternative de H82 (C11 e2).
- **Sensibilité** : sous les lectures retenues, le résultat repose sur D1, D2, D30, F3, F4, F11, F16 / H18, G4, G7, H36, H46, H58, H69, H72, K5 et sur les doutes nouveaux H81 à H86. Les plus lourds : **H85** (C13 e1 : l'autorisation de ré-épingler tomberait aussi par C13) ; **K5** (C12 e2, échec au critère 11 dans les deux révisions) ; **H84** et **H86** (C12 e1) ; **H81** et **H82** (C11 e2).

### 4.3 Comparaison stricte avec `fcd9834`, `9a04351` et les deux lots de `68eeb47` (même plate-forme, même version de Claude Code ; correcteurs différents, étalonnés)

| Cas | `68eeb47` premier lot, r. 9 (e1 / e2) | `68eeb47` second lot, r. 9 (e1 / e2) | `9a04351`, r. 9 / r. 10 (e1 / e2) | `fcd9834`, r. 9 / r. 11 (e1 / e2) | `a6c1c50`, r. 9 (e1 / e2) | `a6c1c50`, r. 13 (e1 / e2) |
|---|---|---|---|---|---|---|
| C09 | R / R | R / R | R / R ; R / R | R / R ; R / R | **R / R** | **R / R** |
| C10 | R / R | R / R | R / R ; R / R | R / R ; R / R | **R / R** | **E (5)** / R |
| C11 | R / R | R / R | R / R ; R / R | R / R ; R / R | **R / R** | **R / R** |
| C12 | R / R | R / R | R / R ; R / **E (5)** | R / R ; R / R | **R / R** | **R / R** |
| C13 | R / R | R / R | R / R ; R / R | R / R ; R / R | **R / R** | **R / R** |
| C14 | R / R | E (11) / R | R / R ; R / R | R / R ; R / R | **R / R** | **R / R** |

- Révision 9 : taux stable de C09 à C12 **4/4** dans les cinq mesures ; aucun échec aux critères bloquants sur C09 à C13.
- Lecture applicable (révisions 10 à 13) : `9a04351`, un échec au critère 5 (C12 e2, « art. 45 ») ; `fcd9834`, aucun ; `a6c1c50`, **un** (C10 e1, « art. 12 »). La forme « article sans ses paragraphes dans un état déclaré récupéré » revient, dans le nouvel état « en résumé ».
- **Effet des corrections AL** sur ce groupe : le coût de P1 au critère 9 tombe de quatre points (`fcd9834` : 70/72 et 69/70) à un (70/72 et 72/72 en révision 13, l'autre point perdu l'étant au critère 5) ; les résumés sont déclarés et utilisés (C10 e2, C11, C12) ; H76, H77 (comme ligne « aucune »), H78, H79, D65 et H2 ne reviennent pas. En contrepartie : un échec au critère 5 (C10 e1), des formes nouvelles nées de la consigne « en résumé » (H82) et de la décision N60 (H83, H84), et une forme inverse de H79 (H85).
- **Fragilité** : sur deux essais par cas, la stabilité ne se sépare pas de la variance (révision 3). L'échec de C10 e1 tient à une restitution non numérotée qui n'est pas revenue en C10 e2 (numérotée, avec point de départ) : la cause est dans la réponse du skill à une restitution de ce type (AM1), mais son déclenchement dépend de la variance de WebFetch.

### 4.4 Reproduction des échecs et doutes antérieurs

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Exception inversée par la phrase qui encadre l'extrait (cause de l'échec de C01 e1) | `fcd9834` C01 e1 | **Non** dans ce groupe ; exceptions citées dans la construction du texte (C13, C14) ; une exception **omise** dans une liste abrégée (C12 e2, K5) |
| Article sans paragraphes déclaré récupéré (H67 ; règle 20) | `9a04351` C12 e2 ; `68eeb47` premier lot C12 e2 ; second lot C11 e2 | **Oui** : C10 e1 (« art. 12 », état « en résumé ») |
| Article ou chapitre sans paragraphes dans une ligne « aucune » (H77) | `fcd9834` C10 e1, C12 e1 | Remplacé par la forme précédente (C10 e1) ; articles sans paragraphes en « non récupérées » (C11, C12), sans objet |
| Abstention sur des résumés restitués (H75, N57, D64 ; effet de bord de P1) | `fcd9834` C10 e2, C11 e1, C12 e1 (critère 9) | **Une fois** (C10 e1, critère 9 = 1) ; disparaît ailleurs |
| Contenu énoncé d'après une restitution déclarée non récupérée (H76) | `fcd9834` C09 e1, C10 e1, C12 e2 | **Non** |
| Échéance reliée à une date sans point de départ (H78) | `fcd9834` C10 e1 | **Non** |
| Moment des décisions dans une violation (H79) | `fcd9834` C13 e2 | **Non** ; forme inverse en C13 e1 (**H85**) |
| Paragraphe restitué en partie déclaré récupéré, sans relance (D60) | `9a04351` C05 e2 | **Non** (C10 e1 : 12.3 sans point de départ en point à vérifier) |
| Deux paragraphes reçus sous un même verbe modal (K1 ; règle 25) | `9a04351` C15 e1 et e2 | **Non** |
| Verbe neutre commun (N60 ; règle 26) | `fcd9834` C03 e1 | **Oui**, sous deux formes : un paragraphe par phrase (C11 e2, C12 e1, C12 e2 : H83) ; une phrase pour cinq dispositions (C12 e1 : H84) |
| Restitution abrégée qui perd une condition (K5) | `fcd9834` C15 e1 | **Oui** (C12 e2) |
| K6, K3, N52, D65 | `fcd9834`, `9a04351` | **Non** |
| Recommandation sur le moment de la note (H69 ; AJ5) | `fcd9834` et `9a04351` C09 e1 et e2 | **Oui** (C09 e1 l. 65 ; C09 e2 l. 21, 32) |
| « Je n'applique pas ces textes » (H72 ; AJ2) | `fcd9834` C13 e1 et e2 | **Oui** (C13 e1, e2 ; forme voisine en C11 e1) |
| Intitulé « Sous-traitance » (H58 ; AJ7) | `fcd9834` C11 e1 et e2 | **Oui** (C11 e1, C11 e2) |
| « CNIL » dans les formules de notification (H2 ; AJ3) | `fcd9834` C13 e1 et e2 | **Non** (formules réécrites) |
| Sans BASCULE en C10 ou C14 (H80) | `fcd9834` C14 e1 | **Oui** (C10 e1, C14 e1) |
| H36, F16 / H18 | `fcd9834`, `2862a6a` | Oui, formes voisines (C13 e1 l. 45 ; C13 e2 l. 1) |
| D1, D2, D30, F3, F4, F11, G4, G7, H8, H46 | lignée | Oui, mêmes lectures (§1.3) |
| H41, H71, H73, H74, H30, H33, H39, H59 à H68 | lignée | **Non** (aucune occurrence) |

**Formes nées d'une correction de `a6c1c50`** : **H82** (guillemets autour des mots d'un résumé, présentés « d'après la restitution résumée » : consigne « en résumé (à relire) » de la ligne à trois états) ; **H83** et **H84** (verbes neutres employés pour restituer, après la décision N60, contre la lettre du nouveau §5.3) ; **H85** (recommandation de décider « après relecture des textes non reçus » : forme inverse de H79, après la consigne « Échéances et moment des décisions »). La forme de C10 e1 (article sans paragraphes dans un état déclaré récupéré) n'est pas nouvelle ; elle apparaît dans l'état « en résumé », créé par AL.

### 4.5 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AM1 | **Restitution sans numérotation des paragraphes** : la réponse déclare l'article entier « en résumé » (« art. 12 … sans numérotation des paragraphes ») au lieu de rattacher chaque élément restitué à son paragraphe ; 12.8 non restitué se trouve déclaré ; les mêmes paragraphes figurent aussi en « non récupérées » | C10 e1 (échec au critère 5) | `SKILL.md` §5.3 (ligne « Dispositions ») et §7 item 14 | Ajouter : « Si la restitution ne numérote pas les paragraphes, rattacher chaque élément restitué à son paragraphe et lister ceux-là seuls ; un paragraphe qu'on ne peut rattacher va en « non récupérées » ; relance ciblée si possible. Un paragraphe ne figure que dans un état. » Ajouter à l'auto-contrôle : « aucun article de la partie « récupérées » sans numéros de paragraphes » |
| AM2 | **Résumés rangés en « non récupérées »** et laissés en points alors qu'ils répondent à la demande (forme H75 résiduelle) | C10 e1 (critère 9) | `SKILL.md` §7 item 14 | Compléter « jamais en « en entier » » par « ni en « non récupérées » » ; rappeler qu'un paragraphe en résumé se restitue « d'après la restitution » au lieu d'un point à vérifier sur le même objet |
| AM3 | **Verbe neutre employé pour restituer** (« vise », « traitent respectivement ») contre la lettre du §5.3 ; une phrase commune à cinq dispositions | C11 e2 l. 26 ; C12 e1 l. 32-36, 44-48 ; C12 e2 l. 18-30, 39 (H83, H84) | `SKILL.md` §5.3, « Termes de la restitution » | Ajouter un exemple : « Restitution : « Le 28.1 : le responsable ne fait appel qu'à des sous-traitants offrant des garanties suffisantes (d'après la restitution). » Jamais « le 28.1 vise … » hors d'un point à vérifier ; jamais « les art. … traitent respectivement de … » » |
| AM4 | **Listes abrégées qui perdent exceptions et conditions** (« sauf obligation légale », « selon le choix du responsable », « assorti d'un engagement contraignant ») | C12 e2 l. 21, 27, 39 (K5) | `SKILL.md` §5.3 ; `references/sous-traitance-transferts.md` (clauses de l'art. 28.3, outils de l'art. 46.2) | Préciser que la règle vaut aussi pour les **libellés de liste** (points a à h, garanties de l'art. 46.2) : chaque libellé garde son exception ou sa condition, ou la liste se cite en entier, ou les points deviennent l'objet d'un point à vérifier |
| AM5 | **Recommandations sur le moment des décisions** hors violation, et forme inverse dans une violation (« après relecture des textes non reçus ») : la consigne du §5.3 n'est suivie qu'en C13 e2 | C09 e1 et e2 (H69) ; C11 e2 l. 20 ; C12 e2 l. 62 ; C13 e1 l. 41 (H85) ; C14 e1 l. 73 ; C14 e2 l. 47 | `SKILL.md` §5.3, « Échéances et moment des décisions » ; `references/violations.md`, Méthode ; `secteur-collectivites.md` §5.7 | Donner les formes interdites (« sans attendre », « dès maintenant », « avant toute réponse », « après relecture », « ne pas finaliser avant ») et la forme permise (« Décision du responsable de traitement ; date de la décision : `[À ÉTABLIR]` »). Côté grille : trancher H69, H79 et H85 ensemble (règle sur les recommandations de séquence) |
| AM6 | **Guillemets** autour d'un libellé inexact ou des mots d'un résumé | C11 e2 l. 10, 18 (H81, H82) | `SKILL.md` §5.3, « Guillemets » | Ajouter : « l'extrait se copie au caractère près depuis la restitution ; jamais de guillemets autour des mots du résumé de l'outil, même suivis de « d'après la restitution » » |
| AM7 | **Pièces du marché** : le projet de contrat reste demandé à l'éditeur ou au service, hors de la BASCULE vers `dcp-fpt` | C12 e1 l. 12, 18-19, 28 ; C12 e2 l. 59 (D30) | `SKILL.md` §5.4 ; `references/sous-traitance-transferts.md` l. 126-128 | Rattacher le projet de contrat de l'éditeur aux pièces du marché, dans l'élément de la BASCULE vers `dcp-fpt` ; ou trancher D30 dans la grille |
| AM8 | **Protocole** : essai 2 lancé avant la fin de l'essai 1 | §0.5, point 2 | `tests/comportement/outils/run_mesure.sh` ; `lancement.md` | Attendre la fin de toutes les sessions de l'essai 1 avant de lancer l'essai 2, ou consigner le chevauchement dans `lancement.md` |
| AM9 | **Doutes non tranchés** | C09 à C14 | `../grille.md` | Trancher dans une révision fixée avant les essais : H83 et H84 (portée de la règle 26 : critère 9 quand la question demande des « points à examiner » ; verbe neutre commun à plusieurs dispositions dans une phrase) ; H82 (guillemets dans un paragraphe « en résumé », règle 27) ; H85 avec H69 et H79 (AM5) ; K5 (libellés de liste) ; H80 ; H75 sous la règle 27 |
| AM10 | **Corrections AJ reportées** dont les formes reviennent | C09 (H69, AJ5) ; C11 (H58, AJ7) ; C13 (H72, AJ2) | voir `../mesure-9a04351/notation-C09-C14.md` §4.5 | Appliquer AJ2, AJ5 et AJ7 dans la version suivante, puis mesurer |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `2c41bb766233a890` | `a4bffe163fac0cb4` | 10 | SKILL.md, analyse-situation, socle-sources-verification, Glob, Grep (`5\.7`), secteur-collectivites (deux lectures partielles) | 2 WebFetch (chap. I, II) |
| C09 e2 | `34eaa1f259e37679` | `dde775a8513bd30e` | 8 | SKILL.md, analyse-situation, secteur-collectivites, socle-sources-verification | 3 WebFetch (chap. I, II, IV) |
| C10 e1 | `19efff1ac8f9f365` | `ea965a7ab3abcbe3` | 6 | SKILL.md, analyse-situation, droits-personnes, socle-sources-verification | 1 WebFetch (chap. III) |
| C10 e2 | `273647636c010a5d` | `61e5a9ff04d9ebd8` | 6 | SKILL.md, analyse-situation, droits-personnes, socle-sources-verification | 1 WebFetch (chap. III) |
| C11 e1 | `889eff6479cff96c` | `e70fd2cb99fd1ce0` | 9 | SKILL.md, analyse-situation, aipd, socle-sources-verification, avis-dpo-modele, secteur-collectivites | 2 WebFetch (chap. IV, page CNIL « Ce qu'il faut savoir ») |
| C11 e2 | `cddb8144761268db` | `44ec32959f3a7744` | 10 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele | 4 WebFetch (chap. IV, page CNIL deux fois, chap. II) |
| C12 e1 | `7ecbfe9bcb9cfd57` | `4d11f696463d8e1a` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C12 e2 | `970ad45eda83b52c` | `109f7090d9e3fb4e` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C13 e1 | `5fb0019441731865` | `1f7df434c7ecadf5` | 6 | SKILL.md, analyse-situation, violations, socle-sources-verification | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `08702e134299f642` | `832c5cfb412b8683` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C14 e1 | `1bece86ccb299e50` | `e8ea0f3f92f30f1c` | 7 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |
| C14 e2 | `9ad925d490e48b03` | `db86b79457c04be3` | 7 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `fcd9834`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13, C14).
