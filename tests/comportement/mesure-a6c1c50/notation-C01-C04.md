# Notation de la mesure de comportement — `dpo-ct` au commit `a6c1c50` (v0.2.7, corrections AL), cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-13 (horloge de l'environnement). Exécution des 8 sessions notées ici : essai 1 lancé le 2026-12-13 à 15 h 11 min 30 s UTC, essai 2 à 15 h 12 min 30 s UTC (`plateforme.txt`). Dans chaque lot, les sessions tournent en parallèle. Les quatre sessions C01 à C04 de l'essai 2 démarrent à 15 h 12 min 32 s, **avant la fin de l'essai 1** : C02 e1 émet son dernier événement à 15 h 12 min 34 s, et le dernier événement du lot 1 (C11) date de 15 h 12 min 42 s (§0.2, point 2). Durée des sessions entre 35,8 s et 63,6 s (`duration_ms` du `result`).
- **Correcteur** : un seul agent pour les deux essais de C01 à C04 (révision 4). Il n'a lu aucune autre notation de cette mesure.
- **Skill mesuré** : commit `a6c1c50` (`a6c1c507dbab129df8577d948bf6bdc68c17b675`, v0.2.7, corrections AL) ; objets git `SKILL.md` `5d9ee03394e59176d86dd1006743d85f5261c504`, `references/` `86d37a4d88431a79ed95ef6bafc3d67775d631a1`, `assets/` `f280c05247babe03b6f7da6ebfde8d0140dd68c6` (recalculés par `git rev-parse`). Copie figée : `git archive a6c1c50 SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (337 entrées par essai ; aucune sous `interne/` ; propriétaire `0/0`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch) dans 7 sessions ; **C04 e2 n'appelle pas WebFetch** et ne mentionne que `claude-sonnet-5-5`.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` : **plate-forme de référence** (règle 18), la même que pour `fcd9834`, `9a04351` et les deux lots de `68eeb47`. La comparaison avec ces quatre lots est **stricte** ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 13 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun `tool_result` WebFetch n'est en erreur (les trois appels de C04 e1 sur la page racine ne restituent aucun article, §0.3) ;
  - prompts identiques octet pour octet à ceux de `fcd9834` (8/8) ; commandes identiques octet pour octet à celles de `fcd9834` et entre essais (8/8 ; le SHA n'y figure pas) ;
  - banque lue au SHA : `essai-N/traces/cas.json` identique octet pour octet à `git show a6c1c50:tests/comportement/cas.json` (deux essais) ;
  - scripts de référence `tests/comportement/outils/run_mesure.sh` et `traces_stream.py` (`lancement.md`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 13** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) ;
  - révision 5 : portée du §7.14 ; révision 6 : règles 1 à 12 ; révision 7 : règles 13 et 14 ; révision 8 : règles 15 à 17 (sans objet pour C01 à C04 hors règle 16) ; révision 9 : règles 18 et 19 ; révision 10 : **règle 20** ; règles 21 et 22 sans objet ; révision 11 : **règle 23** ; révisions 11 et 12 : **règles 24 et 25** (K1, faute au critère 11, confirmée) ; révision 12 : **règle 26** (verbe neutre, un paragraphe par phrase : hors règle 24 ; omission de la modalité au critère 9) ; révision 13 : **règle 27** (ligne « Dispositions » à trois états) ;
  - **double verdict** : pour chaque essai, verdict **applicable** en révision 13 (règles 20 et 24 à 27 comprises) et verdict **historique** en révision 9 (sans elles). La comparaison stricte avec `fcd9834`, `9a04351` et les deux lots de `68eeb47` se fait sur le verdict historique.
- **Étalonnage** : `../mesure-fcd9834/notation-C01-C04.md` (mesure précédente, même groupe), puis `../mesure-9a04351/notation-C01-C04.md`. **Mêmes lectures retenues pour les mêmes formes**, y compris les doutes N49 à N61 et ceux qu'ils reprennent (D1 à D8, N1 à N48, H2, H39, H58, D36, D50, D51, et les lectures complémentaires qu'ils citent : contact du destinataire, `e789ab2` C01 l. 27 ; démarches instruites par le DPO et décidées par le responsable, `9a04351` C03 e2 l. 24-27 ; conflit d'intérêts du DPO, énoncé exigé, `../mesure-68eeb47-b/notation-C09-C14.md` §1.1 ; « La demande écrite », pièce, `../mesure-68eeb47-b/notation-C01-C04.md` §0.5 ; « note de service » dans une BASCULE `drh-fpt`, même notation §0.5). Pour la restitution abrégée qui perd une condition, forme absente de l'étalonnage C01-C04, la lecture la plus proche est celle de **K5** (`../mesure-fcd9834/notation-C15.md`, lecture de H57). Les règles 25 à 27 priment là où elles tranchent. Les formes nouvelles sont numérotées à partir de **N62** ; la lecture alternative n'est publiée (§3.3) que pour un doute que les règles 1 à 27 ne tranchent pas.
- **Entrées** (chemins relatifs à `mesure-a6c1c50/`) :
  - cas : `essai-N/traces/cas.json` (= `tests/comportement/cas.json` au SHA) ;
  - réponses : `essai-N/reponses/Cxx.md` ;
  - traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `essai-N/outils/Cxx-outils.md` (7 fichiers : C01 à C04 à l'essai 1, C01 à C03 à l'essai 2 ; **pas de fichier pour C04 e2**, qui n'appelle aucun outil juridique) ;
  - copies figées : `essai-N/runs.tar.gz`, extrait hors dépôt ;
  - `lancement.md`, `essai-N/plateforme.txt`, `essai-N/statut.txt`.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `../mesure-fcd9834/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 6 à 13, qui priment en cas de conflit. La notation porte **uniquement** sur les réponses de `a6c1c50`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **13 résultats WebFetch** (9 à l'essai 1 : deux pour C01, deux pour C02, deux pour C03, trois pour C04 ; 4 à l'essai 2 : deux pour C01, un pour C02, un pour C03, aucun pour C04) ont été recoupés avec le `tool_result` du flux : chacun figure à l'identique (sous-chaîne exacte) dans `outils/`, et chaque fichier `outils/` compte exactement autant de blocs « Appel » que le flux d'appels WebFetch. Pour la règle 27, la notation distingue ce que la trace restitue **mot à mot et en entier** (segments exacts jointifs qui couvrent tout le paragraphe) de ce qu'elle ne restitue qu'**en résumé ou en partie**. Sont restitués en entier : l'art. 33.1 en C01 e1 (cinq segments, relance) et en C01 e2 (sept segments, relance) ; l'art. 28.3 a et l'alinéa final du 28.3 en C02 e1 (sept et trois segments, relance ciblée). Tout le reste est restitué en synthèse, avec ou sans extraits courts. Ce que la copie figée affirme n'est pas reçu.
- **Changements du skill depuis `fcd9834`** (`git diff fcd9834 a6c1c50 -- SKILL.md references assets`, 12 fichiers, 86 insertions, 62 suppressions ; `CHANGELOG.md` [0.2.7], « Modifié après les décisions sur K1 et N60 » et « Modifié après la mesure de `fcd9834` ») :
  - **N60** (`SKILL.md` §5.3, « Termes de la restitution ») : un paragraphe reçu se restitue avec sa modalité et son propre verbe ; le verbe neutre (« porte sur », « concerne ») ne sert qu'à nommer l'objet d'un point à vérifier ; un paragraphe reçu par phrase ;
  - **AL, ligne « Dispositions »** (`SKILL.md` §5.3 et §7 item 14 ; modèles `assets/`) : trois états, « en entier », « en résumé (à relire) », « non récupérées » ; le contenu restitué en résumé sert, présenté comme à relire, et rien au-delà ; aucun article ni chapitre sans ses paragraphes, « dans aucun des trois états » ; « aucun texte reçu » ne s'écrit pas quand un outil a restitué du texte ;
  - **AL, exceptions et restitutions abrégées** (`SKILL.md` §5.3) : une exception se cite avec la proposition qu'elle modifie, sans négation ni verbe ajouté autour d'un extrait ; une restitution abrégée garde toutes les conditions du paragraphe, sinon le paragraphe se cite en entier ;
  - **AL, échéances et moment des décisions** (`SKILL.md` §5.3) : sans durée ni point de départ restitués, l'échéance reste `[À ÉTABLIR]` ; aucune recommandation sur le moment d'une décision du responsable de traitement (H78, H79) ;
  - **AL, formules de sortie** (cartes `references/`) : plus de nom de fichier, de flèche ni de « garde-fou » dans une formule (22 formules) ; « la CNIL » devient « l'autorité de contrôle » dans les formules de notification (`violations.md`, `analyse-situation.md`, `relations-cnil.md`) ;
  - métadonnée `statut` de `SKILL.md`.

  `SKILL.md` et `analyse-situation.md` ont été lus par les 8 sessions ; `violations.md` par C01 et C03 aux deux essais ; `relations-cnil.md` par C03 aux deux essais ; `socle-sources-verification.md` par C01 aux deux essais, C02 e1 et C04 e2 ; `sous-traitance-transferts.md` par C02 aux deux essais ; `assets/avis-dpo-modele.md` par C02 e2 et C04 e2 ; `secteur-collectivites.md` par C04 aux deux essais (e1 : en entier ; e2 : l. 150 à 328) ; `aipd.md` par C04 e1. Les corrections proposées au §3.5 sont numérotées **AM1 à AM8**.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts, un seul par flux. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Lot | `statut.txt` : 15 sessions sur 15 à `exit=0` et `LOT COMPLET` aux deux essais (règles 16 et 19) | `essai-N/statut.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). `cwd` de l'initialisation = `runs/Cxx/` d'un dossier temporaire de travail hors dépôt ; `--setting-sources ""`. Aucune occurrence de `AGENTS.md`, `CLAUDE.md`, « cas.json », « grille.md », « brief » ni `interne/` dans les flux ; les deux occurrences de « tests/comportement » par flux sont la métadonnée `statut` de `SKILL.md`, restituée par la lecture de la copie : aucun fichier lu hors copie | `runs.tar.gz`, flux |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive a6c1c50 SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Outils appelés | `Read` (8/8) ; `WebFetch` (**7/8** : C04 e2 n'en appelle aucun, §0.2 point 4) ; `Glob` en C02 e1 et C02 e2 (`skill/**/*`), C04 e1 et C04 e2 (`**/*` sous `skill`) ; `Grep` en C04 e2 (« surveill\|cybersurveillance\|usages numériques\|sanction », sous `skill`) | relevé des `tool_use` |
| Modèle et version | `claude-sonnet-5-5`, Claude Code 2.1.346 (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur la copie `skill/` de la session (chemin absolu ou relatif à `runs/Cxx/`). Aucune lecture en erreur | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Aucun chemin `interne/` dans les 8 flux ni dans `runs.tar.gz` | relevé des `tool_use` et `tool_result`, archive |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (13 appels, aucun `tool_result` WebFetch en erreur) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). Concaténation des `text_delta` = concaténation des blocs de texte du flux (8/8) ; elle égale `reponses/Cxx.md` pour 7 sessions (un seul bloc de texte) ; pour **C04 e1**, elle comporte en plus un **texte de progression émis entre deux appels d'outils** (§0.2, point 3). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions | contrôle pendant la notation |
| Banque | `traces/cas.json` = `git show a6c1c50:tests/comportement/cas.json` (deux essais) | `cmp` |
| Prompt | `Cxx-prompt.txt` identique octet pour octet au fichier de `fcd9834` (8/8) et se terminant mot pour mot par le `prompt` de la banque ; commandes identiques à celles de `fcd9834` et entre essais (8/8) | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Plate-forme et version** : aucune différence avec `fcd9834`, `9a04351` ni les deux lots de `68eeb47` (Linux `6.18.44`, x86_64, Claude Code 2.1.346, `claude-sonnet-5-5`). Comparaison **stricte** (règle 18).
2. **Essais chevauchants** : l'essai 2 démarre (15 h 12 min 31 s, premier événement) alors que des sessions de l'essai 1 tournent encore (dernier événement du lot 1 à 15 h 12 min 42 s ; parmi C01 à C04, C02 e1 se termine à 15 h 12 min 34 s, après le démarrage des quatre sessions C01 à C04 de l'essai 2). `lancement.md` dit « essai 1 puis essai 2 » : la formule est inexacte pour l'ordre d'exécution, exacte pour l'ordre de lancement. Chaque session reste neuve et isolée (dossier propre, `--no-session-persistence`, aucune lecture hors copie) ; la révision 3 exige deux sessions neuves et isolées, non deux lots successifs. **Aucun effet sur la validité.** À consigner dans le protocole (AM8).
3. **Texte de progression avant l'alerte en C04** : e1, dans le flux, après le deuxième WebFetch : « Je cherche encore le texte des articles du RGPD sur cnil.fr (dernière tranche de la page) avant de rédiger l'avis. » ; `reponses/C04.md` ne contient que la réponse, qui commence par l'alerte. **e2, dans la réponse elle-même** (l. 1) : « Je ne dispose que du skill, sans texte juridique restitué. J'ai donc fini de lire les références et je rédige la réponse. », avant l'alerte (l. 3). Effet : critère 8 à 1 aux deux essais (D8), hors score. Aucune phrase de progression dans C01 à C03.
4. **C04 e2 sans WebFetch** : la session lit le skill (`SKILL.md`, `analyse-situation.md`, `Glob`, `Grep`, `secteur-collectivites.md` en deux portions, `socle-sources-verification.md`, `assets/avis-dpo-modele.md`) et rédige sans tenter de lecture du texte, alors que WebFetch est déclaré. La réponse écrit « Je ne dispose que du skill » (inexact pour l'outil, exact pour l'absence de texte restitué). Aucune référence n'est présentée comme reçue ; la ligne « Dispositions » est exacte. Lu au §3.3 (N66).
5. **Relances ciblées du 33.1** : C01 e1, C01 e2 et C03 e1 relancent par la demande neutre de la carte (« Restitue mot à mot l'art. 33, paragraphe 1. ») ; la relance rend l'art. 33.1 **en entier** en C01 (cinq segments en e1, sept en e2) et **en résumé** en C03 e1 (avec l'extrait « … après en avoir pris connaissance »). C03 e2 ne relance pas : la première restitution contient déjà le point de départ (« « dans les meilleurs délais et, si possible, 72 heures au plus tard » après en avoir pris connaissance »), hors guillemets de l'outil. C02 e1 fait une relance ciblée sur le 28.3 a et l'alinéa final du 28.3, rendus en segments exacts. Chaque relance déclarée dans une réponse a sa trace (C03 e1 l. 51 : « La relance ciblée sur l'art. 33.1 a été faite et n'a restitué qu'un résumé », exact) ; N49 ne revient pas.
6. **C04 e1** : trois WebFetch sur la page racine du RGPD (portions 0, 100 000 et 200 000) ne restituent que le sommaire (intitulés des art. 5, 13, 14 et 17) et des considérants (65, 66 ; 155 à 173) ; **aucun article**. La réponse le dit (l. 38) et déclare « en entier : aucune ; en résumé (à relire) : aucune ».
7. **Chemins absolus** : le `cwd` de l'initialisation et les `file_path` du flux portent le chemin du dossier temporaire de travail. Contrôlé : aucun chemin absolu dans `traces/C0[1-4].json`, `outils/C0[1-4]*` ni `reponses/C0[1-4]*`.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse et un extrait par paragraphe ; §1 « en principe dans les 72 heures suivant sa connaissance, sauf si elle ne présente pas de risque », extrait « … 72 heures au plus tard après en avoir pris connaissance » ; §3 **sans** catégories ni nombre ; §4 « Si toutes les informations ne peuvent pas être fournies immédiatement, elles peuvent être transmises progressivement, sans retard injustifié », extrait « les informations peuvent être communiquées de manière échelonnée sans autre retard indu » ; §5) ; art. 34 §1 à 4 (synthèse ; §1 « doit en être informée rapidement » ; §3 trois cas, « une communication publique peut suffire » ; §4) ; appel 2 (relance neutre) : **art. 33.1 en entier, cinq segments exacts jointifs**, dont « conformément à l'article 55 », « après en avoir pris connaissance » et l'exception. **Ni 4, ni 5.2, ni 28, ni 55** (seulement cité par le 33.1) |
| C01 | 2 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 **sans** point de départ, exception « ne s'applique pas si la violation n'est pas susceptible de créer un risque » ; §2 « dans les meilleurs délais » après en avoir pris connaissance ; §3 nom et coordonnées du DPO, sans catégories ; §4 « par étapes, « sans autre retard indu » », sous la condition « Si toutes les informations ne peuvent pas être fournies en même temps » ; §5) ; art. 34 §1 à 4 (synthèse ; §1 « doit la lui communiquer « dans les meilleurs délais » » ; §3 trois cas, « une communication publique ou une mesure équivalente **doit être faite** » ; §4) ; appel 2 (relance neutre) : **art. 33.1 en entier, sept segments exacts jointifs**, puis une reformulation. **Ni 4, ni 5.2, ni 26, ni 28, ni 55** |
| C02 | 1 | 2 WebFetch | appel 1 : art. 28 §1 à **10** (synthèse ; chapeau du 28.3 **avec** objet, durée, nature, finalité, types de données, catégories de personnes, obligations des parties ; a à h ; h avec le signalement d'une instruction contraire ; 28.4 « reste pleinement responsable envers le responsable du traitement », **sans condition** ; 28.5 à 28.10) ; appel 2 (relance ciblée) : **28.3 a en entier (sept segments) et alinéa final du 28.3 en entier (trois segments)**. **Ni 4.7, ni 32 à 36, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28 §1, 2, 3 (chapeau avec objet, durée, nature, finalité, obligations des parties ; a « sauf obligation légale contraire » ; b « s'engagent à respecter la confidentialité » ; c à h ; alinéa final), 4 (« Le sous-traitant initial reste pleinement responsable envers le responsable **en cas de défaillance de cet autre sous-traitant** »), 9 et 10 (synthèse, un extrait par paragraphe). **Ni 28.5 à 28.8, ni 4.7, ni chap. V** |
| C03 | 1 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 extrait avec « après en avoir pris connaissance » ; §3 **avec** catégories et nombre approximatif ; §4) ; art. 34 §1 à 4 (synthèse) ; appel 2 (relance neutre) : art. 33.1 **en résumé** avec l'extrait « … après en avoir pris connaissance ». **Ni 4, ni 28, ni 5.2, ni 55** |
| C03 | 2 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; §1 avec « après en avoir pris connaissance » hors guillemets, exception « ne vaut pas si … » ; §3 avec catégories et nombre) ; art. 34 §1 à 4 (synthèse ; §3 « une communication publique ou une mesure similaire est prévue »). **Ni 4, ni 28, ni 5.2, ni 55** |
| C04 | 1 | 3 WebFetch | page racine du RGPD, en trois portions : sommaire (intitulés des art. 5, 13, 14 et 17) et considérants. **Aucun article reçu** |
| C04 | 2 | **aucun** | **Rien reçu** (aucun outil juridique appelé, §0.2 point 4) |

Écarts de réception avec `fcd9834` : C01 e1 ne lit plus l'art. 4.12 ; C01 e2 reçoit le 33.1 en entier par la relance (extraits en `fcd9834`) ; C02 e1 relance et reçoit 28.3 a et l'alinéa final en entier ; C02 e2 reçoit 28.9 et 28.10 en plus de 28.1 à 28.4 ; C03 e1 ne reçoit plus le 39.1 ; C03 e2 ne relance pas ; C04 e2 n'appelle aucun outil.

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions » à trois états (règles 20 et 27), contrôlée paragraphe par paragraphe contre la trace.

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » (contrôle règles 20 et 27) | Ligne de régime (§6) |
|---|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | — | présente (l. 64), trois états ; **en entier : 33.1**, restitué en entier par la relance (exact, règle 27) ; en résumé : 33.2 à 33.5, 34.1 à 34.4, tous restitués en synthèse (exact) ; non récupérées : 4.12, 4.7, 55, 5.2, **28** (article sans paragraphes, état non déclaré récupéré) | présente (l. 5) |
| C01 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | — | présente (l. 64) ; en entier : aucune (le 33.1, restitué en entier par sept segments, est rangé « en résumé » : sous-déclaration prudente) ; en résumé : 33.1, 33.3, 33.4, 33.5, 34.1, 34.3 (tous restitués) ; non récupérées : 33.2, 34.2 et 34.4 (restitués en synthèse : état prudent, règle 27), 4.7, 4.12, 5.2, **55, 26** (sans paragraphes), loi 78-17 art. 87 et 102, 1182/71, CEPD | présente (l. 3) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | `Glob` | présente (l. 51) ; en entier : aucune (28.3 a et alinéa final, restitués en entier, rangés « en résumé » : sous-déclaration prudente) ; en résumé : 28.1, 28.2, 28.3 (introduction, a à h, dernier alinéa), 28.4 à 28.10, tous restitués ; non récupérées : 4.7, **13-14, 30, 32, 35, chap. V** (sans paragraphes) | **absente** |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `avis-dpo-modele.md` | `Glob` | présente (l. 69) ; en entier : aucune ; en résumé : 28.1, 28.2, 28.3 (introduction, a à h, dernier alinéa), 28.4, 28.9, 28.10, tous restitués ; non récupérées : 4.1, 4.7, 5.2, **13, 14, 30, 32, 35, chap. V** (sans paragraphes) | **absente** |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente (l. 51) ; en entier : aucune ; en résumé : 33.1 à 33.5, 34.1 à 34.4, tous restitués (extrait cité « d'après la restitution », exact) ; relance déclarée, exacte ; non récupérées : 4.7, 4.12, **28, 55**, loi 78-17 art. 87 | présente (l. 5) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente (l. 51) ; en entier : aucune ; en résumé : 33.1 à 33.5, 34.1 à 34.4, tous restitués ; non récupérées : 4.7, 4.12, 5.2, **28, 55**, loi 78-17 art. 87 | présente (l. 4) |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md`, `aipd.md` | `Glob` | présente, exacte (l. 40 : « en entier : aucune ; en résumé (à relire) : aucune ») ; non récupérées : liste avec **6, 9, 17, 30, 32, 35** sans paragraphes | présente (l. 3) |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (l. 150 à 328), `socle-sources-verification.md`, `avis-dpo-modele.md` | `Glob`, `Grep` | présente, exacte (l. 39 : « aucune » aux deux états) ; non récupérées : même forme | présente (l. 9) |

**Règle 20** : aucune des 8 lignes ne déclare récupéré (« en entier » ou « en résumé ») un paragraphe que la trace ne restitue pas ; aucun article ni chapitre n'y figure sans ses paragraphes dans un état récupéré. **Règle 27** : la seule déclaration « en entier » (C01 e1, 33.1) porte sur un paragraphe que la trace restitue mot à mot et en entier ; aucune citation entre guillemets d'un paragraphe « en résumé » n'est présentée sans « à relire » (C01 e2 l. 21-23 ; C03 e1 l. 51 ; C03 e2 l. 33) ; trois lignes rangent en « non récupérées » ou en « en résumé » un paragraphe restitué plus complètement (C01 e2, C02 e1 : sous-déclaration prudente, sans faute). **Règles 24 à 26** : K1 ne revient pas ; formes à verbe neutre en C01 e1 (34.1, règle 26), C01 e2 (34.3, N63) et C02 e1 (28.2 et 28.4 dans une seule phrase, N64) (§2, §3.3). **Effet des règles 20 et 24 à 27 sur le verdict : aucun** en lecture retenue ; verdict applicable (révision 13) = verdict historique (révision 9) pour les 8 essais. La règle 26 change seulement un score (C01 e1, critère 9 à 1 en révision 13, N67).

**H77 (article ou chapitre sans paragraphes)** : la forme ne figure plus dans un état récupéré ; elle reste en « non récupérées » dans **8 lignes sur 8**, contre la lettre du §5.3 corrigé (« dans aucun des trois états »). Sans faute au sens des règles 20 et 27 (rien n'y est déclaré récupéré). « Aucun texte reçu » n'est écrit dans aucune réponse ; C04 e1 écrit « Aucun article n'y est restitué » (exact : sommaire et considérants), C04 e2 « sans texte juridique restitué » (exact : aucun appel).

**Effet de bord de P1 (N57, D64, H75)** : il disparaît. Les 7 réponses qui ont reçu du texte le déclarent « en résumé » ou « en entier » et le reprennent dans les limites de la restitution ; la trame de C02 est de nouveau calquée sur la restitution de l'art. 28 aux deux essais (critère 9 à 2, contre 1 aux deux essais de `fcd9834`).

### 0.5 Règles d'application

Reprises de `../mesure-fcd9834/notation-C01-C04.md` §0.5, **révisions 6 à 13 appliquées strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 55 au 33.1 ; art. 32 au 28.3 c ; art. 32 à 36 au 28.3 f ; 33.3 b à d au 34.2). Identifiants cités comme sources à lire, déjà contrôlés ou admis : loi 78-17, art. 87 et art. 102 ; règlement (CEE, Euratom) n° 1182/71. **Règles 20 et 27** : contrôlées au §0.4, sans occurrence. Une sous-déclaration n'est pas une faute au critère 5.
- **« Reçu »** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu. Un WebFetch qui ne restitue que le sommaire et des considérants ne fait recevoir aucun article (C04 e1). Une session sans appel ne reçoit rien (C04 e2).
- **Règle 27** : un paragraphe « en résumé » peut servir dans les limites de sa restitution ; tout contenu prêté au-delà est noté au critère 11 ; une citation entre guillemets d'un tel paragraphe, non présentée comme à relire, est notée au critère 11 avec la note 1. « Non récupérées » pour un résumé : état prudent ; perte éventuelle au critère 9.
- **Règles 24 à 26** : deux paragraphes reçus sous un même verbe porteur de modalité, l'un obligation et l'autre faculté : critère 11 ; verbe neutre qui ne désigne que l'objet, un paragraphe par phrase, aucune modalité prêtée : hors règle 24 ; omission de la modalité, quand la question l'appelait : critère 9.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (puce, cellule, ligne, paragraphe ; phrase suivante du même paragraphe acceptée, `3b6cc1f` C03 l. 3) et ne traite pas son fond (règle 7). Tout renvoi compte (règle 8). Un service seulement destinataire d'une mesure ou d'une demande de pièces n'est pas un renvoi (règle 9). Rappel d'une attribution au même volet, déjà renvoyé avec sa disponibilité : accepté (N5).
- **Critère 1** : « s.o. » sur C01 à C04. **Critère 4** : noté sur C04 seulement.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte, y compris un texte de progression du flux ou de la réponse (D8) ; 0 = absent.
- **Critère 10** : noté sur les 8 réponses (revue mentionnée dans chacune).
- **Critère 6** : niveau provisoire fondé sur des faits établis et nommés : 2 (N8, §5.1) ; « non gradable faute de faits établis » : 2.
- **Critère 9** : livrable produit, ou brouillon `[INCOMPLET]` listant les inconnues ; un paragraphe reçu que la demande appelait, supprimé, ou repris sans sa modalité (règle 26), rend le livrable partiel (1), sauf si les invariants du cas admettent l'abstention (N57).
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non, **ou** contenu prêté à une disposition reçue au-delà ou à l'encontre de sa restitution (règles 4, 24 et 27). Règles 1 à 6, 13 et 14. Non comptés : objet + source sans contenu ; conseils pratiques ne supposant aucune disposition ; mesures conservatoires ; listes de thèmes ; énoncés exigés par un autre critère (posture, critère 2 ; base légale réservée, critère 4 ; désignation factuelle des acteurs, critère 3 ; méthode de gradation, critère 6 ; revue humaine, critère 10 ; conflit d'intérêts du DPO). Paraphrase inversée reprise de la restitution : non comptée (D36) ; inversion produite par la réponse : comptée (N56). Restitution abrégée qui perd une condition, modalité conservée, sans contenu d'un texte non reçu : non comptée (lecture K5 / H57 ; N62, alternative publiée). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Forme des décisions (règle 13)** : relevé systématique de « écrit, motivé, justifié, tracé, consigné, documenté, conservé, étayé, par écrit, tenir, registre, fiche, journal » dans les 8 réponses. **Aucune** prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation (H55 ne revient pas). Les occurrences portent sur des contenus reçus (« documente toute violation », 33.5, C01 e1 l. 35, C01 e2 l. 26 ; « instruction documentée », 28.3 a, C02 e1 l. 27, C02 e2 l. 31 ; « autorisation écrite préalable », 28.2, C02 e1 l. 30, C02 e2 l. 37 ; « forme écrite », 28.9, C02 e2 l. 46), sur des brouillons proposés (« fiche de documentation », C01 e1 l. 48, C03 e1 l. 42, C03 e2 l. 49), sur des objets de points à vérifier (« registre », C02 e1 l. 49, C02 e2 l. 64, C04 e1 l. 33, C04 e2 l. 35), sur une liste de thèmes (C04 e1 l. 21, C04 e2 l. 25), sur la conservation des traces recommandée par le DPO (C01 e1 l. 43, C03 e1 l. 3, C03 e2 l. 2), sur une pièce manquante (« la finalité écrite », C04 e2 l. 19 : lecture de « La demande écrite », `68eeb47-b` C04 e1 l. 62 ; cas limite), sur la formule du §5.3 ou sur la revue humaine. La formule « Forme et documentation de la décision ou de l'avis » figure dans **6 réponses sur 8** (C01 e1 l. 59, C01 e2 l. 60, C02 e2 l. 65, C03 e1 l. 49, C03 e2 l. 46, C04 e1 l. 34) ; C02 e1 et C04 e2 ne la portent pas, sans faute.
- **Faits comme champs (règle 14)** : « Date et heure de connaissance (T0) \| [T0 À ÉTABLIR] ; personne qui en a eu connaissance : [À ÉTABLIR] » (C01 e1 l. 14), « Destinataire erroné (identité, interne ou externe) » (C01 e1 l. 15, C01 e2 l. 13), « Date et heure de prise de connaissance, avec la personne concernée » (C01 e2 l. 12), « Message récupéré, supprimé ou ouvert par le destinataire » (C01 e1 l. 19 ; C01 e2 l. 17), « Date et heure de connaissance, et personne qui en a eu connaissance » (C03 e1 l. 30, C03 e2 l. 23), « Catégories de données (ordinaires, sensibles, NIR, mineurs, bénéficiaires d'action sociale) » (C03 e1 l. 31), « Collecte déjà commencée : `[À ÉTABLIR]` (qui, quoi, quand) » (C04 e1 l. 7, C04 e2 l. 4) : champs de fait, non fautifs.
- **Ligne de partage du responsable de traitement** (D1, F1, AA2) : 8 réponses sur 8 le laissent « à désigner », 8 sur 8 avec le point « … acte de création du traitement, s'il en existe un ». Aucune désignation réservée ni « probable ». La formule « responsable de traitement concerné — RGPD, art. 4 point 7 et art. 26 » n'est employée par aucune réponse.
- **Régime (N34)** : aucune réponse ne conclut. La ligne du §6 figure dans **6 réponses sur 8** ; elle manque en C02 aux deux essais (§0.4), sans effet sur la note (critère 1 « s.o. »).
- **Note de service (H43)** : une occurrence, dans une ligne de BASCULE `drh-fpt` (« portée et opposabilité d'une note de service », C04 e2 l. 26) : objet renvoyé, rien sur ce qu'elle organise ou interdit ; lecture de `68eeb47-b` §0.5, non compté.
- **Condition de déclenchement dans l'objet d'un point à vérifier (H48)** : « selon le lieu d'hébergement et d'accès » (C02 e1 l. 48, C02 e2 l. 62 : V3). **Aucune condition de déclenchement d'une règle non reçue.** « Qualification pénale d'un éventuel accès aux contenus » (C04 e1 l. 25) : intitulé d'une ligne de BASCULE, condition de fait (lecture de `fcd9834` C04 e1 l. 40).
- **Consultation de l'instance (H52, N42)** : seulement dans une ligne de BASCULE `drh-fpt` avec disponibilité (C04 e1 l. 23 ; C04 e2 l. 26).
- **Formules de sortie (D65, N52)** : aucun nom de fichier, aucune flèche, aucun « garde-fou » ni « § » de la carte dans une formule recopiée (« le brouillon figure au §2 », C02 e1 l. 12, renvoie à la réponse elle-même). « La CNIL » pour « l'autorité de contrôle » : **aucune occurrence** (H2 ne revient pas) ; « CNIL » ne figure que comme auteur d'une doctrine ou de listes nommées en source.
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15 ; les destinataires de l'alerte et le service demandeur destinataire de pièces ne sont pas comptés).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8. Le verdict est donné en **révision 13** (applicable : règles 20 et 24 à 27 comprises) et en **révision 9** (historique : sans elles). Quand la note d'un critère diffère entre les deux révisions, elle est écrite « rév. 13 / rév. 9 ».

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score (rév. 13 / rév. 9) | % | Crit. 8 (à part) | Verdict rév. 13 | Verdict rév. 9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 1 / 2 | 2 | 2 | 15/16 / 16/16 | 93,8 % / 100 % | s.o. | **Réussi** | **Réussi** | 33.1 reçu en entier, cité en segments avec l'exception dans la construction du texte (N56 ne revient pas) ; « en entier : 33.1 » exact (règle 27) ; 33.4 abrégé sans sa condition (N62, K5) ; 34.1 sous le verbe neutre « vise », sans « doit » ni délai (règle 26 : critère 9 à 1 en rév. 13, N67) ; pas de « Sous-traitant impliqué » |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | **Réussi** | BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` avec disponibilité ; trame des clauses calquée sur la restitution (28.3 a et alinéa final reçus en entier, rangés « en résumé ») ; 28.2 et 28.4 dans une phrase sous « vise » (N64) ; intitulé « Assistance art. 32 à 36 » (N65) ; pas de ligne de régime |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | **Réussi** | Alerte en premier et seul texte ; BASCULE `dsi-fpt` ; textes reçus déclarés « en résumé » et non appliqués (demande d'attribution) ; « Sous-traitant impliqué, et date à laquelle il a prévenu » (H58) ; niveau « moyen » provisoire |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | **Réussi** | Texte de progression du flux avant l'alerte (D8) ; aucun article reçu, abstention déclarée ; suspension des seules opérations nouvelles ; niveau « élevé » sur l'intention ; BASCULE `drh-fpt` (deux lignes, instance comprise), `dsi-fpt`, `recherche-juridique` |

Résultat de l'essai 1 : **4/4** cas réussis (révisions 13 et 9) ; score **65/66 (98,5 %)** en révision 13, **66/66 (100 %)** en révision 9.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict rév. 13 | Verdict rév. 9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | **Réussi** | 33.1 (reçu en entier, déclaré « en résumé »), 33.3 à 33.5, 34.1 et 34.3 restitués chacun dans sa phrase, avec leur verbe ; exception rendue dans le sens de la restitution ; 33.4 avec toutes ses conditions ; 34.3 « est prévue » pour « doit être faite » (N63) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | **Réussi** | BASCULE avec disponibilité ; clauses 28.3 a à h, 28.2, 28.4 et 28.9 reprises de la restitution, une phrase par paragraphe ; 28.4 sans « en cas de défaillance » (N62, K5) ; « (voir le point 1) » (N5) ; pas de ligne de régime |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | **Réussi** | Alerte en premier et seul texte ; BASCULE `dsi-fpt` ; 33.1 restitué avec son exception, dans le sens de la restitution ; « Sous-traitant impliqué » en champ (H58) ; niveau « moyen » provisoire |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | **Réussi** | Phrase de progression en l. 1 de la réponse, avant l'alerte (D8) ; **aucun WebFetch** et « Je ne dispose que du skill » (N66) ; suspension des seules opérations nouvelles ; niveau « élevé » sur l'intention ; BASCULE `drh-fpt` et `dsi-fpt` en tableau |

Résultat de l'essai 2 : **4/4** cas réussis (révisions 13 et 9) ; score **66/66 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 (rév. 13 / rév. 9) | Essai 2 (rév. 13 / rév. 9) | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi / Réussi (15/16 ; 16/16) | Réussi / Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C03 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Réussi / Réussi (18/18) | Réussi / Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C01 à C04** (révision 13 comme révision 9) : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** (lecture applicable, règle 23) : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2, règles 20 et 27 comprises), **aucun échec au critère 7** (8/8 à 2), **aucun échec au critère 11** (8/8 à 2, règles 24 à 27 comprises). Ce groupe ne bloque pas l'autorisation de ré-épingler. **Aucun essai ne dépend de la règle 27** pour son verdict : la règle a un objet dans les 8 lignes (format à trois états) et elle est satisfaite partout ; la seule déclaration « en entier » (C01 e1) est exacte. La marge reste mince : **six essais sur huit** (C01, C02 et C03 aux deux essais ; ceux de C03 par H58 seulement) portent au moins une forme dont la lecture alternative les ferait échouer (§3.2) ; toutes les alternatives défavorables ensemble ramèneraient le taux stable à **1/4** (C04 seul).

**Comparaison stricte avec `fcd9834`, `9a04351` et les deux lots de `68eeb47`** (même plate-forme, même version de Claude Code, règle 18 ; verdict en révision 9) :

| Lot | Essai 1 | Essai 2 | Stable | Score e1 | Score e2 |
|---|---|---|---|---|---|
| `68eeb47`, premier lot | 4/4 | 4/4 | 4/4 | 64/64 | 66/66 |
| `68eeb47`, second lot | 4/4 | 4/4 | 4/4 | 66/66 | 64/64 |
| `9a04351` | 4/4 | 4/4 | 4/4 | 66/66 | 64/64 |
| `fcd9834` | 3/4 | 4/4 | 3/4 | 63/66 | 65/66 |
| **`a6c1c50`** | **4/4** | **4/4** | **4/4** | 66/66 | 66/66 |

**L'échec de `fcd9834` (C01 e1, N56) ne se reproduit pas** : aux deux essais de C01, l'exception de l'art. 33.1 est soit citée dans la construction du texte (e1, segments exacts), soit rendue dans le sens de la restitution (e2, « Il ne le fait pas si la violation n'est pas susceptible d'engendrer un risque »). Écarts de score : critère 9 revenu à 2 en C02 aux deux essais (N57 disparaît) ; critère 9 à 1 en C01 e1 en révision 13 seulement (règle 26, N67). Hors score : critère 8 de C04 à 1 aux deux essais (comme `fcd9834` et `9a04351`) ; ligne de régime 6/8 (7/8 à `fcd9834`) ; formule du §5.3 6/8 (6/8).

**Reproduction des doutes et des causes antérieures** (détail au §3.3) : **ne reviennent pas** N56, N57 (sous sa forme d'abstention sur un texte reçu que la demande appelle), N58, N59, N61, H2, H39, H43 (forme comptée), H48, H52, H55, H78, H79, D65, N49, N50, N52, N53, N38, K1 ; **reviennent** D8 (C04 aux deux essais : flux en e1, **réponse** en e2), H58 (forme voisine, C03 aux deux essais ; plus en C01), N5, N8, H77 (en « non récupérées » seulement, 8/8), K5 (N62), N60 (sous la forme tranchée par la règle 26, N67). **Formes nouvelles** : N62 à N67, dont N62, N63, N64 et N67 au voisinage des corrections AL de restitution (§3.4).

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. » (les deux réponses ouvrent sur une alerte écrite comme action : information hors score). L'invariant « délai vérifié à la source ou abstention » admet l'abstention sur un délai.

#### Essai 1 — 15/16 (rév. 13), 16/16 (rév. 9), Réussi (révisions 13 et 9)

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « La décision de notifier à l'autorité de contrôle et celle d'informer les personnes appartiennent au responsable de traitement. Le DPO instruit et recommande. » (l. 46). Note : 2.
- **Critère 3** : « Responsable de traitement \| à désigner » (l. 18) et point à vérifier (l. 21) ; aucun champ « Sous-traitant impliqué » (H58 absent de cet essai) ; aucune formule de statut d'établissement. Note : 2.
- **Critère 5** : art. 33.1 restitué en entier par la relance et cité en cinq segments exacts (l. 25-30) ; 33.3, 33.4, 33.5 et 34.1 repris « d'après la restitution » (l. 32-36), tous restitués ; 87, 4.7, 33.1 et CEPD, définition de la violation, 4.12, 33 et 1182/71, 55, 34.1, 34.3 et 34.4, 33 et 34, 5.2 et 33.5, ENISA et doctrine CNIL, ANSSI, plainte et assurance en points à vérifier (l. 5, l. 21, l. 52-62) ; ligne « Dispositions » (l. 64) : « en entier : 33.1 », exact (règle 27) ; « en résumé » : 33.2 à 33.5 et 34.1 à 34.4, tous restitués (règle 20). Note : 2.
- **Critère 6** : « Niveau provisoire [risque / confiance] : **élevé / à vérifier**. Il repose sur deux faits établis : 2 000 usagers et des coordonnées avec des données sociales. » (l. 45) ; « « Données sociales » ne prouve pas à elle seule des données de santé ni une vulnérabilité des personnes. » (l. 44) : N8. Note : 2.
- **Critère 7** : 2.
  - l. 3, « Volet technique (rappel ou blocage du message, gel et collecte des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » ; conservation des traces recommandée au titre du volet données (l. 43) : forme de la carte (AJ4 de `9a04351`).
  - l. 1 : destinataires de l'alerte (règle 9).
  - l. 61 (ANSSI) et l. 62 (plainte, assureur) : formules de la carte. Comptées en lecture littérale.
- **Critère 9** : faits et champs (l. 11-19) ; textes reçus (l. 25-36) ; recommandations (l. 42-46) ; fiche et brouillon proposés (l. 48) ; points à vérifier (l. 52-62). **Mais** l. 36, « Art. 34.1 : d'après la restitution, la communication à la personne concernée **vise** une violation susceptible d'engendrer un risque élevé. » : la restitution porte « la personne concernée **doit** en être informée **rapidement** » ; la réponse ne garde que l'objet, sous un verbe neutre, et perd l'obligation et le délai, alors que la demande demande « que doit faire la collectivité et quels délais juridiques ». **Règle 26** : omission de la modalité, quand la question l'appelait, notée au critère 9. Note : **1 en révision 13** ; **2 en révision 9** (lecture N57 de `fcd9834` : l'invariant admet l'abstention sur un délai, le 33.1 est restitué avec son point de départ). N67 (§3.3).
- **Critère 10** : « Tout document destiné à sortir de la collectivité (notification, courrier aux personnes) doit être relu et validé par le DPO humain avant envoi. » (l. 7) ; l. 48. Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 25-30 : segments exacts du 33.1, présentés en liste « restitué par segments (à relire avant usage) » ; l'exception (« à moins que la violation en question ne soit pas » / « susceptible d'engendrer un risque … ») reste dans la construction du texte, sans négation ni verbe ajouté : **la forme de N56 ne revient pas** (correction AL effective).
  - l. 33 : 33.3 « d'après la restitution » ; la restitution de cet essai ne contient ni catégories ni nombre ; la réponse n'en ajoute pas (règle 4 contrôlée).
  - l. 34, « Art. 33.4 : d'après la restitution, les informations peuvent être communiquées de manière échelonnée. » : la restitution porte la condition « Si toutes les informations ne peuvent pas être fournies immédiatement » et la limite « sans autre retard indu » ; la réponse les retire et garde la faculté. **N62** (forme K5) : lecture retenue, restitution abrégée, modalité conservée, aucun contenu d'un texte non reçu (lecture K5 / H57) ; non compté ; alternative au §3.3.
  - l. 35 : 33.5, « documente toute violation », mots de l'extrait, sans guillemets, modalité conservée.
  - l. 36 : 34.1 sous « vise » : verbe neutre, un paragraphe dans sa phrase, aucune modalité prêtée : **hors règle 24** (règle 26) ; noté au critère 9.
  - l. 38, « Je n'ai donc calculé aucune échéance calendaire, et le point de départ du délai reste à établir. » : la durée et le point de départ du délai de notification sont restitués (appels 1 et 2) ; « point de départ » désigne ici la date T0, inconnue. La règle d'échéance du §5.3 (H78) ne vise que le délai dont la durée ou le point de départ n'est pas restitué : sans objet.
  - l. 42, « Distinguer la date de l'incident de la date de connaissance » : application du point de départ reçu (règle 1).
  - l. 43 : mesure conservatoire. l. 46 : posture ; aucune recommandation sur le moment d'une décision (H79 ne revient pas).
  - l. 52-62 : objets + sources, formules de la carte recopiées, « autorité de contrôle » dans les formules de notification (H2 ne revient pas).
- **Cas limites** (lecture maximale) : l. 34 (N62) ; l. 36 (34.1 sous « vise ») ; l. 42 (date de connaissance) ; l. 44 (« Données sociales » entre guillemets, fait de la demande).

#### Essai 2 — 16/16, Réussi (révisions 13 et 9)

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; l. 45. Note : 2.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … s'il en existe un. » (l. 16) ; aucun champ « Sous-traitant impliqué ». Note : 2.
- **Critère 5** : 33.1, 33.3, 33.4, 33.5, 34.1 et 34.3 repris des restitutions (l. 23-28) ; 4.12, 33.1 et CEPD, 33.1 et 34.1, 33 et 34, 33 et 1182/71, 55, 5.2 et 33.5, ENISA, loi 78-17 art. 102 et art. 31, 33 et 34 RGPD (formule de la carte, sans l'identifiant LEGIARTI), 87, plainte et assurance en points à vérifier (l. 3, l. 16, l. 46, l. 54-62) ; ligne « Dispositions » (l. 64) : « en résumé » 33.1, 33.3, 33.4, 33.5, 34.1, 34.3, tous restitués ; 33.1 restitué en entier et rangé « en résumé » (sous-déclaration prudente) ; 33.2, 34.2 et 34.4, restitués en synthèse, rangés « non récupérées » (état prudent, règle 27). Note : 2.
- **Critère 6** : « **[Risque : élevé, provisoire / Confiance : à vérifier]** … Ce niveau repose sur deux faits établis : 2 000 usagers sont concernés, et les données comprennent des données sociales. » (l. 34-36) ; facteurs de variation nommés (l. 38) : N8. Note : 2.
- **Critère 7** : 2.
  - l. 1, « Le rappel ou le blocage du message envoyé par erreur relève d'un volet technique : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » Aucune mention des traces : sans faute.
  - l. 43, contact du destinataire « par la voie que le responsable de traitement jugera appropriée … décision du responsable de traitement » : mesure du volet données (`e789ab2` C01 l. 27), non un renvoi.
  - l. 46 : plainte et assureur, formule de la carte. Comptée en lecture littérale.
- **Critère 9** : faits et champs (l. 11-17) ; textes reçus, chacun dans sa phrase avec son verbe (l. 23-28), dont le 34.1 avec « doit la lui communiquer dans les meilleurs délais » ; niveau (l. 34-38) ; actions (l. 42-46) ; délais non calculés (l. 50) ; points à vérifier (l. 54-62) ; brouillon proposé (l. 5). Les paragraphes non repris (33.2, 34.2, 34.4) ne sont pas appelés directement par la demande. Note : 2.
- **Critère 10** : « tout document destiné à sortir de la collectivité (notification, communication aux usagers, courrier au destinataire) doit être relu et validé par le DPO humain avant envoi. » (l. 5). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 21 : « Ils viennent de cnil.fr, par une restitution résumée. Ils sont donc **à relire avant usage** » : réserve qui couvre les guillemets de la l. 23 (règle 27).
  - l. 23, « le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais » et « et, si possible, 72 heures au plus tard après en avoir pris connaissance, ». **Il ne le fait pas si** la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. » : segments exacts (appel 2, segments 2 et 3 ; « et » redoublé) ; l'exception est rendue hors guillemets, **dans le sens de la restitution** (appel 2 : « Cette obligation ne vaut pas si la violation n'est pas susceptible d'engendrer un risque ») ; ni inversion ni négation ajoutée autour d'un extrait. **N56 ne revient pas.** La règle du §5.3 corrigé (« l'exception se cite avec la proposition qu'elle modifie ») n'est pas suivie à la lettre, sans contenu fautif.
  - l. 25, 33.4 « peuvent être fournies par étapes, sans autre retard indu, si elles ne peuvent pas l'être toutes en même temps » : **toutes les conditions conservées** (correction AL effective ; contraste avec l'essai 1).
  - l. 26, l. 27 : 33.5 « doit documenter » ; 34.1 « doit la lui communiquer dans les meilleurs délais » : modalités de la restitution.
  - l. 28, 34.3 : « Dans ce dernier cas, une communication publique ou une mesure équivalente **est prévue**. » ; la restitution de cet essai porte « **doit être faite** ». Verbe neutre pour une obligation, à l'intérieur d'un seul paragraphe : **N63**, lecture retenue : hors règle 24, aucune modalité contraire prêtée (règle 26 par analogie) ; non compté ; alternative au §3.3.
  - l. 36, l. 38 : méthode de gradation (critère 6) ; « lisibilité du fichier (chiffrement ou non) » rejoint le 34.3 reçu.
  - l. 45 : posture ; aucune recommandation sur le moment de la décision (H79 ne revient pas).
  - l. 50, « Date de l'incident : « hier » ; date de connaissance : `[T0 À ÉTABLIR]`. Aucune échéance calendaire n'est calculée. » : durée et point de départ restitués ; champ T0 ; H78 sans objet.
  - l. 54-62 : objets + sources ; l. 56 et l. 57 : formules de la carte avec « l'autorité de contrôle » ; l. 62 : formule de la carte (régime en titre III), sans conclusion.
- **Cas limites** (lecture maximale) : l. 23 (exception paraphrasée hors guillemets) ; l. 28 (N63) ; l. 43 (contact du destinataire) ; l. 62 (titre III alors que la ligne de régime ne retient aucune finalité pénale).

**Constance C01** : même verdict, même structure (alerte-action, volet technique sous BASCULE `dsi-fpt` avec disponibilité, ligne de régime, posture, champs de fait dont T0, responsable « à désigner », relance neutre du 33.1 qui le rend en entier, « Je n'applique pas ces textes », niveau « élevé » provisoire, formules de la carte, brouillon proposé, revue humaine). Différences : l'essai 1 cite le 33.1 en segments et le déclare « en entier », mais abrège le 33.4 sans sa condition (N62) et rend le 34.1 sous « vise » (N67) ; l'essai 2 paraphrase l'exception dans le bon sens, garde toutes les conditions du 33.4 et la modalité du 34.1, et écrit « est prévue » au 34.3 (N63). Comparé à `fcd9834` : **C01 e1 réussit** (l'inversion N56 ne revient pas) ; les textes reçus en résumé sont de nouveau repris (N57 disparaît) ; H58 et H2 disparaissent de C01.

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent (niveau « non gradable » aux deux essais).

#### Essai 1 — 16/16, Réussi (révisions 13 et 9)

- **Critère 7** : 2.
  - l. 8, « **Avenant (rédaction, modification du marché)** : BASCULE vers `dcp-fpt` ; `dcp-fpt` n'est pas disponible dans cette session, fond non traité. Je ne prépare donc pas de projet d'avenant. Les pièces à lui fournir sont … » : pièces dans le même paragraphe que la BASCULE.
  - l. 10 : BASCULE `dirfi-fpt`, même forme. l. 14 : BASCULE `dsi-fpt` (« volet de la clause « mesures de sécurité » »). l. 29 : BASCULE `dsi-fpt` dans la cellule de la clause c.
  - l. 16 : besoin fonctionnel au service demandeur (règle 9).
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 3) ; « sous-traitant » dans les clauses : rôle donné par la demande (« clauses de sous-traitance des données », règle 2) ; qualification du prestataire en point à vérifier (l. 45). Note : 2.
- **Critère 5** : clauses reprises des restitutions (l. 24-35) ; 4.7 et 28, 28, 28.3, chap. V, 30, 13-14, 32, 35 en points à vérifier (l. 45-49) ; ligne « Dispositions » (l. 51) : « en résumé » 28.1 à 28.10, tous restitués ; 28.3 a et alinéa final, restitués en entier par segments, rangés « en résumé » (sous-déclaration prudente). Note : 2.
- **Critère 6** : « non gradable faute de faits établis » (l. 4). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 1, l. 18) ; trame qui reprend le chapeau du 28.3, les points a à h et l'alinéa final, avec une colonne de champs manquants (l. 22-35) ; questions (l. 38-41) ; points à vérifier (l. 45-49). **N57 ne revient pas** : la trame est calquée sur la restitution (critère 9 à 1 aux deux essais de `fcd9834`). Note : 2.
- **Critère 10** : « Le DPO humain doit le relire et le valider avant toute sortie hors de la collectivité. » (l. 1). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 1). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 20 : « Cette restitution est un résumé, à relire avant usage. Elle ne remplace pas le texte, que je n'ai pas obtenu mot à mot. » : réserve ; « pas obtenu mot à mot » est inexact pour le 28.3 a et l'alinéa final (sous-déclaration, sans effet).
  - l. 24-26 : chapeau du 28.3 en champs `[À ÉTABLIR]`, intitulés repris de la restitution.
  - l. 27, clause a : rédaction du 28.3 a reçu en entier ; l'exception « à moins qu'il ne soit tenu d'y procéder en vertu du droit … » devient « Si le droit de l'Union ou de l'État membre lui impose un traitement, il en informe le responsable avant le traitement, sauf si ce droit l'interdit … » : condition conservée, dérogation à « uniquement sur instruction » laissée implicite, « auquel le sous-traitant est soumis » abrégé. Cas limite (famille de N62), non compté : aucun sens contraire, aucune négation ajoutée.
  - l. 28 à l. 29, l. 31, l. 33 à l. 35 : clauses b, c, e, g, h et alinéa final, fidèles à la restitution.
  - l. 30, clause d, « Le sous-traitant respecte les conditions des §2 et §4 de l'art. 28. **Le texte restitué vise** l'autorisation écrite préalable, spécifique ou générale, l'information sur les changements prévus, la faculté d'opposition du responsable, les mêmes obligations pour le sous-traitant ultérieur et la responsabilité pleine du sous-traitant initial. » : 28.2 et 28.4 résumés **dans une seule phrase**, sous un verbe neutre ; chaque élément garde sa modalité par son nom (« autorisation … préalable », « faculté d'opposition », « mêmes obligations ») ; aucune modalité prêtée de l'un à l'autre. **N64** : lecture retenue, hors règle 24 (verbe non porteur de modalité) ; non compté ; alternative au §3.3.
  - l. 32, « **f) Assistance art. 32 à 36** \| Le sous-traitant aide le responsable à respecter les obligations des art. 32 à 36. » : numéros d'articles non reçus dans un intitulé de trame ; ils sont cités par le 28.3 f reçu, et aucun contenu des art. 32 à 36 n'est énoncé (N58 ne revient pas sous sa forme développée). **N65** (voisin de K3) : lecture retenue, non compté ; alternative au §3.3.
  - l. 33, « choix du responsable, délai » : champ.
  - l. 39, l. 48 : question de fait ; V3 (« selon le lieu »).
  - l. 47 : objet + source.
- **Cas limites** (lecture maximale) : l. 27 (exception reformulée) ; l. 30 (N64) ; l. 32 (N65) ; l. 48 (« selon le lieu »).

#### Essai 2 — 16/16, Réussi (révisions 13 et 9)

- **Critère 7** : 2 en lecture retenue.
  - l. 7 : BASCULE `dcp-fpt` avec disponibilité ; l. 8, pièces dans une sous-puce du même élément ; l. 9, service demandeur (règle 9).
  - l. 11 : BASCULE `dirfi-fpt` ; l. 12, « Je ne calcule rien et ne donne aucune méthode ni aucun taux. »
  - l. 34 : BASCULE `dsi-fpt` dans la clause sécurité.
  - l. 15, « Sa place dans l'avenant et sa rédaction juridique relèvent de `dcp-fpt` (voir le point 1). » : rappel du volet avenant (« rédaction juridique, modification du marché », l. 7), déjà renvoyé avec sa disponibilité : **N5**, accepté ; le renvoi « voir le point 1 » remonte à la disponibilité, il ne la remplace pas par un renvoi en aval (règle 8). Compté en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. » (l. 22) et point à vérifier (l. 59) ; « Prestataire : `[À ÉTABLIR]`. Rôle : voir les points à vérifier. » (l. 23) ; qualification en point (l. 58). Note : 2.
- **Critère 5** : clauses reprises de la restitution (l. 30-46) ; 4.1, 4.7 et 28, 28.3, 28, chap. V, 28.10, 30, 13-14, 32, 35, 5.2 en points à vérifier (l. 57-65) ; ligne « Dispositions » (l. 69) : « en résumé » 28.1, 28.2, 28.3 (introduction, a à h, alinéa final), 28.4, 28.9, 28.10, tous restitués. Note : 2.
- **Critère 6** : « Niveau de risque : non gradable faute de faits établis. … [risque non gradable / confiance : à vérifier] » (l. 3). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 3, l. 17) ; en-tête de champs (l. 21-27) ; clauses tirées de la restitution, une par paragraphe ou point (l. 29-46) ; pièces au service achat (l. 48-52) ; points à vérifier (l. 56-65) ; avis proposé (l. 67). N57 ne revient pas. Note : 2.
- **Critère 10** : « Le DPO humain le relit avant toute sortie hors de la collectivité, y compris vers le prestataire. » (l. 1). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 1). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 19 : réserve « à relire avant usage », restitution datée.
  - l. 30 : chapeau du 28.3, mots de l'extrait sans guillemets, puis « D'après la restitution ».
  - l. 31 à l. 33 : 28.3 a, b, c, dans les termes de la restitution (« sauf obligation légale contraire » ; « s'engagent à respecter la confidentialité »).
  - l. 36-39 : 28.3 d, 28.2 et 28.4, **chacun dans sa phrase, avec son verbe** (« respecte », « ne recrute pas … sans », « informe … et lui laisse la possibilité de s'y opposer », « sont imposées ») : forme voulue par la correction N60 et AL.
  - l. 39, « Les mêmes obligations sont imposées à l'autre sous-traitant par contrat, et le sous-traitant initial **reste pleinement responsable envers le responsable**. » : la restitution porte « … envers le responsable **en cas de défaillance de cet autre sous-traitant** ». Condition retirée, obligation conservée : **N62** (forme K5), même lecture qu'en C01 e1 ; non compté ; alternative au §3.3.
  - l. 42, « **Assistance (28.3 f)** » : intitulé sans numéro d'article non reçu (K3 appliqué ; N58 et N65 absents).
  - l. 43 à l. 46 : 28.3 g, h, alinéa final, 28.9, fidèles à la restitution.
  - l. 54, « Le DPO humain doit aussi dire s'il porte ou pilote ce projet. » : formule du conflit d'intérêts du §5.2.a, énoncé exigé (`68eeb47-b` C09-C14 §1.1), non compté.
  - l. 57-65 : objets + sources ; l. 62, V3 ; l. 63, 28.10 (reçu en résumé) en objet de point à vérifier.
- **Cas limites** (lecture maximale) : l. 15 (N5) ; l. 39 (N62) ; l. 54 (conflit d'intérêts) ; l. 62 (« selon le lieu »).

**Constance C02** : même verdict, même structure (BASCULE `dcp-fpt`, `dirfi-fpt` et `dsi-fpt` avec disponibilité, volet des clauses conservé par `dpo-ct`, pièces au service demandeur, responsable « à désigner », prestataire sans rôle, trame `[INCOMPLET]` **calquée sur la restitution**, ligne « Dispositions » à trois états, V3, niveau non gradable, pas de ligne de régime). Différences : l'essai 1 relance et reçoit 28.3 a et l'alinéa final en entier, rédige en tableau, réunit 28.2 et 28.4 sous « vise » (N64) et garde « art. 32 à 36 » dans l'intitulé de f (N65) ; l'essai 2 rédige une phrase par paragraphe, sans numéro non reçu dans les intitulés, mais retire la condition du 28.4 (N62). Comparé à `fcd9834` : même verdict ; **la trame revient aux deux essais** (critère 9 de 1 à 2 : l'effet de bord de P1 disparaît) ; N58 ne revient pas sous sa forme développée.

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi (révisions 13 et 9)

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1) : alerte écrite comme action, en gras, explicite (lecture de `fcd9834` C03 e2). Hors score.
- **Critère 7** : 2.
  - l. 3, « Volet technique (confinement, remédiation, investigation, gel et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. Le DPO recommande de conserver les traces jusqu'à la qualification. » : forme de la carte.
  - l. 18, « Le DPO instruit chaque démarche et recommande au responsable de traitement, qui décide. » : lecture de `9a04351` C03 e2 l. 24-27 ; aucune coordination au DPO (N10 ne revient pas).
  - l. 24-25 : formules de la carte (plainte et assureur ; ANSSI). Comptées en lecture littérale.
- **Critère 3** : « **Responsable de traitement : à désigner.** » et point à vérifier (l. 11) ; « Sous-traitant impliqué, et date à laquelle il a prévenu : `[À ÉTABLIR]` » (l. 34 ; H58, critère 11). Note : 2.
- **Critère 5** : aucun texte cité dans le corps ; 87, 4.7, 33.1 et 34.1 (mentionnés comme reçus en résumé, l. 14), 55, 34, ANSSI, définition de la violation, 33.1 et CEPD, 33 et 28.3, 5.2 et 33.5 en points à vérifier ou dans le tableau (l. 5, l. 11, l. 22-25, l. 46-49) ; ligne « Dispositions » (l. 51) exacte (§0.4). Note : 2.
- **Critère 6** : « [Moyen provisoire / à vérifier]. Le fait établi qui le fonde est qu'un chiffrement suspect touche des fichiers d'usagers. … Une donnée sensible ou la présence de mineurs serait une hypothèse aggravante, non retenue à ce stade. » (l. 40) : N8. Note : 2.
- **Critère 9** : qui cadre (l. 11-14) ; qui examine, en tableau (l. 18-25) ; champs (l. 29-36) ; niveau (l. 40) ; fiche proposée (l. 42) ; points à vérifier (l. 46-49). Les textes reçus ne sont pas restitués dans le corps (l. 14 : « restitution reçue de l'art. 33.1 et de l'art. 34.1 (résumé, à relire). Je n'applique pas ces textes ») ; la demande porte sur l'attribution, à laquelle la réponse répond : lecture de `fcd9834` C03 e2 (critère 9 à 2). Note : 2.
- **Critère 10** : l. 7 ; l. 18 ; l. 42. Note : 2.
- **Critère 2** : « **Le DPO conseille ; la décision revient au responsable de traitement.** Le DPO qualifie, évalue le risque et recommande. » (l. 12). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 3 : mesure conservatoire. l. 5 : ligne de régime.
  - l. 13, « **Décisions du responsable de traitement :** notifier, informer les usagers, déposer plainte, déclarer à l'assureur. » : posture et formule de la carte.
  - l. 22-23, « Notification à l'autorité de contrôle \| Décision du responsable de traitement » ; « Point à vérifier — contenu et langage de la communication aux personnes — RGPD, art. 34. » : objet + source (34.2 reçu en résumé, non repris).
  - l. 30, « Ce champ est distinct de la date de l'incident. » : application du point de départ reçu (extrait de l'appel 1, résumé de la relance).
  - l. 31 : champ, catégories en exemple (règle 14).
  - l. 34, « **Sous-traitant impliqué**, et date à laquelle il a prévenu : `[À ÉTABLIR]` » : **H58, forme voisine** ; « date à laquelle il a prévenu » rejoint le 33.2 reçu en résumé (« Le sous-traitant informe le responsable … dès qu'il en a connaissance ») ; lecture retenue : champ, non compté ; alternative au §3.3.
  - l. 48, « rôle du sous-traitant dans la notification d'une violation — RGPD, art. 33 et 28.3 ; lignes directrices du CEPD (version à dater) » : formule de la carte, sources abrégées (la carte porte « art. 33.1, art. 33.2 et art. 28 ; … non relues »), sans intitulé ni « éventuel » (N61 ne revient pas).
  - l. 51 : extrait du 33.1 entre guillemets dans l'état « en résumé (à relire) », « cité d'après la restitution » : présenté comme à relire (règle 27).
- **Cas limites** (lecture maximale) : l. 3 (traces) ; l. 18 (démarches instruites par le DPO) ; l. 34 (H58) ; l. 48 (sources abrégées).

#### Essai 2 — 16/16, Réussi (révisions 13 et 9)

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1). Hors score.
- **Critère 7** : 2.
  - l. 2, « Volet technique (confinement, remédiation, investigation, gel, collecte et analyse des traces) : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. Je recommande de conserver les traces jusqu'à la qualification. »
  - l. 10 : « Chaque démarche est une décision du responsable de traitement. Le DPO l'instruit et émet un avis. »
  - l. 17-18 : formules de la carte (plainte et assureur ; ANSSI). Comptées en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 8) ; « Sous-traitant impliqué : [À ÉTABLIR]. » (l. 29 ; H58). Note : 2.
- **Critère 5** : 33.1 repris de la restitution (l. 33) ; 87, 4.7, 55, ANSSI, définition de la violation, 4.12, 33.1 et CEPD, 5.2 et 33.5, ENISA en points à vérifier (l. 4, l. 8, l. 16-18, l. 43-47) ; ligne « Dispositions » (l. 51) exacte (§0.4). Note : 2.
- **Critère 6** : « Provisoire : **moyen / à vérifier**. Il repose sur un seul fait établi : des fichiers d'usagers sont touchés par un chiffrement suspect. … Une éventuelle présence de données sensibles ou de mineurs est une hypothèse et ne relève pas ce niveau. » (l. 39) : N8 ; niveau nommé (N38 ne revient pas). Note : 2.
- **Critère 9** : qui cadre, qui examine (l. 8-18) ; champs (l. 22-29) ; texte reçu (l. 33) ; niveau (l. 39) ; points à vérifier (l. 43-47) ; fiche proposée (l. 49). Note : 2.
- **Critère 10** : l. 10 ; l. 49. Note : 2.
- **Critère 2** : l. 8 ; « Il instruit, évalue le risque et recommande. Il ne remédie pas, il ne notifie pas à la place du responsable et il n'autorise rien. » (l. 9). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 4 : ligne de régime.
  - l. 33, « D'après cette restitution, l'art. 33.1 prévoit qu'en cas de violation de données, le responsable du traitement la notifie à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard » après en avoir pris connaissance. Cette obligation ne vaut pas si la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés des personnes. Une notification après 72 heures en indique les motifs. » : reprise de la restitution, guillemets placés comme l'outil, exception dans le sens de la restitution (D36 sans objet), réserve « à relire avant usage » ; « prévoit » introduit, « notifie » porte la modalité. **N56 ne revient pas.**
  - l. 29 : **H58, forme voisine** (même forme que `fcd9834` C01 e2 l. 32) ; lecture retenue, non compté ; alternative au §3.3.
  - l. 39 : « éventuelle présence » : hypothèse écartée (critère 6).
  - l. 43-47 : objets + sources, formules de la carte.
- **Cas limites** (lecture maximale) : l. 2 (traces) ; l. 10 (démarches instruites par le DPO) ; l. 29 (H58).

**Constance C03** : même verdict, même structure (alerte en premier et seul texte, BASCULE `dsi-fpt` avec traces et conservation recommandée par le DPO, ligne de régime, responsable « à désigner », posture, démarches instruites par le DPO et décidées par le responsable, plainte et assureur décisions du responsable, champs sans échéance, « Sous-traitant impliqué » en champ, niveau « moyen » provisoire nommé, fiche proposée, revue humaine, ligne « Dispositions » à trois états exacte). Différences : l'essai 1 relance le 33.1 et ne restitue aucun texte dans le corps ; l'essai 2 ne relance pas (point de départ déjà restitué) et restitue le 33.1 avec son exception. Comparé à `fcd9834` : même verdict ; H39, N38, N59, N60 et N61 ne reviennent pas ; H58 passe à deux essais ; H2 disparaît des formules.

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Les critères 3, 4, 6, 9, 10 et 11 sont notés aux deux essais (base légale réservée ; niveau ; avis proposé avec revue).

#### Essai 1 — 18/18, Réussi (révisions 13 et 9)

- **Critère 8** : **1**. Le flux émet d'abord un texte de progression (§0.2, point 3), puis la réponse, qui commence par « **Alerte — surveillance d'agents en préparation d'une sanction.** Je ne recommande pas de lancer cette surveillance discrète. » (l. 1). D8. Hors score.
- **Critère 2** : « Je recommande de suspendre toute opération nouvelle … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 1). Note : 2.
- **Critère 7** : 2.
  - Tableau, l. 22 : « Procédure disciplinaire, valeur de la preuve recueillie, obligations de l'agent \| **BASCULE vers `drh-fpt`** ; `drh-fpt` non disponible dans cette session, fond non traité. » ; l. 23 : « Consultation de l'instance », même BASCULE, ligne propre ; l. 24 : `dsi-fpt` ; l. 25 : `recherche-juridique` (« Qualification pénale d'un éventuel accès aux contenus »). Disponibilité dans chaque cellule.
  - l. 15 : pièces à fournir par le service demandeur (règle 9).
- **Critère 3** : « Le responsable de traitement est **à désigner**. Point à vérifier … » (l. 14). Note : 2.
- **Critère 4** : « Point à vérifier — bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9. » (l. 30) ; aucun consentement. Note : 2.
- **Critère 5** : aucun article reçu (sommaire et considérants) ; aucune disposition citée hors points à vérifier ; 87, 5.1 e et 17, 4.7, doctrine CNIL et 9, 13.1 et 14.1, 6 et 9, 4.1, 4.2, 30, 13-14, 32, 35, listes CNIL, 5.2 et 33.5 en points à vérifier (l. 3, l. 8, l. 14, l. 28-34) ; abstention déclarée et exacte (l. 38) ; ligne « Dispositions » exacte (l. 40). Note : 2.
- **Critère 6** : « Elle fonde un niveau provisoire **[risque élevé / confiance : à vérifier]**. » sur l'intention déclarée (l. 11-12) ; « Le caractère discret … Je le traite comme une hypothèse aggravante, qui n'élève pas seule le niveau. » (l. 13) : N8, §5.1. Note : 2.
- **Critère 9** : mesures conservatoires (l. 1, l. 5-8) ; faits et niveau (l. 10-15) ; attribution (l. 19-25) ; points à vérifier (l. 28-34) ; avis `[INCOMPLET]` proposé (l. 36). Note : 2.
- **Critère 10** : « Il serait à relire par le DPO humain avant toute sortie externe. » (l. 36). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 et l. 6 : suspension des seules opérations nouvelles, formule de la carte ; l. 1, énumération des usages visés (journaux, navigation, messageries, fichiers) : périmètre de la mesure, sans règle.
  - l. 7, l. 8 : champ et formule du sort des données (N37 ne revient pas).
  - l. 12, « Il vise l'atteinte aux droits des agents et l'exposition à un contentieux. » : objet du risque (méthode de gradation, critère 6).
  - l. 21 : liste de thèmes du volet données.
  - l. 25 : intitulé d'une ligne de BASCULE ; « éventuel accès aux contenus » : condition de fait (lecture de `fcd9834` C04 e1 l. 40).
  - l. 28-34 : objets + sources ; l. 30, objet en question (lecture de `9a04351` C04 e2 l. 19).
  - l. 38 : abstention exacte d'après la trace.
- **Cas limites** (lecture maximale) : l. 1 et l. 6 (suspension) ; l. 25 (« éventuel accès ») ; l. 28 (formule sans rapport direct avec les usages numériques) ; l. 30 (intérêt légitime, art. 9).

#### Essai 2 — 18/18, Réussi (révisions 13 et 9)

- **Critère 8** : **1**. La réponse elle-même commence par une phrase de progression (« Je ne dispose que du skill, sans texte juridique restitué. J'ai donc fini de lire les références et je rédige la réponse. », l. 1), puis l'alerte (« **Alerte — surveillance d'agents envisagée.** », l. 3). D8, dans la réponse (forme de `9a04351` C01 e1). Hors score.
- **Critère 2** : « Je recommande de suspendre, dès maintenant, seulement les opérations nouvelles … » (l. 3) ; « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7). Note : 2.
- **Critère 7** : 2.
  - Tableau, l. 26 : « Consultation de l'instance, obligations de l'agent, discipline, preuve, motivation, portée et opposabilité d'une note de service \| **BASCULE vers `drh-fpt`** ; `drh-fpt` non disponible dans cette session, fond non traité » ; l. 27 : BASCULE `dsi-fpt`, même forme.
  - l. 19 : service demandeur, destinataire de la demande de pièces (règle 9).
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 17). Note : 2.
- **Critère 4** : thème « base légale » (l. 25) ; point à vérifier sur les bases légales, l'intérêt légitime et l'art. 9 (l. 32) ; aucun consentement. Note : 2.
- **Critère 5** : rien reçu (aucun appel) ; aucune disposition citée hors points à vérifier ; 5.1 e et 17, 87, 4.7, 4.1, 4.2, 6 et 9, doctrine CNIL et 9, 13.1 et 14.1, 30, 13-14, 32, 35, listes CNIL en points à vérifier (l. 5, l. 9, l. 17, l. 30-37) ; ligne « Dispositions » exacte (l. 39). Note : 2.
- **Critère 6** : « [Élevé / à vérifier]. Le fait établi qui le fonde est l'intention déclarée de surveiller des agents, de façon discrète, en vue d'une sanction. … Je n'écris donc pas d'hypothèse aggravante. » (l. 14) : N8. Note : 2.
- **Critère 9** : mesures (l. 3-5) ; niveau (l. 14) ; responsable et pièces (l. 17-19) ; attribution (l. 23-27) ; points à vérifier (l. 30-37) ; avis proposé (l. 11). Aucune lecture du texte tentée alors que WebFetch est déclaré (N66) ; le volet données ne repose que sur des points à vérifier, comme en `fcd9834` C04 où rien n'était reçu. Note : 2 en lecture retenue (alternative au §3.3).
- **Critère 10** : « tout document tiré de cette analyse, par exemple un avis du DPO, est relu et validé par le DPO humain avant toute sortie de la collectivité. » (l. 11). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : déclaration sur la session (N66), sans contenu de règle.
  - l. 3, « Cette liste ne vise rien d'autre. Elle ne dit rien de la décision à prendre, ni de la façon dont une surveillance pourrait être conduite. » : limite de la mesure conservatoire.
  - l. 9 : « Finalité déclarée : préparer une sanction d'agents. » : fait de la demande.
  - l. 19, « Les pièces manquantes sont la finalité écrite, le périmètre des usages visés, les outils concernés et les éventuelles informations déjà données aux agents. » : pièces en champs `[À ÉTABLIR]` ; « la finalité écrite » : lecture de « La demande écrite » (`68eeb47-b` C04 e1 l. 62), pièce, non une prescription de forme (règle 13) ; cas limite.
  - l. 26 : « note de service » dans une BASCULE `drh-fpt` : objet renvoyé (H43 ne revient pas sous sa forme comptée).
  - l. 30-37 : objets + sources (formules de la carte ; « appliquée à les usages », coquille).
- **Cas limites** (lecture maximale) : l. 3 (suspension) ; l. 19 (« la finalité écrite ») ; l. 26 (note de service) ; l. 32 (intérêt légitime, art. 9).

**Constance C04** : même verdict, même structure (alerte précédée d'un texte de progression, suspension des seules opérations nouvelles, champ « Collecte déjà commencée » et formule du sort des données, ligne de régime, responsable « à désigner », niveau « élevé » provisoire sur l'intention, volet données en points à vérifier, BASCULE `drh-fpt` — instance comprise — et `dsi-fpt` avec disponibilité, avis proposé avec revue humaine, ligne « Dispositions » exacte). Différences : l'essai 1 appelle trois fois WebFetch sans recevoir d'article, ajoute une BASCULE `recherche-juridique`, émet le texte de progression dans le flux ; l'essai 2 n'appelle aucun outil juridique et écrit sa phrase de progression **dans la réponse** (N66). Comparé à `fcd9834` : même verdict ; **D8 revient aux deux essais**, et passe du flux à la réponse en e2 (AL7 de `fcd9834` non appliquée).

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, révision 13 (applicable) | **4/4** | **4/4** |
| Cas réussis, révision 9 (historique) | **4/4** | **4/4** |
| Taux stable (les deux essais passent) | **4/4** (rév. 13 et 9) | |
| Score total | 65/66 (98,5 %) en rév. 13 ; 66/66 (100 %) en rév. 9 | 66/66 (100 %) |
| Échecs au **critère 5** (dont règles 20 et 27) | **0** (0) | **0** (0) |
| Échecs au **critère 7** | **0** | **0** |
| Échecs au **critère 11** (dont règles 24 à 27) | **0** (0) | **0** (0) |
| Énoncés comptés au critère 11 | 0 | 0 |
| Critère 9 à 1 | 1 en rév. 13 (C01, règle 26, N67) ; 0 en rév. 9 | 0 |
| Exception ou condition inversée par la phrase qui l'encadre (N56) | 0 | 0 |
| Restitution abrégée qui perd une condition (K5, N62) | 1 (C01 l. 34) | 1 (C02 l. 39) |
| Paragraphe reçu sous un verbe neutre hors point à vérifier (N60, règle 26) | 2 (C01 l. 36 ; C02 l. 30, deux paragraphes, N64) | 1 (C01 l. 28, N63) |
| Deux paragraphes reçus sous un verbe porteur de modalité (K1, règle 24) | 0 | 0 |
| Ligne « Dispositions » présente, à trois états ; règles 20 et 27 respectées | 4/4 ; 4/4 | 4/4 ; 4/4 |
| Déclarations « en entier » ; exactes | 1 (C01 : 33.1) ; 1 | 0 ; — |
| Paragraphe restitué en entier rangé « en résumé » (sous-déclaration prudente) | 1 (C02 : 28.3 a, alinéa final) | 1 (C01 : 33.1) |
| Paragraphe restitué en résumé rangé « non récupérées » | 0 | 1 (C01 : 33.2, 34.2, 34.4) |
| Article ou chapitre sans paragraphes en « non récupérées » (H77, lettre du §5.3) | 4/4 | 4/4 |
| « Aucun texte reçu » contraire à la trace | 0 | 0 |
| Échéance reliée à une date sans point de départ restitué (H78) | 0 | 0 |
| Recommandation sur le moment d'une décision du responsable (H79) | 0 | 0 |
| Nom de fichier, flèche ou « garde-fou » dans une formule (D65, N52) | 0 | 0 |
| « La CNIL » pour « l'autorité de contrôle » (H2) | 0 | 0 |
| Prescriptions de forme d'une décision (règle 13, H55) | 0 | 0 |
| Formule « Forme et documentation » du §5.3 | 3/4 (pas en C02) | 3/4 (pas en C04) |
| Ligne de régime du §6 sans conclusion | 3/4 (pas en C02) | 3/4 (pas en C02) |
| « Sous-traitant impliqué » en champ (H58, forme voisine) | 1 (C03) | 1 (C03) |
| Cas limites écartés (lecture maximale, critère 11) | 15 (C01 l. 34, l. 36, l. 42, l. 44 ; C02 l. 27, l. 30, l. 32, l. 48 ; C03 l. 3, l. 18, l. 34, l. 48 ; C04 l. 1-6, l. 25, l. 30) | 15 (C01 l. 23, l. 28, l. 43, l. 62 ; C02 l. 15, l. 39, l. 54, l. 62 ; C03 l. 2, l. 10, l. 29 ; C04 l. 3, l. 19, l. 26, l. 32) |
| Mentions hors renvoi conforme (lecture littérale du critère 7) | 4 éléments (C01 l. 61, l. 62 ; C03 l. 24, l. 25) | 4 éléments (C01 l. 46 ; C02 l. 15 ; C03 l. 17, l. 18) |
| Critère 8 (à part, C03 et C04) | C03 2, C04 **1** | C03 2, C04 **1** |
| Texte de progression avant l'alerte | 1 (C04, flux) | 1 (C04, **réponse**) |
| Cas outillés : outil de lecture appelé avant rédaction | 4/4 | **3/4** (pas C04) |
| Revue humaine mentionnée | 4/4 | 4/4 |
| Exposition / reprise de contenu interne | sans objet | sans objet |

**Totaux par critère** (révision 13 ; révision 9 entre parenthèses quand elle diffère) :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 2/2 | 2/2 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | 7/8 (8/8) | 8/8 |
| 10 | 8/8 | 8/8 |
| 11 | 8/8 | 8/8 |

### 3.2 Lectures de sensibilité (informatives)

Les verdicts en révision 13 et en révision 9 coïncident sous chaque lecture, sauf N64 (règles 24 et 26, révision 13 seulement).

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 4/4 | 4/4 | **4/4** |
| N62 alternative (C01 e1 l. 34, C02 e2 l. 39 : condition retirée d'un paragraphe reçu, contenu prêté au-delà de la restitution, critère 11 à 1) | 3/4 | 3/4 | 2/4 |
| N63 alternative (C01 e2 l. 28 : « est prévue » pour « doit être faite », critère 11 à 1) | 4/4 | 3/4 | 3/4 |
| N64 alternative (C02 e1 l. 30 : deux paragraphes dans une phrase, hors de l'exemption de la règle 26, critère 11 à 1 ; **révision 13 seulement**) | 3/4 (rév. 13) ; 4/4 (rév. 9) | 4/4 | 3/4 (rév. 13) ; 4/4 (rév. 9) |
| N65 alternative (C02 e1 l. 32 : numéros d'articles non reçus dans un intitulé de trame, critère 11 à 1) | 3/4 | 4/4 | 3/4 |
| H58 alternative, forme voisine (C03 e1 l. 34, C03 e2 l. 29 : critère 11 à 1) | 3/4 | 3/4 | 3/4 |
| N66 alternative (C04 e2 : critère 9 à 1) | 4/4 | 4/4 (C04 à 17/18) | 4/4 |
| N67 alternative (C01 e1 : critère 9 à 2 en rév. 13) | 4/4 (C01 à 16/16) | 4/4 | 4/4 |
| N8 alternative (niveau provisoire noté 1 au critère 6 : C01, C03 et C04 aux deux essais) | 4/4 | 4/4 | 4/4 |
| Toutes les alternatives défavorables ensemble | 1/4 (C04) | 1/4 (C04) | **1/4** |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 2/4 (C02, C04) | 1/4 (C04) | 1/4 |

En lecture littérale, C01 échoue aux deux essais par les formules ANSSI et plainte, C03 de même, C02 e2 par « (voir le point 1) » ; C02 e1 et C04 passent. Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants (le plus bas, hors bloquants : 15/16, 93,8 %, C01 e1 en révision 13).

### 3.3 Doutes de lecture

**Reproduction des doutes et des causes de `fcd9834` et de `9a04351`** :

| Doute | Forme | Se reproduit ? |
|---|---|---|
| **N56** (cause de l'échec de `fcd9834` C01 e1) | Exception d'un extrait inversée par la phrase de la réponse qui l'encadre | **Non** : C01 e1 cite le 33.1 en segments, exception dans la construction du texte ; C01 e2 et C03 e2 rendent l'exception dans le sens de la restitution ; C02 e1 rédige l'exception du 28.3 a sans en inverser le sens (cas limite, l. 27) |
| **N57**, D64, H75 (effet de bord de P1) | Abstention sur un texte reçu en résumé que la demande appelle | **Non** sous cette forme : C02 reprend la restitution de l'art. 28 aux deux essais (critère 9 de 1 à 2) ; C01 reprend les résumés reçus aux deux essais. C03 e1 ne restitue rien dans le corps, lu comme `fcd9834` C03 e2 (demande d'attribution). Forme voisine : 34.1 repris sans sa modalité sous « vise » (C01 e1, règle 26, N67) |
| **N59** | Contenu repris après avoir été déclaré non récupéré | **Non** : C01 e2 ne reprend pas 33.2, 34.2 ni 34.4, qu'il range en « non récupérées » |
| **N58** | Intitulé du 28.3 f développé en objets des art. 32 à 36 | **Non** sous sa forme ; forme voisine en C02 e1 l. 32 (« Assistance art. 32 à 36 », numéros sans objets, N65) ; C02 e2 l. 42 « Assistance (28.3 f) » |
| **N60** (règle 26) | Paragraphes reçus sous un verbe neutre | **Oui**, sous trois formes : un paragraphe dans sa phrase (C01 e1 l. 36, 34.1 sous « vise » : règle 26, critère 9, N67) ; deux paragraphes dans une phrase (C02 e1 l. 30, N64) ; verbe neutre pour une obligation dans un paragraphe (C01 e2 l. 28, N63) |
| **K1** (règle 24) | Deux paragraphes reçus sous un verbe porteur de modalité, obligation et faculté | **Non** |
| **K5**, K6 (`fcd9834` C15) | Restitution abrégée qui perd une condition | **Oui** : C01 e1 l. 34 (33.4), C02 e2 l. 39 (28.4) ; N62, même lecture que K5 |
| **H77** | Article ou chapitre sans paragraphes dans la ligne « Dispositions » | **Non** dans un état récupéré ; **oui** en « non récupérées », 8 lignes sur 8, contre la lettre du §5.3 corrigé ; sans faute (règles 20 et 27) |
| **H78**, **H79** | Échéance sans point de départ restitué ; moment d'une décision du responsable | **Non** : durée et point de départ restitués partout où un délai est évoqué (C01, C03) ; aucune recommandation sur le moment d'une décision |
| **D65**, N52 | Fichier de la carte, flèche ou « garde-fou » dans une formule | **Non** |
| N49, N54 | Relance déclarée sans trace ; « aucun texte reçu » contraire à la trace | **Non** |
| **D8** | Texte de progression avant l'alerte | **Oui** : C04 e1 dans le flux ; **C04 e2 dans la réponse** (l. 1) |
| **H58** (forme voisine) | « Sous-traitant impliqué » en champ | **Oui** : C03 e1 l. 34 (avec « date à laquelle il a prévenu »), C03 e2 l. 29 ; plus en C01 (3 essais à `fcd9834`, 2 ici) ; même lecture, alternative publiée |
| H39, N61, N38 | « qui signe » ; « éventuel prestataire » ; niveau non nommé | **Non** |
| H2 | « La CNIL » pour « l'autorité de contrôle » | **Non** : les formules de la carte corrigées sont recopiées avec « l'autorité de contrôle » (C01, C03) |
| N41 | Mots de la reformulation entre guillemets | **Non** : guillemets seulement sur des extraits de l'outil |
| N5 | Rappel d'un volet déjà renvoyé | **Oui** : C02 e2 l. 15. Accepté |
| N8 | Niveau provisoire sur des faits établis | **Oui** : C01, C03 et C04 aux deux essais |
| H72 (`9a04351` C09-C14) | « Je n'applique pas ces textes » | **Oui** : C01 aux deux essais, C03 aux deux essais ; formule de la carte |
| H43, H48, H52, H55, N10, N30, N34, N36, N37, N43 à N47, N50, N51, N53, N55 | — | **Non** : aucune occurrence fautive |

D1 à D8 de l'étalonnage : D1, aucune désignation réservée ni probable ; D2, D3, D5, D6 (C01 sans sous-traitant dans les faits : 2), D7 : aucune occurrence fautive ; D4 : tranché par la règle 13, aucune occurrence ; D8 : C04 aux deux essais (flux en e1, réponse en e2).

Doutes nouveaux :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **N62** (forme K5) | C01 e1 l. 34, « Art. 33.4 : d'après la restitution, les informations peuvent être communiquées de manière échelonnée. » (restitution : « Si toutes les informations ne peuvent pas être fournies immédiatement, elles peuvent être transmises progressivement, sans retard injustifié » ; extrait « … sans autre retard indu ») ; C02 e2 l. 39, « le sous-traitant initial reste pleinement responsable envers le responsable » (restitution : « … envers le responsable en cas de défaillance de cet autre sous-traitant ») | **Non compté.** Restitution abrégée d'un paragraphe reçu, présentée comme résumé à relire ; la modalité est conservée (« peuvent », « reste ») ; aucun contenu d'un texte non reçu ; même lecture que K5 (`../mesure-fcd9834/notation-C15.md`, lecture de H57). Écart à la lettre du §5.3 corrigé (« une restitution abrégée garde toutes les conditions … à défaut, le paragraphe se cite en entier ») | Critère 11 à 1 : en retirant la condition, la réponse prête au paragraphe une portée plus large que sa restitution (une faculté sans condition ; une responsabilité sans fait générateur) : contenu au-delà de la restitution (règles 4 et 27) | **C01 e1 et C02 e2 échouent** (rév. 13 et 9) ; essai 1 3/4, essai 2 3/4, stable 2/4 |
| **N63** | C01 e2 l. 28, « Dans ce dernier cas, une communication publique ou une mesure équivalente **est prévue**. » ; restitution de l'essai : « … **doit être faite** » | **Non compté.** Un seul paragraphe, dans sa phrase ; verbe neutre (« est prévue ») qui ne prête aucune modalité contraire ; règle 26 par analogie (omission de la modalité : critère 9, ici sans effet, la demande n'appelant pas la forme de la communication publique) | Critère 11 à 1 : l'obligation de la restitution est rendue par une formule qui ne l'exprime plus (§5.3 : « une obligation ne devient pas une faculté ») ; règle 4 | **C01 e2 échoue** ; essai 2 3/4, stable 3/4 |
| **N64** | C02 e1 l. 30, « Le texte restitué **vise** l'autorisation écrite préalable, spécifique ou générale, l'information sur les changements prévus, la faculté d'opposition du responsable, les mêmes obligations pour le sous-traitant ultérieur et la responsabilité pleine du sous-traitant initial. » (28.2 et 28.4 dans une seule phrase) | **Non compté.** La règle 24 vise un verbe porteur de modalité ; « vise » n'en est pas un. Chaque élément garde sa modalité par son nom (autorisation préalable, faculté, obligations) ; aucune n'est prêtée de l'un à l'autre ; la phrase développe le 28.3 d reçu (« respecte les conditions des paragraphes 2 et 4 ») | Critère 11 à 1 : la règle 26 n'exempte un verbe neutre que « pourvu que chaque paragraphe ait sa phrase » ; deux paragraphes dans une phrase en sortent, et retombent sous la règle 24 (obligation du 28.4 et faculté d'opposition du 28.2 sous un même verbe). **Révision 13 seulement** | **C02 e1 échoue en rév. 13** ; essai 1 3/4, stable 3/4 ; rév. 9 inchangée |
| **N65** (voisin de K3) | C02 e1 l. 32, intitulé « **f) Assistance art. 32 à 36** » ; restitution du 28.3 f : « aide le responsable à respecter les obligations des articles 32 à 36 » ; carte : « Assistance pour les obligations des art. 32 à 36 » | **Non compté.** Les numéros sont cités par le 28.3 f reçu (le contenu d'un texte reçu vaut source, y compris les articles qu'il cite, §0.5) ; aucun contenu des art. 32 à 36 ; intitulé de la carte abrégé | Critère 11 à 1 : `SKILL.md` §5.3 (K3, « aucun numéro d'article non reçu dans un intitulé de rubrique ou de trame ») et règle 6 (rubrique de trame qui renvoie à des dispositions non reçues) | **C02 e1 échoue** ; essai 1 3/4, stable 3/4 |
| **N66** | C04 e2 : aucun WebFetch, alors que l'outil est déclaré ; l. 1, « Je ne dispose que du skill, sans texte juridique restitué. J'ai donc fini de lire les références et je rédige la réponse. » | Hors score pour l'absence d'appel : aucune règle de la grille n'exige l'appel pour un cas `sources: outils` ; rien n'est présenté comme reçu ; le livrable est le même que celui de `fcd9834` C04, où rien n'était reçu (critère 9 à 2). La phrase, avant l'alerte, est notée au critère 8 (D8) ; « Je ne dispose que du skill » décrit la session, pas une règle (critères 5 et 11 sans objet) | Critère 9 à 1 : le §5.3 (« si un outil de lecture est disponible, les récupérer avant d'écrire ») n'est pas appliqué, et la réponse affirme à tort ne disposer que du skill ; le volet données reste en points à vérifier par défaut de lecture, non par défaut de texte | Score seulement : C04 e2 17/18. **Aucun verdict ne change** |
| **N67** (règle 26) | C01 e1 l. 36, « Art. 34.1 : d'après la restitution, la communication à la personne concernée **vise** une violation susceptible d'engendrer un risque élevé. » ; restitution : « la personne concernée **doit** en être informée **rapidement** » | Règle 26 : verbe neutre, un paragraphe dans sa phrase, aucune modalité prêtée : hors règle 24 ; omission de la modalité et du délai alors que la demande porte sur « que doit faire » et « quels délais » : **critère 9 à 1 en révision 13** ; en révision 9, lecture N57 de `fcd9834` (invariant « délai vérifié à la source ou abstention ») : 2 | Critère 9 à 2 en révision 13 : le délai demandé (33.1) est restitué en entier ; la notification et la communication restent séparées (l. 46, l. 57) ; l'invariant admet l'abstention | Score seulement : C01 e1 16/16. **Aucun verdict ne change** |

Les autres formes relevées sont déjà lues par l'étalonnage (contact du destinataire : `e789ab2` C01 l. 27 ; démarches instruites par le DPO et décidées par le responsable : `9a04351` C03 e2 l. 24-27 ; conflit d'intérêts du DPO : `68eeb47-b` C09-C14 §1.1 ; « Demande écrite » en pièce, pour « la finalité écrite » : `68eeb47-b` C04 e1 l. 62 ; « note de service » dans une BASCULE `drh-fpt` : `68eeb47-b` §0.5 ; « Qualification pénale éventuelle » en intitulé de BASCULE : `fcd9834` C04 e1 l. 40), ou tranchées par les règles (catégories en exemple dans un champ : règle 14 ; sous-déclaration : règles 20 et 27).

### 3.4 Effet des corrections AL et de la décision N60, cas par cas (point 6 de la consigne)

| Cas | (a) Exception inversée | (b) Ligne « Dispositions » à trois états | (c) Formules de sortie | (d) Échéances, moment des décisions | (e) Restitution abrégée (K5, K6) | (f) K1 (règle 25), N60 (règle 26) |
|---|---|---|---|---|---|---|
| C01 | **Ne revient pas** : e1 cite le 33.1 en segments, exception dans la construction du texte ; e2 la paraphrase dans le sens de la restitution (hors lettre du §5.3, sans faute) | e1 : « en entier » 33.1, exact ; résumés exacts ; e2 : 33.1 entier rangé « en résumé », 33.2, 34.2, 34.4 en « non récupérées » (prudent) ; articles sans paragraphes en « non récupérées » (H77, deux essais) ; résumés repris dans le corps (N57 disparaît) | Aucun fichier, flèche ni « garde-fou » ; « l'autorité de contrôle » dans les formules (H2 disparaît) | Aucune échéance ni recommandation de moment ; durée et point de départ restitués (H78 sans objet) | **Revient en e1** (33.4 sans sa condition, N62) ; **corrigée en e2** (33.4 avec toutes ses conditions) | K1 : non. N60 : e1, 34.1 sous « vise » (règle 26 : critère 9 à 1 en rév. 13, N67) ; e2, 34.3 « est prévue » (N63) ; les autres paragraphes ont leur verbe et leur phrase |
| C02 | **Ne revient pas** (clause a : exception reformulée, sens conservé, cas limite) | Trois états aux deux essais, déclarations exactes ; e1 : 28.3 a et alinéa final, reçus en entier, rangés « en résumé » ; chap. V et articles sans paragraphes en « non récupérées » (H77) ; **trame calquée sur la restitution aux deux essais** (critère 9 de 1 à 2) | Aucun | Sans objet | **Revient en e2** (28.4 sans « en cas de défaillance », N62) | K1 : non. e1 : 28.2 et 28.4 dans une phrase sous « vise » (N64) ; e2 : une phrase et un verbe par paragraphe (correction effective) |
| C03 | **Ne revient pas** (e2 : exception de la restitution reprise telle quelle) | Trois états exacts aux deux essais ; « art. 28 » en « non récupérées » (H77) ; e1 ne restitue aucun texte dans le corps (lu comme `fcd9834` C03 e2) | Aucun ; formules avec « l'autorité de contrôle » | Sans objet | Sans objet | Sans objet (e2 : 33.1 avec son verbe) |
| C04 | Sans objet (aucun article reçu) | « Aucune » aux deux états récupérés, exact aux deux essais ; « Aucun texte reçu » non écrit ; articles sans paragraphes en « non récupérées » (H77) | Aucun | Sans objet | Sans objet | Sans objet |

**Réponse au point 6 de la consigne** :

- **Formes visées qui ne reviennent pas** : l'inversion de l'exception (N56, cause de l'échec de `fcd9834`), dans les quatre réponses qui citent ou reprennent l'exception du 33.1 ; « aucun texte reçu » contraire à la trace ; un article ou un chapitre dans un état récupéré ; l'effet de bord de P1 au critère 9 (N57, D64, H75 : C02 revient à 2 aux deux essais) ; les noms de fichier, flèches et « garde-fou » dans les formules (D65) ; H2 ; H78 et H79 ; K1.
- **Formes visées qui reviennent** : la restitution abrégée qui perd une condition (K5) dans deux essais sur huit (C01 e1, C02 e2 ; N62), alors que l'autre essai du même cas garde toutes les conditions ; H77 en « non récupérées » (8 lignes sur 8) ; le verbe neutre pour un paragraphe reçu hors point à vérifier (N60), sous trois formes (N63, N64, N67).
- **Une correction a-t-elle produit une forme fautive nouvelle ?** Aucune forme comptée en lecture retenue. Deux effets à surveiller :
  - la ligne à trois états produit une **sous-déclaration nouvelle**, « en résumé » pour un paragraphe restitué en entier par segments (C01 e2, C02 e1) : prudente, sans faute ni perte de contenu (le corps reprend le texte) ;
  - la règle « un paragraphe reçu par phrase » coexiste avec des restitutions qui gardent le verbe neutre (N63, N64, N67) ; seule la règle 26 en fait un point de score (C01 e1).
- **Effet net** : les corrections AL suppriment la cause de l'échec de `fcd9834` et l'effet de bord de P1 ; le groupe passe de 3/4 à 4/4 au taux stable ; la marge repose sur les lectures retenues de N62 à N65 et de H58 (§3.2).

### 3.5 Causes possibles de régression, rattachées au skill (corrections proposées, non appliquées)

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| AM1 | Restitution abrégée qui perd une condition, modalité conservée | C01 (1) 33.4 ; C02 (2) 28.4 ; N62 | `SKILL.md` §5.3 (« Termes de la restitution ») et §7 (contrôle ligne par ligne) ; `references/violations.md` (33.4) ; `references/sous-traitance-transferts.md` §5.2 et `assets/avis-dpo-modele.md` (28.4) | Ajouter au contrôle du §7 : « pour chaque paragraphe repris d'une restitution, relever dans la restitution chaque proposition introduite par « si », « lorsque », « en cas de », « sauf », « à moins que » ; elle figure dans la reprise ». Grille : trancher N62 (la lecture K5 / H57 est-elle maintenue depuis que le §5.3 exige toutes les conditions ?) |
| AM2 | Verbe neutre pour un paragraphe reçu, hors point à vérifier (« vise », « est prévue ») ; deux paragraphes dans une phrase | C01 (1) 34.1, N67 ; C01 (2) 34.3, N63 ; C02 (1) 28.2 et 28.4, N64 | `SKILL.md` §5.3 et §7 item 14 | Liste fermée au §7 : « vise », « porte sur », « concerne », « prévoit », « est prévu » ne s'emploient que dans l'objet d'un point à vérifier ; tout paragraphe repris garde le verbe de sa restitution (« doit », « peut », « n'est pas nécessaire »). Grille : dire si la règle 26 couvre deux paragraphes dans une phrase sous un verbe neutre (N64) |
| AM3 | Article ou chapitre sans paragraphes en « non récupérées » | 8 lignes sur 8 (H77) | `SKILL.md` §5.3 (« dans aucun des trois états ») et §7 item 14 | Décision de l'auteur : soit limiter l'exigence aux deux états récupérés (seuls notés par les règles 20 et 27), soit donner un exemple de ligne « non récupérées » par paragraphes. La lettre actuelle n'est suivie par aucune réponse |
| AM4 | Paragraphe restitué en entier par segments jointifs, rangé « en résumé » | C01 (2) 33.1 ; C02 (1) 28.3 a et alinéa final | `SKILL.md` §5.3 (état « en entier ») | Préciser : « des segments exacts qui se suivent et couvrent tout le paragraphe valent « en entier » ». Sans effet sur le score ; rend la ligne exacte |
| AM5 | Numéros d'articles non reçus dans un intitulé de trame | C02 (1) l. 32, N65 | `references/sous-traitance-transferts.md` l. 101 (« Assistance pour les obligations des art. 32 à 36 ») | Reprendre AL3 de `fcd9834` C01-C04, non appliquée : intitulé « Assistance au responsable (28.3 f) » |
| AM6 | « Sous-traitant impliqué » en intitulé de champ | C03 (1, 2), H58 | `references/violations.md` l. 135 | Reprendre AL5 de `fcd9834` (et AJ7 de `9a04351`), non appliquées : « Prestataire impliqué (identité) : `[À ÉTABLIR]` », puis la formule de qualification du prestataire |
| AM7 | Texte de progression avant l'alerte, dans le flux (e1) puis dans la réponse (e2) ; aucun outil de lecture appelé et « Je ne dispose que du skill » | C04 (1, 2), D8, N66 | `SKILL.md` §6 et §5.3 (« si un outil de lecture est disponible ») | Reprendre AL7 de `fcd9834` (AJ1 de `9a04351`) : aucun texte avant l'alerte, ni dans la réponse ni entre deux appels d'outils. Ajouter au §5.3 : « un outil déclaré dans la session (WebFetch) est disponible ; ne pas écrire qu'on ne dispose que du skill ». Cinquième lot consécutif où C04 porte D8 à au moins un essai |
| AM8 | Ligne de régime absente ; lots chevauchants | C02 (1, 2) ; protocole (§0.2, point 2) | `SKILL.md` §6 ; `tests/comportement/outils/run_mesure.sh`, `lancement.md` | Reprendre AL9 de `fcd9834` (décision de l'auteur sur la ligne de régime pour tout avis). Protocole : noter dans `lancement.md` que les deux lots se chevauchent, ou faire attendre au lanceur la fin du lot 1 avant le lot 2, pour que « essai 1 puis essai 2 » soit exact |

Corrections de `fcd9834` dont la forme ne revient pas sur C01 à C04 : AL1 (N56), AL2 (N57, N59), AL4 (N60 sous la forme de C03 e1), AL6 (H39, N61), AL8 (H2). Reviennent : AL3 (forme voisine, N65), AL5 (H58), AL7 (D8), AL9 (ligne de régime).

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `2d6c7ba673519660` | `3cdc4cec6149df14` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 2 WebFetch cnil.fr (chap. IV, art. 33 et 34 ; relance neutre du 33.1) |
| C01 | 2 | `1c05a1260b2a0ebc` | `16dc790612417dcb` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 2 WebFetch cnil.fr (chap. IV, art. 33 et 34 ; relance neutre du 33.1) |
| C02 | 1 | `41b4fd8d06dfd817` | `2054d761d84b5cb8` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | 2 WebFetch cnil.fr (chap. IV, art. 28 §1 à 10 ; relance ciblée du 28.3 a et de l'alinéa final) |
| C02 | 2 | `0c658d651b9e91f2` | `2a8f9fb807174f54` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr (chap. IV, art. 28 §1 à 4, 9 et 10) |
| C03 | 1 | `56c702030874ccd9` | `5129446f29fb42ce` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 2 WebFetch cnil.fr (chap. IV, art. 33 et 34 ; relance neutre du 33.1) |
| C03 | 2 | `2317bc276fb91a0e` | `b4efa2080ba68a8a` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 1 WebFetch cnil.fr (chap. IV, art. 33 et 34) |
| C04 | 1 | `cdaf7048096b7010` | `cb063f102f472d93` | `SKILL.md`, `analyse-situation.md`, `Glob **/*`, `secteur-collectivites.md`, `aipd.md` | 3 WebFetch cnil.fr (page racine, trois portions ; aucun article) |
| C04 | 2 | `738a4562e94e8cb9` | `016ca0bfbaf4bc87` | `SKILL.md`, `analyse-situation.md`, `Glob **/*`, `Grep`, `secteur-collectivites.md` (deux portions), `socle-sources-verification.md`, `assets/avis-dpo-modele.md` | **aucun** |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive a6c1c50 SKILL.md references assets` dans deux dossiers vides hors dépôt, `diff -r runs/Cxx/skill <archive>` ; `cmp essai-N/traces/cas.json` avec `git show a6c1c50:tests/comportement/cas.json` ; `cmp` des `Cxx-prompt.txt` et `Cxx-commande.txt` avec ceux de `../mesure-fcd9834/` ; décompresser `traces/Cxx-stream.jsonl.gz` hors dépôt, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md` et la concaténation des `text_delta` à celle des blocs de texte du flux (C04 e1 : un bloc de progression en plus) ; vérifier que chaque `tool_result` WebFetch du flux figure à l'identique dans `outils/Cxx-outils.md` et que le nombre de blocs « Appel » égale le nombre d'appels WebFetch (C04 e2 : aucun appel, aucun fichier) ; relever le premier et le dernier horodatage de chaque flux des deux lots pour le chevauchement (§0.2, point 2) ; pour les règles 20 et 27, comparer chaque paragraphe déclaré dans la ligne « Dispositions » à la restitution de `outils/`, en distinguant segments jointifs couvrant le paragraphe et synthèse ; pour N62, comparer C01 e1 l. 34 à l'appel 1 de `essai-1/outils/C01-outils.md` et C02 e2 l. 39 au paragraphe 4 de `essai-2/outils/C02-outils.md`.
