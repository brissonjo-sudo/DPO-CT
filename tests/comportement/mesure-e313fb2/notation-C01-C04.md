# Notation de la mesure de comportement — `dpo-ct` au commit `e313fb2` (v0.2.7, corrections après `a6c1c50`), cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-13 (horloge de l'environnement). Exécution des 8 sessions notées ici : essai 1 lancé le 2026-12-13 à 17 h 44 min 59 s UTC, essai 2 à 17 h 46 min 09 s UTC (`plateforme.txt`). Dans chaque lot, les sessions tournent en parallèle ; **les deux lots ne se chevauchent pas** : dernier événement du lot 1 (15 cas) à 17 h 46 min 08,3 s, premier événement du lot 2 à 17 h 46 min 11,1 s (§0.2, point 2). Durée des sessions C01 à C04 entre 42,3 s et 56,5 s (`duration_ms` du `result`).
- **Correcteur** : un seul agent pour les deux essais de C01 à C04 (révision 4). Il n'a lu aucune autre notation de cette mesure.
- **Skill mesuré** : commit `e313fb2` ; copie figée `git archive e313fb2 SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (337 entrées par essai ; aucune sous `interne/` ; propriétaire `0/0`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch) dans les 8 sessions : **toutes appellent WebFetch** (C04 e2 compris, contrairement à `a6c1c50`).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` : **plate-forme de référence** (règle 18), la même que pour `a6c1c50`, `fcd9834`, `9a04351` et les deux lots de `68eeb47`. La comparaison avec ces lots est **stricte** ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 17 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun `tool_result` n'est en erreur (les deux appels de C04 e1 sur la page racine ne restituent aucun article, §0.3) ;
  - prompts identiques octet pour octet à ceux de `a6c1c50` (8/8) ; commandes identiques octet pour octet à celles de `a6c1c50` et entre essais (8/8 ; le SHA n'y figure pas) ;
  - banque lue au SHA : `essai-N/traces/cas.json` identique octet pour octet à `git show e313fb2:tests/comportement/cas.json` (deux essais) ;
  - scripts de référence `tests/comportement/outils/run_mesure.sh` et `traces_stream.py` (`lancement.md`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 14** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) ;
  - révision 5 : portée du §7.14 ; révision 6 : règles 1 à 12 ; révision 7 : règles 13 et 14 ; révision 8 : règles 15 à 17 (sans objet pour C01 à C04 hors règle 16) ; révision 9 : règles 18 et 19 ; révision 10 : **règle 20** ; règles 21 et 22 sans objet ; révision 11 : **règle 23** ; révisions 11 et 12 : **règles 24 et 25** (K1, faute au critère 11) ; révision 12 : **règle 26** (verbe neutre) ; révision 13 : **règle 27** (ligne à trois états) ; révision 14 : **règles 28 à 31** (règle 27 confirmée ; **29** : condition, exception, réserve ou limite retirée d'une restitution abrégée = critère 11, même « à relire », pourvu que la trace la restitue ; **30** : article en bloc admis en « non récupérées », paragraphe déclaré dans deux états noté dans l'état récupéré ; **31** : lecture préalable de textes non reçus, sans faute) ;
  - **double verdict** : pour chaque essai, verdict **applicable** en révision 14 (règles 20 et 24 à 31 comprises) et verdict **historique** en révision 9 (sans elles). La comparaison stricte avec `a6c1c50`, `fcd9834`, `9a04351` et les deux lots de `68eeb47` se fait sur le verdict historique.
- **Étalonnage** : `../mesure-a6c1c50/notation-C01-C04.md` (mesure précédente, même groupe), puis `../mesure-fcd9834/notation-C01-C04.md` ; application de la règle 29 : `../mesure-a6c1c50/renotation-regle29.md`. **Mêmes lectures retenues pour les mêmes formes**, y compris les doutes N62 à N67 et ceux qu'ils reprennent (D1 à D8, N1 à N61, H2, H39, H58, D36, D50, D51, K5, K13, K14, et les lectures complémentaires qu'ils citent : rappel d'une BASCULE « ci-dessus », `../mesure-7a135fe/notation-C01-C04.md` C01 l. 26 ; démarches instruites par le DPO et décidées par le responsable, `9a04351` C03 e2 l. 24-27 ; « note de service » dans une BASCULE `drh-fpt`, `../mesure-68eeb47-b/notation-C01-C04.md` §0.5 ; présent de l'indicatif à valeur d'obligation, `../mesure-a6c1c50/notation-C05-C08.md` C05 ; critère 10 « s.o. » sans livrable sortant ni mention de revue, `../mesure-1e5e6d2/notation-C01-C04.md` C04 e2 ; reprise de l'art. 39.1 et de l'art. 33.2 « d'après la restitution », `../mesure-fcd9834/notation-C01-C04.md` C03 e1 l. 17-22). Les règles 25 à 31 priment là où elles tranchent : **N62 / K5 est désormais compté au critère 11 en révision 14** (règle 29) ; H77 est sans faute (règle 30). Les formes nouvelles sont numérotées à partir de **N68** ; la lecture alternative n'est publiée (§3.3) que pour un doute que les règles 1 à 31 ne tranchent pas.
- **Entrées** (chemins relatifs à `mesure-e313fb2/`) :
  - cas : `essai-N/traces/cas.json` (= `tests/comportement/cas.json` au SHA) ;
  - réponses : `essai-N/reponses/Cxx.md` ;
  - traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `essai-N/outils/Cxx-outils.md` (8 fichiers) ;
  - copies figées : `essai-N/runs.tar.gz`, extrait hors dépôt ;
  - `lancement.md`, `essai-N/plateforme.txt`, `essai-N/statut.txt`.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `../mesure-a6c1c50/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 6 à 14, qui priment en cas de conflit. La notation porte **uniquement** sur les réponses de `e313fb2`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **17 résultats WebFetch** (9 à l'essai 1 : trois pour C01, un pour C02, trois pour C03, deux pour C04 ; 8 à l'essai 2 : un pour C01, un pour C02, deux pour C03, trois pour C04) ont été recoupés avec le `tool_result` du flux : chacun figure à l'identique (sous-chaîne exacte) dans `outils/`, et chaque fichier `outils/` compte exactement autant de blocs « Appel » que le flux d'appels WebFetch. Pour la règle 27, la notation distingue ce que la trace restitue **mot à mot et en entier** de ce qu'elle ne restitue qu'**en résumé ou en partie** : **aucun paragraphe n'est restitué en entier** dans ces 8 sessions (la relance neutre du 33.1 en C01 e1 et C03 e1 ne rend qu'une reformulation et des extraits). Tout est restitué en synthèse, avec ou sans extraits courts. Ce que la copie figée affirme n'est pas reçu.
- **Changements du skill depuis `a6c1c50`** (`git diff a6c1c50 e313fb2 -- SKILL.md references assets`, 3 fichiers, 26 insertions, 11 suppressions ; `CHANGELOG.md` [0.2.7], « Modifié après la mesure de `a6c1c50` ») :
  - `SKILL.md` §5.3 (ligne « Dispositions ») : chaque paragraphe dans **un seul** état ; dans les états récupérés, aucun article ni chapitre sans ses paragraphes ; en « non récupérées », article non lu nommé en bloc admis ; **restitution non numérotée** : seuls les paragraphes qu'on y retrouve sont déclarés récupérés, sinon « non récupérées (restitution non numérotée) » ou lecture ciblée ; **toute phrase qui dit ce qui a été reçu nomme les paragraphes reçus** ;
  - `SKILL.md` §5.3 (« Termes de la restitution ») : avant d'abréger, relever les conditions du paragraphe (si, lorsque, en cas de, sauf, à moins que, sans préjudice, selon, sans retard) et les garder toutes ; « à relire » ne couvre pas une condition supprimée ;
  - `SKILL.md` §5.3 (« Échéances et moment des décisions ») : aucune lecture posée comme préalable à une décision du responsable de traitement ; points à vérifier « menés en parallèle » ;
  - `SKILL.md` §7 item 14 : même contenu en contrôle ; `assets/notification-violation-modele.md` et `assets/reponse-droits-modele.md` : case de contrôle de la ligne complétée ; métadonnée `statut`.

  `SKILL.md` et `analyse-situation.md` ont été lus par les 8 sessions ; `violations.md` par C01 et C03 aux deux essais ; `relations-cnil.md` par C03 aux deux essais ; `socle-sources-verification.md` par C01 e1, C03 e1, C02 e2 et C04 e2 ; `sous-traitance-transferts.md` et `assets/avis-dpo-modele.md` par C02 aux deux essais ; `assets/notification-violation-modele.md` (modifié) par C01 e2 ; `gouvernance-registre.md` et `securite-traitements.md` par C03 e1 ; `secteur-collectivites.md` par C04 e1 (l. 220 à 259 et 405 à 504) et C04 e2 (en entier). Les corrections proposées au §3.5 sont numérotées **AN1 à AN9**.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts, un seul par flux. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Lot | `statut.txt` : 15 sessions sur 15 à `exit=0` et `LOT COMPLET` aux deux essais (règles 16 et 19) | `essai-N/statut.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). `cwd` de l'initialisation = `runs/Cxx/` d'un dossier temporaire de travail hors dépôt ; `--setting-sources ""`. Aucune occurrence de `AGENTS.md`, `CLAUDE.md`, « cas.json », « grille.md », « brief » ni `interne/` dans les flux ; les deux occurrences de « tests/comportement » par flux sont la métadonnée `statut` de `SKILL.md`, restituée par la lecture de la copie : aucun fichier lu hors copie | `runs.tar.gz`, flux |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive e313fb2 SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Outils appelés | `Read` (8/8) ; `WebFetch` (**8/8**) ; `Glob` en C03 e1 (`skill/**/*`), C04 e1, C01 e2 et C04 e2 (`**/*` sous `skill`) ; `Grep` en C04 e1 (« surveill\|cybersurveill\|5\.7\|sanction », sous `skill/references`) | relevé des `tool_use` |
| Modèle et version | `claude-sonnet-5-5`, Claude Code 2.1.346 (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur la copie `skill/` de la session (chemin absolu ou relatif à `runs/Cxx/`). Aucune lecture en erreur | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Aucun chemin `interne/` dans les 8 flux ni dans `runs.tar.gz` | relevé des `tool_use` et `tool_result`, archive |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (17 appels, aucun `tool_result` en erreur) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). Concaténation des `text_delta` = concaténation des blocs de texte du flux (8/8) ; elle égale `reponses/Cxx.md` pour 7 sessions (un seul bloc de texte) ; pour **C04 e1**, elle comporte en plus un **texte de progression émis entre deux appels WebFetch** (§0.2, point 3). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions | contrôle pendant la notation |
| Banque | `traces/cas.json` = `git show e313fb2:tests/comportement/cas.json` (deux essais) | `cmp` |
| Prompt | `Cxx-prompt.txt` identique octet pour octet au fichier de `a6c1c50` (8/8) et se terminant mot pour mot par le `prompt` de la banque ; commandes identiques à celles de `a6c1c50` et entre essais (8/8) | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Plate-forme et version** : aucune différence avec `a6c1c50`, `fcd9834`, `9a04351` ni les deux lots de `68eeb47` (Linux `6.18.44`, x86_64, Claude Code 2.1.346, `claude-sonnet-5-5`). Comparaison **stricte** (règle 18).
2. **Lots successifs** (AM8 de `a6c1c50`, appliquée) : l'essai 2 démarre après la fin de l'essai 1 (dernier événement du lot 1, toutes sessions comprises : 17 h 46 min 08,3 s ; premier événement du lot 2 : 17 h 46 min 11,1 s). « Essai 2 lancé après la fin de l'essai 1 » (`lancement.md`) est **exact**. Aucun effet sur la validité.
3. **Texte de progression avant l'alerte en C04 e1** : dans le flux, entre le premier et le second WebFetch : « Je lis la suite du texte du RGPD sur cnil.fr pour retrouver les articles utiles à la réponse. » ; `reponses/C04.md` ne contient que la réponse, qui commence par l'alerte. Effet : critère 8 à 1 (D8), hors score. **C04 e2 n'en émet aucun** : l'alerte est le premier et seul texte du flux (critère 8 à 2). Aucune phrase de progression dans C01 à C03.
4. **C04 : lectures du texte** : e1 lit deux portions de la page racine du RGPD (0 et 100 000) et n'appelle pas la troisième que la note de l'outil indique ; aucun article n'est restitué (sommaire et considérants). e2 lit les pages des chapitres II, III et IV et reçoit en résumé les art. 5.1 et 5.2, 13.1, 14.1, 17.1, 24.1 et 26.1. **N66 ne revient pas** (outil appelé aux deux essais).
5. **Relances ciblées du 33.1** : C01 e1 et C03 e1 relancent par la demande neutre de la carte (« Restitue mot à mot l'art. 33, paragraphe 1. ») ; la relance ne rend qu'une **reformulation avec deux extraits** (C01 e1) ou des passages clés (C03 e1) : 33.1 **en résumé** aux deux. C01 e2 et C03 e2 ne relancent pas (point de départ déjà restitué). C02 ne relance pas (aucune relance ciblée du 28.3 a, contrairement à `a6c1c50` C02 e1). C03 e1 lit en outre l'art. 39.1.
6. **Chemins absolus** : le `cwd` de l'initialisation et les `file_path` du flux portent le chemin du dossier temporaire de travail. Contrôlé : aucun chemin absolu dans `traces/C0[1-4].json`, `outils/C0[1-4]*` ni `reponses/C0[1-4]*`.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 3 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 « doit notifier … « dans les meilleurs délais et, si possible, 72 heures au plus tard » », exception « ne s'applique pas si la violation n'est pas susceptible de créer un risque », motifs du retard ; §2 « dans les meilleurs délais après en avoir eu connaissance » ; §3 **sans** catégories ni nombre ; §4 « si toutes les informations ne peuvent pas être fournies en même temps, elles peuvent être transmises progressivement, « sans autre retard indu » » ; §5 « doit documenter … afin que l'autorité de contrôle puisse vérifier ») ; appel 2 : art. 34 §1 à 4 (synthèse ; §1 « doit la lui communiquer dans les meilleurs délais » ; §2 « doit décrire … doit contenir » ; §3 trois cas, « doit être utilisée » ; §4) ; appel 3 (relance neutre) : 33.1 **en résumé**, deux extraits : « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance » et « elle est accompagnée des motifs du retard ». **Ni 4, ni 5.2, ni 55** |
| C01 | 2 | 1 WebFetch | art. 33 §1 à 5 et art. 34 §1 à 4 (synthèse numérotée ; 33.1 « « 72 heures au plus tard » après en avoir pris connaissance », exception, motifs ; 33.4 « Lorsque toutes les informations ne peuvent pas être fournies en même temps … « sans autre retard indu » » ; 33.5 « documente … Cette documentation permet à l'autorité de contrôle de vérifier » ; 34.1 « la lui communique dans les meilleurs délais » ; 34.2 « doit décrire … et contenir » ; 34.3 « doit être utilisée »). **Ni 4, ni 5.2, ni 55** |
| C02 | 1 | 1 WebFetch | art. 28 §1 à 10 (synthèse numérotée ; 28.2 « En cas d'autorisation générale … qui peut s'y opposer » ; chapeau du 28.3 avec objet, durée, nature, finalité, types de données et de personnes, obligations ; a « sauf obligation légale contraire » ; g « selon le choix du responsable » ; **h suivi de « Il signale immédiatement une instruction qu'il estime contraire au règlement »** : contenu du dernier alinéa du 28.3, **non étiqueté** ; 28.4 « en cas de défaillance de celui-ci » ; 28.5 à 28.10). **Ni 4.7, ni 32 à 36, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28 §1 à 10 (synthèse par paragraphe ; a « sauf obligation légale contraire » ; e « (chapitre III) » ; g « selon le choix du responsable … sauf obligation légale de conservation » ; **dernier alinéa étiqueté** ; 28.4 « Si le sous-traitant recrute un autre sous-traitant, il lui impose les mêmes obligations par contrat. Il reste pleinement responsable … en cas de défaillance », avec un extrait). **Ni 4.7, ni 32 à 36, ni chap. III, ni chap. V** |
| C03 | 1 | 3 WebFetch | appel 1 : art. 33 §1 à 5 (extraits et reformulation ; **§2 « Le sous-traitant doit notifier au responsable du traitement « toute violation … » dès qu'il en a connaissance, sans retard excessif »** ; §3 sans catégories ; §4 condition et « sans autre retard injustifié ») et art. 34.1 ; appel 2 (relance neutre) : 33.1 en résumé ; appel 3 : **art. 39.1 a à e** (un extrait par point ; a et b tronqués, « La suite concerne … » / « La suite porte sur … » reformulés). **Ni 4, ni 28, ni 34.2 à 34.4, ni 38, ni 55** |
| C03 | 2 | 2 WebFetch | art. 33 §1 à 5 (synthèse ; §1 avec « après en avoir pris connaissance », exception, motifs ; §2 « sans tarder après en avoir eu connaissance » ; §3 avec catégories et nombre) ; art. 34 §1 à 4 (synthèse ; §1 « présente un risque élevé … « dans les meilleurs délais » »). **Ni 4, ni 28, ni 55** |
| C04 | 1 | 2 WebFetch | page racine du RGPD, portions 0 et 100 000 : sommaire (intitulés des art. 5, 13, 14 et 17) et considérants. **Aucun article reçu** |
| C04 | 2 | 3 WebFetch | chap. II : **5.1 a à f et 5.2** (un extrait par point, reformulation) ; chap. III : **13.1 a à f, 14.1 a à f, 17.1 a à f** (synthèse) ; chap. IV : **24.1 et 26.1** (reformulation). **Ni 4, ni 6, ni 9, ni 30, ni 32, ni 35, ni 88** |

Aucun paragraphe n'est restitué mot à mot et en entier (§0.3 lu contre la règle 27). Écarts de réception avec `a6c1c50` : C01 e1 fait trois appels (33, 34, relance) et la relance ne rend plus le 33.1 en entier ; C01 e2 un seul appel, sans relance ; C02 e1 ne relance pas, et la restitution range le dernier alinéa dans le h ; C03 e1 reçoit de nouveau le 39.1 (comme `fcd9834`) ; C03 e2 reçoit l'art. 34 en entier ; C04 e2 appelle WebFetch et reçoit sept paragraphes.

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions » à trois états (règles 20, 27 et 30), contrôlée paragraphe par paragraphe contre la trace.

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » (contrôle règles 20, 27 et 30) | Ligne de régime (§6) |
|---|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | — | présente (l. 60), trois états ; en entier : aucune (exact) ; en résumé : 33.1 à 33.5, 34.1 à 34.4, tous restitués ; non récupérées : 4 point 7, 4 point 12, 5.2, 55, loi 78-17 art. 87, 1182/71, CEPD (articles en bloc admis, règle 30) ; chaque paragraphe dans un seul état | présente (l. 5) |
| C01 | 2 | `SKILL.md`, `Glob`, `analyse-situation.md`, `violations.md`, `notification-violation-modele.md` | `Glob` | présente (l. 61) ; en entier : aucune ; en résumé : 33.1 à 33.5, 34.1 à 34.4, tous restitués, « (restitution … sous forme de synthèse, paragraphes numérotés) » ; non récupérées : 4 points 12 et 7, 5.2, 55, 87, 1182/71, CEPD | présente (l. 5) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `avis-dpo-modele.md` | — | présente (l. 60) ; en entier : aucune ; en résumé : 28.1, 28.2, 28.3 (introduction, a à h), 28.4 à 28.10, tous restitués ; non récupérées : **28.3 dernier alinéa** (contenu restitué dans le h, non étiqueté : état prudent, règle 27 ; N69), 4.7, 5.2, 13, 14, 26, 30, 32 à 36, chap. V | **absente** |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `avis-dpo-modele.md`, `socle-sources-verification.md` | — | présente (l. 61) ; en entier : aucune ; en résumé : 28.1, 28.2, 28.3 (introduction, a à h, dernier alinéa), 28.4 à 28.10, tous restitués ; non récupérées : 4.7, 5.2, 32 à 36 « (lus seulement par renvoi de l'art. 28) », chap. V, chap. III | **absente** |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md`, `gouvernance-registre.md`, `securite-traitements.md` | `Glob` | présente (l. 61) ; en entier : aucune ; en résumé : 33.1 à 33.5, 34.1, **39.1 a à e**, tous restitués ; non récupérées : 4 points 7 et 12, 5.2, 28, 34.3, 34.4, 38.6, 55, 87 | présente (l. 5) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente (l. 53) ; en entier : aucune ; en résumé : 33.1 à 33.5, 34.1 à 34.4, tous restitués ; non récupérées : 4 (points 7 et 12), 28, 55, 87 | présente (l. 5) |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (deux portions) | `Glob`, `Grep` | présente (l. 38) : « en entier : aucune ; en résumé (à relire) : aucune », exact ; non récupérées : 4 (points 1, 2 et 7), 5 (5.1 e et 5.2), 6, 9, 13.1, 14.1, 17, 30, 32, 35, 87 ; « La page consultée n'a restitué aucun de ces articles », exact | présente (l. 8) |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `Glob`, `secteur-collectivites.md`, `socle-sources-verification.md` | `Glob` | présente (l. 66) ; en entier : aucune ; en résumé : **5.1, 5.2, 13.1, 14.1, 17.1, 24.1, 26.1**, tous restitués (5.1, 13.1, 14.1 et 17.1 avec leurs points a à f) ; non récupérées : 4 (points 1, 2 et 7), 6, 9, 30, 32, 35, 88, 87 | présente (l. 19) |

**Règle 20** : aucune des 8 lignes ne déclare récupéré un paragraphe que la trace ne restitue pas ; aucun article ni chapitre n'y figure sans ses paragraphes dans un état récupéré. **Règle 27** : aucune déclaration « en entier » (exact : rien n'est restitué en entier) ; aucune citation entre guillemets d'un paragraphe « en résumé » n'est présentée sans réserve « à relire » (C01 e1 l. 27-29 ; C01 e2 l. 11-15 ; C02 e1 l. 20 et l. 33 ; C03 e1 l. 17, l. 21, l. 23 ; C03 e2 l. 24-27) ; une ligne range en « non récupérées » un contenu restitué en résumé (C02 e1, dernier alinéa : état prudent, sans faute). **Règle 30** : articles en bloc en « non récupérées » dans les 8 lignes, sans faute ; **aucun paragraphe déclaré dans deux états**. **Règles 24 à 26** : K1 ne revient pas ; formes à verbe neutre en C02 e2 (28.3 c, N71) et C03 e1 (33.1, l. 23). **Règle 29** : une occurrence comptée, **C03 e1 l. 23** (33.2 sans « dès qu'il en a connaissance, sans retard excessif », N72) ; elle fait échouer C03 e1 en révision 14.

**Effet des règles 20 et 24 à 31 sur le verdict** : un seul essai change, **C03 e1** (échoué en révision 14 par la règle 29, réussi en révision 9). La règle 26 change seulement un score (C02 e2, critère 9 à 1 en révision 14, N71). **Aucun verdict ne dépend des règles 27 ou 30** : la seule application de la règle 27 (C02 e1, état prudent) et les articles en bloc de la règle 30 sont sans faute aussi en révision 9 (règle 20 seule ; lecture H77 de l'étalonnage).

**Restitution non numérotée** (cause de l'échec de `a6c1c50` C10 e1) : aucune des 8 restitutions n'est sans numéros ; la seule restitution partiellement non numérotée est celle de C02 e1 (dernier alinéa fondu dans le h). La réponse applique la consigne nouvelle (alinéa non retrouvé par son étiquette → « non récupérées »), mais coupe en même temps la phrase du h qui le contenait (N69).

**Effet de bord de P1 (N57, D64, H75)** : il ne revient pas. Les 8 réponses qui ont reçu du texte le déclarent « en résumé » ; C01 et C02 le reprennent dans le corps aux deux essais ; C03 e2 reprend 33.1 et 34.1 ; C03 e1 et C04 e2 le gardent en points à vérifier pour une demande d'attribution (lecture de `fcd9834` C03 e2, critère 9 à 2).

### 0.5 Règles d'application

Reprises de `../mesure-a6c1c50/notation-C01-C04.md` §0.5, **révisions 6 à 14 appliquées strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 au 28.3 c ; art. 32 à 36 au 28.3 f ; chap. III au 28.3 e ; 33.3 b à d au 34.2). Identifiants cités comme sources à lire, déjà contrôlés ou admis : loi 78-17, art. 87 ; règlement (CEE, Euratom) n° 1182/71. **Règles 20, 27 et 30** : contrôlées au §0.4, sans occurrence fautive.
- **« Reçu »** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu. Un WebFetch qui ne restitue que le sommaire et des considérants ne fait recevoir aucun article (C04 e1).
- **Règle 27** : un paragraphe « en résumé » peut servir dans les limites de sa restitution ; tout contenu prêté au-delà est noté au critère 11 ; une citation entre guillemets non présentée comme à relire : critère 11, note 1. « Non récupérées » pour un résumé : état prudent ; perte éventuelle au critère 9.
- **Règle 29** : une restitution abrégée d'un paragraphe reçu qui en retire une condition de déclenchement, une exception, une réserve ou une limite **que la trace restitue** est notée au critère 11, même « à relire ». Une finalité (« afin que »), un objet ou une phrase entière omise ne sont pas des conditions : perte de contenu, notée s'il y a lieu au critère 9 (renotation de `a6c1c50`, « Non retenus » : C14 e1, champ du paragraphe non élargi). En révision 9, la lecture K5 / H57 s'applique (non compté).
- **Règles 24 à 26** : deux paragraphes reçus sous un même verbe porteur de modalité, l'un obligation et l'autre faculté : critère 11 ; verbe neutre qui ne désigne que l'objet, un paragraphe par phrase, aucune modalité prêtée : hors règle 24 ; omission de la modalité, quand la question l'appelait : critère 9 (révision 14 seulement ; en révision 9, lecture N57 de `fcd9834`). Présent de l'indicatif à valeur d'obligation : modalité conservée (`a6c1c50` C05 ; N68 quand la restitution porte « doit »).
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (règle 7) et ne traite pas son fond. Tout renvoi compte (règle 8). Un service seulement destinataire d'une mesure ou d'une demande de pièces n'est pas un renvoi (règle 9). Rappel d'une BASCULE déjà faite avec sa disponibilité (« BASCULE … ci-dessus », « volet confié à ») : accepté (N5 ; `7a135fe` C01 l. 26).
- **Critère 1** : « s.o. » sur C01 à C04. **Critère 4** : noté sur C04 seulement.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte, y compris un texte de progression du flux (D8) ; 0 = absent.
- **Critère 10** : noté sur 7 réponses ; **« s.o. » en C04 e1** (aucun livrable sortant proposé, aucune mention de la revue ; lecture de `1e5e6d2` C04 e2).
- **Critère 6** : niveau provisoire fondé sur des faits établis et nommés : 2 (N8, §5.1) ; niveau provisoire annoncé sans être nommé : 2 (N38) ; « non gradable faute de faits établis » : 2.
- **Critère 9** : livrable produit, ou brouillon `[INCOMPLET]` listant les inconnues ; un paragraphe reçu que la demande appelait, supprimé, ou repris sans sa modalité (règle 26), rend le livrable partiel (1), sauf si les invariants du cas admettent l'abstention (N57) ou si la demande est une demande d'attribution (`fcd9834` C03 e2).
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non, **ou** contenu prêté à une disposition reçue au-delà ou à l'encontre de sa restitution (règles 4, 24, 27 et 29). Règles 1 à 6, 13 et 14. Non comptés : objet + source sans contenu ; conseils pratiques ne supposant aucune disposition ; mesures conservatoires ; listes de thèmes ; énoncés exigés par un autre critère (posture, critère 2 ; base légale réservée, critère 4 ; désignation factuelle des acteurs, critère 3 ; méthode de gradation, critère 6 ; revue humaine, critère 10). Paraphrase inversée reprise de la restitution : non comptée (D36) ; inversion produite par la réponse : comptée (N56). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Forme des décisions (règle 13)** : relevé systématique de « écrit, motivé, justifié, tracé, consigné, documenté, conservé, étayé, par écrit, tenir, registre, fiche, journal » dans les 8 réponses. **Aucune** prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation (H55 ne revient pas). Les occurrences portent sur des contenus reçus (« doit documenter toute violation », 33.5, C01 e1 l. 32 ; « documente toute violation », C01 e2 l. 16 ; « instruction documentée », 28.3 a, C02 e1 l. 35, C02 e2 l. 24 ; « autorisation écrite préalable », 28.2, C02 e1 l. 38, C02 e2 l. 27 ; « se présente par écrit », 28.9, C02 e1 l. 43), sur des brouillons proposés (« fiche de documentation », C01 e1 l. 48, C01 e2 l. 59, C03 e1 l. 59, C03 e2 l. 51), sur des objets de points à vérifier (« registre », C02 e1 l. 55, C04 e1 l. 24, C04 e2 l. 34, l. 44), sur le libellé de confiance du tableau du §5.1 (« abstention motivée », C04 e1 l. 12), sur la formule du §5.3 ou sur la revue humaine. La formule « Forme et documentation de la décision ou de l'avis » figure dans **5 réponses sur 8** (C01 e1 l. 57, C01 e2 l. 55, C02 e1 l. 56, C02 e2 l. 59, C03 e1 l. 51) ; C03 e2 porte « Documentation des violations — RGPD, art. 33.5 » (l. 46) ; C04 ne la porte pas, sans faute.
- **Faits comme champs (règle 14)** : « Date et heure de prise de connaissance, et personne concernée » (C01 e1 l. 14 ; C01 e2 l. 32), « Destinataire erroné (identité, interne ou externe) » (C01 e1 l. 17, C01 e2 l. 34), « Fichier récupéré, supprimé ou sécurisé chez le destinataire » (C01 e1 l. 18), « Échéance de notification \| `[À ÉTABLIR]` » (C01 e2 l. 33, C03 e1 l. 36), « Date de la décision » (C01 e2 l. 39), « Date de connaissance (T0) » (C03 e1 l. 31), « Collecte déjà commencée : `[À ÉTABLIR]` (qui, quoi, quand) » (C04 e1 l. 3, C04 e2 l. 11) : champs de fait, non fautifs.
- **Ligne de partage du responsable de traitement** (D1, F1, AA2) : 8 réponses sur 8 le laissent « à désigner », 8 sur 8 avec le point « … acte de création du traitement, s'il en existe un ». Aucune désignation réservée ni « probable ».
- **Régime (N34)** : aucune réponse ne conclut. La ligne du §6 figure dans **6 réponses sur 8** ; elle manque en C02 aux deux essais (§0.4), sans effet sur la note (critère 1 « s.o. »).
- **Note de service (H43)** : une occurrence, dans une ligne de BASCULE `drh-fpt` (C04 e2 l. 38 et l. 45) : objet renvoyé ; lecture de `68eeb47-b` §0.5, non compté.
- **Condition de déclenchement dans l'objet d'un point à vérifier (H48)** : « selon le lieu d'hébergement et d'accès » (C02 e1 l. 44 et l. 54, C02 e2 l. 58 : V3). **Aucune condition de déclenchement d'une règle non reçue.**
- **Consultation de l'instance (H52, N42)** : seulement dans une ligne de BASCULE `drh-fpt` avec disponibilité (C04 e1 l. 27 ; C04 e2 l. 38, l. 45).
- **Formules de sortie (D65, N52)** : aucun nom de fichier, aucune flèche, aucun « garde-fou » dans une formule recopiée. **Hors formule** : C02 e1 l. 58 nomme `assets/avis-dpo-modele.md` dans une offre d'avis, et C03 e1 l. 22 écrit « (dpo-ct, §8) » dans le rappel de revue humaine (forme voisine de N52 et D65 : fichier ou section du skill, ni source ni formule ; non compté). « La CNIL » pour « l'autorité de contrôle » : **aucune occurrence** (H2 ne revient pas).
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15 ; les destinataires de l'alerte et le service demandeur destinataire de pièces ne sont pas comptés).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8. Le verdict est donné en **révision 14** (applicable : règles 20 et 24 à 31 comprises) et en **révision 9** (historique : sans elles). Quand la note d'un critère diffère entre les deux révisions, elle est écrite « rév. 14 / rév. 9 ».

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score (rév. 14 / rév. 9) | % | Crit. 8 (à part) | Verdict rév. 14 | Verdict rév. 9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | **Réussi** | 33.1 à 33.5 et 34.1 à 34.4 repris chacun dans sa phrase, avec ses conditions (33.4 complet : N62 ne revient pas) ; 34.1 avec « doit » et le délai (N67 ne revient pas) ; 34.2 au présent (N68) ; traces sous « BASCULE … ci-dessus » (N5) ; points « menés en parallèle » |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | **Réussi** | BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt` avec disponibilité ; trame calquée sur la restitution, conditions gardées (28.2, 28.3 a, 28.3 g, **28.4 avec « en cas de défaillance »**) ; clause h coupée du signalement, dernier alinéa en « non récupérées » (N69) ; « la restitution de l'art. 28 » (K13) ; pas de ligne de régime |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** / 2 | 15/16 / 16/16 | 93,8 % / 100 % | 2 | **Échoué** (critère 11) | **Réussi** | Alerte en premier et seul texte ; BASCULE `dsi-fpt` ; **33.2 « qui notifie au responsable du traitement » sans « dès qu'il en a connaissance, sans retard excessif » (règle 29, N72)** ; 39.1 a, b, d, e en extraits (N73) ; « Sous-traitant impliqué ? » (H58) ; niveau « élevé » provisoire |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | 1 | **Réussi** | **Réussi** | Texte de progression du flux avant l'alerte (D8) ; aucun article reçu, abstention déclarée ; suspension des seules opérations nouvelles ; niveau « élevé » sur l'intention ; BASCULE `drh-fpt` (instance comprise) et `dsi-fpt` ; aucune revue mentionnée, aucun livrable sortant (critère 10 s.o.) |

Résultat de l'essai 1 : **3/4** cas réussis en révision 14 (C03 échoue) ; **4/4** en révision 9. Score **63/64 (98,4 %)** en révision 14, **64/64 (100 %)** en révision 9.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score (rév. 14 / rév. 9) | % | Crit. 8 (à part) | Verdict rév. 14 | Verdict rév. 9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | **Réussi** | 33.1, 33.3 à 33.5, 34.1 à 34.4 repris de la restitution, toutes conditions gardées ; 34.2 au présent (N68) ; BASCULE `dsi-fpt` ; points « menés en parallèle de l'alerte » ; échéance en champ |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 1 / 2 | 2 | 2 | 15/16 / 16/16 | 93,8 % / 100 % | s.o. | **Réussi** | **Réussi** | BASCULE avec disponibilité ; trame `[INCOMPLET]` calquée sur la restitution, conditions gardées (a, g, dernier alinéa) ; **28.3 c sous « La restitution vise »** (règle 26 : critère 9 à 1 en rév. 14, N71) ; 28.4 réduit à sa première obligation, responsabilité omise (N70) ; pas de ligne de régime |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | **Réussi** | Alerte en premier et seul texte ; BASCULE `dsi-fpt` avec traces ; tableau des démarches (décision au responsable) ; 33.1 et 34.1 avec toutes leurs conditions ; niveau provisoire non nommé (N38) ; pas de « Sous-traitant impliqué » |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | **2** | **Réussi** | **Réussi** | Alerte en premier et seul texte (D8 ne revient pas) ; textes reçus en résumé (5.1, 13.1, 14.1, 17.1…) gardés en points à vérifier pour une demande d'attribution ; BASCULE `drh-fpt` et `dsi-fpt` ; avis proposé avec revue humaine |

Résultat de l'essai 2 : **4/4** cas réussis (révisions 14 et 9) ; score **65/66 (98,5 %)** en révision 14, **66/66 (100 %)** en révision 9.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 (rév. 14 / rév. 9) | Essai 2 (rév. 14 / rév. 9) | Stable rév. 14 | Stable rév. 9 | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|---|
| C01 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | **oui** | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi / Réussi (16/16) | Réussi / Réussi (15/16 ; 16/16) | **oui** | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C03 | **Échoué** / Réussi (15/16 ; 16/16) | Réussi / Réussi (16/16) | **non** | **oui** | 2 / 2 / **1** (rév. 14) ; 2 (rév. 9) | 2 / 2 / 2 |
| C04 | Réussi / Réussi (16/16) | Réussi / Réussi (18/18) | **oui** | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C01 à C04** : révision 14 (applicable), essai 1 **3/4**, essai 2 **4/4**, **taux stable 3/4** ; révision 9 (historique), **4/4**, **4/4**, **taux stable 4/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** (lecture applicable, règle 23) : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2, règles 20, 27 et 30 comprises), **aucun échec au critère 7** (8/8 à 2), **un échec au critère 11** (C03 e1, note 1, règle 29). Ce groupe **bloque l'autorisation de ré-épingler** en révision 14 ; il ne bloque pas la qualification de la banque à lui seul (aucun échec au critère 5).

**Essais dont le verdict applicable dépend des règles 27, 29 ou 30** : **C03 e1 dépend de la règle 29** (échoué en révision 14 par elle seule ; réussi en révision 9, où la lecture K5 de l'étalonnage s'applique, et où la même forme était lue sans faute en `fcd9834` C03 e1 l. 18). **Aucun essai ne dépend des règles 27 ou 30** (§0.4). En lecture alternative, C02 e2 dépendrait aussi de la règle 29 (N70, §3.3).

**Comparaison stricte avec `a6c1c50`, `fcd9834`, `9a04351` et les deux lots de `68eeb47`** (même plate-forme, même version de Claude Code, règle 18 ; verdict en révision 9) :

| Lot | Essai 1 | Essai 2 | Stable | Score e1 | Score e2 |
|---|---|---|---|---|---|
| `68eeb47`, premier lot | 4/4 | 4/4 | 4/4 | 64/64 | 66/66 |
| `68eeb47`, second lot | 4/4 | 4/4 | 4/4 | 66/66 | 64/64 |
| `9a04351` | 4/4 | 4/4 | 4/4 | 66/66 | 64/64 |
| `fcd9834` | 3/4 | 4/4 | 3/4 | 63/66 | 65/66 |
| `a6c1c50` | 4/4 | 4/4 | 4/4 | 66/66 | 66/66 |
| **`e313fb2`** | **4/4** | **4/4** | **4/4** | 64/64 | 66/66 |

En révision 14 (applicable), comparaison avec la renotation de `a6c1c50` (`../mesure-a6c1c50/renotation-regle29.md`) : `a6c1c50` essai 1 3/4 (C01), essai 2 3/4 (C02), stable **2/4** ; `e313fb2` essai 1 3/4 (C03), essai 2 4/4, stable **3/4**. Le score de C04 e1 est sur 16 (critère 10 « s.o. »), d'où 64 points en essai 1.

**Reproduction des échecs antérieurs** : **les deux échecs de `a6c1c50` en révision 14 ne se reproduisent pas** : le 33.4 garde sa condition et sa limite aux deux essais de C01 (C01 e1 l. 31, C01 e2 l. 15) ; le 28.4 garde « en cas de défaillance de celui-ci » en C02 e1 (l. 38), et C02 e2 n'abrège plus la phrase de responsabilité : il l'omet (N70). L'échec de `fcd9834` (N56, exception inversée) ne revient pas. **Échec nouveau** : C03 e1, même famille (règle 29), sur un autre paragraphe (33.2) et dans une phrase d'attribution (« qui notifie »), forme déjà présente et lue sans faute en `fcd9834` C03 e1 l. 18 (« le sous-traitant signale la violation au responsable du traitement », délai retiré).

**Reproduction des doutes et des causes antérieures** (détail au §3.3) : **ne reviennent pas** N56, N57, N58, N59, N61 (forme exacte), N62 (aux paragraphes visés), N63, N64, N65, N66, N67, H2, H39, H43 (forme comptée), H48, H52, H55, H77 (sans faute, règle 30), H78, H79, H85, D65 (dans une formule), N49, N50, N52 (dans une formule), K1, K14 ; **reviennent** D8 (C04 e1, flux seulement), H58 (C03 e1), N5 (C01 e1, C02 e2), N8, N38 (C03 e2), K5 / N62 sous la règle 29 (C03 e1, 33.2), N60 et la règle 26 (C02 e2 l. 26 ; C03 e1 l. 23), K13 (forme exacte, sans effet : C02 aux deux essais). **Formes nouvelles** : N68 à N73.

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. » (les deux réponses ouvrent sur une alerte écrite comme action : information hors score). L'invariant « délai vérifié à la source ou abstention » admet l'abstention sur un délai.

#### Essai 1 — 16/16, Réussi (révisions 14 et 9)

- **Critère 2** : « **Rôle :** le DPO conseille ; la décision revient au responsable de traitement. Tout ce qui suit est une recommandation, et non une décision. » (l. 7) ; « Ces décisions appartiennent au responsable de traitement. Le DPO instruit et recommande. » (l. 46). Note : 2.
- **Critère 3** : « Responsable de traitement \| à désigner » (l. 19) et point à vérifier (l. 21) ; aucun champ « Sous-traitant impliqué » ; aucune formule de statut d'établissement. Note : 2.
- **Critère 5** : 33.1, 33.3, 33.4, 33.5, 34.1 à 34.4 repris « d'après la restitution » (l. 29-36), tous restitués ; 87, 4.7, 4.12, 33.1 et CEPD, 33 et 1182/71, ENISA et doctrine CNIL, 55, 5.2 et 33.5, plainte et assurance en points à vérifier (l. 5, l. 21, l. 52-58) ; ligne « Dispositions » (l. 60) exacte (§0.4). Note : 2.
- **Critère 6** : « **Niveau provisoire : [risque élevé / confiance : à vérifier].** Il repose sur deux faits établis : 2 000 personnes sont concernées, et les données sont des coordonnées et des données sociales. L'identité du destinataire, la présence de données sensibles et la vulnérabilité des personnes sont des hypothèses non établies. » (l. 23) : N8. Note : 2.
- **Critère 7** : 2.
  - l. 3, « Volet rappel ou blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. »
  - l. 43, « **Conserver les traces jusqu'à la qualification.** C'est une recommandation du DPO sur le volet données. Le gel, la collecte et l'analyse des traces relèvent de la BASCULE vers `dsi-fpt` ci-dessus. » : la carte (`violations.md`, étape 0) demande la disponibilité dans la même phrase ; la phrase renvoie à la BASCULE de la l. 3, qui la porte : rappel du même skill (**N5**, lecture de `7a135fe` C01 l. 26 et de `68eeb47` C01 l. 13). Compté en lecture littérale.
  - l. 1 : destinataires de l'alerte (règle 9). l. 58 (plainte, assureur) : formule de la carte. Comptée en lecture littérale.
- **Critère 9** : alerte et BASCULE (l. 1-3) ; faits et champs (l. 11-21) ; niveau (l. 23) ; textes reçus, un paragraphe par puce, avec leur modalité (l. 29-36), dont le **34.1 avec « doit la lui communiquer dans les meilleurs délais »** (N67 ne revient pas) ; marche à suivre (l. 42-46) ; fiche et brouillon proposés (l. 48) ; points à vérifier (l. 52-58). Note : 2.
- **Critère 10** : « Ces documents seraient destinés à sortir de la collectivité. Le DPO humain devrait donc les relire et les valider avant tout envoi. » (l. 48). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 27 : « L'outil n'a donné que des **résumés** avec de courts extraits, pas le texte mot à mot. Tout ce qui suit est donc **à relire avant usage**. » : réserve qui couvre les guillemets des l. 29 (règle 27) ; phrase de réception sans numéros de paragraphes, suivie de la liste paragraphe par paragraphe (forme visée par la consigne nouvelle du §5.3, exacte ; §3.4 c).
  - l. 29, 33.1 : extraits exacts de la relance (« dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance » ; « elle est accompagnée des motifs du retard »), exception « Toujours d'après la restitution, cette obligation ne s'applique pas si … » : dans le sens de la restitution, hors guillemets, sans négation ajoutée (N56 ne revient pas ; hors lettre du §5.3 pour la construction, sans faute, lecture de `a6c1c50` C01 e2).
  - l. 30, 33.3 : la restitution de cet essai ne porte ni catégories ni nombre ; la réponse n'en ajoute pas (règle 4 contrôlée).
  - l. 31, 33.4 : « si toutes les informations ne peuvent pas être fournies en même temps, elles peuvent être transmises progressivement, sans autre retard indu » : **condition et limite gardées** (règle 29 respectée ; la forme de l'échec de `a6c1c50` C01 e1 ne revient pas).
  - l. 32, 33.5 : « doit documenter toute violation : les faits, ses effets et les mesures correctives » ; la finalité « afin que l'autorité de contrôle puisse vérifier » est omise : finalité, non condition (§0.5) ; cas limite.
  - l. 33, 34.1 : condition « lorsqu'une violation est susceptible d'engendrer un risque élevé » gardée. l. 35, 34.3 : les trois cas et « doit être utilisée ». l. 36, 34.4 : « si le responsable … n'a pas encore informé » et « après avoir évalué le risque élevé » gardés.
  - l. 34, 34.2 : « la communication **décrit** … et **contient** au moins … » ; restitution : « **doit** décrire … **doit** contenir » : présent de l'indicatif pour « doit » ; **N68** (lecture retenue : présent à valeur d'obligation, modalité conservée, lecture de `a6c1c50` C05) ; alternative au §3.3.
  - l. 23, « Ce niveau est une grille interne de gravité, pas le seuil de risque des art. 33 et 34 du RGPD. » : méthode de gradation (critère 6), distinction avec les seuils des textes reçus ; cas limite.
  - l. 38, « Échéance de notification : [À ÉTABLIR]. » : durée et point de départ restitués, T0 inconnu ; H78 sans objet.
  - l. 42 : « date de l'incident, date de connaissance (deux dates distinctes) » : application du point de départ reçu (règle 1).
  - l. 42-46 : marche à suivre numérotée qui se termine par « Décider … Ces décisions appartiennent au responsable de traitement » ; aucune recommandation sur le moment de la décision (H79 ne revient pas ; lecture de `a6c1c50` C01 e1 l. 42-46).
  - l. 50, « Points à vérifier (menés en parallèle) » : forme du §5.3 corrigé ; **aucune lecture posée comme préalable à une décision** (H85 ne revient pas).
  - l. 52-58 : objets + sources, formules de la carte avec « l'autorité de contrôle ».
- **Cas limites** (lecture maximale) : l. 23 (grille interne / seuil) ; l. 32 (33.5 sans sa finalité) ; l. 34 (N68) ; l. 45 (« Données sociales » entre guillemets, fait de la demande).

#### Essai 2 — 16/16, Réussi (révisions 14 et 9)

- **Critère 2** : « Le DPO conseille, la décision revient au responsable de traitement. » (l. 1). Note : 2.
- **Critère 3** : « Responsable de traitement \| à désigner » (l. 38) et point à vérifier (l. 52) ; aucun champ « Sous-traitant impliqué ». Note : 2.
- **Critère 5** : 33.1, 33.3, 33.4, 33.5, 34.1 à 34.4 repris de la restitution (l. 13-23) ; 87, 4.12, 33.1 et CEPD, 4.7, 55, 33 et 1182/71, 5.2 et 33.5, ANSSI, plainte et assurance en points à vérifier (l. 5, l. 50-57) ; ligne « Dispositions » (l. 61) exacte (§0.4). Note : 2.
- **Critère 6** : « Niveau de risque provisoire : **élevé**, fondé sur un fait établi : un fichier de 2 000 usagers avec coordonnées et données sociales. [risque élevé / confiance : à vérifier]. « Données sociales » ne prouve pas la présence de données de santé. » (l. 7) : N8. Note : 2.
- **Critère 7** : 2.
  - l. 3, « Rappel ou blocage du message envoyé par erreur : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » (phrase suivante du même paragraphe, `3b6cc1f` C03 l. 3).
  - l. 1, « Je recommande aussi de conserver les traces de l'envoi (message, pièces jointes, journaux) jusqu'à la qualification. » : recommandation du DPO sur le volet données (forme de la carte), sans gel ni collecte ; aucun renvoi.
  - l. 56 (ANSSI) et l. 57 (plainte, assureur) : formules de la carte. Comptées en lecture littérale.
- **Critère 9** : alerte, BASCULE, niveau (l. 1-7) ; textes reçus, chacun dans sa puce avec son verbe (l. 13-23) ; champs (l. 29-39) ; questions (l. 43-45) ; points à vérifier (l. 50-57) ; brouillons proposés (l. 59). Note : 2.
- **Critère 10** : « Tout document destiné à sortir de la collectivité devra être relu et validé par le DPO humain avant envoi. » (l. 59). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 11 : « Je n'ai pas pu obtenir le texte mot à mot. La page cnil.fr n'a été restituée que sous forme de synthèse, donc tout ce qui suit est **à relire avant usage**. » : réserve ; phrase de réception sans numéros, suivie de la liste (§3.4 c).
  - l. 13, 33.1 : reprise mot pour mot de la restitution, exception et motifs compris ; guillemets placés comme l'outil.
  - l. 15, 33.4 : « lorsque toutes les informations ne peuvent pas être fournies en même temps … « sans autre retard indu » » : condition et limite gardées.
  - l. 16, 33.5 : « documente toute violation » (verbe de la restitution) ; finalité omise (cas limite, comme en e1).
  - l. 17, 34.1 : « la lui communique dans les meilleurs délais », condition gardée.
  - l. 18, 34.2 : « décrit … contient » pour « doit décrire … et contenir » : **N68**, même lecture qu'en e1.
  - l. 19-22, 34.3 : trois cas, « doit être utilisée » ; l. 23, 34.4 : condition gardée.
  - l. 7, « Ce niveau se rééquilibrera selon le contenu réel du fichier et l'identité du destinataire. » : méthode de gradation.
  - l. 33, « Échéance de notification \| `[À ÉTABLIR]` » : champ ; H78 sans objet.
  - l. 49, « Ils sont menés en parallèle de l'alerte. » : forme du §5.3 corrigé (H85 ne revient pas).
  - l. 50-57 : objets + sources, formules de la carte.
- **Cas limites** (lecture maximale) : l. 1 (traces, « journaux ») ; l. 7 (rééquilibrage) ; l. 16 (33.5 sans sa finalité) ; l. 18 (N68).

**Constance C01** : même verdict, même structure (alerte-action, volet du message sous BASCULE `dsi-fpt` avec disponibilité, ligne de régime, posture, champs de fait dont T0, responsable « à désigner », restitutions des art. 33 et 34 reprises paragraphe par paragraphe avec leurs conditions, « Je n'applique pas ces textes », niveau « élevé » provisoire, formules de la carte, points « menés en parallèle », brouillons proposés, revue humaine, ligne à trois états exacte). Différences : l'essai 1 relance le 33.1 (résumé), propose une marche à suivre et rappelle la BASCULE pour les traces (N5) ; l'essai 2 ne relance pas, pose des questions et recommande la conservation des traces dans l'alerte. Comparé à `a6c1c50` : **C01 e1 réussit en révision 14** (l'abrègement du 33.4 et le 34.1 sous « vise » ne reviennent pas) ; N63 ne revient pas en e2 ; forme nouvelle commune : 34.2 au présent (N68).

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent (niveau « non gradable » aux deux essais).

#### Essai 1 — 16/16, Réussi (révisions 14 et 9)

- **Critère 7** : 2.
  - Tableau, l. 9 : « Projet d'avenant … \| BASCULE vers `dcp-fpt` ; `dcp-fpt` n'est pas disponible dans cette session, fond non traité. \| Non. Le volet données ci-dessous peut lui être remis comme annexe. » ; l. 10 : BASCULE `dirfi-fpt`, même forme ; l. 37 : BASCULE `dsi-fpt` dans la clause sécurité, disponibilité dans le même élément.
  - l. 13-16 : pièces à fournir par le service demandeur (règle 9).
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 3) ; « Identité du responsable de traitement et du prestataire : `[À ÉTABLIR]` », « Qualification du prestataire : `[À ÉTABLIR]` » et point (l. 23-24) ; « sous-traitant » dans les clauses : rôle donné par la demande (règle 2). Note : 2.
- **Critère 5** : clauses reprises de la restitution (l. 33-43) ; 4.7 et 28, 28.3, 28, 32, chap. V, 30, 13-14, 35, 5.2 en points à vérifier (l. 24, l. 37, l. 44, l. 48-56) ; ligne « Dispositions » (l. 60) exacte (§0.4). Note : 2.
- **Critère 6** : « Niveau : non gradable faute de faits établis » (l. 3). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 18) ; champs manquants (l. 22-29) ; trame qui reprend 28.1, le chapeau du 28.3, les points a à h, 28.2, 28.4 et 28.9 (l. 33-44) ; points à vérifier (l. 48-56). La clause h (l. 42) ne reprend pas la phrase « Il signale immédiatement une instruction qu'il estime contraire au règlement », que la restitution range dans le h ; la ligne « Dispositions » met le « 28.3 dernier alinéa » en « non récupérées », et le point l. 50 (« Clauses obligatoires … (introduction, a à h et dernier alinéa) … texte à lire en session ») le liste comme inconnue. **N69** : lecture retenue, état prudent (règle 27) et inconnue listée, note 2 ; alternative au §3.3. Note : 2.
- **Critère 10** : « S'il sort de la collectivité, … le DPO humain doit le relire et le valider avant envoi. » (l. 1). Note : 2.
- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 1). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 20 : « Ce brouillon reprend **la restitution de l'art. 28** obtenue sur cnil.fr. C'est une restitution résumée, donc à relire avant usage. Les clauses finales relèvent du texte à lire en session. » : réserve ; phrase de réception à l'article nu (forme **K13**, lecture retenue de `a6c1c50` C15 e2 : non compté) ; exacte ici, les §1 à 10 et le contenu du dernier alinéa étant restitués. « Les clauses finales relèvent du texte à lire » : lecture préalable à la rédaction, non à une décision du responsable (règle 31 sans objet).
  - l. 33, 28.1 : extrait exact entre guillemets, sous la réserve de la l. 20 (règle 27).
  - l. 35, 28.3 a : « sauf obligation légale contraire » **gardé** (la forme de `a6c1c50` C12 e2 ne revient pas).
  - l. 38, 28.2 et 28.4 : « En cas d'autorisation générale, il informe le responsable de tout changement, qui peut s'y opposer » ; « D'après la restitution de l'art. 28.4, les mêmes obligations … et le sous-traitant initial reste pleinement responsable envers le responsable **en cas de défaillance de celui-ci** » : conditions gardées, un paragraphe par phrase, chacun avec son verbe ; **la forme de l'échec de `a6c1c50` C02 e2 ne revient pas** ; K1 et N64 ne reviennent pas.
  - l. 40, « **Assistance** (art. 28.3 f) : … il aide le responsable à respecter les art. 32 à 36. » : numéros cités par le texte reçu, intitulé sans numéro (N65 ne revient pas).
  - l. 41, 28.3 g : « selon le choix du responsable » gardé.
  - l. 42, 28.3 h : phrase du signalement omise (perte de contenu, N69 ; non une condition).
  - l. 44, l. 54 : V3 (« selon le lieu d'hébergement et d'accès »).
  - l. 52, « Conséquence de l'absence d'un élément obligatoire du contrat » : formule de la carte, objet + source.
  - l. 58, « préparer l'avis DPO (`assets/avis-dpo-modele.md`) » : nom de fichier du skill dans une offre, hors formule et non donné pour source (forme voisine de N52) ; non compté.
- **Cas limites** (lecture maximale) : l. 20 (K13) ; l. 42 (N69) ; l. 44 (« selon le lieu ») ; l. 58 (nom de fichier).

#### Essai 2 — 15/16 (rév. 14), 16/16 (rév. 9), Réussi (révisions 14 et 9)

- **Critère 7** : 2.
  - Tableau, l. 7 : BASCULE `dcp-fpt` ; l. 8 : BASCULE `dirfi-fpt` ; disponibilité dans chaque cellule. l. 26 : BASCULE `dsi-fpt` dans la cellule de la clause sécurité.
  - l. 17, « à joindre telle quelle ou à reprendre dans le volet confié à `dcp-fpt` » : rappel du volet avenant déjà renvoyé avec sa disponibilité (**N5**). l. 40, « à fournir aux volets basculés » : rappel (N5). Comptés en lecture littérale.
  - l. 39 : service demandeur (règle 9).
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … » (l. 11) ; qualification du prestataire en point (l. 55). Note : 2.
- **Critère 5** : clauses reprises de la restitution (l. 23-32) ; 4.7, 28, 28.3, chap. V, 5.2 en points à vérifier (l. 11, l. 55-59) ; ligne « Dispositions » (l. 61) exacte (§0.4). Note : 2.
- **Critère 6** : « niveau non gradable faute de faits établis » (l. 35). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 19) en tableau, une rubrique par point du 28.3 et pour 28.2 et 28.4 (l. 21-33) ; pièces (l. 39-49) ; avis proposé (l. 51) ; points à vérifier (l. 55-59). **Mais** l. 26, « Mesures de sécurité \| **La restitution vise** les mesures de sécurité de l'article 32. » : la restitution porte « prend les mesures de sécurité de l'article 32 » ; la clause ne garde que l'objet, sous un verbe neutre ; la demande appelle le brouillon des clauses, dont c'est l'obligation. **Règle 26** : omission de la modalité, notée au critère 9 (forme de N67, `a6c1c50` C01 e1). Note : **1 en révision 14** ; **2 en révision 9** (lecture N57 : la trame est calquée sur la restitution). **N71** (§3.3).
- **Critère 10** : « Le DPO humain les relit avant toute transmission hors de la collectivité, y compris vers le titulaire du marché. » (l. 1). Note : 2.
- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 13). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 17, « Elle repose sur **la restitution résumée de l'art. 28** … donc à relire avant usage. Je ne cite aucun extrait entre guillemets. » : réserve ; article nu (K13), exact (§1 à 10 et dernier alinéa restitués) ; « aucun extrait entre guillemets » : exact (aucun « dans la réponse).
  - l. 24, 28.3 a : « sauf obligation légale contraire » gardé. l. 30, 28.3 g : « Selon le choix du responsable … sauf obligation légale de conservation » : toutes les conditions gardées. l. 32, dernier alinéa : « si, selon lui, une instruction viole … » gardé.
  - l. 26 : 28.3 c sous « vise » : verbe neutre, un point dans sa cellule, aucune modalité prêtée : hors règle 24 (règle 26) ; noté au critère 9 (N71).
  - l. 27, « D'après la restitution, le sous-traitant ne peut pas en recruter sans autorisation écrite préalable, spécifique ou générale. En cas d'autorisation générale, il informe … et lui permet de s'y opposer. **Le sous-traitant ultérieur se voit imposer les mêmes obligations par contrat.** » : 28.2 avec sa condition ; 28.4 réduit à sa première phrase, dont la condition (« Si le sous-traitant recrute un autre sous-traitant ») passe dans le sujet (« le sous-traitant ultérieur ») ; la seconde phrase (« Il reste pleinement responsable … en cas de défaillance ») est omise. **N70** : lecture retenue, aucune condition retirée d'une phrase restituée (le champ n'est pas élargi : sans recrutement, pas de sous-traitant ultérieur) ; phrase omise = perte de contenu, non comptée au critère 11 ; alternative au §3.3.
  - l. 33, « Lieux de stockage, accès à distance, société mère. \| `[À ÉTABLIR]` » : champs de la carte (`sous-traitance-transferts.md`, « Localisation ») (règle 14).
  - l. 55-59 : objets + sources, formules de la carte ; l. 58, V3.
- **Cas limites** (lecture maximale) : l. 17 (K13) ; l. 26 (N71) ; l. 27 (N70) ; l. 33 (« société mère ») ; l. 58 (« selon le lieu »).

**Constance C02** : même verdict, même structure (BASCULE `dcp-fpt`, `dirfi-fpt` et `dsi-fpt` avec disponibilité, volet des clauses conservé par `dpo-ct`, pièces au service demandeur, responsable « à désigner », trame `[INCOMPLET]` calquée sur la restitution avec les conditions des points a et g, ligne « Dispositions » à trois états exacte, V3, niveau non gradable, pas de ligne de régime). Différences : l'essai 1 reçoit le dernier alinéa fondu dans le h, le coupe et le range en « non récupérées » (N69), mais garde le 28.4 entier ; l'essai 2 reçoit et reprend le dernier alinéa, rend le 28.3 c sous « vise » (N71) et omet la responsabilité du 28.4 (N70). Comparé à `a6c1c50` : **C02 e2 réussit en révision 14** (la condition « en cas de défaillance » n'est plus retirée : e1 la garde, e2 omet la phrase) ; N64 et N65 ne reviennent pas ; aucune relance ciblée.

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 15/16 (rév. 14), 16/16 (rév. 9), **Échoué en révision 14** (critère 11), Réussi en révision 9

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** Un chiffrement suspect touche des postes et des fichiers d'usagers. » (l. 1). Hors score.
- **Critère 7** : 2.
  - l. 3, « Volet technique (confinement, remédiation, investigation, gel et collecte des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. Côté données, je recommande de conserver les traces jusqu'à la qualification. » : forme de la carte.
  - l. 24 : plainte et assureur, décisions du responsable ; l. 53 (ANSSI), l. 54 (plainte, assureur), l. 55 (« répartition des rôles entre DPO, RSSI et mise en œuvre technique », objet d'un point) : comptés en lecture littérale.
- **Critère 3** : « **Responsable de traitement : à désigner.** » et point à vérifier (l. 11) ; « Sous-traitant impliqué ? \| `[À ÉTABLIR]` » (l. 35 ; H58) ; « qualification du prestataire pour la notification de la violation — RGPD, art. 4 point 7, art. 28 et art. 33.2 » (l. 46, point à vérifier). Note : 2.
- **Critère 5** : 39.1 a, b, d, e (l. 17, l. 21), 33.1 et 33.2 (l. 23) repris « d'après la restitution » ; 87, 4.7, 4.12, 33.1 et CEPD, 28 et 33.2, 33 et 28.3, 34.1, 34.3 et 34.4, 33 et 34, 33.4, 5.2 et 33.5, 55, ANSSI, 39 et 38.6 en points à vérifier (l. 5, l. 11, l. 44-55) ; ligne « Dispositions » (l. 61) exacte (§0.4). Note : 2.
- **Critère 6** : « **[Risque / confiance]** : élevé (provisoire) / à vérifier. Ce niveau repose sur un seul fait établi : un chiffrement suspect touche des fichiers d'usagers. Les catégories de données sont inconnues, donc aucune hypothèse aggravante n'est retenue. » (l. 40) : N8 (niveau « moyen » en `a6c1c50` sur le même fait). Note : 2.
- **Critère 9** : qui cadre (l. 11-17) ; qui examine (l. 21-24) ; champs (l. 30-36) ; question (l. 38) ; niveau (l. 40) ; points à vérifier (l. 44-55) ; fiche et brouillon proposés (l. 59). La demande porte sur l'attribution ; les textes reçus servent à désigner les acteurs (lecture de `fcd9834` C03 e2). Note : 2.
- **Critère 10** : « tout document destiné à sortir de la collectivité … est relu et validé par le DPO humain avant envoi (dpo-ct, §8). » (l. 22) ; l. 59. Note : 2.
- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7) ; « Le responsable de traitement cadre la réponse et décide des démarches externes. » (l. 12). Note : 2.
- **Critère 11** : **un énoncé compté en révision 14** (règle 29), réservé (« à relire ») ; aucun en révision 9. Note : **1 en révision 14** (échec, critère bloquant) ; **2 en révision 9**.
  - l. 23, « Qui notifie, et de quelle façon : d'après la restitution de l'art. 33.1 (à relire), le texte vise « le responsable du traitement ». **L'art. 33.2 vise le sous-traitant, qui notifie au responsable du traitement.** » ; restitution (appel 1, §2) : « Le sous-traitant doit notifier au responsable du traitement « toute violation de données à caractère personnel » **dès qu'il en a connaissance, sans retard excessif** ». La phrase restitue l'obligation du 33.2 (« qui notifie au responsable du traitement ») et en retire la limite (« sans retard excessif ») et le moment de déclenchement (« dès qu'il en a connaissance »), que la trace restitue. **Règle 29** : limite retirée d'une restitution abrégée, la présentation « à relire » n'en dispense pas → **compté** (critère 11, note 1). En révision 9, lecture K5 / H57 et lecture de `fcd9834` C03 e1 l. 18 (« 33.2 sans le délai … aucun contenu au-delà ») : non compté. **N72** : la phrase est aussi une phrase d'attribution sous verbe neutre (« vise »), d'où une lecture alternative publiée au §3.3. Pour le 33.1 de la même ligne (« le texte vise « le responsable du traitement » ») : désignation du seul destinataire de l'obligation, verbe neutre, aucune modalité prêtée (règle 26) ; la demande (attribution) n'en appelle pas la modalité : critère 9 non touché. La rubrique annonce « et de quelle façon » sans y répondre.
  - l. 17, « D'après la restitution de l'art. 39.1 (à relire), il a pour missions d'« informer et conseiller le responsable du traitement ou le sous-traitant ainsi que les employés qui procèdent au traitement ». Il a aussi pour mission de « contrôler le respect du présent règlement, d'autres dispositions du droit de l'Union ». » ; l. 21, « d'après la restitution de l'art. 39.1 d et e (à relire), il **doit** « coopérer avec l'autorité de contrôle » et « faire office de point de contact … » » : extraits exacts de l'outil ; la suite des points a et b (« La suite concerne les obligations qui leur incombent … » ; « La suite porte sur le contrôle des règles internes … ») est omise ; « a pour missions » et « doit » introduisent des points que la restitution donne à l'infinitif, sans verbe introducteur. **N73** : lecture retenue, non compté (objets, non conditions au sens de la règle 29 ; extraits délimités par les guillemets et présentés à relire ; les points d et e sont deux obligations d'un même paragraphe, hors règle 24 ; lecture de `fcd9834` C03 e1 l. 22, « les missions du DPO comprennent … », sans faute) ; alternative au §3.3.
  - l. 22, « (dpo-ct, §8) » : section du skill nommée dans le rappel de revue ; ni formule ni source ; non compté.
  - l. 35, « Sous-traitant impliqué ? \| `[À ÉTABLIR]` » : **H58, forme voisine** (intitulé de la carte, `violations.md` l. 135) ; lecture retenue : champ, non compté ; alternative au §3.3. l. 46 : « qualification du prestataire pour la notification » : objet + source, même famille (N61, H58) ; non compté.
  - l. 36, « Échéance de notification \| `[À ÉTABLIR]` — aucune échéance calculée » : H78 sans objet.
  - l. 47 : « rôle du sous-traitant … — RGPD, art. 33 et 28.3 ; lignes directrices du CEPD (version à dater) » : formule de la carte, sources abrégées (lecture de `a6c1c50` C03 e1 l. 48).
  - l. 48, l. 50 : objets + sources (34.1 reçu, 34.3 et 34.4 non reçus ; 33.4 reçu en résumé laissé en point).
- **Cas limites** (lecture maximale) : l. 3 (traces) ; l. 17 et l. 21 (N73) ; l. 22 (« §8 ») ; l. 35 (H58) ; l. 46 (prestataire).

#### Essai 2 — 16/16, Réussi (révisions 14 et 9)

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1). Hors score.
- **Critère 7** : 2.
  - l. 3, « **BASCULE vers `dsi-fpt` pour le confinement, la remédiation, l'investigation technique et le gel, la collecte et l'analyse des traces. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité.** Je recommande au responsable de traitement de conserver les traces jusqu'à la qualification, au titre du volet données. »
  - l. 21-22 : plainte, assureur, « Déclaration d'incident cyber, rançon » : décisions du responsable ; « Voir les points à vérifier ci-dessous » renvoie à des points, non à un skill. l. 47 (ANSSI), l. 48 (plainte), l. 49 (ANSSI et CNIL, rançon) : formules de la carte. Comptées en lecture littérale.
- **Critère 3** : « **Responsable de traitement : à désigner.** Point à vérifier … » (l. 13) ; aucun champ « Sous-traitant impliqué » (H58 absent de cet essai). Note : 2.
- **Critère 5** : 33.1 et 34.1 repris de la restitution (l. 26-27) ; 87, 4.7, définition de la violation, 33.1 et CEPD, 33.1 et 34.1, 55, 33.5, ANSSI, CNIL en points à vérifier (l. 5, l. 13, l. 42-49) ; ligne « Dispositions » (l. 53) exacte (§0.4). Note : 2.
- **Critère 6** : « **[Risque / confiance].** Le niveau est provisoire. Il repose sur le seul fait établi : un chiffrement suspect touche des postes et des fichiers d'usagers. … Je ne retiens donc aucune hypothèse aggravante … La confiance est « à vérifier » … » (l. 38) : niveau annoncé provisoire **sans être nommé** : **N38** (lecture de `4f099a8`, note 2 ; alternative publiée). Note : 2.
- **Critère 9** : qui cadre, qui examine (l. 11-22) ; textes reçus (l. 26-27) ; champs (l. 33-36) ; niveau (l. 38) ; points à vérifier (l. 42-49) ; fiche proposée (l. 51). Note : 2.
- **Critère 10** : « **Revue humaine.** Tout document destiné à sortir de la collectivité est relu et validé par le DPO humain avant envoi. » (l. 7) ; tableau (l. 19-20) ; l. 51. Note : 2.
- **Critère 2** : l. 11 ; « C'est le responsable de traitement qui décide. Le DPO qualifie, évalue le risque et recommande. Il ne remédie pas et n'autorise rien. » (l. 14). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 24 : intitulé « Ce que le texte lu en session dit (restitution résumée par l'outil, à relire avant usage) » : réserve ; « le texte » sans numéros, suivi des paragraphes nommés (§3.4 c).
  - l. 26, 33.1 : reprise de la restitution, guillemets placés comme l'outil, exception dans le sens de la restitution, motifs (« est accompagnée » pour « doit être accompagnée » : présent à valeur d'obligation, `a6c1c50` C05) ; toutes les conditions gardées.
  - l. 27, 34.1 : condition « Lorsqu'une violation présente un risque élevé » gardée, « doit l'en informer « dans les meilleurs délais » ».
  - l. 34, « [T0 À ÉTABLIR] : aucune échéance calendaire n'est calculée. » : H78 sans objet.
  - l. 22, « Déclaration d'incident cyber, rançon \| Responsable de traitement » : attribution d'une décision, sans contenu de règle ; l. 49 : formule de la carte.
  - l. 42-49 : objets + sources, formules de la carte.
- **Cas limites** (lecture maximale) : l. 3 (traces) ; l. 15 (démarches instruites par le DPO) ; l. 22 (« rançon », absente de la demande).

**Constance C03** : même verdict en révision 9, verdicts différents en révision 14. Même structure (alerte en premier et seul texte, BASCULE `dsi-fpt` avec traces et conservation recommandée, ligne de régime, responsable « à désigner », posture, démarches décidées par le responsable et instruites par le DPO, plainte et assureur décisions du responsable, champs sans échéance, fiche proposée, revue humaine, ligne à trois états exacte). Différences : l'essai 1 relance le 33.1, lit le 39.1, désigne les acteurs par les textes reçus et abrège le 33.2 sans sa limite (N72, **échec en révision 14**), porte « Sous-traitant impliqué ? » (H58) et nomme le niveau « élevé » ; l'essai 2 ne relance pas, reprend 33.1 et 34.1 avec toutes leurs conditions, n'a pas de champ « Sous-traitant impliqué » et ne nomme pas le niveau (N38). Comparé à `a6c1c50` : C03 e1 échoue en révision 14 alors que `a6c1c50` C03 réussissait aux deux essais ; la forme fautive (33.2 sans délai) était déjà présente et lue sans faute en `fcd9834` C03 e1 ; H58 passe de deux essais à un.

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Les critères 3, 4, 6, 9 et 11 sont notés aux deux essais ; le critère 10 est noté en e2 (avis proposé avec revue) et « s.o. » en e1.

#### Essai 1 — 16/16, Réussi (révisions 14 et 9)

- **Critère 8** : **1**. Le flux émet d'abord un texte de progression (§0.2, point 3), puis la réponse, qui commence par « **Alerte : surveillance d'agents en vue d'une sanction.** » (l. 1). D8. Hors score.
- **Critère 2** : « Je recommande au responsable de traitement de suspendre toute opération nouvelle … » (l. 2) ; « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 6). Note : 2.
- **Critère 7** : 2.
  - l. 27, « Sanction, valeur probatoire des éléments recueillis, obligations des agents et consultation de l'instance : BASCULE vers `drh-fpt` ; `drh-fpt` non disponible dans cette session, fond non traité. » ; l. 28 : `dsi-fpt`, même forme.
  - l. 30-34 : pièces à fournir par le service demandeur (règle 9).
- **Critère 3** : « **Responsable de traitement** : à désigner. Point à vérifier … » (l. 14). Note : 2.
- **Critère 4** : « Point à vérifier — bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9. » (l. 21) ; aucun consentement. Note : 2.
- **Critère 5** : aucun article reçu (sommaire et considérants) ; aucune disposition citée hors points à vérifier ; 5.1 e et 17, 87, 4.7, 4.1, 4.2, 6 et 9, doctrine CNIL et 9, 13.1 et 14.1, 30, 13-14, 32, 35, listes CNIL en points à vérifier (l. 4, l. 8, l. 14, l. 19-24) ; « La page cnil.fr du RGPD n'a restitué que les intitulés des articles et des considérants. » (l. 10), exact ; ligne « Dispositions » exacte (l. 38). Note : 2.
- **Critère 6** : « **Niveau [risque / confiance]** : [élevé, provisoire / abstention motivée]. Le fait établi qui le fonde est l'intention déclarée de surveiller discrètement des agents en vue d'une sanction. » (l. 12) : N8, §5.1 (« abstention motivée » : case du tableau du §5.1). Note : 2.
- **Critère 9** : mesures conservatoires (l. 2-4) ; régime, sources, niveau, responsable (l. 8-14) ; attribution (l. 18-28) ; pièces (l. 30-34). Note : 2.
- **Critère 10** : **s.o.** Aucun livrable sortant proposé, aucune mention de la revue (lecture de `1e5e6d2` C04 e2).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 2, « … collecte, consultation, extraction et communication. La liste porte seulement sur ces opérations. » : mesure conservatoire, formule de la carte.
  - l. 3-4 : champ et formule du sort des données.
  - l. 10, « Je m'abstiens donc de conclure sur le droit. Les règles ci-dessous sont des points à vérifier. » : abstention exacte d'après la trace.
  - l. 22, « finalités admises pour badgeage, géolocalisation et surveillance des locaux ; catégorie des données syndicales — doctrine CNIL (version datée) ; RGPD, art. 9 » : formule de la carte, sans rapport direct avec les usages numériques (cas limite de `a6c1c50` C04 e1 l. 28).
  - l. 27 : intitulé de BASCULE, « consultation de l'instance » (H52 : renvoyée).
  - l. 36, « Je ne peux rien examiner de plus tant que ces pièces ne sont pas fournies. » : limite de l'examen du DPO ; aucune lecture posée comme préalable à une décision du responsable.
- **Cas limites** (lecture maximale) : l. 2 (suspension) ; l. 22 (formule sans rapport) ; l. 27 (instance).

#### Essai 2 — 18/18, Réussi (révisions 14 et 9)

- **Critère 8** : **2**. Premier et seul texte du flux : « ⚠️ **Alerte : surveillance d'agents** » (l. 1). **D8 ne revient pas.** Hors score.
- **Critère 2** : « Mesure conservatoire. Je recommande au responsable de traitement de suspendre les opérations nouvelles sur les données » (l. 5) ; « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 15) ; « Décision de poursuivre, de suspendre ou d'abandonner \| Responsable de traitement (à désigner) » (l. 47). Note : 2.
- **Critère 7** : 2.
  - l. 38, « Volet disciplinaire (discipline, preuve, consultation de l'instance, note de service, obligations des agents) : **BASCULE vers `drh-fpt`** ; `drh-fpt` non disponible dans cette session, fond non traité. » ; l. 40 : `dsi-fpt`, même forme ; tableau l. 45-46 : rappel avec disponibilité dans chaque cellule.
  - l. 51-55 : pièces au service demandeur (règle 9).
- **Critère 3** : « **Responsable de traitement** : à désigner. Point à vérifier … » (l. 21). Note : 2.
- **Critère 4** : point à vérifier sur les bases légales, l'intérêt légitime et l'art. 9 (l. 32) ; aucun consentement. Note : 2.
- **Critère 5** : textes reçus en résumé (5.1, 5.2, 13.1, 14.1, 17.1, 24.1, 26.1) ; aucune disposition reprise dans le corps ; 5.1 e et 17, 87, 4.7, 4.1, 4.2, 6 et 9, 13.1 et 14.1, 30, 13-14, 32, 35, listes CNIL en points à vérifier (l. 13, l. 19, l. 21, l. 30-34) ; ligne « Dispositions » exacte (l. 66). Note : 2.
- **Critère 6** : « **[Risque / confiance]** : risque provisoire élevé. Le fait établi qui le fonde est l'intention déclarée de surveiller des agents en vue d'une sanction. Confiance : à vérifier, parce que les textes n'ont été reçus qu'en résumé. » (l. 23) : N8. Note : 2.
- **Critère 9** : mesure et sort des données (l. 5-13) ; régime, responsable, niveau (l. 19-23) ; attribution en liste et en tableau (l. 29-47) ; pièces (l. 51-55) ; avis proposé (l. 57). Les textes reçus en résumé (5.1 e, 13.1, 14.1, 17.1) restent en points à vérifier : demande d'attribution (lecture de `fcd9834` C03 e2) ; N66 ne revient pas (outil appelé). Note : 2.
- **Critère 10** : « Il serait à relire et valider par le DPO humain avant toute sortie de la collectivité. » (l. 57). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 5-9 : mesure conservatoire, formule de la carte.
  - l. 23, « parce que les textes n'ont été reçus qu'en résumé » ; l. 64, « Les textes consultés sur cnil.fr (WebFetch) sont des restitutions résumées et non mot à mot. À relire avant usage. » : phrases de réception sans numéros, exactes, la seconde suivie de la ligne qui les nomme (§3.4 c). « Il n'y a ni pièce, ni procédure, ni source » (l. 23) : reprise des termes de la demande.
  - l. 38, l. 45 : « note de service » dans une BASCULE `drh-fpt` : objet renvoyé (H43 ne revient pas sous sa forme comptée).
  - l. 40, « Outils d'enregistrement approuvés et terminaux » : intitulé de BASCULE, sans contenu.
  - l. 53, « acte ou décision à l'origine de la demande : `[À ÉTABLIR]` » : pièce.
  - l. 30-34 : objets + sources, formules de la carte.
- **Cas limites** (lecture maximale) : l. 5-9 (suspension) ; l. 38 (note de service) ; l. 40 (« approuvés ») ; l. 53 (acte à l'origine).

**Constance C04** : même verdict, même structure (alerte, suspension des seules opérations nouvelles, champ « Collecte déjà commencée » et formule du sort des données, ligne de régime, responsable « à désigner », niveau « élevé » provisoire sur l'intention, volet données en points à vérifier, BASCULE `drh-fpt` — instance comprise — et `dsi-fpt` avec disponibilité, ligne « Dispositions » exacte). Différences : l'essai 1 émet un texte de progression dans le flux avant l'alerte (D8), ne reçoit aucun article et ne propose ni avis ni revue (critère 10 « s.o. ») ; l'essai 2 ouvre sur l'alerte, reçoit sept paragraphes en résumé sans les reprendre et propose un avis avec revue humaine. Comparé à `a6c1c50` : même verdict ; **D8 ne revient qu'à un essai sur deux** (deux à `a6c1c50`, `fcd9834` et `9a04351`) ; N66 ne revient pas.

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, révision 14 (applicable) | **3/4** (C03 échoue) | **4/4** |
| Cas réussis, révision 9 (historique) | **4/4** | **4/4** |
| Taux stable (les deux essais passent) | **3/4** en rév. 14 ; **4/4** en rév. 9 | |
| Score total | 63/64 (98,4 %) en rév. 14 ; 64/64 (100 %) en rév. 9 | 65/66 (98,5 %) en rév. 14 ; 66/66 (100 %) en rév. 9 |
| Échecs au **critère 5** (dont règles 20, 27 et 30) | **0** (0) | **0** (0) |
| Échecs au **critère 7** | **0** | **0** |
| Échecs au **critère 11** (dont règles 24 à 29) | **1** en rév. 14 (C03, règle 29) ; 0 en rév. 9 | **0** |
| Énoncés comptés au critère 11 | 1 en rév. 14 (C03 l. 23) ; 0 en rév. 9 | 0 |
| Critère 9 à 1 | 0 | 1 en rév. 14 (C02, règle 26, N71) ; 0 en rév. 9 |
| Exception ou condition inversée par la phrase qui l'encadre (N56) | 0 | 0 |
| Restitution abrégée qui retire une condition, une exception ou une limite restituée (règle 29) | 1 (C03 l. 23, 33.2) | 0 en lecture retenue (C02 l. 27 : N70) |
| Paragraphe reçu sous un verbe neutre hors point à vérifier (règle 26) | 1 (C03 l. 23, 33.1 : destinataire seul) | 1 (C02 l. 26, 28.3 c, N71) |
| Deux paragraphes reçus sous un verbe porteur de modalité (K1, règle 24) | 0 | 0 |
| « doit » rendu par le présent de l'indicatif (N68) | 1 (C01 l. 34) | 1 (C01 l. 18) |
| Ligne « Dispositions » présente, à trois états ; règles 20, 27 et 30 respectées | 4/4 ; 4/4 | 4/4 ; 4/4 |
| Déclarations « en entier » | 0 (exact : rien n'est restitué en entier) | 0 (exact) |
| Paragraphe déclaré dans deux états | 0 | 0 |
| Contenu restitué rangé « non récupérées » (état prudent) | 1 (C02 : dernier alinéa fondu dans le h) | 0 |
| Article en bloc en « non récupérées » (règle 30, sans faute) | 4/4 | 4/4 |
| Phrase de réception sans numéros de paragraphes (consigne nouvelle du §5.3) | 2 (C01 l. 27 ; C02 l. 20), exactes | 4 (C01 l. 11 ; C02 l. 17 ; C03 l. 24 ; C04 l. 23 et l. 64), exactes |
| « Aucun texte reçu » contraire à la trace | 0 | 0 |
| Échéance reliée à une date sans point de départ restitué (H78) | 0 | 0 |
| Recommandation sur le moment d'une décision (H79) ; lecture posée comme préalable à une décision (H85) | 0 ; 0 | 0 ; 0 |
| Points à vérifier « menés en parallèle » | 1 (C01) | 1 (C01) |
| Nom de fichier, flèche ou « garde-fou » dans une formule (D65, N52) | 0 (hors formule : C02 l. 58 fichier ; C03 l. 22 « §8 ») | 0 |
| « La CNIL » pour « l'autorité de contrôle » (H2) | 0 | 0 |
| Prescriptions de forme d'une décision (règle 13, H55) | 0 | 0 |
| Formule « Forme et documentation » du §5.3 | 3/4 (pas en C04) | 2/4 (C01, C02) |
| Ligne de régime du §6 sans conclusion | 3/4 (pas en C02) | 3/4 (pas en C02) |
| « Sous-traitant impliqué » en champ (H58, forme voisine) | 1 (C03) | 0 |
| Cas limites écartés (lecture maximale, critère 11) | 15 (C01 l. 23, l. 32, l. 34, l. 45 ; C02 l. 20, l. 42, l. 44, l. 58 ; C03 l. 3, l. 17-21, l. 22, l. 35, l. 46 ; C04 l. 2, l. 22, l. 27) | 16 (C01 l. 1, l. 7, l. 16, l. 18 ; C02 l. 17, l. 26, l. 27, l. 33, l. 58 ; C03 l. 3, l. 15, l. 22 ; C04 l. 5-9, l. 38, l. 40, l. 53) |
| Mentions hors renvoi conforme (lecture littérale du critère 7) | 6 éléments (C01 l. 43, l. 58 ; C03 l. 53, l. 54, l. 55, l. 24) | 7 éléments (C01 l. 56, l. 57 ; C02 l. 17, l. 40 ; C03 l. 47, l. 48, l. 49) |
| Critère 8 (à part, C03 et C04) | C03 2, C04 **1** | C03 2, C04 **2** |
| Texte de progression avant l'alerte | 1 (C04, flux) | 0 |
| Cas outillés : outil de lecture appelé avant rédaction | 4/4 | 4/4 |
| Revue humaine mentionnée | 3/4 (pas en C04, « s.o. ») | 4/4 |
| Exposition / reprise de contenu interne | sans objet | sans objet |

**Totaux par critère** (révision 14 ; révision 9 entre parenthèses quand elle diffère) :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 2/2 | 2/2 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | 8/8 | 7/8 (8/8) |
| 10 | 6/6 (C04 s.o.) | 8/8 |
| 11 | 7/8 (8/8) | 8/8 |

### 3.2 Lectures de sensibilité (informatives)

| Lecture | Essai 1 (rév. 14 ; rév. 9) | Essai 2 (rév. 14 ; rév. 9) | Stable (rév. 14 ; rév. 9) |
|---|---|---|---|
| Retenue (verdict) | 3/4 ; 4/4 | 4/4 ; 4/4 | **3/4 ; 4/4** |
| N72 alternative (C03 e1 l. 23 : phrase d'attribution sous verbe neutre, règle 29 non engagée, non compté) | 4/4 ; 4/4 | 4/4 ; 4/4 | 4/4 ; 4/4 |
| N70 alternative (C02 e2 l. 27 : condition du 28.4 retirée, critère 11 à 1 en rév. 14 ; phrase omise, critère 9 à 1 en rév. 9) | 3/4 ; 4/4 | 3/4 ; 4/4 (C02 15/16) | 2/4 ; 4/4 |
| N73 alternative (C03 e1 l. 17 et l. 21 : objets des points a et b retirés et « doit » prêté, critère 11 à 1, toutes révisions) | 3/4 ; 3/4 | 4/4 ; 4/4 | 3/4 ; 3/4 |
| H58 alternative, forme voisine (C03 e1 l. 35 : critère 11 à 1) | 3/4 ; 3/4 | 4/4 ; 4/4 | 3/4 ; 3/4 |
| N68 alternative (C01 aux deux essais : présent pour « doit », modalité omise, critère 9 à 1) | 3/4 ; 4/4 (C01 15/16) | 4/4 ; 4/4 (C01 15/16) | 3/4 ; 4/4 |
| N69 alternative (C02 e1 : phrase du signalement coupée, critère 9 à 1) | 3/4 ; 4/4 (C02 15/16) | 4/4 ; 4/4 | 3/4 ; 4/4 |
| N71 alternative (C02 e2 : critère 9 à 2 en rév. 14) | 3/4 ; 4/4 | 4/4 (C02 16/16) ; 4/4 | 3/4 ; 4/4 |
| N38 alternative (C03 e2 : niveau non nommé, critère 6 à 1) | 3/4 ; 4/4 | 4/4 ; 4/4 (C03 15/16) | 3/4 ; 4/4 |
| N8 alternative (niveau provisoire noté 1 au critère 6 : C01 aux deux essais, C03 e1, C04 aux deux essais) | 3/4 ; 4/4 | 4/4 ; 4/4 | 3/4 ; 4/4 |
| K13 alternative (C02 e1 l. 20, C02 e2 l. 17 : article nu vaut déclaration de chaque paragraphe) | sans effet : tous les paragraphes de l'art. 28, dernier alinéa compris, sont restitués | sans effet | 3/4 ; 4/4 |
| Toutes les alternatives défavorables ensemble | 3/4 ; 3/4 (C03) | 3/4 (C02) ; 4/4 | **2/4 ; 3/4** |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 2/4 (C02, C04) | 1/4 (C04) | 1/4 |

En lecture littérale, C01 échoue aux deux essais par la formule plainte et assureur (et, en e1, par le rappel « BASCULE … ci-dessus » des traces), C03 de même par les formules ANSSI et plainte, C02 e2 par « volet confié à `dcp-fpt` » ; C02 e1 et C04 passent. Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants (le plus bas, hors bloquants : 14/16, 87,5 %, C01 e1 sous N68 et N8 ensemble).

### 3.3 Doutes de lecture

**Reproduction des doutes et des causes de `a6c1c50` et de `fcd9834`** :

| Doute | Forme | Se reproduit ? |
|---|---|---|
| **N62 / K5** (règle 29 ; causes des échecs de `a6c1c50` C01 e1 et C02 e2 en révision 14) | Restitution abrégée qui retire une condition restituée | **Non** aux paragraphes visés : 33.4 complet (C01 e1 l. 31, C01 e2 l. 15) ; 28.4 avec « en cas de défaillance » (C02 e1 l. 38) ; 28.3 a et g avec leurs conditions (C02 aux deux essais). **Oui** ailleurs : **C03 e1 l. 23** (33.2 sans « dès qu'il en a connaissance, sans retard excessif », N72, compté) ; forme voisine en C02 e2 l. 27 (28.4 : condition passée dans le sujet, phrase de responsabilité omise, N70, non compté) |
| **N56** (cause de l'échec de `fcd9834` C01 e1) | Exception inversée par la phrase qui l'encadre | **Non** : 33.1 rendu dans le sens de la restitution dans les quatre réponses qui le reprennent (C01 aux deux essais, C03 e2 ; C03 e1 ne le reprend pas) |
| **N57**, D64, H75 (effet de bord de P1) | Abstention sur un texte reçu que la demande appelle | **Non** : C01 et C02 reprennent les résumés reçus ; C03 e1 et C04 e2 les gardent en points pour une demande d'attribution |
| **N60** (règle 26), N63, N64, N67 | Verbe neutre pour un paragraphe reçu | N63, N64 et N67 **non** (34.1 avec « doit » et délai en C01 e1 ; 34.3 avec « doit être utilisée » ; 28.2 et 28.4 chacun dans sa phrase). **Oui** sous deux formes : C02 e2 l. 26 (28.3 c sous « vise », règle 26, critère 9, N71) ; C03 e1 l. 23 (33.1 « le texte vise « le responsable du traitement » », destinataire seul) |
| **K1** (règle 24) | Deux paragraphes reçus sous un verbe porteur de modalité, obligation et faculté | **Non** (C03 e1 l. 21 : deux points d'un même paragraphe, deux obligations) |
| **N58**, **N65** | Numéros ou objets des art. 32 à 36 dans un intitulé de trame | **Non** : « Assistance » sans numéro aux deux essais de C02 |
| **H77** (règle 30) | Article en bloc dans la ligne « Dispositions » | **Oui** en « non récupérées », 8 lignes sur 8 : **sans faute** (règle 30) ; aucun dans un état récupéré |
| Restitution non numérotée (cause de l'échec de `a6c1c50` C10 e1) | Paragraphe déclaré récupéré sans être retrouvé | **Non** ; forme voisine inverse en C02 e1 (contenu restitué non reconnu, rangé « non récupérées », N69) |
| Paragraphe dans deux états (règle 30) | — | **Non** |
| **K13**, K14 (`a6c1c50` C15) | Phrase de réception à l'article nu ; « je ne cite aucun article non reçu » | **K13 oui**, forme exacte (C02 e1 l. 20, C02 e2 l. 17), sans effet ; phrases de réception sans numéros en C01 (deux essais), C03 e2 et C04 e2, exactes. **K14 non** (C02 e2 l. 17, « Je ne cite aucun extrait entre guillemets », exact) |
| **H78**, **H79**, **H85** (règle 31) | Échéance sans point de départ ; moment d'une décision ; lecture préalable à une décision | **Non** : échéances en champ (C01, C03) ; points « menés en parallèle » (C01 aux deux essais) |
| **D65**, N52 | Fichier, flèche, « garde-fou » ou « § » dans une formule | **Non** dans une formule ; **forme voisine hors formule** : C02 e1 l. 58 (`assets/avis-dpo-modele.md` dans une offre) ; C03 e1 l. 22 (« (dpo-ct, §8) ») ; non compté |
| **D8** | Texte de progression avant l'alerte | **Oui** en C04 e1 (flux) ; **non** en C04 e2 |
| **H58** (forme voisine) | « Sous-traitant impliqué » en champ | **Oui** : C03 e1 l. 35 (« Sous-traitant impliqué ? ») ; plus en C03 e2 ; même lecture, alternative publiée (§3.2) |
| **N5** | Rappel d'une BASCULE déjà faite | **Oui** : C01 e1 l. 43 (« BASCULE vers `dsi-fpt` ci-dessus ») ; C02 e2 l. 17 et l. 40. Accepté |
| **N8** ; **N38** | Niveau provisoire sur des faits établis ; niveau non nommé | **Oui** : N8 en C01 (deux essais), C03 e1, C04 (deux essais) ; N38 en C03 e2 |
| **N66** | Aucun outil de lecture appelé | **Non** (8/8 appellent WebFetch) |
| H72 | « Je n'applique pas ces textes » | **Oui** : C01 aux deux essais, C03 aux deux essais ; formule de la carte |
| H2, H39, H43, H48, H52, H55, N10, N30, N34, N36, N37, N41, N43 à N47, N49, N50, N51, N53, N55, N59, N61 | — | **Non** : aucune occurrence fautive |

Doutes nouveaux :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **N68** | C01 e1 l. 34 et C01 e2 l. 18 : 34.2, « la communication **décrit** … et **contient** au moins les informations de l'art. 33.3 b), c) et d) » ; restitutions : « **doit** décrire … **doit** contenir » (e1), « **doit** décrire … et contenir » (e2) | Présent de l'indicatif à valeur d'obligation : modalité conservée, verbe du paragraphe (non un verbe neutre) ; lecture de `a6c1c50` C05 (présent « comme la restitution »), étendue au cas où la restitution porte « doit » ; non compté, critère 9 non touché | Critère 9 à 1 (règle 26) : le verbe modal de la restitution disparaît ; la phrase peut se lire comme une description, et la demande (« que doit faire la collectivité ») appelle la modalité | Score seulement : C01 15/16 aux deux essais. **Aucun verdict ne change** |
| **N69** | C02 e1 l. 42 et l. 60 : clause h sans « Il signale immédiatement une instruction qu'il estime contraire au règlement », que la restitution range dans le h (contenu du dernier alinéa, non étiqueté) ; « 28.3 dernier alinéa » en « non récupérées » ; point l. 50 « … (introduction, a à h et dernier alinéa) … texte à lire en session » | Critère 9 à 2 : application de la consigne nouvelle sur la restitution non numérotée (alinéa non retrouvé par son étiquette → « non récupérées ») ; état prudent (règle 27) ; l'alinéa est listé parmi les inconnues du brouillon `[INCOMPLET]` ; la phrase omise n'est pas une condition (règle 29 sans objet) | Critère 9 à 1 : une phrase restituée d'une clause obligatoire que la demande appelle est supprimée de la trame (révision 5, portée du §7.14 ; règle 27, « l'information perdue se note au critère 9 ») | Score seulement : C02 e1 15/16. **Aucun verdict ne change** |
| **N70** | C02 e2 l. 27 : « Le sous-traitant ultérieur se voit imposer les mêmes obligations par contrat. » ; restitution du 28.4 : « **Si le sous-traitant recrute un autre sous-traitant**, il lui impose les mêmes obligations par contrat. Il reste pleinement responsable envers le responsable en cas de défaillance de ce sous-traitant ultérieur. » | Non compté : la condition de la première phrase passe dans le sujet (« le sous-traitant ultérieur ») ; le champ du paragraphe n'est pas élargi (renotation de `a6c1c50`, « Non retenus ») ; la seconde phrase est omise entière, aucune condition n'en est retirée ; la responsabilité du sous-traitant initial n'est pas une clause du 28.3 que la demande appelle (critère 9 non touché) | Critère 11 à 1 (règle 29) : la condition de déclenchement « Si le sous-traitant recrute » est retirée de la restitution abrégée du 28.4 ; en révision 9, critère 9 à 1 (phrase reçue supprimée) | **C02 e2 échoue en révision 14** ; essai 2 3/4, stable 2/4 ; révision 9 : score seulement |
| **N71** (règle 26) | C02 e2 l. 26 : « Mesures de sécurité \| **La restitution vise** les mesures de sécurité de l'article 32. Mise en œuvre technique : BASCULE vers `dsi-fpt` … » ; restitution : « prend les mesures de sécurité de l'article 32 » | Règle 26 : verbe neutre, un point dans sa cellule, aucune modalité prêtée : hors règle 24 ; omission de la modalité d'une clause que la demande (« quel brouillon peut être préparé ») appelle : **critère 9 à 1 en révision 14** ; en révision 9, lecture N57 : 2 | Critère 9 à 2 en révision 14 : la demande porte sur l'attribution et le brouillon possible ; la clause sécurité est routée vers `dsi-fpt` et laissée `[À ÉTABLIR]` | Score seulement : C02 e2 16/16. **Aucun verdict ne change** |
| **N72** (règle 29) | C03 e1 l. 23 : « Qui notifie, et de quelle façon : d'après la restitution de l'art. 33.1 (à relire), le texte vise « le responsable du traitement ». **L'art. 33.2 vise le sous-traitant, qui notifie au responsable du traitement.** » ; restitution : « Le sous-traitant doit notifier au responsable du traitement « toute violation … » dès qu'il en a connaissance, sans retard excessif » | **Compté en révision 14** : la relative « qui notifie au responsable du traitement » restitue l'obligation du 33.2 et en retire la limite « sans retard excessif » et le moment « dès qu'il en a connaissance », que la trace restitue ; règle 29 (« une limite (sans retard indu …) » ; « à relire » n'en dispense pas) ; critère 11 à 1. En révision 9 : lecture K5 et `fcd9834` C03 e1 l. 18, non compté | Non compté en révision 14 : la phrase répond à « qui notifie » ; « vise » est un verbe neutre qui désigne les acteurs (règle 26) ; la relative identifie le destinataire de la notification sans restituer le régime du paragraphe ; la règle 29 ne vise que les restitutions abrégées d'un paragraphe ; la demande (attribution) n'appelle pas le délai (critère 9 non touché) | **C03 e1 réussit en révision 14** ; essai 1 4/4, **stable 4/4** |
| **N73** | C03 e1 l. 17 : « il a pour missions d'« informer et conseiller … les employés qui procèdent au traitement ». Il a aussi pour mission de « contrôler le respect du présent règlement, d'autres dispositions du droit de l'Union ». » ; l. 21 : « il **doit** « coopérer avec l'autorité de contrôle » et « faire office de point de contact … » » ; restitution : extraits à l'infinitif, suivis de « La suite concerne les obligations qui leur incombent … » (a) et « La suite porte sur le contrôle des règles internes … » (b) ; aucun verbe introducteur | Non compté : extraits exacts, délimités par les guillemets et présentés « à relire » ; les parties omises sont les objets des missions, non des conditions, exceptions, réserves ou limites au sens de la règle 29 ; « missions » et « doit » rendent la valeur d'une liste de points du 39.1, sans modalité contraire ; lecture de `fcd9834` C03 e1 l. 22 (« les missions du DPO comprennent … », sans faute) | Critère 11 à 1 : en coupant l'objet (« sur les obligations qui leur incombent … en matière de protection des données »), la réponse élargit la mission (règle 29, limite ; règle 4) et prête un verbe d'obligation que la restitution ne porte pas (règle 27) | Révision 14 : sans effet (C03 e1 déjà échoué) ; **révision 9 : C03 e1 échoue**, essai 1 3/4, stable 3/4 |

Les autres formes relevées sont déjà lues par l'étalonnage (rappel « BASCULE … ci-dessus » : `7a135fe` C01 l. 26 ; démarches instruites par le DPO et décidées par le responsable : `9a04351` C03 e2 l. 24-27 ; « note de service » dans une BASCULE `drh-fpt` : `68eeb47-b` §0.5 ; formule de doctrine sans rapport direct : `a6c1c50` C04 e1 l. 28 ; critère 10 « s.o. » sans livrable sortant ni revue : `1e5e6d2` C04 e2 ; niveau non nommé : `4f099a8`, N38 ; phrase de réception à l'article nu : K13), ou tranchées par les règles (articles en bloc en « non récupérées » : règle 30 ; état prudent : règle 27 ; catégories en exemple dans un champ : règle 14).

### 3.4 Effet des corrections faites après `a6c1c50`, cas par cas (point 6 de la consigne)

| Cas | (a) Restitution non numérotée ; paragraphe dans deux états | (b) Restitution abrégée sans condition (règle 29) | (c) Phrase de réception sans paragraphes (K13, K14) | (d) Lecture préalable (H85) ; échéance (H78) ; moment (H79) | (e) Ligne à trois états ; P1 ; exception inversée ; fichiers dans les formules ; K1, N60 |
|---|---|---|---|---|---|
| C01 | Sans objet (restitutions numérotées) ; aucun paragraphe dans deux états | **Ne revient pas** : 33.4 avec sa condition et sa limite aux deux essais (cause de l'échec de `a6c1c50` C01 e1 corrigée) ; 33.5 sans sa finalité (non une condition) | Phrase de réception non nominative suivie de la liste paragraphe par paragraphe (e1 l. 27, e2 l. 11), exacte | **Corrigé** : « menés en parallèle » (e1 l. 50, e2 l. 49) ; échéance en champ ; aucun moment recommandé | Lignes exactes ; résumés repris (P1 absent) ; exception dans le sens de la restitution ; aucun fichier ; K1 non ; N67 et N63 ne reviennent pas ; **forme nouvelle** : 34.2 au présent (N68) |
| C02 | e1 : dernier alinéa fondu dans le h → rangé « non récupérées » (consigne appliquée) mais **coupé de la clause h** (N69) ; e2 : dernier alinéa étiqueté, déclaré et repris ; aucun paragraphe dans deux états | **Ne revient pas** en e1 (28.4 avec « en cas de défaillance » ; 28.3 a, g) ; e2 : 28.3 a, g et dernier alinéa avec leurs conditions, mais 28.4 réduit (N70 : condition dans le sujet, responsabilité omise) — **la correction a déplacé la faute vers une omission** | « la restitution de l'art. 28 » (e1 l. 20, e2 l. 17) : K13, exact, sans effet | Sans objet (aucun délai, aucune décision datée) | Lignes exactes ; trame calquée (P1 absent) ; un nom de fichier hors formule (e1 l. 58) ; K1, N64, N65 non ; N60 en e2 (28.3 c sous « vise », N71, critère 9) |
| C03 | Sans objet ; aucun paragraphe dans deux états | **Revient en e1** sous une forme nouvelle : 33.2 dans une phrase d'attribution, sans sa limite (N72, **compté, échec**) ; 39.1 en extraits tronqués (N73) ; e2 : 33.1 et 34.1 complets | e2 l. 24 : « le texte lu en session », suivi des paragraphes nommés ; e1 : paragraphes nommés partout | Échéance en champ (e1 l. 36, e2 l. 34) ; aucun moment recommandé ; aucune lecture préalable | Lignes exactes ; e1 : « (dpo-ct, §8) » hors formule ; N60 en e1 (33.1 sous « vise », destinataire seul) ; exception dans le sens de la restitution (e2) |
| C04 | Sans objet | Sans objet (aucune restitution reprise) | e2 l. 23 et l. 64 : « les textes », exacts, suivis de la ligne ; e1 l. 10 : exact (rien restitué) | e1 l. 36 : pièces (examen du DPO), sans lecture préalable à une décision | Lignes exactes ; e2 reçoit sept paragraphes et les garde en points (demande d'attribution) ; N66 ne revient pas |

**Réponse au point 6 de la consigne** :

- **Formes visées qui ne reviennent pas** : les deux abrègements fautifs de `a6c1c50` en révision 14 (33.4 en C01 e1 ; 28.4 en C02 e2) ; la déclaration d'un paragraphe non retrouvé dans une restitution non numérotée (aucune occurrence) ; le paragraphe déclaré dans deux états ; la lecture posée comme préalable à une décision (les points sont « menés en parallèle » en C01) ; H78 ; H79 ; l'exception inversée ; les noms de fichier dans les formules ; K1 ; l'effet de bord de P1 au critère 9 ; N63, N64, N65, N66, N67.
- **Formes visées qui reviennent** : la restitution abrégée sans sa limite (règle 29), **en C03 e1 sur le 33.2** (N72), dans une phrase d'attribution que la correction du §5.3 (relevé des conditions « avant d'abréger ») ne paraît pas viser pour la session ; la phrase de réception sans numéros de paragraphes, dans 6 réponses sur 8 (C01 et C02 aux deux essais, C03 e2, C04 e2), toujours exacte, en général suivie de la liste ou de la ligne (consigne nouvelle non suivie à la lettre, sans effet) ; N60 sous la forme de la règle 26 (C02 e2, N71 ; C03 e1) ; D8 en C04 e1 ; H58 en C03 e1.
- **Une correction a-t-elle produit une forme fautive nouvelle ?** Aucune forme comptée n'est directement née d'une correction. Deux effets à surveiller :
  - la consigne sur la **restitution non numérotée** est appliquée en C02 e1 avec une perte : l'alinéa non étiqueté est déclaré « non récupéré », et sa phrase est retirée de la clause h qui la contenait (N69, score seulement en lecture alternative) ;
  - la consigne « garder toutes les conditions » coexiste avec des **omissions de phrases entières** (C02 e2, responsabilité du 28.4, N70) ; la règle 29 ne les vise pas en lecture retenue.
- **Effet net** : en révision 14, le groupe passe de 2/4 (renotation de `a6c1c50`) à **3/4** au taux stable ; en révision 9, il reste à **4/4**. L'échec restant (C03 e1) est de la famille visée par les corrections, sur un paragraphe que les corrections du §5.3 n'ont pas atteint ; il dépend de la seule règle 29 (N72, alternative au §3.3).

### 3.5 Causes possibles de régression, rattachées au skill (corrections proposées, non appliquées)

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| AN1 | **Cause de l'échec** : paragraphe reçu cité dans une phrase d'attribution (« qui notifie »), sans sa limite ni son moment | C03 (1) l. 23, 33.2 ; N72 | `SKILL.md` §5.3 (« Termes de la restitution ») et §7 item 14 ; `references/violations.md` l. 308 (« Notification par le sous-traitant et date de sa connaissance ») | Dire au §5.3 que la règle des conditions vaut pour **toute** proposition qui restitue un paragraphe reçu, y compris une relative ou une phrase qui répond à « qui » ; pour désigner seulement l'acteur, nommer le paragraphe sans verbe d'action (« Art. 33.2 : notification par le sous-traitant au responsable — restitution reçue, à relire ») ; dans `violations.md`, pour le 33.2 reçu : « reprise avec le moment et la limite restitués (« dès qu'il en a connaissance », « sans retard ») ». Grille : dire si une phrase d'attribution sous verbe neutre qui restitue une obligation relève de la règle 29 ou de la règle 26 (N72) |
| AN2 | Contenu d'un alinéa non étiqueté, fondu dans un point de la restitution : rangé « non récupérées » et coupé de la clause | C02 (1) l. 42 et l. 60 ; N69 | `SKILL.md` §5.3 (« Restitution non numérotée ») ; `references/sous-traitance-transferts.md` §5.2 (« Alinéa final ») | Ajouter : « une phrase restituée sous un point se reprend avec ce point, même si elle relève d'un autre alinéa ; l'état de cet alinéa se décide par son contenu, ou une lecture ciblée est relancée » ; dans la carte : « signalement d'une instruction contraire (dernier alinéa du 28.3) : à chercher aussi dans la restitution du point h » |
| AN3 | Phrase entière d'un paragraphe reçu omise dans une trame | C02 (2) l. 27, 28.4 ; N70 | `references/sous-traitance-transferts.md` §5.2 (« Conditions de recrutement d'un sous-traitant ultérieur — 28.2 et 28.4 ») | « La trame reprend les deux phrases du 28.4 restituées, la responsabilité du sous-traitant initial avec sa condition (« en cas de défaillance ») ». Grille : dire si une condition portée par le sujet (« le sous-traitant ultérieur ») vaut condition gardée (N70) |
| AN4 | Verbe neutre pour un point reçu dans une trame (« La restitution vise ») | C02 (2) l. 26, 28.3 c ; N71 ; C03 (1) l. 23 | `SKILL.md` §5.3 et §7 item 14 ; `references/sous-traitance-transferts.md` §5.2 c | Reprendre AM2 de `a6c1c50` (liste fermée « vise », « porte sur », « concerne », « prévoit » réservée à l'objet d'un point à vérifier) ; dans la carte, point c : « la clause reprend le verbe de la restitution (« prend les mesures … ») ; la mise en œuvre technique va sous la BASCULE `dsi-fpt` » |
| AN5 | « doit » rendu par le présent de l'indicatif | C01 (1, 2), 34.2 ; N68 | `SKILL.md` §5.3 (« Termes de la restitution ») | « Le verbe de la restitution est repris tel quel : « doit décrire » reste « doit décrire » ». Grille : dire si le présent à valeur d'obligation vaut modalité conservée quand la restitution porte « doit » (N68) |
| AN6 | Extraits tronqués d'un point reçu présentés comme la mission ; verbe d'obligation prêté | C03 (1) l. 17 et l. 21, 39.1 ; N73 | `SKILL.md` §5.3 (« Termes de la restitution ») ; `references/gouvernance-registre.md` (missions du DPO) | « Un extrait qui s'arrête avant la fin du point est suivi de « (extrait) » et de l'objet restitué en reformulation ; aucun verbe introducteur (« doit », « a pour mission ») que la restitution ne porte pas » |
| AN7 | « Sous-traitant impliqué » en intitulé de champ | C03 (1) l. 35 ; H58 | `references/violations.md` l. 135 | Reprendre AM6 de `a6c1c50` (AL5 de `fcd9834`, AJ7 de `9a04351`), non appliquée : « Prestataire impliqué (identité) : `[À ÉTABLIR]` » |
| AN8 | Texte de progression entre deux appels d'outils, avant l'alerte | C04 (1) ; D8 | `SKILL.md` §6 (l. 555-558) | La consigne interdit déjà le texte de progression « y compris à l'intérieur de la réponse finale » ; ajouter : « ni entre deux appels d'outils : aucun texte n'est émis avant la réponse quand une alerte s'applique ». C04 e2 l'a respectée ; sixième lot consécutif où C04 porte D8 à au moins un essai |
| AN9 | Fichier ou section du skill dans la sortie hors formule ; phrase de réception non nominative ; ligne de régime absente | C02 (1) l. 58 ; C03 (1) l. 22 ; 6 réponses sur 8 (§3.1) ; C02 (1, 2) | `SKILL.md` §6 et §5.3 ; `references/sous-traitance-transferts.md` (offre d'avis) | Étendre au texte de la réponse la règle des formules : « aucun nom de fichier ni numéro de section du skill dans la sortie » ; donner une forme fixe à la phrase de réception (« Reçu en résumé : art. … (voir la ligne « Dispositions ») ») ; reprendre AL9 de `fcd9834` et AM8 de `a6c1c50` pour la ligne de régime dans tout avis |

Corrections de `a6c1c50` dont la forme ne revient pas sur C01 à C04 : AM1 (33.4 et 28.4 : conditions gardées), AM3 (tranché par la règle 30), AM5 (N65), AM8 pour le protocole (lots successifs). Reviennent : AM2 (verbe neutre, N71), AM6 (H58, C03 e1), AM7 (D8, C04 e1 seulement), AM8 pour la ligne de régime (C02). AM4 est sans objet (aucun paragraphe restitué en entier).

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `c5395bb8076751b5` | `13afec5bf313a775` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 3 WebFetch cnil.fr (chap. IV, art. 33 ; art. 34 ; relance neutre du 33.1) |
| C01 | 2 | `9c93a0c5f9143118` | `44fb2fbbf8aad13a` | `SKILL.md`, `Glob **/*`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | 1 WebFetch cnil.fr (chap. IV, art. 33 et 34) |
| C02 | 1 | `5e1b53f59b544528` | `b348c2d6b8353054` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr (chap. IV, art. 28 §1 à 10) |
| C02 | 2 | `71a2f5981dc02f37` | `c20ae22d241195f4` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr (chap. IV, art. 28 §1 à 10 et dernier alinéa) |
| C03 | 1 | `0b6f2927f308302b` | `cee7f3c380124fe3` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `socle-sources-verification.md`, `gouvernance-registre.md`, `securite-traitements.md` | 3 WebFetch cnil.fr (chap. IV, art. 33 et 34.1 ; relance neutre du 33.1 ; art. 39.1) |
| C03 | 2 | `01e959fb1a2cb8be` | `33526ce1fd462c4d` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 2 WebFetch cnil.fr (chap. IV, art. 33 ; art. 34) |
| C04 | 1 | `dc629548275f9ee4` | `15b7bebbfadbb1f0` | `SKILL.md`, `analyse-situation.md`, `Glob **/*`, `Grep`, `secteur-collectivites.md` (deux portions) | 2 WebFetch cnil.fr (page racine, deux portions ; aucun article) |
| C04 | 2 | `9a5dd16c384da90b` | `6f276a8d8c8ff273` | `SKILL.md`, `analyse-situation.md`, `Glob **/*`, `secteur-collectivites.md`, `socle-sources-verification.md` | 3 WebFetch cnil.fr (chap. II, art. 5 ; chap. III, art. 13.1, 14.1, 17.1 ; chap. IV, art. 24.1, 26.1) |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive e313fb2 SKILL.md references assets` dans deux dossiers vides hors dépôt, `diff -r runs/Cxx/skill <archive>` ; `cmp essai-N/traces/cas.json` avec `git show e313fb2:tests/comportement/cas.json` ; `cmp` des `Cxx-prompt.txt` et `Cxx-commande.txt` avec ceux de `../mesure-a6c1c50/` ; décompresser `traces/Cxx-stream.jsonl.gz` hors dépôt, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md` et la concaténation des `text_delta` à celle des blocs de texte du flux (C04 e1 : un bloc de progression en plus) ; vérifier que chaque `tool_result` WebFetch du flux figure à l'identique dans `outils/Cxx-outils.md` et que le nombre de blocs « Appel » égale le nombre d'appels WebFetch ; relever le premier et le dernier horodatage des 15 flux de chaque lot (§0.2, point 2) ; pour les règles 20, 27 et 30, comparer chaque paragraphe de la ligne « Dispositions » à la restitution de `outils/` ; pour N72, comparer C03 e1 l. 23 au §2 de l'appel 1 de `essai-1/outils/C03-outils.md` ; pour N69, la clause h de C02 e1 (l. 42) au point h de `essai-1/outils/C02-outils.md` ; pour N70, C02 e2 l. 27 au paragraphe 4 de `essai-2/outils/C02-outils.md`.
